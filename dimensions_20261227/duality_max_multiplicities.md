# The strict one-step obstruction on every compact normal homogeneous space

27 December 2026. This strengthens the lower half of [Theorem MH](duality_max_homogeneous.md) by removing the multiplicity-free assumption. The new ingredient is a path that first adds positive highest weights and then retraces its steps. Its action on each multiplicity space is positive definite, even though no individual transition between representations has to be injective.

## 1. Result

Let \(G\) be a compact connected Lie group, \(H\) any closed subgroup, \(X=G/H\) with a normal homogeneous Riemannian metric and normalized volume. Fix one positive heat step \(K=e^{-\tau\Delta}\) and a complete finite nonconstant observed band. As in MH let \(J\) stabilize the evaluation at the identity coset on this band and put \(Y=G/J,\ d=\dim Y\).

**Theorem NH.** The following statements hold without any bound on the multiplicities of the irreducible representations in \(L^2(X)\).

* The observed family is the complete separating family on \(Y\), with measured unit-step half-word Gram ranks of two-sided order \((1+k)^d\).
* A countable reversible realization with positive masses and bounded probes agreeing on all strictly positive-gap words, on a support graph with uniform ball upper bound \(C(1+R)^d L(1+R)\) for finite nondecreasing \(L\ge1\), requires
\[
                              \sum_{j\ge0}\frac1{L(2^j)}<\infty .    \tag{1}
\]
In particular on a positively separated Euclidean set with bounded jumps one must have **\(n\ge d+1\)**. The lower proof uses no simultaneous products at a site or multiple prescribed heat times. If the actual band separates \(X\), then \(d=\dim X\).

The same lower bound works for a nonconstant finite \(G\)-stable space of arguments containing the unit, without the conclusion about spectral completeness of that space. The upper assertion of MH is retained when its hypotheses hold. Here we make no general upper claim for unbounded multiplicities.

## 2. What persists in the presence of multiplicities

Use the harmonic analysis inputs in Section 2 of MH. The evaluation orbit and quotient argument there do not require multiplicity one. After reduction to \(Y\), write
\[
            L^2(Y;\mathbb C)=\widehat\bigoplus_{\lambda\in\Lambda}
                   \mathcal H_\lambda,\qquad
            \mathcal H_\lambda\simeq V_\lambda\otimes M_\lambda .
\]
Here \(V_\lambda\) denotes a fixed irreducible representation of highest weight \(\lambda\), \(M_\lambda\) its multiplicity space, and \(\mathcal H_\lambda\) is the **entire isotypic subspace**. It has finite dimension by Peter–Weyl, with no uniform bound assumed. Write \(\Pi_\lambda\) for its projection. Every invariant operator preserves the blocks, and can act by a matrix on \(M_\lambda\). Heat still acts by a scalar on each whole block because the metric is normal. With \(\Gamma=\operatorname{span}_{\mathbb Z}\Lambda\), \(E=\operatorname{span}_{\mathbb R}\Gamma\), the projected half sum \(\rho\) and the positive time-scaled form \(Q\) of MH, the scalar is
\[
                    b_\lambda=e^{Q(\rho)-Q(\lambda+\rho)}.         \tag{2}
\]
The finite displacement bound for observed multiplication follows from tensor types just as in MH, independently of the multiplicities. The set \(\Lambda\) is additive by multiplying nonzero highest vectors, which are analytic functions and have nonzero product on this connected space.

Let \(F_m\) be the span of ordinary products of at most \(m\) observed functions and the unit. It is finite-dimensional and \(G\)-stable. Its intersection with a block could now be a proper invariant subspace. However it decomposes as the direct sum of these intersections by compact representation theory, so \(K F_m=F_m\) by (2). Thus \(F_m\) is still exactly the span of the propagated half words of unit-step length at most \(m\). Their measured Gram rank is comparable to \((1+m)^d\) by the local coordinate lower bound and compact Weyl upper bound of Section 2 of MH. Moreover \(F_m\) eventually contains every entire **fixed** block. Indeed \(\Pi_\lambda F_m\subset F_m\), the union is dense by separation, and the increasing projections inside any fixed finite-dimensional \(\mathcal H_\lambda\) must reach that whole space. In particular all the arguments of the present proof are on the reached space, and the row-span implication of Q1 holds.

