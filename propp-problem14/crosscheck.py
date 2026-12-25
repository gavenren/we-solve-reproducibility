# Independent checks of the Kasteleyn/CRT counter (kdc.count_c):
# 1) agreement with a transfer-matrix (broken-profile) DP count, az.count, for small windows;
# 2) Aztec diamond 2^(n(n+1)/2) when the hole is empty (x=0);
# 3) Ciucu's example (arXiv:2508.06451, Fig. 1): AD_18 minus AD_3 has 2^87 3^2 11^2 101^2 131^2 6961^2 tilings.
from az import aztec, count
from kdc import count_c
bad=0; n=0
for w in range(1,11):
    for x in range(0,9 if w<=8 else 5):
        R=aztec(x+w)-aztec(x); a=count(R); b=count_c(R); n+=1
        if a!=b: bad+=1; print('MISMATCH',w,x,a,b)
print(f'DP vs Kasteleyn: {n} windows (1<=w<=10), mismatches: {bad}')
print('Aztec diamonds n=1..30 match 2^(n(n+1)/2):', all(count_c(aztec(k))==2**(k*(k+1)//2) for k in range(1,31)))
print('Ciucu AD18\\AD3:', count_c(aztec(18)-aztec(3))==2**87*3**2*11**2*101**2*131**2*6961**2)
