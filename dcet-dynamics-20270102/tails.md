# Jump entropy, hyperbolic torus maps and the dimension cost of reversal

This note concerns exact stationary words at fixed positive spacing. The site step can be directed, nonnormal and noninjective. The stationary probability can have infinite Shannon entropy. There is no localization or regularity assumption on the site likelihoods.

**Main conclusions.** For a hyperbolic torus map followed by ordinary heat and observed through strictly positive finite Fourier likelihoods, all forward powers of the deterministic part with arbitrary fresh shifts or noise laws have one common finite site model. The measured tuple can be an embedding. With the fixed positive amount of heat after each deterministic power, adding the reverse controls rules out every countable model by a two-transition test. See T4–T7. If only one fixed forward step and its reverse are used, a bounded-degree countable model with microscopic adjoints exists, but the necessary jump growth for every such model is exponential, by T8–T9 and §12.

For any integer torus automorphism and its stationary reverse, with ordinary heat smoothing at a fixed tick, T11–T12 classify the minimum dimension when the microscopic steps are adjoints and the coordinate quadratures are available. Finite placement is possible exactly when every eigenvalue of the automorphism is a root of unity. In that case take a unipotent power \(I+N\) of its transpose. The exact minimum is \(1+{\bf1}_{N\ne0}+\sum_{j\ge0}\operatorname{rank}N^j\). With directed steps and stationary concentration the same existence test holds and the numerical lower bound is one less. T13–T14 address several generators with an additional heat clock. Three elementary shears in four dimensions can force a minimum of 21. T15 gives the exact concentrated directed minimum \(d\) for finite linear groups.

These directional statements concern the indicated controlled experiments. They do not impose microscopic reversal on an unrestricted directed competitor. For ordinary self-adjoint continuum heat alone with an arbitrary finite microscopic jump ratio, the general directed lower bound without tail assumptions remains open here.

**A fixed-ratio result.** In every smooth dimension \(d\ge2\) there are finite strictly positive trigonometric likelihood experiments of full rank on a flat \(d\)-torus such that *every* countable stationary site realization has a site with at least \(2^d\) possible next sites. At jump cap at most \(5/\sqrt{24}\) times the separation this forces \(n\ge d\). In dimension four the same conclusion holds up to the larger ratio \(\sqrt{10}/3\). The experiments use one positive heat tick and all stationary words. They can be chosen at any prescribed tick by scaling the metric.

The argument estimates a conditional entropy directly from the observed table. For these experiments the best asymptotic bound from independent conditional emissions alone is exactly \(d\log 2\) nats per tick. The conclusion on the number of possible successors survives without specifying a cap. T3 gives a complementary tail-free exclusion of all finite dimensions for a noisy mixing Cantor source, despite its bounded-degree countable realization. Compare [ED](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/directed-test.md).

## 1. An intrinsic rate and its exact variational meaning

Write \(Y\) for the stationary observed process on a finite alphabet \(\mathcal A\), with entropy rate \(h\) in nats. For a positive integer \(m\) define
\[
 S_m=\max \mathbb E\sum_{i=1}^m H(p_i),
 \qquad
 \mathbb E\,p_1\otimes\cdots\otimes p_m
       =\mathop{\rm Law}(Y_1,\ldots,Y_m),
 \qquad p_i\in\mathcal P(\mathcal A).
\]
Here the joint law of the \(p_i\) is free. Compactness gives the maximum. By finite-dimensional convexity a mixture with at most \(|\mathcal A|^m+1\) terms suffices, matching the product-law vector and the entropy sum. Define
\[
 \mathcal C(Y)=h-\inf_{m\ge1}S_m/m .
 \tag{T1}
\]
The \(S_m\) are subadditive by restriction, so the infimum is also a limit. Equivalently \(\mathcal C\) is the limiting normalized minimum of \(I(Y_{1:m};Z)\) over latent variables making the individual letters conditionally independent. This is the many-variable version of Wyner's common information.

In fact \(h-\mathcal C\) is the largest \(\mathbb E H(p_0)\) over stationary processes of probability vectors \(p_i\) whose conditionally independent emissions give the observed law. For one direction restrict such a process to \(m\) ticks. For the other, repeat an optimizing random \(m\)-tuple periodically with an independent uniform phase. Its expected entropy at the origin is \(S_m/m\). A fixed window of \(r\) emissions has the target law except for a possible discrepancy from the at most \(r-1\) phases crossing a seam. Take a weak subsequential limit on the compact space of two-sided probability-vector sequences. Fixed emission probabilities and the one-coordinate entropy are continuous there. This gives an optimizer. No Markov or placement structure is asserted for that optimizer.

**Theorem T1.** For any stationary countable Markov model \(X\) with site emissions and transition \(P\),
\[
 \mathcal C(Y)\ \le\ \sum_x\pi_x H(P(x,\cdot))
 \ \le\ \sum_x\pi_x\log |\operatorname{supp}P(x,\cdot)|.
 \tag{T2}
\]
The stronger first inequality pays for the actual transition randomness. To prove it, condition on the hidden block. Conditional independence gives
\[
 H(Y_{1:m})-S_m
       \le I(Y_{1:m};X_{1:m})
       \le I(Y_{1:m};X_1)+(m-1)H(X_2\mid X_1).
\]
For a finite set \(F\), disclose \(X_1\) on \(F\) and only the symbol \(*\) elsewhere. This bounds the first information on the right by
\(\log(1+|F|)+m\pi(F^c)\log|\mathcal A|\).
Take \(m\to\infty\) for fixed \(F\) and then exhaust the state set. In particular the proof never subtracts two infinite entropies. The last inequality in (T2) is the finite-support entropy bound, with infinity allowed.

There are two useful variants.

* For a block experiment on a periodic schedule, cut at one site per period and let \(U_i\) be the entire observed block up to the next cut, including the first letter and excluding the last. Given the chain of cuts the blocks are independent by the Markov factorization. Thus \(\mathcal C(U)\le H(X_L\mid X_0)\le\log V(L)\) for period \(L\), using the full period transition. The proof adds only one last hidden cut. Here \(V(L)\) bounds the number of reachable sites in \(L\) jumps. This works for time-dependent steps sharing the stationary law.
* Under independent products of stationary sources the rates \(\mathcal C\) add. For each \(m\) combine optimizers for the lower bound on \(S_m\), and project a joint optimizer to the factors and use entropy subadditivity for the upper bound. Thus a fixed finite signal of positive rate already enforces exponential jump degree in its number of independent copies.

## 2. A full-rank family and the number \(\log 2\)

Use the circle of length \(2\pi\) with stationary uniform state \(\theta\) and heat multiplier \(e^{-t k^2}\) at a fixed \(t>0\). One increment is a centered normal of variance \(2t\) reduced modulo \(2\pi\). Take \(r\ge2,\ M=2r+1,\ \Delta=2\pi/M,\ u_j=j\Delta\) for \(0\le j<M\). For
\[
 F_r(u)=r^{-1}\left|\sum_{b=0}^{r-1}e^{ibu}\right|^2
\]
use the finite strictly positive probabilities
\[
 q_j(\theta)=M^{-1}\left[(1-1/r) F_r(\theta-u_j)+1/r\right].
 \tag{T3}
\]
The discrete Fourier sums give \(\sum_j q_j=1\), \(\int q_j(\theta)\,d\theta=\Delta\), and
\[
 \mathbb E(e^{iu_{Y_i}}\mid\theta_i)=\rho e^{i\theta_i},
 \qquad \rho=(1-1/r)^2.
\]
In particular the measured linear span contains both quadratures. Tensor the construction over \(d\) independent coordinates for the full differential rank \(d\) experiment. All asymptotic statements below concern the choice of a *single finite experiment* sufficiently far along \(t\downarrow0,\ rt\to\infty\). No hidden model is passed to a limit.

**Theorem T2.** For these laws
\[
                  \mathcal C(Y)=d\log 2+o(1).
 \tag{T4}
\]
We prove the scalar formula. Denote the differential entropy of the wrapped centered normal with variance parameter \(v\) by \(h_{\rm w}(v)\). As \(v\downarrow0\),
\[
 h_{\rm w}(v)=\tfrac12\log(2\pi e v)+o(1).
\]
Indeed, lifting the reduced angle by its integer winding gives the ordinary normal. The lost conditional entropy is between zero and the entropy of the winding, which tends to zero by the Gaussian tail estimate on the intervals \([(2j-1)\pi,(2j+1)\pi]\). A shift of the reduced angle does not change the entropy.

For any density \(p\) on the circle, the entropy after the channel (T3) is at least \(h_{\rm diff}(p)-\log\Delta\). This follows by Jensen on each probability kernel \(q_j/\Delta\) and summation over \(j\). Given the previous state, the next letter is independent of all earlier readings, so
\[
                         h(Y)\ge h_{\rm w}(2t)-\log\Delta .
 \tag{T5}
\]
Conversely write \(U_i=u_{Y_i}\). Its principal angular error from \(\theta_i\) has second moment at most \(\pi^2(1-\rho)/2\), using \(|u|\le(\pi/2)|e^{iu}-1|\) on \([-\pi,\pi]\). The principal difference \(U_i-U_{i-1}\) therefore has root mean square at most \(\sqrt{2t}+O(r^{-1/2})\). Jitter this discrete difference by an independent uniform variable on \([-\Delta/2,\Delta/2]\) on the real line. Its differential entropy is the discrete entropy plus \(\log\Delta\). The Gaussian maximum-entropy bound at fixed variance and \(H(Y_i\mid Y_{i-1})\le H((Y_i-Y_{i-1})\bmod M)\) give
\[
                     h(Y)=\tfrac12\log(4\pi e t)-\log\Delta+o(1).
 \tag{T6}
\]

For a lower bound on \(S_m/m\), condition on the underlying Brownian positions half a tick to either side of every integer, and on the lifted increments between consecutive half ticks. One can generate these data starting with a uniform angle and independent real increments of variance \(2t\). The midpoints of the intervals are then independent modulo \(2\pi\), each given by its interpolated mean plus an independent normal of variance \(t/2\). Applying the entropy bound for (T3) gives
\[
                          S_m/m\ge h_{\rm w}(t/2)-\log\Delta.
 \tag{T7}
\]

For the converse take any product decomposition of the observed block. Write \(Z_i=e^{i U_i}\), \(m_i=\mathbb E(Z_i\mid p_1,\ldots,p_m)\). The alternating sum annihilates the slow common motion. Conditional independence gives
\[
\begin{split}
 \frac1m\sum_i \mathbb E(1-|m_i|^2)
 &\le\frac1m\mathbb E\left|\sum_{i=1}^m(-1)^i Z_i\right|^2\\
 &\le 1-\rho^2+\rho^2\tanh(t/2)+1/m .
\end{split}
 \tag{T8}
\]
In fact the off-diagonal covariances are \(\rho^2 e^{-t|i-j|}\), with diagonal one. The alternating quadratic form for \(\lambda^{|i-j|}\), divided by \(m\), is
\((1-\lambda)/(1+\lambda)+2\lambda(1-(-\lambda)^m)/(m(1+\lambda)^2)\).
The last term is at most \(1/m\).

Jitter each conditional grid distribution uniformly within its cell, now on the circle. Its density has entropy \(H(p_i)+\log\Delta\). Its circular variance \(v_i=1-|\mathbb E e^{iu}|^2\) is at most \(1-|m_i|^2+\Delta^2/12\), by the squared chord bound for the jitter. For any circular density of variance \(0<v\le1\),
\[
 h_{\rm diff}\le
 \log\int_{-\pi}^{\pi}e^{\cos u/v}\,du-\sqrt{1-v}/v
 =\tfrac12\log(2\pi e v)+b(v).
 \tag{T9}
\]
Compare by relative entropy to the normalized exponential centered at the argument of its first moment. The remainder \(b\) is bounded on \((0,1]\) and tends to zero at zero. To see this put \(u=\sqrt v\,w\) in the integral after removing \(e^{1/v}\) and dominate by \(e^{-2w^2/\pi^2}\). Also \((1-\sqrt{1-v})/v\to1/2\).

Average (T9) over the mixture and a uniform index \(i\). Jensen controls the logarithm by the logarithm of the mean variance. The bounded remainder has mean \(o(1)\) whenever the mean variance tends to zero, by splitting at a fixed small threshold. By (T8) after \(m\to\infty\) the mean variance is at most \(t/2+o(t)\), since \(rt\to\infty\). Consequently
\[
                \inf_m S_m/m\le \tfrac12\log(\pi e t)-\log\Delta+o(1).
\]
This and (T6)–(T7) prove (T4). The alternating test matters. A difference of two neighboring letters alone gives a variance bound twice as large.

## 3. Euclidean consequences at fixed spacing

For fixed \(d\), choose one positive \(t\) and finite \(r\) so that \(\mathcal C>\log(2^d-1)\), possible by (T4). Thus (T2) forces degree at least \(2^d\), including any holding transition. The metric can be rescaled for any specified positive time. The trigonometric family also has a directed realization in \(d\) coordinates for *some* finite jump cap by [the spectral lattice construction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md). We do not assert that this upper construction meets the small caps below.

Measure distance in separation units. All nontrivial successors lie at radii in \([1,A]\). If \(A\le\sqrt2\), any two of their unit directions have inner product at most
\[
 s=1-\frac{1}{2A^2}.
\]
Indeed the cosine bound \((r^2+q^2-1)/(2rq)\) is increasing in either radius in that range. To exclude \(n<d\), we may pad the proposed placement to dimension \(n=d-1\).

**Dimension four.** For \(A\le\sqrt{10}/3\) take \(s=11/20\). On the two-sphere use
\[
 f(z)=(20z-11)(5z+1)^2(6z+5)^2 .
\]
The coefficients in the Legendre basis \(P_j(1)=1\), in increasing order, are
\[
           2628,\quad 53622/7,\quad10486,\quad9904,\quad6240,\quad16000/7.
\]
Each zonal matrix \(P_j(u_i\cdot u_k)\) is positive semidefinite by the spherical-harmonic addition formula. For \(N\) directions the sum of \(f\) over ordered pairs is therefore at least \(2628 N^2\), and is at most \(N f(1)\) by nonpositivity off the diagonal. Thus \(N\le1089/73<15\). Even with holding there are at most 15 successors, contradicting the required 16.

