# A single four-dimensional heat experiment with an infinite hierarchy of root tests

## 1. Statement

All branches start at one unobserved point of a closed connected ordinary heat manifold sampled from probability volume. Given the point, run independent heat and likelihood experiments, with arbitrary positive initial waits and arbitrarily long finite records on each branch. An order \(p\) root test means any such joint probability on at most \(p\) branches. Times may be restricted to positive multiples of a fixed tick.

**Theorem BH.** There is one fixed real analytic binary experiment on a closed four-manifold and a family of analytic metric changes, all retaining the same observation function, with these properties.

1. All ordinary stationary words, even at arbitrary positive schedules, are identical across the family. The coarsest marked submetry of [QW](quotient.md) is a circle, with heat word space of rank four over that circle. It is a proper subspace of the ambient \(L^2\).
2. For every integer \(K\ge3\), arbitrarily small analytic changes around the same reference give equality of **every** root test through order \(K-1\), with failure at order \(K\). A continuum of distinct order-\(K\) outcomes is possible. Thus no finite number of branches suffices even locally at this one reference, in a fixed smooth dimension.
3. Inside the family, at order \(p\ge3\) the exact tests reduce to \(2p+1\) independent linear functionals of a one-variable density, three fixed by construction. Each order after three adds exactly two. Every test at order at most \(p\) is determined for comparison within the family by taking just **one bit on each branch** with its wait independently in the first eight positive ticks. All orders together determine the density.

The order parameter counts branches from one root. It is distinct from the number of consecutive observations on a single path, and also from the depth of an iterated branching tree. Section 6 compresses the tests to \(2p-2\) actual scalar comparisons, and §7 recovers a weighted three-dimensional smooth quotient from a four-leaf tree, even though no finite star suffices. All realizing metrics here are ordinary unweighted Riemannian metrics. A volume factor is implemented by a geometric circle inside the four-manifold.

**Fixed-spacing result.** Sections 8–10 give an irreducible reversible chain with bounded jumps in three separated coordinates matching every three-arm star at sufficiently late positive waits, after one fixed choice of small contrast. The companion [two-coordinate construction BA](review-branches.md) sharpens this upper bound for BH to the mixed-time reversible minimum. Four arms forbid *any* countable root for every nonconstant continuous observation of ordinary heat.

**Arbitrary manifolds and clocks.** Sections 11–13 prove the sharp countable-root threshold at every positive tick. With strictly positive smooth marks the whole experiment admits a countable reversible realization of every trivalent network, including cycles, without a jump cap. Section 14 proves that closing the networks determines the entire smooth geometry and excludes locally finite countable placements, already at a single tick, even without marks. With nonconstant continuous marks, §15 needs just the balanced binary four-leaf tree to rule out even one finite positive-mass transition row, including for directed chains.

## 2. An analytic realization of a rank-four space

Take \(M=S^1_x\times S^2_q\times S^1_\theta\) with angle periods \(2\pi\), unit vector \(q=(q_1,q_2,q_3)\), round sphere metric \(g_0\), and round sphere probability \(\sigma\). Write \(t=q_3\), which is uniform on \([-1,1]\). Let \(w(t)>0\) be a polynomial sufficiently close to \(1\), subject to
\[
       \int_{-1}^1 (w(t)-1)t^j\,dt=0,\quad j=0,1,2.              \tag{BH1}
\]
Thus \(w\,d\sigma\) has the same moments through degree two in \(q\) as \(\sigma\), by axial symmetry. The reference is \(w=1\). Smallness will be specified by positivity of a smooth cometric below and always holds for sufficiently small perturbations in any fixed finite-dimensional polynomial space.

Set
\[
 \alpha=1/10,\qquad a(x)=\alpha(\cos x,\sin x,1),\qquad
 f(x,q)=1+a(x)\cdot q,\qquad
 \beta=(3I-aa^\top)^{-1}(2a-a''),\qquad c=a\cdot\beta=5/298 .
\]
In the rotating frame \((e_r,e_\varphi,e_3)=((\cos x,\sin x,0),(-\sin x,\cos x,0),(0,0,1))\), write \(\beta=b_r e_r+b_z e_3\) with \(b_r=(3+c)/30,\ b_z=(2+c)/30\). In particular \(f>0\) and \(1+\beta\cdot q>0\).

### 2.1. A trace-free correction

We need a positive symmetric cometric \(G_x\) on the two-sphere for which the divergence form operator \(L_x=w^{-1}\operatorname{div}_0(wG_x d\,\cdot\,)\) satisfies
\[
        L_xq_i=\beta_i-2q_i-3(\beta\cdot q)q_i.                  \tag{BH2}
\]
All differentiations here are on the round sphere at fixed \(x\). Take
\[
   G_x=(1+\beta\cdot q)g_0^{-1}+T_x/w,\qquad
   \operatorname{tr}_0 T_x=0,\qquad
   \operatorname{div}_0 T_x=-(1+\beta\cdot q)\nabla_0 w .
\]
This suffices by \(\operatorname{Hess}_0 q_i=-q_i g_0\) and \(\Gamma_0(q_i,q_j)=\delta_{ij}-q_iq_j\).

Here is an explicit finite-harmonic solution for \(T_x\). Use the round metric to identify tensors and let \(J\) rotate tangent vectors by a right angle. The specified divergence \(V\) is orthogonal in round \(L^2\) to every \(\nabla q_i\) and \(J\nabla q_i\). Indeed integrate the derivative of \(w-1\) by parts. The divergence of \(1+\beta\cdot q\) times either tested field, with the scalar inside the divergence, is a polynomial through degree two. This gives the assertion by (BH1). Both \(\operatorname{div}V\) and \(\operatorname{div}(JV)\) have finite scalar harmonic expansions, by polynomiality, and no degrees zero or one. Solving the two scalar Poisson equations thus writes \(V=\sum_{l\ge2}V_l\), with \(V_l=\nabla u_l+J\nabla v_l\) for degree-\(l\) harmonics. The residual has zero divergence and curl, hence vanishes by simple connectivity and harmonicity.

For the trace-free symmetric gradient
\[
       C(V)=\tfrac12\big(\nabla V+(\nabla V)^\top\big)
                                     -\tfrac12(\operatorname{div} V)g_0
\]
one has \(\operatorname{div} C(V_l)=(2-l(l+1))V_l/2\). This follows by commuting the two derivatives, using \(\operatorname{Ric}=g_0\) and parallelness of \(J\). Thus take \(T_x=\sum_{l\ge2}2C(V_l)/(2-l(l+1))\), raising both indices. This is finite and analytic in \((x,q)\), linear in \(w-1\) for fixed \(a\), and zero at the reference. Positivity of \(G_x\) persists under small changes. This construction avoids any assumption of a formal weight on the final heat operator.

### 2.2. The metric and the word columns

Use the actual metric
\[
       g_w=dx^2+G_x^{-1}
                  +\big(w f^2\sqrt{\det_0 G_x}\big)^2d\theta^2,  \tag{BH3}
\]
where \(\det_0\) is relative to the round metric. Its volume density relative to the product volume is \(w f^2\). The normalizing constant relative to the product probability is \(Z=1+|a|^2/3\), independent of \(x,w\). The probability of a plus sign is
\[
             b(x)=\tfrac12+\tfrac14
                      \big(\cos x+\delta\cos(2x+\pi/4)\big),
                   \qquad 0<\delta<1/20 .                        \tag{BH4}
\]
All points and every metric in the family use this same probability.

For functions independent of the last circle, conjugate the ordinary nonpositive Laplacian by multiplication by \(f\), from the probability with density \(w f^2/Z\) to the measure with density \(w/Z\). By the divergence formula,
\[
 f\Delta_{g_w} f^{-1}=\partial_x^2+L_x-
                              (f_{xx}+L_x f)/f .
\]
The last term denotes subtraction of a multiplication operator. Equation (BH2) and \(3\beta=(2+c)a-a''\) give
\[
                   (f_{xx}+L_x f)/f=c-3\beta\cdot q .
\]
Consequently for \(W=\operatorname{span}_{\mathbb R}\{1,q_1,q_2,q_3\}\) the reduced vertical operator \(R_x=L_x-c+3\beta\cdot q\) acts by
\[
          R_x1=-c+3\beta\cdot q,\qquad
          R_x q_i=\beta_i-(2+c)q_i.                              \tag{BH5}
\]
The common operator \(\partial_x^2+R_x\) on \(W\)-valued functions preserves this finite fiber space under heat. For instance its smooth periodic parabolic solution, obtained in §3 by Fourier decomposition, solves the full conjugated equation there and uniqueness applies. The fiber inner product on \(W\) is fixed by (BH1). The original unit becomes \(f\) and the observation multipliers remain unchanged. Thus every root-conditional branch function is
\[
                        \frac{P(x,q)}{f(x,q)},\qquad P(x,\cdot)\in W,       \tag{BH6}
\]
with the same numerator for all \(w\). All ordinary stationary words agree, including arbitrary schedules, and so do two-branch tests.

The exact closed word span is the entire space (BH6) with \(L^2\) coefficients. To see this first recover all continuous base multipliers. The smooth scalar (BH4) has exactly two critical points: its derivative has the sign of \(-\sin x\) outside the two \(\pi/6\) neighborhoods of \(0,\pi\), and the second derivative has a fixed nonzero sign inside each. Its only preserving circle isometry is the identity, since the first harmonic requires zero translation and the second excludes reflection. At a regular point the scalar is a coordinate and the iterated gradient expressions recover the germ of its squared gradient in this coordinate by successive division by the nonzero squared gradient. Equality of those expressions at two regular points gives identical analytic germs and therefore a local, then global, circle isometry preserving the scalar. Critical points are distinguished by their values and zero gradient. The gradient algebra thus separates the circle. The heat double commutator and uniform approximation give all continuous base multipliers, and the ball identity for smooth basic gradients in [QD](quotient.md) identifies QW with this circle since the projection in (BH3) is a submetry.

On the transformed space, the first generator commutator with a smooth base function \(h\) is \(2h'\partial_x+h''\). Using sine and cosine and their derivatives recovers \(\partial_x\) on smooth reached functions. These commutators are valid on the common smooth domain by heat reduction and elliptic regularity. Starting at \(f\), obtain \(f'=\alpha q_\varphi,\ f''=-\alpha q_r\) with \(q_j=e_j\cdot q\) in the rotating frame. Then (BH5) and \(\partial_x^2q_r=-q_r\) recover the constant \(1\) since \(b_r\ne0\). Subtraction recovers \(q_3\). Basic multiplications rotate these back to the fixed basis and supply all coefficient functions by closure. The argument also works if every branch is required to start with a positive tick, since applying the injective self-adjoint heat step to the reached space gives dense range there. This proves the first claim of BH.

## 3. Eight one-bit waits provide the needed probes

In the moving basis \((1,q_r,q_\varphi,q_3)\), each Fourier frequency \(n\) in \(x\) reduces the transformed operator. Its matrix is
\[
 D_n=-n^2 I+
 \begin{pmatrix}
  -c&b_r&0&b_z\\
  3b_r&-3-c&-2in&0\\
  0&2in&-3-c&0\\
  3b_z&0&0&-2-c
 \end{pmatrix}.
                                                                    \tag{BH7}
\]
Indeed \(q_r'=q_\varphi,\ q_\varphi'=-q_r\). These matrices are Hermitian for the fixed fiber Gram matrix proportional to \(\operatorname{diag}(1,1/3,1/3,1/3)\). For \(n\ne0\) the initial coefficient \(F=(1,\alpha,0,\alpha)^\top\) is cyclic in the four-dimensional block. Applying \(D_n+n^2I\) first gives \(2in\alpha\) times the \(q_\varphi\) coordinate vector. Further applications recover successively the \(q_r\) vector, then the constant vector since \(b_r\ne0\), then the last vector by subtraction. Thus each such matrix has four distinct eigenvalues.

