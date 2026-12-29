# A quantitative growth obstruction from one fifth array

The [simultaneous torus proof](five_genuine_angular.md) also gives a bound for graphs without a prescribed Euclidean placement. Here the ball is in the graph of the actual positive one-step transitions, ignoring loops. Let \(V_x(R)\) denote its cardinality and \(E_x(R)\) the number of undirected positive off-diagonal edges with both endpoints in that ball. The gap is an upper spectral gap at 1. The observed probe can be unbounded.

**Theorem GEG.** On a single residual set of smooth metrics on \(\mathbb T^d\), \(d\ge3\), at every fixed \(\tau>0\), any countable reversible probability chain with a gap and any \(G\in L^{5+\epsilon}\), \(\epsilon>0\), matching the reduced fifth array (E1) by (E2) must satisfy, at every site of positive mass,
\[
        \limsup_{R\to\infty}
             \frac{\log(V_x(R)+E_x(R))}{\log R}
                              \ge \frac{2d}{d+2}.                \tag{V1}
\]
The conclusion is automatic if a finite-radius ball is infinite. For bounded degree one may use \(V_x\) alone. For a separated Euclidean placement of dimension \(n\) with bounded jumps, the growth exponent on the left is at most \(n\), giving \(n\ge2\) by integrality. The real bound in dimension four is \(4/3\). No sufficiency for graphs at this exponent follows.

**Proof.** Fix a root with stationary probability at least \(1/M_0\), a prescribed upper gap, common bounds on \(\epsilon\) from below and the corresponding \(L^{5+\epsilon}\) norm from above, and
\[
                   V_x(r)+E_x(r)\le C(1+r)^a
                       \qquad (a<2d/(d+2)).
\]
The root need not have any special geometric property. The lazy contraction used in [GE](five_genuine_entropy.md) bounds stationary mass outside its graph ball of radius \(R\) by \(M_0 e^{-cR}\). Starting the three-reading trajectory in that ball and taking both waits at most \(J\le R\), it stays in the ball of radius \(3R\). Truncating the initial mass and clipping \(G\) gives the same error bound \(\exp(-c'R)\) as in Section 2 of GE.

Relabel the retained sites by consecutive integers for counting purposes. The number of sites and edges needed is \(O(R^a)\). Including the list of endpoints of every edge therefore costs at most \(\exp(O(R^a\log R))\) choices. The remaining real parameters for values, masses and transition entries are \(O(R^a)\) in number. The telescoping estimate in GE remains valid with a polynomial factor in \(R\) even if a row has \(O(R^a)\) entries. A grid of mesh \(e^{-C'R}\) gives a cover of size \(\exp(O(R^{1+a}))\) at radius \(\exp(-c''R)\). The same estimate works for the entrywise closure of such a common class.

It suffices to consider \(a\ge1\), enlarging the bound when needed since \(2d/(d+2)>1\). In (X4) replace the choices of \(\sigma,\epsilon\) there by small positive constants satisfying
\[
                d\epsilon/2<\sigma,\qquad
                   a(d+\sigma+2+\epsilon)<2d .
\]
These exist by the strict hypothesis on \(a\). The degree, coefficient, separation and Fourier determinant proofs persist with these exponents. As before \(J=O(L_0)\le R,\ H_*=o(R)\), and now \(R^a=o(n_0)\). The common interpolation node list in the varying-time argument costs only \(\exp(O(R^2))\), absorbed into \(\exp(O(R^{1+a}))\). In the volume comparison the lower bound \(\exp(cR n_0)\) still contradicts the upper cover. The path argument and Cauchy coefficient comparison are unchanged, giving a relatively closed nowhere dense preimage on each compact time interval. Countable choices of rational \(a\), the integer bounds and inverse integer lower bounds suffice. Any root violating (V1) would satisfy one of these bounds. This proves the claim. \(\square\)

For a manifold with a torus base of dimension \(q\ge3\) as in [GEB](five_genuine_bundle.md), the fixed-time version gives the same bound with \(q\) in place of \(d\). A simultaneous bound with exponent \(2q/(d+2)\) follows when \(d+2<2q\), by making the interpolation choices for total dimension \(d\) as in GEB. For the fixed-time version there is no interpolation list and only the base exponents enter.
