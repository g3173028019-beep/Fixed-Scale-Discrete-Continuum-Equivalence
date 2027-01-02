# One scalar marginal per setting on a positive-dimensional state space

## RI1. Review of the two innovation inverses

I find no blocking issue in [marginals](marginals.md) or [innovations](innovations.md).

* The continuation to a negative discount uses the unrestricted moment formulas on \((-1,1)\). At \(t=-\delta\), the two first-letter alternatives for each fixed tail differ by \(1+\delta\), forcing opposite signs inside the target support. This gives equality of the two translated compact half-supports, even with atoms. It requires the common vertical scale when used without §5's gain calculation.
* In the bounded-variation argument the highest coefficient after taking primitives has a locally BV density, because one primitive of a finite measure has locally bounded variation. A nonzero BV function has a nonzero continuity point after choosing a standard representative. The signed-measure domination therefore contradicts condition (1).
* In the second-order calculation, subtracting the variable times the unweighted coefficient from the weighted one gives \(m+Dn\), by the two commutators with multiplication by the variable. Differentiation isolates \(D^2n/2\). Compact support removes the integration constants. The order-three perturbation in §6 is indeed in both kernels. It does not show nonidentifiability by actual processes.
* In the uniform forecast example \(g(0.49)=0.37495\) and \(g(0.51)=0.39495\). A high-slope first application is therefore followed by a low-slope one, giving the claimed two-step contraction. Both contributions on the overlap have identical weights. Inverting each branch given its sign and using conditional independence of more recent signs given the intervening forecast justifies the entropy chain rule there.
* The modulation in I has locally finite exponent support. Truncating before the finite-variable implicit expansion is legitimate because the \(\beta_i\) stay in \([1,2]\) and the covariance kernel divided by \(1-t\) stays bounded there. The cumulant logarithmic derivative is \(-2(n^2-4)/(3(n+1))\), nonzero for the required orders. For the ordinal inverse, empirical frequencies at random thresholds are justified by sandwiching continuity points and separately treating every atom. The two first-letter values survive the marginal quantile inverse almost surely, so the larger conditional rank identifies the plus symbol. In the final chain-of-intervals argument the use of **strict** sibling overlap matters.

The connected-component method of I uses a totally disconnected history space. On a smooth manifold there is a replacement. The first few observations can serve as local coordinates while the last one prescribes their velocity. This recovers the pairing of unpaired distributions without tracking an individual sample.

## RI2. The observation and inverse

Let \(T\) be a \(C^1\) local diffeomorphism of a closed \(d\)-manifold \(M\), \(d\ge1\), with an invariant Borel probability \(\nu\) giving zero mass to periodic points. In particular the results apply to a fixed Anosov diffeomorphism with any nonatomic invariant probability. Choose a single smooth scalar \(f\) by the spatial Gaussian prescription of [H1](seeds2.md), with any smooth deterministic mean. The mean \(m=\int f\,d\nu\) is nonzero almost surely because of the independent constant term. Define
\[
 Z_t=(1-t)\sum_{j\ge0}t^j f\circ T^j,\qquad
 Y_t=(1+t)Z_t+\sum_{i=1}^d t^{\alpha_i}(1-t)^i\partial_t^i Z_t,
                       \qquad \alpha_i=\pi^i.                  \tag{RI1}
\]
The exponents only require rational independence together with 1. This is a single linear filter of a single scalar sequence. Its weights are explicitly
\[
 (1+t)(1-t)t^j+
   \sum_{i=1}^d t^{\alpha_i}(1-t)^i\partial_t^i[(1-t)t^j].
\]
No numerical differentiation of the data is called for. The modulation and the maximum derivative order are design choices.

**Theorem RI.** For a fixed source and invariant law as above, almost surely the **unlabelled set of separate scalar distributions** of \(Y_{t_n}\) determines all discounts and the entire stationary law of the sequence \((f(T^j x))_{j\ge0}\), under either condition:

