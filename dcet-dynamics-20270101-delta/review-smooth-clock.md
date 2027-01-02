# Two endpoint readings and a fixed auxiliary setting

Under the universal clock assumptions of [SC](smooth-clock.md), two endpoint readings suffice to determine the clock and the sensor's positive spectral measure up to scale with just **one variable setting per trial**. Use that setting once, then repeat one fixed positive setting zero, one or two times. Even one prescribed scalar per positive integer suffices. This holds for arbitrary clock tails and atoms at zero or infinite time. For the stricter diagonal protocol of SC9 there is also a new criterion requiring only negative moments of the finite positive time. There is no moment-determinacy requirement in this criterion.

## 1. One adjustable transition and one fixed anchor

Write the universal clock as \(k(s)=\mathbb E e^{-sT}\) for \(s>0\), \(T\in[0,\infty]\), using \(e^{-s\infty}=0\), and set \(k(0)=1\). Assume \(\Pr(0<T<\infty)>0\). The transition at setting \(s>0\) is \(K_s=k(sL)\). Let \(f\) be the centered sensor with positive spectral measure \(\rho\) on the positive generator energies. The same argument works for any nonzero finite positive measure with locally finite discrete support bounded away from zero. No assumption of moments on that measure is needed here.

Fix \(\tau,\Delta>0\). Denote the endpoint correlation across one transition at \(s\) and \(j\) independent transitions at \(\tau\) by
\[
        A_j(s)=\langle f,K_s K_\tau^j f\rangle
             =\int k(s\lambda)\,k(\tau\lambda)^j\,d\rho(\lambda).
                                                                    \tag{CA1}
\]
Only the two endpoints are observed. In particular \(K_\tau^2\) means composition with a fresh draw of time, not \(K_{2\tau}\).

**Theorem CA.** The sensor mean and the scalar sequence
\[
                     A_{n\bmod 3}(n\Delta),\qquad n\ge1,          \tag{CA2}
\]
determine \(\rho\) and the law of \(T\) up to multiplying all energies by one positive constant and dividing time by that constant. The same conclusion holds if each \(A_j\), \(j=0,1,2\), is supplied on its own set with a positive accumulation point.

**Proof.** For each residue \(j\), the data give the measure of finite products \(\lambda T\), weighted by \(k(\tau\lambda)^j d\rho\). In fact, with \(x=e^{-\Delta\lambda T}\), the known moments have exponents \(b_j+3l\), \(l\ge0\), where \(b_0=3,b_1=1,b_2=2\). They determine the pushforward under \(x\mapsto x^3\) after weighting by \(x^{b_j}\), hence the original measure away from \(x=0\). Analytic continuation of the Laplace transform gives the same result for accumulation sets. In particular identity time is included as product zero.

Restrict each recovered measure to strictly positive finite products. In logarithmic coordinates its Fourier transform is
\[
      \Phi(\xi) D_j(\xi),\quad
      \Phi(\xi)=\mathbb E[{\bf1}_{0<T<\infty}T^{i\xi}],
       \quad D_j(\xi)=\sum_l p_l h_l^j\lambda_l^{i\xi},
       \quad p_l=\rho\{\lambda_l\},\ h_l=k(\tau\lambda_l).
\]
The ordered energies are strictly increasing, and the \(h_l\) strictly decreasing. Normalize the lowest energy to \(1\), dilating time reciprocally. Since \(\Phi(0)>0\) and \(D_0(0)>0\), both ratios \(D_j/D_0\), \(j=1,2\), are known on a real interval around zero. They are determined in particular at \(\xi=i u,\ u>0\). Indeed each \(D_j\) is holomorphic in the upper half-plane and continuous at the real axis by finite mass and the lower energy bound. The cross-products comparing two putative ratios vanish on that interval, so Schwarz reflection across this zero boundary interval and the identity theorem give equality throughout. The denominator is positive on the indicated imaginary ray.

