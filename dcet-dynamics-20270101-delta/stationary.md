# A finite-history improvement to the critical forecast bounds

The main result is **§5**. A finite random history followed by a
prescribed chart suffices for the linear sibling estimate once its
length exceeds \(\alpha\log_2(1/t)\), for any fixed \(\alpha>1/7\)
in a sufficiently weak window. This improves the second-width fraction
near \(1/4\) in [the critical bounds](arcsine.md) to any prescribed
fraction above \(1/8\). The mechanism is simultaneous averaging in
relative position and relative slope. Section 6 gives consequences
for the actual empty chart, including the exponent \(7/5\) for
failure of uniform recovery. Exact inversion from the scalar at
every strength remains open.

Section 1 checks the previous transfer argument. Sections 2–3 give
a smaller gain using just one coordinate. Section 4 quantifies a
stronger estimate that would suffice for the full success profile
up to an exact ambiguity constant.

## 1. Checks on the prescribed-chart transfer

I find [fixed-chart](fixed-chart.md) (FC1)–(FC19) sound relative to
the January chart estimates, the [word bounds](intervals.md) and
the signed annular estimates of [bridges](bridges.md). The following
details matter for reuse.

* In (FC3)–(FC4), arbitrary bounded weights survive because at short
  common prefixes the two weighted tails are fixed functions once
  the history prefix \(v\) is fixed. A weight depending on the
  unfrozen history would need a separate argument. Taking the
  supremum over conditioning words uses summability of
  \(\sum_j2^{j/2}0.52^j\), and not an interchange of supremum
  with the averaged bound.
* With \(u=t^{2/3}\) and \(d\asymp t^{1/3}\), the \(L^2\) kernel
  translation costs \(O(t^{0.6-1/2})\), small enough for (FC5).
  The multiplicity factor \(u^{1-S-o(1)}\) cancels against
  \(b_w^2/(W\mu[\bar w])\). The reversed stopped words need bounded
  overlap only in this range of comparable widths. Both uses of
  the multiplicity bound are uniform in the initial chart.
* The density-point argument establishes equivalence to length
  on the support, even if infima of the densities on it vanish.
  Each length-null preimage argument here concerns a conditional
  probability of a fixed prefix, and all prefixes have positive mass.
  The countable family of disintegrations in (FC8) and (FC14) is
  legitimate after discarding one null set per prescribed chart.

