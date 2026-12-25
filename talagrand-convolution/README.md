# Talagrand's convolution conjecture (Boolean cube): sanity check

`check_pointmass.py` evaluates, exactly (mpmath, 40 digits), the tail
mu(T_rho f > eta) for the point-mass functions f = 2^n delta_z, for
rho in {0.1,...,0.97} and n up to 2000. It compares the tail with the bound
sqrt((1+rho)/(1-rho)) / (eta sqrt(log eta)) of Shaposhnikov, arXiv:2609.11290, Theorem 3.3.
The largest ratio found is 0.348 (out.txt), so the bound holds on this family.
This is only a sanity check of the constant, not a proof. The proof was checked by reading.
