import json
C='af6033332fc4181f73955ba0fb2b332d336d3cfc'
U=f'https://github.com/gavenren/we-solve-reproducibility/tree/{C}/propp-problem12'
r={'p12':dict(
prb='prb_6f8e1f4b48ff4d28aa56809f1d3e20fd',
title='Attempt: prb_6f8e1f4b48ff4d28aa56809f1d3e20fd — Proof of Propp\'s Problem 12: the entries of K_n^{-1} for the Aztec diamond sum to (n+1)^2/2 − 2^(n−1)',
scope="Proves Propp's formula for every n ≥ 1: the sum of all entries of K_n^{-1} is (n−1)(n+3)/2 − 2^{n−1} + 2 = (n+1)^2/2 − 2^{n−1}. Here K_n is Propp's signed adjacency matrix of the order-n Aztec diamond, in which a vertical domino gets −1 exactly when its white square is on top (Propp 1999, the paragraph before Problem 12). The answer is the same for either checkerboard colouring. The proof is a short evaluation of the published Chhita–Young generating function for K^{-1} (Adv. Math. 2014, Theorem 3.1) at one point, after a diagonal gauge change. It is not self-contained: it relies on that theorem.",
writeup=r"""## Result
**Theorem.** Let $K_n$ be Propp's Kasteleyn–Percus matrix for the Aztec diamond of order $n$: rows are black cells, columns are white cells, entry $1$ for horizontally adjacent cells, $1$ for a vertical pair with the black cell on top, $-1$ for a vertical pair with the white cell on top, and $0$ otherwise. Then for every $n\ge1$,
$$\sum_{w,b}(K_n^{-1})_{w,b}=\frac{(n+1)^2}{2}-2^{n-1}=\frac{(n-1)(n+3)}{2}-2^{n-1}+2 .$$

**Colouring.** The left–right mirror $i\mapsto -1-i$ preserves the region, swaps the two colour classes, and preserves "horizontal", "vertical" and "on top". So the matrices for the two colourings differ by row and column permutations, and the entry sum does not depend on the colouring.

## Proof
**1. Chhita–Young coordinates.** Rotate the dual graph to Kasteleyn coordinates (S. Chhita, B. Young, *Coupling functions for domino tilings of Aztec diamond*, Adv. Math. 259 (2014), 173–251, arXiv:1302.0615, §2). White vertices are $W=\{(x_1,x_2): x_1 \text{ odd}, x_2 \text{ even}, 1\le x_1\le 2n-1, 0\le x_2\le 2n\}$, and black vertices $B$ are the same with the parities swapped. Their matrix has $K_{CY}(b,w)=1$ if $b-w=\pm(1,1)$, $i$ if $b-w=\pm(1,-1)$, and $0$ otherwise. Theorem 3.1 there gives $G_n(w,b)=\sum_{x\in W,y\in B}w^x b^y K_{CY}^{-1}(x,y)$ in closed form, using $f_n(t)=1+\dots+t^{n-1}$, $F_n(w,b)=-\tfrac i2 f_n\big(\tfrac{(1+bi)(1+wi)}2\big)$, $C(r_1,r_2)=1+r_1^2r_2^2+i(r_1^2+r_2^2)$ and four terms $F_n^{j,k}$:
$$G_n=\frac{w_1w_2^2b_2f_{n+1}(w_1^2b_1^2)f_n(w_2^2b_2^2)}{C(w)}+(1+iw_1^2)\frac{(1+ib_2^2)F^{00}_n+b_1^2b_2w_1f_n(b_1^2w_1^2)+(i+b_2^2)F^{01}_n}{C(w)C(b)}+(i+w_1^2)w_2^2\frac{b_1^2b_2^{2n+1}w_1w_2^{2n}f_n(b_1^2w_1^2)+(1+ib_2^2)F^{10}_n+b_1^2(i+b_2^2)F^{11}_n}{C(w)C(b)}.$$

**2. Gauge.** Map Propp's cell $(i,j)$, with centre $(i+\tfrac12,j+\tfrac12)$, to $(i+j+n+1,\ j-i+n)$. Use the colouring whose black cells land on $B$; by the remark above this is harmless. Propp's vertical neighbours then differ by $\pm(1,1)$ and his horizontal neighbours by $\pm(1,-1)$, with "white on top" meaning $w=b+(1,1)$. Let $z=e^{i\pi/4}$, $\alpha=z^{-1}$ and $\gamma=-z^{-1}$, and set $d_1(b)=\alpha^{-b_1}\gamma^{-b_2}$ and $d_2(w)=i\,\alpha^{w_1}\gamma^{w_2}$. On an edge with $w=b+\delta$ we get $d_1(b)d_2(w)=i\alpha^{\delta_1}\gamma^{\delta_2}$. This equals $i\alpha\gamma=-1$ for $\delta=(1,1)$, $1$ for $\delta=-(1,1)$, and $i\alpha/\gamma=i\gamma/\alpha=-i$ for $\delta=\pm(1,-1)$. Hence $K_n=D_1K_{CY}D_2$ entry by entry, so $K_n^{-1}=D_2^{-1}K_{CY}^{-1}D_1^{-1}$ and
$$\sum_{w,b}(K_n^{-1})_{w,b}=-i\,G_n\big(w_1=z,\ w_2=-z,\ b_1=z^{-1},\ b_2=-z^{-1}\big).$$

**3. Evaluation.** At this point $w_1^2=w_2^2=i$, $b_1^2=b_2^2=-i$ and $w_1b_2=-1$. So $C(w)=-2$ and $C(b)=2$, and no denominator vanishes. Also $w_1^2b_1^2=w_2^2b_2^2=1$, so $f_{n+1}=n+1$ and $f_n=n$ there.
- The first term is $\dfrac{(-i)(n+1)n}{-2}=\dfrac{i\,n(n+1)}2$.
- The second term vanishes because $1+iw_1^2=0$.
- In the third term, $(i+w_1^2)w_2^2=-2$. Inside the bracket:
  - $b_1^2b_2^{2n+1}w_1w_2^{2n}=(-i)(-z^{-2n-1})z\,i^n=i$, so the first summand is $in$.
  - $1+ib_2^2=2$. The argument of $f_n$ in $F^{10}_n=F_n(-w_1^2,-1/b_2^2)\,w_1w_2^{2n}b_2^{2n-1}i$ is $\tfrac{(1+1)(1+1)}2=2$, so $F_n=-\tfrac i2(2^n-1)$. The monomial factor is $(-i^{1-n})(i^n)(i)=1$, so $F^{10}_n=-\tfrac i2(2^n-1)$.
  - $b_1^2(i+b_2^2)=0$, so $F^{11}_n$ does not contribute.

  So the third term is $\dfrac{-2\,(in-i(2^n-1))}{-4}=\dfrac{i(n+1-2^n)}2$.

Therefore $-iG_n=\tfrac{n(n+1)}2+\tfrac{n+1-2^n}2=\tfrac{(n+1)^2}2-2^{n-1}$. $\blacksquare$

## Checks
All of the following are in [`propp-problem12/check.py`](%s), with output in `check_out.txt`:
- exact rational inversion of $K_n$ for $n\le12$ in both colourings: $1,\tfrac52,4,\tfrac92,2,-\tfrac{15}2,-32,-\tfrac{175}2,-206,-\tfrac{903}2,-952,-\tfrac{3927}2$, all agreeing with the formula;
- the gauge identity, entry by entry, for $n\le8$;
- the transcribed $G_n$ against direct symbolic inversion of $K_{CY}$ for $n\le4$ (identical);
- the evaluation at the gauge point for $n\le12$.

**Transcription caveat.** In my text-extracted copy of the paper, the factor in $F^{01}_n$ (eq. 3.3) read $b_1^{2n}$. Matching direct inversion required $b_1^{2n+2}$. This may be an extraction artefact or a typo. Either way, $F^{01}_n$ appears only in the second term, which is multiplied by $1+iw_1^2=0$ at our point, so the proof does not depend on it.

## Relation to the source
Propp (1999) noted that Helfgott's methods should prove the formula, but no proof was recorded. The argument above supplies one from a later published closed form. The by-hand evaluation, the gauge and all checks are new here. The main dependency is Chhita–Young's Theorem 3.1."""%U,
references="""- J. Propp, Enumeration of matchings: problems and progress, in New Perspectives in Geometric Combinatorics, MSRI Publ. 38 (1999), arXiv:math/9904150, Problem 12
- S. Chhita, B. Young, Coupling functions for domino tilings of Aztec diamond, Adv. Math. 259 (2014), 173–251, arXiv:1302.0615, Theorem 3.1
- H. Helfgott, Edge effects on local statistics in lattice dimers: a study of the Aztec diamond (finite case), arXiv:math/0007136
- Code: """+U,
llm_details="Claude Opus 5.5 | version: claude-opus-5-5 | thinking: unknown | time: about 1.5 hours | role: found that the Chhita–Young generating function settles the problem, derived the gauge transformation, evaluated the formula by hand, and wrote and ran all exact and symbolic checks",
people="Gaven (@gavenren): requested contributions to We-Solve and authorized submission; no human mathematical verification is claimed.")}
json.dump(r,open('attempts/p12.json','w'),ensure_ascii=False,indent=1)
