"""Checks the indicator identity used in the proof of Theorem 1 of issue #935 on all 16 states."""
import itertools
ok=True
for a,p,q,z in itertools.product([0,1],repeat=4):
    X=abs(a-z); H=X*p*q; S=(1-a)*z*p*(1-q)+(1-z)*a*q*(1-p)
    ok &= X==(a-z)*(p-q)+2*S+H+X*(1-p)*(1-q)
    # (a-z)(p-q) = ap+zq-aq-zp ; X(1-p)(1-q) <= (1-p)(1-q)
    ok &= X*(1-p)*(1-q) <= (1-p)*(1-q)
print("identity X=(a-z)(p-q)+2S+H+X(1-p)(1-q) on all 16 states:", ok)
