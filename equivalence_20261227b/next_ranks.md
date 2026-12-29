# A single point-embedding four-manifold with minimum r plus one for every finite time rank

The metric in [NM](next_metric.md) can be chosen independently of the rational rank, not just the positive list of rank two. For this one target, the only time lists we use are finite lists. A common comparison must implement the entire list and all of its positive compositions. The construction also controls the realization of the second and higher path directions with a common terminal normalization.

## 1. Result

**Theorem NR.** There exists a fixed smooth Riemannian metric on \(S^2\times S^2\) with a fixed embedding complete band \(V\), and with the number of distinct reached pair energies through \(E\) asymptotic to one quarter of its full eigenvalue count, such that for every nonempty finite time list of rational rank \(r\ge1\)
\[
          n_{\min}(V,\text{through five positive-gap observations})=r+1 .
                                                                    \tag{NR1}
\]
The minimum is over separated Euclidean sets with bounded jumps, positive stationary masses, reversible transitions, bounded observed representatives, one unital band isometry and the complete cutoffs. The upper bound uses the full lattice at any prescribed spacing, commuting positive semidefinite reversible steps, positive loops and nearest-neighbor pairs, a positive common floor on the nonzero entries and finite-image labels. The lower bound even rules out a graph with \(|B_D(o)|=O(D^r)\) at one site. Here we claim smoothness for the simultaneous all-ranks statement. For a bounded range of ranks one can use a fixed Gevrey order sufficiently large for that range.

There is an additional order-four conclusion on this same metric:
\[
        r\ \le n_{\min}(V,\text{through four})\le r+1 .           \tag{NR2}
\]
The lower bound also follows from the four-letter record alone by using the large measured coefficients. For \(r=1\) the order-four minimum is one by [CF](../dimensions_20261227/curvature_four.md). The general order-five conclusion uses the common identification and the exact middle multiplication.

## 2. Choosing one density

In the proof of NM replace the Gevrey ball by a sufficiently small open set \(\mathcal U_\infty\) of positive even smooth densities on the round sphere in its usual smooth topology. This is a Baire space. Impose there the same open low-band conditions, including the simple initial odd triple, the cluster gap and point embedding, using the perturbation in NM §1. The choices of arbitrarily small smooth polynomial perturbations and the compact derivative proof for even square coefficients apply without change. For clarity, smooth functions are approximated in every fixed derivative norm by their finite round harmonic expansions. The degree-\(j\) projection has \(L^2\) norm bounded by \(C_k(1+j)^{-2k}\) for every \(k\) by repeated application of the round Laplacian, and a fixed derivative order \(a\) costs at most \(C_a(1+j)^{a+1/2}\) by the rotation estimates of NM §1. Thus even polynomial backgrounds are dense. A pointwise polynomial identity assumed on an open subset can be differentiated in every even polynomial direction as in NM.

Use the probability normalization of [the smooth review](next_review_metric.md), namely probability-normalized functions in the final packet bounds. For each \(r\ge1\), keep \(m_N=\lfloor N^{1/6}\rfloor\), all the same intervals \(I_j\) of (NM2), and choose
\[
               \delta_r=\frac1{24r},\qquad
               D_N=\left\lfloor N^{1/(12r)}\right\rfloor.
\]
Require at arbitrarily large \(N\) that
\[
            \|\mathbf1_{I_j}(L_{\rm surf})f^2\|_2>
                           e^{-2N^{\delta_r}}\quad(1\le j\le m_N).
                                                                   \tag{NR3}
\]
For fixed \(r\) these are open dense unions over \(N\ge N_0\) by NM §2. Indeed the perturbation there now has size \(\varepsilon=e^{-N^{\delta_r}}\), smaller than every inverse polynomial and larger than \(e^{-cN}\) for large \(N\) at every fixed analytic background. Its derivatives through any fixed order tend to zero, since the perturbing polynomial degrees are \(O(N)\) and the norms grow at most polynomially in each fixed differentiability order. The principal output size \(c\varepsilon N^{-2-1/3}\) still exceeds the displayed threshold, with any of the constant factors from probability normalization. The analytic tail estimate is used only at the dense polynomial backgrounds. All terms in (NM4)–(NM5) have the same bounds, including the error \(O(\varepsilon/N+\varepsilon^2)\) before the final division by the energy. No Gevrey-ball norm is required.

