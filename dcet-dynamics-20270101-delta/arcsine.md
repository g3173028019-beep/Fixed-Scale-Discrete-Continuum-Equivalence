# Reading a critical forecast in every initial chart

At every sufficiently weak positive critical cosine strength the exact
posterior profiles at the iterated-logarithm scale are the nondecreasing
Strassen paths (§6). At intermediate scales between the central limit and
linear scales the same paths give the exact quadratic cost (§9). Both
results include the original forecast. At the central limit scale §§1–4
give the arcsine upper bound above the second-width fraction and strictly
positive error at every positive fraction. Backward records rule out
recovering even \(j/(\log j)^{11/10}\) symbols uniformly on any
positive-measure piece (§7). The full arcsine equality holds for the
stationary ensemble. Section 8 shows why the original chart needs
additional information for this equality.

Fix a sufficiently small positive critical cosine strength. Use the charts,
Gibbs law \(\nu\), width potentials \(\phi,\xi\), and two-sided extension
\(\lambda(dp)\nu_p(dz)\) of [January](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md).
Put
\[
  h=\chi,\qquad \theta=\chi/\chi_2\in(0,1),\qquad
  R_j=S_j(\psi-\phi),\qquad \delta=e^{-\chi N}.
\]
The functional central limit theorem for \(R_{\lfloor Ns\rfloor}/\sqrt N\)
has limit \(X=vB\) for a standard Brownian motion \(B\), with \(v>0\).
We use input \(\nu\) and an arbitrary chart \(q\), finite or infinite,
including the original forecast after its harmless affine normalization.
The mesh-\(\delta\) grid can have any deterministic translation.

The extra input is [the stationary sibling estimate (B10)](bridges.md),
averaged over stationary histories at this fixed strength:
\[
 \int\!\!\iint {\bf1}_{x_0\ne y_0,\ |T_p(x)-T_p(y)|\le t}
                \,d\nu(x)d\nu(y)d\lambda(p)\le C t .
 \tag{A}
\]
A fixed power of \(1+|\log t|\) lost on the right would also suffice.

## 1. The late suffix has exactly the running maximum

Write \(M_j(s)\) for the mass of the sampled grid cell of mesh
\(e^{-\chi Ns}\) inside the sampled prefix \(Z_j\). Set
\[
   D_j(s)=\log M_j(s)+\chi Ns,\qquad
   C_{i,j}(s)=D_i(s)-D_j(s),\quad i\le j .
\]
Thus \(C_{i,j}\) is the log loss for the sampled intervening block given
the grid and the first \(i\) symbols. Set \(s=1\) when omitted.

For \(0<s\le1\), \(\theta s<b<s\), simultaneously for
\(\lfloor bN\rfloor\le j\le \tau_s\), where \(\tau_s\) is the first
depth of prescribed-chart width at most \(e^{-\chi Ns}\),
\[
        D_j(s)=\max_{j\le l\le\tau_s}R_l+O(\log N).
 \tag{1}
\]
For \(\lfloor bN\rfloor\le i<j\le\tau_s\),
\[
        M_i(s)-M_j(s)\le N^C e^{-\chi Ns}\exp\max_{i\le l<j} R_l .
 \tag{2}
\]
Failure probabilities are \(O_A(N^{-A})\) for arbitrary \(A\) by choosing
the logarithmic constants. The bounds on failure probabilities are uniform
in the prescribed chart and grid offset.

**Proof.** Couple \(z\) to the stationary history \(p\). At any fixed
depth \(l\), the shifted history \(p_l\) and true tail have the stationary
joint law. Given \(Z_l\), the competitor tail has law comparable to
\(\nu\). In chart \(p\), the distance between outputs with this prefix
equals \(W_l(p)\) times their distance in \(p_l\). Take the mass of
competitors first differing immediately after \(Z_l\) and at distance
at most \(C_0e^{-\chi Ns}\), divided by
\(\nu[Z_l]e^{-\chi Ns}/W_l(p)\). Its expectation is \(O(1+N)\)
for \(l\le C_1N\). Indeed use dyadic bins for the random target
radius \(C_0e^{-\chi Ns}/W_l(p)\) below one, discard the bin indicator
after enlarging the radius to the upper endpoint, and apply (A).
The true conditional law \(\nu_{p_l}\) is uniformly comparable to
\(\nu\). Radii above one cost a constant. Markov's inequality and
a union bound give a polynomial majorant at every depth.

The second width \(B_{Z_{\lfloor bN\rfloor}}\) is at most \(e^{-\chi Ns}\)
outside an exponentially small exception by bounded distortion and
\(b\chi_2>s\chi\). This follows from the Gibbs partition estimate for
\(\psi+t\xi\) for small \(t>0\), using pressure derivative \(-\chi_2\).
All later second widths obey the same estimate up to constants. By
[D3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md), every competitor in the
prescribed cell sharing this many signs is counted in the stationary
ball test for fixed \(C_0\). This proves (2), using
\(\log(\nu[Z_l]/W_l(p))=R_l+O(1)\). The remaining mass is bounded by
\(\nu[Z_{\tau_s}]\), proving the upper half of (1). The lower half
holds for all earlier depths including zero by counting at most
\(2+W_l(q)e^{\chi Ns}\) cells in a cylinder, as in
[January §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).
All width stopping depths are \(O(N)\).

For fixed \(\theta s<b<c<s\) the cost
\(C_{\lfloor bN\rfloor,\lfloor cN\rfloor}(s)/\sqrt N\) has limit
\[
     M(b,s)-M(c,s),\qquad M(t,s)=\max_{t\le r\le s}X(r).
 \tag{3}
\]
The convergence is joint over finite lists, with the same Brownian
motion in all of them. It holds in first moments as well. Indeed
\(\tau_s/N\to s\), centered partial sums have a square-integrable
maximal bound on the \(\sqrt N\) scale, and logarithmic errors on
the exceptional events have negligible first moment by counting the
\(e^{O(N)}\) possible cell-word pairs. Depths \(cN\) with fixed
\(c<s\) exceed the stopping depth only with exponentially small
probability.

