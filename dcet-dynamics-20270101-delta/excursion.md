# Spectral excursions, escape on a line and a geodesic bound without concentration

The main geodesic result is in **Sections 7–8**. Theorems Z and Z′
give \(|mS_\gamma|\le(1+2A(m+1))^n\) at arbitrary multiplicity
under two spatially averaged conditions on hidden time dependence.
Neither requires a bound on stationary tails. Section 6 treats what
must happen when the first condition fails on a line. The separate
line theorem below allows a much weaker, exponentially weighted
spectral expansion but requires sparse support per row.

On a line there is a different route to finite spectral content. It
uses no concentration of the stationary probability and does not
need detailed balance, a centered norm bound or commutation of the
hidden steps. The extra hypotheses concern the time dependence of
individual rows and the absence of long intervals with uniformly
fast escape.

In this class the obstruction is stronger than finite frequency on
geodesics. **The entire reached spectrum must be finite.** Thus even
the first band on a circle cannot be realized in the class. In the
opposite direction, an exact directed line realization with the
specified sparse time dependence and infinite reached spectrum
requires arbitrarily long intervals with a uniform exponential
killed-chain rate. With ordinary local communication it also requires
exponential spatial variation of the stationary weights on such
intervals. All statements concern the original positive times and
fixed jump cap.

## 1. Hypotheses and theorem

Let \(K_s=e^{-sL}\) be heat on a compact connected Riemannian
manifold with probability volume, and use finitely many bounded real
marks including \(1\). Equally one can use the compact spectral
setting of [the placement criterion](realization.md) with positive
continuous kernels and a common positive kernel minorant on the
specified compact time interval. Use a countable set \(S\) of
measured positive times in that interval with an accumulation
point in \((0,\infty)\). All freely mixed words agree on a countable
stationary directed realization with bounded site marks and common
stationary probability \(\pi\). Order the positive-mass sites on
their separated line by consecutive integers. Every transition
\(P_s\) then has index displacement at most some \(A\ge1\).

Here is a condition on the time responses. Fix
\(0\le t_0<\inf S\). Assume
\[
      P_s(x,y)=\int_{[0,\infty)} e^{-(s-t_0)u}\,d\sigma_{xy}(u),
      \qquad
      \sup_x\sum_y\|\sigma_{xy}\|_{\rm TV}<\infty .
      \tag{X1}
\]
The measures may be signed. They need not be projection entries
or have any semigroup interpretation. Assume the union of their
supports in each row lies in at most \(b<\infty\) intervals of
length at most \(B<\infty\) in the coordinate \(\log(1+u)\).
The bound \(b\) and the widths are uniform. This allows both
arbitrary finite exponential sums with a bounded number of terms
and weighted coefficient norms, and continuous mixtures on a
bounded number of multiplicative bands. The band centers can vary
arbitrarily in space. The blank step on the hidden side need only
be stochastic at the measured times.

Take **any** fixed averaging probabilities \(p_s>0\) summing to
one, and put \(P=\sum_s p_s P_s\). For an interval \(I\) of
consecutive sites let \(P_I\) be its principal submatrix, and let
\(r(P_I)\) be its spectral radius. Work with the continuum space
reached from \(1\) by the marks and heat steps, as in
[SR](sumrank.md). Its energies are those with nonzero reached
eigenspace.

**Theorem X.** If the reached spectrum is infinite, there is
\(\eta>0\) and there are finite intervals \(I\) of arbitrarily
large cardinality satisfying
\[
                          r(P_I)\le 1-\eta .
                          \tag{X2}
\]
Equivalently, if \(r(P_I)\to1\) uniformly over intervals as their
length tends to infinity, the reached continuum is finite
dimensional. For a connected smooth manifold with continuous marks
this forces all marks to be constant. Indeed the powers of any
nonconstant continuous mark would be independent because its
range contains an interval and the volume has full support.

For comparison, [H6](rigiditycuts.md) gives an inverse-polynomial
deficit for each finite set below the visible dimension. Here the
deficit is uniform along some intervals of unbounded size, and
the theorem has no dimension-deficit requirement. The proof
uses the extra time information in (X1).

## 2. A nearly closed interval must realize every fixed spectral pattern

Assume for contradiction that the radii tend uniformly to one.
Take any sequence of intervals with lengths tending to infinity.
On a strongly connected principal block having the Perron root
\(\lambda=r(P_I)>0\), let \(v,w\) be positive right and left
Perron vectors, normalized by \(w^\top v=1\). Use on this block
\[
      R_s(x,y)=p_s P_s(x,y)\frac{v_y}{\lambda v_x},
               \qquad \nu_x=w_xv_x .
\]
The sum of the joint kernels \(R_s\) is stochastic, \(\nu\) is
stationary, and the [relative entropy per jump H3](rigiditycuts.md)
is \(-\log\lambda\to0\), by telescoping the logarithm of \(v\).
We use only the low-cost convergence argument of H3, not its
reversible-control conclusion. It applies to this countable
schedule as well. For clarity, make finite weak likelihoods
spanning the marks on both sides. Any fixed joint word of letters
and schedule labels has exponentially concentrated empirical
frequency on the continuum, by the common minorant for the
averaged heat and a bounded Poisson correction at each fixed block
length. The \(N\)-tick relative entropy after observation is at
most \(D(\nu\Vert\pi)-N\log\lambda\). The first term is finite
for each control. The binary entropy inequality on the deviation
event, sending \(N\to\infty\) first, proves convergence of each
fixed word by stationarity. The same argument includes marks at
both endpoints.

The fixed-length path law using these controls differs in total
variation from the one **started at \(\nu\) and using the original
steps** by at most \(\sqrt{-l\log\lambda/2}\) for \(l\) jumps,
by the chain rule and Pinsker. Divide by the positive product of
the prescribed schedule weights. It follows that every original
mixed word started at \(\nu\) tends to the continuum value.

Consider any finite list with one mark at each vertex of an
\(l\)-jump path, using the blank where needed. For each choice of
times its scalar is the Laplace transform, with origins \(t_0\),
of a signed measure in \(l\) variables. On the hidden side this
measure is
\[
    \sum_{x_0,\ldots,x_l}\nu_{x_0}
         \left(\prod_{j=0}^{l} d_j(x_j)\right)
            \bigotimes_{j=1}^{l}\sigma_{x_{j-1}x_j}.
    \tag{X3}
\]
Here \(d_j\) is the corresponding hidden mark. Total variation
is bounded uniformly for fixed \(l\) by (X1) and bounded marks.
Unoccupied edges have zero measures by Laplace uniqueness; thus
all paths have the stated propagation bound. On the continuum,
at a tuple of reached energies \((\lambda_1,\ldots,\lambda_l)\)
the coefficient is
\[
 e^{-t_0\sum_j\lambda_j}
 \langle1,M_{f_0}P_{\lambda_1}M_{f_1}
              \cdots P_{\lambda_l}M_{f_l}1\rangle .
 \tag{X4}
\]
In (X4) the subscripted \(P_{\lambda}\) denotes a continuum
spectral projection, not a measured hidden step. Increase \(t_0\)
slightly if necessary, retaining \(t_0<\inf S\). This only reduces
the variation bound in (X1). Then the continuum coefficient array
is absolutely summable, because \(\sum_\lambda e^{-t_0\lambda}\)
is finite by the heat trace, or by the Hilbert–Schmidt property
at half that time.

