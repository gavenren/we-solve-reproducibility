# con_dbc888f2 (Frankl, sparse families): test the key inequality D >= beta + (n-1) and the
# construction of S and the domination chain on random union-closed families, then Theorem 2/1.
import random, math
random.seed(964)
psi=(3-math.sqrt(5))/2
def closure(gens):
    F={0}|set(gens) if False else set(gens)
    changed=True
    while changed:
        changed=False
        for a in list(F):
            for b in list(F):
                c=a|b
                if c not in F: F.add(c); changed=True
    return F
def analyse(F,N):
    U=0
    for A in F: U|=A
    elems=[x for x in range(N) if U>>x&1]
    occ={x:frozenset(A for A in F if A>>x&1) for x in elems}
    # twin classes
    classes={}
    for x in elems: classes.setdefault(occ[x],x)
    reps=list(classes.values()); n=len(reps); m=len(F)
    d={x:len(occ[x]) for x in reps}; D=max(d.values())
    xs=sorted(reps,key=lambda x:d[x]); X=lambda i: xs[i-1]   # x_1..x_n (1-based)
    from functools import reduce
    A=[U]+[reduce(lambda s,t:s|t,[B for B in F if not B>>X(i)&1],0) for i in range(1,n)]   # A_0..A_{n-1}
    assert all(a in F for a in A) and len(set(A))==n and all(a>>X(n)&1 for a in A), 'S construction'
    s={i:sum(1 for a in A if a>>X(i)&1) for i in range(1,n)}
    assert all(v<=n-1 for v in s.values())
    Bfam=[B for B in F if not B>>X(n)&1]
    if not any(Bfam): return m,n,D,None,None
    fB=lambda x: sum(1 for B in Bfam if B>>x&1)
    beta=max(fB(x) for x in reps)
    i=max(range(1,n),key=lambda i:fB(X(i)))
    assert fB(X(i))==beta
    while s[i]<n-1:
        j=next(j for j in range(i+1,n) if not A[j]>>X(i)&1)
        assert occ[X(i)]<=occ[X(j)], 'domination'
        i=j
    xk=X(i)
    dk=d[xk]
    return m,n,D,beta,dk
viol=0; tested=0; thm2=0; small=0
for trial in range(6000):
    N=random.randint(3,9); k=random.randint(1,12)
    gens=[random.getrandbits(N) for _ in range(k)]
    F=closure(gens)
    if not any(F): continue
    m,n,D,beta,dk=analyse(F,N); tested+=1
    if beta is None: assert D>=m-1; continue
    if not (dk>=beta+n-1 and D>=beta+n-1): viol+=1
    # Theorem 2 with gamma = actual frequency ratio of B (true constant for this B) and with psi
    if D < min(m-1,(psi*m+n-1)/(1+psi))-1e-9: thm2+=1
    if m<=(1+math.sqrt(5))*(n-1): small+=1; assert 2*D>=m
print(f'{tested} random union-closed families: violations of d(x_k) >= beta+n-1: {viol}; of Theorem 2 (gamma=psi): {thm2}; families in the Theorem 1 range: {small}, all with D>=m/2')
# Corollary 3 constants
print('1/psi^2 =',1/psi**2,' (7+3sqrt5)/2 =',(7+3*math.sqrt(5))/2,' (psi+1/4)/(1+psi) =',(psi+0.25)/(1+psi),' 2/(1-psi) =',2/(1-psi),' 1+sqrt5 =',1+math.sqrt(5))
# comparison with Massberg closed form 2(n + n/(log2 n - log2 log2 n))
first=None
for n in range(4,200):
    mb=2*(n+n/(math.log2(n)-math.log2(math.log2(n))))
    if (1+math.sqrt(5))*(n-1)>mb and first is None: first=n
    if (1+math.sqrt(5))*(n-1)<=mb: first=None
print('new bound exceeds Massberg closed form for all n >=',first,'(checked to 199)')
print('(1+sqrt5)(n-1) > 8n/3+16 from n =',next(n for n in range(2,100) if all((1+math.sqrt(5))*(k-1)>8*k/3+16 for k in range(n,400))))
