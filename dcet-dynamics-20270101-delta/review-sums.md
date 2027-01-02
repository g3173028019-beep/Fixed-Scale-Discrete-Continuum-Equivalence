# Random-gap inverse audit and sums of several unlabelled readings

This note checks [sums.md](sums.md), including its sharp finite moment theorem and whole-distribution argument. It extends the experiment from two readings to **an arbitrary fixed number of readings with a joint distribution of successive gaps**. The gaps need not be independent of one another. The complete schedule is independent of the initial state. The exact observed scalar on its state space remains part of the data everywhere.

For at most \(m\) schedules and \(p\) ordinary parameters, moments through \(2m+p+1\) suffice irrespective of the number of readings, and this cutoff is sharp in the worst case (VS3–VS4). VS5 treats the whole distribution without a support bound, including an almost surely finite but unbounded size for a scalar of one strict sign. VS6 treats absolute differences of two readings at arbitrary gaps.

## VS1. Audit of the two-reading moment thresholds

I found no blocking error in RS or RL under the stated comparison classes. A support bound in a finite-moment assertion applies to both laws under comparison. The generic statements are simultaneous within the specified families, with the source-normalization correction of [the toral review](review-toral-inverse.md). They are not claims that every individual seed is identifiable or that the worst-case dimension count is necessary in a family with redundant parameters.

* **Reduction.** With \(F^N S=F^{N+j}\), induction gives \(F^N S^k=F^{N+jk}\) and the same addition of effective exponents for mixed positive compositions. All listed powers preserve the equal-preimage law and have uniform inverse-branch averaging, as in UX. Distinct effective powers can coincide only on a finite set, and two distinct lifts of the same effective power have no common value at a common input by uniqueness of covering lifts. If \(F^h=S^k\), degrees give \(h=jk\). The rival \(S\) commutes with \(F^h\), so \(S F^{lh}=F^{lh} S=F^{lh+j}\) at a sufficiently high multiple. Surjectivity cancels the right factor. This is the step needed to go from a matched power to the actual generator.
* **Sufficiency.** With \(m_1,m_2\) gaps and \(p\) continuous source parameters, \(P=p+m_1+m_2-2\). There are \(P+1\) informative rows through order \(P+2\). At the distinguished forward evaluations, backward terms can only collide on the excluded finite preperiodic sets. The two tails of the sign choice in the absolute-difference derivative give the same odd powers with the differentiated point first. The highest homogeneous determinant has nonzero Vandermonde coefficient. When the determinant vanishes at a multiple root, use a predecessor derivative for a regular containing equation, not an implicit function theorem on the singular determinant itself. The independent variable blocks then give codimension \(P+1\). At the second projection only the already full-rank moment derivative is needed. For Gaussian perturbations the two projections can condition on different finite coordinate sets by taking the countable union over successful minors.
* **The digit witness.** The reference digit variables are independent at the listed times. The backward derivative of a lag column depends only on the current digit and cancels in the column differences, for both signs. Test a putative relation by varying one future digit at a time. A polynomial in it of highest degree \(<q\) cannot be constant on its \(q\) values unless all positive-degree coefficients vanish. This proves rank for the entire rectangular collection. Smoothing and solving on a fixed finite span is justified by convergence of the polynomial coefficient maps and their derivatives on compact coefficient balls, so the final zero is exact. In (RS5) only the term at depth \(h\) from the unshifted response derivative survives. Its contribution to the first row is a nonzero multiple of the variance with the displayed sign.
* **The translation and coordinate parameters.** Differentiating the normalized response telescopes to (RS6), including the \(-q Z(D^{k-1}x)\) term. In (RS7) a differentiated low carrier at depth \(j+L\) meets an undifferentiated high carrier at \(j=0,h\). Their \(N\)-factors cancel and their trigonometric average is \(-\pi n_i K\). The reverse match would require \(j\ge L\). The change in the amplitude-only terms is \(o(1)\) by the one integration by parts and geometric summation in §4.1. Summing the two near terms gives exactly \(\lambda^L(2+\gamma(\lambda^h+\lambda^{-h}))\). The two digit indices in the far factor are independent of both near digits since \(L>s+2\). The centered extra fields have the claimed orthogonal expectation, and the near functions prescribe the desired columns by their distinct polynomial degrees. The order of choices matters. Choose the smooth data and the small target matrix, then the fixed large carrier coefficient and only then the frequency. The final small smooth correction restores all values without changing transversality. The starting telescoping seed itself need not obey the scalar inverse. The nonsingular zero persists on an open set, where it intersects the generic class, and in the fixed-source Gaussian row that open obstruction has positive probability by full support.
* **Families and stability.** In §5.1 the degree \(r(m_0-1)+1\) is sufficient by the pigeonhole principle. Reducing at a common zero gives simultaneous eigenvector equations for the monomial vector including the constant. No finite-dimensional quotient-basis assertion is required. Shrinking bump supports isolates atoms in total variation against each fixed finite measure by dominated convergence, without excluding all other evaluation points in open neighborhoods. The predecessor equations preserve the mixed Lipschitz/Hölder parameter estimate of §6.2 because the matrix inversions use nonzero minors on smaller boxes. In (RC1), the gcd cancellation is a cancellation of a common surjective **right** factor, and does not assume the two root maps commute. For state-dependent waiting the first moment and the weight inside the inverse-branch average are both necessary in the proof as written.

## VS2. Audit of arbitrary gap laws and a unified proof principle

The full-distribution proof uses more than plain linear independence of the individual lag laws. Its uniform perturbation in §§8–10 is what rules out countably supported signed dependencies. I checked the following potentially delicate steps.

