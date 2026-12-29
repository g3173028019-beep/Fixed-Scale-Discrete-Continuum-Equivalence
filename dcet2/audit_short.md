# Independent audit of Q2–Q4 and a sharp cubature bound without a logarithm

**Verdict.** [Q2–Q4](review_critical.md) pass, including the comparison-dependent choice of labels and the positive-mass quantifiers. The original cubature size counts sites. The number of nonzero ordered transitions can be quadratic in the number of sites. Sections 2–3 below strengthen Q2 by removing the logarithm.

**Theorem Q2+.** Let \(Y=G/H\) be a compact connected normal homogeneous Riemannian manifold of dimension \(e>0\) with probability volume. Fix a finite complete band through energy \(\Lambda\) and an observation order \(q\). For every sufficiently small \(t>0\) there is a single finite model of cardinality
\[
                            O(t^{-e/2})                          \tag{QS1}
\]
matching all words through \(q\) for arbitrary positive gaps composed of times in \([t,\infty)\). The model uses one law, one unital band isometry and strictly positive reversible stochastic steps, each positive semidefinite with the exact entire cutoff. The number of sites and the jump bound can depend on \(t\). Any prescribed elementary spacing on a line suffices for the finite placement. If the observed band embeds and the hypotheses of Q3 or Q4 with \(k=e\) apply, the exponent is sharp.

In particular, given Q1 in [the source](review_critical.md), the dimension-70 orbit has exact finite comparisons through seven with \(O(t^{-28})\) sites. This audit takes Q1 as input for that application. The theorem and proofs of Q2–Q4 are independent of the representation-theoretic calculations in Q1.

## 1. Review of the original Q2

Let \(\mathcal V_B=\mathbf1_{[0,B^2]}(L)L^2(Y)\) be the real frequency cutoff. The normal metric makes \(L=-\sum_iX_i^2\) for the infinitesimal actions of an orthonormal Lie basis. On \(\mathcal V_B\otimes\mathcal V_D\) the two families \(X_i\otimes I\) and \(I\otimes X_i\) have norms at most \(B\) and \(D\) as maps into the Hilbert direct sum indexed by \(i\). The tensor Casimir therefore has upper bound \((B+D)^2 I\). Multiplication is an intertwiner on the finite-dimensional tensor product, proving
\[
                       \mathcal V_B\mathcal V_D
                                    \subset\mathcal V_{B+D}.      \tag{QS2}
\]
This sharper product estimate uses the normal homogeneous metric.

For \(s=t/2,\ u\ge s\), the absolute spectral tail beyond \(B\) is at most \(e^{-uB^2/2}\) times the geometric mean of the two full diagonal heat values at \(u/2\). These values are equal to the trace by transitivity and normalized volume, and are \(O(s^{-e/2})\) by Weyl counting. The moment matrix in Q2 is \(A_u(x)=K_u(\psi\psi^{\mathsf T})(x)\) exactly by (QS2) once \(B\ge2D\). The full heat is strictly positive and the basis is orthonormal, so \(A_u\) is positive definite. Its determinant is independent of \(x\) by orthogonal conjugation and is analytic at \(u=0\) by the finite expansion. It is positive for \(u>0\) and tends to one at infinity, so the polynomial bound on its inverse follows.

The correction has the stated sign. In the range \(B_u(x,y)<0\), its magnitude after multiplication by \(1-\delta_u h_u\) is at most \(3\delta_u/8\). The added \(\delta_u\) gives a strict positive margin. The subtracted row moment is \(\delta_u A_u A_u^{-1}e_0\), exactly canceling the additive correction on the fixed space. Simultaneous invariance gives \(L_x h_u=L_y h_u\) because the infinitesimal actions in different variables commute. This makes the correction frequency bounded also in \(x\). The same argument for the corrected kernel implies that each eigenspace reduces its operator. No symmetry of that kernel is needed. The norm margin uses \(s^{-C}\exp[-s(B^2/4-\Lambda)]=o(s)\) for the stated \(B\). The finite positive cubature and the exact passage to a reversible step are verified in Section 3 below. Thus the original logarithmic upper bound is valid.

