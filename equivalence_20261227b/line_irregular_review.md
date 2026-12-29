# One measured eigenfunction suffices for the rooted line obstruction

**Verdict on [LO](line_operator.md).** The upper-triangular transformation, infinite-tail argument, finite-support conclusion and two-step displacement filters pass my cross-review. Sections 1–4 below check that the analytic and geometric hypotheses used by that argument persist for a single measured positive-energy eigenfunction. Section 5 audits the operator argument itself. The [equal-length schedule proof IS](line_irregular_schedules.md) gives an alternative to LO2–LO3.

**Theorem LS.** Let \(M\) be a closed connected smooth Riemannian manifold of positive dimension with probability volume. Fix \(K=\exp(-\tau\Delta)\), \(\tau>0\), and one real nonconstant eigenfunction \(f\) of the nonnegative Laplacian, of **any** positive eigenvalue \(\lambda\). Let \(P\) be a countably atomic reversible stationary Markov step with positive masses \(\pi_x\) and a bounded real mark \(g\). Suppose only that
\[
       \mathbb E_\pi\prod_{i=1}^l g(X_{t_i})
                  =\mathbb E_{\rm vol}\prod_{i=1}^l f(Y_{t_i})      \tag{LS1}
\]
for every \(l\ge1\) and all strictly increasing integer times, where \(Y\) has transition \(K\). Then at **every** site
\[
                 \liminf_{R\to\infty}\frac{|B_R(x)|}{R}
                                     =+\infty                     \tag{LS2}
\]
in the actual support graph. In particular a bounded-jump placement at fixed positive separation on a Euclidean line is impossible. No measured repeated factors at the same time, instantaneous norm, prescribed relation \(P g=e^{-\tau\lambda}g\), spectral completeness on either side, or connectedness of the comparison is required. The smooth input being an eigenfunction is retained.

## 1. Removing connectedness and instantaneous calibration

Fix a word in (LS1) and write \(a\) for the column of its conditional expectation given the initial state, with the first mark at time zero. For example the column for three factors is \(M_g P^{d_1}M_gP^{d_2}M_g1\), where \(d_1,d_2\ge1\). Take the reversed word, a central gap of \(j\ge1\), then the original word. Its expectation is \(\langle a,P^j a\rangle_\pi\) by reversibility. The same is true on \(M\). Every comparison used is a word of (LS1).

Average these equalities over \(j=1,\ldots,N\) and take \(N\to\infty\). The Cesàro averages converge strongly to the projection onto eigenvalue one, by the spectral theorem for self-adjoint contractions, also for periodic chains. On \(M\) this eigenspace is just the constants. On the atomic side it is precisely the functions constant on each connected component, since
\[
       \langle v,(1-P)v\rangle_\pi
          =\tfrac12\sum_{x,y}\pi_xP(x,y)|v(x)-v(y)|^2 .
\]
If \(p_C=\pi(C)\) and \(m_C\) denotes this word's expectation under the normalized law on component \(C\), the resulting identity is
\[
                         \sum_C p_C m_C^2
                                    =\left(\sum_C p_C m_C\right)^2 .
\]
The common mean follows from the original word. Every \(p_C\) is positive, so every component has the prescribed expectation. Applying this separately to all words proves (LS1) on every connected component. Its balls are unchanged. The use of long waits here is an inference from the all-length record at the fixed step. No parameter of either system varies.

