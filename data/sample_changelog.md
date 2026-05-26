# Changelog — v2.4.0

## [2.4.0] - 2026-05-25

### Added
- feat: multi-region deploy support for EU (Frankfurt) and APAC (Singapore) clusters
- feat: geo-routing layer in API gateway
- feat: region-aware health check endpoints

### Fixed
- fix: OAuth token refresh race condition when multiple regions issue tokens simultaneously
- fix: dashboard export CSV encoding for CJK and emoji characters
- fix: API gateway timeout on cold start (increased from 5s to 15s)

### Changed
- chore: upgrade OAuth library to v3.2
- chore: update infra Terraform modules for multi-region

### Deprecated
- breaking: /api/v1/legacy-auth endpoint deprecated (scheduled removal v2.6.0)

### Security
- sec: rotate TLS certificates for EU/APAC clusters
- sec: add rate limiting to token refresh endpoint (100/min per user)
