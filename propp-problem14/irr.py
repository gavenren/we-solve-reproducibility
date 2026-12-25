import sympy as sp
U=sp.symbols('u')
for w in range(4,28,2):
    M=sp.sympify(open(f'data/M_w{w}.txt').read()); P=sp.Poly(M,U)
    fl=sp.factor_list(M)[1]; dec=sp.decompose(P.monic().as_expr())
    print(f'w={w}: deg_u {P.degree()}, irreducible over Q: {len(fl)==1 and fl[0][1]==1}, functional decomposition pieces: {len(dec)}')
