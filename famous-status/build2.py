import json
LLM = ("Claude Opus 5.5 | version: claude-opus-5-5 | thinking: unknown | time: about 15 minutes per report | "
       "role: noticed the catalogue entry is still listed as open, read Kotschick's update (arXiv:1305.4623) and the other cited papers on arXiv, wrote this report")
PEOPLE = "Gaven (@gavenren): requested contributions to We-Solve and authorized submission; no human mathematical verification is claimed."
KOT = "D. Kotschick, Updates on Hirzebruch's 1954 problem list, arXiv:1305.4623 (2013)"
R = {}
R["hirz8"] = dict(prb="prb_440293f662c644109a209acf822a63b7",
 title="Attempt: prb_440293f662c644109a209acf822a63b7 — Literature report: Hirzebruch's problem on topologically invariant Hodge and Chern numbers was solved by Kotschick and Kotschick–Schreieder",
 scope="Reports that the question catalogued here as Hirzebruch Problem 8 (Problem 31 in Hirzebruch's 1954 numbering), which asks which linear combinations of Hodge and Chern numbers of smooth projective varieties are topological invariants, was completely solved by Kotschick (PNAS 2009, Adv. Math. 2012) for Chern numbers and by Kotschick–Schreieder (Compositio 2013, Theorem 4) for mixed combinations. The catalogue's own source records this. No new mathematics.",
 writeup=f"""## Status
The entry is labelled open, but its own cited source, {KOT}, Section 7, says the problem is completely solved. The question there is numbered Problem 31; the catalogue calls it Problem 8.

**Chern numbers (Kotschick 2009/2012).** A rational linear combination of Chern numbers is an oriented diffeomorphism invariant of smooth complex projective varieties if and only if it is a combination of the Euler number and the Pontryagin numbers. Without fixing orientation, in complex dimension $n\\ge3$ only multiples of the Euler number $c_n$ are diffeomorphism invariants. In dimension 2 both $c_1^2$ and $c_2$ are invariant. Except in dimension 2, the same holds for homeomorphism invariance. References: D. Kotschick, *Characteristic numbers of algebraic varieties*, PNAS 106 (2009), 10114–10115, and *Topologically invariant Chern numbers of projective varieties*, Adv. Math. 229 (2012), 1300–1312.

**Mixed Hodge and Chern numbers (Kotschick–Schreieder 2013, Theorem 4), as quoted by Kotschick.** A rational linear combination of Hodge and Chern numbers of smooth complex projective varieties is
1. an oriented homeomorphism or diffeomorphism invariant if and only if, after adding a suitable combination of the Hirzebruch–Riemann–Roch relations $\\chi(\\Omega^p)-\\mathrm{{Td}}_p$, it reduces to a linear combination of Betti and Pontryagin numbers;
2. an unoriented homeomorphism invariant in every dimension, or an unoriented diffeomorphism invariant in dimension $n\\ne2$, if and only if after the same adjustment it reduces to a linear combination of Betti numbers.

In particular individual Hodge numbers $h^{{p,q}}$ and Chern numbers other than $c_n$ (and $c_1^2$ for surfaces) are not topological invariants in general. This answers both parts of the catalogued question in the smooth projective setting the draft adopts, and for each of the four readings of "topological equivalence" the draft lists.

## What I checked
- I read Section 7 of Kotschick's update on arXiv, which states the two theorems above and the references.
- The catalogue statement does not mention these results and keeps the label open.
- I did not re-derive the constructions (diffeomorphic projective bundles over orientation-reversingly homeomorphic surfaces, and the Hodge and Chern–Hodge rings).

## Suggested status
Solved (Kotschick 2009/2012; Kotschick–Schreieder 2013).""",
 references=f"""- {KOT}, Section 7 (Problem 31)
- D. Kotschick, Characteristic numbers of algebraic varieties, Proc. Natl. Acad. Sci. USA 106 (2009), 10114–10115
- D. Kotschick, Topologically invariant Chern numbers of projective varieties, Adv. Math. 229 (2012), 1300–1312
- D. Kotschick, S. Schreieder, The Hodge ring of Kähler manifolds, Compositio Math. 149 (2013), 637–657, Theorem 4""")

