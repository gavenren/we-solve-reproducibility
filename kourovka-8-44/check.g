# Kourovka 8.44 (Mennicke groups G_p). Checks: |G_p| for p = 5, 13, 17; the same orders for
# PSL(2,Z[i])/Q_I from Fine's presentation of PSL(2,Z[i]); 2|G_p| = 24 * (octahedra in Goerner's Table 1).
Gp := function(p, r) local F, a, b; F := FreeGroup("a","b"); a := F.1; b := F.2;
  return F / [a^2, b^p, (a*b)^3, (b^r*a*b^(-2*r)*a)^2]; end;;
# Fine: PSL(2,Z[i]) = < a,l,t,u | a^2, l^2, (al)^2, (tl)^2, (ul)^2, (at)^3, (ual)^3, [t,u] >
LQ := function(p, r) local F, a, l, t, u; F := FreeGroup("a","l","t","u"); a := F.1; l := F.2; t := F.3; u := F.4;
  return F / [a^2, l^2, (a*l)^2, (t*l)^2, (u*l)^2, (a*t)^3, (u*a*l)^3, Comm(t,u), t^p, t^r*u]; end;;
for pr in [[5,2],[13,5],[17,4]] do
  p := pr[1];; r := pr[2];;
  g := Size(Gp(p, r));; h := Size(LQ(p, r));;
  Print("p=", p, " r=", r, ": |G_p| = ", g, ", |PSL2(Z[i])/Q_I| = ", h, ", |PSL(2,p)| = ", Size(PSL(2,p)), "\n");
od;
# p = 29: the kernel N of G_29 -> PSL(2,29), a -> S, b -> T, has infinite abelianization, so G_29 is infinite.
S2 := SL(2,29);; nat := NaturalHomomorphismByNormalSubgroup(S2, Centre(S2));; P := Image(nat);;
G := Gp(29, 12);;
hom := GroupHomomorphismByImages(G, P, GeneratorsOfGroup(G), [Image(nat, [[0,-1],[1,0]]*Z(29)^0), Image(nat, [[1,1],[0,1]]*Z(29)^0)]);;
Print("p=29: well-defined: ", hom <> fail, ", onto: ", Size(Image(hom)) = Size(P), "\n");
N := Kernel(hom);; Print("index ", Index(G, N), "; abelian invariants of N: number of Z factors = ", Number(AbelianInvariants(N), x -> x = 0), "\n");
QUIT;
