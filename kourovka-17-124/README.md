# Kourovka 17.124: source audit of the Lean formalisation in Jayadevan, arXiv:2609.10281

`scan.sh` fetches the 87 ancillary files of arXiv:2609.10281v1 as text (nothing is executed). It
checks them against the authors' SHA256SUMS and greps the 80 `.lean` files (10,023 lines) for
proof holes and trust escapes: `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`,
`@[extern]`, `unsafe`, `opaque`, `skipKernelTC` and `ofReduceBool`.

Result (`out.txt`): all checksums match, and none of those constructs occurs.

The headline theorem `metabelian_presentations_re : REPred DefinesMetabelian` uses Mathlib's
`REPred`. The definitions it rests on were read and match the record's statement:
- `DefinesMetabelian n` means the decoded presentation is well formed and its Mathlib
  `PresentedGroup` is metabelian;
- metabelian is defined as "all commutators commute pairwise", which is equivalent to G' being abelian.

Not done: I did NOT compile the project (Lean 4.24.0 with Mathlib v4.24.0); a Mathlib build was
not feasible here. The authors' `Audit.lean` restricts the axioms to propext, Classical.choice
and Quot.sound, but that audit only means something once the project is built. The paper's
mathematics was read only in outline.
