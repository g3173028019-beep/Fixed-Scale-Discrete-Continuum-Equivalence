# Recovering a curved continuum from a spectral gap and a restricted moment tensor

26 December 2026 · Fixed finite observations

The main example is the round four-sphere. Its **entire first band** has only one pointwise constraint on the ten components of a four-dimensional cometric. Nevertheless a sharp lower bound on the next eigenvalue forces all ten components. This requires only orthogonality, the first eigenvalue and vanishing third moments. No product outside the first band has to be measured. A different result recovers the same sphere from the action on **one** additional square when no gap is known.

## 1. A fourth-degree inequality on an arbitrary band

Use a real unital finite-dimensional space \(V\), its probability inner product, the symmetric fourth moment tensor \(Q(f,g,h,k)\), and an operator \(H:V\to V\) preserving real functions, self-adjoint, with \(H1=0\). These are available on a finite weighted set. A symmetric transition on a positive spectral band gives \(H=-\tau^{-1}\log P\) there once the time \(\tau>0\) is fixed. The smooth realization problem asks that \(H\) act as the actual nonnegative Laplace–Beltrami operator of a smooth closed connected manifold with normalized volume. In this section impose one additional spectral condition

\[
 \inf\operatorname{spec}\big(\Delta|_{V^\perp}\big)\ \ge\ \Lambda
 \quad\text{with}\quad \max\operatorname{spec} H<\Lambda .
 \tag{1}
\]

Thus \(V\) is the whole open cutoff below \(\Lambda\), and no observation of the multiplicity or vectors at \(\Lambda\) is made. Agreement of just a selected invariant space does not imply (1).

For real \(f\in V\) define \(q_f\in V\) by \(\langle q_f,h\rangle=Q(f,f,h,1)\) and put

\[
 D_\Lambda(f)=
 \tfrac43 Q(f,f,f,Hf)-\langle q_f,Hq_f\rangle
 -\Lambda\big(Q(f,f,f,f)-\|q_f\|^2\big).
 \tag{2}
\]

**Lemma 1.** Every smooth realization satisfying (1) has \(D_\Lambda(f)\ge0\) for all \(f\). At every zero of this explicitly known quartic, one can infer the pointwise equation

\[
 |df|^2=fHf-\tfrac12\left(Hq_f+\Lambda(f^2-q_f)\right).
 \tag{3}
\]

**Proof.** In the realization, let \(r_f=f^2-q_f\in V^\perp\). The chain rule and integration by parts give

\[
 \langle f^2,\Delta f^2\rangle
 =4\int f^2|df|^2=\tfrac43\langle f^3,\Delta f\rangle .
\]

The invariant orthogonal splitting then yields \(D_\Lambda(f)=\langle r_f,(\Delta-\Lambda)r_f\rangle\). Equality holds exactly when \(r_f=0\) or \(r_f\) is an eigenfunction of eigenvalue \(\Lambda\). In either case the product rule \(\Delta f^2=2f\Delta f-2|df|^2\) gives (3). \(\square\)

An immediate bound on the next smooth eigenvalue is the infimum over \(f\) of the ratio of the first two terms of (2) to \(Q(f,f,f,f)-\|q_f\|^2\) whenever that denominator is positive. If the infimum is attained, the minimizing directions give extra equations exactly at equality. The criterion below uses all zeros, including squares already retained.

### Extending the metric test to missing products

Use the following definitions from the [partial multiplication theorem](../intrinsic_moments_20261216/intrinsic_geometry.md). The polarized fourth moment is a Gram form on \(\operatorname{Sym}^2 V\), with radical \(K\). Its quadratic evaluation space is

\[
 Z=\{\ell\in V^*:\ell(1)=1,\ (\ell\otimes\ell)(K)=0\},\qquad
 \hat f(\ell)=\ell(f).
\]

Assume \(Z\) is a compact connected smooth embedded \(d\)-manifold without boundary. At each point solve for a symmetric cometric \(A\). Use all the equations

\[
 2\sum_i A(d\hat f_i,d\hat g_i)=
 \sum_i\big(\widehat{H f_i}\hat g_i+\hat f_i\widehat{H g_i}\big)
 -\widehat{Hh}
 \quad\left(\sum_i f_i\odot g_i-1\odot h\in K\right).
 \tag{4}
\]

**Add** the equations (3) on \(Z\) for every zero of \(D_\Lambda\), replacing each band function by its hat, the square by an ordinary pointwise square and the left side by \(A(d\hat f,d\hat f)\). Assume this enlarged linear system is consistent with a unique positive definite solution at each point. Smoothness follows by locally inverting a full-rank subsystem. Write \(g=A^{-1}\).

**Theorem 2.** Under these tests, a \(d\)-dimensional smooth realization with (1) exists exactly when the normalized coordinate moments on \((Z,g)\) match the data, \(\Delta_g\hat f=\widehat{Hf}\) on a basis of \(V\), and the coordinate span is the full spectral space of \((Z,g)\) strictly below \(\Lambda\). All such realizations are finite connected Riemannian covers satisfying (1). In particular \(Z\) simply connected implies uniqueness. Lower-dimensional realizations are impossible.

**Proof.** In a realization \(Y\), simultaneous evaluation gives a smooth map \(p:Y\to Z\). Every relation in \(K\) holds pointwise because its squared norm vanishes. The pushforward by \(dp\) of the cometric on \(Y\) satisfies (4) by the product rule and satisfies the extra equations by Lemma 1. Uniqueness forces that pushforward to be \(A\). Thus \(p\) is a Riemannian submersion, onto by compactness and openness. This proves the dimension bound. In equal dimension \(p\) is a finite covering and local isometry. Normalized volume pushes to normalized volume and every smooth eigenfunction on the base lifts with its eigenvalue, proving the three tests necessary. Conversely their validity gives the realization \(Z\), and on any finite connected Riemannian cover only additional eigenvalues below \(\Lambda\) can obstruct (1). \(\square\)

The higher-dimensional test G2 in the [same note](../intrinsic_moments_20261216/intrinsic_geometry.md) now applies with this enlarged system and the open cutoff convention. Indeed, once \(p\) is a Riemannian submersion the residual first-order term is determined by \(\widehat{Hf}-\Delta_g\hat f\) on the coordinate span. The proof of G2 after that step uses no product-rank assumption. If the residual is nonzero, the weighted base and warped-circle extension there are necessary and sufficient subject to the base cutoff test and the one-form and moment conditions. If it is zero, all higher-dimensional realizations are minimal-fiber submersions satisfying (1).

