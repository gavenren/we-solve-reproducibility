# Cwikel–Janson Question C: text-only scan of Szwedek's Lean companion

`scan.sh` fetches the 91 arXiv ancillary files of 2612.39516v1 into a temporary directory and inspects them as text. Nothing is built or run. Output is in `out.txt`.

- All 90 listed SHA-256 checksums match.
- No `sorry` or `admit` appears outside comments.
- There are no `axiom`, `unsafe` or `extern` declarations and no `native_decide`.
- The only hits are two `private opaque` definitions whose values are given with an equality witness (`{x // x = …}`). These are not axioms.
- The AI tools are not named in the README; the paper says only that "AI tools helped".
- `QuestionC.lean` imports only Mathlib. It defines `NearOneInclusion` as follows: for every ε > 0 there is one inclusion T of complete Banach couples (sums with the infimum norm, built by `IsSum`). Both endpoint restrictions have compact unit-ball images and norm ≤ 1. At every 0 < θ < 1 the Calderón lower-space map S (via `StripValue` / `IsLower`) has ball measure > 1 − ε and a non-compact unit-ball image.
- `Quantitative.lean` states `theorem quantitative : NearOneInclusion`.

I did not compile the project (Lean 4.36.0 with Mathlib).
