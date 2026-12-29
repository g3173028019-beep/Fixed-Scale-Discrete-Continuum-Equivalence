# Independent review of the compact-error constructions and a placement obstruction

**Finding.** I found no blocking defect in [CF](compact_frames.md), [CT](compact_tracks.md) or [CI](compact_immersion.md). In particular the immersed geometry gives the stated sufficient dimensions \(3d+4,4d+4,5d+5\) for compactness, the weak Schatten bound and the logarithmically improved bound, respectively. The compactness estimate uses a small positive exponent depending only on \(d\). For the first four-torus phases the corresponding sufficient dimensions are 16, 20 and 25. Sections 1–4 give the analytic checks. Section 5 proves a separate lower bound for the intermediate coefficient graph. It limits further savings by relabeling that graph.

## 1. The rotating frame

In CF, after undoing \(U_i\) and the earlier factors, the vector to which \(R_i\) is applied has zero \(e_i\)-component. All later factors fix \(e_i\). Its radial component differs from \(r_i\) by at most \(r_i/9\), so projection recovers the angle modulo one and differentiation gives the positive speed in (CF3). Earlier summands have zero \(e_i\)-component, proving the coordinate estimate. This includes arbitrary permitted rotations mixing the additional axis.

The quaternion paths are in orthogonal real planes on the unit sphere, and their common endpoint \(D\) permits smooth concatenation with stationary ends. The terminal quaternion produces exactly \(R_i(w)\) upon conjugation and is periodic in \(w\) with period two. At an increase in strip index the new \(t\) is the old \(t+w\), so the frames as well as the points match. The generator \(X=\partial_b+v\cdot\partial_T\) freezes \(t\) in a strip. A unit \(v_i\)-change at fixed \(T,b\) has \(t\)-speed at most \(1/L\), and a central shift has \(t\)-speed \(1/L^2\). Compact parameter domains thus give (CF5) globally. Purely horizontal changes of \(b\) with \(T\) artificially held fixed are not required.

For the product of frames the telescoping norm bound is the sum of the individual differences. At scale \(k\), writing \(\xi=W_kP_ke_i\), the next finer summand is perpendicular to its own \(\xi\), and the change in \(\xi\) costs \(O(x)\) when the central coordinate changes by \(x L_k^2\) in sup norm. The twice-finer projection at either point is exactly
\[
 \langle G_k G_{k-1}h_{k-2},P_k e_i\rangle
    =\langle G_{k-1}h_{k-2},a_i'\rangle
    =\langle h_{k-2},e_i\rangle .
\]
The coefficient bound \((80/27)e^{1/50}<3.1\) follows from \(x>3/(4B^2)\). The projected main speed \(16\pi/9>5\) leaves room for the uniform Taylor remainder. The finer tail relative to \(x\) is \(O(B^{2-3\gamma})\), which tends to zero. As \(d\) is fixed the smallest \(r_i\) is a positive constant. For the remaining range of \(x\), compactness and injectivity on the torus give uniform separation.

Subtracting the origin and taking a diagonal subsequence uses only fixed edge estimates on a countable connected graph. The central lower estimate applies eventually to each pair. The sublinear upper estimate follows by summing \(O(L_k^\gamma)\) below the word distance and \(O(tL_k^{\gamma-1})\) above it. Flooring after sufficient fixed dilation preserves separation at common \(b,v\), the upper bound and the generator bound. I reran [the frame diagnostics](compact_frame_checks.py). They passed, including both projection identities, with the maximum derivative residual below \(1.6\cdot10^{-12}\).

## 2. The immersed improvement

The two half-arcs of \(h_0\) in CI are full circles, tangent at the origin, reached at integer and half-integer parameters. The forced coincidence has parameter gap \(1/2\), outside the interval used in (CI1). Their periodic derivative is continuous and Lipschitz even at the two changes of slope of \(\varphi\). The real angle field in §2 has range length at least \(6\pi/5\) in the end regimes by the displayed two-point comparisons. In the middle, \(\varphi(t+1/2)=-\varphi(t)\) cancels both interpolated angle terms when averaging two values, giving range length at least \(2\pi\). The angle image is an interval by continuity. Its unit vectors therefore escape every closed semicircle.

For any unit vector \(\xi\), \(\max_t\langle \xi,V_{w,u}(t)\rangle\) has a strictly positive joint minimum over the compact parameters. The uniform Lipschitz bound in \(t\) gives an interval of fixed positive length on which the pairing exceeds half this minimum. This proves uniform coercivity of \(I\). The minimizing vectors are in a common compact ball since \(I(0)=1\). The Hessian is positive definite by the spanning condition and uniformly so on that ball. The parameter Lipschitz estimate on the gradient and the two minimizing equations now give the asserted Lipschitz dependence of \(\lambda\). In (CI2) the weighted mean vector is zero, so the integral is periodic and parameter bounds extend from a single period without accumulating error in \(t\). At \(u=1\) the offset \(h_0(w)\) gives exactly \(h_0(t+w)\).

