# Review of the torus matrix currents and projected packets

I found no blocking defect in [TG](focus_torus_geometry.md), [TGR](focus_torus_geometry_rank.md), [VC](focus_torus_currents.md) or [VH](focus_torus_currents_hidden.md). The distinction between a rank transported by a linear combination and an occupied position on an actual row is essential. The use of packets retaining *all* coefficients at one position makes the passage valid. VC gives an obstruction in \(3d+2\) spatial dimensions when even the projected positions are uniformly bounded in number. VH permits all right heat powers but needs two retained angular and central projections. Neither argument proves that the unrestricted compact-error minimum for the four-torus exceeds 13.

Two small clarifications would improve precision.

* TG §3 refers to the length \(L-R\) family of [CB](compact_sharp_cuts.md). CB displays its fixed-length family at \(L\). The shorter family comes from the same construction in [KF §1](../dimensions_20261227/kernel_freedom.md) with the \(R\) optional initial idles omitted. One then appends the variable number of idles **on the left** of the resulting formal product, preserving the transverse label.
* The end of TGR §4 gives a large rank on one adjacent pair. If adjacent is intended to mean distinct sites, use the idle identity to remove the possible loop from the spanning list, as explained below.

## 1. TG and the masked rank

Write \(L=(2d+6)R+1\) and \(m=3d+1\). KF gives one root outside any prescribed finite set for the finite union of monomials tested, including negative heat powers. Negative powers here act on unrestricted sequences. The fixed transverse list at length \(L-R\) can be taken from a zero-endpoint block of length \(2dR\) followed by the displacement block of length \(5R+1\). Its size is
\[
        q=(2R^2+1)^d\#\{v\in\mathbb Z^d:|v|_1\le R\}
             \gtrsim R^{3d}.
\]
If \(U^j\) is applied after such a word then only the heat exponent changes. This gives the simultaneous rectangular family at every \(b\in[L-R,L]\).

