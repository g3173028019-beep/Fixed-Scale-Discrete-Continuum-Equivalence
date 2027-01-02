# Universal spectral clocks forget no reached heat time

Consider a nonconstant smooth binary sensor \(p\) on a closed connected smooth Riemannian manifold \(X\) with smooth positive probability measure. Let \(L\ge0\) be its weighted Laplacian. The hidden chain has the single fixed transition \(K=k(L)\), and conditionally independent bits have plus probability \(p\). The clock is **universal** in the sense of [CT1](clock-tests.md), strictly decreasing and positive:
\[
              k(0)=1,\qquad k(s)=\int_{[0,1]}x^s\,d\nu(x)
                           \quad(s>0),\qquad \nu((0,1))>0 .
\]
The endpoints permit an identity step or a reset to stationarity in the mixture. The competitor can choose its own manifold, dimension, smooth density, smooth sensor and universal clock. No assumption of separation, full gradient rank, analyticity, bounded multiplicity, or finite spectral support occurs below.

## SC1. The inverse at arbitrary reach

**Theorem SC.** Two such binary laws are equal if and only if, for some \(c>0\),

1. all joint bit probabilities for arbitrary successive **pure heat** gaps agree when \(X\) uses gaps \(t_1,\ldots,t_m>0\) and \(Y\) uses \(t_1/c,\ldots,t_m/c\), and
2. \(k_Y(c\lambda)=k_X(\lambda)\) for every distinct energy \(\lambda\) in the reached space on \(X\).

In particular the unknown mixture does not create a new ambiguity in the reached heat experiment, even for a completely nonseparating sensor. The rate \(c\) is unique. The conclusion concerns the reached operators. A geometric identification of all hidden coordinates would be false, for example on products with invisible factors. The single fixed step is the measurement. The continuous auxiliary parameters used in the proof vary Hilbert-space test vectors and do not change the step.

**Reduction.** The positive-gap argument and spectral-quantile lemma [B1–B2](sensors.md) identify the two reached spaces by a real unitary carrying \(1\) to \(1\), intertwining \(M_p\) with \(M_q\) and \(K_X\) with \(K_Y\). Write \(W\) for the reached space on the first source. It reduces both multipliers and their respective generators in the sense of the two representations. In the common representation the generators are \(L|_W\) and \(F(L)|_W\), where
\[
       k_Y(F(\lambda))=k_X(\lambda),\qquad
                 F(\lambda)/\lambda\to c>0                     \tag{SC1}
\]
on the distinct reached energies. In particular smooth vectors correspond by elliptic regularity. The quantile proof uses the same facts as here: the spectral probabilities of \(L/n^2\) in \(e^{\mathrm i n p}\) converge to the law of \(\Gamma_X(p,p)\), and a common high probability rank gives reached energies \(x_n\sim a n^2\) with \(F(x_n)\sim b n^2\), \(a,b>0\). Bracketing by these energies gives the same asymptotic on the whole positive ray for any increasing extension at high energies. This density on relative scales is useful below.

Set \(R=F(L)-cL\), first on \(W\). By [B3](sensors.md), for any matched smooth multipliers preserving the two reached spaces their gradient pairings also preserve them and agree up to \(c\). This step uses no separation. To recall the proof, \(R\) is bounded in form absolute value by \(\epsilon L+C_\epsilon\) from (SC1). Test this on \(e^{\mathrm i t h}v\) and divide by \(t^2\). The Dirichlet integrals give the matched gradient-square multipliers after letting \(\epsilon\) decrease to zero and polarizing. These multipliers preserve the spaces by the double commutator formula. Thus for \(G=\Gamma_X(p,p)\) both \(M_p\) and \(M_G\) are matched, using \(G_Y/c\) on the other side. The commutator
\[
                       D=[R,M_p]
\]
commutes on smooth reached vectors with multiplication by \(p\) and by \(G\), since the mixed double commutators cancel. It also commutes with any smooth function of \(G\) by the same argument. In particular
\[
      R(e^{\mathrm it p}v)=e^{\mathrm it p}(Rv+\mathrm it Dv)
                    \qquad(v\in W\cap C^\infty).                \tag{SC2}
\]
Indeed differentiation of the conjugated operator gives a constant derivative on these smooth vectors. We shall prove \(D=0\). Merely knowing that a double commutator vanishes would not by itself prove this for an unbounded operator.

## SC2. Sublinear variation on some arbitrarily large windows

**Lemma.** There is a real increasing extension of \(F\) at high energies for which on every fixed interval \(0<a<b\), along a sequence \(T\to\infty\) depending on the interval,
\[
     f_T(x)=\frac{F(Tx)}{T}-cx,\qquad
     \|f_T\|_{L^\infty[a,b]}+\int_a^b |f_T'(x)|\,dx
                                   \longrightarrow0 .           \tag{SC3}
\]

