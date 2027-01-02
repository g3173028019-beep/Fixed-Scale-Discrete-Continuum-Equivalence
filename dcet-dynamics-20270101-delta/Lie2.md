# Sharp dimension along arbitrary compact subgroup chains

The branching-tree upper bounds in [LT](Lie.md) can all be reduced to the dimension of the group. The argument works for any compact connected group and any finite chain of closed connected subgroups. It does not require multiplicity-free branching. The key is a family of redundant vectors for each branching multiplicity space. Its definition uses a potentially long projection onto highest weight, but in each tensor coupling only a **bounded-degree polynomial** in a Casimir is needed in place of that projection.

## 1. Statement

Let \(G=G_0\supset G_1\supset\cdots\supset G_s\) be a chain of compact connected Lie groups, with all subgroups closed. Choose on the Lie algebra of each subgroup any invariant symmetric quadratic form in the infinitesimal generators, interpreted on \(G\) by the right action, hence by left-invariant vector fields. Use as Laplacian the sum of these operators plus an arbitrary quadratic form in the generators from the centers of the various subgroup Lie algebras. The central generators commute because the subgroups are nested, and each commutes with every displayed invariant quadratic operator. Assume the total cometric is positive definite. The coefficients of the individual operators need not be positive. Unimodularity ensures that the sum gives exactly the Laplace–Beltrami operator for this cometric.

**Theorem LC.** For every complete finite band, one obtains the directed model (C12) in \(d=\dim G\) separated coordinates for all mixed positive gaps in the stipulated interval. The same holds on any finite free isometric quotient. For a band whose gradient algebra has full differential rank somewhere, both directed minima of [realization §1](realization.md) equal \(d\), including the stationary-word comparison with (AC2).

In particular this applies to the bi-invariant metrics on **all** compact connected groups, including the symplectic and exceptional groups. The full maximal torus can be used as the last subgroup, allowing arbitrary quadratic corrections in those torus weights. The subgroup-chain formulation also allows the nested Casimirs of an arbitrary branching tree, by splitting one factor at a time in a product subgroup.

The [orthogonal-layer method of SF](review-sumrank.md) uses the codimension-one double Borel orbit at the \(2+2\) split. Its projection to a small tensor type indeed has bounded lowering depth on each extremal leg. Using the Hilbert adjoint of that coupling gives the opposite shift bound, so the single vanishing-order label works there. For higher codimension the dimension of an order layer can grow. We keep the bounded-depth argument but avoid orthogonalizing multiplicities, using [the redundant synthesis principle PB1](review-Lie.md) instead. The following proof specifies the estimates needed for that principle.

## 2. One transition \(G\supset K\)

Write \(r_G\) for the rank and \(b_G\) for the number of positive roots of \(G\). Thus \(\dim G=r_G+2b_G\), also for reductive groups with center. Use unitary irreducible representations \(V_\lambda\) with unit highest vectors \(v_\lambda\). We use the ordinary [compact highest-weight theory and triangular decomposition](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/resources/lecture-notes/).

Choose maximal tori \(T_K\subset T_G\) and compatible positive systems, so
\[
                  \mathfrak n_K^-\subset\mathfrak n_G^-.
\]
Indeed a regular Cartan element for \(K\) declaring its positive roots can be perturbed arbitrarily little inside the larger Cartan to be regular for \(G\), preserving the signs of all larger roots with nonzero restriction on that chosen element. Each negative \(K\)-root vector is a sum of larger root vectors restricting to that root. This argument can be applied successively from the smallest group upwards. We may choose the regular element at each stage to avoid all nonzero restricted-root hyperplanes as well.

