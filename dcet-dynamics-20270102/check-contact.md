# Critical forecasts, checked estimates and a decoding consequence

Use the [separation and barrier chapter](fourier.md) and
[contact chapter](contact.md), denoted by F and AC respectively.
All estimates concern a sufficiently weak positive strength and
the stationary sign input. The starting chart and deterministic
translation of the scalar grid are arbitrary.

The main new result is **CM in §3**. At criticality the posterior
paths coincide through the last Brownian maximum. After it their
remaining fluctuations are independent Brownian meanders, even
against arbitrary bounded tests of the measured cell. Section 4
computes the conditional list and entropy laws, §5 adds drift and
§7 includes other observables. In particular the measured cell
explains asymptotically half the variance of the signed excess
at its matching time horizon. Sections 1, 2 and 6 check the
earlier inputs and distinguish the logarithmic and unscaled
posterior claims.

## 1. Check of the heavy increment

I find no unresolved defect in (AC1)–(AC13) with the separation
estimates in F. Here are details of the sensitive steps. The
Fourier calculation uses the earlier three-minor cut estimate and
the near-one small-ball bound as inputs. It does not require the
all-chart arcsine conclusion.

**Common-input separation.** With the plane notation of (F4),
the leading first-order digit terms in the two coordinates are
\(\epsilon\sqrt r\sum r^i x_i\) and
\(\epsilon r^{3/2}\sum r^{3i}x_i/\sqrt2\). In the second one the
initiating matrix entry is the \((0,2),(0,1)\) minor divided by
its leading diagonal value \(r+O(\epsilon^2)\). The two rates
separate the three test histories of (F9), even at \(r=1/2\).
The differentiated quotient is
\[
   1+b_{p,2}b_{x,2}-2u_{p,1}u_{x,1}+O(\epsilon^4).
\]
The higher-coordinate products in the remainder change by
\(O(\epsilon^3 H(p,q))\) by (F5). The remaining remainders come
from products of at least two of the order-\(\epsilon^2\) factors
in that differentiation, with differences of size \(O(\epsilon H)\)
in each such factor. This validates the uniformity in the small
separation \(D\) in (F9). At a restriction to one sign the new
scale difference is bounded below by
\(c|s-t|-C\epsilon\min(s,t)H(p,q)\). The new angular term is
itself comparable to \(\epsilon\min(s,t)H(p,q)\). Thus their
sum still dominates \(D\). Together with the derivative of the
projective line this allows the same three tests to be used after
every prefix. Iterating the excluded positive fraction of
subcylinders gives (F8).

In passing from the log minor \(D(w)\) of the earlier cut proof
to the scalar width factor \(A(w)\), the mixed quadratic coefficient
at the first minor changes from \(1+O(\epsilon)\) to
\(-2+O(\epsilon)\). Its magnitude is still bounded away from zero.
Only the middle segment of letters must be free in (F11).
Independence is used after domination on a **positive** interval
test there, not to compare characteristic functions of absolutely
continuous changes of measure. These facts and (F12) give the
stated (F1) for arbitrary positive scales using the derivative
sublevel bound. In particular (F1) applies separately for each
pair of parameters in the offset average, with the same future
input on both sides.

**Freezing in (AC3).** Write \(T=2^k\), \(a=1-\delta\),
\(b=1-\delta/2\), \(d=\lfloor(1-2\delta)k\rfloor\).
The diameter of the parameter cluster is \(T^{-a}\), smaller than
the depth-\(d\) box width by a power. At frequencies
\(R\in[T^{1-\eta}/2,2T^{1+\eta}]\), the near threshold
\(C_\epsilon T^{-1+2\delta+\eta}\) is wider than both the
perturbation and the oscillation within each box. Multiplication
by \(R\) gives at least order \(T^{2\delta}\). The far-pair
discard must precede any replacement of the actual phases, as in
AC. At the near pairs the degree loss is at most \(T^{5\eta}\)
up to constants since the ratio of this near threshold to a
minimum box width is \(O_\epsilon(T^{2\eta})\).

Writing \(\rho\) for the common conditional input, the scale
of the integrated squared freezing error is at most
\[
  C_\epsilon T^{5\eta} T^{1+\eta}
       T^{-0.38}\max_{|U|=d}\rho[U]
       \le C'_\epsilon T^{-0.38+2\delta+7\eta}.
\]
For the main term the free middle has length at least \(d/3\).
One can fix \(\delta\) so small that this exceeds
\(C_*\log_2(T^{3\delta})\) in (F11). With the two ends fixed
the random argument \(\xi c_* A(U)\) has size at least
\(T^{2\delta-3\eta}\). Each unit interval thus costs at most
\(C_\epsilon T^{-2\delta+3\eta}\) by (F11). The sum of squared
unit-interval suprema is \(O_\epsilon(T^{2\eta})\) by Gaussian
majorization of the transform and its derivative. This gives
(AC4) with slack.

The offset average can be frozen on the first third of \(U\):
the phase error is bounded by
\(C_\epsilon T^{\delta+\eta}0.51^{\lfloor d/3\rfloor}\).
Hence (AC4) applies before averaging the offsets, with the
unweighted box law \(\rho\). At fixed frequency, the two factors
outside that average cost
\[
     T^{-2\delta+6\eta}\max_{|U|=d}\rho[U]\lesssim
                                  T^{-1+7\eta}.
\]
After frequency integration and the near-pair count this leaves
at most \(O(T^{13\eta})\) loss. The three savings in the offset
average are \(T^{-\alpha}\) from very close pairs,
\(T^{-\gamma_0\delta/3}\) from angular or scale separation
and \(T^{-\delta/3}\) from translation separation. Taking
\(\eta\) after these exponents makes the sum over annuli
convergent with power saving. No pointwise supremum in frequency
of the offset factor is warranted or needed. The primitive of a
bounded signed child test on a bounded range of complete parents
has \(L^2\) norm \(O(1/T)\). This controls the low band in (AC2)
after smoothing, while the near-one interval bound with exponent
\(1-\eta/10\) handles the displaced boundaries.

**Suffix matching.** At a fixed prefix \(u\), a candidate prefix
\(v\) in the comparable-width list has a different last sign,
or exactly one word is empty. In the first case (F2) after
restriction has a fixed positive lower bound depending on the
strength. In the other case the scales themselves differ by a
fixed amount. Near contact after the same \(g\) further letters
therefore costs \(O_\epsilon(2^{-c_2g})\) by (F1), even for
the event that some pair of completions can touch. Indeed the
two full terminal diameters enlarge the tolerance by only a
constant times \(0.51^g\) in parent units. For the actual next
\(g\) letters this test uses the same continuation as required
in (F1).

