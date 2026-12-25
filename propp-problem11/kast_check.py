# Independent check of m=0: Kasteleyn's product formula for the 2n x 2n square, evaluated in high precision.
import json, glob, mpmath as mp
mp.mp.dps=400
d={}
for f in glob.glob('data/intr_*.json'): d.update(json.load(open(f)))
ok=True
for n in range(1,21):
    N=2*n; p=mp.mpf(1)
    for j in range(1,n+1):
        for k in range(1,n+1):
            p*=4*mp.cos(mp.pi*j/(N+1))**2+4*mp.cos(mp.pi*k/(N+1))**2
    ok&= int(mp.nint(p))==int(d[f'{n},0'])
print('m=0 counts agree with Kasteleyn product formula for n=1..20:', ok)