## 3. An operation on invariant matrices

Choose a real orthonormal basis \(u_i\) of the observed space. Set \(D_i=K M_{u_i} K\) and
\[
             \mathcal A(T)=\sum_i D_i T D_i,\qquad
             \mathcal B=\mathcal A^{L_0}
\]
for a fixed integer \(L_0\) to be chosen. Include \(1\) in the orthonormal basis, so there is a holding term \(D_i=K^2\). Each \(D_i\) is self-adjoint. Both maps preserve the invariant operator space since the basis transforms by real orthogonal matrices and \(K\) commutes with \(G\). They preserve positivity on each input. On invariant operators write \(B_{\mu\lambda}\) for the block map of \(\mathcal B\) from \(\lambda\) to \(\mu\). With the products \(W=D_{i_{L_0}}\cdots D_{i_1}\), it acts on the block by
\[
 B_{\mu\lambda}(T)=
              \sum_W A_W T A_W^*,\qquad A_W=\Pi_\mu W\Pi_\lambda .
                                                                  \tag{3}
\]
The formula on the right also defines a map on arbitrary matrices on \(\mathcal H_\lambda\), which is convenient when discussing kernels. Since reversing the list gives \(W^*\), \(B_{\lambda\mu}\) is the Hilbert–Schmidt adjoint of \(B_{\mu\lambda}\) on the full matrix spaces. Because each letter has bounded displacement, the possible shifts \(\mu-\lambda\) belong to a fixed finite set \(\Sigma\subset\Gamma\).

Choose distinct nonzero \(\eta_1,\ldots,\eta_t\in\Lambda\) generating the group \(\Gamma\). Take \(L_0\) so \(F_{L_0}\) contains each \(\mathcal H_{\eta_j}\). This is possible by Section 2.

**Lemma NH1.** Whenever \(\mu=\lambda+\eta_j\), the matrices \(A_W\) in (3) have zero common kernel on \(\mathcal H_\lambda\). Consequently \(B_{\mu\lambda}\) maps every nonzero positive semidefinite input to a nonzero positive semidefinite output.

**Proof.** The common kernel is \(G\)-invariant by equivariance of the span of the words \(W\) and invariance of the projections. If nonzero, it contains a nonzero highest vector \(v\) of weight \(\lambda\). Let \(f\) be a nonzero highest vector of weight \(\eta_j\). The product \(fv\) is nonzero and belongs to \(\mathcal H_\mu\). Expand \(f\) as a linear combination of products of observed functions, padded by units to length \(L_0\). Inserting the intermediate isotypic projections in these products yields a path \(\lambda=\lambda_0,\lambda_1,\ldots,\lambda_{L_0}=\mu\) and observed letters for which the projected product on \(v\) is nonzero. All sums are finite by finite displacement. Adding the heat factors in each \(D_i\) does not make this projected product zero, since each intervening block has a positive scalar heat multiplier.

Cancellation between different projected paths is excluded by the following sum of squares. For \(v\in\mathcal H_\lambda\),
\[
 \begin{split}
    \sum_W\|\Pi_\mu W v\|^2
       &=\langle v,\mathcal A^{L_0}(\Pi_\mu)v\rangle\\
       &=\sum_{\lambda_1,\ldots,\lambda_{L_0-1}}
             \ \sum_{i_1,\ldots,i_{L_0}}
            \|\Pi_\mu D_{i_{L_0}}\Pi_{\lambda_{L_0-1}}
                            \cdots\Pi_{\lambda_1}D_{i_1}v\|^2 .
 \end{split}                                                       \tag{4}
\]
Indeed every partial iterate \(\mathcal A^j(\Pi_\mu)\) is invariant, hence block diagonal. Insert its decomposition as the sum of its diagonal block compressions at each successive iteration. This proves (4) without assuming scalar action on a block. A nonzero term just exhibited contradicts the common kernel. Finally a nonzero positive input has a positive eigenvector component with positive eigenvalue, which cannot be killed by all the \(A_W\)'s. \(\square\)