R["hirz5"] = dict(prb="prb_65e6b8e9210d40ba81dbad8d3a979450",
 title="Attempt: prb_65e6b8e9210d40ba81dbad8d3a979450 — Literature report: the Kodaira–Spencer question (Hirzebruch Problem 20) has a negative answer: almost complex Hodge numbers depend on the metric (Holt–Zhang)",
 scope="Reports that the first question of the entry catalogued as Hirzebruch Problem 5 (Problem 20, Kodaira–Spencer, in Hirzebruch's numbering) was answered negatively by T. Holt and W. Zhang (arXiv:2001.10962, and arXiv:2010.12545 for almost Kähler metrics): the ∂̄-harmonic Hodge numbers of a fixed almost complex structure on the Kodaira–Thurston manifold change with the Hermitian metric. Also supplies the missing definition of h^{p,q}. The second question (a metric-free replacement) remains open, with proposals such as Cirici–Wilson.",
 writeup=f"""## The missing definition
The draft says the definition of $h^{{p,q}}$ "defined as above" is missing. In Hirzebruch's 1954 list, as quoted in {KOT}, Section 5, $M$ is a closed almost complex manifold with a Hermitian metric, $\\bar\\partial$ is the $(p,q+1)$-component of $d$, $\\square=\\bar\\partial^*\\bar\\partial+\\bar\\partial\\bar\\partial^*$, $H^{{p,q}}=\\ker\\square$ on $(p,q)$-forms, and $h^{{p,q}}=\\dim H^{{p,q}}$. On a compact manifold $\\square$ is elliptic, so these numbers are finite. That fills the gap noted in the draft. Kotschick (2013) wrote that there had been "no progress at all" on the problem.

## Answer to the first question: no
- **T. Holt, W. Zhang, "Harmonic forms on the Kodaira–Thurston manifold", arXiv:2001.10962.** For an almost complex structure with Hermitian metric on the Kodaira–Thurston manifold, they reduce the $\\bar\\partial$-harmonic equations to countably many linear ODE systems (via the Weil–Brezin transform). From their abstract: the almost complex $\\bar\\partial$-Hodge numbers can be arbitrarily large, and "Hodge numbers vary with different choices of Hermitian metrics. This answers a question of Kodaira and Spencer in Hirzebruch's 1954 problem list."
- **T. Holt, W. Zhang, "Almost Kähler Kodaira–Spencer problem", arXiv:2010.12545.** They show that $h^{{0,1}}$ varies even among almost Kähler metrics compatible with a fixed almost complex structure.

So the independence asked for in the first displayed question fails for $(p,q)=(0,1)$ on a closed almost complex 4-manifold.

## Second question
The second question asks for a replacement depending only on $J$ that agrees with Dolbeault numbers for integrable $J$. It is not settled by the above. One proposal is the Dolbeault cohomology for almost complex manifolds of J. Cirici and S. O. Wilson (arXiv:1809.01416). I did not check whether it meets every requirement of the question, so I make no claim there.

## What I checked
- I read the relevant section of Kotschick's update and the arXiv records and abstracts of both Holt–Zhang papers. I did not re-derive their ODE analysis.
- The catalogue statement does not mention Holt–Zhang.

## Suggested status
First part answered negatively (Holt–Zhang); second part open, with partial proposals.""",
 references=f"""- {KOT}, Section 5 (Problem 20)
- T. Holt, W. Zhang, Harmonic forms on the Kodaira–Thurston manifold, arXiv:2001.10962
- T. Holt, W. Zhang, Almost Kähler Kodaira–Spencer problem, arXiv:2010.12545
- J. Cirici, S. O. Wilson, Dolbeault cohomology for almost complex manifolds, arXiv:1809.01416""")

