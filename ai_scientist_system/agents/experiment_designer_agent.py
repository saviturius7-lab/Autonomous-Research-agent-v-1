"""Experiment designer agent."""

from __future__ import annotations

from typing import Any


class ExperimentDesigner:
    """Converts hypotheses into executable experiment specs."""

    def design(self, hypothesis: str | dict[str, Any]) -> dict[str, Any]:
        if isinstance(hypothesis, dict):
            text = str(hypothesis.get("hypothesis", "")).strip() or "generic tabular classification"
        else:
            text = str(hypothesis).strip() or "generic tabular classification"

        spec = {
            "hypothesis": text,
            "model": "RandomForest",
            "features": "all",
            "objective": "maximize_f1",
            "trials": 20,
            "hyperparameters": {"n_estimators": 200, "max_depth": None, "random_state": 42},
        }
        return spec
