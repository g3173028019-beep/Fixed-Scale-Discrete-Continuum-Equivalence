# A macroscopic obstruction to moving central windows in dimension fourteen

**Result.** In a finite-depth subsystem with a uniformly bounded number of heat-time values and angular displacements per channel, a bounded number of moving central windows of width \(o(L^2)\) cannot reduce the Euclidean placement to \(3d+2\), where \(L\) is the available circuit depth. This holds even if a channel is an arbitrary superposition of all central labels in its windows. Their centers can be chosen separately at every channel and at every depth, with no regularity or algebraic complexity bound. One central projection suffices. For \(d=4\), any such family with arbitrarily large depth requires **at least 15** Euclidean coordinates.

The proof uses neither a copy of \(G\times\mathbb Z\) in the support graph nor a Lipschitz section of it. It allows separate placements at every finite depth, boundedly many channels at a point, arbitrary branching consistent with the jump and occupancy bounds, and no regularity of the lengths of individual tracks. The hypothesis is a local equation on **formal** coefficients. A finite-frequency circuit that uses identities between formal labels only after evaluating them need not satisfy it.

We prove a more general statement with one clock and one angular-central projection. It strengthens the exact-position obstruction [VC](focus_torus_currents.md) in the presence of a bounded clock. Its proof uses matrix currents on entire moving packets. The additional argument is that a bounded clock recovers the layer of an edge, while random terminal displacements still resolve packets of submacroscopic, possibly diverging, diameter.

## 1. Local assumptions and statement

Put \(m=3d+1\), \(n=m+1\). Use the integer label group \(\Gamma\) with real completion \(G_d\) and law
\[
        (b,v,w)(c,u,z)=(b+c,v+u,w+z+cv),\qquad
                    s_\nu=(1,\nu,\nu),
\]
where \(\nu=0,\pm e_j\). Use the right-invariant Carnot distance of [CE](compact_equality.md), with norm comparable to \(|b|+|v|+\sqrt{|w|}\) and dilations \(\delta_t(b,v,w)=(tb,tv,t^2w)\). For a real unit form \(\ell\) on \(\mathbb R^d\) let
\[
         p(b,v,w)=(b,\ell v,\ell w)\in G_1,\qquad
         \theta(b,v,w)=b+\alpha\cdot v,\quad \alpha\in\mathbb R^d.
 \tag{NP1}
\]
Both maps are homomorphisms. The clock \(\theta\) can have arbitrarily large coefficients.

Each vertex of a graph has a location in \(\mathbb R^n\), with at most \(M_0\) vertices in any unit ball. Degrees are bounded by \(\Delta\) and every edge has length at most \(J\) in these coordinates. A ball in the graph is measured in edge counts. At every vertex of a graph ball \(B_L(o)\) let \(u_y\) be a finite formal vector with basis indexed by \(\Gamma\). Coefficients are complex, or over the ordered real and complex ultrapowers of [KF](../dimensions_20261227/kernel_freedom.md). On the interior assume
\[
            L_\nu u_y=\sum_z P(y,z)D_\nu(z)u_z,\qquad
            D_{-\nu}=\overline{D_\nu},\quad D_0=1 .
 \tag{NP2}
\]
Here \(P\) is supported on edges and loops, with positive masses \(\pi\) satisfying \(\pi_y P(y,z)=\pi_z\overline{P(z,y)}\). Signed and complex Hermitian matrices in counting coordinates are permitted. Each \(L_\nu\) sends the basis vector at \(g\) to a **nonzero** multiple of the one at \(s_\nu g\). The factor can depend arbitrarily on \(g,\nu\). No cocycle compatibility beyond the indicated invertible actions is needed.