**Two consequences.** First, if an arbitrary vector \(h\) has nonzero \(\lambda\)-component then some actual word \(W\) has nonzero component at \(\lambda+\eta_j\). Indeed \(\sum_W\|\Pi_{\lambda+\eta_j}Wh\|^2\) is the quadratic form of an invariant positive operator. It is a sum of nonnegative contributions from the input blocks, with strictly positive contribution from \(\lambda\) by NH1. Each \(W\) uses \(2L_0\) actual positive steps. Thus one can add any finite list of the positive generators to an occupied label at bounded cost per addition.

Second, take any path adding only generators, and let \(\mathcal P\) be the composition of its successive block maps (3). It has a sum representation \(\mathcal P(T)=\sum_a C_a T C_a^*\) on matrices, with \(\bigcap_a\ker C_a=0\). This follows by composition using preservation of nonzero positive inputs. The reverse path has map \(\mathcal P^*\) by reversal of the words. Consequently
\[
                  \mathcal P^*\mathcal P(I)
                      =\sum_{a,b} C_a^* C_b C_b^* C_a>0            \tag{5}
\]
in the positive definite sense on the entire starting block. The diagonal terms alone suffice, since no nonzero vector is killed by every \(C_a^* C_a\). A closed path chosen without this reversal might lose information on part of a multiplicity space.

## 4. A template which goes out and returns

We now adapt [MH1](duality_max_homogeneous.md) from scalar coefficients to block maps. Use integer coordinates on \(\Gamma\), let \(D\) polarize \(Q\), \(z=\lambda+\rho\) and \(Z(z)_i=e^{-2D(z,e_i)}\). Let \(\mathcal I\) be the finite group of lattice isometries of \((\Gamma,D)\). The following are the required properties of the filter for any fixed \(C_0>0\).

**Lemma NH2.** Given \(k\ge1\), every Laurent polynomial \(P_0\) of coordinate exponents bounded by \(C_0 k^2\) yields a linear combination of words of length \(O(k)\) in the operators \(M_uK\). It is block diagonal and on block \(\lambda\) equals
\[
                   b_\lambda^{N+1}
                   \sum_{g\in\mathcal I} W_{g,k}(z)
                              P_0(Z(g^{-1}z)),                       \tag{6}
\]
where \(N=O(k)\) and the matrices \(W_{g,k}(z)\ge0\) are independent of \(P_0\). The identity matrix weight \(W_{I,k}(z)\) is positive definite whenever
\[
                        |D(z,v)|>C_1 k\quad(v\in\mathcal D)         \tag{7}
\]
for a fixed finite list \(\mathcal D\subset\Gamma\setminus\{0\}\). That list can be enlarged to include every nonzero \(g\eta_i-\eta_i\), \(g\in\mathcal I\).

**Proof.** Put \(S_+=\{\eta_1,\ldots,\eta_t\}\). Make a list containing each member of \(S_+\), then all pairs \((v,v)\) and all triples \((v,w,v)\) with \(v,w\in S_+\). Denote its sum by \(a=(3+3t)\sum_j\eta_j\). This list itself is a block of type zero. Appending \(\eta_i\) forms a block of type \(i\) and sum \(a+\eta_i\). Let \(U\) concatenate \(k\) blocks of each type \(i=0,\ldots,t\), in consecutive groups by type. For the full schedule in left-to-right operator order use the template
\[
                                V=(-U^{\rm rev},U),                 \tag{8}
\]
where the first half reverses and negates the second. The template endpoint is zero. Read from the right, it first adds only positive generators in some order, then performs the exact reverse path.

