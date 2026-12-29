# A geometric obstruction for directed families of lattice subsets

The result below strengthens [RCT3](review_compact.md) by removing the bound on the number of copies per state. It concerns the geometry forced by a particular coefficient calculation. No extension to arbitrary microscopic comparisons is assumed.

## 1. The result

Write \(G_{\mathbb Z}\) for the integer group of [CF](compact_frames.md) with elements \(g=(b,v,T)\) and law
\[
       (b,v,T)(b',v',T')=(b+b',v+v',T+T'+vb').
\]
Here \(v,T\in\mathbb Z^d\), \(b\in\mathbb Z\), and \(d\ge1\). Write \(q=3d+1\). Our forward letters are \(a_s=(1,s,0)\) for \(s\in\{0,\pm e_1,\ldots,\pm e_d\}\).

**Theorem DC.** Suppose there is a family \(E_g\subset\mathbb Z^n\), at least one nonempty, with the following properties for some fixed \(M,D<\infty\).

1. Every spatial location belongs to at most \(M\) of the \(E_g\).
2. For each \(x\in E_g\) and every forward letter \(a_s\) some point of \(E_{ga_s}\) is within distance \(D\) of \(x\).
3. In each \(E_g\), join points at Euclidean distance at most \(D\). Every connected component is unbounded.

Then \(n\ge q+2=3d+3\). The conclusion is sharp for these conditions.

In the applications the elements of \(E_g\) are physical addresses, with the independent depth variable forgotten. Condition 2 is one-sided and refers only to the forward semigroup. No bound on the cardinality of the intersection of one \(E_g\) with a large ball, except for ordinary lattice packing, is part of the hypothesis. The proof uses dilations as a contradiction to a fixed-spacing placement. It does not define the comparison by a limiting mesh.

## 2. Forward control on the real group

Let \(G\) be the same group with real coordinates. It is a two-step Carnot group with horizontal coordinates \(b,v\) and central coordinates \(T\). Use a left-invariant Carnot–Carathéodory distance \(d_G\) from an inner product on the horizontal space, and Haar measure \(dg\) equal to Lebesgue measure in these coordinates. The dilations
\[
                   \delta_r(b,v,T)=(rb,rv,r^2T)
\]
scale the distance by \(r\) and the measure by \(r^q\). For clarity the distance from the identity is comparable to \(|b|+\|v\|_1+\|T\|_\infty^{1/2}\). A horizontal path has \(dT=v\,db\), giving one inequality. For the other set \(b,v\) successively and use a horizontal commutator rectangle of side \(\sqrt{|T_i|}\) for each remaining central component. These observations also prove properness and compatibility with the ordinary Euclidean topology. The integer letters have bounded distance.

**Forward boxes.** Put \(B_0=4d+6\). For every integer \(t\ge1\) every integer triple with
\[
        b\ge B_0t,\quad \|v\|_1\le t,\quad
                      \|T\|_\infty\le t^2
 \tag{1}
\]
is the product of exactly \(b\) forward letters. Indeed \(T\) is the sum of each chosen \(s\) times the number of letters after it. Use a zero-displacement piece of \(3t+1\) positions along each axis. To give a component \(j\) with \(0\le j\le t^2\), write \(j=lt+r\) with \(0\le r<t\). Put \(l\) positive steps at positions \(0,\ldots,l-1\) and \(l\) negative steps \(t\) places later within the first \(2t\) positions. If \(r>0\), put one positive step and one negative step \(r\) places later in the remaining \(t+1\) positions. Reverse both signs for negative \(j\).

For the endpoint \(v\), list its at most \(t\) signed steps \(s_i\) and put \(s_i,s_i,-s_i\) at respective weights \(t+i,2t+i,3t+2i\), \(i\) starting at one, in a final piece of \(5t+1\) positions. These positions are distinct and the sum of the three weighted displacements is zero. Idle positions at the beginning fill any spare time, and concatenating after a zero-displacement piece does not change that piece's central value.

Consequently from the identity there are at least \(c t^q\) reachable distinct elements at forward length at most \((B_0+1)t\), by allowing \(B_0t\le b\le (B_0+1)t\). Define the open cone of increments
\[
 \mathcal C=\{(b,v,T):b>0,\ \|v\|_1<b/(2B_0),\
                          \|T\|_\infty^{1/2}<b/(2B_0)\}.
\]
Each \(a\in\mathcal C\) is a limit of \(\delta_{1/R}a_R\) with integer positive words \(a_R\) and lengths \(b_R\) satisfying \(b_R/R\to b(a)\). Round the three coordinates at the respective scales \(R,R,R^2\) and use (1) with \(t=\lfloor b_R/B_0\rfloor\).

The cone has quantitatively large common forward regions. There is a constant \(C_1\) such that for \(g\ne h\) at distance \(r\), the intersection
\[
          g\mathcal C\cap h\mathcal C\cap B_{C_1r}(g)
 \tag{2}
\]
contains a ball of radius \(r\). To see this, translate \(g\) to the identity and dilate by \(1/r\). The second point ranges over the unit sphere. The ball of radius one about \((B,0,0)\) belongs to both forward regions for a fixed sufficiently large \(B\). Indeed after left multiplication by the second point's inverse the coordinates have \(b=B+O(1),\,v=O(1),\,T=O(B)\) uniformly. The defining strict inequalities follow.

## 3. A joint closed set with a projection estimate

Assume \(n\le q+1\) and append zero coordinates to reach \(n=q+1\). After translation assume \(0\in E_1\), writing \(1\) for the group identity. Use the maximum of the group and Euclidean distances on \(G\times\mathbb R^n\). Take the closed sets
\[
       S_R=\{(\delta_{1/R}g,x/R):x\in E_g\}.
\]
Their distance functions have a locally uniformly convergent subsequence as integers \(R\to\infty\), by properness and the common origin. The zero set \(S\) of the limit contains the origin. Every point of \(S\) is approximated by points of those \(S_R\), and every converging sequence from them limits to \(S\). Write \(S_g=\{x:(g,x)\in S\}\). Two properties follow.

* For \(h\in g\mathcal C\), \(x\in S_g\) there is \(y\in S_h\) with
  \[
                        |x-y|\le C_2d_G(g,h).
  \tag{3}
  \]
  Approximate \(g,x\) and concatenate approximating words of the increment \(g^{-1}h\) from §2. Property 2 of DC bounds the rescaled displacement by \(D b(g^{-1}h)+o(1)\), and compactness yields the point.
* From every \(x\in S_g\) and at every radius \(r>0\) a compact connected subset of \(S_g\cap\overline B_r(x)\) contains \(x\) and meets the sphere of radius \(r\). For approximating vertices use property 3 until first exit from the rescaled radius-\(r\) ball. The last overshoot is at most \(D/R\). A subsequential Hausdorff limit of these finite paths in the compact enlarged ball is connected since their maximum step tends to zero.

For every compact \(A\subset S\) we claim
\[
          \mathcal H^n(A)\le C_3\,
                   \mathcal L^n(\operatorname{pr}_{\mathbb R^n} A).
 \tag{4}
\]
In fact fix a maximal \(r\)-separated set in \(A\), of cardinality \(N_r\). A ball of radius \(r/3\) around each selected point contains at least \(c (rR)^{q+1}\) distinct points of \(S_R\) for sufficiently large \(R\) in the subsequence. Start with an approximating vertex at distance \(<r/20\) and use §2 with \(t=\lfloor c' rR\rfloor\), taking \(c'>0\) sufficiently small. This gives \(c t^q\) distinct group elements and a spatial witness at each by forward lifts. At each such witness a simple path of \(t\) edges in its unbounded component gives at least \(t\) distinct spatial points there. All points used stay in the required ball, since the generator and spatial step bounds are fixed.

These product balls are disjoint. The spatial projection of all the counted points is in the \(r/3\)-neighborhood of the spatial projection of \(A\), with multiplicity at most \(M\). Counting Euclidean lattice cubes of side \(1/R\) and taking \(R\) sufficiently large gives
\[
             N_r r^n\le C\mathcal L^n
                \left((\operatorname{pr}_{\mathbb R^n} A)_{r}\right),
\]
where the subscript denotes a neighborhood. The \(r\)-balls cover \(A\). Taking \(r\downarrow0\) proves (4), using compactness of its projection.

## 4. Finite-length vertical sections

We spell out two consequences of finite \(\mathcal H^n\). For compact \(A\subset S\), the sections \(A_g\) have finite \(\mathcal H^1\) for almost every \(g\). Indeed cover \(A\) at successive mesh sizes tending to zero by balls with \(\sum_j r_j^n\) uniformly bounded. At fixed \(g\) the section has a cover of total diameter at most \(2\sum_j r_j\mathbf1_{B_{r_j}(g_j)}(g)\). The integrals of these functions are bounded by \(C\sum_j r_j^{q+1}\). Their lower limit dominates \(\mathcal H^1(A_g)\) up to normalization. Fatou's lemma proves the assertion. Also the projection \((g,y)\mapsto(g,\langle e_i,y\rangle)\) onto \(G\times\mathbb R\) sends \(\mathcal H^n\)-null sets to Haar-times-length null sets by the same ball estimate.

By (3) from the origin, a fixed compact ball \(B\) of positive Haar measure inside \(\mathcal C\) has a common finite bound \(R_*>2\) such that each \(g\in B\) has a point of \(S_g\) in the ball of radius \(R_*-2\). The connected-subset property shows that \(S_g\cap\overline B_{R_*-1}(0)\) has length at least one. Apply the preceding section estimate to \(S\cap(B\times\overline B_{R_*}(0))\). For almost every \(g\in B\) this larger vertical section is compact and has finite length. Each component meeting the smaller ball has length at least one, again by the connected-subset property. Only finitely many such components occur. They are disjoint compact connected sets and have a positive mutual separation when there is more than one.

At \(\mathcal H^1\)-almost every point of each such component there is a classical tangent line. We use [Alberti and Ottolini, Theorem 4.4 and its following remark](https://pagine.dm.unipi.it/alberti/ricerca/2016-18/alberti%2Bottolini-Golab-revised.pdf#page=16) for continua of finite length in Euclidean space. Equivalently, the Lipschitz parametrization gives an approximate tangent almost everywhere, and a point outside a fixed cone at arbitrarily small scales would give a connected piece of comparable diameter in a slightly wider complementary cone, contradicting the approximate tangent. This applies to the full local section at points strictly inside the smaller ball, since all components meeting that smaller ball were included. One may use the open smaller ball throughout, where the guaranteed length is still at least one by taking radii increasing to one.

Therefore at almost every such point \(y\) of the section there are an index \(i\) and a positive integer \(l\) such that
\[
       |y'-y|\le 2\sqrt n\,|\langle e_i,y'-y\rangle|
             \quad(y'\in S_g,\ |y'-y|<1/l).
 \tag{5}
\]
Choose an axis on which a unit tangent has absolute projection at least \(1/\sqrt n\).

There is a compact \(A\subset S\) on which (5) holds with fixed \(i,l\), whose spatial diameter is \(<1/(3l)\), and whose projection
\[
                 P_i(A)=\{(g,\langle e_i,y\rangle):(g,y)\in A\}
\]
has positive Haar-times-length measure. Here are details of the selection. For each \(i,l\) intersect the good points of (5) with a countable covering by compact boxes of the indicated spatial diameter inside the chosen bounded region. Failure of (5) is a countable union of compact projections by replacing its two strict violation inequalities by closed inequalities with positive rational margins. The good sets in each compact box are Borel. For each good point the fiber of \(P_i\) in the full compact box intersected with \(S\) is a singleton by (5). Parameters with singleton fiber form a Borel subset of the compact image, since fibers of diameter at least \(1/j\) give compact images. The inverse map on these singleton parameters is continuous by compactness, so each of the good images is Borel. If they were all null, Fubini and the \(2\sqrt n\)-Lipschitz inverse on each fixed vertical section from (5) would contradict the positive length already established. Take a compact positive-measure subset of one good image and its continuous inverse. This gives \(A\).

## 5. Slices transverse to the curves

Write \(P=P_i(A)\), \(P_t=\{g:(g,t)\in P\}\), and denote the unique spatial point over \((g,t)\in P\) by \(y_t(g)\). If \(g,h\in P_t\), \(h\in g\mathcal C\), and \(d_G(g,h)<1/(3lC_2)\), take \(z\in S_h\) as in (3) for \(x=y_t(g)\). It is within \(1/l\) of \(y_t(h)\) by the diameter of \(A\) in space. Thus (5) at \(y_t(h)\) gives
\[
 \begin{split}
   |y_t(h)-z|&\le 2\sqrt n\,|\langle e_i,z-y_t(g)\rangle|,\\
   |y_t(h)-y_t(g)|&\le (1+2\sqrt n) C_2d_G(g,h).
 \end{split}
 \tag{6}
\]
The first line uses that the two selected points have the same \(i\)-th coordinate.

We restrict to a compact set \(P'\subset P\) of positive product measure so that all maps \(y_t\) are Lipschitz on \(P'_t\). First choose \(\varepsilon>0\) so small that \(\varepsilon C_1^q<1\), with \(C_1\) of (2). The differentiation theorem on the doubling group \(G\) and Fubini show that for product-almost every \((g,t)\in P\), the proportion of \(B_\rho(g)\) outside \(P_t\) is at most \(\varepsilon\) for all sufficiently small \(\rho>0\). Restrict to one common positive lower bound on the admissible scale and then to a compact subset of positive measure. The sets are measurable by integrating the Borel indicator of \(P\) on balls and testing rational radii, since ball volumes are a constant times \(\rho^q\).

For \(g,h\in P'_t\) at sufficiently small distance \(r\), the common forward ball of (2) has measure greater than the exceptional measure in \(B_{C_1r}(g)\). Hence some \(w\in P_t\) belongs to both forward regions. The larger domain \(P_t\) is intentional. Use (6) from \(g\) and \(h\) to \(w\). The distances to \(w\) are at most \((C_1+1)r\), giving the Lipschitz estimate. For larger distances the spatial diameter bound suffices.

We use that every Lipschitz image of a subset of \(G\) in \(\mathbb R^q\) has zero \(q\)-dimensional Lebesgue measure. Here is the argument for this group. Extend each coordinate of the map to \(G\) by the scalar Lipschitz extension formula. By Pansu differentiability for Lipschitz maps into Euclidean space, as proved in [Pinamonti and Speight, Corollary 4.10](https://arxiv.org/pdf/1603.04818#page=22), the extension has almost everywhere a homogeneous group homomorphism as derivative. This homomorphism kills the entire commutator coordinate \(T\) and its image has dimension at most \(d+1<q\). At such a point and sufficiently small radius \(\rho\), the image of the ball lies in an \(\epsilon\rho\)-neighborhood of a translated linear subspace of that dimension inside a ball of radius \(C\rho\). Its outer volume is at most \(C'\epsilon\rho^q\) for \(0<\epsilon<1\). On a bounded domain cover the differentiability points using the fivefold enlargements of disjoint balls chosen so this estimate holds on the enlargements. The sum of their \(q\)-th powers of radii is bounded by the volume of a fixed enlarged domain. Let \(\epsilon\) tend to zero. The exceptional Haar-null set has null image by the Lipschitz bound and the same ball-volume comparison. This proves the image assertion.

Now \(A'=A\cap P_i^{-1}(P')\) is compact. For every \(t\) its spatial projection sliced at \(i\)-th coordinate \(t\) is a Lipschitz image of \(P'_t\) in \(\mathbb R^{n-1}=\mathbb R^q\), hence null. Fubini gives \(\mathcal L^n(\operatorname{pr}_{\mathbb R^n}A')=0\). Formula (4) forces \(\mathcal H^n(A')=0\), contradicting positive measure of \(P_i(A')=P'\) by §4.

This proves the lower bound in DC. For sharpness let \(J\) be the integer central map of [CI](compact_immersion.md). Its bounded generator differences and separation at common \(b,v\) make \(g\mapsto (b,v,J(g))\) an injective bounded-jump map into \(\mathbb Z^{q+1}\). The disjoint integer lines
\[
                   E_g=\{(b,v,J(g))\}\times\mathbb Z
\]
satisfy all hypotheses in \(\mathbb Z^{q+2}\). This proves DC. \(\square\)

## 6. Application to the coefficient equations

**Corollary DC1.** In [RCT3](review_compact.md) drop the bound \(K\) on the number of active copies per state and level. Retain bounded total spatial multiplicity, local channel action, (R2) and the other conditions there, with finitely many channels in each individual state block of a finite window. Spatial multiplicity counts all active copies over all states and levels of the relevant middle interval together in each lattice cell, uniformly over the windows. In a Euclidean placement impose a uniform bound in every ball of fixed unit radius, as follows from separated sites and a bounded number of channels per site. One then floors the coordinates before applying the argument. The same bound \(n\ge3d+3\) follows. Thus adding arbitrarily many dispersed copies within this solver does not permit the proposed dimension \(3d+2\).

To prove this we give the passage from finite windows to the infinite hypotheses of DC. For the chosen raw slot retain active copies as vertices, recording their spatial positions and their column \(u\in G_{\mathbb Z}\). Keep the forward edges supplied by (R2), with a choice of one witness for each letter at each vertex. They go to \(u a_s\) and change the actual depth by at most one. Also join copies over the same \(u\) linked by a two-edge path through \(u_0\) in the alternating graph of RCT3. These edges change the actual depth by at most two. On the middle interval all these auxiliary edges have uniformly bounded spatial length, by the locality assumptions. Keep only edges within that interval and use a two-level margin for any necessary witness. We may omit columns with \(b<2\).

The unit-component charge argument of RCT3 applies at **every** active vertex, without a bound on the number of active vertices per column. Before restricting to the middle interval, each connected component on the pair of columns \(u,u_0\) meeting an active \(u\)-copy has a path to the terminal boundary. Indeed otherwise the finite sum of its strictly positive \(u\)-row totals could not equal the sum of its zero \(u_0\)-column totals. Thus a vertex at depth far from both ends of the middle interval has, in its own column, an auxiliary path to within a fixed margin of an end of that interval. The path may be taken simple. Its length tends to infinity when the two depth margins do, since a step changes depth by at most two.

Choose roots near depth \(5L/8\) on the seeded column \(u=(2,0,0)\), using the parity of its two-step returns and (R3). Translate the root positions and column labels to their respective identities, acting on the latter by left translation. Take a pointed local limit of the resulting auxiliary graphs as \(L\to\infty\). More explicitly, the degree is bounded by local spatial multiplicity and the fixed jump bound. In any fixed graph ball the possible relative integer positions and column labels are finite, since each edge has bounded spatial length and changes a column by one of finitely many right increments or their inverses. Extract a subsequence of consistent finite rooted balls with these labels. Every vertex of the limit is represented in the finite graphs at depths tending arbitrarily far from the two ends of their middle intervals. It has a forward witness for each letter and arbitrarily long simple paths within its own column. Spatial multiplicity remains bounded because any violation would have finitely many witnesses in a finite graph ball.

For each column of the limit take its set of spatial positions \(E_g\). Richness of same-column paths and bounded multiplicity imply that every such spatial component is unbounded. The forward edges give the one-sided condition in DC. The root makes the family nonempty. The theorem now yields the stated lower bound. \(\square\)

This argument allows large channel blocks, sparse long chains at one fixed level and arbitrary splitting across space. It still requires statewise raw matching and the indicated local transitions. The general compact-error lower bound for all realizations with the first phases is a different question.

## 7. Intrinsic arrays and reversible paired transfer

This section uses the shifted linear functionals of [CE](compact_equality.md). The paired transfer was developed jointly with the compact-error investigation. The application here uses arbitrary words and the simultaneous count of their endpoint pairs.

Suppose the sites are \(a\)-separated in \(\mathbb R^{q+1}\), \(q=3d+1\), with a reversible probability kernel \(P\), positive masses \(\pi_y\), and jumps at most \(J\). Uniform packing bounds the degree. Let \(m_\nu\) be scalar site labels for \(\nu=0,\pm e_i\), satisfying \(m_0=1,\ m_{-\nu}=\overline{m_\nu}\). For \(g\in G_{\mathbb Z}\) let \(u_g\) be a complex site array such that
\[
            u_g=c_{\nu,g}\,P(m_\nu u_{g a_\nu}),
                     \qquad c_{\nu,g}\ne0 .
 \tag{7}
\]
These equalities are pointwise. They need no uniform bounds on the coefficients and no summability of the arrays.

**Theorem DC2.** For each integer \(K\ge1\) there exists \(R_*=R_*(a,J,d,K)\) such that, for every \(R\ge R_*\), any root \(x\) with \(u_1(x)\ne0\) has a site \(y\) in the component of \(x\) inside the closed physical ball of radius \(R\) with
\[
             \#\{g:d_G(g,1)\le R,\ u_g(y)\ne0\}>K.
 \tag{8}
\]
In particular its graph distance from the root is \(O_{a,d}((1+R)^{q+1})\) by packing. The claim includes lower Euclidean dimensions by adjoining zero coordinates. It excludes uniformly finite label supports, without a rate of growth in (8).

For the first phases in CE, use the anti-automorphism
\[
              \iota(b,v,T)=(b,v,bv-T)
\]
which sends \(a_\nu\) to the left letter \((1,\nu,\nu)\) of that proof. Indeed \(\iota(gh)=\iota(h)\iota(g)\). Put \(u_g(y)=\lambda(A_{\iota(g)}^{-1}h_y)\) with any algebraic linear functional having \(\lambda(h_x)\ne0\). The real-conjugate pair of observed phases gives \(m_\nu\). The propagated row identity \(M_{\chi_\nu}K h_y=\sum_z P(y,z)m_\nu(z)h_z\) and the nonzero monomial factors give (7). The left and right distance conventions are interchanged by \(\iota\) with the corresponding horizontal norms. Theorem DC2 applies to every such choice, including functionals isolating the root label on large finite sets by [KF](../dimensions_20261227/kernel_freedom.md).

### 7.1. Exact charges

Start at any seed label \(g\) and site \(y\) with \(u_g(y)\ne0\). For any list \(\nu_1,\ldots,\nu_N\) put \(\nu_0=0\) and
\[
        g_0^+=g_0^-=g,\qquad
        g_{j+1}^+=g_j^+ a_{\nu_{j+1}},\qquad
        g_{j+1}^-=g_j^- a_{-\nu_j}^{-1}.
\]
Choose \(c_0'=1\) and \(c_{j+1}'=c_j'\overline{c_{\nu_{j+1},g_j^+}}/c_{-\nu_j,g_{j+1}^-}\). At layer \(j\) and site \(z\) give the vertex charge
\[
        Q_j(z)=c_j'\pi_z\,\overline{u_{g_j^+}(z)}
                                    m_{-\nu_j}(z)u_{g_j^-}(z).
\]
Put the complex edge weight from \((j,z)\) to \((j+1,z')\) equal to
\[
 c_j'\,\overline{c_{\nu_{j+1},g_j^+}}\,\pi_z P(z,z')\,
       \overline{m_{\nu_{j+1}}(z')u_{g_{j+1}^+}(z')}
                     m_{-\nu_j}(z)u_{g_j^-}(z).
 \tag{9}
\]
The row sum is \(Q_j(z)\) by (7). For the column sum use \(\pi_z P(z,z')=\pi_{z'}P(z',z)\) and (7) at \(g_{j+1}^-\) with letter \(-\nu_j\). It is exactly \(Q_{j+1}(z')\). Every nonzero edge therefore has witnesses for labels \(g_j^-\) and \(g_{j+1}^+\) at its respective ends, including when their vertex charges vanish by cancellation.

Take the undirected component of \((0,y)\) through nonzero edges. Either it exits a specified finite spatial set or it contains a vertex with nonzero terminal charge. Indeed in a finite component summing the conservation identities gives equality of initial and final total charges, and the initial weights \(\pi_z|u_g(z)|^2\) are nonnegative with one strictly positive. This argument does not require a directed path through nonzero vertex charges.

Define \(\Theta(b,v,T)=(-b,v,-T-v)\). This automorphism satisfies \(\Theta(a_\nu)=a_{-\nu}^{-1}\). For a forward word with product \(h\), append one idle letter. The terminal pair is
\[
                         g h a_0,\qquad g a_0^{-1}\Theta(h).
 \tag{10}
\]
In particular for \(h=(b,0,T)\) the second member is \(g(ha_0)^{-1}\). An ordered pair of this form determines both \(h\) and \(g\), since the inverse of its second member times the first equals \((ha_0)^2\) in the free abelian subgroup of states with \(v=0\).

### 7.2. The joint set and its covering estimate

Suppose (8) fails for unbounded \(R\) at fixed \(K\), allowing the entire system to vary. Write \(\Omega_R\) for the root component cut out by the physical ball in the theorem. Take a Hausdorff limit \(S\) of the nonempty compact sets
\[
 S_R=\{(\delta_{1/R}g,(y-x)/R):
        d_G(1,g)\le R,\ y\in\Omega_R,\ u_g(y)\ne0\}.
\]
These sets lie in a common compact product ball. We work in the open product ball of radius \(1/2\). All arguments there use steps and spatial neighborhoods much smaller than the available margin. In particular any path from a point of \(\Omega_R\) which stays in the original physical ball stays in \(\Omega_R\). Relation (7) gives an actual successor with nonzero next label for every forward letter from every nonzero entry. The proof of (3) therefore applies for all sufficiently small group distances and interior starting pairs, using approximating words of length \(O(Rd_G(g,h))+o(R)\).

We prove (4) for compact subsets of this interior. Use the separated points and their approximating witnesses as in §3. For each such point take \(t=\lfloor c rR\rfloor\) with \(c\) fixed sufficiently small. Reach at least \(c' t^q\) different seed labels by (1), all within product distance \(r/12\) of the chosen point after rescaling, choosing one witness site per seed. For each seed \(g\), run (9) with \(N=t\) idle letters. Either the component reaches the terminal layer inside the spatial ball of radius \(rR/6\) about the approximating center or it leaves this ball. In either case one obtains a simple path of at least \(c'' t\) edges in the component by stopping at such an event. In the exit case this uses the bounded spatial jump and the initial spatial margin. All site and label witnesses on these edges lie in the product ball of radius \(r/3\) for large \(R\), since every visited level is between zero and \(t\).

Orient each edge for counting from its earlier to its later layer. The two endpoint labels certified by (9) are
\[
                            g a_0^{-j},\qquad g a_0^{j+1}.
\]
Their ordered pair determines \(j\) and \(g\), since the time difference is \(2j+1\). One simple path was selected per seed, so the ordered sites together with those two labels identify an edge without repetition. A fixed ordered pair of sites can account for at most \(K^2\) of the counted edges by the contrary hypothesis. Each site has uniformly boundedly many neighbors by packing. Thus at least \(c'''(rR)^{q+1}\) distinct sites occur for this center.

In the counting over disjoint product balls the same edge with its two labels cannot occur twice. Equivalently, a given initial site and initial endpoint label determine at most one product ball. The total count of edges over all centers is at most the number of sites in the \(r/3\)-neighborhood of the spatial projection after rescaling, times the degree bound and \(K^2\). Using disjoint radius-\(a/(2R)\) balls at those sites gives (4) by exactly the covering argument of §3. This step supplies the additional power of \(rR\) needed at dimension \(q+1\).

### 7.3. A connected piece over each label

Fix any interior pair \((g,y)\in S\) and a small radius \(0<r<1/8\). Take \(t=\lfloor R^\alpha\rfloor\) with
\[
                      \frac{3d+2}{5d+2}<\alpha<1 .
\]
From an approximating witness reach \(c t^q\) distinct seeds using the positive words of §2. Their labels and sites are within \(O(t/R)\) of that witness in the rescaled product. For each seed use every \(h=(b,0,T)\) from (1) with \(B_0t\le b\le(B_0+1)t\) and append an idle as in (10). There are at least \(c' t^{2d+1}\) such choices of \(h\). The two labels at every intermediate layer stay within \(O(t/R)\) of the original approximating group label in rescaled distance. This holds also for the backward letters, which are bounded right steps.

If **all** these components stay in the physical radius-\(rR\) ball about the approximating site, the charge identity supplies a nonzero terminal pair at a site in that ball for every choice. By (10) they are at least \(c''t^{5d+2}\) distinct ordered label pairs. But all those sites are in \(\Omega_R\) and the labels are inside the allowed group radius. There are at most \(C K^2 R^{3d+2}\) pairs by packing. This contradicts the choice of \(\alpha\).

Hence some component exits. Follow a path in it to the first exit. By (9) each visited site carries at least one label at rescaled group distance \(o(1)\) from \(g\), even if its charge vanishes. The sites have successive rescaled spacings at most \(J/R\), start at distance \(o(1)\) from \(y\), and end at distance \(r+o(1)\). A subsequential Hausdorff limit of their spatial sets is a compact connected subset of \(S_g\cap\overline B_r(y)\) joining \(y\) to the sphere. This proves precisely the local connected-subset property used in §4. Using only idle words here would give too few distinct terminal pairs.

We have proved the local versions of (3), (4) and the connected-subset property. The origin belongs to \(S\). Choose the positive-measure ball \(B\) of §4 sufficiently close to the identity inside \(\mathcal C\) that (3) from the origin supplies a spatial point in \(B_{1/16}(0)\) for each \(g\in B\). Use \(1/4\) as the outer spatial section radius and \(1/8\) as the inner one. The guaranteed lengths are bounded below by a fixed positive number by the preceding paragraph. The remaining proof of §§4–5 uses only this bounded region and comparisons at sufficiently small distances. It therefore yields the same contradiction, proving DC2. \(\square\)

The conclusion of DC2 is a necessary spreading condition. An arbitrary extension of \(\lambda\) from a locally free orbit can have many nonzero labels on a single site. No uniform bound on that number has been established from compact multiplication errors. In particular DC2 does not by itself improve the unconditional Euclidean minimum of [KF](../dimensions_20261227/kernel_freedom.md).