**Theorem NP.** Fix the geometry, \(d\ge1\), positive integers \(K,K_0\) and a finite \(A\ge1\). There exist \(\epsilon>0,L_0<\infty\), uniform in the forms in (NP1), with the following property. Take \(L\ge L_0\), \(g_0\in\operatorname{supp}u_o\). At every site suppose the clocks of its occupied labels are covered by at most \(K_0\) intervals of length \(A\). Then some site of \(B_L(o)\) has more than \(K\) occupied positions \(p(g)\) pairwise at distance \(>\epsilon L\), all within distance \(L\) of \(p(g_0)\). The clock assumption can be restricted to labels whose projected positions are in this last test ball.

In particular if every site carries only one \((b,v)\), every pair of its occupied projections differs by the pure central entry \(\ell(w-w')\). Their Carnot distance is comparable to \(\sqrt{|\ell(w-w')|}\). For at most \(C_0\) different \((b,v)\), use the theorem with \(C_0K\) in place of \(K\) and take a single horizontal class. Some site and some horizontal class at that site then have more than \(K\) values of \(\ell w\) separated by \(c_K L^2\). This conclusion is macroscopic, including for time tracks confined to intervals of bounded integer length. It does not require a common center for different classes.

## 2. Scaling with graph boundaries

Suppose the theorem fails with \(L_i\to\infty\). By maximal separation the tested projected positions at each site are covered by \(K\) balls of radii \(\eta_i L_i\), \(\eta_i\to0\). Take \(R=R_i\to\infty\) with \(L_i/R_i\to\infty\) and \(\eta_i L_i/R_i\to0\). Translate the physical origin to the seed and divide positions by \(R_i\). Right translate all labels by \(g_0^{-1}\) and apply \(\delta_{1/R_i}\) to their projections. The clocks are translated by a common additive constant and will still be measured in **unscaled** units. Left increments are unchanged. Pass to a convergent subsequence of the unit forms \(\ell_i\). On any fixed bounded scaled region, the \(K\) covering balls now have radii at most \(\zeta_i\to0\), and the clock bound holds there.

We describe the limiting sets carefully because a graph ball need not contain all points in any given physical ball. Use pairs of a physical location and an occupied projected position, with the maximum metric in \(\mathbb R^n\times G_1\). For each fixed integer \(s\ge1\), take the pairs on \(B_{\lfloor sR_i\rfloor}(o)\). Extract simultaneous local limits of these closed sets, for example by convergence of distance functions on compact balls. They are nested. Let \(S\) be the closure of their union. There exist integers \(s_i\to\infty\) growing so slowly that the pairs on \(B_{\lfloor(s_i+j)R_i\rfloor}(o)\) converge locally to the **same** \(S\) for every fixed nonnegative integer \(j\), while \(s_iR_i=o(L_i)\). Indeed the distance functions of the nested limiting sets converge uniformly on compact sets to the distance function of \(S\), by monotonicity and equicontinuity. Choose successive long tails on which all the finite approximations up to \(2s_i\) are accurate on the ball of radius \(s_i\), keeping \(s_iR_i/L_i\to0\).

More generally allow a sequence of initial vertex sets \(B_i\) in place of these last balls, such that the pairs over \(B_i\) and over every fixed positive multiple of \(R_i\) graph enlargement converge locally to the same \(S\). Require (NP2) on all those enlargements and the stated covering conditions on every bounded scaled product region there. The preceding construction supplies such a sequence. This class of pointed limits is closed under recentering at any limiting pair, fixed changes of scale, blow-ups, and further pointed local limits. For fixed changes of origin and scale use approximating occupied pairs in \(B_i\), translate the physical entries and right translate the projected entries. Every new fixed enlargement is contained in an old fixed enlargement, and the initial and larger sets have the same limit. For sequences of such changes take diagonal approximations on successively larger product balls and graph enlargements, with the new scale denominators tending to infinity and the scaled covering radii tending to zero. The translations of the formal labels, when needed, can be made using the original integer labels of the approximating pairs. The clock slopes may vary across these choices. This device avoids using an unproved lower density at the graph boundary.

## 3. Independent packets with controlled overlap