## 2. Proof of Q2+ at short times

Fix \(D\) with \(D\ge q\sqrt\Lambda\) and \(D^2>2\Lambda\), put \(V=\mathcal V_D\), and let \(\lambda'\) be the first energy above \(D^2\). Write \(K_u=e^{-uL}\), and use \(K_u(x,y)\) for its probability-volume kernel. Fix \(o\in Y\). For real \(\phi\in V\) the following is a norm for every \(u>0\),
\[
                   p_u(\phi)=K_u|\phi|(o).
\]
We construct an invariant positive finite-frequency averaging operator \(J_N\) such that
\[
    \|(I-J_N)|_V\|_{p_u\to p_u}
            \le\frac{C_D}{N\sqrt u}
                   \quad (0<u\le u_0,\ N\sqrt u\ge1).          \tag{QS3}
\]
All constants here are fixed before the lower time bound \(t\) is chosen.

### The norm on a fixed spectral space

Every nonzero \(\phi\in V\) has a finite order of vanishing at \(o\). Indeed the Lie algebra preserves \(V\), and any product of infinitesimal actions on a flat function vanishes at \(o\). Expanding the finite-dimensional matrix exponentials of these actions shows that all products of one-parameter groups send such a function to functions vanishing at \(o\). The identity component acts transitively since its orbits have full tangent spaces and \(Y\) is connected. Hence the function must vanish identically.

The decreasing subspaces of \(V\) defined by vanishing of all derivatives below a given order therefore reach zero. Choose a basis \(\phi_i\) adapted to these subspaces. In normal coordinates at \(o\), let \(P_i\) denote the first nonzero Taylor term and \(j_i\) its degree. The polynomials \(P_i\) are linearly independent, by the basis choice at equal degrees and by homogeneity across different degrees. Put \(J=\max(1,\max_i j_i)\).

For \(Z\) a centered Gaussian on \(\mathbb R^e\) with covariance \(2I\),
\[
  u^{-(j_i+j_l)/2}K_u(\phi_i\phi_l)(o)
                  \longrightarrow \mathbb E[P_i(Z)P_l(Z)] .
                                                                  \tag{QS4}
\]
Indeed the left heat value before rescaling is analytic in \(u\) by (QS2). Put \(m=j_i+j_l\). In its Taylor series all terms of order \(k<m/2\) vanish because \((-L)^k\) has differential order \(2k\). If \(m\) is odd the limit is zero. If \(m=2k\), only the principal part of \((-L)^k\) survives in the leading coefficient. In normal coordinates this is \(\Delta_{\mathbb R^e}^k(P_iP_l)(0)/k!\), the stated Gaussian moment by the elementary polynomial heat formula. This proves (QS4).

The limiting Gram is positive definite. Thus the square root of \(K_u\phi^2(o)\) is comparable to \(\sum_i |b_i|u^{j_i/2}\) for \(\phi=\sum_i b_i\phi_i\) and small \(u\). The fourth root of \(K_u\phi^4(o)\) has the corresponding upper bound, since \(K_u\phi_i^4(o)=O(u^{2j_i})\) by the same finite Taylor expansion, and one can sum the individual \(L^4\) norms. Interpolation of the first, second and fourth moments gives
\[
                p_u(\phi)\asymp\sum_i |b_i|u^{j_i/2}
                         \qquad(0<u\le u_0),                    \tag{QS5}
\]
shrinking \(u_0\le1\) as needed. This uses neither a pointwise approximation to the heat density near its diagonal nor a lower eigenvalue gap for the rescaled Gram at variable spectral cutoff.

### A positive polynomial kernel with localized moments

Take a fixed finite spectral embedding \(\Psi\) using the column of a full real orthonormal basis of some \(\mathcal V_{D_0}\). To see existence, finitely many coordinate charts with smooth cutoffs \(\chi_j\) positive on a covering by smaller open sets give an embedding by the cutoffs and the cutoff times each coordinate, extended by zero. A smooth embedding of a compact Riemannian manifold has a lower Lipschitz bound for ambient chord distances, by its uniformly injective differential at close pairs and compactness away from the diagonal. Approximating the finitely many functions by spectral partial sums in \(C^1\) preserves this bound. Such approximation follows by applying arbitrarily high powers of \(I+L\) and Sobolev embedding. Passing to all basis coordinates of that finite cutoff still gives an embedding. In particular, for geodesic distance \(d_Y\),
\[
                 |\Psi(x)-\Psi(y)|\asymp d_Y(x,y).
\]
The left side is invariant under the simultaneous group action. For \(1\le j\le J\),
\[
                    K_u(d_Y(o,\cdot)^j)(o)\le C_j u^{j/2}.
                                                                  \tag{QS6}
\]
In fact the \(2j\)-th power of the chord distance from \(o\) belongs to a fixed spectral space by (QS2) and vanishes to order at least \(2j\) at \(o\). Its heat value is \(O(u^j)\) by the Taylor argument above. Apply Cauchy–Schwarz and the distance comparison.

Choose a small \(c>0\) so that \(\cos\theta(x,y)=1-c|\Psi(x)-\Psi(y)|^2\) lies in \([0,1]\), with \(\theta\in[0,\pi/2]\). Thus \(\theta\asymp d_Y\). Choose an integer \(p\) with \(2p>e+J\). For integers \(N\ge2\) define
\[
  L_N(x,y)=\left(\frac{\sin(N\theta/2)}
                            {N\sin(\theta/2)}\right)^{2p},
   \qquad
  J_N(x,y)=\frac{L_N(x,y)}{\int L_N(x,z)\,dz}.
\]
At \(\theta=0\) the ratio is one. The denominator integral is independent of \(x\) by transitivity. The square of the sine ratio is \((1-T_N(v))/(N^2(1-v))\) at \(v=\cos\theta\), with \(T_N\) the degree-\(N\) Chebyshev polynomial. Thus the kernel lies in \(\mathcal V_{C_0N}\otimes\mathcal V_{C_0N}\) by (QS2), for one fixed \(C_0\). It is symmetric, invariant and nonnegative. The normalized operator is a Markov contraction preserving all spectral spaces by invariance.

Before normalization the kernel is at most \(C(1+N d_Y(x,y))^{-2p}\), by the elementary sine bounds, and is bounded below by a positive constant on \(d_Y(x,y)\le c'/N\). Compactness gives uniform volume comparison with \(r^e\) at small radii. Integrating in dyadic annuli gives a normalizing integral comparable to \(N^{-e}\), and
\[
    \sup_x\int J_N(x,y)d_Y(x,y)^j\,dy\le C_j N^{-j}
                   \qquad (1\le j\le J).                         \tag{QS7}
\]
Here \(J_N\) itself need not be positive semidefinite.

For a basis element with \(j_i\ge1\), the gradient vanishing order gives
\[
  |\phi_i(y)-\phi_i(z)|
       \le C\,d_Y(y,z)\big(d_Y(o,y)+d_Y(y,z)\big)^{j_i-1}.
\]
This follows by integrating the gradient along a minimizing geodesic and using compactness outside the coordinate patch. Average in \(z\) with \(J_N(y,z)\), then in \(y\) with \(K_u(o,y)\). Equations (QS6)–(QS7) give
\[
 p_u((I-J_N)\phi_i)
       \le C\big(N^{-1}u^{(j_i-1)/2}+N^{-j_i}\big)
       \le C\frac{u^{j_i/2}}{N\sqrt u}.
\]
For \(j_i=0\) a bounded gradient gives \(C/N\), which suffices as \(u\le1\). Sum over coefficients and use (QS5). This proves (QS3).

### Correcting the finitely many moments while retaining positivity

Set \(s=t/2\) and choose \(N=\lceil C_1/\sqrt s\rceil\), with \(C_1\) sufficiently large. For \(s\le u\le u_0\), (QS3) gives \(\|I-J_N\|_{p_u\to p_u}\le1/3\) on \(V\). The inverse on \(V\) therefore satisfies
\[
        \big|K_u((J_N^{-1}-I)\phi)(o)\big|
                      \le \tfrac12 p_u(\phi)\qquad(\phi\in V).
\]
Hahn–Banach in real \(L^1(K_u(o,y)\,dy)\), followed by its dual representation, gives a function \(b_u\) of absolute value at most \(1/2\) with
\[
     \int K_u(o,y)b_u(y)\phi(y)\,dy
           =K_u((J_N^{-1}-I)\phi)(o)\qquad(\phi\in V).
\]
This functional vanishes on 1. Define the row
\[
           q_u(o,z)=\int K_u(o,y)(1+b_u(y))J_N(y,z)\,dy .
\]
It has integral one, lies in \(\mathcal V_{C_0N}\) as a function of \(z\), and is at least \((K_uJ_N)(o,z)/2>0\) by strict heat positivity and the column integrals of \(J_N\). Testing the functional on \(J_N\phi\in V\) gives \(q_u\phi(o)=K_u\phi(o)\) exactly.

Average this row over the stabilizer of \(o\). Equivalently, use Haar measure on the compact closure of its orthogonal image in the finite spectral space, enlarging that space to contain \(V\) if needed. The constraints and lower bound persist, since the heat and \(J_N\) are invariant and evaluation is continuous in the finite space. The resulting stabilizer-invariant row extends to an invariant kernel \(Q_u(go,z)=q_u(o,g^{-1}z)\), with \(q_u\) now denoting the averaged row. This is well defined and smooth by the homogeneous quotient and finite-dimensional action. The same first-variable Casimir argument as in Q2 gives support in \(\mathcal V_{C_0N}\otimes\mathcal V_{C_0N}\). The operator agrees with \(K_u\) on \(V\), commutes with the Casimir and preserves the integral by transitivity.

In particular \(2Q_u-K_uJ_N\) is a nonnegative bistochastic kernel and thus an \(L^2\) contraction. On \(V^\perp\) this gives
\[
          \|Q_u|_{V^\perp}\|
             \le\tfrac12(1+e^{-u\lambda'}) < e^{-u\Lambda}
                          \qquad (s\le u\le u_0).               \tag{QS8}
\]
The strict inequality holds after one final decrease of \(u_0\), since the difference vanishes at zero with derivative \(\lambda'/2-\Lambda>0\). The constants for (QS3) remain valid after this decrease. The correction is needed for the low moments. The surviving half of the positive heat average gives the complementary norm margin even though the correction has no small unweighted operator norm estimate.

For \(u\ge u_0\) one can use a fixed finite spectral truncation of \(K_u\). The full density has lower bound \(\min K_{u_0}>0\) by the semigroup law. The spectral tail tends uniformly to zero for \(u\ge u_0\) by the same transitive diagonal bound as in Section 1. A fixed truncation beyond \(D\) is therefore strictly positive, has the required moments and satisfies the strict complement bound. For all small \(s\) its spectral support fits in \(\mathcal V_{C_0 N}\) as well. The two ranges need no common choice of a correcting function or any regularity of that choice in \(u\).

## 3. Positive cubature and the site count

This step applies to either kernel construction. Write \(B_*=C_0 N\) for Q2+, or \(B_*=B+D\) in Q2. By finite-dimensional convexity applied to the evaluation map of a real basis of \(\mathcal V_{2B_*}\), there are nodes \(y_i\) and positive weights \(\omega_i\) summing to one, integrating that entire space exactly, with at most \(1+\dim\mathcal V_{2B_*}\) nodes. Zero weights can be omitted. The number is \(O(B_*^e)\) by the fixed compact-manifold Weyl bound. Crucially, the polynomial product rule (QS2) places **all** inner products needed for \(\mathcal V_{B_*}\) in that same cubature space. There is no squaring of the dimension in this node count.

Evaluation \(E:\mathcal V_{B_*}\to\ell^2(\omega)\) is isometric. In a real orthonormal frequency basis the matrix \(C_u=E Q_u E^*\) has entries \(\omega_j Q_u(y_i,y_j)\). It fixes 1, as does its weighted adjoint, and both matrices have strictly positive entries. Since \(E^*E=I\),
\[
            P_{2u}=C_u C_u^*=E Q_u Q_u^*E^* .
\]
This is reversible, positive semidefinite and stochastic with the prescribed weights. On \(EV\) it acts as the heat at \(2u\) since \(V\) reduces \(Q_u\) and the restriction is the exact self-adjoint heat. On \(E(\mathcal V_{B_*}\ominus V)\) its norm is strictly below \(e^{-2u\Lambda}\) by (QS8) or the Q2 margin. The remaining evaluation complement is killed. All undesired modes inside \(EV\) already have their exact smaller multipliers. This proves the entire cutoff.

Starting at the unit, after at most \(j\le q\) observed factors the smooth vector belongs to \(\mathcal V_{j\sqrt\Lambda}\) by (QS2). Heat gaps preserve that space, and evaluating a product is the product of its evaluations. Thus every measured word through \(q\), with all nonempty compositions of the prescribed steps, agrees by induction followed by cubature of the final integral. The same nodes and weights work for all \(u\ge s\). The count for \(B_*=C_0N=O(t^{-1/2})\) is (QS1), proving Q2+. Placing the finitely many nodes consecutively on a line of any given spacing gives a jump cap uniform over this one ray. The cap can increase when a different ray with a smaller initial time is chosen. \(\square\)

## 4. Audit of the propagated lower bound Q3

The propagation hypothesis in (Q6) is essential to the estimate. In particular a compression of multiplication between propagated pairs does not give the conditional covariance on the first line of the proof. With (Q6) in force, for complex \(h\) use absolute squares on its side of conditional Cauchy–Schwarz. Integrating the two conditional variances gives \(1-a_i^2\) and \(\|h\|_2^2-\|K_t h\|_2^2\) by stationarity, isometry and intertwining. Their square-root product is at most \(2\sqrt{\lambda_i}t\|\nabla h\|_2\). Replacing \(a_i g_i\) by \(g_i\) costs at most \(\lambda_i t\|h\|_2\) in \(L^1\). This bound uses only \(\|g_i\|_2=1\).

The exponential family \(h_\sigma=\exp(i\sigma \xi\cdot F)\) belongs to the closed letter-invariant space by uniform polynomial approximation, including all first derivatives in \(\sigma\) needed in \(L^2\). Differentiating the product in (Q8) gives the sum over \(i\) of the just estimated differences, each multiplied by \(i\xi_i e^{-i\sigma\xi\cdot G}\). Since \(\|\nabla h_\sigma\|_2\le C\sigma|\xi|\), integration gives \(Ct(|\xi|+|\xi|^2)\). Boundedness of the particular \(g_i\)'s suffices for differentiation. The resulting estimate is independent of all their supremum norms.

For \(T=c(\beta)/\sqrt t\), choose \(c(\beta)\) small first and \(t\) small afterwards. A cover of \(G(B)\) at radius \(1/(4T)\) gives a partition independent of \(\xi\). The phase test has norm at most one and a pointwise error at most \(1/4\) on \(B\). Its pairing with \(UK_t h_1\) has modulus at least \(3\pi(B)/4-\beta/4\ge\beta/2\). Thus the orthogonal projection \(Q_B\) used in Q3 has rank at most the covering number and captures at least \(\beta^2/4\) in squared norm for every frequency in the averaging ball.

For the smooth-side average, a compact immersed manifold admits finitely many patches on each of which a \(d\)-coordinate projection of \(F\) is a chart with uniformly bounded volume density on the smaller patch. Summing the chart bounds gives \(O(r^d)\) for preimages of any ambient ball of radius \(r\le1\), including balls around multiple sheets. Dyadic integration of the Fourier transform of the smooth frequency cutoff therefore bounds both Schur integrals by \(C T^{-d}\). The averaged operator is positive, and its compression to the relevant subspace has at most the same norm. The trace against \(Q_B\) after \(UK_t\) cannot exceed \(C T^{-d}\operatorname{rank} Q_B\). This proves the covering and cardinality lower bounds with constants depending only on \(\beta\) and the smooth source.

If the full positive-gap record gives an invariant reached space after propagation, its orthogonal complement is invariant for the self-adjoint heat too. The vanishing of the complementary projection after heat gives vanishing before heat by injectivity. This proves the required letter invariance on the smooth side. In the finite-order applications the propagation on all inputs requires the density conditions on the pair or triple spaces stated in Q3. An arbitrary finite \(q\) in Q2+ supplies no such assertion.

## 5. Audit of the effective rank bound Q4

**The hidden pair discrepancy.** Four records at arbitrary positive integer waits of the *one given step* suffice for the pair isometry \(U\). In particular \(U^*g_i g_j=h_{ij}=f_i f_j\), \(P(g_i g_j)=U K_t h_{ij}\), and \(P U=U K_t\) on the pair space. Thus \(r_{ij}=g_i g_j-U h_{ij}\) lies in the kernel of \(P\) and is orthogonal to the reached image. The fourth increment identity of [DZ](review_dimension.md) takes the form
\[
  0\le\mathbb E(g_i(Y)-g_i(X))^4
       = D_i(t)+(2-8e^{-\lambda_i t})\|r_{ii}\|_2^2,
        \qquad 0\le D_i(t)\le3t^2\|L(f_i^2)\|_2^2 ,
\]
where \(D_i(t)\) is the smooth fourth increment and \(X,Y\) are consecutive stationary states. The negative coefficient is separated from zero at all sufficiently small \(t\). Thus \(\|r_{ii}\|_2=O(t)\). The two expressions \(\|r_{ij}\|_2^2\) and \(\langle r_{ii},r_{jj}\rangle\) both equal \(\mathbb E g_i^2g_j^2-\int f_i^2 f_j^2\) by orthogonality. Cauchy–Schwarz now proves (Q10), including off-diagonal terms. All constants are determined by the smooth tuple.

**Why the longer power works.** For \(\tau=\ell t\), the matrix in Q4 is the conditional second moment of the increment divided by \(2\tau\), before subtracting its conditional mean. It is positive semidefinite. The exact formula follows by expanding the increment product, using \(P^\ell g_i=a_i g_i\) and \(P^\ell(g_i g_j)=U K_\tau h_{ij}\). In the smooth term
\[
 K_\tau h_{ij}+(1-a_i-a_j)h_{ij}
     =\tau((\lambda_i+\lambda_j)h_{ij}-Lh_{ij})+O_{L^2}(\tau^2)
     =2\tau\Gamma_{ij}+O_{L^2}(\tau^2).
\]
The pair space is a direct sum of spectral subspaces and contains \(L h_{ij}\) by smoothness. Hence \(U\Gamma_{ij}\) is defined. The remaining term is \(O_{L^2}(1/\ell)\) by (Q10) and has zero mean. After the prescribed linear combinations with \(B\), this proves both estimates in (Q11). It is important that \(\ell\) be chosen large but fixed, and only then \(t\) taken small. The same four records supply (DZ4) at time \(\tau\) by using waits \(\ell,2\ell\). Thus \(\mathbb E|B\Delta G|^4\le C\tau^2\) with no bound on the largest label required. The integrated norm of the conditional mean of \(B\Delta G\) is \(O(\tau)\) by the eigenprobe equations and unit norms.

**Extracting \(k\) usable directions.** The condition is \(\mu>\sqrt{k-1}\,M\). For sufficiently large fixed \(\ell\) and small \(t\), (Q11) gives
\[
        (h-k+1)\mathbb E\gamma_k
           \ge \mu-\sqrt{k-1}\,M-O(\tau+1/\ell)>c .
\]
The case \(k=1\) is included. Since \(\gamma_k\le\|C_B\|_{\rm HS}\), the uniform second moment and this mean lower bound force a positive mass where \(\gamma_k\) exceeds a fixed positive threshold. The two further exclusions in Q4 cost arbitrarily small fixed mass by Markov's inequality. At each remaining site, the sum of principal \(k\)-minors is the \(k\)-th elementary symmetric function of the nonnegative eigenvalues. At least one such minor has a uniform positive lower bound. The simultaneous norm bound gives a lower bound on that minor's smallest eigenvalue. A single coordinate projection works on a set of positive mass by finite pigeonholing. It can depend on the individual comparison. The conditional inequality
\[
    \mathbb E(|V|\mid X)\ \ge\
     \frac{\mathbb E(|V|^2\mid X)^{3/2}}
          {\mathbb E(|V|^4\mid X)^{1/2}}
\]
then proves (Q12) for every unit direction of the selected increments, including directions chosen according to the starting state.

**The convex test.** With \(N\) distinct projected values in the chosen good subset, the objective restricted to \(\sum b_i=0\) dominates \(\max_i b_i\), since the slope ball has barycenter zero. It is therefore coercive. Distinct values ensure that ties have zero Lebesgue measure. At a minimizer the gradient lies in the span of the constant vector and has sum zero, hence every maximizing cell has normalized volume \(1/N\). The dual function is a supremum of affine functions of slopes of norm at most one. At each selected value \(y_i\) the maximum there is \(-b_i\), and every slope in its cell is a subgradient. The cell has diameter at least \(N^{-1/k}\), by containment in a ball of that diameter about any of its points. This also covers a single value.

The midpoint of two subgradients that far apart gives the lower bound on the convexity remainder by half the absolute inner product with their difference. Subgradients elsewhere need only have norm at most one and preserve the nonnegative remainder. Thus (Q12) gives an expected remainder at least \(c\eta N^{-1/k}\sqrt\tau\) on the selected set of mass at least \(\eta\). By stationarity the expected change of the convex function is zero, so the remainder is at most the integrated conditional drift norm \(C\tau\). This yields \(N\ge c'\tau^{-k/2}\). The loss from replacing \(\tau\) by \(t\) is a fixed factor, and the projection cannot increase the number of distinct labels. This proves Q4.

For a round unit sphere \(S^2\) with normalized coordinates the gradient Gram is \(3(I-xx^{\mathsf T})\). The two-factor product gives \(\mu=12\), \(M^2=36\), hence \(\kappa=4\). The strict inequality \(\kappa>3\) persists under small perturbations whenever the indicated triples remain in the observed band. Orthogonal changes within an isolated triple do not affect these trace and norm expressions. In the example of Q1 the two listed eigenvalue tables each have trace 20 and squared norm 8, so the identity choice in Q4 gives \(k=50\), consistently below the smaller orbit dimension.

## 6. Single-time bounds and a varying family of comparisons

All estimates in Q3 and Q4 apply separately at the specified \(t\). The label vectors, laws, jumps, operators and selected good coordinates can vary with \(t\). Q3 gives a lower bound for every fixed positive mass fraction under its propagated identity. Q4 gives the exponent \(k/2\) for sets whose mass is sufficiently close to one under the weaker four-observation hypothesis. The four-observation proof uses positive integer powers at that one \(t\), not the existence of a second independently chosen time.

In particular fix any countable common law and let \(t\) run through a sequence decreasing to zero. Choose one finite set of sufficiently large mass. At each time the number of different labels on it is at most its fixed cardinality, even if those labels change without a common supremum norm. This contradicts Q4 already at \(k=1\), or [DZ](review_dimension.md) with only two gap triples. The same obstruction holds if a uniformly bounded number of atoms, possibly different at each time, carry that much mass. When the stationary laws vary and do not satisfy such a concentration bound, these results impose growth of the number of required sites. Q2+ realizes this situation with one finite model for each positive lower time threshold. No argument here requires a limiting change in the elementary spacing.
