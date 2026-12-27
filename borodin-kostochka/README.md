# Borodin–Kostochka: text-only scan of H. Wang's Lean formalization

`scan.sh` downloads the Zenodo archive (record 25596892, v1.0.0) into a temporary directory and inspects it as text. Nothing is built or run. Output is in `out.txt`.

- All 311 SHA-256 checksums match.
- No `sorry` or `admit` appears outside comments.
- No local `axiom`, `opaque`, `unsafe`, `extern` or `implemented_by` declarations appear outside the audit tools.
- No `native_decide` appears.
- The target `BK.Conjecture` is the conjecture exactly: χ(G) ≤ max(ω(G), Δ(G) − 1) whenever Δ(G) ≥ 9, for every finite simple graph G. `borodin_kostochka_manuscript` proves this statement.

I did not compile the project; it pins Lean 4.34.1 and Mathlib. The author's logs (`VERIFICATION.md` in the archive) report a fresh build, a `leanchecker` kernel replay, and axioms limited to propext, Classical.choice and Quot.sound.