Write \(d_l=p_l/p_1\), \(d_1=1\), and \(R_j(u)=D_j(iu)/D_0(iu)\). Then \(h_1=\lim_{u\to\infty}R_1(u)\). Suppose the first \(r\) triples \((\lambda_l,d_l,h_l)\) are known. Form
\[
        E_j(u)=R_j(u)\sum_{l\le r}d_l\lambda_l^{-u}
                        -\sum_{l\le r}d_l h_l^j\lambda_l^{-u}.
\]
If there is another atom, then
\[
         E_j(u)=d_{r+1}(h_{r+1}^j-h_1^j)
                            \lambda_{r+1}^{-u}(1+o(1)).
\]
This follows by separating the first omitted term in the exact remainder
\(\sum_{l>r}d_l(h_l^j-R_j(u))\lambda_l^{-u}\), using finite mass. Thus \(E_1\) distinguishes termination from continuation. Its exponential decay gives \(\lambda_{r+1}\), the ratio \(E_2/E_1\) gives \(h_{r+1}+h_1\), and the first leading coefficient gives \(d_{r+1}\). This determines the entire list even with repeated eigenvalues combined into one measured atom.

Finally \(A_0(\tau)=p_1\sum_l d_l h_l\), known by the finite-product transform, fixes \(p_1\). Divide the unweighted logarithmic product transform by \(D_0\). Its nonzero set is dense on the real axis by the same reflection argument, so this determines \(\Phi\) everywhere by continuity. Fourier uniqueness recovers the positive finite portion of the time law. The product-zero mass divided by \(\rho((0,\infty))\) gives \(\Pr(T=0)\), and the remaining probability is the mass at infinity. This proves CA. The converse invariance under scaling is immediate.

This procedure uses three kinds of trials, at most three transitions each. It is not the same as requiring every transition within a trial to have the same setting. It also does not prove that both fixed repetitions are necessary. Once the clock is fixed by CA, the pure-heat substitution of [SC8](smooth-clock.md) applies without extra observations at the other gaps.

## 2. The same-setting protocol and times accumulating at zero

Use only \(A(s)=\langle f,K_s f\rangle\) and \(B(s)=\langle f,K_s^2f\rangle\) on either setting set of SC7. These two univariate sequences can also be interlaced on the even and odd ticks of one grid by the argument of CA.

**Theorem CD.** Suppose, in one model only,
\[
               \mathbb E[T^{-u};\ 0<T<\infty]<\infty
                                    \qquad\text{for every }u>0.    \tag{CD1}
\]
Then the two functions above determine the entire clock and \(\rho\) up to scale among arbitrary universal competitors. No upper-tail assumption, positive lower cutoff on \(T\), or ordinary moment determinacy is needed. In particular this treats a lognormal positive time law, and positive times \(T=e^Z\) when \(Z\) has a Gaussian lower tail and an arbitrary upper tail. Identity and reset masses are allowed.

**Normalization.** The diagonal products involve \(\lambda T\) and \(\lambda(T_1+T_2)\). With \(m=\|\rho\|,\ r=\Pr(T<\infty),\ b=\Pr(T=0)\), one has \(A(0+)=mr,\ B(0+)=mr^2,\ A(\infty)=mb\). Thus \(m,r,b\) are fixed. Subtract the identity part and the known linear and constant terms from the squared observation, then normalize the positive finite time draws and the energy weights to probabilities. Scale each model so its least measured energy equals one. The resulting functions have the form
\[
              P h=Q g,\qquad P(h^2)=Q(g^2),                     \tag{CD2}
\]
where \(h,g\) are Laplace transforms of strictly positive finite times and
\[
         P=\sum_{a\ge1}p_a U_a,\quad Q=\sum_{a\ge1}q_a U_a,
                  \qquad (U_a h)(s)=h(as).
\]
The supports are locally finite, the coefficients are probabilities, and \(p_1,q_1>0\). Condition (CD1) holds for the competitor too by the marginal product law, since the negative powers of the energy have strictly positive finite integrals. It follows also directly from \(q_1 g\le Ph\). In particular \(h,g\) belong for each \(u>0\) to \(\mathcal H_u=L^2((0,\infty),s^{2u-1}\,ds)\), using \(e^{-x}\le C_v x^{-v}\) with \(v>u\) for the tail.

