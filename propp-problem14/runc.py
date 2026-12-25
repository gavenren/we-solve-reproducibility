from az import aztec; from kdc import count_c; import sys
w=int(sys.argv[1]); N=int(sys.argv[2])
with open(f'data/kvals_w{w}.txt','w') as f:
    for x in range(N): f.write(f'{x} {count_c(aztec(x+w)-aztec(x))}\n')
