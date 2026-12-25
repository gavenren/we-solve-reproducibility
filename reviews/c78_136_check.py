"""Check of ECON-C78-136-A2 (Aziz): NP-hardness of divorce reachability with complete lists.
Builds the Clique reduction exactly as specified (random strict orders inside every block,
respecting the reservoir refinement), then:
 1. enumerates ALL stable matchings (McVitie-Wilson / Gusfield-Irving breakmarriage) and checks
    Lemma 2 (each gadget internal, D_g or C_g) and Lemma 3;
 2. checks soundness exactly: a stable matching with q = T exists iff G has a k-clique;
 3. runs Algorithm 1 for every k-clique, checking every step is a legal divorce (blocking pair),
    the final matching is stable, and the length is <= 6T+2 < 3N;
 4. random divorce walks from mu_0 preserve q (Lemma 1)."""
import itertools, random
from math import comb
def build(n,E,k,rng):
    B=n+1; T=k+B*comb(k,2)
    gad=[('v',v,1) for v in range(n)]+[('e',e,B) for e in E]+[('R',None,T+1)]
    men=[];wom=[]; idx={}
    for gi,(t,lab,s) in enumerate(gad):
        for i in range(2*s):
            idx[(gi,i)]=len(men); men.append((gi,i)); wom.append((gi,i))
    N=len(men); typ=lambda a:a[1]%2
    gR=len(gad)-1
    vg={v:gi for gi,(t,lab,s) in enumerate(gad) if t=='v' for v in [lab]}
    def H(gi,i):
        t,lab,s=gad[gi]
        if t=='e' and i==0: return {idx[(vg[lab[0]],0)],idx[(vg[lab[1]],0)]}
        if t=='R': return {idx[(h,j)] for h in range(len(gad)-1) for j in range(2*gad[h][2]) if j%2==i%2}
        return set()
    mpref=[];wpref=[]
    for m,(gi,i) in enumerate(men):
        s=gad[gi][2]; own=idx[(gi,i)]; succ=idx[(gi,(i+1)%(2*s))]
        b2=[w for w in range(N) if w!=own and typ(wom[w])==i%2]
        rest=[w for w in range(N) if typ(wom[w])!=i%2 and w!=succ]
        rng.shuffle(b2); rng.shuffle(rest)
        if gi==gR:
            rest=[w for w in rest if wom[w][0]==gR]+[w for w in rest if wom[w][0]!=gR]
            r1=[w for w in rest if wom[w][0]==gR]; r2=[w for w in rest if wom[w][0]!=gR]
            rng.shuffle(r1); rng.shuffle(r2); rest=r1+r2
        mpref.append([own]+b2+[succ]+rest)
    for w,(gi,i) in enumerate(wom):
        s=gad[gi][2]; pred=idx[(gi,(i-1)%(2*s))]; own=idx[(gi,i)]; h=H(gi,i)
        b2=[m for m in range(N) if typ(men[m])!=i%2 and m!=pred]
        b3=list(h); b5=[m for m in range(N) if typ(men[m])==i%2 and m!=own and m not in h]
        rng.shuffle(b2); rng.shuffle(b3); rng.shuffle(b5)
        wpref.append([pred]+b2+b3+[own]+b5)
    for L in mpref+wpref: assert sorted(L)==list(range(N))
    mrank=[{w:r for r,w in enumerate(L)} for L in mpref]; wrank=[{m:r for r,m in enumerate(L)} for L in wpref]
    mu0=[None]*N
    for gi,(t,lab,s) in enumerate(gad):
        for i in range(2*s):
            m=idx[(gi,i)]
            if t!='R': mu0[m]=idx[(gi,(i+1)%(2*s))]
            elif i<2*T: mu0[m]=m
    mu0[idx[(gR,2*T)]]=idx[(gR,2*T+1)]; mu0[idx[(gR,2*T+1)]]=idx[(gR,2*T)]
    return dict(N=N,T=T,B=B,gad=gad,men=men,wom=wom,idx=idx,mpref=mpref,wpref=wpref,mrank=mrank,wrank=wrank,mu0=mu0,gR=gR,vg=vg)
def q(I,mu): return sum(1 for m in range(I['N']) if I['men'][m][1]%2==0 and I['wom'][mu[m]][1]%2==0)
def blocking(I,mu):
    N=I['N']; inv=[0]*N
    for m,w in enumerate(mu): inv[w]=m
    out=[]
    for m in range(N):
        rm=I['mrank'][m][mu[m]]
        for w in I['mpref'][m][:rm]:
            if I['wrank'][w][m]<I['wrank'][w][inv[w]]: out.append((m,w))
    return out
def divorce(mu,m,w):
    inv={ww:mm for mm,ww in enumerate(mu)}; x=mu[m]; v=inv[w]; mu=mu[:]; mu[m]=w; mu[v]=x; return mu
def all_stable(I):
    N=I['N']; mpref=I['mpref']; wrank=I['wrank']
    # man-optimal
    nxt=[0]*N; hus=[None]*N; free=list(range(N))
    while free:
        m=free.pop(); w=mpref[m][nxt[m]]; nxt[m]+=1
        if hus[w] is None: hus[w]=m
        elif wrank[w][m]<wrank[w][hus[w]]: free.append(hus[w]); hus[w]=m
        else: free.append(m)
    M=[None]*N
    for w,m in enumerate(hus): M[m]=w
    res=[]
    def brk(M,i):
        wife=M[:]; hus=[None]*N
        for m,w in enumerate(wife): hus[w]=m
        w0=wife[i]; thresh=i  # w0 now only accepts men she prefers to i
        hus[w0]=None; cur=i; pos={m:I['mrank'][m][wife[m]]+1 for m in range(N)}
        while True:
            if pos[cur]>=N: return None
            w=mpref[cur][pos[cur]]; pos[cur]+=1
            if w==w0:
                if wrank[w][cur]<wrank[w][thresh]:
                    wife[cur]=w; hus[w]=cur
                    return wife
                continue
            h=hus[w]
            if wrank[w][cur]<wrank[w][h]:
                wife[cur]=w; hus[w]=cur; cur=h
    def rec(M,k):
        res.append(M)
        for i in range(k,N):
            M2=brk(M,i)
            if M2 is not None: rec(M2,i)
    rec(M,0)
    uniq={tuple(m):m for m in res}   # McVitie-Wilson recursion can revisit a matching; deduplicate
    return list(uniq.values())
