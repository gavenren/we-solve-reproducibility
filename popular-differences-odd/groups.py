# odd-order abelian groups Z/a x Z/b x Z/c with a|b|c, order <= N
import sys
N=int(sys.argv[1])
for c in range(1,N+1,2):
  for b in range(1,c+1,2):
    if c%b: continue
    for a in range(1,b+1,2):
      if b%a: continue
      if a*b*c<=N and a*b*c>1: print(a,b,c)
