# Audit of anchored placement and its use for spectral cells

**Verdict.** [Theorem PA](placement_anchored.md) passes, including the logarithmic variant and the displacement estimates with constants independent of the core size. Its application in [Theorem S, Section 3](lead_spectral.md) is valid. Section 4 below also extends the anchored theorem to the smaller iterated-logarithm exponent from [RA](recognition_adaptive.md). This audit concerns the placement and the stated application to cell locations. It does not independently review the subsequent spectral channel construction.

## 1. Admission, caps and passage to the graph

At scale \(s\), every member of the old set \(D_s\) receives full displacement. For \(M_{s-1}\le m(x)<M_s\), all steps with larger index \(i>s\) have \(M_i/2\ge M_s\), hence gave exactly zero displacement. The entire contribution of a newly admitted vertex to a counting test can therefore be bounded from its original seed, independently of any chosen random variables. In maximum norm the new small-cube test and the larger smooth support both use width at most \(2r\). Adding the coordinatewise one-sided displacement interval \([0,R_s]^n\) gives width at most \(2r+R_s=2R_s\le M_{s-1}\). Dividing the height-annulus count by \(r^n\) yields (PA7), since \(M_s/M_{s-1}\) is bounded. A bounded number of dyadic height annuli suffices when only \(T=2R\) is assumed. This works equally for a cube touching the boundary of a cell.

The same old-point cap controls the grid-to-continuum comparison **before** adding new points in the smooth argument. Thus the recurrence is exactly
\[
             A_{s-1}\le (1+\epsilon_s)A_s+\Delta_s .
\]
With \(A_S=1\), iterating gives the upper bound \((1+\sum_s\Delta_s)\prod_s(1+\epsilon_s)\). The constants in the cap increments are fixed prior to the level at which the local lemma is invoked. This prevents circularity in the estimate of candidate events.

For \(m<M_{s_0}\) the final displacement is zero, since the last move has activation threshold \(M_{s_0+1}/2\ge M_{s_0}\). The count on all remaining low points in a unit cube is bounded using the annular hypothesis at the finitely many dyadic heights up to \(M_{s_0}\). These same fixed-height unit-cube counts imply countability even for a disconnected graph. The finite-subset proof takes distances in the ambient graph, so no intrinsic distance error is introduced along paths leaving the test set. Conditional concentration still uses all components for a common target-cube count.

For a point of height \(h\) the active indices have \(M_s<2h\). Their dyadic displacement sum is bounded by \(2 R_{s_*}\) at the largest active index. For a pair of points, if just one is active the zero taper at the other gives a difference at most \(2R_s d/M_s\). If both are active add the field difference. Each coordinate lies in \([0,R_s]\) at that step, so the difference is in all cases at most \(R_s\). These are uniform estimates over subsets and starting levels.

In each schedule \(R_s/M_s\to0\). Raising the bottom level gives the prescribed relative displacement, and the uniform Lipschitz tails verified below can be made arbitrarily small as well. With relative displacement \(1/4\) before rounding, the rounded bound is \(h/4+1/2\le h/2\) when \(h\ge2\). A point of height one has not moved before rounding, so its error is also at most \(h/2\). This uniform claim applies to bounded occupancy. Injective integer assignment at a fixed displacement cap would contradict the two-copy lattice example. For the whole graph use finite boxes about the **original** seeds for each fixed vertex, without translating at any basepoint. Diagonal extraction stabilizes integer outputs. In the real case using the concentric triple of a unit cube before extraction gives a uniform limiting count, including points converging onto its boundary.

## 2. Schedules and probability estimates

For the power case with \(q_0=\max(q,0)\), the radius \(H_s=s R_s^{1/\gamma}\) and \(M_s=8 A H_s\) provide the hypotheses on the active set through \(2H_s\). Its closed \(2H_s\)-balls have at most \(C H_s^{q_0}\) vertices. Thus both the color count in the exponential moment estimate and the number of other sites whose seed sets can intersect a given one are at most this quantity up to rounding. The logarithm of the event dependency degree is \(O(s)\), using the old cap and a mesh with \(\delta=s^{-2}\). The exponent \(c s^{-4-q_0}R_s^{n-q_0/\gamma}\) dominates it, since \(q_0/\gamma<n\). The additive admission error is \(O(s^{q_0}R_s^{q_0/\gamma-n})\), summable.

