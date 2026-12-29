# A signed operator criterion for polynomial support growth

Fix a nonconstant complete finite band \(V\) through energy \(\Lambda\) on a closed connected smooth manifold with probability volume. Fix one heat time \(s>0\). Let \(H\) be the real Hilbert space reached by the positive-gap words, with unit \(e\), measured step \(T=e^{-s\Delta}|_H\), and multipliers \(A_i=M_{f_i}|_H\) for a real orthonormal eigenbasis \(1,f_1,\ldots,f_m\) of \(V\). Put \(A_0=I\) and \(\beta=e^{-s\Lambda}\). These are intrinsic data. Joining propagated words gives their Gram matrix, inserting a step gives \(T\), and the operation \(TA_i\) determines \(A_i\) by injectivity. The reached space reduces the heat, and injectivity on its orthogonal complement gives the claimed invariance under multiplication.

This note gives a test for **uniform polynomial growth**, meaning a bound on graph balls at every center with the same constants. It uses a finite family of signed self-adjoint operators, commuting propagated observables and a bound on how many disjoint observables can be visited. It quantifies over no stationary probability, collection of sites, nonnegative kernel, grading group or Euclidean coordinates. The reached unit is already part of the input. No cyclicity of the extra observable algebra is assumed. Scalar word criteria using a grading or a phase give other formulations of the spatial problem, as in [W](universal_struct_words.md) and [the unitary article](phase.tex).

## 1. The test

Let \(v(k)\ge1\) be integer valued for \(k\ge0\), of subexponential growth. A typical choice is \(\lceil C(1+k)^a\rceil\). A comparison uses bounded observed functions, positive masses of sum one, a reversible stochastic transition, the complete spectral cutoff on \([\beta,1]\), and all positive-gap words with the same band identification. The step need not be positive semidefinite unless specified.

Seek an extension of the given Hilbert space \(H\) inside a real separable Hilbert space \(\mathcal K\). Use \(U\) for its isometric inclusion and \(\Omega=Ue\), a fixed unit vector. Seek bounded self-adjoint \(G_i\), \(G_0=I\), and finitely many bounded self-adjoint operators \(R_1,\ldots,R_l\), writing \(S=\sum_h R_h\). An optional bounded self-adjoint \(Z\) is allowed for separating diagonal observables. Impose the following conditions.

1. **Prescribed action.** On the given \(H\),
\[
       G_i\Omega=Uf_i,\qquad S G_i U=U T A_i
                       \quad(0\le i\le m),\qquad f_0=e .
                                                        \tag{GD1}
\]
   The spectral subspace of \(S\) on \([\beta,1]\) is \(UV\). Include \(S\ge0\) if desired.
2. **Commuting observables.** Generate the smallest unital norm-closed real operator algebra \(\mathcal D\) containing \(G_i,Z\) and closed under \(D\mapsto R_h D R_h\) for every \(h\). Require all its elements to be self-adjoint. Equivalently generate by linear combinations, products and these conjugations, checking that the resulting expressions commute. In particular \(R_h^2\in\mathcal D\). This is a separable commutative algebra.
3. **A sign test.** For every orthogonal projection \(Q\) commuting with \(\mathcal D\), and every \(h\), require
\[
                          \|S-2Q R_h\|\le1.                    \tag{GD2}
\]
   The changed operator need not be symmetric. Only one summand is changed at a time. The zero projection gives \(\|S\|\le1\).
4. **Growth of the propagated observables.** For a word \(w=h_1\cdots h_j\) let \(R_w=R_{h_1}\cdots R_{h_j}\), with \(R_\varnothing=I\). Put
\[
               \mathcal B_k(D)=\sum_{|w|\le k}R_w D R_w^* .
\]
   For every \(v(k)+1\) elements \(D_i\) of \(\mathcal D\) with \(D_iD_j=0\) for \(i\ne j\), require
\[
                       \prod_{i=1}^{v(k)+1}
                                 \mathcal B_k(D_i^2)=0 .
                                                        \tag{GD3}
\]
   This test concerns the simultaneous presence of disjoint destinations. The ordinary dimension of the scalar span of words from one input is a different quantity.