The spectra at \(n=1,2\) are disjoint. For a short exact verification, the monic characteristic polynomials computed from (BH7) reduce modulo seven to
\[
      z^4+3z^3-3z^2+z,\qquad z^4+z^3+3z^2+z-1 .
\]
Their gcd is one by polynomial division. The determinants are rational since the two imaginary entries occur paired, and all denominators are invertible modulo seven. Therefore the same disjointness holds over the reals.

At any fixed positive tick \(\tau\), the eight corresponding multipliers \(e^{\tau\lambda}\) are nonzero and distinct. Their positive powers \(1,\ldots,8\), meaning exponents starting at one, interpolate arbitrary values there. Within either frequency block, the real span of the iterates of \(F\) contains the constant vector and the \(q_3\) vector. Indeed one uses \(i\) times the \(q_\varphi\) vector as the real basis element for that slot in (BH7). At negative frequencies the conjugate identities hold. Applying these real polynomials in the one-tick operator to the centered likelihood gives the four actual conditional probes
\[
            \frac{\cos x}{f},\quad
            \frac{t\cos x}{f},\quad
            \frac{\cos(2x+\pi/4)}{f},\quad
            \frac{t\cos(2x+\pi/4)}{f}                              \tag{BH8}
\]
as fixed signed combinations of one-bit branch probabilities with waits between one and eight ticks. The coefficient \(\delta\) is nonzero, and every linear combination is common to the whole family. This is an exact interpolation assertion, without a conditioning estimate.

## 4. Exact branch coordinates

Write \(\mathcal P_j\) for polynomials in \(t\) of degree at most \(j\). Define
\[
   C(t)=1+\alpha t,\quad D(t)=\alpha\sqrt{1-t^2},\quad
   \Delta(t)=C(t)^2-D(t)^2,\qquad
   I_m(t)=\frac1{2\pi}\int_0^{2\pi}
                      (C(t)+D(t)\cos\varphi)^{-m}\,d\varphi .
\]
The discriminant \(\Delta\) is a strictly positive quadratic on the real line with two distinct complex roots and is relatively prime to \(C\).

For \(p\ge3\), equality through order \(p\) is precisely equality of the integrals of \(w\) against the following space in uniform interval measure:
\[
 \begin{split}
       \mathcal V_p
         &=\mathcal P_2+\sum_{m=1}^{p-2}\mathcal P_{m+2} I_m\\
         &=\mathcal P_2\ \oplus\
                \Delta^{\,5/2-p}\mathcal P_{2p-3}.
 \end{split}                                                       \tag{BH9}
\]
Take \(\mathcal V_2=\mathcal P_2\). The equality at order two just records the fixed normalization and inner products.

**Sufficiency.** The branch numerator in (BH6) is affine in the rotating sphere coordinates. At order \(l\) the root integral contains \(w f^{2-l}/Z\) times a polynomial of degree at most \(l\) in these coordinates with coefficients depending on \(x\). At fixed \(x\) average over azimuth. Odd powers of \(q_\varphi\) disappear, and even powers reduce using \(q_\varphi^2=1-t^2-q_r^2\). Substitute \(q_r=(f-C)/\alpha\). All terms of negative exponent \(-m\) in \(f\) now have coefficients of degree at most \(m+2\) in \(t\), giving the first line of (BH9). Remaining nonnegative powers after multiplication by their coefficients average to polynomials of degree at most two by the same degree bound and \(D^2=\alpha^2(1-t^2)\).

**Necessity with one bit per branch.** To test \(t^j I_{l-2}\) for \(0\le j\le l,\ 3\le l\le p\), use \(l\) probes of (BH8), including \(t\) in exactly \(j\) of them. For even \(l\) use only the first frequency. For odd \(l\) use the second frequency exactly once. The resulting integral is the desired test times \(1/Z\) and the nonzero circle mean of \(\cos^l x\) or \(\cos^{l-1}x\cos(2x+\pi/4)\). The latter is positive by the strictly positive second Fourier coefficient of an even positive power of cosine. This proves necessity from the stated finite settings.

**Dimension.** The elementary circle integral \(I_1=\Delta^{-1/2}\) follows by the tangent half-angle substitution. Differentiating \(m-1\) times in \(C\) with \(D\) held fixed gives
\[
        I_m=H_{m-1}(t)\Delta^{1/2-m},\qquad
        \deg H_{m-1}\le m-1,\qquad (H_{m-1},\Delta)=1 .
\]
Indeed modulo \(\Delta\) the next numerator equals \((2m-1)C H_{m-1}/m\), nonzero at both roots. At \(p=3\) the nonpolynomial summand is \(\Delta^{-1/2}\mathcal P_3\). At each increment multiply the old numerator space by \(\Delta\) for the new denominator, then add \(H_{p-3}\mathcal P_p\). The old space is \(\Delta\mathcal P_{2p-5}\), of codimension two in \(\mathcal P_{2p-3}\). The new term supplies both missing residues modulo \(\Delta\), proving the second equality in (BH9). The sum with \(\mathcal P_2\) is direct because the quadratic has simple roots and the exponent is a half-integer. Thus \(\dim\mathcal V_p=2p+1\) for \(p\ge3\). All these scalar linear restrictions are independent on the space of polynomial perturbations, since a continuous function annihilating every polynomial vanishes. In particular they remain independent after quotienting by the three fixed tests in (BH1).

## 5. No finite stopping order, and the exact reverse

For each \(K\ge3\), \(I_{K-2}\notin\mathcal V_{K-1}\). Its leading singularity at either complex root of \(\Delta\) is one order stronger than those previously allowed, or is the first nonpolynomial term when \(K=3\). Therefore a real polynomial \(h_K\) exists such that
\[
   \int_{-1}^1 h_K v\,dt=0\quad (v\in\mathcal V_{K-1}),\qquad
                  \int_{-1}^1 h_K I_{K-2}\,dt=1.                \tag{BH10}
\]
This is a finite linear system: increasing a monomial basis eventually gives full row rank by polynomial density. For all sufficiently small real \(\epsilon\), \(w_\epsilon=1+\epsilon h_K\) gives the valid analytic metric (BH3) and the same observations. It agrees with the reference, and with every other such perturbation, on all joint branch probabilities of orders below \(K\). The \(K\)-branch test in §4 with \(j=0\) varies linearly and nontrivially in \(\epsilon\). Thus at least one actual one-bit setting distinguishes the pair. This works around **one fixed** reference for arbitrarily large \(K\). Only the direction and size of the perturbation need depend on \(K\).

All orders determine \(w\). For instance consider the two variables \(1/f,\ t/f\) with law under the probability of (BH3). The comparison through a given order tests every joint moment of these variables through that order by (BH8) and the fixed first two moments. Their compact range gives determinacy by polynomial density. Their ratio recovers \(t\), and the positive first variable squared removes the volume factor \(f^2\). Explicitly for continuous \(h\),
\[
        \frac12\int_{-1}^1 h(t)w(t)\,dt
                 = Z\,\mathbb E_{g_w}\big[f^{-2}h((t/f)/(1/f))\big].
\]
Thus comparison at every order is equivalent within the family to equality of the density, hence of the constructed metric. This completes BH. \(\square\)

## 6. Four prescribed common waits, and just one for a first discrepancy

One does not need to vary waits inside a root test. At every **positive algebraic** tick \(\tau\) in the metric units of (BH3), take \(\delta\) positive algebraic in the given range. For example take \(\tau=1,\ \delta=1/40\). For an order bound \(p\ge3\), compare

* the probability of plus on each of three conditionally independent branches with common wait \(s=\tau,2\tau,3\tau,4\tau\),
* for each \(4\le l\le p\), the probability of \(l\) plus outcomes with common wait \(s=\tau,2\tau\).

These \(4+2(p-3)=2p-2\) scalar comparisons are equivalent within BH to *all* root data through order \(p\), and independent modulo the normalization. This is dimension-minimal among scalar probabilities on the family, since every root probability is a linear functional of \(w\) with the same normalization. Furthermore for any \(K\ge3\) the first discrepancy in BH can be chosen to occur already when all \(K\) branches wait exactly \(\tau\) and give one bit each.

### 6.1. Leading residues

Ignore the constant term of \(b\) and the common scalar \(1/4\) for the new information at each order. Expanding an uncentered outcome adds only lower-order tests at the same wait. Put \(\phi=\pi/4\). In the basis \((1,q_r,i q_\varphi,t)\), the matrix (BH7) becomes real, changing both its angular off-diagonal entries to \(2n\). Denote this matrix by \(D_n^{\rm R}\), and write
\[
 (u_n,r_n,v_n,z_n)^\top=e^{sD_n^{\rm R}}F,\qquad
 B_n=u_n-r_n C/\alpha+z_n t,\qquad n=1,2.
\]
The real numerator for the frequency-\(n\) part is
\[
   (u_n+r_n q_r+z_n t)\cos(nx+\phi_n)-v_n q_\varphi\sin(nx+\phi_n)
\]
with \(\phi_1=0,\ \phi_2=\phi\), and amplitudes \(1,\delta\).

At \(l\ge4\) the quotient of \(\mathcal V_l\) by \(\mathcal V_{l-1}\) is represented by the complex value of the new numerator at one root \(\zeta\) of \(\Delta\), since the pair of roots is conjugate. To compute it, first eliminate odd powers of \(q_\varphi\) and substitute \(q_\varphi^2=1-t^2-q_r^2\) as in §4. Only the term independent of \(f\) in the new numerator contributes modulo \(\Delta\). Equivalently put \(q_r=-C/\alpha,\ q_\varphi^2=-\Delta/\alpha^2\), then set \(t=\zeta\). Up to the nonzero factor \(H_{l-3}(\zeta)\), the new residue is
\[
 R_l(s)=\int_0^{2\pi}
        (B_1(\zeta)\cos x+\delta B_2(\zeta)\cos(2x+\phi))^l
                                                    \frac{dx}{2\pi}.
\]
This uses only evaluation of polynomials after integration, without integrating through a complex pole.

At the root, expansion of (BH7) gives
\[
    B_n(\zeta)=-2n^2 C(\zeta)s^2
       \left[1+s\left(d_n-\frac{\alpha b_r}{3C(\zeta)}\right)
                                           +O(s^2)\right],
\]
where \(d_n\) is real. Indeed the first change outside the \(q_\varphi\) slot comes from \(4n^2\alpha\) in the radial slot at the second derivative, then \(4n^2\alpha b_r\) in the constant slot at the third derivative after removing the scalar \(-n^2I\). The \(t\) slot receives no new contribution until the fourth derivative. Thus \(R_l(s)\) has leading coefficient at \(s^{2l}\)
\[
   (-2C(\zeta))^l
        \int_0^{2\pi}(\cos x+4\delta\cos(2x+\phi))^l \frac{dx}{2\pi}.
\]
The integral is positive. For odd \(l\), every nonvanishing term uses an even positive power \(2a\) of \(\cos x\) and an odd power of the other cosine. Setting \(u=2x+\phi\) replaces the first power by \(2^{-a}(1+\cos u\cos\phi+\sin u\sin\phi)^a\). Only even sine and odd cosine powers in this expansion contribute, with positive coefficients and at least one nonzero term. For even \(l\) the assertion is immediate.

