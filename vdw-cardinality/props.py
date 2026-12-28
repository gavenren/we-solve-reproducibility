"""Check the record's minimal-witness properties for n=3 on the two 9-element witnesses found:
[0..8] and {0,2,4,5,6,7,8,10,12}: (a) not 2-colourable, (b) minimal (every 8-subset is 2-colourable),
(c) every v lies on two 3-APs meeting only in v, (d) at least 2^(n-1)=4 three-term APs."""
import itertools
def aps(S):
    s=set(S); return [(a,b,2*b-a) for a in S for b in S if b>a and 2*b-a in s]
def colourable(S):
    A=aps(S); S=list(S)
    for m in range(1<<len(S)):
        c={x:(m>>i)&1 for i,x in enumerate(S)}
        if not any(c[a]==c[b]==c[d] for a,b,d in A): return True
    return False
for S in ([0,1,2,3,4,5,6,7,8],[0,2,4,5,6,7,8,10,12]):
    A=aps(S)
    a=not colourable(S); b=all(colourable([x for x in S if x!=v]) for v in S)
    c=all(any(set(p)&set(q)=={v} for p in A for q in A if v in p and v in q and p!=q) for v in S)
    print(f"S={S}: #3-APs={len(A)}, non-2-colourable={a}, minimal={b}, two APs meeting only at v for all v={c}, >=4 APs={len(A)>=4}")