**Theorem GD.** A comparison with
\[
                      \sup_x |B_k(x)|\le v(k)\qquad(k\ge0)
\]
exists if and only if (GD1)–(GD3) and the commuting-observable condition hold. Ball radius is measured in the actual support graph. A common nonzero edge length may be fixed arbitrarily. The result keeps the indicated growth envelope, including its constant. The sign test can be weakened to the single-vector test \(\|(S-2Q R_h)\Omega\|\le1\) provided one separately requires \(\|S\|\le1\).

In particular some uniform polynomial-growth model exists if and only if the operator conditions hold for a polynomial envelope with some finite integer exponent and constant. The same criterion tests any prescribed real exponent by allowing that exponent in \(v\). It does not require bounded multiplicities of the reached spectrum or finite spectral support of the evaluation rows.

## 2. Necessity

Use counting coordinates on the comparison, with stationary square root vector \(\Omega\) and symmetric transition matrix \(S_{xy}=\sqrt{\pi_x/\pi_y}\,P_{xy}\). Joining the measured half words gives the isometry and (GD1) as in [the graph article](graph.tex). Take \(G_i\) to be diagonal multiplication by the bounded discrete representative and take \(Z\) diagonal with distinct bounded real entries. The degree is bounded by \(v(1)-1\). Greedy coloring of the undirected nonloop edges by finitely many colors separates incident edges, for at most twice the degree many colors are forbidden at a new edge. Use one additional color for all loops. Let \(R_h\) be the part of \(S\) on the corresponding matching or the loops. These are symmetric and bounded. Every conjugation in condition 2 preserves diagonal matrices.

Every projection commuting with \(\mathcal D\) is diagonal since it commutes with \(Z\). The absolute values of the entries of \(S-2Q R_h\) are bounded by the entries of \(S\), so it has operator norm at most one. Finally a word in the colored operators is a weighted partial permutation. The value of \(\mathcal B_k(D_i^2)\) at a site can be nonzero only if some site in its \(k\)-ball has nonzero value of \(D_i\). The supports of the \(D_i\) are disjoint. More than \(v(k)\) such factors cannot all be nonzero at that site, proving (GD3).

## 3. The sign test creates a probability representation

Suppose the operator conditions hold. Let \(\mathcal K_0=\overline{\mathcal D\Omega}\) and \(Q_0\) be its orthogonal projection. It commutes with the whole diagonal algebra. Since \(S\Omega=\Omega\), the sign test with \(Q=I-Q_0\) gives
\[
       1\ \ge\ \|\Omega-2(I-Q_0)R_h\Omega\|^2
                =1+4\|(I-Q_0)R_h\Omega\|^2 .
\]
Thus \(R_h\Omega\in\mathcal K_0\) for every \(h\). This step explains why it is enough to change the sign of one summand at a time.

The whole cyclic subspace \(\mathcal K_0\) reduces every \(R_h\). Indeed for \(D\in\mathcal D\),
\[
       R_h^2 R_h D\Omega=(R_h D R_h)R_h\Omega\in\mathcal K_0,
\]
using \([D,R_h^2]=0\). The component of \(R_hD\Omega\) perpendicular to \(\mathcal K_0\) is therefore in \(\ker R_h^2\), since \(Q_0\) commutes with \(R_h^2\). It is also orthogonal to that kernel, as \(R_hD\Omega\) is and \(Q_0\) preserves the kernel. This proves invariance and self-adjointness gives reduction. All reached inputs are in \(\mathcal K_0\) by (GD1) and generation from \(e\). Discarding its orthogonal complement does not change the measured subspace or the whole cutoff.

Represent \(\mathcal D\) as \(C(X,\mathbb R)\) on its compact metrizable spectrum, using the joint spectral theorem for commuting real self-adjoint operators. On \(\mathcal K_0\) this gives \(L^2(X,\mu)\) with \(\Omega=1\). The representation on this subspace alone need not be faithful. We may retain the original spectrum and use the spectral measure of \(\Omega\), with zero measure allowed on some open sets. Put \(p_h=R_h\Omega\) in this representation. For a Borel set \(A\) take the corresponding spectral projection on \(\mathcal K_0\), extended by zero on the discarded complement. It commutes with \(\mathcal D\), so (GD2) at \(\Omega\) gives
\[
                         \int_A p_h^2\,d\mu\le\int_A p_h\,d\mu .
\]
Hence \(0\le p_h\le1\) almost everywhere. Their sum is one.

