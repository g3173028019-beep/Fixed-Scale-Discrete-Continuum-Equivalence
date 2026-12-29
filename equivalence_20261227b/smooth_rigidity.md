# A volume law and covering rigidity for one-sided fifth-order data

Use the notation and hypotheses of [Theorem J](smooth_joining.md). Suppose \(d\ge3\) and the source is generic as specified below. The target has no simplicity, square cyclicity or resonance assumption.

**Theorem JR.** Suppose \(D=d\) and the geodesic flow of \(Y\) is ergodic for Liouville measure. The five-insertion comparison forces

1. \(s=\operatorname{vol}Y/\operatorname{vol}X\) to be a positive integer. There is a smooth \(s\)-sheeted covering \(A:S_Y\to S_X\) intertwining the geodesic flows and carrying the full probe signals. In particular \(\pi_1(Y)\) is isomorphic to a subgroup of index \(s\) in \(\pi_1(X)\).
2. If \(X\) is simply connected, the manifolds are isometric with their marked probes.
3. If either geodesic flow is Anosov, there is a Riemannian covering \(p:Y\to X\) of \(s\) sheets with \(g=f\circ p\). Conversely such a covering reproduces every stationary scalar word. In particular the fifth-order comparison is equivalent to the full scalar comparison in this class. For complete-band comparisons one must also impose the absence of additional low modes.

The target ergodicity hypothesis can be replaced by the existence of one visible limit \(\nu=m_Y\) in Theorem J. Under that hypothesis \(D=d\) is automatic by (J6) and spectral counting. Under the weaker hypothesis that one visible limit has full support and \(\int g_0^2\,d\nu=1\), one still obtains \(D=d\), the integer volume law and a smooth flow map of that degree. When either flow is Anosov the Riemannian covering conclusion under this weaker hypothesis holds if the phase map is a local diffeomorphism, and always holds if the **target** flow is Anosov.

For clarity, at \(d=4\) this result excludes every equal-dimensional geodesically ergodic competitor of volume strictly between the source volume and twice that volume. With a simply connected source it excludes every larger-volume geodesically ergodic competitor in that dimension. General larger-volume targets with nonergodic geodesic flow, and arbitrary higher-dimensional targets, remain outside the classification.

## A generic scalar eigenfunction identifies oriented geodesic initial data

For a smooth real \(h\) on \(Z\), define
\[
  J_m(h)(z)=\big( \partial_t^j h_t(z)|_{t=0}\big)_{0\le j\le m},
       \qquad z\in S_Z .
                                                               \tag{R1}
\]
Only this proof uses geodesic jets. No derivatives are additional observations.

**Lemma JJ.** On a fixed closed connected manifold of dimension \(d\ge3\), for a residual set of smooth metrics every nonconstant real eigenfunction gives a smooth embedding \(J_{4d-1}(f)\) of \(S_X\). Thus orders zero through fifteen suffice in dimension four.

**Proof.** Fix a simple positive eigenvalue index and choose a local normalized real branch. Use [Lemma B of the December 26 variation proof](../reconstruction_20261226/curved_review.md). At one or several distinct points, infinitesimal metric variations vanishing near the points, with stationary eigenvalue, realize every finite jet of the eigenfunction variation compatible with the formal homogeneous eigenfunction equation. In normal coordinates the trace of each symmetric derivative of order \(j\ge2\) is fixed by lower orders and its trace-free part can be chosen arbitrarily. This follows recursively since the trace on symmetric tensors is onto, dual to multiplication by the metric quadratic form. Orders zero and one are free. The variation does not move the geodesic jets of the metric at the points.

Let \(m=4d-1\) and write a phase point as \((x,v)\), \(|v|=1\). At derivative order \(j\) the leading contribution to the variation in (R1) is \(T_j(v,\ldots,v)\), where \(T_j\) is the order-\(j\) symmetric derivative of the eigenfunction variation. Lower jets have already been chosen. Harmonic homogeneous polynomials give trace-free choices of \(T_j\).

