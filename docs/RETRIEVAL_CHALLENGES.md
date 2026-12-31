# Retrieval Challenges, Root Causes, and Fixes

This document records the real problems I hit while building and testing the **Hybrid RAG Q&A Application**, the measurements I collected, and how I fixed each issue.

---

## 1. Benchmark Setup

To test the app realistically (not on tiny toy paragraphs), I created 3 large Markdown test documents in `sample_docs/` totaling **51,443 bytes (7,003 words / 86 chunks)** at `CHUNK_SIZE=900`, `CHUNK_OVERLAP=150`:

- `error_codes_and_debugging.md` (48 chunks) — error codes including near-duplicates like `ERR-AUTH-4012` vs `ERR-AUTH-4021` and `DB-CHROMA-3140`.
- `company_policies.md` (18 chunks) — policies, leave, security, incident response, and approval codes like `EXP-INTL-04`.
- `legal_terms_and_compliance.md` (20 chunks) — MSA, SLA, GDPR/DPDP terms, and clause IDs like `CLAUSE-11.4(b)` and `CLAUSE-7.4`.

Stack tested:
- Embeddings: `BAAI/bge-small-en-v1.5` (local CPU)
- Vector store: local Chroma DB (cosine HNSW)
- Keyword search: `BM25Retriever`
- Reranker: `cross-encoder/ms-marco-MiniLM-L-6-v2`
- Generator: `gemini-2.5-flash`

---

## 2. Main Challenge: Hybrid BM25 Actually Hurt Accuracy at First

### Problem I Faced
When I ran the first real benchmark comparing **BM25 OFF (Chroma only)** vs **BM25 ON (Hybrid RRF)** with `RETRIEVAL_RESULTS=4`:

- **Chroma only (BM25 OFF):** **5 / 5 (100%)** right.
- **Hybrid (BM25 ON):** **3 / 6 (50%)** right — **worse than vector-only search**.

Specifically, BM25 ON failed on:
1. `Compare ERR-AUTH-4012 vs ERR-AUTH-4021.` — missed `ERR-AUTH-4012` completely.
2. `What approval is needed for EXP-INTL-04 and what is CLAUSE-11.4(b)?` — Gemini replied that neither existed in the context.
3. `What happens if I lose my work laptop while traveling?` — missed the 1-hour report / 30-minute remote wipe policy and only returned the BYOD phone wipe rule.

This was the opposite of what hybrid RAG is supposed to do.

### Root Cause
Inspecting the raw tokens and BM25 rankings exposed three separate issues:

1. **Broken default tokenizer in `BM25Retriever`:**
   - By default, `langchain_community`'s `BM25Retriever` splits text with Python's whitespace `str.split()`. It is **case-sensitive**, **keeps punctuation and Markdown backticks**, and **keeps stopwords**.
   - In the Markdown docs, identifiers appeared in backticks (`` `EXP-INTL-04` ``, `` `CLAUSE-11.4(b)` ``, `` `ERR-AUTH-4012` ``).
   - In user queries, identifiers had trailing punctuation (`ERR-AUTH-4021.`, `CLAUSE-11.4(b)?`).
   - So exact codes failed to match at all. BM25's top-4 results literally contained **zero** target codes on both query #2 and query #3.
2. **Stopword noise + equal 50/50 RRF weight:**
   - Common words like `is`, `for`, `and`, `what` matched unrelated chunks.
   - `_reciprocal_rank_fusion` weighted BM25 and Chroma equally (`1.0` each), so noisy BM25 #1/#2 ranks pushed Chroma's correct chunks out of the final top 4.
