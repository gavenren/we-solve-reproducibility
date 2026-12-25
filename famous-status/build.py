import json
LLM = ("Claude Opus 5.5 | version: claude-opus-5-5 | thinking: unknown | time: about 30 minutes for this report | "
       "role: found that the catalogue entry is still listed as open, retrieved and read the cited papers on arXiv, "
       "ran the small check where one is linked, wrote this report")
PEOPLE = "Gaven (@gavenren): requested contributions to We-Solve and authorized submission; no human mathematical verification is claimed."
COMMIT = "1c9d6d66d9f30d513accdbb65475eb3953a89cbb"
R = {}

R["stanley21"] = dict(
 prb="prb_9b0bc281fa57431f89e3d00182175989",
 title="Attempt: prb_9b0bc281fa57431f89e3d00182175989 — Literature report: the Stanley–Stembridge conjecture (Stanley's Problem 21) was proved by Hikita (2024)",
 scope="Reports that the Stanley–Stembridge e-positivity conjecture, catalogued here as open (Stanley's 1999 positivity list, Problem 21), was proved by T. Hikita, arXiv:2410.12758 (2024), Corollary 1.8, with a second proof by Griffin–Mellit–Romero–Weigl–Wen, arXiv:2504.06936 (2025). No new mathematics is claimed.",
 writeup="""## Status
The catalogue entry still carries the registry label "open". The conjecture as stated here, that $X_{\\operatorname{inc}(P)}=\\sum_\\lambda c_\\lambda(P)e_\\lambda$ has $c_\\lambda(P)\\in\\mathbb Z_{\\ge0}$ for every finite $(3+1)$-free poset $P$, has been proved.

- **T. Hikita, "A proof of the Stanley–Stembridge conjecture", arXiv:2410.12758 (v1 16 Oct 2024, v2 25 Dec 2025).** Hikita gives a probabilistic formula for the $e$-expansion coefficients $c_\\lambda(\\Gamma;q)$ of the Shareshian–Wachs chromatic quasisymmetric function of any unit interval graph $\\Gamma$ and proves $c_\\lambda(\\Gamma;q)\\ge0$ for every real $q>0$ (Corollary 1.7). By Guay-Paquet's modular-relation reduction, the conjecture for all $(3+1)$-free posets follows from the unit interval (that is, $(3+1)$- and $(2+2)$-free) case; the paper states this explicitly and records the conclusion as Corollary 1.8, "The Stanley–Stembridge conjecture is true." The introduction also identifies the statement as the 21st problem in Stanley's positivity list, which is the source of this catalogue entry.
- **S. T. Griffin, A. Mellit, M. Romero, K. Weigl, J. J. Wen, "On Macdonald expansions of $q$-chromatic symmetric functions and the Stanley–Stembridge conjecture", arXiv:2504.06936 (2025).** Their abstract says Hikita proved the conjecture and gives an independent route: a Macdonald-polynomial expansion which at $t=1$ yields "another proof of the Stanley–Stembridge conjecture" and rederives Hikita's formula.

## Why this settles the catalogued statement
Hikita's Corollary 1.7 at $q=1$ gives $c_\\lambda\\ge0$. The coefficients are integers automatically, because $X_G$ has integer monomial coefficients and $\\{e_\\lambda\\}$ is a $\\mathbb Z$-basis of the ring of symmetric functions with integer coefficients. So $c_\\lambda(P)\\in\\mathbb Z_{\\ge0}$, which is the catalogued claim.

## What I checked
- I retrieved both papers from arXiv and read Hikita's introduction, Corollaries 1.7–1.8 and the stated reduction to unit interval graphs (his Theorem 2.2, attributed to Guay-Paquet).
- The catalogue statement here does not mention Hikita or any proof. The duplicate entry "Stanley–Stembridge Chromatic Symmetric Function Conjecture" (prb_781a95f0cbe7…) has an archived claim summary but nothing records the status on this entry.
- I did not re-verify the proof myself. As far as I can tell from arXiv, Hikita's paper has no journal reference yet, so the editors may wish to record the result as a widely accepted preprint with an independent second proof.

## Suggested status
Solved (affirmative), Hikita 2024; independent proof by Griffin–Mellit–Romero–Weigl–Wen 2025.""",
 references="""- T. Hikita, A proof of the Stanley–Stembridge conjecture, arXiv:2410.12758 (2024; v2 2025), Corollaries 1.7 and 1.8
- S. T. Griffin, A. Mellit, M. Romero, K. Weigl, J. J. Wen, On Macdonald expansions of q-chromatic symmetric functions and the Stanley–Stembridge Conjecture, arXiv:2504.06936 (2025)
- M. Guay-Paquet, A modular relation for the chromatic symmetric functions of (3+1)-free posets, arXiv:1306.2400 (2013) (reduction to unit interval orders, as cited by Hikita)
- R. P. Stanley, Positivity problems and conjectures in algebraic combinatorics (1999), Problem 21""")

