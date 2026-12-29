# Independent review of the critical support-growth construction

**Verdict.** I find no blocking error in [EV](end_volume.md). The proof yields one fixed comparison with two-sided uniform support-ball growth \(r^{3d+2}\), including \(r^{14}\) in dimension four. Its last paragraph correctly excludes a separated bounded-jump placement of this particular support in the equal Euclidean dimension. The separate minimum over all possible placements remains open.

I checked the new circuit, graph, routing and completed operator against [KT](../dimensions_20261227/kernel_anytime.md), [CT](compact_tracks.md), [CR](compact_reservoirs.md) and the unsplit center map of [D1](../dimensions_20261227/duality_max.md). Below are the main checks and the choices needed in the routing. This is a proof audit. No numerical experiment is used as evidence for the infinite construction.

## 1. Window estimates and the packet equations

The floors in (EV2) give \(u=d(s+2)\le h/4+2d\). Hence \(64^u=o(L)\) and \(M^4\le 2^{h+8d}=O_d(L^{1/6})\). Also \(m\asymp R^\sigma\) with \(\sigma=\alpha/(24d)>0\). The inequalities needed at the last subdivision hold uniformly once the smallest active scale is large. The estimates for the profile vector use only comparability of the mesh with \(R^\sigma\) and bounded overlap, so the new rounding does not affect (CT2). The derivative of \(\xi(r)r^\sigma/R_0^2\) is \(O(R_0^{\sigma-3})\) on the ramp. Above the ramp its derivative divided by \(\sqrt{1+(\xi(r)r^\sigma/R_0^2)^2}\) is at most \(\sigma/r\). These give the stated angle and logarithmic slope bounds. Together with the profile variation times \(\tan t\) this supplies (KT3), including the two endpoints of the ramp by continuity. The head and residual amplitudes and the fixed-width correction budget in KT are consequently available.