Indeed \(\kappa=\lim_{s\to\infty}k_X(s)=\lim_{s\to\infty}k_Y(s)\) by the unbounded matched spectrum. These limits are the masses at the endpoint \(1\). Put
\[
              P_i(s)=-\log(k_i(s)-\kappa),\qquad s>0,\quad i=X,Y .
\]
Both functions are smooth, strictly increasing, unbounded and concave, by removing the atom at \(1\) and applying Hölder to the remaining positive mixture. An atom at zero does not enter these functions. Use \(F=P_Y^{-1}P_X\) at all sufficiently large positive arguments. By the relative bracketing in SC1, \(F(s)/s\to c\). This gives uniform convergence in (SC3), even on \([a/2,2b]\).

Choose \(0<A<B\) enclosing the range \(F(Tx)/T\) on this larger interval for all large \(T\). For \(d=P_Y'\) there exist arbitrarily large \(T\) with
\[
                        d(AT)/d(BT)\le (B/A)^2 .
\]
Otherwise iteration on the geometric sequence of ratio \(B/A\) would make \(d\) integrable at infinity, contradicting unboundedness. On these windows
\[
       \frac{d}{dx}\frac{F(Tx)}T
           =\frac{P_X'(Tx)}{d(AT)}
                         \frac{d(AT)}{d(F(Tx))}.
\]
The second factor is increasing and bounded between one and a fixed constant. The first is positive decreasing with bounded integral on \([a/2,2b]\) by the bounded increment of \(F(Tx)/T\). Hence both factors have bounded sup norm and variation on \([a,b]\). Their product is precompact in \(L^1[a,b]\) by the elementary compactness theorem for bounded variation (or by separate monotone subsequences). The uniform primitive limit forces every limit of this derivative to equal \(c\) almost everywhere, proving (SC3).

Extend \(F\) to the finitely many remaining low reached energies by their required values, setting \(F(0)=0\). Fill unused low energies by any bounded real assignment. Thus \(R\) extends to a real spectral multiplier on the whole first space of at most linear growth in energy. The proof uses this extension for testing against arbitrary smooth functions supported off the critical locus. No counterpart of those test functions is needed on \(Y\).

## SC3. An averaged sharp spectral cutoff

Let \(u,v\) be real smooth functions supported where \(dp\ne0\), \(\chi\ge0\) a smooth function supported in a compact subinterval of \((0,\infty)\), and \(0<h<1\). Denote by \(E_h\) the spectral measure of \(h^2 L\). Form the finite complex measure
\[
 \sigma_h^{u,v}(I)=\int \chi(\tau)
       \langle e^{\mathrm i\tau p/h}u,\,
               E_h(I)e^{\mathrm i\tau p/h}v\rangle\,d\tau ,
\]
using inner products linear in the second argument. Then for each fixed bounded interval of spectral positions,
\[
             \sup_{s\ \text{in that interval}}
          |\operatorname{Im}\sigma_h^{u,v}((-\infty,s])|
                            \le C h .                            \tag{SC4}
\]
The order \(h\) matters. The crude weak limit alone would leave the first-order commutator undetermined.

**Small-time calculation.** For \(|t|\le t_0\) the solution of
\(\mathrm i h\partial_t w=h^2 Lw\) with initial data \(e^{\mathrm i\tau p/h}v\) has, to arbitrary fixed order \(N\), the form
\[
     e^{\mathrm i\varphi(t,x,\tau)/h}
                      \sum_{j=0}^{N-1} h^j a_j(t,x,\tau)
                   + O_{L^2}(|t|h^N).
\]
Here \(t_0>0\) is independent of \(\tau\) in the chosen compact interval. For clarity, solve \(\varphi_t=-|d\varphi|^2\), \(\varphi(0)=\tau p\), by characteristics. The projected characteristic map is initially the identity and remains a diffeomorphism for uniform small time by compactness. Substitution gives the transport operator
\[
              \partial_t+2\nabla\varphi\cdot\nabla-L\varphi
\]
acting on amplitudes. Solve its homogeneous equation with \(a_0(0)=v\), and successively the inhomogeneous equations cancelling the next orders, with zero initial data at \(j>0\). The product rule leaves a residual of norm \(O(h^{N+1})\), uniformly by smooth dependence on compact parameter ranges. Unitarity and integration of the equation give the stated error.

Write \(\psi=(\varphi-\tau p)/t\) with \(\psi(0)=-\tau^2G\). On the support of \(u\), \(\partial_\tau\psi\) is bounded away from zero for sufficiently small \(t_0\). With Fourier transform convention \(\widehat\sigma(s)=\int e^{-\mathrm i s x}\,d\sigma(x)\), set
\[
         F_0(s)=\int \chi(\tau)u(x)v(x)
                    e^{-\mathrm i s\tau^2G(x)}\,d\mu(x)d\tau .
\]
This is the Fourier transform of a real measure with bounded smooth density, by change of variable in \(\tau\). Uniformly on \(|s|\le t_0/h\),
\[
       |\widehat\sigma_h^{u,v}(s)-F_0(s)|
            \le C_N h(1+|s|)^{-3}+ C_N h^N .                   \tag{SC5}
\]
Indeed use the expansion at \(t=hs\). For the leading integral differentiate in \(t\) while keeping \(s\) fixed, then integrate from zero to \(hs\). The derivative costs at most one power of \(s\), and repeated integration by parts in \(\tau\) against \(e^{\mathrm i s\psi}\) gains any prescribed number of powers uniformly. The higher amplitudes have an additional factor \(h\) and obey the same estimates without differentiating. Take \(N\ge3\).

**Removing the smoothing.** Choose a nonnegative real Schwartz probability density \(\rho\), bounded below near zero, with Fourier transform supported in \((-t_0,t_0)\), by squaring a real band-limited Schwartz function nonzero at zero and normalizing. Write \(\rho_h(x)=h^{-1}\rho(x/h)\). By (SC5) and Fourier inversion the density of \(\rho_h*\sigma_h^{u,v}\) differs uniformly by \(O(h)\) from the convolution of \(\rho_h\) with the real leading density. In particular it has imaginary part \(O(h)\). For \(u=u\) and \(v=v\) the corresponding measures are positive, so the uniform smoothed bound gives mass \(O(h)\) on every interval of length \(h\), by the lower bound of \(\rho\). Cauchy–Schwarz on spectral partitions also gives \(|\sigma_h^{u,v}|(I)=O(h)\) on those intervals.

Convolving a half-line indicator with \(\rho_h\) therefore changes its pairing by \(O(h)\), uniformly in the endpoint. In fact on strips of width \(h\) at distance \(jh\) from that endpoint the error is \(O((1+j)^{-3})\), which sums against the strip masses. For endpoints in the fixed bounded interval the smoothed imaginary integral is \(O(h)\), integrating on a bounded interval below the endpoint and using rapid decay below a fixed negative number since the unsmoothed spectrum is nonnegative and total variations are uniformly bounded. This proves (SC4).

## SC4. Vanishing of the commutator and completion of the inverse

First take a real \(v\in W\cap C^\infty\) supported where \(dp\ne0\) and any real smooth \(u\) supported there, without requiring \(u\in W\). Put \(C\in C_c^\infty((a,b))\) real, where \(0<a<b\). In the averaged test of SC3 let \(h=T^{-1/2}\) with \(T\) from SC2 for this interval. Integrate (SC4) by parts against \(C f_T\). By (SC3),
\[
 \begin{split}
  h\,\operatorname{Im}\int\chi(\tau)
       \langle e^{\mathrm i\tau p/h}u,\,
                C(h^2L)R e^{\mathrm i\tau p/h}v\rangle\,d\tau
       &=h^{-1}\operatorname{Im}\int C(x) f_T(x)\,d\sigma_h^{u,v}(x)\\
       &=o(1).
 \end{split}                                                     \tag{SC6}
\]
On the other hand (SC2) identifies the limit as
\[
            \int\chi(\tau)\tau
                     \int u\,C(\tau^2G)\,Dv\,d\mu\,d\tau .
\]
Indeed the \(Rv\) term costs \(O(h)\). For each fixed \(\tau\) and smooth vector \(w\),
\[
 e^{-\mathrm i\tau p/h}C(h^2L)e^{\mathrm i\tau p/h}w
                            \longrightarrow C(\tau^2G)w
\]
in \(L^2\), by the fixed-Fourier-time version of the expansion in SC3 and integration against the integrable Fourier transform of \(C\). Unitarity gives the domination, and there is no support requirement on \(w\). Choose \(\chi\) nonzero and \(C=1\) on the compact positive range of \(\tau^2G\) over the two supports \(\operatorname{supp}\chi,\operatorname{supp}u\), enlarging \((a,b)\) before selecting the sequence. Consequently \(\langle u,Dv\rangle=0\).

For arbitrary real smooth reached \(v\), localize it by a smooth function of \(G\) vanishing near zero and equal to one on the support of \(u\). This keeps it in \(W\), and \(D\) commutes with that localization. We have proved \(Dv=0\) on the noncritical set. On an open patch where \(p=p_0\) is constant, take a smooth real \(u\) supported in that patch. By self-adjointness of the extended \(R\),
\[
    |\langle u,R e^{\mathrm it p}v\rangle|\le \|Ru\|\|v\|.
\]
But by (SC2) this is the absolute value of
\(\langle u,Rv\rangle+\mathrm it\langle u,Dv\rangle\).
Thus \(Dv=0\) on every such patch. Smoothness handles the remaining critical points, since the noncritical set together with the interior of its complement is dense. Complex linearity gives \(D=0\) on all smooth reached vectors.

Now \(R1=0\), and \(R\) commutes with the step and, on smooth reached vectors, with the sensor multiplication. Every finite word on the unit is smooth since the step is bounded on every Laplacian graph norm. Thus \(R\) kills a dense set in \(W\). Its kernel is closed, and we conclude
\[
                           F(\lambda)=c\lambda
                       \quad\text{on every reached energy}.     \tag{SC7}
\]
The reached unitary therefore intertwines all pure heats in the stated ratio, giving condition 1 of SC and condition 2 by (SC1). The nonconstant sensor has a nonzero positive-energy projection, so equality of the pure-heat two-point correlations fixes the rate uniquely, for example by their slowest nonconstant exponents.

Conversely the pure-heat law identifies the reached spaces and generators up to scale by the same positive-gap Gram construction, applied for instance to a single pure time and its multiples. The reached space is unchanged by a strictly decreasing positive clock: a reducing subspace of either step reduces the individual energy projections and hence the other step; multiplication invariance follows by injectivity. Both reached spaces are the smallest closed subspaces containing \(1\) and reducing the step and the sensor. Condition 2 then intertwines the actual fixed clock steps on these spaces, proving the entire observed law. This proves Theorem SC.

**Scope beyond universality.** Only SC2 used the universal hypothesis. The same conclusion holds if each actual step is a strictly decreasing positive Markov multiplier on its own spectrum and the spectral tails admit smooth strictly decreasing extensions with \(k_i(s)-\lim_{\infty}k_i>0\) log-convex for all sufficiently large \(s\). The common limit is forced by the data. More generally it suffices that the reached matching admit the subsequential variation estimate (SC3) on each compact positive window. Mere asymptotic proportionality is not substituted for that estimate in the argument.

## SC5. Consequences for universal mixing laws

A given observed law determines the reached pure-heat experiment up to the common rate unit. On its calibrated distinct positive energies \(\lambda_j\), the possible whole universal clocks are exactly the probabilities solving
\[
             \int_{[0,1]} x^{\lambda_j}\,d\nu(x)=k(\lambda_j).
\]
Indeed necessity is SC7. For sufficiency use the same realization, where all those projections reduce the word space. The strict decrease of the observed infinite sequence forces positive interior mass in every extension. In particular:

* The mass at identity is determined as the limit at large reached energies. The essential minimum positive-time parameter in the sense \(-\log\sup\operatorname{supp}(\nu|_{(0,1)})\) is also determined in sampling units, by the large-exponent root of the moments after subtracting the identity mass. This root limit follows by bounding \(x\) above by the support endpoint and retaining a positive mass arbitrarily close to it.
* Every finite-support mixing law is uniquely determined even for a completely nonseparating smooth sensor. The reached list is infinite, and the finite power-moment lemma of [CT3](clock-tests.md) applies once the energy calibration is proved. This statement uses the law, not a claim of finite calibration for every finite-support reference.
* The reached spectrum identifies **every** mixing law exactly when \(\sum_j1/\lambda_j=\infty\), by [C4](review-sensors.md). With a convergent sum the nondensity examples there are already indistinguishable on the same source and sensor: switching between strictly decreasing positive clocks does not change the reached space.

**Dimension at a single step.** Let \(N_W(E)\) count the reached generator eigenvalues up to \(E\), with multiplicity. By SC this is determined up to rescaling the argument. If the gradient algebra has differential rank \(r\) somewhere on a \(d\)-dimensional source, then
\[
                 C_1 E^{r/2}\le N_W(E)\le C_2 E^{d/2}
\]
for large \(E\). For the lower bound take a tuple of \(r\) smooth generated functions with independent differentials somewhere. Its image contains an open ball. Choose a regular value in this ball by Sard's theorem and shrink to a compact ball of regular values by compactness. The pushforward of probability there has smooth strictly positive density by submersion charts. Every smooth bump in these coordinates belongs to \(W\) after pullback by multiplication calculus. Packing \(cR^r\) disjoint bumps at scale \(R^{-1}\) in the smaller ball gives disjoint test vectors of Rayleigh quotient at most \(CR^2\), by the upper bound on the gradient Gram matrix. The form bound holds on their span by disjoint support. Apply min–max on the reducing space. The upper bound is ambient elliptic Weyl counting.

Consequently at full differential rank anywhere, the invariant
\[
                \lim_{E\to\infty} 2\log N_W(E)/\log E
\]
is the exact minimum dimension among all weighted smooth closed realizations with universal clocks. Every larger dimension occurs by an invisible product factor and a pulled-back sensor. This applies even when the generated functions do not resolve an open patch. At lower rank the displayed inequalities alone make no claim that the lower exponent is attained.

The separation conclusions of [B1 and B4](sensors.md) still apply under their stated hypotheses. SC adds energy identification on all of the reached space when even a single resolved patch is unavailable. The open-arc version of [B7](sensors.md) can be combined with SC whenever its regularity and positivity hypotheses on the actual kernels hold. A clock with an atom at identity need not satisfy those hypotheses.

## SC6. Four observations for comparison by random heat time

There is a separate finite-order conclusion for general smooth sensors. Write
\[
      \mathcal D(\psi)=
          4\langle p^3,\psi(K)p\rangle-
          3\langle p^2,\psi(K)p^2\rangle,\qquad \psi(1)=0.       \tag{SC8}
\]
This functional, whenever the pairings are absolutely integrable, is determined by the probabilities through four observations at arbitrary positive integer gaps. Indeed one can first use zero gaps in the formal operator products by the strong limit \(I-(I-K)^n\to I\) of polynomials without constant term. This follows by spectral positivity and injectivity. It does not posit repeated recorded bits at a site. The positive powers and the zeroth moment then determine both finite spectral measures in (SC8), one signed, by polynomial approximation on \([0,1]\). Their unbounded integrals can be taken by truncation. One may instead supply the single sparse four-plus sequence of [B5](sensors.md) along any unbounded subset of integers.

For a pure multiple of the generator the value in (SC8) vanishes by the product rule
\[
            4\langle p^3,Lp\rangle=
            3\langle p^2,Lp^2\rangle=12\int p^2\Gamma(p,p).
\]
For \(I-e^{-tL}\) with \(0<t\le\infty\) it is
\[
              \tfrac12\,\mathbb E[(p(X_0)-p(X_t))^4]>0,          \tag{SC9}
\]
where \(t=\infty\) denotes independent stationary draws. This follows by expansion and reversibility. Strictness follows from strict heat positivity and nonconstancy. Thus (SC8) distinguishes local generator time from every genuinely random **subordinated generator**
\[
     \phi(s)=d s+\int_{(0,\infty]}(1-e^{-ts})\,d\Pi(t),
     \qquad d\ge0,\quad
        \int\min(1,t)\,d\Pi(t)<\infty .                         \tag{SC10}
\]
At \(s=0\) the integrand is zero by convention. This includes a reset contribution at \(t=\infty\). The measured defect for \(\phi(L)\) is exactly the integral of (SC9). Fubini follows from the \(O(1+s)\) spectral bound for the nonnegative integral and smooth vectors, or from \(\|(I-e^{-tL})p\|\le t\|Lp\|\) and its analogue for \(p^2\) at small times.

**Theorem SC6.** Suppose two candidate clocks are comparable in the following sense. In one direction, say \(X\) to \(Y\), one has
\[
                           k_Y(s)=k_X(\phi(s))
\]
with \(\phi\) of form (SC10). For any two nonconstant smooth probes, equality through order four implies \(k_Y(s)=k_X(d s)\) with \(d>0\) on the entire positive axis, and all pure-heat probabilities through that order coincide after the same rate adjustment. Thus a family pairwise ordered by such composition has its clock identified up to time units by four observations. When depth two on the reference uses finitely many energies, only the finite rectangle of [CT2](clock-tests.md) is needed.

Indeed choose \(\psi\) inverting \(k_X\) on its range, with \(\psi(1)=0\). The two spectral integrals coincide by the data. They vanish on the first source, hence (SC9) forces \(\Pi=0\). Strict decrease requires \(d>0\). The converse direction of comparability is identical with the roles exchanged. To change the measured gaps to pure heats now use bounded functional calculus on each step, approximating any desired pure heat multiplier strongly by bounded polynomials. For example first use continuous cutoffs retaining finitely many common step eigenvalues away from their accumulation points on the two sources, then uniform polynomial approximation on the compact spectral interval, using a bounded assignment agreeing on any common values. The rate change makes these assignments consistent. Products with the bounded sensor converge at fixed order. In the finite-depth version CT2 already gives the required measures by the transferred span, and spectral functions act there by finite interpolation.

**Two explicit parameter inverses.**

1. For \(k(s)=\exp(-(t s)^\alpha)\), \(t>0,\ 0<\alpha\le1\), the first positive zero of \(\mathcal D(z\mapsto(-\log z)^u)\) as a function of \(u>0\) is exactly \(u=1/\alpha\).
2. For \(k(s)=(1+t s)^{-\beta}\), \(t,\beta>0\), the first positive zero of \(\mathcal D(z\mapsto z^{-u}-1)\) is \(u=1/\beta\).

All powers here have finite integrals by smoothness, since the substituted functions grow at most polynomially in \(s\) for each fixed \(u\). At the given endpoints the substituted functions are \(ts\). Below them they are \((ts)^v\) or \((1+ts)^v-1\) with \(0<v<1\); these have (SC10) with nonzero measure since
\[
         x^v=C_v\int_0^\infty(1-e^{-rx})r^{-1-v}\,dr
\]
by scaling and convergence, and the shifted difference inserts \(e^{-r}\) into the integral. These clocks are universal. The second is a gamma mixture by the elementary gamma integral. For the first, truncate the measure in the power integral to finite mass. Exponentiating the negative truncated integral gives a Poisson mixture of sums of positive times, by the exponential series. Pass to a weak limit on \([0,\infty]\) and use the time-to-\(x\) change \(x=e^{-\mathrm{time}}\). This yields the desired universal representation.

The count can stay at four even when no assumption is made about point separation or absolute scale. In a class allowing pure heat compared with any \(k(s)=e^{-\phi(s)}\) of form (SC10), vanishing of \(\mathcal D(-\log)\) forces pure heat. For a reset followed otherwise by deterministic heat, \(k(s)=b e^{-ts}\) for \(s>0\), \(0<b\le1\), one obtains explicitly
\[
                   -\log b=
       \frac{\mathcal D(-\log)}{\mathcal D(\mathbf1_{[0,1)})}.
\]
The denominator is positive by (SC9) at infinite time.

**Limit of the single-defect test.** Even on a circle with a fixed trigonometric sensor shape, vanishing in (SC8) need not identify a pure clock against the whole universal class. In circle units \(L\cos(nx)=n^2\cos(nx)\) take
\[
 k_T(s)=\frac{e^{-Ts}+e^{-4T}}{1+e^{-4T}},
 \qquad H_T(s)=-T^{-1}\log k_T(s),
 \qquad f_b=\cos x+b\cos 3x .
\]
The symbol \(H_T\) converges to \(\min(s,4)\) pointwise. Write \(D_T(b)\) for (SC8) with \(f_b\) and \(H_T(L)\). The limit \(D_\infty\) is a polynomial in \(b\) with
\[
             D_\infty(0)=0,\qquad
             D_\infty'(0)=
                     \frac{4(3+4)-12\cdot4}{8}=-\frac52 .
\]
The derivative follows from the two identities in normalized volume
\[
 \int\cos^3 x\cos3x=1/8,\qquad
 \langle \cos^2 x,H_\infty(L)(\cos x\cos3x)\rangle=4/8 .
\]
A small fixed \(b>0\) gives negative defect for large \(T\). But \(D_T(0)>0\) by strict concavity on \(0,1,4\), equivalently by strict Jensen as in CT9. Hence an intermediate \(b\) gives zero for this nonpure clock. Shifting and rescaling to a binary probability preserves the zero by expansion and self-adjointness with \(H_T(0)=0\). This only defeats one functional of the four-point data. It is not a pair of models agreeing on all those data.

## SC7. Two readings when the same clock can be dilated

Now change the protocol explicitly. A positive setting \(s\) uses \(K_s=k(sL)\) with the **same universal mixing distribution at every setting**. In probabilistic notation take \(T\) in \([0,\infty]\) with \(x=e^{-T}\) in (CT1). Use independent draws of \(T\) on successive steps. Set \(e^{-\infty L}\) equal to projection on constants. Compositions \(K_sK_t\) matter: replacing them by \(K_{s+t}\) would discard the information used below.

**Theorem SC7.** For every nonconstant smooth sensor the mean and the two centered correlations
\[
     A(s)=\langle f,K_s f\rangle,\qquad
     B(s,t)=\langle f,K_s K_t f\rangle,\qquad
     f=p-\int p,
                                                               \tag{SC11}
\]
determine the entire clock and the positive spectral measure
\[
                   \rho=\sum_{\lambda>0}\|P_\lambda f\|^2\delta_\lambda
\]
up to the single reciprocal rescaling of energies and times. It suffices to take \(s,t\) independently in any one of the following sets:

* a subset of \((0,\infty)\) with a positive finite accumulation point;
* the grid \(s=n\Delta,\ n=1,2,\ldots\), with one fixed \(\Delta>0\).

The experiments use at most two chronological transitions with just one binary reading at each end. The grid version never accesses settings smaller than \(\Delta\).

**Recovery.** Let \(m=\rho((0,\infty))>0,\ r=\Pr(T<\infty)>0,\ b=\Pr(T=0)\). The first option gives all strictly positive arguments by separate analyticity of Laplace transforms. In the grid version the \(A\) data are the positive integer moments of \(e^{-\Delta\lambda T}\) integrated against \(\rho\) and the clock. They determine the finite part of the measure in the variable \(\lambda T\), since polynomials without constant term are dense in continuous functions vanishing at zero in the exponential coordinate. For \(B\) use the two exponential coordinates with independent times \(T_1,T_2\) and the same \(\lambda\). All positive powers in each coordinate identify the measure off the two zero axes, for example by first multiplying the measure by the product of the coordinates. In both versions we therefore obtain \(A(s),B(s,t)\) at all positive arguments by the same transforms. In particular
\[
       A(0+)=mr,\qquad B(0+,0+)=mr^2,\qquad A(\infty)=mb
\]
and all three parameters are known. These are transform values recovered from the data. They are not additional sampling times.

Restrict the recovered bivariate law of \((\lambda T_1,\lambda T_2)\) to both variables finite and strictly positive and normalize by \(m(r-b)^2\). Write \(U=\log\lambda\) under \(\rho/m\) and \(V=\log T\) conditional on \(0<T<\infty\). The observed logarithms are \(U+V_1,U+V_2\), with \(U,V_1,V_2\) independent and \(V_i\) identically distributed. Their characteristic function is
\[
              \phi_U(x+y)\phi_V(x)\phi_V(y).                     \tag{SC12}
\]
To verify uniqueness without hypotheses on the tails of the clock, compare two factorizations near zero, where every factor is nonvanishing. Taking \(y=0\) first shows that the ratio of the two \(U\)-factors is the inverse ratio of the two \(V\)-factors there. Substituting back forces this continuous ratio to be multiplicative under local addition. Conjugation symmetry makes it \(e^{\mathrm i a x}\) with \(a\in\mathbb R\). The \(U\) characteristic functions are entire: the positive energies are bounded away from zero, and smoothness gives \(\sum \lambda^N\rho(\{\lambda\})<\infty\) for every \(N\). Thus the ratio identity extends as an identity of entire functions to all real \(x\). Its isolated zeros do not obstruct recovery of \(\phi_V\) by the marginal identity and continuity. This proves uniqueness up to adding \(a\) to \(U\) and subtracting it from \(V\), exactly the rate change. Restoring the two endpoint masses recovers \(k\) on its full domain.

**Why one transition alone can fail.** In circle units use the normalized modes \(\sqrt2\cos x,\sqrt2\cos 2x\) of energies \(1,4\). Take a sensor with its centered part in the first mode alone and a two-atom clock with equal mass at times one and four. Compare a centered combination with equally split squared norm on the two modes and deterministic unit time. Use the same mean \(1/2\) and a common sufficiently small centered norm. Every \(A(s)\) agrees, although the clocks are inequivalent. For \(B\), at equal positive settings the difference is detected by the strict variance of \(e^{-s T}\) in the first system.

## SC8. Pure-heat words at exactly the same observation order

Following the two-reading calibration in SC7, equality of \(j\)-reading probabilities with one freely chosen \(K_s\) in each of the \(j-1\) successive gaps forces equality for the same readings at **all** pure heat times in calibrated units. No extra observation per gap is required. The two choices of the setting set in SC7 both suffice.

Indeed rescale so the clocks coincide. In one fixed gap, with all other settings and marks held fixed, the difference is
\[
                     \int k(s\lambda)\,d\eta(\lambda)
\]
for a finite signed spectral measure on the union of the two spectra. Its coefficients are pairings of projections of the two smooth half-word vectors on either side. Thus its positive part of the spectrum is bounded away from zero and has finite absolute moments of every nonnegative order by graph norms and Cauchy–Schwarz. The transform argument of SC7, applied to signed measures and retaining the eigenvalue-zero term as an atom at product zero, gives zero for the pushforward on strictly positive finite products. In log coordinates this means
\[
        (r-b)\phi_V(\xi)
                \int_{\lambda>0}\lambda^{\mathrm i\xi}\,d\eta(\lambda)=0 .
\]
The logarithmic transform of \(\eta|_{(0,\infty)}\) is entire as before, hence vanishes everywhere because \(\phi_V\) is nonzero near zero. Uniqueness of the Fourier transform gives \(\eta|_{(0,\infty)}=0\), and the original equality gives zero mass at eigenvalue zero. Substitution of any pure heat is justified. Repeat one gap at a time, noting that smooth half-words stay smooth under both kinds of step. Conversely, equality at all the pure times implies equality at all such clock settings by mixture and by the strong limits at times zero and infinity.

This transfers any finite-order heat inverse to the mixed protocol without increasing the number of observations, subject to the two-reading calibration. In particular the sharp depth hypotheses of a specific finite-band theorem must still be checked. For arbitrary sensors the statement recovers the pure-heat measurements of the indicated orders, without claiming they suffice for full geometry.

## SC9. One setting per trial, still with at most two readings

In SC7 two independent settings are unnecessary under either of the following additional hypotheses. Use only \(A(s)\) and \(B(s,s)\) on either specified setting set.

* The reference mixing law conditional on a finite time has moments of all orders and is moment-determinate up to dilation. For example this holds for bounded finite times, allowing extra endpoint masses.
* The nonzero finite times of the reference law are bounded below by some \(\delta>0\). No upper-tail or moment condition is required here.

In both cases the conclusion of SC7 holds against **arbitrary universal competitors**. These restrictions concern the reference only. To see this, note that diagonal data give the finite-product laws of \(\lambda T\) and \(\lambda(T_1+T_2)\) by the same univariate transform argument. Their masses again identify \(m,r,b\). Normalize \(\rho\) and condition the time draws on being finite.

**Moment-determinate times.** For the conditional law put \(m_j=\mathbb E T^j\), so \(m_0=1,\ m_1>0\). The ratios of the \(j\)-th product moments for the sum and single draw are
\[
              2+\sum_{i=1}^{j-1}\binom ji\frac{m_i m_{j-i}}{m_j}
                  \qquad (j\ge2).
\]
Finiteness transfers to the competitor because its positive energies are bounded below. Each ratio determines \(m_j/m_1^j\) successively. Moment determinacy fixes the time law up to scale. Deconvolving the positive marginal using the entire logarithmic energy transform as in SC8 gives the spectral measure. Bounded support implies the needed determinacy against all competitors by first bounding their support through the moment growth, then using polynomial approximation.

**Positive times bounded away from zero.** The infimum need not be an atom. Subtract the identity mass from the clock, writing \(g(s)=k(s)-b\) on positive arguments, and subtract the corresponding known constant and linear terms from the diagonal data. After normalization this gives
\[
             A_0(s)=\sum_j p_j g(\ell_j s),\qquad
             B_0(s)=\sum_j p_j g(\ell_j s)^2 ,
\]
where \(1=\ell_1<\ell_2<\cdots\) is the positive support of the sensor spectral measure after fixing the bottom energy to one and \(p_j>0\) are its probability weights. Absorb the energy rescaling into \(g\). The finite-product laws show that the two candidate conditional positive-time supports have the same infimum \(\delta>0\), since their energy supports both start at one. In both models
\[
        -s^{-1}\log g(s)\longrightarrow\delta,
        \qquad  g(\ell s)\le e^{-\delta(\ell-1)s}g(s),\quad\ell\ge1.
\]
The first follows by retaining mass in every neighborhood of \(\delta\). Thus \(B_0(s)/A_0(s)^2\to1/p_1\), identifying \(p_1\), and the two functions \(g,\tilde g\) have ratio tending to one.

Suppose the normalized energy measures differ. Let \(\beta>1\) be their first different atom on the locally finite union of supports, and write \(q(\ell)=p(\ell)-\tilde p(\ell)\). The single equation is
\[
 p_1 d(s)+\sum_{\ell>1}p(\ell)d(\ell s)
                    =-\sum_{\ell\ge\beta}q(\ell)\tilde g(\ell s),
 \qquad d=g-\tilde g.
\]
The right side is asymptotic to \(-q(\beta)\tilde g(\beta s)\) by the exponential gap. In fact
\[
                 d(s)\sim -q(\beta)\tilde g(\beta s)/p_1 .
\]
For detail, define \(Uu(s)=p_1^{-1}\sum_{\ell>1}p(\ell)u(\ell s)\). If there is no such atom the formula is immediate. Otherwise let \(\gamma>1\) be their least position. Iterate \(I+U\) by finite substitution through depth \(n\) with \(\gamma^n>\beta\). Each positive power \(U^i\) on the right-hand side is \(O(e^{-\delta\beta\gamma^i s})\), and the remainder \(U^n d\) is \(O(e^{-\delta\gamma^n s})\) since \(d=O(e^{-\delta s})\). Both are negligible against \(\tilde g(\beta s)\).

Apply the squared equation now. The first difference term
\[
                  p_1 d(s)(g(s)+\tilde g(s))
\]
has nonzero leading coefficient and exponential rate \(\delta(\beta+1)\). All terms with \(\ell>1\) in the sum of weighted differences of squares are \(O(e^{-\delta(\beta+1)\gamma s})\) when present. The right side from the weight differences is \(O(e^{-2\delta\beta s})\). Both rates are strictly greater than the first one, a contradiction. Hence the energy measures agree. The equality of positive marginal product laws now gives \(g=\tilde g\) by continuity of the time characteristic functions and the isolated zeros of the entire logarithmic energy transform. Restoring the endpoint masses proves the second assertion.
