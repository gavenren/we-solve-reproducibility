#!/bin/sh
# all connected graphs (up to isomorphism) with exactly m edges (S and |E| are additive over components),
# printed as "n m u1 v1 ... um vm"
m=$1
for n in $(seq 2 $((m + 1))); do nauty-geng -cq $n $m:$m 2>/dev/null | nauty-listg -e -q 2>/dev/null; done | awk 'NR%2==1{n=$1; m=$2; next} {print n, m, $0}'
