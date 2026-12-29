# From complete visibility on a surface to the lower volume exponents

We combine the quantitative even-spectrum estimates on one surface with the factor structure of the [four-dimensional product](next_ranks.md). This gives stronger ball counts without changing the exact minimum dimension. The integer statement and the weaker quantitative counts of [NO](next_octaves.md) are independent of this strengthening.

## 1. Input estimates and the result

Use the law and small neighborhood of even sphere densities of NO. For all large dyadic \(B\), the following estimates on the even spectrum through \(10B^2\) hold on a single choice of the smooth density. Here \(f\) is the normalized first odd mode, and \(\phi_i\) denote normalized even modes for the probability law.
\[
 \begin{split}
        |\lambda_i-\lambda_j|&\ge e^{-C\log^2 B}\quad(i\ne j),\\
        |\langle f^2,\phi_i\rangle|&\ge e^{-C(1+\log B)^4}.
 \end{split}                                                    \tag{LD1}
\]
For the first assertion use [LSQ](last_spacing.md). For the second, see [the coefficient proof](last_coeff.md) and [the independent derivative proof](last_gap.md). For the stated energy range one can use the coefficient test at the next dyadic parameter 2B, increasing the fixed constant. Only the indicated weaker common bound is used here. Take the intersection with the full-probability event for (NO8), then fix the relative scaling of the factors so every active sum is simple as in NR. These choices precede all time lists.

**Theorem LD.** On one fixed smooth \(S^2\times S^2\) with the embedding complete band through energy 5 and with one quarter of the full asymptotic count in the active pair space, the least Euclidean placement dimension through five is exactly \(r+1\) for every nonempty finite positive time list of rational rank \(r\). Moreover, in every comparison with the hypotheses of NR,
\[
 \begin{array}{ll}
    |B_D(o)|\ge cD^{r+1/2} &\text{at every sufficiently large radius},\\
    |B_D(o)|\ge c'D^{r+2/3} &\text{along unbounded radii when }r\ge2 .
 \end{array}                                                     \tag{LD2}
\]
If \(a\le r\) of the prescribed times are rationally independent with every nonzero integer linear form of coefficient size at most \(T\) bounded below in absolute value by \(e^{-CT}\) for large integers \(T\), then
\[
                   |B_D(o)|\ge c''D^{\,r+a/(a+1)}
                            \quad\text{at every large radius}.    \tag{LD3}
\]
Constants and the onset may depend on the list, comparison and center. The uniform exponent in (LD3) applies in particular for \(a=r\) with rationally independent real algebraic times. It holds with \(a=2\) for any independent pair with a finite irrationality exponent for its ratio. No optimality of the nonintegral powers is claimed. For \(r=2\) the unconditional lower powers are \(5/2\) and \(8/3\), respectively.

## 2. An input estimate for arbitrary sums

Use the second sphere, whose fixed rescaling preserves (LD1) up to constants, and choose \(k=\lfloor c_0 B^2\rfloor\) distinct even eigenlines in its scaled energy interval corresponding to \([B^2,2B^2]\) on the original surface. This many exist by the two-dimensional Weyl asymptotic for the quotient, for a sufficiently small fixed \(0<c_0<1\). Write \(\mu_i\) for their energies, \(h\) for the normalized first odd probe of the second sphere and \(L_2\) for its nonnegative Laplacian.

Suppose \(k\) nonempty time sums \(s_j\le C_1 T\) of listed letters have gaps at least \(e^{-C_1 T}\), with \(T\asymp B^{2/a}\) for a fixed \(1\le a\le r\). On the span
\[
                    W=\operatorname{span}\{ e^{-s_jL_2}h^2\}
\]
the inverse coefficient estimate is
\[
               \sum_{j=1}^k |c_j|\le e^{C_2 T B^2}
                           \left\|\sum_{j=1}^k c_j e^{-s_j L_2}h^2
                           \right\|_2 .                           \tag{LD4}
\]
Indeed use the \(k\) projections as rows. Divide out the square coefficients at cost \(e^{O(\log^4 B)}\). The normalized exponential determinant estimate of [JI](five_joint_filters.md), with times bounded by \(C_1T\) and energies by \(C_3 B^2\), bounds each deleted-minor ratio of the normalized determinants by \(e^{O(TB^2)}\). The restored factors cost at most
\[
                  (k-1)!\exp((k-1)(C_1T+C\log^2 B)).
\]
Their logarithm is \(O(TB^2)\) since \(k\asymp B^2\) and \(T\asymp B^{2/a}\). The remaining conversion to the coefficient one-norm costs only a polynomial factor. Thus \(\dim W=k\), and (LD4) follows.