## 2. A sharp gap theorem using only cubic data

Let \(\lambda>0\) be the first positive eigenvalue of a smooth closed connected manifold \(Y\) with normalized volume, with real eigenspace \(E\) of dimension \(m\ge3\). Write \(\mu\) for the next **distinct** eigenvalue. Suppose

\[
 \int_Y fgh=0\qquad(f,g,h\in E).
 \tag{5}
\]

This holds, for instance, if an isometric involution acts by minus the identity on \(E\). Define \(d=m-1\), \(R^2=d/\lambda\) and \(\nu=2m\lambda/(m-1)\).

**Theorem 3.** Under (5),

\[
 \frac{\mu}{\lambda}\ \le\ \frac{2m}{m-1}.
 \tag{6}
\]

Equality forces an onto Riemannian submersion \(p:Y\to S_R^{m-1}\) with minimal fibers. The pullbacks of the coordinate functions span \(E\). Every joint moment of \(E\) is then spherical. In particular \(\dim Y\ge m-1\), with equality precisely when \(Y\) is isometric to \(S_R^{m-1}\). Conversely a minimal-fiber Riemannian submersion onto this sphere whose orthogonal complement of the full pullback space has no eigenvalue below \(\nu\) has (5) and attains (6).

**Proof.** For unit \(f\in E\) condition (5) gives \(q_f=1\) on \(V=\mathbb R1\oplus E\). Write \(M(f)=\int f^4\). Then

\[
 0\le D_\mu(f)=\tfrac43\lambda M(f)-\mu(M(f)-1).
 \tag{7}
\]

For an orthonormal basis \(h_1,\ldots,h_m\) let \(S=\sum_i h_i^2\). Average \(M(\sum_i a_i h_i)\) over unit vectors \(a\in\mathbb R^m\) with uniform probability. The identity \(\mathbb E(a\cdot u)^4=3|u|^4/[m(m+2)]\) follows by rotation invariance and two applications of the Euclidean Laplacian in \(u\). Hence

\[
 \mathbb E_a M(a\cdot h)=\frac{3}{m(m+2)}\int S^2
 \ \ge\ \frac{3m}{m+2},
\]

since \(\int S=m\). If \(\mu\ge\nu\), (7) instead bounds each \(M(f)\) above by \(\mu/(\mu-4\lambda/3)\le3m/(m+2)\), with strict inequality for \(\mu>\nu\). This proves (6). Equality gives \(S=m\) everywhere, \(M(f)=3m/(m+2)\) in every unit direction by continuity, and \(D_\nu\) identically zero on \(E\).

Set \(p_i=h_i/\sqrt m\), so \(\sum p_i^2=1\). Polarizing the equality case in Lemma 1 gives

\[
 \Delta(p_i p_j)=\nu\left(p_i p_j-\frac{\delta_{ij}}m\right),\qquad
 \langle dp_i,dp_j\rangle=R^{-2}(\delta_{ij}-p_i p_j).
 \tag{8}
\]

The last matrix is the coordinate cometric of the unit sphere with metric scaled by \(R^2\). This proves the submersion and surjectivity as above. On pullbacks, the Laplacian of a Riemannian submersion differs from the base Laplacian by the derivative along the projected vertical mean-curvature trace. The coordinate eigenvalue equations make this trace zero since their differentials span the base cotangent space. Thus all smooth pullbacks intertwine the Laplacians. Integrating shows that the pushforward annihilates all nonconstant spherical harmonics, hence is uniform by polynomial density. In equal dimension compactness gives a covering, trivial because \(d\ge2\). The converse follows from the first two positive spherical levels \(\lambda=d/R^2,\nu=2(d+1)/R^2\) and the assumed complementary bound. \(\square\)

For \(m=5\), vanishing third moments and an open cutoff at \(5\lambda/2\) suffice to recognize the round four-sphere among closed connected four-manifolds. Given an additional observed fourth tensor one must still check that it equals the forced tensor. Any discrepancy rules out such a realization. The spherical first-band product equations (4) alone give just the trace of \(A\), since the only quadratic relation on the coordinate sphere is \(\sum_i p_i^2=1\) up to scalar multiples and the unit relation. Thus (8) closes a rank deficit of nine in dimension four.

The dimension of the whole realization is not fixed by (6). Products of this sphere with a fixed compact connected factor of first positive eigenvalue above \(\nu\) give examples in higher dimensions. The nonround first-band metric in [Proposition 5 of the earlier sphere note](../intrinsic_moments_20261216/sphere.md) has exactly spherical normalized first-band moments but fails equality in (6), by Theorem 3.

## 3. An intrinsic criterion when the cubic tensor is nonzero

We now drop (5). This step allows a four-dimensional complex projective example in Section 4. Give the first eigenspace \(E\) its probability inner product and define a symmetric product \(T:E\times E\to E\) by \(\langle T(u,v),w\rangle=\int uvw\). A point of a realization is represented by its Riesz evaluation vector \(X\in E\), so \(f_u(X)=\langle u,X\rangle\). For any orthonormal basis \(e_i\) set

\[
 L=\sum_i T(e_i,e_i),\qquad
 a=\frac{3(m^2+\|L\|^2)}{m(m+2)},\qquad
 b=\frac{2\sum_{i,j}\|T(e_i,e_j)\|^2+\|L\|^2}{m(m+2)}.
\]

These are independent of the basis. Assume \(a>1+b\) and define

\[
 \nu_*=\lambda\frac{4a/3-b}{a-1-b}>\tfrac43\lambda .
 \tag{9}
\]

Define a symmetric operator \(\Gamma_x\) on \(E\) at any \(x\in E\) by

\[
 \Gamma_x=\tfrac{\nu_*}2I+
 \tfrac{\nu_*-\lambda}2 T(x,\cdot)+
 (\lambda-\tfrac{\nu_*}2)x\otimes x.
 \tag{10}
\]

