# RN. A one-step rank threshold and a floor-free jump constraint

**Audit.** [NI and NI3](nil_incidence.md), [NQ](nil_quotient.md) and [NC](nil_collapse.md) pass under their stated hypotheses. In particular a single fixed positive time suffices for the NI test at growth degree \(d+1\), with no bound on the sizes of positive transition probabilities. The test distinguishes regular placement over a graph from realization in a specified quasi-isometry class. The rank is the rank of the visible frequency subgroup. No statement for general single-time spectra is inferred from this argument.

Sections 1 and 2 sharpen the one-step threshold and give a necessary jump growth estimate even with no probability floor or locally uniform jump assumption. The later sections audit the geometric and operator steps, using [CTF](../equivalence_20261227b/compact_time_flat.md) as the earlier one-step input.

## 1. An arithmetic threshold between the universal and generic cases

Use the reduced frequency coordinates \(\Gamma\simeq\mathbb Z^d\) of NQ. Write the energy form including the fixed positive time as \(Q(p)=D(p,p)\). Define the integer
\[
         a=\min_{0\ne v\in\Gamma}
             \dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}
                         \{D(v,e_1),\ldots,D(v,e_d)\}.              \tag{RN1}
\]
Thus \(1\le a\le d\). The scaling of the energy and the choice of lattice basis have no effect. Equivalently \(d-a\) is the largest rational dimension of a rational subspace in the \(D\)-orthogonal complement of a single nonzero lattice vector.

**Theorem RN1.** In the single-time regime of NQ it is enough that
\[
                V_Y(R)=o(R^{d+2a+1})
                   \quad\text{along some sequence tending to infinity}.       \tag{RN2}
\]
This uses the arithmetic input of [KP](../dimensions_20261227/kernel_planes.md). In particular absence of any two nonzero orthogonal lattice vectors gives the full threshold \(3d+1\), without needing rational independence of all entries of the quadratic form. At visible rank four the thresholds supplied by \(a=1,2,3,4\) are \(7,9,11,13\) respectively. A cometric proportional to a rational matrix has \(a=1\) and the separate elementary argument of KP suffices.

**Proof.** Put
\[
         z(p)=(2D(p,e_i))_{i=1}^d,\qquad Z(p)=(-Q(p),z(p)).
\]
We claim every affine plane of rational direction and dimension at most \(a\) in \(\mathbb R^{d+1}\) contains at most two distinct \(Z(p)\). Let \(W\) be its direction and \(U\) the projection of \(W\) to the last \(d\) coordinates. If \(p\ne q\) are represented, \(z(p-q)\in U\). The least dimension of a rational real subspace containing this vector is the rational rank of its entries, at least \(a\). Indeed the rational linear relations on its entries have codimension that rank. Since \(U\) is rational with dimension at most \(a\), it has dimension exactly \(a\) and is this least space. The projection \(W\to U\) is an isomorphism. Therefore for some \(u\in\mathbb Q^d\) the affine plane has an equation
\[
                          -Q(p)+2D(p,u)=c .
\]
For every distinct pair of represented points,
\[
                   D(p-q,p+q-2u)=0 .
\]
As \(p+q-2u\) is rational, it belongs to \(U^\perp\) in the ordinary coordinate inner product by minimality of \(U\). Three distinct represented points \(p,q,r\) would give \(q-r\in U^\perp\) by subtracting two such statements. But \(z(q-r)\in U\), contradicting \(2Q(q-r)>0\). This proves the claim.

The plane criterion KP identifies the maximum independent Laurent-variable count \(m\) of CTF with the smallest dimension of a uniform finite-direction rational affine cover of the lifted row supports. Consequently unbounded cardinalities force \(m\ge a+1\). The weaker branch of (CTF2) then gives a lower bound of \(cR^{d+2a+1}\) for the supremal support ball cardinality at every sufficiently large radius. A regular location map of jump bound \(J\ge1\) and point multiplicity \(M\) gives the upper bound \(M V_Y(JR)\). Use \(R=\lfloor R_i/J\rfloor\) for the sequence in (RN2) to obtain a contradiction. Uniform Fourier overlap suffices for every remaining step of NI and NQ. \(\square\)

