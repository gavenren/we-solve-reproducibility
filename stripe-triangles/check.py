"""Three-stripe colourings c_w(x,y) = floor(y/w) mod 3 and congruent copies of a triangle T (record's finite certificate).
c_w has a monochromatic copy iff exists k2,k3 in [-K,K] and theta with range_i (p_i(theta) - 3 w k_i) < w, p_i = (t_i - t_1).u_theta.
Minimum of the range over theta is attained at angles where two residuals cross or a pairwise difference is stationary (<=12 angles).
For each triangle, scan widths w (relative to diameter D = 1) and report the avoiding widths found.
Also cross-checks the 12-angle certificate against dense theta sampling on random instances."""
import math, random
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
random.seed(7); mism=0
for _ in range(300):
    t=[(0,0),(random.uniform(-1,1),random.uniform(-1,1)),(random.uniform(-1,1),random.uniform(-1,1))]; w=random.uniform(0.05,1.5)
    D=max(math.dist(t[i],t[j]) for i in range(3) for j in range(3)); K=math.ceil((D+w)/(3*w))
    for k2 in range(-K,K+1):
        for k3 in range(-K,K+1):
            k=(0,k2,k3); a=min(R(t,w,k,th) for th in crit_angles(t,w,k)); b=min(R(t,w,k,2*math.pi*s/20000) for s in range(20000))
            if a>b+1e-9: mism+=1
print(f"certificate vs dense sampling (300 random instances, all offsets): {mism} cases where the 12-angle minimum exceeds the sampled minimum")
grid=[i/400 for i in range(4,801)]   # w/D in [0.01, 2]
for name,(A,B) in [("equilateral 60-60-60",(60,60)),("right isosceles 45-45-90",(45,45)),("30-60-90",(30,60)),("30-30-120",(30,30)),("30-75-75",(75,75)),
                   ("25-77.5-77.5",(77.5,77.5)),("20-80-80",(80,80)),("15-82.5-82.5",(82.5,82.5)),("20-20-140",(20,20)),("10-10-160",(10,10)),("10-30-140",(10,30)),("5-87.5-87.5",(87.5,87.5))]:
    t=tri(A,B); good=[w for w in grid if not has_mono(t,w)]
    if good:
        # group into intervals
        iv=[]; s=good[0]; prev=good[0]
        for w in good[1:]:
            if w-prev>1/400+1e-9: iv.append((s,prev)); s=w
            prev=w
        iv.append((s,prev))
        print(f"{name}: avoiding widths w/D found: "+", ".join(f"[{a:.4f},{b:.4f}]" for a,b in iv[:6]))
    else: print(f"{name}: no avoiding width on the grid w/D in [0.01,2] step 0.0025")
