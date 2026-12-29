# CZ. Every central quotient requires a surviving line

## 1. Strengthening the algebraic obstruction at dimensions 13 and 14

Fix \(d\ge1,\ m=3d+1\). As in [VC](../equivalence_20261227b/focus_torus_currents.md) and [CL](../equivalence_20261227b/compact_sharp_loci.md), use the formal Laurent algebra of the positive heat letters
\[
        A_{b,v,w}=U^b X^w T_v,\qquad
        (b,v,w)(a,p,q)=(b+a,v+p,w+q+a v).
\]
The \(X_i\)'s commute, and \(T_i U T_i^{-1}=e^{-Q(e_i)} X_i U\), \(T_i X_j T_i^{-1}=e^{-2D(e_i,e_j)}X_j\), with \(Q\) the quadratic heat form and \(D\) its polarization. Let \(\mathbb F\) be \(\mathbb C\) or a complex ultrapower with conjugation. On sites of bounded local occupancy in \(\mathbb R^n,\ n\le m+1\), use finite Laurent rows \(u_y\) with the interior equations
\[
       L_\nu u_y=\sum_z P(y,z)D_\nu(z)u_z,\qquad
       L_\nu=T_\nu U,\qquad D_0=1,\quad D_{-\nu}=\overline{D_\nu},
       \qquad \nu=0,\pm e_i.                                     \tag{CZ1}
\]
The kernel is real and reversible with positive masses, bounded jump radius and bounded degree as in VC. Zero rows are allowed. A finite number of scalar components on the formal side can also be used by selecting a component nonzero at a seed.

**Theorem CZ.** Fix a nonzero integer linear form \(\lambda\) on \(\mathbb Z^d\) and a finite integer \(K\). Uniformly over these systems, in a sufficiently large but fixed physical neighborhood of any nonzero seed there is a site where the support of \(u_y\) does **not** satisfy any equation
\[
             (\lambda w)^e+
                     \sum_{j<e} P_j(b,v_1,\ldots,v_d)(\lambda w)^j=0,
       \qquad 1\le e\le K,\quad \deg P_j\le K.                    \tag{CZ2}
\]
The coefficients can vary arbitrarily with site and system. It is enough to have the equations of motion on that neighborhood and the rows on its adjacent boundary. In fact the impossibility occurs already in a bounded window in the **joint coordinates** \((b,v,\lambda w)\) relative to a specified occupied seed, with size allowed to depend on \(K,\lambda\) and the uniform geometry.

Thus even a single projected central direction cannot be described by boundedly many polynomial graphs in **all** time and angular variables. The other \(d-1\) central directions are entirely unrestricted. In the first square four-torus problem the dimension lower bound with this additional description is 15. The [older scalar projection test VC, Section 7](../equivalence_20261227b/focus_torus_currents.md) used only the variables \(b,\lambda v\) as arguments of the coefficients. [CL](../equivalence_20261227b/compact_sharp_loci.md) allowed all \(b,v\) but required a constraint on every central coordinate separately. The new argument retains the algebraic independence contribution of directions which disappear from the projected coordinates. In particular we must use the twist of the heat letters here.

A joint form of the theorem is as follows. Let \(P_0:\mathbb Z^d\to\mathbb Z^s\), \(1\le s\le d\), have rank \(s\). Project the positions to the discrete group
\[
        \Delta=\{(b,v,P_0 w)\},\qquad
        (b,v,z)(a,p,q)=(b+a,v+p,z+q+aP_0v) .
\]
In the uniform algebraic closure of the supports in these coordinates, every component of maximal dimension in the sense of CL must be invariant under all translations along some nonzero integer line of the \(z\)-space. More precisely this applies to the recentered families of ordinary projected labels in expanding physical and group windows defined in Section 2, including every such pointed limit. The line can depend on the component. We do not claim that each component contains the entire center, nor that a polynomial relation can be inferred from a mere cardinality bound on fibers.

## 2. A witness lemma retaining the hidden central coefficients

