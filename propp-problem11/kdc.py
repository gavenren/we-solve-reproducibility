import subprocess, numpy as np
from functools import reduce
from kdet import primes_1mod4, sqrtm1
def count_c(cells):
    B=sorted([c for c in cells if (c[0]+c[1])%2==0]); W=sorted([c for c in cells if (c[0]+c[1])%2])
    if len(B)!=len(W): return 0
    wi={c:k for k,c in enumerate(W)}; n=len(B); ents=[]
    for a,(i,j) in enumerate(B):
        for (di,dj),t in (((0,1),1),((0,-1),1),((1,0),2),((-1,0),2)):
            c=(i+di,j+dj)
            if c in wi: ents.append(f'{a} {wi[c]} {t}')
    K=int(n*0.345/9)+4; ps=primes_1mod4(K)
    inp=f'{n} {len(ents)}\n'+'\n'.join(ents)+f'\n{K} '+' '.join(map(str,ps))+'\n'
    res=list(map(int,subprocess.run([__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'kd')],input=inp,capture_output=True,text=True).stdout.split()))
    Mod=reduce(lambda a,b:a*b,ps)
    def crt(rs):
        x=0
        for r,p in zip(rs,ps):
            mm=Mod//p; x=(x+r*mm*pow(mm,-1,p))%Mod
        return x
    cands=[]
    for unit in range(4):
        rs=[(r*pow(pow(sqrtm1(p),unit,p),p-2,p))%p for r,p in zip(res,ps)]
        for s in (1,-1): cands.append(crt([(s*r)%p for r,p in zip(rs,ps)]))
    return min(cands)
