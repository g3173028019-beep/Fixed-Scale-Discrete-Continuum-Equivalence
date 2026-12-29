# Uniform placement, its scheduling obstruction and a local dual test

**Verdict.** The additive estimate [PU1](power_uniform.md), its block criterion and finite bound, the scheduling obstruction [PB](power_barrier.md), subdivision result [PRL](power_routing.md), and spatially local sufficient test [PLV](power_local.md) pass. In PL6 the displayed small-ball count needs the axial loss already noted in the next paragraph of that proof. Section 4 gives a single valid formula. The resulting PL6 estimate and PLVX conclusion are unchanged. None of these arguments establishes a general obstruction at logarithmic deficits between \(n\) and \(n+1\), inclusive. Sections 5–6 strengthen PB to one fixed graph and give a dual characterization of the optimized PL2 test.

## 1. The additive one-scale lemma

All distance comparisons here use the finite set's ambient metric. The two net radii \(H,H/10\) in PU permit two distinct bounds which must be used on their respective nets. At a large center the disjoint \(H\)-ball has size at least \(V_* B^{-4}\). Hence a ball of radius \(12H\) sees at most \(B^4\) large centers. At a small center the disjoint \(H/10\)-ball has size at least \(e^{-j}\) times any union of such balls centered in a common radius-\(12H/10\) ball containing that center. In fact the entire union fits in radius \(25H/10\) about each listed center. The small center's influence ball of radius \(3H/10\) meanwhile has size at most \(V_* B^{-4}\). Neither estimate requires a doubling hypothesis.

For each \(x\) within \(2.4a\) of a net center, some unconditioned score is strictly above the floor. Conditioning on the other exponential scores and raising the required score by \(\gamma\) multiplies the exceedance probability by at least \(e^{-\beta\gamma}\). This remains true when the earlier required exponential value was negative. The probability of any truncation violation on the candidate list is bounded by \(B^{4-32}\) for the large net and \(e^{j-32B}\) for the small net. One can fix a positive absolute \(c\) satisfying the displayed inequality for all \(B\ge3\), because \(B^{-3/4}\log^2 B\) is bounded there. The failure probabilities after independent repetitions and Markov's inequality are \(B^{8-h_1/4}\) and \(e^{3B-h_1B/2}\). At \(h_1=128\) each times \(e\) times its dependency degree plus one in parentheses is less than one. The balls of radius \(5.4a\) contain every score on which a center event depends. This proves the simultaneous bounds PU2 independently of the later displacement seeds.

The collar neighborhood of radius \(H/200\) gives a center within \(2.05a\) in its own units for at least one of the two nets. The secondary maximum is therefore at least \(-20.5A\). A score at distance at least \(2.4a_z\) contributes at most \(-23A\). For a truncated rate-one exponential, where the density is nonzero it equals the exceedance probability plus \(1/(e^A-1)\). Differentiating the finite product of marginal distribution functions bounds the sum of the exceedance terms by the probability of exactly one exceedance. The offsets contribute at most one. Hence the distribution is continuous with slope at most two. A common-seed difference bound \(h\) and marginal density bound \(C\) give transformed difference at most \(2Ch\) by comparing the distribution functions at arguments displaced by \(\pm h\).

In the primary field a zero weight contributes at most \(-3A'\), below the offset uniform. At a unit weight the primary score is nonnegative and dominates the offset. At most \(h_1+h_2\) scores can contribute at a point, so their offsets cost at most one and the uniform density adds one. The slope after marginal transformation is \(O(A'/(H\gamma))=O(B/H)\). The independent threshold fields occur at at most two consecutive levels and one has coefficient at least \(1/2\). The final marginal density before its transform is therefore at most two. The dyadic collar slopes sum through the largest active threshold at one endpoint, at most \(2\max(\lambda_H(x),\lambda_H(y))\). This proves the deterministic bound of PU1 for every seed choice.

