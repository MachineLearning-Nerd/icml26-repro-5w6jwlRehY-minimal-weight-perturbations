# Historical branch audit

Before normalization, this repository had one remote branch: main. There were no orx/* or other experiment branch pointers. The pre-normalization main tip was 11611fb245cca3f9dae6332eb554e1244b8118f2 and contains the complete four-commit history of the source pin, Claim 1 implementation, public checkpoint, and toy verdict.

| Former branch | Pre-normalization tip | Purpose and recorded outcome | Disposition |
| --- | --- | --- | --- |
| main | 11611fb245cca3f9dae6332eb554e1244b8118f2 | Canonical workspace, source-pinned six-claim contract, finite Claim 1 implementation, raw outputs, and toy verdict checkpoint. | Keep as canonical main |

The normalized public surface still uses only main. Because no branch pointers were redundant, no experiment history was removed. The initial history used the numeric MachineLearning-Nerd noreply identity; the final history rewrite sets both author and committer to MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com> for every reachable commit.
