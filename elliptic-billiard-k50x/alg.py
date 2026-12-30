# Exact arithmetic in A = Q(k,s)[c,d]/(c^2-(1-s^2), d^2-(1-k^2 s^2)) on python-flint, plus truncated Laurent series over A.
import flint
ctx = flint.fmpz_mpoly_ctx.get(('k', 's'), 'lex')
K_, S_ = ctx.gens()
ONE = ctx.from_dict({(0, 0): 1}); ZERO = ctx.from_dict({})
C2 = ONE - S_*S_; D2 = ONE - K_*K_*S_*S_
class F:  # element of Q(k,s): n/m, m with positive leading coefficient
    __slots__=('n','m')
    def __init__(s,n,m=None,red=True):
        s.n=n; s.m=ONE if m is None else m
        if red: s._r()
    def _r(s):
        if s.n==0: s.m=ONE; return
        g=s.n.gcd(s.m)
        if g!=1: s.n=s.n//g; s.m=s.m//g
        if s.m.leading_coefficient()<0: s.n=-s.n; s.m=-s.m
    @staticmethod
    def w(o):
        if isinstance(o,F): return o
        if isinstance(o,int): return F(ctx.from_dict({(0,0):o}) if o else ZERO, red=False)
        return F(o)
    def __add__(s,o):
        o=F.w(o)
        if s.m==o.m: return F(s.n+o.n,s.m)
        return F(s.n*o.m+o.n*s.m,s.m*o.m)
    __radd__=__add__
    def __neg__(s): return F(-s.n,s.m,red=False)
    def __sub__(s,o): return s+(-F.w(o))
    def __rsub__(s,o): return F.w(o)-s
    def __mul__(s,o): o=F.w(o); return F(s.n*o.n,s.m*o.m)
    __rmul__=__mul__
    def inv(s):
        assert s.n!=0, "division by zero in F"; return F(s.m,s.n)
    def __truediv__(s,o): return s*F.w(o).inv()
    def iszero(s): return s.n==0
    def __repr__(s): return "(%s)/(%s)"%(s.n,s.m)
FC2=F(C2); FD2=F(D2)
class A:  # p0 + p1 c + p2 d + p3 c d
    __slots__=('v',)
    def __init__(s,v): s.v=[F.w(x) for x in v]
    @staticmethod
    def w(o): return o if isinstance(o,A) else A([o,0,0,0])
    def __add__(s,o):
        if isinstance(o,Ser): return NotImplemented
        o=A.w(o); return A([x+y for x,y in zip(s.v,o.v)])
    __radd__=__add__
    def __neg__(s): return A([-x for x in s.v])
    def __sub__(s,o):
        if isinstance(o,Ser): return NotImplemented
        return s+(-A.w(o))
    def __rsub__(s,o): return A.w(o)-s
    def __mul__(s,o):
        if isinstance(o,Ser): return NotImplemented
        o=A.w(o); a0,a1,a2,a3=s.v; b0,b1,b2,b3=o.v
        # basis products: c*c=C2, d*d=D2, (cd)(cd)=C2 D2, c*(cd)=C2 d, d*(cd)=D2 c
        r0=a0*b0+a1*b1*FC2+a2*b2*FD2+a3*b3*FC2*FD2
        r1=a0*b1+a1*b0+(a2*b3+a3*b2)*FD2
        r2=a0*b2+a2*b0+(a1*b3+a3*b1)*FC2
        r3=a0*b3+a3*b0+a1*b2+a2*b1
        return A([r0,r1,r2,r3])
    __rmul__=__mul__
    def sc(s): a0,a1,a2,a3=s.v; return A([a0,-a1,a2,-a3])   # c -> -c
    def sd(s): a0,a1,a2,a3=s.v; return A([a0,a1,-a2,-a3])   # d -> -d
    def inv(s):
        x1=s.sc(); y=s*x1                 # c-free
        y1=y.sd(); z=y*y1                 # in F
        assert z.v[1].iszero() and z.v[2].iszero() and z.v[3].iszero()
        return x1*y1*A([z.v[0].inv(),0,0,0])
    def __truediv__(s,o): return s*A.w(o).inv()
    def iszero(s): return all(x.iszero() for x in s.v)
    def __repr__(s): return "A[%s]"%(", ".join(map(repr,s.v)))
c_=A([0,1,0,0]); d_=A([0,0,1,0]); k_=A([F(K_),0,0,0]); s_=A([F(S_),0,0,0])
class Ser:  # sum_{n>=val} co[n-val] e^n, known up to e^(val+len-1)
    def __init__(s,val,co): s.val=val; s.co=[A.w(x) for x in co]
    def top(s): return s.val+len(s.co)-1
    @staticmethod
    def w(o,val=0,prec=8): return o if isinstance(o,Ser) else Ser(0,[A.w(o)]+[A.w(0)]*(prec-1))
    def norm(s):
        while s.co and s.co[0].iszero(): s.co.pop(0); s.val+=1
        return s
    def __add__(s,o):
        o=Ser.w(o,prec=len(s.co)+s.val); lo=min(s.val,o.val); hi=min(s.top(),o.top())
        co=[]
        for n in range(lo,hi+1):
            x=A.w(0)
            if s.val<=n<=s.top(): x=x+s.co[n-s.val]
            if o.val<=n<=o.top(): x=x+o.co[n-o.val]
            co.append(x)
        return Ser(lo,co)
    __radd__=__add__
    def __neg__(s): return Ser(s.val,[-x for x in s.co])
    def __sub__(s,o): return s+(-Ser.w(o,prec=len(s.co)+s.val))
    def __rsub__(s,o): return Ser.w(o,prec=len(s.co)+s.val)-s
    def __mul__(s,o):
        if not isinstance(o,Ser): return Ser(s.val,[x*A.w(o) for x in s.co])
        n=min(len(s.co),len(o.co)); co=[]
        for i in range(n):
            x=A.w(0)
            for j in range(i+1): x=x+s.co[j]*o.co[i-j]
            co.append(x)
        return Ser(s.val+o.val,co)
    __rmul__=__mul__
    def inv(s):
        s=Ser(s.val,list(s.co)).norm(); a0i=s.co[0].inv(); n=len(s.co); r=[a0i]
        for i in range(1,n):
            x=A.w(0)
            for j in range(1,i+1): x=x+s.co[j]*r[i-j]
            r.append(-(x*a0i))
        return Ser(-s.val,r)
    def __truediv__(s,o): return s*(Ser.w(o).inv() if isinstance(o,Ser) else A.w(o).inv())
A.__rtruediv__=lambda s,o: A.w(o)*s.inv()
Ser.__rtruediv__=lambda s,o: Ser.w(o,prec=len(s.co))*s.inv()
