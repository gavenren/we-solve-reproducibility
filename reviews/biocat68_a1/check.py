# BIOCAT-68-A1: check the connected-comparison identification and the l1 bound min(2, e^{2delta}-1)
import numpy as np, math, itertools
rng=np.random.default_rng(68)
# (1) identification: random spanning tree of taxon pairs, recover log b up to constant
fails=0
for _ in range(2000):
    q=rng.integers(2,10); b=np.exp(rng.normal(0,2,q)); 
    order=rng.permutation(q); edges=[(order[k],order[rng.integers(0,k)]) for k in range(1,q)]
    lb=np.full(q,np.nan); lb[order[0]]=0.
    for i,j in edges:  # each edge from one calibration community containing i and j with known p
        p=rng.dirichlet(np.ones(q)); qq=b*p/(b*p).sum()
        lb[i]=lb[j]+math.log((qq[i]/qq[j])/(p[i]/p[j]))
    fails+= not np.allclose(lb-lb[0], np.log(b)-np.log(b[0]))
print('spanning-tree identification failures',fails,'/2000')
# (2) l1 bound with per-taxon log-efficiency error <= delta
mx_ratio_claim=0; mx_ratio_sharp=0
for _ in range(50000):
    q=rng.integers(2,9); d=rng.uniform(0.001,3)
    e=rng.uniform(-d,d,q); e[rng.random(q)<.4]=d; e[rng.random(q)<.4]=-d
    p=rng.dirichlet(np.ones(q)*rng.uniform(.2,3)); ph=p*np.exp(e); ph/=ph.sum()
    l1=np.abs(ph-p).sum()
    mx_ratio_claim=max(mx_ratio_claim,l1/min(2,math.exp(2*d)-1)); mx_ratio_sharp=max(mx_ratio_sharp,l1/(2*math.tanh(d/2)))
print('max l1 / min(2,e^{2d}-1) = %.6f'%mx_ratio_claim)
print('max l1 / 2tanh(d/2)      = %.6f'%mx_ratio_sharp)
for d in [0.05,0.1,0.25,0.5,1,2]: print('delta',d,'claimed %.4f sharp 2tanh(d/2) %.4f'%(min(2,math.exp(2*d)-1),2*math.tanh(d/2)))
