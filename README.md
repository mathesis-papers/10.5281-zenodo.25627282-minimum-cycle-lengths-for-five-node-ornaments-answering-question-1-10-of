# Minimum cycle lengths for five-node ornaments: Answering Question 1.10 of Aceska, Lort, Ripperger and Wilcher for six or more directed cycles

**Authors:** Haobo Ma, Wenlin Zhang

For five nodes and p ≥ 6 cycles, parity and explicit labelings answer Question 1.10 of Aceska, Lort, Ripperger and Wilcher (arXiv:2611.10196v1, §1.2, p. 4) by showing that the square bound of Ma and Zhang (doi:10.5281/zenodo.25571757, Corollary 3, p. 3, 23 December 2026) is sharp exactly when p ≡ 2 (mod 4). Otherwise the minimum over bases is three. For p = 2q + 1 with q ≥ 3, the largest base order admitting triangles lies between 3q² − 14 and 3q² − 8.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25627283](https://doi.org/10.5281/zenodo.25627283)
- Concept DOI: [https://doi.org/10.5281/zenodo.25627282](https://doi.org/10.5281/zenodo.25627282)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [aceska-lort-ripperger-wilcher-five-node-six-or-more](https://mathesis-omega-research.apps.chrono-ai.fun/papers/aceska-lort-ripperger-wilcher-five-node-six-or-more?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Minimum cycle lengths for five-node ornaments: Answering Question 1.10 of Aceska, Lort, Ripperger and Wilcher for six or more directed cycles. Mathesis, version 1. https://doi.org/10.5281/zenodo.25627283

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/debc326c242aa62bae897406b32d3ab8226d84a0/D5/S3/Combinatorics/EdgeLabeling/DDMOGFiveNodeFamilies.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/debc326c242aa62bae897406b32d3ab8226d84a0/D5/S3/Combinatorics/EdgeLabeling/DDMOGFiveNodeFamilies.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
