# Local realizations on complex projective spaces

26 December 2026. The bounded-degree construction in [atomic_local.md](atomic_local.md) extends to the complex projective plane and its higher-dimensional analogues. This note records each needed change, including a high-frequency estimate and a lower bound that uses only the intrinsic moment and shift data. The normalization agrees with [the projective recognition and finite example](curved_gap.md).

## AP1. Result and lower bound

Let \(Y=\mathbb{CP}^{q}\) for \(q\ge2\), with metric \(R^2g_{\rm FS}\) where \(g_{\rm FS}\) is the quotient of the unit sphere in \(\mathbb C^{q+1}\) by common phase. Put
\[
        d=2q,\qquad \rho_j=4j(j+q),\qquad s=\tau/R^2,\qquad
        \ell=\min(R,\sqrt\tau).
\]
Use a complete spectral cutoff \(\rho_l\le R^2\Lambda<\rho_{l+1}\), \(l\ge1\). Fix \(m=2r\) or \(2r+1\), \(r\ge2\).

**Theorem AP1.** For the stationary tensors through \(m\) insertions at arbitrary nonnegative integer gaps and the whole retained band with its given step, the minimum finite reversible site count is
\[
                        N_*\asymp 1+s^{-q}.
\]
The lower estimate holds already for static fourth moments and the two central waits 1 and 2 in the four-factor tensor. The upper estimate holds with positive masses and positive semidefinite transition, either with all entries strictly positive or with a connected graph of degree bounded in terms of \(q,l,r\) and jumps bounded by \(C\ell\). In the local version, minimum separation and covering radius are comparable to \(\ell\), and the graph distance with edge length \(\ell\) is comparable to the spherical-quotient distance among the sites.

In particular for \(\mathbb{CP}^2\) one has \(N_*\asymp1+R^4/\tau^2\), including at the first cutoff with just the constant and eight real centered modes. There is no requirement to discretize the five-dimensional sphere above the quotient.

**Proof of the lower bound.** Write \(P_x=xx^*\) for a unit representative of a projective point. Polynomials of degree at most \(j\) in the real entries of \(P_x\) are exactly the spectral space through degree \(j\). In fact their lifts are phase-invariant polynomials of bidegrees through \((j,j)\). The phase-invariant spherical harmonics at ordinary degree \(2j\) are precisely the harmonic parts of bidegree \((j,j)\), with eigenvalue \(2j(2j+2q)\) on the unit sphere. Conversely each monomial of this bidegree factors into entries of \(P_x\). The lifted and quotient eigenvalues agree because the quotient is a Riemannian submersion with geodesic circle fibers. Equivalently, the lifted gradients of invariant functions are horizontal and preserve the Dirichlet inner product, with normalized measure and constant fiber length. Density of polynomials excludes other levels.

Use the unit first-degree tuple
\[
                f(x)=\sqrt{(q+1)/q}\,(P_x-I/(q+1))
\]
in the real Hilbert space of trace-free Hermitian matrices. In [Theorem A5](atomic_criteria.md), the quadratic locus is exactly this projective image. Indeed the Hermitian trace-one variable \(P\) recovered by the inverse affine formula must satisfy \(P^2=P\) by the static quadratic relations, which gives a rank-one orthogonal projection. Every such projection occurs. The quadratic polynomial space is invariant under the step by the spectrum just established. The matrix \(\Gamma\) of A5 for the unit metric is the Gram matrix of the pointwise coordinate gradients, is positive semidefinite and annihilates \(f\) by its unit-length identity. For a horizontal vector \(v\) the derivative of the projection is \(vx^*+xv^*\), of squared Hilbert–Schmidt norm \(2|v|^2\). Thus \(\Gamma\) has constant rank \(2q\) throughout the locus. The A5 consequence at time \(s\) proves the lower estimate for small \(s\). For \(s\) bounded below adjust the constant and use \(N\ge1\).

## AP2. Exact polynomials at the required step

Use the unit quotient metric and \(t=s/2,\ h=\sqrt t,\ D=rl\) at sufficiently small positive \(t\). The distance of unit representatives \(x,y\) is \(\theta=\arccos|x^*y|\). Indeed the minimum spherical distance over the choice of phase is attained for \(x^*y\) real nonnegative, and that great-circle segment is horizontal. Write \(z=1-|x^*y|^2=\sin^2\theta\). Its radial density for fixed \(x\) and uniform \(y\) is \(qz^{q-1}\) on \([0,1]\). To see this, normalize \(q+1\) independent complex Gaussians and take the ratio of the sum of the last \(q\) squared moduli to their total. Consequently balls of small radius \(a\) have volume comparable to \(a^d\).

