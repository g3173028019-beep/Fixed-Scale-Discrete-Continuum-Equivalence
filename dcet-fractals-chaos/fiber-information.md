# Information left in a forecast fiber

Use the [cosine experiment](overlap-law.md) near \(r=1/2\), at fixed sufficiently small positive strength. The past is a sequence \(z\), most recent sign first. Write \(Y=\pi_r(z)\) for its scalar forecast in the scaled coordinate, \(Z_n\) for the first \(n\) signs, and \(\nu_r\) for the stationary symbolic law. Let \(h,\chi\) denote its entropy and positive mean log contraction as in (12). Logs are natural and \(x_+=\max(x,0)\). A fixed nonzero affine rescaling of the forecast preserves the limits below.

## 1. A memory law

**Theorem 17.** For Lebesgue-almost every \(r\) in this neighborhood, the following hold.

1. If \(h>\chi\), let \(\nu_{r,y}\) be the conditional law of the past given \(Y=y\). For \((\pi_r)_*\nu_r\)-almost every \(y\), at \(\nu_{r,y}\)-almost every \(z\),
   \[
          \lim_{n\to\infty}-\frac1n\log \nu_{r,y}[Z_n(z)]
                         =h-\chi.                               \tag{41}
   \]
   Thus the conditional law is nonatomic. Its dimension in the resolution of the original probability cylinders is \(h/\chi-1\). In first-disagreement distance \(e^{-j}\) the dimension is \(h-\chi\).
2. For a grid \(Q_{qn}\) of mesh \(e^{-qn}\) on the forecast line, for every \(q>0\),
   \[
      \lim_{n\to\infty}\frac1n H(Z_n\mid Q_{qn}(Y))
        = h-\min(h,\chi)\min(1,q/\chi),\qquad
      \lim_{n\to\infty}\frac1n H(Z_n\mid Y)=(h-\chi)_+ .           \tag{42}
   \]
3. When the pressure root \(S>1\), a positive-length set of scalar forecasts has fibers of Hausdorff dimension **exactly \(S-1\)** in the cylinder metric defined below, even when the stationary forecast law is singular.

For \(\rho_P<\rho<\rho_M\) in (33), almost every parameter gives a positive-length set with positive-dimensional fibers, while a typical stationary forecast determines its sampled past up to a null set by [the typical decoding argument](typical-update.md). For \(\rho>\rho_M\) the scalar forecast leaves a positive amount of uncertainty per sign even at exact real precision.

Use \(d_r(z,z')=W_{z\wedge z'}(r)\) for distinct codes, with \(W_w\) the diameter of the scalar image of the cylinder \([w]\), and zero on the diagonal. This is an ultrametric since child widths decrease strictly. On a fixed fiber, codes agreeing for many signs are resolved by the range of possible forecasts **before** conditioning on \(Y\).

## 2. Uniform density estimates after any given prefix

This proof also applies to the equilibrium law of \(S(r)\phi_r\), using its own entropy and contraction with \(h=S\chi\). Write \(\nu_r\) for either family, with pressure-zero potential \(\Psi_r\). Fix \(r_0\) with \(h_0>\chi_0\). Analyticity of pressure gives \(1<p<2\) and \(1<d<2\) with
\[
                    \mathcal P(p\Psi_0-(p-1)d\phi_0)<0.          \tag{43}
\]
Indeed the derivative in \(p\) at one is \(-h_0+d\chi_0<0\) for suitable \(d\).

On a small parameter neighborhood we have \(|\partial_r\log\nu_r[w]|\le C(1+|w|)\). For the actual law use (37). For the equilibrium law normalize \(\Psi_r\) by the positive transfer eigenfunction so that the transfer operator fixes one. The normalized potential and the invariant functional on Hölder functions depend analytically on the parameter by the transfer theory in [the dimension note](dimensions.md). A cylinder mass equals the integral of \(x\mapsto\exp(S_j\Psi_r(wx))\), \(j=|w|\), using that potential. This function divided by any one of its values has bounded Hölder norm independently of \(j\) by summing variations. Differentiate using the bounded derivative of the invariant functional and \(|\partial_r S_j\Psi_r|\le Cj\).

