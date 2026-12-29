# Exact dimension profiles of embedding bands

Use a closed connected Riemannian manifold with probability volume, positive Laplacian \(L\), and its complete band \(V=\mathbf1_{[0,\Lambda]}(L)L^2\), including \(1\) and at least one nonconstant. Denote by \(n_q\) the least **positive** Euclidean dimension for the [mixed comparison](../equivalence_20261227b/five_mixed_lower.md) through \(q\) observations. There is one unital identification of the band, bounded labels, positive stationary masses, reversible Markov steps, and the entire required spectral cutoff for every step. Each gap is any nonempty composition from the given positive times. Jumps are bounded, spacing is any prescribed positive number. A finite list has rational rank \(r\). Full cutoff for time \(t\) means the spectral subspace on \([e^{-t\Lambda},1]\). The action and every word through the stated order are required, allowing arbitrary choices on the unobserved part consistent with the protocol.

**Theorem P1.** For every \(d\ge2\) and \(m\in\{1,2,\ldots,\infty\}\) there is a single smooth \(d\)-manifold with a complete point-embedding band such that, for every finite nonempty list,
\[
                          n_4=n_5=\min(r,m).                    \tag{P1}
\]
For each infinite compact set of positive times, requiring a uniform jump bound, its minima are \(n_4=n_5=m\). For finite \(m\) one common comparison in dimension \(m\) works on any prescribed compact interval in \((0,\infty)\). The source is chosen before the times, the comparison after them. One can take \(m=2\) with a real analytic metric.

**Corollary P2.** For each fixed finite list the following positive integers all occur as minima through five on complete embedding bands in the indicated smooth dimensions.

| Dimension and rank | Attained integers |
|---|---|
| \(d=1\) | \(1\) |
| \(d\ge2\) | every \(1,\ldots,r+1\) |
| \(d\ge4,\ r\ge3\) | every \(1,\ldots,r+2\) |

These rows give exhaustive positive ranges at \(d=1\), at \(d=2\), at \(r=1\), and at \(d=4,\ r\ge3\), using the earlier general upper bounds. They assert attainability elsewhere. At fixed \(d\ge2\) all positive integers already occur through **four** if one can vary the rank. Neither topological embedding nor fixed positive spacing ties the minimum to \(d\) in these records.

The main new steps are an intrinsic condition under which four and five have the same sharp dimension, [a family with matching two-sided decay](product_weights.md), and the finite-dimensional extension in §4. The change \(r\to r+1\) under **enlarging the cutoff on the same smooth metric** is proved in [the several-factor argument](product_sorted.md). For compact times or large finite rank, [the sparse product theorem](product_sparse.md) gives the exact minimum for arbitrarily many PW spheres with real exponents. Add the largest one or two exponents allowed by the cutoff and round up once.

## 1. A criterion using the reached pair space

Form the intrinsic reducing space and compressed multiplications
\[
 H=\bigoplus_\lambda Z_\lambda,\qquad Z_\lambda=\operatorname{span}\{\Pi_\lambda(uv):u,v\in V\},
             \qquad A_b=\Pi_H M_b|_H,\quad b\in V .
\]
The spaces and actions here are up to isometry. Four gives the joint Gram measures of the pairs and their heat translates, with \(V\subset H\) from the unit. Five gives the forms of \(A_b\) on the same dense propagated pairs, by pairing across the middle insertion. These reconstructions are the multilinear version of [FM §2](../equivalence_20261227b/five_mixed_lower.md). In particular the hypotheses below can be tested on this record. For a real orthonormal basis \(f_1,\ldots,f_l\) of \(V\ominus\mathbb R1\) use the basis-independent weights
\[
              w_\lambda^2=\sum_{i,j=1}^{l}\|\Pi_\lambda(f_i f_j)\|^2 .
\]
Define \(p_*\) to be the least positive integer \(n\) with
\[
              w_j^*\le C\exp(-c j^{1/n})\qquad(j\ge1),          \tag{P3}
\]
or infinity if none exists. The star denotes decreasing rearrangement over distinct energies, padded by zeros if necessary.

**Theorem P3.** Suppose that for a finite \(E_*\ge\Lambda\),
\[
       A_b\mathbf1_{(E_*,\infty)}(L)H\ \subset V
                      \qquad(b\in V\ominus\mathbb R1).          \tag{P4}
\]
For each \(n<r\), existence in dimension \(n\) through five is equivalent to (P3) with that \(n\). The same equivalence holds for every \(n\) on an infinite compact set of positive times with a uniform jump bound. If, in addition,
\[
               \sum_{\lambda\le E}\dim Z_\lambda=O(1+E),       \tag{P5}
\]
then \(n_4=n_5=\min(r,p_*)\) for every finite list. All upper comparisons can have commuting positive semidefinite steps, finite-image observed labels and full lattices with a common positive floor on positive entries.

