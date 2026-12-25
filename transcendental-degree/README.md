# Bell–Diller–Jonsson transcendental dynamical degree: numerical check

`degrees.py a b N M` computes deg(f^n), n <= N, for the map f = g∘h of P^2 from
J. P. Bell, J. Diller, M. Jonsson, "A transcendental dynamical degree" (arXiv:1907.00675), with
h(y1,y2) = (y1^a y2^b, y1^-b y2^a) and g the explicit birational involution from their paper.
Degrees are computed by restricting f^n to a random line over F_p (p = 2^31-1) and removing common factors,
done twice with different lines. The degrees d_j of the monomial map h^j are computed exactly, and checked
against the line method for j <= M. The script then solves BDJ's equation sum_j d_j lambda^-j = 1.

For (a,b) = (2,1) ((2+i)^n is never real): deg f^n = 8, 54, 352, 2290, 14876, 96858, 630336 (n <= 7).
The successive ratios approach 6.5076, and the root of BDJ's equation is lambda = 6.507637.
This is a numerical consistency check only; transcendence is BDJ's theorem.
Requires python-flint. Apache-2.0.
