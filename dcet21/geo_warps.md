# Exact rigidity for rotational surfaces, spherical joins and projective warps

## 1. The classification

Use one smooth closed connected Riemannian manifold of dimension \(d\ge2\) and a complete finite nonconstant Laplace band, all observation orders and nonempty mixed waiting gaps, as in [F](../dcet2/lead_frame.md). In the main classification assume the band embeds the manifold. More generally a finite tuple in the algebra \(\mathcal A_F\) generated from the observed eigenletters by products, real linear combinations, constants and \(\Gamma(u,v)=\langle du,dv\rangle\) may supply the embedding. On surfaces a still weaker immersion hypothesis suffices.

Fix any infinite subset of a compact interval of positive times. Require one comparison with a bounded common jump radius on positively separated Euclidean sites. Define \(n_*\) to be the least positive Euclidean placement dimension, with value infinity if none exists. The same conclusions hold when minimizing over dimensions \(n\) admitting some freely chosen finite time list of rational rank greater than \(n\). On a **prescribed finite list** of rank \(r\) the obstruction for the infinite cases only excludes \(n<r\).

**Theorem G1.** On any closed surface with a nonzero Killing vector field, at a band whose gradient algebra contains an everywhere immersive tuple,
\[
       n_*=\begin{cases}
          3 &\text{for constant nonnegative curvature},\\
          \infty &\text{otherwise}.
          \end{cases}
\]
The same classification holds for all closed surfaces other than the sphere and real projective plane without a continuous isometry, by the [aspherical criterion IA](../dcet2/lead_aspherical.md). The constant positive examples include all round scales.

**Theorem G2.** In the following polar families with a gradient-algebra embedding, the minimum is exactly \(d+1\) for the listed metrics and infinite for every other smooth metric in that family. The angular round metrics have radius one. We write \(s\) for arclength along a normal geodesic, \(0<s<L\). The metrics are required to extend smoothly and nondegenerately over the indicated standard collapsed orbits. Overall rescaling is allowed.

1. A rotational sphere \(S^d\) with metric \(ds^2+A(s)^2 g_{S^{d-1}}\), both ends points. The admissible metrics are exactly round. The same holds for the rotational projective quotient, with one point and one exceptional projective equator.
2. The sphere \(S^{p+q+1}=S^p*S^q\), \(p,q\ge1\), with metric \(ds^2+A(s)^2g_{S^p}+B(s)^2g_{S^q}\), the first factor collapsing at zero and the second at \(L\). Only the round metric works. This includes \(S^1*S^2=S^4\).
3. A sphere \(S^{2m}\) with point endpoints and principal sphere \(S^{2m-1}\), \(m\ge2\). Allow independent coefficients \(A(s)^2,B(s)^2\) on the horizontal and vertical subspaces of the usual circle Hopf fibration of this principal sphere. Again only the round metric works.
4. On \(\mathbb{CP}^m\), \(m\ge2\), use the same horizontal and vertical coefficients, with left endpoint a point and right endpoint the projective hyperplane where the Hopf circles collapse. The admissible metrics are precisely the Fubini–Study metrics in this form. In particular this includes the four-dimensional \(\mathbb{CP}^2\).

For all the feasible cases just listed the threshold \(d+1\) also holds at any prescribed single positive step by the normal homogeneous lower bound. We use the old [D](../dimensions_20261227/duality_max.md) for the common positive upper construction and [NH](../dimensions_20261227/duality_max_multiplicities.md) for the single-step lower result. For a round sphere any nonconstant complete band includes the first coordinates. For a round real projective space it includes the even quadratics, separating antipodal classes. For a Fubini–Study space it includes the Hermitian coordinate quadratics, separating complex lines. Thus the effective homogeneous dimension is \(d\). The flat cases of G1 use the [flat quotient construction](../dimensions_20261227/duality_max_quotients.md).

The exclusion in G2 uses two different consequences of exact comparison. Finite trigonometric geodesic expansions alone still allow many deformations. The finite spectral support of products then eliminates the unwanted volume distortion.

## 2. Intrinsic radial coordinate

