# Counting the true gaps and filling overlap windows

At a fixed weak cosine parameter let \(S>1\), \(\mu=\mu_S\) and
\(K_q=T_q(\Sigma)\), including every finite and infinite initial chart.
We use [uniform Sobolev regularity](fixed-chart.md) of the projected
width-equilibrium laws. A gap below means a connected component of
the open complement **inside the hull**. Its two endpoints belong to
the set. These are true gaps after all overlaps, not the formal signed
jumps of the ordered symbolic parametrization.

**Theorem 1.** There are \(0<\kappa<1\) and \(C<\infty\) such that,
uniformly in \(q\), in every interval \(I\) of length \(r\) the
number of gaps of length at least \(t\) with a left endpoint in
\(I\) is at most
\[
                         C(r/t)^{1-\kappa},\qquad 0<t\le r.        \tag{I1}
\]
The same holds at right endpoints, and for all affine copies with
the same parameters. In particular
\[
 \sum_{\substack{g\text{ gap},\ g\subset I\\ |g|\le t}} |g|
                   \le C' r(t/r)^\kappa .                       \tag{I2}
\]
The constants can be taken uniform on each compact parameter
subfamily inside the sufficiently weak positive-pressure window,
bounded away from zero strength.

The proof will also estimate how rarely a small interval through the
support can have close to the minimal possible probability. It uses
a measure concentrated in selected cells, with a density as close as
desired to uniform in a **negative** Sobolev norm after choosing a
suitable interval. A cylinder inside that interval contributes positive
mass because its own normalized density has a uniform **positive**
Sobolev bound. This argument needs very little Sobolev order.

## 1. A density maximizer and an inverse mass estimate

First suppose \(I\subset[0,1]\) and let \(X\subset K_q\cap I\)
be a finite \(t\)-separated set, \(0<t\le r=|I|\).
Put \(\sigma=(T_q)_*\mu\). For a fixed orientation take either
\(J_x=(x,x+t/4)\) for every \(x\), or the left-facing intervals.
The stronger estimate is
\[
 \left.\begin{array}{c}
    \sigma(J_x)\le m t\quad\text{for every }x\in X
 \end{array}\right\}
 \ \Longrightarrow\
       \#X\le C(r/t)^{1-\kappa}
        +C(r/t)\min\!\left(1,
                    (m/r^{S-1})^{\kappa/(S-1)}\right).            \tag{I3}
\]
A point at a gap endpoint has one of these tests with \(m=0\).

**A compactness observation.** Fix \(s>0\) for which (FC1) holds,
with the extension to conditional continuations. Suppose \(Y\) is
a nonempty finite \(\delta\)-separated subset of \([0,1]\) such that
its uniform probability satisfies
\[
            \#(Y\cap B)/\#Y\le |B|^\alpha
                 \qquad(\delta\le |B|\le1)                     \tag{I4}
\]
for all intervals \(B\). Let \(g\) be the density obtained by replacing
each point by a uniform interval of length \(\delta/4\) facing the
chosen direction, with equal weights. For every \(\varepsilon_1>0\),
if \(\alpha<1\) is sufficiently close to one and \(\delta\) sufficiently
small, then
\[
            \|g-1_{[0,1]}\|_{H^{-s}(\mathbb R)}<\varepsilon_1,
              \qquad Y\cap[1/3,2/3]\ne\varnothing .             \tag{I5}
\]
The intervals defining \(g\) may extend slightly outside the unit
interval.

