# A sufficient condition by eigenfunction products, including every round sphere

The torus construction [TA](dimension_bands_anytime.md) used signed frequency shifts. The following construction only needs a bound on the changes of a finite list of integer labels under multiplication by observed functions. The basis is real and the allowed coefficients are the actual triple integrals of the manifold. In particular no group of character frequencies is needed.

## 1. General hypothesis and conclusion

Let \(Y\) be a closed connected Riemannian manifold, with normalized volume and a complete real orthonormal Laplace eigenbasis \(\phi_0=1,\phi_i\) for \(i\in I\), of energies \(0,\lambda_i>0\). Fix a finite complete cutoff \(\Lambda\) and write \(O=\{i:0<\lambda_i\le\Lambda\}\). Suppose the nonconstant basis members admit labels \(\nu(i)\in\{1,2,\ldots\}^d\) with at most \(b\) members per label. Require an integer \(l\ge1\) such that
\[
     T_{pij}=\int_Y\phi_p\phi_i\phi_j\ne0,\quad p\in O,\ i,j\in I
                   \quad\Longrightarrow\quad
     \|\nu(i)-\nu(j)\|_\infty\le l .
 \tag{1}
\]
The label dimension \(d\) is a property of the specified basis, not the dimension of the microscopic graph. No assertion of necessity is made.

**Theorem TN.** Under (1), for any prescribed \(\tau>0\) and any \(a>0\) there is one countably infinite bounded-degree graph with edge length \(a\), a finite-propagation reversible positive semidefinite stochastic transition \(P\), and a unital isometry \(U\) of the entire continuum \(L^2\) into its stationary space with
\[
     PU=UK,\qquad P M_{U\phi_p}U=UK M_{\phi_p}
                         \quad(p\in O),\qquad K=e^{-\tau\Delta}.
 \tag{2}
\]
The full spectral cutoff at \(e^{-\tau\Lambda}\) consists precisely of the transported observed modes. All stationary tensors with one observed factor at each instant agree exactly at arbitrary strictly positive integer waits, with no bound on their length. The same holds for every smaller complete cutoff. The graph, isometry and observation functions can also be common to a compact interval of positive times as in TW, with commuting transitions. The hidden spectrum is not prescribed by the comparison.

The proof uses two standard heat facts, positivity on the compact square and uniformly convergent spectral expansion, with the source given in [the time-moment note](time_moments.md). Write \(b_i=e^{-\tau\lambda_i}\), \(M_i=\|\phi_i\|_\infty\ge1\), and let \(c_*>0\) be the minimum of the heat density. We have
\[
                       \sum_{i\in I} b_i M_i^2<\infty .
 \tag{3}
\]
Indeed at time \(\tau/2\) the bounded diagonal of the heat kernel gives \(e^{-\tau\lambda_i/2}M_i^2\le C\). Sum the remaining factor by the finite heat trace at that time.

## 2. Spatial profiles and parameter choices

Use \(d\) copies of the cluster tree, **before** its conditional outcomes, and the positive type profiles and matrices of [TA, Sections 2–3](dimension_bands_anytime.md). In those formulas use \(l\) in place of \(L\). For \(N\ge2\) take \(\theta^N<e^{-\tau\Lambda}\), with \(\theta=0.724375\), and retain the earlier entrywise bound \(C_N\) in (5) of TA. Write \(B_*=B^{\otimes d}\) for the product mean motion and
\[
         \alpha_i=\bigotimes_{r=1}^d\alpha(\nu(i)_r),\qquad
         W_i=\bigotimes_{r=1}^d W_{\nu(i)_r}.
\]
The amplitudes \(\alpha_i\) have unit square norm over the clusters. Each \(W_i\) is a symmetric operator in the cluster measure, positive semidefinite with norm one, supported on the active clusters of \(\alpha_i\), and \(W_i\alpha_i=\alpha_i\). For neighboring labels as in (1), (6) of TA gives
\[
        W_j\alpha_i =\omega_{ij}^{-1}\alpha_j,\qquad
        \omega_{ij}=\prod_{r=1}^d
             \langle w(\nu(i)_r),w(\nu(j)_r)\rangle^{-1}.
 \tag{4}
\]
Each matrix is nonnegative entrywise and \(W_i\le C_N^d B_*\) entrywise. Here and below values outside the appropriate active supports are read as zero.

