# Exact site counts and spacing on a round sphere, up to dimension-dependent constants

26 December 2026. This note takes the half-word problem in [the repeated-observation note](time_moments.md) beyond its Gram lower bound. All inequalities compare exact models at an individual positive step. They also quantify what can change when choosing a different step or radius. No convergence of models is used to define equivalence.

## AS1. Statement

On the round \(S_R^d\), \(d\ge2\), write \(s=\tau/R^2>0\) and \(\rho_j=j(j+d-1)\). Let the complete retained space be all spherical polynomials through degree \(l\ge1\), with
\[
 \rho_l\le R^2\Lambda<\rho_{l+1},\qquad \beta=e^{-\tau\Lambda}.
\]
Fix an insertion count \(m=2r\) or \(2r+1\), \(r\ge2\). Require all stationary tensors through \(m\) insertions at arbitrary nonnegative integer gaps, the unital inner product identification, band action and completeness of the retained band. Let \(N_*\) be the least possible number of sites in a reversible stochastic realization. Constants in \(\asymp\) can depend on \(d,l,r\), independently of \(R,\tau,\Lambda\).

**Theorem AS1.** One has
\[
                  N_*\asymp 1+s^{-d/2}.
\]
The upper bound holds with strictly positive transition entries, positive masses and positive semidefinite transition. One can use distinct sites on the sphere with both their minimum distance and covering radius comparable to \(R\min(1,\sqrt{s})\) in the spherical metric. The same order of growth holds if only the band data, static tensors through four factors, and the four-factor tensors with inner gap 1 or 2 and outer gaps zero are requested.

In particular a four-sphere requires order \(1+R^4/\tau^2\) sites. This is already forced by the indicated **finite** protocol. For each fixed \(l,r,d\) the half-word rank for arbitrary waits is independent of \(s\), equal to the dimension of spherical polynomials through degree \(rl\). Products of at most \(r\) members of the band span that space by grouping the coordinate monomials, and propagation preserves it. Thus even on this single continuum type no multiplier-independent multiple of the half-word rank bounds the positive realization size.

The geometry claimed is that of the evaluations of the degree-one observables. The proof below recovers these as part of any unital tensor identification, without positing a map of the hidden sites into a sphere. The upper bound then **constructs** a model in that geometry. Its transition is dense. A [separate local construction](atomic_local.md) reaches the same order with bounded degree and jumps, and covers circles and products. Neither count selects a separate cell dimension of a microscopic complex.

## AS2. A lower bound from supporting directions

Use the unit direction \(x\in S^d\) on the continuum sphere. In any realization let \(x_i\in\mathbb R^{d+1}\) be the values of the images of its coordinate functions. Positive masses and the static fourth moments imply \(\sum_a x_{ia}^2=1\) at each site, by the squared norm of the relation. The weighted mean is zero and the covariance is \(I/(d+1)\).

Write \(\alpha=e^{-ds}\), \(q=e^{-2(d+1)s}\). For each trace-free quadratic \(h=x_a x_b-\delta_{ab}/(d+1)\), interpreted by pointwise multiplication on the sites, the data give
\[
 \|(P-q)h\|^2
   =\langle h,P^2h\rangle-2q\langle h,Ph\rangle+q^2\langle h,h\rangle=0 .
\]
Here reversibility is used, and the corresponding continuum expression vanishes by the degree-two eigenvalue. Thus for a single transition from a site with value \(x\) to random value \(y\),
\[
 \mathbb E_x y=\alpha x,\qquad
 \mathbb E_x yy^\top=qxx^\top+\nu I,\qquad \nu=(1-q)/(d+1).
\]
Put \(B=\mathbb E_x(1-x\cdot y)^2=1-2\alpha+(1+dq)/(d+1)\). The separate extremal row-jump estimate in [December 16, C2](../intrinsic_moments_20261216/curved_graph.md) uses the same two scalar radial moments. Here the tangential second moments force global covering.

