# Reproducibility

From the repository root, with the pinned Lean toolchain available:

    shasum -a 256 -c SHA256SUMS.txt
    python3 -IB verification/check.py
    (cd formalization && lake build)
    (cd formalization && lean -DwarningAsError=true Supporting.lean)

The diagnostic should match [finite.txt](receipts/finite.txt), and the direct Lean check should match [lean-axioms.txt](receipts/lean-axioms.txt). The diagnostic tracks a finite portion of the proof and has the scope described in the [mathematics audit](audits/MATHEMATICS.md). See the [paper build](paper/BUILD.md) and [figure replay](figures/README.md).
