# A three-arm answer to Pineda Montoya et al.'s weighted spinal-tree question from the Berman–Förster example

**Authors:** Haobo Ma, Wenlin Zhang

Question 9.1 of Pineda Montoya, Gallego González, Porras Barrera and Rúa Muñoz (arXiv:2612.02764v1, §9, p. 17) has a negative answer for weights constant along each pendant path and hence for arbitrary positive weights, by specializing Kirkland, Neumann and Shader's 1998 construction to the five-vertex tree drawn by Berman and Förster in 2005. For a tree with two equal short arms and one longer arm, we give the exact weight threshold for the antisymmetric short-arm mode to be Fiedler. Above the threshold the Fiedler value is simple and the ratio of extremal distance to diameter can be arbitrarily small. A separate counting argument shows that the proportion of unlabelled spinal trees decays exponentially.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25416885](https://doi.org/10.5281/zenodo.25416885)
- Concept DOI: [https://doi.org/10.5281/zenodo.25416884](https://doi.org/10.5281/zenodo.25416884)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [pineda-etal-2026-question-9-1-weighted-spinal-fiedler](https://mathesis-omega-research.apps.chrono-ai.fun/papers/pineda-etal-2026-question-9-1-weighted-spinal-fiedler?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A three-arm answer to Pineda Montoya et al.'s weighted spinal-tree question from the Berman–Förster example. Mathesis, version 3. https://doi.org/10.5281/zenodo.25416885

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S3/Combinatorics/SpectralGraph/SpinalWeightedFiedlerRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S3/Combinatorics/SpectralGraph/SpinalWeightedFiedlerRefutation.lean) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S3/Combinatorics/SpectralGraph/SpinalWeightedFiedlerRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