1. In (RA1), the exponent used in the ball upper bound can be fixed first, and the shorter injective depth for splitting the return estimate can then be made smaller. For long returns one conditions on the terminal state. Injectivity of the first short segment leaves at most the indicated proportion of the preimages. On the normalized nil cover one may use a power with uniformly contracting inverse and handle the finitely many other small periods by the inverse function theorem. The comparison for the backward term is with \(A_* A x\), in that order.
2. In the partition argument the indices are first chosen with weights \(\int g\,d\mu\). The normalized bump to which the derivative is applied is \(g/\int g\,d\mu\), so averaging its contribution returns the original sampling measure. For different test and direction indices the target needs an independent redraw in its own bump before the two indices are averaged. The successful index array and tests are then fixed throughout the small cube. The uniform row-sum estimate is on the derivative minus **one fixed scalar matrix** \(c_{A_*} I\), which justifies integration along a segment for a lower Lipschitz bound.
3. Replacing long lags by an independent sample costs \(O(\theta^H)\) per test, independent of the lag probabilities, by inverse transfer on the first state argument. The coefficient net costs \(O(H^2)\) in its logarithm and the cube suppression has size of order \(nH\) with a larger leading coefficient. The dimension of the retained signed net, not a lower bound on any tail weight, is the essential point. For uniformity in the ordinary parameters the extra net costs only \(O(H)\) in its logarithm. The smoothing argument in §9.1 has \(3t/4\ge p+4\) with its stated \(t\). The small loss of a polynomial factor from the row-sum estimates is absorbed by its strict inequalities.
4. In §10 the added polynomial and bump coordinates all have summable smooth norms after the source factors are chosen by diagonalization. The first-stage estimates are unconditional at the discount net points, with a norm bound used only for transfer between them. After deleting the chosen bump scale, the baseline remains independent of that entire block. Rotate the selected pairs separately at each discount net point, without claiming independence across the net. Bounding the intersection with the large cube by the unconditional Gaussian density gives the stated \(O(n\log^2 n)\) loss below the order \(n^2\) gain. Conditioning on the new smooth part before invoking E is valid. The ensemble is allowed to depend on the prescribed countable source class.
5. In §11 the shorter cutoff for **derivatives** and longer cutoff for **expectation values** have different roles. The branch contraction bounds give the large-power return estimate uniformly. For the bounded powers the finite-order directional derivative argument is local on compact normalized parameters, with coincidence identically on a chart excluded first. A relative central translation acts with bounded displacement on the compact quotient, and its higher iterates need only be controlled for logarithmically many steps when transferring the derivative arrays. The final longer comparison net tolerates an exponential number of points. Finite gcd stabilization and compactness then give the exact root obstruction.

I found no need to change the stated two-reading threshold or to impose a tail assumption. The next sections give a simplification of the scalar smoothing and a generalization for whole laws. All dimension and genericity assertions below use the same source classes, sampling law and available perturbations as RS or RU–RG unless a narrower class is specified.


## VS3. Arbitrary finite blocks at only one additional moment

Use the sources, discount and seed quantifiers of RS. Fix any number \(s\ge1\) of successive strictly positive integer gaps. Draw the **whole** schedule independently of \(X\), with arbitrary dependence among its gaps, and set
\[
 A=(0=a_0<a_1<\cdots<a_s),\qquad
                  Y_A=\sum_{r=0}^s V(F^{a_r}X).
\]
The observed law is a mixture of at most \(m\) such schedule laws. The number of readings \(s+1\) is given. No individual reading or time stamp is supplied. The state-space scalar \(V\) is given as before. The finite schedule here has no reset at infinity.

**Block theorem.** For \(s\ge2\), the moments of orders
\[
                              2,\ldots,2m+p+1                    \tag{VS1}
\]
suffice to identify the primitive generator, its discount, the seed in observed units and the entire joint schedule law. For \(s=1\) use \(2,\ldots,2m+p\) as in RS. The alternatives among all passing clocks are exactly
\[
        \big(\lambda^j,F^j,\ \mathcal L((a_r/j)_{0\le r\le s})\big),
       \qquad j\mid\gcd\{a_r>0: a_r\text{ occurs with positive mass}\}.
                                                               \tag{VS2}
\]
The bound (VS1) is uniform in the number of readings. It is optimal in the worst case over these block sizes and source families, as proved in VS4. In particular for a single unknown schedule it is sharp already at **three readings**. It need not be sharp for each fixed \(m,s\). The assertion can be made simultaneously over all positive integers \(m,s\).

### The coincidence derivative

Normalize the maps and use \(W\) as in RS. Each rival schedule now consists of the identity followed by powers \(S^{a_r}\), with effective integer times \(j a_r\) if \(F^N S=F^{N+j}\). For a true schedule use \(F\) and effective times \(a_r\). Maps of different effective times have different degrees. Collect equal map lists and denote the resulting signed coefficients by \(c_A\), writing \(A\) also for a list of maps. Since the degrees increase strictly, an unordered set of those maps uniquely fixes its whole ordered list.

Divide the derivative of moment \(l+1\) by \(l+1\). At point \(x\) its density against an arbitrary response perturbation consists of a sum over schedules and over distinguished slots. For slot zero the summand is
\[
                       c_A\left(\sum_{B\in A} W(Bx)\right)^l .
\]
For a later slot with map \(P\) it is the normalized preimage average of the same expression with \(x\) replaced by \(z\), \(Pz=x\). These formulas follow from the common equal-preimage law. The means do not depend on the schedule, so the triangular reduction in affine units still applies.

