# RT. A reversible central recoding obstruction one dimension above critical

## 1. Why recoding the raw states matters

Keep the compact-error four-torus problem and its generalization to \(d\ge1\). Write \(m=3d+1\) and \(n=m+1\). The [available upper construction](../dcet2/circuits_upper.md) uses \(m+2\) Euclidean coordinates. Its formal propagation has states with horizontal coordinates \((b,v)\) and central coordinate \(w\). A physical site recording a single state is excluded in \(m+1\) coordinates by [DC2](../equivalence_20261227b/stencil_columns.md). [VC](../equivalence_20261227b/focus_torus_currents.md) even allows arbitrary mixing of all but one angular and one central coordinate. A remaining strategy is to keep a bounded number of time and angular positions but allow dense arbitrary polynomials in **every** central direction. We show that this requires unbounded jumps of the extremal central shifts, even if the polynomials are spread over arbitrarily large central regions and have arbitrarily many terms.

Use the left convention of [CF](critical_frames.md). The group law is
\[
 (b,v,w)(c,p,q)=(b+c,v+p,w+q+cv),\qquad s_\nu=(1,\nu,\nu).
\]
The positive letters \(L_\nu\) act by left shift \(s_\nu\) with nonzero scalar factors, using the usual associative twist. The indices are \(\nu=0,\pm e_i\). Suppose finite Laurent rows \(u_y\) on sites of bounded occupancy of physical unit balls in \(\mathbb R^n\) satisfy
\[
 L_\nu u_y=\sum_z P(y,z)D_\nu(z) u_z,\qquad D_0=1,                 \tag{RT1}
\]
where \(P\) has bounded jumps and is reversible with positive masses. A real or complex Hermitian version in counting coordinates also suffices. No estimates on nonzero amplitudes or signs of Laurent coefficients are needed. Interior equations of arbitrarily large balls centered at a nonzero row suffice. A presentation for a hypothetical compact-error comparison in this regime may be taken from [VC §6](../equivalence_20261227b/focus_torus_currents.md).

Fix a linear functional \(\ell\) with \(\max_i|\ell(e_i)|=1\). Split each site's row into the nonzero packets \(u_{y,h}\) of given horizontal pair \(h=(b,\ell v)\). Assume at most \(K\) such packets per site, and initially that the range of their \(b\)'s at a site has diameter at most \(K\). Neither the angular gaps at a site nor the central supports are restricted. Write \(v_h=\ell v\). Mark each packet by
\[
       g_{y,h}=(b,v_h,w_{y,h})\in G_1 ,
\]
where \(G_1\) is the corresponding real three-dimensional group. We shall use the projection of the largest monomial of \(u_{y,h}\) in any common bi-order, including orders with a different first central coordinate. The distance on \(G_1\) is right invariant, with norm at the identity comparable to \(|b|+|v_h|+\sqrt{|w|}\).

On each nonzero directed incidence
\[
       (y,h)\longrightarrow (z,h+(1,\ell\nu)), \qquad
                  P(y,z)D_\nu(z)\ne0
\]
of existing packets require a common bound on
\[
           |w_{z,h+(1,\ell\nu)}-w_{y,h}-b\ell\nu|.               \tag{RT2}
\]
For multiple times at one site, add the vertical hypothesis. Require bounded differences of \(w\) for packets at the same site or at adjacent sites with the **same** \(v_h\) and time difference at most \(2K+1\). For a single time per site no extra hypothesis is needed.

**Theorem RT.** Such systems do not exist on arbitrarily large balls with uniform constants. The result applies when the largest-monomial marks are replaced by any marks satisfying the following covering hypothesis. Above each physical ball of radius \(r\ge1\), away from the outer boundary by a fixed multiple of \(r\), all marks lie in at most \(M\) group balls of radius \(Cr\). The constants \(M,C\) are independent of the physical center and radius. For the stated largest-monomial marks this is automatic.

The result tests a recoding without giving a universal lower bound of \(m+2\). The new restriction concerns relative locations of the extreme terms, not how many central exponents a packet contains.

## 2. A one-letter vertical current

An independent list is a finite collection of packet rows linearly independent over the scalar field. Take any such list above a physical radius-\(R\) ball, with margin \(C_0R\) available. It has cardinality \(O(R^m)\) although the physical count is only \(O(R^n)\). More precisely each listed packet can be sent along an undirected physical path of \(R\) edges with uniformly bounded congestion across all paths. All group marks visited on its path, with appropriate packet choices, have the same \(v_h\) and a bounded change in \(b\) from the initial mark.

To prove this, use just the idle letter \(U=L_0\). Fix a starting pair \(h\) and extend the notation by zero for missing packets. Write \(h+j=(b+j,v_h)\), and
\[
       V_j(y)=U^{-j}u_{y,h+j},\qquad
       W_j(y)=U^{j}u_{y,h-j}.
\]
Then \(P V_{j+1}=V_j\) and \(P W_j=W_{j+1}\), by projecting (RT1). Take counting coordinates, absorbing square-root masses into the rows and conjugating \(P\) accordingly. The charges at layer \(j\) and across its edges are
\[
     W_j(y)^*V_j(y),\qquad P(y,z)W_j(y)^*V_{j+1}(z).
\]
Here packets are row vectors. The edge charge sums to the vertex charge over either outgoing or incoming edges by Hermitian symmetry. The initial charge is the positive Gram matrix of the packet. At layer \(N=K+1\) every vertex charge is zero because \(b+N,b-N\) cannot coexist.

