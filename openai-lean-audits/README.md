# Text audits of openai/math Lean results (commit adc7f124); nothing is compiled

- `audit.py <file> <comparator>`: OAI-internal import closure, scan for sorry/axiom/admit/native_decide/extern/unsafe/opaque,
  prints the comparator challenge statement and checks its definitions appear verbatim in the proof files.
- `audit2.py <file>`: also follows imports into the pinned dependencies from `lean/lake-manifest.json` (raw files at pinned revs).

Erdős #970 / Jacobsthal (`jacobsthal_out.txt`, `jacobsthal_deps_out.txt`): 813 OAI files (152,184 lines) + 5 AbsorptionCutoff files,
no flagged tokens; comparator definitions `IsJacobsthalBound`, `JacobsthalQuadratic` found verbatim. FOUR imported modules could
not be located at the pinned dependency revisions (PrimeNumberTheoremAnd.Erdos970.{Consequences,HadamardSupport,MertensClassical},
StrongPNT.Erdos970.PNT5_Strong; 404 at the pinned commits), so the audit does not cover them.

## Free group factors (family 287), added 2026-12-31

- `freegroup_out.txt`: `audit2.py OAI/Analysis/InterpolatedFactors/Interpolation.lean`. The closure is 77 OAI files (26,804 lines) importing only Mathlib, with no flagged tokens and no unresolved imports.
- `freegroup_cmp_out.txt`: `audit.py` with comparator `InterpolatedFactors.lean` (per-file hashes plus the comparator text).
- `defmatch.py` and `freegroup_defmatch_out.txt`: all 41 top-level declaration blocks of the comparator file appear verbatim (whitespace-normalised) in the proof files, and the statement of `allInterpolatedIsomorphic` matches the challenge.
- `freegroup_defmatch_negcontrol.txt`: negative control. Changing `r-1` to `r-2` in `interpolationScale` is detected (1 missing).
- Nothing was compiled.