**Conditional rounding.** A product of independent uniforms has the required cube law. For the kernel in [AP2–3](../dcet2/audit_placement.md), the \(2^{-n}\) factor in the expectation is canceled exactly by the factor \(2^n\) in the new normalized density. The interpolation coefficient norm on the input and the reconstruction norm at one mesh point are uniformly bounded even when the translates at the next refinement are far more numerous. Only the input coefficient vectors are averaged and rounded. When one batch is being chosen, all earlier values and all original distribution functions are fixed. Integrate over the later random seeds. At a single site only one current seed vector appears, so linearity produces a deterministic sum of one-variable vector functions. Sharing a later seed between several sites does not spoil this decomposition. The norm of the summand at one current seed is at most \(C_n\) times the number of affected sites, before or after taking the conditional expectation.

The large-net primary batches must be combined over each parity of the dyadic threshold index. This is legal since no point sees two positive threshold weights of one parity. The total number of these batches is then \(2h_1\). The small-net primary count times its support bound is \(O(V_* B^{-2})\) per threshold. For secondary seeds use the two disjoint-support colorings. The deterministic success mask removes the effect of a secondary seed on every site which has any unit weight, uniformly over all other seeds. Thus large-net secondary batches cost \(O(V_* B^{-4})\) in total at that threshold and small-net ones \(O(V_* B^{-4}e^{-2B})\). A batch with support bound below one has zero affected sites by integrality and costs zero. The tolerance in RP4 can thus be charged only to nonempty batches. The discrepancy is \(O_n(V_*)\) **before** division by \((R/2)^n\). Compactness in the finite product of cubes and a nested sequence of dyadic grids give the inequality at all translates, by continuity with no extra loss. The resulting vector is deterministic. The proof does not require an independent random field after rounding.

## 2. Schedules and finite estimates

In PU2 the block-constant sequence \(u_i\) has total sum over \(I_h\) exactly the block term in PU3. Its exponentially smoothed sequence \(b_i\) dominates \(u_i\), is summable, and has adjacent ratios between \(2^{-1/4}\) and \(2^{1/4}\). Each raw target scale \(2^i b_{i+d}\) increases by a factor between \(2^{3/4}\) and \(2^{5/4}\). Thus each source index can be used at most twice at successive dyadic target levels and the source index can rise by at most two. Consecutive admission heights are equal or differ by a factor of two or four. The overshoot by at most \(2^{5/4}\) gives the direction of the inequality in PU4.

