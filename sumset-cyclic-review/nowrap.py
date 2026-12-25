import sys
def roots_exist(B, q):
    # does some A subset Z_q have A+A == B (mod q)?  backtracking with A+A subset B
    Bs=set(B); H=[a for a in range(q) if (2*a)%q in Bs]
    target=set(B)
    def rec(i,A,S):
        if S==target: return True
        if i==len(H): return False
        h=H[i]
        new={(h+a)%q for a in A}|{(2*h)%q}
        if new<=Bs and rec(i+1,A+[h],S|new): return True
        return rec(i+1,A,S)
    return rec(0,[],set()) if B else True
def _unused(B):
    # integer roots: any root of B subset [0,M] with 0 in B lies in [0,M] (min B = 2 min A =0 → min A=0, then A subset B)
    return roots_exist(B, 2*max(B)+1+10**6) if False else roots_exist_int(B)
def roots_exist_int(B):
    Bs=set(B);H=[a for a in range(0,max(B)+1) if 2*a in Bs]
    def rec(i,A,S):
        if S==Bs: return True
        if i==len(H): return False
        h=H[i]; new={h+a for a in A}|{2*h}
        if new<=Bs and rec(i+1,A+[h],S|new): return True
        return rec(i+1,A,S)
    return rec(0,[],set())
Mmax=int(sys.argv[1]); tot=yes=0
for M in range(0,Mmax+1):
    q=2*M+3
    for mask in range(1<<max(M-1,0)) if M>0 else [0]:
        B=[0]+[i for i in range(1,M) if mask>>(i-1)&1]+([M] if M>0 else [])
        a=roots_exist_int(B); b=roots_exist(B,q); tot+=1; yes+=a
        if a!=b: print("MISMATCH",M,B,a,b); sys.exit(1)
    # also an even modulus / smaller modulus control to show oddness / size matter
print("checked",tot,"sets B with min 0 and max M<=%d; integer-root instances:"%Mmax,yes)
