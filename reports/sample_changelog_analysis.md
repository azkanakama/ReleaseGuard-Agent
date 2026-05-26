# Changelog Analysis — v2.4.0

## Features (3)
- Multi-region deploy support (EU Frankfurt, APAC Singapore)
- Geo-routing layer in API gateway
- Region-aware health check endpoints

## Fixes (3)
- OAuth token refresh race condition
- Dashboard export CSV encoding
- API gateway cold start timeout

## Breaking Changes (1)
- /api/v1/legacy-auth deprecated (removal in v2.6.0)

## Security (2)
- TLS certificate rotation for EU/APAC
- Rate limiting on token refresh endpoint