For explicit intermediate values take a block diagonal form in rational coordinate blocks of sizes at least \(a\), one of size \(a\), and entries on and above each block diagonal jointly rationally independent inside that block. Here the blocks refer to the coordinate splitting over \(\mathbb Q\), not to rational matrix entries. Any nonzero lattice vector on one block has no nonzero rational orthogonal vector within that block, since such orthogonality would give a nontrivial rational relation on its entries. Its cometric row therefore has full rank inside that block. A vector supported on a block of least size attains the minimum. In fact **every** \(a\) is possible in fixed dimension \(d\). Choose a symmetric positive definite form with exactly the entries \(D(e_1,e_j)=0\) prescribed for \(j>a\), and all remaining upper triangular entries rationally independent. To construct one, avoid countably many hyperplanes in the positive open cone of that linear subspace. If nonzero rational vectors \(v,w\) satisfy \(D(v,w)=0\), their supports must be disjoint by the diagonal coefficients, and all pairs across those supports must be prescribed zero positions by the off-diagonal coefficients. For each fixed nonzero \(v\) the space of such \(w\), including zero, has dimension at most \(d-a\), with equality for \(v=e_1\). Thus (RN1) equals \(a\). The threshold is a sufficient condition for sparsity and no matching failure at equality is claimed.

## 2. Late jumps without a reference floor

Use an all-order comparison for a flat torus or flat quotient of visible rank \(d\ge1\), as in NQ. The same atomic masses, site representatives and unital band identification work for an unbounded set \(\mathcal T\) of times, with all positive mixed wait words. Assume the sites lie over a bounded-degree graph \(Y\) with multiplicity at most \(M\), and each individual step has finite jump cap \(J(t)\) there. Neither a uniform jump bound nor any transition floor is assumed. For a Euclidean placement use the same convention with separated sites and Euclidean displacement.

**Theorem RN2.** For every fixed site \(o\) and all sufficiently large \(t\in\mathcal T\),
\[
       \#\{x:\operatorname{dist}(x,o)\le 2J(t)\}\ \ge\ c t^{d/3},  \tag{RN3}
\]
where the distance is measured between the locations. Consequently if the graph has uniform volume upper bound \(C(1+R)^s\), then \(J(t)\gtrsim t^{d/(3s)}\). For separated placements in \(\mathbb R^n\), \(J(t)\gtrsim t^{d/(3n)}\). These assertions also hold under a common upper bound \(e^{-\lambda_* t}\) on the spectrum off the unit, with any \(\lambda_*>0\), in place of the complete upper cutoff. They require exact comparison at a single reference step for the spectral vectors used below, while the other times need only preserve the stationary law and satisfy the upper spectral and distance bounds.

**Proof.** First, a general observation sharpened from [DL](../dcet2/review_dimension.md) applies to stationary sets. Write \(\beta=e^{-\lambda_*t}\). If \(E\) is the set of sites farther than \(2J(t)\) from \(o\) with \(\pi(E)>0\), apply (DL1) to the mean-zero function
\[
                         v=\mathbf1_o/\pi_o-\mathbf1_E/\pi(E).
\]
The propagated summands have disjoint supports and each integrates to one. Thus the squared norm is at least two, and \(\langle v,P_t v\rangle\ge0\) by entrywise nonnegativity and the absent cross terms. Hence
\[
                 2\le \beta (1/\pi_o+1/\pi(E)).
\]
For \(\beta\le\pi_o\) we obtain \(\pi(E)\le\beta\), also valid when \(E\) is empty.

