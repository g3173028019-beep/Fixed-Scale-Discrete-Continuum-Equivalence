# Recovering a manifold from a partial multiplication table

## 1. Data and the space of possible evaluations

Let a finite positive probability space carry a finite-dimensional unital real subspace \(V\) of its functions. Assume the observed forms are \(Q_j(f)=\int f^j\) for \(j=2,4\). Real polarization gives the entire symmetric four-tensor. For a conjugation-stable complex band take its real part. Real equivalences extend by complexification because the real moments determine the norms of \(u+iv\). In a complex unital realization conjugation itself is tested by the antiunitary criterion in [the sphere note](sphere.md). A Laplacian with simple zero mode distinguishes the unit up to phase.

Let \(b:\operatorname{Sym}^2 V\to W\) be the product map obtained by quotienting by the radical of the polarized four-tensor. Its kernel \(K\) consists of exactly the quadratic identities among the observations. Write \(fg\) for a symmetric tensor when no confusion results, and \(1\) for the observed unit. Define
\[
 Z=\{\ell\in V^*: \ell(1)=1,\quad (\ell\otimes\ell)(K)=0\},
 \qquad \hat f(\ell)=\ell(f).
\]
These equations depend only on the input. Every actual site evaluates to a point of \(Z\). So does every point of a continuous realization by continuous functions with full-support measure: an identity with zero squared integral holds everywhere. Conversely every point of \(Z\) satisfies every measured linear and quadratic point relation. This is a universal property among such relations, with no claim that all higher relations have been derived.

In particular the **moments-only** problem admits an exact intrinsic test for one distinguished completion. If \(Z\) is a compact connected smooth embedded four-manifold, a full-support measure on \(Z\) must reproduce the finite list of degree-at-most-four integrals of its affine coordinates. The next paragraph gives a criterion for a smooth strictly positive density with this property. This is weaker than identifying any preferred measure or metric. It does not exclude other completions whose image is a proper subset of \(Z\).

### Moment lemma

Choose \(1,\phi_1,\ldots,\phi_D\) a basis of the restrictions to \(Z\) of polynomial functions of degree at most four. The mean \(m\) of \(\phi=(\phi_1,\ldots,\phi_D)\) is specified by the observed moments, padding lower degrees with units. It is well defined on restrictions since site evaluations lie in \(Z\). Fix any smooth reference probability volume \(\nu\) of full support. The following conditions are equivalent.

1. A smooth strictly positive probability density on \(Z\) relative to \(\nu\) gives the required forms.
2. There is a full-support probability on \(Z\) giving the forms.
3. \(m\) lies in the interior of \(\operatorname{conv}\phi(Z)\) in \(\mathbb R^D\).
4. Every nonnegative polynomial of degree at most four on \(Z\) which is nonzero somewhere has strictly positive measured integral.

