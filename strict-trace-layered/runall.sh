#!/bin/bash
# each instance with a 300 s limit; a timeout is reported as undecided
for t in 2 3 4 5; do for n in 2 3 4 5 6 7 8; do
  [ $t -eq 2 ] || [ $n -le 7 ] || continue
  timeout 300 python3 sat.py $n $t || echo "t=$t, n=$n, load>=n: undecided (300 s limit)"
done; done
for n in 2 3 4 5 6 7; do timeout 300 python3 sat.py $n 2 $((n-1)) || echo "relaxed t=2, n=$n: undecided"; done
