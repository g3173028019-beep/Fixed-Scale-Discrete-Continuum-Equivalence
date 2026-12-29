# A short finite-support argument using equal-length schedules

Take [LCG](line_continuation_germs.md) as input. This is an independent route to the finite-support step of [the line obstruction](line_operator.md). It needs just \(q+1\) placements of one marked letter in a common heat length, where \(q\) is the finite rank of \(W=K E\) over \(\mathbb C(F)\). Here \(E\) is the algebraic span of the evaluation rows, \(K\) the fixed heat step and \(F\) the first positive eigenprobe of the effective interval. Use complexified spaces. We have \(K E\subset E,\ F K E\subset E\), and \(\dim(E/W)<\infty\) by [RL1](review_lead_line.md).

**Theorem IS.** Every vector in \(E\) has finite spectral support. Moreover \(W=E\) is the algebraic sum of all reached eigenlines. If \(d=-\operatorname{ord}_{z=0} F\ne0\), then \(d>0\), and \(M_F\) has bandwidth \(d\) at high indices with a nonzero extreme entry from every high \(n\) to \(n+d\).

## 1. The triangular calculation needed here

Use the energy indexing of LCG. At all sufficiently high indices,
\[
                   \nu_n=\omega^2((n+c)^2-h^2).                 \tag{S1}
\]
For a fixed one of the finitely many continuation rows there, write \(y_n(u)=\alpha_n\langle\phi_n,u\rangle\) in the eigenbasis, taking the coefficient linear in \(u\). By (G2) of LCG, for a heat vector \(u\) this sequence has a Gaussian tail. The coefficients at \(z^{-l}\) in the normalized continued germ are
\[
               (T y(u))_l=\sum_{n\ge l}d_{n,n-l}y_n(u),
                 \qquad d_{n,0}=1,\quad |d_{n,j}|\le C^j        \tag{S2}
\]
for all large \(l\), by (G3) of LCG. The same triangular matrix works for all the rows. At either end the Laurent expansion of \(F\) used below is the same, by the inversion symmetry of the interval phase.

On any sufficiently high tail \(T\) has a triangular inverse with the same type of bound. Expanding the entry of offset \(j>0\) in the strictly upper part gives products over compositions of \(j\), at most \(2^{j-1}\) of size at most \(C^j\). The resulting matrices act by absolutely convergent sums on sequences with Gaussian tails. Identities required only at high indices can be used after increasing the initial index by any fixed finite amount.

Let \(P(F)\) be a nonzero polynomial expression, with Laurent series starting at \(a_P z^{-d_P}\), where \(d_P\) is signed. In the \(y\)-coordinates its action on these negative coefficients is triangular with shift:
\[
       (H_P y)_n=\sum_{l\ge n-d_P} C^P_{n l} y_l,\qquad
       C^P_{n,n-d_P}=a_P,\qquad
       |C^P_{nl}|\le C_P^{\,1+l-n+d_P}.                         \tag{S3}
\]
Indeed Laurent multiplication has this support and geometric bound, and conjugation by \(T,T^{-1}\) preserves the first coefficient and the bound up to a changed constant by ordinary convolution. No lower-index or logarithmic ambiguity enters at sufficiently negative powers by LCG. If \(u,P(F)u\) are both heat vectors then \(y(P(F)u)=H_P y(u)\) on the tail because the operations in LCG preserve this polynomial identity. More generally \(\sum_i P_i(F)u_i=0\) for heat vectors \(u_i\) implies \(\sum_i H_{P_i}y(u_i)=0\) on the tail. The individual products in the latter assertion need not be heat vectors.

## 2. One field dependence suffices

Put \(B=q+1\). Choose a fixed integer \(N\) with \(N-B>8B(1+|d|)\), and set
\[
        W_0=\{u\in W:F K^b u\in W \text{ for }1\le b\le B\}.
\]
This is of finite ordinary codimension in \(W\): every indicated product is in \(E\), so there are only \(B\) maps to the finite-dimensional \(E/W\). For any \(u\in W_0\), the \(B\) heat vectors \(K^{N-b}M_F K^b u\) lie in \(W\). Finite field rank gives polynomials \(P_b\), not all zero, such that
\[
                  \sum_{b=1}^B P_b(F) K^{N-b}M_F K^b u=0.       \tag{S4}
\]
Omit zero polynomials. Write \(D_b=d_{P_b}\), \(D=\max_b D_b\), and choose \(b_*\) among \(D_b=D\) to be the **largest** such \(b\) if \(d>0\), the **smallest** if \(d<0\). These choices use the signed orders and allow constant polynomials.

