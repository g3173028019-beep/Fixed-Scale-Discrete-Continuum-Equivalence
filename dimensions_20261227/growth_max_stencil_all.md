# Common exposed moves for every positive flat quadratic form

27 December 2026. This removes the rational-shape hypothesis in [GU9](growth_max_uniform_rows.md). We use the uniform bound on nondegenerate solutions in finite-rank multiplicative groups, together with interpolation on a sublattice selected by the heat form. The sublattice need not have the full dimension of a real orthogonal complement.

## 1. Statement

**Theorem GA.** Let \(D\) be any real symmetric positive definite form on \(\mathbb R^d\), \(Q(p)=D(p,p)\), and \(K\chi_p=e^{-Q(p)}\chi_p\) on the Haar torus. Compare the unit and both real coordinates of a character basis at every positive-gap word, at the one fixed step, with a countable stationary reversible chain of positive masses and bounded probes, as in [C6](../reconstruction_20261226/dimension_count_flat.md). On \(a\mathbb Z^{d+1}\) with bounded jumps, **no common exposed displacement exists**. In particular a nontrivial finite displacement set present at every site is impossible. There is no algebraicity, rationality, smoothness, finite-alphabet or rate-floor hypothesis.

Since \(n\le d\) is excluded by C6, the first possible dimension for a homogeneous set of allowed displacements is \(d+2\), attained by [GB](growth_max_stencil_box.md). A chain on **variable** longer displacements, with all nearest-neighbor edges, nonzero probabilities uniformly bounded below, and comparable masses in dimension \(d+1\), exists by [GU](growth_max_uniform.md). For four independent first phases the common-stencil threshold is six, for every flat shape. The proof below also gives a restriction on Fourier support for arbitrary uniform polynomial growth envelopes.

## 2. A lattice rank attached to a slice

For a rational real subspace \(V\subset\mathbb R^d\), write
\[
   V_{\mathbb Z}=V\cap\mathbb Z^d,\qquad
   L(V)=\{s\in\mathbb Z^d:D(s,V)=0\},\qquad
   h(V)=d-\operatorname{rank}_{\mathbb Z}L(V).
\]
Since \(D\) is positive definite, \(\dim V\le h(V)\le d\). Equality with \(\dim V\) holds precisely when the real \(D\)-orthogonal complement of \(V\) is a rational subspace. For example, a rational line can have \(h(V)=d\). The row restriction to a slice means its coefficients on \(p_0+V_{\mathbb Z}\), \(p_0\in\mathbb Z^d\). All estimates for a fixed direction \(V\) will be uniform in the offset \(p_0\) and the site.

**Lemma GA1.** Put \(h=h(V)\), \(\ell=d-h\), and fix any finite \(C_0\). For large integer \(R\), one can use \(cR^\ell\) distinct endpoint shifts \(u\in L(V)\) of length \(O_V(R)\) and any exponent \(s\in\mathbb Z^d\) of sup-norm at most \(C_0R^2\). At each common integer time \(A R\le t\le(A+1)R\), with a sufficiently large fixed \(A=A(V,C_0)\), the row span in the support ball of radius \(t\) about \(x\) contains a vector whose coefficients on the test slice \(p_0+V_{\mathbb Z}+u\), after removing the translation \(u\), are
\[
              \widehat h_x(p)\,\exp[-tQ(p)-2D(p,s)],
                       \qquad p\in p_0+V_{\mathbb Z},              \tag{93}
\]
and whose coefficients on every other listed test slice vanish.

**Proof.** Choose an integral basis \(b_1,\ldots,b_\ell\) of \(L(V)\) and let \(B\) be the matrix with these columns. Use \(u=Bj\), \(0\le j_i\le R\). When \(\ell=0\), take just \(u=0\). The shifted slices are pairwise disjoint by \(V\cap L(V)=\{0\}\). On \(p=p_0+v+Bk\), \(v\in V_{\mathbb Z}\), \(|k|_\infty\le R\), the functions with exponent \(-Bm\), \(|m|_\infty\le R\), evaluate as
\[
       e^{2D(p,Bm)}
          =e^{2D(p_0,Bm)}\, e^{2D(Bk,Bm)} .
\]
After removing the nonzero scalar per column, this interpolation matrix is strictly positive definite. Indeed the \(Bk\) are distinct; the expansion of the exponential in powers of the inner product gives a sum of nonnegative tensor-power Gram matrices. A null vector annihilates all polynomial evaluations at those finitely many points and must vanish. Thus a linear combination selects \(k=0\) with value 1 and vanishes at every other such \(k\), independently of the offset \(v\). Multiply by the desired monomial of exponent \(s\). The total exponents are \(O_{V,C_0}(R^2)\).

