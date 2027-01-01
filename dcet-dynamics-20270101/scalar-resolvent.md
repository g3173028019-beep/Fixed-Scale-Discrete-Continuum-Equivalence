# Ordinary resolvents of one fixed smooth scalar seed

For a smooth self-map \(T\) of a closed Riemannian \(d\)-manifold \(M\),
write \(h=h_{\rm top}(T)\) and \(U f=f\circ T\). Keep the time step
fixed. Consider the ordinary discounted sum
\[
 R_a f=(I-e^{-a}U)^{-1}f
       =\sum_{n\ge0} e^{-an} f\circ T^n,\qquad a>0 .
\]

One scalar seed \(f\) is evaluated by the same rule at all times.
No independent temporal weights are needed. The choice made here is a
probability law on smooth functions of the state, independent of \(T\).

Orbit delays of \(R_a f\) give the same graph dimension as one reading,
since
\[
 (R_a f)(T^j x)
 =e^{aj}\left((R_a f)(x)-\sum_{n<j}e^{-an} f(T^n x)\right).
\]
All further coordinates in this formula are linear combinations of the
first and smooth functions of \(x\). Instead use the ordinary resolvent
repeatedly, evaluate it at distinct discounts, or change its fixed kernel
slightly to obtain one function of \(x\) whose time delays do suffice.

## SR1. The theorem

There is a centered Gaussian probability law on \(C^\infty(M,\mathbb R)\)
with the following property. Fix any smooth \(T\), any
\(f_0\in C^\infty(M,\mathbb R)\), and draw \(f=f_0+g\) from this translated
law. For any prescribed countable collection of the tests below, almost
surely all the claimed conclusions hold simultaneously.

* **One discount.** Take \(F=(R_a f,R_a^2 f,\ldots,R_a^k f)\).
  Here \(R_a^j\) denotes operator powers on \(C^0\), so these are ordinary
  discounted sums of previous outputs. Equivalently use the value and
  first \(k-1\) derivatives with respect to \(a\) of the scalar function
  \((a,x)\mapsto R_a f(x)\) at this same \(a\). Set \(a_-=a_+=a\).
* **Distinct discounts.** Take \(F=(R_{a_1} f,\ldots,R_{a_k} f)\) with
  distinct positive \(a_i\). Put \(a_-=\min_i a_i,\ a_+=\max_i a_i\).
* **One real function of space.** Set
  \[
  V_a(x)=\sum_{n\ge0}\frac{e^{-an}}{n+1}f(T^n x)
  =e^a\int_0^{e^{-a}}(I-tU)^{-1} f(x)\,dt .
  \tag{SR0}
  \]
  Take \(F=(V_a,V_a\circ T,\ldots,V_a\circ T^{k-1})\) and
  \(a_-=a_+=a\). The integration is in a scalar discount parameter.
  The map is iterated only at integer times.

Let \(D_a,s_a\) be the full orbit metric and its Hausdorff dimension
from [readings](readings.md), and put \(B=\log\max(2,\operatorname{Lip}T)\).
Then
\[
 \max\{d,\min(k,h/a_+)\}
 \le \dim_H\operatorname{graph} F
 \le s_{a_-}\le d+h/a_- .
 \tag{SR1}
\]
When \(h>k a_+\) one has the stronger estimate
\[
 \dim_H\operatorname{graph} F\ge
      k+\frac{h-k a_+}{B}>k .
 \tag{SR2}
\]
One may replace \(B\) in (SR2) by the positive maximal growth exponent
\(\log G(T)\), where \(G(T)=\lim_n\|DT^n\|_\infty^{1/n}\).
The right side of (SR1) holds deterministically for every smooth \(f\).

