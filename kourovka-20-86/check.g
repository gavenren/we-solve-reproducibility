# Kourovka 20.86 (Schmid) and Gheri's bound for G = PSU(5,4) = U5(4), p = 5.
p := 5;;
t := CharacterTable("U5(4)");;
ord := OrdersClassRepresentatives(t);; sz := SizesConjugacyClasses(t);;
Gp := Sum(Filtered([1..Length(ord)], i -> ord[i] = 1 or (IsPrimePowerInt(ord[i]) and SmallestRootInt(ord[i]) = p)), i -> sz[i]);;
G := SU(5,4);;
P := SylowSubgroup(G, p);;
N := Normalizer(G, P);;
np := Index(G, N);;
Pp := Size(P) / 5;;   # Sylow 5-subgroup of PSU = P/Z, Z = centre of order 5
Print("|PSU(5,4)| = ", Size(t), " = |SU|/5 ? ", Size(G)/5 = Size(t), "\n");
Print("|P| (in PSU) = ", Pp, ", n_5 = ", np, ", |G_5| = ", Gp, "\n");
f := Gp / Pp;; k := (np - 1) / p;; l := (f - 1) / (p - 1);;
Print("f = ", f, ", k = ", k, ", l = ", l, "\n");
Print("Frobenius integrality f in Z: ", IsInt(f), ", l in Z: ", IsInt(l), "\n");
Print("Schmid  l^p >= k^(p-1): ", l^p >= k^(p-1), "\n");
Print("Gheri   f^p >= n_p^(p-1): ", f^p >= np^(p-1), "\n");
QUIT;
