# CF. Quantitative obstruction to central recoding at the critical dimension

## 1. Statement

Write \(\Gamma_d\) for the lattice in [TC](../dcet2/torus.md) with group law and horizontal letters
\[
       (b,v,w)(a,p,q)=(b+a,v+p,w+q+a v),\qquad
       s_\nu=(1,\nu,\nu),\quad \nu=0,\pm e_j .
\]
Let \(m=3d+1\). Each site is placed in \(\mathbb R^m\) with bounded multiplicity in unit balls. Its nonzero finite Laurent row \(u_y\) satisfies
\[
                 L_\nu u_y\in\operatorname{span}\{u_z:|z-y|\le J\},
                                                                    \tag{CF1}
\]
where \(L_\nu\) is a weighted left letter shift as in TC, with arbitrary nonzero scalar twist. No reversibility, sign or bounded norm is needed. It suffices to have (CF1) on the interior of the large physical ball being tested. All distances used for sites are physical. Fix a nonzero real linear functional \(\ell\) on the angular space, normalized by \(\|\ell\|_\infty=1\) on the coordinate vectors. We can fix \(\ell(v)=v_1\).

Suppose that each row is supported on at most \(K\) different projected pairs \((b,\ell(v))\). All central directions, the other angular directions and all numbers of coefficients within these pairs are unrestricted. Split the sites into nonempty packets by those values, with a packet kept at the same physical location. Projecting (CF1) gives exact local expansions at the matching destination pairs, since every input pair has a distinct destination at a fixed letter. Choose any such expansions. Use the graph of directed incidences in them, retaining the letter label. Loops and multiple edges have bounded multiplicity. The proof applies equally to a system already given in packets.

At each packet \(y\), use its projected pair \(b_y,v_y\) (now \(v_y\) scalar) and **any** real central mark \(w_y\). Define
\[
 g_y=(b_y,v_y,w_y)\in G_1,\qquad
          E(y,z)=|w_z-w_y-b_y(v_z-v_y)| .
\]
Use the right-invariant Carnot distance \(\rho\) on \(G_1\), comparable on differences to
\[
         |b_z-b_y|+|v_z-v_y|+\sqrt{E(y,z)} .
\]
Suppose over every physical radius-\(r\) ball, \(r\ge1\), the marks \(g_y\) are contained in at most \(M\) balls of radius \(Cr\) in \(G_1\). We only need this on balls with a fixed multiple enlargement inside the tested region.

**Theorem CF.** For constants \(c>0\) and \(R_0<\infty\) depending only on the indicated uniform bounds and \(d\), on every physical radius-\(R\) ball \(B\) centered on a nonzero packet, \(R\ge R_0\), one has
\[
              \sum_{y\to z\ {\rm inside}\ B}
                       \min\{R^2,E(y,z)\}\ \ge\ cR^{m+1}.          \tag{CF2}
\]
Consequently on every such ball, increasing \(R_0\) once,
\[
              \sum_{y\to z\ {\rm inside}\ B}
                 \min\{R,\sqrt{E(y,z)}\}
                         \ \ge\ c'R^m\log R .                     \tag{CF3}
\]
A fixed enlargement convention for the equations and mark cover can be used throughout, or one can work with a sufficiently small fixed fraction of \(B\).

In particular the conclusion applies to \(w_y=\ell(w)\) from the greatest monomial of the packet for **any common bi-order** of \(\Gamma_d\). Indeed the full leading labels over a physical \(r\)-ball lie in boundedly many Carnot balls of radius \(O(r)\), by [PV](../equivalence_20261227b/focus_pivots.md). To check this, any \(Cr\)-separated list of leading labels has disjoint lists of translates by positive words through \(r\), with \(\gtrsim r^m\) distinct translates per label by [CE5](../equivalence_20261227b/compact_equality.md). All these vectors are independent by their leading labels and fit inside one bounded enlargement by (CF1). Packing bounds the length of the list. Projection by \((b,v,w)\mapsto(b,\ell(v),\ell(w))\) is Lipschitz. The same proof works with any common right denominator. The result obstructs a critical-dimensional, directed, central-only recoding with even a sublogarithmic mean truncated jump of these marks. It gives an additional cost condition, not an unconditional exclusion of the critical dimension.

## 2. Good paths from a common independent list

