# Executive Release Memo — v2.4.0

## Decision: CONDITIONAL GO

**Summary:** v2.4.0 enables multi-region deployment for EU/APAC. Infrastructure is ready. Auth team has a fix for the token race condition pending cherry-pick. DNS propagation needs 6h lead time.

**Key Metrics:**
- Readiness: 78/100
- QA pass rate: 94%
- P0 blockers: 0
- P1 open: 1 (contained)

**Conditions for GO:**
1. OAuth hotfix cherry-picked to release branch by T-12h.
2. DNS config pushed by T-6h.
3. APAC load test re-run at 10k rps (nice-to-have, not blocking).

**Rollback Plan:** documented and tested. Region-by-region deactivation in <30s.
