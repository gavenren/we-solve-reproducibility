# Exact Laurent expansions (python-flint) of sw = sum sin 2theta_j, L = (1/4) sum sin(2theta_j) Q_j, A_O (pedal area from O)
# and G = A_O*sw + 2|L|^2 for a polygon Q_j = (X sn w_j, Y cn w_j), w_j = u0 + shift + j*delta, near special u0.
# Normalisation: caustic semi-axes (1, kp), billiard ellipse (d/c, kp/c), outer ellipse (d^2/c^2, kp/c^2);
# s,c,d = sn,cn,dn(delta/2; k).  True point = (x, rho*Yh) with rho^2 in Q(k,s)[c,d]; we work with (x, Yh).
#   family 'A' : w = iK'+K+y : sn = dn y/(k cn y), cn = i*kp*Yh,  Yh(eps) built from chat=-1/(k cn y), dhat = sn y/cn y
#   family 'P' : w = iK'+y   : sn = 1/(k sn y),    cn = i*Yh,     Yh = -dn y/(k sn y)   (y = 0 handled as a Laurent series)
# Pass Y = (true y-semi-axis)/kp; then true y = rho*Yh with rho = i*kp^2 (family A) or rho = i*kp (family P).  dot = x x' + rho^2 Yh Yh',  cross = rho * crp.
import sys; sys.path.insert(0,'.')
from alg import *
PREC=int(sys.argv[2]) if len(sys.argv)>2 else 10
k,s,c,d=k_,s_,c_,d_
k2=k*k; k4=k2*k2; k6=k4*k2; kp2=1-k2
def fr(n,m): return A([F.w(n)/m,0,0,0])
def ser(cf): return Ser(0,[A.w(cf.get(n,0)) for n in range(PREC)])
se=ser({1:1,3:-(1+k2)*fr(1,6),5:(1+14*k2+k4)*fr(1,120),7:-(1+135*k2+135*k4+k6)*fr(1,5040),9:(1+1228*k2+5478*k4+1228*k6+k4*k4)*fr(1,362880)})
ce=ser({0:1,2:fr(-1,2),4:(1+4*k2)*fr(1,24),6:-(1+44*k2+16*k4)*fr(1,720),8:(1+408*k2+912*k4+64*k6)*fr(1,40320)})
de=ser({0:1,2:-k2*fr(1,2),4:k2*(4+k2)*fr(1,24),6:-k2*(16+44*k2+k4)*fr(1,720),8:k2*(64+912*k2+408*k4+k6)*fr(1,40320)})
def add(X1,X2):
    (s1,c1,d1),(s2,c2,d2)=X1,X2; Dn=(1-k2*s1*s1*s2*s2).inv()
    return ((s1*c2*d2+s2*c1*d1)*Dn,(c1*c2-s1*s2*d1*d2)*Dn,(d1*d2-k2*s1*s2*c1*c2)*Dn)
def neg(X): return (-X[0],X[1],X[2])
half=(s,c,d)
mult={1:half}                      # multiples of delta/2
for n in range(2,9): mult[n]=add(mult[n-1],half)
def y_of(n2):                      # sn,cn,dn of n2*delta/2 (n2 may be negative)
    if n2==0: return (A.w(0),A.w(1),A.w(1))
    return mult[n2] if n2>0 else neg(mult[-n2])
def point(fam,n2,X,Y):
    """Q at w = (iK'+K or iK') + n2*delta/2 + eps, as model series (x, Yh)."""
    if fam=='P' and n2==0:
        si=se.inv(); return (si*(X/k), (de*si)*((-1)*(A.w(1)/k))*Y)
    sy,cy,dy=y_of(n2)
    if fam=='A':
        sX=dy/(k*cy); ch=A.w(-1)/(k*cy); dh=sy/cy; cd_=(-1)*kp2*ch*dh       # cX dX = -kp^2 ch dh
        Dinv=(1-k2*sX*sX*se*se).inv()
        return ((sX*ce*de + cd_*se)*Dinv*X, (ch*ce - sX*dh*se*de)*Dinv*Y)
    else:
        sX=A.w(1)/(k*sy); ch=(-1)*dy/(k*sy); dh=(-1)*cy/sy; cd_=(-1)*ch*dh   # cX = i ch, dX = i dh
        Dinv=(1-k2*sX*sX*se*se).inv()
        return ((sX*ce*de + cd_*se)*Dinv*X, (ch*ce - sX*dh*se*de)*Dinv*Y)
def analyse(label,pts,rho2,js,full=False):
    """pts: dict j -> model point; js: indices whose w_j enter; sides for feet: those with both ends in pts."""
    dot=lambda p,q: p[0]*q[0]+rho2*p[1]*q[1]
    crp=lambda p,q: p[0]*q[1]-p[1]*q[0]
    sub=lambda p,q: (p[0]-q[0],p[1]-q[1])
    def wp(j):
        u=sub(pts[j-1],pts[j]); v=sub(pts[j+1],pts[j]); return 2*dot(u,v)*crp(v,u)/(dot(u,u)*dot(v,v))   # true w = rho*wp
    def foot(j):
        D=sub(pts[j+1],pts[j]); t=(pts[j][1]*D[0]-pts[j][0]*D[1])/(D[0]*D[0]+rho2*D[1]*D[1])
        return ((-1)*rho2*t*D[1], t*D[0])        # true foot = (x, rho*Yh)
    W={j:wp(j) for j in js}
    sw=sum((W[j] for j in js[1:]),W[js[0]])
    Lx=sum((W[j]*pts[j][0] for j in js[1:]),W[js[0]]*pts[js[0]][0])
    Ly=sum((W[j]*pts[j][1] for j in js[1:]),W[js[0]]*pts[js[0]][1])
    fs=[j for j in sorted(pts) if j+1 in pts]
    Fo={j:foot(j) for j in fs}
    terms=[crp(Fo[j],Fo[j+1]) for j in fs if j+1 in Fo]
    AO=sum(terms[1:],terms[0])
    # true: sw = rho*sw', Lx = rho*Lx'/4, Ly = rho^2*Ly'/4, A_O = rho*AO'/2 ; G = A_O sw + 2(Lx^2+Ly^2)
    #   = rho^2 [AO' sw'/2 + Lx'^2/8] + rho^4 Ly'^2/8
    def nz(S): return Ser(S.val,list(S.co)).norm()
    out={}
    for nm,S in (('sw',sw),('Lx',Lx),('Ly',Ly),('AO',AO)):
        S=nz(S); out[nm]=S; print('  %s %-3s valuation %d (known to e^%d)'%(label,nm,S.val,S.top()),flush=True)
    return out
def coef(S,n): return S.co[n-S.val] if S.val<=n<=S.top() else A.w(0)