Take the genuine observed pair \((f\otimes h)(1\otimes h)\). Positive propagation at each \(s_j\) sends it after identification to \(e^{-s_j\lambda_f} U(f\otimes e^{-s_j L_2} h^2)\). Boundedness of the two observed representatives and stochasticity give
\[
  \|U|_{f\otimes W}\|_{2\to\infty}\le e^{C_4TB^2},\qquad
  \|\mathbf1_{(B^6,\infty)}(L_2)|_W\|
                            \le e^{-c_1B^6+C_4TB^2}.
\]
The second estimate uses the minimum listed positive time, as each sum is nonempty. Here \(TB^2=O(B^4)\), including at \(a=1\). The energy \(B^6\) replaces the smaller upper cutoff in NO.

## 3. Rank counting and existence of the required sums

Take \(D=\lceil C_5 TB^2\rceil\) with \(C_5\) large enough for the stationary exponential tail of one lazy gapped step to dominate the first bound above. Choose a dyadic \(Q\) between \(B^{5r+8}\) and twice that value. The upper-scale test (NO8) has order \(Q\) windows, more than any fixed multiple of \(D^r\), each with square norm at least \(e^{-9\log^2 Q}\), and energy gaps much larger than \(B^6\). Here square norm means the norm of the projection of \(f^2\). The projection of multiplication by \(f\otimes1\) from \(f\otimes W\) onto each corresponding first-factor window and second-factor frequencies through energy \(B^6\) is a scaled near isometry by the second bound after (LD4). The windows are disjoint in enclosing full energies. Truncation to the radius-\(D\) ball on the measured side costs \(O(e^{-c'D})\) in norm, negligible relative to every window scale.

The variation estimate in [NG §6](next_review_gevery.md) therefore supplies
\[
               |B_{2D}(o)|\ge k\binom{D+r}{r}
                         \gtrsim D^{\,r+a/(a+1)}.               \tag{LD5}
\]
Indeed \(D\asymp B^{2+2/a}\) while \(k\asymp B^2\). The translates here use the entire independent sublist of rank \(r\). Only the earlier input interpolation was restricted to \(a\) generators. The exactness of the multiplier compression and the positive-gap identities is unchanged.

For the hypothesis of (LD3) take all nonnegative integer sums with the \(a\) chosen coefficients in \([1,\lceil B^{2/a}\rceil]\). Select \(k\) of these. This works also for \(a=1\) with no additional hypothesis. Consecutive dyadic \(B\)'s give \(D\)'s of bounded ratio, proving the assertions at every large radius. The number-field argument for the algebraic case uses a fixed integer to clear denominators. The other conjugates are \(O(T)\), so the nonzero integer norm gives a polynomial lower bound.

For any pair with irrational ratio select an unbounded sequence of reduced approximants \(p/q\) of error at most \(q^{-2}\), as in NO §5. Use the largest dyadic \(B\le q/4\) so \(q/8<B\le q/4\). The \(B^2\) sums with both coefficients in \([1,B]\) have separations at least \(c/q\): for a nonzero second coefficient difference the residue of its product with \(p\) is nonzero modulo \(q\), and replacing \(p/q\) costs at most \(1/(4q)\) before rescaling by the first time. With zero second difference the result is immediate. Taking \(T=B\) proves the second part of (LD2). The upper construction of NR applies to this one chosen density. This completes LD. \(\square\)

## 4. A sharp input-side exponent

For an independent list of length \(r\) satisfying the form bound of (LD3), the exponent \(r/(r+1)\) in the input dimension is optimal for the chosen single-factor input family in the following sense. For accuracy \(e^{-D}\), include all its positive-sum columns up to time \(D^{1/(r+1)}\), and then include the smooth second-factor spectral space through energy \(D^{r/(r+1)}\). There are \(O(D^{r/(r+1)})\) directions by the sum count and the surface Weyl law. All later columns have residual at most \(e^{-D}\|h^2\|\). This is [ER](mixed_endpoint_rank.md) in dimension two. Conversely (LD4) gives order \(D^{r/(r+1)}\) singular directions at accuracy \(e^{-C D}\) along comparable scales. Changing the accuracy constant by a fixed factor leaves the exponent unchanged. Thus this particular product-input argument cannot yield a larger exponent by increasing only the list of second-factor samples. It imposes no such ceiling on other methods of proving volume growth.
