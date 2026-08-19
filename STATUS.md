# Repository status

Paper: Theory of Minimal Weight Perturbations in Deep Networks and its Applications for Low-Rank Activated Backdoor Attacks
Authors: Bethan Evans and Jared Tanner
Primary source: arXiv:2601.16880
OpenReview ID: 5w6jwlRehY
Submission number: 11846
Collection label: ICML 2026

Former GitHub repository: https://github.com/MachineLearning-Nerd/icml26-repro-5w6jwlRehY-minimal-weight-perturbations
Target GitHub repository: https://github.com/MachineLearning-Nerd/icml26-minimal-weight-perturbations-deep-networks
Canonical branch: main

Current phase: published_partial_audit
Publication status: normalized GitHub repository published and live-verified; no external logbook publication was attempted
Compute policy: local CPU and local GPU only; no Hugging Face, Jobs, paid, or remote compute
Standardized dossier: claim, source, branch, environment, report, citation, author-thanks, verdict, state, manifest, and final-verifier records are published in the repository root
Canonical attribution: MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com> for every reachable commit

Source pins:

- arXiv source archive SHA-256: 7affdc5c4897e2478ddb5d7051eea8a64995a73e9bfc4e92b1d550d068677429
- arXiv PDF SHA-256: 0caa92fd750a47965ec0a457f4beaf1455e5967808b1f41da384d38c29ea57d1
- contract manifest SHA-256: 0f6fc78c2903661138fb981a33f49f5dcfdf4c7f313a3da75a04ac7cb294955e
- source retrieval time: 2026-08-02T02:32:17.999538+00:00
- no official executable repository, dataset pin, or model-checkpoint pin was identified in the source audit

Claim status:

- Claim 1 / Theorem 3.1: TOY_FINITE_AUDIT; five finite identity-downstream instances agree with an independent constrained solve below 1e-10, and both controls fail as expected
- Claim 2 / Theorem 4.1: UNSTARTED
- Claim 3 / CIFAR-10 VGG16: UNSTARTED
- Claim 4 / RoBERTa SQuAD: UNSTARTED
- Claim 5 / pruning threshold: UNSTARTED
- Claim 6 / synthetic five-layer thresholds: UNSTARTED

Publication boundary: `publication_allowed=false`, `score_claim=false`, and
`official_author_endorsement=false`. The only supported result is Claim 1's
finite toy special case.

The target branch will contain the clean collection documentation and the preserved finite evidence. This repository is not a complete paper reproduction.

The final-state verifier checks the normalized branch/ref layout, canonical commit identities, six claim statuses, selected source/evidence hashes, and dossier completeness without rerunning Claim 1 or the full test suite.
