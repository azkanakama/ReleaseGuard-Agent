# Product Requirements Document — v2.4.0 Multi-Region Launch

## 1. Objective
Enable multi-region deployment for EU and APAC clusters to reduce end-user latency below 200ms p95.

## 2. Scope
- Infrastructure: new EU (Frankfurt) and APAC (Singapore) clusters.
- Auth: OAuth token refresh must work cross-region without race conditions.
- Dashboard: export must handle UTF-8/CSV encoding for multi-byte locales.
- API Gateway: geo-routing layer to direct users to nearest region.

## 3. Success Criteria
- p95 latency <200ms for EU/APAC users.
- Zero auth-related 401 spikes during token refresh.
- Dashboard export works for all locales (UTF-8 BOM).
- Graceful failover if one region is down (<5s detection, <30s switch).

## 4. Dependencies
- Cloud provider regional availability (confirmed).
- OAuth library update to v3.2 (PR #487 merged).
- DNS propagation for geo-routing (estimated 6h after config push).

## 5. Out of Scope
- Data residency compliance (Phase 2).
- On-premise deployment support.
- Mobile SDK changes.

## 6. Acceptance Criteria
- [ ] EU cluster passes load test at 10k rps.
- [ ] APAC cluster passes load test at 8k rps.
- [ ] Auth token refresh race condition resolved.
- [ ] Dashboard export passes UTF-8 test matrix.
- [ ] Failover detection <5s in chaos test.