Here is the matrix version of the scheduled expansion. Start with the invariant operator \(T=K\). Use \(h\) applications of \(\mathcal B\), interspersed with left multiplication of the current invariant operator by \(K\), in the schedule with positions \(0\le t_1<\cdots<t_h<N\) from the left as in Section 4 of MH. The number \(h\) is the length of (8), a fixed multiple of \(k\). Each term in the final expansion is an actual word, since \(D_i=K M_{u_i}K\) and the starting \(K\) ensure a trailing heat step and strictly positive waits around all insertions. Here \(N\) counts only the separately scheduled left heat applications. Each of the \(h\) block maps contributes another \(4L_0\) heat applications. Total length is \(N+1+4L_0 h\).

For a possible path \(W=(w_1,\ldots,w_h)\in\Sigma^h\) starting at \(z\), write \(\mathcal P_{W,z}\) for the composition of its block maps in right-to-left order, zero when invalid. The path output at \(z+\sum w_i\) has the positive semidefinite matrix coefficient \(\mathcal P_{W,z}(I)\) times the scalar
\[
 b_\lambda^{N+1}\exp\left[-\sum_i t_i\left(
       a_{W,i}+2D(z,w_i)\right)\right],
       \qquad a_{W,i}=Q(w_i)+2D\left(w_i,\sum_{l>i}w_l\right).       \tag{9}
\]
This follows by telescoping the scalar heat differences at the schedule changes. The matrix coefficient is independent of \(t\). Crucially, the block expansion itself is valid because the operation at each stage preserves invariance. The isotypic blocks of an invariant input are themselves invariant, so summing the path contributions composes exactly the block maps (3), with no discarded cross terms. For the template \(V\), (5) gives \(\mathcal P_{V,z}(I)>0\) at **every** starting label, without any regularity requirement.

Use the local schedule comparisons in MH1. We recall why they apply to (8). Each positive or reversed-negative block spans \(\Gamma\) and contains both the norm tests \((v,v)\) and the pairing tests \((v,w,v)\) on that signed generator list. On a window of two consecutive blocks, consider each candidate pattern \(W_I\) from the fixed finite alphabet \(\Sigma\). Unless \(W_I\) is a common isometry applied to the template positions \(V_I\), there exists a fixed integer vector \(d\) supported in the window for which \(W_I d=0\) and either \(V_I d\ne0\) or \(\langle a_{W_I}-a_{V_I},d\rangle\ne0\). Indeed if the kernels are not nested take an integer witness. Otherwise full rank of the template gives a common invertible linear map, and the two equal positions in the pair and the two outside positions in the triple detect every failure to preserve norms or pairings. This applies also across the boundary of the two halves, since either single block supplies a complete set of signed tests.

Apply \((\mathcal T_d-e^{-\langle a_{W_I},d\rangle}I)^2\) to the schedule for each such bad pattern, with \(\mathcal T_d\) translating the position vector by \(d\). It kills that pattern in (9) regardless of the longer suffix, since \(W_Id=0\). Each coordinate belongs to at most two windows. There are only finitely many short patterns and witnesses, so uniform constant slack between consecutive times and at both ends is enough. The surviving paths are \(gV\) for \(g\in\mathcal I\), by agreement of the isometries on the spanning overlaps and preservation of the integer group by the template images. Each surviving path returns to the starting block. For \(g=I\), the squared comparison product is strictly positive when (7) holds, using all nonzero \(V_I d\) among the finite normals there. This follows from (9), since the full suffix contributes at most \(O(k)\) to each excluded affine equation and the witnesses have bounded support and size. Multiplying each path matrix by its own nonnegative scalar comparison product preserves positivity. The remaining schedule-dependent scalar common to all \(g\) is nonzero and removable.

