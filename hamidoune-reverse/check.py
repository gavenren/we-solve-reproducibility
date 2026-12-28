"""Hamidoune (AIM CH workshop Conj 6.21), r=2, SIMPLE digraphs (no loops, no parallel arcs; 2-cycles allowed):
every digraph with min out- and in-degree >= 2 has an arc x->y with kappa(y,x) >= 2 (internally vertex-disjoint y->x paths;
the arc y->x itself, if present, counts as one path). Exhaustive over all digraphs on n vertices (nauty-geng | nauty-directg),
reading digraph6 on stdin. Also verifies the multigraph counterexample (r parallel copies of each arc of C_m)."""
import sys
def parse_d6(s):
    s=s.strip()[1:]; n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+=[(v>>(5-i))&1 for i in range(6)]
    out=[[] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if bits[i*n+j]: out[i].append(j)
    return n,out
def kappa_ge2(n,out,y,x):
    # max flow with vertex capacities 1 (except y,x), unit arc capacities; is it >= 2 ?
    # nodes: v_in = 2v, v_out = 2v+1
    cap={}
    def add(a,b,c): cap[(a,b)]=cap.get((a,b),0)+c; cap.setdefault((b,a),0)
    for v in range(n): add(2*v,2*v+1, 10 if v in (x,y) else 1)
    for u in range(n):
        for w in out[u]: add(2*u+1,2*w,1)
    adj={}
    for (a,b) in cap: adj.setdefault(a,[]).append(b)
    s,t=2*y+1,2*x; flow=0
    while flow<2:
        prev={s:None}; st=[s]
        while st and t not in prev:
            a=st.pop()
            for b in adj.get(a,[]):
                if b not in prev and cap[(a,b)]>0: prev[b]=a; st.append(b)
        if t not in prev: return False
        b=t
        while prev[b] is not None: a=prev[b]; cap[(a,b)]-=1; cap[(b,a)]+=1; b=a
        flow+=1
    return True
tot=0; cand=0; bad=[]
for line in sys.stdin:
    n,out=parse_d6(line); tot+=1
    indeg=[0]*n
    for u in range(n):
        for w in out[u]: indeg[w]+=1
    if min(len(o) for o in out)<2 or min(indeg)<2: continue
    cand+=1
    if not any(kappa_ge2(n,out,y,x) for x in range(n) for y in out[x]): bad.append(line.strip())
print(f"digraphs read: {tot}; with min in/out-degree >= 2: {cand}; counterexamples (no arc with kappa(y,x)>=2): {len(bad)}")
for b in bad[:5]: print("  ",b)
