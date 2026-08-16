# Branch audit

The final public repository has one branch: `main`. There were no `orx/*` or other remote experiment branches before cleanup.

| Former branch | Pre-normalization tip | Purpose and outcome | Disposition |
| --- | --- | --- | --- |
| `main` | `11611fb245cca3f9dae6332eb554e1244b8118f2` | Canonical source-pinned six-claim contract, finite Claim 1 implementation, raw outputs, public checkpoint, and toy verdict. | Keep as canonical main |

No branch pointer was redundant, so no experiment history was removed. The current ref layout is intentionally only `main`; `verify_final.py` fails if any additional public branch pointer appears.

All reachable final commits use `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>` for both author and committer. A complete recovery bundle was created before the identity rewrite; its SHA-256 was retained in the working audit log.
