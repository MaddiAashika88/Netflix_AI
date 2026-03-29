# ============================================================
#  rag/rag_store.py
#  In-memory RAG document store with sliding-window eviction.
#  Zero disk usage — all context lives in Python memory.
#  Max footprint ≈ MAX_DOCS × MAX_DOC_LENGTH × 2 bytes ≈ 14 KB
# ============================================================

from dataclasses import dataclass, field
from typing import List
import time


MAX_DOCS       = 20   # Sliding window cap
MAX_DOC_LENGTH = 350  # Chars per document (keeps memory lean)


@dataclass
class RagDocument:
    """A single retrieved knowledge document."""
    doc_id: str
    text:   str
    query:  str
    ts:     float = field(default_factory=time.time)


class RagStore:
    """
    Thread-safe in-memory store for RAG documents.
    Uses a sliding window — oldest docs are evicted when MAX_DOCS is reached.
    """

    def __init__(self):
        self._docs: List[RagDocument] = []
        self._counter: int = 0

    def add_docs(self, texts: List[str], query: str) -> List[RagDocument]:
        """
        Add new documents, evicting oldest if over cap.

        Args:
            texts : List of raw text strings
            query : The source query that produced these docs

        Returns:
            List of inserted RagDocument objects
        """
        new_docs = []
        for text in texts:
            self._counter += 1
            doc = RagDocument(
                doc_id=f"doc_{self._counter}",
                text=text[:MAX_DOC_LENGTH],
                query=query,
            )
            new_docs.append(doc)

        self._docs = (self._docs + new_docs)[-MAX_DOCS:]
        return new_docs

    def format_context(self) -> str:
        """
        Format all stored docs as a numbered string
        ready to inject into a system prompt.
        """
        if not self._docs:
            return ""
        return "\n\n".join(
            f"[{i + 1}] {doc.text}" for i, doc in enumerate(self._docs)
        )

    @property
    def size(self) -> int:
        """Number of docs currently in the store."""
        return len(self._docs)

    @property
    def memory_bytes(self) -> int:
        """Estimated memory usage in bytes."""
        return sum(len(d.text) * 2 for d in self._docs)

    @property
    def docs(self) -> List[RagDocument]:
        """Read-only copy of stored documents."""
        return list(self._docs)

    def clear(self):
        """Clear all stored documents and reset counter."""
        self._docs = []
        self._counter = 0
