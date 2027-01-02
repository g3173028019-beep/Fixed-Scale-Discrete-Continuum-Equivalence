# The global action cone and its local Hamiltonian tori

Work on the connected compact analytic cover \(X\) in [PA](phase-growth.md), and put \(d=\dim X\), \(P=T^*X\). Use the canonical form \(\vartheta\) and symplectic form \(\Omega=-d\vartheta\). Write \(E\) for the full \(s\)-dimensional angular space in ambient character units, with the induced Euclidean pairing identifying it with its dual. It is a rational subspace of the space of labelled frequencies. Write \(W\le O(E)\) for the finite ambiguity group in [AX](action-extension.md). Its action preserves the rational character convention. The global polynomial center is precisely \(\mathbb R[E]^W\) evaluated on regular actions \(I\). The invariant quadratic \(J=|I|^2/2\) is positive elliptic by [RA](review-PA.md), and \(H=\langle I,SI\rangle/2\) with constant \(W\)-invariant \(S\) by [AA](action-algebra.md).

The following conclusions concern the actual image, including the singular states. They do not require the twist \(S\) to be invertible.

* There is a proper homogeneous map \(\mu:P\to E/W\). Its lifted image \(C\subset E\) is a finite union of closed full-dimensional rational polyhedral cones. Zero corresponds exactly to the zero section.
* Over the free part of \(E/W\), the finite pullback to \(E\) carries an analytic Hamiltonian torus action with ordinary moment map \(I\). The finite ambiguity acts by torus automorphisms. At an arbitrary lifted value \(b\), a neighborhood of the **entire** fiber carries an analytic compact torus with angular Lie algebra \(\operatorname{Fix}(W_b)\), where \(W_b\) stabilizes \(b\). The original Hamiltonian and **all** central polynomial flows on that fiber are translations in this torus.
* A finite rational hyperplane arrangement suffices for cutting the momentum space into open chambers of regular values, allowing a chamber to be empty of attained values. On the occupied chambers the level sets carry locally free torus actions and have compact symplectic orbifold reductions. The Liouville density in these coordinates is polynomial on each chamber.

The carrier period lattice can be chosen smaller than the true lattice, so that finite kernels are allowed. Nothing here presupposes that every fiber consists of a single orbit or that there is one ordinary torus action across all branches.

## MO1. From a local label to a global map

Take a finite list of homogeneous generators of \(\mathbb R[E]^W\), including \(|I|^2\) and \(\langle I,SI\rangle\), and denote the polynomial map of these generators by \(p:E\to\mathbb R^N\). Their global central extensions on \(P\) give a map \(F:P\to\mathbb R^N\). The image of \(p\) is closed, since the list contains the squared norm. It separates finite orbits by interpolation on the union of two orbits and averaging, so \(E/W\) is homeomorphic to this image.

We justify using the **same** \(W\)-orbit model for the global values, since merely satisfying complex polynomial relations does not imply membership in the real image. Use the reference regular chart in AX. For any linear form \(\ell\) on \(E\), the monic polynomial
\[
                       \prod_{R\in W}(z-\ell(R I))
                                                               \tag{MO1}
\]
has coefficients in the invariant ring. To see that the tuple \(F(w)\) has a real lift, one may use the stronger chart compatibility below. This compatibility will also control periods.

By [AX7](action-extension.md) all regular pieces can be identified with \(E\) by row permutations. Let \(\Pi\) be the group induced on \(E\) by all row permutations preserving this subspace. It contains \(W\). For a \(\Pi\)-invariant polynomial the global central representative agrees with that polynomial of the actions on **every** such chart. This follows from the permutation sum (AX8) after multiplying by the discriminant factors, which are generically nonzero on each piece, and analyticity. The assertion concerns \(\Pi\)-invariants only.

For arbitrary \(W\)-invariant generators consider
\[
            \prod_{R\in\Pi}
                       \sum_{j=1}^N (u_j-p_j(Rx))^2 .
\]
As a polynomial in the \(u_j\) its coefficients are \(\Pi\)-invariants of \(x\). Substitute their global central representatives and set \(u=F\). The result vanishes on the reference open set, hence identically by analyticity. On every regular chart with actions \(x\) there is therefore an \(R\in\Pi\) giving \(F=p(Rx)\). One fixed choice works on a connected chart, by analyticity and finiteness. Change angular labels by this same permutation. All period and character conventions then persist. This proves \(F(P)\subseteq p(E)\) by density and closedness, without any assertion about real roots of arbitrary complexes of invariant equations.

Define \(\mu=p^{-1}F\) with inverse in \(E/W\), and
\[
 C=\{b\in E:p(b)\in F(P)\}.
\]
The squared norm is \(2J\), bounded above and below by positive multiples of \(2H\) on the whole cotangent bundle. This proves properness, the assertion about zero, and compactness on bounded action ranges. Homogeneity holds by the graded identities. The cone \(C\) is \(W\)-invariant, closed, and the closure of its interior. For the last assertion approximate every state on \(P\) by regular states. The latter have submersive action coordinates, so their lifted values are interior. Compactness, passage to a subsequence and adjustment by \(W\) approximate any prescribed lift. The section of \(C\) on the unit sphere is globally subanalytic in finite restricted analytic charts, by projection of the compact analytic relation \(F(w)=p(b)\), \(2J(w)=1\).