1. The \(t_n\in(0,1)\) are distinct, tend to one, and \(\sum_n(1-t_n)=\infty\). A competitor may use **any bounded stationary scalar process**, with the same readout order.
2. The discounts are any distinct sequence tending to one. In both processes, every fixed-order joint cumulant of the scalar sequence at assigned times decays exponentially in the largest consecutive gap after the times are ordered, with constants allowed to depend on order. This includes Hölder observables of mixing finite-state Gibbs shifts as explained below.

One may instead give the separate joint distributions of \(Z_t,\partial_t Z_t,\ldots,\partial_t^d Z_t\) at the **known** settings. If \(T\) is a diffeomorphism with finite fixed sets for each positive power and \(\nu\) has full support, the resulting process support with left shift is almost surely a topologically conjugate copy of \((M,T)\). In particular if two such independently generic experiments agree, the conjugacy also identifies the sensors and measures. No prior identification of the manifolds is used. Against an unrestricted competitor the assertion is about the scalar process, which may be a proper factor.

The nonsummability condition permits arbitrary dynamics without mixing or a transfer gap. A single prescribed sequence such as \(t_n=1-1/n\), \(n\ge2\), works in that version. In dimension four (RI1) uses only orders zero through four.

## RI3. From unpaired one-dimensional laws to joint derivatives

First \(\mathbb E Y_t=(1+t)m\) by stationarity. Twice \(m\) is the unique accumulation point of these means. Hence \(t\) is recovered at every setting, including for negative \(m\). A common unknown multiplicative gain simply scales the reconstructed process. No unknown additive offset is included.

For each fixed positive integer \(n\) the scalar moment is
\[
 \mathbb E Y_t^n=
  \sum_{|\ell|=n}\binom n\ell t^{\sum_{i=1}^d\ell_i\alpha_i}
    (1+t)^{\ell_0}(1-t)^{\sum_{i=1}^d i\ell_i}
              \mathbb E\prod_{i=0}^d(\partial_t^i Z_t)^{\ell_i}. \tag{RI2}
\]
In either case of the theorem equality at the supplied settings extends to all \(0<t<1\).

For case 1 take the difference of the moments on the complex disk \(|t-1/2|<1/2\), with the holomorphic powers on the right half-plane. All derivatives through order \(d\) are bounded by \(C(1-|t|)^{-d-1}\) there by absolute summation. Since \(1-|t|\ge|1-t|^2/2\) on this disk, multiplying by \((1-t)^{2n(d+1)}\) makes the difference bounded analytic. Its zeros violate the disk Blaschke condition after mapping by \(2t-1\). Indeed Jensen's formula for a nonzero bounded analytic function, factoring off a possible zero at the center, bounds the sum of minus log moduli of its zeros, whereas here \(\sum_n(1-|2t_n-1|)=\infty\). The argument applies separately to all moments and also directly to supplied joint derivative moments.


For case 2 let \(V_j\) be the stationary scalar process, \(S_t=\sum_{j\ge0}t^j V_j\). At order \(n\) the joint cumulant of \(S_{s_1},\ldots,S_{s_n}\) equals
\[
 \frac{1}{1-\prod_i s_i}
 \sum_{\min j_i=0}\operatorname{cum}(V_{j_1},\ldots,V_{j_n})
                                \prod_i s_i^{j_i}.
\]
The numerator is analytic around the all-ones point. Indeed for \(n\ge2\) the largest gap is at least \(\max_i j_i/(n-1)\) and the count with a fixed maximum grows polynomially. The first-order numerator is constant. Moments are polynomials in these cumulants. Multiply by the normalization factors and differentiate in independent coordinates before taking the diagonal, giving at worst finite-order poles at one. The powers \(t^{\alpha_i}\) are analytic there. Thus equality extends by removing the poles and ordinary analytic uniqueness.