Indeed along \(\alpha\to1,\delta\to0\) all weak limits of the point
laws are bounded above on open intervals by their lengths and thus
equal uniform probability. The same holds for \(g\). For the stronger
convergence take any \(\alpha_0\in(\max(0,1-2s),1)\), with
\(\alpha\ge\alpha_0\). The smoothed laws satisfy
\(\int_Bg\le C |B|^{\alpha_0}\) at all scales by (I4) and separation.
Below scale \(\delta\), use \(1/\#Y\le\delta^\alpha\) and the density
bound \(4\delta^{\alpha-1}\). Gaussian majorization gives
\[
           \int_{|\xi|\le L}|\widehat g(\xi)|^2d\xi
                                      \le C L^{1-\alpha_0}
                         \qquad(L\ge1).
\]
This follows by integrating \(C L e^{-c L^2(x-y)^2}\) against the
two copies of the law and summing distance annuli. The high-frequency
tails in \(H^{-s}\) tend to zero uniformly by geometric summation.
Weak convergence handles bounded frequencies. This proves (I5).

**Zooming.** For \(X\ne\varnothing\) choose a closed subinterval \(B\)
of \(I\) of length \(R\in[t,r]\) maximizing
\(\#(X\cap B)/R^\alpha\); we may take \(I\) closed. A maximum exists
by upper semicontinuity. Affinely rescale \(B\) onto \([0,1]\) by
\(l_B\), giving \(Y=l_B(X\cap B)\) and \(\delta=t/R\).
The maximizing property gives (I4), since the intersection of a test
interval with \([0,1]\) can be included in an interval of the same
length in \([0,1]\). It also gives
\[
           \#X\le(r/R)^\alpha\#Y
                     \le 2(r/t)(R/r)^{1-\alpha}.                \tag{I6}
\]
For \(R/t\) bounded this already proves the first term in (I3).

Otherwise use (I5), choosing its precision as follows. Take a point
of \(X\cap B\) in the middle third. Along one of its addresses stop
at first width below \(R/5\). The hull lies inside \(B\) and its width
is in \([0.49R/5,R/5]\). The image of the conditional probability on
this cylinder, rescaled by \(l_B\), has a density \(f\) supported
in \([0,1]\) with \(\|f\|_{H^s}\le M\), a fixed constant by
(FC1) and the two scale bounds. Choose \(\varepsilon_1<1/(2M)\).
Sobolev duality gives
\[
                         \int fg\ge1/2 .
\]
Fix \(\alpha<1\) and the threshold on \(R/t\) from (I5) with this
precision. The selected cylinder costs at least \(c R^S\) in the
original probability. Consequently
\[
        c R^S/2
          \le\int g(l_B(y))\,d\sigma(y)
          =\frac{4R}{t\#Y}\sum_{x\in X\cap B}\sigma(J_x)
          \le 4 Rm.
\]
Thus \(R^{S-1}\lesssim m\) in this case. Substitute in (I6), set
\(\kappa=1-\alpha\), and use \(R\le r\) for (I3).

For (I1) take all left endpoints of gaps of length at least \(t\);
these are \(t\)-separated and the right tests are empty. Use also
reflection. Intervals reaching outside the hull can be intersected
with it, using at most two points if the remaining length is below
\(t\). The result rescales exactly. Sum (I1) on dyadic gap sizes
below \(t\) to obtain (I2).

For example, at scale \(t\) in the full chart the number of
\(t\)-separated points of mass at most \(t^{1+\eta}\) in their
radius-\(t\) balls is \(O(t^{-1+\kappa\eta/(S-1)})\) whenever
\(0<\eta\le S-1\).

### Uniformity on compact parameter sets

We spell out the uniformity needed when the upper transition is
approached with strength fixed. On a compact piece of the weak
window with \(S\ge1+\tau\), \(\epsilon\ge\epsilon_0>0\), the preceding
argument takes a single \(s\) and bound \(M\) in (FC1).
Here is why.

* In [the word count](intervals.md) the neighborhood argument can
  be run on pairs of a parameter and an invariant law. Each trial
  log loss is continuous jointly, including the parameter in the
  chart evaluation. At each pair the limiting bound is still
  \(b_\nu\le(S-1)\chi_\nu\). Width potentials and \(S\) vary
  continuously by uniform contraction and the pressure root
  characterization. Thus the same finite-cover proof gives
  \(C_\eta t^{-(S-1)-\eta}\) uniformly for each fixed slack
  \(\eta>0\), including the arbitrarily small slack used in (B2).
  Cylinder estimates for the Gibbs family are uniform by the
  bounded variations of the minor potentials in [bridges §6](bridges.md).
* In (B3)–(B11) the frequency exponents are absolute. The
  nonvanishing one-letter term in the projective cone and the
  sibling derivative in (B8) admit fixed positive lower bounds
  by their power estimates in \(\epsilon\). The large-frequency
  thresholds depending on these bounds can therefore be fixed.
  Product domination, conditional weights, contraction and the
  test \(|\Phi|\le\epsilon^4\) in the near boxes are uniform as well.
* The long-depth sum in (B14) decays with a uniform exponent by
  the fixed lower bound \(\tau\). For the application of
  (FC3)–(FC6) choose a fixed small order below this uniform gain and
  the stationary signed-band gain. The congestion bound above
  uses arbitrarily small fixed slack, so the transfer still gives
  (FC1) at a positive uniform order.

This is local uniformity inside the open positive-pressure range.
No lower bound for \(\kappa\) independent of strength as
\(\epsilon\downarrow0\) is asserted.

## 2. Density tails, support regularity and exceptional points

The estimate (I3) implies the following lower-tail inequality for the
projected density \(f_q\) of \(\mu_S\):
\[
        |\{y\in K_q:f_q(y)\le b\}|\le C b^{\kappa/(S-1)}
                                      \qquad (0<b<1).             \tag{I7}
\]
Indeed consider points where the mass of \((y,y+t/4)\) is at most
\(bt\). A maximal \(t\)-separated subfamily covers these points by
radius-\(t\) intervals. Apply (I3) in the unit hull and use the
one-sided differentiation theorem as \(t\downarrow0\) with Fatou.
In particular all negative moments \(\int_{K_q} f_q^{-v}\,dy\)
with \(0<v<\kappa/(S-1)\) are uniformly finite. Splitting at a
level \(b\) and optimizing yields for all Borel \(U\)
\[
                  |K_q\cap U|
                 \le C \sigma(U)^{\kappa/(\kappa+S-1)}.           \tag{I8}
\]
The same inequality holds after normalization inside every cylinder
with its actual conditional law, by Gibbs comparability.

The gap count also gives, uniformly for \(|h|\le1\),
\[
 \begin{split}
    |(K_q+[-|h|,|h|])\setminus K_q|&\le C |h|^\kappa,\\
                   \|(1_{K_q})(\cdot+h)-1_{K_q}\|_1
                                         &\le C |h|^\kappa .     \tag{I9}
 \end{split}
\]
Each gap contributes at most its length or \(2|h|\), whichever is
smaller, and the two exterior strips cost \(2|h|\). Use (I1)–(I2).
In particular \(1_{K_q}\in W^{s,p}(\mathbb R)\) uniformly whenever
\(1\le p<\infty,\ 0<sp<\kappa\), by the translation formula.
Also for two such sets at Hausdorff distance \(l\) their symmetric
difference has measure \(O(l^\kappa)\). This controls variations in
length and in the measure of any fixed finite Boolean combination
when the charts or parameters move.

The set of points in \(K_q\) that are not length-density-one points
has Hausdorff dimension at most \(1-\kappa\). More quantitatively,
for \(0<\theta<\kappa/(1-\kappa)\), outside a subset of \(K_q\)
of dimension at most \((1-\kappa)(1+\theta)\),
\[
             |[y-r,y+r]\setminus K_q|
                                 =O_y(r^{1+\kappa\theta}).        \tag{I10}
\]
Exclude the two exterior endpoints and cover each gap endpoint
of a gap of length at least \(r^{1+\theta}\) by a ball of radius
\(2r\) for dyadic \(r\). By (I1) the limsup set has the indicated
dimension. Elsewhere eventually each gap meeting the test interval
has length below \(r^{1+\theta}\). Apply (I2) to the doubled interval
and interpolate radii. Send \(\theta\) down to zero for the first
claim. Thus for any finite family of affine chart images, if their
intersection has dimension greater than \(1-\kappa\) then it has
**positive length**, since it contains a point of density one for
each member.

## 3. The disconnected side of the upper transition

At fixed weak \(\epsilon>0\) write \(\rho_U=\rho_U(\epsilon)\) for
the upper threshold. It is strictly above pressure zero. Let
\(\Delta=\sup_p(g_p)_+\) be the greatest relative positive child gap,
allowing finite and infinite histories. By
[the transition estimate](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/interior.md)
\[
                     \Delta\lesssim\epsilon^4(\rho_U-\rho)
                 \qquad(\rho<\rho_U).
\]
Every true gap in a chart has length at most \(\Delta\) times
the hull width. More precisely a gap of length \(l\) is at distance
at least \(l/(3\Delta)\) from either exterior endpoint. Indeed follow
that endpoint down its chain of cylinders to the first width smaller
than \(l/\Delta\). The new width is at least \(l/(3\Delta)\).
It cannot contain the gap by the relative bound, and its realized
endpoints cannot belong to the gap.

**Theorem 2.** As \(\rho\uparrow\rho_U\) from below there are fixed
\(C,\kappa>0\) such that for every affine chart image \(K\) and
every nondegenerate subinterval \(J\) of its hull sharing one exterior
endpoint,
\[
                |J\setminus K|\le C\Delta^\kappa |J|.             \tag{I11}
\]
In particular \(|K_q|\to1\) uniformly in \(q\) in normalized
coordinates. If two affine chart hulls cross, then in their overlap
interval \(J\) the two actual sets satisfy
\[
             |K\cap K'\cap J|\ge(1-2C\Delta^\kappa)|J|.           \tag{I12}
\]
Here crossing means that \(J\) shares an endpoint with each hull.
Consequently throughout a nonempty disconnected interval just below
the upper transition, **every strict sibling hull overlap** gives
positive length of genuinely ambiguous readings, regardless of
how small that individual overlap is.

For (I11), each gap meeting \(J\) has length at most \(3\Delta|J|\)
by the endpoint bound. All are contained in the interval enlarged
by \(3\Delta|J|\) at its interior-facing end. Apply (I2) there and
use uniformity on a fixed closed one-sided neighborhood of \(\rho_U\)
inside positive pressure. The union bound gives (I12).
These are statements about supports. In this range the width Gibbs
input and length are equivalent on each component image, so on this
positive-length overlap both sibling weights in the exact posterior
are positive almost everywhere in length.

## 4. A porous exceptional set for individual overlaps

The previous assertion on siblings holds generically in the parameter
throughout positive pressure, by a different argument. Here strength
\(\epsilon>0\) is fixed and \(\rho\) varies. Write
\(K_{p,i}(\rho)=T_p(i\Sigma)\), \(i=\pm\), for the children in
the parent chart's coordinates. The initial reversed history \(p\)
is fixed, finite or infinite.

**Theorem 3.** On a compact subinterval of positive pressure where
these child hulls overlap strictly, the exceptional parameters
\[
        \{\rho: |K_{p,+}(\rho)\cap K_{p,-}(\rho)|=0\}              \tag{I13}
\]
are uniformly porous on the parameter line. More precisely, in any
sufficiently small interval of radius \(h\) centered at such a
parameter there is a subinterval of length at least \(c h\) on
which the intersection has length at least \(c h\). Constants
can be chosen uniformly in \(p\) on compact positive-pressure
windows if only centers of strict overlap are tested. Thus at
almost every parameter every strict formal overlap at every finite
descendant of a prescribed chart yields positive actual length.
For a fixed compact pressure window the exceptional set for the
simultaneous statement has Hausdorff dimension bounded strictly
below one. The countable union itself is not asserted to be porous.

**Moving a crossing at one scale.** Use a slightly larger compact
window in positive pressure. On it all normalized charts and their
one-step widths vary with \(\rho\) at derivative cost
\(O(\epsilon^4)\), uniformly in both infinite inputs. This follows
from \(r=1/2+\epsilon^2/2+\rho\epsilon^4\) and the uniformly
contracting analytic recursions of
[the transition proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md).
In detail the state and normalized pullbacks (including the
denominator recurrence of
[January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md)) remain strictly
contracting in a fixed neighborhood of \(r=1/2\). Differentiating
their finite recursions costs a bounded geometric sum, and the
analytic estimates pass to limits. For length-\(n\) cylinder widths
the log derivative therefore costs at most \(C n\epsilon^4\).

For \(z_0=+\) and \(z'_0=-\) put \(D(\rho)=T_p(z)-T_p(z')\).
Uniformly,
\[
  |D(\rho)|\le c_0\epsilon^4
         \quad\Longrightarrow\quad
           -C\epsilon^4\le D'(\rho)\le-c_1\epsilon^4 .             \tag{I14}
\]
Indeed write \(D=g_p+E_++E_-\) with signed child gap \(g_p\)
and the nonnegative inward distances from the two inner endpoints.
By the differentiated expansion (T2), \(g'_p=-2\epsilon^4+
O(\epsilon^6)\). Each \(E\) here is \(O(\epsilon^4)\).
If nonzero, follow the matching endpoint until first departure.
The distance is the product of the matched child widths times a
last normalized distance bounded below by a fixed positive constant.
Thus \(|E'|\le C\epsilon^4 E(1+|\log E|)\). This proves (I14).

At a strict overlap parameter \(\rho_0\) the children have an
actual common point by the [nested hull argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md).
Take a coding from each side. Stop each at first width at most \(t\),
with \(t>0\) small. These two cylinders \(u,v\) have widths between
\(0.49t\) and \(t\), depth \(O(\log(1/t))\), and their left endpoints
\(a_u,a_v\) differ by at most \(t\). Set \(z,z'\) to the corresponding
left-endpoint codes. By (I14), in a window
\(|\rho-\rho_0|\le C_2t/\epsilon^4\) for a sufficiently large
fixed \(C_2\), the displacement
\[
                         d(\rho)=(a_u-a_v)/t
\]
sweeps all of \([-2,2]\) with speed between
\(c_1\epsilon^4/t\) and \(C\epsilon^4/t\). Indeed the two endpoint
codes themselves remain in the near-zero range by the uniform
derivative bound at small \(t\).

Subtract each cylinder's own left endpoint and divide by \(t\).
The resulting sets \(A_\rho,B_\rho\) are uniformly comparable
affine copies of normalized charts, with scales in \([0.4,1.1]\)
on this window. Their Hausdorff distances to \(A_{\rho_0},B_{\rho_0}\)
are \(O(t\log(1/t))\) by the width and chart derivative bounds.
Thus (I9) gives \(o(1)\) errors in symmetric difference uniformly.

At the center both sets are in \([0,1]\) and each has length
bounded below by a uniform positive constant by (FC1).
Consequently
\[
       \int_{-1}^1 |(A_{\rho_0}+d)\cap B_{\rho_0}|\,dd
                    = |A_{\rho_0}|\,|B_{\rho_0}|\ge c_3>0 .
\]
By the translation estimate in (I9) the integrand is bounded below
by a positive constant on an interval of displacement of fixed
positive length. The same bound with half the constant holds for
the moving sets throughout this displacement interval. Its parameter
preimage has length at least \(c_4t/\epsilon^4\), and the two original
child sets intersect there in length at least \(c_5 t\).
Taking \(t=h\epsilon^4/(2C_2)\) proves the claim.

For completeness, in every sufficiently small interval meeting the
bad set, either its central half misses the set or a bad point there
supplies a hole on the scale of the interval. A fixed dyadic
subdivision depth therefore loses at least one descendant every
time. Iteration bounds upper box dimension by a constant below one,
uniformly in the initial history. A countable union over descendants
preserves this Hausdorff bound. The same proof applies to any
prescribed countable collection of starting histories.

## 5. Every fiber outside a set of positive codimension

**Theorem 4.** There is a constant \(\beta>0\) such that in each
chart, outside a subset of \(K_q\) of Hausdorff dimension at most
\(1-\beta\), the exact fiber has Hausdorff, packing and Assouad
dimension **all equal to \(S-1\)** in the width metric
\(W_{z\wedge z'}(q)\). In particular even the set of readings with
only countably many codes has Hausdorff dimension bounded strictly
below one. The constant can be chosen uniformly on the compact
positive-pressure windows above. The exceptional sets may depend
on the initial chart.

This strengthens the length-almost-everywhere statement (FC8) and
controls the size of possible topological obstructions. The proof
constructs conditional probability measures by tracing densities onto
singular output distributions. Arbitrarily large finite moments of
the traces are needed to avoid losing a fixed dimension.

### Traces of all orders

Let \(s>0\) be a fixed order in (FC1), taken smaller than \(1/2\).
Write \(f\) for any of those normalized densities, including the
conditional continuation weights. Take a smooth compactly supported
nonnegative probability kernel \(\Phi\), \(\Phi_t(x)=t^{-1}\Phi(x/t)\),
and put \(f^{(j)}=\Phi_{2^{-j}}*f\). For every \(\zeta>0\)
\[
                         \|f^{(j)}\|_\infty\le C_\zeta 2^{\zeta j}.
                                                                    \tag{I15}
\]
Indeed by the [uniform congestion bound](intervals.md) a ball of
radius \(r\) sees at most \(C_\zeta r^{-(S-1)-\zeta}\) stopped
hulls, each of conditional mass \(O(r^S)\).

Suppose \(\rho\) is any positive measure satisfying
\(\rho(B)\le A |B|^d\) for intervals of length at most one,
\(1-2s<d\le1\). Then the dyadic mollifications converge
\(\rho\)-almost everywhere and in \(L^p(\rho)\) for every
\(2\le p<\infty\), to a Borel trace \(f^\#\) satisfying
\[
                    \int |f^\#|^p d\rho\le C_{p,d} A .           \tag{I16}
\]

Indeed put \(g_j=f^{(j)}-f^{(j-1)}\). By (FC1) and Plancherel,
\(\|g_j\|_2+2^{-j}\|g_j'\|_2\le C 2^{-s j}\). Bounding the squared
supremum on each dyadic interval by the rescaled \(H^1\) norm and
using the mass bound gives
\[
       \int |g_j|^2d\rho
                   \le CA\,2^{(1-d-2s)j}.
\]
Use (I15) on the remaining \(p-2\) powers with
\((p-2)\zeta<2s+d-1\), and sum the norms. Compact support gives
the initial estimate and almost-everywhere convergence. The same
argument on differences of mollifications at \(2^{-j}\) and
\(c\,2^{-j}\) gives the same limit for each fixed \(c>0\).
This ensures compatibility with the countably many affine restrictions.

Set the trace to zero on failure of convergence. By Frostman's lemma
the set of failures has dimension at most \(1-2s\).
For \(f_q\), the full projected density, the set
\[
                         \{y\in K_q:f_q^\#(y)=0\}
\]
also has dimension bounded strictly below one. To see this, take
\(\alpha\in(1-2s,1)\) sufficiently close to one as in the argument
of (I5), now without any cutoff scale. If this zero set has dimension
greater than \(\alpha\), take a Frostman probability \(\rho\) carried
by it with exponent \(d>\alpha\). Choose \(B\subset[0,1]\)
maximizing \(\rho(B)/|B|^\alpha\). There is a positive maximum
attained at positive length, since these ratios vanish uniformly
on intervals shrinking to zero. The restriction rescaled and
normalized on \(B\) is a probability \(\rho_B\) bounded on all
intervals by their lengths to power \(\alpha\). As \(\alpha\uparrow1\)
such laws are uniformly close to uniform probability in \(H^{-s}\)
by the Gaussian tail proof of (I5). They also put positive mass
in the middle third.

Choose a point of \(K_q\) in that middle third and take a cylinder
inside \(B\) as in §1. Its rescaled normalized density pairs with
\(\rho_B\) to at least \(1/2\). This pairing equals the integral of
its trace, by mollification in \(H^s\) and (I16). In original
coordinates the full measure dominates the cylinder piece, with
a positive prefactor. The same inequality holds on traces by
nonnegative mollification and compatibility with affine scales.
It contradicts \(f_q^\#=0\) almost everywhere for \(\rho\).

### Conditional probabilities at individual outputs

Let \(\rho\) be any Frostman probability with exponent
\(d>\alpha\) on \(K_q\). In particular \(0<f_q^\#(y)<\infty\)
for \(\rho\)-almost every \(y\). For each word \(w\) write the
restriction to that cylinder as \(c_w+W_w T_{\bar w q}\) and
\(f_w^*\) for the normalized continuation density as in (FC8).
At \(\rho\)-almost every point the formula
\[
       \pi_y[w]=\frac{\mu[w]}{W_w f_q^\#(y)}
                 (f_w^*)^\#((y-c_w)/W_w)                       \tag{I17}
\]
gives consistent cylinder probabilities supported on the exact
fiber. In fact the identities adding the two child densities to
their parent hold after convolution, and then for all the traces
simultaneously by (I16). Any cylinder missing \(y\) has zero trace
there by compact support. These assertions involve only countably
many Borel tests.

Stop at width \(t=2^{-n}\). For \(\varepsilon>0\), call a word
large at \(y\) if its normalized trace in (I17) exceeds
\(t^{-\varepsilon}\). The trace \(p\)-moment in the rescaled
coordinate is bounded by \(C_{p,d} t^d\) relative to \(\rho\),
since preimages of its test intervals have length \(W_w\) times
the interval length. Hence
\[
 \int f_q^\#(y)\sum_{\text{large }w}\pi_y[w]\,d\rho(y)
   \le C_{p,d} \sum_w \frac{\mu[w]}{W_w}
                       t^{d+(p-1)\varepsilon}
   \le C'_{p,d} t^{d-1+(p-1)\varepsilon}.
\]

Choose \(p\) sufficiently large for summability over \(n\).
Since \(f_q^\#>0\), for \(\rho\)-almost every \(y\) these large
cylinder probabilities have summable total over all \(n\).
Thus \(\pi_y\)-almost surely the stopped word eventually has mass
bounded by \(C(y)t^{S-1-\varepsilon}\). Intersect over positive
rational \(\varepsilon\). The cylinders at dyadic first crossings
are the corresponding balls up to the choice at exact equality.
The conditional law therefore has lower local dimension at least
\(S-1\). The upper bound for every fiber in Assouad dimension is
[the uniform exact-fiber theorem](intervals.md).

The conditions used on \(y\), including the summability of the
large-cylinder probabilities for every rational tolerance, are
Borel and independent of \(\rho\). Their failure set has zero mass
under every Frostman probability of exponent above \(\alpha\).
Frostman's lemma gives dimension at most \(\alpha\).
This proves Theorem 4 with \(\beta=1-\alpha\).

One consequence links the third and fifth sections. If a real
translation of a sibling image intersects its companion in
dimension greater than \(1-\beta\), then their intersection is
of positive length after reducing \(\beta\) to be at most \(\kappa\)
by (I10). On a subset of full length in this intersection both
pieces have fibers of maximal dimension, measured after each affine
restriction.

## 6. A topological test by the Baire size of typical fibers

For fixed \(S>1\) sample the infinite history with \(\mu_S\).
Exactly one of the following alternatives occurs.

* Almost every \(K_p\) has **empty interior**. In almost every such
  chart, singleton fibers form a dense \(G_\delta\) in \(K_p\).
  This residual set has Hausdorff dimension at most \(1-\beta\)
  but packing dimension one.
* Almost every \(K_p\) is the closure of its interior and its boundary
  has zero length. In almost every such chart a dense \(G_\delta\) of
  \(K_p\) consists of points whose entire fiber is perfect. In fact one
  can take this \(G_\delta\) to have full length in \(K_p\).

Thus the distinction survives the maximal-dimension theorem of §5:
in the first alternative Baire typicality and length typicality give
opposite answers even to the question of uniqueness.

**Proof.** The set of histories giving nonempty interior is Borel,
a countable union of closed tests requiring coverage of a fixed
rational interval. On the two-sided stationary space, if the shifted
chart has interior, then its affine copy supplies interior to the
preceding chart. Invariance of the law makes this inclusion equality
modulo null sets. Use ergodicity and reversibility.

Suppose interior occurs almost surely. In the joint space the event
\(T_p(z)\in\operatorname{int}K_p\) has positive probability by full
conditional support. It is Borel by the same rational interval
tests. Ergodicity gives a future visit almost surely, and the
restriction identity transports this open interval back into the
initial chart. The event therefore has probability one. Disintegrate
and use (FC2), §3 of [fixed-chart](fixed-chart.md) and Gibbs
comparability to conclude that the boundary has zero length for
almost every \(p\). Such a \(K_p\) is the closure of its interior
by the local lower length (FC7). The assertions hold simultaneously
in all descendants for almost every \(p\), since prepending a fixed
word gives an absolutely continuous change of history law.

For each word \(w\) require either absence from its closed cylinder
image or membership in two open interiors of incomparable descendant
images there. This condition is relatively open in \(K_p\), and
it has full length by §5 applied in that cylinder and the simultaneous
boundary-null assertion. Their intersection still has full length
and is dense by (FC7). Every compatible finite prefix of each such
point has two incomparable compatible extensions. Thus its nonempty
compact fiber has no isolated point.

For the other alternative, two given distinct codes \(z,z'\) can
coincide on at most finitely many infinite histories at a fixed
parameter. Indeed [January (A5)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior2.md)
isolates every collision in the compact history space. The geometric
proof there in §4 uses only the uniform transition estimates, not
the pressure-zero partition argument. Equivalently after removing
the common input prefix, at a collision the difference of the
two original scaled states has third entry of order \(\epsilon^2\),
second entry \(O(\epsilon^5)\), and higher entries \(O(\epsilon^4)\).
The signed covector comparison (T9) prevents equality at any other
chart sharing a sufficiently long prefix. Thus non-atomic \(\mu_S\)
almost surely avoids all collisions of distinct eventually constant
codes. For a fixed chart varying \(\rho\), the same exclusion holds
outside a countable set of parameters by applying (I14) in the
restricted chart at each first split.

Every address of a true gap endpoint is eventually constant.
Follow its hulls until their length is smaller than that of the
gap. Such a hull cannot extend into the gap because both of its
endpoints are realized. It must retain the given endpoint forever,
forcing the constant tail. Thus all gap endpoints are uniquely coded
in the preceding collision-free charts. When the support has empty
interior these endpoints are dense in it, by considering a
complementary point arbitrarily close to any chosen support point.
Nonuniqueness is a countable union of compact intersections of
incomparable cylinder images; hence singleton fibers form a dense
\(G_\delta\). The Hausdorff bound follows from §5. Packing dimension
one follows by Baire: in any countable cover of that residual set
some closure contains a relatively open part of \(K_p\). It has
positive length by (FC7), forcing upper box dimension one for the
corresponding cover member. This proves the test.

## 7. Robust interior and a geometric obstruction to inference

There is a separate category statement on the compact space of
infinite histories. The following are equivalent at \(S>1\).

1. The histories with a chart containing an interval are nonmeager.
2. Some fixed positive-length interval lies in every chart of a
   nonempty history cylinder.
3. Every infinite chart contains an interval.
4. There is \(\eta>0\) such that for every infinite chart, every
   \(y\in K_p\) and every \(0<r\le1\), the intersection
   \(K_p\cap[y-r,y+r]\) contains an interval of length \(\eta r\).

Indeed the history tests for closed rational intervals are closed
sets. Baire gives 1 to 2. If the cylinder is \([v]\), prepend \(v\)
to any history by restricting its input to \(\bar v\).
This gives a uniform lower bound \(0.49^{|v|}\) times the interval
length of item 2 for an interval in every chart. Now descend
through \(y\) to first width at most \(r\) to get item 4.
The other implications are immediate. In this case every boundary
\(\partial K_p\) is uniformly porous, hence even its upper box
dimension is bounded strictly below one. If there is a single infinite
chart without interior, a residual set of infinite histories has no
interior. This category result does not identify a meager set with a
stationary null set. It also does not replace a finite terminal history
by an infinite one.

### Why the measure conclusions do not already give an interval

In [Jiang and Xi, Theorem 1.1](https://arxiv.org/abs/2612.40802),
a recent preprint, a finite family of similarities on the line has
an attractor of arbitrarily large relative length and empty interior.
Their construction uses two integer bases and an arithmetic
restriction on the possible remainders. The cosine charts do not
come equipped with that arithmetic. Even a uniformly small collection
of gaps in the quantitative sense of (I1)–(I2) is compatible with
a dense complement, as the following direct comparison shows.

From each interval at level \(n\), starting with the unit interval
at \(n=0\), remove its central open gap of length \(\lambda 4^{-n}\),
\(0<\lambda<1/8\). A level-\(n\) hull has length
\[
     L_n=2^{-n}\big(1-2\lambda(1-2^{-n})\big).
\]
The remaining set \(K\) is nowhere dense. Its length is
\(1-2\lambda\), and the normalized future set in each hull has
exactly the same construction with parameter
\(\lambda 4^{-n}/L_n\le\lambda\). Fair signs project to normalized
length there by the identical descendant masses. Among all gaps of
generations through \(n\) the distance between consecutive gaps
is at least \(L_{n+1}\), because an entire remaining interval lies
between them. If \(n\) is the last generation with gaps of length
at least \(t\), this separation is \(\gtrsim\sqrt t\). In an interval
of length \(r\in[t,1]\) the count is
\(O(1+r/\sqrt t)=O(\sqrt{r/t})\).
Hence all the normalized sets satisfy (I1)–(I2) with exponent
\(1/2\), and the corresponding densities have uniformly bounded
\(H^s\) norms for every \(s<1/4\) by (I9). They obey the uniform
local lower length estimate by their conditional masses.

This example only separates the geometric and regularity estimates
from interior. It has disjoint children and lacks the overlapping,
positive-pressure evolution of the cosine experiment. In particular
it does not decide which alternative of §6 occurs on the disconnected
side for that experiment. The unresolved step is topological:
positive length of actual overlap in (I12) or (I13) does not supply
a covered interval.
