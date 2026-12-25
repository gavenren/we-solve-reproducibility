import itertools, math, sys
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from schur import chrom_schur, kostka
# H: 4-cycle a0a1a2a3, triangles at a0 and a2, pendant edges at a1 and a3
H=[('a0','a1'),('a1','a2'),('a2','a3'),('a3','a0'),
   ('a0','t1'),('t1','t2'),('t2','a0'),
   ('a2','t3'),('t3','t4'),('t4','a2'),
   ('a1','p1'),('a3','p2')]
n=len(H)
G=[(i,j) for i,j in itertools.combinations(range(n),2) if set(H[i])&set(H[j])]
print('G: n =',n,'edges =',len(G))
# claw-free check
adj={i:set() for i in range(n)}
for i,j in G: adj[i].add(j); adj[j].add(i)
claw=any(all(b not in adj[a] for a,b in itertools.combinations(T,2)) for v in range(n) for T in itertools.combinations(adj[v],3))
print('contains induced claw:',claw)
a,c=chrom_schur(n,G)
neg={k:v for k,v in a.items() if v<0}
print('negative Schur coefficients:',neg)
def flam(l):
    # hook length formula
    m=sum(l); h=1
    conj=[sum(1 for x in l if x>j) for j in range(l[0])] if l else []
    for i,r in enumerate(l):
        for j in range(r): h*=(r-j-1)+(conj[j]-i-1)+1
    return math.factorial(m)//h
print('check sum a_lambda f^lambda = 12! :', sum(v*flam(k) for k,v in a.items())==math.factorial(12))
print('a_(3,3,3,3) =',a[(3,3,3,3)])
# Second method: Jacobi-Trudi, <X, s_lam> = sum_sigma sgn(sigma) <X, h_{lam_i - i + sigma(i)}>, and <X,h_nu> = c_{sort(nu)}
def sgn(p):
    s=1; p=list(p)
    for i in range(len(p)):
        while p[i]!=i: j=p[i]; p[i],p[j]=p[j],p[i]; s=-s
    return s
lam=(3,3,3,3); L=len(lam); tot=0
for sig in itertools.permutations(range(L)):
    nu=[lam[i]-i+sig[i] for i in range(L)]
    if min(nu)<0: continue
    mu=tuple(sorted([x for x in nu if x>0],reverse=True))
    tot+=sgn(sig)*c[mu]
print('Jacobi-Trudi check a_(3,3,3,3) =',tot)
