# Omega — Local AI Research Assistant

**Omega** is a Python-based local AI research assistant built with Ollama. It combines conversational AI, web search, information extraction, source-grounded answer generation and Retrieval-Augmented Generation (RAG).

The project evolved from a basic conversational assistant into a modular research system capable of routing questions, retrieving relevant information, evaluating responses and presenting answers through a local Streamlit interface.

The project was developed incrementally, with each phase focusing on understanding the underlying concepts before implementing and testing them.

---

# System Architecture

![Omega Architecture](Phase5.jpeg)

## Development Roadmap

### Phase 0 — Python & Development Foundations

**COMPLETED — 1 December 2026**

- [x] Set up Python, Git, PyCharm and a virtual environment.
- [x] Understand prompt construction, chat history and user input handling.
- [x] Implement file handling and exception handling.
- [x] Learn package installation and dependency management.
- [x] Understand lists, dictionaries, functions, return values and `try/except`.

### Phase 1 — Local LLM & Conversational AI

**COMPLETED — 6 December 2026**

- [x] Study system prompts and user prompts.
- [x] Understand LLM conversations, message roles and conversation context.
- [x] Integrate Ollama with Python.
- [x] Build a responsive local AI assistant.
- [x] Implement conversation history within the active session.
- [x] Implement commands for managing conversations.
- [x] Handle exceptions and model responses.

**Technologies:** Python, Ollama, Llama 3.1 (8B).

### Phase 2 — Web Search & Information Extraction

**COMPLETED — 8 December 2026**

- [x] Understand the fundamentals of web searching.
- [x] Implement web searches using DDGS.
- [x] Understand HTTP requests and website responses.
- [x] Download web pages using Requests.
- [x] Extract readable content from HTML using Trafilatura.
- [x] Handle unsuccessful requests and extraction errors.
- [x] Build an interactive Python script for web searching and page extraction.

**Technologies:** DDGS, Requests, Trafilatura.

### Phase 3 — Source-Based Answer Generation

**COMPLETED**

- [x] Understand source-grounded AI responses.
- [x] Design prompts that restrict answers to supplied source material.
- [x] Structure retrieved information into numbered sources.
- [x] Include source titles, URLs and relevant content in prompts.
- [x] Implement source-based answer generation using Ollama.
- [x] Require citations to support generated claims.
- [x] Handle questions when supplied sources contain insufficient information.
- [x] Develop test questions to evaluate answer quality and source accuracy.

**Outcome:** Omega can generate answers grounded in extracted web content rather than relying entirely on pretrained knowledge.

### Phase 4 — Retrieval-Augmented Generation (RAG)

**COMPLETED**

- [x] Understand embeddings and semantic similarity.
- [x] Generate text embeddings using Sentence Transformers.
- [x] Understand vector dimensions and cosine similarity.
- [x] Implement text chunking with configurable chunk sizes and overlap.
- [x] Understand vector database fundamentals.
- [x] Integrate ChromaDB for vector storage.
- [x] Store documents, embeddings, unique IDs and metadata.
- [x] Implement semantic retrieval using vector similarity.
- [x] Retrieve relevant chunks for a user query.
- [x] Format retrieved chunks into structured source material.
- [x] Integrate retrieval with source-based answer generation.
- [x] Implement automated tests using Pytest.

**Technologies:** Sentence Transformers, ChromaDB, Pytest.

**Outcome:** Omega can transform extracted web content into searchable vector representations, retrieve relevant chunks and supply them to an LLM for source-grounded responses.

#### Phase 4 — Testing Results

| Test module | Tests passed |
|---|---:|
| Chunking | 5/5 |
| VectorStore | 4/4 |
| RAG pipeline | 4/4 |
| **Total** | **13/13** |

*The three test modules passed individually. Project-wide pytest discovery and import configuration were also investigated.*

### Phase 5 — Intelligent Query Routing & Research Pipeline

**COMPLETED — 17 December 2026**