The signed measures (X3) converge on compactly supported continuous
tests to the atomic continuum measure (X4). Indeed the span of
\(e^{-(s-t_0)u}\), \(s\in S\), is dense in \(C_0([0,\infty))\).
A finite signed annihilator has Laplace transform zero by the
identity theorem in the right half-plane. Using positive integer
arguments and then the limit at zero, polynomial density after
the substitution \(z=e^{-u}\) kills the measure. Tensor products
give density in several variables by approximation on the compact
cube in these coordinates, with functions vanishing on its zero
faces. The uniform variation bound finishes the argument.

Consequently every fixed tuple with nonzero (X4), and any small
open neighborhoods of its coordinates, has a hidden path from
inside *every sufficiently long* interval whose successive row
supports meet the specified neighborhoods. Choose nonnegative
continuous bumps supported there isolating the single continuum
atom. A nonzero integral in (X3) requires at least one such path.
If arbitrarily long intervals failed, the preceding convergence
on that sequence would contradict this. To keep the entire path
inside a given interval, apply the assertion to its interior with
\(Al\) sites removed at each end. This costs only a fixed length
for the chosen pattern.

## 3. Arbitrarily long excursions to new energies

Work on the reached space and join energies \(\lambda,\mu\)
when \(P_\mu M_i P_\lambda\ne0\) for some mark. This is an
undirected graph by self-adjointness. The algebraic words using
marks and **individual** spectral projections on \(1\) are dense
there. Indeed the closed span is invariant under the projections
and marks, hence the heat steps. Conversely the reached space
reduces the heat steps and contains their spectral projections
applied to its vectors. In particular the graph is connected,
and words ending at a given energy span its finite-dimensional
space exactly.

Fix any threshold \(U\) in the coordinate \(a=\log(1+\lambda)\)
and any integer \(N\). We claim there is a nonzero scalar word
(X4) containing a consecutive stretch with distinguished labels
of \(a>U\), satisfying both properties below.

1. There are \(N\) distinguished labels whose \(a\)-coordinates
   have mutual distances greater than \(B+2\).
2. Consecutive distinguished positions throughout the stretch
   are at most two jumps apart.

It suffices to obtain a nonzero **operator** product with these
properties. Choose two endpoint words from the spanning assertion
with a nonzero matrix element and concatenate them, reversing
one of them. Consecutive equal projections may be retained with
a blank mark. Thus the product survives in a scalar coefficient.

If the energy graph is locally finite, every finite graph ball
around zero has only finitely many energies. Choose a distance
\(l_1\) so large that every energy at this distance or farther
has \(a>U\), using finiteness of the set below the threshold.
Recursively take \(l_{j+1}\) so large that all energies at this
distance or farther have \(a\) exceeding the largest value in
the ball of radius \(l_j\) by more than \(B+2\). An energy outside
the ball of radius \(l_N\) is reached by a nonzero product from
zero. After the last visit to distance less than \(l_1\), every
position can be distinguished. This suffix meets each chosen
distance, as required. No assertion that a shortest graph path
has a nonzero operator product is needed.

If instead an energy \(\lambda\) has infinitely many neighbors,
choose nonzero \(A_j=P_{\mu_j}M_{i_j}P_\lambda\) with the neighbor
coordinates \(a_j>U\) separated by more than \(B+2\). On the
fixed finite-dimensional input space pass to a subsequence on
which
\[
              B_j=A_j^* A_j/\|A_j^* A_j\|
                         \longrightarrow B_\infty .
\]
The limit is positive semidefinite of norm one. Choose \(N\)
different indices with distance from the limit below \(1/(2N)\).
The product of the corresponding \(B_j\)'s is within \(1/2\)
of \(B_\infty^N\) by telescoping. It is nonzero. Undoing the
scalar factors, this product makes \(N\) excursions from
\(\lambda\) to the selected neighbors and back. Merge successive
projections at \(\lambda\). The neighbor positions are distinguished
and are exactly two jumps apart. This proves both assertions.

## 4. The line forces simultaneous occupation

Call an interval of \(a\)-coordinates a palette. Say a site
meets it if the support of at least one measure in its row does.
For any fixed lower threshold \(U\) and any integer \(l\), there
is a **bounded** palette above \(U\) such that every sufficiently
long site interval contains an interval of \(l\) sites in which
the sites meeting that palette are within \(2A\) of every point.
One may take the nearby sites inside the \(l\)-interval when
\(l>4A\).

Indeed choose \(N>b(l+4A+2)\) in Section 3 and apply Section 2,
shrinking the neighborhoods to retain strict separation by
more than \(B\) among the selected \(N\). Take one bounded palette
containing all the distinguished neighborhoods above \(U\).
Every distinguished label occurs at a row of a hidden path in
the given long site interval. At most \(b\) of the selected \(N\)
can occur at the same row, by (X1) and the separation. The
distinguished row positions therefore span more than \(l+4A\)
indices. Successive such positions differ by at most \(2A\),
so the ordered gaps in their spatial range are at most \(2A\)
even if the path doubles back. This proves the assertion.

We can demand arbitrarily many disjoint palettes at once. More
precisely, prescribe \(q\) palettes with the indicated property,
choosing their actual ranges in succession **from the innermost
interval outward**. First choose a palette providing the final
interval length \(l>4A\), and let \(l_1\) be a sufficient input
length. Choose a second palette above the first by more than
\(B+1\), providing an interval of length \(l_1\), and obtain its
input length \(l_2\). Continue \(q\) times. In an input interval
of the last required length, apply the conclusions in reverse
order, nesting the output intervals. Each point in the final
interval has a row meeting each one of the \(q\) palettes within
distance \(2A\), possibly in the larger interval where that
palette was obtained. But a single row can meet at most \(b\)
of these palettes and there are at most \(4A+1\) such rows.
Taking \(q>b(4A+1)\) is impossible. This proves Theorem X.

The one-dimensional step matters. A long path on a higher-dimensional
lattice need not make its labels dense in any large box. The
argument also applies to any ordered bounded-width strip with
a bounded change of level per jump, by absorbing its width into
the index bound.

## 5. A sufficient condition directly on a heavy tail

Suppose the averaged step has
\[
               P(i,i+1),\ P(i+1,i)\ge c_0>0
\]
on each adjacent pair. If, uniformly over intervals \(I\) of
length \(l\),
\[
       \max_{i,j\in I}|\log \pi_i-\log\pi_j|=o(l),
       \tag{X5}
\]
then \(r(P_I)\to1\) uniformly. In particular Theorem X excludes
all infinite reached spectra in this case. The hypothesis allows
masses comparable to \((1+|i|)^{-p}\), \(p>1\), or to
\((2+|i|)^{-1}\log^{-p}(2+|i|)\) with \(p>1\), with arbitrary
bounded positive multiplicative oscillations. These are far
from the concentration used in the geodesic rank theorem.

