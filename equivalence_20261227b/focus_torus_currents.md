# Vertical matrix currents and a one-coordinate obstruction in dimension fourteen

For the first square four-torus band, a realization at either 13 or 14 must mix arbitrarily many positions even after one forgets **three angular coordinates and three central coordinates simultaneously**. Arbitrary polynomial or rational coefficients in the forgotten variables are allowed. Below, *one position* means a triple consisting of heat time, angular displacement on one axis and central displacement on that same axis. An arbitrary linear projection along an axis works, including irrational projections. The result holds for any nonzero local polynomial system with the actual reversible letter equations. Application to an unrestricted comparison is by finite right denominators on the localized row module.

This extends the matrix cut method of [TG](focus_torus_geometry.md) to mixed words and an arbitrary independent list of packets. It also uses the independent horizontal motion and commutator idea of [FL](focus_torus_lower_flow.md). In dimension \(3d+2\), immediate counting of an independent horizontal list can lose an entire factor of the radius. To recover it, we route a separate family of short-label-displacement currents **from every such list**, then pass to a limit with maximal Euclidean translation invariance. On factoring out these translations the horizontal path measures have bounded density. This step avoids a rectifiability hypothesis on the higher-dimensional fibers.

## 1. Setting and assertion

Take \(d\ge1\), \(m=3d+1\), \(n=m+1\), adjoining zero spatial coordinates if necessary. Use the twisted group algebra in [CE](compact_equality.md), with basis \(A_g\), multiplication by nonzero cocycle factors, and
\[
 (b,v,w)(c,u,t)=(b+c,v+u,w+t+cv),\qquad
 s_\nu=(1,\nu,\nu),\quad \nu=0,\pm e_i .
\]
The scalar field is \(\mathbb C\) or a complex ultrapower with its usual conjugation and ordered real part. All finite rank and positive Gram matrix arguments hold over either field. Let \(L_\nu\) act by left multiplication by a nonzero scalar multiple of \(A_{s_\nu}\), with \(L_0=U=A_{s_0}\). For the heat operators these are \(T_\nu U\). Let \(a_y\) be a finite Laurent polynomial at each physical site. Assume
\[
       L_\nu a_y=\sum_z P(y,z)D_\nu(z)a_z,\qquad
       D_{-\nu}=\overline{D_\nu},\quad D_0=1 .                  \tag{VC1}
\]
Here \(P\) is real with symmetric support, finite jumps \(J\), positive reversing masses \(\pi\), and sites are \(a\)-separated in \(\mathbb R^n\). The equations will only be needed locally. Let \(\ell\) be any unit real linear form on \(\mathbb R^d\) and put
\[
     p(g)=(b,\ell v,\ell w)\in G_1 ,
\]
where \(G_1\) is the real three-coordinate group with the same law. Give it the right-invariant Carnot distance of CE, denoted by \(\rho\). Its norm at the identity is comparable to \(|b|+|v'|+\sqrt{|w'|}\). Its dilations are \(\delta_t(b,v',w')=(tb,tv',t^2w')\). The map \(p\) is a homomorphism. Denote the packet of \(a_y\) on \(p^{-1}(g)\) by \(F_g(y)\), retaining all the original coefficients there. An occupied position is a projected label \(g\) with \(F_g(y)\ne0\).

**Theorem VC.** Given \(K<\infty\), there is \(R_*<\infty\), depending only on \(K,d,a,J\) and the distance convention, with the following property. Start from any occupied position \(g_0\) at \(x\). On the physical radius-\(R_*\) ball around \(x\) suppose (VC1) holds, with the neighboring rows available. Then some site in that ball has more than \(K\) occupied positions in the \(\rho\)-ball of radius \(R_*\) about \(g_0\). The linear form, the system and its scalar coefficients need not be fixed in advance.

In particular even a uniformly bounded number of these triples is impossible in the two remaining dimensions. The theorem does not bound the number of triples of an arbitrary localized row from above.

## 2. A disjoint escape construction from an independent list

