# The HausLip equality for light maps, with arbitrary periodic sets

Let \(X\) be compact metrizable with covering dimension \(d<\infty\), \(T:X\to X\) continuous and \(h=h_{\rm top}(T)<\infty\). A light map has zero-dimensional or empty point inverses.

**Theorem L.** For every light map there is a compatible metric \(d_0\) such that, simultaneously for all \(a>0\),
\[
 d_a(x,y)=\sup_{j\ge0}e^{-aj}d_0(T^jx,T^jy),\qquad
 \max\{d,h/a\}\le\dim_H(X,d_a)\le\underline{\dim}_B(X,d_a)
                  \le h/a+2d.                                    \tag{L1}
\]
Thus \(\operatorname{HausLip}(X,T)=h\). In particular this holds for every homeomorphism, regardless of the dimension of its periodic points, and for every finite-to-one map. The same proof applies whenever the residual distinct-contact assertion below holds with a finite bound \(D\). In that case replace \(2d\) by \(2D\). This includes the exceptional-value and finite-stratum extensions of [T2](topological.md), without any condition on periodic boundaries. Infinite entropy already forces infinite cost by the entropy inequality.

Here the metric is allowed to depend on the map. The [finite-regularity examples](finite-smooth.md) explain the difference from a prescribed initial Riemannian metric. Our definition of HausLip is [Roth and Roth's](https://arxiv.org/pdf/1807.01196#page=2). The [refined proof](review-light.md) below improves the additive term to exactly the contact bound. [Finite orbit tests](stable.md) give its intrinsic characterization. We first give a constructive covering argument. Exact contacts on a periodic orbit are harmless for a finite symbolic measurement. Arbitrarily close but distinct contacts of nearby orbits can introduce many continuous parameters. Two different steps are needed to control their contributions.

## 1. Ingredients

The only dynamical general-position assumption is the following. For every finite list of continuous real functions and every tolerance they can be uniformly perturbed to \(g_i\) so that
\[
 \#\{(y,i):y\in\{T^j x:j\ge0\},\ g_i(y)=0\}\le D
                    \qquad(x\in X).                               \tag{L2}
\]
This is a residual property, in the form needed here, by the disjoint-patch argument of [T2](topological.md) for light maps with \(D=d\). We will need a version with an extra test chosen later.

For clarity we require the finite-list property in its residual form in the space of tuples, with **rational** levels in place of zero, the bound counting point-index pairs as in T2. When choosing a tuple \(g=(g_1,\ldots,g_q)\), we may require that for a residual set of real functions \(u\) the tuple \((g,u)\) has this same property. Indeed intersect the open dense conditions on the product. For each such condition and each open set in a countable base of the second factor, the projection of the intersection with that cylinder is open dense in the first factor. This proves the assertion. We will choose \(u\) only after fixing a long observation horizon, keeping \(g\) fixed.

We prove a finite approximation lemma. Given any finite list \(H_l:X\to[0,1]\), tolerance \(\tau>0\), entropy error \(\eta>0\), and \(b>0\), there are arbitrarily large integers \(N\) and continuous functions \(\widetilde H_l\) within \(\tau\) uniformly of \(H_l\), with the following property. All \(N\)-step arrays \((\widetilde H_l(T^t x))_{l,0\le t<N}\) can be represented, to uniform error at most \(C e^{-bN}\), by a choice among at most \(e^{(h+\eta)N}\) templates and at most \(2D\) common parameters in \([0,1]\). In each template the array is uniformly Lipschitz in those parameters. The constants are independent of \(N\). In particular the array at scale \(r\ge e^{-bN}\) needs at most
\[
                    e^{(h+\eta)N}(C/r)^{2D}                      \tag{L3}
\]
sets of diameter \(C r\).

## 2. A filter with bounded name complexity

Approximate each \(H_l\) by the mean of its comparisons with the midpoints of a sufficiently fine uniform grid on \([0,1]\). Use a separate \(g_i\) for each comparison, arbitrarily close to \(H_l\) minus that midpoint, choosing the combined tuple as in §1. Fix a small positive rational \(c\). We can take the grid fine, the perturbation small and \(c\) small so that **any** replacement comparison in \([0,1]\) that is zero on \(g_i\le-2c\) and one on \(g_i\ge c\) gives, after averaging, an error below \(\tau\). Only grid points in a short interval can be misclassified.

Set \(R=(D+2)^2(d+2)\) and choose an integer \(m\) with \(D\log R/m<\eta/8\) and put \(P=m!\). Let \(L\) be a large integer fixed below, \(J=(L-1)P\). At first ignore all smoothing. For an input \(g_i\), the sign rule we want is
\[
 \min\left(1_{\{g_i+c>0\}},
       \max_{0\le j<L}1_{\{g_i\circ T^{jP}>0\}}\right).
\]
A positive comparison can use a later positive value, but only until the current value is already below \(-c\). Use the same minimum and maximum on continuous versions of these two bits. Let \(A_{i,t},B_{i,t}\in[0,1]\) be the smoothed bits at \(T^tx\) for levels \(-c,0\), respectively. Require only that they agree with the sign outside a tolerance \(<c/4\) of their respective levels. Form
\[
 C_{i,t}=\min(A_{i,t},Q_{i,t}),\qquad
 Q_{i,t}=\max_{0\le j<L} B_{i,t+jP}.
 \tag{L4}
\]
These satisfy the comparison requirements by the term \(j=0\).

Here are two uniform counts. Suppose all the \(B\)'s in the relevant finite array take at most \(R\) named values in total, including zero and one. Record their weak order, a constant cost for fixed \(R\). In each residue class modulo \(P\) and for each level the upper-level set of \(Q\) is a union of intervals of \(L\) consecutive indices, restricted to the output range. On any block of \(L\) indices, the complement is an interval, possibly empty. The binary patterns number at most \((L+1)^2\). Thus the \(Q\) arrays of length \(N\) can be specified, in terms of the named values, in at most
\[
                C_R (L+1)^{2qR(N/L+2P)}
\]
ways. We use a bound \(R\) depending only on \(D\), given in §3. Fix \(L\) so that \(2qR\log(L+1)/L<\eta/8\).

The other count concerns the first bit. On each block of \(m\) ticks, at most \(D\) pairs \((t,i)\) can satisfy
\[
 |g_i(T^t x)+c|\le\zeta,\qquad
 \max_{0\le j<L}g_i(T^{t+jP}x)\ge-c/3                           \tag{L5}
\]
for all sufficiently small fixed \(\zeta>0\). Otherwise compactness supplies \(D+1\) exact contacts at level \(-c\) in such a block with the second inequality. By (L2) a pair of these must share the same index and state. That state is periodic of period dividing \(P\), so every tested future value is \(-c\), a contradiction.

Take a fixed finite open cover on which each \(g_i\) has oscillation less than \(\zeta/4\), reducing \(\zeta<c/4\) if needed. Cover \(X\) by at most \(e^{(h+\eta/8)N}\) members of its length-\(N\) join, for all sufficiently large \(N\). Work on one such member with all \(Q\) labels specified. The remaining ambiguity in the **binary** \(A\)'s affecting \(C\) has at most \(2^{D\lceil N/m\rceil}\) possibilities if we use smoothing tolerance below \(\zeta/4\). In fact a comparison that can vary has \(|g_i+c|\le\zeta\) throughout that member. A nonzero \(Q\) implies the second inequality in (L5) at each candidate, with no need for the cover to include times beyond \(N\). The positions are specified by the member and the \(Q\) labels, using the possible first-level comparisons on that member. In §3 we replace this binary choice by a bounded list of named values.

## 3. Smoothing near the periodic set

Only now take a sufficiently large \(N\) and put \(K=N+J\), \(Y=\bigcup_{p=1}^{2K}\operatorname{Fix}(T^p)\). We construct all smoothed bits at once. The empty \(Y\) case needs only the outer bits below. Each bit is indexed by \(i\) and one of two levels. Each is computed by a continuous function of the current state, independent of the time index.

Inner bits \(I\) on \(Y\) cannot simply be taken as sharp ramps. Even near one periodic orbit many distinct states can coalesce and give different values in the same ramp.

We therefore use the following equivariant approximation on \(Y\). Write \(R_0=(2K)!\), and form the full array, with \(R_0\) time slots, of the ordinary ramp values of the paired tests on \(Y\). This is an equivariant map for the cyclic group of order \(R_0\) permuting the slots. There exists an equivariant array on \(Y\), still in the smallest closed cubical face containing the original array at each point, with at most \(d\) distinct entries strictly between zero and one. Take all inner ramp half-widths below \(\zeta/4\).

To verify this, triangulate the cube by ordering the coordinates. Every permutation acts simplicially and the stabilizer of a simplex fixes it pointwise, since the vertices in any simplex have distinct numbers of ones. Push the map down one skeleton at a time. For an open \(l\)-simplex, \(l>d\), take the inverse image of a closed small ball around its center in that simplex, on the current \(l\)-skeleton. Choose a smaller concentric ball. On the compact inverse image of the larger ball, modulo the simplex stabilizer, the map can be perturbed to miss the center while keeping the values outside the smaller ball unchanged. The quotient has dimension at most \(d\). Indeed decompose the compact domain into the finitely many exact stabilizer strata. Each is locally closed and can be covered by countably many compact patches on which the quotient map is injective, by separating a point from its finitely many distinct translates. The quotient is a countable union of the compact images of these patches, so apply the countable closed sum theorem for covering dimension. The avoidance itself follows by approximating in the affine span by a partition of unity on a fine cover of order \(d+1\), with generic vertex values so no convex hull of \(d+1\) contains the prescribed center. Splice with the old map by a cutoff equal to one near the center, keeping the approximation error smaller than the inner radius on the splice. Pull back and extend by symmetry to each simplex in this orbit. The balls are disjoint from every face and can be treated independently. Radial projection away from the missed centers then gives an equivariant map to the lower skeleton. Each value remains in its original closed simplex. Iterate to the \(d\)-skeleton. In an ordered simplex of dimension at most \(d\), convex combinations of its nested vertices yield at most \(d\) distinct fractional coordinate values, namely partial sums of barycentric weights. This proves the assertion.

Use the time-zero slot of this array as the inner bits on \(Y\). Extend to \(X\) by Tietze, prescribing also the forced zeros and ones on the closed sets beyond the ramp width. On \(Y\) itself the entire time array is recovered from this one slot by equivariance. All fractional entries occur only at positions whose original \(g_i\) is inside its ramp.


Take a neighborhood \(V\) of \(Y\) such that every length-\(K\) array of inner bits starting in \(V\) is within \(\epsilon=e^{-bN}\) of the array starting at some point of \(Y\). This is possible by finite-time continuity. Choose the additional test \(u\) with (L2) jointly with the \(g_i\), with \(u>1\) on \(Y\), \(u<-1\) off \(V\). Let \(\psi\) be its zero-level ramp of sufficiently small half-width \(0<\delta<\min(1/2,\zeta/4)\), and set
\[
       G(x)=\min_{0\le j<K}\psi(T^j x).
\]
Then \(G>0\) implies membership in \(V\), and \(G<1\) implies membership in the fixed closed set
\[
       E=\{x:\min_{0\le j<K} u(T^j x)\le 1/2\}
\]
disjoint from \(Y\). Use **outer** bits \(O\), ordinary ramps on \(g_i\) about their designated levels, also with width \(\delta\). We can and do take \(\delta\) so small that in any one orbit segment the following two counts **sum to at most \(D\)**.

* Count every fractional outer-bit entry at times \(t<K\) with \(T^t x\in E\).
* Count every fractional \(\psi\) entry at times \(t<2K\).

If this failed along a sequence of shrinking widths, take a subsequence with \(D+1\) fixed positions and a limiting starting point. All are exact level hits, with states in \(E\) in the first case or on \(u=0\) in the second. As \(Y\) contains all points of periods up to \(2K\), no two times among these hits can have equal state. At equal times the tests are distinct because different levels of the same coordinate cannot coincide. This contradicts (L2).

For both types of comparison take the final continuous bits \(G I+(1-G)O\). Over the first \(K\) ticks all the inner bits that matter come from one approximating orbit in \(Y\). Indeed start at the earliest time \(G>0\). From then on the entire remaining suffix is within \(\epsilon\) in inner bits of one periodic orbit. If there is no such time omit these bits. Replace those inner entries by the approximants for coding. This changes the filtered output by at most \(\epsilon\), since minimum, maximum and averaging are nonexpansive in the uniform norm. Before that replacement the bits meet the comparison requirements exactly.

The \(K\) values of \(G\) are determined by a polynomial number of discrete choices and the at most \(D\) named parameters above. To see this take sublevel sets for each ordered value of \(\psi\). Their effect on the minima is a union of intervals of length \(K\) restricted to \(K\) consecutive positions, with complement an interval. There are at most \(D+2\) possible values. Therefore the substituted second bits \(B\) have at most \(R=(D+2)^2(d+2)\) named values, including their binary extremes, obtained by blending named inner and outer entries with named gate values. If necessary increase \(D\) to \(d\). They are uniformly Lipschitz functions of at most \(D+d\) parameters. This justifies the running-maximum count in §2.


For the first bits \(A\) use (L5) directly, now allowing \(R\) labels at each ambiguous position. Choose \(m\) from the outset with \(D\log R/m<\eta/8\). At the current horizon the approximating inner entries might turn an exact zero into a small positive label, or one into a nearby value. Round inner entries within \(\epsilon\) of an endpoint to that endpoint **before** blending, for an extra error \(\epsilon\). For any contributing inner bit which was forced binary before approximation the resulting substitute is then identical to that forced value. Consequently (L5) applies to these labels, as does the zero versus nonzero distinction for \(Q\). In one join member and for one \(Q\) pattern with the order of its labels fixed, all positions affecting the output at which \(A\) can differ from a fixed binary answer satisfy (L5) for every candidate. To check this, if one point comes within \(\zeta/4\) of \(-c\), then all do within \(\zeta/2\). If signs straddle \(-c\), the same conclusion follows from the oscillation bound alone. A positive label of \(Q\) forces some \(g_i\) in its window to be above \(-c/3\). Thus the number of remaining array choices is at most \(R^{D\lceil N/m\rceil}\). At the other positions either \(Q=0\) or \(A\) is already determined. This argument never enumerates arbitrary sign sequences on a repeated near-contact class.

In the count for the templates, all the ordering and endpoint decisions among a bounded number of labels cost a fixed constant. Rounding inner labels simply replaces a label with a constant. The join count, maximum patterns, gate patterns and first-bit choices together cost at most \(e^{(h+\eta)N}\) for all sufficiently large \(N\). Every final template uses only minima, maxima, convex interpolation with one gate, and averages. Thus its Lipschitz bound in the parameters is absolute, and (L3) follows. The integer \(P\) can be large but is fixed before \(N\).

## 4. One metric for all discounts

Take countably many pairs of disjoint closed sets whose interior rectangles cover the off-diagonal. Introduce one new continuous coordinate with values in \([0,1]\) at each stage, initially zero and one on the respective sets. Give the first coordinate weight one. At stage \(s\) apply the lemma to all \(s\) current coordinates with \(\eta=1/s,\ b=s\), horizon \(N_s\to\infty\) strictly increasing, and uniform perturbation tolerance \(\tau_s\le 2^{-s-4}\) also at most \(2^{-s}e^{-jN_j}\) for all \(j<s\). Give the next coordinate weight \(w_{s+1}=e^{-s N_s}\). The limiting coordinates \(H_i^\infty\) separate points and
\[
 d_0(x,y)=\sup_{i\ge1}w_i|H_i^\infty(x)-H_i^\infty(y)|
\]
is a compatible metric by uniform decay and compactness. For fixed \(a>0\), take \(s>a\), \(r=e^{-aN_s}\). Newer coordinates, later changes and all times \(t\ge N_s\) together affect distances by at most \(4r\). Apply (L3) to the remaining segment. Taking lower box dimension along these scales gives the upper bound (L1). No uniform estimate between those scales is needed. The lower bounds are the topological dimension inequality and the elementary entropy inequality in [D1](readings.md), since \(\operatorname{Lip}_{d_a}T\le e^a\). Let \(a\downarrow0\).

## 5. Dichotomy for arbitrary compact dynamics

**Theorem H.** For every continuous map of a compact metrizable space, HausLip is either the topological entropy or infinity. It is finite precisely when the entropy is finite and there is a finite uniform bound \(D\) as in the residual form of (L2). Thus there is no strictly positive finite gap. The latter test uses only finite orbit segments and arbitrarily small perturbations of continuous functions.

It suffices to prove necessity. Suppose a compatible \(\rho\) has finite Hausdorff dimension \(s\) and makes \(T\) Lipschitz. The entropy inequality gives \(h<\infty\), and \(d\le\lfloor s\rfloor\). Take \(D=\lfloor s\rfloor\). Fix \(D+1\) prescribed coordinates, rational levels and times, permitting repeated coordinates, but requiring distinct point-index pairs. Work on a compact subset of starting points on which the same-index samples at different times are separated by at least \(1/k\). Same-index samples at identical times are excluded. The condition that the full tuple has no simultaneous solution on the compact set is open.

To prove density, subdivide the compact subset into finitely many compact patches so that for each repeated index its different time images on each patch are disjoint. For an individual patch approximate all functions by Lipschitz ones, possible by uniform continuity and the infimal convolution with multiples of the distance. On that patch the tuple of \(D+1\) samples is a Lipschitz image of a set of dimension \(s\) or less, so it misses almost every point of \(\mathbb R^{D+1}\). Small independent constant changes at its time images for each index can therefore eliminate the prescribed tuple. These changes extend continuously with the same uniform bound by disjointness at repeated indices. This proves open density for each patch, hence for their finite intersection. Intersect over integer \(k\), list sizes, indices, times and rational levels. This is precisely the required residual property.

Conversely the static version of (L2) at time zero bounds the covering dimension by \(D\). To see this, take a partition of unity subordinate to a finite open cover, choose a threshold strictly between zero and the reciprocal of its size and perturb its shifted entries slightly to meet (L2). Take positive ramps narrow enough that some ramp is one everywhere and at most \(D\) ramps are fractional at each point, by compactness. Allocate mass successively to the ramps in a fixed order, at each step allocating the ramp value times the remaining mass. The positive allocation sets are open, refine the original cover and have multiplicity at most \(D+1\). Thus the construction of Theorem L applies.

For the zero-level formulation one can see the last implication directly. The proof in §§1–4 only uses two levels per coordinate. Replace \(g_i+c\) by a separate coordinate chosen within \(c/20\) of that function, and apply the residual zero property to the combined tuple. In (L5) replace the first inequality by closeness of this separate coordinate to zero. The same contradiction holds at a repeat. The only other additional coordinate is \(u\), tested at zero. Therefore the argument requires just zero levels. In particular, if \(D_*\) is the least integer admitting residual distinct-contact avoidance at zero for arbitrary finite lists, the infimum of Hausdorff dimensions of compatible Lipschitz metrics is in \([D_*,2D_*]\) when entropy and \(D_*\) are finite. The [delayed comparison refinement](review-light.md) improves this to exactly the lower endpoint. The constructions of [the square and fan counterexamples](counter.md) show the second alternative can occur at entropy zero.