Intersect these countably many residual requirements over \(N_0,r\) and the even spectral nonvanishing and simplicity tests. Use one resulting density on both sphere factors and choose the fixed relative scale off all countably many resonances as in NM §3. Take \(\Lambda=5\) and the product band there. Its embedding and active spectral count follow exactly as in NM. In particular the count is \(\asymp E^2\), even though each factor has at most linear active count. The distinct active tensor sums are simple on the reached space.

## 3. Lower bound for every list

Fix a list of rank \(r\), with independent sublist \(t_1,\ldots,t_r\). Suppose the graph growth is at most \(C(1+D)^r\) about one site. Use (NR3) at this \(r\) and put \(D=D_N\). The number of distinct translates using at most \(D\) letters of this sublist, including the empty translate, is
\[
             J=\binom{D+r}{r}=O_r(N^{1/12})=o(m_N).
\]
Choose once and for all \(\ell\) distinct even second-factor eigenfunctions \(\psi_i\), enough that \(\ell J>C(1+2D)^r\) for all sufficiently large \(D\). By [NM §4](next_metric.md), on the space spanned by \(f\otimes\psi_i\) the truncated map \(U^*\mathbf1_{B_D(o)} M_g U\) has operator-norm error \(O_\ell(e^{-c_\ell D})\) relative to the true multiplier. The proof only uses a single listed positive step to extract each fixed input from an observed pair by a polynomial with zero constant term. Its constants are independent of \(N\). This error is \(o(e^{-2N^{\delta_r}})\). The projections onto the first-factor intervals with those \(\ell\) second-factor directions are ordered and disjoint in total energy and give scaled isometries before truncation, since the first-factor output is the same \(f^2\).

The \(\ell J\) translated truncated columns lie in the span of images under \(U^*\) of sites in \(B_{2D}(o)\), by propagation of the measured heat. Their dependence gives a nonzero vector exponential polynomial with at most \(J\) different rates. Over the ordered samples, it has at most \(J-1\) zeros and total variation of its unit directions at most \(\pi(J-1)\), by the Gaussian sign argument in [RT](focus_rank_metric.md). One of the \(m_N\) intervals has no zeros and variation \(o(1)\). Applied to the first unit direction on that interval, summation by parts then bounds the full projected truncated column norm by \(o(1)\) times its smooth scale, contradicting the lower bound of half the scale, exactly as in the [multilinear lower audit](next_review_metric.md). This works also for \(r=1\). It proves the lower half of (NR1).

For (NR2) use the intrinsic weights in [FTS](five_mixed_four.md) for the letter \(f\otimes1\). Each of the disjoint intervals has at most \(O(N^2)\) first-factor lines by the surface Weyl bound. Therefore at least \(m_N\) distinct weights are at least \(cN^{-1}e^{-2N^{\delta_r}}\). For every positive integer \(n<r\), the exponent \(1/(6n)\) in the upper tail required by FTS exceeds \(\delta_r\), so the bound is impossible on these subsequences. For \(r=1\) the minimum over positive dimensions is at least one directly. The upper half follows from (NR1).

## 4. One path per additional generator

For \(r=1\), [FP](five_max_plane.md) and integer powering supply the upper bound. Take \(r\ge2\). Exactly as in [FMU §1](five_mixed_upper.md), choose \(r\) positive generators \(\tau_a\) of which the times in the list are nonempty nonnegative integer combinations. The first of these generators uses the moving factor bases of NM §5. All estimates there are made after fixing the finite list. We check the dimension and normalization for the other \(r-1\) generators.

