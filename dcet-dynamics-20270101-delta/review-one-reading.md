# Distant blocks, optimal schedules and endpoint tests

Sections 1–4 concern a remote observed block. Sections 5–6 solve
the sparse-density mask optimization. Sections 7 and 9 treat
endpoint recognition under exponential and stretched exponential
ancestor tails, respectively. Section 8 records the audit.
Sections 10–14 prove the matching and record-selection estimates
used for the critical single reading.

Use [one-reading](one-reading.md) with a sufficiently weak
supercritical cosine sign experiment. Thus \(h>\chi\),
\(b=h-\chi\), \(\alpha=b/\chi\), and the input has the actual
stationary sign law \(\nu\). In the stationary chart experiment
the infinite history \(p\) is known and the exact observation is
\(Y=(p,T_p(z))\). Write \(V=V_{n,k}\), \(Z=Z_{n+k}\) and
\(a_w=N_2(w)/N_1(w)^2\) for the reversible width scale.
The critical statistic is the excess
\[
         R=\log\frac{\nu[Z]}{a_Z\,\nu[V]} .                       \tag{Q1}
\]
Here and below the brackets denote probabilities of the sampled
words. Define the sampled block information gain
\(L=\log\big(\Pr(V\mid Y)/\nu[V]\big)\), and let
\(P=\Pr(Z_n\mid Y,V)\) at the sampled beginning.

**Theorem Q.** In the stationary experiment, uniformly for \(k/n\)
in a fixed sufficiently small neighborhood of \(\alpha\), both
\[
                         L-R_+,\qquad -\log P-(-R)_+              \tag{Q2}
\]
have exponentially decreasing tails in absolute value, with
constants independent of \(n,k\). Moreover, if
\(k=\alpha n+t\sqrt n+o(\sqrt n)\), then
\[
 \begin{split}
     R/\sqrt n&\ \Longrightarrow\ X_t=\chi t+\sigma G,\qquad
          G\sim N(0,1),\\
     \sigma^2&=\operatorname{Var}_\infty(\psi-\phi)
                              +\alpha\operatorname{Var}_\infty(\phi)>0,
 \end{split}                                                     \tag{Q3}
\]
where variances are asymptotic variances under \(\nu\).
Both the optimal probability of recovering the missing beginning
from \((Y,V)\) and the expected total variation distance of
the block posterior from its prior converge to \(\Pr(X_t>0)\).

At the balanced slope each limit is \(1/2\). In addition,
\[
 \begin{split}
 H(Z_n\mid Y,V)&=\mathbb E(-R)_++O(1)
             =\sqrt n\,\mathbb E(-X_t)_++o(\sqrt n),\\
 I(V;Y)&=\mathbb E R_++O(1)
             =\sqrt n\,\mathbb E(X_t)_++o(\sqrt n).              \tag{Q4}
 \end{split}
\]
For every prescribed chart including the original scalar, (Q3)
still holds, the same success limit is an upper bound in limsup,
and the same total variation limit is a lower bound in liminf.
The two right sides of (Q4) also give lower bounds up to the
indicated errors. The matching conclusions require the weighted
estimate in the stationary ensemble.

## 1. An inverse-prior sibling estimate

The disjoint-marker proof of [one-reading (R3)](one-reading.md)
gives for any list \(\mathcal V\) of length-\(k\) words of mass
at least \(m>0\) and any \(g\ge0\),
\[
 \iiint 1_{\{x_0\ne y_0,\ |T_p(x)-T_p(y)|\le u\}}
        \sum_{v\in\mathcal V}
           \frac{1_{\{V_{g,k}(x)=V_{g,k}(y)=v\}}}{\nu[v]}
                 \,d\nu(x)d\nu(y)d\nu(p)
        \le C_\epsilon u\big(1+m^{-1}e^{-c_1(g+k)}\big).         \tag{Q5}
\]
The exponent \(c_1>0\) is absolute after shrinking the weak window.
For clarity, weight each restricted transform on both sides by
\(1/\sqrt{\nu[v]}\) in the proof of [bridges (B11)](bridges.md).
The squared box norms summed over markers now cost at most \(m^{-1}\)
times their unrestricted majorant, and the same factor suffices
for the absolute errors. Thus the high-frequency estimate in (R4)
acquires this factor.

For \(g\ge k\), condition in the low-frequency term on each pair
of first \(g\) symbols. Its kernel majorant is comparable within
a pair of those cylinders, and the expected matching weight there
is at most \(C\sum_{v\in\mathcal V}\nu[v]\le C\).
For \(g<k\) use the total weight at most \(m^{-1}(0.51)^k\)
up to constants, sufficient at cutoff \(\exp(c_3(g+k))\) with
\(c_3>0\) small. The same comparisons for a larger radius than the
reciprocal cutoff apply directly to the distance test enlarged by
a constant. This proves (Q5), including when \(u\) is large.
The important point is that the constant term does not count
marker mass bins.

## 2. Information odds with bounded fluctuations

For any prescribed chart or the stationary version, write \(P_Z\)
for the posterior of the sampled complete \(Z\) given \(Y\).
The disintegration identity of [fixed-chart §4.4](fixed-chart.md)
gives
\[
             \log(P_Z/\nu[V])=R+E,\qquad
             \Pr\{|E|>D\}\le C e^{-cD}\quad(D\ge0).              \tag{Q6}
\]
The two normalized densities in the ratio have exponentially
decreasing sampled log tails by uniform \(L^p\) for some \(p>1\).
Changing the input to its stationary continuation given the chart
changes the prefix factor by bounded ratios. Also
\(\Pr\{L<-D\}\le e^{-D}\) by summing the sampled posterior vector.
Since \(L\ge R+E\) and
\[
                           -\log P=L-R-E,
\]
both quantities in (Q2) have the claimed **lower** tail bounds
even at prescribed charts.

To control the upper tails in the stationary experiment, it suffices
to bound the wrong-beginning term
\[
                     B=\frac{\Pr(V\mid Y)-P_Z}{\nu[V]}
\]
by \(\Pr\{B>e^D\}\le C e^{-c D}\). Write \(f_p\) for the full
projection density with the true conditional input given \(p\).

Choose \(\eta>0\) so small and the slope neighborhood so narrow that
\[
               (h+\eta-c_1)k-(b-\eta)n\le -c' n.                \tag{Q7}
\]
This is possible since at \(k=\alpha n,\eta=0\) the expression
is \(b(b-c_1)n/\chi<0\). The weak window is small enough for
\(b<c_1\). Require of the sampled input that
\[
    \nu[Z_l]/a_{Z_l}\le e^{D-(b-\eta)l}\quad(0\le l<n),\qquad
    \nu[V]\ge e^{-D-(h+\eta)k}.
\]
Call this event \(A_D\). Its complement has probability
\(O(e^{-c D})\) by the Gibbs exponential-moment bound with fixed
small tilt and negative drift, summing a geometric series in \(l\).

We claim
\[
 \mathbb E[1_{A_D} f_p(T_p(z))B]
 \le C e^D
       \sum_{l<n}(l+1)e^{-(b-\eta)l}
          \big(1+e^{D+(h+\eta)k-c_1(n-l+k)}\big)
 \le C'e^{2D}.                                                 \tag{Q8}
\]
For the first inequality take pairs with the same marker, different
beginning and scalar distance at most \(u\), and divide by
\(2u\,\nu[V]\). The sampled \(z\) is restricted to \(A_D\);
both inputs conditional on the history are dominated by \(C\nu\).
Split at the first disagreement \(l<n\). Reverse the common prefix
\(w\) into the chart as in (R10). It costs one word mass, while
the remaining one is at most \(a_w e^{D-(b-\eta)l}\).
After grouping by \(O(l+1)\) dyadic width bins and bounding the
normalized radius by \(C u/a_w\), use (Q5) with \(g=n-l\)
and \(m=e^{-D-(h+\eta)k}\), dropping the other restrictions in
this positive integral.

At fixed \(p,Z\) the inner competing measure has density
\(f_p(y)\big(\Pr(V\mid p,y)-\Pr(Z\mid p,y)\big)\)
with the sampled labels held fixed. Differentiating in \(y\),
then using Fatou gives the desired left side of (Q8). There are
only finitely many labels for each \(n,k\). The second inequality
follows by (Q7), since the exponent in the second part of the sum
is greatest at \(l=n\).

Use (Q8), the exceptional probability for \(A_D\) and
\(\Pr\{f_p(T_p(z))<e^{-D}\}\le e^{-D}\) to see that
\(\Pr\{B>e^{4D}\}\le C e^{-cD}\). Since
\(L=\log(e^{R+E}+B)\), this proves (Q2) in both directions.

By the Gibbs property
\[
        R=S_n(\psi-\phi)(z)-S_k\phi(\sigma^n z)+O(1).
\]
The functional central limit theorem gives independent Brownian
increments on these disjoint blocks, with the variances in (Q3).
They have positive combined variance by the cosine expansion of
\(\phi\) in [January §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).
Bounded second moments after centering and scaling give convergence
of first absolute moments. This proves (Q3)–(Q4).

For the success probability, on \(R\ge n^{1/3}\), except with
vanishing probability, (Q6) and the bound on \(B\) imply
\(P>1/2\), so the sampled beginning wins. On \(R\le -n^{1/3}\)
the lower information bound implies \(P< e^{-n^{1/3}/2}\)
except with vanishing probability. Guessing an entry of such small
posterior has vanishing success irrespective of the decoding rule.
The omitted central strip has probability tending to zero.
For total variation use
\[
      \mathbb E\,d_{\rm TV}(\mathcal L(V\mid Y),\mathcal L(V))
                             =\mathbb E (1-e^{-L})_+ .
\]
The high side gives its lower bound by (Q6). All the converse
bounds for prescribed charts follow using only the lower tails.

## 3. Why the low side contributes no variation excess

A bounded information error alone would not imply the remaining
total variation assertion. Use a **one-sided** comparison with
the untrimmed low-frequency kernel. Let \(D=n^{1/3}\) and start
with the event \(R\le-D\). Retain strings satisfying
\[
 \begin{array}{ll}
   \nu[V]\ge e^{-(h+\eta)k},\\
   \nu[Z_l]/a_{Z_l}\le e^{-(b-\eta)l}
                         &(\zeta n\le l<n),\\
   \nu[Z_l]/(a_{Z_l}\nu[V])
           \le e^{-D/2-(b/2)(l-n-k)} &(l\ge n+k).
 \end{array}                                                     \tag{Q9}
\]
Here \(\eta\) is as in (Q7) and \(\zeta>0\) a sufficiently small
fixed number. The extra exclusions have probability \(O(e^{-cD})\).
For the last constraint use bounded distortion after \(n+k\)
and the exponential-moment estimate for the negatively drifting
sum of \(\psi-\phi+b/2\). This argument bounds the exceptional
event unconditionally, without assuming independence from \(R\).

Write \(A_-\) for the resulting low-side event,
\(H_{p,v}\) for the projection of
\(1_{A_-}1_{\{V=v\}}g_p\nu\) through \(T_p\), and \(g_p\)
for the actual conditional continuation density given the history.
We identify absolutely continuous measures with their densities.
Take a nonnegative Schwartz probability kernel \(\Phi\) with
compact Fourier support, for instance the normalized square of a
real band-limited Schwartz function. For \(r=e^{-0.01n}\),
\[
      \int\sum_v\|H_{p,v}-\Phi_r*H_{p,v}\|_1\,d\nu(p)=o(1).        \tag{Q10}
\]
For a proof first take a smooth low-pass kernel \(\Psi\) whose
Fourier transform is identically one near zero. Its dyadic
differences are annular. We use the following inverse-prior
version of (R6) for a band of radius \(T\gtrsim e^{0.005 n}\).

Set \(m=\lceil\lambda\log_2 T\rceil\) for an absolute sufficiently
small \(\lambda>0\) as in [FC10](fixed-chart.md), and choose
\(\zeta\) small enough that \(m\ge\zeta n\).
For any fixed smooth nonnegative annular cutoff \(F\) one has
\[
\begin{split}
 \int\sum_v\frac{1}{\nu[v]}\int F(\xi/T)
           |\widehat H_{p,v}(\xi)|^2d\xi\,d\nu(p)
 \le C\Big[&
    e^{(h+\eta)k}T^{-c_0}\\
 &+\sum_{m\le l<n}(l+1)e^{-(b-\eta)l}
              \big(1+e^{(h+\eta)k-c_1(n-l+k)}\big)\\
 &+\sum_{l\ge\max(m,n+k)}
                 (l+1)e^{-D/2-(b/2)(l-n-k)}\Big]               \tag{Q11}
\end{split}
\]
with absolute \(c_0>0\).

Indeed first replace \(g_p\) by any fixed bounded input multiplier
of norm at most one. For \(l<m\) the short common-prefix signed
estimate of (R6) costs \(O(T^{-c_0})\), by the disjoint-marker
bound **before** any prior factors. The reciprocal prior is at
most \(e^{(h+\eta)k}\), and one may insert it inside the box
estimates as in (Q5). For \(m\le l<n\) use (Q5) after shifting
the common prefix into the stationary chart, with the mass-to-width
bound (Q9). There is no split inside the matched block.
For \(l\ge\max(m,n+k)\) the marker is determined by the common
prefix, so its reciprocal prior combines with the remaining mass
and inverse width exactly as in the last line of (Q9). Drop the
restrictions after bounding that product and use (B10) in the
positive annular kernel majorant. Grouping widths costs \(O(l+1)\)
as before. This proves (Q11) at a fixed multiplier.

To restore \(g_p\), telescope it along finite suffixes of the
preceding history as in [FC4](fixed-chart.md). At length \(j\)
the \(2^j\) possible increments have supremum norm \(O(0.52^j)\).
For each \(p\), only one increment is used. In the squared Hilbert
norm on the left of (Q11), their sum over the disjoint history
pieces costs at most \(C 2^j 0.52^{2j}\) times the preceding
bound. Sum the norms, using \(\sqrt 2\cdot0.52<1\). The same
bound follows by passage to the limit.