Thus \(d\) readings at a sufficiently small positive discount rate detect
positive entropy by graph dimension strictly above \(d\). For a fixed
countable experiment use the sequence \(a=1/n\). Moreover
\[
 h=\lim_{n\to\infty}\frac1n\dim_H
 \operatorname{graph}(R_{1/n} f,\ldots,R_{1/n}^{\,n^2} f).
 \tag{SR3}
\]
The same limit uses the \(n^2\) ordinary values at
\(a_{n,j}=1/n+j/n^4,\ 0\le j<n^2\), or the first \(n^2\) time delays
of \(V_{1/n}\). These claims follow by squeezing (SR1),
since \(h<\infty\). These tests require no prescribed identification
of different iterates of \(T\). They do require the stated scalar
response as a function of discount or the stated list of outputs.
For (SR0) the detection test itself can be applied without knowing
the map. With \(\mathcal J_d\) of [readings, D3](readings.md),
\[
 h>0\quad\Longleftrightarrow\quad
 \mathcal J_d(V_{1/n})>d\quad\text{for some positive integer }n .
\]
The actual delays witness the positive direction. The zero direction
is the deterministic upper bound there, valid simultaneously over
all smooth reparametrizations. No temporal randomness is used.

## SR2. The law and the upper bound

At every sufficiently large integer \(l\), put \(r_l=2^{-l}\) and
take an \(r_l/8\)-net of at most \(C r_l^{-d}\) points \(z\).
At each point take two smooth bumps \(b_{l,z,\tau}\) of radii
\(\tau r_l\), \(\tau=1,4\), equal to one on the concentric half-ball,
between zero and one everywhere and supported in the given ball.
Normal coordinates give bounds \(C_j r_l^{-j}\) on their \(C^j\) norms.
Set
\[
 g=\sum_{l,z,\tau} e^{-l^2}\,\xi_{l,z,\tau}\, b_{l,z,\tau}
 \tag{SR4}
\]
with independent standard real Gaussian coefficients. The expected sum
of the \(C^j\) norms is finite for each \(j\), giving simultaneous
almost sure smooth convergence. This law depends on the state manifold
and the chosen nets, with no dependence on the map, the discount or its
entropy.

For the power readings and the derivatives respectively,
\[
 R_a^j f=\sum_{n\ge0}\binom{n+j-1}{j-1}e^{-an}f(T^n x),\qquad
 (-\partial_a)^j R_a f=\sum_{n\ge0}n^j e^{-an} f(T^n x).
\]
Products and termwise differentiation converge on every compact
positive discount interval. The two lists up to order \(k-1\) in
the polynomial weights differ by a fixed invertible linear map.
For every test the coefficients have size
\(O((1+n)^k e^{-a_- n})\). Lipschitz interpolation as in
[readings, D2](readings.md) shows the graph map is Hölder of every
order below one from \(D_{a_-}\). This proves the upper bound. It
remains to consider \(h>0\).

## SR3. Orbit segments with few close self-returns

Fix \(0<H<h\). There is an ergodic invariant probability \(\mu\)
and a finite partition \(\mathcal P\) of positive symbolic entropy
\(h_{\mathcal P}>H\) whose boundary collar has
\[
 \mu\{x:\rho(x,\partial\mathcal P)\le t\}\le C t^{1/2}
 \tag{SR5}
\]
for small \(t\), with \(\rho\) the Riemannian distance. Choose \(\mu\)
and a finite partition of entropy above \(H\) by the variational
principle and ergodic decomposition. Take disjoint compact cores of
its atoms losing arbitrarily little mass. A sufficiently fine partition
by finitely many metric balls in fixed order allows prediction of the
old label from the new one off the discarded set. If the error is
\(\delta\) and the old alphabet has size \(b\), the conditional entropy
is at most \(H_{\rm bin}(\delta)+\delta\log b\) by first recording the
error indicator. This also bounds the loss of entropy rate. The radii
of the covering balls can vary in small intervals. Almost every such
radius satisfies (SR5) for its sphere, by integrating the collar mass
over radii to get \(O(t)\), then using Markov's inequality and
Borel–Cantelli at dyadic \(t\). A finite union retains the bound.

