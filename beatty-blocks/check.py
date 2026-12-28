"""Finite floor blocks {floor(i*alpha+beta): 1<=i<=k} (alpha>=1) vs balanced gap words.
Exact rational arithmetic. For each binary word w (gaps q+w_i), test
 (I) strict-interval criterion: intersection of ((a_j-a_i-1)/(j-i), (a_j-a_i+1)/(j-i)) nonempty,
     and, when nonempty, construct alpha, beta and verify floor(i alpha+beta)=a_i exactly;
 (B) balance.
Claims checked: (I) <=> (B) for every word of length <= L_ALL (all words) and
every balanced word up to length L_BAL (balanced words, enumerated by DFS since
balance is factor-closed), the count of balanced words equals Mignosi's formula
1+sum_{i=1}^n (n-i+1) phi(i), and the smallest failure of gap-only criterion is k=5."""
from fractions import Fraction as F
from math import floor, gcd
import itertools, sys

def balanced(w):
    n=len(w); P=[0]
    for x in w: P.append(P[-1]+x)
    for m in range(1,n+1):
        s=[P[i+m]-P[i] for i in range(n-m+1)]
        if max(s)-min(s)>1: return False
    return True

def interval(a):
    k=len(a); lo=F(1); lo_strict=False; hi=None
    L=None; U=None
    for i in range(k):
        for j in range(i+1,k):
            l=F(a[j]-a[i]-1,j-i); u=F(a[j]-a[i]+1,j-i)
            L=l if L is None or l>L else L
            U=u if U is None or u<U else U
    if L is None: return F(1)
    if not L<U: return None
    # pick alpha in (L,U) intersect [1,inf): U>1 always (shown in writeup)
    alpha=(L+U)/2
    if alpha<1: alpha=(max(L,F(1))+U)/2 if max(L,F(1))<U else None
    if alpha is None or alpha<1: return None
    return alpha

def realize(a,alpha):
    k=len(a)
    lo=max(a[i]-(i+1)*alpha for i in range(k)); hi=min(a[i]+1-(i+1)*alpha for i in range(k))
    assert lo<hi
    beta=lo
    return all(floor((i+1)*alpha+beta)==a[i] for i in range(k))

def block(w,q,a0=0):
    a=[a0]
    for x in w: a.append(a[-1]+q+x)
    return a

def phi(n): return sum(1 for i in range(1,n+1) if gcd(i,n)==1)

L_ALL=int(sys.argv[1]) if len(sys.argv)>1 else 14
L_BAL=int(sys.argv[2]) if len(sys.argv)>2 else 30
tot=0
first_fail=None
for n in range(0,L_ALL+1):
    for w in itertools.product((0,1),repeat=n):
        for q in (1,2,3):
            a=block(w,q)
            al=interval(a); b=balanced(w)
            assert (al is not None)==b,(w,q)
            if al is not None: assert realize(a,al)
            tot+=1
        if not balanced(w) and first_fail is None: first_fail=(n+1,w)
print("all words up to length",L_ALL,"x q in {1,2,3}:",tot,"cases, criterion == balance; realisation exact")
print("smallest k with a two-gap-value non-block:",first_fail[0],"word",first_fail[1])
a=[0,1,2,4,6]; print("{0,1,2,4,6} interval:",interval(a))
# balanced-only DFS to L_BAL
cnt={0:1}; stack=[()]
while stack:
    w=stack.pop()
    for x in (0,1):
        v=w+(x,)
        if len(v)>L_BAL or not balanced(v): continue
        cnt[len(v)]=cnt.get(len(v),0)+1
        a=block(v,1); al=interval(a); assert al is not None and realize(a,al)
        stack.append(v)
ok=all(cnt[n]==1+sum((n-i+1)*phi(i) for i in range(1,n+1)) for n in range(1,L_BAL+1))
print("balanced words to length",L_BAL,":",sum(cnt.values()),"all realised; Mignosi count formula matches:",ok)