**Theorem 4.** The next distinct eigenvalue satisfies \(\mu\le\nu_*\). If the data require the whole open cutoff below \(\nu_*\) to be \(\mathbb R1\oplus E\), then \(\mu=\nu_*\) and the following consequences are forced.

* The quartic moment for each unit \(u\in E\) is
  \[
  \int f_u^4=
   \frac{\nu_*+(\nu_*-\lambda)\|T(u,u)\|^2}{\nu_*-4\lambda/3}.
   \tag{11}
  \]
* The evaluation vectors lie in the intrinsic set
  \[
  Z_*=\{x\in E:\ |x|^2=m+\langle L,x\rangle,\quad
           \Gamma_x(2x-L)=0,\quad \Gamma_x\succeq0\}.
  \tag{12}
  \]
  Their coordinate cometric is \(\langle df_u,df_v\rangle=\langle u,\Gamma_X v\rangle\).

Suppose the set (12) is a connected compact smooth embedded \(d\)-manifold without boundary and \({\rm im}\,\Gamma_x=T_xZ_*\) for every \(x\). Give \(Z_*\) the metric whose cometric is \(\Gamma_x\) on tangent covectors. A \(d\)-dimensional realization exists exactly when its coordinate first-band moments agree with the input, its coordinates have eigenvalue \(\lambda\), and constants and coordinates exhaust the open cutoff below \(\nu_*\). Every such realization is a finite Riemannian cover satisfying that cutoff. Lower dimensions are impossible. In particular all the tests through construction of the candidate metric need only the cubic tensor, inner product and first eigenvalue. If the input includes a fourth moment, (11) must agree with it.

**Proof.** For unit \(u\), the projected square is \(1+f_{T(u,u)}\). Write \(M(u)=\int f_u^4\) and \(B(u)=\|T(u,u)\|^2\). The inequality (2) gives

\[
 (\mu-4\lambda/3)M(u)\le \mu+(\mu-\lambda)B(u).
 \tag{13}
\]

Average over the unit sphere in \(E\). The elementary fourth moment identity used in Theorem 3 gives \(\mathbb E B=b\) by contracting its three pairings. It also gives

\[
 \mathbb E M=\frac3{m(m+2)}\int |X|^4\ge a,
\]

since the orthogonal projection of \(|X|^2\) onto the first band is \(m+f_L\). If \(\mu>4\lambda/3\), averaging (13) and rearranging gives (9) as the upper bound. Smaller \(\mu\) already satisfy the bound strictly. At equality both the projection inequality and every instance of (13) are equalities, the latter by continuity in \(u\). Thus \(|X|^2=m+f_L\) everywhere, and (11) holds. By polarization of the equality statement in Lemma 1,

\[
 \Delta(f_u f_v)=\nu_*(f_u f_v-\langle u,v\rangle)
                     +(\lambda-\nu_*)f_{T(u,v)}.
\]

This gives (10) by the product rule. Differentiating the equation for the length of \(X\) gives \(\Gamma_X(2X-L)=0\). The matrix of gradient inner products is positive semidefinite, proving (12). Its image condition forces the evaluation map to be a Riemannian submersion, so the covering and cutoff proof of Theorem 2 applies. \(\square\)

**Transferring rigidity from an identifiable reference.** Suppose a reference first band has constant \(S=m\) and all pair products of first eigenfunctions lie in the first three distinct eigenspaces including constants. Then (13) and the averaged projection bound are both equalities there. Provided \(a>1+b\), this computes the sharp ratio (9) directly. On any second smooth realization with the same cubic data and the same open cutoff, the entire quartic tensor and the pointwise equations (10) follow. One can use all forced quartic zero-norm relations to shrink (12) if necessary. This is useful when the algebraic locus in (12) has several branches.

### A strict obstruction for finite positive jump rates

Let \(Hf(i)=\sum_j k_{ij}(f(i)-f(j))\) on a finite connected reversible chain with stationary probabilities \(w_i>0\) and \(k_{ij}\ge0\). Reversibility gives

\[
 \tfrac43\langle f^3,Hf\rangle-\langle f^2,Hf^2\rangle
  =\tfrac16\sum_{i,j}w_i k_{ij}(f(i)-f(j))^4 .
 \tag{14}
\]

Indeed symmetrize both terms across each edge and expand the resulting polynomial. The right side is strictly positive for every nonconstant real \(f\). Thus (13) is strict for unit vectors in the first eigenspace whenever the complementary spectrum is bounded below by \(\mu\). With the same cubic input and \(a>1+b\), the chain cannot have the whole open cutoff below \(\nu_*\) equal to constants and its first eigenspace. This applies even when no squares are retained. A sum over finitely many sites replaces every integral. If there are no complementary eigenvectors, the zero remainder allows any lower bound in the argument and gives the same contradiction.

The next construction uses a positive transition at one fixed time. The logarithm required on its observed band need not extend to a positive jump generator with the required complementary spectral bound.

## 4. A second curved four-manifold selected by its cubic tensor

Let \(\mathcal H_0\) denote the eight-dimensional real inner product space of trace-free complex Hermitian \(3\times3\) matrices, with \(\langle A,B\rangle={\rm tr}(AB)\). Consider the following test on the cubic data. Require \(m=8\) and, in some orthonormal frame identifying \(E\) with \(\mathcal H_0\),

\[
 T(A,B)=\frac{\sqrt{12}}5
 \left(AB+BA-\tfrac23{\rm tr}(AB)I\right).
 \tag{15}
\]

This is a finite criterion on the data. In any two fixed orthonormal frames one can test existence of an orthogonal \(8\times8\) matrix intertwining the two cubic tensors by polynomial equations. Equivalently, adjoining a unit and taking \(A\circ B=\tfrac13{\rm tr}(AB)1+\tfrac5{2\sqrt{12}}T(A,B)\) must give the Hermitian Jordan algebra. A choice of successful frame will change the answer only by an isometry of the recovered space.

**Theorem 5.** Suppose (15) holds. The sharp upper bound on the next distinct eigenvalue is \(8\lambda/3\). Requiring the whole open cutoff below \(8\lambda/3\) to consist of the first band forces a Riemannian submersion with minimal fibers onto \(\mathbb{CP}^2\) with metric \((12/\lambda)g_{\rm FS}\). Here the unit Fubini–Study metric \(g_{\rm FS}\) is the quotient of the unit \(S^5\) by common phase. The dimension is at least four. In dimension four the realization is unique up to isometry and exists for these cubic data. For an additional specified fourth tensor one needs and suffices to match (11), which here gives \(12/5\) in every unit direction in \(E\).