On a false comparison choose the largest effective terminal time \(T\) among the nonzero collected coefficients and one terminal map \(B_*\) of that time with an active coefficient. At a generic \(x\) the value \(W(B_*x)\) is an independent evaluation variable occurring only in the slot-zero terms of schedules with that very terminal map. Indeed if a later slot \(P\) at effective time \(k>0\) were used and \(Bz=B_*Pz\), then the effective times would be at most \(T\) and exactly \(T+k\). Postcomposition by \(F^N\) as in RS excludes all but finitely many such points. Distinct map evaluations in the slot-zero terms are separated in the same way. Coincidences between points in different determinant lists are excluded by the local covering argument of RS.

### Why the cost is at most one extra moment

Among the active schedules terminating at \(B_*\), index each by its subset \(I\) of internal maps (excluding identity and terminal). These subsets are distinct. Choose a smallest subset \(J\) of internal maps for which
\[
                         \sum_{I\supset J} c_I\ne0 .
\]
It exists by inclusion and exclusion. Write \(a=|J|\), allowing \(a=0\). For every \(l\ge a+1\) the homogeneous polynomial in the distinguished variables of each derivative row has a nonzero coefficient at
\[
              W(B_* x)^{\,l-a}\prod_{B\in J}W(Bx).
                                                               \tag{VS3}
\]
It is the displayed nonzero sum times \(l!/(l-a)!\), with the coefficient of each distinct internal variable one within its schedule. Other homogeneous terms may be present, but those of different \(l\) have different degrees. The determinant over independent point rows is a nonzero polynomial by taking one monomial (VS3) per row, with the differing row degrees forcing the chosen permutation. At different lists one can isolate all evaluations belonging to the respective rows from the other lists. Thus the two-stage generic projection argument of RS applies to consecutive moment orders starting at \(a+2\).

The apparent loss of \(a\) moments is offset by the dimension already lost in the masses. For every proper subset \(J'\subsetneq J\) we have \(\sum_{I\supset J'}c_I=0\). Inclusion and exclusion shows that the net masses of the exact traces \(I\cap J=K\), for **every** \(K\subset J\), equal
\[
                    (-1)^{a-|K|}\sum_{I\supset J}c_I .
\]
In particular every trace occurs. The \(2^a-1\) vanishing equations for proper subsets are linearly independent in the raw signed weight variables. Indeed restrict to one contributing variable for each trace. The incidence matrix of subsets is triangular with diagonal one in an inclusion order, up to the unchanged signs of the two weight lists. Normalization of each of the two probability vectors removes at most two of these rank conditions. The loss in continuous parameter dimension is therefore at least \(c(a)=\max(0,2^a-3)\).

There are only countably many list choices and vanishing patterns. Work on compact pieces of the corresponding affine mass subspaces, requiring all inactive coefficients to vanish and the designated nonzero sum to stay away from zero. With \(m_1,m_2\le m\), the parameter dimension is at most \(p+m_1+m_2-2-c(a)\). Taking one more derivative row than this count requires moments up to order at most
\[
                          p+m_1+m_2+a-c(a).
\]
But \(a-c(a)\le1\) for every \(a\ge0\). With no internal slots \(a=0\) automatically. This proves (VS1) including its uniformity in the block size. The open-dense and Gaussian projection arguments are precisely those of RS with the nonzero determinant just established and the reduced weight domain. If all coefficients vanish, matching a terminal power gives the generator equality in VS2 by the cancellation argument in §VS1, and then every positive effective time and joint mass agrees. Conversely pointwise grouping of the discounted series gives the indicated blockings.


## VS4. Sharpness for a joint schedule

For each \(m\) the extra one in (VS1) is necessary for some fixed block of \(3^{1+\lceil\log_2 m\rceil}\) readings, in every source row of RS, with the same fixed-discount variants. The two compared laws have disjoint schedule supports of size \(m\) and the same underlying source. For every seed in a nonempty open set there is a permissible choice of parameters and positive weights giving equal moments through degree \(2m+p\). Thus the simultaneous generic claim cannot hold at this lower cutoff. In the nonlinear countable row the constructed open set can be taken in the uniform topology, giving positive probability under the stated full-support seed law.

### Homometric schedules

Put \(k=\lceil\log_2 m\rceil\), \(S_0=\{0,1,3\}\), \(S_1=\{0,2,3\}\) and take a large integer base \(B>6\). For \(\nu\in\{0,1\}^{k+1}\) form the set of reading times
\[
                  A_\nu=2\sum_{i=0}^k B^i S_{\nu_i},
                                                               \tag{VS4}
\]
where the sum is the ordinary sum of finite sets. The digit choices are unique, so there are \(3^{k+1}\) times, all even, including zero and the common largest time \(T=6\sum_{i=0}^k B^i\). All ordered difference multisets agree since each two choices \(S_0,S_1\) are reflections and the counts for the scaled summands convolve. Thus for **any stationary process** the first and second moments of the sum agree on all these schedules. Each schedule also has a private internal time
\[
                          v_\nu=2\sum_{i=0}^k(1+\nu_i)B^i ,
\]
present in none of the others, by uniqueness of the digits.

Select \(m\) distinct upper digit patterns \((\nu_1,\ldots,\nu_k)\). For each take both choices of the lowest digit type \(\nu_0\). Assign coefficient \(1/m\) to the schedules of type zero and \(-1/m\) to those of type one, denoting the resulting signed vector by \(c\). This is a comparison of two probability laws with strictly positive masses on their own supports.

### A full-rank matrix of informative moment columns

