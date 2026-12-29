# Review of critical domains and extensions to bands with few occupied factors

**Verdict.** [UD](upper_domains.md) and [UP §§4–5](upper_profiles.md) pass. Sections 1–3 give the checks, including the order of parameter choices in the packet construction. The following consequences extend the examples.

* **DS.** For an arbitrary product of surfaces and circles, if every measured tensor eigenletter is nonconstant in at most \(m\) factors, then the [UPT](upper_tensor.md) construction works with \(m\) in place of the full number of factors, on a reducing space containing all the pairs. The resulting smoothing exponent is \(m/(n-r)\) for \(n\ge r+m\). Section 4 applies this to larger products with independently active, infinite-spectrum factors.
* **DT.** The exact domain theorem of UD also holds on the smaller 16-mode \(V_5\) of [U4](upper_four.md) in the sharp unaugmented dimension \(n=r+1\), with ordinary heat. The same holds on the two-factor-letter bands of [PS](product_sorted.md), in every stated ambient dimension. At rank one it extends to every \(n\ge2\) with exponent \(2/n\). Sections 5–7 give the argument. It uses a constant-weight measured copy, a second copy with zero multiplier, and a uniform moving basis for arbitrary finitely many localization vectors.

All dimensions concern separated Euclidean placement at fixed positive spacing and bounded jumps through five observations. The list of positive times is finite and nonempty of rational rank \(r\). The additional smoothing operators act on the smooth measured pair space only. The full cutoff, including any unobserved complement on the microscopic side, is retained. Each domain is the exact set of \((x,s)\), \(0\le x\le1,\ s\ge0\), for boundedness of \(U e^{-s L^\beta}\) into \(L^{2/(1-x)}\), with target \(L^\infty\) at \(x=1\).

## 1. UD, diagonal changes and path equations

The common positive lower slope in UD follows by fixing a single positive good fraction in (UPR6). If an operator at \((x,s)\) is bounded, every unit eigenline through energy \(X\) has image norm at most \(C_{x,s}\exp(sX^\beta)\). The good-line lower bound then gives \(s\ge c x\) after division and passage to large \(X\), separately for each point with the same \(c\). At \(x=0\) every \(s\ge0\) works by isometry and contraction. Taking finite spectral inputs and finite output sets gives the supremum of continuous tests, including at \(x=1\). A bound on all these tests extends by density, since the output \(L^q\) bound controls the prescribed \(L^2\) limit. Thus the finite domain is \(F_\sigma\). In the three-lines argument the boundary dual powers are \(2/(1+x_i)\) and the test exponents are \((1+x_i)/(1+x_\theta)\), giving the required same normalization. Finite tests justify complexification, including zero coordinates. No common numerical bound over distinct parameter pairs is required.

The selected first-axis tensor lines belong to the measured pair space by the spectral extraction from the first odd square, including the constant projections on the other factors. The diagonal \(D\) is supported above the primary taper. The algebra of the change \(C_1=(I-D^2)^{1/2}\) uses the following facts.

1. On the high space \(C_1^{-1}=I+J\), where \(J\) is a single elementary tensor of norm \(O(\varepsilon_0^2)\) commuting with the high projection. Thus \(J A^b+A^b J\) is a paired tensor sum and \(J A^b J\) is self-adjoint elementary, so the latter is half of its sum with its adjoint. Applying \(I+J\) on both sides of each earlier paired correction multiplies the total product-norm cost by at most \((1+\|J\|)^2\). All counts stay bounded independently of \(R\). Slack in (UP3) can be fixed before choosing the packet indices.
2. \(C_1-I\) has the same elementary support form. In (UP4) add the images under the corresponding local operators to the old list. This at most doubles the number of local directions up to a fixed factor and preserves the uniform prefix and isolation constants. Dependence among the vectors changes neither the dimension estimate nor the prefix bound. The resulting isometry \(Q_1\) may depend on the whole eventual choice of \(D\). Only its estimates must be chosen uniformly beforehand.
3. The secondary isometry \(Q=(Q_1 C_1,Q_2 D)\) has Gram \(C_1^2+D^2=I\). Its terminal compression is \(C_1(C_1^{-1}B^b C_1^{-1})C_1=B^b\). For the prescribed cross vector one must use **both** \(Q_1 C_1 z\) and \(Q_2 D z\). The combined low–high compression is unchanged since \(Q^*Q=I\). In particular for two measured inputs the high vector in (FE7) is \(V_0 h\), and the high image before testing is \(Q V_0 h\). The old root terms and the identity \(U_0 A_H^b U_0+V_0 B^b V_0=A_H^b\) remain valid.

At transformed energies \(E_i=\lambda_i^\beta\in[L,L+C_N]\), the restriction \(0<\beta\le1\) gives \(\lambda_i\ge L\) for \(L\ge1\). Hence \(\vartheta_{a,i}\le e^{-\tau_*L/2}\). The path length is \(O_{B_*}(L)\) after fixing the slope bound and the finite parameters, and \(p_v=\epsilon_1e^{-\alpha v}\) at positive depths. The triangular operator of the recurrence has norm at most \(C\epsilon_1^{-2} l^2 e^{2\alpha l}\). Choose \(\alpha\) first, sufficiently small for the length bound, then \(\epsilon_1\) small for the product normalization, then \(L\) sufficiently large. The product \(\vartheta_{a,i}\|\mathcal T\|\) is at most \(e^{-\tau_*L/3}\), the entries \(y_v\) remain positive and nonincreasing, and the last equation is exactly \(d_i=\vartheta_{a,i}+y_{l-1}/y_l-1\). The resulting potential lies in \([0,1]\). The squared-difference form has norm at most four before the potential since its ratios do not exceed one. No term depending on an input index occurs in a matrix edge before the last potential.