For \(\theta\) a real linear form nonzero on each nonzero integral vector of \(\mathbb Z^s\), write \(\lambda=\theta P_0\). For any real linear form \(\alpha\) on the angular lattice put
\[
   p(b,v,z)=(b,\lambda v,\theta z+\alpha v)\in G_1 .
\]
This is a homomorphism with possibly nondiscrete image. We identify it with its composition on the full group when needed. Left increments of letters are bounded, and the horizontal limits of the projected letters are \((1,\lambda\nu)\). In the scalar case \(s=1\) we may take \(\theta=1\).

**Lemma CZ1.** For every \(C\) there is a finite radius \(R\) such that for any seed site and any occupied projected position \(h_0\in\Delta\) there, some site within physical radius \(R\) has \(C+1\) occupied positions \(g_i h_0\) with **distinct** \(p(g_i)\) and \(g_i\) in a fixed finite subset of \(\Delta\). We may take the subset to be the image of the full group ball of radius \(R\). Only a bounded enlargement of the physical neighborhood needs to be given. In particular the witness has controlled changes in the whole angular displacement and in every retained central direction, regardless of the hidden central range.

First recall a finite-packet consequence of VC. Replacing \((b,\ell v,\ell w)\) there by \(p=(b,\lambda v,\lambda w+\alpha v)\) does not change the obstruction to globally at most \(C\) packets per site in an infinite pointed system. Indeed in [VC §§2–5](../equivalence_20261227b/focus_torus_currents.md) the following are the uses of the projection.

* Multiplication is by weighted left shifts with the indicated projected action. The time difference \(2j+1\) identifies the layer of a current edge. For words with zero angular displacement the terminal ordered pair is still \((u^{-1}g,ug)\) where \(u=(N,0,\lambda W)\), since the shear vanishes on that word and on the oppositely ordered word. Thus the same \(t^3\) terminal count and the disjoint escape proof hold. At the intermediate layers the two group marks need not be symmetric under an involution of the projected group. The recursions themselves and the terminal identity suffice.
* The mark cover and lower volume bound use the rank of distinct full word translates on a nonzero **finite** packet, bounded increments of the projected letters and escape. These are unchanged.
* The extra vertical increment \(\alpha\nu\) contributes \(O(R)\) in \(O(R)\) steps, hence vanishes under the \(R^2\) rescaling. The limiting motions of the idle and a signed letter with \(\lambda\nu\ne0\) still have nonzero bracket. The quotient by physical translations and short commutator contradiction are unchanged.

This also proves the same conclusion on arbitrarily large finite systems with a uniform packet bound and a nonzero packet at the center.

**Why another argument is needed.** A bound on \(p\)-positions in each fixed \(\Delta\)-window does not bound the total number of \(p\)-positions in the finite systems. Passing to the limit on the \(\Delta\)-positions can leave a vector with infinitely many angular terms in a single \(p\)-packet. Such a vector need not have independent monomial translates. Forgetting the other central coefficients at this point could also lose the \(R^m\) rank needed by VC. The following reduction addresses both problems.

Suppose CZ1 fails along expanding test neighborhoods. Recenter by a common right monomial taking the chosen occupied seed exponent to the identity. This preserves (CZ1). Take the pointed ultralimit of the sites at bounded physical distance, keeping all coefficients in the scalar ultrapower and standard parts only for positions. Physical packing makes each bounded neighborhood finite, and fixed margins allow all local equations. For each ordinary \(\delta=(b,v,z)\in\Delta\) retain the coefficient **vector** of each row at that position, defined as the ultrapower of the full finite central Laurent sums at those \(b,v,P_0 w=z\). No bound on the omitted central exponents is used. The resulting vector space is the direct product over ordinary \(\delta\) of those component ultrapowers. The full twisted monomial group acts by moving the component index by the image of the left label and multiplying each finite representative on the left. This is well-defined and invertible. Each output component uses a single input component. The identities (CZ1) persist exactly. The seed is nonzero.

Each of these new rows has at most \(C\) distinct \(p\)-positions. Otherwise a finite violating list of ordinary \(\Delta\)-labels would have occurred already in the expanding windows. Split by these positions, writing the resulting vectors as \(u_{y,h}\). Each letter takes a packet into a bounded scalar sum of neighboring packets at the correct single projected destination. In particular \(U\) preserves the scalar span with a uniform summand bound on this family.