Now choose any one fixed reference step of the comparison. Use the chamber and root transfer in NQ, Sections 3–4, before taking absolute values. This part of that argument needs only a finite spectral expansion of each smooth word from the unit and boundedness of the observed representatives. In particular no uniform Fourier support bound on the atomic rows is involved. It gives unit vectors
\[
         e_u=\Pi\chi_{q(u)}/\|\Pi\chi_{q(u)}\|,
                                 \qquad u\in\mathbb N_0^d,
\]
where \(\Pi\) projects onto the reached space, all denominators equal the same \(c_*>0\), and the \(q(u)\) are distinct. Let \(U\) denote the attained reached isometry into the atomic probability space. Each \(Ue_u\) for \(|u|_1\le k\) has an exact word representation from the constant with
\[
                              \|Ue_u\|_\infty\le e^{C(1+k)^3}.   \tag{RN4}
\]
Indeed the fixed root word has a finite sup norm cost. Along a path of \(|u|_1\) positive coordinate increments each string has a bounded number of elementary steps. Each uses a bounded number of stochastic powers and a bounded letter with total absolute coefficient sum at most \(e^{C'(1+|u|_1)^2}\) by (NQ1) and its interpolation bounds. Stochastic powers are sup norm contractions. The logarithmic costs sum to \(O((1+k)^3)\). For individual characters the same bound follows directly by iterating the one-phase formula (NI3) in probability coordinates.

These vectors need not be orthogonal on the proper reached subspace. They nevertheless satisfy the uniform Bessel bound \(c_*^{-2}\) since they are normalized projections of distinct orthogonal characters. Therefore on a finite set of sites \(S\),
\[
         \sum_{|u|_1\le k}\|\mathbf1_S Ue_u\|_2^2
                                         \le c_*^{-2}|S| .
\]
Take \(S=E^c\) above and \(k=\lfloor c_1 t^{1/3}\rfloor\) with \(c_1>0\) sufficiently small. By (RN4) and \(\pi(E)\le e^{-\lambda_* t}\), each summand exceeds \(1/2\) for all large \(t\). This proves (RN3) since \(\#\{u:|u|_1\le k\}=\binom{k+d}{d}\). Graph volume or packing gives the rest. \(\square\)

The reference-floor argument [HA5](audit_hb.md) can give a stronger linear bound for a full lattice model with nearest neighbors. Here even a highly nonuniform stationary law with arbitrarily small positive edge weights must obey (RN3). In particular an unbounded common list with a single uniform jump bound is impossible at positive visible rank.


## 3. Verifying the single-step and quotient implications

In (NI3) and its adjoint, the multiplier for a signed character is complexified from its two real components. The reversed operator uses the conjugate character. In counting coordinates the symmetric \(P\) sends \(r_p\) to \(b_p r_p\) and \(P M_{g_j}P\) sends \(r_p\) to \(b_p b_{p+e_j}r_{p+e_j}\), with the adjoint giving the converse map. Conjugating by the phases of the two vectors and taking entrywise real parts preserves both equations for their absolute values. Entrywise nonnegativity gives domination by \(\|g_j\|_\infty P^2\) before division by the two heat factors. The inverse factors are bounded by the quadratic exponential in (NI2).

The regular placement bound gives uniformly bounded balls of each fixed radius on the support. For infinitely many times under a common jump bound, or a list of rank above the growth exponent, the row energy count is therefore uniformly bounded by exponential interpolation. Distinguishing the frequencies inside these energies takes one further step. For actual phase letters the tuple \(Q(p),Q(p+e_i)\) is injective and all its entries lie in finite lists from adjoining rows. For one Fourier sum in NQ, [Q2](../dimensions_20261227/duality_max_quotients.md) first puts each occupied frequency within bounded distance of one with all required differences separated. The positive-power Vandermonde test works at that new point without restricting the other coefficients. Subtracting the energy of that point from the energies of its translates by \(s\in S\) determines the point because \(S\) spans. There are only finitely many points within bounded lattice distance of the resulting list.

For a single time the Fourier cardinality conclusion instead uses CTF2. Unbounded support sizes force unboundedly many values of some exponential coordinate, since the joint tuple is injective. Its positive powers give arbitrary finite Vandermonde independence. For \(m=1\) the all-\(X\) branch of CTF2 costs at least \(R^{d+2}\). For \(m\ge2\) even the other branch costs \(R^{d+3}\). This proves the first single-time regime without arithmetic input. For the stronger regime, KP is a statement purely about sets of lattice frequencies, even though its original application was to individual observed phases. Its use of [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) is valid with arbitrary nonzero coefficients in the relations. The ambient group has finite rank because integer linear forms in the finitely many quadratic entries give the exponents. In particular the extra power is valid for real positive definite forms. Section 1 gives a finer version. The observation-dependent input retained here is CTF2 itself, including its prior orbit-filter and module arguments. The implication and hypotheses of that earlier theorem were checked here. Its localization lemmas remain separate dependencies.

The large chamber in NQ is chosen after fixing the finitely many strings for the vectors in each chamber. This controls both endpoint interpolation estimates, including the reverse step from the same translated frequencies. The possible coefficient \(c_s\) has fixed positive modulus and its complex argument is removed before normalizing the transfer. Projection to the reached smooth subspace commutes with both the heat and the chosen real multiplier. For \(A_{q,p}\) in NQ this gives
\[
          A_{q,p}\eta_p=c_s\eta_q,\qquad
                    A_{q,p}^*\eta_q=\overline c_s\eta_p .
\]
Taking the inner product shows equality of the two norms. The polynomial at the left end of the corresponding atomic expression has zero constant term. This kills every discrepancy of a multiplication after which a positive heat is applied, exactly as needed by [F](../dcet2/lead_frame.md). The same fact at the other end handles the adjoint. Thus both identities persist in the ambient atomic space, even if its zero channels are large.

For the root transfer, the words used to select \(e_*\) belong to the **whole** observed alphabet. All have finite Fourier supports on the unit. An energy slice is finite dimensional, so projecting a dense span there gives algebraic spanning. Multiplying by a polynomial in the heat with zero constant term selects the slice on each individual finite-support word. This legitimizes the fixed linear combination \(W\) in NQ. The constant coefficient of \(W^*e_*\) is one by adjunction, and its support is again finite. The extra polynomial \(J\) on the right can therefore select exactly the constant when the adjoint acts. Without this last operation the two-sided condition in NI1 would not follow from \(W1=e_*\) alone.

## 4. Exact realization and its support

For the two types of profile in NI one has the two-way actions on the positive unit vectors even when the \(R\)'s have both signs. In the second family
\[
        V_w a_{w'}=\sum_{u}w_u w'_u\sigma_h
\]
whenever both profiles are of the second type. The first family uses two orthogonal isometries in the same way. The plateau of pure heads separates the nontrivial parts of the rotations. The first \(L\) buffer ensures that whenever \(W_j\) was replaced by \(B_*\) its input profile has \(a_i=\alpha\). Thus all nonzero triples have the requisite identity, with no commutativity assumption on the individual \(R\)-matrices.

A path composing transfers within a unit cube uses at most \(d\) terms. The profile Gram therefore uses at most \(2dD\) steps of \(B\) in an absolute bound. Choosing \(N\) before the heat-tail threshold and using \(B^N\ge b^{N-k}B^k\) for \(k\le N\) gives (NI5). Because \(1+\max|u|_\infty\le 2+h_i/T\), one can absorb the quadratic exponential into a strictly smaller Gaussian by choosing \(T\) large. The constant left over is independent of \(H\). Thus the spectral bound in (NI7) is uniform after the final choice of \(H\), also in operator norm by entrywise domination. There are finitely many active functions per slot. Signed high channels do not create new positive transitions off the support of \(B_*\), and on that support the positive smooth kernel margin controls them. The conditional covariance adjustment of S uses the reciprocal profile overlap only for nonzero triples. In triples with another observed index this correction is one. The closures of the channel spaces therefore give exact mixed words and the prescribed closed cutoff, including repeated cutoffs on a spectral level.

The sampling correction in NI works uniformly over the varying frequency lists. Include a single representative from each sign pair in the list of real sine and cosine functions. For the chosen centered empirical covariance \(G\) and mean \(v\), the adjusted weighted mean is \(v-GG^{-1}v=0\). Entrywise second-moment concentration follows from the finite common bound on list size and the sup bound on the functions. Thus the common sample count can be chosen sufficiently large for all lists. There is no need to choose one sample simultaneously for all lists. In NQ, reduction to the visible frequency subgroup preserves Haar integrals and the affine group action because the original affine action preserves that subgroup. The orbit-invariant reduction keeps every prescribed low function and cannot add another low direction. Its kernel is the finite group average of the reduced heat. The polytope labels from [D, Section 7.1](../dimensions_20261227/duality_max.md) give bounded multiplicities, bounded changes on nonzero triples and the required quadratic energy lower bound. This verifies the uniform conditional-law and positivity arguments for nonfree quotients as well.

The distinction in NI3 between a regular map and a coarsely onto regular map is essential. If the map has a fixed covering radius, adding leaves and then a bounded number of copies per fiber yields an exact fixed-size blow-up of the target. The isometric splitting \(J\) has nonnegative entries and \(J^*J=I\), and for \(D\ge1\)
\[
       (JBJ^*)^D=JB^DJ^*,\quad
                |JRJ^*|\le J|R|J^* .
\]
A lazy Metropolis motion on all desired short pairs with the split masses has a positive holding bound and is positive semidefinite. Mixing it with the old root operator preserves the latter's gap and the required domination. At this stage there is no lower bound on off-diagonal probabilities, nor a need for one. The construction gives exactly all pairs in a finite blow-up of a power, so for a transitive graph its resulting support is transitive. This does not identify the transition probabilities under the transitive group.

For the floor-preserving refinement start with a genuine quasi-isometry onto the prescribed coarse class, as follows from item 1 of NI3. The uniform transition floor bounds ratios of neighboring masses by reversibility, also when different edges use different steps. The lazified Metropolis motion on the union support has a gap by Dirichlet comparison to a single step with upper gap. Images a bounded distance apart have old preimages a bounded distance apart by the lower quasi-isometry inequality. This preserves uniform mass comparability after splitting and fiber aggregation. The compressed transfer matrices preserve both equations because \(J_u s_u=\sigma'_u\) and likewise in the reverse direction. The norm bounds on \(R\) descend by compression. Uniform positivity in a fixed bounded power of the aggregated root matrix on every required pair gives the new (NI2). Finally routing the resulting finite jumps on the unpowered target preserves the gap by bounded path length, bounded local congestion and the comparable masses. A merely coarsely onto regular map in item 2 by itself need not have bounded preimage diameters, so the same floor claim should not be inferred from item 2 alone.


## 5. The long-component exclusion NC

The argument in NC uses the full Lipschitz quotient property for labels and only a regular location map to the group. It does not need a simultaneous coupling probability. Here are the steps checked in detail.

* At centers deep inside the tested ball, lift a \(2T\)-separated list of labels out to a small fixed fraction of \(r\). There are at least \(c_T r^d\) choices. Diameter at least \(R_i\) ensures a path reaches distance \(\lfloor r/3\rfloor\) from the chosen lift, since its own distance to some member must be at least half the diameter. The lifted paths are disjoint by their label neighborhoods. Thus the two-sided bound (NC1) follows, upper by bounded fibers into the nilpotent growth ball. If the path uses fixed larger jumps the lower constant changes by that jump factor. If access to a long component costs bounded distance, enlarge the label tolerance by this cost times the label Lipschitz bound. These changes are uniform in the scaling sequence.
* At scales \(s_i\to\infty\), \(s_i/R_i\to0\), all finite-radius tests see (NC1). Disjoint packing gives uniform precompactness on fixed balls. Normalized counts pass to a measure with both Ahlfors bounds. The group limit is the graded Carnot group by [Breuillard and Le Donne, Theorem 2.2](https://arxiv.org/pdf/1204.1613#page=5). Lifting a finite list of \(r\)-separated points in one image ball back to the graphs and using disjoint balls of radius \(s_i r/3\) proves (NC2). Under repeated limits one may always use a strictly smaller source separation than the minimum of the tested finite list and a strictly larger target radius than the maximum tested distance. For point fibers the target radius can be arbitrarily small. Thus the last use of this estimate involves no equality-at-the-boundary issue.
* The confined paths give compact connected subsets of a single limiting fiber. A path in the graphs may have arbitrary total length, but truncation at its first large excursion confines it to a compact ball and its mesh tends to zero. This suffices for connectedness. The Hausdorff-content estimate on each compact ball integrates the number of covering balls whose label image meets a given point, times their diameters. At equal volume degree \(Q=d+1\) the integral is bounded. Fatou's lemma applies to the measurable majorant obtained by testing label distance to the centers. Almost every fiber thus has locally finite one-dimensional measure. The nontrivial continua in them admit Lipschitz parametrizations by [Alberti and Ottolini, Theorem 4.4](https://arxiv.org/pdf/1705.09941#page=16).
* The group map cannot be constant on such a continuum by (NC2), so some horizontal coordinate must vary. If all were constant, in exponential coordinates the remaining layer differences along a Lipschitz path would successively be \(j\)-Hölder in weight \(j\ge2\), hence constant. A varying horizontal coordinate has a set of nonzero derivatives of positive parameter measure and a positive-length image of those points. The forward and backward estimates at a differentiability point give actual intervals in the fiber with the metric bound in (NC3), by continuity. The sets with fixed bounds in that formula are compact, by extracting each required witness separately. Fubini gives one such set whose joint label and coordinate image has positive \(Q\)-dimensional measure.
* At a density point of that set, the lower Ahlfors bound makes the rescaled good points dense on each compact limit ball. Thus the last coordinate can be adjusted within the new fiber at every point. Its variation while changing the label is bounded by Lipschitz continuity, proving that the combined map is a Lipschitz quotient onto \(\mathbb R^Q\). Covering by small balls and integrating over the \(Q\)-dimensional target now proves that almost all fibers of this map inside a fixed compact ball are finite. On the interior smaller ball take a positive-measure set of target points with their fibers in the larger ball uniformly separated. The unique preimages inside a fixed small piece give a bi-Lipschitz section on a positive-measure subset. Indeed lifts starting at the selected preimage remain in the larger ball and, for sufficiently small target diameter, the separation bound forces equality with the selected endpoint.
* At a Euclidean density point of differentiability of the extended horizontal projection of the section, the derivative has a nonzero kernel since the horizontal rank is below \(Q\). Rescaling the group component yields a Lipschitz map on all of \(\mathbb R^Q\), because subsets of density one converge locally to the whole domain. Its point fibers are finite by (NC2) and the lower bound on distances of section points. Its horizontal projection is the derivative and is constant on a line, so the whole image of the line is a point by the higher-layer argument. This is the required contradiction.

This verifies NC, including its use with arbitrary signs in the transport test. The nonzero margins guarantee a local lift to every neighboring label. Positive stationary transition kernels on that lift graph are a separate issue and are not required here.

## 6. Interpretation

At growth degree \(d+1\) the one-step question for a given flat visible band, the simultaneous compact-interval question on all flat quotient bands of visible rank through \(d\), and the corresponding signed transport criterion are equivalent with the indicated support conventions. The statements concern existence over the same graph or within the same coarse class. They do not impose a common extension of the actual one-step isometry, exact conservation of the old edge set, or a uniform jump bound over all positive times.

The nilpotent critical case is still subject to the branching restrictions. The obstruction NC by itself does not exclude incidence graphs in which some components are very long over a small label patch while others are short within every large ball. The one-step transfer and the new rank threshold preserve this distinction.
