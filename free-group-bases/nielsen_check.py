"""Sanity check of Nielsen's rank-2 criterion used for parameter-definability of B_2:
(x,y) is a basis of F(a,b)  <=>  [x,y] is conjugate to [a,b] or [a,b]^{-1}.
Basis status is decided independently by Stallings folding (<x,y> = F2 iff the folded
graph is the rose with one a-loop and one b-loop; a generating pair of F2 is a basis by Hopficity).
Letters: 1=a, -1=a^-1, 2=b, -2=b^-1."""
import random
def red(w):
    out=[]
    for c in w:
        if out and out[-1]==-c: out.pop()
        else: out.append(c)
    return out
def inv(w): return [-c for c in reversed(w)]
def comm(x,y): return red(inv(x)+inv(y)+x+y)
def cyc(w):
    w=red(w)
    while len(w)>1 and w[0]==-w[-1]: w=w[1:-1]
    return w
def conj(u,v):
    u,v=cyc(u),cyc(v)
    if len(u)!=len(v): return False
    if not u: return True
    s=u+u
    return any(s[i:i+len(v)]==v for i in range(len(u)))
A,B=[1],[2]; C=comm(A,B)
def nielsen(x,y): z=comm(x,y); return conj(z,C) or conj(z,inv(C))
def generates_F2(gens):
    # Stallings folding
    edges=set(); nv=[1]
    def new(): nv[0]+=1; return nv[0]-1
    for g in gens:
        cur=0
        for i,c in enumerate(g):
            nxt=0 if i==len(g)-1 else new()
            if c>0: edges.add((cur,c,nxt))
            else: edges.add((nxt,-c,cur))
            cur=nxt
    parent={}
    def f(v):
        while parent.get(v,v)!=v: v=parent[v]
        return v
    changed=True
    while changed:
        changed=False
        E={(f(s),l,f(t)) for s,l,t in edges}; edges=E
        out={}; inn={}
        for s,l,t in E:
            if (s,l) in out and f(out[(s,l)])!=f(t): parent[f(t)]=f(out[(s,l)]); changed=True; break
            out[(s,l)]=t
            if (t,l) in inn and f(inn[(t,l)])!=f(s): parent[f(s)]=f(inn[(t,l)]); changed=True; break
            inn[(t,l)]=s
    E={(f(s),l,f(t)) for s,l,t in edges}
    # prune hanging trees not containing base 0
    while True:
        deg={}
        for s,l,t in E:
            deg[s]=deg.get(s,0)+1; deg[t]=deg.get(t,0)+1
        leaves=[v for v,d in deg.items() if d==1 and v!=f(0)]
        if not leaves: break
        E={e for e in E if e[0] not in leaves and e[2] not in leaves}
    return E=={(f(0),1,f(0)),(f(0),2,f(0))}
def rw(n): 
    w=[]
    while len(w)<n: w=red(w+[random.choice([1,-1,2,-2])])
    return w
random.seed(1)
stats={'basis_ok':0,'nonbasis_ok':0,'fail':0}
# bases from random Nielsen moves
for _ in range(3000):
    x,y=A[:],B[:]
    for _ in range(random.randint(1,12)):
        m=random.randrange(5)
        if m==0: x=red(x+y)
        elif m==1: x=red(x+inv(y))
        elif m==2: x=red(y+x)
        elif m==3: x,y=y,x
        else: x=inv(x)
    if x and y and len(x)+len(y)<200:
        g=generates_F2([x,y]); n=nielsen(x,y)
        if g and n: stats['basis_ok']+=1
        else: stats['fail']+=1; print('FAIL basis',x,y,g,n)
print('after Nielsen-move phase:',dict(stats))
# random pairs (mostly non-bases)
for _ in range(20000):
    x,y=rw(random.randint(1,8)),rw(random.randint(1,8))
    g=generates_F2([x,y]); n=nielsen(x,y)
    if g!=n: stats['fail']+=1; print('MISMATCH',x,y,g,n)
    elif not g: stats['nonbasis_ok']+=1
    else: stats['basis_ok']+=1
print('after random-pair phase:',dict(stats))
# exhaustive: all pairs of reduced words of length <=4
words=[[]]
allw=[]
for L in range(1,5):
    words=[red(w+[c]) for w in words for c in (1,-1,2,-2) if len(red(w+[c]))==L]
    allw+=words
ex=0; exb=0
for x in allw:
    for y in allw:
        g=generates_F2([x,y]); n=nielsen(x,y); ex+=1; exb+=g
        if g!=n: stats['fail']+=1; print('MISMATCH',x,y,g,n)
print(stats,'exhaustive pairs (length<=4):',ex,'of which bases:',exb)