Write \(x_i=T^i x\) and choose
\[
 l_N=\lceil(\log(N+2))^2\rceil,\qquad r_N^*=2^{-l_N}.
\]
Call \(0\le i\le2N\) bad if \(\rho(x_i,x_j)\le20r_N^*\)
for another \(0\le j\le2N\). Then
\[
 \#\{\text{bad indices}\}=o(N)\quad\text{for }\mu\text{-almost every }x .
 \tag{SR6}
\]

Indeed by invariance, (SR5) and Borel–Cantelli, eventually the first
\(3N+1\) iterates all avoid the collar of width \(\sqrt{r_N^*}\).
A close pair with \(i<j\) therefore gives identical partition words of
length
\[
 m_N=\left\lfloor\frac{l_N\log2}{4B}\right\rfloor
\]
at \(i,j\). Throughout those words the distance is at most
\(20r_N^* e^{Bm_N}<\sqrt{r_N^*}\). Let \(R_l\) be the first positive
return time of the length-\(l\) initial word of the stationary process.
The [Wyner–Ziv and Ornstein–Weiss recurrence theorem](https://math.huji.ac.il/~mhochman/preprints/recurrence-densities.pdf)
gives \(\log R_l/l\to h_{\mathcal P}\) almost surely in natural units.
For \(0<c<h_{\mathcal P}\) let
\(A_m=\{\exists l\ge m:R_l\le e^{cl}\}\), of measure decreasing to zero.
Since \(2N\le e^{c m_N}\) eventually, every earlier index of a close
pair satisfies \(x_i\in A_m\) for all sufficiently large \(N\) at
fixed \(m\). The ergodic theorem, then \(m\to\infty\), bounds their
number by \(o(N)\).

The remaining bad indices have no later neighbor. They are thus
pairwise separated by \(20r_N^*\), each lying in a ball of that
radius about one of the earlier indices. A uniform packing bound on a
compact Riemannian manifold gives (SR6). This argument needs no
mixing rate. It controls the fraction of close returns, without assuming
that the shortest return distance has a prescribed decay rate.

**Many distinct synchronous values.** There are \(\eta,\delta_0>0\),
a positive-measure set \(E\) and a threshold \(N_0\) such that for
\(\nu=\mu|_E/\mu(E)\), every \(x\in E\) and all \(N\ge N_0\),
\[
 \nu\{y\in E:\#\{i<N:\rho(x_i,y_i)>\delta_0\}<\eta N\}
 \le C e^{-HN}.
 \tag{SR7}
\]
Also every point in \(E\) has at most \(\eta N/8\) bad indices through
\(2N\) at those \(N\). To see this take \(\eta\) small enough that the
number of length-\(N\) words differing from any one word at no more
than \(2\eta N\) positions is at most \(e^{\epsilon N}\), for a chosen
\(\epsilon<(h_{\mathcal P}-H)/3\). This follows from the binomial bound.
Choose \(\delta_0\) with collar mass less than \(\eta/2\). By (SR6),
the ergodic theorem and Shannon–McMillan–Breiman, restrict to one set
\(E\) of positive measure on which for all \(N\ge N_0\) the stated
bad-index bound holds, fewer than \(\eta N\) visits are in the collar,
and each initial partition word there has \(\mu\)-mass at most
\(e^{-N(h_{\mathcal P}-\epsilon)}\). Each pair in (SR7) differs at
at most \(2\eta N\) symbols, proving the estimate.

## SR4. Why cancellation across different times does not destroy rank

Fix a real unit combination of the \(k\) outputs. Write \(w_i\) for its
weight at time \(i\). There is a set of at most \(C\) exceptional
nonnegative integers, depending on that combination but with **uniform**
cardinality bound, outside which
\[
 |w_i|\ge c(1+N)^{-2k}e^{-a_+N}\quad(0\le i<N),
 \qquad
 |w_i-w_j|\ge c(1+N)^{-2k}e^{-a_+N}
 \tag{SR8}
\]
whenever \(i<N,\ j\ne i\), and both indices are nonexceptional.

For powers, \(w_i=e^{-ai}P(i)\) with \(\deg P\le k-1\) and monomial
coefficient norm bounded above and below by positive constants. This is
just a change from the binomial basis. Delete the integers within distance
\(K>1+2(k-1)/a\) of the real part of any complex zero. For a remaining
integer \(i\), each root \(z\) has \(|i-z|\ge K\) and
\[
 |i-z|\ge c(1+|z|)/(1+i).
\]
The leading modulus times the product of \(1+|z|\) dominates the largest
coefficient, which proves the first bound. For \(j>i\),
\[
 \frac{|w_j|}{|w_i|}
 \le e^{-a(j-i)}(1+(j-i)/K)^{k-1}
 \le e^{-a(j-i)/2}.
\]
Apply this from the earlier remaining time to prove the second bound.

For distinct discounts, \(w_i=\sum_l c_l e^{-a_l i}\). Ignore zero
coefficients and set \(M_i=\max_l |c_l| e^{-a_l i}\).
Choose \(\delta>0\) with \(1-\delta>(1+\delta)e^{-a_-}\).
Delete all integers where any two nonzero term moduli have ratio
between \(\delta/k\) and \(k/\delta\). This costs a bounded number
of integers per pair, since their log ratio is affine of fixed nonzero
slope. At the remaining indices
\((1-\delta)M_i\le|w_i|\le(1+\delta)M_i\). Now
\(M_j\le e^{-a_-(j-i)}M_i\) for \(j>i\), while
\(M_i\ge k^{-1/2}e^{-a_+i}\). Thus both quantities in (SR8) are even
bounded below by \(c M_N\) for distinct discounts.

For the delayed readings in (SR0), delete \(i<k-1\). At the other
times the weight of a unit combination is
\[
 w_i=e^{-ai}\sum_{j=0}^{k-1}\frac{c_j e^{aj}}{i-j+1}
     =e^{-ai}\frac{P(i)}{\prod_{j=0}^{k-1}(i-j+1)}.
\]
The numerator polynomial has degree at most \(k-1\), and its coefficient
norm is bounded above and below as in the power case. Indeed evaluation
at the \(k\) distinct poles \(i=j-1\) recovers each \(c_j\) times a
nonzero constant. This is the elementary Cauchy matrix argument.
The denominator is positive and increasing at the retained integers.
It only improves the ratio bound above and costs at most \((N+1)^k\)
in the first estimate. This proves (SR8) also for these delays.

**Covariance.** Fix \(x,y\in E\) with at least \(\eta N\) mismatches
as counted in (SR7). Among their mismatching indices \(i<N\) remove
bad indices of \(x\). Remove also indices whose \(x_i\) is within
\(6r_N^*\) of a bad \(y_j,\ j\le2N\). Each bad \(y_j\) can remove only
one remaining \(x_i\), since these are mutually more than \(20r_N^*\)
apart. Thus at least \(3\eta N/4\) indices still remain. Each has at most
one \(y_j\) within \(6r_N^*\), and any such correspondence is injective.
It is never the synchronous index \(j=i\), by the mismatch condition
for large \(N\). Remove the exceptional \(i\) and any indices matched
to exceptional \(j\) in (SR8). For sufficiently large \(N\) there is
still an index left for this combination.

Choose a center \(z\) of the net at scale \(l_N\) within \(r_N^*/8\)
of that \(x_i\). Use the bump of radius \(r_N^*\) unless there is
some \(y_j\), \(j\le2N\), at distance at most \(r_N^*\) from \(z\).
In the latter case use radius \(4r_N^*\), so this \(y_j\) too is on
the plateau. Among both segments through \(2N\) the selected bump thus
takes value one at \(x_i\), possibly also at \(y_j\), and zero everywhere
else. This choice of two radii prevents partial cancellation by the
transition region of a bump. The weighted difference on the selected
bump is exactly \(w_i\) or \(w_i-w_j\) through time \(2N\).

In the power and delayed cases the remaining absolute tail is at most
\(C(1+N)^k e^{-2aN}\), negligible in (SR8). In the distinct-discount
case use the sharper bound \(C M_N e^{-a_- N}\), negligible compared
with \(c M_N\) even for widely separated discounts. Since the chosen
bump has its own independent Gaussian coefficient of size
\(e^{-l_N^2}=e^{-o(N)}\), the variance of every real unit combination
of the increment \(F(x)-F(y)\) is at least
\[
 \exp(-2a_+N-o(N)).
 \tag{SR9}
\]
The bump can depend on the unit combination and on the two orbits.
The lower bound is uniform in all three. In particular (SR9) bounds
the least eigenvalue of the joint covariance matrix. A deterministic
smooth shift of the Gaussian seed translates the mean and leaves
the bound unchanged.

## SR5. From the estimates to dimension

Enlarge \(N_0\) to absorb the uniform thresholds of SR4. Let \(N(x,y)\)
be the first \(N\ge N_0\) with at least \(\eta N\) mismatches as in
(SR7). Then
\[
 (\nu\times\nu)\{N(x,y)>n\}\le C e^{-Hn}\qquad(n\ge N_0).
\]
Indeed failure by time \(n\) implies failure at \(n\). In particular
\(N\) is finite almost everywhere. At this first success an iterate
before \(N\) separates \(x,y\) by at least \(\delta_0\), so their initial
distance \(R\) satisfies \(R\ge\delta_0 e^{-BN}\). In this last estimate
one may instead use any \(B'>\log G(T)\), with a changed positive
constant, from the uniform derivative bound
\(\|DT^j\|\le C_{B'}e^{B'j}\). Positive entropy implies \(G(T)>1\)
by the Lipschitz entropy bound applied to powers.

For graph distance \(Z\) in the maximum metric, (SR9) and the Gaussian
density bound give, with \(N=N(x,y)\),
\[
 \Pr\{Z\le t\}\le\mathbf 1_{t\ge R}
       \min(1,C t^k e^{k a_+N+o(N)}).
\]
For \(0<s<k\), split the integral of \(s t^{-s-1}\Pr\{Z\le t\}\)
where the two bounds meet. For \(s>k\), integrate the second bound
from \(R\). The two expected negative moments are bounded respectively
by
\[
 C_s e^{s a_+ N+o(N)},\qquad
 C_s e^{[k a_++(s-k)B]N+o(N)} .
\]
Integrating in \(\nu\times\nu\) gives finite expected graph energy
whenever the displayed exponent is strictly below \(H\). The
Hausdorff energy criterion, followed by countable approximations
\(H\uparrow h\) and \(B'\downarrow\log G(T)\), proves (SR1) and (SR2).
No endpoint energy or moment at \(s=k\) is needed.

## SR6. What is sharp

The example in [readings, D4](readings.md) applies to each family here.
The powers and discount derivatives have only polynomial factors in
their coefficients. The delayed readings in (SR0) are smooth
precompositions of a series with bounded spatial \(C^1\) probes.
Thus \(k<d\) cannot detect all positive-entropy maps by these graph
dimensions, for any smooth scalar seed. On that same example even
arbitrarily many orbit delays of the unmodified \(R_a f\) give only
dimension \(d\), by the opening identity and the one-reading bound
for \(d\ge2\). The factor \(1/(n+1)\) in (SR0) changes this conclusion
without changing the exponential discount rate.

The Gaussian construction proves a statement for each fixed system,
simultaneously for the prescribed countable family of measurements.
It gives one law chosen before the dynamics, and does not require a
particular trajectory as input to that law. It does not claim a single
sample succeeds simultaneously for every smooth system. Nor does it
give the exact dimension \(s_a\) when \(s_a\) is strictly larger than
\(h/a\). The entropy limit uses the interval between these two bounds.

## SR7. An ergodic lower bound and the exact nonlinear pressure law

The argument admits a more precise form. For an ergodic invariant
probability \(\mu\) write \(h_\mu\) for its entropy and
\[
 \chi_\mu^+=\inf_{p\ge1}\frac1p
   \int\log\max(1,\|DT^p(x)\|)\,d\mu(x).
\]
This is the nonnegative part of the largest Lyapunov exponent by
subadditivity. For any of the three tests, almost surely
\[
 \dim_H\operatorname{graph} F\ \ge\
 \sup_{\mu\ {\rm ergodic}}
 \begin{cases}
 h_\mu/a_+, & h_\mu\le k a_+,\\
 k+(h_\mu-k a_+)/\chi_\mu^+, &h_\mu>k a_+ .
 \end{cases}
 \tag{SR10}
\]
It suffices to choose a countable sequence of measures approaching the
supremum. Positive entropy implies \(\chi_\mu^+>0\), also directly from
the argument below with \(k=1\) and \(a_+<h_\mu\), since otherwise it
would force unbounded graph dimension.

**Proof.** Repeat SR3–SR5 for a fixed positive-entropy \(\mu\) and
\(H<h_\mu\). Only the ordinary distance lower bound at the first
mismatch needs improvement. For any \(B'>\chi_\mu^+\), take \(p\) with
\(\int g_p\,d\mu<pB'\), \(g_p=\log\max(1,\|DT^p\|)\). At sufficiently
small distances
\[
 \rho(T^p x,T^p y)\le e^{g_p(x)+\epsilon}\rho(x,y)
\]
uniformly by continuity, with \(\int g_p\,d\mu+\epsilon<pB'\).
Decrease the mismatch threshold if needed. Up to the first time \(j\)
with distance above that threshold, split the \(j\) steps into \(p\)-blocks
and two end segments of length less than \(p\). For \(j\ge p\), average
the resulting upper bounds for log growth over the \(p\) choices of
first offset. The bound is at most
\[
 2pB+\frac1p\sum_{i<j}g_p(T^i x)+\epsilon j/p.
\]
Shorter times use \(pB\). By the ergodic theorem, for the centers on
a suitable positive-measure subset this is at most \(C+B'j\), uniformly
in \(j\). Thus the initial distance at success time \(N\) is bounded
below by \(c e^{-B'N}\). Apply SR5 and let \(B'\downarrow\chi_\mu^+\)
and \(H\uparrow h_\mu\).

**Corollary, autonomous pressure law.** In the conformal expanding setting
of [discount, D4–D5](discount.md), take a common \(a\) and the first
\(k\) resolvent powers, or the first \(k\) delays of \(V_a\).
For almost every smooth seed under (SR4), the Hausdorff dimension and
both box dimensions of the joint graph equal
\[
 \begin{cases}
 \max(d,k+s),\qquad P_T(-s\log\|DT\|)=ka,\quad 0\le s\le d,
      &ka\le h,\\
 \max(d,h/a), &ka\ge h.
 \end{cases}
 \tag{SR11}
\]
This includes the graph of the **ordinary scalar sum** \(R_a f\)
itself at \(k=1\). No vector embedding, independent temporal coefficients
or phase extension is needed.

For the upper bound use the deterministic part of (D17) there. The
polynomial coefficient bounds in SR2 give (D18) by summing the first
\(O(1+|\log D_a|)\) terms and bounding the geometric tail. For the lower
bound when \(ka<h\), choose the Gibbs measure at the stated pressure
root. It has \(h_\mu=ka+s\chi_\mu^+\), so (SR10) yields \(k+s\).
When \(ka\ge h\) take the maximal entropy measure in (SR10).
Projection to the domain always gives \(d\).

In particular on an expanding circle of degree \(b\), the ordinary
scalar graphs at a countable dense set of \(0<a<\log b\) recover
\(P_T(-s\log|T'|)\) for \(0\le s\le1\) by
\(s=\dim_H\operatorname{graph}(R_a f)-1\) and \(P_T(-s\log|T'|)=a\).
This formula includes rates above the minimum local expansion exponent.
The extension to the full real pressure curve by analyticity and its
exact-data limitation are discussed in [discount, D6](discount.md).

## SR8. Exact affine dimensions at one discount, without translations

Let \(T(x)=Ax+b\) on \(\mathbb T^d\), \(A\) integral, with no
invertibility or diagonalizability assumption. Put
\(p_i=\max(1,\log|\eta_i|/a)\) for its eigenvalues with algebraic
multiplicity, using \(\log0=-\infty\). For the first \(k\) powers
of \(R_a\) or the first \(k\) delays of \(V_a\), almost surely
\[
 \dim_H\operatorname{graph}F
 =\dim_B\operatorname{graph}F
 =\min_{0\le\beta\le1}
   \left(\sum_{i=1}^d\max(1,\beta p_i)+k(1-\beta)\right)
 =:D_k.
 \tag{SR12}
\]
In particular one ordinary scalar sum already has Hausdorff dimension
\(d+1-1/\max_i p_i\) almost surely. Both statements are simultaneous for
all positive integers \(k\) and any prescribed countable set of rates.

The deterministic upper bound is precisely the covering argument in
[discount, D3](discount.md), using the logarithmic modulus established
above. If \(\rho(A)\le1\), the result follows by the base dimension
alone. Assume \(\rho(A)>1\). The proof of the matching lower bound
will use ordinary Haar probability \(v\) for **initial** points, whether
or not it is invariant.

For \(j\ne i\), the matrix \(A^i-A^j\) is nonzero by the distinct
spectral radii of the powers. Any nonzero row maps Haar measure onto
the uniform circle law, so
\[
 v\{x:\rho(T^i x,T^j x)\le20 r_N^*\}\le C r_N^* .
\]
A union bound over \(0\le i<j\le2N\) is summable in \(N\).
Restrict \(v\) to a positive-measure set on which for every sufficiently
large \(N\) there are no bad indices through \(2N\), and normalize to
\(\nu\). Thus the covariance proof in SR4 works for **any** fixed
mismatch fraction \(\eta>0\) and sufficiently small fixed mismatch
distance \(\delta_0>0\), with thresholds depending on these choices.
We need a finer pair count than (SR7).

**Pair estimate.** Write \(\chi_i^+=\max(0,\log|\eta_i|)\). Given
\(\epsilon>0\), take \(\delta_0\) small, then \(\eta\) sufficiently small.
For every large \(N\), all \(x\) and \(0<t<1/4\), the \(\nu\)-mass
of \(y\) with \(\rho(x,y)\le t\) and fewer than \(\eta N\)
mismatches before \(N\) is at most
\[
 C_\epsilon e^{\epsilon N}
       \prod_i\min(t,e^{-\chi_i^+N}).
 \tag{SR13}
\]

Indeed use lifts \(z_j\) of \(T^j y-T^j x\) in a fixed fundamental
cube centered at zero. Write \(z_{j+1}=A z_j+u_j\) with \(u_j\) in a
fixed finite integer alphabet. Whenever both adjacent times are within
\(\delta_0\), \(u_j=0\), by taking \((1+\|A\|)\delta_0<1/2\).
Hence at most \(2\eta N\) of the \(N-1\) corrections are nonzero.
There are at most \(C_\epsilon e^{\epsilon N/2}\) such words for small
enough \(\eta\), by the binomial estimate. For any two lifts in one
word the terminal difference equals \(A^{N-1}\) times the initial
difference. The terminal difference is bounded, so on the expanding
blocks the initial coordinate diameters are at most
\(C N^d e^{-\chi_i^+ N}\), by inverse powers in Jordan coordinates.
Every initial coordinate also has diameter at most \(C t\). Volumes
of the resulting enclosing rectangles, with their polynomial factors
absorbed into \(e^{\epsilon N/2}\), give (SR13).

**Small balls.** Take \(N(x,y)\) as in SR5, starting at a sufficiently
large threshold for (SR9). It is finite almost everywhere by (SR13)
with \(\epsilon<\sum\chi_i^+\). At \(N=n\) the pair failed at \(n-1\)
unless \(n\) is the first allowed value. Thus the expected mass of
pairs at graph distance at most \(t\) is bounded by a constant times
\[
 \sum_{n\ge0} e^{\epsilon n}
 \prod_i\min(t,e^{-\chi_i^+ n})
 \min\{1,\ t^k e^{(ka+\epsilon)n}\}.
 \tag{SR14}
\]
The finitely many initial indices are absorbed into the constant using
the ordinary \(O(t^d)\) mass estimate and (SR9) at the first allowed
index. For \(n\le N_t=\log(1/t)/a\), put \(\beta=n/N_t\). The
summand without the \(\epsilon\) losses is exactly
\[
 t^{\,\sum_i\max(1,\beta p_i)+k(1-\beta)}\le t^{D_k}.
\]
The losses cost at most \(t^{-2\epsilon/a}\). After \(N_t\) the product
decays at least geometrically at rate
\(\sum_{\chi_i^+>a}\chi_i^+\), starting from
\(t^{\sum_i p_i}\). If this rate is zero the desired answer is already
\(d\). Otherwise choose \(\epsilon\) below the rate and bound that
tail by \(C t^{\sum_i p_i-\epsilon/a}\). This proves an expected
small-ball bound \(C_\epsilon(1+|\log t|)t^{D_k-2\epsilon/a}\).
The energy criterion, letting \(\epsilon\downarrow0\) through a
countable sequence, proves (SR12).

Ordering the \(p_i\) decreasingly, the inverse rule (D9) of
[discount](discount.md) now applies without translating the function
or taking any random linear combination of its outputs. At a single
fixed \(a\), the successive dimensions of the power graphs, or of
the actual delay graphs of the scalar \(V_a\), recover every exponent
strictly above \(a\) with multiplicity in finitely many steps. For
the delay experiment one needs the delay data to do this inversion.
The map-free supremum \(\mathcal J_k\) is a different invariant.

## SR9. Scope in relation to earlier work

The graph formula on the expanding circle has important precedents.
[Hunt](https://user.eng.umd.edu/~bhunt/papers/hdimw.pdf) randomizes the
phases in the classical series. [Otani](https://arxiv.org/abs/1603.03954)
treats nonlinear bases and randomization as well as deterministic box
dimension. The pressure equation in the scalar expanding case is part of
the [Bedford and subsequent graph theory](https://arxiv.org/abs/1503.06451).
For linear circle bases, [Ren and Shen](https://arxiv.org/abs/2007.04312)
give a deterministic analytic dichotomy, and the
[high-dimensional Weierstrass theorem](https://arxiv.org/abs/2404.06778)
handles analytic vector seeds over that same one-dimensional base.

The mechanism used here is separation along the orbits of a *single
spatially randomized smooth observable*. Discount powers and the Cauchy
kernel have distinct time weights while the observable is shared.
The proof pays for exceptional returns using symbolic recurrence, and
controls a cross-match \(T^i x\approx T^j y\) by the difference of its
two time weights. The affine calculation additionally uses the initial
positions of pairs, including for singular matrices. The claims are
research results in this note, without a priority assertion.
