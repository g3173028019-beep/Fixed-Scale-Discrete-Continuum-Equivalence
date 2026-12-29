# Exact reversibility for arbitrary symplectic ranks with coupled stabilizers

This is an application of [HF1–HF2](homogeneous_exact.md). The ranks of the symplectic factors, their number and the multiplicities of residual invariant tensors are unrestricted.

**Theorem HS.** Suppose a compact connected transitive group has a finite cover of the form
\[
       G=\mathbb T^q\times\prod_{i=1}^s Sp(n_i),\qquad n_i\ge2 ,
\]
and the inverse image of the stabilizer contains the standard product \(H=\prod_i Sp(n_i-1)\), where each factor fixes the first quaternionic coordinate line pointwise. Additional independent \(Sp(1)\) factors are allowed in \(G\), with their corresponding factors in \(H\) trivial. Use any normal homogeneous metric induced by an invariant inner product on its Lie algebra, normalized volume, a complete nonconstant finite cutoff, and strictly positive-gap stationary records of every length at a prescribed positive step.

Write \(d\) for the dimension of the separated quotient of the band, equivalently the exponent of its unit-step half-word ranks by [NH](../dimensions_20261227/duality_max_multiplicities.md). Then the exact reversible separated Euclidean dimensions at any fixed positive spacing are precisely \(n\ge d+1\), with the same full-lattice and graph-envelope conclusions as in [the preceding note](homogeneous_exact.md).

In particular the connected isotropy may include any closed connected subgroup of the residual product of \(Sp(1)\)'s and tori. For separating complete bands on the quotient by \(H\) times a diagonal \(Sp(1)\) on the first coordinates of the \(s\) factors, with no added torus,
\[
                d=\sum_{i=1}^s(4n_i-1)-3,\qquad
                     n_{\min}= \sum_{i=1}^s(4n_i-1)-2 .
\]
These are simultaneous quaternionic rotations across the factors. Such large separating cutoffs exist by \(C^1\) approximation of a smooth embedding by finite spectral expansions. For the quotient by \(H\) alone the corresponding dimensions are \(d=\sum_i(4n_i-1)\) and \(d+1\). A smaller cutoff can discard further directions, so its threshold must use the effective quotient.

## 1. The first two rows suffice

Use \(Sp(n)\) on the complex defining module \(V=\mathbb C^{2n}\) with its invariant alternating form. The dominant highest weights are weakly decreasing nonnegative integer tuples \((a_1,\ldots,a_n)\), with \(\omega_j=e_1+\cdots+e_j\). Write \(H_n=Sp(n-1)\). In the quotient \(Sp(n)/H_n\) of dimension \(4n-1\), \(\omega_1\) has two independent fixed vectors and \(\omega_2\) has at least one. Indeed the first symplectic two-plane is pointwise fixed, and its bivector and the complementary bivector are independent invariants in \(\Lambda^2 V=\mathbf1\oplus V_{\omega_2}\). The latter decomposition follows from the highest vector \(v_1\wedge v_2\) of two initial isotropic vectors and the dimension \(\binom{2n}2-1\) by Weyl's product. The root count for the first two nodes gives
\[
                 2+n^2-(n-2)^2+1=4n-1 .
\]
The second bound in HF1 is attained. Thus every representation with fixed vectors is supported on these two nodes, meaning exactly that it has at most two nonzero rows.

Under \(Sp(n)\downarrow Sp(1)\times Sp(n-1)\) this property persists on the second factor. To prove it without a branching formula, let \(\lambda=(a,b,0,\ldots)\). The product of \(a-b\) copies of \(v_1\) in the first symmetric algebra with \(b\) copies of \(v_1\otimes v_2-v_2\otimes v_1\) in the two symmetric algebras is a nonzero highest vector in \(\operatorname{Sym}^a V\otimes\operatorname{Sym}^b V\) of that weight. Restrict to \(Sp(n-1)\). Its defining module \(W\) occurs in \(V\) with an additional trivial two-plane. Therefore the lower constituents all occur in the polynomial algebra on two vectors of \(W\), by self-duality. Each such constituent has a nonzero evaluation functional on some ordered pair with nonzero alternating pairing: these pairs form a dense open set. Its stabilizer in the complex symplectic group is conjugate to \(Sp(2n-4,\mathbb C)\), acting on the symplectic complement of the spanned plane. Evaluation is invariant under that stabilizer. Here the compact representation extends to its complexification, and the polynomial constituent is preserved by it by complexifying the Lie algebra action. Conjugating the fixed functional and restricting to the compact form gives a nonzero \(Sp(n-2)\)-fixed functional for the lower constituent, hence a nonzero fixed vector by the Hilbert metric. The first paragraph at rank \(n-1\) proves the assertion, with rank one immediate.

## 2. The branching step on this face has multiplicity one

Use positive roots \(e_i\pm e_j\) for \(i<j\) and \(2e_i\), and let \(K=Sp(1)\times Sp(n-1)\) separate coordinate one. For \(I=\{1,2\}\) the only active positive rows missing from \(K\) are \(e_1\pm e_j,\ 2\le j\le n\). The common root columns include the full positive roots on indices \(3,\ldots,n\).

