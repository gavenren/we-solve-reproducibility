"""Checks for ECON-C73-30-A3 (shock selection, nonpotential finite-state master equation)."""
import sympy as sp, numpy as np
# A. reduction of the deterministic master equation under U=(u,0,...,0), d=3,4,5
for d in (3,4,5):
    m=sp.symbols(f'm1:{d+1}',positive=True); t=sp.symbols('t'); q=sp.Rational(d-1,2)
    P,*Rs=sp.symbols('P r2:%d'%d) if d>3 else (sp.symbols('P'),sp.symbols('r2'))
    Rs=list(Rs) if d>3 else [Rs] if not isinstance(Rs,list) else Rs
    uf=sp.Function('u')
    args=[t,m[0]]+[m[j]-m[d-1] for j in range(1,d-1)]
    U=[uf(*args)]+[sp.Integer(0)]*(d-1)
    pos=lambda x: sp.Piecewise((x,x>0),(0,True))
    subs_pos={}
    # u>0: (u-0)_+=u, (0-u)_+=0, (0-0)_+=0
    def plus(a,b): # (U_a-U_b)_+
        if a==b: return 0
        if a==0: return U[0]
        return 0
    H=[sp.Rational(1,2)*sum(plus(i,j)**2 for j in range(d) if j!=i) for i in range(d)]
    b=[sum(m[j]*plus(j,i)-m[i]*plus(i,j) for j in range(d) if j!=i) for i in range(d)]
    assert sp.simplify(sum(b))==0
    res=[sp.simplify(-sp.diff(U[i],t)+H[i]-sum(b[j]*sp.diff(U[i],m[j]) for j in range(d))) for i in range(d)]
    assert all(r==0 for r in res[1:])
    # active: compare with -u_t + q u^2 + 2 q p u u_p  (p=m1, r_j=m_j-m_d constant along b)
    u=U[0]; target=-sp.diff(u,t)+q*u**2+2*q*m[0]*u*sp.diff(u,m[0])
    assert sp.simplify(res[0]-target)==0
    assert all(sp.simplify(b[j]-b[d-1])==0 for j in range(1,d-1))
print("A. d=3,4,5: ansatz (u,0,..,0) reduces the master equation exactly to u_s+q d_p(p u^2)=0, passive equations vanish, r=const along the flow")
# B. V=q y u, y=sqrt p gives V_s + V V_y = 0
s,y,qq=sp.symbols('s y q',positive=True); uu=sp.Function('u')
u=uu(s,y**2); V=qq*y*u
Pp=sp.symbols('Pp',positive=True)
lhs=sp.diff(V,s)+V*sp.diff(V,y)
burg=(sp.diff(uu(s,Pp),s)+qq*sp.diff(Pp*uu(s,Pp)**2,Pp)).subs(Pp,y**2)
print("B. V_s+VV_y - q y (u_s+q(pu^2)_p) =",sp.simplify(sp.expand(lhs-qq*y*burg.doit())))
# C. nonpotentiality at p=1/4, r=0 (chi=beta=1 there)
k,al,q3,tt=sp.symbols('k alpha q tt',positive=True)
m1=sp.Rational(1,4); r2=2*tt  # m2+=tt, md-=tt  => r2=m2-md increases by 2tt
theta=sp.sqrt(m1)-sp.Rational(1,2)-al*r2
G=(2-sp.tanh(k*theta))/sp.sqrt(m1)/q3
print("C. dG/dm2 (m_d compensating) at p=1/4,r=0:",sp.simplify(sp.diff(G,tt).subs(tt,0)),"(claimed 4 alpha k/q); d(g2-gd)/dm1 = 0")
# D. G_k bounds and v0 in [0,3]: p in (0,1], chi in [0,1], beta tanh in [-1,1]
pp=np.linspace(1e-6,1,200001); ok=True
for chi in np.linspace(0,1,11):
    for bt in (-1,0,1):
        mask=(pp<1/64)|(chi==1)
        mask&=~((pp<=1/128)&(chi>0))
        G=24*(1-chi)+chi*(2-bt)/np.sqrt(pp)
        v0=np.sqrt(pp)*G
        ok&=bool(((G[mask]>=1-1e-12)&(G[mask]<=34)&(v0[mask]>=0)&(v0[mask]<=3+1e-12)).all())
