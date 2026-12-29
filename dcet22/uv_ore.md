# QV. The division ring seen on high energy levels

## 1. Setup and main conclusions

Use the real reached space of the [DCET 2.1 protocol](../dcet21/README.md), then complexify. The complete centered band generators are \(M_p\), multiplication by real eigenfunctions, and \(L\) is the nonnegative Laplacian. Put \(R=\mathbb C\langle L,M_1,\ldots,M_b\rangle\), acting on finite reached spectral sums. Assume maximal gradient-algebra rank \(d\) at one point. Assume first uniformly bounded reached energy valence, as in [V](../dcet21/lead_valence.md). The extension to bounded-rank resolutions of unbounded energy spaces is specified in Section 5. In the initial setting no multiplicity bound is needed until explicitly invoked. All conclusions concern exact algebraic equalities at the given fixed geometry and time scales.

**Theorem QV.** The following hold.

1. The algebra \(R\) is an Ore domain of growth of order \(k^{2d}\). Its division ring of fractions \(D\) embeds faithfully into finite matrices on growing projected-word filtrations modulo errors of rank of vanishing relative density. Write \(C=\{a\in D:[L,a]=0\}\).
2. For every fixed \(P\in R\), the infinite sequence \((\operatorname{ad}_L^jP)_{j\ge0}\) satisfies a finite exact **right** linear recurrence over \(C\), and a finite left one. The length on the right is at most a common bound for the number of output energies of \(P\) on an input basis, and similarly on the left for \(P^*\). The initial version uses a uniform count for the entire input energy. Section 5 gives the version using bounded-valence resolution ranges.
3. When the reached energy dimensions are bounded, \(C\) is commutative. All its leading rational differential symbols Poisson commute in the local cotangent field. The matrix representations in part 1 of every \(a\in C\) can be taken block diagonal over the exact energy levels modulo errors of **vanishing relative rank**, with no eigenvalue spacing, size or inverse norm condition.
4. In the same bounded-multiplicity case, under the additional commuting-operator hypothesis (VH1) of [VH](uv_holonomic.md), every finite-length differential word span \(R_k\) satisfies
\[
                      k^d\lesssim \dim_C R_k C
                                   \lesssim (1+k)^d .            \tag{QV1}
\]
The proof is in [VH Section 6](uv_holonomic.md). Only the upper estimate needs the additional commuting-operator hypothesis.

The high-energy representations in these statements serve to prove algebraic identities. They do not represent limits of microscopic spacings or approximations used in the requested equality.

## 2. The differential algebra and negligible kernel dimensions

By [V](../dcet21/lead_valence.md) the reached space has a full-rank patch with Nash coordinate functions \(u_i\) in the gradient algebra, Nash inverse metric entries \(g^{ij}\), Nash letters and Nash differential operator \(L\). Multiplications by the \(u_i\) belong to \(R\) by the double commutator formula. Coefficients of all differential words can be counted in a fixed finite algebraic extension of \(\mathbb C(u_1,\ldots,u_d)\), using the coefficient filtration of V Section 4. That section's estimate **before** eliminating the energy equation gives
\[
                       \dim_{\mathbb C}R_k\le C(1+k)^{2d}.
\]
There are \(O((1+k)^d)\) derivative indices through order \(2k\), with coefficients in a space of dimension \(O((1+k)^d)\). Restriction to the patch is faithful as a differential expression. Indeed an expression vanishing there on all finite spectral vectors vanishes there on polynomials in the \(u_i\), which permit arbitrary finite jets at any interior point. A zero differential expression on that patch kills each finite reached spectral sum globally by the finite output property and unique continuation. The nonzero leading symbols of the generators \(u_i\) and \([L,u_i]\) are algebraically independent, since the latter are a nonsingular linear transformation of cotangent coordinates with inverse metric coefficients, up to the factor \(-2\). Their ordered monomials have linearly independent leading symbols within each order, proving the matching lower bound.