**Proof.** Rescale the metric to set \(\lambda=12\). The vector \(L\) vanishes because it is invariant under unitary conjugation and trace-free. For traceless Hermitian \(A\), \({\rm tr}(A^4)=\tfrac12{\rm tr}(A^2)^2\), by elementary symmetric functions of its three eigenvalues. Thus \(\|T(A,A)\|^2=8/25\) whenever \(\|A\|=1\). We get \(a=12/5\), \(b=8/25\) and \(\nu_*=32\) from (9).

At equality use the matrix \(X\in\mathcal H_0\) representing evaluation as above. Then \({\rm tr}(X^2)=8\) and \(\Gamma_X X=0\). Formula (10) becomes

\[
 \Gamma_X=16I_E+10T(X,\cdot)-4X\otimes X .
\]

Inserting \(X\) gives \(X^2-\tfrac83I=\tfrac4{\sqrt{12}}X\). Consequently

\[
 P=\tfrac13 I+\tfrac1{\sqrt{12}}X
 \quad\text{satisfies}\quad P^*=P,\quad P^2=P,\quad {\rm tr}(P)=1 .
\]

These matrices are precisely \(P=zz^*\) with \(z\in\mathbb C^3\), \(z^*z=1\), modulo common phase. They form a smooth connected manifold of real dimension four. Conversely any such \(P\) gives a vector \(X\) with the required trace, norm and algebraic relation. In these coordinates \(f_A=\sqrt{12}\,{\rm tr}(AP)\). For the horizontal tangent space \(z^*w=0\) the gradient of \(f_A\) lifts to \(2\sqrt{12}(I-P)Az\). Hence

\[
 \begin{aligned}
 \langle df_A,df_B\rangle_{\rm FS}
 &=48\,{\rm Re}\big(z^*A(I-P)Bz\big)\\
 &=24\,{\rm tr}\big(P(AB+BA)\big)
       -48\,{\rm tr}(PA){\rm tr}(PB)\\
 &=\langle A,\Gamma_X B\rangle .
 \end{aligned}
 \tag{16}
\]

This proves both positivity on tangent covectors and the exact range assertion in Theorem 4. Thus (12) in this case has no extra branches. The quotient \(\mathbb{CP}^2\) is simply connected. Indeed any loop lifts to a path on \(S^5\) whose endpoints differ by phase, and closing it by a phase path gives a null-homotopic loop upstairs.

For completeness the required base spectrum and moments follow directly from the sphere. The circle fibers are great circles, so the spherical Laplacian on common-phase-invariant functions is the pullback of the quotient Laplacian. The spherical harmonics of degree \(\ell\) have eigenvalue \(\ell(\ell+4)\) by the polar-coordinate formula. Phase averaging homogeneous harmonics keeps exactly bidegree \((j,j)\) in \(z,\bar z\) for \(\ell=2j\). The first such nonconstant space consists precisely of the trace-free Hermitian forms, with eigenvalue \(12\). The next has eigenvalue \(32\), and is nonzero by \(z_1^2\bar z_2^2\). Polynomial density excludes any omitted levels.

Under normalized sphere measure the phases are uniform and independent, and the squared moduli have moments

\[
 \mathbb E\prod_{i=1}^3 |z_i|^{2k_i}
   =\frac{2\prod_i k_i!}{(2+\sum_i k_i)!}.
 \tag{17}
\]

This follows by normalizing three independent standard complex Gaussians. Their squared lengths have independent exponential laws and their sum has moments \((2+\sum k_i)!/2\), independent of the normalized vector. Normalized quotient volume is the pushforward because the circle fibers have constant length. Diagonalize \(A\) and apply (17) to obtain \(\mathbb E f_A=0\), \(\mathbb E f_A^2={\rm tr}(A^2)\), and \(\mathbb E f_A^3=(2\sqrt{12}/5){\rm tr}(A^3)\). Polarization gives (15), and (11) gives the asserted fourth moment. Hence the base realizes the data. The argument with the vertical mean curvature in Theorem 3 now applies, proving minimality of the fibers. In equal dimension simple connectivity gives an isometry. Finally a change of successful cubic frame intertwines (10) and maps (12) onto itself, so (16) proves the asserted independence of choices. \(\square\)

The affine coordinate space has dimension eight here. A quadratic identity vanishing on the embedded four-manifold has differential normal to it, and its ambient Hessian restricted to tangent directions is the contraction of this normal with the second fundamental form, up to sign. This follows by differentiating along two local coordinate directions on the embedded manifold. The rank of (4) is therefore at most four, against ten required cometric components. The gap is doing substantive work.

## 5. A uniform finite transition selecting the projective cutoff

Here is a finite experiment with 300 labels, no manifold coordinates in its definition, and two kinds of randomly selected questions. It uses algebraically tuned probabilities. The input includes no map from labels to a smooth space.

### Labels and updates

Choose a sign \(s=\pm1\), then any of the six orderings \(a=(a_1,a_2,a_3)\) of the roots of

\[
 t^3-t^2+\left(\tfrac14+\tfrac{s}{\sqrt{240}}\right)t
          -\left(\tfrac1{60}+\tfrac{s}{75}\right)=0 .
 \tag{18}
\]

There are three positive distinct roots summing to one. The discriminants for \(s=+1,-1\) respectively are \((410\sqrt{15}-1587)/90000\) and \((310\sqrt{15}-627)/90000\), both positive. The polynomial is negative for \(t\le0\). Add two independent residues \(b_1,b_2\in\mathbb Z/5\), putting \(b_3=0\). Give the \(2\cdot6\cdot25\) labels uniform mass.

At a label \(x=(a,b)\) choose a question and sample its answer as follows.

* With probability \(1/10\), ask for an index \(j\), drawn with probabilities \(a_j\).
* For each unordered pair \(j<k\), with probability \(3/10\) select that pair and a uniform residue \(\ell\in\mathbb Z/5\). Return a sign with conditional mean
  \[
   2\sqrt{a_j a_k}\,
   \cos\big(2\pi(b_j-b_k-\ell)/5\big).
  \]
  This mean is within \([-1,1]\) since \(2\sqrt{a_j a_k}\le a_j+a_k\le1\).