For any unit vector \(v\), select \(x=x_i\) maximizing \(v\cdot x_i\). The maximum \(c\) is positive by the mean and covariance. Write \(v=cx+\sin\theta\,u\) with \(u\perp x\) unit, \(0\le\theta<\pi/2\). The supporting inequality gives
\[
              \sin\theta\,(u\cdot y)_+\le c(1-x\cdot y).
\]
The scalar \(Z=u\cdot y\) has zero mean, second moment \(\nu\), and fourth moment at most \(4B\) since \(Z^2\le 1-(x\cdot y)^2\). Hölder interpolation gives
\[
 \mathbb E_x Z_+=\tfrac12\mathbb E_x |Z|
 \ge \frac{\nu^{3/2}}{2(\mathbb E_x Z^4)^{1/2}}
 \ge \frac{\nu^{3/2}}{4\sqrt B}.
\]
Consequently **every** direction lies in a cap about some recovered site of angular radius
\[
                  b=\arctan\frac{4(1-\alpha)\sqrt B}{\nu^{3/2}} .
\]
With \(\omega_d\) the surface area of the unit \(d\)-sphere, the number of distinct evaluations is at least
\[
             \frac{d\,\omega_d}{\omega_{d-1} b^d} .
\]
Indeed a cap has area \(\omega_{d-1}\int_0^b\sin^{d-1}\theta\,d\theta\le\omega_{d-1} b^d/d\). For \(s\le1\), \(1-\alpha\le ds\), \(\nu\ge2s e^{-2(d+1)s}\), and \(B\le d(d+2)s^2\) by the next calculation. This proves \(b\le C_d\sqrt{s}\) and the lower bound. The argument applies even to repeated evaluations and to transitions with signed spectrum, provided entries are nonnegative and reversibility holds.

## AS3. A positive polynomial filter with exact low multipliers

The key to an optimal-order upper bound is to use a polynomial of degree at most \(C/\sqrt{s}\) for small \(s\). Approximating a heat kernel by a sharp spectral truncation below its pointwise minimum could require far more modes. We interpolate a fixed list of multipliers exactly and control all the other multipliers.

Normalize surface measure to a probability. For \(t>0\) denote by \(M_k(t)\) the heat expectation at \(x\) of \((1-x\cdot y)^k\) at dimensionless time \(t\). Applied to \(z^k\), \(z=1-x\cdot y\), the positive spherical Laplacian acts by
\[
 H z^k=\rho_k z^k-k(2k+d-2)z^{k-1}.
\]
This follows from \(|\nabla z|^2=2z-z^2\) and \(Hz=d(z-1)\). Hence \(M_0=1\) and for \(k\ge1\),
\[
 M_k(t)=k(2k+d-2)\int_0^t e^{-\rho_k(t-u)}M_{k-1}(u)\,du .
\]
Writing \(a_k=\prod_{i=1}^k(2i+d-2)\), induction gives the finite inequalities
\[
          e^{-\rho_k t}a_k t^k\le M_k(t)\le a_k t^k .
\tag{1}
\]

**Lemma AS2.** Fix \(D=rl\ge2\). There is \(t_0>0\) such that for every \(0<t\le t_0\) a symmetric nonnegative zonal polynomial kernel \(Q_t(x,y)\) of degree at most \(C/\sqrt{t}\) is stochastic and has multiplier \(e^{-\rho_j t}\) for \(0\le j\le D\). Every multiplier at a degree \(j>D\) has absolute value strictly less than \(e^{-\rho_{l+1}t}\).

**Proof, radial moments.** Write \(v(a)=(a,a^2,\ldots,a^D)\) and \(A=(a_1,\ldots,a_D)\). This \(A\) is the moment vector of a law of positive density proportional to \(a^{d/2-1}e^{-a/2}\) on the positive half-line, by integration by parts. A finite set of positive numbers \(b_i\) can be chosen so that the convex hull of \(v(b_i)\) contains a ball of positive radius \(\eta\) about \(A\). Indeed in each unit direction \(h\) some \(h\cdot(v(b)-A)>0\), since the polynomial is nonconstant with expectation zero. Cover the unit sphere of directions by finitely many such open sets and take the positive minimum of the maximum support excess.

For each fixed \(b=b_i\) put \(\theta_b=\arccos(1-bt)\). Choose an integer \(p\) with \(2p>d+2D\), \(L\ge1\) a constant to be fixed, and \(n=\lceil L/\sqrt t\rceil\). At angle \(\theta\) use the nonnegative kernel
\[
 J_n(u)=\left(\frac{\sin(nu/2)}{n\sin(u/2)}\right)^{2p},\qquad
       J_n(\theta-\theta_b)+J_n(\theta+\theta_b).
\]
Removable singularities are filled by continuity. The sum is an even trigonometric polynomial, hence a polynomial in \(\cos\theta\) of degree at most \(p(n-1)\). Normalize it against \(\sin^{d-1}\theta\,d\theta\) on \([0,\pi]\) to obtain a probability law. Its moment vector for \((1-\cos\theta)/t\) is within \(C_b/L\) of \(v(b)\), uniformly for sufficiently small \(t\).