* For two different base points all \(m+1\) differences can be varied independently by varying the first jet tuple and setting the second tuple to zero. In coordinates with \(v=e_1\), \(\operatorname{Re}(x_1+i x_2)^j\) is nonzero on \(v\). The pair space has dimension \(4d-2<m+1\).
* At a common base point take distinct nonantipodal directions \(v,w\). Choose \(e_1=v\), take \(w\) in the \(e_1,e_2\) plane and a perpendicular \(e_3\). For every \(j\ge1\), \(\operatorname{Re}(x_1+i x_3)^j\) distinguishes them since \(|w_1|<1\). The \(m\) differences at positive orders are independently variable, and the pair space has dimension \(3d-2<m\).
* For opposite directions the odd derivatives alone are independently variable. There are \(2d\) of them against a parameter space of dimension \(2d-1\).

For immersion take a unit tangent to the phase bundle, expressed by the Levi-Civita splitting as \((u,k)\) with \(k\perp v\). When \(u\ne0\), the highest derivative in the variation of the directional derivative of component \(j\) is \(T_{j+1}(v^j,u)\), with \(v^j\) denoting repeated entries. This can be made nonzero for every \(j\), using the real or imaginary part of \((x_1+i x_2)^{j+1}\) in a plane containing \(v,u\). The \(m+1\) equations are independent on a space of dimension \(4d-3\). When \(u=0\), take \(e_2=k/|k|\). The leading term for \(j\ge1\) is \(jT_j(v^{j-1},k)\), controlled by the imaginary part of \((x_1+i x_2)^j\). Here \(m>3d-3\), the dimension of the unit vertical tangent parameter space.

These triangular variation arguments give surjective parameter derivatives at each putative zero. To implement them with varying metrics, identify all unit tangent bundles by radial normalization from a background metric. Use the horizontal-vertical splitting for each current metric and normalize the tangent pairs similarly. The chosen variations vanish near the relevant base points, so these identifications contribute no terms there. Exhaust the distinct-point, nonantipodal and nonvertical strata by compact restrictions away from their missing boundaries. Within any restriction the bad set for the current metric is compact. Finitely many of the metric directions above give surjectivity near all its points, persisting for small parameters. Compactness excludes new bad points outside those neighborhoods. In each stratum the zero locus in the joint parameter and configuration space has dimension strictly below the parameter dimension, so its projection has measure zero by Sard's theorem. This proves open dense avoidance for each compact restriction. Intersect over the restrictions and the simple eigenvalue indices using generic simplicity. A compact injective immersion is an embedding. \(\square\)

We require this lemma together with cyclicity of the square, and separation by
\[
     h_0=f,\qquad h_{j+1}=\langle df,dh_j\rangle,\qquad
                    (h_0,\ldots,h_{2d}) .                       \tag{R2}
\]
For the equal-gap reduction and the use of [Theorem 5 in the scalar result](../reconstruction_20261226/curved_scalar.md), also take its residual assumptions of pair-sum uniqueness and immersion of (R2) on the regular set of a Morse probe. Those earlier results and Lemma JJ can be imposed simultaneously on the source. No such imposition is made on the target.

## From the joining to a map of known degree

Under the weaker full-support and second-moment hypothesis of Theorem JR, (J5) implies equality of whole scalar paths on the support of \(\rho\). The two projections of this compact support are all of \(S_X,S_Y\). The first point above any \(w\) is determined uniquely by
\[
                A(w)=J_m(f)^{-1}\big(J_m(g)(w)\big).             \tag{R3}
\]
Thus \(A:S_Y\to S_X\) is smooth and onto, \(f_0\circ A=g_0\), and invariance of the support gives \(A\Phi_Y^t=\Phi_X^t A\). Also \(A_*\nu=m_X\). The map arises from the observations and the generic source embedding.

