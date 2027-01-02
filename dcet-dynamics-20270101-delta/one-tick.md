# Sharp single-time placement with decaying marks and random holding

For a generating finite trigonometric readout of a \(d\)-torus at
one positive heat time, the exact placement law with all hidden
letter probabilities converging to constants at rate
\(O(e^{-c|x|^\beta})\) is
\[
                       n\ge d,\qquad 0<\beta\le 2n/d .
\]
Sections 8–11 prove both directions. Section 12 proves the same
law under the weaker requirement that the expected one-step
change of just one nonconstant measured combination decays at
this rate. The lower bound on the
ordered amplitudes in Section 10 holds on every closed connected
manifold with cyclic observations. This classification concerns
decaying marks. It leaves unrestricted directed placement below
\(d\) open.

At **one** positive heat time, no exact hidden realization can
generate the observed correlations by following a low-complexity
route and supplying its missing entropy through independent holding
and emission noise. The result admits arbitrary stationary tails,
arbitrary countable site likelihoods and a holding parameter that
varies with the site. It requires neither a spectral expansion of
the transition table nor a deterministic hidden coloring.

## 1. Scope of the earlier spectral arguments

I checked the interface of [SR](sumrank.md) and
[PH](horizontal.md). Both use the mixed-time span hypothesis
and concentration \(\log N_\pi(e^{-u})=o(u)\). In particular:

* The gauge lower bound (SR3) is independent of the realization.
  In its determinant proof, replacing all columns of the chosen
  principal minor at once removes the factorial, as in
  [Z2](excursion.md). The upper estimate (SR5) does use
  concentration. Without it a fixed finite preparation still
  costs its support size and the omitted tail still costs
  \(C^k\pi(F^c)\), with no subexponential guarantee on the former.
* In SR the exact one-step realization of a spectral multiplier
  is on the finite intermediate energy set. That set is finite
  by the earlier propagated-space estimate, also requiring
  concentration. In PH the same interpolation can be repeated
  because the endpoints stay inside a fixed window. The
  interpolation coefficients may depend on the window. This
  presents no problem for (PH5) since the repetition limit is
  taken at a fixed window before shrinking the continuum packet
  parameter.
* The trace in (PH4) uses the matrix adjoint with the numerical
  indices exchanged. Thus it represents the scalar expectation of
  \((TT^*)^r\). In (PH10) the first mismatch of zero-sum words
  separates adjacent frequency windows; no separation of all
  partial sums is assumed. Both are legitimate uses of the
  finite-list interpolation. Neither supplies single-time
  interpolation at bounded jump cost. At a single time the
  degree of a polynomial in the step counts toward the jump
  bound.

These checks do not yield unrestricted heavy-tail versions of
SR or PH. [Z and Z′](excursion.md) give separate geodesic tests
under spatial conditions on a mixed family. The following
one-time argument uses probability laws of repeated observations
instead of spectral interpolation.

## 2. A one-time theorem

Use a stationary countable realization at one fixed positive heat
time \(t\) on a closed connected Riemannian manifold. Assume at
least one real measured mark is nonconstant on the continuum and
bounded on the hidden model. Subtract the common mean and scale
both versions by the same positive constant, obtaining a centered
function \(f\) on the continuum and \(g\) on the sites with absolute
values at most one. At every tick read an independent sign with
this conditional mean. All its words agree by multilinearity.
Let \(K=e^{-tL}\), and put
\[
      \sigma^2=1+2\sum_{j\ge1}\langle f,K^j f\rangle_\mu>1 .
      \tag{O1}
\]
The sum converges by the centered gap, and its first term after
one is strictly positive by injectivity and positivity of the heat
operator.

Split the given hidden transition as
\[
           P=H+(I-H)B,\qquad H(x,x)=h_x,\quad
                 0\le h_x\le P(x,x),\qquad h_x\le1/2 .
                 \tag{O2}
\]
Any such choice works. For example take \(h_x=\min(1/2,P(x,x))\).
Let \(Z_i\) follow \(B\), starting at the stationary probability
\(\pi\) of \(P\). Conditional on this path choose independent
geometric lengths \(G_i\) on the positive integers with success
probabilities \(1-h_{Z_i}\), and put
\[
              r_x=(1-h_x)^{-1},\qquad m_x=r_x g(x).
\]
Repeating \(Z_i\) for \(G_i\) consecutive ticks and then passing
to \(Z_{i+1}\) gives precisely the \(P\)-walk. A transition in
\(B\) can still have equal endpoints.

**Theorem O.** There are \(\delta,c,C>0\) depending only on the
fixed sign experiment on the continuum such that for all \(N\)
and every prescribed sequence \((r_i',m_i')_{0\le i<N}\),
\[
   \Pr_\pi^B\left\{
       \max_{0\le i<N}\max(|r_{Z_i}-r_i'|,\ |m_{Z_i}-m_i'|)
                     \le\delta\right\}\ \le C e^{-cN}.
                     \tag{O3}
\]
The same estimate, with a factor two, holds at the stationary
start for \(B\) proportional to \(\pi(I-H)\). In particular,
uniform holding gives an exponential bound for the **mark
sequence alone**, at fixed positive resolution. No lower bound
on the mass of a site or upper bound on the number of sites is
used. Nor is a minimum dimension deficit required.