The full-field displacement Lipschitz constant is at most \(C R_s^{1-1/\gamma}\), and the taper term is smaller. The sum for a pair at distance \(t\ge1\) splits into the geometric sums of \(R_s\) for \(R_s\le t^\gamma\) and \(t R_s^{1-1/\gamma}\) for larger radii. Both are \(O(t^\gamma)\). Inverting \(s\,2^{s/\gamma}\lesssim h\) gives \(R_s\lesssim(h/\ell(h))^\gamma\) at active indices. This includes the cases \(q\le0\). In the short logarithmic proof the loose dependency bound would no longer suffice. The refined one there is valid, because shared seeds imply candidate sites within \(2H_s\), and the cumulative Lipschitz constant is already bounded for every assignment of earlier fields by summability of \(O(s^{-1-\eta})\). Thus the candidate grid corners differ by \(O(H_s+R_s)\), giving logarithmic dependency cost \(O(\log s)\).

For the full logarithmic result I checked the use of [AP, Sections 4–7](audit_placement.md). Conditioning on the first uniform in the defining series for the density gives exactly (AP2). The one-dimensional interpolation differences at level \(j\) are \(O(2^{-2j})\) with \(O(2^j)\) active for each input. Weighting by \(2^{j/2}\) makes their \(\ell^1\) sums summable, while the evaluating tents with weights \(2^{-j/2}\) have bounded \(\ell^1\) sums. Tensoring gives (AP3) with a constant independent of mesh depth. In the anchored version only the sums of these coefficients over \(D_s\) are monitored. At most one seed in a batch affects any given summand, and the bound on the number affected by a center on \(Y_s\) is an upper bound on its count in \(D_s\). Thus the same successive rounding applies, with cost
\[
             O(V_*(J_s+1))=o(\delta_s R_s^n).
\]
After fixing the center seeds, random vertices have conflict radius \(H_s/2\), and their ball counts in \(Y_s\) give the stated \(V_*/s^3\) bound. The candidate count for each event and the number of grid events per involved vertex use only the old cap. This gives log dependency \(O(s)\), dominated by the exponent \(c s^2(\log s)^{a-2-2\eta}\). The subsequent interpolation to all translates uses the same cap. The taper region causes no stochastic error because it enters only the deterministic admission term.

For the deterministic cost at a moving point, the entire radius-\(2H_s\) ball in the fixed set \(Y\) is inside \(Y_s\) since \(m(x)>M_s/2\) and \(2H_s\le M_s/4\). Thus the two volumes in (PA11) are genuinely in the same fixed metric space for all active levels. Their ratio intervals have bounded overlap because \(H_s\) grows at least dyadically. At the last moving level the polynomial bound on its upper volume is guaranteed by (PA1), giving a uniform \(O(t)\) bound on the sum of local logarithmic costs through level \(t\). No such estimate is needed when one endpoint is inactive. The weighted sum in (PA10) therefore has a uniformly vanishing tail by dyadic grouping.

The profile schedules are consistent. For the iterated-logarithm profile,
\[
       M_s\asymp R_s s(\log s)^{2+\eta+p},\qquad
       \Psi(M_s)\asymp R_s^n/[s(\log s)^{B-n(2+\eta+p)}].
\]
The choice of parameters makes the exponent greater than \(1+2\eta\), as required. The case \(b>n+1\) follows since the extra power of the first logarithm dominates every fixed power of the second. For the sharper power estimate (PA4), \(M_s^q=K_0^q R_s^n/[s(\log s)^{1+\xi}]\), with successive ratios tending to \(2^{n/q}>2\). The ratio \(sR_s/H_s\) is \(O_\gamma(R_s^{1-1/\gamma})\) for every \(\gamma>q/n\), since \(n/q>1/\gamma\). Inverting the height relation gives the stated (PA4). Rounding adds only bounded errors throughout.

## 3. The spectral cell application

Take the moving-type clusters of [S, Section 3](lead_spectral.md). Their height is 1-Lipschitz along the cluster edges. Write \(d=2^j\) for the side at height \(h\), \(d\le h<2d\). The distance in maximum norm of a cell center to its parent center is \(d/2\). Interpolation with parameter \((h-d)/d\) moves the center by at most \((h-d)/2\). Thus the seed is at distance at most \(h/2\) from every base point in its cell, using either geometric centers of half-open cubes or means of the integer coordinates. For adjacent types at the same scale, intersecting cells coincide and the seed changes by at most \(1/2\). At a scale change the last child seed is within \(1/2\) of the parent center, exactly the seed at the next height. This establishes the seed Lipschitz bound.

In a radius \(R\) cluster ball with initial height at least \(4R\), all heights are between \(h-R\) and \(h+R\). The dyadic sides are within a fixed factor. The ball is connected, so all its cells lie inside any one of maximal side. Indeed along an intersection chain starting at that cell each successive smaller or equal dyadic cell that intersects the chosen maximal cell is contained in it. Hence at most a bounded number of cells can belong to any one type. There are at most \(V_\Gamma(R)\) types. This proves the first bound in (PA1), increasing the coefficient \(A\) if necessary, which only restricts the set of starting heights.