Here are details of the flow estimate. For any interval \(F\) of
length at least \(2A+1\), let \(\partial F\) be its first and
last \(A\) sites. There is a constant \(C\) such that
\[
          -\log r(P_F)
               \le C\,\pi(\partial F)/\pi(F).
          \tag{X6}
\]
Restrict the stationary flows \(\pi_iP(i,j)\) to \(F\times F\).
At each end separately, the total lost outgoing and incoming
flows agree by zero net current through the index cut. No edge
can cross the entire interval. Match these losses in pairs
at each end. For a lost outgoing amount at \(i\) paired with
lost incoming amount at \(j\), send that amount along the
nearest-neighbor path from \(i\) to \(j\) inside the end region.
When \(i=j\) one may omit the pair. This gives a balanced
nonnegative flow supported on the original internal edges.
Its row masses \(m_i\) equal \(\pi_i\) except at the ends.
There they are bounded above and below by constant multiples
of \(\pi_i\). Indeed adjacent stationary masses have ratios in
\([c_0,c_0^{-1}]\), each end has fixed size, and at least one
nearest-neighbor edge remains at each site.

Normalize by row sums to get a transition \(R\) stationary for
\(\nu_i=m_i/\sum_{j\in F}m_j\). Its entropy cost against \(P\)
vanishes off \(\partial F\), and each boundary row costs a
bounded amount. A probability on an unchanged edge has ratio to
its original entry \(\pi_i/m_i\), and every augmented edge had
original probability at least \(c_0\). This gives cost at most
the right side of (X6). Starting both walks at \(\nu\), the
relative entropy of their \(k\)-jump laws equals \(k\) times
that cost. Since the control stays in \(F\) with probability one,
the original survival probability is at least the exponential
of minus this total cost by binary relative entropy. Taking
\(k\)-th roots gives (X6).

Inside an interval \(I\) of length \(l\), grow a central subinterval
by \(A\) sites at each end per enlargement. If the ratio in (X6)
is bounded below by a fixed positive number at every enlargement,
the masses grow geometrically for order \(l\) enlargements.
This contradicts (X5), since
\(\pi(I)/\pi_{\rm center}\le l\exp(o(l))\).
Thus some subinterval has ratio tending to zero, and monotonicity
of the killed spectral radius proves the claim. Equivalently,
in the presence of (X2), each sufficiently long interval there
has log-mass oscillation at least \(c l\) for a fixed \(c>0\).

## 6. A different obstruction with no sparsity or local mass hypothesis

This section drops the support restriction, the killed-radius
condition and all assumptions on local communication. It uses (X1)
with **unweighted** finite variation, \(t_0=0\). Consider a flat
\(d\)-torus with \(d\ge2\), any positive definite quadratic heat
energy \(Q(p)\) on the visible character lattice \(\mathbb Z^d\),
and both quadratures of generating characters in the mark span.
Use the line placement. For each visible energy \(u\), define
\[
       A_u(x,y)=\sigma_{xy}(\{u\}),\qquad
       w_J(x)=C^{-1}\sum_{u\in J,y}|A_u(x,y)|,\qquad
       C=\max(1,\sup_x\sum_y\|\sigma_{xy}\|_{\rm TV}).
       \tag{X7}
\]
Use zero on unoccupied integer addresses. For pairwise disjoint
finite palettes \(J\) the \(w_J\)'s sum to at most one.

**Theorem Y.** There exist disjoint finite sets \(J_i\) of visible
energies with \(\min J_i\to\infty\), uniformly bounded cardinalities,
and constants \(c,h,\delta>0\) independent of \(i\), with the
following properties.

* At arbitrarily large lengths \(N\) there are at least \(e^{hN}\)
  intervals of \(N\) addresses, each with average \(w_{J_i}\ge c\).
  Their arrays of hidden marks and entries \(A_u(x,x+e)\),
  \(u\in J_i,\ |e|\le A\), are pairwise separated by \(\delta\)
  in the entrywise maximum norm.
* The shift hull of the table of **all** these resolved coefficients
  and marks has shift-invariant probabilities \(\nu_i\) with
  \(\int w_{J_i}\,d\nu_i\ge c\) and metric entropy at least \(h\).
  A subsequence is separated in total variation by \(c/2\).

In particular neither unique ergodicity of the resolved table nor
the spatial tightness condition
\[
 \lim_{R\to\infty}\limsup_{N\to\infty}\sup_{|I|=N}
     \frac1N\sum_{x\in I}\sum_{u>R,y}|A_u(x,y)|=0
     \tag{X8}
\]
is compatible with the exact words. The supremum uses intervals,
and the sum in (X8) need only include visible energy atoms. There
is no restriction on the original stationary tails. The topology
here records spectral coefficients, which can be very faint in the
positive-time transition tables. We do not assert unique recovery
of the table from the observed letters.

### 6.1. Uniform tests translated in frequency

The Laplace uniqueness argument of Section 2, now with the original
stationary row \(\pi\), gives exact equality of every word of the
individual spectral coefficients. In particular one can replace
each continuum projection \(P_u\) by \(A_u\) in a scalar test.
Only finite trigonometric marks are needed in this section, so
on the continuum each fixed word visits finitely many frequencies
and the unweighted expansion is valid. Even if other measured
marks are present, only the chosen combinations are used.

Fix \(m\) large and let \(v\) range over \([-m,m]^d\cap\mathbb Z^d\).
Each \(v\) is reached from zero by a list of at most \(L=O(m)\)
available character shifts. Pad with zero shifts to length \(L\).
Take \(m\) so that
\[
                D=(2m+1)^d> V_*=1+4A(L+1).
\]
There is an integer vector \(a\) such that all the pairings
\(B_Q(a,v)\) are distinct, where \(B_Q\) is the polar form.
The excluded integer vectors lie in finitely many proper real
hyperplanes, which cannot cover the integer lattice by polynomial
uniqueness. Set \(p=t a\) with \(t\) a large positive integer.
Then the energies \(Q(p+v)\) are pairwise distinct, since their
differences have nonzero linear term in \(t\).

Start each list with the projection \(P_{Q(p)}\), shift by the
prescribed increments, and project after each shift to the energy
of the corresponding translated partial sum. Call these operators
\(U_v\), reading from right to left. They obey
\[
                 U_v^* U_w e_p=\delta_{vw}e_p .
                 \tag{X9}
\]
Indeed the wrong terminal energy is killed. On a matching pair
the shifts are undone exactly. Multiplicity of the projections is
irrelevant. All labels are in the fixed-size palette \(J(p)\) of
energies of the translated partial sums, including the initial
energy. Pass to increasing values of \(t\) so that the palettes
are disjoint and tend to infinity.