Work on one component. Use the smooth columns
\[
                    v_w=K M_{u_1}\cdots K M_{u_j}1,
                          \qquad u_i\in\{1,f\},
\]
including the empty column \(1\), and the atomic columns \(r_w\) formed with \(P\) and \(1,g\). Pairing two columns joins their initial heat steps into two waits at the junction after reversal. Identity letters merely increase some waits or disappear by stationarity, so the Gram entries are all specified by (LS1) and the unit. In particular no pairing at coincident marked times has entered. The common Gram form gives an isometry \(U\) from the closed smooth column span \(\mathcal H\) to the atomic Hilbert space, preserving the unit and satisfying
\[
                  P U=U K,\qquad P M_g U=U K M_f .             \tag{LS3}
\]
These identities follow by prepending the corresponding letter and passing to the closure by boundedness. The column span reduces \(K\), which is self-adjoint. Since \(K\) is injective, \(K M_f\mathcal H\subset\mathcal H\) implies \(M_f\mathcal H\subset\mathcal H\), by projection onto \(\mathcal H^\perp\). Thus \(\mathcal H\) contains the powers of \(f\) and is infinite-dimensional. The possible difference \(g-Uf\) is killed by \(P\) by (LS3). No later step needs that difference to vanish.

## 2. The rank, geometry and analytic inputs in the scalar case

Suppose the desired conclusion fails at a site \(o\). Fix \(C\ge1\) with \(|B_R(o)|\le CR\) for arbitrarily large integers \(R\). All balls in the connected component are finite. The rows \(h_x=U^*(\mathbf1_x/\pi_x)\), using the normalized component probability, have total span after closure and constant coefficient one. In the notation of [L](lead_line.md), (LS3) gives
\[
        K E_R+M_f K E_R\subset E_{R+1},\quad
        E=\bigcup_R E_R,\quad W=K E\subset E .
\]
This is exactly the input for the field rank bound of L and the finite codimension of [RL1](review_lead_line.md). In particular \(q=\dim_{\mathbb C(f)}\operatorname{span}_{\mathbb C(f)} W\) after localization is finite, and \(p=\dim_{\mathbb C}(E/W)\) is finite. These bounds are on algebraic spans before closure. The real argument complexifies since the scalar variable is real and nonconstant.

The following checks isolate where observing an entire eigenspace or the first level could matter.

* The geometric argument of L uses only \(M_f\), the eigen-equation \(\Delta f=\lambda f\), unique continuation and the local slice rank. At a critical nonzero value the trace of the Hessian is nonzero for every \(\lambda>0\); the harmonic leading term at a critical zero gives the same contradiction for every such \(\lambda\). The argument does not bound the number of nodal domains. The connected-level quotient and the commuting basic projection therefore apply to this one probe.
* In [RL](review_lead_line.md) the two towers come from \(w\in W,\ fw\in W\). The space admitting this condition has finite codimension because \(fW\subset E\). The jet selection uses the powers of \(f\) in \(\mathcal H\), which were obtained above, and the density of \(W\) in the heat range for its preimage norm. All the other inputs are smooth heat estimates, the metric eigen-equation and the endpoint geometry of L. In particular a critical value need not be a global extremum. Analyticity at every signed strip and doubled endpoint is preserved.
* The invariant group in [RQ](review_lead_line.md) now preserves \(f\) and the density. On regular inverse arcs the derivative square is a reached multiplier by L. Equality of \(f\) and the derivative square on an open pair of inverse branches forces a translation or reflection, which preserves the analytic density square by the equation for \(f\) and normalization. The separation argument works for any finite number of inverse arcs, without the first-level nodal assertion of Section 6 there. Thus the whole weighted interval or weighted circle space of the **effective** quotient is reached. Its interval spectrum is simple. The endpoint exponents are positive integers from the cap description, including rank one at a regular reflection.
* The [moving-cut argument LCX](line_continuation_cut.md) uses finite jumps of the row dimension on a sequence of radii and the two inclusions above. Its commutator estimates require only one nonconstant real multiplier. In the bilateral limit the removal of residual rotations, and of reflections in the circle case, is exactly the effective quotient property of RQ. For a scalar observation alone all isometries preserving that observation already preserve the density by the logarithmic derivative argument. The local inverse-arc proof of the commutant dichotomy in LCX requires no second observation. The use of Jacobi polynomials or periodic free waves in the shifted high spectrum concerns the entire reached basic space, not a measured cutoff. Thus \(f=F(z)\) is rational in the arclength phase, with no pole on the unit circle, and \(F(z)=F(1/z)\) in the interval case.

