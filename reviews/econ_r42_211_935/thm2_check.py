"""Exact/LP checks of Theorem 2 and Section 3 claims in We-Solve issue #935 (ECON-R42-211)."""
import itertools
from fractions import Fraction as Fr
from scipy.optimize import linprog
ROADS = ['E','C','A','B','D']
ST = list(itertools.product([0,1], repeat=5))   # 1 = failed
idx = {r:i for i,r in enumerate(ROADS)}
def target(r1,r2):
    if r1==r2: return Fr(1,2)
    s={r1,r2}
    if 'E' in s: return Fr(3,8)
    if 'C' in s: return Fr(19,40)
    return Fr(9,20)
pairs=[(r1,r2) for r1,r2 in itertools.combinations_with_replacement(ROADS,2)]
A_eq=[[1]*32]; b_eq=[1]
for r1,r2 in pairs:
    A_eq.append([s[idx[r1]]*s[idx[r2]] for s in ST]); b_eq.append(float(target(r1,r2)))
def qvec(X): return [s[0]*s[1]*s[idx[X]] for s in ST]
print("15 single/pair constraints:", len(pairs))
for X in 'ABD':
    lo=linprog(qvec(X),A_eq=A_eq,b_eq=b_eq,bounds=[(0,1)]*32,method='highs').fun
    hi=-linprog([-v for v in qvec(X)],A_eq=A_eq,b_eq=b_eq,bounds=[(0,1)]*32,method='highs').fun
    print(f"q_{X} range by LP: [{lo:.12f}, {hi:.12f}]   (claim [0.35, 0.375])")
# corners of the cube jointly feasible?
allok=True
for corner in itertools.product([Fr(7,20),Fr(3,8)],repeat=3):
    Ae=A_eq+[qvec(X) for X in 'ABD']; be=b_eq+[float(v) for v in corner]
    r=linprog([0]*32,A_eq=Ae,b_eq=be,bounds=[(0,1)]*32,method='highs')
    allok &= (r.status==0)
print("all 8 cube corners jointly feasible (LP):", allok)

# exact mixture construction
def Qs(s):
    # law on (C,A,B,D) failure patterns
    L={}
    tot=Fr(1,2)-sum(s.values())
    full=(1,1,1,1); empty=(0,0,0,0)
    L[full]=L.get(full,0)+tot; L[empty]=L.get(empty,0)+tot
    for X,i in (('A',1),('B',2),('D',3)):
        for base in (full,empty):
            pt=list(base); pt[i]=1-pt[i]; pt=tuple(pt)
            L[pt]=L.get(pt,0)+s[X]
    return L
def mixture(s):
    sp={X:Fr(1,10)-s[X] for X in s}
    M={}
    def add(pt,w): M[pt]=M.get(pt,0)+w
    add((1,1,1,1,1),Fr(1,4)); add((0,0,0,0,0),Fr(1,4))
    for pt,w in Qs(s).items(): add((1,)+pt,w/4)
    for pt,w in Qs(sp).items(): add((0,)+pt,w/4)
    return M
import random
random.seed(3); ok=True
grid=[Fr(0),Fr(1,10),Fr(1,20),Fr(1,30),Fr(7,100)]
for sA in grid:
  for sB in grid:
    for sD in grid:
        s={'A':sA,'B':sB,'D':sD}; M=mixture(s)
        ok &= all(v>=0 for v in M.values()) and sum(M.values())==1
        for r1,r2 in pairs:
            ok &= sum(w for pt,w in M.items() if pt[idx[r1]] and pt[idx[r2]])==target(r1,r2)
        for X in 'ABD':
            ok &= sum(w for pt,w in M.items() if pt[0] and pt[1] and pt[idx[X]])==Fr(3,8)-s[X]/4
print("mixture: all 15 probabilities exact and q_X = 3/8 - s_X/4 on a 125-point grid:", ok)

# panel attaining m-1 switches
def panel_check(m, decisions):
    rows=[]
    for j in range(m):
        sA = Fr(0) if decisions[j] else Fr(1,10)
        q={'A':Fr(3,8)-sA/4,'B':Fr(3,8)-Fr(j*j,m*m)/40,'D':Fr(3,8)-(1-Fr(j,m))/40}
        rows.append(q)
    res=[]
    for i in range(m):
        t=40*m*i
        no=[10*q['A']+20*m*m*q['B']+t*q['D'] for q in rows]
        yes=[Fr(29,8)+20*m*m*q['B']+t*q['D'] for q in rows]
        # claimed common-cost formula
        for j,q in enumerate(rows):
            assert 20*m*m*q['B']+t*q['D']==Fr(15,2)*m*m+14*m*i+Fr(i*i,2)-Fr((i-j)**2,2)
        gap=max(no)-max(yes)
        res.append(gap)
    return all((g>=Fr(1,8)) if d else (g<=-Fr(1,8)) for g,d in zip(res,decisions))
ok=True
for m in range(1,8):
    for dec in itertools.product([True,False],repeat=m):
        ok &= panel_check(m,dec)
print("panel realizes every decision list strictly (margin >= 1/8), m=1..7:", ok)