The raw identity (EV4) follows from
\[
 \begin{split}
 b(a_0(k)-c_*R^2)+2a_0(k,T)+a_0(k+v)
   ={}&(b+1)(a_0(k)-c_*R^2)\\
      &+2a_0(k,T+v)+c_*R^2+a_0(v).
 \end{split}
\]
The angular column changes to \(k+v+s'\). Every state at a depth is a forward word of length \(b\) at most the depth, since a reversal reuses an earlier state. Thus \(v=O(b)\), \(T=O(b^2)\), and \(b=0\) forces \(v=T=0\). With \(c_*\) in this formula chosen strictly smaller than \(\inf_{|k|\ge R/3}a_0(k)/R^2\), the positive quadratic term dominates the possible \(O(b R L)\) signed error in (EV3). This small constant need not be the similarly named lower bound on the heat density in KT. All incident columns stay in the far sector.

At a subdivision the incoming adjoint term at the intermediate node may involve the entire old packet. The two children retained at this node sum to it. A requested child packet \(C\) from a row indexed by \(D\) goes to the first packet of the ordered pair \((C,D)\), so every incoming adjoint to that destination uses only \(D\). The next unchanged level can reproduce \(D\) even when the two packets are far apart. Repetitions are harmless with indexed copies. State reversals need only the preceding state, and every adjacent state displacement is a letter or inverse. Hence the incidence degree is bounded on both sides. The equal and opposite signed coefficients solve respectively the unit and individual multiplier blocks, giving the recurrence in EV because
\[
            a_\ell/a_{\ell+1}=R^{B_0},\qquad
            a_{\ell-1}/a_{\ell+1}=R^{2B_0}.
\]
Consequently the internal operator has Gaussian smallness after absorption of \(O(L\log R)\).

The Gram check does require the full common index sets over all Fourier rows \(i\). With those sets, Fourier unitarity gives \(\sum_i q_i^*q_i=H_g^*\mathbf1_D H_g\), diagonal since the row index \(k\) has a single distinct target \(k+v\). All nonprincipal signed multiplier contributions cancel in pairs. The unscaled row norms are at most one. The total number of rows on a dyadic shell is bounded by a fixed power of \(R\), and a frequency is incident to a bounded number of comparable scales. Increasing \(B_0\), then \(H\), makes the diagonal expenditure at most \(\nu b_p^2/8\) using the polynomial bound on \(b_p^{-1}\). The unaltered principal rows preserve their ordinary and shifted Gram calculations, including the cyclic guards.

## 2. Diamond growth and congestion

The reflected construction really gives a recursion with at most 16 parallel subdiamonds, since only the two branching endpoints are shared and the corresponding leaves are separately identified. The total edge count on a diamond of half-length \(t\) is at most \(2t/(1-16/64)\). For a height strip of length \(2r\), a component inside a larger diamond either descends into one subdiamond or meets an inner endpoint. In the latter case the subdiamonds of half-length exceeding \(4r\) expose only unbranched stems in that strip. Smaller subdiamonds have total size \(O(r)\) there because their number is bounded. This proves the component estimate uniformly in recursive depth, even at a high-multiplicity leaf height. Entire diamonds in a strip have additive height lengths. At the ends of the strip at most two partial diamonds occur, and a ball lies in one connected component of the strip. A monotone path through each vertex gives the lower bound. Thus \(Y\) has linear growth. Product balls are squeezed between products of half-radius and full-radius balls, giving dimension \(3d+2\) for \(X\).

For the height and tile assignment, \(P^{d+1}=O(R^{1/2})\), \(2ML=o(P)\), and \(M^4=o(P)\). These are independent requirements, and all three hold. They respectively give room for every residue, every orientation and every template number. The disjoint expanded height ranges determine the scale of a terminal leaf. Its residue and the nearest multiple of \(P\) in each central coordinate determine the window. Displacement by a central tile translation is an isometry. At a circuit address the remaining packet and sign choices are bounded.

## 3. The two-frequency routes

The fixed interpolation schedules of EV §5.2 can be chosen coordinatewise as
\[
                  v(j)=v(0)+\lfloor j\,\Delta v/T\rfloor,
                              \qquad 0\le j\le T ,
\]
where \(T\) is the number of steps. The first ascent interpolation must be independent of residue and orientation once \(R,c^\circ\) are fixed. The second must be independent of orientation once the template is fixed. The formula has these properties and also gives exact translation covariance in the starting frequency. 

At a given location the following decoding bounds apply even in the union of all untruncated paths.

* At negative horizontal moves, height determines \(\delta\). The initial return progress is encoded by the first central coordinate. The longer central route carries only \(v,v+\delta\). Vertical starting portions carry \(v\).
* Before the first interpolation, a vertical ascent has central address \(t_{\rm fin}\) of magnitude comparable to \(R\). This leaves only boundedly many dyadic scales, including when the path passes through a different scale's diamond. At a fixed scale the code gives \(\delta,c^\circ\). The first interpolation then also recovers \(p\) from height and \(v\).
* At the private horizontal move, the height gives the residue and template number, while the central address stays near its tile. The later vertical and interpolation portions have the temporary code and the reserved interval to recover these data. At the final leaf the central motion remains within \(P/4\) of its tile, and only the bounded slot and shift choices for that leaf remain.

Thus possible **labels** have bounded multiplicity, although there can be many routes for the same label at a common site. Only one copy of each frequency group at a given location is needed. Truncation from each label's own anchor has the required Hausdorff property because the path parameters range over every integral frequency. The two corresponding prefixes differ by boundedly many indices and by a bounded displacement of \(v\) at \(b=0\).

At a genuine terminal incidence \(h(v)=L\) by (EV5), the central bound in (EV10) contains the incidence, and both frequencies are comparable to \(R\). Decreasing \(b\) once subtracts \(v\) from \(t_*\), whose permitted bound expands by \((A+1)L\). Thus the path remains in both sets down to zero. The final level-zero central point is allowed by (EV9). Taking \(C_2\) large includes the entire common route for both frequencies, including bounded changes of either. When comparing nearby labels, any excess \(b\)-levels are bounded by the difference of the labels. After lowering them, changes of \(v\) at fixed \(t_*\) cost bounded distance. This also works when the comparison terminates at \(b=0\). The common endpoint \(a_{p,q}\) is independent of the occurrence of the pair. These checks address the unbounded separation of the two terminal frequencies.

## 4. Reservoir geometry and the Hermitian identities

At fixed D1 type the cell coordinates are independent in the map, so its image is a Cartesian product. For a replacement component of \(W_p\), testing the value of \(b\) instead of the free horizontal entry still tests one full product. D1 therefore bounds the multiplicity with the polynomial cost of the clipped type fibers. In comparing nearby types one can change \(b\) by boundedly many steps with no need to hold the unrestricted central coordinate fixed. The free-height route in a diamond must return along the first lift, take the original edge if needed, then follow the second lift. This joins the actual branch vertices. The temporary \(b\)-changes can induce large absolute central shifts, but each costs \(O(1+|p|)\) in the group metric. After the horizontal coordinates agree, that metric bounds the residual central difference by \(O((1+|p|)^2)\). Adjusting central coordinates monotonically leaves every intermediate point at distance \(O(1+|p|)\) from the target. This proves the detour estimate (EV11), for which there is no requirement on total path length.

The lower bound for \(Z_p\) follows from \(a_p\). The inverse simplex estimate uses \(Z_p\le1\) and the positive-support bound on \(b_p^{-1}\). Its direct estimate uses the lower bound on \(Z_p\). The angular head block and all near contributors use the identical factor \(\sqrt\mu\), so after division by \(\mu(z)\) the near Gram calculation is the global one. For the outer calculation write \(D=[I,A_1,\ldots,A_m]\) with \(m\) here the number of real probes. Then \(F^*G_{\rm out}=D^*\Lambda_{\rm out}D\) follows from the Gram identities. Subtracting \(S^0 F\) and \(X F\) preserves Hermiticity of the product on the left by \(F^*\). The direct incidence correction \(H'_{a,p} R_{p,z'}^{-1}\) kills the specified row block and its adjoint affects only a simplex row. At terminal incidences the chosen simplex is at the identical location. All far residual pairs are thus covered by the common routes just checked.

