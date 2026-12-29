# Tensor products of arbitrary surfaces at five observations

**Theorem UPT.** Let \(Y\) be a Riemannian product of \(p\ge1\) closed connected smooth factors each of dimension at most two. Use any complete nonconstant finite Laplace band, any prescribed positive spacing, and any finite nonempty positive time list of rational rank \(r\). For each \(n\ge r+p\) and every \(\varepsilon>0\) there is a five-observation realization on the entire lattice \(a\mathbb Z^n\), with one isometry of the **full** smooth \(L^2\) space, such that in a product eigenbasis
\[
        \|U\phi_I\|_\infty\le C_\varepsilon
            \exp\!\left(\varepsilon(1+\lambda_I)^{p/(n-r)}\right).
                                                                    \tag{UP1}
\]
The listed transitions commute globally, are reversible and positive semidefinite, have the entire required cutoffs, bounded jumps, a common positive lower bound on nonzero entries and positive probabilities on all loops and nearest-neighbor pairs. The observed representatives have finite image. All comparisons are exact at the fixed spacing. The constants may depend on the source, band, list, \(n\) and \(\varepsilon\).

For \(p=2\) this gives four coordinates for two independent times with **any one prescribed positive heat smoothing into \(L^\infty\)**, and even global commutation. Arbitrary compressed multipliers in each separate factor are allowed. The count of active modes need not be small and the full band need not be rectangular. The proof uses the small sum of norms of elementary tensor corrections in Section 1. A small operator norm of their sum alone would not give the construction.

## 1. Rectangular shells and the multiplier correction

Choose \(r\) positive generator times \(\tau_a\) as in [FMU §1](../equivalence_20261227b/five_mixed_upper.md) so all required steps are nonempty nonnegative integral sums. Use [FE §§2–3](../equivalence_20261227b/five_max.md) with the common heat-density minimum, the smallest generator time for the absolute heat bound and the strictest cutoff threshold. We retain its parameters \(\delta,\theta_0\), stochastic motion and low labels. Write \(\mathcal C\) for the convex hull of the tuple of nonconstant measured product eigenletters \(f_b\), and choose \(\kappa>0\) so \(\pm\kappa e_b\in\mathcal C\) for every \(b\).

Enumerate factor eigenbases from index one by increasing energy, including the unit. Write \(I=(i_1,\ldots,i_p)\), \(\lambda_I=\sum_j\lambda_{j,i_j}\). Keep as low all nonconstant tensors with
\[
                       m(I)=\max_j(1+\lambda_{j,i_j})<R,
\]
where \(R\) is large dyadic. The high space \(H\) is the orthogonal span of the remaining nonconstant tensors. Use high shell numbers \(q=0,\ldots,W\) with \(2^qR\le m(I)<2^{q+1}R\) for \(q<W\) and all \(m(I)\ge2^W R\) for \(q=W\). Write \(P_q\) for their projections. The primary taper angles increase in \(W\) equal steps from \(\theta_0\) to \(\pi/2\), as in FE. Set \(U_0,V_0\) to the diagonal cosine and sine of this angle on \(H\).

