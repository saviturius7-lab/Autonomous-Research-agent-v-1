"""Literature agent for retrieving relevant arXiv papers."""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)

try:
    import arxiv  # type: ignore
except Exception:  # pragma: no cover - import fallback path
    arxiv = None


class LiteratureAgent:
    """Searches arXiv and returns normalized paper metadata."""

    def search(self, query: str, max_results: int = 5) -> list[dict[str, Any]]:
        """Search papers by query with safe fallback to placeholder papers."""
        if arxiv is None:
            logger.warning("arxiv package unavailable; using deterministic fallback papers.")
            return self._fallback_papers(query, max_results)

        try:
            results = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.Relevance,
            )
            papers: list[dict[str, Any]] = []
            for result in results.results():
                papers.append(
                    {
                        "title": result.title.strip(),
                        "summary": result.summary.strip(),
                        "url": result.entry_id,
                        "published": str(result.published.date()) if result.published else None,
                        "authors": [author.name for author in result.authors],
                    }
                )

            if papers:
                return papers
            return self._fallback_papers(query, max_results)
        except Exception as exc:
            logger.warning("arXiv search failed for query '%s': %s", query, exc)
            return self._fallback_papers(query, max_results)

    @staticmethod
    def _fallback_papers(query: str, max_results: int) -> list[dict[str, Any]]:
        return [
            {
                "title": f"Fallback paper {idx + 1} about {query}",
                "summary": "Synthetic fallback summary used when arXiv access is unavailable.",
                "url": f"https://arxiv.org/search/?query={query.replace(' ', '+')}",
                "published": None,
                "authors": ["Fallback Author"],
            }
            for idx in range(max_results)
        ]
