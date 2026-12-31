# Erdős–Gallai cycle decomposition: text audit of the OpenAI Lean proof

`audit.py` downloads (as text, never executed or compiled) the import closure of
`OAI/Combinatorics/CycleDecomposition/Main.lean` from github.com/openai/math at commit adc7f124.
Output `audit_out.txt`: 34 files, 21,451 lines, only `Mathlib` imported from outside, no `sorry`/`axiom`/`admit`/
`native_decide`/`implemented_by`/`extern`/`unsafe`/`opaque`; the three definitions of the comparator challenge statement
(`CycleOrSingleEdge`, `EdgeDecomposition`, `MainStatement`) appear verbatim in the proof files; per-file SHA-256 prefixes listed.
Not compiled: whether `erdos_gallai : MainStatement` type-checks against Mathlib was not tested here.
