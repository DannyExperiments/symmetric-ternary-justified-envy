# Partial Lean formalization of ternary swap identities

[Supporting.lean](Supporting.lean) verifies ternary swap identities. The Lean file checks local arithmetic, while the complete proof establishes existence and the algorithm.

With the pinned toolchain available, run from this directory:

    lake build
    lean -DwarningAsError=true Supporting.lean

See the [axiom report](../receipts/lean-axioms.txt) and [fresh-build receipt](../receipts/lean-fresh.txt).
