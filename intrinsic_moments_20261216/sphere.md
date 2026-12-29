# Recovering a round sphere from one finite band

Research note · 16 December 2026

The quadratic and quartic norms of an unlabelled spherical polynomial band determine its cutoff, dimension, degree filtration, and all products that stay in the band. They also determine a real algebraic sphere of candidate evaluations. A finite weighted graph realizes the four-dimensional first band using its entire first nonconstant eigenspace. Two extensions have different outcomes.

* A positive jump generator cannot match even the compressed round Dirichlet form once degree two is retained.
* For an unknown closed connected Riemannian realization, exact invariant Laplacian data through degree two force a Riemannian submersion onto the round sphere. In the recovered dimension this is an isometry. A nonround metric on \(S^4\) proves that degree one does not suffice, even with the entire first eigenspace, its eigenvalue and all moments of that eigenspace.

All results use a fixed band and a fixed discrete structure. No mesh parameter is sent to zero. The theorems are relative to stated classes of observations and completions.

## 1. Finding the generators without labels

Let \(V\) be a finite-dimensional complex space of functions in \(L^4(Y,\mu)\) on a probability space, identified up to null sets. The main discrete example has finitely many sites of positive mass. The observations are

\[
 Q_2(f)=\int |f|^2\,d\mu,\qquad Q_4(f)=\int |f|^4\,d\mu.
\]

An equivalence is a complex-linear bijection preserving these two forms. No basis, unit or product table need be supplied. The target \(\mathcal P_L(S^{m-1})\) consists of restrictions of complex polynomials of total degree at most \(L\) to the unit sphere with normalized surface measure \(\sigma\). Throughout \(m\ge3\), \(L\ge1\). The dimension of the candidate continuum is \(d=m-1\). Normalized moments alone carry no radius.

Polarization determines the inner product, linear in the first variable, and the positive semidefinite Hermitian form

\[
 G(f\odot g,h\odot k)=\int fg\,\overline{hk}\,d\mu
 \quad\text{on }\operatorname{Sym}^2 V.
\]

Indeed the coefficients of \(Q_4(\sum z_i f_i)\) in \(z_i,\bar z_i\) determine all these entries with known permutation multiplicities. Write

\[
 W=\operatorname{Sym}^2 V/\ker G,\qquad b(f,g)=[f\odot g].
\]

The quotient identifies isometrically with the span of actual products in \(L^2\). In particular the test \(b(f,g)=b(e,h)\) detects equality \(fg=eh\) at every positive-mass site. On a compact continuum with continuous functions and a measure of full support it detects pointwise equality everywhere.

**Degree lemma.** On the target, each nonzero polynomial restriction has a least representative degree, and

\[
 \deg(fg)=\deg f+\deg g\qquad (f,g\ne0).
\]

To see this, put \(q=\sum_{i=1}^m X_i^2\). The vanishing ideal of the real sphere over \(\mathbb C\) is \((q-1)\). Division in \(X_m\) leaves a remainder \(A(X')X_m+B(X')\), and evaluation at the two real roots over the open unit ball makes both coefficients vanish. The associated graded ring for total degree is \(\mathbb C[X_1,\ldots,X_m]/(q)\), since the leading form of every multiple of \(q-1\) is a multiple of \(q\). The quadratic \(q\) is irreducible for \(m\ge3\) because a product of linear forms has rank at most two. Thus the graded ring is a domain and leading terms multiply without cancellation. In particular

\[
 N_j=\dim\mathcal P_j
   =\binom{m+j}{m}-\binom{m+j-2}{m},
\]

with a zero second term for \(j<2\). The complex circle case has nonconstant units and is excluded from this argument.

**Locating the unit.** The equality \(Q_4(f)=Q_2(f)^2\) says exactly that \(|f|\) is constant almost everywhere. On the target, \(f\bar f\) then has degree zero, so the degree lemma gives precisely the line of constants. Require the nonzero equality set in the input to be one complex line minus zero. Pick a vector \(e\) on it with \(Q_2(e)=1\). It has \(|e|=1\). If the constant is supplied in the space we can take \(e=1\). Otherwise the normalized functions \(f/e\) realize the same two forms with \(e\) as the unit. Choice of phase is the only ambiguity in \(e\).