Prepare the character \(e_p\) from the unit by any fixed list of
shifts and corresponding projections and use the reversed adjoint
at the other end. Its cost may depend on \(p\). Between these
preparations place \(k\) alternating pairs (X9), with row and
column indices exchanged at every even position. Keep both
neighboring projections at each join, with a blank letter between
them. The scalar matrix is \(I_{D^k}\). Every pair costs exactly
\(2(L+1)\) transitions. On the hidden side use the corresponding
signed coefficients and the **formal** reversed lists, with no
adjoint assumption. The interior path multiplicities and absolute
costs are bounded by \(C_1^k\), uniformly in \(p\), by (X7) and
bounded marks. This uniformity is the reason for translating
spectral selectors instead of normalizing a heat step on high modes.

### 6.2. Range and spectral mass along a path

Take \(k\) even. Cut between the two halves of each pair. For
a fixed tuple of relative cut displacements the initial and final
preparations lie on the row side. There are at most \(V_*^{k-1}\)
tuples. All interior paths stay within \(B_0 k\) of the first
cut for a common integer \(B_0\), for instance \(2A(L+1)\).
Fix a small \(\theta>0\). The part with the entire interior
path staying within \(\lfloor\theta k\rfloor\) of the first cut
has rank at most
\[
       V_*^{k-1}
       \binom{\lceil C_2(1+\theta k)\rceil+C_3 k}
             {\lceil C_2(1+\theta k)\rceil}.
       \tag{X10}
\]
Indeed the path restriction factors separately over the segments
between cuts. With the displacements fixed the column entries
are polynomials of degree at most \(C_3 k\) in at most
\(C_2(1+\theta k)\) array variables, counting marks and palette
coefficients at relative offsets. For each monomial the coefficient
vector is independent of the first cut location. Summing row
factors against that monomial costs one rank. The same estimate
holds on any specified subset of first cut locations. Choose
\(\theta\) small enough that the exponential rate in (X10) is
strictly below \(\log D\).

Now let \(N=2B_0 k+1\). Call a first cut location active if its
centered \(N\)-interval has average \(w_{J(p)}\ge c\), with \(c>0\)
to be fixed. A path leaving the small interval must depart from at
least \(\theta k/(2A)\) distinct interior sites for all large \(k\),
by bounded jumps. If the center is inactive, the sum of \(w_{J(p)}\)
over those sites is at most \(cN\). By the arithmetic-geometric
mean inequality, the product of the absolute interior coefficients
on this path is bounded by
\[
             C^{2(L+1)k}(C_4 c)^{\theta k/(2A)}
\]
for \(C_4 c<1\). Use (X7) once per distinct departure site and
the crude bound \(C\) for all remaining factors. The number of
interior paths per initial site is at most exponential in \(k\);
all mark costs and matrix dimensions are also at most exponential
with uniform constants. Integrate against the initial preparation
and bound the final preparation in sup norm, costing a fixed
factor depending only on \(p\). Choosing \(c\) sufficiently small
therefore gives operator norm less than \(1/4\) for the inactive
large-range part at all sufficiently large \(k\) for each \(p\).
No estimate on the stationary mass of the centers was used.

### 6.3. Entropy at each high palette

Cover the active arrays by \(M_k\) balls of a small fixed radius
\(\delta\) in sup norm. For the full contribution of active
centers, fix a relative tuple and a ball, and expand the column
factors in differences from its center, retaining degrees through
\(\lfloor\alpha k\rfloor\). Centers may be chosen among the
arrays themselves. The number of retained monomials is at most
\[
           \binom{\lceil C_5 k\rceil+\lfloor\alpha k\rfloor}
                 {\lfloor\alpha k\rfloor}.
\]
The operator-norm error summed over all centers and tuples is
at most \(C_p C_6^k\delta^{\alpha k}\). To see this, each path
product has only \(O(k)\) factors, bounded uniformly before the
two preparations, and each omitted term has at least \(\alpha k\)
small differences. The original number of paths per starting site,
the monomial expansion costs and both matrix dimensions cost only
exponential factors. Assign each first cut to a single covering
ball before summing absolute values, so there is no \(M_k\) factor
in the error. The fixed initial row has finite absolute mass and
the final column is bounded, accounting for \(C_p\).

Choose \(\alpha>0\) sufficiently small that the binomial coefficient
times \(V_*^{k-1}\) still grows strictly slower than \(D^k\).
Then fix \(\delta>0\) small enough to make the error less than
\(1/4\) for all large \(k\) at each \(p\). Combine the active
approximant with the inactive small-range part from (X10). The
result is within \(1/2\) of the identity and has full rank, forcing
\(M_k\ge e^{hN}\) for a uniform \(h>0\). A maximal separated
family at the chosen radius provides the asserted intervals.

For completeness take the compact shift hull of the bounded arrays
in the product topology, recording the countable list of all the
coefficient coordinates and the finite mark list. Let \(\omega_N\)
be uniform on the separated family, each array translated to begin
at index zero, and pass to a weak limit of
\(\nu_N=N^{-1}\sum_{j=0}^{N-1}S_*^j\omega_N\), with \(S\) the
shift. This invariant limit \(\nu_i\) satisfies the integral
bound by continuity of the finite-coordinate function \(w_{J_i}\).
For a partition \(\mathcal P\) of the finite local palette and
mark coordinates into boxes of diameter less than \(\delta\)
with boundaries of zero \(\nu_i\)-measure,
\(H_{\omega_N}(\mathcal P^N)\ge hN\), where superscripts denote
joins of successive shifts. For a fixed block size \(l\), split
the \(N\) positions into \(l\)-blocks in each residue class,
using at most \(2l\) boundary positions per class. Subadditivity
and concavity give
\[
      H_{\nu_N}(\mathcal P^l)
          \ge l h-2l^2\log|\mathcal P|/N .
\]
Pass to the limit and then let \(l\to\infty\) to obtain the
entropy assertion. Finally every finite sum of the \(w_{J_i}\)'s
is bounded by one throughout the hull by continuity. Against
each fixed earlier measure their integrals therefore tend to zero.
Select a subsequence on which each new integral against every
earlier measure is below \(c/2\). Testing variation with the
new function in \([0,1]\) proves the separation in Theorem Y.

## 7. Geodesic frequencies from spatial tightness, without stationary concentration

This is the direction back to the geodesic problem. It works in any
placement dimension and at arbitrary continuum multiplicity. Let
\(M\) be a closed connected Riemannian manifold of dimension \(d\)
with smooth measured marks including the blank, cyclic for heat and
the measured multiplications from \(1\). Use the mixed-time hypotheses
of Section 1, but take **(X1) with \(t_0=0\)** and no sparsity
condition. Use integer addresses in \(\mathbb Z^n\) with sup-norm jump
cap \(A\), obtained by scaling and rounding if needed. Write
\[
       W(l)=(1+2Al)^n,\qquad
       w_{>R}(x)=C^{-1}\sum_{\lambda>R,y}|A_\lambda(x,y)|
\]
using (X7) and zero at vacant addresses. Here and below the sum is
over continuum energies. Suppose
\[
  \lim_{R\to\infty}\ \limsup_{N\to\infty}
    \sup_{\substack{F\subset\mathbb Z^n,\ |F|=N\\
                    F\text{ connected by unit lattice steps}}}
           \frac1N\sum_{x\in F} w_{>R}(x)=0 .
           \tag{X9a}
\]
For \(n=1\) this is exactly (X8). In any dimension it holds if the
row tails tend uniformly to zero, and allows exceptional sites of
vanishing upper density along connected sets. It places no condition
on \(\pi\). It is a condition on the visible atoms of the time
responses, not on the spectrum of a hidden transition.

