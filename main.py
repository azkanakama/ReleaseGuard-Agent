"""ReleaseGuard Agent — terminal demo entrypoint."""
from __future__ import annotations
import sys, pathlib
from config import load_config
from token_tracker import TokenLedger
from orchestrator import run_pipeline


BANNER = r"""
=====================================================
 ReleaseGuard Agent  -  release readiness system
=====================================================
"""


def main() -> int:
    cfg = load_config()
    print(BANNER)
    print(f"Mock Mode: {'ON' if not cfg.has_real_credentials else 'OFF'}  (no real API key required)")
    print(f"Model     : {cfg.model}")
    print(f"Pro Model : {cfg.pro_model}")
    print()

    ledger = TokenLedger()
    result = run_pipeline(cfg, ledger)

    print(f"Release name          : {result['release_name']}")
    print(f"Version               : {result['version']}")
    print()
    print(f"PRD sections parsed   : {result['prd_sections']}")
    print(f"Changelog highlights  : {result['changelog_highlights']}")
    for h in result['changelog_highlights_list']:
        print(f"  - {h}")
    print(f"QA issues found       : {result['qa_issues']}")
    for q in result['qa_signals']:
        print(f"  - {q}")
    print()
    print(f"Blocker ownership map :")
    for b in result['blockers']:
        print(f"  - {b}")
    print(f"Bug risk categories   :")
    for r in result['bug_risks']:
        print(f"  - {r}")
    print()
    print(f"Readiness score       : {result['readiness_score']} / 100")
    print(f"QA risk level         : {result['qa_risk_level']}")
    print(f"Critical blockers     : {result['critical_blockers']}")
    print(f"Launch recommendation : {result['launch_recommendation']}")
    print()
    print("---- Token usage ----")
    print(ledger.render_table())
    print()

    out_dir = pathlib.Path("reports"); out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "generated_release_readiness_report.md"
    out_path.write_text(result['report_md'], encoding="utf-8")
    print(f"Report saved: {out_path}")

    print()
    print("Safety: mock data only. No autonomous action taken. Human review required.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