Choose \(\gamma_i\downarrow0\) slowly enough that \(\sqrt{\zeta_i}=o(\gamma_i)\). Partition the scaled projected group into nearest-center cells of a maximal \(\gamma_i\)-separated net, with arbitrary consistent tie breaking. Their diameters are at most \(2\gamma_i\) and each \(\gamma_i\)-ball meets a uniformly bounded number of cells by the doubling property of \(G_1\). Subdivide these cells further on the **full label set** by the unit bins of the unscaled clock. Call the resulting pieces \(D\). Use \(\mathbf1_D u_y\) for the full coefficient vector restricted to the piece, with no summation over coincident projections.

We also allow the entire partition to be translated by a single common left label \(h\) with bounded scaled projection, translating the clock bins by \(\theta(h)\). Such a partition will be used at an intermediate step of horizontal transport. The following properties hold on bounded regions.

1. The projected diameters of the translated cells are \(O(\sqrt{\gamma_i})=o(1)\). Indeed left translation by a bounded group element, or its inverse, changes a right-invariant distance \(t\) to at most \(C(t+\sqrt t)\), by conjugation in the group law.
2. The number of cells met by the support of a given row is bounded by a constant depending only on the fixed data and the bound for the translating element. Pull back the \(K\) covering balls by the common inverse, using the same modulus of continuity, and count the shifted unit clock bins met by the \(K_0\) intervals.
3. Both assertions persist under an additional common left translation of bounded scaled projection. In particular an arbitrary common clock shift does not affect the counts.

Select an arbitrary independent list of nonzero vectors \(\mathbf1_D u_y\) for one such partition, with sites and projected cells in a bounded scaled region, using vertices of some fixed enlargement of \(B_i\). Independence means linear independence over the scalar field on the **full** label space. We prove the following escape property for these lists.

For any fixed \(r>0\), all but \(o(R^m)\) entries can be routed on physical paths of at least \(\lfloor rR\rfloor\) steps, with the number of visits to any one site, summed over paths and steps, bounded by a constant. Every visit has some occupied position at scaled distance \(o(1)\) from the initial projected cell. The paths can be kept inside a graph enlargement by \(O(rR+1)\) of the initial sites by retaining just the first \(\lfloor rR\rfloor\) steps. Constants in the visit bound are uniform for bounded translating elements. When the initial partition is unshifted they do not depend on the distance of the tested positions from the label origin.

### 3.1. Matrix cuts

Take a word \(\nu_1,\ldots,\nu_N\), set \(\nu_0=\nu_N=0\), and put
\[
 C_0^+=C_0^-=I,\qquad C_{j+1}^+=C_j^+L_{\nu_{j+1}}^{-1},\qquad
                     C_{j+1}^-=C_j^-L_{-\nu_j}.
\]
For a fixed piece \(D\) set \(V_j(y)=\mathbf1_D C_j^+u_y\), \(W_j(y)=\mathbf1_D C_j^-u_y\), written as rows. By (NP2),
\[
    P D_{\nu_{j+1}} V_{j+1}=V_j,\qquad
    P D_{-\nu_j} W_j=W_{j+1}.
\]
Use the matrix current of [VC §2](focus_torus_currents.md) with edge matrices
\[
  I_j(y,z)=\pi_y P(y,z)
         \big(D_{-\nu_j}(y) W_j(y)\big)^*
                      D_{\nu_{j+1}}(z)V_{j+1}(z).
\]
Each has rank at most one. The outgoing sum equals \(\pi_y(D_{-\nu_j}(y)W_j(y))^*V_j(y)\), and the incoming sum at the next vertex equals the corresponding next charge by Hermitian balance. At layer zero the charges are positive Gram matrices. Only finitely many coefficients enter these finite cuts.

Use the graph neighborhood of radius \(\lceil rR\rceil\) of the starting sites and its first exterior layer. In the undirected graph of nonzero matrix edges, treat exterior vertices and terminal vertices of nonzero charge as sinks. For any set not meeting the sinks, the rank of its total divergence equals the rank of the sum of its initial Gram matrices, at least the number of chosen independent starts it contains. Every separating cut therefore has enough unit edge capacity for those starts. Connecting a source by a unit edge to each chosen start and using integral maximum flow gives edge-disjoint paths for this \(D\) to the sinks. Stop at first contact with a sink. Perform this separately for each \(D\) with the same word. Interactions of different pieces will be controlled by counting the possible layer and piece at a physical edge.