Choose \(H\ge2l\) so every observed label has maximum component at most \(H-l\), and
\[
          (1+4C_N^d)\sum_{\|\nu(i)\|_\infty>H} b_i M_i^2 < c_*/4.
 \tag{5}
\]
This is possible by (3) and the finite label bound. For all \(\|\nu(i)\|_\infty\le H\), the profile is identically 1 and \(W_i=B_*\). If \(T_{pij}\ne0\) with two or more of \(p,i,j\) observed, all three lie in this low region by (1), so \(\omega_{ij}=1\).

Take the remaining parameters as follows:
\[
 \begin{split}
  &0<\epsilon\le1/8,\qquad 12\epsilon\sum_{i\in I} b_i M_i^2<c_*/4,\\
  &c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},
          \qquad \kappa=\frac{(1-c)^{3/2}\epsilon^3}{(1+\epsilon^2)^{3/2}},\\
  &T>2l,\qquad
     b(2l+1)^d\left(1+\sum_{p\in O}M_p\right)
       \left(\sec(\pi l/(2T))^d-1\right)\le \kappa/2 .
 \end{split}
 \tag{6}
\]
In particular \(0<c<1\), and \(T\) is a single sufficiently large integer. Now all profiles are specified by TA. Each cluster has at most \(bK_*^d\) active labels by the finite active interval counts there. Unlike the parameters in the complex construction, the denominator in \(c\) is \(3\epsilon^2\) because the next calculation has three equal real covariance contributions.

## 3. Real conditional labels

Work separately at each cluster. Choose a finite positive cubature for the functions \(1,\phi_i,\phi_i\phi_j,\phi_i\phi_j\phi_k\) of its active indices. It exists with at most \(1+D+D^2+D^3\) points, \(D=bK_*^d\), because the expectation lies in the compact convex hull of evaluation vectors and the constant fixes an affine coordinate. Let \(y\) have this conditional law. Thus the conditional mean, covariance and third tensor of the active \(\phi_i(y)\) are the same as their continuum values even if the choices of nodes differ from cluster to cluster. All observed modes are active everywhere.

Independently choose symmetric signs \(Z,\ \xi_p\ (p\in O)\), and \(\sigma_i\) for the unobserved active indices, all mutually independent. Set \(V_p=\xi_p\). On the unobserved active indices put
\[
        F_{ij}=\sum_{p\in O:\,T_{pij}\ne0}
                    \frac{(\omega_{ij}-1)T_{pij}}{\kappa}\,\xi_p,
       \qquad (V_i)_{i\notin O}=(I+F)^{1/2}(\sigma_i)_{i\notin O}.
 \tag{7}
\]
The diagonal of \(F\) is zero because \(\omega_{ii}=1\). Its row-sum norm is at most \(1/2\): each \(p\) connects a row to at most \(b(2l+1)^d\) indices, \(|T_{pij}|\le M_p\) by Cauchy–Schwarz, and \(\omega_{ij}\le\sec(\pi l/(2T))^d\). Use (6). The symmetric square root exists and has row-sum norm at most 2 by its binomial series. Thus \(|V_i|\le2\). Conditional on the \(\xi\)'s, the high variables have mean zero and covariance \(I+F\). Hence all \(V_i\) are centered with unconditional covariance the identity. Also
\[
       \mathbb E V_p V_i V_j=(\omega_{ij}-1)T_{pij}/\kappa
             \quad(p\in O,\ T_{pij}\ne0).
\]
If \(i\) or \(j\) is observed, the right side is zero as noted above, and the left side vanishes by centering or sign symmetry. When \(T_{pij}=0\) the corresponding expectation vanishes as well.

