"""For every polyomino with at most N cells whose boundary is a Jordan curve, look for
four LATTICE points on the boundary forming a nondegenerate square (any orientation).
This is a stronger grid variant of the record's assertion; the record's own (real-point)
form follows from the square-peg theorem for polygons."""
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 10
def redelmeier(N):
    # enumerate fixed polyominoes by Redelmeier's method (cells (x,y) with y>0 or y==0,x>=0)
    out=[]
    def ok(c): return c[1]>0 or (c[1]==0 and c[0]>=0)
    def rec(poly,untried,seen):
        while untried:
            c=untried.pop()
            p2=poly|{c}; out.append(frozenset(p2))
            if len(p2)<N:
                new=[]; s2=set(seen)
                for d in ((1,0),(-1,0),(0,1),(0,-1)):
                    n=(c[0]+d[0],c[1]+d[1])
                    if ok(n) and n not in s2: new.append(n); s2.add(n)
                rec(p2,list(untried)+new,s2)
    rec(frozenset(),[(0,0)],{(0,0)})
    return out
def normal(P):
    mx=min(x for x,y in P); my=min(y for x,y in P); return frozenset((x-mx,y-my) for x,y in P)
def syms(P):
    out=[]; Q=list(P)
    for f in range(8):
        R=[]
        for x,y in Q:
            a,b=(x,y)
            if f&1: a,b=b,a
            if f&2: a=-a
            if f&4: b=-b
            R.append((a,b))
        out.append(normal(R))
    return out
def jordan(P):
    xs=[x for x,y in P]; ys=[y for x,y in P]
    # holes: flood fill the complement inside bounding box +1
    X0,X1,Y0,Y1=min(xs)-1,max(xs)+1,min(ys)-1,max(ys)+1
    st=[(X0,Y0)]; seen={(X0,Y0)}
    while st:
        x,y=st.pop()
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+dx,y+dy)
            if X0<=n[0]<=X1 and Y0<=n[1]<=Y1 and n not in P and n not in seen: seen.add(n); st.append(n)
    if len(seen)+len(P)!=(X1-X0+1)*(Y1-Y0+1): return False
    # pinch vertices: vertex (i,j) with cells (i-1,j-1),(i,j) in and (i-1,j),(i,j-1) out, or mirror
    for x,y in P:
        for dx,dy in ((1,1),(1,-1)):
            if (x+dx,y+dy) in P and (x+dx,y) not in P and (x,y+dy) not in P: return False
    return True
def boundary_points(P):
    B=set()
    for x,y in P:
        for d,(a,b),(c,e) in (((0,-1),(x,y),(x+1,y)),((0,1),(x,y+1),(x+1,y+1)),((-1,0),(x,y),(x,y+1)),((1,0),(x+1,y),(x+1,y+1))):
            if (x+d[0],y+d[1]) not in P: B.add((a,b)); B.add((c,e))
    return B
def has_square(B):
    L=sorted(B)
    for i,p in enumerate(L):
        for q in L[i+1:]:
            ux,uy=q[0]-p[0],q[1]-p[1]
            r=(q[0]-uy,q[1]+ux); s=(p[0]-uy,p[1]+ux)
            if r in B and s in B: return True
    return False
fixed=redelmeier(N)
free={}
for P in fixed:
    k=min(syms(P),key=lambda S:sorted(S))
    free[k]=1
cnt={}; bad=[]
for P in free:
    n=len(P)
    if not jordan(P): continue
    c=cnt.setdefault(n,[0,0]); c[0]+=1
    if not has_square(boundary_points(P)): c[1]+=1; bad.append(sorted(P))
for n in sorted(cnt): print(f"n={n}: free polyominoes with Jordan boundary {cnt[n][0]}, without a lattice-vertex inscribed square {cnt[n][1]}")
for b in bad[:10]: print("no lattice square:",b)
