#!/bin/sh
# Text-only inspection of H. Wang's Lean 4 formalization of the Borodin-Kostochka theorem
# (Zenodo record 25596892, v1.0.0). Nothing is built or executed.
set -e
W=$(mktemp -d); cd "$W"
curl -sL "https://zenodo.org/api/records/25596892/files/HongyangWangust%2FBorodin-Kostochka-v1.0.0.zip/content" -o bk.zip
echo "zip sha256: $(sha256sum bk.zip | cut -d' ' -f1)"
mkdir src && cd src && unzip -q ../bk.zip && cd HongyangWangust-Borodin-Kostochka-*
echo "lean files: $(find . -name '*.lean' | wc -l)"
echo "toolchain: $(cat lean-toolchain)"
echo "SHA256SUMS entries: $(wc -l < SHA256SUMS); mismatches: $(sha256sum -c SHA256SUMS 2>/dev/null | grep -vc ': OK$' || true)"
echo "--- lines with sorry/admit outside comments:"
grep -rnw --include=*.lean -E 'sorry|admit' . | grep -vE ':\s*--|/-' || echo none
echo "--- declarations starting with axiom/opaque/unsafe/extern/implemented_by:"
grep -rn --include=*.lean -E '^\s*(private\s+)?(axiom|opaque|unsafe|@\[extern|@\[implemented_by)' . | grep -v '^./tools/' || echo none
echo "--- native_decide / skipKernelTC:"
grep -rn --include=*.lean -E 'native_decide|skipKernelTC' . || echo none
echo "--- target statement (BK/Reduction.lean) and Theorem 1.1 (Supplement/Paper.lean):"
sed -n '/^def Conjecture/,/^$/p' BK/Reduction.lean
sed -n '/theorem borodin_kostochka_manuscript/,/^$/p' Supplement/Paper.lean
