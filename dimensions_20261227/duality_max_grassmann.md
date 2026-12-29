# Single-step equivalence thresholds for real and complex Grassmannians

27 December 2026. The argument combines ordered Fourier comparisons with nested sums of observed multipliers. Here the radial frequency motion has variable coefficients and can hit chamber walls. It is enough that all prescribed interior paths have positive weights. The measurement protocol uses arbitrary strictly positive integer gaps at one fixed heat step.

## 1. The result

Let \(X=\operatorname{Gr}_p(\mathbb F^N)\), \(1\le p\le N/2\), where \(\mathbb F=\mathbb R\) or \(\mathbb C\). In the real case take the **unoriented** Grassmannian. Use the usual compact symmetric metric induced by the orthogonal or unitary group, with any overall scaling, and probability volume. Put
\[
       d=\dim_{\mathbb R}X=
       \begin{cases}
       p(N-p),&\mathbb F=\mathbb R,\\
       2p(N-p),&\mathbb F=\mathbb C .
       \end{cases}
\]
For \(p>N/2\) one may exchange a plane with its orthogonal complement.

**Theorem GQ.** For every nonconstant complete finite spectral band, at any specified positive heat step and any \(a>0\), a reversible countably atomic realization with positive masses, bounded observed functions, complete transported spectral cutoff and exact strictly positive-gap stationary words exists on an \(a\)-separated Euclidean subset with bounded jumps **if and only if \(n\ge d+1\)**. For a simultaneous uniform support-graph ball bound \(C(1+R)^d L(1+R)\), \(L\ge1\) finite nondecreasing, the additional requirement is exactly
\[
                             \sum_{j\ge0}1/L(2^j)<\infty .           \tag{1}
\]
In particular the four-dimensional \(\operatorname{Gr}_2(\mathbb R^4)\) requires and admits \(n=5\), and \(\operatorname{Gr}_2(\mathbb C^4)\) requires and admits \(n=9\). These are examples with two independent radial degrees.

The argument extends the earlier one-degree spherical and projective obstructions. It does not use the two-coordinate trigonometric probes of a torus as actual functions on the Grassmannian. The auxiliary lattice labels irreducible summands of its \(L^2\).

## 2. Harmonic summands and the first observations