**Every dimension.** For \(A\le5/\sqrt{24}\) take \(s=13/25\). A line has at most two nontrivial successors. In the plane the angular distance is greater than \(2\pi/7\), allowing at most six. These bounds handle \(n=1,2\).

For \(n\ge3\) put \(k=\lfloor 3n/2\rfloor+1\) and use
\[
                f(z)=(z-s)((1+z)/2)^k .
\]
Its coefficients in the normalized zonal harmonic basis are nonnegative. Here are details. The coefficients \(a_{j,l}\) of \(((1+z)/2)^j\) vanish for \(l>j\) and are positive otherwise. By the Rodrigues formula with weight \((1-z^2)^{(n-3)/2}\), integrate by parts \(l\) times. Up to a positive factor depending only on \(n,l\) the answer is
\[
 a_{j,l}\ \propto\
 \frac{j!}{(j-l)!}\,\frac{\Gamma(j+(n-1)/2)}{\Gamma(j+l+n-1)}.
\]
The ratio \(a_{k+1,l}/a_{k,l}\) is minimized at \(l=0\) because \((k+1-l)(k+l+n-1)\) decreases with \(l\). Since \(f=2((1+z)/2)^{k+1}-(1+s)((1+z)/2)^k\), its constant coefficient is
\[
                 \left(\frac{k}{k+n-1}-s\right)
                 \frac{((n-1)/2)_k}{(n-1)_k}>0 .
\]
The last ratio of rising factorials is the integral of the \(k\)-th power against uniform spherical probability, by the beta integral. The same sum over ordered pairs as above gives
\[
             N\le B_n=
        \frac{12(k+n-1)}{12k-13(n-1)}
        \frac{(n-1)_k}{((n-1)/2)_k}<2^{n+1}-1 .
 \tag{T10}
\]
For clarity \(B_3=252/17,\ B_4=65536/2145,\ B_5=60\). For \(n\ge4\), \(B_{n+2}/B_n<4\). To check it, write \(R(n,k)=12(k+n-1)/(12k-13(n-1))\). The ratio is
\[
 \frac{R(n+2,k+3)}{R(n,k)}
 \frac{(k+n-1)_5}{(n-1)_2}
 \frac{(n-1)/2}{(k+(n-1)/2)_4}.
\]
Substitute \(n=2z\) or \(2z+1\). After clearing positive denominators, positivity of four minus this ratio is respectively positivity of
\[
\begin{split}
 &1942z^6+10681z^5+227z^4-23031z^3-20799z^2-6355z-600,\\
 &4855z^5+31072z^4+33551z^3-22358z^2-42704z-13920 .
\end{split}
\]
All coefficients after writing \(z=2+w\) are positive. This proves (T10) by induction. Adding a possible hold still leaves degree strictly below \(2^d\).

## 4. At long strides, a tail-free obstruction to *all* finite dimensions

There is a different consequence for more general chaotic sources. Define \(\mathcal C_L=\mathcal C((Y_{jL:(j+1)L-1})_j)\) for a stationary finite-alphabet process. For any finite set \(F\) of positive-mass sites, disclose whether \(X_L\in F\). The block version of T1 gives
\[
 \mathcal C_L\le H(X_L\mid X_0)
       \le \log 2+\log|F|+\pi(F^c)\log V(L).
 \tag{T11}
\]
Thus \(\mathcal C_L=o(\log V(L))\) if \(V(L)\to\infty\). In particular every stationary separated bounded-jump realization in any fixed Euclidean dimension satisfies
\[
                         \mathcal C_L=o(\log L).
 \tag{T12}
\]
Bounded \(V\) gives the same conclusion directly. There is no assumption on the rate of exhaustion of \(\pi\). If \(H(\pi)<\infty\), then \(\sup_L\mathcal C_L\le H(\pi)\) even without a jump restriction.

**Theorem T3.** Given any nonnegative \(g(L)=o(L)\), there is a mixing binary law with the following properties.

1. It has a stationary countable realization of uniformly bounded undirected degree with both letter probabilities bounded away from zero.
2. It is also a strictly positive smooth likelihood experiment on a smooth expanding circle map with a mixing, nonatomic invariant probability of full support on its middle-thirds Cantor set.
3. It satisfies \(\mathcal C_L/(g(L)+\log(2+L))\to\infty\). Every countable realization requires infinite stationary site entropy. No uniformly bounded-degree realization can have \(\log V(L)=O(g(L)+\log(2+L))\). In particular no fixed finite-dimensional placement works, at any positive spacing and any finite jump cap.

This separates bounded degree from polynomial placement even when the output itself has full support and constant independent noise. All components use fixed discrete time. This example uses a singular invariant probability for deterministic smooth dynamics. It is not an ordinary heat example.

**The packets.** Set \(b_j=2^j,\ j\ge1\). At a recurrent root hold for a tick with probability \(1/2\), otherwise choose \(j\) with positive probabilities \(p_j\), \(\sum p_j b_j<\infty\). Generate an independent fair binary string of length \(b_j\), wait \(b_j\) zero ticks, then emit its bits in reverse order. Use zero for all auxiliary ticks. Apply an independent binary flip of probability \(\epsilon\in(0,1/2)\) at every tick.

Here is a precise bounded-degree implementation. From the root, if not holding, enter position 1 on a countable outgoing ray. At position \(j\), take the \(j\)-th branch with probability \(p_j/\sum_{\ell\ge j}p_\ell\), otherwise advance. A branch contains the nonempty prefixes of a depth-\(b_j\) complete binary tree. Choose each next bit uniformly on entry to the corresponding child, starting with a fair choice of the depth-one vertex when leaving the ray. Color each vertex by its last bit. At each leaf use a private path of \(b_j\) zero vertices leading to the same leaf of a separate returning tree. Follow parent edges there, with the same last-bit colors. From depth one enter position \(j\) of a returning ray that counts down to the root. The two trees have no empty vertex. Nonzero branch vertices and the rays have uniformly bounded in-degree and out-degree. A cycle between successive visits to the root has length \(1\) or \(1+2j+3b_j\), of finite mean \(\mu\). Normalized occupation during one cycle gives a stationary probability. Every vertex communicates with the root and the hold makes the chain aperiodic.

For completeness the stationary path law is mixing. The independent product of two copies of the chain is irreducible by the root hold, and is stationary under the product probability. Its root pair is recurrent by stationary recurrence of a positive-mass event, hence reached almost surely from every pair by irreducibility. Couple two starts independently until they meet there and identically afterwards. Coupling one start against the stationary mixture gives convergence in variation to stationarity, hence mixing of finite path windows by conditioning on their boundary sites. Independent flips preserve mixing. All other branch timing and site data are independent of the fair bits, in the sense that conditioning on the cycle lengths and starting times leaves the independent strings fair. At a stationary origin length bias depends only on timing, so this property still holds.

**The lower bound.** In \(m\) consecutive blocks of length \(L\), retain the three consecutive runs of every *complete* packet with \(b_j\ge L\). Give the first and last runs roles \(1,2\), and all other ticks role \(0\), including the intervening waits. Let \(D\) denote this mask. Each block meets at most two nonzero runs, since every such run has length at least \(L\). Encoding the roles and endpoints within each block gives
\[
                          H(D)\le C m\log(2+L).
 \tag{T13}
\]
The mask specifies all retained bit pairs, by matching the two runs of each packet in reverse order. The two copies of a bit lie in distinct blocks because of the wait.

Partition the \(m\) blocks arbitrarily into two groups \(A,B\). For every product decomposition with latent variable \(Z\), \(Y_A,Y_B\) are independent given \(Z\). Hence
\[
 I(Y_{1:mL};Z)\ge I(Y_A;Y_B)
     \ge I(Y_A;Y_B\mid D)-H(D).
 \tag{T14}
\]
At fixed \(D\) select on each side the retained copies whose partners lie on the other side. They are independent pairs of noisy fair bits, each pair having mutual information
\[
          \gamma=\log 2-H_{\rm bin}(2\epsilon(1-\epsilon))>0 .
\]
Data processing gives at least \(\gamma\) times their number in the conditional information. Average (T14) over independent fair assignments of the blocks to the two groups, splitting each retained pair with probability \(1/2\). This bound holds for the minimum defining the block rate. Each type-\(j\) packet starts with stationary intensity \(p_j/(2\mu)\). For fixed \(j\), the lost packets at the two ends cost a bounded number of starts as \(m\to\infty\). First retain any finite list of types, then increase it. Dividing by \(m\) and taking limits yields
\[
           \mathcal C_L\ge
       \frac{\gamma L}{4\mu}\sum_{j:\ 2^j\ge L}p_j2^j
                           -C\log(2+L).
 \tag{T15}
\]
The conditioning cost involves the occurrence mask of the long packets only. Including the short-packet schedule could cost order \(mL\).

For example \(p_j\propto2^{-j}j^{-2}\) gives \(\mathcal C_L\gtrsim L/\log L\). For the general assertion set
\[
 a_j=\frac1j+
 \sqrt{\sup_{L\ge2^{j-1}}\frac{g(L)+\log(2+L)}L},
 \qquad p_j\propto 2^{-j}(a_j-a_{j+1}).
\]
These probabilities are positive with finite mean packet length. The weighted tail in (T15) for \(2^{j-1}<L\le2^j\) is proportional to \(a_j\). This proves the claimed divergence and the placement conclusions by (T11).

**Smooth deterministic realization.** Denote the stationary colors before flips by \(B_i\). Push their one-sided law to the unit circle under
\[
                      x=\frac14+\sum_{i\ge0}B_i3^{-i-1}.
\]
For the smooth expanding map \(T(x)=3x-1/2\bmod 1\), this is invariant and mixing, since \(3x-1/2\) equals the shifted code plus \(B_0\). Its probability is nonatomic because an infinite future contains infinitely many fresh fair strings. Its support is the affine middle-thirds Cantor set in \([1/4,3/4]\) because every finite binary word has positive probability inside a sufficiently long first run. A smooth plateau equal to \(\epsilon\) on \([1/4,5/12]\) and \(1-\epsilon\) on \([7/12,3/4]\), taking values between those two constants, gives exactly the noisy bit. The invariant measure has positive metric entropy, since even given the timing the first runs contribute independent fair bits of positive stationary density. Its support carries the full two-symbol shift.

## 5. The opposite extreme for analytic full-rank probes

The deterministic dynamics in T3 suggest asking whether chaos on a smooth volume source also forces a large placement. There is a sharp counterexample. We first give a finite-state criterion solely in terms of words.

Call a stationary finite-alphabet law **independently refreshed** if it can be obtained from some stationary law on the same alphabet by independently replacing a letter by a uniform letter with a fixed probability \(\eta\in(0,1)\) at each tick. This is an intrinsic condition. For a trial \(\eta\), invert the finite matrix \((1-\eta)I+\eta{\bf1}{\bf1}^\top/q\) at every position, where \(q\) is the alphabet size, and test nonnegativity of all resulting words. Consistency and stationarity are preserved. A common positive lower bound on site or continuum letter probabilities implies this property by subtracting a small constant and renormalizing.

Call the law **finitely dependent** if for some \(b\ge1\) and all finite \(u,v\),
\[
              \sum_{|w|=b}p(uwv)=p(u)p(v).
 \tag{T16}
\]
Arbitrary longer gaps and independence of the corresponding half histories follow by marginalization. Its Hankel matrix is \((p(uv))_{u,v}\), including the empty word.

**Theorem T4.** Within finitely dependent stationary finite-alphabet laws, a finite-state stationary Markov realization with strictly positive site likelihoods exists if and only if the law is independently refreshed and has finite Hankel rank. The realizing transition may also be taken strictly positive.

Necessity follows from factoring at the hidden site and using the minimum of the finitely many likelihoods. We give the converse because a finite linear rank by itself does not provide a positive realization.

Use half the available refresh via a channel \(R\) with strictly positive entries, leaving a strictly positive refresh \(S\) for the end. For example choose both replacement probabilities \(1-\sqrt{1-\eta}\). The underlying unrefreshed law \(p\) has finite Hankel rank and satisfies (T16), since taking linear combinations in the two visible halves preserves these facts and the inverse channels preserve the blank.

Represent a prefix \(u\) by the vector \(v_u=(p(uz))_z\) indexed by all suffixes \(z\). The resulting vector space \(E=\operatorname{span}\{v_u\}\) is finite dimensional. Write \(c=v_\varnothing\), \(e(v)=v(\varnothing)\), and \(L_i v_u=v_{ui}\). These maps are well defined by restriction to suffixes beginning with \(i\). The blank \(L=\sum_i L_i\) satisfies
\[
                   Lc=c,\qquad eL=e,\qquad L^b=c e
 \tag{T17}
\]
by stationarity and (T16). On the affine hyperplane \(e=1\), let \(B\) be the closed convex hull of \(v_u/p(u)\) for positive \(p(u)\). This set is compact. Indeed finitely many suffix coordinates separate \(E\) and all are bounded by one on the normalized vectors. It spans the hyperplane. Its cone is invariant under all \(L_i\), and \(c\) is an interior point of \(B\) relative to the hyperplane. A supporting affine functional vanishing at \(c\) would vanish on every normalized prefix by \(c=\sum_{|u|=j} v_u\) for each \(j\), so would be identically zero.

Put \(T_i=\sum_j R_{ji}L_j\), and let \(\alpha>0\) be a lower bound on the entries of \(R\). On \(B\), \(eT_i\ge\alpha\). Normalize by \(F_i(v)=T_i v/eT_i v\). The maps preserve \(B\), and each composition of \(b\) of them sends \(B\) to a compact subset of its interior. Indeed the unnormalized product dominates \(\alpha^b L^b=\alpha^b c e\) in the order of the invariant cone by expansion into nonnegative terms. Its mass is at most one. After normalization at least \(\alpha^b\) of the weight is at the interior point \(c\).

Here are details ensuring strictly positive finite probabilities. Take a full-dimensional polytope \(P_0\subset B\) whose interior contains \(c\) and all these \(b\)-step images. Such a polytope exists by covering the compact union by interiors of finitely many small simplices in \(B\) and using their convex hull. For \(j=1,\ldots,b-1\) take a polytope \(P_j\) containing \(\bigcup_i F_i(P_{j-1})\) in its interior and arbitrarily close to the convex hull of that union. For instance add to the hull a small full-dimensional cube centered at zero in the translation space. Normalized positive linear maps preserve convex hulls as sets whenever the denominators are positive, by rescaling convex coefficients. Thus these hulls are polytopes. For zero enlargement every intermediate image lies in \(B\) and all last images lie in the interior of \(P_0\). By compactness and continuity, with sufficiently small positive enlargements all denominators stay positive and \(\bigcup_i F_i(P_{b-1})\subset\operatorname{int}P_0\). This also covers \(b=1\) without intermediate polytopes. The convex hull \(P\) of the \(P_j\) now has \(F_i(P)\subset\operatorname{int}P\) for all \(i\). Dimension zero is immediate.

