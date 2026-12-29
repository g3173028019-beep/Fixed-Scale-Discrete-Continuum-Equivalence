# Exactly which exponents attain their threshold times

On the explicit RX record we can prescribe, independently of a strictly convex finite Lipschitz profile, the entire set of exponents where its threshold is attained. This addresses a distinction invisible in the infimum defining the profile. The criterion is topological and has no effective regularity assumption on the desired set.

## 1. Statement and necessity

Use [XP](extended_profile.md) and [XPF](extended_floor.md), with the metric, complete band and finite rank-two time list of [RX](focus_rank_metric_example.md). Write \(p(x)=2/(1-x)\) with \(p(1)=\infty\). Fix a finite strictly convex Lipschitz function \(S\) on \([0,1]\) with \(S(0)=0\) and \(S(x)\ge c x\) for a fixed \(c>0\). For a model with \(S_U=S\), put
\[
       E_U=\{x\in[0,1]: Ue^{-S(x)L}:\mathcal H_2\to L^{p(x)}(\pi)
                                      \text{ is bounded}\}.
\]

**Theorem XB.** Among three-dimensional comparisons with profile \(S\), the possible \(E_U\) are exactly the countable unions of relatively closed subsets of \([0,1]\) containing \(0\) in the union. Sufficiency holds with the full cubic lattice at any fixed spacing, bounded jumps, a common probability floor on all nonzero transitions of the prescribed list, positive loops and nearest neighbors, finite-image observed representatives, commuting positive semidefinite reversible steps and the complete cutoffs.

In particular the same \(S(x)=x+x^2\) admits a comparison with threshold attainment precisely at rational \(x\), a comparison with attainment only at zero and one with attainment everywhere. A dense set of successful estimates without uniform norm bounds does not decide the other exponents.

For necessity exhaust the sites by finite sets. On any such set the \(L^{p(x)}\) norm of the image of a fixed finite spectral vector at time \(S(x)\) is continuous in \(x\), including at \(1\) since all masses are positive. The full operator norm, possibly infinite, is the supremum over these tests on finite spectral unit vectors. Indeed a uniform bound there extends by density, with pointwise coordinates determined by the \(L^2\) limit. Thus its sublevel sets are closed. The isometry gives \(0\in E_U\). This direction only requires continuity of \(S\). On an affine subinterval, interpolation imposes a further convexity restriction on the attainment set there. Strict convexity is used in the converse.

## 2. Which tests must have large norm?

Write the requested set \(E=\bigcup_{k\ge1}F_k\) with \(F_k\) closed, containing \(0\) and increasing. For every \(k\) include a sequence of pairs \(A\subset O\) in which \(A\) is compact, \(O\) is relatively open with closure in \([0,1]\setminus F_k\), and the \(A\)'s together cover that complement. Give every such pair height \(h=k\). For example take the closed distance layers \([2^{-i-1},2^{-i}]\) and their enlargements \((2^{-i-2},2^{1-i})\), \(i=0,1,\ldots\), for distance to \(F_k\), skipping empty layers. Also include, for every integer \(k\ge1\), \(A=[1/k,1]\), \(O=(1/(2k),1]\) of height \(h=0\). Enumerate the resulting countable family of nonempty tests once. For each fixed \(x\in E\), heights of tests with \(x\in O\) are bounded. At \(x\notin E\), there are tests with \(x\in A\) of arbitrarily large height. At every positive \(x\) there are infinitely many zero-height tests containing it in \(A\).

Choose a supporting slope \(b(y)\) of \(S\) at each \(0<y\le1\), taking its left derivative at 1. Put
\[
    a(y)=yb(y)-S(y),\qquad
    G(x,y)=S(x)-b(y)x+a(y).
\]
The slopes can be taken in \([c,B]\) with \(B\) a fixed Lipschitz constant. They are nondecreasing. Every such support has \(a(y)>0\) and \(G(x,y)>0\) when \(x\ne y\), by strict convexity, including at the endpoints. For a single test \((A,O,h)\), the infima
\[
       \inf_{y\in A}a(y)>0,\qquad
       \inf_{y\in A,\ x\notin O}G(x,y)>0                        \tag{XB1}
\]
are positive. This follows by taking limits in the compact set of supports of slopes in \([c,B]\) above points of \(A\), which also covers nondifferentiability points.

