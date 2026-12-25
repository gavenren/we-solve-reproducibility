"""Checks for ECON-C73-11-A3: polynomial identities of Lemma 1 along random fictitious-play
words, and the rank-omega example's ranks by brute force."""
import numpy as np, itertools
from fractions import Fraction as Fr
rng=np.random.default_rng(5); worst=0
for trial in range(200):
    n=rng.integers(1,4); S=[rng.integers(1,4) for _ in range(n)]
    U=[rng.integers(-5,6,size=S).astype(object) for _ in range(n)]
    zeta=[np.array([Fr(int(a)) for a in rng.integers(0,5,s)],dtype=object) for s in S]
    zeta=[z/ z.sum() if z.sum()>0 else np.array([Fr(1,len(z))]*len(z),dtype=object) for z in zeta]
    x=[z.copy() for z in zeta]; cnt=[np.zeros(s,dtype=object) for s in S]
    for t in range(1,8):
        Z=[zeta[i]+cnt[i] for i in range(n)]
        for i in range(n):
            def pay(vecs):
                tot=Fr(0)
                for s in itertools.product(*[range(k) for k in S]):
                    pr=Fr(1)
                    for j in range(n):
                        if j!=i: pr*=vecs[j][s[j]]
                    tot+=U[i][s]*pr*vecs[i][s[i]]
                return tot
            P=[]; ub=[]
            for b in range(S[i]):
                e=[np.array([Fr(int(k==b)) for k in range(S[i])],dtype=object) if j==i else None for j in range(n)]
                P.append(pay([Z[j] if j!=i else e[i] for j in range(n)])); ub.append(pay([x[j] if j!=i else e[i] for j in range(n)]))
            ux=pay(x)
            H=[t*P[b]-sum(Z[i][d]*P[d] for d in range(S[i])) for b in range(S[i])]
            for b in range(S[i]):
                assert x[i][b]==Z[i][b]/t and ub[b]==P[b]/Fr(t)**(n-1) and ub[b]-ux==H[b]/Fr(t)**n
        # legal step: each player best responds (random tie choice)
        acts=[]
        for i in range(n):
            vals=[]
            for b in range(S[i]):
                tot=Fr(0)
                for s in itertools.product(*[range(k) for k in S]):
                    if s[i]!=b: continue
                    pr=Fr(1)
                    for j in range(n):
                        if j!=i: pr*=x[j][s[j]]
                    tot+=U[i][s]*pr
                vals.append(tot)
            best=[b for b in range(S[i]) if vals[b]==max(vals)]; acts.append(best[rng.integers(len(best))])
        for i in range(n):
            cnt[i][acts[i]]+=1
            x[i]=(t*x[i]+np.array([Fr(int(k==acts[i])) for k in range(S[i])],dtype=object))/(t+1)
print("Lemma 1 identities x=Z/t, u(b,x_-i)=P/t^(n-1), gain=H/t^n hold exactly along 200 random legal words (n<=3, |S_i|<=3, 7 steps)")
# example: one player, payoffs (0,1); admitted iff all marks t_l <= m (c=1 best). rank of vertex with last mark T is m-T
def rank(m,T):
    ch=[rank(m,T2) for T2 in range(T+1,m+1)]
    return max([r+1 for r in ch],default=0)
print("example ranks:",{m:[rank(m,T) for T in range(1,m+1)] for m in range(1,7)},"=> root rank sup_m m = omega")
