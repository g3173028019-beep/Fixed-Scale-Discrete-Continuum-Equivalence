# HausLip for arbitrary continuous interval and graph maps

**The answer to the interval question is equality.** For every continuous
\(T:[0,1]\to[0,1]\), the infimum of Hausdorff dimension times the
positive logarithm of the Lipschitz constant over compatible metrics
equals \(h_{\rm top}(T)\). If the entropy is positive and finite,
a compatible metric of Hausdorff dimension exactly one attains the
infimum. No regularity, monotonicity, transitivity or restriction on
the turning set is required.

This addresses the question on page 4 of
[Roth and Roth](https://arxiv.org/pdf/1807.01196#page=4), published
in [Studia Mathematica](https://www.impan.pl/en/publishing-house/journals-and-series/studia-mathematica/all/250/3/113169/inequalities-for-entropy-hausdorff-dimension-and-lipschitz-constants).
The principal result also holds for finite graphs and extends to a
class of compacta with finite separating sets. All results below are
for a single continuous map at a fixed time step.

## I1. One coordinate change works at every discount

Let \(X\) be a nondegenerate finite connected graph with edges
parametrized by unit intervals, with its ordinary length metric \(\rho\).
The single-edge case is the interval. Write \(h=h_{\rm top}(T)\) and
let \(H\) be a homeomorphism given by an increasing homeomorphism of
each edge fixing its endpoints. Use the orientation chosen for each edge.
For \(a>0\) put
\[
 d_{a,H}(x,y)=\sup_{j\ge0}e^{-aj}
                       \rho(H T^j x,H T^j y).
 \tag{I1}
\]
This metric is compatible by the uniform tail estimate and the zeroth
term. The Lipschitz constant of \(T\) is at most \(e^a\).

**Theorem I.** Suppose \(h<\infty\). For a residual set of edge
homeomorphisms \(H\) in the uniform topology, simultaneously for
every real \(a>0\),
\[
 \dim_H(X,d_{a,H})=\underline{\dim}_B(X,d_{a,H})
                       =\max\{1,h/a\}.
 \tag{I2}
\]
The lower box dimension is intentional. The covers below use a
subsequence of resolutions. No assertion on the upper box dimension
is needed.

Connectedness gives Hausdorff dimension at least one in any compatible
metric. The standard dimension–Lipschitz entropy bound, or the coding
argument in [readings, D1](readings.md), gives the independent lower
bound \(h/a\). We prove the matching upper estimate.

For \(0<h<\infty\) take \(a=h\). Then (I2) forces dimension one and
\(\operatorname{Lip}_{d_{h,H}}(T)=e^h\). More generally every
\(0<a\le h\) attains the same product with dimension \(h/a\). For
\(h=0\), let \(a\downarrow0\). At infinite entropy no finite-dimensional
Lipschitz metric exists, by the same lower bound. These conclusions use
the convention of Roth and Roth that an infinite factor gives infinite
cost even if the other factor is zero.

## I2. Cut points and coarse names

A finite family \(C\) of interior edge points can be placed in
arbitrarily prescribed open subarcs, with the following properties.
For every positive \(j\),
\[
 T^j c=c'\in C\quad\Longrightarrow\quad
 c'=c\quad\text{and}\quad T^j=\operatorname{id}
                         \text{ on a neighborhood of }c.
 \tag{I3}
\]
Indeed choose one point per prescribed arc in their finite product.
For distinct coordinates the equality \(T^j c=c'\) is closed nowhere
dense, since one may vary the latter coordinate alone. For a single
coordinate exclude the boundary of the closed set
\(\operatorname{Fix}(T^j)\), also nowhere dense. Exclude coincident
coordinates as well. Baire's theorem gives (I3), even in the presence
of whole intervals of periodic points. Call such cuts admissible.

Use the finite alphabet recording the components of \(X\setminus C\)
and each individual cut as a separate letter. Denote the number of
realized length-\(n\) names by \(P_C(n)\), \(P_C(0)=1\).
For every \(\epsilon>0\) there is a constant \(K_{C,\epsilon}\) with
\[
 P_C(n)\le K_{C,\epsilon} e^{(h+\epsilon)n}
               \qquad(n\ge0).
 \tag{I4}
\]
This bound needs a proof because the alphabet map is discontinuous.

Fix a block length \(p\). At each cut \(c\) take a neighborhood so
small that for every \(1\le j\le p\), either \(T^j\) is the identity
there or its image stays away from all cuts. This is possible by (I3)
and continuity. Shrink to disjoint small open subarcs. For \(\delta\)
sufficiently small, any possible uncertainty of the letter at a time
in a length-\(n\) Bowen ball of radius \(\delta\) requires the center
orbit to be within \(2\delta\) of a cut. All other orbit points in
the ball at that time are then inside the chosen neighborhood.
In a block of at most \(p\) times, start at the first such close visit.
Every further close visit in that block must be to the very same cut
and the intervening iterate is the identity on the whole neighborhood
of the first visit. Thus the uncertain letters in the block are all
identical for each orbit. There are at most three possible letters
at the first visit, including the cut itself. In particular each
Bowen ball accounts for at most \(3^{\lceil n/p\rceil}\) names.

Take \(p\) with \(\log(3)/p<\epsilon/2\). At the resulting fixed
\(\delta\), the required number of Bowen balls grows at exponential
rate at most \(h\). This proves (I4) after a constant enlargement for
short words. The same argument works for any finite alphabet locally
constant off admissible cuts, using the alphabet size in place of 3.

## I3. First contact and its cost

Place at least one admissible cut on every edge. Fix a horizon \(N\).
Around every \(c\in C\) choose a disjoint open interval \(U_c\) whose
closure lies in the edge interior. Shrink them so that for each
\(1\le j<N\) the following holds.
If \(T^j c=c\), then \(T^j\) is the identity on \(U_c\).
Otherwise \(T^j U_c\) stays in the single component of \(X\setminus C\)
containing \(T^j c\), outside **all** the \(U_{c'}\).
There are only finitely many tests and in the second case \(T^j c\)
is off the cuts. Thus the choice is possible, first making all the
images near those finitely many off-cut points, then shrinking all
neighborhoods further.

Suppose \(H\) has the following flattening property at this horizon.
For each letter not itself a cut, its portion outside the union of the
\(U_c\) has image of diameter less than \(e^{-sN}\), where \(s\ge a\).
Consider initial points making their first contact with \(U_c\) at
time \(n<N\). Record their \(n\)-letter prefix, the index \(c\) and
a bin for the edge coordinate of \(H T^n x\) of width
\(e^{-a(N-n)}\). This takes at most \(2e^{a(N-n)}\) bins.

Two points with the same record have discounted discrepancies at most
\(e^{-aN}\) through time \(N-1\). Before \(n\) this uses flattening.
At and after \(n\), every return to a cut neighborhood has **exactly
the same state** as at time \(n\) for each point separately. At the
other times the subsequent letters are forced by \(c\) and are in
flattened regions. The first bin still suffices at every repeat since
the discount only decreases. If no contact occurs, record the
length-\(N\) coarse name. The tail of (I1) is always bounded by
\(\operatorname{diam}(X,\rho)e^{-aN}\).

Thus the count at diameter \(C_X e^{-aN}\), with \(C_X\) independent
of the cuts, is at most
\[
 \begin{split}
 P_C(N)+2|C|\sum_{n=0}^{N-1}P_C(n)e^{a(N-n)}
 &\le K_{C,\epsilon}(1+2N|C|)
                     e^{N\max(h+\epsilon,a)} .
 \end{split}
 \tag{I5}
\]
The saving is the length of the past before first contact. Entropy
is paid on that prefix alone. Refinement of the single unknown real
value is paid on the complementary time interval. This yields a
maximum of the two rates.

## I4. The choice of \(H\)

For each positive integer \(s\), take the union over admissible cuts
\(C\), horizons \(N\ge s\) satisfying
\[
 K_{C,1/s}(1+2N|C|)\le e^{N/s},
 \tag{I6}
\]
and neighborhoods in I3, of the sets of \(H\) having the required
strict flattening at scale \(e^{-sN}\). This union is open since the
diameter condition is strict for finitely many fixed subsets.

It is dense. Given any initial \(H_0\), place sufficiently many
admissible cuts on each edge that consecutive cut and endpoint
positions are arbitrarily close **in the \(H_0\) coordinate**.
Choose \(N\) large enough for (I6) after the cuts have been fixed.
Now take the neighborhoods in I3, arbitrarily small. On each edge the
complement of these intervals consists of closed gaps. Map each gap
linearly onto a tiny interval, ordered in the same way and centered
near the midpoint of its old \(H_0\)-image. At the two outer gaps
anchor the interval at 0 or 1. Take all image lengths positive and
less than \(e^{-sN}/4\), and interpolate increasingly across the cut
neighborhoods. Such lengths may be taken arbitrarily small. Each point
moves from its \(H_0\) position by at most a constant times the maximal
original gap between consecutive cut or endpoint positions. Indeed on
a transition it stays between the new images of the two adjacent gaps.
A component of \(X\setminus C\) either lies in a single edge or is a
star about one vertex, since each edge was cut. The tiny edge lengths
give the required diameter bound also across a star, via the common
vertex.

The space of increasing homeomorphisms of a closed interval is Baire
in the uniform topology. It is the \(G_\delta\) of strict increase
tested on rational pairs in the complete space of nondecreasing
continuous maps with fixed endpoints. The finite product over edges
has the same property. Intersect the open dense unions over \(s\).
Every \(H\) in the intersection has suitable horizons \(N_s\to\infty\).
For every fixed real \(a>0\), all \(s\ge a\) now give by (I5)–(I6)
\[
 \log N_{d_{a,H}}(C_X e^{-aN_s})
 \le N_s\left(\max(h+1/s,a)+1/s\right),
\]
where \(N_d(t)\) denotes the minimum number of sets of diameter at
most \(t\) covering the space. This proves the asserted lower box
bound, hence (I2). The same witnesses \(N_s\) work for every \(a\).

In particular one may require this same \(H\) to work for a prescribed
countable family of continuous finite-entropy maps on the same graph,
by another countable intersection. It is not being asserted that one
choice works for all continuous maps.

## I5. Attainment and length are different questions

For an interval map the equality at dimension one does not imply an
increasing conjugacy with the same Euclidean Lipschitz constant.
In fact for every \(L<\infty\) the following are equivalent.

1. There is a compatible metric \(d\) with
   \(\mathcal H^1_d([0,1])<\infty\) and \(\operatorname{Lip}_d(T)\le L\).
2. There is an increasing interval homeomorphism \(H\) with
   \(\operatorname{Lip}_{|\cdot|}(H T H^{-1})\le L\).

For the forward implication use the distribution function
\(H(x)=\mathcal H^1_d([0,x])/\mathcal H^1_d([0,1])\).
It is continuous since points are null, and strictly increasing since
every nondegenerate subarc has positive diameter and is connected.
The interval with endpoints \(Tx,Ty\) is contained in the image of
the interval with endpoints \(x,y\). The Lipschitz measure inequality
gives the conclusion. The reverse uses the pulled-back Euclidean
metric. In particular whenever the Euclidean conjugacy infimum exceeds
\(e^h\), as can happen in [Bobok and Roth](https://arxiv.org/abs/1612.06095),
the metrics in (I2) at any \(a\ge h\), \(a>0\), with \(e^a\) below
that infimum must have infinite one-dimensional Hausdorff measure.
Their dimension is still exactly one.

**Theorem IA.** For a continuous map of a nondegenerate finite connected
graph, at zero entropy the HausLip infimum is attained if and only
if the family of iterates is equicontinuous. In the affirmative case
a compatible nonexpanding metric of Hausdorff dimension one suffices.

Necessity follows because the dimension is at least one and a compatible
metric making \(T\) nonexpanding makes the iterates equicontinuous.
For sufficiency assume equicontinuity. For any edge homeomorphism \(H\)
the undiscounted supremum
\[
 d_{0,H}(x,y)=\sup_{j\ge0}\rho(H T^j x,H T^j y)
\]
is compatible and makes \(T\) nonexpanding. We first treat a periodic
core and then the only further possibility on a finite graph.

**The core.** The set \(J=\bigcap_n T^n X\) is nonempty compact and
connected, and \(T(J)=J\) by nested compactness of the preimage fibers.
The sets \(T^n X\) are eventually in every neighborhood of \(J\).
On \(J\) the restriction \(F=T|_J\) is an isometry for \(d_{0,\mathrm{id}}\).
Indeed its powers have a uniformly Cauchy subsequence \(F^{n_j}\).
Surjectivity gives \(F^{n_{j+1}-n_j}\to\mathrm{id}\) uniformly on \(J\).
Since distances decrease under iteration, they are constant there.

The core is a point or a finite graph, with finite relative boundary
in \(X\). To verify this, if it is contained in an open edge it is
an interval or point. Otherwise, between two omitted points in one
open edge there can be no point of \(J\), since the portion between
would disconnect \(J\). Thus each edge contributes at most two end
segments. Unless \(J\) is a circle or point, its finite nonempty set
of points of valency different from two is permuted by \(F\). A power
therefore fixes those points, each complementary arc and its orientation.
An increasing interval homeomorphism with recurrent powers is the
identity, since a strictly displaced point moves monotonically away
from its initial position. This also applies after cutting a loop at
its fixed endpoint. Hence \(F^p=\mathrm{id}\) for some positive \(p\)
unless the core is a circle. For the interval \(p=2\) always suffices.

**Periodic core.** Suppose \(F^p=\mathrm{id}\). Equicontinuity and
uniform approach of \(T^n X\) to \(J\) imply
\[
 \sup_{x\in X,\ l\ge0}
        \rho(T^{n+lp}x,T^n x)\longrightarrow0.
 \tag{I7}
\]
Indeed compare \(T^n x\) to a nearby core point and iterate both
through \(lp\) steps.

Place admissible cuts as in I4, also avoiding the finite boundary
of \(J\). Start with small neighborhoods \(V_c\) whose closures lie
either in the interior of \(J\) or outside \(J\). Take \(N_0\) large
enough that all later images avoid the exterior neighborhoods, and
that the bound in (I7) is smaller than the distance from the interior
neighborhood closures to \(X\setminus J\), when relevant.
For any further shrinking \(U_c\subset V_c\), every hit at a time
\(n\ge N_0\) therefore already occurs with the identical state at
the representative of \(n\bmod p\) in \([N_0,N_0+p)\). Indeed the
representative lies inside \(J\) by (I7), hence its state recurs exactly.

Now shrink to the neighborhoods of I3 for horizon \(N_0+p\).
It follows that all visits to their union throughout the entire
infinite future of a point occur with a single identical state.
In addition mark each time by the neighborhood visited, or by the
component of \(X\setminus C\) occupied outside the neighborhoods.
There are only finitely many infinite sequences of these marks.
For the late part, along each residue modulo \(p\), any neighborhood
visit repeats exactly from its representative. If there is no such
visit, (I7) ensures eventual agreement of the component marks, uniformly
in the point, because the finitely many distinct trimmed components
are compact and positively separated. This proves the finite claim.

Let \(B_C\) bound the number of sequences. This bound precedes the
choice of the resolution \(r\) and the change of coordinate \(H\).
If the trimmed components have \(H\)-diameter below \(r\), a sequence
and a single bin of width \(r\) for the possibly visited edge coordinate
give diameter at most \(r\) in \(d_{0,H}\). Hence \(3B_C/r\) sets suffice
when \(0<r<1\). Take \(r<1/s\) small enough that
\(3B_C\le r^{-1/s}\), and only then flatten the gaps as in I4.
The strict flattening conditions again give open dense unions for
each \(s\). The residual intersection yields lower box dimension one,
hence Hausdorff dimension one. In particular on an interval with
equicontinuous iterates the same generic coordinate choice can cover
both (I2) and \(a=0\).

**Circle core.** An isometry \(F\) of the core for the compatible
metric above preserves a nonatomic full-support probability on that
circle. To see this average the images of an arbitrary nonatomic
full-support probability. For every fixed radius, open balls have
uniformly positive initial mass, by compactness, and the maximal mass
of balls tends to zero with radius by nonatomicity. Isometries preserve
these bounds. Passage to a weak limit of the averages, using slightly
larger closed balls for lower bounds and open balls for upper bounds,
gives the required invariant probability. Measuring arcs in this
probability provides a circle length coordinate in which \(F\) is a
rotation or reflection. Only irrational rotation remains after the
periodic case.

In that case, every point of \(J\) eventually enters the interior of
\(J\) relative to \(X\), since its orbit is infinite and the boundary
is finite. The open preimages of that interior cover \(J\). Compactness
and forward invariance give a neighborhood of \(J\) mapped into \(J\)
by some common iterate. Consequently \(T^{N_*}X\subseteq J\) for a
finite \(N_*\). If \(X=J\), the invariant length metric suffices.

Otherwise subdivide at the boundary of \(J\) and give the graph a
length metric \(\rho_*\) using the invariant arc lengths on \(J\).
Use (I1) at \(a=0\) with this metric and vary \(H\) on exterior
edges alone, fixing \(J\). Place admissible cuts there and consider
the finite horizon \(N_*+1\). Mark at each time the first entry into
\(J\) if it occurs then, and before entry use the interval neighborhoods
and trimmed components of the exterior graph, with the boundary
vertices treated separately. There is a finite upper bound for the
number of mark sequences depending on the cuts and \(N_*\), independent
of the sizes of the neighborhoods. The cuts can be taken to split
every exterior edge. A trimmed exterior component has arbitrarily small
\(H\)-diameter by the previous gap construction.

Choose a small resolution \(r\) after fixing that combinatorial bound.
Choose the neighborhoods as in I3 and shrink further so that for each
\(0\le j\le N_*\), any two points of \(T^j U_c\) lying in \(J\) have
intrinsic circle distance at most \(r\). This uses continuity for
finitely many times and uniform continuity of the identity from \(J\)
in the graph metric to \(J\) in the circle metric. For sequences that
visit a cut neighborhood, one bin of width \(r\) for the first such
visit suffices. Other exterior visits repeat that state, and the two
core entry states are already within \(r\) in intrinsic distance.
If there is no cut visit, bin the core entry coordinate instead.
The entire subsequent core history has distance at most \(r\), by
isometry in the circle coordinate, which bounds ambient distance above.
This gives at most \(C/r\) sets, with \(C\) chosen before \(r\).
Taking \(C\le r^{-1/s}\) and flattening the exterior gaps as before
finishes the Baire construction and the proof of IA.

## I6. Compact spaces with finite separating sets

The proof of (I2) uses very little of the linear order. Suppose a
compact metric space \(X\) has a nondegenerate connected component and
the following property for its continuous map \(T\). At every positive
mesh there exist a finite set \(C\) satisfying (I3) and a finite
partition of \(X\setminus C\) into open sets \(A_i\) of diameter below
the mesh. Neither connectedness of the individual \(A_i\) nor bounds
on their number are required.

**Theorem IF.** For finite entropy, a residual set of maps
\(\Phi\in C(X,\ell^2)\) are embeddings such that
\[
 d_{a,\Phi}(x,y)=\sup_{j\ge0}e^{-aj}
                 \|\Phi(T^j x)-\Phi(T^j y)\|
\]
satisfies (I2) simultaneously for all \(a>0\).
In particular the HausLip conclusion and positive-entropy attainment
hold under this finite separation hypothesis.

**Proof.** Use the open pieces and individual cuts as the alphabet.
The proof of (I4) applies verbatim except for one detail. Outside a
small neighborhood of \(C\), at each point the label is constant on a
ball of some fixed positive radius, by compactness of that complement.
In a short block all uncertain times must therefore still lie near one
cut and repeat the same state. The alphabet size replaces 3 in the
bound. For each finite horizon the cut neighborhoods in I3 exist, since
a nonreturn image \(T^j c\) lies inside one open piece.

Approximate any given \(\Phi_0\) in the uniform norm. Take the partition
mesh so small that \(\Phi_0\) varies little on each \(A_i\). Choose
\(y_i\in\Phi_0(A_i)\). Construct a continuous approximation equal to
\(y_i\) on each \(A_i\) outside the cut neighborhoods and equal to
\(\Phi_0(c)\) at each cut. On \(A_i\cap U_c\) interpolate along the
segment between \(\Phi_0(c)\) and \(y_i\), with parameter
\(\rho(x,c)/r_c\) if \(U_c\) is a ball of radius \(r_c\).
The finitely many balls can be taken disjoint and small enough that
\(\Phi_0\) varies little on each. The interpolation is continuous at
the cuts and across the ball boundaries. It stays uniformly close to
\(\Phi_0\).

At first contact the range to be binned lies on finitely many segments.
The cost is at most \(B e^{a(N-n)}\) bins, with \(B\) depending on
the partition and \(\|\Phi_0\|_\infty\), chosen before \(N\). This
persists up to additive diameter \(2e^{-sN}\) for any map within
\(e^{-sN}\) of the approximation, since the bins may be assigned
using the approximation. On the remaining prescribed pieces the same
perturbation costs at most \(2e^{-sN}\) in diameter. Choose \(N\) as
in (I6) with \(B\) replacing 2, and then the neighborhoods and
approximation. This gives open dense unions in \(C(X,\ell^2)\).
On their residual intersection the covering proof is unchanged.
The tail diameter can use \(2\|\Phi\|_\infty\) for the final map,
independent of the horizon.

Embeddings form a residual set here. The condition of separating all
pairs at distance at least \(1/m\) is open by compactness. For density,
approximate the starting map by projection onto finitely many coordinates,
using compactness of its image. Append a small multiple of the distances
to a finite \(1/(4m)\)-net in unused coordinates. This separates all
such pairs. Intersect over \(m\) and use compactness once more.

**Graph-like examples.** Let \(V\subset X\) be compact zero-dimensional
and suppose the complement is a union of disjoint open edges, each
parametrized by an open interval with both ends extending continuously
to \(V\). Suppose only finitely many edges have diameter above each
positive bound. This includes familiar graph-like continua, such as a
shrinking bouquet of circles. Compare
[graph-like compacta](https://doi.org/10.1002/jgt.22558).
Every continuous map of such a space has the finite separation property.

Indeed partition \(V\) into finitely many clopen pieces of diameter
less than a quarter of the required mesh. All but finitely many edges
have diameter below both a quarter of the mesh and the minimum distance
between distinct vertex pieces, ignoring the latter condition if there
is only one piece. Group these small edges with the vertex piece of
their endpoints. Cut each of the finitely many remaining edges at
admissible interior points so that all segments have diameter below
a quarter mesh, grouping the end segments with their incident vertex
pieces. The resulting finite partition off the cuts has the required
diameter. Each piece is relatively closed off the cuts. In particular
a convergent sequence drawn from infinitely many different small edges
has the same limit as a sequence of their endpoints. A finite disjoint
relatively closed partition is relatively open, proving the assertion.

A genuine finite separating set hypothesis cannot supply an unrestricted
higher-dimensional theorem. At any mesh the pieces \(A_i\), together
with disjoint small neighborhoods of the cuts, form an open cover of
multiplicity at most two. Existence at every mesh implies covering
dimension at most one. Finite boundaries alone also do not automatically
supply (I3) by the argument above. In the graph-like example, the cuts
can move freely in open arcs, which is what permits the Baire choice.

## I7. Higher-dimensional products

For a finite product \(T=\prod_{i=1}^m T_i\) of continuous maps of
nondegenerate finite connected graphs with finite entropies \(h_i\),
there are edge-coordinate choices and compatible maximum product
metrics \(d_a\) giving, for all \(a>0\),
\[
 \dim_H(X,d_a)=\underline{\dim}_B(X,d_a)
       =\sum_i\max(1,h_i/a),\qquad
 \operatorname{Lip}_{d_a}(T)\le e^a .
 \tag{I8}
\]
In the finite product of the coordinate-change spaces, impose at each
stage the flattening requirements for the factors with **the same
horizon** \(N\). The union over common \(N\) is open and dense, since
all cuts and all constants in (I6) can be chosen first, then one large
horizon, then all the required neighborhoods. Multiplying the covers in
(I5) gives the upper estimate along the common subsequence. Separate
lower box estimates alone would not justify this step. Products of
Frostman measures at exponents below the separate Hausdorff dimensions
give the reverse estimate. The same synchronization works for factors
satisfying IF.

It follows that HausLip equals \(\sum_i h_i=h_{\rm top}(T)\), using
the product law for topological entropy and letting \(a\downarrow0\).
If all \(h_i>0\), every \(0<a\le\min_i h_i\) attains it. This in
particular covers products of four arbitrary continuous interval maps.
The entire construction transports by topological conjugacy.