Every omitted ambient energy is at least \(R-1\), so the low heat approximation is unchanged in quality. The low and primary counts are polynomial in \(R\) for fixed \(W\). For a product letter \(f_b\) write
\[
               A^b=M_{f_b}=\bigotimes_{j=1}^p A_j^b .
\]
An absent factor is the identity. For two indices with \(m(I)\ge2m(I')\), a factor realizing \(m(I)\) has separated energies in that factor. Hence (FE2) on that factor and boundedness on every other factor give decay faster than every inverse power of \(m(I)\) in the full matrix entry. The root and secondary cross vectors of (FE7) therefore still have their stated properties. In particular
\[
            \|z_{b,u}\|\le C_N R^{-N}\qquad(N>0)                 \tag{UP2}
\]
uniformly on low indices \(u\). Such a vector is a sum of shell projections of \(A^b\phi_u\) times shell scalars. For an unobserved low index its first-shell part is zero, and for an observed one use smoothness of the fixed products.

The exact required secondary operator on \(H\) is
\[
 B^b=V_0^{-1}(A_H^b-U_0 A_H^b U_0)V_0^{-1},\qquad
 A_H^b=\Pi_H A^b|_H .
\]
For any small \(\eta_0>0\), first choosing fixed \(W\) large and then \(R\) large gives a finite decomposition on \(H\)
\[
       B^b=A_H^b+\sum_{\ell:\,b(\ell)=b}
          t_\ell\,\Pi_H(C_\ell+C_\ell^*)|_H,\qquad
       C_\ell=\bigotimes_{j=1}^p C_{\ell,j},\quad
       \|C_{\ell,j}\|\le1,\quad
               t_\ell>0,\quad \sum_\ell t_\ell\le\eta_0 .         \tag{UP3}
\]
The number of terms is bounded independently of \(R\). To prove it, each \(P_q\) is a sum of at most \(p\) rectangle projections, according to the first factor at or above \(2^qR\), all factors lying below the upper threshold if it exists. For \(q<q'\) the scalar correction on \(P_q A^b P_{q'}\) is
\[
         \frac{1-\cos(\theta_q-\theta_{q'})}
                     {\sin\theta_q\sin\theta_{q'}} .
\]
It vanishes on the diagonal. For \(q'=q+1\) it is \(O(W^{-2})\). Each such rectangular decomposition contains at most \(p^2\) tensor terms with product of norms uniformly bounded by \(\prod_j\|A_j^b\|\). Summing over the \(W\) neighboring pairs costs \(O(1/W)\). If \(q'\ge q+2\), the factor distinguishing the \(q'\) rectangle has energy at least \(2^{q'}R\) in shifted units while its partner is below \(2^{q+1}R\). Its block norm is \(O_N(R^{-N})\) by (FE2) and summing squared entries, also for the infinite last shell. Other factors have bounded norm, and there are only \(O_p(W^2)\) pairs. Normalize each nonzero tensor factor and absorb its norm in \(t_\ell\). The reverse blocks give exactly the adjoints in (UP3). This proves the decomposition.

## 2. Tensor terminal isometries

For each factor use a finite alphabet of scalar tuples whose convex hull contains all the observed single-factor values and whose points lie in an arbitrarily small enlargement of that convex hull about the origin. Use exactly the factor eigenletters occurring in the band, with unit value one added separately. This is the finite alphabet construction of FE §2. If no nonconstant factor letter occurs, use just the unit. By barycentric coordinates, the factor multiplications admit positive effects \(H_{j,\alpha}\) summing to the identity with
\[
                A_j^b=\sum_\alpha d_{j,\alpha}^b H_{j,\alpha}.
\]
For each product of alphabet indices the vector \(D_{\boldsymbol\alpha}=(\prod_j d_{j,\alpha_j}^b)_b\) lies in \((1+\delta/4)\mathcal C\) on choosing the factor enlargements sufficiently small. Indeed for points of the exact factor hulls their products belong to \(\mathcal C\) by independent convex mixtures of actual factor points, with unused product coordinates omitted. Slight enlargements give uniformly small errors by compactness, and \(\mathcal C\) contains a ball about zero. This argument does not require all possible product letters to be measured.

The following rows will each be used with the same scalar terminal coefficient \(F=S^{-r/2}\), where \(S>1\) is as close to one as needed. Choose \(0<\zeta_0<1\) small, then an upper bound \(S_0>1\) close enough to one that
\[
           \frac{S_0^r}{1-\zeta_0}(1+\delta/4)\le1+2\delta .
\]
In (UP3) take \(\eta_0\le\zeta_0\kappa/(2 S_0^r)\). The actual \(S\le S_0\) will be fixed after the support constants.

Take the following finite direct sum of copies of product isometries, restricting each to the high space after it has been defined. The listed weights are squared amplitudes before the path embedding.

* The main copy of weight \(1-\zeta_0\) uses in factor \(j\) the isometry given by all \(H_{j,\alpha}^{1/2}\) in separate output rows. Give the product row the tuple \(D_{\boldsymbol\alpha}/((1-\zeta_0)F^2)\).
* For each \(\ell\) take two copies of equal weight \(w_\ell/2\), \(w_\ell=2t_\ell/(\kappa F^2)\). In factor \(j\) use isometries \(V_{\ell,j},W_{\ell,j}\) into one common row space satisfying \(V_{\ell,j}^* W_{\ell,j}=C_{\ell,j}\). For instance take \(Vx=(x,0)\) and \(Wx=(Cx,(I-C^*C)^{1/2}x)\). The two product copies use all the \(V\)'s and all the \(W\)'s, respectively. Pair equal product row indices in these copies. For letter \(b(\ell)\) put the symmetric two-by-two matrix with off-diagonal entries \(\kappa\) and zero diagonal, and zero for all other letters. These blocks have only the two allowed tuple values \(\pm\kappa e_{b(\ell)}\) after an orthogonal change inside the cell.
* Give the remaining nonnegative weight \(\zeta_0-\sum_\ell w_\ell\) to a product isometry with zero measurement. Omit it if the weight vanishes.

Write \(O\) for any unweighted product isometry in these copies. All measurements above act on the terminal rows only. The norm budget sums to one. With the common terminal coefficient \(F\), the main term gives \(A_H^b\) and the two matched terms give \(\kappa F^2 w_\ell(C_\ell+C_\ell^*)/2\) after compression. This is precisely (UP3).

We specify the choice of row coordinates and their motion. In factor \(j\), take as prescribed local vectors all restrictions of \(A_j^b e_i\) to individual factor intervals of the rectangular partition, for \(i\) in the low factor prefix. There are \(O(R)\) of them, since \(W\) is fixed and each factor has at most linear count. In a main copy put their images first within each separate effect space, followed by the images of the successive coordinate vectors. Orthonormalize, skipping dependencies and padding with zero rows if needed. Interleave the finitely many effect row lists. In a paired copy perform this choice jointly on the images under \(V_{\ell,j},W_{\ell,j}\) of the local vectors and then the two images of each successive coordinate. Take their common closed span as target. For the unused weight use the same prescription with the identity. Thus in every factor its row isometry \(O_j\) satisfies
\[
  O_j e_i\text{ supported through }C(R+i),\qquad
  O_j z'\text{ supported through }CR
             \quad\text{for all prescribed local }z'.           \tag{UP4}
\]
The first assertion can be arranged with a fixed integer bound \(B_0(q+i)\), \(q=\lceil C' R\rceil\). The images of both members of a paired copy use the same row numbering, while the subsequent orthogonal layers can be chosen separately. Since the prescribed high vectors in (UP2) are finite sums of tensor products of these factor vectors, \(Oz_{b,u}\) is supported through \(C R\) on every axis. There is no need to bound the separate norms of summands of \(z_{b,u}\).

Use the adjacent QR schedule [FMU §4.2](../equivalence_20261227b/five_mixed_upper.md) in each separate factor. In column \(i\) the bottom-up rotation on rows \(w-1,w\), \(w>i\), is assigned time \(B_0q+(B_0+2)i-w+1\). A tie or reversal with a later column occurs only on disjoint pairs. The cumulative layer unitaries \(L_{j,v}\), starting at the identity, change by at most one in their row index per layer. By \(v\ge C(R+i)\) the column \(L_{j,v}O_j e_i\) is its signed coordinate at \(i\) permanently. All constants are independent of \(R\).

## 3. Local heat actions on the common slots

For \(I\in H\) the factor counts give \(\lambda_I\ge c(R+\sum_j i_j)\). On this index use an \(r\)-fold cube of paths of length \(l_I=C_0(\lceil R\rceil+\sum_j i_j)\), choosing \(C_0\) large enough for every factor to isolate by \(l_I-1\). On path \(a\) use the symmetric positive semidefinite matrix in [NM §5](../equivalence_20261227b/next_metric.md), with common scale \(\eta=e^{-\tau_* R/4}\), \(\tau_*=\min_a\tau_a\), and desired eigenvalue \(e^{-\tau_a\lambda_I}\). Its profile is
\[
        p_0=1,\qquad p_v=\epsilon_0 e^{-\alpha v}\ (v>0),\qquad
                                S=\sum_{v\ge0}p_v^2 .
\]
Take \(\alpha>0\) sufficiently small, then \(\epsilon_0>0\) small so \(S\le S_0\). The estimate
\[
         l_I\,e^{-\tau_a\lambda_I}\eta^{-1}p_{l_I}^{-4}
                             \le C e^{-c'(R+\sum_j i_j)}
\]
holds for all sufficiently large \(R\). Thus the common-normalization last-edge construction of NM applies. In particular the normalized eigenvector starts at \(S^{-1/2}\), is bounded by \(C p_v\) at every position and equals \(S^{-1/2}p_v\) up to relative error \(O(e^{-c'(R+\sum_j i_j)})\) away from the final position. At that position the ratio need only stay bounded, since \(p_{l_I}\) itself has this exponential smallness. The uniform terminal coefficient on the product is \(F=S^{-r/2}\). The \(r\) motions acting on separate paths commute and have norms \(O(\eta)\).

In each unweighted copy with row map \(O=\bigotimes_j O_j\), put an extra infinite \(r\)-orthant of unmodified paths on the complement \(\mathcal D=(O H)^\perp\) in the product target. These use the same prefix quadratic forms without a final edge or potential, tensoring by the corresponding identity. They have zero measured input. At a depth tuple \(\mathbf v\) with \(v=\max_a v_a\), identify the surviving inputs \(l_I\ge v\) and this complement with the surviving product rows by
\[
            (x,w)\longmapsto\left(\bigotimes_j L_{j,v}\right)(Ox+w).
\]
All excluded columns are isolated on their own signed coordinates, so deleting those coordinate rows gives exactly a unitary map. This argument works even though \(O\) is defined on all first-factor and later-factor coordinates before restricting to \(H\). The omitted low tensors cause no exception to the complement construction.

Conjugate all motions by this one change of rows. At a fixed depth the path diagonals are scalar except for final or penultimate terms on isolated columns. Between consecutive depths the common coefficient uses either the identity or the tensor product of adjacent row changes, restricted to continuing rows. Lost columns were isolated before removal, and the exceptional final edges have both ends isolated. Consequently every row and depth coordinate has bounded displacement. Commutation, positive semidefiniteness and the norm bounds are unchanged. Taking the weighted direct sum from Section 2 gives an isometry \(Q\) of \(H\), intertwining the \(r\) generator heats, with the exact secondary compression \(B^b\) for every letter. All paired terminal rows with identical raw addresses will be in the same cell. The tuple can be diagonalized by the indicated within-cell rotations without changing the propagation in cells.

For a prescribed \(z=z_{b,u}\), at depth \(\mathbf v\) the leading term before restricting rows is
\[
          F\Big(\prod_a p_{v_a}\Big)\left(\bigotimes_j L_{j,v}\right) Oz .
\]
After restriction it has norm at most \(C e^{-\alpha v}\|z\|\) and row coordinates through \(C R+v\) by (UP4). The pointwise error at a row \(\mathbf w\) is at most \(C e^{-c(R+\sum_j w_j+v)}\|z\|\). Indeed each contributing column has \(w_j\le C(R+i_j)+v\) and \(v\le l_I\), and its absolute profile error is bounded by \(C e^{-c'(R+\sum_j i_j)}\). The row norm is at most one and ended columns vanish on the surviving rows. Independently, the exact column of an individual eigenvector has coefficient norm at most \(C e^{-\alpha v}\) on the entire slice, and any of its nonzero rows obeys \(w_j\le C(R+i_j)+v\). This last bound will give (UP1).

## 4. An optimal-radius fold in any number of coordinates

**Lemma UF.** For integers \(1\le h\le k\) there is a map \(\Gamma_{h,k}:\mathbb N_0^h\to\mathbb N_0^k\) of uniformly bounded multiplicity and bounded displacement on neighbors, with
\[
            \|\Gamma_{h,k}(x)\|_\infty\le C(1+\|x\|_\infty)^{h/k}.
                                                                    \tag{UP5}
\]
This exponent is the smallest possible by counting. Coordinatewise floors after fixed additional coarsening preserve bounded multiplicity and may be used to put any fixed adjacency displacement within one cell.

It suffices to pass from \(h\) to \(h+1\), then compose, since the exponents telescope. Sort the entries into \(0\le x_1\le\cdots\le x_h\). This is Lipschitz in sup distance and costs multiplicity at most \(h!\). For \(x_h\ge1\) put
\[
      s=x_h^{1/(h+1)},\qquad y_i=x_i/s^h\in[0,s],\qquad
      T(y)=\operatorname{dist}(y,2\mathbb Z).
\]
Take the floors of the following \(h+1\) nonnegative expressions, and map the zero tuple to zero,
\[
        Z_i=s^h T(y_i)\quad(1\le i\le h),\qquad
        Z_{h+1}=\sum_{i=1}^h s^{i-1}y_i.                        \tag{UP6}
\]
Their sizes are \(O(s^h)\). Their derivatives along the sorted region are bounded on each smooth branch. Indeed \(ds/dx_h=(h+1)^{-1}s^{-h}\). Differentiating \(s^hT(x_i/s^h)\) at fixed \(s\) costs at most one and the other contribution is bounded by \(C s^{h-1}(1+s)s^{-h}\). For the final coordinate use the sum \(\sum_i x_i s^{i-1-h}\) and \(x_i\le s^{h+1}\). The formulas are continuous across the wave corners, so the bounds imply bounded neighbor displacement after floors.

For a fixed output, \(y_h=s\) gives \(Z_{h+1}=s^h+O_h(s^{h-1})\). Thus \(s\) lies in an interval of uniformly bounded length. On each unit branch the derivative of \(s^hT(s)\) has modulus at least \(s^h/2\) for large \(s\), with constant sign. The given floor of \(Z_h\) then allows only boundedly many integers \(x_h=s^{h+1}\) on that branch. The bounded \(s\) case is finite. Fix \(x_h\) and proceed downwards in \(i\). Once \(x_j\) for \(j>i\) are known, the remaining sum in \(Z_{h+1}\) is \(s^{i-1}y_i+O_h(s^{i-1})\), so \(y_i\) again lies in an interval of bounded length. On each unit branch the floor of \(Z_i\) permits only a bounded number of integers \(x_i\), since its slope in \(x_i\) is \(1\) or \(-1\). This proves the multiplicity bound and hence UF. \(\square\)

## 5. Placement, conditional laws and individual eigenfunctions

Write \(k=n-r\ge p\), \(\beta=p/k\). Divide the row coordinates and the depths by a fixed integer \(M_R=\lceil C_5 R\rceil\), using floors and zero-based row indices. Apply \(\Gamma_{p,k}\) to the divided rows only. Append the \(r\) divided depths, coarsen by one fixed factor if necessary and shift one nonnegative coordinate by one to avoid the root. All motions connect equal or neighboring cells of \(\mathbb Z^n\), and there are polynomially many slots per cell, by (UP5) and the fixed number of copies. Paired terminal rows are co-located. For a slot the resulting address \(x\) has
\[
        \|x\|_\infty\le C\left(1+
                \big(\max_j w_j/M_R\big)^\beta+v/M_R\right).     \tag{UP7}
\]
As \(\beta\le1\), on the leading term for \(z\) the right side is \(O(1+v/M_R)\). The error term pays for the full right side. By (FE5), Section 3 and (UP2) this gives
\[
           \sup_x\|(Qz)_x\|/\sqrt{\pi_x}=O_N(R^{-N})\quad(N>0),
\]
absorbing the polynomial slot count. Here \(\pi\) is the common probability of the cells from FE. No coordinates are needed for auxiliary shell labels.

Use the common conditional law of FE §§7–8 with the primary and secondary data above. At the root its covariance estimate for unobserved low inputs still involves just the first-shell submatrix of \(A^b\) with the same scalar from (FE4). Observed products have rapidly small prescribed tails. All remaining changes to the shells have been accounted for in (UP2) and (UP3). The low heat approximation retains the uniform margin over all the generators. On high channels the norms \(O(e^{-\tau_* R/4})\) and polynomial conditional label costs give positive entries with a fixed floor at one sufficiently large \(R\). The mean motion, low heat multiples, primary diagonal actions and secondary commuting actions give commuting stochastic positive semidefinite steps with full cutoffs. The high isometry is \((U_0,QV_0)\) in these channels. The root and secondary cross moments give the full measured multiplier compression, and the pair defect is killed by each generator by (FE7), (FE16). Composing to the listed times gives all positive mixed gaps, and the lattice placement of the finitely many conditional outcomes is exactly FE §8.

Finally for a high product eigenvector of energy \(\lambda_I\) one has \(w_j\le C(R+\lambda_I+v)\) on contributing slots by the factor counts and (UP4). Thus (UP7) and (FE5) imply that the probability-normalization factor on the slice costs at most
\[
             C\exp\!\left[C'\big((\lambda_I/M_R)^\beta+v/M_R\big)\right].
\]
The constant here absorbs \(R/M_R=O(1)\) and is independent of \(R\). The term in \(v\) is absorbed by the \(e^{-\alpha v}\) norm bound, summing over the polynomial number \(O_r((1+v)^{r-1})\) of depth tuples of a given maximum. The label and multiplicity losses are finite constants of the chosen model. By taking \(R\) sufficiently large before the final choice, \(C'M_R^{-\beta}\le\varepsilon\). The finitely many primary and low components can be included in \(C_\varepsilon\). This proves (UP1) and UPT. \(\square\)

The proof uses actual tensor structure of the measured multiplications. The count of eigenvalues alone would not justify (UP3) or the separate row changes. The fold lemma itself has no product or spectral hypothesis.
