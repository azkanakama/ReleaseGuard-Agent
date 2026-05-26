# ReleaseGuard Agent

[![Status](https://img.shields.io/badge/status-public%20demo-blue)](.)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](.)
[![Mode](https://img.shields.io/badge/mode-mock--first-orange)](docs/mimo_integration.md)

> MiMo-powered terminal-first multi-agent release readiness intelligence.

## Core Problem

Product and engineering teams often prepare releases with scattered PRDs, QA notes, bug lists, changelogs, and unclear blocker ownership. ReleaseGuard Agent turns those messy release signals into structured readiness scores, blocker summaries, risk levels, and launch decision memos.

## Why MiMo

ReleaseGuard Agent is built around the MiMo V2.5 / V2.5 Pro family. The pipeline routes long-context tasks (multi-source synthesis, planning, judgment) to MiMo V2.5 Pro, and high-frequency structural extraction to MiMo V2.5. The terminal-first design keeps every agent inspectable: every step is observable in the console and on disk before any production wiring.

## Multi-Agent Pipeline

1. **PRD Reader Agent** — Loads and parses PRD sections, extracting goals, scope, acceptance criteria, and dependencies.
2. **Changelog Analyzer Agent** — Parses changelog entries to classify features, fixes, breaking changes, and migration notes.
3. **QA Signal Agent** — Summarizes QA notes into pass/fail signals, flaky tests, and environment gaps.
4. **Bug Risk Mapper Agent** — Maps bugs to severity tiers and identifies release-blocking risk clusters.
5. **Blocker Ownership Agent** — Assigns blocker ownership and escalates open unowned blockers.
6. **Release Readiness Scorer Agent** — Computes a readiness score from blockers, QA signals, and risk levels.
7. **Executive Release Memo Agent** — Generates an executive launch decision memo summarizing go/no-go signals.

A `Token Usage Tracker` records prompt and completion tokens per agent and prints a per-run ledger.

## Terminal Demo

```bash
python3 main.py
```

The demo runs in mock mode by default — no real API key required. Output is shaped for clear screenshot proof: project header, per-agent step, domain-specific findings, final summary, report path, token usage, and a safety note.

## Token Consumption Model

| Scope | Tokens |
|------|-------:|
| Daily | 36,000,000 |
| Monthly | 1,080,000,000 |
| Product-Organization scale | 4,000,000,000+ |

See [`docs/token_consumption.md`](docs/token_consumption.md) for the per-agent breakdown and why standard allocations may be insufficient at scale.

## Sample Reports

- `reports/sample_release_readiness_report.md`
- `reports/sample_blocker_map.md`
- `reports/sample_launch_risk_memo.md`
- `reports/sample_changelog_analysis.md`
- `reports/sample_executive_release_memo.md`

## Sample Data

- `data/sample_prd.md`
- `data/sample_changelog.md`
- `data/sample_qa_notes.md`
- `data/sample_bug_summary.json`
- `data/sample_release_checklist.json`
- `data/token_usage.json`

## Safety

- No credentials are required to run the public demo.
- No `.env` files are committed.
- No destructive autonomous actions are taken.
- Output is research support and assistant-grade analysis, not professional, legal, or financial advice.
- All demo data is mock data.

See [`docs/safety.md`](docs/safety.md).

## Quick Start

```bash
git clone https://github.com/azkanakama/ReleaseGuard-Agent.git
cd ReleaseGuard-Agent
cp .env.example .env   # leave MIMO_API_KEY blank to keep mock mode
python3 main.py
bash scripts/secret_scan.sh
```

## Proof Materials

Recommended captures for submission:

1. GitHub repo root.
2. `python3 main.py` terminal output.
3. Token usage block / `docs/token_consumption.md`.
4. A generated sample report from `reports/`.
5. `bash scripts/secret_scan.sh` passing.

## Roadmap

- **Phase 1** — Terminal demo and sample reports (this repo).
- **Phase 2** — Real MiMo API integration.
- **Phase 3** — Workspace and team usage.
- **Phase 4** — Scale and plugin ecosystem.

See [`docs/roadmap.md`](docs/roadmap.md).

## License

MIT — see [LICENSE](LICENSE).
