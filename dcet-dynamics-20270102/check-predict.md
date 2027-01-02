# The sharp predictive exponent for a generic analytic binary observation

The finite-support lattice action and the nonnegative approximation theorem in [PC and PP](predict.md) pass the checks in §1. A different regime occurs for infinite Fourier support. On every flat $d$-torus, including oblique metrics, **a generic analytic binary observation attains the sharp two-symbol spectral-volume bound**, with its exact coefficient. The proof combines a quantitative random multiplication estimate, a recursive finite-word inverse and a singular-value product argument. It uses no assumption that the observation spans individual characters.

Write $K e_p=e^{-\tau Q(p)}e_p$ for one positive heat tick on the torus with probability volume and $Q$ any positive definite quadratic form in dual-lattice coordinates. Put
$$
           V_Q=\operatorname{vol}\{x:Q(x)\le1\},\qquad
           c_d=\frac{\tau}{1-2^{-2/d}} ,
$$
with dual-lattice covolume one. For the strict past and future separated by the omitted present, use the conditional expectation $B$ and $D=B^*B$ of PC. Then, for the observations specified below,
$$
             \#\{\lambda_j(D)\ge e^{-u}\}\sim
                       V_Q\left(\frac{u}{2c_d}\right)^{d/2}.      \tag{BP1}
$$
The same asymptotic holds for signed product approximation in total variation, essential-uniform approximation of the two-half density, and probability mixtures of conditionally independent **identical** halves with exactly the right marginals. A stationary hidden realization needs at least this many heavy sites at error $e^{-u}$ in the sense of PC7. The lower tests use only $O(\log u)$ readings on each side of the omitted present, for each fixed loss in the leading coefficient.

The genericity convention is explicit. Start at any fixed real analytic scalar on the torus and add independent real centered Gaussian coefficients in the real sine and cosine basis, with standard deviations $\epsilon e^{-a(1+|p|)}$ for fixed $a,\epsilon>0$. Here $|p|$ is an ordinary lattice norm, the same for both real coordinates. An optional independent constant term is harmless. Almost surely the assertion holds after any nonconstant affine conversion to a binary likelihood. Equivalently restrict to the event of a strictly interior likelihood when that event has positive probability. This gives arbitrarily small perturbations of any given strictly interior analytic likelihood, including in a narrower analytic strip. Gaussian tails and exponential summability give almost sure analyticity. The result applies more generally to finite alphabets of arbitrary fixed cardinality in §2 below.

**Further scope.** Section 7 recovers the leading count from the information-theoretically shortest record length up to a bounded additive term. Section 8 identifies the exact logarithmic sample cost against positive mixtures. Section 9 extends the result to every closed smooth manifold and the ordinary orbifold examples. For the order-36 four-dimensional example one generic smooth binary mark forces least smooth dimension ten although the predictive exponent is two.

**Stationary result.** Section 10 strengthens the tail bound by splitting between adjacent letters. Section 11 gives the matching sharp uniform prediction exponent for finite transition-emitting stationary models and the exact logarithmic sample cost for a single uninterrupted record, with no mixing assumption on the alternatives. Section 12 realizes the sharp exponent by ordinary reversible state-emitting chains for strictly positive binary observations, using a diagonal compression with two prescribed missing moments.

## 1. Checks on the finite-frequency comparison

* The cost in (PC1) is homogeneous of degree three by rescaling both space and duration. Rounding polygonal increments costs $O(1)$ per polygon edge in lattice displacement, with constants fixed before radial scaling. The length of the correction is linear in the displacement since a lattice basis is expressible by fixed words in the generating set. For the backward bound, the sum before first approach to a small inner ball is comparable to the interpolated cost up to $O(R^2)$ over $O(R)$ steps, and the connector costs $O(\delta^3R^3)$. No straight-ray optimality for a general oblique metric is used.
* The normalized Fourier recursion costs a fixed factor per step since $\nu[iw]/\nu[w]\ge (\min k_\tau)\int f_i$. Padding by a blank retains the same vector and probability. Applying the backward bound before summing paths gives the uniform profile, and reversing the discrete optimizing increments gives exactly the desired dual character by the assumed single-letter span. The lower-rank perturbation matrix has norm at most its size times the largest entrywise error. This works for singular signed product factors as well as densities, with the same finite cylinder tests.
* In the positive approximation take the real Fourier-coordinate functions including both quadratures. The uniform lower bound of the low conditional densities holds after a sufficiently large fixed truncation by absolute summability of the profile and continuity in the hidden coordinate. Finite quadrature on the first and second moments of the low coefficient vector preserves its covariance. Reducing its total weight while expanding the centered vector by the inverse square root of that weight preserves the low covariance and keeps the densities nonnegative. The $r+1$-atom centered Fourier frame gives exactly the high covariance at cost $r+1$ and no mixed terms. This proves PP with the same coefficient. The proof concerns conditional mixtures across one cut and does not give a fitted stationary chain upper bound.
* The explicit cost formula (PC8) is specific to a diagonal quadratic form in the coordinates of the sum-norm velocity ball. The clipping and water-level path implement the pointwise lower bound simultaneously. Formula (PC9) follows from integration against the number of still unsaturated coordinates. At a general point the last short path segment in PC §6 gives the one-sided local reconstruction of $Q$ even where $A$ is nondifferentiable.

## 2. Precise statement for several random channels

Let $b\ge2$ and $a_1,\ldots,a_{b-1}$ be arbitrary fixed real analytic functions perturbed by independent copies of the Gaussian series above. Almost surely the following holds for **any** finite likelihood alphabet of size $b$ whose real linear span is exactly $\operatorname{span}(1,a_1,\ldots,a_{b-1})$. For example use small independent affine rescalings around $1/b$ and take the remaining letter as complement. The coefficient in (BP1) becomes
$$
                         c_{d,b}=\frac{\tau}{1-b^{-2/d}} .        \tag{BP2}
$$
Write $\|p\|=\sqrt{Q(p)}$ and let $P_R$ project to all real Fourier modes with $\|p\|\le R$. Its rank $n(R)$ satisfies $n(R)\sim V_Q R^d$. All norms of frequency vectors below are equivalent to the ordinary Euclidean one, with fixed constants. Letters and all subsequent estimates refer to the realized alphabet, with no uniform constant required over the choice of its spanning transformation.

The law is stationary; the omitted-time conditional expectation $B:L^2(\nu)\to L^2(X)$ has a bounded density uniformly above zero by its initial heat step, as in PC. On the cylinder functions at the beginning of a half, placing the signed statistic for $a_i$ at the first time and a cylinder $g$ on the remaining letters yields $K M_{a_i}Bg$. Placing a blank yields $KBg$. All such first-letter combinations cost at most one fixed multiplicative constant in the supremum norm.

We prove a right-inverse estimate on finite halves. For every $c>c_{d,b}$ and all large $R$ there are linear maps $G_R$ from the Fourier ball $P_R L^2$ into bounded cylinder functions such that
$$
          P_R B G_R=I,\qquad
          \|G_R\|_{2\to\infty}\le e^{cR^2},\qquad
          \text{length}\le C_c\log(2+R).                        \tag{BP3}
$$
A stronger tail estimate in §4 makes it possible to iterate without an additional smoothing wait. The volume bound in §5 then forces equality in the leading exponential rate.

## 3. A quantitative multiplication estimate

Fix numbers $0<\theta<1<\kappa$ with $\kappa^d<b\theta^d$. Define the inner space $E_R=\operatorname{ran}P_{\theta R}$ and the annulus $F_R=\operatorname{ran}(P_{\kappa R}-P_{\theta R})$. Almost surely for all sufficiently large real $R$ the map
$$
       T_R:F_R\longrightarrow E_R^{b-1},\qquad
              w\longmapsto(P_{\theta R}(a_i w))_{i=1}^{b-1}      \tag{BP4}
$$
has smallest singular value at least $e^{-C R}$. There are no independence assumptions between its matrix entries.

First, any two trigonometric polynomials $w,v$ of Fourier radius at most $\kappa R$ satisfy
$$
                    \|wv\|_2\ge e^{-C_0R}\|w\|_2\|v\|_2 .       \tag{BP5}
$$
To verify this multiply each by a character to turn it into an ordinary polynomial of coordinate degrees $O(R)$. Its Mahler measure $M(P)=\exp\int\log|P|$ is multiplicative and at most $\|P\|_2$. For one variable each coefficient of a degree-$D$ polynomial $P$ is at most $2^D M(P)$ by factoring and integrating $\log|z-\alpha|$ on the unit circle, whose average is $\log\max(1,|\alpha|)$. For several variables first apply this estimate in one variable at fixed values of the others, then integrate its logarithm and repeat for the remaining variables. The logarithms are integrable for nonzero polynomials by this same induction. One nonzero coefficient polynomial provides an integrable lower bound on the first-variable mean and the positive part is bounded. Thus any coefficient is at most $2^{\sum D_i}M(P)$. One Fourier coefficient has size at least the $L^2$ norm divided by the square root of the number of possible coefficients. Applying these bounds to each polynomial and using multiplicativity gives (BP5).

