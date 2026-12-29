# RQ. Smooth dimensions of a recovered finite isometric quotient

For a record whose reached algebra is a weighted finite quotient of dimension \(r\), the least dimension of a closed **unweighted** manifold is always
\[
                         r,\qquad r+1,\qquad\text{or}\qquad r+2 .
\]
The exact tests at the first two values are a covering test and a circle-bundle test. Both include the spectral cutoff. A free surface action always attains the last value. A local lifting argument below also recovers the quotient charts at points with isotropy, including mirrors. No orbifold map is part of the measurements.

The [companion theorem RS](rigidity_signs.md) evaluates both dimension minima for all coordinate sign groups on round spheres with a complete harmonic cutoff of degree at least two. A third tensor and two strictly positive-gap fourth tensors suffice for the smooth minimum in that class.

## 1. The hypothesis on the record

Use the full stationary positive-integer-gap record at one fixed step \(\tau>0\), with the complete cutoff through \(\Lambda\). From half-word Gram matrices take the reached space \(\mathcal H\), its unit, step \(T\), and insertion operators \(A_f\). Use the usual consistency tests and write \(L=-\tau^{-1}\log T\) for an injective positive step. In any smooth representative the reached space reduces the heat and all observed multiplications. Indeed a heat step after multiplication preserves the space, and the heat on its orthogonal complement is injective. The double commutator
\[
                       -\tfrac12[[L,A],B]
\]
of smooth multipliers gives the multiplier of their gradient inner product \(\Gamma\). Start from the observed multipliers, form sums, products and these double commutators, then take the generated von Neumann algebra \(\mathcal M\). This is the construction of [Theorem S](../dimensions_20261227/intrinsic_reverse.md).

Assume \(1\) cyclic for this commutative algebra. Whenever \(u\in\mathcal A=\bigcap_j\operatorname{Dom}L^j\) has a bounded multiplier \(M_u\in\mathcal M\) with \(M_u1=u\), it is unique. In the following class all such multipliers exist and preserve \(\mathcal A\). Thus the real algebra \(\mathcal A\), its uniform norm \(\|M_u\|\), probability integral, \(L\) and marked observed subspace are intrinsic. Its uniform completion has a compact character space \(B\).

A **finite quotient presentation** is a closed connected Riemannian \(r\)-manifold \(X\), a finite effective isometric group \(G\), and a positive smooth invariant density \(\rho\) normalized against metric volume, for which these data are isomorphic to
\[
 C^\infty(X)^G,\qquad \int_X u\rho\,d\mathrm{vol}_X,\qquad
 L_\rho=-\rho^{-1}\mathrm{div}(\rho\nabla),\qquad
                      E_\Lambda(X,\rho)^G.                    \tag{RQ1}
\]
Here \(E_\Lambda\) means all eigenfunctions of energy at most \(\Lambda\), with multiplicities. Require uniform norm preservation, unit and generator intertwining, and the observed insertions to act as the corresponding multipliers. Equivalently one can start with this invariant record and assume that sums, products and gradient products from the probes separate orbits on a conull invariant Borel set. The bounded Borel functional calculus of that countable generating family then gives all invariant measurable multipliers. The reached space is all invariant \(L^2\), and elliptic regularity gives exactly (RQ1). Neither formulation asks for the values of a map from discrete sites to \(X\).

This is a hypothesis on the recovered algebra, not a claim that every smooth record admits such a presentation. One way to search for it entirely in spectral variables is the [spectral completion test](../dimensions_20261227/intrinsic_reverse.md), allowing the weighted drift, including an orthogonal action of a finite group commuting with the completed Laplacian and preserving products, with fixed summand precisely \(\mathcal H\). The extra spectral coordinates in that test can now occur below \(\Lambda\) outside the fixed summand. To encode preservation of products it suffices to preserve the smooth algebra from the test, or the triple integrals of all completed eigenvectors by linearity, spectral approximation and smooth multiplication. A unital action so obtained is a smooth isometric action by characters and the gradient product. Its ineffectivity kernel can be discarded. One must still check cyclicity on the reached space and the stated multiplier identification there. The tests below need just one presentation. Section 5 proves their independence of that choice.

## 2. The two tests