Choose a large energy parameter \(T\) separately for this test. Cover \(A\) with at most \(C_B\sqrt T\) selected contacts \(y\in A\) in the sense that each \(x\in A\) has a contact with
\[
                       0\le G(x,y)\le 1/T .                     \tag{XB2}
\]
Indeed partition the range of \(y+b(y)\) into bins of width \(1/\sqrt T\) and take one contact per occupied bin. Monotonicity bounds both coordinate differences by \(1/\sqrt T\), and the two supporting inequalities give \(G(x,y)\le(x-y)(b(x)-b(y))\). This avoids any bound on a second derivative.

## 3. Simultaneous groups within one energy range

Keep the ordinary exponential cell mass \(\pi_z=\pi_0 e^{-2\gamma\|z\|_\infty}\) and the entire main construction of XPF with the given common slope \(c\). In particular the main component has supremum at most \(C_{\rm mod}e^{c\lambda/2}\) on unit high eigenvectors. The auxiliary cutoff \(R\), the bound \(q\) on the finite list of prescribed vectors and the small constant \(\epsilon\) are fixed as in XPF. Now take **one** integer \(K\) with \(K\tau_*/4>B+2\), and fix \(m=qK(K+1)/2,\ N=m+1,\ M=N(N-1)/2\). None depends on the tests or contacts.

For each contact of the current test choose a disjoint set of \(N\) selected eigenvectors with energies in an interval
\[
                           [L,L+C_N]\subset[T,2T].
\]
Here \(C_N\) is fixed independently of \(T\), and \(L\) may vary between contacts. To justify this selection, (EM4) gives at least \(d_0T/2\) selected vectors in \([T,2T]\). Divide into intervals of length at most \(C_N\) with \(C_N>8N/d_0\). Partition the indices in each interval into \(N\)-tuples leaving fewer than \(N\) unused indices. For large \(T\) the number of groups is bounded below by a positive multiple of \(T\), more than needed by (XB2). Several groups can use the same interval and distinct columns. Choose test ranges successively disjoint, increasing and above the primary taper. Every group weight in this test is
\[
                           \delta_y=\epsilon e^{h-a(y)L}.        \tag{XB3}
\]
Take \(T\) so large by (XB1) that \(\delta_y\le\epsilon\) and that \(h-L G(x,y)\le0\) whenever \(x\notin O\). As before the added map has zero secondary tuple, the main high tuple uses \(C_1^{-1}B^p C_1^{-1}\), and the weights are constant on each selected group. All these choices work for the common stability margin.

## 4. Packing the groups without logarithmic losses

We need the inverse square-root mass at every terminal last row to be \(\exp(b(y)L+O(1))\). A term \(o(L)\) in the exponent would not suffice. Let \(D_0\) be three beyond the maximum negative first-coordinate depth of all preceding tests, and at least three for the first test. For all groups in this test take
\[
 n=2\lceil T^{2/3}\rceil,\qquad w=\lfloor T^{1/3}\rfloor,\qquad
 n_2=2\lceil C_2 T^{2/3}\rceil ,
\]
where \(C_2>4+M+2B/\gamma\) is fixed. For the group at \(y\) use
\[
 H=\lfloor b(y)L/\gamma\rfloor-D_0-Nn,\qquad
                         l=H+M(n+1).
\]
For \(T\) large relative to the preceding tests, \(H>0\). Take all scalar paths and rotations from XPF with these lengths and a fixed sufficiently small profile exponent since \(l/L\le B/\gamma+2\). The same triangular bound, terminal-factor lower bound \(1/2\), orthogonal frame and delayed rotations give (XF3) for every remote last row. We use the triangular wave \(\sigma_{n_2}\) for \(u\) and \(\sigma_n\) for \(H-v\) as in the final XPF placement. In the notation of (XF4) the addresses are
\[
   (-D_0-X_k(v),\ t_2+\sigma_{n_2}(u),\
                               t_3+\lfloor u/w\rfloor+Y(v)).
                                                                 \tag{XB4}
\]
The pair \((t_2,t_3)\) indexes different disjoint squares for the different groups of this test. These offsets are unrelated to the measured times.