### 3.2. The layer is determined to bounded ambiguity

Let \(A_j\) be the product of the first \(j\) forward labels, in the order of action, and \(B_j\) the product of the first \(j\) backward labels \(s_{-\nu_0}^{-1},\ldots,s_{-\nu_{j-1}}^{-1}\), also in order of action. A nonzero edge from \((j,y)\) to \((j+1,z)\) needs a mark of \(u_y\) in \(B_jD\) and one of \(u_z\) in \(A_{j+1}D\). In either traversal direction their clocks, in the chronological order, satisfy
\[
     \theta(\text{later})-\theta(\text{earlier})
        =2j+1+\alpha\cdot(\nu_j+\nu_{j+1})+e,\qquad |e|\le1 .
 \tag{NP3}
\]
The error comes from the width of one initial clock bin. Indeed the backward angular increment is \(\sum_{k=1}^{j-1}\nu_k\), and the forward one is \(\sum_{k=1}^{j+1}\nu_k\). For a given ordered physical edge there are at most \(K_0^2\) choices of clock intervals and at most \((2d+1)^2\) choices of the two displayed letters. For each choice, (NP3) confines the integer \(j\) to an interval of bounded length, independently of \(\alpha\). For a fixed \(j\), property 3 of the packet partition bounds the possible \(D\)'s, since the word will have length \(o(R)\). Thus a physical edge, including both chronological orders, is traversed only a bounded number of times altogether. The degree bound and the bounded number of starting cells at a site give the same assertion for visits.

### 3.3. The random terminal displacement

Write \(\delta_i=\sqrt{\gamma_i}+\zeta_i+R^{-2}\), and take \(t=\lfloor R\delta_i^{1/4}\rfloor\). Then \(t\to\infty\) and \(t=o(R)\). Choose a signed axis \(e_j\) with \(|\ell_i e_j|\ge1/\sqrt d\). For \(b\) in an interval of \(t\) consecutive integers at a sufficiently large fixed multiple of \(t\), and every integer \(|a|\le t^2\), choose a word of length \(b\) for \((b,0,a e_j)\) by [CE5](compact_equality.md). Append the idle, so \(N=b+1\). There are \(\gtrsim t^3\) choices. The final forward and backward displacements are
\[
                       A_N=(N,0,a e_j),\qquad B_N=A_N^{-1}.
\]
Indeed the angular sum is zero, the terminal forward central sum is \(\sum k\nu_k\), and the inverse of the backward displacement has central sum \(-\sum_{k=0}^{N-1}(N-k)\nu_k\), the same value.

At a terminal sink of nonzero charge two positions of that site come from \(A_ND,B_ND\). Their clocks differ by \(2N\) up to one, so the \(K_0\) covering intervals permit only boundedly many \(N\). For each such \(N\), two of the \(K\) projected covering balls determine the difference of the two scaled central coordinates to within \(O(\zeta_i)\) on the bounded region. This uses the group law and the bounded scaled coordinates of the region. The two underlying projected points in \(D\) have central entries differing by \(O(\sqrt{\gamma_i})\) there. Since \(A_N,B_N\) have zero angular increment, the remaining difference is exactly \(2a\ell_i(e_j)/R^2\). Thus at most \(C(1+R^2\delta_i)\) possible integers \(a\) remain. For each word only boundedly many \(D\)'s at that site are possible by the packet overlap bound. The number of paths arriving at a particular terminal vertex for a fixed \(D\) is bounded by degree.

