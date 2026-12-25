# Muse experiments (copy of IQMRS)
Original: https://github.com/Kotesh-Avvari/iqmrs — untouched.
Added by Muse 2026-12-25:
- GitHub Actions CI: npm build, cargo test, node engine tests, python SPC tests
- experiments/spc.py: p-chart (3-sigma) + EWMA drift detection for reject windows, with unit tests
Next candidates: Isolation Forest on station traces, GenAI incident summary, OEE dashboard.
- experiments/incident_summary.py: severity + containment summary generator
CI workflow could not be pushed (app lacks workflows permission); add via GitHub Actions tab manually.