For \(i<d\) the later rotations leave \(e_i\) fixed and the final planar curve lies in its perpendicular space. The earlier tangent calculation therefore applies to (CI3). At ordinary scales all \(U_i\) fix \(e_d\), so the last coordinate estimate in (CI4) is valid without contamination from the larger radii. The speed is at least \(2\pi(0.99)r_i>6.2r_i\) for the outer directions and \(4\pi r_d\) for the last. On exceptional scales the uniform positive speed and Lipschitz derivative suffice at small differences. No global injectivity of an exceptional curve is used. For \(d=1\) the outer rotation list is empty and the same argument applies.

In (CI6) the marked intervals have no self-intersection under the specified first \(m_0+3\) powers of \(B\) modulo one. In the stated example the largest dilated endpoint is at most \(1.1/B^2\). At most one mark affects the two sums in (CI7). The difference \(h^\circ(l+2)-h^\circ(l)\) is exactly one for \(l=-2,-1,0\), and otherwise at least \(-4/(m_0-2)\), including both support boundaries. This proves the exceptional suppression and ordinary ratio bounds. The possibly large Lipschitz constant of the cutoffs affects only the \(b\)-estimate for fixed \(B\). It does not enter the central comparison.

At the smallest admissible scale the lower bound is \(x>\delta/B^2\), and \(x>(9/20)/B^2\) when the preceding scale is ordinary. The twice-finer term in the all-ordinary case costs at most \(2.02 e^{1/25}r_i x/(9/20)<4.7r_i x\), less than the projected main \(6r_i x\). In the exceptional case (CI5) bounds its cost by \(c_1x/4\). Coarser terms, frame changes, the adjacent finer level and levels at least three steps finer are \(o(x)\) uniformly as \(B\) increases. These estimates use the lower threshold of the preceding scale, irrespective of the threshold of the main scale. The non-small range occurs only at an ordinary scale. Thus the group estimate used in CT holds in \(2d+1\) central coordinates.

## 3. Slot paths, frequency windows and reservoir geometry

For CT's mesh \(m_R=\lfloor R^\sigma\rfloor\) the guard widths eventually exceed every fixed observed shift. At comparable radius only boundedly many profiles are nonzero at either endpoint of a shifted pair. Their variation is \(O(R^{-1}+m_R^{-1})\). The angular derivative divided by \(\cos t\) and the logarithmic derivative of \(\cos t\) are bounded by \(O(R_0^{\sigma-3})\) on the ramp and \(O(1/r)\) beyond. The profile contribution after division is controlled by \(\tan t\) times profile variation, \(O(R_0^{-2})\). On the positive support of \(b_p\) the smallest nonzero \(\sin\theta_p\) is bounded below by \(\sin(\pi/(2T))\), with \(T\) fixed before \(H\). These checks give the required ratio bounds in [KT, §3](../dimensions_20261227/kernel_anytime.md).

The state displacement can exceed the window mesh but is \(O(R^{1/4})=o(R)\), so every actual incidence has comparable radius. The exponent correction from \(T_{\rm state}\) is \(O(b R^{5/4})\) against the leading \(b R^2\) in [KL, §3](../dimensions_20261227/kernel_lattice.md). The total number of windows, states and slots at one scale is polynomial in \(R\). Enlarging \(B_0\) controls the total ordinary Gram contribution of subprincipal rows even after counting all those windows. The signed copies cancel from the weighted Gram. Iteration of the scalar recurrence costs \(\exp(O_{B_0}(L\log R))\), absorbed by the heat factor.

For the chosen \(\sigma\), the exponent in \(DM^2\) is \(\gamma/4+2d\sigma=(1+\gamma)/8<1/4\). There is room for both the approach and the return at each rotation, the diagonal factor and the last identity. The two moving slots intentionally meet. Other slots stay at separation at least \(D\) from the pair's interval and from one another. A fixed address determines the window, depth, \(b\) and \(v\), then at most two slots, then at most one central state per slot, before the bounded extra labels. Every nonzero factor or adjoint entry joins slots whose path values differ by at most one. The state steps multiply on the right by bounded group elements, including the first reversal, so all displacement bounds hold.

At equal dyadic scale distinct window centers either differ by \(P\) or more in one coordinate or have distinct residues. The latter give separation at least \(P\) in a residue coordinate. Each box loses at most \(2C_3 L\) of that distance in the pairwise estimate. Across dyadic scales the dedicated \(R\)-coordinate separates boxes by a multiple of the larger radius. Within a terminal window two distinct slots retain separation \(D-2C_2L^\gamma\) in \(z\), which dominates \(O(m_R)\) since \(\sigma<\gamma/4\). This proves the joint Lipschitz prescription, including zero, even after forgetting \(v\). The componentwise infimum formula gives integer values because all terms are integers and bounded below using the prescription at zero. The smaller coordinate count in CI still allows the \(2d+1\) offset entries.