Fix a deterministic real unit $w\in F_R$. The Gaussian vector $T_R w$ has dimension $m=(b-1)\dim E_R$. Its covariance on every real unit vector $(v_i)$ of the target is bounded below by
$$
                    e^{-C_1R}\sum_i\|wv_i\|_2^2\ge e^{-C_2 R}.
$$
Indeed $wv_i$ has Fourier support of radius at most $2\kappa R$, and no constant term by the orthogonality of the two spaces. This is the variance of the pairing with the independent Fourier variations, estimated by their smallest variance in the finite ball. A nonzero deterministic mean has no effect on the maximum density bound. In orthonormal coordinates this gives
$$
                \Pr\{\|T_R w\|_2\le 2t\}\le
                                       (C t e^{C_3R})^m ,
$$
by enclosing the ball in a cube.

Let $n=\dim F_R$. For all large $R$, $n\le(1-\delta)m$ for some fixed $\delta>0$ by the strict volume inequality. On the event $\|T_R\|\le R$ use a deterministic $t/R$-net of the unit sphere in $F_R$ with at most $(C R/t)^n$ elements. Failure of (BP4) at threshold $t$ implies the displayed small-ball event at a net point. Taking $t=e^{-C_4 R}$ with $C_4$ sufficiently large makes the failure probability on that event at most $\exp(-cRm)$. This argument is uniform in all real radii. On $[j,j+1]$ there are only polynomially many pairs of distinct Fourier spaces, by counting the changes in either projection. Use $j+1$ for the norm cutoff and common exponential thresholds in each such interval. The sum of the resulting probabilities is finite. Almost surely all the multiplication operators have finite norm, so their common bound eventually lies below the cutoffs. This proves (BP4).

The same proof works with independent real basis coefficients whose **standard deviations** are bounded below by $e^{-o(R^2)}$ through frequency $R$, provided they are Gaussian and their sum defines a bounded observation almost surely. The conclusion is then $e^{-o(R^2)}$ instead of $e^{-CR}$, by using each fixed positive multiple of $R^2$ as a threshold exponent and intersecting the resulting probability-one events. The analytic perturbations in §2 suffice here and simplify the initialization.

## 4. Finite word inversion with a buffer in frequency only

We first verify that the reached space is full almost surely. At one fixed point the jets of $a_1$ up to every chosen finite order have a nondegenerate Gaussian law. The nonconstant Fourier modes span these jets: a linear functional killing them would give a polynomial in the lattice frequency zero on every nonzero lattice point, hence identically zero. Take $u_0=a_1$, $u_{j+1}=\Gamma(a_1,u_j)$. The determinant of the gradients of $u_0,\ldots,u_{d-1}$ is a nonzero polynomial in a finite jet. For example in orthonormal coordinates take the jet of $a_1(x)=v\cdot x+\sum\lambda_i x_i^2/2$ with distinct nonzero $\lambda_i$ and every $v_i\ne0$. The first gradient is $v$, and for $j\ge1$ the next gradients at zero have components $2^j\lambda_i^j v_i$. This is a Vandermonde test. Hence the full-rank open patch exists almost surely, and its locus is dense by analyticity.

The only Euclidean covering isometries preserving the lifted $a_1$ are almost surely its period lattice. Indeed its nonconstant Fourier coefficients are all nonzero, and distinct pairs $\{p,-p\}$ have distinct absolute amplitudes, almost surely by the finite-dimensional densities and countability. Any preserving isometry normalizes its translation group, the lattice, and must send each dual pair to itself. Linearity forces its linear part to be $I$ or $-I$. Central inversion with any translation would force the coefficient at $2p$ divided by the square of the one at $p$ to be real, a probability-zero event for one fixed $p\ne0$. Thus [the full-rank theorem Q](quotient.md) gives the entire $L^2$ space. In particular the range of bounded finite-cylinder columns $Bg$ is dense: the reached space allows time-zero words, and adding the initial injective heat step preserves density. This last density statement is the only input needed for initialization.

Fix $\theta,\kappa$ of §3. In addition to $P_R B G_R=I$ we maintain, writing $U_R=B G_R$,
$$
                 \|(I-P_R)U_R K\|_{2\to2}
                             \le e^{-\tau R^2+C_5 R}             \tag{BP6}
$$
on $\operatorname{ran}P_R$. For the finitely many distinct projections in a sufficiently large starting interval $[R_0,\kappa R_0]$ approximate their orthonormal bases by bounded finite-cylinder columns as accurately as needed. Invert the finite projected matrices. This provides exact right inverses and (BP6) with any prescribed small error on this bounded range, at a finite initial cost in length and norm. The constants $C_5$ and the threshold $R_0$ are chosen from the iterative step below, before making those approximations.

On the inner space $E_R$ the right-hand factor $K$ in (BP6) is invertible with inverse norm at most $e^{\tau\theta^2R^2}$. Therefore
$$
            \|(U_R-I)|_{E_R}\|\le
                         e^{-\tau(1-\theta^2)R^2+C_5R}.          \tag{BP7}
$$
In particular no additional waiting tick is required to clean the old columns. Consider
$$
         V_R:(v_0,\ldots,v_{b-1})\mapsto
                  U_Rv_0+\sum_{i=1}^{b-1}a_i U_Rv_i ,
                 \qquad v_i\in E_R.
$$
With $U_R$ replaced by the identity, $P_{\kappa R} V_R$ has a right inverse of norm at most $e^{C_6R}$ by (BP4). Solve first the annulus equation by the adjoint of $T_R$ and then remove its inner component using $v_0$. The perturbation (BP7) times this right inverse has norm below $1/2$ at all sufficiently large radii. Correct the finite inverse by a geometric series, obtaining $J_R$ with
$$
           P_{\kappa R}V_R J_R=I,\qquad
           \|J_R\|\le 2e^{C_6R},\qquad \|V_R\|\le C_7 .
$$
Here $C_6,C_7$ can be fixed independently of $C_5$, once the starting threshold is large enough.

The expression
$$
                       U_{\kappa R}=K V_R J_R K^{-1}              \tag{BP8}
$$
on $\operatorname{ran}P_{\kappa R}$ is a preparable column map $BG_{\kappa R}$ by prepending a single signed letter or blank. It satisfies the projection identity. Its tail after right multiplication by $K$ is bounded by $2C_7 e^{-\tau\kappa^2 R^2+C_6R}$. Choose $C_5$ with $\kappa C_5>C_6$ and then $R_0$ sufficiently large, closing the induction. In the cylinder supremum norm the recursion gives
$$
          \|G_{\kappa R}\|_{2\to\infty}
              \le C_8 e^{\tau\kappa^2 R^2+C_6R}\|G_R\|_{2\to\infty}.
$$
Each step adds one observed slot. Summing over radii decreasing by the factor $\kappa$ yields
$$
          \log\|G_R\|_{2\to\infty}\le
                 \frac{\tau R^2}{1-\kappa^{-2}}+O(R+1) .
$$
Because the initial interval covers every terminal radius of this recursion, the bound holds for every sufficiently large $R$, not just a geometrically spaced sequence. Take a countable list with $\theta\uparrow1$, $\kappa\uparrow b^{1/d}$ and the strict volume inequality to obtain (BP3).

## 5. Saturation of the exterior-power bound

Let $s_j=s_j(B)$ decrease with multiplicity from $j=1$, and put $a_j=-\log s_j$. Write $\lambda_j$ for the ordered eigenvalues of the nonnegative torus Laplacian in the units of $Q$, so $\lambda_1=0$. Then
$$
        \lambda_j\sim V_Q^{-2/d}j^{2/d},\qquad
        a_j\sim c_{d,b}V_Q^{-2/d}j^{2/d}.                        \tag{BP9}
$$

First (BP3) implies $s_{n(R)}\ge e^{-cR^2}$ by the minimum modulus of $(P_R B)^*$ on the Fourier ball. Indeed the right inverse has $L^2$ norm at most its displayed supremum norm. As this works at every large real radius, taking $R=\sqrt{\lambda_j}$ gives the required upper limit for $a_j$.