In \(\mathfrak n_G^-\) choose an ordered basis beginning with a root basis for \(\mathfrak n_K^-\), then complementary vectors \(F_1,\ldots,F_c\), with
\[
                         c=b_G-b_K.
\]
Take the latter to be \(T_K\)-weight vectors, possible by invariance. All basis elements belong to the same nilpotent negative algebra, even when they are not single \(G\)-root vectors. Write \(F^a=F_1^{a_1}\cdots F_c^{a_c}\). The vector \(F^a v_\lambda\) has a definite \(T_K\)-weight
\[
                   \alpha=\lambda|_{T_K}+\sum_j a_j\,\mathrm{wt}_K(F_j).
                                                                  \tag{LC1}
\]
Zero restricted weights are allowed. Let \(P_\alpha^+\) be orthogonal projection to the highest vectors of type \(\alpha\) for \(K\) in \(V_\lambda\), taken to be zero for absent or nondominant types. The vectors
\[
                       u_{\lambda,a}=P_\alpha^+ F^a v_\lambda     \tag{LC2}
\]
represent intertwiners \(C_{\lambda,a}:V_\alpha\to V_\lambda\) by their values on the unit highest vector. The norm convention on the intertwiner space is Hilbert–Schmidt divided by \(\sqrt{\dim V_\alpha}\), making evaluation at the highest vector isometric by Schur's lemma.

**Spanning.** These vectors span each highest-vector space. Indeed the full ordered lowering monomials span \(V_\lambda\) by the Poincaré–Birkhoff–Witt theorem. Every term beginning with a negative \(K\)-root operator is orthogonal to all \(K\)-highest vectors, by adjunction. Projecting the expansion leaves just (LC2). The child representation label is determined, not a further coordinate. Only \(O(1+|\lambda|)\) total lowering degree can be nonzero: every larger negative root lowers a fixed strictly dominant linear functional by a positive amount and the weights of \(V_\lambda\) have size \(O(1+|\lambda|)\). Expand the mixed basis elements into larger roots for this statement. We discard zero vectors but keep dependent ones.

### 2.1. Quantitative spanning

Write \(R=2+|\lambda|\), with any fixed Euclidean norm on weights including the center. Norms of the generators in a fixed basis are \(O(R)\) by comparison with a positive Casimir. Thus the vectors of (LC2) have norms at most \(\exp(CR\log R)\). There exists a linear coefficient choice expanding any unit vector in the multiplicity space with the same upper bound on the coefficient one-norm.

For detail, on a weight space \(\nu\ne\lambda\) in an irreducible, the sum of lowering times adjoint raising over all positive roots, with positive Casimir normalization, is scalar with a uniform positive lower bound. Up to a fixed common factor it is
\[
               (\lambda,\lambda+2\rho)-(\nu,\nu+2\rho).
\]
Here \(\rho\) is the half-sum of positive roots; central terms cancel. This is the ordinary Casimir identity, obtained by commuting raising past lowering and collecting the Cartan terms. The norm of \(\nu\) is at most that of \(\lambda\) by the weight polytope bound, and \(\lambda-\nu\) is a nonzero nonnegative sum of simple roots, each pairing positively with \(\rho\). In a torus there is no nonhighest weight. Divide by the scalar to expand a weight vector as a bounded sum of lowerings of higher vectors, with one-norm cost \(O(R)\) per step. Iterate to the highest weight in \(O(R)\) steps, using fixed linear maps. The number of weights is polynomial in \(R\) by the weight lattice bound.

Choose the mixed basis above **adapted to the lower central series** of \(\mathfrak n_G^-\). This is possible while listing the \(K\)-root vectors first. Each intersection of a lower central space with \(\mathfrak n_K^-\) is \(T_K\)-invariant, hence a sum of its distinct root lines. Extend their bases through the successive lower central spaces within each \(T_K\)-weight, then order the resulting set with the \(K\)-letters first. Thus a bracket of two basis elements expands only into elements of strictly larger lower-central depth than either input.

To order a lowering word, insert one letter at a time into an ordered monomial. Move the inserted letter towards its ordered position by swaps with neighboring letters. A swap contributes the straight term and a bracket term in which the two letters collapse to one new inserted letter, leaving all other letters ordered. A branch can take only a fixed number of brackets, by strict increase of the inserted letter's depth. Each next bracket position has \(O(R)\) choices; coefficients and branching at a given bracket are fixed. Thus insertion on either side has polynomial one-norm cost and changes the exponent vector by only a bounded amount. Ordering \(O(R)\) insertions costs at most \(\exp(CR\log R)\). Projecting the expansion to the chosen \(K\)-highest space discards all terms with an initial \(K\)-lowering. This proves the asserted bounded linear synthesis of coefficients.

