**Follow-up: proof of the corrected statements for all $`N\equiv0`$ and $`N\equiv2\pmod 4`$ (winding number one).** This issue reported, from numerics only, that the swapped forms hold. Here is a proof. With $`\Pi=\prod_i\sin(\theta_i/2)`$, $`A`$ the billiard area and $`A'`$ the area of the polygon of tangents to the ellipse at the vertices:
- $`N\equiv0\pmod4`$: $`A'/(A\,\Pi)`$ is constant;
- $`N\equiv2\pmod4`$: $`A'\,\Pi/A`$ is constant.

Notation as in #1505–#1518: reciprocate in the unit circle at $`L=f_1`$; this gives a bicentric polygon $`A_i`$ with tangent lengths $`t_i`$, $`|LA_i|=\mu t_i`$, polar area $`S=r\sum t_i`$, and the $`t_i`$ are meromorphic functions on Tran's elliptic curve (arXiv:2611.20477, Section 7.2).

**Step 1: $`A'=\kappa A''`$ for every $`N`$, with $`\kappa=\big(ab/(a_cb_c)\big)^2`$.** For a side line $`n\cdot x=c`$, its pole with respect to the ellipse is $`(a^2n_1,b^2n_2)/c`$ and its contact point with the confocal caustic is $`(a_c^2n_1,b_c^2n_2)/c`$. So $`P'_i=\mathrm{diag}(a^2/a_c^2,\,b^2/b_c^2)\,P''_i`$ for every vertex, and the areas differ by the determinant. (This is also the content of $`k_{113}`$.)

**Step 2: $`\Pi`$ in tangent lengths, every $`N`$.** The billiard sides at $`P_i`$ are the polars of $`A_i`$ and $`A_{i+1}`$, with outward normals along $`LA_i`$ and $`LA_{i+1}`$, so $`\theta_i=\pi-\varphi_i`$ with $`\varphi_i=\angle A_iLA_{i+1}`$. The triangle $`LA_iA_{i+1}`$ has sides $`\mu t_i`$, $`\mu t_{i+1}`$, $`t_i+t_{i+1}`$, so by the law of cosines
$$\sin^2\tfrac{\theta_i}{2}=\cos^2\tfrac{\varphi_i}{2}=\frac{(\mu^2-1)(t_i+t_{i+1})^2}{4\mu^2t_it_{i+1}},\qquad \Pi=\Big(\frac{\sqrt{\mu^2-1}}{2\mu}\Big)^N\frac{\prod_i(t_i+t_{i+1})}{\prod_it_i}.$$

**Step 3 (lemma): for even $`N`$, $`\prod_i(t_i+t_{i+1})=C\,(\sum_it_i)^2`$.** Let $`f`$ be the quotient; it is shift-invariant and even under $`t\mapsto-t`$.
- *Poles of the $`t`$'s.* At $`Q_+`$, $`t_0`$ has a simple pole, $`t_{N/2}=-q/t_0`$ vanishes, and every other $`t_j`$ is finite: if $`t_j(Q_+)=\infty`$ with $`j\not\equiv0`$, then the shift $`T^j`$ maps $`Q_+`$ to $`Q_+`$ (so $`T^j=\mathrm{id}`$, impossible) or to $`Q_-=\sigma(Q_+)`$ (so $`\sigma^{-1}T^j`$ is a translation with a fixed point, hence $`t_{s+j}=-t_s`$ for all $`s`$, impossible for a real orbit with all $`t_s>0`$). So at $`Q_+`$ the numerator has a double pole (factors $`i=-1,0`$) and so does the denominator: $`f`$ is finite. By shift-invariance and $`\sigma`$-evenness the same holds at all $`2N`$ poles of $`\sum t`$, which are therefore simple and distinct.
- *Zeros.* Let $`g_i=t_i+t_{i+1}`$ and $`\iota_i:t_s\mapsto-t_{2i+1-s}`$. This is an involution of the curve (on which $`(t_i,t_{i+1})`$ is a coordinate pair, Tran's biquadratic) and it has fixed points, so it is of the form $`P\mapsto c-P`$ and has exactly 4 fixed points; they are the points with $`t_i=-t_{i+1}`$, i.e. the 4 zeros of $`g_i`$ (degree 4), which are therefore simple. At each, $`\sum t=-\sum t`$, so $`\sum t=0`$. For $`0\le i<j<N/2`$ the fixed-point sets are disjoint: a common fixed point makes $`\iota_i\iota_j`$ a translation with a fixed point, so $`\iota_i=\iota_j`$ and $`T^{2(j-i)}=\mathrm{id}`$ with $`0<2(j-i)<N`$, impossible. This gives $`2N`$ distinct zeros of $`\sum t`$, which has degree $`2N`$: these are all its zeros, each simple.
- *Pairing.* By central symmetry $`t_{i+N/2}=q/t_i`$ (Tran, Prop. 3.4), $`g_{i+N/2}=q\,g_i/(t_it_{i+1})`$. At a zero of $`g_i`$, $`t_it_{i+1}`$ is finite and non-zero (zeros and poles of the $`t`$'s sit at the $`Q_\pm`$ translates; there exactly one $`t_j`$ is $`\infty`$ and one $`t_{j+N/2}`$ is $`0`$, so $`t_i=0`$ or $`\infty`$ would force $`g_i\ne0`$), so $`g_{i+N/2}`$ vanishes there too. Hence the numerator vanishes to order at least 2 at each zero of $`\sum t`$.
- So $`f`$ has no poles and is constant.

**Step 4: conclusion.** For even $`N`$, $`\prod t_i=q^{N/2}`$ by central symmetry, so Steps 2–3 give $`\Pi=c\,S^2`$. From #1518, $`A''=\lambda S`$ for $`N\equiv0`$ and $`A''S`$ is constant for $`N\equiv2\pmod4`$; from #1510 and #1509, $`AS`$ is constant for $`N\equiv0`$ and $`A=\lambda'S`$ for $`N\equiv2\pmod4`$. With Step 1:
- $`N\equiv0`$: $`A'/(A\Pi)\propto S\cdot S/S^2`$, constant;
- $`N\equiv2`$: $`A'\Pi/A\propto S^{-1}S^2/S`$, constant.

**Checks.** Step 1 (vertex by vertex, error below $`2\cdot10^{-15}`$), Step 2 (relative variation of $`\Pi\prod t/\prod(t_i+t_{i+1})`$ below $`10^{-14}`$, $`N=4,\dots,16`$ and $`N=5`$), Step 3 (relative variation below $`10^{-13}`$ for even $`N`$; for $`N=5`$ it varies by about $`10^{-2}`$, as expected), and both final quantities (constant to $`10^{-15}`$ in the right class, varying in the other), for two ellipses: [k107_k108_check.py](https://github.com/gavenren/we-solve-reproducibility/blob/3c959a46d0c94aa1e276136829a14b17baca1ca2/elliptic-billiard-inversive/k107_k108_check.py) and [output](https://github.com/gavenren/we-solve-reproducibility/blob/3c959a46d0c94aa1e276136829a14b17baca1ca2/elliptic-billiard-inversive/k107_k108_out.txt).

**Limits.** The proof relies on #1509, #1510 and #1518 (own, unrefereed) and on Tran's preprint (unrefereed; the parts used were checked, see the comment on #1493). Prepared with Claude (Anthropic), which did the derivation and the numerics.

---
_Generated by [Claude Code](https://claude.ai/code)_
