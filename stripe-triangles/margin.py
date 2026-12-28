"""Margin m(w) = min over offsets and angles of R - w  (c_w avoids T iff m(w) >= 0, since equality is allowed by half-open stripes).
For each triangle: maximise m over w/D in [0.01, 2] (fine grid 1e-4 then local refinement) and report the best width and margin."""
import math
def crit_angles(t,w,k):
    out=[]
    for i in range(3):
        for j in range(i+1,3):
            vx,vy=t[i][0]-t[j][0],t[i][1]-t[j][1]; a=math.hypot(vx,vy); phi=math.atan2(vy,vx); c=3*w*(k[i]-k[j])
            out+= [phi, phi+math.pi]
            if abs(c)<=a: g=math.acos(c/a); out+=[phi+g,phi-g]
    return out
def R(t,w,k,th):
    u=(math.cos(th),math.sin(th)); r=[t[i][0]*u[0]+t[i][1]*u[1]-3*w*k[i] for i in range(3)]
    return max(r)-min(r)
def has_mono(t,w,eps=1e-12):
    D=max(math.dist(t[i],t[j]) for i in range(3) for j in range(3)); K=math.ceil((D+w)/(3*w))
    for k2 in range(-K,K+1):
        for k3 in range(-K,K+1):
            k=(0,k2,k3)
            if min(R(t,w,k,th) for th in crit_angles(t,w,k)) < w-eps: return True
    return False
def tri(A,B):  # angles A,B in degrees at t1,t2; side t1t2 = 1, then scale to diameter 1
    C=180-A-B; a=math.radians(A); b=math.radians(B)
    # law of sines: |t1 t3| = sin B / sin C
    L=math.sin(b)/math.sin(math.radians(C)) if C>0 else None
    t=[(0,0),(1,0),(L*math.cos(a),L*math.sin(a))]
    D=max(math.dist(t[i],t[j]) for i in range(3) for j in range(3)); return [(x/D,y/D) for x,y in t]
def margin(t,w):
    D=1.0; K=math.ceil((D+w)/(3*w)); best=1e9
    for k2 in range(-K,K+1):
        for k3 in range(-K,K+1):
            k=(0,k2,k3); best=min(best,min(R(t,w,k,th) for th in crit_angles(t,w,k))-w)
    return best
for name,(A,B) in [("30-60-90",(30,60)),("30-30-120",(30,30)),("30-75-75",(75,75)),("right isosceles",(45,45)),("31-59-90",(31,59)),("29-61-90",(29,61)),("31-31-118",(31,31)),("35-35-110",(35,35)),("40-50-90",(40,50))]:
    t=tri(A,B)
    ws=[0.01+i*0.0005 for i in range(3981)]
    ms=[margin(t,w) for w in ws]; i=max(range(len(ws)),key=lambda j:ms[j]); lo,hi=ws[max(i-1,0)],ws[min(i+1,len(ws)-1)]
    for _ in range(60):
        a=lo+(hi-lo)/3; b=hi-(hi-lo)/3
        if margin(t,a)<margin(t,b): lo=a
        else: hi=b
    w=(lo+hi)/2; print(f"{name}: best w/D={w:.6f}, max margin={margin(t,w):+.3e}")
