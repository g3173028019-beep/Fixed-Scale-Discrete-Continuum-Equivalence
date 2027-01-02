# The positive short-time experiments recover exactly the transverse quotient

This note checks [CQ](cone.md) and connects it to [QW](quotient.md), [PAH](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/partial-actions.md) and [the nonabelian rank theorem](rank.md).

The natural positive cone in CQ already permits the nonnegative multipliers in its §6 enlargement, as also follows from [TP](transplant.md). There is a sharper assertion under the PH hypotheses, and for analytic metrics and marks of every rank. **The interval of all functions between zero and one on the coarsest marked submetry is exactly the set of limits of bounded positive observed statistics on arbitrarily short schedules.** This identifies a particular factor even if the whole natural cone has not been shown self-dual. Under the drift test the entire cone is self-dual and the geometric converse of CQ applies to every smooth competitor with continuous likelihoods. Without the regularity behind PH a smooth plateau can prevent positive localization even though the signed word span and the wave construction recover the whole manifold.

For general continuous marks the bounded positive germ is always contained in the marked submetry by §8. Section 11 reduces full heat invariance on any compact submetry to local drift checks on regular charts. Section 12 gives an opposite separation. For each $m\ge1$ the same binary observation on the same flat two-torus is the entire bounded germ of an analytic heat law whose unrestricted positive cone recovers a smooth space of least dimension $m+2$. The laws differ and these last examples fail PH.

## 1. Checks on the cone theorem

I use the unit-preserving real word representation of [HR §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md), with $K$ the positive injective heat step and $P_t=K^t$ for positive rational $t$. Time is in sampling units. The ambient models here are closed connected ordinary Riemannian heat manifolds with probability volume $\mu$, and $F$ is a finite tuple of continuous likelihoods.

* In CQ §2 the ambient range projection $Q$ is positive under self-duality in the **reached** space. For a nonnegative ambient vector, its projection pairs nonnegatively with every cone vector. Positivity, $Q1=1$, and preservation of integrals give $Q(v^2)=(Qv)^2$ for bounded fixed vectors by integration of the square inequality. For the square criterion alone, squaring pairs of finite real linear combinations of words puts their products in the range by polarization. Each fixed word is bounded and hence multiplies the entire closed range into itself, by approximating the other argument in $L^2$. Uniform approximation of a continuous range vector by smoothed linear word combinations then gives the closed continuous algebra. At this step a positive rational heat wait is allowed. If one uses only integral waits in the phrase “finite word”, smooth instead by one *fixed integral step* after approximating a finite spectral truncation of the target with that step inverted on the truncation. Equivalently, for any positive rational $s$, approximate $P_su$ uniformly by spectral truncations of $P_su$, using the $L^2$ to uniform estimate for $P_{s/2}$, and then use the fixed-step procedure. Let $s$ tend to zero for continuous $u$. This avoids inferring a uniform approximation from spectral convergence alone.
* In CQ §3 the marginals of each normalized heat transition restricted to base neighborhoods have basic densities, even when time varies with the neighborhoods. Weak continuity of the disintegration therefore suffices for convergence of the marginals. At each fixed neighborhood pair the central fibers have a minimizing pair with positive-volume product neighborhoods inside the restrictions. The short-time comparison applies before shrinking the neighborhoods. Full support of every conditional law follows by the ball argument, including at singular fibers.
* The converse of CQ §4 is valid without prescribing the heat kernel of a proposed total space. For a continuous surjection preserving marks and probability, assumed 1-Lipschitz with the stated distance-realizing conditional couplings, the adjoint $A$ of pullback $J$ is conditional averaging. The couplings imply $\operatorname{lip}(Au)(b)\le A|\nabla u|(b)$ for every smooth $u$, by a uniform gradient modulus on the compact source. Jensen and disintegration imply $E_B(Au)\le E_M(u)$ after approximation. Conversely $\operatorname{lip}(Jv)\le(\operatorname{lip}v)\circ\pi$ for Lipschitz $v$ on $B$. Differentiability upstairs and relaxation yield $E_M(Jv)\le E_B(v)$, with $E_B$ the relaxed squared-slope integral and no extra factor of two. Since $AJ=I$, energies agree on pullbacks and $JA$ lowers ambient energy. Minimization of the resolvent functional therefore preserves the basic subspace and gives the same pulled-back resolvent in all such sources. In particular the relaxation is quadratic on its finite domain. The same heat follows by resolvent powers, hence the original words coincide. Uniqueness uses density of the **linear span** of continuous word functions on the extracted base, and continuity of the proposed maps.
* In CQ §5 the curve closure must allow finite positive **sums** of experiments, as in HR §2. At each positive rational time the map from probability measures to smoothed vectors is norm continuous by compactness and the continuous heat kernel. The resulting compact affine identification is injective by taking time to zero against continuous basic functions. Full support on the two fibers justifies the two-section distance limit even when the conditional measures have no atoms.

Thus the equivalences and converse in CQ hold as stated with the cone convention of HR. A separate signed-multiplier enlargement in CQ §6 is unnecessary, as follows.

## 2. Positive operators and short schedules

For a rational schedule $0\le t_1\le\cdots\le t_m\le T$ and a continuous $0\le\phi\le1$ on the product of the compact mark images, define
$$
 D_{\phi,T}w(x)=
  \mathbb E_x\big[\phi(F(X_{t_1}),\ldots,F(X_{t_m}))\,w(X_T)\big],
                                                               \tag{C1}
$$
where $X$ denotes Brownian heat with generator $\Delta$, so coordinate quadratic variations have factor two. Equivalently, these are iterated integrations using the heat kernels. Use only rational $T$ and interpret zero waits as the identity. The operator is an $L^2$ contraction by Jensen and stationarity. It is intrinsic on the word space and preserves the natural cone $C$ of CQ. Indeed approximate $\phi$ uniformly by finite sums of products of nonnegative continuous functions, weighting tensor products of partitions of unity by sample values. These approximants still lie in $[0,1]$. Each resulting operator is an admissible positive sum and the error in operator norm is at most the uniform error. Neither arbitrary continuously observed paths nor new likelihoods are assumed as input.