**Division by the bottom atom.** On this space \(\|U_a\|=a^{-u}\), and the same norm formula holds on \(L^1((0,\infty),s^{u-1}ds)\). Take \(u_0\) large enough that \(\sum_{a>1} q_a a^{-u_0}<q_1\). By the geometric series
\[
          R=Q^{-1}P=\sum_{a\ge1}r_a U_a,\qquad
          r_1=p_1/q_1,\qquad\sum_a |r_a|a^{-u_0}<\infty .        \tag{CD3}
\]
Its coefficients are independent of \(u\) and locally finite in the multiplicative semigroup of the two supports. Indeed every nonunit factor is bounded away from one. Use this same series on \(\mathcal H_u\) and on \(L^1(s^{2u-1}ds)\), \(u\ge u_0\). Equation (CD2) gives
\[
           g=Rh,\qquad g^2=R(h^2),\qquad
           \frac{\|Rh\|_{\mathcal H_u}^2}{\|h\|_{\mathcal H_u}^2}
                                    =\sum_a r_a a^{-2u}.          \tag{CD4}
\]
The two sides tend to \(r_1^2\) and \(r_1\), so \(r_1=1\).

**The first discrepancy.** Define the positive overlap
\[
             J_u(a)=\frac{\langle h,U_a h\rangle_{\mathcal H_u}}
                              {\|h\|_{\mathcal H_u}^2}.
\]
Cauchy–Schwarz, the logarithmic convexity of a Laplace transform, and Hölder give
\[
 \left(\frac{1+a}{2}\right)^{-2u}\le J_u(a)\le a^{-u},
          \qquad a\longmapsto J_u(a)\quad\text{log-convex}.       \tag{CD5}
\]
For the first inequality use \(h(s)h(as)\ge h((1+a)s/2)^2\) pointwise. For log-convexity use the same weighted interpolation between \(a_1,a_2\) and integrate against the positive weight \(h(s)s^{2u-1}\).

Suppose there is a least \(\beta>1\) with \(r_\beta\ne0\). For fixed \(B>((1+\beta)/2)^2\), (CD5) makes \(J_u(B)/J_u(\beta)\) exponentially small. By log-convexity this holds at every fixed \(a\in(\beta,B)\) as well. There are only finitely many such atoms. For the rest use
\[
           \sum_{a\ge B}|r_a|J_u(a)
                      \le B^{-(u-u_0)}\sum_a |r_a|a^{-u_0}
                      =o(J_u(\beta)).
\]
In (CD4) the quadratic error from \(R-I\) is \(O(\beta^{-2u})\), as is the entire right side minus one. But the linear term on the left is
\[
                   2r_\beta J_u(\beta)+o(J_u(\beta)).
\]
Since \((1+\beta)/2<\beta\), (CD5) gives \(\beta^{-2u}=o(J_u(\beta))\), a contradiction. Thus \(R=I\), the normalized clocks coincide by (CD2)–(CD4), and so do the energy measures by (CD3). Equality of the measures can also be seen directly by evaluating the series on the scalar characters \(a^{-u}\) and successively removing bottom atoms. Restoring the normalizations proves CD.

**A complementary upper-tail criterion.** If the reference positive finite time has all ordinary moments, the moment-ratio proof of SC9 also works when the **energy measure** is Stieltjes determinate, even if the time law is not. Indeed the ratios there give the time moments divided by powers of its mean. Normalize both time means to one. Product moments now give every energy moment. Determinacy identifies the energy measure, then logarithmic deconvolution identifies the time law. This includes a finite spectral sensor and arbitrary positive finite time distribution with all ordinary moments.

## 3. Sharpness of four readings even for separating ordinary metrics

**Theorem CE.** In every \(d\ge3\) there exists a real analytic Riemannian torus with an energy-one eigenfunction \(p_0\) whose sequence of iterates of \(\Gamma(p_0,\cdot)\) on \(p_0\) separates all points. For an affine binary version of \(p_0\), any two clocks agreeing at one give identical words through three observations at all positive integer gaps. In particular
\[
                          e^{-s},\qquad e^{-s^\alpha},
                               \qquad 0<\alpha<1                 \tag{CE1}
\]
first differ at order four by [SC6](smooth-clock.md) or [CT9](clock-tests.md). This is a lower bound for the one-fixed-setting problem, independent of the dilation protocols.

