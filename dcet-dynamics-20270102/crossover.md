# Reading independent critical factors from one unmarked germ

How much of a stationary word law can be inferred from the mass of small balls about **one** typical forecast? In the critical cosine family the first-order local dimension is always one. There is still enough information on that one path of radii to recognize any finite independent product of critical factors, including arbitrarily many equal strengths. Neither product coordinates nor the exponent of the observed metric need be known.

There is a second, samplewise assertion. The limiting fluctuation path of those masses separates the individual last recoverable times when the strengths are distinct. For repeated strengths a precise obstruction survives even if the whole limiting path on all positive times is available. The recognition and the obstruction concern different data.

The more general inverse is **XG in §13**, where even the grouping of coordinates into independent histories is unknown. The essential change for two different views of one history is from a running to a moving Brownian maximum. **Y in §8** gives the exact shifted arcsine law for any subexponential list of prescribed readings. **Z in §12** measures the extra information in that list. **XM and XE in §§14–16** give the full conditional inverse of the moving maximum, including independent choices of hidden maximizing times, the dimension of its contact set, and the law of the excursions in all remaining gaps. The empirical germ and joint convergence results concern the original sign models. The excursion kernel and relative entropy are theorems of their limiting path experiment.

## 1. Experiment and conclusions

Use \(m\ge1\) independent weak critical cosine experiments of [the absolute arcsine theorem](contact.md), all at strictly positive strengths \(\epsilon_i\), with stationary sign laws \(\nu_i\), width rates \(\chi_i=h_i\), asymptotic log-ratio variances \(v_i^2\), and arbitrary prescribed charts \(q_i\). Write
\[
       \mu_i=(T_{q_i})_*\nu_i,\qquad
       \mu=\bigotimes_{i=1}^m\mu_i,\qquad c_i=v_i/\sqrt{\chi_i}.
\]
For the actual forecasts the coordinates can equally be the next-plus probabilities. Each differs from its normalized scalar by an invertible affine change. The entire next-letter probability vector for a product alphabet gives the same metric information. It is the tensor product of the coordinate probability vectors, a Lipschitz map with linear marginals as inverse.

