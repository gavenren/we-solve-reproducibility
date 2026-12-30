# k501 (billiard P) and k502 (outer P'), odd N, winding one.  Exact Laurent data at the only pole class u0 = alpha (mod <delta/2, 2iK'>),
# alpha = iK'+K-delta/2, and at the sn-pole class; see README.md for the argument.
import sys; sys.path.insert(0,'.')
sys.argv=[sys.argv[0],'',sys.argv[1] if len(sys.argv)>1 else '10']
exec(open('k50x_generic.py').read())
inv=lambda x: A.w(1)/x
def report(label,o,rho2):
    r={n:coef(o[n],-1) for n in o}; r2={n:coef(o[n],-2) for n in o}
    assert all(coef(o[n],m).iszero() for n in o for m in range(-8,-1)), "pole of order >= 2"
    lead=rho2*(r['AO']*r['sw']*fr(1,2)+r['Lx']*r['Lx']*fr(1,8))+rho2*rho2*r['Ly']*r['Ly']*fr(1,8)
    print('  %s: all simple poles; residues nonzero:'%label,{n:not r[n].iszero() for n in r},' e^-2 coeff of G:', 'ZERO' if lead.iszero() else lead)
# ---------- k501: billiard P, X = d/c, Y = kp/c (family A: true y = i kp Yh * Y ... rho = i kp Y)
X,Y=d/c,A.w(1)/c          # Y here multiplies Yh; rho = i*kp*(kp/c)/... -> put kp/c = kp*Y with Y=1/c
rho2=(-1)*kp2*kp2
print('k501 at u0 = alpha + eps: points at alpha + j delta = iK'"'"'+K+(2j-1) delta/2, j=-1..2')
pts={j:point('A',2*j-1,X,Y) for j in (-1,0,1,2)}
report('k501 alpha',analyse('k501 alpha',pts,rho2,[0,1]),rho2)
print('k501 at u0 = iK'"'"' + eps (sn pole of P_0):')
rho2P=(-1)*kp2
pts={j:point('P',2*j,X,Y) for j in (-2,-1,0,1,2)}
# family P: cn = i*Yh, true y = (kp/c) cn = i*(kp/c)*Yh -> rho^2 = -kp^2/c^2 with Y=1 in point()
o=analyse('k501 snpole',pts,rho2P,[-1,0,1])
# ---------- k502: outer P', vertices at v_j = u_j + delta/2 on ellipse (d^2/c^2, kp/c^2)
X2=d*d/(c*c); 
rho2o=(-1)*kp2*kp2
print('k502 at u0 = alpha + eps: v_j = iK'"'"'+K + j delta, j=-2..2 (isotropic sides (-1,0),(0,1))')
pts={j:point('A',2*j,X2,inv(c*c)) for j in (-2,-1,0,1,2)}
report('k502 alpha',analyse('k502 alpha',pts,rho2o,[-1,0,1]),rho2o)
print('k502 at u0 = alpha + eps, far terms: coincident (degenerate) side v = alpha, alpha+delta  (index (N-1)/2, up to the sign of 2K)')
pts={j:point('A',2*j-1,X2,inv(c*c)) for j in (-1,0,1,2)}
o=analyse('k502 coinc',pts,rho2o,[0,1])
print('k502 at the sn-pole class: v_0 = iK'"'"' + eps')
rho2oP=(-1)*kp2
pts={j:point('P',2*j,X2,inv(c*c)) for j in (-2,-1,0,1,2)}
o=analyse('k502 snpole',pts,rho2oP,[-1,0,1])
