# Token Consumption — ReleaseGuard Agent

## Per-Agent Table

| Agent | Stage type | Token footprint |
|-------|-----------|-----------------|
| PRD Reader Agent | extraction or judgment | small to large |
| Changelog Analyzer Agent | extraction or judgment | small to large |
| QA Signal Agent | extraction or judgment | small to large |
| Bug Risk Mapper Agent | extraction or judgment | small to large |
| Blocker Ownership Agent | extraction or judgment | small to large |
| Release Readiness Scorer Agent | extraction or judgment | small to large |
| Executive Release Memo Agent | extraction or judgment | small to large |

## Daily Usage

Estimated daily run volume: **36,000,000 tokens**.

## Monthly Usage

Steady-state monthly volume: **1,080,000,000 tokens**.

## Scale Usage

Product-Organization scale projected monthly volume: **4,000,000,000+ tokens**.

## Why Max-Tier Helps

The long-context synthesis and judgment agents in this pipeline are MiMo V2.5 Pro candidates. A standard allocation is comfortable for the public demo, but product organization-scale rollout pushes the long-context stages well beyond a non-Max tier in steady state.

## Why Standard Allocation May Be Insufficient

- Long, multi-source inputs at the Pro stages.
- Frequent reruns for QA and human-in-the-loop review.
- Burst patterns at month-end / incident windows.
