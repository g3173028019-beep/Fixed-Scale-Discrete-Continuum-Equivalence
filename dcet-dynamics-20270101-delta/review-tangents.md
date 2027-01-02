# Two-sided sceneries and a check of the single-reading argument

Use the normalized charts and the actual stationary Gibbs sign law \(\nu\) of [one-reading §12](one-reading.md). Write \(\widehat\nu\) for its two-sided extension, represented as a reversed past \(p\) and forward sequence \(z\); the conditional law of \(z\) given \(p\) is \(\nu_p\). Assume throughout a sufficiently weak positive cosine parameter and \(h<\chi\). In particular no pressure condition \(S<1\) enters the main result here.

**Theorem TS.** Suppose a prescribed chart \(q\) has no almost-sure inverse. Use the coupling of the disjoint pieces in §3 below, and stop both measured prefixes at common logarithmic scale \(L\) as in (O6). If (O6) fails, there exist two triples \((p,z,R),(p',z',R')\) with proportional **entire** two-sided sceneries \(\tau\) of §1 and
\[
   R<1<R/W_1,\qquad R'<1<R'/W'_1,\qquad
                  z_0\ne z'_0\ \text{or}\ |\log R-\log R'|\ge\delta
                                                                  \tag{TS1}
\]
for some \(\delta>0\). Both triples can be required to belong to any prescribed full-measure set for \(\widehat\nu\) times Lebesgue measure in \(\log R\) on the indicated bounded range. This does not assert absolute continuity of their joint law relative to a product of the two triple laws.

Consequently, if full stationary sceneries determine the first sign and relative width on the strict crossing section up to sets null for the indicated measure, there is an almost-sure inverse in **every** prescribed chart. The conclusion uses the edit-distance argument of §5. The key change from the pressure-side proof is to keep all ancestors rather than trying to isolate their supports. In the presence of interval support the external ancestors may have arbitrarily small mass and still change a support test.

## 1. The entire scenery

Use the continuous Gibbs conditional laws of [January D5–D7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). They are uniformly comparable with \(\nu\), and updating the conditioning after a word \(w\) gives exactly \(\nu_{\bar w p}\), with \(\bar w\) the reversed word. The conditional tail law of \(\nu\) given a finite prefix is a mixture of laws of this type with the indicated reversed prefix. Consequently it converges weakly to the corresponding infinite conditional law whenever those prefixes converge to an infinite history. Uniformity follows from continuity on the compact history space. Fix constants \(0<c_-<c_+<1\) bounding all child width ratios, and take \(R\in[c_-,1]\).

For \(j\ge0\) write \(p=\bar u_j p^{(j)}\) with \(u_j\) the chronological word of length \(j\) just before the present. Put
\[
 r_j=p^{(j)},\qquad W_j=W_{u_j}(r_j),\qquad
 P_j=\nu_{r_j}[u_j],\qquad W_0=P_0=1 .
\]
Thus the state \(j\) steps back is \((r_j,u_j z)\). Define
\[
  F_j(y)=\frac R{W_j}\big(T_{r_j}(y)-T_{r_j}(u_jz)\big),
  \qquad
  \tau_j=P_j^{-1}(F_j)_*\nu_{r_j},\qquad
  \tau(p,z,R)=\lim_{j\to\infty}\tau_j .                          \tag{TS2}
\]
Here \(y\) in \(F_j\) is a future, not a scalar. The exact affine restriction identity and the conditioning rule show that \(\tau_j\) contains \(\tau_{j-1}\) as the submeasure from futures starting in the true first sign. Denote the opposite-sign contribution by \(\Delta_j=\tau_j-\tau_{j-1}\), for \(j\ge1\), and put \(\Delta_0=\tau_0\). The limit is monotone. Each fixed finite ancestor measure depends continuously in weak topology on the triple. A width factor for a word inside ancestor \(j\) is \(R/W_j\) times the relative width of that word. No density normalization at the center is inserted in (TS2).

## 2. Exponential local tails and control at smaller scales

For almost every \((p,z)\) the limit in (TS2) is a Radon measure. More precisely, there is a deterministic \(c>0\) depending on the parameter, and for each fixed \(M\ge1\) a finite almost-sure constant \(C_M(p,z)\), such that uniformly in \(R\in[c_-,1]\)
\[
                 \Delta_j([-M,M])\le C_M(p,z)e^{-cj}.           \tag{TS3}
\]
Fix \(0<\eta<(\chi-h)/4\). The exceptional probabilities for \(P_j<e^{-(h+\eta)j}\) or \(W_j>e^{-(\chi-\eta)j}\) are exponentially small by the Gibbs width and mass estimates and Hölder large deviations. Indeed the \(j\)-step state has the stationary law, and the finite word estimates have bounded distortion independent of its earlier history. On the good events the unnormalized opposite contribution on \([-M,M]\) is at most the conditional opposite-sign mass in the \(T_{r_j}\) ball about \(T_{r_j}(u_j z)\) of radius \((M/c_-)e^{-(\chi-\eta)j}\). Its expectation is \(O_M(e^{-(\chi-\eta)j})\) by [B10](bridges.md) and uniform Gibbs comparison. After division by \(P_j\), Markov's inequality gives exponential exceptional probability for a bound \(e^{-cj}\) with \(0<c<\chi-h-2\eta\). Borel–Cantelli and integer \(M\) give (TS3) simultaneously.

**Small-ball transfer.** Suppose the conditional chart laws obey
\[
      \nu_w\{y:T_w(y)\in I\}\le C_\alpha |I|^\alpha              \tag{TS4}
\]
for all infinite \(w\) and intervals \(I\), with any given \(\alpha>0\). Then
\[
       \Delta_j([a-t,a+t])
              \le C_{M,\alpha}(p,z)e^{-cj}t^\alpha,
       \qquad |a|\le M,\quad 0<t\le1.                            \tag{TS5}
\]
Indeed subdivide the opposite child in ancestor \(j\) by the first crossing of **relative width \(W_j\)**, retaining the stopped cylinders whose images under \(F_j\) meet the target interval. For \(j\) large these are within the opposite child by the fixed child lower bound. Their final widths in observation coordinates lie in \([c_-^2,1]\); their whole images therefore lie in \([-M-2,M+2]\). By (TS3) the sum of their normalized masses is \(O_{M,p,z}(e^{-cj})\). Inside each cylinder apply the conditional identity and (TS4), gaining \(O_\alpha(t^\alpha)\) on that mass. The finitely many small \(j\) are absorbed into the constant by (TS4). No upper bound on the number of nearby cylinders is needed.

In particular, if (TS4) holds at every exponent \(\alpha_c-\delta\) with arbitrarily small \(\delta>0\), then for any fixed \(\zeta>0\), choosing \(0<\delta<c\zeta/2\) gives
\[
    \sum_{j\ge\zeta\log(1/t)} \Delta_j([a-t,a+t])
                      =O_{M,p,z,\zeta}(t^{\alpha_c+c\zeta/2}).
                                                                  \tag{TS6}
\]
This is useful for the endpoint test: a strict exponent improvement for distant ancestors does not require exact Frostman control at the borderline exponent. The uniform estimate (TS4) can also be obtained at exponents below the limit of the positive-order dimensions in [the projected spectrum calculation](intervals.md), since each individual cell mass is bounded by the \(q\)-th root of its \(q\)-power sum. Conditional comparison and neighboring cells give the claim for arbitrary intervals.


## 3. The actual observation at randomized scale

Assume no almost-sure inverse in chart \(q\). By [FC15](fixed-chart.md) choose two disjoint compact pieces \(E,E'\) of input histories on which the projection is injective, with positive common projected mass and a polynomial lower bound on normalized distances within each piece. In detail, conditionally at some positive-measure set of readings two incompatible prefix cylinders have positive mass. The countable compact decomposition covering full input mass gives a fixed pair of compact pieces within these cylinders with positive common projected mass. Put \(\sigma=(T_q)_*(\nu|_E)\) and define \(\sigma'\) likewise. Sample \(Y\) from the normalized common part and use the inverse of each restriction to give \(x,x'\). Their marginals are each bounded by a fixed multiple of \(\nu\).

Independently take \(L\) uniform on \([T,2T]\), put \(t=e^{-L}\), and let \(n\) be the first prefix length with
\[
       w_n=W_{x|_n}(q)\le t,\qquad R_n=w_n/t,\qquad m_n=\nu[x|_n] .
\]
Define \(n',R'_{n'},m'_{n'}\) analogously. These depths lie between fixed positive multiples of \(T\). Attach to \(x\) a genuine infinite stationary past using the stationary conditional kernel given \(x\). The extension is still dominated by a fixed multiple of \(\widehat\nu\), since its future marginal is dominated. At time \(n\) write
\[
       \Theta_n=(p_n,z_n,R_n)
\]
for the shifted stationary history and future, with the actual width ratio. Define the other triple by the same procedure, without any independence requirement between these two histories. On the first side set
\[
     \beta_t=\frac1{m_n}
                \left(s\mapsto\frac{s-Y}{t}\right)_*\sigma ,
                                                                  \tag{TS7}
\]
and use the analogous primed notation. We claim that after fixed-ancestor approximation, (TS7) tends locally to (TS2) in the sense made precise below.

### 3.1. Marginal domination, including restrictions

For any event at these scales, the marginal law of each triple restricted to the event, **before renormalization**, is dominated by
\[
                        C\widehat\nu\,d\log R
                \quad\text{on }c_-\le R\le1.                    \tag{TS8}
\]
In proving this drop the event for nonnegative tests. Sum over the \(O(T)\) possible deterministic values \(n\). At fixed history and index the variable \(\log R=L+\log w_n\) has Jacobian one in \(L\); enlarge its integration range to \([\log c_-,0]\). Apply stationary domination at that deterministic shift and divide by \(T\). This proves (TS8) with a constant independent of the event and \(T\). In particular the bound persists under weak limits. The use of real logarithmic scale ensures that all crossing equalities have zero measure. Here \(R_n\le1<R_n/W_1\) with \(W_1\) computed at the stationary triple up to a uniformly vanishing error, by chart forgetting, so the limiting crossing is strict.

### 3.2. A uniform tail estimate before passage to a limit

Write \(\beta_{t,J}\) for the part of \(\beta_t\) from the ancestor \([x|_{n-J}]\), still normalized by \(m_n\). For each fixed integer \(M\ge1\) there are \(c_1>0,\ C_M<\infty\) such that
\[
  \limsup_{T\to\infty}
  \Pr\{(\beta_t-\beta_{t,J})([-M,M])>C_M e^{-c_1 J}\}
                                     \le C_M e^{-c_1 J} .        \tag{TS9}
\]
The constants may depend on the pieces, parameters and \(M\). The same holds for the primed side.

To prove this, if a competitor \(y\in E\) first splits from \(x\) at \(j=n-a\), the bound (FC15) gives
\[
        |T_q(x)-T_q(y)|/t\ \ge\
                  C(1+j)^{-A_0}c_+^{-a}
\]
with a changed positive constant, since \(w_n/t\ge c_-\). Thus for fixed \(M\) only \(a\le C_M'\log(2+n)\) can occur for large \(n\). At such a \(j\), the actual chart after the first \(j\) symbols and the shifted stationary chart there differ by \(O_\epsilon(0.52^j)\), negligible compared to \(w_n/w_j\ge c_-^a\). By affine restriction all the relevant opposite-sign continuations in the stationary chart therefore lie within \(C_M w_n/w_j\) of the true continuation.

The ratio \(w_n/w_j\) is bounded by a constant times the reference width at the stationary shifted chart, by bounded distortion. The ratio \(m_n/m_j\) is likewise comparable to the probability of the corresponding \(a\)-word. At a fixed \(n,a\) the contribution of those continuations, divided by \(m_n\), is therefore bounded by a fixed multiple of the same opposite-mass ratio estimated in §2 at length \(a\), using the conditional law given the first \(j\) symbols and uniform Gibbs comparison. In particular the probability that this upper bound exceeds \(C_M e^{-c a}\) is at most \(C_M e^{-c a}\), reducing \(c\) if necessary. This assertion does not sample a competitor; it bounds its whole projected contribution.

For random \(n\) sum the last estimate over deterministic \(n\), integrating \(L\) first. Each choice can occur on an interval of length at most \(-\log c_-\), independently of the future. This cancels the \(O(T)\) possible choices against the time normalization. Sum geometrically in \(a>J\). Outside the summed exceptional event the sum of all contributions is itself \(O_M(e^{-cJ})\), proving (TS9). The distant-split exclusion by (FC15) was used on the compact piece **before** replacing the finite-depth comparison by a stationary one.

### 3.3. Fixed-ancestor convergence

For any sequence of samples with \(T\to\infty\), \(\Theta_n\to(p,z,R)\) and \(\nu(E\mid[x|_{n-J}])\to1\), one has
\[
                           \beta_{t,J}\ \longrightarrow\ \tau_J(p,z,R)
                                                            \tag{TS10}
\]
weakly for fixed \(J\). Indeed the ancestor normalizing factor \(m_{n-J}/m_n\) converges to \(1/P_J\), by continuity of Gibbs conditional probabilities. It is uniformly bounded for fixed \(J\), so replacing the piece inside the ancestor by the full ancestor incurs vanishing total mass error. The remaining exact projection uses the relative scale
\(w_{n-J}/t=R_n/(w_n/w_{n-J})\), tending to \(R/W_J\), and the ancestor chart and conditional future law converge by the long common prefix with the stationary history. The centering future there tends to \(u_J z\). This proves (TS10). The requisite conditional density holds in probability for every fixed \(J\) by symbolic differentiation and marginal domination, including for these stopping lengths.


## 4. Equality of entire limiting measures

Suppose the bad event in (O6) has probability at least \(\eta>0\) along a subsequence for some \(\delta>0\), expressed as the discrepancy in (TS1). Let \(\lambda_0=\sigma+\sigma'\), \(f=d\sigma/d\lambda_0,\ f'=d\sigma'/d\lambda_0\). Under the common-part sampling both densities are positive at \(Y\) almost surely. We may impose \(f(Y),f'(Y)\ge b>0\) with loss below \(\eta/8\). By differentiation of finite Borel measures on the line, for each fixed integer \(M\) the average deviations
\[
 \frac{1}{\lambda_0(I_M)}\int_{I_M}
     (|f(s)-f(Y)|+|f'(s)-f'(Y)|)\,d\lambda_0(s),
       \qquad I_M=[Y-Mt,Y+Mt],
\]
tend to zero in probability. This applies also after intersecting with the bad event in the sense of subprobability estimates.

For each positive integer \(j\), choose a strictly increasing \(J_j\) sufficiently large that for range \(M=j\) the errors and exceptional probabilities in (TS9) for **both** sides are less than \(\eta 2^{-j-6}\). On a diagonal subsequence retain the bad event with the density lower bounds, the first \(l\) such tail bounds, and errors less than \(1/l\) in all the first \(l\) differentiation tests, including symbolic tests for \(J=0,J_1,\ldots,J_l\) on both sides. Here \(l\to\infty\) sufficiently slowly; at each fixed finite stage the convergence-in-probability errors can be made arbitrarily small. The retained subprobability has mass bounded below by a positive constant.

Take a joint weak limit of the two triples on these retained events. Its marginals are dominated by (TS8). Choose a support point at which all prescribed full-measure properties hold on both sides, including (TS3) and strict crossings, and take a convergent sequence of retained samples approaching this point. The discrepancy is closed, so survives. Along this sequence (TS10) for all \(J_j\) and the vanishing tails in (TS9) show
\[
        \beta_t\longrightarrow\tau(p,z,R),\qquad
        \beta'_t\longrightarrow\tau(p',z',R')
\]
on compactly supported continuous tests. To see this fix the test support, use any larger range \(j\), first pass to the limit with \(J_j\) fixed and then let \(j\to\infty\). The full limiting measures on the right are the monotone sums of §1.

For each fixed \(M\) the mass \(\sigma(I_M)/m_n\) stays bounded by the same tail and fixed-ancestor estimates, and \(\sigma(I_1)/m_n\ge1-o(1)\) since the sampled \(n\)-cylinder lies in \(I_1\) after projection. The corresponding primed statements hold as well. Differentiation and the density lower bounds imply that \(m'_{n'}/m_n\) stays bounded above and away from zero. On a further subsequence this ratio and both densities at \(Y\) converge to positive numbers. For each fixed \(M\),
\[
  \int_{I_M}\left|\,\frac{f(s)}{f(Y)}
                     -\frac{f'(s)}{f'(Y)}\,\right|\,d\lambda_0(s)
                        =o(\lambda_0(I_M))=o(m_n).
\]
Therefore the two limiting measures are proportional, with the same positive proportionality constant on every compact range. This does not require a doubling assumption on either projection. The resulting pair satisfies (TS1), proving the first assertion of TS.

## 5. Ticks, edits and the pressure-side argument

If (TS1) is impossible on some full-measure set of triples, the preceding proof gives (O6). Take \(\delta<(-\log c_+)/3\). A matching at good logarithmic times pairs the two current indices and their equal next signs. The matched right endpoints differ by less than \(\delta\). Since successive endpoints on either side are at least \(-\log c_+>3\delta\) apart, this is a strictly ordered one-to-one matching on the index sets. A full unmatched tick contributes its entire length to the bad-time set. Passing from \([T,2T]\) to \([0,T]\) by geometric subdivision and applying Markov's inequality, the bad-time length is \(o_{\Pr}(T)\). Removing only the boundary ticks and accounting for the initial signs therefore gives \(o_{\Pr}(T)\) unmatched digits in the two strings. The width ergodic law and domination of each input marginal change the two lengths to \(\lfloor T/\chi\rfloor\) at a further \(o_{\Pr}(T)\) cost.

This contradicts [the canonical alignment estimate DL3](review-deletion-lag.md) since the two pieces have a fixed finite first-discrepancy bound. The tiny exceptional fraction \(e^{-c_1 n}\) absorbs the factor \((1+O(\epsilon^2))^n\) in the actual maximal cylinder mass. The extension to a nonempty chart in [§12.5](one-reading.md) is legitimate: a one-sided initial edit can give coincident normalized restriction charts, but the initial unequal widths are in ratio at most \(0.51\), and the cumulative change of that ratio on an identical continuation is \(1+o(1)\) uniformly as \(\epsilon\downarrow0\). Indeed sum the log-width difference bound \(\min(C\epsilon^2,C\,0.6^j)\), splitting at \(j\asymp|\log\epsilon|\). Thus the endpoint change prevents cancellation even for identical normalized charts. This proves the final implication of TS.

**Independent check of [O1–O7](one-reading.md) when \(S<1\).** I found no gap. The following details are important.

* In (O1) the replacement future law \(\mu_S\) has stopped masses \(O(t^S)\) and multiplicity \(t^{-o(1)}\). This yields the arbitrarily small fixed exponent loss in (B2) for sufficiently weak strength. The two transform norms in (B11) use their own cylinder masses; the near graph has bounded power-loss degree on both sides, so Cauchy–Schwarz works with different future laws. Averaging over the past is unchanged. A competing stopped cylinder within distance \(t\) then lies within \(2t\) and has mass at least \(ct^S\), giving (O2). Endpoint uniqueness is a separate application of (B9) at two fixed eventually constant tails, removing each common prefix using absolute continuity after prepending its reversal.
* The image sets are perfect by positive shrinking widths, and have no interior here by the stopped count. A left gap endpoint is the maximum of every sufficiently small cylinder containing it. This gives an eventual plus address, unique by the endpoint test. The rest of any fixed-depth cover avoiding that cylinder is compact and misses the endpoint. Thus the repeated-plus argument can be run inside one ancestor in each affine copy.
* The score separation is relative to the same positive \(\gamma\), even arbitrarily close to the interval threshold. The competing formal gaps after \(+^k-w\) have scores at most \((1+O(\epsilon^2))\gamma\), while the repeated-plus scores tend to \((2+O(\epsilon^2))\gamma\). A true gap lies inside the formal gap found by following its midpoint, since the two formal endpoints belong to the support. Three consecutive right endpoints plus the extreme are precisely the sign-reflected landmarks in the next plus child. The [January cross-ratio theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md) identifies both normalized restricted charts. Equality of the extended reversed histories cancels the shorter word as a **suffix** of the longer forward word, giving (O3).
* In (O5) summing over the \(O(T)\) deterministic stopping depths costs only a bounded factor after the logarithmic time integral. When replacing the actual projection by the stationary one near that depth, chart forgetting already suffices since \(0.52^{n-O(\log n)}\) is smaller than any inverse polynomial. The retained failure marginals in §12.4 still have the indicated domination by stationarity and Lebesgue measure in log scale. Thus equality events at a first crossing have zero limiting mass, including under the restriction.
* Local differentiation gives equality of normalized tangent **measures**, without a priori Hausdorff convergence of supports. Replacing the pieces in their ancestors by full conditional laws is justified by symbolic differentiation and the fixed-\(J\) lower bound for the true relative cylinder mass. Gibbs comparability gives full support of the limiting conditional law, and tests inside the open interval suffice. This proves the required local support equality. Center uniqueness then forces the symbolic shift relating the histories to relate the futures as well. Since both relative width clocks are strictly decreasing and cross the threshold strictly at the same step \(J\), the shift must be zero.

The pressure-side conclusion is uniqueness on a full input-measure set, rather than absence of arbitrary null competitors for every prescribed chart.


## 6. Rigidity under smooth changes of the scalar coordinate

Fix \(h<\chi\). Combine TS with [endpoint recognition](review-one-reading.md) and [the clock identification O15](one-reading.md). Write \(\mu_q=(T_q)_*\nu\).

**Theorem TR.** For any prescribed finite or infinite charts \(q,q'\) and increasing \(C^5\) diffeomorphisms \(F,G\) of neighborhoods of \([0,1]\) onto their images, the laws \(F_*\mu_q,G_*\mu_{q'}\) are mutually singular unless, after possibly interchanging them, some finite word \(v\), possibly empty, satisfies
\[
   q'=\bar v q,\qquad
     F(a_v(q)+W_v(q)t)=G(t)
                  \quad\text{on a set of positive }\mu_{q'}\text{-measure}.
                                                            \tag{TS11}
\]
Conversely (TS11) implies that the laws have nonzero common part, by the indicated cylinder and conditional Gibbs equivalence. For analytic changes the equality must hold identically since \(\mu_{q'}\) is nonatomic. Thus in particular affine overlap is equivalent to exact alignment by one cylinder restriction, even if both supports are intervals. A decreasing chart change reduces to the increasing case by \(T_{-q}(-x)=1-T_q(x)\) and sign symmetry.

### 6.1. Common mass gives an edit matching

On a nonzero common part choose two compact injective pieces and dominated lifts \(x,x'\) as in §3, one in each chart, now without the disjointness condition. Use the stopping rule \(F'(T_q(x))w_n\le t\) and its analogue on the other side. Include that same derivative factor in \(R_n\). All estimates of §§3–4 hold. The factor is fixed given the input, so the log-scale Jacobian is one. Both derivatives have fixed bounds above and away from zero, so (TS9) uses merely a different compact range. For fixed \(J\), the error from replacing \(F\) by its derivative at the sampled center over this ancestor tends to zero after rescaling, by Taylor expansion on an \(O_J(t)\)-interval. Hence the two limiting sceneries remain proportional and [O15](one-reading.md) forces the same current sign and width ratio at the strict crossing. The tick argument now gives
\[
                  \operatorname{ed}(x|_n,x'|_n)=o_{\Pr}(n)
                                                      \tag{TS12}
\]
for deterministic horizons under the common-part sampling.

### 6.2. A transverse difference cannot be smoothed away

Here we generalize the common-run test to nonlinear changes. Constants may depend on the fixed charts, changes and strength. Write \(P_p\) for the corrected chart of [January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md), normalized by its own endpoint values. Thus
\[
       T_p=L_{s_p}\circ P_p,\qquad
       L_s(t)=\frac{(1+s)t}{1+st},\qquad |s_p|=O(\epsilon^2)
\]
by the fractional formula there. For distinct charts let \(u=|R(p')-R(p)|\) be the absolute difference of their four-tail log cross-ratios. The following estimates hold uniformly:
\[
 \begin{split}
  \|P_p-P_{p'}\|_\infty&\le C u,\qquad
       \operatorname{osc}_{[w]}(P_p-P_{p'})\le C u\,0.6^{|w|},\\
  (P_{p'}-P_p)/u&=\pm c_0(B-B_0)+O(\epsilon^2),\qquad c_0>0 .
 \end{split}                                                    \tag{TS13}
\]
Here \(P_p=x_{\rm bin}+O(\epsilon^2)\), and \(B\) is the first-order second-coordinate function of January §8 with common extreme value \(B_0\). The second line follows by normalizing the uncorrected endpoint range of the corrected \(G_p\)'s in that proof: the difference before endpoint normalization is \(\epsilon t_0(B+O(\epsilon^2))\) in suitable orientation and the log cross-ratio difference is \(\epsilon t_0(1/(16\sqrt2)+O(\epsilon^2))\). The first-line oscillation is the weighted derivative bound of [DL4](review-deletion-lag.md), before postcomposition by \(L_{s_p}\).

The function \(B\) cannot be a polynomial of degree at most five in the binary coordinate. In \(a=2x_{\rm bin}-1\) such a polynomial \(P\) would obey
\[
                 P((a+s)/2)=(P(a)+s a/\sqrt2)/16
\]
for both signs. A degree greater than one forces degree four by the leading term, but the cubic coefficients on the two left sides would differ. Degrees at most one fail by comparing the linear terms. Thus \(B-B_0\) has positive uniform distance from this finite-dimensional polynomial space. The same separation, with a fixed smaller bound, holds for the normalized differences in (TS13) against polynomials in \(P_p\), uniformly for sufficiently small strength. Indeed six fixed distinct binary test values control the coefficients of every bounded candidate polynomial, so a contrary sequence would give a limiting polynomial identity. Multiplication of the normalized difference by a factor \(1+O(\epsilon^2)\) preserves the separation.


Consider a proposed pair of prefixes followed by \(j\) common symbols. Let \(p,p'\) be the two current charts and \(a+bT_p,\ a'+dT_{p'}\) the original scalar functions of the remaining tail. Suppose the chart histories before the \(j\) symbols first differed by some fixed index bound \(l_0\), counting termination. By January (12), \(u\ge c_{\epsilon,l_0}\theta^j\), with \(\theta=1/8-C\epsilon^2\). Set
\[
 H=F(a+bT_p)-G(a'+dT_{p'}),\qquad M=\|H\|_\infty .
\]
For all sufficiently large \(j\) we claim
\[
       M\ge c\max(b,d)\theta^j,\qquad
             \operatorname{osc}_{[w]}H\le C M\,0.6^{|w|}.       \tag{TS14}
\]
If \(M\) exceeds a fixed small fraction of the larger width, both bounds follow from ordinary chart oscillation. Otherwise comparing endpoints gives \(b\asymp d\). Extend \(G\) to an increasing \(C^5\) diffeomorphism of the line if necessary, keeping the same values on the original interval. The function
\[
                    D_j(t)=\frac{G^{-1}(F(a+b t))-a'}d
\]
has bounded derivative and range in \([-1,2]\), using the two endpoint comparisons with sufficiently small initial fraction. Its fourth Taylor polynomial \(P_4\) at zero has \(C^1[0,1]\) error \(O(b^4)\) since the fifth derivative is \(O(b^5/d)\). Write
\[
           L_{s_{p'}}^{-1}\big(P_4(L_{s_p}(t))\big)-t=N(t)/D(t).
\]
Clearing \((1+s_p t)^4\) gives a numerator of degree at most five and denominator of degree at most four, \(D(t)=1+O(\epsilon^2)\) on \([0,1]\) since the polynomial has bounded range on that interval. Fixed-degree interpolation bounds the denominator derivative uniformly.

The discrepancy
\[
                  D(P_p)(P_{p'}-P_p)-N(P_p)
\]
therefore has sup norm at least \(c u\) by (TS13) and the polynomial separation. Its oscillation on a cylinder is at most \(C0.6^{|w|}\) times that norm. Indeed the difference term has this estimate at scale \(u\), and the polynomial coefficients are bounded by a constant times the norm by evaluation at six separated values. Replacing \(P_4\) by \(D_j\) changes the displayed discrepancy by \(O(b^4)\) with cylinder oscillation \(O(b^4\,0.6^{|w|})\) by the \(C^1\) error. Since \(b\le c_+^j\) and \(c_+^4<\theta\) for weak strength, this is \(o(u)\) uniformly at large \(j\). Undoing the denominator, Möbius transformation and scalar change now recovers \(H\), up to sign. The norm changes by bounded factors and a final factor of \(d\). The relative oscillation persists because the divided differences of the smooth scalar changes have positive lower bounds and are Lipschitz in their two arguments on the compact ranges in use. Each argument has cylinder oscillation \(O(0.6^{|w|})\). This proves (TS14).

### 6.3. Elimination of common mass in the absence of (TS11)

Suppose (TS11) fails in both orientations. Use the reverse-lexicographically maximal longest common subsequence alignment of [DL3](review-deletion-lag.md). Each matched run starting at positive indices in both inputs is preceded on its own diagonal by a discrepancy. Thus (TS14) applies with \(l_0=0\) after a fixed initial number of symbols in that run. For a run of length \(g\), changing the second tail after its remaining \(g-j\) agreed symbols costs at most \(C\max(b,d)c_+^{g-j}\) in output. Choose \(\alpha>0\) with \(c_+^{1-\alpha}<\theta^\alpha\). At disjoint fixed-length tests through \(j\le\alpha g\), omitting the first fixed number, following a maximizer of the identical-tail difference excludes one whole block by (TS14). This works for every sufficiently long run.

At most one initial matched run starts at zero in either string. If the other index is large, the widths before this run have arbitrarily large ratio. During any identical continuation this ratio changes by a uniformly bounded factor by the uniform width distortion. Thus the large-fraction case of (TS14) holds throughout, taking the initial disparity large enough for the two fixed scalar changes. There are only finitely many remaining initial pairs. If the initial restriction charts differ, use (TS14) with their fixed first discrepancy. If they agree, then failure of (TS11) means equality of the two transformed outputs on a common tail occurs only on a \(\nu\)-null set of tails. For such an initial pair the common-part probability that its first run lasts more than \(n/2\) tends to zero, since that event decreases to equality of the two entire tails. The tail marginal after a fixed prefix is dominated by a finite multiple of \(\nu\). Discard these exceptional long initial runs, at cost \(o(1)\).

For each prescription of the unmatched positions on the two sides and of the second string's unmatched digits, its scanned prefix is determined by the earlier scanned digits of the first input and that prescription. Use the conditional positive lower bound for fixed sign blocks under \(\nu\). Each tested run of length \(g\) costs at most \(e^{-c_1g+C_1}\) in conditional survival probability, with fixed positive constants. For \(s\) unmatched digits on each side there are at most \(2s+1\) runs and \(\binom ns^2 2^s\) prescriptions. At least \(n/2-s\) positions belong to tested runs. The binomial entropy bound therefore gives exponentially small probability for \(s\le\beta n\), with \(\beta>0\) sufficiently small. Marginal domination applies to the common-part sampling. Including the discarded \(o(1)\) probability contradicts (TS12). This proves TR.

**Example.** In the empty chart no nonempty \(v\) satisfies \(\varnothing=\bar v\varnothing\). Hence every nonidentity increasing real analytic change, including every nonzero translation, sends the actual scalar law to a mutually singular law. This holds even in the interval-support window \(h<\chi\) where the supports of two translated laws can share an interval. No comparable assertion is made at \(h=\chi\).