In these normalized coordinates write \(e=1\). The antilinear map \(J\) defined by

\[
 \langle f,Jg\rangle=G(f\odot g,1\odot1)
\]

is the orthogonal projection of \(\bar g\) onto \(V\). Require \(J\) to be antiunitary. Equality of the projected and original norms then gives \(Jg=\bar g\). This tests the real structure internally. Before dividing by \(e\), the same formula uses \(e\odot e\) and gives conjugation in the normalized coordinates.

**Locating the flag.** For every nonzero \(f\) compute

\[
 D(f)=\{g\in V:b(f,g)\in b(1,V)\}.
\]

Membership is a linear kernel test in \(g\). On the target the degree lemma gives

\[
 D(f)=\mathcal P_{L-\deg f}.
\]

Consequently the distinct values of \(\dim D(f)\), arranged increasingly, are \(N_0,\ldots,N_L\). For an unknown input call the distinct values \(r_0<\cdots<r_L\), with \(L\) determined by the number of distinct values. Define

\[
 F_j=\{0\}\cup\{f\ne0:\dim D(f)\ge r_{L-j}\}.
\]

On the target \(F_j=\mathcal P_j\). This is a finite algebraic prescription, since rank strata are specified by minors of matrices linear in \(f\). It need not be an efficient numerical algorithm. The issue here is exact recognition.

## 2. Intrinsic recognition and uniqueness

**Theorem 1.** The input is equivalent to a spherical band of the indicated class if and only if the unit and real-structure tests above pass and the following conditions hold.

1. \(L\ge1\), \(F_1\) is a \(J\)-stable complex subspace containing \(1\), and \(m=\dim_{\mathbb C}F_1-1\ge3\). Take any real orthonormal basis \(h_1,\ldots,h_m\) of the \(J\)-fixed part of \(F_1\ominus\mathbb C1\), and set \(p_i=h_i/\sqrt m\).
2. The relation \(\sum_i b(p_i,p_i)=b(1,1)\) holds. All monomials in the \(p_i\) of degree at most \(L\) belong to \(V\), and together with \(1\) they span it. To append a factor to a known monomial \(u\), solve \(b(u,p_i)=b(1,v)\). The solution \(v\), when it exists, is unique.
3. For every \(t\in\mathbb R^m\) and \(1\le k\le4L\),

\[
 \int(t\cdot p)^k\,d\mu=
 \begin{cases}
 0 & k\ \text{odd},\\[2mm]
 \displaystyle\frac{(2s-1)!!\,|t|^{2s}}
 {m(m+2)\cdots(m+2s-2)} & k=2s .
 \end{cases}
 \tag{1}
\]

Condition 3 is a finite collection of coefficient identities. Split the \(k\) factors into four groups of sizes at most \(L\), padding with units, and use \(G\) on the two pairs of real monomials. Thus all three tests use only the two input forms. Equivalently, once condition 2 holds, it suffices to test rotational invariance of these moment polynomials. The radial coefficients follow by applying the Euclidean Laplacian in \(t\) and using \(|p|^2=1\). Specifically, for \(M_k(t)=\int(t\cdot p)^k\,d\mu\),

\[
 \Delta_t M_k=k(k-1)M_{k-2},\qquad M_0=1.
\]

This recurrence also proves (1) for normalized surface measure.

**Proof.** Necessity follows from the degree lemma and the flag calculation. On the target, \(F_1\ominus\mathbb C1\) is the span of the coordinate functions, each of squared norm \(1/m\) and mutually orthogonal. Thus the choice of the \(h_i\) only rotates or reflects the target coordinates. Products and (1) follow.

Conversely the second condition puts \(p=(p_1,\ldots,p_m)\) on the real unit sphere. Evaluation \(P\mapsto P(p)\) is well defined on polynomial restrictions, and has image \(V\) in normalized coordinates. Polarizing (1) gives equality of all polynomial integrals through degree \(4L\). Applying this to \(|P|^2\) proves injectivity and preservation of \(Q_2\). Applying it to \(|P|^4\) proves preservation of \(Q_4\). In the original coordinates the map is \(P\mapsto eP(p)\).

