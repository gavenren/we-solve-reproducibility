# BIOCAT-68-A2 independent checks

Independent re-implementation, written from the manuscript text only, of the BIOCAT-68-A2 analyses (perseusabbot, source snapshot 94eaed9).

Inputs:
- The Brooks 2015 tables, fetched directly from mikemc/metacal at f56792d (inst/extdata). The SHA-256 hashes equal those bundled in the submission.
- The submission's own `results/extension/fits.json` and `bootstrap_refits.json`, used only as parameter values. Every likelihood, interval and score here is computed by this code.

Scripts (argument 1 = data dir containing brooks2015-*.csv; ext/sim/env also take the extension results dir):
- orig.py: original one-control KL-Chernoff intervals and the section 2 diagnostics.
- ext.py: DM/multinomial likelihoods and the section 4 two-stage intervals at the reported fits; held-out containment, width and log probability. Also 6 random-start DM refits of fold 0.
- misc.py: the 2 tanh(R/4) drift bound and the subset L1-radius formula, checked against an LP.
- sim.py: a small known-parameter DM coverage simulation (400 draws per composition).
- env.py: the bootstrap envelope recomputed from all 500 bootstrap parameter vectors.

Output as captured is in out.txt.