Suppose (CF2) fails along balls of radii \(R_i\to\infty\) centered at nonzero packets. Write \(R=R_i\), rescale physical coordinates by \(1/R\) about the center and all group marks by \(\delta_{1/R}\) after common right translation. The quantities \(E\) are unchanged by common right translation before scaling. Shrink to an interior physical ball of radius \(\eta R\), with fixed small \(\eta>0\) allowing all covers and enlargements. By translating its nonzero central row by distinct words of length at most \(\eta R/(4J+4)\), it contains at least \(c_\eta R^m\) independent packet rows in its middle half. Split this list among the boundedly many group balls of the mark cover there and retain a sublist of at least \(c'_\eta R^m\) with group marks in one of them. Recenter on that group ball.

Choose the two directions \(\nu=0,\nu_1\) with \(\ell(\nu_1)=1\), using an appropriate signed coordinate vector. Starting with this *same* independent list in each case, follow the same letter for \(\lfloor TR\rfloor\) steps, \(T=\eta/(4J+4)\). At every step the translated list is independent since the letter is injective. Expand its exterior product by (CF1). A nonzero term gives one successor per current row, with all the new rows still independent, hence all successor packets different. Repeating gives paths with distinct packets at each fixed time. No individual central mark identity is used.

Give each path mass \(R^{-m}\). Since every directed edge is used at most once at each time, the integrated sum along paths of
\[
                         \sum_{\text{steps}}\min(1,E/R^2)
\]
is \(o(1)\) for each letter by the contrary assumption. Remove paths whose sum exceeds a number decreasing sufficiently slowly to zero. Removing the corresponding initial indices in both lists leaves common starting points of mass bounded away from zero. Along each retained path \(b,v\) have the prescribed horizontal increments. The central coordinate satisfies the exact recurrence of the projected left letter, up to errors of modulus at most \(E+1\) per step. Because the group is step two and the horizontal increments are exact, these central errors simply add. Thus in scaled coordinates all retained paths, at all times, have their marks within \(o(1)\) of the motion
\[
                 z(t)=\exp(t X_\nu) z(0),\qquad
                       X_\nu=(1,\ell(\nu),0)                     \tag{CF4}
\]
in logarithmic coordinates. Indeed the discrete projected word of length \(k\) has coordinates \((k,k\ell(\nu),k(k+1)\ell(\nu)/2)\).

Join the physical positions by linear interpolation. Their speeds are bounded by \(J\). Use (CF4) for the group motion. By compactness and subsequences the two path laws converge to measures on continuous paths with common nonzero initial law \(\mu\). Their time marginals have physical projections bounded by \(C_1\) times Lebesgue measure, by distinctness and packing. Every path of their supports lies in a common compact Hausdorff limit \(E_*\) of the rescaled position-mark pairs restricted to a large enough compact box. Every physical ball of small radius \(r\) there meets at most \(M\) group balls of radius \(C_2 r\) in the sense that its projected marks are covered by that many balls. Indeed any larger separated list would be witnessed already in slightly enlarged finite balls. Constants may be increased by a fixed factor. The covering property implies
\[
              \mathcal H^m(E_*)<\infty
\]
in the maximum product metric by covering the physical box at each small scale. All the time marginals are uniformly dominated by \(C_3\sigma\), where \(\sigma=\mathcal H^m|_{E_*}\), since physical projection is Lipschitz. This stage requires no lower regularity bound on \(E_*\).

## 3. Commutators by a linked family of short motions

We give the measure argument in detail since \(E_*\) need not be Ahlfors regular. For either direction, at \(\mu\)-almost every \(z=(x,g)\) there exists a physical vector \(u\) of length at most \(J\) for which arbitrarily accurate first-order forward approximations in \(E_*\) are available. Precisely, for any fixed \(\tau>0\), using a finite \(\tau/2\)-net of speeds, the union over \(u\) in this net and positive integers \(j\) of the following closed sets has full \(\mu\)-measure:
\[
 \forall\,0\le t\le1/j\quad\exists\,
       (x',\exp(tX_\nu)g)\in E_*,
                   \qquad |x'-x-tu|\le \tau t .                  \tag{CF5}
\]
The sets are closed by compactness. Physical paths are differentiable almost everywhere, so the union has full measure for the time-integrated path law. Its complement has measure zero at almost every time. Take times tending to zero with this property. Weak convergence of the time marginal to \(\mu\) together with common domination by the fixed finite measure \(C_3\sigma\) gives convergence on every fixed Borel set, by continuous approximation in \(L^1(\sigma)\). This proves the assertion.

Choose a common Borel subset \(A\subset E_*\) of positive \(\mu\)-measure with fixed speeds \(u_0,u_1\) and common \(j\) in (CF5) for the two directions. Shrink \(A\) so that \(d\mu/d\sigma\ge c>0\) almost everywhere there. At a density point \(z\) of \(A\) for \(\sigma\) one would like to replace the arrivals in (CF5) with nearby points of \(A\). A bare upper mass bound need not give this. Instead restrict to the subset of \(A\) where the *path laws* supply the approximation and common domination does the replacement.

For precision, let \(\Pi_\nu\) be the two path measures, \(\Lambda_\nu\) their time averages over the fixed interval with positive starting time and all terminal times below \(T\). Restrict paths to interior initial times chosen with Lebesgue measure on \([0,T)\), normalized by \(1/T\). Their starting marginal \(\lambda_\nu\) dominates \(\mu\) in the sense \(\mu\ll\lambda_\nu\) by the same convergence-on-sets argument. They almost surely have a forward derivative at that chosen time. For each \(\nu\), restrict to one speed net class and one positive remaining time bound \(1/j\) where the whole actual path obeys the inequality of (CF5) for every \(t\le1/j\). Such a countable collection of restricted path measures covers almost all the time-shifted paths. Thus, on some common Borel set \(A\) of positive \(\mu\)-measure, there is one such choice for each direction with both restricted starting marginals dominating \(c\,\mu|_A\) for a fixed \(c>0\). This follows by taking Radon–Nikodym derivatives relative to \(\sigma\) and a countable union of positive lower-bound tests. We use this \(A\) instead of the preliminary one above.

Disintegrate the two restricted path measures by their starting point. This gives probability kernels for the chosen short motions from almost every point of \(A\). Applying either at any fixed \(t\in[0,1/j]\) to \(\mu|_A\) gives a measure dominated by \(C_4\sigma\) uniformly in \(t\), since the shifted-time marginals of the original laws have that common bound. Thus the mass ending outside \(A\) tends to zero as \(t\downarrow0\), by weak convergence to \(\mu|_A\) and the same \(L^1\) argument. These conclusions persist with a fixed multiplicative constant for any input measure bounded by a fixed constant times \(\mu|_A\). In particular, any prescribed sequence of three such motions at times \(\le r\downarrow0\), discarding particles leaving \(A\) after each step, loses \(o(1)\) mass overall. The output kept at each stage is bounded by a fixed multiple of \(\mu|_A\) because \(d\mu/d\sigma\ge c>0\) there. This justifies concatenation from almost every starting point, up to vanishing exceptional starting mass.

Take the \(M+1\) choices \(\lambda=0,1/M,\ldots,1\). For all sufficiently small \(r\) there is a common starting point for successful motions
\[
            \exp(\lambda r X_0)\exp(r X_{\nu_1})
                                      \exp((1-\lambda)r X_0).
\]
Indeed the set of starts with zero probability of success for even one choice has vanishing mass by the finite union bound. All terminal physical points lie within \(2\tau r\) of one common predicted point, \(x+r(u_0+u_1)\). Their group marks are separated by at least \(c_M r\). This follows from the common horizontal endpoint and the difference \((\lambda'-\lambda)r^2\) in the central component, independent of the starting mark. Taking the net tolerance small enough in advance contradicts the product cover property. This proves (CF2).

## 4. Summation over scales

At every dyadic radius \(l\) from the fixed threshold to a small constant times \(R\), choose a maximal \(3l\)-separated set of packet sites in the middle half of \(B\). There are at least \(c(R/l)^m\) of them, by the word lower bound there and the packing upper bound. Their radius-\(l\) balls are disjoint. Summing (CF2) gives
\[
        \sum_{y\to z\ {\rm inside}\ B}
                 \min\{l,E(y,z)/l\}\ \ge\ cR^m .
\]
For each \(E\ge0\), the sum of \(\min(l,E/l)\) over dyadic \(l\le R\) is at most \(4\min(R,\sqrt E)\) by two geometric sums. This proves (CF3). \(\square\)

As an application, if every incident pair of nonzero packet rows has a common left multiple with both coefficients supported inside a group radius \(D(y,z)\ge1\), the two greatest exponents are at Carnot distance at most \(2D(y,z)\) in a common bi-order by multiplicativity. Thus the same logarithmic obstruction holds for the average of \(\min(R,D(y,z))\). For a scalar homogeneous packet system this excludes bounded local ratios, and excludes sublogarithmic averages without any field-height restriction. Large discontinuities really matter, as [RW](regular_staircase.md) illustrates for a weaker geometric relaxation.
