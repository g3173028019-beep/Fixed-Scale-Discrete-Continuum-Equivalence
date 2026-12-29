# Reconstructing smooth geometry from spectral counting and the multiplier algebra

We retain the [December 26 reached representation](../reconstruction_20261226/reverse.md) \((\mathcal H,1,T,A_f)\) of all positive-gap words on a finite real unital band \(V\). Fix the time unit \(\tau>0\), use the nonnegative Laplace convention, and put \(H=-\tau^{-1}\log T\). Require \(0<T\le I\) with trivial kernel, compact \(T\), a simple eigenline at one, and the complete cutoff of \(H\) through \(\Lambda\) equal to \(V\). First check the Gram, shift and insertion identities as in that chapter. In particular \(A_f1=f\). All steps below concern this one record at fixed spacing.

Three conclusions will be useful.

* A critical bound for the number of spectral levels counted with multiplicities forces smooth local charts out of the joint spectrum. No ambient manifold, prescribed topology on a completion of a regular locus, or transitivity test is needed.
* If the observed functions and their gradient products separate a conull subset of the recovered smooth base, the tests can use only the given operators. Derivatives of the observed family may vanish simultaneously at some points. All smooth competitors then factor onto the same base, even when they fail that separation condition.
* For arbitrary records there is a necessary and sufficient **operator completion criterion** allowing missing spectral lines. It quantifies over a countable list of real numbers and matrices. It need not be an effective decision procedure. The [scalar interval theorem](intrinsic_scalar.md) eliminates the completion search in a genuinely singular class where the dimension can exceed the maximum visible rank by five or more.

## Spectral recognition without a preassigned manifold

Let \(\mathcal K\) be a real separable Hilbert space with unit vector \(1\), and \(L\ge0\) self-adjoint with compact resolvent and simple kernel \(\mathbb R1\). Write \(N_L(E)\) for the dimension of its spectral subspace through energy \(E\). Fix an integer \(r\ge1\).

Take commuting bounded self-adjoint operators \(P_1,\dots,P_b\) with cyclic vector \(1\). Put \(Z\subset\mathbb R^b\) equal to their joint spectrum, \(\mu\) their unit vector law. Then \(\mathcal K=L^2(Z,\mu)\), \(P_i\) are the coordinate multipliers and \(\mu\) has full support. We use \(p(P)1\) and \(p\) interchangeably in this representation. Require the following two conditions.

1. For every polynomial \(p\), \(p(P)1\in\operatorname{Dom} L\), and
\[
       Lp=\sum_i h_i\partial_i p-\sum_{ij}B_{ij}\partial_{ij}p
                           \quad\text{in }L^2(Z,\mu).             \tag{1}
\]
Here \(h_i,B_{ij}=B_{ji}\) are restrictions of smooth functions on a neighborhood of the compact joint spectrum. Their values are fixed by the linear and quadratic polynomials in (1). Existence of extensions is a test on ordinary Euclidean functions.
2. At every \(z\in Z\) the matrix \(B(z)\) has rank at least \(r\), and
\[
                   \liminf_{E\to\infty} E^{-r/2}N_L(E)<\infty.  \tag{2}
\]

**Theorem R (recognition).** Conditions 1–2 imply that \(Z\) is a compact connected smooth embedded manifold without boundary of dimension exactly \(r\). The matrix \(B\) is positive semidefinite of constant rank \(r\), with image \(T Z\), and defines the inverse metric by contraction on covectors. Write \(g\) for this recovered metric. The measure \(\mu\) has a positive smooth density \(\rho\) relative to its volume, and
\[
                   L=-\rho^{-1}\operatorname{div}_g(\rho\nabla_g)
                                                               \tag{3}
\]
with its full self-adjoint domain. The unweighted condition is exactly \(h_i=\Delta_g p_i\) on the coordinate functions, equivalently \(\rho\) is constant.

Conversely, for every smooth closed connected \(r\)-manifold with a smooth positive probability density and (3), the multipliers of **all eigenfunctions up to some finite energy** satisfy 1–2. One may use any real orthonormal basis of that spectral subspace, deleting the constant. The cutoff can be enlarged to include any given finite observed band. Thus the coordinates themselves can be sought among spectral vectors.

### Proof of the recognition theorem

