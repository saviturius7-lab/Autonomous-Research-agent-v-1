"""Experiment runner agent.

This lightweight runner simulates experiment outcomes deterministically so the
pipeline can execute end-to-end without external services.
"""

from __future__ import annotations

import hashlib
from typing import Any


class ExperimentRunner:
    """Runs experiment specs and returns metrics."""

    def run(self, experiment_spec: dict[str, Any]) -> dict[str, Any]:
        key = f"{experiment_spec.get('hypothesis','')}|{experiment_spec.get('model','')}"
        digest = hashlib.md5(key.encode("utf-8")).hexdigest()
        score_seed = int(digest[:6], 16) / 0xFFFFFF

        accuracy = 0.72 + (0.20 * score_seed)
        precision = max(0.0, min(1.0, accuracy - 0.03))
        recall = max(0.0, min(1.0, accuracy - 0.01))
        f1 = 2 * (precision * recall) / (precision + recall)

        return {
            "experiment": experiment_spec,
            "status": "completed",
            "metrics": {
                "accuracy": round(accuracy, 4),
                "precision": round(precision, 4),
                "recall": round(recall, 4),
                "f1": round(f1, 4),
            },
            "notes": "Simulated deterministic execution",
        }
