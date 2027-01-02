# The unresolved signs at a critical reading

Use the notation and weak positive cosine regime of
[F](fourier.md), [AC](contact.md) and [CM](check-contact.md).
A sign word \(Z_k\) is the prefix of length \(k\), \(W_{Z_k}\)
its normalized scalar width, and
\(R_k=\log(\nu[Z_k]/W_{Z_k})\). The cell observation \(Y_N\)
has log precision \(\chi_N Nt+o(N)\) and any deterministic grid
position. The inputs are the stationary sign laws. The results
below hold at fixed criticality, and in the bounded drift window
\[
      (\epsilon_N,\rho_N)\to(\epsilon_*,\rho_*),\qquad
      \epsilon_*>0,\quad h_*=\chi_*,\qquad
      \sqrt N\,(\chi_N-h_N)\to d\in\mathbb R
\]
where indicated. The initial charts can vary arbitrarily.

The principal result is in §§5–7. At almost every exact scalar
sampled under the singular critical law, continuum many histories
in the same fiber have **all** the stationary frequencies of the
actual sign source. They form a zero-dimensional endpoint of a
positive-dimensional spectrum. Only one history carries the
exact posterior. At finite precision the nonnegative orders of
the geometric partition exponent agree with the posterior Rényi
exponents. Sections 2–4 show how this coexistence is reflected
in unobserved signs, Hamming reconstruction and advice costs.

## 1. Checks on absolute errors and endpoint terms

The \(O(1)\) claims in (F39)–(F46) and (AC22)–(AC26) require
more than a functional central limit theorem. I checked the following
points in addition to the heavy-increment and terminal-multiplier
checks in [CM §§1, 2, 6](check-contact.md).

**Removing the penalty.** In (F38), start at \(\tau_{J-l}\).
On the initial drawdown bin
\([a+C'+q\sqrt{1+l},a+C'+(q+1)\sqrt{1+l}]\), the needed rise
has conditional probability \(O(e^{-cq^2})\). Multiplication
by the upper bound for the cumulative drawdown through that bin
and summation gives \(C(1+a+\sqrt{1+l})/\sqrt{1+J}\).
This argument still works under bounded drift through \(O(N)\)
letters, since the added displacement is \(O(\sqrt{1+l})\).
The remaining logarithmic bins in (F37) are summable because
\[
   \frac{(1+\frac12\log(1+J)-u)^2}{\sqrt{1+J}}
       =e^{-u}(1+z)^2e^{-z},
       \qquad z=\tfrac12\log(1+J)-u\ge0 .
\]
Thus the change from the penalized maximum to the ordinary one
with the logarithmic term has uniformly bounded mean absolute cost.

**The exit clock.** For the two possible nonzero martingale steps
\(a,b\) the probabilities of the endpoints are \(-b/(a-b)\)
and \(a/(a-b)\). Put \(T\) equal to the elapsed Brownian time.
The identities
\(\mathbb ET=-ab\) and
\(3\mathbb E[TW(T)]=\mathbb E W(T)^3=-ab(a+b)\)
give \(\mathbb E[T\mid W(T)=a]=a(a-2b)/3\), including the sign
of the cross term. The value at a double zero is zero. This is a
Hölder function of the sign past and present. Given the signs,
the elapsed times use the product of the endpoint-conditioned
exit laws, since subsequent intervals are determined by the signs
and use fresh Brownian increments. This verifies the separation of
the elapsed-time noise from the centered conditional-mean sum.

