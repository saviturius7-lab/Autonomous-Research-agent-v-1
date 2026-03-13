"""Critic agent for self-improving research loop."""

from __future__ import annotations

import json
from typing import Any

from ai_scientist_system.core.gemini_client import GeminiClient


class CriticAgent:
    """Critiques experiment outcomes and suggests improvements."""

    def __init__(self) -> None:
        self.llm = GeminiClient()

    def critique(self, experiment_result: dict[str, Any]) -> dict[str, Any]:
        prompt = (
            "Evaluate this ML experiment result and provide: "
            "1) summary, 2) weaknesses, 3) three concrete improvements. "
            "Return STRICT JSON with keys: summary, weaknesses, improvements.\n\n"
            f"Result:\n{json.dumps(experiment_result, indent=2)}"
        )
        raw = self.llm.generate(prompt)

        try:
            parsed = json.loads(raw)
            if isinstance(parsed, dict):
                return {
                    "summary": str(parsed.get("summary", "")).strip(),
                    "weaknesses": parsed.get("weaknesses", []),
                    "improvements": parsed.get("improvements", []),
                }
        except Exception:
            pass

        metrics = experiment_result.get("metrics", {})
        f1 = float(metrics.get("f1", 0.0) or 0.0)
        weaknesses: list[str] = []
        if f1 < 0.8:
            weaknesses.append("F1 is below target threshold of 0.80.")
        if float(metrics.get("precision", 0.0) or 0.0) < float(metrics.get("recall", 0.0) or 0.0):
            weaknesses.append("Precision lags recall, indicating false positives.")

        improvements = [
            "Tune depth and estimator count with cross-validation.",
            "Perform feature selection to reduce noisy inputs.",
            "Test class weighting to balance precision and recall.",
        ]

        return {
            "summary": "Heuristic critique generated because LLM output was unavailable or unstructured.",
            "weaknesses": weaknesses,
            "improvements": improvements,
        }
