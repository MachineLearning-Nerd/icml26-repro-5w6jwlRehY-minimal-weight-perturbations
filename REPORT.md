# Partial reproduction report

## Conclusion

Machine-readable overall verdict: `PARTIAL_CLAIM_1_TOY_CLAIMS_2_TO_6_UNSTARTED`.
`publication_allowed=false`, `score_claim=false`, and
`official_author_endorsement=false`.

This repository supports one narrow result: the paper's single-layer pseudoinverse formula behaves as expected on five finite identity-downstream linear instances, agrees with an independent constrained solve, and is rejected by two negative controls. That result is labeled `TOY_FINITE_AUDIT`.

Claims 2–6 are not reproduced. The repository does not claim the general locally-invertible downstream theorem, the margin–Lipschitz theorem, CIFAR-10/VGG16 or RoBERTa/SQuAD attack rates, the pruning threshold, or the synthetic five-layer table.

## What the current evidence shows

- The formula `ΔW = D pinv(Z)` reaches feasible targets in the selected full-row-rank finite setting.
- An independent row-wise least-squares solve agrees with the formula below `1e-10` for all five seeds.
- The transposed wrong-formula control and the infeasible rank-deficient target both fail as intended.

## Boundaries

- The identity downstream map removes the nonlinear locally-invertible step from the general theorem.
- Five finite seeds cannot establish universal quantifiers or model-scale empirical results.
- No official implementation, dataset, checkpoint, or exact benchmark fixture was identified in this workspace.
- The collection cleanup preserves the partial status; it does not spend remote compute or silently substitute a different experiment.
