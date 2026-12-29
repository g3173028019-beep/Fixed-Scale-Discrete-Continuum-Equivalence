# O10. Polynomial operator growth under polynomial spectral dispersion

The following criterion applies [O7](orders_growth.md) and [OG](review_growth.md) to smooth Laplace–Beltrami heat, including every compact normal homogeneous space. In particular it furnishes a reversible upper bound even without a multiplicity bound on irreducible representations. It need not give the optimal dimension obtained by more explicit constructions in special cases.

## 1. A differential criterion

Let \(Y\) be closed and connected with Laplacian \(L\) and complete band \(V\). Complexify when convenient. Suppose there is an orthogonal direct sum of \(L^2(Y)\) into finite-dimensional smooth blocks \(H_\lambda\) indexed by a subset of \(\mathbb Z^s\) such that

* \(L|_{H_\lambda}=P(\lambda) I\) for a fixed polynomial \(P\) of degree \(b\ge1\).
* For some fixed finite set \(D\subset\mathbb Z^s\), multiplication by each member of \(V\) takes \(H_\lambda\) into the sum of the \(H_{\lambda+\delta}\), \(\delta\in D\), omitting absent indices.
* \(L\) is a polynomial in finitely many vector fields spanning a finite-dimensional Lie algebra \(\mathfrak g\). There is a finite-dimensional space \(F\) containing \(V\) and invariant under these vector fields.

**Theorem O10.** For every fixed nonempty finite list of positive times, the span of the operators formed by at most \(k\) products \(M_f e^{-t_a L}\), \(f\in V\), has polynomial dimension in \(k\) on the full \(L^2(Y)\). Consequently there is a finite-dimensional separated Euclidean all-order comparison for the entire list and every nonempty mixed gap, with fixed positive spacing, reversible positive semidefinite steps, complete cutoffs and bounded representatives. The conclusion does not require the blocks to have uniformly bounded dimension, nor a common basis in which multiplication is sparse inside individual blocks.

## 2. Proof

Fix \(k\) and enlarge \(D\) by zero. All intermediate shifts of a starting label are in the integer box \(S_k=[-Ck,Ck]^s\cap\mathbb Z^s\), of size \(N=O((1+k)^s)\). At a starting label \(\lambda\), it is enough to interpolate each heat as a polynomial in \(L\) on the energy list
\[
                          P(\lambda+\delta),\qquad \delta\in S_k .
\]
Unrealized labels need not be removed. They merely provide extra interpolation nodes. We count these polynomials **simultaneously** over starting labels, including all their possible collisions.

