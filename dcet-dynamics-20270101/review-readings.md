# Checks on the discounted reading theorem

This note concerns [readings.md](readings.md). The distinct
[scalar resolvent theorem](scalar-resolvent.md) changes the measurement
from independent time coefficients to a single smooth scalar seed.

## Full-path dimension

The lower coding argument is valid for any compact metric state space,
using \(D_a\)-diameters \(r_i\) at each block start.
\(\exp(-as n_i)\le e^{as}\delta^{-s}r_i^s\), so the finite cover can
indeed be chosen with weight sum below one. The stopped strings need
not be prefix-free codes of individual points. The first crossing tree
itself is prefix-free, and its total weight is at most one. Its leaves
therefore give the asserted Bowen covering bound.

For the upper bound, I checked the two cited statements. [Dong and Qiao,
Theorem 2.2](https://arxiv.org/pdf/2610.34209#page=17) treat a
diffeomorphism on the same manifold. The source-map argument in D1
needs its own proof. [Binyamini and Novikov, Theorem 1](https://arxiv.org/pdf/2009.02082#page=1)
does provide bounded parametrizations with constants depending on
dimensions, order and total degree. Affinely scaling the polynomial
graph into a unit box and retaining an open parameter domain with
\(|Q|_\infty\le2\) is permitted. The open-cube convention keeps the
compositions inside their domains, and overlapping subdivisions cover
all inner faces. The graph has dimension at most the dimension of the
source, irrespective of ambient rank. Empty graphs are discarded.

The potentially large Taylor coefficients of order below \(r\) are
handled by parametrizing the bounded graph itself. The error term is
small through derivative order \(r\), since after subdivision the
highest derivative is \(O_r(A\ell^r)\) on a cube of side \(\ell\), and
Taylor's formula at the center also controls all lower derivatives of
the error. Composition with the reparametrization bounds this error
and all earlier sampled maps by a common \(C_r\), independently of
the number of earlier maps. A further constant subdivision restores
the derivative bounds. Neither the number of source patches for fixed
\(\delta\) nor the intervening Lipschitz constants at fixed \(p\)
contribute to the exponential rate in \(N\).

The proof also gives, on smooth closed manifolds, for \(C^r\) data
\(S,g\) with a fixed integer \(r\ge2\),
\[
 a\overline{\dim}_B(M,D_{a,g})
 \le ad+h_{\rm top}(S)+\frac{d}{r}\log^+G(S),
 \qquad G(S)=\lim_{p\to\infty}\|DS^p\|_\infty^{1/p}.
\]
Simply retain \(p^{-1}\log\max(1,\|DS^p\|_\infty)\) through the
\(p\to\infty\) limit. This bound alone would not yield the exact
zero-entropy test at finite \(r\).

## Delayed Gaussian readings

The negative-index correction really is \(O(\rho(x,y)^2)\). It uses
only finitely many iterates, while the root-arc excision is uniform
over all unit row combinations, including when polynomial degree drops.
For a root at zero the corresponding distance on the unit circle is one.
The full Parseval bound before the correction has size at least a
constant times \(D^2(1+\log(1/D))^{-4(k-1)}\). In the uniformly bounded
variant one can truncate the positive-index covariance before applying
the \((n+1)^{-2}\) weights. Make the removed tail at most a sufficiently
small constant times \(D^4\), absorbing it in that logarithmic bound,
then subtract the negative-index cost. The remaining extra factor is
only of order \((1+\log(1/D))^{-2}\).

For \(s>k\), integration starts at the ordinary distance \(R\) and
costs \(D^{-k(1+\epsilon)}R^{k-s}\). Since \(R\gtrsim D^L\), this is
the stated exponent, with the inequality in the required direction.
If \(R\gtrsim D^{1+\epsilon}\) already, the bound
\(D^{-(1+\epsilon)s}\) suffices because \(L\ge1+\epsilon\). No endpoint
energy at \(s=k\) is needed.

## The test over smooth reparametrizations

The zero-entropy implication is deterministic after imposing the
coefficient growth bound. It therefore holds simultaneously over the
uncountable family of smooth initial maps. The other implication uses
only the finite tuple of actual iterates, chosen before the random
draw. The probability-one assertion is for each fixed dynamics and a
prescribed countable set of discounts. It does not assert uniformity
over all smooth dynamics or all positive real discounts.

## The sharpness construction

The two enlarged copies are disjoint since their radii are at most
\(2\alpha_1<1/5\), and both lie strictly inside the unit ball. Take
the cutoff with \(0\le\beta\le1\). Every annular point outside a closed
unit copy then goes strictly outside the unit ball, and the inversion
formula is smooth up to the constant region. Every nonsurvivor has a
neighborhood eventually mapped to infinity. On the survivor, the
geometric tail after the first differing digit in coordinate \(i\)
is at most \(\alpha_i/(1-\alpha_i)\) times the leading difference,
so no coordinate cancellation can defeat the normal-vector estimate.
The comparison exponent satisfies \(1<\gamma<2\), as required for
absorption of the quadratic term.

The rank induction is valid when the coordinates \(u\) are actual
selected ambient output coordinates, with the remaining output
coordinates merely permuted. No nonlinear target change is required.
The nonflat exceptional patches in the source have strictly smaller
dimension by the implicit function theorem, with countability from
charts, derivative indices and second countability. On the flat
points all Taylor terms of positive \(z\)-degree vanish, so after
subtracting the tangent image the pure \(u\) terms cost
\(O(|u'-u|^2)\). The chord constant depends on the first point, but
grouping by uniform bounds on its size and the admissible radius
does yield a countable Lipschitz cover. For pairs farther apart the
bounded output supplies the Lipschitz bound on the same piece.
Restrictions to embedded patches use local bi-Lipschitz charts.

Thus only the full-rank inverse-chart pieces over \(E\) need be
exceptional, with total Hausdorff dimension at most
\(\log2/\log(1/\alpha_1)<1\). The product with a bounded \(k\)-cube
has dimension at most that number plus \(k\), by covering each
base ball with the corresponding stack of cubes. This proves the
stated obstruction for \(k<d\), also for distinct functions and
discounts. Ordinary delayed resolvents of a fixed smooth seed have
an additional linear dependence, recorded in the companion note.
