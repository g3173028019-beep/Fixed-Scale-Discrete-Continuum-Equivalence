# Signed words from entropy and fractal dimension

The order of a response carries a sharp distinction. For a mixing target of the kind below, an \(m\)-letter word can be recovered at order \(3m\) from weak biased binary sensors. To certify the answer against **arbitrary stationary competitors** takes order \(4m\) in general. Both bounds are optimal for every \(m\ge2\). Even a positive-entropy ergodic competitor can require the last order.

The measurements are scalar entropy rates, or information dimensions of explicitly specified Cantor measures. Each experiment chooses which observable is read at which tick. There is no matching of hidden states. The sampling step is fixed throughout. The new ingredient beyond [the one-bit entropy calculation](../dcet-fractals-chaos/entropy-recovery.md) is an identity that turns signed cumulants into cubes and detects random conditional cumulants by fourth powers.

## 1. Observations and statement

Let \(X\) be any two-sided stationary process on a finite alphabet. Write
\[
 \mathcal R=\bigcap_{k\ge1}\sigma(X_j:j\le-k)
\]
for its remote past, completing the sigma fields. Call a process with trivial \(\mathcal R\) a K process here. Use bounded real letters \(f\) on the alphabet. At distinct integers \(d_1<\cdots<d_m\), select \(f_1,\ldots,f_m\) and write \(F_i=f_i(X_{d_i})\). The sought word is \(\mathbb E\prod_i F_i\). Indicator letters give ordinary word probabilities.

Fix **one** \(p\in(0,1)\setminus\{1/2\}\), for example \(1/3\). Draw independent bits conditionally on the path with
\[
               \Pr(Y_i=1\mid X)=p+t_i F_i .
\]
Use strengths near zero so both outcomes have a uniform positive margin. Repeat the same experiment at translates by \(L>d_m-d_1\), using fresh noise. Write \(h_L(t)\) for entropy rate per repeated block and define the response
\[
                  S(t)=\lim_{L\to\infty}h_L(t).
\]
Only whole ticks are skipped. Rates for any unbounded sequence of periods suffice. Take Taylor coefficients **after** this limit. No differentiability of the individual rates is required.

**Theorem E1.** Fix a K target. Use all patterns of at most \(m\) positions, including their subpatterns.

1. Against K competitors the Taylor coefficients of \(S\) through total order \(3m\) determine the words through length \(m\). For a pattern of \(k\) positions only exponents \(2,3\) in each variable are needed, together with the linear response on singletons.
2. Against all stationary competitors, exponents \(2,3,4\) suffice, together with the singleton linear response. Matching forces every tested conditional word given the competitor's remote past to equal the target word almost surely.
3. For either assertion, equality of **all** positive-gap words is equivalent to equality of the full profiles \(h_L\) and also to equality of the indicated responses for all pattern lengths. This last equivalence is at all lengths. A finite unconditional word match alone need not fix a conditional response.

One can take any family of bounded real stationary marks instead of a finite alphabet, subject to the reduction in Section 5. In particular the K assumption on the target holds for stationary heat observations on a closed connected manifold at any fixed positive time. No spectral simplicity, reversibility or mixing is required of the competitor.

## 2. What sparse rates measure