- [x] Implement an LLM-based query router.
- [x] Distinguish between search-based and direct LLM questions.
- [x] Implement context-aware query rewriting.
- [x] Use recent conversation history to understand follow-up questions.
- [x] Integrate the existing RAG pipeline into the research workflow.
- [x] Implement a source quality review loop.
- [x] Allow alternative search queries when retrieved sources are inadequate.
- [x] Implement a direct LLM response review loop.
- [x] Introduce retry limits to prevent excessive review cycles.
- [x] Maintain conversation history and collected sources.
- [x] Integrate the different agents into a unified pipeline.

**Technologies:** Ollama, Python, ChromaDB, Sentence Transformers, DDGS.

**Outcome:** Omega can decide whether a question requires external research or can be answered directly. Search questions pass through query rewriting, retrieval and source review, while direct questions use a separate response review process.

### Phase 6 — Streamlit Interface & Performance

**COMPLETED — 18 December 2026**

- [x] Learn Streamlit's rerun model and session state.
- [x] Build a chat interface using Streamlit.
- [x] Connect the existing Phase 5 pipeline without redesigning its research logic.
- [x] Display user messages and final Omega responses.
- [x] Implement a loading indicator while Omega processes questions.
- [x] Display backend conversation history from `OmegaHistory.py`.
- [x] Display collected source history from `OmegaHistory.py`.
- [x] Add expandable source information with clickable links.
- [x] Implement friendly error handling and empty-response handling.
- [x] Apply consistent Ollama model and context settings.
- [x] Configure model keep-alive.
- [x] Limit router and rewriter conversation history.
- [x] Implement simple input pre-filters.
- [x] Add processing-stage timing.
- [x] Review resource loading and caching.
- [x] Verify the application runs locally through Streamlit.

**Technologies:** Streamlit, Python, Ollama.

**Outcome:** Omega now has a browser-based local interface connected to its existing research pipeline. Users can interact with the assistant, inspect backend conversation and source history, and receive responses with loading and error feedback.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Ollama | Local LLM execution |
| Llama 3.1 (8B) | Language model |
| DDGS | Web search |
| Requests | HTTP requests |
| Trafilatura | Web content extraction |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| Streamlit | Web interface |
| Pytest | Automated testing |
| Git & GitHub | Version control |

---

## Project Structure

```text
Random/
│
├── app.py
│
├── Scrach/
│   ├── Phase4/
│   │   ├── articlefortest.py
│   │   ├── chunking.py
│   │   ├── VectorStore.py
│   │   └── main_formated.py
│   │
│   ├── Phase5/
│   │   ├── askOmega3.py
│   │   ├── main_phase5.py
│   │   ├── router.py
│   │   ├── rewrite.py
│   │   ├── research_search_loop.py
│   │   ├── research_directLLM_loop.py
│   │   ├── OmegaHistory.py
│   │   └── config.py
│   │
│   └── Streamlit/
│       ├── app.py
│       └── pipeline.py
│
├── Tests/
│
├── requirements.txt
├── README.md
└── Phase5.jpeg
```

*This is a simplified representation of the main project files.*

---

## Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Random
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.1:8b
```

Ensure the Ollama service is running.

### 5. Launch Omega

Run from the project root:

```bash
python -m streamlit run Scrach/Streamlit/app.py --server.address localhost
```

The application will be available at:

```text
http://localhost:8501
```

---

## Key Engineering Concepts

Throughout development, the project explored:

- Local Large Language Models (LLMs)
- Prompt engineering and conversation context
- Web search and information extraction
- Embeddings and semantic similarity
- Vector databases and RAG
- Multi-agent workflows and query routing
- Response evaluation and retry mechanisms
- Python modular architecture
- Streamlit state management
- Performance measurement and optimisation
- Automated testing with Pytest

---

## Final Project Status

**All six development phases completed — 18 December 2026.**

Omega demonstrates the development of a local AI research assistant, from basic Python and LLM integration to web research, RAG, intelligent query routing and a browser-based interface.

This project was also a practical exercise in understanding how individual AI components can be combined into a larger application.

---

*Built as a personal learning and development project.*