The scalar leading symbol of a product is the product of the symbols, with analytic coefficients on a connected regular patch. Thus \(R\) is a domain. Two nonzero elements have a common nonzero right multiple. Otherwise the dimensions of the sum of their right products with \(R_k\) would give \(\dim R_{k+l}\ge2\dim R_k\) for a fixed \(l\) and every \(k\), contradicting polynomial growth. The same argument works on the left. The ordinary [Ore fraction construction](https://math.univ-lyon1.fr/~iohara/Doc/GK-conj.pdf#page=7) therefore gives \(D\). Differential order on fractions is the difference of the orders, and leading symbol is the quotient of symbols, by passing to common denominators. In particular every nonzero fraction has integral order and scalar rational leading symbol. Commutators reduce the sum of orders by at least one, also on fractions by the inverse rule \([A,B^{-1}]=-B^{-1}[A,B]B^{-1}\). The first-order drop symbol is the Poisson bracket in the real derivative convention, up to the fixed choice of sign. The algebraic extension of the coordinate field is kept throughout.

For a spectral radius \(r>1\), let \(V_r\) be the reached space of energies at most \(r^2\), with spectral projection \(P_r\) and \(n_r=\dim V_r\asymp r^d\) by [AQ](../dcet21/lead_analytic.md), Section 5. For every nonzero \(A\in R\),
\[
                        \dim(\ker A\cap V_r)=O_A(r^{d-1}).       \tag{QV2}
\]
Here is an elementary local proof. The cover in AQ is compact analytic, and the spectral functions are real analytic on it. Choose a point and a coordinate direction for which the leading pure \(\partial_d^m\) coefficient of \(A\) is nonzero, where \(m\) is its differential order. For order zero the kernel is trivial by unique continuation. For positive order, all spatial jets through order \(J\) of a solution of \(Af=0\) at that point are determined by derivatives through \(J\) of \(\partial_d\)-exponent below \(m\). Indeed solve for \(\partial_d^m f\) near the point and differentiate. At equal total order all remaining terms have smaller last exponent, and derivatives falling on coefficients cost lower total order. The resulting number of independent jet entries is \(O_A((1+J)^{d-1})\).

For finite spectral sums we need a uniform order of vanishing \(O(r)\). For completeness, on a compact analytic Riemannian manifold this follows from analytic continuation of the harmonic extension
\[
                U(x,t)=\sum_{\lambda\le r^2}
                          \cosh(\sqrt\lambda\,t)\Pi_\lambda f(x).
\]
Indeed \(U\) solves the elliptic equation \((\partial_t^2-L)U=0\). A fixed finite cover of a compact slab by balls, with interior analytic derivative estimates for this fixed elliptic equation, bounds the holomorphic extension on fixed smaller balls by \(Ce^{Cr}\|f\|_2\). One may instead apply the standard analytic eigenfunction extension estimate to each term and sum by Cauchy–Schwarz and Weyl counting. We give the propagation argument below. For the cited estimate see [Zelditch, Proposition 14.7](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=361), using the square root of the Laplace eigenvalue as the frequency.



Normalize \(\|f\|_2=1\). Put \(B=Ce^{Cr}\) for the common holomorphic supremum. Vanishing of all derivatives through order \(J\) at the selected point implies \(|f|\le B\,2^{-J-1}\) throughout the complex ball of half radius, by the Schwarz lemma along each complex line. Along a finite chain of overlapping balls these estimates propagate by the three-circle inequality on lines, with fixed intermediate radii. More precisely take real centers with holomorphic exponential-coordinate balls of a fixed small radius on which the original bound \(B\) holds. By compactness and analytic dependence, any sufficiently close center's quarter-radius ball is inside the preceding half-radius ball. From a quarter-radius bound \(B\,2^{-q}\) the new half-radius estimate is \(B\,2^{-q/2}\) by the three-circle inequality. A fixed number of such steps, independent of \(r\), reaches every real point by compactness and connectedness. Thus \(1\le\|f\|_\infty\le B\,2^{-cJ}\), giving \(J\le C'(1+r)\) for nonzero \(f\). This proves (QV2).

## 3. Algebraic spectral truncation, with no norm estimates

The compression \(P_r A P_r\) of a differential word must respect products modulo small rank. The difficult term is spectral leakage. We avoid any band-limitation assumption in **energy size** by first using a word filtration.

Put \(F_m=R_m 1\). These spaces have dimension comparable to \((1+m)^d\) by V. They are not generally spectral subspaces. Instead take \(W_m\) to be the span of all products of at most \(m\) projected multiplications starting at the unit. Then \(W_m\) is split by energy, its union is all finite reached sums, and \(c m^d\le\dim W_m\le C m^d\), by V. Also \(R_k W_m\subset W_{m+k}\). There is a sequence \(m_j\to\infty\) on which
\[
                    (\dim W_{m_j+l}-\dim W_{m_j})/\dim W_{m_j}
                        \longrightarrow0
\]
for each fixed \(l\). For example choose \(m_j\) between \(j^2\) and \(2j^2\) by averaging relative increments over disjoint blocks of length \(j\). Their product is bounded independently of \(j\). We need injectivity modulo small rank on these subspaces, not just on \(V_r\).

