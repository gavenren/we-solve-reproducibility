"""Skeletal degeneracy facts (exhaustive over small random k-graphs).
 d_sk(H) = degeneracy of the 2-shadow (skeleton). Checks:
 (1) edge envelope |E(H[U])| <= C(m,k) (m<s) or C(s,k)+(m-s)C(s,k-1) (m>=s), with s = d_sk(H), every U;
 (2) ordinary degeneracy <= C(s,k-1);
 (3) extremal: all k-cliques of K_s join independent m-s set attain the envelope and have d_sk = s;
     K_{s+1}^{(k)} has d_sk = s and ordinary degeneracy C(s,k-1);
 (4) d_sk of a disjoint union = max;
 (5) loose k-uniform forests with >= 1 edge have d_sk = k-1."""
import itertools, random
from math import comb
random.seed(11)
def degeneracy(n,adj):
    alive=set(range(n)); best=0
    while alive:
        v=min(alive,key=lambda x:len(adj[x]&alive)); best=max(best,len(adj[v]&alive)); alive.remove(v)
    return best
def skel(n,E):
    adj=[set() for _ in range(n)]
    for e in E:
        for u,v in itertools.combinations(e,2): adj[u].add(v); adj[v].add(u)
    return adj
def dsk(n,E): return degeneracy(n,skel(n,E))
def ord_deg(n,E):
    alive=set(range(n)); Es=[set(e) for e in E]; best=0
    while alive:
        cur=[e for e in Es if e<=alive]
        v=min(alive,key=lambda x:sum(1 for e in cur if x in e)); best=max(best,sum(1 for e in cur if v in e)); alive.remove(v)
    return best
def env(m,s,k): return comb(m,k) if m<s else comb(s,k)+(m-s)*comb(s,k-1)
cnt=0
for trial in range(400):
    k=random.choice([2,3,4]); n=random.randint(k,9)
    allk=list(itertools.combinations(range(n),k)); E=[e for e in allk if random.random()<random.choice([.1,.3,.6])]
    if not E: continue
    s=dsk(n,E); assert s>=k-1
    for m in range(1,n+1):
        for U in itertools.combinations(range(n),m):
            Us=set(U); assert sum(1 for e in E if set(e)<=Us)<=env(m,s,k)
    assert ord_deg(n,E)<=comb(s,k-1)
    cnt+=1
print("(1),(2) envelope and ordinary-degeneracy bounds hold on",cnt,"random k-graphs (k<=4, n<=9), all vertex subsets")
for k in (2,3,4):
    for s in range(k-1,7):
        for m in range(max(s,1),s+4):
            adj_edges=[e for e in itertools.combinations(range(m),k) if sum(1 for x in e if x>=s)<=1]
            assert len(adj_edges)==env(m,s,k) and (m==s or dsk(m,adj_edges)==s)
        Kc=list(itertools.combinations(range(s+1),k))
        assert dsk(s+1,Kc)==s and ord_deg(s+1,Kc)==comb(s,k-1)
print("(3) extremal examples attain the envelope; K_{s+1}^(k) attains ordinary degeneracy C(s,k-1) (k<=4, s<=6)")
for trial in range(200):
    k=random.choice([2,3]); parts=[]; off=0; E=[]; ds=[]
    for _ in range(random.randint(2,3)):
        n=random.randint(k,6); Ei=[tuple(x+off for x in e) for e in itertools.combinations(range(n),k) if random.random()<.4]
        ds.append(dsk(n,[tuple(x-off for x in e) for e in Ei]) if Ei else 0); E+=Ei; off+=n
    assert dsk(off,E)==max(ds)
print("(4) disjoint unions: d_sk = max over components (200 random cases)")
for trial in range(300):
    k=random.choice([2,3,4,5]); E=[tuple(range(k))]; n=k
    for _ in range(random.randint(0,8)):
        if random.random()<.3: E.append(tuple(range(n,n+k))); n+=k; continue
        v=random.randrange(n); E.append((v,)+tuple(range(n,n+k-1))); n+=k-1
    assert dsk(n,E)==k-1
print("(5) random loose forests: d_sk = k-1 (300 cases)")
# negative control: the envelope with s replaced by s-1 must fail on some extremal example
viol=sum(1 for k in (2,3) for s in range(k,6) if comb(s,k)+1*comb(s,k-1) > env(s+1,s-1,k))
print("control: envelope with s-1 violated by",viol,"extremal examples (should be > 0)")
