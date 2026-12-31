import os
import unittest
from unittest.mock import patch

from langchain_core.documents import Document

from rag_engine import (
    _chroma_filter,
    _filter_documents,
    _has_identifier_token,
    _reciprocal_rank_fusion,
    _select_context,
    _tokenize_bm25,
    answer_question,
    clean_text,
    retrieve_context,
)


class RagEngineTests(unittest.TestCase):
    def test_clean_text_removes_controls_and_normalizes_whitespace(self):
        self.assertEqual(
            clean_text("  A\x00  sentence.\n\n\nNext line.  "),
            "A sentence.\n\nNext line.",
        )

    def test_reciprocal_rank_fusion_merges_duplicate_chunks(self):
        first = Document(page_content="first", metadata={"source": "a.txt"})
        second = Document(page_content="second", metadata={"source": "b.txt"})

        fused = _reciprocal_rank_fusion([[first, second], [second, first]], limit=2)

        self.assertEqual(len(fused), 2)
        self.assertEqual({document.page_content for document in fused}, {"first", "second"})

    def test_context_selection_obeys_budget_and_result_limit(self):
        too_large = Document(page_content="x" * 24)
        fits = Document(page_content="y" * 8)
        another = Document(page_content="z" * 8)

        with patch.dict(os.environ, {"CONTEXT_TOKEN_BUDGET": "4"}):
            selected = _select_context([too_large, fits, another], limit=2)

        self.assertEqual(selected, [fits, another])

    def test_source_filter_matches_exact_filename(self):
        matching = Document(page_content="match", metadata={"source": "Guide.pdf"})
        other = Document(page_content="other", metadata={"source": "guide.pdf"})

        selected = _filter_documents([matching, other], "Guide.pdf")

        self.assertEqual(selected, [matching])

    def test_bm25_tokenizer_preserves_codes_and_strips_markdown_noise(self):
        doc_tokens = _tokenize_bm25("See `ERR-AUTH-4021` and `CLAUSE-11.4(b)` for details.")
        query_tokens = _tokenize_bm25("Compare ERR-AUTH-4021. and CLAUSE-11.4(b)?")

        self.assertIn("err-auth-4021", doc_tokens)
        self.assertIn("err-auth-4021", query_tokens)
        self.assertIn("4021", doc_tokens)
        self.assertIn("clause-11.4(b)", doc_tokens)
        self.assertIn("clause-11.4(b)", query_tokens)
        self.assertNotIn("and", query_tokens)
        self.assertNotIn("for", doc_tokens)

    def test_identifier_detection_and_weighted_rrf(self):
        self.assertTrue(_has_identifier_token("Debug DB-CHROMA-3140"))
        self.assertTrue(_has_identifier_token("What is CLAUSE-11.4(b)?"))
        self.assertFalse(_has_identifier_token("What happens if I lose my laptop?"))

        bm25_only = Document(page_content="keyword", metadata={"source": "a.txt"})
        semantic_only = Document(page_content="semantic", metadata={"source": "b.txt"})
        fused = _reciprocal_rank_fusion([[bm25_only], [semantic_only]], limit=2, weights=[0.5, 1.0])
        self.assertEqual(fused[0], semantic_only)

    def test_chroma_filter_uses_exact_source_match(self):
        self.assertEqual(_chroma_filter("Guide.pdf"), {"source": {"$eq": "Guide.pdf"}})
        self.assertIsNone(_chroma_filter(None))

    def test_answer_question_returns_exact_chunk_citations(self):
        from langchain_core.runnables import RunnableLambda

        captured = {}

        def fake_model(prompt_value):
            captured["prompt"] = prompt_value.to_string()
            return "Approved by VP [1]."

        docs = [
            Document(
                page_content="EXP-INTL-04 requires VP approval.",
                metadata={"source": "policy.md", "start_index": 120},
            ),
            Document(
                page_content="Other detail in the same file.",
                metadata={"source": "policy.md", "start_index": 900},
            ),
        ]
        result = answer_question(
            question="Who approves EXP-INTL-04?",
            documents=docs,
            history=[],
            model=RunnableLambda(fake_model),
        )

        self.assertEqual(len(result["sources"]), 2)
        self.assertEqual(result["sources"][0]["id"], 1)
        self.assertEqual(result["sources"][0]["excerpt"], "EXP-INTL-04 requires VP approval.")
        self.assertIn("[1] policy.md, chars 120-153", result["sources"][0]["label"])
        self.assertIn("[2] policy.md, chars 900-930", captured["prompt"])

    def test_hybrid_retrieval_includes_bm25_keyword_matches(self):
        keyword_match = Document(
            page_content="quasar keyword appears in this document",
            metadata={"source": "keyword.txt"},
        )
        semantic_match = Document(
            page_content="a separate semantic result",
            metadata={"source": "semantic.txt"},
        )

        class FakeVectorStore:
            def similarity_search(self, question, k, filter):
                return [semantic_match]

        results = retrieve_context(
            question="quasar keyword",
            documents=[keyword_match],
            vector_store=FakeVectorStore(),
            use_bm25=True,
        )

        self.assertIn(keyword_match, results)
        self.assertIn(semantic_match, results)


if __name__ == "__main__":
    unittest.main()