Suppose first that a tuple in \(\mathcal A_F\) embeds the manifold. Then reach is full. Indeed [C](../dcet2/lead_cost.md) constructs the multipliers of the entire algebra on the reached smooth vectors, and polynomial density on the embedded image gives full reach. Use the following two consequences of a finite-dimensional high-rank comparison.

* Every \(h\in\mathcal A_F\) has finite Laplace spectral support, by [C](../dcet2/lead_cost.md). Its restriction to every affinely parametrized geodesic is a finite sum of exponentials of real frequencies, by [DR](../dcet2/duality_record.md).
* The algebra is invariant under every isometry and every member lies in a finite-dimensional invariant space within the algebra. This follows inductively from the finite-dimensional complete band and equivariance of products and \(\Gamma\). In particular averaging over a compact group of isometries stays in the algebra. The same holds for differentiating with respect to its action.

On each family in G2 use the connected angular group acting transitively on each principal orbit, with interval orbit space parametrized by \(s\). Denote the invariant subalgebra by \(\mathcal B\). It separates the points of the interval. In fact the uniform closure of \(\mathcal A_F\) contains every continuous function on the source, and group averaging approximates every invariant continuous function. By the polar form \(\Gamma(h,k)=h'k'\) for invariant functions. On continuation along a normal geodesic every invariant function is even about each endpoint and hence \(2L\)-periodic. This follows from the reflections of the radial normal at the collapsed orbits, or the projective identification at an exceptional equator. The restrictions of \(\mathcal B\) therefore are polynomials in
\[
               z=\cos(\beta s),\qquad \beta=\pi/L .
\]
Indeed a finite exponential sum that is \(2L\)-periodic has frequencies in \(\beta\mathbb Z\), and evenness gives a cosine polynomial.

**Lemma G3.** The fraction field of \(\mathcal B\) over \(\mathbb C\) is \(\mathbb C(z)\).

To see this let \(K\) be the fraction field of its complexification inside \(\mathbb C(z)\). Pick a nonconstant \(h\in\mathcal B\). The extension \(\mathbb C(z)/K\) is finite separable since \(h\) is a polynomial. If its degree were larger than one there would be a conjugate \(\widetilde z\ne z\), locally a holomorphic branch away from finitely many points, with \(b(\widetilde z)=b(z)\) for every \(b\in\mathcal B\). Concretely, take a second root of the minimal polynomial of \(z\) over \(K\), which divides \(h(X)-h(z)\). Those roots are simple away from critical values. On a small regular complex neighborhood choose \(u,\widetilde u\) with \(z=\cos u,\ \widetilde z=\cos\widetilde u\). The identity for \(h\), differentiated in \(u\), and the identity for \(\Gamma(h,h)\) imply
\[
                               (d\widetilde u/du)^2=1.
\]
Consequently \(\widetilde u=\pm u+c\). By analytic continuation of the polynomial cosine identities every \(b(\cos u)\) has common period \(c\) or \(-c\). Since \(h\) is nonconstant, independence of its exponential terms makes \(c\) real and a rational multiple of \(2\pi\). The functions separate \([-1,1]\) on real values, so \(\cos(u+c)=\cos u\) for all real \(u\). Now \(c\in2\pi\mathbb Z\) and \(\widetilde z=z\), a contradiction.

**Lemma G4.** The function \(z\) restricts to a finite exponential sum on every geodesic.

If it is nonconstant on a particular geodesic, use G3 to express \(z=b_1/b_2\) with polynomials in the invariant functions. The denominator is not identically zero along that geodesic, since the range of \(z\) contains an interval and \(b_2\) is a nonzero polynomial. Use the finitely many frequencies in \(b_1,b_2,h\) on the geodesic to generate a free abelian group. Their exponential algebra is a complex Laurent polynomial ring in finitely many variables, by linear independence of the exponentials on every open interval. The ratio is integral over this ring since \(h(z)\) belongs to it and \(h\) is a nonconstant polynomial with constant leading coefficient. Laurent polynomial rings are integrally closed by unique factorization. Hence \(z\) belongs to that ring. The identity first holds where the denominator is nonzero and then everywhere by continuity. A constant radial coordinate needs no argument.

## 3. Determining the angular coefficients up to constants