The opposite estimate for the **sum** is universal for any $b$ nonzero letters on this torus. Let $S$ strip the first symbol of functions of a half history, sending $g$ to the vector $(g(i\cdot))_i$. It is bounded from $L^2(\nu)$ to its $b$-fold direct sum because the conditional probabilities of the first symbol given the tail are bounded below. This follows either from reversal or from $B^* f_i\ge (\min k_\tau)\int f_i$. Let $M$ map $(h_i)$ to $\sum_i f_i h_i$. Conditioning gives the factorization
$$
                      B=K M B^{\oplus b} S .
$$
On the $j$-th exterior power use submultiplicativity and the product of the leading $j$ singular values. With $L_j=\sum_{i\le j}a_i$ this gives
$$
             L_j\ge\tau\sum_{i\le j}\lambda_i
                     + b L_{\lfloor j/b\rfloor}-O(j).           \tag{BP10}
$$
The leftover summands are nonnegative by contraction. A vanishing singular value makes the obstruction automatic. Apply (BP10) any fixed number of times and use the leading asymptotic of the energy sum at each step. Letting this number tend to infinity gives
$$
       \liminf_{j\to\infty}\frac{L_j}{j^{1+2/d}}
                       \ge\frac{c_{d,b} V_Q^{-2/d}}{1+2/d}.
$$
The pointwise upper limit from (BP3) gives the reverse upper limit. Finally $a_j$ is nondecreasing, so use the average between $\lfloor(1-\eta)j\rfloor$ and $j$ and then $\eta\downarrow0$ for its lower limit. This proves (BP9), hence (BP1) with (BP2). In particular an upper spectral count based on the first smoothing alone misses the coefficient from the finite number of letters. The universal statement in (BP10) is about a cumulative logarithm; no pointwise regular variation for arbitrary alphabets is presumed.

## 6. Uniform prediction control at the singular-value scale

The sharp spectrum by itself would not justify a uniform or positive approximation. The finite-word inverse gives a logarithmic loss at most:
$$
       \|B^*v\|_\infty\le C\|B^*v\|_2
           \left(1+\log\frac{\|v\|_2}{\|B^*v\|_2}\right)^\gamma
                         \qquad(0\ne v\in L^2(X)).               \tag{BP11}
$$
Here $\gamma$ is finite, with no optimality claim. To prove this first pair $K P_R w$ against $v$ by replacing it by $U_R K P_R w$ and using (BP6) for the error. The omitted part of $K$ has norm at most $e^{-\tau R^2}$. Thus for fixed $c>c_{d,b}$, all sufficiently large $R$, and $h=\|B^*v\|_2$,
$$
                \|K v\|_2\le e^{cR^2}h
                      +2e^{-\tau R^2+C_5R}\|v\|_2 .
$$
Choose $R^2=\log(\|v\|_2/h)/(c+\tau)$ when the ratio is large. Otherwise use contraction. For some $0<\alpha<1$ this proves
$$
                     \|K v\|_2\le C h^\alpha\|v\|_2^{1-\alpha}.
$$
Injectivity of $B^*$ follows from density in §4.

For the first-letter conditional probabilities $q_i(y)=B^* f_i(y)\ge q_*>0$ we have
$$
        (B^*v)(iy)=\frac{B^*(f_i K v)(y)}{q_i(y)},\qquad
        \sum_i\int\frac{|B^*(f_i K v)|^2}{q_i}\,d\nu=h^2 .
$$
In particular under every iteration $v\mapsto f_iKv$ the norm of the image under $B^*$ in $L^2(\nu)$ does not increase. After $j$ iterations each resulting $v_j$ therefore has norm at most $C' h(\|v\|_2/h)^{(1-\alpha)^j}$ by the preceding estimate. Use the bounded density of $B$ to bound $\|B^*v_j\|_\infty$ by a constant times this norm, paying $q_*^{-j}$ for the conditional ratios. The least nonnegative $j$ with $(1-\alpha)^j\log(\|v\|_2/h)\le1$ proves (BP11).

For real left singular vectors $v_i$ of $B$ set $b_i=B^*v_i$, with $v_1=1$ and $b_1=1$. The constant singular value is simple by the strict lower bound on the kernel of $D$. Equation (BP11) implies
$$
           \|b_i\|_\infty\le C s_i (1+|\log s_i|)^\gamma .
$$
We also have $\|v_i\|_\infty$ bounded polynomially in $1+|\log s_i|$. Indeed $B=K\widetilde B$ with $\widetilde B$ the contraction conditioning at the first measured state. For a unit right singular vector $w_i$, write $v_i=K\widetilde B w_i/s_i$. Truncating at radius $R=\sqrt{(2+2|\log s_i|)/\tau}$ gives an $O(R^{d/2})$ bound on the low part by unit norm and Fourier Cauchy–Schwarz. On the tail use Cauchy–Schwarz with the squared heat coefficients and the norm of $\widetilde B w_i$, absorbing $s_i^{-1}$ by the extra exponent. Hence
$$
 B(x,y)=1+\sum_{i\ge2}v_i(x)b_i(y),\qquad
 \Psi(y,z)=1+\sum_{i\ge2}b_i(y)b_i(z)                           \tag{BP12}
$$
converge absolutely in uniform essential norm. The first equality is the density notation for the operator, and follows from the Hilbert–Schmidt expansion and density of the range. Each $v_i$ is continuous by initial heat smoothing.

Truncate the second series at index $j$. By (BP9) the uniform error is at most
$$
              \exp[-(2c_{d,b}V_Q^{-2/d}+o(1))j^{2/d}].           \tag{BP13}
$$
For a nonnegative decomposition with exactly the original marginals, the first series has a uniformly positive finite head once its length is large and fixed. As in PP, take a finite quadrature of its mean and covariance. Reserve a small fixed weight $\theta_0$ for the subsequent coordinates and divide the low centered term by $\sqrt{1-\theta_0}$. For a sufficiently long fixed head, $\sum_{i>\mathrm{head}}\|b_i\|_\infty<\sqrt{\theta_0/2}$. On a uniform space of size one more than the number of remaining retained coordinates use centered orthonormal functions bounded by $\sqrt2$ and the high density of PP. This realizes the truncated joint density with at most $j+O(1)$ positive terms, identical on the two halves.

For the reverse bound use the tests $g_i=G_R e_i$ for a real orthonormal Fourier basis of the radius-$R$ ball. The joint matrix is
$$
          [\langle Bg_i,Bg_j\rangle]=I+E^*E\succeq I,
                  \qquad E=(I-P_R)BG_R .
$$
A signed finite-rank measure within variation distance $\delta$ changes this matrix in norm by at most $2 n(R)\delta e^{2cR^2}$. This argument evaluates actual bounded cylinder functions and permits singular approximating measures. Put $R^2=(1-\eta)\log(1/\delta)/(2c)$, let $\delta$ decrease, then $\eta\downarrow0$, $c\downarrow c_{d,b}$. This proves the rank claims in (BP1). In fact the sharper norm bound $2\delta e^{2cR^2}$ follows by testing unit linear combinations on each side and using the $2\to\infty$ norm in (BP3).

## 7. Sharp record length up to an additive constant

In the analytic torus model (BP3) improves to
$$
 \begin{aligned}
      \log\|G_R\|_{2\to\infty}
          &\le c_{d,b}R^2+O(R^{2-\delta}),\\
      \operatorname{length}(G_R)&\le \log_b n(R)+O(1)
 \end{aligned}                                                   \tag{BP14}
$$
for every fixed $0<\delta<1/2$. This supplies an additive, rather than relative, bound on the excess length. To see this take
$$
         \theta_R=1-R^{-\delta},\qquad
         \kappa_R=b^{1/d}(1-2R^{-\delta}).
$$
For sufficiently large $R$, $1<\kappa_R<b^{1/d}$. The lattice count has error $O(R^{d-1})$ by covering just the boundary layer with lattice cells. Consequently in (BP4) the excess of target dimension over source dimension is at least a constant times $R^{d-\delta}$. Use the net proof with $t=e^{-C_4R^{1+\delta}}$. The extra factor $R^\delta$ in its exponent absorbs the smaller relative excess, and the summable failure estimate persists. Both variable cutoffs are increasing on a sufficiently late interval, so the discretization of the possible projections still uses only polynomially many choices on each $[j,j+1]$.

Use (BP6) now with remainder $C_5 R^{1+\delta}$. The small error on the inner space has logarithm at most $-c R^{2-\delta}+C_5R^{1+\delta}$. Since $2-\delta>1+\delta$, it still beats the inverse cost in the perturbation step. The rest of the induction has the same estimates with $R^{1+\delta}$ replacing the linear remainders. Use the increasing radius map $F(R)=\kappa_R R$ and an initial interval $[R_0,F(R_0)]$. Each large target radius is obtained by iterating $F$ on an initial radius in that interval.

