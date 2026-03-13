"""Hypothesis generation agent powered by Gemini."""

from __future__ import annotations

import json
from typing import Any

from ai_scientist_system.core.gemini_client import GeminiClient


class HypothesisAgent:
    """Generates ML research hypotheses from papers."""

    def __init__(self) -> None:
        self.llm = GeminiClient()

    def generate(self, papers: list[dict[str, Any]]) -> list[dict[str, str]]:
        prompt = (
            "Based on these research papers, propose 3 novel, testable ML hypotheses. "
            "Return STRICT JSON as a list of objects with keys: "
            "hypothesis, rationale, experiment_plan.\n\n"
            f"Papers:\n{json.dumps(papers, indent=2)}"
        )

        raw = self.llm.generate(prompt)
        parsed = self._try_parse_json(raw)
        if parsed:
            return parsed

        # Fallback deterministic hypotheses when model output is unstructured.
        return [
            {
                "hypothesis": "Feature interactions among top-ranked variables improve F1 over single-feature baselines.",
                "rationale": "Recent papers frequently report gains from interaction-aware models in tabular tasks.",
                "experiment_plan": "Compare baseline RandomForest with engineered interaction features using 20 trials.",
            },
            {
                "hypothesis": "Class-balanced sampling improves minority class recall without major precision loss.",
                "rationale": "Imbalanced classification literature highlights sampling as a robust first-line intervention.",
                "experiment_plan": "Evaluate weighted and balanced sampling strategies across fixed models and seeds.",
            },
            {
                "hypothesis": "Shallow model ensembles can outperform a single tuned model under fixed compute budgets.",
                "rationale": "Ensembling often gives variance reduction, especially for medium-size tabular datasets.",
                "experiment_plan": "Train 5 low-cost models and aggregate predictions; compare against best single model.",
            },
        ]

    @staticmethod
    def _try_parse_json(raw: str) -> list[dict[str, str]]:
        raw = raw.strip()
        try:
            parsed = json.loads(raw)
        except Exception:
            return []
        if not isinstance(parsed, list):
            return []
        cleaned: list[dict[str, str]] = []
        for item in parsed:
            if not isinstance(item, dict):
                continue
            hypothesis = str(item.get("hypothesis", "")).strip()
            rationale = str(item.get("rationale", "")).strip()
            plan = str(item.get("experiment_plan", "")).strip()
            if hypothesis:
                cleaned.append(
                    {
                        "hypothesis": hypothesis,
                        "rationale": rationale,
                        "experiment_plan": plan,
                    }
                )
        return cleaned
