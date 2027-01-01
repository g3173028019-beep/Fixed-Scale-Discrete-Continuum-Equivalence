# An integer read from finite orbit experiments

For a continuous map \(T\) of a compact metrizable space \(X\), let \(D_*(T)\) be the least uniform bound on the number of distinct point-index zero contacts along any orbit, for a dense set of each finite tuple of continuous functions, as in [Theorem H](light.md). Use \(+\infty\) if no bound exists. Here is a dual formula with only a finite observation schedule per witness.

## 1. A stable zero with separate measurements

For \(k\) nonnegative integer times \(t_1,\ldots,t_k\), repetitions permitted, choose real continuous functions \(f_1,\ldots,f_k\) on \(X\). Say this list forces a meeting if some \(\delta>0\) has the following property. For every list of continuous \(g_i\) with \(\|f_i-g_i\|_\infty<\delta\) one can find \(x\) with
\[
                   g_i(T^{t_i}x)=0\qquad(1\le i\le k).
\]
The point \(x\) may depend on the perturbation. The observations at different slots are perturbed independently. This qualification is essential to distinguish a tower of collapsed fibers from arbitrary functions on the full source.

**Theorem Z.** The supremum of the sizes of lists forcing meetings is precisely \(D_*(T)\), counting the empty list. For finite entropy it is therefore the infimum of the Hausdorff dimensions of all compatible metrics making \(T\) Lipschitz. In particular
\[
   D_*(T)\ \le\ \inf_{\operatorname{Lip}_\rho T\le e^a}\dim_H(X,\rho)
                       \ \le\ D_*(T)+h_{\rm top}(T)/a.                \tag{Z1}
\]
The lower bound can be combined with \(h_{\rm top}(T)/a\) by taking the maximum. The additive upper bound is sharp even for homeomorphisms by [the cone construction](review-RL.md).

**Proof.** A forced meeting gives that many distinct point-index contacts, because the slots are separately indexed. Conversely suppose no list of size \(k\) forces a meeting. Fix a finite tuple and a proposed pattern of \(k\) simultaneous contacts of its components at given times. For repeated uses of the same component impose a minimum distance \(1/j\) between the corresponding sampled states. The starting points form a compact set before imposing any zero equations. Cover it by finitely many compact patches on which time images belonging to any repeated component are pairwise disjoint. For any one patch, treat the slots as separate functions temporarily. Make arbitrarily small independent changes to eliminate their common orbit zero globally, possible by the hypothesis. By disjointness the changed functions define a single perturbation for each original component on its designated images. Extend the changes by Tietze respecting their bounds. This eliminates all solutions on the patch. The condition is also open by compactness.

Intersect these dense open conditions over all patches, patterns, integer \(j\) and times. Every forbidden list with distinct point-index pairs was included. Thus the bound \(k-1\) holds residually. The metric conclusions follow by [the sharp smoothing theorem](review-light.md). Conversely a direct lower bound follows from Lipschitz approximation. On a space of Hausdorff dimension \(<k\) making \(T\) Lipschitz, a tuple of Lipschitz slot measurements has a null image in \(\mathbb R^k\). Small independent constant shifts can remove the common zero. This proves (Z1).

## 2. Consequences for changing the time step and for extensions

For any positive integer \(l\),
\[
       D_*(T^l)\le D_*(T)\le lD_*(T^l).                           \tag{Z2}
\]
Indeed a forcing list at multiples of \(l\) is automatically one for \(T\). Conversely separate a forcing list for \(T\) into congruence classes modulo \(l\). Each sublist forces a meeting for \(T^l\), after subtracting the residue from its times and applying that many original ticks to the starting point. Both bounds are sharp. The identity attains the lower bound. A truncated row-shift fan of height \(N\) from [the tower examples](counter.md) has \(D_*(T)=N\) and \(D_*(T^l)=\lceil N/l\rceil\). To see the latter, sample the layers \(1,1+l,\ldots\) while their index is at most \(N\). Each can still attain every point of the preceding sampled layer on a whole radial interval, by surjectivity of the intervening maps and the first collapse. At the bottom take a single radial interval. Give each slot a function negative and positive at the two respective ends of all its permitted intervals, uniformly bounded away from zero there. The intermediate value theorem and backward selection force the meeting. The reverse bound follows by generic zero avoidance on each one-dimensional layer. More explicitly, a generic finite list avoids zero at the apex and has no simultaneous pair of different zero coordinates at any single point, by the time-zero dimension argument. Any orbit visits at most \(\lceil N/l\rceil\) nonapex layers. This gives the upper bound. Taking \(N\) divisible by \(l\) gives equality in the factor \(l\).

In particular finiteness of the variable-metric problem is invariant under iterating the map. With extended-real conventions,
\[
                 \operatorname{HausLip}(X,T^l)=
                       l\,\operatorname{HausLip}(X,T),
\]
by the entropy power rule, (Z2) and the dichotomy. The proof avoids assuming that a graph of several merely continuous intermediate maps preserves a Hausdorff dimension bound.

**Closed subsystems and factors.** The integer cannot increase under passage to a closed forward-invariant subsystem. Extend the forcing tests by Tietze and use the original robustness on restriction. Under a continuous quotient it can increase from zero to infinity. Indeed every continuous map \(S:Y\to Y\) on a compact metrizable space admits a zero-dimensional extension as a purely topological matter. Take a Cantor surjection \(p:C\to Y\) and the compact subset of \(C^{\mathbb N_0}\) where \(p(c_{i+1})=S p(c_i)\), with shift and projection \(p(c_0)\). The static clopen approximation on a zero-dimensional space gives \(D_*=0\), irrespective of entropy.

This phenomenon already occurs at zero entropy on both sides and with zero-dimensional fibers. For an explicit instance, use layers \(X_j=C\times[0,1]\), \(j\ge1\), compactified by a single point \(o\) at infinity. Map layer \(j>1\) onto layer \(j-1\) by a Cantor surjection ignoring the interval coordinate, and map layer one to \(o\), which is fixed. This continuous map has entropy zero and \(D_*=\infty\) by the same backward selection. Above each layer put the zero-dimensional compact space of consistent finite strings of Cantor lifts from that layer down to layer one. The transition deletes the first entry or goes to the unique lift of \(o\). Compactify these disjoint layers by the latter point. Projection by the first lift is continuous, onto, and intertwines the maps. All fibers are zero-dimensional and every orbit reaches the terminal point. This proves the claim with no hidden entropy in the extension.

## 3. Recovering the dimensions of hidden real parameters from delays

For a fixed time list let the largest size of a sublist supporting a forced meeting be tested with independent real observables. No open-cover computation on an unknown metric enters this definition. A representation making one tick Lipschitz and having finite Hausdorff dimension must pay for every such slot, even if its invariant measures see none of them. In the truncated fan the static cost is one, the one-tick dynamical cost is \(N\), and the stride-\(l\) cost is exactly \(\lceil N/l\rceil\), all with entropy zero. Conversely when the observation process determines the map up to topological conjugacy, as in [the unmarked curve theorem](trace.md), it determines the whole integer sequence \(l\mapsto D_*(T^l)\). The integer concerns compatible state metrics. It does not count Euclidean coordinates required by a separated Markov placement.
