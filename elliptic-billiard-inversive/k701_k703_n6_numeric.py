import mpmath as mp
mp.mp.dps=30
def test(t,s0,sign=1):
    S=2*t/(1+t*t); C=(1-t*t)/(1+t*t)
    m=(S**2-2*C**2+sign*2*C**3)/S**6
    D=(1-m*S**4)/(2*C)
    ok = abs(D*D-(1-m*S*S))
    c0=mp.sqrt(1-s0*s0); d0=mp.sqrt(1-m*s0*s0)
    def add(s,c,d,S,C,D):
        den=1-m*s*s*S*S
        return ((s*C*D+S*c*d)/den,(c*C-s*S*d*D)/den,(d*D-m*s*S*c*C)/den)
    p0=(s0,c0,d0); p1=add(*p0,S,C,D); p2=add(*p0,S,-C,D)
    pts=[p0,p1,p2,(-s0,-c0,d0),(-p1[0],-p1[1],p1[2]),(-p2[0],-p2[1],p2[2])]
    Y=[mp.mpc(p[0],p[1]) for p in pts]
    X=[]
    for i in range(6):
        a,b,c=Y[i-1],Y[i],Y[(i+1)%6]; Pr=a*b*c
        X.append((a.real+b.real+c.real+Pr.real, -(a.imag+b.imag+c.imag-Pr.imag)))
    ar=lambda P:sum(P[i][0]*P[(i+1)%6][1]-P[(i+1)%6][0]*P[i][1] for i in range(6))/2
    return m, ok, ar(X)/ar([(y.real,y.imag) for y in Y]), [abs(y) for y in Y][:2]
for sign in (1,-1):
  for t in [mp.mpf('0.3'),mp.mpf('0.45')]:
    print(sign,t,[ (lambda r:(mp.nstr(r[0],8),mp.nstr(r[2],15)))(test(t,s)) for s in [mp.mpf('0.1'),mp.mpf('0.5'),mp.mpf('0.8')]])
print('scan')
for k in range(1,40):
    t=mp.mpf(k)/40
    for sign in (1,-1):
        S=2*t/(1+t*t); C=(1-t*t)/(1+t*t); m=(S**2-2*C**2+sign*2*C**3)/S**6
        if 0<m<1:
            r=[test(t,s,sign)[2] for s in [mp.mpf('0.2'),mp.mpf('0.7'),mp.mpf('0.95')]]
            print(mp.nstr(t,4),sign,mp.nstr(m,6),[mp.nstr(x,12) for x in r])