Choose the next label with probability proportional to the likelihood that it would have given the same answer to the same question. This is ordinary conditional resampling with uniform prior. The transition \(P_{\rm fin}\) is symmetric, stochastic and positive semidefinite, being an average of conditional expectation operators followed by their adjoints. All entries are strictly positive already from the index question. Distinct labels can have elementary distance any fixed \(a_0>0\). This is a finite probabilistic rule, with no claim of short-range jumps on a sparse graph.

**Theorem 6.** The entire spectral space of \(P_{\rm fin}\) for multipliers strictly greater than \(40^{-8/3}\) agrees in constants, second and fourth moments, and restricted operator with the entire corresponding heat cutoff on \(\mathbb{CP}^2\) at any fixed time \(\tau>0\) with metric \((12\tau/\log40)g_{\rm FS}\). All positive integer powers of the transition agree there. Among closed connected four-dimensional Riemannian manifolds this cutoff determines the metric up to isometry. The spectral threshold is part of the data.

**Proof.** To derive what the questions measure, form the complex numbers \(z_j=\sqrt{a_j}\exp(2\pi i b_j/5)\) and set \(P_x=zz^*\). This factorization arises by rewriting the pair-sign response as a real part of \(2z_j\bar z_k\exp(-2\pi i\ell/5)\). The index response supplies \(|z_j|^2\). The algebra of the questions determines this rank-one matrix and its real linear span.

First verify the integration rule. For a monomial of bidegree \((k,k)\) with \(k\le4\), phase averaging kills every term unless the powers of each \(z_j,\bar z_j\) match individually. Indeed the two independent exponents are between \(-4\) and \(4\), and the third difference is fixed by their sum. The remaining monomials are in the \(a_i\) of degree at most four. Permutation symmetry reduces these moments to symmetric polynomials. Writing \(e_j\) for elementary symmetric functions, \(e_1=1\) and the only further averages needed are

\[
 \mathbb E e_2=\tfrac14,\qquad \mathbb E e_3=\tfrac1{60},\qquad
 \mathbb E e_2^2=\tfrac1{15}.
\]

They hold by (18), and agree with (17) by expansion. This proves exactness for every product of at most four matrix entries of \(P_x\). In particular the real functions \(f_A(x)=\sqrt{12}\,{\rm tr}(A P_x)\) form an eight-dimensional space isometric to \(\mathcal H_0\), with (15) and the required moments.

