# Hantzsche-Wendt group: standard presentation <x,y | x^-1 y^2 x y^2, y^-1 x^2 y x^2>
F:=FreeGroup("x","y");; x:=F.1;; y:=F.2;;
G:=F/[x^-1*y^2*x*y^2, y^-1*x^2*y*x^2];;
Print("H1(HW;Z) abelian invariants: ",AbelianInvariants(G),"\n");
# affine model: x = (diag(1,-1,-1), (1/2,1/2,0)), y = (diag(-1,1,-1), (0,1/2,1/2)) as 4x4 matrices acting on columns
AX:=[[1,0,0,1/2],[0,-1,0,1/2],[0,0,-1,0],[0,0,0,1]];; AY:=[[-1,0,0,0],[0,1,0,1/2],[0,0,-1,1/2],[0,0,0,1]];;
r1:=AX^-1*AY^2*AX*AY^2;; r2:=AY^-1*AX^2*AY*AX^2;;
Print("affine model satisfies relators: ",r1=IdentityMat(4) and r2=IdentityMat(4),"\n");
H:=Group(List([AX,AY],m->m{[1..3]}{[1..3]}));;
Print("holonomy group order: ",Size(H),"\n");
fix:=NullspaceMat(TransposedMat(Concatenation(List(GeneratorsOfGroup(H),h->TransposedMat(h-IdentityMat(3))))));;
Print("dimension of holonomy-fixed subspace of R^3: ",Length(fix),"\n");
QUIT;
