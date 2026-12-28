"""k=2 exact formula for the degree-box pair mean, checked against the brute force in check.py.
S(d) = C * prod_{P|d} (1 + g(P)),  g(P)=1/(Q-2),  C = prod_P (1-2/Q)/(1-1/Q)^2   (q>=3).
For q=2 the two degree-1 primes force T(T+1) | d and contribute a factor 4; the rest is the same with
primes of degree >= 2 only.  Let G(e) = sum over squarefree monic f (coprime to T(T+1) if q=2) of degree e of g(f),
s = 0 (q>=3) or 2 (q=2).  Then exactly
  mean_m = C' q^{-s} sum_{e < m-s} G(e) (q^{m-s-e} - 1) / q^{m-s}
         = 1 - C' [ sum_{e >= m-s} G(e) q^{-e} + q^{-(m-s)} sum_{e<m-s} G(e) ],
using C' sum_e G(e) q^{-e} = 1 (local factors (1-2/Q)/(1-1/Q)^2 * (1 + 1/((Q-2)Q)) = 1)."""
from mpmath import mp, mpf
mp.dps=40
def mobius(n):
    r=1;p=2;m=n
    while p*p<=m:
        if m%p==0:
            m//=p
            if m%p==0: return 0
            r=-r
        p+=1
    return -r if m>1 else r
def nirr(q,n): return sum(mobius(n//e)*q**e for e in range(1,n+1) if n%e==0)//n
def run(q,E=400):
    dmin = 2 if q==2 else 1
    # G(e): coefficients of prod_{deg>=dmin} (1+u^d/(Q-2))^{N_d}, truncated at degree E
    G=[mpf(0)]*(E+1); G[0]=mpf(1)
    C=mpf(1)
    for d in range(dmin,E+1):
        Q=mpf(q)**d; N=nirr(q,d); g=1/(Q-2)
        C*=mp.exp(N*mp.log1p(-1/(Q-1)**2))  # (1-2/Q)/(1-1/Q)^2 = 1-1/(Q-1)^2, via log1p (plain powers lose precision when N ~ Q)
        # multiply by (1+g u^d)^N
        from math import comb
        new=[mpf(0)]*(E+1)
        for j in range(0,E//d+1):
            c=comb(N,j)*g**j
            if c==0: continue
            for e in range(0,E+1-j*d): new[e+j*d]+=c*G[e]
        G=new
    s = 2 if q==2 else 0
    tot=sum(G[e]*mpf(q)**(-e) for e in range(E+1))
    print(f"q={q}: C'*sum G(e) q^-e = {C*tot}  (should be 1)")
    kappa = C*G[E]  # G(e) -> const
    for m in range(s+1, s+13):
        M=m-s
        mean = 1 - C*(sum(G[e]*mpf(q)**(-e) for e in range(M,E+1)) + mpf(q)**(-M)*sum(G[e] for e in range(M)))
        approx = 1 - kappa*(M + mpf(q)/(q-1))*mpf(q)**(-M)
        print(f"  m={m}: mean={mp.nstr(mean,10)}   1-kappa(M+q/(q-1))q^-M = {mp.nstr(approx,10)}   (M=m-s)")
    print(f"  kappa = C'*lim G(e) = {mp.nstr(kappa,12)};  G(e)-lim at e=10,20,40: ", [mp.nstr(G[e]-G[E],3) for e in (10,20,40)])
for q in (2,3,4,5): run(q, 300 if q==2 else 200)
