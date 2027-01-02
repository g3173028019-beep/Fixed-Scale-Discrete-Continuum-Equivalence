# Shorter random histories and the arcsine transfer

There is a strict improvement over the second-width horizon in
[the late-suffix theorem](arcsine.md). The idea is to keep a finite
random history followed by the actual prescribed chart throughout
the Fourier argument. Conditional oscillation needs a small amount
of randomness near the end of the history. It does not require
random digits all the way to the observation mesh.

Let \(S,\nu,\chi,\chi_2\) have their previous meanings and write
\(T_p\) for any chart. For a fixed finite or infinite \(q\), use
\(\lambda_{m,q}\) for the law of \(wq\), \(w\) drawn from the
length-\(m\) marginal of the stationary reversible sign law.
Constants may depend on the fixed strength unless indicated otherwise.

**Finite-history estimate.** There is an absolute \(\delta>0\)
such that throughout a sufficiently weak cosine window, for every
\(0<t<1\), \(m\ge(1-\delta)\log_8(1/t)\), and every prescribed \(q\),
\[
     \iiint 1_{\{x_0\ne y_0,\ |T_p(x)-T_p(y)|\le t\}}
               d\nu(x)d\nu(y)d\lambda_{m,q}(p)
                                   \le C_\epsilon t.             \tag{FT1}
\]
The gain \(\delta\) obtained here is small. Its significance is
the strictness relative to the comparison by the second width.
The conclusion does not require stationarity of the prescribed end
of the history.

## 1. The finite angular Fourier input

Use the symmetric plane coordinates \(Z_p\), derivative directions
\(h_w\), and projective widths \(D(w)\) of
[bridges §§1–4](bridges.md). Take \(\beta>0\) as in the proof of
(B7), decreasing it if needed. Suppose \(f_0\) has the bounded
derivatives and lower bound (B6) of that lemma. We claim
\[
  \left|\int e^{i\omega f_0(Z_p)}d\lambda_{m,q}(p)\right|
       \le C_\epsilon |\omega|^{-0.02\beta},
 \qquad m\ge (1-\beta/2)\log_8|\omega|,\quad |\omega|\ge2 .       \tag{FT2}
\]

The estimate also holds when the \(m\) random signs have their
conditional law given any preceding word, with uniform constants.

**Proof.** Write \(\Omega=|\omega|\), \(n=\lfloor(1-\beta)
\log_8\Omega\rfloor\), and \(p=w u q\), where \(w\) consists of
the first \(n\) random signs. There are at least
\((\beta/2)\log_8\Omega\) free signs in \(u\).
As in (B7), fix the first and last \(\lfloor n/3\rfloor\)
symbols of \(w\). Conditional on these, replace the law of \(u\)
by that given just this fixed suffix. The total variation cost
is \(O(0.51^{\lfloor n/3\rfloor})\), even for finite \(u\).
All these statements allow the conditional initial law of the
random word. In fact by (B1) its likelihood multiplier on that
word is uniformly bounded with \(O(0.51^j)\) variation at
\(j\) common initial digits; one can also freeze this multiplier
at length \(n\).

The expansion from (B7) is uniform even at termination:
\[
  \omega f_0(Z_{wuq})=\omega f_0(Z_w)+\omega D(w)c\,B(uq)
                                    +O_\epsilon(\Omega^{-\beta}).
\]
Here \(c\) is bounded away from zero, and \(B\) is the quotient
with dominant direction \(J\) of [bridges §3](bridges.md).
It and \(c\) depend only on the frozen ends of \(w\) and on \(f_0\).
Joint approximation uses only contraction, bounded second derivatives
and the length-\(n\) estimate
\(\Omega^{0.95\beta}\le\Omega D(w)\le\Omega^{1.05\beta}\).
In particular it makes no approximation of the prescribed \(q\)
by a random completion.

Write \(\sigma\) for the conditional law of \(B(uq)\) after the
replacement. On the line it satisfies
\[
      \sigma(I)\le C_\epsilon\big(|I|^{1/4}+0.51^{|u|}\big).      \tag{FT3}
\]

Indeed the separation rule in that proof is
\(c_\epsilon(0.11)^j\) at a first split following \(j\) common
digits. It holds for two distinct length-\(|u|\) choices with
any fixed common continuation, including termination. Covering
uses conditional cylinder masses at most \(C0.51^j\) up to depth
\(|u|\); then one must allow the last atom. This proves (FT3),
since \(\log(0.51)/\log(0.11)>1/4\).

