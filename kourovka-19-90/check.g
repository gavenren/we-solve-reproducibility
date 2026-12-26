# Kourovka 19.90(b) / 14.43: check Li-Nasybullov-Gong (arXiv:2612.14315) groups G_n(T) <= GL_3(R_n),
# R_n = F_2[x_1..x_n]/(x_i^2).  R_n is realised by its regular representation (2^n x 2^n over GF(2)),
# so G_n(T) is a group of (3*2^n)x(3*2^n) matrices over GF(2).
SizeScreen([250,]);
Eij := function(i,j) local M; M := NullMat(3,3,GF(2)); M[i][j] := One(GF(2)); return M; end;
ee := Eij(1,2)+Eij(2,3); ff := Eij(2,1)+Eij(3,2); hh := Eij(1,1)+Eij(3,3); uu := Eij(1,3); vv := Eij(3,1);
Lb := [ee,ff,hh,uu,vv]; Nb := [hh+ee+uu, hh+ff+vv]; Mb := [uu,hh,vv];
XS := function(n, S)   # regular representation of the monomial x_S on R_n (basis: subsets as bitmasks)
  local d, M, P, s;
  d := 2^n; M := NullMat(d,d,GF(2)); s := Sum(List(S, i -> 2^(i-1)));
  for P in [0..d-1] do
    if ForAll(S, i -> QuoInt(P,2^(i-1)) mod 2 = 0) then M[P+s+1][P+1] := One(GF(2)); fi;
  od;
  return M;
end;
Gn := function(n, T)
  local gens, S, X, d;
  d := 2^n; gens := [];
  for S in Combinations([1..n]) do if S <> [] then
    for X in T do Add(gens, IdentityMat(3*d,GF(2)) + KroneckerProduct(X, XS(n,S))); od;
  fi; od;
  return Group(gens);
end;
for n in [1..2] do
  GGL := Gn(n,Lb); GGN := Gn(n,Nb); GGM := Gn(n,Mb);
  iso := IsomorphismPcGroup(GGL);
  P := Image(iso); PN := Image(iso, GGN); PM := Image(iso, GGM);
  Print("n=",n," |G(L)|=2^",Log(Size(P),2)," (paper 2^",(2^n-1)*5,")",
        " |G(N)|=2^",Log(Size(PN),2)," |G(M)|=2^",Log(Size(PM),2),
        " G(N)∩G(M)=1: ",Size(Intersection(PN,PM))=1,
        " |G(N)||G(M)|=|G(L)|: ",Size(PN)*Size(PM)=Size(P),
        " G(N) abelian: ",IsAbelian(PN),
        " class G(M)=",NilpotencyClassOfGroup(PM),
        " derived length G(L)=",DerivedLength(P),"\n");
od;
# Skew brace of Lemma 4 (Smoktunowicz-Vendramin) on G_2(L) = B C with B = G_2(N), C = G_2(M):
# (b1 c1) + (b2 c2) = b1 c1 b2 c2,  (b1 c1) * (b2 c2) = b1 b2 c2 c1.  Check the brace identity
# a*(b+c) = (a*b) - a + (a*c) on random triples, and that (A,*) = B x C is nilpotent of class 2.
n := 2; GGL := Gn(n,Lb); iso := IsomorphismPcGroup(GGL); P := Image(iso);
B := Image(iso, Gn(n,Nb)); C := Image(iso, Gn(n,Mb));
split := function(g) local b, c; for b in B do c := b^-1*g; if c in C then return [b,c]; fi; od; return fail; end;
add := function(x,y) return x*y; end;
mul := function(x,y) local X, Y; X := split(x); Y := split(y); return X[1]*Y[1]*Y[2]*X[2]; end;
ok := true;
for i in [1..300] do
  a := Random(P); b := Random(P); c := Random(P);
  if mul(a, add(b,c)) <> add(add(mul(a,b), a^-1), mul(a,c)) then ok := false; fi;
od;
Print("n=2 brace identity on 300 random triples: ", ok, "; split exists for 300 random g: ",
      ForAll([1..300], i -> split(Random(P)) <> fail), "; (A,*) = B x C class ",
      NilpotencyClassOfGroup(DirectProduct(B,C)), "\n");
QUIT;
