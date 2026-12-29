# UA. Audit of resolved growth and a closed hierarchy for the exact minimum

**Verdict.** The [positive resolution theorem UB](unbounded.md), [scalar criterion US](unbounded_signed.md) and [higher jet test UV](unbounded_symbol.md) pass with their stated time and rank assumptions. In particular overlapping windows cause no extra valence loss after the low spectral deletion, and the signed criterion is exact for finiteness in the freely chosen high-rank question. Its growth infimum alone can leave an integer ambiguous. Below I give an additional exact test **at every candidate integer**, including the endpoint. It uses only one reference heat time and a countable union of closed finite-matrix hierarchies. No uniform spectrum or multiplicity assumption on the smooth source enters. It works as well at finite maximum observation order, starting at four.

## 1. Necessity and orthogonal dilation in UB

The loop length \(h\) and specification reuse bound \(J\) must both be uniform. Each actual comparison row has at most \(K\) energies, and every projection and observed multiplication sends it to a row span within radius \(K\). Hence the number of distinct nonvanishing specifications on a single row is bounded by
\[
    K\sum_{l=0}^h\big((b+1)K V((2h+1)K)\big)^l .
\]
Multiply by \(J\) to bound the number of windows acting nontrivially. This argument allows a different coefficient list at each window, even when its size is unbounded. The range of \(G_\alpha\) is finite dimensional since it lies in one energy space. The same finite set of selected row inputs spans it under either \(G_\alpha\) or \(G_\alpha^{1/2}\) by invertibility of the square root on the range. For any \(\beta,p\) the rank of \(G_\beta M_pG_\alpha\) is bounded by the number of nonzero images in this chosen list. Summing by list member and letter proves (UB4), and multiplying by the reciprocal detection constant gives a uniform bound on the valence when (UB2) holds. Without detection the sum of ranks per source rank remains necessary.

The lifted product on these inputs uses a single terminal square root, as in (UB5). All the intermediate copies of a given square root meet in adjacent pairs, producing \(G_\gamma\). Thus the row-span argument never needs a propagation bound on an individual square root. In counting the final images, sum at most \(C_0\) output indices per row of the source ball. This proves (UB6). The diagonal slot at the unit maps the constant to a nonzero scalar times itself. For each final slot the replacement of its terminal square root by \(G_\beta\) preserves dimension. Distinct ranges of the same color are orthogonal since the identity is included among the edges. Consequently a single color already gives at least \(D_o(k)/\Delta\) common independent vectors at every center for each fixed \(k\). The deficit proof of [S4](../dcet2/lead_spectral.md) uses the count at each scale alone and does not require nesting of the chosen common subspaces. For the reverse rooted count, synthesis following a summed arrow is exactly \(M_p\) following synthesis, by the strong resolution identity. The weighted identity arrows give \(L\) on finite energy sums. This proves the dimension lower assertions without interpreting the projection \(QQ^*\) as the identity on the enlarged space.

Bounded valence gives the same coloring within every energy. Each color costs at most the physical energy dimension, even when the ranges overlap across colors. This proves (UB8). A physical input in \(E_\alpha\) after one letter is a sum of at most \(\Delta\) window components. Interpolating its energy projections incurs degree at most \(\Delta-1\) at this first step, and at most a fixed power of \(\Delta\) during any one specified loop of bounded length. At the end of each window restriction the input to the next such calculation is once again in a single range. Thus differential length only grows linearly with the path length. For a lifted product of positive length the conversion from (UB9) is right composition by the fixed \(G_\alpha^{1/2}|_{E_\alpha}\) and left composition by \(G_\beta^{-1/2}\) on the corresponding final range. For each color one may do the latter simultaneously on the orthogonal sum of the finitely many relevant final ranges. Their inverse norms are irrelevant for a dimension estimate. This verifies the transfer of [V](lead_valence.md) to the **operator** bound (UB10). If an energy has several windows of very bad condition number, the count is still unchanged.