At a terminal slot the last identity makes the incident parent use the same slot and a bounded change of \(v\). Consequently each required \(p\) is \(v+\Phi(z)+O(1)\), even if the row's own raw amplitude is zero. For a fixed \((z,p)\) only boundedly many \(v\)'s can occur, and the fiber bound just proved covers their rows. Thus a fixed copy count suffices for (CT5). A sheet determines \(p\) from the address. Neighboring grid points require only bounded changes of \(v\). For interacting frequencies the boxes are nested with uniformly bounded difference of radii. Each clamped point has boundedly many preimages, and contracting the matching edges of the proposed bipartite tree gives the tree of the smaller box with the extra leaves attached. This verifies the connectivity, degree and displacement requirements.

The completion is local in frequency. After cancelling leaf requirements, the reverse term from each assigned group sees only the finitely many nearby frequencies of that leaf. The identity \(F^*G_{\rm out}=[I,A_1,\ldots,A_m]^*\Lambda_{\rm out}[I,A_1,\ldots,A_m]\) follows from the two Gram identities. Subtracting Hermitian couplings preserves Hermiticity, so the row totals and adjoint column totals agree. Peeling a tree costs at most the sum of the initial norms. In the one-frequency case the remaining diagonal is Hermitian by subtracting each branch contribution with its adjoint. Polynomial list sizes and inverse simplex norms preserve rapid outer decay. The near compression touches only polynomially many rows with addresses \(O(1+H)\), since \(\Phi(0)=0\) and its Lipschitz constant is fixed. Contracting the near region therefore has polynomial multiplicity and preserves the uniform jump bound.

## 4. Stationarity and compactness after lifting

For CF the replacement in [KL, §§5, 8](../dimensions_20261227/kernel_lattice.md) keeps the raw frequency address and ordinary depth. In the logarithmic version the extra window index distinguishes dormant slots, and \(\Psi(p-v)\) changes by a bounded distance for bounded changes of \(p,v\). The state map grows at most linearly in word distance, so the same near-region contraction works. In CT the moving slots and terminal extension replace these other frequency addresses. In both variants the resulting coefficient jump bound and the path length needed for the positive motion are independent of the auxiliary cutoff \(H\).

The transfer normalization in [KL, §6](../dimensions_20261227/kernel_lattice.md) uses the balanced head split of [D1–D2](../dimensions_20261227/duality_max.md). Local group proportions are \(p_u/(p_u+p_v)\) and \(p_v/(p_u+p_v)\), including the split pieces grouped by their base. Thus the path products \(T_{uv}\) preserve constants and their adjoints under the conditional measures are the reversed products. In probability coordinates the factor \(\sqrt{p_v/p_u}\) makes the lifted block self-adjoint and intertwines the lift \(q_a\mapsto q_a/\sqrt{p_u}\). After conditional normalization its entries are contractions times the original scalar coefficients. Polynomially many near channels per type and the rapid matrix bounds still give the required strict spectral norm gap.