Optimal success for the intervening block **given its preceding
symbols** tends to
\[
           \frac{2}{\pi}\arccos\sqrt{\frac{c-b}{s-b}} .          \tag{4}
\]
When the maximum lies to the right of \(c\), (1)–(2) make the true
posterior tend to one. A maximum on the left gives vanishing posterior.
First exclude a tie within \(\eta\sqrt N\) and then take
\(\eta\downarrow0\), using uniqueness of the Brownian maximum.
For a posterior vector the mean probability at the sampled entry
is its squared Euclidean norm, bounded by the largest entry.
Conversely success from entries below a fixed threshold is at most
that threshold. This proves (4) by the Brownian arcsine law.

The same proof works from \(b=0\) under a stationary chart revealed
to the decoder, with input \(\nu_p\), since no chart comparison is
required. Summable polynomial failures also give the stationary
conclusion in almost every such chart over integer \(N\), for any fixed
sequence of grids. The Brownian limit persists under an absolutely
continuous change of input by approximating its density by cylinder
functions and using mixing after a fixed initial block.

## 2. Earlier signs can be charged to a coarser resolution

For \(s<1\),
\[
  C_{i,j}(1)\le C_{i,j}(s)+u
            \quad\text{outside probability }2e^{-u}.
 \tag{5}
\]
Indeed the expected coarse-to-fine likelihood ratio of the sampled
word, given fine cell and preceding symbols, is at most two, by
summing the coarse posterior vectors of the at most two coarse cells
intersecting the fine cell. The expected-cost inequality has additive
constant \(\log 2\) by Jensen.

Uniformly in the initial chart and grid, there is \(K\) such that
\[
              {\mathbb E} C_{0,m}(1)\le K\sqrt m
           \qquad (1\le m\le N).                               \tag{6}
\]
Choose \(1<r<\theta^{-1/2}\). Decompose the first \(m\)
signs at depths \(\lfloor mr^{-l}\rfloor\), working from the right.
On an interval of endpoints approximately \(n/r,n\) with \(rn\le N\),
use (5) and (3) at horizon \(rn\), rescaling the large parameter to
\(rn\) itself. The normalized endpoints then have strict margins
\(\theta<r^{-2}<r^{-1}<1\). This costs \(O(\sqrt n)\) in mean.
Rounding costs \(O(1)\) in mean by the entropy bound per sign.
For the rightmost interval when \(rm>N\), use
\[
  {\mathbb E} C_{i,m}(1)
  ={\mathbb E}D_i(1)-{\mathbb E}D_m(1)
  \le O(\sqrt N)+O(\sqrt N),\qquad i=\lfloor m/r\rfloor .
\]
Here (1) applies at \(i\) since \(r^{-2}>\theta\) and \(i/N\le1/r\).
Cell counting gives
\(D_m(1)\ge R_m-\big(-\chi N-\log W_m(q)\big)_+-O_{\rm mean}(1)\)
in the sense of a one-sided bound with bounded expected error.
Indeed the normalized cell mass within the word is at least
\(e^{-u}/(2+W_m(q)/\delta)\) except with probability \(e^{-u}\).
The displayed negative part has mean \(O(\sqrt N)\) by the maximal
bound on centered \(\phi\) sums. Summing the geometric series proves
(6), including bounded terminal depths by the elementary entropy bound.

## 3. A Brownian envelope for the whole posterior profile

For \(0<t<1\) put \(H(t)=\min(t/\theta,1)\).
On a compact interval \([b,c]\subset(0,1)\) define
\[
 V(b,c)=\lim_{\lvert\mathcal P\rvert\to0}
       \sum_{[l,r]\in\mathcal P}\big(M(l,H(l))-M(r,H(l))\big),
 \qquad c_v=v\sqrt{2/\pi}.                                    \tag{7}
\]
Take partitions fine enough that \(r<H(l)\). Refinement decreases
the sum because \(M(u,s)-M(w,s)\) for \(u<w\le s\) is nonincreasing
in \(s\). The limit is well defined in \(L^1\). Indeed the mean of
each sum is
\(c_v\sum(\sqrt{H(l)-l}-\sqrt{H(l)-r})\), converging by ordinary
Riemann integration. Comparing two partitions to their joined
refinement proves the Cauchy criterion. The resulting nonnegative
quantity is additive and extends by monotonicity to both endpoints,
with
\[
  {\mathbb E}V(b,c)=\frac{c_v}{2}\int_b^c\frac{dt}{\sqrt{H(t)-t}},
  \qquad {\mathbb E}V(0,1)=\frac{c_v}{\sqrt{1-\theta}} .
 \tag{8}
\]
Write \(U(a)=X(1)+V(a,1)\). Then \(U(a)\ge M(a,1)\), with equality
for \(a\ge\theta\), by comparison with the constant horizon one.

**Theorem.** For any choices of the prescribed charts and grids, the
joint laws of the normalized \(R\) path and \(D_{\lfloor aN\rfloor}/\sqrt N\)
at any fixed finite list of \(0\le a<1\) are tight. In every subsequential
limit, writing \(Y(a)\) for the density coordinates,
\[
 \begin{split}
     M(a,1)&\le Y(a)\le U(a),\\
     0&\le Y(b)-Y(c)\le V(b,c) \qquad (b<c).
 \end{split}                                                    \tag{9}
\]
First moments converge along the same subsequence. In particular,
if \(L(a)\) denotes the limiting normalized sampled log loss for
\(Z_{\lfloor aN\rfloor}\), then
\[
      \big(M(0,a)-U(a)\big)_+\le L(a)\le V(0,a).
 \tag{10}
\]

**Proof.** Tightness follows by (1), (6) and monotonicity in depth.
The lower bound in (9) follows from the universal cell count through
\(\tau_1\). For \(0<b<c<1\) split the cost according to any fixed fine
partition in (7). On \([l,r]\) use (5) at horizon \(s\) just below
\(H(l)\), so \(r<s\) and \(\theta s<l\). Apply (3) with the full
partial-sum path. For a precise limit argument, adjoin these finitely
many coarse costs to the converging variables. Their limits are fixed
continuous functions of the limiting path, so (5) gives an almost sure
inequality in the joint limit after sending \(u=\log N\) and dividing
by \(\sqrt N\). Use a countable choice of horizons approaching \(H(l)\)
and refining partitions. This gives the second line of (9). Taking
\(c>\max(b,\theta)\) and using (1) at \(c\) yields \(Y(b)\le U(b)\).
For \(b=0\) adjoin a countable sequence \(b_n\downarrow0\) by diagonal
extraction. By (6) and Fatou, \({\mathbb E}|Y(0)-Y(b_n)|\le K\sqrt{b_n}\),
so all inequalities extend.