**A uniform vanishing-order bound on the word spaces.** The stronger condition \(\operatorname{ord}_x u\le C_x(1+m)\) for nonzero \(u\in W_m\) holds on a suitable fixed rank patch. Indeed V gives a finite algebraic coefficient field over \(\mathbb C(u_1,\ldots,u_d)\) and a fixed denominator polynomial \(P\). Every element of \(W_m\) is a combination of at most \(O(m)\)-length differential words on the unit, since projections have uniformly bounded interpolation cost at the consecutive source energies. Thus on the patch it belongs to
\[
       P^{-C m}\sum_{i=1}^b b_i\,\mathbb C[u_1,\ldots,u_d]_{\le C'm}
\]
with \(b_i\) a fixed field basis. The determinant of multiplication by this element on the coefficient field is its nonzero field norm. Its numerator after clearing denominators is a polynomial of degree \(O(1+m)\), by the fixed multiplication table of the basis. Work on a smaller ball off the fixed denominators and discriminants. All conjugate branch functions there are holomorphic after shrinking, so the order of the norm bounds the order of the given element from above. The norm has order \(O(1+m)\) by the polynomial degree bound. The chosen patch can intersect the principal nonvanishing patch of any given nonzero differential operator. The jet argument for (QV2) now proves
\[
                      \dim(\ker A\cap W_m)=O_A((1+m)^{d-1}).
                                                               \tag{QV3}
\]
This proof of (QV3) has no reliance on analytic continuation estimates for arbitrary individual eigenfunctions. It uses the controlled complexity of the entire measured word space.

Write \(P_j\) now for the orthogonal projection onto \(W_{m_j}\), \(n_j=\dim W_{m_j}\) and \([A]_j=P_j A|_{W_{m_j}}\). By the boundary estimate
\[
             \operatorname{rank}([AB]_j-[A]_j[B]_j)=o(n_j).
\]
The kernel dimension of \([A]_j\) for \(A\ne0\) is \(o(n_j)\) by (QV3) and the same boundary estimate. Thus \(R\) embeds as a subring of the product of these matrix rings modulo the ideal of sequences of relative rank tending to zero, with every nonzero element invertible there. Indeed take any generalized inverse on a chosen complement of the kernel and cokernel. The fraction ring \(D\) embeds by the universal property of the Ore localization. No matrix-norm estimate, spectral gap or extension of an unbounded operator to all of \(L^2\) is used.



## 4. The exact recurrence and the centralizer

Write \(\partial(P)=[L,P]\) on \(D\). Suppose that each eigenspace has a basis of input vectors \(v\) for which \(P v\) uses at most \(K\) output energies. In the truncations \(W_{m_j}\) one needs this hypothesis on a basis of each **intersection** \(W_{m_j}\cap H_\lambda\). It holds automatically if the entire \(H_\lambda\) has at most \(K\) outputs, and in the bounded-valence setting every fixed differential word combination has such a finite bound. Section 5 supplies the required spanning condition on the filtered spaces in the resolution case.

For each integer \(l\), the matrix
\[
             (\partial^{a+b}P)_{0\le a,b\le l}                   \tag{QV4}
\]
has rank at most \(K\) over \(D\). On a basis vector at \(\lambda\), the corresponding \(l+1\) input columns in the compressed matrix have outputs lying in the span of the at most \(K\) vectors
\[
                    \big((\mu-\lambda)^a P_j\Pi_\mu P v
                                                 \big)_{a=0}^l .
\]
The full rank is at most \(K n_j\). Over a division ring any matrix is reduced to a diagonal matrix of ones and zeros by invertible left and right factors. The rank of its matrix representations, divided by \(n_j\), must therefore tend to its division-ring rank. This is because the factors are invertible modulo vanishing relative rank and the identity has full normalized rank. This proves (QV4).

The infinite columns of (QV4) therefore span a right \(D\)-space of dimension at most \(K\). Independence of any finite tuple would be witnessed by a finite row set since the right kernels for finite sets of equations live in a fixed finite-dimensional coefficient space. Let the first \(h\) columns be independent and the next dependent, \(h\le K\). Then
\[
                      \partial^{a+h}P
                           =\sum_{b<h}(\partial^{a+b}P)c_b
                                \qquad(a\ge0).
\]
Differentiate this equation and subtract its shift in \(a\). The independent columns give \(\partial c_b=0\) for all \(b\). Thus \(c_b\in C\). For the left recurrence use the adjoint on the complex differential algebra, or the analogous row argument. This is a recurrence of actual operators in the fraction ring. It supplies no uniform information on its denominators at exceptional input eigenvectors.

**The centralizer acts within energies modulo negligible rank.** Let \(X\in C\) and write \(X=B^{-1}A\) for \(A,B\in R,\ B\ne0\). In the truncations, using the letters of the elements as shorthand for their matrices, we have
\[
                   B L^q X=A L^q
                     \qquad(0\le q<K)
\]
modulo \(o(n_j)\) rank. Take \(K\) large enough to contain, for every output basis row, the union of initial energies occurring in the rows of \(A,B\). Such \(K\) exists by whole-level bounded valence for their adjoints, and we use orthonormal bases adapted to the energy splitting of \(W_{m_j}\). Stack the \(K\) equations. For each output row separately apply the left inverse of the finite matrix \((\lambda^q)\) on its occurring list of distinct energies. The resulting equations are
\[
                      B_{i\lambda} X=A_{i\lambda},
\]
with row \(i\) split according to the energies of its input columns. Their **total** error in rank is \(o(n_j)\) because the inverse acts by multiplication on the left of the single stacked matrix, with no norm estimate needed. The split matrix of \(B\) is block diagonal in the input energies and has kernel contained in that of the original \(B\), hence of dimension \(o(n_j)\). Applying generalized left inverses separately on each block recovers \(X\) up to \(o(n_j)\) rank as a block-diagonal matrix. This proves the assertion even for arbitrarily close levels.

When \(\dim H_\lambda\le m\), the ring \(C\) therefore satisfies the alternating polynomial identity
\[
          \sum_{\sigma\in S_l}\operatorname{sgn}(\sigma)
                     x_{\sigma(1)} y_1 x_{\sigma(2)}
                     \cdots y_{l-1} x_{\sigma(l)}=0,\qquad l=m^2+1 .
\]
Indeed each represented diagonal block has vector-space dimension at most \(m^2\), and the expression is multilinear alternating in the \(x_i\)'s. For clarity here is an elementary argument that this implies \(\dim_{Z(C)} C\le m^2\). On the vector space of \(C\) over its center, the algebra of sums of maps \(u\mapsto a u b\), \(a,b\in C\), can prescribe arbitrary outputs on any finite linearly independent list. To prove this, use induction on list length. If all such maps vanishing on the first \(h-1\) elements vanish also on the last, its output is a well-defined additive linear function of the first \(h-1\) outputs and commutes with every left and right multiplication on these outputs. By the induction hypothesis all tuples occur. Each summand of that function on one coordinate is then multiplication by a central scalar, giving a forbidden dependence of the original list by the identity map. Otherwise one can adjust the final output arbitrarily while preserving the others, completing the induction. Given \(l\) independent \(x_i\)'s, choose \(l\) such maps \(F_j\) with \(F_j(x_i)=\delta_{ji}\). Then \(\sum_\sigma\operatorname{sgn}(\sigma)\prod_j F_j(x_{\sigma(j)})=1\), contradicting the displayed identity after expansion. This proves the bound.



We give the last step of commutativity explicitly. Each \(x\in C\) has an irreducible minimal polynomial \(p\) over \(Z(C)\) since \(C\) is a division ring of finite central dimension. It splits into linear factors **inside** \(C[t]\), \(t\) central, whose roots are all conjugate to \(x\). Indeed factor off \(t-x\) on the right. If \(p=q f\) and the right part already split off has degree less than \(\deg p\), one needs a conjugate \(y\) of \(x\) with \(f(y)\ne0\) in right evaluation. Such a conjugate exists. Otherwise writing \(f=\sum f_i t^i\) gives \(\sum f_i a x^i=0\) for every \(a\in C\). By inserting arbitrary values of \(a\), multiplying the equations on the right and summing, one obtains \(\sum f_i F(x^i)=0\) for every sum of maps \(F(u)=\sum b_j u c_j\) by taking \(a=b_j\) and multiplying on the right by \(c_j\). The interpolation property just proved and independence of \(1,x,\ldots,x^{\deg f}\) over the center contradict monicity of \(f\). For the chosen \(y\), right evaluation now gives \(0=p(y)=q(f(y)y f(y)^{-1})f(y)\). This supplies the next right linear factor of \(q\) and proves the assertion by induction.

All conjugates of a nonzero element \(x\) have the same order and leading symbol in \(D\). The sum of the conjugates in this factorization is therefore nonzero, since it has principal symbol \((\deg p)\sigma(x)\) in characteristic zero. This sum is minus the coefficient of \(t^{\deg p-1}\) of \(p\). Hence the \(Z(C)\)-linear trace of left multiplication by \(x\) is nonzero for every \(x\ne0\). Indeed the characteristic polynomial is a positive power of \(p\), by considering \(C\) as a left vector space over \(Z(C)[x]\). A commutator has trace zero. Thus every commutator in \(C\) vanishes, as claimed. In particular leading symbols of elements of \(C\) Poisson commute.



## 5. The version for short-loop resolutions

Let \((G_\alpha)\) be a bounded-valence positive short-product resolution of [UB](../dcet21/unbounded.md). Its ranks need not be bounded unless specified. The range of \(G_\alpha\) lies in a single reached energy. Inserting \(\sum G_\alpha=I\) after each multiplication, every bounded-length differential word sends its range into the sum of at most a bounded number of new ranges. The identity label is among the adjacency tests. By coloring orthogonal classes as in UB, these windows have finite total count at each energy, and their adjoint ranges span. The weak frame hypothesis of V holds on each energy, so the regular patch and all conclusions on differential words of Section 2 hold unchanged.

For the finite matrices of Section 3 use \(W_m\) built by starting at the unit and taking spans of successive applications of \(G_\alpha M_p\), including \(M_0=I\), through length \(m\). The spaces split by energies. They contain each finite product of ordinary projected multiplications through length \(m\), by the exact identities \(\sum_{\lambda_\alpha=\lambda}G_\alpha=\Pi_\lambda\). Hence the union spans all reached finite spectral vectors. Conversely every step on a given window can be rewritten as a linear combination of differential words of fixed length independent of the window, by bounded interpolation on the paths of each \(G_\alpha\) as in (UB9). Thus \(\dim W_m=O((1+m)^d)\) by the action on the unit, and the matching lower bound follows from the independent coordinate functions. The jet argument for (QV3) is unchanged. Moreover \(R_k W_m\subset W_{m+k}\) by insertion of the resolution. The finite matrix construction therefore applies. Each \(W_m\cap H_\lambda\) is spanned by vectors in individual windows, so every fixed \(P\in R\) has uniformly bounded output counts on an available spanning family. This proves the recurrence also for these resolutions, without requiring finite valence on the original energy graph.

The centralizer argument based on row splitting needs some care when a single energy has many distinct neighboring energies. For an orthonormal basis inside \(W_m\cap H_\lambda\), the output row of the compressed \(B\) can then use many input levels. Instead perform the test in that target space against a basis **selected from spanning vectors each in one window**, not necessarily orthogonal. Such left tests are an invertible linear transformation on the output and preserve ranks. Their input spectral counts are bounded by the observation applied to \(B^*\) on the chosen target vectors. The same holds for \(A^*\). Stacking, separating and applying blockwise left inverses now proves the block-diagonal assertion of Section 4. The sizes of these blocks are the original reached energy multiplicities, not the ranks of the windows. The commutativity conclusion therefore still requires bounded original multiplicity in this argument. The same reasoning works for a bounded-rank signed resolution as in UT, inserting \(\sum R_\alpha=I\) in the definition of the filtration. The linear combinations in the finite root span there are not required to be positive.

## 6. A uniform spectral bound for rooted paths

The projected-word spaces above actually obey a one-sided spectral comparison stronger than was needed for the division ring argument:
\[
                        W_m\subset V_{C(1+m)} .                  \tag{QV5}
\]
Here the index of \(V\) is frequency, the square root of energy. Every genuine nonzero projected word from the unit through length \(m\), on the original levels or on a bounded-valence positive or signed short-loop resolution, lies entirely in that cutoff.

To prove this, use one fixed small regular coordinate polydisk with holomorphic coefficients, taken smaller if necessary to avoid every pole, discriminant and vanishing denominator for the fixed algebraic basis and the operator data. Put the center at \(u_0\). Each vector \(f\in W_m\) has a continuation there by the fixed finite algebraic representation of Section 3. For every real or complex affine line \(u=u_0+t v\), \(\|v\|_\infty\le1\), and every complex scalar \(b\), the field norm of \(f-b\) restricted to this line has numerator of polynomial degree at most \(C(1+m)\) in \(t\), with denominator nonzero on the fixed disk. Moreover, after clearing denominators the leading coefficient in \(b\) at \(t=0\) is nonzero. Thus for all but finitely many \(b\) that numerator polynomial in \(t\) is not identically zero. Every preimage of \(b\) on the chosen branch is a zero of this polynomial, counted at least with its actual multiplicity since all other branches are holomorphic. This gives the same bound for the number of preimages, uniformly in the line. The exceptions may depend on \(f\) and \(v\).

Here are details of the resulting complex growth estimate. Write \(M(s)\) for the maximum of \(|f|\) on the polydisk of radius \(s\) about \(u_0\), and fix \(r>0\) with \(4r\) inside the regular polydisk. Take \(f\ne0\) and on a line set \(g(t)=f(u_0+tv)/M(r)\). For almost every \(b\) on \(|b|=2\), \(g-b\) has at most \(C(1+m)\) zeros in \(|t|\le3r\), all outside \(|t|\le r\). Jensen's formula gives
\[
          \int_{0}^{2\pi}\log |g(3re^{i\theta})-b|
                            \frac{d\theta}{2\pi}
                          \le \log3+C(1+m)\log 3.
\]
The formula allows boundary zeros by integrability or passage from smaller radii. Average in \(b\). The mean of \(\log|z-b|\) on that circle equals \(\log\max(2,|z|)\). Integrating in either order is valid, since the positive part is bounded for fixed \(g\) and the logarithmic singularity on the circle gives a uniformly integrable negative part. Thus the boundary mean of \(\log^+|g|\) is \(O(1+m)\). The Poisson kernel on the radius-\(3r\) disk for points of \(|t|\le2r\) is bounded by five times normalized boundary measure. Subharmonicity gives \(\log^+|g(t)|\le C'(1+m)\) there. Taking all directions yields
\[
                          M(2r)\le e^{C'(1+m)} M(r).
\]

Suppose now \(f\) is an eigenfunction in \(W_m\) at energy \(\lambda\). Partition \([r,2r]\) into \(1+m\) equal subintervals. Some adjacent pair \(s,s+h\) has \(M(s+h)\le e^{C'}M(s)\), where \(h=r/(1+m)\). At a maximizing point of the smaller polydisk all derivatives through order two are therefore bounded by \(C(1+m)^2 M(s)\) by Cauchy's inequality. The analytically continued eigen-equation has uniformly bounded coefficients, so \(\lambda M(s)\le C(1+m)^2 M(s)\). Since \(W_m\) splits by energy, this proves (QV5). No lower bound on any nonzero path coefficient has entered. The result also holds for \(m\ge1\) on unbounded-rank resolutions, since the interpolation cost for a prescribed path on a prescribed input range was independent of the dimension of that range.

One consequence is that the local word count from starts of small root-depth is sharp on the scale of that depth. Whenever a window vector can be produced from the unit by length \(h\), its projected path span through length \(k\ge h\) has dimension \(O((1+k)^d)\) by inclusion in \(W_{h+k}\) for unseparated ambient outputs. For remembered window endpoints the color argument of UB costs only a fixed factor. The proof leaves open uniformity for \(k\ll h\), precisely the distant-start issue.



## 7. Classical geodesic data and the leading field of quantum constants

When \(C\) is commutative, the recurrence over \(C\) means that \(R_k C\) is contained in a **finite** right \(C\)-space stable under left multiplication by \(C\). To see this, for any linear recurrence \(\sum_{j=0}^h c_j\partial^j y=0\) with coefficients in \(D\) on the left, its solution space in \(D\) has right dimension at most \(h\) over the constants \(C\). Indeed the ordinary Wronskian matrix of elements independent over \(C\) on the right is invertible over the division ring. For induction, given \(y_1,\ldots,y_N\) independent, the first \(N-1\) columns in the rows \(0,\ldots,N-2\) are independent. If the full matrix is singular the last column is a right combination with coefficients \(a_j\) of those columns. Differentiate the first \(N-1\) equations and subtract their shifts. This gives \(\partial a_j=0\) by the smaller invertible minor, contradicting independence at row zero. The differential equation makes the last row of an order-\((h+1)\) Wronskian matrix a left combination of earlier rows, as required. The left version follows by passage to the opposite algebra.

A right recurrence \(\sum_j\partial^j P\,c_j=0\) with \(c_j\in C\) implies that the left \(C\)-space spanned by the iterates has finite dimension, by the left Wronskian result. Each further left or right multiplication by a constant preserves the left and right recurrence of the appropriate orientation. More precisely, the **left** recurrence on \(P\), with coefficients in \(C\) on the left, need not persist on \(aP\) for \(a\in C\) unless \(C\) is commutative. For clarity we restrict the bimodule conclusion below to the commutative case, where it is immediate.

Suppose from now on that the multiplicities are bounded. The finite \(C\)-bimodule \(V_P=CPC\) has dimension at most the recurrence order over \(C\) on either side, since all its elements solve that same equation. Its left action of \(L\) on the right module sends \(\partial^jP\) to \(\partial^{j+1}P+(\partial^jP)L\). Similarity of the shifted recurrence and Wronskian independence give the actual generated basis \(P,\partial P,\ldots,\partial^{h-1}P\) at the minimal right recurrence order \(h\). Every \(C\)-linear endomorphism induced by left multiplication by any \(a\in C\) commutes with this cyclic companion matrix. Consequently the whole left action is represented by polynomials in that matrix over \(C\). This includes the possibility of nontrivial algebraic field extensions in the characteristic polynomial.

Here is an unconditional geometric consequence of the recurrence, including when the centralizer is noncommutative. Let \(F\) be the subfield of the local rational cotangent field generated by leading symbols of elements of \(C\). For any measured gradient expression \(f\), multiplication by \(f\) is a differential word combination. Choose a nonzero right recurrence
\[
                 \sum_{j=0}^h (\partial^{j+l} M_f)c_j=0
                                \qquad(l\ge0).
\]
Put \(m=\max_{c_j\ne0}(j+\operatorname{ord}c_j)\), and form
\[
              p_f(z)=\sum_{j+\operatorname{ord}c_j=m}
                                      \sigma(c_j) z^j\in F[z].
\]
The top homogeneous term of the recurrence at order \(m+l\), in the convention \(\partial_{x_i}\mapsto \xi_i\), gives
\[
                  \sum_{j+\operatorname{ord}c_j=m}
                          \sigma(c_j)(-2X)^{j+l} f=0
                                     \qquad(l\ge0),
\]
where \(X\) is the kinetic Hamiltonian vector field on the cotangent bundle. This identity allows terms of actual smaller order, whose displayed top symbol is zero. The leading symbol of \([L,\cdot]\) is exactly \(-2X\) under this convention. Consequently each nonzero-amplitude frequency \(\omega\) of \(f\) on the regular local geodesic frequency branches of [AC](../dcet21/audit_rc.md) satisfies
\[
                                p_f(-2i\omega)=0 .                \tag{QV6}
\]
Indeed the projected jets are \(\sum_\omega (i\omega)^k a_\omega\), and the Vandermonde matrix for distinct frequencies separates the terms. These identities hold as function-field identities on the generic locus, not just at an individual velocity. Thus every generic frequency is algebraic over \(F\). The same applies to the frequency data of the augmented gradient tuple in [AS4](../dcet21/audit_singular.md), by using a real linear combination detecting every term at a maximizing state.

The symbol field \(F\) consists of first integrals, since \([L,C]=0\). In the bounded multiplicity case the symbols Poisson commute, so \(\operatorname{trdeg}_{\mathbb C}F\le d\) by the ordinary rank bound for isotropic subspaces on the complexified cotangent field. More explicitly all these functions lie in an algebraic extension of a rational function field on \(2d\) variables. Differential dependence and algebraic dependence have the same rank in characteristic zero, by extending partial derivatives through finite separable extensions on each finite list. Any pointwise independent differential family of Poisson-commuting functions gives independent isotropic Hamiltonian fields and has size at most \(d\). Conversely the generic differential rank of the unrestricted velocity frequency map is a lower bound for \(\operatorname{trdeg}_{\mathbb C}F\) by (QV6).
