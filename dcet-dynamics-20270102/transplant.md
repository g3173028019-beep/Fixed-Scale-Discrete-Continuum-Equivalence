# A cyclic heat law with two incompatible Riemannian geometries

**Theorem T.** There exist two closed connected real analytic unweighted Riemannian manifolds, nonisometric even after the observations are forgotten, with the **same stationary word probabilities at every schedule of positive heat gaps** for a single real analytic binary likelihood. On each manifold the closed word span at any one positive tick is the entire \(L^2\) space. The manifolds have dimension seven. The observation-generated gradient algebra has rank five, and the unique unital unitary between the two word representations is neither positive nor multiplicative.

In particular cyclicity cannot replace local injectivity in [HI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/canonical-base.md). There is no smooth heat realization of this law with locally injective continuous readout, in any dimension. Indeed HI would make both realizations submersions onto its canonical base. All words would then be pulled back from that base, so cyclicity would force both submersions to have single-point fibers. For a positive-dimensional fiber or a nontrivial finite cover, a smooth function supported in one small submersion box gives a function outside the pullback space. Thus the two manifolds would be isometric.

The mechanism uses the sign of the transition between consecutive even harmonic degrees. There is no invisible summand to remove.

**Theorem TD (exact two-base classification, §§9–11).** Every closed connected unweighted smooth heat realization of this law with a continuous likelihood, in any dimension, admits a unique Riemannian submersion with minimal fibers onto **exactly one** of the two marked models. Conversely each such submersion with the mark pulled back gives the law. In particular the two examples exhaust the minimum-volume realizations in minimum dimension and exhaust all cyclic smooth realizations. The rigidity step uses a pointwise matrix inequality for a projective action, with equality forced by the word norm. The proof does not require the competitor to be cyclic. Section 12 gives \(2^r\) alternatives in dimension \(7r\) with one binary likelihood.

## 1. A differential intertwiner

Use the round projective plane \(Y=\mathbb {RP}^2\), represented by antipodal pairs of unit vectors \(z\in\mathbb R^3\). On the space of traceless real symmetric \(3\times3\) matrices take a trace-orthonormal basis \(S_1,\ldots,S_5\). Write
\[
 q_S(z)=z^\top S z,\qquad
 Y_S(z)=Sz-q_S(z)z,\qquad
 D_S=Y_S+\tfrac12\operatorname{div}Y_S
       =\tfrac14[\Delta_Y,M_{q_S}].
\]
Here and below \(\Delta=\operatorname{div}\nabla\) is nonpositive. Indeed \(\nabla q_S=2Y_S,\ \Delta_Y q_S=-6q_S\). On the space of spherical harmonics of degree \(2j\), let \(U\) act by \((-1)^j\). These spaces constitute \(L^2(Y)\). Multiplication by a quadratic sends degree \(l\) only to \(l-2,l,l+2\), by the harmonic decomposition of polynomials and orthogonality. The commutator removes the degree \(l\) term. It follows that
\[
 U1=1,\quad U^*=U=U^{-1},\quad
 U\Delta_Y=\Delta_Y U,\qquad UD_S=-D_SU.                     \tag{T1}
\]
The identities on smooth functions follow by convergence of the harmonic expansions in all Sobolev norms. The unitary \(U\) is not positive since it sends \((v\cdot z)^2\) for a unit vector \(v\) to \(2/3-(v\cdot z)^2\). In particular it cannot preserve squares.

Let \(X\) be a closed connected five-manifold with a divergence-free orthonormal frame \(X_a\). A particular analytic torus will be chosen below. On \(X\times Y\) set
\[
 g_\pm^{-1}=g_X^{-1}+g_Y^{-1}
       \ \pm\epsilon\sum_{a=1}^5
           (X_a\otimes Y_{S_a}+Y_{S_a}\otimes X_a),
 \qquad 0<\epsilon<\sqrt{2}.                                 \tag{T2}
\]
For \(w\perp z\), \(\sum_a(w^\top S_a z)^2=|w|^2/2\), since the trace-free symmetric part of \(wz^\top\) has this squared norm. The vertical Schur complement of the cometric is \((1-\epsilon^2/2)g_Y^{-1}\). Thus both metrics are positive definite, their normalized volumes are the ordinary product probability volume and
\[
 \Delta_\pm=\Delta_X+\Delta_Y
               \ \pm 2\epsilon\sum_a X_aD_{S_a}.                \tag{T3}
\]
In particular these are unweighted Laplace–Beltrami operators. With \(U\) acting on the second factor, (T1) gives \(U\Delta_+=\Delta_-U\). Smooth functions are operator cores, so the entire heat semigroups intertwine. Every multiplication from \(X\) commutes with \(U\), which also fixes the constant. This proves equality of all stationary words with any common observation on \(X\).

## 2. Recovering all horizontal multipliers from a scalar

Use \(X=(\mathbb R/2\pi\mathbb Z)^5\) with \(g_X=\sum_i l_i^2\,dx_i^2\), with \(l_i^2\) distinct positive integers. Take
\[
 b(x)=\sum_i c_i f(x_i),\qquad
 f(u)=\cos u+\delta\sin u(1-\cos u),
\]
where \(c_i\) are the square roots of distinct primes and \(\delta>0\) is sufficiently small. A positive affine rescaling of \(b\) into \((0,1)\) gives the probability of the first letter of a binary alphabet. The second probability is its complement. The function \(f\) has just two critical points, a maximum at \(0\) with \(f''(0)=-1\), \(f'''(0)=3\delta\), and a minimum. This follows by persistence of the two simple critical points and a uniform derivative bound outside their neighborhoods.

For functions on \(X\), the gradient pairing for either metric is the one on \(X\). Put \(b_0=b,\ b_{j+1}=\Gamma(b,b_j)\), where \(\Gamma(v,w)=\langle\nabla v,\nabla w\rangle\). These functions separate every pair of base points. In fact they are the derivatives at zero of \(b(\Phi_t(x))\), with \(\Phi_t\) the gradient ascent flow of \(b\) on \(X\). The signal is analytic for finite real \(t\), so equality of all derivatives gives equality for all \(t\). Its limit at \(+\infty\) determines the subset of coordinates stuck at the minimum by rational linear independence of the \(c_i\) (or by the independent sign changes of the square roots). All other coordinates approach \(0\).

Near \(0\) the scalar field \(f'(u)\partial_u\) is analytically linearized by
\[
 r(u)=u\exp\!\int_0^u\left(-1/f'(s)-1/s\right)ds .
\]
Indeed \(f'r'=-r\). With \(a=f'''(0)\), one has \(u=r-(a/2)r^2+O(r^3)\) and
\[
                 f(u)=1-r^2/2+(2a/3)r^3+O(r^4).
\]
At late times in coordinate \(i\), \(r=C_i\exp(-c_it/l_i^2)\). The positive integer multiples of the rates \(c_i/l_i^2\) from different coordinates are disjoint. Uniqueness of the convergent exponential expansion follows by taking the slowest unequal term, since the exponents are locally finite. The cubic coefficient therefore recovers every real \(C_i\), including zero. Uniqueness of the flow recovers \(x\).

