# Claw-free Schur-positivity (Stanley Problem 22): independent check of the counterexample

`counterexample.py` builds H. H is a 4-cycle a0a1a2a3 with triangles attached at a0 and a2 and pendant edges at a1 and a3. The script then takes G = L(H), the line graph of H (12 vertices, 22 edges), and checks that G has no induced claw.
It computes X_G in the Schur basis in two ways:
1. `schur.py` counts the monomial coefficients c_mu, which are ordered partitions of V into independent sets of sizes mu. It then inverts the Kostka matrix. As a sanity check, sum_lambda a_lambda f^lambda = 12!.
2. A Jacobi-Trudi expansion of <X_G, s_(3,3,3,3)>.

Both methods give [s_(3,3,3,3)] X_G = -64. This is the only negative coefficient (out.txt).
On the claw K_{1,3}, the same code gives s_31 - s_22 + 5 s_211 + 8 s_1111, which is the known value.