Define a set in the original Hilbert space by
$$
 \mathcal I_0=\bigcap_{a>0}
     \overline{\{D_{\phi,T}1:\ 0<T<a,\ 0\le\phi\le1\}}^{\ L^2}.
                                                               \tag{C2}
$$
Equivalently it uses strongly converging sequences with $T\to0$. Every element $v$ of (C2) belongs to $C$ and is realized by a function between zero and one. In fact the associated operators in such a sequence converge strongly to $M_v$. For continuous $w$ the difference between $D_{\phi,T}w$ and $wD_{\phi,T}1$ tends to zero uniformly by the heat estimate on $|w(X_T)-w(x)|^2$. The remaining term is controlled by $\|w\|_\infty\|D_{\phi,T}1-v\|_2$, and density and contraction finish the proof. Thus $M_v$ reduces the word space and preserves $C$. The words recover it as an operator, not only as its value on $1$.

## 3. Positive implementation of the entire gradient algebra

For smooth $F$ let $\mathcal A$ be generated by the marks and constants using sums, products and $\Gamma(u,v)=\langle du,dv\rangle$. Put $\mathcal B=\sigma(\mathcal A)$ completed in volume. Without PH or analytic assumptions,
$$
         \{v\in L^2(\mathcal B):0\le v\le1\}\subseteq\mathcal I_0 .
                                                               \tag{C3}
$$
We prove the stronger intermediate assertion that every finite list from $\mathcal A$ has uniformly bounded continuous estimates from the mark values at finitely many nonnegative rational times in shrinking intervals, converging in mean square to its values at $X_0$ **uniformly in the starting point**. Estimate bounds can be chosen by clipping to any fixed compact intervals containing the ranges. At the initial step use the time-zero observations. Continuous operations on finitely many such estimates preserve the assertion by uniform continuity and joining the schedules.

Suppose first that $u(X_t),v(X_t)$ are available as exact readings. With $m\to\infty$, $h=m^{-2}$ and $\Delta_j u=u(X_{(j+1)h})-u(X_{jh})$, take
$$
                   H_m=\frac1{2mh}\sum_{j=0}^{m-1}
                                   \Delta_j u\,\Delta_j v .
$$
Uniformly in the current state $x$, the one-step expected product is $2h\Gamma(u,v)(x)+O(h^2)$, and its second moment is $O(h^2)$. For the first identity expand the heat of the product of the centered functions through first order at $x$. For the second expand the square of that product, whose first two spatial derivatives vanish there. All second-order heat remainders are uniform since the functions are smooth on a compact space. Centering each product by its conditional expectation gives orthogonal martingale differences, so after normalization the mean squared error of this part is $O(1/m)$. The bias after normalization is $O(h)$, and the mean squared difference of the average of the $\Gamma$ values from the value at $X_0$ is $O(mh)$ by the same heat estimate for squared increments. Therefore $H_m$ converges in the asserted sense to $\Gamma(u,v)(X_0)$.

If $u,v$ are available only by earlier estimators, first fix $m$ and insert those estimators after every grid time, using a further interval of length at most $h$. The Markov property makes each individual error bound uniform conditionally on the corresponding starting state. For fixed $m$ the expression is uniformly continuous on the bounded input box. Thus the new estimation error can be made less than $1/m$ in mean square before increasing $m$, with total schedule length at most $(m+1)h$. Clipping the output is harmless. This proves the induction.

Consequently every continuous $[0,1]$-valued function of a finite list lies in (C2). Such cylinder functions are $L^2$-dense in the corresponding measurable interval by the monotone class argument and probability regularity, giving (C3). By §2 every bounded nonnegative $\mathcal B$-measurable function is therefore a cone-preserving multiplier after rescaling. In particular the enlarged cone of CQ §6 equals the original one in a smooth realization. The unitary implementation also transports these positive multipliers to any other realization of the law.

## 4. An exact positive germ under the PH hypotheses

Assume the smooth PH setup used in [PAH §§1–2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/partial-actions.md), including finite spectral closure, regular algebraic branches, and the horizontal trigonometric conclusion. Then
$$
             \boxed{\ \mathcal I_0=
                  \{v\in L^2(\mathcal B):0\le v\le1\}.\ }       \tag{C4}
$$
For rank zero this is immediate. Otherwise recall the regular description in PAH §2. A finite tuple $J$ of gradient expressions generates $\mathcal B$ modulo null sets. On the full-measure regular locus $D(J)>0$, equal $J$-values have common local coordinates $y=(u_1,\ldots,u_e)$ from $\mathcal A$, with the same local expressions $F=f(y)$ and $\Gamma(u_i,u_j)=A_{ij}(y)$ and $A$ positive definite. In particular the two sheets have identical local cometrics. The proof of the upper bound in (C4) uses only this description, and applies whenever it holds in a smooth model without a trigonometric assumption.

Fix two such regular points with equal $J$. At each point stop the heat diffusion on leaving a small submersion box, using a common base neighborhood. Up to this exit the coordinate process satisfies
$$
 dy=\sigma(y)dW+b(X)dt,\qquad
 \sigma\sigma^{\mathsf T}=2A,\qquad b_i=\Delta u_i .            \tag{C5}
$$
Indeed the coordinate martingale has bracket $2A\,dt$, so integrating its increments against $\sigma^{-1}$ gives a stopped standard Brownian motion. Extend it beyond the stop by an independent Brownian motion and extend $\sigma$ smoothly to a globally Lipschitz invertible matrix field with bounded inverse on Euclidean space, using the positive square root and a cutoff to the identity. Extend $y$ after the stop by the driftless equation. Set $\theta=\sigma^{-1}b$ before the stop and zero after it. It is bounded, without requiring $b$ to be basic.

Here is the change-of-law estimate explicitly. Use the density
$$
              Z_T=\exp\left(-\int_0^T\theta\cdot dW
                              -\tfrac12\int_0^T|\theta|^2 dt\right).
