"""Explicit check of the cylinder isomorphism A[w] = k^[m+4] for
  H = X^2 F - (1+2SX) J - P^2 J^2 - P U1,  X = S^2 + psi^3 + P^2 F,
(OpenAI 'An explicit failure of complex affine-space cancellation', Prop. 2.2 / Chitayat arXiv:2611.38340 Prop. 3.7),
for psi = U1 (m=1, the OpenAI fourfold) and psi = U1*U2 (m=2, Chitayat Example 7.3).
Checks: Lemma 3.2 identity; Lemma 3.4 inverse; the LND Delta (values (4)), Delta H = P^3, Delta nilpotent on generators;
identity (2.9)/(7); the explicit root L* and identity (2.11); identity (2.13); then the maps
  theta: k[P,S,U,M,E] -> T = P[w]/(H + P^3 w)    (E -> e0)
  kappa: P[w] -> k[P,S,U,M,E]                    (F,J via L = L*+P^3 E, w -> W(E))
satisfy kappa(H+P^3 w) = 0, kappa(theta(g)) = g on generators, and theta(kappa(g)) = g in T
(checked in T[1/P] by substituting w = -H/P^3, which suffices since H + P^3 w is prime and P is not in it)."""
import sympy as sp, sys
def run(m, psi_fn, label):
    P,S,F,J,w,M,E,Lv,Zv=sp.symbols('P S F J w M E L Z')
    U=sp.symbols('U1:%d'%(m+1))
    psi=psi_fn(U); phi=psi**3
    X=S**2+phi+P**2*F; Y=S+X*(X-phi); Zz=S*X+P**2*J
    H=sp.expand(X**2*F-(1+2*S*X)*J-P**2*J**2-P*U[0])
    ok=lambda e: sp.expand(e)==0
    print(f"== {label}")
    print(" Lemma 3.2  XY - Z(Z+1) = P^2 (H + P U1):", ok(X*Y-Zz*(Zz+1)-P**2*(H+P*U[0])))
    X0=S**2+phi
    L=X0**2*F-(1+2*S*X0)*J; Mx=(1-2*S*X0)*F+4*S**2*J
    FL=4*S**2*Lv+(1+2*S*X0)*M; JL=-(1-2*S*X0)*Lv+X0**2*M
    print(" Lemma 3.4  inverse linear change:", ok(FL.subs({Lv:L,M:Mx})-F) and ok(JL.subs({Lv:L,M:Mx})-J), "; det =", sp.expand(4*S**2*X0**2+(1+2*S*X0)*(1-2*S*X0)))
    # Delta: derivation of k[P,S,U,F,J]
    phi1=sp.diff(phi,U[0])
    dvals={P:0,S:-P**2*X*phi1,F:(1+2*S*X)*phi1,J:X**2*phi1,U[0]:-P**2}
    for u in U[1:]: dvals[u]=0
    gens=[P,S,F,J]+list(U)
    D=lambda f: sp.expand(sum(sp.diff(f,g)*dvals[g] for g in gens))
    print(" Delta kills X, Y, Z:", ok(D(X)), ok(D(Y)), ok(D(Zz)), "; Delta H = P^3:", ok(D(H)-P**3))
    # local nilpotence on generators
    nil={}
    for g in gens:
        f=g; n=0
        while f!=0 and n<40: f=D(f); n+=1
        nil[str(g)]=n
    print(" Delta^n(g)=0 with n =",nil)
    def expD(f,t):
        out=0; term=f; i=0
        while term!=0:
            out+=t**i/sp.factorial(i)*term; term=D(term); i+=1
        return sp.expand(out)
    print(" Phi(H) = H + P^3 w:", ok(expD(H,w)-H-P**3*w))
    # (2.9)
    HL=sp.expand(H.subs({F:FL,J:JL},simultaneous=True))
    QL=sp.expand((2*X0*F**2-2*S*F*J-J**2).subs({F:FL,J:JL},simultaneous=True))
    print(" (2.9) H(L) = L - P U1 + P^2 Q(L) + P^4 F(L)^3:", ok(HL-(Lv-P*U[0]+P**2*QL+P**4*FL**3)))
    C=QL.subs(Lv,0); Q1=sp.expand(sp.cancel((QL-C)/Lv)); Ls=P*U[0]-P**2*C
    print(" (2.11) H(L*) = P^3((U1-PC)Q1(L*) + P F(L*)^3):", ok(HL.subs(Lv,Ls)-P**3*((U[0]-P*C)*Q1.subs(Lv,Ls)+P*FL.subs(Lv,Ls)**3)))
    h=U[0]-P*QL-P**3*FL**3-P**2*w
    e0=-w-P*FL**3-Q1*h
    print(" H(L)+P^3 w = L - P h:", ok(HL+P**3*w-(Lv-P*h)))
    print(" (2.13) P^3 e0 - (L-L*) = (P^2 Q1 - 1)(H(L)+P^3 w):", ok(P**3*e0-(Lv-Ls)-(P**2*Q1-1)*(HL+P**3*w)))
    Wz=sp.expand(sp.cancel(-HL.subs(Lv,Ls+P**3*Zv)/P**3))
    print(" W(Z) = -H(L*+P^3 Z)/P^3 is a polynomial:", sp.denom(sp.together(Wz))==1)
    # kappa on k[P,S,U,F,J,w] -> k[P,S,U,M,E]
    Lk=Ls+P**3*E
    kap={F:sp.expand(FL.subs(Lv,Lk)),J:sp.expand(JL.subs(Lv,Lk)),w:sp.expand(Wz.subs(Zv,E))}
    K=lambda f: sp.expand(f.subs(kap,simultaneous=True))
    print(" kappa(H + P^3 w) = 0:", ok(K(H+P**3*w)))
    # theta: generators P,S,U,M,E -> P,S,U,Mx,e0(in F,J,w)
    e0FJ=sp.expand(e0.subs({Lv:L,M:Mx},simultaneous=True))
    print(" kappa(theta(M)) = M:", ok(K(Mx)-M), "; kappa(theta(E)) = E:", ok(K(e0FJ)-E))
    # theta(kappa(g)) = g in T: substitute E->e0FJ, M->Mx, then w -> -H/P^3 and compare
    th={M:Mx,E:e0FJ}
    wsub=-H/P**3
    res=[]
    for g in (F,J,w):
        tk=kap[g].subs(th,simultaneous=True)
        res.append(sp.simplify(sp.cancel((tk-g).subs(w,wsub)))==0)
    print(" theta(kappa(F,J,w)) = (F,J,w) in T:", res)
    print(" total size of kappa(w) (terms):", len(sp.Add.make_args(kap[w])))
run(1, lambda U: U[0], "m=1, psi=U1 (the OpenAI fourfold)")
run(2, lambda U: U[0]*U[1], "m=2, psi=U1*U2 (Chitayat Example 7.3)")