The positive Laplacian \(H\) at unit scale satisfies
\[
 Hz=4((q+1)z-q),\qquad |\nabla z|^2=4z(1-z),\qquad
 Hz^k=\rho_k z^k-4k(q+k-1)z^{k-1}.
\]
The first identity follows by centering a first-degree polynomial, the second by differentiating the spherical lift, and the third by the product rule. Hence the heat radial moments obey
\[
 e^{-\rho_k t} a_k t^k\le M_k(t)\le a_k t^k,\qquad
                 a_k=4^k q(q+1)\cdots(q+k-1).
\]
Indeed \(M_k(0)=0\) for \(k>0\), \(M_0=1\), and the derivative is \(-\rho_kM_k+4k(q+k-1)M_{k-1}\). Integrate with the exponential factor and use induction. The vector \((a_k)_{k=1}^D\) is the moment vector of the probability law proportional to \(a^{q-1}e^{-a/4}\,da\) on the positive half-line. Thus the same finite convex hull with a ball around the target as in [AS3](atomic_spheres.md) exists.

For a large fixed \(L\), \(n=\lceil L/h\rceil\) and a sufficiently large fixed integer \(p\), use the normalized smoothing polynomial
\[
       J(x,y)=c_n\left(\frac{\sin(n\theta)}{n\sin\theta}\right)^{2p}.
\]
It is a polynomial of degree \(M=p(n-1)\) in \(\cos(2\theta)=1-2z\), by the squared trigonometric sum. This is the required polynomial degree in the projection \(P_y\). On \([0,\pi/2]\) the estimates (1) of [AL2](atomic_local.md) follow unchanged by the radial density and the small-ball bounds. Take the latitude centers \(\theta_i=\arcsin\sqrt{b_i t}\) for the finite convex hull nodes \(b_i>0\). The averaged kernel first takes a point on the indicated latitude, then uses \(J\) from it. Its standardized moment vector for \(z/t\) differs from \((b_i^k)_{k=1}^D\) by at most \(C/L\) by the triangle inequality and \(|(\sin^2\theta)'|\le2\theta\). Use also the uniform cap of angular radius \(4Kh/5\) followed by \(J\), with fixed \(K\) large enough that every latitude lies within \(Kh/2\). The cap moment vector stays bounded.

These averaged kernels are still degree-\(M\) polynomials in \(P_y\), invariant under the stabilizer of \(x\). Averaging the lifted monomials over the unitary group on \(x^\perp\) and the phase on the line through \(x\) leaves only powers of \(|x^*y|^2\) and \(1-|x^*y|^2\). Thus each is a symmetric zonal polynomial. As in AL2, reserve fixed small positive probabilities for holding and for the cap kernel, then choose the latitude mixture by the interior convex hull to give exactly the first \(D\) heat moments. The density part is strictly positive everywhere, since the cap is open up to its boundary and the zero set of the smoothing polynomial for fixed final point has measure zero. The two quantitative estimates (2) of AL2 hold with \(d=2q\), using the radius-\(1/n\) ball about the target inside the cap for near pairs and \(\operatorname{dist}(z',y)\ge\theta/5\) for each intermediate point \(z'\) at far pairs.

## AP3. No hidden high multiplier enters the band

For a unit vector \(u\in x^\perp\) uniform on its complex unit sphere, the normalized radial eigenfunction at level \(j\) is
\[
               Z_j(x,y)=\mathbb E_u\!\left[
                  \big((x+u)^*y\,y^*(x-u)\big)^j\right] ,
\]
where the power is taken inside the expectation. Indeed the bidegree-\((j,j)\) polynomial under the expectation is harmonic because \((x+u)^*(x-u)=0\). It is phase-invariant in \(y\). The average is invariant under the stabilizer of the line of \(x\), has value 1 at \(x\), and is uniquely determined by these conditions in the degree-\(j\) eigenspace. For uniqueness, all invariant polynomials are polynomials in \(z\), and the displayed triangular Laplace action on powers has distinct diagonal values. Averaging any level-\(j\) harmonic over that stabilizer therefore gives its value at \(x\) times \(Z_j(x,y)\). Thus a zonal probability has multiplier \(\mathbb E_y Z_j(x,y)\) on the entire level. In particular the first \(D\) multipliers agree exactly by radial moment matching.

For an explicit coefficient check, phase averaging keeps equal powers of a coordinate and its conjugate, giving
\[
 Z_j(z)=\sum_{k=0}^j(-1)^k\binom{j}{k}^2(1-z)^{j-k}z^k
                 \frac{k!}{q(q+1)\cdots(q+k-1)} ,
\]
where the empty product is 1. The last factor is the \(k\)-th moment of the squared modulus of a uniform complex unit vector's first coordinate. The [finite checks](atomic_checks.py) verify the radial eigenvalue identity through level six at \(q=2,3,4\).

For all \(j\ge J_0\), use the elementary bound
\[
       |(x+u)^*y\,y^*(x-u)|
         \le \tfrac12(|(x+u)^*y|^2+|(x-u)^*y|^2)
         =1-z+z|U|^2,
\]
where \(U\) is the first coordinate of a uniform complex unit vector in \(\mathbb C^q\), and the expression at \(z=0\) is interpreted by continuity. Thus
\[
              |Z_j|\le 1-J_0(1-1/q)z+C_{J_0} z^2 .
\]
Since \(\mathbb E z=4qt+O(t^2)\), \(\mathbb E z^2=O(t^2)\), taking \(4J_0(q-1)>\rho_{l+1}\) gives a uniform upper bound \(1-c_*t\) with some \(c_*>\rho_{l+1}\) for all sufficiently small positive \(t\). For \(D<j<J_0\) use \(Z'_j(0)=-\rho_j/(4q)\) in the \(z\) variable, by the radial Laplace equation, to obtain \(1-\rho_jt+O_j(t^2)\). Shrink \(c_*\) if necessary, retaining \(c_*>\rho_{l+1}\). This proves precisely the margin needed in AL4.

## AP4. Sampling and localization

Two facts allow the sampling and edge replacement proofs to apply with constants depending only on the indicated dimensions and degrees.

1. The positive cubature of AS4 holds for projection polynomials through degree \(J\) on this quotient. Use the one-parameter unitary actions generated by \(iE_{aa}\), \(E_{ab}-E_{ba}\) and \(i(E_{ab}+E_{ba})\) for \(a<b\), with \(E_{ab}\) the matrix units. Their entries on the lifted sphere are trigonometric polynomials of degree at most one, so the restricted polynomial has degree at most \(2J\). The corresponding infinitesimal operators preserve degree and have \(L^1\) norm bounded by \(20J\) on the polynomial space by the convolution proof of AS4. Their vector fields span each tangent space by transitivity of the unitary action, so the gradient norm is bounded by a fixed constant times the sum of the absolute directional derivatives, uniformly by compactness of the unit cotangent bundle. The Voronoi argument of AS4 with a sufficiently small constant in the radius \(c/J\) therefore gives positive weights comparable to \(J^{-d}\), with separated sites and covering radius at most \(c/J\).
2. On every geodesic a projection polynomial through degree \(D\) is trigonometric of degree at most \(2D\), since it lifts along a horizontal great circle. The local interpolation, derivative and midpoint estimates of AL3 therefore hold with \(2D\) in place of \(D\). In particular the exponent \(A\) in its replacement bound is independent of \(p,L\). Geodesic subdivision for the Dirichlet estimate is valid also for endpoints joined by more than one minimizing path.

The rest of AL2–AL5 uses only these facts, the volume growth, the two kernel bounds and the spectral margin just proved. More explicitly, sample through degree \(\max(2M,2D+l)\). The finite density operator is diagonal on the evaluated orthonormal harmonics through \(M\), by exactness of pair products, and vanishes off their span. Keep the holding atom. For the dense version square this finite step directly. For the local version take \(2p>\max(d+2D,3d+A+2)\), then \(L\) sufficiently large. The signed replacements of AL3 preserve all polynomial actions through \(D\). The sum of their absolute contributions on a short edge is bounded relative to the positive reserve by
\[
            C L^{3d-2p}\sum_{j\ge0}(2^jK)^{2d+A-2p}.
\]
The same bound with exponent \(2\) instead of \(A\) controls deleted Dirichlet energy via paths. Both can be made arbitrarily small, so AL4 preserves positivity on short edges, the holding bound and the strict omitted spectral inequality after squaring. Cubature through \(2D+l\) pairs all required halves and optional middle insertions. The net cardinal is \(O(h^{-2q})\), and AL5 gives the asserted graph geometry. Finally, at larger \(s\) take a suitable integer power of a step with dimensionless time \(s/k\) in a fixed sufficiently small positive interval bounded away from zero. The low multipliers and strict cutoff hold at the new time, and the bounded cardinal now gives bounded degree. This proves AP1.

No finite design or particular numerical value of the uniform degree bound is asserted by this proof. It supplies positive weighted cubatures and graphs. The finite transition of [the separate projective construction](curved_gap.md) instead begins with an explicit independent set of labels and update rules.