If a vertex enters the test when descending from \(s\) to \(s-1\), its only possible previous movement is at \(s+1\) with the repeated height, costing at most \(2R_s\). The current displacement adds at most \(R_s\). A compact-support kernel test at radius \(R_s/2\) consequently sees possible seed positions in a cube of side at most \(8R_s\). This is less than \(M_{s-1}'\) eventually. At most two annuli suffice. Shifting the volume profile forward to \(2^{i_s+d}\) in both costs is important for a profile with large jumps.

At a moving vertex all balls through \(20H_s'\) are in the height buffer. They are counted on the same finite set at all moving scales. The log-volume increments telescope with bounded overlap, giving partial sums \(O(1+j)\) through source index \(j\). For a shift by \(q\), blocks with \(2^h\le2|q|\) cost at most \(4|q|\sup u_i\), and on the others the shifted indices stay within three adjacent blocks. The resulting estimate on the weighted block suprema of \(b_{i+d}\) is summable. This proves uniform small tails for the Lipschitz costs, including tapers. At height \(m\), the actual displacement is bounded by twice the largest active target scale, which is \(o(m)\). For integer output fix low vertices to the nearest lattice site of their original seeds and make the relative error at higher vertices at most \(m/4\) before nearest rounding. At \(m\ge2\) the result is within \(m/2\). No claim of arbitrarily small Lipschitz constant of the **integer** correction follows from nearest rounding.

For the finite bound \(t=1+\log N\), the chosen ratio \(R/H=\Delta t^{1/n}\) makes the cap cost \(O_n(1/t)\) per level. The sum of the raw local log costs is \(O(t)\) at every vertex, and the bottom cubes have occupancy \(O_n(R_0^n)\). Integer block coding at that scale costs a multiplicative constant and an additive \(O_n(R_0)\) on pairs. This verifies the finite Lipschitz bound \(O_n(\Delta t^{1+1/n})\). For a logarithmic profile with \(0\le b\le n+1\), taking \(H=2^s s^{b/(n+1)}\) and summing by parts gives Lipschitz and cap costs both \(O(T_N)\) before final coding. Coding then costs a factor \(O(T_N^{1/n})\). These are sufficient bounds for all the specified spaces.

## 3. Barrier and subdivision sharpness

In PB the comb at level \(Q_j\) has attachment count in any base interval of length \(r\) bounded by \(C(1+r^\epsilon)\) because the number of admissible powers \(\lfloor k^{1/\epsilon}\rfloor\) is bounded by the difference of the concave function \(u^\epsilon\) at the endpoints enlarged by one. A radius-\(r\) ball meets at most \(O(r)\) points on each such tooth. Placing orders four apart in the logarithmic block index ensures \(Q_{j+1}\ge Q_j^4\) eventually, including the allowed drift of \(H_{s_h}\). At the root, the earlier combs visible at \(Q_j/100\) have total size \(O(Q_j)\) and the new comb supplies \(\gtrsim Q_j^{1+\epsilon}\) by \(20Q_j\). Thus the argument forcing PB3 works for arbitrary schedules. In the recovery of dyadic costs, the shift \(s=i+\lceil\log_2 B_h\rceil\) stays in the current or preceding block since \(B_h\ge2^{-2^h/4}\). Then \(H_s\ge2^i\) and each index \(s\) is charged at most twice. Hölder with exponents \((n+1)/n,n+1\) proves PB2. The variable-target variant uses the increasing intervals \([\log R_{j-1},\log R_j]\), on each of which the integral of \(du/u\) is at most the interval length divided by the lower endpoint for large \(j\). Thus the stated divergence argument does not need bounded ratios.

In PRL the endpoint color bound counts a loop twice. After coloring, initial addresses and terminal addresses each occur at most once per class, so the separate horizontal permutations on enlarged cubes are well defined. A one-dimensional alternating comparison network sorts after at most \(2h\) steps by the stated inversion argument. The higher-dimensional construction follows by splitting the regular bipartite layer multigraph into perfect matchings, and permits collisions between different token trajectories only at noninteger times, which have no associated vertices. Repeating a routed position changes occupancy by a fixed factor. At a given address, vertical paths have uniformly bounded occupancy over all length scales by the bound on endpoint incidences there. The horizontal slab at any fixed height involves at most two dyadic scales. This proves bounded occupancy including very long paths among very short ones.

For comparable-length subdivided bounded-degree expanders, edge expansion of the base controls the sum of the absolute deviations of each original coordinate from its median by a constant times \(m J L\). Markov's inequality after summing over coordinates confines half the original vertices to a ball of radius \(O(JL)\). Distinct edges incident to those vertices number at least a constant times \(m\), since the base is connected. They give \(\gtrsim mL\) distinct vertices of the subdivision in a ball of the same order, also for \(L=1\) by counting the original vertices. This gives \(J\gtrsim (m/L^{n-1})^{1/n}\) by packing at unit separation. The upper placement with original occupancy \(B=\lceil m/L^{n-1}\rceil\) has final occupancy \(O(B)\) because the routing jump bound within one color is independent of \(B\). Residue separation gives the matching exponent. For the assembled ray graph, when \(b\ge n\) each translated block lies in a ball of radius \(O(L_j)\), negligible relative to the inter-block distance \(\asymp L_j\log m_j\). At \(b<n\) the individual lower bounds diverge. This verifies sharpness of PRL3 **for that family**. In the product extension enlarging one concentrated slice by a radius-\(L_j\) ball of the auxiliary factor multiplies the lower vertex count by at least \(c L_j^s\), exactly the power added on the ambient packing side.

I ran [the finite routing checks](power_checks.py), including 5,913 line permutations, 15 samples at each of four higher-dimensional box sizes and the three sampled subdivisions. They returned successfully. The exact volume and asymptotic estimates use the arguments above.

## 4. The varying-radius lemma and local examples

At an active interpolating level \(i\), the radius \(h(x)\) lies in \([2^{i-1},2^{i+1}]\). For \(H=2^i/256\), the entire ball of radius \(20H\) about \(x\) is in the enlarged level set \(Y_i\) by the 1-Lipschitz condition on \(h\). On \(Y_i\), \(20H\le h/2\), and at active vertices \(H/100\ge h/10^6\). Hence the support bound and the local slope used by PL1 transfer from PU. The parity of \(i\) gives a second grouping independent of the threshold parity in PU. Combining a batch across all levels of one parity is valid because a vertex has positive interpolation weight at at most one such level. The cumulative discrepancy bound therefore costs just a fixed factor.

For an infinite connected graph the first-excess radius is attained, finite and 1-Lipschitz by ball inclusion. Its lower test scale is valid because \(W_s\ge2\) and hence the integer radius is at least one. The grouping in PL2 follows from
\[
     2^{sn}w_s<V_x(2^{i+1})\le C\,2^{in}w_i
                  \quad\text{if }2^i\le h_s(x)<2^{i+1}.
\]
For \(s>i\), the quotient of the left weight by \(2^{in}w_i\) is at least \(2^{(s-i)(n-1/2)}\), so \(s-i\) is uniformly bounded above. The same argument applies in PLVA whenever the first-excess cap does not bind, since \(2^{i+1}\le m(x)/K\). Under the cap, \(V_x(h/2)\le C(1+h)^n\) follows by the restricted PL2 test. Sum the corresponding slopes at fixed \(m\) by geometric growth of \(R_s\), using only \(C_K 2^{s_*}\log(2+m)/m\) at the last moving scale. The ratio condition in PL3 makes \(2^s/M_s\) nonincreasing and summable, hence \(s 2^s/M_s\to0\). This verifies removal of the extra alternatives in PLVA.

**Uniform form of PL6.** In the notation of PLVX a valid simultaneous lower bound on the smaller original-vertex ball count, for \(P=r/L\) large and fixed \(K_1\), is
\[
              c(1+\min\{h,P\})(1+\min\{P,u(t)\})^n .
                                                               \tag{APU1}
\]
Using \(hB\) in the first minimum without qualification could overstate the lower bound near the thick end for \(P\asymp hB\). The total original count is \(O(h^{n+1})\) there. This is exactly the axial factor loss noted in PLVX. For a direct uniform proof, take
\[
            p=\min\{\lfloor h/4\rfloor,
                         \lfloor P/(10(n+1)K_1)\rfloor\}.
\]
If \(t\ge p\) use \([t-p,t]\), with width at least \(u(t)\). If \(t<p\) use \([0,p]\), with minimum width comparable to \(h\) and deficit from the center coordinates at most \(p+1\). The transverse box of radius \(3p+3\) about the center intersects the common width in at least the required fixed fraction of \((1+\min\{P,u(t)\})^n\) vertices per layer. The axial and transverse cost leaves room for an incident subdivided path, so counts scale by \(L\). The ratio of the upper and lower axial counts is at most \(C(1+P/h)\). For the transverse widths it is at most \(C(1+P/h)^n\), by \(u(t)=\lfloor h/(1+t/h)\rfloor\). Since \(hL\asymp D\), this proves PL6 in all cases.

For PL7, the two nontrivial normalized bounds \(r/L^n\) and \((h/B)^n/r^{n-1}\) cross at \(r=hL/B\). Their minimum is therefore \(O(j^{-b-c})\) throughout the terminal range. At \(r\gtrsim DB\) compare instead with total size \(O(D^n/j^b)\). The sum on the ray at lower attachment scales is \(O(1+r)\) by \(2^{n\sqrt{\log_2(4r)}}=O(1+r)\). For a center in a block the external part is bounded by the ray estimate since every exit uses the junction. In the inside-dominated range PL6 costs at most \(O(1+|i-j|)\) after taking the logarithm. The normalized two-term geometric minimum in PLVX follows from \(r/L^n\asymp2^{i-j}/j^b\) and \(D^n/(r^n j^b)\asymp2^{n(j-i)}/j^b\). Summing gives \(O(j^{(a-b)/n})\), with a uniform vanishing tail by \(a<b\). The small-\(r\) linear term sums separately. This proves PLVX, including the necessary threshold \(b>1\) for that local test on a two-sided supremal profile.

## 5. The barrier is witnessed by one graph

**Theorem APB.** Fix \(0<\epsilon<1\). There is one bounded-degree connected graph \(X_\epsilon\) of uniform growth \(V(r)\asymp r^{1+\epsilon}\), independent of the schedule, target dimension \(n\) and envelope \(\Psi\), such that the second bound in PB1 on this graph alone forces PB3. Thus for every envelope in PB, the two costs in PB1 are simultaneously summable for some schedule on this single test graph, retaining \(\Psi\) in the first cost, exactly when PB2 holds. If some connected bounded-degree graph realizes \(V(r)\asymp\Psi(r)\), one can choose a single test graph with this profile and charge the **actual** supremal volume in the first cost.

**Proof.** Enumerate the finite strictly increasing lists of dyadic integers \(q_1,\ldots,q_l\) starting sufficiently large and satisfying \(q_{i+1}\ge q_i^3\). Place a distinct origin for each list on a common integer ray. Reserve a disjoint interval of radius \(100q_l\) around each origin. At offset \(q_i\) to its right, attach the comb of PB Section 2 of size parameter \(q_i\). For each fixed scale \(q\), distinct attachments of that scale are at least \(q\) apart on the ray. In fact the same separation by the smaller scale holds for any two attachments, either by disjoint reserved intervals or the cubically increasing sequence in a list. The maximum degree is uniformly bounded.

In a ray interval of length \(2r\) attachments of scale \(q\le r\) contribute at most
\[
                  C\sum_{q\le r,\ q\ \mathrm{dyadic}}
                           (1+r/q)q^{1+\epsilon}
                         \le C' r^{1+\epsilon}
\]
vertices. Larger attachments occur at most three times there and within each one the comb estimate of PB applies. A center off the ray needs only add its own comb to the bound at its junction. Conversely taking singleton lists of all dyadic sizes gives the matching supremal lower estimate.

If \(q_i\le H<2q_i\), the \(H/100\)-ball at the list origin contains \(O(q_i)\) vertices by the smaller comb bound \(O(q_i^{(1+\epsilon)/3})\). The \(20H\)-ball contains the whole \(i\)-th comb. The reserved interval precludes all unintended attachments inside these radii. Hence \(\lambda_H\) at this origin is at least \(c_\epsilon\log H\) for **every** such \(H\).

Now take any schedule satisfying the second bound of PB1 on \(X_\epsilon\). As in PB, remove the indices with \(A_h<2^{-2^h/4}\), and take the maximizing \(s_h\) in each remaining block. In each residue class modulo four the radii \(H_{s_h}\) eventually grow at least as fourth powers. Round them down to dyadic integers. Every finite prefix of these rounded radii after that initial omission gives one of the enumerated lists, and all its selected terms satisfy the preceding log lower bound at one common origin. The uniform supremum over vertices bounds \(\sum_h 2^h A_h\) on each such prefix, hence on the whole class. This proves PB3 and the assertion via PB Section 3. If a second graph has the required two-sided profile, join it at the initial ray vertex by one edge, starting all reserved intervals strictly away from that vertex. For a ball meeting both graphs the two contributions are bounded by their original supremal volumes at the same radius, one centered at the appropriate endpoint of the joining edge. The tested comb-ball bounds remain unchanged, and the resulting volume is comparable with \(\Psi\). \(\square\)

For example at each fixed deficit \(b\in[n,n+1]\), join \(X_\epsilon\) to the positive subdivision example of PRL3. The joined graph fits in dimension \(n\) because \(X_\epsilon\) has exponent below \(n\) and the other factor fits by PRL3. Translate placements to bring the two origins together and separate the bounded overlap by fixed residue coding. Nevertheless the actual two costs of PB1 cannot be summed on this one graph at any choice of source radii. This gives a concrete distinction between the additive bounds and actual placement.

## 6. A dual characterization of the local condition

The radius test PL2 asks for one summable allowance sequence that controls all vertex sums. The following equivalent condition involves only volumes at finitely many centers at a time. Put
\[
   a_i(x)=2^{-i} V_x(2^{i+1})^{1/n}
                   \left(1+\log\frac{V_x(2^{i+1})}{V_x(2^i/10^6)}\right),
 \qquad p=\frac{n}{n+1}.
\]
For the height-restricted version set \(a_i(x)=0\) whenever \(2^{i+1}>m(x)/K\). Take \(I_{-1}=\{0\}\), \(I_h=\{2^h,\ldots,2^{h+1}-1\}\) for \(h\ge0\), and \(m_h=|I_h|\). Write
\[
                   B_h(x)=m_h^{1/n}\sum_{i\in I_h} a_i(x).
\]
For \(\nu\) ranging over finite convex combinations of vertices, use \(B_h(\nu)=\sum_x\nu(x)B_h(x)\).

**Theorem APL.** The following conditions are equivalent.

1. Some positive nonincreasing summable \(w_i\) with \(w_{i+1}\ge 2^{-1/2}w_i\) satisfies \(\sup_x\sum_i a_i(x) w_i^{-1/n}<\infty\).
2. Such a sequence exists with the same sums having uniformly vanishing tails.
3. The intrinsic test
\[
                       \sup_\nu \sum_{h\ge-1} B_h(\nu)^p<\infty   \tag{APU2}
\]
holds.

In PLVA, when allowing replacement of \(w\), the seed count in PL3 remains valid after enlarging \(w\). Thus existence of a sequence with a uniformly finite restricted PL2 sum and PL3 suffices without a separate tail assumption.

**Necessity.** For a sequence in assertion 1 let \(v_h=m_hw_{\min I_h}\). Its sum is finite by monotonicity and comparison with the preceding block. For every finite mixture,
\[
          \sum_h B_h(\nu)v_h^{-1/n}
                  \le\sup_x\sum_i a_i(x)w_i^{-1/n}.
\]
Hölder applied to \((B_h(\nu)v_h^{-1/n})^p v_h^{p/n}\) proves (APU2), with a uniformly vanishing tail since \(\sum_h v_h\) converges.

**Sufficiency.** First keep only finitely many consecutive blocks starting at \(-1\). Their vectors \((B_h(x))_h\) form a bounded set by (APU2). On the closed convex hull choose \(B^*\) maximizing \(\sum_h B_h^p\), which is at most the bound in (APU2). Omit any coordinate identically zero. On the remaining coordinates \(B_h^*>0\). Indeed mixing in mass \(t\) at a positive value in a zero coordinate gains order \(t^p\), exceeding the possible \(O(t)\) loss on the existing positive coordinates. Differentiating at \(B^*\) toward each vertex gives
\[
          \sum_h B_h(x)(B_h^*)^{-1/(n+1)}
                               \le \sum_h (B_h^*)^p .
\]
Consequently \(v_h=(B_h^*)^p\) has uniformly bounded sum and satisfies \(\sup_x\sum_h B_h(x)v_h^{-1/n}\le C\). Add a fixed positive summable background such as \(2^{-h-2}\) on all blocks, including the omitted ones. This only decreases the test values. A diagonal limit as the finite block range increases gives a single positive summable \(v\) satisfying the same bound, by passing first to each fixed partial sum and then to the supremum.

Choose \(c_h\ge1\) tending to infinity sufficiently slowly that \(\sum_h c_h v_h<\infty\). Set \(w_i^0=c_hv_h/m_h\) on \(I_h\). This sequence already gives uniformly vanishing tails because each block cost has decreased by \(c_h^{-1/n}\). Make \(w_i^1=\sup_{j\ge i} w_j^0\). It is summable, since
\[
    \sum_i w_i^1\le\sum_h m_h\sum_{l\ge h} c_l v_l/m_l
                                   \le C'\sum_l c_l v_l .
\]
Finally let \(w_i=\max_{0\le j\le i}2^{-(i-j)/2}w_j^1\). This is nonincreasing by the recursion \(w_{i+1}=\max(w_{i+1}^1,2^{-1/2}w_i)\), has the required lower ratio and stays summable by geometric convolution. Both enlargements preserve the uniform tail bound. If a preexisting allowance is needed for PL3, take the pointwise maximum with it. This proves assertions 2 and 1. \(\square\)

The supremum in (APU2) includes mixtures because a common schedule must handle disjoint regions whose expensive scales differ. Testing only individual vertices would generally give a weaker numerical condition. APL characterizes the local sufficient test and makes no claim that every placeable graph satisfies it.

## 7. A finite metric bound with a local rather than uniform cost

For a finite nonempty \(N\)-point metric space of minimum distance at least one, use the unrestricted \(a_i,B_h\) from Section 6 and define
\[
            F=\sup_\nu\left(\sum_{h\ge-1} B_h(\nu)^p\right)^{1/p}.
\]
This is finite since \(a_i(x)\le 2^{-i}N^{1/n}(1+\log N)\), and \(F\ge1\) by \(i=0\).

**Theorem APF.** The space admits an injective integer placement in dimension \(n\) with Lipschitz constant at most \(C_n F\). In particular this recovers the finite bound of PU3, with an adaptive improvement whenever the local cost is smaller.

**Proof.** In the finite-block maximization proof of APL divide \((B_h^*)^p\) by \(F^p\) before adding the geometric background, so that the \(v_h\) have sum at most two. Since \(p+p/n=1\), the cost bound becomes \(F\). Use \(c_h=1\) throughout the remainder of the argument and add \(2^{-i/2}\) to the final weights. Thus \(\sum w_i\le C_n\), \(w_i\ge2^{-i/2}\), with the same monotonicity and ratio bounds as PLV and
\[
                      \sup_x\sum_i a_i(x) w_i^{-1/n}\le F .
\]
Put \(R_s=2^s\), \(W_s=F^n 2^{sn} w_s\). If \(W_0\ge N\), a direct assignment to a cube of side \(O_n(F)\) suffices. Otherwise let \(S\ge0\) be the last index with \(W_S<N\). At radius \(R_S\) start with the zero map, of cap at most
\[
                      N/R_S^n\le 2^n F^n w_{S+1}.
\]
For \(S\ge s\ge1\) take first-excess radii \(h_s\) for \(W_s\) as in PLV. They are finite, at least one and 1-Lipschitz by the ball inclusion argument, also for a nongraph metric. In the group \(2^i\le h_s(x)<2^{i+1}\),
\[
       F^n 2^{sn}w_s<W_x:=V_x(2^{i+1})
                              \le F^n 2^{in}w_i .
\]
Thus \(s<i\) since \(2^{sn}w_s\) is strictly increasing. In particular \(w_s\ge w_i\). The geometric sum of \(2^s/h_s(x)\) over this group is at most \(2F^{-1}(W_x/(2^{in}w_i))^{1/n}\). Multiplying by the local log-volume factor and summing shows that the accumulated PL1 Lipschitz bound is \(O_n(1)\). The density cost is at most \(C_n F^n\sum_s w_s\). At unit scale, assign the at most \(C_n F^n\) occupants of each unit cube to an integer box of side \(O_n(F)\) as in PU3. Minimum distance one absorbs the additive movement, proving the Lipschitz bound.

To compare to the uniform estimate let \(T=1+\lceil\log_2 N\rceil\) and \(\Delta\) be as in PU3. Up to \(i\le T\), each \(a_i(x)\) is at most \(2\Delta\) times its local log factor. The factors sum to \(O(T)\) at each point by telescoping with fixed overlap. Hence for any mixture, Hölder over the blocks meeting these indices gives
\[
 \left(\sum_h
      \left[m_h^{1/n}\sum_{i\in I_h,\ i\le T}\nu(a_i)\right]^p
        \right)^{1/p}
            \le \left(\sum_{I_h\cap[0,T]\ne\emptyset}m_h\right)^{1/n}
                           \sum_{i\le T}\nu(a_i)
            \le C_n\Delta T^{1+1/n}.
\]
For \(i>T\), use \(m_h\le i\) when \(i\in I_h\) and subadditivity of the power \(p\). The sum of the \(p\)-powers is bounded by \(C_n\sum_{i>T}(i^{1/n}2^{-i}N^{1/n}T)^p\), giving at most \(C_n T^{1+1/n}\) after taking the root. This proves the comparison.

For example, boxes in the regular integer lattice of the target dimension have bounded \(\Delta\), and \(F\) may still diverge. The local upper bound does not purport to identify the optimal finite distortion on every metric. On the other hand all finite subsets of the PLVX example inherit a bounded-distortion placement from a test with uniform constants in the ambient metric, even for \(1<b<n\), where general finite subsets of the subdivision obstruction family need unbounded jumps. \(\square\)
