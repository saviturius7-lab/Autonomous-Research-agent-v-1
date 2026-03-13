"""Automated research report generation agent."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ai_scientist_system.core.gemini_client import GeminiClient


class ReportAgent:
    """Writes a scientific-style summary report from experiment records."""

    def __init__(self) -> None:
        self.llm = GeminiClient()

    def write(self, experiments: list[dict[str, Any]], output_path: Path | None = None) -> str:
        prompt = (
            "Write a concise scientific report with sections: Abstract, Methods, Results, "
            "Limitations, and Future Work based on these experiments.\n\n"
            f"Experiments:\n{json.dumps(experiments, indent=2)}"
        )
        report_text = self.llm.generate(prompt)

        if output_path is None:
            output_path = Path("artifacts/reports/final_research_report.md")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(report_text, encoding="utf-8")
        return report_text