**Proof.** Conditions 3 and 4 are equivalent by supporting-hyperplane separation and the independence of \(1,\phi_i\). Condition 2 implies 4. To get 1 from 3 minimize
\[
 \Psi(t)=\log\int_Z \exp(t\cdot(\phi-m))\,d\nu.
\]
For every unit vector \(u\), the function \(u\cdot(\phi-m)\) is positive somewhere. By continuity one can choose neighborhoods in direction space and in \(Z\) with a positive lower bound there. A finite cover of the direction sphere gives uniform bounds \(\delta>0\) on the value and \(\epsilon>0\) on the mass of the corresponding patch. Hence \(\Psi(t)\ge\delta |t|+\log\epsilon\). At a minimum the gradient vanishes, giving exactly the prescribed mean for the normalized exponential density. The Hessian is positive definite since no nonzero combination of the \(\phi_i\) is constant. The zero-dimensional statistic case is immediate. This is the usual convex argument for a minimal exponential family, compare [Wainwright and Jordan, Section 3.5](https://people.eecs.berkeley.edu/~jordan/sail/readings/wainwright-jordan-fnt.pdf). The minimizing density is unique in this exponential family. On a positive-dimensional smooth \(Z\) the representing measure is far from unique: choose \(D+2\) disjoint smooth bumps and a nonzero real linear combination annihilating the \(D+1\) integrals against the density. Multiplication by one plus a sufficiently small multiple of that combination preserves all moments and strict positivity. \(\square\)

All tests use finite-degree information. Although the measured squared norms detect zero integrals of squares of quadratics, the supporting hyperplane test uses all quartics nonnegative on \(Z\). There is no general assumption here that such quartics must be sums of squares.

## 2. A metric from products that remain observable

Now let \(H:V\to V\) be a real symmetric nonnegative operator for \(Q_2\) with \(H1=0\). In a proposed smooth realization it is required to be the actual action of the positive Laplace–Beltrami operator on the retained functions. Equality of first compressed forms alone is insufficient. For example, if the first and second compressions of a self-adjoint operator agree with \(H,H^2\), invariance follows from the squared norm of the component orthogonal to the band. An invariant finite spectral subspace already has this property.

The subspace of symmetric tensors with observable product is
\[
 \mathcal D=\{t:b(t)\in b(1,V)\},\qquad b(t)=b(1,m(t)).
\]
Here \(m(t)\in V\) is unique since \(b(1,\cdot)\) is isometric. Linear combinations of products are allowed. For \(t=\sum f_i g_i\in\mathcal D\) form the tensor and scalar
\[
 C_\ell(t)=\sum_i d\hat f_i\odot d\hat g_i\big|_\ell ,
\]
\[
 2h_\ell(t)=(\ell\otimes\ell)((H\otimes I+I\otimes H)t)-\ell(Hm(t)).
\]
The symmetric tensor convention averages the two orders. Both expressions are independent of the chosen expansion. The equations arise from the product rule for the positive Laplacian. For background on polynomial coordinate formulas see [Bakry, *Symmetric diffusions with polynomial eigenvectors*, sphere example](https://arxiv.org/pdf/1403.7468#page=9). Our use of only the domain \(\mathcal D\) is important when products are incompletely retained.

Assume the following intrinsic hypotheses.

- \(Z\) is a compact connected smooth embedded manifold without boundary, of dimension \(d>0\).
- For every \(\ell\in Z\), \(C_\ell(\mathcal D)\) spans \(\operatorname{Sym}^2 T_\ell^* Z\). The equations
\[
                    \langle A_\ell,C_\ell(t)\rangle=h_\ell(t)
                    \quad(t\in\mathcal D)
\]
are consistent, with positive definite solution \(A_\ell\).

The solution is unique. It is smooth because in a chart one can choose independent equations locally and invert their smooth coefficient matrix. The candidate metric is \(g=A^{-1}\). These assumptions concern the quadratic identities, product span and a positive matrix test on the explicit algebraic set. They make no reference to a map from sites to a preselected manifold.

**Theorem G1 (equal dimension).** Under these hypotheses there is a smooth closed connected Riemannian manifold \(Y\) of dimension \(d\) realizing \(Q_2,Q_4,1,H\) on a smooth invariant band, with normalized volume, if and only if both of the following tests pass on the uniquely constructed \((Z,g)\).

- The coordinate functions \(\hat f\) give the observed moments for normalized Riemannian volume.
- \(\Delta_g\hat f=\widehat{Hf}\) for a basis of \(V\).

Every equal-dimensional realization is a connected finite Riemannian cover. A simply connected \(Z\) forces uniqueness. If both tests pass, the realizations in all dimensions are precisely pullbacks by surjective Riemannian submersions \(Y\to Z\) with minimal fibers. If one requires point separation there is exactly one realization up to isometry. For \(d=4\) this is a four-dimensional recognition and rigidity result conditional on the stated rank and regularity tests.

**Proof.** In any realization let \(p:Y\to Z\) be simultaneous evaluation. It is smooth, since in a basis its components are smooth and the image lies in the embedded manifold. For \(t\in\mathcal D\) the relation \(\sum_i f_ig_i=m(t)\) is an exact pointwise identity on \(Y\). Applying the positive Laplacian on \(Y\) shows that the pushforward of its cometric by \(dp\) solves the equations for \(A_{p(y)}\). By uniqueness this cometric equals \(A_{p(y)}\). Positivity forces full rank and makes \(dp\) an isometry on the horizontal space. Openness and compactness give surjectivity.

For a submersion the horizontal Hessian trace is the trace on the base, and the vertical correction on a pullback is first order. At this stage it might drift:
\[
 \Delta_Y(\hat f\circ p)=(\Delta_g\hat f)\circ p+
       d\hat f(dp\,T),\qquad
 T=\sum_\beta(\nabla_{v_\beta}v_\beta)^{\rm hor}
\]
for a vertical orthonormal frame. Merely determining the cometric does not remove \(T\). Section 3 handles the possible first-order term when the dimension is unrestricted.

In dimension \(d\) the map is a finite local isometry by compactness, and \(T=0\). Normalized volumes push forward correctly because the sheet count is constant. This proves necessity of both G1 tests. Their sufficiency uses \(Z\) itself: the examined coordinates have exactly the required tensor and are independent by positive definiteness of \(Q_2\). Every connected finite cover inherits the same data. Now assume both tests and allow arbitrary \(Y\). Since the \(d\hat f\) span all cotangent spaces by the embedded realization, the displayed identity forces \(T=0\). Conversely a minimal-fiber submersion intertwines the Laplacians. Its pushforward of normalized volume annihilates \(\Delta_g F\) for every smooth \(F\), so it is normalized Riemannian volume by the solvability of the Poisson equation for zero-mean smooth functions on a closed connected manifold. Point separation makes the map injective, hence an isometry. \(\square\)

## 3. The complete higher-dimensional alternative

Define a one-form test on the explicitly recovered \(Z\). Solve, pointwise and for every \(f\in V\),
\[
              d\hat f(B)=\widehat{H f}-\Delta_g\hat f.
\]
If consistent this gives a unique smooth vector field \(B\) because the differentials span. Require that \(-B^\flat=d\log\rho\) for a positive smooth function on all of \(Z\). This is the exactness test on the one-form, including its periods. Normalize \(\rho\,d\operatorname{vol}_g\) to probability. Finally test its coordinate moments against the input.

**Theorem G2 (minimum dimension).** Under the same rank and regularity hypotheses, a realization by the ordinary Laplacian of some smooth closed connected Riemannian manifold exists exactly when the three tests of consistency, exactness and moments in this section pass. Its least possible dimension is
\[
 \begin{cases}
 d, & B=0,\\
 d+1, & B\ne0\text{ as a field}.
 \end{cases}
\]
Any larger dimension is possible as well. In particular for an exactly four-dimensional realization, \(d\le4\) is necessary, and \(d=4\) requires \(B=0\). If \(d<4\), the data cannot separate all points of such a realization. This theorem concerns a specified invariant band. Completeness through a spectral threshold adds a further test below.

**Proof.** The submersion in G1 is forced before choosing a measure on \(Z\). Its mean curvature satisfies \(dp\,T=B\circ p\) by the coordinate equations. Thus on all smooth pullbacks the base operator is
\[
 L=\Delta_g+B\cdot\nabla .
\]
The pushforward of normalized volume has a smooth strictly positive density \(\rho\) relative to \(d\operatorname{vol}_g\). In submersion charts this follows from integration of a partition of unity in the fiber coordinates, with compactness ensuring local finite coverage. The identity
\[
 \int F LG\,\rho\,d\operatorname{vol}_g
   =\int \langle dF,dG\rangle_g\,\rho\,d\operatorname{vol}_g
\]
for all real smooth \(F,G\) follows by lifting and using integration by parts on \(Y\). Integrating by parts instead on \(Z\) gives \(B=-\nabla\log\rho\), including its global condition. All observed moments use this same pushforward.

If \(B=0\), G1 applies. Otherwise dimensions below \(d\) violate the rank test and dimension \(d\) would give a covering and \(B=0\). A realization in dimension \(d+1\) is the warped circle
\[
 Y=Z\times S^1,\qquad
 g_Y=g+\epsilon^2\rho(z)^2\,d\theta^2,\qquad \epsilon>0 .
\]
Its volume density is \(\epsilon\rho\) times the product density. On functions independent of \(\theta\), direct divergence gives
\[
 \Delta_Y F=-\rho^{-1}\operatorname{div}_g(\rho\nabla F)=L F .
\]
This proves sufficiency and the dimension bound. Extra ordinary compact connected factors with normalized product measure give all larger dimensions. \(\square\)

**Complete cutoff variant.** Suppose a full spectral subspace through \(\Lambda\ge0\) is required. A further necessary and sufficient test is that the recovered coordinate span is exactly the full low spectral subspace of \(L\) on \(Z\) with density \(\rho\). Necessity follows by lifting every base eigenfunction. For \(B=0\) the base works. For \(B\ne0\) on the warped circle take \(\epsilon>0\) with \(\epsilon^{-2}\|\rho\|_\infty^{-2}>\Lambda\). On the orthogonal complement of functions pulled up from \(Z\) every circle fiber has zero mean, so the circle Poincaré inequality and the vertical energy give a uniform lower bound strictly above the cutoff. The same construction with sufficiently small extra product factors works in larger dimensions. This is a spectral test on the explicitly determined base, not a claim of finite algebraic decidability for arbitrary spectra. No parameter is taken to zero.

**How the rank hypothesis is used.** On the sphere, degree two provides all products of degree-one coordinates and their differentials span. On the square torus in T6, mixed coordinates and their conjugates give cross terms. The identity \(z_i\bar z_i=1\) supplies each diagonal direction, so squares of individual characters need not be observed. On the simplex torus, \(z_i z_j\) and \(z_i\bar z_i\) likewise supply all terms after complexification and restriction to real parts. In all three examples the quadratic evaluations give exactly the stated base: on the tori recover unit phases from the inverse relations and express every higher retained label by a path of pair sums. In the simplex case the short relation forces the product of the five phases to be 1. In the spherical case use the polynomial reduction in [Theorem 1 and equation (2)](sphere.md). No auxiliary embedding needs to be chosen by an observer.

## 4. Same two norms, two different least dimensions

**Example G3.** On the unit round \(S^4\subset\mathbb R^5\) take \(V=\mathcal P_2\), the 20-dimensional space of real polynomial restrictions of degree at most two. Keep the round probability norms. Let \(K=x_1\partial_2-x_2\partial_1\) be the rotation field in the first coordinate plane. Compare
\[
 H_0=\Delta_0,\qquad H_c=\Delta_0-c K^2,\qquad c=1/4 .
\]
Both operators preserve this band. Both are real symmetric and nonnegative since \(K\) generates volume-preserving rotations. Both have the same simple constant kernel. The first data have minimum realization dimension four, the second have minimum dimension five. This remains true if the band is required to be the entire spectral cutoff through 11.

**Proof.** The quadratic evaluation space is the sphere and all pairs of linear coordinates are retained, as proved in the sphere note. The cometric for \(H_c\) is forced by the product rule to be
\[
 A=g_0^{-1}+cK\otimes K,\qquad g=A^{-1}.
\]
Its determinant relative to the round cometric is \(1+c|K|_0^2=1+c(x_1^2+x_2^2)\) by the rank-one determinant identity. Thus
\[
 d\operatorname{vol}_g=\rho_0^{-1}d\operatorname{vol}_0,\qquad
 \rho_0=\sqrt{1+c(x_1^2+x_2^2)}.
\]
As \(K\) is divergence-free in the round measure, \(H_c\) is exactly the divergence operator for \(A\) and that measure. Hence \(H_c=\Delta_g-\nabla_g\log\rho_0\cdot\nabla_g\). The density relative to metric volume is proportional to \(\rho_0\), nonconstant for \(c>0\). G2 excludes every ordinary four-dimensional Riemannian realization, and gives a five-dimensional realization with metric \(g+\epsilon^2\rho_0^2 d\theta^2\). In contrast \(c=0\) realizes on the unit sphere.

For the cutoff claim, rotations commute with the round Laplacian. On the degree-\(j\) harmonic subspace the eigenvalues of \(-K^2\) are among \(m^2\), \(|m|\le j\), by expanding monomials in \(x_1\pm i x_2\) and the other coordinates. Degrees up to two have eigenvalues at most \(10+4c=11\) for \(H_c\), and degrees at least three have eigenvalues at least 18. For the warped circle \(\epsilon=1/5\) gives a vertical lower bound \(25/(1+c)=20\). All constants here are fixed. \(\square\)

**A finite input for this example.** Use any positive cubature exact on \(\mathcal P_8\). The compact convex hull argument of [the sphere note, Section 3](sphere.md) gives at most \(N_8=\binom{13}{5}-\binom{11}{5}=825\) atoms. On the sampled space the sphere flag, the inner products and all retained products are intrinsic. Write \(P_j\) for orthogonal projection onto the recovered degree-\(j\) component. As additional discrete data select a real orthonormal pair \(h_1,h_2\) in the degree-one space. Define the skew map \(J h_1=-h_2,\ J h_2=h_1\), zero on the orthogonal complement in degree one, and \(J1=0\). Extend to degree two by \(J(fg)=(Jf)g+f(Jg)\) for first-degree inputs. This is well defined since the sole sphere relation is rotation invariant. The intrinsic band operator is \(4P_1+10P_2-cJ^2\). It agrees with the displayed differential expression by the recovered polynomial generators. Extending by a scalar 20 on the orthogonal complement makes the band a full finite matrix cutoff as well. This is an algebraic finite realization, with no claim of a positive graph generator. Indeed the sphere obstruction forbids such a generator: the first-degree unit vector and all its pair products obey the continuum first-order energy identity also for the weighted metric. The cubature argument supplies existence, whereas the 160-site graph in the sphere note starts from an independent combinatorial rule.

### A finite version with no cubature nodes to solve for

One may explicitly realize the same two norms by a product of one-dimensional finite rules. For \(m=5,4,3\), let the scalar law on \((-1,1)\) have probability density proportional to \((1-t^2)^{(m-3)/2}\). Take its five-node Gauss rule using the five real simple roots of the monic orthogonal polynomial of degree five. The nodes and weights are algebraic, since odd moments vanish and the even moments are \((2j-1)!!/[m(m+2)\cdots(m+2j-2)]\). Use a uniform nine-cycle for the last pair of coordinates. Recursively set
\[
 p_2(j)=(\cos(2\pi j/9),\sin(2\pi j/9)),\qquad
 p_m=(t_m,\sqrt{1-t_m^2}\,p_{m-1}).
\]
Equip the \(5^3\cdot9=1125\) labels with product weights and take the span of degree-at-most-two monomials in the entries of \(p_5\). A minimum separation \(a>0\) can be assigned on the labels independently.

Here are elementary checks of the rule. For any positive density on the interval the degree-five orthogonal polynomial has five simple interior roots: the product of the distinct factors at its interior sign changes, if of degree less than five, would contradict orthogonality by giving a nonzero integral of one sign. Take the integrals of the degree-four cardinal polynomials as weights. Division by the monic degree-five polynomial proves exactness through degree nine, and the squares of the cardinal polynomials prove strict positivity. The nine-cycle is exact for all circle frequencies of magnitude at most eight. Under round probability, the first coordinate has the scalar law just used by spherical slicing, and the remaining direction has the independent lower-dimensional round probability. For each monomial of total degree at most eight the lower sphere integral vanishes if its total degree in the lower coordinates is odd. Otherwise the remaining power of \(1-t_m^2\) is an integer and the scalar integrand is a polynomial of degree at most eight. Induction proves exactness on \(\mathcal P_8\). This formula is a constructive witness for the algebraic input. It does not explain a privileged geometry on the 1125 labels.

## 5. Limits of the recognition method

The algebraic locus \(Z\) is the largest set of evaluations allowed by the measured quadratic identities. It could be singular, noncompact or larger than an intended continuum. Failure of the smoothness or rank hypotheses is not an impossibility theorem. Once those hypotheses hold, the proof forces surjectivity rather than assuming all evaluations are attained. Full operator action on a retained subspace is stronger than testing a compressed bilinear form there. In particular the first-level counterexamples in the companion notes have too few products to determine the cometric. The minimum dimension in G2 is a dimension of smooth Riemannian realizations of the specified data, not the number of independent microscopic coordinates, a growth exponent of a graph or a count of its sites.