Use partitions \(m=(m_1\ge\cdots\ge m_p\ge0)\) with integer entries, and write \(H_m\) for the corresponding irreducible summands. The classical multiplicity-free descriptions and zonal polynomials used below can be found in [Bachoc, *Linear programming bounds for codes in Grassmannian spaces*, Section 2 and Proposition 2.5](https://arxiv.org/pdf/math/0610812) for the real case and [Roy, *Bounds for codes and designs in complex subspaces*, Sections 4–5, in particular Theorems 4.3 and 5.3](https://arxiv.org/pdf/0806.2317) for the complex case. We detail how these inputs enter.

For \(O(N)\) the indices are the even highest weights \((2m_1,\ldots,2m_p,0,\ldots)\). On restriction to \(SO(N)\), at \(N=2p\) and \(m_p>0\) take the two signs of the last weight together in the one \(O(N)\) summand. For \(U(N)\) the highest weight is
\[
                   (m_1,\ldots,m_p,0^{N-2p},-m_p,\ldots,-m_1).
\]
Write \(\Pi_m\) for the orthogonal projection onto \(H_m\). Its kernel is invariant under simultaneous transformations of the pair of planes. It is a positive normalization of the zonal polynomial in the eigenvalues \(y_1,\ldots,y_p\) of \(P_xP_yP_x\) on the plane \(x\), where \(P_x\) denotes the orthogonal projector onto \(x\). The normalization at identical planes is \(\dim H_m\), by transitivity and trace. In particular
\[
                         \sigma(x,y)=\sum_i y_i
                                  =\operatorname{tr}(P_xP_y).
\]

By the [quadratic Casimir formula, equation (2.7) of Schlichtkrull, Trapa and Vogan](https://math.mit.edu/~dav/spheres.pdf#page=6), the heat eigenvalues are
\[
       b_m=\exp\{Q(\rho)-Q(m+\rho)\},\qquad Q(z)=c\sum_{i=1}^p z_i^2,
       \qquad
       \rho_i=
       \begin{cases}
           (N-2i)/4,&\mathbb F=\mathbb R,\\
           (N+1-2i)/2,&\mathbb F=\mathbb C .
       \end{cases}                                                  \tag{2}
\]
Here \(c>0\) includes the metric scaling and the time. Indeed the ordinary orthogonal half-sum has entries \((N-2i)/2\), and the real highest weights are doubled. The two last signs above have equal energy since that half-sum entry is zero. In the unitary case the positive and negative entries contribute equally, and the central weight is zero. The Laplacian of the normal quotient metric is the Casimir on invariant lifts, since the fibers in the covering group are translates of a totally geodesic subgroup. For \(N=2\) in the real case the space is a circle, with the usual even frequencies under its twofold cover. It also follows directly from Theorem D and C6.

The first nonconstant summand has \(m=(1,0,\ldots,0)\) by (2). It is the space of real entries of \(P_x-(p/N)I\) in the traceless symmetric or Hermitian matrix space. Indeed these entries transform by the traceless symmetric square or the traceless conjugation representation, of the indicated highest weight, and are nonzero. Thus every nonconstant complete band contains the real coordinates \(u_i(x)\) of \(P_x\) in an orthonormal basis for the real trace pairing, together with the unit. They satisfy
\[
                       \sigma(x,y)=\sum_i u_i(x)u_i(y).
\]
The map to \(P_x\) is a smooth embedding. In a local graph chart about a fixed plane, the first derivative at zero has the graph variation and its adjoint as the two off-diagonal blocks. This proves differential rank \(d\) at every point. The polynomial algebra generated by the \(u_i\) is dense by separation, hence they reach all of \(L^2\) using the injective heat argument of Q1.

## 3. All addable boxes and the absence of other off-diagonal moves

Define, with \(T\) an invariant integral operator,
\[
                    \mathcal C(T)=T+\sum_i M_{u_i} T M_{u_i}.
\]
The kernel of \(\mathcal C(T)\) is \((1+\sigma(x,y))T(x,y)\). On the multiplicity-free decomposition, every invariant operator is scalar on \(H_m\). Define numbers \(A_{l m}\) by
\[
                        \mathcal C(\Pi_m)=\sum_l A_{l m}\Pi_l .
\]
They are nonnegative and \(A_{mm}\ge1\), since every summand of the operator is positive semidefinite. For \(l\ne m\), \(A_{l m}\ne0\) precisely when some \(\Pi_l M_{u_i}\Pi_m\) is nonzero. This follows by compressing the operator to \(H_l\) and summing squared norms. The same nonvanishing holds in the reverse direction.

**Lemma GQ1.** For distinct partitions \(l,m\), \(A_{l m}>0\) if and only if \(l=m\pm e_i\) is a valid partition.

**Proof.** To see that no further change is possible, tensor with the representation of the first nonconstant entries. In the real case its weights have Euclidean norm at most two, being a subrepresentation of a tensor square of the vector representation. In the complex case its weights have norm at most \(\sqrt2\), since the nonzero weights are \(e_i-e_j\). Equation (5) of [the compact group proof](duality_max_groups.md) bounds the Euclidean distance of the corresponding highest weights by these same numbers. It applies in the real case on \(SO(N)\), using whichever of the signed summands yields a nonzero product. Taking the absolute value of the possible last signed coordinate cannot increase distance. Hence in the real case \(2\|l-m\|_2\le2\), and in the complex case \(\sqrt2\|l-m\|_2\le\sqrt2\). The only off-diagonal possibilities are the asserted shifts.

In the real case [Bachoc, Theorem 2.4 and Proposition 2.5(ii)](https://arxiv.org/pdf/math/0610812#page=10) state that in multiplication of the normalized zonal polynomial by \(\sigma\), the coefficients of every valid addable box are positive. The normalization changes by positive dimension factors for the projection kernels, and the constant case follows from the first nonconstant summand. Thus every increasing edge occurs.

In the complex case the zonal polynomial of \(m\) has highest homogeneous term a nonzero multiple of the Schur polynomial \(s_m(y)\), by the expansion over subpartitions in [Roy, Theorem 5.3](https://arxiv.org/pdf/0806.2317#page=13). Multiplication by \(\sum_i y_i\) has highest homogeneous term proportional to the sum of all \(s_{m+e_i}\) for valid partitions. Indeed multiply the alternant numerator of \(s_m\) by this sum and expand the determinant. The result is the sum of determinants with one exponent increased by one, with invalid increases vanishing by repeated exponents. The common alternating denominator is unchanged. Comparing homogeneous parts therefore yields nonzero coefficients for all increasing edges, and positivity follows from the operator identity. Reversibility of the nonvanishing condition gives all decreasing edges in both cases. \(\square\)

## 4. Variable coefficients in the ordered words

Let \(T=\sum_m t_m\Pi_m\) be a smoothing invariant operator. Left composition by one heat step multiplies the scalar sequence by \(b_m\), while \(\mathcal C\) acts by the matrix \(A\) in Section 3. Extend sequences by zero to the shifted lattice \(\rho+\mathbb Z^p\) off the valid partitions. On that lattice the latter operation is a weighted shift
\[
            A\mathbf e_z=\sum_{v\in S} c_v(z)\mathbf e_{z+v},
       \qquad S=\{0,\pm e_1,\ldots,\pm e_p\}.
\]
Here \(\mathbf e_z\) is the coordinate vector at \(z=m+\rho\), \(c_v(z)=A_{m+v,m}\), and a step involving an invalid partition has coefficient zero. Lemma GQ1 states that all allowed steps have strictly positive coefficients. On the valid points the heat diagonal is \(e^{Q(\rho)}e^{-Q(z)}\) by (2).

**Lemma GQ2.** Fix any \(C_0>0\). In linear length \(O(k)\) one can synthesize scalar operators on the full blocks \(H_m\) of the form
\[
       b_m^{N_0+1}\sum_{g\in F} W_{g,k}(z) P_0(Z(g^{-1}z)),
       \qquad Z(z)_i=e^{-2c z_i},\quad z=m+\rho,                      \tag{3}
\]
where \(F\) is the group of signed coordinate permutations, \(P_0\) is any Laurent polynomial with coordinate exponents at most \(C_0 k^2\) in absolute value, and \(N_0=O(k)\). The weights \(W_{g,k}\) are nonnegative and independent of \(P_0\). All are strictly positive if
\[
                    m_p\ge C_1 k,\qquad
                    m_i-m_{i+1}\ge C_1 k\quad(1\le i<p)            \tag{4}
\]
for a sufficiently large constant \(C_1\). Synthesis means a linear combination of actual words in \(M_{u_i}K\) and \(K\).

**Proof.** Apply the scheduling construction of [Q3](duality_max_quotients.md) on the index lattice. We verify the changes because the coefficients now depend on the current point. For choices \(W=(w_1,\ldots,w_h)\in S^h\), a scheduled term starting at \(z\) has coefficient
\[
     \prod_i c_{w_i}\left(z+\sum_{l>i} w_l\right)
\]
in place of the constant product in Q3, with the same Gaussian and time dependence in (9) there. The displayed factor is independent of the schedule, including when it vanishes. The short comparisons of insertion times therefore still kill all choices except \(W=gV\), where \(V\) is the repeated template of Q3. The list now includes zero, causing no change. The template still has zero sum, permutations still preserve all norms and pairings by the two- and three-term tests, and a norm-preserving permutation must fix zero. These permutations are exactly the signed permutations on the nonzero letters. Varying the shifts of the blocks indexed by \(e_i,-e_i\) still gives the entire exponent cube. The template has \(h=O(k)\) letters even after the fixed spacing reserves are increased to ensure the gaps between scheduled insertions are at least two.

Every surviving choice has zero endpoint. The common Gaussian and the nonzero schedule-dependent factor can be handled exactly as in Q3. Its coefficient product above, for \(W=gV\), is simply retained in \(W_{g,k}(z)\), multiplying the squared comparison factors and the positive baseline exponential at \(g^{-1}z\). At (4) with \(C_1\) large enough every intermediate point of every such path is a valid partition, since the number of shifts is at most a fixed constant times \(k\). Also every pairing with a nonzero difference of letters has absolute value larger than the required fixed multiple of \(k\). Indeed these differences are of the forms \(\pm e_i,\pm2e_i,\pm e_i\pm e_j\) and the inequalities apply to all signed permutations of \(z\). All the factors then have the asserted strict positivity.

Finally realize the schedule on scalar sequences by beginning with the operator \(K\) and nesting the paired products \(\mathcal C\) with the indicated heat powers. Between consecutive occurrences of \(\mathcal C\), split any intervening power of \(a\ge2\) steps as \(KTK^{a-1}\). This equals \(K^a T\) by scalar action on the blocks. Reserve at least one outer step on the right, and use the initial \(K\) between the innermost pair. Expansion yields actual positive-gap words of length \(N_0+1\), exactly as in [L1](duality_max_groups.md). The initial sequence is \(b_m\), giving the extra power of heat in (3). This proves the lemma. \(\square\)

## 5. Spatial lower bound

Let \(h_x\) be the reached vector of a microscopic site in Q1. If some component \(\Pi_m h\ne0\) and \(l=m+e_i\) is valid, there is a single observed letter \(M_{u_j}K\) giving a nonzero \(l\)-component. Indeed
\[
     \sum_j\|\Pi_l M_{u_j} K h\|^2
            =\sum_t (A_{t l}-\mathbf1_{t=l})\, b_t^2\|\Pi_t h\|^2>0 ,
\]
by Lemma GQ1. This excludes cancellation from any other occupied levels. Starting with \(m\), add the staircase
\[
                       \lceil C_1 k\rceil(p,p-1,\ldots,1)
\]
one box at a time, completing the first row before the second, and so on. All intermediates are valid, and the resulting partition has margin (4). This is the same translation for every starting partition, preserving mutual coordinate distances.

Suppose a row has \(k\) occupied partitions at pairwise sup distance greater than \(5k\). Move each separately as above, obtaining centers \(z_i=m^{(i)}+\rho\) after the common translation. Apply Lemma GQ2 to single out, in turn, each \(z_i\) on the union of the radius-\(2k\) sup cubes about all \(z_j\). Concretely, interpolate \(P_i\) equal to one at \(z_i\) and zero at every other point of the union of the cubes \(g^{-1}z_j+[-2k,2k]^p\) with integer offsets, for all \(g\in F\) and \(j\). The cardinal and vanishing construction of Q5 uses degree at most \(|F|k(2k+1)\) per coordinate, so take \(C_0=3|F|\) in GQ2. Signed coordinate permutations preserve integer offsets. Each orbit has a unique ordered nonnegative representative, and all \(z=m+\rho\) are ordered and nonnegative. Thus the result in the tested cubes has only the intended block nonzero, by the strict positivity at the center.

Apply \(k\) more observed letters and test only on the unions of the radius-\(k\) cubes. No uncontrolled coefficient from outside can enter because the moves have sup size at most one. By [CG](curvature_growth.md) and the differential rank \(d\) of the projector coordinates, the words give at least \(\binom{k+d}{d}\) independent outputs per center. Their tested supports are disjoint. The row-span property (5) of Q1 therefore gives
\[
                     |B_{\lceil C_2 k\rceil}(x)|
                              \ge k\binom{k+d}{d}.                  \tag{5}
\]
If (1) fails, some subsequence satisfies \(L(2^j)/2^j\to0\). At a single sufficiently large radius from this subsequence, (5) rules out the separated family at every site. A maximal separated subset covers the row's occupied partitions with a bounded number of bounded-size cubes. Thus all rows have a common finite bound on the number of occupied blocks and hence heat multipliers.

A polynomial of uniformly bounded degree in \(K\) isolates the constant component of every row. Apply [the common-subspace count CA](curvature_general.md) with \(v=1\) and \(r=d\) to contradict (1) failing. Equivalently, use the direct incidence count of Section 6 of [the compact group argument](duality_max_groups.md) with the levels \(|m|=\sum_i m_i\). Indeed the entire space through level \(k\) is reached from 1 by length at most \(k\). To see this directly, the spans of products of the projector coordinates are invariant under the transitive orthogonal or unitary group. They consist of whole irreducible summands by multiplicity one. They can move up by at most one box, and each increasing edge occurs by GQ1. Induction fills exactly the levels through \(k\), which are preserved invertibly by heat. Their dimension is at least \(\binom{k+d}{d}\) by the local coordinates. The count of sites projecting nontrivially on each level then gives the same contradiction. Packing yields \(n\ge d+1\).

## 6. Dimension-sized labels for the upper construction

Use the multiplicity-free subgroup chains of Section 7 of [the compact group argument](duality_max_groups.md), now **only on the left**, because each top representation occurs once. Every intermediate highest weight is retained down to the final circle. For a nonzero triple with an observed vector, each subgroup label can change by a bounded amount by (5) there, applied to the finite list of observed representation types restricted to this subgroup. The same holds for the top representation itself. All bounds are independent of the two unobserved entries. It remains to count independent slots and handle real structures.

In the complex case retain the \(p\) top coordinates \(m_i\) and the lower rows of the branching chain \(U(N-1),\ldots,U(1)\). Of the \(N(N-1)/2\) lower entries, the central \(N-2p\) consecutive zeros of the top row force a triangular array of \((N-2p)(N-2p-1)/2\) lower zeros by interlacing. Discard them. The number of remaining coordinates, including the top, is
\[
             p+\frac{N(N-1)-(N-2p)(N-2p-1)}2
                       =2p(N-p)=d.
\]
This array determines the coefficient line. Complex conjugation negates and reverses each row. It preserves the discarded zero triangle and is a fixed linear involution on the retained coordinates. Folding by this involution as in Theorem D, Section 7.1, gives nonnegative integer labels of bounded multiplicity with the same bounded-change property on passing to the real basis.

In the real case restrict to \(SO(N)\) and use \(SO(N-1),\ldots,SO(2)\). The even top weight has at most \(p\) nonzero entries, and the interlacing rule forces all subsequent coordinates beyond the first \(p\) in each row to be zero. Including the top row, the count is
\[
                   \sum_{j=2}^N\min(p,\lfloor j/2\rfloor)
                                           =p(N-p)=d .
\]
At the possible middle-rank split use both signed top weights. Equivalently, taking absolute values of individual coordinates costs at most \(2^d\) possible sign choices, keeps the product bounds, and groups conjugates since orthogonal duality can only change a last sign. Each top \(SO(N)\) type occurs once, or one can allow a bounded factor of two by restriction from \(O(N)\). Use real orthonormal bases in conjugate pairs or fixed lines. This proves the hypothesis of [Theorem D](duality_max.md) in both cases.

Apply D for nearest-neighbor support and finite jump radius when the separate envelope is not required. Apply [E](duality_max_growth.md) and [F](duality_max_embedding.md) for the simultaneous growth and placement assertion. These constructions preserve the complete cutoff and all strictly positive-gap words, as required. \(\square\)