**Energy and invariant flows.** Smooth functions defined near \(Z\) belong to the operator domain after restriction and satisfy (1). Indeed one can extend by a cutoff to a large box and approximate in \(C^2\) by real polynomials, then apply closedness. For example approximate periodically by Fourier polynomials, then approximate each of finitely many exponentials together with its first two derivatives by ordinary Taylor polynomials. Symmetry and \(L1=0\) give
\[
    \langle u,Lv\rangle=\int_Z\sum_{ij} B_{ij}\partial_i u\,\partial_j v\,d\mu
                                                               \tag{4}
\]
by applying (1) to \(uv\). The form forces \(B\ge0\) pointwise. Insert \(u=v=\phi\cos(m\xi\cdot z)\) and then \(u=v=\phi\sin(m\xi\cdot z)\), add, divide by \(m^2\), and let \(m\) grow. One obtains \(\int\phi^2\,\xi^t B\xi\,d\mu\ge0\) for every smooth \(\phi\) and real \(\xi\). Use full support.

Extend \(X_i=\sum_jB_{ij}\partial_j\) smoothly with compact support in the ambient Euclidean space. Equation (4) gives
\[
                 \int X_i\phi\,d\mu=\int h_i\phi\,d\mu.
\]
For any smooth compactly supported combination \(Y=\sum_i a_i X_i\) the corresponding right-hand side is \(\int b_Y\phi\,d\mu\), with \(b_Y=\sum_i(a_i h_i-X_i a_i)\) bounded. For its flow \(\Phi_t\), apply this identity to \(\phi\circ\Phi_t\). Differentiation under the integral and Grönwall give, for nonnegative \(\phi\),
\[
 e^{-C|t|}\int\phi\,d\mu\ \le\ \int\phi\circ\Phi_t\,d\mu\
                         \le e^{C|t|}\int\phi\,d\mu,\qquad C=\|b_Y\|_\infty .
                                                               \tag{5}
\]
Thus each flow preserves the support in both directions. Bounded-time compositions of any fixed finite string obey uniform two-sided comparability.

**A local product before regularity is known.** Fix \(z_0\in Z\). Choose an invertible \(r\)-row principal minor of \(B\) there. By permuting and shifting ambient coordinates let the selected coordinates be \(u=(u_1,\ldots,u_r)\), centered at zero. Multiply the corresponding \(X_i\) by the inverse minor on a neighborhood and cut off farther away. The resulting \(Y_i\) satisfy \(Y_i u_j=\delta_{ij}\) on that neighborhood. Write \(F_t\) for the ordered composition of their \(r\) flows for times \(t_i\). The map \(\Psi(u,v)=F_u(0,v)\) for complementary coordinates \(v\) is a smooth coordinate chart after shrinking, by the inverse function theorem. It retains \(u\) as its first \(r\) coordinates. By (5) and the inverse composition, in this chart
\[
                    Z\cap\operatorname{image}\Psi=\Psi(U\times K)
                                                               \tag{6}
\]
for an open \(r\)-box \(U\) and a relatively closed subset \(K\) of the transverse box. No commutation or involutivity of the fields has been used.

**A spectral penalty for infinitely many transverse points.** Suppose a smaller transverse box about the chosen point still contains infinitely many points of \(K\). Take a closed central \(u\)-cube \(Q\) of positive side length in the chart. If needed shrink \(Q\) and the transverse box first, keeping room around both. For a real smooth transverse bump \(\psi\) supported inside that box, and any \(\phi\) supported in the interior of \(Q\), we have
\[
       \int_Z \phi(u)^2\psi(v)^2\,d\mu
             \asymp \int_Q \phi(u)^2 W_\psi(u)\,du,             \tag{7}
\]
where the comparison constants are independent of both test functions. The weight is continuous and strictly positive on \(Q\) if \(\psi\) is nonzero at a point of \(K\).

To see this, choose a nonnegative smooth probability density \(\chi(t)\) supported on small times and positive near zero. Average the middle expression in (5) for the compositions \(F_t\) applied to \(\phi^2\psi^2\). Insert a smooth cutoff \(\zeta(x)\) equal to one on all inverse images of the smaller closed boxes under those compositions, supported where the flows stay in the chart and \(u(F_t x)=u(x)+t\). This is possible for sufficiently small time support by the available margins. Changing variables from \(t\) to \(u=u(x)+t\) in the time integral gives (7) with
\[
  W_\psi(u)=\int_Z\zeta(x)\chi(u-u(x))
                   \psi\!\left(v(F_{u-u(x)}x)\right)^2d\mu(x).
\]
Only the region of definition of the chart is used in this formula, with zero integrand outside the cutoff supports. Continuity follows by dominated convergence. Positivity follows from full support by taking \(x=\Psi(u,v_0)\), where \(\psi(v_0)\ne0,\ v_0\in K\), and using \(\chi(0)>0\).