$$
It has expectation one and $\mathbb E(Z_T-1)^2\le e^{C T}-1$. Indeed the stopped equation $dZ=-Z\theta\cdot dW$ gives the uniform second-moment estimate by the scalar differential inequality, hence passage from bounded stops by uniform integrability. Under this density $W+\int\theta dt$ is Brownian. For example, multiply $Z_t$ by $\exp(i\lambda\cdot(W_t+\int_0^t\theta ds)+|\lambda|^2t/2)$ and use the product rule. The drift cancels and the second-moment estimate makes this a true martingale on finite intervals, giving the conditional Gaussian increments. Thus the extended coordinate process has the common driftless law under the new probability, by uniqueness for the Lipschitz stochastic differential equation.

For a $[0,1]$-valued observed test on any finite schedule through $T$, replace $F(X)$ by the common $f(y)$, extended by a bounded cutoff into the likelihood simplex outside the chosen chart. The cost in expectation is at most the original exit probability plus $(e^{CT}-1)^{1/2}$ to pass to the common driftless law. Both terms tend to zero for each chosen starting point, independently of the schedule length and of the test. In particular the two conditional expectations differ by $o(1)$.

Take a subsequence converging almost everywhere from (C2). Its limit agrees on all regular pairs with the same $J$ outside the exceptional null set. This implies $\mathcal B$-measurability by disintegration over $J$, since for almost every $J$ the conditional probability is concentrated on that common full-measure set. Together with (C3) this proves (C4). In fact the estimates of §3 and the same upper bound show that the completed sigma-field of functions of $X_0$ recoverable from arbitrarily short observed paths is exactly $\mathcal B$. For this formulation, a function of $X_0$ measurable in each short path sigma-field is approximated in $L^2$ on path space by bounded continuous cylinder functions at rational times, by continuity of the paths and density. Take conditional expectations to obtain (C2). In the other direction the estimates of §3 converge to the values themselves in path-space mean square.

## 5. The whole coarsest marked submetry, including its distance

Let $q:M\to Y$ be the submetry of PAH §9. Under the hypotheses of §4 it equals the coarsest marked submetry of [QW](quotient.md), without the drift test.

In fact, if $b:M\to Z$ is any marked submetry, every element of $\mathcal A$ factors continuously through $b$. For a smooth basic $u=\bar u\circ b$, the upper pointwise slope of $\bar u$ at $b(x)$ equals $|\nabla u(x)|$. One inequality uses that $b$ is 1-Lipschitz, the other uses nearest lifts at the prescribed $x$ of every nearby base value. Polarizing the squared slopes proves the assertion inductively. For $b(x)=b(x')$, the two points have equal $J$. Choose regular $x_j\to x$ and use the submetry to choose $x'_j\to x'$ with $b(x'_j)=b(x_j)$. Both points are regular since $D(J)$ agrees. PAH §2 now gives $q(x_j)=q(x'_j)$, and continuity gives $q(x)=q(x')$. The induced factor map $Z\to Y$ is a submetry by the two ball identities. This proves the claim.

There is a positive reconstruction of $Y$ independent of metric continuation through branches. Use (C2), its bounded scalar multiples and differences, and the strong multiplier construction in §2 to recover the bounded measurable functions of $Y$ as operators. In particular all indicator projections are intrinsic. Indeed they are the idempotents among these multipliers, with Borel level sets also obtained by functional calculus. For two positive-measure sets in this measure algebra define
$$
          \delta(A,B)^2=\lim_{t\downarrow0}
                        -4t\log\langle 1_A,P_t1_B\rangle.        \tag{C6}
$$
This equals the distance in $Y$ between the closed supports of the two restricted measures. To verify it, use the same uniform small-time heat formula as CQ §3 on $M$ and integrate over the two restricted measures upstairs. On compact supports the leading exponent is the squared minimum distance, by taking positive-measure neighborhoods of a minimizing pair. For a base set $A$ the upstairs support is the entire inverse image of the base support. Here are details, since this assertion for *measurable* sets requires more than the ball property by itself.

On the regular open part of $Y$ the map is a smooth Riemannian submersion in the regular charts with smooth positive volume density upstairs. Consequently every lift of a regular point in the support of the restriction to $A$ is in the upstairs support, by local product coordinates and the positive smooth base density from coarea. Regular points have full base measure, so the regular points of this support are dense in it. Every prescribed lift of a singular support point is approached by lifts of such regular support points by the submetry. Closedness gives the result. Finally the distance between inverse images is the base distance by the submetry, proving (C6).

The 1-Lipschitz functions on $Y$ are precisely the bounded real measurable vectors $u$ of this factor satisfying
$$
       \delta(\{u<a\},\{u>b\})\ge b-a
       \quad\text{for all rational }a<b
       \text{ with both sets of positive measure}.                \tag{C7}
$$
Necessity is immediate for the continuous representative. Conversely discard a single null set so that at every remaining point, each rational upper or lower level set containing the point has it in its restricted support. This is possible by second countability and countably many rational levels. Taking rational levels between the values at any two remaining points gives the Lipschitz inequality. Extend from this dense set. Thus the character space of the uniform closure of the bounded Lipschitz algebra is $Y$, the state of $1$ gives its probability and the supremum of differences over (C7) gives its distance. The marks are among its continuous functions. In particular even though the small-time tests in (C2) are bounded, no points of the singular completion are lost.

The law also transports this identification to every smooth heat competitor with merely continuous marks. Indeed QW gives the same measured marked submetry by the wave construction on the common word operators. Its continuous multipliers agree under the word isometry, hence so do the bounded measurable multipliers by strong closure and probability preservation. This argument does not require a separate regularity assumption on the competitor. The identification is of the **coarsest** marked submetry. Finer marked submetries in individual realizations cannot all be recovered. For example a circle with a separating sine-cosine alphabet has the same words after product with any invisible closed connected factor, even though the identity submetry in each model retains its entire ambient space.

## 6. A positive criterion for the drift and the homogeneous consequence

Under §4 put $C_0=\overline{\mathbb R_+\mathcal I_0}$ in Hilbert norm. Then
$$
 C=C_0\quad\Longleftrightarrow\quad
 P_1\mathcal I_0\subset C_0\quad\Longleftrightarrow\quad
 \mathcal H=L^2(\mathcal B)\quad\Longleftrightarrow\quad
 \text{(PAH4)}.                                                \tag{C8}