**Proof.** Necessity below rank and for infinitely many times is [FTS §1](../equivalence_20261227b/five_mixed_four.md). To recall the mechanism, the measured images of the rows of a support ball \(B_D(o)\) span a space \(E_D\) mapped into \(E_{D+1}\) by each heat. Polynomial translates up to length \(D\) give \(\binom{D+r}{r}\) distinct time sums. A vector with \(k\) different energies has translate rank the lesser of \(k\) and the number of times, by the zero bound for real exponential sums. Thus for \(n<r\) the whole of \(E_D\) lies on \(O(D^n)\) energies, by Euclidean packing at radius \(2D\) and a generic combination of a finite basis. For infinitely many times use length one and the same packing with a uniform jump bound. Each pair product has an approximation in \(E_D\) with error \(O(e^{-c D})\), by the stationary tail from the gap and boundedness of the measured products on the sites. Rearranging proves (P3).

For sufficiency under (P3), use exactly the diagonal high slots and conditional law of [FTS §§2–4](../equivalence_20261227b/five_mixed_four.md), taking the auxiliary cutoff above \(E_*\). This works on a compact interval containing the times. To obtain a finite-list comparison in dimension \(r\) under (P5), use the moving coordinates in [FMU §5](../equivalence_20261227b/five_mixed_upper.md), restricted to the high part of \(H\) as in [FMA](../equivalence_20261227b/five_mixed_active.md), with exponent one. For \(r=1\) the same argument has no path variables. Orthogonalize the ordered blocks (U8) with \(F=I\) to make the first heat banded and the high pair products supported on a fixed prefix. Group a fixed number of consecutive coordinates into each cell along a half-line, away from the root. Then (U7) follows from this prefix property, and §5.3 there applies unchanged. Use the positive generator for commensurable times and integer powers. A finite pair spectrum needs only the low cubature of FMA.

Here is the extra verification for the fifth insertion in **both** constructions. In the low part use all smooth low modes with orthonormal labels \(Y_i\) and the exact third tensor. Choose the eigenbasis adapted to \(H\). In the high part use the stated isometry \(Q\) to slots with centered orthonormal signs \(C_a\) in each cell \(x\), with the FTS tilt
\[
           1+\sigma^{-2}\sum_{p\le q\le l,a}
                \frac{(Q\Pi_{\rm hi}(f_p f_q))_{x,a}}{\sqrt{\pi_x}}\,
                           T_{pq} C_a .                          \tag{P6}
\]
Here \(\pi_x\) is the mass of the cell, \(T_{pq}=V_pV_q-\delta_{pq}\) are the orthonormal centered quadratic auxiliary variables on the low side, and \(\sigma\) is the auxiliary coefficient in the low labels [FE (FE15)](../equivalence_20261227b/five_max.md). The tilted density lies between \(1/2\) and \(3/2\) at a large enough cutoff. If \(p\le l\), then
\[
 \mathbb E_x(Y_p C_a C_b)=0,\qquad
 \mathbb E_x(Y_pY_i C_a)=
 \begin{cases}
      (Q\Pi_{\rm hi}(f_p f_i))_{x,a}/\sqrt{\pi_x},&1\le i\le l,\\
      0,&i>l .
 \end{cases}                                                    \tag{P7}
\]
Indeed the tilt adds a third sign to the first expectation, so its correction vanishes. For the second, the low quadratic auxiliaries pair only with their own unordered observed pair. With the unit in place of \(Y_i\), orthogonality gives zero.

The isometry \(U\) from \(H\) uses the low labels and the high counting slots divided cellwise by \(\sqrt{\pi_x}\). By (P4), the two identities (P7) and the low third tensor give \(U^*M_{Uf_p}U=A_{f_p}\) on \(H\). The FTS pair discrepancy \((Uu)(Uv)-U(uv)\) is killed by every step. Therefore each inward positive gap propagates the correct outer pair, and the middle insertion between the two propagated pairs is exact. Padding by the unit covers shorter words. The laws and transitions did not change, so the strict complementary cutoff bounds and all positivity estimates are those of FTS or FMU. This proves P3. \(\square\)

