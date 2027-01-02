# What one scalar distribution determines about a heat quotient

## 1. Two distinct scalar laws

Let \(F\) be a strictly interior binary likelihood and \(K=e^{-\tau L}\) one heat tick in common units. We distinguish two experiments.

* **Ordinary forecast.** Take only the distribution \(\nu\) of the probability of the next plus conditioned on the infinite observed past. No pair of forecasts, states, or histories is supplied. For ordered forecasts this one marginal determines the entire stationary word table, and therefore the coarsest marked submetry of [QW](quotient.md). The inversion is stable in Wasserstein distance at finite word lengths. For generic sensors at a sufficiently late clock on a simple first mode, the best finite-state approximation to this one-dimensional distribution within the ordered class has the sharp predictive coefficient of [BM](check-predict.md). In particular singular quotient examples of dimension four with least smooth dimension ten can be recovered from a single forecast distribution.
* **Root response.** Take the distribution of the scalar \(K F(X)\) for a hidden stationary point \(X\). This is the next-plus probability given the actual point. It can reveal a point–line dual invisible in the entire ordinary record. No matched pair of hidden states is needed. Operationally its third moment uses three repeated outcomes from a common root. An ordinary forecast, in contrast, is measurable from the ordinary law and cannot distinguish those duals.

The statement about the first experiment specifies a class: the conditional probability is ordered by the observed past, newest symbol first. This property is proved below for whole families of heat models. It is not presumed for arbitrary alternative processes. A single unconditional binary reading would give just a mean.

For the sharp count and the metric inverse start with §§2–6. Sections 8–11 give the distinction in the opposite direction. In particular one unpaired state-conditional probability distribution recovers the full polynomial weight in the infinite hierarchy of [BH](branches.md) at every wait off a countable set. Across the family even the entire ordinary word law cannot do so. Section 12 checks the ordinary dimension proof [HM](hierarchy-min.md).

## 2. Quantile inversion and its conditioning