R["hirz3"] = dict(prb="prb_a66ac6b5c521464889e6c87148b27c5b",
 title="Attempt: prb_a66ac6b5c521464889e6c87148b27c5b — Literature report: RP^6 does not embed in R^8, and Chern's codimension bounds were improved (Hirzebruch Problem 11)",
 scope="Reports the status of the entry catalogued as Hirzebruch Problem 3 (Problem 11, Chern, in Hirzebruch's numbering): both explicit questions are answered. The bounds were improved, and RP^6 does not embed smoothly in R^8. As the catalogue's own source (Kotschick 2013) records, RP^n embeds in R^(2n−α(n)+1) (Epstein–Schwarzenberger, Steer, Berrick), RP^6 embeds in R^11, and whether it embeds in R^9 or R^10 is still open. No new mathematics.",
 writeup=f"""## Status
The entry asks (a) whether the Hopf and Chern lower bounds on the embedding codimension $d(n)$ of $\\mathbb P^n(\\mathbb R)$ can be improved, and (b) specifically whether $\\mathbb P^6(\\mathbb R)$ embeds smoothly in $\\mathbb R^8$. Its own cited source, {KOT}, Section 4, says both were "answered long ago". It refers to Hirzebruch's 1987 commentary in his *Gesammelte Abhandlungen*, p. 774:

- (a) Yes. The 1940s bounds can often be improved, and many non-embedding results followed (Kotschick points to D. M. Davis's table of embeddings and immersions of real projective spaces and to Davis, Bol. Soc. Mat. Mexicana 17 (2011)).
- (b) **No: $\\mathbb P^6(\\mathbb R)$ does not embed in $\\mathbb R^8$.** So $e(6)\\ge9$, in the draft's notation.

## Context and what remains
In the other direction, $\\mathbb P^n(\\mathbb R)$ embeds in $\\mathbb R^{{2n-\\alpha(n)+1}}$, where $\\alpha(n)$ is the number of ones in the binary expansion of $n$. This is due to Epstein–Schwarzenberger (Ann. Math. 76 (1962)), Steer (Proc. LMS 21 (1970)) for odd $n$, and Berrick (1980) for the remaining even cases. In particular $\\mathbb P^6(\\mathbb R)\\subset\\mathbb R^{{11}}$. Mahowald (1964) showed this dimension is not always minimal, the first case being $n=12$. Kotschick records that whether $\\mathbb P^6(\\mathbb R)$ embeds in $\\mathbb R^9$ or $\\mathbb R^{{10}}$ is unknown, so $9\\le e(6)\\le11$. Determining $e(n)$ for all $n$ remains open.

## What I checked
- I read Section 4 of Kotschick's update on arXiv. I did not locate the original non-embedding proof for $\\mathbb P^6\\subset\\mathbb R^8$ beyond Hirzebruch's commentary, which is what Kotschick cites.
- The catalogue statement does not record these answers.

## Suggested status
Both explicit questions answered (improvement: yes; $\\mathbb P^6(\\mathbb R)\\hookrightarrow\\mathbb R^8$: no). The editors may want to keep the general determination of $e(n)$, or the case $e(6)\\in\\{{9,10,11\\}}$, as the open remainder.""",
 references=f"""- {KOT}, Section 4 (Problem 11)
- F. Hirzebruch, Gesammelte Abhandlungen, Band I, Springer 1987, commentary p. 774 (as cited by Kotschick)
- D. B. A. Epstein, R. L. E. Schwarzenberger, Imbeddings of real projective spaces, Ann. of Math. 76 (1962), 180–184
- B. Steer, On the embedding of projective spaces in Euclidean space, Proc. London Math. Soc. 21 (1970), 489–501
- M. Mahowald, On obstruction theory in orientable fiber bundles, Trans. Amer. Math. Soc. 110 (1964), 315–349""")

