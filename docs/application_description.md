# Application Description — ReleaseGuard Agent

## Project Summary

ReleaseGuard Agent is a MiMo-powered terminal-first multi-agent release readiness system that analyzes PRDs, QA notes, changelogs, bug summaries, risk notes, and release checklists to generate launch readiness reports, blocker maps, and executive release memos.

## Problem

Product and engineering teams often prepare releases with scattered PRDs, QA notes, bug lists, changelogs, and unclear blocker ownership. ReleaseGuard Agent turns those messy release signals into structured readiness scores, blocker summaries, risk levels, and launch decision memos.

## Solution

A terminal-first multi-agent pipeline. The system ingests release readiness signals, routes them through specialized agents, tracks token usage per stage, and emits structured reports. The pipeline is deterministic in mock mode, which makes the demo reproducible without any external dependency.

## Multi-Agent Workflow

- PRD Reader Agent: Loads and parses PRD sections, extracting goals, scope, acceptance criteria, and dependencies.
- Changelog Analyzer Agent: Parses changelog entries to classify features, fixes, breaking changes, and migration notes.
- QA Signal Agent: Summarizes QA notes into pass/fail signals, flaky tests, and environment gaps.
- Bug Risk Mapper Agent: Maps bugs to severity tiers and identifies release-blocking risk clusters.
- Blocker Ownership Agent: Assigns blocker ownership and escalates open unowned blockers.
- Release Readiness Scorer Agent: Computes a readiness score from blockers, QA signals, and risk levels.
- Executive Release Memo Agent: Generates an executive launch decision memo summarizing go/no-go signals.

## MiMo Relevance

The pipeline is designed for the MiMo V2.5 / V2.5 Pro pair:

- **MiMo V2.5** — high-throughput extraction and structural classification stages.
- **MiMo V2.5 Pro** — long-context synthesis, judgment, and final summary stages.

A Token Usage Tracker provides per-agent cost visibility, which is necessary for production-scale operation.

## Expected Usage

- Daily: 36,000,000 tokens.
- Monthly: 1,080,000,000 tokens.
- Product-Organization scale: 4,000,000,000+ tokens per month.

## Proof Materials

Five recommended captures:

1. GitHub repo root.
2. Terminal `python3 main.py` output.
3. Token usage table.
4. A generated sample report.
5. `secret_scan.sh` passing.
