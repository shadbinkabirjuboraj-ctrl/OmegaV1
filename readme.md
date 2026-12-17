# Omega — Local AI Research Assistant

**Omega** is a Python-based local AI research assistant built with Ollama. The project is designed to evolve from a basic conversational assistant into a research assistant capable of searching the web, extracting information, generating source-based answers, and retrieving relevant knowledge using Retrieval-Augmented Generation (RAG).

The project is being developed incrementally, with each phase focusing on specific concepts, practical implementation, and testing.

---
# Omega

## System Architecture

![Omega Architecture](Phase5.jpeg)

## Development Roadmap

### Phase 0 — Python & Development Foundations

<kbd>COMPLETED — 1 December 2026</kbd>

- [x] Set up Python, Git, PyCharm and a virtual environment.
- [x] Understand prompt construction, chat history and user input handling.
- [x] Implement file handling and exception handling.
- [x] Learn package installation and dependency management.
- [x] Understand lists, dictionaries, functions, return values and `try/except`.

### Phase 1 — Local LLM & Conversational AI

<kbd>COMPLETED — 6 December 2026</kbd>

- [x] Study system prompts and user prompts in detail.
- [x] Understand LLM conversations, message roles and conversation context.
- [x] Integrate Ollama with Python.
- [x] Build a responsive local AI assistant.
- [x] Implement conversation history and memory within the active session.
- [x] Implement commands for managing conversations.
- [x] Handle exceptions and model responses.

**Technologies:** Python, Ollama, Llama 3.1 (8B).

### Phase 2 — Web Search & Information Extraction

<kbd>COMPLETED — 8 December 2026</kbd>

- [x] Understand the fundamentals of web searching.
- [x] Implement web searches using DDGS.
- [x] Understand HTTP requests and website responses.
- [x] Download web pages using Requests.
- [x] Extract readable content from HTML using Trafilatura.
- [x] Handle unsuccessful requests and extraction errors.
- [x] Build an interactive Python script for web searching and page extraction.

**Technologies:** DDGS, Requests, Trafilatura.

### Phase 3 — Source-Based Answer Generation

<kbd>COMPLETED</kbd>

- [x] Understand the fundamentals of source-grounded AI responses.
- [x] Design prompts that restrict answers to supplied source material.
- [x] Structure retrieved information into numbered sources.
- [x] Include source titles, URLs and relevant content in the prompt.
- [x] Implement source-based answer generation using Ollama.
- [x] Require citations to support generated claims.
- [x] Handle questions when the supplied sources do not contain sufficient information.
- [x] Develop test questions to evaluate answer quality and source accuracy.

**Outcome:** Omega can receive extracted web content and generate answers grounded in the supplied sources, rather than relying entirely on its pretrained knowledge.

### Phase 4 — Retrieval-Augmented Generation (RAG)

<kbd>COMPLETED</kbd>

- [x] Understand embeddings and semantic similarity.
- [x] Generate text embeddings using Sentence Transformers.
- [x] Understand vector dimensions and cosine similarity.
- [x] Implement text chunking with configurable chunk sizes and overlap.
- [x] Understand vector database fundamentals.
- [x] Integrate ChromaDB for vector storage.
- [x] Store documents, embeddings, unique IDs and metadata.
- [x] Implement semantic retrieval using vector similarity.
- [x] Retrieve the most relevant chunks for a user query.
- [x] Format retrieved chunks into structured source material.
- [x] Integrate retrieval with Omega's source-based answer generation.
- [x] Implement automated tests using Pytest.

**Technologies:** Sentence Transformers, ChromaDB, Pytest.

**Outcome:** Omega now has a RAG pipeline that transforms extracted web content into searchable vector representations, retrieves relevant chunks and supplies them to the LLM for source-grounded responses.

#### Phase 4 — Testing Results

| Test module | Tests passed |
|---|---:|
| Chunking | 5/5 |
| VectorStore | 4/4 |
| RAG pipeline | 4/4 |
| **Total** | **13/13** |

*The three test modules passed individually. Project-wide pytest discovery and import configuration were also investigated.*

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
| Pytest | Automated testing |
| Git & GitHub | Version control |

---

## Project Direction

Omega is being developed as a modular, locally running AI research assistant.

Each development phase builds on the previous one, focusing on understanding the underlying concepts before integrating them into the project.

**Current status:** Phase 4 completed. Phase 5 is next.

---

*This is an ongoing learning and development project. Features and architecture may evolve as new phases are completed.*