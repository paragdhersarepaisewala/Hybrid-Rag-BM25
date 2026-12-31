# Hybrid RAG Q&A Application

A Streamlit application for document-grounded Q&A. It combines local Chroma DB semantic retrieval with session-scoped BM25 keyword search, reciprocal-rank fusion, optional Hugging Face cross-encoder reranking, and context-budgeted prompts. Answers can be generated with Gemini or a local OpenAI-compatible inference server.

## Requirements

- Python 3.11+ (3.x)
- A Gemini API key (optional when using a local model)
- A locally running OpenAI-compatible inference server, such as LM Studio, when using local inference

## Setup on Windows

```powershell
.\setup.ps1
```

Edit `.env` if you want to customize settings. Set `GEMINI_API_KEY` to use Gemini; it may remain blank when selecting a local model. Local Chroma DB stores vectors on disk under `CHROMA_PERSIST_DIR` (defaults to `.chroma`) with no API key required.

Start the app:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Usage

1. Start the local inference server if you plan to use it. Set `LOCAL_OPENAI_BASE_URL` and `LOCAL_MODEL_NAME` to match that server.
2. Upload PDF, DOCX, TXT, or Markdown documents and choose **Index selected files**.
3. Select Gemini or the local OpenAI-compatible model, then ask questions in the chat.
4. Keep **Include BM25 keyword search** enabled for hybrid keyword + semantic retrieval, or turn it off for Chroma-only semantic search. Optionally enter an exact filename filter or enable cross-encoder reranking.

The app cleans extracted text, splits it into overlapping chunks, stores vectors and source/page metadata in a per-session local Chroma DB collection, and performs BM25 against documents indexed in the current Streamlit session. Chat history is maintained for the current browser session. The source list is displayed with each answer. The reranker downloads its model on first use.

## Configuration

See `.env.example` for all supported environment variables. The private `.env` file and `.chroma/` directory are ignored by Git. Never commit API keys.

## Retrieval details

BM25 and Chroma candidates are merged with reciprocal-rank fusion. BM25 uses a code-aware tokenizer that normalizes case, strips Markdown backticks and surrounding punctuation, removes common stopwords, and preserves hyphenated/dotted identifiers (like `DB-CHROMA-3140` or `CLAUSE-11.4(b)`). Queries containing code-like identifiers give equal weight to BM25 and Chroma; pure natural-language queries prioritize Chroma semantic matches. Source filtering is applied to both retrievers. Enabling the optional cross-encoder reranker re-scores fused candidates before context selection observes the configured approximate token budget and result limit.

See [docs/RETRIEVAL_CHALLENGES.md](docs/RETRIEVAL_CHALLENGES.md) for benchmark results, root-cause analysis, and lessons learned.