Apply the derivative test of [HF, Section 3](homogeneous_exact.md). Choose nonzero positive components of \(X\) at
\[
                e_1+e_2,\qquad e_1-e_2,\qquad e_1-e_3
\]
with the last omitted for \(n=2\), and add the compact conjugates. The chosen roots are independent and supply the corresponding Cartan pivots. The columns \(2e_3,\ e_3\pm e_j\) for \(4\le j\le n\), using \(2e_3\) whenever \(n\ge3\), add to \(e_1-e_3\) to give all remaining rows. There are no other contributions to those rows in these columns. This proves codimension zero in (HF1). In particular all needed first restrictions are multiplicity-free. The proof used the face restriction, which is why the count is independent of the size of \(n\). Iterate on \(Sp(n-1)\) using Section 1, resolving each \(Sp(1)\) by its weight lines.

## 3. Effective stabilizers and right invariant tensors

Take the full inverse image \(J\) in \(G\) of the stabilizer of evaluation on the given band. Then \(H\subset J^\circ\) by connectedness. We first work on \(G/J^\circ\) and pass to \(G/J\) by the finite pullback construction of [SF](../dimensions_20261227/duality_max_frame.md). These spaces have the same dimension \(d\).

In the \(i\)-th simple algebra with \(n_i\ge2\), split off the diagonal subalgebra
\[
                 \mathfrak{sp}(1)_i+\mathfrak{sp}(n_i-1)
\]
and denote the off-diagonal space by \(D_i\). Under \(H\), \(D_i\) is the irreducible real defining quaternionic module of the \(i\)-th factor. Irreducibility follows from transitivity on its unit sphere. The different \(D_i\)'s are inequivalent since different factors act nontrivially. The remaining part of the orthogonal complement of \(\operatorname{Lie}H\) consists of trivial \(H\)-modules, including the independent tori and extra \(Sp(1)\)'s. Thus a subalgebra containing \(\operatorname{Lie}H\) must contain \(D_i\) whenever its projection there is nonzero. The brackets then supply \(\mathfrak{sp}(1)_i\): the first block of the bracket of off-diagonal columns \(z,w\) is \(-z^*w+w^*z\), spanning all imaginary quaternions. The other diagonal block is already in \(\operatorname{Lie}H\). Therefore in this case the entire \(i\)-th ideal is in the subalgebra.

Discard every such collapsed ideal from the transitive presentation. On the remaining factors \(J^\circ=H L\), with \(L\) connected closed in the product \(K_*\) of the residual first \(Sp(1)\)'s, all independent \(Sp(1)\)'s and the torus. Indeed the remaining Lie algebra lies inside that of the direct product \(H\times K_*\), so the connected group is contained there. It contains \(H\), and its projection onto \(K_*\) is compact and connected. This proves the assertion at group level.

Now choose the full chain of Section 2 on the left. On the right retain, at each first split, only copies with trivial \(Sp(n_i-1)\) type. Each such copy is an actual \(Sp(1)\) module. The combined problem of \(L\)-fixed vectors is exactly the residual product in [BR1](../dimensions_20261227/duality_max_branching.md). For clarity, each simple ideal of \(\operatorname{Lie} L\) projects isomorphically onto the \(\mathfrak{sp}(1)\) factors where it has nonzero projection, and distinct simple ideals have disjoint such supports. The abelian center has trivial projection on these supports and lies in chosen circles elsewhere, together with the torus. After conjugation the simple components are diagonal copies of \(Sp(1)\). For each diagonal block use successive two-factor Clebsch–Gordan restrictions and end at total weight zero. At the remaining factors use weight lines and retain characters trivial on the center of \(L\). This yields orthogonal lines on the invariant space. The labels add by the Clebsch–Gordan triangle inequalities, parity and linear torus conditions. Every intermediate degree is an isotypic label of a subgroup acting diagonally on the indicated prefix, hence has bounded displacement in each fixed tensor product.

The resulting arrays, including the residual labels, have exactly the properties proved in [HF, Section 2](homogeneous_exact.md). The count takes place on \(G/J^\circ\), so no overcount of its dimension occurs from the auxiliary first \(Sp(1)\) factors. Passing to \(G/J\), SF supplies the reversible upper and NH the sharp lower. This proves HS. \(\square\)

## 4. A limitation of direct dilation

The use of orthogonal branching in these examples also distinguishes the present proof from one possible way of trying to convert [the original one-sided law](homogeneous.md). Fix the latter law exactly as constructed there, including its exponentially scaled high maps, and suppose a reversible comparison for its full record has propagated half-word columns \(\widehat r_w\). Denote the original propagated columns by \(r_w\). There is no **bounded linear map** \(S\) satisfying \(Sr_w=\widehat r_w\) for all \(w\). In particular, a refinement that lifts all the original conditional futures by a single pullback or uniformly bounded operator cannot serve.

Indeed finite half words span each fixed isotypic block on the effective continuum. For normalized vectors \(v_\lambda\) in blocks tending to infinity, take finite linear combinations representing them. Their reversible columns have norm exactly one by the forced Gram matrix. Their original columns have norms at most \(e^{-k_\lambda}\), for \(k_\lambda=1+\|\lambda\|\), since the synthesis on the tail is isometric and the high coordinate maps have these upper bounds. Applying \(S\) gives a contradiction. Also an isometric compression of a self-adjoint step cannot equal the entire one-sided step, which is not self-adjoint by this same argument. This does not exclude a new reversible representation of the measured words, nor an averaging map in the reverse direction only. No general no-go statement for all dilations is implied.