For heights in \([R,2R]\), at most \(|E| V_\Gamma(\lceil 2R\rceil)\) types occur. For each type a seed cube of side \(R\) meets seeds of at most a dimension-dependent number of cells: the cell side is at least \(R/2\), and every point of any contributing cell is within distance \(R\) of the cube. The second bound in (PA1) for \(T=2R\) follows from the growth profile, uniformly in the spatial translate. The integer output of PA has error at most \(h/2\) from the seed, so this even gives
\[
                      \|F_u(x)-x\|_\infty\le h(u)
\]
for these center conventions. In particular (S5) with coefficient 5 holds independently of the size of the core \(E\), while occupancy and edge jump bounds may depend on that size. This distinction suffices for the routing estimate using (S5).

For the groups of neighboring types within distance \(L\) of one type \(i\) with \(h(i)>L\), shortest paths to \(i\) avoid the core. At any fixed base point \(x\) these paths give actual cluster paths by choosing the cells containing \(x\). Within a fixed coarsest cell, the coarsest-type location is constant, and every other cluster location is within a common bound by the two paths of total length at most \(2L\). The ratio of side lengths is bounded in terms of \(L\) since all the positive heights differ by at most \(2L\). When heights are bounded, (S5) provides the same conclusion including the head. This checks both the position and the grouping statements of Section 3.

## 4. Sharper anchored endpoint

**Corollary PAA.** In case 3 of PA, the exponent assumption can be weakened to
\[
                   B>1+(1+\log_2 5)n .
\]
The placement part of [S](lead_spectral.md) applies verbatim to this profile. The previously claimed case \(b>n+1\) needs no such sharpening.

**Proof.** Apply the local fields of [RA](recognition_adaptive.md) in the buffered sets \(Y_s\) of PA. Keep \(D,p,J_s\) from PA, and choose \(\epsilon,\theta,\eta\) so that \(a=B-n(1+\eta+p)>1+2\eta\). Set
\[
    L_s=\log s,\qquad H_s=2^s s L_s^{1+\eta},\qquad
                  M_s=K_0 H_s L_s^p .
\]
Increase \(K_0\) to have \(20 D^{J_s+1} H_s\le M_s/(4A)\). Such a fixed constant exists by the definition of \(J_s\). The enlarged comparison radius lies within the validity range of (PA1) for every point of \(Y_s\), and
\[
     V_{Y_s,x}(20D^{J_s+1}H_s)\le C\,2^{ns}/(s L_s^a),\qquad
     \Psi(M_{s-1})\le C\,2^{ns}/(s L_s^a).
\]
The hypotheses (PA5) continue to hold. Build the independent threshold nets of RA with \(H_s\) in place of \(H_0\) in that proof, using the buffered metric, but count and round only on \(D_s\). As in Section 2, the number of old vertices in any support can only decrease. The extra \(O(1+\log L_s)\) threshold factor in the discrepancy gives \(O(V_*(1+\log L_s)^2)=o(\delta_s 2^{ns})\). The residual field depends on seeds out to \(H_s/8\), with random points satisfying the sparse bound in their radius-\(H_s/2\) balls. This gives the same coloring and event estimate. New admissions again use only (PA7).

At each active site \(x\), every ball in the RA local variables
\[
  \Lambda_s(x)=\min\left(1+3L_s,\
      1+\log\frac{V_{Y_s,x}(20D^{J_s+1}H_s)}
                       {V_{Y_s,x}(H_s/32)}\right),
       \qquad \lambda_{H_s/16}^{Y_s}(x)
\]
is equal to the corresponding ball in \(Y\) by the enlarged buffer. Through index \(t\) the ratio intervals of \(\Lambda_s\) overlap at most \(O(1+\log\log t)\) times, since \(H_s\) at least doubles and \(D^{J_s+1}\le C(\log t)^p\). At the last active index its upper ball has logarithmic size \(O(t)\) by (PA1). Therefore the sum of these local terms is \(O(t(1+\log\log t))\) uniformly. The \(\lambda\)-terms have sum \(O(t)\) by the fixed-ratio argument. The weighted Lipschitz cost is summable by the same dyadic grouping as in RA, since the resulting scalar series is bounded by a constant times \(\sum_{j\ge2}(1+\log j)j^{-1-\eta}\). When one endpoint is inactive the taper alone supplies the estimate. The taper contributions are summable as \(2^s/M_s=O(1/(s L_s^{1+\eta+p}))\).

The inversion of (PA8) gives a displacement of order at most
\[
          1+\frac{m(x)}{\ell(m(x))\ell_2(m(x))^{1+\eta+p}},
\]
which still satisfies the required little-oh bound. All uniformity, rounding and exhaustion arguments are unchanged. This proves the corollary. \(\square\)