The closed word span \(\mathcal H\) at any one tick reduces both its heat operator and its real mark multipliers. It reduces the generator by spectral calculus. On smooth functions the identity
\[
                 [M_v,[\Delta,M_w]]=-2M_{\Gamma(v,w)}
\]
shows recursively that every \(M_{b_j}\) preserves \(\mathcal H\). For the domain argument, smooth vectors in \(\mathcal H\) are dense by heat smoothing, and each intermediate smooth vector remains in \(\mathcal H\). By Stone–Weierstrass every continuous base multiplier preserves \(\mathcal H\). This also proves the asserted gradient rank. If the maximum rank of the algebra were less than five, an independent tuple of maximal rank would give a submersion box on which every algebra function was constant along the positive-dimensional coordinate plaques, contradicting separation.

## 3. Full word reach

Suppose a smooth function \(v(z)\) belongs to \(\mathcal H\). For every smooth \(h(x)\), subtracting \((\Delta_Xh)v+h\Delta_\pm v\) from \(\Delta_\pm(hv)\) reaches
\[
                     \pm 2\epsilon\sum_a (X_a h)D_{S_a}v .
\]
Choose a finite family of \(h\)'s spanning every cotangent space by their differentials, for example sines and cosines of all the base angles. The resulting system has a smooth left inverse, so each \(D_{S_a}v\) is reached individually. Starting from constants, this reaches all the even harmonics. Indeed the degree \(l+2\) part of \(D_Sv_l\) is a nonzero fixed multiple of the corresponding part of \(q_Sv_l\), and the degree \(l-2\) part is already reached. The upper parts span degree \(l+2\), since every homogeneous polynomial of that degree is a sum of quadratics times degree \(l\) polynomials, and factors divisible by \(|z|^2\) do not contribute to the top harmonic. Multiplication by base functions and Hilbert closure give \(\mathcal H=L^2(X\times Y)\).

Thus \(U\) is the unique unital word intertwiner. The intrinsic Hilbert heat spectrum has the full seven-dimensional Weyl asymptotic. This contrasts with the rank-five algebra computed from multiplication and gradient pairings. In particular an intertwiner on **vectors** cannot in general be differentiated into a rule recovering their multiplication operators. For basic \(h\), the nonbasic part of \(\Delta_\pm h\) is a linear combination of \(q_{S_a}\) with base coefficients, so the failure is already visible at the first application of the Laplacian to basic coordinates.

## 4. Breaking the isometry after all marks are erased

Constant \(X_a\) on a flat torus would allow inversion of the torus to exchange the two metrics. Instead use \(X_a=\sum_i R_{ia}(x)l_i^{-1}\partial_{x_i}\), with
\[
 \begin{split}
 R(x)&=\operatorname{diag}(\operatorname{Rot}(\alpha),
                          \operatorname{Rot}(\beta),1),\\
 \alpha&=\kappa\sum_{j=3}^5 w(x_j),\qquad
 \beta=\kappa\sum_{j=1}^2 w(x_j),\\
 w(u)&=\cos u+\cos(2u+\pi/4),\qquad \kappa=1/20 .
 \end{split}                                                     \tag{T4}
\]
Here \(\operatorname{Rot}\) is planar rotation. Each row is independent of its own coordinate, giving the required divergence-free orthonormal frame. For all sufficiently small \(\epsilon>0\), the two metrics (T2) are nonisometric.

We give details of the first-variation argument. Suppose smooth families of metrics \(g_0+t h_i+O(t^2)\) on the same compact manifold are isometric along a sequence \(t\downarrow0\). Then for some \(g_0\)-isometry \(A\) one has
\[
                        h_1-A^*h_2=\mathcal L_Vg_0                \tag{T5}
\]
for a vector field \(V\). To see this, the isometries and their inverses have uniformly bounded first derivatives. In local charts the identity
\[
 \partial_i\partial_j F^k
  =\Gamma^a_{ij}(g_1(t))\partial_a F^k
    -\Gamma^k_{bc}(g_2(t))(F)\partial_iF^b\partial_j F^c
\]
gives compactness in every derivative, after first passing to a uniformly convergent subsequence. The limit is a \(g_0\)-isometry. Choose \(A_t\) in the compact \(g_0\)-isometry group minimizing the integrated squared \(g_0\)-distance to \(F_t\). Then \(A_t\) has the same limit \(A\). Write \(A_t^{-1}F_t=\exp_{g_0}(W_t)\) pointwise. The minimizing condition gives \(W_t\) orthogonal in \(L^2\) to each Killing field, by varying \(A_t\) on the right. With \(r_t=\|W_t\|_{C^1}\), the same chart equation, now subtracting the equation for the identity, gives \(\|W_t\|_{C^2}\le C(r_t+t)\). If \(r_t/t\) were unbounded along a subsequence, division by \(r_t\) and \(C^1\) compactness would give a nonzero Killing field orthogonal to all Killing fields. Here the limiting field is smooth by the differentiated chart equation, or the Killing equation. Consequently \(r_t=O(t)\). Passing to the \(C^1\) limit of \(W_t/t\) along a subsequence gives (T5).

The product \(g_0=g_X+g_Y\) has Ricci eigenspaces exactly its two tangent factors. Thus \(A\) is a product of a torus isometry \(x_i\mapsto\sigma_i x_i+b_i\) and a projective isometry induced by \(B\in O(3)\). To see the asserted diagonal form, an orthogonal lattice automorphism must preserve the shortest rectangular axis, then its orthogonal lattice complement, and induct on the distinct lengths.