Write \(D_a(s)\) for the inverse square of each angular coefficient in the list of G2. We first show that \(D_a(s)\in\mathbb C(z)\) on the regular interval. Use an embedding tuple from \(\mathcal A_F\) and its gradient Gram matrix. Along a fixed normal meridian their entries are trigonometric polynomials in \(e^{i\beta s/2}\), since that meridian is periodic with period dividing \(4L\). In the sphere cases the reflections at the ends negate the collapsing sphere factor. In the Hopf projective case reflection at the hyperplane is the half-turn on a Hopf fiber of the principal label and at the point it is antipodal. On the rotational real projective quotient work on the double cover, where the continued meridian closes after \(4L\). The functions lifted from the quotient retain their finite expansions.

The derivatives of each embedding coordinate along \(s\) and along any fixed angular Lie algebra field are also trigonometric polynomials along this meridian, by the finite-dimensional equivariance above. At its chosen angular label fix a round orthonormal tangent basis respecting the summands, realized by these Lie fields. Write \(J\) for the matrix whose columns are the meridian and angular derivatives, and \(C\) for the gradient Gram matrix of the embedding. On the interval, \(J\) has full column rank and
\[
          (J^\top J)^{-1}J^\top C J(J^\top J)^{-1}
                        =\operatorname{diag}(1,D_1 I,\ldots,D_l I).
\]
This formula also holds along the continued meridian, with reflected angular label and the reflected derivative columns. The reflection on the principal sphere factors here is central for the angular action and preserves the summands. Therefore the recovered coefficients are even about \(0,L\). Rational functions of \(w=e^{i\beta s/2}\) fixed by both \(w\mapsto w^{-1}\) and \(w\mapsto -w^{-1}\) belong to \(\mathbb C(w^2+w^{-2})=\mathbb C(z)\). Indeed first take the fixed field under sign change, then invert \(w^2\).

The kinetic energy in cotangent coordinates is
\[
                 2H=p_s^2+\sum_a D_a(s) Q_a .
\]
Here \(Q_a\) are the squared momenta on round sphere factors, or the squared vertical momentum and the difference of total round squared momentum and that vertical term for a Hopf split. These functions Poisson commute, since the Hopf vector generates round isometries. They are constants on geodesics. Choose an initial velocity with nonzero radial component and exactly one \(Q_a>0\). On this geodesic
\[
             \dot z^2=\beta^2(1-z^2)(2H-D_a(z)Q_a).
\]
The right side is rational in \(z\). A rational function \(R\) satisfying \(\dot z^2=R(z)\) for a nonconstant real finite exponential sum \(z\) must be a polynomial of degree at most two. In fact a finite pole \(c\) would make \(z-c\) a unit of the Laurent ring by coprimality of numerator and denominator. This is impossible since a nonconstant real sum has both positive and negative frequencies. Once poles are excluded, comparing the largest positive frequency on the two sides gives the degree bound.

It follows that \((1-z^2)D_a(z)\) is polynomial of degree at most two. At an endpoint where the corresponding angular direction collapses, smoothness prescribes leading inverse square \(1/\operatorname{dist}(s,\mathrm{end})^2\), with the round normalizations in the theorem. A noncollapsing direction has finite positive coefficient there. The standard background \(g_0\) with the same \(L\) has exactly those principal parts. Therefore
\[
                           D_a(z)=D_{0,a}(z)+c_a                       \tag{G1}
\]
for real constants \(c_a\). The standard inverse squares are as follows, with \(u=\beta s\).

| Geometry | \(D_{0,a}\) |
|---|---|
| Sphere, point endpoints | \(\beta^2/\sin^2 u\) on all summands |
| Rotational real projective | \((\beta/2)^2/\sin^2(u/2)\) |
| Spherical join | \((\beta/2)^2/\sin^2(u/2)\), \((\beta/2)^2/\cos^2(u/2)\) |
| Complex projective | \((\beta/2)^2/\sin^2(u/2)\) horizontal and \(\beta^2/\sin^2 u\) vertical |

The last row follows by projecting the sphere \((\cos(u/2),\sin(u/2)y)\) along the common phase. The vertical speed of the \(y\)-Hopf rotation loses its projection on the common phase, leaving the factor \(\sin(u/2)\cos(u/2)\), with the metric scaled by \(4/\beta^2\). These are the Fubini–Study scales from [D §7.4](../dimensions_20261227/duality_max.md).