These verifications use L, RL, RQ and LCX as proved inputs. In particular the first-eigenfunction nodal count and the conclusions about a complete first band from Section 6 of the quotient chapter have not been assumed.

## 3. Excluding the circle with a single arbitrary eigenfunction

On the phase sphere \(z=e^{i\omega s}\), for \(\omega=2\pi/L_0\) on a circle or \(\pi/L_0\) on an interval, the equation at energy \(\nu\) reads
\[
       u''+p u'+\nu r u=0,\qquad
       r=-1/(\omega^2 z^2),\qquad
       p=\frac{\lambda F/(\omega^2 z^2)-F''}{F'} .             \tag{LS4}
\]
The coefficients follow by applying the arclength operator to \(F\), or from the squared gradient \(-\omega^2 z^2 F'(z)^2\). At finite nonzero points either \(p\) has at most a simple pole or \(p\) has a higher pole with \(r/p\) holomorphic. At zero and infinity the order of \(F\) is the same by reality on the unit circle, using inversion and complex conjugation. If that order is zero, each end has a higher pole of \(p\) with \(r/p\) holomorphic: the derivative of \(F\) has order \(l-1\) for some \(l\ge1\), while the numerator in (LS4) has a nonzero double pole in the local phase or inverse phase. [Theorem IU](line_irregular_units.md) excludes this case.

At a nonzero signed order \(a\), \(p\) has at most a simple pole at zero with residue \(1-a+\lambda/(a\omega^2)\). The indicial exponents are \(h\pm\sqrt{h^2+\nu/\omega^2}\), \(2h=a-\lambda/(a\omega^2)\). The finite list of monodromy pairs in [O3](line_analytic_ode.md) gives finitely many fractional parts of these square roots. This individual-puncture test applies irrespective of the singularities away from zero.

On an effective circle the argument of [OR, (O9)](line_analytic_ode.md) uses the whole periodic spectrum. Taking one eigenvalue \(\nu_n\) from each high cluster, \(\sqrt{h^2+\nu_n/\omega^2}=n+O(1/n)\), so it equals \(n\) eventually by the finite fractional-part condition. Then the mean of the periodic potential is \(-h^2\omega^2\); it is also the mean square of the logarithmic derivative of the positive square root of the density. Hence the density is constant. Now **the one observed real eigenfunction itself** has the form \(A\cos(l\omega s+\theta_0)\) for an integer \(l\ge1\) and \(A\ne0\). It has a reflection preserving the uniform density. This contradicts the removal of all such reflections on the effective circle. Alternatively its scalar subrecord is a single flat cosine with an interval basis of cosine multiples, to which [SF](singular_filter.md) and [SE1](review_sheet.md) apply. No observation of the companion sine or of a lower harmonic is necessary.

## 4. Why the interval and germ inputs do not require first energy

On the remaining effective interval the scalar \(F\) may have several extrema, but its nonzero order \(a\) and the preceding indicial roots are already known. Write \(c=(k_-+k_+-2)/4\) for the endpoint parameter of LCX. The reached simple eigenvalues in increasing order from \(n=0\) obey
\[
                  \nu_n=\omega^2 n(n+2c)+O(1),
\]
by the bounded Jacobi perturbation. The finite fractional-part condition therefore forces
\[
                  \nu_n=\omega^2((n+c)^2-h^2)\qquad(n\gg1),
\]
since \(\sqrt{h^2+\nu_n/\omega^2}-n\to c\). All calculations in [LCG](line_continuation_germs.md) from this point use (LS4), the exact high energies and rationality in the phase. Inversion preserves \(F\) by the interval reflection, including for a nonmonotone probe.

In more detail, every continued eigenfunction is a solution on the ordinary charts. The finite branch rank and the meromorphy bounds at finite nonzero punctures use only the rank of \(W\) over \(\mathbb C(F)\) and the projections of IU, which preserve polynomial dependencies in \(F\). On the two end charts the exponents are \(h-c-n,\ h+c+n\). If the lower exponents were absent on all the detecting rows at both charts for infinitely many eigenfunctions, the enlarged local monodromy gauge would bound their coefficient pole orders uniformly at the ends as well. This contradicts independence as in LCG. The finite list of rows therefore detects every sufficiently high eigenfunction, regardless of its relation to the observed index.

For the coefficient estimate (G6), \(d_n=2(n+c)\) is an integer or half-integer and \(d_n/|d_n-l|\le1+2l\) for \(l\ne d_n\). Multiplication of the resulting series by the normalized analytic large-root solution gives uniform exponential bounds in the offset. A logarithmic term at resonance starts at the larger exponent. After normalization by \(z^{c-h}\), no such high logarithmic term has negative order for large \(n\). Finitely many low exceptions have a uniform lower order. Consequently (G2)–(G3) apply with all thresholds independent of the heat vector. In particular the absence of monotonicity of \(F\) has no effect on the triangular coefficient identity.

## 5. Cross-review of the operator proof and completion of LS

Here are my checks of [LO, Sections 2–6](line_operator.md), which can now be used with this arbitrary eigenfunction. Set \(m=-a\ne0\).

**Triangular transformation.** For each detecting row the upper triangular series in (LO5) and its inverse act on Gaussian tails. The inverse entry of excess \(j\) has at most \(2^{j-1}\) products, with absolute values at most \(D^j\), by the ordered positive subdivisions of \(j\). The same growth type survives composition with the Laurent convolution of \(F\). In the resulting expression
\[
                       (Sx)_k=\sum_{a\ge0}s_{k,a}x_{k-m+a},
\]
the first coefficient is exactly the leading Laurent coefficient of \(F\). The expression is insensitive to finite initial portions for purposes of the infinite-tail argument. The passage to (LO7) does require both inputs of the multiplication identity to be heat vectors. The restriction to \(W\) before and after each prefix provides this, since \(K\) sends the entire reached space into its heat range. No heat-range assertion for untested products is implicit.

**Independence and blocking.** For a word of length \(l\) with \(j\) marked steps, let \(r_i\) be the number of marks up through step \(i\). At output \(n+jm\), the all-leading path uses the heat at indices \(n+m r_{i-1}\). Every nonleading path raises the index before step \(i\) by the sum of all excesses from \(i\) onward. Their sum over steps is at least the sum of all excesses. The quadratic heat rule therefore suppresses each path by at least the factor asserted in (LO8) after choosing a large tail maximum. This works also for negative \(m\), since the word length is fixed at this step. Summing the geometric majorant proves the small relative error without a lower bound on the initial tail maximum. The surviving leading terms have distinct real linear slopes when the counts \(\sum_{i=0}^{l-1}r_i\) are distinct. The all-leading quadratic coefficient is common. This verifies independence even modulo finite support.

The polynomial orbit of an infinite-tail input is infinite-dimensional, and every nonzero polynomial combination still has infinite support on the chosen detecting row. Thus imposing all the finitely many initial word conditions on this orbit does leave a nonzero vector. At length \(l\) with \(l/2\) marks the attainable count interval has width \(l^2/4\). The length-\(4l\) suffixes with \(2l\) marks have count width \(4l^2\), enough for nine values separated by \(l^2/4+1\) since \(8(l^2/4+1)\le4l^2\) for \(l\ge2\). Appending adds a common offset \(4l(l/2)\). For each suffix one restricts the actual input subspace by at most \(4lp\) linear conditions. A formal linear combination representing an input in that restricted subspace can then be propagated by linearity. It is not necessary to impose the same conditions on its individual summands. Distinct intervals of counts give nine independent images. Consequently the recurrence and its iteration are
\[
                d_{i+1}\ge9(d_i-4p l_i),\qquad
                d_i/9^i\ge d_0-9p l_0>0 .
\]
The radii grow as \(R_0+5^i l_0\). Even using the lower bound at the preceding radius throughout each intervening interval gives a diverging ratio to the current radius. This contradicts the rooted liminf and proves finite support on all rows. The single field relation of [IS](line_irregular_schedules.md) is an independent replacement of the blocking step.

**Finite columns and extremes.** At this point it is essential to return to the actual coefficient formulas before quotienting by finite support. The algebraic span of the finite rows contains every eigenline by density and polynomial interpolation on the finite spectral support of one preimage at a time. Thus \(E=W\), and \(M_F E\subset E\). Taking the maximum over the fixed list of detectors gives exact highest index \(N\) for every finite spectral vector with largest occupied index \(N\) sufficiently high. The uniform low exceptions described in Section 4 cannot move to an arbitrarily high index. Multiplication shifts that highest index to \(N+m\) exactly. A negative \(m\) would give a nonzero reverse matrix entry at \(N+m\) leading above the bound there. Hence \(m>0\), and self-adjointness bounds the displacement by \(m\) at high indices. No lower bound on a nonzero matrix entry is needed.

**The two-step filter.** With \(b_n=B e^{-\alpha(n+c)^2}\), \(\alpha>0\), and two consecutive high shifts \(d,e\), write \(X=b_{n+d}/b_n,\ Y=b_{n+d+e}/b_{n+d}\). Expansion gives
\[
                  e\log X-d\log Y=\alpha de(d+e).
\]
This is the sign needed in (LO10). Every undesired consecutive pair is killed by the corresponding factor or by the stay factor. On either extreme pair the tests for \(d\ne e\) have nonzero slope in \(n\), hence at most one accidental zero each. The tests for \(d=e\), \(0<|d|<m\), compare \(2\alpha d m^2\) with \(2\alpha d^3\), which differ. Clearing the negative exponents by monomials changes no zero test. Each marked step is involved in at most two factors of the polynomial applied to successive pairs, so allocating \(2h+1\) waits when the variable degrees are bounded by \(h\) leaves at least one wait before each multiplication. The \(l\) extra freely spread waits give every count from zero to \(l^2\); the factor independent of the input and of the sign of the extreme shift is removed by a common nonzero scalar for each schedule. Only positive-gap words are used.

On an output above \(J+ml\) a path cannot return from any low exception, by taking the last low index on the path. At the tested output \(n+ml\), one base is \(e^{-2\alpha m(n+c)}<1\) with nonzero coefficient whenever the row occupies \(n>J\). The only possible other base comes from \(n+2ml\) and is greater than one. Different tested outputs have disjoint base lists. Vandermonde independence of the spread columns on at most \(l^2+1\) bases thus proves the exact bound (LO12). For fixed large \(l\) its threshold exceeds \(48C(2h+2)l\). The rows at all sites having sufficiently small balls at that fixed radius admit the common constant within a uniformly bounded further radius by finite interpolation.

Finally multiplication by this nonconstant eigenfunction has no eigenvector in the smooth reached space since all its levels are null. For every nonzero finite-dimensional subspace \(D\), injectivity gives \(\dim K D=\dim D\); invariance of \(K D\) under \(M_f\) would yield an eigenvector. Thus \(\dim(K D+M_f K D)\ge\dim D+1\). Iteration on the unit gives exactly the lower slope required for the common-constant test in [SE1](review_sheet.md). Its rooted counting contradiction finishes LS. \(\square\)

**Scope of the strengthening.** The proof concerns all lengths and strictly positive integer gaps at a single fixed heat step. Even for the arbitrary observed eigenfunction it excludes a line through support growth, with no assumption on the unobserved atomic spectrum. It says nothing about the first failing finite word, a single smooth test function that is not an eigenfunction, or a general nonreversible hidden realization.