Relative to its leading term, the coefficient of the next power in \(R_l(s)\) has imaginary part
\(-l\alpha b_r\,\Im(1/C(\zeta))/3\ne0\).
Consequently \(\Im(\overline{R_l(s)} R_l(2s))\) is not identically zero. This proves the required independence for the two orders of waiting as analytic functions of the tick.

### 6.2. The first four coordinates

At order three reduce modulo the polynomial part in (BH9), without reducing the numerator modulo \(\Delta\). The same substitution gives the cubic numerator, apart from the nonzero scalar \(3\delta\cos\phi/4\),
\[
           R_3(s;t)=B_1^2 B_2+
                    (\Delta/\alpha^2)(v_1^2B_2-2v_1v_2B_1).
\]
Indeed the only balanced triple consists of two first frequencies and one second frequency. The odd powers of \(q_\varphi\) again disappear. The four cubics \(R_3(js;t)\), \(j=1,2,3,4\), are independent for all sufficiently small \(s>0\).

Here is an exact arithmetic check. Expand \(e^{sD_n^{\rm R}}F\) by the recurrence \(F_0=F,\ F_{i+1}=D_n^{\rm R} F_i/(i+1)\). The coefficients of \(R_3\) below order six vanish. Orders below four vanish by the orders of \(B_n,v_n\), and at orders four and five the two terms containing the \(v\)'s cancel by the second- and third-order expansion above. More explicitly,
\[
 \begin{split}
   B_n&=-2n^2 C s^2\left[1+
       \left(-n^2-\frac{2(3+c)}3-\frac{\alpha b_r}{3C}\right)s
                                                   +O(s^2)\right],\\
   v_n&=2n\alpha s\left[1+
       \left(-n^2-\frac{3+c}{2}\right)s+O(s^2)\right].
 \end{split}
\]
Using ordinary power-series multiplication, the next four coefficient rows in the basis \(1,t,t^2,t^3\) reduce modulo \(101\) to
\[
       \begin{pmatrix}
       32&84&69&17\\
       2&34&9&23\\
       72&28&15&91\\
       84&67&48&0
       \end{pmatrix},
                  \qquad \det\equiv75\pmod{101}.
\]
All recurrence denominators through order nine are invertible there. The first determinant coefficient for waits \(js\) is therefore nonzero at order \(6+7+8+9\), by the Vandermonde determinant of the four distinct multipliers \(j\).

### 6.3. Why the fixed settings work