For the Gibbs example, take the usual normalized transfer presentation with a Hölder spectral gap as in [T](transfer.md). For functions of separated finite blocks with sup norms at most one, the correlation error is bounded uniformly by \(C\theta^l\) for a gap of length \(l\). Indeed applying the transfer operator through the entire first block to its bounded cylinder function produces a uniformly Hölder function: compare weights of each allowed prefix at two tails by summable variations, using the common first symbol of the tails for a one-step presentation. The subsequent gap gives the estimate. For a two-sided Hölder observable truncate each factor to a cylinder of radius one fourth of the largest gap, then shift the whole window to nonnegative sites. Truncation errors and the independence error across the residual gap are exponentially small. This works for every subcollection meeting both sides. Replacing its mixed moments by the independent ones makes the joint cumulant vanish, proving the assumption. A Hölder factor of such a process needs no new estimate.

Return now to (RI2) **near zero**. Every coefficient multiplying a fractional power is analytic there. For fixed \(n\), different multiindices have exponents differing by nonintegers, since the total order fixes \(\ell_0\) once the other entries are known. Hence the scalar moments separate the entire Taylor series of each coefficient by successively removing the lowest remaining power. The elementary factors are nonzero near zero. This gives every joint moment of the derivative vector there and thus its full laws by compact support. Write \(J_j(t,x)=(Z_t(x),\ldots,\partial_t^j Z_t(x))\). We have recovered the separate laws of \(J_d(t,\cdot)\) throughout a neighborhood of zero, including zero.

## RI4. Recovering the pairing on a manifold

For \(x\) drawn from \(\nu\), with probability one over the seed and then almost surely over \(x\), the following hold:
\[
 \begin{split}
  &J_d(0,y)=J_d(0,x)\ \Longrightarrow\ y=x
                           \quad\text{for all }y\in M,\\
  &D_x J_{d-1}(0,x)\text{ is invertible}.                         \tag{RI3}
 \end{split}
\]
Indeed the jets at zero are invertible triangular combinations of \(f(x),\ldots,f(T^j x)\), since the \(i\)-th derivative for \(i\ge1\) equals \(i![f(T^i x)-f(T^{i-1}x)]\). For fixed \(x\) with distinct forward points, the gradients of the first \(d\) readings have a joint density. Interpolation of first jets at finitely many distinct points by polynomials of the embedding follows by multiplying by squared-distance factors vanishing at all the other points and prescribing the remaining first jet after division. The local diffeomorphism hypothesis makes every pullback on cotangent vectors invertible. Thus the second assertion holds at fixed \(x\) almost surely.

For the first assertion, only finitely many \(y\) have a forward point through time \(d\) in common with one of those of \(x\), by finite fibers. Each \(y\ne x\) in this list is excluded already by \(f(x)\ne f(y)\) almost surely. Exhaust the other \(y\)'s by compact sets with mutual **cross** distance of the two finite segments bounded below. At each such pair the \(d+1\) differences of readings have positive definite covariance by interpolation at the distinct \(x\)-states while holding the other segment fixed. Repeats within the other segment do no harm. On each compact set there is a uniform lower eigenvalue bound by continuity. With a bounded \(C^1\) norm of the seed, equality anywhere forces a radius-\(\epsilon\) net center into a Gaussian box of side \(O(\epsilon)\) per coordinate. The probability is \(O(\epsilon^{-d}\epsilon^{d+1})\to0\). Exhaust the norm bounds and apply Fubini. The exceptional set is measurable by taking a countable union of compact-distance collision tests. Eventual repetitions have zero \(\nu\)-mass by invariance and the periodic hypothesis. This proves (RI3).

Now take almost any competing scalar sequence \(w=(w_j)\). Its jet at zero has a unique preimage \(x\) satisfying (RI3), by equality of laws. At every sufficiently small **rational** \(t>0\) its jet lies in \(J_d(t,M)\) almost surely, and hence at every small \(t\) by compactness and continuity. All matching states converge to \(x\) as \(t\downarrow0\) by the singleton fiber. Near zero the source jets are \(C^1\) in \((t,x)\): the derivative of \(T^j\) grows at most exponentially and the differentiated geometric series converge uniformly there.