Use \(D x=q x\) on the \(d\)-torus with \(q\) arbitrarily large and \(\lambda=1/2\), or choose any fixed prescribed discount in \((0,1)\) and take \(q>1/\lambda\). Let \(R=2m+p-2\). If \(R=0\) homometry suffices. Otherwise use the \(R\) rows
\[
        M_{A,l}(u)=\frac1{l+2}\int Y_A(u)^{l+2}\,dx,
       \qquad Y_A(u)=\sum_{a\in A}u(D^a x),\qquad 1\le l\le R .
\]
Subtract the last of the \(2m\) columns from each of the first \(2m-1\), obtaining \(M(u)\). Let \(c'\) be the first \(2m-1\) entries of \(c\).

As in RL let \(Z_j\) be the centered first-coordinate base-\(q\) digits taking \(q>R+2\) distinct real values, each with probability \(1/q\). At the response \(u=Z_0\), all columns agree. The derivative of the entire matrix in smooth response directions is onto. Indeed the gradient at the first slot in schedule \(A_\nu\) is the polynomial \((\sum_{a\in A_\nu}Z_a)^{l+1}\), and the other slots give functions only of subsequent digits through depth strictly below \(T\) by inverse averaging. The mixed monomial \(Z_T^l Z_{v_\nu}\) in the first polynomial cannot occur in any other schedule or row. In particular use the private times of the first \(2m-1\) schedules to isolate every column difference. These are polynomial identities on a full product grid with degree below \(q\) in each variable, so none can be lost by reducing on the digit set. Smooth test directions approximate the finitely many digit polynomials in \(L^2\), giving a fixed invertible derivative minor.

### Keeping the moments equal but making the discount derivative nonzero

With single digits the discount derivative would also cancel by homometry. Replace the digit response by
\[
              u=Z_0+\delta Z_1+\eta Z_0 Z_1
\]
for sufficiently small nonzero \(\delta,\eta\). The full-rank derivative persists. The sampled \(U_a=u\circ D^a\) for even \(a\) are still independent and identically distributed because their digit pairs are disjoint. Thus \(M(u)=0\) remains exact. Put \(v=\mathbb E Z_0^2>0\).

For the seed \((I-\lambda U_D)u\) the discount derivative of the first informative row for a schedule is
\[
                \sum_{a\in A}\sum_{h>a}\lambda^{h-a-1}
                           \mathbb E\left[Y_A(u)^2 U_h\right].
\]
If \(h\) is even, only sampled \(h\)'s contribute, and their weighted count is fixed by the pairwise difference multiset. For odd \(h\), the two linear terms \(Z_h\) and \(\delta Z_{h+1}\) of \(U_h\) can contribute only when \(h-1\in A\) and \(h+1\in A\), respectively. Their separate contributions again depend only on pairwise differences, with the diagonal count included for \(h-1\). The product term contributes only when **both** neighbors are sampled. There the extra expectation is \(2\eta\delta v^2\), since the second digit of the earlier sample and the first digit of the later sample have pairings \(\delta v\) and \(v\). The only varying part is consequently
\[
               2\eta\delta v^2\!
                 \sum_{\substack{b,b+2\in A}}\,
                      \sum_{\substack{a\in A\\a\le b}}\lambda^{b-a}.
                                                               \tag{VS5}
\]
In each three-time lowest-digit block the first member \(b\) of its adjacent pair is the block origin in type zero and four beyond the origin in type one. The contributions of \(a\) within that same block are \(1\) and \(1+\lambda^4\). Terms from earlier blocks have total \(O_m(\lambda^{2B-6})\). Choose \(B\) sufficiently large at the beginning. The signed combination of (VS5) is nonzero, hence the full discount column is nonzero. If the discount is fixed, this step is unnecessary and the small two-digit perturbation is optional.

### Spatial directions, including the translations

Use \(P_0\) spatial directions as in RL §4, namely \(P_0=0\) for a fixed source and \(P_0=d+b\) for the affine and extra conjugacy families. Use the same coordinates \(\alpha_i\), distinct carrier integers \(n_i<q\), coefficient \(K\), translation fields \(e_i\), extra fields \(\zeta_j e_1\), and far amplitudes \(w_i=1,\zeta_j\) respectively as there. The \(\zeta_j\)'s are centered orthonormal digit functions. Choose \(q\) large enough for all these lists. The essential modification is to take
\[
                   v_i=V_i(U_T),\qquad
                   \mathbb E V_i(U_T)=0,\qquad L>2T+3
\]
for the high carrier amplitude in (RS7). A far-off final digit is used deliberately. With a current-digit amplitude only, the homometry would make this column vanish.

To spell out the calculation, for a smooth response \(u\) perturb by
\[
 h_N=N^{-1/2}\sum_i\Big[
   v_i(x)\sin(2\pi N n_i q^L x_{\alpha_i})+
     K w_i(x)\cos(2\pi N n_i x_{\alpha_i})\Big].
\]
Write \(\mathcal V_t(Z;x)=Z(D^t x)-qZ(D^{t-1}x)\) for \(t\ge1\). Expanding the derivative of \(\sum_A c_A M_{A,l}\) in the spatial parameter \(Z\), with seed \((I-\lambda U_D)(u+h_N)\), adds \(K\) times the column
\[
 -\pi(l+1)\sum_{i,A} n_i c_A
     \sum_{j,a\in A}\lambda^{j+L-a}
       \int Y_A(u)^l\,
          (v_i\circ D^j)(w_i\circ D^{j+L})
                 \mathcal V_{j+L}(Z;x)_{\alpha_i}\,dx
                   \ +\ o(1) .                                \tag{VS6}
\]
Here the negligible error is at fixed \(K\). Indeed an undifferentiated high sine in the sample at time \(j\) matches the differentiated low cosine of the sample at time \(a\) at the unique positive depth \(j+L-a\). Its average is \(-\pi n_i\) after the carrier normalization. The opposite ordering cannot match since \(L>T\), and equal-time self-products of a carrier and its derivative average to zero. All other mixed terms vanish by ordinary Fourier decay at fixed indices and a summable geometric majorant. Terms containing a differentiated carrier but no other perturbation are \(o(1)\) by the same integration by parts as (RS8), since every other time in the finite schedule is fixed. Terms with two undifferentiated perturbations and a differentiated one are \(O_K(N^{-1/2})\). This proves the displayed addition and its persistence for \(o(1)\) smooth corrections in a fixed finite span.

At the two-digit model the far factor averages to the same diagonal constants as in RL, \(1-q\) on translations and one for extra fields. Its digits are independent of all other factors by \(L>2T+3\). Every summand with \(j>0\) vanishes since \(U_{T+j}\) is independent of the measured digits and \(V_i\) is centered. For \(j=0\) the common scalar factor over the schedules is
\[
                 \lambda^L \sum_A c_A\sum_{a\in A}\lambda^{-a}\ne0.
\]
Indeed for each paired upper pattern the two lowest-digit polynomials differ by \(\lambda^{-2}-\lambda^{-4}\), and their common upper-digit factor is strictly positive. The resulting columns, up to nonzero multipliers, are
\[
             \big((l+1)\mathbb E[Y_A(u)^l V_i(U_T)]\big)_{l=1}^R .
\]
They can be prescribed arbitrarily. Conditional on \(U_T\) the polynomials of degrees \(1,\ldots,R\) have leading coefficient one. Their centered parts are independent since \(U_T\) takes at least \(R+1\) distinct values, as holds for small \(\delta,\eta\). This gives \(P_0\) independent directions complementary also to the discount column when present.

### Exact transverse comparison

Choose an \(R\)-by-\((2m-1)\) matrix \(M_*\) with kernel \(\mathbb R c'\) and image complementary to the \(p\) columns just obtained. Smooth the bounded digit fields and amplitudes, and use the derivative minor to realize \(M(u)=\epsilon M_*\) in a smooth bounded approximation with sufficiently small fixed \(\epsilon>0\). The finite-dimensional inverse-function justification is the one audited in VS1. Every entry of (VS6) for fixed data is continuous under these bounded \(L^2\) approximations by invariance, and the discount series has the same continuity by geometric domination. Thus the selected columns still complement the image. Choose \(K\) large after these approximations so the entire spatial derivative, including its original term, has the required complementarity. Take \(N\) large and correct the response \(u+h_N\) by \(o(1)\) in the fixed smooth span so the matrix is **exactly** \(\epsilon M_*\). The derivative minor is stable under the uniform perturbation and (VS6) applies after correction.

Use the resulting smooth response to define the seed by \(I-\lambda U_D\). The \(2m-2\) weight directions fill \(\operatorname{im}M_*\), since the two simplex normalizations are complementary to \(c'\) after removing the last coefficient. Together with the \(p\) remaining directions we have an invertible comparison derivative. The implicit function theorem gives the claimed open obstruction with both laws positive, including fixed-discount cases after deleting its column. The repeated universal second-moment identity is precisely where the extra lost degree comes from.


## VS5. Whole distributions recover arbitrary joint schedules, and sometimes their unbounded size

A schedule is a finite increasing list \(0=a_0<a_1<\cdots<a_s\). Its length is the number \(s+1\) of readings. No infinity gap is needed in the actual data. For compactness of comparisons allow infinity in any successive gap, meaning that a new independent state of law \(\mu\) is sampled there and the subsequent time increments start at that state. Call this a reset. An atom with no reset is called an ordinary schedule.

**Whole-block theorem.** Under the residual hypotheses of RU, the full distribution of the unlabelled sum and the exact scalar recover the entire independent law of an ordinary schedule whose size is bounded by some finite number. The bound need not be supplied and the size may itself be random. All joint laws of the gaps are allowed, with no finite-support or tail condition. If the observed scalar has one strict sign on the compact state space, there need not be **any bound on the number of readings**. The block is finite almost surely. In either case some schedule with a positive elapsed time must have positive probability to recover the generator. The primitive inverse and the divisor ambiguity (VS2) hold with the gcd over all active positive times. The countable nonlinear-source comparison has the analogous residual assertion for the comparison step, and the whole conclusion holds almost surely for the smooth ensemble described below.

The statement for fixed bounded size includes any compactified competing laws using resets. In the one-sign version this remains true for arbitrary almost surely finite competing sizes. More precisely the proof determines all coefficients on **ordinary map lists**, even in a comparison also involving reset laws. If the true law is ordinary these coefficients already account for probability one, leaving no mass for resets. No assertion of distinguishing all reset orders from one unlabelled sum is intended, since independent blocks may be permuted without changing the sum.

### Localization in size and in the scalar offset

Divide the sum by its common slope \(a\ne0\), so the scalar is \(U=W+\beta\) with \(\beta=c/a\). When comparing schedules of different sizes, retain \(\beta\) as one additional real parameter on compact intervals. For any fixed maximum size \(M\) and positive bound \(B\), the main claim needed is that no nonzero discrepancy at an ordinary map list can coexist with equality against all smooth tests supported in \((-B,B)\), provided the sum for the distinguished list stays in \([-B+1,B-1]\). The schedule weights of both sides through size \(M\) can be subprobabilities. We require only that the distinguished net coefficient have magnitude at least a fixed \(\eta>0\).

For bounded sizes take \(B\) large. For one-sign scalars and a distinguished list of any finite size choose \(B\) containing its whole sum range with this margin. Larger sizes than \(M>B/\min|U|\) cannot contribute to these tests. The result then follows by countable intersection over integers \(M,B\), compact offset pieces, lists and positive rational thresholds. There is no assertion about unbounded sizes when the scalar changes sign. A single preliminary reading at time zero, without any later sample, carries no information about a competing generator beyond the sampling law.

### The isolated-point observation

In a fixed comparison write \(X_0,\ldots,X_{r-1}\), \(r\le M\), for the states of a candidate block. Between resets this is a deterministic trajectory with the given positive successive gaps, and different blocks use independent initial states. Let \(P_0=I,P_1,\ldots,P_{r_*-1}\) be the fixed distinguished ordinary map list, sorted by degree. The scalar test compares the candidate sum with the distinguished sum starting at a sampled state. In the derivative at slot \(j\) on the diagonal of the array, that state is **\(X_j\)**. The comparison is
\[
                   \sum_{i<r} U(X_i)-\sum_{b<r_*} U(P_b X_j).
                                                               \tag{VS7}
\]
Off the diagonal use an independent state in place of \(X_j\). Except for the intended forward match \(j=0\) of the identical ordinary map list, the signed evaluation functional of \(W\) in (VS7) has a point with nonzero unit coefficient separated from every other point by \(\delta\), with failure probability \(O_M(\delta^\kappa)\) for some \(\kappa>0\). Constants are uniform in the candidate schedules and the finite threshold comparisons of RU. It is not necessary that all other points be mutually separated.

* For \(j>0\) take \(X_0\). Other candidate points are separated from it by the ordinary return bound or the independent-state bound. Before a reset the target points are positive compositions \(P_b A_j X_0\), where \(A_j\) is the candidate power at the \(j\)-th reading. Their near coincidences use the composition estimate in (RA2). After a reset they are independent of \(X_0\).
* At \(j=0\), if a reset occurs, take the first state after that reset. It is independent of the distinguished states and of the preceding block, and separated from subsequent states by the same bounds. For an ordinary false list pick a map in the symmetric difference of the two lists. The comparisons of a fixed distinguished power with candidate powers use (RA2), and near coincidences between two distinct candidate powers reduce to an ordinary return by invariance. Comparisons involving the identity use (RA1) and its candidate version. If two powers have the same effective degree but differ, their lifts give the uniform separation used in RS. A common map list is sorted uniquely by degree.
* Off diagonal take \(X_0\), which is independent of the entire distinguished sample. The same bounds apply. In every case the selected point has marginal \(\mu\). In a sequence of independent draws it can also be separated from every location of preceding draws, with the same bound times a fixed factor by the ball upper estimate.

The last property is enough for the smoothing proof. For \(t\) good rows interpolate their selected points against the other locations **of their row and of preceding rows** by products of ambient linear factors on a smooth embedding. The resulting matrix is lower triangular with unit diagonal up to signs. Alternatively require each selected point separated also from all later rows. To keep the high-moment estimate with the latter convention one would need an extra combinatorial argument. We use the triangular version. With at most \(2M\) locations per row, the degree is at most \(2Mt-1\) and coefficient size at most \(C\delta^{-(2Mt-1)}\). The off-diagonal entries of the triangular matrix may have that same size. Back substitution therefore gives a right inverse of norm at most \(C_t\delta^{-t(2Mt-1)}\), by the finite nilpotent geometric series. Repeated or coincident nondesignated points cause no problem. This is the only change needed in the polynomial part of the smoothing exponent.

### Uniform density proof

Here are the parameter and probability details. Work first in the compact normalized RU pieces, writing \(P\) for the total ordinary parameter count including the offset. For now the maps in the comparisons are fixed after normalization. Take a large integer \(t\) with \(3t/4>P+5\), and \(L>t(2Mt-1)+1\). Use the embedding monomials through degree \(L\) as response directions transported at a net of mesh \(\delta^L\) in the ordinary parameters. The coefficients of each net list are independent in a box of side \(c\delta^{LP}\), for small \(c\) keeping the total perturbation inside the given neighborhood. At any parameter the nearest list differs from the desired response directions by \(O(\delta^L)\) in uniform norm, so the right inverse above survives. For \(\epsilon=n^{-a}\), take \(\delta=\epsilon^{1/(4L(P+1))}\). With \(k\) independent state draws, the chance of fewer than \(t\) good rows as in VS7 is at most \(C_k\delta^{\kappa(k-t+1)}\), by conditioning on the earlier draws and taking a union over the failed indices. Take \(k\) fixed large enough to make this \(O(\epsilon^{P+5})\). For \(t\) successful rows the conditional small-value probability is at most
\[
             C(\epsilon\delta^{-L(P+1)})^t=C\epsilon^{3t/4}
\]
by a nonsingular minor of the finite list. This computation uses only the derivative of the scalar functional, so the offset in (VS7) can be arbitrary in its box.

Exactly as in RU §9.1 this bounds the \(k\)-th moment of each coincidence probability. A parameter net of mesh a small multiple of \(\epsilon\) and Markov's inequality give a baseline at which the coincidence probabilities of the **sampled states alone** are at most \(n^{-14}\) after increasing \(a\), uniformly for polynomially many comparisons of order \(O(n)\). For the count of retained lists used below \(O_M(\sqrt n)\) suffices. The small fixed constants enlarging the test windows can all be included before applying this estimate.

Choose \(n\) normalized partition bumps and a distinguished representative in each as in RA §8.3. The center of test \(i\) is now \(\sum_b U(P_b x_i)\). Use a smooth derivative equal to one near this center and zero away from a window of width \(O(\epsilon)\), subject to the support clarification below. In the derivative matrix of the expected test each slot contributes one factor \(b_j(X_l)\). On the diagonal its representative may be replaced by \(X_l\) within \(o(\epsilon)\) in the target sum by the small bump diameter, since the distinguished list is fixed. Off the diagonal use an independent redraw. Averaging the partition indices now gives exactly (VS7) and its off-diagonal version. The desired match contributes one and all other slot terms are \(\le n^{-4}\) for a successful choice of the array by the same union bound. The number of slots per comparison is at most \(M\). The derivative for every signed coefficient vector of norm at most two having distinguished coefficient at least \(\eta\) in magnitude is within \(O_M(n^{-3})\) of that coefficient times the identity in maximum row-sum norm.

**Compactly supported test clarification.** A nonnegative derivative of nonzero integral cannot be the derivative of a compactly supported test. To impose support inside \((-B,B)\), start with the preceding bump derivative in the central interval and subtract its integral times one fixed smooth bump of integral one supported in the outer margin, for instance \((B-1/2,B-1/4)\). The correction has sup norm \(O(\epsilon)\) and derivatives \(O(\epsilon)\) at each fixed order there. Every normalized direction has integral one on every sampled marginal, so this changes each derivative entry by at most \(O_M(\epsilon)\), harmless for \(a>5\). The primitive is now compactly supported. A small loss of margin, say replacing one by \(3/4\), may be allowed throughout the perturbation using continuity of the distinguished sum in the ordinary parameters and the sensor. For fixed \(B\) and threshold, work locally over compact parameter pieces where the initial distinguished sums stay within the slightly relaxed margin. Nearby parameters outside them cannot newly meet the original full-margin condition. This suffices for the same openness argument at the end.

Transfer the arrays to the original seed variables over polynomially small parameter neighborhoods and use polynomially many arrays as in RU §9.2. The needed bounds remain polynomial since every normalized perturbation has polynomial sup and derivative norms, the target list is fixed and each block has at most \(M\) slots. On the product of cubes of radius \(n^{-B_0}\) for large fixed \(B_0\), each relevant block therefore has the inverse lower Lipschitz estimate (RA4), uniformly with the other perturbations fixed.


### Several long gaps and the entropy of the law space

Replace each successive gap larger than \(H\) by a reset. For any function of the sampled states with uniformly bounded Hölder norm in each argument, this changes its expectation by \(O_M(\theta^H)\), \(0<\theta<1\), uniformly over all schedules and probabilities. To see it, replace one gap of length \(h\) at a time. Condition on the state immediately following that gap and on the future it generates. The previous state is uniform over the \(h\)-preimages. Conditional on that previous state, the earlier states in its block are obtained by the corresponding successive uniform inverse choices. If the previous state moves a distance \(u\), pair the inverse choices by path lifting. At each earlier slot the displacement is at most \(Cu\) uniformly in its total backward depth by the exponential inverse bounds. Earlier independent blocks need no change. The conditional average over the past is thus a uniformly Hölder function of the previous state, with the future arguments held fixed. The ordinary inverse-average mixing estimate makes the replacement at cost \(O(\theta^h)\). This works for the candidate powers as well, and adding at most \(M-1\) such replacements proves the claim. In particular the estimate holds for the scalar tests above. It also proves continuity of each distribution at the reset compactification, by uniform approximation of continuous tests.

Take \(M\ge2\) and
\[
                 H=\left\lfloor n^{1/(2(M-1))}\right\rfloor .
\]
The number of retained schedules including resets on both sides is bounded by \(2\sum_{j=0}^{M-1}(H+1)^j=O_M(\sqrt n)\). The designated ordinary coefficient is unchanged for sufficiently large \(n\). A retained signed-vector net of mesh \(\theta^H\) has cardinality
\[
                        (C_M n\theta^{-H})^{O_M(\sqrt n)} .
\]
The additional ordinary parameter net at the same scale has \(\exp(O(H))\) members. At each net point a near zero confines the corresponding \(n\) perturbation coordinates to sup diameter \(O_\eta(\theta^H)\) by the common diagonal derivative. The excluded fraction of their cube is at most
\[
                       (C_\eta n^{B_0}\theta^H)^n .
\]
Conditional integration in the selected cube and the union bound therefore give a vanishing excluded fraction. The negative logarithmic term of order \(nH\) dominates both \(n\log n\) and \(\sqrt n(H+\log n)\). This is why arbitrarily many **joint** gap coefficients require a smaller truncation exponent but no new tail hypothesis.

For the fixed maximum size the compactified schedules form a finite union of compact products. Ordinary lists are isolated points, and at a fixed terminal degree only finitely many ordinary lists can coincide with a designated list. Thus the threshold condition on the ordinary net coefficient is closed. Both spaces of subprobability measures are weakly compact. Testing against all continuous functions compactly supported in the fixed open interval gives a closed equality condition. Continuity in the seed and parameters, followed by compact projection, gives openness of the exclusion of coincidences with the full margin. The density and countable intersections just proved give the whole-block theorem. If all ordinary coefficients vanish, equality of one positive terminal power gives (VS2) and the complete schedule law exactly as in VS3.

### Nonlinear random law and stability

For the countable nonlinear setting one can make a common smooth full-support law as in RG. Include, for each source, the monomial and composed monomial pairs at **all finite degrees** with rapidly summable positive weights, using equal weights within each pair. Keep the independent dyadic bump pairs of RG and the independent original perturbation of E. Choose the factors by diagonal summability of the expected norms of all fixed derivative orders. For each fixed size cap and compact piece only the finitely many monomials of the required degree in VS5 are needed. At each discount their Gaussian coefficient rotation gives the exact response directions with a common positive lower bound on the finitely many standard deviations there. The sufficient-power baseline estimate of VS5 then follows by the conditional Gaussian density bound in place of the box argument. The additional unknown offset costs one ordinary net dimension, included in \(P\). Use the same dyadic deletion and conditional rotation of the bump pairs as RG. The loss \(O(n\log^2 n)\) is still negligible relative to \(nH\) for each fixed \(M\), and the excluded probabilities are summable on the dyadic sequence. Conditioning first on the added smooth directions leaves the scalar inverse E intact. Thus this **enlarged** smooth ensemble gives the simultaneous almost-sure conclusion. The argument does not assume that the original analytic-only perturbation includes all these pairs.

For a supplied fixed generator the map from ordinary laws of bounded size to sum distributions has a continuous inverse on its image in the weak topology. Indeed any competing sequence has a subsequential limit in the compactified law space, and equality to an ordinary law forces every ordinary atom to agree, leaving no reset mass. The same statement holds for arbitrary sizes under the one-sign assumption, since tightness of the sums forces tightness of sizes by \(|Y|\ge(\min|V|)\,(\text{size})\).

For affine and smoothly transported affine generators the primitive closure statement of RC extends to these schedules as well, with \(g\) the gcd of all positive times occurring in the support. Here are the additional checks for this assertion. As in §11 of sums.md, fix a terminal degree and a designated ordinary list, including its counterpart in the collected coefficient only if their maps agree. There are just finitely many possibilities at that degree and size. Exhaust the remaining unequal comparisons at that degree by requiring a positive uniform distance between at least one pair of corresponding maps, selecting one such pair per comparison. Away from equal degree the same estimates as in §11 apply, by the uniform branch contraction for long powers and the finite analytic sublevel estimate for the remaining ones. For the case \(j>0\) of (VS7) use the return test for a positive composition \(P_b A_j\), with the distinguished factor fixed in depth. These are exactly the short-coincidence tests needed above.

For the derivative arrays replace gaps above \(C\log n\) by resets at cost \(O(n^{-5})\), using the several-gap mixing estimate with the polynomial Hölder bounds on the bumps and on the test derivatives. Longer schedules in the small-value net still use \(H=\lfloor n^{1/(2(M-1))}\rfloor\). Each baseline test has at most \(2M\) cumulative map powers. Independent blocks restart those powers at zero. Their moving central translations can be netted jointly as in sums.md §11 at a cost \(O(\epsilon^{-2Md/\alpha})\) on a piece with Hölder exponent \(\alpha\). The target powers have fixed depth and bounded Lipschitz constants. This additional fixed power is absorbed by increasing \(t,L,k,a\) in that order. Short schedules have cumulative depths \(O_M(\log n)\), so polynomially many neighborhoods suffice to transport the arrays. In the last parameter net cumulative depths are \(O_M(H)\), so the additional net cost is still \(\exp(O_M(H))\). These checks prove the same separation of ordinary lists on the generator closure. For the one-sign case the argument is again local in the size cutoff. The exact limit set is consequently
\[
           \{S\in\overline{\mathcal K}:S^g=F^g\}\times\{\pi\}.
\]
Indeed equal degrees force equality of the times within each matched schedule. Canceling common right factors gives the gcd condition without commutation, and the converse follows by approximating each root by passing maps. Tightness of sizes handles the unbounded one-sign case as before.


## VS6. Absolute differences at arbitrary gaps

The two-reading whole-law assertions RA, RU and the stable version in §11 of [sums.md](sums.md) remain true when the observed real distribution is that of
\[
                          |V(X)-V(F^H X)|.
\]
Use the same residual quantifiers and the countable nonlinear-source ensemble of RG. The conclusion and the generator-closure obstruction are unchanged. Here the scalar offset disappears without an extra parameter.

A direct way to see the modification is to work with the signed difference \(W(x)-W(y)\) and **even** smooth real tests on that difference. At a selected bump representative let the target signed value be \(d_i=W(x_i)-W(A_*x_i)\). Require \(|d_i|>4\epsilon\). Choose the derivative of the even test as an odd pair of bumps, one equal to one near \(d_i\) and the other equal to minus one near \(-d_i\), with support radii \(2\epsilon\). The derivative matrix now uses \(b_j(X)-b_j(Y_A)\) times this odd derivative. The desired diagonal contribution is still one. It is sufficient to control both possible signs of every other scalar coincidence, together with the new near-zero exclusion.

For a forward diagonal comparison the two signed expressions, apart from an overall sign, are
\[
           W(A_*x)-W(Ax),\qquad
                 2W(x)-W(Ax)-W(A_*x).
\]
The first requires \(A\ne A_*\). For the second one can use the point \(x\) with coefficient two, separated from both other points by the return estimates. For a backward diagonal comparison the expressions are
\[
           W(x)-W(A_*Ax),\qquad
                 W(x)+W(A_*Ax)-2W(Ax).
\]
For the second take \(x\) isolated by the ordinary and composed return estimates. The first is exactly the composed return. For off-diagonal comparisons use the independent-pair argument of VS5, and for \(|d_i|\) the single return bound. Each expression has an isolated location with coefficient of absolute value at least one. The independent atom satisfies the same estimates. Averaging the random bump choice and using the slightly enlarged tolerance gives a successful array avoiding small \(|d_i|\) together with all the previous derivative bounds.

For the RU smoothing the triangular selected-row interpolation of VS5 applies unchanged. To retain exactly the **degree-twelve** polynomial directions of RG for the nonlinear one-parameter ensemble, one may instead use \(t=3\) pairwise disjoint good configurations. In the forward reflected expression with coefficient two at \(x\), also require separation of \(Ax,A_*x\) by (RA2) unless they are the identical map, in which case merge their coefficients. For the backward reflected expression separate \(Ax\) from \(A_*Ax\) by invariance and the fixed distinguished return estimate. The off-diagonal and zero cases have the ordinary within-pair estimates. Thus in this specific setting all distinct locations of the selected good draws are separated, and at most twelve locations occur. The degree-eleven interpolation of §9.1 fits the original RG list. All other estimates use only boundedness, the first derivative bound and the polynomial second derivative bound of the tests. On the generator closure the longer argument may use arbitrary fixed polynomial degree as in VS5. This proves the assertion, without imposing any auxiliary sign marking on the measured absolute values.
