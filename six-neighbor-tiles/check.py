"""Pegden/LSS hexagonal tilings record (prb_9f217c6f): lattice tilings by one quarter-turn-symmetric disk polyomino of area < 8.
(1) enumerate all polyominoes (fixed, connected by edges, simply connected = disk) of area <= 7 invariant under a quarter turn;
(2) for each, enumerate all lattices L of index |S| (Hermite normal form) for which S is a transversal of Z^2/L;
(3) count neighbours of the tile in the tiling: edge-sharing translates, and translates meeting the closed footprint."""
import itertools
def polys(n):
    cur={frozenset([(0,0)])}
    for _ in range(n-1):
        nxt=set()
        for P in cur:
            for (x,y) in P:
                for d in ((1,0),(-1,0),(0,1),(0,-1)):
                    c=(x+d[0],y+d[1])
                    if c not in P:
                        Q=P|{c}; mx=min(a for a,b in Q); my=min(b for a,b in Q)
                        nxt.add(frozenset((a-mx,b-my) for a,b in Q))
        cur=nxt
    return cur
def norm(P):
    mx=min(a for a,b in P); my=min(b for a,b in P); return frozenset((a-mx,b-my) for a,b in P)
def quarter_sym(P): return norm({(-b,a) for a,b in P})==P
def simply_connected(P):
    xs=[a for a,b in P]; ys=[b for a,b in P]; X0,X1,Y0,Y1=min(xs)-1,max(xs)+1,min(ys)-1,max(ys)+1
    seen={(X0,Y0)}; st=[(X0,Y0)]
    while st:
        x,y=st.pop()
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            c=(x+d[0],y+d[1])
            if X0<=c[0]<=X1 and Y0<=c[1]<=Y1 and c not in P and c not in seen: seen.add(c); st.append(c)
    return len(seen)+len(P)==(X1-X0+1)*(Y1-Y0+1)
def lattices(n):
    for a in range(1,n+1):
        if n%a: continue
        c=n//a
        for b in range(a): yield ((a,0),(b,c))
def reduce(p,L):  # canonical rep of p mod lattice with basis (a,0),(b,c)
    (a,_),(b,c)=L; x,y=p; k=y//c; x-=k*b; y-=k*c; return (x%a,y)
for n in range(1,8):
    for P in sorted(polys(n),key=sorted):
        if not (quarter_sym(P) and simply_connected(P)): continue
        for L in lattices(n):
            if len({reduce(p,L) for p in P})!=n: continue
            (a,_),(b,c)=L
            vecs=[(i*a+j*b,j*c) for i in range(-6,7) for j in range(-6,7) if (i,j)!=(0,0)]
            edge=0; foot=0
            for v in vecs:
                Q={(x+v[0],y+v[1]) for x,y in P}
                if any((x+dx,y+dy) in Q for x,y in P for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))): edge+=1
                if any((x+dx,y+dy) in Q for x,y in P for dx in (-1,0,1) for dy in (-1,0,1)): foot+=1
            print(f"area {n}: tile {sorted(P)}  lattice basis {L}: edge-neighbours {edge}, footprint-neighbours {foot}")