The vector of \(r\) depth solutions is a product of triangular polynomial expansions with coefficients independent of \(i\), apart from the common normalization incorporated in the tested columns. The number of monomials of total degree \(<K\) is \(\binom{K+r-1}{r}\), so the annihilating last row exists in dimension \(N=1+q_0\binom{K+r-1}{r}\). On the delayed part its residual is bounded by
\[
       \sum_{j\ge K}\binom{j+r-1}{r-1} e^{-j\tau_* L/3}\|z\|
                  \ \le e^{-K\tau_* L/4}\|z\|.
\]
The binomial factor costs nothing uniformly in the final estimates since \(K\) is fixed at each slope bound before enlarging \(L\). At depth \(l\) all columns are isolated. The frame conjugation is common to the \(r\) commuting motions, so it preserves their commutation as well as positivity and norms.

## 2. UD, placement, endpoint loss and boundary contacts

The sorted depth tuple changes in just one entry under any one raw path edge. If its maximum changes, all smaller sorted depths are unchanged. This remains true across ties. Frame changes only occur on a change of maximum depth, at which the prescribed active pair has coincident first coordinates on both sides of the rotation edge. Other row shifts are at most one. For a change in a lower depth the coefficient \(h^{r-1}/m\) in (UD3) is \(O_{B_*}(L^{-3/4})\), eventually at most one. Hence the cell jumps are uniformly bounded, independent of stage. At \(r=1\) there are no lower depths and the same assertion follows directly from \(X_k,Y_v\).

For multiplicity, after accounting for the \(r!\) permutations, the highest lower depth \(u_{r-1}/m\) lies in a bounded interval because \(Y_v\le h\) and \(\sum_{i<r-1} h^i u_i/m=O_r(h^{r-1})\). Its prescribed triangular wave has only \(O_r(1)\) solutions in such an interval of scaled length. Subtracting the exact real contribution in the floor expression leaves an interval of error less than one, so descending through all lower coordinates has the same bound. For each remaining tuple \(Y_v\) is determined. Before the rotations this confines \(H-v\) to one length-\(m\) strip. Two neighboring rows at most can give a specified first coordinate among \(k<N\), and the exceptional row is monotone. Within a rotation block the signed offsets are at most \(m/2\) and each has at most two preimages. The \(Y_v\) convention only shares a boundary between adjacent blocks. The multiplicity thus stays bounded independently of \(N\) and the slope. Since \(h^r=O_{B_*}(L^{1/4})\), the transverse translations of \(O_{B_*}(\sqrt T)\) groups cost \(O_{B_*}(T^{3/4})\). This fits (UD4) even at \(r=1\), where \(1-\delta_1=3/4\).

On the exceptional terminal row the first-coordinate mass exponent is \(\gamma\lfloor b'L/\gamma\rfloor\). The other coordinates are \(o(L)\), so the error relative to \(b'L\) is between \(-\gamma\) and zero. On all other rows (UD4) is absorbed by the chosen diagonal weight. The earlier exceptional rows use the displayed annihilator estimate. The normalized cross-vector bound is independent of the sequence of slope bounds and packet sizes. The auxiliary cutoff can therefore be fixed before the stages. At the terminal row some normalized column has modulus at least \(1/(2\sqrt N)\). Conditional orthogonality gives at least its counting coefficient in cell \(L^2\) after multiplying by the square root of the cell mass. For the target \(L^q\), Hölder on that cell multiplies this lower bound by \(\pi_y^{-x/2}\). This proves (UD5) with the stated losses. The direct sum of the added maps is bounded by their supremum since the groups have orthogonal inputs and disjoint output cell supports and \(q\ge2\). The large-\(L\) annulus contains \(\asymp T^{1/\beta}\) available lines, so discarding fewer than \(N\) per bin of fixed width \(C_N\) still supplies the required groups if \(C_N\) is fixed sufficiently large, including at \(\beta=1\).

The compact exhaustion of the attained endpoint set can be taken inside \([0,u(1-1/(j+1))]\), adjoining \(u\) as an isolated point if attained. This avoids any assumption of continuity at a possible jump at \(u\). The contact-line construction works as follows.

* Repeated supports at dense interior points recover \(S\) in limsup by local continuity and boundedness of subgradients on compact interior intervals. Extra endpoint lines enforce a finite jump or an infinite endpoint while tending to \(-\infty\) at fixed points to its left. At \(u=0\) lines \(bx\) suffice. The negative sublinear intercept \(-P\) pays the mass cost even for zero supporting intercept.
* For two supporting pairs in a common bin of \(y+b\), monotonicity gives coordinate differences at most \(T^{-1/2}\) and the two supporting inequalities bound the gap by their product. The resulting \(L/T\le2\) loss is harmless. At a fixed omitted isolated contact the supporting slope bound \(B_*\) can be fixed for all \(j\), so \(N\) and \(C_N\) can and should be chosen as functions of that bound and the fixed model only. The lower bound then diverges with \(j\). For an attained point the finitely many earlier **values of \(j\)**, even when represented at infinitely many stages, cost at most \(C+j\) at the threshold.
* The contact intervals of distinct supporting lines have disjoint interiors. On each contact interval the attained set is convex, leaving at most two intervals to cover by compact targets. The affine separating function can be chosen with slope in \(\{0,1,-1\}\), so the tilt stays uniformly small relative to \(L\). If the original intercept is zero, the origin is attained on that contact and the new constant tilt is negative. This pays the near-slot cost. The compact minima and the \(P=o(L)\) tilt thus handle all attained points, strict upper times and recurring excluded targets, including singleton omissions. The separate increasing-slope construction at \(u\) remains valid with an infinite left derivative. No closedness of the target domain is needed.