$$
Indeed $C_0=L^2_+(\mathcal B)$ by truncation, and $C_0\subset C$. The first equality implies the second inclusion by heat stability of $C$. That inclusion makes the closed linear span $L^2(\mathcal B)$ stable under the one heat step. Original marks preserve it as well and it contains $1$, hence it contains the entire word space. The reverse inclusion of the factor follows from (C3). If the spaces coincide, nonnegativity of the original cone forces $C=C_0$. The last equivalence is PAH §2.

When (C8) holds, $C$ is self-dual. The measured submetry of CQ is then exactly $Y$, since both have pullback continuous algebra $C(M)\cap L^2(\mathcal B)$ and both use the distance to fibers. Thus the exact geometric converse holds for this very base, including its singular values and induced probability. All smooth competitors with continuous observations are precisely the sources admitting the unique marked probability-preserving 1-Lipschitz surjection with the conditional couplings of CQ §4. This conclusion applies to **every** homogeneous complete band covered by [rank §§6–7](rank.md) under PH, in particular to gradient rank at most eight or gap from the original rank at most three. No initial identification of points or fibers is needed.

In contrast, when (C8) fails the observations beyond the positive germ are witnessed even by a bounded short-schedule limit followed by one ordinary heat step. The orthogonal residual from the germ span is then nonzero for at least one such vector. This alone does not decide whether the full cone is self-dual on a finer reached factor.

## 7. A smooth plateau obstructs even unrestricted positive localization

Here the PH assumptions are dropped. Take a circle parametrized by arclength with one closed arc $[0,1]$ of positive length and nonempty complement. On this arc take two smooth marks constant. On the complementary arc make their joint value run once around a small planar circle, with speed strictly positive in the interior and flat at both ends, returning to that constant value. For example integrate and normalize a positive smooth bump flat at both ends to obtain the angle parameter. Use the two coordinates after scaling about $(1/3,1/3)$ and a third complementary likelihood so the tuple stays in the simplex interior.

The coarsest marked submetry is the circle itself. The points of the complementary arc are distinguished by their values, and distances to these points distinguish every remaining pair. For a submetry through which the tuple factors, those singleton fibers force the distance functions to be basic. The reached Hilbert space is all of $L^2$ by QW. Alternatively the word space contains every $L^2$ function supported on the complementary arc by mark approximation. Its orthogonal complement reduces the heat, so if nonzero it contains a nonzero Laplace eigenfunction vanishing on that open arc, impossible.

Nevertheless for the natural cone $C$ and each closed interval $I\Subset(0,1)$ there is a constant $c_I$ with
$$
                   \operatorname*{ess\,sup}_{x\in I}u(x)
                          \le c_I\int_0^1 u(x)\,dx
                       \qquad(u\in C).                         \tag{C9}
$$
In particular $C$ is not self-dual. A sufficiently short subinterval of $I$ has an indicator violating (C9), although its multiplier is an intrinsic QW multiplier.

To prove the estimate, take first a nonnegative product experiment up to time $T$ and let $\tau$ be the first exit of Brownian heat from $(0,1)$. On $\tau>T$ every mark is the plateau value. By the Markov property at the first exit, its expectation for starting point $x\in(0,1)$ has the form
$$
 u(x)=a S_T(x)+\sum_{i=0,1}\int_0^T b_i(s)H_i(s,x)\,ds ,
$$
where $a,b_i\ge0$, $S_T=\mathbb P_x(\tau>T)$, and $H_i(s,x)\,ds$ is the joint exit law at end $i$. The coefficients may depend on the experiment and time but not on $x$. Indeed all marks before exit have the same deterministic value and the future uses the heat process starting at the specified endpoint. It suffices to prove (C9) uniformly for the survival functions and each of the exit densities.

For $S_T$ at bounded $T$ use $S_T\le1$ and monotonicity of its integral, which is strictly positive for any finite $T$. For large $T$ the sine series of the Dirichlet heat on the interval gives $S_T=(4/\pi)e^{-\pi^2T}\sin(\pi x)+O(e^{-4\pi^2T})$ uniformly. By symmetry it remains to treat $H_0$. The interval heat kernel, obtained by odd reflection and period two, gives
$$
 H_0(s,x)=
 \frac{1}{\sqrt{4\pi}s^{3/2}}
       \sum_{k\in\mathbb Z}(x+2k)e^{-(x+2k)^2/(4s)}
 =2\pi\sum_{j\ge1} j\sin(\pi j x)e^{-\pi^2j^2s}.
$$
For clarity, this is the inward endpoint derivative of the killed transition density in its terminal variable. One can obtain the exit identity directly by writing the probability of eventual exit at $0$ as $1-x$, subtracting its killed heat at time $s$ and differentiating by parts. The same reflected kernel has the sine expansion by Fourier series.

For $s\downarrow0$, the first formula is $O_I(s^{-3/2}e^{-c/s})$ on $I$ for some $c>0$, by its Gaussian tail. For every $s>0$ the integral in $x$ is $4\sum_{j\ge1,\,j\ {\rm odd}} e^{-\pi^2j^2 s}$ by the second formula. It is bounded below near zero, and the ratio of the supremum to this integral is bounded for times bounded away from zero by summing the absolute sine coefficients after dividing by $e^{-\pi^2s}$. This proves the uniform estimate for the exit kernels, hence for all finite positive sums. It passes to $L^2$ limits by almost-everywhere subsequences and convergence of the integrals. Finally, every nonnegative ambient vector pairs nonnegatively with $C$ and here belongs to the reached Hilbert space. The missing indicator therefore lies in $C^*\setminus C$.

This example separates signed recovery by heat and waves from positive recovery. The marks are smooth, but the flat plateau violates the regular full-measure branch hypotheses in §4.

## 8. The general positive germ and its universal upper bound