The derivatives \(h_1=-h_2\) in (T2) are pure mixed tensors. Their mixed entries in the parallel base frame, up to a common nonzero factor, are \(\sum_a R_{ia}(x)\,dq_{S_a}(z)\). If \(\mathcal L_V g_0\) is pure mixed, its base component comes from a vector field that is parallel on the torus for each fixed \(z\), and its fiber component comes from a Killing field on \(Y\) for each fixed \(x\). This follows by setting each diagonal block of the Lie derivative to zero. In the mixed block, the fiber derivative of a parallel base field is independent of \(x\), while the base derivative of a fiber Killing field is orthogonal on \(Y\) to every gradient by integration by parts. Hence (T5), projected onto the \(dq_{S_a}\)'s with the base average subtracted, requires
\[
 R(x)-\bar R
     =-\operatorname{diag}(\sigma_i)
           \big(R(\sigma x+b)-\bar R\big)\rho(B).                \tag{T6}
\]
Here \(\rho(B)\) is the orthogonal action on the trace-free quadratic coefficients, with the convention of right multiplication of rows.

The squared norm of row one on the left is
\(1+|m|^2-2|m|\cos(\alpha-\arg m)\), where \(m\) is the average of \(e^{i\alpha}\). The same formula with \(\beta\) holds for row three. Both averages are nonzero by the small angle range. Equality of row norms under \(\sigma x+b\) forces each of the transformed angles to equal the original angle or its negative plus a constant. This follows by the cosine difference formula and analyticity on the connected torus. In any coordinate entering that angle, the first harmonic of \(w\) forces \(b_i=0\) for the positive choice and \(b_i=\pi\) for the negative choice, modulo \(2\pi\). The second harmonic excludes the negative choice and excludes \(\sigma_i=-1\) for the positive choice, since \(2(\pi/4)\) is neither \(0\) nor \(\pi\) modulo \(2\pi\). Together rows one and three give \(\sigma x+b=x\).

The rows of \(R(x)-\bar R\) span at least the first four coordinate directions as \(x\) varies. Thus (T6) would give a \((-1)\)-eigenspace of dimension at least four for \(\rho(B)\). Replacing \(B\) by \(-B\) if needed, it is a spatial rotation through an angle \(\theta\). The action on trace-free quadratics has eigenvalues \(1,e^{\pm i\theta},e^{\pm2i\theta}\), so the multiplicity of \(-1\) is at most two. This contradiction proves the unmarked nonisometry and completes Theorem T. \(\square\)

## 5. Differentiation within the positive cone

The extra information in a smooth observation is available even before taking signed spans. This fact applies on every closed smooth manifold.

**Lemma TP.** Form the uniform closed cone \(\mathcal K\) of finite positive sums of words on \(1\), using arbitrary positive heat times and continuous nonnegative functions of the measured tuple. If the measured tuple is smooth, \(\mathcal K\) is invariant under multiplication by every nonnegative continuous function of finitely many members of its gradient algebra.

**Proof.** Suppose \(b\) is a smooth scalar such that nonnegative continuous functions of \(b\) act on \(\mathcal K\). For \(h>0\) and \(v\in\mathcal K\), apply the heat operator \(P_h\) to \(v\), weighting its kernel at \((p,q)\) by
\[
                \frac{1\pm\cos((b(q)-b(p))/\sqrt h)}{2}.
\]
The resulting functions belong to the cone. Indeed the weight on the compact square of \(b\)-values can be uniformly approximated by positive sums of separated nonnegative functions, using product partitions of unity. As \(h\downarrow0\) these functions converge uniformly to \(v(1\pm e^{-\Gamma(b,b)})/2\). One direct proof conjugates the generator \(h\Delta\) by \(e^{ib/\sqrt h}\), obtaining
\[
       h\Delta+i\sqrt h\,(2\nabla b+\Delta b)-\Gamma(b,b),
\]
where \(\nabla b\) acts by differentiation and \(\Delta b\) by multiplication. The conjugated heat evolution is a contraction in complex uniform norm. Duhamel comparison on the time interval \([0,1]\) against \(e^{-s\Gamma(b,b)}v\) has error \(O(\sqrt h)\) for smooth \(v\), then use uniform approximation for continuous \(v\).

Consequently the multipliers \(p=(1+e^{-\Gamma(b,b)})/2\) and \(1-p\) preserve the cone. Bernstein approximation with nonnegative coefficients now gives all nonnegative continuous functions of \(\Gamma(b,b)\), since \(p\) determines this bounded scalar. Joint nonnegative functions of already available coordinates follow by the same product partitions of unity, using a nonnegative continuous extension from the compact image if necessary. Polarization and induction finish the proof. \(\square\)

For Theorem T, every smooth nonnegative base multiplier therefore preserves \(\mathcal K\), by separation in §2 and uniform approximation of square roots. The use of arbitrary positive heat times makes no difference in the weak closure of the normalized cone based on the positive rational times of [HR](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md).

## 6. No atom, but a singular return at the adjacent integer

**Theorem TC.** For the binary example of Theorem T, not even the initial integer test on the leading return coefficient in HR can pass. Every fixed positive entrance curve \(c_t\) satisfies
\[
                    t^{7/2}\|c_t\|_2^2\longrightarrow0 .
\]
Some such curve satisfies \(t^3\|c_t\|_2^2\longrightarrow+\infty\). In particular no point of the seven-dimensional space is accessible against the other realization, although the signed word span is full.

**Absence of atoms.** Every entrance curve is the heat of a weak limit \(\sigma\) of normalized positive word densities, by compactness of probabilities. Passing to a subsequence on the other realization supplies a probability \(\tau\) with
\[
                      \int \varphi\,d\tau=\int U\varphi\,d\sigma
\]
for every smooth \(\varphi\). This uses (T1)–(T3) and smoothness of \(U\varphi\). In fact any two measures related this way have atomless vertical marginals. For a unit vector \(v\), take the even Legendre harmonics \(\varphi_j(z)=P_{2j}(v\cdot z)\), normalized to equal one at \(v\). They have modulus at most one and vanish in the limit off the projective point \([v]\). For example use the harmonic polynomial given by averaging \((v\cdot z+i w\cdot z)^{2j}\) over unit \(w\perp v\). Each integrand is harmonic because \(v+iw\) is null, and away from \([v]\) its modulus tends to zero for almost every \(w\). Since \(U\varphi_j=(-1)^j\varphi_j\), the limiting two atomic masses must both vanish. Applying the ordinary short-time heat diagonal bound and dominated convergence against \(\sigma\otimes\sigma\) gives \(t^{7/2}\|P_t\sigma\|_2^2\to0\). The same argument excludes even the generalized accessibility of [HP](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/positive-tests.md), as equality of all positive-time smoothings implies the measure identity by letting the time decrease to zero.

