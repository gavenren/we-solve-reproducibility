# Average singular value of square Gaussian matrices vs dimension

- `complex_exact.py D`: exact rational computation of alpha_C(d) = d^{-3/2} E Tr W^{1/2} for the
  Laguerre unitary ensemble (one-point density e^{-x} sum_{k<d} L_k(x)^2, Gamma(m+3/2) integrals).
  `out_complex.txt`: strictly decreasing for 1 <= d <= 80 (exact comparison), tending to 8/(3 pi).
- `real_mc.py D samples seed`: Monte Carlo estimate of alpha_R(d), d <= 10, 2*10^6 samples each
  (`out_real_mc.txt`). Every successive difference is positive and at least ~13 standard errors.
  Evidence only.