The graph neighborhood used for the cuts has \(O(R^{m+1})\) physical vertices by packing. Summing terminal endings over the words and averaging gives one common word with at most
\[
             C R^{m+1}(1+R^2\delta_i)/t^3
                            =O(R^m\delta_i^{1/4})=o(R^m)
 \tag{NP4}
\]
such endings. The remaining paths have to reach the exterior of the graph neighborhood. Their first \(\lfloor rR\rfloor\) steps have the asserted multiplicity and stay within \(o(1)\) scaled projected distance of their initial cell, since all prefix displacements have norm \(O(t)\) before scaling. This proves the escape property.

## 4. A common partition for the rank estimate

The geometry of the limit \(S\) has the following uniform estimates. A physical ball of radius \(r>0\) meets at most \(M\) projected balls of radius \(Cr\) in the sense that these cover all positions paired with the physical ball. For \(\sigma=\mathcal H^n|_S\) in the maximum metric,
\[
                c r^n\le \sigma(B(z,r))\le C r^n
                                 \quad(z\in S,\ r>0).
 \tag{NP5}
\]
Here \(r\) is fixed before taking \(i\to\infty\).

To prove the covering assertion choose any finite list of pairs above a physical ball of radius \(r\) with projected positions mutually more than \(40Br\) apart, where \(B\ge1\) bounds all projected letter lengths before scaling. Approximate them in the initial sets of §2. The approximants have projected separations greater than \(30Br\) for large \(i\). Declare a directed conflict from one pair to another if the first row has an occupied position within \(6Br\) of the second position. Every outgoing degree is at most \(K\) by the covering assumption. Greedy minimum-degree selection in each successive undirected induced graph retains at least a fraction \(1/(2K+1)\) without conflicts.

