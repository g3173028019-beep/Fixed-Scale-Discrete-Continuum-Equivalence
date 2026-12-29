# Rank price of a second irrational heat time

The first-phase comparison on a flat \(d\)-torus uses a single fixed positive heat step. Consider trying to realize a second heat response specifically on its reached rows. The question below does not assume a second transition is a function of the microscopic step, or even reversible. At a rationally independent step the rank obstruction is stronger than [RAR](focus_torus_algebra_response.md), because conjugation through long shifts produces quadratically many central weights per frequency direction. An ordered binary construction controls the rank of the accumulated residuals at that same exponent.

## 1. Result

Use the bounded-degree compact-error assumptions, \(m=3d+1,\ U(p)=e^{-Q(p)}\), and reached rows \(h_y\) of [RAP](focus_torus_algebra_response.md). Let \(1,\alpha_1,\ldots,\alpha_a\), \(a\ge1\), be positive real numbers linearly independent over \(\mathbb Q\), and put \(q=a(2d+1)\).

**Theorem IHR.** Suppose the balls obey a uniform polynomial upper bound \(C(1+R)^n\), \(m\le n<m+q\). There are \(c,\epsilon,C_0>0\) such that at every sufficiently large \(R\) there is a root \(x\), outside any prescribed finite set, at which the following holds simultaneously for all scalar matrices \(B_i\) of propagation at most \(\epsilon R^{1-(n-m)/q}\).
\[
     \dim_{\mathbb C}\operatorname{span}
       \left\{ U^{\alpha_i} h_y-\sum_z B_i(y,z)h_z:
              1\le i\le a,\quad y\in B_{C_0 R}(x) \right\}
                           \ \ge\ c R^m .                        \tag{I1}
\]
Consequently exact bounded-propagation realization of the \(a\) additional responses, even modulo fixed finite-rank corrections, requires
\[
                   n\ge d+(a+1)(2d+1).
\]
With two rationally independent times on the four-torus this gives \(n\ge22\). With only the original time assumed, a proposed second irrational response has residual rank at least \(cR^{13}\) at propagation as large as a small multiple of \(R,\ R^{8/9},\ R^{7/9}\) in dimensions 13, 14, 15 respectively. These are tests of an additional operation. No such operation is required by a single-time record.

## 2. Independent monomials

Put \(\alpha_0=1\). In addition to \(U_i=U^{\alpha_i}\), write \(X_i^w(p)=\exp(2\alpha_i D(p,w))\) for \(w\in\mathbb Z^d\), with \(D\) the quadratic polarization. The subscript labels the time in this note. Every fixed finite set of distinct monomials
\[
                  \left(\prod_{i=0}^a U_i^{b_i} X_i^{w_i}\right)
                            T_v h_x                             \tag{I2}
\]
has simultaneous independence at a single root outside any prescribed finite set, with all integer powers allowed.

Here is the verification using the proof of RAP. In the zero-shift determinant, the distinct total real times \(\sum_i\alpha_i b_i\) replace \(b\), and the distinct total real weights \(\sum_i\alpha_i w_i\) replace \(w\). Rational independence gives both distinctness assertions for distinct corresponding lists. An integer direction avoiding the finite set of real hyperplanes exists as before. The strict rearrangement and the invertibility of exponential evaluation are unchanged. Hence compact errors exclude bounded multiplication relations off finite sets.

For the shift reduction keep the original \(U_0\) as the descending series variable and use as coefficient variables all \(X_i\) and all \(U_i\) for \(i\ge1\), with the shift relations
\[
           T_v U_i T_v^{-1}
               =e^{-\alpha_i Q(v)} X_i^v U_i,\qquad
           T_v X_i^w T_v^{-1}=e^{-2\alpha_iD(v,w)} X_i^w .
\]
These are formal Laurent variables. The skew domain and Ore arguments of [KF-A](../dimensions_20261227/kernel_freedom.md) apply with all time exponents in \([-t,t]\) and all central exponents in \([-t^2,t^2]\), since multiplying by fixed support enlarges them by \(O(1),O(t)\) respectively. For the removed direction \(e_j\), use the largest exponent of \(X_0^{e_j}\) as the secondary degree. Conjugation by \(T_{e_j}\) preserves this degree in the coefficient division ring, since all new time powers contribute only their own central variables. Conjugation by \(U_0\) still preserves this degree in that ring with \(e_j\)-shifts omitted. The increment on \(U_0^b\) under \(T_{e_j}^l\) is exactly \(lb\). Thus (KF5)–(KF9) have the same coefficient bounds, and the difference-module contradiction of RAP Section 2 applies verbatim. This proves (I2) using only the one original local heat step.

