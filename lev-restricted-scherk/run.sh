#!/bin/bash
# All noncyclic abelian groups of order <= 24, plus orders 26-28 (beyond the reported cyclic <= 25 check).
cd "$(dirname "$0")"
printf '%s\n' "2 2" "2 4" "2 2 2" "3 3" "2 6" "2 8" "4 4" "2 2 4" "2 2 2 2" "3 6" "2 10" "2 12" "2 2 6" "26" "3 9" "3 3 3" "2 14" "27" \
 | xargs -P 4 -I{} sh -c 's=$(date +%s); out=$(./lev {}); echo "$out ($(( $(date +%s) - s )) s)"'