Pick any \(J\) disjoint transverse bumps \(\psi_1,\dots,\psi_J\), each nonzero on \(K\) and with disjoint closed supports. Inside \(Q\) pack at least \(c\delta^{-r}\) disjoint copies of a fixed smooth nonzero bump rescaled to side \(\delta\), with disjoint closed supports. Each product of such a bump \(\phi\) with one \(\psi_j\) is an ambient smooth function by extension by zero. Its Rayleigh quotient by (4) and (7) satisfies
\[
     \frac{\langle \phi\psi_j,L(\phi\psi_j)\rangle}
          {\|\phi\psi_j\|^2}
            \le C_1\delta^{-2}+C_J .                           \tag{8}
\]
Here \(C_1\) is independent of \(J\) and of the chosen transverse bumps. Indeed, boundedness of the chart derivatives and \(B\) bounds the energy by a constant times the integrals of \(|D\phi|^2\psi_j^2+\phi^2 |D\psi_j|^2\). For the first term, (7) uses the same positive continuous \(W_{\psi_j}\) as the denominator. For all sufficiently small \(\delta\), depending on the chosen finite list, each such weight varies by a factor at most two on each bump. For the second term the derivative weights have finite maxima and \(W_{\psi_j}\) has positive minimum on \(Q\). Their ratios can depend on the list, giving the additive \(C_J\).

The product functions have mutually disjoint closed supports, so their energies and squared norms add diagonally. For fixed \(J\) and all sufficiently large \(E\), take \(\delta=(2C_1/E)^{1/2}\) and use the min–max principle. It gives \(N_L(E)\ge c'J E^{r/2}\), with \(c'>0\) independent of \(J\). This contradicts (2) by first fixing arbitrarily large \(J\). Consequently the transverse point through \(z_0\) is isolated locally. Equation (6) proves the smooth embedded manifold assertion at every point.

**Metric, density and operator.** The flows in (5) are tangent to the resulting manifold. Thus \(\operatorname{im}B\subset T Z\), so equality and rank exactly \(r\) follow from the lower rank bound. This gives the smooth metric \(g\). To see smoothness of \(\mu\), use the local fields \(Y_i\) above on the single plaque. There \(\partial_{u_i}\mu=-b_{Y_i}\mu\) in distributions. Iterating after multiplication by a compactly supported smooth chart cutoff shows that every distributional derivative of the localized measure is a finite measure, hence its Fourier transform decays faster than every power. Fourier inversion gives a smooth density. Its differential equations and full support make it strictly positive. Taking the ratio to Riemannian volume gives \(\rho\). All smooth functions on \(Z\) extend to a neighborhood, by smooth local charts and partition of unity. Equation (4) and integration by parts now give (3) on the full smooth core. Elliptic self-adjointness on the compact boundaryless manifold gives equality of the closed operators. A disconnected \(Z\) would contradict the simple zero. The drift in (3) is \(-\nabla\log\rho\) acting on functions, detected by the coordinate differentials.

**Converse.** On a smooth compact manifold a finite collection of smooth functions embeds it, for example from finitely many supported coordinate charts and their bump functions. Spectral truncations for (3) approximate every smooth function in \(C^1\) by elliptic regularity and Sobolev embedding. Embeddings of a compact manifold persist under sufficiently small \(C^1\) changes, by local invertibility in coordinate minors and compactness of pairs off a neighborhood of the diagonal. Therefore all eigenfunctions up to some common finite energy give an embedding. Their polynomials are dense by Stone–Weierstrass, and the coordinate drift and cometric extend smoothly from the embedded image. The weighted elliptic Weyl law gives (2), or the ordinary Weyl upper bound and comparison of Rayleigh quotients by the maximum and minimum of the density suffice. This proves Theorem R.

## A criterion using only the reached operators

Start with \(A_f\) and the identity and generate the algebra \(\mathcal G\) by real sums, products and
\[
             (U,W)\longmapsto-\tfrac12 [[H,U],W].
\]
Require that these expressions act on and preserve the common smooth domain \(\bigcap_m\operatorname{Dom} H^m\) and extend to commuting bounded self-adjoint operators. Let \(\mathcal M\) be the von Neumann algebra they generate, using the real part after complexification. Require \(1\) cyclic for \(\mathcal M\). It is then separating, since an operator killing \(1\) kills the dense cyclic span. In particular a given vector is \(P1\) for **at most one** \(P\in\mathcal M\).

