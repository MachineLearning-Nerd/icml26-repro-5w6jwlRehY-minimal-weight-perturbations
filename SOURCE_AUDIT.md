# Source and paper audit

## Paper identity

- Title: *Theory of Minimal Weight Perturbations in Deep Networks and its Applications for Low-Rank Activated Backdoor Attacks*
- Authors: Bethan Evans and Jared Tanner
- arXiv: [2601.16880](https://arxiv.org/abs/2601.16880)
- OpenReview: [5w6jwlRehY](https://openreview.net/forum?id=5w6jwlRehY)
- Submission number: `11846`
- arXiv v1: submitted 2026-01-23
- arXiv v2: revised 2026-05-18; current source page at the time of this audit

The arXiv abstract describes closed-form minimum-norm weight perturbations for a specified output change, contrasts exact single-layer formulas with multi-layer Lipschitz robustness guarantees, and applies the analysis to compression-activated backdoors. The current repository audits only the finite linear special case.

## Pinned source records

| Source | Record |
| --- | --- |
| Source archive | `evidence/source/arxiv_source.tar.gz` |
| Archive SHA-256 | `7affdc5c4897e2478ddb5d7051eea8a64995a73e9bfc4e92b1d550d068677429` |
| PDF | `evidence/source/paper.pdf` |
| PDF SHA-256 | `0caa92fd750a47965ec0a457f4beaf1455e5967808b1f41da384d38c29ea57d1` |
| Source retrieval | `2026-08-02T02:32:17.999538+00:00` |
| Contract manifest | `contract/contract_manifest.json`, SHA-256 `0f6fc78c2903661138fb981a33f49f5dcfdf4c7f313a3da75a04ac7cb294955e` |

The source archive includes the paper LaTeX and figures. The local `src/` implementation is a clean-room audit, not an author implementation.

## Implementation provenance

The source record in this workspace did not identify an official executable repository, dataset pin, or model-checkpoint pin. No author code is vendored, and no public code is treated as authoritative by this audit.

## Version and claim boundaries

- Claim 1 is anchored to the pseudoinverse formula and row-space feasibility condition in the pinned source.
- Claims 2–6 retain the live contract statements but have no current evidence.
- OpenReview is recorded as the paper identity source; its web page may require browser verification, so no unobserved review content is used here.
