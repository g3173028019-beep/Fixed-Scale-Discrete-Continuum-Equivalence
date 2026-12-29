# Dimension-sized labels on projective spaces

## 1. The sharp conclusion

Write \(\mathbb F=\mathbb C\) or \(\mathbb H\), \(b=\dim_\mathbb R\mathbb F=2\) or 4, and \(m\ge2\). Equip \(Y=\mathbb F P^{m-1}\) with the metric of the quotient of the unit sphere in \(\mathbb F^m\) by simultaneous right scalar multiplication of norm one, with any fixed overall scaling. Its real dimension is \(d=b(m-1)\). The comparison retains a complete finite Laplace band, its actual heat action at a fixed positive time, unit and inner product, and every stationary word at strictly positive integer gaps. A countable model is a single reversible chain with positive stationary probability masses and bounded probes. The incidence lower bound assumes finite Euclidean jump length and a positively separated site set. The geometry of that site set is not prescribed by the choice of harmonic basis.

**Theorem P.** For every nonconstant such band the least Euclidean dimension admitting a uniformly separated finite-propagation realization is \(d+1\). Existence holds on all of \(a\mathbb Z^n\) for every \(n\ge d+1,\ a>0\), with support containing every nearest-neighbor pair. In particular \(\mathbb C P^2\) has threshold five, as do a round \(S^4\), \(\mathbb{RP}^4\), and products of standard spheres of total dimension four when the band sees the indicated factor generators. The simultaneous products of arbitrary order at a single instant are excluded.

The lower bound uses [the shell obstruction CS](curvature_shells.md). Every nonconstant complete projective band includes the real entries of the line projector (modulo their constant part). These are restrictions of invariant harmonic quadratics and constants on the covering sphere, with no invariant linear forms. The upper bound will follow from [Theorem D](duality_max.md) once we give a real eigenbasis labelled by \(\mathbb N_0^d\) with bounded multiplicity and uniformly bounded changes under multiplication by any member of the given finite band. We give the details because a naive count of ambient coordinates gives \(bm\) rather than \(d\).

## 2. A separation of angular and radial degrees

Regard the unit sphere in \(\mathbb R^{bm}\) as a join of \(m\) spheres of dimension \(b-1\). Away from null sets write \(x_i=r_i u_i\), \(\sum r_i^2=1\), and each \(u_i\) in its unit group. The angular variables are independent Haar variables conditional on the radii, by invariance of the round measure. For a harmonic basis on this sphere choose degrees \(a_i\) in the individual angular variables and partial degrees \(K_1=a_1,K_2,\ldots,K_m\) with
\[
                 K_j=K_{j-1}+a_j+2l_j,\qquad l_j\in\mathbb N_0.
\]
There is precisely one radial factor per such choice for each tensor of angular basis functions. The resulting total degree is \(K_m\).

To verify this assertion, join two Euclidean spaces of dimensions \(p,q\ge2\) with harmonic homogeneous polynomials \(U(x),V(y)\) of degrees \(a,c\). The degree \(a+c+2l\) harmonic extension is
\[
 U(x)V(y)\sum_{j=0}^l b_j |x|^{2j}|y|^{2(l-j)},\qquad b_0=1,\qquad
 \frac{b_{j+1}}{b_j}=-\frac{(l-j)(2c+q+2(l-j)-2)}
                               {(j+1)(2a+p+2j)} .
\]
This follows by the ordinary Euclidean Laplacian on the two powers. The denominators are positive and the polynomial is nonzero. Angular orthogonality separates different choices at fixed total degree. Completeness follows by the generating function \((1-t^2)/(1-t)^p\) for dimensions of harmonic homogeneous polynomials in \(p\) variables. Multiplying the two generating functions and \(1/(1-t^2)\) for the index \(l\) gives the one in \(p+q\) variables. This dimension formula follows by the harmonic decomposition into a harmonic polynomial plus the squared radius times a polynomial of degree two less, obtained by the same radial differentiation formula. Iteration proves the assertion, including the orthogonality of successive partial-degree choices. With the angles and radial splitting fixed, simultaneous right scalar multiplication acts only on the angular tensors.