At each vertex \(v_a\) of \(P\) write
\[
                 T_i v_a=\sum_c Q_i(a,c)v_c,\qquad Q_i(a,c)>0.
\]
This is possible since an interior point is a convex combination assigning positive weight to every vertex. The row sums over letters and vertices equal one by \(eL=e\). For the positive stochastic matrix \(Q=\sum_i Q_i\) choose its stationary row \(\pi\). The barycenter \(\sum_a\pi_a v_a\) is fixed by \(L\), hence equals \(c\) by (T17). Thus the stationary edge-letter laws are exactly the first refreshed words.

To obtain site emissions, set \(r_i(a)=\sum_c Q_i(a,c)\), use stationary masses \(\pi_a r_i(a)\) at \((a,i)\), and move to \((c,j)\) with probability \(Q_i(a,c)r_j(c)/r_i(a)\). Emit using row \(i\) of the reserved channel \(S\). This gives the requested words, with both positivity statements.

## 6. A chaotic torus and its heat perturbation fit on a line

Let \(A\) be a nonsingular integral matrix, hyperbolic in the sense that it has no eigenvalue of modulus one. Use the stationary uniform torus process
\[
                  x_{j+1}=A x_j+b+\xi_{j+1}\pmod{2\pi},
 \tag{T18}
\]
where the increments are iid with any common law, including zero or the ordinary heat law at any positive time. Observe with any finite strictly positive trigonometric probability tuple.

**Theorem T5.** Every such stationary word law has an exact finite-state realization with strictly positive site likelihoods and transition. In particular an injective analytic measurement of full gradient rank \(d\) is compatible with minimum positive placement dimension one in every \(d\). The map \(A\) may be invertible over the integers. With positive heat noise in this case the continuum transition is itself injective with dense range and has a strictly positive analytic kernel.

**Proof.** Write \(B=A^\top\) and \(e_k(x)=e^{i k\cdot x}\). The Markov operator \(K\) maps \(e_k\) to a scalar times \(e_{Bk}\). Its stationary adjoint maps \(e_k\) to zero unless \(B^{-1}k\) is integral, and otherwise to a scalar times \(e_{B^{-1}k}\). All scalar multipliers have modulus at most one. The finite Fourier support of the letters is \(D\), enlarged by zero. At a cut just before the suffix begins, the prefix density with respect to uniform measure has frequencies among
\[
       p=\sum_{j=1}^{a}B^{-j}k_j\in\mathbb Z^d,\qquad k_j\in D,
\]
by multiplying the successive letters and applying \(K^*\) after each. The suffix column has frequencies among
\[
       q=\sum_{j=0}^{c-1}B^j l_j,\qquad l_j\in D.
\]
The projection of \(p\) on the unstable subspace is uniformly bounded by a geometric sum, and so is the stable projection of \(q\). This uses exponential contraction on the appropriate invariant subspace and does not require diagonalizability. A pairing requires \(p+q=0\). Both components of a contributing frequency are thus bounded, so only a fixed finite set of integer points can occur. Factoring through their Fourier coefficients proves finite Hankel rank.

For a blank of \(g\) ticks the matching condition is \(p+B^g q=0\). The unstable component of \(q\) is now \(O(\lambda^g)\) for a fixed \(\lambda<1\), while its stable component is still bounded. No nonzero integer vector is entirely stable, since its iterated images would be nonzero integer vectors tending to zero. Among a fixed finite set, only \(q=0\) is therefore possible for all sufficiently large \(g\). The constant Fourier coefficients give (T16). Compactness and strict positivity give a refresh. Apply T4. For an integer automorphism followed by ordinary heat, \(K\) is unitary composition after the heat multiplier on functions, proving the additional operator properties. \(\square\)

For a non-iid example choose a finite alphabet spanning both quadratures of each coordinate and of \(e_{B k}\) for one nonzero coordinate frequency \(k\). Opposite signed perturbations of equal constant probabilities give such an alphabet with a common positive floor. Its gradients have rank \(d\), it separates points, and the two-tick pairing of \(e_{-Bk}\) with \(e_k\) is nonzero for ordinary heat noise. One hidden site would give an iid law. Every finite model fits on a line at any prescribed spacing with some finite cap. This proves an exact \(d\)-to-one dimension drop with nontrivial temporal dependence. It uses directed continuum dynamics. The proof does not apply to a self-adjoint heat step.

At zero noise the torus map preserves uniform volume and is mixing. For trigonometric polynomials the same frequency argument kills every sufficiently long-gap correlation after centering, and density in \(L^2\) gives mixing. For an expanding integer multiplication by \(a\ge2\) in each coordinate the equal-grid digit partition has independent successive digits and entropy \(d\log a\). Thus chaos of the underlying system does not force infinite hidden memory for a fixed analytic alphabet.

## 7. One finite placement for all forward powers, shifts and noise laws

**Theorem T6.** Fix \(A\) as in T5 and a strictly positive finite trigonometric likelihood tuple \(f_i\). At each transition choose *arbitrarily* an integer \(k\ge1\) and a probability \(\nu\) on the torus, and use the continuum step
\[
                         x\longmapsto A^k x+\xi,\qquad \xi\sim\nu .
 \tag{T19}
\]
The increments are fresh at the chosen transitions. Every mixed stationary word for this entire family is reproduced by one finite site set, one strictly positive likelihood tuple and one common stationary probability. The step matrices are strictly positive and can be chosen Borel in \((k,\nu)\). The family includes deterministic shifts, every positive heat perturbation and a continuum of choices. This assertion concerns controlled words, without imposing multiplication identities on the hidden steps.

**Finite frequencies at cuts.** In T5, inserting \(k-1\) blanks at every longer power merely adds zeros to the lists of frequency shifts. The bounds on stable and unstable projections are uniform. In the Fourier expansion of any contributing word, every frequency immediately after a controlled transition belongs to a fixed finite set \(F\). This follows by cutting there, since integrating the initial uniform point requires zero total frequency. Equivalently one can trace the frequency from the right using the deterministic substitutions \(p\mapsto B^k p\) and the finite measured shifts. These restrictions depend only on the frequencies and \(A\), even if a scalar multiplier happens to vanish. Include the negatives and zero in \(F\).

**One reference alphabet for all translates.** There is a finite strictly positive trigonometric tuple \(h_a(y)\) such that for every torus point \(g\) we have
\[
             f_i(y+g)=\sum_a h_a(y) r_i(a,g),
             \qquad r_i(a,g)>0,\qquad\sum_i r_i(a,g)=1.
 \tag{T20}
\]
Indeed take \(G\) to be the product in the \(d\) coordinates of \((1-1/r)F_r+1/r\) from (T3). Its Fourier coefficients tend to one at every fixed frequency as \(r\to\infty\). Put \(h_a(y)=G(y-u_a)/(2r+1)^d\) on the product grid of mesh \(2\pi/(2r+1)\). With \(D\) the common finite frequency set of the \(f_i\), take
\[
                 r_i(a,g)=\sum_{p\in D}
                 \frac{\widehat f_i(p)}{\widehat G(p)}
                            e^{ip\cdot(u_a+g)} .
\]
For large \(r\) these are real, uniformly positive by approximation of \(f_i(u_a+g)\), and sum to one. Discrete Fourier orthogonality proves (T20).

**Transfer of a signed perturbation to a positive chain.** For the deterministic map \(y\mapsto Ay\), T5 supplies an exact finite site model for \(h_a\) with strictly positive transition \(P\), stationary row \(\pi\) and likelihoods \(\ell_a\). For fixed small \(\epsilon>0\) all the matrices
\[
              \widetilde P_k=\frac{P^k-\epsilon\,{\bf1}\pi}{1-\epsilon}
 \tag{T21}
\]
are strictly positive stochastic with stationary row \(\pi\), since every entry of every positive power is at least the minimum entry of \(P\). They realize exactly the words of \(h_a\) for the signed continuum steps
\[
             \widetilde U_k=\frac{U_A^k-\epsilon\Pi}{1-\epsilon},
             \qquad U_A v(y)=v(Ay),
\]
where \(\Pi\) integrates against uniform probability and returns a constant. Expand the products. At every reset the word factors into independent segments on both sides. Each segment agrees by the original realization with blank ticks. By linearity the agreement also holds for all externally prescribed sequence-dependent choices of the translates (T20), using the corresponding postprocessing at each tick.

**A common finite phase.** Choose a product grid \(G_0\) of order \(N\) in each circle, with \(N\) large and coprime to \(\det A\). For each \(\nu\) choose a strictly positive probability \(\zeta_\nu\) on \(G_0\) with
\[
           \int e^{ip\cdot z}\,d\zeta_\nu(z)
              =(1-\epsilon)\int e^{ip\cdot z}\,d\nu(z)
                  \quad(0\ne p\in F).
 \tag{T22}
\]
To verify the simultaneous choice, form the real vector of sines and cosines at one representative from each nonzero opposite pair in \(F\). Its compact convex hull \(C\) has zero in its interior, since a nonzero supporting trigonometric polynomial of one sign and zero mean is impossible. The finite grid hulls converge in Hausdorff distance to \(C\) as the mesh shrinks. Hence they contain \((1-\epsilon)C\) in their interiors, by the support-function inequalities and the positive inradius at zero. For a Borel choice reserve a sufficiently small common uniform mass at every grid point, leaving the adjusted targets inside the hull. Use the first simplex containing the adjusted target from a finite list of affinely independent grid subsets and take barycentric weights there. Zero-frequency equality is automatic. If \(F=\{0\}\), use the uniform distribution.

Place the product of the finite reference model and this grid in a line. Under control \((k,\nu)\), evolve the reference according to (T21) and, independently, the grid coordinate by \(g\mapsto A^k g+z\) with \(z\sim\zeta_\nu\). The joint stationary probability is \(\pi\) times uniform grid probability because \(A\) permutes the grid. At site \((v,g)\) emit \(i\) with probability \(\sum_a\ell_a(v)r_i(a,g)\).

Condition on the grid path and use the signed identity following (T21). In the resulting expression with continuum variable \(y\), all likelihoods are \(f_i(y+g)\). On \(e_p(y+g)\) with \(p\ne0\) the product transition acts by
\[
           e_p(y+g)\longmapsto
           \frac{\int e^{ip\cdot z}\,d\zeta_\nu(z)}{1-\epsilon}
                              e_{B^k p}(y+g),
\]
and it preserves the constant. By (T22) this is precisely the desired multiplier on all contributing frequencies. The initial \(y+g\) is uniform. This proves the full controlled claim. The hidden law uses only positive probabilities and no signed initial states.

## 8. Reversing the controls changes the answer even with fixed positive heat noise

Take an invertible hyperbolic integer matrix \(A\) on the torus, write \(B=A^\top\) and let the positive trigonometric alphabet span \(1,e_\ell,e_{-\ell}\) for a nonzero integer frequency \(\ell\). Further quadratures can make it injective and full rank. The adjoint is always the stationary adjoint for uniform volume. Choosing the adjoint as a *continuum control* does not prescribe any relation between two proposed microscopic matrices.

**Theorem T7.** At fixed positive heat width \(t\), let
\[
                  K_j=U_A^j H_t,\qquad j=1,2,\ldots ,
\]
where \(H_t e_p=e^{-t|p|^2}e_p\). All schedules of the \(K_j\) alone have one common finite positive model. All schedules of their adjoints alone have another. The combined schedules have **no stationary countable model at all**, even allowing arbitrary jumps and independent choices of microscopic forward and backward controls. Only two transitions per test are required.

Indeed the first assertion follows from T6 and the second by stationary reversal of its finite model. For the joint assertion the common word table would give
\[
 \left\langle e_\ell,K_i^* K_j e_\ell\right\rangle
                       =e^{-2t|\ell|^2}\delta_{ij}.
 \tag{T23}
\]
The intermediate letter is blank. The distinctness of \(B^j\ell\) follows from hyperbolicity. In a proposed model with hidden frequency mark \(u\), the left side is \(\langle Q_i^* u,P_j u\rangle_\pi\), where \(Q_i,P_j\) correspond to the two available controls. The \(P_j u\) have uniformly bounded sup norm and hence lie in a relatively compact subset of \(L^2(\pi)\). Truncating the countable sites to any sufficiently large finite set proves this directly. Yet (T23) separates every two of these vectors by at least \(e^{-2t|\ell|^2}/\|u\|_2\), by contractivity of \(Q_i^*\). This is impossible.

The steps \(K_j\) each mean one controlled transition, with the same noise after \(j\) deterministic iterates. They are not the powers of \(K_1\). Their kernels are strictly positive analytic with a common positive minimum. Even the identity \(K_j^*K_j=H_{2t}\) is independent of \(j\).

**Two fixed controls with a stable perturbation.** There is also a two-control version when full heat smoothing is not required. Use \(K=U_A C_\nu\) where \(C_\nu\) adds an independent displacement of law \(\nu\). Write \(\phi(p)=\int e^{ip\cdot z}\,d\nu(z)\). If
\[
                \inf_{m\ge1}\left|\prod_{a=0}^{m-1}
                                  \phi(B^a\ell)\right|>0 ,
 \tag{T24}
\]
then the combined words for \(K,K^*\) have no countable model. Each separately still has a finite model. Substitute the actual powers \(K^j\) in (T23). The diagonal now consists of the squared products in (T24), which suffice for the separation argument. This includes a nontrivial stochastic perturbation. Choose a nonzero stable vector \(v\) of \(A\) and use displacements \(\pm\epsilon v\) with equal probabilities. Then \(\phi(B^a\ell)=\cos(\epsilon\ell\cdot A^a v)\). The arguments decay geometrically, so choosing \(\epsilon>0\) small makes all factors positive with summable deficits. This perturbation need not have a density on the torus.