For **arbitrary continuous** likelihoods let $\mathcal F^F_{0+}$ denote the intersection over $T>0$ of the completed sigma-fields of $(F(X_s))_{0\le s\le T}$ in stationary path probability. Then, modulo completion,
$$
 \mathcal F^F_{0+}\subseteq\sigma(X_0),\qquad
 \mathcal I_0=\{v:0\le v\le1,\ v(X_0)\text{ is }\mathcal F^F_{0+}
                            \text{-measurable}\}.                 \tag{C10}
$$
In particular (C2) always gives the order interval of a sigma-field, not just a convex set.

For the first inclusion, the full process germ equals $\sigma(X_0)$ modulo completion. Indeed for a continuous cylinder of the whole path at finitely many strictly positive times, conditional expectation given the path through $t$ is a continuous heat expression at $X_t$ for $t$ smaller than the first time. It converges in $L^2$ to conditional expectation given $X_0$ by continuity of paths and heat. Include time-zero factors and then use density of cylinders. A variable measurable in every initial interval thus pairs with every cylinder as does its conditional expectation given $X_0$, proving the assertion. For the forward inclusion from (C2), take the corresponding bounded path tests and pass to a weakly convergent subsequence in path $L^2$. Every fixed initial observed interval contains the tail, so the weak limit belongs to the observed germ. Its conditional expectation given $X_0$ equals the prescribed limiting vector, by (C1), and the first inclusion says it already equals this conditional expectation. Conversely approximate a bounded observed germ variable on each shrinking interval by continuous rational-time cylinder functions in $[0,1]$. Conditioning on $X_0$ proves (C2).

Now suppose $p:M\to Z$ is **any** marked submetry. Then
$$
                      \mathcal I_0\subset p^*L^2(Z,p_*\mu).       \tag{C11}
$$
This contains a regularity point distinct from dense regularity. By [Kapovitch–Lytchak, Theorem 1.2](https://arxiv.org/pdf/2007.01325#page=2) the regular base has a Lipschitz Riemannian metric and the projection above it is a $C^{1,1}$ Riemannian submersion. By [their Lemma 3.5](https://arxiv.org/pdf/2007.01325#page=15) the preimage of the regular base has full ambient volume. The zero-dimensional case is immediate.

The drift comparison in §4 applies in these charts as well. The projected coordinate functions are locally $C^{1,1}$ with bounded weak second derivatives, hence bounded measurable Laplacians on smaller boxes. To justify (C5), cut off on larger boxes and mollify the coordinates in smooth ambient charts. The functions and first derivatives converge uniformly, the second derivatives remain uniformly bounded and converge almost everywhere. Itô's formula passes to the limit up to each exit. The martingale terms converge by their quadratic-variation bound. The time integrals converge by dominated convergence since full heat at each strictly positive time has a density, so the time spent in the exceptional null set is almost surely zero, for any fixed starting point. The common positive definite Lipschitz cometric has a locally Lipschitz positive square root, for instance by smoothness of the matrix square-root map on positive definite matrices. This gives precisely the stopped change-of-law estimate used in §4. On two lifts of one regular base point the observed paths use the same continuous descended tuple. Their conditional expectations for bounded tests through $T$ differ by $o(1)$. Taking an almost-everywhere convergent subsequence and disintegrating proves (C11).

Thus the positive germ never exceeds the QW submetry, for every continuous readout in the smooth ambient class. Section 7 shows the reverse inclusion can fail even for smooth readouts.

## 9. Equality beyond PH by analytic continuation of horizontal signals

There is a useful geometric criterion substantially weaker than finite trigonometric signals. Let the marks be smooth and $e>0$ be the maximal gradient rank of $\mathcal A$. Assume the following.

1. A fixed tuple $u=(u_1,\ldots,u_e)$ in $\mathcal A$ has $a=\det A>0$ almost everywhere, where $A=\Gamma(u,u)$.
2. Every algebra expression is real analytic in time along the complete geodesics starting at $a>0$ in the span of these gradients.

Both hold on every closed real analytic Riemannian manifold with analytic marks, by analytic ODEs and the analytic zero-set property. They also hold in the PH setting. Under these hypotheses the positive germ equals the full bounded order interval on QW, and the geometric and positive distance conclusions of §5 hold, in every rank. The following argument does not require an algebraic finite tuple $J$.

Use a countable list of expressions generating $\mathcal A$ by real linear combinations, obtained by formal products and pairings of the original finite list and unit. Write $x\sim x'$ for equality of all their values. This is a closed relation. Every regular equivalence class is a smooth compact submanifold. Indeed on each regular submersion box of $y=u$ the other functions depend locally only on $y$ by the rank bound. The cometric is $A(y)$ on the transverse box. A horizontal unit geodesic stays horizontal locally by Hamilton's equations on the zero fiber momenta. Hence
$$
                \dot y^{\mathsf T}\operatorname{adj}(A)\dot y=a
$$
locally and then everywhere in time by hypothesis 2. At every regular return it is therefore horizontal.

At regular $x\sim x'$ and with the same real coefficients $c$, the geodesics starting with $\sum_i c_i\nabla u_i$ have equal values of **every** expression at every time. To see this first recover all transverse derivatives of each $h\in\mathcal A$ by iteration of
$$
              \partial_{y_i}h=\sum_j(A^{-1})_{ij}\Gamma(u_j,h).
$$
This calculation takes place in the algebra localized at $a$, using the ordinary product and quotient rules. The transverse Hamiltonian equations have symbol $p^{\mathsf T}A(y)p/2$ and initial covector $c$. They give matching time jets at zero, which suffice by hypothesis 2. For small $c$ the time-one endpoint coordinates $u$ vary diffeomorphically near $c=0$, since their derivative there is $A$. Thus the two submersion boxes give identical local graphs of all the expressions over a common open coordinate set. Consequently every continuous $\mathcal B$-measurable representative has equal values at this pair. Indeed its almost-everywhere expression in the countable list agrees in the two boxes above almost every coordinate value by Fubini, and continuity fills in both plaques.

For a regular class $L$, distance to $L$ is constant on regular equivalence classes. A shortest segment from $x$ to $L$, reversed, starts horizontally over $L$ by orthogonality. At regular $x$ it is horizontal by the return identity. Starting at $x'\sim x$ with the same coefficients gives another segment of the same length ending in $L$ by continuation. Interchange the two points. Thus the 1-Lipschitz distance to $L$ belongs to $L^2(\mathcal B)$ by disintegration and the full-measure regular locus.

Define the quotient by the pseudometric which is the supremum of absolute differences over the 1-Lipschitz $\mathcal B$-measurable continuous functions. Its regular fibers are exactly the regular classes by the matching-box argument and the smooth, hence Lipschitz, expressions. The distance-to-class functions show the quotient distance is the distance to the fiber whenever the target is regular. Approximate any singular target by regular ones and take limiting nearest lifts by compactness, giving the same conclusion everywhere. Thus the quotient is a submetry, and its pulled-back $L^2$ space is exactly $L^2(\mathcal B)$ by construction. Section 5's slope argument and simultaneous approximation of two lifts identify it with QW. Now (C3) and (C11) give equality. The support argument for (C6) applies as well by the regular submersion boxes, whose local projected volume measures are equivalent to coordinate volume.

## 10. The short drift test without finite spectral closure

For an analytic metric and analytic marks on the compact manifold, (C8) holds with the last condition interpreted simply as
$$
                    Lu_i\in L^2(\mathcal B)\quad(1\le i\le e),
                    \qquad L=-\Delta .                           \tag{C12}
$$
Here the marks need not be eigenfunctions, and the heat word span need not have finite spectral support at any fixed word length.

Necessity follows by spectral reduction. Conversely suppose (C12) holds. On the regular locus the matching boxes in §9 show that every smooth $\mathcal B$-measurable representative $v$ has matching transverse germs. Thus
$$
                 Lv=\sum_i(Lu_i)\partial_i v
                              -\sum_{i,j}A_{ij}\partial_i\partial_j v
$$
is again basic almost everywhere, by disintegration and the local formulas, since $Lu_i$ are smooth and basic. In particular every $L^j v$ belongs to $L^2(\mathcal B)$ for $v\in\mathcal A$.

To pass from powers to heat, each $v\in\mathcal A$ is an analytic vector for $\sqrt L$. Here is a direct bound. In finitely many smaller real coordinate boxes covering the manifold, extend the analytic coefficients of $L$ and $v$ holomorphically to fixed larger complex neighborhoods with bounded suprema. To estimate $L^m v$, divide the available positive neighborhood margin into $m$ equal losses. Cauchy's estimate at each step bounds the next supremum by $C m^2$ times the previous one. Hence
$$
                  \|L^m v\|_2\le C_v R^{2m}(2m)!
$$
after increasing $R$. Cauchy–Schwarz between adjacent powers supplies $\|L^{j/2}v\|_2\le C'_v(R')^j j!$ also for odd $j$. For every $w\perp L^2(\mathcal B)$ the scalar function $\langle w,\cos(t\sqrt L)v\rangle$ is real analytic on the entire real line. Its order-$j$ derivatives are bounded at all real times by $\|w\|_2\|L^{j/2}v\|_2$ by spectral calculus. All derivatives at zero vanish by the power calculation. Therefore the scalar function vanishes identically. Integrating the cosine against the centered Gaussian of variance $2s$ proves $P_s v\in L^2(\mathcal B)$ for every $s>0$. The algebra is dense in this factor by its definition and compact approximation, so the heat preserves it. This proves (C8) and consequently the full CQ converse in the analytic class under (C12), even against merely continuous observations on smooth competing manifolds.

