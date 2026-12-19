# Weighted spinal trees and Fiedler extrema

Theorem 1 gives the exact weight threshold for the antisymmetric Fiedler mode of a three-arm tree. Corollary 2 answers both alternatives of Question 9.1 of Pineda Montoya, Gallego González, Porras Barrera and Rúa Muñoz (arXiv:2612.02764v1, §9, p. 17). Proposition 3 proves exponential decay of the proportion of unlabelled spinal trees.

## Rebuild

Run `tectonic note.tex` with Tectonic 0.17.0 or run `pdflatex note.tex` twice. The bibliography is embedded. Run `python3 verify.py` (Python 3.10 or newer) to check the five-vertex tree, eigenpair, distances and all sixteen entries of the quadratic form in the zero-sum basis. Expected output is in `verification.txt`.

## Scope

The Lean declaration `SpinalWeightedFiedlerRefutation.result` proves the negation of the constant-pendant-path assertion. The weighted Laplacian definitions specify the Rayleigh infimum on nonzero zero-sum vectors. The note gives written proofs for the threshold, its consequences and the counting bound.

- [Pinned counterexample declaration](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S3/Combinatorics/SpectralGraph/SpinalWeightedFiedlerRefutation.lean)
- [Pinned weighted Laplacian definitions](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S3/Combinatorics/SpectralGraph/FiedlerResistanceInvariantWeightsRefutation.lean)
- [Pinned metric-tree theorem](https://github.com/the-omega-institute/trureturing/blob/6c68ec3332abb4fd8b9297abe5ca575869a141ff/D5/S3/Combinatorics/SpectralGraph/MetricTreeKirchhoff/Question92.lean) gives the diametral conclusion for every opposite extremum pair of a first-positive real Kirchhoff eigenfunction on a finite real metric tree with a diametral spine.

Haobo Ma and Wenlin Zhang. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