**Transport of positive functions.** For any smooth \(u(x)\), multiplication by \(e^{\pm u/h}\) and by nonnegative functions of \(|\nabla_Xu|^2\) preserves \(\mathcal K\), by Lemma TP. So does
\[
         e^{-u/h}\exp\big(t(h\Delta_\pm-h^{-1}|\nabla_Xu|^2)\big)e^{u/h}.
\]
For each fixed \(h>0\) this follows by heat and multiplication splitting for a bounded smooth potential, or directly by the product formula. The conjugated generator is \(h\Delta_\pm+2\nabla_{g_\pm}u+\Delta_\pm u\). Letting \(h\downarrow0\) gives the flow of \(2\nabla_{g_\pm}u\) acting by pullback with the square root of the volume Jacobian. Indeed on each fixed time interval the uniform semigroup norm is bounded by \(\exp(t\|\Delta_\pm u\|_\infty)\) by the maximum principle. Comparison against the smooth transport solution by Duhamel gives error \(O(h)\) for smooth input. After a time rescaling and use of either sign of \(u\), the cone is invariant under the half-density lifts of all the base gradient flows with vector fields
\[
      \nabla_{g_\pm}u=\nabla_Xu\ \pm\epsilon\sum_a(X_a u)Y_{S_a}.
                                                                    \tag{T7}
\]

Fix \(x_0\) and a trace-free symmetric \(S=\sum s_a S_a\). Follow the base curve starting there with velocity \(\sum s_a X_a\), for any fixed finite duration. It can be followed exactly by finitely many successive base gradient flows. For nonzero \(S\), divide the curve into embedded short arcs, each slightly extended. Along each arc prescribe the function as the integral of squared speed in time and make it constant on normal slices in a tubular chart, then extend with a cutoff. Its gradient has exactly the prescribed velocity there. The lifted trajectory (T7) acts on the fiber by \(z\mapsto Az/|Az|\), with \(A=\exp(\pm\epsilon t S)\), since \(Y_S\) is the infinitesimal projective action. The fiber Jacobian is \(|\det A|\,|Az|^{-3}\), by polar coordinates, and the determinant of the full derivative is the product of base and fiber determinants by triangularity. Apply the composed half-density pullback to the constant, then multiply by base bumps shrinking at \(x_0\) and normalize. The weak positive closure contains
\[
       \delta_{x_0}\otimes \nu_A,\qquad
       d\nu_A=\frac{|Az|^{-3/2}\,d\mu_Y(z)}
                        {\int |Az|^{-3/2}\,d\mu_Y(z)}
                                                                    \tag{T8}
\]
for every positive definite symmetric \(A\). Scalar multiples cancel and every determinant-one such matrix is an exponential of a trace-free symmetric matrix.

**The adjacent integer.** First take \(A=\operatorname{diag}(1,s,sb)\) in (T8) with \(0<b\le1\) fixed and \(s\downarrow0\). Write \(z=(r,\sqrt{1-r^2}\cos\theta,\sqrt{1-r^2}\sin\theta)\), so the spherical measure is a constant times \(dr\,d\theta\). With \(r=sv\), the rescaled integral, after removing \(s^{-1/2}\), converges to the equatorial integral weighted by
\[
       \int_{\mathbb R}(v^2+\cos^2\theta+b^2\sin^2\theta)^{-3/4}\,dv
            = C(\cos^2\theta+b^2\sin^2\theta)^{-1/4}.
\]
Dominated convergence follows from a constant bound depending on \(b\) for \(|v|\le1\) and the integrable \(|v|^{-3/2}\) tail. Now send \(b\downarrow0\). The normalizing integral converges and the resulting probability has density proportional to \(|\cos\theta|^{-1/2}\) on the projective line at \(x_0\). It belongs to the weak positive closure by a diagonal sequence.

Put \(r=\sqrt t\). On that smooth curve, parameter separations at most \(r\) give ambient separations \(O(r)\). The small-time local heat kernel at time \(2t\) is bounded below there by \(c t^{-7/2}\). On one side of the singularity, at parameter distance \(u\in[2r,u_0]\) with small fixed \(u_0\), the product mass for a pair at distance at most \(r\) contributes at least \(c r\,du/u\). Hence for this \(\sigma\),
\[
                 \|P_t\sigma\|_2^2
                         \ge c' t^{-3}\log(1/t).
\]
This proves TC. In particular the seven-dimensional signed heat representation and the positive return test fail to agree even on the existence of an integer exponent with a finite positive maximum. \(\square\)

## 7. The exact cone and its sharp logarithm

The failed integer test admits a replacement. Its maximizers will be incident point-line pairs, with a duality interchanging their roles.

Let \(\mathcal E\) be the weak closure of the measures (T8). The full weak closure of normalized positive word densities is exactly
\[
             \left\{\int_{\mathcal E}\omega\,d\pi(\omega):
                       \pi\text{ a probability on }\mathcal E\right\}.
                                                                    \tag{T9}
\]
Indeed one inclusion follows from (T8), compactness and convexity. For the reverse inclusion use
\[
 \sum_a D_{S_a}^2=\tfrac12\Delta_Y-\tfrac32,\qquad
 \Delta_\pm=\sum_a(X_a\pm\epsilon D_{S_a})^2+
                   (1-\epsilon^2/2)\Delta_Y+\tfrac32\epsilon^2 .
\]
For the first identity the principal symbol was computed in §1, the self-adjoint remainder has order zero and is rotation invariant, and its value on constants follows by integration from \(\sum_a|D_{S_a}1|^2=3/2\). For the second use \(\sum_a X_a^2=\Delta_X\).

The cone of finite positive measures obtained by scaling (T9) contains product volume and is preserved by every base weight. It is preserved by half-density pullback under any of the flows \(X_a\pm\epsilon D_{S_a}\), and under fiber rotations. Indeed on (T8) these act by changing the base point, right multiplying \(A\) by an invertible matrix and rescaling the total mass. Polar decomposition removes the left orthogonal factor. For measures the pullback is defined by continuous duality from its action on smooth densities. The cone is weakly closed. Gaussian averaging of each flow gives the heat of its square. Write \(\Delta_Y\) as the sum of the squares of the three unit coordinate rotation generators, by their principal symbols and zero divergence. Splitting the displayed sum of squares now gives preservation under heat on smooth densities. To justify convergence, remove the scalar term and use that all individual groups are unitary on \(L^2\). The Gaussian averages are contractions. Taylor expansion on smooth input gives one-step splitting error \(O(h^2)\) in \(L^2\), uniformly along each bounded interval of the smooth full heat trajectory, by the uniform bounds on its derivatives through order four. Telescoping proves convergence. Base weights in ordinary words can first be approximated uniformly by smooth nonnegative base weights. This proves (T9).

Here is the complete list of vertical measures in \(\mathcal E\), up to rotations. Normalize the singular values to \(1,a,b\), \(1\ge a\ge b>0\).