## MO2. The free locus and the local groups at every value

Write \(E^\circ=\{b:W_b=1\}\). For rationality and periods use
\[
         \Lambda=2\pi M(E\cap\mathbb Z^k),\qquad T=E/\Lambda ,
\]
where a common positive integer \(M\) clears the finite phase coverings in [SF](sharp-flow.md). This lattice is invariant under \(W\). In these ambient angular coordinates the field of \(\langle v,I\rangle\) translates the generic torus by velocity \(v\); changing the period lattice does not rescale this infinitesimal formula.

For any \(b\in E\), put \(W_b=\{R:Rb=b\}\), \(E_b=\operatorname{Fix}(W_b)\). Choose a sufficiently small open ball \(B_b\) about \(b\) disjoint from its translates by elements outside \(W_b\). On \(\mu^{-1}(B_b/W_b)\) define
\[
                    I_b=P_{E_b} y,\qquad y\in B_b,\qquad
                                  p(y)=F(w).
\]
This is well defined, homogeneous under small positive rescalings and analytic. To verify analyticity, choose a real linear functional \(\ell\) distinguishing the points of the orbit \(W b\). For \(v\in E_b\), use a small positively oriented complex circle around \(\ell(b)\) excluding the other values. After shrinking the ball the integral
\[
           \frac1{2\pi\mathrm i |W_b|}
              \int \sum_{R\in W}
                  \frac{\langle v,Ry\rangle}{z-\ell(Ry)}\,dz
\]
equals \(\langle v,y\rangle\). After taking a common denominator, numerator and denominator separately are invariant polynomials in \(y\) with \(z\)-dependent coefficients. Thus substitution from \(F(w)\) gives analytic functions throughout the neighborhood, including the singular fiber.

In particular at a free value this gives ordinary analytic coordinates for each lift. On
\[
                \widehat P^\circ=\{(w,y):F(w)=p(y),\
                                                 y\in E^\circ\}
\]
the projection to \(P\) is a finite covering of an open subset, with its pulled-back symplectic form and one-form. The map \(I(w,y)=y\) is analytic and proper relative to \(E^\circ\). It need not be a submersion everywhere.

**Periods and completeness.** The commuting Hamiltonian fields of the components of \(I_b\) on the indicated neighborhood preserve every central generator, by the contour formula and centrality, or by checking on the dense regular locus. They are complete because their trajectories stay inside compact fibers. The same holds for \(I\) on \(\widehat P^\circ\). They preserve \(\vartheta\) by degree-one homogeneity and Cartan's formula. At generic states the time-one map for a generator \(\langle v,I_b\rangle\) with \(v\in E_b\cap\Lambda\) is identity. Indeed on the lifted compact phase torus through such a state the action lies over the constant invariant value, and this field is the angular field for \(v\) in the chosen lift. The choice of lift changes \(v\) by at most a lattice-preserving permutation. The compact torus consists of regular states for the full-time-signal definition: amplitudes retain their norms, frequencies their separations and the clearing denominator remains nontrivial along time by translation of all its characters. Consequently this infinitesimal identification integrates for the full period. The same time-one identity holds everywhere by density and continuity.

Since \(E_b\) is rational, these formulas give a local action of the compact torus \(T_b=E_b/(E_b\cap\Lambda)\) over the entire indicated neighborhood. The global free cover similarly has a \(T\)-action; \(R\in W\) acts there by \((w,y)\mapsto(w,Ry)\), normalizing the action by \(v\mapsto Rv\). In particular the free-cover statement applies across singularities of the originally chosen tuple or collisions that do not carry a \(W\)-stabilizer.

**Flows on a singular fiber.** If \(Q\) is any invariant polynomial then \(\nabla Q(b)\in E_b\). At each point of \(\mu^{-1}([b])\),
\[
               d(Q\circ\mu)
                        =d\langle \nabla Q(b), I_b\rangle .       \tag{MO2}
\]
Indeed the Taylor remainder in \(y\) is at most a fixed multiple of \(|y-b|^2\). The latter function is smooth downstairs on this neighborhood since it equals
\[
               2J-2\langle b,I_b\rangle+|b|^2 .
\]
It is nonnegative and vanishes on the fiber, so has zero differential there. The same estimate gives zero derivative for the remainder. This proves (MO2) without differentiating a singular choice of \(y\). Thus on the entire fiber the \(Q\)-flow is the \(T_b\) translation at angular velocity \(\nabla Q(b)\). In particular the velocities for \(J\) and \(H\) are \(b\) and \(Sb\).

Conversely every direction \(v\in E_b\) occurs as \(\nabla Q(b)\). Prescribe value zero and the transported first jets with gradient \(Rv\) at the distinct points \(Rb\). These jets are consistent by the fixed-space condition. Polynomial interpolation at finitely many points followed by averaging gives the invariant polynomial. Therefore the joint trajectories of the entire polynomial center on **any** fiber are exactly the orbits of this compact torus, with the ordinary isotropies of its action. The closure of an individual geodesic there is the image of the subtorus obtained by closing its one-parameter line.