Every determinant just used is a finite sum of exponentials in \(s\) with algebraic coefficients and real algebraic exponents. This follows from (BH7) by spectral decomposition, including for the conjugate-root expression. Combine equal exponents. Since none of the sums vanishes identically, the [Lindemann–Weierstrass theorem](https://metaphor.ethz.ch/x/2021/hs/401-3110-71L/ex/fourth_second_part.pdf#page=1) rules out a zero at any nonzero algebraic \(s\). Alternatively one can exclude a countable set of positive real ticks by real analyticity. This proves the simultaneous tests at all orders. In particular the probability with every wait equal to \(\tau\) is outside the preceding test space at each \(K\). Replacing \(I_{K-2}\) in (BH10) by this very probability's integrand gives the asserted single-setting first discrepancy.

## 7. Four leaves with an internal edge recover what no finite star order forces

The difference between one common root and a tree is already decisive for the fixed reference \(w=1\). Write \(Y=S^1\times S^2\) for the first two factors, with reference metric and probability
\[
      h=dx^2+(1+\beta\cdot q)^{-1}g_0,\qquad
      d\nu=Z^{-1} f^2\,\frac{dx}{2\pi}\,d\sigma .
\]
The corresponding weighted nonpositive Laplacian is \(L_\nu\), given by divergence with respect to \(\nu\). Its action is exactly the reference Laplacian on functions independent of the last circle. Denote the density of \(\nu\) with respect to metric volume, up to a constant, by \(\rho=(1+\beta\cdot q)f^2\).

**Theorem BT.** Compare against an arbitrary closed connected ordinary smooth heat realization with continuous binary likelihood in common units. Use arbitrary ordinary branch records in a tree with **two pairs** of leaves and one internal heat edge between the pair nodes. All edge waits may be positive integer multiples of a single fixed tick. The following are equivalent.

1. All these four-leaf probabilities, with their marginals, agree with the reference.
2. The competitor admits a unique smooth Riemannian submersion \(\pi:N\to(Y,h)\) such that the mark is \(b\circ\pi\), with \(b\) read on the first coordinate, and
\[
                      \Delta_N\pi^*u=\pi^* L_\nu u
                                      \qquad(u\in C^\infty(Y)).
                                                                    \tag{BH11}
\]
3. All finite trees of conditional observations agree at all positive times.

In particular the least smooth dimension for this **tree** law is four. Three leaves fail, and no finite number of leaves confined to one root can suffice for this very reference. Within BH, the four-leaf criterion distinguishes it from every \(w\ne1\).

### 7.1. What the internal edge transfers

Write \(H\) for the original closed word space, and \(J\) for the isometry to the competitor word space. The two-branch marginals give this operator and its generator and mark intertwining by [HR, §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md). Base functions are available as multipliers by §2.2 and the double commutator, giving a smooth map \(X:N\to S^1\) intertwining their multiplication. Indeed all continuous functions of the separating gradient expressions transfer, with matching joint image by full support. The coordinate pair transfers smoothly by elliptic regularity on the heat power domains. The gradient product identity makes \(X\) a Riemannian submersion. Every smooth member of \(H\) transfers smoothly, including under every generator power.

With \(K=e^{\tau\Delta}\) the quartet tests give
\[
                \langle uv,K^n(az)\rangle
                   =\langle (Ju)(Jv),K_N^n((Ja)(Jz))\rangle       \tag{BH12}
\]
for ordinary branch columns and all positive integer \(n\). One can also begin with a strictly binary tree, giving both pair nodes positive initial waits. Reversibility adds those two waits, so all \(n\ge2\) suffice. For each tuple, positive-power moments identify the signed spectral measure on \([0,1]\), since an injective heat step leaves no mass at zero. This gives zero internal time and all positive times. For smooth columns one may also differentiate at zero to any finite order.

These identities hold for all smooth members of \(H\). Indeed projection to any finite energy range leaves a finite-dimensional subspace of \(H\), and the union is dense in the smooth power-domain topology on smooth members. Each such finite spectral vector can be approximated by applying one fixed positive heat step to ordinary word combinations approximating its inverse heat preimage in \(H\). The approximation is smooth on both sides. Smooth product convergence gives (BH12) and its derivatives.

Consequently integrals of products involving at most four factors from smooth \(H\) transfer, allowing also \(\Gamma(u,v)\) counted at cost two. For this use
\(2\Gamma(u,v)=\Delta(uv)-u\Delta v-v\Delta u\).
For instance the product of two Laplacians on pairs uses the second derivative in (BH12), by self-adjointness. Smooth base coefficients may be incorporated into individual free factors at no extra cost, since \(H\) is a base module. We will use two gradient pairings together only with constant coefficient.

### 7.2. A conformal coordinate change keeps the test at four leaves

Define \(\gamma=(1-|a|^2)^{-1/2}\) and
\[
        B(x)=\begin{pmatrix}
             \gamma&\gamma a^\top\\
             \gamma a&I+(\gamma-1)aa^\top/|a|^2
             \end{pmatrix},\qquad
              B(x)\binom{1}{q}=\gamma f\binom{1}{v}.
\]
The matrix preserves the quadratic form \(-s^2+|z|^2\), so \(|v|=1\). The inverse uses \(-a\). The change of sphere variables is conformal with length factor \(1/(\gamma f)\), by differentiating the last display at fixed \(x\) and taking that quadratic form. Indeed \((1,v)\) is null and orthogonal to \((0,dv)\). Each \(v_i\) is in smooth \(H\), and conversely every smooth member of \(H\) is affine in \(v\) with smooth base coefficients, using the inverse linear transformation. The latter also follows by integrating against \(1,q_i\) after multiplying by \(f\) to recover smooth coefficients.

The speed \(b_v=\partial_x v\) at fixed \(q\) is
\[
         b_v=\ell+R v-(\ell\cdot v)v,\qquad
         B'B^{-1}=\begin{pmatrix}0&\ell^\top\\\ell&R\end{pmatrix},
                      \quad R^\top=-R .
\]
In particular \(a_v=\ell+R v\) is affine in \(v\), and \(|b_v|^2=|a_v|^2-(\ell\cdot v)^2\) is quadratic. The scalar
\[
             \lambda=(1+\beta\cdot q)/(\gamma f)^2
\]
is likewise quadratic in \(v\), since \(1/f\) and \(q/f\) are affine in \(v\).

For the following identities use the same notation for the transferred \(v_i\)'s and base coefficients on \(N\). The norm of \(|v|^2-1\) transfers by (BH12) at zero, hence \(|v|=1\) there. The first derivatives in the horizontal direction also transfer in the form
\[
      \Gamma(\sin x,v_i)=(\cos x)(b_v)_i,\qquad
      \Gamma(\cos x,v_i)=-(\sin x)(b_v)_i.
\]
Each identity follows from its squared error, which has cost at most four. Write \(C_{ij}=\Gamma(v_i,v_j)\). On the reference,
\[
               M=C-b_v b_v^\top=\lambda(I-vv^\top).              \tag{BH13}
\]
Here \(M\) is the vertical gradient matrix and the formula is the conformality just proved combined with the reference cometric. Transferring the square of the full matrix identity naively would demand eight factors. Instead \(Cv=0\) on both sides and \(M\) is a symmetric endomorphism on the two-dimensional tangent plane. Transfer the two nonnegative integrals
\[
          \int(\operatorname{tr}C-|b_v|^2-2\lambda)^2,\qquad
          \int\left(\operatorname{tr}(M^2)
                                  -\tfrac12(\operatorname{tr}M)^2\right).
\]
The second integrand expands to
\[
     \operatorname{tr}(C^2)-\tfrac12(\operatorname{tr}C)^2
       -2 a_v^\top C a_v+(\operatorname{tr} C)|b_v|^2
                                      +\tfrac12 |b_v|^4 ,
\]
so each has cost at most four under §7.1. Both vanish on the reference. The second integrand is half the squared difference of the two tangent eigenvalues, and the first fixes their sum. Thus (BH13) holds everywhere on \(N\).

### 7.3. The geometric conclusion

The smooth map to \(Y\) is recovered by using \(X\) and the inverse change from \(v\) to \(q\). Pairings of the sine, cosine and the three \(v\)-coordinates have just been identified with the reference cometric, and these differentials span everywhere. Therefore the recovered map is a Riemannian submersion, necessarily surjective by compactness and connectedness.

On all smooth members of \(H\) the word isometry is now pullback by this map since they are precisely the affine expressions in \(v\) with base coefficients. The generator on those expressions lands in the same space by (BH5). This gives (BH11) for the displayed coordinates. The second-order chain rule and the known cometric extend it to every smooth function on \(Y\), by local coordinate charts. Conversely (BH11) gives heat intertwining by uniqueness. Pushed probability must be the stationary \(\nu\) by connectedness and ellipticity. Multiplication and heat pullback then give equality on every tree by induction. Uniqueness follows since the ordinary word columns already determine \(X\) and the \(v_i\) through their smooth closures.

At dimension three a Riemannian submersion onto \(Y\) is locally isometric and cannot create the nonconstant density drift \(\nabla\log\rho\) in (BH11). Nonconstancy follows, for instance, by comparing \(q=a/|a|\) to its negative. Smaller dimension is impossible and the reference realizes dimension four. Three leaves with an unobserved connecting tree reduce by reversibility and suppression of degree-two vertices to three ordinary branches at their common median. Thus BH with \(K=4\) gives failure for three, while unbounded \(K\) proves the failure of every fixed star order. This proves BT. \(\square\)

## 8. What the branching distinction means for fixed-spacing realizations

The BH ordinary word law itself admits common discrete placements for every prescribed compact interval of sufficiently late gaps. The site spacing may be any fixed positive value. The directed dimension is one and a reversible placement exists in two dimensions, with a common finite jump cap in each case. For reversible comparison on a nondegenerate such interval the second dimension is necessary. Yet even a countable root without any jump bound cannot match the four-branch stars. This separates the scope of the original word equivalence from the branching experiments.

### 8.1. Ordinary placements

We give the details needed to use the earlier spectral constructions with a proper reached space and one designated letter. Take a real orthonormal basis from the frequency blocks (BH7), folding \(n,-n\) to \(|n|\). It has at most eight elements per label and uniformly bounded sup norms on the original manifold. Indeed the Gram matrix in the rotating frame is fixed and \(f\) is uniformly bounded away from zero. The energies are \(n^2+O(|n|+1)\), and the constant is simple. Thus the reached heat series converges uniformly, and is bounded below by \(1/2\) at all sufficiently late times, since the nonconstant tail tends uniformly to zero. Fix an interval \([s_0,s_1]\) with \(s_0/2\) in that late range.

Take a single centered normalized letter \(p=(b-1/2)/\|b-1/2\|_2\). It lies in a fixed finite set of those modes. Multiplication by \(p\) changes the folded frequency by at most two. In particular the graph of the nonzero coefficients
\(T_{ij}=\int p\phi_i\phi_j\)
has uniform linear ball growth. The basis can be chosen real because of complex conjugation symmetry, and the graph is connected by cyclicity within the reached space.

* For the directed bound use [RZ, §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization.md) and [the construction (C14)–(C18)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) with grid label \(|n|\). Only the unit and \(p\) need to be used in the index \(i\) of (C14), (C16), (C17). For the low quadrature keep a whole window of eigenvectors containing the expansion of \(p\), integrating their needed products. The high perturbation is supported at the edge of the window by the shift bound and is exponentially small by the energy bound. The sign contraction in (C16) selects the observed letter by orthonormality of \(1,p\), and the low-low term by triple quadrature. All words use the reached operators since that space reduces heat and the one measured multiplication. Positivity uses only the truncated kernel lower bound for times at least \(s_0/2\) up to \(s_1\). Thus the factoring and commutation proofs apply without assuming that \(p\) itself is an eigenvector or that other low eigenvectors are measured. Site likelihoods are evaluations at quadrature points, so are positive. A single independent site cannot suffice since the one-tick covariance of \(b\) is strictly positive.

* In the reversible construction [S, §§3–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) the linear graph growth satisfies the placement condition in two coordinates. Use that graph and the same orthonormal eigenbasis. Here is the change in the sole triple-moment correction when \(p\) is a finite linear combination \(p=\sum_{j\in J}a_j\phi_j\). Include \(J\) in the low core, so every profile on \(J\) and all its neighbors equals the constant profile in ratio coordinates. On \(J\) take the independent sign variables \(\xi_j\) of that construction. On the other active indices use its covariance correction
\[
            F_{il}=\kappa^{-1}(\omega_{il}-1)T_{il}
                                      \sum_{j\in J} a_j\xi_j ,
\]
taking zero for a zero coefficient. Here \(\omega_{il}\) is the reciprocal profile overlap and \(\kappa\) the fixed noise scale in S. Small overlap error makes the absolute row sums less than \(1/2\), since \(\sum|a_j|\) is fixed. The triple correction with \(A_p=\sum a_jA_j\) is exactly \((\omega_{il}-1)T_{il}\), by \(\sum a_j^2=1\), and no correction is needed if an index is in \(J\). Thus (S9) cancels this correction for multiplication by \(p\). The kernel bounds for the low core and the tails just checked give stochastic positivity. The site approximation to \(p\) is uniformly arbitrarily close to a cubature value since \(J\) is finite. Hence the same strictly positive affine binary letters are allowed. The resulting reversible steps commute.

For the reversible lower bound the [frame identity (F1)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_frame.md) uses only propagated halves and applies to the one designated likelihood and the unit. In particular, with \(J\) now denoting the isometry of the reached space into the site space and \(D_p\) the diagonal centered normalized letter, one has \(P_sJ=JK_s,\ P_sD_pJ=JK_sM_p\). At a fixed positive-mass site \(z\) write \(h_z\) for its evaluation row as a vector in the smooth reached Hilbert space, normalized by \(\langle h_z,1\rangle=1\). The family \(K_s h_z\) for \(s\) in the interval lies in the span of the rows at the uniformly bounded number of neighbors. Hence \(h_z\) occupies at most that many energies, by independence of any finite family of distinct exponentials. At any one step, positive powers through this common bound \(B\) interpolate all occupied energy projections, including the constant, and the identity on each row. Applying the adjoints of the two identities gives \(1,M_p h_z\) in the span of rows within \(B\) jumps of \(z\). Iteration places \(1,p,\ldots,p^j\) within \(B(j+1)\) jumps of every center. These are linearly independent since the range of \(p\) is an interval. The [nested deficit bound (S4)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) excludes dimension one by divergence of \(\sum_j 2^{-j} 2^j\). This lower bound uses the common mixed-gap interval. No single-tick reversible lower bound is inferred from this argument.

### 8.2. Four arms forbid even a countable conditional mixture

This last obstruction is general. Let any closed connected ordinary heat source have nonconstant continuous marks. Suppose a probability on countably many root states, each giving its own conditional distribution on branch records, matches all stars through order four with independent copies given the root. No Markov or locality assumption is needed on those states. We show this is impossible.

Two arms give a unital isometry \(J\) from the closed span of the smooth conditional columns to \(L^2\) of the countable probability. The initial wait is always positive. This span is exactly the original word Hilbert space \(H\) by heat injectivity and self-adjoint reduction. Every continuous member of \(H\) is uniformly approximable by finite linear combinations of the allowed columns. Indeed first smooth for a time tending to zero. Each smoothing is uniformly approximable by finite spectral sums in \(H\), and each finite spectral sum can be obtained in the uniform limit by applying one fixed heat step to word approximations of its inverse heat preimage in \(H\).

For continuous \(u,v,uv\in H\), approximate all three uniformly by such combinations \(a_j,b_j,c_j\). The four-arm identity yields
\[
        \|(Ja_j)(Jb_j)-Jc_j\|_2^2=\|a_j b_j-c_j\|_2^2\to0 .
\]
Evaluation at every atom of positive mass is continuous in the target \(L^2\), so \(J(uv)=(Ju)(Jv)\) there. In particular \(J\) is multiplicative on every continuous subalgebra lying in \(H\).

By [QW](quotient.md), \(H\) contains all continuous functions of its nonconstant metric quotient, hence of the distance \(d_M(\cdot,L)\) to any one proper nonempty quotient fiber \(L\). This distance has a positive nonatomic part in its distribution. On the open complement its gradient has length one almost everywhere, by differentiability almost everywhere and a minimizing segment to \(L\). Every positive level has volume zero since the derivative of a constant-on-a-set Lipschitz function vanishes at its differentiability points of density of that set. The complement has positive volume. But at each target atom the unital multiplicative map on continuous functions of distance is a character of its compact range, thus evaluation at a point. Preservation of probability integrals would make the distance distribution purely atomic, a contradiction.

The obstruction applies even to continuous observations whose own one-time distribution is purely atomic. If the tuple is constant, one site realizes every such test. Thus a four-arm countable-root realization in this setup exists exactly in the constant case.

### 8.3. Sharpness for a countable root at late initial waits

For BH, every star through order **three** does have an exact countable conditional mixture, simultaneously for all sufficiently late initial waits and all subsequent schedules. This result concerns a countable root. The conditional branches below are legitimate probability laws, with no requirement that their internal transitions be given by a single separated countable chain.

Use the real orthonormal basis \(\phi_i\) of the nonconstant part of the reached space from §8.1. Write \(n_i\ge0\) for its folded frequencies. The tensors \(T_{ijk}=\int\phi_i\phi_j\phi_k\) are uniformly bounded. Moreover, sorting \(n_i\le n_j\le n_k\), a nonzero triple requires
\[
                              n_k=n_i+n_j .                      \tag{BH14}
\]
Indeed in the rotating variables the joint volume and the common denominator \(f\) are independent of \(x\). Only signed triples with frequency sum zero survive, including the cases of zero or equal labels. This uses the chosen frequency basis even at spectral collisions.

Construct a countably supported random real sequence \(C_i\), finite on each outcome, with
\[
        \mathbb E C_i=0,\qquad
        \mathbb E C_i C_j=\delta_{ij},\qquad
        \mathbb E C_i C_j C_k=T_{ijk},\qquad
        |C_i|\le C(1+n_i)^3.                                    \tag{BH15}
\]
For each unordered nonzero triple, using a fixed tie-breaking order, put \(t=T_{ijk}/m\), where \(m\) is the product of the factorials of the multiplicities of repeated indices. Write \(e=\epsilon(1+n_i)^{-2}\), \(h=(1+n_j)^{-2}\). Give the triple a separate probability packet of mass \(e^3h\). On it use two independent uniform signs \(R,S\) and the vector
\[
             \frac{t}{e}R\,\mathbf e_i+
             \frac{1}{e\sqrt h}S\,\mathbf e_j+
             \frac{1}{e\sqrt h}RS\,\mathbf e_k ,
\]
where \(\mathbf e_i\) denotes a coordinate vector. These terms are added even if some indices coincide. The only nonzero third products use all three signs once. Permuting them supplies exactly \(T_{ijk}\), including the factor \(m\) for repeated indices. Covariances are diagonal and the three variance costs, added when necessary, are \(t^2 e h,e,e\).

For a fixed index in the first slot the total variance cost is \(O(\epsilon)\) by summing \(h\) over the second label and using (BH14) and bounded slots per frequency. For either other slot sum \(e\) over the first label, again with only bounded multiplicity for the remaining label. The probability masses sum to \(O(\epsilon^3)\) as well. Choose \(\epsilon\) small, leaving at least half of each variance and of the total probability unused. Fill the missing variances by separate symmetric one-coordinate packets of magnitudes \(A(1+n_i)^2\), with \(A\) sufficiently large. Put the leftover probability at zero. The displayed amplitude bound follows from the ordering and bounded triples. This proves (BH15).

On a root outcome \(C\), use the following probability density for the first hidden position of each branch with initial wait \(s\):
\[
                        1+\sum_i e^{-sE_i}C_i\phi_i .
\]
It has integral one and is uniformly positive for all \(s\) above one fixed threshold by the amplitude bound, uniform sup norms and quadratic energy growth. The densities are consistent under additional waiting by the heat semigroup. From that position use the ordinary conditional branch law. Every resulting probability is obtained from the corresponding heat-smoothed column by replacing its eigenfunction coordinates \(\phi_i\) by \(C_i\) in the point evaluation. All required series converge absolutely and uniformly by (BH15), so the first three moments give exactly the first three branch orders. Together with §8.2 this makes four the first impossible order for the countable-root question, at these late initial waits.

### 8.4. An actual countable reversible chain if long jumps are allowed

In §8.3 one can take the entire post-root experiment to be countable as well, after reducing the likelihood contrast once. Namely replace \(b\) by \(b_\epsilon=1/2+\epsilon(b-1/2)\) with a fixed sufficiently small \(\epsilon>0\). This is invertible as a linear change of the pair of observed letters, so every smooth comparison and branch-order statement above is unchanged. If the arithmetic condition of §6 is used, take \(\epsilon\) rational.

Write \(\pi\) for the countable probability of (BH15) and let \(J1=1,\ J\phi_i=C_i\). This is an isometry on the reached space. Use the actual discrete likelihood \(Jb_\epsilon\), which lies strictly between zero and one since \(b\) has finite spectral support and the \(C_i\) have the displayed individual bounds. For all sufficiently large \(s\) put
\[
   T_s(x,y)=\pi_y\Big(1+\sum_i e^{-sE_i}C_i(x)C_i(y)\Big).
\]
The series has uniformly small tail and uniformly positive bracket by (BH15). Centering gives unit rows, and these are reversible commuting steps with common stationary probability. In fact \(T_s=J K_s J^*\) and \(T_s T_t=T_{s+t}\) on the late times. The cubic identity gives
\[
                J^* M_{Jb_\epsilon}J=M_{b_\epsilon}|_H
\]
by testing finite sums and then using boundedness. Consequently every discrete conditional branch column with positive initial wait is the \(J\)-image of its smooth counterpart. The cubic equality extends to all such columns and their triple products by the absolutely summable heat tails. Thus through order three the equality holds for genuine countable stationary branching from hidden states. These particular transitions have unbounded jumps on any separated infinite placement. This last construction alone gives no bounded-jump assertion.

## 9. Three arms with bounded jumps on a three-dimensional lattice

The long jumps in §8.4 can in fact be removed. Reproducing a cubic tensor of *all* branch columns is stronger than reproducing triples with a designated observed argument, which is all that the ordinary reversible construction needs. The extra resource here is one lattice coordinate and two copies of each active mode.

**Theorem BS.** In the contrast-adjusted BH experiment of §8.4, after choosing the contrast small enough once, there is an irreducible countable reversible model with any prescribed fixed positive separation in three Euclidean coordinates, bounded jumps and a common stationary probability with exponentially decaying position tails. Its positive semidefinite steps commute, and the model agrees on every star with at most three arms, for arbitrary words on each arm and all gaps in a common ray \([s_*,\infty)\), including mixed schedules and nonempty compositions. In particular four is the exact first impossible arm count at those clocks. The comparison claims no full spectral cutoff, and three coordinates here are an upper bound.

### 9.1. The carrier used below

Here are precisely the ingredients used from [the profile construction S, §§3–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md). Use its **auxiliary** graph with vertices \(h=0,1,\ldots\) and edges at distance at most two, core \(0\le h\le4\). The graph has uniform linear ball growth, so use the two-dimensional placement there. It gives clusters \(z\), at most a fixed number per integer location \(y\in\mathbb Z^2\), with weights \(\pi_z^0\) whose total at a location is proportional to \((1/32)^{\|y\|_1}\). There are nonnegative profiles \(\alpha_h(z)\), \(h\ge0\), with
\[
     \|\alpha_h\|_{L^2(\pi^0)}=1,\qquad
     \alpha_h=1\ (0\le h\le6),\qquad
     c_{hg}:=\langle\alpha_h,\alpha_g\rangle\ge1/2
                          \quad (|h-g|\le2).
\]

At most a bounded number of profiles is active at each cluster. There is a reversible positive semidefinite stochastic carrier \(B_0\) of bounded jump range, and positive semidefinite contractions \(W_h\), with nonnegative entries, such that
\[
   0\le W_h(z,z')\le C B_0(z,z'),\quad
   W_h\alpha_h=\alpha_h,\quad
   W_h\alpha_g=c_{hg}\alpha_h\quad(|h-g|\le2).                  \tag{BH16}
\]
Here \(W_h\) acts only on active clusters for its profile. Take the first power of the carrier in S, since no complementary spectral bound is needed. For the core use \(W_h=B_0\). These facts are (S5)–(S9) with the chosen width-two graph, applying the overlap identity on every edge of that graph. The plateau through label six is the first graph neighborhood of the core. All constants in (BH16) are fixed independently of the following additional coordinate.

Take copies indexed by \(a=0,1,\ldots\), with weights \(p_a=2^{-a-1}\), so the cluster law is \(p_a\pi_z^0\). Use scalar carrier
\[
                      B=\tfrac12(I\otimes B_0+H\otimes I),
\]
where \(H\) is a reversible nonnegative-spectrum nearest-neighbor stochastic step for \(p_a\). For example use upward probability \(1/8\), downward probability \(1/4\) except at zero, and the remainder holding. This is positive semidefinite by laziness and reversible by detailed balance. The carrier is connected, since the construction in S gives positive transitions within and between adjacent locations. It dominates the separate slab carriers \(B_0/2\).

### 9.2. Two labels per eigenvector

Use the same basis as in §8.3 and choose \(J_0\) to include every nonconstant index with frequency \(n_i\le2\). In particular it contains the expansion of the centered binary mark. For every nonconstant index \(i\) use two slots \((i,1),(i,2)\). In slab \(a\) their profile labels are
\[
      h_{i1}=n_i,\qquad h_{i2}=\min(n_i,|n_i-a|).                \tag{BH17}
\]
Both change by at most two when \(n_i\) changes by at most two. At most a bounded number of slots is active at each cluster since there are boundedly many indices per frequency and the second label has at most three frequency preimages. For each slot use the block-diagonal operator \(\mathcal W_{i\sigma}\) acting as \(W_{h_{i\sigma}}\) in slab \(a\), and use its profile \(\alpha_{i\sigma}(a,z)=\alpha_{h_{i\sigma}}(z)\). By (BH16) these operators are dominated entrywise by \(2CB\).

Within each cluster construct a finite probability space carrying centered orthonormal variables \(A_{i\sigma}\) on its active slots. Extend by zero at absent slots. We prescribe their symmetric conditional third moments as follows. All unlisted third moments are zero.

* For triples of nonconstant indices containing \(m\in J_0\), write the other two as \(i,j\). If \(T_{mij}\ne0\), require
\[
       \mathbb E[A_{m\sigma}A_{i\sigma}A_{j\sigma}\mid a,z]
                    =\frac{\sqrt2\,T_{mij}}{c_{h_{i\sigma},h_{j\sigma}}}
                                                                    \tag{BH18}
\]
on clusters where these slots are active. Mixed slot choices have zero third moment. By (BH14), \(|n_i-n_j|\le2\). If there are two or more designated indices in the triple, all frequencies are at most four and all the overlaps are one. Hence the prescription is independent of the choice of \(m\).
* For a triple disjoint from \(J_0\), ordered by frequency with fixed tie breaks \(n_i\le n_j\le n_k\), assume \(T_{ijk}\ne0\). Use **only** the slab \(a=n_i\). By (BH14) and (BH17),
\[
             h_{i2}=0,\qquad h_{j1}=h_{k2}=n_j .
\]
Assign the slots \((i,2),(j,1),(k,2)\) the conditional third moment
\[
                       \frac{2^{3/2}T_{ijk}}{p_a\,m_{ijk}}
                                                                    \tag{BH19}
\]
wherever they are active. Here \(m_{ijk}=2\) if \(i=j\), and \(1\) otherwise. This corrects the two ways to choose the two distinct slots of the repeated index in expanding its square. The largest frequency is strictly greater than the middle one since \(n_i>2\).

Such a conditional probability space exists with uniformly bounded cardinality and
\[
                           |A_{i\sigma}|\le C_1\,2^{n_i}.         \tag{BH20}
\]
Indeed the number of active slots is bounded by a fixed constant. Each desired conditional tensor entry \(D\) is bounded by \(C_2 2^{n_{\min}}\) where \(n_{\min}\) is the least underlying frequency in its triple. For each nonzero entry up to permutation, let \(m\) be the product of factorials of repeated **slots**, put \(L=C_3 2^{n_{\min}}\), and give a packet mass \(|D|/(mL^3)\). In it place \(LR, LS, L\operatorname{sgn}(D)RS\) in the three slots, summing any coincident contributions, with \(R,S\) independent symmetric signs. This realizes exactly that third entry, with no cross covariance, and each occurrence consumes variance \(|D|/(mL)\). Choosing \(C_3\) large leaves total mass and each variance at least half unused. Supply the remaining variances by symmetric single-slot packets of fixed sufficiently large magnitude, putting the remaining mass at zero. This proves (BH20).

### 9.3. Global star moments and local propagation

At each atom of the cluster probability put
\[
        U1=1,\qquad U\phi_i=\frac1{\sqrt2}
                 \sum_{\sigma=1}^2\alpha_{i\sigma} A_{i\sigma}.
\]
The overall site measure is cluster probability times conditional probability. Conditional orthogonality and unit profile norms make \(U\) isometric. Also
\[
              \mathbb E[(U\phi_i)(U\phi_j)(U\phi_k)]=T_{ijk}.
                                                                    \tag{BH21}
\]
For (BH18), \(\alpha_{m\sigma}=1\), and averaging \(\alpha_{i\sigma}\alpha_{j\sigma}\) in its slab cancels the overlap in the denominator. The two slot choices then cancel the remaining factor. For (BH19), the first profile is one and the other two coincide with unit squared integral. The slab weight, multiplicity and factors \(1/\sqrt2\) give exactly the requested answer. Identity arguments follow from isometry.

For a site function \(G\), let \(G_0\) and \(G_{i\sigma}\) be its within-cluster coefficients against \(1,A_{i\sigma}\), respectively. Make the step
\[
           P_s G=B G_0+\sum_{i,\sigma}e^{-sE_i}
                                 A_{i\sigma}\mathcal W_{i\sigma}G_{i\sigma}.
                                                                    \tag{BH22}
\]
The channels are orthogonal, so the steps are commuting, self-adjoint and positive semidefinite, with unit rows. They have nonnegative entries at all sufficiently late times. On a positive carrier transition divide by that entry and the terminal conditional mass. By (BH16) and (BH20) the correction to one has absolute value bounded by
\[
                         4CC_1^2\sum_i e^{-sE_i}4^{n_i}.
\]
This tends uniformly to zero by the quadratic energies, with every nonconstant energy positive. Outside carrier support the step vanishes. Thus for a common late threshold all transitions in the carrier lift strictly positively, giving irreducibility. Each cluster has a uniformly bounded number of atoms, so placing them by bounded offsets in enlarged integer cubes and scaling once gives any prescribed positive separation in three coordinates. All jumps remain uniformly bounded. The position tails follow from the product cluster law.

It remains essential to verify the local propagation of the measured letter. Equation (BH16) gives \(P_s U=U K_s\). For \(m\in J_0\) one also has
\[
              P_s M_{U\phi_m} U=U K_s M_{\phi_m}|_H             \tag{BH23}
\]
when the multiplier preserves \(H\). Without that condition use compression on the right. In fact for input \(U\phi_i\) the scalar coefficient before the step is \(\delta_{mi}\) at every cluster since both profiles of \(m\) equal one. By (BH18) the coefficient in output slot \(j\sigma\), where active and \(T_{mij}\ne0\), is
\[
                \frac{T_{mij}}{\sqrt2}\,
                   \frac{\alpha_{i\sigma}}{c_{h_{i\sigma},h_{j\sigma}}}.
\]
Applying \(\mathcal W_{j\sigma}\) converts the quotient to \(\alpha_{j\sigma}\) by (BH16) separately in every slab. Absent output slots cause no error because the operator is supported on its active set. No triple of (BH19) contributes to these entries. The input \(1\) is immediate. This proves (BH23), in particular for the actual letter by linear combination.

The low slot values are bounded, hence \(U b_\epsilon\) is a valid strictly positive probability for a sufficiently small fixed contrast \(\epsilon\). Every branch with a positive initial wait is carried by \(U\), by induction using (BH23). Finally (BH21) applies to the whole columns: in the profile construction \(\sup_z|\alpha_h(z)|\le C e^{Ch}\), by the geometric type masses at graph distance \(O(1+h)\) for the moving supports and the constant head ratios for the first stage. Thus \(\|U\phi_i\|_\infty\) grows at most exponentially in \(n_i\), beaten by the first positive heat factor in every conditional column. Passing from finite expansions is justified by uniform convergence. This proves BS. \(\square\)

The contrast change is useful only to keep site likelihoods strictly inside the probability interval. The data comparison always uses the same contrast on the smooth and discrete sides. No small sampling time or limiting site mesh is used. The full stationary word law and all three-arm branch probabilities therefore coexist with the exact four-arm obstruction in the original fixed-spacing setting.

## 10. A broader bounded-jump criterion for three arms

The exact resonance in (BH14) can be weakened to a triangle bound. Suppose the real orthonormal eigenbasis of a smooth word space, apart from its simple unit, has labels \(n_i\in\mathbb N_0^r\) with uniformly bounded fibers, polynomial sup norms in \(1+|n_i|\) and energies \(E_i\ge c|n_i|^2-C\), with the maximum norm on labels. Assume the designated likelihoods have finite expansions in this basis and
\[
      T_{ijk}\ne0,\quad |n_i|\le |n_j|\le |n_k|
             \quad\Longrightarrow\quad
               |n_k-n_j|\le C(1+|n_i|).                         \tag{BH24}
\]
After one sufficiently small fixed contrast around strictly positive constant probabilities, a reversible three-arm model as in BS exists in \(r+2\) separated coordinates. Here the location tails need only be stretched exponential, which still gives (AC2).

**Proof.** Use the auxiliary graph on \(\mathbb N_0^r\) with edges between distinct labels within a fixed width \(L\). Choose \(L\) large enough to cover the difference between the other two labels in any triple involving a designated mode. This works by (BH24), since when a different mode has smaller label norm, both larger labels are bounded as well. Take a fixed core containing the entire label box through all designated modes and all modes in a triple with two designated ones. The construction in §9.1 works now in \(r+1\) coordinates by polynomial ball growth of exponent \(r\). For a center \(c\in\mathbb N_0^r\) use the profile label
\[
                      H_c(n)_i=\min(n_i,|n_i-c_i|).
\]
This is 1-Lipschitz and has fibers of size at most \(3^r\). In a slab indexed by \((a,d)\) with \(a\in\mathbb N_0^r,\ d\in\mathbb Z^r,\ |d|\le C(1+|a|)\), use three slots per mode, with centers \(a,d_-,d_+\), where \(d=d_+-d_-\) componentwise and both parts are nonnegative with disjoint supports.

Enumerate the slabs by increasing \(|a|\). Their indices \(l\) are \(O((1+|a|)^{2r})\). Give them probabilities proportional to \(\exp(-(1+l)^{1/(2r)})\), and connect adjacent slabs by a lazy reversible nearest-neighbor carrier, for instance using edge flux one quarter of the smaller endpoint probability. Thus the inverse probability of a slab is at most \(C'\exp(C'|a|)\).