Here are the estimates for this assertion. We have \(\theta_b\asymp_b\sqrt{t}\) and can take \(\theta_b+1/n\le\pi/2\). On \([\theta_b,\theta_b+1/n]\) the first summand is bounded below by a positive constant, so the normalizer is at least \(c_b t^{(d-1)/2}/n\). With \(u=n|\theta-\theta_b|\), both summands are bounded by \(C(1+u)^{-2p}\). For the reflected summand use \(\operatorname{dist}(\theta+\theta_b,2\pi\mathbb Z)\ge|\theta-\theta_b|\). Also,
\[
 \sin\theta\le C_b\sqrt{t}(1+u),\qquad
 \left|\left(\frac{1-\cos\theta}{t}\right)^k-b^k\right|
       \le \frac{C_{b,k}u}{n\sqrt t}(1+u)^{2k-1}.
\]
The second estimate follows from the derivative and \(1-\cos\theta\le\theta^2/2\). Integration reduces the normalized error to at most
\[
       \frac{C_{b,k}'}{n\sqrt t}\int_0^\infty
           u(1+u)^{2k+d-2-2p}\,du\le C_{b,k}''/L .
\]
Choose \(L\) large so the errors of all the finitely many vectors are below \(\eta/3\). By (1), choose \(t_0\) small so that the target \((M_k(t)/t^k)_{k=1}^D\) is within \(\eta/3\) of \(A\). The support inequalities in every direction put it in the convex hull of the actual normalized kernel vectors. A convex combination giving this vector exactly, with each kernel normalized for spherical probability measure, defines \(Q_t\).

**Proof, the spectrum.** A zonal probability averaging operator has multiplier \(\mathbb E P_j(x\cdot y)\) on the degree \(j\) harmonics, where
\[
 P_j(z)=\mathbb E\big(z+i\sqrt{1-z^2}\,U\big)^j,\qquad
 U\text{ is the first coordinate of a uniform vector on } S^{d-1}.
\]
For completeness, the average of \(((x+i u)\cdot y)^j\) over unit \(u\perp x\) is a homogeneous harmonic in \(y\), since \((x+i u)\cdot(x+i u)=0\). It is invariant under orthogonal transformations fixing \(x\), and takes value 1 at \(x\). Such invariant degree \(j\) harmonics are uniquely specified by their value there. In the expansion in \((x\cdot y)^{j-2k}|y-(x\cdot y)x|^{2k}\), the Laplace equation determines successive coefficients from the initial one. Averaging any degree \(j\) harmonic over that stabilizer thus gives its value at \(x\) times \(P_j(x\cdot y)\). Integration against the zonal probability gives the assertion. The spherical degree eigenvalues follow from the Euclidean Laplacian in polar coordinates.

The interpolated moments fix every multiplier through degree \(D\), because \(P_j\) is a polynomial of degree at most \(j\). It remains to exclude spurious high eigenvalues. Choose an integer \(k_0\) with \(2k_0(d-1)>\rho_{l+1}\). For \(j\ge2k_0\), using \(\mathbb E U^2=1/d\),
\[
 \begin{split}
 |P_j(z)|&\le\mathbb E[1-(1-z^2)(1-U^2)]^{k_0}\\
 &\le1-k_0(1-1/d)(1-z^2)+C_{k_0}(1-z^2)^2 .
 \end{split}
\]
The exact first two radial moments and (1) give \(\mathbb E(1-z^2)=2dt+O(t^2)\), \(\mathbb E(1-z^2)^2\le4M_2(t)=O(t^2)\). The absolute multiplier is therefore at most \(1-2k_0(d-1)t+C't^2<e^{-\rho_{l+1}t}\) after reducing \(t_0\). For the finite remaining degrees \(D<j<2k_0\) use \(P'_j(1)=\rho_j/d\) from the spherical eigenvalue equation. The multiplier equals \(1-\rho_j t+O_j(t^2)\) by Taylor expansion using (1). Since \(D=rl\ge l+1\), it is positive and strictly smaller than the required bound throughout a sufficiently small positive interval. All remainder bounds here use fixed polynomial coefficients and (1), uniformly at the indicated positive times. This proves the lemma.

**From the filter to a positive transition.** Choose \(k=\max(1,\lceil s/(2t_0)\rceil)\), \(t=s/(2k)\), and \(L_s=Q_t^{2k}\) as a composition of integral operators. It is positive semidefinite, stochastic, and its kernel is strictly positive. In fact for each center the nonzero nonnegative polynomial vanishes only on a set of measure zero, so the square kernel is positive at every pair. Its polynomial degree in each variable is at most \(M=p(n-1)\), unchanged as an upper bound under composition. We have \(M\le C(1+s^{-1/2})\), since \(t\ge t_0/2\) when \(s\ge2t_0\). The multipliers through \(D\) are exactly \(e^{-\rho_j s}\), and all above \(D\) are strictly smaller than \(e^{-\rho_{l+1}s}\).

## AS4. Positive cubature with a controlled minimum spacing

Here is a direct proof to avoid an extra design existence assumption. On the unit \(d\)-sphere and for any integer \(J\ge1\), there is a positive cubature through degree \(J\) with angular separation at least \(c_d/J\), covering radius at most \(c_d/J\), and \(O_d(J^d)\) sites.

Let \(D_{ab}\) be the infinitesimal rotations in the coordinate planes, \(B_d=\binom{d+1}{2}\). They preserve degree, and \(|\nabla f|\le\sum_{a<b}|D_{ab} f|\) by tangency. On polynomials through degree \(J\),
\[
                      \|D_{ab} f\|_1\le 10J\|f\|_1.
\]
Indeed the restriction to a rotation orbit is a trigonometric polynomial of degree at most \(J\), reproduced under normalized convolution with \(2F_{2J}-F_J\), where \(F_n=|\sum_{k=0}^{n-1}e^{ik\theta}|^2/n\). The derivative of \(F_n\) has \(L^1\) norm at most \(2n\) by Cauchy–Schwarz and orthogonality of the exponentials. Differentiate the convolution and integrate over the sphere using rotation invariance.

Choose a maximal \(\delta\)-separated net for \(\delta=1/(100 B_d J)\). Its closed radius-\(\delta\) balls \(B_i\) cover the sphere. Let \(w_i\) be the masses of the Voronoi cells for the sites \(x_i\). Such cells contain the open balls of radius \(\delta/2\), so all masses are positive and the number is \(O_d(J^d)\) by the cap area formula. Put
\[
 S(f)=\sum_i w_i\sup_{B_i}|f|,\qquad K=\sup_{f\ne0}S(f)/\|f\|_1
\]
over this finite-dimensional polynomial space, so \(K<\infty\). Joining each point of a cell and each point of its ball through the center gives
\[
 S(f)\le\|f\|_1+2\delta\sum_{a<b} S(D_{ab} f)
       \le(1+20\delta B_d J K)\|f\|_1 .
\]
Thus \(K\le5/4\). Using the path to the center alone gives
\[
 \sum_i\int_{\mathrm{cell}_i}|f(x)-f(x_i)|\,d\mu(x)
 \le \delta\sum_{a<b} S(D_{ab} f)\le\|f\|_1/8 .
\]
The quadrature error is bounded by this, and \(\sum_iw_i|f(x_i)|\ge7\|f\|_1/8\). Therefore the linear error functional on the image of evaluation has norm at most \(1/7\) for the weighted \(\ell^1\) norm. Extend it to all site vectors with the same bound. Its coefficients have form \(w_i\epsilon_i\), \(|\epsilon_i|\le1/7\). Taking the error to be integral minus preliminary rule, the masses \(w_i(1+\epsilon_i)\) give the claimed positive exact rule. The constant fixes their sum.

## AS5. Completing the proof

Apply AS4 with \(J=\max(2M,2rl+l)\), enlarging \(J\) if needed to be at least \(\lceil1/\sqrt{s}\rceil\). Let \(w_i\) now denote the exact masses. Set
\[
                        P_{ij}=w_j L_s(x_i,x_j).
\]
The kernel has a finite expansion in an orthonormal spherical harmonic basis of degrees through \(M\), with the computed multipliers. Products of its basis members integrate exactly. Hence these same eigenvectors after evaluation are orthonormal for \(w\), the finite matrix has their stated multipliers and is zero on their orthogonal complement. It has the required positivity, reversibility and complete retained band. Every half word of length at most \(r\) is a polynomial through \(rl\), where the transition and each of its integer powers agree exactly with heat. Pairing two halves, optionally with one additional insertion between, requires integrals only through \(2rl+l\). The rule integrates all of them. The identification is an isometry on the retained space, and thus gives the required realization. The upper cardinal and spacing bounds follow from the choice of \(J\), with the matching upper bound on minimum separation from packing and the lower bound on covering radius from cap area.

In physical length units on the sphere, at each preassigned \(R\ge\sqrt\tau>0\) this construction has spacing at least \(c_{d,l,r}\sqrt\tau\), even if \(R/\sqrt\tau\) is large. No microscopic spacing is driven to zero to make any equality true. The construction and cardinal estimate do not assert that a particular independent local graph has this geometry. Nor can the intrinsic rank alone select four dimensions.
