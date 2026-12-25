"""Independent check of Theorem 1 (partition formula for S_k(A_1+...+A_N)) in
We-Solve contribution con_a1958f6f... (rev_923ecf84...). Written from the statement only,
not from the authors' verifier. Exact integer / F_p arithmetic, standard library only."""
import random, itertools
from collections import defaultdict
def det(M,p=None):
    # Bareiss fraction-free determinant over Z (or Gaussian elimination mod p)
    n=len(M)
    if n==0: return 1
    A=[r[:] for r in M]
    if p:
        A=[[x%p for x in r] for r in A]; d=1
        for c in range(n):
            q=next((r for r in range(c,n) if A[r][c]),None)
            if q is None: return 0
            if q!=c: A[c],A[q]=A[q],A[c]; d=-d
            d=d*A[c][c]%p; iv=pow(A[c][c],p-2,p)
            for r in range(c+1,n):
                f=A[r][c]*iv%p; A[r]=[(x-f*y)%p for x,y in zip(A[r],A[c])]
        return d%p
    sign=1; prev=1
    for c in range(n-1):
        if A[c][c]==0:
            q=next((r for r in range(c+1,n) if A[r][c]),None)
            if q is None: return 0
            A[c],A[q]=A[q],A[c]; sign=-sign
        for r in range(c+1,n):
            for j in range(c+1,n):
                A[r][j]=(A[r][j]*A[c][c]-A[r][c]*A[c][j])//prev
        prev=A[c][c]
    return sign*A[n-1][n-1]
def S(A,j,p=None):
    n=len(A)
    if j>n: return 0
    s=0
    for I in itertools.combinations(range(n),j):
        s+=det([[A[a][b] for b in I] for a in I],p)
    return s%p if p else s
def mul(X,Y,p=None):
    n=len(X); Z=[[sum(X[i][k]*Y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    return [[z%p for z in r] for r in Z] if p else Z
def add(X,Y): return [[a+b for a,b in zip(r,s)] for r,s in zip(X,Y)]
def lyndon(N,k):
    # Duval: all Lyndon words over {0..N-1} of length <= k = least reps of primitive cyclic classes
    if N==0: return []
    out=[]; w=[-1]
    while w:
        w[-1]+=1; out.append(tuple(w)); m=len(w)
        while len(w)<k: w.append(w[len(w)-m])
        while w and w[-1]==N-1: w.pop()
    return out
def rhs(As,k,n,p=None):
    N=len(As); words=lyndon(N,k)
    val={}
    for w in words:
        M=As[w[0]]
        for i in w[1:]: M=mul(M,As[i],p)
        for r in range(1,n+1):
            if r*len(w)<=k: val[(w,r)]=S(M,r,p)
    # sum over sets of distinct words each with an r, total degree k (product expansion)
    items=sorted(val)
    tot=0
    def rec(i,deg,used,coef,rs):
        nonlocal tot
        if deg==k: tot+=(-1)**(k+rs)*coef; return
        for j in range(i,len(items)):
            (w,r)=items[j]
            if w in used or deg+r*len(w)>k: continue
            rec(j+1,deg+r*len(w),used|{w},coef*val[(w,r)],rs+r)
    rec(0,0,frozenset(),1,0)
    return tot%p if p else tot
random.seed(2026); cases=0
# primitive-word counts vs necklace formula
from math import gcd
def mobius(n):
    r=1;m=n;d=2
    while d*d<=m:
        if m%d==0:
            m//=d
            if m%d==0: return 0
            r=-r
        d+=1
    return -r if m>1 else r
for N in range(1,4):
    for L in range(1,7):
        cnt=sum(1 for w in lyndon(N,L) if len(w)==L)
        assert cnt==sum(mobius(L//d)*N**d for d in range(1,L+1) if L%d==0)//L
for p in (None,2,3,5):
    for n in range(1,6 if p is None else 5):
        for N in range(0,n+1):
            for k in range(N,n+1):
                for _ in range(3 if n<5 else 1):
                    As=[[[random.randint(-3,3) for _ in range(n)] for _ in range(n)] for _ in range(N)]
                    if p: As=[[[x%p for x in r] for r in A] for A in As]
                    tot=[[0]*n for _ in range(n)]
                    for A in As: tot=add(tot,A)
                    assert S(tot,k,p)==rhs(As,k,n,p),(p,n,N,k)
                    cases+=1
# worked examples from the manuscript
E12=[[0,1],[0,0]];E21=[[0,0],[1,0]]
assert S(add(E12,E21),2)==-1==rhs([E12,E21],2,2)
e=lambda i,j:[[1 if (a,b)==(i,j) else 0 for b in range(3)] for a in range(3)]
A3=[e(0,1),e(1,2),e(2,0)]
assert S(add(add(A3[0],A3[1]),A3[2]),3)==1==rhs(A3,3,3)
# displayed degree-four formula (eq. degree-four), n=4 and 5, random integer pairs
for n in (4,5):
    for _ in range(5):
        A=[[random.randint(-3,3) for _ in range(n)] for _ in range(n)];B=[[random.randint(-3,3) for _ in range(n)] for _ in range(n)]
        AB=mul(A,B);A2=mul(A,A);B2=mul(B,B)
        f=sum(S(A,a)*S(B,4-a) for a in range(5))-S(AB,1)*sum(S(A,a)*S(B,2-a) for a in range(3))\
          +(S(mul(A2,B),1)+S(mul(A,B2),1))*(S(A,1)+S(B,1))\
          -S(mul(mul(A2,A),B),1)-S(mul(A2,B2),1)-S(mul(A,mul(B2,B)),1)+S(AB,2)
        assert f==S(add(A,B),4)
print('primitive-word counts match the necklace formula for N<=3, length<=6')
print('random coefficient cases checked (Z and F_2,F_3,F_5):',cases)
print('manuscript examples (E12+E21, three-cycle) and the displayed degree-four formula: OK')