For a triple disjoint from the designated modes assign only the slab \((a,d)=(n_i,n_k-n_j)\). Then the first slot has profile label zero and the other two have equal profile labels because
\[
                  H_{d_-}(n_j)=H_{d_+}(n_k).
\]
Use \(1/\sqrt3\) in the sum defining \(U\), \(\sqrt3\) in (BH18), and \(3^{3/2}\) in (BH19). There are now three distinct slot numbers, so \(m_{ijk}\) in the latter formula is the product of factorials of the repeated underlying indices. Fix any order to break equal label norm ties. The prescribed magnitude is at most \(C'e^{C'|n_i|}\), using \(|T_{ijk}|\le\|\phi_i\|_\infty\) for the smallest index. For a triple meeting a designated index one can use that index's fixed sup norm instead. The same finite packets give \(|A_{i\sigma}|\le C'' e^{C''|n_i|}\). Hence the positivity bound in §9.3 still tends to zero with the lower time threshold, and the identical overlap and propagation argument proves the claim. This supplies the same discrete probabilities and placement for all the indicated positive waits. \(\square\)

For example, use all ordinary Fourier modes on a flat \(r\)-torus and any finite family of trigonometric likelihoods. Fold frequencies coordinatewise by absolute values. A nonzero triple requires a signed sum of the original vectors to vanish, so (BH24) follows coordinatewise. One may use the whole space in this construction since the verification needs only heat and mark invariance, without cyclicity. Similarly, on the round \(r\)-sphere use the nested harmonic degree labels down to absolute frequency on the terminal circle. There are at most two real modes per label, and a triple requires the triangle inequalities at every level. Indeed in separated spherical coordinates the angular integral at each lower sphere reduces to a triple there, and a harmonic above the sum of the other degrees is orthogonal to their product. The ordinary top-degree bound and polynomial sup bounds are those of [the nested sphere calculation](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md). Products satisfy the same bound by factorization. Thus in each case with nonconstant marks of the indicated kind and a sufficiently small fixed contrast, three arms are attainable with bounded jumps and four are impossible even with arbitrary countable conditional laws.