For \(p\ne q\) the two totals \(T_{(p,z),q}\) and \(-T_{(q,z),p}^*\) sum to zero over the two lists by this Hermiticity. Sending them to one root gives the required row sums with adjoint reverse entries. At \(p=q\) the skew parts sum to zero and their negatives on edge reversal are the requisite adjoints. Loop erasure and (EV11) imply
\[
            \sum_{z:\, w\ {\rm visited\ from}\ z}\mu(z)
             \le e^{C(1+|p|)}\mu(w)\sum_z \rho^{d_X(w,z)}.
\]
The last sum is uniformly bounded by the polynomial volume estimate. The decay \(e^{-c|p|^\kappa}\), \(1<\kappa<2\), absorbs the first-power exponential. Terms at both ends of a far pair have comparable frequency magnitudes. Multiplication by \(R_\alpha^{-*}\) and \(R_\beta^{-1}\) cancels the weight factor up to the bounded ratio on nearby locations and polynomial frequency costs. Every group sees only polynomially many possible endpoints in \(1+H\), even across all pairs together. The resulting Hermitian operator is bounded by the row and column sums and smaller than every negative power of \(H\), since all outer incidences have frequency at least a fixed multiple of \(H\).

## 5. Positivity, products and the graph metric

For a shortest-path predecessor \(z^-\), the Metropolis conductance is \(\mu(z)/(4\Delta)\). Apply
\[
              |g(z)|^2\le 2|g(z)-g(z^-)|^2+2|g(z^-)|^2
\]
to \(g=f-f(o)\). The first sum contributes at most \(8\Delta\) times the Dirichlet form. The second costs at most \(2\Delta\rho\|g\|^2\). This proves the gap since \(\operatorname{Var}_\mu f\le\|g\|^2\), and holding at least \(3/4\) excludes a negative spectral obstruction. Every edge has probability at least \(\rho/(4\Delta)\). A fixed power large enough for both the gap and the largest displacement therefore dominates every required location pair uniformly. All parameters here are independent of the eventual \(H\).

The mean and low matrix entry, divided by destination probability within the cluster, equals this location power times the destination cluster proportion times the KT low bracket. Its positive lower margin on all high-block incidences dominates the total high correction. Indeed the counting-coordinate factor is the square root of the destination-to-source cluster mass ratio, bounded on those incidences. The label suprema and number of channels are polynomial in \(1+H\). One finite choice of \(H\) thus works everywhere. Realification of the ordinary complex rows preserves the real norm and compressed products, as the ordinary multiplier tuples are real. The low-to-high boundary has head coefficient \(1/\sqrt{p_0}\) and the reverse has coefficient \(1/p_0\) before cluster averaging, giving exactly one afterwards. The propagated identities follow on both low and high inputs. Squaring preserves every desired positive-gap identity and gives a positive semidefinite transition. The low global modes include the entire finite cutoff, the remaining global low modes have strictly smaller multipliers, and both the high operator and complementary location motion have norm below the half-time cutoff. Thus squaring introduces no extra retained mode.

On the tail, principal multiplication is pointwise on the chosen angular support, with error bounded in norm by the neighboring change of the profile vector. The other tail rows have squared operator norm bounded by \(\sup b_p^2\) there, including after replication. This gives \(O_H(N^{-\sigma})\) in norm on frequencies beyond \(N\) and the claimed \(j^{-\sigma/d}\) bound by finite Fourier truncation.

The number of atoms above each location is finite and uniformly bounded for the fixed \(H\), with at least one at every location. A location edge lifts between every pair of its atoms, also after squaring by holding. Conversely there is a fixed bound on the projected distance of a support edge. This proves both comparisons of ball growth at the same exponent. Choosing one atom per location over the monotone line in \(Y\) gives all the generator edges of \(G\times\mathbb Z\). I checked the external obstruction in [Cohen and Pengitore, Theorem 1.2](https://arxiv.org/pdf/1704.06999#page=3). Its hypotheses hold for this finitely generated torsion-free nilpotent group of growth degree \(3d+2\) and the equal-degree integer lattice. Flooring a separated placement and separating the bounded fibers would give a Lipschitz injection. The nonabelian and abelian Carnot completions cannot be isomorphic. This establishes the placement qualification for this support only.