The square roots of the right sides of (Q11) are summable over
dyadic bands \(T\gtrsim e^{0.005 n}\), with sum \(O(e^{-c'D})\).
Indeed \(b\) is sufficiently small relative to the absolute
\(c_0\), so the first terms give a geometric sum exponentially
small in \(n\). The second line has (Q7) and \(m\ge\zeta n\)
and occurs at only \(O(n)\) bands. The last line costs at most
a polynomial times \(e^{-D/2}\) through \(m=n+k\), with
geometric decay in \(m-n-k\) thereafter. On a fixed bounded
spatial interval use Cauchy–Schwarz in the markers and charts,
\(\sum_v\nu[v]=1\), and Plancherel. Outside \([-1,2]\) use
Schwartz tails and total input mass at most one. This proves
(Q10) with \(\Psi_{r'}\) in place of \(\Phi_r\), where
\(r'=e^{-0.005n}\). Finally
\(\|\Psi_{r'}-\Phi_r*\Psi_{r'}\|_1\le C r/r'\)
by the derivative bound. The triangle inequality gives (Q10).

Let \(F_{p,v}\) be the projection without the low-side restriction.
By the low-frequency relative mixing argument of (R5),
\[
   \int\sum_v\|\Phi_r* F_{p,v}-\nu[v]\Phi_r*f_p\|_1\,d\nu(p)
                                      \le C e^{-cn}.
\]

The densities \(f_p\) are approximated by \(\Phi_r*f_p\)
in mean \(L^1\) by dominated convergence. Positivity gives
\(\Phi_r*H_{p,v}\le\Phi_r*F_{p,v}\), so (Q10) yields
\[
      \int\sum_v\int
         (H_{p,v}(y)-\nu[v]f_p(y))_+\,dy\,d\nu(p)=o(1).
\]
The discarded part has mass at most
\(\Pr\{R>-D\}+O(e^{-cD})\). This proves the total variation
upper bound and finishes Theorem Q.

## 4. A numerical upper recovery factor for every initial chart

The common-run estimate (R12) can use **any exponent below**
\((\log 2)/4\), after choosing a sufficiently weak window.
Consequently, for every \(\delta>0\) and sufficiently weak strength,
in every prescribed chart the missing beginning is recoverable
with exponentially small error when
\[
                       \liminf k/n>(4+\delta)\alpha .           \tag{Q12}
\]
This improves the unspecified constant of the last-discrepancy
argument. It is a sufficient factor and not a claim of optimality.
The proof uses the geometry of level sets of a binary function in
place of a single forbidden block.

### All limiting difference shapes have small zero sets

Write \(x=x(z)\in[0,1]\) for binary rank and use
\(B(z)=[\epsilon]v(z)_2\) from [January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md).
It satisfies
\[
 B(sz)=\tfrac1{16}\left(B(z)+s(2x(z)-1)/\sqrt2\right),
 \qquad B(0)=B(1)=1/(15\sqrt2).
\]
Both codes of the midpoint have the same value, and the recurrence
propagates this to all dyadics. Thus \(B\) is continuous as a
function of binary rank by the quotient map from the compact shift.
On each binary interval of depth \(j\) its restriction, reparametrized
by \(u\in[0,1]\), is affine in \(u\) plus \(16^{-j}B(u)\).
It is strictly convex. Indeed its chord slopes at level \(j\),
indexed by the binary words \(s_1\cdots s_j\), are
\[
                 (4\sqrt2)^{-1}\sum_{i=1}^j 8^{-(i-1)}s_i .
\]
They are strictly increasing and the piecewise linear interpolants
converge uniformly. There can be no affine interval since each would
contain two consecutive fine chords with distinct slopes.
The four functions \(1,x,x^2,B\) are linearly independent:
quadratic restrictions to level \(j\) have quadratic coefficient
proportional to \(4^{-j}\), incompatible with the \(16^{-j}\) rule
for a non-affine quadratic \(B\).

Every nonzero \(F=A+L_1 x+Cx^2+D\,B(x)\) in the span
has a zero set of upper box dimension zero. If \(C=0\) use strict
convexity up to sign or the affine case. For \(C\ne0\), on each
level-\(j\) cell the function agrees to \(O_F(16^{-j})\) with a
quadratic of leading coefficient \(C\) in the original coordinate.
The set where that quadratic is within \(O_F(16^{-j})\) of zero
lies in at most two intervals of length \(O_F(4^{-j})\), by completing
the square. Thus the number \(N(j)\) of closed binary cells meeting
the zero set satisfies \(N(2j)\le C_F N(j)\). This gives a polynomial
bound in \(j\) by monotonicity.

Now take any linear combination
\[
             H=A_0+b_1 T_p-b_2 T_{p'},\qquad \|H\|_\infty=1 .
\]
Its distance in uniform norm on the shift from the unit sphere of
the above four-dimensional span tends to zero uniformly as the
strength tends to zero. Indeed the common endpoints give
\(|A_0|\le1,\ |b_1-b_2|\le2,\ |b_2|\|T_p-T_{p'}\|_\infty\le4\).
Write \(t=(u_p-u_{p'})_2,\ \Delta d=d_p-d_{p'}\) in the notation
of [the chart proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md).
By its corrected chart comparison and [DL4](review-deletion-lag.md),
\[
 \epsilon|t|+|\Delta d|\le C\|T_p-T_{p'}\|_\infty.
\]
The formula following January (12) gives
\[
  T_p-T_{p'}
     =\frac{\epsilon t}{2}(B(x)-B(0))
       +2\Delta d\, x(1-x)
       +O(\epsilon^2)(\epsilon|t|+|\Delta d|).
\]

Indeed \(G_p-G_{p'}=\epsilon t(B(x)+O(\epsilon^2))\).
Upon endpoint normalization \(B(0)=B(1)\) removes the change of
the leading denominator, and the derivative of the final fractional
factor in \(d\) contributes \(2x(1-x)+O(\epsilon^2)\).
Use \(T_p=x+O(\epsilon^2)\) on the bounded coefficient \(b_1-b_2\).
This proves the claim, including arbitrarily close distinct charts.

For every \(\tau>0\) there are a positive \(\delta_0\) and a finite
\(J\) such that, for all sufficiently weak strengths, each such \(H\)
admits some \(1\le l\le J\) for which at most \(e^{\tau l}\)
length-\(l\) cylinders meet \(\{|H|\le\delta_0\}\).
For each unit limiting shape choose \(l\) first by its zero count.
Compactness gives positive separation on the other finitely many
cylinders. The same tests work on a neighborhood, so a finite cover
of the limiting sphere and the uniform approximation suffice.

### Counting long common runs

For an initial pair of histories with different first digits (also
permitting one termination), consider \(H=A_0+b_1 T_p-b_2 T_{p'}\),
where \(b_i>0\) are arbitrary widths. Write \(M_w\) for its supremum
norm in absolute value on \([w]\). If \(j=|w|\),
\[
 M_w\ge c\epsilon^2\max(b_1,b_2)
       \big[(1/8-O(\epsilon^2))(1/2-O(\epsilon^2))\big]^j .       \tag{Q13}
\]
Indeed the two restricted charts have exactly \(j\) common history
digits. Use the endpoint coefficient inequality of (DL4), the
cross-ratio separation in January (12), and the uniform lower
child-width bound.

If the sampled continuation \(x\) and some competitor agree for
\(g\) signs and give identical readings, then
\[
                 |H(x)|\le b_2(1/2+O(\epsilon^2))^g.
\]
For any small fixed \(\delta_1>0\), through depths
\(j\le(1/4-\delta_1)g\) this is smaller than
\(\delta_0 M_{x|_j}\) for all sufficiently large \(g\),
by first choosing strength sufficiently weak and then taking \(g\)
large depending on the strength. The normalized restriction
\(H(w\cdot)/M_w\) is another unit difference of the required kind.
Use the block test successively until first crossing
\(j\ge (1/4-\delta_1)g\). The allowed leaves are within \(J\)
levels of that depth. At each tested node the sum of
\(e^{-\tau l}\) over permitted children is at most one, so the
leaf count is at most \(e^{\tau((1/4-\delta_1)g+J)}\). The
conditional probability of any such leaf is at most
\((1/2+O(\epsilon^2))^{(1/4-\delta_1)g}\).
The choices of \(\tau,\delta_1\) can be arbitrarily small, proving
the announced common-run exponent. Insert it in [the last-discrepancy
sum](one-reading.md) after (R12), and use \(\chi\to\log2\).
This proves (Q12). Requiring agreement with a single competitor
through all the later signs was never assumed: the bound is for
existence of any competitor at the specified finite horizon.

## 5. Exact optimizer among deterministic schedules

The optimization in [one-reading (R25)](one-reading.md) can be
solved without truncating the entropy expansion.

**Theorem S.** At sufficiently small positive strength, for each
sufficiently sparse density \(d>0\) the **unique** invariant mask
law maximizing \(\int H_*\) at that density is the uniformly phased
balanced mask
\[
 \omega_i=\lfloor(i+1)d+U\rfloor-\lfloor i d+U\rfloor,\qquad
                           U\sim{\rm Uniform}[0,1).              \tag{Q14}
\]
Here the upper limit on \(d\) can be taken absolute in the weak
window. Consequently the exact minimum density in (R25) is the
unique small positive solution of
\[
                  \int_0^1 H_*(\omega(d,U))\,dU=b .              \tag{Q15}
\]
Every attaining schedule with limiting density and limiting record
entropy must be generic for this law. Existence of a recovering
schedule of that density uses the zero-density completion of
[one-reading §10](one-reading.md). This does not claim that the
unaugmented rotation schedule recovers at equality.

We give details because a nearest-neighbor optimization by itself
cannot decide how to order short and long gaps. The entire hierarchy
of finite interactions selects the balanced order.

### 5.1. Entropy loss as endpoint information

Use \(H_0=\log 2\). For an invariant binary mask law of density \(d\),
condition on a mark at the origin and index the successive gaps
between marks by integers, with lengths \(g_i\ge1\).
The resulting gap law \(\xi\) is shift invariant and
\[
                  \mathbb E_\xi g_1\le\ell=1/d .
\]
Indeed the first-return transformation preserves the normalized
restriction, and the return tower levels are disjoint up to null
sets. For clarity the levels cover precisely the saturation of
the marked event by recurrence, so equality holds unless the
all-zero mask has positive mass. The gap law and \(d\) recover
the original law by counting each position of a return interval
once and assigning any remaining mass to the all-zero mask.

For fixed successive gaps \(w=(g_1,\dots,g_j)\), put
\(G_i=\sum_{k=1}^i g_k\). Define
\[
 \mathcal I_j(w)=I_\nu(z_0;z_{G_j}\mid z_{G_1},\ldots,z_{G_{j-1}}).
\]
These are nonnegative. The finite chain rule, then convergence of
conditional entropies and gap stationarity, give exactly
\[
       \int H_*\,d\lambda
             =d\left(H_0-\sum_{j\ge1}
                               \mathbb E_\xi\mathcal I_j\right) .   \tag{Q16}
\]
Here \(\lambda\) is the original invariant mask law. We minimize
the displayed loss over gap laws of mean at most \(\ell\).

Write \(L=\lfloor\ell\rfloor\). The balanced gap law \(\xi_*\)
is given by the successive differences of \(\lfloor i\ell+U\rfloor\)
with uniform phase. In fact (Q14) marks the integers
\(\lceil(k-U)/d\rceil-1\). Given a mark at zero, its continuous
residual phase after rescaling is uniform on a unit interval,
so its gaps have law \(\xi_*\). More explicitly \(U\) is uniform
on \([1-d,1)\) under this conditioning, and the initial crossing
has phase \((1-U)/d\); endpoints are null.
A word is called balanced at slope \(\ell\) if the sum along
each contiguous subword of length \(i\) belongs to
\[
               \mathcal A_i=\{\lfloor i\ell\rfloor,
                                         \lceil i\ell\rceil\}.
\]
These are precisely the positive-mass words of \(\xi_*\).
Indeed for all sums starting at the initial digit, including
\(G_0=0\), the conditions on differences are equivalent to
\(\max_i(G_i-i\ell)-\min_i(G_i-i\ell)<1\).
This gives a nonempty phase interval of positive length for the
prescribed word. The statement covers integer and rational slopes.

Two properties will be used.

* At each word length there is at most one balanced word with
  two allowed right extensions, and likewise on the left. Indeed
  words of length \(j\) correspond to the half-open phase intervals
  cut by \(0,-\ell,\ldots,-j\ell\) modulo one. One further symbol
  inserts at most one new cut. Reversal uses the same language.
* In any two balanced words of the same length, the numbers of
  occurrences of a fixed length-\(m\) subword differ by at most
  \(2m\), independently of the total word length. Its phase interval
  has endpoints at two orbit points whose indices differ by at most
  \(m\). The centered indicator of an interval of length
  \(\{k\ell\}\), \(|k|\le m\), is a translated difference of
  fractional-part functions at phases \(k\ell\) apart. Thus sums
  along a phase orbit telescope up to at most \(|k|\) terms of
  each sign, with oscillation at most \(2|k|\). A full phase
  interval is trivial. The number of distinct length-\(m\) words
  is at most \(m+1\).

### 5.2. The ordered interaction on long gaps

Write \(t=r^2\), \(m_j=\lfloor j\ell\rfloor\) in this proof only.
There exist positive constants \(c_j\) depending on the slope
and the experiment, with
\[
 c_1=\tfrac12\epsilon^4 t^L,\qquad
                  c_{j+1}/c_j\le C r^{2L},                      \tag{Q17}
\]
such that for \(j\ge2\) and any word whose two length-\((j-1)\)
subwords are balanced,
\[
         \mathcal I_j(w)
                 =c_j\,t^{G_j-m_j}\big(1+O(r^L)\big).            \tag{Q18}
\]
All constants here are uniform in \(j\) and in large \(L\).
In particular \(G_j-m_j\) on these words is in \(\{-1,0,1,2\}\),
so the error in (Q18) is also \(O(c_j r^L)\) in absolute units.

To prove this uniform assertion, prescribe intervening signs
\(s_1,\ldots,s_{j-1}\) and put
\[
   A=K^{g_1}L_{s_1}K^{g_2}\cdots L_{s_{j-1}}K^{g_j},\qquad
                    L_s=1+\epsilon s f
\]
with \(L_s\) acting by multiplication. Denote by \(A_{uv}\) the
entries on \(e_0=1,e_1=f\), \(u,v\in\{0,1\}\).
By the heat-word identity, the intervening signs have probability
\(2^{-(j-1)}A_{00}\), and the conditional endpoint law at
\(x,y=\pm1\) is proportional to
\[
       A_{00}+\epsilon x A_{10}+\epsilon y A_{01}
                                          +\epsilon^2 xy A_{11}.
\]
The conditional covariance is therefore
\[
             \epsilon^2 (A_{00} A_{11}-A_{10} A_{01})/A_{00}^2.
\]
For all gaps at least \(L\), both endpoint biases are
\(O(\epsilon^2 r^L)\) by propagation from the nearest observed
letter, using reversibility at the left end. Their covariance
is \(O(\epsilon^2 r^{2L})\) for \(j\ge2\), also by the estimates
below. For a pair of binary signs of such biases, mutual information
equals half the squared covariance times \(1+O(r^L)\).
Indeed the four deviations from product probability are the
signed covariance divided by four. Taylor expansion of relative
entropy about the product law gives the assertion uniformly,
including at covariance zero.

Set
\[
 \begin{split}
  N_1&=A_{00},\qquad
  N_2=\frac{A_{00}A_{11}-A_{10}A_{01}}
                    {r^{G_j}(1-\epsilon^2)^{j-1}},\\
  D(w)&=2^{-(j-1)}\sum_{s_1,\ldots,s_{j-1}}
                                        N_2^2 N_1^{-3}.
 \end{split}
\]

These two normalized minors, and hence \(D(w)\), depend only on
the internal gaps \(g_2,\ldots,g_{j-1}\). The conditional information
calculation gives
\[
 \mathcal I_j(w)=\tfrac12\epsilon^4 t^{G_j}
               (1-\epsilon^2)^{2(j-1)} D(w)(1+O(r^L)).          \tag{Q19}
\]
It remains to control the oscillation of \(\log D(w)\) over the
balanced language independently of the length.

Represent \(N_1,N_2\) on the simultaneous normalized vector and
exterior-square states of the heat product. Use leading vectors
\(e_0\) and \(E=e_0\wedge e_1\), normalized leading coordinates
one, and let \(X\) denote both transverse remainders, with zero
initial value. Process the product from right to left. Applying
\(L_s\) and \(\wedge^2 L_s\) gives positive leading multipliers
\(a_1(s,X),a_2(s,X)\), with
\[
                a_1(s,0)=1,\qquad a_2(s,0)=1-\epsilon^2 .
\]
Indeed the leading two-by-two block has diagonals one by the
cosine symmetry, and off-diagonals \(s\epsilon\).
Normalize each result by its leading multiplier, then apply heat
for the internal gap \(g\). After removing the leading heat
factors \(1,r^g\), the transverse heat norms are \(r^g\) and
\((r^4/r)^g\). The resulting map \(F_{g,s}\) preserves the ball
\(\|X\|\le C r^L\) and has Lipschitz constant \(\le C r^g\)
there, because the normalized multiplication maps have uniformly
bounded derivatives and values on a fixed neighborhood of zero.
Thus \(N_1\) and \(N_2\) are products of \(j-1\) factors
\(1+O(r^L)\), justifying the covariance bound above by
\(r^{jL}\exp(Cj r^L)\le C' r^{2L}\) for \(j\ge2\).

Put
\[
   W_s(X)=\big(a_2(s,X)/(1-\epsilon^2)\big)^2 a_1(s,X)^{-3},
 \qquad (\mathcal P_g f)(X)
        =\tfrac12\sum_{s=\pm} W_s(X) f(F_{g,s}X).
\]
Writing \(\overline W=\tfrac12\sum_s W_s\), we have
\(D(w)=(\mathcal P_{g_{j-1}}\cdots\mathcal P_{g_2}
\overline W)(0)\). The normalized terminal function
\(\overline W\) takes value one at zero. These operators on
positive functions preserve a fixed bound on
\(\operatorname{Lip}(\log f)\) since the weights are uniformly
log-Lipschitz and \(C r^L<1\). Within that bound,
\[
 \operatorname{Lip}(\log\mathcal P_g f-\log\mathcal P_g f')
          \le C r^L\operatorname{Lip}(\log f-\log f').           \tag{Q20}
\]
To see this, interpolate the logarithms. The derivative of the
logarithm of the output is the weighted mean of
\((\log f-\log f')(F_{g,s}X)\). Each term has Lipschitz constant
at most \(C r^L\operatorname{Lip}(\log f-\log f')\).
The normalized weights are uniformly Lipschitz and the difference
between the two terms at a fixed \(X\) is bounded by this same
quantity by the diameter of the state ball. Integrate the derivative
to obtain (Q20).

Normalize the successive operator products by their values at zero.
Each step adds to \(\log D\) the quantity
\(\log(\mathcal P_g f)(0)\) with \(f(0)=1\). It is \(O(r^L)\),
and changing the earlier gaps while retaining the last \(m\) gaps
of this recursion, including the new one, changes the increment
by at most \(Cr^L(Cr^L)^{m-1}\), by (Q20) and normalization.

Specifically telescope each increment by starting afresh at
\(\overline W\) with just its last \(m\) gaps, \(m=1,2,\ldots\),
up to the available length. This represents \(\log D\) as sums of
local functions over internal subwords, the length-one function
bounded by \(Cr^L\), and the length-\(m\) functions for \(m\ge2\)
bounded by \(Cr^L(Cr^L)^{m-2}\).
The interiors of all words in (Q18) are balanced. By the bounded
occurrence discrepancy in §5.1, the oscillation of \(\log D\)
there is \(O(r^L)\), since the \(m\)-th bound is multiplied by at
most \(2m(m+1)\). Choose a single infinite balanced gap sequence and
use \(D_j\) from its first \(j\) gaps. Then \(D_2=1\), and
\(D_{j+1}/D_j=\exp(O(r^L))\) by the increment formula.
Taking \(c_j=\tfrac12\epsilon^4 t^{m_j}(1-\epsilon^2)^{2(j-1)}D_j\)
for \(j\ge2\) proves (Q17)–(Q18).

## 6. Charging earlier defects in the gap law

For any invariant gap law \(\xi\) with mean at most \(\ell\), put
\[
 \begin{split}
 p_1&=\ell-\mathbb E_\xi g_1+
            \mathbb E_\xi\operatorname{dist}(g_1,\mathcal A_1),\\
 p_j&=\Pr_\xi\{g_1\cdots g_j\text{ fails balance, but its
               prefix and suffix of length }j-1\text{ pass}\},
                                               \qquad j\ge2,\\
 V_j&=\sum_{|w|=j}|\xi[w]-\xi_*[w]|,\qquad
 B_j=\mathbb E_\xi(m_j-G_j)_+ .
 \end{split}
\]
The constants \(c_j\) below are those of (Q17).
There is an absolute \(K\) with
\[
                V_j+B_j\le \sum_{i=1}^j K^{j-i+1}p_i.           \tag{Q21}
\]

Indeed \(V_1+B_1\le C p_1\) by moving all gaps to the nearest
allowed integer and comparing the new mean to \(\ell\).
For \(j\ge2\), call a word old-bad if its prefix or suffix of
length \(j-1\) fails balance. This costs at most \(2 V_{j-1}\)
in total probability and none under \(\xi_*\).
Discard those entries. For each middle word \(w\) of length
\(j-2\), the remaining table \(\xi[awb]\) indexed by the two
endpoint gaps \(a,b\) has at most two rows and two columns.
The sums of the absolute differences of row and column marginals
from the balanced tables are \(O(V_{j-1})\) over all middle words.
This controls all entries of tables with one row or one column.
In a two-by-two table at least one corner is forbidden by the
total sum: the extreme sums differ by two. Its actual mass is
charged to \(p_j\), and the three remaining entries are determined
by the margins and this corner. Thus
\(V_j\le C(V_{j-1}+p_j)\).
On old-bad words use
\[
   (m_j-G_j)_+\le(m_{j-1}-G_{j-1})_+ +(L-g_j)_++1 .
\]
Elsewhere this positive part is at most one and is charged to \(p_j\).
Consequently \(B_j\le B_{j-1}+p_1+2V_{j-1}+p_j\), proving (Q21).

**Loss at the first defect.** For \(j=1\) the exact information
at lag \(g\) is
\[
  \mathcal I_1(g)=\tfrac12\big((1+u)\log(1+u)
                  +(1-u)\log(1-u)\big),\quad u=\epsilon^2 r^g .
\]
It is a positive-coefficient sum of powers \(t^{mg}\) starting
with \(\epsilon^4 t^g/2\). Subtract the affine line through its
values at the two allowed gaps, or the supporting line of slope
midway between its two neighboring differences at an integer
slope. The residual on the integers is nonnegative.

The first power alone gives residual at least \(c c_1\) times
distance to the allowed gaps and negative slope of magnitude
at least \(c c_1\), with \(c>0\) absolute since \(t\) stays near
\(1/4\). Taking expectations gives
\[
           \mathbb E_\xi\mathcal I_1-\mathbb E_{\xi_*}\mathcal I_1
                                \ge c c_1 p_1.                   \tag{Q22}
\]

For \(j\ge2\), in the variable \(k=G_j-m_j\) subtract \(c_j\)
times the affine line \(L_j(k)\) supporting \(t^k\) on the integers
through \(0,1\) if \(j\ell\) is nonintegral. At integral \(j\ell\)
use the line through zero in the index, with value one and slope
midway between the two neighboring differences. Its expectation
under \(\xi\) is at least that under \(\xi_*\) by the mean bound.
The residual of \(t^k\) is at least an absolute positive constant
whenever \(m_j+k\notin\mathcal A_j\). On newly bad words the two
shorter subwords pass, so failure is exactly such an excluded total.
Thus (Q18) shows that the residual of \(\mathcal I_j\) is at least
\(c c_j\) there, taking \(L\) sufficiently large. On balanced
words its absolute value is \(O(c_j r^L)\), costing at most
\(C c_j r^L V_j\) in the difference of expectations. On old-bad
words use only \(\mathcal I_j\ge0\) and
\((L_j(k))_+\le C(1+(-k)_+)\). By the preceding old-bad bound on
\((-k)_+\), the total negative contribution is at most
\(C c_j(V_{j-1}+B_{j-1}+p_1)\).
Consequently
\[
 \mathbb E_\xi\mathcal I_j-\mathbb E_{\xi_*}\mathcal I_j
       \ge c' c_j p_j-C' c_j(V_{j-1}+B_{j-1}+p_1),              \tag{Q23}
\]
using the recurrence for \(V_j\) and decreasing \(c'\).

Now sum (Q22)–(Q23). By (Q21) and \(c_{j+1}/c_j\le C r^{2L}\),
each defect \(p_i\) is charged at later indices at most
\(C'' r^{2L}c_i p_i\) by a convergent geometric series.
For all sufficiently large \(L\), the net loss is therefore at
least \(c''\sum_i c_i p_i\), strictly positive unless all \(p_i=0\).
In the equality case (Q21) identifies every gap marginal with
\(\xi_*\), and the gaps have mean exactly \(\ell\). The return
tower of §5.1 identifies the unique optimizing mask law.
This proves the first assertion of Theorem S, with control uniform
even for arbitrarily close rational approximants to the slope.

### 6.1. Passing to the optimum density

For small \(d\) the maximum entropy \(s_{\max}(d)\) is thus the
left side of (Q15). It is strictly increasing with slopes bounded
above and below in the sense of difference quotients. Indeed for
\(d<d'\) add independent marks at the zero positions of an optimal
\(d\)-mask to achieve \(d'\); every new mark increases record entropy
by at least an absolute constant times its expected occurrence.
For the upper bound thin an optimal \(d'\)-mask to density \(d\)
and charge at most \(\log2\) per lost mark. These bounds follow by
averaging the finite-mask comparisons of [one-reading §10](one-reading.md)
and using (R20). They include \(d=0\). Since \(b=O(\epsilon^4)\),
the crossing \(s_{\max}(d)=b\) is in the sparse region. This proves
(Q15) by (R25). Every empirical limit of a schedule attaining that
density and admitting a limiting record entropy must maximize the
entropy at its density, by (R14) and (R20). Its empirical measures
therefore converge to the unique optimizer.

Equation (Q15) can be evaluated by (Q16), averaging finitely many
rotation words per \(j\). For a cutoff \(m\ge1\) the neglected loss
per selected sign is \(O(\epsilon^4 r^{2(m+1)L})\) for fixed \(m\),
by (Q17)–(Q19).

### 6.2. An explicit next correction

Write \(F_j\) for the linear interpolation of \(g\mapsto r^{jg}\)
at positive integer gaps. The balanced law yields uniformly in
large \(L=\lfloor1/d\rfloor\)
\[
 \begin{split}
 s_{\max}(d)=d\big[H_0
 &-\tfrac12\epsilon^4 F_2(1/d)
  -\tfrac1{12}\epsilon^8 F_4(1/d)\\
 &-\tfrac12\epsilon^4(1-\epsilon^2)^2 F_2(2/d)
                             +O(\epsilon^4 r^{6L})\big].          \tag{Q24}
 \end{split}
\]
The first two losses are the first two terms of the exact
nearest-neighbor calculation. For the two-gap conditional mutual
information the intervening sign gives endpoint biases
\(\epsilon^2 r^{g_1}s_1,\epsilon^2 r^{g_2}s_1\) and covariance
\(\epsilon^2(1-\epsilon^2)r^{g_1+g_2}\) exactly by symmetry.
The relative entropy expansion has quadratic term
\[
   \frac{\operatorname{Cov}^2}
        {2(1-\epsilon^4 r^{2g_1})(1-\epsilon^4 r^{2g_2})}
\]
and a remainder \(O(|\operatorname{Cov}|^3)\) by the uniform
positive product probabilities. Its replacement by half the squared
covariance thus costs \(O(\epsilon^4 r^{6L})\). The two-gap sum
is balanced at mean \(2/d\), giving \(F_2(2/d)\). All longer
interactions are covered by the cutoff estimate above. Keeping
the right side as a function of the trial density avoids expanding
across a possible integer breakpoint.

## 7. Recognizing all endpoint marks of the infinite tangent

This section concerns \(h<\chi\), allowing **either** sign of
support pressure. Use the tangent setup of
[review-tangents](review-tangents.md). To fix notation, \((p,z)\)
is a typical stationary two-sided pair, \(R\) lies in a fixed
compact positive scale range, \(p=\overline{u_j}p^{(j)}\)
with \(u_j\) the chronological word of the preceding \(j\) signs,
\(W_j=W_{u_j}(p^{(j)})\), \(P_j=\nu_{p^{(j)}}[u_j]\).
Set
\[
      F_j(x)=\frac{R}{W_j}
          \big(T_{p^{(j)}}(x)-T_{p^{(j)}}(u_jz)\big),\qquad
      \tau_j=P_j^{-1}(F_j)_*\nu_{p^{(j)}} .
\]
Then \(\tau_j\) increase to the locally finite measure \(\tau\),
and \(F_{j+1}(s x)=F_j(x)\) for \(s\) the added preceding sign,
with exactly matching mass on that cylinder. Earlier ancestors
contribute through \(\tau_{j+1}-\tau_j\).
Let
\[
              a_*=\kappa_1/\kappa_0,\qquad
              d_*=\log(\kappa_0/2)/\log a_*
\]
using the leading two eigenvalues of \(M_+\) **at the experiment's
own parameter**. Here \(d_*\) denotes the constant-sign endpoint
exponent, unrelated to the Bernoulli density threshold. It is
\(\alpha_c\) in the tangent notation.

**Theorem E.** Almost surely the points \(y\) satisfying both
\[
 \begin{split}
   &\liminf_{r\downarrow0}\tau([y-r,y+r])/r^{d_*}>0,\\
   &\text{on at least one side of }y\text{ the lower local
      dimension of }\tau\text{ is strictly above }d_*
 \end{split}                                                    \tag{Q25}
\]
are exactly the values \(F_j(x)\) of eventually constant codes in
finite ancestors. The lower local dimension on a missing side is
taken to be infinite.

The side of strictly larger dimension is the right for a terminal
plus run and the left for a terminal minus run. At any such point
choose a fixed ancestor and any fixed cylinder of that code after
which it is constant. Its contribution alone gives the ball mass
up to an additive \(O_y(r^{d_*+\delta_y})\), with \(\delta_y>0\).
There is no averaging of the endpoint set in the conclusion.
The use of every sufficiently small radius in the first test,
rather than merely a subsequence, is important.

### 7.1. Inputs and the sparse-word bound

We use two estimates from the tangent construction. On each
bounded window and for \(\eta>0\) sufficiently small, one has
\[
   (\tau_{j+1}-\tau_j)([y-r,y+r])
             \le C_{\eta,p,z} e^{-c j}r^{d_*-\eta},              \tag{Q26}
\]
for \(0<r\le1\), with \(c>0\) independent of sufficiently small
\(\eta\). This is the exponentially small sibling estimate with
the uniform Frostman bound on the stopped pieces. We also use the
strict mass-to-width loss on positive switch frequencies. In the
form needed here, for each sufficiently small \(\theta>0\), there
is \(\delta(\theta)>0\) such that in **every** initial chart,
for \(t\) sufficiently small, the mass of all first-width-\(t\)
cylinders meeting a common interval of length \(C t\) and having
at least a proportion \(\theta\) of internal sign changes is
\[
                           O(t^{d_*+\delta(\theta)}).             \tag{Q27}
\]

Here is a derivation of the latter bound. For every invariant
ergodic binary input \(\omega\), the exponent controlling local
word mass in [the trial argument](intervals.md) is
\[
  \int\psi\,d\omega+
       (h_\omega-\chi_\omega)_++d_*\chi_\omega .
\]
When \(h_\omega>\chi_\omega\), it is at most
\(-(1-d_*)\chi_\omega<0\) by \(P(\psi)=0\) and the strict
constant-sign exponent \(d_*<1\).

When \(h_\omega\le\chi_\omega\), it is strictly negative except
at the constant histories. For completeness, replace \(\psi,\phi\)
in invariant integrals by \(\varphi_1-\log2,\varphi_2-2\varphi_1\)
of [bridges §6](bridges.md). Their prefix sums differ by bounded
amounts by the minor comparisons. Put
\(F=(1+2d_*)\varphi_1-d_*\varphi_2-\log2\).
It vanishes at both constant histories. At fixed heat multiplier
\(r_0\) near \(1/2\), the second-order symbol-dependent term is
\[
 \epsilon^2\sum_{l\ge1}
   \big((1+2d_*)r_0^l-\tfrac12d_*r_0^{3l}\big) z_0z_l .
\]
Indeed in the symmetric leading vector the first-order transverse
coordinate is in mode \(1\), with letter forcing \(\sqrt{r_0}\)
and subsequent ratio \(r_0\). In the second exterior power the
transverse coordinate is \(e_0\wedge e_2\) with forcing
\(r_0^{3/2}/\sqrt2\) and ratio \(r_0^3\). The off-diagonal
multiplication back into the leading coordinate supplies the same
forcing factor by symmetry. The two-by-two leading determinant
also gives a symbol-independent term. Uniform analytic contraction
on a slightly enlarged parameter domain and Cauchy's estimate
bound the remaining variation at agreement length \(k\) by
\(C\epsilon^4\lambda^k\), \(\lambda<1\). Here \(d_*\) may be
kept as a bounded external coefficient in the expansion. Odd terms
vanish by sign conjugation.

Subtract the value at the constant continuation of the first
symbol. The pair coefficients are positive, and the lag-one
deficit in expectation is at least
\(c\epsilon^2\omega\{z_0\ne z_1\}\). The expected remainder after
subtraction is at most \(C'\epsilon^4\omega\{z_0\ne z_1\}\),
by summing the geometric bound at the first change.

The same gap after integration over ergodic components holds for
the conditional predictor entropy \(b_\omega\) in place of
\((h_\omega-\chi_\omega)_+\), by (2) of [intervals](intervals.md).
Thus on empirical neighborhoods with positive switch frequency
the trial count \(e^{n(b_\omega+o(1))}\) times individual masses
\(e^{n(\int\psi\,d\omega+o(1))}\) is strictly below
\(e^{-n d_*\chi_\omega}\) with linear slack. Take a finite cover
of the compact invariant laws with switch frequency at least
\(\theta/2\) as in that proof, use periodic empirical extension
and sum over the logarithmically many depths. This proves (Q27).
Dropping the strict margin for unrestricted words gives the uniform
\(O_\eta(t^{d_*-\eta})\) bound used in (Q26).

### 7.2. Angular separation of sparse candidates

We use the small-ball bound [PB12](phase-boundary.md) at the
fixed experiment. Although stated there at the upper root, its
proof uses only (B5), (B8), the \(0.11\) cone lower ratio,
the cylinder mass floor for the angular variable in the form
of an upper power bound, and uniform width estimates. All hold
throughout the weak window. Thus for constants \(D>0,\ c_0>0\),
whenever \(x,x'\) first split at index \(l\),
\[
   \Pr_p\{|T_p(x)-T_p(x')|\le t\}
                           \le C(t e^{D l})^{c_0}.              \tag{Q28}
\]
Every \(p^{(j)}\) has the same marginal law. In particular all
eventual endpoint values in one ancestor are distinct almost surely.
All ancestors and all endpoint pairs can be included at once.

Fix a sufficiently small absolute-in-\(n\) number \(a>0\) so that
\(Da<1/4\). For each \(n\) use every ancestor \(0\le j\le n\)
and test all eventually constant tails with changes confined to
the first \(C_* n\) positions and with at most \(\theta_* n\)
changes. Here \(C_*\) is fixed large enough for any first-crossing
word at width \(W_j e^{-n}\) with these ancestors, plus two signs.

Take \(a\) also smaller than half the minimum such depth divided
by \(n\), for large \(n\). The log cardinality of the list divided
by \(n\) is as small as desired by taking \(\theta_*>0\) small,
since it is bounded by a binary entropy count. Apply (Q28)
and a union bound over pairs, ancestors and \(n\). Almost surely,
for every sufficiently large \(n\), in each of the indicated
ancestors, two tested values at distance at most \(e^{-n/2}\) in
normalized chart units **agree for at least \(\lfloor an\rfloor\)
input digits**. This property holds at all scalar locations.
It requires no independence between ancestors.

### 7.3. From approximants at consecutive scales to a single address

Take a bounded window for \(y\). For any rate of sparsity
\(0<\theta<\theta_*/(4C_*)\) choose
\(J_n=\lfloor\lambda n\rfloor\) with \(\lambda>0\)
small enough that \(P_{J_n}^{-1}\le C e^{\delta(\theta)n/2}\)
and \(J_n<an/4\). Use the following decomposition in the
\(e^{-n}\)-ball through \(y\).

* Ancestors beyond \(J_n\) contribute at most
  \(O(e^{-(d_*+\delta')n})\) with some \(\delta'>0\) by (Q26),
  taking \(\eta<c\lambda/2\).
* In \(\tau_{J_n}\), stop at width
  \(W_{J_n}e^{-n}\) in the normalized chart. All words with
  proportion of changes at least \(\theta\) together contribute
  \(O(e^{-(d_*+\delta(\theta)/2)n})\) by (Q27), the scaling
  \(F_{J_n}\), Gibbs domination and the choice of \(\lambda\).

Both estimates are uniform on bounded \(y\)-windows. Call the
remaining relevant words sparse. Each has a representative in
the list of §7.2 by continuing its last sign forever. Its value
under \(F_{J_n}\) is within \(C e^{-n}\) of \(y\).

If the ball lower bound in (Q25) holds, there is at least one
sparse representative for every large \(n\). Select any such
representative \(x_n\). Compare successive representatives in
ancestor \(J_{n+1}\), prepending to \(x_n\) the single new sign
if \(J_{n+1}=J_n+1\). The old value is unchanged in tangent
coordinates. Both extended codes pass the list test at \(n+1\)
by the slack in \(\theta\) and the depth bound. Their scalar
values differ by \(O(e^{-n})\) even in normalized chart units.
Thus they agree through at least \(\lfloor a(n+1)\rfloor\)
digits for large \(n\).

Start at a sufficiently large \(n_0\) and put \(j_0=J_{n_0}\).
Inductively every \(x_n\) includes the full connecting past down
to ancestor \(j_0\), since the number of prepended coordinates
is at most \(J_n<an/4\). After removing this past, successive
codes agree on their first \(\lfloor an/2\rfloor\) digits.
They converge in the symbolic topology to a code \(x\) with
\(F_{j_0}(x)=y\). The upper density of changes in \(x\) is at most
\(C'\theta\): for each depth \(m\) take
\(n=\lceil 2(m+1)/a\rceil\) and count changes in \(x_n\).

Run this argument for a sequence of \(\theta\downarrow0\).
The addresses so obtained all agree after passage to a common
ancestor for each pair, provided all the chosen \(\theta\)'s are
sufficiently small. Indeed two addresses with upper change density
less than \(\theta_* /(2C_*)\) at a fixed ancestor and equal
scalar value must coincide. Truncate them at first width
\(W_j e^{-n}\), continue their last signs, and use §7.2 at all
large \(n\). Adding finitely many past signs does not affect upper
change density. Thus the limiting address has **zero** change
density. Up to passage to older ancestors it is the unique such
address at this value.

### 7.4. The two sides distinguish genuine endpoints

Along a zero-change-density address the log mass of its
length-\(l\) cylinder is \(l\log(\kappa_0/2)+o(l)\), and its log
width is \(l\log a_*+o(l)\). Indeed both log potentials have the
same invariant means at the two constant signs, and every empirical
limit is supported on these signs. The assertions hold with \(O(1)\)
errors along an eventual constant tail, by summable variation.
All normalized input continuations are uniformly Gibbs comparable.

If \(x\) is not eventually constant, it uses each sign infinitely
often. At every next plus digit the whole sibling obtained by a
minus and then two more minuses lies strictly to the left of the
sampled output and within the parent width of it. This follows
from the near-half child width ratios. Similarly each minus digit
gives a right piece. Each such sibling piece has mass bounded below
by a fixed multiple of the parent mass. Therefore both one-sided
lower local dimensions are at most \(d_*\), contrary to (Q25).

Finally suppose \(x\) is an eventual constant address in a fixed
ancestor \(j\). The successive constant-tail cylinders have mass
comparable to their widths to power \(d_*\) and uniform successive
ratios, so their contribution gives the first condition of (Q25)
at all radii. Fix any cylinder of this address in ancestor \(j\)
after which the code is constant. Use the decomposition in §7.3
at one fixed small \(\theta\), choosing also \(\lambda<\theta_*/4\).
Represent \(x\) in ancestor \(J_n\) by prepending the connecting
signs. This exact eventual code belongs to the tested list at all
large \(n\) since it has at most \(J_n+O(1)\) changes confined to
its first \(J_n+O(1)\) digits. All sparse representatives for the
ball thus agree with it through depth \(\lfloor an\rfloor\).
This includes the entire chosen fixed cylinder after the connecting
past. Their actual stopped words are at least this long.

The two exponentially smaller errors in §7.3 therefore bound all
other contributions, including on the side where the fixed cylinder
has no mass. The equality of measures on the connecting cylinder
uses the exact conditional restriction in the definition of
\(\tau_j\). Interpolating radii between successive \(e^{-n}\)
proves the asserted additive error and the strict side test.
Countable choices of windows, reference cylinders and sparsity
parameters suffice throughout. This proves Theorem E.

## 8. Audit of the one-reading proofs

I find the arguments in [one-reading §§1–11](one-reading.md)
sound under the weak-window hypotheses and the indicated earlier
theorems. The following checks isolate where restrictions on
conditioning, charts or rates matter.

* **Weighted siblings.** In (R3), the square on a box restricted
  to marker \(v\) costs \(C_\epsilon R^\eta\nu([I]\cap D_v)\),
  not the unrestricted majorant for each marker. This follows
  from the same Gaussian estimate using (B2) on just one of the
  two integrations. All terms after Taylor expansion of the small
  phase error have the same support restriction. Thus summing
  Cauchy–Schwarz over disjoint markers is valid. The smooth low
  kernel in (R4) at \(tR_0\le1\) has uniform rescaled derivatives.
  The product comparison for that low kernel uses its positive
  majorant, after which dropping the matched label is legitimate.
  Formula (Q5) above further allows inverse-prior weights.
* **Middle bands.** In (R6) discard additional restrictions only
  after taking the absolute kernel on long prefixes.
  The short prefixes use the signed frequency estimate, whose
  future weights are fixed after the common word has been specified.
  The trim \(G\) is independent of the varying chart. If \(l<n\)
  then the residual label starts at \(n-l\), and if \(n\le l<n+k\)
  opposite first signs of the residual tails prohibit a matching
  block. For the second exponential on the intermediate sum the
  greatest exponent occurs at \(l=n\), as used in the proof.
  The crossing margin \(bn-\chi k\) belongs to the genuinely
  long-prefix term \(l\ge n+k\).
* **Prescribed chart.** In (R7) conditioning after a word changes
  the input law to another continuation, so the full uniformity in
  (FC13) is available. The smoothing comparison in (R8) is in
  total variation **after** convolution. One cannot replace the
  charts in total variation merely from their uniform closeness.

  The exponent comparison is
  \((\chi_2-\chi)d>\chi(1-d+a)\), i.e.
  \(d>(\chi/\chi_2)(1+a)\), while the stationary test needs
  \(\chi a<b(1-d)\). Their strict intersection is exactly (R2).
  The cancellation of prefix masses in averaging is valid by
  reversal and disjointness of the reversed cylinders at one length.
  In (R11) the ball test is used only to prove a probability bound
  on the prefix count, so (R12) may still condition just on the
  prefix. The proof of (Q12) gives a more explicit sufficient factor.
* **Adaptive records.** The residual specification after a stopped
  prefix in (Z2) depends only on its length among compatible words.
  Hence at most \(O(l)\) fixed continuation estimates suffice.
  In (Z3) the conditional likelihood ratios are bounded by summing
  the log variations of individual specified signs, with actual
  heat updates at omitted sites. This bound survives normalization
  even when the probability of the entire event is tiny.
  In (Z4) the truncated specifications are counted **before**
  normalization, with small enough density to absorb the reciprocal
  probability bound. In (Z6) the comparison law uses the same
  external scalar and seed with fresh signs only. The resulting
  nonnegative supermartingale permits arbitrary query order and
  repeated positions. Conditional disintegration formulas can be
  fixed simultaneously because the finite cylinders are countable.
* **Stopped inverse likelihoods.** In (M2) the products
  \(1_{\rm match}/\nu[\text{outcome}]\) have total mass one, even
  when stopped adaptively by the record information. Before the new
  sign, for a matched nonterminal label, conditioning on the common
  label and two frozen prefixes leaves independent continuations.
  The two conditional new-sign laws approach the common-record-only
  law by filter contraction across the intervening sites. Thus the
  low band gains exponential decay without a reciprocal-mass loss.
  The high band pays only the deterministic upper bound on the
  stopped reciprocal weight. In (M5) the shifted stopping budget
  depends on the prefix information bin, with the opposing bin
  factors cancelling. The strict distance test is open, giving
  the required upper estimate in the weak-limit passage.

* **Critical schedules.** In §8.5 the fluctuation comparison does
  not assume independent mask information and width fluctuations.
  Conditional variance scale \(O(\epsilon^4 b n)\) for the thinned
  record makes its lower tail smaller than the fixed Gaussian
  upper tail at the selected thresholds. Changing an initial
  segment changes the log probabilities by bounded amounts, so
  the infinite upper excursion event is a tail event.
  In §10.3 the grid numerator is the mass of the sampled complete
  word in its cell. Split contributions exhaust the rest compatible
  with the supplied digits. The exponential moment for excess
  selected digits is uniform after making \(b\) sufficiently small
  relative to the fixed exponent in (M1). At the endpoint
  perturbation one must keep \(K\) fixed while sending \(n\) to
  infinity. The product-measure likelihoods need only an \(L^2\)
  bound at that fixed \(K\). Approximating the fixed-prefix optimal
  error as a bounded measurable function of the infinite mask by
  cylinder functions is therefore legitimate.
* **Irregular schedules.** The rate hypothesis in §9 supplies the
  required uniform entropy estimate over shifted masks because
  the start offset is a bounded multiple of \(L\) and the tested
  lengths exceed a fixed multiple of \(L\). The additive errors
  at the two cuts are \(o(l)\) uniformly on this range. Shorter
  record horizons in (R15) follow by merging partitions; the
  proof need not apply (M4) below its starting depth. The cutoff
  for longer horizons is by (Z3) on normalized conditional laws,
  followed by summing the probabilities of the disjoint labels.
  The theorem at fixed initial charts here assumes an actual
  entropy rate; it does not establish the corresponding limsup
  theorem for arbitrary schedules. In §11 the generic-mask and
  thinning construction respects this distinction. The correction
  in (R26) is consistent with the full optimization above.

* **Endpoint and clock checks.** In §12 the stronger event in
  (O2) uses the equilibrium **competitor** law of width exponent
  \(S<1\), while the stationary sample and chart retain their
  actual laws. The resulting summable geometric estimate can be
  applied after integrating in the logarithmic scale variable;
  it is not a statement at an independently sampled stop. The
  full-measure germ comparison uses normalization on open test
  windows after differentiation. The consecutive-endpoint
  comparison determines both placement and normalized chart by
  the four reflected landmarks. Strict first crossings avoid a
  spurious index shift. In the edit argument an initial mismatch
  with one empty prefix has a genuine width gap, even if the
  two reversed histories agree. For §13 through (O14), the
  constant-sign values agree with \(d_*\) above by taking long
  powers of one letter. The two-buffer periodic closure in (O9)
  avoids a spurious sign-change cost for opposite ends. The
  comparison \(D_j\ge j\) for such ends follows separately on each
  residue class, and the strict lag-one penalty absorbs the
  higher-order errors. The local finiteness used there is finiteness
  of the requisite **ancestor depths** above a charge threshold.
  Within one ancestor bounded-switch codes are compact but need
  not be finite. Their compactness is enough for the argument.

## 9. Endpoint recognition under stretched exponential tails

This extension of §7 is meant for selected critical sceneries,
where the earlier-ancestor tail need not be exponentially small.
It is conditional and does not by itself construct a suitable selection.

**Theorem E′.** Keep the notation of §7 and allow \(h=\chi\).
Suppose a law on the two-sided sign sample has the following properties.

1. On each central coordinate window \([-l,l]\) its marginal is
   dominated by \(C(1+l)^B\) times the stationary Gibbs marginal.
   More generally it suffices to have domination
   \(\exp(o(l^\rho))\) for a fixed \(\rho>0\) as in item 2.
2. Almost surely the measures (TS2) are locally finite and for
   each fixed \(M\), writing \(\Delta_j=\tau_j-\tau_{j-1}\) for
   \(j\ge1\) and \(\Delta_0=\tau_0\),
   \[
      \Delta_j([-M,M])\le C_M e^{-c j^\rho},\qquad
                  W_j/P_j\le C(1+j)^B,                         \tag{Q29}
   \]
   with \(0<\rho\le1\). Here \(c>0,C_M,C\) can be sample dependent
   by countable exhaustion.

Then Theorem E, including its extra power of radius in the error
for each mark, still holds. One may use any \(R\in[c_-,1]\).
We need domination only on windows of length \(O(n^{1/\rho})\)
at probe radius \(e^{-n}\).

The problem is that \(e^{-cj^\rho}\) for \(j\) comparable with \(n\)
does not absorb a fixed loss in the Frostman exponent. We compare
two possible sources of large mass instead. In the older source frame
the two sources start in opposite signs. Each candidate consists of
a free word at unit scenery width followed by a sparse continuation.
Truncating free words preserves the sibling estimate at a small
but exponential additional precision. This rules out **two**
significant layers. Agreement of the one significant layer across
successive radii then places it in a fixed finite ancestor.

### 9.1. Siblings with a prescribed continuation

For a dyadic scale \(D\ll1\), take all words \(v\) with
\(C_0^{-1}D\le a_v\le C_0D\) for a fixed constant \(C_0\), and
let \(\eta_D^x=\sum_v\nu[v]\delta_{vx}\), where \(x\) is an
arbitrary fixed tail. With independent words, any two tails \(x,x'\),
and an independent stationary chart \(p\), there exists
\(\gamma_1>0\) such that
\[
 \iiint 1_{\{z_0\ne z'_0,\ |T_p(z)-T_p(z')|\le t\}}
        d\eta_D^x(z)d\eta_D^{x'}(z')d\nu(p)
                     \le C_\epsilon t
             \qquad(D^{1+\gamma_1}\le t\le D).                  \tag{Q30}
\]
Constants may depend on \(C_0\). The estimate includes constant
multiples of \(t\) as tests.

Indeed there are at most a bounded number of these words along
any code by the width ratios. Replacing each atom by its whole
symbolic cylinder moves the scalar value by \(O(D)\) and the
resulting input is dominated by \(C\nu\). Thus the corrected-coordinate
distance test of radius \(u\ge D\) costs \(O(u)\) by (B10).
Likewise each single projected ball of radius \(u\) has mass
\(O_\eta((u+D)^{1-\eta})\) for any sufficiently small fixed
loss \(\eta\) as in (B2).

Majorize the interval at scale \(t\) by a nonnegative Schwartz
kernel equal to at least one there with Fourier support in
\([-C/t,C/t]\), obtained by squaring a low-frequency bump and
rescaling. In the resulting Fourier integral divided by \(t\),
the low cutoff through \(D^{-1}\) has spatial majorant
\(C D^{-1}(1+|y|/D)^{-4}\) as in (R4). This costs \(O(1)\)
by the broad tests above.

For the remaining dyadic bands at frequency \(T\) use the proof
of [bridges (B11)](bridges.md). The box majorant on either future
now has squared size
\[
                  C_\epsilon T^\eta(1+TD)\,\eta_D^x([I])
\]
with the corresponding tail in that variable. This follows from
the ball bound above by the same Gaussian estimate. The phase and
degree estimates are geometric, and each input still has total
mass \(O(1)\). Thus the loss in the signed bound on each band
is at most a factor \(C(1+TD)\). For \(T\lesssim1/t\) this is
\(O(T^{\gamma_1})\), absorbed by taking \(\gamma_1\) below half
the exponent of (B11). This proves (Q30). In particular no
smoothness of the chosen infinite continuations is required.

### 9.2. Unit pieces and their sparse candidates

Work on \(|y|\le M\), \(n\to\infty\), with constants in (Q29)
bounded on a fixed piece of the sample space. Take
\(J(n)=\lceil C_1 n^{1/\rho}\rceil\), \(C_1\) sufficiently large.
By (Q29) the mass from indices \(j>J(n)\) on the window enlarged
by two is \(O(e^{-2n})\).

Split each \(\Delta_j\) into unit pieces as in the proof of
(TS5). For \(j\ge1\) stop at first width \(\le W_j\)
in that ancestor's opposite child, taking just the child if
already below the threshold. For \(j=0\) take the empty word.
Thus a piece is indexed by a word \(v\) in ancestor \(j\).
Its scenery hull has width bounded above and below by positive
constants independent of \(j\). Its mass is
\(b_{j,v}=\nu_{p^{(j)}}[v]/P_j\asymp\nu[v]/P_j\).
Pieces meeting the window enlarged by one have summable total
mass over \(j\) by (Q29).

After each piece stop its continuations at first normalized
width \(e^{-n}\), and call the words with at most a proportion
\(\theta\) of changes sparse. Continue their last sign forever,
giving a list \(\mathcal L_n\) independent of the piece by allowing
every word of the possible lengths. These lengths are bounded
above and below by positive constants times \(n\), uniformly.
Thus \(|\mathcal L_n|\le C e^{\sigma n}\) with \(\sigma\)
arbitrarily small on choosing \(\theta\) small. The list may
include the two constant codes. For use at successive scales enlarge
it to include the lists at \(n-1,n+1\) as well.

For a center \(y\) put
\[
 S_{j,n}(y)=\sum_v b_{j,v}
    1_{\{\exists x\in\mathcal L_n:\ |F_j(vx)-y|\le C_2 e^{-n}\}}.
\]
Take \(C_2\) large enough to include all representatives of stopped
cylinders hitting the ball and the analogous tests at the adjacent
two scales. The total ball mass from a given increment is at most
\[
 C_\eta e^{-(d_*-\eta)n}S_{j,n}(y)
     + C_\theta e^{-(d_*+\delta(\theta))n}
                         \Delta_j([-M-2,M+2]).                  \tag{Q31}
\]
This uses (Q27) **inside the unit pieces** for the nonsparse
continuations, and the unrestricted Frostman estimate there for
the others. This order of operations avoids charging \(P_j^{-1}\)
on the nonsparse error.

### 9.3. Excluding simultaneous significant layers

Use \(a,\theta_*\) from the angular separation proof in §7.2
with \(C_*\) increased if needed. Its conclusion still holds:
pad the tested history after \(C_3 n\) signs, with \(C_3\)
large enough for uniform output error \(o(e^{-n})\), then use
the finite-window domination to transfer the union bound with
a subexponential cost. The same works for all fixed ancestors
and countably many eventual endpoint comparisons.

Choose \(0<\lambda<1\) so small that the entire words for any
layers \(j\le2\lambda n\), lifted into ancestor
\(\lfloor2\lambda n\rfloor\), have fewer than \(an/4\) digits
before their continuation part and fewer than \(\theta_* n/4\)
such digits. This is possible since each unit word has length
\(O(j+1)\). Choose \(0<\gamma<1\) so small that for
\(m\ge\lambda n\) and \(D\asymp W_m\),
\(D e^{-\gamma n}\ge D^{1+\gamma_1}\) for large \(n\).
Finally choose \(\theta>0\) so small that
\(\sigma<\gamma/10\) and the sparse continuations have fewer than
\(\theta_* n/4\) changes. We claim that for a sufficiently small
\(\eta_1>0\), almost surely eventually **no** two distinct indices
\(j<m\le J(n+1)\), with \(m\ge\lambda n\), can simultaneously satisfy
\[
                    S_{j,n}(y), S_{m,n}(y)\ge e^{-\eta_1 n}      \tag{Q32}
\]
at any \(|y|\le M\). This includes mixed tests using the actual
sparse candidates at scales \(n\) and \(n+1\), by the enlarged
list and constant in §9.2.

Lift the two sets of unit words to ancestor \(m\). The shorter
ancestor's unit words receive a fixed preceding prefix and become
distinct words starting in the true sign, while those of \(m\)
start in the opposite sign. All resulting words \(v,v'\) have
width scales comparable to \(W_m\), and their respective weights
are comparable to \(\nu[v]/P_m,\nu[v']/P_m\) by the exact
conditional multiplication rule and Gibbs comparison.
Group \(W_m\asymp D,\ P_m\asymp P\) dyadically. These bins cost only
polynomial factors in \(m\), and (Q29) gives \(D/P\le C(1+m)^B\).

Write \(q=p^{(m)}\) and \(u=u_m\) for the true length-\(m\)
preceding word. For \(x,x'\) in the list, a counted pair satisfies
\[
 \begin{split}
       |T_q(vx)-T_q(v'x')|&\le C D e^{-\gamma n},\\
       |T_q(vx)-T_q(u-^\infty)|&\le C_M D .
 \end{split}                                                     \tag{Q33}
\]
The second estimate uses the diameter of the sampled cylinder and
the fixed bound on the scenery center. The finite mass of a
sufficiently large fixed window in \(\tau\) further implies
\[
   \nu\{z': |T_q(z')-T_q(u-^\infty)|\le C'_M D\}\le C''_M P,     \tag{Q34}
\]
where \(C'_M\) can be any sufficiently large fixed constant, and
\(C''_M\) is bounded by further countable exhaustion. Indeed
\(\tau_m\) is a submeasure of \(\tau\), \(W_m\asymp D\), and
\(\nu_q\) dominates a fixed multiple of \(\nu\).

For clarity, a test using just the finite history consists of
replacing \(q\) in (Q33)–(Q34) by its first \(C_4(m+n)\) signs
with fixed padding, where \(C_4\) is sufficiently large. The
uniform chart error is \(o(D e^{-\gamma n})\). Double the constants
in (Q33) and halve the test radius in (Q34); initially take \(C'_M\)
large enough to leave room for both changes. Also enlarge the
deterministic word lists to *all* \(v,v'\) of widths \(a_v,a_{v'}\)
comparable to \(D\), discarding all dependencies on the sample except
the padded tests and opposite first digits. Thus the product
\(S_{j,n}S_{m,n}\), whenever both conditions at \(y\) hold on the
bounded-constant set, is at most a constant times the resulting
sum of pair weights \(\nu[v]\nu[v']/P^2\), summed also over the
two sparse lists. This upper bound no longer involves \(y\).

Transfer its expectation to the stationary law by finite-window
domination at cost \(e^{o(n)}\) for \(m\le J(n+1)\). The word
\(u\) and the more remote history now have joint law bounded by
a constant times the product of their Gibbs laws. For fixed padded
chart and \(v,x\), the union of the possible \([u]\)'s in (Q33)
with \(a_u\asymp D\) has mass at most \(C''_M P\), using
(Q34) for **any one** such \(u\). Indeed every such cylinder maps
within \(O_M(D)\) of \(T_q(vx)\), and hence into the larger ball
about the chosen center. This is why (Q34) was kept in the finite
upper test. Having summed over \(u\), remove the padding in the
first line of (Q33) at bounded enlargement of the test radius.
Apply (Q30) to each pair of fixed list continuations. The expectation
of the upper bound is now at most
\[
       C e^{o(n)} |\mathcal L_n|^2 P^{-2}\cdot P
                            \cdot D e^{-\gamma n}.
\]
The ratio \(D/P\) is polynomially bounded in \(n\), and
\(2\sigma<\gamma/5\). Markov's inequality at \(e^{-2\eta_1 n}\)
and summation over all pairs of indices and bins prove (Q32)
for \(\eta_1<\gamma/8\). The argument on each bounded-constant
set needs its hypotheses only for large \(m\), and all the tests
are simultaneous in the center.

### 9.4. Stabilization and endpoint recognition

Suppose \(y\) satisfies the ball lower bound of (Q25). From
(Q31), (Q29), the cutoff \(J(n)\), and the polynomial number of
layers through \(J(n)\), with \(\eta<\eta_1/4\), at least one layer
at each large \(n\) has sparse candidate sum at least
\(e^{-\eta_1 n/2}\). Here one can use just the single-scale list
and constant in the indicator. Pick such an index \(j_n\).

If \(j_n\ne j_{n+1}\), both indices must be below \(\lambda n\)
by (Q32), using the enlarged list. But then one candidate from
each can be viewed in ancestor \(\lfloor2\lambda n\rfloor\).
The two codes split within its connecting prefix because the
indices are distinct. They have fewer than \(\theta_* n\)
changes and fit the tested lengths, and their normalized scalar
distance is \(O(e^{-n})\). The separation in §7.2 rules this out.
Therefore \(j_n\) is eventually a **fixed finite index**.
In this ancestor arbitrary chosen representatives at successive
scales agree through the first \(\lfloor an\rfloor\) signs by §7.2.
Taking the limit and then a countable sequence of sparsity
thresholds tending to zero as in §7.3 gives the unique
zero-change-density address, considered up to the connecting past.
The argument on the two sides of a non-eventual address is unchanged.

For an actual eventual endpoint in its first representing layer
the unit piece containing the address supplies a sparse candidate
of fixed positive weight for all large \(n\). For this assertion
one uses the stopped representative of the endpoint, which agrees
exactly with that endpoint once the stopping word has passed its
last switch. Every other layer beyond \(\lambda n\) therefore has
candidate sum below \(e^{-\eta_1 n}\) by (Q32).
Use (Q31) and the polynomial number of retained layers, taking
\(\eta<\eta_1/4\). This bounds their total contribution by
\(O(e^{-(d_*+\delta')n})\) for some \(\delta'>0\).
All closer layers with any sparse representative meeting the test
must agree with the endpoint through the required fixed cylinder
by lifting into ancestor \(\lfloor2\lambda n\rfloor\) and applying
§7.2. The nonsparse remainder was already bounded in (Q31).
This proves the same coefficient error and orientation as in §7.
It finishes Theorem E′.

**A useful sufficient hypothesis.** In Theorem E′ item 2 follows
from item 1 and the almost-sure lower bound
\[
                   \log(P_j/W_j)\ge c j^\rho
                            \quad\text{eventually} .             \tag{Q35}
\]
Indeed fix \(c>0\) by countable exhaustion and work only on that
ratio event at time \(j\). Group \(W_j\asymp D\) in \(O(j)\)
dyadic bins. On each such event, \(\Delta_j([-M,M])\) is at most
\[
     C e^{-c j^\rho}D^{-1}
       \nu\{y:y_0\ne(u_j)_0,\
             |T_{p^{(j)}}(y)-T_{p^{(j)}}(u_jz)|\le C_M D\}.
\]
Use a fixed deterministic bound on \(D\) from below of the form
\(c' (0.49)^j\) for selecting the bins. Pad both the sampled
history and future at a sufficiently large constant times \(j\)
to incur \(o(D)\) error, enlarge the distance test and drop the
ratio and bin restrictions. The resulting bounded expression is a
function of a central window of length \(O(j)\). By item 1 transfer
to the stationary law at cost \(\exp(o(j^\rho))\).
Remove padding with another fixed enlargement. The shifted pair is
stationary and its input conditionally dominated by \(C\nu\).
Thus (B10) bounds the mean of the ball probability by \(C'_M D\).
Summing bins, Markov and Borel–Cantelli give the first estimate
in (Q29) with decreased exponent coefficient; local finiteness
follows by summation. In particular no separate independence
assumption between selected increments is required.

## 10. Excluding synchronization at a positive fraction of record times

In the critical sign experiment \(h=\chi\), the useful scales
may number only \(\sqrt N\) up to depth \(N\). An edit estimate
requiring synchronization through most of all \(N\) times does
not directly reach this regime. The following bound charges
matching runs to their last discrepancy instead.

Fix an initial chart \(q\), \(\sigma=(T_q)_*\nu\), and set
\(R_i(x)=\log(\nu[x|_i]/W_{x|_i}(q))\). Let \(Y=T_q(x)\).
Write \(W_i=W_{x|_i}(q)\), \(P_i=\nu[x|_i]\) in this section
and use primes for a competitor \(x'\) in the same chart.
Fix \(C\ge1\). Call \(n\ge1\) marked for this test if
\[
      \frac{\sigma(B(Y,r))}{r}\le C \frac{P_n}{W_n}
                          \qquad\text{for all } r\ge W_n.         \tag{Q36}
\]
Only radii through a fixed multiple of one need be used, with
the rest immediate after increasing \(C\).

**Lemma R.** For \(m\ge1\), count \(n\le N\) satisfying (Q36)
for which some \(x'\) with \(T_q(x')=Y\) and \(n'\ge1\) obeys
\[
 P'_{n'}/P_n\in[C^{-1},C],\qquad W'_{n'}/W_n\in[C^{-1},C],
\]
and the two words of lengths \(n,n'\) are distinct but have a
common suffix of at least \(m\) signs. The expected count under
\(\nu(dx)\) is at most
\[
                      C_{\epsilon,C}\sqrt{N+1}\,e^{-c m} .       \tag{Q37}
\]
Here \(c>0\) may be absolute in a sufficiently weak window.
The competitor need not be sampled, and \(n'\) need not be
specified in advance. One may retain two comparable physical
scales instead of one, by changing the constants.

**Proof.** The probability that \(R_i\) lies within \(A\) of its
running maximum through \(i\) is at most
\[
                       C_\epsilon(1+A)/\sqrt{i+1}.               \tag{Q38}
\]
Indeed the differences \(R_i-R_{i-j}\), \(0\le j\le i\), are
within a uniform bounded error of reverse-order sums of
\(U=\psi-\phi\). Use the reverse martingale approximation of
[January §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). In that
order the increments have bounded magnitude and positive lower
conditional block variance by the argument of (C18), using a
finite future-word cylinder where the continuous martingale
difference stays away from zero. Such a word has probability
bounded below even given all more remote future symbols.
Apply the upper survival bound of (C19) to the negative reversed
martingale and absorb the bounded errors. Alternatively use
reversibility and the forward orientation applied to the reversed
cocycle.

Let \(l\ge m\) be the longest common suffix length. Remove these
\(l\) symbols to get prefixes \(u,v\) of lengths \(i=n-l,i'=n'-l\).
They end in different signs or exactly one is empty.
Gibbs and width distortion on a common continuation show that
\(\nu[v]\asymp_C \nu[u]\) and \(W_v(q)\asymp_C W_i\).
The two prefix hulls meet, so the entire \(v\)-hull is in a ball
about \(Y\) of radius \(C'W_i\). All prospective \(v\)'s satisfying
the two comparabilities and hull meeting the \(u\)-hull form a
list determined just by \(u\). Along any branch their depths have
bounded multiplicity by the width band, even though \(i'\) is
variable. Thus by (Q36) the number on the list is at most
\[
              C'' e^{R_n-R_i}\le C'' e^{C_0\epsilon^2 l}.        \tag{Q39}
\]
The last bound uses the uniform \(1/2+O(\epsilon^2)\) estimates
for sign probabilities and child ratios.

Also \(R_k\le R_n+\log C\) for every \(k\le n\), since its
whole sampled hull lies in \(B(Y,W_k)\). Hence \(R_i\) is within
\(\log C+C_0\epsilon^2l\) of its running maximum. This test and
the maximum list bound in (Q39) can both be imposed before revealing
the following \(l\) signs. For each candidate \(v\) the conditional
chance of a matching run long enough to allow exact equality is
\(\le C_\epsilon e^{-c_1l}\) by (R12). If exactly one prefix
is empty use instead the one-sided-start argument at the end of
[one-reading §12](one-reading.md). The width ratio after a common
continuation stays bounded away from one, so the same absolute
exclusion rate holds. In particular this estimate does not
condition the next \(l\) signs on (Q36).

Take the weak window so \(C_0\epsilon^2<c_1/2\). By (Q38) the
expected total count is bounded by
\[
     C_{\epsilon,C}\sum_{l=m}^N\sum_{i=0}^{N-l}
                  \frac{(1+l)e^{-c_1 l/2}}{\sqrt{i+1}},
\]
as asserted. The identical proof allows the following weaker
assumptions in place of (Q36):
\[
  \max_{j\le n}R_j-R_n\le C,\qquad
  \sigma(B(Y,C'W_{n-l}))\le C e^{\eta l}W_{n-l} e^{R_n}
                      \quad(0\le l\le n)                       \tag{Q40}
\]
where \(C'\) is chosen for the width comparability above and
\(\eta<c_1/4\). The second condition is used only to bound the
list. Its exponential factor is absorbed into the same
common-run estimate.

Thus if positive-mass couplings give comparable terminal masses
and widths and synchronization on arbitrarily long fixed suffixes
at a positive fraction of \(O(\sqrt N)\) record ticks, this already
yields a contradiction. The comparison lemma does not itself
select such ticks.

## 11. Many synchronous records with a short unknown beginning

The comparison (Q37) can be amplified when the two terminal masses
need not be comparable. The compensating hypothesis uses the
density profile of each path **restricted to its own early prefix**.
In particular the early prefix of the competitor is not given to
the decoder. All logarithms below are natural.

Let \(h=\chi\). Fix \(0<d_0<1\) and a constant \(C\ge1\).
Take \(m=\lfloor dN\rfloor\), \(d>0\) small enough. Write
\(\sigma_{v_0}\) for the projected subprobability of \(\nu|_{[v_0]}\)
in the prescribed chart \(q\).
Consider targets \(d_0N\le n\le N\) with counterparts \(n'\)
on one and the same competing input \(x'\) of equal scalar value
\(Y\). Require distinct terminal words, widths comparable within
\(C\), and agreement on the last \(L\) symbols. Also assume
\[
 \begin{split}
  \max_{m\le i\le n}R_i(x)&\le R_n(x)+C,\\
 \sigma_{x'|_m}(B(Y,C'W_{n-l}))&
   \le C e^{\eta l} W_{n-l} P'_{n'}/W'_{n'}
       \quad(0\le l\le n,\ n'-l\ge m),                          \tag{Q41}
 \end{split}
\]
where \(C'\) is fixed sufficiently large in terms of width
comparability and \(\eta>0\) is a sufficiently small absolute
constant. As in §10 the first condition follows also from
uniform upper density control for \(\sigma_{x|_m}\) at the broader
radii, with its own terminal mass and width.

**Lemma A.** For any coupling of \(x,x'\) with both marginals
bounded by a fixed multiple of \(\nu\), the probability that there
are at least \(H\sqrt N\) such distinct \(n\)'s with the same
competitor, for \(H>0,\ A\ge1\), is bounded by
\[
 C_1 e^{-c A^2}
 + C_2 H^{-1}e^{-c_2 L}
 + C_3\exp\big(C_4 A\sqrt{dN}-c_3 H\sqrt N\big)
 +o_{N\to\infty}(1).                                            \tag{Q42}
\]

Here \(C_1,c,C_4\) may depend on the experiment and marginal
bound but not \(d,C,H,L\). The payout exponent \(c_3>0\) can
be absolute. Other prefactors and the threshold for sufficiently
large \(N\) may depend on the fixed parameters. Limits in \(N\)
are taken with \(d,A,H,C,L,d_0\) fixed.
In particular for any \(0\le\gamma<1/2\) one can handle
\(H\gtrsim d^\gamma\) while making the exceptional probability
smaller than any fixed power of \(d\): take
\(A=C_5\sqrt{\log(1/d)}\), then \(d\) small and \(L\)
sufficiently large, finally \(N\) large.
Section 11.4 gives a stronger consequence allowing every
\(0<d<d_0\) by exploiting the aggregate length of the runs.

### 11.1. A short list for the competing prefix

At a mesh \(2^{-\lceil\beta m/\log2\rceil}\) with
\(\chi<\beta<\chi_2/2\), there are lists of length-\(m\) words,
one per cell, each of size at most \(\exp(C_4 A\sqrt m)\), whose
failure probability under \(\nu\) is at most \(C e^{-cA^2}+o(1)\).
Here \(A\ge1\) is fixed. We give a tail justification rather than
only using the expected entropy estimate.

Partition \([0,m)\) into successive doubled depth ranges
\([j,l)\), \(j\le l\le2j\), truncating at \(m\) and treating the
initial prefix of length between \(m^{1/3}\) and \(2m^{1/3}\)
separately. In each such range give the first \(j\) signs and
the coarser dyadic cell of mesh
\(2^{-\lceil\beta l/\log2\rceil}\). The same proof as (R23)
in [one-reading §10.3](one-reading.md), with no mask, bounds
the sampled conditional log loss of the next \(l-j\) signs by
\[
                     \max_{j\le i\le l}R_i-R_l+C\log l
\]
except with probability \(O(l^{-5})\).

The hypotheses are exactly the second-width event and the
true-width lower bound provided by the strict margins in \(\beta\),
plus (B10) in place of the marked sibling test. Rounding the mesh
changes the thresholds by a bounded factor only. Passing to the
finer final grid increases that sampled cost by at most \(4\log l\)
except with probability \(l^{-4}\), by the coarse-to-fine posterior
likelihood ratio bound of [posterior §3](posterior.md).
The initial prefix has cost \(O(m^{1/3})\) with probability
\(1-o(1)\) by counting words.

Index the segments from the largest scale downward by
\(r=0,1,\ldots\), so \(l=O(m2^{-r})\).
By the reverse martingale maximal inequality, except with total
probability \(C e^{-c A^2}\), each displayed maximum difference
is at most \(C(A+r)\sqrt l\). Sum by the conditional chain rule
in the common finer grid, using summability of
\((A+r)2^{-r/2}\). This gives the asserted list by retaining
posterior masses at least \(\exp(-C_4 A\sqrt m)\).

### 11.2. Long initial-reaching alignments and predictable trials

Here and in the rest of §11 we may take any fixed \(0<d<d_0\).
For the list choose \(\beta>\chi\) sufficiently close to \(\chi\)
so that \(\beta d<\chi d_1\) for some fixed \(d<d_1<d_0\).
Constants in the list estimate may depend on these fixed margins;
for all sufficiently small \(d\) take one fixed choice.
The width comparability at the selected terminals implies
\(n'=n+o_{\Pr}(N)\) uniformly, by marginal domination and the
width law, since both depths are between constant multiples of
\(N\). The same relation holds at comparable-width earlier cuts,
allowing depth zero and using
\(\max_{j\le C'N}|-\log W_j-\chi j|=o_{\Pr}(N)\)
on each side.

With probability tending to one **no** relevant longest matching
suffix has length at least \(c_6 N\) for any fixed \(c_6>0\).
To see this, after removing that suffix the two remaining prefix
widths are comparable by bounded distortion. The hulls meet.

For any small fixed \(\varepsilon>0\), outside probability \(o(1)\)
the competing prefix of length \(i'\) has mass at least
\(e^{-\varepsilon N}W'_{i'}\), simultaneously at these cuts, by
\(h=\chi\) and uniform partial-sum convergence on the \(O(N)\)
horizon. Also \(\sigma(B(Y,C'W_i))\le e^{\varepsilon N} W_i\)
simultaneously, up to a constant, by exact dimension one for the
prescribed chart. Indeed for a typical \(Y\) the estimate
\(\sigma(B(Y,r))\le r^{1-\varepsilon'}\) holds below a positive
sample-dependent radius, and \(\log(1/W_i)\le C'' N\).
Those two bounds imply that the list of possible competing prefixes
with comparable width, intersecting hull and the mass lower bound
has at most \(C e^{2\varepsilon N}\) members. This count is a
function of the true prefix alone. Use the common-run test as in
§10, including the one-sided-start case, and sum over the \(O(N^2)\)
possible \(n,l\). Choose \(2\varepsilon<c_1 c_6\).
This proves the claim, which is for a fixed prescribed chart.

Take \(c_6\) so small that after this exclusion every relevant
starting depth \(i=n-l\) and \(i'=n'-l\) exceeds \(d_1N\).
Choose \(i_0=\lfloor d_1N\rfloor\). The true prefix through
\(i_0\) determines at most three possible cells of the short-list
mesh in §11.1 except on a vanishing width failure event.
Thus **before** any eligible trial we have at most
\(3\exp(C_4 A\sqrt m)\) candidate early prefixes \(v_0\)
including the true competing prefix, except for the list and
width errors. This uses equality of the observations and marginal
domination for the partner.

Fix one list slot in a measurable ordering, filling unused slots
arbitrarily. At a trial starting after \(i\) symbols with length
\(l\ge L\), use all competing prefixes \(v\) extending the selected
\(v_0\), having comparable width to \(W_i\) and hull meeting the true
prefix hull. They must have different preceding signs.

Take \(D_i\) to be the \(\sigma_{v_0}\)-mass of the true prefix
hull enlarged at both ends by the maximal allowed comparable
width. This is determined before the trial. For an actual candidate,
\(D_i>0\), and (Q41) gives
\[
        D_i\le C e^{\eta l} W_i P'_{n'}/W'_{n'}
                  \le C'' e^{(\eta+C_0\epsilon^2)l}\nu[v].
\]
The last inequality compares the competing mass-to-width ratio
before and after the \(l\) common signs. Retain just words passing
this last lower bound on \(\nu[v]\). Since their hulls lie in the
enlargement and the widths have bounded branch multiplicity,
their number is at most \(C''' e^{(\eta+C_0\epsilon^2)l}\).
This uses **no comparison of the two terminal masses**.

Call the trial eligible if
\[
             \max_{m\le j\le i}R_j-R_i\le C+C_0\epsilon^2 l ,
\]
as required by (Q41). It is a prefix test. For eligible trials
let success mean that the next \(l\) sampled signs allow a common
continuation-run equality with at least one retained competitor.
One can test mere intersection of the two compact continuation
images after the common run, which is determined by the end of the
trial and contains all actual equalities. By (R12) the conditional
probability of success before the trial is at most
\[
                  C_7 e^{-c_7 l} 1_{\{\mathrm{eligible}\}},
\]
with \(c_7>0\) absolute for small \(\eta\) and weak strength.
Indeed the common-run proof bounds even the necessary test on
the first \(l\) matched positions alone, since replacing the
remaining continuation costs at most the remaining width.
All these statements use \(\nu\) on the first sequence. Final
bounds transfer by marginal domination; one does not assume a
fresh conditional future under the coupling.

### 11.3. Paying for disjoint matches

Set \(a=c_7/2\) and define the predictable nonnegative costs
\[
  g_i=C_7\sum_{l=L}^{N-i}e^{-a l}
                                1_{\{\mathrm{eligible\ at\ }i,l\}}.
\]
They do **not** depend on the list slot. By (Q38) on the interval
from \(m\) to \(i\), with bounded distortion on removing the
earlier symbols,
\[
          \mathbb E\sum_{i=i_0}^{N-1}g_i
                          \le C_8\sqrt N\,e^{-aL/2}.             \tag{Q43}
\]
The following exponential bound applies to all retrospectively
chosen disjoint collections of successful trials at a fixed slot.
Sum \(\exp(a\sum l)\) over all such collections, including the
empty collection, and multiply by
\(\exp(-\sum_{i=i_0}^{N-1}g_i)\). Its expectation is at most one.
Indeed run backward induction on the current time \(i\), conditioning
on its preceding prefix. Skipping this time costs \(e^{-g_i}\).
Starting a trial of length \(l\) costs at most
\(e^{-g_i} e^{a l}\) times its conditional success probability:
drop the intervening penalties and use the induction bound after
the trial. The total is at most \(e^{-g_i}(1+g_i)\le1\).
This also applies when the slot has been chosen as a fixed function
of the prefix at \(i_0\).

Consequently the probability of any collection of total length
at least \(B\), with \(\sum_i g_i\le aB/2\), is at most
\(e^{-a B/2}\) per slot. To cover the relevant terminal indices
choose the latest one and its whole longest matched suffix, remove
all terminal indices in that suffix and repeat. The intervals
\((i,i+l]\) so obtained are disjoint and their lengths sum to
at least the number of covered terminal indices.
Take \(B=H\sqrt N\), sum the exponential probability over the
early list, and use Markov in (Q43) for the common penalty.
This proves (Q42).

### 11.4. Record neighborhoods remove the need for a small fraction

Fix \(0<d<d_0\), all comparability constants and \(H>0\).
For each \(L\) let \(N_L\) count the terminal indices of Lemma A.
Then
\[
           \lim_{L\to\infty}\limsup_{N\to\infty}
                     \Pr\{N_L\ge H\sqrt N\}=0 .                 \tag{Q44}
\]
This uses \(L\) fixed as \(N\) tends to infinity. The bound is
uniform over the choice of which of the available terminals are
declared matches.

Mark all \(n\in[d_0N,N]\) passing the first inequality in (Q41),
without the other tests. Split the time axis into consecutive
blocks of length \(L\) and let \(U_r\) be the number of these
marks in the \(r\)-th block. Then
\[
                      \mathbb E\sum_r U_r^2\le C_9\sqrt{NL}.
\]
For two such times \(n,n+j\), the first supplies a bounded
drawdown on \([m,n]\) and the second a bounded drawdown on
\([n,n+j]\). Removing earlier prefixes changes these tests by only
bounded distortion. They are necessary tests on disjoint words
after padding. Quasi-Bernoulli comparison and (Q38) bound their
joint probability by \(C/\sqrt{N(1+j)}\), also for \(j=0\).
Sum over \(n\) and \(0\le j<L\).

Except with probability \(C_9/D\) the sum of squares is at most
\(D\sqrt{NL}\), with \(D\) arbitrarily large fixed.
Thus \(H\sqrt N\) matched terminals would occupy at least
\((H^2/D)\sqrt{N/L}\) different blocks by Cauchy–Schwarz.
From terminals in the more numerous parity of occupied blocks
take just the last \(L\) positions of each matching run.
These intervals are disjoint. The full greedy disjoint runs of
§11.3 have total length at least half the length of this union:
enlarging each greedy interval by \(L\) at the left covers all
the last-\(L\) intervals whose terminals it removed, and at most
doubles its length.

Use (Q43) and the ensuing collection bound now with
\(B=H^2\sqrt{NL}/(4D)\). At fixed \(D,A\), sufficiently large
\(L\) makes the payout exponent larger than the early-list cost
by a fixed positive multiple of \(\sqrt N\). The common penalty
exception is \(O(DH^{-2}L^{-1/2}e^{-a L/2})\). Let \(N\) tend
to infinity, then \(L\) tend to infinity, then \(A,D\) tend to
infinity. This proves (Q44).

One may allow the two supplied early depths to differ by using
fixed \(m,m'\) both at most \(dN\). The drawdown test then starts
at \(m\), and the competing list and restricted measure use
\(m'\). For a bounded number of deterministic choices the same
limit holds by a union bound. The proof did not supply either
early prefix to a real observer. They are devices for comparing
candidate masses.

## 12. Record occupation on rare high excursions

For the critical sign law the two Markov inequalities in §11 can
be removed. This matters on events of probability \(e^{-O(K^2)}\)
where record production is of order \(K\sqrt N\). All limits in
\(N\) below are taken with \(K,L\) fixed. The occupation and pair
constants do not grow with the rarity of the selection.

Put
\[
    U_H=\#\{m\le i\le N:\ \max_{m\le j\le i}R_j-R_i\le H\},
       \qquad T_N=\max_{m\le j\le N}(R_j-R_m).
\]
Here \(R_j=\log(\nu[Z_j]/W_j)\) as in §10. For \(H\ge0\),
\[
            U_H\le C_\epsilon(1+H)T_N+E_H,\qquad
            \mathbb E|E_H|\le C_\epsilon(1+H)^2(1+N^{1/4}).     \tag{Q45}
\]
An inequality with an error variable means the bound holds
pathwise for a suitable nonnegative error having the stated mean.
We may replace any bounded number of increments at the two ends
by increasing that error. In particular
\[
          \sum_{i=i_0}^{N-1}g_i
                \le C e^{-aL/2}T_N+o_{\Pr}(\sqrt N)             \tag{Q46}
\]
by summing (Q45) with the exponential weights in §11. The full
estimate holds under bounded marginal domination by applying it
first under the original sign law. When applied to an event of
small **fixed** probability the \(o_{\Pr}\) term remains negligible
after conditioning. The leading bound is unchanged.

### 12.1. A bounded potential for the reflected martingale

Use (C17)–(C18) in [January §9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).
Write \(M_i\) for the forward martingale and let
\[
       P_i=\max_{m\le t\le i} M_t,\qquad X_i=P_i-M_i .
\]
Since \(|M_i-R_i|\le C_\epsilon\), it suffices to count times
\(X_i\le H\) with \(H\) enlarged by a fixed constant.

Use a fixed block length \(b_0\) of (C18). Fix \(B\ge1\) bounding
the total possible absolute movement within any block of length
\(b_0\). The increment \(Z=M_{i+b_0}-M_i\) has mean zero,
conditional second moment bounded below and magnitude at most \(B\).
Thus \(\mathbb E[Z_-^2\mid\mathcal F_i]\ge c_\epsilon>0\):
the conditional first moment of \(Z_-\) equals half that of
\(|Z|\), at least \(\mathbb E[Z^2\mid\mathcal F_i]/(2B)\).
Let \(D=H+2B+1\), and put
\[
     \Psi(x)=
       \begin{cases}x^2/2,&0\le x\le D,\\
                     D x-D^2/2,&x>D .
       \end{cases}
\]
Extend it by zero on the negative half-line. Since
\(X_{i+b_0}\ge X_i-Z\), monotonicity and convexity give
\[
 \mathbb E[\Psi(X_{i+b_0})-\Psi(X_i)\mid\mathcal F_i]
                         \ge c'_\epsilon 1_{\{X_i\le H\}}.
\]
Indeed on \(X_i\le H,\ Z<0\) one gets the exact extra \(Z^2/2\)
above the supporting line. Now subtract \(Dx\) on the nonnegative
half-line to form \(F(x)=\Psi(x)-Dx\), a bounded function constant
beyond \(D\). The **realized** increment inequality is
\[
 c'_\epsilon 1_{\{X_i\le H\}}\le
    F(X_{i+b_0})-F(X_i)+D(P_{i+b_0}-P_i)-Z_i^*,
\]
where \(Z_i^*\) is the centered increment of \(F\) plus \(D\)
times the centered increment of \(P\), centered conditionally on
\(\mathcal F_i\). This follows since the conditional mean
increment of \(X\) equals that of \(P\).

Sum by residue classes modulo \(b_0\). The \(F\)-terms telescope
at cost \(O_\epsilon(D^2)\) and the \(P\)-terms cost at most
\(b_0D(P_N-M_m)\) in total. At the level of expectation this
already gives
\[
 \mathbb E\#\{m\le i\le N:X_i\le H\}
                    \le C_\epsilon(D^2+D\sqrt{N-m+1}) ,
\]
by the martingale maximal bound. The same estimate applies conditionally
to any future interval of length \(l\), with \(\sqrt{l+1}\) in
place of \(\sqrt{N-m+1}\), even if a previous maximum is retained:
the increase of that maximum is bounded by the maximal future
increment from the new start. The centered terms satisfy
\(|Z_i^*|\le C_\epsilon D\,1_{\{X_i\le D+2B\}}\),
since farther away both \(F\) and \(P\) stay constant on the
next block. By the preceding expectation estimate at \(D+2B\)
and martingale orthogonality within each residue class, their
total sum has \(L^2\) norm at most
\(C_\epsilon D^2(1+N^{1/4})\). This proves (Q45).
Localizing the centered terms is crucial: using only a global
bounded-increment estimate would leave an error on the same
\(\sqrt N\) scale as the desired bound.

### 12.2. Pair occupation and high-event exclusion

For fixed \(H,L\), the counts \(U_r\) of times of drawdown at most
\(H\) in successive blocks of length \(L\) satisfy
\[
              \sum_r U_r^2
                 \le C_{\epsilon,H}\sqrt L\,T_N
                                    +o_{\Pr}(\sqrt N).          \tag{Q47}
\]
Indeed dominate the indicators by \(B_i=1_{\{X_i\le H'\}}\)
with the same fixed enlargement as in §12.1. The sum of squares
is bounded by \(2\sum_i B_i V_i\) where
\(V_i=\sum_{j=0}^{L-1} B_{i+j}\), stopping at \(N\).

By the conditional estimate
\(\mathbb E[V_i\mid\mathcal F_i]\le C_{\epsilon,H}\sqrt L\).
The sum of \(B_i(V_i-\mathbb E[V_i\mid\mathcal F_i])\) is
\(o_{\Pr}(\sqrt N)\): split into residue classes modulo \(L\),
use orthogonality of the centered terms, and the variance bound
\(L^2\sum_i\mathbb E B_i=O_{\epsilon,H,L}(\sqrt N)\) for each
class. Apply the pathwise bound of §12.1 to \(\sum_i B_i\).
The result also bounds counts on any subset of the indices.

In particular, suppose \(K\ge1\), and let \(\mathcal A_N(K)\)
be any selection event on the coupling in §11 requiring
\(T_N\le C_{10}K\sqrt N\). Fix a positive \(h_0\).
For every fixed \(A_0\ge1\) there is a finite \(L_0\)
**independent of \(K\)**, such that for every fixed \(L\ge L_0\)
\[
  \Pr\{\mathcal A_N(K),\, N_L\ge h_0 K\sqrt N\}
              \le C_1 e^{-c A_0^2 K^2}+o_N(1).                 \tag{Q48}
\]
Indeed take the early list with \(A=A_0 K\) and apply (Q47).
Except on a vanishing probability set, the full greedy disjoint
runs on this event must then total at least
\(c_{11} h_0^2 K\sqrt{NL}\), by the argument of §11.4.
Their penalty is at most \(C_{12} e^{-a L/2}K\sqrt N+o_{\Pr}(\sqrt N)\)
by (Q46). Taking \(L\) sufficiently large in terms of \(A_0\)
and the fixed comparability and drawdown constants makes the
successful-run exponent strictly larger than the list cost
\(C_4 A_0 K\sqrt{dN}\), proving (Q48). In particular for events
of probability at least \(e^{-C_{13}K^2}\), the relative loss
can be made arbitrarily small by fixing \(A_0\) sufficiently
large, then \(L\), then \(K\), then passing to large \(N\).

## 13. Limits at bounded drawdown records

Here is a self-contained selection consequence of (Q45). Retain
the critical setting. Fix \(0<d<d_0<1\), \(H<\infty\), \(C<\infty\)
and \(K\ge1\). Take any event of probability bounded below for
\(N\) large at this fixed \(K\), on which
\(T_N\le C K\sqrt N\). Additional selection may depend on the
entire data, and the initial path law may be dominated by a fixed
multiple of \(\nu\). At selected indices \(i\in[d_0N,N]\)
require only
\[
                \max_{m\le k\le i}R_k-R_i\le H .                \tag{Q49}
\]
Form the empirical measure of two-sided windows at these indices,
normalized by \(K\sqrt N\), and average conditionally on the event.
Any padding before the beginning may be used. Subsets and bounded
nonnegative weights are allowed. The following conclusions hold
for every finite weak limit \(\Lambda_*\) of these measures.
Constants in the limit bounds are independent of \(K\) and the
event probability, so the assertions with summable bounds also
hold on taking further limits in \(K\) in that order.

* There is a finite past measure \(\Lambda\) with
  \[
       \Lambda_*(dp,dz)\le C'\Lambda(dp)\nu(dz),\qquad
       \Lambda[v]\le C''(1+|v|)\nu[v].                           \tag{Q50}
  \]
* For \(0<\rho<1/6\), almost surely at large \(j\),
  \[
                          \log(P_j/W_j)\ge j^\rho               \tag{Q51}
  \]
  in the ancestor notation of §7. Thus the endpoint marks of
  Theorem E′ are available in all these limiting laws.
* The sampled center determines its future given the infinite
  history, on a common full-measure set stable under the integer
  shifts needed in [one-reading §13.4](one-reading.md).

### 13.1. A local pattern bound

For a length-\(l\) event \(B\) on the past immediately before \(i\),
the number of occurrences together with (Q49) satisfies
\[
            \#\le C_\epsilon(1+H+C_0 l)\nu(B) T_N
                                   +o_{L^1}(\sqrt N).            \tag{Q52}
\]

Here \(l,B\) are fixed as \(N\) tends to infinity. Indeed
(Q49) requires drawdown at most \(H+C_0l\) at \(i-l\), by
bounded one-step log ratios. At that earlier index, the probability
of the following block event is at most a constant times \(\nu(B)\)
by Gibbs comparison and reversibility. Count the earlier visits
by (Q45). The centered error about conditional expectations has
\(L^2\) norm \(O_{l,H}(N^{1/4})\) by splitting into \(l\) residue
classes and using the expected number of earlier visits. This
proves (Q52).

Use for \(\Lambda\) a subsequential limit of the averaged past
measures of **all** eligible times, with the same conditioning and
normalization. Their masses are bounded by (Q45) and the first
part of (Q50) for cylinder lengths follows from (Q52).
For a future event \(A\) on the next \(r\) symbols, the number
of occurrences together with a specified preceding window and
(Q49) is at most \(C\nu(A)\) times the number of eligible
occurrences of that preceding window, plus \(o_{L^1}(\sqrt N)\).
This time both preceding-window membership and eligibility are
tests of the already sampled prefix. Use residue classes modulo
\(r\) as before. All estimates hold first before extra selection,
then with errors vanishing also on boundedly dominated laws
conditioned on each fixed positive-probability event. Reversal
and conditioning constants in the leading terms are uniform.
Taking limits on all cylinder rectangles proves (Q50).

### 13.2. Escape from every fixed-height backward strip

For a sign block of length \(j\), compute the cumulative log ratios
\(S_l U\), \(0\le l\le j\), with fixed continuation. Denote these
sums by \(B_l\). For \(a\ge1\),
\[
  \Pr\left\{\max_{l\le j}B_l-B_j\le H',\quad B_j\le a\right\}
               \le C_{\epsilon,H'} (1+a)^2 j^{-3/2}.           \tag{Q53}
\]

Indeed split into three nearly equal consecutive blocks. The
first stays below \(a+H'\) up to a bounded distortion allowance,
the last has terminal drawdown at most \(H'+O(1)\), and fixing
these two blocks puts the middle sum in an interval of length
\(a+H'+O(1)\) since \(B_j\ge-H'\). Pad each of the three
separately at bounded cost. By Gibbs comparison, probabilities
are bounded by a constant times the calculation with independent
blocks. The two end costs are \(O((1+a)/\sqrt j)\) and
\(O(1/\sqrt j)\) by (C19) and (Q38). The middle concentration
cost is \(O((1+a)/\sqrt j)\).

For the latter estimate it suffices to bound unit intervals.
At small \(t\), the analytic transfer splitting used in
[posterior §1](posterior.md) gives
\[
          |\mathbb E e^{itS_lU}|\le C e^{-cl t^2}+C e^{-c l}
\]
since the asymptotic variance is positive. Majorize a unit interval
by a translated constant multiple of a squared sinc whose Fourier
transform is supported in this fixed small neighborhood. Its
expectation is \(O(l^{-1/2})\). Fixed padding changes the sum by
a bounded amount, absorbed by a bounded number of intervals.
Thus no nonlattice assumption enters (Q53).

Now at an eligible time \(i\) and fixed \(j\), the condition
\(R_i-R_{i-j}\le a\) implies drawdown at most \(H+a\)
at \(i-j\), and the intervening block passes (Q53) with bounded
allowances. Use the proof of (Q52) with this sharper earlier
drawdown condition and the block probability from (Q53).
After normalization the limiting mass of this event is bounded by
\(C_H(1+a)^3 j^{-3/2}\), using the finite padded block test
with extra fixed slack. In any limiting history
\(\log(P_j/W_j)\) differs from that padded block sum by a bounded
constant. Thus
\[
       \Lambda_*\{\log(P_j/W_j)\le j^\rho\}
                          \le C_H (1+j^\rho)^3 j^{-3/2}.
\]
Use summability to obtain (Q51). All bounds pass to additional
limits using the same enlarged **clopen block** tests.

### 13.3. The center test under a polynomial tilt of history law

Suppose \(\Lambda[v]\le C(1+|v|)^B\nu[v]\), with some fixed
finite power. Under the product \(\Lambda(dp)\nu(dz)\) the
sampled future is almost surely determined by \(p,T_p(z)\).
To prove this, pad the history after \(C_1 n\) digits when
testing opposite first signs at precision \(2^{-n}\). Uniform
forgetting costs \(O(2^{-n})\) by increasing \(C_1\). Transfer
the padded test to the original history law, discard padding
with a fixed enlargement, and apply (B10). Thus the expected
sibling cross-probability divided by the precision is \(O((1+n)^B)\).
The same bound holds for each fixed common word before the split,
with a constant depending on that word: use the restriction identity,
bounded Gibbs comparison, and the same polynomial domination after
prepending the reversed common word.

At dyadic mesh \(2^{-n}\), fix a prefix \(w\).
For \(\Lambda\)-almost every \(p\) the corresponding same-cell
cross-density \(T_{w,n}(p)\) from
[posterior §1](posterior.md) is at most \(n^{B+2}\) eventually
by Markov and summability. Intersect over the countable words.
The proof of (P1) applies to any fixed chart \(p\), since
it uses width comparison and sampled log-ratio excursions,
both uniform in the choice of chart. The polynomial upper bound
excludes failure of an almost-sure inverse.

A measurable simultaneous uniqueness set follows by disintegrating
the product law given \(p,T_p(z)\). Its conditional law is a point
mass at the sampled future on a full-measure set. Both positive
and negative fixed shifts of (Q50) are still dominated by a constant
times a product of the same kind. Indeed moving finitely many signs
across the cut costs bounded Gibbs factors, and the shifted past
still satisfies a polynomial cylinder upper bound. Take a sum of
the countably many dominating past measures with sufficiently small
positive coefficients to retain the same exponent \(B\), and apply
the product assertion to that single measure. Intersect all the
shifts of the resulting full-measure uniqueness set.

## 14. Uniform tails before taking the critical scenery limit

For specificity let \(m=\lfloor0.6N\rfloor\),
\(0.75N\le n\le0.9N\); the same estimates hold on fixed slightly
enlarged ranges. As in §13, count all eligible times (Q49), where
\(H\) is fixed. Work on any event of probability bounded below at
fixed \(K\ge1\), with \(T_N\le C K\sqrt N\). Use actual masses in
the prescribed initial chart \(q\). Fix a radius multiplier \(M\ge1\)
and \(0<\rho<1/6\). Denote by \(B_{n,j,l}\) the \(\nu\)-mass of
other codes splitting from the sample at index \(i=n-j\) and
reading within \(M W_{n-l}\) of \(Y\), with \(0\le l\le j\le n-m\).

**Uniform tail lemma.** Except at a set of eligible times whose
conditional expected count divided by \(K\sqrt N\) has limsup
at most \(e_J\), where \(e_J\to0\) independently of \(K\), the
following hold simultaneously for all \(J\le j\le n-m\):
\[
 \begin{split}
      R_n-R_{n-j}&>j^\rho,\\
      B_{n,j,l}
          &\le W_{n-l}e^{R_n-j^\rho/2}
                                      \qquad(0\le l\le j).       \tag{Q54}
 \end{split}
\]
The order of limits is \(N\to\infty\) with the event and \(K\)
fixed in the above sense, then \(J\to\infty\).
In particular:
* The measured scenery restricted to the early prefix \([Z_m]\),
  at scale comparable to \(W_n\) with mass normalization \(P_n\),
  has omitted tail on a fixed window bounded by a constant times
  \(\sum_{j\ge J}e^{-j^\rho/2}\) when retaining the last \(J\)
  ancestors. This holds outside the stated exceptional times.
* At the retained times,
  \[
    \sigma_{Z_m}(B(Y,M W_{n-l}))
        \le C_{H,J,M} W_{n-l}e^{R_n}
                                  \quad(0\le l\le n-m).         \tag{Q55}
  \]

For the second assertion, the single prefix \(Z_{n-l}\)
costs at most \(e^H W_{n-l}e^{R_n}\) by eligibility. Earlier
splits with \(j>l\) are covered by (Q54) or, for \(j<J\), by the
trivial prefix bound with an additional factor \(0.49^{-J}\).
This gives (Q55). When using (Q41) only the radius at the actual
matched run length is needed. At this length the two earlier widths
are comparable, so (Q55) on the partner side with a fixed enlarged
multiplier suffices. One need not compare the two earlier widths
at unrelated depths.

**Proof of (Q54).** There are two steps when summing exceptional
weights over variable \(j\). For each fixed \(j\), the proof of
§13.2 bounds the expected count of violations of its first line by
\[
         C_H(1+j^\rho)^3 j^{-3/2} K\sqrt N+o_{j,K}(\sqrt N)
\]
after the stated conditioning. For arbitrary \(j\), before event
selection under the original sign law, one has the corresponding
bound \(C_H(1+j^\rho)^3 j^{-3/2}\sqrt N\) with no remainder.
Indeed the earlier visit test at \(i=n-j\) has probability at most
\(C_H(1+j^\rho)/\sqrt{i-m+1}\) by (Q38); condition on that
prefix, use (Q53), and sum over \(i\ge m\).
Thus one may first sum the conditional estimates for
\(J\le j\le J_1\) at fixed \(J_1\). For \(j>J_1\) use the
unconditional summable bound times the reciprocal event probability
and any marginal domination factor. Send \(N\to\infty\) and then
\(J_1\to\infty\) at each fixed \(K\). Only the first, uniformly
summable leading terms remain in the limsup. This distinction
removes any dependence of \(e_J\) on the rarity of the selected
event.

To prove the second line fix \(j,l\) and put \(i=n-j\).
It suffices to bound the event
\[
      B_{n,j,l}> W_{n-l}e^{R_i+j^\rho/2},                       \tag{Q56}
\]
since otherwise the first line implies the desired estimate.
Restrict to \(Z_i\) and use its Gibbs tail bound. The normalized
radius, apart from \(M\), is
\(r_*=W_{n-l}/W_i\in[0.49^j,1]\), and the normalized mass
threshold is \(r_* e^{j^\rho/2}\) up to a fixed constant.

Here a purely finite local test works in the prescribed chart.
Take \(b_j=\lceil1.5j\rceil\), using this notation only in this
proof. In the indicated depth ranges \(b_j\le i\) for large \(N\).
At shift \(i\) retain the previous \(b_j\) and next \(b_j\)
signs, padding the rest by a fixed continuation in each direction.
The chart and center errors are \(O(0.52^{b_j})=O(0.49^j)\),
by the chart and state contraction bounds. For each dyadic
\(D\) with \(0.49^j/2\le D\le1\) form the following test of
these \(2b_j\) digits:
\[
 \nu\{x:x_0\ne z_0,\ |T_{p'}(x)-T_{p'}(z)|\le C_M D\}
                           \ge c' D e^{j^\rho/2},                \tag{Q57}
\]
where \(p',z\) are the padded local history and future.
If (Q56) holds, one such test holds by binning \(r_*\).
Under the stationary law each test has probability
\(O_M(e^{-j^\rho/2})\), since we can remove padding with a
fixed enlargement, use bounded Gibbs comparison and apply (B10).
The union costs at most \(C_M(1+j)e^{-j^\rho/2}\). It already
covers all \(0\le l\le j\).

An eligible \(n\) also requires a visit at \(i-b_j\) with
drawdown at most \(H+C'j\) whenever \(i-b_j\ge m\).
For fixed \(j\) this holds for large \(N\). The proof of (Q52)
applied to the full local word after that visit bounds the
conditional expected count by
\[
       C_{H,M}(1+j)^2 e^{-j^\rho/2} K\sqrt N+o_{j,K}(\sqrt N).
\]
For arbitrary \(j\) and \(i-b_j\ge m\), use (Q38) at the earlier
cut, conditional Gibbs domination for the ensuing test, and sum
over positions. The corresponding unconditional bound is
\(C_{H,M}(1+j)^2 e^{-j^\rho/2}\sqrt N\).
If \(i-b_j<m\), then \(j\ge c_0 N\) for a fixed \(c_0>0\).
Use only the unconditional probability of the local test in this
range; the total expected number even after summing over all
\(n,j\) is \(o(1)\). Now use the same two-step summation through
\(J_1\) and beyond as for the first line. This proves (Q54).

These arguments require only \(b_j\le i\) and a fixed positive
gap between the lower terminal fraction and the early cut.
One can replace \(1.5\) by any fixed constant greater than
\(\log(0.49)/\log(0.52)\) with room to spare. On the displayed
ranges the exponent comparison is strict, so floors and shifts
of the selected depths by \(o(N)\) have no effect.
