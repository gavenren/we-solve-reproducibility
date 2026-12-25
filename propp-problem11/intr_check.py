import json,glob
from math import isqrt
d={}
for f in sorted(glob.glob('data/intr_*.json')): d.update(json.load(open(f)))
tab={}; bad=0; zero_ok=0
for k,v in d.items():
    n,m=map(int,k.split(',')); v=int(v)
    if m>n:
        if v==0: zero_ok+=1
        else: bad+=1; print('nonzero beyond n',n,m)
        continue
    e=(v&-v).bit_length()-1; o=v>>e; r=isqrt(o)
    if e!=n-m or r*r!=o: bad+=1; print('FAIL',n,m)
    tab[(n,m)]=r
N=max(n for n,m in tab)
print(f'n=1..{N}: {len(tab)} cases with 0<=m<=n, failures of [T = 2^(n-m) * odd square]: {bad}; cases m in (n, n+2] all zero: {zero_ok}')
rule=all((r%4==3)==((m%4==2)!=(n%4==2)) for (n,m),r in tab.items())
print('mod-4 rule  sqrt(odd part) = 3 mod 4  iff  [m = 2 mod 4] xor [n = 2 mod 4]:', rule)
for K in (2,3,4,5,6):
    M=2**K; seen={}; conf=0; checks=0
    for (n,m),r in sorted(tab.items()):
        key=(n%M,m%M)
        if key in seen:
            checks+=1; conf+= seen[key]!=r%M
        else: seen[key]=r%M
    print(f'mod {M}: residue of sqrt(odd part) a function of (n mod {M}, m mod {M})? repeated pairs checked {checks}, conflicts {conf}')
