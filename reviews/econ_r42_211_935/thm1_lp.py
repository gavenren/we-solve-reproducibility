"""Independent LP check of Theorem 1 in We-Solve issue #935 (ECON-R42-211).
For random parameters, compute the worst-case (minimum over admissible storm laws)
expected receipts with and without the link by linear programming over the 16 storm
states, with per-state optimal dispatch solved exactly, and compare with
  without link: u(2+y),   with link and reserve l: u(2+y) + e*min(c/2, c*l, y).
Also checks the paper's three sharpness laws exactly (fractions)."""
import itertools, random
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as Fr

STATES = list(itertools.product([0,1], repeat=4))  # (a,p,q,z) open indicators

def receipts_link(s, c, y, l):
    a,p,q,z = s
    # vars x1 (A->B direct), x2 (D->C direct), x3 (A goods via AD, D spoke -> B), x4 (D goods via AD, A spoke -> C)
    cobj = -np.array([1,1,c,c])
    A = [[1,0,1,0],[0,1,0,1],[0,0,1,1],[1,0,0,1],[0,1,1,0]]
    b = [1,1,1,(1+l)*a,(1+l)*z]
    bounds = [(0,a*p),(0,z*q),(0,z*p),(0,a*q)]
    r = linprog(cobj, A_ub=A, b_ub=b, bounds=bounds, method='highs')
    return -r.fun + y*p*q

def receipts_nolink(s, y):
    a,p,q,z = s
    return a*p + z*q + y*p*q

def worst(vals, f, k, d):
    # minimize sum pi_s vals_s subject to constraints
    A_eq=[[1]*16]; b_eq=[1]
    for i in range(4):
        A_eq.append([1-s[i] for s in STATES]); b_eq.append(f)
    A_ub=[]; b_ub=[]
    for i,j in itertools.combinations(range(4),2):
        A_ub.append([-(1-s[i])*(1-s[j]) for s in STATES]); b_ub.append(-k)
    A_ub.append([-(1 if s[0]!=s[3] else 0) for s in STATES]); b_ub.append(-d)
    r = linprog(vals, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(0,1)]*16, method='highs')
    assert r.status==0, r.message
    return r.fun

random.seed(1)
maxerr=0
for trial in range(400):
    f = random.uniform(0,0.5)
    k = random.uniform(f*f, f/2)
    d = random.uniform(0, 2*k)
    c = random.uniform(0,1); y = random.uniform(0,2); l = random.uniform(0,1)
    if trial%4==0: d = 2*k
    u = 1-2*f+k; e = max(0,d-k)
    w0 = worst([receipts_nolink(s,y) for s in STATES], f,k,d)
    w1 = worst([receipts_link(s,c,y,l) for s in STATES], f,k,d)
    maxerr = max(maxerr, abs(w0-u*(2+y)), abs(w1-(u*(2+y)+e*min(c/2,c*l,y))))
print("Thm 1 worst-case receipts, 400 random parameter sets: max |LP - formula| =", maxerr)

# exact sharpness table
def table(f,k,d):
    e=max(Fr(0),d-k); r=e/2; h=f-Fr(3,2)*k; g=1-3*f+Fr(5,2)*k
    rows = {('0001','1000'):(k/2+r,k/2,k/2), ('0010',):(k/2-r,k/2,k/2), ('0100',):(k/2-r,k/2,k/2-r),
            ('0101','1100'):(0,0,r), ('0110',):(h+r,h-r,h), ('0111','1110'):(0,r,0),
            ('1011',):(h-r,h,h), ('1101',):(h-r,h,h-r), ('1111',):(g+r,g-r,g)}
    laws=[]
    for col in range(3):
        L={}
        for pats,vals in rows.items():
            for pt in pats: L[tuple(int(ch) for ch in pt)]=Fr(vals[col])
        laws.append(L)
    return laws,e
ok=True
for (f,k,d) in [(Fr(1,5),Fr(3,50),Fr(1,10)),(Fr(1,2),Fr(1,4),Fr(1,2)),(Fr(1,10),Fr(1,50),Fr(3,100)),(Fr(3,10),Fr(9,100),Fr(1,10))]:
    laws,e = table(f,k,d)
    for L in laws:
        P=lambda ev: sum(v for s,v in L.items() if ev(s))
        ok &= all(v>=0 for v in L.values()) and sum(L.values())==1
        ok &= all(P(lambda s,i=i: s[i]==0)==f for i in range(4))
        ok &= all(P(lambda s,i=i,j=j: s[i]==0 and s[j]==0)>=k for i,j in itertools.combinations(range(4),2))
        ok &= P(lambda s: s[0]!=s[3])>=d
print("Sharpness laws I-III admissible (exact, 4 parameter sets):", ok)
# Section-2 numerical example
def best_net(f,k,d,rho,c,K,b,L,y):
    u=1-2*f+k;e=max(0,d-k); ls=min(L,0.5,y/c)
    return max(0,(rho*e*c-b)*ls-K), ls, rho*e*min(c/2,c*ls,y)-b*ls-K
print("example y=0.15:", best_net(.2,.06,.1,.2,.8,.001,.002,1,.15))
print("example y=1   :", best_net(.2,.06,.1,.2,.8,.001,.002,1,1))
