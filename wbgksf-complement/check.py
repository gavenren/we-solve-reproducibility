# Independent check of the reported counterexample H = complement of the WBGKSF (Trotignon, arXiv:1301.5149, Fig. "The WBGKSF").
# W is read off the figure: 18 drawn vertices (colour sets in comments) + 3 vertices R,B,G forming a triangle; R (B, G) is
# adjacent to every drawn vertex whose disc contains red (blue, green).
import itertools, sys
names=['v%d'%i for i in range(1,19)]+['R','B','G']
col={1:'g',2:'rgb',3:'rgb',4:'b',5:'r',6:'g',7:'g',8:'rgb',9:'rgb',10:'rgb',11:'r',12:'b',13:'rgb',14:'r',15:'b',16:'br',17:'gr',18:'gb'}
E0=[(1,2),(1,3),(2,3),(1,4),(4,6),(6,8),(2,5),(5,7),(7,11),(3,16),(16,17),(16,18),(17,18),(17,9),(18,10),
    (8,9),(8,12),(9,12),(10,11),(10,13),(11,13),(12,14),(14,15),(15,13)]
n=21; idx={nm:i for i,nm in enumerate(names)}
adj=[0]*n
def ae(a,b): adj[a]|=1<<b; adj[b]|=1<<a
for a,b in E0: ae(a-1,b-1)
for v,cs in col.items():
    for ch,X in (('r','R'),('b','B'),('g','G')):
        if ch in cs: ae(v-1,idx[X])
ae(idx['R'],idx['B']); ae(idx['B'],idx['G']); ae(idx['R'],idx['G'])
FULL=(1<<n)-1
def comp(adj): return [(FULL^adj[v])&~(1<<v) for v in range(n)]
def bits(m): return [i for i in range(n) if m>>i&1]
def connected(mask,adj):
    if mask==0: return True
    s=mask&-mask; seen=s; fr=s
    while fr:
        v=(fr&-fr).bit_length()-1; fr&=fr-1; nb=adj[v]&mask&~seen; seen|=nb; fr|=nb
    return seen==mask
def has_odd_hole(adj):
    # induced cycles of odd length >= 5: DFS over induced paths starting at their smallest vertex
    for s in range(n):
        def ext(path,pm):
            last=path[-1]
            for w in bits(adj[last]&~pm):
                if w<s: continue
                inner=pm&~(1<<s)&~(1<<last)   # vertices other than ends
                if adj[w]&inner: continue      # chord to interior
                if len(path)>=2 and adj[w]>>s&1:   # closes a cycle s..w
                    if len(path)>=4 and (len(path)+1)%2==1 and path[1]<w: return path+[w]
                    continue
                r=ext(path+[w],pm|1<<w)
                if r: return r
            return None
        r=ext([s],1<<s)
        if r: return r
    return None