## MO3. A finite rational arrangement captures the attained cone

Consider the free lift first. At any state where \(dI\) has rank less than \(s\), the stabilizer of the torus has positive dimension by the Hamiltonian equation. A positive-dimensional closed subgroup contains a nontrivial circle, so some nonzero lattice vector \(v\) has zero generating field there. Since \(\vartheta(X_{\langle v,I\rangle})=\langle v,I\rangle\), this implies
\[
                         \langle v,I\rangle=0.                   \tag{MO3}
\]
Thus every critical value in \(E^\circ\) lies on one of a countable set of rational linear hyperplanes. Every value outside \(E^\circ\) belongs to one of finitely many proper rational fixed spaces of nonidentity elements of \(W\).

In fact finitely many rational linear hyperplanes cover all these exceptional values. To see this, on the unit sphere in \(E\) the lifted critical-value set on the free part is globally subanalytic. Use the relation \(p(b)=F(w)\), \(2J(w)=1\) with trivial stabilizer of \(b\) and \(\operatorname{rank}dF_w<s\). This last rank equals the rank of \(dI\) there since \(p\) is immersive off the fixed spaces by finite jet interpolation. All sets involved are relatively compact in analytic charts and projection preserves global subanalyticity. Stratify into finitely many connected real analytic manifolds. By Baire, each stratum has an open subset in one of the countably many hyperplanes, hence lies entirely in it by analytic continuation. Add hyperplanes containing the proper fixed spaces and, if needed, an arbitrary rational one through zero. Take the finitely many \(W\)-translates as well. Homogeneity gives the claim on the entire cone.

Each open chamber is either contained in \(C\) or misses it. Indeed the attained part is open by submersivity and relatively closed by properness. As \(C\) is the closure of its interior, it is exactly the union of the closures of the finitely many occupied open chambers. Refining by the translates of a rational coordinate fan, if necessary, one can use pointed cones with rational rays. The same description applies to the set of attainable velocities in all these action labels: it is \(SC\), a finite union of linear images of the cones, without a claim that \(S\) preserves rationality. At unit speed the section in action space uses \(b^\mathsf T S b=1\), and it is compact even if \(S\) has a kernel.

**A refinement on faces.** One can arrange that over every relative open nonzero face \(F_0\) of a finite subdivision of \(C\), a subtorus of dimension \(\dim F_0\) acts locally freely at every point over that face. First refine by rational hyperplanes cutting out each individual fixed space, so the stabilizer type is constant on a relative open face. Put \(L=\operatorname{span}F_0\subseteq E_b\), \(b\in F_0\). Test the rank of \(d(P_L I_b)\) at all points over the face. The critical values lie in countably many proper rational hyperplanes in \(L\) by (MO3) applied to \(T_L\). This test is definable on the unit section without choosing infinitely many neighborhoods: the image of \(dp_b^*\) is \(E_b\) by invariance and the first-jet interpolation following (MO2). For \(v\in L\) choose coefficients \(a\) solving \(dp_b^*a=v\). Then \(d\langle v,I_b\rangle=d(a\cdot F)\) at the tested state by (MO2), with \(a\) held fixed. Thus rank failure is an existential system in finite-dimensional algebraic and analytic variables. Use the same finite stratification argument and subdivide that face by finitely many rational hyperplanes in its span. On its remaining full-dimensional pieces the test now passes. Repeat for the smaller faces, in descending dimension. A common finite rational refinement of the resulting cones preserves all passed tests, since the new Lie algebra directions are subspaces of the old ones. This yields the assertion, without claiming that a singular level is itself smooth.

## MO4. Density and reduction on an open chamber

Fix a lattice basis \(v_1,\ldots,v_s\) of \(\Lambda\). Use real momentum coordinates \(u_i=\langle v_i,I\rangle\) conjugate to angles of period one. On an occupied open chamber \(B\), the lifted level sets are compact smooth manifolds of dimension \(2d-s\). The \(T\) action is locally free. Their quotients are compact symplectic orbifolds of dimension \(2(d-s)\), allowing disconnectedness and retaining any finite ineffective stabilizers. Indeed transverse disks constructed using an averaged Riemannian metric give local quotient charts by the finite stabilizer groups. The null directions of the restricted two-form are exactly the orbit directions by the submersion and moment equations, so the form descends and is nondegenerate on the transverse disks.

