# Omega — Local AI Research Assistant

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/LLM-Ollama%20%7C%20Llama%203.1%208B-black)
![ChromaDB](https://img.shields.io/badge/Vector%20DB-ChromaDB-orange)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)

Omega is a local AI research assistant built with Python and Ollama. It searches the web, extracts relevant information, retrieves supporting passages and generates source-grounded answers using a locally hosted language model. Conversational and arithmetic requests are handled directly without web searches.

The system uses a modular architecture with dedicated agents for routing, query rewriting, answer generation and quality review. Independent reviewer agents evaluate outputs before they are returned to the user.

---

## Table of Contents

- [Key Features](#key-features)
- [Architecture](#architecture)
- [How a Question Is Processed](#how-a-question-is-processed)
- [Agents and Their Contracts](#agents-and-their-contracts)
- [Design Decisions](#design-decisions)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Testing and Evaluation](#testing-and-evaluation)
- [Project Status](#project-status)
- [Known Limitations](#known-limitations)
- [Roadmap](#roadmap)
- [Privacy](#privacy)

---

## Key Features

- **Local-first:** Language model, embeddings and vector database run locally without paid AI APIs.
- **Source-grounded answers:** Search responses use retrieved sources with numbered citations (`[1]`, `[2]`). Missing information triggers a predefined fallback response.
- **Intelligent routing:** Classifies requests as `search` or `direct_LLM`.
- **Retrieval-Augmented Generation (RAG):** Extracts, chunks, embeds and retrieves relevant web content using semantic similarity.
- **Query rewriting:** Converts conversational follow-ups into standalone search queries.
- **Independent quality review:** Separate reviewer agents evaluate direct answers and retrieved sources, with bounded retries.
- **Conversation memory:** Dedicated modules manage conversation history and context.
- **Two interfaces:** Terminal chat and a Streamlit web interface, both restricted to `localhost`.

---

## Architecture

### Colour Legend

| Colour | Meaning |
|---|---|
| Green | Orchestration and routing |
| Lavender | RAG pipeline |
| Purple | Shared state and configuration |
| Light pink | Language-model agents |
| Hot pink | Reviewer agents |

### System Overview

```mermaid
flowchart TB
    user(["User input"])
    cli["askOmega3.py<br/>Terminal interface"]
    ui["Streamlit interface<br/>app.py"]
    main["main_phase5.py<br/>Pipeline orchestrator"]

    subgraph STATE["Shared state and configuration"]
        cfg["config.py<br/>Model settings and prompts"]
        hist["OmegaHistory.py<br/>Conversation store"]
        hutil["History_untils.py<br/>History helpers"]
        hist <--> hutil
    end

    subgraph ROUTING["Routing"]
        router["router.py<br/>Route classifier"]
        routerLLM["Ollama agent<br/>Router prompt"]
        decision{"Route decision"}
        router <-->|"Prompt and reply"| routerLLM
        router --> decision
    end

    subgraph DIRECT["Direct path"]
        dRouter["Direct path handler"]
        dGen["Ollama agent<br/>Main prompt"]
        dRev["Ollama agent R<br/>Direct reviewer"]
        dRouter --> dGen
        dGen --> dRev
        dRev -->|"redo, max 2"| dGen
    end

    subgraph SEARCH["Search path (RAG)"]
        sRouter["Search path handler"]
        rewriter["rewriter.py<br/>Query rewriting"]
        rewriterLLM["Ollama agent<br/>Rewriter prompt"]
        mf["main_formated.py<br/>Retrieval and formatting"]
        sRev["Ollama agents R and R_2<br/>Retrieval reviewer"]
        answer["Ollama agent<br/>Answer generation"]
        sRouter --> rewriter
        rewriter <--> rewriterLLM
        rewriter --> mf
        mf --> sRev
        sRev -->|"redo, max 2"| mf
        sRev -->|"continue"| answer
    end

    user --> cli
    ui --> main
    cli <--> main
    main --> router
    decision -->|"direct_LLM"| dRouter
    decision -->|"search"| sRouter
    dRev -->|"continue"| main
    answer -->|"Cited answer"| main

    cfg -.-> router
    cfg -.-> dGen
    cfg -.-> rewriter
    cfg -.-> sRev
    cfg -.-> answer
    hutil -.-> router
    hutil -.-> rewriter
    hutil -.-> dGen

    classDef orch fill:#4cc35b,stroke:#2c7a37,color:#000
    classDef rag fill:#dcdcfa,stroke:#7b7bd0,color:#000
    classDef state fill:#d98cff,stroke:#8b3fb8,color:#000
    classDef llm fill:#f8e0ff,stroke:#b277cc,color:#000
    classDef review fill:#ff85b8,stroke:#c2467d,color:#000

    class cli,ui,main,router,dRouter,sRouter,rewriter orch
    class mf rag
    class cfg,hist,hutil state
    class routerLLM,dGen,rewriterLLM,answer llm
    class dRev,sRev review
```

### Search Path in Detail

The retrieval pipeline is coordinated by `main_formated.py`. Each question creates a temporary vector collection, which is deleted after the answer is generated.

```mermaid
sequenceDiagram
    participant M as main_phase5.py
    participant S as router.py Search
    participant W as rewriter.py
    participant F as main_formated.py
    participant A as article.py
    participant C as chunking.py
    participant V as VectorStore.py
    participant R as Reviewer agent
    participant G as Answer agent

    M->>S: Question and recent history
    S->>W: Question and recent history
    W-->>S: Standalone search query
    S->>F: Search query

    F->>V: 1. Create temporary collection
    F->>A: 2. Search, download and extract pages
    A-->>F: Articles (title, URL, text)
    F->>C: 3. Split into overlapping chunks
    C-->>F: Chunks
    F->>V: 4. Embed and store chunks
    F->>V: 5. Retrieve top 6 chunks
    V-->>F: Chunks with title, URL and distance
    F->>F: 6. Format numbered sources

    F-->>S: Formatted sources
    S->>R: Question and formatted sources

    alt Sources are sufficient
        R-->>S: continue
        S->>G: Question and formatted sources
        G-->>S: Cited answer
    else Sources are insufficient (max 2 retries)
        R-->>S: redo
        S->>F: Search again
    end

    S-->>M: Final answer
    F->>V: Delete temporary collection
```

### Review and Retry Logic

Both reviewers follow the same bounded review process. The final attempt is published regardless of the reviewer's decision, preventing infinite loops.

```mermaid
flowchart LR
    gen["Generate attempt"] --> rev{"Reviewer agent"}
    rev -->|"continue"| pub(["Publish answer"])
    rev -->|"redo and attempts remain"| gen
    rev -->|"redo and no attempts remain"| last(["Publish last attempt"])
```

---

## How a Question Is Processed

1. **Input:** The message arrives through `askOmega3.py` or the Streamlit interface and is passed to `main_phase5.py`.
2. **Routing:** `router.py` classifies the request as `search` or `direct_LLM`.
3. **Direct path:** A generation agent answers using conversation context and general model knowledge. A reviewer checks the response and can request up to two retries.
4. **Search path:**
   - `rewriter.py` converts the question and recent history into a standalone search query.
   - `main_formated.py` searches the web, extracts pages, creates chunks, generates embeddings and retrieves the top six relevant chunks.
   - A retrieval reviewer evaluates whether the sources contain sufficient evidence. If necessary, the search is repeated up to two times.
   - An answer agent generates a response using only the numbered sources and includes `[n]` citations.
5. **Output:** The final response returns through `main_phase5.py` to the selected interface.

---

## Agents and Their Contracts

Each agent has one responsibility, a dedicated system prompt in `config.py` and a defined output format.

| Agent | Responsibility | Expected output |
|---|---|---|
| Router | Classifies the request | `search` or `direct_LLM` |
| Rewriter | Creates a standalone query | Maximum 12 words |
| Direct generator | Answers without web retrieval | Natural-language answer |
| Direct reviewer (R) | Reviews direct responses | `continue` or `redo` |
| Retrieval reviewer (R, R_2) | Evaluates source quality | `continue` or `redo` |
| Answer agent | Generates source-based answers | Answer with `[n]` citations |

---

## Design Decisions

- **Separate generation and review:** Independent agents make the system easier to test, tune and debug.
- **Two independent reviewers:** The direct reviewer checks responses without sources, while the retrieval reviewer evaluates evidence before answer generation.
- **Strict output contracts:** Agents return predefined outputs. Invalid router responses default to `search`, while invalid reviewer responses default to `redo`.
- **Bounded retries:** Each review loop allows at most two retries, preventing infinite execution.
- **Grounding over fluency:** Search answers must use supplied sources, include citations and follow an exact fallback response when evidence is missing.
- **Ephemeral retrieval:** Each question gets its own temporary ChromaDB collection, preventing retrieved content from leaking between questions.
- **Modular architecture:** Search, chunking, vector storage, formatting and agent logic are maintained independently for easier testing and maintenance.

---

## Technology Stack

| Area | Technology |
|---|---|
| Programming language | Python |
| Local LLM runtime | Ollama |
| Language model | Llama 3.1 (8B) |
| Web search | DDGS (DuckDuckGo) |
| Page downloading | Requests |
| Content extraction | Trafilatura |
| Embeddings | Sentence Transformers (`all-MiniLM-L6-v2`) |
| Vector database | ChromaDB |
| Web interface | Streamlit |
| Testing | Pytest |
| Version control | Git and GitHub |

**Retrieval configuration:** 300-word chunks, 50-word overlap and top 6 retrieved chunks per question. The embedding model produces 384-dimensional vectors.

---

## Project Structure

```text
OmegaV1/
├── app.py                      # Streamlit web interface
├── Scrach/
│   ├── Phase3/                 # Sourced-answer prototype
│   ├── Phase4/                 # RAG pipeline development
│   └── Phase5/                 # Current pipeline
│       ├── askOmega3.py        # Terminal chat interface
│       ├── main_phase5.py      # Pipeline orchestrator
│       ├── router.py           # Routing and request handlers
│       ├── rewriter.py         # Query rewriting
│       ├── article.py          # Web search and extraction
│       ├── chunking.py         # Text chunking
│       ├── VectorStore.py      # Embeddings and ChromaDB
│       ├── main_formated.py    # Retrieval and formatting
│       ├── OmegaHistory.py     # Conversation store
│       ├── History_untils.py   # History helpers
│       └── config.py           # Model settings and prompts
├── Tests/
│   ├── test_chunking.py
│   ├── test_vectorstore.py
│   └── test_rag.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Ollama installed and running
- Approximately 16 GB RAM recommended for the 8B model. Smaller models can be configured in `config.py`.

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/shadbinkabirjuboraj-ctrl/OmegaV1.git
cd OmegaV1

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Download the language model
ollama pull llama3.1:8b
```

The first run also downloads the embedding model (approximately 90 MB).

### Run the Terminal Interface

```bash
python -m Scrach.Phase5.askOmega3
```

### Run the Streamlit Interface

```bash
streamlit run app.py --server.address localhost
```

Run both commands from the project root so that Python can resolve the `Scrach` package imports.

---

## Testing and Evaluation

### Automated Tests

Run the test suite:

```bash
pytest
```

| Test module | Passed |
|---|---:|
| `test_chunking.py` | 5/5 |
| `test_vectorstore.py` | 4/4 |
| `test_rag.py` | 4/4 |
| **Total** | **13/13** |

### Prompt and Pipeline Evaluation

A fixed set of 20 questions was used to evaluate five behaviours:

1. Current and time-sensitive facts.
2. Stable facts and citation accuracy.
3. Questions that cannot be answered from available sources.
4. Opinion questions where a winner should not be invented.
5. Vague questions requiring clarification.

Raw outputs are retained in the repository (e.g. `Scrach/Phase3/test*_answers.txt` and `Scrach/Phase4/test_answers1.txt`) to help identify regressions between prompt versions.

---

## Project Status

| Phase | Scope | Status |
|---|---|---|
| 0 | Environment setup and Python foundations | Complete |
| 1 | Local LLM chat through Ollama | Complete |
| 2 | Web search, downloading and extraction | Complete |
| 3 | Source-grounded answers and prompt iteration | Complete |
| 4 | RAG: chunking, embeddings and ChromaDB | Complete |
| 5 | Routing, rewriting and reviewer agents | Complete |
| 6 | Streamlit interface | Core chat interface complete |

Phase 6 was deliberately implemented without modifying the existing Phase 5 pipeline. The interface calls the existing entry point and displays the final answer. Features requiring additional pipeline outputs are listed in the roadmap.

---

## Known Limitations

- **Latency:** Multiple sequential local model calls can make responses slow, depending on hardware and model size.
- **Reviewer accuracy:** Small local models can occasionally approve weak responses or reject good ones. Bounded retries limit the impact.
- **Direct reviewer limitations:** The direct reviewer cannot independently verify factual accuracy because it has no access to ground truth.
- **Web search reliability:** DDGS may be rate-limited, and some websites block automated downloads.
- **Real-time information:** Prices, scores and similar values depend on retrieved webpage content, which may be outdated.
- **Interface feedback:** The Streamlit interface currently displays final responses only. It does not yet provide stage-by-stage progress or a structured sources panel.

---

## Roadmap

- **Structured pipeline results:** Return answers, sources, routes, attempts and timings in a single structured object.
- **Live status updates:** Add progress callbacks for stages such as routing, searching and reviewing.
- **Sources panel:** Display clickable source titles, URLs and publication dates.
- **Persistent chat history:** Store conversations using SQLite.
- **Evaluation harness:** Implement a scored evaluation system that runs fixed questions and records results between versions.
- **Performance optimisation:** Share model configuration across agents, cache heavy resources and measure execution times.
- **Omega v2 — System Monitoring:** Collect CPU, memory, disk, network and security information, generate reports and allow Omega to answer questions about the machine's own state.

---

## Privacy

Omega is designed to run locally. The language model, embeddings, vector database and chat interface operate on the user's computer, with the web interface restricted to `localhost`.

The only external requests are web searches sent to DuckDuckGo and page requests made to the websites returned by search. Conversation content is not sent to a hosted AI service.

---

## Acknowledgements

Built with [Ollama](https://ollama.com/), [Llama 3.1](https://ollama.com/library/llama3.1), [Sentence Transformers](https://www.sbert.net/), [ChromaDB](https://www.trychroma.com/), [Trafilatura](https://trafilatura.readthedocs.io/), [DDGS](https://github.com/deedy5/ddgs) and [Streamlit](https://streamlit.io/).