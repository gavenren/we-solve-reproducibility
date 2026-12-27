#!/bin/sh
# Text-only inspection of the Lean companion in the arXiv ancillary files of 2612.39516v1.
# Nothing is built or executed.
set -e
ID=2612.39516v1
W=$(mktemp -d); cd "$W"
curl -s "https://arxiv.org/abs/$ID" | grep -o "href=\"/src/$ID/anc/[^\"]*\"" | sed "s|href=\"/src/$ID/anc/||; s|\"$||" | sort -u > files.txt
echo "ancillary files: $(wc -l < files.txt)"
mkdir anc
while read f; do mkdir -p "anc/$(dirname "$f")"; curl -s "https://arxiv.org/src/$ID/anc/$f" -o "anc/$f"; sleep 0.3; done < files.txt
cd anc
echo "SHA256SUMS lines: $(wc -l < SHA256SUMS); mismatches among fetched files: $(sha256sum -c SHA256SUMS --ignore-missing 2>/dev/null | grep -vc ': OK$' || true); checked: $(sha256sum -c SHA256SUMS --ignore-missing 2>/dev/null | grep -c ': OK$')"
echo "--- sorry/admit outside comments:"
grep -rnw --include=*.lean -E 'sorry|admit' . | grep -vE ':\s*--|/-' || echo none
echo "--- axiom/opaque/unsafe/extern/implemented_by declarations:"
grep -rn --include=*.lean -E '^\s*(private\s+)?(axiom|opaque|unsafe|@\[extern|@\[implemented_by)' . || echo none
echo "--- native_decide / skipKernelTC:"
grep -rn --include=*.lean -E 'native_decide|skipKernelTC' . || echo none
echo "--- AI tools named in README:"
grep -n -i -E 'claude|anthropic|gpt|openai|codex|gemini|aristotle' README.md || echo none named
echo "--- QuestionC.lean (statement part):"
sed -n '1,200p' docs/research/terminal-rows/QuestionC.lean | grep -v '^\s*$' | head -120