Here is a direct volume formula. The proper submersion over \(B\) admits a \(T\)-equivariant product trivialization \(Z_B\times B\). Choose invariant metric horizontal spaces and lift the straight segments from one basepoint. Each segment is compactly contained in the chamber, so its lifts exist by properness, depend smoothly on initial data and are reversible. Choose invariant connection forms \(\alpha_i\) on \(Z_B\) dual to the generating fields for \(v_j\) and vanishing on a fixed invariant complement. Pull them to the product. The forms \(d\alpha_i\) are horizontal by invariance. Write \(\beta=\vartheta-\sum_i u_i\alpha_i\), an invariant horizontal one-form. Then
\[
           \Omega=\sum_i\alpha_i\wedge du_i
                            -\sum_i u_i\,d\alpha_i-d\beta .
\]
Expanding the Liouville volume and integrating along the fibers gives the density in \(du_1\cdots du_s\),
\[
  P_B(u)=
   \int_{Z_B}\alpha_1\wedge\cdots\wedge\alpha_s\wedge
                \frac{(-\sum_i u_i\,d\alpha_i)^{d-s}}{(d-s)!}.
                                                               \tag{MO4}
\]
Use the fiber orientation giving positive density in the original expansion. All terms involving the restriction of \(d\beta\) drop out by Stokes: on integrating by parts a derivative of any \(\alpha_i\) leaves too many horizontal factors for the horizontal dimension \(2(d-s)\). This proves directly that the density is a positive homogeneous polynomial of degree \(d-s\) on that chamber, with one such formula per component if desired.

**Global density and counting consequences.** The omitted walls have zero Liouville mass. Indeed take the product of squared linear equations of all their \(W\)-translates, with repetitions if necessary to make it invariant. Its central representative is analytic and nonzero because the regular action map is submersive somewhere. Its zero set is null. Therefore for any integrable invariant function \(f\) of the momenta the exact integration rule is
\[
     \int_{P}f(\mu(w))\,\frac{\Omega^d}{d!}
        =\frac1{|W|}\sum_B \int_B f(I)\,P_B(u)\,du .             \tag{MO5}
\]
Indeed the pullback on the free part has exactly \(|W|\) sheets. The measure \(du\) uses the lattice coordinates in MO4. The expression is independent of a change of lattice basis. If \(s=d\), each component of the compact level is a single torus orbit, so \(P_B=\sum_j 1/n_j\) with \(n_j\) the orders of the corresponding stabilizers. Moreover each \(n_j\) divides \(M^s\) for the carrier lattice in MO2. To see this take a generic torus in each open component. The covering angle acts on the full list of active characters of the observed tuple. An angle fixing the state fixes all coefficients by uniqueness of the time expansion. Hence the stabilizer lies in \(2\pi(E\cap\mathbb Z^k)/\Lambda\). The trivialization transports its order throughout that component. This gives a finite quantization of the constant densities at full phase dimension.

If a finite isometric quotient of the cover is taken, the formula applies on the cover, with ordinary Riemannian volumes divided by the covering degree for any descending metric. For a \(W\)-invariant symmetric matrix \(A\), the central quadratic \(H_A=\frac12\langle I,AI\rangle\) is elliptic exactly when that quadratic is positive on \(C\setminus\{0\}\), regardless of definiteness on all of \(E\). This is strict positivity on finitely many rational polyhedral cones. When it holds, ordinary Gaussian integration in the cotangent fibers gives
\[
     \operatorname{Vol}(X,g_A)=
      \frac{1}{(2\pi)^{d/2}|W|}
          \sum_B\int_B e^{-\langle I,AI\rangle/2}P_B(u)\,du .   \tag{MO6}
\]
The cone and all the densities are unchanged throughout the elliptic region of the polynomial center. On the unit shell the normalized pushforward of Liouville measure can likewise be read from (MO5) by homogeneous radial integration.

## MO5. Critical fibers and the Lie brackets of a nonnegative central tensor

There is a further restriction at a branch locus. Let \(L\subset E\) be a \(W\)-stable linear subspace and put
\[
                K(w)=\tfrac12 |P_L I|^2
                     =\tfrac12 B_x(p,p),\qquad w=(x,p).
\]
This is a globally analytic positive semidefinite quadratic first integral by AX. The rank of the tensor \(B_x\) on the base need not equal \(\dim L\). Write \(\mathcal D_x=\operatorname{im}(B_x:T_x^*X\to T_xX)\).

**Theorem MO5.** On the zero set of \(K\), the linearization of its Hamiltonian field has square zero. Everywhere on the base,
\[
         [B\eta,B\zeta](x)\in\mathcal D_x                         \tag{MO7}
\]
for arbitrary smooth one-forms \(\eta,\zeta\). In particular on every open set of constant rank the distribution is involutive, and geodesics for the original metric initially perpendicular to it remain perpendicular wherever defined, even across rank changes.

**Vanishing frequencies force nilpotence.** We include the argument for the new Hamiltonian. On regular tori \(K\) translates by \(P_L I\). Every fixed gradient expression \(a\) has finite phase support on a regular chart from the original character labels, with only finitely many possibilities over the regular pieces. Indeed products add supports, and the canonical formula for \(\Gamma\) uses Poisson brackets with \(H\). In local angular coordinates differentiation transverse to the torus changes the coefficients but not the characters. Equivalently the finite time-frequency argument of [SE §6](singular-entropy.md) gives these sums on the generic dense line, hence on its closure. For any fixed finite list of such functions, take the characteristic polynomial of the resulting finitely many \(K\)-frequencies, enlarging the list by all \(W\)-translates. Its coefficients are polynomial functions of \(I\) invariant under \(W\), so extend analytically to all states by AX. The annihilation identities in time hold by density. All roots vanish at every \(w_0\) with \(K=0\). The same recurrence holds for \(a\circ\pi G^\tau\), for any fixed short time \(\tau\) of the original flow, since the two flows commute and the central data are invariant.