We also need the following bounded-degree version. Applying a bounded-length word of arbitrary Lie generators to an ordered lowering monomial on \(v_\lambda\) produces ordered lowering monomials at bounded exponent displacement, with polynomial coefficient cost. For one generator \(X\), move it all the way to the right through the fixed number of power blocks, using
\[
 X Y^a=\sum_j(-1)^j\binom aj Y^{a-j}(\operatorname{ad}Y)^j X .
\]
Each negative basis element is ad-nilpotent on the entire complexified Lie algebra, so \(j\) is bounded independently of \(a\). At the right end only a scalar Cartan action and a single lowering letter can survive, and the preceding insertion estimate orders that letter. Iteration proves the assertion.

## 3. The locality mechanism

Use the notation of [SF1](review-sumrank.md). Small irreducibles \(V_\tau\) for \(G\), \(V_\beta\) for \(K\), and a small intertwiner \(D:V_\beta\to V_\tau\) range over fixed finite lists. Let
\[
 J:V_\nu\longrightarrow V_\lambda\otimes V_\tau,\qquad
 K':V_\delta\longrightarrow V_\alpha\otimes V_\beta
\]
be isometric intertwining embeddings for \(G,K\), respectively. We prove that
\[
          J^*(C_{\lambda,a}\otimes D)K'
             =\sum_{a'} c_{a'} C_{\nu,a'},\qquad
             |a'-a|_1\le C,\qquad \sum|c_{a'}|\le C R^C          \tag{LC3}
\]
using only output labels of type \(\delta\). Here and below the displayed displacement applies to nonzero summands. Constants are uniform in the large representations and choices of isometric embeddings.

**Tensor shifts.** The differences \(\nu-\lambda,\delta-\alpha\) are bounded. For each, containment in the tensor product bounds the difference from above in every simple-root coordinate by the fixed small weights; tensor reciprocity with the dual small type gives the opposite bound. Central weight shifts are actual small weights. The same argument shows that if \(V_\delta\subset V_\gamma\otimes V_\beta\) then \(\gamma-\alpha\) ranges over a fixed finite set. The lattice and constants depend only on the groups and the small list.