3. **Vocabulary mismatch on paraphrased queries (top-4 cutoff):**
   - On `"What happens if I lose my work laptop while traveling?"`, the policy used `"lost devices"` rather than `"lose"` or `"laptop"`, while unrelated sections used `"traveling"` and `"laptops"`.
   - The unrelated travel chunk appeared in both Chroma (#6) and BM25 (#3), letting RRF push it ahead of Chroma's #4 hit (the actual lost-device policy).

### How I Fixed It

1. **Code-aware BM25 tokenizer (`_tokenize_bm25` in `rag_engine.py`):**
   - Lowercases all text.
   - Uses regex `r"[a-z0-9]+(?:[-_./][a-z0-9]+)*(?:\([a-z0-9]+\))?"` to strip Markdown backticks and surrounding punctuation while keeping compound identifiers intact (`db-chroma-3140`, `err-auth-4021`, `clause-11.4(b)`).
   - Also emits split sub-parts (`db`, `chroma`, `3140`) so partial code lookups still match.
   - Filters common English stopwords and stray single letters.
   - Passed directly into `BM25Retriever.from_documents(..., preprocess_func=_tokenize_bm25)`.
   - Result: BM25 immediately ranked all target codes in **ranks #1–#3** on queries #1, #2, and #3.

2. **Identifier-aware weighted RRF (`_reciprocal_rank_fusion` + `_has_identifier_token`):**
   - When the query contains an identifier/code token (digits, `-`, or `_`), BM25 and Chroma stay balanced (`weights=[1.0, 1.0]`).
   - On pure natural-language/paraphrased queries with no codes, BM25 weight drops to `0.5` so weak keyword overlaps do not overpower semantic matches.

3. **Cross-encoder reranking for final precision (`cross-encoder/ms-marco-MiniLM-L-6-v2`):**
   - On the tricky paraphrased laptop query (#4), the right chunk was in the fused candidate pool but just outside the top 4.
   - Enabling the built-in cross-encoder reranker evaluates `(question, chunk)` pairs jointly and promoted the 1-hour / 30-minute lost-laptop policy from outside the top 4 straight to **rank #1**.

### Before vs After Results

| # | Query | Chroma Only | Hybrid Before Fix | Hybrid After Tokenizer Fix | Hybrid + Reranker |
| :- | :--- | :-: | :-: | :-: | :-: |
| 1 | `DB-CHROMA-3140` debug & severity | PASS | PASS (noisy extra source) | PASS (clean) | PASS |
| 2 | Compare `ERR-AUTH-4012` vs `ERR-AUTH-4021` | PASS | **FAIL** | PASS | PASS |
| 3 | `EXP-INTL-04` & `CLAUSE-11.4(b)` | PASS | **FAIL** | PASS | PASS |
| 4 | Lost work laptop while traveling (paraphrase) | PASS | **FAIL** | **FAIL** | **PASS (#1)** |
| 5 | Internal & external breach timelines | PASS | PASS | PASS | PASS |
| 6 | Filename filter: trade secret confidentiality | *(not run)* | PASS | PASS | PASS |
| **Total** | | **5 / 5** | **3 / 6 (50%)** | **5 / 6 (83%)** | **6 / 6 (100%)** |

---

## 3. Other Technical Challenges I Solved

### Cloud Vector DB Dependency → Local Chroma DB
- **Problem:** The initial version used Pinecone, requiring a cloud API key and external index even for local testing.
- **Fix:** Replaced `langchain-pinecone` and `pinecone` with local persistent `langchain-chroma` / `chromadb` (`CHROMA_PERSIST_DIR=.chroma`, cosine HNSW space, per-session collections).

### Python 3.14 Compatibility
- **Problem:** `langchain-pinecone` blocked Python 3.14, failing setup on my machine (Python 3.14.11).
- **Fix:** Moving to `chromadb 1.5.9` (`cp39-abi3` wheel), `langchain-chroma 1.2.0`, `torch 2.16.0`, and `streamlit 1.69.0` allowed clean setup and all unit tests to pass directly on Python 3.14.11. Updated `setup.ps1` accordingly.

### Windows File Locking With Local Chroma
- **Problem:** On Windows, deleting a temporary Chroma directory while the client handle is still open in the same process triggers `PermissionError: [WinError 32]` on `data_level0.bin`.
- **Note:** Documented as `DB-CHROMA-3140` / Windows handle behavior — avoid running multiple concurrent writers against the same local `.chroma/` folder and close handles before deleting directories.

### Dependency Warnings & Model Behavior
- `langchain_community` logs a deprecation warning on `BM25Retriever` (good future cleanup: replace with a small direct `rank_bm25.BM25Okapi` wrapper so there is zero `langchain-community` dependency).
- `gemini-2.5-flash` logs a harmless warning that `temperature` is ignored because that model uses fixed sampling defaults.

---

## 4. Verification Checklist

- Unit tests (`tests/test_rag_engine.py`): **8 / 8 passing** (`test_bm25_tokenizer_preserves_codes_and_strips_markdown_noise` and `test_identifier_detection_and_weighted_rrf` added).
- End-to-end eval against 86 real chunks, local Chroma DB, `BAAI/bge-small-en-v1.5`, `ms-marco-MiniLM-L-6-v2`, and `gemini-2.5-flash`: **6 / 6 passing** with hybrid + reranking.

---

## 5. Short Summary You Can Reuse for Interviews or Applications

> When I benchmarked my Hybrid RAG app on 86 chunks of error codes, company policies, and legal clauses, BM25 hybrid search actually scored worse than vector-only search at first (3/6 vs 5/5). I traced it to `BM25Retriever`'s default `.split()` tokenizer keeping Markdown backticks, punctuation, and stopwords, which caused exact codes like `EXP-INTL-04` and `CLAUSE-11.4(b)` to miss completely while noisy keyword hits pushed good semantic chunks out of the top 4 during RRF. I fixed it by writing a code-aware tokenizer that preserves hyphenated/dotted IDs and drops stopwords, adding identifier-aware RRF weights, and verifying with cross-encoder reranking—bringing hybrid accuracy to 6/6 with unit tests covering the fix.