Write \(\Psi^t\) for the \(K\)-flow. At \(w_0\) all initial-state derivatives of
\[
                      a(\pi G^\tau\Psi^t w)
\]
are polynomials in \(t\): differentiating the recurrence raises at most its multiplicity at the single root zero. Explicitly the equation for each higher jet has a pure time derivative of fixed order on the left and polynomial forcing by the lower jets. The same holds for every invariant reached finite spectral sum \(h\). To see this, use a nonzero analytic clearing factor \(A\) with \(A,Ah\) in the gradient algebra as in [SE §2](singular-entropy.md). At \(w_0\) the \(K\)-flow is fixed since \(K\ge0\). Every finite jet of \(\Psi^t\) there is entire in complex \(t\) by the triangular variational equations with constant linear part at the equilibrium. Thus the jets of the \(h\)-signal are entire as well, by composition at this fixed state. For every \(n\) the product identity gives these jets through order \(n\) as rational functions of \(t\): if the order of the clearing factor at \(t=0\) as a phase germ is \(m\), multiplication through degree \(n+m\) has full column rank on jets through degree \(n\), by the first nonzero homogeneous term. The order stays \(m\) for real times by invertibility of the flow germ. Solve a nonsingular minor near time zero. The rational answers are entire, hence polynomials.

If the linearization \(N\) had an eigenvector \(v\) of nonzero eigenvalue \(\lambda\) in the complexification, take a small real \(\tau\) such that the projected vector \(z=d(\pi G^\tau)v\) is nonzero. This uses the short two-position chart. At the target choose an invariant reached finite sum \(h\) whose jets below some positive order \(n\) vanish and whose degree-\(n\) derivative on \(z^{\otimes n}\) is nonzero. Indeed the position stabilizer is finite. Multiply the translates of a generic linear form nonzero on the finite orbit of \(z\) to prescribe that homogeneous polynomial. Extend by invariant cutoff and averaging, then match the finite jets exactly by density of invariant spectral sums. The \(n\)-th derivative of the \(h\)-signal on \(v^{\otimes n}\) is a nonzero multiple of \(e^{n\lambda t}\), impossible. This proves nilpotence.

**Square zero and the brackets.** In Darboux coordinates \(N=\mathbb J S\) where \(S\) is the nonnegative Hessian of \(K\) at \(w_0\) and \(\mathbb J\) the skew Poisson matrix. The real skew matrix \(S^{1/2}\mathbb J S^{1/2}\) is nilpotent by the product identity for powers, hence zero. Thus \(S\mathbb J S=0\) and \(N^2=0\). In particular all functions whose differentials belong to the image of \(S\) Poisson commute at that point.

The linear-in-momenta function \(\ell_\eta=p(B\eta)\) is the vertical derivative of \(K\) in direction \(\eta\). At a zero of \(K\), \(d\ell_\eta\) therefore belongs to the image of \(S\), the terms differentiating the vertical direction being killed by \(dK=0\). The Poisson bracket of \(\ell_\eta,\ell_\zeta\) equals, up to sign, \(p([B\eta,B\zeta])\). It vanishes whenever \(p\) annihilates \(\mathcal D_x\), proving (MO7) at every rank. The constant-rank conclusion is Frobenius. Perpendicularity along original geodesics follows by conservation of \(K\) under \(H\).

One also gets a local version at every momentum value \(b\). On the neighborhood of MO2 take
\[
       K_b=J-\langle b,I_b\rangle+|b|^2/2
                              =\tfrac12|y-b|^2 .
\]
At the central fiber its Hamiltonian field has square-zero linearization by the same proof. Here one uses the local recurrence whose frequencies are projections of \(y-b\), symmetrized under \(W_b\). Coefficients are polynomials invariant under \(W_b\), so are analytic on that neighborhood by the contour average of MO2 with the local polynomial in place of the linear numerator. This version is independent of ordinary frequency collisions. For any other central Hamiltonian \(Q\), subtract its constant and its local linear Taylor part in (MO2). The Hessian of that remainder has image contained in the Hessian image of \(K_b\), since its absolute value as a quadratic form is dominated by a constant times that nonnegative Hessian. Thus **all** these residual linearizations at the fiber have pairwise zero products.

## MO6. A rational action line gives periodic intrinsic leaf metrics

Suppose \(L=\mathbb R a\) is a \(W\)-stable rational line with \(|a|=1\) and \(T_0a\in\Lambda\), \(T_0>0\). The flow of \(R=\sqrt{2K}=|\langle a,I\rangle|\) on its positive locus has common period \(T_0\). Indeed on a regular lift in a fixed sign sector the angular speed is \(\pm a\), so this period holds by the angular translation identity. The Hamiltonian is smooth on the positive locus, preserves the original energy and its own value, and is therefore complete there. Continuity establishes periodicity everywhere on that locus.

