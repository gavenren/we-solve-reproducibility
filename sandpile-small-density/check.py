"""Fixed-energy abelian sandpile on Z^2, i.i.d. Poisson(rho) heights, wired (sink) boundary on boxes [-L,L]^2.
Odometer u_L(0) (number of topplings at the origin) is nondecreasing in L (abelian property, same sample, nested boxes).
Stabilizable a.s. for rho < d = 2 (Fey-den Boer & Redig 2005); not for rho > 2d-1 = 3.
Also: Poisson optimiser of q(t) = 4 d^2 e^{-t} E e^{t eta}: t = log(1/mu), q = 4 d^2 mu e^{1-mu} (checked symbolically)."""
import numpy as np, sympy as sp
t,mu,d=sp.symbols('t mu d',positive=True)
q=4*d**2*sp.exp(-t)*sp.exp(mu*(sp.exp(t)-1))
ts=sp.solve(sp.diff(sp.log(q),t),t); print("optimal t:",ts," q at optimum:",sp.simplify(q.subs(t,ts[0])))
rng=np.random.default_rng(1)
def odometer(h):
    h=h.copy(); u=np.zeros_like(h)
    while True:
        k=h//4
        if not k.any(): return u
        u+=k; h-=4*k
        h[1:,:]+=k[:-1,:]; h[:-1,:]+=k[1:,:]; h[:,1:]+=k[:,:-1]; h[:,:-1]+=k[:,1:]
Lmax=96
for rho in (0.5,1.0,1.5,1.9,3.2):
    H=rng.poisson(rho,(2*Lmax+1,2*Lmax+1))
    row=[]
    for L in (8,16,32,64,96):
        c=Lmax; sub=H[c-L:c+L+1,c-L:c+L+1]
        u=odometer(sub); row.append((int(u[L,L]),int(u[L-8:L+9,L-8:L+9].max())))
    print(f"rho={rho}: (u_L(0), max u_L on central 17x17) for L=8,16,32,64,96: {row}")