The Hopf fibers are unit spheres in real linear subspaces of \(\mathbb F^m\), hence totally geodesic. The positive Laplacian on pullbacks is the round Laplacian there by the horizontal trace formula and vanishing vertical mean-curvature trace. Thus taking right-invariant harmonic subspaces yields exactly a complete eigenbasis on \(Y\). The normalized measure pushes forward by transitivity. The top degree is even by invariance under \(-1\). There are only finitely many \(K_m\) in any fixed finite cutoff.

For three such basis vectors with nonzero triple integral on \(Y\), the \(j\)-th partial degrees satisfy the triangle inequalities for each \(j\). Indeed, at fixed length of the first \(j\) Euclidean blocks and fixed remaining blocks, the angular dependence of the first \(j\) together is in spherical degree \(K_j\) there. This statement remains true after any linear combination with the same degree data. The product of two spherical polynomials has ordinary degree at most their degree sum, orthogonal to a higher harmonic. Cyclic permutation gives all inequalities. The same applies to the individual angular degrees \(a_i\). Consequently every such integer label changes by at most the largest retained top degree under multiplication by a retained function.

## 3. Complex projective spaces

For \(b=2\) use the angular characters \(u_i^{p_i}\), \(p_i\in\mathbb Z\), of degrees \(a_i=|p_i|\). Right invariance means \(\sum_i p_i=0\). A complex harmonic vector is fixed up to scale by these frequencies and \(K_2,\ldots,K_m\). Use the labels
\[
            (|p_1|,\ldots,|p_{m-1}|,\ K_2,\ldots,K_m).
\]
There are \(2(m-1)=d\) labels, and at most \(2^{m-1}\) possible angular sign choices since the final frequency is forced. Complex conjugation negates all \(p_i\) and leaves every label unchanged. Choose an orthonormal real basis within each conjugation-stable subspace. Its real dimension equals the original complex dimension. For a nonzero triple product in the real basis there is a nonzero complex term of precisely these labels, so the same coordinatewise bounds apply. This proves the required assertion, including \(m=2\).

## 4. Quaternionic projective spaces

