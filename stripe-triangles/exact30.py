"""High-precision (60 digits) margin at the boundary cases: 30-60-90 at w = sqrt(3)/4 * D and 30-30-120 at w = D/(2 sqrt 3).
Margin 0 (to 1e-55) means: no monochromatic copy (half-open stripes allow range exactly w); also reports the minimising offsets/angles."""
import mpmath as mp
mp.mp.dps=60
def run(name,t,w):
    D=max(mp.sqrt((t[i][0]-t[j][0])**2+(t[i][1]-t[j][1])**2) for i in range(3) for j in range(3))
    K=int(mp.ceil((D+w)/(3*w))); best=mp.mpf(10); arg=None
    for k2 in range(-K,K+1):
        for k3 in range(-K,K+1):
            k=(0,k2,k3)
            for i in range(3):
                for j in range(i+1,3):
                    vx,vy=t[i][0]-t[j][0],t[i][1]-t[j][1]; a=mp.sqrt(vx**2+vy**2); phi=mp.atan2(vy,vx); c=3*w*(k[i]-k[j])
                    ths=[phi,phi+mp.pi]+([phi+mp.acos(c/a),phi-mp.acos(c/a)] if abs(c)<=a else [])
                    for th in ths:
                        r=[t[m][0]*mp.cos(th)+t[m][1]*mp.sin(th)-3*w*k[m] for m in range(3)]
                        val=max(r)-min(r)-w
                        if val<best: best=val; arg=(k,mp.nstr(th*180/mp.pi,20))
    print(f"{name}: w/D={mp.nstr(w/D,15)}, min margin = {mp.nstr(best,5)} at offsets/angle(deg) {arg}")
s3=mp.sqrt(3)
run("30-60-90",[(0,0),(1,0),(mp.mpf(3)/4,s3/4)],s3/4)
run("30-30-120",[(0,0),(1,0),(mp.mpf(1)/2,s3/6)],1/(2*s3))
run("29-61-90 (control, at its best width)",[(0,0),(1,0),(mp.cos(mp.radians(29))*mp.sin(mp.radians(61)),mp.sin(mp.radians(29))*mp.sin(mp.radians(61)))],mp.mpf('0.432881'))