Use unscaled coordinates for now. A list of pairs \((y,g)\) is called independent if their nonzero vectors \(F_g(y)\) are independent over the scalar field. This is exactly independence separately at each \(g\), since different projected labels have disjoint supports. Projection of (VC1) gives
\[
                   P D_\nu F_{p(s_\nu)g} = L_\nu F_g.          \tag{VC2}
\]
In matrix notation the physical operators act on the site index, whereas the \(L_\nu\) act on the vector entries. The latter are invertible linear maps on the Laurent space.

Suppose the list is in a bounded region of physical and group radii \(O(R)\) with all the equations and the bound \(K\) on the number of positions per site available in a sufficiently large enlargement. Take \(R\to\infty\). A fixed enlargement is enough for each fixed size of the regions used below. We prove that the list, except for \(o(R^m)\) entries, can be moved along paths of at least \(cR\) edges each, subject to the following two conditions.

* The path from \((y,g)\) starts at \(y\) and stays at occupied positions of group distance \(o(R)\) from \(g\).
* Every physical site, with all visits counted across all the paths, is used at most a fixed number of times.

The constants are independent of the list. Take a prescribed word of \(N\) letters \(\nu_j\), with \(\nu_0=\nu_N=0\), where \(\nu_0\) is the initial convention and \(\nu_N\) is an appended idle letter. For each starting projected position \(g\), set
\[
 A_0'=B_0'=g,\quad
 A_{j+1}'=p(s_{\nu_{j+1}})A_j',\qquad
 B_{j+1}'=p(s_{-\nu_j})^{-1}B_j'.
\]
Bring packets at these positions back to the space of the initial packet. More precisely, start \(C_0^+=C_0^-=I\) and form
\[
 \begin{split}
 C_{j+1}^+ &= C_j^+ L_{\nu_{j+1}}^{-1},&
 C_{j+1}^- &= C_j^- L_{-\nu_j},\\
 V_j(y)&=C_j^+F_{A_j'}(y),&
 W_j(y)&=C_j^-F_{B_j'}(y).
 \end{split}
\]
Equation (VC2) implies
\[
          P D_{\nu_{j+1}}V_{j+1}=V_j,\qquad
          P D_{-\nu_j} W_j=W_{j+1}.
\]
Regard the vectors as rows in a fixed monomial basis of the initial packet space. Only finitely many coordinates enter a finite cut calculation. Give the vertex \((j,y)\) and the forward edge to \((j+1,z)\) the matrices
\[
 \begin{split}
 Q_j(y)&=\pi_y (D_{-\nu_j} W_j)(y)^* V_j(y),\\
 I_j(y,z)&=\pi_y P(y,z)
                (D_{-\nu_j}W_j)(y)^* (D_{\nu_{j+1}}V_{j+1})(z).
 \end{split}                                                   \tag{VC3}
\]
The row sum is \(Q_j(y)\). Detailed balance and the second recursion give column sum \(\pi_z W_{j+1}(z)^*D_{\nu_{j+1}}(z)V_{j+1}(z)=Q_{j+1}(z)\). Every edge matrix has rank at most one. At layer zero the charge is \(\pi_y F_g(y)^*F_g(y)\).

For each \(g\) use the undirected graph of nonzero edge matrices inside a large physical ball with its first exterior layer. Sinks are all exterior vertices and all vertices at layer \(N\) of nonzero charge. A terminal zero charge has zero divergence. For a set avoiding the sinks, the signed sum of the crossing matrices therefore has rank at least the number of its selected initial entries. Indeed the divergence sum is a positive Gram matrix of all initial rows there, including those independent entries. Thus every cut separating some prescribed entries from the sinks has at least that many edges. Attaching a common source by one unit edge per selected entry and a common terminal at the sinks, integral max flow gives edge-disjoint undirected paths, one from each selected entry to some sink. One may replace each undirected edge by two unit arcs and cancel any opposite flows. Paths are stopped at their first sink.

Use the same word for every \(g\). Each edge traversed in either sense marks \(B_j'\) at its earlier site and \(A_{j+1}'\) at the later site. The difference of time coordinates is \(2j+1\), so the two marks determine \(j\), then \(g\). Thus any ordered physical edge is used at most \(K^2\) times across all the lists and layers. Physical visits have a uniform bound by degree. At layer \(N\) at most the degree bound many paths for a given \(g\) can end at a single site.

It remains to ensure small group displacement and few terminal endings. Fix \(1/3<\alpha<1\) and \(t=\lfloor R^\alpha\rfloor\). Choose \(i\) with \(|\ell e_i|\ge 1/\sqrt d\). Use all projected products \(h=(b,0,j\ell e_i)\) with \(b\) in an integer interval of length \(t\) at a sufficiently large constant multiple of \(t\), and \(|j|\le t^2\). They have word representatives of length \(b\) by [CE §2](compact_equality.md). Append the idle. There are \(\gtrsim t^3\) choices. With \(u=p(s_0)h\) the terminal pair is
\[
                         (B_N',A_N')=(u^{-1}g,u g).
\]
Indeed the automorphism \((b,v',w')\mapsto(-b,v',v'-w')\) sends the forward letters to \(p(s_{-\nu})^{-1}\), and the first backward letter is idle. For these products \(h\) the automorphism is inversion. The terminal pair determines \(u^2\) by taking the second times the inverse of the first, hence \(h\) and \(g\). Every nonzero terminal charge requires both positions at one physical site. Across all word choices and starts, the total number of potential terminal sinks inside the chosen physical ball is at most \(C K^2 R^n\) by separation. One choice therefore has \(O(R^n/t^3)=o(R^m)\) such sinks, and only \(o(R^m)\) paths need end there. All label motions before exit have length \(O(t)=o(R)\) from the original mark. By taking the exterior ball with margin \(2(1+J)R\), all remaining paths have at least \(R\) edges. This proves the assertion. The bounded number of visits applies to the entire paths before exit, not just to synchronous visits.

Two consequences will be used. In the stated interior setting every independent list in a product ball of radius \(O(R)\) has size \(O(R^m)\), since \(R\) steps per surviving entry and bounded congestion cost \(O(R^n)\) sites. The same proof works for lists with projected positions spread over a larger region if every tested position still has the requisite margin. Second, after giving each list entry mass \(R^{-m}\) and scaling space by \(1/R\), the first \(R\) edges of these paths, interpolated at time intervals \(1/R\), have limiting path measures whose time-integrated physical projection is bounded by a constant times Lebesgue measure. For continuous nonnegative test functions the sum is bounded by \(C R^{-n}\) times the sum of their values on separated sites, up to the vanishing interpolation error. Loss of initial mass is \(o(1)\).

## 3. Scaled sets and their measure

Suppose VC fails with test radii tending to infinity. Scale by \(R\to\infty\) so slowly that the test radii divided by \(R\) tend to infinity. Translate the physical origin to the chosen site and right translate projected labels by \(g_0^{-1}\) before applying \(\delta_{1/R}\). Right translation leaves all forward and backward increments unchanged. Take the sets of occupied pairs with the physical coordinate first, in the maximum product metric on \(\mathbb R^n\times G_1\). Use a subsequence on which \(\ell\) converges to a unit form, and on which the sets converge locally to a closed set \(S\) containing the origin. This can be done by convergence of distance functions on compact balls, since the product is proper. The resulting set includes every limit of bounded sequences of pairs, and every point of it has approximants.

Consider the class of all such limits, with the same uniform constants and with the scaled margin tending to infinity. This class is closed under taking a further local limit at occupied origins. It also contains every blow-up of a member at any of its points. To see this, at each fixed stage of the new limit approximate its bounded windows with arbitrarily small error by an original configuration. Use an approximating occupied pair for the new origin, translate and dilate, and take the original scaling denominator so large that the new denominator still tends to infinity. The group dilations are automorphisms and right translations are isometries. Choosing larger windows successively gives the required diagonal sequence. These statements need no stability of nonzero coefficients under numerical limits.

We claim that for fixed constants \(M,C,c>0\) every \(S\) satisfies

1. The group positions above a physical ball of radius \(r\) lie in at most \(M\) group balls of radius \(Cr\).
2. With \(\sigma=\mathcal H^n|_S\), every product ball centered in \(S\) satisfies
\[
                         cr^n\le \sigma(B(z,r))\le Cr^n .      \tag{VC4}
\]

For the first assertion select a finite family above a physical \(r\)-ball with projected positions pairwise separated by more than \(10Br\), where \(B\) bounds the group step lengths and is at least one. Approximate simultaneously at scale \(R\). From a single occupied packet, left multiplication by distinct forward monomials of length \(\le rR\) gives \(\gtrsim (rR)^m\) independent vectors. Indeed a nonzero finite Laurent polynomial has independent left translates by the two-sided lexicographic order in \(b,v,w\) and the leading product rule. The number of products is from CE §2. These translates belong by (VC2) to the span of nearby packets, within physical distance \(JrR\) and projected distance \(BrR\) of the starting packet. Choose an independent list from those packets. The different families are jointly independent by disjoint projected labels. Section 2 at scale \(rR\) bounds their joint rank by \(C(rR)^m\), since the physical ball has radius \(O(rR)\). The constant is independent of how far apart the finitely many projected positions are. All required group margins hold for sufficiently large \(R\). This proves the covering assertion.

Cover a physical ball by smaller balls and use this assertion to get the upper estimate of (VC4). For the lower estimate apply the same packet generation at one center with length \(\lfloor c_0 rR\rfloor\), for a sufficiently small constant \(c_0>0\). The independent list has at least \(c_1(rR)^m\) entries, and its vertical paths from §2 at scale \(c_0 rR\) contribute \(\gtrsim(rR)^n\) visits inside the product radius \(r/2\) after scaling. Each visit can be marked by an occupied position there, by the edge witnesses of (VC3). Multiplicities are bounded. Give each visit mass \(R^{-n}\). A weak limit has mass at least \(c r^n\), is supported on \(S\cap B(z,r)\), and projects to a measure bounded by a constant times physical Lebesgue measure. This gives the lower Hausdorff estimate by covering that support.

We will also use the following consequence of §2. Let \(\mu\) be any weak limit of measures \(R^{-m}\) per entry on independent lists in a bounded product region in this same sequence. There is a finite measure on \(J\)-Lipschitz curves
\[
               [0,1]\ni t\longmapsto(x(t),g)\in S
                                                                  \tag{VC5}
\]
with initial distribution \(\mu\) and time-integrated occupation measure bounded by \(C\sigma\). Apply §2 in a sufficiently enlarged ball, take the first \(R\) steps, freeze the projected position at its initial value, and pass to a weak limit on the compact space of bounded Lipschitz curves. The positions visited are within \(o(1)\) of the scaled marked sets by the short-word bound. The physical projection of the occupation measure has bounded density by §2, hence the occupation measure itself is bounded by \(C\sigma\) because physical projection is Lipschitz. This is valid even when \(\mu\) has no density with respect to \(\sigma\).

## 4. Removing the vertical translations

Among all the limit sets above choose one with the largest possible dimension \(p\) of a Euclidean linear space \(W\subset\mathbb R^n\) under whose translations in the physical coordinate it is invariant. The zero space is allowed. This maximum is attained since the possible dimensions are integers. Write
\[
      S=W\times S',\qquad
      S'\subset W^\perp\times G_1,\qquad
      \mathfrak p(x,g)=(\operatorname{pr}_{W^\perp}x,g).
\]
The covering assertion of §3 holds on \(S'\) by taking representatives with zero \(W\)-coordinate. If \(k=n-p\) then \(\sigma'=\mathcal H^k|_{S'}\) satisfies the two estimates in (VC4) with \(k\) instead of \(n\). The upper bound follows from the covering assertion. For the lower one, cover \(S'\cap B(z,r)\) by balls of radii \(r_i\le r\). The product with a radius-\(r\) ball of \(W\) is covered by at most \(C(r/r_i)^p\) balls of radius \(C r_i\) per base ball. The lower bound of (VC4) on the product gives the desired estimate by taking the mesh to zero. The same covering argument gives, for any bounded cylinder with \(W\)-radius \(A\ge1\),
\[
            \sigma\big(B_W(0,A)\times D\big)\le C A^p \sigma'(D)
                                                                  \tag{VC6}
\]
for Borel \(D\subset S'\). If \(k=0\) the covering assertion gives only finitely many positions altogether, already incompatible with arbitrary forward lengths by (VC2). We can therefore assume \(k>0\).

**Claim.** For any family of curves (VC5) whose occupation measure is absolutely continuous with respect to \(\sigma\), almost every curve has \(\mathfrak p\)-projection constant.

Otherwise some positive mass of curve-time pairs has a differentiable physical coordinate with velocity at distance at least \(2\gamma>0\) from \(W\). This uses the ordinary almost everywhere differentiability and absolute continuity of one-variable Lipschitz curves. Fix \(0<\epsilon<\gamma\). Approximate the velocity to within \(\epsilon/2\) by a member \(V\) of a finite net with \(|V|\le J+1\). At these pairs, for some integer \(b\) the point \(z=(x,g)\) at the selected time has
\[
     \operatorname{dist}\big((x+tV,g),S\big)
           \le \epsilon |t|\qquad (|t|\le 1/b).
                                                                  \tag{VC7}
\]
The sets for fixed \(V,b\) are closed. Some choice with \(\operatorname{dist}(V,W)\ge\gamma\) gives positive \(\sigma\)-measure in a bounded ball by the occupation hypothesis. Choose a compact positive-measure subset \(A\) and a density point in \(A\). By (VC4), every point of \(S\) in a radius-\(C_0r\) neighborhood of the density point is within \(o(r)\) of \(A\), for each fixed \(C_0\). A contrary hole would contain a ball of measure at least \(c' r^n\) outside \(A\). Here and below the usual density theorem for doubling measures suffices.

Blow up at the density point. The resulting member \(S_\epsilon\) of the class is still invariant under \(W\). Approximation by points of \(A\) and (VC7) show that (VC7) now holds at every point of \(S_\epsilon\) for all real \(t\), with the same \(\epsilon,V\). Take \(\epsilon\downarrow0\), a converging subsequence of the velocities, and a local limit of these sets. The limit belongs to the class by the diagonal observation of §3. It is invariant under \(W\) and along the entire line of the limiting velocity, whose distance from \(W\) is at least \(\gamma\). This contradicts maximality of \(p\), proving the claim.

Consequently every initial measure \(\mu\) in (VC5), on a fixed bounded region, satisfies
\[
                         \mathfrak p_\#\mu\le C'\sigma'.         \tag{VC8}
\]
Indeed the projection of its occupation measure equals that of the initial measure by the claim, and (VC6) bounds the projected occupation measure since the curves stay in a fixed bounded cylinder. All constants here are uniform for lists in that region. This is where the disjoint escape construction compensates for the factor \(R\) missing in the immediate count of independent packets.

## 5. Two horizontal motions and the contradiction

Use an approximating sequence for this maximal \(S\). Choose an initial independent list in a fixed bounded scaled region of size at least \(c R^m\), from (VC2) and the forward cone as in §3. For each letter separately move the list by \(R\) steps, keeping independence at every step. Multiplying the list by \(L_\nu\) preserves independence. By (VC2) every multiplied entry is a combination of the corresponding packets at the next projected label at neighboring sites. Expand the nonzero exterior product of the multiplied list. Some choice of a neighbor per entry gives an independent new list. Iterate. Different letters use the same starting list.

Give mass \(R^{-m}\) to each entry. As in [FL §4](focus_torus_lower_flow.md), take a common weak limit on bounded Lipschitz physical paths and starting projected positions for the finitely many letters. Write \(X_\nu=(1,\ell_\infty\nu,0)\) at the identity in Lie algebra coordinates, with \(\ell_\infty\) the limiting form. At time \(t\) the scaled motion of the group position tends to \(\exp(tX_\nu)g\), uniformly on bounded sets. Indeed \(s_\nu^j=(j,j\nu,j(j+1)\nu/2)\). The paths therefore lie in \(S\) and have a common initial measure of positive mass. Every fixed-time distribution is itself a limit of normalized independent lists, using nearest mesh times. By (VC8) after projection to \(S'\) **all** these distributions, including the common initial \(\mu'\), are bounded by \(C'\sigma'\) on one common bounded region. For this inference the vertical curves may be chosen separately for every fixed time. No joint measurable selection of those curves is used.

We include the last differentiation step. Fix a small \(\eta>0\). For \(\mu'\)-almost every \(z=(x,g)\) and each letter, there is a net velocity \(V_\nu\in W^\perp\) of bounded norm and an integer \(b\) such that for every \(0\le t\le1/b\) there is a point
\[
       (x',\exp(tX_\nu)g)\in S',\qquad
                   |x'-x-tV_\nu|\le\eta t.                    \tag{VC9}
\]
For fixed \(V_\nu,b\) this is a closed condition by local compactness. Its union over a finite \(\eta/2\)-net and all \(b\) has full time-integrated measure by differentiability along the horizontal path family. The time distributions converge weakly to \(\mu'\) at zero. By (VC8) they converge on each Borel set there, approximating indicators in \(L^1(\sigma')\) on the common compact region by continuous functions. This proves the full-measure assertion at the initial time.

Take the idle and a letter \(\nu=e_i\) with \(|\ell_\infty\nu|\ge1/\sqrt d\). Select a compact set of positive \(\mu'\)-measure where both choices in (VC9) are fixed. It has positive \(\sigma'\)-measure. At a density point of it, every point of \(S'\) within \(O(r)\) lies within \(o(r)\) of the chosen set, by its two ball bounds. Execute the three motions, from right to left,
\[
      k_\lambda=\exp(\lambda r X_0)\exp(rX_\nu)
                         \exp((1-\lambda)rX_0),
           \qquad \lambda=0,1/M,\ldots,1 ,
\]
where the covering constant \(M\) of §3 is taken integral. Use (VC9) and return to the chosen set by \(o(r)\) between consecutive motions. The physical endpoints are within \(2\eta r+o(r)\) of the same point \(x+r(V_0+V_\nu)\). The group errors are \(o(r)\) because conjugation by an element of norm \(O(r)\) sends an error of norm \(u\) to one of norm \(O(u+\sqrt{ru})\), by the group law. The ideal endpoints \(k_\lambda g\) have equal horizontal coordinates and central separations of magnitude \(|\lambda-\lambda'|r^2|\ell_\infty\nu|\). Hence their mutual group distances are at least \(c_M r\) for a fixed \(c_M>0\). Taking \(\eta\) so small that \(6C\eta<c_M/2\), the \(M+1\) actual positions over a physical ball of radius \(3\eta r\) violate §3's covering assertion on \(S'\). This proves VC. \(\square\)

## 6. Consequences for compact multiplier errors

Use the pointed localization of [KF §7](../dimensions_20261227/kernel_freedom.md) at roots with increasing monomial independence. The free root survives in a left vector space over the fraction division ring \(\mathcal D\) of the twisted Laurent algebra. Take any left-linear functional sending the root to 1. Its row values \(a_y\in\mathcal D\) satisfy (VC1). This does not require finite \(\mathcal D\)-rank. The component at bounded graph distances is separated in Euclidean space by taking standard parts of the relative positions, and each physical ball contains finitely many of these sites. Right multiply the values on any finite test ball and its neighbors by a common nonzero denominator. The equations are unchanged in form and the root is nonzero. VC applies for **every** such common denominator once the ball is large enough. The support growth conclusion is a necessary condition for the unrestricted comparison at \(n=3d+1,3d+2\).

There is a denominator-independent formulation. Put \(H=\ker p\) on the integer group. The twisted subgroup algebra on \(H\) has its own division ring \(\mathcal D_H\) inside \(\mathcal D\). Here \(H\) is a finitely generated free abelian subgroup with \(b=0\), and its twisted algebra is an iterated skew Laurent algebra with scalar commutations. Alternatively, the right common multiple property follows by solving \(P X=Q Y\) on large exponent boxes in \(H\). There are twice the box size many unknowns and only the size of a fixed enlargement many equations, eventually fewer. The domain property forces both members of a nonzero solution to be nonzero. The same proof works on the left.

For any choices of representatives \(h(g)\) of \(p^{-1}(g)\), consider rows with finite expressions
\[
                  a_y=\sum_g A_{h(g)} C_{y,g},
                      \qquad C_{y,g}\in\mathcal D_H.            \tag{VC10}
\]
These summands are independent as a right direct sum. A common right denominator in the subgroup algebra reduces the assertion to disjoint polynomial supports. The same clearing on any finite family preserves exactly the occupied positions. Thus a nonzero system of (VC10) in dimensions at most \(3d+2\) cannot have a uniform bound on the number of positions per site. For projection on the first axis of a four-torus one may mix all the other three angular and three central variables by arbitrary rational functions. For example, even a single fixed time and angular vector per row with freely varying central weights in a rank-three coordinate plane is excluded. Such a support already contains central lines and so the single central-line obstruction alone would allow it.

## 7. A polynomial obstruction on just one projection

For any fixed rational direction, substantially more is true. Write \(\ell\) using an integer primitive form \(\lambda\) by normalization, and put \(v'=\lambda v,\ w'=\lambda w\). The projected positions are now in the integer group \(\Gamma_1\) with law as above. No nonzero system (VC10) in dimensions at most \(3d+2\) can have, at each site, its occupied triples on a monic equation
\[
      (w')^{e_y}+\sum_{i<e_y} P_{iy}(b,v') (w')^i=0,\qquad
           1\le e_y\le K,\quad \deg P_{iy}\le K.                \tag{VC11}
\]
All coefficients may vary by site. This also applies uniformly to local polynomial systems on balls of unbounded radii with a nonzero row at each center.

Here is the adaptation of [CL §§2–3 and 6](compact_sharp_loci.md). For (VC10) clear denominators locally first. For a sequence of systems, recenter at a nonempty projected position and right translate it to the identity. Right translations preserve the monic form and admit a uniform degree bound, since the new central coordinate changes by an affine function of the horizontal coordinates. Retain sites at bounded physical distance, taking an ultrapower and recording just ordinary integer positions present on an ultrafilter-large set. Each materialized bounded neighborhood has finite cardinality by packing. Every occupied position has a successor for each projected forward letter by (VC2). For every fixed \(C\), each position has a witness of more than \(C\) positions at one site in a fixed bounded physical neighborhood and in a fixed bounded group neighborhood of the initial position, by VC. These assertions pass to the recorded family because the projected group is discrete, with finitely many integer positions in bounded balls. Equation (VC11) passes with coefficients in the ultrapower field.

Apply the uniform top-prime construction of CL §2 to this family, using a further ultrapower over sequences of its rows. There is a fixed bound \(C\) on the number of maximal-dimensional primes per row, and at least one such prime \(\mathfrak p\). Every finite partition of its row support gives a part whose vanishing ideal is contained in \(\mathfrak p\). A nontrivial integer central translation cannot stabilize \(\mathfrak p\), since (VC11) belongs to that prime and its translates through all integer multiples would have to vanish in the quotient. Their leading coefficient as a polynomial in the multiple is nonzero.

The stabilizer therefore has injective horizontal projection. Let \(B\) be the finite set of relative witness positions supplied above for this \(C\). Choose a projected forward word \(l\) so that the primes \(g l\,\mathfrak p\) for \(g\in B\) are distinct. For a noncentral difference \((b,v',w')\), conjugation by \(l=(a,z,t)\) changes its central coordinate to \(w'+av'-bz\) in \(l^{-1}(b,v',w')l\). There is at most one forbidden value. The finite list of forbidden affine lines cannot contain the available integer cone of horizontal parameters, since one projected letter has nonzero angular increment and its opposite and the idle are also available. Nonidentity central differences were already excluded. From each point of the original support follow \(l\), then use the witness with \(C+1\) relative positions in \(B\). Partition by the witness site in the finite neighborhood and by this tuple of relative positions. One part contributes its ideal to \(\mathfrak p\). The selected witness row then has all \(C+1\) corresponding distinct translates of \(\mathfrak p\) as maximal-dimensional primes, a contradiction exactly as in CL §3.

For example, (VC11) excludes a bounded number of polynomial graphs of \(w_1\) over \((b,v_1)\) even if all other central and angular coordinates are unrestricted. This differs from requiring such an equation for **every** central coordinate. The remaining unresolved class includes completely general fractions and rows with unbounded algebraic complexity in every retained projection. The theorem does not establish that dimension 14 is impossible in that full class.
