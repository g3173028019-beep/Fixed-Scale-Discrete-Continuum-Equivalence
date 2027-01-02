# One quartet determines every analytic BH model

Sections 1–3 prove the four-leaf result for every member of the hierarchy. Sections 4–5 give dimension obstructions with arbitrary ordinary competitors. In one hidden regular dimension, finite word rank already makes ordinary records determine all trees. Without the finite-rank hypothesis, four arms at one root suffice. Section 6 extracts the general two-level criterion from the cone argument.

**Theorem HQ.** For every weight \(w\) in the unbounded hierarchy of [BH](branches.md), take the weighted smooth space
\[
             Y_w=S^1\times S^2,\qquad h_w=dx^2+G_x^{-1},
       \qquad d\nu_w=Z^{-1}f(x,q)^2\frac{dx}{2\pi}\,w(q_3)d\sigma(q).
\]
Here \(a(x)=\alpha(\cos x,\sin x,1)\), \(\alpha=1/10\), \(f=1+a\cdot q\), and \(G_x\) is the actual cometric (BH2) including the trace-free correction. Against any closed connected ordinary heat competitor with continuous likelihoods the following are equivalent.

1. The four-leaf tests with two leaf pairs joined by a **bare internal heat edge** agree, including marginals. Arbitrary ordinary branch records are allowed. Positive integer multiples of one fixed heat tick suffice.
2. The competitor has a unique marked Riemannian submersion onto \(Y_w\) intertwining its ordinary Laplacian with the weighted Laplacian of \(\nu_w\).
3. Every finite tree of conditional heat observations agrees at every positive schedule.

In particular the four-leaf threshold applies throughout this family, including away from the conformal reference of BT. We use no readings on the interior of the connecting edge. In the course of the proof its data determine **all** star moments and then a pointwise cometric. A single four-leaf star already gives the sharp smooth minimum four by [BD](review-branches.md). No finite collection restricted to a single root, of any bounded order, suffices to identify these models.

## 1. A smooth sphere map before identifying its metric