Apply the inverse function theorem to
\[
              (t,y)\longmapsto(t,J_{d-1}(t,y))
\]
at \((0,x)\). Every matching state must locally be the same \(C^1\) function \(x(t)\), and its last derivative reading agrees too. Differentiating the first \(d\) observation identities gives
\[
                    D_xJ_{d-1}(t,x(t))\,\dot x(t)=0.
\]
Indeed the explicit \(t\)-derivatives on both sides agree from the next \(d\) entries. Thus \(x(t)=x\) on a positive interval. Analyticity of \(Z_t/(1-t)\) gives
\[
                         w_j=f(T^j x)\qquad(j\ge0).
\]
The recovered point has distribution \(\nu\) by uniqueness at zero. For measurability one can exhaust the good set in (RI3) up to null sets by compact pieces with continuous inverse on their images. Hence the complete sequence laws coincide. This argument puts no differentiable structure on the competing process.

**Topological upgrade.** Suppose \(T\) is invertible with finite periodic sets of each order. Almost surely the first \(2d+1\) scalar readings separate **all** points. For two nonperiodic points, or one nonperiodic point and a periodic point, the \(2d+1\) differences have full covariance rank. Disjoint orbit segments are handled by interpolation on the nonperiodic segment. Overlap of nonperiodic segments means one is a nonzero shift along the same orbit. The corresponding differences of point evaluations form the oriented edges of a finite forest on integer indices, hence are independent. On the open full-rank subset of \(M^2\) exhaust by compact sets with uniformly positive least eigenvalue and apply the net argument with \(2d\) parameters. Pairs of distinct periodic points are countable and separated already by the first reading. This proves the upgrade by compactness and full support. Recovering the process support supplies the state space, the map by left shift, and the seed by the first coordinate.

**Genuine roughness.** For the Anosov hypotheses of H with smooth \(T\), \(Y_t\) is nowhere differentiable simultaneously for \(e^{-b}<t<1\), almost surely for that fixed source. Its coefficient at time \(j\) is \(t^j P_t(j)\), a polynomial of degree \(d\) with strictly positive leading coefficient. In the one-path rank argument of H3 on unstable disks at depth \(N\), normalize by \(t^N(1+N)^d\). The terminal coefficient stays bounded below on compact discount intervals for large \(N\), while earlier lag \(l\) costs at most \(C t^{-l}\) and later lag \(l\) costs at most \(C(1+l)^d t^l\). The same early and late tails therefore give the E2 one-path rank lower bound after normalization. The center and parameter nets work with the same strict exponential margin, since polynomial factors can be absorbed in an arbitrarily small loss in the modulus (H4), and the parameter derivative is uniformly bounded on compact discount intervals. Thus the measurement remains rough at the supplied large settings. Recovery of the process uses analytic continuation of its moments and does not require evaluating any sample near zero.


## RI5. Pressure for the very same mixed scalar

For the rank-graph setup of [Theorem T](transfer.md), take \(V\) Hölder of positive asymptotic variance on the binary shift and use \(V\) in place of \(f\). Let \(t=e^{-a}\), \(k=d+1\), and let \(u\) solve \(P(u(z)\psi)=z\), \(u(0)=1\). The parameter \(d\) here may be any fixed nonnegative integer specifying the derivative order.