If the products are merely nonzero at every finite \(m\), the diagonal still rules out every finite model. For comparison a trigonometric probability density for \(\nu\) gives an exact common finite-state model for \(K,K^*\). Use a sufficiently fine uniform torus grid and the two transition kernels sampled on it with uniform quadrature weights. Row and column sums are one by finite Fourier exactness. At every variable in a path integral only an incoming kernel, one likelihood and an outgoing kernel occur, with a fixed finite list of possible frequencies independently of path length. The same grid therefore integrates every path exactly, and the two sampled matrices are stationary adjoints. Positive trigonometric approximations of a fixed heat kernel converge uniformly, for example by truncating its absolutely summable Fourier series far enough to preserve the positive minimum. Thus the finite-model property on these two fixed controls can be lost in a uniform limit even among smooth strictly positive kernels.

## 9. Two fixed heat-smoothed controls require exponentially many jump addresses under either of two hypotheses

For this section take \(A=B\) symmetric, with a cat block
\[
                          \begin{pmatrix}2&1\\1&1\end{pmatrix}
\]
and choose \(\ell\) the first vector in that block. In dimension four take two copies. Fix \(K=U_A H_t\) and \(K^*=H_t U_{A^{-1}}\) with the same positive \(t\) throughout. The two controls are fixed independently of word length.

**Theorem T8.** In any common stationary countable realization let \(V(L)\) bound the size of undirected \(L\)-jump balls in the union of both supports. If the microscopic steps are stationary adjoints, \(V(6m)\ge 2^m\) for every \(m\), with no tail assumption. If the steps are arbitrary and the stationary mass satisfies
\[
      \log N_\pi(e^{-u})=o(u),\qquad
      N_\pi(\eta)=\min\{|F|:\pi(F^c)\le\eta\},
 \tag{T25}
\]
then \(V(8m)\ge2^m\) for every \(m\). In either version no fixed finite-dimensional separated placement with bounded jumps is possible. Without either hypothesis the finite-model exclusion of §8 still applies, but this proof does not give the exponential jump bound.

**An exponential list of exact selectors.** Use
\[
   p_u=\sum_{j=1}^m B^j u_j\ell,\qquad u\in\{0,1\}^m.
\]
Projection on the expanding eigenvector gives distinct values because the expanding eigenvalue exceeds 2 and its component on \(\ell\) is nonzero. A word operator \(W_u\) acts on \(e_v\) by a positive scalar times \(e_{v+p_u}\). In order of action on a function, apply \(m\) copies of \(K^*\), then multiply by \(e_{u_j\ell}\) and apply \(K\) for each \(j=m,\ldots,1\). Normalize by the coefficient at \(v=0\). Thus \(W_u1=e_{p_u}\), and its formal adjoint shifts by \(-p_u\). All these lists start and end with transitions and use only the measured letters through finite complex linear combinations.

For each difference \(a=p_u-p_w\) fix digits \(a_j\in\{-1,0,1\}\) with \(a=\sum_j B^j a_j\ell\). Construct a diagonal loop on \(e_v\). Ascend by \(K\) at each level \(j=1,\ldots,m\), inserting at frequency \(B^j v\) the operator
\[
                   M_{e_{a_j\ell}}\, K^* K\, M_{e_{-a_j\ell}} .
\]
After the last insertion apply \(m\) descending \(K^*\)'s. Every neighboring pair of marked ticks has a positive gap. The inserted multiplier is \(e^{-2t|B^jv-a_j\ell|^2}\). After normalization at \(v=0\) the whole loop has multiplier \(R(v)e^{4t v\cdot a}\), where \(R(v)>0\) is independent of \(a\), \(R(0)=1\). Here symmetry of \(B\) identifies the resulting linear form with the chosen difference.

On the finite difference set the matrix \(e^{4t v\cdot a}\) is strictly positive definite. Expanding the exponential, a zero quadratic form would kill all tensor powers, hence all polynomials on the finite set, including the individual point indicators. A linear combination \(L\) of the loops therefore has multiplier \({\bf1}_{v=0}\) on the difference set. With \(T_u=L W_u^*\) this gives
\[
                   T_u W_w1=\delta_{uw}\,1,\qquad
                   |T_u|=6m,\quad |W_w|=2m ,
 \tag{T26}
\]
where length counts transitions. There is no bound on coefficient costs as a function of \(m\) in this statement.

**Passing the cuts.** With actual microscopic reversal, the squared distance from the two sides of (T26) is a measured word combination, by reversal exchanging the controls and conjugating the letters. Each list begins and ends with a transition, including at the adjoint join. Thus (T26) holds at every positive-mass hidden site. At a fixed starting site the matrix of these values factors through at most \(V(6m)\) sites at the join, proving the first claim.

Under (T25) use the alternating cuts of [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) with \(m\) fixed. Concatenate \(k\) pairs \(T_{u_j}W_{w_j}\), swapping the row and column labels for even \(j\). There is no need for an extra gap between pairs because of the end transitions. By (T26) the stationary matrix is the identity of size \(2^{mk}\). Retain only paths whose first internal cut belongs to a finite set \(F\). For each tuple of internal cuts the contribution has rank one because the segments alternately depend on row labels alone or column labels alone. Consecutive cuts are \(8m\) transitions apart. The truncated matrix therefore has rank at most \(|F|V(8m)^{k-1}\). The omitted norm is at most \(C_m^k\pi(F^c)\) for a finite constant at fixed \(m\), by expanding the lists, using the common bounded mark norms and stationarity at the first cut, and absorbing the matrix size. Choose \(\pi(F^c)\le (2C_m)^{-k}\) with \(|F|=e^{o(k)}\). The truncated matrix is invertible. Taking \(k\)-th roots proves the second claim.

T5–T8 distinguish three questions that singular values alone cannot separate. The forward heat-smoothed cat map has exactly the ordinary heat singular data on the input side and admits finite stationary placement. Allowing reversal as a second control requires infinite hidden cardinality and, with either hypothesis of T8, at least exponential jump growth. Allowing all forward deterministic powers each with a fresh *fixed* amount of heat has a single finite model, while adjoining their adjoints rules out every countable model.

## 10. The matching bounded-degree construction with actual microscopic reversal

**Theorem T9.** For every integer torus automorphism \(A\), every \(t>0\) and every finite strictly positive trigonometric alphabet, the pair
\[
                       K=U_A H_t,\qquad K^*=H_t U_{A^{-1}}
\]
admits one exact countable site model whose two steps are stationary adjoints. Its graph has uniformly bounded degree and its stationary law satisfies the stronger bound \(\log N_\pi(e^{-u})=O(\sqrt u)\). Consequently for the cat example of T8 the required jump growth in either class there is exactly exponential in the sense that \(\log V(L)\asymp L\) is attained and a linear lower bound holds for every model.

The construction uses the local triple correction of [Theorem S, §§4–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md). Two changes matter. Overlap of nearby profiles is needed along multiplication edges only. A dynamical edge can carry a profile to a completely different one. To realize these transfers at bounded degree even when the dynamical graph grows exponentially, we group a countable base by suffixes and assign heads by prefix codes. No Euclidean placement of these strings is claimed.

### 10.1. Frequencies and short profiles

Work in the real orthonormal sine and cosine basis \(1,\phi_i\), \(i\in I\), taking one representative of each opposite nonzero frequency pair, with frequency norm \(r_i\). Then
\[
          K\phi_i=c_i\phi_{\tau(i)},\qquad
          |c_i|=e^{-t r_i^2}
\]
for a permutation \(\tau\) of \(I\), with possible signs in \(c_i\). Put the finitely many nonconstant basis indices occurring in the alphabet into \(O\), and include the coordinate quadratures. Write \(T_{pij}=\int\phi_p\phi_i\phi_j\). The multiplication graph joins distinct indices whenever \(T_{pij}\ne0\) for some \(p\in O\), including the constant as an index for graph purposes. Its degree is uniformly bounded and its radius-\(l\) balls have uniformly polynomial size, since the frequencies change by one of finitely many shifts up to sign. The enlarged graph also joins \(i\) to \(\tau(i)\). Its degree is still uniformly bounded.

For a large threshold \(R\) take the finite core \(E\) of frequencies of norm at most \(R\), including zero and all measured indices. Let \(h(i)\) be distance to \(E\) in the enlarged graph. Include all signed unit-coordinate shifts, with both quadrature choices, as additional edges in the multiplication graph. Thus \(h(i)\le C r_i\). Each height \(j\) contains at most \(|E|D^j\) indices for a fixed \(D>1\), and \(|E|=O((1+R)^d)\).

Use types \(o,\dagger\) and one moving type \(i\) per index outside \(E\). Give them probabilities
\[
 p_o=1/2,\quad p_i=\delta^{h(i)^2}/|E|\quad(i\notin E),\quad
 p_\dagger=1/2-\sum_{i\notin E}p_i
\]
where \(\delta\) is small enough that \(p_\dagger>1/4\) uniformly in \(R\). Write \(w_*=(\sqrt{p_u})_u\) and \(e_o\) for the head unit vector. For every prescribed \(\chi>0\) construct nonnegative unit profiles \(w_i\) of the following form, with parameters independent of \(R\).

* At heights zero and one take \(w_*\). Between heights 1 and \(T+1\) move along the shorter unit-circle arc in \(\operatorname{span}(w_*,e_o)\) to \(e_o\) in equal steps. Keep \(e_o\) at height \(T+2\).
* For \(h(i)\ge T+2\), set \(w_i=\cos\theta_i\,e_o+\sin\theta_i\,\xi_i\), where \(\theta_i=(\pi/2)\min(1,(h(i)-T-2)/T)\). The vector \(\xi_i\) is the normalization of \(e^{-\eta d_M(i,u)}{\bf1}_{d_M(i,u)\le L}\) on moving types, with \(d_M\) multiplication distance and \(T>L+2\).

For adjacent indices in the multiplication graph the complete exponential profiles have coordinate ratios in \([e^{-\eta},e^\eta]\) on their common component. The squared tails beyond \(L\) are bounded by \(\sum_{l>L} C(1+l)^d e^{-2\eta l}\). At the heights using \(\xi_i\) the retained ball avoids the core and contains \(i\). First choosing \(\eta\) small, then \(L\) large and finally \(T\) large makes neighboring profiles as close as desired. In particular we arrange
\[
           1\le\omega_{ij}=\langle w_i,w_j\rangle^{-1}
                  \le1+\chi\qquad(T_{pij}\ne0,\ p\in O).
 \tag{T27}
\]
The overlap is one when either index is measured. No overlap estimate on \(i,\tau(i)\) is needed.

### 10.2. A countable base with exact local averages

Fix an integer \(q>2D\). Let \(X\) be the eventually zero sequences of \(q\)-ary digits, indexed from 1. Use the product probability \(\mu\) in which digit \(j\) is zero with probability \(1-e^{-j}\) and each other digit has probability \(e^{-j}/(q-1)\). It is concentrated on \(X\) by summability and gives each point positive mass. Each prescribed prefix of length \(h\ge1\) has probability at least \(e^{-C_q h^2}\). Choose \(\delta\) above so small that \(\delta e^{C_q}<1/4\) as well.

Use singleton cells at height 0 and partition \(X\) at height \(h\) by agreeing at all digits after \(h\). At each point \(x\) put a head of mass \(\mu(x)/2\). For every moving type \(v\), put one vertex \((v,C)\) of mass \(p_v\mu(C)\) for each height-\(h(v)\) cell \(C\). Assign this vertex to a head inside \(C\) as follows. Split the types of each height among \(|E|\) lists with at most \(D^h\) types of height \(h\) per list. In each list give the type a distinct prefix of length \(h\), with no chosen prefix extending another. This is possible in increasing order of lengths since \(\sum_{h\ge1}(D/q)^h<1\), by counting the excluded descendants at each length. Assign \((v,C)\) to the unique point of \(C\) with this prefix. Each head receives at most \(|E|\) assignments. Each assigned mass there is at most
\[
           p_v e^{C_q h(v)^2}\mu(x)\le \mu(x)/(4|E|).
\]
Put a buffer vertex of type \(\dagger\) at \(x\) with the remaining mass needed to bring the total nonhead mass there to \(\mu(x)/2\). Thus the aggregate type masses are exactly the prescribed \(p_u\), including \(p_\dagger\).

Write \(\rho\) for the resulting probability. The points with \(\sum j{\bf1}_{x_j\ne0}\le u\) have complement of mass \(O(e^{-u/2})\) under \(\mu\) by the exponential moment, and their count is bounded by
\[
           e^{\sqrt u}\prod_{j\ge1}(1+(q-1)e^{-j/\sqrt u})
                                  \le e^{C\sqrt u}\quad(u\ge1).
\]
Taking all vertices at these heads therefore proves the asserted concentration, unchanged by uniformly finite fibers. Let \(E_*\) denote averaging within each head and its assigned vertices including the buffer. For each frequency define the scalar function
\[
                       \alpha_i(z)=w_i(u)/\sqrt{p_u}
\]
on a vertex of type \(u\), including \(\dagger\). It has \(L^2(\rho)\) norm one. At heights \(\le T+2\) it is constant separately on heads and on nonheads. Thus for two such profiles, even at distant frequencies, \(E_*(\alpha_i\alpha_j)=\langle w_i,w_j\rangle\) at every vertex. The two coordinates in this identity represent the head and the total nonhead weight. At heights \(\ge T+2\) the support in the type variable is finite and excludes \(\dagger\). At any given vertex at most \(C|E|\) nonconstant indices have nonzero \(\alpha_i\). Indeed there are at most \(C|E|\) bounded-height indices, and all others require a moving type at multiplication distance at most \(L\).

### 10.3. Local transport between distinct profiles

For every ordered dynamic pair \((a,b)=(\tau(b),b)\) and its reverse use operators \(W_{ab}\) on scalar vertex functions, as follows. Write \(S\) for the common reversible baseline chosen below.

