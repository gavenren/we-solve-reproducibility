#!/usr/bin/env bash
# Fetch the Lean ancillary files of arXiv:2609.10281v1 as text (nothing is executed),
# verify the authors' SHA256SUMS, and scan for proof holes or trust escapes.
set -euo pipefail
dir=${1:-anc}; mkdir -p "$dir"; cd "$dir"
curl -sL https://arxiv.org/abs/2609.10281v1 | grep -o 'href="/src/2609.10281v1/anc/[^"]*"' \
  | sed 's/href="//;s/"$//' | grep -v 'anc$' | while read -r u; do
    f=${u#/src/2609.10281v1/anc/}; mkdir -p "$(dirname "$f")"; curl -sL "https://arxiv.org$u" -o "$f"; sleep 0.3; done
cd lean
echo "files: $(find . -name '*.lean' | wc -l), lines: $(cat $(find . -name '*.lean') | wc -l)"
echo "checksums: $(sha256sum -c SHA256SUMS 2>/dev/null | grep -c ': OK') OK of $(grep -c . SHA256SUMS)"
echo "holes/escapes (sorry, admit, axiom, native_decide, implemented_by, extern, unsafe, opaque, skipKernelTC, ofReduceBool):"
grep -rn -E '\bsorry\b|\badmit\b|^ *axiom |native_decide|implemented_by|@\[extern|\bunsafe\b|\bopaque\b|skipKernelTC|ofReduceBool' --include=*.lean . || echo "  none"
echo "main statements:"
grep -n -A2 'theorem metabelian_presentations_re\|theorem metabelian_iff_certificate' Kourovka/Paper.lean
grep -n -A2 'def DefinesMetabelian\|def Metabelian\|def GroupOf\|def WellFormed' Kourovka/Presentations/Presentations.lean