* For a limit \(a>0\), use \(\nu_{\operatorname{diag}(1,a,b)}\), allowing \(b=0\). The singularity when \(b=0\) is of order \(r^{-3/2}\) at a single projective point, integrable in dimension two.
* For \(a\to0,\ b/a\to c\in[0,1]\), use the line \(z_1=0\) with normalized density \((\cos^2\theta+c^2\sin^2\theta)^{-1/4}\) in round arclength. The calculation in §6 holds directly for this simultaneous limit. In the region \(|v|\le1\) a dominating function for small \(a\) is \(C(v^2+\cos^2\theta)^{-3/4}\), integrable in the two variables. The tail has the same bound as in §6.

At \(c=0\) these are precisely the flag measures
\[
  \omega_{x,\ell,p}=\delta_x\otimes\eta_{\ell,p},\qquad
  d\eta_{\ell,p}=Z^{-1}|\sin(s-s_p)|^{-1/2}\,ds,\qquad
  Z=\int_0^\pi(\sin s)^{-1/2}\,ds,                              \tag{T10}
\]
where \(\ell\) is a projective line, \(p\in\ell\), and \(s\) is round arclength modulo \(\pi\).

**Theorem TF.** Put \(\lambda=(1-\epsilon^2/2)^{-1/2}\) and let \(V\) be the common Riemannian volume. For any representation of \(\sigma\) by (T9),
\[
   \lim_{t\downarrow0}\frac{(8\pi t)^3}{\log(1/t)}
               \|P_t\sigma\|_2^2
    =\frac{V}{\lambda Z^2}\sum_{x,\ell,p}
                              \pi(\{\omega_{x,\ell,p}\})^2 .    \tag{T11}
\]
The maximum is \(V/(\lambda Z^2)\), attained exactly by (T10). The distance computed by the short-time logarithm of the kernel pairings between those curves is exactly the base distance between their \(x\)'s. Thus the law recovers the five-dimensional base with an eight-dimensional space of maximizing curves, a six-dimensional logarithmic return scale and a seven-dimensional signed Weyl law.

**Proof.** First, for all vertical measures in the list, the probability of two independent samples being within round distance \(r\) is at most \(C r\log(2/r)\) for \(0<r<1/2\), with an absolute constant. It suffices to prove this for positive \(a,b\) and pass to weak limits using the open distance condition. The normalizing integral of \(|Az|^{-3/2}\) is at least \(C a^{-1/2}\) by the belt \(|z_1|\le a\). Where \(|z_1|\ge1/2\), the normalized density is uniformly bounded, giving a contribution \(O(r^2)\) when one sample is there. In the belt \(|z_1|\le 3/4\) the marginal in \(\theta\) has density at most
\[
   C\int_{\mathbb R} a^{1/2}(u^2+a^2\cos^2\theta)^{-3/4}\,du
                 \le C'|\cos\theta|^{-1/2}.
\]
Close samples have line angles within \(O(r)\) modulo \(\pi\), and the collision bound for that marginal follows by integrating over \(|\cos\theta|\le Cr\) and its complement separately. For each fixed nonflag in the list the collision estimate improves to \(O_\omega(r)\). This is immediate for a bounded density on a line or on the plane. For a point singularity \(u^{-3/2}\) in the plane the mass of the \(Cr\)-disk is \(O(\sqrt r)\), and outside it the close-pair integral is at most \(C r^2\int_{Cr}^1 u^{-2}\,du=O(r)\).

The two metrics are uniformly comparable to the product. The Gaussian upper bound for the time-\(2t\) heat kernel and summation on distance annuli thus give a uniform bound for the rescaled expression on the left of (T11) on \(\mathcal E\), and convergence to zero there for nonflags. Cauchy–Schwarz gives the common bound for cross pairings and a zero limit if either measure is a nonflag. Different base points give exponential decay. For two distinct flags at the same base point with the same line, the density singularities are at distinct points, so the close-pair mass is \(O(r)\). For distinct lines their transverse intersection forces both coordinates into intervals of size \(O(r)\), of masses at most \(O(\sqrt r)\) each. Again the rescaled cross pairing vanishes.

For a flag paired with itself the arclength autocorrelation of the normalized density is
\[
                 (2/Z^2)\log(1/|u|)+O(1)
\]
at displacement \(u\). Indeed the two singular factors integrate to \(O(1)\) within \(2|u|\) of zero, while outside this interval and close to zero the product before normalization is \(1/|s|+O(|u|/s^2+|s|)\). The induced vertical metric is \(\lambda^2 g_Y\). For small \(|u|\) the ambient distance between points of parameter displacement \(u\) is \(\lambda|u|+O(u^2)\), uniformly on the line. The local heat parametrix therefore gives the leading term from the integral of the autocorrelation against
\[
        V(8\pi t)^{-7/2}\exp(-\lambda^2u^2/(8t)).
\]
One may squeeze the distance by \((\lambda\pm\delta)|u|\) on a sufficiently short arc, use the uniform diagonal amplitude \(1+o_\delta(1)+O(t)\) as \(\delta\to0\), and discard the exponentially small complement. Substituting \(u=\sqrt t\,v\) gives the coefficient \(V/(\lambda Z^2)\) in (T11). Integrating against \(\pi\otimes\pi\) by dominated convergence gives exactly the stated sum, regardless of the choice of representing measure. Equality at the maximum requires a single flag of full mass.

Finally the short-time logarithmic distance between two probability curves equals the minimum ambient distance between their supports, by the uniform short-time logarithm and positive mass in every support neighborhood. The projection to \(X\) is a Riemannian submersion. Along any base path the horizontal lift transports the projective fiber by an invertible linear transformation acting projectively, by (T7). A minimizing base geodesic therefore takes the first support line to a projective line, necessarily meeting the second. This attains the base lower bound on distance. \(\square\)

## 8. The forgotten incidence geometry

The maximizing space is intrinsic to the table, including its full topology. The map from the compact flag bundle into the product of smoothed-section spaces is continuous and injective, with inverse continuous by compactness. In each zero-distance class of this bundle the table also detects which pairs of **distinct** flags share a point or share a line. These are exactly the pairs \(c,e\) with
\[
               \liminf_{t\downarrow0}(8\pi t)^3
                              \langle c_t,e_t\rangle>0 .       \tag{T12}
\]
For a common line, use a short regular interval of both densities and the local kernel lower bound. For different lines with a common distinguished point, both intervals of length \(\sqrt t\) at that point have mass comparable to \(t^{1/4}\), which suffices. If neither is shared, at least one density is bounded near the intersection. The close-pair mass improves to \(O(r^{3/2})\) and the same Gaussian summation as in TF gives a zero limit.