Assume \(\mathcal D\) has constant positive rank on \(X\). Every connected leaf has a Riemannian metric with cometric given by \(B\) on covectors restricted to the leaf, and all its unit-speed geodesics close at the common period \(T_0\). Indeed in foliated coordinates the quadratic Hamiltonian uses only covectors along the plaques. The transverse positions are constant, and the leaf position and leaf covector satisfy exactly the intrinsic Hamilton equations, independent of transverse momentum. The flow of \(R\) projects to the unit-speed equations. Completeness upstairs gives completeness in the intrinsic leaf: lift initial data by extending the leaf covector, and continue in successive plaque charts on every finite interval. Periodicity upstairs gives the intrinsic period. The diameter of each leaf is at most \(T_0/2\) by Hopf–Rinow and periodicity, so all leaves are compact. In rank at least two their universal covers are compact as well. At a fixed lifted point the endpoint after \(T_0\) of a unit-speed geodesic lies in a discrete deck orbit and is independent of the initial direction by connectedness of the unit sphere. Reversing direction gives the inverse deck element, so its square is the identity. Hence \(2T_0\) is a common period upstairs and the same diameter argument applies.

For a Lie-algebra application, suppose such a central Hamiltonian is itself left-invariant on a compact connected group. In left body coordinates its image is a fixed subspace. Equation (MO7) says that this subspace is a Lie subalgebra, and the common-period argument makes the connected subgroup compact and gives it a left-invariant metric with all geodesics closed. This conclusion uses the rational line, not just nonnegativity of an arbitrary quadratic integral.

## MO7. A subalgebra associated to every angular summand on a compact Lie group

Assume now that \(X=G\) is a compact connected Lie group with an arbitrary left-invariant metric in the full-rank experiment. All polynomial central integrals are left-invariant: the infinitesimal left translations have conserved fiber-linear momenta, and centrality gives commutation with each of them. Work in left body coordinates and write
\[
          K_L(p)=\tfrac12 |P_L I|^2,\qquad
          \mathfrak h_L=\operatorname{im} B_L
\]
for the cometric operator of the preceding section, using an invariant inner product to identify the Lie algebra with its dual. Then \(\mathfrak h_L\) is a Lie subalgebra by (MO7). For orthogonal \(W\)-invariant pieces \(L_i\),
\[
          \mathfrak h_{\oplus L_i}=\sum_i\mathfrak h_{L_i},
           \qquad \mathfrak h_E=\mathfrak g .                   \tag{MO8}
\]
Indeed the corresponding operators are positive semidefinite and add, so their kernels intersect. Ellipticity of \(J\) gives the last assertion.

**Theorem MG.** If \(L\) is also rational, then the connected subgroup \(G_L\) with Lie algebra \(\mathfrak h_L\) is compact, and
\[
                           \operatorname{rank}G_L\le\dim L .
                                                               \tag{MO9}
\]
If \(L\) is a rational line, \(G_L\) is a circle or locally \(SU(2)\). In the latter case its intrinsic metric supplied by \(B_L\) is bi-invariant.

**Compactness.** Denote by \(G_L\) initially the immersed subgroup in its intrinsic Lie group topology. For any \(W\)-invariant homogeneous polynomial \(P\) on \(L\) of degree \(m\), \(P(P_L I)\) is polynomial in body momentum. Its absolute value is bounded by a constant times \(K_L^{m/2}\) on all states. Hence it is constant on every affine translate of \(\ker B_L\), since there it is a bounded polynomial. The finite group invariant polynomials distinguish the finite orbits in \(L\). Thus on any regular chart each local vector \(P_L I\) is constant along small body-momentum segments parallel to \(\ker B_L\). It follows that the position projection of the generator of each action direction in \(L\) lies in the left translate of \(\mathfrak h_L\), by the canonical momentum derivative formula.

On a generic torus, the angular subtorus \(L/(L\cap\Lambda)\) therefore projects into one left coset of \(G_L\), and into a compact set even for the intrinsic topology on that coset. Indeed from a fixed starting point integrate along angular paths. Their projected logarithmic derivatives lie in \(\mathfrak h_L\), so their solutions lift to \(G_L\) by the Lie group equation. The endpoint in the immersed subgroup is independent of the chosen path since the subgroup inclusion is injective. Local paths varying smoothly with the endpoint show the lift is continuous, and the angular subtorus is compact. In particular the \(K_L\)-geodesic from that starting state is precompact intrinsically. As in MO6, \(B_L\) gives an ordinary left-invariant intrinsic Riemannian cometric there. Its initial covectors are restrictions of ambient covectors, and generic initial states are dense.