The estimates also work with \(r_x\le R<\infty\) in place of
\(r_x\le2\) if
\[
      v_*:=\sup_x\{1+(r_x-2)g(x)^2\}<\sigma^2 ,
      \tag{O4}
\]
with constants depending also on \(R\) and the strict gap. In
the proof one may replace \(v_*\) by \(\max(1,v_*)\). The value
two in (O2) is the largest mean duration that keeps the comparison
variance at most one for every sign mean. No claim of optimality
for all possible tests beyond (O4) is made.

## 3. Two variance estimates

For a fixed path of \(Z_i\), let \(S_i\) be the sum of all signs
in run \(i\). The pairs \((G_i,S_i)\) are independent over \(i\).
Conditioning on the length gives
\[
 \begin{aligned}
      \mathbb E S_i&=m_{Z_i},\\
      \operatorname{Var} S_i
       &= r_{Z_i}(1-g(Z_i)^2)
          +r_{Z_i}(r_{Z_i}-1)g(Z_i)^2\\
       &=r_{Z_i}[1+(r_{Z_i}-2)g(Z_i)^2]
         \le r_{Z_i}v_* .
 \end{aligned}
 \tag{O5}
\]
This estimate permits the individual means to vary arbitrarily.

Write \(U_l\) for the sum of \(l\) successive signs on the continuum.
Uniformly over every initial distribution of the continuum state,
\[
 \begin{split}
      |\mathbb E U_l|&\le C_1,\qquad
      \mathbb E U_l^2=l\sigma^2+O(1),\\
      \Pr(|U_l|\ge z)&\le C_1 e^{-c_1 z^2/l},\qquad
      \mathbb E U_l^4\le C_1 l^2.
 \end{split}
 \tag{O6}
\]
Indeed \(\|K^j f\|_\infty\le C b^j\) for \(b<1\) by the positive
kernel minorant. For the cross term between ticks \(i\) and \(i+j\),
\(j\ge1\), the initial-law error relative to the stationary
correlation is \(O(b^{i+j})\), by mixing the bounded function
\(f K^j f\) for \(i\) steps. Summing the geometric errors proves
the second moment statement. For the tail bound solve
\((I-K)u=f\) by the uniformly converging sum of the \(K^j f\).
The observed sign plus \(u(X_{\rm next})-u(X_{\rm current})\)
is a bounded martingale difference on the continuum. Apply the
bounded-increment exponential estimate and absorb the endpoint
correction in the constants. Integrating the tail gives the
fourth moment.

Choose \(\Delta>0\) with \(v_*+8\Delta<\sigma^2\).
There is a fixed truncation level \(M\) such that for all large
\(l\), all real \(a\), and any initial law,
\[
   \mathbb E\,\phi((U_l-a)/\sqrt l)\ge v_*+6\Delta,
       \qquad \phi(u)=\min(u^2,M).
       \tag{O7}
\]
For \(|a|\le D\sqrt l\) the untruncated expectation is at
least \(\sigma^2-O_D(l^{-1/2})\), and truncation costs at most
\(C_D/M\) by the fourth moment. First choose \(D\) large enough
that for \(|a|>D\sqrt l\), Chebyshev on \(U_l\) gives probability
at least \(1/2\) of \(|U_l-a|\ge D\sqrt l/2\), with
\(D^2/8>v_*+6\Delta\). Then choose \(M\) large for both ranges.

## 4. One group with a random output length