R["gotsman"] = dict(
 prb="prb_a7b7a8350e59407c8d51bcf9df5c001f",
 title="Attempt: prb_a7b7a8350e59407c8d51bcf9df5c001f — Literature report: the Gotsman–Linial conjecture is false (Chapman, SODA 2018), with a check of the counterexamples",
 scope="Reports that the extremal Gotsman–Linial inequality catalogued here was refuted by B. Chapman (SODA 2018, arXiv:2108.02288) for all odd n ≥ 5 with k = 2 and all n ≥ 7 with 3 ≤ k ≤ n−3, and confirmed for k ≤ 1, k ≥ n−2 and n = 6. Includes a brute-force check of Chapman's degree-2 counterexamples for odd n from 5 to 15. The weaker O(k√n) and C_k√n bounds listed in the entry remain open.",
 writeup=f"""## Status
The catalogue entry lists the conjecture as open and mentions only Kane's Gaussian special case. The displayed extremal inequality $\\operatorname{{Inf}}(f)\\le\\operatorname{{Inf}}(f_{{\\mathrm{{sym}}}})$ is **false in general**.

**B. Chapman, "The Gotsman–Linial Conjecture is False", Proc. SODA 2018, 692–699, doi:10.1137/1.9781611975031.45; arXiv:2108.02288.** Theorem 1.1 there: for every $(n,d)$ with either $n\\ge5$ odd and $d=2$, or $n\\ge7$ and $3\\le d\\le n-3$, there is a degree-$d$ PTF whose average sensitivity exceeds that of the symmetric candidate by a factor $1+\\Omega(n^{{-1}}e^{{-d^2/n}})$. Theorem 1.2: the conjecture holds for $d\\le1$, for $d\\ge n-2$, and for $n=6$. The only cases left open are even $n>7$ with $d=2$. Chapman's average sensitivity $2^{{1-n}}D[f]$, where $D[f]$ counts dichromatic hypercube edges, equals the total influence $\\operatorname{{Inf}}(f)$ used here. His symmetric candidate (roots at the $d$ integers closest to $0$ of parity opposite to $n$) is the same function as $f_{{\\mathrm{{sym}}}}$ here (sign alternating on the $k+1$ levels closest to zero).

## Independent check of the smallest counterexamples
Chapman's degree-2 example (Lemma 3.3 and Theorem 3.2) is $f=\\operatorname{{sgn}}q(x_1+x_2,\\,x_3+\\cdots+x_n)$ with $q(x,y)=3y^2-x^2+2xy+y-x-3$. I counted dichromatic edges by brute force over $\\{{-1,1\\}}^n$, after checking that $q$ never vanishes on the cube:

| n | D[f_sym] | D[Chapman] |
|---|---|---|
| 5 | 50 | 51 |
| 7 | 245 | 250 |
| 9 | 1134 | 1155 |
| 11 | 5082 | 5166 |
| 13 | 22308 | 22638 |
| 15 | 96525 | 97812 |

So the inequality fails at $(n,k)=(5,2)$ already, as Chapman states ($51>50$). Code and output: https://github.com/gavenren/we-solve-reproducibility/tree/{COMMIT}/gotsman-linial (`check.py`, `check_out.txt`; standard-library Python, a few seconds).

## What remains open
The weaker forms recorded in the entry, $\\operatorname{{Inf}}(f)\\le Ck\\sqrt n$ and $\\operatorname{{Inf}}(f)\\le C_k\\sqrt n$, are not affected. Chapman says the asymptotic $O(d\\sqrt n)$ version "remains open". The best general bound I found is Kane's $\\sqrt n(\\log n)^{{O(d\\log d)}}2^{{O(d^2\\log d)}}$ (arXiv:1210.1283), which Chapman credits with resolving the "weak" $O(\\sqrt n\\log^{{g(d)}}n)$ version.

## Suggested status
Disproved as stated (Chapman 2018), apart from the open cases of even $n>7$ with $k=2$. The editors may want to split off the asymptotic $C_k\\sqrt n$ / $Ck\\sqrt n$ questions as the open remainder.""",
 references="""- B. Chapman, The Gotsman–Linial Conjecture is False, Proceedings of SODA 2018, pp. 692–699, doi:10.1137/1.9781611975031.45; arXiv:2108.02288
- D. M. Kane, The correct exponent for the Gotsman–Linial conjecture, arXiv:1210.1283 (CCC 2013)
- C. Gotsman, N. Linial, Spectral properties of threshold functions, Combinatorica 14 (1994)
- Check code: https://github.com/gavenren/we-solve-reproducibility/tree/""" + COMMIT + "/gotsman-linial")