Allow \(K\le G\), a connected finite Riemannian cover \(p:X'\to X\) and a \(K\)-action on \(X'\) lifting its given action on \(X\). Write \(\rho'=\rho\circ p\), with constant normalization immaterial for the operator. Require the **whole** equality
\[
          E_\Lambda(X',\rho')^K=p^*E_\Lambda(X,\rho)^G.           \tag{RQ2}
\]
For simply connected \(X\), take \(p=\mathrm{id}\). Then (RQ2) is a finite-dimensional fixed-vector test for each subgroup.

**Theorem RQ.** Under (RQ1), the set of smooth dimensions is the integer upper ray from the first successful line of this table.

| Dimension | Condition |
|---|---|
| \(r\) | \(\rho\) is constant and a choice satisfying (RQ2) has free \(K\)-action on \(X'\). |
| \(r+1\) | A choice satisfying (RQ2) has a smooth circle bundle \(P\to X'\) with a \(K\)-action by bundle maps free on \(P\). |
| \(r+2\) | Always. |

The group in the second line may reverse fiber orientations. Every stabilizer on \(X'\) in that line has to be cyclic, since a finite group acting freely on a circle acts by rotations after choosing an invariant length metric. Section 6 gives a stronger explicit test. For \(d=4\), a quotient with \(r\le2\) always has a smooth representative, \(r=3\) needs the second test, \(r=4\) the first, and \(r>4\) is impossible.

The proof gives all competitors. On a connected finite cover they submerse onto \(X'\) with connected fibers, basic Laplacian \(L_{\rho'}\), and an isometric free \(K\)-action covering the action there. In addition to (RQ2), their \(K\)-invariant orthogonal complement to basic functions must have spectrum above \(\Lambda\). Conversely such a submersion yields a competitor on division by \(K\).

## 3. The local lift at an arbitrary orbit

Let \(Y\) be a smooth competitor. The same argument will work for a smooth density on \(Y\), with its weighted generator \(L_Y\). The half-word isometry \(U:\mathcal H\to L^2(Y)\) intertwines the generators on its range and intertwines each derived multiplier with genuine multiplication. To justify the latter, use smooth vectors on the range, which are smooth actual functions by elliptic regularity, compute the double commutator there, and extend the bounded multiplication. The same intertwining holds for the bounded Borel functional calculus. In particular for smooth invariant \(u,v\) we have \(U(uv)=(Uu)(Uv)\), now pointwise since \(U\) preserves smoothness. Joint laws are preserved.

Thus one obtains a continuous onto map \(\pi:Y\to X/G\) with \(Uu=u\circ\pi\). For example, choose countably many smooth invariant functions dense in \(C(X)^G\), using averaging. Their joint evaluation embeds \(X/G\) into a countable product. Equality of finite marginal laws, compactness and full support give the identical joint image on \(Y\), and uniform approximation gives the assertion for every smooth invariant function. In particular
\[
    L_Y(\pi^*u)=\pi^*L_\rho u,\qquad
    \Gamma_Y(\pi^*u,\pi^*v)=\pi^*\Gamma_X(u,v).                  \tag{RQ3}
\]
These formulas localize near every orbit, by taking a cutoff near that orbit and averaging. The regular quotient alone would not give a global classification without control of the singular fibers.

**Local lifting lemma.** A continuous \(\pi\) satisfying (RQ3) for smooth invariant functions, whose pullbacks are smooth, has smooth local lifts to \(X\). They are Riemannian submersions intertwining \(L_Y\) with \(L_\rho\) on **all** local functions. At every point the germs of lifts form a free transitive \(G\)-set.

**Proof.** Fix \(y\mapsto[x]\), let \(H=G_x\) and \(V=T_x X\). A small normal ball about \(x\) is disjoint from its translates outside \(H\), and \(H\) acts linearly and faithfully in these coordinates. Faithfulness follows since an isometry with given value and differential is fixed on a normal ball and then on the connected manifold. The invariant function \(s(\exp_x v)=|v|^2\) pulls back near \(y\) to \(S\ge0\). By the radial gradient identity,
\[
                 |dS|^2=4S,\qquad L_Y S=-2r\quad\text{on }S=0 .
\]
At a zero the Hessian endomorphism satisfies \(A^2=2A\) and \(\mathrm{tr}\,A=2r\). Hence \(r\le\dim Y\).

For clarity, these equations make the fiber \(F=\{S=0\}\) a smooth codimension-\(r\) submanifold there. Set \(r\) independent coordinate derivatives of \(S\) to zero and use the implicit function theorem, obtaining a submanifold \(F_0\) containing \(F\). Choose the tested derivatives in the Hessian image at \(y\), so the restricted Hessian on \(F_0\) vanishes there. On \(F_0\), \(dS\) is bounded in norm by \(C|d(S|_{F_0})|\) by transversality. In sufficiently small coordinates on \(F_0\) the Hessian of \(a=S|_{F_0}\) has norm at most any chosen \(\epsilon>0\). Since \(da(y)=0\), in a smaller concentric ball the displacement \(-Da/\epsilon\) stays in the larger ball. Taylor's inequality and \(a\ge0\) give \(|Da|^2\le2\epsilon a\). Combined with \(4a\le C'|Da|^2\) this forces \(a=0\) there.

Moreover \(S(\exp_p\nu)=|\nu|^2\) on a small normal tube to \(F\). Indeed \(\sqrt S\) has unit gradient off \(F\), giving the lower bound on distance to \(F\) by integration, including paths that meet \(F\). Its negative gradient curves are unit-speed geodesics reaching \(F\) after time \(\sqrt S\). Shrink around the chosen point so the curves stay inside the chart. This gives equality with distance, and ordinary tubular coordinates yield the formula.

For an \(H\)-invariant homogeneous polynomial \(u\) of degree \(k\) on \(V\), denote its pullback in these coordinates by \(U_p(\nu)\) on \(N_p F\). Gauss's lemma gives \(\Gamma_X(s,u)=2ku\). By (RQ3) the same radial identity on the tube reads \(\nu\cdot\partial_\nu U_p=kU_p\). Hence \(U_p\) is a homogeneous polynomial of degree \(k\) on \(N_pF\), with coefficients smooth in \(p\), by Taylor's formula at zero. At the lowest normal degrees of (RQ3) we have, for homogeneous \(u,v\),
\[
 \nabla_\nu U_p\cdot\nabla_\nu V_p=(\nabla u\cdot\nabla v)_p,
 \qquad
 \sum_i\partial_{\nu_i}^2 U_p=\left(\sum_i\partial_i^2u\right)_p.  \tag{RQ4}
\]
Subscripts on the right denote the same polynomial pullback. In orthonormal normal coordinates at \(p\) the normal block of the cometric is the identity at \(\nu=0\). A tangential derivative costs no normal degree and a drift or first-order coefficient uses at most one normal derivative. On the source normal ball the same reasoning holds, and \(|v|=|\nu|\) controls the remainders. These observations give exactly the terms of degrees \(k+\deg v-2\) and \(k-2\), with the trivial lower degrees interpreted as zero.

It is essential that some normal directions at **each** \(p\) map to regular orbits. For nontrivial \(H\), take
\[
                       q(v)=\prod_{1\ne h\in H}|v-hv|^2 .
\]
It is a nonzero nonnegative invariant polynomial of degree \(2m\) since the fixed spaces are proper. Its \(m\)-fold ordinary Euclidean Laplacian is a nonzero constant. For instance its positive Gaussian integral equals that constant times \(1/(2^m m!)\) for standard Gaussian probability, by expanding monomials and using the even Gaussian moments. Iterating (RQ4) gives the same constant for its normal pullback. Thus this pullback is positive somewhere. For trivial \(H\) every direction is regular.

Near such a direction choose a local lift of the normal value map \(N_pF\to V/H\). It is smooth, also in \(p\), because the regular quotient is a local diffeomorphism and smooth local functions there are permissible in (RQ3). Invariant polynomial differentials span at a regular point \(v_0\). To realize any first derivative, take a linear function vanishing at \(v_0\) times \(\prod_{w\in Hv_0\setminus\{v_0\}}|v-w|^2\), rescale and sum its translates. The first equation of (RQ4) therefore says the lifted map in the normal variable is a Euclidean local isometry. It is affine on a small ball, since it takes short straight geodesics to straight geodesics with their affine parameters. Norm preservation makes its translation zero. Denote the orthogonal linear map by \(A_p:N_pF\to V\).

Every \(U_p\) consequently equals \(u(A_p\nu)\) on a nonempty open set, hence everywhere by polynomial identity. The invariant polynomials separate finite orbits, as seen by products of squared distances to an orbit. The same local regular direction can be used for all nearby \(p\) in a normal frame, so \(A_p\) depends smoothly on \(p\), by differentiation there. The required lift on the whole tube is
\[
                    \exp_p\nu\longmapsto \exp_x(A_p\nu).
\]
The ordinary Riemannian submersion and generator identities follow on regular directions from (RQ3) and everywhere by density and smoothness.

Any two smooth lifts near a point differ locally by a single element of \(G\). On the dense regular preimage this is true on small open sets. Taking limits along a subsequence fixes one element carrying both the value and the differential of one lift at the given point to those of the other. This element is unique by surjectivity of the differential and faithfulness of the isotropy representation. Finiteness and continuity exclude all other elements on a neighborhood, and equality extends by density. Here any other smooth lift is itself a submersion by the same regular-set argument. This proves the lemma. \(\square\)

## 4. Global classification and constructions

The germs of lifts give a finite covering \(\widehat Y\to Y\) with a free transitive \(G\)-action on each fiber. In the charts supplied by the lemma it is locally the disjoint union of the \(G\)-translates of a lift, which also defines the equivariant map \(\widehat Y\to X\). Choose one connected component \(C\) and its stabilizer \(K\le G\). Then \(C/K=Y\), and \(C\to X\) is a proper surjective Riemannian submersion. Surjectivity follows by openness, compactness and connectedness. It is a fiber bundle by lifting short radial paths with the horizontal distribution, with inverse given by lifting reversed paths. The fiber components thus define a connected finite covering \(p:X'\to X\) carrying an induced \(K\)-action. The projection \(b:C\to X'\) has connected fibers, is a Riemannian submersion, and intertwines the generator with \(L_{\rho'}\), since this is a local statement. The pulled-back weighted probability on \(C\), normalized to mass one, pushes to normalized \(\rho'\)-volume. In fact its integral annihilates \(L_{\rho'}\) on smooth functions. The smooth Poisson equation for any smooth function of zero \(\rho'\)-mean proves uniqueness.

For an unweighted competitor the ambient generator on \(C\) is its ordinary Laplacian. Every \(K\)-invariant eigenfunction on \(X'\) pulls back to a function descending to \(Y\) of the same energy. Completeness of its cutoff, and the original observed functions in (RQ1), force (RQ2) as well as the complementary spectral exclusion in Theorem RQ. At dimension \(r\), connected zero-dimensional fibers are singletons. Thus \(C=X'\) isometrically, \(K\) acts freely there and equality of generators forces \(d\log\rho'=0\). At dimension \(r+1\) the fibers are circles and the action on \(C\) supplies precisely the bundle of the second test.

Conversely use \(X'/K\) in dimension \(r\) in the first case. In the second case choose a \(K\)-invariant smooth vertical length metric on \(P\) by averaging, normalizing each fiber length to \(2\pi\). This gives local angular coordinates with changes in \(O(2)\), by choosing local sections and fiber orientations and using arclength. Choose an \(O(2)\)-compatible horizontal distribution also invariant under \(K\). Concretely local horizontal lifts in angular coordinates have coefficients independent of angle, and one patches them by a base partition of unity then averages over \(K\). Keep the base metric horizontally and use radius \(\epsilon\rho'\) vertically. In local angle coordinates the volume is \(\epsilon\rho'\,d\mathrm{vol}_{X'}\,d\theta\) and horizontal lifts commute with \(\partial_\theta\). The divergence formula on basic functions gives exactly \(L_{\rho'}\). The vertical energy of a function of zero fiber mean is at least its squared norm divided by \((\epsilon\max\rho')^2\), by the circle inequality. One fixed positive \(\epsilon\) puts this above \(\Lambda\). Division by \(K\) preserves the original basic record and gives the full cutoff by (RQ2).

Finally every finite \(G\) acts freely on a closed connected surface \(F\). Choose generators and take the connected regular cover of an orientable surface with one handle per generator, sending one generator of each handle to the indicated element and its partner to the identity. The product of commutators relation is satisfied. Use any invariant metric, and use any closed connected surface for the trivial group. On \(X\times F\) use the diagonal action and metric
\[
                              g_X+\epsilon^2\rho\,g_F .
\]
The horizontal volume factor is proportional to \(\rho\), so the basic Laplacian is \(L_\rho\). On the fiber-mean-zero space the energy quotient is at least \(\lambda_1(F)/(\epsilon^2\max\rho)\). Choose one fixed positive \(\epsilon\) giving strict exclusion. The action is free. In the quotient the basic invariant band is exactly \(E_\Lambda(X,\rho)^G\). This proves the third line, and products with high-gap circles supply all larger dimensions. None of these metric choices varies the elementary microscopic spacing. \(\square\)

## 5. What the quotient determines uniquely

If two presentations satisfy (RQ1) for the same marked data, the character spaces agree by their uniform algebras. The resulting homeomorphism of the quotient spaces preserves the smooth functions and both operators in (RQ3). Apply the lifting lemma with \(Y=X_1\) and its weighted generator, targeting \(X_2/G_2\). Reverse the roles as well. The two inequalities on dimensions give \(r_1=r_2\). A connected component of the germ cover is then a finite Riemannian cover of both \(X_1\) and \(X_2\). The lifted densities agree up to normalization since the drift gradients agree. In particular the dimension and volume-drift test are intrinsic. The common \(r\) is also read off as the largest rank of a gradient Gram matrix in \(\mathcal A\) with a positive principal minor on a set of positive measure. This follows using ordinary coordinate cutoffs on any regular patch.

When both \(X_i\) are simply connected the lifts give a global isometry \(X_1\to X_2\). It conjugates the two groups, since two lifts of the same quotient map differ locally by a unique group element and hence globally by a single element on the connected source. The inverse gives the reverse inclusion. It preserves the normalized densities and the marked probes. Thus the simply connected presentation, if available, is recovered up to its natural isomorphism even in the presence of mirrors and higher isotropy.

## 6. Removing the bundle search in a useful class

Suppose \(X'\) is simply connected and \(H^2(X';\mathbb Z)=0\). Then the circle-bundle test is equivalent to the existence of a homomorphism
\[
                 \eta:K\to O(2)
\]
such that every nonidentity \(k\) with a fixed point on \(X'\) acts by a nonidentity rotation. This is stronger than cyclicity of each point stabilizer.

Indeed orient the fibers, possible by simple connectivity. The circle bundle is trivial by the Euler class classification, or directly by lifting its transition angles to real functions on a good cover. Their integral triple-overlap cocycle can be canceled since \(H^2=0\), and the remaining real cocycle is a coboundary by a partition of unity. In normalized angular coordinates the action has the form
\[
                   (x,t)\mapsto (kx,\chi(k)t+b_k(x))
\]
for a sign character \(\chi\), with \(t\in\mathbb R/\mathbb Z\). Each \(b_k\) has a real lift by simple connectivity. Its average against invariant probability defines \(c_k\) modulo one. The composition law for real lifts differs by a constant integer, so averaging gives \(c_{kl}=c_k+\chi(k)c_l\) modulo one. To see that this constant action detects freeness, subtract the real averages from the lifts, obtaining mean-zero \(a_k\). Then
\[
                a_{kl}(x)=a_k(lx)+\chi(k)a_l(x)
\]
exactly. With \(h(x)=|K|^{-1}\sum_l\chi(l)a_l(x)\), the identity gives \(h(kx)=\chi(k)h(x)-a_k(x)\). Thus the gauge \(t\mapsto t+h(x)\) reduces the action to the constant one \((\chi(k),c_k)\). Conversely such a constant action on the product suffices. This proves the test.

For related general geometric context see [Kapovitch and Lytchak, *Structure of submetries*](https://www.mi.uni-koeln.de/~alytchak/preprints/submetry.pdf). The local lifting proof here uses the additional smooth pullback and Laplace identities from the observation algebra, including at singular orbits. The classification is conditional on the finite quotient hypothesis and retains the low eigenspace restriction throughout.