Define for every active nonconstant label
\[
     A_i=\frac{\phi_i(y)+\epsilon
                  \left(\sqrt c\, Z\phi_i(y)+\sqrt{1-c}\,V_i\right)}
                  {\sqrt{1+\epsilon^2}},\qquad A_0=1 .
\]
Its conditional mean is zero and its covariance with the other labels is exactly the identity, by independence and the cubature. For every observed \(p\) direct expansion gives
\[
          \mathbb E A_p A_i A_j
              =\frac{1+3c\epsilon^2}{(1+\epsilon^2)^{3/2}}T_{pij}
                            +\kappa\mathbb E V_p V_i V_j .
 \tag{8}
\]
The mixed second-order terms from two \(V\)'s have zero contribution because the remaining continuum function is centered. The common sign with two occurrences gives the three equal contributions displayed. Thus (8) is exactly \(\omega_{ij}T_{pij}\) for nonzero \(T_{pij}\) and zero otherwise, including repeated indices. The constant label entries use the covariance directly. Furthermore
\[
                |A_i-\phi_i(y)|\le4\epsilon M_i,\qquad
                |A_i|\le2 M_i .
 \tag{9}
\]
All conditional probability spaces have uniformly bounded size, for example at most \(2^{D+1}(1+D+D^2+D^3)\). Unused directions in these spaces may be supplied explicitly by duplicating each atom with half its mass.

## 4. Operator and exact words

Give a site the cluster probability times its conditional mass. Use the mean and orthogonal conditional coefficients \(G_0=\mathbb E(G\mid\mathrm{cluster})\), \(G_i=\mathbb E(A_i G\mid\mathrm{cluster})\). Define
\[
          PG=B_*G_0+\sum_{i\in I} b_i A_i W_i G_i,\qquad
          U1=1,\qquad U\phi_i=\alpha_i A_i .
 \tag{10}
\]
There are finitely many active terms locally. The orthogonal coefficient decomposition gives self-adjoint operator positivity, the constant and isometry properties, and \(PU=UK\).

