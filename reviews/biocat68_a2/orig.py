import csv,math,itertools,numpy as np,sys
D=sys.argv[1]
act={r['Sample']:r for r in csv.DictReader(open(D+'/brooks2015-actual.csv'))}
obs={r['Sample']:r for r in csv.DictReader(open(D+'/brooks2015-observed.csv'))}
meta={r['Sample']:r for r in csv.DictReader(open(D+'/brooks2015-sample-data.csv'))}
tax=[k for k in next(iter(act.values())) if k!='Sample']; q=len(tax)
def kl(x,t):
    s=0.
    if x>0: s+=x*math.log(x/t)
    if x<1: s+=(1-x)*math.log((1-x)/(1-t))
    return s
def bnd(k,n,c):
    x=k/n
    def solve(lo,hi,f):
        for _ in range(200):
            m=(lo+hi)/2
            if f(m): hi=m
            else: lo=m
        return lo,hi
    if k==0: L=0.
    else: L=solve(0,x,lambda t: n*kl(x,t)<=c)[1-0]  # smallest t with n kl<=c
    if k==n: U=1.
    else: U=solve(x,1,lambda t: n*kl(x,t)>c)[0]
    return L,U
# fix: lower bound = smallest t in (0,x] with n kl(x,t)<=c
def lower(k,n,c):
    if k==0: return 0.
    x=k/n; lo,hi=1e-300,x
    for _ in range(300):
        m=(lo+hi)/2
        if n*kl(x,m)<=c: hi=m
        else: lo=m
    return lo   # slightly conservative
def upper(k,n,c):
    if k==n: return 1.
    x=k/n; lo,hi=x,1-1e-16
    for _ in range(300):
        m=(lo+hi)/2
        if n*kl(x,m)<=c: lo=m
        else: hi=m
    return hi
alpha=0.05; c=math.log(4*q/alpha)
cal={'1':'s1-23','2':'s2-14'}
res=[];absr=0;tot=0;nabs=0;pairs=[];l1raw=[];l1c=[];widths=[]
for s,m in meta.items():
    if s in cal.values(): continue
    cs=cal[m['Plate']]
    r=np.array([float(act[cs][t]) for t in tax]); C=np.array([int(obs[cs][t]) for t in tax])
    p=np.array([float(act[s][t]) for t in tax]); Y=np.array([int(obs[s][t]) for t in tax])
    N=Y.sum(); M=C.sum(); tot+=N
    ab=Y[p==0].sum(); absr+=ab; nabs+= ab>0
    lY=np.array([lower(y,N,c) for y in Y]); uY=np.array([upper(y,N,c) for y in Y])
    lC=np.array([lower(x,M,c) for x in C]); uC=np.array([upper(x,M,c) for x in C])
    a=r*lY/uC; A=r*uY/lC
    L=np.array([a[i]/(a[i]+A.sum()-A[i]) for i in range(q)]); U=np.array([A[i]/(A[i]+a.sum()-a[i]) for i in range(q)])
    w=r*(Y/N)/(C/M); ph=w/w.sum()
    l1raw.append(np.abs(Y/N-p).sum()); l1c.append(np.abs(ph-p).sum()); widths.append((U-L).mean())
    inn=(L<=p)&(p<=U); pres=p>0
    res.append((s,inn.all(),inn[pres].all(),(~inn[~pres]).any() if (~pres).any() else False, ab>0))
    idx=np.where(pres)[0]
    for i,j in itertools.combinations(idx,2):
        if Y[i]==0 or Y[j]==0: continue
        z=(math.log(Y[i]/Y[j])-(math.log(p[i]/p[j])+math.log(C[i]/C[j])-math.log(r[i]/r[j])))/math.sqrt(1/Y[i]+1/Y[j]+1/C[i]+1/C[j])
        pairs.append((s,tax[i],tax[j],z,abs(math.log(Y[i]/Y[j])-(math.log(p[i]/p[j])+math.log(C[i]/C[j])-math.log(r[i]/r[j])))))
n=len(res); allc=sum(x[1] for x in res); presc=sum(x[2] for x in res)
print('held out',n,'all contained',allc,'present contained',presc)
print('present ok, absent fail',sum(x[2] and not x[1] for x in res))
print('present fail, absent reads',sum((not x[2]) and x[4] for x in res),'present fail, no absent reads',sum((not x[2]) and not x[4] for x in res))
print('absent reads',absr,'frac %.5f%%'%(100*absr/tot),'samples',nabs,'retained',tot)
print('median L1 raw %.6f corrected %.6f mean width %.6f'%(np.median(l1raw),np.median(l1c),np.mean(widths)))
z=np.array([x[3] for x in pairs]);e=np.array([x[4] for x in pairs])
print('pairs',len(pairs),'frac>3SE %.5f'%np.mean(np.abs(z)>3),'median abs err %.5f'%np.median(e))