Next compute the update matrix relative to uniform probability, so that its kernel is \(300P_{\rm fin}(x,y)\). Use primes for the second label and write \(\theta_{jk}=2\pi(b_j-b_k)/5\). For the index question the marginal probabilities are \(1/3\), giving kernel \(3a\cdot a'\). For a binary question of zero average mean \(r(x)\) the kernel is \(1+r(x)r(y)\), since the two answers have equal marginal probabilities. Averaging over the residue gives the following combined kernel

\[
 \begin{aligned}
 300P_{\rm fin}(x,y)
 &=1+\tfrac3{10}(a\cdot a'-1/3)
 +\tfrac35\sum_{j<k}\sqrt{a_j a_k a'_j a'_k}
                 \cos(\theta_{jk}-\theta'_{jk})\\
 &=1+\tfrac3{10}\left({\rm tr}(P_xP_y)-\tfrac13\right).
 \end{aligned}
\]

For a real orthonormal basis \(A_i\) of \(\mathcal H_0\), the kernel of the orthogonal projection onto the span of the \(f_{A_i}\) is exactly \(12({\rm tr}(P_xP_y)-1/3)\). Therefore the transition selects this space as its first nonconstant eigenspace, of eigenvalue \(1/40\), and annihilates the entire remaining complement. The multiplicities are \(1,8,291\). At the stated metric the first two positive heat levels are \(1/40\) and \(40^{-8/3}\). Thus the full open cutoffs agree and all polynomial statements follow from the integration rule. Functional calculus gives agreement of integer powers. Theorem 5 gives uniqueness. \(\square\)

The moment selection in (18) and the channel probabilities are deliberate construction choices. An observer given only the unlabelled transition and uniform mass can recover the band and its cubic tensor, apply (9)–(12), and obtain the same geometry without knowing the questions, the roots or the derived complex coordinates. Extra fast finite factors with nonconstant multipliers of absolute value below \(40^{-8/3}\) preserve this entire band under tensor products, so microscopic dimension is left open.

## 6. One delayed quartic can replace a spectral floor

For an invariant space \(V\), drop (1). In the notation of Lemma 1 let

\[
 v_f=Q(f,f,f,f)-\|q_f\|^2,\qquad
 e_f=\tfrac43 Q(f,f,f,Hf)-\langle q_f,Hq_f\rangle.
\]

Fix one \(\tau>0\). In every smooth realization with \(v_f>0\),

\[
 \langle f^2,e^{-\tau\Delta} f^2\rangle
 \ \ge\ \langle q_f,e^{-\tau H}q_f\rangle+
 v_f\exp(-\tau e_f/v_f).
 \tag{19}
\]

Equality is equivalent to \(\Delta(f^2-q_f)=(e_f/v_f)(f^2-q_f)\). This is an exact test from a single delayed four-point measurement with time gaps \(0,\tau,0\). Indeed apply strict Jensen convexity of \(s\mapsto e^{-\tau s}\) to the probability spectral measure of the residual \(f^2-q_f\). Lemma 1 computes its mean \(e_f/v_f\). The case \(v_f=0\) is already a retained square. Thus an equality direction in (19) yields (3) with \(\Lambda=e_f/v_f\), which may differ among directions. The reconstruction in Theorem 2 then applies using these extra equations and dropping the spectral test when only an invariant band is required.

For a finite connected reversible positive jump generator the right side of (19), computed from its own restricted data, is **strictly smaller** than the measured left side whenever \(f\) is nonconstant and \(v_f>0\). By (14) its true residual energy is strictly smaller than \(e_f\), hence its Jensen lower bound is strictly larger. This obstruction at a single delay requires neither a complementary spectral bound nor a measurement at a second delay.

### What the 300-label model preserves at several observation times

In Theorem 6, \(P_{\rm fin}\) kills the components of products orthogonal to the first band. On the continuum those components have multiplier \(\beta=40^{-8/3}>0\). Thus the original update misses (19) at equality by \(\beta v_f\) whenever the residual is nonzero. This failure can be corrected using only the finite transition and its pointwise product.

Let \(V\) be its first band including constants. Project orthogonally onto
\[
 U_2=\operatorname{span}\{fg:f,g\in V\}\ominus V
\]
in the uniform finite inner product, with projector \(\Pi_2\). Put

\[
 P'=P_{\rm fin}+\beta\Pi_2.
 \tag{20}
\]

**Proposition 7.** The new matrix is a strictly positive symmetric stochastic matrix with the same open first-band cutoff. It matches all stationary correlations involving at most four insertions from \(V\) and arbitrary nonnegative integer waiting times in units of \(\tau\). Agreement fails already at five simultaneous insertions.

**Proof.** The integration rule identifies the full product span isometrically with the restrictions of bidegree \((2,2)\) polynomials on the sphere in \(\mathbb C^3\). The complex dimension is \(6^2=36\), since the six degree-two holomorphic monomials and their conjugates give linearly independent products by homogeneity and independence of monomials in \(z,\bar z\). The real form has real dimension 36. Removing constants and the first eight eigenfunctions leaves 27 dimensions at eigenvalue 32 in the unit metric. For an orthonormal basis there, the sum of squared values is constant by transitivity of the unitary group and equals 27 by integration. The finite evaluations preserve orthonormality, so the projection kernel of \(\Pi_2\) relative to uniform mass is bounded by 27 in absolute value. The old kernel was at least \(9/10\), and \(27\beta<9/10\). This proves strict entrywise positivity. The added term kills constants and acts only at the threshold, so the cutoff is unchanged.

For four insertions \(f_1,\ldots,f_4\) with gaps \(i,j,k\ge0\), write the stationary correlation as

\[
 \left\langle ((P')^i f_1)f_2,\ (P')^j\big(f_3((P')^k f_4)\big)\right\rangle .
\]

Both products lie in the identified degree-two span and its evolution is exact. Shorter correlations follow by inserting units. For five simultaneous insertions, take the complex band function \(z_1\bar z_3\), whose fifth power has zero integral on the continuum by phase invariance. On the finite labels that power is \((a_1a_3)^{5/2}>0\) at every site by the fifth-root phases. Complex multilinearity shows failure for some real tests as well. \(\square\)

Since on the projective model every residual in (19) lies at a single level, (20) also recognizes the same metric without a complementary spectral lower bound if one uses its delayed fourth tensor in place of the gap and retains the static first-band forms. Indeed equality in (19) for every unit \(f\in E\) gives \(e_f/v_f=8\lambda/3\) by (15) and (11). The fourth tensor already gives \(S=8\) pointwise in any smooth realization by the zero variance of \(S\). Polarization yields (10), and the rest of the proof of Theorem 5 applies.

## 7. One square suffices in the recovered spherical dimension

For the sphere, equality in (19) for a **single** nonconstant first eigenfunction is enough in the recovered dimension. This uses a global argument, since the additional equation yields only one more cometric component.

**Theorem 8.** Let \(p_0,\ldots,p_d\), \(d\ge2\), be real smooth functions on a closed connected Riemannian manifold \(Y\). Assume the following pointwise equations

\[
 \sum_{i=0}^{d} p_i^2=1,\qquad
 \Delta p_i=\frac{d}{R^2}p_i,\qquad
 \Delta z^2=\frac{2(d+1)}{R^2}
       \left(z^2-\frac1{d+1}\right),\qquad z=p_0.
 \tag{21}
\]

Then \(\dim Y\ge d\). If \(\dim Y=d\), the map \(p\) is an isometry onto the round sphere of radius \(R\) in unit coordinate notation. No assumption of point separation, a regular evaluation map, or a spectral bound on the complement is needed.

In particular suppose a first band has the spherical second and fourth norms and the scalar action of its Laplacian. In an orthonormal basis of its \(d+1\) nonconstant functions divided by \(\sqrt{d+1}\), the first equation in (21) follows from \(\int(\sum p_i^2-1)^2=0\). Any unit axis may be chosen as \(z\). The observable equality (19) for that axis forces the last equation, since \(q_z=1/(d+1)\), \(\int z^4=3/[(d+1)(d+3)]\), and \(e_z/v_z=2(d+1)/R^2\). Thus the information added to the static first band can be one real number at one positive delay.

**Proof.** Rescale to \(R=1\). The product rule applied to (21) gives

\[
 |\nabla z|^2=1-z^2,\qquad \sum_i|\nabla p_i|^2=d .
 \tag{22}
\]

The maximum and minimum of \(z\) are \(1,-1\), since the first equation forces the absolute value at any critical point to be one and \(z\) is a nonconstant eigenfunction. At a critical point with \(z=\pm1\) let \(B\) be the Hessian endomorphism of \(z\). Differentiating the first equation of (22) twice there gives \(B^2=-z B\). Its trace is \(-dz\) by the eigenvalue equation. Thus \(B\) has exactly \(d\) nonzero eigenvalues. This proves the dimension bound.

Assume equality of dimensions. All extrema are nondegenerate and isolated, and there are finitely many. On the regular set write \(r=\arccos z\). Then

\[
 |\nabla r|=1,\qquad {\rm div}\,\nabla r=(d-1)\cot r .
 \tag{23}
\]

The flow lines of \(\nabla r\) are unit-speed geodesics, since the Hessian of \(r\) annihilates \(\nabla r\). Backward flow from a regular point reaches a maximum in length \(r\). Indeed \(r\) decreases at unit speed, the curve is Cauchy at its endpoint, and compactness and regularity prevent an earlier stop. Near each maximum \(o\), \(r\) is geodesic distance from \(o\). The short backward curves there end at \(o\) by isolation of the maxima, and are radial geodesics in a normal ball. Between any two levels \(0<r_1<r_2<\pi\) the flow gives a diffeomorphism of levels by compactness of the intervening slab. Hence the regular region issuing from \(o\) admits polar coordinates \((r,\omega)\) for \(0<r<\pi\), with \(\omega\) a unit vector in \(T_oY\), and

\[
 g=dr^2+\sin^2 r\,g_r,\qquad
 d{\rm vol}_{g_r}=d{\rm vol}_{S^{d-1}} .
 \tag{24}
\]

The volume statement is pointwise in the angular coordinates. Equation (23) fixes the logarithmic radial derivative of the volume density to be \((d-1)\cot r\), and geodesic polar coordinates at the regular pole fix the constant to the unit round density.

Write \(p=(\cos r,\sin r\,u(r,\omega))\) with \(|u|=1\). The differential at \(o\) of the last \(d\) components of \(p\) is an orthogonal map. In fact their squared sum is \(\sin^2 r\), so in every unit initial direction their derivative has length one. Taylor expansion along the radial geodesics shows that \(u\) extends continuously to \(r=0\) as that orthogonal map on the unit sphere. Therefore each angular map \(u_r\) has degree of absolute value one.

Now (22) yields

\[
 \sin^2r\,|\partial_r u|^2+
        |du_r|^2_{g_r,g_{\rm unit}}=d-1 .
 \tag{25}
\]

By arithmetic-geometric mean for its \(d-1\) squared singular values, the absolute angular Jacobian satisfies

\[
 |J(u_r)|\le
 \left(\frac{|du_r|^2}{d-1}\right)^{(d-1)/2}\le1 .
\]

The degree and the equal total volumes in (24) force equality everywhere. Thus \(u_r\) is a local isometry and (25) gives \(\partial_r u=0\). Consequently \(p\) is a local isometry throughout the regular set. Every regular point is in one of the polar regions above, and by continuity the isometry of the differential extends over the isolated extrema. Compactness and simple connectivity of the target sphere now give the global assertion. \(\square\)

### Why equal dimension matters for a single direction

There is a five-dimensional smooth counterexample to inferring the full Riemannian submersion of Theorem 3 from (21) alone. On the unit \(S^4\) write \(p=(z,\xi)\in\mathbb R\oplus\mathbb R^4\), and take an orthogonal skew map \(J\) on \(\mathbb R^4\) with \(J^2=-I\). The vector field \(K=(0,J\xi)\) is Killing of squared length \(1-z^2\). Using the round metric \(g_0\) to identify tensors with endomorphisms, set

\[
 B=K\otimes K-\tfrac13\big((1-z^2)I-\nabla z\otimes\nabla z\big),
 \quad A=I+\tfrac12 B,\qquad g_A=g_0(A^{-1}\cdot,\cdot).
\]

We have \(B\nabla z=0\), \({\rm tr} B=0\) and \({\rm div}_0 B=0\). For the last equality use \({\rm div}(K\otimes K)=-\tfrac12\nabla |K|^2=z\nabla z\) and \({\rm Hess}_0 z=-z g_0\), which gives divergence \(3z\nabla z\) for the tensor in parentheses. The eigenvalues of \(A\) lie in \([5/6,4/3]\). On \(S^4\times S^1\), with the circle angle of period \(2\pi\), use

\[
 g_Y=g_A+\tfrac1{25}\det(A)\,d\theta^2.
\]

Its normalized volume is the product of round probabilities because the two determinant factors cancel. On the base functions its Laplacian acts as \(-{\rm div}_0(A\nabla_0)\). This agrees with the round operator on every function \(F(z)+\sum_{j=1}^4 \xi_j G_j(z)\) with smooth one-variable coefficients. Indeed the correction has zero divergence coefficient and pairs the Hessian with \(B\), which kills both the metric trace and all terms involving \(dz\). Thus (21) holds with every joint moment of the coordinates, and even all functions of the displayed type have the same Laplacian action as on the round sphere.

The first positive eigenspace is still exactly the five coordinate functions. On base functions orthogonal to constants and coordinates the Rayleigh quotient is at least \(10\cdot5/6>4\). On the nonconstant circle frequencies it is at least \(25/(4/3)^4>4\). But the coordinate cometric is \(A\), different from the round one away from the poles. The recovered map is therefore not a Riemannian submersion to the round sphere. This is why the all-direction conclusion of Theorem 3 has a stronger implication for hidden dimensions.

### Sharpness of the spectral floor in dimension four

The bound \(\mu/\lambda=5/2\) in Theorem 3 cannot be replaced by any strictly smaller lower bound, even with every first-band moment supplied. In [the earlier nonround construction](../intrinsic_moments_20261216/sphere.md), replace \(c=1/100\) by any fixed \(0<c\le1/100\). The signs of the scalar cubic at \(-1,0\) and the positive lower bound for its derivative on that interval still hold with \(B=1-3c/8\). The tensor remains divergence-free of trace four, with determinant \((1-(3c/8)^2)^2<1\). The metric is nonround and has round probability volume and the complete first eigenspace at 4. On its orthogonal complement after removing constants its Rayleigh quotient is at least \(10(1-3c/8-c^2)\). For any proposed ratio \(\eta<5/2\) choose one fixed positive \(c\) satisfying \(10(1-3c/8-c^2)>4\eta\). This yields the counterexample without a limiting comparison.

## 8. One delayed scalar also identifies the complex projective plane

The angular argument works even when the angular metric changes shape with radius. Here the spheres of regular radius have a distinguished circle direction and the farthest locus is a projective line. Both features matter in the proof.

**Theorem 9.** Let a smooth closed connected Riemannian manifold \(Y\) realize the unital static second and fourth norms of the first band of Section 4, with actual Laplacian action \(\lambda I\) on its nonconstant part \(E\). A spectral bound on the complement is unnecessary. Among the unit vectors \(f\in E\), maximize the measured cubic moment and choose any maximizer \(f_0\). Put

\[
 t=\tfrac13+\tfrac1{\sqrt{18}}f_0 .
\]

For one fixed \(\tau>0\), require just the scalar equation

\[
 \langle t^2,e^{-\tau\Delta}t^2\rangle
 =\tfrac1{36}+\tfrac8{225}e^{-\tau\lambda}
                   +\tfrac1{300} e^{-8\tau\lambda/3}.
 \tag{26}
\]

Then \(\dim Y\ge4\), with equality only for \(\mathbb{CP}^2\) with metric \((12/\lambda)g_{\rm FS}\). Conversely that metric realizes these data. The finite transition (20) realizes the same static and delayed data, with \(\lambda=(\log40)/\tau\).

**Proof.** Choose the frame of (15) and rescale to \(\lambda=12\), rescaling the time unit correspondingly. In the notation of Theorem 5 the recovered matrix \(P=\tfrac13I+X/\sqrt{12}\) satisfies \(P^2=P\) everywhere already from static data. Indeed \(\|P^2-P\|_{\rm HS}^2\) is a nonnegative quartic polynomial in the observed functions with zero mean on the projective model. Thus the evaluation gives a smooth map \(p:Y\to\mathbb{CP}^2\). We have \(|X|^2=8\) pointwise and \(\sum_i |\nabla X_i|^2=12\cdot 8\) by the coordinate eigenvalue equations. Since a horizontal tangent vector \(w\) at a unit \(z\) gives \(\delta P=wz^*+zw^*\) with \({\rm tr}((\delta P)^2)=2|w|^2\), the embedding \(X=\sqrt{12}(P-I/3)\) multiplies squared lengths by 24. It follows that

\[
 |dp|^2_{\rm HS}=4
 \tag{27}
\]

pointwise, without having inferred the individual cometric entries.

The cubic moment is a positive multiple of \({\rm tr}(A^3)\) on traceless Hermitian matrices with \({\rm tr}(A^2)=1\). Lagrange multipliers give \(3A^2=uA+vI\), so a maximizer has two distinct eigenvalues. The trace, norm and positive sign of the maximum give \(A=\sqrt{3/2}(P_0-I/3)\) with \(P_0\) a rank-one projector. Thus \(t={\rm tr}(P_0P)\in[0,1]\). By (17) its moments through degree four are \(1/3,1/6,1/10,1/15\). Its projected square is \(q_t=\tfrac45t-\tfrac1{10}\). Indeed on the model that projection must be fixed by the unitary stabilizer of \(P_0\), whose fixed first-band functions span \(1,t\), and the first three moments determine the coefficients. The measured moments give the same projection on \(Y\).

Consequently \(v_t=1/300\), \(e_t=8/75\) in the scaled metric. Equation (26) is equality in (19), giving \(\Delta(t^2-q_t)=32(t^2-q_t)\). Since \(\Delta t=12(t-1/3)\), this is

\[
 \Delta t^2=32t^2-16t,\qquad |\nabla t|^2=4t(1-t).
\]

The extrema are 0 and 1. At a maximum the Hessian satisfies \(B^2=-2B\) by twice differentiating the gradient equation, and has trace \(-8\). Its rank is four, proving the dimension bound.

Now suppose \(\dim Y=4\). All maxima are isolated nondegenerate points. On \(0<t<1\) put \(r=\arccos\sqrt{t}\). The two scalar equations give

\[
 |\nabla r|=1,\qquad {\rm div}\,\nabla r=3\cot r-\tan r.
\]

Exactly as in Theorem 8, each regular region issuing from a maximum has polar coordinate metric \(dr^2+h_r\) on \(0<r<\pi/2\), with angular volume

\[
 d{\rm vol}_{h_r}=\sin^3 r\cos r\,d{\rm vol}_{S^3}.
 \tag{28}
\]

The farthest set \(t=0\) need not consist of isolated points. It has empty interior since \(\Delta t=-4\) there, and all regular points flow back to maxima as before.

Choose \(P_0\) to project to the first complex axis. The target point has a unique unit representative \((\cos r,\sin r\,u)\) with \(u\in S^3\subset\mathbb C^2\) on this regular region. Subtracting the common-phase component from the differential of this representative gives the target metric

\[
 dr^2+k_r,\qquad
 k_r=\sin^2r\left(g_{S^3}-\sin^2r\,\eta\otimes\eta\right),
 \qquad \eta(w)={\rm Re}\langle iu,w\rangle .
\]

Its angular volume is precisely (28), since the distinguished direction \(iu\) acquires the extra length factor \(\cos r\). In local affine coordinates around \(P_0\) the map has expression \(\tan r\,u(r,\omega)\). Its differential at the pole is orthogonal by the same directional-length argument as in Theorem 8. Thus each \(u_r:S^3\to S^3\) has absolute degree one. Equation (27) gives

\[
 |\partial_r u|_{k_r}^2+|du_r|^2_{h_r,k_r}=3.
\]

The absolute angular Jacobian is at most one, with equality forced everywhere by degree and (28). Hence \(\partial_r u=0\) and \(u_r^* k_r=h_r\). The map \(p\) is a local isometry on the regular set and by density on all of \(Y\). Compactness and simple connectivity of \(\mathbb{CP}^2\) give the isometry. The converse follows from the projective spectrum in Theorem 5. Proposition 7 supplies the exact finite observation (26). \(\square\)

Thus two independent choices of additional information give four-dimensional rigidity. One can use the cubic tensor and a sharp spectral exclusion interval, or retain static fourth moments and one specifically chosen delayed scalar. The first choice controls all higher-dimensional realizations by submersions. The single-direction argument proves the lower bound and equal-dimensional rigidity, with no general submersion conclusion in higher dimension.

## Provenance and verification

The single-eigenfunction expansion underlying Lemma 1 is also the sum rule in [Bonifacio and Hinterbichler, equation (2.48)](https://arxiv.org/pdf/1910.04767#page=16), after normalizing volume. Here the chain rule proves it directly. The averaging, equality, intrinsic reconstruction and polar arguments above are direct proofs, with no priority claim. The submersion formula is reviewed in the [earlier sphere note](../intrinsic_moments_20261216/sphere.md), and the base spectrum in Section 4 follows directly from the quotient construction.

The [companion script](curved_checks.py) checks both discriminants and all 371 monomials of bidegree \((k,k)\), \(0\le k\le4\), by exact fifth-root cancellation and symmetric-polynomial reduction for the 35 surviving moments. It separately constructs the 300-state transition numerically from the conditional resampling probabilities. It checks the full spectra, the third and fourth tensors in an explicit real basis, the product projection and the degree-two action of (20) to absolute tolerance \(10^{-13}\). The corrected matrix has rank 36, minimum entry approximately \(0.003001888\), and the fifth-moment discrepancy in Proposition 7 is approximately \(0.004277949\). These numerical checks support the finite calculations. The geometric proofs do not depend on them.