More generally the same last argument works under §9 when the algebra contains a dense linear span of analytic vectors for $\sqrt L$ in $L^2(\mathcal B)$. Formal stability under a differential operator alone has not been used as a substitute for semigroup invariance.

## 11. A local drift converse on every compact submetry

One can dispense with analytic vectors altogether by using the regular **metric** charts. This gives both a smooth nonanalytic version of §10 and a local test for the arbitrary continuous QW problem. In particular no condition across singular values needs to be checked separately.

Let $p:M\to Z$ be a submetry from a closed connected smooth ordinary heat manifold, with $\nu=p_*\mu$. Write $m=\dim Z$ and $Z_{\rm reg}$ for the regular part in §8. On a regular coordinate box $y=(y^1,\ldots,y^m)$ with Lipschitz metric write $Y_j$ for the horizontal lift of $\partial_{y^j}$. These lifts are locally Lipschitz on its inverse image, since $p$ is $C^{1,1}$. “Basic” in this section means a measurable pullback modulo null sets.

**Local drift theorem.** The following conditions are equivalent.

1. The full heat semigroup preserves the basic $L^2$ space.
2. On a regular atlas each of the weak Laplacians $\Delta(y^j\circ p)$ is locally basic.
3. On a regular atlas each weak divergence $\operatorname{div}Y_j$ is locally basic.

They are also equivalent to the existence of a family of basic $C^{1,1}$ functions on inverse images of open subsets of $Z_{\rm reg}$ whose weak Laplacians are basic there and whose differentials span the horizontal cotangent space almost everywhere. A countable family suffices. In particular for a specified tuple of smooth basic functions of full differential rank $m$ almost everywhere one only needs to check their Laplacians. The rank-zero case is trivial.

**Proof.** If 1 holds, the generator of heat on its domain preserves the basic space by spectral calculus. Multiply local coordinate pullbacks by basic cutoffs supported on smaller regular boxes and equal to one on a further shrinking. The products are globally $C^{1,1}$, belong to the Laplacian domain by local weak differentiation, and their Laplacians are basic. This gives 2 locally on the entire inverse image of each shrinking. The same argument applies to arbitrary basic $C^{1,1}$ functions on regular boxes.

Write $g_{ij}$ for the base metric coefficients. We have
$$
           Y_j=\sum_i(g_{ji}\circ p)\nabla(y^i\circ p).
