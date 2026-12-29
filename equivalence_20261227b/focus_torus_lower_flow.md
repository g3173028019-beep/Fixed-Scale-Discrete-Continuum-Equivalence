# Independent row transport after hiding time and central coordinates

At spatial dimension \(m=3d+1\) there is a restriction on **every simultaneous Laurent representative** of the localized heat rows. On any two-dimensional angular plane, the support of some row has arbitrarily many separated packets even when one allows arbitrary right time factors and arbitrary variation of all coordinates transverse to the plane. On a four-torus the support hidden in a single packet may extend through five independent real coordinates, including two central coordinates and the time. The number of points of a packet has no bound. The proof uses a list of linearly independent vectors that moves through the actual site system at bounded speed and bounded multiplicity.

This is a necessary condition for equality. The argument does not exclude arbitrary Laurent expansions in dimension \(13\).

## 1. A finite-radius statement

We use the group and right-invariant Carnot metric of [CE](compact_equality.md),
\[
    (b,v,w)(b',v',w')=(b+b',v+v',w+w'+b'v),
    \qquad \delta_r(b,v,w)=(rb,rv,r^2w).
\]
The real group is \(G_d\) and the integral group is \(\Gamma_d\). A twisted Laurent polynomial is a finite sum of \(A_g\) with coefficients in a field, and \(A_g A_h=c(g,h)A_{gh}\) with nonzero scalar factors obeying the cocycle law. We use the letters \(s_\nu=(1,\nu,\nu)\) for \(\nu=0,\pm e_i\).

Fix \(2\le q\le d\), let \(L:\mathbb R^d\to\mathbb R^q\) have orthonormal rows and write
\[
       p_L(b,v,w)=(b,Lv,Lw),\qquad
       H=\{(t,0,0):t\in\mathbb R\}\subset G_q .
\]
The projected position of \(g\) is \(p_L(g)H\) in the metric quotient \(G_q/H\) by right multiplication. For a closed subgroup \(H'\subset G_q\), the quotient metric is
\[
       D_{H'}(gH',kH')=\inf_{l\in H'}\rho(g l,k).
       \tag{FL1}
\]
Here \(\rho\) is the right-invariant horizontal distance on \(G_q\). The right action is isometric and proper. The infimum is attained, and balls project onto balls. In particular a quotient ball of radius \(r\) is covered by a bounded number of quotient balls of radius \(r/2\), uniformly in \(H'\), by the same property in \(G_q\). Equality of projected positions means equality of
\[
                         Lv,\qquad L(w-bv).
       \tag{FL2}
\]
In particular the whole right orbit \(g(t,0,0)\) has one position.

**Theorem FL.** Fix separation \(a>0\), jump bound \(J\), dimension \(d\ge2\) and integer \(K\ge1\). There are \(\epsilon>0\) and \(R_0\) with the following property. Let \(R\ge R_0\). On the graph ball of radius \(R\) about \(o\) in an \(a\)-separated set in \(\mathbb R^m\) with jumps of length at most \(J\), suppose Laurent polynomials \(u_y\), with \(u_o\ne0\), obey
\[
           A_{s_\nu} u_y \ \in\
                  \operatorname{span}\{u_z:z\in B_1(y)\}
            \quad(y\in B_{R-1}(o)).
       \tag{FL3}
\]
For every \(L\) as above and every \(g_0\) in the support of \(u_o\), some \(y\in B_R(o)\) has more than \(K\) projected support positions mutually separated by \(\epsilon R\). These positions can all be found in the quotient ball of radius \(C_d R\) about \(p_L(g_0)H\). The constants are uniform over the fields, cocycles and coefficients.

**Application.** In the pointed setting of [PV](focus_pivots.md), the root survives in the localized module by [KF](../dimensions_20261227/kernel_freedom.md). Apply a left-linear functional to the fraction division ring taking the root to \(1\). On each finite ball, multiply all resulting fractions on the right by a common nonzero denominator. This produces (FL3). The theorem applies to every such choice. A second use is to test any proposed finite Laurent presentation directly from its local letter identities, independently of reversibility or compact errors.

The restriction differs from [TG](focus_torus_geometry.md), which counts time after an arbitrary offset depending on \((v,w)\), and from [CL](compact_sharp_loci.md), which obstructs central coordinates satisfying uniformly bounded monic equations. A single exact fiber in (FL2) can contain an arbitrary time line when \(Lv=0\), and full transverse central planes at every fixed time. This also explains why the theorem requires a new argument beyond counting scalar coefficients. The dimension of the projected group need not equal the physical dimension.

## 2. Rescaling a contrary sequence

Suppose the assertion fails for \(R_i\to\infty\), with the projected support positions of each row inside the stated test ball covered by \(K\) balls of radii \(\eta_iR_i\), where \(\eta_i\to0\). Use a maximal separated family to get this covering. Pass to a fixed \(q\) and \(L_i\to L\). Give each site the physical coordinate \((y-o_i)/R_i\). Give each label the quotient coordinate
\[
        \delta_{1/R_i}\big(p_{L_i}(g)p_{L_i}(g_0)^{-1}\big)H_i,
        \qquad H_i=\{(t,0,t a_i):t\in\mathbb R\},
        \qquad a_i=L_i v(g_0)/R_i .
\]
Right translation changes the subgroup by conjugation and the dilation divides distances by \(R_i\). The seed has physical and quotient coordinates equal to the respective origins.

Pass to a subsequence where either \(a_i\to a_*\) or \(|a_i|\to\infty\) with \(a_i/|a_i|\to e\). The limiting subgroup \(H_*\) in these two cases is respectively
\[
      \{(t,0,t a_*):t\in\mathbb R\},\qquad
      \{(0,0,t e):t\in\mathbb R\}.
\]
Every bounded converging sequence of elements of \(H_i\) limits into \(H_*\), and every element of \(H_*\) can be approximated. Thus (FL1) converges uniformly on bounded representative sets to \(D_{H_*}\). Indeed the minimizing group elements for bounded representatives lie in a fixed compact set, giving the lower limit, and approximation of a minimizer gives the upper limit. Compactness gives uniformity. Denote the limiting quotient by \(Q\) and its metric by \(D\).

All passages to limits of quotient points on bounded sets can be made by choosing bounded representatives, projecting those representatives into \(Q\) and using uniform convergence of distances. A different choice of bounded representatives changes these projected points by \(o(1)\) uniformly. The same holds after left multiplication by group elements in a fixed compact set, by continuity and the coset action. Each projected letter moves a point by at most \(B/R_i\), where \(B\ge1\) depends only on \(d\). This follows by comparing representatives before taking the quotient. Take \(C_d=100B\).

Let \(E_i\) consist of all pairs of a physical site and an actual projected support position at that site with rescaled quotient distance \(\le 4B\) from the origin. Keep sites of graph distance \(\le 3R_i/4\) from the seed. Define \(E_i^-\) by using \(2B\) and \(R_i/2\) respectively instead. Pass to simultaneous compact Hausdorff limits
\[
                      E^-\subset E\subset\mathbb R^m\times Q
\]
in the maximum metric.

## 3. Two packing estimates

There are constants \(M,C,c>0\) such that the following assertions hold for all sufficiently small \(r>0\).

1. The quotient positions paired in \(E\) with any physical ball of radius \(r\) lie in at most \(M\) quotient balls of radius \(Cr\).
2. With \(\sigma=\mathcal H^m|_E\) in the maximum metric, one has
\[
                  \sigma(B(z,r))\le C r^m\quad(z\in E),
                  \qquad
                  \sigma(B(z,r))\ge c r^m\quad(z\in E^-).
            \tag{FL4}
\]

The rank calculation in both assertions counts the **full** group of shifts. In a nonzero Laurent polynomial, distinct left translates by monomials are independent. The lexicographic order in \(b,v,w\) is bi-invariant, so the largest exponent of the largest translate cannot cancel. By [CE, Section 2](compact_equality.md), there are at least \(c_d l^m\) distinct positive products of at most \(l\) letters for large \(l\).

For the first assertion, take finitely many pairs over a physical ball of radius \(r\) with quotient positions mutually more than \(40Br\) apart. Approximate simultaneously from \(E_i\), with separation still greater than \(30Br\). Join a pair by a directed edge to each other chosen pair if the row of the first has a position within \(6Br\) of the second's quotient position. Each outgoing degree is at most \(K\), since \(\eta_i<r\) eventually and the tests stay inside the test ball. Discarding at most a factor \(2K+1\) leaves a subset without conflicts, by greedy selection of a vertex of undirected degree at most \(2K\) in each induced graph.

For each retained pair cut out a nonzero portion of its polynomial within quotient radius \(r'\in[Br,2Br]\) of its position, choosing the cut in a gap of width \(4B\theta r\) on each side, where \(\theta=1/(100(K+1))\). Such a gap exists because the positions in this region are covered by \(K\) balls of radii \(o(r)\) for fixed \(r\). For every shift by at most \(l=\lfloor\theta r R_i\rfloor\) letters, restriction to that quotient ball gives precisely the translate of the cut portion. No other retained row contributes there after these shifts. The translates of all retained rows therefore have joint rank at least the number retained times \(c_d l^m\). By (FL3) they lie in the span of rows within a common physical radius \((2+J)rR_i\) before scaling. Separation bounds this rank by \(C(rR_i)^m\), proving the first assertion by maximal separation. Covering small physical balls by still smaller ones and using the bounded covering number gives the upper estimate in (FL4) directly from the Hausdorff definition.

For the lower estimate, take a single pair in \(E^-\) and approximate from \(E_i^-\). The same gap argument at scale \(r/(10(1+B+J))\) shows that at least \(c(rR_i)^m\) distinct sites have a support position within product distance \(r/2\) of that pair. Indeed project the span in (FL3) onto the chosen cut ball. The projected translates are independent and the projected rows span them. The sites and positions belong to \(E_i\) for small \(r\). Give one such pair per site mass \(R_i^{-m}\). A subsequential weak limit has mass at least \(c r^m\) in \(E\cap B(z,r)\) and its physical projection is bounded by a constant times Lebesgue measure, by separation. Its mass is bounded on any product ball by a constant times the radius to power \(m\). This implies the lower Hausdorff bound, by covering the support. The argument at the seed with a fixed sufficiently small scale also shows that rows from graph distance at most \(R_i/8\), after projection onto positions within distance \(B/2\) of the quotient origin, span a space of dimension at least \(c R_i^m\).

## 4. Moving an independent list

For any \(h\) of bounded group norm, left multiplication by \(h\) and by \(h^{-1}\) on any of the scaled quotients have a common modulus of continuity
\[
                       C(t+\sqrt t).
\]
Indeed right-align two representatives at distance \(t\) by (FL1). Conjugating their difference by \(h\) adds to its central coordinate a bounded linear function of its horizontal coordinate, giving the claimed bound by the group norm estimate of CE.

Partition the quotient ball of radius \(B/2\) into cells assigned to nearest centers of a maximal \(\gamma_i\)-separated net, with ties broken arbitrarily. Choose \(\gamma_i\to0\) sufficiently slowly that \(\sqrt{\eta_i}=o(\gamma_i)\). Each cell has diameter at most \(2\gamma_i\). A ball of radius \(\gamma_i\) meets a bounded number of cells, uniformly by quotient doubling. By the last assertion of Section 3 there is an independent list of at least \(c R_i^m\) vectors of the form
\[
                          \mathbf 1_D u_y
\]
with \(D\) one such cell and \(y\) within \(R_i/8\) graph steps of the seed. The operator \(\mathbf 1_D\) retains exactly those coefficients whose scaled quotient positions lie in \(D\). Indeed the vectors span all the projected rows used there.

Fix a letter \(s=s_\nu\). Move each cell at step \(k\) by left multiplication by \(h_{i,k}=\delta_{1/R_i}(p_{L_i}(s^k))\). Through \(0\le k\le R_i/8\) the moving cells remain in the quotient ball of radius \(B\) and have diameter \(o(1)\) uniformly. At every step a row meets only a bounded number of the moving cells. Pull back its \(K\) small support balls by \(h_{i,k}^{-1}\) and use the modulus estimate and the net bound.

Transport the entire independent list, retaining its original cell assignments. At step \(k\) its entries have the form \(\mathbf1_{h_{i,k}D}u_y\). After multiplying on the left by \(A_s\) they are still independent. By projecting (FL3), each multiplied entry is a linear combination of the entries \(\mathbf1_{h_{i,k+1}D}u_z\) at neighboring sites, with precisely the same assigned cell \(D\) before motion. Expand the exterior product of the multiplied list using these expressions. Since it is nonzero, there exists a choice of one neighbor per entry with the resulting list independent. Iterate. The multiplicity of chosen entries at one site is uniformly bounded at every step, since independent entries there must use distinct cells meeting that row.

Give each list entry mass \(R_i^{-m}\). Record the physical trajectory by linear interpolation at time steps \(1/R_i\), and as its initial position in \(Q\) use the projected representative of its initial cell center. Pass to a weak limit on the compact set of \(J\)-Lipschitz physical trajectories on \([0,1/8]\) in a bounded region, paired with these quotient positions. One may extend the last trajectory segment constantly over the final fractional step. Repeat this for every letter with the **same initial list** and a common subsequence.

The resulting finite path measures \(\Pi_\nu\) have paths
\[
               t\longmapsto (x(t),\exp(t X_\nu)\xi)
                           \ \in E^-,
              \qquad X_\nu=(1,L\nu,0)
              \quad\text{in Lie algebra coordinates}.
         \tag{FL5}
\]
Indeed \(s_\nu^k=(k,k\nu,k(k+1)\nu/2)\), so the scaled motion converges uniformly to the stated one-parameter subgroup. The difference between a moving cell center and an actual position of that row tends uniformly to zero. Membership in the compact limit follows first at rational times, then at every time. The initial marginal \(\mu\) is common to all letters and has positive mass. Every time marginal \(\mu_{\nu,t}\) satisfies
\[
                            \mu_{\nu,t}\le C \sigma .
          \tag{FL6}
\]
Indeed at every step there are boundedly many entries per site, so the limiting physical projection is bounded by a constant times Lebesgue measure. The interpolation moves each entry at most \(J/R_i\) from a step position. Projection onto physical space is Lipschitz, giving (FL6) by the Hausdorff bound.

## 5. A commutator at a density point

Fix \(\tau>0\) and a finite \(\tau/2\)-net of velocities in the closed ball of radius \(J\). For each \(\nu\), at \(\mu\)-almost every \(z=(x,\xi)\), some net velocity \(V_\nu\) and integer \(j\ge1\) allow one to continue \(z\) for every \(0\le t\le1/j\) to a point
\[
       (x',\exp(t X_\nu)\xi)\in E^-,
                  \qquad |x'-x-t V_\nu|\le \tau t .
         \tag{FL7}
\]
For fixed \(V_\nu,j\) the set satisfying (FL7) is closed, by compactness. The union over the choices has full measure for the time-integrated path law, by almost everywhere differentiability of the physical paths at interior times. Its complement has zero \(\mu\)-measure as well. Indeed \(\mu_{\nu,t}\to\mu\) weakly as \(t\downarrow0\). By (FL6) and finiteness of \(\sigma\), approximation in \(L^1(\sigma)\) by continuous functions upgrades this convergence to convergence on each Borel set. This is why transport of a single chosen path would be insufficient.

Take a compact subset \(A\subset E^-\) of positive \(\mu\)-measure on which all the choices in (FL7) are fixed for the finitely many letters. There exists \(z\in A\) such that, for every fixed \(C_0<\infty\),
\[
             \sigma(B(z,C_0 r)\setminus A)=o(r^m).
         \tag{FL8}
\]
To see this directly, for any fixed positive threshold cover the points failing the density bound by arbitrarily small balls with complement mass at least that threshold times radius to power \(m\). Select disjoint balls whose fivefold enlargements cover those points. The upper bound (FL4) bounds their total enlarged mass by a constant times the mass of the complement in an arbitrarily thin neighborhood of the compact set \(A\). This tends to zero. Use countably many thresholds and integer \(C_0\), and \(\mu\ll\sigma\). By the lower bound (FL4), every point of \(E^-\) at distance \(O(r)\) from \(z\) is within \(o(r)\) of \(A\), uniformly for each fixed distance factor.

Write \(\xi=gH_*\). For a suitable \(\nu=e_i\), the \(M+1\) motions
\[
       k_\lambda=\exp(\lambda r X_0)
                    \exp(rX_\nu)
                    \exp((1-\lambda)rX_0),
       \qquad \lambda\in\{0,1/M,\ldots,1\},
         \tag{FL9}
\]
send \(\xi\) to points pairwise separated by at least \(c_M r\), with \(c_M>0\) depending only on \(d,M\). To check this, \(gH_*g^{-1}\) is either a central line or consists of \((t,0,t\alpha)\) for some \(\alpha\in\mathbb R^q\). Choose a unit vector \(u\) perpendicular to the central line or to \(\alpha\) respectively. This uses \(q\ge2\). Choose \(\nu=e_i\) with \(|u\cdot L\nu|\ge1/\sqrt d\), by the orthonormal rows of \(L\). With \(h=(t,0,w)\) in that conjugated subgroup one has \(u\cdot w=0\), and
\[
           k_\lambda h k_{\lambda'}^{-1}
           =\big(t,0,(\lambda'-\lambda)r^2 L\nu
                            +w+trL\nu\big).
\]
Either \(|t|\ge r/(2M)\), or the central coordinate has absolute projection onto \(u\) at least \(r^2/(2M\sqrt d)\). The group norm bound proves the asserted quotient separation by (FL1).

Starting at \(z\), implement each of the three segments of (FL9) from right to left by (FL7), moving back to \(A\) by \(o(r)\) between segments using (FL8). The total physical error is at most \(2\tau r+o(r)\) about the common endpoint \(x+r(V_0+V_\nu)\). The quotient errors are \(o(r)\) about the respective endpoints \(k_\lambda\xi\). Indeed multiplying on the left by an element of norm \(O(r)\) converts an error \(t\) into at most \(C(t+\sqrt{rt})\) by the conjugation calculation of Section 4. All intermediate points stay within \(O(r)\) of \(z\). Thus for small \(r\) a physical ball of radius \(3\tau r\) meets \(M+1\) quotient positions at mutual distance at least \(c_M r/2\). Choose \(\tau\) initially with \(6C\tau<c_M/2\), where \(C\) is from Section 3. This contradicts the first packing estimate and proves FL. \(\square\)

The independent-list argument uses no disjointness of physical representatives of different **unprojected** labels. It uses a bounded number of moving cells per site. On an unrestricted polynomial this number can diverge, in which case (FL6) has not been established.