Write \(a_h=R_h^2\in C(X)\). At \(x\) with \(a_h(x)>0\) define a point \(T_hx\) by
\[
                D(T_hx)=(R_h D R_h)(x)/a_h(x).
                                                        \tag{GD4}
\]
This is a unital multiplicative functional because the diagonal algebra is commutative and
\[
       (R_hD R_h)(R_hD'R_h)=R_h^2 R_h(DD')R_h .
\]
The partial map is continuous where defined. The identity used to prove reduction now gives
\[
            (R_h D\Omega)(x)=p_h(x) D(T_hx)
                                                        \tag{GD5}
\]
almost everywhere, interpreted as zero where \(a_h=0\). The kernel of \(R_h^2\) is orthogonal to the range of \(R_h\), justifying the last convention. Each of these formulae holds first for continuous \(D\). Thus \(S\) is the Markov kernel with weights \(p_h\) and destinations \(T_h x\), with arbitrary holding on the null exceptional set. Self-adjointness and preservation of the unit give reversibility and stationarity on continuous tests and then on all Borel sets. Jensen gives equality of the kernel with \(S\) throughout \(L^2(\mu)\).

## 4. Counting destinations and forcing atoms

For any word \(w\), put \(a_w=R_wR_w^*\). Its action on diagonal functions satisfies the analogue of (GD4) with \(R_w D R_w^*\) and the successive partial maps in path order. This follows by applying (GD4) repeatedly, giving
\[
             a_{hv}(x)=a_h(x)a_v(T_h x)
                 \quad\text{when }a_h(x)>0 .
\]
When \(a_h(x)=0\), use the order bounds \(-\|D\|R_h^2\le R_h D R_h\le\|D\|R_h^2\) to see that all continuations vanish. The identity term is the empty path. For a given \(x\), if more than \(v(k)\) distinct endpoints with positive \(a_w(x)\) were possible, take continuous functions positive at these respective endpoints with disjoint supports. The product in (GD3) would be strictly positive at \(x\), a contradiction. By stationarity almost every starting point avoids all exceptional null sets at every finite step. Every positive-probability path from such a point has positive \(a_w\), since at each used vertex \(p_h>0\) implies \(a_h>0\). Thus the support through \(k\) steps has at most \(v(k)\) endpoints.

The simple stationary eigenline and finite complete cutoff imply \(S|_{1^\perp}\le b_*I\) for some \(b_*<1\). Put \(L=(I+S)/2\), \(\delta=(1+b_*)/2<1\). For every finite Borel partition \(\mathcal P\),
\[
     v(k)^{-1}\le \sum_{A\in\mathcal P}\|L^k\mathbf1_A\|_2^2
                      \le \sum_{A\in\mathcal P}\mu(A)^2+\delta^{2k}.
\]
The first inequality is Cauchy–Schwarz on at most \(v(k)\) nonzero row probabilities. The second follows by splitting off the constants. Finer finite partitions separating points give the diagonal mass of \(\mu\times\mu\) in the first sum on the right. Since \(v(k)\) is subexponential, some \(k\) has \(v(k)\delta^{2k}<1\). Consequently \(\mu\) has an atom.

Positive-mass atoms can move only to other atoms by stationarity and finite row support. Reversibility makes the full atomic set invariant. The simple stationary eigenspace forces its mass to be one and its graph to be connected. All pointwise tests now hold at every remaining site and give the asserted ball bound there. The multiplier functions are bounded, (GD1) gives every measured word by iteration, and the full cutoff was retained on \(\mathcal K_0\). Giving each positive nonloop edge length \(a\) finishes the proof. \(\square\)

If desired one may replace the subexponential hypothesis by the condition \(v(k)\delta^{2k}<1\) at one \(k\), or by the analogous Chebyshev version of the stationary argument in [the growth threshold note](universal_struct_threshold.md). For the polynomial question no such refinement is needed. The criterion differs from bounding the number of scalar images of original words on a total set. It asks for uniform propagation of disjoint observables in a signed extension, with (GD2) providing both positivity and the reducing property of the required cyclic space. It neither selects a point dictionary nor identifies an optimal Euclidean dimension from the growth exponent alone.