## 3. Unaugmented products and stabilization in UP §§4–5

For \(p\ge3\) active surface factors, the scale noncoincidence estimate follows by varying any scaling coordinate on which two even multi-indices differ. There are \(O(E^{2p})\) pairs of tuples and the coordinate derivative is at least \(e^{-C\log^2 E}\) by (UW1). The dyadic exception lengths are summable at a larger fixed exponent. Inside \([E,2E]\) the all-positive even sector has \(\asymp E^p\) lines, and the local count is \(O(E^p(u+E^{-1/2}))\) on a length \(uE\) interval by the frequency Weyl remainder on the quotient. For a stride \(s=\lfloor N/k\rfloor\) among the \(N\) eligible levels, the count on either side of a **selected** level is at most the original one-sided count divided by \(s\), with no additive one. Consequently integrating the bound against \(du/u\) down to the gap threshold gives \(O(k(1+E^{-1/2}\log^2 E))=O(k)\). This justifies the inverse exponential-matrix estimate with total energy-time product \(R\), including for an extremely small minimum gap.

For \(R=\lfloor q^{7/4}\rfloor\) and \(R^{7/20}\le E\le R^{2/5}\), the three margins in UP are explicit. One has \(E^p/R\ge R^{1/20}\) at \(p=3\), \(T/q\gtrsim q^{1/20}\), and \(E/q\lesssim q^{-3/10}\), where \(T=R/E\). Thus the \(q\) residues from one rational approximant allow mesh \(O(1/q)=o(1/E)=o(T/R)\) inside the interval, with nonnegative coefficients after the first clock fills the integer part. The badly approximable case admits reduced denominators comparable to each dyadic scale: writing \(q=a q'\) and \(p=a p'\) for reduction, \(c/q'\le|q' t_2/t_1-p'|\le1/(aQ)\) implies \(q'\gtrsim Q\). The selected radii therefore have bounded ratios in this case.

Although [U §4](upper.md) first used scales above \(\sqrt R\), the actual cross-scale estimates in its moment-zero argument need only a lower singular bound \(e^{-CR}\) on each diagonal block, the same product \(TE=R\), and a large fixed geometric ratio. All three were just checked at the new exponents. In particular at smaller output frequencies the Taylor remainder is bounded by \(\sqrt R(4R/B)^{\lfloor R/2\rfloor}/\lfloor R/2\rfloor!\) at ratio \(B\), and at larger frequencies by \(\sqrt R e^{-BR}\). Taking \(B\) fixed and large absorbs the polynomial number of entries. The resulting \(R\log R\) independent inputs avoid the first constant strip, have inverse cost \(e^{CR}\), and have negligible tails above \(R^2\). The rank argument (U411), (U48) works by summing the spectator eigenspaces with their combined cutoff. This proves the stated unaugmented lower power and logarithm. The input ceiling concerns the heat translates of the fixed source pair. At six the first-factor argument uses the even sector and the measured even letter. Extra factors do not require a larger invariant subspace for the exponential obstruction.

For UP §5, choose the old complete band cutoff in the open spectral gap as in [P9](product.md). The finite Fourier comparison acts at the enlarged cutoff, preserving every original band vector. The tensor on measured pairs restricts to the original isometry with the torus unit because the pairs and their propagated Gram vectors are literally tensored with that unit. For any frequency \(\mu\) of the passive Fourier space and every \(\alpha>0\), the function
\[
                  \lambda\mapsto\exp[-s((\lambda+\mu)^\alpha
                                                     -\lambda^\alpha)]
\]
is bounded by one for \(s\ge0\). This is exactly the input-side multiplier after the old smoothing, even for a fractional power. Finite summation over the passive modes gives the claimed upper bounds with the same parameters, and restriction to the original subspace preserves every failure of boundedness. The complete cutoff for the tensor follows from the positive semidefinite passive model and the strict complementary bounds. If the full lattice conclusion is wanted, replace each lattice point along one coordinate by the same finite cluster of outcomes, as in FE. The positivity of the finite Fourier kernel retains the required neighboring transitions.

The same stabilization works on replacing the passive flat torus by **any closed connected factor with finite spectral support of all its band pairs** at the chosen cutoff. Its finite positive comparison and exact finite pair isometry follow from [FMA](../equivalence_20261227b/five_mixed_active.md), uniformly over the given finite list. This includes every compact connected normal homogeneous factor by the product inclusion (Q4) of [the orbit review](review_critical.md). The product cutoff may keep some mixed letters. Use the complete factor cutoffs at the given positive threshold and select exactly the products whose sum energies are admitted. The original sector tensored with the constant is still measured and the enlarged measured space lies in the original pair space tensored with a fixed finite space. This proves the same smoothing statements whenever the original lower hypotheses hold and the factor bands include the desired embedding coordinates.

## 4. A sorted version of the arbitrary-factor tensor construction

**Theorem DS.** Let \(Y=\prod_{j=1}^k Y_j\) be any product of closed connected smooth factors of dimension at most two, with a complete nonconstant finite Laplace band. Suppose every tensor eigenletter of the band is nonconstant in at most \(m\) factors. For \(n\ge r+m\), all the stochastic and placement conclusions of [UPT](upper_tensor.md) hold and the measured isometry has the smoothing bound (UP1) with
\[
                          \beta=\frac{m}{n-r}.                  \tag{DS1}
\]
More precisely there is an isometry on a reducing smooth subspace containing every band pair product, with this bound on its product eigenbasis. There is no claim here that the improved isometry acts on the entire ambient smooth space. With local first positive energies \(\lambda_{j,1}\), the least support bound \(m\) is the largest number of those energies that can be selected with sum at most \(\Lambda\).