For the vector \(Y\) in one block,
\[
                           S(t)=H(Y\mid\mathcal R).                 \tag{E1}
\]
Here the right side is a scalar, averaging the entropy of the conditional probability vector. This is the relative form of the classical uniform mixing calculation. See [Hochman, Chapter 10](https://math.huji.ac.il/~mhochman/courses/dynamics2014/notes.5.pdf#page=68) for the K case. We give the short argument, including the noise.

Every finite partition \(B\) in \(\mathcal R\) has zero rate. Indeed let \(B_j\) be its translates. For each \(M\),
\[
 h(X,B)\le h(X)+H(B_0\mid X_{-M},\ldots,X_M).
\]
This follows by adding the two boundary strips to an \(N\)-block of \(X\), then conditioning each \(B_j\) on its window. The error tends to zero. Conversely,
\[
 H(X_{1:N},B_{1:N})
 \ \ge\ H(B_{1:N})+\sum_{j=1}^N H(X_j\mid X_{i<j},B_{\mathbb Z})
 =H(B_{1:N})+N h(X)
\]
since every translate of \(B\) is measurable in every sufficiently remote past. Hence \(h(B)=0\), also on sampling every \(L\) ticks by the entropy bound for the full \(NL\)-block.

Insert this sampled partition alongside the repeated bits. The chain rule yields \(h_L(t)\le H(Y\mid B)\). Infimizing over \(B\) gives the required upper bound, by quantizing the conditional probability vector. For the lower bound, the preceding blocks use only \(X_j\) for \(j\le d_m-L\) and independent noises. Conditioning on that entire past of \(X\) costs at least as much information as conditioning on those blocks. Thus
\[
             H(Y\mid \sigma(X_j:j\le d_m-L))\le h_L(t).
\]
Reverse martingale convergence proves (E1). In particular a K target gives the ordinary block entropy. Boundedness and the positive margin give an analytic \(S\) near zero by expanding a finite sum of logarithms uniformly in the conditioning variable.

## 3. A cubic identity and a fourth-order test

Use formal variables \(z=(z_1,\ldots,z_m)\), \(Z=\prod_i z_i\), \(z_A=\prod_{i\in A} z_i\), and the Euler operator \(E=\sum_i z_i\partial_{z_i}\). Define
\[
 q(z)=\mathbb E\left[\prod_i(1+z_iF_i)\mid\mathcal R\right],
 \qquad G(u)=u\log u .
\]
The coefficients of \(q\) can be random. Write \(\rho(1)=p,\rho(0)=1-p\), \(b(1)=1/p,\ b(0)=-1/(1-p)\). The conditional mass of \(y\) is \(\prod_i\rho(y_i)\,q(t_i b(y_i):1\le i\le m)\). Its contribution from the log of the product baseline has degree at most one after summing, by the marginal laws. For every multi-index \(\alpha\) with \(\alpha_i\ge2\) this gives
\[
 [t^\alpha]S=-\prod_i\left(p^{1-\alpha_i}
                   +(-1)^{\alpha_i}(1-p)^{1-\alpha_i}\right)
               \mathbb E[z^\alpha]G(q).                            \tag{E2}
\]
Here \(\mathbb E[z^\alpha]G(q)\) means expectation of the coefficient. Every multiplier in (E2) is nonzero. The linear singleton response is \(\log((1-p)/p)\mathbb E F_i\).

Proceed by induction, assuming that the proper conditional moments are deterministic and known. Take \(q_0\) to have those proper coefficients and full coefficient chosen so \([Z]\log q_0=0\). This is unique because \([Z]\log q\) is affine of slope one in \([Z]q\). Write
\[
                     q=q_0+xZ,\qquad x=[Z]\log q .
\]
Thus \(x\) is the conditional joint cumulant, including the mean for a singleton. The completion \(q_0\) is a formal polynomial and need not be probabilistic.

For \(k=3,4\) set
\[
 T_k(x)=[Z^k]\left(q_0-\frac{E q_0}{(k-1)m}\right)
                              (G(q_0+xZ)-G(q_0)).
\]
The required identities are
\[
\begin{aligned}
 {}[Z^2] (G(q)-G(q_0))&=x^2/2,\\
 T_3(x)&=-x^3/6,\\
 T_4(x)&=x^4/12-\tfrac29 [Z] (1/q_0)\,x^3
                        -\tfrac13[Z^2]\log q_0\,x^2.               \tag{E3}
\end{aligned}
\]
The second identity is the signed inverse. Multiplication by a multiaffine polynomial uses only exponents \(k-1,k\) in \(G\).

**Proof.** The square follows by Taylor expansion in \(xZ\). For \(j\ge2\),
\[
 [Z^j] (q-Eq/(jm))(1+\log q)
   =[Z^j] (q+G(q)-E G(q)/(jm))=0 .
\]
Indeed \([Z^j]q=0\) and \(Z^j\) has degree \(jm\). Differentiate \(T_k\) and set \(j=k-1\). Replacing \(q_0\) by \(q-xZ\) in its prefactor gives
\[
                 T_k'(x)=-\frac{k-2}{k-1}\,x [Z^{k-2}]\log(q_0+xZ).
\]
Now \([Z]\log q=x\) and \([Z^2]\log q=[Z^2]\log q_0+x[Z] (1/q_0)-x^2/2\). Integrating gives (E3).

For two K processes the cube determines \(x\) directly. For an arbitrary competitor, (E2)–(E3) give \(\mathbb E x^2,\mathbb E x^3,\mathbb E x^4\). If the target cumulant is \(a\), equality forces
\[
           \mathbb E(x^2-a^2)^2=0,\qquad \mathbb E x^3=a^3 .
\]
The first fixes the absolute value almost surely and the second fixes the sign, including the degenerate case \(a=0\). This closes the induction starting with singletons. Conversely, if all words agree, expansion of the affine likelihoods gives identical finite sensor laws for every period and hence identical rates. This proves E1.

**Higher powers.** The same identity for \(k>4\) has leading coefficient \((-1)^k/(k(k-1))\) in degree \(k\). When all proper conditional moments are deterministic, the full response therefore determines the distribution of the remaining conditional cumulant. Its moments from order two onwards determine the compactly supported measure \(x^2\,d\Pr(x)\), hence the law off zero and finally its atom at zero. This statement does not assume a K target.

## 4. Finitely many actual settings for a prescribed target

**Corollary E2.** For fixed common letter bounds and a specified K target one can replace all the derivatives in E1 by at most \(5^m+1\) target-dependent settings for each \(m\)-site pattern, at arbitrarily small strictly positive strengths. These are values of \(S\). The unbounded sequence of repetition periods is still used.

After the induction on proper moments, possible \(x\)'s lie in a known compact interval \(I\) containing \(a\). Let \(s_t(x)\) be the entropy obtained with \(q_0+xZ\) as the formal likelihood. For sufficiently small strengths every probability stays positive uniformly over \(I\), since the baseline is strictly positive. This defines an analytic function even for formal completions. By (E2)–(E3), a linear combination of the response derivatives and a constant gives the polynomial
\[
 P(x)=
 \begin{cases}
 (x-a)^2(x^2+ax+a^2/2)
 =x^4-ax^3-a^2x^2/2+a^4/2,& a\ne0,\\
 x^2,&a=0 .
 \end{cases}
\]
In either case \(P(x)\ge c(x-a)^2\) with \(c>0\). Derivatives with exponents at most four are approximated by tensor interpolation on \(\{\eta,2\eta,3\eta,4\eta,5\eta\}^m\). The resulting combination of \(s_t\)'s converges to \(P\) in \(C^2(I)\). To see this, apply the one-variable finite differences successively to the convergent joint power series. They kill lower exponents and the retained coefficients converge uniformly after up to two derivatives in \(x\).

If all \(s_t'(a)\) vanish in a positive neighborhood there is nothing to adjust. Otherwise choose one such setting with nonzero derivative and subtract a multiple tending to zero to cancel the derivative at \(a\) exactly. Subtract the value at \(a\) as well. For small \(\eta\) the new combination is still bounded below by \((c/2)(x-a)^2\), by Taylor's formula. Its expectation must vanish for a matching competitor. Hence \(x=a\) almost surely. This is an existence result for finite settings. Its conditioning can depend on the target.

**Stability for a fixed pattern.** If each of the selected sparse entropies for the pattern and its subpatterns has error at most \(0<\delta\le1\), the absolute error in the unconditional word is at most
\[
                               C\,\delta^{\,2^{-m}} .                \tag{E5}
\]
The same bound holds for the mean absolute error of the conditional word. The constant depends on the target, bounds and settings. To prove it write \(M_A\) for the competitor's conditional moments and \(M_A^*\) for the target's. In constructing the finite test choose \(I\) large enough to allow every value of \(M_{[m]}-[Z]q_0\) in the common bounds. Choose the settings so small that the formal probabilities are positive on the entire box of bounded moments. Its entropy functions are Lipschitz there. In the test replace all proper \(M_A\) by \(M_A^*\), keeping the full moment. This costs at most a constant times the sum of the proper absolute errors. The positive quadratic bound now gives
\[
 \mathbb E|M_{[m]}-M_{[m]}^*|^2
 \le C'\left(\delta+\sum_{\varnothing\ne A\subsetneq[m]}
                           \mathbb E|M_A-M_A^*|\right).
\]
Induction and Cauchy–Schwarz prove (E5). No optimality of the stability exponent is claimed.

**Finite waiting times.** For a Markov source of centered \(L^2\) norm at most \(r<1\) and any independent emission sensors,
\[
             0\le S(t)-h_L(t)
                      \le (2^m-1)r^{2(L-d_m+d_1)} .                \tag{E6}
\]
Indeed the source has trivial remote past for its finite outputs as shown below. Set \(g=L-d_m+d_1\), \(p_y=\Pr(Y=y)\), and \(u_y\) equal to the conditional probability of the block outcome \(y\) given the state at its first site. Its variance is at most \(p_y(1-p_y)\). Conditional probabilities given the state \(g\) ticks earlier have variance at most \(r^{2g}p_y(1-p_y)\). The preceding blocks are separated from \(Y\) by this earlier state, so conditioning on those blocks instead only reduces the variance. Bound relative entropy by \(\sum_y(q_y-p_y)^2/p_y\) using \(\log s\le s-1\), and average to obtain (E6). Thus if both sources have this contraction, one may add twice the bound in (E6) to the measured finite-period error before applying (E5), taking the maximum over the tested patterns. A uniform waiting-time bound was not used for arbitrary stationary competitors.

## 5. Bounded observables, DCET and a fractal function

For a finite list of bounded stationary real observables, take \(B\) larger than all absolute bounds on both sides. Generate a finite vector process \(U_j\) of signs, one per letter, conditionally independent over letters and times with respective means \(f(X_j)/B\). Read \(B U_j^i\) in place of the selected \(f_i(X_j)\). Because each tick uses at most one letter, this gives exactly the same finite sensor laws and positive-gap moments. The signs here are a proof device. They introduce no same-site measurements in the data. For an arbitrarily large family, apply the argument to each finite subfamily using a common vector throughout its induction.

A sufficient condition for the target is that all these finite vector processes have trivial remote past. For a stationary Markov kernel with centered \(L^2\) norm \(r<1\), the covariance of any two bounded past and future events separated by \(k\) ticks is at most \(r^k\). Condition on the bounding states, apply the Markov property and Cauchy–Schwarz, also for independent emission noise. A remote-past event is therefore independent of every finite cylinder, hence of itself. Heat at fixed positive time on a closed connected manifold has this centered contraction. Thus E1 characterizes exact equality of its positive-gap records against **any** stationary bounded competitor. It tests a record, not whether each side has a particular hidden realization.

For the geometric version concatenate the emitted bits in block order, omitting all waiting ticks, and form
\[
 W=\sum_{j\ge1}2Y_j3^{-j},\qquad F(u)=\Pr(W\le u).
\]
The resulting continuous nondecreasing singular function is flat on every middle-third gap. Its associated measure \(\nu\) has full Cantor support by the likelihood margin. Define its information dimension by
\[
 d_I(\nu)=\lim_{\delta\downarrow0}
          \frac{H(\lfloor W/\delta\rfloor)}{\log(1/\delta)} .
\]
Then
\[
                         m\log 3\, d_I(\nu)=h_L(t).                 \tag{E4}
\]
At ternary mesh \(3^{-mN}\) the quantization records precisely \(N\) emitted blocks outside a null endpoint set. The entropy difference at intermediate scales is bounded by \(\log(3^m+2)\) by counting overlapping bins. This proves (E4), even without ergodicity. Hence the information dimensions alone, measured for the indicated family of fractal functions, recover all the signed words. The Cantor embedding and bias were chosen. The response of the measure is forced by the word law, while the support alone contains none of this information.

## 5.1. A singular conjugacy caused by the correlations

A second construction isolates what the dynamics itself contributes. Calibrate the interval coordinate to the independent sensors. With this choice **independence gives the identity function**. Dependence in a K target gives a strictly increasing singular homeomorphism conjugating two uniformly expanding interval maps. Its dimension response still gives the inverse theorem, even against an arbitrary stationary rival.

Center the letters using their target means, so the target bits have marginal \(p\). Apply the same subtraction on the competing side. Let \(A=\{0,1\}^m\) in lexicographic order, \(Q(y)=\prod_i\rho(y_i)\), and \(P\) be the stationary law of consecutive emitted blocks at period \(L\). Divide \([0,1]\) into ordered intervals of lengths \(Q(y)\), and each child in the same proportions. The coding \(\pi_Q\) by nested intervals sends the iid law \(Q^{\mathbb N}\) to Lebesgue measure. Write
\[
       \nu=(\pi_Q)_*P,\qquad F(u)=\nu([0,u]).
\]
All cylinder probabilities are positive and every specified \(N\)-block has probability at most \((1-\eta)^{mN}\), where \(\eta>0\) bounds each conditional bit probability from zero and one. Thus endpoint ambiguities are null and \(F\) is an increasing homeomorphism.

**Theorem E4.** Let \(B_Q\) be the increasing affine full-branch map on each of these first-level intervals, with half-open endpoints. Then \(F\) is the unique increasing conjugacy respecting branch order from \(B_Q\) to
\[
                              B_P=F B_Q F^{-1}.
\]
The map \(B_P\) preserves Lebesgue measure and every inverse branch has all secant slopes in \([\eta^m,(1-\eta)^m]\). If the source is K, precisely one of the following holds.

* The emitted block process is iid \(Q\) and \(F\) is the identity.
* The emitted block process differs from iid \(Q\) and both \(F\) and \(F^{-1}\) are singular.

In the K case the information dimension of \(dF=\nu\) is
\[
                          d_I(\nu)=\frac{h_L(t)}{m H(p)},            \tag{E7}
\]
where \(H(p)=-p\log p-(1-p)\log(1-p)\). In the dependent case the ratio is strictly below one. For any stationary rival with remote conditional means zero, (E7) still holds. For arbitrary stationary rivals, equality of the sparse **upper information dimensions** with the K target on every pattern and at all small strengths is equivalent to equality of all positive-gap words.

**Interval maps.** The left shift of the blocks is represented by \(B_Q\) in the interval coordinate, so \(B_Q\) preserves \(\nu\) and \(B_P\) preserves Lebesgue measure. Let \(b_y\) be the inverse branch of \(B_Q\) indexed by \(y\). On an interval with endpoints \(F(u)<F(v)\), the secant slope of \(F b_y F^{-1}\) is
\[
          \frac{\nu(b_y((u,v)))}{\nu((u,v))}
         =\Pr_P\{Y_1=y\mid \pi_Q(Y_2,Y_3,\ldots)\in(u,v)\}.
\]
Here \(Y_j\) denotes a whole emitted block. Stationarity gives the denominator. Given the hidden path the initial block uses fresh noise, proving the two bounds. Cylinder endpoints on the two sides must correspond under any increasing branch conjugacy and are dense, giving uniqueness. Equivalently \(B_P\) can be defined directly by sending the ordered cylinder intervals of lengths \(P[yw]\) to the corresponding intervals of lengths \(P[w]\), deleting the first block \(y\).

For a K source the emitted block shift is ergodic. Indeed two events in finite cylinder windows have covariance tending to zero as their separation grows, by conditioning the later event on the remote past and using reverse martingale convergence, with independent noises on disjoint windows. If \(P\ne Q^{\mathbb N}\), a finite word has different probabilities. Its limiting frequency separates the two measures almost surely, so \(\nu\) and Lebesgue measure are mutually singular. The distribution function is singular, and \(F_*\nu\) is Lebesgue, so its inverse is singular as well. Also some finite block has strictly positive relative entropy from the product \(Q^{\mathbb N}\). Since the individual bits have marginal \(p\), subadditivity gives \(h_L<m H(p)\).

**Dimension calculation.** Put \(c(y)=-\log Q(y)\), \(0<c_-\le c(y)\le c_+\), and \(\bar c=\mathbb E_P c(Y_1)\). At mesh \(e^{-s}\) stop at the first \(N_s\) with \(C_{N_s}=\sum_{j\le N_s}c(Y_j)\ge s\). Each stopped interval has length between \(e^{-s-c_+}\) and \(e^{-s}\). Its partition entropy differs by \(O(1)\) from the mesh entropy by bounded intersection counts. The relative entropy of the stopped law from its iid counterpart is exactly
\[
                  \mathbb E C_{N_s}-H(Y_{1:N_s})
                   =s-H(Y_{1:N_s})+O(1).
\]
Taking just the first \(k=\lfloor s/c_+\rfloor\) symbols cannot increase relative entropy. The relative entropy at that fixed depth is \(k\bar c-H(Y_{1:k})\), so
\[
                    \overline d_I(\nu)\le
                              1-(\bar c-h_L)/c_+ .                  \tag{E8}
\]

Suppose the selected letters have zero conditional means given \(\mathcal R\). Every event invariant by the \(L\)-tick shift belongs to \(\mathcal R\), by approximating it by cylinders and shifting each approximation arbitrarily far back by multiples of \(L\). The mean ergodic theorem therefore gives zero limiting average for each selected letter along this progression. The independent centered sensor errors average to zero in \(L^2\). As \(c\) is a sum of affine functions of the individual bits, \(C_k/k\to m H(p)\) in \(L^1\). For \(k=\lfloor s/(m H(p))\rfloor\) it follows that
\[
              \mathbb E|N_s-k|
              \le (\mathbb E|C_k-s|+c_+)/c_-=o(s).
\]
The entropies of the two prefixes differ by at most \(\mathbb E|N_s-k|\log |A|\). In either direction one only needs the missing symbols, since continuation to the next symbol is decided by those already read. This proves (E7).

**Removing the rival assumption.** For a singleton and a fixed nonzero strength the K target's dimension tends to one as \(L\to\infty\). For a competing process, (E8) and (E1) give
\[
 \limsup_{L\to\infty}\overline d_I(\nu_L)
 \le 1-\frac{1}{c_+}\,
 \mathbb E D_{\rm KL}\!\left(
    {\rm Bern}(p+t\mathbb E(F_1\mid\mathcal R))
    \,\|\,{\rm Bern}(p)\right).
\]
Equality to the target forces the conditional mean to vanish. Run this check once per selected letter, using a common finite vector process as in Section 5. Now (E7) applies on every pattern. Sparse dimensions supply precisely the entropies of E1 divided by \(m H(p)\), proving the equivalence. The finite settings in E2 also work after these singleton tests.

In particular, for a normalized centered heat eigenletter with eigenvalue \(r\in(0,1)\) and a single biased sensor, successive retained bits at spacing \(L\) have covariance \(t^2 r^L>0\) whenever \(t\ne0\). At **every** finite waiting time the calibrated conjugacy is singular, although its dimension tends to one as the waits grow. The independent sensor randomness by itself would give \(F(u)=u\). The branch coordinate and sensor are measurement choices. The resulting singularity and the entire information-dimension response are forced by the positive-gap words.

**Back to smooth geometry.** For a smooth scalar letter that separates by the iterated gradient criterion of [Theorem I1](inverse.md), the sparse dimensions alone determine the minimal Riemannian quotient at the calibrated positive heat time. Indeed the recovered moments determine the binary word law of any fixed admissible nonconstant affine readout by direct expansion. Theorem I1 then gives the Laplace-intertwining Riemannian submersion from any smooth competitor, and an isometry if both letters separate. This application requires neither a simple leading heat eigenvalue nor separation of one-step forecast values.

## 6. Why the orders \(3m\) and \(4m\) are sharp

**Theorem E3.** For every \(m\ge2\) there exist two finite-dependent stationary binary processes differing on a length-\(m\) word whose sparse entropy responses agree in all total degrees below \(3m\), on patterns of **any** length. For another pair the target is finite-dependent and the competitor is ergodic of positive entropy, with agreement below \(4m\) and distinct length-\(m\) words. Both conclusions hold even for the individual periodic rates \(h_L\) and arbitrary analytic finite-alphabet memoryless sensors with a strictly positive input-independent baseline.

Take iid Bernoulli flags of parameter \(0<\lambda<1\). Start a window \([j,j+m-1]\) if the flag at \(j\) is one and the preceding \(m-1\) flags are zero. The windows are disjoint. Each start has probability \(\pi=\lambda(1-\lambda)^{m-1}\). Independently for each started window use the sign-vector law
\[
                   2^{-m}\left(1+c_j\prod_{i=1}^m x_i\right).
\]
All uncovered sites are independent fair signs. Fix \(0<a<1/2\). Use the following amplitudes.

* The target uses \(c_j=a\).
* The first competitor uses \(c_j=-a\).
* The second uses the repeated cycle \((-a,-a,0,0,0,2a)\) shifted by one uniformly chosen phase.

With a constant amplitude the process is a finite-window factor of iid variables, using flags and independent proposed fills. In the last example one can draw proposed fills for every phase at each site. The product of this iid shift with the six-cycle is ergodic, since its sixth power on each phase is ergodic and the shift permutes phases transitively. The processes have positive entropy, for example by conditioning on the flags and phase and counting the uncovered fair signs, of density \(1-m\pi>0\). The expected product of \(m\) consecutive signs is \(\pi\,\mathbb E c_j\), equal to \(\pi a,-\pi a,0\), respectively. Partial windows have fair independent marginals.

At each site of a finite observation write its channel as
\[
              P_i(y\mid x;t)=\rho_i(y;t)(1+b_i(y;t)x)
\]
by taking the average and normalized half-difference over \(x=\pm1\). Then \(b_i=O(\|t\|)\) and \(\sum_y\rho_i(y;t)b_i(y;t)=0\). Use \(b_i=0\) at omitted sites. Condition on a fixed phase. Relative to the product of the \(\rho_i\)'s the block density is
\[
         1+U=\mathbb E_{\rm flags}\prod_{j\ {\rm started}}
                    \left(1+c_j\prod_{i=j}^{j+m-1}b_i\right).
\]
Only windows wholly observed are relevant. All marginals equal \(\rho_i\), so the entropy deficit from the product is \(\mathbb E_\rho G(1+U)\). The linear term integrates to zero. Each window costs degree at least \(m\), including when repeated. A term integrates to zero whenever a site occurs just once, by centering.

Through degree \(4m-1\) there are at most three windows in a contributing term. Two must coincide. For three, the smallest start and the largest end must both be attained twice, forcing all three windows to coincide. Thus only \(c_j^2\) and, from degree \(3m\), \(c_j^3\) can occur. This proves agreement below \(3m\) for the first pair. The phase averages of \(c_j^2,c_j^3\) in the last example are exactly \(a^2,a^3\). Hence the **phase-averaged conditional** entropies agree below \(4m\).

For long enough blank gaps, repeated observations are independent conditional on phase by finite dependence of the innovation windows. Their entropy rate is the phase-averaged conditional block entropy, since conditioning on the single phase costs at most \(\log 6\) for the entire sample. This proves the sparse assertions. For a direct check at degree \(4m\), \(\mathbb E c_j^4=3a^4\) in the phase example, while the target gives \(a^4\).

**Individual periods.** For any fixed periodic schedule, group ticks into chunks of size \(M\) divisible by both its period and six, longer than the innovation memory. In each fixed phase the hidden iid chunks have a finite alphabet with law \(\gamma\). An observed chunk uses only the preceding and current hidden chunks. Its matrix is \(Q_y(u,v)=\gamma(v)\Pr(y\mid u,v)\), with omitted times deleted. At zero strength each row is \(\rho(y)\gamma\), \(\rho(y)>0\). Consequently the normalizations \(w\mapsto wQ_y/(wQ_y\mathbf 1)\) on complex row vectors of mass one send a fixed ball around \(\gamma\) into itself and have a common contraction factor \(\theta<1\) for small complex strengths. At zero their derivative on this affine hyperplane vanishes.

The conditional probabilities admit analytic logs, and the conditional entropy functions have uniformly bounded derivatives in \(w\) on the ball. The sum of the absolute conditional weights is at most \(1+C\|t\|\). Two successive past lengths \(k,k+1\) give expected conditional entropies differing by at most \(C'\theta^k(1+C\|t\|)^{k+1}\), by averaging over the longer histories and comparing the shared suffix. Shrink the polydisc so the product factor is below one. Hence finite-block entropies per chunk, the Cesàro means, converge locally uniformly with their Taylor coefficients. Averaging the fixed-phase rates is exact on real parameters by the \(\log 6\) bound. This proves the claim for every \(h_L\). The contraction argument also explains why the proof uses a positive baseline. For background on expansions in hidden Markov settings see [Han and Marcus](https://arxiv.org/abs/cs/0603059).

## 7. Information that the experiments cannot supply

**Two unrestricted competitors.** Let \(X_j=(U_j,V_j)\) where the \(U_j\) are independent fair bits and \(V\) independently cycles either through \(01\) or through \(0011\), each with uniform phase. These are ergodic, positive-entropy processes with different two-letter laws. Every periodic memoryless channel, of any strength, gives identical entropy rates. Indeed conditional on phase the outputs are independent. The per-site contribution averaged over phase uses only the common single-time law of \(V_j\), and the rate cost of phase is zero. This also gives identical information dimensions in (E4). Some restriction on the target or an enlarged class of probes is essential.

**Homogeneous probes.** Even K processes and their time reversals have identical entropy rates under every homogeneous memoryless sensor. Reverse each finite output block. A stationary walk on three states with probabilities \(1/2\) clockwise, \(1/4\) anticlockwise and \(1/4\) to stay has a different ordered pair law from its reversal. Our independent site strengths and ordered choices can distinguish orientation. With \(p=1/2\), replacing a single scalar letter everywhere by its negative also just complements every bit. Bias removes this additional symmetry.

## 8. Check of the earlier entropy inversion

In [Theorem 25](../dcet-fractals-chaos/entropy-recovery.md), the finite-block square is the first line of (E3) applied to each selected set of sites. With the fair bit the odd score moments vanish. At total degree \(4k\), any occurrence of a \(2k\)-site moment requires exactly two occurrences of every one of those sites and none elsewhere, by centering. The coefficient is therefore the sum of the respective cumulant squares divided by two, plus terms fixed by smaller moments. The bounded centered heat contraction gives the same locally uniform conditional-entropy convergence as in Section 6, now using the scaled density ball of [the filter proof](../dcet-fractals-chaos/prediction.md) and a factor \(1+C|\epsilon|^2\). The largest-gap replacement by the constant projection bounds each fixed-order cumulant by \(O_k(r^{\max g_i})\), summable after squaring. Distinct heat coordinates add their cumulants, and the ordinary cosine cumulants are nonzero by the alternating logarithmic-derivative recursion in that proof. These checks support (54).

For equal weights the reached symmetry subspace has a simple first mode. The energy-four and energy-two weights give \(c_k=(p/2)r^{3k}+2(1-p)r^k\) in the earlier notation \(p=1/d\). Thus \(\alpha c_k-(1+2\alpha)r^k=-r^k-\alpha p(2r^k-r^{3k}/2)\), verifying (55) with its stated restriction \(r\le1/2\). The old homogeneous fair probe uses the special torus family. The signed reconstruction here pays for generality with ordered, biased probes.