* In (FC10) the long-prefix estimate uses only the common word
  restriction on the good input. After changing variables to the
  shifted history one can drop this restriction when integrating a
  **positive** majorant. Freezing in the signed short-prefix range
  requires the good set to be chosen independently of the unfrozen
  history, which holds for the stated use of the minor scale \(a_w\).
  Interpolation in §4.3 needs strict slack \(p'>p\). Equality in
  (FC9) is handled separately by the endpoint theorem.
* In the subcritical argument, the sampled tail and the shifted history
  have their stationary joint law before the bad-event restriction.
  The competitor's admissible cylinder contributes a full positive
  mass, so Markov's inequality after (B10) suffices. The comparison
  in (FC19) uses the diameter of a cell, with a strict width margin.
  The preliminary prefix is essential in that estimate.

## 2. Finite histories at frequencies above the reciprocal chart scale

Use the symmetric coordinates \(Z_p\), words \(w\), reversal
\(\bar w\), minor ratio \(D(w)=N_1(w)N_3(w)/N_2(w)^2\), and sign
law \(\nu\) in [bridges §§1–5](bridges.md). For an integer \(m\)
sample a word \(P\) of length \(m\) from its \(\nu\)-marginal.
After that word append any deterministic finite or infinite \(q\).
The empty suffix is allowed.

**Theorem.** There is an absolute \(\sigma>0\) such that throughout
a sufficiently weak cosine window one has, uniformly in \(q,m,t\)
with \(0<t<1\),
\[
 m\ge(1-\sigma)\log_8(1/t)
 \quad\Longrightarrow\quad
 \mathbb E_P \iint_{\{x_0\ne y_0\}}
       {\bf1}_{|T_{Pq}(x)-T_{Pq}(y)|\le t}\,d\nu(x)d\nu(y)
                \le C_\epsilon t .
 \tag{S1}
\]

In particular the free history can be shorter than the time needed for
\(D(P)\lesssim t\). The estimates in (S1) are for the indicated finite
average itself.

**Finite Fourier lemma.** Fix the small absolute number \(\beta>0\)
used in [the proof of (B7)](bridges.md), with all its strict margins.
If \(f\) satisfies (B6) and the uniform \(C^2\) hypotheses there,
then for \(\omega\ge2\),
\[
 m\ge(1-0.1\beta)\log_8\omega
 \quad\Longrightarrow\quad
     \big|\mathbb E_P e^{i\omega f(Z_{Pq})}\big|
                    \le C_\epsilon\omega^{-\gamma},
       \qquad \gamma=0.05\beta .
 \tag{S2}
\]
Initial conditional sign laws after any fixed preceding history are
allowed. To see this version, first draw \(P\) unconditionally and
insert the bounded likelihood \(\langle V_1(\bar a),V_1(P)\rangle\)
for a preceding word \(a\) by (B1), passing to history limits when
needed. This likelihood is frozen after the first \(n\) free signs
at cost \(O(0.51^n)\).

Here is the needed modification to the cancellation argument.
Put \(n=\lfloor(1-\beta)\log_8\omega\rfloor\) and write \(P=wu\)
with \(|w|=n\). Given its first and last \(\lfloor n/3\rfloor\)
signs, average over the middle of \(w\) and over \(u\). As in (B7)
one may replace the law of \(u\) given \(w\) by the law given just
the last fixed third, at cost \(O(0.51^{\lfloor n/3\rfloor})\)
in total variation by (B1). This is true for every finite length
of \(u\). The Taylor expansion from (B5) gives
\[
    \omega f(Z_{wuq})=\omega f(Z_w)
         +\omega D(w)c B(uq)+O_\epsilon(\omega^{-\beta}),
\]

where \(c\) is bounded away from zero and \(B\) is the scalar quotient
of [bridges §3](bridges.md) with \(g=J+O(\epsilon)\),
\(z_*=O(\epsilon)\), both fixed by the two ends of \(w\).
The frozen likelihood can depend on \(w\). It is bounded and can be
removed by taking absolute values after averaging in \(u\).

Let \(\eta\) be the resulting law of \(B(uq)\), and
\(T=C_\epsilon\omega^{1.05\beta}\) large enough that
\(|\omega D(w)c|\le T\). The new point is that
\[
       \eta(I)\le C_\epsilon |I|^{1/4}
                \qquad (|I|\ge 1/T) .                         \tag{S3}
\]
Indeed the first differing digit after \(j\) common free signs
separates the quotient by at least \(c_\epsilon(0.11)^j\),
independently of the appended suffix, by the cone argument of (B7).
An interval of length \(\rho\) therefore has mass at most
\[
 C_\epsilon\left(\rho^{\log(0.51)/\log(0.11)}+
                                      0.51^{|u|}\right).
\]
This follows by fixing as many common signs as separation permits,
up to the length of the free word. The first exponent exceeds \(1/4\).
The finite word term is small enough because
\[
  |u|\ge 0.9\beta\log_8\omega
       =0.3\beta\log_2\omega,\qquad
       0.3\log_2(1/0.51)>1.05/4 .
\]
Only this coarse ball estimate is needed. In fact applying the
one-dimensional Sobolev estimate on unit intervals to
\(\widehat\eta\), followed by Gaussian majorization of the square
and derivative square, yields
\[
   \sum_{|l|\le T}\sup_{\xi\in[l,l+1]}|\widehat\eta(\xi)|^2
                    \le C_\epsilon T^{3/4}.
\]
The differentiated transform uses a bounded multiple of \(\eta\).
The Gaussian estimate only uses (S3) at \(1/T\) and larger radii.

By (B4) the conditional law of \(\omega D(w)c\) gives every unit
interval at most \(C_\epsilon\omega^{-0.95\beta}\), because
\(\omega D(w)\ge\omega^{0.95\beta}\). The resulting mean square of
\(\widehat\eta(\omega D(w)c)\) is bounded by
\(C_\epsilon\omega^{(-0.95+1.05\cdot3/4)\beta}\).
Cauchy–Schwarz now proves (S2).

**Transfer to signed annuli.** Put \(\sigma=0.005\beta\).
For a dyadic frequency band \(R\le C/t\) stop the free history
when \(D(v)\le R^{-0.9}\) for the first time. Since the one-step
ratios are \(1/8+O(\epsilon)\), in a sufficiently weak window
\[
       |v|\le(0.90+0.001\beta)\log_8 R+O(1).
\]
For large \(R\) there are enough digits to stop, and under the
hypothesis of (S1) the number remaining is at least
\[
         (0.10-0.006\beta)\log_8 R-O(1)
         \ \ge\ (1-0.1\beta)\log_8(C'_\epsilon R^{0.1}).
\]
Consequently (S2) applies to the conditional phase after \(v\)
at every required frequency \(\asymp R D(v)\asymp R^{0.1}\).
The normalized incremental phase satisfies (B6) by (B8)–(B9)
whenever the two fixed representatives are near. This gives the
same \(O_\epsilon(R^{-0.1\gamma})\) gain in the main term of (B11).

For clarity, all other bounds in (B11) condition on \(v\) and use
the future sign measures independently of the remaining chart digits.
The representative boxes have depth \(\lceil0.2\log_2R\rceil\), the
near graph has degree at most \(C_\epsilon R^\eta\), and the weighted
squared transforms on a box \(I\) have integral at most
\(C_\epsilon R^\eta\nu[I]\).

The offset error in each box is still \(O_\epsilon(R^{-0.08})\)
relative to that \(L^2\) estimate, since (B5) is uniform in all
suffixes. The far integral is \(O(R(R\,0.5^{\lceil0.2\log_2R\rceil})^{-4})\)
or smaller up to constants by the same kernel bound, using a common
upper child ratio \(b\ge1/2\) to define near pairs. Choosing
\(2\eta<0.1\gamma\) gives the required summable band estimate.

At this last step use a **band-limited majorant** rather than relying on
annular estimates at arbitrarily large frequencies for a fixed \(m\).
For the corrected difference \(G_{Pq}(x)-G_{Pq}(y)\), the test in
(S1) implies absolute value at most \(C_\epsilon t\). Take
\(K=|\check a|^2\) with \(a\) a nonzero nonnegative smooth function
supported sufficiently close to zero, and multiply by a constant so
\(K\ge1\) on \([-C_\epsilon,C_\epsilon]\). Then \(K(\cdot/t)\)
has Fourier transform \(t\widehat K(t\,\cdot)\) supported in
\([-C/t,C/t]\). The smooth dyadic cutoffs after rescaling have
uniformly bounded derivatives. Sum (B11) in this finite range,
adding the bounded low-frequency contribution, to obtain (S1).

## 3. A strictly earlier transfer fraction

On the small critical curve define
\[
          \vartheta=\frac{1-\sigma/2}{4-\sigma/2}.
\]
After reducing the strength window again we have
\(\vartheta<\chi/\chi_2\). In [arcsine](arcsine.md) every occurrence
of the threshold \(\theta=\chi/\chi_2\) in the conclusions of §§1–7
can be replaced by \(\vartheta\). For example the exact intervening
block law given its preceding symbols now starts at every fraction
\(b>\vartheta\) of the horizon. For the original word without the
preceding symbols the arcsine upper bound holds from \(a=\vartheta\),
and the upper factor for the entropy deficit improves to
\(1/\sqrt{1-\vartheta}\).

Indeed at depth \(i\) let \(P=\overline{Z_i}\) and work directly
in \(T_{Pq}\), where \(q\) may be the empty chart. By reversibility
\(P\) has the exact length-\(i\) marginal of \(\nu\), and both
continuation laws given the prefix are dominated by constant multiples
of \(\nu\). At resolution \(e^{-\chi N}\) the normalized radius is
\(t_i=e^{-\chi N}/W_{Z_i}(q)\). For \(i\ge\lfloor\vartheta N\rfloor\)
and large \(N\),
\[
   (1-\sigma)\log_8(1/t_i)
   \le\frac{1-\sigma}{3\log2}
         \left(\chi N+i\log(1/2+O(\epsilon))\right)\le i
\]
uniformly in the signs. At zero strength the required fraction is
\((1-\sigma)/(4-\sigma)<\vartheta\), so the strict margin works at
positive strengths by uniform child-width bounds. Bin \(t_i\le1\)
dyadically and apply (S1) to the upper endpoint after dropping the
bin restriction. The normalized sibling expectation divided by \(t_i\)
costs \(O(N+1)\) over the bins, exactly as needed in the proof of
[the late-suffix approximation (1)](arcsine.md). Radii above one
are harmless. This directly proves (1)–(2) there with the new
fraction and the same polynomial failure control. Their remaining
consequences use only this estimate, one-sided cell counting, the
width law and the input process.

In fact (S1) gives the following useful sufficient condition. If
one can replace \(1-\sigma\) by **every** positive number in (S1)
at a fixed critical experiment, allowing a fixed power of
\(1+|\log t|\) with constants depending on that number, the full
January density and conditional entropy asymptotics follow for every
initial chart. In that case (1) holds for each starting fraction
\(b>0\); (6) of [arcsine](arcsine.md) controls the missing initial
segment by \(O(\sqrt b)\) in the normalized mean.

## 4. How strong a finite-history estimate would recover full success?

This section gives a reduction. The hypothesis is stronger than (S1)
and is not assumed in §§1–3. Fix a critical parameter and suppose for
some \(p>2\), uniformly over \(q\) and for small \(t>0\), the left
side of (S1) is at most \(C t(1+|\log t|)^C\) whenever
\[
            m\ge C\frac{\log(1/t)}{(\log\log(1/t))^p}.
 \tag{S4}
\]
At \(t\) bounded away from zero use the trivial estimate. One may
restrict the uniformity to a single prescribed \(q\) of interest.

Let \(\omega_y\) be the posterior given the exact \(Y=T_q(z)=y\), and
put \(A(q)=\mathbb E\sup_x\omega_Y(\{x\})\). Under (S4) this posterior
is almost surely purely atomic. For **all** \(0<a<1\), optimal recovery
of the first \(\lfloor aN\rfloor\) signs from a grid of mesh
\(e^{-\chi N}\) satisfies
\[
              \lim_N S_N(a)
             = A(q)\,\frac2\pi\arccos\sqrt a .                   \tag{S5}
\]
Thus a single exact-posterior constant would suffice. If an independent
argument gives inversion from the exact scalar, (S4) would already
give the full arcsine curve without any pointwise sibling estimate at
the initial chart. The hypothesis does not by itself force \(A(q)=1\).
Indeed for the empty chart in the finite modification of
[arcsine §8](arcsine.md), one may choose the typical history \(p_*\)
to have (S4). For \(m\ge d\) the shifted chart uses only the first
\(m-d\) random signs followed by \(p_*\). Averaging also over \(p_*\)
gives \(O(t)\) by quasi-Bernoulli domination and (B10). For dyadic
\(t=2^{-j}\), sum Markov bounds at threshold \(tj^4\) over
\(d\le m\le C'j\) and then over \(j\). Larger \(m\) are covered for
every \(p_*\) by replacing the remote history by an independent one
at cost \(O(0.52^{m-d})\le t\) in the chart and using (B10).
Dyadic rounding gives the claim.

**Scales.** Put \(m_N=\lceil D N/(\log N)^p\rceil\) with \(D\)
sufficiently large. As in §3, (S4) yields [arcsine (1)–(2)](arcsine.md)
simultaneously from \(m_N\) to the stopping depth. Indeed the radius
in each normalized chart is at least the original mesh; over its dyadic
bins the largest right side of (S4) is \(O(N/(\log N)^p)\).

At the actual precision one may also begin at any integer between
\(m_N\) and \(2m_N\). With that much prefix supplied, the posterior
of the true word up to \(\lfloor aN\rfloor\) tends in probability to
the indicator of
\[
     B_N=\{\max_{\lfloor aN\rfloor\le l\le N} R_l>
                                  \max_{0\le l<\lfloor aN\rfloor}R_l\}.
\]
This follows from (1)–(2), uniqueness of the Brownian maximum and
\(m_N=o(N)\), with linear interpolation and integer rounding
understood. The conditional success statements use the input
posterior for the supplied prefix and observed grid, without revealing
\(B_N\).

**Recovering the intermediate word.** For fixed large dyadic
\(M\), supply the first \(M\) signs. At every dyadic
\(m\in[M,m_N)\), decode the next \(m\) signs given \(Z_m\) from
a coarsening of the target grid with nominal horizon
\[
                       L_m=c_0 m(\log m)^p ,
\]
where \(c_0>0\) is small. A final step at the largest such \(m\)
gives between \(m_N\) and \(2m_N\) signs. These horizons are below
\(N\) by taking \(c_0\) small relative to \(1/D\). Use integer
multiples of the target mesh within factor two of \(e^{-\chi L_m}\),
so the coarse cell is determined by the observed fine cell. The
same \(c_0\) ensures (S4) applies from \(m\) onward.

At this step the probability of error is \(O((\log m)^{-p/2})\).
To check this, (1)–(2) at that horizon show that the sampled posterior
for the extension exceeds one half if
\[
        \max_{2m\le j\le L_m/2}R_j>
              \max_{m\le j<2m}R_j+C_1\log L_m
\]
outside polynomially small failure, with the width stopping depth
at least \(L_m/2\) except on an exponentially small event. By
[January (C17)–(C19)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md) the
probability of the opposite inequality is
\(O((\sqrt m+\log L_m)/\sqrt{L_m})\): use the forward martingale
at depth \(2m\), its past drawdown of mean \(O(\sqrt m)\), and
the conditional upper excursion bound for the remaining interval.
For MAP decoding use the preceding observation that true posterior
greater than one half forces success. A union bound over first
failures gives total error bounded by
\[
                  e_M=C(\log M)^{1-p/2}\longrightarrow0 .       \tag{S6}
\]

With the exact value one can perform the entire unbounded dyadic
procedure, choosing the same nominal horizons and exact grid scales.
Given \(Y\), there are at most \(2^M\) outputs of this procedure as
the starting word varies. Their union has expected posterior mass at
least \(1-e_M\). Taking a countable union over \(M\) shows pure
atomicity.

**Why the factor in (S5) multiplies rather than only bounds.**
For the original grid at horizon \(N\) write \(D(N)\) for the log
of the sampled cell mass divided by its mesh. From (1) at \(m_N\)
and [arcsine (6)](arcsine.md),
\[
          D(N)=\max_{0\le l\le N}R_l+o_{\Pr}(\sqrt N).
\]
Apply the same statement at horizon \(aN+O(1)\) on a coarsening
of this grid. The event \(B_N\) is approximated with probability
of discrepancy tending to zero by a **fine-cell measurable**
event \(B_N^*\), namely that the log density at the fine scale
exceeds the log density at that coarse scale by more than
\(\eta_N\sqrt N\). Choose \(\eta_N\downarrow0\) slowly enough to
dominate the two errors in probability. The assertion follows since
the maximum difference is exactly zero off \(B_N\) up to bounded
rounding, and the probability of a strictly positive but vanishingly
small normalized difference tends to zero by Brownian uniqueness
and the joint limit of the two maxima on either side of \(a\).
For every fixed bounded measurable function \(F(z)\),
\[
       {\mathbb E}F(z){\bf1}_{B_N^*}
         \ \longrightarrow\
       {\mathbb E}F(z)\,\frac2\pi\arccos\sqrt a .                 \tag{S7}
\]
Indeed the functional central limit theorem localizes to every
fixed positive-probability event by the shift-averaging argument
of [January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). Approximate
by simple functions.

Write \(A_M(Y)=\max_{|w|=M}\omega_Y[w]\).
For fixed \(M\), the maximum sampled-grid posterior entry for this
prefix converges in \(L^1\) to \(A_M(Y)\). Indeed conditional
expectations of the exact posterior coordinates over cells of
vanishing mesh converge in \(L^1\) by continuous approximation, also
for nonnested grids. On \(B_N^*\) any successful decoder must guess
the \(M\)-word, so (S7) with \(F=A_M(Y)\) bounds its asymptotic
success there by \(\mathbb E A_M(Y)\) times the arcsine factor.
On the complement, even the decoder supplied with the intermediate
prefix has vanishing success contribution. Its true posterior
there tends to zero in probability, and guessing a sampled entry
of posterior at most \(\eta\) contributes at most \(\eta\).

Conversely, guess the \(M\)-word by MAP from the fine grid.
By the same integral and (S7) its probability of success jointly
with \(B_N^*\) approaches the upper bound for that event. Proceed
through the intermediate procedure and finally decode the late
word by MAP given the intermediate prefix. The additional failure
on \(B_N^*\) costs at most \(e_M+o(1)\) by the first-error bound
and the late-posterior estimate. Let \(M\to\infty\).
The decreasing limit of \(A_M(Y)\) is the largest atomic mass:
a convergent subsequence of representatives of maximizing cylinders
has a limit code whose every prefix has posterior at least the limit.
This proves (S5).

Thus the tail quantifier in (S4) is genuinely distinct from a fixed
initial-cylinder separation problem. Even in the absence of exact
inversion, the proof would recover a complete success profile from
the mass of the largest exact atom.

## 5. Using both relative position and relative slope

There is a larger gain than §2. At very short shared histories, changing
the scalar projection shifts a pair of nearby branches almost by a
translation. The smaller change of **relative slope** also matters.
Retaining it gives a two-dimensional average of operators on the line.
A repeated product of operators can smooth the parameter distribution
even when the individual parameter is supported on a thin Cantor set.

**Two-coordinate theorem.** For each fixed \(\alpha>1/7\), throughout
a sufficiently weak positive cosine window depending on \(\alpha\),
the estimate (S1) holds under the weaker hypothesis
\[
                         m\ge\alpha\log_2(1/t).                 \tag{S8}
\]
In particular, for every prescribed fraction \(\theta'>1/8\) the
conclusions of §3 hold with \(\vartheta=\theta'\) in a sufficiently
weak window. This uses
\(\alpha/(1+\alpha)<\theta'\) and the same radius binning.
Neither the exponent \(1/7\) nor the fraction \(1/8\) is claimed
optimal. The statement at a fixed strength is only for fractions whose
smallness requirements on strength hold.

The proof has three parts. The first is a small operator estimate,
the second is the two-coordinate Fourier cancellation, and the third
puts a near pair of branches into the form required by the estimate.

### 5.1. An average of almost-translations

Use angular Fourier frequencies. Suppose a probability \(\rho\) on
a fixed bounded box in \(\mathbb R^2\) satisfies
\[
   |\widehat\rho(\xi)|\le C(1+|\xi|)^{-\gamma_0}
                        \qquad (|\xi|\le C_0 K)                 \tag{S9}
\]
for some fixed \(\gamma_0>0,\ C_0>0\), with \(K=S b\to\infty\)
and \(b K\le K^{-1}\). Both \(\rho\) and the scales may vary.
For \(F\) with Fourier support on \(c S\le|\xi|\le C S\), define
\[
     \mathcal U F(z)=\int F(z+A+b B z)\,d\rho(A,B).
\]

For every bounded interval \(I\) there are \(c_1>0,C_I<\infty\)
with
\[
                  \|\mathcal U F\|_{L^2(I)}
                          \le C_I K^{-c_1}\|F\|_2 .             \tag{S10}
\]
The positive exponent depends only on \(\gamma_0\). No regularity
of \(\rho\) below scale \(1/K\) is required.

Split the band into disjoint bins of width \(K\). The output from
each bin has frequency support in its \(O(K)\)-enlargement, since
each dilation is \(1+O(b)\). Multiply the output by a fixed Schwartz
function majorizing one in absolute value on \(I\) with bounded
Fourier support. The enlarged bins still have bounded overlap, so
it suffices to prove the bound for such a weighted output from
one bin. Write \(F(z)=e^{i\xi_0 z}g(z)\), with
\(|\xi_0|\asymp S,\ \operatorname{supp}\widehat g\subset[-K,K]\).
After removing the modulation, replacing \(g(z+A+b B z)\) by
\(g(z+A)\) in the weighted output costs \(O(b K)\|g\|_2\), by the
fundamental theorem of calculus, the bounded weighted factor \(|z|\),
and change of variables in the derivative norm. The remaining
operator is
\[
 \mathcal W g(z)=\int e^{i\xi_0 A} e^{ik Bz}g(z+A)\,d\rho(A,B),
                 \qquad k=b\xi_0,\quad |k|\asymp K .
\]
It suffices to estimate this on \(|z|\le K^{1/12}\). Outside, the
Schwartz weight and the contraction bound \(\|\mathcal W\|\le1\)
give arbitrary powers. Insert a smooth input cutoff equal to one
for \(|z|\le2K^{1/12}\) and zero beyond \(3K^{1/12}\). This does
not affect the retained output since \(A\) is bounded. Denote the
new input by \(h\); it has
\(\|h\|_2\le\|g\|_2,\ \|h'\|_2\lesssim K\|g\|_2\).

Normalize \(\|g\|_2=1\). Write \(U_{A,B}h=e^{ikBz}h(z+A)\).
Products of these unitaries add the parameters up to a scalar of
modulus one, and adjoints negate the parameters up to such a scalar.
Choose \(L\) with \(2L\gamma_0>2\) and put
\(\tau=(\check\rho*\rho)^{*L}\), with \(\check\rho\) the reflected
measure. By spectral Jensen and the product formula,
\[
 \|\mathcal W h\|_2^{2L}
   \le \langle(\mathcal W^*\mathcal W)^L h,h\rangle
   \le \int |V(A,B)|\,d\tau,\quad V(A,B)=\langle U_{A,B}h,h\rangle .
\]
The first bound uses \(\|h\|_2\le1\). For every disk of radius
\(1/K\), \(\tau\) gives mass \(O(K^{-2})\): use a nonnegative smooth
majorant at that scale with Fourier support in \(|\xi|\le C_0 K\)
as at the end of §2, and integrate (S9) to power \(2L\) in the plane.
Thus smoothing \(\tau\) by a compactly supported probability bump
at scale \(K^{-5/4}\) gives density with supremum \(O(K^{1/2})\)
and \(L^2\) norm \(O(K^{1/4})\). This replacement in the integral
costs \(O(K^{-1/6})\), because \(V\) has derivative bounds
\(O(K)\) in \(A\) and \(O(K^{1+1/12})\) in \(B\).
Plancherel in \(B\), then integration in \(A\), give
\[
                 \int |V|^2\,dA\,dB
                         = (2\pi/|k|)\|h\|_2^4 .
\]
Cauchy–Schwarz yields \(O(K^{-1/4})\) for the smoothed integral.
Taking roots proves (S10), for instance with \(c_1=1/(12L)\).

### 5.2. Two projective parameters

For the symmetric letters of [bridges](bridges.md), write
\(e_i\) for the individual mode vectors. Suppose \(L_0,L_1,L_2\)
are vectors within \(C\epsilon\) of \(e_0,e_1,e_2\). They will be
the normalized leading columns at a cut. For a plane \(U=E_2+Z\)
set
\[
  \lambda(Z)=\frac{\langle U,L_0\wedge L_2\rangle}
                       {\langle U,L_0\wedge L_1\rangle},
  \qquad
  \gamma(Z)=\frac{\langle U,L_1\wedge L_2\rangle}
                       {\langle U,L_0\wedge L_1\rangle}.
 \tag{S11}
\]
Here \(\gamma(Z)\) is a coordinate, distinct from the exponent in §2.
Assume the ratio
\[
            t(w)=\frac{\langle V_1(w),L_1\rangle}
                            {\langle V_1(w),L_0\rangle}
\]
satisfies the scalar concentration bound
\[
    \Pr\{t(w)\in I\}\le C_\epsilon(|I|+0.51^{|w|})^{1/2}        \tag{S12}
\]
for random \(w\) with the sign marginal at its fixed length.
Below it will be a uniformly regular change of a signed chart,
so (S12) follows from (B2) and contraction.

Consider a bounded \(C^2\) map from the \(Z\)-ball to \((A,B)\)
with uniform norm and
\[
   (A,B)=(c_2\lambda,c_3\gamma)+O_{C^1,\epsilon}(K^{-2}),
                    \qquad c_\epsilon\le|c_2|,|c_3|\le C_\epsilon .
 \tag{S13}
\]
Constants in the \(C^2\) bound can depend on the fixed strength.
For \(K\to\infty\) draw at least \(2\log_8 K\) free signs followed
by a fixed finite or infinite suffix. Their joint law is the actual
sign marginal, possibly given a fixed preceding word.

Then the law of (S13) satisfies (S9) for an absolute
\(\gamma_0>0\) and each fixed \(C_0\) (enlarging constants).

To verify this let \(h_w\) be the direction from (B5). One has
\[
       d\gamma(Z_w)h_w=t(w)\,d\lambda(Z_w)h_w,\qquad
                         d\lambda(Z_w)h_w=1+O(\epsilon).         \tag{S14}
\]
Indeed both \(V_2(w)\) and \(h_w\), viewed as two-vectors, wedge
to zero with \(V_1(w)\). For the latter claim expand
\((\wedge^2(\wedge^2 M_w))(E_2\wedge J)\), \(J=e_0\wedge e_2\),
and apply \(J_0^*\) as in (B5). This gives a linear combination of
\((\wedge^2 M_w)E_2\) and \((\wedge^2 M_w)J\), each containing
\(M_w e_0\) as a factor. Project the wedge identity to the three
linear coordinates \(\langle\cdot,L_i\rangle\). If their values
on \(V_1(w)\) are \(T_i\), it reads
\(T_0\gamma-T_1\lambda+T_2=0\), also for small variations along
\(h_w\). Differentiate to get (S14). Its second assertion follows
from \(h_w=J+O(\epsilon)\).

For a unit direction \(\ell\) use the proof of (S2) at frequency
\(2\le\omega\le C_0 K\), with \(f=\ell_1 A+\ell_2 B\).
The only change is that
\(|df(Z_w)h_w|\) can now be small. In the same conditioning on the
two ends of the \(n\)-word, use the reference completion as in (B7).
With \(\beta\) as in §2, discard end pairs with reference derivative
smaller in absolute value than \(2\omega^{-0.04\beta}\).

This costs \(O_\epsilon(\omega^{-0.02\beta})\) by (S12)–(S14).
Indeed \(Z_w,h_w\) vary by \(O_\epsilon(0.52^{\lfloor n/3\rfloor})\)
within the fixed ends. For a discarded pair every actual \(w\)
therefore has
\(|\ell_1 c_2+\ell_2 c_3 t(w)|\le C_\epsilon\omega^{-0.04\beta}\).
Either \(|\ell_2 c_3|\) is bounded below or this inequality is
impossible at sufficiently high frequency, by boundedness of \(t(w)\)
and the lower bounds on \(|c_i|\). The \(O(K^{-2})\) error fits
inside this tolerance. On retained pairs the argument of the tail
transform in (S2) has absolute value at least
\(\omega^{0.91\beta}\), and the upper bound
\(C_\epsilon\omega^{1.05\beta}\) is unchanged. Use (B4) at the
smaller lower scale. The exponent for the conditional mean square is
now \((-0.91+1.05\cdot3/4)\beta<0\). The Taylor, end freezing and
finite-tail estimates still apply. The available \(2\log_8K\)
free signs exceed the length required in (S2) for all large frequencies
in this range. This proves (S9), for instance with
\(\gamma_0=0.01\beta\).

### 5.3. Three-coordinate expansion of a common prefix

For a word \(v\) of length \(n\), define
\[
 M=M_{\bar v}/N_1(v),\qquad
 a=N_2(v)/N_1(v)^2,\qquad u=D(v),\qquad b=au .
\]
The first three leading principal minors of \(M\) are \(1,a,ab\).
Use the first three normalized columns \(L_j\), by subtracting the
previous columns to zero out entries \(0,\ldots,j-1\), then setting
entry \(j\) to one. They are \(e_j+O(\epsilon)\) uniformly. For
instance the modified entries below the diagonal are ratios of the
corresponding leading-column minors to the leading principal minor,
hence coordinates of \(V_{j+1}(\bar v)\).

The ratio \(t(w)\) in (S12) for these columns is the quotient of
the first two measurement rows of \(M^*\), after subtracting a
constant and dividing the scalar difference by the leading
derivative \(a\). Thus it is an affine rescaling of the normalized
chart for history \(\bar v\), with scale bounded above and below
at fixed strength. More explicitly \(L_0=M e_0\) and
\(a L_1=M e_1-M_{01} M e_0\). The numerator of \(t\) after
clearing \(a\) is the centered first output coordinate of \(M^*\)
times its denominator. The normalized width of that unscaled
coordinate is comparable to \(a\) by the January width comparison
and reversibility. This verifies (S12), including finite words by
the \(O(0.51^{|w|})\) perturbation of the input state.

For any state \(X=V_1(x)\), put
\[
 d_X=\langle V_1(v),X\rangle,\quad
 x'=\frac{\langle V_2(v),e_0\wedge X\rangle}{d_X},\quad
 \zeta_X=\frac{\langle V_3(v),e_0\wedge e_1\wedge X\rangle}{d_X}.
\]
The same argument gives \(x'\) a uniformly bi-Lipschitz affine
relation to \(T_v(x)\), with constants depending on strength.
Uniformly in the state,
\[
       \frac{MX}{d_X}
          = L_0+a x' L_1+b\zeta_X L_2 + O_\epsilon(b\,0.04^n).
 \tag{S15}
\]
Indeed the first three coefficients are exactly the indicated ratios
by taking the bordered minors with final input column \(X\).
The remaining vector, after subtracting the first three columns,
has norm at most \(\|\wedge^4 M\|\|X\|/(ab\,d_X)\) by the same
bordered-minor argument. At zero strength
\(\|\wedge^4 M\|^{1/n}=r^{14}\), while
\((ab^2)^{1/n}=r^9\); the ratio per letter is \(r^5=1/32\).

For sufficiently weak strength the norm is bounded by the product of
one-letter exterior norms divided by \(N_1(v)^4\), while the factors
of the three minor scales stay uniformly close to their zero-strength
values by (B1). This proves the stated remainder.

For a continuation history \(s\), including a finite one, take
\(U=V_2(s)\) and \(\lambda,\gamma\) from (S11). Given another state
\(Y=V_1(y)\) define \(y',\zeta_Y,d_Y\) likewise. Set
\[
 \mathcal D_s=
 \frac{\langle U,(MX/d_X)\wedge(MY/d_Y)\rangle}
          {a\langle U,L_0\wedge L_1\rangle}.
\]
By (S15) it equals
\[
  y'-x'+u\lambda(\zeta_Y-\zeta_X)
       +b\gamma(x'\zeta_Y-y'\zeta_X)+O_\epsilon(u\,0.04^n).
 \tag{S16}
\]
The \(L_2\)-with-\(L_2\) wedge is zero. Also
\[
 \mathcal D_s=
       \frac{\langle V_2(vs),X\wedge Y\rangle}{d_X d_Y}.         \tag{S17}
\]
In fact \((\wedge^2 M)(e_0\wedge e_1)=a L_0\wedge L_1\),
so the denominator is exactly the leading normalization of
\((\wedge^2 M^*)U\). Consequently \(\mathcal D_s\) is
\(G_{vs}(y)-G_{vs}(x)\) times a uniformly positive smooth factor
bounded away from zero, with upper bounds on first derivatives in
the two states and the normalized plane \(V_2(vs)\), at the fixed
strength. This follows by factoring the normalized plane as in
[bridges §4](bridges.md); the two scalar denominators of that ratio
are bounded away from zero. As \(s\) varies, the plane changes by
\(O_\epsilon(u)\) by (B5).

### 5.4. Near pairs at a frequency band

Fix \(\alpha>1/7\) and then choose
\(0<\delta<\min(10^{-3},(\alpha-1/7)/8)\).
For a dyadic band of frequencies of order \(R\le C/t\), take
\[
 n=\lfloor(1/7-\delta)\log_2 R\rfloor,\quad S=Ru,\quad K=S b.
\]
Condition on the first \(n\) free digits \(v\). For a sufficiently
weak window, uniformly in \(v\) and for large \(R\),
\[
 \begin{gathered}
 R^{-1/7}\le a\le R^{-0.14},\quad
 R^{-0.43}\le u\le R^{-0.42},\quad b=au,\quad
 R^{6\delta}\le K\le R^{8\delta},\\
 bK\le K^{-1},\qquad a\le K^{-2},\qquad
       R u\,0.04^n\le R^{-0.07},\qquad R u^3\le R^{-0.2}.
 \tag{S18}
 \end{gathered}
\]
Indeed the limiting rates per letter are \(1/2,1/8,1/16\)
respectively for \(a,u,b\), and \(K=R a u^2\).
Choose the perturbative errors small relative to \(\delta\).
The number \(m-n\) of remaining free digits before \(q\) exceeds
\(2\log_8 K\) by (S8). Denote this continuation including \(q\)
by \(s\).

Stop the two future words \(I,J'\) separately at the first minor
scale \(a_I,a_{J'}\le u\). These scales are comparable to \(u\).
Their \(V_1\) diameters are \(O_\epsilon(u)\), by the first two
columns in (S15) applied to their own words. On each such word
\[
            \zeta_X=X_0+X_1(x'-x_0)+O_\epsilon(u^{3.7})          \tag{S19}
\]
with uniformly bounded coefficients for bounded \(x_0\).
Indeed after those two columns the remaining error is \(O(b_I)\)
where \(b_I\le C u^{3.7}\) by the one-letter rates. On the approximate
affine line the two coordinates \(x',\zeta_X\) are ratios of linear
forms with the same denominator. Their relation is affine, and
the derivative of \(x'\) in the line direction \(e_1+O(\epsilon)\)
is bounded below since its normalized row at zero strength is \(e_1\).
The bounded denominators preserve the original error. The same holds
for \(Y\), with \(Y_0,Y_1\).

Choose representatives of the stopped cylinders. Call a pair near
if the representative \(x'\) and \(y'\) differ by at most \(C_\epsilon u\)
for a sufficiently large fixed constant. All other pairs have
\(|G_{vs}(y)-G_{vs}(x)|\gtrsim_\epsilon u\) for all continuations by
(S16)–(S17). Each near box has at most \(C_\epsilon u^{-\eta}\)
neighbors for arbitrarily small fixed \(\eta>0\), after weakening
the strength window. Indeed their widths in chart \(v\) are comparable
to \(u\). Split the neighbor interval into a bounded number of
subintervals below the common lower width bound and apply
[intervals (1)](intervals.md) to descendants through each
representative. The exponent \(S_{\rm pressure}-1\) there tends to
zero. The same bounds give at most \(C_\epsilon u^{-1-\eta}\) boxes
in total, for instance by summing their lower masses, since each
step cost tends uniformly to \(\log2\).

On a near pair with opposite first digits let \(x_0\) be its
representative \(x'\), and put \(D=Y_0-X_0,\ E=Y_1-X_1\).
Here and below \(D\) without a word argument denotes this fitted
intercept difference. We have
\[
                               |D|\ge c_\epsilon>0.             \tag{S20}
\]
In fact the representative \(G_v\) difference is \(O_\epsilon(u)\).
By the secant estimate in the proof of [bridges (B8)](bridges.md)
the two corrected gaps for \(v+\) and \(v-\) differ by at least
\(c_\epsilon u\). The factor relating those gaps to (S17) changes
by \(O_\epsilon(u)\), so the same lower bound holds with a different
constant for \(|\mathcal D_+-\mathcal D_-|\). In (S16) this is at
most \(C_\epsilon u|\zeta_Y-\zeta_X|+O_\epsilon(b+u\,0.04^n)\).
The latter error is \(o(u)\); (S19) now gives (S20).

### 5.5. Straightening and averaging

Set \(x'=x_0+u z,\ y'=x_0+u w\); these new variables stay in a
fixed bounded interval. Define \(\Lambda=\lambda+a x_0\gamma\).
Substitution in (S16) gives
\[
 \frac{\mathcal D_s}{u}
   =w-z+D\Lambda+u\Lambda(Y_1 w-X_1 z)
       +b\gamma(Y_0 z-X_0 w)
       +O_\epsilon(u^2+0.04^n).                                \tag{S21}
\]
Writing \(p(z)=z-u E z^2/(2D)\) puts \(Z=p(z)\), \(W=p(w)\)
in uniformly bi-Lipschitz coordinates. The right side of (S21)
becomes
\[
      (1+O_\epsilon(u))\big(W-Z-A-b B Z\big)
                  +O_\epsilon(u^2+0.04^n),
\]
where

\[
 A=-D\Lambda+\tfrac12uD(Y_1+X_1)\Lambda^2-bD\gamma X_0\Lambda,
 \qquad B=-D\gamma .                                           \tag{S22}
\]
To check this, the affine part in \(w\) has slope \(1+O_\epsilon(u)\).
Its root is obtained to first order by inserting \(w=z-D\Lambda\)
in the \(u,b\) terms. Applying \(p\) to that root cancels the term
\(-u\Lambda E z\). Replacing \(z\) by \(Z\) in the \(b\) term costs
\(O_\epsilon(ub)\). Taking the secant of \(p\) from this root to the
actual \(w\) produces the stated factor, also when the root lies
outside the sampled interval. All points used are uniformly bounded.
By (S18), (S20) and (S22), the law of \((A,B)\) satisfies (S13)
with \(c_2=c_3=-D\), and hence (S9). This is the role of the
second projection coordinate. The larger apparent slope effect
of order \(u\) was just the effect of a common change of variables.

Consider now the integral of a smooth annular kernel
\(K_R(t)=R\,k(Rt)\) as in (B15), at the corrected sibling difference
\(G_{vs}(y)-G_{vs}(x)\), averaging in \(s,x,y\). Signs of the
difference can be absorbed in the kernel. The far boxes cost at
most \(C_\epsilon R(1+c_\epsilon Ru)^{-4}\). In each near pair
replace the difference by
\[
                        c_{IJ'}u(W-Z-A-b B Z),                  \tag{S23}
\]
where \(c_{IJ'}\) is the conversion factor in (S17) at the
representatives and the plane \(V_2(v)\), taken in the direction
from \(\mathcal D_s\) to the corrected gap. It is bounded above
and below by positive constants. The replacement incurs relative
error \(O_\epsilon(u)\) and additive error
\(O_\epsilon(u^3+u\,0.04^n)\).

By (B15) and (S18), the error kernel is bounded at the *original*
difference \(t_0\) by
\[
             C_\epsilon R^{-0.07} R(1+R|t_0|)^{-3}.
\]
Its total integral is \(O_\epsilon(R^{-0.07+\eta})\) by the uniform
one-sided ball estimate (B2), even before averaging over histories.
This justifies freezing without presupposing a linear collision bound.

In the new coordinates denote the two restricted measures by
\(\mu_I,\mu_{J'}\), without normalizing their mass. They are
independent of \(s\). Each has mass at most \(C_\epsilon u^{1-\eta}\)
and gives intervals of length \(l\le1\) mass at most
\(C_\epsilon(ul)^{1-\eta}\), by (B2) and the changes of variables.
The frozen kernel integral in this pair is
\[
      u^{-1} \int \mathcal U F(Z)\,d\mu_I(Z),\qquad
 F(t)=\int S k(c_{IJ'} S(W-t))\,d\mu_{J'}(W).
\]
Here \(\mathcal U\) is the operator of (S10). The function \(F\) is
supported in frequency in a fixed annulus at \(S\), and
\[
                   \|F\|_2\le C_\epsilon u^{1-\eta}S^{\eta/2}
\]
by Gaussian frequency majorization and the interval estimate.
The same norm bound holds for \(\mu_I\) smoothed by a Schwartz
kernel whose Fourier transform equals one on the entire band up
to a fixed multiple of \(S\), since that kernel has the same
frequency scale. This smoothing leaves the pairing unchanged because
\(\mathcal U F\) remains band limited. Outside a fixed enlargement
of the \(Z\)-interval the smoothed measure has \(L^2\) norm
\(O_{\epsilon,M}(u^{1-\eta} S^{-M})\) for any \(M\), and there we
can use the global trivial bound \(\|\mathcal U F\|_2\le C\|F\|_2\).

On the enlarged interval apply (S10) and Cauchy–Schwarz. Thus
the absolute cost per near pair is at most
\(C_\epsilon u^{1-2\eta} S^\eta K^{-c_1}\).
Summing over \(O_\epsilon(u^{-1-2\eta})\) near pairs gives
\[
                 O_\epsilon(u^{-4\eta}S^\eta K^{-c_1})
                         =O_\epsilon(R^{-c_4})                 \tag{S24}
\]
for some \(c_4>0\), by (S18) and then taking
\(\eta>0\) sufficiently small relative to \(\delta c_1\).
All smallness choices are compatible: the absolute Fourier exponent
of §2 can be fixed first, giving \(c_1>0\), followed by the desired
\(\delta,\eta\), and finally the strength window.

This proves a summable signed-band estimate uniform in \(v\).
Average over \(v\) and apply the band-limited majorant of §2 to
finish (S8). The cutoff at \(C/t\) is important here as well.
The proof did not use an averaged law for the prescribed suffix
\(q\). It used the finite random digits before that suffix to mix
both relative position and relative slope.


## 6. Consequences for the original forecast

For every fixed \(\theta'>1/8\) sufficiently close to \(1/8\), and
every sufficiently weak positive critical strength depending on
\(\theta'\), the following statements hold for every prescribed chart,
including the empty one. Here \(N\) is the horizon at mesh \(e^{-\chi N}\).

* For every \(\theta'<a<1\) the optimal success probability for
  \(\lfloor aN\rfloor\) signs has limsup at most the arcsine value
  \((2/\pi)\arccos\sqrt a\). If one supplies the initial
  \(\lfloor bN\rfloor\) signs for \(\theta'<b<a\), the exact
  limit for the remainder is \((2/\pi)\arccos\sqrt{(a-b)/(1-b)}\).
  These follow from [arcsine (1)–(4), (11)](arcsine.md) by (S8).

* The normalized mesh entropy deficit
  \((\chi N-H(\mathrm{grid}))/(v\sqrt{2N/\pi})\) has liminf at
  least one and limsup at most \(1/\sqrt{1-\theta'}\). Hence the
  upper factor can be taken arbitrarily close to \(\sqrt{8/7}\) in
  sufficiently weak windows.
* On no positive-measure input piece can one require distances
  at most \(2^{-j}\) in the output to force agreement on the first
  \(\lfloor c j/(\log j)^{7/5}\rfloor\) symbols eventually, for any
  \(c>0\). Likewise the actual one-sign update at the empty chart
  cannot have the modulus \(\exp(-c j/(\log j)^{7/5})\) there.

For the last assertion use \(\theta'=0.1253\) and
[arcsine (20)–(22)](arcsine.md). In (20) with the new threshold
the root is strictly below \(0.714<5/7\). Indeed for
\(c_0=1749/2000<1-\theta'\),
\[
       \sum_{j=1}^{32}\frac{(714/1000)_j c_0^j}{j!(2j-1)}
                                      >1.0004
\]
by rational arithmetic. The record argument then gives a divergent
sequence of large log losses on the requested scales, implying the
assertions by differentiation and [January (C24)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).

In all these assertions the quantifiers on strength and fraction
matter. The estimates prove no sharp threshold at \(1/8\), and
do not remove the need for additional information on the earliest
branches to deduce unassisted arcsine equality.