**Proof.** Keep the full low rectangle of UPT at \(R\). Write \(\mathcal L_j\) for the local low space, including the unit, and \(\mathcal A_j=\mathcal L_j^\perp\). Let
\[
 \mathcal H_{\le m}
    =\bigoplus_{|A|\le m}
       \bigotimes_{j\in A}\mathcal A_j
           \otimes\bigotimes_{j\notin A}\mathcal L_j,\qquad
 H=\mathcal H_{\le m}\ominus\bigotimes_j\mathcal L_j ,
\]
where tensor factors are returned to their original order. For sufficiently large \(R\), multiplying any low tensor by a band letter puts it in \(\mathcal H_{\le m}\), since only the occupied factors can move outside their low prefixes. In particular all measured pairs are there. This space reduces every heat. The active pair count is \(O((1+E)^m)\). For this last count take a **fixed** \(R\) beyond the band and count the finite low lists times the at most linear single-factor counts on the remaining indices.

Use the UPT primary taper on \(H\), prescribing only the high compression to \(H\). Each shell now also has the restrictions on the set \(A\). It remains a disjoint union of boundedly many rectangles, by taking \(A\) and the first index attaining the lower threshold of the shell. The bounds on the number of rectangles can depend on \(k\). Consequently (UP2) and (UP3) hold by exactly their rectangular estimates. The projected product-multiplier main term is still a compression of the elementary tensor, with the positive-effect representation in UPT §2. The factor localization list in (UP4) includes restrictions at all local dyadic cuts, in particular the low/high split at \(R\). The paired row frames and the finitely many correction terms therefore have the same support bounds.