1. If both heights are zero, put \(W_{ab}=S\).
2. Otherwise if both heights are \(\le T+2\), put \(W_{ab}=M_{\alpha_a} E_* M_{\alpha_b}\).
3. In the remaining case both heights are \(\ge T+2\), since they differ by at most one. Put
\[
  (W_{ab}g)(u,C)=
     \alpha_a(u,C)\sum_{v\ne\dagger}\sum_{C'}
              p_v\frac{\mu(C\cap C')}{\mu(C)}\alpha_b(v,C')g(v,C').
\]
Use zero on buffers and the singleton cells for a head. The inner sum runs over the cells of type \(v\). Each row uses finitely many terms, because two meeting cells are nested and the heights of the types in these supports differ by a bounded amount. Indeed moving types lie within \(L\) of the corresponding frequencies, and a head can occur only at bounded frequency height.

These operators have \(W_{ab}^*=W_{ba}\) in \(L^2(\rho)\), since the mass times the conditional cell fraction gives \(p_u\mu(C\cap C')\). They obey
\[
   W_{ab}\alpha_b=\alpha_a,\qquad
   W_{ab}\alpha_j=\langle w_b,w_j\rangle\alpha_a
                 \quad(T_{pbj}\ne0,\ p\in O).
 \tag{T28}
\]
For the first case the incoming profiles are identically one. In the second case an incoming neighbor \(j\) can lie just beyond the two-class profiles only if \(b\) has height \(T+2\). Then \(\alpha_b\) is supported on heads where \(\alpha_j\) is constant, so the head-group average is still exact. In the third case the cell fractions sum to one for each type and the type sum contains the full inner product because \(w_b(\dagger)=0\). These arguments also show the identities are unaffected by setting the input to zero wherever \(\alpha_b=0\).

Here is a baseline with all required positive entries. Make each head group a clique, and join every pair used by a nonzero entry in case 3. Include their reverses, ignoring loops. The resulting degree is at most \(C|E|\). The per-vertex active count gives the bound on the number of dynamic pairs incident to that vertex, and each case-3 profile has bounded support with a bounded number of intersecting cells per type. On each edge use
\[
              S(z,z')=\frac{1}{4M}\min(1,\rho(z')/\rho(z)),
\]
where \(M\ge1\) bounds the degree and \(M\le C|E|\). Fill the remaining row mass on the diagonal. This is stochastic and reversible. For all \(a,b\),
\[
                     0\le W_{ab}\le C|E|^2 e^{C h(b)} S
                           \quad\hbox{entrywise}.
 \tag{T29}
\]
For head-group averaging the profiles are bounded by \(\sqrt2\), and the conditional averaging entry is at most \(\min(1,\rho(z')/\rho(z))\). In case 3 a nonzero entry is at most \(\sqrt{p_v/p_u}\mu(C\cap C')/\mu(C)\), and its reverse is bounded with \(u,v\) and \(C,C'\) exchanged. Dividing by the Metropolis minimum costs at most \(\max(\sqrt{p_v/p_u},\sqrt{p_u/p_v})\) by these two bounds. Two moving heights differ by at most \(2L+1\), and a head can occur with a moving type only at bounded height. Thus their squared heights differ by at most \(C(1+h(b))\), giving (T29). All constants here are independent of the core threshold.

### 10.4. Finite fibers, positivity and exact words

We give the finite-fiber argument to specify the dependence of the choices. At each vertex take just the active indices \(\alpha_i\ne0\), including all the nonconstant core. Choose jointly defined real variables \(A_i\) on a finite probability space there, centered orthonormal and within \(C\epsilon\) of \(\phi_i(y)\) at a common torus node \(y\), so that
\[
                       \mathbb E A_p A_i A_j
                          =\omega_{ij}T_{pij}\qquad(p\in O),
 \tag{T30}
\]
with zero used for zero triples. Choose \(\epsilon>0\) sufficiently small first. For clarity take
\[
 c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
 \kappa=\frac{\epsilon^3(1-c)^{3/2}}{(1+\epsilon^2)^{3/2}}.
\]
Use a finite cubature for all trigonometric products through degree three in the active variables, obtained by convexity from uniform probability. Take independent symmetric signs \(Z,\xi_p\) for \(p\in O\) and \(\sigma_i\) for the other active indices, independent of the node. On measured indices put \(V_p=\xi_p\). On the others put \(V=(I+F)^{1/2}\sigma\), with symmetric matrix
\[
       F_{ij}=\kappa^{-1}
           \sum_{p\in O:\,T_{pij}\ne0}(\omega_{ij}-1)T_{pij}\xi_p .
\]
Choose \(\chi\) in (T27) sufficiently small after \(\epsilon\) so that the maximum absolute row sum is below \(1/2\), possible by bounded multiplication degree. The binomial series bounds the \(V_i\) uniformly by two. Set
\[
 A_i=\frac{(1+\epsilon\sqrt c\,Z)\phi_i(y)
                            +\epsilon\sqrt{1-c}\,V_i}{\sqrt{1+\epsilon^2}}.
\]
Centering and orthogonality follow from \(\mathbb E F=0\) and the independent signs. For triples the pure cubature term has coefficient one by the choice of \(c\), the mixed terms vanish, and the sign term contributes \((\omega_{ij}-1)T_{pij}\) by conditioning on the \(\xi_p\). When either further index is measured this correction vanishes on both sides. The bounded number of active indices after fixing \(R\) bounds the cubature and sign-space cardinalities uniformly over all vertices.

For a function \(G\) on the resulting countable sites write \(G_0(z)\) for its fiber mean and \(G_i(z)\) for its fiber coefficient against \(A_i\), zero when inactive. Give the sites the vertex mass times their fiber probabilities. Define
\[
  P G=S G_0+\sum_{i\in I} c_i A_{\tau(i)} W_{\tau(i),i}G_i,
 \qquad J1=1,\qquad J\phi_i=\alpha_i A_i ,
 \tag{T31}
\]
where missing \(A_i\) are set to zero. Every row sees only finitely many terms. The adjoint has the same form with the reversed dynamic pairs. Both maps preserve constants. The site likelihoods are \(J f\) for the original likelihoods \(f\). They sum to one and are strictly positive for sufficiently small \(\epsilon\), since the measured \(\alpha_p\) equal one, the alphabet is fixed and its minimum is positive.

To verify positivity of the transition let \(c_*>0\) be the minimum of the actual heat-smoothed kernel. Divide an entry on a baseline edge by the baseline probability and the destination fiber weight. In (T31) the constant and the terms with both indices in the core agree with the truncated kernel at the two nodes up to \(C\epsilon\sum_i|c_i|\). All omitted terms of that kernel and all actual remaining terms together cost at most
\[
            C(1+|E|^2)\sum_{i:\,r_i>R/C_B} e^{-t r_i^2+C r_i},
            \qquad C_B=\max(1,\|B\|),
\]
by (T29), since an edge leaving the core has at least one endpoint outside it. First make the \(\epsilon\) error less than \(c_*/4\), then choose the profiles, and finally increase \(R\) until the last display is below \(c_*/4\). Off baseline edges all entries vanish. This proves stochasticity with the stated invariant measure and bounded degree. Finite entropy follows since the fiber cardinalities are uniformly bounded.

The map \(J\) is isometric by fiber orthogonality and scalar normalization. Equations (T28) and (T30) imply on basis vectors
\[
        PJ=JK,\qquad P M_{A_p}J=JK M_{\phi_p}\quad(p\in O).
\]
Indeed the nonconstant coefficient at the incoming frequency \(i\) from \(A_p\alpha_j A_j\) is \(\omega_{ij}T_{pij}\alpha_j\) on its active set, and the transport multiplies by \(\omega_{ij}^{-1}\) and changes the profile to \(\alpha_{\tau(i)}\). The mean coefficient is \({\bf1}_{p=j}\alpha_j={\bf1}_{p=j}\). For constant input use \(A_p=J\phi_p\). Exactly the same proof applies to \(P^*,K^*\). Induction gives every mixed word, using the isometry for the first letter. This completes T9.

## 11. Smooth likelihoods, finite rank and an instability of the finite model

**Theorem T10.** On the hyperbolic torus process (T18) with any fixed increment law and any finite strictly positive \(C^\infty\) likelihood tuple, the following are equivalent.

1. The stationary word table has finite Hankel rank.
2. It has a finite-state realization.
3. It has a finite-state realization with strictly positive transition and strictly positive site likelihoods.

In this case a blank of length at most the Hankel rank suffices for exact independence of past and future.

**Proof.** For every \(g\ge1\) and \(0\ne p\in\mathbb Z^d\), one has
\[
                \max(|p|,|B^g p|)\ge c e^{\alpha g}
 \tag{T32}
\]
for constants \(c,\alpha>0\). Indeed \(B^{\lfloor g/2\rfloor}p\) is a nonzero integer vector. Bound its stable component using \(p\), and its unstable component using \(B^g p\) and the inverse evolution on that subspace. Both bounds carry an exponentially small factor. For smooth \(u,v\), the centered correlation across \(g\) steps is consequently bounded in absolute value by
\[
     \sum_{p\ne0}|\widehat u(B^g p)\widehat v(p)|
                         \le C_{u,v,D}e^{-D g}\qquad(D>0).
\]
To get each rate use rapid Fourier decay on the larger frequency and absolute summability on the other. The multipliers from translations and the noise have modulus at most one. A fixed prefix density and a fixed suffix column are smooth, since the frequency action of \(K\) and \(K^*\) preserves rapid decay at every fixed finite length. Thus this estimate applies to every fixed pair of words separated by blanks.

Now assume finite rank. Use the prefix representation \(E,L,c,e\) of T4 directly for the given law. In finite dimension finitely many prefix vectors form a basis and finitely many suffix evaluations separate \(E\). Hence
\(\|L^g-ce\|\le C_D e^{-Dg}\) for every \(D>0\) by applying the preceding estimate to these finitely many pairs. Since \(Lc=c,\ eL=e\), the left side equals \(\|(L-ce)^g\|\). The operator \(L-ce\) has spectral radius zero and is nilpotent in finite dimension. This proves finite dependence with the asserted gap. The positive floor then gives independent refreshment, so T4 applies. The remaining implications follow by factoring the Hankel matrix through the states. \(\square\)

**A dense change in memory at fixed dynamics.** For the deterministic hyperbolic map or the map followed by ordinary heat, take zero translation and an alphabet with at least two letters. In the space of strictly positive smooth probability tuples, finite models occur densely by trigonometric approximation. Yet a residual set has no finite model. For each \(g\ge1\) require the centered two-time correlation at lag \(g\) of the first likelihood to be nonzero. This is open and dense. Perturb that likelihood and the second in opposite directions by a small real multiple of
\(\cos(p\cdot x)+\cos(B^g p\cdot x)\) for any nonzero \(p\). The correlation is a quadratic in the perturbation with strictly positive quadratic coefficient by the positive Fourier multipliers. The countable intersection precludes finite dependence. Both conclusions persist within any nonempty open set of embeddings or immersions.

There are also explicit real analytic examples arbitrarily close to any strictly positive trigonometric tuple. In the first two letters add and subtract a small multiple of a real analytic function with strictly positive nonconstant Fourier coefficients, for example \(\sum_{p\ne0}e^{-|p|^2}e^{ip\cdot x}\). At each lag the centered correlation polynomial has positive leading coefficient. Avoid the countable union of the finite sets of exceptional amplitudes. Thus the finite-state collapse for finite Fourier probes does not follow from smoothness or analytic separation alone.

## 12. Five paths remove the symmetry restriction

The Gaussian argument of T8 has a more general form. In a controlled torus experiment with both stationary adjoints available, suppose a fixed transition list with blank marks acts on frequencies by a sequence of invertible integer linear maps with net identity. Each step acts on a Fourier vector by a positive Gaussian amplitude times the new vector. Allow character marks in a symmetric measured set containing zero at the same internal positions, and require a transition at both ends. Denote by \(\mathcal P\) the **set** of possible net frequency shifts in a list of length \(l\). For a choice of marks producing \(p\), write the resulting operator as
\[
                  W_p e_v=\exp[-Q(v)-2b_p\cdot v-c_p]\,e_{v+p}.
 \tag{T33}
\]
The same positive definite quadratic \(Q\) works for every choice, by expansion of the squared norms along the path. Use \(W_0\) for the list with all marks blank and \(\overline W_p\) for the list with the signs of the marks reversed. The latter has shift \(-p\), linear coefficient \(-b_p\) and the same \(c_p\).

Act, in this order, by the five lists
\[
                  \overline W_p,\quad W_0,\quad
                  \overline W_p^*,\quad W_p,\quad W_p .
\]
The five negative logarithms of amplitudes are
\[
 \begin{split}
 &Q(v)-2b_p\cdot v+c_p,\qquad Q(v-p),\\
 &Q(v)-2b_p\cdot v+c_p,\qquad Q(v)+2b_p\cdot v+c_p,\qquad
 Q(v+p)+2b_p\cdot(v+p)+c_p .
 \end{split}
\]
All linear terms cancel. Divide by the positive coefficient at \(v=0\) to obtain
\[
                     S_p e_v=e^{-5Q(v)}e_{v+2p}.
 \tag{T34}
\]
This identity is useful because the attenuation is now exactly the same for every output shift.

**With microscopic adjoints.** Assume all coordinate quadratures are measured and that the common words are those of \(K=U_A H_t,K^*\) for a torus automorphism. The row argument below gives
\[
                              V(5l)\ge|\mathcal P|.
 \tag{T35}
\]
To detail it, all characters can be reached up to nonzero factors by words from \(1\), using ordinary heat \(K^*K\) between coordinate shifts and at both ends. On such padded word columns the hidden evaluation map is isometric by equality of scalar words, since adjoints reverse the allowed controls. It descends to a well-defined isometry \(J:L^2(\mathbb T^d)\to L^2(\pi)\). Prepending any padded list \(T\) gives \(T_{\rm hid}J=JT\) by the same argument and density. At a positive-mass site \(x\) write \(Jf(x)=\langle h_x,f\rangle\) with \(h_x\in L^2\), since evaluation there has norm \(\pi_x^{-1/2}\). Its constant coefficient is one. Apply the intertwining at \(x\) to \(S_p^*\). Thus \(S_p h_x\) lies in the span of the \(h_y\) with \(y\) at most \(5l\) jumps from \(x\). By (T34) these functions are \(e_{2p}\) times one and the same nonzero function. They are linearly independent: a nonzero trigonometric polynomial cannot vanish on a set of positive volume, by successive one-variable uniqueness and Fubini. This proves (T35) at every site, with no concentration.

**With concentration.** Suppose in addition each shift in \(\mathcal P-\mathcal P\) can be realized on that same transition list. This holds for binary choices between one fixed character and a blank at each chosen slot, retaining both signs for the difference tests. For a difference \(a\), the loop \(S_a S_a^*\) is diagonal with multiplier \(e^{-10Q(v-2a)}\). Its matrix on the frequencies \(2(\mathcal P-\mathcal P)\) is strictly positive definite, by factoring out the two diagonal Gaussian terms and using the tensor-power argument of T8 in the inner product of \(Q\). Interpolation gives a linear combination \(L\) with multiplier \({\bf1}_{v=0}\) on the differences. Therefore \(L S_p^* S_q1=\delta_{pq}1\). The lengths are \(15l\) and \(5l\) for the two halves, so the alternating proof gives
\[
                            V(20l)\ge|\mathcal P|
 \tag{T36}
\]
for directed models satisfying (T25), without prescribing microscopic reversal.

**All expanding spectral radii.** Let the spectral radius of \(B=A^\top\) exceed one. Choose a complex left eigenvector of eigenvalue \(\lambda\) with \(|\lambda|>1\), a coordinate vector \(e\) with nonzero pairing, and \(r\) with \(|\lambda|^r>2\). Descend \(rm\) times by \(K^*\) and return \(rm\) times by \(K\), putting a binary shift on \(m\) of the slots so that the net shifts are \(\sum_{j=1}^m u_j B^{rj}e\). The largest differing power dominates the sum of all preceding ones in absolute value after applying the left eigenvector. There are \(2^m\) different shifts, and their differences are available on the same list. Thus (T35)–(T36) and T9 classify the required jump growth as exponential in the two stated classes for **every** such torus automorphism. Neither symmetry nor a real expanding eigenvalue is necessary.

## 13. Polynomial growth, remote starts and a dimension classification

Keep the two fixed controls \(U_A H_t,H_t U_{A^{-1}}\) on a torus of dimension \(d\), with the strictly positive finite trigonometric alphabet spanning the coordinate quadratures. Let \(A\) be any torus automorphism. Compare either microscopic adjoints without tail conditions or arbitrary directed controls with (T25).

**Theorem T11.** In either class, some separated finite-dimensional bounded-jump placement exists if and only if all eigenvalues of \(A\) have modulus one. In that case let \(B=A^\top\), choose \(r\ge1\) so that \(C=B^r=I+N\) is unipotent, and put
\[
              Q_0=\sum_{j\ge0}\operatorname{rank}N^j
                  =\sum_{\text{Jordan blocks of }C}\frac{s(s+1)}2,
              \qquad q= Q_0+{\bf1}_{N\ne0}.
 \tag{T37}
\]
The minimum dimension in each class lies between \(q\) and \(q+1\), inclusive. For a nonidentity unipotent shear the extra unit in the *lower* bound comes from starts arbitrarily remote in frequency. For \(N=0\) microscopic adjoints in fact require and admit \(d+1\).

Examples in \(d=4\) are as follows. The block sizes refer to \(C\). A nontrivial fourth-order block gives ten powers of the scale from the origin and eleven uniformly over starts.

| Block sizes | \(Q_0\) | Lower bound \(q\) | Common upper bound |
|---|---:|---:|---:|
| \(1,1,1,1\) | 4 | 4 | 5 |
| \(2,1,1\) | 5 | 6 | 7 |
| \(2,2\) | 6 | 7 | 8 |
| \(3,1\) | 7 | 8 | 9 |
| \(4\) | 10 | 11 | 12 |

The unipotent power exists because the characteristic polynomials of all positive powers have integral coefficients uniformly bounded when the eigenvalues have modulus one. The union of their root sets is finite, so every eigenvalue is a root of unity. Passing to a further common power preserves all block sizes, since \((I+N)^k-I\) is \(N\) times an invertible polynomial in \(N\) for \(k>0\). If any eigenvalue is off the circle, the absolute determinant one forces spectral radius greater than one, treated in §12.

### 13.1. Counting the shifts and producing them with a common list

Choose a rational Jordan chain basis for \(N\), clearing denominators on each chain, and call the coordinate along \(N^j v\) in a chain of length \(s\) its layer \(j\), \(0\le j<s\). In the enlarged graph of T9, every frequency reachable from a frequency \(p\) in \(L\) steps is of the form
\[
             \pm B^a p+\sum_b B^{a_b}v_b,\qquad
             |a|,|a_b|\le L,
 \tag{T38}
\]
where there are at most \(L\) summands and each \(v_b\) belongs to a fixed finite set of shifts. Folding opposite frequencies and keeping quadrature labels costs only a bounded factor. Write each \(B^{a_b}\) as a power of \(C\) times one of finitely many powers of \(B\). The binomial formula, including negative powers, bounds layer \(j\) of the sum by \(O((1+L)^{j+1})\). All coordinates have bounded denominators. Thus the number of possible sums is \(O((1+L)^{Q_0})\). The initial term adds a factor \(O(1+L)\) if \(N\ne0\) and a constant otherwise. This gives the uniform graph upper exponent \(q\).

Conversely for a dyadic integer \(L\) there is a common list of \(O(L)\) transitions as in §12, with binary shift choices giving \(|\mathcal P|\gtrsim L^{Q_0}\). Its difference tests use the same list. Here are explicit digits. For each chain generator \(v\) and each \(j<s\) use sums of
\[
       C^a(C^h-I)^j v
           =\sum_{b=0}^j(-1)^{j-b}\binom jb C^{a+bh}v
           \equiv h^j N^jv \pmod{\operatorname{im}N^{j+1}}.
 \tag{T39}
\]
Use \(h=1,2,4,\ldots,L\), with \(a=0,\ldots,h-1\) and up to \(2^j\) copies per \(a\). For \(h=L\) choose any coefficient \(0,\ldots,L-1\) on \(L^j\) by taking that many terms. At the lower scales, when \(j>0\) choose digits \(0,\ldots,2^j-1\) on the powers \(h^j\). For \(j=0\) omit the lower scales. This covers every layer digit from zero through \(L^{j+1}-1\). Choose a deterministic list of summands for each digit. Different digit arrays give distinct vectors, by considering their first differing layer and using independence of the Jordan coordinates there. Higher terms in (T39) do not affect that layer.

To realize the sums at cost \(O(L)\), make a separate descent and return for each fixed \(v,j,h\). The largest exponent is at most \((j+1)h\). Each slot \(a+bh\) needs only a fixed number of coordinate shifts because the \(h\)-element intervals for different \(b\)'s are disjoint and all digit multiplicities at a slot are bounded in terms of \(d\). A shift at exponent \(z\) is inserted with \(rz\) ascending \(B\)-steps remaining. Put \(K^*K\) between shifts at one slot, or as padding at the ends, so that the net linear transformation of frequency is unchanged and all marked gaps are positive. The integer vectors in (T39) use boundedly many measured coordinate letters. The selected fixed shifts or blanks occupy the same slots for every digit array. Subtracting any two arrays slot by slot requires at most the same shifts with either sign. The sum of the scales is \(O(L)\), as required.

Equations (T35)–(T36) now give the lower exponent \(Q_0\). For finite order, the stronger adjoint lower bound \(d+1\) follows by sampling \(K^*K=H_{2t}\), which on the microscopic side is a reversible two-jump step. Apply [the reversible torus lower bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/jump-review.md).

### 13.2. Extracting another power from a remote start

Suppose \(N\ne0\). Choose an integer vector \(u\) with \(N^2u=0,\ Nu\ne0\), and translate it by a sufficiently large multiple of \(Nu\) to ensure that \(|C^j u|^2\) is strictly increasing for \(j\ge1\). Use a starting character \(e_{p_0}\) with \(p_0=M u\), where the positive integer \(M\) can be arbitrarily large for each fixed \(L\). The \(L|\mathcal P|\) columns to be tested are obtained by applying
\[
                 S_p K^{rj},\qquad 1\le j\le L,\quad p\in\mathcal P,
\]
to \(e_{p_0}\). After scalar normalization their frequencies are \(C^j p_0+2p\). They are all distinct for large \(M\). To test a chosen column \((j,p)\), first apply \(S_p^*\). The possible frequencies now have the form
\[
                 z_{k,b}=M C^k u+2b,\qquad
                 1\le k\le L,\quad b\in\mathcal D=\mathcal P-\mathcal P .
\]
All factors accumulated at these steps are strictly positive. We claim a linear combination of lists of length \(O(L)\) can extract \(z_{j,0}\) exactly from this finite set.

Use the diagonal lists \((K^*K)^a S_c S_c^*\), \(0\le a<L,\ c\in\mathcal D\). Their multiplier matrix, after removal of positive row and column factors, is
\[
     \left[\exp\{-2t a |z_{k,b}|^2+40\langle z_{k,b},c\rangle_Q\}\right]_
                         {(k,b),(a,c)} ,
 \tag{T40}
\]
where the polar form satisfies \(\langle v,v\rangle_Q=Q(v)\) in (T33). To prove invertibility, compare the quadratic powers of \(M\) in the determinant expansion. Strict increase of \(|C^k u|^2\) forces the maximum to assign \(a=L-k\) to every row of block \(k\). Indeed swapping any inverted allocation strictly improves the sum, and the row and column blocks have equal sizes. Within each matched block the terms depending on \(M\) are separable row and column factors. What remains is the positive definite matrix
\(\exp(80\langle b,c\rangle_Q)\) on the difference set. The leading group of permutations therefore gives a nonzero constant times one exponential of a quadratic polynomial in \(M\). Every other permutation has strictly smaller quadratic coefficient. For fixed \(L\) there are finitely many, so (T40) is invertible for sufficiently large \(M\).

After this interpolation, apply \((K^*)^{rj}\) and normalize. Thus for labels \(\beta=(j,p)\) we have produced padded operators \(T_\beta,W_\beta\) of length at most \(C_1 L\), with
\[
                  T_\beta W_{\beta'} e_{p_0}
                         =\delta_{\beta\beta'}e_{p_0}.
 \tag{T41}
\]
The coefficient cost and \(M\) may depend on \(L\). The length constant does not. In an adjoint realization evaluate the transported (T41) at any site where \(J e_{p_0}\ne0\). There is one by isometry. This forces \(V(C_1 L)\ge L|\mathcal P|\).

For (T25), prepare \(e_{p_0}\) by a finite list \(U1\) and close on the left by \(U^*\). Both may be extremely long. Repeat alternating pairs in between. By (T41) the stationary matrix is the identity of order \((L|\mathcal P|)^k\) after \(k\) repetitions. The cut argument of T8 costs the two fixed ends only once, hence \(V(2C_1 L)\ge L|\mathcal P|\) by taking \(k\)-th roots with \(L\) fixed. This proves the uniform lower exponent and \(n\ge q\) by packing.

### 13.3. Finite Euclidean placement

We specify the interface to [Theorem S, §§3–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md), since its diagonal heat action alone would not transport the frequency permutation. Use the enlarged graph in §13.1 and dimension \(n=q+1\). Its uniform growth \(O((1+L)^q)\) satisfies (S1) with any fixed logarithmic power. Use precisely the head, buffer, dyadic moving cells, location placement and mass balance there, with core \(E\) as in T9. These steps of S use only the graph growth, finite core, and the height being graph distance to the core. Their outputs are bounded occupancy on \(\mathbb Z^n\), bounded location distance between intersecting cells of adjacent types, a fixed bound times height on initial cell displacement, a constant head fraction \(p_o\) at each location, and moving-cell masses \(p_v\mu(C)\) with \(p_v\) proportional to \(\delta^{1+h(v)}/|E|\). Here \(\mu\) is the product geometric probability on the lattice, and the corrected total mass at each location equals \(\mu\). Thus (T25) holds. The ratio of head to nonhead mass need not be one. It is fixed and bounded above and below independently of \(R\).

Take the profiles in §10.1 with these type weights, using the enlarged graph for the short profiles \(\xi_i\). Its polynomial growth gives the same overlap proof. In §10.3 replace head-group averaging by location averaging. All two-class calculations then hold with the fixed head fraction. Use the same conditional-cell transport formula in case 3. A head is a singleton cell. The formula uses only moving types and possibly the head, since the buffer coordinate is zero in the later profiles. The incidence bounds follow because heights of paired moving types differ by at most \(2L_0+1\), with \(L_0\) the fixed profile radius. The dyadic cell sides are then in bounded ratios and each cell meets only boundedly many cells of the other type. The locations of the joined clusters are at bounded distance. Indeed if the common height range is large, connect the two types by a path of length at most \(2L_0+1\) avoiding the core, using the dynamic edge in its middle. At the same base point of the intersecting cells, consecutive locations are at bounded distance by S. If any height is small, all these heights are bounded and the displacement estimate (S5) suffices.

Use the Metropolis baseline in (T29) with this new support. As the moving masses now have geometric height weights, their ratios at bounded height difference are uniformly bounded. The baseline comparison even drops the exponential in (T29). For the location-averaging term, the number of vertices at a location is bounded for fixed core, but uniform polynomial dependence on core size is unnecessary. Instead of adding a clique with the Metropolis rule, take half *actual location averaging* and half the reversible Metropolis baseline on just the case-3 edges and diagonal. The latter degree is \(O(|E|)\) by the active count, independently of the spatial occupancy bound, and the former directly dominates the two-class transports. Thus the comparison constant grows at most polynomially in \(|E|\) as required for positivity. Applying §10.4 gives the exact adjoint model. The boundedly many sites per lattice location can be placed in distinct slots of enlarged cells at any prescribed separation. This proves the upper bound and T11.

## 14. The adjoint minimum is exactly \(q+1\)

**Theorem T12.** In the setting of T11 with microscopic adjoints, the minimum is exactly
\[
       1+\sum_{j\ge0}\operatorname{rank}N^j+{\bf1}_{N\ne0}.
 \tag{T42}
\]
There is no stationary tail condition. Thus for the four nontrivial rows of the dimension-four table the minima are respectively \(7,8,9,12\). This improves the lower endpoint in T11 only in the adjoint class.

The remaining case is \(N\ne0\). The graph seen far out in frequency has the geometry of a noncommutative group. A hidden isometry need not assign a single site to each frequency. We use all the nonzero evaluation sites at once, prove a uniform bound on the number of separated frequency regions they can represent locally, and extract a single Lipschitz selection on a set of positive volume. The final contradiction uses differentiation only along ordinary lines.

### 14.1. Coordinate boxes and simultaneous interpolation

Use the notation of T11, and write \(w_i=j+1\) for a coordinate of layer \(j\) in the rational Jordan basis. Let \(\mathcal B_s\) be the real box of coordinate bounds \(s^{w_i}\), \(s\ge1\). Fixed enlargements of the scale will be written \(\mathcal B_{c s}\). Equivalent boxes with constant changes of scale result from any fixed basis adapted to the descending filtration \(\operatorname{im} N^j\). Indeed the coordinates at layer \(j\) in either basis depend only on the old layers through \(j\). This applies to a rational orthogonal basis \(v_1,\ldots,v_d\) obtained by taking orthogonal complements in the filtration, clearing denominators to make each \(v_i\) integral, and also to Jordan coordinates for
\[
                            D=\log C=N-N^2/2+N^3/3-\cdots .
\]
The latter sum terminates and \(\operatorname{im} D^j=\operatorname{im} N^j\).

We need two facts about lists at scale \(s\).

**Full boxes.** Every \(p\in\mathbb Z^d\cap\mathcal B_{c s}\), for fixed \(c\), is a net shift on one common blank pattern of length \(O_c(s)\) returning the linear part to the identity. To strengthen (T39) from a count to coverage, first remove one of finitely many representatives modulo the lattice of the integral Jordan basis. This costs boundedly many shifts. For the residual integral coordinates use a dyadic scale between \(s\) and \(2s\) in (T39). Correct each layer in order, allowing both signs and a bounded number of copies of its digit lists. After any fixed number of previous copies the residual at layer \(j\) is bounded by a constant times \(s^{j+1}\), by the same binomial bound as in (T38). Thus a bounded number of copies, chosen successively for the finitely many layers, suffices, with blanks in unused slots. The pattern can be made symmetric under negation. This proves coverage. In particular (T34) with one common \(Q\) is available for all these shifts.

**Additional linear multipliers.** At total list cost \(C_2 s\) one can obtain diagonal operators with multipliers
\[
        R_s(v)\exp(8t\,v\cdot z),\qquad
        z=\sum_i z_i v_i,\qquad 0\le z_i\le s^{w_i+1},
                  \quad z_i\in\mathbb Z ,
 \tag{T43}
\]
with \(R_s(v)>0\) independent of \(z\). Take \(s\) integral. Write \(z=sp+b\) by division of the coordinates by \(s\). Then \(p\in\mathcal B_{c s}\) for a fixed \(c\), and \(b\) is a sum of at most \(C_3s\) signed unit-coordinate shifts. Put \(H=K^*K=H_{2t}\). The multiplier of
\[
                     S_p H^s S_p^* S_{-p} S_{-p}^*
\]
is, up to a positive scalar, \(e^{-20 Q(v)-2ts|v|^2+8ts\,v\cdot p}\). The remaining linear exponent \(8t\,v\cdot b\) comes from ordinary loops \(M_{e_a}H^2 M_{e_{-a}}\) at the unit shifts \(a\), using zero shifts for padding. Put common heat blanks between the loops and at both ends. All other quadratic factors are independent of the digits. The scalar factors can be divided out. This proves (T43).

Suppose a finite set of integer points is contained in a union of \(k\) arbitrary translates of \(\mathcal B_{c s}\). Each coordinate \(v\cdot v_i\) then has at most \(C_c k s^{w_i}\) distinct values, because the \(v_i\) are orthogonal and integral. Consequently for \(s\ge C_c k\), the functions in (T43) interpolate all functions on this set. Apply univariate interpolation in each positive coordinate \(e^{8t v\cdot v_i}\) and multiply the polynomials, then divide the target values by \(R_s\). This supplies one extra power of \(s\) in *every* coordinate at no increase in the order of the length.

### 14.2. Remote copies of a nilpotent group

Let \(G=\mathbb R\times\mathbb R^d\) with product
\[
               (a,z)(b,w)=(a+b,z+\exp(aD)w).
\]
In a fixed rational Jordan basis for \(D\), dilations \(\delta_\lambda\) multiply the first coordinate by \(\lambda\) and each vector coordinate by \(\lambda^{w_i}\). They are automorphisms. Take the right-invariant distance \(d_G\) obtained by writing \(g h^{-1}\) as a product of the elements \((a,0)\) and \((0,bv)\) for chain heads \(v\), minimizing the sum of absolute parameters over all such products. We use the infimum if a minimum is not attained. This distance scales by \(\lambda\). The distance to the identity is comparable to
\[
                       \max(|a|,\max_i |z_i|^{1/w_i}).
 \tag{T44}
\]
Indeed products of total cost \(r\) have coordinate \(i\) bounded by \(C r^{w_i}\), by expanding the exponential at partial sums of the first parameters. Conversely the unit box has bounded cost. Conjugating the head translations by \((a,0)\) gives translations by \(\exp(aD)v\). For finitely many distinct fixed \(a\)'s these span the chain by the Vandermonde formula, and bounded vectors have bounded coefficients. Use dilations to finish. Lebesgue measure is invariant under translations and balls have volume proportional to the \(q\)-th power of radius. The metric is proper by (T44).

The subgroup \(\Gamma=\mathbb Z\times\mathbb Z^d\) in the original integral coordinates has product using powers of \(C\). Its dilated copies \(\delta_{1/L}\Gamma\) become dense on compact sets. Balls of radius \(s\ge1\) in \(\Gamma\) have cardinality comparable to \(s^q\), by (T44) and fixed rational lattice coordinates. For a large integer \(L\), label a bounded region of this scaled group by
\[
       P_M(j,z)= M C^{j_0+j}u+z,\qquad (j,z)\in\Gamma .
 \tag{T45}
\]
Here \(u\) is as in §13.2 and \(j_0\) is an integer chosen so large that \(j_0+j\ge1\) throughout the region. Include a fixed extra neighborhood for the estimates below. For fixed \(L\), the labels are distinct for all large enough \(M\). Left multiplication by \((a,0)\) sends the label to \(C^a P_M(j,z)\), and left multiplication by \((0,b)\) adds \(b\) to the label.

Let \(h_p=J e_p\) for the adjoint realization of §12 and let \(X_p\) be the nonempty set of positive-mass sites where \(h_p\ne0\). For group points in the region with unscaled distance at most \(s\), every site in the support set of either label is within \(C_4(s+1)\) jumps of some site in the support set of the other. Indeed the difference by left multiplication has first coordinate \(O(s)\) and translation in \(\mathcal B_{c s}\). Apply the needed power of \(K\) or \(K^*\), then the full-box shift of §14.1 in its original form (T33), to the source character. The result is a nonzero scalar times the other character. The intertwining in §12 gives the support implication from the final site back to a starting one. Exchange the two points for the other direction.

**Local independence lemma.** Fix any positive integer \(k\). Let \(\mathcal U\) be a union of \(k\) unscaled group balls of integer radius \(s\) in the region. For \(s\) sufficiently large in terms of \(k\), all functions on the frequency set \(P_M(\mathcal U)\) can be interpolated by diagonal lists of length at most \(C_5 s\). The length constant is independent of \(k,s,L\) and \(M\). Here \(M\) must be sufficiently large after fixing \(L\), uniformly over the finitely many choices of centers and \(s\le L\).

To prove the lemma, the first coordinates in these balls take at most \(C_6 k s\) integer values. At each fixed \(j\), the vector coordinates are in a union of at most \(k\) translates of \(\mathcal B_{c s}\), since \(z-C^{j-j'}z'\) is bounded by that box for a center \((j',z')\). Order the distinct \(j\)'s and partition the ordered list into consecutive groups of at most \(k\) such values. There are at most \(C_7s\) groups. Assign them distinct decreasing nonnegative integers \(a\le C_7s\). On a single group the labels lie in at most \(k^2\) translated boxes, so (T43) interpolates on that group once \(s\ge C_c k^2\).

For each group select as many independent columns of (T43) on it as its size, and multiply them by the common \(H^a\) of the group. To check simultaneous invertibility as \(M\) becomes large, remove the positive common row factor \(R_s\). One may fix the column choices independently of all large \(M\). For each group there are finitely many minors, and some choice works along an unbounded sequence of integer \(M\). Its determinant after removing the heat row factors is a finite sum of real exponentials linear in \(M\), so its leading nonzero exponential remains dominant for all large \(M\). Use this choice.

In the full matrix, the largest quadratic coefficient in \(M\) comes precisely from matching the assigned groups. This is the ordering argument of (T40), since the slopes \(|C^{j_0+j}u|^2\) are strictly increasing and group boundaries never split one value of \(j\). Within each matched group the heat factors are row factors, so the leading sum is the product of the nonvanishing group minors times those factors, up to sign. Its magnitude is at least \(\exp(b M^2-O_L(M+1))\) with the maximal quadratic coefficient \(b\). The remaining terms have strictly smaller quadratic coefficient. This proves the lemma.

Assume now a placement in the critical dimension \(q\). Measure spatial positions in separation units. A spatial ball of radius \(s\) cannot meet the support sets of \(k\) group labels separated by group distances greater than \(3s\), once \(k\) is a sufficiently large *fixed* constant and \(s\) exceeds its fixed threshold. Indeed take the disjoint group balls of radius \(s\) around these labels. Their \(\gtrsim k s^q\) labels all have a site of nonzero evaluation in a spatial ball of radius \(C_8 s\) by support propagation. For each such label apply its diagonal interpolating list and evaluate at its selected site. On the lifted characters of the union the resulting matrix is diagonal with nonzero diagonal. Yet all its rows factor through evaluations at sites in one spatial ball of radius \(C_9s\). There are at most \(C_{10}s^q\) such sites by packing, with constants independent of \(k\). Taking \(k\) larger proves the assertion. Choose \(M=M_L\) large enough to make the lemma applicable to this fixed \(k\) at all relevant scales for each \(L\).

### 14.3. Extracting a Lipschitz selection

Apply the preceding construction in the closed group ball of scaled radius 4, with the scaled support relation restricted to group radius 2. At each \(L\) translate a site of the central label to spatial zero. Divide all spatial positions by \(L\). By propagation every label over the scaled group unit ball now has a site inside some fixed spatial ball of radius \(R/2\). Restrict to the closed spatial ball of radius \(R\), increasing \(R\) first if necessary. Take a Hausdorff convergent subsequence of the nonempty compact relations
\[
       \{(\delta_{1/L}(j,z), x/L): x\in X_{P_{M_L}(j,z)}\}
\]
with the indicated restrictions and translations. Compactness here follows by successive finite nets of the product of the two compact balls. Denote the closed limit by \(Z\), and the fiber over \(g\) by \(Z_g\). On the open group unit ball \(U\), every fiber meets the closed spatial ball of radius \(R/2\), by density of the scaled lattices and the uniform propagation bound.

Two properties pass to the limit.

* For \(x\in Z_g\) with \(|x|<R\) and \(h\in U\) satisfying \(C_{11}d_G(g,h)<R-|x|\), there exists \(y\in Z_h\) with \(|y-x|\le C_{11} d_G(g,h)\). Approximate \((g,x)\) by pairs along the subsequence and \(h\) by lattice points. Apply support propagation and the fixed jump cap, then take a convergent subsequence of the points obtained. The strict spatial margin prevents loss by truncation.
* For every sufficiently small fixed \(\delta>0\), the preimage in \(U\) of any spatial ball of radius \(\delta\), meaning the set of \(g\)'s whose fiber meets that ball, contains fewer than \(k\) points at mutual group distances greater than \(8\delta\). Otherwise approximate all \(k\) pairs at the same \(L\) and use the preceding packing contradiction with \(s=\lceil 2\delta L\rceil\). For any such fixed \(\delta\) the lower threshold on \(s\) is eventually met, and all enlarged group balls stay within the region of radius 4.

In particular each such preimage has volume at most \(C_{12}\delta^q\), by a maximal separated subset and the volume of group balls. The same bound applies to closed spatial cubes of side \(\delta/\sqrt q\). Cover the spatial ball of radius \(R\) by \(O_R(\delta^{-q})\) such cubes and count how many meet \(Z_g\). This count is measurable by closed projection from the compact relation. Its integral over \(U\) is uniformly bounded, so Fatou as \(\delta\downarrow0\) shows the fiber is finite almost everywhere. Indeed any fixed finite list of distinct points in a fiber eventually needs at least that many cubes.

There is now a measurable subset \(E\subset U\) of positive volume and a rational spatial ball of center \(a\) and radius \(b>0\), with \(\overline B(a,3b)\) in the open ball of radius \(R\), such that each fiber over \(E\) meets \(\overline B(a,b)\) and contains exactly one point in \(\overline B(a,2b)\). The countably many such choices cover all finite fibers having an interior point. Measurability of the two-point exception follows by projecting pairs separated by at least \(1/j\) and taking their countable union. Write \(f(g)\) for the designated point. The first property above makes \(f:E\to\mathbb R^q\) Lipschitz for sufficiently close points, by uniqueness in the larger ball. Boundedness gives a global Lipschitz constant. The second property gives the same uniform inverse packing bound for \(f\).

### 14.4. A central direction contradicts inverse packing

Extend each coordinate of \(f\) to a Lipschitz function on all of \(G\) by the infimum of \(f_i(h)+C d_G(g,h)\) over \(h\in E\). Keep the notation \(f\) for the resulting vector map. Choose a chain of length \(b_0\ge2\) and a nonzero final vector \(v\) of this chain. Its translations are central and scale by \(r^{b_0}\). We claim that for any fixed real number \(a_0\),
\[
       \frac{f((0,a_0 r^{b_0}v)g)-f(g)}{r}
                   \longrightarrow0\quad\text{in }L^1_{\rm loc}(dg).
 \tag{T46}
\]
To prove this, write \((0,a_0v)\) as a fixed finite product of the horizontal generators used to define the metric. The signed parameter sum in each generator direction is zero, by projecting onto the first coordinate and the vector coordinates modulo \(\operatorname{im}D\). Dilating the product by \(r\) simply scales every parameter by \(r\).

For each generator, difference quotients along its left translations converge almost everywhere to the corresponding one-dimensional derivative. For vector translations this is ordinary line differentiation and Fubini. For the time generator the paths are \((t+b,\exp(tD)z)\) at parameter \(t\) from \((b,z)\), straightened by the smooth change of coordinates \((b,z)\mapsto(b,\exp(-bD)z)\). Lipschitz continuity along the paths bounds the quotients uniformly, so convergence holds in local \(L^1\). Telescoping over the fixed dilated product evaluates each quotient at points translated by preceding small factors. Such translations preserve Lebesgue measure and converge strongly on local \(L^1\) on smaller compact sets, by approximation by continuous functions. Thus the limit of the telescoping quotient is the sum of the derivatives times their signed parameters. It is zero, proving (T46).

Choose \(a_0>0\) so large that the points \((0,j a_0 v)\) for \(0\le j<k\) have pairwise distances greater than 8, by (T44). For small \(r\), a subset of \(E\) of volume tending to \(|E|\) has all \(k\) translates \((0,j a_0 r^{b_0}v)g\) still in \(E\), by translation continuity of its indicator. By (T46) applied to this finite list, outside another set of volume tending to zero their images all lie within distance \(r\) of \(f(g)\). The domain distances exceed \(8r\) by right invariance and dilation. This contradicts the inverse packing bound. It excludes the critical dimension \(q\) and proves T12.

The rescaling in this nonexistence proof is a contradiction argument using increasingly remote finite sets of test characters. Both the continuum heat tick and the proposed discrete spacing stay fixed throughout the experiment.

## 15. General controlled torus groups and a sharp four-dimensional example

There is a shorter and more general argument when a single additional ordinary heat control is available at infinitely many widths. The widths can all lie inside an arbitrarily short compact interval of positive times. In particular the argument requires no approach to time zero.

Let \(\mathscr A\) be a finite set of torus automorphisms and use \(U_A H_{t_A}\) and their stationary adjoints for \(A\in\mathscr A\), with fixed positive \(t_A\). Include also \(H_s\) at infinitely many distinct \(s\) in a compact positive interval. Use the same strictly positive finite trigonometric alphabet spanning all coordinate quadratures. Define the finitely generated affine group on frequencies
\[
                \Gamma=\mathbb Z^d\rtimes
                          \langle A^\top:A\in\mathscr A\rangle ,
 \tag{T47}
\]
with generators the unit translations, the indicated linear parts and their inverses. Denote its word ball by \(B_\Gamma(L)\).

**Theorem T13.** Under either of the following assumptions, a common stationary separated bounded-jump placement in some finite dimension exists if and only if \(\Gamma\) has polynomial growth.

* The microscopic steps for opposite controls are stationary adjoints, including self-adjoint ordinary heat controls. There is no tail assumption.
* The microscopic controls are arbitrary directed steps with common stationary probability satisfying (T25).

In either case \(V(C L)\ge |B_\Gamma(L)|\) for \(L\ge1\), where \(V\) uses the entire support union. Conversely a bound \(|B_\Gamma(L)|=O((1+L)^p)\) permits both properties simultaneously in every integer dimension \(n>p\).

**Proof.** On any finite set of integer frequencies, one can interpolate every diagonal multiplier at a cost bounded only by \(d\). Indeed the lists
\[
              M_{e_a} H_s M_{e_{-a}},\qquad
                           a\in\{0,e_1,\ldots,e_d\}
\]
have multipliers \(\exp(-s|v-a|^2)\). For fixed \(a\), linear combinations over \(s\) prescribe arbitrary values on the finitely many distinct squared distances. A nonzero linear combination of exponentials with distinct real exponents cannot vanish at every prescribed \(s\), by analyticity and independence, so the value vectors span. Multiply the resulting filters for the \(d+1\) centers, inserting common ordinary heat blanks between them and at the two ends, and divide by the known nonzero factor at the chosen frequency. The distance list determines \(v\) by subtraction, so this gives each point indicator on the finite set.

For any finite set of distinct affine maps, a single integer vector \(p_0\) gives pairwise distinct images. Each equality would define a proper affine subspace and a nonzero polynomial cannot vanish on the entire integer grid. Apply this to the group ball of radius \(L\). For each element \(g\) there is a padded word mapping \(e_{p_0}\) to a nonzero multiple of \(e_{gp_0}\) in \(O(L)\) steps. Each linear generator is available up to a strictly positive heat multiplier and each unit translation uses a character and padding. To test a column, select its output frequency by the bounded-length interpolation, then apply the formal adjoint of the chosen word and normalize. This is (T41) over the group ball. The argument after (T41) proves the lower bound.

For sufficiency enlarge the graph in T9 by all finitely many dynamical edges. Each edge follows one affine word of bounded length, up to folding opposite frequencies and retaining two quadratures. Thus the uniform graph growth is bounded by a constant times \(|B_\Gamma(C L)|\). Use the Euclidean construction of §13.3. Its profiles and local averages are common to all dynamic permutations. Include their finitely many case-3 edge sets in the same baseline. The added ordinary heat controls require just the identity permutation. Gaussian tail estimates and kernel positivity are uniform by the bounds on the time set. Formula (T31) uses the coefficients of each control separately and has the required common stationarity and adjunction. This proves the equivalence. The dependence on the heat width is continuous in the entries.

**Theorem T14.** Choose the elementary linear generators on frequencies
\[
                   B_i=I+E_{i,i+1},\qquad 1\le i<d,
\]
where \(E_{ij}\) is the matrix unit. Then the exact minimum with microscopic adjoints is
\[
                            \binom{d+2}{3}+1.
 \tag{T48}
\]
For unrestricted directed controls satisfying (T25) the minimum lies between \(\binom{d+2}{3}\) and \(\binom{d+2}{3}+1\). Thus in smooth dimension four three elementary shears, their reverse controls and ordinary heat force **21** placement dimensions with microscopic reversal, and at least **20** under the directed concentration hypothesis.

**Proof.** The affine group (T47) is the group \(UT_{d+1}(\mathbb Z)\) of upper triangular integer matrices with diagonal one, acting in the affine chart of last coordinate one. The first superdiagonal generators, including translation by the last axis, generate the whole group by
\[
 [\,I+aE_{ij}, I+bE_{jk}\,]=I+ab E_{ik}
                          \qquad (i<j<k)
\]
and successive elimination. On the real group use dilations multiplying an entry \(x_{ij}\) by \(\lambda^{j-i}\). The group law shows these are automorphisms, with Lebesgue Jacobian \(\lambda^p\) for
\[
                     p=\sum_{l=1}^d l(d+1-l)=\binom{d+2}{3}.
\]
Lebesgue measure on the off-diagonal entries is invariant on both sides: in increasing order of \(j-i\), a translation adds only constants and functions of earlier coordinates.

The right-invariant distance defined by real first-superdiagonal moves and sum of absolute parameters is comparable at the identity to \(\max_{i<j}|x_{ij}|^{1/(j-i)}\). For the lower bound, expanding a product gives in layer \(l\) a sum of products of \(l\) parameters, bounded by the total cost to power \(l\). For the upper bound first realize a single elementary entry in layer \(l\) by a nested commutator of \(l\) first-layer moves. On the unit box this takes bounded cost. Eliminate entries in increasing layer order, which preserves the earlier layers and keeps the remaining parameters bounded since there are only finitely many polynomial operations. Use dilation for the general estimate.

The integer word metric has the same comparison at distances at least one. For an elementary integer entry of size at most \(R^l\), expand its absolute value to base \(\lceil R\rceil+1\). Each of the at most \(l\) terms is a product of \(l\) integers bounded by \(\lceil R\rceil+1\), padding with ones. Use nested commutators and a sign on one factor, at total cost \(O_d(R)\). During the ordered elimination of the general integer box the layer-\(l\) entries stay \(O_d(R^l)\) by homogeneity. The additional unit-translation generators change distances by at most a fixed factor. Hence \(|B_\Gamma(L)|\asymp (1+L)^p\), and the dilated integer groups become dense on compact sets. T13 gives the claimed upper bound and the lower bound \(p\).

For the extra unit in the adjoint case assume placement in dimension \(p\). At scale \(L\) take \(p_0\) with distinct images on the group ball of radius \(C L\) for a sufficiently large fixed \(C\). The labels \(gp_0\) for this ball have the support propagation of §14.2, since left multiplication by a generator or its inverse is available with bounded cost. The local independence lemma is now immediate for every finite set, by the bounded-cost interpolation in T13. Thus the disjoint-ball packing argument of §14.2, with \(p\) in place of \(q\), and the compactness argument of §14.3 produce a Lipschitz selection from a positive-measure subset of the real upper triangular group into \(\mathbb R^p\) with the same inverse packing bound.

When \(d\ge2\), use the central translation \(I+a E_{1,d+1}\), a fixed nested commutator of first-superdiagonal generators with total signed parameter zero in every one. Its dilation replaces \(a\) by \(r^d a\). The line differentiation proof of (T46) applies verbatim: each left elementary flow adds the parameter times one row to another, so is affine in that parameter, with a global transversal obtained by setting the corresponding first-superdiagonal coordinate to zero. The central translates contradict inverse packing as in §14.4. When \(d=1\) ordinary reversible heat already forces the extra dimension. This proves (T48).

The group in (T47) appears by allowing different finite testing starts for different radii. No group action on the microscopic sites is assumed. T13 is an existence criterion in terms of the specified continuum operators. It does not identify arbitrary generating matrices uniquely from an unlabeled table.

## 16. Finite linear groups have sharp directed minimum \(d\)

**Theorem T15.** If the linear group generated by the frequency matrices is finite, the minimum with arbitrary directed steps and (T25) is exactly \(d\) in T11 and T13. The microscopic-adjoint minimum is \(d+1\). In fact for the directed upper bound one may include every automorphism in that group, every adjoint, and all the heat widths in any fixed compact positive interval, still with a common placement.

The directed lower bounds are in T11 and T13. The adjoint lower bound follows from ordinary reversible heat, directly or by sampling \(K^*K\), and the upper bound follows from the polynomial graph test. We give details of the directed upper bound because noncommuting finite groups need not have a simultaneous decomposition into coordinate rotations.

Let \(G\) be the finite group generated by the frequency matrices. Choose \(d\) real row vectors \(w_i\) such that every matrix with rows \(w_i g_i\), \(g_i\in G\), is nonsingular. Finitely many nonzero determinant polynomials must be avoided. The map
\[
                   F(p)_i=\max_{g\in G}|w_i g p|
\]
is invariant under \(G\), Lipschitz and comparable in norm to \(|p|\). Its inverse image of a unit cube is contained in a bounded number of sets of uniformly bounded diameter. Indeed at any point it is one of the finitely many invertible linear maps with the indicated rows and arbitrary signs. Thus flooring its coordinates gives a label in \(\mathbb N_0^d\) with bounded multiplicities on the real Fourier basis. Every dynamic permutation preserves the label, and adding one of the fixed observed frequencies moves it by a bounded amount.

Index controls by \(s\), writing \(K_s\) for either \(U_A H_t\) or \(H_t U_{A^{-1}}\). Choose \(a>0\) small enough that \(L=H_a\) and \(R_s=K_s H_a^{-1}\) are positive Markov kernels with common positive lower bounds. The inverse notation is initially on Fourier polynomials. The remaining quadratic in the two cases is respectively
\[
                  (t-a)|p|^2,\qquad t|B^{-1}p|^2-a|p|^2 ,
\]
both uniformly positive definite for sufficiently small \(a\). These are ordinary positive Gaussian kernels on the torus followed or preceded by an automorphism. In particular \(R_s L=K_s\). Use the word transfers
\[
                       X_{i,s}=L M_{f_i}R_s .
\]
There is one transfer per letter, using the following control and an arbitrary last control. Products between constants give precisely the requested words. Each transfer has a uniformly positive continuous kernel, Fourier entries \(O(e^{-c(|p|^2+|q|^2)})\), and bounded label displacement. The sum over letters \(L R_s\) preserves every label block, sends \(1\) to \(1\) in both orientations, and \(X_{i,s}1=L f_i\) is independent of the control.

Here is the adaptation of [the directed lattice construction, §§2–4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md). Split the frequency basis at label radius \(m\) into low and high, taking \(m\) large enough to include all the measured modes. Use a finite positive quadrature exact for low products, with weights \(w_b'\) and isometric evaluation \(U\) on the low subspace. Write the transferred blocks as
\[
 T=U X_{\rm ll}U^*,\qquad V=U X_{\rm lh},\qquad
 W=X_{\rm hl}U^*,\qquad D=X_{\rm hh},
\]
suppressing \(i,s\). The low kernel truncation converges uniformly to the positive kernel, hence \(T(b,c)\ge c_0 w_c'\). High blocks obey
\[
       |V(b,j)|+|W(j,c)|/w_c'+|D(j,k)|\le C e^{-c_1m^2}
\]
by Gaussian summability. The distinction between \(W\) and the adjoint of \(V\) is essential here.

Use the stationary scalar carrier of the cited construction, with transition \(B_0\), mass \(\rho\), root column \(\alpha\) and root row \(\beta\). It has \(\rho\alpha=\beta1=\beta B_0^g\alpha=1\) for \(g\ge0\), exponential spatial tails, and entries at least \(e^{-C m}\) on needed neighboring ordinary labels and between the two root copies and labels of radius through \(m\) plus the fixed displacement bound. At a scalar vertex \(x\) let \(I_x\) be the high indices at its label, empty on auxiliary vertices. Attach a uniform sign vector \(\sigma\) with \(h\) coordinates, where \(h\) bounds multiplicity, assigning distinct coordinate functions \(e_j(\sigma)\) within each \(I_x\). On the product with the low grid use edge-letter matrices from \((x,b,\sigma)\) to \((y,c,\tau)\) given by
\[
\begin{split}
  2^h M_{i,s}={}& B_0(x,y)T(b,c)
   +\alpha(x)w_c'\sum_{k\in I_y}V(b,k)e_k(\tau)\\
   &+\beta(y)\sum_{j\in I_x} e_j(\sigma)W(j,c)
   +w_c'\sum_{j\in I_x,k\in I_y} e_j(\sigma)D(j,k)e_k(\tau).
\end{split}
\]
The baseline dominates the three corrections for one sufficiently large \(m\), uniformly over the controls. Summing the letters gives row sums one and common stationary mass \(\rho\) times the quadrature and uniform sign laws. Indeed the summed off-diagonal blocks vanish by label preservation, while the coefficient of the high block has zero mean in either sign. As \(W1=0\), the individual row masses are \(T1=U L f_i\), independent of \(s\). On sign-independent functions and single sign coordinates the matrices have blocks \(B_0\otimes T,\alpha\otimes V,\beta\otimes W,D\). Expanding products between constants, the scalar factor between successive high intervals is exactly \(\beta B_0^g\alpha=1\), including \(g=0\). The outer factors are one by stationarity. The remaining product is the original continuum block expansion since \(U^*U=I\).

Convert edge letters to sites by the departure split of T4, using the common row masses. If strictly positive site likelihoods are wanted, first remove a small independent refresh from the continuum tuple, carry out the construction and restore that refresh on the split labels. All extra coordinates have fixed finite multiplicity at each scalar label, so the lattice placement dimension stays \(d\) and (T25) holds. This proves T15.