**Theorem RJ.** For the joint derivative graph of \(Z_t\) through order \(d\), and indeed its image under **any rank-\(l\) linear map of the vertical coordinates**, \(1\le l\le k\), the resulting graph \(\Gamma_a\) satisfies for every sufficiently small \(a>0\)
\[
 l+u(la)-Ce^{-c/a}\ \le\ \dim_H\Gamma_a
 \ \le\ \overline{\dim}_B\Gamma_a\ \le\ l+u(la).                 \tag{RI4}
\]
For the graph measure of a uniform rank the corresponding almost sure local dimension bounds are
\[
 l+1-la/h_\nu-Ce^{-c/a}
 \ \le\ \underline{\dim}_{\rm loc}\ \le\ \overline{\dim}_{\rm loc}
 \ \le\ l+1-la/h_\nu.                                          \tag{RI5}
\]
The projection may be chosen separately at each \(a\). For \(l=1\) this includes exactly (RI1). In particular the **same scalar filter** supplies the pressure germ via graph dimensions and the entire process by unpaired laws whenever the inverse hypotheses hold.

**Proof.** At fixed \(a\) the jet coordinates are an invertible linear transform of the sums with weights \(e^{-aj}v(aj)\), where
\[
 v(z)=(1,z/2,\ldots,(z/2)^{k-1}/(k-1)!)^t .
\]
Indeed the \(i\)-th derivative weights are the same exponential times a degree-\(i\) polynomial with nonzero leading coefficient. Let \(J\) be the lower shift matrix, \(Je_i=e_{i+1}\) and \(Je_k=0\). With \(D=e^{-a}\exp(aJ/2)\) the weights are \(D^j e_1\). Thus
\[
 \|D\|\le e^{-a/2},\quad \|D^{-1}\|\le e^{3a/2},
 \quad \det D=e^{-ka},
 \quad
 \|D^{\pm n}\|\le C(1+an)^{k-1}e^{\mp an}.                       \tag{RI6}
\]
We detail the modifications needed for the non-diagonal block and the arbitrary projection.

1. The prefix corrections in T3 carry \(D^{-j}e_1\) instead of diagonal inverse weights. Their Hölder norms stay bounded by (RI6) and geometric variations, and the exact restriction identity uses \(D^m\). For frequencies on the small annulus the scalar coefficients in T5 are \(\zeta\cdot e^{-aj}v(aj)\). Their variation is bounded and their squared sum through \(\lceil1/a\rceil\) is at least \(c|\zeta|^2/a\) by the positive definite Gram matrix of these independent functions on \([0,1]\). For larger frequencies stop when \((D^t)^m\zeta\) first enters the small ball. Its norm there is at least the ball radius times \(e^{-3a/2}\). The same Fourier ceiling T4 follows.
2. In T6–T8 take \(Q=D^m\), \(m=\lceil\kappa/a^2\rceil\), and the smoothing parameter \(t_0=\|Q\|\). We have \(e^{-am}\le t_0\le e^{-am/2}\), \(\det Q=e^{-kam}\). For small fixed \(\kappa\) the exponential Fourier ceiling still absorbs every factor \((\det Q)^{-1}t_0^{-2k}\) and \(t_0^{-2(k+1)}\) with room for \(t_0^4\). The Gaussian multiplier uses \(Q^t\) in Fourier variables and the narrow Gaussian is \(t_0^2QG\) in space. Consequently the exact smoothing identity and T7 are unchanged. In the final covering of a small ball by translates of \(Q^n B_M\), take its singular axes, all at most \(M t_0^n\), with product \(M^k(\det Q)^n\). This gives T8,
\[
       \mu_p(B(y,r))\le C_a r^{k-\epsilon_a},\qquad
                      \epsilon_a\le C e^{-c/a},
\]
for every normalized prefix distribution and nearby Gibbs tilt.
3. After a nonsingular output change the given rank-\(l\) projection has orthonormal rows \(L\) in these coordinates. A projected prefix image at depth \(n\) has linear part \(LD^n\). All its \(l\) nonzero singular values lie between \(C^{-1}(1+an)^{1-k}e^{-an}\) and \(C(1+an)^{k-1}e^{-an}\), by (RI6). Inside the fixed support ball \(B_M\) of a normalized prefix law, the inverse image of a projected ball of radius \(r\) fits in at most
\[
                  C_a r^{-(k-l)}(1+n)^{l(k-1)} e^{lan}
\]
balls of radius \(r\), by singular coordinates. T8 therefore yields conditional mass at most \(C_a(1+n)^{l(k-1)} r^{l-\epsilon_a} e^{lan}\). Conversely a projected piece needs at most \(C_a(1+n)^{l(k-1)}r^{-l} e^{-lan}\) balls at the horizontal stopping scale \(r\asymp\nu[w]\) for sufficiently small \(a\). Here \(e^{-an}\ge c r\) by the uniform conditional bounds.

