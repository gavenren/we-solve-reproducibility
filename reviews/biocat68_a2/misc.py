import numpy as np,itertools,math,json,sys
from scipy.optimize import linprog
rng=np.random.default_rng(7)
# tanh bound: random drifts in [1,H], random p
worst=0
for _ in range(20000):
    R=rng.uniform(0.01,5);H=math.exp(R);q=rng.integers(2,8)
    p=rng.dirichlet(np.ones(q)*rng.uniform(.2,3));d=rng.uniform(1,H,q); d[rng.random(q)<.5]=1; d[rng.random(q)<.5]=H
    ps=p*d/np.sum(p*d); worst=max(worst,np.abs(ps-p).sum()/(2*math.tanh(R/4)))
H=math.exp(2.0);s=math.sqrt(H);p=np.array([1/(1+s),s/(1+s)]);d=np.array([H,1.]);ps=p*d/(p*d).sum()
print('tanh: max ratio over random cases %.6f; extremal case ratio %.12f'%(worst,np.abs(ps-p).sum()/(2*math.tanh(0.5))))
# L1 subset formula vs LP
bad=0
for _ in range(3000):
    q=rng.integers(2,7);L=rng.uniform(0,.3,q);U=L+rng.uniform(0,.6,q);U=np.minimum(U,1)
    if L.sum()>1 or U.sum()<1: continue
    ph=rng.dirichlet(np.ones(q))
    f=2*max(min(U[list(S)].sum(),1-np.delete(L,list(S)).sum())-ph[list(S)].sum() for k in range(q+1) for S in itertools.combinations(range(q),k))
    # LP: max sum t_i, t_i>=p_i-ph_i, t_i>=ph_i-p_i ... use max over sign patterns
    best=0
    for sg in itertools.product([1,-1],repeat=q):
        sg=np.array(sg);r=linprog(-sg,A_eq=np.ones((1,q)),b_eq=[1],bounds=list(zip(L,U)))
        best=max(best,-r.fun-sg@ph)
    bad+= abs(best-f)>1e-8
print('L1 radius formula vs LP mismatches',bad)
