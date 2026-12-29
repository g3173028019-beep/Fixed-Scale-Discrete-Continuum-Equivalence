# Simultaneous transport in bounded left-ratio charts

## 1. Statement and scope

The main unconditional step in this note is a way to transport a large list of paths **above a prescribed moving valuation threshold**. It uses the exact row equations at each step. Near additivity of ranks and surface-rank estimates alone have the defect exhibited in [EP](end_pivots.md).

A geometric consequence concerns whether changing the leading-exponent order can provide many independent spatial velocities. Under a uniform local left-fraction bound, the answer is negative on a limit with maximal translation symmetry. All the ascending horizontal supports then increase in a single common physical direction. In particular a full angular Newton body must expand in all directions at once. This obstruction tests angular coordinates alone, with no restriction on the number of heat powers or central coordinates. The local left-fraction bound is an additional hypothesis. A precise alternative when it fails is given in Section 8.

Use the pointed algebra of [PV](focus_pivots.md), with twisted Laurent basis \(A_g\) and fraction division ring \(\mathcal D\) over the field \(\mathbb F\). The group law is
\[
                (b,v,w)(b',v',w')=(b+b',v+v',w+w'+b'v).
\]
Write \(G\) for the real group with right-invariant Carnot metric and \(m=3d+1\). Write \(\xi(g)=(b,v)\) for horizontal projection. In logarithmic coordinates the bracket is
\[
             [(b,v),(b',v')]=b'v-bv'.
\]
Use the nonzero rows \(a_y\in\mathcal D\) from any scalar localization, with the exact support condition
\[
                   A_s a_y=\sum_{z\sim y}c_{s,yz}a_z,
                \qquad s=s_\nu=(1,\nu,\nu),\quad
                    \nu=0,\pm e_i .
                          \tag{NT1}
\]
Loops may be included. Zero rows can be omitted and any connected component of the remaining graph used. Assume the physical sites are separated in \(\mathbb R^m\) and edges have length at most \(J\). By [CE5](compact_equality.md), there are at least \(c l^m\) distinct forward products of at most \(l\) letters for large \(l\). Their translates of any single row are independent, so each component is infinite and each graph ball of radius \(l\) has at least \(c l^m\) sites.

For a horizontal covector \(\alpha=(t,\theta)\), write
\[
      f_\alpha(p)=\max_{g\in\operatorname{supp}p}\alpha\cdot\xi(g)
                 \qquad (0\ne p\text{ Laurent}),\qquad
      f_\alpha(pq^{-1})=f_\alpha(p)-f_\alpha(q).
\]
This is the horizontal valuation obtained by first comparing \(\alpha\cdot\xi\), then breaking ties in the bi-invariant lexicographic order of [PV](focus_pivots.md). In particular it is additive on products and the value of a nonzero sum is at most the maximum of its summand values. Put
\[
           H(\alpha)=\max_s\alpha\cdot\xi(s)=t+\|\theta\|_\infty,
                 \qquad \mathcal O=\{\alpha:H(\alpha)>0\}.
\]

**Theorem NT.** Suppose in addition that for a fixed \(D\) every adjacent pair of nonzero rows admits
\[
                   p a_y=q a_z,\qquad
        0\ne p,q\in\mathcal A_D ,
                         \tag{NT2}
\]
where \(\mathcal A_D\) denotes the span of monomials of group radius at most \(D\). Then there exist sites \(x_i\), scales \(R_i\to\infty\), and constants \(c,C>0\) such that at least \(c R_i^m\) sites \(y\) within physical distance \(C R_i\) of \(x_i\) satisfy **simultaneously**
\[
               f_{(0,\theta)}(a_y)-f_{(0,\theta)}(a_{x_i})
                           \ge c R_i |\theta|
                              \quad(\theta\in\mathbb R^d).
                         \tag{NT3}
\]
For polynomial rows this is the containment
\[
        N_v(a_y)\supseteq N_v(a_{x_i})+B_{\mathbb R^d}(0,cR_i),
\]
where \(N_v\) is the convex hull of angular exponents alone. The same containment holds after clearing a common right denominator on the tested rows, since it adds the same support function to both sides of (NT3).

A stronger differential conclusion holds in the proof. On a maximal translation limit of the joint leading-label graph, the differentials of **all** \(f_\alpha\), \(\alpha\in\mathcal O\), on the translation space are positive multiples of one nonzero linear form. The limit and this translation space are defined below. The space projects isomorphically onto all physical directions, by Section 6. The argument needs no reversibility, transition floor or amplitude estimates.

## 2. Simultaneous paths above a valuation threshold

**Lemma NTa.** Assume only (NT1). Fix a root \(x\), a horizontal covector \(\alpha\), a large integer \(l\) and any prescribed sequence of \(N\) letters \(s_1,\ldots,s_N\). There are at least \(c l^m\) paths \(y_0,\ldots,y_N\) starting in the graph ball of radius \(l\) about \(x\), following the letter edges, whose sites are all distinct at each fixed time. Every path satisfies
\[
          f_\alpha(a_{y_j})\ \ge\
            f_\alpha(a_x)-C|\alpha|l+\sum_{i=1}^j\alpha\cdot\xi(s_i)
                          \qquad(0\le j\le N).
                         \tag{NT4}
\]
The same argument works with any allowed initial list independent modulo the portion strictly below a chosen level.

**Proof.** Let \(b_j\) denote the right side of (NT4). The elements with \(f_\alpha<b_j\), together with zero, form a linear subspace \(U_j\), and \(A_{s_j}U_{j-1}\subset U_j\). Take the list \(A_g a_x\) with \(g\) distinct forward products through length \(l\). It is independent modulo \(U_0\), because every nonzero combination is a nonzero Laurent polynomial on those labels times \(a_x\). Choose \(C\ge\max_s|\xi(s)|\). Its image under the successive left multiplications remains independent modulo the respective \(U_j\), by additivity and invertibility.

Expand the initial list in rows in the \(l\)-ball using (NT1). Delete all coefficients of sites violating the threshold at time zero. At every subsequent step multiply the expansion by the scalar matrix of (NT1) and delete sites below the next threshold. The difference from the true expansion lies in \(U_j\) at each step, by induction. Thus the final scalar coefficient matrix still has full row rank equal to the size of the initial list. Take a nonzero maximal minor and expand it through the product of the initial coefficient matrix and the successive thresholded letter matrices by Cauchy–Binet. Some choice of intermediate index sets makes every minor nonzero. In each letter minor one permutation consists of nonzero entries, giving the consecutive matchings of the paths. All matrices in this argument are finite by the jump bound. \(\square\)

In particular the same-site lists need not themselves have distinct leading exponents. The filtration is imposed on the **propagating combinations** before selecting the paths. This is the use of exact finite speed.

## 3. A simultaneous finite family of orders

For the rest of the theorem assume (NT2). Take all nontrivial hyperplanes in horizontal covector space
\[
             \alpha\cdot(\xi(g)-\xi(h))=0,\qquad
                   |g|,|h|\le D,\quad \xi(g)\ne\xi(h).
\]
The complementary open chambers form a finite set \(\mathscr C\). For each chamber \(C\), fix an interior order as above and write \(g_C(y)\in\Gamma\) for the full leading label of \(a_y\) in that order. On the support of any polynomial of radius \(D\) the leading label is constant throughout the chamber, since equal horizontal projections are compared by the same tie break.

For every edge, (NT2) gives
\[
                g_C(z)g_C(y)^{-1}
                         =\operatorname{lead}_C(q)^{-1}
                                      \operatorname{lead}_C(p),
                         \tag{NT5}
\]
of norm at most \(2D\). For \(\alpha\in\overline C\) the horizontal difference realizes \(f_\alpha(a_z)-f_\alpha(a_y)\), by continuity also on the walls. Summing along a path gives, for any pair in the component,
\[
         f_\alpha(a_z)-f_\alpha(a_y)
                 =\alpha\cdot\big(\xi(g_C(z))-\xi(g_C(y))\big)
                              \quad(\alpha\in\overline C).
                         \tag{NT6}
\]
In particular the expressions from two neighboring chambers coincide on their common wall. No bound on a long path between physically close points was used.

Embed the sites of the component into
\[
                        \mathcal G=\mathbb R^m\times
                                      \prod_{C\in\mathscr C} G
\]
by the physical coordinate and the list \(g_C(y)\). Use the maximum of their right-invariant metrics. Every edge has length \(\le L_0=\max(J,2D)\) there. Consider the class of all local limits of these closed sets after right translating an embedded site to the identity and dilating by \(1/R_i\) with \(R_i\to\infty\), using the usual group dilations in every factor. Limits can be defined by local uniform convergence of the distance functions. Properness and a diagonal subsequence give existence. This class is closed under local limits and under taking further such limits centered at points of a limit set, by choosing approximating sites on successively larger compact regions with successively smaller errors. Right translation and dilation are continuous on bounded sets and the original scale denominators can be taken arbitrarily large at each stage.

For each such limit \(E\) we have two uniform properties.

* The label tuples over any physical ball of radius \(r>0\) are covered by a fixed number of product balls of radius \(C_0 r\).
* With \(\sigma=\mathcal H^m|_E\), every ball centered in \(E\) satisfies
\[
                      c_0 r^m\le\sigma(B(z,r))\le C_1 r^m .
                         \tag{NT7}
\]

For the first assertion work separately in each of the finitely many orders. If sites in a physical \(rR_i\)-ball have mutually separated leading values by more than \(C rR_i\), the translates through \(\lfloor rR_i\rfloor\) letters at these sites have mutually distinct leading values, taking one word per different product. Indeed the labels move by at most the word length times the maximum norm of a letter. These translates are independent and belong by (NT1) to a common physical ball of radius \(O(rR_i)\). Their count is at least \(c(rR_i)^m\) per site. Packing therefore bounds the number of such sites. Pass to the limit by approximating finite lists and take the product of the covers. This is the argument of [PV](focus_pivots.md). In particular every physical fiber of \(E\) is finite.

The upper estimate in (NT7) follows by covering the physical ball by small balls and using the first assertion. For the lower estimate, any site has at least \(c(rR_i)^m\) sites within graph distance \(rR_i/(2L_0)\) for large \(i\), by (NT1). All the tuple coordinates stay in the product ball of scaled radius \(r/2\). Normalized counting with mass \(R_i^{-m}\) per such site has a subsequential limit of mass \(\gtrsim r^m\), and the physical projection is bounded by a constant times Lebesgue measure by separation. Hence this mass is dominated by a constant times Hausdorff measure in the product metric. The argument for an approximating center proves the lower estimate.

For \(\alpha\in\overline C\) and \(z\in E\) define
\[
                       F_\alpha(z)=\alpha\cdot\xi(z_C)
\]
where \(z_C\) is its group coordinate in that chamber. Formula (NT6) makes this definition consistent at the walls, since the origin belongs to \(E\). For fixed \(z\) it is continuous and piecewise linear in \(\alpha\).

## 4. The translation space and compressed trajectories

For each limit \(E\) define \(W(E)\) to consist of horizontal vectors \(V\) of the product group such that
\[
                       \exp(tV) E=E\quad\text{for all }t\in\mathbb R .
\]
It is a vector space and its elements pairwise commute. Indeed the commutator of any two such flows is a purely central translation with zero physical part. If it were nonzero, iteration would give an infinite physical fiber. Commuting exponentials then give closure under addition. The same fiber argument shows that projection of \(W(E)\) to the physical component is injective.

Choose \(E\) maximizing \(\dim W(E)\) over the class, and write \(W=W(E)\). Every further translation and blow-up as in Section 3 preserves invariance under \(W\), since recentering is on the right and the vectors are horizontal.

**Lemma NTb.** Suppose \(\Pi\) is a finite measure on uniformly Lipschitz paths \([0,1]\to E\) with time-integrated occupation measure absolutely continuous with respect to \(\sigma\). Then for almost every path at almost every time, its velocity, expressed by right translation to the identity, belongs to \(W\).

**Proof.** Each path \(\gamma\) has, at almost every interior time, a horizontal velocity \(V\) satisfying
\[
             \operatorname{dist}\big(\gamma(t+h),
                            \exp(hV)\gamma(t)\big)=o(|h|).
                         \tag{NT8}
\]
For a group component \((b,v,w)\), the horizontal coordinates are ordinary Lipschitz functions. The central increment
\[
                  w(t+h)-w(t)-b(t)(v(t+h)-v(t))
\]
is \(O(h^2)\) by the right-invariant metric. Hence \(w\) is locally Lipschitz with \(w'=b v'\). At differentiability and Lebesgue points of the horizontal derivatives the displayed increment is
\[
            \int_t^{t+h}(b(u)-b(t))v'(u)\,du
                           =\tfrac12 h^2 b'(t)v'(t)+o(h^2).
\]
These expansions give (NT8) by the norm estimate of CE. The physical component uses ordinary one-variable differentiation.

Suppose velocities at positive distance from \(W\) occur on positive path-time mass. Choose a fixed \(\delta>0\) witnessing this, with distance measured in a Euclidean norm on the horizontal layer. For each small \(\epsilon>0\), compactness of the bounded velocity set and (NT8) give a vector \(V_\epsilon\) at distance at least \(\delta\) from \(W\), an integer \(j\), and a positive-\(\sigma\)-measure subset of \(E\) on which
\[
             \operatorname{dist}(\exp(tV_\epsilon)z,E)
                              \le\epsilon |t|\qquad (|t|\le1/j).
                         \tag{NT9}
\]
Indeed first take a fixed lower bound \(2\delta\) on the velocity distance. Use a finite sufficiently fine net for \(\exp(\pm V)\) on bounded velocities, scale it by homogeneity, and take the countable union over \(j\) of these closed conditions. The positive occupation and absolute continuity give the assertion. One may restrict to a compact subset of positive measure.

At a density point of that subset, every point of \(E\) at distance \(O(r)\) is within \(o(r)\) of the subset by (NT7). Here ball differentiation applies since (NT7) gives doubling. Recenter at the density point and take a blow-up. By approximating every point from the subset, (NT9) passes to the entire blow-up for all real \(t\), with the same \(\epsilon\). This uses continuity of left multiplication on compact sets in the scaled coordinates. Now pass to a local limit of these blow-ups with \(\epsilon\to0\) and \(V_\epsilon\to V_*\). The resulting set is invariant under all \(\exp(tV_*)\), using both signs, and retains \(W\). This contradicts maximality. \(\square\)

## 5. Why every forward covector is active on the same space

For each \(C\) write \(D_C:W\to\mathbb R^{1+d}\) for projection of the horizontal vector to that chamber, and set
\[
                  \lambda_\alpha=\alpha D_C
                                \quad(\alpha\in\overline C).
\]
Evaluating (NT6) on translations in \(W\) gives equality on shared walls. We claim
\[
                     \lambda_\alpha\ne0
                               \qquad(\alpha\in\mathcal O).
                         \tag{NT10}
\]

Fix \(\alpha\in\mathcal O\). Use the sequence converging to the chosen \(E\). At its roots apply Lemma NTa with \(N=\lfloor R_i\rfloor\), a single letter maximizing \(H(\alpha)\) repeated \(N\) times, and \(l=\lfloor\epsilon R_i\rfloor\) for a small fixed \(\epsilon>0\). The starting sites are at graph distance at most \(l\), so their \(f_\alpha\) differ from the root by at most \(C_2|\alpha|l\) by (NT5)–(NT6). The endpoint value minus the starting value is at least
\[
                    N H(\alpha)-(C+C_2)|\alpha|l.
\]
Choose \(\epsilon\) so this gives a lower bound of \(R_i H(\alpha)/2\) for large \(i\).

The paths with mass \(R_i^{-m}\) each have uniformly positive and bounded total mass. Join their consecutive points by short Lipschitz curves in the scaled product group with time steps \(1/N\). The uniform edge bounds give a common speed bound and a common compact region. A weak subsequential limit is a measure \(\Pi\) on Lipschitz paths in \(E\), since the interpolation error from the point sets is \(O(R_i^{-1})\). Every time marginal projects to physical space with bounded Lebesgue density by the simultaneous distinct-site property and separation. Interpolation changes the physical positions by \(O(R_i^{-1})\), which does not affect the bound in the limit. Thus the occupation measure is absolutely continuous with respect to \(\sigma\).

By (NT6) the \(F_\alpha\) increment on every limiting path is at least \(H(\alpha)/2\). By Lemma NTb its derivative is \(\lambda_\alpha(V(t))\) almost everywhere on almost every path, with \(V(t)\in W\). This proves (NT10). The paths may differ with \(\alpha\), while \(E\) and \(W\) were fixed before choosing \(\alpha\).


## 6. Every physical direction occurs in the translation space

There is a second use of (NT1) which forces the physical projection \(W_0\) of \(W\) to be all of \(\mathbb R^m\). It is important to group the many different words by a bounded number of common terminal words before selecting paths.

Fix a compact box \(K\) of positive Haar measure strictly inside the open positive word cone of [CE5](compact_equality.md), with time coordinate in \((1/4,1/2)\). Its scaled lattice points
\[
                   \mathcal B_i=\{g\in\Gamma:\delta_{1/R_i}g\in K\}
\]
number at least \(c_3 R_i^m\) for all large \(i\), where \(c_3\) is fixed before choosing \(\epsilon\). Here Haar volume is ordinary volume in the group coordinates, and dilation multiplies this volume by \(R_i^m\).

For sufficiently small fixed \(\epsilon>0\), cover \(K\) by finitely many left translates \(h_j U_\epsilon\), where \(h_j\) is in the open cone of time less than \(1\), and \(U_\epsilon\) is a relatively compact open subset of that cone with time in \((\epsilon/3,2\epsilon/3)\). Indeed take \(U_\epsilon\) containing the pure time step of size \(\epsilon/2\). For each \(g\in K\), multiplication on the right by the inverse of this step moves \(g\) by a uniformly small amount in the ordinary coordinate topology, keeping it in the cone. Compactness gives the cover. Approximate each \(h_j\) by scaled integer elements \(\delta_{1/R_i} h_{j,i}\). By the strict inequalities and a finite cover margin, all large \(i\) have factorizations
\[
                      g=h_{j,i} u_{g,i}\qquad(g\in\mathcal B_i)
\]
where each \(h_{j,i}\) is a positive product of length \(\le R_i\), and \(u_{g,i}\) a positive product of length \(\le\epsilon R_i\). This uses CE5 on a compact inner part of the open cone for the remainders. Fix one factorization per \(g\), and one terminal word per \(j\).

The list \(A_g a_{x_i}\) for \(g\in\mathcal B_i\) is independent. To expand this list in rows, first expand the short remainders from the root. Thereafter each sublist with common \(j\) uses the same terminal word, with the nonzero scalar twist absorbed into the initial coefficients. Pad these words to a common length \(\lceil R_i\rceil\) by identity steps. Use separate copies of the site space for the finitely many \(j\)'s, evolve by the block diagonal letter matrices, and at the very end add coordinates with the same physical site. The resulting coefficient matrix has full row rank by independence. The same maximal-minor argument as in Lemma NTa gives paths with **distinct final physical sites**, and multiplicity at intermediate times at most the number of groups \(j\). Indeed the final addition matrix has one unit entry per copied site, so its nonzero minors require distinct physical outputs.

As before give each path mass \(R_i^{-m}\) and pass to a weak subsequential limit. For fixed \(\epsilon\) the intermediate multiplicity is a constant, so Lemma NTb applies. Almost every limiting path has physical displacement in \(W_0\), by integrating its physical velocity. The starting positions lie within \(J\epsilon\) of the origin. The terminal physical marginal is thus concentrated in the \(J\epsilon\)-neighborhood of \(W_0\) in a fixed bounded ball. This marginal has mass at least \(c_3\) and density bounded **independently of \(\epsilon\)** by separation and terminal distinctness. If \(W_0\) were proper, the allowed volume would tend to zero as \(\epsilon\downarrow0\). This proves surjectivity.

Thus \(W\) projects isomorphically onto physical space. In particular \(E\) is a finite union of orbits of this same horizontal subgroup, one through each point of the finite physical fiber over zero. Each such orbit projects bijectively onto \(\mathbb R^m\). The proof of surjectivity does not use any special features of valuations beyond the availability of the bounded-speed label lifts, their local covering estimates and the maximal-translation argument.

## 7. Synchronization across the chambers

Since vectors of \(W\) commute, writing \(D_C=(B_C,V_C)\) in time and angular components gives
\[
                      B_C\wedge (V_C)_i=0
                                  \qquad(1\le i\le d).
                         \tag{NT11}
\]
If \(B_C\ne0\), the rank of \(D_C\) is at most one. We must treat chambers with \(B_C=0\) as well, since a commuting angular subspace by itself could have dimension \(d\).

Across a common wall with normal \(n=(n_b,n_v)\), there exists a linear form \(\psi\) on \(W\) such that
\[
                          D_{C'}-D_C=n\otimes\psi .
\]
Indeed their pairings with every covector on the wall agree. If \(n_b\ne0\) and \(B_{C'}=0\), the relation forces
\[
                         D_{C'}=D_C-n\otimes B_C/n_b .
\]
In particular \(\operatorname{rank}D_{C'}\le\operatorname{rank}D_C\) in this case.

Choose an interior covector in any prescribed chamber, making a generic small perturbation there. Hold its angular part fixed and move the time covector down from a sufficiently large positive value to the chosen value. The line avoids all walls with \(n_b=0\) and meets no two distinct walls at once, by avoiding finitely many proper hyperplanes in the angular parameter. The initial chamber has \((1,0)\) in its closure, so \(B_C\ne0\) there by (NT10). At each crossing the new map has rank at most one by (NT11) if its time part is nonzero, and by the preceding update formula otherwise. This proves \(\operatorname{rank}D_C\le1\) throughout.

As \(\alpha\) varies in \(\mathcal O\), the continuous map \(\alpha\mapsto\lambda_\alpha\) therefore takes values in a finite union of lines in \(W^*\) and avoids zero. The open set \(\mathcal O\) is connected since it is a union of open half-spaces all containing \((1,0)\). The image lies in one open ray. Choose \(V\in W\) such that \(\lambda_{(1,0)}(V)>0\). Then
\[
              \min_{|\theta|=1}\lambda_{(0,\theta)}(V)>0
\]
by compactness. At the point \(\exp(V)\in E\), all the corresponding \(F_{(0,\theta)}\) are simultaneously positive by this margin. On a fixed sufficiently small neighborhood in \(E\) they retain half the margin, by the finite number of chamber coordinates. Approximate \(\exp(V)\) by actual sites along the pointed sequence. The graph ball of radius a small fixed multiple of \(R_i\) around each approximant stays in this neighborhood in the scaled coordinates by (NT5) and the physical jump bound. It contains at least \(cR_i^m\) sites by (NT1). Formula (NT6), uniformly for all unit \(\theta\), proves (NT3) with the original roots \(x_i\). This completes Theorem NT. \(\square\)

## 8. A uniform local alternative with no ratio hypothesis

**Corollary NTc.** Fix \(D\ge1\). For every sufficiently large \(R\), on every physical \(R\)-ball about a nonzero row in (NT1), at least one of the following occurs.

1. An adjacent pair \(y,z\) of nonzero rows in the ball has the two lists
\[
                       \{A_g a_y:|g|\le D\},\qquad
                       \{A_g a_z:|g|\le D\}
\]
   jointly independent over the scalar field.
2. There is a site \(x\) in the ball and at least \(c_D R^m\) sites \(y\) in the ball such that
\[
                    f_{(0,\theta)}(a_y)-f_{(0,\theta)}(a_x)
                         \ge c_D R|\theta|\qquad(\theta\in\mathbb R^d).
\]

The constants may depend on the group, \(D\), separation and the jump bound. They do not depend on the particular Laurent coefficients. Only the local equations in the interior of the ball, with the rows at their neighbors available, are needed.

**Proof.** A dependence in the first assertion must use both sites, since the translates of a single nonzero row are independent. Thus failure of the first assertion gives precisely (NT2) in the ball. If there were no uniform statement, take contrary systems with \(R_i\to\infty\), \(c_i\downarrow0\), failing both alternatives with \(c_D=c_i\). Restrict to the nonzero component of the seed in the induced ball. The connected component may have a boundary, but all the estimates at graph distances \(o(R_i)\) from any site physically \(o(R_i)\) from the seed are still valid. Indeed bounded jumps keep every required neighbor inside the ball. Formula (NT6) holds throughout the component by connectedness.

Use in Sections 3–7 the class of pointed limits over this sequence and its subsequences with centers physically \(o(R_i)\) from the original seeds, and scales \(S_i\) satisfying
\[
             S_i\longrightarrow\infty,\qquad
             S_i/R_i\longrightarrow0,\qquad
             c_i(R_i/S_i)^m\longrightarrow0 .
\]
The class is nonempty, for instance with the original centers and
\(S_i=R_i\max\{R_i^{-1/2},c_i^{1/(2m)}\}\). It is closed under the further limits and recenterings used there. In the diagonal selection each fixed blow-up factor or bounded rescaled recentering can be accommodated by taking the index sufficiently far out that all three scale conditions and the center condition still tend to their stated limits. All compact-region estimates use only the interior. The same proof now gives sites with simultaneous valuation gain at least \(c' S_i\) on the angular unit sphere, in number at least \(c' S_i^m\), for some fixed \(c'>0\). These lie inside the tested balls and exceed both requirements with \(c_i\) by the scale conditions. This contradiction proves NTc. \(\square\)

The alternative is intrinsic in the scalar chart. For example, fix a nonzero chart obtained by a left-linear functional on the localization, as in [PV](focus_pivots.md). Independence in the scalar image certifies the same independence in the original module. The angular assertion in any given image is unchanged by multiplying all rows on the right by any common nonzero fraction. In particular this provides a test even for models with arbitrarily broad time and central support.

A one-anchor version of [FC](focus_torus_lower_coordinates.md) on all fixed-size neighborhoods, with uniform coefficient radii, would give (NT2) by taking common left multiples. The bounded number of anchors in FC alone does not imply (NT2). If simultaneous angular expansion is absent on arbitrarily large balls even as the required positive fraction and relative radius are decreased, NTc gives adjacent pairs independent through arbitrarily large monomial radii. Passing to a further pointed enlargement at those edges produces two independent rows over the localized division ring, by clearing the denominators of any claimed finite relation. Neither possibility of NTc has been excluded for a general comparison. Thus the result gives a new structural constraint at \(m=13\) and does not establish the unconditional Euclidean lower bound \(14\).

## 9. Unconditional collapse for every bounded-speed assignment into the group

There is a further consequence of Section 6 that needs no choice of algebraic chart.

**Theorem NTd.** Under (NT1) with the critical physical dimension \(m\), let \(\Phi\) be **any** map from a connected component of nonzero sites into \(G\) that moves by at most a fixed \(L\) on each graph edge. For every fixed \(\eta>0\), uniformly in \(\Phi\) and the center \(x\),
\[
         \sup\{\,|A|: A\subset\Phi(B_R(x)),\
                        \rho(g,h)\ge\eta\text{ for distinct }g,h\in A\,\}
                                  =o(R^m).
                         \tag{NT12}
\]
Here \(B_R(x)\) is a graph ball. The maps can be chosen afresh at each scale. In particular, obtaining a bounded-speed assignment of a positive proportion of distinct integral labels by any system of flags, with the same bounded-speed rule on the rest of the component, would rule out critical dimension.

**Proof.** Use the one-label graph \(y\mapsto(y,\Phi(y))\) in \(\mathbb R^m\times G\). The two geometric properties of Section 3 hold without the valuation argument. Indeed sites in a physical \(r\)-ball having labels mutually farther apart than \(3(1+L)r\) have disjoint graph balls of radius \(\lfloor r\rfloor\). Each such ball has at least \(c r^m\) sites for large \(r\), and all are in a physical ball of radius \((1+J)r\). Packing bounds their number by a constant. This proves the covering bound at every fixed scaled radius in any limit. The lower bound in (NT7) still uses only the uniform graph-ball lower estimate and the Lipschitz property of the tuple. Section 4 and the grouped terminal-word argument of Section 6 therefore apply to any class of these limits closed under the same recenterings and further limits.

Suppose (NT12) fails. Take growing scales and roots witnessing failure, and recenter in both factors as before. Choose one site per separated label in the tested graph ball. Give each chosen pair mass \(R^{-m}\) in scaled coordinates. They lie in a common compact set and have uniformly positive total mass. Take a subsequential limit \(\mu\) on the limiting closed set \(E\). The physical projection is bounded by a constant times Lebesgue measure by separation. Thus \(\mu\le C\sigma\) by the Lipschitz physical projection, where \(\sigma=\mathcal H^m|_E\). Target separation gives
\[
                    \mu\big(\operatorname{pr}_G^{-1} B^G_r(g)\big)
                                     \le C' r^m
                         \tag{NT13}
\]
for every target ball, by packing disjoint balls of radius \(\eta/(3R)\) in the scaled group.

Select a positive-\(\sigma\)-measure set \(A\) where \(d\mu/d\sigma\ge c>0\). Blow up at a \(\sigma\)-density point \(z\) of \(A\). Along scales \(r_i\downarrow0\) take a local limit of the recentered and dilated sets, together with a vague limit \(\mu_*\) of the correspondingly transported measures multiplied by \(r_i^{-m}\). Uniform local upper mass bounds follow from (NT13). The new set \(E_*\) and measure satisfy (NT13) and
\[
                  \mu_*(B(w,r))\ge c_* r^m
                          \qquad(w\in E_*,\ r>0)
                         \tag{NT14}
\]
for a fixed \(c_*>0\). Indeed approximate \(w\) by rescaled points of \(E\). Before rescaling, balls of radius \(r r_i/2\) about those points lie within a fixed multiple of \(r_i\) from \(z\). Their \(\sigma\)-mass is at least \(c_0(r r_i/2)^m\), and the missing part outside \(A\) is \(o(r_i^m)\) by density. Passing to a closed slightly larger ball strictly inside \(B(w,r)\) proves (NT14). For (NT13), use the upper estimate for open sets under vague convergence, obtained by testing compactly supported continuous functions below the open-set indicator. The bound is unaffected by the physical coordinate being unrestricted.

Take the class of pairs obtained by further recenterings at points of the set, dilations, with inverse volume normalization of measures, and local subsequential limits, including its closure. Both bounds persist with the same constants. For the lower bound one may first test closed balls of radius \(r'<r\) around convergent centers and then let \(r'\uparrow r\). The sets are still approximable by the original scaled systems by diagonal choice. Choose a set in this class with maximal horizontal translation dimension. By Sections 4 and 6 it is a finite union of orbits of a commuting horizontal space projecting isomorphically onto \(\mathbb R^m\). Its projection into \(G\) is contained in finitely many right translates of an abelian horizontal subgroup, hence has zero Haar measure. For example in logarithmic coordinates each subgroup is a proper linear subspace, and right translation preserves Haar measure. By (NT13) the measure of this projected set is zero as well, since Haar-null sets admit covers by balls with arbitrarily small sum of \(m\)-th powers of radii. This contradicts (NT14). \(\square\)

The conclusion concerns all bounded-speed single labels, even unrelated to the Laurent basis. A pivot of an entire local **span** may still arise by cancellation without being the value of any individual row. Neither a global Lipschitz assignment of those pivots nor their uniform multiplicity is implied by (NT1) in this argument.