For a prefix \(w\) of length \(n\), let \(\mu_{r,w}\) be the law of \(Y\) conditioned on \([w]\), rescaled by subtracting the lower endpoint and dividing by \(W_w\). For every \(\eta>0\), on some neighborhood \(I'\) of \(r_0\),
\[
        \int_{I'}\sum_{|w|=n}\nu_r[w]\|f_{r,w}\|_p^p\,dr
                         \le C_\eta e^{\eta n},                  \tag{44}
\]
where \(f_{r,w}\) are densities of these rescaled measures for almost every parameter.

To prove (44) consider tails splitting after a further \(l\) signs with common word \(v\). The rescaled displacement is \((W_{wv}/W_w)D_{wv,x,y}\). The ratio is comparable to \(W_v\) by (34) and summable variations. Its first and second derivatives relative to the ratio cost \(O((1+n+l)^2)\). Transversality (36) has the same constants at every prefix. The conditional cylinder masses \(m_{r,w}(v)=\nu_r[wv]/\nu_r[w]\) are comparable to \(\nu_r[v]\) by Gibbs bounds, with log derivative \(O(1+n+l)\). All constants are uniform near \(r_0\).

Repeat [the annular estimate, §2](overlap-review.md) on the tails. We specify the dependence on \(n\). For \(T=2^j\) truncate the tails to \(J=\lceil C_*\log T\rceil\) signs. Their projected diameters after rescaling are at most \(C\kappa^J\) by the width ratio, so the same \(L^p\) error \(O(T^{-4})\) holds. In the pair estimate (38) use the derivative cutoff \(c'/(1+n+J)^2\). Relative widths on the parameter interval of diameter \(\Delta\) are bounded below by \(c W_v(r_0)e^{-C(1+J)\Delta}\) by comparability with \(W_v\). Differentiating the pair masses costs \(C(1+n+J)\), and the ratio to the reference **unconditional tail** mass product is at most \(C e^{C J\Delta}\) by Gibbs comparability. Hence the exponential loss in \(n\) can be avoided in the conditional estimate. Group tails by the same maxima of
\(\nu_{r_0}[v]\min(T,T^{-1}W_v(r_0)^{-2})\)
over their prefixes. The \(L^1,L^2\) interpolation and (43) give
\[
   \int_{I'}\|A_T\mu_{r,w}\|_p^p\,dr
      \le C(1+n+J)^C e^{C J\Delta}T^{(p-1)(1-d)}+O(T^{-4}).
\]
Here \(A_T\) is a smooth Fourier annulus operator. Shrink \(\Delta\) until the right side decays as a negative power of \(T\) times a polynomial in \(n\). Summing the \(p\)-th roots in \(L^p(dr\,dy)\), including the bounded low frequencies, yields an integrated density bound polynomial in \(n\) uniformly in \(w\). In fact on the fixed smaller interval, summing the bound \(\sup_{I'}\nu_r[w]\le\nu_{r_0}[w]+\int_{I'}|\partial_r\nu_r[w]|\,dr\) over all \(w\) of length \(n\) costs at most \(1+C(1+n)|I'|\). Multiplying by the uniform integrated per-prefix estimate proves (44) with a polynomial in \(n\) on one neighborhood for all tolerances.

## 3. Conditional cylinder information

Take any \(\tau>0\) and \(\eta<(p-1)\tau\). Under sampling of the parameter and past, the probability that
\(f_{r,Z_n}((Y-\min I_{Z_n})/W_{Z_n})>e^{\tau n}\)
is bounded by \(C e^{-(p-1)\tau n+\eta n}\) by (44), where \(I_w\) is the forecast hull. The opposite event with \(f<e^{-\tau n}\) has probability at most \(e^{-\tau n}\) for each parameter admitting these densities because every rescaled density is supported in a unit interval. Borel–Cantelli, countable neighborhood covers for each tolerance and then \(\tau\downarrow0\) prove that the sampled log density is \(o(n)\) for almost every parameter and past. Versions can be chosen measurably by differentiating interval probabilities over a fixed sequence of radii.

If \(f_r\) is the unconditional density, Bayes' formula gives simultaneously for all cylinders, almost everywhere,
\[
       \nu_{r,y}[w]=
         \frac{\nu_r[w]}{W_w f_r(y)}
              f_{r,w}\left(\frac{y-\min I_w}{W_w}\right).
\]
The denominator density is finite and strictly positive at a sampled point. Apply the Gibbs and ergodic rates to the numerator mass and width. This gives (41), and integration gives \(H(Z_n\mid Y)/n\to h-\chi\): the conditional information divided by \(n\) has tail beyond \(u>\log2\) bounded by \(\exp(n(\log2-u))\), by counting the \(2^n\) possible prefixes. The same rates give the claimed local dimensions in the two cylinder metrics. In particular the stationary conditional update distributions are themselves exact dimensional in the real line with exponent \((h-\chi)/\chi_2\) in the window above \(\rho_M\), by [the second-contraction calculation](typical-update.md).

For the equilibrium family this proves a fiber lower bound \(S-1\) on a set of positive Lebesgue measure since its projected law is absolutely continuous. For the upper bound, for each \(s>S-1\),
\[
     \int \sum_{|w|=n} W_w^s\mathbf1_{I_w}(y)\,dy
       =\sum_{|w|=n} W_w^{s+1}
       \ \lesssim\ \exp(n\mathcal P((s+1)\phi)).
\]
The right side is summable. The cylinders in the integrand cover the fiber in the width metric, giving the upper bound for Lebesgue-almost every \(y\) at each fixed parameter. For \(S\le1\) the same argument gives zero as the upper bound. This concludes part 3.

## 4. Finite resolution

For almost every parameter put \(D=\min(1,h/\chi)\). The forecast law is exact dimensional with dimension \(D\) by (32), so \(H(Q_{qn}(Y))=Dqn+o(n)\). For clarity the log grid mass and the log ball mass at the same scale differ by \(o(n)\) in probability: the fraction of mass in cells whose immediate neighbors and themselves carry \(e^{\tau n}\) times their own mass is at most \(3e^{-\tau n}\). The reverse estimate uses containment in a ball. Uniform integrability follows by counting the \(O(e^{qn})\) cells on the bounded range.

A length-\(n\) cylinder intersects at most \(2+e^{qn}W_w\) such cells. Thus for \(q\le\chi\) its mean conditional grid entropy is \(o(n)\) by (34), ergodicity and bounded convergence after division by \(n\). The chain rule gives \(H(Z_n\mid Q_{qn}(Y))=nh-Dqn+o(n)\). For \(q>\chi\), the finer grid determines the grid at \(\chi\) up to two cells. This gives the upper bound \(h-D\chi\) for the normalized conditional entropy. Exact observation can only improve it and its entropy rate is bounded below by zero, or by \(h-\chi\) from (41) when positive. This gives both limits (42). The argument depends on the parameter only through the fixed full-measure statements (32), (41), so all \(q>0\) are covered simultaneously.