**Theorem Z.** On every complete affinely parametrized geodesic
\(\gamma\), the measured functions have finite trigonometric
expansions in the affine time. Write \(S_\gamma\) for the union of
their frequencies including zero. Then
\[
                      |m S_\gamma|\le W(2m+2),\qquad m\ge1 .
                      \tag{Z1}
\]
In particular the rational rank of \(S_\gamma\) is at most \(n\).
Thus all rank-\(d\) torus examples with generating characters require
\(n\ge d\) in this class. The proof replaces the stationary
concentration in [the geodesic rank theorem](review-multiplicities.md)
by the spatial test (X9a), at the cost of a larger jump radius.
It does not use finite spectral propagation of multiplication by a
mark, and it proves no such finite propagation.

The proof is split into a uniform matrix estimate, a microscopic
count and a continuum phase-space test. All high-frequency
parameters are on the fixed continuum. The discrete spacing, jump
cap, readout and measured times are held fixed.

### 7.1. A dimension-independent product estimate

Let \(B_1,\ldots,B_s\) be positive semidefinite contractions on a
complex \(r\)-space. Let \(a_j\) count eigenvalues of \(B_j\)
at least \(\delta>0\), and define
\[
     \rho_q=\limsup_{k\to\infty}
            \left(\sum_{|w|=k}\|B_w\|^q\right)^{1/k},\qquad
     b=\sum_j a_j/r .
\]
Then for every \(q>0\),
\[
              \rho_q\ \ge\ (\delta/e)^q
                    \sum_j (a_j/r)^{1+q}
                  \ \ge\ (\delta/e)^q s^{-q} b^{1+q}.
                  \tag{Z2}
\]
The point is the absence of a loss depending on \(r\).

Use the [SR gauge](sumrank.md),
\(g(x)=\sum_{k\ge0} t^{-k}\sum_{|w|=k}\|B_w x\|^q\) for
\(t>\rho_q\), and a basis \(x_1,\ldots,x_r\) maximizing the absolute
determinant in \(g\le1\). This compact set contains a ball, and each
basis vector has \(g=1\). Also \(\sum_j g(B_jx)\le t g(x)\).
The elementary symmetric polynomial of order \(a_j>0\) in the
eigenvalues of \(B_j\) is at least \(\delta^{a_j}\). In the
maximizing basis at least one principal minor on an \(a_j\)-set
\(I\) therefore has modulus at least
\(\delta^{a_j}/\binom r{a_j}\). **Replace all the columns in \(I\)
at once** by \(B_j x_i/g(B_j x_i)^{1/q}\). The nonzero minor
ensures the denominators are positive. The resulting determinant
ratio is precisely that minor divided by the product of the
normalizing factors. Maximality bounds the ratio by one. Thus
\[
   \sum_i g(B_j x_i)
        \ge a_j\delta^q \binom r{a_j}^{-q/a_j}
        \ge a_j(\delta a_j/(er))^q .
\]
Sum over \(j\), use \(rt\) as the upper bound and decrease \(t\)
to \(\rho_q\). Convexity proves the second inequality of (Z2).
An entrywise determinant expansion instead would lose a factorial.

### 7.2. A high-energy test that cannot exceed the cut capacity

Fix \(m\ge1\), \(D_*=W(2m+2)\), and a finite bound \(s\). Consider
finite continuum spectral windows lying wholly above energy \(R\).
In each window let \(E\) be a nonzero sum of eigenspaces and
\(T_1,\ldots,T_s\) contractions from \(E\) to mutually orthogonal
spectral subspaces in the window, extended by zero on \(E^\perp\).
Allow zero maps. Assume each \(T_i\) is a sum over energy lists in
that window of the form
\[
       \sum_{\lambda_0,\ldots,\lambda_m}
        c(\lambda_0,\ldots,\lambda_m)
        P_{\lambda_m} M_{i_m} P_{\lambda_{m-1}}
              \cdots M_{i_1} P_{\lambda_0},
       \tag{Z3}
\]
or a uniformly bounded number of such sums, with coefficients
uniformly bounded independently of the window. The measured marks
are fixed, including the blank. The sums need not separate in the
energy variables. Then for every fixed \(a>0\),
\[
     \limsup_{R\to\infty}
       \frac{\sum_i \operatorname{rank}_{a} T_i}{\dim E}
                       \le D_* ,
                       \tag{Z4}
\]
where \(\operatorname{rank}_a\) counts singular values at least \(a\).
The assertion is uniform over the indicated families with fixed
bounds.

Suppose otherwise, with a surplus \(\kappa>0\) along windows
escaping to infinity. Apply (Z2) to \(B_i=T_i^*T_i|_E\) at
\(\delta=a^2\). Choose a fixed small \(q>0\) so every window has
\(\rho_q>D_*+3\kappa/4\). It follows that for infinitely many \(k\)
there are at least \((D_*+\kappa/3)^k\) words with
\(\|B_w\|\ge e^{-b_0 k}\), for one fixed large \(b_0\). Indeed
the omitted terms in the defining sum cost at most
\((s e^{-q b_0})^k\), and every term is at most one.

The endpoint cost for each window can be paid once. Choose an
orthonormal basis of \(E\). For each \(k\), a pair of basis
vectors \(u,v\) has at least \((D_*+\kappa/3)^k/r^2\) of these
matrix elements of modulus at least \(e^{-b_0 k}/r\), where
\(r=\dim E\). Both vectors have exact finite preparations by
spectral-projection lists on \(1\) by cyclicity and Section 3.
Form the alternating pairs \(T_i^*T_j\) with the two indices
exchanged at every other position, between these endpoints.
By orthogonal output spaces and return to \(E\), the resulting
matrix is diagonal with entries \(\langle u,B_w v\rangle\).
In particular it has at least the indicated number of singular
values above the threshold. Here \(k\) tends to infinity **at
each fixed window**.

On the hidden side evaluate each spectral projection in these
finite lists by its atom \(A_\lambda\). Equality follows by
Laplace uniqueness at the individual energy tuples. For general
smooth marks this extraction is justified by first exponentially
weighting all variables at any \(0<t_0<\inf S\), as in Section 2,
and then undoing the weight on the selected finite tuples.
Use formal reversal for \(T_i^*\). Each entire matrix \(T_i\) or its
formal reverse now gives just one hidden step of range at most
\(A(m+1)\) with absolute row sum bounded by
\[
                         C_0 w_{>R}(x)
                         \tag{Z5}
\]
at site \(x\). To verify this, sum the absolute values in (Z3)
over paths and all the energy indices. The first edge costs at
most \(Cw_{>R}(x)\), every later edge at most \(C\), and the other
factors are uniformly bounded. This is where unweighted variation
is needed. The finitely many endpoint lists have finite costs,
allowed to depend on the window.