For entrywise positivity, divide an entry by the destination conditional mass and the mean kernel \(B_*(x,x')\) where positive. It is automatically zero when the latter vanishes. For low labels, (9) bounds the absolute error in the product of two labels relative to the corresponding product of eigenfunctions at the two sampled nodes by \(12\epsilon M_i^2\). All low \(W_i=B_*\). By (6) the total low error is below \(c_*/4\). The actual and reference high tails together cost at most the left side of (5). Thus the entry quotient is greater than \(c_*/2\) by the smooth heat density. Every allowed pair of conditional sites communicates. The graph of cluster tuples uses one elementary tree move in one factor at a time. It has uniformly bounded degree, as does its expansion to all conditional sites. The jump distance in that expansion is at most \(dNa\).

Since \(U\phi_p=A_p\) for observed \(p\), multiplying \(U\phi_i\) by \(A_p\) yields coefficient \(\alpha_i\omega_{ij} T_{pij}\) on active output \(j\) when \(T_{pij}\ne0\). Equation (4) removes precisely the factor \(\omega_{ij}\). The constant output is \(\delta_{pi}\), since \(\alpha_p=1\). Consequently \(PM_{A_p}U=UKM_{\phi_p}\) on the entire basis and by boundedness on \(L^2\). This proves (2). The low channel complement has norm at most \(\theta^N\), while every omitted energy has heat multiplier strictly below threshold, with a common strict gap by discreteness of the spectrum. These two bounds give the complete cutoff. All strictly positive-gap words now agree by iterating (2) and taking the last scalar product by isometry. For an interval of positive times take the smallest threshold, the common positive kernel minimum and the coefficient majorant given by its smallest time. Only the \(b_i\) need vary. This proves TN. \(\square\)

## 5. Verification on a round sphere

**Corollary TN-S.** Every round sphere \(S_R^d\), in particular \(S_R^4\), admits the comparison of TN for every finite spectral cutoff and every fixed positive time. All nonconstant complete bands contain the first spherical coordinates and therefore separate points. The comparison reaches all of the continuum \(L^2\) space. The same conclusion on existence holds for real projective spaces with their induced round metrics and for finite Riemannian products of these examples and circles.

**Proof of (1) on spheres.** Scale first to the unit sphere. Use a real spherical harmonic basis indexed by
\[
            0\le k_1\le k_2\le\cdots\le k_d,
\]
with two choices of sine and cosine at \(k_1>0\) and one at \(k_1=0\). The energy is \(k_d(k_d+d-1)\). Take the integer label \((1+k_1,\ldots,1+k_d)\), of multiplicity at most two. We recall the construction to justify the required coordinatewise product restriction.

On \(S^1\) use sines and cosines, including the constant. Given a homogeneous harmonic polynomial \(h\) of degree \(k\) in \(j\) Euclidean variables \(x\), extend it to a harmonic polynomial in \(x,z\) of degree \(m\ge k\) by
\[
        h(x)\sum_{a=0}^{\lfloor(m-k)/2\rfloor} c_a z^{m-k-2a}|x|^{2a},
       \qquad c_0=1,\quad
       c_{a+1}=-c_a\frac{(m-k-2a)(m-k-2a-1)}
                             {2(a+1)(2k+2a+j)}.
\]
Indeed \(\Delta_{\mathbb R^j}(|x|^{2b} h)=2b(2k+2b+j-2)|x|^{2b-2} h\) for the ordinary Euclidean second-derivative sum, so the terms cancel. On \(S^j\) the extension is a scalar function of \(z\) times \(h(x/|x|)\), since \(|x|^2=1-z^2\). The spherical volume separates into the lower angular volume times a function of \(z\). Thus at fixed top degree the extensions from orthogonal lower harmonics are orthogonal. After normalization they exhaust that degree. For the count, the dimension of homogeneous harmonics in \(j+1\) variables is
\[
             {m+j\choose j}-{m+j-2\choose j}
\]
with a vanishing term when \(m<2\). This equals the sum of the corresponding dimensions at degrees \(0\) through \(m\) in \(j\) variables by summing the binomials. The dimension formula follows by induction from the decomposition into harmonics and \(|x|^2\) times lower degrees: the displayed derivative formula maps the latter summand bijectively onto all polynomials homogeneous of degree two less, using their decomposition already established. The spherical energies follow by the polar-coordinate Euclidean Laplacian. The restrictions exhaust \(L^2\) by density of polynomials on the sphere.

A triple integral of separated harmonics on \(S^d\) factors, through successive integrations, into a product of radial integrals and a lower angular triple integral at every \(S^j\). Hence a nonzero triple integral forces the corresponding angular triple to be nonzero at every intermediate dimension. There, a product of degrees \(r,s\) is a polynomial of degree at most \(r+s\), orthogonal to any higher degree. Applying this in both orders to the two unobserved labels yields
\[
                      |k_j(i)-k_j(i')|\le k_j(p)\le l
                        \qquad(1\le j\le d),
\]
where \(l\) is the greatest observed spherical degree, or one if only the constant is observed. This is precisely (1). Scaling to radius \(R\) divides energies by \(R^2\) and leaves the product condition unchanged. On real projective space only the even top degrees survive, so the condition persists. For products, concatenate the labels and multiply the finite multiplicities. Include the single-factor constant labels in this concatenation. A nonzero product triple requires a nonzero triple on each factor, giving the same fixed finite componentwise bound. \(\square\)

In the spherical case an observed cutoff through degree two forces the round metric among smooth realizations of the same dimension by the argument of [the earlier spherical recognition theorem](../intrinsic_moments_20261216/sphere.md), after using injectivity of the two smooth heat steps to recover the instantaneous tensors as in TB. The countable model itself has a kernel. Its use of conditional cubature and prescribed coefficient rates is an existence construction with finite graph propagation. Neither the continuous metric nor its full instantaneous multiplication is asserted to be the microscopic graph metric or algebra.