Every nonzero packet has **no** annihilator in the commutative Laurent ring of \(U,X_1,\ldots,X_d\). Its time is fixed, so distinct heat powers act into different times. At a fixed ordinary angular \(v\), the value of \(\theta z\) is fixed by the packet position. The choice of \(\theta\) gives at most one ordinary \(z\) at that \(v\). Choose an angular coordinate contributing a nonzero component. Multiplication there by a nonzero \(q(X)\) cannot annihilate the component, by the polynomial domain property on the finite representatives. Only finitely many ordinary \(z\)-positions can result from this product, so no mass of this algebraic test escapes into unrecorded positions.

## 3. Localizing the resulting infinite packets

Apply [KF-A](../dimensions_20261227/kernel_freedom.md) to the family of the new \(p\)-packets over all the ordinary sites. The algebraic proof in KF §§2–4 works on an arbitrary left module of the twisted algebra, since it uses only Ore localization, the algebraic relations of \(U,X,T\) and the bounded number of summands expressing \(U\) of a family member. In particular no Hilbert norm or point evaluation is required in that proof. The current product module is a left module since the shifts are defined on all its components. It has bounded branching by physical packing. Absence of a pure annihilator at the nonzero seed packet excludes uniform dependence over the empty shift set. Consequently for every finite radius some packet has independent full monomial translates through that radius.

Take a further pointed enlargement about such packets with radii tending to infinity. A packet in this enlargement has its \(p\)-position in the additive-coordinate ultrapower of \(G_1\), and the exact packet equations persist. Retain only positions of the form \(p(g)h_*\) for ordinary \(g\in\Gamma_d\), where \(h_*\) is the chosen sequence of packet positions. This restriction respects the equations because every left letter is ordinary, with an ordinary inverse. There are at most \(C\) packets per site. For an ordinary test all inclusions and equalities of these packet positions are taken in the ultrapower, without any approximation of real labels. This handles the possible nondiscreteness of \(p(\Delta)\).

To check that VC applies despite the infinite coefficients, the following finite reduction is convenient. The selected packet is free for the full twisted algebra over the new scalar field. Localize this last module over its Ore division ring \(\mathcal D\). The selected packet survives by freeness. Choose a left-linear functional to \(\mathcal D\) taking that packet to the unit, as in KF §7. Use the same functional on **all** the retained packets. Their images still obey the exact relations between individual packets. On any fixed finite physical ball and its immediate boundary, multiply on the right by a common nonzero denominator. This gives finite Laurent polynomials marking the packets \(p(g)h_*\).

Their internal monomials need not respect the marking initially. After right translating \(h_*\) to the marking identity, project the polynomial of each packet marked \(g'\) onto monomials with \(p\)-position \(g'\). The relation remains true by the projected shift rule. To retain a nonzero root, **before projection** choose any surviving monomial of its cleared polynomial and multiply all polynomials on the right by the corresponding inverse. Thus the root contributes its identity term. Summing the projected polynomials at each site now gives a finite Laurent system satisfying (CZ1) with at most \(C\) positions for \(p\), contrary to the sheared VC observation in Section 2. This proves Lemma CZ1. \(\square\)

## 4. The prime argument

Use a sequence of systems on expanding physical balls, each with a nonzero seed and a specified occupied \(\Delta\)-position there. Recenter by a common right monomial and record all **ordinary** projected positions of nonzero coefficients of the site sequences at bounded physical distance. Presence of a position is exact in an ultrapower. No numerical limit of coefficients is used. By the finite test of Lemma CZ1, for every fixed \(C\) and every fixed projection \(p\) of its form, every recorded position has a witness with \(C+1\) distinct \(p\)-positions at bounded relative displacement in \(\Delta\), at one site in a bounded physical neighborhood. These witnesses pass to the limit as their projected relative displacement lists are in finite sets and local occupancy is bounded. Every recorded position also has a successor along each letter, by the coefficient equations. In passing to successors pull back by the invertible monomial shift, so at least one output must be nonzero.

