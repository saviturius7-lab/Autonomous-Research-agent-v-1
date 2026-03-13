# Governed Autonomous AI Scientist System

A modular Python 3.10+ autonomous research pipeline that performs:

1. Paper search on arXiv
2. LLM-based hypothesis generation
3. Experiment design
4. Experiment execution
5. Self-critique loop
6. Persistent memory updates
7. Automated research report writing

## Architecture

```
AI Scientist System
├── Literature Agent (arXiv paper search)
├── Hypothesis Agent (Gemini-backed idea generation)
├── Experiment Designer (experiment specs)
├── Experiment Runner (executes experiments)
├── Critic Agent (self-critique feedback)
├── Memory Store (papers/hypotheses/experiments/results)
└── Report Agent (auto scientific report)
```

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

Outputs:
- `memory/papers.json`
- `memory/hypotheses.json`
- `memory/experiments.json`
- `memory/results.json`
- `artifacts/reports/final_research_report.md`
- `artifacts/reports/research_summary.json`

## Notes

- arXiv search requires network access.
- Gemini usage is optional. If Gemini API keys are missing (`GEMINI_API_KEY` or `GEMINI_KEY_1..4`), the system falls back to deterministic local responses, so the pipeline still runs without errors.