R["hirz7"] = dict(prb="prb_838bf969fd654aa49a60e7652ffe8ac4",
 title="Attempt: prb_838bf969fd654aa49a60e7652ffe8ac4 — Literature report: the complex structures on smooth S^2×S^2 are exactly the even Hirzebruch surfaces (Hirzebruch Problem 25)",
 scope="Reports that, under the standard-smooth-structure reading adopted in the draft, the entry catalogued as Hirzebruch Problem 7 (Problem 25 in Hirzebruch's numbering) is solved: every compact complex surface diffeomorphic to S^2×S^2 is an even Hirzebruch surface F_{2k}. This combines Buchdahl–Lamari, Kodaira embedding, the Enriques–Kodaira classification and Friedman–Qin (Invent. Math. 1995), as summarised in the catalogue's own source (Kotschick 2013). The homeomorphism version is still open.",
 writeup=f"""## Status
The draft adopts "the usual interpretation that $M$ carries its standard product smooth structure" and classification up to biholomorphism. Under that reading the problem is solved. The cited source, {KOT}, Section 6, says: "If we fix the standard smooth structure on $S^2\\times S^2$, then the answer is that there are no other complex structures on it", other than the even Hirzebruch surfaces.

## The argument, as summarised by Kotschick
Let $X$ be a compact complex surface diffeomorphic to $S^2\\times S^2$.
1. $b_1=0$ is even, so $X$ is Kähler (Buchdahl, Ann. Inst. Fourier 49 (1999); Lamari, same volume), and projective by Kodaira embedding.
2. $c_1^2=8$, $c_2=4$, and the intersection form is even, so $X$ is minimal. By the Enriques–Kodaira classification, $X$ is either ruled (then a Hirzebruch surface, necessarily $F_{{2k}}$ because the form is even) or minimal of general type.
3. R. Friedman and Z. Qin (*On complex surfaces diffeomorphic to rational surfaces*, Invent. Math. 120 (1995), 81–117) proved that no surface of general type is diffeomorphic to a rational surface. This is easier with Seiberg–Witten theory (Friedman–Morgan 1997, Witten 1994).

Hence the biholomorphism classes are exactly $\\{{F_{{2k}}:k\\ge0\\}}$, with $F_0=\\mathbb P^1\\times\\mathbb P^1$. These are pairwise non-biholomorphic, giving infinitely many Kähler structures, all ruled and projective.

## What remains open
If "$S^2\\times S^2$" is read up to homeomorphism, the question is still open. It would require ruling out a minimal surface of general type with $p_g=0$, $c_1^2=8$, $c_2=4$ that is simply connected. Known examples with these invariants are polydisk quotients and have infinite $\\pi_1$.

## What I checked
I read Section 6 of Kotschick's update on arXiv. I did not re-verify Friedman–Qin. The catalogue statement does not record this answer.

## Suggested status
Solved for the standard smooth structure (the reading in the draft); open up to homeomorphism.""",
 references=f"""- {KOT}, Section 6 (Problem 25)
- R. Friedman, Z. Qin, On complex surfaces diffeomorphic to rational surfaces, Invent. Math. 120 (1995), 81–117
- N. Buchdahl, On compact Kähler surfaces, Ann. Inst. Fourier 49 (1999), 287–302; A. Lamari, Courants kählériens et surfaces compactes, Ann. Inst. Fourier 49 (1999), 263–285
- R. Friedman, J. W. Morgan, Algebraic surfaces and Seiberg–Witten invariants, J. Algebraic Geom. 6 (1997), 445–479""")

R["hirz6"] = dict(prb="prb_2c8e6b89f0264e9aa26dd524629cbdb0",
 title="Attempt: prb_2c8e6b89f0264e9aa26dd524629cbdb0 — Literature report: the Kähler part (28*) of Hirzebruch's problem on complex structures of CP^n is solved; n ≤ 2 fully",
 scope="Reports the status of the entry catalogued as Hirzebruch Problem 6 (Problem 28 in Hirzebruch's numbering), as summarised in the catalogue's own source (Kotschick 2013). The Kähler sub-question (28*) is solved: by Hirzebruch–Kodaira (1957) and Yau (1977), the standard structure is the only Kähler complex structure on smooth CP^n. For n = 2 every complex structure is Kähler, so the full problem is solved for n ≤ 2. Non-Kähler structures for n ≥ 3 remain open.",
 writeup=f"""## Status
The entry asks for all complex structures on the smooth manifold $\\mathbb{{CP}}^n$, and "in particular" for those admitting a Kähler metric. Its cited source, {KOT}, Section 6, records:

- **Kähler structures (28*): solved.** Following Hirzebruch's 1987 commentary (p. 782): a Kähler complex structure on $\\mathbb{{CP}}^n$ is projective by the Kodaira embedding theorem. The results of Hirzebruch and Kodaira (F. Hirzebruch, K. Kodaira, *On the complex projective spaces*, J. Math. Pures Appl. 36 (1957), 201–216) plus Yau's exclusion of ample canonical bundle (S.-T. Yau, *Calabi's conjecture and some new results in algebraic geometry*, PNAS 74 (1977), 1798–1799) show that the standard structure is the only algebraic one. So $\\mathcal J_{{\\mathrm K}}(M_n)$ is a single class up to biholomorphism.
- **$n=2$: fully solved.** Every complex structure on $\\mathbb{{CP}}^2$ is Kähler (Buchdahl 1999; Lamari 1999, since $b_1=0$), hence standard. $n=1$ is uniformisation.
- **$n\\ge3$, non-Kähler: open.** Kotschick says Problems 13 and 28 "are open for non-Kählerian complex structures as soon as $n\\ge3$". The case $n=3$ is tied to the existence of a complex structure on $S^6$.
- Problem 14 (Chern classes of almost complex structures on $\\mathbb{{CP}}^n$), cross-referenced in the entry, was "essentially solved" by M. Puschnigg (1988), per the same source.

## What I checked
I read Section 6 of Kotschick's update on arXiv. I did not re-derive the Hirzebruch–Kodaira/Yau argument. The catalogue statement does not record these partial answers.

## Suggested status
Partially solved. The Kähler classification is complete in all dimensions and the full classification is done for $n\\le2$; non-Kähler structures for $n\\ge3$ are open. The editors may want to split off "(28*) Kähler structures" as solved.""",
 references=f"""- {KOT}, Section 6 (Problems 13, 14, 28)
- F. Hirzebruch, K. Kodaira, On the complex projective spaces, J. Math. Pures Appl. 36 (1957), 201–216
- S.-T. Yau, Calabi's conjecture and some new results in algebraic geometry, Proc. Natl. Acad. Sci. USA 74 (1977), 1798–1799
- N. Buchdahl, On compact Kähler surfaces, Ann. Inst. Fourier 49 (1999); A. Lamari, Courants kählériens et surfaces compactes, Ann. Inst. Fourier 49 (1999)""")