For each finite spectral cutoff \(E_0\ge\Lambda\), take a real orthonormal basis \(v_i\) of the nonconstant spectral subspace through \(E_0\) including a basis of the nonconstant part of \(V\). Test whether every \(v_i=P_i1\) for a bounded \(P_i\in\mathcal M\). If so, use these forced operators for Theorem R with \((\mathcal K,L)=(\mathcal H,H)\), including its cyclicity test on the finite tuple. Here \(h_i=\lambda_i p_i\) if eigenbases are used. Only the thresholds at distinct spectral levels need be tried. Success is independent of the basis within each included eigenspace.

**Theorem S (almost-everywhere separation).** Success for some \(E_0\) and \(r\) is equivalent to a smooth closed connected **weighted** base of dimension \(r\), with complete observed cutoff, whose functions generated from \(V\) by sums, products and gradient inner products separate points on a conull Borel subset. The base, metric, probability density and probes are unique up to one isometry preserving these structures and implementing the marked band identification. For an unweighted base add the drift test in Theorem R.

Every smooth closed connected unweighted competitor of arbitrary dimension with these data is a surjective Riemannian submersion onto this base. It pulls back the probes, intertwines the Laplacian on basic functions with (3), and has no extra spectrum through \(\Lambda\). Conversely every such submersion realizes the data. In particular the possible unweighted dimensions are exactly
\[
  D\ge r\quad\text{for constant }\rho,\qquad
  D\ge r+1\quad\text{for nonconstant }\rho.                     \tag{9}
\]
For dimension four the condition is \(r\le4\), with constant density required at \(r=4\).

**Proof.** Any smooth weighted realization has an injective heat step. The image of the reached space reduces it and the observed multipliers, by the positive-gap insertion argument. The reached smooth vectors are dense by spectral truncation and are actual smooth functions by elliptic regularity. Commutator calculation on them gives the genuine gradient multipliers, because the first-order drift drops out. Thus the reached space reduces all derived multipliers. Choose a countable generating family from a finite basis using the finitely iterated operations, with rational combinations sufficient by multilinearity. On the conull Borel subset in the hypothesis its joint value map is injective. This generates the full measurable algebra modulo null sets, for instance by exhausting that subset up to zero mass by compact subsets on which the continuous injective map is a homeomorphism onto its image. Therefore the reached space is the full \(L^2\), and \(\mathcal M\) the full \(L^\infty\) multiplication algebra. The converse in Theorem R supplies a successful finite cutoff, regardless of any simultaneous critical points of the original family.

In the other direction Theorem R constructs (3) and the spectral coordinates of the realization. The observed multipliers are included by the separating-vector property. The derived operators then act as multipliers of the corresponding smooth functions. The cyclicity of \(\mathcal M\) implies separation on a conull Borel subset. In detail, the closed span of bounded functions of that countable generating family applied to \(1\) is the whole \(L^2\), so each of the finitely many embedding coordinates agrees almost everywhere with a measurable function of that family. Intersect the finite conull sets. Equal derived values there imply equal embedding coordinates, hence equal points.

For an arbitrary smooth competitor \(Y\), the reached-space isometry \(U:\mathcal H\to L^2(Y)\) intertwines \(H\) and \(\Delta_Y\), and intertwines the derived multipliers with the genuine smooth multipliers there. Consequently it intertwines bounded Borel functions of the countable generating family. Their joint laws are equal because \(U1=1\). Every bounded function on the recovered base has a version of this form. In particular the images \(Uv_i\) of the embedding eigenfunctions are smooth, and \(U\) intertwines their multipliers with multiplication by \(Uv_i\) on its range. The map \(y\mapsto (Uv_i(y))_i\) has image exactly \(Z\) by equality of laws, compactness and full support. It gives a smooth surjection \(\pi:Y\to Z\), with \(Uu=u\circ\pi\) first on polynomials and then in \(L^2\). The product rule on coordinate pairs gives
\[
          \langle d(v_i\circ\pi),d(v_j\circ\pi)\rangle
                   =B_{ij}\circ\pi .
\]
Since the \(dv_i\) span everywhere on \(Z\), this says \(d\pi\) is a metric quotient at every point. Intertwining on smooth functions gives the prescribed basic Laplacian. The converse follows by pullback. The required pushforward of probability volume follows as well, either from the stated normalization or by uniqueness of the invariant probability for (3), using the smooth Poisson equation on the connected base.

