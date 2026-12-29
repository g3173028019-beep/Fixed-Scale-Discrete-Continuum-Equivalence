# Global measured operator growth for left-invariant four-dimensional metrics

28 December 2026. The question here concerns all matrix elements on the reached representation, not only application of a word to the unit. A separate [local obstruction](universal_growth_principal.md) deals with the geometry of individual starting rows.

## 1. The two growth functions

On \(SU(2)\times S^1\) use the generators, Haar probability, and left-invariant Laplacian in [U, Section 3](universal_max.md):
\[
        \Delta=Q+H B+cH^2,\qquad
        Q=\tfrac12\sum_{\alpha,\gamma} A_{\alpha\gamma}
                   (J_\alpha J_\gamma+J_\gamma J_\alpha),\qquad
        B=J_b,\qquad
        \begin{pmatrix}A&-b/2\\ -b^\top/2&c\end{pmatrix}>0.         \tag{G1}
\]
Here \(A\) is real symmetric, \(b\in\mathbb R^3\). Choose a complete finite separating band \(V\) containing \(1\). At the single time \(\tau>0\), write \(K=e^{-\tau\Delta}\). The records have all lengths and positive integer gaps. The reached representation is the full \(L^2\) by separation, Stone–Weierstrass and heat injectivity. In particular the operators \(M_f\) are recovered from the known \(K M_f\) by injectivity of \(K\); no inverse step on an atomic comparison is used.

Let \(g_+(k)\) be the dimension of the span of operator words of length at most \(k\) in \(M_f K\), \(f\in V\), including \(K\). Let \(g(k)\) use the larger list \(K,M_f\), with each individually counted as one letter. These functions are intrinsic to the input. All arguments may use complexification. In particular \(g_+(k)\le g(2k)\). For a subspace of operators \(E\), \(\dim E\) can far exceed the dimension of \(E v\) for any one fixed vector \(v\).

**Theorem G.** Suppose \(b\ne0\). Then:

* If \(A\) is invariant under rotations fixing the line direction \(b\) pointwise, \(g(k)\) and \(g_+(k)\) are bounded above by polynomials. Every such band has a bounded-jump separated realization in dimension five.
* Otherwise \(K\) and \(M_zK\), \(z=e^{i\theta}\) the first circle phase, generate a free associative algebra. Consequently \(g(k)\) grows exponentially for every separating band. If the circle phases belong to the band then \(g_+(k)\) also grows exponentially.

This dichotomy holds for every positive time, including exceptional arithmetic choices of the cometric. It also holds on \(SO(3)\times S^1\). In the first case, writing \(Q=aJ^2+dJ_{b/|b|}^2\), the minimum Euclidean dimension is exactly five whenever \(dc-|b|^2/4\ne0\), by [IH](../dimensions_20261227/duality_max_indefinite.md). The five-dimensional upper bound does not require that nonsingularity. If \(b=0\), the polynomial upper proof still works for every axisymmetric \(A\). For triaxial \(A\) and \(b=0\), [Theorem E](universal_growth_top.md) proves exponential global growth on \(SU(2)\times S^1\) outside a countable set of times.

The exponential statement in this theorem concerns **operator dimensions**. It does not on its own forbid polynomial growth at each starting row. The sitewise obstruction of [Theorem A](universal_max_axes.md) uses a stronger all-vector property in unbounded finite blocks. In contrast the freeness proof below uses only spin one, sampled over infinitely many circle frequencies. For every metric (G1) the growth of word orbits of a single fixed finite spectral vector is \(O_v((1+k)^4)\) by bounded representation-type displacement.

## 2. A free pair detected in spin one

Align \(b\) with the \(z\)-axis, and write \(b_0=|b|\). In a weight basis put \(N=J_x+iJ_y\). After a scalar Casimir is removed, \(Q\) has the form
\[
       dJ_z^2+\alpha N^2+\bar\alpha (N^*)^2
         +\gamma(J_zN+N J_z)
         +\bar\gamma(J_zN^*+N^*J_z).
\]
Both \(\alpha,\gamma\) vanish exactly in the rotation-invariant case. In spin one \(Q e_{-1}\) has a nonzero off-diagonal component whenever either coefficient is nonzero: the \(N^2\) term reaches weight \(+1\), the mixed term reaches weight zero. In the pencil \(Q+s b_0 J_z\) write \(\lambda(s)\) for the branch asymptotic to \(-b_0 s\) at positive infinity. The simple-eigenvalue calculation for \(b_0J_z+Q/s\) gives
\[
        \lambda(s)=-b_0s+Q_{-1,-1}
                -\frac1s\sum_{r=0}^1
                          \frac{|Q_{r,-1}|^2}{b_0(r+1)}
                           +O(s^{-2}).                           \tag{G2}
\]
The \(s^{-1}\) coefficient is strictly negative. Indeed the component toward weight \(r\ne-1\) of the first eigenvector correction is \(Q_{r,-1}/(-b_0-b_0 r)\), and its contraction with the unperturbed row gives this coefficient. The series is convergent near infinity.