In the resulting graph the maximal cliques are all flags containing one fixed point or all flags containing one fixed line. Indeed any two adjacent distinct flags already force a third common neighbor to be of that same type and incident with the same object. The graph of intersecting maximal cliques is the connected bipartite incidence graph of the projective plane. Its two classes are determined only up to exchange.

That exchange occurs in the actual intertwiner. From (T1), the projective half-density orbit of the constant with matrix \(A=\exp(S)\) is sent to the orbit with \(A^{-1}\). The normalized integrals agree since \(U1=1\). For \(A=\operatorname{diag}(1,a,b)\) with \(a\to0,\ b/a\to0\), the rescaled inverse has diagonal \((b,b/a,1)\). Passing to the limit and rotating gives
\[
                    (x,\ell,p)\longmapsto
                                (x,p^\perp,\ell^\perp).
\]
The point and line descriptions therefore have the same positive history statistics and opposite assignments of the recovered incidence classes.

## 9. A sharp rigidity lemma for projective half-densities

Write \(P(z)=zz^\top\), \(Y_A(z)=Az-(z^\top A z)z\) for any trace-free real matrix \(A\), and \(D_A=Y_A+\operatorname{div}(Y_A)/2\). For a vector field \(Z\) on a smooth probability manifold write \(\mathcal D_Z=Z+\operatorname{div}(Z)/2\). Divergence refers to that probability density. We use the bracket conventions
\[
   [\mathcal D_Z,\mathcal D_W]=\mathcal D_{[Z,W]},
       \qquad [Y_A,Y_B]=Y_{BA-AB}.
\]

**Lemma TR.** Let \(L\) be a compact smooth manifold, possibly disconnected, with smooth positive probability density. Suppose \(J:L^2(Y)\to L^2(L)\) is a real unital isometric embedding taking smooth functions to smooth functions, and for each trace-free \(A\) there is a real smooth field \(Z_A\), linear in \(A\), with
\[
                      \mathcal D_{Z_A}Jv=JD_Av                    \tag{T13}
\]
on every smooth \(v\). Then on each connected component either \(Jv=v\circ p\) or \(Jv=(Uv)\circ p\) for a smooth map \(p\) into \(Y\), for all smooth \(v\). One needs no assumption that the vector fields on \(L\) form a Lie algebra representation on the entire function space.

**Proof.** Apply \(J\) entrywise to the matrix \(P\), and put
\[
              Q=JP,\qquad C=Q-I/3,\qquad F=|C|^2
\]
with trace inner product. Then \(\operatorname{tr}Q=1\) and \(\int F=2/3\). For a skew matrix \(K\), (T13) gives \(\operatorname{div}Z_K=0,\ Z_KQ=[K,Q]\), so \(Z_KF=0\). For a trace-free symmetric \(S\) it gives
\[
 \begin{split}
    \tfrac12\operatorname{div}Z_S&=-\tfrac32\langle S,Q\rangle,\\
    B(S):=Z_S Q
       &=SQ+QS-\tfrac72 J\big(\langle S,P\rangle P\big)
                             +\tfrac32\langle S,Q\rangle Q .     \tag{T14}
 \end{split}
\]
Extend \(B\) by the same expression to all symmetric matrices. It is self-adjoint for the trace inner product and \(B(I)=0\).

Take a trace-orthonormal symmetric trace-free basis \(S_a\) as before, and the three skew coordinate generators \(K_j\) with nonzero entries \(1,-1\). By §7,
\[
               \sum_a D_{S_a}^2-\tfrac12\sum_j D_{K_j}^2
                                                    =-\tfrac32 I .
\]
Transfer this equality to \(Jv\) using (T13). Subtract the zeroth term using \(v=1\). The resulting operator
\[
       \mathcal L=\sum_a Z_{S_a}^2
          -3\sum_a\langle S_a,Q\rangle Z_{S_a}
          -\tfrac12\sum_j Z_{K_j}^2
\]
annihilates every \(Jv\), in particular \(C\). At a maximum of \(F\) it has \(\mathcal LF\le0\), because the skew fields kill \(F\) identically. By the product rule,
\[
         \|B\|_{\rm HS}^2\le \tfrac12\sum_j |[K_j,Q]|^2=3F .    \tag{T15}
\]
The last equality follows by diagonalizing \(Q\). At this maximum \(F\ge2/3\) and \(B(C)=0\), since \(\langle C,B(S)\rangle=0\) for every \(S\).