$$
The gradients of basic $C^{1,1}$ functions and lifted Lipschitz coefficients have basic pairings almost everywhere, by the submersion chain rule. For Lipschitz coefficients this follows in submersion boxes by ordinary almost-everywhere differentiability and local product measure equivalence. The weak product rule in the displayed formula and its inverse proves $2\iff3$. More generally a full-rank basic tuple gives the same identities with locally Lipschitz change-of-frame coefficients on every regular box where its determinant is nonzero. Indeed its downstairs functions are locally $C^{1,1}$ by local sections, and independence holds on a saturated open subset. Thus the family version gives 3 almost everywhere, which is all that 3 requires.

For $3\Rightarrow1$ use conditional averaging $Au$ with respect to $p$. On a relatively compact regular base chart, $\nu$ has a positive locally Lipschitz density $w(y)$ with respect to coordinate Lebesgue measure, and $Au$ has a continuous representative there for every continuous $u$. In fact over the closure of a smaller chart use finitely many $C^{1,1}$ product boxes with $p$ the coordinate projection, and a smooth partition of unity upstairs supported inside them. In these coordinates the ambient density times a cutoff is Lipschitz with compact support in the box. Integrating in the other coordinates gives the claim for $w$, and including $u$ gives continuity of $wAu$. The same argument shows $Au$ is locally Lipschitz for locally Lipschitz $u$.

Let $h_j\circ p=\operatorname{div}Y_j$ on the chart. For smooth $u$ upstairs and a compactly supported $C^1$ base test $\varphi$, integration by parts upstairs gives
$$
 \int (\partial_j\varphi)(Au)w\,dy
       =-\int \varphi\,[A(Y_j u)+h_j Au]w\,dy.
$$
Testing first with $u=1$ shows $\partial_j w=h_j w$ weakly. Therefore
$$
                     \partial_j(Au)=A(Y_j u).                   \tag{C13}
$$
The right side is continuous, so the identity holds for the $C^1$ representative everywhere on the regular chart. Since horizontal lifts preserve lengths, it gives
$$
                      |\nabla_Z Au|\le A|\nabla_M u|.