If the connected group with this compact-type Lie algebra were noncompact, it would admit a nonzero real additive character. Indeed its universal cover is the product of a compact simply connected semisimple group and a vector group. The projected discrete central kernel in the vector group is discrete since the first factor is compact. Its span must be proper in the noncompact case, so take any nonzero linear functional annihilating it. Denote this character's differential by \(\ell\). Along a geodesic of the left-invariant metric, the central part of its body momentum and its energy are conserved. Minimize the positive kinetic quadratic at the fixed central momentum of \(\ell\), which is \(\ell\) itself since \(\ell\) kills brackets. The minimizer \(p_0\) has \(B_L p_0\) central, and \(\ell(B_Lp_0)=p_0(B_Lp_0)>0\). For initial momenta close to \(p_0\), conservation and strict convexity keep their body momenta uniformly close to \(p_0\) for all time. The character therefore increases at a rate bounded below by a positive constant. Such geodesics cannot be precompact. This open condition contradicts the preceding density, proving compactness.

**Rank.** Every \(K_L\)-geodesic upstairs has orbit closure contained in a torus orbit of dimension at most \(\dim L\). Indeed at a value \(b\), the velocity \(P_L b\) lies in the rational subspace \(L\cap E_b\), so this follows from (MO2), even for nongeneric states. By projecting to the group this bounds the dimension of the position closures for **every** intrinsic \(G_L\)-geodesic. Here any intrinsic initial covector can be extended upstairs, and compactness makes the subgroup embedded.

Take an invariant Euclidean identification on \(\mathfrak h_L\), write \(B\) for the positive intrinsic cometric, and let \(\mathfrak t\) be a maximal torus Lie algebra there. On \(\mathfrak t\) consider
\[
          f(q)=\max_{g\in G_L}\tfrac12\langle\operatorname{Ad}_g q,
                                                  B\operatorname{Ad}_g q\rangle .
\]
It is strongly convex, since the quadratics have a common positive lower bound. At a regular \(q\) a maximizer \(p=\operatorname{Ad}_g q\) obeys \([p,Bp]=0\) by differentiation. Consequently the group geodesic is a one-parameter subgroup and \(u=\operatorname{Ad}_{g^{-1}}Bp\) lies in \(\mathfrak t\). Its one-parameter subgroup has closure dimension at most \(\dim L\). Therefore \(u\) lies in the countable union of rational subspaces of \(\mathfrak t\) of dimension at most \(\dim L\).

