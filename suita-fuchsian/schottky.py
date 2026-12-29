"""Suita inequality in Fuchsian form for Schottky groups: S = sum_g g'(0) (complex derivative, identity included) should be
real and satisfy S >= P = prod_{g != id} |g(0)|^2   (Blocki 2013 / Guan-Zhou 2015, via K_{D/G}(0) = S/pi and c_beta(0)^2 = P).
Words enumerated by reduced length; shell sums show geometric decay; tail bounded by the ratio of the last shells."""
import mpmath as mp, itertools, random
mp.mp.dps=30
def mob(theta,a):  # z -> e^{i theta}(z-a)/(1-conj(a) z), as 2x2 matrix
    e=mp.expjpi(theta/mp.pi)
    return mp.matrix([[e, -e*a],[-mp.conj(a), 1]])
def inv(M): return mp.matrix([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]])
def at0(M):  # value and derivative at 0
    a,b,c,d=M[0,0],M[0,1],M[1,0],M[1,1]
    return b/d, (a*d-b*c)/d**2
def run(gens,L):
    G=[];[G.extend([g,inv(g)]) for g in gens]
    m=len(G); invidx=[i^1 for i in range(m)]
    S=mp.mpc(1); logP=mp.mpf(0); shells=[]
    layer=[(mp.eye(2),-1)]
    for l in range(1,L+1):
        new=[]; sS=mp.mpc(0); sP=mp.mpf(0)
        for M,last in layer:
            for i in range(m):
                if last>=0 and i==invidx[last]: continue
                N=M*G[i]; v,dv=at0(N); sS+=dv; sP+=mp.log(abs(v)**2); new.append((N,i))
        S+=sS; logP+=sP; shells.append((abs(sS),abs(sP))); layer=new
    return S,mp.e**logP,shells
random.seed(1)
cases=[ [(0.0,mp.mpf('0.9'))],                                   # cyclic hyperbolic (annulus)
        [(0.7,mp.mpf('0.97')),(2.0,mp.mpc('-0.5','0.8')),(4.0,mp.mpc('0.1','-0.95'))]]
def schottky_ok(gens):
    # isometric circles of g and g^{-1}: centres 1/conj(a) and -e^{i theta}/conj(a), radius sqrt(1-|a|^2)/|a|; pairwise disjoint => classical Schottky
    C=[]
    for t,a in gens:
        a=mp.mpc(a); r=mp.sqrt(1-abs(a)**2)/abs(a); C+= [(1/mp.conj(a),r),(-mp.expjpi(mp.mpf(t)/mp.pi)/mp.conj(a),r)]
    return all(abs(C[i][0]-C[j][0])>C[i][1]+C[j][1] for i in range(len(C)) for j in range(i))
for gens in cases:
    print('classical Schottky (disjoint isometric circles):',schottky_ok(gens))
    Ms=[mob(mp.mpf(t),mp.mpc(a)) for t,a in gens]
    L=12 if len(gens)==1 else (9 if len(gens)==2 else 6)
    S,P,sh=run(Ms,L)
    r=sh[-1][0]/sh[-2][0]
    print(f"gens={[(float(t),complex(a)) for t,a in gens]} L={L}: S={mp.nstr(S,12)}  P={mp.nstr(P,12)}  S-P={mp.nstr(S.real-P,8)}  last shell |dS|={mp.nstr(sh[-1][0],3)} ratio={mp.nstr(r,3)}  sum|g'(0)| >= 1 trivially")