The reconstruction is intrinsic under every equivalence. After aligning phases, an equivalence fixes the unit, intertwines \(J\), preserves every \(F_j\), and preserves each product that belongs to \(V\) because \(b(f,g)=b(1,h)\) is invariant. Its restriction to the real first-degree space is orthogonal and determines all other values by multiplication. The full complex-linear automorphism group of the target data is therefore \(U(1)\times O(m)\). In particular both \(L\) and \(m\) are unique without an initial choice of either. \(\square\)

If real unital observations are used instead, polarization gives the symmetric real four-tensor. The same tests work over \(\mathbb R\), omitting \(J\), and a unital equivalence extends by complexification because every term of \(|u+iv|^4=(u^2+v^2)^2\) is determined. For \(S^4\), the recovered \(F_1\) has dimension six and the first ranks, when present, are \(1,6,20,50,105\).

### The continuum selected by the quadratic relations

After normalization define the unital commutative algebra

\[
 \mathcal A=\operatorname{Sym}(V)\big/\langle 1_V-1_{\rm alg},\ \ker G\rangle .
\]

Here \(1_V\) is a degree-one generator. Under Theorem 1 there is an isomorphism of algebras with real structure

\[
 \mathcal A\simeq
 \mathbb C[X_1,\ldots,X_m]/\big(\textstyle\sum X_i^2-1\big).
 \tag{2}
\]

Indeed the sphere relation and the short products express every generator in terms of the \(p_i\), giving a surjection from the right side. Evaluation of each generator as its reconstructed spherical polynomial gives an inverse, since any relation in \(\ker G\) vanishes in \(L^2(\sigma)\) and hence on the whole sphere. The real unital characters respecting conjugation are precisely evaluations on \(S^{m-1}\). Thus the largest space satisfying these relations is itself a smooth real algebraic sphere. Its round unit metric comes from the recovered Euclidean first-degree coordinates.

Equation (2) describes the universal algebra for the observed quadratic relations. The actual microscopic multiplication algebra can be a proper quotient. For finitely many distinct evaluation points \(p(y)\), ordinary polynomial interpolation gives the full algebra of functions on those points, and there are additional vanishing polynomials. The distinction is essential to interpreting the recovered continuum.

## 3. Finite realizations at fixed scale