At that stopping scale \(n=O(|\log r|)\), so the polynomial losses do not affect dimensions. The Gibbs tilt at \(u(la)\) has prefix mass comparable to \(\nu[w]^{u(la)}e^{-lan}\), canceling the exponential factor in each estimate. Summing the projected covers over the stopping antichain and bounding the tilt mass in a ball using the bounded number of horizontally relevant prefixes proves (RI4). For (RI5) use the same two depths \((1\mp\epsilon)|\log r|/h_\nu\) as T §4, since the additional polynomial factors are subexponential and the projected upper cover still applies at the larger depth. This proves RJ.

**Application to binary innovations.** Use \(V=1+U\) in the notation of [I](innovations.md), so the mean is one and asymptotic variance is strictly positive. Formula (RI2) supplies the whole joint jet law even when only the scalar \(Y_t\) is observed separately at unlabelled settings tending to one. For sufficiently large finite \(d\) depending on the regularity class, I §4 then applies after subtracting the known constant: its Laurent zero bound makes the source jets injective on a parameter interval and connected components recover the entire stationary law. At the same time, (RI4) with \(l=1\) gives the pressure germ from dimensions of that exact scalar's rank graphs, as in T §5. The marginal and dimension conclusions concern different data derived from the same real-valued response. No latent realization is identified from a binary factor without further assumptions.


## RI6. Unlabelled joint derivatives without a mean convention

In case 2 of RI, even the **unmodified** joint derivative version needs no numerical setting labels. In fact the law of the first two entries already calibrates them for any stationary signal with the moment continuation of RI3, unless the signal is time-constant almost surely. This does not require positive asymptotic variance.

Write \(U\) for the shift isometry on the probability Hilbert space here, \(g\) for the centered first reading and \(v(t)=\operatorname{Var}Z_t\). Put \(h=(I-tU)^{-2}g\). The centered first reading and its derivative are \((1-t)(I-tU)h\) and \(-(I-U)h\), respectively. Hence
\[
 v'(t)=2\operatorname{Cov}(Z_t,\partial_t Z_t)
       =-(1-t^2)\|(I-U)h\|^2.
\]
This is strictly negative unless \(Ug=g\), since \(I-tU\) is invertible and commutes with \(U\). The supplied law gives both \(v\) and \(v'\). In case 2 the variance extends analytically to one by RI3 and boundedness on the real interval.

Suppose two models give the same unlabelled collection. The variances have a common accumulation value \(v_*\) at one. For each model the positive difference \(v(t)-v_*\) vanishes to some finite order \(n_i\) there. Use the common coordinate \(z=(v-v_*)^{1/(n_1 n_2)}\). Each corresponding parameter \(t_i(z)\) is analytic at zero by first taking its own \(n_i\)-th root of the difference, an analytic local coordinate with nonzero derivative after choosing the sign positive for \(t<1\). Equality of the covariance entries gives \(v_1'(t_1(z))=v_2'(t_2(z))\) on the sequence and therefore throughout the small positive interval. Differentiating the matched variances gives \(t_1'(z)=t_2'(z)\). Both parameters tend to one, hence agree. Analytic continuation gives equal variance functions on the whole open interval, and strict monotonicity then matches every setting. The same reasoning survives a fixed unknown gain and offset of the underlying observable, recovering the process in its recorded units. The time-constant exception is intrinsically visible by zero derivative and contains no information about the discount.