For \(T=C_\epsilon\Omega^{1.05\beta}\), Gaussian majorization
and the unit-interval Sobolev estimate in the frequency variable
give
\[
 \sum_{|j|\le T}\sup_{\xi\in[j,j+1]}|\widehat\sigma(\xi)|^2
       \le C_\epsilon T\big(T^{-1/4}+0.51^{|u|}\big)
       \le C'_\epsilon T\Omega^{-0.15\beta}.
\]
The same argument for the derivative works since it is the transform
of a bounded multiplier. The final power is valid because
\(-\log(0.51)/(2\log8)>0.15\).
The conditional probability of the frequency \(\omega D(w)c\)
lying in any unit interval is \(O_\epsilon(\Omega^{-0.95\beta})\)
by the log-derivative smoothing (B4) in the free middle portion
of \(w\). Thus the mean squared transform is bounded by a constant
times
\(\Omega^{(1.05-0.15-0.95)\beta}=\Omega^{-0.05\beta}\).
Cauchy–Schwarz proves (FT2).

## 2. Finite-history sibling comparison

Take \(\delta=\beta/100\), shrinking the weak window if necessary.
Use the signed dyadic bands (B11) at radius \(T\gg1\), with
\[
                    m\ge(1-2\delta)\log_8 T.                   \tag{FT4}
\]
Stop the angular prefix \(w\) when \(D(w)\) first drops below
\(T^{-0.9}\). All projective ratios tend uniformly to \(1/8\).
Thus
\[
       |w|\le(0.9+\delta)\log_8 T+O(1).
\]

The number of remaining random symbols is at least
\((0.1-3\delta)\log_8 T-O(1)\). This exceeds
\((1-\beta/2)\log_8(|\xi|D(w))\) on the band
\(|\xi|\asymp T\) for large \(T\), since
\(3\delta<0.05\beta\).
After freezing \(w\), the conditional suffix is precisely of
the form in (FT2). Consequently (B9) holds for this suffix with
exponent \(0.02\beta\): its phase divided by \(D(w)\) has the
same uniform derivative and nonvanishing estimates (B8) and (B6).

All other steps of (B11) are unchanged. To specify the losses,
the near box graph has degree at most \(C_\epsilon T^\eta\)
and the sum of its squared box bounds is at most
\(C_\epsilon T^\eta\), where one takes the weak window small
enough for \(2\eta<0.001\beta\).
The variable offset errors cost \(O_\epsilon(T^{-0.08})\)
before these factors and (FT2) gives
\(O_\epsilon(T^{-0.002\beta})\) there.
Thus for the corrected-coordinate sibling difference law with
angular measure \(\lambda_{m,q}\), the integral against any fixed
smooth rescaled annular cutoff of its transform is
\(O_\epsilon(T^{-c\beta})\) for an absolute \(c>0\) in (FT4).

To obtain (FT1) use a nonnegative Schwartz majorant of
\(1_{[-Ct,Ct]}\) with Fourier support \([-C'/t,C'/t]\),
constructed as the square of a rescaled real band-limited function
nonzero near the origin. Here \(C\) absorbs the uniform
bi-Lipschitz coordinate change. All needed annuli satisfy (FT4)
for small \(t\), with the extra \(\delta\) absorbing the fixed
cutoff enlargement. Rescaled derivatives in the band estimate
are uniformly bounded. Fourier inversion gives a factor \(t\)
times a bounded low contribution and the geometric sum of band
estimates, as claimed. This finite Fourier cutoff is necessary:
no infinite-frequency bound for a fixed finite random prefix is
being asserted.

## 3. A strict extension of the all-chart horizon

Now take \(h=\chi\) and put
\[
      \theta_F=\frac{(1-\delta)\chi}{\log8+(1-\delta)\chi}.
                                                                    \tag{FT5}
\]
There is an absolute \(c>0\) such that
\(\theta_F\le \chi/\chi_2-c\delta\) throughout a sufficiently weak
window. Indeed \(\chi\to\log2,\ \chi_2-\chi\to\log8\).
The ratio in (FT5) consequently tends to
\((1-\delta)/(4-\delta)<1/4\).

**Theorem.** Equations (1)–(12) of [arcsine](arcsine.md)
hold with \(\theta_F\) in place of \(\theta\), uniformly for
prescribed finite and infinite charts. In particular the exact
conditional success for a block from \(bN\) through \(cN\) given
the first \(bN\) signs and one scalar cell of mesh \(e^{-\chi N}\)
has limit
\[
             \frac2\pi \arccos\sqrt{\frac{c-b}{1-b}}
                       \qquad(\theta_F<b<c<1).
\]
For the whole prefix the corresponding arcsine upper bound applies
already at \(a\ge\theta_F\), and the full entropy deficit upper
constant becomes \(v\sqrt{2/\pi}/\sqrt{1-\theta_F}\).

