#!/bin/bash
# M N : run balanced search for all odd abelian groups of order <= N (skip orders < 2M-1)
M=$1; N=$2
python3 groups.py $N | while read a b c; do o=$((a*b*c)); [ $o -lt $((2*M-1)) ] && continue; ./balanced $a $b $c $M | tail -1; done