Apply the uniform top-component definition of [CL §2](../equivalence_20261227b/compact_sharp_loci.md) to this recorded family, using one more ultrapower to allow sequences of sites. More explicitly, let \(t\) be the maximal size of a coordinate subset on which monomials of arbitrarily large degree are independent on some row support, allowing different sites for different degrees. The vanishing ideals over the ultrapower on sequences of such supports have components of dimension at most \(t\), and at least one has a dimension-\(t\) prime. The number of these top primes per support is bounded by \(C\). Indeed for each \(t\)-subset of the coordinates invert its nonzero polynomials and use bounded-degree dependences after adjoining each further coordinate. This gives a uniformly finite-dimensional algebra over the corresponding rational function field, as in CL. If a support is partitioned into a uniformly finite list of parts, its prime contains the ideal of at least one part by the product-ideal inclusion.

Let \(\mathfrak p\) be a top prime and \(H\) its stabilizer for left translation by \(\Delta\). Suppose \(H\) contains no nonzero pure central element \((0,0,z)\). Choose \(\theta\) as in Section 2, and let \(\lambda=\theta P_0\). Put
\[
 H_0=\{(0,v,z)\in H:\lambda v=0\}.
\]
On this subgroup \(v\) determines \(z\) uniquely. Since \(P_0v\) is integral, \(\lambda v=0\) implies \(P_0v=0\). The map \(v\mapsto-\theta z\) on its angular lattice is additive, so it is the restriction of a real linear form \(\alpha\) on \(\mathbb R^d\) by taking a lattice basis and extending linearly. Use this \(\alpha\) for \(p\). This kills precisely the troublesome shear on the subgroup of \(H\) over \(b=\lambda v=0\).

For the finite witness set \(B\subset\Delta\) supplied by Lemma CZ1, choose a forward word \(l\) such that \(g l\,\mathfrak p\) are distinct whenever \(g\in B\) have distinct \(p(g)\). To see this take any difference \(k=g_j^{-1}g_i=(b,v,z)\) with \(p(k)\ne1\). The conjugate by \(l=(a,u,z_l)\) is
\[
                    l^{-1}kl=(b,v,z+aP_0v-bP_0u).
\]
If \(b=0,\lambda v=0\), this is \(k\) and it is outside \(H_0\) by construction. Otherwise \(aP_0v-bP_0u\) is a nonzero linear map in the word's horizontal parameters. At most one value of the translated center is allowed in \(H\) over the given \(b,v\). Excluding finitely many proper affine subspaces still leaves an integer point in the open positive word cone \(a>\|u\|_1\), and all such horizontal parameters are realized by forward letters.

For each position \(h\) in the initial support, follow \(l\), then the lemma for \(C+1\) witnesses \(g_i l h\) at the same site. Partition the support according to the witness site in the bounded neighborhood and the list \(g_i\) in \(B\). There are uniformly finitely many parts. One part has ideal contained in \(\mathfrak p\). The ideal of that witness site's full support is then contained in each \(g_i l\,\mathfrak p\) by pulling back its vanishing polynomials on the given part. This gives \(C+1\) distinct top primes at one site, impossible. Hence the stabilizer contains a nonzero integral translation along its retained central space. Iterating the translation and using the polynomial identity in its integer multiple shows invariance under the entire line. This proves the stated assertion for each retained central quotient.

For (CZ2), project to \(s=1\) with \(P_0=\lambda\). A monic relation remains monic after the recentering, with a bounded degree depending only on the original bound because right translation is affine in the label coordinates. Such relations on each expanding window would persist on the ordinary recorded positions and the subsequent top prime. A nonzero central translation cannot preserve a proper prime containing a monic polynomial in that coordinate, since pulling it along multiples of the translation gives a nonzero leading coefficient in the multiple. This contradiction proves CZ. \(\square\)

## 5. Scope

The maximal-dimensional components are those of the family **after** retaining the designated central quotient. The maximal dimension in one projection can be achieved on a different row sequence than in another. Thus the line assertion for every quotient does not entail that every individual component has full central dimension. Formula (CZ2) bounds degree in \(b,v\), and no reduction of arbitrary functions of \(b,v\) to that class has been made.

## 6. Full central saturation when every horizontal fiber has bounded cardinality

**Theorem CZ2.** Suppose in addition that in every row at every fixed \((b,v)\) at most \(B_*\) distinct full central positions occur, for one uniform constant. There need be no bound on the number of different horizontal positions. In the recentered family with \(P_0=I\), every top prime is invariant under **all** translations in the central space. Thus on at least one sequence of individual row supports all pure central monomials of arbitrarily large degree are independent. No condition is imposed on the actual numbers entering the graphs of the central coordinates.

