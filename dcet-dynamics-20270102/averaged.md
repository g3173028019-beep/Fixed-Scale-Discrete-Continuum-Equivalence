# A one-tick rank criterion for the four-dimensional mixed-time problem

This is a consequence of [GC](geometric-criterion.md) and the phase-packet rank argument. It replaces both geometric tests in GC by the growth of **one scalar statistic** formed from the table. The growth need only be checked on some unbounded sequence of spectral windows. It is unnecessary to know a frequency cutoff for any individual letter or supply geodesic data.

Consider a closed connected smooth Riemannian four-manifold with probability volume and a finite list of smooth real observations whose gradient algebra has full differential rank at one point. Use unit sampling time, or absorb any other fixed positive tick into the metric. Let \(K\) be the positive step on the closed word span \(\mathcal H\), let \(M_i\) denote the corresponding measured multiplications including the blank, and let \(P_\lambda\) be the eigenspace projections of \(L=-\log K\) there. Define
\[
             B(R)=\sum_{\lambda\le R^2}
                         \sum_i\sum_\mu
                     \operatorname{rank}(P_\mu M_iP_\lambda).     \tag{AB1}
\]
An infinite sum means \(+\infty\). Distinct energies are used, not choices of eigenbasis within one level.

**Theorem AB.** Under the stated hypotheses the following are equivalent.

1. A separated directed realization of all mixed stationary words on one nondegenerate compact positive gap interval exists in some finite dimension with bounded jumps and \(\log N_\pi(e^{-u})=o(u)\).
2. \(\liminf_{R\to\infty} B(R)/R^4<\infty\).
3. \(B(R)=O(R^4)\) as \(R\to\infty\).
4. There is a constant \(C\) such that at every reached energy \(\lambda\) the inner two sums of (AB1) are at most \(C\dim P_\lambda\mathcal H\).

In this case the minimum dimension in item 1 is four. A common commuting model exists on any prescribed compact positive gap interval. For a complete band, the stronger two-sided band and complementary norm conclusion of GC also holds. The statistic in (AB1) can be obtained from the stationary **one-tick** table using arbitrarily long records. A comparison matching only the one-tick table is not assumed to reproduce other gap schedules, so we assert no implication from existence of such a comparison to item 2.

## 1. Proof

From the smooth law take the usual Hilbert construction of [HR §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md). One can use real bounded letters instead of probabilities, keeping the unit. Positive integer waits recover all the matrix elements at zero gaps by the moment theorem and heat injectivity. Reversal then gives the Gram form, and the observed operations are intrinsic on its completion. This does not make the microscopic transitions self-adjoint. Rescaling a known or unknown tick multiplies all energies by the same positive number, which does not affect finiteness of the test. An invertible change of the real measured span leaves (AB1) comparable by rank subadditivity.

The implication 1 to 4 follows by applying [SR2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/sumrank.md) to every measured multiplication at cost one. Item 4 implies 3 by ordinary Weyl counting on the ambient four-manifold, and 3 implies 2.

Assume 2. All bounded windows have finite \(B\), by monotonicity. Every original measured multiplication therefore sends each reached eigenspace into a finite sum of such spaces. Starting at the constant yields spectral closure for every differential word. The gradient algebra acts by multipliers on these sums by the double commutator. The full-rank determinant of some four algebra functions has finite spectral support and is nonzero almost everywhere, as in GC2. Consequently we have the regular phase boxes and all their packets from [SV §§2–3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md), since every smooth function of finitely many gradient expressions belongs to \(\mathcal H\) by polynomial approximation.

For any one original letter \(f_i\), any finite list \(t_1,\ldots,t_b\) and fixed phase cutoff \(E>0\), consider the matrix
\[
  \mathcal T_h=
     \left[e^{i(t_j+t_l)hL/2}M_i e^{-i(t_j+t_l)hL/2}\right]_{j,l=1}^b
                      (1_{[0,Eh^{-2}]}(L))^{\oplus b}.
\]
Between input \(\lambda\) and output \(\mu\) this is a rank-one scalar matrix tensored with the corresponding multiplication block, or zero. Thus its rank is at most \(B(\sqrt E/h)\), with **no dependence** on the length or values of the time list.

