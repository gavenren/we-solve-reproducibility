# Erdős #949: text-only audit of the Neroli Lean formalisation

`scan.py` reads, as text, the Lean sources in `Erdős Problem 949：…/Lean` of
OurGoldbachProofs/Our-Proof-Nero at commit c1ab04a5faa7fb03c9980971342a0dcd84751a23
(linked from Zenodo 25646991). Nothing was compiled or executed. `out.txt` is its output:
file and line counts; zero hits for sorry/axiom/admit/native_decide/extern/unsafe/opaque;
the axiom sets reported in the bundled build.log; the sha256 of the statement files; and the
text of the formalised sentence.
