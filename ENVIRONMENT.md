# Environment and run provenance

## Claim 1 command

    .venv/bin/python src/claim1_minimal_perturbation.py --out outputs/claim1_minimal_perturbation

The repository's cleanup verifier does not rerun this command or the full test suite.

## Recorded run

| Field | Value |
| --- | --- |
| Scope | Local CPU clean-room finite linear special case |
| Seeds | `101`, `202`, `303`, `404`, `505` |
| Upstream activation | `4 × 7` full-row-rank matrix |
| Output/perturbation | `3 × 4` finite perturbation |
| Python | `3.14.5` |
| NumPy | `2.5.1` |
| Platform | Linux x86_64 with glibc 2.43 |
| Remote/paid compute | none |
| Claim 1 verdict | `TOY_FINITE_AUDIT` |

## Evidence paths

- Source pin: `evidence/source/`
- Claim 1 protocol: `evidence/claim1_attempt1/source_locations.md`
- Human-readable result: `logbook/claim-1.md`
- Raw per-seed outputs: `outputs/claim1_minimal_perturbation/`
- Contract: `contract/live_claims.json` and `contract/contract_manifest.json`
- Standardized machine-readable ledger: `claims.json`
- Selected hash record: `EVIDENCE_MANIFEST.json`

Claims 2–6 remain unstarted. No remote, paid, GPU, or full model-scale run was authorized for this documentation cleanup.