def local_form(I,mu):
    form=[]
    for gi,(t,lab,s) in enumerate(I['gad']):
        ms=[I['idx'][(gi,i)] for i in range(2*s)]
        if all(mu[m]==m for m in ms): form.append('D')
        elif all(mu[I['idx'][(gi,i)]]==I['idx'][(gi,(i+1)%(2*s))] for i in range(2*s)): form.append('C')
        else: return None
    return form
def cliques(n,E,k):
    Es=set(map(frozenset,E))
    return [S for S in itertools.combinations(range(n),k) if all(frozenset(p) in Es for p in itertools.combinations(S,2))]
def algorithm1(I,S,E,k):
    mu=I['mu0'][:]; steps=0; idx=I['idx']; gR=I['gR']; T=I['T']
    sel=[gi for gi,(t,lab,s) in enumerate(I['gad']) if (t=='v' and lab in S) or (t=='e' and lab[0] in S and lab[1] in S)]
    unused={0:[idx[(gR,i)] for i in range(0,2*T,2)],1:[idx[(gR,i)] for i in range(1,2*T,2)]}
    def apply(m,w):
        nonlocal mu,steps
        bp=set(blocking(I,mu)); assert (m,w) in bp, ("illegal",m,w); mu=divorce(mu,m,w); steps+=1
    for gi in sel:
        s=I['gad'][gi][2]
        ch={0:[unused[0].pop(0) for _ in range(s)],1:[unused[1].pop(0) for _ in range(s)]}
        r=[]; c={0:0,1:0}
        for i in range(2*s): r.append(ch[i%2][c[i%2]]); c[i%2]+=1
        for i in range(2*s): apply(idx[(gi,i)], r[i])          # z_i is r_i's own woman (same index)
        for i in range(2*s): apply(r[i], r[(i+1)%(2*s)])
    for i in range(2*T+2):
        m=idx[(gR,i)]; w=idx[(gR,(i+1)%(2*T+2))]
        if mu[m]!=w: apply(m,w)
    return mu,steps
rng=random.Random(7)
tests=[(2,[(0,1)],2),(3,[(0,1),(1,2)],3),(3,[(0,1),(1,2),(0,2)],3),(3,[(0,1),(1,2)],2),(4,[(0,1),(1,2),(2,3),(0,2)],3),(4,[(0,1),(1,2),(2,3),(3,0)],3)]
for (n,E,k) in tests:
    for rep in range(3):
        I=build(n,E,k,rng); N=I['N']; T=I['T']
        St=all_stable(I)
        forms=[local_form(I,mu) for mu in St]
        assert all(f is not None for f in forms), "Lemma 2 violated"
        assert all(not blocking(I,mu) for mu in St)
        # Lemma 3 / count all D-C combos consistent with stability
        ng=len(I['gad'])
        brute=[]
        for bits in itertools.product('DC',repeat=ng):
            mu=[None]*N
            for gi,(t,lab,sg) in enumerate(I['gad']):
                for i in range(2*sg):
                    m=I['idx'][(gi,i)]; mu[m]=m if bits[gi]=='D' else I['idx'][(gi,(i+1)%(2*sg))]
            if not blocking(I,mu): brute.append(bits)
        assert sorted(tuple(f) for f in forms)==sorted(brute), "enumeration vs D/C brute force mismatch"
        withT=[mu for mu in St if q(I,mu)==T]
        Cl=cliques(n,E,k)
        assert (len(withT)>0)==(len(Cl)>0), "soundness/completeness mismatch"
        # every stable matching with C_R satisfies Lemma 3 condition, and conversely all such combos appear
        cr=[tuple(f) for f in forms if f[-1]=='C']
        combos=[b for b in itertools.product('DC',repeat=ng-1) if all(not(b[n+j]=='D' and (b[E[j][0]]=='C' or b[E[j][1]]=='C')) for j in range(len(E)))]
        assert sorted(cr)==sorted(tuple(b)+('C',) for b in combos), "Lemma 3 mismatch"
        maxlen=0
        for S in Cl:
            mu,steps=algorithm1(I,S,E,k)
            assert not blocking(I,mu) and q(I,mu)==T and steps<=6*T+2<3*N
            maxlen=max(maxlen,steps)
        # Lemma 1: random walks
        for walk in range(20):
            mu=I['mu0'][:]
            for t in range(200):
                bp=blocking(I,mu)
                if not bp: break
                m,w=rng.choice(bp); mu=divorce(mu,m,w); assert q(I,mu)==T
        print(f"n={n} E={E} k={k} rep={rep}: N={N}, T={T}, stable matchings={len(St)} (all of D/C form; C_R ones = Lemma-3 combos), with q=T: {len(withT)}, k-cliques: {len(Cl)}, Algorithm 1 max length {maxlen} (<= 6T+2={6*T+2} < 3N={3*N})")
print("all checks passed")
