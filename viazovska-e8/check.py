"""Independent numerical reproduction of the key inequalities in Viazovska's E8 proof (arXiv:1603.04246, Thm 4, eq. (62)):
 A(t) = -t^2 phi0(i/t) - (36/pi^2) psi_I(it) < 0 and B(t) = -t^2 phi0(i/t) + (36/pi^2) psi_I(it) > 0 for t>0,
which give g(r)<=0 for r>sqrt2 and ghat(r)>=0 for r>sqrt2.
phi0 = 1728 (E2 E4 - E6)^2 / (E4^3 - E6^2) is checked against the paper's q-expansion (34);
psi_I = h - h|_{-2}ST, h = 128 (th00^4 + th01^4)/th10^8, computed directly from the slash action and
compared with the closed form 128(th00^4+th01^4)/th10^8 + 128(th01^4-th10^4)/th00^8.
Grid check only (floating point, 220 digits); the paper's proof uses interval arithmetic plus asymptotics."""
from mpmath import mp, mpf, mpc, exp, pi, jtheta, nsum, inf, linspace
mp.dps=220
I=mpc(0,1)
from functools import lru_cache
@lru_cache(None)
def sig(k,n): return sum(d**(k-1) for d in range(1,n+1) if n%d==0)
def eis(k,z,N=3000):
    q=exp(2*pi*I*z); c={2:-24,4:240,6:-504}[k]
    s=mpc(0); qn=mpc(1)
    for n in range(1,N):
        qn*=q
        if abs(qn)<mpf(10)**(-(mp.dps+25)): break
        s+=sig(k,n)*qn
    return 1+c*s
def phi0(z):
    E2,E4,E6=eis(2,z),eis(4,z),eis(6,z)
    return 1728*(E2*E4-E6)**2/(E4**3-E6**2)
def th(z):
    q=exp(pi*I*z); return jtheta(3,0,q),jtheta(4,0,q),jtheta(2,0,q)  # th00, th01, th10
def h(z):
    a,b,c=th(z); return 128*(a**4+b**4)/c**8
def psiI_direct(z):
    w=z+1; return h(z)-w**2*h(-1/w)
def psiI_closed(z):
    a,b,c=th(z); return 128*(a**4+b**4)/c**8+128*(b**4-c**4)/a**8
# (1) q-expansion of phi0: coefficients of q^1, q^2 at z = i*y via fitting is awkward; instead compare with truncated series
z=mpc(0,2); q=exp(2*pi*I*z)
ser=518400*q+31104000*q**2+870912000*q**3+15697152000*q**4
print("phi0(2i) =",mp.nstr(phi0(z).real,15)," series(4 terms) =",mp.nstr(ser.real,15))
# (2) psi_I closed form vs slash definition
for z in (mpc(0,1),mpc(0.3,0.8),mpc(-0.2,1.5)):
    print("psi_I direct vs closed at",z,":",mp.nstr(abs(psiI_direct(z)-psiI_closed(z)),3))
# (3) sign grid
worstA=-inf; worstB=inf; n=0
ts=[mpf(k)/100 for k in range(5,100)]+[mpf(k)/10 for k in range(10,150)]
for t in ts:
    P=-t**2*phi0(I/t); Q=36/pi**2*psiI_closed(I*t)
    A=(P-Q).real; B=(P+Q).real; n+=1
    # report relative to exponential scale to avoid trivial underflow comparisons
    worstA=max(worstA,A/abs(P.real+Q.real if abs(P.real)+abs(Q.real)>0 else 1)); worstB=min(worstB,B/(abs(P.real)+abs(Q.real)))
    if A>=0 or B<=0: print("VIOLATION at t=",t,A,B)
print(f"{n} grid points t in [0.05,14.9]: max A/(|P|+|Q|) = {mp.nstr(worstA,6)} (<0 required), min B/(|P|+|Q|) = {mp.nstr(worstB,6)} (>0 required)")
for t in (mpf("0.1"),mpf(1),mpf(5),mpf(10),mpf("14.9")):
    P=-t**2*phi0(I/t); Q=36/pi**2*psiI_closed(I*t)
    print(f"t={t}: A={mp.nstr((P-Q).real,8)}, B={mp.nstr((P+Q).real,8)}")