## 4. Spectral support eliminates the volume change

Write \(p_a\) for the real dimension of summand \(a\). The angular volume is a fixed round measure times a radial factor \(w(s)\), and
\[
     w=w_0 Q(z)^{-1/2},\qquad
     Q(z)=\prod_a (1+c_a D_{0,a}^{-1})^{p_a}.                       \tag{G2}
\]
This is a polynomial positive on the closed interval. Every \(D_{0,a}^{-1}\) is a polynomial in \(z\). Here and below constant volume normalizations cancel at logarithmic derivatives. Let \(B_a\) denote the nonnegative round angular second-order operators, the total sphere operator on a single factor, or the negative square of the Hopf generator and its difference from the round operator in the Hopf case. In the latter case the horizontal operator is total minus vertical. Their actions are by smooth global differential operators on the source including both endpoints.

For clarity, all these \(B_a\) are polynomials of degree two in infinitesimal angular group actions. The round sphere operator is the sum of negative squares of plane rotations. On a complex sphere the unitary Casimir, formed from a basis orthonormal for an invariant inner product on \(\mathfrak u(m)\), has invariant positive definite symbol with two scalar coefficients on the horizontal and vertical summands. Therefore a linear combination with the negative square of the central generator has the round symbol. The round operator agrees since both are symmetric in the angular measure and kill constants, so the lower-order real first-order difference is zero. This also gives the required global extension via the given angular action. These operators commute with one another, the given Laplacian and multiplication by radial functions. Their eigenvalues on each eigenspace can be simultaneously diagonalized.