Write \(\alpha_Z\) for the canonical contact form on \(S_Z\), with geodesic vector field \(V_Z\). Both \(\alpha_Y\) and \(\beta=A^*\alpha_X\) are invariant under the target flow and take value one on \(V_Y\). The following identity is the smooth case of [Croke and Kleiner, Lemma 2.1](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-39/issue-3/Conjugacy-and-rigidity-for-manifolds-with-a-parallel-vector-field/10.4310/jdg/1214455076.pdf#page=4). It does not assume that the second form is contact. For \(\alpha_t=(1-t)\alpha_Y+t\beta\), Cartan's formula gives \(\iota_{V_Y}d\alpha_t=0\), and Stokes gives
\[
   \frac{d}{dt}\int_{S_Y}\alpha_t\wedge(d\alpha_t)^{D-1}
      =D\int_{S_Y}(\beta-\alpha_Y)\wedge(d\alpha_t)^{D-1}=0.   \tag{R4}
\]
The last top-degree form annihilates the nonzero flow vector. If \(D>d\), the integral at \(t=1\) vanishes by pullback from a lower-dimensional space, contradicting positivity at zero. The opposite inequality is excluded by spectral counting.

For \(D=d\) orient the cosphere bundles by their contact volumes, whether or not the bases are orientable. Equation (R4) and the degree formula give
\[
                 \operatorname{vol}Y=\deg(A)\operatorname{vol}X,
                                                               \tag{R5}
\]
since each contact integral is \((d-1)!\operatorname{vol}(S^{d-1})\) times the absolute base volume. This proves the integer assertion even in the weaker case.

Now suppose \(\nu=m_Y\). Then \(A_*m_Y=m_X\). The derivative of \(A\) is nonsingular everywhere. Indeed for a compact small coordinate ball \(B\), \(m_X(A(B))\ge m_Y(B)\). A singular derivative at the center would send the ball of radius \(r\) into an \(o(r)\)-thick neighborhood of a proper linear subspace inside an \(O(r)\) ball, of volume \(o(r^{2d-1})\), contradicting the lower bound. Thus \(A\) is a proper local diffeomorphism and hence a finite covering. Since the domain is connected and the degree positive, its sheet count is \(\deg(A)\). The fiber \(S^{d-1}\) is simply connected for \(d\ge3\), so each bundle projection induces an isomorphism of fundamental groups. This proves part 1. When \(X\) is simply connected, the degree is one and (R5) gives minimum volume. The earlier equal-volume rigidity argument, which uses (J1) and the source separation and immersion conditions, gives the marked isometry. This proves part 2.

## From geodesic covering to Riemannian covering

Suppose the target geodesic flow is Anosov. The invariant one-form \(\beta-\alpha_Y\) vanishes on the stable bundle by forward contraction and boundedness on the compact manifold, and on the unstable bundle by backward contraction. It vanishes on the flow direction as well. Thus
\[
                            A^*\alpha_X=\alpha_Y.              \tag{R6}
\]
This proof works even under the weaker hypothesis, and its conclusion implies local invertibility by the contact volume identity. If the source flow is Anosov and \(A\) is already a local diffeomorphism, pull back its hyperbolic splitting through \(dA\), using boundedness of \(dA\) and its pointwise inverses on the compact domain. This gives the same conclusion.

Extend \(A\) homogeneously, \(\widehat A(w,r)=(A(w),r)\), to nonzero covectors in radius coordinates. It preserves the tautological one-form \(r\alpha\), hence the symplectic form, and carries \(H_X=|\xi|_X^2/2\) to \(H_Y\). Treat functions on the bases as constant along cotangent fibers. In the convention \(\{H,u\}=\partial_\xi H\cdot\partial_x u-\partial_x H\cdot\partial_\xi u\), the bracket
\[
                         \{\{H,u\},v\}=\langle du,dv\rangle
                                                               \tag{R7}
\]
is again a base function. Thus (R3), (R6) and naturality of Poisson brackets imply that \(\widehat A\) pulls each source function in (R2) back to its target counterpart. By injectivity of (R2), the base point of \(\widehat A(y,\eta)\) depends only on \(y\). Call it \(p(y)\). It is smooth by taking any local smooth nonzero covector section and composing with \(\widehat A\) and the bundle projection. It is surjective and \(g=f\circ p\).

Write \(\widehat A(y,\eta)=(p(y),\xi)\). Preservation of the tautological form says \(dp_y^*\xi=\eta\) for every nonzero \(\eta\). Hence \(dp_y^*\) is onto, so invertible in equal dimensions. Radius preservation gives \(|(dp_y^*)^{-1}\eta|_X=|\eta|_Y\). Therefore \(p\) is a local isometry and a Riemannian covering of degree \(s\) in sheet count. Conversely pullback by such a covering preserves normalized integrals and products and intertwines Laplacians. This proves part 3. \(\square\)

For example closed strictly negatively curved targets have Anosov and Liouville-ergodic geodesic flow, so part 3 applies in equal dimensions without any restriction on the volume. For these standard dynamical facts see [Wilkinson, introduction to geodesic flows](https://www.math.uchicago.edu/~wilkinso/papers/geostable.pdf#page=3). The argument does not infer preservation of the contact form merely from a smooth flow conjugacy.