The same argument applies to two separated weighted competitors by applying the reached-space identification in both directions. The maps are inverse by equality on smooth functions, and the cometrics and measures agree. This proves uniqueness. In equal dimension any unweighted competitor is a finite Riemannian covering and forces constant \(\rho\). For \(D=r+k,\ k>0\), use \(g+\epsilon^2\rho^{2/k} g_F\) on the product with a closed connected \(k\)-manifold \(F\). The basic operator is (3) and the vertical mean-zero subspace has energy quotient at least \(\lambda_1(F)/(\epsilon^2\max\rho^{2/k})\). Choose one positive \(\epsilon\) making this exceed \(\Lambda\). This recovers the dimension mechanism of [Theorem G2](../intrinsic_moments_20261216/intrinsic_geometry.md) in the present setting.

**An intrinsic dimension formula.** In this class \(r\) equals the maximum rank detected by principal minors over all finite tuples in \(\mathcal G\) as in the [canonical rank test](../reconstruction_20261226/canonical_rank.md). The upper bound follows from the smooth base. If the maximum were \(k<r\), take a tuple of \(k\) functions with independent differentials on a nonempty coordinate box, using the empty tuple if \(k=0\). The remaining derived functions have differentials in their span there. In product coordinates they are constant on positive-dimensional transverse plaques. Fubini rules out separation on a conull subset of this box. This proves the reverse bound. The spectral count and this derived rank thus agree even when the initial rank or the minimum derived rank is smaller.

## The general operator completion test

The preceding test has a built-in source of multipliers. When that source is insufficient, one can eliminate the quantifier over smooth manifolds by a spectral completion. This last test allows considerably more unknowns.

**Theorem C (all smooth targets).** For any integer \(D\ge1\) the records have a smooth closed connected unweighted realization in dimension \(D\) with the complete stated cutoff if and only if all of the following choices exist.

1. Append zero, finitely many or countably many real orthonormal basis vectors to the reached spectral basis. On them assign diagonal energies strictly above \(\Lambda\), locally finite with multiplicities. Call the resulting Hilbert space and diagonal operator \(\mathcal K,L\). Require (2) with \(r=D\).
2. Choose a finite spectral threshold \(E_0\ge\Lambda\) and one bounded real symmetric matrix \(P_i\) for each nonconstant eigenbasis vector \(v_i\) through \(E_0\), including a basis of the observed band modulo constants. Require \(P_i1=v_i\), pairwise commutation and cyclicity of \(1\) for the tuple. For observed basis members the matrix must preserve \(\mathcal H\) and act there by the specified \(A_{v_i}\).
3. Require the polynomial rule, smooth coefficient extensions and lower rank bound of Theorem R with \(r=D\), and zero drift on the resulting joint spectrum. For a test before constructing charts one can use
\[
 h_i=-\frac12\sum_{jk}(B^+)_{jk}
       \big(X_j B_{ik}+X_k B_{ij}-X_i B_{jk}\big),              \tag{10}
\]
where \(B^+\) is the Moore–Penrose inverse, \(X_j=\sum_l B_{jl}\partial_l\). The expressions are independent of smooth extensions by Theorem R. Equation (10) is the trace of the Hessian identity on the spanning gradients, with a minus sign for the nonnegative Laplacian.

**Proof.** Given a smooth realization, split off the reducing image of the reached space, choose a spectral basis on its complement, and use the converse in Theorem R with a sufficiently high finite eigenfunction embedding. The complement has no levels through \(\Lambda\) by the full cutoff requirement. Conversely Theorem R and zero drift turn the completed matrices into the entire ordinary heat geometry. On the reached summand the multipliers and spectral evolution have the original restrictions. Iterating the positive-gap words starting at \(1\) therefore gives every required tensor, with no extra band states. This proves both directions.

Theorem C makes no claim that the missing energies or multiplication matrices are unique, or finitely recoverable from the record. It replaces an unknown geometric space by a spectral and matrix feasibility problem with an explicit local regularity test. If the reached representation is already total for the requested smooth realization, the extra basis is omitted. In Theorem S even the coordinate matrices are forced, and the only coordinate search is over a discrete sequence of spectral cutoffs.

For an unmarked finite band, allow one common orthogonal identification preserving the unit and restricted step throughout. For a prescribed microscopic support graph the independent [graph criterion](../reconstruction_20261226/graph_criterion.md) applies to the same canonical data. Neither the completed spectral coordinates nor the recovered points are given labels of discrete sites.
