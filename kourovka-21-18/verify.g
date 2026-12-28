# Verify the S4 exact factorization G = A1*A2*A3 (GAP's own multiplication) and |A2| does not divide |<A2>|.
# Points 1..4 (the Python search used 0..3; a tuple w means i -> w[i]).
P := function(l) return PermList(List(l, x -> x + 1)); end;
G := SymmetricGroup(4);
A1 := List([[0,1,2,3],[1,0,3,2]], P);
A2 := List([[0,1,2,3],[0,1,3,2],[0,2,1,3],[0,2,3,1]], P);
A3 := List([[0,1,2,3],[2,1,0,3],[2,1,3,0]], P);
for order in [[A1,A2,A3],[A3,A2,A1]] do
  prods := Concatenation(List(order[1], a -> Concatenation(List(order[2], b -> List(order[3], c -> a*b*c)))));
  Print("products: ", Length(prods), " distinct: ", Length(Set(prods)), " equals G: ", Set(prods) = AsSSortedList(G), "\n");
od;
H := Group(A2);
Print("|A1|,|A2|,|A3| = ", [Size(A1), Size(A2), Size(A3)], "; |<A2>| = ", Size(H), "; |A2| divides |<A2>|: ", Size(H) mod Size(A2) = 0, "\n");
Print("<A2> isomorphic to S3: ", IdGroup(H) = [6,1], "\n");
QUIT;
