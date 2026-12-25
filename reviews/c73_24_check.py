"""Exact checks of Theorem 3 (three-state Wait/Quit game) in ECON-C73-24-A3.
1. For the m-mode construction, the best unilateral deviation value from every mode
   (computed by exact backward induction against the opponent's mode strategy, including the
   off-path absorbing mode 1) equals the compliance value u_k = (k+1)/(2k), for m <= 60.
2. The forced recursion p' = p/(1-p) from p = 1/m reaches p = 1 after exactly m positive-quitting
   stages, and a non-integer reciprocal start always hits (1,2) (sampled).
3. Mean termination time of the construction equals (m+1)(2m+1)/(6m) exactly, and agrees with
   a Monte Carlo simulation for a few m."""
from fractions import Fraction as Fr
import random
def u(k): return Fr(k+1,2*k)
for m in range(1,61):
    # compliance value by Bellman recursion
    val={1:Fr(1)}
    for k in range(2,m+1):
        p=Fr(1,k); val[k]=p*p+p*(1-p)+(1-p)**2*val[k-1]
        assert val[k]==u(k)
    # best deviation against opponent quitting w.p. 1/k at mode k
    dev={1:max(Fr(1),Fr(1,2))}
    for k in range(2,m+1):
        q=Fr(1,k); quit=q+(1-q)*Fr(1,2); wait=q*Fr(1,2)+(1-q)*dev[k-1]
        dev[k]=max(quit,wait); assert quit==wait==u(k)
    assert dev[m]==u(m)
    # expected termination time
    Et=sum(Fr(m-k,m)**2 for k in range(m))
    assert Et==Fr((m+1)*(2*m+1),6*m)
print("1,3. m=1..60: compliance value = best deviation value = (k+1)/(2k) at every mode; Quit and Wait indifferent; E[tau] = (m+1)(2m+1)/(6m) exactly")
for m in range(1,40):
    p=Fr(1,m); steps=1
    while p<1:
        assert p<=Fr(1,2); p=p/(1-p); steps+=1
    assert p==1 and steps==m
rng=random.Random(0); bad=0
for _ in range(10000):
    r=rng.uniform(2,40)
    if abs(r-round(r))<1e-9: continue
    while r>=2: r-=1
    bad+= not (1<r<2)
print("2. recursion: from p=1/m exactly m positive-quitting stages end at p=1 (m<40); 10000 non-integer reciprocals all hit (1,2):",bad==0)
for m in (3,7,15):
    T=0; n=200000
    for _ in range(n):
        k=m; t=0
        while True:
            t+=1
            a=rng.random()<1/k; b=rng.random()<1/k
            if a or b: break
            k=max(k-1,1)
        T+=t
    print(f"   m={m}: simulated E[tau]={T/n:.4f}, formula {(m+1)*(2*m+1)/(6*m):.4f}")
