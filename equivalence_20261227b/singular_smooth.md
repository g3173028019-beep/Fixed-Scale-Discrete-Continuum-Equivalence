# Smooth dimensions of simplex records

This proves the smooth assertions of [Theorem DS](singular_simplex.md). Use its \(s+1\ge3\) parameters \(p_i>0\), their sum \(N\), and \(l=\#\{i:p_i=1\}\). Normalize \(\kappa=4\) throughout the proof. For general \(\kappa\) multiply the resulting metric by \(4/\kappa\), keeping the specified \(\tau>0\).

On every smooth realization the intrinsic calculation in DS forces smooth functions \(X_i\) with values in the simplex, full joint support there, and
\[
     \Delta X_i=2N X_i-2p_i,\qquad
     \langle dX_i,dX_j\rangle=4(X_i\delta_{ij}-X_iX_j).          \tag{1}
\]
The Laplacian is nonnegative. The full spectral subspace through \(2N\) must consist exactly of affine functions of \(X\). A construction satisfying (1) and this last requirement suffices, by the polynomial calculation in DS. Write \(D\) for the manifold dimension.

## Faces, normal directions and radial density

For a nonempty proper set \(I\) of indices put \(X_I=\sum_{i\in I}X_i\) and \(p_I=\sum_{i\in I}p_i\). Write \(F_I=\{X_I=1\}\) and \(F_i=\{X_i=1\}\). These sets are nonempty by compactness and full support. Summing (1) gives the same scalar identities for \(X_I,p_I\).

At a point where \(X_I=0\), its Hessian endomorphism \(S\) satisfies \(2S^2=4S\) by differentiating the squared gradient twice. The trace is \(2p_I\), so \(S\) is twice an orthogonal projection of rank \(p_I\). In particular every \(p_i\) is an integer. The zero set is a smooth submanifold of this codimension, with that projection onto its normal space. This is the simple-zero argument of [Theorem I](../dimensions_20261227/intrinsic_scalar.md), applied to \(X_I-p_I/N\). It applies also to \(1-X_I\), giving
\[
        \operatorname{codim} F_I=N-p_I,\qquad
                         D\ge N-\min_i p_i .                     \tag{2}
\]
If \(X_i=X_j=0\) with \(i\ne j\), differentiating the mixed identity twice makes the corresponding projections satisfy \(P_iP_j+P_jP_i=0\). Testing on the image of one gives orthogonality. Thus at \(X_I=0\) the normal bundle splits smoothly and orthogonally into the rank-\(p_i\) images, \(i\in I\). At \(F_I\), each \(\nabla X_i\), \(i\in I\), is tangent. Indeed differentiate \(\langle d(1-X_I),dX_i\rangle=-4(1-X_I)X_i\) there. Consequently the mixed metric identities in (1) restrict unchanged to these faces.

From a point of \(X_I=0\) and a unit normal \(v=\sum_{i\in I}v_i\), the geodesic of that initial velocity obeys
\[
             X_I=\sin^2 r,\qquad X_i=\sin^2 r\,|v_i|^2
                    \quad(i\in I),\qquad 0\le r\le\pi/2 .       \tag{3}
\]
Indeed \(r=\arcsin\sqrt{X_I}\) has unit gradient in the regular region, so its gradient curves are unit-speed geodesics. The backward curve reaches the minimum set in time \(r\), which is the distance to this set by the unit-gradient bound. This identifies normal rays near zero, and flow on compact regular subintervals continues them up to \(\pi/2\). The ratios \(X_i/X_I\) are constant along the flow by (1), and the initial Hessians give their limiting values. Continuity gives the endpoint formula. Flow from a small normal sphere identifies the entire regular region with the corresponding unit normal bundle times \((0,\pi/2)\).

In particular, using \(I\) complementary to \(\{i\}\), the regular region about \(F_i\) has \(X_i=\cos^2 r\). Its unnormalized volume is
\[
       (\sin r)^{N-p_i-1}(\cos r)^{p_i-1}\,
                 dr\,d\omega_y(v)\,d\operatorname{vol}_{F_i}(y), \tag{4}
\]
where \(d\omega_y\) is unit spherical area in the normal space. In normal polar coordinates the logarithmic radial derivative of the density is fixed by \(\Delta X_i=-X_i''-X_i'\partial_r\log J\) and (1). The expression in (4) solves this first-order equation, and the leading normal volume \(r^{N-p_i-1}\) fixes its coefficient on every ray. Neither (3) nor (4) asserts that the tangential metric on a level is round.

At any partition into two sets with masses \(2\le p<r\), \(p+r=N\), the common regular level for \(X_I\) is both a rank-\(p\) and a rank-\(r\) normal sphere bundle. It is connected since the removed focal manifolds have codimension at least two. The Gysin argument of [Theorem B2](../dimensions_20261227/intrinsic_bundles.md) gives \(D\ge N-\gcd(p,r)\), strengthened to \(D\ge N-1\) when \(p\) is odd. That lower-bound proof uses only the two fibrations. It applies although the affine band contains other first eigenfunctions. For example \((3,4,5)\) has lower bound 11 by the partition \(3+9\), exceeding the corner bound 9. The constructions below give equality.

## Two singleton parameters force a missing eigenfunction at the corner bound

Call an index with \(p_i=1\) a singleton. For distinct singletons \(i,j\), let \(L_j\) on \(F_i\) be the rank-one normal summand corresponding to \(X_j\).

**Lemma DS1.** On every connected component of \(F_i\) the line bundle \(L_j\) is nontrivial. Consequently \(D\ge N\) for \(l\ge2\). If \(D=N\), every such component is a circle and every other singleton line has monodromy \(-1\) on that circle.

**Proof.** On a component with a unit section \(e_j(y)\) of \(L_j\), define in its regular polar region
\[
                u=\cos r\,\sin r\,\langle v,e_j(y)\rangle .
\]
Extend by zero on the other regular components. In the chosen region \(u\) is the product of \(\sqrt{X_i}\) with a smooth signed square root of \(X_j\), by (3). It is smooth through the initial focal set, since \(\sin r/r\) is smooth even and the signed linear normal coordinate is smooth. It tends to zero at \(X_i=0\) and has bounded gradient on the regular region, since each signed root \(z\) satisfies \(|dz|^2=1-z^2\) there by continuity across its zero set. Thus zero extension gives a global \(H^1\) function. Equivalently cut off in a strip of width \(\epsilon\) before \(r=\pi/2\). As \(u=O(\epsilon)\) there, the extra gradient is bounded and the strip has volume tending to zero.

For a signed root \(z\) of a singleton the product rule in (1) gives \(\Delta z=(N-1)z\) where it is nonzero, and hence by continuity wherever the root is smooth. For roots of different indices the mixed gradient is minus their product. Thus \(\Delta u=2Nu\) on the regular region. Its radial boundary term in integration by parts against \(u\) tends to zero by (4), bounded derivative and \(u=O(\cos r)\) at the outer end. At the inner end \(u=O(\sin r)\) suffices. Therefore
\[
                       \int |du|^2=2N\int |u|^2 .
\]
On every normal sphere reflection of the \(j\)-th direction preserves (4) and all the \(X\)'s, but changes the sign of \(u\). So \(u\ne0\) is orthogonal to the whole affine band. Its Rayleigh quotient contradicts completeness of the cutoff through \(2N\). At \(D=N-1\) a component of \(F_i\) is a point, where no line bundle is nontrivial. At \(D=N\) each component is a circle, on which a nontrivial real line has the asserted monodromy. \(\square\)

## Three singletons and another label force one further dimension

**Lemma DS2.** If \(i,j,k\) are distinct singletons and the complement of \(I=\{i,j,k\}\) is nonempty, then \(D\ge N+1\).

**Proof.** Assume \(D=N\), the only remaining case by DS1. The face \(F_I\) has dimension three. On it form the eight-sheeted cover \(\widehat F_I\) whose points are choices of germs of smooth signed square roots \(z_i,z_j,z_k\) of \(X_i,X_j,X_k\). Each zero set on the face has codimension one with nondegenerate normal Hessian by the normal splitting above. In adapted coordinates the function is a squared transverse coordinate times a positive smooth factor. A smooth root has two possible germs even at a zero, since its transverse derivative is nonzero and its sign choice cannot switch across that zero. Local simultaneous choices give the cover with a free action by independent sign changes.

The map \(Z=(z_i,z_j,z_k):\widehat F_I\to S^2\) is a submersion. In the pulled-back metric its differential satisfies
\[
                    \langle dz_a,dz_b\rangle=\delta_{ab}-z_a z_b
\]
by (1) and tangency to \(F_I\), extending by continuity. Each connected component is a circle bundle over \(S^2\). Indeed the proper submersion is locally trivial by lifting short radial paths in coordinate balls using a horizontal complement to its kernel. The component covers the whole sphere by openness and compactness. The fiber components form a covering of the simply connected sphere, so each connected total component has connected one-dimensional compact fibers.

Over \((1,0,0)\), the fiber consists of choices of the other two root signs over \(F_i\). On any circle component of \(F_i\), these two choices both have monodromy \(-1\) by DS1. The derivative of a root at zero identifies its sign with the orientation of the corresponding normal line, which lies in \(TF_I\) by the splitting. Thus simultaneous reversal of \(z_j,z_k\) preserves each circle of this fiber. It therefore preserves every connected component of \(\widehat F_I\). Using the other two axes as well, the order-four group \(G\) of even sign changes preserves every component. It acts freely there, covering the three coordinate half-turns on \(S^2\).

On the other hand choose \(y\) with \(X_I(y)=0\), possible by the nonempty complement. Choose unit vectors in the three normal lines at \(y\), identifying the unit normal sphere with \(S^2\). By (3) the smooth map
\[
                  v\longmapsto\exp_y((\pi/2)v)\in F_I
\]
has coordinate squares \(v_i^2,v_j^2,v_k^2\). It lifts to the cover because \(S^2\) is simply connected. Its composition with \(Z\) equals \(v\) up to three constant signs, since each coordinate has regular zero set and a smooth signed square root of its square has fixed choice on the connected sphere. Precomposition by the same diagonal sign matrix gives a section of one component.

This is impossible for the free action just obtained. Orient the circle fibers, possible over the simply connected base. A section trivializes the oriented bundle using normalized arc length from that section, with a smooth fiber metric averaged over \(G\). Each nonidentity \(g\in G\) preserves fiber orientation. At a fixed base point a reversal of a circle would have a fixed point, and the orientation sign is constant over the connected base. Thus in this trivialization the action has form
\[
                   (v,\theta)\longmapsto (gv,\theta+\phi_g(v)).
\]
Lift \(\phi_g\) to a real-valued function on \(S^2\). Its average for normalized round area, taken modulo \(2\pi\), is independent of lift and defines a homomorphism \(G\to\mathbb R/2\pi\mathbb Z\). Indeed the composition identity for the lifts holds up to an integer multiple of \(2\pi\) constant on the sphere, and the area is invariant. For \(g\ne1\), \(\phi_g(v)+\phi_g(gv)\) is a constant multiple of \(2\pi\) by \(g^2=1\). At a fixed base point the free order-two rotation has angle \(\pi\) modulo \(2\pi\), so that constant is an odd multiple of \(2\pi\). Every nonidentity element would consequently have average \(\pi\) modulo \(2\pi\). The product of two distinct nonidentity elements is a third, contradicting additivity. This proves DS2. \(\square\)

## Raising the hidden spectrum without altering the record

**Lemma DS3.** Suppose a closed connected smooth model satisfies (1). Assume the preimage \(U\) of the simplex interior is a full-measure regular region with a smooth submersion \(X\) to that interior. Suppose the vertical bundle \(\ker dX\) has dimension \(m\ge2\), and in the original metric \(g\) the conditional fiber means satisfy, for some \(\gamma>0\),
\[
              \int_U |d_{\rm v}u|_{g^{-1}}^2
                       \ge\gamma\int_U |u|^2                    \tag{5}
\]
for every \(H^1\) function with zero conditional mean. All integrals use the original probability volume. For every finite \(M>0\) there is a smooth metric preserving that volume, (1) and the entire polynomial action, for which the spectrum orthogonal to functions of \(X\) is above \(M\).

**Proof.** Keep the horizontal distribution, its metric and orthogonality to the fibers. Change the vertical metric only by determinant-one factors supported compactly in \(U\). Volume and gradients of all functions of \(X\) are preserved, so their Laplacians are preserved by the divergence formula. This closed subspace reduces the Laplacian, since the polynomials split into a complete orthogonal basis there with the given eigenvalues.

Here are details extending the oscillation argument of [Lemma B1](../dimensions_20261227/intrinsic_bundles.md) to several base coordinates and corners. The region \(U\) is a product of the open simplex and a fixed compact manifold \(B\), with fibers identified with \(B\). Indeed the proper submersion over the open simplex is trivial by lifting straight paths from its barycenter. For each compact family of paths the lifts have compact range since \(X\) is proper over the interior, giving smooth dependence and inverse transport.

Cover \(B\) by finitely many smaller frame patches inside larger ones. In each larger patch orthonormalize a fixed vertical frame smoothly for the reference metric depending on the base. At a distinct positive-length plateau of a smooth periodic parameter \(\theta\) for each patch and each frame direction, multiply the vertical **cometric** along that direction by \(R>1\) and along the other \(m-1\) directions by \(R^{-1/(m-1)}\). Use disjoint plateau neighborhoods, with smooth cutoffs in \(\theta\) and the patch equal to one on the plateau and smaller patch, multiplying the logarithms of the factors. The resulting family \(A(z,\theta)\) of vertical cometrics at \(z\in U\) has fixed determinant. Its average satisfies
\[
               \bar A(z)=\int_0^1 A(z,\theta)\,d\theta
                                     \ge K g_{\rm v}^{-1}(z)
\]
for any prescribed \(K\) by choosing \(R\) sufficiently large, uniformly on \(U\). At each \(z\) one patch contributes all \(m\) orthonormal directions on separate plateaus. Take \(K\gamma>M\).

Use \(\theta=jX_1(z)\) modulo one. Include in the logarithms a smooth base cutoff supported in the interior, equal to one on an increasing compact exhaustion for \(j\to\infty\). Call the new forms \(A_j\), extended by the reference outside the modification. They are uniformly comparable to the reference, with constants depending on \(R\) but independent of \(j\). If the claimed gap fails for each choice, there are unit \(H^1\) functions \(u_j\) orthogonal to functions of \(X\), with new energy at most \(M\), by compactness of each smooth model. They are bounded in the original \(H^1\) norm. Rellich compactness on the original closed manifold gives a subsequence converging strongly in \(L^2\) and weakly in \(H^1\) to a unit \(u\) with the same orthogonality.

For every smooth vertical covector field \(\xi\) compactly supported in \(U\), completing the square gives
\[
         \int_U A_j(d_{\rm v}u_j,d_{\rm v}u_j)
              \ge 2\int_U A_j(d_{\rm v}u_j,\xi)
                                    -\int_U A_j(\xi,\xi).
\]
Integrate the middle term by parts in the vertical variables only. No derivative of the fast phase or base cutoff occurs. On the compact support the divergence is uniformly bounded, so \(u_j\) may be replaced there by \(u\) at a cost tending to zero. Integrate back by parts. The periodic average of each coefficient tested against fixed integrable functions is its \(\theta\)-average, by subdivision into periods in \(X_1\) for continuous tests followed by \(L^1\) approximation in product charts. Thus the lower limit is at least \(2\int_U\bar A(d_{\rm v}u,\xi)-\int_U\bar A(\xi,\xi)\). Taking the supremum over these fields by density gives
\[
               M\ge \int_U\bar A(d_{\rm v}u,d_{\rm v}u)
                 \ge K\gamma\int_U|u|^2>M ,
\]
a contradiction. Some single smooth metric therefore gives the desired gap. The use of compactness selects a metric at the given fixed scale. No lattice or comparison time varies in this proof. \(\square\)

## Constructions attaining the bounds

Use the unit sphere in \(\bigoplus_i\mathbb R^{p_i}\), with \(X_i\) the squared norm of the corresponding block. The spherical projection formula for gradients and the degree-two spherical harmonics give (1) directly. For example \(\nabla X_i=2(v_i-X_i v)\) with \(v\) the full unit vector and \(v_i\) the embedded block. The centered quadratic \(X_i-p_i/N\) is the restriction of a harmonic quadratic and has eigenvalue \(2N\). Interior fibers at fixed \(X\) are the products of the spheres of radii \(\sqrt{X_i}\), including two sign choices at a singleton. The conditional measures are uniform products by orthogonal symmetry. The boundary preimage is a null set of smooth lower-dimensional strata. These facts give the conditional measures on the following quotients by pushforward.

* **No singletons.** Use the sphere itself for \(c=1\). If every \(p_i\) is divisible by \(c=2\) or \(4\), use respectively the complex or quaternionic blocks and quotient by simultaneous right unit scalars. This is a free isometric action with round unit orbits of dimension \(c-1\). The quotient has dimension \(N-c\). The \(X_i\) are invariant and have horizontal gradients. Since the orbit volumes are constant, integration by parts against lifted smooth functions gives the same equations (1) downstairs. Each regular fiber is a quotient of a connected product of spheres. The Poincaré inequality (5) holds with \(\gamma=1\) by lifting to the product. On each sphere of dimension at least one and radius at most one the gap is at least one, and the product gap is the minimum. The conditional law lifts to the product law by orbit integration. The vertical dimension \(N-c-s\) is at least two since \(s\ge2\). Apply DS3 with \(M=2N\).
* **One singleton.** Take the antipodal quotient of the sphere. Each interior fiber is identified with the connected product of the other spheres by choosing the singleton sign positive. Its metric and conditional law are those of that product. The vertical dimension is at least \(s\). Apply DS3. This gives \(D=N-1\), the bound in (2).
* **Two singletons.** Use \(S^{N-1}\times S^1\) with the unit circle, and quotient by the group of two independent signs \(\epsilon_1,\epsilon_2\) on the singleton coordinates. Multiply every remaining block by \(\epsilon_1\) and the complex circle coordinate by \(\epsilon_1\epsilon_2\). This action is free. When the signs differ the circle action is antipodal, and when both are negative the sphere action is antipodal. The interior fiber in the quotient is the product of the remaining spheres with the circle by choosing both singleton signs positive. It has dimension at least two, and the gap in (5) is at least one. DS3 gives \(D=N\).
* **At least three singletons with a further label.** Use \(S^{N-1}\times B\) where \(B\) is a closed connected surface with a free action of \(G=(\mathbb Z/2)^l\). Such a surface is the connected regular cover of a closed orientable genus-\(l\) surface given by sending its \(l\) first handle generators to a basis of \(G\) and their partners to zero. The product of commutator relations is respected, and the covering metric is invariant. On the sphere take the independent singleton sign changes and leave other blocks fixed. The diagonal action is free. In the quotient the regular fibers are \(B\) times the remaining spheres by selecting positive signs. Their reference gaps are bounded below by \(\min(1,\lambda_1(B))>0\), with vertical dimension at least two. DS3 gives \(D=N+1\).

In all four cases the regular disintegration used in (5) follows directly from the stated products with normalized round measure or surface measure, since every sign sector has equal mass. The estimates extend from smooth functions to \(H^1\) by local product charts and Fubini. In each quotient the Laplacian on functions of \(X\) has exactly the polynomial spectrum of DS by (1) and density. DS3 therefore leaves exactly the required affine band.

**Three singletons and no other label.** Here \(N=3,\ s=2\). Use \(SO(3)\to S^2\), \(R\mapsto R e_3\). The right circle of rotations fixing \(e_3\) is the fiber, and the left group of determinant-one diagonal sign changes acts freely on \(SO(3)\). Begin with the bi-invariant metric induced by the ordinary Euclidean inner product on infinitesimal rotation vectors. Its horizontal metric projects isometrically to the unit sphere since \(v\mapsto v\times e_3\) is an isometry on \(e_3^\perp\). Scale the vertical circle to radius \(\epsilon\), keeping the horizontal distribution. The metric remains left-invariant and invariant by the right circle. Take the left finite quotient, of dimension three.

Upstairs the circle fibers have constant length, so the basic Laplacian agrees with that of \(S^2\) by integration by parts. The nonbasic part has Rayleigh quotient at least \(\epsilon^{-2}\) by the circle inequality. Choose \(\epsilon^{-2}>6\). Restricting to invariants under the left sign group is exactly passage to the finite quotient. On the base no linear function is invariant, and the only invariant quadratic harmonics are the traceless diagonal ones. Thus through energy \(6\) the whole band consists of affine functions of the three squared coordinates, with equations (1). This gives the least dimension three by DS1.

Any extra dimensions are supplied by a small flat torus product with first positive energy strictly above \(2N\). This completes all constructions.

## Dimension four

In nondecreasing order (2) requires the sum of the largest \(s\) integers to be at most four. For \(s=2\) the candidates are \(111,112,113,122,222\), writing the parameters consecutively. DS1 removes \(113\). The remaining four work by the constructions, with minimum dimensions \(3,4,4,4\). For \(s=3\) the possibilities \(1111,1112\) fail by DS2. For \(s=4\) only \(11111\) could pass the corner bound and fails by DS1. Larger \(s\) fail (2). This proves the asserted list.

The necessity of the complete cutoff is visible in \(1111\). The squared coordinates on the ordinary three-sphere already satisfy (1). They have the correct reached words if only those coordinates are observed. The extra low eigenfunctions rule out a complete first-band realization even in dimension four, and the surface construction attains five. The microscopic placement minimum for this same record is four by DS.