H=comp(adj)
print('W: n=%d m=%d   H: m=%d'%(n,sum(bin(a).count('1') for a in adj)//2,sum(bin(a).count('1') for a in H)//2))
print('W odd hole:',has_odd_hole(adj),' W odd antihole (odd hole in H):',has_odd_hole(H))
# every edge of W is the middle edge of an induced P4
bad=[]
for x in range(n):
    for y in bits(adj[x]):
        if y<x: continue
        ok=any(not(adj[b]>>a&1) and a!=b for a in bits(adj[x]&~adj[y]&~(1<<y)) for b in bits(adj[y]&~adj[x]&~(1<<x)))
        if not ok: bad.append((names[x],names[y]))
print('edges of W not middle of an induced P4:',bad)
# even pairs: brute force over induced paths
def even_pairs(adj):
    res=[]
    for x in range(n):
        for y in range(x+1,n):
            if adj[x]>>y&1: continue
            par=set()
            def ext(path,pm):
                last=path[-1]
                for w in bits(adj[last]&~pm):
                    if adj[w]&(pm&~(1<<last)): continue
                    if w==y: par.add(len(path)%2); continue
                    if adj[w]>>y&1 and w!=y:
                        par.add((len(path)+1)%2)  # path ... w y has len(path)+1 edges
                        continue
                    ext(path+[w],pm|1<<w)
            ext([x],1<<x)
            if par=={0}: res.append((names[x],names[y]))
    return res
print('even pairs of H:',even_pairs(H)); print('number of even pairs of W:',len(even_pairs(adj)))
# cliques and clique cutsets of H
cl=[]
def bk(R,P,X,g):
    cl.append(R)
    while P:
        v=(P&-P).bit_length()-1; P&=P-1
        bk(R|1<<v,P&g[v],X&g[v],g)
cl=[]; bk(0,FULL,0,H); cl=[c for c in cl if c]
print('nonempty cliques of H:',len(cl))
cut=[c for c in cl if not connected(FULL&~c,H)]
print('clique cutsets of H (any size):',[[names[i] for i in bits(c)] for c in cut])
print('H connected:',connected(FULL,H))
# basic classes
def bipartite(adj):
    colr={}
    for s in range(n):
        if s in colr: continue
        colr[s]=0; st=[s]
        while st:
            v=st.pop()
            for w in bits(adj[v]):
                if w not in colr: colr[w]=1-colr[v]; st.append(w)
                elif colr[w]==colr[v]: return False
    return True
def has_claw_or_diamond(adj):
    for v in range(n):
        N=bits(adj[v])
        for a,b,c in itertools.combinations(N,3):
            if not(adj[a]>>b&1) and not(adj[a]>>c&1) and not(adj[b]>>c&1): return 'claw'
    for a,b in itertools.combinations(range(n),2):
        if adj[a]>>b&1 and bin(adj[a]&adj[b]).count('1')>=2:
            cn=bits(adj[a]&adj[b])
            for c,d in itertools.combinations(cn,2):
                if not adj[c]>>d&1: return 'diamond'
    return None
print('bipartite W/H:',bipartite(adj),bipartite(H))
print('line graph of bipartite? (Berge + claw/diamond test) W:',has_claw_or_diamond(adj),' H:',has_claw_or_diamond(H))
print('double split impossible: n=21 is odd')
# 2-joins (nondegenerate, |X_i|>=3, not a 3-vertex path side) in W and in H
def two_joins(adj,limit=5):
    found=[]
    for m in range(1,1<<(n-1)):          # X1 = m (vertex n-1 always in X2)
        X1=m; X2=FULL&~m
        c1=bin(X1).count('1')
        if c1<3 or n-c1<3: continue
        # cross neighbourhoods
        A2=B2=None; A1=0; B1=0; ok=True
        for v in bits(X1):
            nb=adj[v]&X2
            if nb==0: continue
            if A2 is None or nb==A2: A2=nb; A1|=1<<v
            elif B2 is None or nb==B2: B2=nb; B1|=1<<v
            else: ok=False; break
        if not ok or A2 is None or B2 is None or (A2&B2): continue
        # vertices of X2 must see exactly A1 (if in A2), B1 (if in B2), nothing otherwise
        good=True
        for v in bits(X2):
            nb=adj[v]&X1
            want=(A1 if A2>>v&1 else 0)|(B1 if B2>>v&1 else 0)
            if nb!=want: good=False; break
        if not good: continue
        def path3(X,A,B):   # side is an induced P3 with one end in A, other in B, middle in neither
            if bin(X).count('1')!=3: return False
            vs=bits(X); 
            for mid in vs:
                ends=[u for u in vs if u!=mid]
                if adj[mid]>>ends[0]&1 and adj[mid]>>ends[1]&1 and not adj[ends[0]]>>ends[1]&1 and not ((A|B)>>mid&1):
                    if ((A>>ends[0]&1 and B>>ends[1]&1) or (A>>ends[1]&1 and B>>ends[0]&1)) and bin(A).count('1')==1 and bin(B).count('1')==1: return True
            return False
        if path3(X1,A1,B1) or path3(X2,A2,B2): continue
        found.append(([names[i] for i in bits(X1)],[names[i] for i in bits(A1)],[names[i] for i in bits(B1)]))
        if len(found)>=limit: break
    return found
print('2-joins of W:',two_joins(adj)); print('2-joins of H (= complement 2-joins of W):',two_joins(H))