Use the undirected graph of nonzero edge charges inside the physical ball enlarged by \(2(J+1)R\), together with its first exterior layer, where \(J\) bounds jumps. For each cut separating selected starts from the exterior, summing the conservation identities gives a matrix whose rank is at least the number of separated starts. Indeed all initial contributions on that side are positive semidefinite, and the selected vectors are independent. Every edge has rank at most one. Integral max flow therefore gives one edge-disjoint undirected path from every selected start to the exterior, stopping at first exit. Zero charges at layer \(N\) need no sink. This argument is the finite-layer case of VC §2 with no exceptional terminal set.

An ordered physical edge at layer \(j\) carries a mark with \(b-j\) at the earlier site and \(b+j+1\) at the later one, at the same \(v_h\). Those two horizontal marks determine \(j,h\). Thus each ordered physical edge is used at most \(K^2\) times across all lists and layers. Bounded degree gives bounded visit congestion. The paths have at least \(R\) edges. Truncate to \(R\). This proves the cardinality bound by counting visits. Each visited site has a mark over the indicated pair \(h\pm j\). Two choices at a shared vertex have the same scalar angular coordinate and bounded time separation. Moreover, on every used edge the two marked time values differ by at most \(2K+1\), and their central marks differ by a bounded amount. This uses the vertical hypothesis when there are several times per site. When every site has exactly one time value, take \(N=1\) throughout, and (RT2) alone suffices.

## 3. The mark cover and tangent sets

For largest terms, take a list of marks in a physical \(r\)-ball separated by more than \(C_1r\) in the group for a large fixed \(C_1\). Each packet has at least \(c r^m\) translates by distinct positive words of length at most \(r\), counted as group elements by [TC §1](../dcet2/torus.md). Within each list the resulting full leading exponents are distinct. Between lists even the **projected** leading exponents are disjoint since translation moves by \(O(r)\). All these translates are independent. By the projected (RT1) they lie in the span of packets in the enlarged physical ball of radius \((1+J)r\). The rank bound of Section 2 therefore bounds the number of initial marks independently of \(r\). Taking a maximal separated list gives the cover.

Suppose contrary systems exist. Pass to a subsequence with \(\ell\) convergent and one fixed signed index \(\nu_1\) satisfying \(\ell(\nu_1)=1\). Consider the class of closed local limits \(S\) of the marked sites in \(\mathbb R^n\times G_1\). Recenter by a physical translation and group right translation at an occupied packet, scale physical space by \(1/R\) and the group by \(\delta_{1/R}\) (central scaling \(1/R^2\)), with \(R\to\infty\) and available margins divided by \(R\) tending to infinity. The class is nonempty by properness and closed under recentering at limit points, dilations and successive pointed limits by diagonal approximation, as in [VC §3](../equivalence_20261227b/focus_torus_currents.md). Each \(S\) inherits a uniform mark cover over each physical ball. Indeed any larger separated finite list there could be approximated with the same strict inequalities in a slightly enlarged ball.

The measure \(\sigma=\mathcal H^n|_S\) in the maximum product metric obeys
\[
                       c r^n\le \sigma(B(z,r))\le C r^n
                         \quad(z\in S,\ r>0).                    \tag{RT3}
\]
For the upper estimate cover the physical ball by small cubes and use the mark cover over each one. For the lower estimate choose a packet approximating \(z\). Choose at least \(c(rR)^m\) independent packets in a small product ball about this packet, spanning the \(c_1rR\)-letter forward translates. To justify their location, follow all nonzero directed terms in the expansions of (RT1). Over one forward step \(b,v_h\) are exact and (RT2) bounds the central error relative to the letter by a constant. Along any \(l\)-step path these errors add to \(O(l)\), hence the group distance traveled is \(O(l+1)\). Now apply Section 2 to this independent list with path length a sufficiently small multiple of \(rR\), truncating to that length. Along a path the changes of \(b\) are bounded, \(v_h\) is constant, and the change of the central coordinate is \(O(rR)\) by the vertical hypothesis. The group distances from the starting marks are therefore \(O(1+\sqrt{rR})\). The visits are in the desired ball after scaling. Counting visits with mass \(R^{-n}\) gives total mass \(\gtrsim r^n\) and a weak limit dominated under physical projection by a constant times Lebesgue measure, by bounded congestion and packing. This implies the lower estimate in (RT3).

## 4. Vertical and horizontal motions

The two motions now have exactly the limiting properties needed in VC §§4–5, despite the extensive central mixing. For any independent list in bounded scaled product balls, suppose its counting measure normalized by \(R^{-m}\) tends to \(\mu\). Section 2 gives paths of length \(R\) with bounded congestion. Interpolate in physical coordinates, and keep the initial group mark fixed. The estimate \(O(1+\sqrt R)\) gives limit paths in \(S\) with physical speed bounded, constant group mark and initial measure \(\mu\). Their time-integrated physical distribution has bounded density by congestion. Consequently their time-integrated distribution in \(S\) is at most \(C\sigma\).