The normalization by the mass \(M_u\) of the possible partners
is essential. By (AC7) their combined cost after dividing by
the target density is bounded in expectation, at fixed \(g\),
by \(C_\epsilon(1+g)2^{-(c_2-2\eta-\kappa)g}\), apart from
the denominator exceptions. The factor \(1+g\) counts possible
width bins for \(u\), not partner words. For (AC13) the two
denominator exceptions each cost \(2^{-\kappa g}\) times the
ancestor mass up to that same polynomial. One uses only prefixes
inside the ancestor event and **drops** its later restrictions
before (AC6). The extra Markov cost \(2^{c_1 K}\) is absorbed by
\(g\ge K/6\) when \(c_1\) is small. Thus the probability of a
rare retained event is not divided out.

**Order of cuts.** The inverse child maps on the four coordinates
have an exponential loss \(C_3^{r+1}\) after stripping \(r\)
digits. The angular coordinates in \(P_h\) contain the factor
\(\epsilon\), so (F7) controls the errors of the relative width
and endpoint with absolute constants even in the weak window.
The margin between \(b\) and \(a\) allows
\(r=(1+O(\eta))l+O(1)\), \(l\le\lambda k\), with this loss
absorbed by \(2^{-bk+ak'}\). The random phase comparison is
only against the sampled prefix widths. All matching words then
strip the **same** suffix. This gives an injection and the mass
comparison (AC9). Taking \(A\) large after \(c_1\), fixing the
number of cuts, taking \(\alpha\) small and finally \(\eta\)
small is consistent with the Fourier step above.

The existence test for a good cut goes backwards. The actual
assignment runs forwards from coarse to fine, with no test of
the target cell in the assignment. Thus each class is a union
of full cylinders at its own cut. Each coarse cube uses the
mass of the tripled cube as the common benchmark, so summation
of the (AC2) errors is bounded independently of the number of
classes. This verifies the conditioning required for (AC1).

## 2. Why the amplitude is one

At a fixed critical point use \(R_i=\log(\nu[Z_i]/W_{Z_i})\)
and the width stop \(\tau_j\) of F. Put
\(\mathcal M_j=\max_{i\le\tau_j}R_i\) and
\(D_j=\log(2^j\Pr(I_j))\). For a barrier \(y\) the surviving
measures through \(\tau_{j-K-2}\) decrease in \(j\). At the excess
threshold \(H=e^y2^{40K+1}\), a cell below half that threshold
cannot create excess at its children. On all other cells the
increase costs at most the absolute signed child difference of
the earlier surviving measure. The initial excess at \(3K+2\)
is zero. Hence (AC1) gives a total cost \(O_\epsilon(J2^{-c_0L})\).
Below surviving fraction \(2^{-L}\) the total surviving mass
is at most \(2^{-L}\). Applying these bounds to integer ceilings
of \(\mathcal M_J\) incurs only \(O(1+J)\) choices. The reverse
inequality uses at most \(2+2^J W_w\) cells at a prefix \(w\)
no later than its crossing, with \(W_w\ge0.49\cdot2^{-J}\).
This gives (F14) and then (F17) by affine restriction.

For clarity, the normalized maximum alone does not imply
unscaled success. At criticality let
\(X=vB,\ M(t)=\max_{s\le t} X(s)\),
\(M^a(t)=\max_{a\le s\le t}X(s)\) and let \(s_*(t)\)
be the unique maximizer. At mesh \(e^{-\chi Nt}\) the supplied
prefix log density divided by \(\sqrt N\) converges to \(M^a(t)\)
for \(a<t\), jointly with the unsupplied limit \(M(t)\).
For \(a=0\) the uniform error in expected normalized log density
relative to the maximum through the actual width stop is
\(O(\log(2+N)/\sqrt N)\) by integrating (F14). Replacing the
stop by \(\lfloor Nt\rfloor\) costs \(o(1)\) by the width law,
functional tightness and the square maximal bound. This is exactly
the vanishing-excess criterion of
[critical transfer §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-transfer.md).

The needed extra input is the posterior saturation theorem
[(A4)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/full-arcsine.md), only at
strict late fractions. To see the transfer, on \(s_*(t)>a\)
choose rational \(a<b<s_*(t)<t'<t\) with \(b>\theta t'\).
There is a countable such cover up to null sets. On each event
the coarse grid at time \(t'\), taken as a union of whole terminal
cells, has sampled posterior tending to one for the first
\(\lfloor bN\rfloor\) signs by (A4). The same holds for the
finer grid on this event: when a coarse posterior puts
mass \(1-\beta\) on a particular word, the expected posterior
mass on all other words after refinement is still \(\beta\).
Markov's inequality applies on the coarse event that the largest
mass exceeds \(1-\beta\), without treating the maximizer event
itself as coarse measurable. Then send \(\beta\) to zero.
On \(s_*(t)<a\) the positive limiting logarithmic loss forces
posterior probability to zero.

Thus if \(p_N(a,t)\) denotes the sampled prefix posterior,
\[
    (-N^{-1/2}\log p_N(a,t),\,p_N(a,t))
       \ \Longrightarrow\
    (M(t)-M^a(t),\,1_{\{s_*(t)>a\}}).                         \tag{CC1}
\]
This holds jointly with the path and for finite lists, uniformly
in deterministic charts and grid positions. The optimal success
equals the arcsine tail in the limit. This check of the implication
uses the earlier saturation result as stated. It is independent of
the sharper one-mesh correction in F.

## 3. What remains random after the last maximum

There is a stronger posterior conclusion. This proof uses (F14) and
the maximal-transform argument of (F30), independently of (F20).

Keep the critical sign input and set
\[
 X_N(u)=N^{-1/2}R_{\lfloor Nu\rfloor},\quad 0\le u\le t,
 \qquad S_N=\text{first maximizer of }X_N\text{ on }[0,t],
\]
using polygonal interpolation. The scalar datum \(Y_N\) is any
translated grid cell at log precision \(\chi Nt+o(N)\).
For \(0\le r\le1\) put
\[
  E_N(r)=\frac{X_N(S_N)-X_N(S_N+(t-S_N)r)}
                          {v\sqrt{t-S_N}},
 \qquad A_N=(S_N,X_N(\cdot\wedge S_N)).
\]
Set \(E_N=0\) when \(S_N=t\). Here \(v>0\) is the critical
standard deviation per square root of time in (CC1).

**Theorem CM.** For every bounded continuous function \(f\) on
\(C[0,1]\), writing \(\mathfrak m\) for the standard Brownian
meander law,
\[
 \mathbb E\left|
       \mathbb E[f(E_N)\mid Y_N]-\int f\,d\mathfrak m
       \right|\longrightarrow0 .                               \tag{CC2}
\]
The same holds after multiplying the centered test inside the
conditional expectation by any fixed bounded continuous function
of \(A_N\). In the other direction the posterior of \(A_N\)
concentrates at its sampled value in probability. Thus the
limiting conditional path consists of the decoded path through
the maximum, followed by an independent downward meander with
the remaining duration and scaling.

Concentration here is in the weak topology of paths. Formula
(CC2) is uniform over bounded scalar tests by \(L^1\) duality.
It makes no total variation claim for polygonal paths against
Brownian paths.

### Weighted signed increments in a strict excursion

First take dyadic terminal mesh \(2^{-J}\) with
\(J\log2=\chi Nt+o(N)\). Use nested grids with any common
translation. Write \(\ell_i=-\log_2 W_{Z_i}\) and let \(R(u)\),
temporarily in width units, interpolate the values \(R_i\) at
\(\ell_i\). Its slopes are bounded uniformly since individual
width costs are bounded above and away from zero and \(R_i\) has
bounded steps. Put \(\widehat X_N(s)=R(Js/t)/\sqrt N\).
The width law and path tightness give
\(\|\widehat X_N-X_N\|_\infty=o_{\Pr}(1)\), using a slightly
longer symbolic horizon for the comparison.

Fix \(0<s<t\), real \(h<r\), and a \(C^2\) nonincreasing
\(G:\mathbb R\to[0,1]\) equal to zero above \(h\) and one
below some smaller level. Use weights
\[
 H_N=f_0(\widehat X_N|_{[0,s]})\,
      G\!\left(\max_{s\le u\le t}\widehat X_N(u)\right)
      \exp\!\left(i\sum_{\ell=1}^d
                  \theta_\ell \widehat X_N(t_\ell)\right),     \tag{CC3}
\]
where \(s\le t_\ell\le t\) and \(f_0\) is continuous of modulus
at most one, vanishing unless the preceding maximum exceeds
\(r\). Set \(m=(T_q)_*(H_N\nu)\), a possibly complex measure.
For some fixed large \(C\) let
\(L=\lceil C\log_2(2+N)\rceil,\ K=\lceil A L\rceil\) as in AC,
and \(j_0=\lceil Js/t\rceil+K+5\). Then
\[
       \sum_{j=j_0}^{J-1}\sum_{I\in\mathcal D_j}
                     |m(I^+)-m(I^-)|=o(1).                     \tag{CC4}
\]

At any tested \(j\) restrict to the event at
\(h_*=j-K-2\) that \(R_{\tau_{h_*}}\le h\sqrt N\). It contains
the full nonzero weight by (CC3), since the stop is inside the
tested time interval. Use the **unweighted** denominator
\(\mu=(T_q)_*\nu\) and heavy threshold
\(2^j\mu(I)\ge e^{h\sqrt N}2^{40K}\).
On paths of nonzero weight the prefix maximum through the
level-\(j\) stop is at least \(r\sqrt N\), so the contribution of
all light cells summed over all \(j\) tends to zero by (F14).
The benchmark, phase exceptions and no-good-cut argument
(AC5)–(AC12) concern unweighted probabilities and apply verbatim,
including when \(e^{h\sqrt N}<1\), since the diagonal is still
negligible. The total unassigned cost is
\(O_\epsilon(N2^{-c_5 L})\). Thus it remains to estimate the
assigned mixtures in (AC2), now with the tail weight (CC3).

**A weighted version of (AC2).** For a cut word \(w\) at \(j-k\)
write \(T=2^k,\ k\in[L,K]\). Let \(R^{w}(u,z)\) interpolate
the future log mass-to-width sums after \(w\) in relative width
units, starting from zero. Use the actual conditional input
likelihood after \(w\) and initial chart \(\bar w q\).
Concatenation in these coordinates is exact, including between
digits. Set
\[
 B_w=N^{-1/2}\max_{Js/t\le u\le\ell_w} R(u),\quad
 C_w=N^{-1/2} R_{|w|},\quad n_w=J-\ell_w,\quad
 d_\ell=Jt_\ell/t-J .
\]
All cuts here are after \(Js/t\) and before \(J\).
Apart from a complex scalar depending only on \(w\) of modulus
at most one, the multiplier on the tail \(z\) is
\[
 G\!\left(\max\{B_w,\ C_w+
      N^{-1/2}\max_{0\le u\le n_w}R^w(u,z)\}\right)
 \exp\!\left(\frac{i}{\sqrt N}\sum_\ell\theta_\ell
                R^w((n_w+d_\ell)_+,z)\right).                  \tag{CC5}
\]
For a test time before the cut its entire value has been put
into the scalar. Later times use its value at the cut in that
scalar. These complex scalars are admissible in (AC2), since
all small-ball and benchmark estimates use absolute masses,
and (F1) is applied separately to each pair.

In a cluster of diameter \(T^{-a}\) from (AC2), subdivide
\(B_w,C_w\) into bins of size \(T^{-\zeta}\) for a small fixed
\(\zeta>0\). There are \(O((1+N)T^{2\zeta})\) subclasses since
both variables are \(O(\sqrt N)\). In each subclass the
multiplier (CC5) and the conditional tail likelihood can be
frozen on a reference word at cost \(O_\epsilon(T^{-\zeta})\)
per unit of mixture mass, taking \(\zeta<0.1\). Indeed \(n_w\)
is controlled by the scale coordinate of the cluster. Common
terminal digits control the log conditional likelihoods of
**every** further word with error \(O_\epsilon(T^{-0.2})\) by
(B1) and (F2). The corresponding log width errors are uniformly
small by (F5)–(F7) and summable geometric forgetting in the
child log widths. Matching the interpolation knots and using
the uniform slope bound proves the required uniform error for
the interpolated paths and their maxima. The number of future
digits in the path test does not enter these errors.

In the proof of (AC4) for a reference word, let \(U\) denote
the future box of depth \(\lfloor(1-2\delta)k\rfloor\).
After adjoining \(U\) the remaining weight again has the form
(CC5), with an additional scalar of modulus at most one. The
new horizon is still positive since the box costs at most
\((1+\eta)(1-2\delta)k\) bits and the initial remainder is
at least \(k-O(1)\). Freeze the chart and conditional law of
the remaining tail on the first and last thirds of \(U\), as
in (AC4). The common terminal third alone ensures that all the
remaining interpolated paths change by \(O_\epsilon(T^{-0.2})\).
Keep the new values of \(B,C,n\) unfrozen, with \(n\) in an
interval of length \(O(k)\).

To justify use of (F11) despite these unfrozen values let
\(H_n(z)=N^{-1/2}\max_{0\le u\le n}R^*(u,z)\) for the frozen
path, and \(V_n(z)\) be its exponential factor from (CC5).
Both are uniformly Lipschitz in \(n\), and \(|V_n|=1\).
With \(Q\) the frozen quotient of (F12), \(\rho\) the frozen
tail law and \(2\le B_0\le T^{3\delta}\), the needed estimate is
\[
 \sum_{|j|\le B_0}
   \sup_{\xi\in[j,j+1],\,B,C,n}
   \left|\int e^{i\xi Q(u_z)} V_n(z)
        G(\max\{B,C+H_n(z)\})\,d\rho(z)\right|^2
        \le C_\epsilon'(1+k)^4 B_0^\eta .                     \tag{CC6}
\]
The supremum in \(n\) is over the indicated interval. For
fixed \(n\), any bounded multiplier and a measurable piece
\(E\), the corresponding sum of squared suprema of its
restricted transform is \(O_\epsilon(B_0^\eta\rho(E))\)
by the quotient interval bound and Gaussian majorization,
including the derivative in frequency. Order by \(H_n\) and
split into dyadic equal-mass pieces through
\(\lceil2\log_2B_0\rceil\) generations, splitting atoms with an
auxiliary uniform variable. At each generation bound the squared
maximum by the sum of squares. Every sublevel set uses at most
one piece per generation plus an error of mass \(O(B_0^{-2})\).
The triangle inequality in the frequency \(\ell^2\) norm
therefore costs \(O((1+\log B_0)^2)\) after squaring. This works
also for every uniformly bounded function of \(H_n\) with bounded
total variation by integration over sublevels.

For the supremum over \(n\), integrate the derivative from the
left endpoint as in (F30). The extra term differentiating
\(V_n\) is another common bounded multiplier. The term
differentiating \(H_n\) uses \(V_n\partial_n H_n\) and the
bounded-variation function
\(1_{\{H_n>B-C\}}G'(C+H_n)\).
These derivatives suffice first for countably many \(B,C\)
by absolute continuity, Fubini and the vanishing derivative
almost everywhere on level sets. Pass to all \(B,C\) by
continuity of the undifferentiated transforms. The cost of the
last integration is \(O((1+k)^2)\) after squaring, proving (CC6).

Now (F11) on the free middle third of \(U\) and (CC6) give
the bound (AC4) times a polynomial in \(k\).
In the offset step one still averages the squared offsets
against the **unweighted** reference law. Indeed the
weighted (AC4) bounds the conditional squared transform
on each class of frozen ends after the offsets have been
frozen on the first third. This is precisely where the maximal
estimate matters. The remaining near-pair and smoothing steps
are unchanged by domination. Each subclass consequently has
signed-test bound \(C_\epsilon M(1+k)^{C'}T^{-\sigma}\)
for some \(\sigma>0\) independent of \(\zeta\), using the
original benchmark \(M\). Choose \(\zeta<\min(0.1,\sigma/4)\),
then \(C\) in the choice of \(L\) sufficiently large.
After summing over subclasses, adding the freezing error by
mass and summing the benchmarks, this makes the cost per grid
level \(o(N^{-2})\). The no-good-cut and light-cell costs
above finish (CC4).

### What a terminal-cell test can know

Let \(U_N\) be **any** real function of the terminal cell with
\(|U_N|\le1\), varying with \(N\). For fixed \(s\) average its
values arithmetically over all terminal descendants of the
containing cell at level
\[
                j_s=\lceil Js/t\rceil+\lceil N^{1/2}\rceil .
\]
Call the result \(U_N^s\). This level exceeds \(j_0\) eventually
for every fixed test (CC3). In each intermediate parent the
difference between its two arithmetic child averages contributes
at most the absolute child-mass difference in (CC4). Telescoping
therefore gives
\[
                     \mathbb E[(U_N-U_N^s)H_N]=o(1).           \tag{CC7}
\]
The arithmetic average is important. It does not use the true
conditional distribution of the terminal cell.

Extract any joint weak limit \(X,U,(U^s)_s\), for all rational
\(s\in(0,t)\), using tightness and countable products. For
each such \(s\), the Brownian increments after \(s\) are independent
of \((X|_{[0,s]},U^s)\). Here are details for the arbitrary
bounded tests. With high probability the level-\(j_s\) cell is
determined by a prefix through \(sN+o(N)\), in the sense of a
prefix estimator of vanishing error. Indeed stop first at width
\(2^{-j_s-\lceil N^{3/4}\rceil}\). The stopping index divided by
\(N\) tends to \(s\) in probability. Cells at this finer level
touching a coarse boundary or its two neighbors on either side
number at most \(C2^{j_s}\) over the support. By (F14) their
sampled fine-cell log density is \(O_{\Pr}(\sqrt N)\) on the
full experiment. More explicitly, remove the event of density
logarithm above \(N^{2/3}\), of probability \(o(1)\). The
remaining boundary probability is
\(\le C\exp(N^{2/3})2^{-\lceil N^{3/4}\rceil}\). Else the
stopped hull identifies the coarse cell. A deterministic length
\(sN+o(N)\) can be chosen above this stopping index with probability
tending to one. Complete this prefix arbitrarily for the estimator.

Allow a further gap of \(\lceil N^{1/2}\rceil\) digits before
testing future increments. The discarded \(o(N)\) steps cost
\(o_{\Pr}(1)\) in the normalized paths by functional tightness.
The later increments are functions of the remaining suffix to
uniform error \(O(1/\sqrt N)\) by bounded distortion and bounded
conditional likelihood ratios. Relative mixing of the sign law
now proves the independence. This argument applies regardless of
the complexity of \(U_N\).

Let \(S\) be the a.s. unique maximizer of \(X=vB\) on \([0,t]\).
From (CC7) and the independence just proved we obtain
\[
       \mathbb E[U\mid X]=\mathbb E[U^s\mid X|_{[0,s]}]
                        \quad\text{on }\{S<s\}.                \tag{CC8}
\]
In detail, choose the past cutoff continuous and strictly positive
on \(\{\max_{[0,s]}X>r\}\), zero elsewhere, and multiply it
by any bounded continuous test of the past. Take \(G\) strictly
positive below \(h\) and zero at and above \(h\). The finite
characteristic functions of the remaining path in (CC3) identify
the signed measure weighted by these two cutoffs, by (CC7)
and the convergence of the width interpolation. Divide out
the positive cutoffs and take the union over rational \(h<r\).
By uniqueness of the maximum this union agrees with \(\{S<s\}\)
up to null sets. The right side of (CC8) is allowed to depend
on \(s\).

For a terminal grid of arbitrary mesh \(\exp(-\chi Nt+o(N))\)
one can first refine to a dyadic mesh smaller by a factor between
\(2^{N^{3/4}}\) and \(2^{1+N^{3/4}}\). A bounded function of
the original cell agrees with a function of the dyadic cell
outside probability \(o(1)\) by exactly the boundary count above,
using the original grid boundaries. The added logarithmic precision
is \(o(N)\). Hence (CC8) remains valid in the required form for
every subsequential limit of terminal tests.

### Identifying the excursion

Here is the limiting argument, including the entrance law. Write
\(M(s)=\max_{u\le s}X(u)\) and set
\[
       E(r)=\frac{M(t)-X(S+(t-S)r)}{v\sqrt{t-S}},\qquad
       A=(S,X(\cdot\wedge S)).
\]
For \(0<s<t\), on the event \(S<s\), the Brownian future after
\(s\) stays below \(M(s)\). Given the past, imposing this event
is precisely conditioning on survival of the positive process
\[
             E^s(r)=\frac{M(s)-X(s+(t-s)r)}{v\sqrt{t-s}}
\]
through time one, starting at
\(x=(M(s)-X(s))/(v\sqrt{t-s})\). Its killed transition density
and survival probability, by reflection, are
\[
 p_b(x,y)=\frac{e^{-(y-x)^2/(2b)}-e^{-(y+x)^2/(2b)}}{\sqrt{2\pi b}},
 \qquad H_b(x)=2\Phi(x/\sqrt b)-1,\quad x,y>0.
\]
For \(0<r_1<\dots<r_m\le1\) the conditional density at these
times is the product of the successive killed densities, times
\(H_{1-r_m}(y_m)/H_1(x)\), taking \(H_0=1\).
As \(x\downarrow0\), the first factor including the denominator
converges to
\[
                  y_1 r_1^{-3/2}e^{-y_1^2/(2r_1)} .
\]
For \(x\le1\) this ratio is bounded by
\(C_{r_1} y_1e^{-c_{r_1}y_1^2}\) by differentiating the
exponentials or using the hyperbolic sine. The later kernels
have total mass at most one. This proves convergence against
bounded continuous cylinder functions to the standard meander
entrance law, denoted by \(\mathfrak m\).

Partition \((0,t)\) with rational interior points and mesh
tending to zero. Omit the last interval, of vanishing probability
for \(S\). On \(\{s_-<S<s\}\) write \(S\) and any bounded
test of \(A\) using only the path before \(s\), by replacing
the maximizer by the one on \([0,s]\). The event is the conjunction
of that maximizer exceeding \(s_-\) and survival through \(t\).
In an expectation of \(U\) times this indicator, the past test
and a cylinder function of \(E^s\), use (CC8) to replace \(U\)
by the past-measurable variable on its right. Ordinary Brownian
conditioning replaces the cylinder function by its expectation
for the killed process conditioned on survival. One can then
put \(U\) back by (CC8), since that expectation depends only
on the past. Sum the partition. Almost surely the selected
\(s\downarrow S\) along nested partitions,
\(x\to0\) and \(E^s\to E\) uniformly. Bounded convergence gives
\[
             \mathbb E[U\,g(A) f(E)]
                =\mathbb E[U\,g(A)]\int f\,d\mathfrak m        \tag{CC9}
\]
for bounded continuous \(g\) and continuous bounded cylinder
functions \(f\). With \(U=g=1\) the law is realized on continuous
paths by \(E\) itself. Determination by evaluations therefore
extends (CC9) to bounded continuous path tests. The same argument
works for any bounded scalar test sequence and any limit of it.
In particular choose the sign of the conditional expectation in
(CC2), with or without \(g(A_N)\). Continuity at the almost
surely unique interior maximizer gives (CC2) by contradiction.
At the endpoint the meander has density \(x e^{-x^2/2}\)
on the positive half-line.

### The part already determined

Take two independent posterior draws given the terminal cell.
In any joint limit the two running maxima agree. Indeed for
each earlier rational time, group consecutive terminal cells
into blocks of an integer size giving the prescribed coarser
log precision up to \(O(1)\). The two draws have the same
coarser observation. By (F14) its sampled log density, divided
by \(\sqrt N\), tends jointly with each path to its running
maximum there. Include the final cell and use continuity.
The time when the final maximum is first reached therefore
agrees as well. For every rational \(a<S\), (CC1) implies
agreement of the draws through \(\lfloor Na\rfloor\) in the
limit: conditionally on the first sample the agreement probability
is its own sampled posterior. Thus the limiting paths agree
through \(S\) by continuity. This proves that the two copies of
\(A_N\) approach one another in probability, and hence the
claimed posterior concentration by disintegration. In particular
\[
       \widehat S_N=\mathbb E[S_N\mid Y_N],
       \qquad\widehat S_N-S_N\longrightarrow0
                    \quad\text{in }L^1.                        \tag{CC10}
\]

There is also a joint replica statement. For any fixed number
of independent posterior draws their limiting paths coincide
through \(S\) and their standardized excursions are independent
meanders, independent of that common stopped path. Indeed for
product tests use conditional independence of the draws and
(CC2), replacing one bounded conditional expectation at a time.
Tests of the stopped paths can be reduced to one of them by
the just-proved concentration or kept in each factor by (CC9).
Path tightness and product determination complete the proof of CM.

## 4. Cellwise uncertainty, entropy and list decisions

At any fixed \(0<a<t\), let \(D_N=-\log p_N(a,t)/\sqrt N\)
be the normalized cost of the sampled word. Define a probability
law \(K_s\) for \(0\le s\le t\) as follows. For \(s\ge a\)
it is a point mass at zero. For \(s<a\) its tail at \(c\ge0\) is
\[
 K_s((c,\infty))=
    2\exp\!\left(-\frac{c^2}{2v^2(t-s)}\right)
       \overline\Phi\!\left(
          \frac{c}{v\sqrt{t-s}}\sqrt{\frac{t-a}{a-s}}
                         \right).                               \tag{CC11}
\]
Then for every bounded continuous test \(f\),
\[
  \mathbb E\left|
        \mathbb E[f(D_N)\mid Y_N]-\int f\,dK_{\widehat S_N}
           \right|\longrightarrow0 .                            \tag{CC12}
\]
In particular the scalar observation asymptotically determines
the entire distribution of its own remaining prefix cost from
the single estimated time \(\widehat S_N\).

Indeed by (F17) and path tightness \(D_N\) differs in probability
by \(o(1)\) from the difference of the two maxima of \(X_N\)
on \([0,t]\) and \([a,t]\). If \(S_N<a\), this is
\[
          v\sqrt{t-S_N}
           \min_{r\in[(a-S_N)/(t-S_N),1]}E_N(r).
\]
It is zero otherwise. The resulting map is continuous at
the limiting paths since \(E(0)=0\) and \(S<t\) a.s.
Apply (CC2) and (CC10), first to finite sums of product tests
of \(S_N,E_N\), then by approximation on compact sets and
tightness to the bounded continuous functions in question.
For a standard meander \(e\) and \(0<b<1\) the entrance formula
above gives, for \(z\ge0\),
\[
 \begin{split}
 \Pr\{\min_{b\le r\le1}e(r)>z\}
   &= \int_z^\infty y b^{-3/2}e^{-y^2/(2b)}
                             H_{1-b}(y-z)\,dy\\
   &=2e^{-z^2/2}\overline\Phi(z\sqrt{(1-b)/b}).
 \end{split}
\]
The last line follows by integration by parts and completing
the square in the two Gaussian factors. This proves (CC11)–(CC12).

**Conditional entropy.** Write \(H_N(y)\) for the Shannon entropy
in nats of the prefix posterior at the single cell \(y\). Then
\[
 \frac{H_N(Y_N)}{\sqrt N}
    -v\sqrt{\frac{2(t-\widehat S_N)}{\pi}}\,
       \arcsin\sqrt{\frac{(a-\widehat S_N)_+}{t-\widehat S_N}}
                  \longrightarrow0\qquad\text{in }L^1,          \tag{CC13}
\]
interpreting the expression as zero at the terminal time.
The costs \(D_N\) are uniformly integrable by (CC1) and its
first-moment assertion in F. Thus truncate in (CC12), and
integrate (CC11). For the standardized minimum the integral is
\(\sqrt{2/\pi}\arcsin\sqrt b\), for example by polar integration
of two independent standard normal coordinates.

**Conditional list success.** Let \(V_N(y,c)\) be the mass of
the \(\lfloor e^{c\sqrt N}\rfloor\) most probable prefixes at
cell \(y\). For \(c>0\) this random optimal list success differs
in \(L^1\) from \(K_{\widehat S_N}([0,c])\) by \(o(1)\).
The list contains all words of normalized cost below \(c\),
and words of cost above \(c+\beta\) in the list have total
mass at most \(e^{-\beta\sqrt N}\). Use (CC12) at the two
continuity levels and then send \(\beta\downarrow0\).
At \(c=0\) the same conclusion holds with value
\(1_{\{\widehat S_N\ge a\}}\), by (CC1), (CC10) and the absence
of a maximizer atom at \(a\). For the lower bound on this
event use the sampled posterior itself. For the upper bound
on its complement use a small fixed \(c>0\) and the list
estimate just proved.

These conditional statements distinguish the distribution of
ambiguity from its average. Unconditionally \(D_N\) converges
to
\[
     v\big(\sqrt a\,|Z_1|-\sqrt{t-a}\,|Z_2|\big)_+ ,
\]
for independent standard normals, by reversing the Brownian
increments before \(a\). The conditional law (CC11) is quite
different. For instance in a cell with limiting maximizer time
strictly before \(a\), no atom of zero normalized cost remains.

## 5. The drifted posterior

Under the moving-window hypotheses (AC14) let
\(\sqrt N(\chi_N-h_N)\to d\), with positive limiting strength,
and take log precision \(\chi_N Nt+o(N)\). Use each experiment's
own uncentered \(R_i\) in \(X_N\), and the limiting \(v>0\) in
\(E_N\). Write
\[
 \gamma(s)=-\frac{d\sqrt{t-s}}{v},\qquad
 d\mathfrak m_\gamma(e)=
       \frac{\exp(\gamma e(1))}{Z(\gamma)}d\mathfrak m(e),\qquad
 Z(\gamma)=1+\gamma\sqrt{2\pi}\,e^{\gamma^2/2}\Phi(\gamma).
\]
Then (CC10) and concentration of the common stopped path still
hold. In (CC2) the comparison law becomes
\(\mathfrak m_{\gamma(\widehat S_N)}\). Given the common stopped
path, the limiting posterior copies have independent excursions
with this time-dependent tilt. In particular at \(s<a\) the
replacement for (CC11) is
\[
 \frac{1}{Z(\gamma)}
 \int_z^\infty y b^{-3/2}e^{-y^2/(2b)}
       \int_z^\infty p_{1-b}(y-z,w-z)e^{\gamma w}\,dw\,dy,
 \quad b=\frac{a-s}{t-s},\quad z=\frac{c}{v\sqrt{t-s}},
 \quad\gamma=\gamma(s).                                        \tag{CC14}
\]
This describes the posterior uncertainty even in a sequence
approaching criticality from the strict entropy-deficit side.

To check the extension, (CC3)–(CC7) use power estimates with
fixed slack and geometric forgetting, uniform on the neighborhoods
of a positive limiting strength specified in (AC14)–(AC17).
The horizon parameter of (CC6) remains Lipschitz since the
uncentered log cost increments are bounded. The interpolation
and mixing comparison in (CC8) now uses the drifted path
\(X(s)=vB(s)+ds\). Its independent future increments suffice.
The posterior agreement argument uses (AC15) in place of (CC1).
For \(o(N)\) changes of the precision, one can also prove the
agreement comparison from (AC15) by shifting the earlier and
later times by a fixed arbitrarily small amount: a coarser
translated grid can be inferred from the actual cell with error
tending to zero by the boundary argument for (CC8). On the
event of a maximizer earlier than \(a\), use (F17) as before.
This gives the joint comparison by countable exhaustion.

On \(\{S<s\}\) the positive standardized future from \(s\) now
has drift \(\gamma(s)\). Multiplying successive normal transition
densities on \([0,1]\) by the drift likelihood, the factors
telescope to
\(\exp(\gamma(s)(e(1)-x)-\gamma(s)^2/2)\). The same formula
holds on survival by testing positivity on a dense time mesh.
After conditioning the constants cancel. In the entrance limit
the factor \(\exp(\gamma(s)e(1))\) is uniformly integrable
over bounded \(\gamma\) and \(0<x\le1\), by the earlier Gaussian
bound at time one. Thus the partition argument gives the stated
tilted law. Integrating \(w e^{-w^2/2}e^{\gamma w}\) on the positive
half-line yields \(Z(\gamma)\); applying the killed kernel above
level \(z\) from time \(b\) to one gives (CC14). The level \(s\ge a\)
still gives the point mass at zero.

## 6. Checks on the weighted one-mesh correction

The sharper \(-\tfrac12\log(1+J)\) correction in F is separate
from the normalized statement (CC1). The following checks apply
to its weighted step through (F36).

* The sublevel endpoint in the surviving transform must be at most
  \(-\tfrac12\log m+C' k\), with \(m=1+J-j\). This negative sign
  follows from (F27), since a further \(O(k)\) symbols change
  \(R\) and the penalty by \(O(k)\). It cancels the negative
  logarithm in the survival test for the next fixed fraction of
  \(m\) steps. The current formula uses this sign. Consequently
  after conditioning on any fixed multiple of \(k\) letters the
  eligible mass is still \(O((1+k)^3/\sqrt m)\), including a
  bounded enlargement of the threshold. For \(m=O(k)\) the
  bound is trivial.
* In (F30) the energy for a piece \(E\) of the eligible measure
  \(\lambda\) is at most \(C P B^\eta\lambda(E)\), with
  \(P=(1+k)^3/\sqrt m\). Indeed the quotient interval bound at
  lengths \(1/B\) or larger has the extra factor \(P\), obtained
  by the preceding conditional survival estimate on \(O(k)\)
  more signs and enlargement by \(1/B\). The other factor \(P\)
  enters only after summing the partition at one dyadic level
  since \(\lambda(\Sigma)\le CP\). The order-by-sublevel
  argument and integration over \(n\) are the same as in (CC6).
  In particular the \(P^2\) gain is compatible with taking the
  supremum over all the thresholds that depend on the free middle.
* For (F31) the charged fine cylinders at \(\tau_{j+2}\) have
  diameter at most a quarter of the test cell, hence are contained
  in \(3I\) whenever they meet \(I\). Each meets at most two
  cells. All earlier decisions are fixed on the whole cylinder,
  and the common-suffix condition in (AC6) is a test of the
  matched prefix before any further survival constraint.
  Thus replacing both denominator measures by their triple-cell
  versions costs only fixed multiplicities. Applying survival
  on the entire charged cylinder is justified even though
  membership of the terminal cell depends on its future.
* In (F34), on a light subpopulation \(r\) the bound
  \(|\Delta_r(I)|^2/m_y(I)\le m_r(I)\,m_r(I)/m_y(I)\)
  gives the exponential saving by (F32). Replacing the square by
  absolute discrepancy would lose this saving. The ancestral
  projection \(P_{t_g}(E_{y,r})\) keeps both the earlier ceiling
  and the drawdown bound enlarged by \(O(1+g)\). For any sampled
  prefix this leaves \(O(1+H_r+g)\) possible integer levels
  \(y\). When \(t_g<j/2\) the lost \(1/\sqrt{1+j}\) is absorbed
  in the allowed factor \(1+H_r+g\). The remaining sum over the
  layers converges by \(K_r\asymp H_r\) and exponential damping.
* The convex excess \(f_H\) in (F36) is \(C^1\) at \(H\).
  On \([x/2,3x/2]\) its second derivative where nonzero is
  \(2H^2/z^3\le4/x\). For deviations above \(x/2\) the direct
  bound by \(x\) suffices. The entropy-scale sum of squared
  discrepancies therefore bounds the total excess at the final
  level. Assigning each terminal cell only its prescribed
  integer label \(y\) pays the small surviving-fraction error
  once. This is what avoids a multiplicative number of levels
  in the fixed-mesh tails.

The refined checks concern the weighted multiplier and the
subsequent excess calculation. They do not rely on an audit of
the later evaluation of the expected maximum by Brownian embedding.

## 7. Joint recovery of additive observables

Return to the fixed critical experiment. The same observation
reveals a common part of *all* the paths below, with an explicit
joint conditional distribution on the remaining part. Include in
a vector \(B_N(u)\), with the same time interpolation and
\(\sqrt N\) normalization as \(X_N(u)\), any finite collection of

* centered sums of bounded functions of the most recent fixed
  number of signs, with fixed padding at the start,
* the centered width cost
  \(-\log W_{Z_i}-\chi i\), using \(Z_i\) here only for the
  prefix in the earlier notation.

Its joint Brownian limit with \(X_N\) can be written
\[
       B(u)=\beta X(u)+C\,W(u),\qquad
       \beta=\operatorname{Cov}(B(1),X(1))/v^2,                \tag{CC15}
\]
where \(W\) is standard vector Brownian motion independent of
\(X\), and \(CC^\top\) is the residual covariance matrix.
Degeneracy is allowed. Indeed the centered Hölder sums admit
the simultaneous bounded martingale decomposition used in
[the critical chapter](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).
Apply it by linearity to the finite list and the vector martingale
central limit theorem using the ergodic conditional covariance
averages and bounded increments. A different starting past or
prefix padding costs \(O(1)\) in unnormalized sums by summable
variations.

**Theorem CV.** The posterior paths of \(B_N\) agree through the
same \(S\) in the limiting experiment. Beyond it, given the
common stopped paths, draw a standard meander \(e\) and an
independent standard vector Brownian motion \(w\), independently
for each posterior copy. For \(0\le r\le1\) the continuation
has the law
\[
 \begin{split}
 X(S+(t-S)r)-X(S)&=-v\sqrt{t-S}\,e(r),\\
 B(S+(t-S)r)-B(S)&=\sqrt{t-S}\,[Cw(r)-v\beta e(r)].
 \end{split}                                                    \tag{CC16}
\]
The same conditional \(L^1\) conclusion as (CC2) holds for
bounded continuous tests of the standardized pair consisting
of \(E_N\) and
\[
 \frac{(B_N-\beta X_N)(S_N+(t-S_N)\,\cdot)
                -(B_N-\beta X_N)(S_N)}{\sqrt{t-S_N}} ,
\]
with comparison law the product of \(\mathfrak m\) and the
law of \(Cw\).

**Proof.** Use the joint process in the past test and future
characteristic function of (CC3), retaining the maximum cutoff
only for the first coordinate. In width time the interpolation
of each new process splits exactly at a word just as the old
one does. For a finite-range observable retain the last letters
as the incoming context. At the two freezing steps they agree
once \(k\) is large. In the centered width cost the knot values
change by just the log-width change on each further word,
since the subtracted symbol count is fixed there. The knot
locations themselves have the same uniform bound on their
changes. All slopes are bounded before normalization. Thus
(CC5) has only additional unit-modulus exponential factors with
the same horizon Lipschitz bounds in (CC6). The unweighted
offset estimate is unchanged. This verifies (CC4) and (CC8)
for the whole vector, with future independent increments by
the same prefix approximation. In (CC8) the event continues
to refer only to \(X\).

At a deterministic cut \(s\), conditioning the joint Brownian
future on survival of the first coordinate leaves the residual
\(CW\) increments independent and unchanged. After rescaling
the remaining duration they have precisely the law of \(Cw\).
The partition argument of (CC9) proves the conditional statement.
Shared prefix agreement through every rational \(a<S\) gives
concentration of the additional stopped paths as in (CC10).
This proves (CC16).

### The signed excess of one symbol over the other

For \(B_N(u)=N^{-1/2}\sum_{i\le Nu}x_i\) with \(x_i=\pm1\),
\[
                   \beta=0,\qquad
         C^2=1+\frac{2\epsilon^2 r}{1-r}.                       \tag{CC17}
\]
Indeed simultaneous sign reflection preserves the sign law,
all prefix masses and the widths in the empty chart. Thus its
log mass-to-width cost has zero covariance with every signed
partial sum. The uniform bounded width discrepancy for other
charts cannot change the limiting covariance. For the variance,
sum the symmetric letters with weights \(1/2\) or \(s/2\):
the first sum is \(K\) and the second
\(\epsilon K^{1/2}fK^{1/2}\), with \(f e_0=e_1\).
Consequently \(\mathbb E[x_i x_{i+k}]=\epsilon^2r^k\)
for \(k\ge1\). Summing gives (CC17).

For example, with \(\widehat b_N=
\mathbb E[B_N(S_N)\mid Y_N]\), the conditional characteristic
function of the final signed excess satisfies, for each fixed
\(\xi\in\mathbb R\),
\[
 \mathbb E[e^{i\xi B_N(t)}\mid Y_N]
   -\exp\!\left(i\xi\widehat b_N-
               \tfrac12\xi^2 C^2(t-\widehat S_N)\right)
                       \longrightarrow0\quad\text{in }L^1.       \tag{CC18}
\]
The stopped estimate can be used because bounded martingale
increments give uniform moments of all orders for the scaled
maximal signed sum. Hence the posterior concentration for
bounded tests also gives mean square concentration by truncation.
The same truncation in (CC16) proves
\[
   \operatorname{Var}(B_N(t)\mid Y_N)
           -C^2(t-\widehat S_N)\longrightarrow0
                                 \quad\text{in }L^1.
\]
The mean residual variance is exactly half the limiting
unconditional variance, since the arcsine maximizer has mean
\(t/2\). The measured scalar determines the random residual
variance to leading order even though a fresh Gaussian
fluctuation remains in the signed sum.

### Conditional law at the terminal width

Use the width cost for the scalar \(B_N\) in (CC15) and take
\(C\ge0\) there. Let the target prefix length and log precision be
\[
       m_N=Nt+\lambda\sqrt N+o(\sqrt N),\qquad
       l_N=\chi Nt+\gamma\sqrt N+o(\sqrt N),
\]
respectively, with integer rounding of \(m_N\). Write
\(D_N^*=-\log\Pr(Z_{m_N}\mid Y_N)/\sqrt N\) at the sampled
prefix. Define
\(\widehat b_N=\mathbb E[B_N(S_N)\mid Y_N]\) for this observable.
Then the posterior of \(D_N^*\) is approximated, conditionally on
the observed cell, by the law of
\[
 v\sqrt{t-\widehat S_N}\,U+
 \left(\widehat b_N+\chi\lambda-\gamma+
    \sqrt{t-\widehat S_N}\,[C Z-v\beta U]\right)_+ ,             \tag{CC19}
\]
where \(U\) has density \(u e^{-u^2/2}\) on \(u>0\) and \(Z\)
is an independent standard normal, both independent of the
observed cell. The approximation holds in the \(L^1\) sense of
(CC12) for bounded continuous test functions and for the first
moment. This supplements the deterministic-block entropy expansion
in F with the cellwise leading law.

Indeed the width stopping time at \(l_N\) and \(m_N\) both equal
\(Nt+o_{\Pr}(N)\). If the target precedes the stop, the supplied
prefix maximum in (F17) equals \(R_{m_N}+o_{\Pr}(\sqrt N)\)
by path tightness. If it follows the stop, the supplied log
density is \(R_{m_N}-(-\log W_{Z_{m_N}}-l_N)\) up to logarithmic
error. At the crossing itself the overshoot is bounded. Thus
\[
     D_N^*=\max_{s\le t} X_N(s)-X_N(t)
                   +(B_N(t)+\chi\lambda-\gamma)_+
                        +o_{L^1}(1).
\]
For the \(L^1\) form use the integrated tails of (F14) after
conditioning on the target word, the bounded-number-of-cells
estimate beyond the stop, and the square maximal bounds on
the two centered processes through a fixed multiple of \(N\).
The centered sums at \(m_N\) and \(Nt\) differ by
\(o_{L^1}(\sqrt N)\) in unscaled units. Now apply (CC16) at
the endpoint with \(U=e(1)\), and use concentration of
\(\widehat b_N,\widehat S_N\) as in (CC18). This proves (CC19).

## 8. Random information in a one-parameter family

There is a statistical interpretation using just one ordinary
scalar reading. Keep the chart, measurement function and grid
fixed. In this section \(B_N\) again denotes the signed excess
of (CC17). Change the **input law alone** by the local tilt
\[
 \frac{d\nu_{N,\theta}}{d\nu}
         =\frac{\exp(\theta B_N(t))}
                {\mathbb E_\nu\exp(\theta B_N(t))}.
\]
This family tests what the forecast retains about a weak sign
bias. It does not require changing the cosine strength or
identifying the tilted law with its own heat experiment.

The likelihood ratio of the measured cells against the untilted
law satisfies
\[
  \frac{d\Pr_{N,\theta}^{Y}}{d\Pr_{N,0}^{Y}}(Y_N)
     =\exp\!\left(\theta \widehat b_N
           -\tfrac12\theta^2 C^2\widehat S_N\right)+o_{L^1}(1),
                                                               \tag{CC20}
\]
with \(\widehat b_N\) as in (CC18). The remainder holds uniformly
in \(\theta\) on compact intervals, in the mean of the supremum.
Jointly under the null,
\[
      (\widehat S_N,\widehat b_N)\Longrightarrow
               (S,C\sqrt S\,Z),
 \qquad Z\ \text{standard normal independent of }S,
\]
with \(S/t\) arcsine. Thus the limiting likelihoods are those
of observing this random duration and a normal variable of
conditional mean \(\theta C^2 S\) and variance \(C^2S\).

Indeed (CC16) applies to the signed excess with \(\beta=0\).
The martingale decomposition with bounded increments gives
uniform sub-Gaussian tails for
\(\sup_{u\le t}|B_N(u)|\), also allowing the bounded error.
By Jensen the stopped estimate \(\widehat b_N\) has uniform
exponential moments of every fixed order. Hence truncation
extends (CC18) to real exponential tests. The denominator
converges to \(\exp(\theta^2 C^2t/2)\) by the same argument.
For the uniform assertion take a finite net of the compact
interval and use the mean value theorem. The expectations of
the suprema of the absolute derivatives are uniformly bounded
by the exponential moments just established. This gives (CC20).
The null convergence uses independence of the signed Brownian
coordinate and \(X\), and concentration at the stopped
coordinates. Conditional exponential tilting of that normal
variable gives the displayed mean.

The Fisher information at \(\theta=0\) in the finite experiment
is exactly \(\operatorname{Var}(\mathbb E[B_N(t)\mid Y_N])\)
by differentiation of the finite-block likelihood. It tends
to \(C^2t/2\) by (CC18), whereas the full sign input has
information tending to \(C^2t\). Thus a single forecast retains
half the local information for this family on average. Its limit
has random conditional information \(C^2S\), so replacing the
duration by its mean changes the likelihood law.
