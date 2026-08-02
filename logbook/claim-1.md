# Claim 1 — finite minimal-perturbation reproduction (toy)

**Exact live claim:** Theorem 3.1 derives a closed-form expression for the minimal-norm single-layer weight perturbation \(\Delta W_N^*\) achieving a specified output change, using the backpropagated margin and pseudoinverse of the upstream activations.

**Source/pin.** The pinned `res1.tex`, Theorem `thm:invertible-activation`, gives \(\Delta W^*=D Z^\dagger\) for the locally invertible downstream setting and explicitly states the row-space condition for exact multi-sample realization. Source hashes: [`evidence/source/SHA256SUMS`](../evidence/source/SHA256SUMS).

**Protocol.** Local CPU clean-room finite linear special case with an identity downstream map. Five fixed seeds construct full-row-rank \(Z\in\mathbb R^{4\times7}\), choose feasible \(D=BZ\), and compute (1) the theorem formula \(D\operatorname{pinv}(Z)\) and (2) an independent row-wise minimum-norm constrained least-squares solve. Command and resource scope: [`outputs/claim1_minimal_perturbation/RUN.md`](../outputs/claim1_minimal_perturbation/RUN.md).

**Results.** All five seeds have exact-output residual and formula-vs-independent-solve error below \(10^{-10}\). The destructive wrong formula \(DZ^T\) has residual above \(10^{-3}\) for every seed. A rank-deficient \(Z\) with arbitrary non-row-space target has residual above \(10^{-3}\), exercising the theorem's stated feasibility caveat. Raw matrices, per-seed artifacts, configuration, summary, and checksums: [`outputs/claim1_minimal_perturbation/`](../outputs/claim1_minimal_perturbation/).

**Verdict: toy.** This is a real finite matrix execution of the theorem's direct linear special case with independent solver and negative controls, but it is not a proof of the general locally-invertible downstream theorem.