The finite-energy support assumption (P4) is stronger than compactness of the compressed multipliers. In particular it should not be imposed on a dense infinite strip in a tensor product.

## 2. Sources for every profile

Take \(S^2\) with the complete band through \(5/2\) from [PW](product_weights.md) with \(p=m\) for \(2\le m<\infty\). Write \(\mathcal E\) for the even sector, \(\mathcal F\) for the odd first triple. Here \(H=\mathcal E\oplus\mathcal F\) by square visibility and even simplicity. The even-to-even high entries of every observed nonconstant multiplication vanish by parity, and multiplication on even inputs projects into \(\mathcal F\). Thus (P4) holds. Round comparison gives (P5), and (PW1) gives \(p_*=m\). For \(m=\infty\) take the logarithmic example of [LD](../equivalence_20261227b/last_density.md). Its order \(B^2\) even levels through \(10B^2\) have weights at least \(e^{-C(1+\log B)^4}\), so (P3) fails at every finite \(n\). For \(m=1\) the round sphere has finite pair spectrum.

For \(d>2\) append \(d-2\) round circles of first energy 2. At cutoff \(5/2\) only the separate first clusters are visible and together they embed the product. Pairs from different factors are single finite-band tensor eigenvectors. A pair from a circle involves only frequencies through two. Thus beyond a fixed finite energy, all pair directions are high even modes on the sphere alone. A circle letter multiplies these into a sector orthogonal to \(H\), and a sphere letter still has only an observed component in \(H\). The extra pair directions leave \(p_*\) unchanged and add only finite rank to the count in (P5). This proves P1 in every stated dimension. The \(m=1\) case uses finite cubature, with the heat-density minimum uniform over the compact interval.

## 3. Dimension under full tensor observation

Suppose \(Y=\prod_{a=1}^k Y_a\), and each factor has a complete band \(V_a\) containing its unit. The full tensor band is a complete product cutoff if the top energies \(b_a\) and next energies \(c_a\) satisfy \(\sum b_a\le\Lambda<\min c_a\). Use weights \(\widetilde w\) formed with an orthonormal basis including the unit. This changes only finitely many energies at each fixed band. For positive energy scalings \(\theta_a\) incorporated in the product Laplacian, the top and next conditions use the scaled energies, and
\[
   \widetilde w_\mu^2
            = \sum_{\sum_a\theta_a\lambda_a=\mu}
                                \prod_a (\widetilde w^{(a)}_{\lambda_a})^2 .
                                                               \tag{P8}
\]
Indeed take the tensor orthonormal basis of the band. Each pair product is a tensor of pair products, and terms at distinct multi-energies are mutually orthogonal. Sum their projected squared norms first over basis pairs. A countable union of proper hyperplanes is excluded to separate all occupied sums whenever the cutoff inequalities have strict slack.