Choose a large integer \(J\). Group \(J^5\) consecutive prescribed
sites into \(J\) consecutive subgroups of \(J^4\) sites. For each
subgroup \(j\) let \(a_j\) be the sum of the prescribed \(m_i'\)
there. Use \(b_j\) for the nearest integer to the cumulative
prescribed duration through this subgroup, with \(b_0=0\), and
write \(l_j=b_j-b_{j-1}\). If the tube has any path, then for
\(\delta\le J^{-3}\) and large \(J\),
\[
             J^4/2\le l_j\le 2R J^4 .
\]
For a fixed compatible path the actual expected time in a
subgroup differs from \(l_j\) by at most \(1+J^4\delta\), and
its total mean sign sum differs from \(a_j\) by at most
\(J^4\delta\). Reduce \(\delta\) to \(J^{-4}\).

Let \(Q\) be the conditional law of the total length \(l\) and
the output string \(w\) of this group, for any mixture of compatible
paths. Let \(P_l\) be the usual continuum probability law of \(l\)
signs, from any fixed initial distribution. We may also vary the
initial distribution with \(l\). We claim the uniform bound
\[
         \sum_{l\ge1}\sum_{|w|=l}\sqrt{Q(l,w)P_l(w)}
                    \le C_2 J^5 e^{-c_2 J}.
                    \tag{O8}
\]
The continuum weights here are *not* a probability on the union
of different lengths. This is deliberate.

Write \(b_j^{\rm act}\) for the actual cumulative times of the
subgroups, including all random holds. By geometric exponential
moments and independence, uniformly over each fixed path,
\[
          \Pr\{\max_j |b_j^{\rm act}-b_j|>J^3\}
                        \le C_3 J e^{-c_3 J}.
                        \tag{O9}
\]
Indeed the centered geometric lengths have log moment generating
functions bounded by \(C_R t^2\) for \(|t|<c_R\); use
\(t=c_R'J^{-2}\) with a small constant and a union bound. The
deterministic cumulative mean error is at most \(1+J\). In
addition \(\Pr\{l\ge L\}\le e^{-c_R L}\) for all \(L\ge C_R J^5\)
by the same exponential moments with a fixed small positive
parameter. Both estimates survive arbitrary mixing over paths.

For the first \(J-1\) subgroups compute the average score
\[
  \frac1{J-1}\sum_{j=1}^{J-1}
             \phi\left(\frac{\text{sign sum in subgroup }j-a_j}
                              {\sqrt{l_j}}\right).
             \tag{O10}
\]
Using the **actual** subgroups, Eqs. (O5) and the deterministic
mean errors show each summand has expectation at most
\(v_*+\Delta\) for large \(J\) under a fixed compatible path.
The scores are independent and bounded under that conditioning.
Thus the probability that this average exceeds \(v_*+2\Delta\)
is at most \(e^{-c_4 J}\), uniformly and also under mixing.

Using instead the **prescribed** endpoints \(b_j\), the continuum
expectation of each summand conditional on the previous signs
is at least \(v_*+6\Delta\) by (O7). For every length
\(b_{J-1}\le l\le C_R J^5\), the conditional martingale bound
therefore gives probability at most \(e^{-c_5 J}\) under \(P_l\)
that the prescribed average is at most \(v_*+4\Delta\).
Call a string irregular if some interval of at most \(J^3\) ticks
in it has an absolute sign sum greater than \(uJ^2\), for a small
fixed \(u>0\). The continuum probability of irregularity is at
most \(C_R^2 J^{10} C_1 e^{-c_1 u^2 J}\) by (O6) and a union
bound. The sign sums used in these tests are **not** recentered
using the prescribed means of the short intervals.

On a regular string with good endpoints in (O9), the prescribed
and actual sign sums on each subgroup differ by at most
\(2uJ^2\). Since \(\phi\) is \(2\sqrt M\)-Lipschitz, take \(u\)
small enough that the two averages differ by less than \(\Delta\).
The last subgroup is reserved as a buffer; good endpoints ensure
\(l\ge b_{J-1}\).

Consequently the event of a regular string with prescribed score
strictly greater than \(v_*+4\Delta\) has \(Q\)-mass at most
\(C e^{-cJ}\), whereas its complement at each such length has
\(P_l\)-mass at most \(C e^{-cJ}\), after absorbing polynomial
factors. For \(l<b_{J-1}\) use (O9) alone. Splitting the affinity
over this event and its complement and using Cauchy–Schwarz gives
at most \(C e^{-cJ}\) at each \(l\le C_R J^5\), with adjusted
constants. Beyond that range sum \(\sqrt{Q\{l\}}\) using the
exponential tail above. This proves (O8).

## 5. Concatenating groups

Fix \(J\) large enough that the right side in (O8) is at most
\(1/2\), and fix the corresponding \(\delta\). Given a prescribed
tube of \(N\) sites with positive probability \(p\), let \(Q_T\)
record the output groups just described, **including** their
lengths, for the first \(k=\lfloor N/J^5\rfloor\) groups, conditional
on the tube. Conditional on a prefix of groups the next output
group is still a mixture of the laws used in (O8). Indeed, first
condition on the entire skeleton. The remaining lengths and output
randomness are independent of the earlier groups.

For a possible list \(w_1,\ldots,w_k\) of output groups, let
\(p_C(w_1\cdots w_k)\) be its ordinary concatenated word probability
on the continuum. The event on the hidden walk that the tube and
this *particular* decomposition occur implies that its ordinary
output has this concatenation as prefix. Hence
\[
              p\,Q_T(w_1,\ldots,w_k)
                         \le p_C(w_1\cdots w_k).
\]
No recovery of the group boundaries from the output was assumed.
Multiply the square root of this inequality by \(\sqrt{Q_T}\) and
sum. For the upper bound, factor the continuum probability into
ordinary conditional probabilities of the successive words given
their concatenated preceding prefix. These have continuum initial
distributions, so (O8) applies in reverse summation order. Thus
\[
        \sqrt p\le
        \sum_{w_1,\ldots,w_k}\sqrt{Q_T(w_1,\ldots,w_k)
                                         p_C(w_1\cdots w_k)}
                    \le 2^{-k}.
\]
This proves (O3). Finally
\(\pi(I-H)B=\pi(I-H)\) by (O2), and its normalized density
relative to \(\pi\) is at most \(R\). This proves the assertions
for the stationary skeleton as well.

## 6. Consequences and limits

Quantize the pairs \((r_x,m_x)\) into a fixed finite grid of
diameter at most \(\delta\). Every length-\(N\) word of the
stationary quantized process has probability at most
\(C R e^{-cN}\). Its Shannon entropy rate is at least \(c\) in
nats. Its path law in the metric \(e^{-\lambda j}\), with \(j\)
the first differing index, has lower local dimension at least
\(c/\lambda\) everywhere on its support. Uniform holding gives the
same conclusions for an appropriate quantization of the single
mark \(g\). In particular a proposed realization with any subset
of paths of mass \(e^{-o(N)}\) admitting \(e^{o(N)}\) such
templates is impossible. This applies to rare outward runs on
a strip even with large entropy in the internal state labels if
those labels change the two parameters by less than the resolution.

The bound persists for any chosen allowed split of the self-loops.
The floor-free hypothesis here is useful when the color
algebra required in [M″](heavy.md) is absent. Unlike M″, this
argument tests the two scalar profiles, and imposes the variance
restriction (O4) on long holds. It works in every placement
dimension. It does not itself exclude a directed line model with
positive profile entropy.

## 7. A single measured mark at arbitrarily sparse ticks

There is a stronger statement at the actual clock, with no
condition on the holding probabilities and just one measured
nonconstant mark. It concerns every prescribed subset of ticks,
not only consecutive times.

**Theorem S.** For some \(c,\delta>0\), all distinct deterministic
times \(t_1,\ldots,t_N\) and all real \(a_1,\ldots,a_N\),
\[
       \Pr\{|g(X_{t_j})-a_j|\le\delta\ (1\le j\le N)\}
                                      \le e^{-cN}.
                                      \tag{O11}
\]
The spacing of the times does not enter the constants. If the
original finite observed likelihoods on the hidden realization
have a common positive floor, the same bound with an adjusted
constant holds almost surely conditional on that entire original
record, provided \(g\) comes from the span of those letters.
No restriction on the microscopic placement dimension is needed.

**Proof.** Write \(b=\langle f,Kf\rangle>0\). Take a block with
two adjacent test signs at its center and a fixed number of
unread ticks on both sides. By uniform heat convergence to the
constant projection, for all nonnegative left and right boundary
data the conditional mean of the first test sign is within \(b/8\)
of zero and the conditional mean of the pair product is within
\(b/8\) of \(b\). Indeed each propagated boundary density after
normalization is uniformly close to one. These estimates also
hold given exterior observations or after integrating over any
mixture of such boundaries.

Set \(\delta=b/8\). Under any condition on the hidden trajectory
forcing the prescribed bound at the first test tick, and any
external observations, the mean of the first test sign lies
within \(\delta\) of \(a_j\). If \(|a_j|\ge b/2\), this differs
from the continuum mean by at least \(b/4\). Otherwise the
absolute pair-product mean is at most \(5b/8\) by conditional
independence given the hidden trajectory, again a discrepancy
of at least \(b/4\). Thus the two block laws have Hellinger
affinity at most \(1-\alpha\) for a constant \(\alpha>0\).
This uses only a pair of signs, regardless of how many other
ticks are prescribed.

Choose a disjoint collection of these blocks centered at at
least a fixed fraction of the prescribed times by greedy
selection. Reveal just the two test signs in each block.
Conditional affinities for each common prefix obey the same
bound. The reverse summation and event-domination argument of
[M §§2–3](heavy.md) proves (O11).

For the posterior, use the erasure construction of
[M §4](heavy.md) on the original likelihood alphabet. On an
erased central tick use the test sign as the additional reading.
Reserve one extra unread tick at each boundary for the half-step
positivity argument there if the continuum letters can vanish.
Fully erased blocks have the same two-sign separation given the
ordinary record. Their occurrence probabilities conditional
on the path and ordinary record are bounded below independently
on disjoint blocks, since the block length is fixed. Averaging
the resulting affinity bound over these erasures gives (O11)
conditionally. One may first use rational centers with a slightly
larger tolerance in the proof and then decrease the asserted
tolerance to obtain a simultaneous conclusion for all centers.

This estimate gives a uniform positive lower bound on the
entropy rate of the discretized value of the actual mark for
every fixed temporal subsampling. Under the floor it also gives
such a bound on its conditional entropy rate. It cannot be
extended to arbitrary noiseless posteriors, since deterministic
site emissions can reveal the mark itself.

## 8. Spatial excitation of each mark separately

For every fixed lag \(j\ge1\) there are \(c,\alpha,\rho>0\),
uniform in \(j\) and in the realization, such that
\[
 \Pr_\pi\left\{\#\{0\le l<N:
      |g(X_{(l+1)j})-g(X_{lj})|>\rho\}<\alpha N\right\}
                                 \le C e^{-cN}.
                                 \tag{O12}
\]
This also holds along arbitrary increasing deterministic sample
times. Under the floor it holds conditionally on the original
observations. To see it, partition the sample string into pieces
of a fixed large length \(b_0\). A piece with no large jump
is covered by a single template at tolerance \(\delta\) once
its first value is specified to grid accuracy \(\delta/2\),
provided \(b_0\rho<\delta/2\). If the grid has \(q\) points, the
description costs at most one flag per piece, one grid point for
each good piece and at most \(b_0\) grid points for each bad
piece. Its logarithmic cardinality per tick is at most
\((\log 2+\log q)/b_0+\alpha b_0\log q+o(1)\). First choose
\(b_0\) large, then \(\alpha,\rho\) small, and use (O11).

In particular, for fixed sufficiently small \(u>0\), let
\[
 G_j=\{x:P^j(x,\{y:|g(y)-g(x)|>\rho\})\ge u\}.
\]
The stationary \(j\)-sampled path visits \(G_j\) at a positive
linear rate except on an exponentially small event. Indeed at
the sampled ticks outside \(G_j\), the chance of a large change
is at most \(u\) conditional on the past, so \(\alpha N/2\)
such changes cost at most \(2^N u^{\alpha N/2}\). The same
union bound conditional on the original observed record is
not needed here.

Consequently every finite set disjoint from \(G_j\) has killed
spectral radius for \(P^j\) bounded away from one by a constant
independent of its size, by (O12), positivity of the stationary
masses and taking roots. If \(G_j\) itself is finite, the same
escape bound from its complement implies exponential stationary
tails under bounded jumps. Indeed starting beyond distance
\(NjA\) from \(G_j\) prevents any visit for \(N\) sampled steps.
Polynomial packing therefore gives the concentration required
in the [one-time selector bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md).

For a separating rank-\(d\) torus this proves the sharp lower
bound \(n\ge d\) whenever even one nonconstant measured linear
combination has vanishing bounded-distance oscillation at infinity,
or more generally has \(G_j\) finite for some fixed \(j\).
All other marks and all transition probabilities can still vary
arbitrarily in the tail. This sufficient condition does not require
the entire table hull to have zero entropy. A finite core of
exceptions cannot supply the needed oscillation. The general
directed problem with oscillation of every mark at infinity
remains open here.

## 9. Sharp construction with all site likelihoods converging to constants

Take a flat \(d\)-torus, one arbitrary positive heat time, and
any finite collection of trigonometric likelihoods, deleting
identically absent letters. There exists a stationary countable
directed realization in \(d\) coordinates at fixed positive
spacing, with bounded jumps and strictly positive site probabilities
\(p_i(x)\), such that for some \(c,C>0\)
\[
                 |p_i(x)-q_i|\le C e^{-c|x|^2}
                 \quad\text{for all }i,x .
                 \tag{O13}
\]
Here \(q_i\) may be any fixed strictly positive probability vector,
for example the stationary letter frequencies. Thus the spatial
lower bound in Section 8 is attained in the class where **all**
the likelihoods approach constants, when the letters span the
generating character experiment. The observation process is
unchanged, with no additional refreshing of the prescribed law.

Use the notation of
[the directed construction, §§1–4 and 10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md).
The symmetric letter transfer is
\(K^{1/2}M_{f_i}K^{1/2}\); its low–low, low–high and high–high
blocks after quadrature are \(R_i,V_i,D_i\), respectively.
Write \(R=\sum_i R_i\) for the low heat step. For cutoff \(m\)
large, \(c_* w_s\le R_i(r,s)\le C_* w_s\) for all letters by
the strictly positive half-heat kernel and uniform Fourier
convergence. The high entries satisfy the Gaussian estimates
of (C4), with finite frequency bandwidth \(L\).

### 9.1. Balanced root vectors

In the reversible scalar carrier of §10 cited above, use
\(r=p,\ q=1-2p\) in the one-coordinate transition, with small
\(p>0\) and \(\lambda=p/q\). At its two signed roots take
\[
        a_\pm=\frac{1\mp\sqrt\lambda}{1-\lambda},
        \qquad b_\pm=\frac{1\pm\sqrt\lambda}{2},
\]
and zero elsewhere. Then \(\rho a=b1=1\). In the even and
odd root sectors the respective products of the two boundary
coefficients are \(1/(1-\lambda)\) and \(-\lambda/(1-\lambda)\).
By (C23) this gives \(b B_1^j a=1\) for every \(j\ge0\).
Take the \((m+L+1)\)-st power and then the \(d\)-fold product
as in §10, writing \(B,\rho,a,b\) for the product data.
In addition to the exact scalar cancellation, for any fixed
\(\varepsilon>0\) we can arrange
\[
          \left|\frac{a(x)b(y)}{B_{xy}}-1\right|
                      \le\varepsilon
                     \quad\text{at all pairs of roots}.
                     \tag{O14}
\]
Indeed at each fixed \(p\), as \(m\to\infty\) the one-coordinate
root entries tend to \((1-\lambda)/2\) by the centered norm
bound of §10. The corresponding ratios of the two-vector product
to these limits tend uniformly to one as \(p\downarrow0\).
Choose \(p\) small first and then \(m\) large. Every ordinary
edge needed below still has probability at least
\(e^{-C_p(m+L+1)}\).

### 9.2. Localizing the low-frequency deviations

In (C5) replace just its first term \(B_{xy} R_i(r,s)\) by
\[
            q_i B_{xy}R(r,s)+
              a(x)b(y)\big(R_i(r,s)-q_i R(r,s)\big).
              \tag{O15}
\]
All sign, quadrature and high-frequency terms are unchanged.
Summing over letters leaves exactly the same hidden stochastic
step \(P\) with the same stationary probability \(\nu\).
At pairs of roots the new baseline is at least
\(B_{xy}c_* w_s/2\) by (O14) with small fixed \(\varepsilon\).
Elsewhere its lower bound is a positive constant times
\(B_{xy}w_s\) by positivity of the \(q_i\). The high terms
are dominated as before since \(e^{-c m^2}\) beats the scalar
edge cost at fixed \(p\). Thus all the new letter matrices
\(M_i\) are strictly positive wherever \(P\) is positive.

For word equality expand each low–low passage into the two
terms of (O15). A scalar string of baseline factors between
two occurrences of a localized term or a high excursion gives
\(b B^j a=1\), even when \(j=0\). At the two outer ends the
factors are \(\rho B^j a=1\) and \(bB^j1=1\). A string of
baseline factors alone gives \(\rho B^j1=1\). Removing the
scalar factors and summing the expansion restores
\(q_iR+(R_i-q_iR)=R_i\) at each low–low occurrence. The sign
orthogonality and the quadrature identity of (C6)–(C7) now
give the exact prescribed words.

### 9.3. A vanishing readout at remote sites

For each allowed edge \(v\to v'\), let \(y\) be the scalar
position in the destination, ignoring signs. The bounds imply
\[
     \left|\frac{M_i(v,v')}{P(v,v')}-q_i\right|
                        \le C e^{-c\|y\|_\infty^2}.
                        \tag{O16}
\]
Indeed outside the fixed root neighborhood the only difference
from \(q_iP\) is the high–high block of the centered letter.
Its entries carry the heat factor of the destination frequency.
The scalar baseline denominator is bounded below by a fixed
multiple of \(w_s\) on each potentially perturbed pair, since
\(m\) is now fixed. On all other remote edges the difference
is zero.

Choose \(0<d(v')<1\) strictly larger than
\[
      \max_{i,v:P(v,v')>0}
        \left(1-\frac{M_i(v,v')}{q_iP(v,v')}\right)_+ .
\]
This is possible with \(d(v')\le C' e^{-c'\|y\|_\infty^2}\)
by (O16) and strict positivity on the finitely many edges in
the core. Use nonnegative matrices
\[
         N_i(v,v')= q_iP(v,v')
                    +\frac{M_i(v,v')-q_iP(v,v')}{d(v')}.
\]
They sum to \(P\). From \((v,i)\) transition to \((v',j)\)
with probability \(N_j(v,v')\). At \((v',j)\) emit \(i\)
with probability \((1-d(v'))q_i+d(v')1_{i=j}\).
The stationary masses are \((\nu N_j)(v')\). Summing over \(j\)
at each tick gives \(M_i\) exactly. There are boundedly many
states per scalar address, so the fixed-cell placement of
the directed construction gives (O13), after adjusting constants.
The Gaussian exponent is optimal in the critical dimension,
as shown next.

## 10. A sharp obstruction on the size of the deviations

Assume one positive time on a closed connected smooth
\(d\)-manifold, with continuous measured marks. Suppose the
symmetrized letter operators \(K^{1/2}M_i K^{1/2}\), including
the blank, have cyclic vector \(1\). This holds for separating
marks. Indeed their closed cyclic span reduces the letter
operators and \(K\). Its projection commutes with each \(M_i\)
by injectivity and dense range of \(K^{1/2}\). It therefore
contains all polynomials in the marks.

For one real linear combination of the marks subtract any fixed
constant. Denote the resulting continuum function by \(f\ne0\)
and its hidden counterpart by \(g\). Assume \(g\) tends to zero
off finite sets. Order its absolute values decreasingly as
\(a_1\ge a_2\ge\cdots\), padding by zeros if necessary.

**Theorem D.** There are positive constants \(c,C\) such that
\[
                        a_j\ge c e^{-C j^{2/d}}
                            \quad(j\ge1).
                            \tag{O17}
\]
No quantitative stationary tail, directionality, normality,
degree or spatial assumption is used. Consequently in a separated
\(n\)-dimensional placement,
\[
       |g(x)|\le C_0 e^{-c_0|x|^\beta}
                      \quad\Longrightarrow\quad
                        \beta\le 2n/d .
                        \tag{O18}
\]
In particular \(g\) cannot have finite support. At \(n=d\),
(O13) attains the exponent for every nonconstant letter of the
separating torus experiment. The sorted exponent in (O17) is
also optimal by packing in that construction.

### 10.1. The visible eigenvalues with multiplicities

Set \(X=K^{1/2}M_fK^{1/2}\) and \(T=P D_g\). On
\(\ell^2(\pi)\) the diagonal \(D_g\) is compact, hence \(T\)
is compact. Write \(\mathbf X,\mathbf T\) for the tuples of
all symmetrized letter transfers and ordinary hidden transfers,
respectively. For every two word polynomials \(a,b\),
\[
 \langle1,a(\mathbf T)(z-T)^{-1}b(\mathbf T)1\rangle_\pi
  =\langle1,a(\mathbf X)(z-X)^{-1}b(\mathbf X)1\rangle_\mu .
 \tag{O19}
\]
The expansion at infinity uses only positive-gap words; the
identity extends meromorphically on \(\mathbb C\setminus\{0\}\)
by compactness. At any nonzero eigenvalue of \(X\) take residues.
The matrix of the right residues, varying the two polynomial
lists, has rank equal to the multiplicity by cyclicity and
self-adjointness of all the generators. More explicitly,
one can select polynomials whose projected columns form a basis
of the eigenspace and use their formal adjoints for the row
polynomials. The hidden residue matrix factors through the Riesz
projection of \(T\). Thus that eigenvalue occurs in \(T\) with
at least the continuum multiplicity, counted algebraically.
This uses no hidden adjoint letters.

### 10.2. Counting continuum eigenvalues

Replace \(f\) by \(-f\) if necessary and take a coordinate box
where \(f\ge b>0\). For \(R\) large, take at least \(c_1 R^d\)
independent functions supported in that box with
\(\|\nabla u\|_2^2\le \epsilon R^2\|u\|_2^2\) on their span,
where \(\epsilon>0\) is fixed small. One can use translates of
a smooth bump at scale \(C_\epsilon/R\) in disjoint coordinate
subboxes, using uniform metric comparisons there.
Let \(E_R\) project onto energies through \(R^2\). On this span
\(\|(I-E_R)u\|\le\sqrt\epsilon\|u\|\), so
\(\langle E_Ru,fE_Ru\rangle\ge b\|u\|^2/2\) for sufficiently
small \(\epsilon\). The vectors \(v=K^{-1/2}E_Ru\) form a
subspace of the same dimension. On it
\[
      \langle v,Xv\rangle
             \ge (b/2)e^{-tR^2}\|v\|^2.
\]
By the minimax principle, the \(j\)-th largest absolute eigenvalue
of \(X\) is at least \(c_2 e^{-C_2 j^{2/d}}\), after adjustment
for small \(j\).

### 10.3. From eigenvalues to the actual site values

For every \(k\), the product of the \(k\) largest eigenvalue
moduli of \(T\) is at most the product of its \(k\) largest
singular values. Indeed its action on the \(k\)-th exterior
power has the latter norm and the former as an eigenvalue
modulus, by triangularization on the relevant finite generalized
eigenspaces. Each singular value is at most \(a_j\) at index
\(j\), since \(P\) is a contraction and \(|D_g|\) has the
listed singular values. The preceding two steps therefore yield
\[
         e^{-C_3 k^{1+2/d}}
                \le \prod_{j=1}^k a_j .
\]
Take \(k=2l\) and bound the right side by
\(\max(1,\|g\|_\infty)^l a_l^l\). This proves (O17).
Packing at most \(C(1+R)^n\) sites in a ball of radius \(R\)
gives (O18).

## 11. The optimal decay exponent at every \(n\ge d\)

One can attain \(2n/d\) in (O18) even when \(n/d\) is not an
integer. The point is a discrete placement with small radial
growth and bounded multiplicity. Naively interleaving digits
would make some consecutive inputs jump arbitrarily far.

**Lemma.** For integers \(n>d\ge1\) there is a map
\(F:\mathbb N_0^d\to\mathbb N_0^n\) of bounded multiplicity,
with a uniform Lipschitz bound and
\[
             \|F(x)\|_\infty\le C(1+\|x\|_\infty)^{d/n}.
             \tag{O20}
\]
One may make it injective by a fixed dilation and finite
within-cell offsets.

**Proof.** Put \(q=n-d\). Use \(d\) private coordinates and \(q\)
additional shared coordinates. Number the input indices
\(i=0,\ldots,d-1\). Assign to integer \(k\ge0\) a vector
\(b_i(k)\in\mathbb N_0^q\) as follows. The binary digit of \(k\)
at position \(r+qj\), \(0\le r<q\), goes to position \(i+dj\)
of coordinate \(r\) of \(b_i(k)\). Other digits are zero.
Consequently \(\sum_i b_i(k_i)\) determines every \(k_i\)
uniquely, since the bit positions in each shared coordinate
are disjoint.

If \(k\) has exactly \(\ell\) trailing ones in binary, the vector
\(b_i(k+1)-b_i(k)=\Delta_i(\ell)\) depends only on \(i,\ell\).
Its sup norm is at most
\[
               L_\ell=2^{d(\lfloor\ell/q\rfloor+1)} .
\]
Indeed only positions through \(\ell\) of the input can change.
In the private coordinate line reserve consecutive, disjoint
intervals of **edges** of lengths \(L_0,L_1,\ldots\) in order
starting from zero. Set
\[
 R_k=\sum_{u=0}^{\lfloor\log_2(k+1)\rfloor}L_u
                         \asymp(1+k)^{d/q}.
\]
The reserved interval for the update of \(k\) is contained in
\([0,R_k]\), since \(k+1\) is divisible by \(2^\ell\).

For each \(i\), trace an infinite path
\((a_i(t),c_i(t))\) in \(\mathbb N_0\times\mathbb N_0^q\).
Stage \(k\) starts at \((0,b_i(k))\). Increase the private
coordinate to \(R_k\) by unit steps, altering the other coordinates
only while crossing the interval reserved for this \(\ell\).
There, after \(j\) steps in the interval, add to each component
the signed smaller of \(j\) and the absolute component change
of \(\Delta_i(\ell)\). This reaches \(b_i(k+1)\) by the end
of the interval without overshoot and with sup step at most one.
Return to private coordinate zero by unit steps with this new
vector fixed and start the next stage. Stages have length \(2R_k\).
The time at the start of stage \(k\ge1\) is comparable to
\(k^{1+d/q}\), whereas both the private coordinate and all
digits of the two endpoint codes give values \(O((1+k)^{d/q})\)
during this stage. This proves the radial bound of exponent
\(d/(q+d)=d/n\) on each path.

Now use
\[
      F(x)=\left(a_0(x_0),\ldots,a_{d-1}(x_{d-1}),
                                      \ \sum_i c_i(x_i)\right).
\]
It satisfies (O20) and is Lipschitz by the step bounds. To
count preimages fix all the private coordinates. At a fixed
private position \(a\), the vector \(c_i\) either equals some
code \(b_i(k_i)\), or equals such a code plus **one fixed
translation determined by \(a,i\)**. Indeed a partial update
is possible only on the outgoing leg in the interior of the
unique reserved interval containing \(a\); the update there
depends only on the interval and offset. At endpoints the code
is exact. Choose these two flags in at most \(2^d\) ways and
subtract the selected translations in the shared coordinates.
The resulting sum determines all \(k_i\). For a fixed flag,
code index and private position, each time coordinate has at
most three possibilities, namely the outgoing leg of the same
stage, or the outgoing or returning leg of the preceding stage
for a completed update. Thus every fiber has size at most
\(6^d\). This proves the lemma.

**Sharp law.** For the finite generating torus experiments of
Section 9 at one fixed positive time, an exact directed realization
with bounded jumps at fixed positive spacing in \(n\) coordinates
and
\[
           |p_i(x)-q_i|\le C\exp(-c |x|^\beta)
                        \quad\text{for every letter},\qquad \beta>0,
           \tag{O21}
\]
exists if and only if
\[
                          n\ge d,\qquad \beta\le 2n/d .
                          \tag{O22}
\]
Here the likelihoods must span the generating character
experiment, and \(q_i\) may be any prescribed strictly positive
probability vector after deleting absent letters.

For necessity one nonconstant linear combination tends to its
constant at infinity. This makes \(G_1\) finite in Section 8,
so \(n\ge d\). Apply Theorem D to get the exponent bound.
For sufficiency take the model of Section 9, using the
nonnegative integer scalar addresses before insertion of the
finitely many slots. At \(n=d\) use those addresses directly.
For \(n>d\) apply the lemma, then insert the bounded number of
slot labels and preimage labels in fixed-size integer cells.
The image is separated and all jumps remain bounded. The
Gaussian estimate at the old address and (O20) give exactly
(O21) at exponent \(2n/d\), and hence at every smaller positive
exponent. No changes to the transition probabilities or the
observed laws are involved in the new placement.

## 12. The same sharp law from local oscillation of just one mark

For a nonconstant real linear combination \(f\) of the torus
letters let \(g\) be its hidden counterpart, with no limit
assumed. Define
\[
        \omega_g(x)=
          \left(\sum_y P(x,y)|g(y)-g(x)|^2\right)^{1/2}.
\]
The necessary and sufficient conditions (O22) remain **exactly**
the same if (O21) is replaced by
\[
                \omega_g(x)\le C e^{-c|x|^\beta}
                \quad\text{for just one such combination}.
                \tag{O23}
\]
This allows all the other letters to vary arbitrarily, and weights
the variation by actual transition probabilities. Even the
existence of a single limit of the tested mark on the different
ends of the hidden graph is unnecessary.

First, \(\omega_g(x)\to0\) off finite sets suffices for \(n\ge d\)
by (O12) and the definition of \(G_1\), since the probability of
a change greater than \(\rho\) is at most \(\omega_g^2/\rho^2\).
Next, write \(b_j\) for the decreasing rearrangement of \(\omega_g\).
On the hidden side form the **observable polynomial**
\[
              T=[P,P D_g]=P[P,D_g].
\]
Its \(j\)-th singular value is at most \(b_j\). In fact, if \(F\)
contains the \(j-1\) largest rows by oscillation, Cauchy–Schwarz
gives
\[
 \|1_{F^c}[P,D_g]v\|_\pi^2
    \le b_j^2\sum_x\pi_x\sum_y P(x,y)|v(y)|^2
    = b_j^2\|v\|_\pi^2 .
\]
Keeping just the rows in \(F\) gives the rank approximation,
including compactness. Multiplication on the left by \(P\)
preserves the bound. The corresponding continuum polynomial is
\[
              X=[K,K^{1/2}M_fK^{1/2}],
\]
compact and skew-adjoint. The residue proof (O19) applies to
this pair verbatim because the same noncommutative polynomial
is used in both models, and \(X\) is normal.

For completeness, write \(k_p=e^{-Q(p)}\) for the heat multipliers
and choose a nonzero Fourier coefficient \(\widehat f(q)\) with
\(q\ne0\). In the character basis,
\[
       X_{p+q,p}
        =(k_{p+q}-k_p)\sqrt{k_{p+q}k_p}\,\widehat f(q).
\]
In a ball of radius \(R\) there are at least \(c_1 R^d\) lattice
points with \(Q(p+q)-Q(p)\ge1\) mutually separated by more than
twice the Fourier bandwidth of \(f\). Indeed take a fixed coarse
sublattice in a dilated interior box on the strictly positive
side of the polar linear form \(B_Q(p,q)\). These columns have
disjoint supports, and each has norm at least
\(c_2 e^{-C_2 R^2}\) by the displayed entry. Thus the \(j\)-th
singular value of \(X\), equivalently its \(j\)-th eigenvalue
modulus, is at least \(c_3 e^{-C_3 j^{2/d}}\). Section 10.3 now
gives
\[
                        b_j\ge c e^{-C j^{2/d}} .
\]
Packing proves the upper limit on \(\beta\) in (O23).
Conversely the realizations in Section 11 have (O21) for all
letters, and bounded jumps transfer it to (O23) for every
linear combination, by decreasing \(c\) if necessary.

Exactly the same exponent law holds with
\(\sum_y P(x,y)|g(y)-g(x)|\) in place of \(\omega_g\),
since bounded marks give
\(\omega_g^2\le 2\|g\|_\infty\sum_yP(x,y)|g(y)-g(x)|\).
