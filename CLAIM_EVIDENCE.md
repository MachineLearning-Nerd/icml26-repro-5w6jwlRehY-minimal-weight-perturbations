# Claim-to-evidence ledger

This repository is a deliberately partial audit. Claim 1 has a finite special-case result labeled `TOY_FINITE_AUDIT`; Claims 2–6 have no reproduction result and remain `UNSTARTED`.

## Claim 1 — Theorem 3.1 — TOY_FINITE_AUDIT

- Contract: the minimum-norm single-layer perturbation achieving a specified output change has the closed form using the backpropagated output change and the pseudoinverse of upstream activations.
- Producer: `src/claim1_minimal_perturbation.py`.
- Evidence: `outputs/claim1_minimal_perturbation/summary.json`, `results.csv`, per-seed `.npz` artifacts, `config.json`, `RUN.md`, and `SHA256SUMS`.
- Method: identity downstream map; full-row-rank `Z` with shape `4 × 7`; feasible `D = BZ`; five deterministic seeds `101, 202, 303, 404, 505`; formula `ΔW = D pinv(Z)`; independent row-wise constrained least-squares solve.
- Positive result: exact-output residuals and formula-versus-independent-solve errors are below `1e-10` for all five seeds.
- Controls: the wrong formula `D Zᵀ` has residual above `1e-3`; a rank-deficient `Z` with an arbitrary target outside its row space has residual above `1e-3`.
- Boundary: this is a real finite linear execution of the special case, not evidence for the general locally-invertible downstream theorem, the multi-layer result, or any empirical backdoor claim.

## Claim 2 — Theorem 4.1 — UNSTARTED

- Contract: the margin–Lipschitz bound constrains any parameter perturbation that changes classification.
- Intended producer: a new symbolic derivation and small controlled-network audit over multiple norms and perturbation locations.
- Current evidence: none. No verdict, numerical reproduction, or model-scale claim is made.

## Claim 3 — Table 2, CIFAR-10/VGG16 — UNSTARTED

- Contract: the paper reports attack success rising from `10.1%` at full precision to `96.2%` under rank-8 low-rank compression.
- Intended producer: pinned VGG16/data/protocol, clean accuracy check, compression transformation, trigger definition, and independent attack-success measurement.
- Current evidence: none. No substitute benchmark is silently treated as the paper experiment.

## Claim 4 — Table 2, RoBERTa/SQuAD — UNSTARTED

- Contract: the paper reports attack success rising from `1.0%` at full precision to `99.7%` under rank-500 compression.
- Intended producer: pinned fine-tuned model, SQuAD evaluation protocol, low-rank transformation, and clean-versus-compressed attack audit.
- Current evidence: none. No checkpoint or dataset pin was identified in this workspace.

## Claim 5 — Table 3, pruning threshold — UNSTARTED

- Contract: the margin bound is violated at `11%` sparsity while the observed class flip occurs at `17%` sparsity.
- Intended producer: the paper's pruning operator, sparsity convention, margin/Lipschitz computation, and class-flip threshold sweep.
- Current evidence: none. The claimed safety margin is not asserted by this repository.

## Claim 6 — Table 1, synthetic five-layer networks — UNSTARTED

- Contract: theoretical minimum Frobenius perturbations range from `0.105` to `0.421`, with flips only after empirical perturbations exceed the threshold.
- Intended producer: recovered five-layer fixtures, perturbation sweep, and theory-versus-observed threshold comparison.
- Current evidence: none. The Claim 1 identity-downstream toy is not a substitute for this experiment.

## Aggregate verdict

The only supported result is Claim 1's finite toy special case. The repository must not be described as a complete reproduction of the paper until Claims 2–6 receive independent evidence and explicit controls.
