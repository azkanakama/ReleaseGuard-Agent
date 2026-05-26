# Launch Risk Memo — v2.4.0

## Risk Level: Medium

### Open Risks
1. **OAuth token race (P1):** Fix exists in PR #512, needs cherry-pick to release branch.
   - Mitigation: manual token refresh fallback documented.
2. **DNS propagation (P1):** Config push scheduled T-6h before launch.
   - Mitigation: phased rollout with region-by-region activation.
3. **Export CSV flaky (P2):** Intermittent timeout on >50MB files.
   - Mitigation: document file size limit in release notes.

### Contained Risks
- APAC load test only at 8k rps (target 10k): acceptable for soft launch.
- Dashboard perf regression: affects <2% of users with >10k records.