**Proof.** It suffices to prove the late split estimate at a
fixed horizon and then rescale. Let \(b>\theta_F\) with strict
margin, and consider a split after \(l\ge bN\) common symbols
with \(l\le C N\). For a typical sampled prefix \(w\), the
normalized test radius
\[
                       r_l=e^{-\chi N}/W_w(q)
\]
satisfies \(l\ge(1-\delta)\log_8(1/r_l)\), even with a fixed
factor in the test radius. In fact
\(l\log 8>(1-\delta)\chi(N-l)\) with a fixed linear margin.
Use the width large deviations and uniform bounded distortion
simultaneously over the indicated range. The failure probability
is exponentially small.

Condition on \(w\) and restrict in the **actual** chart \(q\).
The competitors and true tails are both dominated by the Gibbs
future law after the usual probability factor for the competitor
prefix. The restricted chart is \(T_{\bar w q}\).
For \(r_l<1\) divide the random radius into \(O(N)\)
dyadic bins. In each bin enlarge the test to its upper endpoint,
normalize by the lower endpoint, then drop the bin condition.
Reversibility gives \(\bar w\) its ordinary length-\(l\) marginal,
so (FT1) applies. Radii above one are trivial. This proves an
\(O(N)\) bound on the expectation of the normalized first-split
mass on the good event as in [arcsine §1](arcsine.md). Markov and
a union bound give its polynomial high-probability bound to arbitrary
order. The prefix lower bound, grid count, Brownian maximum
comparison and entropy estimates in (1)–(12) there only require
this late starting fraction; the rest follows by those arguments.

## 4. A first-passage identity for the unresolved part

The following gives a second approach independent of §§1–3.
Use any joint subsequential limiting clock from
[full-arcsine §§1–4](full-arcsine.md). Write \(X=vB\),
\(M(t)=\max_{s\le t}X(s)\), \(D(t)=D(0,t)\) and \(A(t)=D(t)-X(t)\).
In particular \(X\) is Brownian in the joint past filtration and
\(D\) is adapted, continuous, nondecreasing and at least \(M\).
It extends continuously at zero with \(D(0)=0\) by monotonicity
and \(\mathbb E D(t)\lesssim\sqrt t\) from the finite-resolution
envelope. Use the contact coefficient \(c(t)\) of (A6).

Define the deterministic positive measure on pairs of time and
strictly positive height by
\[
 \mathcal L(ds,da)=
     \mathbb E\left[1_{\{A(s)>0\}}\,
                    \delta_{A(s)}(da)\,dD(s)\right].
\]
It describes increases in the scalar log-density clock while strictly
above the input path, and has finite mass on bounded time horizons.
For \(u>0,\ a>0\) set
\[
       k(u,a)=\frac{a}{v\sqrt{2\pi}u^{3/2}}
                      e^{-a^2/(2v^2 u)},\quad
       F(u,a)=2\Phi\big(a/(v\sqrt u)\big)-1,\quad F(0,a)=1.
\]
Here \(\Phi\) is the standard Gaussian distribution function.

**Theorem.** Almost everywhere in terminal time \(T\),
\[
   \boxed{\displaystyle
         (1-c(T))\frac{v}{\sqrt{2\pi T}}
               =\int_{0<s<T,\ a>0} k(T-s,a)\,\mathcal L(ds,da).
        }                                                       \tag{FT6}
\]
For every fixed \(T>0\),
\[
     \boxed{\displaystyle
         \mathbb E[D(T)-M(T)]
              =\int_{0<s\le T,\ a>0} F(T-s,a)\,\mathcal L(ds,da).
        }                                                       \tag{FT7}
\]

**Proof.** For \(y>0\) use the two first crossings
\[
           S_y=\inf\{s:D(s)\ge y\},\qquad
           \tau_y=\inf\{s:X(s)\ge y\}.
\]
Both are stopping times, and \(S_y\le\tau_y\) since \(D\ge M\).
Continue \(X\) by fresh Brownian motion if a longer horizon is
needed. Up to the final time of interest this does not alter the
events. At \(S_y<\infty\), the crossing has occurred simultaneously
exactly when \(A(S_y)=0\). Otherwise \(S_y<\tau_y\), and given
the past at \(S_y\) the delay \(\tau_y-S_y\) has the Brownian
first-passage law over height \(A(S_y)\). Its density and survival
probability are \(k\) and \(F\) by reflection.