The vector \(u\) is the gradient of a maximizing quadratic on \(\mathfrak t\), hence a subgradient of \(f\). Any two choices at \(q,q'\) satisfy
\[
            (u-u')\cdot(q-q')\ \ge\ c|q-q'|^2
\]
by adding the two strong supporting inequalities. Thus the inverse sending chosen vectors to \(q\) is Lipschitz. Its image contains the entire open regular set in \(\mathfrak t\), proving (MO9) by Hausdorff dimension. No differentiability of the maximum is required.

For a rational line the intrinsic group is nontrivial by the open action image and has rank one, hence is a circle or a finite quotient of \(SU(2)\). In the latter case the triaxial top fails periodicity. For example its nonconstant hyperbolic-tangent trajectory is given in [CG](review-triaxial.md). In the remaining axial case the body momentum of a unit-speed geodesic precesses at a rate proportional to its axial component times the difference of the two cometric eigenvalues. If that difference is nonzero, these rates fill an interval as initial unit momenta vary. This contradicts the common period in MO6, which would put the rates in a fixed discrete lattice. Thus the metric is bi-invariant.

## MO8. Sign ambiguity forces rank-one simple factors

**Corollary MG8.** For a compact connected Lie group in this experiment, if the ambiguity group \(W\) has exponent at most two, the group is finitely covered by \(SU(2)^p\times\mathbb T^q\). Its metric is therefore one of the nested systems of [CP](couplings.md). In particular every compact simple factor of rank at least two requires a noninvolutive element of \(W\).

Indeed finite groups of exponent at most two are abelian. Their rational representation on \(E\) decomposes orthogonally into rational one-dimensional common sign lines, using rational orthogonalization within each sign space. By MG their associated subalgebras have dimensions at most three, and by (MO8) every partial sum is a subalgebra. Project to a fixed simple ideal of the original compact algebra. Just before the projected sums first fill this ideal there is a proper subalgebra of codimension \(c\le3\). In a compact simple algebra such a subalgebra acts faithfully on its orthogonal complement: the kernel is an ideal of the subalgebra and commutes with the complement, so is an ideal of the whole simple algebra. Thus the ideal's ambient simple dimension is at most \(c(c-1)/2+c\le6\). Only \(\mathfrak{su}(2)\) is possible, proving the claim.

The same argument gives a size constraint without any sign hypothesis. Decompose \(E\) into irreducible rational orthogonal summands of dimensions at most \(r\). By MG every summand generates a compact subalgebra of rank at most \(r\). If \(D(r)\) denotes the maximum dimension among compact Lie algebras of rank at most \(r\), then (MO8) implies that every simple ideal has a proper subalgebra of codimension at most \(D(r)\). This is a restriction on the group representation of the **action ambiguity**, independent of matrix multiplicities in any selected Laplace band.

## MO9. Relative equilibria have finitely many quadratic energy formulas

There is an arithmetic consequence on a compact connected Lie group \(G\), including metrics with no assumed right torus symmetry. Identify momenta with the Lie algebra by an invariant inner product, and fix a maximal torus with Lie algebra \(\mathfrak t\). Use radian coordinates on both tori as in the [normalization check](review-monodromy.md). For a basis \(v_i\) of the period lattice \(\ker(\exp|_{\mathfrak t})\), use \(v_i/(2\pi)\) as the Cartan basis and the dual components \(q_i=\langle q,v_i\rangle/(2\pi)\) for a momentum \(q\). The angular space \(E\) uses the original character coordinates. With these conventions all rationality statements for \(S\) use the rational Euclidean structure on \(E\) inherited from the ambient character list.

Take the polynomial central Hamiltonian
\[
      H_S=\tfrac12\langle I,SI\rangle
                  =\tfrac12\langle p,A_S p\rangle,
\]
where \(S\) is symmetric and commutes with \(W\); it may be singular or indefinite. The tensor \(A_S\) is left-invariant as above. On the adjoint orbit of \(q\), call a critical point \(p\) of this quadratic a relative equilibrium. Equivalently \([p,A_Sp]=0\), so its trajectory from the identity is the one-parameter subgroup with generator \(A_Sp\).

**Theorem ME.** The critical energies on these orbits, including all maxima and minima, belong to a fixed finite list
\[
                            \tfrac12 q^\mathsf T C_j q
\]
of quadratic expressions in the normalized dual coordinates. The matrices have entries in the field generated over \(\mathbb Q\) by the entries of \(S\) in rational angular coordinates. In particular when \(S\) is rational all the expressions are rational, including for the elliptic integral \(J\). If \(S\) is positive definite on all of \(E\), there is also a finite list of linear velocity formulas: simultaneously conjugating \(p,A_Sp\) to \(q,u\) in the chosen Cartan gives \(u=C_j q\) in dual and primal coordinates. The positive-definite conclusion on velocities uses a stronger hypothesis than positivity on the attained cone.

**Proof.** Choose \(b\) above the moment value at the identity and body covector \(p\). Let \(V\subset E\) be the smallest rational subspace containing \(Sb\). It lies in \(E_b\) since the latter is rational. The associated compact torus \(V/(V\cap\Lambda)\) is the closure of the velocity line in \(T_b\). Its orbit map through this state has constant body covector \(p\), by continuity from the line. Its group position projection is a continuous homomorphism into \(G\), since on a dense one-parameter subgroup the map is \(t\mapsto\exp(t A_Sp)\). Simultaneously conjugate the momentum and velocity to \(q,u\) in the chosen Cartan. The whole torus image is then in that Cartan torus by closedness. Write \(Q:V\to\mathfrak t\) for the differential of this conjugated homomorphism. It sends the period lattice into the period lattice. In particular the pairs \(V,Q\) range over only a countable set.

The canonical one-form on every generator and the velocity identity give three linear conditions:
\[
               Sb\in V,\qquad P_V b=Q^* q,\qquad
                         u=Q Sb .                              \tag{MO10}
\]
Here \(Q^*\) uses the angle Euclidean structure and the dual pairing with \(q\). In fact for \(v\in V\), the one-form on that generator is both \(\langle v,b\rangle\) by the local moment and \(q(Qv)\) by the body coordinates. These identities hold also for singular or zero velocities.

For fixed \(V,Q\) the first two equations are a linear system for \(b\) over the stated field. Select a linear solution in \(q\) on the solvable subspace by elimination and extend linearly to all \(q\) over that field. Its energy is independent of the solution: a difference \(d\) satisfies \(d\perp V,\ Sd\in V\), so both cross and quadratic contributions vanish. This gives one quadratic expression for every pair. If \(S>0\) the solution is unique and the velocity is
\[
               u=Q\big(P_V S^{-1}|_V\big)^{-1}Q^*q .
\]
This applies also with \(V=0\) in the unique zero-dimensional sense.

To pass from countably many formulas to finitely many, restrict \(q\) to the unit sphere in its Cartan. The set of all pairs of \(q\) and critical energy is compact subanalytic, by projection from the compact adjoint group with the analytic critical equation. Likewise for the simultaneous velocity pairs, now imposing \(\operatorname{Ad}_{g^{-1}} A_S\operatorname{Ad}_g q=u\in\mathfrak t\). Each of finitely many connected real analytic strata is covered by countably many closed polynomial graphs. One graph contains a relatively open subset by Baire and hence the entire stratum by analyticity. Homogeneity removes the normalization. This proves ME.

For example, if the cometric has a maximal-torus symmetry and is scalar on each root plane, a pure momentum in a root plane is a relative equilibrium. Its Cartan conjugate lies on the corresponding coroot direction. Thus ME constrains the normalized energy at all such points whenever the **action** matrix is rational. The result also applies to relative equilibria of cometrics with no fixed root-plane decomposition.

## Scope

The finite group in this note is the ambiguity group of the polynomial center, with action and period conventions from AX and RA. It need not be the topological monodromy of a connected covering. The full torus lives on the labelled free locus. At other fibers the compact actions established here use stabilizer-fixed directions. These results provide a polyhedral description of the actual image, a volume formula and orbifold reductions at regular values. They give no global convexity assertion or smooth torus-bundle description of all singular levels.