## 2. Cross terms and low-coordinate deletion

On the enlarged space the physical image reduces the scalar energy operator and the symmetric matrices \(Q M_p Q^*\). The remaining subspace is killed by these matrices. The correct constant channel for the realization is the actual identity. The extra \(QQ^*\) arrow is useful for locality and counting only. Discard redundant components at energies below \(R\), leaving the physical subspace entirely intact. For finite spectral inputs in the surviving space use the sign representation of UB. Its covariance is the identity: the signs are orthonormal, independent of the physical variable and centered. In a triple with an observed \(f_p\), the two-sign term is \(\delta_{ij}\int f_p=0\), and one-sign terms vanish by centering. Hence the resulting compression is precisely \(Q M_p Q^*\). In particular if \(\phi_i\) is an original low eigenfunction, then
\[
   \widehat M_p Q\phi_i=Q(f_p\phi_i),\qquad
   \langle \widehat M_p Q\phi_i,w\rangle
                       = \int f_p\phi_i\,\widetilde w.
\]
The low-to-high residual is the actual physical tail. Applying a letter to a sign coordinate need not agree pointwise with the zero operator. Neither the conditional moment construction nor propagation on the physical image require that stronger assertion.

For [HB](hom_blocks.md) the first high layer may include images of the old low slots split by the old high targets. Even if some of those targets have extremely high energy, the sum of **image dimensions** is bounded by the number of letters times the degree times the old low prefix dimension. Enlarging to those image spaces is safe. Enlarging to all of their containing blocks would require a new estimate. This distinction preserves (HB5). All the subsequent profiles and directed relations use only the high slots. On the head the exact Gram and triple calculations just checked supply the data for the truncation and covariance restoration of [D, Section 3](../equivalence_20261227b/degree.md). Thus the signed routing and the common stochastic realization do not require polynomial suprema of the chosen raw head functions. The polynomial spectral sup bound in UB is for normalized vectors of a **single** energy and follows from the smooth part plus Cauchy–Schwarz on the signs. The positive kernel comparison always uses the physical low prefix, uniformly on the compact working interval. If the kernel is positive only at its lower endpoint, the positive lift in [HA2](audit_hb.md) can be used instead of the final squaring of HB.

For bounded ranks the graph before deleting the low slots satisfies the [AM](../dcet2/audit_multiplicity.md) estimate, with the actual identity supplied on each slot if needed. Adding these identity arrows does not enlarge any path span since each can be omitted. Every component contains a unit slot: its span reduces the scalar energy and \(QQ^*\), and some coordinate has nonzero synthesis. Its intersection with the physical image must then be nonzero. A component missing the unit would give a reducing subspace orthogonal to the cyclic unit on that image. All unit slots are also joined by identity-projection arrows, so one connected graph suffices.

In [S](../dcet2/lead_spectral.md) use the old core and old distances including all old low vertices. Compressing the low region can increase low degrees, but all high targets of its new rows have old distance one at most. Their profile is identical to the low one, making the triple correction exactly zero. The small sign-covariance perturbation only uses the original bounded degree at high-high edges. The active count and averaging constants grow at most polynomially in the old core count, and all tail majorants remain summable after this loss. Cubature on any finite active list requires only finitely many sign variables. Its output channels use the matrix coefficients of the compressed letter, including both low-high orientations, as verified above. The redundant directions above the deletion level cannot add eigenvalues to the cutoff. This checks the two constructions in UB, including the uniformity for a fixed interval and the simultaneous use of the same \(U\) for mixed words.


## 3. The signed scalar criterion