For the moment claim, on a fixed compact interval in \((0,1)\) the cost
normalized by \(\sqrt N\) is bounded above by a finite sum of uniformly
integrable coarse costs plus a remainder tending to zero in \(L^1\),
by the exponential bound (5). Use (1) for \(D_c\) at any fixed
\(c>\theta\) and (6) to approximate \(D_0/\sqrt N\) in \(L^1\) by
\(D_{\lfloor b_n N\rfloor}/\sqrt N\). This proves uniform integrability
throughout. Subtraction gives (10).

## 4. Consequences without any preceding symbols

Write \(S_N(a)\) for optimal success and \(E_N(a)\) for conditional
entropy of \(Z_{\lfloor aN\rfloor}\) given the grid. Uniformly over
initial charts and grid translations, for each \(0<a<1\),
\[
 \begin{split}
   \limsup S_N(a)&\le \Pr\{M(0,a)\le U(a)\}<1,\\
   0<{\mathbb E}\big(M(0,a)-U(a)\big)_+
       &\le\liminf E_N(a)/\sqrt N\le\limsup E_N(a)/\sqrt N\\
       &\le c_v
       \begin{cases}
       \sqrt{a\theta/(1-\theta)},&a\le\theta,\\
       (1-\theta)^{-1/2}-\sqrt{1-a}, &a\ge\theta.
       \end{cases}
 \end{split}                                                    \tag{11}
\]
The lower bounds are strict because \(U(a)-X(a)\) is finite and
depends only on increments after \(a\), while \(M(0,a)-X(a)\) has
the independent law \(v\sqrt a\,|G|\) for a standard normal \(G\).
For success use the fact that correctly guessing an entry with
sampled log loss at least \(\eta\sqrt N\) has probability at most
\(e^{-\eta\sqrt N}\), and then (10) with \(\eta\downarrow0\).

For \(\theta\le a<1\), the first bound in (11) is exactly
\((2/\pi)\arccos\sqrt a\), and its entropy lower bound is
\(c_v(1-\sqrt{1-a})\). In the same range there is only **one**
unknown excess in the entire joint log-loss profile:
\[
  L(a)=M(0,1)-M(a,1)+J,\quad
  0\le J=Y(0)-M(0,1)\le U(0)-M(0,1).
 \tag{12}
\]
In particular the mesh entropy deficit
\(\chi N-H(\mathrm{grid})\), divided by \(\sqrt N\), lies
asymptotically between \(c_v\) and \(c_v/\sqrt{1-\theta}\).
The upper factor tends to \(2/\sqrt3\) at weak strength.
No claim of exact success from a vanishing **normalized** log loss
is implicit here. A bounded number of competing words would already
be invisible at this normalization.

**A power bound even at small fractions.** For constants \(c,\kappa>0\)
depending only on the fixed experiment and \(0<a\le\theta\),
\[
 \liminf_N\Pr\{C_{0,\lfloor aN\rfloor}>c\sqrt{aN}\}
                       \ \ge\ c\,a^\kappa .                   \tag{13}
\]
To prove it set \(1<r<\theta^{-1/2}\) and \(s_i=ar^i\). Extend the
Brownian motion just beyond time one. On each interval
\([s_i,s_{i+1}]\) with \(s_i<1\), require the increments of \(B\),
normalized by \(\sqrt{s_i}\) and parametrized linearly by \(u\in[0,1]\),
to stay within \(\eta\) of \(-u\). These independent tests have common
positive probability by Brownian full support. Choose
\((1+\sqrt r)\eta<1/2\). For \(t\in[H(a),1]\) in interval \(i\),
\(B(t)\) is below \(B(s_{i-1})\) by at least \(\sqrt{s_{i-1}}/2\),
and \(\theta t<s_{i-1}<t\). Thus \(U(a)=M(a,H(a))\).