For \(x\in\mathbb R^s\) the \(O(N^2)\) differences \(P(x+\delta)-P(x+\delta')\) lie in the fixed-dimensional polynomial space of degree at most \(b-1\). The set of differences vanishing at a particular \(x\) is the intersection of this finite list with the linear span of the vanishing ones. Indeed any linear combination of the vanishing ones vanishes. Choosing a basis from the list uses at most \(\binom{s+b-1}{s}\) indices. Thus there are only polynomially many equality patterns. No estimate of a small nonzero gap is needed.

On each pattern choose one representative for each distinct value, writing \(p_i(x)=P(x+\delta_i)\), \(1\le i\le l\). Put \(D_*(x)=\prod_{i<j}(p_i(x)-p_j(x))\), nonzero on the pattern. For every listed time use the polynomial
\[
        H_a(x,z)=\sum_{i=1}^l e^{-t_a p_i(x)}
                         \frac{\prod_{j\ne i}(z-p_j(x))}
                              {\prod_{j\ne i}(p_i(x)-p_j(x))}.
\]
On inputs from \(H_\lambda\) replace each heat in a word of length at most \(k\) by \(H_a(\lambda,L)\). The outcome is exact by induction through the word, since the true intermediate vectors have only the allowed shifted labels. Crucially \(\lambda\) stays the **original** label for every replacement. There are no inserted spectral projections between the differential operators.

Expand the resulting product, bringing every scalar coefficient to the common denominator \(D_*(x)^k\), including words of shorter lengths. Numerators are linear combinations of
\[
             x^\alpha\exp\!\left(-\sum_{j=1}^{m} t_{a_j}
                                      P(x+\delta_{i_j})\right),
             \qquad |\alpha|\le C_b k (1+N)^2,\quad m\le k .
\]
The degree bound follows by clearing each denominator with one Vandermonde product. These functions span a space of polynomial dimension independent of the labels. Indeed the polynomial part has polynomially many monomials, and the entire exponent is specified by the finitely many integers
\[
             \sum_{j:a_j=a}(\delta_{i_j})^\beta,\qquad
                                 |\beta|\le b .
\]
Each of these integers has modulus at most \(C(1+k)^{b+1}\). This also works when the coefficients of \(P\) or the listed times are irrational.

It remains to count the possible differential operators on the right of these coefficients. If \(L\) has expression length at most \(q\) in the vector fields, there are at most \(qk N\) vector-field occurrences in an expanded word and at most \(k\) multipliers. Move all multipliers to the left by \(X M_f=M_f X+M_{X f}\). The coefficient functions are products of at most \(k\) members of \(F\), hence span a space of dimension at most \(\binom{k+\dim F}{\dim F}\). Order the remaining vector fields in a fixed basis by \(XY=YX+[X,Y]\). Every reordering error has one fewer factor. Thus ordered monomials through degree \(qkN\) span, giving at most \(\binom{qkN+\dim\mathfrak g}{\dim\mathfrak g}\) possibilities. This is the elementary spanning part of the enveloping algebra argument.

Each resulting term specifies a linear map on the algebraic sum of the blocks: on \(H_\lambda\) it is zero outside one equality pattern and within that pattern is one fixed differential operator applied to the input, times one of the scalar functions at \(\lambda\) divided by \(D_*(\lambda)^k\). All three lists, the patterns, the scalar functions and the differential operators, are polynomial in number. The individual terms need not be bounded maps. The original words are bounded, and restriction to the dense algebraic sum is injective on their span. Thus their operator span has polynomial dimension. Applying O7 on \(W=L^2(Y)\) proves the comparison conclusion. \(\square\)

## 3. Compact normal homogeneous manifolds

**Corollary O10H.** For every compact connected Lie group \(G\), closed subgroup \(H\), normal homogeneous metric on \(Y=G/H\), and finite complete band, every finite nonempty list admits a finite-dimensional Euclidean reversible positive semidefinite model through all positive-gap orders. For a nonconstant band, let \(J\supset H\) be the stabilizer of the band evaluation at the identity coset. The minimum is finite and at least \(\dim(G/J)+1\).

Use the harmonic analysis inputs in [NH §2](../dimensions_20261227/duality_max_multiplicities.md) and [the compact-group proof, §2](../dimensions_20261227/duality_max_groups.md). In the integral weight lattice of a maximal torus, every isotypic block has finite dimension and the Laplacian acts there by the quadratic \(P(\lambda)=Q(\lambda+\rho)-Q(\rho)\), including the central torus contribution. The finite tensor displacement of multiplication by a fixed representation gives the required finite list \(D\), without any multiplicity restriction.

For clarity, one proof of finite displacement uses the dominance inequalities. If \(V_\mu\) occurs in \(V_\lambda\otimes V_\sigma\), then \(\lambda+\sigma-\mu\) is a nonnegative sum of simple roots and the central characters add. Conversely \(V_\lambda\) occurs in \(V_\mu\otimes V_\sigma^*\), giving the opposite coordinate bound. In the real basis of simple roots the semisimple differences therefore stay in a bounded box as \(\sigma\) varies over the finite observed list. Integrality gives finitely many shifts. On a homogeneous quotient the product is an intertwiner, so only such components occur. Finally \(L\) is the negative sum of squares of the infinitesimal action fields in an invariant orthonormal Lie basis. These fields preserve the whole complete band because the action is isometric. This verifies the last hypothesis with \(F=V\). Apply O10 and the lower bound of NH at one of the listed times.

The earlier [one-sided representation](../equivalence_20261227b/homogeneous.md) gives a sharp dimension with an arbitrarily small violation of detailed balance, and the [restricted-face constructions](../equivalence_20261227b/homogeneous_exact.md) give true sharp reversible models in specific classes. O10H is an all-dimensional reversible existence statement for each finite list. It does not give the sharp upper \(\dim(G/J)+1\) in general, or a common model over an interval of times.

## 4. Commuting Casimir chains

There is a further Riemannian application beyond normal metrics. Suppose \(Y=G/H\) carries a smooth Riemannian metric whose Laplacian as an operator on functions is
\[
                      L=\sum_{j=1}^s a_j C_j,
\]
where \(G=G_1\supset G_2\supset\cdots\supset G_s\) are compact connected Lie groups, \(G\) acts transitively, and \(C_j\) is a quadratic Casimir of the infinitesimal \(G_j\) action with an invariant positive inner product on its Lie algebra. The coefficients need only be real, provided the formula really is the given Laplacian. This conditional formulation avoids assuming that an arbitrary formal sum has the Riemannian volume of the resulting symbol.

The finite \(G\)-type spaces in \(C^\infty(Y)\) decompose successively by restriction along the chain. Each level's entire isotypic projectors commute with all deeper levels' projectors since they commute with the whole subgroup being restricted. Thus the joint labels \((\lambda_1,\ldots,\lambda_s)\) are finite-rank blocks, carrying scalar quadratic energies. Their span is dense by Peter–Weyl and equivalence of the smooth volume with invariant volume on the compact space. More explicitly, the invariant probability is stationary for every \(C_j\), hence for \(L\). Simplicity of the stationary eigenvalue implies it equals the normalized metric volume, by integration against the smooth density ratio. This also gives orthogonality of all the blocks.

Only finitely many joint blocks contribute to any fixed complete finite band. Its \(G\)-span is finite-dimensional since each of its containing full \(G\)-types is finite-dimensional. Use that span for \(F\). For multiplication by an observed letter the finite tensor displacement argument applies **separately at each level** of the chain, using the finite \(G_j\)-types of \(F\) and the \(G_j\)-intertwining property of function multiplication. A joint block projection can be nonzero only if every separate coordinate displacement is permitted. Thus O10 proves reversible finite placement through all orders for these metrics as well.

The polynomial count of §2 in fact applies to words in which multiplication and a heat can occur as separate letters, or in which a finite set of heat kernels with such a joint polynomial dispersion use the same differential and labeling data. In the latter case use the union of the finitely many difference lists and one exponent-moment array for each chosen operator. The stochastic consequence above uses the finite-list formulation of O7 for one Riemannian Laplacian.