Use the zero-endpoint and zero-weighted-sum blocks of C6, equation (3) and its two schedules, with radii enlarged by fixed factors to cover this exponent box and the chosen shifts. Pad by initial pure heat steps in the application order. All words can have the same length \(t\) in the indicated interval. On testing the translate by \(u'\), the unshifted input is \(p_0+v+u'-u\); the selector just constructed vanishes unless \(u=u'\). This proves (93). \(\square\)

The important point is that no interpolation is attempted on all real normal coordinates to a slice. Only the discrete differences of the tested shifts have to be distinguished, regardless of the irrational entries of \(D\).

## 3. From a finite dependence to lower-rank slices

The external input is the theorem of Evertse, Schlickewei and Schmidt, [*Linear equations in variables which lie in a multiplicative group*, Annals of Mathematics 155 (2002), 807–836](https://annals.math.princeton.edu/2002/155-3/p04), [Theorem 1.1, p. 808](https://arxiv.org/pdf/math/0409604#page=2). We use its following consequence over \(\mathbb C\): a linear equation \(\sum_{i=1}^m a_i x_i=1\) with nonzero coefficients has a bounded number of solutions with no vanishing nonempty subsum on the left, in a subgroup of \((\mathbb C^\times)^m\) of rank at most \(r\). The bound depends on \(m,r\) alone. For one variable it is immediate. We do not count degenerate solutions by this assertion.

**Lemma GA2.** Suppose the uniform support-ball growth is \(o(R^{d+h})\), where \(h=h(V)>0\). On any slice of direction \(V\), the row support is contained in a uniformly bounded union of slices of directions \(V'\subset V\) with
\[
                          h(V')\le h(V)-1 .
\]
The possible rational directions \(V'\) come from a fixed finite list, independent of the row and offset.

**Proof.** Choose integral \(s_1,\ldots,s_h\) independent modulo \(L(V)\) over \(\mathbb Q\), which exists by the definition of rank. In GA1 use \(s=\sum_{i=1}^h k_i s_i\), \(0\le k_i\le R^2\), and a single time \(t=AR\). The number of vectors is of order
\[
                      R^{d-h}R^{2h}=R^{d+h}.
\]
At one fixed \(R\) sufficiently large they are linearly dependent by the growth bound. Restrict to a tested slice with nonzero coefficients in this dependence. By GA1 the other shifts have disappeared. Strip off the common translation and cancel \(\widehat h_x(p)e^{-tQ(p)}\) at every occupied \(p\) on the original slice. This gives
\[
                \sum_{k\in I} a_k e^{-2D(p,s(k))}=0,              \tag{94}
\]
where \(I\) is a nonempty subset of the fixed box, \(a_k\ne0\), and the exponents \(s(k)\) are distinct modulo \(L(V)\). A singleton \(I\) implies an empty support.

At any occupied point choose a minimal nonempty vanishing subsum \(J\subset I\). Its size is at least two. Pick \(k_0\in J\). Write \(p=p_0+v\), \(v\in V_{\mathbb Z}\), and divide the subsum by minus the term at \(k_0\). Absorbing the fixed offset into the coefficients gives
\[
       \sum_{k\in J\setminus\{k_0\}} c_k x_k=1,\qquad
            x_k=e^{-2D(v,s(k)-s(k_0))}.
\]
The tuple \(x\) belongs to the image of \(V_{\mathbb Z}\) under a multiplicative homomorphism, a group of rank at most \(\dim V\). Minimality makes the solution nondegenerate, so the cited theorem bounds the number of **tuples**, uniformly in the coefficients and \(p_0\). This use is valid for real exponents and complex coefficients without algebraicity assumptions. There are only finitely many choices of \(I,J,k_0\) within the fixed box.

For one such tuple its nonempty fiber in \(V_{\mathbb Z}\) is a translate of
\[
        H=\{v\in V_{\mathbb Z}:
             D(v,s(k)-s(k_0))=0\text{ for every } k\in J\}.
\]
Here the real exponential is injective. Let \(V'=\operatorname{span}_{\mathbb R} H\), a rational subspace of \(V\). The lattice \(L(V')\) contains \(L(V)\) and the nonzero differences of this subsum. At least one such difference is independent over \(\mathbb Q\) of \(L(V)\), since that lattice is saturated and the original exponents were chosen independent modulo it. Thus \(h(V')\le h-1\). These subspaces depend only on the fixed exponent differences and \(V\), not on the tuple values. This proves the claim. \(\square\)

**Corollary GA3.** If \(0\le s<d\) is integral and \(\sup_x |B_R(x)|=o(R^{d+s+1})\), each row support is contained in a uniformly bounded union of affine lattice slices of rational directions satisfying \(h(V)\le s\), taken from a fixed finite list of directions. Indeed start at \(V=\mathbb R^d\) and iterate GA2 for \(h>s\). The finite branching and strictly decreasing integer \(h\) make the bound uniform. At \(s=1\) every nonzero direction is a rational line whose entire real \(D\)-orthogonal complement is rational. If there is no such line, every row has uniformly bounded total support already at this step.

## 4. The remaining lines and the stencil obstruction

Assume the common exposed jump condition (79) of [GU6](growth_max_uniform_stencil.md) on \(a\mathbb Z^{d+1}\). The growth is \(O(R^{d+1})\). When \(d>1\) apply GA3 with \(s=1\); when \(d=1\) take the unique line of all integer frequencies directly. It remains to treat any one of the finitely many directions with \(h(V)=\dim V=1\).

Let \(v\) be its primitive integral generator. On the line \(p=p_0+jv\), use \(s=lv\) in GA1. Put \(\eta=e^{-Q(v)}\) and \(\xi=e^{-2D(p_0,v)}>0\). Up to a removable scalar independent of \(j\), (93) reads
\[
                   a_j\,\eta^{t j^2+2lj}\xi^{tj},
                       \qquad a_j=\widehat h_x(p_0+jv).
\]
There are order \(R^{d-1}\) distinct tested shifts in GA1. By (80) and the telescoping argument in GU9 §4, the span of \((\zeta_v(x)-\chi_v)h_x\) over each lattice cube of radius \(O(R)\) has dimension \(O_v(R^d)\). Thus the polynomial-coefficient dependence (86) in \(\chi_v\) holds as soon as the number of vectors exceeds that bound. Its degrees are bounded in terms of the chosen \(R\) and the fixed chain. Multiplication by \(\chi_v\) does not mix the tested translates of the line.

Use \(t=AR_0\), \(0\le l\le R_0^2\) at a first large scale \(R_0\), and then all \(AR\le t\le(A+1)R,\ 0\le l\le R\) at a much larger fixed scale \(R\). In each case the vector count is of order \(R_0^{d+1}\) or \(R^{d+1}\), respectively. These are exactly the two polynomial relations of [GU8, §§2–3](growth_max_uniform_rows.md). Their variables are \(X=\eta^j,\ Y=\eta^{j^2}\xi^j\). On replacing \(j\) by \(j-i\), \(Y\) gains the factor \(\eta^{i^2}\xi^{-i}X^{-2i}\). This changes no exponent bounds or slope comparison in (90). The determinant obtained there is nonzero with bounded degrees independent of \(\xi\), and its exponential-polynomial zero bound is uniform because different powers of \(Y\) have distinct quadratic coefficients and equal powers with different powers of \(X\) have distinct linear coefficients. Consequently each line contains only a uniformly bounded number of occupied points.

The whole row therefore has uniformly bounded support, contradicting the slab incidence argument of GU6 §1.3. This proves GA. \(\square\)

**Verification boundary.** Lemma GA2 invokes the uniform, coefficient-independent finite-rank theorem above. The remainder uses the interpolation, elimination and incidence proofs in the named local notes. For rational metric shape the elementary proof of GU9 avoids the external finite-rank result.