No nontrivial finite linear combination of the translates \(\lambda(s+h)\) for distinct integer \(h\) is affine in \(s\). If \(\sum_h d_h\lambda(s+h)\) were affine, compare its negative Laurent powers at infinity. The coefficient of \(s^{-1-j}\) contains the nonzero \(s^{-1}\) coefficient in (G2) times \((-1)^j\sum_h d_h h^j\), with all remaining terms of lower moment orders. Induction and Vandermonde give \(d_h=0\).

Consider any purported linear relation of words in \(K\) and \(M_zK\). A word shifts the circle frequency by its number \(r\) of second letters. Apply it to a spin-one input of circle frequency \(m\), then project onto \(m+r\), treating each \(r\) separately. In application order, the word at fixed \(r\) is uniquely specified by the integers \(n_0,\ldots,n_r\) giving the number of heat factors at frequency \(m+h\) before passing to the next frequency. Here \(n_h\ge1\) for \(h<r\) and \(n_r\ge0\). Every passing letter contributes its own heat factor. Denote \(L=\sum_h n_h\).

Take the matrix coefficient from \(e_{-1}\) to \(e_{-1}\) on the right spin coordinate, keeping one left index fixed. Expand the product using the three spectral projections of each pencil at \(s+h\), with \(m\) replaced formally by \(s\). The projections and eigenvalue branches are algebraic with convergent expansions near infinity. The contribution using \(\lambda\) in every occupied block has exponential factor
\[
              \exp\!\left(-\tau \sum_h n_h
                          [c(s+h)^2+\lambda(s+h)]\right).          \tag{G3}
\]
Its algebraic coefficient tends to one, since each selected projection tends to the projection onto \(e_{-1}\).

For a finite nonempty list of words with nonzero coefficients at the chosen \(r\), first minimize \(L\), then minimize \(\sum_h h n_h\) among those with this length. In the sum of all spectral paths, these selected all-\(\lambda\) terms have maximal quadratic coefficient and then maximal linear coefficient in their **negative-time exponents**. Indeed the quadratic coefficient is \(-\tau c L\) and the maximal linear coefficient at that length and frequency list is \(-2\tau c\sum_h h n_h+\tau b_0 L\), strictly reduced if any occupied block uses a different branch. Thus at this maximal pair of coefficients the only terms are the selected all-\(\lambda\) paths.

Divide by their common exponential of the quadratic and linear parts. The remaining contributions to this top group are analytic in \(1/s\) at zero. All lower groups are exponentially smaller along the positive real axis. If the relation holds at all large integers, the top group has identically zero analytic germ, since otherwise its first nonzero Taylor term dominates the rest. But the differences of the remaining algebraic exponents of two distinct selected words are nonconstant, by the translate calculation after (G2). Their exponentials are linearly independent over algebraic functions by the proof of [U2](universal_max.md). To recall the reason, a nonconstant difference of these algebraic branches has a continuation with a pole at infinity, so its exponential cannot be algebraic. Dividing a shortest relation by one full term and differentiating would force such an exponential to be algebraic. The coefficients in (G3) are nonzero. This contradiction proves freeness, including the empty word.

For an arbitrary separating band \(V\), products of its elements through some finite degree contain \(z\). Indeed the spaces of such products are finite-dimensional invariant subspaces for the compact left group and their union is dense. Averaging against the character for the one-dimensional isotypic space \(\mathbb C z\) preserves each such subspace and is nonzero on some member. This expresses \(M_z\) by a polynomial of a fixed degree in the observed multipliers. The free pair then gives an exponential lower bound for \(g(k)\). The argument does not insert a zero wait into a positive-gap word. If \(z\in V_{\mathbb C}\), the pair belongs directly to the positive-gap operator list.

## 3. Polynomial operator growth in the aligned case

Assume \(Q=aJ^2+dJ_z^2,\ B=b_0J_z\), allowing \(b_0=0\). Use the raw monomial basis of \(\operatorname{Sym}^N\mathbb C^2\), \(e_i^{(N)}=x^{N-i}y^i\), \(0\le i\le N\). Here an entry means the algebraic coordinate \((e_i^{(N)})^\vee(\rho_N(g)e_j^{(N)})\), using the dual coordinate functional so that no binomial norm factors enter. Label these coefficients times circle phases by
\[
         \lambda=(N,i,j,m),\qquad
              N\ge0,\quad 0\le i,j\le N,\quad m\in\mathbb Z .
\]
The right weight is \(N/2-j\) up to the fixed sign convention. The energy is a quadratic polynomial \(Q_*(\lambda)\) with linear part allowed. All band elements are linear combinations of products of a bounded number of fundamental group entries and \(z,\bar z\). This follows from the realization of every coefficient as a polynomial in the fundamental entries. For \(SO(3)\) lift to \(SU(2)\) and at the end restrict the resulting estimates to the even spins in the \(N\)-index.