In [US](unbounded_signed.md), let \(J\) be analysis in the proposed frame. A finite-support family \(\xi\) gives a vector in \(\ell^1\) of unordered edges and loops by the expression on the right of (US2). The left-hand sum before taking absolute value defines a linear functional on this image because the inequality makes it vanish on the kernel. A real Hahn–Banach extension has bounded edge coefficients. Bounded valence gives a bounded symmetric operator \(S\) by the Schur bound. Using just one nonzero \(\xi_x\) verifies the row identities with their asserted orientation, since the vector representing the row of \(JT A_p\) is \(A_p T v_x\). Diagonal marks alone suffice: the finite splitting of actual marks has isometry \(V\), and
\[
            (VSV^*) D'_p VJ=VS(V^*D'_p V)J=VS D_pJ .
\]
Edges between all copies of adjacent vertices and inside fibers retain the exponent and the exponential unit-coordinate bound.

The replication in US uses an isometric tensoring by the constant function. For each slot the associated partition is by the height of the slot. The compression to cell indicators fixes both the constant-copy images of \(J\) and \(D_p J\). Thus it gives exactly \(S'I=IS\), \(S'D'_p IJ=I J T A_p\). Its nonzero entries require cell overlap at a pair of boundedly adjacent types. The two estimates for [PA](../dcet2/placement_anchored.md) follow by comparing dyadic cells along a length-\(R\) path starting at height at least \(4R\), and by counting types up to height \(2R\) over a spatial cube. At those large heights all cells of the path sit inside one common dyadic ancestor of comparable side. The high type has initial displacement at most a fixed multiple of its height, so at heights in \([R,2R]\) only boundedly many cells per type can meet that spatial test. The rooted pair can be returned to its singleton by bounded displacement. These are precisely the needed bounds, without an occupancy condition on arbitrarily many small scales over a large spatial box.

The new unit mass at an address \(y\) is comparable to \(\mu(y)\). The lower estimate comes from the root type and the upper from multiplying \(O(h^n)\) by \(\exp(\varepsilon n C_1h-2c(h-1))\) and the uniform occupancy bound. Rotations inside each address can therefore give a strictly positive unit vector with bounded ratios on any fixed displacement. They preserve finite row energy support, up to the fixed occupancy factor. The marks now become symmetric block matrices. This is admissible in [F](../dcet2/lead_frame.md), which allows noncommuting signed marks before the conditional third-moment step.

For the new signed \(\widetilde S\), the interpolation identity [DI1](../equivalence_20261227b/degree_times_interval.md) stays valid by replacing \(P\) with \(\widetilde S\) in the algebra and using \(|\widetilde S|\) in the entrywise bounds. The latter matrix is bounded by finite displacement, bounded occupancy and the operator norm bound on \(\widetilde S\). All interpolation nodes are reached eigenvalues in \((0,1]\). In particular
\[
          (\widetilde S Z_f\widetilde S)\widetilde D_p Q
                                  =Q T^2 f(T)A_p
\]
uses a factor \(\widetilde S\) on the right before any interpolation. The unit selector \(C_*\) maps the indicated two sets of columns into the unit line. Hence inserting \(B^N\) between two copies keeps both unit parts exactly, while making the norm on the global complement arbitrarily small. The gap construction for \(B\) is valid: the displayed one-dimensional Cauchy–Schwarz sum in US, integrated with geometric weights, has ratio \(a^{1-\vartheta}<1\) in its final tail. Product passage and comparison of variance with the new comparable mass law preserve the gap. The remaining term \(C_{f_l}\) has norm tending to zero since every required derivative of \(x^{l-2}\chi(x)\) carries exponential decay on the support of \(\chi\). Thus \(S_*\) meets the signed gap and row conditions in precisely the claimed dimension, with a fixed finite bound on every support size. The unit-lift and cross-term calculations justify the free-time sufficiency and the infimum statements in US.

The rooted estimate in US Section 5 with a general volume profile should retain its stated rescaling of radii. Here is a direct justification that avoids any doubling assumption. In a connected infinite graph the intrinsic ball of radius \(s_{i+1}/4\) about the center of a level-\((i+1)\) cube contains two vertices farther than \(4s_i\) apart if \(s_{i+1}\ge32s_i\). Take one vertex at the center, the other along a shortest path continuing to distance \(5s_i\). Every child cube has diameter at most \(4s_i\), so every parent has at least two children. Therefore \(A_i-A_{i+1}\ge A_i/2\). Set \(s_i=C'32^i\), choosing the starting scale sufficiently large for the propagation enlargements. The original **untelescoped** deficit bound directly gives
\[
                \sum_i\frac{D_0(32^i)}{V(2C'32^i)}<\infty .
\]
Group the dyadic levels into successive sets of five, using monotonicity and increasing the denominator radius constant by 32 to bound each term by a neighboring term of this series. This proves US Section 5 with its fixed rescaling, in full generality. The graph is necessarily infinite in this all-order application because the powers of a nonconstant smooth letter are linearly independent. For a power volume bound the rescaling is absorbed in its prefactor.


## 4. An exact closed hierarchy at the unresolved integer

The next recognition result is independent of bounded multiplicities. It uses positive-gap data at **one** arbitrary reference time \(s>0\) with all positive integer waits. A change of the time unit need not be scheduled as an extra measurement. Only the already available integer waits enter the test.

Fix a nonconstant complete finite Laplace band on a closed connected manifold, and a maximum order \(N\ge4\) or \(N=\infty\). Require all its positive-gap words through that order. For finite \(N\) let \(j=\lfloor N/2\rfloor\) and for infinity allow arbitrary finite \(j\). Fix a candidate Euclidean dimension \(n\) and arbitrary positive separation with a free finite jump bound.

**Theorem UAC.** The following are equivalent.

1. A common comparison exists through the specified order in dimension \(n\) for some finite list of rational rank exceeding \(n\).
2. A common comparison exists in that dimension for some infinite set of times with a uniform jump bound.
3. At a **single** time \(ms\), for some positive integer \(m\), one reversible stochastic step on a separated set in dimension \(n\) with bounded jumps, bounded labels and strictly positive masses reproduces the given scalar words with gap lengths in positive multiples of \(ms\). Its quadratic-form supremum on the centered subspace is strictly less than one. At every site the row matrix defined below has rank at most one fixed finite \(K\).
4. The closed polynomial tests of Section 5 pass at every finite level for a single fixed tuple of positive integer parameters.

In 3 no spectral cutoff test on the comparison is needed, no gap estimate relative to \(\Lambda\) is imposed and there is no unknown individual eigenvalue in the matrix rank condition. The step can even be required positive semidefinite without affecting existence. In 1–2 the full closed cutoffs are required as usual. Consequently the least freely attainable high-rank dimension is given exactly by this hierarchy, even when [US](unbounded_signed.md) leaves the choice between two consecutive integers. All predicates use the original word values at the reference time. Relative to the space of smooth records of the declared kind, the predicate for each candidate is \(F_\sigma\) in the coordinatewise topology. This last statement differs from the arbitrary prescribed-time endpoint problem of [R2](../dcet2/recognition.md).

Here is the row test. Use counting coordinates, \(u_x=\sqrt{\pi_x}\), a symmetric step \(P\), and real diagonal letter matrices \(D_i\) with \(D_0=I\). The column of a half word is
\[
 w=P^{l_a}D_{i_a}\cdots P^{l_1}D_{i_1}u,\qquad
     1\le a\le j,\quad l_h\ge1.
\]
Include the empty column \(u\). For finite \(N\) every such column has length at most \(\lfloor N/2\rfloor\) in letters. At each site \(x\) form the matrix
\[
           \left(e_x^\top P^l w\right)_{\ 0\le l\le K,\ w\ {\rm half\ word}} .
                                                                    \tag{UA1}
\]
Test all minors of size \(K+1\) for zero. No bound on the entries of a null vector for this matrix is required.

**Proof through condition 3.** By [F](../dcet2/lead_frame.md), either 1 or 2 gives a common late ray with positive semidefinite steps and full cutoffs. Take a nondegenerate compact subinterval of the ray containing an integer multiple \(ms\) of the chosen reference time, with \(m\) sufficiently large. The evaluation rows on the Gram space have uniformly bounded energy counts by interpolation of the infinitely many times on that compact subinterval and the uniform jump bound there. The single step at \(ms\) has centered gap by the complete cutoff. It therefore satisfies (UA1).

Conversely for 3 the inner products of any two half columns are fixed by words through \(2j\), reversing the left half and joining across a nonempty middle gap. The same holds for \(N=\infty\) on every finite sublist. These identities give a unital isometry \(J:W_j\to\ell^2\) of the smooth Gram space onto the closed span of the displayed columns. The notation \(W_j\) means the closed increasing union for all orders. The smooth side at time \(ms\) has exactly the same \(W_j\) as at time \(s\) by injective spectral calculus, independently of \(m\). The shift of \(l_a\) gives \(PJ=JT\) with \(T=e^{-msL}|_{W_j}\). Prepending a letter and a step to a shorter half gives the second identity of (F2) on \(W_{j-1}\), and if \(N\) is odd a central insertion gives the full compression. These conclusions do not need the label vectors \(D_i u\) to equal \(J f_i\). In fact (F2) explicitly allows this freedom. The empty half uses \(Pu=u\) by stationarity.

At each site the row relation from (UA1) is equivalent to a nonzero polynomial \(p_x\) of degree at most \(K\) with \(p_x(T)J^*e_x=0\), by density of the smooth half words. The positive heat multipliers distinguish all reached energies, so at most \(K\) such energies are occupied. Conversely that support bound implies the row relation. Finally \((|P|+\sum_i|D_i|)u\le(1+bM)u\) for \(b\) centered letters bounded by \(M\), since \(P\) is entrywise nonnegative. All the hypotheses of F hold with \(S=P\), its centered gap and the given placement. This gives 1 and 2 with their actual full cutoffs, at possibly later times. No implication back to full comparison at the test time \(ms\) is asserted. This proves the equivalence through 3.


## 5. Explicit finite matrices for UAC

Rescale a finished placement to unit separation, with integer jump cap \(J_0\ge1\). The other integer parameters are \(m,K,M\ge1\) and \(g\ge2\), with centered spectral upper bound \(\theta=1-1/g\). Write
\[
  D_k=\left\lceil (1+2kJ_0)^n\right\rceil,\qquad \tau=(1+\theta)/2 .
\]
Choose a fixed integer \(k_0\) with \(D_{k_0}\tau^{2k_0}\le1/2\), put \(\alpha=1/(2D_{k_0})\) and \(h_k=\min(1,\tau^{2k}/\alpha)\). Enumerate the scalar words and half words at the indicated variable time \(ms\) in two fixed lists indexed by integer waits and letters. The level \(R\) test uses the first \(R\) of each and \(D_R\) slots. A scalar record at \(ms\) is just a coordinate at \(s\) with each wait multiplied by \(m\).

Take unknown nonnegative amplitudes \(u_i\) in decreasing order, \(\|u\|\le1,\ u_1^2\ge\alpha\), with
\[
             \sum_{i\le D_k}u_i^2\ge1-h_k
                              \qquad(0\le k\le R).
\]
Use diagonal labels bounded by \(M\), with the unit label one, and a symmetric nonnegative-entry contraction \(P\) with
\[
                     Pu\le u,\qquad
              P\preceq \theta I+(1-\theta)uu^\top .              \tag{UA2}
\]
The first inequality is entrywise. Use \(P\succeq0\) as an additional condition if desired. Impose the finite placement conditions (R2.4) with separation one and jump cap \(J_0\), including the compact diagonal bound for the Gram matrix of positions. For each selected scalar word with \(a\) letters and \(l\) total individual steps of size \(ms\), require agreement within \((l+1)M^a h_R\) in absolute value. This includes words with just one letter. These tests do not require the compressed finite matrices to satisfy a complete cutoff.

For each site index \(i\le D_R\), every selected half word \(w\), and \(0\le j'\le K\), form the polynomial entry
\[
               B_{i,j',w}=u_i e_i^\top P^{j'}w .
\]
Here \(w\) is computed from the variable \(P,u\) and the diagonal labels in the finite array. Test every order-\(K+1\) minor at each fixed \(i\), using the \(K+1\) rows \(j'\) and any \(K+1\) selected columns. Put \(A_w=M^{a_w}\) and \(t_w=K+l_w+1\) for the letter and step counts of a column. The permitted absolute determinant error is
\[
                 (K+1)!\ h_R
                   \left(\prod_{w\ {\rm chosen}} A_w\right)
                   \left(\sum_{w\ {\rm chosen}} t_w\right).       \tag{UA3}
\]
If too few columns are selected there are no determinant inequalities at that level. The multiplication by \(u_i\) in \(B_{i,j',w}\) is essential for this particular uniform truncation estimate.

To prove necessity, compress the model of 3 to its largest \(D_R\) masses and pad by zeros if necessary. The tail estimate of R2 only uses the upper gap on centered vectors and the fixed packing bound, giving exactly the above amplitudes. Inequality (UA2) passes to a principal compression. A scalar word is a stationary path expectation. Omitting paths leaving the retained set has cost bounded by \((l+1)M^a h_R\) by the union bound and stationarity. The weighted half entries are the corresponding path expectations with the additional indicator of the endpoint \(i\). Each exact or truncated entry has absolute value at most \(A_w\) and their difference at most \(t_w A_w h_R\). The true weighted determinant vanishes by (UA1). Telescoping each product in the Leibniz formula proves (UA3).

Conversely choose feasible arrays independently at every level, padding by zero. Diagonal extraction on amplitudes, labels and matrix entries gives entrywise limits. The tails ensure norm convergence of amplitudes, with limiting norm one. On the support of positive limiting amplitudes, matrix entries converge strongly on each fixed basis vector. Indeed symmetry and \(Pu\le u\) give \(0\le P_{ji}\le u_j/u_i\) for a fixed occupied \(i\) in each sufficiently large array. This controls the squared column tail uniformly, and slots of zero limiting mass are uncoupled. Contractions then imply convergence of all fixed finite words acting on the amplitude vectors, including products with the bounded diagonal labels. Thus the limiting matrix satisfies \(Pu\le u\) and (UA2), and the scalar equalities hold. In particular the word with two unit letters and one step gives \(\langle u,Pu\rangle=1\). By contraction and \(\|u\|=1\) this gives \(Pu=u\). Conjugation by the positive amplitudes on occupied slots yields a reversible stochastic step with the desired gap. Every fixed determinant bound shrinks to zero. Since \(u_i>0\) on occupied slots, the unweighted minors of (UA1) vanish there. The upper gap implies connected support. Every finite subgraph test passes eventually on its positive edge pattern, so rooted compactness gives one placement as in [R2](../dcet2/recognition.md). This proves 3.

For fixed integer parameters, level feasibility is closed in the finitely many supplied record coordinates by compactness of the variables and continuity. All constraints are finite real polynomial inequalities. Requiring every level is an intersection of closed sets. The union over all parameter tuples is countable, proving the \(F_\sigma\) assertion. This exact criterion can always be applied to decide the outstanding integer in the **mathematical** sense of an infinite hierarchy. It does not claim a finite stopping algorithm. In contrast to the full endpoint test at prescribed times, its free choice of sufficiently late comparison lists is used in both directions.


## 6. Higher jets, signed diagonal terms and two-step patterns

In [UV](unbounded_symbol.md) a fixed multiplier \(u\in\mathcal A\) is a finite expression in differential words. The window expansions bound the number of distinct output energies on the *whole* individual range \(E_\alpha\), independently of its dimension. On that space the identity
\[
          (\operatorname{ad}_L)^j(M_u)v=(L-\lambda_\alpha)^j(uv)
\]
gives the asserted scalar polynomial annihilator. The degree-\(j\) symbol uses the \(j\)-th geodesic jet with factor \((-2)^j\) in the stated real symbol convention. Leaving the roots unspecified in the lower coefficients causes no change in the number of coefficient generators. They vary only as scalars multiplying a fixed finite list. A homogeneous minor nonzero at the prescribed point is nonzero over the germ field before specialization. Thus the generic homogeneous quotient count is bounded **above** by the pointwise count, in the direction required. The commutative leading ideal needs only finitely many homogeneous generators for its monomial ideal. Their lifted equations suffice for reduction by left differentiation, even if further compatible equations would make the actual derivative span smaller.

With positive integral lexicographic weights as chosen there, a replacement in which \(l\) differentiations reach a coefficient lowers derivative weight by at least \(1+l\). The cost is \(O(1+l)\) by iterated commutators with coefficient multiplication. Total filtration cost is therefore linear in starting degree. In dimension-zero cone the standard monomial set is finite, and vanishing of those derivatives forces infinite-order vanishing. Strong unique continuation gives a dimension bound independent of the chosen window. A finite certificate at one point can equivalently use surjectivity of the matrix of homogeneous multiples in one sufficiently high degree. This proves the sharp \(d+1\) assertion of UV. The null-direction condition is sufficient. It is not deduced merely from a gradient immersion.

I also checked two nearby extensions. In [UT](unbounded_dual.md), use \(A=WW^*, S=W^*W, W^*BW=I\). The compression of the two mixed terms in (UT4) is \(p(S)\) because \(p(A)W=Wp(S)\). Completing the square leaves \(q(A)\) with \(q(0)=0\), crucial even when \(WW^*\) has a large kernel. The remaining pair correction is positive by the norm bound on each off-diagonal block. Its row cost is controlled by counting actual identity-arrow products through \(2N+1\), so the polynomial count absorbs the exponential approximation error. Cutting each expanded loop into its bounded number of contributing old loops, with zero-length factors retained, witnesses the required bounded reuse. For a squared row, the named outer slot occurs in the expanded product. For a diagonal pair correction where its partner does not occur in the term, there are only uniformly boundedly many partners by the same fixed-length count. No invariance of \(W\)'s range under \(B\) is needed.

In [UP](unbounded_patterns.md), the commutation assumption on support projections and positive first-step matrices ensures that each joint zero-one summand reduces every such matrix. The output-energy test on \(v\) therefore detects the union of the supports of its nonzero joint components by positivity, without cancellations. After bounding the joint ranks, the sum of summands whose patterns are contained in \(T\) has dimension at most \(m2^{|T|}\). Inside that invariant sum each support projection is a polynomial of bounded degree in the associated positive operator, obtained by interpolation on its finite spectrum. This resolves the active pattern of a projected row without uniform lower bounds on nonzero eigenvalues. Repeating this at the first-step target proves the bounded-length interpolation used in the two-step overlap argument. In the geometric case the finite jet system first bounds the ranks using only the original letters and the first-step energies on each pattern. This order avoids assuming the desired two-step bound in advance.

## 7. A uniform consequence in the time variable

For all the orders allowed in UAC, if \(n_*\) is the free high-rank minimum of that order, then for a **fixed** finite list \(\mathcal T\) of rank \(r\), writing \(n_N(a\mathcal T)\) for the minimum on the dilated list, there is \(a_0<\infty\) such that
\[
           \min(r,n_N(a\mathcal T))=\min(r,n_*)\qquad(a\ge a_0).
\]
Indeed any violation below the right side would give a feasible candidate in UAC by the necessity implication. If \(n_*<r\), the single comparison on the late ray constructed by F gives the matching upper bound once all the times are late enough. If \(n_*\ge r\), truncation alone gives the upper bound. This restates the free-choice consequence of F with the branch-free closed test for \(n_*\). The large parameter changes only the observation times. The microscopic spacing never changes.