print("D. q*G_k in [1,34] and v0 in [0,3] on admissible (p,chi) combinations:",ok)
# E. Cole-Hopf viscous Burgers: moments, shock location, scaled derivative bounds
def gibbs(x,s,nu,lam,k,z):
    S=2*z-(lam/k)*np.log(np.cosh(k*z))+(x-z)**2/(2*s)
    w=np.exp(-(S-S.min())/(2*nu)); w/=w.sum()
    return S,w
def stats(x,s,nu,lam,k):
    z=np.linspace(x-4*s-0.5,x+0.5,400001)
    S,w=gibbs(x,s,nu,lam,k,z)
    Ez=(w*z).sum(); Z=z-Ez; A=S-(w*S).sum(); R=-np.log(np.cosh(k*z))/k; Rc=R-(w*R).sum()
    var=(w*Z*Z).sum(); W=(x-Ez)/s; Q=var/(2*nu*s*s)-1/s
    return dict(w=W,Q=Q,var=var,
        wx=-Q, wxx=-(w*Z**3).sum()/(4*nu**2*s**3), wnu=-(w*Z*A).sum()/(2*nu**2*s),
        wl=(w*Z*Rc).sum()/(2*nu*s), wxl=(w*Z*Z*Rc).sum()/(4*nu**2*s**2),
        wll=-(w*Z*Rc*Rc).sum()/(4*nu**2*s))
k=8.; s=0.25; lam=1.
# formula check against finite differences at moderate nu
nu=0.02; x=0.3; h=1e-4
f=lambda x,nu,lam: stats(x,s,nu,lam,k)['w']
st=stats(x,s,nu,lam,k)
fd=dict(wx=(f(x+h,nu,lam)-f(x-h,nu,lam))/(2*h),wnu=(f(x,nu+h*1e-1,lam)-f(x,nu-h*1e-1,lam))/(2*h*1e-1),
        wl=(f(x,nu,lam+h)-f(x,nu,lam-h))/(2*h),
        wxx=(f(x+1e-3,nu,lam)-2*f(x,nu,lam)+f(x-1e-3,nu,lam))/1e-6)
print("E1. moment formulas vs finite differences:",{kk:(round(st[kk],5),round(fd[kk],5)) for kk in fd})
# PDE residual w_s + w w_x - nu w_xx
ws=(stats(x,s+1e-4,nu,lam,k)['w']-stats(x,s-1e-4,nu,lam,k)['w'])/2e-4
print(f"E2. viscous Burgers residual at (s,x)=({s},{x}), nu={nu}: {ws+st['w']*st['wx']-nu*st['wxx']:.2e}")
print("E3. shock at x=2s for s>1/k: w(s,2s) =",round(stats(2*s,s,1e-4,1.,k)['w'],6),"(symmetric front, value 2)")
print("E4. scaled derivatives / (1+Q), max over x in [2s-0.05,2s+0.05], lam in {0.5,1}:")
for nu in (1e-2,3e-3,1e-3,3e-4):
    mx={kk:0 for kk in ('nu*wxx','nu*wnu','nu*wxl','nu*wll','wl')}
    for lam in (0.5,1.0):
        for x in np.linspace(2*s-0.05,2*s+0.05,21):
            st=stats(x,s,nu,lam,k); c=1+st['Q']
            for kk,v in (('nu*wxx',nu*st['wxx']),('nu*wnu',nu*st['wnu']),('nu*wxl',nu*st['wxl']),('nu*wll',nu*st['wll']),('wl',st['wl'])):
                mx[kk]=max(mx[kk],abs(v)/c)
    print(f"   nu={nu:g}: "+", ".join(f"{kk}={v:.3g}" for kk,v in mx.items()))
# F. collar estimate |E z - z*| <= 16 k^2 nu s^2 for |x|>=7/64, s<=T0 small
k=8.; worst=0
for s in (0.005,0.01):
    for x in (-0.2,-7/64,7/64,0.2):
        for nu in (1e-3,1e-4):
            z=np.linspace(x-4*s-0.05,x+0.05,400001); S,w=gibbs(x,s,nu,1.,k,z)
            zs=z[S.argmin()]; worst=max(worst,abs((w*z).sum()-zs)/(16*k*k*nu*s*s))
print(f"F. collar bound: max |E z - z*|/(16k^2 nu s^2) = {worst:.3f} (claimed <= 1)")