Choose \(R_j\to\infty\) on which the ratio in 2 is bounded. In each fixed phase box take \(E\) large enough as in SV and set \(h_j=\sqrt E/R_j\). Then \(h_j^4\operatorname{rank}\mathcal T_{h_j}\) is bounded uniformly in every list. The proof of [SV §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md) applies unchanged along this sequence. Explicitly its normalized packets have a uniform Bessel bound on a mesh of order \(h^{-4}\) in each fixed phase box. Testing on the right singular vectors of the numerical geodesic matrix and projecting the corresponding left vectors onto the restricted range bounds the integral of the rank of
\[
         \left[f_i\bigl(\pi G^{t_j+t_l}(x,\xi)\bigr)\right]_{j,l=1}^b
\]
by a box constant times that uniform bound. For the passage from the mesh to the integral only a lower limit is used. The short-wavelength errors need tend to zero only for each fixed list. Here \(G^t\) is the kinetic geodesic flow and \(\pi\) the position projection. Increasing the lists through the rational times proves finite translate rank for almost every geodesic initial state by monotone convergence. Real translations give the same rank by continuity. The finite-dimensional translation space of a bounded signal carries the supremum norm, so the translation group has compact closure. Its continuous one-parameter representation has just finitely many real frequencies. Passing from all velocities to unit velocities is valid because finite translate rank is unchanged by nonzero time dilation. This gives exactly the original-mark criterion in GC. Hence 1 holds, with the claimed sharp cost. \(\square\)

The argument through geodesic trigonometry works verbatim in any dimension \(d\) with power \(R^d\). In arbitrary dimension it gives a purely spectral sufficient condition for those geometric conclusions. It gives a full equivalence to the placement condition in the dimensions and structural classes where the upper construction is known. The new step here is the converse from an averaged subsequence condition on original letters alone, without assuming uniform valence, bounded multiplicities, or an a priori geometric correspondence.


## 2. A dimension-free test on the stationary table

Let
\[
          D(R)=\sum_{\lambda\le R^2}\dim P_\lambda\mathcal H ,
         \qquad \beta=\liminf_{R\to\infty}\frac{B(R)}{D(R)}.
                                                                    \tag{AB2}
\]
The denominator is the exact contribution of the blank to the numerator. A bounded ratio on any unbounded sequence suffices for the argument in §1 since \(D(R)\le C R^d\) by ambient Weyl counting. Conversely item 4 implies \(B(R)\le C D(R)\) at all radii. Thus in AB the test can be made without specifying the power of \(R\), and \(\beta<\infty\) already bounds the supremum of the ratio.

There is a stronger reason for calling this test intrinsic. Suppose we are promised **some** smooth heat realization with full gradient rank at just one point, of unspecified dimension \(d\). Without any spectral support or placement assumption one has
\[
              D(R)\asymp R^d,\qquad
         d=\lim_{R\to\infty}\frac{\log D(R)}{\log R}.              \tag{AB3}
\]
No smooth realization of smaller dimension exists, even without the rank promise on competitors.

For the lower bound choose smooth expressions \(u_1,\ldots,u_d\) with independent differentials at a point and let \(a\) be their gradient Gram determinant. The reached space reduces heat and measured multiplication. On its smooth vectors generator powers are available by spectral calculus, and each smooth multiplier arising in the gradient algebra preserves this space by the double commutator and heat smoothing. It therefore contains all continuous functions of \(u,a\). Take a smooth cutoff \(\chi(a)\) supported where \(a\ge\eta>0\) and equal to one on an inverse coordinate sheet over a small open Euclidean box. Shrink the box as needed. The compact support of the cutoff is covered by finitely many inverse coordinate charts with bounded metric coefficients and volume densities there.

Pack disjoint coordinate cubes of side \(h\) in the chosen box and use smooth functions
\[
                   \chi(a)\,\psi((u-y_j)/h)
\]
with one fixed nonzero compactly supported interior bump \(\psi\) and lower corners \(y_j\). Norms squared are at least \(c h^d\) by the chosen sheet. Dirichlet energies are at most \(C h^{d-2}\) by the finite cover, including differentiation of the cutoff. Supports are disjoint on every sheet. Taking \(h=C'/R\) for a sufficiently large fixed \(C'\) gives a subspace of dimension at least \(c'R^d\) with Rayleigh quotients bounded by \(R^2\). Min–max on the reducing word space gives (AB3). The upper bound and the assertion on competitors follow from ordinary Weyl counting, since the reached spectrum with multiplicities is intrinsic.

The same full-rank promise can be verified in the comparison class where the least smooth dimension is given by [AR](atlas.md). Compute the maximum gradient rank from the stationary law. The span operations and heat generator supply all gradient Gram determinants as vectors from the unit. A smooth determinant is nonzero at some point exactly when its squared norm is positive. Thus the rank is common to all smooth-mark realizations. If \(d_{\min}\) is the least dimension admitting a smooth-mark realization by AR, the full-rank promise holds exactly when that rank is \(d_{\min}\). The forward implication is (AB3). The converse follows by taking a minimizing realization.

**Intrinsic four-dimensional conclusion.** Use AR or a separately established existence proof to verify a smooth-mark realization in dimension four. Verify that the measured gradient rank is four. Now the statement that the entire mixed-interval experiment admits a concentrated finite-dimensional directed placement is exactly the single inequality \(\beta<\infty\) on the fixed-tick law. When finite, its minimum is four. This uses all word lengths and does not claim a finite decision from a finite prefix of the table. At lower measured rank, neither the replacement of the least dimension by the gradient rank nor the full converse from (AB2) is asserted.