## 3. An ordered family of words and its prefixes

Words below are written as operator products from left to right, so the rightmost factor acts first. Besides the original exact letters \(T_\nu U_0\), \(\nu=0,\pm e_j\), the extra letters are the single \(U_i\), \(1\le i\le a\). For \(K=2^J\), \(J\ge1\), we construct \(K^q\) words satisfying three requirements.

* Each word has length \(O(K)\) and zero net shift.
* The extra lists \((b_i,w_i)_{i=1}^a\) in (I2) are all different.
* The **total number of distinct left prefixes** before occurrences of extra letters in the entire family is \(O(K^q)\). This counts literal prefixes, including partial blocks.

At digit level \(\ell\in\{0,\ldots,J-1\}\) set \(t=2^\ell\). For each \(i=1,\ldots,a\) use \(d\) blocks
\[
        (T_{e_j}U_0)^{c_{ij\ell} t}
             U_i^t
        (T_{-e_j}U_0)^{c_{ij\ell} t},
                \qquad c_{ij\ell}\in\{0,1,2,3\},
\]
one per \(j\), together with an idle block \(U_i^{\delta_{i\ell} t}\), \(\delta_{i\ell}\in\{0,1\}\). Fix the order within each digit. Each block has zero net shift. Moving the left shift across the extra time factor gives the extra weight \(c_{ij\ell} t^2 e_j\) by the displayed conjugation formula. The original powers and weights are unrestricted bookkeeping terms. Products across levels therefore give
\[
       b_i=d(K-1)+\sum_\ell \delta_{i\ell}2^\ell,\qquad
       w_{ij}=\sum_\ell c_{ij\ell}4^\ell .
\]
The counts and distinctness follow by binary and base-four expansion.

Order levels **from largest to smallest from left to right**. Each level has \(2^q\) choices and length \(O(2^\ell)\). There are at most \(2^{q(J-1-\ell)}\) choices of full levels to the left of level \(\ell\). The number of distinct prefixes ending inside that level is therefore bounded by \(C2^\ell 2^{q(J-\ell)}\). Summing over \(\ell\) gives \(O(K^q)\) since \(q>1\). This order keeps repeated residuals from losing an extra factor of \(K\).

## 4. Rank accumulation

Let \(\theta=(n-m)/q<1\), and for a sufficiently large fixed \(D_*>1\) choose a power of two \(D_*R^\theta\le K<2D_*R^\theta\). Write \(L=\lfloor\epsilon R^{1-\theta}\rfloor\). Taking \(\epsilon\) small depending on \(D_*\) ensures that the total propagation of each attempted word, with original letters costing one and extra letters costing \(L\), is at most \(R\) for all sufficiently large \(R\).

Use the original positive word family of [KF](../dimensions_20261227/kernel_freedom.md) of length at most \(R\), numbering at least \(c R^m\) distinct monomials. Multiply each on the left by each word of Section 3. The extra lists are unaffected by this right factor, since the extra words have zero net shift and the right factor uses no extra variables. For fixed extra word the original labels stay distinct by cancellation. Thus by (I2) all these smooth products at one chosen root are independent, before any choice of the matrices \(B_i\).

Let \(\mathcal E\) denote the span in (I1) with \(C_0=2\), and \(\mathcal V\) the span of the rows in \(B_{2R}(x)\). Evaluate the products from right to left. At each extra letter on a linear combination of rows, use its proposed matrix and retain the residual. Only its exact left prefix still acts on that residual, while the proposed row combination continues to the next letter. All rows reached before a residual is taken are within \(B_{2R}(x)\) by the propagation accounting. Hence all the test vectors belong to
\[
                        \mathcal V+\sum_{W} W\mathcal E,
\]
with \(W\) ranging over the counted prefixes. The two dimension bounds yield
\[
                 c_1 R^m K^q\le C_1 R^n+C_2 K^q\dim\mathcal E .
\]
The constants are independent of \(R,D_*,\epsilon\) and the matrices. Fix \(D_*\) large enough that \(C_1 R^n\le c_1 R^m K^q/2\), then choose \(\epsilon\) as above. This proves (I1). \(\square\)

The local exact case also applies to a common reached isometry intertwining a fixed family of positive heat waits with local operators. Take a rationally independent sublist containing the original step, after expressing times as multiples of that step. The extra responses in this proof have no shift multipliers of their own. The conclusion does not require matching any equal-time product.
