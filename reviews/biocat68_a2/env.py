import numpy as np,json,sys,math
R=sys.argv[1]; sys.argv=['x','/tmp/metacal',R]
exec(open('/tmp/biochk/ext.py').read().split("fits=json.load")[0])
from scipy.optimize import brentq
def solve_mu(f): return brentq(f,1e-14,1-1e-14,xtol=1e-13)
def up(t):
    b=[np.exp(np.r_[t[0:6],0]),np.exp(np.r_[t[6:12],0])];eta=0.2/(1+math.exp(-t[12]));hh=np.exp(np.r_[t[13:19],0]);return b,eta,hh/hh.sum(),math.exp(t[19])
fits=[f for f in json.load(open(R+'/fits.json')) if f['family']=='dm']
boot=json.load(open(R+'/bootstrap_refits.json'))
cont=0;W=[];miss=[]
for F in fits:
    pars=[([np.array(x) for x in F['efficiency']],F['eta'],np.array(F['h']),F['kappa'])]+[up(B_['theta']) for B_ in boot if B_['fold']==F['fold']]
    for s in F['test']:
        Y=Yc(s);p=P(s);Ls=[];Us=[]
        for b,eta,h,k in pars:
            I=interval(Y,b[pl(s)],eta,h,k)
            if I is not None: Ls.append(I[0]);Us.append(I[1])
        L=np.min(Ls,0);U=np.max(Us,0);W.append((U-L).mean())
        ok=np.all((L<=p+1e-12)&(p<=U+1e-12));cont+=ok
        if not ok: miss.append((s,[(tax[i],round(L[i],3),round(U[i],3),p[i]) for i in range(7) if not (L[i]<=p[i]<=U[i])]))
    print('fold',F['fold'],'bootstrap fits',len(pars)-1,flush=True)
print('envelope contains',cont,'of',len(W),'mean width %.6f'%np.mean(W),'misses',miss)
