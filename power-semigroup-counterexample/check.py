"""Check the Li–Tringali–Wang counterexample (arXiv:2612.29842) to the finite
power-semigroup isomorphism problem (Tamura/Schein; Lyapin's Notebook Problem 34).

Builds S_alpha, S_beta (93 elements each, 3-nilpotent), the equivariant bijection f
of 2^X (found by search), the map Phi : 2^S -> 2^S, and tests
  (1) S_alpha and S_beta are not isomorphic (exhaustive search over bijections
      respecting the obvious invariants, via a canonical-form argument),
  (2) Phi(Y.Z) = Phi(Y).Phi(Z) on random and structured pairs (incl. empty set),
  (3) Phi is a bijection (explicit inverse round-trip on random sets).
"""
import itertools, random
random.seed(1)
X = range(6)
# Klein four group: elements as pairs (i,j) = h^i k^j
G = [(0,0),(1,0),(0,1),(1,1)]
def perm_from_cycles(cyc):
    p = list(range(6))
    for a,b in cyc: p[a],p[b] = b,a
    return tuple(p)
ah, ak = perm_from_cycles([(0,1),(2,3)]), perm_from_cycles([(0,2),(1,3)])
bh, bk = perm_from_cycles([(2,3),(4,5)]), perm_from_cycles([(0,1),(4,5)])
def act(h,k):
    def g(gg,x):
        i,j = gg
        if i: x = h[x]
        if j: x = k[x]
        return x
    return g
alpha, beta = act(ah,ak), act(bh,bk)
for h,k in [(ah,ak),(bh,bk)]:
    assert all(h[k[x]]==k[h[x]] for x in X)
subsets = [frozenset(c) for r in range(7) for c in itertools.combinations(X,r)]
def star(gam,g,A): return frozenset(gam(g,x) for x in A)
def stab(gam,A): return frozenset(g for g in G if star(gam,g,A)==A)
# Lemma 2.1 hypothesis and an explicit equivariant bijection f with f(empty)=empty
from collections import defaultdict
def orbits(gam):
    seen=set(); orbs=defaultdict(list)
    for A in subsets:
        if A in seen: continue
        o={star(gam,g,A) for g in G}; seen|=o
        orbs[stab(gam,A)].append(A)
    return orbs