The important change concerns the auxiliary orthogonal complement of a product isometry. Keeping the whole unused tensor output would invalidate the sorted occupancy estimate. For each product copy \(O=\bigotimes O_j\), with row spaces \(\mathcal R_j\), define
\[
   S_j=O_j\mathcal L_j,\qquad
   \mathcal S
    =\bigoplus_{|A|\le m}
       \bigotimes_{j\in A}(\mathcal R_j\ominus S_j)
          \otimes\bigotimes_{j\notin A} S_j .
\]
Then \(OH\subset\mathcal S\). Use just \(\mathcal S\ominus OH\) for the auxiliary infinite orthant in UPT §3. With \(L_{j,v}\) the QR frames and \(W_v=\bigotimes L_{j,v}\), each \(L_{j,v} S_j\) is supported within a **fixed** prefix of length \(C R\) at every depth. Indeed all local low indices \(i\) are \(O(R)\), their initial row support is \(O(R+i)\), and they are permanently isolated by depth \(C'(R+i)\). They can move by at most one per layer until then. Thus \(W_v\mathcal S\) is supported on the raw row tuples with at most \(m\) indices exceeding \(C R\).

Use the UPT path cubes on \(I\in H\). At maximum depth \(v\) map the surviving input columns and the auxiliary complement by \(W_v\) as there, into the counting slots with at most \(m\) large indices. This is an isometry, possibly not onto. Transport the motions by conjugating with this one isometry and extend them by zero on its orthogonal complement. They remain commuting, positive semidefinite and norm-small. To check locality for a layer pair with \(|v-v'|\le1\), the raw common coefficients give scalar multiples of
\[
                       W_{v'}\Pi_{\mathcal S}W_v^* .             \tag{DS2}
\]
The subtraction of ended inputs and the adjustments at final edges and adjacent diagonal entries involve only isolated columns on the same signed coordinate at both depths. In (DS2), each tensor term of \(\Pi_{\mathcal S}\) gives only factors of the forms
\[
      L_{j,v'}\Pi_{S_j}L_{j,v}^*,\qquad
      L_{j,v'}L_{j,v}^*-L_{j,v'}\Pi_{S_j}L_{j,v}^* .
\]
The projection term has both coordinate supports in the initial \(C R\) prefix. The remaining term is a neighboring change of frames. All raw entries therefore have displacement \(O(R)\) per row coordinate, uniformly in the layer and all the indices. The support claim for the subtraction also follows from isolation by \(l_I-1\), where \(l_I\) is the UPT path length, since a removed input has \(l_I<\max(v,v')\) and an exceptional final edge has maximum depth at least \(l_I\).

Tile all coordinates at size \(C_5 R\) with \(C_5\) sufficiently large, and keep the \(m\) largest of the divided row coordinates in decreasing order, retaining every depth. There are at most \(m\) positive row tiles. The sorted tuple has bounded displacement on the motions by the sup-norm Lipschitz property of sorting. The multiplicity cost is at most the number of assignments of these tiles to the \(k\) labeled factors times the polynomial raw-slot count within fixed tiles. Apply \(\Gamma_{m,n-r}\) of UPT to these \(m\) row tiles, retaining the \(r\) divided depths. Final coarsening and a unit shift in the first coordinate give locality and the bound (UP7) with (DS1). Identically numbered paired terminal rows remain together, padding missing slots by zero when needed.

The high column estimate of UPT applies without change because the \(\mathcal S\)-restriction only removes unused rows before layer transport. The original input is in \(H\), and all excluded finite-cube columns were already isolated. The leading localized term and its exponentially small error still give (FE14). The primary, secondary and observed-pair computations use only the low rectangle and the measured high compression. They therefore give the same positive stochastic completion on the entire lattice. Intertwining on \(\mathcal H_{\le m}\) restricts to the measured pair isometry by the positive pair identities, and the eigenvector estimate gives the stated smoothing bound by square summation. This proves DS. \(\square\)

**Examples with arbitrarily many active surfaces.** Keep \(m\) of the UW factors with the two required letters of UP and add arbitrarily many further near-round UW factors. Arrange the scales and cutoff so that no letter uses more than \(m\) nonconstant factors.

* For \(m=1\) take the first sphere with the even letter, cutoff \(6.5\), and give the additional spheres first triple energies close to \(5.6\).
* For \(m=2\) take the two old spheres near their unit scales, cutoff 7, and give the additional spheres first triple energies close to \(3.6\). The three smallest first energies then sum to more than 7.
* For \(m\ge3\) take cutoff \(2m+1\), and give every first triple energy distance less than \(1/(4(m+1))\) from 2. The UW background can be taken as close to round as needed before the scales are chosen. Every \(m\)-fold product of first letters is admitted and every \((m+1)\)-fold one is excluded. The first even letter of the initial factor is admitted as well.

All inequalities are strict. Choose generic scales inside these open regions for the necessary sum separations. Each additional sphere contributes its own infinite sequence of reached pair energies and the product band embeds. The old \(m\)-sphere sector with all extra factors constant still contains the entire even tensor subspace in the reached pair space. Its old products and the distinguished even multiplication work there exactly. The proof of (UPR4)–(UPR6) on this sector does not require that the restriction be the full microscopic cutoff, since the gap is inherited. Thus the lower tests of UP continue to hold at \(p=m\). The active count is \(\asymp E^m\) by this lower sector and the count in DS. The upper direction of UP uses DS. For the full domain realization, the diagonal modification of UD on the first-axis lines preserves \(\mathcal H_{\le m}\), and the elementary correction and enlarged finite prefix lists in §1 apply to DS. All delayed groups still fit in \(r+1\le n\) coordinates. Hence the entire critical domain classification of UD holds in these examples. For \(m\ge3\) the unaugmented obstruction of UPM also transfers, and the order-six exponential obstruction on the first even sector is unchanged.

## 5. A uniform moving basis for variable finite lists

A separate construction improves the dimension in the absence of the added even multiplication. We record the uniformity issue in a form that does not involve choosing free bases of new modules at unbounded degrees.

**Lemma DF.** On a high factor space with a real diagonal heat \(T\) having infinitely many distinct eigenvalues of finite multiplicity, prescribe at most \(b\) arbitrary vectors. They can be approximated in norm by lists of the same length which are independent under polynomials in \(T\) modulo finite coordinate support. The moving bases for these approximants can be taken with constants depending only on \(b\). In any fixed high-array construction of [NM §5](../equivalence_20261227b/next_metric.md) or [PS §§2–3](product_sorted.md) using only such localization, the resulting slot isometries and signed motions admit limits retaining exact localization of the original list. Multiplication on the extra slots in this application will be zero.

**Proof.** Add \(\epsilon w_j\) to each prescribed vector \(z_j\), where the \(w_j\) have disjoint infinite supports and each support meets infinitely many heat eigenvalues with nonzero coordinates. They can be chosen with arbitrarily rapid coordinate decay. For each degree \(a\) and each finite initial segment, the projected family \(T^h w_j\), \(0\le h\le a\), beyond that segment is independent by the polynomial zero bound. The corresponding Gram determinant for the projected \(T^h(z_j+\epsilon w_j)\) is a nonzero polynomial in \(\epsilon\), by its leading coefficient. Avoid the countably many finite zero sets along a sequence \(\epsilon\downarrow0\). This proves the independence assertion.

For these lists the ordered blocks consist of the \(b\) translates of one degree followed by the next high eigenvector. Gram–Schmidt is exact, the first \(b\) rows contain the approximating seeds, and the swaps of [FMU §5](../equivalence_20261227b/five_mixed_upper.md) give bandwidth at most \(b+1\), row changes by at most one, and permanent isolation of high coordinate \(i\) by layer \(bi\). All these bounds are independent of \(\epsilon\), the actual vectors and their conditioning.

For clarity about the limit, work at a fixed auxiliary \(R\) in the **same** raw slot and depth coordinates in every approximation. Use the same path lengths, amplitudes and cell tiling, taking the isolation bound for the largest list size. Each coordinate column of the depth-zero basis, and indeed of each fixed layer, has a common finite row support bound depending on the column and layer. The same holds for every column of the completed high isometry, since each individual input has finite path lengths. Each motion is uniformly bounded and maps each site basis vector into a fixed finite neighborhood, with bounded slot multiplicity at this fixed \(R\). By diagonal subsequence extraction all these columns converge in norm on the countable bases, hence the maps converge strongly by their common norm bounds. An isometry remains isometric, the uniformly bounded symmetric positive motions remain symmetric and positive, and their commutation and intertwining pass to the strong limit. The same argument works without auxiliary paths for \(r=1\). Surjectivity of the limiting moving basis is unnecessary. No strong convergence of its adjoint is required.

Every individual limiting seed lies in the initial row span after transformation, by the norm convergence of the approximants and the boundedness of the isometries. For prescribed tensor products involving the seeds, one may equivalently use the corresponding approximating tensor products in the leading profile estimate of PS, then pass to the limit on every fixed cell. The bound there is a constant times the **full vector norm**, uniform in the approximants, and the error bound uses only the geometric column support. Thus the same bounds hold simultaneously on all cells, also for linear combinations whose summands might cancel. Zero components may be kept in the approximation procedure. This proves DF. \(\square\)

## 6. The 16-mode band and its sorted extensions

**Theorem DT.** Use the 16-mode band through 5 on the fixed surface product of [U4](upper_four.md), or the support-two band at 5 on any of the logarithmic-sphere products of [PS](product_sorted.md) with at least two spheres. In dimension \(n=r+1\), the exact ordinary-heat boundedness domains through five observations are precisely the convex \(F_\sigma\) subsets of the strip containing \((0,0)\), upward closed in \(s\), and contained in \(s\ge c x\) for some \(c>0\). For \(r=1\) the same classification holds at every \(n\ge2\) with power \(\beta=2/n\). In general \(n\ge r+1\), every such positive-slope domain is attainable at power
\[
                            \beta_0=\frac{2}{n-r+1}.            \tag{DT1}
\]
When \(r>1\) and \(n>r+1\) we do not assert necessity of the positive slope at that power.

**Sufficiency.** Start from the two-row sorted placement (PS4) with \(r-1\) path coordinates, omitting them at \(r=1\). Apply the fold \(\Gamma_{2,n-r+1}\) of UPT to the two sorted row tiles only before the final coarsening and shift. It preserves the terminal coincidences, bounded multiplicity up to the polynomial cell factor and bounded displacements. With tile size proportional to \(R\), the new radius estimate is
\[
       \|y\|_\infty\le C\left(1+
              (\max_i u_i/R)^{\beta_0}+v/R\right),
\]
where \(u_i\) are the row indices and \(v\) the maximum path depth, zero if none. For a single eigenvector of energy \(\lambda\), \(u_i\le C(R+\lambda+v)\), and each slice has norm \(O(e^{-\alpha v})\). Thus as in UPT §5 the main eigenvector norm is bounded by
\[
             C_\varepsilon \exp(\varepsilon(1+\lambda)^{\beta_0})
                                                               \tag{DT2}
\]
for any fixed \(\varepsilon>0\) by choosing \(R\) sufficiently large. The same estimate holds for the zero-multiplier copy below, uniformly in its diagonal adjustment. The prefix and rapid cross-vector bounds of PS persist since the leading part has row indices \(O(R+v)\) and \(\beta_0\le1\). Shift the two copies to cells of positive first coordinate, using disjoint slots if their cells overlap.

The issue with a direct use of UD is that its diagonal correction could disrupt the cellwise multiplier on another factor's infinite strip. Use three components on the high space instead:
\[
       Qh=\big(\sqrt{1-\zeta}\,Q_0 h,\ 
                    \sqrt\zeta\, Q_1 C_1h,\ 
                    \sqrt\zeta\, Q_2 D h\big),
       \qquad C_1=(I-D^2)^{1/2}.                              \tag{DT3}
\]
Here \(\zeta>0\) is sufficiently small and fixed, \(Q_0\) is the original PS high isometry, \(Q_1\) an independent copy with modified moving bases and zero measured tuple, and \(Q_2\) is the delayed group isometry of UD on the support of \(D\), also with zero tuple. Put \(D=\Delta_1\otimes P_0\otimes\cdots\otimes P_0\), with \(P_0\) the corresponding unit projectors and \(\Delta_1\) a small nonnegative diagonal weight on high positive even lines of sphere one. The form and all choices of these weights are exactly those of UD. All involved smooth inputs are in the high space of PS and on the selected axis they belong to the measured pair space by the first odd square.

Since \(D,C_1\) commute with all smooth heats, the three intertwining maps together still intertwine the same list. Their Gram is \((1-\zeta)I+\zeta C_1^2+\zeta D^2=I\). Give the **first copy only** its original terminal multiplier multiplied by \(1/(1-\zeta)\). This has the correct total high compression. The positive-effect alphabet remains admissible by taking \(\zeta\) small and taking the common normalization parameter \(S\) sufficiently close to one in PS so that
\[
             \frac{S^{r-1}}{1-\zeta}(1+\delta/4)\le1+2\delta .
\]
No inverse diagonal of packet weights is inserted in the measured tuple.

The cross vectors of the second copy are \(C_1 z\), for the original \(z=\Pi_{\rm hi} A^b u\) of PS. The term \((C_1-I)z\) can only have the first factor high, all others constant. A nonzero contribution requires \(b\) to be an odd first letter on that factor, and the corresponding input to be an odd first mode. A local identity cannot move a low state beyond the cutoff, and an even input gives only an odd output there. Thus the new first-axis vectors belong to the span of the fixed number of high projections
\[
     \big((I-\Delta_1^2)^{1/2}-I\big)\Pi_{\rm hi,1}(f_i f_j),
                                      \qquad 1\le i,j\le3 .
\]
Add these to the original first-factor list of high products. Apply DF to that bounded-size list and use the same low prefixes as PS on every factor. This provides \(Q_1\) with the required constants independent of the diagonal entries and \(R\). In particular \(\|C_1 z\|\le\|z\|\), the transformed initial supports are again prefix-localized, and the entire pointwise estimate (FE14) follows. There are polynomially many low/slot coefficients per cell as in PS. A zero multiplier on this copy means no additional terminal matrix limit must be verified.

Use the negative-first-coordinate groups of UD with \(r\) path directions and the transformed energies \(\lambda_i^{\beta_0}\). These fit since \(n\ge r+1\). The selected axis has line count \(\asymp T^{1/\beta_0}\) in each transformed octave by its even Weyl law. Equations (UD1)–(UD4) and the normalized cross bounds are unchanged, since the third component takes \(Dz\), and the fixed factor \(\sqrt\zeta\) only decreases that norm. The common cutoff \(R\) can be chosen before the groups by DF, the fixed finite number of high seeds, and the uniform slot bound of UD. All three motions are commuting positive semidefinite on their respective slots and small enough for the single conditional-law completion of PS. Correct cross terms use the whole (DT3) on \(z\). They give the desired low–high compression by the Gram identity, and for measured pairs the full high coefficient is exactly (DT3) applied to their high part. This verifies all through-five comparisons.

Choose \(\varepsilon<c/4\) in (DT2). Both first components are bounded on the required cone after smoothing by square summation and interpolation. The lower and upper bounds for the third component in (UD5) only change by an additive constant \(\frac12\log\zeta\). Its support is disjoint from the first two, and conditional orthogonality at the terminal row still gives its lower bound. Hence all the baseline, isolated-contact, affine and endpoint stages of UD realize the required **exact** domain. This proves sufficiency at (DT1).

## 7. Matching lower bounds and a finite-decay variant

Here is a direct counting lower bound useful independently of the product structure. Suppose the measured pair space through energy \(X\) has dimension at least \(c_0 X^\nu\), \(\nu>0\), at arbitrarily large \(X\), and there is a comparison in \(n\) coordinates. For a fixed site, exponential stationary tails and \(O(D^n)\) ball growth follow from the gap and packing. Choose \(D=\lfloor c_1 X^{\nu/n}\rfloor\) with \(c_1>0\) sufficiently small. Some unit vector \(z_X\) through \(X\) has \(U z_X\) zero on this ball, by the strict dimension inequality there. Then
\[
       1\le \pi(B_D^c)^{x/2}\|U z_X\|_{2/(1-x)},\qquad
       \log\|U z_X\|_{2/(1-x)}\ge c_2 x X^{\nu/n}-C .           \tag{DT4}
\]
If \(U e^{-s L^\alpha}\) is bounded into that target, the left hand log norm is at most \(s X^\alpha+C_{x,s,\alpha}\) by applying the inverse smoothing on the finite input. Thus \(\alpha\ge\nu/n\) whenever \(x>0\), with a common strictly positive lower slope \(s/x\) at equality. No dependence of \(U\) on a selected eigenbasis is involved. In particular \(\nu=2\) for the two-letter-support products of PS and PT and for \(V_5\) of U4. At \(r=1\) this lower exponent is exactly (DT1).

At all ranks there is a second lower bound on the logarithmic-sphere examples. Use the strip \(f\otimes\mathbf1_{[0,X]}(L_2)\mathcal E_2\) with the remaining factors constant. Its columns and their products by \(f\) in the first factor are in the measured pair space, by the same extraction as in PS §4. Put
\[
              D=\lfloor c_3 X^{1/(n-r)}\rfloor,\qquad n>r.
\]
Use first-factor even lines through \([Y,2Y]\), \(Y=X^A\), separated by more than \(2X\). With \(A>2\) sufficiently large there are \(\gtrsim\sqrt Y\gg D^r\) such lines by the interval estimate in U4 §4 or the quasimodes in PS §5. Their square coefficients are at least \(\exp(-C\log^4 X)\) by [LD](../equivalence_20261227b/last_density.md), and at least \(\exp(-C\log^2 X)\) by UW on the U4 source. Each joint spectral window is a scaled isometry on this strip. If the operator \((1-\chi_D)M_{\widehat f}U\) on the strip had norm below half the smallest of these scales, the truncated maps on every window would have condition number at most three. The variation argument of (UPR4) would give
\[
                    |B_{2D}|\ \ge\ c X\binom{D+r}{r},
\]
impossible for \(c_3\) sufficiently small. Here \(c\) comes from the fixed surface count and does not depend on \(c_3\). Thus some unit strip vector has exterior multiplied norm at least \(\exp(-C'\log^4 X)\). Dividing by the bounded observed label norm and applying the same stationary-tail Hölder bound as in (DT4) gives
\[
       \log\|U z_X\|_{2/(1-x)}
                \ge c_4 x X^{1/(n-r)}-C'\log^4 X
\]
for suitable unit inputs of energy at most \(X+\lambda_f\). This proves necessity at \(n=r+1\), completing DT. In general the two available lower exponents are \(2/n\) and \(1/(n-r)\), while (DT1) is \(2/(n-r+1)\). They need not match outside the cases stated.

The same strip proof at \(n=r+1\) works if the first sphere is a [PW](product_weights.md) sphere of real exponent \(p_1>2r\), with any second PW sphere. Choose \(2r<A<p_1\) in the preceding argument. The smallest coefficient is then at least \(\exp(-C X^{A/p_1})=\exp(-o(D))\), still sufficient. Other factors can be additional PW spheres or circles under the same support-two cutoff conditions as PT. Construction (DT3) uses only the upper structure of PS and the availability of first-axis lines, so the full exact ordinary-heat domain theorem holds on this finite-decay version too. For \(r=1\) and \(n\ge2\), (DT4) alone suffices for the domain theorem at \(2/n\) for **all** the PT support-two products, even at the endpoint \(p_1=p_2=2\).

## 8. An exact compact-time domain theorem with no delayed paths

**Theorem DC.** In [PT](product_sparse.md) take real \(p_i\ge2\) and \(m=1\) or \(m=2\) with at least \(m\) spheres. Let \(n>m\max_i p_i\) be an integer and set \(\beta=m/n\). For any nonempty compact set of positive observation times, finite or infinite, with a common uniform jump bound, the exact domains of \(U e^{-s L^\beta}\) in \(n\) coordinates are precisely the convex \(F_\sigma\) subsets specified in UD. Every such domain occurs with the full-lattice, finite-image, global commutation, positive semidefinite and uniform floor conclusions of PT. The power \(\beta\) is sharp for positive \(x\). This theorem does not assert the same conclusion at the endpoint \(n=m\max_i p_i\).

**Proof.** The active count grows as \(X^m\) by (PS1), whose proof applies to these generically scaled PW products since each even positive line is visible in the first square. Necessity of the positive slope and exclusion of smaller powers follow from (DT4) with \(\nu=m\). The topological and convexity restrictions are those of §1.

For sufficiency take the common PT construction on a compact positive interval containing the observation times. Change only its index marginals to
\[
                    \pi_i(j)=Z_i^{-1}\exp(-\eta j^\beta)
                        \qquad (\eta>0).
\]
This amounts to using the exponent \(1/\beta=n/m\) in every coordinate of the sparse probability design. Thus the count in (PT5) is \(O((1+T)^n)\) for \(t({\bf j})=\max_i j_i^\beta\). The one- and two-variable constructions there still give exactly the required marginals. The true coefficients in (PT3) divided by \(\sqrt{\pi_i(j)}\) stay rapidly small in \(R\), uniformly in \(j\), since \(1/p_i>\beta\). Place the tuples in cells with **positive first coordinate** in order of increasing radius, taking a sufficiently large fixed number per cell. The half-lattice still has order \(D^n\) cells through radius \(D\), so the ratio \(\omega_{\bf j}/\nu_{x({\bf j})}\) remains bounded. The argument of (PT7)–(PT10) now applies verbatim.

Let \(Q_0\) denote this counting-slot isometry. For each high tensor eigenvector \(e\) of energy \(\lambda\), whose high set is \(A\), its pointwise norm after cell normalization and the conditional labels is bounded by
\[
          C_{\rm mod}\prod_{i\in A}\pi_i(j_i)^{-1/2}
                \le C_{\rm mod}'\exp(C_0\eta(1+\lambda)^\beta).
\]
The first inequality uses the preceding mass ratio, the bounded number of tuples per cell and the uniform bounds on conditional labels. The second uses \(j_i\le C(1+\lambda)\) and \(|A|\le m\). \(C_0\) is independent of \(\eta\). Fix \(\eta\) small relative to the desired lower slope \(c\), before choosing the tuple multiplicity and the cutoff. Thus a main copy and a second copy with diagonal scalar attenuation satisfy the required estimate with exponent constant less than \(c/4\).

Use (DT3) with \(Q_1=Q_0\) on separate slots and the same scalar rescaling of the first tuple \(1/(1-\zeta)\). There is slack for this fixed rescaling. For example choose the baseline PT finite alphabet and its perturbation allowance inside \((1+\delta)\mathcal C\) before selecting \(\zeta\) so that \((1+\delta)/(1-\zeta)\le1+2\delta\). The entries of \(Q_0 C_1 z\) satisfy (PT8) because each row is supported on a single input state. Thus no new moving-basis argument is required.

For \(Q_2\) use just one diagonal slot per selected high first-axis line, with exact scalar \(e^{-t\lambda_i}\) at every observed time \(t\). This slot has zero measured tuple. The selected lines are taken above all low thresholds. Their transformed energies \(L=\lambda_i^\beta\) supply \(\asymp T^{1/\beta}\) lines in \([T,2T]\). A stage of the UD contact construction requires at most \(O_{B_*}(\sqrt T)\) lines, one per test. Number the tests by \(j\) within this stage. For the test slope \(b'>0\) put the slot at
\[
          y=\big(-\lfloor b'L/\gamma\rfloor,\ j,\ 0,\ldots,0\big)
\]
where \(\nu_y=\nu_0e^{-2\gamma\|y\|_\infty}\). The slope bounds are fixed before taking \(T\) large at a given stage, and the slopes have a common positive lower bound. Hence the first coordinate controls the norm. The second distinguishes every slot of the stage. Use increasing disjoint energy ranges and make the first coordinates of the new stage strictly more negative than all previous ones. There are no motions between these individual slots.

The cross-vector bound is now especially simple. At any selected line the first-axis component of \(z_{b,u}\) vanishes or uses the coefficient of two first odd letters. By (PT3), after division by \(\sqrt{\nu_y}\) its magnitude is at most
\[
                C\exp\!\left(B_*L-c_5 L^{1/(\beta p_1)}\right).
\]
The power of \(L\) strictly exceeds one. After fixing the auxiliary cutoff \(R\), take every stage sufficiently far out that this bound is at most \(e^{-R}\) uniformly on its finitely many tests. The constants \(B_*\) may increase from stage to stage. The weights of \(D\) can only reduce the cross terms. Thus the additional slot cost and normalized covariance estimates used in the conditional completion are uniform. The low law, the diagonal motions and the uniform positive heat minimum on the prescribed compact interval yield the whole PT conclusion.

Use weights \(\varepsilon_0 e^{-aL+h_0}\) from UD, with \(aL-h_0\ge0\). For affine tilts and baseline losses any sublinear power tending to infinity suffices here, for instance \(\sqrt L\). Each single-slot operator has log norm, up to a bounded additive error independent of all stages,
\[
                         (b'x-a-s)L+h_0.
\]
The upper bound follows from the cell mass and conditional norm bound. The lower bound is given by testing the selected eigenline on its cell and using conditional orthogonality. There is no width penalty and no rotation penalty. The extra slots have orthogonal inputs and disjoint cells. The contact-set proof of §2 and UD now applies directly. In the isolated-contact stages the bin error is still at most \(L/T\le2\), while the affine tilts still dominate every fixed target height. This gives exactly the desired domain. \(\square\)

For example, on two PT spheres with \(p_1=p_2=2.4\) at the complete cutoff 5, the compact-time minimum is five. Since \(5>2(2.4)\), **already in that minimum dimension** every allowed domain at the sharp power \(2/5\) occurs. No hypothetical extra observation times are used to induce these boundedness profiles.

The review and extensions are analytical. The unaugmented integer problem at rank two on the enlarged 17-mode band is not settled by a smoothing condition. The domains in DT outside the two matched parameter ranges give existence statements, and DC uses its strict inequality on the exponents.