Identify each angular sphere \(S^3\) with \(SU(2)\) and write \(V_a\) for the degree-\(a\) symmetric power of the complex standard two-dimensional representation. Its weights under the diagonal circle are \(-a,-a+2,\ldots,a\), with multiplicity one. The degree-\(a\) harmonics on \(S^3\) are the matrix coefficients of \(V_a\), transforming as \(V_a^*\otimes V_a\) under the left and right factors, up to exchanging duals. Here is an elementary justification. A highest homogeneous holomorphic monomial \(z_1^a\) on \(\mathbb C^2\) is harmonic and is one matrix coefficient. Left and right rotations preserve harmonic degree. These rotations span the coefficient space by irreducibility on each side. Schur orthogonality gives \((a+1)^2\) independent coefficients, the dimension already computed above. The symmetric powers are irreducible by the usual two raising and lowering operations on binary monomials. The multiplicity-free decomposition
\[
          V_a\otimes V_c
             =\bigoplus_{j=0}^{\min(a,c)} V_{a+c-2j}
\]
follows by comparing diagonal characters and complete reducibility. For the representation formula see [Nachtergaele, Clebsch–Gordan series](https://www.math.ucdavis.edu/~bxn/introduction_to_qss-lecture4-su2.pdf#page=6), with index \(a\) equal to twice the spin. Related harmonic background is in [Ahrens et al.](https://arxiv.org/abs/1612.04802).

On the left choose the individual signed weights \(p_i\) in \(V_{a_i}^*\). On the right couple the first \(j\) representations successively, writing \(t_1=a_1,\ldots,t_m=0\) for their partial degrees in the displayed tensor decomposition. The requirement \(t_m=0\) forces \(t_{m-1}=a_m\), and the final invariant space for a fixed admissible path is one dimensional. For \(m\ge3\), take the following tuple of integers:
\[
       (a_1,\ldots,a_m,\ |p_1|,\ldots,|p_m|,\
                   t_2,\ldots,t_{m-2},\ K_2,\ldots,K_m).
\]
Its length is \(m+m+(m-3)+(m-1)=4m-4=d\). For \(m=3\) the interior \(t\)-list is empty. For \(m=2\) one has \(a_1=a_2\), so take just \(a_1,|p_1|,|p_2|,K_2\), again the required four entries. The multiplicities are at most \(2^m\). In fact each fixed signed choice contributes one vector by angular left weights, the unique right path and the radial factors. Right tensor types and partial degrees are stable under conjugation because \(SU(2)\) irreducibles are self-conjugate. It negates the left weights. Hence the absolute labels are compatible with a real orthonormal basis as in Section 3.

For the signed left weights, any nonzero complex triple integral requires their sum in each coordinate to be zero, by invariance of sphere volume under the left circle on that coordinate. This bounds the change of the absolute weights. For the partial right types, rotate the **first \(j\) angular variables only**, simultaneously on the right, before integrating over the full covering sphere. Although this operation need not preserve the descended functions individually as functions on the quotient, it preserves round volume. Each of the three functions belongs to its \(t_j\)-isotypic space under this action by the partial tensor decomposition. The integral is an invariant trilinear form and can be nonzero only if the three partial types satisfy the triangle inequalities, by the displayed Clebsch–Gordan rule. Since all partial types of a retained summand are bounded by its total harmonic degree, this bounds the change in each \(t_j\). The remaining inequalities follow from Section 2. This proves the label assertion without a claim of simultaneous diagonalization of unrelated group actions. Indeed the successive partial right Casimirs commute by the nested decomposition, and the left circles commute with all the right actions.

## 5. Consequences and scope

Concatenating the labels for a product of factors adds the dimensions, multiplies their finite multiplicity bounds and preserves the finite change bound. Include each factor's constant label when tensoring. Together with the sphere and torus bases of [Theorem D](duality_max.md) this proves all the upper statements. The lower statements follow by [CS](curvature_shells.md). For a product with some factors absent from the observed band, apply this argument to the visible product. An unobserved product factor cannot be counted in a lower bound.

The same label count enters the [uniform growth construction](duality_max_growth.md). The monotonicity-only necessity, extending the sublinear condition in CS, is proved in the accompanying synthesis by contradiction along a sequence of suitable dyadic scales. These statements concern fixed positive waits and one linear probe at each observed instant. They make no claim of matching a site metric with the full quotient geodesic metric.

### Removing the sublinear envelope hypothesis of CS

For the products above, let \(L\ge1\) be finite and nondecreasing and suppose \(\sum_j1/L(2^j)\) diverges. In the interpolation step of [CS](curvature_shells.md) one needs a **single sufficiently large** \(k\) such that \(C(1+C_0k)^d L(1+C_0k)<c k^{d+1}\), using the largest among the finitely many radius constants \(C_0\) and the smallest lower constant \(c>0\). There are arbitrarily large \(j\) with \(L(2^j)\le j^2\), since otherwise the series converges. Take \(k=\lfloor(2^j-1)/(C_0+1)\rfloor\) along these indices. This gives the strict inequality, hence the common bound on all row level counts by the window-cover argument of CS. Polynomial interpolation of each row's constant projection now gives a common finite accessibility radius for 1. The projectors and the other prescribed coordinates have rank \(d\) on the product, so [CA](curvature_general.md) excludes the divergent series. Conversely the finite-sum case follows from the bounded-change labels and [E and F](duality_max_embedding.md). The stronger envelope can require omitting some lattice nearest-neighbor bonds.