Use the same rectangular cutoff \(R\), high tensor index \(I=(i,j)\) and length \(l_I=C_0(i+j+1)\) from NM. For each \(a=2,\ldots,r\) use a path to \(l_I\) with the common profile and the last-edge adjustment of NM, for its own desired heat eigenvalue. The common scale is now \(\eta=e^{-\min_a(\tau_a)R/4}\). A single sufficiently small profile decay exponent works since
\(\lambda_I\ge\max(R-1,c(R+i+j))\). Take the amplitude on its positive depths so small that the common squared norm \(S\) of one unnormalized path satisfies
\[
                  S^{r-1}(1+\delta/4)\le1+2\delta
\]
for the fixed positive FE margin \(\delta\). This is possible since \(r\) is fixed before \(R\). The tensor cube on \(I\) has \(r-1\) independent depth indices \((v_2,\ldots,v_r)\) and terminal coefficient \(F=S^{-(r-1)/2}\) independent of the energy and both factor indices. The first generator acts by its scalar heat on the whole cube. The remaining ones act by their path matrices on their own coordinates. Before the changes of rows all of these motions commute, are positive semidefinite, and have norm \(O(\eta)\) on the high space.

At maximum depth \(v=\max_{2\le a\le r} v_a\) apply \(O_{1,v}\otimes O_{2,v}\) to the surviving rows, as in NM §5. The first heat is banded in the two row coordinates. The other heat motions see a common profile except at the last edge and the last two diagonal entries. Any path with a changed coefficient there has maximum depth at least \(l_I-1\), where the corresponding tensor input is already isolated. On all continuing entries the change between consecutive maximum depths is the tensor of two neighboring row changes, with bounded displacement in each coordinate. When the maximum is unchanged the common block is scalar. The absent indices are already isolated, so the restricted frame change is unitary onto its surviving rows. This one simultaneous conjugation preserves commutation.

For a prescribed cross vector \(z\) of (NM9), the row at a depth tuple is the sum of the lead
\[
                  F\Big(\prod_{a=2}^r p_{v_a}\Big)
                         (O_{1,v}\otimes O_{2,v})z
\]
on the surviving slots, and the transformed recurrence error. The displayed term uses only rows \(u_a\le n_a+C+v\) in factors \(a=1,2\), and has norm bounded by \(C e^{-\zeta v}\|z\|\) for the chosen \(\zeta>0\). The same estimate of the omitted input indices as in NM applies after restricting to active slots. To spell out the residual bound, away from the final edges the product of the \(r-1\) corrected profile ratios differs from one by \(O_r(e^{-c'(R+i+j)})\). At those final entries the ratio can differ from one by a fixed amount, since the terminal edge stores a geometric tail. Whenever any such exception occurs the profile itself contributes \(e^{-\zeta l_I}\). Thus the full coefficient error, including the profile factors, is at most \(C_r e^{-c''(R+i+j+v)}\) on each active input. This bound follows directly on the exceptional layers from \(l_I\gtrsim R+i+j\) and \(v=l_I\), and on the other layers from (NM8) and the product estimates. In fact \(i+j\gtrsim R\) on active high pairs by the lower linear count of even energies in each factor. An input can contribute to a particular row only if \(u_1+u_2\le C(i+j)+2v\), and \(v\le C_0(i+j+1)\). The row of the orthogonal map has norm at most one, hence the pointwise residual is bounded by
\[
                    C_r e^{-c'''(R+u_1+u_2+v)}\|z\|.
\]
These estimates imply (FE14) by grouping cubes of side \(\lceil C_5 R\rceil\) in the two row and \(r-1\) depth coordinates, taking floors and translating off the root as in NM §6. The count per cell is polynomial in \(R\) for each fixed list. The low-density approximation uses the full ambient low rectangle. Its cross vector norms decay faster than every inverse power of \(R\).

On the common terminal row set use the tuple \(S^{r-1}O_0 A_H^b O_0^*\) of NM §6 and zero elsewhere. It acts cellwise by the same finite-prefix property. The common terminal coefficient cancels the factor \(S^{r-1}\) on compression. The positivity, conditional laws, exact band cutoff, mixed words and complete lattice follow by the same argument as NM with the above fixed margin. There are \(2+(r-1)=r+1\) coordinates. This proves (NR1). \(\square\)

The proof does not give one common comparison for all time lists at once. It gives a single **smooth target** and band, with each finite list tested on its own common comparison. For the same rank \(r\ge3\), the worst case in smooth dimension four is \(r+2\) by [ML](lead_lists.md). Hence even an embedding band with positive asymptotic density of active pair energies can require strictly less than the worst-case dimension.
