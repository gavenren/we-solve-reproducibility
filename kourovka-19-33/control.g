# Negative control: drop the hypothesis p | chi(1). Then the trivial character
# (one linear constituent) must be flagged, showing the test can fail.
G := PSL(2,7); G := Image(IsomorphismPermGroup(G));
for p in [2,3,7] do
  P := SylowSubgroup(G, p); linP := Filtered(Irr(P), l -> l[1] = 1);
  Print("p=", p, " counts for all chi: ",
    List(Irr(G), chi -> [chi[1], Number(linP, l -> ScalarProduct(RestrictedClassFunction(chi, P), l) > 0)]), "\n");
od;
QUIT;