For detail, \(w(4+M+H/n)\le 2n_2\), and \(\lfloor l/w\rfloor+\max Y=O(T^{2/3})\) with a fixed constant. Thus the same bounded multiplicity proof applies, and the last two unshifted coordinates fit in a square of side \(C_3 T^{2/3}\). Place the \(O(\sqrt T)\) squares on a square grid of side \(O(T^{1/4})\) in units of these squares, separated by one unused integer coordinate. Including offsets, all the last two coordinates are \(O(T^{11/12})=o(T)\). Distinct tests use disjoint first-coordinate strips by the choice of \(D_0\). Every motion displacement is unchanged by the offset. The support conditions and multiplicity therefore hold simultaneously.

At \(v=0,\ k=N\), the absolute first coordinate equals \(\lfloor b(y)L/\gamma\rfloor\). On that entire row for \(v\le H\) it can only decrease. All other rows and all remaining depths have first-coordinate size at most \(D_0+(N+1)n\). By increasing \(T\) we get
\[
 \gamma\|z\|_\infty\le b(y)L\text{ everywhere on the group},\qquad
        \gamma\|z\|_\infty\ge b(y)L-\gamma
                    \text{ at its final row at }v=0.            \tag{XB5}
\]
The last two coordinates and the near first coordinates can in addition be required to cost at most
\(\frac12 (\inf_{y\in A}a(y))T-h\) in the exponent \(\gamma\|\cdot\|_\infty\), by (XB1). All constants constraining this last choice are fixed for the single test. On near slots (XB3) thus absorbs the entire cost. On the remote last row combine (XF3) with \(K\tau_*/4>B+2\). This gives (FE14) uniformly. The motions remain bounded by \(5e^{-\tau_*L/2}\) in the added groups. All the common-law, positivity, cutoff, floor and moment arguments of XPF apply verbatim.

## 5. Norm estimates at and below the boundary

On each group the added component has \(L^2\) operator norm \(\delta_y\) and \(L^\infty\) operator norm at most \(C_{\rm mod}\delta_y e^{b(y)L}\) by bounded cell labels, the isometry on the group and (XB5). After smoothing at \(S(x)\), interpolation gives a norm at \(p(x)\) bounded by
\[
                  C_{\rm mod}'\exp(h-LG(x,y)).                  \tag{XB6}
\]
This estimate is uniform in the groups and tests. For fixed \(x\in E\) it is bounded uniformly, because heights on tests containing \(x\) in \(O\) are bounded and the other exponents are nonpositive by construction. The input groups are orthogonal and the added outputs have disjoint cell supports. For \(p\ge2\) the norm of their direct sum is bounded by the supremum of their group norms, since the \(\ell^p\) norm of the input group lengths is at most their \(\ell^2\) norm. The same is true at infinity. No summation of the individual estimates in (XB6) is necessary. At every \(x>0\) the main part alone is bounded at \(S(x)\) by the common slope estimate, as in XPF. At zero use isometry. For every fixed \(x>0\) the added part is also bounded at any time strictly greater than \(S(x)\), since \(h/T\to0\) can and will be imposed by taking \(T\ge j(1+h)\) for the test of index \(j\).

At a contact \(y\) in the given test the terminal last row supplies a column with entry at least \(1/\sqrt N\) in modulus. Conditional orthogonality, (XB5) and the bounds \(L\le\lambda\le L+C_N\) therefore give for every \(0\le s\le S(x)\)
\[
 \log\|Ue^{-sL_{\rm op}} e_i\|_{p(x)}
       \ge h-LG(x,y)+(S(x)-s)L-O(1).                           \tag{XB7}
\]
Here \(L_{\rm op}\) denotes the smooth Laplacian, distinguished from the numerical lower energy of the group. The constant includes \(S(1)C_N\), \(\gamma\), the finite terminal factor bound, \(\epsilon\) and \(N\). It is independent of the group and test. At \(x\in A\), choose the contact in (XB2), paying \(LG(x,y)\le2\). The tests of unbounded height at each \(x\notin E\) exclude boundedness at \(S(x)\). The zero-height tests recurring at every \(x>0\) exclude boundedness at every \(s<S(x)\). This proves \(S_U=S\) and \(E_U=E\), as claimed. \(\square\)

The upper bound used disjoint added supports. The lower bound used orthogonality within a cell, so cells shared with other types of labels cannot mask the divergence. The argument specifies membership in the boundedness domain at each individual exponent. It does not require the norm to vary continuously at the boundary.
