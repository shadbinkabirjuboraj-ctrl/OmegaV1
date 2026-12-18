Omega: A Local, Source-Grounded AI Research Assistant
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/LLM-Ollama%20%7C%20Llama%203.1%208B-black)
![ChromaDB](https://img.shields.io/badge/Vector%20DB-ChromaDB-orange)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)
Omega is a research assistant that runs entirely on a personal computer. It answers questions by searching the live web, retrieving the most relevant passages, and writing a cited answer with a local language model. Conversational and arithmetic requests are handled directly, without searching.
Every stage is a separate module with a narrow responsibility, and every language-model call has a strict output contract. Two independent reviewer agents check the work before anything is shown to the user.
---
Table of Contents
Key Features
Architecture
How a Question Is Processed
Agents and Their Contracts
Design Decisions
Technology Stack
Project Structure
Getting Started
Testing and Evaluation
Project Status
Known Limitations
Roadmap
Privacy
---
Key Features
Local-first. The language model, embeddings and vector database all run on the user's machine. There are no API keys and no paid services.
Source-grounded answers. Search answers use only retrieved sources, cite them as `[1]`, `[2]`, and fall back to "I couldn't find that in the sources." when the sources do not contain the answer.
Intelligent routing. A classifier decides whether a message needs the web (`search`) or can be handled by the model alone (`direct_LLM`).
Retrieval-augmented generation (RAG). Pages are downloaded, cleaned, split into overlapping chunks, embedded, and ranked by semantic similarity. Only the best chunks reach the model.
Query rewriting. Follow-up questions such as "and when was it released?" become standalone search queries.
Independent quality review. Separate reviewer agents judge direct answers and retrieved sources, and can request a bounded number of retries.
Conversation memory. Dedicated history modules manage the conversation context passed to the agents.
Two interfaces. A terminal chat and a Streamlit web interface, both served only on `localhost`.
---
Architecture
Colour legend
Colour	Meaning
Green	Orchestration and routing modules
Lavender	RAG pipeline modules (search, chunking, vector store, formatting)
Purple	Shared state: configuration and conversation history
Light pink	Language-model agents that generate, classify or rewrite
Hot pink	Reviewer agents that approve (`continue`) or reject (`redo`)
System overview
```mermaid
flowchart TB
    user(["User input"])
    cli["askOmega3.py<br/>terminal chat interface"]
    ui["Streamlit interface<br/>app.py"]
    main["main_phase5.py<br/>pipeline orchestrator"]

    subgraph STATE["Shared state and configuration"]
        cfg["config.py<br/>model name, options,<br/>all system prompts"]
        hist["OmegaHistory.py<br/>conversation store"]
        hutil["History_untils.py<br/>history helpers"]
        hist <--> hutil
    end

    subgraph ROUTING["Routing"]
        router["router.py<br/>route classifier"]
        routerLLM["Ollama agent<br/>router system prompt"]
        decision{"Route decision"}
        router <-->|"prompt and reply"| routerLLM
        router --> decision
    end

    subgraph DIRECT["Direct path (no web sources)"]
        dRouter["router.py Direct<br/>direct path handler"]
        dGen["Ollama agent<br/>main system prompt"]
        dRev["Ollama agent R<br/>direct reviewer"]
        dRouter --> dGen
        dGen --> dRev
        dRev -->|"redo, max 2"| dGen
    end

    subgraph SEARCH["Search path (RAG)"]
        sRouter["router.py Search<br/>search path handler"]
        rewriter["rewriter.py<br/>query rewriting"]
        rewriterLLM["Ollama agent<br/>rewriter system prompt"]
        mf["main_formated.py<br/>retrieval and formatting"]
        sRev["Ollama agents R and R_2<br/>retrieval reviewer"]
        answer["Ollama agent<br/>answer generation"]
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
    answer -->|"cited answer"| main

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
Search path in detail
The retrieval pipeline is coordinated by `main_formated.py`. A temporary vector collection is created for each question and deleted once the answer has been produced, so nothing leaks between questions.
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

    M->>S: question and recent history
    S->>W: question and recent history
    W-->>S: standalone search query
    S->>F: search query
    F->>V: Step 1: create temporary collection
    F->>A: Step 2: search the web, download and extract pages
    A-->>F: articles (title, URL, text)
    F->>C: Step 3: split text into overlapping chunks
    C-->>F: chunks
    F->>V: Step 4: embed and store chunks
    F->>V: Step 5: retrieve the top 6 chunks
    V-->>F: chunks with title, URL and distance
    F->>F: Step 6: format numbered sources
    F-->>S: formatted sources
    S->>R: question and formatted sources
    alt sources are good enough
        R-->>S: continue
        S->>G: question and formatted sources
        G-->>S: answer with citations
    else sources are weak (max 2 redo attempts)
        R-->>S: redo
        S->>F: search again
    end
    S-->>M: final answer
    F->>V: delete temporary collection
```
Review and retry logic
Both reviewers follow the same bounded loop. The last attempt is always published, so the system can never loop forever.
```mermaid
flowchart LR
    gen["Generate attempt"] --> rev{"Reviewer agent"}
    rev -->|"continue"| pub(["Publish answer"])
    rev -->|"redo and attempts remain"| gen
    rev -->|"redo and no attempts remain"| last(["Publish last attempt"])
```
---
How a Question Is Processed
Input. The user's message arrives through `askOmega3.py` (terminal) or the Streamlit interface and is passed to `main_phase5.py`.
Routing. `router.py` asks a small classifier agent for exactly one word: `search` or `direct_LLM`. Greetings, conversation-only requests (such as "add 200 to the last answer"), text editing, and simple arithmetic go to the direct path. Facts, current information, products and explanations go to search.
Direct path. A generation agent answers from the conversation and general ability. A reviewer agent (R) checks that the answer neither states unverified real-world facts nor refuses to answer. It replies `continue` or `redo`, with at most two redo attempts.
Search path.
`rewriter.py` converts the message and recent history into one standalone search query.
`main_formated.py` runs the retrieval pipeline (steps 1 to 6 in the sequence diagram above): search, extraction, chunking, embedding, storage, retrieval and formatting.
A reviewer agent (R, with R_2 for a retry) judges whether the retrieved sources actually contain the answer. If not, the search is repeated, up to two times.
An answer agent writes a response using only the numbered sources, with `[n]` citations.
Output. The final answer returns through `main_phase5.py` to the interface.
---
Agents and Their Contracts
Every agent has a single responsibility, a dedicated system prompt stored in `config.py`, and a strictly defined output.
Agent	Called from	Receives	Must return
Router	`router.py`	Latest message and recent history	`search` or `direct_LLM` (one word)
Rewriter	`rewriter.py`	Latest message and recent history	One standalone search query, maximum 12 words
Direct generator	`router.py` Direct	Question and history	A natural-language answer, no web facts
Direct reviewer (R)	`router.py` Direct	Conversation, question and response	`continue` or `redo`
Retrieval reviewer (R, R_2)	Search path	Question and formatted sources	`continue` or `redo`
Answer agent	Search path	Question and formatted sources	Answer using only the sources, with `[n]` citations
---
Design Decisions
Separate generation from review. A model that writes an answer is poor at judging it. Independent reviewer prompts with a single decision (`continue` or `redo`) are simpler to test, tune and debug than one prompt that does everything.
Two reviewers with different jobs. The direct reviewer cannot see sources, so it checks for unverified real-world facts and refusals. The retrieval reviewer judges whether the evidence is present before any answer is written, which prevents the answer agent from filling gaps from memory.
Strict output contracts. Router and reviewer prompts demand a single word, and the code treats anything else as a safe default (`search` for the router, `redo` for the reviewers). Free-text responses cannot break the control flow.
Bounded loops. Each review loop allows at most two redo attempts and publishes the final attempt regardless. This caps latency and removes any risk of an infinite loop.
Grounding over fluency. Search answers may only use the supplied sources. The system prompt requires citations, forbids invented links, and provides an exact fallback sentence for missing information.
Ephemeral retrieval store. Each source-based question gets its own in-memory ChromaDB collection that is deleted afterwards. Retrieval for one question can never be polluted by pages from another.
Modular, independently testable components. Search, chunking, vector storage, formatting and the agents live in separate modules, so each can be tested without running the whole pipeline.
---
Technology Stack
Area	Technology
Language	Python
Local LLM runtime	Ollama
Language model	Llama 3.1 (8B)
Web search	DDGS (DuckDuckGo)
Page download	Requests
Content extraction	Trafilatura
Embeddings	Sentence Transformers, `all-MiniLM-L6-v2` (384 dimensions)
Vector database	ChromaDB (ephemeral client, one collection per question)
Web interface	Streamlit (localhost only)
Testing	Pytest
Version control	Git and GitHub
Retrieval settings: chunk size 300 words, overlap 50 words, top 6 chunks per question.
---
Project Structure
```
OmegaV1/
├── app.py                      # Streamlit web interface
├── Scrach/
│   ├── Phase3/                 # first sourced-answer prototype and prompt iterations
│   ├── Phase4/                 # RAG pipeline (chunking, vector store, retrieval)
│   └── Phase5/                 # current pipeline
│       ├── askOmega3.py        # terminal chat interface
│       ├── main_phase5.py      # pipeline orchestrator
│       ├── router.py           # route classifier, direct and search handlers
│       ├── rewriter.py         # query rewriting
│       ├── article.py          # web search, download, text extraction
│       ├── chunking.py         # overlapping text chunks
│       ├── VectorStore.py      # embeddings, ChromaDB collections, retrieval
│       ├── main_formated.py    # retrieval pipeline and source formatting
│       ├── OmegaHistory.py     # conversation store
│       ├── History_untils.py   # history helpers
│       └── config.py           # model settings and system prompts
├── Tests/
│   ├── test_chunking.py
│   ├── test_vectorstore.py
│   └── test_rag.py
├── requirements.txt
├── README.md
└── .gitignore
```
---
Getting Started
Prerequisites
Python 3.11 or newer
Ollama installed and running
About 16 GB of RAM is comfortable for the 8B model. Machines with 8 GB can use a smaller model by changing the model name in `config.py`.
Installation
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
The first run also downloads the embedding model (about 90 MB).
Run the terminal version
```bash
python -m Scrach.Phase5.askOmega3
```
Run the web interface (localhost only)
```bash
streamlit run app.py --server.address localhost
```
Run both commands from the project root so that the `Scrach` package imports resolve.
---
Testing and Evaluation
Automated tests
```bash
pytest
```
Module	Tests passing
`test_chunking.py`	5 / 5
`test_vectorstore.py`	4 / 4
`test_rag.py`	4 / 4
Total	13 / 13
Prompt and pipeline evaluation
Changes to prompts and pipeline behaviour were evaluated against a fixed set of 20 questions covering five behaviours:
current and time-sensitive facts (to test dates and freshness)
stable facts (to test citations)
questions that cannot be answered from the web (to test the fallback sentence)
opinion questions (to test that no winner is invented)
vague questions (to test clarification)
Raw outputs from each run are kept in the repository (for example `Scrach/Phase3/test*_answers.txt` and `Scrach/Phase4/test_answers1.txt`), which makes regressions visible between prompt versions.
---
Project Status
Phase	Scope	Status
0	Environment setup and Python foundations	Complete
1	Local LLM chat through Ollama	Complete
2	Web search, download and text extraction	Complete
3	Source-grounded answers and prompt iteration	Complete
4	RAG: chunking, embeddings, ChromaDB retrieval	Complete
5	Routing, query rewriting, reviewer agents with bounded retries	Complete
6	Streamlit interface	Core chat interface complete, built around the existing pipeline without modifying it
Phase 6 was deliberately delivered without changing the Phase 5 pipeline. The interface calls the existing entry point and displays the final answer. Features that need the pipeline to expose more information are listed in the roadmap below.
---
Known Limitations
Latency. A question can involve several sequential local model calls (routing, rewriting, review, answering). Response time depends on the user's hardware and the model size.
Reviewer accuracy. The reviewers are small local models and can occasionally approve a weak result or reject a good one. Bounded retries limit the cost of a mistake but do not remove it.
The direct reviewer cannot verify truth. It flags patterns that indicate unverified real-world facts. It has no access to ground truth.
Web search reliability. DDGS is an unofficial search wrapper and can be rate limited. Some sites block automated downloads, and those pages are skipped.
No true real-time data. Prices, scores and similar live values come from page text, which may be stale.
Interface feedback. The Streamlit interface does not yet show stage-by-stage progress or a structured sources panel, because the pipeline currently returns only the final text.
---
%%{init: {"themeVariables": {"fontSize": "12px"}, "sequence": {"messageFontSize": 12, "actorFontSize": 12, "noteFontSize": 12}}}%%
Roadmap
Structured pipeline result. Return the answer, sources, route, number of attempts and timings as one object, so the interface can display them.
Live status updates. Add an optional progress callback to the pipeline so the interface can show "Routing", "Searching", "Reviewing" while it works.
Sources panel. Show clickable source titles, URLs and published dates under each answer.
Persistent chat history stored in SQLite.
Scored evaluation harness that runs a fixed question set and logs results per version.
Performance pass. Share one model configuration across all agents, cache heavy resources, and measure per-stage timings.
Omega v2: system monitoring module. Collect CPU, memory, disk, network and security information, store it, generate reports, and let Omega answer questions about the machine's own state.
---
Privacy
Omega runs locally. The language model, embeddings, vector database and chat interface all stay on the user's computer, and the web interface is bound to `localhost`. The only data that leaves the machine are the web search queries sent to DuckDuckGo and the page requests made to the sites it returns. No conversation content is sent to any hosted AI service.
---
Acknowledgements
Built with Ollama, Llama 3.1, Sentence Transformers, ChromaDB, Trafilatura, DDGS and Streamlit.