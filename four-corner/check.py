"""Four-corner projections E_a = C4 + a C4, C4 = {sum_{j>=0} x_j 4^-j : x_j in {0,1}}, a = p/q reduced, q > 0.
q E_a is the self-similar set with base 4 and digits D = {0, q, p, p+q}.
 (1) For every reduced p/q with 1 <= q <= 60, 0 < |p| <= 60: exact decision of whether some level has a digit collision
     (sum_j (d_j - d'_j) 4^j = 0 with distinct digit strings), via the finite carry graph (|carry| <= max|D-D|/3).
     Compare with the predicted rule: collision <=> v2(p) - v2(q) even.
 (2) For the both-odd case (to which every even-gap case reduces), print/verify explicit certificates:
     smallest t > 0 with q t and p t both in T = {sum a_j 4^j : a_j in {-1,0,1}} (then q(pt) - p(qt) = 0 is a collision).
 (3) Odd gap: D is a complete residue system mod 4 after the 4^r reduction (checked), giving measure >= 4/q (p even case)."""
from math import gcd
from collections import deque
def v2(n):
    n=abs(n); k=0
    while n%2==0: n//=2; k+=1
    return k
def collision(D,b=4):
    if len(set(D))<len(D): return True
    diffs={x-y for x in D for y in D}; M=max(diffs); bound=M//(b-1)+1
    start={e//b for e in diffs if e!=0 and e%b==0}
    if 0 in start: return True
    seen=set(start); dq=deque(start)
    while dq:
        s=dq.popleft()
        for e in diffs:
            t=s+e
            if t%b==0:
                u=t//b
                if u==0: return True
                if abs(u)<=bound and u not in seen: seen.add(u); dq.append(u)
    return False
def inT(N):
    while N:
        r=N%4
        if r==2: return False
        a=r if r<2 else r-4
        N=(N-a)//4
    return True
tot=bad=0
for q in range(1,61):
    for p in range(-60,61):
        if p==0 or gcd(abs(p),q)!=1: continue
        tot+=1
        if collision([0,q,p,p+q]) != ((v2(p)-v2(q))%2==0): bad+=1; print("mismatch",p,q)
print(f"(1) {tot} reduced slopes p/q (q<=60, |p|<=60): collision exists iff v2(p)-v2(q) even; mismatches {bad}")
mx=0; n=0
for q in range(1,121,2):
    for p in range(-119,121,2):
        if gcd(abs(p),q)!=1: continue
        t=next(t for t in range(1,10**7) if inT(q*t) and inT(p*t)); mx=max(mx,t); n+=1
print(f"(2) both-odd certificates found for all {n} reduced odd p/q with q<=119, |p|<=119; max t = {mx}")
ok=all(sorted(x%4 for x in (0,q,p,p+q))==[0,1,2,3] for q in range(1,61,2) for p in range(-118,120,4) if gcd(abs(p),q)==1)
print("(3) p = 2 (mod 4), q odd: {0,q,p,p+q} complete residue system mod 4:",ok)