For the shifted slices \(t=b+\varphi(v,w)\), a fixed transverse pair occurs at most once per slice. In (TG1) the monomials \(U^{-b}A_{g'}h_x\) have time exponent \(b'-b\) in the specified finite range. The one prescribed identity direction is at exponent zero and transverse label \((v,w)\). Thus a common choice of coefficient functional per transverse pair is possible, and the proof of the inequality only needs the weaker coordinate-by-coordinate choices in (TG1). For the CE application one must additionally include the finite support of \(A_g^{-1}A_{g'}\) when choosing the root. TG explicitly calls for that extra test. With \(\lambda_g=\lambda\circ(X^wT_v)^{-1}\) the identity \(F_{t,k}(y)_g=\lambda(A_{b+k,v,w}^{-1}h_y)\) is literal with the prescribed factor order.

At level zero, a linear combination of the scalar row vectors over \(B_L(x)\) produces each coordinate vector of the slice. The initial matrix charge is therefore positive definite. For later levels
\[
  \sum_z I_{t,k}(y,z)=Q_{t,k}(y),\qquad
  \sum_y I_{t,k}(y,z)
       =\pi_z(PF_{t,-k})(z)^*F_{t,k+1}(z)
       =Q_{t,k+1}(z).
\]
The order in the negative index is \(P F_{t,-k}=F_{t,-k-1}\). The cut counts need no sign on later charges. Extra level-zero terms of the chosen set only add positive semidefinite matrices. A matrix of rank \(|G_t|\) cannot be written as a signed sum of fewer than \(|G_t|\) rank-one matrices.

The cuts \(\max(k,\operatorname{dist}(y,B_L(x)))\le j\), \(0\le j<R\), are pairwise edge disjoint as cuts of the layered graph. The ordered physical edge and the two time values determine \(k\) and \(t\), so there is no additional factor for the number of transverse labels. The count permits loops and charges each directed physical edge once per marked time pair. The symmetric support and degree bound give \(\sum_{y,z}M_yM_z\le\Delta\sum_y M_y^2\). Packing in dimension \(m\) gives the asserted root-mean-square lower bound.

For (TG3), the strongest stated version uses a linear map whose restriction to \(W_0\) has kernel \(W_0\cap V_{\rm off}\), extended by zero on \(V_{\rm off}\). The maps from \(U^bW_0\) back to the quotient have rank \(r\) for every slice without having to kill translates at other powers. The same ordered marks still identify the layer and starting time. After deleting at most \(K\) allowed times per site, the surviving intersection with the span of the remaining shifted rows has dimension at least \(q-O(K^2R^{m-2})\). This is a dimension bound in the actual algebraic row span. It does not require that the individual spanning rows carry single labels.

In (TG4) multiplying a crossing product \(\|F_{b-k}\|\|F_{b+k+1}\|\) by \(e^{-2\alpha b}\) gives \(e^\alpha\|G_{b-k}\|\|G_{b+k+1}\|\). Summing over distinct marked times and using stationarity gives the displayed global bound with that sign. The additional energy doubling assumption is needed for the stated conclusion about a single site.

## 2. TGR and separation rank

The skew product on the transverse division ring has the correct right coefficient convention. Conjugation by \(U\) preserves that ring. The extremal coefficient of a nonzero series bounded on one side is invertible, giving the Laurent series embeddings on both sides by the formal geometric series. These embeddings send a prescribed polynomial monomial exactly to its one time coefficient. Hence after passage to the localized pointed family with root equal to one, the separately projected coefficient arrays at each heat time have rank at least \(q\) on the original ball. Applying TG over the complex ultrapower uses only finite sums of squared moduli with strictly positive weights, not a uniform lower bound on the masses.

The shear in (R5) follows from
\[
     T_\nu U^{b+1}
             =e^{-(b+1)Q(\nu)}U^{b+1} X^{(b+1)\nu}T_\nu .
\]
The leading exponent of the left side of (R5) is consequently
\((v_b+\nu,w_b+(b+1)\nu)\). It is a value on the *span* of the neighboring coefficient lists. It need not be a leading exponent of any individual neighbor. Clearing a common right denominator preserves additive differences of transverse values and shows that the number of values of a finite-dimensional span is at most its dimension. This is precisely the bound needed for \(D_y\).

For fixed \(v\), the \(d+1\) projections have independent kernel lines \((0,1)\) and \((-e_i,1)\) on the remaining coordinates. Changing basis to those lines gives the stated entropy proof of the finite projection inequality. Hölder on the fibers gives \(M_y\le D_y^{1+1/d}\). Summing squares and using degree on both ends of edges gives
\[
      cR^{m+1}\le \sum_y M_y^2
                \le C\sum_{z\in B_{L+R+1}(x)}r_z^{2+2/d}.
\]
Thus the maximum is at least \(cR^{d/(2d+2)}\) at the critical dimension, giving exponent \(2/5\) for \(d=4\). Right multiplication of the entire neighbor list at a fixed \(b\) by the same nonzero factor merely changes the chosen leading exponent at that \(b\), so the proof applies to \(\widehat r_y\) too.

For the normalization by \(C_{y,b}^{-1}\), the neighbor span contains \(1\) and \(2dM_y\) independent distinct phase monomials. Write \(R_z(b)=C_{z,b+1}C_{y,b}^{-1}\). If \(P(y,y)>0\), the equation \(\sum_zP(y,z)R_z(b)=1\) places all \(R_y(b)\) in the span of \(1\) and the lists at \(z\ne y\). Thus the total dimension of the nonloop lists is at least \(2d M_y\), and one distinct neighbor attains the claimed order. This removes any ambiguity about a loop in the term adjacent pair.

## 3. VC packet propagation and conservation

The projection to one axis is a group homomorphism for the law of [CE](compact_equality.md). With \(F_g(y)\) the full Laurent polynomial supported on the packet, \(L_\nu\) sends that packet bijectively to the packet at \(p(s_\nu)g\). Applying the packet projection to (VC1) gives (VC2), including any cocycle factors inside \(L_\nu\). In particular a nonzero packet forces at least one actual occupied successor at a neighboring site.

For a given starting packet \(F_g(y)\ne0\), *all* its distinct forward monomial translates in the full group are independent. Indeed the group lexicographic order is bi-invariant and the greatest term in a nonzero polynomial product is unique. This remains true when many translates have the same projected label. They lie in the span of the actual neighboring packets by iteration of (VC2). The argument extracts an independent sublist of those actual packets, with no assertion of a separate site for each translated polynomial. Lists from disjoint projected regions are jointly independent. This distinction is sufficient both for covering in §3 and for moving independent horizontal families in §5.

For a fixed prescribed word the backward index starts with the idle and uses \(-\nu_j\), offset one step from the forward index. The order of the displacements and inverse operators gives
\[
      PD_{\nu_{j+1}}V_{j+1}=V_j,\qquad
      PD_{-\nu_j}W_j=W_{j+1}.
\]
Consequently the row sum of (VC3) equals \(Q_j\) and the column sum at \(z\) equals
\[
       \pi_z (P D_{-\nu_j}W_j)(z)^*D_{\nu_{j+1}}(z)V_{j+1}(z)
           =\pi_z (D_{-\nu_{j+1}}W_{j+1})(z)^*V_{j+1}(z).
\]
This uses both real detailed balance and conjugate phase labels. The charge at layer zero is a positive Gram summand. Keeping only nonzero edge matrices is legitimate because the two divergence equalities are unchanged. Interior layer-\(N\) vertices with zero charge have zero net divergence even if individual incident currents are nonzero. All exterior vertices are sinks, so no equation is needed there. At any cut avoiding sinks the signed crossing sum is a positive Gram matrix whose rank is at least the number of selected initial vectors on that side. Adding unit source edges gives a cut bound for integral max flow from the selected entries. The paths can be taken edge disjoint in the undirected graph by canceling opposite unit flows.

For each fixed word a nonzero edge at earlier layer \(j\) has two actual occupied marks with time gap \(2j+1\). These marks determine \(j\) and then \(g\) by inverse permutation, even if the chosen path traverses the edge backwards. Hence the \(K^2\) bound concerns the entire path family, including repeated visits to the same physical edge at different layers. At a physical site the total incidence is bounded using both orientations and the degree bound. The marks at two consecutive path edges need not coincide at their shared physical site. Every incident mark is within \(O(t)\) of the initial group position, which suffices for the frozen-group limiting curves.

For the appended idle and pure word \(h=(b,0,j\ell e_i)\), the automorphism \((b,v,w)\mapsto(-b,v,v-w)\) sends \(s_\nu\) to \(s_{-\nu}^{-1}\) and sends \(h\) to \(h^{-1}\). Thus the terminal pair is \((u^{-1}g,ug)\) for \(u=p(s_0)h\). The ordered pair determines \(u^2\) and therefore \(u,g\). One representative per choice of \(h\) prevents counting multiple words with the same product. With \(t=\lfloor R^\alpha\rfloor\), \(1/3<\alpha<1\), the average number of terminal sinks is \(O(K^2R^{m+1}/t^3)=o(R^m)\). For each such sink the total incoming path count is bounded by its degree. A common word therefore leaves only \(o(R^m)\) paths failing to reach the exterior, for any given independent list. There is no requirement that this word work for every list simultaneously.

## 4. The limiting and horizontal arguments

The disjoint escape construction gives the upper bound \(O(R^m)\) on the size of any independent list in the bounded region, since each surviving entry spends at least \(R\) visits and total visits are \(O(R^{m+1})\). Even for many group-separated origins over one physical ball, the estimate uses a single enlarged physical ball and a common choice of short word. Group margins for any fixed finite family are available by choosing the initial scale sufficiently small compared with the test radius. Hence the physical covering bound follows by packing the independent lists generated by these origins.

For the lower mass estimate a single starting packet supplies \(\gtrsim(rR)^m\) independent entries. A fixed small multiple of \(rR\) visits per surviving path stays in the required enlarged ball by the jump bound and \(t=o(rR)\). Their normalized occupation measures project to bounded densities in physical space by separated-site packing and bounded congestion. A weak limit therefore charges the product ball by at least \(c r^{m+1}\) and is controlled by product Hausdorff measure, because physical projection is Lipschitz. The covering estimate supplies the reverse bound. The same argument for arbitrary independent lists gives the vertical curves of (VC5). Freezing their original group labels is allowed by the uniform \(o(1)\) scaled displacement at every visit, not by exact preservation of the label at a path vertex.

The class of pointed limits is closed under the further blow-ups used in §4. A sequence of approximants may be chosen diagonally with physical and projected margins still unbounded, since each successively required window is fixed before selecting its approximant. The dimension-maximal space \(W\) of Euclidean translation symmetries can be chosen because its possible dimensions are finite in number. For \(S=W\times S'\), the claimed lower ball bound for \(S'\) follows by covering the \(W\)-factor at the various radii of a cover of \(S'\) and invoking the lower bound on \(S\). The same product covering yields (VC6).

If a positive occupation mass has physical velocity outside \(W\), one can fix a positive separation from \(W\), approximate the velocities with a finite net, and select a positive-measure compact set with (VC7) for one velocity and scale. The velocity-net error can tend to zero while the separation stays fixed. At a density point the two-sided ball bounds exclude relative holes in that set in any fixed scaled window. Thus (VC7) holds at every point in the blow-up for every fixed real displacement, and a further limit gives a new whole translation line transverse to \(W\). Maximality excludes this. Since the physical paths are Lipschitz and hence absolutely continuous, their projections onto \(W^\perp\) are constant almost surely. Their group labels were frozen. This gives (VC8) for every independent-list limit in a common bounded window, including the time slices of the horizontal families.

The horizontal transport uses a nonzero exterior product and (VC2) to select an actual independent successor list at each step. Each fixed-time limit is dominated after projection by a common multiple of \(\sigma'\). Weak convergence at zero therefore extends to convergence on all Borel sets of the common compact region by \(L^1(\sigma')\) approximation. This justifies transferring the almost-everywhere differentiability assertion to the starting distribution in (VC9). No differentiability at time zero of an individual path is assumed.

The final three moves use the fixed velocities from a common positive-measure set and \(o(r)\) returns to it by the same absence of relative holes. The physical errors sum to at most \(2\eta r+o(r)\). In the right-invariant metric left multiplication conjugates the error and costs at most \(O(u+\sqrt{ru})=o(r)\) for \(u=o(r)\). The central differences of the ideal endpoints have magnitudes \(|\lambda-\lambda'|\,r^2|\ell_\infty e_i|\). Thus the group separation at scale \(r\) contradicts the bounded covering over the physical ball of radius \(3\eta r\) for sufficiently small \(\eta\). The argument is valid on the projected factor \(S'\), which inherits the covering bound by taking representatives with zero \(W\)-coordinate.

## 5. VC denominators and monic supports

For a finite test ball and its neighbors, a common right denominator over the full algebra sends a nonzero localized root to a nonzero polynomial while preserving all left equations. It need not preserve a previously assigned sparse support. The support conclusion is for the cleared presentation. In (VC10) one can instead clear in the subgroup algebra. A nonzero right coefficient remains nonzero in the same left coset and different cosets have disjoint polynomial supports. This proves the denominator-independent assertion precisely for the finite coset presentations stated.

In §7 the primitive rational projection gives finitely many possible relative integer witnesses in any fixed group ball. Right recentering preserves monicity, changing the transverse coordinate by an affine expression. Dependence on each recentering label can enlarge coefficients but only uniformly change degree. Retaining bounded physical neighborhoods in an ultrapower preserves the witness assertion for each fixed radius and bound. The top-prime argument of [CL](compact_sharp_loci.md) then applies to this family. A nontrivial integer central translation would force a polynomial in its integer multiples with nonzero leading coefficient to vanish identically in a characteristic-zero field. Thus a putative top prime has stabilizer with injective horizontal projection. Conjugation separates the finitely many witness translations, and the finite-partition rule forces too many translated primes at one row. This checks the use of projection in the monic restriction. The restriction does not assert monicity of arbitrary localized rows.

## 6. VH and positions with all heat powers forgotten

The position \((Ev,E(w-bv))\) is constant on each left coset \(gH\) of the subgroup with \(Ev=Ew=0\) and arbitrary \(b\). Conversely equality of two such positions gives \(E(v'-v)=0\) and \(E(w'-w-(b'-b)v)=0\), which is exactly membership of \(g^{-1}g'\) in \(H\). Thus even though this projection is not a group homomorphism, every left letter permutes the position fibers. The packet argument of VC survives intact. Direct substitution yields both permutations in (VH2).

Following one sign of a letter with \(|Ee_i|\ge1/\sqrt d\) for \(\lceil R^3\rceil\) actual successor steps gives \(s\gtrsim R^3\), with the sign selected by the starting dot product. The physical test margins still tend to infinity after division by \(R\). The hypothesis of VH bounds *all* positions per site. A bound merely near the original position would not justify moving the origin this far.

In the rotated frame the central increment of the right difference is
\[
       \Delta w'-b'\Delta v'
            =\ell_2\nu+(a/s)(v'+\ell_2\nu).
\]
On a bounded scaled region the error is \(O(R^2/s)\) and tends to zero. This keeps both forward and inverse steps uniformly bounded there. Iterating \(O(R)\) steps introduces \(O(R^2/s)\) error in \(b'\) and \(O(R^3/s)\) in \(w'\), which vanish at their respective scales. In particular uniform upper estimates on fixed compact windows apply to the short paths and the horizontal motion limits.

At an ordered physical edge the earlier and later marks determine \(j\) by rounding the first central-coordinate difference divided by \(s\). The error is \(O((Rt+t^2)/s)=o(1)\) uniformly for bounded scaled starts. The earlier mark and \(j\) recover the initial position by invertibility. For the pure mixed words the terminal midpoint recovers \((u,z)\), and the half central difference in the first coordinate divided by \(u_1\) recovers \(b+1\) up to \(O(t^2/s)\). Then the nonzero vector \(Ee_i\) separates all selected integers \(l\). This recovers both multiplicity bounds necessary for the matrix current argument even though the original time coordinate is absent.

Finally, under recentering at \((u_c,z_c)\) one has
\[
  b''=b'-b_c'+O(R^2/s),\qquad
  (z''_2-z''_{c,2})=(z_2-z_{c,2})+v_c'(b'-b_c')+O(R^3/s).
\]
Adding the product of the new time and angular coordinates gives \(w'-w_c'-b_c'(v'-v_c')+O(R^3/s)\), the desired right difference. The reverse estimates follow by exchanging centers, since \(s_c=s+O(R)\). Diagonal approximants may enforce \(R^2/s\to0\) after each fixed rescaling. The limiting product with \(\mathbb R\) consequently admits the same maximization over physical translations. Both orders of the final horizontal motions give the same extra real coordinate, and their nonzero commutator in \(G_1\) supplies the contradiction. The subgroup common-denominator assertion follows by the same finite-box argument on the lattice \(\ker E\cap\mathbb Z^d\), allowing rank zero as well.

The checks here are algebraic and geometric. No numerical choice of coefficients, no uniform lower bound on local packet amplitudes and no regularity assumption on limiting fibers enter the rank or conservation proofs.