### 3.1. A periodic profile

Use angles of period \(2\pi\) and put
\[
   f(x)=\cos x+\epsilon\sin^5x+\eta\sin^7x,\qquad
   b(x)=-\frac{f''(x)+f(x)}{f'(x)}
       =\frac{\epsilon(20\sin^2x-24\sin^4x)+\eta(42\sin^4x-48\sin^6x)}
              {1-5\epsilon\sin^3x\cos x-7\eta\sin^5x\cos x}.
\]
For sufficiently small parameters the only critical points are \(0,\pi\), and \(b\) is analytic and \(\pi\)-periodic. At zero parameters the derivatives of its average in \(\epsilon,\eta\) are \(1,3/4\), by the even sine integrals. The implicit function theorem gives \(\eta(\epsilon)\), \(\eta(0)=0\), making the average zero. Fix a small \(\epsilon\ne0\). The functions
\[
           h(x)=\int_0^x b(y)\,dy,\qquad c(x)=h(x)/f'(x)^2
\]
are periodic and analytic, since \(h\) vanishes to order at least three at both critical points.

### 3.2. The weighted equation from Riemannian volume alone

Choose positive rationally independent \(a_i\) and set
\(p_0=\sum_i a_i f(x_i),\ v_i=a_i f'(x_i),\ d_i=-2c(x_i)/a_i^2\).
In the ordinary coordinate basis put
\[
 b_{ij}=\frac{d_i+d_j}{d-2}
              -\frac{\sum_k d_k}{(d-1)(d-2)},\qquad
 w_{ij}=v_i e_j-v_j e_i,\qquad
 S=\sum_{i<j}b_{ij} w_{ij}w_{ij}^{\mathsf T}.
\]
Then \(Sv=0\) and \(\sum_{j\ne i}b_{ij}=d_i\), so \(\operatorname{tr} S=\sum_i d_i v_i^2=-2\sum_i h(x_i)\). The cometric \(G=\exp S\) is analytic and positive definite even at the critical points, with
\(Gv=v,\ (\det G)^{-1/2}=\rho=\exp\sum_i h(x_i)\).
The positive Laplace–Beltrami operator therefore satisfies
\[
        Lp_0=-\rho^{-1}\operatorname{div}(\rho Gv)
           =-\sum_i a_i(f''(x_i)+b(x_i)f'(x_i))=p_0 .
\]
There is no separate density parameter. The gradient flow is \(\dot x_i=a_i f'(x_i)\).

### 3.3. Separation and clock ambiguity

Equal gradient-derivative lists give equal scalar trajectories of \(p_0\) by time analyticity. Each coordinate either stays at the minimum \(\pi\) or converges to the maximum zero modulo \(2\pi\). The limiting signed amplitude sums are distinct by rational independence, so the fixed minimum coordinates coincide.

Near the maximum put \(x=X(z)\), using the analytic coordinate
\[
             z=x\exp\!\int_0^x(-1/f'(u)-1/u)\,du .
\]
Then \(\dot z_i=-a_i z_i\) and \(-z X'(z)=f'(X(z))\). Since \(f'(x)=-x+x^3/6+5\epsilon x^4+O(x^5)\),
\[
      X(z)=z-z^3/12-(5\epsilon/3)z^4+O(z^5),\qquad
                       [z^5] f(X(z))=8\epsilon/3\ne0.
\]
At late times \(z_i=u_i e^{-a_i t}\). The convergent expansions of the two scalar trajectories have exponents in the locally finite set of positive integer multiples of the \(a_i\), plus zero. Successive subtraction and large-time limits recover all coefficients by absolute convergence at any sufficiently late time. At exponent \(5a_i\) only the \(i\)-th summand contributes, so \(u_i^5\), hence \(u_i\), agree. The trajectories coincide at late time and thus at their starting points.

Use \(p=1/2+\delta p_0\) for sufficiently small \(\delta>0\). Separation is unchanged. For \(z=k(1)\), the centered two-point moment at gap \(j\) is \(\delta^2 z^j\int p_0^2\); the centered three-point moment with gaps \(j,l\) is \(\delta^3 z^{j+l}\int p_0^3\) by self-adjointness and the eigenfunction equation. Thus every binary word through order three agrees for the clocks in (CE1). They are comparable by a nontrivial Bernstein power, giving the stated sharpness even in dimension four.

### 3.4. An ordinary two-dimensional example

Sharpness extends to dimension two. On the square torus put
\[
 \begin{aligned}
  u(x,y)&=\cos x+\tau\cos y,\qquad \tau>0\text{ irrational},\\
  H(x,y)&=\sin^3x-3\sin x\sin^2 y+3\sin^2x\sin y-\sin^3y,\\
  p_\epsilon&=u+\epsilon u^3 H,\qquad
  \rho_\epsilon=-\Delta_{\rm flat}p_\epsilon/p_\epsilon .
 \end{aligned}
\]
Here \(\Delta_{\rm flat}=\partial_x^2+\partial_y^2\). The quotient extends analytically: \(\Delta_{\rm flat}(u^3H)\) is divisible by \(u\), and the other denominator after cancellation is \(1+\epsilon u^2H\). For small \(\epsilon\ne0\) the extension is positive and close to one. In the conformal metric \(\rho_\epsilon(dx^2+dy^2)\) the probe has eigenvalue one.

At the four critical points of \(u\), the first nonzero Taylor term of \(H\) is a harmonic cubic with both axial coefficients nonzero. Those critical points persist with unchanged values and Hessians; there are no others by compactness, the implicit function theorem and smallness. At each, \(\rho_\epsilon=1\) and \(d\rho_\epsilon=0\) since the harmonic cubic contributes no first derivative to its Laplacian. Thus the two Hessian eigenvalues are rationally independent, the third derivatives along the two eigendirections are nonzero, and all critical values are distinct. This gives separation by [F6](finiteband.md): its local argument only needs the quadratic part of the gradient vector field in orthonormal coordinates, which here coincides with the flat expression since the first metric derivatives and the gradient vanish. Its exponential convergence estimate uses \(x'=Ax+O(|x|^2)\), valid here as well. Affine rescaling gives a separating binary experiment and the same one-energy calculation gives sharpness.

## 4. Independent checks of SC

I found no gap in [SC1–SC9](smooth-clock.md) under their stated hypotheses. The following points clarify the scope of that conclusion.

* **Order calibration.** The positive-gap unitary intertwines the sensor multiplications by injectivity of the leading step. The lower quantile functions of the limiting gradient-square distributions are continuous at interior probability ranks because the supports are intervals. Atoms produce flat portions. Choosing a rank above both masses at zero gives positive limits, and bracketing does not require monotonicity of the successive quantile energies. Smoothness on the two reached spaces corresponds by spectral comparison and ellipticity.
* **Subsequential variation.** After removal of the identity mass the positive remainder of each clock is log-convex, even with a reset component. Its negative logarithm is smooth, increasing, concave and unbounded. If the derivative ratio exceeded \((B/A)^2\) eventually on the geometric windows, the derivative would be integrable. The integral bound on the larger interval controls the positive decreasing factor away from its left endpoint. Every \(L^1\) subsequential limit of the derivatives has the same primitive up to a constant, so convergence in (SC3) follows along those windows.
* **Averaged cutoff.** With the nonnegative weighted Laplacian the transport calculation gives \(\partial_t+2\nabla\varphi\cdot\nabla-L\varphi\). The initial projected characteristic remains a diffeomorphism for uniform small time on the compact parameter set. For \(t=hs\), \(\partial_\tau[(\varphi-\tau p)/t]\) stays bounded away from zero on the tested support at both signs of \(t\). Differentiating the leading integral costs one power of \(s\), and integration over \(hs\) costs another \(h|s|\); extra integrations by parts absorb these powers. The \(O(h^N)\) error integrates over length \(O(1/h)\). Positive autocorrelation measures control the cross variation on \(h\)-intervals by Cauchy–Schwarz on partitions. This justifies smoothing and removal with the \(O(h)\) bound.
* **First-order remainder.** The matched multipliers \(p,G\) and mixed double commutators give commutation of \(D\) with smooth functions of \(G\) on the smooth reached domain. Differentiating \(e^{-itp}Re^{itp}\) is legitimate since \(R\) grows at most linearly in energy. The \(Rv\) contribution is \(O(h)\); the \(Dv\) term is tested against the full ambient space using the real spectral extension, without assuming a localized \(u\) is reached. The constant-patch argument needs self-adjointness of this extension but no commutation outside the reached space.
* **Four readings.** The fourth power expansion gives the factor \(1/2\) in (SC9), including independent draws at infinite time. The lower-order terms under affine shifts cancel by self-adjointness and annihilation of the unit. In the example \(f_b=\cos x+b\cos3x\) the derivative of the limiting defect is \(4(3+4)/8-12\cdot4/8=-5/2\). This defeats the single functional, not the entire four-reading experiment.
* **Dilation.** The positive integer grid determines product measures away from reset axes. In the diagonal case the second product is \(\lambda(T_1+T_2)\) with independent times. In SC8 the zero generator energy contributes a product-zero atom, removed by restricting to finite positive products before logarithmic deconvolution. In the second SC9 proof the first unequal weight gives exponential rate \(\delta(\beta+1)\) on the left of the squared equation. The remaining terms have strictly larger rates, so a subexponential correction at a non-atomic infimum does not affect the contradiction.

Section 2 adds a class accumulating at zero, but leaves open the same-setting diagonal problem for arbitrary clocks with insufficient moments in both directions. The anchored protocol of §1 needs no such tail assumptions.

## 5. One auxiliary transition when only two energies are seen

There is a reduction from three to two transitions if the reference sensor sees at most two positive energies. For this result the sensor spectral measures are as in SC7, with moments of every positive order, but there is no support or moment hypothesis on the competitor's time law.

**Theorem CA2.** The mean, \(A_0(s)\) and \(A_1(s)\) of (CA1) on the indicated setting sets determine the clock and \(\rho\) up to scale among arbitrary smooth competitors whenever the measured positive spectral measure on the reference has one or two atoms. The two functions can again be interlaced on alternate positive grid ticks. This number of transitions is sharp in that class.

Indeed as in §1 one knows the ratio
\[
         R(u)=\frac{\sum_l p_l h_l\lambda_l^{-u}}
                        {\sum_l p_l \lambda_l^{-u}}
\]
for every real \(u\). Here continuation to negative \(u\) is justified by the entire energy transforms, using smoothness. Its limits at \(+\infty\) and \(-\infty\) give respectively the largest and the infimum of all \(h_l=k(\tau\lambda_l)\). For the latter limit, the weights tilted by positive powers concentrate arbitrarily close to the top energy when the support is finite. For unbounded support the weight below any fixed bound tends to zero by comparison with a single atom above it, giving the same conclusion by monotonicity of \(k\).

The normalized first two moments of \(h_l\) under the energy weights are known. The first is \(R(0)\). The second is \(R(0)A_1(\tau)/A_0(\tau)\) by (CA1). Denote the two extreme values by \(b\le a\). For a reference with at most two energies the expectation of the nonnegative function \((a-h)(h-b)\) is zero. It must be zero also for the competitor, whose values lie in the same interval. Thus only the endpoints occur. Strict decrease gives the same number of energies, and the mean gives their relative weights. Their total mass is \(A_0(\tau)/R(0)\). If \(b<a\), the decay rate of \(a-R(u)\) at \(+\infty\) supplies the ratio of the two energies. The unweighted product law then identifies the clock as in §1.

One transition alone can fail even here by the example at the end of [SC7](smooth-clock.md): two modes and a deterministic time or one mode and the corresponding two time atoms give identical single-transition correlations at every setting.