## 11. The countable-root threshold is universal at sufficiently late initial waits

For every closed connected smooth heat manifold, a countable root suffices through three arms at all sufficiently late initial waits, whatever the subsequent observation functions and schedules. Here the conditional branch laws may use the original heat after the first hidden position. For smooth likelihoods of sufficiently small fixed contrast the whole chain can be made countable and reversible, with no jump restriction in this generality. Together with §8.2, four is therefore the exact first impossible order for the general nonconstant continuous case with a countable mixture of conditional laws. This statement does not impose a lower bound on later waits in a branch when those conditional laws are unrestricted.

### 11.1. A bounded-growth cubic representation

Take the complete real orthonormal eigenbasis \(1,\phi_i\), \(i\ge1\), ordered by increasing nonconstant energy \(\lambda_i\), breaking ties once. We shall realize the first three identities of (BH15) for the full space with
\[
                          |C_i|\le C(1+\lambda_i)^B             \tag{BH25}
\]
for some finite constants, with countably many outcomes, each of finite support in the coordinates. The block argument is needed since individual triples can now be dense among arbitrarily many frequencies.

For each least index \(i\), on the tail \(j,k\ge i\) use the symmetric matrix
\[
       Q^i_{jk}=\frac{\int_M\phi_i\phi_j\phi_k\,d\mu}
                            {1+\mathbf1_{j=i}+\mathbf1_{k=i}} .
\]
Group tail indices into finite shells \(S_a\), \(a\ge0\), for \(2^a\le (1+\lambda_j)^{1/2}<2^{a+1}\). Empty shells can be omitted. On every block the operator norm satisfies
\[
                 \|Q^i_{S_a,S_b}\|\le L_i 2^{-|a-b|},
                     \qquad L_i\ge1
\]
with \(L_i\) at most polynomial in \(1+\lambda_i\). Indeed the numerator is the matrix of multiplication by \(\phi_i\), bounded on the \(H^1\) norm by \(C\|\phi_i\|_{C^1}\). Projecting the output onto the higher shell gives the estimate, by self-adjointness in the reverse case. The denominator change is a fixed linear combination of restrictions to the distinguished coordinate and its complement on each side, so only changes the constant. Polynomial \(C^1\) bounds and polynomial shell cardinalities follow by elliptic estimates, Sobolev embedding and ordinary Weyl counting.

Choose constants \(D\) large and \(\eta>0\) small. For each \(i\) and \(a\le b\) with nonempty shells take a packet with mass and amplitudes
\[
      A_i=D i^2 L_i,\qquad
      p_{iab}=\eta i^{-2} A_i^{-2} 2^{-(a+b)/2},\qquad
      M_{iab}=L_i2^{a-b},\qquad
      C=A_i R\,\mathbf e_i+
                   \sqrt{\frac{M_{iab}}{p_{iab} A_i}}\,V .
\]
Here \(R\) is a symmetric sign. The vector \(V\) is conditionally centered and centrally symmetric on the union of the two shells with the following covariances. Write \(U=Q^i_{S_a,S_b}/M_{iab}\), a contraction.