Each matrix entry is now a sum over \(2k\) interior steps,
alternately carrying indices from the row and column strings.
Cut between the two halves of each pair. Relative cut tuples
number at most \(D_*^{k-1}\). Keep first the paths visiting at
most \(\theta k\) different interior addresses, including the two
endpoints. Their matrix has rank at most
\[
         D_*^{k-1}\exp[O(\theta\log(1/\theta))k+o(k)] .
         \tag{Z6}
\]
For details, the visited set relative to the first cut is
connected by steps of range \(A(m+1)\) and contains zero. The
number of sets of size \(j\) is at most \(C_1^j\), by recording a
depth-first walk of length \(2j-2\) along a spanning tree. Specify
the exact visited set by inclusion-exclusion over its subsets,
at extra cost at most \(2^j\). Confinement to one subset factors
independently between cuts once the relative tuple is fixed.
One may fix the first and last index labels of both strings at
cost bounded in terms of \(s\) and put the exterior factors on
the row side. The column factors are then polynomials of degree
at most \(2k\) in \(O(j)\) entries of the **whole** hidden steps
from (Z5), by the fixed degree bound on neighboring addresses.
Their monomial count is \(\binom{O(j)+2k}{2k}\). Summing over
the first cut address costs only one rank per monomial as in
(X10). These bounds prove (Z6), with constants independent of
the window. Choose \(\theta\) small enough that its rate is
strictly below \(\log(D_*+\kappa/3)\).

For every remaining path there are at least \(\theta k-1\)
distinct departure sites. Its visited set can be enlarged to a
unit-connected set of cardinality at most a fixed multiple of the
original size, by filling in the edges of a spanning tree with
unit steps. By (X9a), for any \(\varepsilon>0\), once \(R\) is
large enough and then \(k\) is large enough, the average of
\(w_{>R}\) on these departure sites is less than \(\varepsilon\).
Use (Z5) once per distinct departure site, the crude bound \(C_0\)
elsewhere, and arithmetic-geometric mean. The operator norm of
the remaining matrix is at most
\[
                    C_E C_2^k\varepsilon^{\theta k-1}.
\]
Here \(C_E\) covers the fixed endpoints and \(C_2\) covers the
matrix size, the bounded number of choices per jump, and \(C_0\).
Choose \(\varepsilon\) sufficiently small **before** choosing \(R\).
This bound is below \(e^{-b_0 k}/(2r)\) for large \(k\), contradicting
the continuum singular-value count by (Z6). This proves (Z4).

### 7.3. Grouping nearby energies without losing the rank bound

Take the cotangent annulus
\(\Omega=\{(x,\xi):1/2<|\xi|_x<1\}\), let \(E_h\) project onto
energies \(1/(4h^2)\le\lambda\le1/h^2\), and put \(D_h=hL/2\).
Here \(h\downarrow0\) is a probe of large continuum frequencies.
For the kinetic geodesic flow \(G^t\), take any fixed finite
linear combination \(g\) of products of at most \(m\) translated
marks \(f_i\circ G^t\), with marks lifted from the base. Replace
each translated factor by
\[
            e^{itD_h}E_h M_i E_h e^{-itD_h}
\]
and the constant by \(E_h\), obtaining \(A_h\) on \(E_hL^2\).
Write \(A_h(t)=e^{itD_h} A_h e^{-itD_h}\) and take any fixed
finite list \(t_1,\dots,t_N\). We claim that for every \(a>0\)
\[
   \limsup_{h\downarrow0}
       \frac{\operatorname{rank}_a[ A_h(t_i+t_j)]_{i,j=1}^N}
            {\operatorname{rank} E_h}\le D_* .
            \tag{Z7}
\]

The operators \(A_h\) and \([D_h,A_h]\) have uniformly bounded
norms. For the commutator use the first-order formula for
\([L,M_i]\) and \(\|\nabla E_h v\|_2\le h^{-1}\|v\|_2\),
then the product rule. Take a smooth compactly supported function
\(\chi\) equal to one near zero. Replace \(A_h\) by \(\widetilde A_h\)
whose \(\mu,\lambda\) block is multiplied by
\(\chi(h(\mu-\lambda)/(2R_0))\). Fourier inversion represents
this as the integral of \(A_h(t/R_0)\) against a rapidly decaying
density of total integral one. Since
\(\|A_h(t)-A_h\|\le C|t|\), the norm error is
\(O(1/R_0)\) uniformly in \(h\). Choose \(R_0\) large so that the
error on the entire \(N\)-matrix is below \(a/4\).

Bin the eigenvalues of \(D_h\) into intervals of width \(\beta\)
and let \(F_j\) denote the corresponding nonzero projections in
the annulus, with representatives \(d_j\). In the time conjugations
of \(\widetilde A_h\), replace \(D_h\) by \(\sum d_j F_j\). The
error on the whole matrix is below \(a/4\) for fixed sufficiently
small \(\beta\), since the times are fixed. The block from bin \(j\)
to bin \(i\) is now a numerical rank-one time matrix of norm \(N\)
tensored with
\[
                         F_i\widetilde A_h F_j .
\]
There are at most \(s\) nonzero blocks in each block row and
column, for a fixed \(s\) depending on \(R_0,\beta,\chi\) but
independent of \(h\). This follows from the support of \(\chi\).
Discard singular values of these latter operators below
\(a/(4Ns)\). The error on the whole matrix is at most \(a/4\)
by the row and column sum bound on the block norms. The remaining
matrix has rank at most the sum of the retained counts.

For fixed input bin \(j\) these blocks have orthogonal outputs.
After one common normalization they are contractions of type (Z3)
with coefficients bounded independently of \(h,i,j\). Indeed the
annulus cutoffs restrict all intermediate energies, all phase
factors have modulus one, and the extra factor \(\chi\) depends
only on the endpoints. In products shorter than \(m\) insert
blank marks with repeated projections, imposing equality of the
corresponding indices in (Z3). Apply (Z4) at the fixed normalized
threshold. It gives a sum at most
\((D_*+o(1))\operatorname{rank} F_j\), uniformly over the input bins.
Sum over \(j\). Since all discarded errors total strictly less than
\(a\), this proves (Z7). There is no factor from the number of
bins, the multiplicities or the length of the time list.

### 7.4. Phase rank and complete geodesics

The packet argument of
[RG §3.2](review-multiplicities.md) on the annulus gives
\[
       \int_\Omega
         \operatorname{rank}[g(G^{t_i+t_j} z)]_{ij}\,dz
                   \le D_* |\Omega|.
                   \tag{Z8}
\]
Here are the details needed for the thresholded version. Use
the smooth Bessel packets there in boxes of side \(\sqrt h\),
now retaining centers a fixed positive distance inside the annulus.
The packets have squared norm \(>1-\eta\), phase cell volume
\((2\pi h)^d\), and Bessel bound one. The local fixed-time
conjugation calculation in RG applies without any spectral
propagation assumption on the mark. Every inserted annulus
cutoff keeps the packet to \(o(1)\) by the energy margin, so
products act on it to \(o(1)\) as the scalar symbol at its center.
For each singular value of the numerical matrix exceeding
\(\delta>0\), use the corresponding right packet vector divided
by that singular value. Its image is within \(o(1)/\delta\) of
the associated left packet vector. Projection of the latter onto
the orthogonal complement of the output singular space at threshold
\(a\) thus has norm at most \((a+o(1))/\delta\). The left packet
vectors together have Bessel bound one, so summing their squared
projections controls the count by (Z7). Weyl's law on the annulus
gives \((2\pi h)^d\operatorname{rank} E_h\to|\Omega|\).
Use lower Riemann approximation at the open threshold \(\delta\),
then take \(a\downarrow0\), remove the packet and volume losses,
and finally take \(\delta\downarrow0\). This proves (Z8).