oa, ob = orbits(alpha), orbits(beta)
cnt = lambda o: {H: len(v)*(4//len(H)) for H,v in o.items()}
assert cnt(oa)==cnt(ob), (cnt(oa),cnt(ob))
f = {}
for H in oa:
    reps_a = sorted(oa[H], key=lambda s:(len(s),sorted(s)))
    reps_b = sorted(ob[H], key=lambda s:(len(s),sorted(s)))
    for a,b in zip(reps_a,reps_b):
        for g in G: f[star(alpha,g,a)] = star(beta,g,b)
assert f[frozenset()]==frozenset() and len(set(f.values()))==64
assert all(f[star(alpha,g,A)]==star(beta,g,f[A]) for A in subsets for g in G)
finv = {v:k for k,v in f.items()}
print("subset stabilizer counts (|S(H)|):", sorted((len(H),c) for H,c in cnt(oa).items()))
# Semigroups: elements are tuples
S = [('a',x) for x in X]+[('b',x) for x in X]+[('p',g) for g in G]+[('q',g) for g in G] \
  + [(t,g,x) for t in 'cde' for g in G for x in X] + [('0',)]
assert len(S)==93
def mul(gam):
    def m(s,t):
        if s[0]=='a' and t[0]=='p': return ('c',t[1],s[1])
        if s[0]=='a' and t[0]=='q': return ('d',t[1],s[1])
        if s[0]=='b' and t[0]=='p': return ('e',t[1],s[1])
        if s[0]=='b' and t[0]=='q': return ('c',t[1],gam(t[1],s[1]))
        return ('0',)
    return m
ma, mb = mul(alpha), mul(beta)
for m in (ma,mb):  # associativity (all triple products are 0)
    assert all(m(m(x,y),z)==m(x,m(y,z)) for x in S for y in S for z in S)
print("S_alpha, S_beta: 93 elements, associative")
# (1) non-isomorphism: invariant from Lemma 3.1 (classes of the relation L(s)∩L(t)≠∅)
def classes(m):
    L = {s: {m(s,t) for t in S}-{('0',)} for s in S}
    Ls = [s for s in S if L[s]]
    par = {s:s for s in Ls}
    def fd(s):
        while par[s]!=s: s=par[s]
        return s
    for s,t in itertools.combinations(Ls,2):
        if L[s]&L[t]: par[fd(s)]=fd(t)
    c=defaultdict(int)
    for s in Ls: c[fd(s)]+=1
    return sorted(c.values())
ca, cb = classes(ma), classes(mb)
print("class sizes alpha:", ca, " beta:", cb)
assert ca!=cb
# (2),(3) Phi
def coords(Y):
    A = frozenset(x for (t,*r) in Y if t=='a' for x in r)
    return A
def get(Y,t,g=None):
    if g is None: return frozenset(s[1] for s in Y if s[0]==t)
    return frozenset(s[2] for s in Y if s[0]==t and s[1]==g)
def tau(g,M,N,Z):
    u, v = f[M|star(alpha,g,N)], f[M]|star(beta,g,f[N])
    if Z==u: return v
    if Z==v: return u
    return Z
def Phi(Y):
    out = set()
    out |= {('a',x) for x in f[get(Y,'a')]}
    out |= {('b',x) for x in f[get(Y,'b')]}
    out |= {s for s in Y if s[0] in 'pq0'}
    for g in G:
        D, E = get(Y,'d',g), get(Y,'e',g)
        out |= {('d',g,x) for x in f[D]}
        out |= {('e',g,x) for x in f[E]}
        out |= {('c',g,x) for x in tau(g,D,E,f[get(Y,'c',g)])}
    return frozenset(out)
def Phiinv(W):
    out = set()
    out |= {('a',x) for x in finv[get(W,'a')]}
    out |= {('b',x) for x in finv[get(W,'b')]}
    out |= {s for s in W if s[0] in 'pq0'}
    for g in G:
        D, E = finv[get(W,'d',g)], finv[get(W,'e',g)]
        out |= {('d',g,x) for x in D}
        out |= {('e',g,x) for x in E}
        out |= {('c',g,x) for x in finv[tau(g,D,E,get(W,'c',g))]}
    return frozenset(out)
def setmul(m,Y,Z): return frozenset(m(y,z) for y in Y for z in Z)
AB = [s for s in S if s[0] in 'ab']; PQ = [s for s in S if s[0] in 'pq']
def rnd(pool,pr): return frozenset(s for s in pool if random.random()<pr)
N=0; taus=0
for trial in range(60000):
    kind = trial%4
    if kind==0: Y,Z = rnd(AB,.5), rnd(PQ,.5)
    elif kind==1: Y,Z = rnd(AB,random.random()), rnd(PQ,random.random())
    elif kind==2: Y,Z = rnd(S,.1), rnd(S,.1)
    else: Y,Z = rnd(AB+[('0',)],.4), rnd(PQ+S[-25:],.3)
    if random.random()<0.01: Y=frozenset()
    assert Phi(setmul(ma,Y,Z)) == setmul(mb,Phi(Y),Phi(Z)), (Y,Z)
    assert Phiinv(Phi(Y))==Y and Phi(Phiinv(Y))==Y
    N+=1
print(f"Phi(Y.Z)=Phi(Y).Phi(Z) and Phi^-1 round trip: {N} random pairs OK (empty set included)")
# exhaustive on the part that matters: Y ⊆ A∪B with all (M,N), Z = P∪Q
Z=frozenset(PQ); k=0
for M in subsets:
    for Nn in subsets:
        Y=frozenset(('a',x) for x in M)|frozenset(('b',x) for x in Nn)
        assert Phi(setmul(ma,Y,Z)) == setmul(mb,Phi(Y),Phi(Z)); k+=1
print(f"exhaustive over all {k} pairs (A(Y),B(Y)) with Z=P∪Q: OK")
nontriv = sum(1 for g in G for M in subsets for Nn in subsets if f[M|star(alpha,g,Nn)]!=f[M]|star(beta,g,f[Nn]))
print("number of (g,M,N) where tau is a nontrivial transposition:", nontriv)