On each path integration of levels \(dy\) against \(S_y\) gives
\(dD\), and against \(\tau_y\) gives \(dM\). The simultaneous
levels give precisely \(1_{\{A=0\}}dM\), up to null levels:
if \(D(\tau_y)=y\) and \(S_y<\tau_y\), then \(y\) is a plateau
value of the continuous nondecreasing \(D\), and there are at most
countably many. Equivalently this contribution is
\(1_{\{A=0\}}dD\). The remaining arrivals have mean density
\[
                \int_{s<T,\ a>0} k(T-s,a)\,\mathcal L(ds,da)
\]
by the strong Markov property at \(S_y\), followed by integration
over levels and Tonelli. Subtract the mean simultaneous arrivals
from \(\mathbb E\,dM\), using (A6), for (FT6). For (FT7)
integrate the probability of \(S_y\le T<\tau_y\), again conditioning
at \(S_y\). No independence of the clock and the driving path has
been used.

### A one-interval rigidity consequence

For the chosen limiting clock there is a deterministic
\(T_*\in[0,\infty]\), restricted to available times, such that
\(D=M\) almost surely up to \(T_*\). Beyond \(T_*\), at **every**
fixed terminal time \(T\), one has
\[
               \mathbb E[D(T)-M(T)]>0.
\]
Moreover \(c(T)<1\) almost everywhere there, with a uniform gap
below one on each compact subinterval strictly beyond \(T_*\).
Take \(T_*\) to be the earliest time in the support of the time
projection of \(\mathcal L\), or infinity if it is zero. Formula
(FT7) and countably many rational times give the initial identity,
using continuity. After \(T_*\) the strict expectation follows by
positivity of \(F\). For the uniform gap use (FT6), restricting the
integral to a positive-mass compact time-height rectangle strictly
before the test interval and bounded away from zero height.
Its kernel has a strictly positive minimum. The time projection
has no atoms because the sample clocks are continuous.

In particular, if the optimal scalar success on a single limiting
clock agrees with the ordinary arcsine prediction at **one** depth
\(a\) with \(\theta T<a<T\), then necessarily
\(D=M\) on the **whole** interval \([0,T]\) almost surely.
Indeed (A7) of [full-arcsine](full-arcsine.md) gives \(c=1\)
almost everywhere on \((a,T)\), impossible if \(T_*<T\).
The same conclusion follows if the boundary coefficient in (A8)
has value one at a single Lebesgue point \(T\) of \(c\), by the
uniform gap above. For this clock one obtains exact success also
at every earlier terminal time and every late fraction there.
More generally, before the boundary time the early and late
maxima agree in their contribution to the scalar entropy, while
after the boundary time **every** strict late fraction has strictly
smaller success than the arcsine expression.

With a terminal time \(T>T_*\) the deficit has an explicit positive
representation. At any \(\theta T<a<T\), Tonelli in (A7) and
(FT6) gives
\[
 \begin{split}
  \frac2\pi\arccos\sqrt{a/T}
    -\lim S_N(a,T)
  &=\sqrt{\frac2\pi}\,\frac1v
       \int_{s<T,\ x>0}
          \int_{\max(a,s)}^T\frac{k(t-s,x)}{\sqrt{T-t}}\,dt\,
                                                       \mathcal L(ds,dx).
 \end{split}                                                     \tag{FT8}
\]

## 5. A single numerical target suffices for full uniform transfer

Here and below choose any fixed late fraction \(a_0\in(1/2,1)\).
Use dyadic logarithmic mesh \(L_N=\lfloor\chi N/\log2\rfloor\log2\)
and any one fixed grid translation. Put
\[
 \begin{split}
 D_N(q,x)&=L_N+\log\nu\{z:T_q(z)\text{ lies in the sampled cell}\},\\
 J_N(q)&=\frac{\mathbb E_\nu D_N(q,x)-
                   \mathbb E_\nu\max_{0\le j\le N}S_j(\psi-\phi)(x)}
                      {\sqrt N}.
 \end{split}
\]
Use integer horizons, with bounded rounding harmless. Uniformly in
\(q\), the negative part of the **sampled difference** divided by
\(\sqrt N\) tends to zero in \(L^1\) by the cell lower bound,
the typical width stop and uniform integrability in
[arcsine §§1–3](arcsine.md). Here and below the dependence on
strength is fixed.

