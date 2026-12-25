import csv,json,math,numpy as np,sys
from scipy.special import gammaln
from scipy.stats import beta as B
from scipy.optimize import minimize
D,R=sys.argv[1],sys.argv[2]
act={r['Sample']:r for r in csv.DictReader(open(D+'/brooks2015-actual.csv'))}
obs={r['Sample']:r for r in csv.DictReader(open(D+'/brooks2015-observed.csv'))}
tax=[k for k in next(iter(act.values())) if k!='Sample']; q=len(tax)
P=lambda s: np.array([float(act[s][t]) for t in tax]); Yc=lambda s: np.array([int(obs[s][t]) for t in tax])
pl=lambda s:int(s[1])-1
def mu(b,p,eta,h): w=b*p; return (1-eta)*w/w.sum()+eta*h
def lmn(Y,m): N=Y.sum(); return gammaln(N+1)-gammaln(Y+1).sum()+np.sum(np.where(Y>0,Y*np.log(np.where(m>0,m,1)),0)) if np.all((Y==0)|(m>0)) else -np.inf
def ldm(Y,m,k):
    N=Y.sum(); a=k*m
    return gammaln(N+1)-gammaln(Y+1).sum()+gammaln(k)-gammaln(N+k)+np.sum(gammaln(Y+a)-gammaln(a))
def kl(x,t):
    s=0.
    if x>0: s+=x*math.log(x/t)
    if x<1: s+=(1-x)*math.log((1-x)/(1-t))
    return s
def lower(k,n,c):
    if k==0: return 0.
    x=k/n; lo,hi=0.,x
    for _ in range(200):
        m=(lo+hi)/2
        if m>0 and n*kl(x,m)<=c: hi=m
        else: lo=m
    return lo
def upper(k,n,c):
    if k==n: return 1.
    x=k/n; lo,hi=x,1.
    for _ in range(200):
        m=(lo+hi)/2
        if m<1 and n*kl(x,m)<=c: lo=m
        else: hi=m
    return hi
def solve_mu(f):  # f increasing in mu, find root f(mu)=0 on (0,1)
    lo,hi=1e-15,1-1e-15
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)<0: lo=m
        else: hi=m
    return (lo+hi)/2
def interval(Y,b,eta,h,k,a=0.05,fam='dm'):
    N=Y.sum()
    if fam=='dm':
        g=a/(4*q); c=math.log(1/g)
        LZ=[lower(y,N,c) for y in Y]; UZ=[upper(y,N,c) for y in Y]
        Lm=np.array([0. if lz<=0 else solve_mu(lambda m: B.sf(lz,k*m,k*(1-m))-g) for lz in LZ])
        Um=np.array([1. if uz>=1 else solve_mu(lambda m: g-B.cdf(uz,k*m,k*(1-m))) for uz in UZ])
    else:
        c=math.log(2*q/a); Lm=np.array([lower(y,N,c) for y in Y]); Um=np.array([upper(y,N,c) for y in Y])
    l=np.maximum(0,(Lm-eta*h)/(1-eta)); u=np.minimum(1,(Um-eta*h)/(1-eta))
    if np.any(l>u) or l.sum()>1 or u.sum()<1: return None
    al=l/b; Au=u/b
    L=np.array([al[i]/(al[i]+Au.sum()-Au[i]) if al[i]>0 else 0. for i in range(q)])
    U=np.array([Au[i]/(Au[i]+al.sum()-al[i]) if Au[i]>0 else 0. for i in range(q)])
    return L,U
fits=json.load(open(R+'/fits.json'))
for fam in ['mn','dm']:
    cont=0;emp=0;W=[];lp=0;n=0
    for F in [f for f in fits if f['family']==fam]:
        b=[np.array(x) for x in F['efficiency']];eta=F['eta'];h=np.array(F['h']);k=F['kappa']
        # training objective
        obj=0
        for s in F['train']:
            m=mu(b[pl(s)],P(s),eta,h); obj-= ldm(Yc(s),m,k) if fam=='dm' else lmn(Yc(s),m)
        for s in F['test']:
            Y=Yc(s);p=P(s);n+=1
            m=mu(b[pl(s)],p,eta,h); lp+= ldm(Y,m,k) if fam=='dm' else lmn(Y,m)
            I=interval(Y,b[pl(s)],eta,h,k,fam=fam)
            if I is None: emp+=1; continue
            L,U=I; W.append((U-L).mean()); cont+= bool(np.all((L<=p+1e-12)&(p<=U+1e-12)))
        print(fam,'fold',F['fold'],'my train objective %.6f  reported %.6f'%(obj,F['audit']['objective']))
    print(fam,'n',n,'contain',cont,'empty',emp,'mean width %.6f'%np.mean(W),'heldout logprob %.4f'%lp)
print('--- objective without multinomial coefficient')
const=lambda Y: gammaln(Y.sum()+1)-gammaln(Y+1).sum()
for F in fits:
    b=[np.array(x) for x in F['efficiency']];eta=F['eta'];h=np.array(F['h']);k=F['kappa']
    o=sum(-((ldm(Yc(s),mu(b[pl(s)],P(s),eta,h),k) if F['family']=='dm' else lmn(Yc(s),mu(b[pl(s)],P(s),eta,h)))-const(Yc(s))) for s in F['train'])
    print(F['family'],F['fold'],'%.6f vs %.6f'%(o,F['audit']['objective']))
# independent refit of DM fold 0 from several random starts with own parametrisation
F=[f for f in fits if f['family']=='dm' and f['fold']==0][0]
tr=F['train']; Ys=[Yc(s) for s in tr]; Ps=[P(s) for s in tr]; Ls=[pl(s) for s in tr]
def unpack(t):
    b=[np.exp(np.r_[t[0:6],0]),np.exp(np.r_[t[6:12],0])]; eta=0.2/(1+np.exp(-t[12])); hh=np.exp(np.r_[t[13:19],0]); return b,eta,hh/hh.sum(),np.exp(t[19])
def nll(t):
    b,eta,h,k=unpack(t)
    return -sum(ldm(Y,mu(b[l],p,eta,h),k)-const(Y) for Y,p,l in zip(Ys,Ps,Ls))
rng=np.random.default_rng(1); best=[]
for i in range(6):
    t0=np.r_[rng.normal(0,1.5,12),rng.uniform(-8,0),rng.normal(0,1,6),rng.uniform(1,8)]
    r=minimize(nll,t0,method='L-BFGS-B',bounds=[(-12,12)]*12+[(-16,8)]+[(-12,12)]*6+[(0,math.log(1e7))],options={'maxiter':5000,'maxfun':200000})
    b,eta,h,k=unpack(r.x); best.append(r.fun); print('start',i,'nll %.4f eta %.5f kappa %.1f'%(r.fun,eta,k))
print('reported',F['audit']['objective'])
