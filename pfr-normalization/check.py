"""Literal-normalisation obstruction for Ruzsa's question (A in F_2^n, |A+A|<=K|A|, want V with |V|<K^c|A|, |A cap V|>=K^{-c}|A|).
A = a + (H minus 0), H = F_2^k x {0}, a = e_{k+1}, ambient F_2^{k+1}, q = 2^k. Exhaustively over ALL subspaces V of F_2^{k+1}:
min |V| subject to |A cap V| >= t, for every t. Then for c = 1,2,5,10 the least k beyond which the literal inequalities fail.
Also the K>=2 deduction: from a cover by <= 2K^9 cosets of H, |H|<=|A| (Liao), V = H + <a> satisfies both inequalities with c=10."""
import itertools, math
def subspaces(dim):
    seen=set(); out=[]; stack=[frozenset([0])]
    while stack:
        S=stack.pop()
        if S in seen: continue
        seen.add(S); out.append(S)
        for v in range(1<<dim):
            if v not in S: stack.append(frozenset(S|{s^v for s in S}))
    return out
for k in (2,3,4,5):
    q=1<<k; dim=k+1; a=1<<k
    A={a^h for h in range(1,q)}
    AA={x^y for x in A for y in A}; assert AA==set(range(q)), "A+A=H"
    best={}
    for V in subspaces(dim):
        m=len(A&V)
        for t in range(1,m+1): best[t]=min(best.get(t,10**9),len(V))
    big=[t for t in best if t>q/2]
    assert all(best[t]==2*q for t in big)
    print(f"q={q}: |A|={q-1}, |A+A|={len(AA)}, K={q}/{q-1}; min|V| with |A cap V|>=t: "+", ".join(f"t={t}:{best[t]}" for t in sorted(best)))
for c in (1,2,5,10):
    k=2
    while True:
        q=2**k; K=q/(q-1)
        if K**(-c)*(q-1)>q/2 and K**c*(q-1)<2*q: break
        k+=1
    print(f"c={c}: literal inequalities impossible for this family once q>=2^{k} (checked: K^-c|A|>q/2 and K^c|A|<2q)")
# monotone in q: both conditions are increasing in q (sanity over a range)
for c in (1,2,5,10):
    ok=[ (lambda q:( (q/(q-1))**(-c)*(q-1)>q/2 and (q/(q-1))**c*(q-1)<2*q))(2**k) for k in range(2,40)]
    first=ok.index(True); assert all(ok[first:])
print("K>=2 deduction: 2|H|<=2|A|<K^10|A| and |A|/(2K^9)>=K^-10|A| hold for all K>=2:",
      all(2<K**10 and 1/(2*K**9)>=K**-10 for K in [2+i/100 for i in range(10000)]))