Increase the finite time sets through the rationals. By continuity
the resulting rank is the dimension of the span of time translates
of the signal. Finite-dimensional translation spaces of bounded
continuous functions carry a continuous isometric group in the
supremum norm, hence a finite trigonometric representation by
averaging an inner product over the compact closure. At \(m=1\)
we obtain finite trigonometric expansions almost everywhere.
Positive rescaling of a velocity changes time scale and preserves
this property, so it holds almost everywhere in the tangent bundle.
For general \(m\), take finite collections of products of up to
\(m\) rational translates. A generic linear combination has the
whole frequency union on almost every such trajectory, by Fubini
and avoidance of finitely many cancellation hyperplanes at each
trajectory. The ranks are measurable by countable evaluations.
Increasing the collections exhausts \(mS_\gamma\), since rational
translates span the individual exponentials of each trigonometric
sum. Thus the integral of \(|mS_\gamma|\) over \(\Omega\) is at
most \(D_*|\Omega|\).

For clarity, one can promote this average to every geodesic
without assuming analyticity of an exceptional signal. Form the
countable collection of all products of up to \(m\) time derivatives
of the marks, including derivative order zero. Take the matrix of
their time derivatives of every order at zero. On trigonometric
trajectories its rank is \(|mS_\gamma|\) by Vandermonde inversion.
At any base point all its entries are polynomials in the velocity.
The integral bound gives a positive-volume set of base points at
which the rank is at most \(D_*\) for a positive-measure set of
velocities, hence for all velocities by polynomial vanishing.
For almost every other base point, almost every initial velocity
has trigonometric signals. A positive-measure set of its velocities
hits the preceding base set at time one, since the exponential map
is onto and sends null sets to null sets on countably many bounded
charts. On the trigonometric trajectories among these velocities,
translation preserves the frequency count. Thus at this new base
point the same jet minors vanish on a positive-measure set of
velocities and therefore identically. We have proved the count
bound almost everywhere.

Finally take the joint translate space of **all** products of up
to \(m\) rational translates, using ordinary time evaluations.
Its finite evaluation minors above size \(D_*\) vanish almost
everywhere, hence everywhere by continuity in the phase point.
This gives a finite-dimensional translation space on every
trajectory and the same count bound by the trigonometric argument.
It proves (Z1), including zero velocities. Rationally independent
frequencies give at least \(\binom{m+r}{r}\) sums for a list of
size \(r\), proving the dimension assertion.

### 7.5. Recovering the single-step radius

In fact (Z1) improves to
\[
                          |mS_\gamma|\le W(m+1).
                          \tag{Z9}
\]
We give the refinement separately because it uses both directions
of each significant block and the bounded number of neighboring
energy bins, whereas (Z4) can be used at a single input.

Write \(D_0=W(m+1)\). In place of (Z4) take a group of at most
\(s_0\) input and output bins, orthogonal spaces \(E_i\) of
dimensions \(r_i\), with contractions \(T_{ij}:E_j\to E_i\)
of type (Z3) on all ordered pairs. If
\(a_{ij}=\operatorname{rank}_{a} T_{ij}\), then
\[
       \limsup_{R\to\infty}
          \frac{\sum_{ij} a_{ij}}{\sum_i r_i}\le D_0 .
          \tag{Z10}
\]
For the proof, including the diagonal and without needing identity
maps in the smooth-filter extension below, use a doubled index set
consisting of two copies of each bin, keeping every original
map from the first to the second copy and its adjoint on the
reverse edge. There are no other edges. This doubles both totals.
The two copies serve just as bookkeeping. In a product start
with the first or second copy as prescribed and alternate the
copy at every position. Distinct bins **within** either copy
are orthogonal, which is all the cut proof requires.

