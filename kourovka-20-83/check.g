# Independent GAP check of the finite inputs in Henriksson, Zenodo 24906927 (Kourovka 20.83).
F := GF(11);; o := One(F);;
ra := [[1,4,6],[0,-1,0],[0,0,-1]]*o;; rb := [[0,1,0],[0,0,1],[1,0,0]]*o;;
Print("relations: ", [ra^2, rb^3, (ra*rb)^7, (ra^-1*rb^-1*ra*rb)^4] = List([1..4], i->ra^0), "\n");
L := Group(ra, rb);; Print("|L| = ", Size(L), " simple: ", IsSimple(L), "\n");
Print("traces on order-7 classes: ", Set(Filtered(List(ConjugacyClasses(L),Representative), x->Order(x)=7), x->Int(TraceMat(x))), "\n");
A := AutomorphismGroup(L);;
d := First(Elements(A), x -> Order(x)=2 and not IsInnerAutomorphism(x));;
da := Image(d, ra);; db := Image(d, rb);;
# rho o delta not equivalent to rho
m1 := GModuleByMats([ra,rb], F);; m2 := GModuleByMats([da,db], F);;
Print("rho o delta ~ rho: ", MTX.IsomorphismModules(m1, m2) <> fail, "\n");
blk := function(x, y) local z; z := NullMat(6,6,F); z{[1..3]}{[1..3]} := x; z{[4..6]}{[4..6]} := y; return z; end;;
I3 := IdentityMat(3, F);;
ha := blk(ra, da);; hb := blk(rb, db);; t1 := blk(3*I3, I3);; t2 := blk(I3, 3*I3);;
s := NullMat(6,6,F);; s{[1..3]}{[4..6]} := I3;; s{[4..6]}{[1..3]} := I3;;
Lh := Group(ha, hb);; LT1 := Group(ha, hb, t1);; LTT := Group(ha, hb, t1, t2);; M := Group(ha, hb, t1, t2, s);; K0 := Group(ha, hb, s);;
Print("orders Lh, LxT1, LxT1xT2, M, K0: ", List([Lh, LT1, LTT, M, K0], Size), "\n");
Print("s t1 s = t2: ", s*t1*s = t2, "; s normalises LxT1: ", ForAll(GeneratorsOfGroup(LT1), g -> s*g*s in LT1), "\n");
Print("K0 = PGL(2,7): ", IdGroup(K0) = IdGroup(PGL(2,7)), "; K0 meet T1T2 trivial: ", Size(Intersection(K0, Group(t1,t2))) = 1, "\n");
P := SylowSubgroup(K0, 2);; Print("|P| = ", Size(P), "; P maximal in K0: ", P in List(MaximalSubgroupClassReps(K0), x->x) or ForAll(Difference(Elements(K0), Elements(P)), g -> Size(Group(Concatenation(GeneratorsOfGroup(P), [g]))) = Size(K0)), "\n");
H := Intersection(P, LT1);; Print("H = P meet LxT1 has order ", Size(H), ", equals P meet Lh: ", H = Intersection(P, Lh), "\n");
Print("H lies in a subgroup of Lh of order 24: ", ForAny(MaximalSubgroupClassReps(Lh), X -> Size(X) = 24 and ForAny(RightTransversal(Lh, X), g -> IsSubset(X^g, H))), "\n");
Print("centre of LxT1 = T1: ", Centre(LT1) = Group(t1), "; fixed space of t1 = V2: ", NullspaceMat(t1 - One(t1)) = IdentityMat(6,F){[4..6]} or Dimension(VectorSpace(F, NullspaceMat(t1-One(t1)))) = 3 and ForAll(NullspaceMat(t1-One(t1)), v -> IsZero(v{[1..3]})), "\n");
Print("|N_GL3(11)(rho(L))| = ", Size(Normalizer(GL(3,11), L)), " (10*168 = 1680 expected)\n");
QUIT;
