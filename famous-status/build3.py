import json
P='prb_439b33f0'
import glob,os
full=[os.path.basename(p) for p in glob.glob('/home/user/we-solve/research/problems/*/prb_439b33f0*')][0]
r={}
r['hirz2']=dict(prb=full,
title=f"Attempt: {full} — Literature report: Chern's constant-class Pfaffian problem (Hirzebruch Problem 2) is solved at both extremes r = 0 and r = k",
scope="Reports the status of the entry catalogued as Hirzebruch Problem 2 (Problem 10 in Hirzebruch's numbering, due to Chern), in the global-defining-form (coorientable) interpretation. The two extreme cases are now settled. For r = 0 the criterion is the existence of a codimension-one foliation (Thurston 1976). For r = k it is the existence of a contact structure, and Borman–Eliashberg–Murphy (2015) show this is equivalent to the existence of an almost contact structure. Intermediate values 0 < r < k are not resolved by these results.",
writeup=r"""## Status
The entry asks, for fixed $0\le r\le k$, for a criterion deciding when $M^{2k+1}$ carries a Pfaffian equation of constant class $2r+1$, i.e. a one-form $\alpha$ with $\alpha\wedge(d\alpha)^r$ nowhere zero and $\alpha\wedge(d\alpha)^{r+1}\equiv0$. Kotschick, in the catalogue's own source (arXiv:1305.4623, pp. 7–9), notes that a global defining form can always be obtained after passing to a double cover. He also records which cases were known in 2013. One of those cases has since been settled:

- **$r=0$: solved.** Here $\alpha\wedge d\alpha=0$, so by Frobenius the condition is that $\ker\alpha$ is a cooriented codimension-one foliation. Thurston (1976) proved that a closed manifold carries a codimension-one foliation iff $\chi(M)=0$, and that every hyperplane field is homotopic to an integrable one. Kotschick states this criterion. For odd-dimensional closed $M$, $\chi(M)=0$ holds automatically, so every closed $M^{2k+1}$ qualifies.
- **$r=k$: solved after Kotschick's survey.** Here $\ker\alpha$ is a cooriented contact structure. An almost contact structure (a reduction of $TM$ to $U(k)\times1$) is an obvious necessary condition. In 2013 Kotschick recorded that this condition was known to be sufficient only in dimension 3 (Lutz–Martinet) and dimension 5 (Casals–Pancholi–Presas; Etnyre), with "few existence results" in dimension $\ge7$. M. S. Borman, Y. Eliashberg and E. Murphy, *Existence and classification of overtwisted contact structures in all dimensions*, Acta Math. 215 (2015), 281–361 (arXiv:1404.6157) proved that "any closed manifold admits a contact structure in any given homotopy class of almost contact structures". The open case follows from Gromov's h-principle. So for $r=k$ the criterion is exactly: **$M^{2k+1}$ admits a constant-class-$(2k+1)$ Pfaffian equation with global defining form iff it admits an almost contact structure.** This is a characteristic-class / obstruction-theory condition.
- **$0<r<k$:** I found no general criterion. Kotschick discusses only the extreme cases, and an arXiv search for constant-class Pfaffian results turned up nothing further. This part should be treated as still open.

So the catalogue's "open" label is accurate only for intermediate $r$. The maximal-class case, which the problem singles out by giving the contact normal form, has a complete answer.

## What I checked
I read pp. 7–9 of Kotschick's update, where he discusses Problem 10, and the abstract of Borman–Eliashberg–Murphy on arXiv. The claims about $r=0$ and $r=k$ are taken from these sources. The remark that $\chi=0$ is automatic in odd dimension is Poincaré duality. No new mathematics is claimed.""",
references="""- D. Kotschick, Updates on Hirzebruch's 1954 problem list, arXiv:1305.4623 (2013), Problem 10 (pp. 7–9)
- M. S. Borman, Y. Eliashberg, E. Murphy, Existence and classification of overtwisted contact structures in all dimensions, Acta Math. 215 (2015), 281–361, arXiv:1404.6157
- W. P. Thurston, Existence of codimension-one foliations, Ann. of Math. 104 (1976), 249–268
- R. Casals, D. M. Pancholi, F. Presas, Almost contact 5-manifolds are contact, Ann. of Math. 182 (2015), arXiv:1203.2166; J. B. Etnyre, Contact structures on 5-manifolds, arXiv:1210.5208""",
llm_details="Claude Opus 5.5 | version: claude-opus-5-5 | thinking: unknown | time: about 15 minutes | role: noticed the catalogue entry is still listed as open, read Kotschick's update (arXiv:1305.4623) and the Borman–Eliashberg–Murphy abstract on arXiv, wrote this report",
people="Gaven (@gavenren): requested contributions to We-Solve and authorized submission; no human mathematical verification is claimed.")
json.dump(r,open('famous-status/reports3.json','w'),ensure_ascii=False,indent=1)
print(r['hirz2']['title'])
