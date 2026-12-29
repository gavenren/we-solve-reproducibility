# For qualifying A (r_A >= |A|/2 on D) in Z/n with Q = {d: r=|A|/2} nonempty, tabulate
# |D|/|Stab(D)| and whether A is a union of two Stab(D)-cosets... (exploratory)
import sys
from collections import Counter
n=int(sys.argv[1]); stats=Counter(); ex={}
for mask in range(1,1<<n,2):
    A=[i for i in range(n) if mask>>i&1]; k=len(A)
    if k%2 or 2*k>n: continue
    r=Counter((x-y)%n for x in A for y in A)
    if 2*min(r.values())<k: continue
    D=set(r); Q={d for d in D if 2*r[d]==k}
    if not Q: continue
    H={h for h in range(n) if all((d+h)%n in D for d in D)}
    Aset=set(A); Ham=set(a%len(H) for a in A) if False else None
    key=(len(D)//len(H), len(H), k)
    stats[key]+=1; ex.setdefault(key,A)
for key in sorted(stats): print(key, stats[key], ex[key])