**The matrix inequality.** Work in an eigenbasis of \(Q\) with eigenvalues \(q_i=1/3+z_i\), so \(\sum z_i=0,\ \sum z_i^2=F\). In the three-dimensional diagonal block of \(B\), both \((1,1,1)\) and \(z\) are killed. Hence the compression there is \(\delta ee^\top\) with \(e\) a unit vector orthogonal to both. For \(i\ne j\), the \(ij\) entry of this diagonal-block matrix is
\[
              \delta e_i e_j
                   =-\tfrac72 J(z_i'{}^2 z_j'{}^2)
                              +\tfrac32 q_iq_j ,
\]
where \(z'\) is the unit variable in the source \(Y\) in the chosen eigenbasis. For the unit symmetric off-diagonal matrix \(E_{ij}\) with entries \(1/\sqrt2\), (T14) therefore gives
\[
 \langle E_{ij},B(E_{ij})\rangle
       =q_i+q_j-3q_iq_j+2\delta e_i e_j
       =\frac{1-2\delta}{3}-(3F+2\delta)\frac{z_i z_j}{F}.
\]
Here \(e_i e_j=-1/3-z_i z_j/F\). The three ratios \(z_i z_j/F\) sum to \(-1/2\) and their squares sum to \(1/4\), using \(\sum z_i=0\). Retaining just the diagonal block and these three entries gives
\[
 \begin{split}
   \|B\|_{\rm HS}^2-3F
     &\ \ge (F-2/3)(9F/4-1/2)+\delta(F-2/3)+2\delta^2\\
     &\ \ge (F-2/3)(17F/8-5/12).                              \tag{T16}
 \end{split}
\]
This contradicts (T15) if \(F>2/3\). Since \(\int F=2/3\), equality holds everywhere. Thus at every point \(\delta=0\), every discarded entry in (T16) vanishes, and in an eigenbasis
\[
       B(S)=0\ \text{for diagonal }S,\qquad
       B(E_{ij})=a_{ij}E_{ij},\qquad a_{ij}=1/3-3 z_i z_j .     \tag{T17}
\]

**Excluding simple spectrum.** On any neighborhood with three distinct \(q_i\), formula (T17) makes \(B\) a smooth orthogonally equivariant function of \(Q\). For diagonal trace-free \(S\) and an off-diagonal \(E\) with entries \(E_{ij}=E_{ji}=1\), at the chosen diagonal point write \(Z_E Q=[K,Q]\) with \(K_{ij}=a_{ij}/(q_j-q_i)\), \(K_{ji}=-K_{ij}\). Equivariance gives
\[
              Z_E(B(S))=B([S,K]),\qquad Z_S(B(E))=0 .
\]
On the other hand the bracket of (T13), applied first to \(1\) and then to \(P\), gives
\[
                   [Z_S,Z_E]Q=[ES-SE,Q].
\]
Comparing entries for \(S_{ii}\ne S_{jj}\) proves \(a_{ij}^2=(q_i-q_j)^2\). Thus
\[
           0=(1/3-3z_i z_j)^2-(z_i-z_j)^2
                         =\tfrac19(1-9z_i^2)(1-9z_j^2).
\]
At least two of the \(z_i\) must have absolute value \(1/3\). If all three are distinct they must be \(1/3,-1/3,0\), contrary to \(F=2/3\).

Since \(\operatorname{tr}Q=1\) and \(F=2/3\), a repeated eigenvalue leaves just two possibilities. Either \(Q=P_0\) or \(Q=2I/3-P_0\) for a rank-one orthogonal projector \(P_0\). The choice is constant on each component and \(P_0\) varies smoothly. On a component of the second type replace \(J\) by \(JU\) and \(Z_S\) by \(-Z_S\) for symmetric trace-free \(S\). Then (T13) still holds and \(JP=P_0\) for the modified embedding.

In this first type (T17) states \(Z_S P_0=SP_0+P_0S-2\langle S,P_0\rangle P_0\), exactly the projective vector field on the map \(p\) represented by \(P_0\). Thus \(\mathcal D_{Z_S}(v\circ p)=(D_S v)\circ p\), by (T14) on constants. Starting at \(1\), the raising calculation of §3 gives \(Jv=v\circ p\) on every finite harmonic sum. To extend to smooth \(v\), one may take the harmonic expansions converging uniformly and in \(L^2\). Their images converge uniformly as pullbacks and in \(L^2\) by boundedness of \(J\), so equality holds everywhere by continuity. Undoing the componentwise change proves TR. \(\square\)

## 10. Obtaining the projective fields from an arbitrary competitor

Let \(N\) be any closed connected smooth Riemannian heat realization of the scalar law of Theorem T with continuous likelihood, in common sampling units. The reversal and gap continuation of [HP](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/positive-tests.md) give a unital isometry \(J:L^2(M_+)\to L^2(N)\) intertwining the heat and the likelihood multipliers. Here \(M_\pm=(X\times Y,g_\pm)\), and the whole first space is reached by §3. Since \(J\) intertwines the generators with all their powers, it maps smooth functions continuously to smooth functions, by elliptic regularity on closed manifolds. In particular the competitor likelihood, being \(J\) of the original likelihood, is automatically smooth. For a merely measurable probability one gets the same statement after changing it on a volume-null set.

Apply the double commutator of §2 on both sides. Every smooth expression in the measured gradient algebra on \(M_+\) is thus intertwined as a multiplier, with the expression from the other likelihood on \(N\). In particular the \(b_j\)'s give a continuous map \(\pi:N\to X\) taking all these coordinates to their counterparts. Indeed all finite joint coordinate distributions agree by the intertwining, and full support and compactness identify the images in the countable product. Separation in §2 identifies the source image with \(X\). Uniform approximation now gives
\[
          J(hv)=(h\circ\pi)Jv,\qquad Jh=h\circ\pi
\]
for all continuous base functions \(h\). Taking smooth base embedding coordinates proves \(\pi\) smooth, even at critical points of the scalar. A second application of the double commutator gives
\(\Gamma_N(h\circ\pi,k\circ\pi)=\Gamma_X(h,k)\circ\pi\), so \(\pi\) is a Riemannian submersion. Its pushforward of probability volume is \(\mu_X\). By coarea all fibers \(N_x\) have the same volume \(\operatorname{vol}(N)/\operatorname{vol}(X)\). Indeed a proper smooth submersion has smooth fiber integrals, as also follows by covering the compact total space by finitely many submersion charts with a partition of unity.

For smooth \(v(z)\) define \(J_xv=(Jv)|_{N_x}\). These are unital isometries in the fiber probability volumes. Integrating an arbitrary smooth base weight times \((Jv)^2\) proves the norm identity for each \(x\), by the same continuity of fiber integrals. Extend from smooth inputs by density.

Write \(\widetilde W\) and \(\widehat W\) for the horizontal lifts of a smooth base field \(W\) on \(M_+\) and on \(N\), respectively. Then
\[
               \mathcal D_{\widehat W}J=J\mathcal D_{\widetilde W}.
                                                                    \tag{T18}
\]
For \(W=\nabla_X h\), this is the generator commutator \([\Delta,M_h]/2\). Extend to all \(W\) by smooth base coefficients, using \(\mathcal D_{aW}=a\mathcal D_W+(Wa)/2\). The same intertwining holds for brackets by the half-density identity. Any lifted bracket combination projecting to zero gives vertical fields on both spaces. Its divergence restricts on each fiber to fiber divergence by the coarea product formula. Consequently such identities restrict to the \(J_x\)'s.

We verify that a finite family of these vertical brackets on \(M_+\) gives all projective fields on a dense open set of base points. Choose the trace-orthonormal basis so \([S_1,S_2]\ne0\), for instance a diagonal matrix distinguishing the first two coordinates and a symmetric off-diagonal matrix in those coordinates, then extend orthonormally. For the parallel unit base fields \(e_i=l_i^{-1}\partial_{x_i}\),
\[
         \widetilde e_i=e_i+\epsilon Y_{A_i(x)},\qquad
               A_i(x)=\sum_a R_{ia}(x)S_a .
\]
Take \(x_*\) where each derivative \(w'(x_i)\) in (T4) vanishes. There \([\widetilde e_i,\widetilde e_j]\) gives the skew matrix \(\epsilon^2[A_j,A_i]\). They span all of \(\mathfrak{so}(3)\), since commutators of the full space of symmetric trace-free matrices do. The matrices \(A_1,A_2\) are independent of \(x_1,x_2\). Hence \([\widetilde e_1,[\widetilde e_1,\widetilde e_2]]\) gives at \(x_*\) a nonzero symmetric trace-free matrix, namely \(\epsilon^3[[A_2,A_1],A_1]\). It is nonzero because \([A_2,A_1]=[S_2,S_1]\ne0\) and a symmetric matrix diagonalizes orthogonally. Further vertical brackets with the skew fields span the whole five-dimensional symmetric trace-free space. Indeed the span is invariant under rotations, and the rotation orbit of any nonzero trace-free symmetric matrix spans that space, by diagonalizing, permuting and rotating eigenvectors.

Choose eight of these vertical brackets giving a basis at \(x_*\). Their coefficient determinant is real analytic in \(x\), so it remains nonzero on a dense open set \(O\subset X\). For each \(x\in O\), take constant linear combinations at that fiber and the matching combinations on \(N_x\). Equation (T18) is precisely (T13) for these fields and \(J_x\). This proves the applicability of TR without prescribing the geometry, dimension or topology of any competitor fiber.

## 11. The dichotomy and its scope

Apply TR over \(O\). The smooth matrix \(Q=JP\) on \(N\) belongs on \(\pi^{-1}(O)\) to the disjoint compact sets of projectors \(P_0\) and dual projectors \(2I/3-P_0\). That preimage is dense because \(\pi\) is a submersion. The same alternatives therefore hold everywhere, with a single choice by connectedness. Let \(p:N\to Y\) be the smooth map supplied by \(P_0\), and set \(q=(\pi,p)\).

In the first case \(J\) is pullback by \(q\) from \(M_+\), and in the second \(JU\) is pullback by \(q\) from \(M_-\). The identities hold on smooth separated functions on the dense open set by TR and hence everywhere. They extend to all smooth functions by uniform and \(L^2\) approximation by separated functions. Thus the relevant pullback intertwines the ordinary Laplacians. The product rule identifies the cometrics and proves that \(q\) is a Riemannian submersion, necessarily onto by compactness and connectedness. The remaining first-order term in the Laplacian of a pullback is the pairing with the mean curvature of the fibers, which must therefore vanish. Explicitly take a local orthonormal frame of lifted base fields and vertical fields in the submersion Laplacian. The horizontal trace gives the base Laplacian and the vertical trace is minus the pairing with the horizontal part of the sum of the vertical covariant accelerations.

Conversely a minimal-fiber Riemannian submersion intertwines the ordinary Laplacians by this same calculation. The pushforward of probability volume is the stationary heat probability, hence normalized volume on the connected target. Thus with the pulled-back mark it realizes the word law. For a specified target \(M_\pm\) the pullback is determined by its values on the dense word span, proving uniqueness of the submersion. Both targets cannot work for the same connected \(N\), since the two word isometries differ by \(U\) and \(P\) and \(2I/3-P\) have incompatible eigenvalues. This proves TD. \(\square\)

Every realization in dimension seven is consequently a finite Riemannian cover of exactly one of the two models. Both targets have the same volume, so there are exactly two minimum-volume representatives in the least dimension. Higher-dimensional examples exist by taking products. For a cyclic competitor, any nontrivial submersion would give a proper pullback subspace, so the two targets also exhaust the cyclic class. Even the full word spectrum and all the positive entrance curves leave the point-line exchange unresolved.

## 12. Exponentially many inequivalent geometries

**Corollary TM.** For each \(r\ge1\) and \(d\ge7r\) there is a single analytic binary heat law with exactly \(2^r\) cyclic smooth realizations up to marked isometry, pairwise nonisometric even unmarked. They have dimension \(d\) and gradient rank \(d-2r\). Every closed connected ordinary heat realization with continuous mark is a minimal-fiber Riemannian submersion over exactly one of them, uniquely for that target. In particular cyclicity places no dimension-independent finite bound on the number of least representatives.

**Construction and proof.** Take \(r\) blocks (T2), replacing the vertical cometric in block \(j\) by \(\rho_jg_Y^{-1}\) with distinct positive \(\rho_j\). The Schur complements are \((\rho_j-\epsilon^2/2)g_Y^{-1}\), so normalized volume remains the product and (T3) holds with \(\rho_j\Delta_Y\). Use all \(2^r\) sign patterns and append \(d-7r\) extra flat circle directions. Across the whole base take distinct positive integer squared lengths and square roots of distinct primes as coefficients of the single scalar of §2. The horizontal separation, harmonic raising and full reach arguments apply one coordinate or factor at a time. Products of \(U\) on selected factors intertwine all the laws.

For small common \(\epsilon\) the unmarked metrics are pairwise nonisometric. At \(\epsilon=0\) the nonzero Ricci eigenvalues \(\rho_j\) distinguish the vertical factors. The horizontal isometry has only coordinate signs and translations. In any block where two patterns differ the projection of (T5) onto that mixed component gives (T6), with the common metric scaling canceled. To see this despite the other factors, fix all their variables in the pure horizontal and pure block-\(j\) vertical equations. The horizontal vector field is still parallel on the entire base torus, and the block-\(j\) vertical vector field is Killing on that projective plane. The same average and gradient projection therefore apply. The contradiction of §4 works in that block. There are only finitely many pattern pairs.

On a competitor the submersion onto the full torus is obtained exactly as in §10. The vertical brackets act independently in the \(r\) projective factors on the reference side, on the intersection of their dense regular base sets. Apply TR separately to the restrictions of each fiber isometry \(J_x\) to single-factor functions. The continuity argument of §11 makes every sign global. Compose on the source with the appropriate product of \(U\)'s and reverse the corresponding symmetric generators on the target. The resulting map is pullback also on joint functions. Indeed, for the recovered projector in factor \(i\), (T14) and (T17) give its projective derivative under fields from that factor. Under fields from factor \(j\ne i\) one must additionally rule out a mixed derivative.

For this last point fix a projector \(Q_i\) in the corrected representation. The sum-of-squares identity of §9 for factor \(j\) still annihilates \(Q_i\) after removal of its zeroth term, since it holds on all joint functions. The skew generators in factor \(j\) kill \(Q_i\) outright by (T13), since they kill the constant in that factor. Applying the identity to the squared norm \(|Q_i|^2=1\) by the product rule forces \(\sum_a|Z_{S_a}^{(j)}Q_i|^2=0\). This proves the required zero mixed derivative. The first-order action on every pulled-back joint function now agrees with (T13) in each factor. Raising from the constant reaches all tensor products of finite harmonic sums, giving pullback everywhere as in TR. Section 11 finishes the submersion and uniqueness proof. \(\square\)

These results concern stationary heat observations. They make no assertion that an arbitrary countable separated model realizes this particular scalar law.
