# A local generator test on the extracted space

In [HR](recognition.md) it is unnecessary to compare the candidate kernel with a precomputed global Riemannian heat solution, or even to supply an intrinsic distance test. Here is a replacement using a finite embedding from the table and first and second short-time moments. The earlier tests of the entire word table remain in force. Finite order here only refers to the final operator check.

## 1. Conditions

Keep HR through the definition of \(B\) by maximizing fixed-curve coefficients. Give \(B\) the product topology of the selected curves and require compactness. Form \(k_t\) and \(f_i\) as in HR, requiring positive kernels and a continuous locally injective likelihood tuple. Discard the distance limit and the remaining tests of HR §3. Use the following instead.

* For some fixed rational \(s>0\), a finite tuple \(X\) of the functions \(c\mapsto k_s(c,e)\), \(e\in B\), embeds \(B\) as a closed connected smooth \(d\)-dimensional submanifold without boundary of \(\mathbb R^l\). Use this smooth structure, and replace \(X\) by the spherical embedding \(U=(X,1)/\sqrt{1+|X|^2}\). Require a probability \(\mu\) on \(B\) with full support satisfying
\[
 \int_B k_t(c,e)\,d\mu(e)=1,\qquad
 \int_B k_u(c,z)k_t(z,e)\,d\mu(z)=k_{u+t}(c,e).
\]
* Write \(P_t v(c)=\int k_t(c,e)v(e)\,d\mu(e)\) and \(Y=U(e)-U(c)\). For each entry of the following arrays require uniform convergence as rational \(t\downarrow0\), with expectation taken using this kernel from \(c\),
\[
 \frac{\mathbb E_c Y_i}{t}\to b_i(c),\qquad
 \frac{\mathbb E_c(Y_iY_j)}{2t}\to A_{ij}(c).
\]
* Require \(A\) smooth, positive definite on the tangent spaces of the spherical embedding and zero on the normal spaces. Use the induced Euclidean identification of covectors with tangent vectors to define the cometric by \(A\) on those tangent spaces. Write \(g\) for the resulting Riemannian metric. Require volume \(V\), probability volume \(\mu\), and \(b=\Delta_g U\) in the nonpositive Laplace convention.
* Retain the span and multiplication tests of HR with this \(\mu\).

**Theorem HL.** This gives another necessary and sufficient recognition test with all the conclusions of HR. The candidate metric is fixed by the first two increment moments on the one finite spherical embedding. In particular the recovered value of the metric has no ambiguity from choosing a different successful embedding.

**Proof.** In an actual smooth model the canonical base of [HI](canonical-base.md) has the indicated smooth embedding by finitely many kernel sections at any fixed positive time. Indeed their linear span separates points and tangent directions. Testing the sections against a Laplace eigenfunction of eigenvalue \(\lambda\) gives that function times the nonzero factor \(e^{-s\lambda}\). Smooth eigenfunction expansions approximate smooth functions in \(C^1\), for instance by applying elliptic estimates to spectral tails of every order. Thus a failure of either separation is impossible. Compactness of the unit tangent bundle selects finitely many sections giving an immersion. Compactness of the pairs outside a small neighborhood of the diagonal gives a further finite set for global injectivity. The one-point case is immediate. The heat generator identity on the functions \(U_i,U_i U_j\) gives the asserted first two moments and hence the canonical cometric by the product formula. The remaining conditions follow from HR.

Conversely the kernel is jointly continuous for each rational time by the product topology of the curves. The positive Markov contractions on continuous functions satisfy the semigroup identity. The second moment and uniform continuity of the inverse embedding give strong continuity at zero in the uniform norm. The contractions therefore extend uniquely from positive rational times to a strongly continuous semigroup. To exclude a jump contribution use the identity
\[
                 |Y|^4=4\big(U(c)\cdot Y\big)^2 .
\]
The radial vector \(U(c)\) is normal. Consequently \(\mathbb E_c|Y|^4/t\to0\) uniformly from the second moment alone. Taylor-expand a smooth extension \(v\) of a smooth function on the spherical submanifold. The remainder is at most \(\epsilon|Y|^2\) for sufficiently small \(|Y|\) and at most \(C_\epsilon|Y|^4\) elsewhere. Such extensions exist by local submanifold charts and a smooth partition of unity. It follows uniformly that
\[
 \lim_{t\downarrow0}\frac{P_t(v\circ U)-v\circ U}{t}
           =\sum_i b_i\,\partial_i v(U)
                +\sum_{ij}A_{ij}\partial_{ij}v(U)
           =\Delta_g(v\circ U).
\]
The rational-time limit suffices, by continuity at each positive time. Apply the generator equation to each Laplace eigenfunction. The scalar evolution there gives precisely the ordinary heat multiplier. Completeness and continuity identify the kernels everywhere at each positive rational time. This restores the heat test of HR, and hence the recovered distance and the whole conclusion. \(\square\)

## 2. One operator identity in place of all kernel compositions

Even the normalization, composition and density tests can be compressed. Keep compactness, the embedding, positive kernels and the metric and moment tests, writing the moments as integrals against \(k_t(c,e)\,d\mu(e)\). In their place require just the following identity of bounded operators on the reconstructed Hilbert space for one rational \(a>0\):
\[
             \int_B c_a\otimes c_a\,d\mu(c)=K^{2a}.              \tag{HL1}
\]
It is necessary in an actual model by the heat composition formula. In fact the multiplication test is required only for \(s=t=a\).

Indeed (HL1) defines an isometry \(J:\mathcal H\to L^2(B,\mu)\) by
\[
                 (J K^a v)(c)=\langle c_a,v\rangle.
\]
The defining domain is dense by injectivity. For arbitrary rational \(s>0\) the identity \(J K^s v=\langle c_s,v\rangle\) holds first for \(v\) in the range of \(K^a\) by the entrance identities, then by continuity since evaluation at \(s\) has bounded norm over the compact set of curves. Thus \(J\mathbf1=1\), since all section integrals in the Hilbert sense are one. Factoring at half time gives \(P_t=J K^t J^*\) with the stated kernel, by the definition of an adjoint. This implies normalization and composition in \(L^2\), hence pointwise by continuity and full support. The section span at \(a\) is dense by (HL1).

The strong continuity argument above now gives \(P_t\to1\) in the strong operator sense on \(L^2\), first on continuous functions. But \(K^t\) converges strongly to the identity by spectral calculus. Hence \(JJ^*=1\). The single-time matrix test on sections determines multiplication on that dense span. This proves the compressed version. In this version the global geometric test is a smooth embedded image together with the displayed local and operator conditions. Neither a predetermined state correspondence nor a heat equation solve on a guessed manifold is needed. The conditions are still infinite-data tests.