Set \(s'=2s_0\), use the doubled counts and write
\(b=\sum a_{ij}/\sum r_i\). For all products along composable
strings define \(\rho_q\) as in (Z2). The multispace gauge of
[RM §2.3](review-multiplicities.md), with simultaneous column
replacement, gives
\[
                         \rho_q\ge(a/e)^q (s')^{-q} b^{1+q}.
                         \tag{Z11}
\]
Indeed for \(t>\rho_q\) on each starting space take the sum
defining \(g\) with all paths from that space, and choose its
own maximum-volume basis. Write \(d_{ij}\) for the sum of the
output gauge on the \(T_{ij}\)-images of the starting basis.
Then \(\sum_i d_{ij}\le t r_j\). For a reciprocal pair of
rank count \(l=a_{ij}>0\), the sum of the principal \(l\)-minors
of \(T_{ji}T_{ij}\) is at least \(a^{2l}\). Expanding the
composition by Cauchy–Binet produces two reciprocal \(l\)-minors
with product of absolute values at least
\(a^{2l}/(\binom{r_i}{l}\binom{r_j}{l})\).
Replace simultaneously the selected columns of each **target**
basis by the normalized images of the selected source columns.
The two gauge inequalities and arithmetic-geometric mean give
\[
      \sqrt{d_{ij}d_{ji}}\ge
             l(a/e)^q (l/\sqrt{r_i r_j})^q.
\]
Pair opposite terms, sum, and use convexity with weights
\(\sqrt{r_i r_j}\), of total at most \(s'\sum_i r_i\). This
gives (Z11) after decreasing \(t\) to \(\rho_q\).

If (Z10) fails by a fixed amount, (Z11) again produces
\((D_0+\kappa)^k\) products of size at least \(e^{-b_0 k}\)
at infinitely many lengths for uniform \(\kappa,b_0>0\).
Fix their initial copy and endpoint bins and two basis coordinates
on a subfamily at only a fixed loss for each window. Index the
matrix by these strings of bins, taking the odd transitions from
the row string and the even transitions from the column string.
The endpoints are fixed. Any mismatch at an internal bin gives
zero by orthogonality. Thus the selected scalar matrix is
diagonal as in Section 7.2. On the hidden side cut between
successive transitions. Now each interior step is one whole
block of range \(A(m+1)\), giving at most \(D_0^{k-2}\)
relative cut tuples. The proof of (Z6) works with this bound
and the finitely many block types, including the two orientations.
If the first or last transition carries a column index, first
fix its two labels in the selected subfamily at bounded loss,
so both endpoint preparations can be included in the row factors.
The large-set bound uses (Z5) just as before. This contradicts
the diagonal count.

Finally in Section 7.3 the bin list may be long. Partition its
integer bin indices into consecutive groups of length \(s_0\)
with an offset uniform modulo \(s_0\), including empty bins.
Every significant pair has index distance at most a fixed \(s\),
so its chance of retention is at least \(1-s/s_0\). Apply (Z10)
to each group for fixed \(s_0\), sum, average, and then let
\(s_0\to\infty\) **after** the high-frequency limit. This proves
(Z7) with \(D_0\), which gives (Z9).

## 8. An alternative requiring no Laplace measures on hidden edges

Here is a regularity criterion for the same sharp geodesic bound.
Keep the geometry, smooth marks and cyclicity of Theorem Z.
Replace (X1), (X7) and (X9a) entirely by the following hypotheses.

* The entries of the given transitions admit holomorphic extensions
  \(P_z(x,y)\) to \(\Re z>0\) with common locally bounded absolute
  row sums. Assume for \(0<u\le1\) a bound
  \[
      \sup_x \sum_y |P_{u+iv}(x,y)|\le C(1+|v|)^C .
      \tag{Z12}
  \]
* For any fixed \(T>0\) set
  \[
    b_{h,T}(x)=h^{-1}\int_{-Th}^{Th}
            \sum_y |P_{h^2+iv}(x,y)-P_{h^2}(x,y)|\,dv .
  \]
  Assume
  \[
      \lim_{h\downarrow0}\limsup_{N\to\infty}
        \sup_{|F|=N}\frac1N\sum_{x\in F}b_{h,T}(x)=0 ,
        \tag{Z13}
  \]
  with the same connected lattice sets as in (X9a).

There is no positivity requirement on any extrapolated kernel. In
particular \(P_{h^2}\) need not be a Markov transition, and no
limiting kernel at zero is needed. Only the fluctuations on the
indicated short vertical segments are tested. If the entries are
uniformly continuous at zero in the closed right half-plane, (Z13)
holds under the fixed degree bound. Here (Z12) is still required.

**Theorem Z′.** These hypotheses imply the sharp bound (Z9).

### 8.1. Implementing smooth filters

By analyticity the zero entries outside the common jump cap remain
zero. All scalar word identities extend jointly to the right
half-planes by successive one-variable identity theorems. On the
hidden side uniform absolute convergence on compact subsets comes
from the stationary initial mass and the locally bounded row sums.
Therefore we may use a smooth compactly supported spectral
multiplier \(\phi(L)\) as a single step. At any fixed \(0<u\le1\)
Fourier-invert \(e^{u\lambda}\phi(\lambda)\) against the steps
\(K_{u+iv}\) on the continuum and use the identical integral of
\(P_{u+iv}\) on the hidden side. The Fourier weight has rapid decay,
so (Z12) justifies Fubini in every fixed finite word. In particular
one can isolate every individual continuum spectral projection
for the fixed endpoint preparations. These integrals are a way
of deriving identities from the measured words.

For the interior semiclassical tests replace the sharp annulus
cutoff by a smooth multiplier \(g(h^2L)\), equal to one on the
annulus in Section 7 and supported in a slightly larger annulus
away from zero. At the two ends of a bin block we will also use
a smooth bin mask
\[
       \psi((h\lambda/2-d_j)/\beta)
\]
with fixed smooth profile on the unit bin, supported strictly
inside it and bounded by one. Incorporate into each multiplier
at either end any fixed annulus factors and the phase
\(e^{it h\lambda/2}\), with \(t\) in a fixed finite list except
for the additional averaging in Section 8.2.

For an endpoint multiplier implement the preceding Fourier
formula with \(u=h^2\). After changing variables to the bin
coordinate, the absolute integration density is at most
\[
            C_p h^{-1}(1+|v|/h)^{-p}\qquad(p>0)
            \tag{Z14}
\]
for any fixed \(p\), uniformly in the bins intersecting the
enlarged annulus. Indeed the rescaled profiles have common
compact support and uniformly bounded derivatives of every
fixed order, since \(h d_j\) stays bounded. Modulating by
the bin center changes only the phase of the transformed
profile. The integral of the density **with its complex signs**
is zero since the multiplier vanishes at \(\lambda=0\).
Subtract \(P_{h^2}\) inside the integral. Splitting at \(|v|=Th\)
and using (Z12) gives a bound on the hidden absolute row sums
of the form
\[
                    C_p b_{h,T}(x)+o_{T\to\infty}(1)
                    \tag{Z15}
\]
uniformly in \(h\le1\). For internal annulus multipliers without
the bin mask the Fourier weights have width \(O(h^2)\) centered
at a shift \(O(h)\), by the same change of variables. Their
weighted \(L^1\) norms against (Z12) are uniformly bounded.
Thus all interior block steps have uniformly bounded absolute
row sums.

### 8.2. Smooth block comparison

In the proof of (Z7) and (Z9), make the following changes.
Use \(g(h^2L)\) in place of each sharp annulus cutoff in \(A_h\),
padding with blank factors if necessary. The packet argument
inside the original annulus is unchanged. For the upper bound
count the dimension of the **enlarged** annulus. The loss in
the Weyl constant tends to zero as this enlargement shrinks
after the proof.

The frequency-difference factor \(\chi\) in Section 7.3 is
implemented by integrating the conjugated list as explained
there. This adds a time parameter \(\tau\) to the two endpoint
phases. The rapid Fourier decay in \(\tau\) absorbs all polynomial
growth in (Z12) and in the constants of (Z14). More explicitly,
on a fixed bounded set of \(\tau\) use (Z15) uniformly. Outside
that set the crude row bound is at most a constant times
\((1+|\tau|)^C\) after rescaling each of the two endpoint
Fourier weights. The resulting tail tends uniformly to zero.
The argument applies equally to formal adjoints.

Use the hard bins first for rounding the conjugating phases
as in Section 7.3. Then replace the two hard bin projections
in each block by the smooth masks above, equal to one except
within a relative width \(\zeta\) at each end. The number of
eigenvectors in the boundary strips, counted with multiplicity,
can be made at most \(2\zeta\) times the dimension of the enlarged
annulus. Choose the common bin offset by averaging uniformly
over one bin width. The change to the whole time matrix
therefore has rank at most \(4N\zeta\) times that dimension,
by decomposing the change into one term per endpoint. The
number of neighboring bins stays bounded, and the smoothed blocks
still have mutually orthogonal source and target bin spaces
where required. Use (Z10) for these blocks. Its proof needs only
the fixed propagation, the uniform absolute row bounds, and the
fact that the averages of a common row bound on all sufficiently
large connected sets become arbitrarily small at high frequency.
These follow from (Z15), (Z13) and the averaging just justified.
Take the high-frequency limit for fixed profiles, then remove
the grouping loss as before and send \(\zeta\) and the annulus
enlargement to zero. This gives (Z8) with \(D_0\), proving Z′.

The two conditions highlight different ways an unrestricted
model could escape the geodesic bound. It might lack continuation
or the norm growth in (Z12). If (Z12) holds and a geodesic
violates (Z9), the vertical fluctuations in (Z13) must persist
at arbitrarily high frequency on arbitrarily large connected
sets. Neither conclusion follows from heavy stationary tails
alone.
