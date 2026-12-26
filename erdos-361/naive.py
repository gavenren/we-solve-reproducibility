# Cross-check of the branch-and-bound F_c(n) against plain exhaustive search, n <= 22.
from fractions import Fraction as Fr
from itertools import combinations
import importlib.util, sys
sys.argv=['x','4']
spec=importlib.util.spec_from_file_location('chk','check.py'); 
src=open('check.py').read().split('cs=[')[0]; ns={}; exec(src,ns)
def naive(n,c):
    m=int(c*n); best=0
    for mask in range(1<<m):
        A=[i+1 for i in range(m) if mask>>i&1]
        if len(A)<=best: continue
        s=1
        for a in A: s|=s<<a
        if not (s>>n)&1: best=len(A)
    return best
bad=0
for c in [Fr(1,2),Fr(3,4),Fr(1,3),Fr(2,3),Fr(3,10),Fr(2,5)]:
    for n in range(4,23):
        if naive(n,c)!=ns['F'](n,c): bad+=1; print('mismatch',c,n)
print('branch-and-bound vs exhaustive, n<=22, 6 values of c: mismatches =',bad)