Allow any probability \(\lambda\ll\mu\), including the normalized restriction to any Borel set of positive mass. Let \(F\) be an injective Borel relabeling on a full \(\lambda\)-measure set, into a separable metric space with distance \(d'\), with measurable inverse on its image. Assume for an unknown \(p>0\), at \(\lambda\)-almost every center \(x\), that
\[
 -\log d'(Fx,Fy)=p\,u+o_x(\sqrt u),
              \qquad u=-\log\|x-y\|_\infty\longrightarrow\infty, \tag{X1}
\]
uniformly over nearby \(y\) in the relabeled set. Require inverse continuity at those centers, to prevent points far away entering all the balls. The condition includes arbitrary bi-Lipschitz changes and any allowed fixed power of the metric. A positive-density restriction of the input histories, even one coupling the factors, is included after projection.

**Theorem X.** In this family, for \(\lambda'=F_*\lambda\), the single function
\[
          r\longmapsto\lambda'(B(Fx,r)),\qquad 0<r<r_0
\]
at almost every center determines \(m,p\), the unordered list of all strengths with multiplicities, the individual heat multipliers, and the entire stationary product sign law up to coordinate conventions. The same holds if the masses are known only up to factors with log \(o(\sqrt{\log(1/r)})\). It is enough to use radii \(e^{-n}\) at all sufficiently large integers. The choice of charts is immaterial. The data need not determine the charts.

For a concrete statistic put
\[
 A_x(l)=\log\lambda'(B(Fx,e^{-l})),\qquad
 D=\lim_{l\to\infty}-A_x(l)/l,\qquad G_x(l)=A_x(l)+Dl .
\]
One may use linear interpolation of integer samples and any bounded initial continuation. Then \(D=m/p\). The following is convergence of probability measures on paths, with uniform convergence on compact time intervals as path topology:
\[
 \boxed{\displaystyle
      \frac{1}{\log S}\int_1^S
       \delta_{\{G_x(st)/\sqrt s:\ t\ge0\}}\frac{ds}{s}
          \ \Longrightarrow\
       \mathcal L\!\left(\sum_{i=1}^m\frac{c_i}{\sqrt p}M_i(t):
                                                       t\ge0\right) .} \tag{X2}
\]
Here \(M_i(t)=\max_{0\le r\le t}B_i(r)\) for independent standard Brownian motions. The time-one marginal alone suffices for identification. In (X2) use the interpolated version to work on continuous paths. The raw functions differ negligibly on these scales.

For the product experiment at one fixed positive tick, this germ therefore also determines the minimum smooth dimension \(m\), the minimum directed placement dimension \(m\) under the stationary concentration hypothesis, and the reversible minimum \(m+1\) without concentration. All the placement conclusions allow arbitrary prescribed positive lower spacing and a finite jump cap. We justify this link with the word tests in §5.

## 2. A strong approximation for radial masses

First use one factor and the true coordinate. Put \(Y=T_q(x)\), \(x\sim\nu\). Write \(l=\log(1/r)\) in natural units. On a coupling with a standard Brownian motion \(B\), for every \(\eta>0\) we have almost surely
\[
       l+\log\mu([Y,Y+e^{-l}])
           = c\max_{s\le l} B(s)+O_{\eta,x}(1+l^{1/4+\eta})       \tag{X3}
\]
and the same formula for the left interval and the centered ball, with the **same** Brownian motion. Here and below the constants on a coupling may also depend on the auxiliary randomness.

To see this use [FB and the embedding of (F39)–(F42)](fourier.md). At integer \(l\), the log density of the sampled mesh cell differs from the actual maximum of \(R_i=\log(\nu[Z_i]/W_{Z_i})\) through the width stop by \(O_x(\log(2+l))\) almost surely, by FB and summability. The centered ball contains the cell and is contained in its union with its neighbors. The ratio of the latter mass to the cell mass has mean at most three, by summing neighbors. For a one-sided interval the upper bound follows from the ball. For the lower bound its portion within the sampled cell has mass at least \((2+l)^{-3}\) times the cell mass eventually almost surely, since the conditional rank in that cell is uniform by non-atomicity. Use both ends. Monotonicity interpolates between integer log radii.

Write \(R_i=W(T_i)+O(1)\) in the Brownian exit construction, where \(T_i\) are its times and \(W\) is standard Brownian motion. The unconditional deviations in that proof, or [the bounds before (AC24)](contact.md), give simultaneously almost surely
\[
       T_i=v^2 i+O_x(\sqrt{i\log(2+i)}),\qquad
       -\log W_{Z_i}=\chi i+O_x(\sqrt{i\log(2+i)}).
\]
The width stop at log precision \(l\) therefore has Brownian time \(v^2 l/\chi+O_x(\sqrt{l\log(2+l)})\). On every exit interval the Brownian position differs by a bounded amount from its initial value. The Brownian maximum is unchanged up to \(O_{\eta,x}(1+l^{1/4+\eta})\) on making the displayed time replacement. For detail, on \([0,C2^j]\) the largest Brownian increment at a separation at most \(C'\sqrt{j2^j}\) is \(O_{C,C',\eta}(2^{(1/4+\eta)j})\) almost surely as \(j\to\infty\). Cover by intervals of twice this length with half overlaps and sum the Gaussian reflection tails. Take all integer constants. Brownian scaling now gives (X3), including all real \(l\) by the same modulus bound.

Use independent couplings of (X3). In the sup norm, ball masses multiply. At a typical center the ball probabilities under \(\lambda\) divided by those under \(\mu\) tend to \(d\lambda/d\mu(x)\in(0,\infty)\) by differentiation of finite measures on Euclidean space. We can lift \(\lambda\) to the coupled space by the same density in the centers, so every almost-sure assertion still holds. For \(L\) large, the preimage of a ball of log radius \(L\) in (X1) lies between sup balls of log radii \(L/p\pm o_x(\sqrt L)\). Indeed first bracket at \(L/(2p)\) and \(2L/p\) by the leading slope and inverse continuity, then use the little-oh bound in that range. Thus \(D=m/p\), and after centering
\[
             G_x(L)=\sum_{i=1}^m c_i M_i(L/p)+o_x(\sqrt L)
                                                     \quad\text{a.s.}  \tag{X4}
\]
Here we used the Brownian modulus just proved and the bound for the running maximum by the oscillation of the input over the replaced time interval. The statement remains true with the announced log errors on ball masses. The same modulus also proves the assertion about interpolation.

### Logarithmic averaging

For a vector \(B\) of independent Brownian motions the path maps
\[
             (\Theta_u B)(t)=e^{-u/2}B(e^u t)
\]
preserve its law. Their time-one transformation is mixing: the cross covariances of any fixed finite list of coordinates before and after the transformation at time \(n\) tend to zero by the minimum formula for Brownian covariance. Joint Gaussianity gives asymptotic independence on continuous cylinder tests. Density of finite-coordinate tests in \(L^2\) gives mixing. Apply the ergodic theorem to the integral of a bounded continuous path test over \(u\in[0,1]\) and take integer translates. This gives the empirical limit for \(u\in[0,\log S]\), first for a countable convergence-determining family on continuous path space. The operation of taking componentwise running maxima and their weighted sum is continuous on compact time windows and commutes with the scaling. In (X4) the error after replacing \(L\) by \(st\) and dividing by \(\sqrt s\) tends to zero uniformly on such windows, by separating bounded \(L\) from large \(L\). These are almost-sure conclusions before the density tilt to \(\lambda\). They prove (X2) also after it.

## 3. Recovering the multiset and the absolute scale

Write \(a_i=c_i/\sqrt p\). By reflection the time-one limit in (X2) is \(\sum_i a_i |Z_i|\) for independent standard normals. Let \(H(z)\) be its moment generating function. One uses the recovered probability law here, so passage of unbounded moments through weak empirical convergence is unnecessary. For \(z>0\)
\[
       H(z)=2^m \exp\!\left(\tfrac12 z^2\sum_i a_i^2\right)
                                      \prod_i\Phi(a_i z).        \tag{X5}
\]
First recover \(\sum_i a_i^2=\lim 2z^{-2}\log H(z)\). Removing that exponential gives the limit \(2^m\), hence \(m\) and \(p=m/D\). For the positive list still present, write \(R(z)=\prod_i\Phi(a_i z)\). Then
\[
  \alpha=\lim_{z\to\infty}\frac{\sqrt{-2\log(1-R(z))}}{z}
                 =\min_i a_i,\qquad
  \lim_{z\to\infty}\frac{1-R(z)}{1-\Phi(\alpha z)}
                 =\#\{i:a_i=\alpha\}.
\]
Indeed the smallest coefficient dominates the Gaussian tails, products of two or more tails being negligible. Remove all copies of that factor and repeat. In particular a single value of the usual entropy deficit coefficient, proportional to \(\sum_i a_i\), would lose information that the one-center fluctuation law retains.

On the critical curve the ratio \(v/\sqrt\chi\) determines the strength. The positive root \(r=r_M(\epsilon)\) is analytic and even near zero, with
\[
 r_M=\tfrac12+\tfrac12\epsilon^2+
              \left(\tfrac1{60}+\tfrac14 C_0+O(\epsilon^2)\right)\epsilon^4,
 \qquad C_0=3-\tfrac15+\tfrac1{252}.
\]
By [the critical variance calculation](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md),
\[
              v^2=C_0\epsilon^4+O(\epsilon^6),\qquad
              \chi=\log2+O(\epsilon^4).
\]
For example the leading coefficient of the centered cocycle in [the potential expansions (13)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/dimensions.md) is the series with coefficients \(3\cdot2^{-j}-2^{-3j}/2\) multiplying \(s_0s_j\). Its fair asymptotic variance is their sum of squares \(C_0\). Analyticity of the pressure Hessian gives analytic remainders. Therefore \(v/\sqrt\chi\) is analytic in \(\epsilon^2\) with strictly positive derivative at zero, and strictly increasing throughout a sufficiently weak positive critical curve. Each recovered \(c_i=\sqrt p\,a_i\) determines \(\epsilon_i,r_i\). The signs have their recovered word probabilities \(2^{-|w|}N_1(w)\) from [B1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md), using the corresponding parameters in each factor. Independence determines their full product table.

The argument also separates critical factors from ordinary smooth volume if the metric exponent is fixed. On adjoining an independent \(b\)-dimensional Euclidean factor with positive finite density at almost every sampled point, \(D=(m+b)/p\) and (X2)–(X5) are unchanged. Thus \(m\) is still recovered, and if \(p\) is known so are \(b\) and the strengths. Without either the no-extra-factor assumption or a calibration of \(p\), the equation for \(D\) alone no longer determines \(p\).

## 4. The limiting path knows individual record times

The random continuous path
\[
                            Z(t)=\sum_i a_i M_i(t)
\]
also has an inverse on its own probability space. One realization on \([0,1]\) almost surely determines the multiset \(\{a_i\}\) and the paths
\[
                 \sum_{i:a_i=a} M_i(t)
                           \quad\text{for every distinct }a .   \tag{X6}
\]
The list follows already by averaging \(Z(e^{-u})e^{u/2}\) as \(u\to\infty\), using the same mixing proof for inverse dilation and (X5). No extension beyond the given time interval is required.

For the paths put \(R_i=\{t:B_i(t)=M_i(t)\}\), using \(R_i\) for a time set only in this section. Almost surely the \(R_i\) are pairwise disjoint on \((0,\infty)\). By the reflected Brownian identity used in [CT1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-tangents.md), for each pair their joint law is that of the zero sets of two independent Brownian motions. A planar Brownian motion avoids zero after each fixed positive time almost surely. In fact from radius \(r>0\), before exit from radius \(R>r\) the probability of hitting radius \(\xi<r\) is \(\log(R/r)/\log(R/\xi)\) by stopping the harmonic log radius. Send \(\xi\downarrow0\), then \(R\uparrow\infty\), and use positive rational starts.

On \((0,1)\) each \(R_i\) is the support of \(dM_i\). The inclusion in the record set is immediate. If an open rational interval of constancy contained a record in its interior, stop after the left endpoint at the first return to the level there. Fresh Brownian increments exceed that level arbitrarily soon, a contradiction. Thus the observable support \(R=\operatorname{supp}(dZ)\) is the union of these record sets on that interval. Write \(h(r)=\sqrt{r\log\log(1/r)}\) near zero, with the normalization constant \(C_*\) of CT1 for a fixed Hausdorff convention. The exact measure identity gives
\[
           dM_i=C_*\,\mathcal H^h|_{R_i},\qquad
           \frac{dZ}{C_*\,d(\mathcal H^h|_R)}=a_i
                                        \quad\text{on }R_i      \tag{X7}
\]
almost everywhere in the indicated measure. Indeed the finitely many closed sets are locally separated away from zero. The normalization is universal and can equivalently be fixed by the unit Brownian expectation at time one. Restrict \(dZ\) to a level set of the derivative, divide by its value \(a\), and integrate from zero. This recovers (X6), including endpoints by continuity. These are measurable operations: on compact subintervals use rational open covers for the gauge measure of the closed support and refining dyadic ratios for the Radon–Nikodym derivative.

In particular, for distinct strengths, sorting by increasing strength recovers the last times
\[
             L_i(t)=\sup(R_i\cap[0,t])
                       =\arg\max_{s\le t}B_i(s)
\]
at every fixed \(t>0\) in the observed range, almost surely. There is no need to label the individual Brownian motions. The time supremum agrees with the almost surely unique maximizer at any specified deterministic time.

### A finite-observation meaning of the inverse

Take \(S\to\infty\). In each of the original coordinates use a scalar cell of log precision \(S/p\) with any deterministic translation. Let \(J_{i,S}\) be the largest strict-majority prefix length capped at \(\lfloor S/(p\chi_i)\rfloor\), as in [AC21](contact.md), and put \(Q_{i,S}=p\chi_i J_{i,S}/S\). These are the reading lengths for the original experiment. The unmarked mass statistic \(Z_S(t)=G_x(St)/\sqrt S\) uses only the radial data, and may be linearly interpolated. Then
\[
                (Z_S,(Q_{i,S})_i)
                       \ \Longrightarrow\ (Z,(L_i(1))_i).        \tag{X8}
\]
The same claim holds for independent posterior pairs per factor in place of strict majorities. The sampled center may be reweighted by \(\lambda\) as above, using the original decoders.

For the proof, on the independent coupling use the discrete input path for factor \(i\) at sign index \(\lfloor St/(p\chi_i)\rfloor\), divided by \(\sqrt S\). The exit-time estimate and modulus in (X3) approximate this by \(c_i B_i(St/p)/\sqrt S\), uniformly on compact time windows. Taking its maximum gives the contribution to (X4). For the unweighted experiment, the difference between \(Q_{i,S}\) and the maximizing time of this discrete path through time one tends to zero in probability by joint convergence in AC21 and continuity of the argmax at almost every Brownian path. When changing to \(\lambda\), the same negligible-error assertions hold by absolute continuity. The scaled Brownian paths still converge in law to their ordinary Brownian limits. Indeed the tilt can first be conditioned on the Brownian paths in the coupling, then approximated in \(L^1\) by bounded finite-coordinate functions. Mixing under arbitrary real dilations follows by the same covariance calculation as in §2. These facts give (X8). In particular no assertion about reusing coarse cells after an arbitrary coordinate change is needed.

For distinct strengths this implies, in the order sorted by strength,
\[
      \inf_{f\ {\rm continuous}}
        \lim_{S\to\infty}\mathbb E\|f(Z_S)-(Q_{i,S})_i\|_1=0,    \tag{X9}
\]
where \(f\) takes paths on \([0,1]\) to \([0,1]^m\). By (X8) each limit is the corresponding limiting risk, and the target is a bounded measurable function of \(Z\) by (X7). Approximate that function in \(L^1\) by continuous functions with values in the cube. The same proof treats any fixed finite list of thresholds, since the limiting last times have no fixed atoms. This statement predicts how far decoding reaches, not the individual recovered signs. The limiting distribution in (X8) determines the risks used to choose the approximants. No universal convergence rate under (X1) is claimed.

### An obstruction even to the unordered success count

Suppose \(a_1=a_2\). For any \(0<r<1\), even the number of the two last times \(L_i(1)\) exceeding \(r\) is not measurable with respect to the entire limiting path \(Z\). This remains true if all the other component maxima are also supplied, and if the path is observed up through arbitrary later times.

Fix \(r<u<1\). Given both Brownian histories up to \(u\), their two drawdowns are positive almost surely. For a positive drawdown \(d\), the subsequent maximum-increment path stays zero until first passage of height \(d\), and then follows a fresh Brownian maximum. The first-passage density
\[
                   \frac{d}{\sqrt{2\pi s^3}}e^{-d^2/(2s)}
\]
is strictly positive on \(s>0\). Hence the laws of the whole future increment path for any two positive drawdowns are equivalent as measures. Conditional independence gives equivalence of the law of the two increments to their swapped law. Keep the past maximum paths fixed and splice the swapped future increments onto their respective initial values. The resulting joint law of maximum paths is equivalent to the original one; the sum \(Z\) is unchanged at every time.

With positive probability \(L_1(u)>r>L_2(u)\), the first maximum rises again by time one and the second does not. The first two inequalities have positive probability by the ordinary arcsine law and independence, and both future requirements have positive conditional probabilities at every positive drawdown. The count is one before the swap and two after it. Any measurable function of the retained data correct on a full-measure set would also be correct after this equivalent change, a contradiction. In particular the analogue of (X9) for the count has strictly positive limiting risk. The obstruction concerns the limiting radial path. It makes no claim that additional microscopic statistics unavailable in that path could never resolve a tie.

## 5. Consequences for the two placement dimensions

The product word law recovered in Theorem X has the following ordinary heat realization at unit tick. On a rectangular \(m\)-torus with angle coordinates \(\theta_i\), use
\[
   L=-\sum_i \kappa_i\partial_{\theta_i}^2,\qquad
   \kappa_i=-\log r_i,\qquad
   f_s(\theta)=2^{-m}\prod_{i=1}^m
                      (1+s_i\epsilon_i\sqrt2\cos\theta_i),
                      \quad s\in\{-1,1\}^m .                    \tag{X10}
\]
The probabilities are strictly positive and sum to one. The product model is the ordinary heat model of the corresponding flat metric. The torus here is a realization inferred within the stated input family. The germ does not distinguish adding unobserved factors to a realization.

A closed connected smooth heat realization with smooth probabilities cannot have smaller dimension. Linear combinations of the \(f_s\) include the unit and the individual cosines, by summing with coefficients \(s_i\). The coordinate part of [the one-tick height selector](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/height-selector.md), with \(m\) circles each viewed as a one-dimensional height, transfers their generator and gradient equations
\[
      L x_i=\kappa_i x_i,\qquad
      \Gamma(x_i,x_j)=\delta_{ij}\kappa_i(1-x_i^2).
\]
The joint support is the full cube on the competitor as well. An interior point has \(m\) independent gradients. The proof of this lower bound uses only words of the individual coordinates at one tick, including integer waits. The full alphabet need not be a complete spectral band.

Use countable stationary site realizations at fixed positive lower spacing with some finite jump cap. In the directed comparison assume
\[
        \log N_\pi(e^{-u})=o(u),\qquad
        N_\pi(\eta)=\min\{|F|:\pi(F^c)\le\eta\}.
\]
In the reversible comparison impose detailed balance without this extra hypothesis. The same coordinate words force lower bounds \(m\) and \(m+1\), respectively, by the common elapsed-length selectors and alternating and nested cuts of [the height theorem §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/height-selector.md). Arbitrary positive scales, including all coincidences of the \(\kappa_i\), are allowed there.

For the directed upper bound all the likelihoods in (X10) have finite Fourier support, so [the torus construction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) applies in \(m\) coordinates with localization. For the reversible upper bound include the likelihoods in a full finite Fourier band of the torus and use [the reversible spectral construction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md). Its basis graph has ball growth \(O((1+R)^m)\) by bounded shifts, sufficient for \(m+1\) coordinates. For clarity about positivity, that construction gives the observed eigenfunctions by the active cubature variables \(A_i\) with observed profile ratio one. Their deviations from a common cubature node are at most \(4\varepsilon M_i\) for these finitely many indices, where \(\varepsilon\) is the freely small internal perturbation of the construction. Choose it so all the linear combinations in (X10) remain strictly positive by their uniform positive minima. Their sum remains one by linearity and preservation of the unit. All stationary words of this larger band restrict to the desired ones. The upper bounds also work on each prescribed compact positive interval of heat gaps, with a common finite cap for that interval. The fixed-tick lower tests still apply. Padding the placement by zero coordinates preserves the law and spacing.

For example, one typical local mass function for four independent critical factors can certify a full product word law with least smooth dimension four, least concentrated directed dimension four, and least reversible dimension five. It supplies no sharp lower bound here for unrestricted directed sites without concentration.

## 6. Limits of metric rigidity

There is a sharp scale in the one-factor case. Write \(b(l)=\sqrt{2l\log\log l}\) at large \(l\). By (X3) and the Brownian law of the iterated logarithm, almost surely
\[
 \limsup_{l\to\infty}
                 \frac{l+\log\mu(B(Y,e^{-l}))}{b(l)}=c,\qquad
 \liminf_{l\to\infty}
                 \frac{l+\log\mu(B(Y,e^{-l}))}{b(l)}=0 .         \tag{X11}
\]
For the upper endpoint, the running maximum has the same iterated-logarithm limsup as the path by monotonicity of the normalizer at late times. For the lower endpoint the normalized maxima tend to zero in probability by Brownian scaling, so along a subsequence almost surely. The approximation error is negligible. This holds also for either one-sided interval. Passing to positive-density restrictions in the centered version preserves (X11) by differentiation.

Thus \(c\) is determined even with \(o_x(b(l))\) errors in either radial variable on the original log scale. For a change as in (X1) with \(o_x(b(u))\) in place of the smaller error, \(D=1/p\) and the limsup with centering \(Dl\) becomes \(c/\sqrt p\). Indeed use the same two-sided radius bracket. The Brownian oscillation over \(O(b(l))\) is negligible by the modulus in §2. In particular different strengths admit no positive common measured piece under these changes. Pull a normalized common submeasure back to each original law and compare the almost-sure invariants. This argument needs only inverse continuity and the radial control at almost every center of the common piece.

The corresponding **big-oh** statement is false. For any two critical scalar laws, use their increasing continuous distribution functions on the normalized hulls, \(\mathcal F_1,\mathcal F_2\), and put \(H=\mathcal F_2^{-1}\circ\mathcal F_1\). They are homeomorphisms because of non-atomicity and full interval support at the critical curve, as in [the critical root computation](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). At almost every \(x\) for the first law, both \(x\) and \(H(x)\) satisfy the two one-sided estimates (X11). For \(y\to x\), write \(u=-\log|y-x|\), \(s=-\log|H(y)-H(x)|\). Equality of the corresponding interval masses gives
\[
                          u+O_x(b(u))=s+O_x(b(s)).
\]
First \(s/u\to1\), then \(|s-u|=O_x(b(u))\) uniformly over nearby \(y\). This change carries one entire law to the other. On sets of arbitrarily high prescribed probability the constants and small-radius threshold can be made uniform by exhaustion, using continuity and a countable dense set of endpoints. The example transports probabilities without a specified matching of histories. A switch of chart on the **same history** is a different operation, considered below.

## 7. Switching charts on the same critical history

Return to a single fixed sufficiently weak positive critical experiment. The starting histories of the charts can vary with resolution. For finite or infinite \(p,q\), put
\[
     \delta(p,q)=\|Z_p-Z_q\|,\qquad
     A(w)=N_2(w)/N_1(w)^2,\qquad
     D(w)=N_1(w)N_3(w)/N_2(w)^2,\qquad C(w)=A(w)D(w),
\]
using the normalized plane vectors \(Z_p=V_2(p)-E_2\) and the symmetric minors of [bridges](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md). Here \(Z_p\) denotes only the plane coordinate. Sampled sign prefixes below are denoted by \(U_i\). We have \(W_w(p)\asymp A(w)\) and \(C(w)\asymp\exp S_{|w|}\xi\) for the second-width potential of [the January dimension theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). In particular almost surely
\[
                 -\log C(U_i)=\chi_2 i+o(i),\qquad
                 \theta=\chi/\chi_2\in(0,1).
\]

Here are two geometric estimates for transformed distances. Write \(\Delta_p=T_p(wx)-T_p(wy)\) and similarly for \(q\), with \(n=|w|\). Then
\[
 \begin{split}
  \left|\Delta_q-\frac{W_w(q)}{W_w(p)}\Delta_p\right|
       &\le C_\epsilon\big(0.52^n|\Delta_p|+C(w)\delta(p,q)\big),\\
  |\Delta_p|+|\Delta_q|&\ge c_\epsilon C(w)\delta(p,q)
                    \quad(x_0\ne y_0,\ n\ge n_0).
 \end{split}                                                     \tag{X12}
\]
The first line holds without a split. The distinction is important when one supplies a prefix before comparing all possible continuations.

To prove (X12), put \(u=\bar w\). In the corrected coordinates \(G\) of [B5–B8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md) write \(\Phi(Z)=G(Z,x)-G(Z,y)\). Subtract (B5) at histories \(up,uq\). With the direction \(h_u\) of that formula and
\[
           f_u(Z)=\frac{\langle h_{\bar u},Z\rangle}
                               {1+\langle Z_{\bar u},Z\rangle}
\]
we have
\[
 Z_{up}-Z_{uq}=D(w)\{h_u(f_u(Z_p)-f_u(Z_q))
                              +O_\epsilon(0.52^n\delta(p,q))\}.
\]
The norm of the matrix remainder in (B5) is \(O(0.52^n)\), and the normalized quotient it multiplies is uniformly Lipschitz. Reversal preserves the minors. Moreover \(|f_u(Z_p)-f_u(Z_q)|\asymp\delta(p,q)\). Indeed every nonzero plane secant is in the oriented \(O(\epsilon)\)-slope cone about the leading transverse direction up to sign, by [the proof of (F5)](fourier.md), including a split with termination. The derivative of \(f_u\) in those normalized directions has magnitude bounded below and fixed sign along the joining segment. This also shows \(\delta(p,q)>0\) for all distinct histories.

Consequently \(|\Phi(Z_{up})-\Phi(Z_{uq})|\le C_\epsilon D(w)\delta(p,q)\). If \(x_0\ne y_0\) and \(|\Phi(Z_{up})|\le c_\epsilon' D(w)\delta(p,q)\), then \(|\Phi(Z_u)|\le\epsilon^4\) for large \(n\) by uniform contraction. Estimate (B8), Taylor expansion at \(Z_u\) and the secant formula give the reverse lower bound on the difference of the two \(\Phi\)'s. The error after dividing by \(D(w)\delta(p,q)\) is \(O_\epsilon(0.52^n+D(w))\), by the bounded second derivatives and the fact that both points are \(O_\epsilon(D(w))\) from \(Z_u\). This works even for arbitrarily close distinct \(p,q\). When \(|\Phi(Z_{up})|\) exceeds that threshold, the required lower bound on the sum is immediate.

Finally \(T_{up}\) and \(T_{uq}\) are increasing fractional postcompositions of the corresponding \(G\)'s with uniformly bounded first two derivatives and inverse derivatives on the relevant intervals. The postcompositions differ in \(C^1\) by \(O_\epsilon(0.52^n)\) by [January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md) and contraction of the line and plane coordinates. Subtract the two postcomposed differences, comparing first the two corrected input pairs and then the postcompositions on the same pair. Affine restriction gives (X12). Also there is a continuous positive function on sign histories
\[
          S_{pq}(x)=\lim_{n\to\infty}
                      W_{x|_n}(q)/W_{x|_n}(p),                   \tag{X13}
\]
bounded above and away from zero, with uniform \(O_\epsilon(0.52^n)\) error. This follows by summing the geometric differences of the child log widths after common symbols. Thus the coefficient in the first line of (X12) may be replaced by \(S_{pq}(wx)\).

## 8. Subexponentially many critical readings have just two effective times

For each \(N\) read the same input in finitely many prescribed charts \(p_N,q_{2,N},\ldots,q_{s,N}\), with deterministic grid cells of meshes \(e^{-\chi Nt_i}\), where \(t_1=T=\max_i t_i>0\) and \(t_i>0\). Allow \(s=s_N\) with \(\log(1+s_N)=o(N)\). The histories, secondary times \(0<t_i\le T\) and all grid positions may change with \(N\), with \(T\) fixed. Put
\[
 b_N=\max_{2\le i\le s}
       \frac{(\chi t_i+N^{-1}\log\delta(p_N,q_{i,N}))_+}{\chi_2},
 \qquad b=\lim_N b_N .
\]
An empty maximum is zero and an identical chart contributes zero. Use subsequences if the limit does not exist. In particular \(0\le b\le\theta T<T\). For fixed charts \(b\) is \(\theta\) times the largest time of any chart distinct from the primary one.

**Theorem Y.** For the posterior \(P_N(a)\) assigned to the sampled first \(\lfloor Na\rfloor\) signs by all the cells, \(0<a<T\), one has jointly with the log-ratio path
\[
 \left(-N^{-1/2}\log P_N(a),P_N(a)\right)
       \Longrightarrow
 \left(M^b(T)-M^{\max(a,b)}(T),
             1_{\{\arg\max_{[b,T]} X>a\}}\right),                 \tag{X14}
\]
where \(X=vB\) and \(M^r(t)=\max_{r\le u\le t}X(u)\). The log loss converges also in first moment. In particular the optimal success tends to
\[
       \begin{cases}
           1,&0<a\le b,\\[2mm]
           \dfrac2\pi\arccos\sqrt{\dfrac{a-b}{T-b}},&b<a<T .
        \end{cases}                                               \tag{X15}
\]
The capped strict-majority length, or capped agreement length of two posterior samples, divided by \(N\) converges to \(b+(T-b)U\), where \(U\) has the ordinary arcsine distribution. All statements allow arbitrary grid translations, with no common denominator.

**Proof.** Denote the primary cell by \(Y\) and the full observation by \(V\). Draw two histories independently given \(V\). With probability tending to one their common prefix length \(n\) exceeds the fixed \(n_0\) of (X12). Indeed the primary alone recovers any fixed prefix by [AC15](contact.md) and monotonicity, taking the requested fraction down to zero. Extra data cannot decrease optimal success. If a word is recovered with probability tending to one, its sampled posterior and hence posterior-pair agreement tend to one, by the sum of the squared probabilities being at least the square of the largest entry on each cell.

Suppose \(b>0\) and fix \(0<b_-<b\). If \(n_0\le n<b_-N\), the second line of (X12) for the maximizing chart implies
\[
            -\log C(U_n)\ge\chi_2 b_N N-O(1).
\]
The width law on the first marginal gives \(-\log C(U_n)=\chi_2 n+o_{\Pr}(N)\) uniformly through these depths. This is impossible outside vanishing probability. Thus the sampled posterior of \(U_{\lfloor b_-N\rfloor}\) given \(V\) tends to one.

Conversely, fix \(b<b_+<T\), supply the first \(\lfloor b_+N\rfloor\) signs \(w\), and refine the primary cell by a factor \(\lceil e^{\chi\zeta N}\rceil\) with \(\zeta>0\) fixed. Denote this finer observation by \(Y^+\). Except on a set of words of probability tending to zero, any pair of continuations in a common finer cell has in chart \(i\) a distance bounded by
\[
          C_\epsilon\left(e^{-\chi N(T+\zeta)}
                   +C(w)\delta(p_N,q_{i,N})\right)
                            \le e^{-\chi Nt_i-\xi N}
\]
for some \(\xi>0\), by (X12), the width law and the strict margins. The same event works for the entire list.

For any one secondary chart the sampled value lies within \(e^{-\chi Nt_i-\xi N}\) of one of its grid boundaries with probability \(O(e^{-cN})\), uniformly in the chart and grid. Indeed at this finer mesh the sampled scalar log density exceeds \(\xi N/2\) with probability \(O(e^{-cN})\) by [FB](fourier.md), the bounded martingale approximation and the maximal inequality through \(O(N)\) steps. At most \(C e^{\chi Nt_i}\) fine cells meet the tested boundary neighborhoods, whose remaining mass is therefore \(O(e^{-\xi N/2})\). This also works under bounded drift. A union bound now shows that \(w,Y^+\) determine **all** the measured cells outside vanishing probability. More precisely, with probability tending to one the compatible data have only one possible value of \(V\), because the entire diameter lies on the same side of each boundary as the actual reading.

We record the posterior implications of the two bounds. For a sampled label with posteriors \(P,P'\) before and after supplying additional data, \(\mathbb E[P/P']\le1\), by summing the old entries on the support of each new vector. Moreover
\[
                      \mathbb E[(1-P')/(1-P)]\le1
\]
with \(0/0=0\), by conditional Jensen applied to \(p(1-p)\) on each coordinate. Thus the log loss can increase by at most \(O_{\Pr}(1)\), and convergence to one on any event persists. If there are at most \(C\) further observations possible given the old one, then \(P'\le P/\Pr(\text{sampled extra datum}\mid\text{old})\). The log gain also has upper tail at most \(C e^{-u}\) at height \(u\). All these inequalities allow earlier data to include a supplied word.

For \(a>b\) choose \(b_-<b<b_+<a\), taking \(b_-=0\) when \(b=0\). With the first \(\lfloor Nr\rfloor\) signs supplied, \(r=b_-\) or \(b_+\), the single-cell posterior of the extension through \(a\) has normalized log loss \(M^r(T)-M^a(T)\) and limiting sampled value \(1_{\{\arg\max_{[r,T]}X>a\}}\). Use the ordinary primary horizon \(T\) for \(b_-\), and the finer horizon \(T+\zeta\) in place of \(T\) throughout for \(b_+\). For the log assertion use [F17](fourier.md). For the second, restrict to the supplied word first. In the shifted chart the residual precision is \(\chi NT+\log W_w=\chi N(T-r)+o_{\Pr}(N)\). Here \(T\) denotes the horizon used in that extension, with bounded rounding allowed. The true continuation law differs by bounded two-sided likelihoods from the stationary sign law, so both the sampled posterior and its complement are comparable to those with the reference law. The probability of disagreement between the sampled posterior and the maximizing-time indicator in a given accuracy test tends to zero by AC15 and uniqueness of the Brownian maximum. This statement is uniform over chart and grid and residual lengths with ratio tending to one by the subsequence criterion. It passes through the bounded likelihoods. The maximal modulus of the partial-sum path replaces the random residual length by the deterministic one. The cocycle on restriction changes by bounded terms. This also proves joint convergence with the original path.

The true log loss given \(V\) is at most the primary extension loss at \(b_-\) plus \(O_{\Pr}(1)+o_{\Pr}(1)\), by the chain rule for the already recovered shorter prefix. It is at least the finer primary extension loss at \(b_+\) minus \(O_{\Pr}(1)\). Indeed supply \(w,Y^+\) in addition to \(V\), which can increase the loss only by \(O_{\Pr}(1)\). On the singleton data classes just proved, the further knowledge of \(V\) adds nothing to \(w,Y^+\). Likewise, on the earlier extension's limiting success event the sampled posterior tends to one, and on the later extension's limiting failure event it tends to zero. To formalize these statements take joint subsequential limits with both extension posteriors and use the preceding likelihood bounds. Send \(b_\pm\to b\) and \(\zeta\downarrow0\) on a countable sequence. Continuity and almost-sure uniqueness of the Brownian maximum give (X14). At \(a<b\) use the first agreement result, and at \(a=b>0\) use monotonicity and the limit for \(a\downarrow b\) from above. Uniform integrability follows by comparison with the primary loss via \(\mathbb E[P/P']\le1\) and the first-moment result in AC15. The arcsine formula, the sampled posterior bounds on optimal guessing and the nested length events give (X15) and the two length laws.

The same proof in the bounded drift window (AC14) uses \(X=vB+dt\) and its maximizing time on \([b,T]\), replacing the arc in (X15) by (AC16) with times \(a-b,T-b\). Use \(\chi_N\) for the mesh rates, the current plane vectors in \(\delta\), and the limiting \(\chi_2\) in \(b_N\), with \(\chi t_i\) replaced by \(\chi_N t_i\). The second-width law and (X12) are uniform in a neighborhood of the positive limiting strength by the same contracting recursions. The extension over a residual experiment of length \(N(T-r)\) also has bounded drift after rescaling, so the same conditional comparison applies.

The growth restriction has a sharp scale without a constraint on grid positions. Take \(s_N=\lceil e^{\gamma N}\rceil\) identical primary charts with grids offset by equally spaced multiples of \(e^{-\chi NT}/s_N\) modulo the primary mesh. Their full common refinement is a single mesh of that smaller size. Hence the effective primary horizon becomes \(T+\gamma/\chi\) even though every angular separation vanishes. This changes the limiting success at each fixed positive interior fraction.

## 9. The position inside one critical cell

The very fine information accumulated across a critical history coexists with near-uniformity at any one fixed stage. Write \(\mu\) for the law in any one prescribed chart. At dyadic level \(j\) with arbitrary translation we have
\[
      \sum_{I\in\mathcal D_j}|\mu(I^+)-\mu(I^-)|
                    \le C_\epsilon \frac{\log(2+j)}{\sqrt{1+j}}. \tag{X16}
\]
The constants are uniform in the initial chart, and the same bound holds for parameter sequences in the bounded drift window with \(j\asymp N\).

Take \(L=\lceil C_0\log_2(2+j)\rceil\) with \(C_0\) large in [AC1](contact.md), \(K=\lceil A L\rceil\), \(h=j-K-2\). For large \(j\) split the inputs by the integer \(s=\lceil R_{\tau_h}\rceil\), where \(R_i\) is the mass-to-width log ratio and \(\tau_h\) the width stop at \(2^{-h}\). There are \(O(j)\) labels. Denote the corresponding unnormalized scalar measures by \(m_s\). Each meets AC1 with \(B=e^s>0\) by its defining stop; the positive-\(B\) extension is given with AC13. On its heavy cells the sum of discrepancies, summed also over labels, is \(O_\epsilon(j^{-2})\).

On the remaining label-cell pairs charge their entire \(m_s\)-mass. Except on probability \(O(j^{-2})\) the sampled pair satisfies \(m_s(I)\ge j^{-4}\mu(I)\), by counting the labels. Also the full log density is at least \(\mathcal M_j-C\log j\) outside the same order of exception by FB, with \(\mathcal M_j=\max_{0\le i\le\tau_j}R_i\). Thus nonheaviness gives
\[
                \mathcal M_h-R_{\tau_h}\le C'\log j.
\]
Use [F24](fourier.md), or its bounded drift form from [AC17 and §8](contact.md). This proves (X16).

Let \(I_l\) be the sampled cell at any mesh \(r=e^{-l}\) and let \(U=(Y-\inf I_l)/r\) for its scalar value \(Y\). Then
\[
 \mathbb E\sup_{0\le u\le1}
             |\Pr(U\le u\mid I_l)-u|
                \le C_\epsilon \frac{\log^2(2+l)}{\sqrt{1+l}}.   \tag{X17}
\]
To verify it write \(f_j\) for the density obtained by spreading each dyadic cell's mass uniformly over that cell. Take nested dyadic levels \(j_-<j_+\) with meshes comparable to \(r(1+l)^3\) and \(r(1+l)^{-3}\). Consecutive \(L^1\) differences are the left side of (X16), so \(\|f_{j_-}-f_{j_+}\|_1\) has the indicated bound. Under the coarser density the position is uniform on every \(r\)-cell not crossing a coarse boundary, while the mass of the others is \(O((1+l)^{-3})\) by the constant densities within each coarse cell. To compare \(\mu\) and \(f_{j_+}\) on the initial segments of the \(r\)-cells, allow an arbitrary endpoint per cell. Only fine cells containing the endpoints or parent boundaries can contribute error. The union of these fine cells has \(f_{j_-}\)-mass \(O((1+l)^{-3})\), by counting \(O(1+2^{-j_-}/r)\) fine cells per coarse interval. Use the \(L^1\) comparison to estimate their fine mass and the equality of fine-cell masses with \(\mu\). Each fine cell is counted at most a bounded number of times. Applying this also to the whole \(r\)-cells proves (X17) after multiplying the conditional discrepancies by their cell masses. This is a distribution-function estimate. The conditional positional laws themselves are singular for the critical scalar.

## 10. One cell predicting another forecast

Keep two **distinct fixed** charts \(p,q\) of the same positive critical experiment. Write \(Y=T_p(x),\ V=T_q(x)\), and observe only a grid cell \(I_l\) of \(Y\) at mesh \(e^{-l}\). All grid translations below may be deterministic functions of \(l\). Let \(S_{p\to q}(l,\alpha,h)\) be the greatest probability of predicting \(V\) within \(h e^{-\alpha l}\) from that cell, with \(h,\alpha>0\) fixed. Put \(\mathcal A(r)=2\arccos\sqrt r/\pi\). The following sharp transition includes the mesh itself:
\[
 \boxed{\displaystyle
  \lim_{l\to\infty} S_{p\to q}(l,\alpha,h)=
   \begin{cases}
        \mathcal A(\alpha\theta),&0<\alpha<1,\\
        \mathcal A(\theta)\displaystyle\int
                   \min\{1,2h/S_{pq}(x)\}\,d\nu(x),&\alpha=1,\\
        0,&\alpha>1 .
   \end{cases}}                                                  \tag{X18}
\]
In particular the limiting curve on the mesh itself determines the distribution of the positive width ratio in (X13). If its middle expression divided by \(\mathcal A(\theta)\) is \(f(h)\), then \(f(h)-hf'_+(h)=\Pr(S_{pq}\le 2h)\), including atoms.

Draw \(x'\) independently conditional on \(I_l\), write \(Y',V'\) for its readings and let \(n=|x\wedge x'|\). The key computation is
\[
   \left(\frac{\min(n,l/\chi)}{l/\chi},
                   \frac{-\log|V-V'|}{l}\right)
       \Longrightarrow
                    \left(U,\ \min(1,U/\theta)\right),           \tag{X19}
\]
where \(U\) has the ordinary arcsine law. The convergence is stable against any bounded test of the original input \(x\), with the limiting \(U\) independent of that input. The first coordinate, jointly with its input path, is [AC21](contact.md). The stability follows from its convergence in probability to the maximizing time of the rescaled discrete input path, in the sense that the discrepancy with this time tends to zero. This was proved via joint convergence and continuity of the maximizer in §4. Mixing under Brownian dilation on the coupling proves independence from every fixed bounded input test. Equivalently first approximate the test by an initial cylinder function and use the Gibbs gap beyond that cylinder.

For \(n/(l/\chi)\) in a compact subinterval of \((0,\theta)\), (X12) gives \(|V-V'|\asymp_{\epsilon,p,q} C(U_n)\) outside vanishing probability, since \(|Y-Y'|\le e^{-l}\). The width law is uniform over the indicated range. For \(n/(l/\chi)>\theta+\eta\) with any fixed \(\eta>0\), apply (X12) to their common prefix through depth \(\lfloor(\theta+\eta/2)l/\chi\rfloor\), for \(\theta+\eta<1\). It gives
\[
               e^l\big(V-V'-S_{pq}(x)(Y-Y')\big)
                                  \longrightarrow0              \tag{X20}
\]
in probability on that event. In particular the second exponent is at least \(1-o_{\Pr}(1)\) there. It cannot exceed \(1+\eta\) with positive limiting probability anywhere: given the first input, the chance that \(|V-V'|\le e^{-(1+\eta)l}\) is at most
\[
           \frac{\mu_q(B(V,e^{-(1+\eta)l}))}{\mu_p(I_l)},
                      \qquad \mu_q=(T_q)_*\nu,\quad\mu_p=(T_p)_*\nu .
\]
The numerator is \(e^{-(1+\eta)l+o_{\Pr}(l)}\) by (X3), and the denominator is at least \(e^{-l-o_{\Pr}(l)}\) by cell counting. Truncate the ratio at one. Letting the excluded margins shrink proves (X19).

Here is the transfer from posterior pairs to optimal prediction. For \(0<r<1\) let \(A_l(r)\) denote that the sampled prefix through \(\lfloor r l/\chi\rfloor\) has posterior \(>1/2\) given \(I_l\). The events \(A_l(r)\) and \(\{n\ge\lfloor r l/\chi\rfloor\}\) agree outside probability tending to zero by AC15, since the conditional probability of agreement given \(x\) is its sampled posterior. Let \(\pi_I\) be the conditional law of \(V\) in a cell. For a tolerance \(H\), its greatest mass on an interval of radius \(H\) is \(Q_I(H)\). It is attained by compactness; optimizing cell by cell gives the success probability \(\mathbb E Q_I(H)\).

For \(0<\alpha<1\), set \(H=h e^{-\alpha l}\). Given the first sample, both \(\pi_{I_l}(B(V,H))\) and \(\pi_{I_l}(B(V,2H))\) approach \(1_{A_l(\alpha\theta)}\) in \(L^1\). Indeed the pair events have disagreement probability tending to zero with that same indicator, by (X19) and the absence of an atom at the tested exponent. The first mass is a lower bound for \(Q_{I_l}(H)\). On \(A_l(\alpha\theta)^c\) large \(Q_{I_l}(H)\) has negligible contribution. To see this explicitly, for any event \(A\) on the sampled input, the expected mass of \(A^c\) in any cellwise selected interval of radius \(H\) is at most
\[
         \Pr\{x\in A^c,\ |V-V'|\le 2H\}^{1/2}.
\]
Square the conditional mass, draw the pair and apply Cauchy–Schwarz over cells. Taking \(A=A_l(\alpha\theta)\) gives the desired upper bound after adding \(\Pr(A)\). For \(\alpha>1\) take \(A=\varnothing\) and use the ratio bound above.

At \(\alpha=1\) take \(A=A_l(\theta)\). On \(A^c\) the same pair bound is negligible by (X19) away from the boundary \(U=\theta\), which has probability zero. On \(A\), (X20) holds in probability by first excluding arbitrarily small margins. It implies that, in \(L^1\) weighted by \(1_A\),
\[
             Q_{I_l}(he^{-l})-
                       \min\{1,2h/S_{pq}(x)\}\longrightarrow0.   \tag{X21}
\]
Indeed given the first sample, use the affine prediction of \(V'\) from \(Y'\) with slope \(S_{pq}(x)\) through \((Y,V)\). The conditional probability of error above \(\eta e^{-l}\) has expectation tending to zero on \(A\), for each \(\eta>0\). By (X17) the conditional distribution of \(Y'\) inside its cell has interval discrepancies tending to zero in mean from uniform. Thus test intervals at radii \((h\pm\eta)e^{-l}\) for the affine image, then let \(\eta\downarrow0\), using the uniform lower bound on \(S_{pq}\). The upper bound on the contribution of \(A^c\) to the optimal **success** and (X21) yield (X18). More explicitly, \(A\) itself differs by vanishing probability from a cell-measurable event: the largest posterior probability of a word at that depth exceeds \(1/2\) and the maximizing word is sampled, except on an error of probability tending to zero by AC15. This permits multiplying the cellwise optimum by \(1_A\) when computing its contribution. Finally the asymptotic independence in (X19) applies to \(S_{pq}(x)\).

## 11. An inverse from two success curves without a calibrated coordinate

Let \(F,G\) be injective Borel changes of the two scalar coordinates in §10, with measurable inverse, defined on full-measure subsets. Suppose the inverses are continuous at almost every sampled center relative to the corresponding images, and
\[
 \begin{split}
    -\log|F(y)-F(y')|&=\gamma_1(-\log|y-y'|)+o_y(|\log|y-y'||),\\
    -\log|G(z)-G(z')|&=\gamma_2(-\log|z-z'|)+o_z(|\log|z-z'||)
 \end{split}
\]
there as \(y'\to y,z'\to z\), with unknown fixed positive \(\gamma_i\). These errors can be much larger than in (X1). Observe a cell at log precision \(l\) in the first changed coordinate and predict the second changed coordinate at tolerance \(h e^{-\alpha l}\). For fixed \(h>0\) the limiting success equals
\[
     \begin{cases}
       \mathcal A(\theta\,\alpha\gamma_1/\gamma_2),
                               &0<\alpha\gamma_1/\gamma_2<1,\\
       0,                      &\alpha\gamma_1/\gamma_2>1.
     \end{cases}                                                   \tag{X22}
\]
No statement at the boundary is needed under these weak distortion hypotheses. The result permits replacing \(\nu\) by any fixed probability absolutely continuous with respect to \(\nu\).

For the proof, the limits of (X18) away from the boundary are unchanged if any fixed finite number of guesses is allowed per observed cell. On the bad event the upper bound in the pair argument is merely multiplied by that number. On the good event the first single-guess optimum already succeeds outside vanishing probability, since it attains the full good-event probability and has negligible success elsewhere. These negligible probabilities transfer under any fixed absolutely continuous weighting; the good-event probabilities themselves transfer by stable convergence in (X19), using bounded approximation of the weight. The same reasoning applies to varying grid translations.

Work on sets with probability as close to one as desired on which the displayed powers bound distances uniformly to within arbitrarily small errors in the exponents, in both directions. Such sets are obtained by compact exhaustion and restricting to centers with a common sufficiently small threshold. More explicitly one may first restrict the Borel coordinate maps to large compact continuity pieces, then test the two-sided inequalities on a countable dense set of points there and exhaust by the threshold. Inverse uniform continuity on those compact pieces is automatic. All diameter comparisons below concern only those good points.

For an upper bound, a true first-coordinate cell of log precision \(l(1/\gamma_1+\eta)\) has changed diameter below \(e^{-l}\) on the good set. Hence it meets at most two possible observed cells. The inverse image of a successful target interval, on the good set, has diameter at most \(e^{-l(\alpha/\gamma_2-\eta)}\). Use at most two guesses in the true scalar problem with those rates. For the lower bound decode a true first-coordinate cell of log precision \(l(1/\gamma_1-\eta)\) from the changed cell. The true diameter in a changed cell is at most \(e^{-l(1/\gamma_1-\eta/2)}\) on the good set. Use an arbitrary good representative and a translated true grid; averaging its translation gives probability of a boundary error tending to zero, so a deterministic translation works. Predict the true target with precision \(l(\alpha/\gamma_2+\eta)\). The successful good targets for each guess have changed diameter \(o(e^{-\alpha l})\), so one changed-coordinate guess covers them. Sending the exceptional mass and \(\eta\) to zero proves (X22).

Consequently two small-\(\alpha\) success curves, one in each direction, recover the intrinsic ratio \(\theta\). If \(P_{12}(\alpha),P_{21}(\alpha)\) are their limiting successes, the two numbers
\[
                 \frac{\cos^2(\pi P_{ij}(\alpha)/2)}{\alpha}
\]
are eventually constant as \(\alpha\downarrow0\), with product \(\theta^2\). Their ratio also determines the ratio of the two log calibrations. The invariant \(\theta\) alone determines the entire critical cosine word law. With \(e=\epsilon^2\), the mean minor expansions in [UM §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/unmarked.md) give
\[
  \chi_2=-4\log r+e/2+O(e^2)
             =4\log2-\tfrac72 e+O(e^2),\qquad
  \theta=\tfrac14+\frac{7e}{32\log2}+O(e^2).
\]
Indeed the second log contraction is cohomologous to the third log minor minus the first two. At \(e=0\) each potential is constant, so the first-order change of law makes no contribution. Substitute the critical \(r\) and \(\chi=\log2+O(e^2)\). Analyticity makes this strictly increasing for small positive \(e\). Neither signs nor angular alignments between individual codes have entered the two numerical success tests.

### A natural correspondence cannot be Hölder on any positive piece

By [CR](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-reading.md), \(V\) is a measurable function of \(Y\) almost surely, and conversely. For distinct charts this function has no positive pointwise Hölder exponent at almost every point of **each given positive-measure restriction**, relative to that restriction. This is stronger than its failure to be globally Hölder.

Indeed if the claim failed, pass to a positive set of first centers on which the bound relative to the restriction has common exponent \(\alpha>0\), constant and radius. One may work on compact continuity pieces of the function if needed for measurability. For the posterior pair in (X19) the second center belongs to the original restriction with probability tending to one whenever the first belongs to this positive subset, in the sense that the joint exceptional probability tends to zero. To see this, approximate the indicator of the restriction in \(L^1(\mu_p)\) by a continuous function and use \(|Y-Y'|\le e^{-l}\) and equal marginals. The Hölder bound would force \(|V-V'|\le C e^{-\alpha l}\) on these pairs. But (X19) tested against the fixed positive subset gives strictly positive limiting probability of a second exponent below \(\min(\alpha/2,1/2)\) there. This is impossible.

Thus there are two different conclusions even within a single critical law. Transporting just the scalar probabilities admits the almost linear logarithmic modulus of §6. Transporting the readings of the same hidden history in two distinct charts admits no positive power modulus on a positive part.

## 12. The information in an entire list of readings

There is a finite-resolution version of the two effective times in Theorem Y. It explains why an additional chart changes the recoverable fraction by order one even though its extra entropy is of order only the square root of precision.

Use the fixed critical experiment. Prescribe any finite list of \(s\) charts \(p,q_2,\ldots,q_s\), with meshes \(e^{-\ell_i}\), \(0\le\ell_i\le\ell_1=\ell\), allowing the list to change with precision. Write \(Y\) for the primary cell and \(V\) for the vector of all cells. Define
\[
 R=\max_{i\ge2}(\ell_i+\log\delta(p,q_i))_+,\qquad
 K=\min\{k:C(U_k)\le e^{-R}\},\qquad W=(Y,U_K).
\]
As before identical charts contribute zero and an empty maximum is zero. The width \(C\) and the logarithmic rates use natural units in this section. In particular the one-step ratios of \(C\) are uniformly close to \(1/16\), by its minor formula. Denote self-information by \(I(V)=-\log\Pr(V)\) evaluated at the sampled datum, and likewise for \(W\).

**Theorem Z.** Uniformly in the chart list, lengths and grid positions,
\[
 \begin{split}
       H(W\mid V)&\le C_\epsilon,\qquad
       H(V\mid W)\le C_\epsilon(1+\log s),\\
       H(V)&=\ell-v\sqrt{\frac{2}{\pi\chi}}\sqrt{\ell-\theta R}
                     +\tfrac12\log(1+\ell)+O_\epsilon(1+\log s)
                                                            \tag{X23}
 \end{split}
\]
in the weak window where all plane distances are below one. In the last line the error due to adding cells beyond \(W\) is one-sided, with the lower bound \(H(V)\ge\ell-v\sqrt{2/(\pi\chi)}\sqrt{\ell-\theta R}+\tfrac12\log(1+\ell)-O_\epsilon(1)\). The first line also holds outside criticality throughout the weak window. The lists are fixed before the input is drawn.

**Proof of the first line.** Suppose two histories with the same \(V\) split after \(n\ge n_0\) signs. If \(R>0\), the maximizing chart and (X12) force \(C(U_n)\le C_\epsilon e^{-R}\). Hence \(n\ge K-C_1\) for a fixed integer \(C_1\). When \(R=0\), \(K=0\). Split the fiber of \(V\) into at most \(2^{n_0}\) classes by the first \(n_0\) signs. In each nonempty class choose a reference input and its \(K\). All histories there share its prefix at depth \((K-C_1)_+\). At this earlier prefix the second width is at most a constant times \(e^{-R}\), by the lower bound on contraction ratios. All continuations therefore reach their own cut after at most a bounded number of additional signs. This proves a uniform bound on the number of \(W\)'s per \(V\), independent of the list length.

For the reverse bound take an integer \(j\ge1\). Supply \(j\) more signs after \(U_K\) and subdivide the primary cell into \(2^j\) equal cells. These data have at most \(4^j\) possibilities per \(W\). For any two inputs in one such refined class the first line of (X12) gives
\[
               |\Delta_{q_i}|\le C_\epsilon 2^{-j} e^{-\ell_i}
                                        \qquad(i\ge2).
\]
Indeed \(C(U_{K+j})\le C(U_K)2^{-j}\) and \(e^{-R}\delta(p,q_i)\le e^{-\ell_i}\). In a single chart, uniformly at every mesh \(r\le1\), the probability of being within \(\tau r\) of a grid boundary is at most \(C_\epsilon \tau^{1/2}\) for \(0<\tau<1\). Condition on the word stopped at width \(r\); its hull meets only boundedly many boundary neighborhoods, the restricted width is comparable to \(r\), and the continuation in the restricted chart has [the B2 interval estimate](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md) by Gibbs domination. Sum over the stopping words.

Let \(J\) be the first refinement index at which the refined class of the actual input has just one possible value of \(V\). Then
\[
                   \Pr\{J>j\}\le C_\epsilon\,s\,2^{-j/2}.
\]
The classes are nested. In particular \(J<\infty\) almost surely, \(\mathbb E J\le C_\epsilon(1+\log s)\) and the given refinement plus \(J\) determines \(V\). Using a unary code for \(J\) and the \(2J\) refinement bits gives the conditional entropy bound. Even the self-information comparison has exponential tails beyond these allowances. In one direction the bounded list of \(W\)'s given \(V\) suffices. In the other direction, on \(\{J\le j\}\) at most \(4^j\) values of \(V\) can arise per \(W\), so
\[
       \Pr\{-\log\Pr(V\mid W)>u\}
                   \le C_\epsilon s\,2^{-j/2}+4^j e^{-u}.
\]
Take \(j=\lfloor u/(4\log2)\rfloor\). Use \(I(V)-I(W)=-\log\Pr(V\mid W)+\log\Pr(W\mid V)\). This proves the first line, and gives a separate short proof of the subexponential upper comparison in §8 by refining the primary and the supplied word sufficiently.

**Proof of the entropy expansion.** Write \(L_i=-\log W_{U_i}(p)\) and \(R_i=\log(\nu[U_i]/W_{U_i}(p))\) for the primary quantities. Since \(\ell\ge R\) and the second width has uniformly much faster contraction, \(K\le C(1+R)\) and \(L_K\le \ell/2+C\) deterministically in a sufficiently weak window. The stopped word is a prefix code, so its information is exactly \(-\log\nu[U_K]\). We have
\[
          \mathbb E R_K=O(1),\qquad
          \mathbb E K=R/\chi_2+O(1),\qquad
          \mathbb E|L_K-\theta R|=O(\sqrt{1+R}).                 \tag{X24}
\]
Indeed \(R_i\), \(L_i-\chi i\) and \(-\log C(U_i)-\chi_2 i\) are centered Hölder sums up to bounded errors, hence each differs by a bounded amount from a forward martingale with bounded increments as in [C17](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). Use the same natural extension with the filtration through the first \(i\) signs. Optional stopping at the bounded \(K\) gives bounded means and second moments \(O(1+R)\) for these three quantities. The second width overshoots its threshold by a bounded log amount, proving (X24).

Condition on \(U_K\). For large \(\ell\) the residual log precision is \(\ell-L_K\ge\ell/2-C\). By the conditional form of [F43](fourier.md),
\[
       H(W)=\ell-\mathbb E R_K
           -v\sqrt{\frac{2}{\pi\chi}}\ \mathbb E\sqrt{\ell-L_K}
           +\tfrac12\mathbb E\log(1+\ell-L_K)+O_\epsilon(1).
\]
The square-root term differs from \(\sqrt{\ell-\theta R}\) by bounded mean error by (X24); the logarithm differs from \(\log(1+\ell)\) by bounded error even pointwise. This gives (X23) by the first line. For bounded \(\ell\) the same assertion follows by enlarging the constant using the bounded range of \(W\) and the first line.

In particular, for any two distinct fixed charts at the same precision,
\[
       \lim_{\ell\to\infty}
           \frac{H(I_p,I_q)-H(I_p)}{\ell-H(I_p)}
                                =1-\sqrt{1-\theta}.             \tag{X25}
\]
The two-dimensional and one-dimensional entropies at the same log mesh therefore recover the critical word law by the strict monotonicity in §11. Arbitrary bi-Lipschitz changes of the joint coordinates, even ones mixing the two axes, change the joint grid entropy by only \(O(1)\), by bounded mutual cell intersections. The scalar entropy in this test must still be available separately, also up to its own bi-Lipschitz change. The two-dimensional entropy has linear coefficient **one**. Ordinary information dimension alone would not separate this pair of readings from one reading.

The result gives a further invariant of any **fixed** tuple with two distinct charts. The full second-order coefficient
\[
 v\sqrt{\frac{2}{\pi\chi}}\sqrt{1-\theta}
\]
in its equal-precision entropy is itself analytic in \(e=\epsilon^2\), with strictly positive derivative at zero by §§3 and 11. Thus, knowing only that at least two distinct charts were used, the joint law after an arbitrary bi-Lipschitz embedding already determines the critical word law. This inference does not require retaining even one of the coordinate projections. A tuple of repetitions of a single unknown chart is a different class; its square-root coefficient lacks the factor \(\sqrt{1-\theta}\).

## 13. Unknown grouping of the coordinates

There is a stronger version of Theorem X. A factor may now supply **any nonempty fixed finite tuple of charts of its own history**. Charts within a tuple can repeat. Different factors still have independent histories. Embed the entire joint scalar output by (X1), taking the original norm over all its coordinates. As before arbitrary absolutely continuous weighting is allowed.

**Theorem XG.** A single typical measured germ as in Theorem X determines the number of independent histories, the metric exponent, and all critical strengths, with multiplicities. For each strength it also determines how many of those histories supplied at least two distinct charts. The number of coordinate copies and their assignment to named sensors are not part of this identification. In particular a second reading of a history and an additional independent history can be distinguished without labels or a calibrated distance.

For factor \(i\) put \(\beta_i=0\) if all of its readings use the same chart and \(\beta_i=\theta_i=\chi_i/\chi_{2,i}\) otherwise. The local dimension is still \(D=m/p\), where \(m\) counts histories. The new right side of (X2) is the law of
\[
        Z(t)=\sum_i a_i L_{\beta_i,i}(t),\qquad
        a_i=c_i/\sqrt p,\qquad
        L_{\beta,i}(t)=\max_{\beta t\le s\le t}B_i(s).            \tag{X26}
\]
These moving maxima can be negative. Both their one-time distribution and their covariance at different times will be used.

### Local approximation for one tuple

At log mesh \(\ell\) common to all the tuple coordinates, use the cut \(K\) of §12. For a fixed number of charts the two partitions \(V\) and \(W\) have uniformly bounded mutual intersection numbers. The argument before (X24) gives one direction; for the other use (X12) directly on the cut word and the primary cell. Thus the log masses at the sampled atoms differ by \(O(\log(2+\ell))\) almost surely along all integer \(\ell\), by the elementary two-sided likelihood comparison and summability. The sup ball of radius \(e^{-\ell}\) about the measured vector contains its grid cell and lies in a fixed number of neighboring cells. This changes its sampled log mass by at most the same order almost surely.

As \(K\le\tau_\ell\) for large precision, [F17](fourier.md) simultaneously through all possible \(K\)'s gives
\[
    \ell+\log\Pr\{\text{sampled tuple ball}\}
           =\max_{K\le i\le\tau_\ell} R_i+O_x(\log(2+\ell)).
\]
Here \(\tau_\ell\) denotes the primary stop at width \(e^{-\ell}\), and the ball mass means the probability of the ball at the realized center under the original tuple law. In the case of at least two distinct charts \(R=\ell+O(1)\) in §12, hence \(K=\ell/\chi_2+O_x(\sqrt{\ell\log(2+\ell)})\) by the centered width concentration for \(\xi\); otherwise \(K=0\). The upper stop has the analogous approximation with \(\chi\). Use the exit embedding and the modulus in §2 to adjust **both** endpoints. This proves (X3) for a tuple ball with the right side replaced by
\[
                       c\,L_{\beta}(\ell)
                           +O_{\eta,x}(1+\ell^{1/4+\eta}).
\]
Interpolation to real log radii, multiplication over independent histories, differentiation under absolutely continuous restriction, distortion (X1) and logarithmic averaging work as in §§2–3. The moving-window operation is continuous on continuous paths on compact intervals and commutes with Brownian scaling. This proves (X26).

### Recovering overlaps from covariance

The single-time moment generating function is now
\[
      2^m\exp\!\left(\tfrac12 z^2\sum_i a_i^2\right)
                    \prod_i\Phi\big(z a_i\sqrt{1-\beta_i}\big).    \tag{X27}
\]
Indeed \(L_\beta(1)\) is the sum of an independent \(N(0,\beta)\) variable and \(\sqrt{1-\beta}|Z_0|\) with \(Z_0\) standard normal. Thus (X5)'s procedure gives \(m,p\) and the list of \(a_i\sqrt{1-\beta_i}\), even before distinguishing the types.

For \(u\ge1\) write \(K_\beta(u)\) for
\[
 \frac{1+\beta}{2}
              -\operatorname{Cov}(L_\beta(1),L_\beta(u)).
\]
The needed feature is an exact support endpoint:
\[
 \begin{array}{ll}
   K_0(u)>0\text{ for all finite }u,\quad K_0(u)\to0 ,
      \\[1mm]
   K_\beta(u)>0\ \text{if }1\le u<1/\beta,\quad
   K_\beta(u)=0\ \text{if }u\ge1/\beta
                                  & (0<\beta<1).
 \end{array}                                                       \tag{X28}
\]
To prove it let \(B'\) be independent of \(B\), write \(\tau_1\) for the maximizer of \(B\) on \([\beta,1]\), and \(\tau_u^r\) for that of \(rB+\sqrt{1-r^2}B'\) on \([\beta u,u]\). Gaussian interpolation gives
\[
      \operatorname{Cov}(L_\beta(1),L_\beta(u))
               =\int_0^1\mathbb E\min(\tau_1,\tau_u^r)\,dr .
\]
For detail, first use finite time grids with a common refinement, representing path values by sums of independent standard normals times square roots of the increment lengths. For smooth maxima \(f,g\), differentiating \(\mathbb E f(Z)g(rZ+\sqrt{1-r^2}Z')\) in \(r\) and integrating by parts in the two Gaussian vectors gives the expected inner product of their gradients. Integrate from zero to one. Approximate the maxima by scaled log-sum-exponentials with inverse temperature tending to infinity. Their limiting gradients are the vectors of square roots of increment lengths through the selected time, zero afterwards. The inner product is the earlier time. It is bounded by one even before the limit since the approximating gradients are convex combinations. Pass to dense grids using uniqueness of the maximizers and square integrability of the path supremum.

Since \(\mathbb E\tau_1=(1+\beta)/2\), \(K_\beta(u)\) is the integral of \(\mathbb E(\tau_1-\tau_u^r)_+\). It vanishes for disjoint interiors in the stated order. With a nontrivial overlap this expectation is strictly positive at \(r=0\) by independence and full support of the two maximizing times on their intervals. It is continuous there by path continuity and uniqueness of the second maximizer. For \(\beta=0\) the integral is bounded by \(\Pr(\tau_u^r\le1)\to0\), independent of \(r\). This proves (X28).

The limiting covariance as the second time goes to infinity exists. Subtract the covariance at \(u\) from that limit. The result is \(\sum_i a_i^2 K_{\beta_i}(u)\). Dividing by \(K_0(u)\) at sufficiently large \(u\) gives exactly the total squared weight of the single-chart factors, as there are finitely many positive \(\beta_i\). Remove this term. Unless the remainder is zero, the right endpoint of its positive set is \(1/\beta_{\min}\) for the smallest remaining \(\beta_i\). Dividing the remainder by \(K_{\beta_{\min}}\) immediately to the left of that endpoint gives the squared weight for that group. Subtract and repeat.

Each positive \(\beta_i\) determines the corresponding strength by §11. Hence the individual \(a_i\) there is known from (X3)'s coefficient and \(p\); division of the squared weight by \(a_i^2\) gives the exact multiplicity. Remove the associated entries from (X27)'s list. All remaining entries are the actual \(a_i\) of single-chart factors, recovered as in §3. This proves Theorem XG. It also works with just one realization of the limiting path on \([0,1]\), by inverse dilation as in §4. To obtain covariances at a time ratio \(u>1\) it suffices to use times \(1/u,1\) and rescale.

For example, one scalar and two perfectly identical copies of it cannot be distinguished under arbitrary bi-Lipschitz changes. Their diagonal embedding is already an isometry in the sup norm. Theorem XG detects the first **distinct** additional chart of the same history, and recovers all independent factors even in the presence of such unseen repetitions. The dimensions in §5 refer to the original sign table on those independent histories.

## 14. Exactly what a moving maximum forgets

In the one-chart case the path of the running maximum determined the last recoverable time. For two different fixed charts, §§8 and 13 replace these by the pair
\[
        L(t)=\max_{\beta t\le s\le t}B(s),\qquad
        T(t)=\arg\max_{\beta t\le s\le t}B(s),
                                     \qquad 0<\beta<1.          \tag{X29}
\]
Here \(\beta=\theta\) in the critical model, and a known positive vertical multiplier can be removed. The following inverse is a statement purely about Brownian motion, valid for every \(0<\beta<1\). Use the almost surely unique maximizers at all deterministic times in any given countable list.

**Theorem XM.** Observe the entire path \(L\) on \((0,\infty)\). At a fixed time \(t\), let \([A,D]\) be the maximal interval of constancy of \(L\) containing \(t\), and put \(h=L(t)\). Almost surely \(A<t<D\). On a small interval immediately to either side the values are strictly below or strictly above \(h\). The following rules recover the complete conditional law of \(T(t)\).

* If the left neighbor is below \(h\), then \(T(t)=A\). If the right neighbor is below \(h\), then \(T(t)=\beta D\). Both rules coincide if both apply.
* When both neighbors are above \(h\), call the plateau hidden. Then \(\beta D<A\). With \(g=\beta A,\ d=D\), the conditional law of \(T(t)\) has density proportional to
\[
                   \frac{1_{\{\beta d<s<g/\beta\}}}
                                 {[(s-g)(d-s)]^{3/2}}\,ds.      \tag{X30}
\]
* For any countable list of times, take one draw per hidden plateau, independently conditional on \(L\), and use the same draw throughout that plateau. This supplies the joint conditional law for the whole list.

The density in (X30) is positive on the whole stated open interval. Thus whenever that interval straddles a requested prefix depth the limiting radial path alone cannot decide the associated recovery event.

### Identifying the plateau

Fix \(t>0\) and write \(\tau=T(t)\). The maximizing time is interior. Let \(g\) be the last time of height \(h\) before \(\beta t\), using zero if there is no such crossing, and \(d\) the first time of height \(h\) after \(t\). Almost surely \(g<\beta t<\tau<t<d<\infty\). The path in \((g,d)\) is strictly below \(h\) except at \(\tau\). Immediately past \(d\) there are points above \(h\) arbitrarily close, likewise immediately before \(g\) if \(g>0\). These properties follow by conditioning on the middle interval and using first passage for the future Brownian motion and for the reversed Brownian bridge before \(\beta t\). On compact subintervals before its terminal time that bridge is absolutely continuous with respect to Brownian motion started at its initial value. The same conditioning gives zero probability to \(g=\beta\tau\) and \(d=\tau/\beta\).

For a moving window to stay inside \([g,d]\) and contain \(\tau\), its right endpoint must be in
\[
            [A,D]=[\max(\tau,g/\beta),\,\min(\tau/\beta,d)].
\]
On this interval \(L=h\). Immediately before \(A\), either the right endpoint is still below the time \(\tau\) and there is no height \(h\) in the window, or the window includes a left neighborhood of \(g>0\) with values above \(h\). Immediately after \(D\) the corresponding alternatives are exclusion of \(\tau\) at the left end, or inclusion of a right neighborhood of \(d\). This proves the observed plateau and the two deterministic rules. In the hidden case \(A=g/\beta,\ D=d\), with \(\beta d<\tau<g/\beta\).

In that case all values of \(L\) are determined by \(g,d,h\) and the Brownian path **outside** \((g,d)\). Indeed a window entirely inside \([g,d]\) has right endpoint in \([A,D]\) and contains \(\tau\). A window intersecting the interior but extending strictly to the left of \(g\) or right of \(d\) sees a value strictly larger than \(h\) outside. Thus the position of the sole interior contact is irrelevant to the observed path.

### Disintegration at the neighboring crossings

Put \(b=\beta t,\ x=B(b),\ y=B(t)\), and write \(p_u(z)\) for the centered Gaussian density of variance \(u\) and \(k_u(z)=z p_u(z)/u\) for the time-\(u\) first-passage density over \(z>0\). Conditional on \(x\), the joint density of \(h,s=\tau,y\) on the middle interval is
\[
                         2k_{s-b}(h-x)k_{t-s}(h-y)
                          \quad (h>\max(x,y),\ b<s<t).           \tag{X31}
\]
One proof first stops at a trial height \(h_0>x\). Given that first passage at \(s\), the endpoint density at \(y<h_0\) subject to staying below \(h_0+\delta\) is \(p_{t-s}(h_0-y)-p_{t-s}(h_0+2\delta-y)\) by reflection. Divide by \(\delta\) and let it decrease to zero. For compactly supported continuous tests inside the indicated open region the convergence is uniform on the tested variables. On the path side this calculation integrates \(h_0\) over the last \(\delta\) units below the actual maximum; the hitting times there tend to its unique time. This proves (X31), with the excluded boundaries null.

Given \(x,h\), the reversed bridge from \(x\) to zero on the earlier interval first hits \(h\) at reverse duration \(b-g\), on the part \(g>0\), with density
\[
                     k_{b-g}(h-x)\,p_g(h)/p_b(x).
\]
This follows by conditioning the Brownian first hit on the final endpoint. Beyond the hit, in reversed time, the rest is a bridge from \(h\) to zero. In forward time the portion after \(t\) first hits \(h\) at \(d\) with density \(k_{d-t}(h-y)\), and the remaining future is fresh Brownian motion from \(h\). Thus on \(0<g<b<s<t<d\), after including the initial density \(p_b(x)\), the conditional kernels for the two exterior paths depend only on \(g,d,h\). Integrate out \(x,y<h\) using
\[
             \int_0^\infty k_u(z)k_v(z)\,dz
                           =\frac{1}{2\sqrt{2\pi}(u+v)^{3/2}} .
\]
The resulting joint density in \(g,h,s,d\) is
\[
                   \frac{p_g(h)}{4\pi[(s-g)(d-s)]^{3/2}}.       \tag{X32}
\]
For a hidden plateau the only additional restrictions are \(g>\beta s\) and \(d<s/\beta\). Since \(g<b\) and \(d>t\), these reduce the range of \(s\) to exactly \((\beta d,g/\beta)\). The two exterior paths supply no further dependence on \(s\). On this event \(g,d,h\) are readable from \(L\), while \(L\) is determined by them and the exterior paths. Conditioning down to \(L\) therefore gives (X30).

To see independence, for a fixed time in a hidden plateau and any other deterministic time outside that plateau, the maximizing time of the other window is determined by the exterior paths and \(g,d,h\). If the window meets the omitted interior it reaches strictly higher outside, except at the two boundary times which belong to the plateau. Within the plateau every window contains the same unique contact. Consequently conditioning also on all the other maximizing times outside this plateau does not change (X30). For a finite list, group times by the observed plateaux and apply this conditional identity to one representative per hidden group, partitioning into the finitely many possible groupings. The product formula follows by iteration. Pass to countable lists by their finite-dimensional distributions.

## 15. Fresh randomness on a positive fraction of logarithmic scales

The ambiguity in Theorem XM is extensive on the log-time axis. At any fixed \(t>0\) the probability of a hidden plateau equals
\[
 \boxed{\displaystyle
   p_\beta=1-
       \frac{2\arccos\sqrt\beta+
                    2\sqrt\beta\,\operatorname{arcosh}(1/\sqrt\beta)}
                                      {\pi\sqrt{1-\beta}}
              +\frac{\sqrt\beta\log(1/\beta)}{\pi(1-\beta)}
                  \quad\in(0,1).}                               \tag{X33}
\]
For the computation take \(t=1\). Conditional on \(s=\tau\), the gaps \(h-B(\beta)\), \(h-B(1)\) are independent Rayleigh variables of respective scales \(\sqrt{s-\beta}\) and \(\sqrt{1-s}\), by (X31) applied to the increments after \(\beta\). The earlier reversed increments relative to \(B(\beta)\) and later forward increments relative to \(B(1)\) are independent standard Brownian motions, independent of these middle increments. For the left hidden condition the first gap must be crossed in time \(\beta(1-s)\), and for the right the second gap in time \((s-\beta)/\beta\). A Rayleigh variable of scale \(\sigma\) lies below the Brownian maximum through time \(u\) with probability \(1-(1+u/\sigma^2)^{-1/2}\), by Gaussian integration. Thus the conditional hidden probability is
\[
 \left(1-\sqrt{\frac{s-\beta}{s(1-\beta)}}\right)
 \left(1-\sqrt{\frac{\beta(1-s)}{s(1-\beta)}}\right).
\]
It lies strictly between zero and one on \(\beta<s<1\). Integrate against \(ds/(\pi\sqrt{(s-\beta)(1-s)})\). The linear terms reduce to the integrals of \(1/\sqrt{s(1-s)}\) and \(1/\sqrt{s(s-\beta)}\), the product to that of \(1/s\), giving (X33).

Take a fixed logarithmic stride \(r\ge\log(1/\beta)\) and \(t_j=e^{jr}\) for integer \(j\). Two such times cannot lie in the same hidden plateau since its endpoints satisfy \(\beta D<A\). The hidden indicators are observable from \(L\); their almost-sure frequency is \(p_\beta\) by mixing of Brownian dilation. Whenever \(t_j\) is hidden, apply the cumulative distribution function in (X30) to \(T(t_j)\). Given the entire observed \(L\), the resulting numbers at the hidden indices are independent uniform variables by Theorem XM. In increasing order from \(j=1\) this gives a full sequence of independent uniforms independent of the observed path. The same is true in decreasing time toward zero.

One can state the information consequence without choosing a coding for real numbers. For fixed \(k\ge2\), output a distinguished blank at visible indices and one of \(k\) equal-probability intervals of that uniform variable at a hidden index. This rule commutes with the dilation by \(e^r\) on the joint path \((L,T)\), rescaling the heights and times naturally. Its conditional Shannon entropy on the first \(n\) positions given the **entire** observed path is exactly
\[
                              n\,p_\beta\log k.                 \tag{X34}
\]
Hence the relative measure entropy of the joint dilation system over the observed moving maximum is infinite. In contrast the ordinary one-chart limiting maximum recovers all its maximizing times at deterministic horizons. These conclusions concern the limiting pair of radial statistics and decoding lengths. No extra randomization was inserted into the maximizing times.

For the original experiment the pair in (X29) is indeed the joint limit at any countable set of prescribed horizons, in the sense of all finite sublists together with the continuous radial path on compact intervals. For a fixed tuple containing two distinct charts, use (X14)–(X15) at the common log precision \(St\), with \(N=S/\chi\). The capped normalized decoded length has discrepancy tending to zero in probability from the maximizer on \([\theta t,t]\) of the discrete log-ratio path in these time units. This follows by the finite list of nested prefix thresholds and the unique limiting maximizer, as in AC21. The very same input path supplies the moving maxima in §13. Thus the radial fluctuation and decoding length, in units \(1/\sqrt S\) and \(\chi/S\), respectively, converge jointly to \((cL(t),T(t))\). This is sufficient for Theorem XM to describe their limiting conditional experiment. It does not imply convergence of finite-sample conditional laws given arbitrarily fine perturbations of the radial path.


## 16. Reconstructing the hidden Brownian path by independent excursions

Theorem XM gives the conditional law of the maximizing times. There is an explicit second step from those times to the entire input path. It locates a random fractal set directly from the observations and the hidden plateau choices.

**Theorem XE.** For \(0<\beta<1\) give \(L\) at all positive times. Draw \(T(t)\) for the positive rationals by Theorem XM, and form the closed set and envelope
\[
      K=\overline{\{T(t):t\in\mathbb Q,\ t>0\}},\qquad
      E(s)=\min_{s\le t\le s/\beta} L(t)\quad(s>0),\quad E(0)=0.
                                                                   \tag{X35}
\]
Almost surely \(K\) has Hausdorff dimension \(1/2\). Conditional on these data the original Brownian motion equals \(E\) on \(K\). On each component \((a,b)\) of the complement, \(E\) is constant and
\[
       B(a+u)=E(a)-\mathcal E_{a,b}(u),
                                 \qquad 0<u<b-a,                \tag{X36}
\]
where the \(\mathcal E_{a,b}\) are independent standard Brownian excursions of the indicated durations. Equivalently an excursion here is the Euclidean norm of a three-dimensional Brownian bridge from zero to zero of that duration. There are no other contacts. The same second step holds at \(\beta=0\) with \(E=L\), where the rational maximizing times are already determined by \(L\).

### The deterministic geometry

The path \(L\) is continuous. Every window has a maximizer in \(K\), by taking limits of rational windows, and \(B\le E\) everywhere with equality on \(K\). The envelope is continuous, including at zero. The set contains zero and is unbounded since \(\beta t\le T(t)\le t\). Each gap \((a,b)\) must satisfy \(a\ge\beta b>0\), since otherwise a window could fit inside it. For \(a<s<b\), the allowed range \([s,s/\beta]\) includes \([b,a/\beta]\). On \([s,b)\) the moving maximum is nonincreasing: it gains no points of \(K\) at its moving right endpoint, and at least one maximizer always belongs to \(K\). On \((a/\beta,s/\beta]\) it is nondecreasing by the corresponding left-end argument. Thus
\[
                         E(s)=\min_{b\le t\le a/\beta}L(t)
                                                    \quad(a<s<b).
\]
In particular \(B(a)=B(b)=E(a)\). At \(\beta=0\) use unboundedness of the Brownian running maximum and the fact that it stays constant on every gap of the record support.

### The dimension

Every interior rational-window maximizing time determined by a visible plateau endpoint is a forward record on \([\beta s,s]\) or a backward record on \([s,s/\beta]\) at its time \(s\). The two sets of such record times are closed away from zero, by continuity. On a compact positive interval \([u,v]\) with \(\beta v<u\), the forward set is contained in the ordinary record set starting at a fixed time between \(\beta v\) and \(u\); the backward set has the analogous description in reversed time from a fixed endpoint between \(v\) and \(u/\beta\). Thus their Hausdorff dimensions are at most \(1/2\) and their measures in the gauge of (X7) are locally finite, by CT1 and a finite cover of each compact interval.

The other rational-window maximizers are the hidden contacts, locally finite away from zero. To verify this, order two distinct hidden plateaux, with associated intervals \((g_1,d_1),(g_2,d_2)\). We have \(g_1<g_2,\ d_1<d_2\). If \(g_2\le d_1\), the path bounds on both intervals give \(B(g_2)\le B(d_1)\le B(g_2)\), so the two heights agree. This would give two distinct interior local maxima at the same height. Almost surely that cannot occur: use two disjoint rational neighborhoods of the local maxima, and the continuous distribution of the maximum over the later interval conditional on its start and the past. The contacts must be distinct, since a common contact at a given height for two windows would remain a maximizing point on all the intervening windows. Therefore the intervals are disjoint, and \(d_i/g_i>1/\beta\). For contacts in a compact positive range the corresponding intervals also lie in a compact positive range since \(g_i>\beta T_i,\ d_i<T_i/\beta\). This proves local finiteness and shows that closing the visible and hidden contact list adds no larger-dimensional set.

For the lower bound \(B(K)\) contains the range of \(L\), including a nontrivial interval almost surely by \(L(0)=0\) and the continuous law of \(L(1)\). Brownian paths are locally Hölder of every exponent below \(1/2\), so \(\dim_H K\ge1/2\). At \(\beta=0\) the same upper and lower bounds follow directly from (X7). This proves the dimension independent of any bridge representation.

### Conditioning on the exterior

Let \(\mathcal H\) be the observed path together with the rational maximizing times. It is important here that a random complementary interval is generally not a pair of stopping times. Instead take finitely many fixed open intervals with disjoint closures at positive rational endpoints. On the event that their **closures** miss \(K\), condition on \(\mathcal H\) and the Brownian path outside their union. The interior pieces are independent bridges between the given endpoints, each conditioned to stay below the constant value of \(E\) there.

Here is a direct justification. Before imposing \(\mathcal H\), the bridges are independent given the exterior. Compute candidate maxima and unique maximizing times on the rational windows using only the exterior part of each window. Discard exterior configurations where a window has no such unique maximizer, or the closure of these candidates meets a tested interval closure. On the event of interest this discards nothing except a null set, by the original rational-window uniqueness. For the remaining exterior configurations the full data are those candidates precisely when every interior value is at most every candidate height whose window contains it, up to ties at rational-window maxima, a null event before conditioning. The upper constraint at an interior point is the infimum over those rational windows. It is \(E\) on the event of interest by continuity, including windows meeting an endpoint of the allowed time range by one-sided approximation. The constraint is therefore a separate upper barrier on each tested interval, constant by the deterministic geometry. This identifies the conditional kernels by first conditioning only on the exterior and the event that the closures miss \(K\); the specified data are already fixed there by the exterior. In particular any case with zero conditional probability for the required constraint contributes zero mass.

For a bridge below a fixed level \(h\) on a closed interval, the endpoints are strictly below \(h\) whenever this conditioning has positive probability. Its maximum is then strictly below \(h\) almost surely by the reflection formula and absence of an atom at \(h\). Applying the preceding argument on all rational intervals with closure in a gap gives
\[
                           K=\{s:B(s)=E(s)\}\quad\text{a.s.}     \tag{X37}
\]
This also excludes any additional isolated contact missed by the rational list.

### Filling the entire gaps

Select finitely many distinct gaps measurably from \(\mathcal H\), for instance by ordering the first rational contained in each with respect to a fixed enumeration. Exhaust their interiors by closed rational subintervals chosen from \(\mathcal H\). The preceding conditional identity applies at each stage by partitioning according to the countably many choices of rational endpoints. For fixed exterior path the downward distances from \(E\) on each selected interval therefore have the law of a positive bridge, with the actual positive distances at its endpoints.

For clarity, for duration \(d\), endpoint distances \(x,y>0\), the finite-dimensional densities at internal times are products of the killed kernels
\[
                    p^+_s(z,w)=p_s(z-w)-p_s(z+w)
\]
between successive distances, divided by \(p^+_d(x,y)\), by reflection. As the endpoints of a selected interval approach the endpoints of its gap, the distances go to zero by continuity, and the duration goes to \(d=b-a\). At \(0<u_1<\cdots<u_k<d\) the limit density is
\[
 \frac{2d}{p_d(0)}
        k_{u_1}(z_1)\left(\prod_{i<k}
                p^+_{u_{i+1}-u_i}(z_i,z_{i+1})\right)
                                          k_{d-u_k}(z_k),       \tag{X38}
\]
on the positive orthant, using the first-passage notation of (X31). Indeed \(p^+_u(x,z)/x\to2k_u(z)\) and \(p_d^+(x,y)/(xy)\to2p_d(0)/d\). This density integrates to one by the killed semigroup and \(\int_0^\infty k_u(z)k_v(z)\,dz\) computed above. Thus the density convergence is in \(L^1\), also for internal times converging to the specified ones. Formula (X38) is the three-dimensional radial bridge law: integrating the isotropic Gaussian kernel over a sphere gives radial transition density \((w/z)p^+_u(z,w)\) from radius \(z>0\), and the endpoint factors telescope in the bridge, with the same zero-endpoint limit.

For each finite list of interior evaluation times, conditional expectations given \(\mathcal H\) and the exterior of the selected inner intervals therefore converge to the product of the corresponding (X38) expectations, depending only on the gaps and the known heights. Integrate out the exterior by conditional bounded convergence. This proves the product law given \(\mathcal H\), without requiring convergence of conditional expectations along nested random sigma fields. Rational evaluations and continuity identify the path laws on all gaps, proving (X36).

The successive reconstruction rules give a probability kernel from the entire moving maximum to the original Brownian motion. One first resolves which point of each hidden plateau supplied its height, and then fills the regions between contacts by excursions. For a single running maximum the first step has no randomness at all. In both cases the conditioning in the second step is on observations at all positive times, so there is no unfinished terminal excursion.

## Appendix. Independent calculation checks for the Fourier refinement

I checked [Fourier §§9–13](fourier.md) against the stated AC estimates and the earlier survival and embedding inputs. I found no obstruction in this range. Here are the steps on which the later uses of the refinement depend.

1. **Charged cylinders in F31–F33.** A fine stopped cylinder of width at most \(2^{-j-2}\) meeting a tested \(I\) lies inside \(3I\) and meets at most two level-\(j\) cells. Replacing the denominator in AC10 by \(\mu_E(3I)\) changes the summed cost by at most a fixed overlap. In AC13, the earlier ancestor restriction is decided before both suffix starts. Both the denominator mass comparison and the ball packing test AC7 therefore work for whole charged cylinders using \(3I\); their first-side run estimate already tests only the initial matched digits. The phase exception uses only earlier widths. The final survival probability can then be estimated on each charged cylinder by F25. This verifies the factor \(1/\sqrt{1+J-j}\) after absorbing the polynomial in \(K\), with F28 as the multiplier estimate.
2. **The smooth excess.** For \(H_r=2^r u\), the first \(r\) with \(H_r\ge d_j\) passes the indicated range test since \(d_{h_r}\) differs by at most \(H_r/6\). Descending order then makes the actual first-passing classes prefix measurable. With \(m=1+J-j\) the upper bound on the stopped log ratio is \(y-a_r+\tfrac12\log(m+K_r+3)\). Thus a light class in a heavy cell contributes an additional fraction \(O(e^{-cH_r})\) after squaring. For \(t=t_g\), erasing at most \(O(1+g)\) digits gives at most \(O(1+H_r+g)\) choices of \(y\) per earlier prefix. The past barrier bounds the drawdown there by that same order plus \(\tfrac12\log((1+J)/m)\). F24 gives the second factor in the bound on \(\sum_y\nu(P_t(E_{y,r}))\). For \(t<j/2\) the lost width time already gives \(1+H_r+g\gtrsim1+j\). The smooth excess has second derivative \(2H^2/x^3\) for \(x>H\) and continuous first derivative at \(H\); hence the squared discrepancy divided by parent mass is the correct normalization. The final choice of a single integer \(y\) per terminal cell avoids an extra sum in the transfer to the full law.
3. **Replacing the penalized maximum.** Under bounded overshoot the penalty at a maximizer of the ordinary maximum gives the lower comparison in F37. In the reverse direction those exceeding the chosen threshold with integer height gap \(v\) must occur in the final \(O((1+J)e^{-2(u+v)})\) width levels. Conditioning at the first stop in this interval and binning the initial drawdown into intervals of length \(\sqrt{1+l}\) gives F38 by F24 and the future maximal bound. The geometric and polynomial sums in the stated range of \(v\) are both \(O(e^{-u})\).
4. **Record-weighted change of time.** In F40 one first truncates each centered Hölder sum to the given block with bounded error. Reversal makes the survival test use only the prefix ending before that block, so Gibbs domination bounds the cost by the product of the earlier survival estimate and the block deviation. For exit values \(a,b\), the mean elapsed time is \(-ab\) and the endpoint-weighted first moment is \(-ab(a+b)/3\) by the cubic martingale. Solving gives \(a(a-2b)/3\) at endpoint \(a\). Conditional exponential moments survive conditioning on the chosen sign, which has uniformly positive probability. Given the full sign sequence the exit durations factor by the sequential kernels, so F42 follows with the near-record factor retained. Summing \(i^{-1/2}e^{-c\min((i-n)^2/i,|i-n|)}\) costs a constant. It is essential here to charge only rises at the mismatched times. The two moving endpoint version is [AC22–AC24](contact.md).
5. **Entropy and width substitution.** The conditional-entropy identity gives \(\chi k+\mathbb E U_+-l=\mathbb E U_-+O(1)\) by bounded distortion. Smoothing both normalized centered width distributions with the same band-limited noise gives the transform of the cumulative difference in §13. Division by \(t\) near zero is legitimate since the characteristic functions agree there and the first two derivative differences are \(O(k^{-1/2})\) on the unit interval. The Gaussian-weighted pressure expansion controls the rest of the band including the cutoff derivative. Plancherel with one derivative gives the required spatial \(L^1\) estimate by Cauchy–Schwarz, and removing the smoothing costs \(O(k^{-1/2})\) in the normalized variables. Near the endpoint the logarithmic term is \(-\tfrac12\log N+\tfrac14\Pr(V>u)\log N+O(1)\), agreeing with F46.

This check uses F28 and the earlier Fourier and local estimates as inputs. It does not certify the separate length-typical statements following §13.