Set \(L'=L-\sum_a c_a B_a\). Its differential expression on the principal part is
\[
       L'=-\partial_s^2-(\log w)'\partial_s+\sum_a D_{0,a}B_a.
\]
This is a positive elliptic weighted Laplacian with the standard metric \(g_0\), symmetric for \(w\) times round angular measure. Put \(\varphi=-\tfrac14\log Q\). Up to a constant normalization \(e^\varphi\) gives a unitary between the two volume spaces. A product-rule calculation gives
\[
                  e^\varphi L' e^{-\varphi}=L_0+V,\qquad
                 V=|\nabla_0\varphi|^2-L_0\varphi .                 \tag{G3}
\]
The potential is smooth and real, and \(L_0\) is the nonnegative Laplacian of the standard homogeneous metric. These identities extend across the singular orbits since the ratio of the two smooth volume densities is positive and smooth. On the polar families the standard smooth structure is obtained in radial normal disk coordinates, so the standard backgrounds with the same \(L\) extend smoothly. Equivalently identify the backgrounds by the same angular labels and arclength on each normal disk.

**Rational meridian eigenvectors.** Each eigenvalue \(\lambda\) of \(L'\) has a nonzero smooth eigenfunction \(u\) whose restriction to some fixed meridian is nonzero and rational in \(e^{i\beta s/2}\), and for which all angular \(B_a\) act by scalars. To prove this, first \(L\) and the \(B_a\) preserve each finite-dimensional \(L\)-eigenspace and give a complete joint smooth eigenbasis in \(L^2\). Each joint vector also solves the \(L'\) equation, which by (G3) has the ordinary elliptic self-adjoint realization. Thus these vectors exhaust the \(L'\)-eigenvalues. By density, some \(h\in\mathcal A_F\) has a nonzero projection onto the joint space of any such eigenvector. Every \(h\) has finite \(L\)-spectral support. Therefore one can first project angularly by a polynomial in \(B_a\) on this finite sum and then by a polynomial in \(L\) to obtain \(u\). The angular projection stays in the algebra by the infinitesimal action property above. On it \(L\) acts by a meridian ordinary differential operator with trigonometric-rational coefficients, by (G1)–(G2). Differentiation preserves rationality in the indicated exponential. Choose a meridian where the resulting function is not identically zero. This proves the claim without assuming the whole algebra closed under \(L\).

Let \(\eta\) be the top exponential degree of \(w_0\) in units of \(\beta\), and \(D=\deg Q\), \(\alpha=D/4\). Along complex \(s\) with \(y=e^{i\beta s/2}\) tending to infinity one has \(D_{0,a}\to0\) and
\[
       (\log w)'=i\beta(\eta-2\alpha)+o(1).
\]
Here the prime is differentiation in \(s\). The standard \(w_0\) is a product of powers of \(\sin u,\sin(u/2),\cos(u/2)\) for \(u=\beta s\). The following entries include the actual spectral indexing of the standard background.
\[
\begin{array}{c|c|c}
   \text{geometry}&\eta&
       \{j:\ \beta^2 j(j+\eta)\text{ is a standard level}\}\\ \hline
   S^d\text{ with point endpoints}&d-1&\mathbb N_0\\
   \mathbb{RP}^d &(d-1)/2&\mathbb N_0\\
   S^{p+q+1}\text{ as a join}&(d-1)/2&\tfrac12\mathbb N_0\\
   \mathbb{CP}^m&m&\mathbb N_0
\end{array}
\]
Indeed the sphere spectrum is the ordinary harmonic-degree formula, the real quotient retains even degrees, and the Hopf quotient retains the circle-invariant even degrees on \(S^{2m+1}\). These eigenspaces exhaust the respective standard models by [D §§7.2,7.4](../dimensions_20261227/duality_max.md).

For each \(\lambda\), substitute the meridian eigenvector's leading Laurent power \(y^{2l}\), \(l\in\tfrac12\mathbb Z\), in its rational differential identity. The top term implies
\[
        \lambda=\beta^2 l(l+\eta-2\alpha)
               =\beta^2(l-\alpha)(l-\alpha+\eta)+C,\qquad
           C=\beta^2\alpha(\eta-\alpha).                          \tag{G4}
\]
This uses the rational identity after computing the logarithmic derivative. No continuation of an eigenfunction through a singular coefficient is required.

Since \(V\) is bounded, the ordered eigenvalues of \(L_0+V\) and \(L_0\), with multiplicities, differ by at most \(\|V\|_\infty\) by min–max. For a matched pair with \(j\to\infty\), (G4) implies that either \(l-\alpha-j\) or \(l-\alpha+j+\eta\) tends to zero in magnitude, allowing either branch separately for each pair. These expressions lie in \(\tfrac14\mathbb Z\). Hence for all sufficiently high pairs one of them is exactly zero. The high spectrum of \(L_0+V\), with ordered multiplicities, is exactly the spectrum of \(L_0\) translated by \(C\).

**Why this forces \(V\) constant.** For \(d>2\) this follows just from the first two terms involving the bounded multiplication potential. Here are details to avoid extra regularity or inverse-spectrum assumptions. Let \(Z(t)=\operatorname{Tr}e^{-tL_0}\), and write bars for normalized homogeneous volume means. The second-order Duhamel expansion gives
\[
 \frac{\operatorname{Tr}e^{-t(L_0+V)}}{Z(t)}
       =1-t\overline V+\tfrac12t^2\overline{V^2}+o(t^2).
\]
Indeed the diagonal of the heat kernel is constant by homogeneity. At order \(j\) the trace of the integrated term is bounded in modulus by \(Z(t)\|V\|_\infty^j t^j/j!\) by heat kernel positivity and composition. At the second order the normalized trace of \(V e^{-uL_0} V e^{-(t-u)L_0}\) tends uniformly to \(\overline{V^2}\) for \(0\le u\le t\). To check it, use the joint probability with density \(K_u(x,y)K_{t-u}(y,x)/Z(t)\) relative to normalized volume squared. Both marginals are normalized volume. Its distance from the diagonal tends to zero in probability uniformly, since the larger time is at least \(t/2\), its kernel bounded by \(Z(t/2)=O(Z(t))\) by heat Cauchy–Schwarz and Weyl's law, and the other heat converges uniformly to the identity on continuous functions. The latter also gives the assertion for continuous two-variable tests by approximation by sums of separated products. At times zero use the diagonal law.

On the other hand the ordered spectral identity gives this same quotient equal to \(e^{-tC}+O(t/Z(t))\), since only finitely many eigenvalues differ from the translated list. For \(d>2\), \(t/Z(t)=O(t^{1+d/2})=o(t^2)\). Therefore \(\overline V=C\) and \(\overline{V^2}=C^2\), so \(V\) is constant. The positive null vector \(e^\varphi\) of \(L_0+V\) then shows by integration that \(V=0\). Its null vector is constant, making \(Q\) constant.

For \(d=2\) the first-order trace identity still gives \(\overline V=C\). On the rotational sphere, every meridian is \(2L\)-periodic and the rational eigenvector argument uses \(e^{i\beta s}\) itself throughout. Thus \(l\) is integral. A nonzero correction has \(D=2\), \(\alpha=1/2\), \(\eta=1\), impossible for either vanishing difference in (G4). On the rotational projective plane a nonzero correction gives \(D=1\), \(\alpha=1/4\), \(\eta=1/2\), again impossible even for half-integer \(l\).

In (G2) constancy means each polynomial factor is constant, by additivity of degrees of nonzero polynomials. Since every \(D_{0,a}^{-1}\) varies, all \(c_a\) vanish. This proves the exclusion and concludes G2.


## 5. Closed surfaces and the immersion hypothesis

Every closed connected surface with infinite fundamental group is aspherical, by the classification of compact surfaces. For those surfaces use [IA](../dcet2/lead_aspherical.md). If the metric is flat and the gradient algebra has an immersive tuple, the subgroup generated by the lifted observed frequencies has rank two. Otherwise all the gradient expressions are constant along the same nonzero direction in the covering flat plane. Thus the flat quotient construction indeed gives three as the minimum. A constant negative curvature surface is excluded by the same aspherical theorem.

For a finite fundamental group the surface is \(S^2\) or \(\mathbb{RP}^2\). Suppose an immersive gradient tuple is available and that a high-rank comparison exists. By IA and its proof we may pass to the fully reached base \(Y\), a finite Riemannian quotient of the given surface. There a finite tuple of gradient expressions embeds \(Y\). All its conclusions about products and geodesic restrictions used in Sections 2–4 still hold. A nonzero Killing field descends to this base. Indeed its flow preserves the original complete eigenband and the heat. It consequently preserves the reached space, which consists exactly of pullbacks from \(Y\). The fibers are the common level sets of the smooth functions in this space, so the flow descends, smoothly by local sections and isometrically by the local isometry property of the cover. It cannot have trivial one-parameter action downstairs because the fibers are finite.

For completeness, on a smooth two-sphere with a nontrivial connected group of isometries take an effective isometric circle action, using compactness of the isometry group and a circle in the closure of the flow. The field has a zero by the Euler characteristic. At a zero the isotropy representation is faithful since an isometry fixing a point and its derivative is the identity. Therefore the weight is one up to sign and the zero has index one. There are exactly two zeros by the index formula. Elsewhere an isotropy element preserves both the nonzero field and orientation, hence the full tangent frame, and must be the identity. The orbit space is a compact interval by the tubular coordinates on regular circles and the normal disks at fixed points. A normal geodesic supplies arclength and keeps orthogonality by conservation of the Killing momentum. The metric is the rotational form of G2.

For the projective plane lift the Killing flow to the double covering sphere, then take the closure there. The deck involution commutes with the flow and its closure. For any effective circle subgroup as above the involution swaps the two fixed points, hence reverses the radial interval. On the principal part it acts as this reversal and a rotation depending a priori on radius. The absence of a mixed metric term makes that rotation constant by pullback of the metric. Freeness and order two force a half-turn. The quotient has exactly the rotational real-projective form of G2. Applying the preceding exclusions on \(Y\) shows that the original metric has constant positive curvature. Conversely the round cases were verified in Section 1. This proves G1.

## 6. Scope and dependencies

The lower argument uses conditional exact comparison only through C and DR. The later radial and spectral arguments are intrinsic to the continuum. An equality of simultaneous moments alone would not provide finite spectral support. The [general surface theorem](geo_surfaces.md) now resolves the remaining cases of metrics on the sphere and the projective plane with discrete isometry group. G2 makes no assertion of a general warped normal form for an arbitrary four-dimensional manifold. The algebraic proof of G3 and the trace calculation are included to make their use independent of classification results about radial Sturm–Liouville potentials. Background surface facts used in Section 5 are the standard surface classification, the compact Lie group theorem for isometries and the Poincaré–Hopf index theorem.