It remains to check the exponents of the polynomial in (6). Vary the times only in the positive half \(U\). A common delay per block from 0 through \(2J_0 k\), nondecreasing within a group of \(k\) blocks, with separate reserves between groups, permits all total delays from 0 through \(2J_0 k^2\) for that group. This still costs \(O(k)\) positions. Centering the resulting integer ranges by absorbing their midpoint monomials into the positive baseline weight gives the variable exponents
\[
             n_0 a+\sum_{i=1}^{t} n_i(a+\eta_i),\qquad |n_i|\le J_0 k^2 .
\]
Since \((a+\eta_i)-a=\eta_i\), these block sums generate all of \(\Gamma\). Express each lattice basis vector as a fixed integral combination and take \(J_0\) sufficiently large. The exponents then cover the full requested coordinate cube exactly. Linear combinations prove NH2. \(\square\)

## 5. Completion of the lower proof

Here are the remaining steps to make clear where the scalar proof of MH changes.

1. From a nonzero component at \(\lambda\), use (3)–(4) and the first consequence of NH1 to add nonnegative integer combinations of the \(\eta_i\). Choose a fixed positive combination \(\eta=\sum m_i\eta_i\) whose pairing with every member of \(\mathcal D\) is nonzero, possible by spanning and finite hyperplane avoidance. Among \(0\le j\le C_2 k\) some \(\lambda+j\eta\) meets (7), since each forbidden slab excludes at most \(1+2C_1k/|D(\eta,v)|\) integers \(j\). Thus in \(O(k)\) steps every occupied block can be moved to a regular one, with displacement \(O(k)\).
2. As in Section 5 of MH, take \(k\) occupied shifted weights of a row \(h_x\), with their \(\mathcal I\)-orbits pairwise farther apart than a sufficiently large constant times \(k\). Move each separately to a regular center as in step 1. Use a constant \(R\ge1\) bounding one-step displacement in the norm of \(D\). A ball of radius \(2Rk\) lies in an integer-offset coordinate cube of radius \(R'k\) for fixed \(R'\). Choose NH2 for \(C_0=|\mathcal I|(R'+1)\) before setting the movement and separation constants. Increase \(C_1\) so that each regular center is farther than \(4Rk\) from every one of its distinct orbit points, by testing against the moved generators in (7).
3. For each center interpolate a Laurent polynomial equal to one at that point and zero at all others in the transformed test cubes of radius \(R'k\) about all orbit points of the \(k\) centers, using the cardinal construction of MH. This costs at most \(C_0 k^2\) in each coordinate. Within the union of the radius-\(2Rk\) neighborhoods of the centers, the resulting operator in (6) acts by zero on all unwanted blocks and by an **invertible matrix** on its selected one. This is the exact place where (5) is needed. Applying \(k\) more letters and testing on the radius-\(Rk\) neighborhoods ignores all uncontrolled terms by finite displacement. By [CG](curvature_growth.md), the words applied to each isolated nonzero block have rank at least \(\binom{k+d}{d}\). The neighborhoods are disjoint and [Q1](duality_max_quotients.md) bounds their total rank by a ball of the support graph. Thus
\[
                           |B_{\lceil C_3 k\rceil}(x)|
                                      \ge k\binom{k+d}{d}.          \tag{10}
\]
4. If (1) diverged, some subsequence would have \(L(2^j)/2^j\to0\). At one sufficiently large such radius the separated family for (10) is impossible uniformly, so the covering argument of MH bounds the number of occupied isotypic blocks of every row by a common finite constant. In particular the number of distinct heat multipliers in any row is uniformly bounded. Each row has constant coefficient one, so the constant vector lies in the span of the rows in a common bounded-radius ball about each site, by polynomial interpolation of the finitely many heat multipliers in that row.
5. Apply [the common-subspace estimate CA](curvature_general.md) with the constant vector and rank \(d\) given by local coordinates on \(Y\). It gives a divergent lower bound on the doubling ratio, a contradiction as in MH. To be precise, CA uses a sum of \(1/L(1+8^j)\) after omitting finitely many terms. This sum diverges whenever (1) fails by monotonicity and geometric grouping. Iterating an eventual doubling ratio larger than \(2^{d+2}\) contradicts the preceding subsequence. This step does **not** count individual isotypic blocks according to the first polynomial degree at which they occur. Different multiplicity directions in the same block could first occur at different degrees. CA avoids assigning any such common degree.

This proves Theorem NH. The use of \(K\) on both sides of each paired insertion, including in the reverse path, keeps every gap strictly positive. All estimates concern a single fixed operator. No operation on the unobserved microscopic variables is presumed beyond the stationary word equalities.

## 6. Scope for geometric quotients

The lower result applies, for instance, to an arbitrary finite subgroup quotient \(G/H\) of a compact connected group with its normal metric, even if the dimension of the \(H\)-fixed subspace of a representation grows without bound. It also applies to compact normal homogeneous metrics for which a simple scalar recurrence or a multiplicity-free action is unavailable. A label construction or a separate spatial existence argument is still required for sharpness outside the previously covered families.

## 7. Sharpness with nontrivial multiplicities via right-invariant lines

There is a useful second way to supply the upper bound, different from the one-sided branching calculation in MH. It handles, for example, full complex flag manifolds, where multiplicities can be substantial.

**Proposition NH3.** Use the effective quotient \(Y=G/J\) of Section 1. Suppose \(G\) has a finite cover by a product of tori and compact simply connected simple groups of types \(A,B,D\). Use the two-sided branching lines on that cover from [Theorem L, Section 7](duality_max_groups.md). Suppose the space of right \(J\)-invariant functions, using the inverse image of \(J\) on the cover, is the sum of a subset of these lines, and the corresponding full two-sided arrays are closed under coordinatewise addition. Then the bound \(n\ge d+1\) is sharp and (1) is sufficient for the additional support envelope, as in MH.

**Proof.** The right-invariant lines descend to an orthogonal basis on \(Y\). Their labels are the full signed arrays of the ambient group, of bounded change under multiplication by observed functions. Indeed the nonzero triplet integral on \(Y\) equals that of its lifts on the group, so the representation argument on both sides of the chain still applies, even if a right intermediate subgroup does not act on \(Y\). With \(t\) the dimension of the real span of the retained arrays, the nonnegative combinations of \(t\) independent arrays give \(\binom{k+t}{t}\) orthogonal lines at energies at most \(C(1+k)^2\) by additivity and the normal metric. Weyl counting on \(Y\) implies \(t\le d\). Pass to integer coordinates of the lattice of these arrays and fold the conjugation involution exactly as in MH, Section 7. The bounded-change real label criterion holds with at most \(d\) coordinates. The observed members are linear combinations of finitely many lines, so their product bounds follow by expansion. Apply Theorems D, E and F for the upper construction, and NH for necessity. \(\square\)

The assertion also applies directly with the \(U(m)\) chains before any covering, using their ordinary integer branching arrays. We detail three classes with explicit complete cutoffs.

### 7.1. Real and complex Stiefel manifolds

For the normal metric on \(SO(N)/SO(N-p)\), \(1\le p<N\), or on \(U(N)/U(N-p)\), \(1\le p\le N\), take the subgroup acting on the first \(N-p\) coordinates. The quotient records the last \(p\) orthonormal columns. This subgroup occurs in the ordinary chain. A branching line is right invariant exactly when the subgroup type at that level is trivial. Indeed the restriction into irreducibles at the indicated subgroup is orthogonal, and every vector in a trivial summand continues only along lower trivial types. The right-invariant subspace is therefore precisely the sum of the selected lines. Requiring that row to be zero preserves the additivity of the interlacing arrays. For the trivial subgroup the condition is vacuous.

When the band contains all real coordinate components of the last \(p\) columns it separates the quotient, so NH3 applies with \(J=H\). The sharp dimension is
\[
       n\ge
       \begin{cases}
          Np-p(p+1)/2+1,&\mathbb F=\mathbb R,\\
          2Np-p^2+1,&\mathbb F=\mathbb C .
       \end{cases}                                                  \tag{11}
\]
The coordinate condition holds for every nonconstant complete cutoff of the usual trace-induced normal metric. On \(SO(N)\) the dimensionless Casimir of the vector representation is \(N-1\) for \(N\ge3\), and every nonzero integral highest weight has first entry at least one with all remaining quadratic contributions nonnegative. A possible signed final entry for even \(N\) contributes its square. Thus no lower nonconstant energy is possible. The \(N=2\) case is a circle. On \(U(N)\) the dimensionless quadratic Casimir is
\[
                  \sum_i\lambda_i(\lambda_i+N+1-2i)
\]
for decreasing integers \(\lambda_i\). Each nonempty positive part contributes at least \(N\). In fact if its \(h\)-th column in partition notation has length \(b_h\), the contribution of that column is \(b_h(N+2h-1-b_h)\), and the first column contributes \(b_1(N+1-b_1)\ge N\). The negative part obeys the same bound after reversal and sign change. The standard representation and its dual have energy \(N\). Since the column coordinates on the quotient are their coefficients, they occur in the first nonconstant band. For other normal metrics the conclusion (11) still holds under the stated separation by column coordinates.

### 7.2. Full complex flags

Take \(Y=U(N)/T^N\), where \(T^N\) is the diagonal torus and \(N\ge2\). The labels of a right Gelfand–Tsetlin line determine its full diagonal character. Indeed the scalar center of \(U(j)\) acts by the sum of the entries in the row for \(U(j)\). Taking consecutive differences gives the individual coordinates of the diagonal character, since the centers of the successive subgroups generate \(T^N\). Thus right invariance sets these linear differences to zero, preserving additivity. The same observation works for any closed subgroup of the diagonal torus, with the condition that this weight lie in its annihilator lattice.

For a full flag, every occurring top weight has total sum zero because the scalar center acts trivially. A nonzero such weight has both a positive and a negative part, giving dimensionless Casimir at least \(2N\) by the calculation above. The traceless entries of the \(N\) orthogonal rank-one projectors onto the individual columns transform by the adjoint representation of highest weight \((1,0,\ldots,0,-1)\), attaining \(2N\). These projectors determine the entire flag. The normal metric can be scaled arbitrarily, since the scalar central direction is removed in the quotient. Every nonconstant complete cutoff therefore separates. We obtain the sharp threshold
\[
                               n\ge N(N-1)+1 .                     \tag{12}
\]
The corresponding graph envelope is characterized by (1). For instance the full complex flag in three coordinates has real dimension six and admits precisely the integer Euclidean dimensions at least seven. It has a two-dimensional zero-weight space already in the adjoint representation, beyond the multiplicity-one setting.

### 7.3. Closed torus subgroups and finite cyclic identifications

More generally, for \(Y=U(N)/J\) with \(J\) conjugate into the diagonal torus, any separating complete finite band has the sharp threshold \(\dim Y+1\) and the envelope criterion (1). Conjugate the subgroup into the stated basis by an isometry. Then the preceding character condition selects whole lines and is additive even when \(J\) is disconnected. A finite cyclic subgroup generated by a unitary matrix is a special case by diagonalization. The same conclusion applies on \(SU(N)\) with its diagonal torus. For its \(U(j)\) chain the scalar subgroup embeds with inverse determinant on the last coordinate. These \(N-1\) circles generate the determinant-one diagonal torus, so the same proof uses their linear central weights.

These examples need actual right-invariant lines or another independent label construction for sufficiency. The lower result of NH never assumes a subgroup is part of a branching chain.