Indeed \(s_{i-1}-\theta t\) is bounded below by a positive multiple of
\(a\). On fine partitions in (7), each newly added point of
\([H(l),H(r')]\) for a partition interval \([l,r']\subset[a,\theta]\)
has such a comparison point in \([r',H(l)]\), by the same strict
margins on both sides. Hence \(M(r',H(r'))=M(r',H(l))\) and the
sum telescopes. Above \(\theta\) the horizon is constant.
On this event \(U(a)\le X(a)+v\eta\sqrt a\), since all intervals
after the first are below the preceding starting point.
Independently require \(M(0,a)-X(a)>2v\sqrt a\), of fixed positive
probability. There are at most \(1+\log(1/a)/\log r\) increment
tests. The resulting power bound follows from (10) by the open-set
inequality.

## 5. No positive-measure Hölder inverse, even for the original forecast

For **every** prescribed chart, for every \(a>0\), almost surely
\[
     \limsup_{N\to\infty}
        \frac{-\log\Pr(Z_{\lfloor aN\rfloor}
                     \text{ has its sampled value}\mid\mathrm{grid})}
             {\sqrt N}=+\infty .                              \tag{14}
\]
Take integer \(N\). The same assertion holds for posterior fractions
inside the centered ball of radius \(\delta\). No existence of an
almost-sure inverse is assumed.

The proof below yields a sharper statement than (14), with a complete
functional limit set. For a direct consequence of (14), suppose some
positive-measure input piece has inverse Hölder exponent \(\alpha>0\)
in first-disagreement distance. Take a compact positive-measure
subpiece. For \(a<\alpha\chi\), all its points projecting into the
sampled ball agree in the first \(\lfloor aN\rfloor\) symbols eventually.
Differentiation of the projected submeasure with respect to the full
projected measure gives a positive limiting fraction at almost every
sample on the piece, contradicting (14). The argument also excludes
a Hölder restriction of the actual one-sign update on any positive
input piece for the empty chart. Restrict to one newest sign and
apply [January (C24)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).
If the updated forecast difference is at most a positive power of the
original difference times a fixed constant, the lower bound in (C24)
forces a Hölder inverse on that piece. These conclusions include
strengths for which the very existence of the measurable inverse or
update as a function of the scalar has not been established.

## 6. Exact functional law of the iterated logarithm

Let \(A_N=\sqrt{2N\log\log N}\) and \(j_N(a)=\min(\lfloor aN\rfloor,\tau_1)\).
Stop a word when it reaches the target resolution, so
\(C_{0,j_N(a)}\) remains the log loss of the sampled stopped word.
At \(a=1\) this definition caps the nominal word at the actual stopping
depth. The cap matters at the endpoint. Use linear interpolation in \(a\).

**Theorem.** Almost surely the profiles
\[
         a\longmapsto \frac{C_{0,j_N(a)}}{vA_N},
                        \qquad 0\le a\le1,
\]
are relatively compact in uniform norm and their limit set is exactly
\[
 \boxed{\ \{g:g(0)=0,\ g\text{ absolutely continuous},\
                  g'\ge0\ \text{a.e.},\ \int_0^1(g')^2\le1\}\ }.     \tag{15}
\]

The normalized log density \(D_0/(vA_N)\) has limit set \([0,1]\).
All of these statements hold even for any deterministic sequence
of initial charts and grid translations. They hold also for centered
balls in place of sampled cells. In particular for each \(0<a<1\),
\[
        \limsup_N C_{0,\lfloor aN\rfloor}/A_N=v\sqrt a ,
        \qquad \liminf_N C_{0,\lfloor aN\rfloor}/A_N=0.            \tag{16}
\]
This implies (14) by monotonicity, including for \(a\ge1\).

**A Brownian realization.** By [January (C17)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md)
the \(R_j\) are at bounded distance from a forward martingale with bounded
stationary ergodic differences of variance \(v^2\). Its next increment,
given the entire sign past, has two possible values since the new sign
is binary. Embed the martingale into Brownian motion \(W\) by successive
first exits from the intervals between these two values, starting each
Brownian increment at zero. Choose the next sign according to the exit
endpoint, with the prescribed conditional law by the stopped mean.
When both values vanish, use a fresh independent sign with the required
conditional probabilities and zero elapsed time. Starting with the
stationary past and using the strong Markov property reproduces the
original process. Conditional mean elapsed time is the conditional second
moment of the increment by the stopped square martingale. Elapsed times
have uniformly bounded second moments by domination by the exit time
from a fixed bounded interval. Thus the successive embedding times
\(T_n\) satisfy \(T_n/n\to v^2\) almost surely by ergodicity and the
martingale strong law (sum the centered time increments divided by
their indices in \(L^2\), then apply Kronecker's lemma).

[Strassen's functional law](https://doi.org/10.1007/BF00534910)
for Brownian motion gives relative compactness and all absolutely
continuous limit paths \(f\) starting at zero with \(\int(f')^2\le1\)
for \(W(v^2Nt)/(vA_N)\) on \([0,1]\). Use it on \([0,2]\) as well,
by scaling. Uniform equicontinuity and
\(\max_{j\le2N}|T_j-v^2j|=o(N)\) transfer the conclusion to the
interpolated \(R_{\lfloor Nt\rfloor}/(vA_N)\). In particular almost
surely \(\max_{l\le n}|R_l|=O(A_n)\).

**Removing the two ends.** All estimates (1) at fixed rational
horizons and starting fractions, and (5) there with logarithmic
errors, hold eventually almost surely by summability. The same is true
of the cell lower estimate back to depth zero. The stopping depths
satisfy \(\tau_s/N\to s\) simultaneously by distortion and the ergodic
theorem. In the initial segment the following pathwise counterpart of
(6) holds:
\[
   \lim_{\eta\downarrow0}\limsup_N
                 C_{0,\lfloor\eta N\rfloor}/A_N=0.               \tag{17}
\]
Indeed fix the geometric ratio \(r\) of §2, put \(m=\lfloor\eta N\rfloor\)
for fixed small rational \(\eta<1/r\), and split at
\(\lfloor mr^{-l}\rfloor\) until the remaining length is at most
\(N^{1/4}\). At a right endpoint \(n=\lfloor mr^{-l}\rfloor>N^{1/4}\)
use coarse horizon \(rn\) and (1) with a fixed strict margin, followed
by (5). Probability bounds \(O(n^{-12})\) and \(O(N^{-3})\) suffice
even after summing over the \(O(\log N)\) intervals and all \(N\).
The coarse stopping depths eventually lie between \(n\) and \(2rn\)
uniformly over these intervals by the ergodic theorem and distortion.

Hence each interval costs \(O(A_n+\log N)\) almost surely, with the
leading constant independent of \(\eta\). The last short word costs
\(O(N^{1/4}+\log N)\) by counting posterior entries and summability.
Geometric summation yields an upper bound \(O(\sqrt\eta)\) in (17),
then monotonicity removes the rational restriction. At the other
end, for fixed \(c>\theta\), (1) bounds the additional cost from
\(\lfloor cN\rfloor\) up to \(\tau_1\) by the oscillation of \(R\)
on that segment plus \(O(\log N)\). Equicontinuity gives the analogue
of (17) at one as \(c\uparrow1\), with the cap in force.

**Interior comparison.** Take any subsequence on which the normalized
\(R\) path converges to \(f\). For \(0<b<c<1\) rational with
\(c<s\le1,\ b>\theta s\) for some rational \(s\), (1) and (5) give
\[
   \limsup_N \frac{C_{\lfloor bN\rfloor,\lfloor cN\rfloor}}{v A_N}
   \le \max_{[b,s]} f-\max_{[c,s]}f
   \le \int_b^c(-f')_+ .
 \tag{18}
\]
The second bound uses the drop from a maximum in \([b,c]\) to \(f(c)\)
if that drop contributes. Split any compact interior interval into
finitely many such intervals. The same bound follows by addition
and then at both ends by (17) and its terminal version.
For completeness, along a further subsequence the normalized monotone
costs converge at the rational points by boundedness. Their limiting
increments are bounded by the integral in (18), so the limit extends
continuously and convergence is uniform by monotonicity. Thus this
limit \(g\) is absolutely continuous with \(0\le g'\le(-f')_+\) almost
everywhere. This proves compactness and the upper inclusion in (15).

At the capped endpoint (1) and equicontinuity yield
\(D_{j_N(1)}/(vA_N)\to f(1)\) along this subsequence. Hence the
associated normalized log density limit \(y\) satisfies
\[
          \max_{[0,1]}f\le y=f(1)+g(1)
                    \le\int_0^1(f')_+\le1 .                    \tag{19}
\]
Here the first inequality is the universal cell lower bound.
For any proposed \(g\) in (15), take the Strassen path \(f=-g\).
The right side of (19) vanishes. Equality of the total increment
together with the pointwise derivative bound forces the limiting
cost profile to be precisely this \(g\). This proves the reverse
inclusion. For a desired density limit \(y\in[0,1]\) take \(f(t)=yt\).
Equation (19) forces that limit. For (16) maximize \(g(a)\) by
\(g(t)=\min(t,a)/\sqrt a\), using Cauchy–Schwarz.

To replace cells by balls, in each word of each depth at most \(N\),
the conditional probability that the sampled cell has mass less than
\(N^{-4}\) times the total mass of its neighboring cells including
itself is \(O(N^{-4})\). This follows by summing over the cells.
Sum over depths and \(N\) to compare both numerator and denominator
almost surely up to \(O(\log N)\) in logarithms. This finishes the proof.

## 7. A stronger small-fraction bound by backward records

The following replaces the unspecified exponent in (13) by an
explicit number less than one and gives a pathwise obstruction
well below a linear request. Define \(\alpha(\theta)>0\) by
\[
   \int_0^{1-\theta} \big((1-x)^{-\alpha(\theta)}-1\big)x^{-3/2}\,dx
                          =2/\sqrt{1-\theta}.                  \tag{20}
\]
There is a unique solution by monotonicity and continuity.

**Record theorem.** For any \(\beta>\alpha(\theta)\), there are constants
\(c,a_0>0\) such that for every sufficiently large integer \(N\) and
\((\log N)^5\le k\le a_0 N\),
\[
       \Pr\{ C_{0,k}>c\sqrt k\}\ge c(k/N)^\beta .                \tag{21}
\]
The constants are uniform in charts and grid translations. If
\(p>0\) and \(p\alpha(\theta)<1\), then for each \(d>0\), almost surely
\[
   k_N=\lfloor dN/(\log N)^p\rfloor
       \quad\Longrightarrow\quad
        C_{0,k_N}>c\sqrt{k_N}\quad\text{infinitely often}.       \tag{22}
\]
In particular this includes \(p=11/10\) throughout a sufficiently
weak window. Indeed \(\theta\to1/4\), and for \(c_0=187/250<1-\theta\)
the left side of (20) with upper limit \(c_0\) and exponent \(907/1000\)
already exceeds \(2/\sqrt{c_0}\). After multiplying by \(\sqrt{c_0}/2\),
the first 15 terms of its binomial series give
\(\sum_{j=1}^{15}(907/1000)_j c_0^j/(j!(2j-1))>1.002\),
where \((u)_j\) is the rising factorial.

### 7.1. The Brownian calculation

Choose \(1<h_0<h_1<h_2<1/\theta\) and \(0<\gamma<\beta\) so that
with \(c_0=1-1/h_0\)
\[
 \int_0^{c_0}((1-x)^{-\gamma}-1)x^{-3/2}\,dx>2/\sqrt{c_0}.
\]
This is possible by (20). For a standard Brownian motion \(B\) read
records backwards from time 1, calling \(t\) a record if
\(B(t)=\max_{[t,1]} B\). For \(0<q<1/2\), with probability at least
\(c_*q^\gamma\) there is a decreasing chain of records starting at
1 and continuing below \(q/(2h_1)\), each new time at least
\(1/h_0\) times the preceding one. Constants are independent of \(q\).

To prove this, the process \(B(1-u)-B(1)\) in backward elapsed time
\(u\) is Brownian. Extend it beyond one. Record at successive first
passages to the levels \(j\ell\) for a positive step \(\ell\).
The waiting times are independent by the strong Markov property,
with density
\(\ell(2\pi)^{-1/2} y^{-3/2}\exp(-\ell^2/(2y))\) by reflection.
If the remaining time is \(t\), kill on a wait \(y\ge c_0 t\).
Otherwise move to \(t-y\). Stop on reaching \(t\le b=q/(2h_1)\).
For small enough \(\ell\) depending on \(b\), the function \(t^{-\gamma}\),
valued zero on killing, is a submartingale up to stopping. Indeed the
expected relative increment divided by \(\ell/\sqrt{2\pi t}\) is
\[
 \int_0^{c_0}((1-x)^{-\gamma}-1)x^{-3/2}e^{-\ell^2/(2tx)}\,dx
             -\int_{c_0}^\infty x^{-3/2}e^{-\ell^2/(2tx)}\,dx .
\]

It converges uniformly for \(b\le t\le1\) to a positive number by
domination. The stopped values are bounded above by
\(((1-c_0)b)^{-\gamma}\), and the positive independent waits have
divergent sum almost surely. Optional sampling gives success probability
at least \(((1-c_0)b)^\gamma\). Each passage is a backward record
and the accepted waits have the desired relative bound.

### 7.2. Restarting at actual symbolic records

For deterministic \(n\), read \(R_i\) backwards from \(n\). Stop at
the first integer \(i\le q n\) which is a record, meaning
\(R_i=\max_{i\le j\le n} R_j\). At size \(n\) the trial is successful
if this stop occurs by depth \(i\ge q n/h_1\) and each successive
record down to that stop has depth at least \(1/h_1\) times the
preceding record depth. The stop and success can be recognized at
the current depth using differences \(R_j-R_i\), which are known
from signs at indices \(i,i+1,\ldots\). Conditional on all signs
from \(n\) onward, for all sufficiently large \(n\) the success
probability is at least \(c_{**}q^\gamma\), with \(c_{**}>0\)
independent of \(q\) and the threshold for \(n\) allowed to depend on \(q\).

Here are details of the transfer. Choose \(h'\in(h_0,h_1)\) and
a finite geometric mesh of times \(t\) in \([q/h_1,1/h']\) containing
both ends, with successive ratios strictly below \(h_1/h'\).
For each of these times, on the Brownian chain event the maximum
on \([t,1]\) is attained in \([t,h_0t]\). Indeed use the last chain
point at least \(t\). By almost-sure uniqueness at the finitely many
specified times, the maximum on \([t,h't]\) strictly exceeds that
on \([h't,1]\). These finite strict tests contain the Brownian chain
event up to a null set and are stable under uniform perturbation
and rounding of the times.

For the discrete tests use ceilings at the lower endpoints and floors
at the upper endpoints of \([tn,h'tn]\), comparing to all later
indices through \(n\). Each successful test provides a record within
that interval. The first mesh point gives a record in
\([qn/h_1,qn]\). If successive records \(i>j\ge qn/h_1\) had
\(i>h_1j\), the first mesh point strictly above \(j/n\) would have
\(h't<i/n\), supplying an intervening record.

Conditional on any fixed tail from \(n\) onward, the law of the
preceding \(n\) signs dominates a fixed multiple of its unconditional
law by the Gibbs property. Replacing the continuation by any other
tail changes every \(R_i,\ i\le n\), by \(O(1)\) by summable Hölder
variations. Apply the functional central limit theorem to the finitely
many strict tests with small positive margins in Brownian units.
The margins may depend on \(q\) and can be chosen to retain at least
half the Brownian probability bound. This proves the claimed conditional
estimate, also at random backward stopping indices by splitting over
their integer values.

Fix \(q\) so small that \(c_{**}q^\gamma\ge q^\beta\). Start at
\(H_N=\lceil2N\rceil\), and repeatedly restart at the stopping record
until its depth \(m\) is at most \(k\). On successful trials the
number needed is at most \(\lceil\log(H_N/k)/\log(1/q)\rceil\).
A record at a restart is maximal over the whole already exposed
suffix through \(H_N\), so the record chains concatenate. Thus with
conditional probability at least \(c(k/N)^\beta\), given all signs
from \(H_N\) onward, we have
\[
 qk/h_1\le m\le k,\qquad R_m=\max_{m\le j\le H_N}R_j,\qquad
  \max_{i\le l\le H_N}R_l=\max_{i\le l\le\min(h_1 i,H_N)}R_l
          \quad(m\le i\le H_N).
 \tag{23}
\]

For the last assertion, take the smallest chain point at least \(i\).
Requiring also \(R_{\lfloor m/2\rfloor}-R_m>c'\sqrt m\) costs a
fixed factor by the same conditional comparison and scalar central
limit theorem on the next block of unexposed signs. Denote the event
of successful trials and this final drop by \(E_N\). It uses only
signs from \(\lfloor qk/(2h_1)\rfloor\) onward.

### 7.3. Why the losses telescope on this event

Take \(1<r<h_2/h_1\). Starting at \(i=m\), advance to
\(j=\lfloor ri\rfloor\) as long as \(i<N/h_2\). Compare this segment's
posterior to the one at horizon \(h_2 i\) via (5). Since
\(\theta h_2<1\), (1) applies from \(i\) onward in the coarse grid.
The coarse width stopping depth lies between \(h_1j\) and \(H_N\)
with overwhelming probability because \(h_1 r<h_2\). Hence (23)
makes the two coarse maxima equal to their respective full maxima
through \(H_N\). We obtain
\[
 C_{i,j}(1)\le
       \max_{i\le l\le H_N}R_l-\max_{j\le l\le H_N}R_l+O(\log N).
\]
At the first index \(i\ge N/h_2\), which is at most \(rN/h_2\)
when \(a_0<1/h_2\), the same reasoning at the original resolution
gives \(D_i(1)\le\max_{i\le l\le H_N}R_l+O(\log N)\).
These estimates hold simultaneously for all possible deterministic
indices, outside probability \(O_A(N^{-A})\) for arbitrary \(A\).

Indeed all starting indices exceed a fixed multiple of \((\log N)^5\),
so the exponential width and second-width exceptions are negligible.
In the Markov, counting and likelihood bounds of (1) and (5) use
polynomials in \(N\) itself, even at the coarser scales, and sum
over \(O(N)\) starting indices. This also covers the universal lower
cell estimate through \(\lfloor m/2\rfloor\).

The \(O(\log N)\) segments now telescope to give
\[
 D_m(1)\le R_m+O((\log N)^2),\qquad
 D_0(1)\ge R_{\lfloor m/2\rfloor}-O(\log N).
\]
The imposed drop gives (21) since \(\sqrt m\gg(\log N)^2\). No
conditioning of the stationary sibling bound on a rare record event
is used.

For (22) shrink \(\beta\) toward \(\alpha(\theta)\) so \(p\beta<1\).
Take \(N_j=\lfloor\exp(Cj\log j)\rfloor\) with \(C>p\).
The starting index of the signs needed for \(E_{N_{j+1}}\) eventually
exceeds \(H_{N_j}\). Hence the conditional lower bound for \(E_{N_j}\)
given that future is at least a fixed multiple of
\((j\log j)^{-p\beta}\). Iterating conditional expectation gives a
product upper bound for the probability that none of a finite run
occurs. This product tends to zero for every starting point by
divergence of the sum. The polynomial cell exceptions are summable,
proving (22).

The same conclusion holds for meshes \(2^{-j}\) by using
\(N=j\log 2/\chi\) and rounding the chosen sparse horizons to these
values. Centered balls obey the result by the neighboring-cell estimate
in §6. By differentiation as in §5, no positive-measure piece can then
have the property that distances at most \(2^{-j}\) force
\(\lfloor d j/(\log j)^p\rfloor\) common symbols eventually, for any
\(d>0\) and \(p\alpha(\theta)<1\). The one-sign update at the empty
chart has the analogous obstruction with error
\(\exp(-d j/(\log j)^p)\) by (C24). The stronger generic threshold
\(p=2\) in January is not asserted at every strength.

## 8. Why the stationary estimate alone cannot prove the exact curve

There is a finite modification of the chart recursion preserving the
stationary sibling estimate, the original input process, all infinite
charts, the width exponents, bounded distortion comparisons and the
second-width comparison D3. In this example the empty chart even has
the exact January density and entropy asymptotics, but has no measurable
inverse and has strictly smaller optimal success than the arcsine
prediction at **every** fraction in \((0,1)\). This is an abstract
chart example. It changes the finite forecast maps and is not a
counterexample for the original cosine forecast.

Choose a large integer \(d\) and \(1/2<b<0.55\) with \(2b-1=b^d\)
by the intermediate value theorem. Use the affine child maps
\(L_-(x)=bx,\ L_+(x)=1-b+bx\) for the first \(d\) levels. From each
depth-\(d\) word restart in the same typical infinite chart \(p_*\).
In reversed history notation keep all infinite charts, and for a
finite history \(p\) with \(|p|\ge d\) take the old chart with
history \(p|_{|p|-d}\) followed by \(p_*\). At the remaining finite
histories define charts by the recursion
\(\widetilde T_p(iz)=L_i(\widetilde T_{ip}(z))\).
This gives the exact restriction identity and uniform exponential
forgetting, since at most \(d\) terminal symbols in a history are
replaced. The width comparisons change only by bounded factors, as
there are at most \(d\) artificial steps. To see D3, compare to the
old chart \(p_*\) before these steps. Inside a common artificial
word of length \(l\le d\) completing them, the two residual chart
differences bound each other up to constants plus the residual second
width by D3. Multiplying by the respective initial widths preserves
such a comparison with the full second width since \(l\le d\).
Splits at or before this bounded depth are harmless because that second
width is bounded below. This proves D3 for the modified family.

For \(u=+-^{d-1}\) and \(w=-+^{d-1}\) the affine compositions coincide:
both map \([0,1]\) increasingly onto \([1-b,b]\). The two subprobability
laws \(\nu_u,\nu_w\) of the tails with those respective initial words
are each comparable to \(\nu\), with constants depending on \(d\).
Their common part has positive mass \(\rho=\|\nu_u\wedge\nu_w\|\).
The coinciding maps therefore exclude exact inversion.

Fix grids with mesh \(e^{-\chi N}\), integer \(N\). Choose \(p_*\)
in the full-measure set from §1 for the finitely many induced grid
sequences under the depth-\(d\) affine maps. The stationary estimates
and limits hold there under any tail law uniformly comparable to \(\nu\).
Indeed such a change multiplies mass estimates by bounded factors,
preserves the polynomial failure bounds and preserves the Brownian
limit by localization. The new mesh differs by the fixed factor
\(b^{-d}\) and requested depth by \(d\), which affect no limit at
fractions strictly between zero and one. Thus given the initial word,
the density and entropy limits are precisely the January limits.
The unconditional log cell mass differs from the joint cell-word log
mass by a nonnegative term of expectation at most \(d\log 2\), the
conditional entropy of the initial word. The prefix conditional entropy
changes by at most the same amount. This proves the unconditioned
density and entropy assertions.

For success, grant the decoder the depth-\(d\) word except for merging
\(u,w\) into a single label. For this label its success contribution
is bounded by optimal tail success under the finite measure
\(\nu_u\vee\nu_w\). Indeed in each cell the guessed tail prefix mass
under either chosen initial word is bounded by its mass under this
maximum measure. Normalize that measure, again comparable to \(\nu\),
and apply (4) from zero. Adding the ordinary contributions of the
other labels gives
\[
        \limsup_N S_N(a)\le
           (1-\rho)\frac2\pi\arccos\sqrt a,\qquad 0<a<1 .
\]
A positive solution for the original prescribed chart will therefore
need additional control of its particular early branches.

## 9. Exact moderate deviation laws in every chart

There is also an exact exponential-scale law between the typical
fluctuations and a linear loss. Let \(u_N\to\infty\), \(u_N=o(\sqrt N)\),
and \(b_N=u_N\sqrt N\). For any deterministic sequence of initial
charts and grid translations, the interpolated stopped log-loss
profiles
\[
       G_N(a)= C_{0,j_N(a)}/b_N,\qquad 0\le a\le1,
\]
obey a large deviation principle in uniform norm with speed \(u_N^2\)
and good rate function
\[
 I(g)=
 \begin{cases}
 (2v^2)^{-1}\int_0^1 (g')^2,& g(0)=0,\ g\text{ absolutely continuous
 and nondecreasing},\\
 +\infty,&\text{otherwise}.
 \end{cases}                                                   \tag{24}
\]
In particular for each \(0<a<1\), \(x>0\),
\[
 \begin{split}
  \lim_N u_N^{-2}\log\Pr\{C_{0,\lfloor aN\rfloor}\ge xb_N\}
                                     &=-x^2/(2v^2 a),\\
  \lim_N u_N^{-2}\log\Pr\{D_0\ge xb_N\}&=-x^2/(2v^2).
 \end{split}                                                   \tag{25}
\]
The same statements hold for centered balls. Here as in (15) the
profile includes stopping at the actual resolution, which is immaterial
for a fixed interior fraction.

### 9.1. The input path

On \([0,2]\) the interpolated path \(F_N(t)=R_{\lfloor Nt\rfloor}/b_N\)
obeys the path principle with speed \(u_N^2\) and rate
\[
        J(f)=(2v^2)^{-1}\int_0^2(f')^2
\]
for absolutely continuous \(f\) starting at zero and \(+\infty\)
otherwise. Here are details to specify all probabilistic inputs.

For any fixed partition of \([0,2]\), the logarithm of the moment
generating function of \(u_N^2\) times the increment vector, tested
at fixed coefficients \(t_i\) and divided by \(u_N^2\), tends to
\((v^2/2)\sum_i l_i t_i^2\) with \(l_i\) the interval lengths.
Indeed quasi-Bernoulli comparison across finitely many blocks and
bounded variation of the sums cost \(O(1)\) in the logarithm.
The Gibbs partition estimate gives each block the logarithm
\[
     (Nl_i+O(1))P(\psi+t_i u_N(\psi-\phi)/\sqrt N)+O(1).
\]
The pressure has zero constant and linear terms and quadratic
coefficient \(v^2/2\) in the scalar tilt. The estimates are uniform
near zero by the analytic transfer operator and its spectral gap.
The resulting finite-dimensional rate is
\(\sum_i x_i^2/(2v^2 l_i)\). For the upper bound apply the exponential
inequality at \(t_i=x_i/(v^2 l_i)\) in small boxes, using a finite
cover and exponential marginal tails. For the lower bound tilt by
these same coefficients. The vector then concentrates exponentially
in each fixed neighborhood of \(x\), by testing the shifted quadratic
limit in the positive and negative coordinate directions. Undo the
tilt in that neighborhood.

The forward bounded martingale approximation of §6 gives, for constants
\(c,C>0\),
\[
 \Pr\{\max_{0\le j\le n}|R_{m+j}-R_m|>y+C\}\le
                       2\exp(-cy^2/n) .                        \tag{26}
\]
Use the exponential supermartingale for bounded centered increments
and its maximal inequality in each direction. On dyadic intervals of
length \(2^{-l}\) through \(l\le\log_2 N\), require the oscillations
of \(F_N\) to be at most \(K2^{-l/4}\). The total failure probability
is bounded by \(\sum_l C2^l\exp(-cK^2 u_N^2 2^{l/2})\) for large
\(N\). Smaller intervals are covered by interpolation and bounded
increments with a fixed enlargement of constants.

These tests give compact sets with arbitrarily large exponential
cost of escape. On any compact set the finite-dimensional upper
bounds pass to the path upper bound by dyadic refinement and
compactness. Indeed the increasing discrete energies have supremum
\(J\), by averaging the derivative on dyadic intervals, or extracting
a weakly convergent sequence of bounded \(L^2\) derivatives of linear
interpolants if the energies are bounded. For the lower bound near
a finite-energy path take a compact equicontinuous set with escape
cost exceeding that energy. On it a sufficiently close finite mesh
approximation forces uniform closeness. The finite-dimensional lower
bound survives subtraction of the escaping probability. This proves
the asserted input principle.

### 9.2. Exponentially reliable comparisons

For each \(K>0\) we may impose events whose combined failure probability
has \(\limsup u_N^{-2}\log\Pr\le-K\), so that on **every** sequence
of samples in the events the following statements hold.

* The paths \(F_N\) lie in a common compact set.
* Whenever \(F_N\to f\) with \(J(f)<\infty\) along a subsequence,
  the \(G_N\) have uniformly
  converging further subsequences. Each resulting limit \(g\) and
  simultaneous limit \(y\) of \(D_0/b_N\) satisfy
  \[
   0\le g(t)-g(s)\le\int_s^t(-f')_+,\qquad
   \max_{[0,1]}f\le y=f(1)+g(1)\le\int_0^1(f')_+                \tag{27}
  \]
  for \(0\le s\le t\le1\).

For interior comparisons, use (1) and (5) with logarithmic errors
\(O_K(\log N+u_N^2)=o(b_N)\). In (1) take the Markov and counting
thresholds exponential in this error. For each fixed set of strict
margins the width exceptions have probability exponentially small in
\(N\), and the stopping depths divided by \(N\) approach their nominal
fractions outside events of arbitrarily large cost at speed \(u_N^2\).

This uses the width deviation bound at every fixed tolerance. Include
the universal cell lower estimate. Thus (18) transfers to \(b_N\)
scaling for fixed interior intervals. The argument after (17) controls
the terminal end by equicontinuity.

At the initial end, for each fixed small \(\varepsilon>0\) we claim
\[
 \lim_{\eta\downarrow0}\limsup_N
  u_N^{-2}\log\Pr\{C_{0,\lfloor\eta N\rfloor}>\varepsilon b_N\}
                                                           =-\infty .
 \tag{28}
\]
Use the geometric decomposition of (17) down to an initial word of
length at most \(\varepsilon b_N/10\). Its cost exceeds
\(\varepsilon b_N/4\) with probability at most
\(2^{\varepsilon b_N/10}\exp(-\varepsilon b_N/4)\), negligible at
the specified speed. Comparisons on all preceding scales with
right endpoint \(n>\varepsilon b_N/10\) have exponentially negligible
width exceptions since \(b_N/u_N^2\to\infty\). For any fixed \(K\)
take the same error \(O_K(\log N+u_N^2)\) per scale, with failure
cost exceeding \(K\) after summing. There are
\(O_\varepsilon(1+\log(\sqrt N/u_N))\) scales, so their total error
is \(o(b_N)\). The costs left are bounded by twice the maxima of
\(|R_l|\) up to \(2rn\) on these scales. For the \(i\)-th scale
starting from the right, allocate this maximum a threshold
\(c_r\varepsilon b_N r^{-i/4}\), choosing \(c_r\) so that twice
their sum is below \(\varepsilon b_N/2\). By (26) the additional
failure probability is bounded by
\[
      \sum_{i\ge0}2\exp(-c\varepsilon^2 u_N^2 r^{i/2}/\eta).
\]
Sending \(\eta\) down and taking \(K\) arbitrarily large proves (28).

To impose these conditions simultaneously, take finite lists increasing
to all rational interior tests, width tolerances decreasing to zero,
and selected initial bounds (28) with \(\varepsilon\downarrow0\)
and \(\eta\) chosen so their costs exceed \(2K+2\). For each finite
list the combined failure cost eventually exceeds \(K\). Increase the
list size to infinity sufficiently slowly. On such events, whenever
\(F_N\to f\) with \(J(f)<\infty\), the compactness and comparison
proof of (18)–(19) applies verbatim to yield (27).

### 9.3. Passing through a possibly nonunique profile

For a closed set of profiles \(\mathcal C\), take
\(0<L<\inf_{g\in\mathcal C}I(g)\) and choose \(K>L\). On the preceding
good events, eventual membership \(G_N\in\mathcal C\) forces
\(F_N\) to stay a fixed positive distance from the compact sublevel
\(\{J\le L\}\). Otherwise a convergent subsequence to that sublevel
and (27) give \(g\in\mathcal C\) with \(I(g)\le J(f)\le L\).
The input upper bound away from the sublevel proves the closed-set
upper bound on letting \(L\) increase. If the infimum is zero the
upper bound is automatic.

Conversely for any finite-rate \(g\) take \(f=-g\) on \([0,1]\)
and constant thereafter, so \(J(f)=I(g)\). Equation (27) forces
this precise \(g\) as in §6. Hence on good events a sufficiently
small fixed neighborhood of \(f\) eventually forces \(G_N\) into
any prescribed open neighborhood of \(g\), by sequential compactness.
Use \(K>J(f)\) and the input lower bound there. This proves (24).
The rate has compact sublevels by Cauchy–Schwarz and weak compactness
of the derivatives. For density alone (27) bounds the cost of a
nonnegative target \(y\) from below by \(y^2/(2v^2)\), attained
and forced by \(f(t)=yt\) up to time one and constant thereafter.
Negative limits are impossible on bounded-energy sublevels.

For (25) the least energy reaching \(g(a)=x>0\) is attained by
\(g(t)=x\min(t,a)/a\). The same infimum holds with a strict exceedance
by approximation from above. Interpolation and the cap at a fixed
interior fraction have no effect, by monotonicity at neighboring
fractions and the exponentially small width exception.
For balls use the neighboring-cell comparison of §6 with an
\(\exp(\varepsilon b_N)\) threshold. Even after summing over depths
the costs of discrepancies beyond \(\varepsilon\) on the normalized
scale are arbitrarily large at speed \(u_N^2\).

The upper comparison and the attaining input path do different jobs.
They give the exact rate even though a generic Brownian input path
at the central limit scale need not have its entire prescribed-chart
posterior profile determined by the comparisons in (9).