Choose a member \(S\) of the class having the largest dimension of a physical translation space \(W\), so \(S=W\times S'\), \(S'\subseteq W^\perp\times G_1\). The preceding vertical paths project almost surely to constant paths on \(S'\). We recall the precise argument from VC §4. The projection \(\sigma'=\mathcal H^{n-\dim W}|_{S'}\) has the analogous two ball estimates by products and the mark cover. If the physical path derivatives were nonzero transverse to \(W\) on a set of positive curve-time measure, a subset would have transverse norm at least some \(\epsilon_0>0\). For each small \(\epsilon>0\) there is a positive-\(\sigma\)-measure compact set of points \(z\) and a fixed physical vector \(V\) transverse by at least \(\epsilon_0/2\) such that
\[
          {\rm dist}(z+(tV,0),S)\le\epsilon |t|
                    \qquad (|t|\le 1/j)
\]
for one fixed \(j\). This follows by differentiability, a finite net and absolute continuity of the occupation measure. At a density point of the compact set every point of \(S\) in radius \(O(r)\) is \(o(r)\) from the set by (RT3). A blowup therefore has the displayed property everywhere for every \(t\), and is still invariant under \(W\). A further limit as \(\epsilon\downarrow0\) gains a translation direction, a contradiction. Absolute continuity of the physical paths gives the assertion. Integrating in bounded \(W\) cylinders gives, for the projection \(\mathfrak p:S\to S'\),
\[
                       \mathfrak p_\#\mu\le C'\sigma'.           \tag{RT4}
\]
The constant can be taken uniform on fixed bounded scaled product balls. Indeed covering a radius-\(A\) cylinder over a base ball of radius \(r\le1\) takes \(O_A(r^{-\dim W})\) balls of radius \(O(r)\), and its projected \(\sigma\)-mass is \(O_A(r^{n-\dim W})\).


Finally choose a common initial list of \(\gtrsim R^m\) independent packets by bounded-length-per-scale forward words at the approximating center. Follow the idle letter and, separately, the letter \(\nu_1\) for \(R\) steps. Independence of each translated list permits a simultaneous choice of independent successor packets from (RT1) by expanding its nonzero exterior product. The group marks have scaled distance \(o(1)\) from \(\exp(t X_\nu)g\) at every time by (RT2), where \(X_\nu=(1,\ell\nu,0)\) is in exponential coordinates. The paths have subsequential limits with common nonzero initial measure. Every fixed-time marginal comes from independent lists and hence projects to a measure bounded by \(C'\sigma'\) by (RT4).

For clarity, the final incompatibility is the short commutator argument. By differentiability of the projected physical paths and convergence on Borel sets of the dominated time marginals to the initial law, almost every start admits, for each of the two directions, a physical vector \(V_\nu\) from a fixed finite \(\eta\)-net with
\[
 \forall\,0\le t\le1/j\quad \exists\,(x',\exp(tX_\nu)g)\in S',
                 \qquad |x'-x-tV_\nu|\le\eta t .
\]
The sets with each fixed choice are closed, and their countable union has full occupation measure and therefore full initial measure. Fix both choices on a compact set of positive \(\sigma'\)-measure. At a density point, return to that set by \(o(r)\) between three short motions, for every \(\lambda=0,1/M,\ldots,1\), in the order right to left
\[
          \exp(\lambda r X_0)\exp(r X_{\nu_1})
                                      \exp((1-\lambda)r X_0).
\]
The group errors are \(o(r)\), since conjugating an error of size \(u=o(r)\) by an element of norm \(O(r)\) costs \(O(u+\sqrt{ru})\). The physical endpoints lie in one ball of radius \(3\eta r\) about \(x+r(V_0+V_{\nu_1})\), but the marked group endpoints have central separations at least \(r^2/M\) before errors. Their group distances are at least \(c_M r\). Choose \(\eta\) sufficiently small to contradict the mark cover. This proves RT. \(\square\)

## 5. Application to the proposed circuits

A system keeping one time and one angular position per site, with arbitrary polynomials of the remaining coordinates, must have unbounded jumps of its extremal central powers. The assertion concerns **all** choices of common bi-order. It also applies to a proposed local system in which the horizontal pair of each packet is fixed and each packet is a central or transverse rational multiple of a common amplitude, if after clearing common right denominators the relative leading labels of incident packets have uniformly bounded group distance. For example this last bound holds if one has local relations \(p u_{y,h}=q u_{z,h'}\) with nonzero \(p,q\) supported in a uniformly bounded group ball, by the leading-product rule. When only one time is present at a site, the vertical comparison of adjacent packets with the same scalar angular coordinate and time difference one is included among the idle incidences by symmetry of support. This is an obstruction in dimension \(3d+2\), hence in 14 for \(d=4\), even though the unrestricted operator arrays need not satisfy such relative leading-label bounds.