In (F40) and (AC24) the exponential deviation is multiplied by a
record probability. For a terminal index \(i\) a fixed fraction
of \(N\) beyond the lower endpoint \(k\), the reversed prefix
must survive through \(i-k\). A deviation in the dyadic block
at distance \(i/2^r\) from that reversed start only uses survival
up to the smaller of \(i-k\) and the number of preceding reversed
digits. This already costs \(O(2^{r/2}/\sqrt N)\).
The deviation threshold \(c x2^{-r/4}\) on the block gives
\(C\exp(-c' x^2 2^{r/2}/i)\) under any such preceding digits by
bounded distortion and Gibbs comparison. This is summable over
\(r\) for \(x\ge\sqrt i\); for smaller \(x\) use survival alone.
The centered elapsed-time noise is treated separately with
conditional exponential moments and the same record probability.
Consequently the right-end time change costs
\[
         O\left(1+N^{-1/2}\sum_i e^{-c(i-Nt)^2/N}\right)=O(1)
\]
in expectation in the main range. This step is why a bare
square-root estimate on the clock error would be insufficient.

For the **left** end in (AC22), the index mismatch is already
known at the Brownian cut \(T_i\). A change to the running maximum
when that index is added or removed requires survival below its
height over a subsequent fixed multiple of \(N\) steps. The latter
costs \(O(N^{-1/2})\) conditionally on the enlarged past, by fresh
randomness after the exit and (AC17). Multiplication by
\(\mathbb E|\rho_k-k|=O(\sqrt{1+k})\) is therefore justified.
The deterministic drift comparison costs
\(O(|\Delta_N|\sqrt N)=O(1)\). The same exit embedding can be used
for the stated finite family of interior windows. This does not
assert a bounded mean supremum over a growing family.

**The absolute entropy terms.** For the centered width sum in
(F45), after convolution with the indicated band-limited noise
of scale \(k^{-1/2}\) the Fourier transform of the cumulative
difference is the characteristic-function difference divided by
\(it\), times the scaled cutoff. At the origin the common mass
removes the pole, and two derivatives of the Taylor estimate
bound its value and first derivative by \(O(k^{-1/2})\).
On the rest of the band the integrated squared derivative and
squared value are \(O(k^{-1})\) by the negative quadratic real
part on the small pressure disk. Plancherel with the spatial
weight \(1+x^2\) gives the claimed order-one Wasserstein error
after removing the smoothing and unscaling. Thus the square-root
term costs only bounded error as well, by its half-Hölder bound.

At \(k=\lfloor N+u\sqrt N\rfloor\), \(l=\chi N\), the residual
log precision is Gaussian to bounded mean error with comparison
\(\chi\sqrt N(V-u)\). The mean of its positive square root is
\(\sqrt\chi N^{1/4}\mathbb E\sqrt{(V-u)_+}+O(1)\).
The mean of \(\log(1+U_+)\) is
\(\tfrac12\Pr(V>u)\log N+O(1)\), since the Gaussian density is
bounded at the threshold and the logarithmic singularity is
integrable. The sign in the conditional entropy is positive for
this logarithm and negative for the whole-horizon logarithm.
In particular the coefficient at \(u=0\) in (F46) is
\(-3/8\). This term would be lost by replacing the crossing
depth by its deterministic mean before conditioning.

For the drifted maximum in (AC25), integration of the reflected
survival tail at unit variance and duration gives
\(\varphi(z)+z\Phi(z)\) from the endpoint and
\((\Phi(z)-1/2)/z\) from the reflected term, by integration by
parts. Their sum tends to \(\sqrt{2/\pi}\) at \(z=0\).
The later maximum has the additional mean \(\Delta_N k\) at
its start. This confirms the sign of the linear term in
(AC25). In (AC26) the upper smoothing interval lies strictly
above the tested cutoff, so it never counts the atom at zero.
The lower smoothing radius must stay at most half the cutoff,
which accounts for \(1/\log r\). The estimate alone gives no
two-sided rate at list size one.

**Stopping-density entropy.** For (F61)–(F66), the active
parent mass \(m\) and full parent mass \(m'\) must be distinguished.
On a tested parent with \(m\le2m'\), one has
\(m+2^{-j}\le4m'\), even where the active density is arbitrarily
small. Changing the squared discrepancy divided by \(m'\) then
costs at most three times the absolute discrepancy change.
On \(m>2m'\) the cost is at most \((m-m')_+\). The endpoint
and transport estimates therefore suffice for the reduction to
(F62). In (F63) the last unbounded class at fixed \(r\) occurs
only for \(j-n=O(1+K_r)\); all other classes use the bounded
height occupation estimate, also after enlarging the height by
\(O(1+g)\) at an ancestor. For the pooled version the light-cell
bound uses \(p_n A_n\le1\) before the second Cauchy–Schwarz.
The logarithmic multiplicity factor is summable against the
\(2^{-l/2}\) survival of (F67) on the dyadic groups of later
levels. The unstarted components use (F50). These comparisons
justify the capped entropy step for the active and pooled
measures, using the earlier survival and oscillation estimates
there as inputs.

## 2. Undecoded signs look fresh on every sub-square-root set

Use the bounded drift regime above, which includes \(d=0\).
Let \(X_N(u)=R_{\lfloor Nu\rfloor}/\sqrt N\) with interpolation,
\(0\le u\le t\), and let \(S_N\) be its first maximizer.
Put \(\widehat S_N=\mathbb E[S_N\mid Y_N]\).
By (CC10) and its extension in CM, \(\widehat S_N-S_N\to0\)
in probability and the common limit in law is the unique
maximizer \(S\) of \(X(u)=vB(u)+du\) on \([0,t]\).
For \(0<s<t\) write
\[
    D_N(s)=\max_{0\le u\le t}X_N(u)
                     -\max_{s\le u\le t}X_N(u).
\]
Thus \(D_N(s)>0\) requires \(S_N<s\); equality of an earlier
and a later maximum has vanishing probability at fixed \(s\)
by convergence to the uniquely maximizing continuous path.
For a finite set \(B_N\) of sign positions write
\(\xi_N=x|_{B_N}\), in increasing order, and let \(\pi_N\)
be its unconditional distribution. Use total variation in
the probability convention.

**Theorem PS.** Fix \(\eta>0\). If all positions are beyond
\((s+\eta)N\) and \(|B_N|=o(\sqrt N)\), then
\[
     \mathbb E\!\left[
       1_{\{\widehat S_N<s\}}
       \operatorname{TV}\big(\mathcal L(\xi_N\mid Y_N),\pi_N\big)
                   \right]\longrightarrow0 .                    \tag{PS1}
\]
There is no contiguity requirement on the tested positions.
The estimate is uniform over the prescribed sets of each such
size. It compares with the original, possibly correlated, sign
law.

Here is the stronger estimate from which this follows. There is
an absolute constant \(A_0\) in the sufficiently weak window.
If \(\limsup|B_N|/\sqrt N\le b<\infty\), then for each fixed
\(\gamma>A_0 b\), writing \(F_N=\{D_N(s)>\gamma\}\),
\[
 \mathbb E\!\sum_z\left|
   \Pr(\xi_N=z,F_N\mid Y_N)
        -\pi_N(z)\Pr(F_N\mid Y_N)\right|\longrightarrow0 .       \tag{PS2}
\]
The conclusions allow an arbitrary deterministic sequence of
sets, with all other hypotheses fixed. In particular (PS2)
does not require \(F_N\) to be determined by the scalar.

### A strengthened signed increment estimate

First use terminal dyadic grids and the width interpolation
\(\widehat X_N\) in [CM §3](check-contact.md). For reals
\(h<r\) replace the event \(F_N\) temporarily by the weight
\[
 H_N=f_0(\widehat X_N|_{[0,s]})
                   G(\max_{s\le u\le t}\widehat X_N(u)) ,
\]
with the same cutoffs as in (CC3). For \(z\) in the set of
possible tested tuples put
\(m_z=(T_q)_*(1_{\{\xi_N=z\}}H_N\nu_N)\).
When \(r-h>A_0 b\), at a common level
\(j_s=\lceil Js/t\rceil+\lceil N^{2/3}\rceil\),
\[
 \sum_z\sum_{j=j_s}^{J-1}\sum_{I\in\mathcal D_j}
                   |m_z(I^+)-m_z(I^-)|=o(1).                   \tag{PS3}
\]
We detail the changes in the proof of (CC4), because a general
bounded weight depending on an intervening word need not permit
the Fourier argument.

Choose a large absolute \(D\) and put
\[
    L=\lceil D(|B_N|+\log_2(2+N))\rceil,\qquad K=\lceil A L\rceil .
\]
Choose \(A_0>100(A+1)D\), enlarging it if necessary. At all
tested levels \(j\), the earliest defining cut \(j-K-2\) is
after the width time of \(s\), with all the later cuts still
before the terminal level \(J\). In particular the past cutoff
is known at each of them. For a path of nonzero weight, the
unweighted density at level \(j\) reaches the heavy threshold
\(e^{h\sqrt N}2^{40K}\) outside probability
\(O(N^2e^{-c(r-h)\sqrt N})\) by (F14), since its maximum is
at least \(r\sqrt N\) and \(40K\log2\le(r-h)\sqrt N/2\)
eventually. This applies uniformly under bounded drift by
AC §8 or directly by the proof of (F14).
The light-cell charge, summed over \(z\), has **no** number
of tuples factor: the indicators partition the input.
Likewise take the same first-good-cut assignment for all \(z\)
since it tests only the unweighted input law. The total no-good
contribution summed over levels is at most \(C_\epsilon N2^{-c_5 L}\).

In an assigned mixture use the two scalar bins of (CC5) and
subdivide additionally by the exact symbolic length of its cut
word \(w\). The latter has only \(O(1+N)\) possibilities.
The requested coordinates already inside \(w\) give a factor
of zero or one depending only on the component. Those still
ahead form the **same** tuple test on the common conditional
input throughout this subclass, precisely because \(|w|\) is
fixed there. Thus the freezing argument costs the same per
unit of mass as before.

At the box \(U\) of length \(\lfloor(1-2\delta)k\rfloor\)
in (AC4), a further part of the test has become a zero-or-one
factor depending on \(U\). In estimating the squared box transform
this factor is simply discarded. No digit of the free middle
is conditioned on. The last requested coordinates give a
single deterministic multiplier of modulus at most one on the
residual tail, independent of \(U\), of both frozen ends and of
the variable horizon \(n\) in (CC6). The proof of that maximal
estimate allows this multiplier: it multiplies each restricted
Fourier integral and never has to be differentiated. This is
also valid for tested digits far beyond the measurement horizon.
The weighted (AC4) therefore holds with its same powers. The
squared offset average subsequently uses the unweighted
conditional law, and the preceding component-only factors are
allowed by (F1) on each pair.

Consequently at one level and for each fixed tuple the assigned
part costs at most \(C'(1+N)^{C'}2^{-\sigma' L}\) for a fixed
absolute \(\sigma'>0\). More precisely the two scalar bin counts
and the extra length grouping give a factor
\(O((1+N)^2 T^{2\zeta})\) per cut, with \(T=2^k\) and
\(0<\zeta<\min(0.1,\sigma/4)\) as in (CC6). The other losses
are fixed powers of \(k\) independent of the tests, and the
bin-freezing error is summed by mass. The polynomial exponent
can therefore be taken absolute. Taking \(D\) large enough
before \(A_0\) pays for the \(2^{|B_N|}\) tuple choices and
all \(O(N)\) levels. This verifies (PS3).

### Separating the selected coordinates from the coarser cell

Let \(U_N(y,z)\) be arbitrary real tests of modulus at most one,
and let \(U_N^s(y,z)\) average them arithmetically over the
descendants of the level-\(j_s\) cell in their first argument.
Telescoping (PS3) gives
\[
   \mathbb E H_N U_N(Y_N,\xi_N)
       =\mathbb E H_N U_N^s(Y_N,\xi_N)+o(1).                   \tag{PS4}
\]
The same equality holds with a fresh independent tuple of law
\(\pi_N\). As in (CC7) the coarse cell, with vanishing probability
of error, can be computed from the first \(sN+o(N)\) signs.
We next justify replacing the actual tuple by the fresh one on
the right of (PS4), despite the dependence of the weight on
the later path.

Couple two samples independently conditional on all the signs
**outside** the union \(V_N\) of the \(\lceil C_1\log N\rceil\)
neighborhoods of the tested positions, where \(C_1\) is large.
This set has at most \(O(\sqrt N\log N)\) positions. We claim
that their normalized cost paths differ uniformly by
\(o_{\Pr}(1)\). To see this, use the bounded martingale
approximation for \(R_i-(\chi_N-h_N)i\) and the corresponding
one for the centered width costs, with the same uniform Hölder
constants as in AC. Work on two-sided paths and keep the
entire earlier past in the conditioning. Enlarge \(V_N\) by a
further \(C_1\log N\) digits in the future direction. The sums
of the martingale differences over the enlarged deterministic
set up to any index through \(C_2N\) have maximal \(L^2\)
norm \(O((\sqrt N\log N)^{1/2})\) on **each marginal**, by
orthogonality and the maximal inequality. At all other indices
the martingale differences on the two paths differ by
\(O(N^{-3})\) by agreement of the recent past, taking \(C_1\)
large enough. The deterministic drifts cancel. These facts prove
the claim, and hence the same claim for the width interpolation.
All estimates are on the two original marginals; a martingale
property of the conditional resampling is unnecessary.

Thus replacing \(H_N\) by its conditional expectation given
the outside changes it by \(o(1)\) in \(L^1\), by boundedness,
continuity, path tightness and the coupled estimate. The coarse
cell estimator is already measurable there because of the
fixed margin \(\eta\). Finally the law of the tuple given the
outside differs from \(\pi_N\) in total variation by \(o(1)\),
uniformly over the tuple sets and almost surely over the outside.
Indeed merge overlapping neighborhoods. In each merged interval
take the span of the tested positions, leaving the two buffers.
The spans and intervening exterior pieces are ordered blocks
separated by at least \(C_1\log N-O(1)\) signs. Repeated relative
mixing bounds the joint likelihood relative to the product by
factors \((1\pm C e^{-c C_1\log N})^{O(1+|B_N|)}=1+o(1)\).
The same comparison applies to each marginal and passes to
infinite exterior pieces by increasing finite windows. This
proves the replacement in (PS4).

### From cutoffs to total variation

It follows by duality that (PS2) holds with \(1_{F_N}\)
replaced by each such weight \(H_N\). Approximate the event
\(\max_{[0,s]}X-\max_{[s,t]}X>\gamma\) under the limiting
Brownian law by finite linear combinations of these product
cutoffs. For example first clip the two maxima to a large compact
range, partition the past maximum into narrow bins and test the
future maximum just below the lower endpoint minus \(\gamma\).
Smooth both tests with sufficiently small margins. The strict
slack \(\gamma>A_0 b\) allows \(r-h>A_0 b\) throughout.
The boundary has zero probability by the independent past
and future increment maxima at \(s\), each with a continuous
law. The width interpolation differs from \(X_N\) by
\(o_{\Pr}(1)\), so the resulting \(L^1\) approximation carries
over to the finite experiments. In the original event this
difference of the two maxima is taken with positive part,
immaterial since \(\gamma>0\). Nondyadic terminal grids transfer
by the finer-mesh boundary estimate in CM after (CC8), uniformly
for the bounded tests in (PS4). This proves (PS2).

When \(b=0\), send \(\gamma\downarrow0\). The positive but
small-deficit event has vanishing limiting probability as
\(\gamma\downarrow0\): use the joint convergence of the two
maxima and their maximizing time, with no atom at \(s\).
Also \(1_{\{S_N<s\}}-1_{\{\widehat S_N<s\}}\to0\) in probability.
The latter indicator is determined by the cell, giving (PS1).

## 3. Simultaneous tests and the sharp order of a fresh block

**Simultaneous form.** In (PS1) one may take the maximum over
a deterministic family \(\mathcal B_N\) satisfying
\[
      \log(2+|\mathcal B_N|)+
                  \max_{B\in\mathcal B_N}|B|=o(\sqrt N).         \tag{PS5}
\]
In particular this covers all contiguous blocks of length
\(o(\sqrt N)\) through a fixed multiple of \(N\), and all
subsets of that range of size \(o(\sqrt N/\log N)\).
The observing cell can determine which member is tested.

Here are details for that assertion. Increase \(L\) in (PS3)
to \(D\) times the sum in (PS5) in bits plus \(D\log_2(2+N)\),
rounded up. At each **fixed** positive gap \(r-h\) the
light-cell bound still pays even for the entire family, since
its exponent is a fixed positive multiple of \(\sqrt N\).
The assigned and unassigned bounds also sum over the family.
Thus one can use \(U_N(y,x|_{B(y)})\) with a separate chosen
set at each terminal cell. On the right of (PS4) generate
a uniform dummy terminal descendant conditional on the coarse
cell. This determines the set and test. Use the same dummy
scheme when testing fresh signs.

For the resampling argument choose the coarse cell estimator
from a deterministic prefix of length \(sN+o(N)\). Given this
prefix and the dummy choice, the tested positions are fixed.
The estimates for deleting their neighborhoods hold uniformly
conditioned on that prefix. Indeed the conditional future law
relative to the stationary future lies between two fixed
positive constants by the Gibbs property. Its pair of independent
resamples given the exterior of the removed set is therefore
dominated by a fixed multiple of the corresponding unconditional
resampled pair. This follows by multiplying the two bounded
likelihoods and dividing by their conditional mean on the
exterior. The cumulative log costs and widths on each suffix
change by \(O(1)\) on attaching the preceding prefix, relative
to costs and widths computed on the suffix alone, by bounded
distortion. Use the martingale estimate in §2 on these suffixes.
To apply it to a one-sided pair, supply a stationary past
conditionally on each future on the respective marginals.
Different pasts can cost at most a bounded additional error
outside the enlarged set by summable variations, attenuated
by the distance from the first symbol.
The common initial prefix cancels, and the bounded slopes
transfer the estimate to the width interpolation. It suffices
here to use Lipschitz cutoffs of the two maxima. The relative
mixing comparison for the separated spans holds also after
conditioning on the prefix, since the tested spans have a fixed
linear margin and the estimate is uniform in exterior values.
Consequently (PS4) still permits replacement by the corresponding
fresh tuple for each dummy choice. Taking the optimizing set and
sign of the discrepancy at each observed cell proves the maximum
assertion by the same duality argument.

### A block starting at a fixed interior fraction

Let \(0<a<t\). Take a contiguous block starting at a deterministic
position \(i_N=aN+o(N)\), of length \(m_N\ge1\).
Write \(V_N(Y_N)\) for its posterior distance in total variation
from its stationary marginal \(\pi_N\). For short blocks,
\[
 \begin{array}{ll}
  m_N=o(\sqrt N):&
     \mathbb E[1_{\{\widehat S_N<a\}}V_N]\to0,\\
  m_N\to\infty,\quad m_N=o(\sqrt N):&
     V_N-1_{\{\widehat S_N>a\}}\to0\text{ in }L^1 .
 \end{array}                                                     \tag{PS6}
\]
For long blocks,
\[
              m_N/\sqrt N\to\infty
        \quad\Longrightarrow\quad V_N\to1\text{ in }L^1 .        \tag{PS7}
\]
The second assertion of (PS6) holds because on
\(\{\widehat S_N>a+\eta\}\) the whole block is decoded with
vanishing error by (CC1) or (AC15), and its maximum stationary
word mass is at most \(0.51^{m_N}\). Use (PS1) with \(s<a\)
for the first assertion and let the margins vanish using
atomlessness of \(S\). In (PS7) one may restrict to an initial
part of the block still much longer than \(\sqrt N\) and of
length \(o(N)\). The posterior log loss of that block is
bounded above by the loss for the whole prefix through it,
which is tight on the scale \(\sqrt N\) by (F17). Thus with
probability tending to one the sampled block belongs to a set
of at most \(e^{o(m_N)}\) high-posterior words, with the
length in this estimate referring to the retained part.
Their stationary mass tends to zero. Total variation can only
increase on returning to the full block.

### At the square-root scale

Let \(m_N/\sqrt N\to b\in(0,\infty)\), and write
\(K^{a,t}_u\) for the law (CC11), or the drifted version (CC14),
of the normalized prefix loss conditional on a last maximum at
\(u\). For \(x>0\) let \(F^{a,t}_u(x)=K^{a,t}_u([0,x])\).
For inequalities below the notation \(\le_* \) means that the
positive part of left minus right tends to zero in \(L^1\).
Then with \(h_*=\chi_*\) the entropy at the limiting critical point,
\[
    F^{a,t}_{\widehat S_N}(h_* b)
          \ \le_* V_N
          \ \le_* F^{a,t}_{\widehat S_N}(A_0 b).                \tag{PS8}
\]
In particular the sub-square-root conclusion on the undecoded
side does not extend to any fixed positive multiple of \(\sqrt N\).
No equality of the two constants in (PS8) is asserted.

For the upper bound, (PS2) says the contribution with
\(D_N(s)>\gamma\) is already a multiple of the reference distribution
up to vanishing mean total variation. The complementary contribution
costs at most its full conditional probability. That probability
differs by \(o_{L^1}(1)\) from
\(F^{s,t}_{\widehat S_N}(\gamma)\) by (CC11)–(CC14) and the
uniform maximal comparison (F17). Indeed the two normalized
deficits differ by \(o_{\Pr}(1)\) at a fixed fraction, and a
positive level has no limiting atom. Send \(s\uparrow a\)
and \(\gamma\downarrow A_0 b\). The limiting kernels are weakly
continuous in these parameters, including at \(u=a\) where
the standardized meander minimum over an interval reaching
zero tends to zero. Thus bounded convergence in law gives
the claimed upper comparison.

For the lower bound take \(0<c<h_*\). At each observed cell
the set of block words with posterior mass at least \(e^{-c m_N}\)
has cardinality at most \(e^{c m_N}\). Its stationary marginal
mass tends to zero uniformly over all such sets: by the bounded
Gibbs discrepancy and the uniform centered maximal estimate,
the sampled negative log word probability divided by \(m_N\)
converges in probability to \(h_*\). Compare with any intermediate
level \(c<c'<h_*\). Every sampled prefix through the block
with log loss at most \(c m_N\) belongs to that high-probability
block set after restriction. By (F17), path tightness and the
same conditional kernel comparison its conditional probability
of passing this prefix test differs in \(L^1\) by \(o(1)\)
from \(F^{a,t}_{\widehat S_N}(cb)\). Send \(c\uparrow h_*\).
For \(u<a\), the law in (CC11) or (CC14) gives strictly positive
mass to each nonempty open subinterval of \((0,\infty)\).
Since \(\Pr(S<a)>0\), the lower bound in (PS8) is already
nontrivial there for every \(b>0\).

## 4. A strong converse for Hamming reconstruction

Fix \(0<a\le t\) and \(k=\lfloor Na\rfloor\). A list
\(\mathcal L_N(Y_N)\) contains candidate words of length \(k\).
It may be chosen arbitrarily at each measured cell. Let \(d_H\)
count sign disagreements.

**Theorem PH.** If the list size is at most \(e^{o(\sqrt N)}\),
then for every \(\eta>0\)
\[
 \Pr\left\{\min_{w\in\mathcal L_N(Y_N)}
        \frac{d_H(w,Z_k)}{N}
       <\frac{(a-\widehat S_N)_+}{2}-\eta\right\}\longrightarrow0 .
                                                                  \tag{PS9}
\]
A single estimate, choosing the more likely sign at each
coordinate of the posterior, attains the random benchmark
\((a-\widehat S_N)_+/2\) up to \(o_{\Pr}(1)\). Thus a sub-square-root
advice budget cannot improve the normalized distortion by any
fixed positive amount, even with arbitrary jointly coded advice
or adaptive questions answered by bits.

In particular at criticality and \(a=t\), the optimal expected
number of errors is \(Nt/4+o(N)\), even though the whole-prefix
conditional entropy is only \(O(\sqrt N)\) at the matching
precision \(l=\chi Nt\). The running-maximum ambiguity occupies
a macroscopic fraction of positions. Its apparent randomness on
short tested subsets coexists with strong dependence across
those positions.

**Proof.** For any deterministic sign prediction on \(m\)
consecutive positions, there is a uniform \(c_1>0\) such that
under the stationary sign law
\[
      \Pr\{|d_H/m-1/2|>u\}\le 2e^{-c_1 u^2 m},
                            \qquad u>0.                         \tag{PS10}
\]
Indeed twice the deviation in the number of matches is a
signed sum of the input signs with deterministic coefficients
in \(\{-1,1\}\). Each sign has mean zero by reflection.
Reveal the block in order. The change in the conditional
expectation of the remaining sum at a revelation is bounded
by a constant, since the change for a sign \(l\) steps ahead
is \(O(e^{-cl})\) by uniform relative mixing. The martingale
bounded-differences inequality proves (PS10).

For fixed \(s<a\) and fixed \(\eta_1>0\) with \(s+\eta_1<a\),
partition the positions from \((s+\eta_1)N\) through \(k\)
into consecutive blocks of lengths \(m_N\to\infty\),
\(m_N=o(\sqrt N)\) with \(\log|\mathcal L_N|=o(m_N)\),
leaving fewer than one block at the end. On each block test
whether **any** listed prediction violates the tolerance in
(PS10). Under a fresh input on the block, independently of the
list, the chance is at most \(2|\mathcal L_N|e^{-c_1u^2m_N}\).
By (PS1) the measured chance of this failure together with
\(\widehat S_N<s\) tends to zero, uniformly over the blocks.
Average over the blocks and apply Markov. On this event, outside
probability \(o(1)\), all listed predictions have mismatch
fraction \(1/2+O(u)+o(1)\) over the tested suffix. No union
bound over the blocks or independence between them is needed.
Apply this conclusion for a fixed fine grid of \(s\)'s, taking
the first one above \(\widehat S_N\) when needed. Send the grid
spacing, \(\eta_1\) and \(u\) to zero. This proves (PS9).

For attainment, at every fixed \(s<a\) on
\(\{\widehat S_N>s\}\) the posterior of the prefix through
\(sN\) gives its true value with vanishing error by (CC1)
or (AC15). The signwise conditional minimizer has expected
Hamming error there no greater than the prefix decoder, since
the event is determined by the cell. Thus its normalized
mismatch on these positions tends to zero on the event.
Use a finite grid again, together with the two-sided suffix
estimate just proved. The probability of a maximizer at a
grid boundary is zero. This proves attainment, and boundedness
gives the mean assertion using \(\mathbb E S=t/2\) for zero
drift. A decoder with \(b_N\) binary answers, even chosen
adaptively given the cell and earlier answers, has at most
\(2^{b_N}\) possible decoded words there. Independent decoder
randomness can be fixed first. This proves the advice claim.

### The conditional covering exponent

For \(0\le\delta<a/2\), \(0<\beta<1\), let
\(C_N(Y_N;\delta,\beta)\) be the minimum number of radius
\(\lfloor\delta N\rfloor\) Hamming balls covering posterior
mass at least \(\beta\) in the observed cell. Then
\[
 \frac{\log(1+\log C_N(Y_N;\delta,\beta))}{\log N}
      -\frac12\,1_{\{\widehat S_N<a-2\delta\}}
                       \longrightarrow0\quad\text{in probability}. \tag{PS11}
\]
On the complementary strict side one ball suffices with
probability tending to one. On the displayed strict side
even stretched exponential lists below the square-root exponent
capture vanishing posterior mass.

For the upper bound, the conditional information of \(Z_k\)
is tight on the \(\sqrt N\) scale when \(a<t\), by (F17).
For \(a=t\) with \(\delta>0\) predict a shorter prefix
\(a' N\) exactly for some \(a-2\delta<a'<a\), appending
constant signs thereafter. The terminal error exceeds the
allowed budget with exponentially small probability by (PS10).
For \(a=t,\delta=0\) use the matching precision
\(l_N=\chi_N Nt+O(\sqrt N)\) here and below. In this last
case tightness follows from (F17) and
\((-\log W_{Z_k}-l_N)_+=O_{\Pr}(\sqrt N)\).
Retaining all prefixes with posterior probability at least
\(\exp(-N^{1/2+\eta})\) therefore covers mass tending to one
in probability, using the shorter prefix when indicated.
This proves the upper exponent. On the strict one-ball side
use the attainment result in (PS9), or the unscaled exact
posterior success for \(\delta=0\). On
\(\{\widehat S_N<a-2\delta-\eta\}\), even an optimal list of
size \(\exp(N^{1/2-\eta_1})\), \(\eta_1>0\), succeeds with
vanishing probability by (PS9). Its conditional mass therefore
tends to zero there in probability. Remove the margins using
atomlessness to obtain (PS11).

### At a fixed square-root budget

Write \(Q_N(Y_N;R,\delta)\) for the maximum covered posterior mass
with at most \(\lfloor e^{R\sqrt N}\rfloor\) balls of radius
\(\lfloor\delta N\rfloor\), \(R>0\). If \(0<\delta<a/2\), then
for every \(0<s<a-2\delta\) there is \(C_s=C(s,a,\delta)<\infty\)
with
\[
 F^{a-2\delta,t}_{\widehat S_N}(R)
       \ \le_* Q_N(Y_N;R,\delta)
       \ \le_* F^{s,t}_{\widehat S_N}(C_s R).                   \tag{PS12}
\]
For \(\delta=0,\ a<t\) the limit comparison is the exact
\(F^{a,t}_{\widehat S_N}(R)\) by (CC12) and its list consequence;
the upper bound in (PS12) also holds at \(\delta=0,\ a=t\).

For the lower bound take the most probable prefixes through
\(a'N\) with \(a-2\delta<a'<a\), appending constant signs as
above. The lost posterior mass has vanishing expectation by
(PS10), while the exact list masses have the conditional
comparison in CM. Let \(a'\downarrow a-2\delta\).
For the upper bound choose \(s+\eta_1<a-2\delta\) and \(u>0\)
so that \((a-s-\eta_1)(1/2-u)>\delta\). Take blocks of
length \(\lceil b\sqrt N\rceil\) with \(b=2R/(c_1 u^2)\).
Replace (PS1) in the proof of (PS9) by (PS2) with
\(\gamma=2A_0 b=C_s R\). The fresh-block probability of any
listed violation tends to zero exponentially in \(\sqrt N\).
Hence on \(\{D_N(s)>\gamma\}\) the whole list has probability
\(o(1)\) of succeeding, by averaging the failed block fraction
as before. Apply this to the cellwise optimal list.
The conditional probability of the complementary event is
\(F^{s,t}_{\widehat S_N}(\gamma)+o_{L^1}(1)\) by the same
posterior comparison as for (PS8). This proves (PS12).

In particular **no bounded multiple of \(\sqrt N\) nats in
worst-case advice suffices for success tending to one at any
fixed distortion \(\delta<a/2\)**. Indeed the deficit at any
fixed positive \(s<t\) has an unbounded positive tail. Any
diverging multiple suffices even for exact recovery at
\(a<t\), and at \(a=t\) with the matching precision specified
above. These statements are about the size of the message
alphabet. The distinction from message entropy is substantive.

### Entropy cost and the dependence among unresolved signs

Suppose an auxiliary discrete message \(M_N\), with arbitrary
dependence on the sign input and observed cell, permits a
Hamming error at most \(\delta N\) with probability tending
to one. For \(s\in(0,a-2\delta)\) as in the upper proof,
\[
 \liminf_N \frac{H(M_N\mid Y_N)}{\sqrt N}
     \ \ge\ C_s^{-1}\,
       \mathbb E\!\left[
          \max_{0\le u\le t}X(u)-\max_{s\le u\le t}X(u)
                    \right] >0.                                \tag{PS13}
\]
Indeed the messages of conditional probability at least
\(e^{-R\sqrt N}\) give at most \(e^{R\sqrt N}\) decoded words
per cell. By the proof of (PS12) they can succeed only with
vanishing probability on \(D_N(s)>C_sR\). Thus the lower limit
of the tail probability of \(-\log\Pr(M_N\mid Y_N)/\sqrt N\)
at \(R>0\) is at least the Brownian deficit tail at \(C_sR\).
Integrate by Fatou. This bound applies to a deterministic decoder,
which suffices since choosing the best reconstruction given
the cell and message cannot reduce success.

Conversely, at \(a<t\) the conditional entropy of the entire
prefix, divided by \(\sqrt N\), tends to the expected Brownian
deficit at \(a\), by (CC1) or (AC15). Exact recovery with this
order of **unconditional** message entropy is possible when the
encoder also knows the measured cell. Send the rank of the true
word in decreasing posterior order, breaking ties by a fixed
ordering. Its logarithm is at most the sampled conditional
information. Group ranks by integer part of their logarithm:
there are \(O(N)\) possible groups, and a group with integer
part \(j\) has at most \(e^{j+1}\) choices. Thus rank entropy
exceeds the expected log rank by at most \(O(\log N)\).
For positive distortion one may instead use a shorter prefix
through \(a'>a-2\delta\) as in (PS12), with \(a'<t\), and
then send \(a'\downarrow a-2\delta\) for the upper bound.
At the exact endpoint \(a=t\) and matching precision the
prefix entropy is again \(O(\sqrt N)\) by (F17) and the square
maximal bounds, so the same order is attainable there.
This yields a square-root **entropy** threshold, while the
worst-case reliable budget must grow faster.

Finally, denote the entropy of a distribution on the discrete
alphabet by \(H\), in nats. At each observed cell put
\[
 T_N(Y_N)=
   \sum_{i\le k}H(\mathcal L(x_i\mid Y_N))
                      -H(\mathcal L(Z_k\mid Y_N)).
\]
This is the total correlation in that posterior, the relative
entropy from the joint posterior to the product of its marginals.
Then
\[
 \frac{T_N(Y_N)}{N}
       -(\log2)(a-\widehat S_N)_+
                        \longrightarrow0\quad\text{in }L^1 .    \tag{PS14}
\]
Indeed beyond the estimated maximum by a fixed linear margin
the one-sign posterior approaches the fair law by (PS1).
Before it by such a margin the whole prefix has sampled posterior
approaching one by (CC1) or (AC15). Use finitely many grid times
and entropy continuity for a binary vector, then remove the
margins as in (PS9). The joint entropy divided by \(N\)
vanishes in mean by the cited estimates, also at \(a=t\)
with general \(o(N)\) excess log precision since the expected
positive width overshoot is then \(o(N)\). This proves (PS14).
At \(a=t,\ d=0\) the mean total correlation per requested
sign tends to \((\log2)/2\).

For growing contiguous blocks with length \(m_N\to\infty\),
\(m_N=o(\sqrt N)\), starting at an interior \(aN+o(N)\),
the entropy of the block posterior divided by \(m_N\)
differs from \(h_*1_{\{\widehat S_N<a\}}\) by \(o_{L^1}(1)\).
Indeed on the later side of the maximum (PS1) compares its
law with the stationary one. The entropy difference is at
most the binary entropy of the variation distance plus
\(m_N\log2\) times that distance, by a maximal coupling.
On the earlier side the same bound applies to a point mass by
prefix recovery. The stationary block entropy is
\(m_N h_N+O(1)\) by the Gibbs estimate. Thus a genuinely positive
entropy per unresolved sign is seen by every sub-square-root
block, even as the entropy per sign of the full posterior
vanishes.

## 5. The complete exponential Rényi spectrum of the finite posterior

The posterior entropy transition has a different dimension
signature when the order is below one. In this section
\(\psi,\phi\) are the sign-mass and first-width potentials at
the **limiting critical experiment**; \(P\) denotes full-shift
pressure in nats per sign. In particular
\(P(\psi)=0\), \(\int(\psi-\phi)d\nu_*=0\).
At finite \(N\) use the current parameters and write the analogous
objects with an additional \(N\) when needed. Avoiding ambiguity
with the Rényi order, denote the initial chart by \(p\).

Fix \(0<a\le t\), \(k=\lfloor Na\rfloor\), and for an observed
cell \(y\) let \(\pi_{N,y}(w)=\Pr(Z_k=w\mid Y_N=y)\). Define
\[
 Z_N(q,y)=\sum_{w:\pi_{N,y}(w)>0}\pi_{N,y}(w)^q,\qquad
                 L(q)=P(q\psi+(1-q)\phi).
\]
At order zero this counts words of positive posterior probability.

**Theorem PR.** Throughout the bounded drift window, including
fixed criticality, uniformly in the initial chart and grid position,
\[
 \frac1N\log Z_N(q,Y_N)\longrightarrow
 \begin{cases}
       aL(q),&0\le q<1,\\
       0,&1\le q<\infty.
 \end{cases}                                                     \tag{PS15}
\]
For each fixed order and positive tolerance the exceptional
probabilities decrease exponentially for all sufficiently
large \(N\). Thus convergence holds almost surely in any common
coupling of the experiments and in every finite moment.
The limit is simultaneously valid at all orders almost surely
by monotonicity, continuity and countable approximation.

In particular
\(N^{-1}H_q(\pi_{N,Y_N})\to aL(q)/(1-q)>0\) for \(0\le q<1\),
whereas the limit is zero for every \(q\ge1\), including Shannon
and min-entropy. The logarithmic partition sum has a jump of
second derivative at one, since
\[
               L(q)=\tfrac12v^2(1-q)^2+O((1-q)^3).
\]
The Shannon scale, the dimension describing all compatible
microscopic prefixes, and the distortion covering scale of §4
therefore differ in this **same** sequence of finite experiments.
The exact scalar at the fixed critical point still has an
almost sure inverse.

### The two widths in the upper estimate

We first record a sign which matters even at \(a=t\).
Put \(Q(q)=P(q\psi)\), and let \(\lambda_q\) and \(\gamma_q\)
be the Gibbs laws of \(q\psi+(1-q)\phi\) and \(q\psi\),
respectively. For the current weak parameters one has, for
each fixed \(0\le q<1\),
\[
 -\int\phi\,d\lambda_q\le-\int\phi\,d\gamma_q
             <\chi,\qquad
       Q(q)-L(q)<(1-q)\chi .                                   \tag{PS16}
\]
Here all three terms use the same parameters. The strict gap
remains bounded away from zero for fixed \(q<1\) near a fixed
positive limiting strength.

For a direct verification take one-sided potentials given by the
successive left ratios of \(2^{-|w|}N_1(w)\) and
\(A(w)=N_2(w)/N_1(w)^2\) in [the cut formula](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md).
Their sums have uniformly bounded discrepancies from log
cylinder masses and widths. They give the same pressure and
integrals here. At small strength, in a fixed Hölder norm,
\[
 \begin{split}
  \psi&=-\log2+\epsilon^2 U+O(\epsilon^3),\\
  \phi&=\log r+\epsilon^2(-1-2U+V)+O(\epsilon^3),\\
  U(x)&=x_0\sum_{j\ge1}2^{-j}x_j,\qquad
  V(x)=\tfrac12 x_0\sum_{j\ge1}2^{-3j}x_j .
 \end{split}                                                     \tag{PS17}
\]
Indeed the first column and the leading plane have first
perturbations (F6). The first row acting on the first column
contributes \(\epsilon^2 x_0\sum_{j\ge1} r^j x_j\).
The leading two-minor row has diagonal entry \(r(1-\epsilon^2)\)
and its coefficient at \(e_0\wedge e_2\) is
\(x_0\epsilon r^{5/2}/\sqrt2\). Multiplying by the corresponding
plane perturbation and dividing by \(r\) gives
\(\frac12\epsilon^2 x_0\sum_{j\ge1}r^{3j}x_j\).
Subtract twice the first log ratio and use \(r=1/2+O(\epsilon^2)\).
Uniform geometric contraction in the small complex neighborhood
gives the Taylor errors in a common Hölder norm, enlarging the
symbolic contraction constant slightly if necessary.

The mixed pressure derivative
\(\partial_q\int\phi\,d\gamma_q\) is the asymptotic covariance
of \(\psi,\phi\) under \(\gamma_q\), by differentiating the
simple leading Gibbs eigenvalue. The bounded Hölder expansions
above and continuity of the pressure Hessian give uniformly
for \(0\le q\le1\)
\[
 \partial_q\int\phi\,d\gamma_q
 =\epsilon^4\left(-2\sum_{j\ge1}4^{-j}
                  +\tfrac12\sum_{j\ge1}16^{-j}+o(1)\right)
 =\epsilon^4(-19/30+o(1)).
\]
Only equal shifts contribute in the fair-sign limit since the
earliest sign in an unequal-shift product occurs once. Integration
in \(q\) and convexity in the coefficient of \(\phi\) give (PS16),
the last inequality by the tangent bound at \(q\psi\).

At the limiting critical point \(L(1)=L'(1)=0,\ L''(1)=v^2>0\).
By convexity, \(L(q)>0\) and \(L'(q)<0\) on \([0,1)\).
The equilibrium law \(\lambda_q\) thus has positive entropy
surplus
\[
       h(\lambda_q)+\int\phi\,d\lambda_q
                               =L(q)-q L'(q)>0.                 \tag{PS18}
\]
These strict inequalities persist for the moving laws at each
fixed \(q<1\). The support of each normalized chart is the
full unit interval in the window considered here: the
positive-strength critical point is strictly above the upper
connectivity threshold, and the parameters converge to it.

### A regularity lemma for the tilted input

For each fixed \(q<1,\ q\ge0\), the projection
\(\sigma_p=(T_p)_*\lambda_q\) in every chart has a density \(f_p\)
satisfying for some \(c,C>0\)
\[
    \int f_p^{1+c}\le C,\qquad
    |\{y\in[0,1]:f_p(y)\le z\}|\le C z^c,\quad 0<z<1.           \tag{PS19}
\]
The constants may depend on the order and limiting strength,
uniformly over the current parameters for all sufficiently large
\(N\). Conditioning the future input on any earlier word costs
only uniform factors by the Gibbs property.

We give details of the change of input, since the Fourier
theorem for the actual sign law alone would not be enough.
The heavy-cell inequality (AC1) also holds for \(\lambda_q\),
with this input used for **all** probabilities in the cuts.
Here are the checks on its hypotheses and proof.

1. The log-ratio potentials just used have variations at
   \(j\) common signs bounded by \(C\epsilon^2\,0.52^j\),
   using the minor contractions and the \(O(\epsilon)\)
   off-diagonal rows. The same estimate, up to a fixed factor,
   holds after normalization to a probability kernel. Indeed
   the distortion of each iterated transfer weight over two
   tails with \(j\) common signs is bounded in log by
   \(\sum_{l\ge j} C\epsilon^2\,0.52^l\). Applying this to
   iterates on the constant function gives that variation for
   the positive leading eigenfunction, and the normalized
   potential follows. It differs uniformly from \(-\log2\)
   by \(O(\epsilon^2)\).
   In particular the one-step probabilities in both directions
   tend uniformly to \(1/2\). To see this also for the
   continuation direction, the density of the continuation
   after a word \(w\), relative to the stationary law, is the
   normalized product of these kernel weights for prepending
   \(w\). Its log oscillation is \(O(\epsilon^2)\). For two
   words with a common final \(j\)-word, the log ratio of the
   two continuation densities has oscillation
   \(O(\epsilon^2\,0.52^j)\) by canceling the common suffix.
   Since both densities integrate to one, this is also a
   bound on the absolute log ratio. These are precisely the
   freezing and bounded-likelihood requirements in F and AC.
2. The coarse congestion argument of AC §6, using only the
   small overlap and the near-half widths, gives the near-one
   small-ball estimate (B2) for this law and its reversal by
   the one-step bounds. It applies to every chart, finite
   truncations at the scales used in the cut estimate, and
   conditional continuations. In (F11), Gibbs domination of
   the free halves conditioned on their buffers still holds,
   and the Plancherel estimate for the mixed scalar phase uses
   just this interval estimate on each half, including the
   reversed half. Thus (F11) holds for \(\lambda_q\).
3. The derivative test (F8) uses only the positive lower
   probability of the indicated fixed-length subcylinders.
   The conditional tail replacements in (F1) now have error
   \(O(0.52^j)\) instead of \(O(0.51^j)\). The inequalities
   in §4 of F hold with this rate by decreasing the auxiliary
   exponent \(\beta\) if necessary. In (AC2) the likelihood
   replacement on at least \(ak/4-O_\epsilon(1)\) common digits
   still costs \(O_\epsilon(T^{-0.2})\) because
   \(\tfrac14 a\log_2(1/0.52)>0.2\). Freezing on a third of
   the box has the stated slack as well. Thus the annulus
   proof, including (AC4), is unchanged. The rest of AC uses
   (F1) on the common future, Gibbs domination, the single-step
   bounds and counting. The sole diagonal contribution is
   compared to the retained word upper bound. This proves
   the asserted version of (AC1), including positive \(B<1\).

Apply it with \(J\) now the target grid level, \(K=\lceil AL\rceil\),
and \(L=\lfloor c_0J\rfloor\) for sufficiently small \(c_0>0\).
By (PS18), off an event of probability \(O(e^{-c_1 J})\)
the word stopped at \(J-K-2\) satisfies
\(\lambda_q[w]\le e^{-c_2 J}W_w\). Indeed its possible lengths
are between fixed positive multiples of \(J\), and the Gibbs
log mass-to-width sum has strictly negative mean; the small
positive exponential tilt in the pressure gives exponential
deviations, uniformly by (PS18). Retain precisely those words
meeting the bound. Take \(c_0\) small enough that
\(e^{-c_2 J}2^{40K}\le e^{-c_2J/2}\).
All light cells together cost at most \(O(e^{-c_2 J/2})\)
by counting the cells intersecting the unit interval.
The discarded input costs its own exponentially small mass.
Consequently for some \(\tau>0\),
\[
      \sum_{I\in\mathcal D_J}
         |\sigma_p(I^+)-\sigma_p(I^-)|\le C2^{-\tau J}.         \tag{PS20}
\]
Dyadic conditional densities therefore converge in \(L^1\)
to \(f_p\) with this order of error. Their increments have
supremum \(O(2^J)\), so interpolation and summation give the
first bound in (PS19). Translation of a level-\(J\) dyadic
step density by \(h\) costs at most \(C2^J|h|\) in \(L^1\).
Taking \(2^J\) comparable to \(|h|^{-1/2}\) proves an
\(L^1\) translation modulus of positive power for \(f_p\).
Averaging that modulus within cells gives a uniform dyadic
approximation rate, possibly with smaller positive exponent
\(\tau'\), for every affine probability copy of \(f_p\) at
scales bounded above and away from zero.

For the lower tail use a density maximizer as in
[the gap estimate](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/interior.md),
here with only positive \(L^1\) approximation order. Let
\(E=\{y\in[0,1]: f_p(y)\le z\}\) have positive length and
choose a closed interval \(D\subset[0,1]\) maximizing
\(|E\cap D|/|D|^\alpha\), where \(\alpha<1\) will be sufficiently
close to one. A maximum exists by continuity and uniform decay
of the ratio at small lengths. Rescale \(D\) of length \(R\)
to \([0,1]\). The normalized length \(g\) on its portion of
\(E\) satisfies \(g(I)\le |I|^\alpha\) there.
The point at the center of \(D\) has a code by full support.
Stopping it at width \(R/5\) gives a word \(w\) whose hull
is inside \(D\) with width between \(0.49 R/5\) and \(R/5\).
By Gibbs comparison the full measure dominates a constant
times \(\lambda_q[w]\) times an affine copy of the unconditional
continuation law in the descendant chart. Denote its probability
density in the rescaled coordinates by \(f\).

We have \(\int f\,dg\ge1/2\) uniformly if \(\alpha\) is
sufficiently close to one. Indeed the integral of a dyadic
density increment at level \(j\) against \(g\) is bounded by
\(C2^{(1-\alpha)(j+1)}2^{-\tau' j}\). Sum the tail uniformly
when \(1-\alpha<\tau'/2\); passing to the density is valid since
each particular \(g\) has a bounded Lebesgue density. On any
fixed finite partition the cell masses of \(g\) tend uniformly
to the cell lengths as \(\alpha\uparrow1\), by their upper
bounds summing to arbitrarily close to one. This proves the
claim. Consequently \(z\ge c\lambda_q[w]/R\ge c'R^{D_0-1}\)
for some fixed \(D_0>1\), by the lower one-step probabilities
and the width bounds. Since \(|E|\le R^{1-\alpha}\), the
second part of (PS19) follows.

### Very small actual cell masses seen from length

For every \(\eta>0\) there is \(c_\eta>0\) such that in any
chart, for any conditional continuation of the actual sign input,
\[
 \left|\bigcup_{\substack{I\text{ of mesh }\delta\\
                \sigma^{\rm sign}(I)<\delta^{1+\eta}}}
                      (I\cap[0,1])\right|
                  \le C_\eta\delta^{c_\eta},\qquad 0<\delta<1 . \tag{PS21}
\]
Here \(\sigma^{\rm sign}\) denotes its scalar distribution.
Choose a **fixed** \(q'<1\) sufficiently close to one.
By the Gibbs property, on every word of depth at most
\(C_0(1+\log(1/\delta))\),
\(\nu_N[w]\ge c_\eta\delta^{\eta/2}\lambda_{q'}[w]\).
Indeed the difference of the two log potentials and the
pressure change are bounded by \(C(1-q')\), with all constants
uniform near the limiting parameters. Take \(C_0\) larger than
the maximum stopping-depth coefficient at width \(\delta/8\).
For a full grid cell \(I\subset[0,1]\), all these stopped
cylinders meeting its middle half \(I'\) lie inside \(I\).
Thus its actual probability is at least
\(c_\eta\delta^{\eta/2}\sigma^{q'}_p(I')\), with another uniform
factor for conditioning. If it fails the test in (PS21), at
least half the length of \(I'\) has \(q'\)-density at most
\(C_\eta\delta^{\eta/2}\) by Markov. Apply (PS19) at \(q'\)
and add the two partial cells. This proves (PS21) without
assuming absolute continuity of the actual sign projection.

### Proof of the pressure formula

Let \(r=e^{-l}\) denote the terminal mesh, \(I(y)\) its cell,
\(\mu=(T_p)_*\nu_N\), and \(\sigma=(T_p)_*\lambda_q\).
In this calculation all pressures and input laws use the current
parameters. Define the cell-constant function
\[
    U_q(y)=\sum_{|w|=k}
      \left(\frac{\nu_N\{Z_k=w,\ T_p(x)\in I(y)\}}{r}\right)^q ,
\]
using zero for a null term also at order zero. At the sampled
cell
\[
 Z_N(q,Y_N)=U_q(Y_N)(\mu(Y_N)/r)^{-q}.
\]
By (F14), the bounded drift and the maximal inequality,
\(\log(\mu(Y_N)/r)=o(N)\) with exponentially small exceptions
at each fixed linear tolerance. In particular any union of
cells of exponentially small total length has exponentially
small actual probability: split off the cells with logarithmic
density exceeding half that exponential rate times \(N\).

Each word contributes to at most \(2+W_w/r\) cells.
By concavity, for \(0\le q<1\),
\[
 \int_{\mathbb R} U_q(y)\,dy
 \le C\sum_w\nu_N[w]^q (W_w^{1-q}+r^{1-q})
 \le C'\big(e^{kL(q)}+e^{kQ(q)-(1-q)l}\big).
\]
By (PS16) the second exponent is smaller by a fixed multiple
of \(N\), even at \(a=t\), for large \(N\).
Markov followed by the cell transfer gives the upper bound.

For the lower bound, call a word wide when
\(W_w/r\ge e^{c_0N}\), with a small constant \(c_0>0\).
By (PS16), the width deviation bound for \(\lambda_q\)
shows that the other words have exponentially small total
\(\lambda_q\)-mass. Fix a small \(\eta>0\). For wide words set
\(\delta_w=r/W_w\) and \(z_w(y)=(y-a_w)/W_w\) in the chart
restriction of AC. Write \(f_w(y)\) for the mass of the
relative cell of mesh \(\delta_w\) containing \(z_w(y)\)
under the actual conditional continuation, divided by
\(\delta_w\). Define \(g_w(y)\) analogously with the
\(\lambda_q\)-conditional continuation. Discard pairs \((w,I)\)
if
\[
      f_w(I)<\delta_w^\eta,\qquad\text{or}\qquad
      g_w(I)> e^{\eta N}.
\]
The total discarded \(\lambda_q\)-probability is exponentially
small. Indeed for the first test, (PS21) bounds the length in
the relative unit interval by \(C_\eta\delta_w^{c_\eta}\);
Hölder with (PS19) gives a positive power also for its conditional
\(\lambda_q\)-probability. For the second test, cell averaging
preserves the uniform \(L^{1+c}\) bound by Jensen. Sum the
conditional estimates against the word masses. Include all
non-wide words in the discarded set.

The discarded contribution to \(\sigma(I)/r\) has exponentially
small \(L^1(dy)\) norm. Outside a union of cells of exponentially
small length it is thus at most \(e^{-c' N}\) for some
\(c'=c'(\eta)>0\). By (PS19), for any \(0<\eta'<c'\),
outside another such union the full \(\sigma(I)/r\) is at
least \(e^{-\eta' N}\) on \([0,1]\). For the latter assertion
apply the lower-tail estimate to at least half of each bad
full cell and include the two partial cells in the exception.
On the remaining cells the retained pairs satisfy
\[
  \sum_{\rm kept}\frac{\lambda_q[w]}{W_w}
       \ \ge\ e^{-\eta N}
              \sum_{\rm kept}\frac{\lambda_q[w]}{W_w} g_w(I)
       \ \ge\ \tfrac12 e^{-(\eta+\eta')N}.
\]
Moreover \(\delta_w\ge r\) and
\(\lambda_q[w]\asymp e^{-kL(q)}\nu_N[w]^q W_w^{1-q}\).
Consequently
\[
  U_q(I)\ \ge\
       \sum_{\rm kept}\left(\frac{\nu_N[w]}{W_w} f_w(I)\right)^q
     \ \ge\ c \exp\big(kL(q)-q\eta l-(\eta+\eta')N\big).
\]
The same argument counts genuinely positive terms at \(q=0\).
Transfer the exceptional unions to the sign law and take
\(\eta,\eta'\) arbitrarily small in that order. Pressure
continuity proves (PS15) for \(0\le q<1\).

For \(q>1\), the partition sum is at most one and dominates
the \(q\)-th power of the sampled prefix probability. Its
sampled log loss is \(o(N)\) outside exponentially small
exceptions by (F14), its conditional version, the bounded
martingale deviations and the width upper overshoot estimate
at \(a=t\). At \(q=1\) the partition sum is exactly one.
The Shannon entropy divided by \(N\) tends to zero by the
order-\(q\) upper bounds as \(q\uparrow1\) and monotonicity
of Rényi entropy. This completes the proof.

## 6. The exact critical fiber at a singular typical reading

Keep a **fixed critical** experiment and a fixed initial chart \(p\).
Now sample a single exact \(y\) from \(\mu=(T_p)_*\nu\).
This is a singular law of dimension one. The usual exact posterior
is a point mass almost surely. The following spectrum instead
describes the *whole geometric fiber*, including codes of zero
conditional probability. In particular it cannot be obtained
by taking powers of that point mass.

Write
\[
   \mathcal W_n(y)=\{w:|w|=n,\ y\in T_p([w])\},\qquad
   c_w=\frac{\nu[w]}{W_w(p)},\qquad
   \mathcal Z_n(q,y)=\sum_{w\in\mathcal W_n(y)}c_w^q .
\]
All powers are well-defined at every real order. Use the symbolic
metric \(e^{-|x\wedge x'|}\). Let \(q_-<0\) be the negative
root of \(L(q)-qL'(q)=0\), and put \(\alpha_*=-L'(q_-)\).

**Theorem PX.** For \(\mu\)-almost every exact \(y\),
simultaneously for every real \(q\),
\[
 \lim_{n\to\infty}\frac1n\log\mathcal Z_n(q,y)
    =\begin{cases}
       -q\alpha_*,&q\le q_-,\\
       L(q),&q_-\le q\le1,\\
       0,&q\ge1 .
     \end{cases}                                                 \tag{PS22}
\]
On the same full set, for every \(0<\alpha<\alpha_*\) the
set
\[
   E_y(\alpha)=
       \{x:T_p(x)=y,\ \lim_n -n^{-1}\log c_{x|_n}=\alpha\}
\]
has Hausdorff and packing dimensions both equal to
\[
       L(q)+q\alpha,\qquad -L'(q)=\alpha,\quad q_-<q<1.          \tag{PS23}
\]
One may restrict to histories generic for the corresponding
\(\lambda_q\) in this lower bound. The zero level has
dimension zero and includes the sampled history almost surely.
Both endpoint levels have dimension zero and contain Cantor
sets, as proved in §7.
There are no levels outside \([0,\alpha_*]\).

Thus the nonnegative part of (PS22) is exactly the limiting
finite-posterior partition exponent (PS15) per prefix symbol.
For example at the matching horizon, the count of compatible
codes down to symbol depth \(n\) has exponential rate \(P(\phi)>0\)
at almost every true reading. This persists at an exact reading
whose unique probability-bearing history can be recovered there.
The earlier [exact posterior spectrum](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/multifractal.md)
uses a different measure and assumes strict entropy surplus.

### Location of the negative endpoint

From (PS17), uniformly for bounded \(q\),
\[
     L''(q)=\epsilon^4(V_0+o(1)),\qquad
     V_0=\sum_{j\ge1}(3\cdot2^{-j}-2^{-3j}/2)^2>0 .
\]
Indeed the second derivative is the asymptotic variance of
\(\psi-\phi\) and the pressure Hessian varies continuously
near the fair law. Since \(L(1)=L'(1)=0\), integration gives
\(L(q)-qL'(q)=\epsilon^4(V_0(1-q^2)/2+o(1))\) on \([-2,1]\).
The derivative of this expression is \(-qL''(q)\); consequently
there is exactly one negative root there and \(q_-\to-1\)
as strength decreases. Convexity rules out further negative
roots. The entropy surplus is positive on \((q_-,1)\).
Consequently (PS19)–(PS20) hold for all the laws \(\lambda_q\)
on any compact subinterval \(J\subset(q_-,1)\), uniformly
there. Indeed the potentials have the same small oscillation
and variation bounds for \(-2\le q\le1\) and the needed surplus
has a strictly positive minimum on \(J\). The perturbative
negative order is used only for a Gibbs input, with no negative
powers of cell probabilities.

### Traces simultaneously in the order

The challenge is evaluating projected densities at the *singular*
sampled law and at all orders. We give the details. For each
\(d<1\) the measure \(\mu\) is carried by a countable union
of sets on each of which its restriction obeys
\(\rho(I)\le C_\rho |I|^d\) on every interval \(I\).
Indeed (F14) and the centered maximal bound give summable
probabilities of a sampled dyadic mass exceeding \(2^{-dj}\)
at level \(j\). Restrict to the sets where all later sampled
cells have the bound, adjusting the constant for the finite
initial segment and covering each interval by at most two
dyadic cells of comparable size. It is enough to prove the
following almost everywhere statements for each such \(\rho\),
taking \(d\) arbitrarily close to one as required.

For any chart \(p'\) and nested mesh of lengths
\(r_02^{-j}\), \(1/2\le r_0\le1\), let \(f_j^q\) be the cell
densities of \((T_{p'})_*\lambda_q\). Uniformly over charts
and grid translations,
\[
 \left\|\sup_{q\in J}|f_{j+1}^q-f_j^q|\right\|_1
                          \le C2^{-c j}.                       \tag{PS24}
\]
For a single order this follows from the translation estimate
after (PS20). For uniformity, \(|\partial_q\log\lambda_q[w]|
\le C(1+|w|)\). To verify the derivative bound, use the
normalized transfer kernel for \(\lambda_q\); its log has
uniformly bounded derivative in the Hölder norm by the simple
eigenfunction perturbation on \(J\). The product for prepending
\(w\), divided by its value at a fixed tail, has bounded
Hölder norm by distortion and is bounded below. Its log
derivative is bounded by summing the variations of the
differentiated log kernel. Integrate against \(\lambda_q\),
whose derivative as a functional on Hölder functions is bounded
by the same eigenprojection perturbation. Restoring the value
at the fixed tail gives the asserted linear bound.

Approximate any tested cell by all cylinders of depth
\(\lceil C_3 j\rceil\) contained in it. The missed mass,
uniform in \(q\), is negligible to order \(2^{-4j}\) by
the near-one interval bound at the two endpoints, choosing
\(C_3\) large; the cylinder diameters are \(O(0.51^{C_3j})\).
Thus for \(|q-q'|\le1/j\)
\[
   |f_j^q-f_j^{q'}|\le Cj|q-q'| f_j^{q'}+C2^{-3j}
\]
on the common bounded support range. A \(1/j\) net first
gives \(\|\sup_{q\in J} f_j^q\|_1\le C(1+j)\).
Use a second net of mesh \(2^{-b j}\) with \(b>0\) less than
the single-order approximation exponent. Summing the
single-order bound on this net and using the last two estimates
for its interpolation error proves (PS24).

A nonnegative function constant on level-\((j+1)\) cells has
its \(\rho\)-integral bounded by \(C C_\rho 2^{(1-d)j}\)
times its length integral. The supremum in (PS24) is such
a function, bounded by \(C2^j\). Consequently for \(d\)
close enough to one there is \(p_1>1\) such that
\[
     \int\left(\sup_{q\in J,\,j\ge0} f_j^q\right)^{p_1}d\rho
                              \le C C_\rho .                   \tag{PS25}
\]
Indeed the \(p_1\)-powers of the increments in (PS24) cost
at most \(C C_\rho 2^{(1-d+p_1-1-c)j}\); sum the norms
and include the bounded initial level. The functions converge
uniformly in \(q\) for almost every such \(y\), with
exponentially small tail. More explicitly one can take
\(d>1-c/4,\ p_1<1+c/4\) and an almost sure tail
\(O_y(2^{-c j/4})\) by Markov and summation in \(L^1\).

The limits on the original chart at \(y\in(0,1)\) are positive
simultaneously. Take \(0<\zeta<c/4\). If a level-\(j\)
density is below \(2^{-\zeta j}\) at some \(q\), the same
holds up to a fixed factor at a member of the \(1/j\)
net by the cell comparison. By (PS19) the union of these
bad cells has length exponentially small in \(j\), even
after counting the net and including the two partial cells.
Choose \(d\) still closer to one so this estimate transfers to
\(\rho\) with summable errors. The uniform approximation tail
above is then eventually smaller than half the lower bound.
This gives a strictly positive minimum in \(q\) for each
such typical \(y\): take any sufficiently large fixed \(j\)
after both eventual estimates start. Denote the root limits by
\(f^q(y)\). The endpoints have zero \(\rho\)-mass.

### Lifts of the tilted laws to an exact fiber

For each \(q\in J\) take any subsequential weak limit \(\Pi_{q,y}\)
of \(\lambda_q\) conditioned on shrinking nested dyadic cells
through \(y\). Compactness gives existence. Its support lies
in \(T_p^{-1}(y)\) since any cylinder image missing \(y\)
eventually misses the cells. For each word \(w\), apply (PS25)
in the descendant chart \(\bar w p\) on the grid induced by
the root grid after affine rescaling. Start that grid at the
first root mesh at most \(W_w\); the new initial relative
mesh is between \(1/2\) and 1. Write \(F_w(y)\) for the
supremum of all these relative densities over \(j,q\), evaluated
at \(y_w=(y-a_w)/W_w\). The rescaled measure obeys the interval
bound with coefficient \(C_\rho W_w^d\), and hence
\[
    \int F_w^{p_1}\,d\rho\le C C_\rho W_w^d,\qquad
    \Pi_{q,y}[w]\le
          \frac{C\lambda_q[w]}{W_w f^q(y)}F_w(y).               \tag{PS26}
\]
The second assertion follows from the upper Gibbs comparison
of the conditional input against the unconditioned continuation,
before passage to any subsequential limit. The first integral
also bounds \(\int F_w d\rho\) by \(C C_\rho W_w^d\) via
Hölder on the support enlarged by \(O(W_w)\), which has
\(\rho\)-mass \(O(C_\rho W_w^d)\).

For any fixed cylinder test and positive tolerance, words
whose empirical means differ from the \(\lambda_q\)-mean
by more than the tolerance have total \(\lambda_q\)-mass
\(O(e^{-c' n})\) at depth \(n\), uniformly on \(J\), by the
small real pressure tilt. Use one fixed completion to compute
the empirical means. For a \(1/n\) net in \(q\), each exceptional
word is exceptional at the nearest net member with half the
tolerance for \(n\) sufficiently large, and its mass changes
by bounded factors. By (PS26) the \(\rho\)-integral of the
sum of \(\lambda_q[w]F_w/W_w\) on these exceptional words,
summed over the net, is at most
\[
       C C_\rho (1+n)e^{-c'n} (0.49)^{-(1-d)n}.
\]
For the words with \(F_w>e^{\eta n}\) the same estimate holds
with \(c'\) replaced by \((p_1-1)\eta\), by the first bound
in (PS26). Choose \(d\) close enough to one for each fixed
test and tolerance. This is allowed since each such family
of restricted measures carries the entire \(\mu\) up to a
null set. The exponent \(p_1>1\) is fixed once \(J\) is fixed.
Sum in \(n\), then take the countable collection of tests,
rational positive tolerances and a compact exhaustion of
\((q_-,1)\). For \(\mu\)-almost every \(y\) the resulting
numerator series are finite uniformly in \(q\) on each compact
interval. The positive denominator in (PS26) now gives,
simultaneously for each \(q\), for \(\Pi_{q,y}\)-almost every \(x\),
\[
 \begin{split}
  &x\text{ is generic for }\lambda_q,\qquad
      -n^{-1}\log c_{x|_n}\to -L'(q),\\
  &\liminf_n -n^{-1}\log\Pi_{q,y}[x|_n]
                        \ \ge\ L(q)-qL'(q).                    \tag{PS27}
 \end{split}
\]
Indeed the numerator contains \(\lambda_q[w]/W_w\),
comparable to \(e^{-nL(q)}c_w^q\), and \(\limsup n^{-1}\log F_w\le0\).
This reasoning uses countable tests on the scalar line before
choosing a limit lift at each \(q\). No simultaneous choice of
versions of conditional probabilities on a Lebesgue null set
is assumed.

### Completing the exact pressure and dimension argument

The upper bound on each central pressure follows without
choosing a lift. For any fixed order,
\[
 \int\mathcal Z_n(q,y)\,d\rho(y)
   \le C_\rho\sum_{|w|=n} c_w^q W_w^d
   \le C_q C_\rho e^{nL(q)}(0.49)^{-(1-d)n}.
\]
Take \(d\uparrow1\), using Markov and summation. This proves
the almost sure upper bound first at rational orders and then
at all real orders by the common Lipschitz bound on
\(n^{-1}\log\mathcal Z_n\), since \(|\log c_w|\le Cn\).
On the other hand (PS27) gives at every sufficiently large
\(n\), for each fixed \(q\in(q_-,1)\), at least
\(\exp(n(L(q)-qL'(q)-o(1)))\) distinct realized words with
\(-n^{-1}\log c_w=-L'(q)+o(1)\). One can first fix any small
tolerance and use at least half of the lift, then decrease the
tolerance. This proves equality on the central interval,
including the endpoints by continuity.

For \(q>1\) the inequality
\(\mathcal Z_n(q,y)\le\mathcal Z_n(1,y)^q\) gives the zero
upper exponent. A true sampled history satisfies
\(n^{-1}\log c_{x|_n}\to0\) by criticality, giving the lower
bound. At \(q<q_-\), use
\(\mathcal Z_n(q,y)\le\mathcal Z_n(q_-,y)^{q/q_-}\).
This gives \(-q\alpha_*\) since \(L(q_-)=q_- L'(q_-)\).
The lower bound follows by taking orders \(q'\downarrow q_-\)
in (PS27) and using the realized words of cost tending to
\(-L'(q')\). This proves (PS22).

For any \(\alpha\) the words of cost within \(\eta\) of
\(\alpha\) have count bounded by
\(\mathcal Z_n(q,y)e^{n(q\alpha+|q|\eta)}\). Take the
countable union of sets satisfying the tolerance from a
given depth onwards. Their upper box bounds give the packing
upper bound after \(\eta\downarrow0\), and outside the displayed
range the optimized exponent is strictly negative.
The lower local dimension in (PS27) and the mass distribution
principle give the Hausdorff lower bound in (PS23). In the
same manner **any** address satisfying the limiting cost at
an endpoint has that level's zero-dimensional upper bound.

The geometric cost can also be changed. For a strictly positive
Hölder cost \(\Lambda\) with cylinder scales comparable to
\(e^{-S_n\Lambda}\), the generic subset for the given
\(\lambda_q\) in (PS23) has Hausdorff and packing dimensions
\[
                   \frac{L(q)-qL'(q)}{\int\Lambda\,d\lambda_q}.
\]
Use (PS27) for the lower bound and require the cylinder cost
also to be within a fixed tolerance of its mean from a given
depth onward for the upper bound. A level with such cost
control is covered at radius \(\exp(-n(\int\Lambda-\eta))\)
up to a fixed factor by the same depth-\(n\) cylinders.
This includes the scalar width cost and the second width
cost in the earlier geometric metric comparisons.

### What the two partition sums distinguish

The exact critical posterior gives mass one to a single input,
yet the geometric fiber has the positive symbolic dimension
\(L(0)=P(\phi)\) for almost every reading under the singular
law itself. Indeed (PS23) gives this lower bound at \(q=0\)
and (PS22) bounds the upper box dimension of the entire fiber.
At the same reading, (PS15) for deterministic successive grids
and (PS22) therefore give equal nonnegative partition exponents
per prefix symbol, even though the measures on words are quite
different. The negative branch of (PS22) is asserted only for
the geometric weights \(c_w\), since arbitrarily small cuts of
a cylinder by a finite grid can distort negative powers of
posterior probabilities.

## 7. Both endpoints occur, even with exact empirical statistics

For almost every exact critical reading under its **actual**
singular distribution, the fiber contains a Cantor set of histories
generic for \(\nu=\lambda_1\), and another Cantor set generic for
\(\lambda_{q_-}\). They realize the endpoints \(0,\alpha_*\),
respectively. Thus even prescribing every limiting finite-word
frequency of the actual stationary law leaves continuum many
possible histories at almost every sampled scalar, despite
almost sure inversion.

The construction switches between successive interior tilts.
A transient at the beginning of a new extension could otherwise
dominate all previously chosen digits. We first control that
transient quantitatively.

### Uniform extension estimate

Fix one interior tilt \(q\), finitely many cylinder tests and
a positive tolerance. Say a code is good from \(m\) if every
prefix of length \(l\ge m\) has test averages within the
tolerance of their \(\lambda_q\)-means. Use its periodic
completion to make this a prefix test. Changing the completion
costs \(O(1/l)\) per fixed test. In the chart \(p\), there is
an exceptional set \(B_m(p)\) such that every lift in (PS26)
outside \(B_m(p)\) assigns mass at least \(3/4\) to these good
codes. For all \(d\) sufficiently close to one and every
interval-bounded \(\rho\) as in §6,
\[
                 \rho(B_m(p))\le C C_\rho e^{-c m}.            \tag{PS28}
\]
Constants are uniform in the chart for the fixed tests,
tolerance and order. We consider only points of the unit hull.

Indeed the integral of the numerator in (PS26) summed over
the failing words at all \(l\ge m\) is at most
\(C C_\rho e^{-c_0 m}\) by the deviation and trace estimates
used for (PS27). The root limit has a quantitative lower tail
\[
         \rho\{y\in[0,1]: f^q(y)<e^{-\beta m}\}
                             \le C C_\rho e^{-c_1m}
\]
for sufficiently small fixed \(\beta>0\). Approximate at
dyadic level \(m\). Integrating the remaining variation
using (PS24) gives an exponentially small error even after
Markov at threshold \(e^{-\beta m}\). Cells with density
below \(2e^{-\beta m}\) have exponentially small length by
(PS19), transferred to \(\rho\) by taking \(d\) close to one.
Choose \(\beta<c_0/2\). Markov for the numerator at the
same threshold with a sufficiently small constant proves (PS28).
These sets can be defined directly by the countable density
and word-sum tests. The null exceptions for trace convergence
and positivity may be included as well.

Now use two fixed interior orders \(q,q'\), the second with
its own tests and tolerance, and a fixed \(0<\xi\le1\). For
a word \(w\) of length \(n\), call the next chart bad if
\[
            y_w\in B_{\lceil\xi n\rceil}(\bar w p)
\]
for the tests of \(q'\). In (PS26) for \(q\), integrate
\(F_w\) over this bad event against \(\rho\).
By (PS28) in the rescaled chart the event has mass at most
\(C C_\rho W_w^d e^{-c\xi n}\). Hölder and (PS26) therefore give
\[
             \int_{\rm bad} F_w\,d\rho
                   \le C C_\rho W_w^d e^{-c'\xi n}.
\]
Multiplying by \(\lambda_q[w]/W_w\), summing over words and
taking \(d\) sufficiently close to one gives a summable bound
in \(n\). After fixing the root point and dividing by its
positive denominator, every such lift for \(q\) assigns
probability tending to zero to a bad next chart at depth \(n\).
This is a statement about the next **normalized** value of
the same exact scalar. All pointwise assertions can be made
at the starting chart and every descendant with that value
in its hull. There are only countably many descendants, and
passage through their fixed affine maps preserves the
interval-bound exponents. Only countably many orders, tolerances
and pairs are needed below.

### Concatenating the lifts

Choose either endpoint \(q_0\in\{q_-,1\}\) and a sequence
of interior orders \(q_j\to q_0\), \(j\ge1\). At step \(j\)
use the first \(j\) cylinder tests in an enumeration, tolerance
\(1/j\), and prescribe that at the next step the threshold be
\(m_{j+1}=\lceil n_j/j\rceil\) after a chosen block of length
\(n_j\). Start on the full-measure set above. A first lift
for \(q_1\) has probability at least \(3/4\) of being good
from some finite \(m_1\), by (PS27). In a subsequent chart the
same statement with its prescribed threshold holds by (PS28)
and the choice of the preceding word.

At each node the current lift is nonatomic by (PS27), since
the interior surplus is positive. For all sufficiently large
\(n_j\), the good codes whose next chart passes the required
test have mass at least \(1/2\) by the two-order estimate.
Choose \(n_j\) sufficiently large that there are two distinct
such prefixes, with \(n_j\ge j^2\) and
\(n_j\ge j(1+\sum_{i<j}n_i)\). The lengths may be chosen
separately on the finitely many current nodes. Each chosen
prefix realizes the target in its closed hull, and the next
normalized scalar has the good-start property. Repeat on both
children. Every infinite branch represents the original scalar
because the nested hull widths tend to zero. The map from
binary branches to the resulting codes is continuous and
injective, so the set is a Cantor set.

For each fixed cylinder test, the end-of-block averages tend
to the \(\lambda_{q_0}\)-mean by continuity of Gibbs measures,
the growing terminal block ratio and vanishing test
tolerance. Within the next block, prefixes shorter than
\(m_{j+1}\) change the previous average by \(O(1/j)\).
Longer prefixes are already controlled by the new test.
Boundary changes of the finitely supported observable cost
only a constant per block. This proves genericity at **all**
lengths, and continuity of \(\psi-\phi\) gives the asserted
limiting costs. Both endpoint levels in (PS23) therefore have
dimension exactly zero and cardinality continuum.

## 8. Resolving the singularity at Rényi order one

For this section take \(0<a<t\), and write
\(K^{a,t}_s\) as in §3. Put
\[
       \Psi_s(z)=\int e^{zu}\,dK^{a,t}_s(u),\qquad z\in\mathbb C .
\]
The earlier exponential spectrum loses the fluctuations on the
scale of the entropy itself. On a shrinking order window, uniformly
on every bounded disk in \(z\), in the mean of the supremum,
\[
          Z_N(1-z/\sqrt N,Y_N)-\Psi_{\widehat S_N}(z)
                       \longrightarrow 0 .                     \tag{PS29}
\]
For complex orders the power uses the real logarithm of each
positive mass and omits null words. The same convergence holds
for every fixed derivative in \(z\). At a real \(z\ne0\), this
identifies \(H_{1-z/\sqrt N}/\sqrt N\) up to \(o_{\Pr}(1)\)
with \(z^{-1}\log\Psi_{\widehat S_N}(z)\). The value at zero
is the conditional mean in the limiting kernel.

To see this, the left partition sum is exactly the conditional
exponential moment of \(L_N^*=-N^{-1/2}\log\pi_{N,Y_N}(Z_k)\).
This cost has uniformly bounded exponential moments of every
fixed positive order for sufficiently large \(N\). In fact
(F14) and its conditional form give unnormalized errors bounded
in tail by \(C(1+N)^2e^{-cu}\), both before and after the supplied
prefix. If the prefix width has already crossed the mesh, the
conditional information in at most two cells has an exponential
tail. Thus the scaled cost is bounded above by the scaled
oscillation of \(R\) on a deterministic interval of \(O(N)\)
indices, plus the scaled positive width overshoot at \(k\)
and the scaled errors. The first two have uniform sub-Gaussian
tails up to bounded shifts, by the centered martingale bounds,
bounded drift and the strict interior margin. The errors have
the asserted exponential moments after scaling by \(N^{-1/2}\),
as seen by splitting the tail integral at \(C'\log N\).
The kernels \(K_s^{a,t}\) have the same moment boundedness,
since the meander minimum is bounded by its endpoint and the
drift tilt is bounded in parameter. Apply (CC12)–(CC14) by
truncation, then take a finite net on each disk and bound
derivatives in mean on a larger disk. This proves (PS29)
and the derivative assertion by Cauchy's integral formula.

There is a strict failure of interchange of two limiting
procedures. At fixed criticality, for \(s<a\),
\[
       \lim_{z\to+\infty}z^{-2}\log\Psi_s(z)
                    =\tfrac12 v^2(a-s);
\]
for \(s\ge a\) the limit is zero. This follows from (CC11):
the two Gaussian exponents in the tail combine to
\(-u^2/(2v^2(a-s))\), up to \(O_s(\log(2+u))\).
Integration against \(ze^{zu}\) gives the formula by completing
the square, or by using upper and lower quadratic exponents
arbitrarily close to that coefficient. Thus the sequential
limit in law, first \(N\to\infty\) in (PS29) and then
\(z\to+\infty\) after taking log and dividing by \(z^2\), is
\(\tfrac12v^2(a-S)_+\). At any fixed smaller order \(1-\lambda\),
first taking \(N\to\infty\) in
\(\log Z_N(1-\lambda,Y_N)/(N\lambda^2)\) and then letting
\(\lambda\downarrow0\) gives the larger deterministic value
\(\tfrac12v^2a\) by (PS15). In the other direction, for
each fixed \(q>1\), \(H_q/\sqrt N\to0\) in probability.
Indeed \(Z_N(q)\le1\) and monotonicity of Rényi entropies
bounds the limsup of the normalized entropy by the near-one
comparison at \(z<0\), followed by \(z\to-\infty\). Every
limiting kernel has essential infimum zero, so this last
upper bound decreases to zero.

### Averaging the partition sum before taking the logarithm

For any \(\lambda_N\downarrow0\) with \(\lambda_N\sqrt N\to\infty\),
still at an interior fraction and even under bounded drift,
\[
       \frac{\log\mathbb E Z_N(1-\lambda_N,Y_N)}{N\lambda_N^2}
                    \longrightarrow \tfrac12 a v^2 .           \tag{PS30}
\]
Here the arithmetic average lies **inside** the logarithm.
This is compatible with the random coefficient in the
near-one comparison above.

Write \(\lambda=\lambda_N\), \(\mathcal I=-\log\pi_{N,Y_N}(Z_k)\),
\(\ell_k=-\log W_{Z_k}\), and
\(A_k=\max_{i\le k}(R_i-R_k)\). By (F14) before and after the
prefix, and the beyond-width cell estimate, there is a
nonnegative error \(E\) with
\(\Pr(E>u)\le C(1+N)^2e^{-cu}\) such that
\[
       -R_k-B_k-E\ \le\ \mathcal I\
                      \le A_k+(\ell_k-l)_++E,
 \qquad B_k=\max_{k\le i\le C_0N}(R_i-R_k)
\]
for a deterministic \(C_0\) containing all stops. Indeed, when
the width stop is after the prefix, subtract the two running
maxima and use the zero initial value. When it is earlier,
the joint log density is \(R_k-(\ell_k-l)\) up to the indicated
error, and the initial maximum is bounded above by the maximum
through \(k\). Consequently, for every fixed \(C_1>0\),
\[
     \log\mathbb E\exp(C_1\lambda[E+(\ell_k-l)_+])
                                      =o(N\lambda^2).
\]
For \(E\) split its exponential integral at \(C'\log N\), and
use \(\lambda\log N=o(N\lambda^2)\). The positive overshoot
event has probability \(O(e^{-c'N})\) by the strict fractional
margin, and the overshoot itself is \(O(N)\).

For the upper bound, reverse the \(k\) signs, using the
reversal-invariant minor for widths and bounded concatenation
errors. This couples \(A_k\) within \(O(1)\) of
\(\max_{i\le k}(-R_i)\) under the same input law. Write \(L_N\)
for the current pressure \(L\). For any \(p>1\), on each word
\(w\) of length \(i\),
\[
 \frac{\lambda_{1-p\lambda}[w]}{\nu_N[w]}
              \asymp e^{-p\lambda R_i-iL_N(1-p\lambda)} .
\]
The Gibbs constants are uniform and
\[
 L_N(1-p\lambda)=-p\lambda\Delta_N+
                      p^2\lambda^2 v_N^2/2+O(\lambda^3)>0
\]
eventually, where \(\Delta_N=\chi_N-h_N=O(N^{-1/2})\).
Sum the likelihood comparison over the prefix-free first
crossings of \(-R_i\ge u\) through \(k\). This bounds their
probability by \(C e^{-p\lambda u+k L_N(1-p\lambda)}\).
Integrate the tail at exponent \(p'\lambda\), \(1<p'<p\);
the extra factor \(p'/(p-p')\) is fixed. Hölder with exponent
\(p'\) on \(A_k\) now bounds the limsup for
\(\log\mathbb E e^{\lambda\mathcal I}/(N\lambda^2)\)
by \(a v^2p^2/(2p')\).

For the lower bound, given the prefix, \(B_k\le C\sqrt N\)
with probability at least \(1/2\) by the conditional maximal
bound. Thus for \(p>1\)
\[
 \mathbb E e^{(\lambda/p)(\mathcal I+E)}
       \ge \tfrac12 e^{-C\lambda\sqrt N/p}
                      \mathbb E e^{-(\lambda/p)R_k}
       \gtrsim e^{-C\lambda\sqrt N/p+kL_N(1-\lambda/p)} .
\]
Apply Hölder with exponent \(p\) on \(\mathcal I\), using
the error estimate above. The liminf is at least
\(a v^2/(2p)\). Let the fixed exponents tend to one. Since
\(\mathbb E e^{\lambda\mathcal I}
=\mathbb E Z_N(1-\lambda,Y_N)\), this proves (PS30).
