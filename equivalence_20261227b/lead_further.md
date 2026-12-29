# Further results after the first integrated edition

The overview is followed here by the results from the second research interval. The short articles keep their proofs and scope. This chapter gives the dependencies and distinguishes the open endpoints from proved special cases.

## 1. Single-step equivalence at all orders

**Dimension and conditioning.** An immersion has a further necessary condition, [AC](lead_condition.md). Assume a candidate at the matching Euclidean dimension \(d\) with a uniform positive transition floor. Fix a root. For most pairs of a center in its radius-\(R\) ball and a dyadic scale \(s\) between \(R^\alpha\) and \(R\), \(d/(d+2)<\alpha<1\), at least \(c s^d\) strictly positive singular values of the local map \(U^*\) are below \(e^{-\delta s^3}\). Zero singular values do not count. The argument uses the [Rayleigh descent](general_operator_cut.md) and [stable synthesis](general_operator_stable.md) to produce the same low spectral vectors in separated pieces up to cubic exponential accuracy. If the local positive singular values are well separated from zero, these differences can be converted to exact null vectors, whose dimension cannot be incurred afresh at every scale. The [audit](review_condition.md) gives stronger estimates, including the scale endpoint with the fixed-root convention. No general impossibility is inferred solely from poor conditioning.

**Strengthened smooth obstructions.** [RS](general_regular_simple.md) removes transverse zeros in HA. At a nonanalytic point all common vectors in the degree-two product range have vanishing first jet. Multiple shared zeros are not removed in general. [MS](general_metric_scalar.md), [MP](general_metric_period.md) and [GP](general_slices_period.md) exclude any finite Euclidean dimension under the indicated complex continuation hypotheses. [MX](general_metric_sphere.md) treats analytic spheres including dimension four. [MW and MWR](general_metric_wave_rank.md) give analytic torus examples whose speed varies along a level, using [a wave estimate](general_metric_wave.md). [OW4](general_operator_windows.md) is a separate lower bound of order \(R^{d+1}\) in the limsup for a residual analytic family with the very same first Fourier embedding and volume law. The proofs and estimates are compared in [the metric review](review_metric.md), [wave review](review_wave.md) and [observability review](review_observability.md).

**Products.** [DP](singular_extension_product.md) requires only one controlled factor beside the algebraically independent probes of the other. For the stated tensor sectors of total rank \(r\), the reciprocal dyadic sum \(\sum_j 2^{jr}/\sup_x|B_{2^j}(x)|\) must converge. In particular the least separated dimension is at least \(r+1\). See the [product review](review_products.md) for the exact scope and the distinction between projection of the row space and a comparison on a smaller graph.

**Symmetry.** For the family on \(SU(2)\times S^1\) with a nonzero mixed term and a complete separating band containing the circle phases, [TF](homogeneous_tilt.md), [TX](homogeneous_tilt_complete.md) and [the principal-axis argument](universal_growth_principal.md) now exclude every finite dimension whenever the quadratic part fails to commute with the coupling direction. The bound concerns the supremum of support-ball sizes. The commuting case has minimum five in this setting. This does not settle zero coupling. The [explicit first-band example](axes.tex) is the smaller self-contained family.


## 2. An identifiable four-sphere which is not metrically unique

For the [disk example](singular_extension_disk.md) the visible differential rank is two and the exact separated placement minimum is three. For \(k=3,\sigma>-1\) the smallest smooth model has dimension four. All smooth models at this dimension have the standard smooth sphere topology, with ordinary Riemannian volume
\[
                     \frac{8\pi^2}{3a^2\sqrt{1+\sigma}} .
\]
Here \(a\) is the generator scale of the disk, independent of the discrete separation. There are uncountably many nonisometric smooth metrics producing that same complete record. In the first-pair range \(-1<\sigma<6\), the band action and four delayed scalars suffice for this smooth conclusion. The short discrete fit in [DQ](singular_extension_test.md) gives a distinct inference at six. The proof of [topology and volume](singular_extension_topology.md) and [its audit](review_disk.md) identify where a smooth sphere-diffeomorphism result enters.

## 3. Observation length and mixed times

The generic single-step transitions \(1,2,\infty\) at orders four, five and six need not hold on particular metrics. For the complete first pair consisting of the unit and a normalized eigenfunction on the sources of [SL](six_late_plane.md) and [SG6](six_late_three.md), the outcomes are

| Maximum order | Analytic example SL | Smooth example SG6 |
|---|---:|---:|
| Through five | 1 | 1 |
| Six and seven | 2 | 3 |
| Eight and above | No finite dimension | No finite dimension |

These hold in every smooth dimension at least two, at sufficiently long fixed heat time on each given source or at any prescribed positive time after a constant rescaling of its metric. In each example the even and odd sectors have different reach at order two. Three inputs reach the whole scalar sector. The upper bound at seven therefore needs exact propagated multiplication on only the pair space and compression on the larger space. The extra condition at eight restores the full obstruction. The [plane audit](review_late_plane.md), [analytic lower audit](review_late_poles.md), [packet audit](review_late_packets.md) and [three-dimensional audit](review_three.md) check these new arguments separately. The separate [variable delay construction](six_late_delay.md), also checked in the three-dimensional audit, concerns the first order of failure on a line. It does not determine the subsequent minimum in general.

At order four and smooth dimension four the worst case for each finite list of rational rank \(r\ge2\) lies between \(r\) and \(r+1\), by [FM](five_mixed_lower.md) and [FS](four_sharp.md). The upper construction commutes on the whole atomic space. [TS](mixed_two_sparse.md) gives a sufficient condition for a three-coordinate, two-time comparison at five. [The review](review_four_sharp.md) explains why the extra tail hypothesis cannot silently be discarded. The order-five worst case is \(r+2\) at each prescribed list of rank \(r\ge3\), and the unrestricted rank-two case lies between three and four at this checkpoint.


## 4. Changes of support

The [signed operator criterion](general_dilation.md) is an alternative test for a prescribed subexponential growth envelope. It uses commuting observables and a contraction inequality for sign changes of each of finitely many operators. The contraction condition produces positivity and the correct reducing subspace. It can also be combined with the probability-floor test in [the review](review_dilation.md).

For the whole lattice at fixed \(n\) the [phase refinement](general_fill_phase.md) asks that the components corresponding to both orientations of the coordinate moves have zero kernel, and adds the analogous test at the identity when loops are required. The [direct lattice upgrades](general_fill.md) can change some of the old transitions while preserving the measured data. Preserving the entire old Markov process is stronger. The [dilation criterion](general_fill_dilation.md) includes a four-torus model in minimal dimension five for which preservation of the old process fails in every finite dimension under the new full nearest-neighbor requirement. Preservation of its measured action still succeeds on the five-lattice. The [audit](review_fill.md) checks the finite correction and infinite fibers. This example leaves open the equality of the two purely observational minima on arbitrary smooth records.