$$
The regular set is convex and dense by [Kapovitch–Lytchak, Theorem 10.5](https://arxiv.org/pdf/2007.01325#page=36). Integrate along a regular minimizing segment to obtain the global $\|\nabla u\|_\infty$ Lipschitz bound there. Extend to all of $Z$. Its pullback is a global Lipschitz representative of the orthogonal projection $Q u=(Au)\circ p$, since the preimage of the regular set has full measure. On that set the submersion formula and Jensen give
$$
                 \int_M |\nabla Q u|^2\,d\mu
                          \le\int_M |\nabla u|^2\,d\mu .
$$
Smooth approximation and lower semicontinuity give the same inequality on the entire form domain. The resolvent minimization of CQ §4 proves 1. This finishes the proof.

**Consequences.** The intrinsic distance charts need not be smooth. In the QW problem take the $C^{1,1}$ distance atlas on the regular set from the cited theorem. Test the cut-off coordinate vectors using $L=-\log K$, restricting to boxes where the cutoff is one and projecting to the basic subspace recovered by QW. A countable cover and smaller boxes suffice. Vanishing of these local nonbasic parts is necessary and sufficient for the metric quotient to carry the law, and implies the exact conditional couplings of CQ §3 by its heat argument. No positivity assumption on the whole cone enters this local test.

Under the hypotheses of §9 the regular algebra patches have local quotient dimension $e$. Indeed the matching-box description identifies each regular class over a small box with its $u$-coordinate value on the chosen branch. Compactness and submetry give a quotient neighborhood covered by that box, and horizontal lifting of short transverse arcs identifies its local length metric with the cometric $A$. Equivalently, intersect such a box with the inverse image of the metric regular set. There the fibers have both codimensions $e$ and $m$, hence $e=m$. The latter argument suffices. Thus (C12) is necessary and sufficient in the full class of §9, with no additional analytic-vector hypothesis. More generally, if a smooth model has $m$ independent gradient expressions almost everywhere for the dimension $m$ found by QW, checking their Laplacians for **QW-basicness** already decides heat invariance. To infer self-duality of the original cone by this route one still needs positive generation of the base, supplied for example by §9. Section 7 explains why it cannot be omitted.

## 12. Arbitrary positive recovery beyond the bounded germ

The strict inclusion opposite to §7 can be as large as desired. Here the marks and metric are analytic. Rare observations with **unbounded normalization** recover every point although bounded short-schedule statistics see only a fixed two-dimensional quotient.

**Theorem.** For each $m\ge1$ there is a smooth ordinary heat law with the following properties.

* Its coarsest marked submetry and its positive germ are the same fixed flat two-torus with uniform probability. Even the observation can be the same single binary likelihood on this torus for all $m$.
* Its full natural cone is self-dual and the extracted CQ space is a closed smooth manifold of dimension $m+2$. This is also the least possible smooth dimension of the law.
* The reached-phase conclusion PH fails. The examples do not admit the concentrated mixed-time placement considered there.

Here the different laws share the marked metric quotient, not the entire word table. The distinction between quotient and whole law persists for analytic data even with self-duality.

**Construction.** Let $X$ be a rectangular flat two-torus with constant orthonormal frame $E_1,E_2$. On the unit sphere $S^m\subset\mathbb R^{m+1}$ choose a skew matrix $R$ and a cyclic unit vector $a$, so that $e^{tR}a$ spans all of $\mathbb R^{m+1}$ as $t$ varies. For instance take distinct positive rotation speeds in orthogonal two-planes and at most one fixed axis, with $a$ projecting nontrivially to every piece. The span assertion follows from independence of the sine and cosine functions and the constant. Write
$$
             B_c(z)=c-(c\cdot z)z,\qquad
             H_1=E_1+B_a,\qquad H_2=E_2+Rz .
$$
On $M=X\times S^m$ give the cometric
$$
                       H_1^{\otimes2}+H_2^{\otimes2}
                                         +g_{S^m}^{-1}.          \tag{C14}
$$
The frame change is triangular with unit determinant, so this is an analytic positive metric with product probability volume. The horizontal lifts of $E_i$ are $H_i$. The projection to $X$ is a Riemannian submersion and hence a submetry by horizontal path lifting. Pairings on base functions are the original flat ones.

One may use a separating sine-cosine alphabet on $X$. To use the same single binary likelihood, choose the two rectangular lengths and restrict the construction of [T §2](transplant.md) to two coordinates. Concretely take periods $2\pi$ in angles $x_i$, squared metric coefficients $1,2$, and a small affine rescaling into $(0,1)$ of
$$
       \sqrt2\,h(x_1)+\sqrt3\,h(x_2),\qquad
       h(s)=\cos s+\delta\sin s(1-\cos s)
$$
for fixed sufficiently small $\delta>0$. Its gradient algebra separates $X$. Indeed the iterated gradient derivatives give the germ and hence the entire analytic signal along gradient ascent. Its terminal value detects coordinates stuck at the minimum. The other coordinates approach the maximum at zero, with rates $\sqrt2,\sqrt3/2$ in ascent time before the affine rescaling. The positive integer multiples of the rates are disjoint. In the analytic linearizing coordinate $r=s+O(s^2)$ for $h'\partial_s$, the quadratic and cubic terms of $h$ are $-r^2/2+2\delta r^3$, so the amplitudes in $r=C e^{-\lambda t}$ are recovered with sign, as in T §2. The flow is unique backwards. Thus in either case the marked submetry of §5 is precisely $X$, by the slope argument and separation. Equations (C3) and (C11) give the bounded germ. All continuous nonnegative base multipliers preserve $C$.

**Positive transport.** We recall the positive transport argument of [T §6](transplant.md) in the present setting. For smooth base $u$ the cone is invariant under
$$
      e^{-u/h}\exp\!\big(t(h\Delta-|\nabla u|^2/h)\big)e^{u/h}
            \qquad (h>0,\ t\ge0) .
$$
The outer factors and the exponentiated potential are positive base multipliers, and heat with a bounded potential is the strong limit of alternating heat and potential steps for fixed $h$. All real positive waits follow by continuity. The conjugated generator is $h\Delta+2\nabla u+\Delta u$, where the first-order term acts by differentiation. Its $L^2$ semigroup is contractive since the first-order and zeroth-order terms form a skew pair and $h\Delta$ is dissipative. Comparing with the smooth solution of the transport equation at $h=0$ gives an $O(h)$ error on each fixed time interval by integrating the residual $h\Delta$ on that solution. Thus both signs of the gradient flow preserve $C$ by pullback times the square root of the volume Jacobian.

Starting at any $x_0\in X$, a straight segment in either frame direction, of either sign, is followed by finitely many such flows. Subdivide and use a linear function in each flat box with a cutoff beyond the segment. At the fiber over $x_0$ these compositions realize arbitrary finite products of the flows of $B_a$ and $Rz$ and their inverses. They preserve the bundle projection to the corresponding base maps. The volume Jacobian on this fiber is therefore a positive base scalar times the ordinary spherical Jacobian of that product. Apply the half-density pullback to $1$, multiply by base bumps shrinking at $x_0$, and normalize. For each such spherical product $g$ the weak closure of the positive probability densities contains
$$
      \delta_{x_0}\otimes
       \frac{\sqrt{\operatorname{Jac}g(z)}\,d\omega(z)}
            {\int\sqrt{\operatorname{Jac}g}\,d\omega} ,
$$
where $\omega$ is spherical probability. Conjugating by the rotations gives the flows of $B_{e^{tR}a}$, whose real linear span contains every $B_c$. The ordinary flow product formula yields each flow of $B_c$ in the $C^1$ closure of these products. For fixed time this follows by first-order Taylor expansion of the maps and derivatives on the compact sphere, with step error $O(N^{-2})$ accumulated over $N$ steps. The displayed probabilities therefore occur for all those flows.

For $|c|=1$ the time-$t$ flow of $B_c$ has Jacobian
$$
                   (\cosh t+(c\cdot z)\sinh t)^{-m}.
$$
Indeed the height $s=c\cdot z$ solves $\dot s=1-s^2$ and $\operatorname{div}B_c=-ms$. With $\theta$ the distance to $-c$, the denominator before the power is comparable, near $-c$, to $e^{-t}+e^t\theta^2$. The half-density integral on $e^{-t}\le\theta\le\theta_0$ is bounded below by a constant times
$$
                   e^{-mt/2}\int_{e^{-t}}^{\theta_0}
                                    \frac{d\theta}{\theta}.
$$
This uses spherical volume comparable to $\theta^{m-1}d\theta$ after angular integration, also for the circle. Outside any fixed neighborhood the integral is $O(e^{-mt/2})$. The normalized probability converges to the point mass at $-c$. Thus every point of $M$ is accessible. Positive mixtures yield all probability measures weakly, and heat smoothing at a fixed positive time sends weak convergence to norm convergence. Letting that time decrease shows $C=L^2_+(M)$ and hence $\mathcal H=L^2(M)$.

CQ now recovers $M$ itself and gives a 1-Lipschitz surjection onto it from every smooth realization of the law. This proves the lower dimension bound by Hausdorff dimension and equality by construction. All larger smooth dimensions follow by products. In particular self-duality of $C$ alone does not imply $C=C_0$ outside PH.

**Failure of PH.** At the spherical point $z=a$, take torus momenta $(1,0)$ in the orthonormal frame and zero spherical covector $\eta$. The geodesic stays at $a$ and moves along $E_1$. The Hamiltonian is
$$
 \tfrac12\big[(p_1+\eta B_a)^2+(p_2+\eta Rz)^2+|\eta|^2\big].
$$
Perturb the initial spherical covector in the direction dual to $Ra\ne0$. The torus momenta are conserved. Since $dB_a|_a=-I$ on the tangent plane, the covector variation is $e^t(Ra)^\flat$. The positional variation in direction $E_1$ is zero, and the displacement in direction $E_2$ is $(e^t-1)|Ra|^2$. For the binary choice start where the derivative in this second direction is nonzero. The observed first variation then grows exponentially, contradicting the bounded-degree imaginary-root argument of [rank §2](rank.md) since the full space is reached. Thus the examples do not settle the still more restrictive possibility of such a discrepancy under PH.