For each retained row take a cut radius \(r'\in[Br,2Br]\) about its selected projected position such that the annulus of width \(4B\theta_*r\) on either side is vacant in that row, with \(\theta_*=1/(100(K+1))\). Indeed the radial intervals forbidden by the \(K\) small balls occupy length strictly below \(Br\) for large \(i\). Use **all cells of the same unshifted partition** meeting the cut ball, including every clock subdivision, as its test domain. More precisely include all clock bins over each projected net cell meeting the ball. The excess thickness is \(o(1)\). Each product of at most \(s=\lfloor\theta_*rR\rfloor\) letters shifts every projected position by at most \(B\theta_*r\). Therefore restriction of this product acting on the retained row to its test domain gives precisely the product acting on its original nonzero cut portion. Rows from other retained pairs give zero there after the same range of shifts.

Taking one word for each distinct group product, the translated cut portions are independent. Indeed the largest label of a translated finite nonzero vector in the two-sided lexicographic order is the translated largest label and has a nonzero coefficient. This holds even with arbitrary nonzero weights in the operators. There are at least \(c_d s^m\) distinct products by CE5. Their joint rank, over all retained rows and restricted to the union of the test domains, is at least \(c_d s^m\) times the number retained. By (NP2) each of these restricted products belongs to the span of the **unshifted packet vectors** on nearby vertices over that union, within physical radius \((2+J)rR\) before scaling. The vacant annulus is important here. Projecting one small moving cell separately for each word would not produce this common partition.

Take an independent list of spanning packet vectors of at least the indicated rank. The escape property of §3, with paths of length \(\lfloor rR\rfloor\), bounds the size of any such list by
\[
            C(rR)^{m+1}/\lfloor rR\rfloor +o(R^m)
\]
by packing and the bounded visit count. The coefficient of the leading term is independent of the number of selected pairs, the bounded region containing them, and \(r\). The negligible term may depend on the fixed choices. Comparing ranks and passing to the limit proves the asserted finite covering number by maximal separation.

The covering assertion gives the upper bound in (NP5) by covering the physical projection of a ball with smaller balls and applying this assertion on each. For the lower bound use one approximating pair and the same cut argument at a scale \(r'=c_0r\) with small fixed \(c_0\). It gives an independent list of size at least \(c(r'R)^m\) within distance \(O(r')\) of the pair after scaling. The escape paths of length \(\lfloor r'R\rfloor\) give at least \(c(r'R)^n\) visits, each with an occupied position at distance \(o(1)\) from the initial projected cell. All lie within radius \(r/2\) of the pair for small enough \(c_0\) and large \(i\). Assign each visit mass \(R^{-n}\). A weak limit is supported on \(S\) by the common enlargement limits of §2, has mass \(\gtrsim r^n\), and has physical projection bounded by a constant times Lebesgue measure by the visit bound. Its mass on any product ball is bounded by a constant times the radius to power \(n\). Covering its support proves the lower Hausdorff bound in (NP5).

## 5. Two families of paths in the same limit

We give the remaining argument in detail to check that packet widths have disappeared at the points where exact positions were used in [VC §§3–5](focus_torus_currents.md).

Take any bounded-region independent packet lists as in §3, including uniformly bounded common translates of the partition. Record one occupied projected position of each entry and give each mass \(R^{-m}\). Their total masses are uniformly bounded by the escape estimate. Each weak limit \(\mu\) of these lists has a finite measure on Lipschitz paths of the form
\[
                [0,1]\ni t\longmapsto (x(t),g)\in S
 \tag{NP6}
\]
with initial distribution \(\mu\), physical speed at most \(J\), and time-integrated occupation measure bounded by \(C\sigma\). Indeed apply §3 with \(r=1\), discard the negligible exceptional mass, retain \(R\) steps (using integer \(R\)), linearly interpolate the physical locations and keep the initial projected coordinate constant. Each approximating path stays within \(o(1)\) of the occupied pairs, and uses only a fixed graph enlargement. Weak subsequential limits exist on the compact family of bounded Lipschitz paths. The occupation measure projected to physical space has bounded density by the bounded number of visits and the normalization \(R^{-m}/R=R^{-n}\). The 1-Lipschitz physical projection then gives the asserted bound on \(S\), first on compact subsets and then by regularity.

Among the pointed limits of §2 choose one with maximal dimension \(p_*\) of a Euclidean translation subspace \(W\) acting in the physical coordinate and preserving the set. Such a maximum is attained since zero is allowed and the dimensions are integers. Put
\[
 S=W\times S',\quad S'\subset W^\perp\times G_1,\qquad
 k=n-p_*,\quad \mathfrak p(x,g)=(\operatorname{pr}_{W^\perp}x,g).
\]
The same finite covering assertion holds for \(S'\) by taking zero \(W\) coordinates. If \(k=0\), it would bound the number of projected positions by \(M\) as \(r\downarrow0\), whereas iterating the idle letter from an occupied position gives arbitrarily many distinct scaled times by (NP2) and the graph margins. Thus \(k>0\). The measure \(\sigma'=\mathcal H^k|_{S'}\) satisfies the two-sided bounds of (NP5) with \(k\) in place of \(n\). The upper estimate follows from the covering assertion. For the lower one, a cover of a radius-\(r\) ball in \(S'\) by balls of radii \(r_j\le r\) gives a cover of its product with a radius-\(r\) ball of \(W\) by \(O((r/r_j)^{p_*})\) balls of radius \(O(r_j)\) per base ball. Use the lower bound in (NP5) and take the mesh to zero. The same product covering yields
\[
      \sigma(B_W(0,A_*)\times D)
                   \le C A_*^{p_*}\sigma'(D)\qquad (A_*\ge1)
 \tag{NP7}
\]
for Borel subsets \(D\) of \(S'\).

Almost every path of (NP6) has constant \(\mathfrak p\)-projection. Otherwise there is positive path-time mass at differentiability points where the physical velocity has distance at least \(2\beta>0\) from \(W\). For any \(0<\epsilon'<\beta\), a finite velocity net and countably many time thresholds give a vector \(V\) of distance at least \(\beta\) from \(W\) and an integer \(b_*>0\) such that
\[
     \operatorname{dist}((x+t V,g),S)\le\epsilon'|t|
                       \quad(|t|\le1/b_*)
 \tag{NP8}
\]
at a set of positive \(\sigma\)-measure. Here we used domination of the occupation measure. The condition is closed for fixed parameters, so take a compact positive-measure subset and a density point. By (NP5), every point of \(S\) at distance \(O(r)\) from this density point is within \(o(r)\) of the compact subset. Otherwise a ball of radius comparable to \(r\) with its required lower mass would contradict density. Blow up there. By §2 the result is a member of the same class. It retains invariance under \(W\), and approximation by these compact-subset points gives (NP8) at every point for every real \(t\). Taking \(\epsilon'\downarrow0\) and passing to local limits with converging velocities gives invariance also along an entire line outside \(W\), contrary to maximality. The asserted constancy follows by absolute continuity of Lipschitz paths.

Consequently for **every** list limit \(\mu\) as above on the chosen \(S\),
\[
                           \mathfrak p_\#\mu\le C'\sigma'
 \tag{NP9}
\]
on a fixed bounded region, with constants uniform for bounded translating elements. Indeed its projected occupation equals its projected initial distribution, and (NP7) bounds the projection of occupation in a bounded cylinder.

Now use §4 to obtain a common initial list of at least \(cR^m\) independent packets from a fixed bounded region. For each letter \(\nu\) move the list for \(R\) steps using the corresponding left translates of its original partition. The pointwise identities
\[
      L_\nu \mathbf1_D u_y
             =\mathbf1_{s_\nu D}L_\nu u_y
             =\sum_z P(y,z)D_\nu(z)\mathbf1_{s_\nu D}u_z
\]
hold on full labels. Since \(L_\nu\) is invertible, expanding the exterior product of the current independent list gives one choice of a neighbor per entry preserving independence at the next step. Iterate. These translated partitions obey all assumptions of §3 since the common projected translations stay bounded in scaled coordinates. In particular (NP9) applies separately at every fixed time in a weak path limit. There is no need to choose escaping paths measurably across those times.

As in (NP6), use physical interpolation at mesh \(1/R\), now tracking the limiting motion of the projected packet. Its diameter tends uniformly to zero. Since \(s_\nu^j=(j,j\nu,j(j+1)\nu/2)\), the limiting motion is left multiplication by \(\exp(tX_\nu)\) with \(X_\nu=(1,\ell_\infty\nu,0)\) in logarithmic coordinates and \(\ell_\infty=\lim\ell_i\). After projecting to \(S'\) the finitely many path families have a common positive initial measure \(\mu'\), and **all** fixed-time marginals, including the initial one, are bounded by \(C'\sigma'\) on one compact region by (NP9). The physical speeds are at most \(J\).

## 6. The commutator

Fix \(\tau_*>0\). At \(\mu'\)-almost every point \(z=(x,g)\) and for each letter, a velocity \(V_\nu\) from a finite \(\tau_*/2\)-net and an integer \(b_\nu\ge1\) give, for every \(0\le t\le1/b_\nu\), a point
\[
          (x',\exp(tX_\nu)g)\in S',\qquad
                      |x'-x-tV_\nu|\le \tau_*t .
 \tag{NP10}
\]
For fixed choices this is a closed condition by compactness on bounded sets. Its union over the choices holds almost everywhere under the time-integrated measure, by differentiability of the physical paths at almost every interior time. The fixed-time measures converge weakly to \(\mu'\) as time tends to zero. Their uniform domination by the finite restriction of \(C'\sigma'\) permits approximation of indicators by continuous functions in \(L^1(\sigma')\), hence convergence on each Borel set. This proves (NP10) at the common initial measure.

Choose the idle and a letter \(\nu=e_j\) with \(|\ell_\infty\nu|\ge1/\sqrt d\). On a compact set of positive \(\mu'\)-measure fix both choices in (NP10). This set also has positive \(\sigma'\)-measure. At its density point \(z\), every point of \(S'\) within \(O(r)\) is within \(o(r)\) of the compact set by its two ball estimates. Use (NP10) from right to left for the three motions
\[
       k_\lambda=\exp(\lambda rX_0)\exp(rX_\nu)
                     \exp((1-\lambda)rX_0),\qquad
                      \lambda=0,1/M,\ldots,1 ,
\]
taking the covering number \(M\) integral. Between motions return to the compact set at cost \(o(r)\). The physical endpoints are within \(2\tau_*r+o(r)\) of \(x+r(V_0+V_\nu)\). The projected endpoints differ by \(o(r)\) from \(k_\lambda g\), since left multiplication by a group element of norm \(O(r)\) takes an error \(t=o(r)\) to at most \(C(t+\sqrt{rt})=o(r)\). The ideal endpoints have identical horizontal coordinates and central differences of magnitude \(|\lambda-\lambda'|r^2|\ell_\infty\nu|\). They are separated by at least \(c_M r\). Choose \(\tau_*\) initially with \(6C\tau_*<c_M/2\), where \(C\) is the covering constant of §4. For all small \(r\) the \(M+1\) resulting positions above a physical ball of radius \(3\tau_*r\) violate the covering assertion for \(S'\). This proves NP. \(\square\)

## 7. Application to finite-depth corrections and moving centers

In the raw convention of [EV](end_volume.md), the forward step on a state \(g=(b,v,T)\) sends it to \(g(1,\nu,0)\). Apply the anti-isomorphism
\[
                     (b,v,T)\longmapsto (b,v,bv-T)
\]
to obtain the left convention in NP. For each channel, retain the coefficients of one fixed raw Fourier slot on **all** states of its formal expression. Combine repeated identical states for that slot. If the direct and reverse equations are identities of these coefficients, the signed phase and unit equations have exactly the form (NP2). The factor in (EV4) is nonzero and may vary by state. The Hermitian matrix of internal couplings can serve as \(P\) with unit masses. On separate signed copies the measured phases satisfy the required conjugation identity. More generally this applies to any local Hermitian solver with scalar multiplier channels satisfying these formal identities. Neither positivity of this internal matrix nor a distinguished depth coordinate in its spatial placement is needed.

Suppose for arbitrarily large \(L\) a nonzero coefficient has a graph ball of radius \(L\) in this formal part of the circuit, with just the interior equations required. At any vertex allow at most \(C_0\) choices of \((b,v)\) for the selected slot. For each such choice allow **any** \(K\) intervals for \(\ell T\) of width \(o(L^2)\), uniformly over the ball. Their centers can depend on every available parameter, including the entire branch history. Every other central coordinate is completely free. NP with \(\alpha=0\) and the one-class consequence of §1 exclude a placement in \(n\le3d+2\). Indeed within the class the projected central differences are just \(-\ell(T-T')\). The same conclusion holds for clusters of diameter \(o(L)\) in the projected Carnot metric and boundedly many clock intervals, by the full statement of NP. These are necessary conditions on the actual support after collecting coefficients, not bounds on how many auxiliary rows were originally introduced.

In EV itself one can choose any nonzero raw slot at a principal row and follow the internal graph only, before attaching the terminal corrections. Edges change tree depth by one, so a ball of radius \(L\) has the required interior equations. At each channel there is only one state. NP therefore still rules out 14 Euclidean coordinates on the four-torus if the unused parts of the Cartesian location graph are discarded altogether, even with arbitrary separate re-placements of the finite internal trees. A spatial realization that replaces each selected channel by a bounded-diameter support of bounded total overlap retains this obstruction whenever every nonzero coupling entails a bounded-distance pair of its supports. Selecting one representative per channel then gives the hypotheses of NP.

For a proposed saving of one coordinate, moving a bounded number of subquadratic central windows separately in every finite-depth subsystem is therefore insufficient. A bounded-horizontal-class design must mix genuinely macroscopic central ranges in each projection, with unbounded covering numbers as the relative width decreases. NP gives no conclusion for a solver with these broad superpositions, with unbounded clock complexity, or with only evaluated equations that do not lift to the formal labels. It does not raise the unrestricted Euclidean lower bound.