R["hirz4"] = dict(prb="prb_d0c852b6b833400d8cc8debca773ad15",
 title="Attempt: prb_d0c852b6b833400d8cc8debca773ad15 — Literature report: Rozendorn (1962) answered the general question (closed negatively curved surface in E^4); genus 2 remains open",
 scope="Reports the status of the entry catalogued as Hirzebruch Problem 4 (Problem 12, Chern, in Hirzebruch's numbering), as summarised in the catalogue's own source (Kotschick 2013). The general existence question has a positive answer: Rozendorn (Mat. Sb. 1962) built a closed surface of higher genus in E^4 with strictly negative Gaussian curvature. The genus-2 question, and constant negative curvature in E^4, remain open. Gromov's isometric embedding puts every negatively curved closed surface in E^5.",
 writeup=f"""## Status
The entry asks (a) whether some closed surface in $\\mathbb E^4$ has Gaussian curvature $K<0$ everywhere, and (b) whether one of genus 2 does. According to its cited source, {KOT}, Section 4:

- **(a) Yes.** È. R. Rozendorn, *On complete surfaces of negative curvature $K\\le-1$ in the Euclidean spaces $E^3$ and $E^4$*, Mat. Sb. (N.S.) 58 (100) (1962), 453–478, constructed a closed surface of higher genus in $\\mathbb E^4$ with non-constant, strictly negative Gaussian curvature, "thus answering the first part of Problem 12". A sketch is in Rozendorn's survey in *Geometry III*, Encyclopaedia Math. Sci. 48 (1992).
- **(b) Open.** "It is still an open question whether one can reduce the genus to 2, and whether one can make the curvature constant."
- Context: Nash's embedding theorem gives such surfaces in some high-dimensional $\\mathbb E^N$. Gromov (*Partial Differential Relations*, 1986, pp. 298–303) reduced the dimension to 5, so $\\mathbb E^5$ contains closed surfaces of constant negative curvature of every genus $\\ge2$.

## Caveat on the draft's embedded/immersed qualification
The draft notes that the source does not distinguish embeddings from immersions. Kotschick describes Rozendorn's example as "a closed surface ... in $E^4$". I have not checked Rozendorn's paper for whether it gives an embedding or only an immersion, so part (a) is reported as answered in the sense of that source.

## Suggested status
Part (a) answered positively (Rozendorn 1962); part (b), genus 2, open.""",
 references=f"""- {KOT}, Section 4 (Problem 12)
- È. R. Rozendorn, On complete surfaces of negative curvature K ≤ −1 in the Euclidean spaces E3 and E4, Mat. Sb. (N.S.) 58 (100) (1962), 453–478
- È. R. Rozendorn, Surfaces of negative curvature, in Geometry III, Encyclopaedia Math. Sci. 48, Springer 1992, 87–178
- M. Gromov, Partial Differential Relations, Springer 1986, pp. 298–303""")
for r in R.values(): r["llm_details"]=LLM; r["people"]=PEOPLE
json.dump(R, open("reports2.json","w"), ensure_ascii=False, indent=1)
print({k:(len(v['scope']),len(v['writeup'])) for k,v in R.items()})
