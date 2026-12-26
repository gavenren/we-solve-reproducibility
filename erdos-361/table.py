# Recompute Remark 1.4 / Table 1 and Corollary 1.2 of arXiv:2612.28414 from the formula (1.1)-(1.2).
from fractions import Fraction as Fr
from collections import Counter
ns={}; exec(open('check.py').read().split('cs=[')[0],ns)
G=ns['Gamma']
c=Fr(3,10); cnt=Counter(G(n,c) for n in range(1,421))
print('Gamma_n(3/10) over n=1..420:', sorted(((str(k),v) for k,v in cnt.items()), key=lambda t:-Fr(t[0])))
per=all(G(n,c)==G(n+420,c) for n in range(1,421)); print('period 420 holds on 1..420:',per)
print('S(3/10)=',ns['S'](Fr(3,10)),' S(1/4)=',ns['S'](Fr(1,4)),' P5(1/4)=',ns['P'](5,Fr(1,4)))
c=Fr(3,4)
print('c=3/4, 6|n, 4∤n:',set(str(G(n,c)) for n in range(6,2000,6) if n%4),'; 6|n, 4|n:',set(str(G(n,c)) for n in range(12,2000,12)))
