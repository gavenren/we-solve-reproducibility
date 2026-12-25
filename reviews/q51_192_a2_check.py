"""Independent numerical checks for ECON-Q51-192-A2 (written from the manuscript, not from the author's script)."""
import numpy as np, math
from scipy.optimize import linprog, brentq, minimize_scalar
rng=np.random.default_rng(11)
# ---- Proposition 1 ----
print("Prop 1: sup_theta f_theta(x) vs C_q x^q")
for q in [0.25,0.5,1.0]:
    Cq=(3-q)/3*(q/(3-q))**(q/3); worst=0
    for x in [1e-6,1e-3,0.1,0.5,1.0]:
        th=np.concatenate([np.geomspace(1e-12,1,400001),[1.0]]); val=(th**q*x**3/(th**3+x**3)).max()
        worst=max(worst,abs(val-Cq*x**q)/(Cq*x**q))
    print(f"  q={q}: C_q={Cq:.6f}, max rel. error over 5 pulses = {worst:.1e}")
print("  q=1 right rate 2^(2/3)/3 =",2**(2/3)/3)
# ---- Section 3.4 examples, compensation solved numerically ----
def comp(Ws,x):
    F=lambda T: min(W(x,T) for W in Ws)
    return brentq(F,-0.4,10)
W1=lambda x,T: math.log(1+T)-x; W2=lambda x,T: math.log(1+2*T)-4*x
h=1e-6
print("3.4(a): right rate",comp([W1,W2],h)/h,"(claimed 2), left rate",comp([W1,W2],-h)/(-h),"(claimed 1)")
Wn=[lambda x,T: math.log(1+T)]+[ (lambda n: (lambda x,T: 1/n+math.log(1+T)-2*x))(n) for n in range(1,20001)]
for hh in [1e-2,1e-3]:
    print(f"3.4(b): C(h)/h at h={hh}: {comp(Wn,hh)/hh:.4f} (claimed limit 2; family truncated at n=20000, so C(h)=exp(2h-1/20000)-1; model 0 alone gives 0)")
# ---- Theorem 4 ----
def minimax(l,u,kap,L,A):
    km,kp=kap+L,kap-L
    xm,xp=min(A,l/km),min(A,u/kp)
    Fm=lambda a:l*a-km*a*a/2; Fp=lambda a:u*a-kp*a*a/2
    vm,vp=Fm(xm),Fp(xp)
    if abs(xm-xp)<1e-14: return xm,0.0
    a=brentq(lambda a: L*a*a+(u-l)*a+vm-vp,xm,xp)
    return a,max(vm-Fm(a),vp-Fp(a))
print("Theorem 4 table (l=40,u=100,kappa=2):")
for L,A in [(0,100),(0.5,100),(0.5,50),(0.5,10)]:
    a,R=minimax(40,100,2,L,A); print(f"  L={L} A={A}: a*={a:.6f} R*={R:.6f}")
a,R=minimax(40,40,2,0.5,100); print(f"  singleton l=u=40, L=0.5, A=100: a*={a:.6f} R*={R:.6f}")
# closed forms (25)-(26)
km,kp=2.5,1.5; a25=(math.sqrt(km)*40/km+math.sqrt(kp)*100/kp)/(math.sqrt(km)+math.sqrt(kp))
R26=0.5*(math.sqrt(km*kp)/(math.sqrt(km)+math.sqrt(kp)))**2*(100/kp-40/km)**2
print("  closed forms (25),(26) at L=0.5, A=100:",a25,R26)
# brute force: random C^1 G in the class never exceed max(R-,R+); grid minimax agrees
bad=0; agg=[]
for trial in range(300):
    l=rng.uniform(0,50);u=l+rng.uniform(0,60);kap=rng.uniform(0.5,3);L=rng.uniform(0,0.9*kap);A=rng.uniform(1,80)
    grid=np.linspace(0,A,2001)
    km,kp=kap+L,kap-L
    Fm=l*grid-km*grid**2/2; Fp=u*grid-kp*grid**2/2
    Rm=Fm.max()-Fm; Rp=Fp.max()-Fp; bound=np.maximum(Rm,Rp)
    worst=np.zeros_like(grid)
    for k in range(20):
        s=rng.uniform(l,u); w=np.clip(np.cumsum(rng.normal(0,1,grid.size))/30,-1,1)  # remainder shape in [-1,1]
        Gp=s-kap*grid+L*grid*w
        G=np.concatenate([[0],np.cumsum((Gp[1:]+Gp[:-1])/2*np.diff(grid))])
        reg=G.max()-G; worst=np.maximum(worst,reg)
        if np.any(reg>bound+1e-6*(1+bound.max())): bad+=1
    a,R=minimax(l,u,kap,L,A)
    agg.append(abs(bound.min()-R)/(1+R))