**Proof.** Lemma CZ1 now works with \(P_0=I\) and **any** fixed nonzero integer \(\theta\). Indeed in the component-wise limit the surviving packet at any fixed angular \(v\) has at most \(B_*\) ordinary central positions in all. Multiplication by a nonzero polynomial \(q(X)\) cannot annihilate that finite nonzero sum. This replaces the only use of injectivity of \(\theta\) on the retained center. Everything else including the shear \(\alpha\) is unchanged. When using the lemma at a translated position, the restriction on fiber cardinality persists under common right monomial translations.

Now suppose the subgroup
\[
              Z_H=\{z\in\mathbb Z^d:(0,0,z)\in H\}
\]
of a top prime has rank less than \(d\). Select a nonzero integral \(\theta\) killing it, and take \(\lambda=\theta\). On \(H_0\) as in Section 4, \(\theta z\) is well-defined by \(v\), even if \(z\) is not. Thus take a rational linear form \(\alpha\) satisfying \(\alpha v=-\theta z\) on \(H_0\). For a difference \(k=(b,v,z)\) with \(p(k)\ne1\), the central \(\theta\)-coordinate of \(l^{-1}kl\) is
\[
                          \theta z+a\lambda v-b\lambda u .
\]
Over \((b,v)\), at most one value of this scalar coordinate is allowed in \(H\). When \(b=\lambda v=0\), that value, if it exists, is \(-\alpha v\), and the displayed coordinate differs from it by the assumption \(p(k)\ne1\). In all other cases the forbidden parameters lie on a proper affine subspace. The proof of Section 4 now gives the same contradiction with \(C+1\) distinct translates. So \(Z_H\) has rank \(d\). Invariance under all integer multiples of a real basis then gives invariance under every central translation by polynomial identity. In particular a proper such prime contains no nonzero polynomial solely in the central coordinates. \(\square\)

The same argument works under the weaker condition that, for each fixed integral hyperplane in the central coordinates, the central fibers have uniformly bounded intersections with every translate of that hyperplane. Different bounds are allowed for different fixed hyperplanes. This suffices because a single enlarged \(p\)-packet at fixed \(v\) uses only one such translate.

**Corollary CZ3.** Under the bounded-cardinality hypothesis in CZ2, it is impossible that every occupied row obeys a nontrivial relation
\[
       \sum_{\|\gamma\|_1\le B} P_{\gamma,y}(b,v)w^\gamma=0,
                    \qquad \deg P_{\gamma,y}\le B,
\]
with at least one coefficient nonzero at each occupied horizontal position of that row. Both \(B\) and \(B_*\) are fixed. The assertion still holds for boundedly many alternative relations per site if at each occupied monomial some relation holds with a nonzero coefficient at its horizontal position. This gives a finite-radius obstruction by the expanding test argument of Section 4.

Indeed affine right recentering preserves the hypothesis with a fixed degree increase. Pass to the retained ordinary label family. At each point choose one active coefficient of an applicable equation. This is a finite partition on the index set, and both the equality and the nonvanishing for that selected coefficient hold in the ultrapower. For a top prime choose one contributing part by the finite partition rule, first fixing the equation index and the coefficient index. Passing to the quotient by the top prime, invariance under all central translations forces all coefficients of that equation into the prime. To see this, the polynomial in the new central increment vanishes at every integral increment, hence all its coefficients vanish. Translation by the original \(w\) is invertible on polynomials over the quotient, giving the original coefficients as well.

There is a necessary detail for the selected nonzero coefficient. In the contributing subset it never vanishes. Its vanishing ideal is therefore saturated by that coefficient, since for every polynomial \(f\), if the product vanishes pointwise then \(f\) vanishes pointwise. The selected top prime is a minimal prime over this subset ideal by its maximal dimension. In a radical ideal saturated by an element, no minimal prime can contain that element. Otherwise choose an element in all the other minimal primes but outside this one by a finite product, violating saturation. This gives the required contradiction. The argument also covers coefficients nonzero only on their selected subset and does not treat a union of exceptional algebraic fibers as a single nonzero polynomial.
