"""Main orchestrator for the autonomous research pipeline."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from ai_scientist_system.agents import (
    CriticAgent,
    ExperimentDesigner,
    ExperimentRunner,
    HypothesisAgent,
    LiteratureAgent,
    ReportAgent,
)
from ai_scientist_system.core.memory_store import load_memory, save_memory


logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")
logger = logging.getLogger(__name__)


def run(query: str = "machine learning feature engineering", max_papers: int = 5, max_hypotheses: int = 3) -> dict[str, Any]:
    literature_agent = LiteratureAgent()
    hypothesis_agent = HypothesisAgent()
    designer = ExperimentDesigner()
    runner = ExperimentRunner()
    critic = CriticAgent()
    reporter = ReportAgent()

    logger.info("Step 1/7: Searching arXiv papers for query: %s", query)
    papers = literature_agent.search(query=query, max_results=max_papers)
    save_memory("papers", papers)

    logger.info("Step 2/7: Generating hypotheses")
    hypotheses = hypothesis_agent.generate(papers)[:max_hypotheses]
    save_memory("hypotheses", hypotheses)

    logger.info("Step 3/7: Designing and running experiments")
    experiments: list[dict[str, Any]] = []
    results: list[dict[str, Any]] = []
    critiques: list[dict[str, Any]] = []

    for idx, hypothesis in enumerate(hypotheses, start=1):
        logger.info("Processing hypothesis %d/%d", idx, len(hypotheses))

        experiment_spec = designer.design(hypothesis)
        experiments.append(experiment_spec)

        result = runner.run(experiment_spec)
        results.append(result)

        feedback = critic.critique(result)
        critiques.append(feedback)

    save_memory("experiments", experiments)
    save_memory("results", [{"result": r, "critique": c} for r, c in zip(results, critiques)])

    logger.info("Step 4/7: Writing final report")
    final_report = reporter.write([{"result": r, "critique": c} for r, c in zip(results, critiques)])

    summary = {
        "query": query,
        "papers_found": len(papers),
        "hypotheses_generated": len(hypotheses),
        "experiments_run": len(results),
        "top_result": max(results, key=lambda x: x.get("metrics", {}).get("f1", 0), default=None),
        "report_path": "artifacts/reports/final_research_report.md",
    }

    out = Path("artifacts/reports/research_summary.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # Also keep a rolling history in memory.
    history = load_memory("run_history", default=[])
    if not isinstance(history, list):
        history = []
    history.append(summary)
    save_memory("run_history", history)

    logger.info("Pipeline complete. Summary saved to %s", out)
    return {"summary": summary, "report": final_report}


if __name__ == "__main__":
    run()