Write \(0<1\) for the two symbols. An ordered law is a stationary binary process for which the conditional probability of the next one has a nondecreasing version on histories written newest first in lexicographic order. Let \(Q\) be the nondecreasing quantile of its forecast distribution \(\nu\). Define increasing, possibly flat, maps of \([0,1]\)
\[
          A_0(t)=\int_0^t(1-Q(r))\,dr,\qquad
          A_1(t)=A_0(1)+\int_0^t Q(r)\,dr .                      \tag{WI1}
\]
**Theorem WI.** The probability of any newest-first word \(w=w_1\cdots w_n\) is the length of
\[
                A_{w_1}\circ\cdots\circ A_{w_n}([0,1]).
\]
No strict monotonicity, distinct cylinder images, or absence of atoms is needed. If the reference forecasts lie in \([a,1-a]\) for some \(a>0\), then for any second ordered law with forecast distribution \(\nu'\) the variation distance of their length-\(n\) word probabilities satisfies
\[
               \operatorname{TV}_n\le (1+2/a)n\,W_1(\nu,\nu').  \tag{WI2}
\]
Here \(W_1\) is the ordinary Wasserstein distance on the line. The second law needs no forecast floor.

**Proof.** Arrange the histories on \([0,1]\) in their order with Lebesgue mass, assigning an interval to each atom. Equivalently form the nested partitions by consecutive word probabilities at every length. The conditional probability there is \(Q\) almost everywhere by monotonicity. A cylinder with rank interval \(I\) contributes \(\int_I Q\) to the cylinder obtained by prepending one, and \(\int_I(1-Q)\) when prepending zero. The two blocks occur in the order of (WI1). Induction proves the reconstruction. This also follows from the rank-coordinate formalism of [R](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/regularity.md), but neither a deletion graph nor endpoint values are data here.

There is an equivalent simulation: start with \(t\) uniform, draw one with probability \(Q(t)\), then move to \(A_s(t)\) on drawing \(s\). The two contributions push Lebesgue mass to uniform mass on the two subintervals, by their almost everywhere derivatives. More generally the weighted restriction on an interval is carried to Lebesgue measure on its image, giving the claimed word law. The rank stays uniform even in the presence of flat pieces.

Use the same initial rank and the same independent uniforms to draw the two processes. Put \(e=W_1(\nu,\nu')=\int_0^1|Q-Q'|\). Since \(A_1(t)=1-\int_t^1 Q\), the two versions of each map differ in sup norm by at most \(e\). The reference maps contract by at most \(1-a\). Until the first disagreement the two ranks \(t,t'\) differ by at most \(e/a\). The unconditional probability of a first disagreement at a specified step is at most
\[
     \int |Q-Q'|+
       \int_0^1\big[Q(\min(1,t+e/a))-Q(\max(0,t-e/a))\big]dt
                          \le e+2e/a .
\]
Here use the uniform marginal of \(t'\) for the first term and of \(t\) for the second, dropping the agreement indicator after the monotone bound. The last estimate follows by integration of a monotone increment or by the total variation of \(Q\). Summing proves (WI2). \(\square\)

In particular the ordinary table reconstructed from \(\nu\) can be used directly in QW: use the Gram operators of that table, recover \(-\log K\) on the word space, and iterate the projections onto the wave-reachable subspaces of every observed open set. This gives the metric, measure and likelihoods of the coarsest submetry without multiplying two hidden-state readouts as an extra observation. In a cyclic metric quotient the smooth representative tests are exactly those in [QW, §§8–10](quotient.md) and [EX](excess.md).

## 3. An open ordering criterion at fixed contrast

Let \(S\) be a reversible positive-semidefinite Markov step with stationary probability and simple constants, with decomposition on its real \(L^2\) space
\[
          S=1\oplus\lambda\oplus R,\qquad 1>\lambda>\|R\|,
                 \qquad S e=\lambda e,\quad \|e\|_2=1 .
\]
The centered eigenvalue \(\lambda>0\) is simple. Suppose \(0<F<1\) with a uniform floor for both letters, and \(a=\langle e,F\rangle\ne0\). Choose the sign so \(a>0\). For all sufficiently large finite strides \(N\) the ordinary binary experiment at \(K=S^N\) has a **strictly increasing** next-one forecast on histories. No change of likelihood contrast is needed. Moreover this property persists in the finite-rank matrix compressions used to achieve the sharp prediction coefficient.

Write \(H=K^{1/2}\), \(T_s=H M_{F_s}H\), \(F_1=F,\ F_0=1-F\), \(p_s=\int F_s\), \(\epsilon_1=1,\epsilon_0=-1\), and \(r=\lambda^N\). Relative to the unit and its orthogonal complement these matrices are
\[
          T_s=
             \begin{pmatrix}
               p_s&\epsilon_s\sqrt r\, u^*\\
               \epsilon_s\sqrt r\,u&r B_s
             \end{pmatrix},
          \quad
          u=a e+o(1),\qquad B_s=b_s e\otimes e+o(1),\qquad
          b_s=\int F_s e^2 ,
\]
with errors in vector and operator norm as \(N\to\infty\). This follows by \(\|R\|^{N/2}/\lambda^{N/2}\to0\). The same formulas apply to a compression fixing \(1\), with \(u,B_s\) compressed accordingly. For high approximation order we only need the projections to converge strongly to identity on \(e\), keeping the errors uniformly small.

After past observations, write the normalized vector as \(1+\sqrt r\,z\). Its updates and forecast are
\[
   G_s(z)=\frac{\epsilon_s u+r B_s z}
                        {p_s+r\epsilon_s\langle u,z\rangle},
          \qquad \mathcal P(z)=p_1+r\langle u,z\rangle .          \tag{WI3}
\]
The product formula for the symmetric transfer matrices gives the actual conditional probabilities using these recursions, starting at \(z=0\). On a fixed ball of radius larger than \(2\max_s a/p_s+1\), both updates map inside and contract for \(N\) sufficiently large. Uniformly there
\[
         r^{-1}D G_s(z)
                =\frac{p_s b_s-a^2}{p_s^2}\,e\otimes e+o(1).
\]
Each limiting coefficient is strictly positive by strict Cauchy–Schwarz in the measure \(F_s\,d\mu\), since \(e\) is nonconstant. Thus each average derivative along a segment preserves the cone of differences \(t e+w\), \(t>0,\ w\perp e,\ \|w\|\le t/2\). The difference of any one-child and zero-child images is strictly in this cone by (WI3), with \(G_1\) the higher child. On the cone \(\langle u,\cdot\rangle>0\). Successive common updates therefore preserve the ordering at the first differing symbol. Uniform contraction gives the limiting continuous forecast and proves the claim, including stability of the strictly positive margins under the indicated compressions.

This is the symmetric-transfer, fixed-contrast form of the cone argument in [I4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md). The minimum stride depends on the realized sensor and step. It need not be uniform over sensors with arbitrarily small first-mode overlap.

## 4. A sharp spectral count from one unpaired scalar distribution, even with transport error

Let \(X\) be a compact connected smooth manifold or effective Riemannian orbifold with the ordinary heat and a smooth realization as in [BM, §9](check-predict.md). Write
\[
       d=\dim X,\qquad V_X=\frac{\omega_d\operatorname{vol}(X)}{(2\pi)^d},
        \qquad c_*=\tau\left(\frac12+\frac1{2^{2/d}-1}\right).
\]
Use a strictly interior binary mark as in BM, at a fixed tick \(\tau\) where the ordinary forecasts are ordered. In particular, if the first positive eigenvalue on \(X\) is simple, almost every such random sensor works at all sufficiently large integer multiples of any initially specified positive tick. The first-mode projection is almost surely nonzero, §3 applies, and we may intersect the countably many probability-one conclusions of BM. No smooth geometry is assumed given for the following count.

Suppose only the scalar output law \(\nu\) or any family \(\nu_u\) with \(W_1(\nu_u,\nu)\le e^{-u}\) is available. Apply (WI1) to this single marginal to form the probabilities of length \(2l\), where \(l=\lceil(\log u)^2\rceil\), and arrange them in a \(2^l\times2^l\) matrix \(A_u\) of the two adjacent blocks. The orientation within each block is immaterial to singular values. Use the ordinary matrix with no marginal normalization. Then
\[
    \#\{j:s_j(A_u)>e^{-u+\sqrt u}\}
                     \sim V_X\left(\frac{u}{2c_*}\right)^{d/2}.  \tag{WI4}
\]
The data consist of unpaired scalar values. Approximate inputs need not be forecast distributions themselves, and the construction does not require a preliminary fit to a hidden process.

**Proof.** The rank maps (WI1) generate finite word tables for any input distribution by the uniform-rank simulation. Its coupling proof gives matrix norm error at most \(C l e^{-u}\), using the sum of absolute entry errors. Thus the perturbation is negligible at the stated threshold.

For the exact table use the adjacent half operator \(C_1\) of [BM, §10](check-predict.md), with \(D_1=C_1^*C_1\). The matrix is the Gram matrix of \(C_1\) on the length-\(l\) cylinder indicators, after orienting each block from its inner end. The map from Euclidean coefficient vectors to these cylinder functions in \(L^2\) of the half law has norm at most one, because the indicators are disjoint. Consequently \(s_j(A_{\rm exact})\le\lambda_j(D_1)\). This gives the upper estimate by the adjacent count (BP20).

Fix any \(c>c_*\), and use the adjacent version of (BP3) to invert \(C_1\) after projection onto frequencies through \(R\), at uniform cost \(e^{cR^2}\) and cylinder length \(O_c(\log R)\). Padding to length \(l\) is possible for \(R\asymp\sqrt u\). The Euclidean cost of the same right inverse is at most \(2^{l/2}e^{cR^2}\). On its range the exact matrix therefore has quadratic form bounded below by \(2^{-l}e^{-2cR^2}\) times the squared Euclidean norm. This gives at least the frequency-ball dimension at that lower bound by min–max. Take \(2cR^2=(1-\epsilon)u\), let \(u\to\infty\), then \(\epsilon\downarrow0,\ c\downarrow c_*\). Weyl counting and the perturbation bound prove (WI4). \(\square\)

As a sampling corollary take \(m\) independent draws of just the scalar forecast, with no histories and no observed pairs. The empirical distribution has expected \(W_1\) distance at most \(1/(2\sqrt m)\), by integration of the pointwise binomial standard deviation of its distribution function over the unit interval. Taking \(u=\tfrac12\log m-\log\log m\) therefore gives (WI4) in probability. The theorem is a leading-count consistency statement. It does not bound the difficulty of inferring the topology of \(X\) from finite noisy samples.

## 5. Exact coefficient for approximating the scalar marginal by an ordered finite-state law

In the same simple-first-mode, sufficiently late regime put
\[
     e_m=\inf W_1(\nu,\nu'),
\]
where the infimum ranges over scalar forecast marginals of stationary hidden Markov laws on at most \(m\) states whose forecasts are nondecreasing in the newest-first order. Then
\[
               -\log e_m\sim 2 c_* V_X^{-2/d} m^{2/d}.            \tag{WI5}
\]
The same coefficient holds requiring ordinary state emissions, reversibility and nonnegative step spectrum. It also holds allowing ordered transition-emitting models.

Indeed (WI2) transfers to the marginal metric the adjacent finite-block lower bound in [BM, §§10–11](check-predict.md), since the competing adjacent table has rank at most \(m\). Alternatively apply the lower proof of (WI4) at a fixed relative loss in \(R\) with rank exceeding \(m\). The cost of multiplying the transport error by the block length is subexponential. The order restriction matters for this deduction.

For the upper bound use the common symmetric transfer compression of BM, §§11–12. Its projections include \(1\) and tend strongly to identity. Indeed the range of the adjacent half operator is dense, since its columns are half-step smoothings of the dense unpropagated word span, and the half-step has dense range. More explicitly the closed span of \(T_w1\) is invariant under \(K\) and each \(T_i=H M_i H\). Its projection therefore commutes with \(H\) and then with every \(M_i\) by canceling the injective dense-range \(H\) on both sides. The full-reach theorem gives the assertion. The compression preserves strict ordering by §3 for all sufficiently high ranks, since the margin is uniform at the chosen late tick. The ordinary reversible state-emitting construction in BM has the same stationary law as this compression. It uses only \(m+o(m)\) states at rank \(m\).

Write \(\delta_m=\exp[-(2c_*V_X^{-2/d}+o(1))m^{2/d}]\) for the uniform next-bit conditional error of BM. The finite-suffix probabilities of length \(j\) thus have variation error at most \(j\delta_m\) by sequential coupling. The forecast error from retaining the last \(j\) symbols is \(O(\kappa^j)\) in both processes for a common \(\kappa<1\) by (WI3). Couple the suffixes to agree except on probability at most \(j\delta_m\), then extend each with its conditional history. This bounds the scalar \(W_1\) distance by \((j+1)\delta_m+O(\kappa^j)\). Take \(j\) a sufficiently large multiple of \(m^{2/d}\) and reindex by actual state count. This proves (WI5).

## 6. Realizing the order criterion on a singular quotient

For every compact connected effective Riemannian orbifold of dimension \(d\ge2\), arbitrarily small smooth conformal changes make the first positive Laplace eigenvalue simple. This includes the quotient with four-dimensional regular part and least smooth dimension ten in [EX](excess.md) and [RE](review-excess.md). The smooth excess there is a topological lower bound together with a frame-bundle realization, so survives a change of orbifold metric.

Here is the splitting argument. On an eigenspace of energy \(\lambda>0\) the first variation under \(g_t=e^{2t\psi}g\) is given, in an orthonormal basis for the initial volume, by the symmetric form
\[
          \int_X \psi\left[(d-2)\langle du,dv\rangle
                                            -d\lambda uv\right] .
\]
Differentiate the weak energy and the eigenvalue times the mass form. For rigor the two forms are analytic in \(t\) as bounded forms on \(H^1\). The inverse of their sum as a map from the dual to \(H^1\) is analytic by the Neumann series, and its composition with the mass form is compact by the chartwise compact Sobolev embedding. A contour projection onto the isolated cluster and Gram normalization with its varying mass form reduce the first variation to this finite-dimensional calculation.

If no first-order splitting were possible, for two orthonormal real eigenfunctions the off-diagonal expression would vanish for every \(\psi\). Taking smooth tests in the regular part gives the pointwise identity there and hence in every chart. For \(d=2\) it says \(uv=0\). For \(d>2\) it gives \(\Delta(uv)=4\lambda uv/(d-2)\), again forcing \(uv=0\) by the energy sign. This is impossible: eigenfunctions cannot vanish on a nonempty open set. In the examples at issue lift to the closed smooth frame realization and use wave controllability as in [QW](quotient.md), or use local elliptic unique continuation in orbifold charts. Thus some conformal direction splits the repeated first cluster. Arbitrarily small successive changes reduce its multiplicity until it is simple, preserving the gap to all higher clusters already separated.

Choose the resulting metric on the four-dimensional order-36 quotient. Take the smooth random binary sensor of BM and any strictly interior affine normalization, almost surely. At a sufficiently late integer tick, its **one unpaired scalar forecast distribution** now gives (WI4) and (WI5) with \(d=4\), and also the entire stationary law by WI. Its extracted QW space is that quotient by BM §9.3. The ordinary smooth realization must have dimension at least ten by the isotropy and topology argument of RE, and ten suffices. Thus within the ordered class a scalar distribution alone recovers the sharp smooth excess of six. Rescaling a simple-mode smooth four-manifold to the same volume gives the identical leading coefficients, but minimum dimension four with its own generic mark. The *full distribution* distinguishes these examples through QW. Its leading predictive count alone cannot.

## 7. Keeping the original metric when its first mode has multiplicity

There is a second protocol using selection on the observed labels themselves. It is a different experiment from an unweighted ordinary forecast. Use it when the original tick and geometry are fixed and the leading nonconstant eigenvalue of \(K\) is multiple.

At each tick give outcome \(1\) weight \(1+\eta\) and outcome \(0\) weight \(1\), and take the stationary weighted law with long symmetric buffers. Keep one bit every \(N\) ticks. These are public parameters. By the positive-kernel calculation of [I5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md), writing \(a=1+\eta F\), the new mark and its step are
\[
   G=\frac{(1+\eta)F}{1+\eta F},\qquad
   T=S^N,\quad
   S=\rho^{-1}J^{-1}M_{\sqrt a} K M_{\sqrt a}J,\qquad Jv=u v ,
\]
where \(u>0\) is the normalized top eigenfunction of the sandwich, \(\rho\) its top eigenvalue, and the new probability is \(u^2\mu\). The unitary \(J\) here only explains the realization. It need not be provided to the inverse.

For the generic sensors of BM, almost surely \(S\) has a simple leading nonconstant mode seen by \(G\) for every sufficiently small positive \(\eta\). The perturbation on the first excited space \(E\) at zero is the positive step eigenvalue times \(\Pi_E M_F\Pi_E\). For completeness the elementary cyclic-vector argument of I2 extends to compact orbifolds. One can successively split the symmetric compressed matrices by multiplication perturbations: an off-diagonal product of two independent eigenfunctions cannot vanish identically on the regular part. At simple spectrum let a normalized compressed eigenvector \(e_i\) have zero overlap with \(F\). Differentiating the overlap as \(F\) varies in the direction \(v\) gives
\[
  \int v e_i\left(1+\sum_{j\ne i}
           \frac{\langle F,e_j\rangle}{\mu_i-\mu_j}e_j\right),
\]
with \(\mu_i\) the compressed eigenvalues. The integrand coefficient cannot vanish identically: on an open set where \(e_i\ne0\) a positive-energy eigenfunction would have to be constant \(-1\). Thus one can obtain a simple compression with all overlaps nonzero. Adding a constant to \(F\) affects neither property. The associated Krylov determinant is a nonzero polynomial in the finitely many moment coordinates \(\int F e_i,\int F e_i e_j\), and finite spectral perturbations already attain a nonzero value by smooth approximation. Gaussian variation on those finitely many modes gives probability zero to its vanishing, conditional on the remaining tail. More explicitly the determinant is homogeneous under rescaling of the nonconstant perturbation with its maximal-degree part unchanged by any fixed translate. Hence the claimed probability-one conclusion.

By §3 the scalar forecast of this reweighted law is ordered at every sufficiently large \(N\), with no further contrast adjustment. Its marginal alone determines the reweighted table. On the corresponding reached Hilbert space recover \(T\) and multiplication by \(G\), then \(S=T^{1/N}\). The functions
\[
            F=\frac{G}{1+\eta-\eta G},\qquad a=1+\eta F
\]
are known by continuous functional calculus. Form \(R=M_{a^{-1/2}} S M_{a^{-1/2}}\). In the realized model this is \(\rho^{-1}J^{-1}KJ\). Its simple top eigenvector \(J^{-1}1\) belongs to the reached space, since the latter reduces \(R\) and its original unit has positive overlap with that vector. Therefore \(R/\|R\|\) with this recovered normalized unit and the recovered original multipliers gives all original words. The top sign is fixed by the positive overlap. The argument does not assume the same hidden realization on both sides, and works even when that reached space is proper.

The ordering assumption for inversion is now on the selected process. The probe normalization and selection must be known, unless one uses additional rigidity conditions such as those in [U](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse3.md). The exact coefficient of BM for the original law is recovered from the decoded original table. Formula (WI5) was for the unweighted experiment with its own ordering, not a claim about the metric approximation rate after arbitrary reweighting.

## 8. A single scalar distribution that reveals the hidden signs

Every statistic formed measurably from the ordinary output law alone, including its complete forecast marginal and all of its predictive spectra, agrees on the \(2^k\) sign alternatives of [MM](mixed-trees.md). There is nevertheless an unpaired **state-conditional** scalar revealing the alternative. No joint law of named hidden coordinates is required.

Use the construction of MM, allowing each block's projective coupling size to be \(\epsilon_i>0\), so that its signed coefficient is \(\sigma_i\epsilon_i\). Choose \(\epsilon_i^3=\epsilon^3 3^{-i}\) and then \(\epsilon\) small. This change preserves the construction. In (MT9) multiply the \(i\)-th projective derivative triple by \(\epsilon_i\) throughout, and replace the coefficients in the perpendicular-vector test by their products with these nonzero constants. The recovered summed third generator has all coefficients nonzero and the same brackets recover every factor. The unmarked first-variation argument is unchanged since each comparison is within one block. The common analytic perturbation step then applies as before.

Write \(\mu\) for the common normalized product volume and let
\[
       Z_s^\sigma=(e^{s\Delta_\sigma}F)(X_0),\qquad X_0\sim\mu .
\]
For a sufficiently small **single** \(s>0\) even the third scalar moment separates every sign pattern simultaneously. In fact this remains true except at finitely many positive waits.

To prove the assertion subtract the conditional projective-fiber mean of \(e^{s\Delta_\sigma}F\) in its cubic integral. Terms containing any such common basic factor cancel between signs by the harmonic unitary, which fixes basic functions and commutes with their multiplication. At first order the centered part is
\[
        -3s F'(x)\sum_i \sigma_i\epsilon_i q_{A_i}+O(s^2),
              \qquad A_i=\sum_{j=1}^3(a_i)_j S_j ,
\]
using (MT2) on the separate blocks. The remainder is uniform by smooth heat Taylor expansion. Cubing, all mixed blocks vanish at leading order by independent centered projective averages. The normalized spherical sixth moment gives \(\int q_A^3=8\operatorname{tr}(A^3)/105\) for trace-free symmetric three-by-three matrices. Hence
\[
  \mathbb E (Z_s^\sigma)^3-\mathbb E (Z_s^{\sigma'})^3
       =-\tfrac{72}{35}s^3
        \left(\int (F')^3\,\frac{dx}{2\pi}\right)
           C\sum_i(\sigma_i-\sigma'_i)\epsilon_i^3+O(s^4),       \tag{WI6}
\]
where \(C=-b(2b^2+9\delta^2/4)/\sqrt3\) is the common trace of \(A_i^3\). Indeed the first two coefficients have squared sum \(\delta^2\), and the third is \(b>0\). For the likelihood in §2 of MM the derivative cube has mean \(-3/(200\cdot4^3)\). Each signed sum is nonzero for distinct patterns because the first different geometric term dominates the entire remaining tail. There are finitely many pairs. Their differences are analytic on \(s>0\). Each has fixed nonzero sign near infinity by taking the first nonzero combined exponent in the absolutely convergent cubic heat expansion. The possible exponents are locally finite. Together with (WI6) this proves the finite exceptional set assertion.

This identification is relative to the specified finite family of models. The scalar \(Z_s^\sigma\) could be estimated by repeated independent one-bit trials given one common root. Its cubic moment is exactly their three-arm success probability. It is not observed by following a single ordinary record, even for arbitrarily long time. The distinction explains how the ordinary forecast can recover the sharp minimum dimension and still leave a discrete choice of cyclic geometry.

## 9. Predictive asymptotics of the rank-four hierarchy on the circle

There is also a quantitative inverse outside the generic smooth count of BM. In [BH](branches.md) the same one-dimensional measured metric quotient can hide a rank-four heat module, with least ordinary smooth dimension four by [HM](hierarchy-min.md). That rank changes the exact finite-frequency prediction coefficient. The following calculation uses only the one measured binary likelihood in (BH4), with its nonzero second harmonic and the specified phase. It does not assume an alphabet spanning the separate Fourier characters.

Use the half-operator \(C_h\) from [BM, §10](check-predict.md), ordinary tick \(\tau\), and cross-gap \(h\tau\) for any fixed \(h>0\). Thus \(h=1\) compares adjacent half records and \(h=2\) omits the present. Then
\[
        \#\{\lambda_j(C_h^*C_h)\ge e^{-u}\}
                         =8(3u/\tau)^{1/3}+O(1).                \tag{WI7}
\]
The same leading count, in fact with bounded additive error, holds for signed product approximation in total variation or uniform density error and for probability mixtures of independent identical halves with the right marginals. The clock and the nonzero contrast are fixed. By contrast the *same circle mark on the plain unit circle*, with no hidden variables, gives \(2(3u/\tau)^{1/3}+O(1)\). In particular the measured metric circle and likelihood function alone do not determine this coefficient.

### 9.1. Recovering the two orientations and all four slots

In the fixed half-density picture of BH, use the rotating basis \(1,q_r,q_\varphi,t\) and allow complex coefficients. Multiplication by the centered, rescaled mark
\[
                          b=\cos x+\delta\cos(2x+\pi/4)
\]
shifts the integer frequency by \(j=\pm1,\pm2\), with respective nonzero coefficients \(b_j\). At frequency \(n\) the nonpositive generator block \(D_n\) is (BH7), with a fixed Gram matrix and all eigenvalues \(-n^2+O(1+|n|)\). The initial vector at zero is \(F=(1,1/10,0,1/10)^\top\). Write \(J_0=\operatorname{diag}(1,1,-1,1)\), so \(D_{-n}=J_0D_nJ_0\).

We first obtain all vectors through absolute frequency two by signed finite tests of a single half, with a bounded fixed cost. The five characteristic polynomials of \(D_n\), \(n=0,\ldots,4\), are pairwise coprime. To reproduce the finite check take the four diagonal entries and couplings in (BH7) and compute \(\det(zI-D_n)\). The descending coefficient rows modulo \(103\) are
\[
 \begin{pmatrix}
 1&-50&51&-14&0\\
 1&-46&6&42&30\\
 1&-34&46&-4&-33\\
 1&-14&-25&28&-10\\
 1&14&50&-15&24
 \end{pmatrix}.
\]
All ten gcds are one by polynomial division, and the denominators are invertible. On any vector supported there we can thus select an absolute frequency block using a polynomial in positive heat powers with zero constant term, at fixed cost. We may likewise invert the heat inside these finitely many blocks.

For \(n=1,2\), the powers on the projected initial measurement span all pairs
\((v,\omega_n J_0 v)\) in the two orientations of \(n\), where \(\omega_n=b_{-n}/b_n\). Indeed \(F\) is cyclic for each \(D_n\) by the elementary three-step calculation of BH §3, and \(J_0 F=F\). From the pair at frequency two, multiply by \(b\), select absolute frequency one, and undo its heat. The resulting pairs have ratio \(\omega_2\) because \(b_1=b_{-1}\) and no shift crosses from \(2\) to \(-1\) or conversely. Since \(\omega_2\ne\omega_1\), the two pair subspaces span both full orientations at one. From a single orientation of one, another mark and projection give frequency zero and the corresponding single orientation of two. This proves the initialization. Ordinary words implement the projections by blanks. Multiplying by a mark is always followed by a heat wait.

### 9.2. Exact tests with one maximal shift per step

For the omitted-time operator \(B=C_2\), let \(L_n\) denote a common upper bound on the sup-norm cost of producing any unit vector of *either single orientation* at \(|n|\) by \(B\) on a signed cylinder function. For \(n\ge3\), obtain the positive target \(v\) at \(n\) by taking the vector
\[
                     b_2^{-1} e^{-\tau D_n}v
\]
at \(n-2\), then applying \(K M_b\). Its \(n\)-component is exactly \(v\), and the other outputs have absolute frequencies at most \(n-1\). The cost of the starting vector relative to a unit vector at \(n-2\) is at most \(\exp(\tau n^2+C n)\). Each unwanted output has norm at most \(\exp(Cn)\) by the block energy bounds and bounded shifts. Subtract them by induction, using the reflected construction for negative targets. With \(S_n=\max_{0\le j\le n}L_j\), one can take
\[
                 S_n\le e^{\tau n^2+Cn}S_{n-2}+e^{Cn}S_{n-1}.
\]
As \(n^3-(n-2)^3=6n^2+O(n)\), induction with a sufficiently large quadratic allowance gives
\[
          S_n\le\exp\left(\tau n^3/6+O(n^2)\right).              \tag{WI8}
\]
The tests have length \(O(n)\): the new starting vector requires at most one extra step, and unwanted terms are subtracted by parallel signed combinations. Replacing only the outermost heat by \(K^{h/2}\) changes the inverse cost by \(\exp(O_h(n^2+1))\) on the isolated target. This proves the same bound for \(C_h\).

**Matching upper estimate.** Normalize a cylinder column by its own probability. Its \(L^2\) norm is uniformly bounded by heat smoothing at the outer wait, and each recursive step for \(B\) costs only a fixed factor besides the block heat, since both letter probabilities have a uniform floor. A backward path from frequency \(n\) has absolute frequency at least \(|n|-2j\) at the \(j\)-th step. Iterating for \(\lfloor|n|/2\rfloor\) steps, padding a short cylinder with terminal blanks when necessary, gives the coefficient bound
\[
             \exp\left(-\tau|n|^3/6+O_h(n^2+1)\right)             \tag{WI9}
\]
on each oriented block of \(C_h\). Indeed \(\sum_{0\le j< |n|/2}(|n|-2j)^2=|n|^3/6+O(n^2+1)\), and all stepwise linear energy errors sum to \(O(n^2+1)\). The bounded number of possible shifts only costs an exponential in \(|n|\). The estimate passes to the adjoint's \(L^\infty\) image of each mode by conditional martingale convergence on refining cylinders.

For every \(R\) there are \(4(2\lfloor R\rfloor+1)\) real modes through this frequency. Their normalized eigenfunctions are uniformly bounded in the original coordinates by the positive lower bound of \(f\) in BH. Truncation using (WI9) gives error at most \(\exp(-\tau R^3/3+O_h(R^2+1))\). In reverse the tests (WI8) give the identity Gram matrix through that frequency with sup-norm costs \(\exp(\tau R^3/6+O_h(R^2+1))\). The matrix perturbation by a total variation or operator error \(e^{-u}\) has norm at most the count times \(2e^{-u}\) times the squared cost. Taking \(R=(3u/\tau)^{1/3}\) plus or minus a sufficiently large constant therefore proves (WI7) with bounded additive error. For nonnegative mixtures use the head cubature and the \(r+1\) centered tail coordinates of [PP](predict.md). Its hypotheses are the uniform summability just proved, bounded basis coordinates, and the uniform positive lower bound on the initial heat kernel. These hold on the actual compact source, with the reached kernel representing the conditional record density on its word subspace. This adds only a fixed number of terms. The identical argument with a scalar block on the plain circle proves the comparison stated above.

The known maximal shift of two, the clock and the unit circle metric make the factor of four a recovery of the number of internal modes per frequency here. It is not a universal formula equating this number with the least ordinary smooth dimension. That last equality relies on HM for this particular law.

## 10. Generic smooth sensors on a noncyclic heat module

There is a different exponent for a generic smooth sensor on the **same fixed BH manifold**, observing only the base circle. It detects the internal multiplicity over that circle. This case is outside ordinary quotient heat in BM: the measured-circle subspace itself is not invariant under heat.

For the BH family, replace the scalar by a Gaussian analytic perturbation on the circle as in [BP, §2](check-predict.md), with Fourier standard deviations \(\epsilon e^{-a(1+|n|)}\). Use any strictly interior nonconstant affine likelihood of the resulting scalar. Fix \(\tau>0\) and \(h>0\). Almost surely one has
\[
      \#\{\lambda_j(C_h^*C_h)\ge e^{-u}\}
                     \sim 8\sqrt{\frac{u}{\tau(h+2/3)}}.        \tag{WI10}
\]
The same leading count holds for signed and identical-half positive approximation as in §9. The generic observation still has least smooth dimension four at the original tick. Its QW space is the unit circle, and the same generic mark on the plain unit circle gives coefficient two in place of eight.

Almost surely the scalar's gradient algebra separates the circle. Indeed every Fourier pair is present and the first and second phases exclude any preserving reflection, as in BP §4. Regular points are separated by the analytic coordinate-germ argument of BH. Distinct critical points have distinct values almost surely: two-point first jets are onto by finite trigonometric variation, and vanishing of both derivatives and equality of the values have three independent equations on a two-dimensional set of point pairs. Condition on a smooth tail, apply the finite-dimensional submersion argument on each compact set of distinct pairs and take a countable exhaustion. This also deals with any critical-point multiplicity in the scalar argument.

The common reached space now agrees with the original rank-four module. All continuous base multipliers are available by separation, and [BH, §2.2](branches.md) recovers the four slots once these multipliers are known. Conversely (BH5) keeps this module invariant for any base readout. In every smooth competitor the new likelihood is smooth by the generator power domains, and all generated multipliers transfer. Recover the base circle by joint evaluation and use a smooth embedding pair to get a smooth map to it. On this recovered circle one can insert the original BH mark by ordinary continuous functional calculus of the generated multipliers. Thus the original stationary word table of BH agrees as well. The lower bound [HM](hierarchy-min.md) applies, with the original four-manifold supplying the upper bound. The ball property for gradient expressions identifies QW as the circle, as before.

### 10.1. A vector version of the sharp count

More generally assume the word space of a compact ordinary heat experiment has a unitary representation
\[
               L^2(\mathbb T^d;\mathbb R^m)
\]
with constant fiber inner product, the observed multipliers acting by scalar multiplication in the torus variable. Suppose its heat generator in complex Fourier blocks of size \(m\) is Hermitian, with the whole spectrum at label \(n\) lying in
\[
                        Q(n)+[-C(1+|n|),C(1+|n|)]
\]
for a positive definite quadratic form \(Q\). Conjugate blocks correspond at opposite frequencies. Assume the compact heat source gives the usual bounded positive conditional densities and the basis vectors of the blocks as functions on that source have polynomial sup-norm bounds. For an alphabet spanning \(1\) and \(b-1\) generic channels as in BP §2 on the torus, assume the stated representation is indeed the **whole reached space** almost surely. Then the count for a fixed cross gap is
\[
       \#\{\lambda_j(C_h^*C_h)\ge e^{-u}\}
         \sim m V_Q\left[\frac{u}
           {\tau(h+2/(b^{2/d}-1))}\right]^{d/2}.                \tag{WI11}
\]
The rank is a real Weyl multiplicity: the pair of conjugate complex blocks supplies \(2m\) real dimensions. A compact source with a larger invisible part is allowed. The assumption that multiplication acts by a scalar in the same block coordinates matters.

**Proof.** Take \(P_R\) to include every component of each Fourier block with \(Q(n)^{1/2}\le R\), even if the energy ordering cuts through a block. Each projection commutes with heat. The scalar annular multiplier map of (BP4) now acts as its tensor product with an \(m\)-dimensional identity, after a fixed orthonormalization. Its smallest singular value is **unchanged**, at least \(e^{-CR}\) almost surely for all large radii under the same condition \(\kappa^d<b\theta^d,\ \theta<1<\kappa\). Treating the \(m\) components as independent Gaussian samples would be incorrect. It is precisely the full block cutoff that permits the tensor identity.

For clarity the inverse recursion of BP is stable under the within-block energy error. The heat and inverse bounds are
\[
 \|(1-P_R)K\|\le e^{-\tau R^2+O(R)},\qquad
 \|P_R K^{-1}\|\le e^{\tau R^2+O(R)} .
\]
For the omitted-present column operator \(B\) retain prepared maps \(U_R=B G_R\) with \(P_R U_R=I\) and
\(\|(1-P_R)U_R K P_R\|\le e^{-\tau R^2+C_0 R}\).
Density of bounded cylinder columns initializes the finitely many projections on a starting interval, as accurately as needed. The density follows from the assumed reach and the injective first wait. On \(P_{\theta R}\) one then has
\(\|U_R-I\|\le e^{-\tau(1-\theta^2)R^2+O(R)}\).
Therefore the map from \(b\) copies of this inner space given by
\[
           V_R(v_0,\ldots,v_{b-1})=U_Rv_0+\sum_i a_i U_Rv_i
\]
has a projected right inverse \(J_R\) to \(P_{\kappa R}V_R\) of norm at most \(e^{C_1 R}\), by first solving the scalar annulus problem in each component with the adjoint map and then absorbing the inner-space perturbation. Here \(a_i\) are the \(b-1\) channel multipliers. Take \(U_{\kappa R}=K V_R J_R K^{-1}\) on the new ball, prepared by one extra observation. The tail bound closes by choosing \(C_0\) large relative to the fixed errors in the heat estimates and \(C_1\). Summing the costs gives at most \(\tau R^2/(1-\kappa^{-2})+O(R+1)\) for the log inverse norm. Changing only the last wait to \(h/2\) ticks gives log cost at most
\[
                  \tau\left(\frac h2+\frac1{\kappa^2-1}\right)
                                      R^2+O_h(R+1).
\]

Letting \(\kappa\uparrow b^{1/d}\) gives the upper limit for negative log singular values. The energy Weyl count on these blocks is \(m V_Q R^d(1+o(1))\), by enclosing the frequency radii between \(R\pm O(1)\). The exterior-power lower bound (BP10) only uses that counting law, bounded multiplication, the \(b\)-fold first-letter factorization and a positive probability floor for the first letter given the tail. These all hold on the reached space. Iteration for \(B\), then a final application with outer \(K^{h/2}\), gives the reverse cumulative estimate. Monotonicity of the ordered negative logs then gives the pointwise limit, hence (WI11).

The same estimates give the predictor sup-norm bound (BP11): the displayed tail estimate paired against a vector \(w\) controls \(\|K w\|\) by a fixed positive power of \(\|B^*w\|\) times the complementary power of \(\|w\|\). In the conditioning recursion every first-letter multiplication preserves the word space, so the subsequent iteration is exactly that of BP §6. Left singular vector sup bounds use the ambient heat smoothing, which on these blocks follows also by summing the assumed polynomial bounds with Gaussian decay. Thus the proof by singular-coordinate truncation and positive head-tail quadrature transfers with the same leading number for the approximation problems. The lower tests are the finite-cylinder inverses just constructed. This completes the proof. \(\square\)

The four-slot representation (BH7) meets these hypotheses with \(m=4,\ d=1,\ V_Q=2\), proving (WI10). Finite tensor products of such modules admit the same argument for generic scalar functions of the whole base torus whenever all base multipliers are recovered. The multiplicities multiply: independent single-factor operations can be performed on the individual factors starting at the product unit, since the unused factors stay constant. This does not by itself determine the least smooth dimension of those products.

### 10.2. A scalar inverse despite the doubled first mode

The leading positive energy on the rank-four module is at the pair \(n=\pm1\). Indeed write (BH7) in the normalized basis, using \(i q_\varphi\) in the third slot for positive frequency. The nonpositive matrix becomes real symmetric with nonzero off-diagonal entries \(\sqrt3 b_r,2n,\sqrt3 b_z\) on the three indicated edges, all positive for \(n>0\). In energy sign the last three coordinates have energies at least \(2+c\). The coupling of the first to the remaining coordinates has norm \(\sqrt{3(b_r^2+b_z^2)}<1/4\). Interlacing puts the second energy of the zero block at least at \(2+c\), and at \(|n|\ge2\) the lowest energy is at least \(3+c-1/4\). At \(n=1\) the lowest energy is at most \(1+c\) and simple, with a strictly positive real vector by connectedness after a diagonal shift in the nonpositive sign. Its first-harmonic overlap with the initial coefficient \(F\) is nonzero.

In the original complex rotating frame the same vector has purely imaginary third entry of modulus at most \(2/3\) of its second entry, by the third row and the energy bound \(1+c\). Its pairing with its negative-frequency conjugate in the constant fiber inner product is therefore nonzero and real. On the paired two-dimensional eigenspace, the compression of any basic mark has identical diagonal entries and off-diagonal entry a nonzero real multiple of its second Fourier coefficient. The first Fourier coefficient, times the nonzero initial overlap, supplies its projected vector.

For (BH4) the first phase is zero and the second is \(\pi/4\), so the top eigendirection of the compression has nonzero projection of the mark. The same holds almost surely for the generic mark of §10, by independence of the first two Fourier pairs. Consequently the tilt of §7 produces a simple seen first mode **on the reached space** for both these laws. It is enough to work there. The original word space reduces the heat and the weight, contains the positive leading eigenfunction of the sandwich by its overlap with the unit, and contains every transformed word after conjugation by that leading eigenfunction. Centered spectral multiplicities outside it do not enter (WI3). Thus one selected forecast distribution recovers the relevant original table and its sharp smooth dimension four, even though the ordinary rank-one quotient circle alone does not. This argument also explains why the unweighted simple-mode hypothesis was not silently applied to the doubled circle frequencies.

## 11. One fixed unpaired root probability recovers the entire analytic BH family

There is a stronger inverse for the polynomial-density family of [BH](branches.md). No two waits or joint distributions are needed for it. Keep the given BH metric construction and the original single binary likelihood, at any fixed nonzero permissible contrast, throughout the family.

**Theorem WJ.** Outside one countable exceptional set of positive waits \(s\), the probability distribution of the single random variable
\[
                        Z_s=(e^{s\Delta_{g_w}}b)(X_0),
                 \qquad X_0\sim \mu_{g_w},
\]
determines the entire polynomial \(w\), hence the constructed metric and all its tree laws within this family. One may prescribe the wait in any open interval avoiding the exceptional values. For each degree cap a finite list of scalar moments suffices. No uniform finite cap on moment order works when polynomial degree is unrestricted. By contrast every ordinary forecast marginal agrees identically across the entire family. This is another difference between hidden-root and observed-past conditioning.

### 11.1. Eight spectral rates with independent equal-degree sums

Use the moving real matrices \(D_1^{\rm R},D_2^{\rm R}\) from BH §6, and write \(\lambda_{nj}\), \(n=1,2,\ j=1,\ldots,4\), for their eight eigenvalues in the nonpositive sign. They are **affinely independent over \(\mathbb Q\)**, in the sense
\[
         \sum c_{nj}=0,\qquad \sum c_{nj}\lambda_{nj}=0,\qquad
                   c_{nj}\in\mathbb Q
          \quad\Longrightarrow\quad c_{nj}=0 .
                                                                    \tag{WI12}
\]
Here is a small exact verification. Write \(p_n(z)=\det(zI-D_n^{\rm R})\). Reductions at three primes are
\[
\begin{array}{c|l}
  &p_1,\ p_2\text{ in that order}\\ \hline
17 & z(z-8)(z-6)(z-2)\\
   &(z+7)(z^3+6z^2-1)\\
137&(z-57)(z^3+47z^2+61z+50)\\
   &(z+18)(z+39)(z-33)(z-22)\\
107&z^4+53z^3+25z^2+26z-32\\
   &z^4-42z^3+9z^2-42z+42 .
\end{array}
\]
The cubics have no root in their prime fields. Both quartics in the last two rows have gcd one with \(z^{107^2}-z\) modulo \(107\), hence are irreducible. The paired products are square-free at all three primes. These checks use monic modular reduction, with the fixed denominators invertible. Equivalently rescale all roots by a common denominator prime to the three primes to obtain monic integral polynomials.

The two quartics are therefore individually transitive in the joint splitting field. By [the factorization and cycle-type theorem](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf#page=1), there is a three-cycle in either chosen block fixing the other block pointwise. Conjugating and taking inverses gives three-cycles on all triples of that block. In a rational linear relation, cycling any triple of distinct real numbers forces its three coefficients equal. Indeed the two differences obtained by cycling span the trace-zero plane in three real coordinates, since the order-three rotation has no invariant real line there. Thus each block has constant coefficient. The two block traces differ, and the zero-sum condition proves (WI12).

### 11.2. A specialization only in the proof

Subtract the known constant from the forecast probability and undo its known affine scale. Denote the eight quantities \(e^{s\lambda_{nj}}\) by \(z_{nj}\). By (BH7), for each moment order \(l\) the resulting scalar moment is a homogeneous polynomial of degree \(l\) in the eight \(z_{nj}\), with coefficients **linear** in \(w\). Indeed the numerator of the centered response in moving coordinates has the two real harmonics in \(x\) with coefficient vectors
\[
                 e^{sD_n^{\rm R}}F=\sum_{j=1}^4 z_{nj} P_{nj}F ,
\]
where \(P_{nj}\) are the four spectral projections and \(F=(1,\alpha,0,\alpha)^\top\). Division by the fixed \(f\) and integration against \(w f^2/Z\) give the claim. The denominator normalization \(Z\) is fixed in the family. For this linear argument extend the functional to all signed polynomials, still using that same fixed divisor. The nonzero spectral projections \(P_{nj}F\) form a basis for each \(n\) by cyclicity in (BH7).

Consider a *formal* specialization of the eight indeterminates sending the second harmonic vector to zero and the first to \((1,0,0,1)^\top\). The resulting response in the formula is
\[
                      \cos x\,\frac{1+t}{f},\qquad
          f=1+\alpha\left(t+\sqrt{1-t^2}\cos\varphi\right).
\]
Here \(\varphi\) is the azimuth in rotating coordinates, so \(f\) is independent of \(x\). The even moments of this formal response, including order zero, separate all polynomials \(w\). Indeed if a nonzero real polynomial \(h\) gave zero integrals, divide out the positive cosine moments. The signed pushforward of \(h(t)f^2\) times product probability by \(A=(1+t)/f\) would have zero even moments. It has compact support in \([0,\infty)\), so would vanish. But \(h\) has fixed nonzero sign immediately to the right of \(-1\). Since \(f\) has a fixed positive lower and finite upper bound, the sublevel region \(0<A<\delta\) for small \(\delta\) lies entirely in this sign interval and has positive measure. This is impossible.

Fix a polynomial degree cap \(D\). Select \(D+1\) of these even moment functionals independent on \(\mathcal P_D\), possible by finite dimension. The determinant of their rows on the monomial basis is a polynomial in the eight variables, **homogeneous of the sum of the selected orders**, and nonzero by the formal specialization. When \(z_{nj}=e^{s\lambda_{nj}}\), distinct monomials of that homogeneous polynomial have distinct real exponential rates by (WI12). Therefore the determinant is a nonzero finite real exponential sum and has only finitely many real zeros, by induction using Rolle's theorem after division by one exponential.

Taking the union of these exceptional sets over \(D\) proves WJ. The specialization has served solely to certify a nonzero determinant. It does not require setting any additional observed parameter, measuring a second quantity or knowing any hidden angle. No finite list of scalar moments suffices without a degree cap: choose a nonzero polynomial annihilating that finite list and the three normalization tests, and add a sufficiently small multiple to the reference density as in BH. \(\square\)

The argument yields uniqueness also without knowing the degree in advance, by taking a common degree cap for any two candidate polynomials. It gives no uniform conditioning estimate as the unknown degree increases.

## 12. Check of the ordinary minimum in hierarchy-min.md

I checked [HM](hierarchy-min.md), including its dependence on (BA16)–(BA18) in [BD](review-branches.md). The proof supports the ordinary minimum four for the full BH family and does not invoke the star identities to exclude dimension three. The following are the details where the change from the four-arm argument is important.

* The normalized \(1\) on the transported two-dimensional fiber is \(\chi_0+\alpha\chi_3\) after the positive half-density renormalization. In (BH5), \(3b_r/\alpha=P,\ 3b_z/\alpha=D,\ \alpha b_r=a,\ \alpha b_z=b,\ c=a+b\). Subtracting the scalar on this normalized constant gives exactly (HM2). Since the actual area has density \(F^2\rho\) in the resulting coordinates, the determinant of the density times cometric is \(F^{-4}\). This determinant would be unjustified with an arbitrary ambient drift.
* In the first rank-one exclusion the matrix of the three coefficients is an invertible diagonal matrix minus a rank-one matrix on the patch \(k\ne0\). Rank two there identifies its image with the osculating plane, hence its normal annihilates the tangent. The determinant and its derivative give \((D-a-b)\,dk=0\), and this coefficient is nonzero. The second rank-one exclusion uses the compact regular level circle. The maximal arc need only have nonzero \(k\)-derivative in its interior. In the transverse chart the new reciprocal density tends to zero at either endpoint, whereas the density is integrable by change of variables. The subtraction in (HM5) is legitimate on a common compact subarc. A nonzero difference of the \(c_t\)'s at the complex pole makes the coefficients regular after division there. Differentiating the resulting quadratic forces order at least five for the rational candidate \(\Theta\), inconsistent with a quadratic having constant term of order four. The affine reciprocal of \(U\) then gives the stated integrability contradiction.
* For a rank-one coordinate Hessian the level lines of its gradient are straight by symmetry. After the linear ODE for the mixed entry \(V\), the family in (HM7) lies in a finite-dimensional span in the angular variable. This is enough without any analyticity of \(V\) in that parameter. If \(U\) vanishes at both roots it is a multiple of \(F\), giving the nonzero coefficient \(-5\ell_0 F_t\) of the order-four pole. Otherwise a moving order-five pole occurs.
* In (HM10) substitution of the two logarithmic derivatives leaves the Laurent exponents \(-2,\ldots,2\) of \(U\). Its degree-zero coefficient on the right has at most a simple pole. The other side has leading coefficient \(4(XF)(YF)\) at order two. Thus when both directional derivatives are units one gets a nontrivial algebraic equation of degree at most four. The formal comparison is local: fix the ordinary angle at a value where \(D_*\ne0\), expand there with spatial formal series coefficients, then use a Puiseux embedding for the algebraic functions. Derivations extend uniquely in characteristic zero and differentiate \(F\) at fixed \(\xi\). The larger of the pole orders of \(U,V\) increases by one on its differentiated side and cannot do so in the linear right side. This is the contradiction needed for (HM9). No continuation of an unknown smooth metric to complex angles is required.

* The two distinct conjugate root covectors fix the nondegenerate Hessian up to scalar. Since the Hessian of \(\sqrt{1-|u|^2}\) is nonsingular, equality of mixed third derivatives makes the scalar constant on the patch. The signed hemisphere change \(h\mapsto-h,\ C\mapsto-C\) is allowed while keeping the two fixed coordinates. In (HM13) the factor \(16\) is \(e^{4\lambda}(1+zy)^4\). The differentiated determinant equation at the separated pole yields \(Q_*=O((z+\xi)^3)\). Thus (HM14) supplies the three rows required to eliminate the unknown density and its first two \(y\)-derivatives.
* I independently formed the rational expressions in (HM16) from the normal and tangential parts of (HM12). More precisely I took \(T=C\xi\mathcal V\), \(H=C\xi\Lambda-T\cdot q\) and \(L=2T\cdot q_y-H_y-2zH/(1+zy)\). Exact symbolic differentiation and determinant evaluation reproduced the \(z^7\) coefficient at \(y=0\), the displayed cubic constraint at \((1,1)\) for \(B=0\), and both full-degree monic reductions modulo \(101\) from the final remainder. Their gcd was one. Evaluating at the equatorial coordinate after rational extension is legitimate since the vanishing determinant is a polynomial identity after clearing denominators.

This check concerns the lower-dimensional exclusion, not reconstruction of an individual perturbation density from ordinary records. The latter would contradict the identical ordinary laws of BH. The root-state inverse WJ uses a different scalar experiment.