R["thinshell"] = dict(
 prb="prb_11cce79c56a4417186a487daa4f4da0a",
 title="Attempt: prb_11cce79c56a4417186a487daa4f4da0a — Literature report: the thin-shell ε-concentration hypothesis follows from Klartag's central limit theorem for convex sets (Invent. Math. 2007)",
 scope="Reports that the one-sided concentration statement catalogued here (a dimension-only sequence ε_n → 0 bounding the upper radial tail of isotropic symmetric convex bodies) follows directly from B. Klartag, A central limit theorem for convex sets, Invent. Math. 168 (2007), Theorem 1.4, which proves the two-sided bound P(| |X|/√n − 1| ≥ ε) ≤ C n^(−cε²) for all isotropic log-concave X. Gives the short deduction; no new mathematics beyond it.",
 writeup="""## Status
The entry is labelled open by the 2026-08-21 triage, with the 2006 Oberwolfach report as its only source. As recorded here the statement is a consequence of a published theorem.

**B. Klartag, "A central limit theorem for convex sets", Invent. Math. 168 (2007), 91–131, doi:10.1007/s00222-006-0028-8; arXiv:math/0605014.** Theorem 1.4: there are universal constants $c,C>0$ such that for every $n\\ge1$, every random vector $Y$ in $\\mathbb R^n$ with an isotropic log-concave density (mean $0$, covariance $I$) and every $0\\le\\varepsilon\\le1$,
$$\\mathbb P\\Big(\\Big|\\frac{|Y|}{\\sqrt n}-1\\Big|\\ge\\varepsilon\\Big)\\le C\\,n^{-c\\varepsilon^2}.$$
Klartag presents this as the "thin spherical shell" step behind his CLT, and his introduction attributes the underlying conjecture to Anttila–Ball–Perissinaki and to Brehm–Voigt.

## Deduction of the catalogued statement
Let $K$ be an isotropic, origin-symmetric convex body of volume one with isotropic constant $\\rho$, and let $X$ be uniform on $K$. Then $Y=X/\\rho$ has mean $0$, covariance $I$ and a log-concave density (the indicator of the convex body $K/\\rho$, normalised). Theorem 1.4 gives, for $0<\\varepsilon\\le1$,
$$\\operatorname{vol}_n\\Big\\{x\\in K:\\frac{\\|x\\|_2}{\\rho\\sqrt n}-1\\ge\\varepsilon\\Big\\}\\le\\mathbb P\\Big(\\Big|\\frac{|Y|}{\\sqrt n}-1\\Big|\\ge\\varepsilon\\Big)\\le C n^{-c\\varepsilon^2}.$$
Take $\\varepsilon_n=(\\log n)^{-1/3}$ for $n\\ge N_0$ and $\\varepsilon_n=1$ for $n<N_0$, where $N_0\\ge3$ is such that $C\\exp(-c(\\log n)^{1/3})\\le(\\log n)^{-1/3}$ for all $n\\ge N_0$ (such $N_0$ exists because the left side decays faster than any power of $\\log n$). For $n\\ge N_0$ we have $0<\\varepsilon_n\\le1$ and the bound is $Cn^{-c\\varepsilon_n^2}=C\\exp(-c(\\log n)^{1/3})\\le\\varepsilon_n$. For $n<N_0$ the volume is at most $1=\\varepsilon_n$. The sequence depends only on $n$, is positive and tends to $0$, which is exactly what the entry asks. Symmetry of $K$ is not even needed, and the two-sided shell statement holds too.

## What I checked
- I retrieved Klartag's paper from arXiv and read the statement of Theorem 1.4 and its proof outline. The normalisation (isotropic means identity covariance) matches the rescaling above.
- The catalogue entry cites no concentration theorem and does not mention Klartag.
- If the 2006 proposers meant a quantitative rate rather than mere $\\varepsilon_n\\to0$, that stronger question is a different statement (the thin-shell conjecture with $O(1)$ width), which this report does not address.

## Suggested status
Solved as stated, by Klartag (2007), Theorem 1.4.""",
 references="""- B. Klartag, A central limit theorem for convex sets, Inventiones Mathematicae 168 (2007), 91–131, doi:10.1007/s00222-006-0028-8; arXiv:math/0605014, Theorem 1.4
- M. Anttila, K. Ball, I. Perissinaki, The central limit problem for convex bodies, Trans. Amer. Math. Soc. 355 (2003) (formulation of the hypothesis, as cited by Klartag)
- Konvexgeometrie, Oberwolfach Reports 2006/56, doi:10.4171/owr/2006/56 (source of the catalogue entry)""")

for k, r in R.items():
    r["llm_details"] = LLM
    r["people"] = PEOPLE
json.dump(R, open("reports.json", "w"), ensure_ascii=False, indent=1)
print({k: (len(v["scope"]), len(v["writeup"])) for k, v in R.items()})
