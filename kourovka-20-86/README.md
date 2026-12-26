Kourovka 20.86 (Schmid): is l^p >= k^(p-1) for all finite G, p with n_p = 1+kp > 1, where |G_p|/|P| = 1+l(p-1)?
check.g (GAP 4.12 + CTblLib): G = PSU(5,4), p = 5. |G_5| from the ATLAS table "U5(4)"; n_5 from Normalizer(SU(5,4), Sylow)
(the centre of SU(5,4) has order 5 and lies in every Sylow 5-subgroup, so n_5(SU) = n_5(PSU)).
Result (output.txt): n_5 = 21377581056 (k = 4275516211), |G_5| = 91791130625, f = 146865809 (l = 36716452);
l^5 < k^4 (log10 ratio -0.70) and f^5 < n_5^4 (Gheri's bound, log10 ratio -0.49). Runtime ~95 s.