Multiplication by any one fundamental entry maps a basis coefficient to at most two coefficients, with bounded changes of all labels and coefficients of the form a polynomial of degree at most one in \(\lambda\) divided by \(N+1\). Here is a verification without square roots. Identify \(\operatorname{Sym}^N\otimes\mathbb C^2\) with pairs \((A_1,A_2)\) of degree \(N\) polynomials. Its equivariant summand maps are
\[
 \begin{split}
       \mu(A_1,A_2)&=xA_1+yA_2,\qquad
       \kappa(A_1,A_2)=\partial_y A_1-\partial_x A_2,\\
       \iota_+(F)&=(\partial_x F,\partial_y F)/(N+1),\qquad
       \iota_-(G)=(yG,-xG)/(N+1).
 \end{split}
\]
Multiplication and the alternating contraction give the two projections, and polarization and the alternating tensor give the two inclusions. Differentiating the formulas gives \(\iota_+\mu+\iota_-\kappa=I\). The summands are respectively of degree \(N+1\) and \(N-1\), the second omitted for \(N=0\). Testing one coefficient on each tensor factor now gives the assertion. Circle entries just shift \(m\).

It suffices to count all paths of at most \(k\) elementary operations of these types, including heat. Replacement of the finite band by elementary operations increases the index by at most a fixed factor. Each path has a total offset \(\sigma\) of size \(O(k)\). Its admissibility on an input label is a product of inequalities on \(N,i,j,N-i,N-j\), each of which reduces to a single lower-bound threshold of size \(O(k)\) by taking maxima over the intermediate positions. Hence there are only polynomially many different masks of admissibility. At each heat operation the offset from the input is \(O(k)\); the product of heat scalars has the form
\[
           C_{\rm path}\exp[-\tau(h Q_*(\lambda)+2D(\lambda,v))],
           \qquad 0\le h\le k,\quad v\in\mathbb Z^4,\quad |v|=O(k^2),
\]
where \(D\) is the bilinear form of the quadratic part and \(C_{\rm path}\) is constant in the input. This again gives polynomially many factors apart from constant multiples.

For any fixed mask, all input denominators are drawn from the \(O(k)\) linear factors \(N+t\), \(|t|\le k+1\). Use only those factors nonzero everywhere on that mask. Every factor actually used by a path with this mask is among them, since each denominator equals a valid intermediate degree plus one. Take their product to power \(k\) as a common denominator. All numerator polynomials after clearing it have degree \(O(k^2)\) in four variables, spanning a space of polynomial dimension in \(k\). Combining offset, mask, heat factor and numerator bounds proves polynomial \(g(k)\) by restriction to the dense finite-coefficient span. There is no claim that individual rational formulas define bounded operators separately.

For the Euclidean upper bound use the orthonormal weight basis and the four labels \(N,|N-2i|,|N-2j|,|m|\). These have bounded multiplicity and bounded changes under each band multiplier by the same tensor rule. Complex conjugation reverses the two weights and the circle label, so one may take real orthonormal pairs within the absolute-value labels. The growth proof used the raw basis only for counting dimensions. [Theorem D](../dimensions_20261227/duality_max.md) gives a reversible all-length comparison in dimension five. The left group, right axial circle and circle translations act transitively and isometrically, with multiplicity-free coefficient blocks indexed by \(N,N/2-j,m\). Nonsingularity of the energy quadratic part is exactly \(dc-b_0^2/4\ne0\), so [IH](../dimensions_20261227/duality_max_indefinite.md) gives sharpness there. This proves Theorem G. \(\square\)

The [finite diagnostics](universal_growth_checks.py) for the two companion chapters verify 30 exact sign tests in (T3), compare the leading polynomial coefficients at spin \(23/2\) by rational finite differences, and test the normalized relative basis (T5) at four parameter triples including both signs of resonance. The largest relative error at auxiliary frequency \(10^6\) was below \(5.2\cdot10^{-5}\). The ordered binary-tree layouts gave connected trees at all sizes through 1024. For \(u=2,v=1\) in (E2), increasing the half-integer spin from \(50.5\) to \(400.5\) reduced the absolute error of the extracted inverse-spin coefficient from about \(0.00363\) to \(0.000446\). These finite diagnostics check formulas, without proving growth or replacing the analytic arguments.
