"""Monte Carlo illustration of Latala-van Handel-Youssef (p = infinity): E||X|| <= C E max_k ||X e_k||, X symmetric, X_ij = b_ij g_ij.
Variance patterns: homogeneous, band, block (one dense block + identity), random sparse, 'arrow' (one heavy row), power-law.
Also the non-centred control: X = J (all-ones mean) + G shows the ratio grows like sqrt(d), so centring is essential."""
import numpy as np
rng=np.random.default_rng(11)
def ratio(B,trials=40):
    d=B.shape[0]; n=[];c=[]
    for _ in range(trials):
        G=rng.standard_normal((d,d)); G=np.triu(G); G=G+np.triu(G,1).T; X=B*G
        n.append(np.linalg.norm(X,2)); c.append(np.max(np.linalg.norm(X,axis=0)))
    return np.mean(n)/np.mean(c)
def sym(B): B=np.triu(B); return B+np.triu(B,1).T
worst=0
for d in (50,100,200,400):
    pats={"homogeneous":np.ones((d,d)),
          "band w=3":sym((np.abs(np.subtract.outer(np.arange(d),np.arange(d)))<=3).astype(float)),
          "block sqrt d":sym(np.pad(np.ones((int(d**.5),)*2),(0,d-int(d**.5)))+np.eye(d)),
          "sparse p=log d/d":sym((rng.random((d,d))<np.log(d)/d).astype(float)),
          "arrow":sym(np.eye(d)+np.outer(np.eye(d)[0],np.ones(d))),
          "power-law":sym(np.outer(np.arange(1,d+1)**-0.5,np.arange(1,d+1)**-0.5)*d**0.5)}
    out=[]
    for k,B in pats.items():
        r=ratio(B); worst=max(worst,r); out.append(f"{k}={r:.2f}")
    G=lambda: None
    # non-centred control
    m=[];cc=[]
    for _ in range(20):
        Z=rng.standard_normal((d,d)); Z=np.triu(Z); Z=Z+np.triu(Z,1).T; X=np.ones((d,d))+Z
        m.append(np.linalg.norm(X,2)); cc.append(np.max(np.linalg.norm(X,axis=0)))
    print(f"d={d}: "+", ".join(out)+f" | non-centred J+G: {np.mean(m)/np.mean(cc):.2f} (sqrt(d)={d**.5:.1f})")
print(f"max centred ratio E||X|| / E max col norm over all patterns: {worst:.2f}")