Suppose \(\#\{\lambda:\widetilde w^{(a)}_\lambda\ge e^{-T}\}\asymp T^{p_a}\) for all large \(T\), allowing \(p_a=0\) for a nonempty finite list, and assume uniformly bounded additive multiplicity of occupied energies. Then the analogous product count is \(\asymp T^{P}\), \(P=\sum p_a\). For the lower bound take each weight at least \(e^{-T/k}\), dividing by the multiplicity bound. For the upper bound some term in (P8) has product of weights at least \(e^{-T}\) divided by the square root of that bound. Each factor weight is bounded above by a constant, so each exceeds \(c e^{-T}\). Consequently the four-observation minimum for any infinite compact time set is \(\max(1,\lceil P\rceil)\) by FTS. The same holds on any finite list of rank at least this value, because (P3) excludes every smaller positive integer. This statement does not require factor bounds on fifth multiplications.

For **two** PW spheres with \(p_1,p_2\) positive integers at least two, choose near-unit relative scaling with all active sums separated and cutoff 5. Their fifth minimum on every infinite compact time set and every finite list with \(r\ge p_1+p_2\) is exactly \(p_1+p_2\). In fact both single-factor first bands are unchanged at cutoff 5, and their (P4) upper comparisons there have positive semidefinite steps. Take their direct product. Each gap acts by a tensor product and each word factors on basis tensors. On measured tensors the eigenvalues are the products of the required multipliers. Every other spectral component has one factor below the cutoff and all remaining factors are nonnegative contractions. Thus the full cutoff is exact. The sites are placed in the Cartesian product of the two lattices at the same prescribed spacing. The four-observation result gives the matching lower bound. By the same multiplication rule one always obtains the sum upper bound for positive semidefinite factor comparisons through any common order when the factor cutoffs are taken at \(\Lambda\) and the full tensor band is valid. The finite-rank formula (P1) need not add in this way, as [the sorted construction](product_sorted.md) illustrates.

## 4. Adding any number of continuum dimensions with no extra placement coordinate

The following statement avoids assuming that an arbitrary restriction to a factor automatically gives a complete cutoff there. Write \(n_q^Y(c)\) for the minimum with energy cutoff \(c\) on \(Y\). Suppose \(b\) is its highest observed energy, \(b>0\), and choose \(\Lambda>b\) strictly below the next energy. Let \(\lambda_1>0\) be its first energy. Give a flat \(s\)-torus \(T\) equal first coordinate energies
\[
                   \max\{b,\Lambda/2,\Lambda-\lambda_1\}<c<\Lambda .
\]
Then \(V'=(V\otimes1)\oplus(1\otimes F_T)\), where \(F_T\) consists of the first sine and cosine in each coordinate. This is the entire cutoff at \(\Lambda\), and it embeds if \(V\) does. For every **finite** observation order \(q\) and any finite list, or on any fixed compact positive time set with a uniform jump bound,
\[
                 n_q^Y(b)\ \le\ n_q^{Y\times T}(\Lambda)\
                                   \le\ n_q^Y(\Lambda).          \tag{P9}
\]
For the lower bound take the smaller cutoff \(b\) of the given product comparison. This removes all torus modes and leaves exactly \(V\). On these letters every word is its word on \(Y\), proving the complete restriction.

For the upper bound, write \(t_*>0\) for a common lower bound on generator times. On the flat torus choose the finite Fourier cube \(\|k\|_\infty\le N\), \(N\ge q\), and the uniform grid with \(M>2(N+q+1)\) points in each angular coordinate. Use transitions with respect to uniform grid mass given by
\[
                 \sum_{\|k\|_\infty\le N} e^{-tc|k|^2}
                                           e^{ik\cdot(x-y)} .
\]
This is real, strictly positive for sufficiently large \(N\) by the continuous heat-density minimum and the summable uniform tail at \(t_*\), reversible and positive semidefinite by discrete Fourier orthogonality. It fixes the unit. All other eigenvalues are the displayed positive multipliers or zero. At most \(q\) insertions of first harmonics keep every continuum word inside the retained cube. At positive compositions the same frequencies propagate exactly, and grid averaging gives the same final constant coefficient. The model and grid are fixed for the entire list.

Tensor any comparison on \(Y\) at cutoff \(\Lambda\) with this finite model. No positivity of the original spectrum is needed. On the zero torus frequency the old cutoff is unchanged. On first torus frequencies only the old constant remains above threshold since \(c+\lambda_1>\Lambda\). Higher Fourier frequencies or grid-kernel vectors contribute none. The tensor product therefore has the entire correct cutoff, and the words factor by multilinearity. Dilate the original separated placement by a fixed factor and place the same finite cloud of separated points around each dilated site, keeping distinct clouds at least the prescribed separation apart. Jumps stay bounded. This proves (P9). The cloud size may depend on \(q\). No simultaneous conclusion at all orders follows from this finite Fourier truncation.

## 5. Proof of the attained ranges

For \(d=1\) the arclength circle has finite pair spectrum for every finite band, so \(n_5=1\). For \(d\ge2\), P1 gives every value up to \(r\). The value \(r+1\) in every such dimension is [FM4 and its extension](../equivalence_20261227b/five_mixed_active.md). For \(r\ge3\) and each given list, [ML](../equivalence_20261227b/lead_lists.md) supplies a smooth four-torus with the \(r+2\) lower bound already on one probe with a gap. Enlarge to an embedding band and use [MD](../equivalence_20261227b/mixed_device.md) at both its top \(b\) and a cutoff \(\Lambda\) in the next open gap. Thus both ends of (P9) equal \(r+2\); this proves the assertion for every \(d\ge4\). The sharp upper bounds cited in P2 are [FMU](../equivalence_20261227b/five_mixed_upper.md) in dimension two, [FP](../equivalence_20261227b/five_max_plane.md) at rank one, and MD in dimension four. \(\square\)

The same arguments give all positive integers \(1,\ldots,r\) through four at fixed rank in every \(d\ge2\). At dimension two these exhaust the possibilities by FMU. A finite list of times always allows the comparison to depend on the list. A compact set of times requires one common comparison on that set. These distinctions apply throughout and no statement equates the full pointwise function algebras.
