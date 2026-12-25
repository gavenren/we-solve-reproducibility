import sympy as sp
from sympy import binomial, Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from collections import Counter
def carlitz(a,b,c): return Matrix(b,b,lambda i,j: binomial(a+c, a+i-j))
def invariants_direct(a,b,c):
    S=smith_normal_form(carlitz(a,b,c),domain=ZZ)
    d=[abs(S[i,i]) for i in range(b)]
    return sorted(x for x in d if x!=1)
def phi1(m):
    f=sp.factorint(m)
    return list(f)[0] if len(f)==1 else 1
def invariants_pred(a,b,c):
    # multiplicity of cyclotomic Phi_m in MacMahon's product: exponent of (1-q^n) is e(n); Phi_m mult = sum_{m|n} e(n)
    e=Counter()
    for i in range(1,a+1):
        for j in range(1,b+1):
            for k in range(1,c+1):
                e[i+j+k-1]+=1; e[i+j+k-2]-=1
    mult={}
    for m in range(2,a+b+c):
        r=sum(v for n,v in e.items() if n%m==0)
        if r: mult[m]=r
    assert all(r>0 for r in mult.values())
    R=max(mult.values(),default=0)
    d=[]
    for t in range(1,R+1):
        x=1
        for m,r in mult.items():
            if r>=t: x*=phi1(m)
        d.append(x)
    return sorted(x for x in d if x!=1)
if __name__=='__main__':
    print('a=b=c=2:',invariants_direct(2,2,2),invariants_pred(2,2,2))
    import sys; N=int(sys.argv[1]); bad=0; tot=0
    for a in range(1,N+1):
        for b in range(1,N+1):
            for c in range(1,N+1):
                tot+=1; x,y=invariants_direct(a,b,c),invariants_pred(a,b,c)
                if x!=y: bad+=1; print('MISMATCH',a,b,c,x,y)
    print('checked',tot,'mismatches',bad)