* If \(a=b\), take \(V=(I+R U)^{1/2}\xi\) with independent symmetric sign vector \(\xi\) independent of \(R\).
* If \(a<b\), use independent symmetric sign vectors \(\xi,\xi'\) on the two blocks, independent of \(R\), and put
\[
                V_a=\xi,\qquad
                V_b=R U^\top\xi+(I-U^\top U)^{1/2}\xi'.
\]

In both cases unconditional covariance of \(V\) is identity. The expectation of \(R V_jV_k\) is the desired normalized entry on the indicated block and its transpose, zero off that block pair. Thus the weighted third tensor of this packet is the sum over the three positions of \(\mathbf e_i\) tensored with the indicated symmetric block of \(Q^i\). Terms with no occurrence of \(A_iR\), with two, or with three vanish by the symmetries. Summing over all least indices and blocks gives exactly \(\int\phi_i\phi_j\phi_k\), since the denominator counts the possible positions of the least index. This remains valid when the distinguished coordinate is in the shell union.

The packet covariances are diagonal. For fixed \(i\) the total distinguished-coordinate variance is bounded by \(C\eta i^{-2}\). For any fixed coordinate in one shell, the other variance contributions are bounded by
\[
           \sum_i (D i^2)^{-1}
                           \sum_{j\in\mathbb Z} 2^{-|j|}.
\]
Choose \(D,\eta\) to leave at least half the total probability and at least half of every variance unused. Fill missing variances by symmetric single-coordinate packets of magnitude \(C'(1+i)\) with \(C'\) large, then put unused probability at zero.

For (BH25) note that the scale on \(V\) is
\[
     \eta^{-1/2} i\sqrt{A_i L_i}\,2^{(3a-b)/4}
                       \le \eta^{-1/2} i\sqrt{A_i L_i}\,2^{a/2}.
\]
For \(a<b\) the lower shell entries are bounded by one before this scaling, **independently of the size of the upper shell**. The higher entries are bounded by the square root of twice the sum of shell sizes, and the same polynomial bound in the relevant energy holds for \(a=b\). All tail coordinates have index at least \(i\), so the factors depending on \(i\) have polynomial bounds in their own energy as well. This proves (BH25). Each packet has finite support on a finite collection of sign outcomes, so the overall law is countable.

### 11.2. Application to stationary branching

With these coordinates repeat §8.3 on the complete smooth space. Uniform convergence and positivity of the initial densities at all sufficiently late times follow directly from (BH25), polynomial eigenfunction bounds and Weyl counting. Since the full space is used one can even branch to the actual hidden first positions, then run arbitrary later conditional laws starting there. No regularity of the likelihood functions is needed in this direction.

For the all-countable version in §8.4, the same kernel works. Every smooth mark has rapidly decaying spectral coefficients, so its image under the isometry \(J\) is bounded by (BH25), even with infinite spectral support. Shrink the contrast around strictly positive constant probabilities once for the finite alphabet. The cubic compression identity follows by absolute convergence on finite eigenfunction tests, then by boundedness. This yields a common reversible, commuting countable family on a late ray. The explicit placement and jump assertions of §§9–10 require the extra label conditions used there.

## 12. Removing the late-clock restriction on the countable side

The preceding packet theorem becomes much stronger if applied on **small coordinate pieces** of the hidden manifold. In this section there is no spatial jump cap. One may place the countable set at any fixed positive spacing, but the steps will have full support.

**Theorem BC.** Let \(M\) be any closed connected smooth Riemannian manifold with normalized volume. Fix **any** \(\tau>0\). There exist a countable probability space \((S,\pi)\) and a real unital isometric embedding \(J:L^2(M)\to L^2(S,\pi)\) such that
\[
 \begin{split}
    \mathbb E_\pi[Ju\,Jv\,Jw]&=\int_M uvw\,d\mu
                                &&(u,v,w\in C^\infty(M)),\\
             P_s&=J e^{s\Delta_M}J^*
                                &&(s\ge\tau)
 \end{split}                                                       \tag{BH26}
\]
where every \(P_s\) is an everywhere positive reversible stochastic step. Every finite list of strictly positive smooth likelihoods can be included in the choice so that their images are strictly positive site likelihoods. The resulting countable chain realizes all ordinary words and **all stars through order three**, at every schedule of gaps at least \(\tau\), with the original contrast and without changing the smooth model. The steps commute and \(P_sP_t=P_{s+t}\) on this time range.

For arbitrary conditional experiments after an initial heat wait at least \(\tau\), even with merely measurable observations and arbitrarily short later waits, three arms still admit an exact countable root mixture. Together with §8.2 this establishes the exact countable-root boundary at every fixed positive tick for every nonconstant continuous tuple. For positive smooth likelihoods the boundary holds with an actual stationary countable Markov chain on the possible side.

### 12.1. A countable cubic formula on a fixed sphere

Apply §11.1 to the unit sphere \(\Sigma=S^{2d+1}\subset\mathbb C^{d+1}\), where \(d=\dim M>0\), with probability \(\sigma\). Write \(\omega\) for its countable packet law and
\[
    L_c h=\int_\Sigma h\,d\sigma+
                   \sum_i C_i(c)\int_\Sigma h\phi_i\,d\sigma
\]
for its rows. Each is a finite signed functional, \(L_c1=1\). For some fixed integer \(m\) and constant \(A\) one has
\[
   \sup_c |L_c h|\le A\|h\|_{C^m(\Sigma)},\qquad
   \mathbb E_\omega L_c h_1 L_c h_2 L_c h_3
                                      =\int_\Sigma h_1h_2h_3\,d\sigma .
                                                                    \tag{BH27}
\]
Indeed (BH25) and Weyl counting give the bound by taking sufficiently many powers of the Laplacian on the input. The cubic identity passes from finite harmonic sums by this bound. The tensor product of two rows has a uniform bound in the norm controlling \(m\) derivatives in each variable, by applying the one-variable estimate twice.

### 12.2. Localization without loss of the unit

Use a finite [smooth triangulation in the sense of Whitehead](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf#page=236), so each closed top simplex maps smoothly and with full rank, including its boundary. Subdivide affinely in the original simplex parameters until all subsimplices have diameter below \(\epsilon\) there. Boundaries have volume zero. In each piece \(j\) let \(X_j\) be the map from the standard simplex given by the affine inclusion followed by the fixed chart, and write \(\mu_j\) for the volume probability of the piece. In these coordinates its conditional probability is \(b_j\) times uniform simplex probability. For every fixed derivative order \(k\),
\[
     \|b_j-1\|_{C^k}\le C_k\epsilon,\qquad
     \|u\circ X_j-u(x_j)\|_{C^k}\le C_{u,k}\epsilon                \tag{BH28}
\]
for smooth \(u\) and any chosen image point \(x_j\) in that piece, uniformly in \(j\). The first bound uses the original chart density bounded below on each closed simplex. The affine determinant cancels in conditional normalization, and the linear part of the affine inclusion has norm \(O(\epsilon)\). No bound on its inverse is used.

The map
\[
             D:\Sigma\longrightarrow\Delta^d,\qquad
                         D(z)=(|z_0|^2,\ldots,|z_d|^2)
\]
pushes \(\sigma\) to uniform simplex probability. Indeed the independent squared moduli of standard complex Gaussian coordinates are exponential, and dividing by their sum gives the uniform simplex density by the elementary Jacobian. Put \(Y_j=X_j\circ D\) and \(a_j=(b_j\circ D)^{1/3}\). Define
\[
 \begin{split}
       m_{jc}&=L_c a_j,\qquad
       \pi(j,c)=\mu_j\omega(c)m_{jc}^3,\\
       (Ju)(j,c)&=\frac{L_c(a_j\, u\circ Y_j)}{m_{jc}} .
 \end{split}                                                       \tag{BH29}
\]
By (BH27)–(BH28), \(m_{jc}=1+O(\epsilon)\) uniformly. Thus these are positive weights for small \(\epsilon\). Taking three constant tests in (BH27) gives \(\sum_c\pi(j,c)=\mu_j\). The cube in the site measure exactly cancels the denominators of three tests, giving (BH26), including the isometry by setting one argument to \(1\). Extend by \(L^2\) density. The unit property holds pointwise. For each fixed smooth \(u\), the rows of \(Ju\) differ uniformly from \(u(x_j)\) by \(O_u(\epsilon)\), so all designated strictly positive probabilities remain positive once the pieces are chosen small enough. Their sum remains one.

### 12.3. Heat positivity and branching

Write the rows of (BH29) as \(\ell_{jc}\). Relative to \(\pi\), the kernel of \(P_s\) in (BH26) is
\[
              (\ell_{jc}\otimes\ell_{ld})k_s^M ,
\]
where \(k_s^M\) is the smooth heat kernel relative to \(\mu\), and \(l,d\) here denote the second site. This follows by smooth spectral approximation of the kernel, or by applying the two bounded \(L^2\) evaluations to the spectral expansion. The kernels for \(s\ge\tau\) have uniformly bounded derivatives of every fixed order and a common strictly positive lower bound by compactness, smooth heat convergence to one and the heat maximum principle. Using (BH28) on each argument and the tensor estimate of (BH27), the displayed kernel differs uniformly from \(k_s^M(x_j,x_l)\) by \(O_\tau(\epsilon)\). It is therefore strictly positive at all these times after one sufficiently fine **finite** subdivision. The row sums and stationarity are immediate by unitality and isometry.

The cubic identity implies \(J^*M_{Ju}J=M_u\) for every smooth \(u\), first on smooth tests and then by boundedness since \(Ju\) is bounded. Hence the recursion of observation multiplications and transitions carries each conditional branch column to its image under \(J\). Equation (BH26) proves all the asserted star identities. For the version with arbitrary conditional experiments, use the positive density \(\ell_{jc} k_s^M(\cdot,y)\) against \(d\mu(y)\) to generate the first hidden position on each branch. Its positivity follows from the same approximation in one argument. Its integral is one. Every bounded statistic of a subsequent experiment gives a smooth conditional function after the initial wait, so the same cubic identity applies. This proves BC. \(\square\)

The dependence of the countable space on the positive lower wait is essential to this proof. The signed rows are not positive maps on all continuous functions. If they were, the unital isometry would preserve squares and impose exactly the four-arm obstruction. The subdivision is a finite choice of coordinates for exact cubic integration, with no limiting measurement equality or shrinking site separation.

## 13. Arbitrary trivalent networks at fixed positive edge times

A stronger consequence of BC distinguishes vertex degree from both record length and the number of leaves.

**Theorem BN.** At every prescribed positive lower edge time \(\tau\), the countable model of BC exactly evaluates every finite heat network whose vertices have total degree at most three, with any designated smooth strictly positive likelihood insertion counted as one extra incidence. This includes arbitrary branching trees with an unobserved trivalent skeleton, and also networks with cycles. Four arms at a single root cannot be added for a nonconstant tuple. Thus even *all* trees of bounded vertex degree three differ in expressive power against countable roots from one unresolved vertex of degree four.

In detail, give every vertex a hidden variable with probability-volume integration, every edge \(e\) the factor \(k_{s_e}^M(x_v,x_w)\) with \(s_e\ge\tau\), and every insertion a likelihood evaluated at the vertex. A loop counts twice. Use the product of all factors and integrate all hidden variables. On the countable side use the transition density relative to \(\pi\), the corresponding site likelihoods, and summation with product weights. These numbers agree. For cycles they are partition integrals, with no assertion that the total integral is one.

**Proof.** For a tree one can successively send the product of the two incoming columns through the outgoing edge by
\[
                       P_s\big((Ju)(Jv)\big)=J K_s(uv).
\]
This is exactly the cubic compression identity. At the last vertex apply the cubic scalar equality. For an arbitrary finite network, truncate the spectral expansion on each edge. Each label gives one eigenfunction factor at each incident vertex, and the corresponding countable edge gives its \(J\)-image. Every fixed label assignment therefore has identical integral by (BH26) and the unit, since at most three factors meet at each vertex. The kernel series converge absolutely and uniformly on both sides. In fact the uniform row bound (BH27)–(BH29) and elliptic estimates give polynomial growth of \(\|J\phi_i\|_\infty\), and the positive edge waits give exponential spectral decay. Taking the finite number of edge truncations to infinity proves the assertion. The exclusion is §8.2. \(\square\)

In particular, the quartet of BT has a countable realization at every fixed positive lower time, even though the same quartet forces the weighted smooth quotient among ordinary smooth competitors. Collapsing its internal edge to one vertex would require a different test. The countable construction is not an ordinary heat manifold, and on its ambient space the compressed steps need not tend to the identity as the time approaches zero.

## 14. Closing the trivalent networks forbids local reversible placement at one tick

The locality condition changes sharply on passing from stars to all trivalent networks. This result needs neither marks nor a time interval.

**Theorem BL.** At one fixed positive heat tick on a closed connected smooth manifold of positive dimension, no stationary countable **reversible** step having finite support in even one positive-mass row can match all unmarked closed trivalent network integrals of BN. It suffices to compare cycles and trivalent graphs with arbitrarily subdivided edges. Thus every bounded-jump separated finite-dimensional reversible placement fails these comparisons. The countable full-support construction of BC passes them.

**Proof.** Use the heat step \(K\), a proposed reversible step \(P\) on a countable probability space, and write \(T=P^2,\ T_0=K^2\). Remove zero-mass states. Kernels here are relative to their stationary probabilities. Cycles of length \(2m\) give equal traces of \(T^m,T_0^m\). In particular \(P\) is Hilbert–Schmidt, since the return sum for \(m=1\) is the squared kernel norm by reversibility. The positive compact operators \(T,T_0\) have the same positive eigenvalues \(\lambda\) with multiplicities: the moments of the finite measures putting weight \(\lambda\) per eigenvector at \(\lambda\) agree. The zero eigenspace on the countable side is not determined.

### 14.1. Every cubic tensor is recovered up to simultaneous orthogonal maps

Use a real normalized eigenbasis \(e_j\) of the positive spectral subspace of \(T\). The graph of two trivalent vertices joined by three edges each of length two gives
\[
                            \iint T(x,y)^3\,d\pi(x)d\pi(y)<\infty.
\]
The kernel is nonnegative. Hence \(T:L^{3/2}\to L^3\) is bounded by its kernel \(L^3\) norm, by Hölder on the inner integral. In particular \(\|e_j\|_3\le C/\lambda_j\). Thus the series for \(T^m\) with \(m\ge3\) is absolutely convergent in kernel \(L^3\), since
\(\sum_j\lambda_j^m\|e_j\|_3^2\le C^2\sum_j\lambda_j^{m-2}<\infty\).
On a loop the diagonal series is absolutely convergent in \(L^{3/2}\) by the same estimate. These expansions agree with the actual kernels, pointwise on the countable side since every atom has positive mass. The corresponding smooth statements follow from smooth spectral convergence.

For each closed trivalent graph give every edge an independent length \(2m\), \(m\ge3\). Insert the spectral series. Absolute summability follows by applying three-factor Hölder at each vertex to the resulting products of eigenfunctions. Each edge index thus costs its \(L^3\) norm twice, including loops. The coefficient for prescribed eigenvalues on the edges is precisely the complete contraction of the vertex tensors
\[
                           C_{ijk}=\int e_i e_j e_k\,d\pi,
\]
with the two ends of each edge summed over a common orthonormal basis of its prescribed eigenspace. Equality of the network values determines these coefficients separately by multivariate moments. Indeed start with all exponents three to define a finite signed atomic measure on the product eigenvalue cube. Further integer exponents test all its polynomial moments. At each positive eigenvalue tuple divide the recovered weight by the nonzero initial factor. Thus all such contractions agree with those of the smooth multiplication tensors.

Here is a direct reason these contractions determine the tensors modulo orthogonal maps, including when different vertices use different eigenspace triples. Keep finitely many whole positive eigenspaces and act on their coordinates by independent Haar orthogonal matrices, one per space. Every moment of every resulting tensor entry list is a linear combination of the complete contractions above. For each matrix integrate its rows in reverse order of a uniformly random orthonormal frame. Given previous rows, the next is uniform on their orthogonal-complement sphere. Its odd moments vanish and each even moment is a sum over pairings of entries of the complementary projector, times a dimensional constant by Gaussian radial integration. Expand that projector as the identity minus the previous rank-one projectors. Integration of the previous rows in turn leaves only pairings of the original coordinate indices within each eigenspace. They are exactly the edge contractions, including possible loops or parallel edges. Arbitrary subdivisions realize those cases even if one starts from simple graphs.

The tensor orbits are compact. Equality of all randomized entry moments implies equality of the two orbit measures by polynomial density, hence equality of their supports, the orbits. We obtain orthogonal identifications on each finite list. Compactness of the product of the finite-dimensional orthogonal groups gives consistent choices simultaneously on all positive eigenspaces, since any finite set of constraints is solved on a single such list. The unit is preserved by simplicity and its cubic integral. Thus there is a unital isometry \(J\) onto the positive spectral subspace, with
\[
         T=J T_0 J^*,\qquad
                   \int Ju\,Jv\,Jw\,d\pi=\int uvw\,d\mu           \tag{BH30}
\]
for all finite real source eigenfunction sums.

### 14.2. One finite row is impossible

The triangle trace is \(\operatorname{Tr}P^3=\operatorname{Tr}K^3=\sum_j\lambda_j^{3/2}\). Since all possible absolute eigenvalues of \(P\) were identified by the even cycles, this maximal signed sum forces every eigenvalue of \(P\) to be nonnegative. Therefore \(P=J K J^*\).

Suppose the row at \(x\) has finite support. Put \(\delta_x^\pi=\mathbf1_{\{x\}}/\pi_x\), \(h=J^*\delta_x^\pi\), and \(w=K h\). The function \(w\) is smooth, with integral one. Its image \(Jw=P\delta_x^\pi\) is supported on a finite set \(F\) by reversibility. The graph with three parallel **unit** edges gives \(\iint P(x,y)^3\,d\pi(x)d\pi(y)<\infty\). Thus \(P:L^2\to L^3\) is bounded by Hölder. For finite spectral approximations \(h_j\to h\) in \(L^2\), one has \(J K h_j=P J h_j\to Jw\) in \(L^3\), while \(K h_j\to w\) uniformly. Consequently (BH30) applies with this \(w\) and all finite eigenfunction sums \(u,v\).

It follows that
\[
         \int uvw\,d\mu
               =\sum_{y\in F}\pi_y (Jw)(y)(Ju)(y)(Jv)(y)
\]
is a bilinear form of rank at most \(|F|\). Both sides are continuous in the two \(L^2\) variables, since evaluation at a positive-mass site is bounded. But multiplication by the smooth \(w\) has infinite rank. On an open set where \(w\) is positive one can choose arbitrarily many disjoint positive-volume subsets and use their indicators. This contradiction proves BL. \(\square\)

For the weaker hypothesis that only simple subdivided graphs are compared, one can still rule out **locally finite** placement. Start with cycles of length at least four, so \(T\) is Hilbert–Schmidt and the positive spectra follow using exponents starting at two. Use exponents \(m\ge4\) for the absolute convergence argument. Then use the finite support of \(T\delta_x^\pi\) and the \(L^2\to L^3\) bound for \(T\) from the graph of three length-two paths. Apply the same rank argument to \(w=T_0 h\), without requiring the triangle or the three parallel unit edges. This version needs local finiteness also at the neighbors of the chosen site.

### 14.3. Directed placements and smooth reconstruction

Even without reversibility, equality on all **acyclically oriented** simple networks of valence at most three excludes locally finite placement. Here an edge \(x\to y\) carries \(P(x,y)/\pi_y\), and stationary probability is used at every vertex. This is an assertion about these partition integrals. It is stronger data than directed conditional branching alone.

Indeed \(P\) is a contraction in stationary \(L^2\). Alternating source-sink orientation of each even cycle of length \(2m\ge4\) gives the traces of \((P^*P)^m\), by grouping the two incident edges at each sink. The four-cycle already gives the Hilbert–Schmidt property of \(P^*P\) by nonnegative summation. Moments with exponents starting at two identify the nonzero singular values \(s_i\) with the positive eigenvalues of \(K\), including multiplicities. In particular \(P\) is Hilbert–Schmidt. The transitive orientation of a triangle gives \(\langle P,P^2\rangle_{\rm HS}\). With the real singular value decomposition \(P=\sum_i s_i u_i\otimes v_i\), the required equality reads
\[
             \sum_i s_i^3=
                  \langle P,P^2\rangle_{\rm HS}
                     =\sum_i s_i^3\langle u_i,v_i\rangle .
\]
Every \(s_i>0\) therefore requires \(u_i=v_i\). Thus \(P\) is self-adjoint and positive semidefinite. Now any unoriented simple graph can be used by orienting its edges according to a total ordering of the vertices. The simple-graph version of BL applies.

Between smooth manifolds, equality of all the unmarked closed trivalent integrals already determines the unmarked Riemannian manifold up to isometry. Both heat steps are injective, so (BH30) is now a unitary matching the whole spectra and all cubic tensors. Smooth spectral convergence and elliptic regularity make this a unital multiplicative isometry on smooth functions: test the product rule against every smooth third vector. Characters of the smooth algebra are point evaluations by the finite sum-of-squares argument on a compact manifold. The unitary is pullback by a smooth diffeomorphism, and the gradient identity from the Laplace product rule makes it Riemannian. If marked endpoint insertions are also compared, include the projected letter vectors alongside the tensors in the orthogonal averaging argument. Every complete contraction is still an allowed network, with the vectors as one-edge terminal vertices. The resulting isometry then carries the continuous marks as well. This conclusion needs no cyclicity of the measured word span.

## 15. Four leaves already exclude local placement, even without cycles or reversibility

There is a stronger locality obstruction for **measured** trees. It uses just the balanced binary tree, not the unmarked closed networks of BL.

**Theorem BF.** For nonconstant continuous likelihoods on any closed connected ordinary smooth heat manifold, compare the following tests at one fixed positive tick. A stationary hidden root sends two independent children forward **one tick each**. Each child sends two independent ordinary branch records forward, starting with positive waits. Marginals are allowed, including suppressing branches. Include ordinary two-arm tests at the root to fix the branch inner products. No countable hidden Markov model having even one finite transition row of positive stationary mass can match these comparisons. The competitor may be directed, with no reversibility, spectral or tail condition.

The ordinary two-arm tests can in fact be omitted if one allows the same tests conditional on starting the two retained arms at one child: suppress its sibling and use stationarity. The obstruction applies to the same balanced four-leaf shape throughout. It contrasts with the full-support countable model of BC, which matches this shape and every larger trivalent tree when the smooth likelihoods are strictly positive.

**Proof.** Write \(K,P\) for the smooth and countable steps. Two arms define the unital isometry \(J:H\to L^2(\pi)\). For finite linear combinations of ordinary branch columns \(u,v\), the conditional function at the initial root of one child carrying that pair is \(K(uv)\), respectively \(P((Ju)(Jv))\). Consequently for another ordinary branch combination \(z\) one has
\[
           \|P((Ju)(Jv))-J K z\|_{L^2(\pi)}
                        =\|K(uv)-Kz\|_{L^2(\mu_M)} .             \tag{BH30a}
\]
Indeed \(JKz=P Jz\) by adding a wait to the column. Use the same two-child construction on each of the two sides of the square, replacing one arm by a blank to obtain the \(Kz\) term. In particular no reversal of the discrete dynamics occurs.

Take \(u,v\in p^*C(Z)\) for the QW metric quotient, where \(p:M\to Z\). This entire algebra belongs to \(H\). Approximate \(u,v,uv\) uniformly by ordinary branch combinations \(u_j,v_j,z_j\) as in §8.2. Evaluation of (BH30a) at a fixed finite row \(x\) is legitimate since each positive-mass site is a bounded evaluation on \(L^2(\pi)\), and the finite sum over its successors therefore converges pointwise. This yields
\[
              (J K(uv))(x)=
                          \sum_y P(x,y)(Ju)(y)(Jv)(y).           \tag{BH31}
\]
Every used successor has positive stationary mass.

There is a useful strengthening. The same identity holds for *each* positive-mass row of any passing model. Indeed stationarity gives
\[
            0\le r_x(y):=P(x,y)/\pi_y\le 1/\pi_x .
\]
Thus the right side of (BH31) is continuous in the two \(L^2(\pi)\) column arguments even for infinite rows. Write \(\nu=p_*\mu_M\), and \(B:L^2(Z,\nu)\to L^2(\pi)\) for the isometry \(Jp^*\). Evaluating \(J K p^*\) at \(x\) is a bounded functional represented by some \(\rho_x\in L^2(\nu)\). Equation (BH31) says
\[
         \int_Z a b\,\rho_x\,d\nu
                      =\langle Ba,M_{r_x}Bb\rangle
                          \qquad (a,b\in C(Z)).
\]
By positivity and the operator bound, \(0\le\rho_x\le1/\pi_x\) almost everywhere, with integral one by the unit. Hence
\[
                           M_{\rho_x}=B^*M_{r_x}B .               \tag{BH32}
\]

The measure \(\nu\) has no atoms. Indeed each fiber of a nonconstant submetry from a compact connected smooth manifold has volume zero. At any point of the fiber and every sufficiently small radius \(r\), a point of the quotient at distance \(r/2\) from its value exists by connectedness. Lift it within that distance by the ball property. The ball of radius \(r/4\) around the lift misses the fiber and lies in the original \(r\)-ball. Uniform small-ball volume comparison excludes every density point of the fiber.

Multiplication by \(\rho_x\) therefore has infinite rank, contradicting a finite row in (BH32). More precisely the essential norm of multiplication by a bounded nonnegative function on a nonatomic probability space equals its essential supremum. For the lower bound use an orthonormal sequence supported where the function is within any fixed tolerance of this supremum. Compact perturbations send that sequence to zero. Compressing a compact operator remains compact, so (BH32) forces
\[
             \limsup_{y\ {\rm outside\ finite\ sets}}
                          P(x,y)/\pi_y\ \ge\ \|\rho_x\|_\infty
                                                        \ \ge1.   \tag{BH33}
\]
The left side denotes the infimum, over finite sets, of the supremum on the complement. This proves BF and the quantitative row obstruction. \(\square\)

For BS the exact first obstruction among trees with degree at most three is consequently **four leaves** when ordinary records are attached at the leaves. Indeed the chain in BS is reversible, so any such tree with at most three leaves can be rerooted at the median and reduced to a single star. BF excludes the next shape. For the unrestricted countable model BC there is no leaf bound at degree three, while a single degree-four star is impossible.