Consider either all infinite initial charts, or all finite and
infinite charts. The following three assertions are equivalent
within the chosen class.

1. Optimal prefix success at \(a_0\) tends uniformly to
   \((2/\pi)\arccos\sqrt{a_0}\).
2. \(\sup_q |J_N(q)|\to0\).
3. At every fixed \(0<a<1\) the entire sequence has the ordinary
   arcsine success limit uniformly in chart and grid position.
   The normalized sampled log loss converges jointly with the
   Brownian path to \(M^0(1)-M^a(1)\), also in first moments.

In these statements the [clock comparison and saturation test](full-arcsine.md)
can be applied to deterministic sequences of changing charts. To
clarify that uniformity, the posterior-pair couplings have marginals
exactly \(\nu\); tightness, hitting depths and the shifted-history
tests are all uniform. The large-run exclusion of
[the matching argument §11.2](review-one-reading.md) was phrased
at a fixed chart. For changing charts use instead the uniform
sampled estimate
\(\log(\sigma_q(B(T_q(x),e^{-u}))/e^{-u})=O_{\Pr}(\sqrt u)\)
from [arcsine §§1–3](arcsine.md) and the neighboring-cell test.

At all radii \(W_i\) with \(i\le C N\) this gives the required
upper bound \(\sigma_q(B(T_q(x),C'W_i))\le W_i e^{\eta N}\)
simultaneously with probability tending to one: take a fixed
grid in \(-\log W_i\) of step \(\eta N/3\) through the
\(O(N)\) range, then enlarge to the next broader tested radius.
This avoids any assumption of near-one Frostman exponents at
all points of a fixed-strength chart. The other record and
tangent bounds used by the saturation test are independent of
the original deterministic chart after restriction and coupling.
It suffices to use (A5)–(A7) at strictly late fractions here.

**Proof of the equivalence.** If 1 holds, every limiting clock
for every sequence of charts has the ordinary success limit
at \(a_0\). By (FT8), \(D(0,t)=M^0(t)\) up through \(t=1\).
Uniform integrability gives 2 by the subsequence criterion.
Conversely 2 implies that same equality in all limits, by
nonnegativity and (FT7). The joint limit law of all supplied-prefix
densities is now forced as well.

Indeed give the first \(m=\lfloor aN\rfloor\) signs \(w\).
The joint log density at the terminal mesh is the sum of
\(\log(\nu[w]/W_w(q))\) and the sampled log density in the
chart \(T_{\bar w q}\) at residual precision \(L_N+\log W_w(q)\),
with an induced grid position. This is again a chart of the
chosen class. The conditional continuation law differs from
the reference Gibbs law by two-sided bounded factors, so the
density costs differ by \(O(1)\) and the sampled \(L^1\) upper
estimates pass by domination. The residual precision equals
\(\chi(1-a)N+o_{\Pr}(N)\), with exponential tails for deviations
by a fixed fraction. Condition on the word first. Apply 2 and
the universal lower bound at its deterministic residual horizon,
including grid changes and bounded rounding by the two-sided
likelihood ratio comparison for partitions of bounded mutual
intersection. The maximal inequality and tight modulus of the
rescaled path then give for each \(0<a<1\),
\[
                            D(a,1)=M^a(1)                         \tag{FT9}
\]
in every joint limit, with uniform integrability. Indeed one may
replace the random residual length by \(N-m\) at normalized
\(L^1\) cost tending to zero. The rare shorter or longer horizons
cost negligibly by the word-cell counting estimate.

For success from above, on the event that the Brownian maximum
occurs strictly before \(a\) the loss in (FT9) relative to
\(D(0,1)\) is strictly positive. The chance of correctly decoding
a word of posterior at most \(e^{-\eta\sqrt N}\) is at most that
threshold. Let \(\eta\downarrow0\).
For the reverse direction let the global maximum occur at
\(s>a\). Choose \(a<b<s<t<1\) rational with \(b>\theta t\).
Then the late-fraction result (A4) at horizon \(t\) gives
vanishing loss in ordinary posterior probability for the first
\(bN\) signs on this event. These tests for a countable choice
of \(b,t\) cover the desired event up to null sets.

The posterior transfer here can use nested grids by taking the
coarse grid with mesh an integer power of two times the actual
one, with logarithmic precision rounded to within a bounded
error of \(\chi Nt\). For completeness, if \(P,P'\) are sampled
posteriors of the same label at coarse and fine resolution,
\(\mathbb E[(1-P')/(1-P)]\le1\), with \(0/0=0\), by conditional
Jensen on each coordinate. Thus a sampled posterior converging
to one on any event still does so after refinement, even when
the event itself is not known to the observer. The shorter word
has posterior at least that of the longer one. For arbitrary
terminal meshes the common-cell comparisons of (A4) use only the
mesh order, and normalized clock limits are unchanged by bounded
rounding. More formally apply the countable tests on one jointly
converging subsequence, first at a finite number of pairs and then
exhaust the maximum event. This yields 3. The remaining implication
is immediate.

This criterion leaves a single scalar expectation at a terminal
mesh, equivalently a single strict late success test. The uniform
inclusion of shifted charts in the tested class matters when
deducing the upper bound at early fractions.

## 6. A category and dimension obstruction to exceptional infinite charts

For the class of **infinite** histories there is a further reduction.
Give this compact shift the metric \(e^{-|p\wedge p'|}\).
If the uniform conclusion in §5 fails even along a moving sequence
of infinite charts, then for some \(\delta_1>0\) the set
\[
         \mathcal B=\{p:\limsup_N J_N(p)\ge\delta_1\}            \tag{FT10}
\]
contains a dense \(G_\delta\) and has Hausdorff dimension bounded
below by a positive constant in **every** history cylinder.
Every history in \(\mathcal B\) fails the ordinary success
prediction in liminf at every fixed strict late fraction.
Nevertheless \(\mathcal B\) has stationary probability zero.

In particular proving the ordinary success limit at a single fixed
strict late fraction on just a **nonmeager** collection of infinite
histories would suffice for the entire uniform conclusion there.
The same would follow by an upper bound of zero on the Hausdorff
dimension of the histories failing that one prediction.
This criterion concerns infinite histories. A terminating symbol
is isolated, so no conclusion for a terminal chart is inferred by
taking it to be a member of this Cantor space.

**Proof.** By §5 suppose \(J_N(q_N)\ge d>0\) along a sequence
of infinite histories. Use \(R_j=S_j(\psi-\phi)\), and let
\[
       V_N=(D_N(q_N,x)-\max_{0\le j\le N}R_j)/\sqrt N,\qquad
       C_j=-\log\Pr\{Z_j\text{ is its sampled value}\mid
                          \text{terminal cell at }q_N\}.
\]
These are variables on the input law \(\nu\).
Fix \(\eta>0\) small with \(2\eta<1/4\), and average over all
integer \(j\in[\eta N,2\eta N]\). Write \(j_+=\lfloor2\eta N\rfloor\).
The variables \(V_N,C_{j_+}/\sqrt N\) are uniformly integrable
by [arcsine §3](arcsine.md), with
\(\mathbb E C_{j_+}/\sqrt N\le C\sqrt{2\eta}\) and \(C_j\le C_{j_+}\).

Take any fixed history cylinder \([v]\) and use the event
\(\overline{Z_j}\in[v]\). Its frequency over the specified range
tends almost surely to \(\nu[v]\) by ergodicity and reversal.
Use this frequency as a bounded weight on
\(V_N-C_{j_+}/\sqrt N\) and apply uniform integrability. With the
choice \(C\sqrt{2\eta}<d/4\) independent of \(v\), for all large
\(N\) in the sequence,
\[
  \operatorname{avg}_{j}
   \mathbb E\big[1_{\{\overline{Z_j}\in[v]\}}
              (V_N-C_j/\sqrt N)\big]\ \ge\ \tfrac12 d\,\nu[v].
                                                                    \tag{FT11}
\]
The threshold in \(N\) can depend on \(v\); no uniform mixing
claim for growing tests is made.

Given \(w=Z_j\), put \(p=\bar w q_N,\ L'=L_N+\log W_w(q_N)\)
and \(N'\) the nearest integer to \(L'/\chi\).
Uniformly \(N/2\le N'\le 2N\) for small \(\eta\) and large \(N\),
and \(N'=N-j+o_{\Pr}(N)\) by the width law. The exact affine
restriction gives
\[
  D_N-C_j=\log(\nu[w]/W_w(q_N))+D',
\]
where \(D'\) is the actual residual log density at precision \(L'\)
with the induced grid and conditional input. But
\(\max_{i\le N}R_i\ge R_j+\max_{0\le l\le N-j}(R_{j+l}-R_j)\).
Therefore the left side of (FT11) is bounded above by
\[
  \operatorname{avg}_j
     \mathbb E\!\left[
       1_{\{\bar w\in[v]\}}
        \frac{(D'-\max_{0\le l\le N'}(R_{j+l}-R_j))_+}{\sqrt N}
                  \right]+o(1).
\]
The maximum time change costs \(o(1)\) uniformly in the average
by the tight modulus and squared maximum bound on \([0,3]\).

Conditional on \(w\), the expectation of this positive part divided
by \(\sqrt N\) is at most
\[
                  C'\big((J_{N'}(\bar w q_N))_++o(1)\big)
\]
by the same conditional-law and residual-grid comparisons as in
§5. The small error is uniform over the words since \(N'\ge N/2\).
All \(J_{N'}\) are bounded uniformly. Thus fixed constants
\(c_1,c_2>0\), independent of \(v\), give
\[
 \operatorname{avg}_j \sum_{\substack{|w|=j,\ \bar w\in[v]\\
                                   J_{N'}(\bar wq_N)>2c_1}}
                    \nu[w]\ge c_2\nu[v].                       \tag{FT12}
\]

For each such witness, all histories sharing the first
\(L=\lceil C_0 N\rceil\) digits of \(\bar w q_N\) satisfy
\(J_{N'}>c_1\) for large \(N\), with \(C_0\) fixed sufficiently
large. Indeed the charts differ by less than a terminal mesh
by uniform exponential forgetting. Under the same input,
the two observed cell names determine each other up to three
choices; their entropies differ by at most \(\log3\). Taking
unions of the witness cylinders at all horizons beyond any
given cutoff thus gives a dense open set by (FT12).
Intersect the countably many such sets for the category assertion.

For the dimension assertion start in any cylinder and iterate
(FT12) inside each retained cylinder. At one stage take a common
new \(N\) so large that all currently required finitely many tests
apply and the preceding lengths sum to \(o(N)\) over successive
stages. Inside each parent \([v]\) choose one \(j\) attaining
the average bound. Project its good reversed words to prefixes
of length \(m=\lfloor\eta N\rfloor\), retaining one witnessing
length-\(L\) completion per distinct prefix. Reversibility
ensures that the retained \(m\)-prefixes have union of probability
at least \(c_2\nu[v]\). Split the parent mass among completions
proportionally to these prefix probabilities.

For intermediate lengths \(l\) from \(|v|\) to \(m\), the relative
mass is at most \(C c_2^{-1} 0.51^{l-|v|}\) by Gibbs comparison.
For lengths from \(m\) to \(L\) use the same estimate with \(m\)
in place of \(l\). Thus the iterated measure is Frostman at any
exponent strictly below \((\eta/C_0)|\log0.51|\) in the stated
metric. To see the uniform interpolation, at each full stage the
log mass drops by at least
\((m-|v|)|\log0.51|-O(1)\); the previous lengths are negligible.
Within the next stage it drops at the larger rate
\(|\log0.51|\) up to its free prefix length with one bounded
additive loss, then cannot increase. The limiting compact subset
lies in (FT10) with \(\delta_1=c_1\).

Finally each fixed member of (FT10) has a subsequence with positive
mean excess. By uniform integrability a limiting clock on that
subsequence has \(\mathbb E[D(1)-M(1)]>0\); (FT7)–(FT8) give a
strict shortfall at every fixed strict late fraction on that same
subsequence. For the probability statement [arcsine §1](arcsine.md)
gives the running maximum from depth zero in stationary charts, with
summable exceptions in the joint law. Gibbs comparison allows the
independent input \(\nu\) as well. Thus for almost every chart
the normalized sampled excess tends to zero in probability by
Fubini and the width stopping comparison. Uniform integrability
then gives \(J_N\to0\). This proves the assertion.

## 7. Applying the shorter horizon to record selection

The preceding finite-history argument lowers the starting fraction
also in the saturation test and the resulting late success formulas
[full-arcsine (A4)–(A13)](full-arcsine.md). Namely one may take
\(v>\theta_F T\) instead of \(v>\theta T\).
Only the long-lag part of the empirical tail estimate needs an
additional check beyond §3. Here are details.

Work with terminals \(n/N\) inside a compact subinterval of
\((v,T)\), initial early cut \(\lfloor vN\rfloor\).
For each fixed lag and all lags up to \(cN\), \(c>0\) sufficiently
small, the padding and local tests in [Q54](review-one-reading.md)
still work with room before the earlier cut. The three-block
estimate for the backward fluctuation test needs no angular rate
and its summation at larger lags is unchanged. For the larger-lag
opposite-branch test, write \(i=n-j\ge\lfloor vN\rfloor\) and
\(0\le l\le j\). The normalized radius at \(i\) is a fixed
constant times \(W_{n-l}/W_i\), and uniformly outside a negligible
width event,
\[
       \log(W_i/W_{n-l})
          \le \chi(TN-i)+o(N).
\]
Therefore \(i\ge(1-\delta)\log_8(W_i/W_{n-l})\) with linear
slack by (FT5). Discretize the radii into \(O(N)\) dyadic bins.
On each bin first bound the radius from above and its reciprocal
from above, then drop the restriction, using (FT1) for the law of
the reversed prefix of length \(i\) with the actual chart appended.
This gives an \(O(N)\) expectation bound for the normalized split
mass before the allowance \(e^{j^\rho/2}\). The latter absorbs
all polynomial factors in summing over \(j\ge cN\), terminals
and tested radii. This establishes (Q54)–(Q55) with the new
margin; the conditional passage uses the same fixed-lag and
summable-tail splitting as before.

The rest of the saturation proof uses strict separation of the
terminal times from the comparison horizon, the coarse lower
bound on width, and the posterior lists at a scale only slightly
finer than the given prefix depth. The latter lists require
\(v\) strictly less than the first terminal fraction, which
is unchanged. Thus (A2), the saturation lemma and its ensuing
zero-defect test use \(\theta_F\) throughout. The same replacement
on the short intervals used in the contact calculation and the
terminal comparison keeps every margin strict. The original
second-width argument still suffices for [the critical inverse](critical-reading.md)
at its particular numerical fractions.

## 8. Reading the excess by deterministic time averaging

There is a quantitative converse to (FT8). On any sequence of
limiting clocks with \(T>0\), fixed \(a\in(\theta_F T,T)\), if
their ordinary success shortfall at \((a,T)\) tends to zero,
then
\[
                \mathbb E[D(T)-M(T)]\longrightarrow0 .           \tag{FT13}
\]
It is useful to make the constants independent of the clock.
On a rectangle \(0<s\le T-\eta,\ \eta\le x\le K\),
the inner integral in (FT8) is bounded below by a positive number
depending only on \(v,T,a,\eta,K\), by restricting \(t\) to a
fixed nondegenerate interval between \(\max(a,T-\eta)\) and \(T\).
On this rectangle use \(F\le1\) in (FT7). For heights below
\(\eta\) and \(s\le T-\eta\) we have \(F\le C_v\sqrt\eta\).
The mass with \(s>T-\eta\) is at most \(C_v\sqrt\eta\),
by the domination \(dD\le dM^w\) there for any fixed
\(w\in(\theta_F T,T-\eta)\), or by the Brownian maximum
increment bound. Finally the mass with \(x>K\) is at most
\[
 \mathbb E\left[D(T)
            1_{\{D(T)+\sup_{s\le T}|X(s)|>K\}}\right]=o_K(1)
\]
uniformly by the second moments from the dyadic prefix argument
in [the critical review](review-critical.md) and the path maximal
inequality.

First let the probability shortfall vanish with \(\eta,K\)
fixed, then choose \(K\) large and \(\eta\) small. This proves
(FT13). The reverse implication follows as well. For any
\(0<\eta<T-a\), the contribution to (A7)'s shortfall from
\(t>T-\eta\) is \(O_{a,T}(\sqrt\eta)\). On \((a,T-\eta)\)
integrate (FT6); an arrival there comes from a strict increase
that occurred before \(T-\eta\), possibly at small height.
Instead of estimating those small heights from (FT7), one can
use compactness of the limiting laws and the zero-defect theorem:
on any convergent subsequence with mean excess tending to zero,
\(D(T)=M(T)\) almost surely, hence (A5) gives zero shortfall.
For clarity, the convergence of the success value under limits
of limiting laws follows by taking a diagonal sequence of actual
experiments approximating each law jointly with its terminal
posterior and then applying (A4)–(A5). This also allows \(T\)
to be held fixed at one. Thus equality in a single late
probability, optimally averaged over a prescribed collection of
charts, cannot conceal a nonvanishing mean entropy excess on
a subcollection of positive weight.

The results above leave one unanswered possibility: a limiting
clock can satisfy the inequalities used here while carrying
positive strict-increase mass \(\mathcal L\). Excluding that
mass for the actual cosine laws, or constructing a chart
realizing it, is still necessary for an unconditional full arcsine
statement.
