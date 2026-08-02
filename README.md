# Reproduction: Theory of Minimal Weight Perturbations in Deep Networks

Clean-room local CPU/GPU reproduction workspace for ICML 2026 submission `5w6jwlRehY`.

- Exact live claim contract: [`contract/live_claims.json`](contract/live_claims.json)
- Pinned arXiv source/PDF: [`evidence/source/SHA256SUMS`](evidence/source/SHA256SUMS)
- Compute: local CPU/local GPU only; no HF cpu-upgrade, Jobs, paid or remote compute.
- Claim 1 finite direct toy: [`outputs/claim1_minimal_perturbation/`](outputs/claim1_minimal_perturbation/) — theorem formula agrees with independent constrained least squares across five seeds; rank-deficiency and wrong-formula controls fail as expected.

Run:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python src/claim1_minimal_perturbation.py --out outputs/claim1_minimal_perturbation
.venv/bin/python -m pytest -q
```

The Claim 1 result is explicitly a finite toy, not a general theorem verification.