In the finite case (1) says that the recovered points and masses give positive cubature through degree \(4L\). With equal masses and distinct points this is a spherical \(4L\)-design in the sense of [Delsarte, Goethals and Seidel, §5](https://doi.org/10.1007/BF03187604). Recovering the points is the preceding algebraic step. Cubature gives the exact remaining test.

At least \(N_{2L}\) distinct points are necessary, since evaluation is injective on \(\mathcal P_{2L}\) by exactness of squared norms. At most \(N_{4L}\) points suffice for existence. Take the vector of a real basis of \(\mathcal P_{4L}\) omitting the constant. Its spherical average lies in the compact convex hull of its image, so Carathéodory's theorem supplies the required convex combination. Drop zero weights and merge duplicates. This proves existence for every fixed \(L\) without explaining why a given microscopic space picks out such a band.

### A graph selecting its own first band

The following family starts with a graph and its ordinary first eigenspace. Choose \(m\ge3,\ r>1\). A state consists of an index \(i\in\{1,\ldots,m\}\) and \(m\) signs \(s\in\{-1,1\}^m\), with uniform mass. A switch from \(i\) to any other index costs rate one. Flipping sign \(j\) has rate

\[
 a_{ij}=\begin{cases}
 1/2 & i=j,\\
 \beta=\big(r+m-1-(m-1)/r\big)/2 & i\ne j .
 \end{cases}
\]

Use the nonnegative graph Laplacian \(Hf(y)=\sum_z k_{yz}(f(y)-f(z))\) with those rates. All edges may have the same fixed length \(a>0\), independent of the conductances.

**Theorem 2.** The band of constants and the entire first nonconstant eigenspace passes Theorem 1 for \(L=1\) exactly when

\[
 r^2=3+\sqrt{2m+4}.
\]

For \(m=5\) this gives \(160\) sites, a four-dimensional sphere, and exact agreement of the restricted Laplacians for radius \(R=\sqrt{4/(5-4/r)}\) in the chosen operator units.

**Proof.** Decompose functions of the signs by the characters \(\prod_{j\in J}s_j\). In block \(J\) the matrix on indices is

\[
 H_J=mI-\mathbf 1\mathbf 1^T+2\operatorname{diag}_i\sum_{j\in J}a_{ij}.
\]

The empty block has eigenvalues \(0,m\). In each singleton block \(J=\{j\}\), direct substitution gives the strictly positive vector taking value \(r\) at \(i=j\) and \(1\) elsewhere, with eigenvalue \(\lambda=m-(m-1)/r<m\). It is the simple lowest eigenvector by applying Perron–Frobenius to a large scalar minus the matrix. If \(|J|\ge2\) and \(j\in J\), then \(H_J\ge H_{\{j\}}+I\). Hence the first nonconstant eigenspace is exactly the span of the \(m\) functions

\[
 y_j(i,s)=s_j\big(1+(r-1)\mathbf 1_{i=j}\big).
\]

They are orthogonal with equal norms. Their pointwise squared lengths sum to \(r^2+m-1\), so the normalized coordinates are \(p_j=y_j/\sqrt{r^2+m-1}\). Sign symmetry eliminates every monomial with an odd exponent, and permutation symmetry fixes the second moments. It remains to match the pure fourth moment, since \(\sum p_j^2=1\) then determines the mixed fourth moments. The equation is

\[
 \frac{r^4+m-1}{m(r^2+m-1)^2}=\frac{3}{m(m+2)}
 \quad\Longleftrightarrow\quad
 r^4-6r^2+5-2m=0 .
\]

Only the stated root is positive for \(r^2\) when \(m\ge3\). This calculation is also necessary for any unlabelled equivalence to a first-degree sphere. Such an equivalence must align the unit, so its remaining real orthonormal basis differs by an orthogonal matrix, and the required fourth tensor is isotropic in every basis. The degree-one round eigenvalue is \((m-1)/R^2\), giving the radius. \(\square\)

The graph selects its band before any points of a sphere have been chosen. In this example the recovered \(p\) even separates the sites, since the location of the large coordinate and the signs recover the state. The two abstract moment forms alone still do not identify these particular sites.

For one explicit interpretation of microscopic dimension, regard the graph as a one-dimensional cell complex and take its product with \(n-1\) finite cycle graphs for any \(n\ge1\). The resulting product cell structure has dimension \(n\). Use the sum of the graph generators, accelerating each extra factor until its first positive eigenvalue exceeds \(\lambda\). The first band is exactly the original one pulled back by projection, and normalized product mass leaves all its moments unchanged. This exhibits arbitrary invisible dimensions under one precise convention for \(n\). The extra sites cease to be separated by the retained functions. Neither that convention nor the extra factors are forced by Theorem 1.

## 4. Operator data and a fixed-band obstruction

Write \(E_j=F_j\ominus F_{j-1}\) with \(F_{-1}=0\). For a sphere of radius \(R\) the nonnegative Laplace–Beltrami operator on this band is

\[
 H_R|_{E_j}=\frac{j(j+m-2)}{R^2}I .
 \tag{3}
\]

One way to see this is to apply the spherical Laplacian to restrictions of homogeneous degree-\(j\) polynomials. The polar-coordinate formula gives the scalar in (3) modulo \(\mathcal P_{j-2}\). Self-adjointness and invariance of the lower degrees give (3) on the orthogonal difference. Polynomial restrictions are dense by Stone–Weierstrass. This also identifies the full round spectrum.

Thus matching a supplied compressed operator amounts exactly to testing (3) on the recovered spaces. If the operator acts on a larger Hilbert space, agreement of its compressed first and second powers with \(H_R,H_R^2\) also forces invariance, by

\[
 P H^2 P-(P H P)^2=((I-P)HP)^*((I-P)HP),
\]

for self-adjoint \(H\) and the band projection \(P\) with range in \(\operatorname{Dom}H^2\). The distinction is important below. It is the same compression identity used in the [earlier fixed-band note](fixed_band_tests.md).

**Theorem 3.** Suppose the microscopic realization is unital, with positive site masses \(w_y\), and has a positive jump generator

\[
 H f(y)=\sum_z k_{yz}(f(y)-f(z)),\qquad k_{yz}\ge0 .
\]

For \(L\ge2\), no such generator can match the round compressed quadratic form at any finite positive radius. This holds even if no invariance, locality or reversibility is required.

**Proof.** The recovered tuple has unit norm at each site, and \(p_a,p_ap_b\) all belong to the band. Set

\[
 A=\sum_a\langle p_a,Hp_a\rangle,\qquad
 B=\sum_{a,b}\langle p_ap_b,H(p_ap_b)\rangle.
\]

For \(u_{yz}=p(y)\cdot p(z)\), summing inside the inner products gives

\[
 A=\sum_{y,z} w_yk_{yz}(1-u_{yz}),\quad
 B=\sum_{y,z} w_yk_{yz}(1-u_{yz}^2),\quad
 2A-B=\sum_{y,z}w_yk_{yz}(1-u_{yz})^2 .
 \tag{4}
\]

On the round continuum \(A=(m-1)/R^2>0\), whereas \(B=2A\). Indeed the product rule gives

\[
 \sum_{a,b}|\nabla(p_ap_b)|^2
 =2\sum_a|\nabla p_a|^2+2\left|\sum_a p_a\nabla p_a\right|^2
 =2\sum_a|\nabla p_a|^2.
\]

On the discrete side \(A>0\) forces the last sum in (4) to be strictly positive. This contradiction uses only diagonal quadratic-form entries in the selected band. \(\square\)

For a finite set with minimum separation \(\delta>0\) between distinct recovered vectors, (4) even gives \(2A-B\ge\delta^2 A/2\). This \(\delta\) measures the recovered coordinates, not the microscopic edge length. The argument applies unchanged to any unit-vector-valued tuple and all its pair products in a retained space with positive continuum Dirichlet energy.

Theorem 2 shows the threshold is sharp. For \(L\ge2\) the obstruction concerns the sign of off-diagonal rates. A nonnegative self-adjoint matrix can always be defined from the recovered orthogonal projections by (3), putting a larger scalar on the orthogonal complement. This extension realizes the spectral band and its evolution and kills constants. On a finite positive cubature it necessarily has some negative jump rates. Positivity of the operator as a quadratic form is weaker than the positive jump condition.

### An exact positive transition at a single fixed time

For any finite unital realization in Theorem 1, let \(P_j\) project in the full weighted site space onto \(E_j\), let \(\lambda_j=j(j+m-2)/R^2\), and fix one time satisfying

\[
 t>\lambda_1^{-1}\log(N_L-1).
\]

Then

\[
 T=\sum_{j=0}^L e^{-t\lambda_j}P_j
\]

is a strictly positive reversible stochastic matrix. Its entire nonzero spectral space is the recognized band. Every power \(T^k\) with integer \(k\ge1\) agrees there with spherical heat evolution at time \(kt\).

To prove positivity, write \(P_j(y,z)=w_z K_j(y,z)\) using an orthonormal basis of the reconstructed degree-\(j\) space. On the sphere the sum of the squared basis values is rotation-invariant and integrates to \(\dim E_j\), so it equals \(\dim E_j\) everywhere. Evaluating at the recovered points and using Cauchy–Schwarz gives \(|K_j(y,z)|\le\dim E_j\). Thus

\[
 T(y,z)/w_z\ge 1-(N_L-1)e^{-t\lambda_1}>0.
\]

Preservation of constants and weighted self-adjointness prove the remaining Markov properties. The power identity follows from orthogonality of the projections. This construction uses only the recovered spaces and an operator scale. It proves existence of an exact positive discrete-time extension. Theorem 3 rules out a positive jump generator reproducing the corresponding infinitesimal band action for \(L\ge2\).

## 5. When the recovered sphere determines a continuum

There is a direct ambiguity for the moments alone. Let \(Y_k\) be a nonzero real spherical harmonic of degree \(k>4L\). The measures \((1+\epsilon Y_k)\sigma\) for \(0<|\epsilon|<\|Y_k\|_\infty^{-1}\) are distinct smooth positive probabilities with exactly the same two restricted forms. All their extra mass variation is orthogonal to \(\mathcal P_{4L}\). Even normalized Riemannian volume does not settle the metric, since a conformal factor \((1+\epsilon Y_k)^{2/d}\) on the metric produces that density. Additional operator information can change this conclusion.

**Theorem 4.** Let \(M\) be an unknown smooth closed connected Riemannian manifold with normalized volume. Suppose \(V\subset C^\infty(M,\mathbb C)\) contains \(1\) and passes Theorem 1 with \(L\ge2\). Fix \(R>0\). The following are equivalent.

1. The nonnegative Laplacian of \(M\) acts as (3) on \(E_1,E_2\) as an equality of functions on \(M\).
2. The recovered map \(p:M\to (S^{m-1},R^2g_{\rm unit})\) is an onto Riemannian submersion with minimal fibers.
3. Pullback by \(p\) intertwines the Laplacians on every smooth function of the sphere.

In this case \(p\) pushes normalized volume to normalized spherical volume. The space \(V\) is exactly the pullback of the prescribed spherical band and is invariant in every retained degree. If \(\dim M=m-1\), or if the recovered functions define an immersion or separate points, \(p\) is a global isometry.

**Proof.** The moment test has already forced \(p\) to take values in the sphere at every point. The first two eigenspace identities give

\[
 H_M p_i=\frac{m-1}{R^2}p_i,\qquad
 H_M(p_i p_j)=\frac{2m}{R^2}
   \left(p_i p_j-\frac{\delta_{ij}}m\right).
\]

The centered product is in \(E_2\) by the reconstructed moments. The product rule for \(H_M=-\operatorname{div}\nabla\) yields the pointwise cometric

\[
 \langle\nabla p_i,\nabla p_j\rangle_M
       =R^{-2}(\delta_{ij}-p_ip_j).
 \tag{5}
\]

The coordinate differentials span the cotangent space of the sphere, and the right side is exactly their target cometric. Thus \(dp\) is surjective and isometric on the orthogonal complement of its kernel. Its image is open by submersion and closed by compactness, so it is the whole sphere.

For a Riemannian submersion let \(T=\sum_\alpha(\nabla_{v_\alpha}v_\alpha)^{\rm hor}\) over an orthonormal vertical frame. On a pullback \(F\circ p\), the horizontal trace of the Hessian equals the base trace, by the horizontal Levi-Civita formula for lifted vector fields. The vertical contribution to the Hessian trace is \(-dF(dp\,T)\), since vertical first derivatives vanish. Hence

\[
 H_M(F\circ p)=(H_R F)\circ p+dF(dp\,T).
\]

Testing the first-degree coordinates gives \(dp\,T=0\), and then \(T=0\) by horizontality. This proves \(1\Rightarrow2\). The same formula proves \(2\Rightarrow3\), and (3) gives \(3\Rightarrow1\). The classical equivalence of minimal fibers and Laplacian intertwining for a given Riemannian submersion appears in [Gilkey and Park, Theorem 1](https://doi.org/10.1215/ijm/1255986099). Here (5) produces the submersion directly from the two retained degrees.

Integrating the intertwining equality shows that the pushforward annihilates every nonconstant spherical harmonic. Density of polynomial restrictions proves uniformity. If the dimensions agree, \(p\) is a local isometry and a covering by compactness. The sphere of dimension \(m-1\ge2\) is simply connected and \(M\) is connected, so the covering has one sheet. Immersion forces the dimensions to agree by (5), and point separation likewise rules out positive-dimensional fibers. \(\square\)

The statement has a converse for a **full spectral cutoff**. Pullback from any such submersion supplies the moment and invariant operator data. It exhausts all eigenfunctions through \(\Lambda=L(L+m-2)/R^2\) exactly when the orthogonal complement of the full pullback \(L^2\) space has no eigenvalue at most \(\Lambda\). The pullback space is closed and reducing, with the pulled-back spherical harmonics as an eigenbasis. On \(S_R^{m-1}\times N\) with product metric, any closed connected factor \(N\) of first positive eigenvalue above \(\Lambda\) is invisible even to this full cutoff. This is realized by a single fixed rescaling of \(N\). Thus dimension recovery in Theorem 1 refers to the identified base, not necessarily to the whole unknown realization.

## 6. Sharpness in dimension four with an ordinary Riemannian metric

**Proposition 5.** On the same \(S^4\) there exists a smooth nonround metric with exactly the round normalized measure, the same first positive eigenvalue \(4\), and the same entire first eigenspace of linear coordinate functions. Those functions separate points and the map they define is an immersion. Even all their joint moments and their exact Laplacian action therefore fail to force roundness.

**Strategy.** Use the unit round metric \(g_0\) to identify tensors with symmetric endomorphisms. We construct a positive \(A\) on \(TS^4\) such that

\[
 \operatorname{div}_0 A=0,\qquad
 \operatorname{tr} A=4,\qquad
 \det A=\text{constant}<1,\qquad A>\tfrac9{10}I .
 \tag{6}
\]

The metric \(g(u,w)=g_0(A^{-1}u,w)\) has volume form \((\det A)^{-1/2}d{\rm vol}_0\). Its normalized volume is unchanged. Its Laplacian is \(H_g=-\operatorname{div}_0(A\nabla_0)\). Since a linear coordinate \(x\) has \(\operatorname{Hess}_0 x=-xg_0\), (6) gives \(H_g x=4x\). The round orthogonal complement of constants and coordinates has energy at least \(10\) times its squared norm. The new energy there is at least \(9\) times that norm. This proves the full first-eigenspace assertion. A round metric of first eigenvalue \(4\) would have unit radius, whereas the new total volume is strictly larger.

### Two smooth orbit tensors

Identify the ambient \(\mathbb R^5\) with real symmetric trace-free \(3\times3\) matrices using the Frobenius inner product. The group \(SO(3)\) acts by conjugation. Let \(K_i(X)=[J_i,X]\) be the three infinitesimal fields of rotations of unit angular speed about the standard axes of \(\mathbb R^3\). Define

\[
 U=\tfrac14\sum_i K_i\otimes K_i,\qquad V_*=3U-4U^2.
\]

Both are smooth and equivariant. At a diagonal matrix on the unit sphere the diagonal entries have the form \(\sqrt{2/3}\cos(\theta+2\pi i/3)\), \(i=0,1,2\), after consistent indexing. The derivative in \(\theta\) has unit length. With distinct eigenvalues the three \(K_i\) are mutually orthogonal, orthogonal to \(\partial_\theta\), and have squared lengths \(4z_i\) with \(z_i=\sin^2(\theta+2\pi i/3)\). This follows by taking twice the squared difference of the two other diagonal entries. Thus \(U\) has eigenvalues \(0,z_0,z_1,z_2\). Useful identities are

\[
 \sum z_i=\tfrac32,\qquad \sum z_i^2=\tfrac98,\qquad
 v=16z_0z_1z_2=\sin^2(3\theta).
\]

In particular \(\operatorname{tr}V_*=0\). The invariant \(v\) extends smoothly everywhere as sixteen times the third elementary symmetric polynomial of \(U\).

Both tensors are divergence-free. Here is a direct check which also controls smoothness at exceptional orbits. At a regular diagonal matrix the rotations by \(\pi\) about the three axes fix only the radial line in the tangent space jointly. Thus an equivariant divergence is radial there. For a tensor \(D\) vanishing radially and acting by \(d_i\) on the three orbit lines, its radial divergence component is

\[
 -\sum_i d_i\,\frac{z_i'}{2z_i}.
\]

Indeed a local unit radial vector field is the equivariant extension of \(\partial_\theta\), commuting with the infinitesimal orbit fields. The inner product of its covariant derivative along each normalized orbit direction with that direction is the logarithmic radial derivative of \(|K_i|\). Differentiating \(D\partial_\theta=0\) gives the displayed formula. For \(U\) the component vanishes by constancy of \(\sum z_i\). For \(V_*\) it vanishes by constancy of \(\sum z_i\) and \(\sum z_i^2\). Equivariance and continuity extend the result everywhere. Also \(V_*\nabla_0 v=0\), so any smooth scalar multiple \(u(v)V_*\) has zero divergence.

### Enforcing the determinant

Put \(c=1/100\), \(B=1-3c/8\) and

\[
 A=BI+cU+u(v)V_* .
\]

Its trace is \(4\) and its divergence vanishes. The determinant is \(B\) times the product of the three orbit eigenvalues. Write \(P=\prod_i(B+cz_i+u(3z_i-4z_i^2))\). Direct multiplication gives

\[
 P-B(B+3c/4)^2=
 v\left(\frac{c^3}{16}
 +\left(\frac{3Bc}{4}+\frac{3c^2}{16}\right)u
 -\frac{3Bu^2}{4}-\frac{vu^3}{4}\right).
 \tag{7}
\]

For example the \(z_i\) are the three roots, counted with multiplicity, of \(z^3-\tfrac32 z^2+\tfrac9{16}z-v/16=0\) by the triple-angle identity. This gives (7) by the elementary symmetric functions.

Set \(u=c^2 b\). The bracket divided by \(c^3\) is

\[
 F(b,v)=\frac1{16}
   +\left(\frac{3B}4+\frac{3c}{16}\right)b
   -\frac{3Bc}4 b^2-\frac{vc^3}4 b^3 .
\]

For every \(v\in[0,1]\), \(F(-1,v)<0<F(0,v)\), and on \([-1,0]\) the derivative in \(b\) is at least \(3B/4+3c/16-3c^3/4>0\). The unique root \(b(v)\) in this interval is smooth, including at the endpoints by the implicit function theorem. This choice gives

\[
 \det A=B^2(B+3c/4)^2=\big(1-(3c/8)^2\big)^2<1.
\]

Finally \(|3z-4z^2|\le1\) for \(0\le z\le1\), so \(A\ge(B-c^2)I>\tfrac9{10}I\). This proves (6) and Proposition 5. \(\square\)

### One extra scalar can restore first-band rigidity

**Corollary 6.** Suppose \(\dim M=d=m-1\ge2\), the recovered map \(p:M\to S_R^d\) is onto, and \(H_M p_i=d p_i/R^2\) pointwise. Then

\[
 {\rm vol}(M)\ \ge\ {\rm vol}(S_R^d),
\]

with equality exactly when \(p\) is an isometry. In particular, if immersion is known, compactness gives surjectivity and absolute volume at the recovered radius decides the issue already at degree one.

**Proof.** Applying \(H_M\) to \(\sum p_i^2=1\) gives \(R^2\sum|\nabla p_i|^2=d\) pointwise. If \(s_j\) are the singular values of \(dp\) for the radius-\(R\) target, then \(\sum_j s_j^2=d\). The squared absolute Jacobian \(J_p^2=\prod_j s_j^2\) is at most one by arithmetic-geometric mean, with equality precisely when all singular values equal one. The area formula gives \({\rm vol}(S_R^d)\le\int_M J_p\le{\rm vol}(M)\) by surjectivity. Equality forces \(J_p=1\) everywhere by continuity, and the resulting local isometry is global as in Theorem 4. \(\square\)

Normalized probability moments lose exactly the absolute volume used in this argument. Proposition 5 attains the strict inequality while preserving all the listed normalized first-band data.

## 7. Scope and checks

The exact equivalence proved here consists of the two forms on a specified band, the real structure and all inferred products that stay in that band. It extends to selected operators under (3). Equation (2) and Theorem 4 describe different ways a larger object can be determined, with different hypotheses. Neither recovers arbitrary microscopic multiplication, adjacency or unseen continuum directions. The graph in Theorem 2 and the metric in Proposition 5 have matching first bands after the same radius rescaling as the round sphere, despite that metric being nonround.

The arguments above are direct derivations. The design terminology and the classical submersion result are sourced where used. No priority claim is made. The companion [exact-check script](sphere_checks.py) uses SymPy. For \(m=5\) it verifies the 800 graph eigenvector entries as polynomial identities and all 126 monomials of degree at most four on the 160 actual states modulo \(r^4-6r^2-5\). It independently expands (7) by a resultant and checks the uniform root and positivity bounds with rational arithmetic. The differential-geometric arguments and spectral gap proofs are analytic.