The path domination constant is independent of \(H\). Neighboring type mass ratios are bounded in both directions by fixed constants and the positive motion has a holding term. Hence the high correction is bounded by \((\delta_0/2)B'\) after increasing \(H\), as in [KT, §5](../dimensions_20261227/kernel_anytime.md). The conditional label norms grow at most polynomially because the selected amplitude event involves only finitely many observed signs. The angular head law keeps the low heat contribution positive by summability. The invariant low projection of KT §6 replaces its reference density by an average of strictly positive densities with the same minimum. This is the needed entrywise argument for the quotient. The half-step fixes the unit and is self-adjoint, so the site masses are stationary. Its square is positive semidefinite with the desired complete cutoff. Splitting conditional atoms at the final placement preserves the comparison as an isometric copy with zero action on the new orthogonal directions. Loops and all nearest neighbors persist.

For the compactness estimate the principal channels have pointwise phase multiplication. Conjugating by the unitary Fourier transform in each window makes the error for a shift a diagonal profile difference followed by the shift. Its tail operator norm is bounded by the supremum of the vector profile differences, without summing coordinatewise errors over all frequencies. Guard positions prevent wraparound. For all other channels the entire omitted isometry has tail norm bounded by the supremum of \(b_p\), by the ordinary Gram identity. Bounded observed multipliers and finitely many shifts then suffice, even though the nonprincipal multiplication equations are compressed. Removing \(O(N^d)\) inputs and using the approximation-number characterization gives the stated singular-value estimates. Restricting to invariant and then reached inputs can only decrease them. The logarithmic bound gives the series \(\sum_{j\ge2}1/(j\log^q j)\) for the \(S_{d,q}\) test, finite for every \(q>1\).

## 5. A sharp obstruction for the intermediate graph

**Proposition RCT.** Consider CT on a torus with all signed first phases, with the state copies and scalar coupling rule of KL §3, the scaled signed diagonals of KT, and the final identity padding of CT §3. The real coefficient graph before balanced lifting admits a bounded-jump map with uniformly bounded fibers into \(\mathbb Z^s\) exactly for \(s\ge3d+3\). In particular the depth coordinate cannot simply be dropped from CI's type placement.

This statement concerns the graph specified by this solver. It gives no new obstruction on the ambient lattice of an arbitrary realization. Redesigning the graph or its relation to the stationarity construction remains possible.

### 5.1. Forward and return edges survive in the actual matrix

Fix a window. Use states of offset \(\zeta=0\) and write \(u=(b,v,T)\in G\). The forward letters are \(s=0,\pm e_i\), with
\[
             u_s=u(1,s,0)=(b+1,v+s,T+v).
\]
Let \(X_\ell(u,w)\) denote the \(2m\)-by-\(2m\) scalar coupling between these two sets of signed copies at successive positive depths, with the unitary slot factor \(B_\ell\) stripped off. Use zero for a missing edge or state. We analyze the actual sums of coefficients, since formal reachability alone would not ensure any lower bound.

Let \(D\) have rows \((1,\varepsilon c_0 e_i^{\mathsf T})\) for copies \((i,\varepsilon)\), \(\varepsilon=\pm1\), in the order of KL's scalar and \(m\) multiplier columns. Let \(T_0\) have column at \((i,\varepsilon)\) with scalar entry \(\mathbf1_{i=1}/2\) and multiplier entries \(\varepsilon e_i/(2c_0)\). Thus \(T_0D=I\). Write \(P_0=DT_0\). Then \(P_0^2=P_0\), \(P_0\mathbf1=\mathbf1\), and \(P_0^*\mathbf1\) is \(m\) on the first pair of copies and zero on all others.

For a letter \(s\), write \(r_s\) for its row of coefficients in \([I,A_1,\ldots,A_m]\) multiplied on the right by \(T_0\). Thus \(r_sP_0=r_s\). For \(s=0\) this is the row with value \(1/2\) on the first pair of copies and zero elsewhere. For either sign of a basis shift the corresponding cosine gives a nonzero real entry on its pair of copies. All frequencies used here are sufficiently far from the near cut.

In the next calculation \(b\ge2\), so that neither the ordered state pair \(u,u_s\) nor its reverse involves the special first reversal. Denote by \(\lambda(u)>0\) the scalar heat factor in (KL4) after removing the change of state. Direct substitution of the two-child rule gives
\[
 \begin{split}
  a_{\ell+1}X_\ell(u,u_s)
    &=a_\ell\lambda(u)\mathbf1 r_s
            -a_{\ell-1}X_{\ell-1}(u_s,u)^*P_0,\\
  a_{\ell}X_{\ell-1}(u_s,u)
    &=-a_{\ell-2}X_{\ell-2}(u,u_s)^*P_0 .
 \end{split}
\]
The first line is applied when \(u\) is present at depth \(\ell\). The second is zero if the earlier edge is absent. Indeed the \(u_s\)-to-\(u\) direction lowers \(b\), hence has no direct heat term. Incoming terms restricted to the given parent state have the common slot factor after \(B_{\ell-1}^* F_{\ell-1}=F_\ell\), and resolving their block coefficients multiplies them by \(DT_0\). Different state labels remain distinct in this rule.

Consequently
\[
 X_\ell(u,u_s)=
  \frac{a_\ell}{a_{\ell+1}}\lambda(u)\mathbf1 r_s+
  \frac{a_{\ell-1}a_{\ell-2}}{a_{\ell+1}a_\ell}
             P_0^* X_{\ell-2}(u,u_s)P_0.
 \tag{R1}
\]
All amplitudes are positive. Induction for this fixed state pair shows that the matrix is a strictly positive multiple of \(\mathbf1 r_s\) plus a nonnegative multiple of \((P_0^*\mathbf1)r_s\). The second term is absent at its first occurrence. Thus every parent copy has a nonzero forward edge to the indicated real target copy. In particular for \(s=0\) the reverse edge at the next layer has a nonzero real entry from the first positive copy of \(u_0\) to the first positive copy of \(u\), since its matrix is \(-a_\ell X_\ell(u,u_0)^*P_0/a_{\ell+2}\). This realizes a two-level return to the same \(u\).

Only \(o(L)\) layers are needed before the identity padding in CT. Hence depths \([L/2,3L/4]\) use identity slot matrices for large windows. Fix a slot where the profile is nonzero. States of offset zero there have nonzero raw rows by (KL3). In this interval all the real edges just proved are present on the real components at that slot after splitting complex rows. No internal edge is altered by the reservoir completion. Use the first positive copy as representative. Other copies of this state are within two steps of it via a common forward idle neighbor, if the next level is in the interval. Thus canonical representatives of a forward edge are at distance at most three, and a two-step return uses distance two.

### 5.2. Arbitrarily large balls

In \(\mathbb Z\times G\) write the vertices as \((\ell,b,v,T)\) and let
\[
      \Gamma=\{(\ell,b,v,T):\ell-b\in2\mathbb Z\},\qquad
      A_s=(1,1,s,0),\qquad Z=(2,0,0,0).
\]
Use the symmetric generating set of \(A_s,Z\) and their inverses. Indeed \(A_0^{-1}A_s\) gives an individual \(v\)-step and its commutator with \(A_0\) a central step. The remaining coordinates are supplied by \(A_0,Z\). This torsion-free two-step nilpotent group has abelianization rank \(d+2\) and commutator rank \(d\), hence growth degree \(3d+2\). Its Carnot completion is nonabelian.

Every finite ball in \(\Gamma\) can be translated into the indicated interior state interval of a sufficiently large window. For any prescribed \(v,T\) a finite forward word achieves displacement \(v\), initially with some central value \(T'\). Prepend pairs of letters \((s,-s)\), each contributing central value \(s\) and zero displacement, to add \(T-T'\). Prefixing idle letters does not change \(v,T\). Thus all sufficiently large \(b\) admit a forward history of length \(b\), starting with two idle steps if desired. Those initial steps are present directly since a reverse from a state with \(b=1\) at depth zero or \(b=2\) at depth one is impossible. Thereafter (R1) gives all forward steps and the idle returns give every depth \(\ell\ge b\) of the same parity, up to the depth limit. This part only needs state generation. The earlier slot matrices need not be identities.

For a fixed finite ball, left multiplication by \((\ell_0,b_0,0,0)\) leaves every \(v,T\) unchanged. First choose \(b_0\) large enough for all the histories. Then take \(L\) arbitrarily large and \(\ell_0\equiv b_0\bmod2\) near \(5L/8\). Every translated vertex lies in the interval, with room for the extra idle neighbors. The right moves \(A_s,Z\) are precisely the forward and two-step return moves proved above. Distinct vertices correspond to distinct coefficient rows at the fixed slot and copy. Thus every generator edge in such a finite ball is mapped to endpoints at distance at most three.

### 5.3. Equal growth degree is impossible for a bounded-fiber placement

Suppose the coefficient graph has a bounded-jump placement with fiber size at most \(M\) in \(\mathbb Z^{3d+2}\). Multiply every address by \(M\) and add a distinct integer from \(0,\ldots,M-1\) in its first coordinate within each old fiber. This gives an injection with bounded jumps. The ball construction gives injections of every finite word ball of \(\Gamma\) into that lattice with uniformly bounded image distances on all generator edges. Subtract the image of the identity. Paths from the identity inside the balls then bound the possible images at each fixed vertex. The finite lattice choices permit diagonal extraction. The result is a globally injective map on \(\Gamma\) Lipschitz on every generator edge, hence on the group.

By [Cohen and Pengitore, *Translation-like actions of nilpotent groups*, Theorem 1.2](https://arxiv.org/pdf/1704.06999#page=3), such an injection between finitely generated torsion-free nilpotent groups of equal polynomial growth degree forces isomorphic Carnot completions. The target completion is abelian and the source completion nonabelian. This is impossible, and smaller integer targets are excluded by inclusion in the same lattice. CI supplies the opposite bound \(3d+3\) for the coefficient addresses before balancing, proving RCT. \(\square\)

The independent depth in this obstruction comes from a forward idle step followed by its nonzero return at the following layer. Changing the stationary lifting or reorganizing the coefficient equations may avoid its cost in the final lattice. The general lower bound for compact multiplier errors with all first phases remains [KF](../dimensions_20261227/kernel_freedom.md), \(n\ge3d+1\).

### 5.4. Consequence for the actual stationary construction

**Corollary RCR.** For a first-phase torus band the compact-error construction of [CR](compact_reservoirs.md), retaining its unreplicated internal CT circuits, requires at least \(3d+3\) physical Euclidean dimensions. This lower bound applies before adjoining a full-lattice filler provided the following conditions hold. Each selected coefficient row is represented by a normalized channel supported in a cluster of physical sites of uniformly bounded graph diameter. At most a fixed number of selected channels use any one site, counting a channel throughout its assigned cluster. A nonzero matrix entry between these channels for the half-step forces some support edge between their clusters in the actual step. The dimensions of a particular final lattice would already follow from its nearest-neighbor subgraph. The point here is that the circuit alone forces the same dimension, even if the other physical positions can be chosen freely.

Indeed select one site from each assigned cluster. Every coefficient edge maps to distance at most twice the diameter bound plus one in the physical graph. The chosen map has uniformly bounded fibers. Bounded jumps in a separated physical realization then give a bounded-jump, bounded-fiber map of the coefficient subgraph in §§5.1–5.2 into \(\mathbb Z^n\), by flooring physical coordinates in units of the positive separation and using the finite packing bound in each unit cube. The proof of §5.3 applies to this subgraph alone.

In CR each internal row is used in exactly one ordinary cluster. The number per cluster is bounded after fixing \(H\). All conditional sites there communicate and the half-step has positive holding. The extra-channel matrix is a matrix of inner products against those normalized channels, so a nonzero entry requires a nonzero site-to-site entry between their supports. The half-step is nonnegative. Holding carries each positive edge to its square. Equivalently, the domination argument in CR §6 gives positivity on all conditional pairs for every required spatial pair. The internal matrices in the identity interval are untouched by the near compression or reservoir solution. Thus CR meets the stated hypotheses. This proves RCR, including for the actual step after squaring. The integer dimension \(3d+3\) is sharp **within this construction**, by CR. In particular the four-torus value 15 so obtained is a construction-specific minimum, while the general interval remains \([13,15]\).

## 6. Why changing the local algebra alone does not remove the depth

The same obstruction follows without the particular two-child right inverse. It persists for an entire class of Hermitian constructions with unaltered raw-state matching. The condition on matching matters because finite windows can admit identities among large collections of state matrices.

**Placement convention for RCT2 and RCT3.** All state blocks in any individual finite window are finite-dimensional, with the allowed sizes specified separately below. Spatial addresses are integer lattice points or uniformly separated Euclidean sites with boundedly many selected channels per site. The bound on multiplicity counts all selected channels over all states and levels of the middle interval together in each lattice cell after flooring. It is uniform in the window.

**Proposition RCT2.** Use the forward letters of §5, offset zero, and a raw slot space \(V\) of a fixed window. For each state \(u\) at depth \(\ell\), allow a linear map \(A_{\ell,u}:V\to E_{\ell,u}\) into its channel block, and write
\[
       D_{\ell,u}=[A_{\ell,u}, C_{\ell,u,1}A_{\ell,u},\ldots,
                                   C_{\ell,u,m} A_{\ell,u}].
\]
Here \(C_{\ell,u,i}\) may mix the channels of that state. Absent blocks are zero. Allow arbitrary matrices \(X_\ell(u,w):E_{\ell+1,w}\to E_{\ell,u}\) between successive levels, with the reverse matrices their adjoints. Impose the raw-state equations separately, so that for \(b(u)\ge2\) and \(w=u_s\),
\[
 \begin{split}
 X_\ell(u,w)D_{\ell+1,w}
       +X_{\ell-1}(w,u)^* D_{\ell-1,w}
       &=\lambda(u)A_{\ell,u}(t_s\otimes I_V),\\
 X_\ell(w,u)D_{\ell+1,u}
       +X_{\ell-1}(u,w)^* D_{\ell-1,u}&=0 ,
 \end{split}                                                   \tag{R2}
\]
where \(t_s\) is the row of the coefficients of \(s\) in \([I,A_1,\ldots,A_m]\) of the continuum, before any right inverse. The second equation expresses that the direct heat action has no letter going from \(w\) to \(u\). At the earlier boundary take the missing incoming matrix to be zero, and enforce (R2) through all internal depths. These are the equations obtained by matching the raw factors \(H_\gamma\) of KL independently, with slot transformations included in \(A_{\ell,u}\). A missing state still has zero equations on its zero-dimensional channel space.

Fix a raw unit vector \(e\) on a nonzero interior frequency slot. Assume the state \((2,0,0)\) has \(A_{2,(2,0,0)}e\ne0\). On the long middle interval \([L/2,3L/4]\) require only that the channel positions supporting the \(m+1\) columns of \(D_{\ell,u}\) for this slot lie within a uniformly bounded diameter for each \((\ell,u)\), with uniformly bounded multiplicity of such state bundles at any position. Distinct states and levels use distinct channel blocks. Then any bounded-jump Euclidean placement of these channels subject to these conditions requires at least \(3d+3\) dimensions. This applies with arbitrary amplitude choices and arbitrary right inverses. For complex matrices interpreted by splitting rows into real and imaginary parts, put the two parts at the same location or at uniformly bounded distance.

**Proof.** Put \(Y_\ell(u,w)=D_{\ell,u}^*X_\ell(u,w)D_{\ell+1,w}\). Project both equations in (R2) on the left by the respective adjoint feature matrices and eliminate the reverse term. The result is
\[
 Y_\ell(u,w)=Y_{\ell-2}(u,w)
          +\lambda(u)D_{\ell,u}^*A_{\ell,u}(t_s\otimes I_V).
\]
Consequently for any component \(i\) of \(t_s\),
\[
    (Y_\ell(u,w))_{(0,e),(i,e)}
       =\lambda(u)(t_s)_i
          \sum_{\substack{h\le\ell\\ \ell-h\ {\rm even}}}
                           \|A_{h,u}e\|^2 .
 \tag{R3}
\]
Here component zero is the unit letter. The first row of the projection was chosen precisely to obtain a sum of nonnegative squared norms. Neither phases nor opposite signs among coefficients can remove this sum.

Once \(A_{h,u}e\ne0\), every later admissible depth \(\ell\) of the same parity has a nonzero projected edge from \(u\) to \(u_s\), by taking \((t_s)_i\ne0\). In particular \(A_{\ell+1,u_s}e\ne0\) as its multiplier column cannot be nonzero otherwise. The reverse equation gives \(Y_{\ell+1}(u_s,u)=-Y_\ell(u,u_s)^*\), so an idle step returns to the same state at depth \(\ell+2\) by another nonzero projected edge. Each such edge requires a genuine matrix entry between the corresponding two column supports. Selecting any point in each bundle therefore gives bounded-length forward and two-step return moves and bounded fibers. The translated balls of §5.2 start after two idles, and the same contradiction of §5.3 applies. \(\square\)

This rules out removing depth by changing signs, local bases, amplitude decay or choices of local right inverses while keeping (R2) and localized state bundles. A construction using only aggregate finite-window equations, coupling different raw states within one channel block, or distributing the columns over distant locations would require a separate analysis. RCT2 does not prove an obstruction in those larger classes.

## 7. Splitting copies does not remove the obstruction

We can dispense with the diameter hypothesis in RCT2 when each state has uniformly boundedly many active copies per slot. We give details since the forward and return edges might use different copies of the same state, arbitrarily far apart.

**Proposition RCT3.** Assume the raw-state equations (R2), including the same initial seed and the zero earlier boundary, hold up to an arbitrarily long finite terminal depth. For a fixed interior slot \(e\) call a channel active for \((\ell,u)\) if its coordinate in \(A_{\ell,u}e\) is nonzero. Suppose throughout \([L/2,3L/4]\) that

1. there are at most a fixed number \(K\) of active copies per \((\ell,u)\), and the placement of all these copies has bounded multiplicity at every spatial address,
2. a nonzero entry of \(X_\ell\) joins uniformly close locations,
3. every channel with a nonzero entry in \(C_{\ell,u,i}A_{\ell,u}e\) is within bounded distance of some active copy at the same \((\ell,u)\).

All bounds are uniform over the windows under consideration. The third condition holds in particular for diagonal multipliers or any local compressed multipliers. Active copies need not be mutually close. Then the placement still needs at least \(3d+3\) Euclidean dimensions.

**From the equations to a graph of copies.** Assume a placement into \(\mathbb Z^{3d+2}\), after flooring coordinates if necessary. As in §5 translate growing finite balls of \(\Gamma\) into the interior interval. Equation (R3) ensures at least one active copy at every translated vertex. There is a common finite length bound \(D_*\) for the edges to be described.

For every individual active copy over \(g\) and every forward letter \(s\), at least one active copy over \(gA_s\) or over \(gA_s Z^{-1}\) is within distance \(D_*\) of it. Indeed evaluate the first equation in (R2) at that row and a nonzero component of \(t_s\) at the raw slot \(e\). Its right side is nonzero. One of the two neighboring depths therefore supplies a nonzero entry, and condition 3 gives the claim. Call this the forward property.

A vertical column is a coset \(g\langle Z\rangle\). Number its levels by the exponent of \(Z\). Within such a column join distinct active copies at equal or consecutive levels when their spatial distance is at most \(D_*\), increasing \(D_*\) by a fixed factor if necessary. The translated configurations in the interior have two properties on every finite interval of levels lying there:

* Every copy is connected within the interval to one of its two boundary levels.
* Some path within the interval joins its bottom level to its top level.

To see this, fix \(u\) with \(b\ge2\) and use \(w=u_0\). On the bipartite graph of active copies of \(u,w\) over the entire finite depth range, place the real number
\[
      \operatorname{Re}\bigl(\overline{a_\alpha}
                       X_{\alpha\beta} a_\beta\bigr)
\]
on each edge, using the coupling oriented from the \(u\)-row \(\alpha\) to the \(w\)-row \(\beta\) at either adjacent depth. Here \(a_\alpha,a_\beta\) denote the active coordinates at the chosen slot. By the unit component of (R2), the row total at an internal \(u\)-vertex is \(\lambda(u)|a_\alpha|^2>0\), and the column total at an internal \(w\)-vertex is zero. Every connected component meeting \(u\) must reach the terminal boundary. Otherwise the two finite sums would disagree. This uses the zero incoming condition at the earlier end. Project each alternating path onto the \(u\)-vertices. Each pair of edges now changes level by at most one and has uniformly bounded spatial length whenever inside the middle interval. Starting at any interior copy and following the path to the terminal proves the first property by taking the first exit from the interval. Starting at its bottom and taking the last visit to that level before reaching the top proves the second. One can reserve two levels of margin at the ends of the long interior interval throughout.

**Compactness and minimizing the number of copies.** Allow spatial locations in disjoint copies of \(\mathbb Z^{3d+2}\) with infinite distances between different copies. Call each copy of this lattice a spatial class. From configurations on growing balls extract a limit on the whole group. To do so, number the at most \(K\) copies at each vertex and pass to a subsequence on which their counts stabilize pointwise. For every pair of copies record the vector difference of their locations. A diagonal subsequence makes each such difference eventually constant or divergent in norm. Finite differences define equivalence classes, and additivity of the eventual integer differences locates each class in a lattice up to translation. The bound on multiplicity at one address persists. Both vertical properties on any fixed finite interval and the forward property involve only finite configurations and bounded-distance tests. Thus they pass to the limit. The same argument works for sequences already using more than one spatial class.

Among all such global configurations with these uniform bounds and the three graph properties, choose the least possible upper bound \(K_0\) on the number of copies per vertex, requiring a nonempty fiber at every vertex. In **every** configuration with this minimum all copies at any one vertex belong to a single spatial class. Here is the proof.

In any vertical column the second vertical property supplies a connected component unbounded in both directions. For intervals \([-m,m]\) a crossing path visits level zero, and one of the finitely many copies there occurs for arbitrarily large \(m\). Call its spatial class \(Y\). If a second spatial class \(X\ne Y\) occurs in that column, its component is unbounded in at least one direction by the first vertical property. Fix that direction. Both \(X\) and \(Y\) occur at levels unbounded in that direction.

The forward property propagates this last assertion to every column reachable by any word of forward letters. Indeed the two permissible lifts of each letter differ by just one vertical level and \(Z\) is central. At each such column each of \(X,Y\) even has a connected component unbounded in the chosen direction. For example, suppose the chosen direction is positive and every component in the class is bounded above. Then each is unbounded below by the first property. All components reaching a nonnegative level must therefore meet level zero, so only finitely many can do so. Their upper bounds contradict unbounded positive occurrence. The negative direction follows by reversing the vertical numbering. Each of the two components consequently meets every sufficiently far level in the chosen direction, and crosses each interval sufficiently far in that direction by a path staying inside it.

Any finite set of columns has a left translate entirely in the forward descendants of the original column. In the quotient \(\Gamma/\langle Z\rangle=G\) this follows by first translating by \((b_0,0,0)\) for sufficiently large \(b_0\), using the explicit forward words of §5.2, then translating by the original column. Left translate a growing finite ball in this way. For its finitely many columns, a further common translation by \(Z^m\) sufficiently far in the chosen direction puts the entire ball within the range where both classes occur at every vertex and the crossing property holds for \(Y\). Retain only \(Y\) in these translated configurations. All bounded-distance witnesses in the first vertical and forward properties are already in the same spatial class. The crossing property holds by the choice of vertical translation. On all vertices of the ball at least one \(X\)-copy has been discarded. Extracting a limit on growing balls gives a nonempty configuration with at most \(K_0-1\) copies per vertex, a contradiction.

**A Lipschitz section.** In a minimizing configuration the diameters of all fibers are uniformly bounded. Otherwise translate vertices with diverging fiber diameters to the identity and extract another such global configuration. The identity would have copies in two spatial classes, contrary to the preceding conclusion. Choose one representative per vertex. For a \(Z\)-step the two-level crossing property and the diameter bound put the representatives at uniformly bounded distance. For \(A_s\), use the forward property and at most one additional \(Z\)-step, again with the diameter bound. Hence by connectedness all representatives lie in one spatial class. Their map from \(\Gamma\) has bounded jumps and bounded fibers. Refining the fibers to an injection contradicts §5.3. This proves RCT3. \(\square\)

The conclusion now allows arbitrarily separated signed copies and all local choices of multipliers satisfying condition 3. A way around this argument must change a substantive hypothesis, such as separate matching of the raw states, the two-sided level incidence in (R2), or bounded active multiplicity.

**Stronger conclusion.** [Theorem DC and Corollary DC1](stencil_columns.md) remove the bound on the number of active copies of each state at a level. The uniform bound on total occupancy per spatial cell is retained.
