# ICML 2026 — Theory of Minimal Weight Perturbations in Deep Networks

Independent reproduction workspace for [Theory of Minimal Weight Perturbations in Deep Networks and its Applications for Low-Rank Activated Backdoor Attacks](https://arxiv.org/abs/2601.16880).

> Status: partial audit. Claim 1 has a verified finite linear special-case audit labeled TOY; Claims 2–6 are unstarted. No claim is presented as fully reproduced.

The publication boundary is explicit: `publication_allowed` is `false` because
Claims 2–6 are unstarted and Claim 1 is only a finite toy special case. This
repository claims no current score and no official author endorsement.

This repository studies how much a network's weights must change to force a prescribed output change. The current evidence checks the paper's pseudoinverse formula on five finite matrix instances, compares it with an independent constrained least-squares solve, and exercises two failure controls. It does not establish the general locally-invertible downstream theorem or any of the paper's empirical backdoor and compression claims.

## Paper

| Item | Record |
| --- | --- |
| Title | Theory of Minimal Weight Perturbations in Deep Networks and its Applications for Low-Rank Activated Backdoor Attacks |
| Authors | Bethan Evans and Jared Tanner |
| Paper | [arXiv:2601.16880](https://arxiv.org/abs/2601.16880) |
| OpenReview record | [5w6jwlRehY](https://openreview.net/forum?id=5w6jwlRehY) |
| Submission number | 11846 |
| Pinned source archive | evidence/source/arxiv_source.tar.gz |
| Source archive SHA-256 | 7affdc5c4897e2478ddb5d7051eea8a64995a73e9bfc4e92b1d550d068677429 |
| Pinned PDF SHA-256 | 0caa92fd750a47965ec0a457f4beaf1455e5967808b1f41da384d38c29ea57d1 |
| Current repository | [MachineLearning-Nerd/icml26-minimal-weight-perturbations-deep-networks](https://github.com/MachineLearning-Nerd/icml26-minimal-weight-perturbations-deep-networks) |
| Former repository name | icml26-repro-5w6jwlRehY-minimal-weight-perturbations |
| Canonical branch | main |

## Standardized audit dossier

| Record | Purpose |
| --- | --- |
| [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md) | Six claim contracts, producers, controls, evidence, verdicts, and boundaries |
| [SOURCE_AUDIT.md](SOURCE_AUDIT.md) | Paper version, source archive, OpenReview record, and implementation provenance |
| [BRANCH_AUDIT.md](BRANCH_AUDIT.md) | Final branch policy and historical branch-purpose record |
| [ENVIRONMENT.md](ENVIRONMENT.md) | Claim 1 run command, environment, resource boundary, and artifact paths |
| [REPORT.md](REPORT.md) | Scientific interpretation, partial-audit limits, and next work |
| [CITATION.cff](CITATION.cff) | Machine-readable paper citation |
| [AUTHOR_THANK_YOU.md](AUTHOR_THANK_YOU.md) | Thank-you note to the paper authors |
| [claims.json](claims.json) | Machine-readable six-claim ledger |
| [reproduction_verdicts.json](reproduction_verdicts.json) | Machine-readable statuses, production paths, evidence, and scope boundaries |
| [AUTONOMOUS_STATE.json](AUTONOMOUS_STATE.json) | Machine-readable phase, publication boundary, branch, and checkpoint state |
| [EVIDENCE_MANIFEST.json](EVIDENCE_MANIFEST.json) | Hash-pinned source and Claim 1 evidence |
| [verify_final.py](verify_final.py) | Final-state verifier; it does not run experiments or the full test suite |

The paper source did not identify an official executable repository or data/checkpoint pin in this workspace. The code here is an independent clean-room audit. The source archive contains the paper LaTeX and figures, not a claimed author implementation.

## What the paper is doing

The paper derives closed-form, layer-specific minimum-norm weight changes that achieve a desired network-output change when the downstream map is locally invertible. The solution depends on a backpropagated output margin and the Moore–Penrose pseudoinverse of the upstream activation matrix.

It then broadens the analysis with a margin–Lipschitz bound for arbitrary architectures and multi-layer perturbations. Finally, it treats low-rank compression, pruning, and quantization as structured weight changes and studies how those changes can activate latent backdoors while preserving full-precision behavior.

## Claim ledger

The live contract has six claims and a maximum of 12 points. Claim numbering below follows the collection contract, which maps to the paper statements in live_claims.json.

| Claim | Paper statement | Current production path | Status |
| --- | --- | --- | --- |
| 1 / Theorem 3.1 | The minimum-norm single-layer perturbation achieving a specified output change has the closed form Delta W star equals the backpropagated output change times the pseudoinverse of upstream activations. | Use an identity downstream map, full-row-rank Z in R to the 4 by 7, feasible D equal to BZ, five fixed seeds, and an independent row-wise least-squares solve. Check exact residuals and controls. | **TOY FINITE AUDIT**: all positive residuals and independent-solve errors below 1e-10; wrong-formula and rank-deficient controls fail. |
| 2 / Theorem 4.1 | Any parameter perturbation causing a classification change must satisfy the margin–Lipschitz lower bound involving 2 to the power of (p minus 1) divided by p, the parameter Lipschitz constant, and the p-norm of the perturbation. | Not started. Requires a clean margin/Lipschitz derivation and a small controlled network audit over multiple norms and perturbation locations. | **UNSTARTED** |
| 3 / Table 2, CIFAR-10 VGG16 | Attack success rises from 10.1% at full precision to 96.2% under rank-8 low-rank compression. | Not started. Requires the pinned dataset/model/protocol or a clearly labeled substitute and an independent attack-success measurement. | **UNSTARTED** |
| 4 / Table 2, RoBERTa SQuAD | Attack success rises from 1.0% at full precision to 99.7% under rank-500 compression. | Not started. Requires the fine-tuned model, SQuAD evaluation protocol, low-rank transformation, and clean-versus-compressed attack audit. | **UNSTARTED** |
| 5 / Table 3, pruning threshold | The margin bound is violated at 11% sparsity while the observed class flip occurs at 17% sparsity, supporting a safety margin below 11% pruning. | Not started. Requires a reproducible pruning schedule, margin/Lipschitz computation, and class-flip threshold measurement. | **UNSTARTED** |
| 6 / Table 1, synthetic networks | On synthetic five-layer networks, theoretical minimum Frobenius perturbations range from 0.105 to 0.421 and flips occur only after the empirical perturbation exceeds the threshold. | Not started. Requires the paper's network fixtures, perturbation sweep, and threshold comparison. | **UNSTARTED** |

TOY FINITE AUDIT is deliberately narrower than VERIFIED: it confirms one exact finite special case and its controls, but it is not evidence for the universal theorem quantifier. Unstarted claims have no reproduction result yet.

## Claim 1: how the current result is produced

For each seed, the clean-room script samples a full-row-rank upstream activation matrix Z with shape 4 by 7 and constructs a feasible target change D equal to BZ. With an identity downstream map, the paper's special-case formula is:

    Delta W star = D pinv(Z)

The script checks four separate properties:

- The closed-form update satisfies Delta W star Z equals D to below 1e-10.
- An independent row-wise NumPy least-squares solve agrees with the formula to below 1e-10.
- The deliberately wrong update D Z transpose has residual above 1e-3.
- A rank-deficient Z with an arbitrary target outside its row space has residual above 1e-3, exercising the theorem's feasibility caveat.

The five seeds are 101, 202, 303, 404, and 505. Raw matrices, configuration, results, command record, and SHA-256 checksums are under outputs/claim1_minimal_perturbation/. The exact scope is recorded in [Claim 1 logbook entry](logbook/claim-1.md) and [source audit](evidence/claim1_attempt1/source_locations.md).

## How the remaining claims should be produced

1. Reconstruct Theorem 4.1 symbolically and numerically on small networks, with controls that change the norm, Lipschitz estimate, or perturbation location.
2. Recover the paper's synthetic five-layer fixtures before attempting model-scale claims.
3. For CIFAR-10/VGG16 and RoBERTa/SQuAD, pin exact model/data versions and measure clean accuracy, compressed behavior, trigger definition, and attack success separately.
4. Reproduce the pruning threshold with the same sparsity convention used by the paper; do not infer a threshold from a different pruning operator.
5. Keep theorems, numerical audits, and empirical benchmark results as separate verdicts. A finite toy or proxy must never be upgraded to a full claim.
6. Add an independent checker and a destructive negative control for every claim before changing its status.

No remote or paid compute is authorized by this repository's current compute policy. The current Claim 1 run is local CPU only; future empirical claims should remain explicitly blocked or use a separately authorized local resource.

## Reproduce the current audit

The repository's current local command is:

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    .venv/bin/python src/claim1_minimal_perturbation.py --out outputs/claim1_minimal_perturbation
    .venv/bin/python -m pytest -q

The existing result was generated with Python 3.14.5 and NumPy 2.5.1 on local CPU. The full test command is listed for a maintainer who chooses to rerun it; this collection cleanup does not rerun experiments or the full suite.

## Repository map

| Path | Purpose |
| --- | --- |
| contract/metadata.json | Paper, OpenReview, and submission metadata |
| contract/live_claims.json | Six live claim statements |
| contract/contract_manifest.json | Pinned contract hashes and source snapshot |
| evidence/source/ | Pinned arXiv source archive, PDF, and checksums |
| evidence/claim1_attempt1/ | Claim 1 source and protocol audit |
| src/claim1_minimal_perturbation.py | Current finite audit implementation |
| outputs/claim1_minimal_perturbation/ | Raw matrices, summary, configuration, run record, and checksums |
| tests/ | Contract and Claim 1 tests |
| logbook/claim-1.md | Human-readable current result |
| branch-audit.md | Branch inventory and cleanup decision |
| STATUS.md | Current paper, claim, and publication status |
| AUTONOMOUS_STATE.json | Machine-readable continuation state |

## Branch policy

The normalized public repository uses one stable branch: main. It had no remote experiment branches before cleanup. The current main history contains the initial source-pinned workspace, Claim 1 implementation, public checkpoint, and toy verdict checkpoint. The branch inventory and attribution decision are recorded in [branch-audit.md](branch-audit.md).

The normalized history uses `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>` as both author and committer for every reachable commit. The older numeric noreply identity was rewritten with a recovery bundle preserved before publication.

## Citation

Please cite the paper when using this reproduction:

    @article{evans2026minimal,
      title = {Theory of Minimal Weight Perturbations in Deep Networks and its Applications for Low-Rank Activated Backdoor Attacks},
      author = {Evans, Bethan and Tanner, Jared},
      journal = {arXiv preprint arXiv:2601.16880},
      year = {2026},
      doi = {10.48550/arXiv.2601.16880}
    }

## Thank you

Thank you to Bethan Evans and Jared Tanner for developing a clear connection between layer-wise minimum-norm perturbations, margin-based robustness, and compression-activated backdoors. The theorem's explicit pseudoinverse form and row-space caveat made a small independent audit possible without guessing at hidden implementation details. This repository is a respectful, partial reproducibility record; its incomplete claims are labeled so that future work can extend it without overstating what has been checked.

## Scope and limitations

- Claim 1 covers only an identity-downstream, finite linear special case with five seeds.
- Claim 1 does not prove the locally-invertible downstream theorem, the general multi-sample result, or the low-rank corollary.
- Claims 2–6 are not reproduced in the current checkpoint.
- No model-scale CIFAR-10, VGG16, RoBERTa, SQuAD, pruning, or synthetic five-layer experiment is included yet.
- No author code, data, or model checkpoint has been pinned in this workspace.