Evaluate the left side of (LC3) at \(v_\delta\). By weights, the first leg in \(K'v_\delta\) is within bounded lowering depth of \(v_\alpha\); the difference is \(\alpha-\delta\) plus a weight of the small representation. Expand it by the raising recursion of §2.1, now with a bounded number of steps and polynomial cost. Since \(C_{\lambda,a}\) intertwines \(K\), the required vector is a sum of terms
\[
      P_\delta^+ J^*((Y P_\alpha^+ F^a v_\lambda)\otimes w),      \tag{LC4}
\]
where \(Y\) is a bounded-length word of \(K\)-lowerings and \(w\) belongs to the small \(K\)-type \(D V_\beta\). Inserting \(P_\delta^+\) after summation does not change the result since the output is already highest of type \(\delta\).

**Replacing the long projection.** On the weight-\(\alpha\) vector \(F^a v_\lambda\), the projection \(P_\alpha^+\) retains exactly its isotypic component of type \(\alpha\). Any other type \(\gamma\) present satisfies \(\gamma-\alpha\) a nonzero nonnegative combination of simple roots of \(K\). In (LC4) such a type can contribute only if \(V_\delta\subset V_\gamma\otimes V_\beta\), because \(Y\) preserves type and \(J^*\) intertwines \(K\). By the tensor shifts only a bounded number of these types is possible.

Take the positive Casimir \(\mathcal C_K\) for a fixed invariant metric on \(K\). Its value \(c(\gamma)\) exceeds \(c(\alpha)\) by at least a fixed positive constant for every such other type. Indeed the difference is
\[
              (\gamma-\alpha,\gamma+\alpha+2\rho_K),
\]
with both highest weights dominant, equal central parts, and \(\gamma-\alpha\) a nonzero sum of simple roots. Thus **in (LC4)** one may replace \(P_\alpha^+\) by
\[
                \prod_\gamma
           \frac{\mathcal C_K-c(\gamma)I}{c(\alpha)-c(\gamma)},    \tag{LC5}
\]
where the product is just over the possible competitors described above. This identity does not assert equality on the full representation. Distant types are killed by the final projection regardless of the polynomial value there. For a torus the product is empty. The polynomial has uniformly bounded degree and polynomially bounded coefficients since the weights have size \(O(R)\) by restriction and the weight bound.

**Transporting the ordered monomial.** The bounded-word estimate in §2.1 applies to \(Y\) times (LC5). The resulting full ordered negative monomials are within bounded displacement of \((0,a)\), with the initial zero denoting all the \(K\)-lowerings. To pass each ordered monomial across \(J^*\), write an operator \(Z\) on the first leg as the total infinitesimal action minus the action on the small leg. For a power \(Z^j\) of a negative letter these two actions commute. In its binomial expansion only boundedly many powers on the small leg survive, by nilpotence on \(V_\tau\). Push the total actions across \(J^*\), block by block beginning at the left. This leaves the same ordered monomial up to bounded exponent reductions, followed by \(J^*(v_\lambda\otimes w')\) for a small vector \(w'\) and polynomial coefficient cost.

The remaining vector is within bounded lowering depth of \(v_\nu\) by weights, so the same finite-depth expansion writes it as bounded-length lowering words with polynomial cost. Insert these on the right by §2.1. Finally \(P_\delta^+\) discards every ordered term beginning with a \(K\)-lowering and all terms of wrong weight. What remains is precisely the family (LC2) in the output type at bounded displacement with the claimed cost. This proves (LC3), without an assertion of orthogonality or a dual-basis support estimate.

## 4. Assembly and exact placement

Append the trivial group at the bottom of the chain. The transition to the trivial group uses all the ordinary negative monomials. For each top \(G\)-type \(\lambda\), label the acting-side vectors by compositions of intertwiners from (LC2), starting with the scalar at the trivial group and moving up the chain. Each label determines its entire list of intermediate types from the top down by (LC1). In restriction to each subgroup there is an isometric decomposition
\[
       V_\lambda=
       \bigoplus_\alpha
         \operatorname{Hom}_K(V_\alpha,V_\lambda)\otimes V_\alpha ,
       \qquad C\otimes v\longmapsto Cv,
\]
with the stated inner products. Consequently the synthesized vectors span, and the coefficient inverses of §2.1 tensor along each fixed list of intermediate types. Different lists give orthogonal subspaces before redundant synthesis. Every intermediate label has weight norm \(O(R)\), since all levels are fixed and restriction bounds the sizes of their weights. The synthesis and a right inverse therefore both have norm at most \(\exp(CR\log R)\). Each synthesized vector has a definite eigenvalue under the given Laplacian: each subgroup invariant quadratic acts on a specified type and each infinitesimal central generator acts by its character. The inverse preserves energies, by using the displayed orthogonal decomposition even when numerical energies coincide.

On the opposite side of each normalized Peter–Weyl block use the unrestricted transition to the trivial group on the dual representation. The total count is
\[
           r_G+b_G+\sum_{j=0}^s(b_{G_j}-b_{G_{j+1}})
                           = r_G+2b_G=d,
                \qquad G_{s+1}=\{1\}.                           \tag{LC6}
\]
The variables counted are the integral coordinates of the top highest weight, the opposite-side exponents, and the complement exponents at all acting-side transitions. The type coordinates of a compact connected group form a lattice up to the dominance inequalities and any finite central congruences. Choosing lattice coordinates and folding their signs gives a bounded-fiber grid. Every allowed indexing set here is a subset of that grid with only fixed finite multiplicity. There is no extra index for the dimension of an intertwiner space.

For a measured function lifted to \(G\), ellipticity and comparison to a positive bi-invariant Casimir put it in a finite sum of full Peter–Weyl blocks. Expand each small vector on the acting side in finitely many fixed compositions of the small intertwiners. In the product of the two matrix coefficients resolve the top tensor product by orthonormal embeddings \(J\) of its irreducible summands. On the acting side insert the identity \(\sum K'K'^*=I\) on the two first child factors \(V_\alpha\otimes V_\beta\). The resulting top coupling is exactly the left side of (LC3), and the remaining child vectors are acted on by \(K'^*\). Use (LC3), then repeat with \(K'\) as the new top embedding. The unrestricted side uses the same argument in one transition. The number of summands is at most polynomial in \(R\), by the fixed number of levels and the polynomial dimensions of all large representations (already bounded by their monomial counts). The scalar factors from Peter–Weyl normalization are polynomially bounded as well. Thus on the complex redundant labels each measured multiplier admits a matrix \(T_i\) satisfying
\[
                     ST_i=M_iS,\qquad T_0=I,
\]
where \(S\) synthesizes the vectors. Take the identity directly for the blank. Every contributing label changes all exponents by bounded amounts by (LC3), and changes the top weight by a bounded amount by the tensor shift. The coefficients have polynomial upper bounds.

For real marks, give each complex label two real slots, use synthesis \(\operatorname{Re}(Sx)\) and the realification of each matrix \(T_i\). A right inverse on the true real eigenspace is supplied by its inclusion in the complex space followed by the previous right inverse. Surjectivity and the intertwining equations persist. This avoids any need to compare opposite highest-weight flags under conjugation.

On each top block ellipticity gives \(E\ge c|\lambda|^2-C\) with a fixed \(c>0\). All label counts below energy \(E\) are polynomial in \(1+E\) and all synthesis and inverse norms are subexponential in energy. Thus the hypotheses of [PB1](review-Lie.md) hold. In particular its hybrid construction uses an ordinary orthonormal low space and only the high redundant labels. The high blank is the identity before heat, and the output on the unit is exact by synthesis. For a finite isometric quotient the pullback space reduces both heat and the pulled-back marks, so PB1 uses that quotient's own low space. This proves the full upper assertion in LC. The lower bound is [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) on a regular chart of the gradient algebra. \(\square\)

## 5. The two tree classifications now have sharp dimensions

For the hierarchical \(SU(N)\) cometrics of [LT](Lie.md), take successively the block subgroups
\[
       S\big(U(n_1)\times\cdots\times U(n_l)\big)
\]
for the partitions obtained by separating the children of one cluster at a time. They are connected: the determinant-product kernel is generated by the special unitary blocks and the connected determinant-one torus. The Casimir of each current simple block is an invariant quadratic of that level; the terminal diagonal torus allows the full Cartan correction in (LT2). LC therefore applies with **\(N^2-1\)** coordinates for every finite tree case, including the nonmonotone labels. Together with LT this is an exact classification for every full-rank complete band and its allowed quotients. In particular the finite \(SU(4)\) dimension is fifteen, agreeing with SF. The finite \(SU(5)\) and \(SU(6)\) dimensions are twenty-four and thirty-five, including the \(3+2\) and \(3+3\) splits.

For the skew-diagonal \(SO(N)\) classification use successive products of connected special orthogonal block groups. Any \(SO(2)\) block contributes its circle Casimir and singleton blocks contribute nothing. For the spin cover use the identity components of the preimages, whose Lie algebras are the required block algebras. These are again nested. Thus the finite dimension is **\(N(N-1)/2\)** for every finite tree case. No excess label cost from disjoint branching remains.

## 6. Two sharp families of homogeneous spaces

### 6.1. Terminal torus and full flags

Suppose the chain ends in a torus \(T\) before the trivial group, and use the Riemannian quotient by right translations of \(T\). The cometric is invariant under this action because \(T\) lies in each subgroup and commutes with the chain centers. The fibers are totally geodesic: by the Koszul formula their second fundamental form pairs trivially with horizontal vectors since the horizontal complement is \(\operatorname{Ad}(T)\)-invariant. Thus the quotient heat is the restriction to right \(T\)-invariants. The same proof applies to a connected subtorus \(T'\subset T\).

Use precisely the labels in §4 whose terminal weight restricts to zero on \(T'\). The synthesis and its right inverse preserve this weight. Multiplication by lifted marks preserves it on labels too: expand each small mark only in the terminal types whose weights vanish on \(T'\), then use additivity at the last coupling in (LC3). By successive applications of (LC1), the restricted terminal weight is a linear function of all the acting-side indices and the top weight. Its dependence on the latter alone is the restriction map from the top torus to \(T'\), of full rank \(\dim T'\). Thus these are \(\dim T'\) independent rational linear constraints. Choose independent lattice coordinates on the kernel before folding. This gives (C12) in exactly \(\dim G-\dim T'\) coordinates, with minimality under the full-rank hypothesis and the same assertion after a further finite free isometric quotient.

In particular the **entire full complex flag classification** of [FLG](review-sumrank.md) now has sharp dimensions. They are \(N(N-1)\) for every allowed tree on \(N\) individual lines and infinity in the two forbidden-pattern cases, under the hypotheses of FLG. This removes the restriction on the shapes of the tree splits from the sharp dimension statement for full flags.

### 6.2. Multiplicity-free spaces with arbitrary invariant metric

Let \(X=G/K\) for compact connected \(G\) and closed \(K\), and suppose
\[
                            \dim V_\lambda^K\le1
\]
for every complex irreducible. Every \(G\)-invariant Riemannian metric on \(X\) has directed placement in \(\dim X\) coordinates for every complete finite band. This is minimal for a band of full gradient rank, with the usual finite-quotient extension. In particular this covers compact symmetric pairs by the [Cartan–Helgason multiplicity-one theorem](https://www.numdam.org/article/AST_1985__S131__151_0.pdf#page=3).

**Proof.** The Laplacian acts by a scalar on each occurring \(G\)-type by Schur's lemma. Its energies are comparable to those of the normal homogeneous metric by ellipticity and invariant probability volume. Let \(\Lambda\) denote the highest weights of the occurring left types. Put \(r'\) equal to the rank of their generated lattice and \(b'\) equal to the number of positive roots with a nonzero coroot pairing on some member of \(\Lambda\). Use just the \(r'\) top coordinates and the \(b'\) active negative root exponents on the left factor. Indeed put all inactive lowering operators last in PBW order. Each kills every occurring highest vector by the root-string rule, so every monomial using such a final letter vanishes. The quantitative spanning and locality arguments of §§2–3 remain valid with these zero terms discarded. On the fixed-vector side choose a single unit invariant vector. In each tensor-product component the projected tensor of the two fixed vectors is again fixed, with scalar coefficient of absolute value at most one. Thus the redundant label synthesis works in \(r'+b'\) coordinates.

For the count, \(\Lambda\) is closed under addition: a product of nonzero highest representative functions on \(G/K\) is a nonzero highest representative function of the sum weight. The functions lift to analytic functions on connected \(G\), so their product cannot vanish identically. Choose \(r'\) independent weights \(\lambda_i\) spanning the real span. Their sum pairs positively with every active positive coroot by dominance and the spanning property. For large integers \(n\), the distinct weights \(\sum_i k_i\lambda_i\), \(n\le k_i\le2n\), therefore have representation dimensions comparable to \(n^{b'}\) by the [Weyl dimension formula](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec_full.pdf). Their energies are \(O(n^2)\). Weyl counting gives \(r'+b'\le\dim X\). Conversely, the lattice bound and the same dimension formula bound the total count through energy \(n^2\) by \(O(n^{r'+b'})\), so equality holds. This proves the claim. \(\square\)
