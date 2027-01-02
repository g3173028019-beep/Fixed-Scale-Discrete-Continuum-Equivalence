# The ancestral covering test for the stationary alternative

Fix a sufficiently weak cosine parameter of positive pressure.
Let \(p=(p_1,p_2,\ldots)\) be an infinite reversed history with law
\(\mu=\mu_S\) and use the normalized scalar charts \(K_p=T_p(\Sigma)\)
as in [the interior note](interior.md). Write \(\sigma\) for deletion
of the first history digit. There is an increasing affine similarity
\(a_p\) taking \(K_p\) onto the \(p_1\)-child of \(K_{\sigma p}\).
Its ratio is in \([0.49,0.51]\). Put
\[
 A_{p,n}=a_{\sigma^{n-1}p}\circ\cdots\circ a_p,\qquad
 Q_{p,n}=A_{p,n}^{-1}K_{\sigma^np},\qquad
 E_p=\mathbb R\setminus\bigcup_{n\ge0}Q_{p,n}.                    \tag{BA1}
\]
At depth zero \(A_{p,0}\) is the identity.
These are actual ancestor supports viewed in the coordinates of
the current unit hull, without clipping. They are nested increasing
in \(n\), and \(E_{\sigma p}=a_p E_p\).

## 1. A uniform geometric rate at typical histories

**Theorem A.** There are \(c>0,\ 0<\beta<1\) such that for every
fixed \(R\ge1\)
\[
  \mathbb E_p\sum_{\substack{g\ {\rm component}\\
                        \text{of }[-R,R]\setminus Q_{p,n}}}
                         |g|^{1-\beta}
                            \le C_R e^{-cn}.                    \tag{BA2}
\]
Endpoint pieces count. In particular almost surely the largest
remaining gap on every bounded window shrinks exponentially, and
the uncovered set \(E_p\) has Hausdorff dimension at most
\(1-\beta\). This includes the possibility \(E_p=\varnothing\).

**Proof.** Let \(w=\overline{p|_n}\), \(q=\sigma^np\), and
\(W=|A_{p,n}([0,1])|\). Its image interval is precisely the
hull of the \(w\)-cylinder in \(K_q\). Conditionally on the
history \(q\), one can sample a continuation of law comparable
to \(\mu\) so that its length-\(n\) prefix is \(w\). This follows
by reversal, stationarity and the Gibbs bounds for the two-sided
extension.

Let \(y\in K_q\) be the scalar value of that continuation.
Conditionally on \(q\) it has the uniform small-ball estimate
\[
                  \Pr\{y\in J\mid q\}\lesssim_\eta |J|^{1-\eta}
\]
for each \(\eta>0\), by the [uniform hull count](intervals.md)
and the stopped cylinder masses \(\asymp |J|^S\).

Use the exponent \(\kappa\) of (I1), take
\(0<\beta<\kappa,\ 0<\eta<\kappa\), and group according to
\(r/2<W\le r\) with dyadic \(r\).
Every gap of \(K_q\) met by the window \(A_{p,n}([-R,R])\)
has an endpoint at distance at most \((R+1)r\) from \(y\).
A gap of length \(l\) costs at most
\(C_R\min(1,l/r)^{1-\beta}\) in (BA2).
After using these two bounds discard the width-band restriction
before estimating the probability of the endpoint test.
By (I1) the sum of costs in expectation, including the two exterior
rays, is bounded by
\[
 C_R r^{1-\eta}
 \left(1+r^{-1+\kappa}
       +\sum_{j\ge0}(2^{-j}r)^{-1+\kappa}2^{-j(1-\beta)}\right)
 \le C'_R r^{\kappa-\eta}.
\]
Since \(W\le0.51^n\), summing proves (BA2). Markov and
Borel–Cantelli give the almost-sure conclusions simultaneously on
all integer windows. One can use \(\beta\uparrow\kappa\) for the
dimension bound.

### Simultaneous coverage of compact probes

Let \(D\) be a compact subset of the line of upper box dimension
less than \(\kappa\), with \(\kappa\) from (I1). For almost every
\(p\) and Lebesgue-almost every translation \(t\), the **whole** set
\(t+D\) is covered by \(Q_{p,n}\) at some finite \(n\) and hence
thereafter. In fact on every bounded translation interval the joint
probability of noncoverage by time \(n\) decays exponentially.