For the backward sequence of radii from the final $R$, the sum of $r^{-\delta}$ is bounded uniformly because consecutive radii differ at least by a fixed factor and all are at least $R_0$. Summing the increments of $\log r$ therefore gives $(d/\log b)\log R+O(1)$ steps. The squared-radius sum for the new radii in the construction is
$$
                 \frac{R^2}{1-b^{-2/d}}+O(R^{2-\delta}).
$$
For instance subtract this claimed leading term at consecutive radii. The error per step from replacing $F(r)$ by $b^{1/d}r$ is $O(r^{2-\delta})$; these form a geometrically summable sequence in reverse. This proves (BP14).

It follows that both finite halves through
$$
                         \frac{d}{2\log b}\log u+O(1)             \tag{BP15}
$$
ticks already force the full leading lower count in (BP1) at tolerance $e^{-u}$. Indeed take $2c_{d,b}R^2=u-Cu^{1-\delta/2}$ with sufficiently large fixed $C$ in the matrix test of §6. A shorter length by a diverging additive amount cannot do so, since a table on two halves of length $L$ has rank at most $b^L$.

## 8. Stationary hidden realizations and statistical distinction

Denote $A=2c_{d,b}V_Q^{-2/d}$. For an exact countable stationary hidden realization, sort its stationary masses $\pi_j$ in decreasing order. Then
$$
       \sum_{j>m}\pi_j\ \ge\ \exp[-(A+o(1))m^{2/d}].             \tag{BP16}
$$
Indeed the halves are independent given the hidden site at the omitted present. Truncating that mixture and renormalizing costs in total variation at most the discarded mass. Section 6 gives (BP16) by inversion of its rank estimate. More generally for any stationary hidden approximation whose two observed halves have variation error $\epsilon$, the sum of $\epsilon$ and the stationary tail obeys this same lower bound. Only the halves of length $\log_b m+O(1)$ are needed. Use (BP14) on the first Fourier ball with rank exceeding $m$; its radius squared is $(m/V_Q)^{2/d}(1+o(1))$ by lattice counting. The test of §6 gives the claim. No detailed balance of the approximating chain is required.

There is a sharp sample-complexity version for one cut. Fix the target law and suppose one has independent copies of the two-half experiment. Let $N_m$ be the least number permitting a test with each of its two errors at most $1/3$ between the target and the class of **all** mixtures of at most $m$ probabilities of independent halves. The class can instead require identical factors in each component and exactly the target marginals. In either case
$$
                            \log N_m\sim 2 A m^{2/d}.            \tag{BP17}
$$
The same equivalent holds whether complete halves are available or the halves are restricted to $\lceil\log_b m+C\rceil$ letters for a sufficiently large fixed $C$.

For the upper bound the preceding finite-table separation is at least $\exp[-(A+o(1))m^{2/d}]$. The number of cells is $b^{2\lceil\log_b m+C\rceil}=O(m^2)$. On $N$ independent samples the expected total variation between the empirical and true cell probabilities is at most $\frac12\sqrt{\text{cell count}/N}$, by Cauchy–Schwarz and the binomial variances. Testing empirical distance to the known target at half the separation and using Markov's inequality gives the desired upper bound uniformly over the alternative class.

For the lower bound use (BP13) and the positive construction in §6 with truncation $m-O(1)$. The resulting alternative has exactly the target marginals and differs from the target density by at most $\exp[-(A+o(1))m^{2/d}]$ uniformly. Since the target density is bounded below, the chi-squared divergence of the alternative from the target is at most a constant times the square of that error. Under independent products, one plus this divergence is raised to the sample power by direct integration. For $\log N\le (2A-\eta)m^{2/d}$ and any fixed $\eta>0$, the joint total variation thus tends to zero by Cauchy–Schwarz. No test with the prescribed errors exists. The argument uses whole halves, so also rules out tests after truncating them.

Here the sample budget counts independent copies at one cut. Neither the lower testing bound nor the positive upper approximation claims that the approximating mixtures come from a common stationary Markov chain. The stationary conclusion is the separate necessary bound (BP16).

## 9. Beyond tori: all closed smooth manifolds and ordinary orbifolds

The exact coefficient is a Weyl coefficient. No representation-theoretic multiplication law, flatness or real analyticity is necessary for a suitable smooth perturbation.

**Theorem BM.** Let $X$ be a closed connected smooth Riemannian manifold, or a compact connected effective Riemannian orbifold with its ordinary heat and a smooth ordinary frame realization as in [EX](excess.md). Use a real orthonormal eigenbasis $\phi_j$ in probability volume, with $L\phi_j=\lambda_j\phi_j$. For each of $b-1$ arbitrary fixed smooth scalar functions independently add
$$
              \epsilon\sum_{j\ge2}
             \exp\!\left[-a\big(\log(2+\sqrt{\lambda_j})\big)^{1+\eta}\right]
                                 Z_j\phi_j,\qquad 0<\eta<1,       \tag{BP18}
$$
where $a,\epsilon>0$, the constant basis vector is omitted, and the $Z_j$ are independent standard real Gaussians. These are smooth random functions. Almost surely every $b$-category alphabet spanning the unit and these functions has all the equivalents (BP1), (BP2), (BP9), (BP13), (BP16) and (BP17) with
$$
              d=\dim X,\qquad V_Q\ \text{replaced by}                      V_X=\frac{\omega_d\operatorname{vol}(X)}{(2\pi)^d}.
                                                                    \tag{BP19}
$$
Here $\omega_d$ is Euclidean unit-ball volume. For the compact orbifold extension the record length statements in (BP16)–(BP17) may be taken as $(1+\xi)\log_b m+O(1)$ for any fixed $\xi>0$ when using just the leading Weyl law. For a closed smooth manifold the additive bound (BP14)–(BP15) holds with $0<\delta<(1-\eta)/2$. The random functions can always be encoded by a sufficiently small affine probability perturbation spanning the entire list. In particular $b=2$ needs just one scalar.

