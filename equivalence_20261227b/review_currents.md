# Review of the reversible currents and their spatial consequences

**Finding.** I found no blocking defect in [CE §§7–8](compact_equality.md) or [DC §7](stencil_columns.md), including the critical exponent in (CE11) and the paired-current proof of DC2. The conclusions are necessary conditions on marked rows. They do not supply an upper bound on the number of marks of a general extension of a functional. In particular those conclusions alone do not raise the unconditional spatial minimum with compact errors.

## 1. Left and right conventions

With multiplication \((b,v,T)(c,u,W)=(b+c,v+u,T+W+cv)\), the inverse is \((-b,-v,bv-T)\). The maps used in DC satisfy
\[
  \iota(gh)=\iota(h)\iota(g),\qquad
  \Theta(gh)=\Theta(g)\Theta(h),\qquad
  \iota(a_\nu)=s_\nu,\quad \Theta(a_\nu)=a_{-\nu}^{-1}.
\]
Here \(\iota(b,v,T)=(b,v,bv-T)\), \(\Theta(b,v,T)=(-b,v,-T-v)\). The first map interchanges left and right distances because it acts as the identity on the horizontal tangent space at the identity and exchanges translations. It commutes with the dilations. Thus the two papers' metric conventions agree after this substitution.

The exact row equation gives \(P D_\nu u_{s_\nu g}=c_{\nu,g}u_g\) in CE. Applying the inverse monomial to the row equation multiplies by a nonzero scalar by the monomial law, so neither coefficient positivity nor a bounded inverse heat operator on the Hilbert space is required. In DC (7) the scalar convention is reciprocal. In both proofs reversibility is essential.

