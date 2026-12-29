# Reading off the rank from words, without a search over discrete models

## 1. The rank visible at one step

The operator-ideal characterization in [the endpoint construction](audit_compact_endpoint.md) and [the variable-rank extension](atomic_endpoint_review.md) concerns an infimum over competing atomic systems. There is also a direct dimension test on the canonical reached space. It does not require knowing the number of sites or performing that infimum.

Suppose the positive-gap data on an abstract unital real band admit at least one smooth compact connected heat realization at a known \(\tau>0\). Let \(T,A_f,\mathcal H\) be obtained from the records as in [the reverse theorem](reverse.md), \(H=-\tau^{-1}\log T\), and \(f_1,\ldots,f_b\) a real basis of the nonconstant part. Form the operator matrix
\[
           C_{ij}=-\tfrac12[[H,A_{f_i}],A_{f_j}].
\]
It is initially defined on the reached smooth core. The existence assumption implies all entries extend boundedly and commute. For an index set \(I\subseteq\{1,\ldots,b\}\) put \(C_I=(C_{ij})_{i,j\in I}\). Define
\[
         m_q=\sum_{|I|=q}\langle 1,\det(C_I)1\rangle ,
            \qquad 1\le q\le b,\qquad m_0=1.
\]

**Theorem Q.** In every smooth realization with probe tuple \(F=(f_i)\), the maximum of \(\operatorname{rank} dF\) is exactly
\[
                        \max\{q:m_q>0\}.
\]
More generally put \(D_q=\sum_{|I|=q}\det C_I\). The volume fraction where the differential rank is at least \(q\) is the vector-state mass of the positive spectral part of \(D_q\). Both assertions hold when the reached space is a proper subspace of the full smooth \(L^2\). A common unknown rescaling of time changes the \(m_q\) by nonzero factors but does not change the answer.

**Proof.** In a smooth realization the reached space reduces the heat operator and actual multiplication by each probe, by source injectivity as proved in Chapter 6. Therefore it reduces the bounded extensions of the displayed double commutators as well. On smooth functions their entries are the pointwise Gram matrix \(G_{ij}=\langle df_i,df_j\rangle\). The determinants are ordinary determinants of matrices of commuting functions. In the unit vector \(\det C_I\) has mean \(\int\det G_I\,d\mu\). The elementary symmetric polynomial of order \(q\) of the nonnegative eigenvalues of \(G\) is exactly the sum of these principal minors. It is positive precisely at rank at least \(q\). Since this rank condition is open and smooth volume has full support, its positive integral detects nonemptiness. The assertion on the distribution is the bounded spectral calculus of the same multiplication operator. \(\square\)

There is a simpler interpretation if only a few weights are required. For example \(m_4>0\) precludes every smooth realization of dimension one, two or three. The condition \(m_5=0\) identifies the maximum visible rank as four when combined with \(m_4>0\). A smooth five-dimensional manifold carrying only four visible coordinates can pass this same test. The test alone does not prove four-dimensional existence.

## 2. From a single function to derived rank

Repeat the construction for any finite tuple in the differential algebra generated from \(A_f\) by ordinary products, real linear combinations and double commutators (1) of [the reverse theorem](reverse.md). The same proof works since all derived multipliers are bounded smooth functions in any smooth realization. Let \(d_\infty\) be the supremum of the positive-minor ranks so obtained. It is an intrinsic lower bound for the dimension of **every** smooth realization. Under the spanning hypothesis of Theorem V it equals the dimension of the recovered base, even if no initial tuple has full differential rank.

For example a scalar first eigenfunction gives initial rank one on any connected Riemannian manifold. Under the generic conclusions of [the scalar chapter](curved_scalar.md), the tuple formed from \(h_{j+1}=\langle df,dh_j\rangle\) is immersive away from its critical set, so the derived rank is the full manifold dimension. The difference between initial and derived rank is why the size cost of matching a short observation list, the number of functions measured at any given instant and the dimension identifiable by all positive waits may be different.

In a **given** reversible discrete model one computes the commutator after compression to the reached space. Substituting the original site multipliers and a matrix logarithm on the full space can be undefined and can give the wrong expression even on common test vectors. The four-dimensional rank here is a property of the observed representation. When a smooth realization exists, the rank formula and the obstruction and construction in [the countable boundary chapter](countable_boundary.md), [the endpoint note](audit_compact_endpoint.md) and [the independent verification](audit_variable.md) give two different methods of obtaining the maximum initial rank. The second method optimizes over actual countable atomic systems and measures their multiplication errors.

## 3. An exact spatial consequence on the examples

In [the 27-mode family](curved_local.md), the initial tuple contains the real and imaginary parts of four phases. Their differential rank is forced to be four by the harmonicity and flow argument there even though the full cometric initially retains a free parameter. The corresponding \(D_4\) test cannot distinguish different values of that parameter by mere positivity, but it excludes a lower-dimensional base. The delayed scalar in that construction then fixes the last parameter in dimension four. The finite example itself compares a prescribed list; the canonical all-word criterion here is applied to each smooth completion separately. The finite chain cannot reproduce all waits of that completion.

For the countable square-torus examples the positive-gap data already give the exact coordinate Gram matrix. Using \(f_{2j-1}=\cos x_j,\ f_{2j}=\sin x_j\) on the torus of radius \(R\) produces four rank-one blocks, each with nonzero eigenvalue \(1/R^2\). Thus
\[
       1+m_1 t+m_2 t^2+m_3 t^3+m_4 t^4=(1+t/R^2)^4,\qquad
       m_q=0\quad (q\ge5).
\]
This equation uses the unscaled sine and cosine normalization. With probability-orthonormal coordinates replace \(1/R^2\) by \(2/R^2\). In particular the rank-four conclusion can be extracted without recovering the stationary spectrum outside the reached space. It agrees with the lower bound from the Lorentz criterion despite the fact that the bounded-degree model need not be an optimizer there.
