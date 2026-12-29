# AGH. The locally homogeneous classification and left-invariant central couplings

**Verdict.** [GH](geo_final.md) passes for the two specified time regimes. The classification in dimensions three and four uses local homogeneity of the source and global homogeneity only of its universal Riemannian cover. It includes nonsymmetric \(SU(2)\times\mathbb R\) metrics, compact quotients with nontrivial finite kernels, orientation reversals and irrational monodromy. Sections 1–4 give the checks. Sections 5–7 extend the result to arbitrary compact Lie factors in a rigidity lemma and give an exact classification on \(SU(2)\times\mathbb R^b\) for every \(b\). In this family a new obstruction for \(b\ge2\) is invisible to the reduced saddle test. Sections 8–9 also classify a family on two three-spheres, including arbitrary finite Riemannian quotients.

## 1. Coverage of the low-dimensional list

A closed locally homogeneous smooth metric has a complete simply connected homogeneous universal cover. Indeed its lifted local-isometry pseudogroup is transitive, since any local isometry downstairs can be lifted on a sufficiently small evenly covered neighborhood between specified sheets. The global conclusion follows from [the Singer criterion, Theorem 2.3, p. 947](https://annals.math.princeton.edu/wp-content/uploads/annals-v164-n3-p05.pdf#page=7). No global isometry of the original quotient is required.

I checked the tables of [Isenberg, Jackson and Lu, Section 1.1](https://arxiv.org/pdf/math/0502170#page=3) as geometric covering lists, not as lists of restricted Ricci-flow initial conditions. The distinction matters because diagonal preservation in their dynamical problem is more restrictive than simply prescribing the local metric here. To check completeness independently of the particular minimal-action notation, use also the following reduction.

* In dimension three, the simply connected homogeneous classification leaves \(S^2\times\mathbb R\) with a round first factor and the simply connected metric Lie groups. Among the latter the noncontractible case is \(SU(2)\). See the [three-dimensional classification summary](https://www.ias.edu/sites/default/files/video/TalkISAConference2018-2.pdf#page=4) and the first table of the paper just cited.
* In dimension four, the result of Bérard-Bergery as stated in [Homogeneous generalized Einstein manifolds in dimension four](https://onlinelibrary.wiley.com/doi/full/10.1002/mma.7698) reduces the problem to the symmetric and left-invariant alternatives. The latter includes every simply connected solvable Lie group with left-invariant metric, not just an abelian product or a diagonal subfamily. A simply connected solvable Lie group is contractible. One can see this inductively by integrating a nonzero Lie algebra character from the abelianization to an onto homomorphism to \(\mathbb R\), splitting by a one-parameter subgroup and using the connected simply connected kernel. In dimension four a nonsolvable Lie algebra has three-dimensional simple Levi factor and a one-dimensional radical. The action of the simple factor on the radical is trivial, so the algebra is a direct sum. The two group possibilities are \(SU(2)\times\mathbb R\) and \(\widetilde{SL}(2,\mathbb R)\times\mathbb R\). The latter is contractible by lifting the circle in the triangular-orthogonal decomposition. There is no assumption that an invariant metric is an orthogonal sum on these ideals.
* In the symmetric case simply connected Riemannian products split into irreducible symmetric factors and Euclidean space. The irreducible positive-dimensional compact-type possibilities through dimension four are the round spheres and \(\mathbb{CP}^2\) with its Fubini–Study metric, all up to scale. The four-dimensional irreducible list is also given in [the low-dimensional weakly symmetric classification](https://citeseerx.ist.psu.edu/document?doi=df26946abc81cabf04248e8b161123d3fe33d989&repid=rep1&type=pdf#page=6). Noncompact irreducible symmetric factors here are contractible. The only noncontractible four-dimensional product still involving one of these has type \(S^2\times\mathbb H^2\). This verifies that no additional metric on the compact symmetric factors or their products needs a separate case.

The aspherical obstruction [AT](lead_lifts.md) is used on the compact base when the universal cover is contractible. It applies under the specified full differential rank at one point, even for tuples with singularities elsewhere. Thus any nonflat contractible case is excluded regardless of its Lie-group presentation. For a flat cover the [Fourier construction](../dimensions_20261227/duality_max.md) applies. The product \(S^2\times\mathbb H^2\) is excluded directly by the two synchronized asymptotic geodesics with constant sphere point and vertical hyperbolic lines of equal exponential height. None of these reductions assumes a homogeneous quotient.

## 2. The synchronized asymptotic obstruction

For each \(h\) in the gradient algebra of the original observation tuple, its lift to a Riemannian cover is uniformly continuous, since its global gradient bound is the one on the compact source. Two synchronized asymptotic geodesics on the cover give a difference of finite trigonometric sums tending to zero by [V](lead_valence.md). The mean against each individual frequency over \([0,T]\) tends to the coefficient at that frequency and also to zero. Thus all these differences vanish identically.

Choose one evenly covered ball of the rank-\(d\) patch small enough that a tuple of \(d\) lifted gradient expressions is injective on that ball. If the cover is homogeneous, fix **one** sufficiently late time \(T\) and one isometry carrying the first trajectory's point at \(T\) to the ball center. Apply that same isometry to both entire geodesics. The distance still tends to zero and the resulting geodesics still project to geodesics downstairs. The preceding argument therefore gives equality of the observed signals along these transformed geodesics, without requiring that the isometry descend or preserve the observation tuple. Both transformed curves lie in the injective ball on a neighborhood of \(T\), so they agree there. Their positions and velocities agree and hence they are identical. This checks the global-symmetry issue in the obstruction.

## 3. Body equations, saddle and coordinate change

Use the bracket \(2p\times q\) on the round \(SU(2)\) Lie algebra and identify its dual using that Euclidean frame. In the left-trivialized first variation, integration by parts and \(p\cdot(U\times w)=w\cdot(p\times U)\) give
\[
                 \dot p=2p\times(Ap+\nu v),\qquad\dot\nu=0.
\]
The length of \(p\) is conserved. The extra central component of the group velocity \(v^\top p+c\nu\) is included when reconstructing a geodesic. At \(\nu=0\) and a middle eigenvector for three distinct eigenvalues of \(A\), the constrained Hessian has the two opposite signed eigenvalue differences. For a repeated pair, \(A=aI+\delta e_3e_3^\top\) with \(\delta\ne0\), and \(v=(b,0,f)\) with \(b>0\), the perturbed equator calculation gives the second derivatives
\[
           \delta-\nu b(1-z^2)^{-3/2},\qquad
                       -\nu b\sqrt{1-z^2},
\]
at the critical point of azimuth zero. The mixed term is zero. The height equation has a smooth solution \(z(\nu)\to0\) since its derivative at the origin is \(\delta\). The determinant is negative for sufficiently small \(\nu\) of the sign of \(\delta\), whether the axial coefficient is positive or negative. The two-dimensional Hamiltonian saddle indeed has a branch approaching it exponentially, by the local \(ab\) form and its nonzero area density. Conservation and smoothness on the compact momentum sphere extend the solution to all times.

Let \(g^{-1}\dot g=U(t)\) for that nonconstant trajectory and let \(U_0\) be the limiting body velocity. The left velocity of \(g(t)\exp(-tU_0)\) is \(\operatorname{Ad}_{\exp(tU_0)}(U(t)-U_0)\). The product bi-invariant metric preserves its norm. Integrability gives a finite limit \(g_\infty\), and right translation back by \(\exp(tU_0)\) proves synchronization in the product bi-invariant distance. The actual metric and this distance are uniformly comparable by left invariance. The limiting subgroup orbit is an actual geodesic since the limiting momentum is stationary. The two geodesics are distinct since the Legendre transform is invertible. This verifies the use of the asymptotic obstruction also with a mixed central coordinate.

In the remaining cases \(A'=A-vv^\top/c\) is positive definite with axial symmetry, and is invariant under the adjoint rotations generated by \(v/c\). The map \((q,t)\mapsto(q\exp(tv/c),t)\) pushes its product cometric \(A'\oplus c\) to the given one. On the group slices one obtains \(A'\), and the image of the central field contributes \(c(v/c,1)(v/c,1)^\top\). These sum exactly to (GH1), with the indicated sign. The coordinate change need not respect the original deck group. It conjugates that group to deck isometries of the product, and the upper construction treats arbitrary such groups.

## 4. Finite covers and the twisted spectral basis

For a product \(B\times\mathbb R^b\) here \(B\) is a compact simply connected Riemannian factor. Every parallel field on \(B\) has a closed dual one-form and hence an exact one. On the compact factor the potential has an extremum, so such a parallel field is zero. Thus the parallel subspace of the product singles out the Euclidean directions intrinsically, and each isometry preserves their orthogonal complement. Its two coordinate components are therefore independent of the opposite variables. The isometry group is the product with the Euclidean isometry group. This does not exclude permutations of equal compact factors inside \(B\).

For \(b>0\), projecting the discrete cocompact deck group to the Euclidean factor gives a discrete cocompact group with finite kernel. Proper discontinuity excludes infinitely many elements carrying a fixed point into any compact set, and the compact factor places no restriction on the image of that coordinate. The translation reduction of [SA](audit_surface.md) applies. In detail, use the translation lattice of finite index given by the first Bieberbach theorem. The subgroup above it centralizing the finite kernel has finite index since the kernel has only finitely many automorphisms. Commutators there belong to the original kernel and are central within the subgroup. If its kernel is smaller, only that smaller central kernel is needed. Take lifts of a lattice basis in its translation image. Raising them to a common multiple of the orders in the original kernel makes them commute by the class-two commutator identity. The generated subgroup has trivial intersection with the kernel by independence of the translation vectors, and finite index. One can pass to further powers to ensure the rotational parts lie in their identity components, since a compact Lie group has finitely many components. This proves the reduction also with orientation reversals. For \(b=1\) just taking a high enough power of a lift of a positive translation generator suffices. For \(b=0\) the entire deck group is finite, so the universal cover itself supplies a finite covering.

For a nonround Berger \(S^3\), in a frame with vertical length \(s\) relative to unit horizontals, the cyclic bracket constants are \(2/s,2/s,2s\). The formula \((a_i^2-(a_j-a_k)^2)/2\) gives Ricci entries \(4-2s^2,4-2s^2,2s^2\). The axial eigenline is distinguished for \(s\ne1\). Hence the compact connected isometry group has dimension at most \(3+1\) by faithful isotropy action, and the usual connected subgroup \(U(2)\) realizes equality. Commuting unitary matrices are simultaneously diagonalizable. On the round three-sphere the identity component is \(SO(4)\). A single element has the two-plane normal form. For several commuting elements, over \(\mathbb C\) simultaneous diagonalization pairs nonreal characters with their conjugates to give real rotation planes. Common real characters are signs, made trivial by squaring. The remaining fixed real subspace has even dimension and can also be paired into planes. Thus in either case, after a finite covering, all twists are diagonal in two complex coordinates. For \(S^2\) one fixed rotation axis on each factor follows in the same way, with an extra fixed line and possible squaring of half-turns. Infinite-order rotations need not become trivial and have not been assumed to do so.

For a Berger factor, the weight \((u,v)\) at harmonic degree \(l\) has complex multiplicity one exactly when \(l-|u|-|v|\) is a nonnegative even integer. Indeed monomials of these two weights factor by the minimal monomial in the variables and their conjugates. The remaining homogeneous polynomials in the two squared radii have dimension \(1+(l-|u|-|v|)/2\). Harmonic decomposition subtracts the corresponding dimension at \(l-2\), with zero understood below the threshold. Haar probability is unchanged by the constant vertical length scaling. Thus the Berger cometric, a round scalar part plus the square of the Hopf generator times the axial correction, has energies \(a l(l+2)+\delta(u+v)^2\). Since \(|u+v|\le l\) and \(a,a+\delta>0\), the two-sided quadratic comparison in \(1+l\) is valid for every permitted vertical length.

Choose coordinates on the Euclidean factor so that the translations are the standard integer lattice, retaining a constant positive definite metric there. With rotation angles given in turns by the columns of a real \(2\times b\) matrix \(D\), the complex basis on the finite cover is
\[
            Y_{l,u,v}(q)\exp\big(2\pi i
                         (j-D^\top (u,v)^\top)\cdot t\big),
                           \qquad j\in\mathbb Z^b.
\]
The opposite angular sign in the exponential cancels the character under a lattice shift. The product volume on the fundamental strip, first expanding in spherical harmonics and then using a translated Euclidean Fourier basis on each coefficient, gives completeness. The additional energy is the squared dual-metric norm of \(2\pi(j-D^\top(u,v)^\top)\). Although this can be small at irrational twists, the **sum** of the energies plus one is comparable to \((1+l+|j|)^2\), by \(|u|+|v|\le l\) and the triangle inequality. The signed labels for \(u,v,j\) add in a product with a nonzero harmonic coefficient. The degree changes by at most the multiplier degree, by ordinary polynomial multiplication and adjunction. Passing to nonnegative labels
\[
                     (l,|u|,|v|,|j_1|,\ldots,|j_b|)
\]
and taking real and imaginary parts gives uniformly bounded multiplicity and bounded label jumps for every fixed finite spectral multiplier. This verifies the general twist formula, including GH3 when \(b=1\).

For the closed quotient use [SF](../dimensions_20261227/duality_max_frame.md) with the isometry given by pullback and the chosen covering basis. A finite Riemannian covering preserves probability volume upon pushforward and intertwines the heat. The multiplication matrices on the entire covering space commute with joint spectrum equal to the base image by surjectivity. Their label displacement is bounded since every lifted original letter is a finite spectral sum on the cover. These are precisely the extension hypotheses of SF, with no need for normality of the cover and no need to identify its entire low band with the prescribed one downstairs. In particular spare low directions upstairs do not survive as extra low directions of the stochastic comparison. The same reasoning works for the compact sphere or projective covers in GH, using the labels of [D, Sections 7.2 and 7.4](../dimensions_20261227/duality_max.md), and for the sphere products using SA. This proves the claimed upper comparisons. The lower bound is [C](../dcet2/lead_cost.md) for the effective rank \(d\), in exactly the time regimes of GH. Thus neither the negative nor the positive proof requires a global transitive group on the given closed quotient.


## 5. Rigidity of the central velocities on compact-type Lie covers

This part extends the low-dimensional result. Let \(G=K\times\mathbb R^b\) with \(K\) a compact connected simply connected semisimple Lie group. Give \(G\) any left-invariant Riemannian metric. Suppose a closed connected \(M\) has universal Riemannian cover \(G\), with no restriction on the deck action. Assume a finite tuple \(h\) of smooth functions on \(M\) has differential rank \(\dim M\) at one point and each component has a uniformly bounded number of real trigonometric terms along all affinely parametrized geodesics, with the bound allowed to vary between components. These are consequences of the ordinary high-rank comparison at full effective rank, using a finite tuple in the gradient algebra by V. They do not require an embedding of the compact quotient.

Fix a bi-invariant inner product on the algebra \(\mathfrak k\) of \(K\) to identify it with its dual, and use any Euclidean coordinates on the central factor. Write the cometric at the identity as
\[
                   \begin{pmatrix} A&V\\V^*&C\end{pmatrix}>0 ,
            \qquad V:\mathbb R^b\longrightarrow\mathfrak k .      \tag{AGH1}
\]
The asterisk denotes adjoint for these fixed inner products.

**Theorem AGH.** Under these assumptions the central coordinate of every geodesic on \(G\) is affine in its parameter. Equivalently, in the indicated cometric,
\[
     [V\alpha,V\beta]=0\quad(\alpha,\beta\in\mathbb R^b),\qquad
            [A,\operatorname{ad}_{V\alpha}]=0
                                    \quad(\alpha\in\mathbb R^b).    \tag{AGH2}
\]
Consequently the universal metric is isometric to the Riemannian product of the left-invariant metric on \(K\) with cometric \(A-VC^{-1}V^*\) and the Euclidean factor of cometric \(C\). Moreover on \(G\) there is a finite-dimensional unitary representation with injective differential whose matrix entries have finite trigonometric expansions along every geodesic. The representation and the product isometry need not descend to \(M\).

### A common frequency set for all left translates of one curve

Use the same symbol \(h\) for its lift to \(G\), and fix a geodesic \(g(t)\) starting at the identity. For a fixed real component \(f\) of \(h\), consider
\[
                                f(xg(t)),\qquad x\in G .
\]
All these signals have uniformly bounded term counts because left translates are geodesics. The lifted \(f\) and its gradient are bounded, by compactness downstairs. In addition for each fixed \(t\) the function \(x\mapsto f(xg(t))\) is real analytic in the Lie group structure. Here is a direct justification independent of any deck action. The left-invariant metric is analytic in exponential Lie charts, since its coefficients are obtained from translations. Its geodesic equations are therefore analytic. On a sufficiently small normal chart about any point \(p\), the homogeneous Taylor terms \(P_j(v)\) of \(f(\exp_p v)\) have the property that \(\sum P_j(v)t^j\) converges to \(f(\exp_p(tv))\) for all real \(t\) and each \(v\), since the restricted signal is an entire trigonometric sum. In particular at \(t=1\) these terms are bounded for each fixed \(v\). The countable closed sets \(\{\sup_j |P_j(v)|\le m\}\) cover the tangent space. By Baire there is a real box on which all the terms are bounded by one common constant. Expanding each polynomial in tensor-product Chebyshev polynomials on this box gives coefficient bounds \(C^{1+j}\) in the original monomials, by the cosine coefficient formula and the three-term recurrence. Homogeneity yields a positive multivariate convergence radius about zero. Thus \(f\) is analytic in normal coordinates and in group coordinates, as in [AQ, Section 2](lead_analytic.md). Products in the Lie group are analytic as well.

Choose \(x\) maximizing the number \(k\) of distinct terms in the displayed signal, omitting the zero-function case. The first \(k\)-by-\(k\) derivative Hankel matrix at \(t=0\) is nonsingular at \(x\) by the Vandermonde determinant and the nonzero amplitudes. On a connected open neighborhood the same \(k\) terms persist with smooth distinct frequencies and nonzero amplitudes via the recurrence and simple root equations. Derivatives in the \(x\)-directions of these signals are bounded uniformly in \(t\) for every fixed initial \(x\) and direction. Indeed right multiplication by \(g(t)\) preserves a bi-invariant product metric on \(G\), and that metric and the given one are uniformly equivalent by left invariance. Differentiate the trigonometric expansion in the chosen direction. After dividing by \(t\), the derivative of the amplitudes contributes \(o(1)\), and the remaining trigonometric sum with coefficients \(i a_j\,d\omega_j\) tends to zero as \(t\to+\infty\). The Fourier mean forces all these coefficients to vanish. Hence the frequencies are constant on this neighborhood.

The operator \(\prod_{j=1}^k(\partial_t-i\omega_j)\) with these constant frequencies now annihilates the signals for all times on that open \(x\)-set. For each fixed \(t\), the resulting identity is analytic in \(x\). By connectedness it holds on the whole group. Solving this scalar constant-coefficient equation gives one common frequency list for every \(x\). Equivalently one may use an invertible evaluation matrix at \(k\) fixed times to express the amplitudes by a fixed linear combination of the signals at those times. Thus the functions \(R_{g(t)} f\), \(R_z f(x)=f(xz)\), belong to a fixed finite-dimensional space spanned by finitely many members of that same family. This conclusion holds for each geodesic, with a list allowed to depend on it. The same proof applies to any left translate of \(f\).


### Recovering enough central functions

Let \(\mathcal B\) be the complex unital algebra of functions on \(G\) generated by all left translates \(y\mapsto f(xy)\) of the finitely many components, including complex conjugates. For every fixed geodesic \(g(t)\) from the identity and every fixed member \(P\in\mathcal B\), all the signals
\[
                            t\mapsto P(xg(t)),\qquad x\in G ,
\]
have frequencies in a single finite set, by the preceding common-frequency property and products. Consequently averaging such a \(P\) over the left \(K\)-action gives a central-coordinate function
\[
                     P_0(z)=\int_K P(k,z)\,dk
                          \qquad(z\in\mathbb R^b)
\]
whose restriction \(P_0(z+s(t))\), when \(g(t)=(q(t),s(t))\), also has a common finite frequency list independent of \(z\). The averages here use smooth functions and compact Haar probability. The common finite list can be integrated termwise by expressing amplitudes through finitely many fixed-time evaluations.

Write \(H\) for the right stabilizer of the entire lifted tuple,
\[
                        H=\{w\in G:h(xw)=h(x)\ \forall x\in G\}.
\]
It is a closed discrete subgroup. Indeed a neighborhood of the identity contains no nonidentity element of \(H\) by applying the local rank condition at one fixed regular \(x\). Its projection to \(\mathbb R^b\) is discrete since \(K\) is compact.

The central averages \(P_0\) separate points of \(\mathbb R^b\) modulo that projection. To check the direction needed here, suppose \(P_0(z)=P_0(z')\) for every \(P\in\mathcal B\). For every finite list \(x_i\in G\), the tuples
\[
                        (h(x_i(k,z)))_i,\qquad
                        (h(x_i(k,z')))_i
\]
as \(k\) varies have the same polynomial moments for compactly supported laws. Thus the laws and their supports agree, by polynomial density. Both supports are exactly their compact images. Taking \(k=1\) on the first side gives some \(k'\) on the second side giving equality of all entries. The closed constraints on \(k'\) have the finite intersection property, so compactness gives one \(k'\) working for **every** \(x\in G\). Consequently \((k',z'-z)\in H\), proving the assertion. Conversely such a right stabilizer gives equality of the averages by Haar invariance.

All central straight lines \((1,tw)\) are geodesics for the original metric. They are one-parameter subgroups of a central Lie subalgebra, and their geodesic equation follows at once from the Koszul formula. Hence for each individual average, its translates in any one of the \(b\) coordinate directions span a finite-dimensional space. Central translations commute, so all its translates together have finite-dimensional span. Explicitly, for each coordinate first choose finitely many sample translations spanning the family on the original function. One can replace the corresponding translations by their linear combinations inside a product with any other coordinate translations by commuting that factor to act first. This uses commutation only on the central space.

This finite-dimensional space of bounded continuous functions carries an isometric representation of translations for the supremum norm. It is continuous, since a basis of point evaluations computes its vector coordinates and the functions are continuous. Taking the compact closure of the image and averaging an inner product shows that the representation splits into unitary characters \(z\mapsto e^{i\eta\cdot z}\). Thus each average is a finite trigonometric sum on the central space, and each of its occurring characters is a linear combination of its translates. All the frequencies of all the averages span \((\mathbb R^b)^*\) over \(\mathbb R\), for otherwise every average would be constant on parallel lines in a nonzero direction, contradicting the preceding separation modulo a discrete group.

Choose \(b\) independent occurring frequencies. For any complete geodesic from the identity, each corresponding character \(e^{i\eta\cdot s(t)}\) is itself a finite trigonometric sum by the first paragraph of this subsection. A sum with constant modulus one must have just one frequency, as the difference of its largest and smallest frequencies has a unique nonzero coefficient in the squared modulus when they differ. Hence every \(\eta\cdot s(t)\) is affine by continuity, and \(s(t)\) is affine. Translations give the result for arbitrary initial points. The argument is vacuous for \(b=0\).

### The algebraic splitting criterion

At momentum \((p,\nu)\in\mathfrak k^*\oplus(\mathbb R^b)^*\), the body equations and central velocity are
\[
             \dot p=[p,Ap+V\nu],\qquad
             \dot\nu=0,\qquad \dot s=V^*p+C\nu .
\]
Bi-invariant identification on the compact factor and the left first variation give the displayed sign. Vanishing of every central acceleration is exactly
\[
                     \langle V\alpha,[p,Ap+V\nu]\rangle=0
                               \quad\text{for all }p,\nu,\alpha .
\]
The coefficient of \(\nu\) gives commutation of the columns of \(V\). The quadratic form in \(p\) says the product of \(A\) and the skew-adjoint \(\operatorname{ad}_{V\alpha}\) has zero symmetric part, equivalently they commute. This proves (AGH2), and the converse follows from the same calculation.

Set \(A'=A-VC^{-1}V^*\). It is positive definite and also commutes with the adjoint action of \(\operatorname{im}V\), since that subspace is abelian and adjoint maps are skew. The map
\[
                 (q,s)\longmapsto
                      \big(q\exp(VC^{-1}s),s\big)
\]
pushes the product cometric \(A'\oplus C\) to (AGH1). Commutation of the image is used in differentiating the exponential. The contribution from the real factor has group block \(VC^{-1}V^*\) and mixed block \(V\), while each group slice preserves \(A'\). This proves the metric assertion of AGH.

## 6. Detecting the whole compact factor by trigonometric matrix entries

We prove the representation assertion of AGH. It suffices to start on a compact connected semisimple group \(K\) with a left-invariant metric and a smooth real tuple \(f\) of full differential rank at one point, trigonometric on each geodesic with a uniform bound on the number of terms. Indeed after the product isometry just proved, restrict the pulled-back tuple to a group slice through a regular point. The slice is totally geodesic and its restriction has full rank there. One can use a left translate to move that point to the identity. Given trigonometric entries of a unitary representation on all geodesics of this compact metric, compose with the inverse product isometry. Right multiplication by \(\exp(-VC^{-1}s(t))\) acts by a matrix exponential of commuting skew-adjoint generators with affine parameters, hence also has trigonometric entries. Multiplying these two matrices and adding the \(b\) diagonal characters \(e^{is_j}\) of the central factor gives a representation of the original direct product with injective differential, as required.

Take the right stabilizer \(H\) of \(f\) in \(K\). It is finite by compactness and local injectivity at one point. The algebra \(\mathcal B\) of all left translates of the real components and their products is uniformly dense in \(C(K/H)\) after complexification. Indeed its elements are constant on each right coset and distinguish distinct cosets by the definition of \(H\). Stone–Weierstrass applies. Here \(H\) need not be normal, and right multiplication by its elements need not be isometric.

Take the adjoint unitary representation \(\rho\) on the complexified compact Lie algebra, using its fixed bi-invariant inner product. Its differential is injective by semisimplicity, and its determinant is one by compact connectedness and vanishing of the traces of adjoint endomorphisms. In the case of a trivial compact group the representation step can be omitted. Let \(W_l\) be the span of the restrictions of complex polynomials of total degree \(\le l\) in the matrix entries of \(\rho\) and their conjugates. This finite space is stable under both left and right translations. Its orthogonal projection \(P_l\) for Haar probability has a continuous kernel of the form \(K_l(yx^{-1})\) using input variable \(y\), output \(x\), by right invariance. Hence one can write
\[
                             P_l u(x)=\int_K K_l(z)u(zx)\,dz .
\]
For every fixed \(u\in\mathcal B\) and geodesic \(x=g(t)\) from the identity, the common-frequency argument from Section 5 shows \(P_l u(g(t))\) is trigonometric. Every \(H\)-invariant element of \(W_l\) is of this form, since \(P_l\) sends \(\mathcal B\) into a finite-dimensional linear subspace containing the images of its closure, and fixes \(W_l\). Thus every polynomial in the entries of \(\rho\) invariant under the right action of \(H\) has that property along \(g\). A translated polynomial again has that invariance, proving the assertion for arbitrary starting points.

### Lifting polynomial coordinates through a finite group

The remaining issue is that the representation entries themselves may not be \(H\)-invariant. We give details of the finite lifting step. Fix \(g(t)\). Set \(X(t)=\rho(g(t))\), a matrix in \(SL_N(\mathbb C)\), and let \(H'=\rho(H)\). Package the free right orbit of each matrix \(X\) by the polynomial
\[
                    \mathscr P_X(T,u)=
                        \prod_{h\in H'}(T-\langle u,Xh\rangle),
\]
where \(u\) is an array of independent complex variables and the pairing is bilinear. Every coefficient is an invariant polynomial, so the coefficients for \(X(t)\) are finite trigonometric sums. Choose rationally independent real frequencies \(\omega_1,\ldots,\omega_l\) whose integer span contains all their frequencies, by clearing denominators in a rational basis. Each coefficient is now a Laurent polynomial of \(z_j=e^{i\omega_j t}\). Thus we have a monic polynomial \(\mathscr P(z,T,u)\) on \((\mathbb C^\times)^l\). We claim its values everywhere on this complex torus are of the form \(\mathscr P_X\) with \(X\in SL_N(\mathbb C)\).

Here is an elementary verification of the needed algebraic closedness. Let \(R\) be the coordinate ring of \(SL_N\), the polynomial ring of matrix entries modulo \(\det X-1\), and \(B\subset R\) the subring generated by the coefficients of \(\mathscr P_X\) and complex scalars. Each coordinate of \(X\) satisfies a monic equation over \(B\) by taking the corresponding coordinate selector as \(u\). Thus \(R\) is finite as a \(B\)-module by reducing coordinate powers. Evaluation at any \(z\) gives a homomorphism \(B\to\mathbb C\): all polynomial identities of the coefficients hold along the real phase trajectory and so identically in the Laurent variables by independence of the frequencies. With \(\mathfrak m\) its kernel, \(\mathfrak m R\) is proper. Otherwise one could express each generator of the finite module as a combination of all the generators with coefficients in \(\mathfrak m\). The determinant of the identity minus this coefficient matrix would annihilate the entire ring, hence also its unit, although its value modulo \(\mathfrak m\) is one. This is impossible since \(B\) is a subring. The nonzero finite-dimensional commutative complex algebra \(R/\mathfrak mR\) has a homomorphism to \(\mathbb C\), by taking a maximal ideal and using algebraic closedness. The resulting matrix \(X\) has the claimed determinant and orbit polynomial.

For each \(z\) the possible matrices are precisely one orbit of \(H'\). Uniqueness follows by comparing the monic linear factors over \(\mathbb C[u,T]\), and the matrices are distinct because the action is free on invertible matrices. Moreover they form a holomorphic covering over the complex torus. To see this locally choose \(u_0\) separating the finitely many orbit matrices at the point. Each simple root of \(\mathscr P(z,T,u_0)\) continues holomorphically for nearby \(z\), and differentiating its continued root in the \(u\)-variables at \(u_0\) gives the corresponding entries of the orbit matrix, by the linear-factor representation just proved at every point. This gives disjoint local sheets.

After the pullback \(z_j=w_j^m\) for a positive integer \(m\) divisible by the monodromy permutation orders of the \(l\) circle generators, this finite covering is trivial, since the fundamental group of the complex torus is \(\mathbb Z^l\). Choose the holomorphic sheet taking the value \(X(0)\) at \(w=1\). Along \(w_j(t)=e^{i\omega_j t/m}\) it equals \(X(t)\) by uniqueness of path lifting. Each of its matrix entries satisfies a monic equation with Laurent-polynomial coefficients, again using a coordinate selector. The elementary root bound yields growth
\[
                     C\prod_j\max(|w_j|,|w_j|^{-1})^D
\]
for some finite \(C,D\) on the entire complex torus. Cauchy integration for Laurent coefficients on concentric products of circles now shows that every coefficient with some absolute exponent larger than \(D\) is zero, by varying that radius alone to zero or infinity. Each entry is Laurent polynomial on the pulled-back torus. This proves the desired finite trigonometric expansions along the original geodesic. The case \(l=0\) reduces directly to a continuous trajectory in a finite set. This finishes AGH. \(\square\)


## 7. An exact family in all dimensions \(d\ge3\)

**Corollary AGH3.** Let \(M\) be closed and connected with universal Riemannian cover \(SU(2)\times\mathbb R^b\) with any left-invariant metric, \(b\ge0\). Assume full differential rank at one point in the observed gradient algebra and the complete cutoff as in GH. Its high-rank minimum is \(b+4\) exactly in the following cases, and infinity otherwise. Use (AGH1), identifying \(\mathfrak{su}(2)\) with \(\mathbb R^3\) in round coordinates.
\[
 \begin{array}{ll}
       A=aI: & \operatorname{rank}V\le1 ,\\
       A=aI+\delta ee^\top,\ \delta\ne0,\ |e|=1:
                &\operatorname{im}V\subseteq\mathbb R e .
 \end{array}                                                       \tag{AGH3}
\]
The criterion applies to every compact quotient, including every irrational twist by a commuting family of isometries. In particular it classifies these metrics in every dimension, without assuming an action on the quotient. The two meanings of high-rank minimum and the limitation on fixed short lists are as in GH.

**Proof.** A finite comparison in the high-rank regime gives the trigonometric functions required in AGH by the full-rank hypothesis and V. By (AGH2) the columns of \(V\) commute. In \(\mathfrak{su}(2)\) this means that all columns lie on one line, or are zero. If the line is nonzero, \(A\) commutes with its axial rotation, so its orthogonal plane is a scalar eigenspace and the axis is an eigenline. If the columns are zero then the saddle argument of Section 3 excludes a matrix with three distinct eigenvalues, by simply taking central velocity zero. This proves necessity. Conversely in the two positive cases (AGH2) holds and \(A-VC^{-1}V^*\) has a repeated eigenvalue. The metric is therefore the product of a Berger sphere with a Euclidean space, up to the explicit shear isometry of Section 5. Apply the finite-cover and simultaneous label construction of Section 4 with \(3+b\) labels. The lower bound is again C. This proves the exact classification. \(\square\)

For example, when \(b=2\) one may take \(A=I\), \(C=I_2\) and \(V\) with columns \(\epsilon e_1,\epsilon e_2\), \(0<\epsilon<1\). Left central translations by \(\mathbb Z^2\) give a compact quotient of this five-dimensional group. The momentum on every sphere evolves by rotation about the fixed vector \(V\nu\) by (GH2) with the central momentum \(\nu\) now a two-vector. There is no nondegenerate saddle in that reduction. Nevertheless the metric fails (AGH3). Thus any complete cutoff of full differential rank somewhere is impossible in the high-rank class. Such cutoffs do exist on a compact manifold by approximating smooth local coordinates through first derivatives by finite spectral sums and including their levels. At a fixed finite list the same proof only excludes dimensions below its rational rank.

There is also a positive higher-rank class beyond a single Berger factor. If \(K=\prod_{j=1}^m SU(2)\) with cometric \(A-VC^{-1}V^*\) a product of Berger cometrics and (AGH2) holds, then all compact quotients of the resulting product with \(\mathbb R^b\) have the sharp minimum \(3m+b+1\) under the same observation assumptions. Indeed each Berger metric is irreducible as a Riemannian product on the simply connected compact three-sphere, since any nontrivial product in that dimension would include a parallel line. The uniqueness of the complete simply connected de Rham decomposition permits only permutations of equal irreducible factors in addition to factorwise isometries. Pass to finite index to remove these permutations. The lattice and commuting twists of Section 4 can now be chosen simultaneously in all factors. On the finite cover use the concatenated spherical labels and the one list of integer Euclidean coordinates, subtracting all the angular shifts in the Euclidean frequencies. The count is \(3m+b\), with quadratic energy comparison and bounded changes as before. SF and C give the upper and lower assertions, respectively. This last statement is sufficient on the indicated product class. It does not classify all possible mixed metrics between different simple factors.

## 8. Further geometric exclusions from the compact-factor signal

For a bi-invariant inner product on \(\mathfrak k\), let \(u(t)\) be the left body velocity and \(p(t)\) the momentum of any geodesic on the compact factor of the product metric in AGH. The representation assertion applied on that factor shows that \(\operatorname{Ad}_{g(t)}\) has finite trigonometric entries and hence so do
\[
      \operatorname{ad}_{u(t)}
                  =\operatorname{Ad}_{g(t)}^{-1}\frac{d}{dt}
                                  \operatorname{Ad}_{g(t)},
                 \qquad u(t),\qquad p(t).
\]
The inverse in this formula is the transpose in real orthonormal coordinates, and injectivity of the Lie algebra adjoint follows from semisimplicity. In particular a nontrigonometric solution of the finite-dimensional Euler equation
\[
                    \dot p=[p,(A-VC^{-1}V^*)p]
\]
is a geometric obstruction in every dimension. One need not first construct asymptotic geodesics, or test the particular embedding observables on a singular trajectory.

For a concrete family suppose the compact factor is \(SU(2)\times SU(2)\). In round algebra frames assume the reduced cometric on \(\mathbb R^3\oplus\mathbb R^3\) has form
\[
                  \begin{pmatrix}
                      aI & B\\ B^\top& cI
                  \end{pmatrix}>0 .
\]
Then all nonzero singular values together with any zeros, denoted by \(s_1\ge s_2\ge s_3\ge0\), must satisfy
\[
                       s_1=s_2\quad\text{or}\quad s_2=s_3 .       \tag{AGH4}
\]
One can sharpen this to the following equivalence for the body-momentum obstruction. All momenta are finite trigonometric sums for every initial state if and only if either \(B\) has rank at most one or \(B\) is a scalar multiple of an orthogonal matrix.

To prove this, rotate the two oriented frames independently so that \(B=\operatorname{diag}(\sigma_1,\sigma_2,\sigma_3)\) with signed entries of these absolute values. Any sign changes of two diagonal entries can also be made by an oriented rotation. The two momenta \(p,q\) obey
\[
              \dot p=2p\times Bq,\qquad \dot q=2q\times Bp .
\]
The constant diagonal blocks of the metric do not affect these equations. For each diagonal rotation \(R\) of determinant one with entries \(\pm1\), the subspace \(q=Rp\) is invariant. Indeed \(R\) preserves cross products and commutes with \(B\). On this subspace the equation for \(p\) is the \(SU(2)\) body equation with diagonal matrix \(BR\). If the three absolute values are distinct this has a nondegenerate saddle. In the case of exactly two equal nonzero absolute values and a third of different magnitude, including zero, choose \(R\) to give those equal-magnitude entries opposite signs. The third sign is set by the determinant condition. Again \(BR\) has three distinct real entries and the saddle produces a nonconstant momentum tending to a limit, incompatible with any finite trigonometric expansion. This excludes all cases outside the asserted alternatives.

Conversely when \(B\) has rank one, the two components along its two axes are constant, and the momenta rotate independently about those axes with constant velocities. When \(B=0\) they are constant. For \(B\) a nonzero scalar multiple of an orthogonal matrix, absorb a possible orientation reversal into the sign of the scalar and use an oriented basis change to set \(B=\sigma I\). The sum \(p+q\) is constant. Each momentum rotates about that constant vector with the same uniform angular generator. This proves the equivalence for body momenta. The following section treats sufficiency separately.


## 9. Completing the six-dimensional two-factor example

There is in fact a matching upper construction for the uncoupled central-free two-factor example in Section 8. Take \(K=SU(2)\times SU(2)\) and a left-invariant metric with cometric
\[
             A=\begin{pmatrix} aI&B\\B^\top&cI\end{pmatrix}>0 .
\]
Take any compact Riemannian quotient, with complete observations of gradient rank six somewhere. The group itself is a finite cover since it is compact. In the two high-rank regimes of GH the exact minimum is
\[
             n_*=
             \begin{cases}
              7,&\operatorname{rank}B\le1\ 
                       \text{or } BB^\top=\sigma^2 I\text{ for some }\sigma,\\
              \infty,&\text{otherwise}.
             \end{cases}                                         \tag{AGH5}
\]
In the finite case the upper construction works on every prescribed compact positive interval. For a prescribed finite rank \(r\), a negative case excludes dimensions \(n<r\) only.

**Proof.** Necessity is Section 8 using AGH. For rank at most one, rotate the axes so the cross term involves only the two Hopf generators. In the two-factor spherical harmonic basis of Section 4 the eigenvectors are unchanged because the Hopf generators act diagonally on the two signed phase weights. The product volume is Haar probability, by left invariance. The positive Laplacian is the negative quadratic sum of left-invariant fields with constant cometric coefficients, since those fields are divergence free for the bi-invariant Haar probability. Therefore the unperturbed energy \(a\,l_1(l_1+2)+c\,l_2(l_2+2)\) is corrected by twice a fixed signed scalar times the product of the Hopf weights of the two factors. The six labels of the two spheres give bounded multiplicity and bounded multiplication shifts for every fixed finite spectral sum. The total energy plus one is comparable to \(1+l_1^2+l_2^2\), by positive definiteness of \(A\) compared in quadratic-form order to the identity. This is independent of possible collisions of the corrected energies.

For the other case assume \(B=\sigma I\) after oriented rotations and a possible change of sign of \(\sigma\). Let \(X_i,Y_i\) be the left-invariant unit fields of the two round groups. Write \(C_1=-\sum X_i^2,\ C_2=-\sum Y_i^2,\ C_3=-\sum(X_i+Y_i)^2\). The metric Laplacian is
\[
                    (a-\sigma)C_1+(c-\sigma)C_2+\sigma C_3 .
\]
The three commuting actions by the two independent left translations and the simultaneous diagonal right translations supply the following decomposition. In Peter–Weyl notation \(V_l\) is the complex \(SU(2)\) irreducible of dimension \(l+1\) and Casimir \(l(l+2)\). First fix the two Peter–Weyl indices \(l_1,l_2\) and then split their right-hand tensor product under the diagonal right action. The possible \(l_3\)'s are \(|l_1-l_2|,|l_1-l_2|+2,\ldots,l_1+l_2\), each once. For completeness this follows by multiplying the two characters \(\sum_{j=0}^l z^{l-2j}\): grouping the resulting coefficients by successive differences gives exactly the listed sum of characters. Thus each triple of irreducible labels occurs with multiplicity one for the three groups together.

Choose a torus weight basis in each of the three irreducible factors. The joint labels are \(l_i\) and signed weights \(m_i=-l_i,-l_i+2,\ldots,l_i\), for \(i=1,2,3\). Each weight space at fixed triple is one-dimensional since each individual weight has multiplicity one. The Laplace energy is
\[
             (a-\sigma)l_1(l_1+2)+(c-\sigma)l_2(l_2+2)
                                      +\sigma l_3(l_3+2).
\]
As before positivity of the full cometric, not a positivity condition on these three coefficients, gives comparability of one plus the energy with \(1+l_1^2+l_2^2\). The constraint on \(l_3\) then gives the corresponding comparison with the largest of the six labels. Products of two functions are equivariant under all three group actions, so the same character rule bounds the displacement in \(l_i\) by the multiplier's \(i\)-th degree, and \(m_i\) simply add. Passing to absolute weights and taking real and imaginary parts of conjugate pairs gives a real basis with bounded label multiplicity. At zero weight one can take a real form since the joint line is stable under conjugation.

These are precisely the spectral inputs to [SF](../dimensions_20261227/duality_max_frame.md) in dimension six. The commuting extension is multiplication by the lifted original functions on the entire finite cover. Its joint spectrum equals the original band image. This justifies the application to any finite Riemannian quotient, even when the metric has extra symmetries. The strict lower bound follows from C. This proves (AGH5). \(\square\)