For CE the outgoing sum of \(I_k\) is \(\overline{c_{\nu_{k+1},A_k}}Q_k\) and the incoming sum is \(c_{-\nu_k,B_{k+1}}Q_{k+1}\). The latter uses \(s_{-\nu_k}B_{k+1}=B_k\) and \(D_{-\nu}=\overline{D_\nu}\). Scaling the initial layer by the inverse outgoing constant and propagating these normalizations gives exact internal conservation. With the reciprocal conventions of DC the displayed recursion for \(c'_j\) gives exactly the same computation. The source charge is \(\pi_z|u_g(z)|^2\), nonnegative and positive at a witness.

Every nonzero edge certifies its two marks even if its endpoint charges vanish. Summing over a finite **undirected** component is justified because no nonzero edge crosses its boundary. If it does not exit the finite spatial region, it must therefore carry a nonzero terminal charge. If it exits, a simple path stopped at first exit has length bounded below by the spatial distance to the boundary divided by the jump bound. At a terminal-layer encounter the length is bounded below by the number of layers. This is sufficient for all the counts and makes no summability assumption on the infinite arrays.

## 2. Averaging and the transverse refinement

In CE, \(s_{-\nu}^{-1}=(-1,\nu,0)\). Thus for \(g=(b,v,w)\), the successive backward updates add \((b-j)\nu_j\) to the center at index \(j\). Summing gives central coordinate \(w-w_{k-1}+b v_{k-1}\) for \(B_k\), while \(A_{k+1}\) has coordinate \(w+w_{k+1}+b v_{k+1}\). Their \(b\)-gap \(2k+1\) identifies the layer; the two \(b\)-entries identify the starting \(b\) as well. Their transverse gap is \(\nu_k+\nu_{k+1}\), and the central gap is exactly
\[
        2w_{k-1}+k\nu_k+(k+1)\nu_{k+1}
                            +b(\nu_k+\nu_{k+1}).
\]
The first-layer case uses \(\nu_0=0\) and can be bounded directly. For a fixed word either mark and the layer determine the starting label. A selected simple path cannot count one marked edge twice. This proves the distinctness assertion used before averaging.

Every sufficiently large \(k\) has a completed block with parameter \(t\) comparable to \(k\), ending before position \(k\). Its displacement is zero, so shifting all its time indices by the prefix length adds nothing to its weighted displacement. Conditioning on all other blocks fixes the two next letters and leaves \(w_{k-1}\) a translate of a uniform variable on \([-t^2,t^2]^d\). The displayed central gap therefore has point probabilities at most \(C_d(1+k)^{-2d}\), uniformly over possible starting labels compatible with a fixed pair of marks. This is an upper bound on compatibility and does not require random or measurable choices of connecting paths.

With \(h=2d+1\), the split at \(L=\lceil M_z^{1/h}\rceil\) bounds the expected number of partners per first mark by \(C M_z^{1/h}\), with the empty case separate. Young's exponents are \(1+1/h\) and \(h+1\); the second raised power gives \(M_z^{1+1/h}\) as required. The bounded degree then yields (CE10). On the four-torus this exponent is \(10/9\), and its reciprocal governs the \(R^{9/10}\) row bound at spatial dimension 13.

The localized count (CE13) follows by first restricting partners to one possible transverse coordinate \(v'\) at the second site. There are boundedly many such offsets relative to the first \(v\), and symmetrically boundedly many choices of \(v\) for each \(v'\). The same short-layer bound and the conditional central estimate apply with \(L_z(v')\). All forward seed words and trajectory labels lie at group distance \(O(t)\) from the original label by right translation. The path stopping argument also confines all witness sites to physical distance \(O(t)\), so an interior witness has the required local count.

## 3. Projection and moving components in DC2 and CE11

For DC2 the idle pair is \(g a_0^{-j},g a_0^{j+1}\), with time gap \(2j+1\). At most \(K^2\) ordered pairs of labels can mark a fixed ordered site pair in the test region. The initial seed count is \(c t^{3d+1}\), and a path of order \(t\) per seed yields the needed additional power. Across disjoint product balls an ordered site-label pair belongs to only one ball. Euclidean packing and the uniform degree bound then give the projection estimate (4) for compact subsets of the interior.

For CE11 the same packing uses (CE13) instead. Distinct balls can assign disjoint subsets of labels to a common \((y,v)\). Since \(\sum_i a_i^{p_d}\le(\sum_i a_i)^{p_d}\) for nonnegative \(a_i\), this only decreases the total count. In (CE14) the bounded part costs \(O(B^{p_d})\) times the volume of the enlarged projection, by separation of sites after scaling. The tail condition bounds the rest uniformly in the upper limit over \(R\). With one fixed large \(B\) this gives finite local \(\mathcal H^n\). For a null projection first let \(R\to\infty\), then \(r\downarrow0\) using compactness, then \(B\to\infty\) on the residual tail. These are the two distinct conclusions (CE15).

The vertical connected piece uses more than idle trajectories. For \(h=(b,0,T)\) the terminal pair in DC is \(g h a_0,\ g(ha_0)^{-1}\). The inverse of the latter times the former is \((ha_0)^2\), which determines \(ha_0\) uniquely in the torsion-free abelian subgroup with transverse coordinate zero. In CE's convention they have coordinate midpoint \(g\) and half-difference \((b+1,0,w)\). Thus there are \(c t^{(3d+1)+(2d+1)}=c t^{5d+2}\) distinct terminal pairs, with equal transverse coordinates. A nonzero **terminal charge** is what puts both marks at a single site.

For DC2 choose \(\alpha>(3d+2)/(5d+2)\) as stated and \(t=\lfloor R^\alpha\rfloor\). For CE11 the bound \(L_{y,R}(v)\le C R^{2d+1}\) gives
\[
   (2d+1)(2-p_d)=2d,\qquad
   (3d+2)+2d=5d+2.
\]
The bounded portion \(M_y^*\le B\) contributes \(O(B^2 R^{3d+2})\) to the square sum. The tail bound and these exponents give (CE16). Explicitly, if \(\varepsilon_R\) is that square sum divided by \(R^{5d+2}\), one may choose \(t=\lceil R\max(R^{-1/2},\varepsilon_R^{1/(2(5d+2))})\rceil\). It tends to infinity, is \(o(R)\), and the square sum is \(o(t^{5d+2})\). Hence in either setting some current component exits the prescribed ball. Up to first exit all witnesses lie in the root's physical component and inside the group margin for large \(R\). Their rescaled group displacements are \(o(1)\). The path gaps in physical space tend to zero, so a Hausdorff limit is connected and contains a point at the chosen radius as well as the starting point.

The argument of DC §§4–5 needs only finite measure of compact portions, the null-projection implication, the local forward cone and the connected pieces, all obtained above. A compact region near the identity suffices for the local version. The section covering estimate gives finite length almost everywhere. Points strictly inside the smaller spatial ball lie in one of finitely many components reaching a fixed additional distance. At almost every point on those finite-length continua the tangent cone supplies an axis with the estimate (5). The compact singleton-fiber selection makes the slices measurable and yields a positive-measure projected parameter set. In a slice, continuation to a nearby common future point stays in the neighborhood where (5) applies. The density restriction then gives the Lipschitz estimates, and the Pansu derivative kills the commutator layer. The null image in \(3d+1\) dimensions on each slice gives null \((3d+2)\)-dimensional spatial projection by Fubini. This contradicts (CE15), since a positive-measure projection onto group times one coordinate cannot come from a Hausdorff-null set.

Finally, if \(p>p_d\), a bounded subsequence of the normalized \(p\)-sums implies the tail in (CE11) is at most a fixed constant times \(B^{p_d-p}\), proving (CE12). The same inference is unavailable at the endpoint. This was an analytic review of the additions, using the geometric section and differentiation results cited in DC.
