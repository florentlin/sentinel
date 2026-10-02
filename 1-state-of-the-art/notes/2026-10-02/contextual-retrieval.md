# Contextual retrieval (2026-10-02)

*Read at the project owner's suggestion: the Anthropic article, and its cookbook notebook in a clone of `anthropics/claude-cookbooks` (commit d7265d6, 2026-09-28).*

| Key | URL read | Finding |
|---|---|---|
| anthropic-2024-contextual-retrieval | [anthropic.com/engineering/contextual-retrieval](https://www.anthropic.com/engineering/contextual-retrieval) | Published 2024-09-19. Before indexing, Claude 3 Haiku writes a 50–100-token context for each chunk from the whole document, held in the prompt cache. The context is prepended before embedding ("Contextual Embeddings") and before BM25 indexing ("Contextual BM25"). Top-20 retrieval failure rate (1 − recall@20), averaged over codebases, fiction, arXiv and science papers with Gemini Text 004 embeddings: 5.7% → 3.7% (−35%) with contextual embeddings, 2.9% (−49%) adding contextual BM25, 1.9% (−67%) adding a Cohere reranker. One-time cost: $1.02 per million document tokens (800-token chunks, 8k-token documents). Vendor study; it measures retrieval, not answer quality. |
| (same) | (same) | "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material), you can just include the entire knowledge base in the prompt that you give the model, with no need for RAG or similar methods." The contextualizer prompt can be tailored, "for example, including a glossary of key terms that might only be defined in other documents". |
| anthropic-cookbook-contextual | [claude-cookbooks: contextual-embeddings/guide.ipynb](https://github.com/anthropics/claude-cookbooks/blob/main/capabilities/contextual-embeddings/guide.ipynb) | 9 codebases, 248 queries with one golden chunk each; Voyage embeddings, BM25 in Elasticsearch, Cohere reranker; API cost "~$5-10". Pass@10: 87.15% baseline → 92.34% with contextual embeddings → 92.31% hybrid with contextual BM25 → 95.26% with reranking. Pass@20: 90.06% → 94.29% → 95.23% → 97.45%. |

## For the project

- Contextual retrieval finds the relevant passage more often. It does not decide which of two passages is valid: better recall can bring the superseded and the current version into the same context. Contradictions remain a matter of validity and authority (H2).
- The two combine: prepend each chunk or assertion's metadata (date, source, authority, status) to its context, and filter by status before injecting, as model v0 does (P3).
- A single project's knowledge base is often under 200,000 tokens. The article then recommends the whole base in the prompt with caching, which is condition B1 of the protocol. Retrieval pays off on larger corpora: agency-wide knowledge, past projects, skill libraries.
- Testable in E2 as an extra condition: contextual retrieval over the raw documents, against assertions filtered by validity.