The words and marginals recover \(J\) on the reached space \(H\), and the submersion \(X:N\to S^1\), as in BT. We recall what the quartet data give before making any metric comparison. For smooth reached functions \(u,v,z,w'\), the matrix elements
\[
            \langle uv,\Phi(-\Delta)(zw')\rangle
 \tag{HQ1}
\]
agree under transfer of each factor by \(J\), for **all** bounded Borel spectral multipliers \(\Phi\), and for fixed generator powers. Indeed the given integer moments on the internal edge determine the signed spectral measure of the heat step. Even moments starting at the second power suffice by weighting the measure by that power and using injectivity to exclude the zero atom. Smooth approximation on both spaces follows by a fixed positive smoothing of approximated inverse columns on each finite spectral window, as in BT. Complex factors are allowed by linear combinations. In particular any smooth base multiplier can be incorporated into a factor in (HQ1), and zero internal time transfers products of at most four reached functions.

Trivialize over the universal cover of the circle by horizontal transport. The competitor metric becomes \(dx^2+g_x\) on \(\mathbb R\times L\), where \(L\) is a fixed compact possibly disconnected fiber. The horizontal unit field is complete, so this is defined on the entire line. Write the probability volume locally as \(Z^{-1}F_x(y)^2\,dx/(2\pi)\,d\eta(y)\) for an initial fixed smooth positive density \(d\eta\) on \(L\). As in [BD §6.1](review-branches.md), the first commutator of the Laplacian with a smooth base multiplier after conjugation by \(F_x\) is \(2h'\partial_x+h''\). Thus
\[
                   F_x J(P/f)=\chi(P)
\]
is independent of \(x\) for every fixed affine function \(P(q)\); on the source the corresponding conjugation is by \(f\). The squared error of the identity \((1/f)^2=\sum(q_i/f)^2\) transfers by (HQ1). Hence \(\chi(1)^2=\sum_i\chi(q_i)^2\). Unitality and \(|a|<1\) imply \(\chi(1)>0\), because \(F_x=\chi(1)+\sum a_i\chi(q_i)>0\). Absorb \(\chi(1)^2\) into \(d\eta\). We obtain
\[
          q:L\to S^2,\qquad q_i=\chi(q_i)/\chi(1),\qquad
          F_x=f(x,q),\qquad J(P/f)=P(q)/f(x,q).
 \tag{HQ2}
\]
The quotient notation \(q_i\) on the right refers to the source coordinate inside \(\chi\). In particular \(q\) is smooth, invariant under the monodromy identification, and independent of \(x\). The new \(d\eta\) is a probability by the norm of \(1/f\), and the monodromy preserves it. The formulas descend to the smooth map \(\pi=(X,q):N\to Y_w\). It is not yet known to be a submersion.

Define the nonpositive fiber operator \(\mathcal D_x=\operatorname{div}_\eta(g_x^{-1}d\,\cdot\,)\). From (BA17)–(BA19) or direct conjugation of the two generators,
\[
      \mathcal D_x q_i=\beta_i(x)-2q_i-3(\beta(x)\cdot q)q_i.
 \tag{HQ3}
\]
This agrees with the reference \(L_x q_i\) of (BH2), even for nonconstant \(w\). No unmeasured pointwise product of general word vectors is assumed here.

## 2. Horizontal transport from a bare internal edge

Let \(Z_0\) denote the horizontal lift of the global unit angular field and let \(\mathcal D_{Z_0}=Z_0+\operatorname{div}(Z_0)/2\). The half-density pullback \(T_s\) of its flow has the following **strong** reconstruction:
\[
 T_s=\operatorname*{s-lim}_{n\to\infty}
       e^{-isn/2} M_{e^{-inx}}\, e^{-is\Delta/(2n)}\,M_{e^{inx}},
                      \qquad n\in\mathbb N .
 \tag{HQ4}
\]
Indeed \(e^{-inx}\Delta e^{inx}=\Delta+2in\mathcal D_{Z_0}-n^2\), since the angular covector has squared length one. After removal of the scalar phase the unitary evolution in \(s\) has generator \(\mathcal D_{Z_0}-i\Delta/(2n)\). On smooth input \(\psi\), Duhamel comparison with the smooth transport solution has norm error at most
\[
                \frac{|s|}{2n}\sup_{|u|\le |s|}\|\Delta T_u\psi\|_2 .
\]
Density and unitarity give the strong limit. This proof works on the actual compact competitor and on the source and is unaffected by circle monodromy. In the horizontal coordinates of (HQ2),
\[
                 T_s v(x,y)=\frac{f(x+s,q(y))}{f(x,q(y))}
                                                     v(x+s,y).
\]
The oscillatory spectral multipliers in (HQ4) enter (HQ1) directly. The two endpoint modulations are base multipliers and can be absorbed into the ordinary leaf factors. In particular there is no requirement to insert any measured operator between two separate internal heat waits.

Take the first pair product \(h(x)P(q)/f(x,q)^2\) and the second \(1/f(x,q)^2\), for any smooth real \(h\) and \(P=1,t=q_3\). With (HQ4) between them, the measured integral is
\[
         \frac1Z\int h(x)\frac{dx}{2\pi}
              \int_L\frac{P(q(y))}{f(x,q(y))f(x+s,q(y))}\,d\eta(y).
\]
Arbitrary \(h\), continuity and arbitrary \(s\) give for all \(x,x'\) and both \(P\)'s
\[
       \int_{S^2}\frac{P(q)}{f(x,q)f(x',q)}\,d\lambda(q)
       \quad\text{with identical values for}\quad
         \lambda=q_*\eta,\quad \lambda=w(t)\sigma .
 \tag{HQ5}
\]

**Recovery of the measure.** Put
\[
   C=1+\alpha t,\qquad d=\alpha(q_1+i q_2),\qquad
   D=C^2-|d|^2,\qquad z=-\frac d{C+\sqrt D}.
\]
Here \(C>0,\ D>0,\ |z|<1\) uniformly. The absolutely convergent identity
\[
  \frac1{f(x,q)}
     =\frac1{\sqrt D}\left(1+\sum_{k\ge1}
                            (z^k e^{-ikx}+\bar z^k e^{ikx})\right)
 \tag{HQ6}
\]
follows by summing the geometric series. In particular Fourier coefficients in the **two independent variables** of (HQ5) give every moment
\[
                         \int P\,z^k\bar z^\ell\,\frac{d\lambda}{D},
                        \qquad k,\ell\ge0,\quad P=1,t .
\]
The uniform closure of the span of these test functions \(Pz^k\bar z^\ell\) is all \(C(S^2)\). Indeed \(d/C=-2z/(1+|z|^2)\) and hence, writing \(c(z)=4|z|^2/(1+|z|^2)^2\),
\[
                  \alpha^2(1+c(z))t^2
                    =\alpha^2-c(z)-2\alpha c(z)t .
\]
Thus \(t^2\) reduces to a continuous affine expression in \(t\) with coefficients depending only on \(z\). Continuous functions of \(z\) are uniformly approximable by polynomials in \(z,\bar z\) on the compact image. The closed span is therefore an algebra. It separates since \(z,t\) determine \(d,t\). Stone–Weierstrass proves the assertion. As \(D\) is strictly positive, (HQ5) determines the full measure:
\[
                                q_*\eta=w(t)\sigma .
 \tag{HQ7}
\]
In particular all single-root stars already agree by (HQ2), without using any pointwise information about the vertical metric.

## 3. Conditional mean and variance determine the vertical cometric

For each fixed \(x\) form the bounded symmetric tangent tensor along \(q\) given by
\[
     A_x^{ij}(y)=g_x^{-1}(dq_i,dq_j)(y).
\]
It annihilates the sphere normal \(q\) since \(|q|=1\), and represents a possibly degenerate cometric on the target tangent covectors. Write \(\overline A_x\) for its conditional mean at \(q\) under \(\eta\), well defined up to \(w\sigma\)-null sets by (HQ7). Taking the scalar product of (HQ3) with \(q\) and using the product rule shows
\[
              \operatorname{tr}_0 A_x=2(1+\beta(x)\cdot q).
\]
This is exactly the round trace of \(G_x\). Hence \(S_x=w(\overline A_x-G_x)\) is trace-free on the round sphere. For every smooth sphere function \(h\), test (HQ3) against \(h(q)\) and integrate by parts under \(\eta\). Subtract the same test on the reference with measure \(w\sigma\). Equations (HQ3) and (HQ7) give
\[
                   \int_{S^2} S_x(dq_i,dh)\,d\sigma=0
                       \qquad (i=1,2,3).
\]
Consequently \(S_x\) is divergence-free in distributions. Indeed \(\operatorname{Hess}_0 q_i=-q_i g_0\) contributes no trace-free term in the product divergence, and the \(dq_i\)'s span.

There are no nonzero bounded trace-free divergence-free tensors on this sphere. To check even the weak regularity case, take a conformal stereographic chart with \(g_0=e^{2\omega}(ds^2+dt^2)\). The divergence equations for \(S_x\) are the distributional Cauchy–Riemann equations for
\[
                         e^{4\omega}(S_x^{11}-i S_x^{12}).
\]
This function is holomorphic after modification on a null set, by local mollification and the interior bounds on holomorphic functions. Its modulus is bounded by a constant times \(e^{2\omega}\), since the round tensor norm is bounded. It decays at infinity in this chart, so vanishes by Liouville's theorem. This proves
\[
                             \overline A_x=G_x.
 \tag{HQ8}
\]

Take the four smooth reached functions \(u_0=1/f,\ u_i=q_i/f\). By (HQ2) the corresponding functions on \(N\) are their pullbacks under \(\pi\). Their horizontal derivatives are the same functions of \(x,q\) in both models. Equations (HQ7)–(HQ8) therefore show, for every pair, that
\[
   \mathbb E_N[\Gamma_N(Ju_i,Ju_j)\mid\pi]
                       =\Gamma_{Y_w}(u_i,u_j)\circ\pi .
\]
The factor \(f^2\) in the full volume depends only on \(x,q\), so it does not change this conditional mean. The squared \(L^2\) norms on the two sides also agree. Indeed
\(2\Gamma(u,v)=\Delta(uv)-u\Delta v-v\Delta u\), and the integral of the square of this expression uses only (HQ1) with internal powers zero, one and two, by self-adjointness. The entries \(\Delta u\) and \(\Delta v\) are again smooth reached functions, and the generator on \(Y_w\) is understood in its weighted convention. Orthogonal projection in \(L^2\) now forces zero conditional variance. Thus all these pairings agree pointwise by smoothness and full support.

Together with the circle covectors the four functions span the target cotangent spaces, since \(q_i=u_i/u_0\) and \(u_0>0\). Mixed horizontal pairings are already fixed by (HQ2). Cometric equality therefore gives a Riemannian submersion \(\pi\), onto by compactness and connectedness. The generator identity on these coordinates and on base functions was part of the word intertwining. The chain rule extends it to every smooth function of \(Y_w\). The conditional law on \(Y_w\) is \(\nu_w\) by (HQ7). Pullback of heat and multiplication therefore gives all tree laws by recursion. Conversely they contain the quartets. Any map satisfying 2 has the same pullbacks on ordinary words by uniqueness of the heat equation, therefore on their smooth closures, which determine the map. This proves HQ. \(\square\)

**Sharpness within the hierarchy.** The perturbation argument (BH9)–(BH10) applies around any fixed admissible \(w\), replacing \(1+\epsilon h_K\) by \(w+\epsilon h_K\); positivity persists in each fixed direction. Thus arbitrarily many arms concentrated at one root still fail at any prescribed finite bound. Three leaves with ordinary branch records reduce to a star after moving the unobserved root to their median by reversibility. The bare-edge quartet result consequently uses the minimum number of leaves in this class of experiments. No uniform finite bound on the ordinary record lengths or on the integer internal waits is claimed by the spectral interpolation argument.

## 4. One-dimensional regular fibers cannot support a finite-rank unbounded star hierarchy

Here is a general obstruction independent of the special coordinates of BH.

**Theorem HF.** Let a closed connected ordinary smooth heat model admit a Riemannian submersion \(p:M\to X\) onto a closed connected base. Assume the smooth likelihoods are basic and their gradient algebra separates \(X\). Assume the word space \(H\) has finite fiber rank over \(X\): the closed subspace of \(L^2(M_x)\) reached on a fiber, as defined below, has finite dimension. Suppose \(\dim M-\dim X=1\). Write \(d\) for the number of connected components of a fiber. Then:

* Every continuous reached function is constant on each connected fiber component. In particular with connected fibers the entire law is basic.
* The law, including all trees, descends to weighted heat on the finite Riemannian cover \(\widehat X\) whose points are those components.
* Against any closed connected ordinary heat competitor with the same continuous-mark words, agreement of all stars through order \(2d\) implies every star agrees. The competitor may have arbitrary dimension. For a fixed base of dimension \(r\), a finite-rank experiment with an unbounded star hierarchy as in BH must therefore have smooth dimension at least \(r+2\) **within the regular-submersion setting**.

The finite-rank hypothesis is on word columns over the measured base, not on the numerical heat spectrum.

### 4.1. The finite-dimensional fiber equations

Let \(\Pi\) be projection to \(H\). As in [FC and FG](family.md), it commutes with the heat and every base multiplier. It maps smooth functions continuously to smooth functions by elliptic regularity, and on each fiber it acts by a projection \(\Pi_x\) fixing \(1\). For clarity, localization by smooth base multipliers proves the fiberwise contraction inequality on any smooth input at every \(x\), since fiber norms depend continuously on \(x\). Thus restriction of the output depends only on the input restriction. Extending smooth fiber functions, restricting and then using density gives the projections. Their images at finite rank consist of smooth functions by the same extension and finite-dimensionality.

For a base field \(W\) with horizontal lift \(\widetilde W\), the half-density derivative \(\widetilde W+\operatorname{div}(\widetilde W)/2\) commutes with \(\Pi\), first by generator commutators for gradients, then by base linear combinations. Integration gives the corresponding half-density pullbacks along horizontal paths. The Jacobian of a lifted flow splits into the base Jacobian and the fiber Jacobian by coarea. The common base factor cancels. Hence the spaces \(H_x=\operatorname{im}\Pi_x\) are carried to one another by horizontal transport with the square root of the fiber-volume Jacobian. This holds along arbitrary smooth paths by extending velocities to time-dependent fields. In particular the rank is constant. For a local orthonormal base frame \(W_i\), subtract the sum of the squared half-density derivatives along its lifts from \(\Delta_M\). The result on each fiber is the intrinsic Laplacian plus a scalar potential, by the divergence formula of [FC §1.1](family.md). It likewise commutes with \(\Pi_x\).

Fix a horizontal transport path starting at \(x_0\), with parameter \(t\in[0,1]\). Identify its fibers with \(L=M_{x_0}\) by transport. Use arclength \(y\) on each component of \(L\) at \(t=0\). Write the pullback of the induced arclength on the \(t\)-fiber as \(F_t(y)^2\,dy\), with \(F_t>0,\ F_0=1\). By the preceding observations all \(F_t\) lie in the fixed finite-dimensional space \(H_0=H_{x_0}\). After conjugating the intrinsic Laplacian plus potential by \(F_t\), the same space is invariant under
\[
                    B_t=\partial_y(F_t^{-4}\partial_y)+V_t(y)
 \tag{HQ9}
\]
for some smooth potentials. The precise potential plays no role. In (HQ9) the second-order coefficient is fixed by the **ordinary one-dimensional metric** since its arclength is \(F_t^2dy\). With an independent weight on the fiber this conclusion would fail. If \(\chi=(1,\chi_2,\ldots,\chi_h)^\top\) is a real smooth basis of \(H_0\) as a column of functions, write
\[
        F_t^{-4}\chi''+(F_t^{-4})'\chi'+V_t\chi=M_t\chi
 \tag{HQ10}
\]
with primes denoting spatial derivatives and \(M_t\) matrices independent of \(y\).

### 4.2. A finite reciprocal span forces factorization

We use the following elementary finite-dimensional observation. Suppose \(A,B\) are finite-dimensional complex subspaces of smooth functions on an open interval. Assume no nonzero element of either vanishes identically on a smaller open interval. Then there are only finitely many projective pairs
\[
              ([a],[b])\in\mathbb P(A)\times\mathbb P(B)
                           \quad\text{with }ab\text{ constant}.
\]
Indeed the product of nonzero representatives cannot vanish identically, by the intersection of their dense open nonvanishing sets. In the Segre embedding the constant-product condition is linear, by taking the multiplication map into the finite-dimensional product span modulo constants. Its projective intersection lies entirely in an affine chart: evaluation of the product at any fixed point is a linear functional nonzero throughout the intersection. A complex projective algebraic set contained in an affine chart is finite, by the projective dimension theorem since any positive-dimensional component meets every hyperplane. Thus if \(F_t\) and \(F_t^{-1}\) range continuously in such finite-dimensional spaces and \(F_0=1\), they are spatially constant on the interval. The hypotheses about vanishing can always be imposed after passing to a smaller interval: choose a subinterval minimizing the sum of the dimensions of the two restriction spaces and work with those restrictions.

We claim each \(F_t\) is constant on each connected component of \(L\). Otherwise there is a subinterval on which some \(F_{t_*}'\) never vanishes. There \(\chi,\chi'\) are independent since the first entry is \(1\). If \(\chi,\chi',\chi''\) are independent at any point, shrink to an interval with a smooth row \(\ell(y)\) satisfying \(\ell\chi=\ell\chi'=0,\ \ell\chi''=1\). Equation (HQ10) gives
\[
                            F_t^{-4}=\ell M_t\chi .
\]
The right side lies in a fixed finite-dimensional span as \(t\) varies. Therefore \(F_t^{-1}=F_t^3 F_t^{-4}\) does too. Apply the finite reciprocal observation on a smaller interval to contradict the nonvanishing derivative.

In the remaining case \(\chi''\in\operatorname{span}\{\chi,\chi'\}\) on the interval. Its first coordinate is zero, so \(\chi''\) is proportional to \(\chi'\). All entries are consequently affine functions of a single coordinate \(u\), which can be taken to be \(F_{t_*}\). Write \(F_t=a_t+b_tu\) on this interval. In the coordinate \(u\) the initial arclength is \(\rho(u)\,du\) with \(\rho>0\). Subtract \(u B_t1\) from \(B_tu\). The right side is a polynomial \(P_t(u)\) of degree at most two by affine dependence of all the entries. With \(G=\rho^{-2}\), the left side gives
\[
             \tfrac12 G'(u)(a_t+b_tu)-4b_tG(u)
                          =P_t(u)(a_t+b_tu)^5 .
 \tag{HQ11}
\]
Indeed the divergence term on \(u\) is \(\rho^{-1}\partial_u(\rho^{-1}F_t^{-4})\). At \(t=0\), (HQ11) implies \(G'\) and hence \(G\) are polynomials on this interval. Each identity now holds as a polynomial identity on the whole line. For \(b_t\ne0\), evaluation at \(-a_t/b_t\) implies that \(G\) vanishes there. But the path of projective linear functions from the constant one to the nonconstant \(F_{t_*}\) has infinitely many distinct roots when the constant is assigned the point at infinity. This contradicts \(G>0\) on the interval. The claim follows in all cases.

### 4.3. Descent and the stopping order

It follows for every path that the arclength Jacobian of horizontal transport is constant on each connected component. In a local trivialization the components form a finite covering \(\widehat X\to X\) with the lifted metric. Writing \(p_c:M\to\widehat X\), every horizontal lift of a base field has divergence equal to the base divergence plus the corresponding derivative of the logarithm of the component length. Indeed the vertical Jacobian is constant along that component, so equals the ratio of its lengths at the two ends. Thus
\[
        \Delta_M p_c^*v=p_c^*\big(\Delta_{\widehat X}v+
                            \langle d\log \rho_c,dv\rangle\big),
\]
where \(\rho_c\) is the smooth positive component length. Coarea gives the same probability weight after normalization. Hence the component-basic functions are invariant under heat and under all likelihood multiplications. Starting from \(1\) shows that all word columns are component-basic. So are all their tree recursions by the same heat and multiplication identities. This proves the descent.

Finally ordinary word equality recovers \(X\), its continuous multipliers and base pushforward probability in any competitor by the usual double commutator argument. Take a finite list of smooth conditional columns \(v_1,\ldots,v_s\) and their transfers. Equality of star moments through order \(2d\) holds for all polynomial combinations of total degree up to \(2d\) with arbitrary smooth base weight: incorporate the weight into any one factor by the module identity and approximate that reached vector smoothly as for (HQ1). The constant term uses only the base probability. Thus conditional moments match almost everywhere over \(X\). On a source fiber the vector has at most \(d\) distinct values \(v^{(j)}\). The nonnegative polynomial
\(\prod_j |v-v^{(j)}|^2\)
forces the competing conditional vector to lie on just those values; its mean is zero by the moment equalities. The individual masses follow by the same polynomial products excluding one index, normalized to equal one at that value. This argument is pointwise in the base after testing the finitely many monomials. Therefore every joint moment of the chosen columns agrees. Arbitrary finite lists give all stars and prove HF. \(\square\)

For the regular setting, the last dimension statement follows because the dimension of \(X\) and the module structure are shared by all ordinary competitors. Fiber rank is preserved by the word isometry and its inverse, localized by the base multipliers. Dimension equal to that of \(X\) would give a finite cover and the same finite-support stopping argument. Dimension one above it was just handled. In particular for BH the rank-four module on the circle excludes a smooth surface realization independently of the explicit seventh-frequency contradiction in BD.

### 4.4. Sharpening the stopping rule to four and recovering all trees

The bound \(2d\) above has a stronger replacement. Under HF there is a finite Riemannian cover \(X_*\to X\) of degree **exactly the fiber rank \(h\)**, with smooth positive density \(\rho_*\), such that \(H\) is precisely the pullback of its full \(L^2\) space. Thus against competitors in any dimension **four arms suffice for every tree**. When \(\rho_c\) is constant the ordinary minimum is \(\dim X\), and otherwise it is \(\dim X+1\). We give the details because coarea alone would not imply the assertion about the whole word space.

Let \(B\to X\) be a connected finite normal cover trivializing the component cover \(\widehat X\to X\), obtained by the kernel of its sheet permutation action. Each sheet supplies a finite covering \(s_i:B\to\widehat X\). The component cover is connected since \(M\) is connected. Set \(r_i=\sqrt{\rho_c\circ s_i}>0\) on \(B\). In half-density coordinates over the labeling cover the generator becomes the componentwise operator
\[
                \Delta_B-\operatorname{diag}(V_i),\qquad
                              V_i=\Delta_B r_i/r_i .
\]
The unit vector section is \((r_i)\) up to a common constant normalization. Call two indices equivalent when \(V_i=V_j\) identically on \(B\). Then \(r_i=r_j\). Indeed \(r_i/r_j\) solves the divergence equation with density \(r_j^2\), so is constant by integration by parts on connected \(B\). The two squared integrals agree since both sheet maps are covers of the same degree. Positivity fixes the ratio. Equivalence is preserved by deck permutations. Taking the classes as sheets gives an intermediate finite cover \(X_*\), and the common \(r_i^2\) descends to a smooth positive density \(\rho_*\).

In this gauge the reached subspaces in the finite sheet space are parallel by the horizontal commutator argument of §4.1. Thus they give a single subspace \(W\subset\mathbb R^d\) over \(B\). The fiberwise projection onto \(W\) commutes with all the diagonal matrices \(\operatorname{diag}(V_i(b))\). Indeed it commutes locally with the conjugated generator on smooth sections supported in each trivializing chart and is constant there, so the pure \(\Delta_B\) term cancels. These diagonal matrices separate the finitely many equivalence classes. Their joint polynomial calculus gives each class projection. Applying those projections to the strictly positive unit section, constant inside each class, shows that \(W\) contains all class indicators. Conversely the class-constant sections are invariant under the conjugated heat and base multipliers and contain the unit. Hence \(W\) is exactly the class-constant space. This proves the asserted rank and word-space description, including smooth pushforward heat on \(X_*\). The normal-cover argument did not assume that the original component cover was normal.

With four arms the squared error of \(J(uv)-(Ju)(Jv)\) vanishes for any smooth functions from the recovered full weighted cover, since \(u,v,uv\in H\) and their smooth column approximations are available. This gives multiplication on that full smooth algebra. The unital map is pullback by a smooth map into \(X_*\): pointwise characters on a compact smooth manifold are evaluation, as follows by the finite common-zero argument applied to sums of squares in their kernels. Smooth embedding coordinates give smoothness. The generator and cometric identities then give a marked Riemannian submersion intertwining the weighted generator, hence all tree identities.

For the ordinary minimum, a dimension-\(\dim X\) competitor would be a finite local isometry to \(X\), so its base heat would be unweighted and its reached space would have rank one. If \(\rho_c\) is nonconstant this is impossible. When \(h>1\) the ranks already differ. When \(h=1\), all \(r_i\)'s are equal as functions and \(\rho_c\) comes from a nonconstant base density, whose drift on the base multipliers cannot agree with unweighted heat. If \(\rho_c\) is constant, unweighted \(X\) itself realizes the law. This gives the claimed dichotomy. \(\square\)

### 4.5. In fact ordinary words suffice in HF, even against higher-dimensional competitors

There is a second mechanism stronger than the four-arm argument. It rules out arbitrary isometric mixing of the sheets of \(X_*\) by comparison with ground states on connected fibers.

**Theorem HG.** Let a connected finite Riemannian cover \(X_*\to X\) carry a smooth positive weight and basic likelihoods separating \(X\) by their gradient algebra. Suppose its ordinary reached space is all of its weighted \(L^2\). Then **ordinary words at one tick** force any closed connected ordinary smooth heat competitor to be a unique marked Riemannian submersion onto the weighted cover, intertwining its weighted Laplacian. In particular every tree agrees. HF is an instance by §4.4.

**Proof.** Use a connected normal labeling cover \(B\to X\) and on it the positive square roots \(r_i\) of the sheet densities as above. Their potentials \(V_i=\Delta_B r_i/r_i\) are pairwise distinct as functions, since otherwise the class-constant argument would give a proper reducing space containing every word. For any distinct pair
\[
                  \int_B (V_i-V_j)r_i r_j\,d\operatorname{vol}_B=0
 \tag{HQ12}
\]
by symmetry of the base Laplacian. Therefore neither potential is everywhere less than or equal to the other.

Let \(p':N\to X\) be the recovered submersion on the competitor, with word isometry \(J\) from the full weighted cover. Take local half-density coordinates over the labeling cover, using base Riemannian volume in both spaces and incorporating the remaining densities in the fiber spaces. Thus on the reference the unit section has entries \(r_i\), up to a common positive constant. On the competitor the unit is likewise strictly positive. Fiberwise localization, integration of the horizontal half-density identities and subtraction of the horizontal squares hold just as in §4.1. Consequently along **any** path in \(B\) the images \(\chi_i\) under \(J\) of the constant unit basis in the half-density sheet coordinates are transported by the half-density pullbacks of fiber diffeomorphisms. These are local sections, justified by first cutting off on a base chart; invariance of the half-density rule allows concatenation. At all points the positive unit on the competitor is the combination \(\sum_i r_i\chi_i\), up to the common normalization.

On a chart in \(B\) take an orthonormal frame \(W_a\). The reference vertical remainder after subtracting the lifted half-density squares has the diagonal values
\[
               C(b)-V_i(b),\qquad
       C=\Delta_B-\sum_a(W_a+\operatorname{div}_B W_a/2)^2 .
\]
Here \(C\) denotes a scalar potential because the second-order divergence terms cancel. The competitor remainder on a fiber is the intrinsic Laplacian plus a smooth scalar potential, or its unitary half-density form. It has the vectors \(\chi_i\) as eigenvectors with the displayed eigenvalues. On any connected component of a fiber let \(I\) be the indices for which \(\chi_i\) does not vanish identically there. This set is nonempty and unchanged when that component is transported along a path, since the transport maps are weighted diffeomorphisms.

On the component, the **largest** eigenvalue of the nonpositive-sign Schrödinger operator is simple and has a strictly positive eigenfunction, by positivity improvement of the scalar heat on a connected closed manifold with bounded potential. This is immediate as well on a point component. The positive linear combination representing the unit cannot be orthogonal to that eigenfunction. Thus the largest eigenvalue is \(C(b)-\min_{i\in I}V_i(b)\). If two indices share this minimum, their restrictions are nonzero proportional sections there. This proportionality persists, with the same ratio, under transport along every path in \(B\), so at every endpoint the two corresponding eigenvalues must agree. That contradicts distinctness of the potentials as functions.

There is therefore a unique minimizing index in the fixed set \(I\) at every point along any path. It cannot change by continuity. All points of \(B\) can be reached, so if \(I\) contained a second index, the first potential would be less than it everywhere, contradicting (HQ12). This proves \(|I|=1\) on every component. Undoing the half-density changes and using unitality shows that the word isometry is literally evaluation on the corresponding sheet there.

The selection is smooth locally, since the sheet sections are smooth after a base cutoff and yield the indicators of the chosen components. They patch to a map \(N\to X_*\) over \(X\) by the intrinsic evaluation rule. The generator acts by pullback on every smooth function, so the product rule gives a Riemannian submersion and the remaining drift is exactly the required one. Conversely any such submersion with the pulled mark gives all trees by recursion. Word density gives uniqueness. \(\square\)

Thus the \(2d\)-order interpolation proof and the four-arm algebra proof above are independent sufficient routes, with neither number needed for identification in the final classification. A regular one-dimensional hidden fiber with finite word rank permits no change in the star hierarchy at fixed ordinary law.

## 5. Removing the finite-rank hypothesis on regular circle fibers

**Theorem HC.** Let \(\pi:M\to X\) be a smooth Riemannian submersion of closed connected manifolds with one-dimensional fibers, and let the smooth basic likelihoods separate \(X\) through their gradient algebra. Against arbitrary closed connected ordinary smooth heat competitors with continuous likelihoods in common units, **stars through order four determine all finite tree tests**. All branch records may have positive integer waits at one tick. Neither cyclicity nor finite rank on the reference is assumed. In particular a regular codimension-one realization cannot produce the unbounded hierarchy of BH.

We use the following dichotomy. Work at a fixed fiber \(Y=M_{x_0}\), a finite union of circles. For every horizontal path \(\gamma\) from \(x_0\), write \(F_\gamma\) for the transport diffeomorphism and \(g_\gamma\) for the pullback of the endpoint's intrinsic fiber metric. Write
\[
       K=\bigcap_\gamma\operatorname{Isom}(Y,g_\gamma),
       \qquad A=\text{averaging over }K .
\]
The intersection includes the constant path. Let \(\Pi_0\) be the restriction of the word projection to this fiber as in §4.1. Then
\[
  \Pi_0\le A,\qquad
        \text{either }\operatorname{rank}\Pi_0<\infty
        \quad\text{or}\quad \operatorname{rank}(A-\Pi_0)<\infty .
 \tag{HQ13}
\]
Thus the possibly invisible symmetries must first be removed before asserting finite codimension.

### 5.1. Reduction by the common metric symmetries

The groups \(K_x=F_\gamma K F_\gamma^{-1}\) are well defined at each endpoint because all horizontal loop maps normalize \(K\). They are smoothly identified locally by choosing smooth path families. Their averaging projections give a smooth operator on smooth functions, commuting with base multipliers and horizontal transport, and commuting with the heat by the horizontal and vertical energy decomposition in [FC §1.2](family.md). Indeed conditional Haar averaging is self-adjoint in induced fiber volume, commutes with intrinsic fiber Laplacians and with the ordinary horizontal derivatives by conjugacy. Include a base partition on local frames when integrating these two energy terms. Thus the projection fixes all word columns since it fixes the unit. This proves \(\Pi_0\le A\).

Restrict \(K\) to the subgroup acting independently by common orientation-preserving rotations on each circle. In arclength at the constant path these are precisely the period groups of the transported cometric coefficients. The subgroup so defined is normal under horizontal transports, since conjugacy preserves the sign of the degree of a circle map. The monodromy is transitive on components, by connectedness of the total space and local triviality of the bundle. Hence if any component has all rotations, all do, and the invariant space has finite dimension. Otherwise each rotation group is finite cyclic of the same order \(h\ge1\).

We can divide out these rotations. Locally identify the groups by transport from a fixed fiber. Their maps on nearby fibers are parallel: if one compares two choices of transport through sufficiently short varying paths, their difference is a conjugation of a finite group depending continuously on the path, hence locally constant and the identity for the initial path. Thus each local rotation acts by an isometry of the total space above a small base chart. It preserves the fiber metric and sends horizontal lifts to horizontal lifts. The quotient by the orbits has the smooth structure of a local finite free quotient on every one of the component boxes. The resulting finite covering is a local isometry with \(h\) preimages, so the normalized probabilities match. The marks and word space descend isometrically. Every common isometry on these shorter circles lifts to one of the original circles: lift the arclength isometry between two shorter circles to their equal-degree covers, then use the pullback identity for every transported metric. Hence the full invariant spaces correspond too. We may assume from now on that on each circle the transported cometric coefficients have no common proper period. The full common group \(K\) is then finite, since between any two components there is at most one arclength isometry of each orientation preserving all transported metrics.

### 5.2. The limiting projection at large frequencies

As in §4.1, \(\Pi_0\) commutes with every transported vertical operator \(B_\gamma\) from (F2) in [FC](family.md), including \(B_0=\partial_s^2+V\) in component arclength, with \(V\) bounded. On a component \(i\) put \(\Lambda_i=(2\pi/L_i)\mathbb Z\) for its frequency lattice and \(a_i^\gamma(s)>0\) for the leading coefficient of \(B_\gamma\). We modify the simultaneous-frequency argument of FC to handle **arbitrary** large carriers, without arithmetic restrictions on the component lengths.

Choose a sequence \(\lambda_\nu\to\infty\) in one fixed component's positive frequency lattice. For every \(i\) let \(\lambda_{\nu i}\) be a nearest lattice point to \(\lambda_\nu\), consistently for equal lengths. Pass to a subsequence so \(\lambda_{\nu i}-\lambda_\nu\to\delta_i\) for each \(i\). At each fixed offset \(p\) belonging to \(\bigcup_i(\delta_i+\Lambda_i)\), consider the normalized modes
\[
      e_{\nu i\sigma p}(s)
        =c_i\exp(i\sigma(\lambda_{\nu i}+p-\delta_i)s),
       \qquad \sigma=\pm1,\qquad p-\delta_i\in\Lambda_i .
\]
The constant \(c_i\) is the normalization for total fiber volume. Each mode is supported on its indicated component. For any fixed finite set of offsets these form an orthonormal family for large \(\nu\). The residual of \(B_0+(\lambda_\nu+p)^2\) on the span at this offset is \(o(\lambda_\nu)\) on unit vectors. Outside the indicated span the absolute values of the eigenvalues of the shifted free operator \(\partial_s^2+(\lambda_\nu+p)^2\) are \(\ge c_p\lambda_\nu\) for large \(\nu\). Indeed every component has fixed lattice spacing and limiting offset set. Commuting \(\Pi_0\) through the residual and subtracting the bounded potential shows that the images lie within \(o(1)\) of this span. By diagonal extraction their compressed matrices converge at all offsets to self-adjoint projections \(T(p)\), since the component off the span tends to zero in norm.

Identify the limiting Hilbert space with two copies of each circle, in coordinate \(r=\sigma s\), with Fourier modes \(c_i e^{i(p-\delta_i)r}\) on each copy. The projection \(T=\bigoplus T(p)\) commutes with translations multiplied on each component by the scalar phase \(e^{i\delta_i t}\) at time \(t\). It also commutes with the multiplication operators
\[
                       (a_i^\gamma(\sigma r))_{i,\sigma}
                             \qquad\text{for every }\gamma .
 \tag{HQ14}
\]
Indeed apply the commutator with \(B_\gamma\) to any two fixed offsets, divide by \(-\lambda_\nu^2\), and move derivatives onto the pure modes by symmetry before taking limits. The leading coefficient remains, with opposite signs giving a vanishing oscillatory integral and equal signs canceling the common carrier, precisely as in (F4). Twisted translations conjugate (HQ14) to ordinary translates of its symbols, so all of those commute with \(T\) as well.

### 5.3. Why only two limits occur

Group the components into classes according to the existence of an arclength isometry preserving every transported metric. Label the arclengths in each class by using one such isometry from a representative. If a common reflection on the representative exists, choose the origin at one of its fixed points. Thus all common isometries in these coordinates use \(s\mapsto s\) or \(s\mapsto-s\) between equal circles. Indeed two different maps of the same sign would give a forbidden common rotation. Any such matching between two components can be completed to an element of \(K\) by inverse exchange and the identity on the rest.

The joint profile
\[
                   r\longmapsto
                    (a_i^\gamma(\sigma(r+t)))_{\gamma,t}
\]
is injective on each oriented copy by the absence of smaller common periods. Two profiles on different copies with an equal value somewhere have the same least positive period, hence the same circle length, and the equality produces an isometry matching all the transported metrics by translation in the \(r\)-coordinates. Thus in the chosen coordinates the profiles either have disjoint images or are identical. The latter copies form exactly one orbit of the induced \(K\)-action on the oriented copies. All such copies have the same \(\delta_i\).

In the limiting Fourier coordinates, \(A\) acts by ordinary averaging of the copies in each orbit, pointwise in \(r\), because its arclength maps are \(s\mapsto\pm s\) without translation. Thus \(T\) is dominated by that projection. The translated symbols separate the copies modulo that averaging and separate all points within the remaining circles. By compactness and Stone–Weierstrass, on the averaged subspace \(T\) commutes with every continuous multiplier on this disjoint union of circles. On each it is consequently multiplication by an essentially bounded function, as is seen by applying it first to \(1\) and then to arbitrary continuous functions and using boundedness. Commuting with all the twisted translations forces this multiplier to be constant. Its constant is zero or one by idempotence. In the absence of a reflection the two orientations give two such circles for one class, and their constants agree because the original projection is real. Complex conjugation of the original pure modes exchanges the two signs with the same offset, so this equality survives passage to the limit.

For one chosen component class, each sequence of positive frequencies on that component going to infinity therefore has a subsequence on which \(\Pi_0\) on those modes approaches either zero or \(A\), and has the **same** alternative at the next frequency, by taking offsets \(0\) and \(2\pi/L_i\). To see why this excludes alternating subsequences, consider
\[
                 t_n=\frac{\langle \Pi_0 e_n,e_n\rangle}
                               {\langle A e_n,e_n\rangle},
\]
where \(e_n\) are the normalized positive Fourier modes of a single component. The denominator is a fixed positive constant for \(n\ge1\). Every subsequence has a further one on which \(t_n,t_{n+1}\) tend to the same member of \(\{0,1\}\). Thus the distance to that two-point set and the successive differences tend to zero, which forces convergence to one of the two points. All components in the class have the same alternative by the averaging constraint. It follows that
\[
               \|(\Pi_0-Q)e_n\|\longrightarrow0
\]
on each component and for either sign, where \(Q\) equals \(A\) on the classes with limit one and zero on the rest.

In fact \(\Pi_0-Q\) is compact. The commutator \([\partial_s^2,\Pi_0]=-[V,\Pi_0]\) is bounded. For an input of absolute frequency \(\lambda\), the output of \(\Pi_0\) outside absolute frequencies within one unit of \(\lambda\) therefore has norm \(O(\lambda^{-1})\). These discarded columns are square summable over the finite union of circles, hence give a Hilbert–Schmidt operator. The remaining matrix of \(\Pi_0-Q\) has a bounded number of entries per row and column, and the column norms tend to zero. It is compact by truncation and the Schur bound.

Horizontal loop transports normalize \(K\) and permute the component classes, hence preserve the averaging projection and permute its class projections by conjugation of the corresponding unitary half-density pullbacks. More explicitly, the transport Jacobian is constant on \(K\)-orbits since both endpoint group actions preserve fiber volume. The original \(\Pi_0\) commutes with each loop transport. Thus \(Q\) differs from each such conjugate by a compact operator. A nonzero difference of the indicated class projections cannot be compact since every averaged class has infinite dimension. Transitivity on components now makes the choice of zero or one common to all classes. In the first case \(\Pi_0\) is a compact projection, and in the second \(A-\Pi_0\) is a compact projection. This proves (HQ13).

### 5.4. Products and the positive cone in the cofinite case

The finite-rank case is already settled by HG. In the other case write \(\mathscr A\) for the smooth functions invariant under the fiber groups \(K_x\), and \(H^\infty=H\cap C^\infty(M)\). There are two useful facts:
\[
 \begin{split}
       \mathscr A&=\operatorname{span}\{uv:u,v\in H^\infty\},\\
 \overline{\operatorname{cone}\{u^2:u\in H^\infty_{\mathbb R}\}}^{L^2}
                   &=(A L^2(M))_+ .
 \end{split}                                                        \tag{HQ15}
\]
Here \(A\) also denotes the total averaging projection. To verify this, the fiberwise complement \(A-\Pi\) has constant finite rank by horizontal transport. Its fiber ranges have smooth bases, by extension and restriction of smooth vectors as in §4.1, since both projections preserve smooth functions. Locally these bases can be chosen smoothly in the base by transport including the half-density weights. Equivalently the conditions for membership in \(H^\infty\) among invariant smooth functions are finitely many smooth fiber integrals on each base chart.

Fix a basepoint and any finite orbit of the fiber group. Choose two disjoint finite collections of other orbits such that in each collection the values of the complement basis at the chosen points give an invertible matrix. This is possible by independence of the continuous functions off any finite set. By small invariant bumps about these two collections we obtain two systems of test functions, each giving an invertible matrix of moments against the complement. Shrink the base chart so these systems with disjoint supports, continued by local transport, remain invertible and away from a neighborhood of the initial orbit. For rank zero there are no corrections to make. Subtracting a smooth linear combination of either system from a locally supported invariant smooth function therefore corrects all the moments. For functions with support in the interior of the base chart this construction extends by zero. In particular **every smooth invariant germ can be matched by a member of \(H^\infty\)** near any specified orbit, by a cutoff and one such correction.

To express a smooth invariant function supported in a sufficiently small orbit neighborhood as a product, correct it with the first system. Correct a cutoff equal to one on its support with the second system, with the original cutoff avoiding the first correction. The corrected product agrees with the initial function everywhere since the correction supports are disjoint. A finite invariant partition of unity yields the first line of (HQ15). The partition can be obtained by averaging and normalizing nonnegative bumps on saturated charts.

For the second line, on a patch over which the local finite quotient of each circle is regular take a smooth compactly supported real invariant function \(u\) and a smooth invariant local fiber coordinate \(s\) on its support. The complement projections of \(u\cos(ns)\) and \(u\sin(ns)\) tend to zero uniformly by integration by parts in the fiber variable against the finitely many local smooth basis functions. Thus the sum of the two squared word projections converges uniformly to \(u^2\). Such squares suffice in \(L^2\). The only excluded points in each fiber quotient are reflection endpoints, a null set. Smooth invariant functions on the regular patches are dense there by ordinary chart approximation. For example approximate square roots of nonnegative \(L^2\) functions in \(L^4\), using nonnegative partitions of unity and then approximating each localized square root separately. This proves the second assertion.

### 5.5. Four-arm transfer of the whole tree law

Let \(J\) be the word isometry to a smooth competitor. The four-arm identity gives an isometry on (HQ15),
\[
         J_2:\ A L^2(M)\longrightarrow L^2(N),
                          \qquad J_2(uv)=(Ju)(Jv)
                       \quad (u,v\in H^\infty).
\]
All terms are justified by smooth column approximation as for (HQ1) at zero internal time. This fixes \(1\) and extends \(J\). The second line of (HQ15) implies positivity of \(J_2\). Hence it is multiplicative on \(\mathscr A\). In detail a real smooth \(v\) there gives \(J_2(v^2)\ge (J_2v)^2\) by applying positivity to \((v-c)^2\) for rational \(c\). The integrals agree by the unital isometry, so equality holds. Polarize. The first line of (HQ15) ensures all these images are smooth, so the identities are pointwise.

At every competitor point the character on \(\mathscr A\) is evaluation at one orbit upstairs. Indeed if no point on \(M\) represents the character, take a finite collection of kernel functions with no common zero by compactness. The sum of their squared moduli has an inverse in \(\mathscr A\), impossible. The orbit is unique by invariant separation, using base functions and local invariant bumps. These evaluations vary continuously into the compact orbit quotient, since smooth invariants separate and their images are continuous.

It remains to prove heat intertwining; star comparisons gave no internal heat edge. For any \(v\in\mathscr A\) and any specified orbit choose \(u\in H^\infty\) agreeing near that orbit by §5.4. Then \(J_2v=Ju\) near the corresponding competitor point. Also \(\Delta_M v\in\mathscr A\), since \(A\) commutes with heat, and \(\Delta_M v=\Delta_M u\) near the orbit. Thus at that competitor point
\[
              \Delta_N J_2v=\Delta_N Ju=J\Delta_Mu=J_2\Delta_Mv .
\]
This proves the generator identity everywhere, and spectral expansion on invariant smooth eigenfunctions gives heat intertwining. The positive isometry and pullback preserve the marks and all recursive products. Consequently all tree tests agree. This finishes HC. \(\square\)

**Dimension consequence.** Whenever the measured gradient algebra recovers a smooth regular \(r\)-dimensional submersion base and one fixed ordinary law allows first star discrepancies at arbitrarily large orders among its realizations, care is needed about the reference. HC excludes any realization of dimension \(r+1\) whose **own** quartet-star data are shared by competing realizations with a first discrepancy later. It does not by itself exclude a distinct lower-dimensional model giving only the ordinary words and already failing four-arm tests. In the finite-rank case HG does exclude even such an ordinary model.

## 6. An intrinsic cone criterion from two-level branching

The argument has a version requiring no dimension, regularity or submersion information about the target geometry. We give it for stationary heat laws and for any other stationary reversible latent model with the indicated common self-adjoint positive spectral calculus. For a single tick one can simply work with all nonnegative integer times, including zero.

**Theorem HK.** Take the four-leaf probabilities with two pairs of ordinary branches and arbitrary positive connecting heat waits, with all marginals. On the real Hilbert space reconstructed from these probabilities form the closed cone of **heat-evolved squares of signed ordinary columns** as specified below. If this cone is self-dual in that space, the data determine all trivalent tree tests and indeed all finite tree tests. With no connecting edge, the corresponding four-arm star cone being self-dual suffices to determine all stars, without a heat-invariance claim. Both are intrinsic sufficient tests.

Let \(V\) be the formal real span of ordinary root-conditional branch columns including the unit, with null relations read from the measurements. Use formal generators
\[
                [s;u,v],\qquad u,v\in V,\qquad s\ge0,
\]
and the Gram matrix
\[
        \langle[s;u,v],[t;z,w]\rangle
                   =\langle uv,P_{s+t}(zw)\rangle.
\]
Each entry is the stated two-pair experiment by linear combinations and reversal. For smooth heat, even a fixed positive tick suffices for arbitrary real times and \(s+t=0\) by spectral continuation on the internal edge, since the heat has trivial kernel. The ordinary columns themselves may be taken at that tick, and all measured marks at zero wait are obtained by continuation in the pendant slots or by bounded smoothing limits. In detail, varying a single edge with the others fixed gives a signed spectral moment of a heat step between bounded conditional functions. Positive powers determine the signed measure off zero and hence all nonnegative times. Repeat one edge at a time. For a general discrete-time model rather than smooth heat, include the zero-time tests explicitly unless spectral continuation is justified.

Take the quotient by the Gram null space and complete to \(\mathcal K_2\). The unit is \(\mathbf1=[0;1,1]\). Shifting the time label gives the contraction \(P_a[s;u,v]=[s+a;u,v]\). Define
\[
 \mathscr C_2=\overline{\operatorname{cone}}\{[s;u,u]:s\ge0,\ u\in V\},
 \qquad
 \mathscr C_2^\vee=\{h:\langle h,c\rangle\ge0\text{ for all }c\in\mathscr C_2\}.
 \tag{HQ16}
\]
The test is \(\mathscr C_2=\mathscr C_2^\vee\). In the star variant omit all \(s>0\), use the four-arm Gram matrix and do not define the shifts.

**Proof.** In any realization the constructed space embeds isometrically as the closed span of \(P_s(uv)\), and the cone is contained in the pointwise nonnegative functions. Let \(c\) be the metric projection of \(h\) onto \(\mathscr C_2\). The projection identity on a closed convex cone gives \(c-h\in\mathscr C_2^\vee\), \(\langle c,c-h\rangle=0\). Under self-duality both functions are nonnegative and orthogonal, so have disjoint support. Hence
\[
                              h_+=c .
\]
In particular the space is a closed function lattice and the cone is its entire positive part. This argument simultaneously recovers the same lattice operations in **every** realization.

Boundedness \(-M\mathbf1\le h\le M\mathbf1\) is intrinsic to this order. For bounded \(h\) the functions \((h-u\mathbf1)_+\) and linear combinations recover all continuous piecewise-linear functions of \(h\). Uniform interpolation of the square on \([-M,M]\) gives \(h^2\) in \(\mathcal K_2\), exactly its pointwise square in every realization. Polarization recovers every bounded product. The measured marks are bounded members, represented by \([0;u,1]\), and the time shifts preserve boundedness. Starting from the leaves, multiply the incoming bounded functions, include the local mark when needed and apply the prescribed shift on the parent edge. Pair the final root function with \(\mathbf1\). This computes any finite tree. For a star all factors are ordinary columns and the shifts between products are unnecessary. This proves HK. \(\square\)

**Where the test passes and where it fails.** If the initial reached space already equals a full basic \(L^2\) algebra preserved by heat, and the bounded basic square roots can be approximated in \(L^4\) by \(V\), the test passes. For compact smooth heat one may first smooth in heat time and approximate the smoothings uniformly by ordinary columns using a fixed positive inverse-window preparation. More generally in HC the two parts of (HQ15) imply the test passes even for the star version. To pass from \(H^\infty\) to ordinary columns use their uniform approximability by finite spectral approximation and heat smoothing. The heat-evolved cone in that case stays inside the same invariant space and contains the entire positive cone by time zero.

In contrast BH fails the **star** test for every admissible \(w\), since through order four equality permits disagreement at higher orders. Even the corresponding two-pair cone criterion is only sufficient; HQ uses unitary horizontal transport followed by a conditional variance identity and does not assume this self-duality. Thus the criterion makes a checkable structural assertion on the measured Gram completion, without asserting that it is necessary in all identifiable families.

### 6.1. Exact finite-rank criterion and a strict gap between cone recovery and identification

**Theorem HJ.** In the regular-submersion setting of HF, with **any** fiber dimension and finite word rank over \(X\), the following are equivalent:

1. The cone (HQ16) is self-dual.
2. Its version with only star data is self-dual.
3. Every smooth reached function is constant on each connected component of every fiber.
4. The word space is the full pullback of a weighted finite Riemannian cover \(X_*\to X\) whose degree equals the fiber rank, with generator intertwining on that entire cover.

Thus for this class the cone test, with or without the central heat edge, is equivalent to the finite-cover description. Condition 4 implies that ordinary words alone determine every tree by HG. Conversely, BH violates condition 3 and therefore fails **both** cone tests even though HQ identifies the entire tree law from its quartet probabilities.

**Proof.** Suppose 3 holds. The lift and smoothing arguments of §4.1 show that every fiber vector in the reached space is constant on components. In particular transport of the unit by the lifted half-density flows forces the fiber Jacobian of any horizontal transport to be constant on each connected fiber component. The calculation of §§4.3–4.4 is now independent of the fiber dimension: replace component arclength by component volume, and use precisely the same divergence and weighted finite-cover proof. This gives 4. Conversely 4 yields both cone tests by the smooth approximation in HK.

To prove necessity, let \(d=\dim M\), \(r=\dim X\), \(k=d-r\) and use conditional normalized fiber volumes \(\mu_x\). For all smooth reached \(u\),
\[
                |u(y)|^2\le C\int_{M_x}|u|^2\,d\mu_x,\qquad
                                x=p(y).
 \tag{HQ17}
\]
A finite orthonormal basis on each fiber varies smoothly on base patches by half-density transport from the starting fiber, as in §4.1. Its sum of squared pointwise norms is uniformly bounded by compactness. This proves (HQ17). The same estimate applies to bounded ordinary columns, or to their almost-everywhere representatives, by fiberwise passage to limits.

For nonnegative measurable \(\psi\), uniformly in \(s\ge0\),
\[
      \sup_x\int_{M_x}P_s\psi\,d\mu_x
                        \le C'\sup_x\int_{M_x}\psi\,d\mu_x .
 \tag{HQ18}
\]
At zero the inequality is immediate; beyond a fixed positive time it follows by a bounded heat kernel. For \(0<s\le1\) use the ordinary Gaussian upper bound \(Cs^{-d/2}e^{-d_M(y,z)^2/(Cs)}\). Uniformly in the center, the volume of a fiber portion in an ambient ball of radius \(R\le1\) is \(O(R^k)\) by finitely many smooth product charts and the compactness of the submersion. Normalization costs a bounded factor since the volumes are positive continuous functions on the compact base. Splitting the exponential and summing distance annuli in \(y\in M_x\) therefore bounds the integrated kernel at \(z\) by
\[
                C''s^{-r/2}e^{-d_X(x,pz)^2/(C''s)} .
\]
This has bounded integral on the base against its smooth positive pushforward probability, giving (HQ18).

From (HQ17)–(HQ18) and self-adjointness every nonnegative generator \(g=P_s(u^2)\) of the cone obeys
\[
       \int_M \mathbf1_E g\,d\mu_M
           \le C_0\big(\sup_x\mu_x(E)\big)\int_M g\,d\mu_M
 \tag{HQ19}
\]
for each Borel set \(E\), with one constant independent of the choices. This passes to the closed cone by linearity and \(L^2\) convergence. The same holds for the star cone.

If 3 fails, take a real smooth reached function \(u\) nonconstant on a component of \(M_{x_0}\). There is a value \(t\) in the interior of its range there which is a regular value on the entire compact fiber, by Sard's theorem. Thus \(\mu_{x_0}(|u-t|\le 2\epsilon)\) tends to zero. By continuous integration of a smooth cutoff of \(u-t\) and shrinking the base neighborhood \(U\ni x_0\), one can make
\[
                  E=\{p\in U,\ |u-t|<\epsilon\},\qquad
                  C_0\sup_x\mu_x(E)<1 .
\]
Both Gram spaces contain \(u\), constants and smooth base functions. If either cone were self-dual, its space would be a lattice with that cone as its whole positive part, by the projection argument of HK. It would therefore contain in its cone
\[
                   g=\min\big((\epsilon-|u-t|)_+,\ h\circ p\big)
\]
for a nonnegative smooth base bump \(h\) supported in \(U\) and positive at \(x_0\). This is nonzero, continuous and supported up to its zero set in \(E\), contradicting (HQ19). Hence either test implies 3. This proves HJ. \(\square\)