print("Theorem 4: 300 random classes x 20 random members: violations of the upper bound",bad,
      "; grid minimax vs formula, max relative gap",max(agg))
# ---- Theorem 3 on a concrete continuous-state class ----
# X=[0,inf), v=1+z, p=2, M=6, d(z)=z, l(z)=1+0.5*sin(z), one moment h(z)=z with b=1.5, lambda0=0.8
# anchor P0 = Exp(1): E v^2 = 1+2+2 = 5, E z = 1, E l = 1+0.5*E sin z = 1+0.25 = 1.25
p=2;M=6.0;b1=1.5;lam0=0.8
d=lambda z:z; ell=lambda z:1+0.5*np.sin(z); hmom=lambda z:z; v=lambda z:1+z
ad,al,ah=1.0,1.5,1.0
sig0,sig1,sigl=M-5.0,b1-1.0,1.25-lam0; Lam0=1.25; S0=1.0/1.25
B=ad*M**(1/p)/lam0
res=[]
for Rcap,ngrid in [(20,20000),(40,80000),(60,180000)]:
    zmax=Rcap-1; G=np.linspace(0,zmax,ngrid+1); step=G[1]-G[0]
    # nearest-left map: errors <= Lipschitz*step
    eta={'d':step,'l':0.5*step,'h':step}; eta0=2*Rcap*step  # |v^2 diff| <= 2 v * step on K_R
    z0=0.0
    eps={g:eta[g]+a*M/Rcap**(p-1)+abs(f(z0))*M/Rcap**p for g,a,f in [('d',ad,d),('l',al,ell),('h',ah,hmom)]}
    lamR=lam0-eps['l']
    n=G.size
    # Charnes-Cooper LP: vars y (n), tau
    A_ub=[np.append(v(G)**p,-(M+eta0)),np.append(hmom(G),-(b1+eps['h'])),np.append(np.zeros(n),lamR)]
    b_ub=[0,0,1]
    A_eq=[np.append(np.ones(n),-1),np.append(ell(G),0)]; b_eq=[0,1]
    out=[]
    for sgn in [1,-1]:
        r=linprog(sgn*np.append(d(G),0),A_ub=np.array(A_ub),b_ub=b_ub,A_eq=np.array(A_eq),b_eq=b_eq,bounds=[(0,None)]*(n+1),method='highs')
        out.append(sgn*r.fun)
    LR,UR=out
    BR=ad*(M+eta0)**(1/p)/lamR; Delta=(eps['d']+B*eps['l'])/lamR
    th=max(eta0/(sig0+eta0),eps['l']/(sigl+eps['l']),eps['h']/(sig1+eps['h']))
    Gam=(BR+abs(S0))*th*Lam0/((1-th)*lamR+th*Lam0)
    res.append((Rcap,ngrid,LR,UR,Delta,Gam,(LR-Delta,LR+Gam),(UR-Gam,UR+Delta)))
    print(f"Theorem 3, R={Rcap}, grid {ngrid}: L_R={LR:.4f} U_R={UR:.4f} Delta={Delta:.3f} Gamma={Gam:.3f}  S_min in [{LR-Delta:.3f},{LR+Gam:.3f}]  S_max in [{UR-Gam:.3f},{UR+Delta:.3f}]")
lo=max(r[6][0] for r in res); hi=min(r[6][1] for r in res); lo2=max(r[7][0] for r in res); hi2=min(r[7][1] for r in res)
print("  certified enclosures from all resolutions are mutually consistent:",lo<=hi and lo2<=hi2)
# explicit admissible laws must have S inside [S_min-encl lower, S_max-encl upper]
Ss=[]
for k in range(2000):
    # two-point laws checked for admissibility exactly
    z1,z2=rng.uniform(0,6,2); w=rng.uniform()
    Ev2=w*v(z1)**2+(1-w)*v(z2)**2; Ez=w*z1+(1-w)*z2; El=w*ell(z1)+(1-w)*ell(z2)
    if Ev2<=M and Ez<=b1 and El>=lam0: Ss.append((w*z1+(1-w)*z2)/El)
print(f"  {len(Ss)} admissible two-point laws: S in [{min(Ss):.4f},{max(Ss):.4f}], inside [{lo:.3f},{hi2:.3f}]:",min(Ss)>=lo-1e-9 and max(Ss)<=hi2+1e-9)
