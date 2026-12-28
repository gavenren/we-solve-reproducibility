"""(1) A = D01 u D02 (base-4 digits in {0,1}, resp. {0,2}) is an exact order-2 basis: checked on [0,4^10);
    counting function B(x)/sqrt(x) reported on sampled 4 <= x < 4^10.
(2) pairing lower bound: for any finite A with A+A containing [0,x], B(x)(B(x)+1)/2 >= x+1 (checked on A above and
    on 2000 random greedy bases of [0,x]).
(3) thinning lemma: A = N_0 (r_A(n) = floor(n/2)+1), F = {f_j} with f_j >= N_j where r_A(n) > j for n >= N_j;
    A \\ F covers [N,X) for X = 2*10^5 (and F is infinite in the construction)."""
import random, math, bisect
random.seed(3)
K=10; X=4**K
def digits_ok(n,allowed):
    while n:
        if n%4 not in allowed: return False
        n//=4
    return True
D01=[n for n in range(X) if digits_ok(n,{0,1})]; D02=[n for n in range(X) if digits_ok(n,{0,2})]
A=sorted(set(D01)|set(D02))
# every n<X: n = a+b with a in D01 (digit d -> d&1), b in D02 (digit d -> d&2) -- check directly
S01=set(D01); S02=set(D02)
for n in range(X):
    a=b=0; m=n; p=1
    while m:
        d=m%4; a+=(d&1)*p; b+=(d&2)*p; m//=4; p*=4
    assert a in S01 and b in S02 and a+b==n
print("exact basis on [0,4^10): OK; |A cap [0,4^10)| =",len(A))
lo=hi=None
for x in range(4,X,997):
    r=bisect.bisect_right(A,x)/math.sqrt(x); lo=r if lo is None else min(lo,r); hi=r if hi is None else max(hi,r)
print("B(x)/sqrt(x) range on sampled x in [4,4^10):",round(lo,4),round(hi,4))
# (2)
def B(Aset,x): return sum(1 for a in Aset if a<=x)
for x in [10,100,1000,10000,100000]:
    b=B(A,x); assert b*(b+1)//2>=x+1
for t in range(2000):
    x=random.randint(5,300); cur={0}; 
    # random greedy basis: add random elements until A+A covers [0,x]
    cand=list(range(1,x+1)); random.shuffle(cand)
    def covered(S): 
        ss={a+b for a in S for b in S}; return all(n in ss for n in range(x+1))
    for c_ in cand:
        cur.add(c_)
        if len(cur)%3==0 and covered(cur): break
    if not covered(cur): cur=set(range(x+1))
    b=B(cur,x); assert b*(b+1)//2>=x+1
print("pairing bound B(x)(B(x)+1)/2 >= x+1: OK on base-4 basis and 2000 random bases")
# (3)
XX=200000
r=lambda n:n//2+1
N=[0]; j=1
F=[]
while True:
    Nj=next(n for n in range(N[-1],XX) if all(r(m)>j for m in range(n,n+1)))  # r increasing, so first n with r(n)>j
    fj=max(Nj,(F[-1]+1) if F else 0)
    if fj>=XX: break
    F.append(fj); N.append(Nj); j+=1
    if len(F)>500: break
Fs=set(F); AF=[a for a in range(XX) if a not in Fs]; AFs=set(AF)
bad=[n for n in range(2*F[0] if F else 0, XX) if not any((n-a) in AFs for a in AF if a<=n//2)][:5]
print("thinning: |F| =",len(F),"removed (first",F[:6],"...); A\\F fails at",bad if bad else "no n in [2 f_1, 2e5)")