Choose \(\beta\) strictly between the upper box dimension and
\(\kappa\). Restrict to a bounded range of translations and choose
\(R\) large enough to contain all possible translates.
For an uncovered interval \(g\) of length \(l\) the bad translations
are in \(g-D\), of length at most \(C_{D,R}l^{1-\beta}\) by covering
\(D\) with \(O(l^{-\beta})\) intervals of length \(l\). Use (BA2),
sum, and apply Fubini. More generally one may replace translation
length by a measure with interval bound \(C l^d\) if
\(d-\overline{\dim}_B D>1-\kappa\), by the same covering argument.

For each fixed \(R\) and almost every history one may even choose
integer \(n_0(p,R)\) so that for \(n\ge n_0\), every
\(x\in[-R,R]\) lies within \(e^{-c' n}\) of \(Q_{p,n}\).
This follows directly from (BA2) on a slightly larger window.
The assertion allows small open gaps. It is stronger than weak
convergence of the ancestor supports but alone does not guarantee
literal coverage of an interval.

## 2. One finite coalescence event characterizes the phase

At the fixed parameter the following are equivalent.

1. Almost every infinite chart is the closure of its interior
   with null boundary.
2. For each \(R\ge1\), almost surely some finite \(Q_{p,n}\)
   contains \([-R,R]\).
3. \(E_p=\varnothing\) on a set of positive history probability.
4. For some fixed \(n\) the event \([0,1]\subset Q_{p,n}\)
   has positive probability.
5. There are a fixed input word \(w\) and positive history
   probability of \(I_w(q)\subset K_q\), where \(I_w(q)\)
   denotes the entire cylinder hull.

Thus the second [Baire alternative](interior.md) needs only the
positive probability of one completely hidden collection of
descendant gaps. In the other alternative, almost surely \(E_p\)
is a **dense \(G_\delta\)** of Hausdorff dimension at most
\(1-\kappa\) and packing dimension one. Despite this, the simultaneous
coverage assertion of §1 holds.

**Proof.** In the first case, on the joint two-sided space, for
some \(\eta>0\) the sampled value lies at distance greater than
\(\eta\) from the complement of its chart with positive probability.
Use full conditional support and countable exhaustion. By backward
ergodicity there are infinitely many such visits in the past. At
visit \(n\) that value is exactly \(A_{p,n}(T_p(z))\).
The whole interval \(A_{p,n}([-R,R])\) lies within
\((2R+1)0.51^n\) of it, hence belongs to the ancestor chart for
large visits. The conclusion depends only on \(p\), so
disintegration proves item 2.

Item 2 implies 3 by countable exhaustion. If item 1 fails, then
almost every \(K_p\) and simultaneously all the charts \(K_{\sigma^n p}\)
are nowhere dense by the stationary alternative. Therefore \(E_p\)
is residual, contradicting item 3. The same reasoning directly gives
that 4 implies 1, and 2 implies 4 by countability.

For 4 and 5 separate the finitely many possibilities
\(w=\overline{p|_n}\), \(q=\sigma^n p\). Given \(q\), each fixed
word has positive conditional probability, and its image interval
is exactly \(A_{p,n}([0,1])\). This proves equivalence. Finally
a residual subset of the line has packing dimension one in every
nonempty open interval by Baire and the countable covering
characterization of packing dimension. Its Hausdorff bound was
proved in §1.

A related observable uses just pairs. Let \(J_\tau(p)\) be the
largest total length of any one interval component of the finite
union of stopped hulls in chart \(p\), at first crossing of width
\(\tau\). Then
\[
    \lim_{\tau\downarrow0}\mathbb E J_\tau(p)>0
                     \quad\Longleftrightarrow\quad\text{item 1}.
\]
One may also replace \(J_\tau\) by the sum of squares of the
component lengths, equal to the length-product probability that
the segment between two uniform points lies entirely in the finite
union. Indeed the hull unions decrease to \(K_p\), so the pair
test converges by bounded convergence. The largest component test
is equivalent in the limit by the inequalities between it and
the sum of squares. These monotone tests need their limits.
Quantitative smallness of holes in (BA2) does not mean that the
component test has already stabilized at finite resolution.

## 3. A locally constant density at the ancestor scale

There is a quantitative obstruction to detecting the residual holes
by finite-scale density tests. Put \(\sigma_q=(T_q)_*\mu\) and write
\(f_q\) for its density. For each history \(p\) and \(n\), abbreviate
\(q=\sigma^n p\), \(A=A_{p,n}\), \(W=|A([0,1])|\), and set
\[
                  D_n(p)=\int_0^1 f_q(Au)\,du.
\]
This is strictly positive by the positive mass of the associated
cylinder. Let \(s\in(0,1/2)\) be any order with the uniform
[estimate (FC1)](fixed-chart.md).

**Theorem B.** Almost surely \(D_n(p)=W^{o(1)}\) and for each
fixed \(R\ge1\), \(0<s'\le s\) and \(\eta>0\),
\[
       \left\|\,f_q(A\cdot)/D_n(p)-1\,\right\|_{H^{s'}([-R,R])}
                        \le W^{s-\eta}
                        \quad\text{eventually}.                 \tag{BA3}
\]
We use the equivalent fractional seminorm together with the
\(L^2\) norm on bounded intervals. One full history set suffices
for all these choices. The estimate is relative to the projected
density itself, rather than only to the occupied length in §1.

**Proof.** First \(D_n\) is subpower from above by the uniform
small-ball estimate. For a lower tail condition on \(q\). In a
dyadic band \(r/2<W\le r\), select words whose hull interval \(I\)
satisfies \(\sigma_q(I)<r^{1+\eta}\). A maximal pairwise disjoint
subfamily has at most \(O(1/r)\) members, and all remaining hulls
are contained in their bounded enlargements. We need their actual
union mass, for which the following elementary version is useful:
the union of the original intervals is already the union of at
most \(C/r\) of them. Indeed retain a minimal subcover of that
finite union. No three retained intervals can meet in one point,
since among three meeting intervals the two extreme ones suffice.
Sum their lengths to obtain the count.

Consequently the selected words have total conditional probability
\(O(r^\eta)\), since their coded values lie in a union of that
\(\sigma_q\)-mass and conditional word probabilities are bounded
by a constant times the \(\mu\)-probabilities. Sum over bands through
\(0.51^n\), then apply Borel–Cantelli to get \(D_n=W^{o(1)}\).

For the norm bound write \(\mathcal E_s(f;I)\) for the integral
of \(|f(y)-f(y')|^2/|y-y'|^{1+2s}\) over \(I^2\).
Scaling gives
\[
  \mathcal E_s(f_q(A\cdot);[-R,R])
                  = W^{2s-1}\mathcal E_s(f_q; A([-R,R])).
\]
At fixed \(q\) and within one dyadic band the enlarged intervals
\(A([-R,R])\) have multiplicity at most \(C_{R,\epsilon_1}
r^{-(S-1)-\epsilon_1}\) for any \(\epsilon_1>0\).
To see this, all the associated symbolic words have the same depth
\(n\). If their enlarged intervals meet a point, each hull lies
in its \(C_Rr\) neighborhood and has a stopped descendant at the
smaller scale \(r/3\) therein. These descendants are distinct.
Use the [sharp count (1)](intervals.md) on a bounded number of
such test intervals. The same bound of course holds for the
squared domains. Each word costs at most \(Cr^S\) in conditional
probability. Summing gives
\[
 \mathbb E\big[
   1_{\{r/2<W\le r\}}\mathcal E_s(f_q(A\cdot);[-R,R])
                 \mid q\big]\le C_{R,\epsilon_1} r^{2s-\epsilon_1}
\]
by (FC1). Apply Markov with a little exponent slack and sum
over \(n\) and the geometric bands. The variance about the mean
on \([0,1]\) in \(L^2([-R,R])\) is controlled by the fractional
seminorm by Jensen. Divide by \(D_n\), giving (BA3) after absorbing
constants in the slack. Countably many integer windows and
arbitrarily small rational slacks suffice.

### Consequence for every point of the window

Fix \(0<\theta<2s/(1-2s)\). Almost surely for all large \(n\),
uniformly over every interval \(J\subset[-R,R]\) of length at least
\(W^\theta\),
\[
        \frac{\sigma_q(AJ)}{|AJ|}
             = D_n(p)\big(1+O(W^{c_\theta})\big)
                \quad\text{for some }c_\theta>0.                \tag{BA4}
\]
One elementary mean estimate suffices. For a function on a bounded
interval, compare its average on \(J\) of length \(l\) successively
with averages on intervals doubling in size up to unit scale,
inside a slightly enlarged window. At the first comparison the
difference is bounded by
\(C l^{s-1/2}\mathcal E_s^{1/2}\), by Cauchy–Schwarz on the two
intervals. The factors at subsequent doublings form a decreasing
geometric sum, and the last average is bounded using \(L^2\).
Apply to the deviation in (BA3) with exponent \(s\), taking
\(\eta<s-\theta(1/2-s)\). This proves (BA4).

In particular, **even if a point never enters an ancestor support**,
its ancestor predictions attain the maximal finite-scale multiplicity
exponent. More precisely, for \(x\in[-R,R]\) set \(y=A_{p,n}x\).
For every \(W^{1+\theta}\le t\le W\) let \(N_q(y,t)\) count
first-crossing width-\(t\) hulls meeting \([y-t,y+t]\).
Uniformly in all these points and scales, almost surely in \(p\),
\[
                      N_q(y,t)=t^{-(S-1)+o(1)} .                \tag{BA5}
\]
Use (BA4) on a slightly larger window to get mass \(t^{1+o(1)}\)
and divide by the upper mass \(Ct^S\) per stopped cylinder.
The reverse inequality holds everywhere. By the strict gap away
from the maximizing digit statistics in [intervals §1](intervals.md),
the fraction of counted words outside any fixed weak neighborhood
of \(\mu_S\) in empirical law is bounded by a positive power of \(t\).

## 4. A pointwise obstruction to escape by very small gaps

A deterministic point has a different test from a Lebesgue-random
one. In the chart formula two pieces of history information move
on different scales. The corrected projections \(G_q\) forget a
history prefix with rate near \(1/8\). The Möbius correction has a
coefficient with rate near \(1/2\) and an absolutely continuous
distribution. They can be separated to test extremely short gaps.

**Theorem C.** Fix any bounded real \(x\ne0,1\), independent of
the history. Almost surely, for all sufficiently large \(n\),
\[
    x\in Q_{p,n}\quad\text{or}\quad
                  \operatorname{dist}(x,Q_{p,n})\ge W^3,
                       \qquad W=|A_{p,n}([0,1])|.               \tag{BA6}
\]
The assertion holds conditionally on the first \(n\) history digits
with exponentially small failure probability independent of those
digits, for \(x\) in any compact subset of
\(\mathbb R\setminus\{0,1\}\). In particular the same conclusion
holds for one arbitrarily prescribed such test \(x_n\) depending on
those \(n\) digits, and for subexponentially many such tests.
The endpoints \(0,1\) themselves are covered already at time zero.
The exponent 3 may be replaced by any fixed number above 2
in a sufficiently weak window depending on that number.

**Coordinates.** Fix \(w=\overline{p|_n}\) and sample \(q=\sigma^n p\)
from its conditional law. This law is uniformly dominated by \(\mu\),
by the Gibbs bound. Write \(T_q=m_q\circ G_q\) as in
[January (13)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md).
Put \(u_q=G_q(w-^\infty),\,v_q=G_q(w+^\infty)\) and
\(D_w=a_w\asymp W\) for the reversible scalar width of
[bridges §6](bridges.md), not the faster projective width.
Then \(v_q-u_q\asymp D_w\) uniformly. The target in corrected
coordinates is
\[
 y_q=m_q^{-1}(A_{p,n}x)=
       \frac{(1-x)u_q+xv_q+d_q u_qv_q}
            {1+d_q[(1-x)v_q+xu_q]},                            \tag{BA7}
\]

since \(m_q\) is an affine change of \(y\mapsto y/(1+d_qy)\).
The inverse is used in a fixed small neighborhood of the corrected
range, which contains these targets for sufficiently large \(n\)
since \(x\) is bounded. With endpoints fixed, the derivative in
\(d_q\) equals \(-x(1-x)(v_q-u_q)^2\) divided by the squared
denominator. Its magnitude is comparable to \(D_w^2\).
Variations in the two endpoints separately cost bounded factors.

Partition \(q\) by a prefix \(b\) of length \(m\).
The sets \(G_q(\Sigma)\) and endpoints \(u_q,v_q\) change within
this cylinder by at most \(C(0.14)^m\), by (B5) of [bridges](bridges.md)
or the corrected chart comparison. But conditional on \(b\), the
coefficient \(d_q\) ranges in an interval of length \(O(a_b)\)
and satisfies
\[
       \Pr(d_q\in J\mid b)
           \le C_{\eta}\min\big(1,(|J|/a_b)^{1-\eta}\big)        \tag{BA8}
\]
for any \(\eta>0\). Indeed by the exact formula in January §8,
\(d_q\) is an affine change of the empty scalar forecast of the
history **read as a forward code**. The conditional continuation
after \(b\) is bounded by a constant times \(\mu\). Use the
restriction to its normalized chart and the same small-ball
estimate as in §1. Conditioning also on the already fixed \(w\)
only changes constants by two-sided Gibbs comparison.

**Testing a dyadic distance band.** Let \(r\) be small and consider
\[
                r\le \operatorname{dist}(y_q,G_q(\Sigma))<2r .
\]
Take the least \(m\) with \(C(0.14)^m\le c r\), choosing \(c\)
sufficiently small for all the comparison errors below. On each
history cylinder \(b\), freeze the endpoints and the corrected
support at one representative; leave \(d_q\) variable in (BA7).
Both the change of the target and the Hausdorff change of the
support are then at most \(r/10\).

The frozen target ranges over an interval of length \(O(L_b)\),
where \(L_b=D_w^2 a_b\). If \(r\le L_b\), the band test requires
that it lie within \(3r\) of an endpoint of a gap of the frozen
support of length at least \(r\), or be within \(3r\) of an exterior
endpoint. The corrected coordinate is uniformly bi-Lipschitz to the
normalized one, so by (I1) of [interior](interior.md) at most
\(C(L_b/r)^{1-\kappa}\) endpoints need testing. Each costs at most
\(C_\eta(r/L_b)^{1-\eta}\) by (BA8) and the derivative bound.
Hence the conditional probability is at most
\[
                           C_\eta (r/L_b)^{\kappa-\eta}.
\]
This holds trivially also for \(r>L_b\). We have
\(a_b\gtrsim0.49^m\gtrsim r^{0.37}\), so the band costs at most
\(C(r^{0.63}/D_w^2)^{\kappa/2}\) on taking \(\eta=\kappa/2\).

If \(0<\operatorname{dist}(x,Q_{p,n})<W^3\), the corrected distance
lies between zero and \(C D_w^4\). Summing the last bound over
dyadic bands gives
\[
 \Pr\{0<\operatorname{dist}(x,Q_{p,n})<W^3\mid w\}
                               \le C D_w^{0.26\kappa}.
\]
This proves (BA6) since \(D_w\le0.51^n\). The optional exponent
improvement follows by replacing the constants \(0.49,0.14\)
by bounds approaching \(1/2,1/8\) respectively, so the power
\(0.63\) can approach \(2/3\) from below. The bound is summable
for exponent \(b\) in place of 3 whenever
\((1+b)(2/3-o(1))>2\).

### What an escaping deterministic test would imply

For a fixed \(x\) and almost every \(p\), if \(x\in E_p\) at all,
then its ancestor value \(A_{p,n}x\) has **no code**, although at
all the scales of (BA5) its candidate words saturate the same
exponential bound as typical exact fibers. The distance to the
nearest actual scalar satisfies, eventually,
\[
      W^4\ \le\
       \operatorname{dist}(A_{p,n}x,K_{\sigma^n p})
                       \ \le\ W^{1+\theta}
\]
for each fixed \(0<\theta<2s/(1-2s)\), using (BA4) on a larger
window and (BA6). The upper bound can use any such \(\theta\)
with a small slack for constants. The lower bound implies that
absence can already be detected in the finite hull union stopped
at width \(W^4/2\). No cylinder with that small a width and realized
endpoints can contain the target. Thus almost surely for this fixed
test, **for all large \(n\)**, one gets the correct membership
decision in \(Q_{p,n}\) by a finite cut at depth \(O(n)\), since
\(W\ge0.49^n\). This is a statement about the exact chart geometry
at the cut. It does not approximate the given history by a different
terminal history.

## 5. Scope of the test

A positive-measure full-hull event in §2 would settle the interval
alternative. The estimates above bound the size of any residual
obstruction, but they do not rule it out. In particular (BA6) is
pointwise, with a null set allowed to depend on the test. A dense
\(G_\delta\) can have Hausdorff dimension zero, and it can miss a
prescribed countable dense collection of probes altogether. Rates of
Hausdorff approximation, even together with convergence of normalized
densities in positive Sobolev order below \(1/2\), cannot be substituted
for a proof of literal finite covering. The disconnected stationary
alternative remains unresolved here.