Suppose \(u\) has infinite spectral support. A fixed continuation row has \(y_n=y_n(u)\ne0\) for infinitely many \(n\) by the finite detecting family in LCG. Choose arbitrarily large \(k\) with
\[
       y_k\ne0,\qquad |y_m|e^{-\tau\nu_m/2}
                      \le |y_k|e^{-\tau\nu_k/2}\quad(m\ge k).    \tag{S5}
\]
These indices exist by maximizing the weighted sequence on successive tails. No lower bound on the detecting coefficients is assumed.

Use (S3) first on the heat-vector equality defining \(F K^b u\), then on (S4), at output \(n=k+d+D\). Write \(C^F\) for the matrix entries of the bare multiplier and \(a_F\ne0\) for its leading coefficient. We obtain
\[
     0=\sum_b\ \sum_{\substack{l\ge k+d+D-D_b\\ m\ge l-d}}
           C^{P_b}_{n l} C^F_{l m}\,
           e^{-\tau((N-b)\nu_l+b\nu_m)}\, y_m.                 \tag{S6}
\]
All inputs are at indices at least \(k\). The summand \(b=b_*,\,l=k+d,\,m=k\) is nonzero. We show the entire remaining sum is smaller in absolute value for all sufficiently large \(k\) in (S5).

Write \(l=k+d+v,\ m=k+w\), so \(w\ge v\ge D-D_b\ge0\). After dividing by the absolute value of the designated summand and using (S5), the remaining terms are bounded individually by
\[
     C_0^{\,1+w}\exp(-\tau J),\quad
     J=(N-b)(\nu_{k+d+v}-\nu_{k+d})
        +(b-\tfrac12)(\nu_{k+w}-\nu_k)
        +(b_*-b)(\nu_{k+d}-\nu_k),                             \tag{S7}
\]
with one finite \(C_0\) for the finitely many polynomials in (S4). Indeed the two offsets in (S3) are \(v-(D-D_b)\) and \(w-v\), whose sum is at most \(w\). For high enough \(k\), (S1) gives
\[
  \nu_{k+d+v}-\nu_{k+d}\ge\omega^2 k v,\quad
  \nu_{k+w}-\nu_k\ge\omega^2 k w,\quad
  \omega^2 k |d|\le|\nu_{k+d}-\nu_k|\le3\omega^2 k |d|.
\]
At \(D_b=D\) the last term of \(J\) is nonnegative, and is at least \(\omega^2 k\) if \(b\ne b_*\). At \(D_b<D\) one has \(v\ge1\), so the first term more than pays for the possible loss \(3B\omega^2 k|d|\) by the choice of \(N\). Hence \(J\ge\omega^2 k w/2\) whenever \(w\ge1\), and \(J\ge\omega^2 k\) for each undesignated term with \(w=0\). For each \(w\) there are at most \(B(w+1)\) choices. The sum of these relative bounds tends to zero by a geometric series. This contradicts (S6) and proves finite spectral support on \(W_0\).

## 3. Passing to all rows and the signed extreme shift

The finite-support part of \(W\) contains \(W_0\), has finite ordinary codimension and is \(K\)-invariant. The characteristic polynomial on the finite quotient thus sends each member of \(W\), when applied to \(K\), to finite spectral support. There are only finitely many multiplier roots of this nonzero polynomial. Injectivity of \(K\) and finite multiplicities show every member of \(W\), then of \(E\), has finite spectral support. On any such vector the inverse heat on its support is a polynomial in heat, so \(KE=E\). By density and finite interpolation \(E\) contains every individual eigenfunction. Thus \(M_F E\subset E\).

For high \(n\), the finite expansion of \(F\phi_n\) has highest index exactly \(n+d\). Indeed if any higher index occurred, a row detecting that highest index would have a lower power of \(z\) than allowed by multiplication of the germ of \(\phi_n\) by \(F\), contradicting (S2)–(S3). A row detecting \(n\) gives a nonzero leading coefficient at \(n+d\), proving equality. If \(d<0\), applying the upper bound to \(n+d\) contradicts the nonzero reverse entry forced by self-adjointness. Thus \(d>0\). The reverse bound also gives the lower edge of the bandwidth, since each exceptional low column has finite support. This proves IS. \(\square\)

All spectral comparisons above are on the smooth reached space. The single identity (S4) is over the rational field of a measured multiplier. The polynomials in that identity do not require inserting simultaneous products at sites. For the passage from this finite-band conclusion to the spatial obstruction use the displacement filters in [the operator proof](line_operator.md).
