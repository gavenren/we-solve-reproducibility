# T(n,m): domino tilings of the 2n x 2n square (rows i, columns j, row 0 at the bottom)
# with the m horizontal dominoes {(k,k),(k,k+1)}, k = 0..m-1, removed (Propp's "intrusion" of length m).
# Usage: python3 intr3.py a b   -> data/intr_a_b.json with T(n,m) for a <= n < b, 0 <= m <= n+2.
from kdc import count_c
import sys, json
def region(n,m):
    S={(i,j) for i in range(2*n) for j in range(2*n)}
    for k in range(m): S-={(k,k),(k,k+1)}
    return S
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); out={}
    for n in range(a,b):
        for m in range(0,min(n+3,2*n)):
            out[f'{n},{m}']=str(count_c(region(n,m)))
        print(n,flush=True)
    json.dump(out,open(f'data/intr_{a}_{b}.json','w'))
