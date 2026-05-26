# QA Notes — v2.4.0 Release Testing

## Test Environment
- EU cluster: Frankfurt, 3-node, k8s 1.29
- APAC cluster: Singapore, 3-node, k8s 1.29
- Test accounts: 200 synthetic users per region

## Test Results Summary
- Total test cases: 66
- Passed: 62 (94%)
- Flaky: 3 (export CSV large-file test — intermittent timeout)
- Failed: 1 (legacy-auth redirect — known, deprecated path, not blocking)

## Key Test Suites
- Payment flow regression: 47/47 PASSED
- OAuth login redirect: 12/12 PASSED
- Multi-region failover: 8/8 PASSED (<3.2s detection, <22s switch)
- Dashboard export: 4/5 (1 flaky — large CSV >50MB timeout)
- API gateway geo-routing: 9/9 PASSED

## Flaky Tests
1. test_export_large_csv_50mb — passes 3/5 runs, timeout on slow CI runners
2. test_concurrent_token_refresh — passes 4/5 runs, timing-dependent
3. test_region_failover_chaos — passes 4/5 runs, depends on DNS TTL

## Environment Gaps
- APAC latency test only ran in staging, not production mirror
- Load test capped at 8k rps (target is 10k for EU)