The smooth ordinary manifold used as source in the orbifold case will be denoted by $M$. The orbifold projection $M\to X$ is a submetry, preserves probability, intertwines the ordinary heat and identifies functions on $X$ with the full basic subspace. In the manifold case take $M=X$. Products of basic functions are basic. The arguments below can therefore use ordinary elliptic estimates on $M$ even when $X$ is singular. We use the ordinary Weyl law and its compact orbifold version, for example [Farsi, Theorem 3.2](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-31/issue-1/Orbifold-Spectral-Theory/10.1216/rmjm/1008959678.pdf#page=9) in the orientable case, or the leading term of [the general orbifold heat expansion](https://arxiv.org/abs/0805.3148) and the Laplace Tauberian theorem. These give $n(R)\sim V_X R^d$ for $P_R=1_{[0,R^2]}(L)$. Polynomial eigenfunction derivative bounds on $M$ and the decay of (BP18) give almost sure smooth convergence in every derivative. For a closed smooth manifold use the usual $O(R^{d-1})$ Weyl remainder for the additive length estimate.

### 9.1. Uniform spectral-product lower bound

Use [Burq–Moyano, Theorem 1, inequality (1.6)](https://arxiv.org/pdf/1912.07402#page=3) on the closed smooth manifold $M$. The constants there are uniform over measurable sets of a fixed positive minimum volume, and the spectral parameter is **frequency**, the square root of energy. Thus for $\|w\|_2=1$ of spectral radius at most $\kappa R$, the set $\{|w|<e^{-C_1R}\}$ has probability less than $1/3$ for one sufficiently large $C_1$ and all large $R$. Otherwise (1.6) would bound the global supremum by a number below one. Applying this independently to $w$ and $v$ gives (BP5) on a set of probability at least $1/3$ and hence in $L^2$. The lift to $M$ has exactly the stated frequencies and norm.

The product need not have finite spectrum. However for $w,v$ of these radii, $\|L(wv)\|_2\le C(1+R)^D\|w\|_2\|v\|_2$ by the product formula and smooth spectral Sobolev estimates upstairs. Therefore
$$
          \|(I-P_{\exp(C_2 R)})(wv)\|_2
                    \le C e^{-2C_2 R}(1+R)^D\|w\|_2\|v\|_2 .
$$
With $C_2$ sufficiently large this loses at most half of (BP5). All projections are on the basic space. This is the reason for the logarithmic spectral envelope in (BP18). Even at frequency $e^{C_2R}$, the smallest variance down to that scale is at least $\exp[-C_3R^{1+\eta}]$. Hence the covariance in the proof of (BP4) has that same lower bound after increasing $C_3$. The polynomial number of possible projection pairs on each radius interval follows already from the leading Weyl upper bound. The net proof gives $e^{-C R^{1+\eta}}$ for the smallest singular value for fixed $\theta,\kappa$. All errors in §§4–6 still work since $1+\eta<2$. In §7 the required strict inequality becomes $1+\eta+\delta<2-\delta$, precisely the stated restriction. The uniform series estimate in §6 uses polynomial sup bounds on $M$ in place of unit-modulus characters. This proves the estimates once full reach is verified.

### 9.2. Full reach without an isometry classification

This argument works in all the cases of BM. On the regular stratum of $X$ take $f$ to be the first perturbed scalar, and put $u_0=f$, $u_{j+1}=\Gamma(f,u_j)$ as in §4. Almost surely $df\ne0$ at almost every point and the tuple $u_0,\ldots,u_{2d}$ separates all distinct regular points where $df\ne0$.

First, every prescribed finite jet at a given regular point and every pair of jets at two distinct regular points can be realized by finite sums of **nonconstant** eigenfunctions. Indeed smooth functions supported in disjoint regular boxes can realize the jets, with one further bump away from the points to give zero mean. Spectral approximation in all derivatives on the smooth source followed by regular local sections gives density on these finite jet spaces, hence surjectivity. More explicitly the smooth invariant pullback has a convergent eigenfunction expansion in every Sobolev order on $M$, entirely within the basic subspace. For compact sets of distinct pairs of regular points, one common finite initial eigenspace suffices by openness of surjectivity and a finite subcover. In particular a single gradient has a nondegenerate Gaussian law, so Fubini proves the almost-everywhere assertion.

For each such compact set use the corresponding finite-dimensional Gaussian coordinates as parameters, fixing the smooth tail. The map from a pair of points and the parameters to
$$
              \big(u_j(x)-u_j(y)\big)_{0\le j\le 2d}
$$
is a submersion on the open subset where the chosen jet evaluations are onto and $df(x)\ne0$. To check this, vary just the jet at $x$. The first output is the function value, the second the squared gradient with nonzero derivative in gradient direction, and the highest-order term in $u_j$ for $j\ge2$ is twice the $j$-th derivative evaluated on $j$ copies of the gradient, plus terms using lower derivatives. This follows by differentiating the preceding expression in the gradient direction. Thus the parameters have full derivative rank $2d+1$. The zero locus has dimension one below the parameter dimension after counting the $2d$ spatial variables. Its projection to the parameters is Lebesgue null by a countable cover of smooth charts. Condition on the remaining Gaussian coordinates and exhaust all distinct regular pairs by countably many compact sets. This proves the separation claim, with no analytic continuation.

The full-measure set of regular points with nonzero gradient is open, hence a countable union of compact sets. The separating tuple has a measurable inverse on this set by compactness on each piece. Its generated sigma-field therefore gives all of $L^2(X)$ modulo null sets. Multiplication by each $u_j$ preserves the reached space by the heat double commutator, first on smooth vectors and then by closure, as in [Q §2](quotient.md). Thus the reached Hilbert space is full, supplying the initialization of §4. This completes the proof of BM.

### 9.3. What dimension is measured

In the compact orbifold examples the coarsest marked submetry of [QW](quotient.md) is exactly $X$, even though the random binary likelihood alone need not separate its points. Indeed every gradient expression descends through that submetry by the slope calculation in QD. Their completed sigma-field on $M$ is precisely the $X$-basic factor by §9.2. The QW projection factors through $X$ since the original mark does. Thus the two basic spaces coincide. Every continuous $X$-basic function descends continuously through QW by the regular-submersion and lift argument of [QW §9](quotient.md), giving equality of fibers and hence of the metrics by the ball formula.

In particular use the order-36 example from [RE §10](review-excess.md) with its ordinary four-dimensional quotient. With probability one a **single smooth binary likelihood** in (BP18) already has this entire quotient, so the geometric lower bound of EX applies to every ordinary smooth competitor. The least smooth dimension is ten, while the predictive count is
$$
           \#\{\lambda_j(D)\ge e^{-u}\}\sim
             V_X\left(\frac{(1-2^{-1/2})u}{2\tau}\right)^2 .
$$
Thus the exact prediction exponent here measures one half of the intrinsic quotient dimension, not one half of the least smooth dimension. Varying the quotient volume by constant metric scaling matches the leading coefficient of a regular four-manifold having least smooth dimension four. The exponent and coefficient together do not detect the frame-group excess.


### 9.4. Analytic observations in curved examples

If the closed smooth source $M$ used in §9 is real analytic, one may replace the logarithmic envelope in (BP18) by $e^{-a\sqrt{\lambda_j}}$ for any $a>0$. With an analytic deterministic part the resulting marks are analytic: the series after multiplying each eigenfunction by $e^{t\sqrt{\lambda_j}}$ is smooth and harmonic on $M\times(-a,a)$, hence analytic by elliptic analytic regularity. For the orbit case analyticity here is on the smooth total space.

For the covariance proof the [product estimate of Charron–Pagano, Theorem 1.1](https://arxiv.org/pdf/2403.18663#page=2) gives an exponentially decaying tail beyond a sufficiently large fixed multiple of $R$. Explicitly the Fourier coefficient of a product of two normalized eigenfunctions of frequencies at most $\kappa R$ against an eigenfunction of frequency $r$ is bounded by $C e^{C'R-c r}$. Terms containing a constant have no tail. Each of the two finite spectral sums has polynomially many possible basis elements in $R$, and the sum over omitted frequencies has polynomial growth against exponential decay by the ordinary Weyl upper bound. Therefore projecting each product to frequencies $\le C_2 R$ loses less than half the lower bound in (BP5) for large enough $C_2$. In the orbifold case take an eigenbasis upstairs starting with the basic vectors in each eigenspace, since the product is basic. The Gaussian covariance lower bound is now $e^{-O(R)}$ as in §3. In particular this analytic variant applies to the extremal examples after the invariant metric construction of [EL §3](excess-law.md).

## 10. The adjacent cut gives a stronger stationary obstruction

Omitting a present state as in PC is natural for conditional independence. For a stationary hidden chain there is also a rank bound across **adjacent** observations. It gives a strictly larger heavy-site requirement. We compute a continuous family of interpolation constants to exhibit the difference.

Take the two halves with lag one tick within each half and arbitrary cross-gap $h\tau$ between their nearest observations, $h>0$. Their common marginal is still $\nu$. In a stationary ordinary heat process we may condition at the midpoint of the cross-gap. The half operator and joint operator are
$$
              C_h=K^{h/2}\widetilde B,\qquad D_h=C_h^*C_h ,
$$
where $B=K\widetilde B$ as in §6. Thus $h=2$ is the original omitted-time question and $h=1$ is the contiguous split. Define
$$
          c(h)=\tau\left(\frac h2+\frac1{b^{2/d}-1}\right),
           \qquad A(h)=2c(h)V_X^{-2/d}.                         \tag{BP20}
$$
In every model above the spectral count, signed and identical-factor positive rank equivalents hold with $c(h)$ in place of $c_{d,b}$. The independent-copy testing analogue of (BP17) has constant $2A(h)$.

For the inverse, replace only the **final output** heat factor in (BP8) by $K^{h/2}$, and the rightmost $K^{-1}$ by $K^{-h/2}$ on the target ball. This is exactly what $C_h$ does at the first measured letter, leaving all remaining waits unchanged. The inverse cost through the preceding radius is unchanged and the last squared-radius cost is multiplied by $h/2$. Thus (BP3) holds with any $c>c(h)$. The additive-precision estimate in (BP14) changes by the same leading-term adjustment. This argument is valid for $h<2$ as well: it uses the weighted last step, not an unbounded inverse heat on an arbitrary vector.

On the upper spectral side use $C_h=K^{h/2} M B^{\oplus b} S$. The exterior-power inequality yields a cumulative leading constant $(h/2)\tau+b^{-2/d}c_{d,b}=c(h)$ in the units of §5, using the already known singular values of $B$. The pointwise upper limit from the inverse and the same monotonicity argument give $-\log s_j(C_h)\sim c(h)(j/V_X)^{2/d}$.

The density estimates also persist. The first-letter conditional identity now reads
$$
          (C_h^*v)(iy)=B^*(f_i K^{h/2}v)(y)/q_i(y).
$$
For a unit left singular vector of $C_h$ with singular value $s$, each numerator has $L^2$ norm at most $s$ by the conditional sum identity, and the input of $B^*$ has norm at most one. Equation (BP11) bounds the resulting supremum by $C s(1+|\log s|)^\gamma$, increasing the constant for harmless intermediate values of $s$. The left singular vector itself has the polynomial bound by the same smoothing proof with exponent $h\tau/2$. The density of $C_h$ is uniformly positive for every fixed $h>0$. The proof of §§6–8 therefore applies unchanged.

In particular, for any exactly matching stationary countable hidden **Markov** observation model at the ordinary single tick, condition on the hidden site of the last past observation. All past letters including that one are independent of all future letters given this site. Therefore
$$
 \boxed{\quad
 \liminf_{u\to\infty}\frac{N_\pi(e^{-u})}{u^{d/2}}
   \ \ge\ V_X\left[\tau\left(1+\frac2{b^{2/d}-1}\right)\right]^{-d/2}.
       \quad}                                                   \tag{BP21}
$$
This uses $h=1$, strictly improving the omitted-time constant in (BP16). Equivalently the best necessary tail bound proved here for such a chain is $\sum_{j>m}\pi_j\ge\exp[-(A(1)+o(1))m^{2/d}]$. Again the sum of stationary tail and observed variation error obeys this lower bound already for the indicated finite halves. No fractional step is required of the countable chain. Values $0<h<1$ give additional conclusions only if those shorter observed schedules are also matched.

## 11. A matching stationary approximation and one-record testing theorem

In the adjacent case one can fit the **whole stationary sequence** with the sharp leading constant if emissions may be attached to transitions. This is stronger than fitting the halves independently, and gives a second statistical interpretation of the coefficient.

A transition-emitting hidden model with $m$ states is specified by nonnegative matrices $A_i$ of size $m$, one per letter, whose sum is stochastic. Given state $x$, the probability of emitting $i$ and entering $y$ is $A_i(x,y)$. Ordinary state-emitting models are included. Converting a transition-emitting model to ordinary state observations costs at most $b m$ states by keeping the last emitted letter alongside the current state. This direct conversion need not preserve a sharp leading coefficient for ordinary state emissions. Section 12 supplies a different conversion for the strictly positive binary case.

Write $A=A(1)=2c(1)V_X^{-2/d}$ from (BP20). In the same models as above the following hold.

* There are stationary transition-emitting approximants with at most $m$ states for which, uniformly over all finite past words and all next letters, the conditional probability error is at most $\exp[-(A+o(1))m^{2/d}]$. Their matrices satisfy detailed balance letter by letter. No transition-emitting model with $m$ states can improve the leading exponent for this uniform prediction task.
* From **one uninterrupted record**, the minimum length $N_m$ needed to distinguish the known target from every time-homogeneous transition-emitting model with at most $m$ states, with both errors at most $1/3$, satisfies
$$
                           \log N_m\sim 2A m^{2/d}.              \tag{BP22}
$$
   Even arbitrary initial hidden distributions are allowed on the alternative side. No uniform mixing hypothesis on those alternatives is used. The lower testing bound already applies against stationary, reversible transition-emitting alternatives.

### 11.1. Symmetric transfer matrices and small projections

Let $H=K^{1/2}$ and
$$
                   T_i=H M_{f_i} H,\qquad \sum_i T_i=K.
$$
The products $T_w=T_{w_1}\cdots T_{w_j}$ give the exact word probabilities $p(w)=\langle1,T_w1\rangle$, and $T_w1=C_1 1_{[w]}$. Write $C=C_1$ for the adjacent half operator, and $P=P_m$ for the projection onto the first $m$ left singular vectors of $C$, including the unit. Put $Q=I-P$. In this section $P_m$ is a singular-space projection, **not** an energy ball. For real orthonormal left singular vectors $v_j$ there are constants $D,c_0>0$ with
$$
 \|v_j\|_\infty\le C_0(1+j)^D,\qquad
 \|H v_j\|_2\le C_0 e^{-c_0 j^{2/d}},\qquad
 \sup_w\frac{\|Q T_w1\|_2}{p(w)}
            \le \exp[-(A/2+o(1))m^{2/d}].                       \tag{BP23}
$$
The first assertion is §10's polynomial bound. For the second, the weighted tail in (BP6) with the **last** heat replaced by $H$ gives
$$
              \|H v\|_2\le e^{C_1'R^2}\|C^*v\|_2+
                                           e^{-c_1R^2}\|v\|_2 .
$$
Indeed the right inverse from §10 has projected identity, cost at most $e^{C_1'R^2}$ and tail after right multiplication by $H$ at most $e^{-\tau R^2/2+o(R^2)}$ by (BP8). Pair as in §6. Choose $R^2$ a sufficiently small fixed multiple of $j^{2/d}$ and use the adjacent singular-value asymptotic. For the last assertion in (BP23) expand the tail in $v_j$ and use $|\langle T_w1,v_j\rangle|\le p(w)\|C^*v_j\|_\infty$. The bound in §10 is the singular value times a polynomial in $j$.

Consider the compressed word matrices $P T_i P$. They fix the initial and terminal unit after summation. Since
$$
        |\langle v_j,T_i v_k\rangle|
                   \le\|H v_j\|_2\|H v_k\|_2 ,
$$
their two-variable kernel series converge absolutely uniformly, with a rapidly decreasing tail independent of the final truncation. The uncompressed $T_i$ kernels are bounded above and uniformly bounded below by a strictly positive number, by positivity of the half-step kernel and the nonzero letter integrals.

### 11.2. Positive finite implementation at additive state cost

One may implement those compressed words exactly on $m+O(1)$ states with positive transition-emission matrices and **uniform** two-sided bounds on their kernels relative to the stationary probability. Here are details to avoid assuming a positive orthogonal projection on the original space.

Take a sufficiently long fixed head $v_1=1,v_2,\ldots,v_{m_0}$ in the absolutely convergent series. Reproduce the first and second moments of the nonconstant head by a finite positive quadrature on $X$ as in PP. Give these states total probability $1-\theta$ and on them use head coordinates $v_j(x)/\sqrt{1-\theta}$ for $2\le j\le m_0$, with all higher coordinates zero. Give the other states total probability $\theta$, set the nonconstant head identically zero there, and choose $m-m_0$ centered orthonormal Fourier coordinates on $m-m_0+1$ equally weighted points, scaled by $\theta^{-1/2}$. The unit is one on all states. These vectors $w_1,\ldots,w_m$ are orthonormal for the resulting probability $\pi$.

Use at state pair $x,y$ the kernel
$$
      a_i(x,y)=\sum_{j,k\le m}
                      w_j(x)\langle v_j,T_i v_k\rangle w_k(y),
          \qquad A_i(x,y)=a_i(x,y)\pi_y .                       \tag{BP24}
$$
To see uniform positivity, first consider the head-head restriction before the factors $(1-\theta)^{-1/2}$. If both states are quadrature points, these are the ordinary $T_i$ kernels up to a uniformly small tail. For just one quadrature state they are the ordinary kernel averaged over the other argument up to that tail, and for neither they are simply $p(i)$. Choose $\theta$ small enough that scaling the head perturbs these values by less than one quarter of a common positive lower bound. This choice is uniform in the head length by absolute convergence. Then choose the head length large enough that both the omitted tails and their replacements using the high coordinates, bounded by $\sqrt{2/\theta}$, cost less than another quarter. These choices remain fixed as $m$ grows. Thus $0<c\le a_i(x,y)\le C'<\infty$ uniformly in $m$ and all labels. The summed matrices have row sums one because $\sum_i T_i=K$ and $K1=1$. Symmetry gives stationarity and detailed balance. Orthonormality gives the exact stationary words
$$
                 p_m(w)=\langle1,T_{w_1}P T_{w_2}
                                    \cdots P T_{w_j}1\rangle .
$$
The number of sites is $m$ plus a fixed constant. Decreasing the truncation by that constant makes the final size at most $m$ without changing any leading exponent.

### 11.3. Uniform next-letter accuracy

For every nonempty word write $T_w=H R_w H$ where $R_w=M_{f_{w_1}}K\cdots K M_{f_{w_j}}$ has $\langle1,R_w1\rangle=p(w)$. Put $\epsilon_m=\exp[-(A/2+o(1))m^{2/d}]$ for the final bound of (BP23). The first two estimates of (BP23) imply
$$
                    \|H Q\|_{2\to\infty}\le e^{-c_2m^{2/d}}
$$
for some $c_2>0$. For example first derive the second estimate for $K^{1/4}v_j$ by Cauchy–Schwarz and $\|v_j\|=1$, then apply the bounded smoothing $K^{1/4}:L^2\to C(X)$ and sum squares. Since $R_w$ preserves positivity, this gives
$$
           \|Q T_w Q\|\le e^{-2c_2m^{2/d}}p(w).
$$
The two possible endpoint bounds $\|Q T_w1\|,\|Q T_w^*1\|\le\epsilon_m p(w)$ hold by reversing the word and stationarity. Also $p(uv)\ge c_3p(u)p(v)$ for any two consecutive words, by the positive lower bound at the original whole tick.

In the exact expression for $p_m(w)$ expand each interior projection as $I-Q$. For $j\ge1$ inserted copies of $Q$, one term factors at its two ends into projected columns and between them into $j-1$ compressed blocks. Relative to $p(w)$ its absolute value is at most
$$
              c_3^{-j}\epsilon_m^2 e^{-2c_2(j-1)m^{2/d}} .
$$
Summing over positions for words of length at most $C_4 m^{2/d}+1$, with any fixed $C_4$, gives
$$
          \sup_{1\le |w|\le C_4m^{2/d}+1}
               \left|\frac{p_m(w)}{p(w)}-1\right|
                          \le \exp[-(A+o(1))m^{2/d}] .           \tag{BP25}
$$
For instance use $\binom nj\le n^j$ and a geometric sum. Taking ratios gives the required next-letter estimate for those lengths.

To remove the length bound, both models forget their past uniformly exponentially fast. Here this follows directly from the bounds $c\le a_i\le C'$ and their continuum counterparts on $T_i$. After one common letter, normalized forward densities relative to the corresponding stationary probabilities are bounded above and below uniformly. For every further letter the unnormalized ratio of the two propagated densities at each output state is an average of the old ratio against weights minorizing $c/C'$ times the normalized second density, independently of the output state. Thus the range of the ratio contracts by at most $1-c/C'$ at each step without dropping its lower bound. Normalizing at the end gives uniform exponential forgetting of the next-letter distribution from any initial probability. Taking the last $\lceil C_4m^{2/d}\rceil$ letters with $C_4$ sufficiently large proves the estimate for every finite history.

The exponent is optimal. Any time-homogeneous transition-emitting hidden model with at most $m$ states gives a joint table of two adjacent blocks of rank at most $m$, by splitting at the hidden site between the blocks. The lower test of §10 places this table at variation distance at least $\exp[-(A+o(1))m^{2/d}]$ from the target for two blocks of length $O(\log m)$. A uniform conditional probability error throughout those histories would upper bound this distance by that error times $O(b\log m)$, by telescoping the successive conditional laws. This gives the converse.

### 11.4. One-record testing, even with slowly mixing alternatives

For the lower bound in (BP22), every conditional distribution of the fitted positive model has probabilities bounded below uniformly in $m$ by §11.2. By the elementary bound of relative entropy by chi-squared divergence and the uniform error just proved, the relative entropy from the target through $N$ consecutive observations to this alternative is at most
$$
                        N\exp[-(2A+o(1))m^{2/d}]
$$
by the chain rule. Hence if $\log N\le(2A-\eta)m^{2/d}$ for fixed $\eta>0$, their variation distance tends to zero by the entropy inequality. This rules out testing at that length.

For the upper bound divide the record into $n$ disjoint blocks of $2L$ letters, each split into its first and last $L$ letters. Take $L=O(\log m)$ as above, so the number $b^{2L}$ of cells is polynomial in $m$. Under the stationary target, the empirical table is within expected variation $O(b^{2L}/\sqrt n)$ of the true two-block probability. Indeed each cell indicator has bounded variance and a uniformly summable covariance bound across blocks by the original state-chain minorization. Consecutive blocks need only the trivial bound.

Under **any** alternative let $U_j,V_j$ be the two observed halves of block $j$, and let $Z_j$ be the hidden site at its midpoint. Write $q_z(v)$ for the law of the next $L$ letters from $z$. For each cell $(u,v)$ the variables
$$
                   1_{\{U_j=u\}}
                         \big(1_{\{V_j=v\}}-q_{Z_j}(v)\big)
$$
have conditional mean zero given the whole observation and hidden history through the midpoint. They are bounded and orthogonal across different blocks, since the earlier block is then fully known. Consequently the empirical table differs, in expected variation $O(b^{2L}/\sqrt n)$, from the **random** matrix
$$
                  \frac1n\sum_{j=1}^n
                            1_{\{U_j=u\}}q_{Z_j}(v) .
$$
This matrix has rank at most $m$ in every outcome, by grouping the summands by $Z_j$. No law of large numbers for the hidden-state occupancies is needed.

The distance from the true target table to every such matrix is at least the separation from §10. Test the empirical distance to the known target at half that separation. Markov's inequality gives both error bounds for any fixed $\eta>0$ and $\log n\ge(2A+\eta)m^{2/d}$ for large $m$. The $2L$ conversion factor is negligible in this logarithmic estimate. This proves (BP22).

These comparisons distinguish the model conventions. The lower approximation obstruction and upper statistical test apply to ordinary state emissions too. The matching finite construction uses transition emissions. It is an approximation at the predicted exponential accuracy, not a finite or countable exact state realization with specified jumps.


## 12. No state-count loss for strictly positive binary observations

For $b=2$ and $\delta\le f\le1-\delta$ for some $\delta>0$, the conclusions of §11, including the sharp coefficient in (BP22), hold with **ordinary state emissions** and reversible stationary approximants. The construction below even gives nonnegative spectrum for the transition. It uses a small number of additional rows to realize a binary effect while preserving prescribed low-frequency values. The state count is $m+o(m)$ for compression rank $m$, sufficient for all the leading constants.

### 12.1. A diagonal compression with two missing moments

We first prove a finite-dimensional lemma. Given $0<\gamma<1/2$ and a real symmetric $n\times n$ matrix $D$ with $\gamma I\le D\le(1-\gamma)I$, there are a probability vector $\rho$ on $n+o(n)$ points, numbers $0\le d_j\le1$, and an ordinary Euclidean isometry $V$ of $\mathbb R^n$ into the point-coordinate space with
$$
 \begin{gathered}
  \sum_j\rho_j d_j=1/2,\qquad
  V^*\sqrt\rho=V^*\operatorname{diag}(d)\sqrt\rho=0,\\
  V^*\operatorname{diag}(d)V=D,\qquad
                         \min_j\rho_j\ge c_\gamma (1+n)^{-3}.
 \end{gathered}                                                  \tag{BP26}
$$
The little-oh term and the probability bound are uniform in the spectrum, including multiplicities and arbitrarily close eigenvalues.

Diagonalize $D$. Group its eigenvalues into packets of increasing size with the following property. In each packet of size $k$ there is $\alpha\in[\gamma,1-\gamma]$ such that the entries are all $\alpha$, or all on one side of $\alpha$ with successive nonzero distances from $\alpha$ increasing by factors at least two. Repetition-free packets of the latter type can be found in any large list of distinct real numbers. Given $N$ distinct points keep the more populated half of their range and iterate, choosing a final point $\alpha$ in the nested intervals. At each earlier step select the endpoint of the current range farthest from this final point. Its distance is between half and all of that range. Each range is at most half its predecessor, so taking alternate steps separates the distances by factors of at least two. Keep a single side by pigeonhole. The procedure can be run for $\lfloor\log_2 N\rfloor$ steps, since at stage $j$ at least $N2^{-j}$ points remain. For a list with repetitions, while at least $\sqrt n$ entries remain either one multiplicity or the number of distinct entries is at least $n^{1/4}$. Thus we may repeatedly remove packets of size $\lfloor c\log(2+n)\rfloor$ for a sufficiently small absolute $c$, finishing with at most $\sqrt n$ singletons. For small $n$ simply use singletons. The number of packets is $o(n)$.

Within a constant packet put $k+1$ equally weighted sites of common value $\alpha$ and embed into their centered subspace. For a geometric packet, reversing $d\mapsto1-d$ if necessary, assume all target values $\lambda_j$ lie strictly above $\alpha$, in increasing order. Take $k$ free entries $x_j$ and two anchors of values $\alpha,1$. Give free entries identical weights $t=\epsilon/k$ and each anchor weight $a=(1-\epsilon)/2$. We first solve the compression problem before adjusting the mean. For a vector with free coordinates $z_j$, choose anchor coordinates
$$
 -\sqrt{t/a}\sum_j\frac{1-x_j}{1-\alpha}z_j,
                 \qquad
 -\sqrt{t/a}\sum_j\frac{x_j-\alpha}{1-\alpha}z_j .
$$
The graph is orthogonal to both $\sqrt\rho$ and $\operatorname{diag}(d)\sqrt\rho$ on this packet by the two linear identities. Its squared norm lies between $|z|^2$ and $(1+C\epsilon)|z|^2$. Its quadratic form for $\operatorname{diag}(d)-\alpha I$ lies between
$$
                 \sum_j (x_j-\alpha)z_j^2
        \quad\text{and}\quad (1+C\epsilon)\sum_j (x_j-\alpha)z_j^2 .
$$
Indeed the only extra term is $(t/a)(\sum_j(x_j-\alpha)z_j)^2/(1-\alpha)$ and Cauchy–Schwarz gives the bound. These estimates hold for $\alpha<x_j<1$ and $\epsilon<1/2$, with an absolute $C$.

Consequently by the min-max formula the ordered eigenvalues $r_j(x)$ of the isometric compression satisfy
$$
       (x_j-\alpha)/(1+C\epsilon)\le r_j(x)-\alpha
                             \le(1+C\epsilon)(x_j-\alpha)
$$
for ordered $x$. They are continuous by the graph formula followed by orthonormalization. Restrict $x_j-\alpha$ to $[(1-\zeta)(\lambda_j-\alpha),(1+\zeta)(\lambda_j-\alpha)]$ for fixed $0<\zeta<\min(1/4,\gamma/2)$. These boxes preserve order and stay inside the allowed interval. Take $\epsilon$ small enough that $r_j-\lambda_j$ is strictly negative on the lower face and strictly positive on the upper face for every $j$. A common zero follows by applying Brouwer's theorem to the map $x\mapsto x+\lambda-r(x)$ clipped to the box: a fixed point cannot be on its boundary. Choose an orthonormal eigenbasis of the compression. This realizes the desired packet with both orthogonality conditions.

Finally give each packet construction just half of its original unit mass, and add two zero-coordinate rows with values zero and one to make the mean $1/2$. If the original mean was $a_0$, their masses are $a_0/2,(1-a_0)/2$ respectively. Both are bounded below in terms of $\gamma$ by the original anchors or the constant value. Zero-coordinate rows mean that the isometry has zero entries there; the two orthogonality conditions are unchanged. Give the finished packets total masses proportional to their sizes and take the direct sum. Each costs at most four extra points and its smallest probability before the final scaling is at least $c_\gamma/k$. This even gives a bound of order $1/n$ globally. Orthogonal conjugation puts back the original matrix $D$. This proves (BP26).

### 12.2. Head and tail for the binary effect

Keep the spectral compression $P=P_m$ of §11. Write $U=H|_{\operatorname{ran}P}$ and $W=H\operatorname{ran}P$. The latter is an $m$-dimensional subspace containing the constant. On $W$ use the positive transition operator
$$
             K_W=UU^*=H P H|_W
$$
and effects $E_+,E_-$ equal to the orthogonal compressions of multiplication by $f,1-f$. They sum to $I$ and both dominate $\delta I$. The connection with the compressed words is exact:
$$
                P T_i P=U^* E_i U\quad\text{on }\operatorname{ran}P .
$$
Since $U1=1$ and $U^*1=1$, the compressed probabilities from §11 are therefore the word expressions on $W$ with state effects $E_i$ separated by $K_W$.

We describe a unital isometry $J:W\to L^2(\pi)$ with
$$
             J^* M_d J=E_+,\qquad 0\le d\le1,
             \qquad J K_W J^*\text{ entrywise positive}.          \tag{BP27}
$$
For the moment decompose $W=L_0\oplus L_1$ into a head of dimension $h=O((\log m)^D)$ containing $1$ and its orthogonal complement. The choice of $L_0$ below has an orthonormal basis starting at $1$ with evaluation vectors $u(x)$ of norm $O((\log m)^D)$. Let $e$ be the constant coordinate in this basis. For each sign write
$$
       E_i=\begin{pmatrix}A_i&B_i\\ B_i^*&F_i\end{pmatrix},
       \qquad
       A_i'=A_i-\tfrac{\xi}2 ee^*,\qquad \xi=m^{-1/2}.
$$
For large $m$, subtracting the displayed head term from the whole effect leaves it at least $\delta I/2$. The two Schur complements
$$
                 S_i=F_i-B_i^*(A_i')^{-1}B_i
$$
thus satisfy $S_i\ge\delta I/2$, by minimizing the quadratic form in the head coordinate. Put $S=S_++S_-$, so $\delta I\le S\le I$.

For each sign take a positive quadrature of $u(x)u(x)^*$ with respect to $f_i\,d\mu$, where $f_+=f$, $f_-=1-f$. This uses at most $1+h(h+1)/2$ points by the finite convex hull theorem and gives a row matrix $R_i$ of evaluation rows times square roots of the quadrature masses with $R_i^*R_i=A_i$. Put
$$
      R_i'=R_i A_i^{-1/2}(A_i')^{1/2},\qquad
      Y_i=\big[R_i'\ ,\ R_i'(A_i')^{-1}B_i\big].
$$
These are ordinary Euclidean rows, with masses defined as the squares of their constant coordinates and deterministic sign $i$. Those coordinates are positive: the head matrix correction differs from identity by $O_\delta(\xi)$ by the positive spectral lower bound, while $\|u(x)\|$ is polylogarithmic. After division by the constant coordinate, the head row differs from $u(x)^*$ by $O_\delta(\xi(1+\|u(x)\|)^2)$ and the full row norm is polylogarithmic. Direct multiplication gives
$$
             Y_i^*Y_i=
          \begin{pmatrix}A_i'&B_i\\B_i^*&F_i-S_i\end{pmatrix}.
$$

For the other states use (BP26) on $S^{-1/2}S_+S^{-1/2}$, which lies between $\delta I/2$ and $(1-\delta/2)I$. Use site masses $\xi\rho_j$, plus probability $d_j$, and ordinary Euclidean row matrix
$$
                 Y_0=\big[\sqrt\xi\,\sqrt\rho\ e^*
                                  \ ,\ V S^{1/2}\big].
$$
These rows, weighted by their plus or minus probabilities in the Gram calculation, supply exactly the missing block diagonal terms $\xi ee^*/2$ and $S_i$, by (BP26). Their normalized head evaluations are exactly $e^*$ and their full normalized row norms are bounded by $O_\delta(m^{7/4})$ using the weaker displayed probability bound of (BP26). In particular the site probabilities over all three row matrices sum to one, by their total constant Gram entry. Division of each Euclidean row by its constant coordinate gives the unital isometry $J$ satisfying the two compression identities. The total number of rows is $m-h+o(m)+O(h^2)=m+o(m)$.

### 12.3. Positivity from a slowly growing low-frequency space

Take $r=\sqrt{C_*\log m}$ for a sufficiently large fixed $C_*$. Write $P_r^{\rm en}$ for the energy ball of frequency $r$ and $\varphi_1=1,\ldots,\varphi_h$ for its orthonormal basis of eigenfunctions of energies $\lambda_j$. As a map on this ball,
$$
                    Y=H P H^{-1}|_{\operatorname{ran}P_r^{\rm en}}
$$
has range in $W$. Its difference from inclusion is $-H Q H^{-1}$ there, of $2\to\infty$ norm at most
$\exp[-c_2m^{2/d}+\tau r^2/2]$ by §11.3. It fixes $1$ and preserves the mean. Orthonormalize by $Y(Y^*Y)^{-1/2}$ to obtain an isometry $Y'$ with the same properties and an exponentially small $2\to\infty$ difference from inclusion. Indeed $Y^*Y-I$ is exponentially small in operator norm, and the inclusion's evaluation norm is polynomial in $r$ by elliptic bounds. Use $L_0=\operatorname{ran}Y'$ with basis $Y'\varphi_j$. These are the required polylogarithmically bounded head rows.

On $W$ the operator $K_W$ differs from
$$
                   \sum_{j\le h} e^{-\tau\lambda_j}
                             (Y'\varphi_j)\otimes(Y'\varphi_j)
$$
in operator norm by at most $e^{-\tau r^2}+O(e^{-c_4m^{2/d}})$ for some $c_4>0$. In fact $H P H$ differs from $K$ by $H Q H$ on the whole space, the heat truncation error is $e^{-\tau r^2}$, and the isometric substitution costs an exponentially small amount. After applying $J$ to both sides, the induced **kernel** error at any two sites is at most this norm bound times the product of their normalized full row norms. It tends uniformly to zero for large enough $C_*$. The remaining head kernel differs uniformly by $o(1)$ from the ordinary heat kernel at two quadrature points, or its average in one or both variables when the corresponding head is $e^*$. Indeed the head-row modification is $m^{-1/2}$ times a polylogarithm and the original heat series converges uniformly. All comparisons have a common strictly positive lower bound. This proves (BP27).

The state transition $J K_W J^*$ has row sums one, is reversible, and is positive semidefinite. Its binary state emissions $d,1-d$ give exactly the stationary compressed words, by iterating (BP27) and using the unit. The number of states is $m+O(m/\log m)+O((\log m)^{2D})$ by the packet construction. Reducing the compression rank by a relative $o(1)$ therefore meets any large prescribed state budget with the original leading exponent. Equation (BP25), the uniform conditional error and the lower testing bound transfer because the words are identical to those of the strictly positive transition-emitting implementation. This finishes the binary state-emission conclusion.
