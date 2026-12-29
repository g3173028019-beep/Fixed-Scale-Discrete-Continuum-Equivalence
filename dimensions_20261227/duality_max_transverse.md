# One transverse complex direction suffices for orthogonal branching labels

This sharpness theorem gives a local differential test on the terminal subgroup of [BR](duality_max_branching.md). It applies when highest-vector multiplicities can grow, including the irreducibly embedded \(SO(3)\) in \(SO(5)\). It requires no explicit multiplication coefficients, no preselected tensor basis and no algebraic quotient coordinates.

## 1. Statement

Take the terminal compact connected subgroup \(K\) and closed subgroup \(H\subset K\) of BR. The case \(K=G\) with no intermediate restriction is allowed. Let \(\mathfrak b\) be a Borel subalgebra of the complexified Lie algebra of \(K\), including its center. For \(x\in K/H\) put
\[
     W_x=\{\xi^\#(x):\xi\in\mathfrak b\}
                    \subset T_x(K/H)\otimes_{\mathbb R}\mathbb C ,
\]
where \(\xi^\#\) denotes the infinitesimal left action extended complex-linearly.

**Theorem TR.** If at some \(x\) the complex codimension of \(W_x\) is at most one, the terminal conditions of BR hold. Thus the exact \(d+1\) spatial threshold and the summability criterion apply in the setting of BR. One can take a single nonnegative integer for the extra terminal coordinate, with one-dimensional pieces. The test concerns the codimension of a complexified infinitesimal action and imposes no condition on the codimension of a real compact group orbit.

## 2. The vanishing-order filtration

Choose the positive roots so that for a unit highest vector \(v_\mu\) of \(W_\mu\) the matrix coefficient
\[
                F_u(gH)=\langle v_\mu,\pi_\mu(g)u\rangle ,
                               \qquad u\in M_\mu=W_\mu^H ,
\]
is an eigenvector of the left infinitesimal action of \(\mathfrak b\). Here the inner product is linear in the second variable. The compact form acts transitively on the flag manifold of Borels by [Etingof, Proposition 51.3](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec_full.pdf#page=276). The chosen Borel therefore contains the complexified Cartan of a compact maximal torus and can be used as the negative Borel for the chosen highest vectors. Indeed its left coefficient is the conjugate of a highest vector, thus a lowest vector for the contragredient action, and one uses the Borel with negative roots. The notation \(W_\mu\) for a representation is distinct from the tangent image \(W_x\). For all \(\xi\in\mathfrak b\), \(\xi^\# F_u\) is a constant multiple of \(F_u\) depending only on \(\mu,\xi\). The map \(u\mapsto F_u\) is injective since the orbit of \(v_\mu\) spans its irreducible representation.

In the multiplicity space \(M_\mu\) put
\[
     E_\mu^j=\{u:\operatorname{ord}_x F_u\ge j\},\qquad
     M_{\mu,j}=E_\mu^j\ominus E_\mu^{j+1},\qquad j\ge0.
\]
Nonzero matrix coefficients are analytic on the connected space, hence their vanishing orders are finite. The nested finite-dimensional spaces therefore eventually reach zero. For a coefficient of order at least \(j\), its degree-\(j\) Taylor form belongs to
\[
                    \operatorname{Sym}^j
                     ((T_x(K/H)_\mathbb C/W_x)^*).
\]
In fact differentiating \(\xi^\# F_u=\mathrm{const}\cdot F_u\) up to order \(j-1\) shows the degree-\(j\) form vanishes on insertion of \(\xi^\#(x)\). Every derivative of a vector-field coefficient is paired with a lower derivative of \(F_u\) and hence drops out. This argument is needed only for \(j\ge1\). The kernel of the Taylor form on \(E_\mu^j\) is \(E_\mu^{j+1}\), so every nonzero piece has dimension one when the transverse codimension is at most one.

The occurring pairs \((\mu,j)\) are additive. A product \(F_u F_v\) is a highest-line coefficient for the Cartan product at weight \(\mu+\nu\), with right-invariant vector because the projection intertwines. Its order is the sum of the orders, since the leading scalar Taylor polynomials have nonzero product. Thus the corresponding piece at the sum occurs.

## 3. All terminal intertwiners have bounded changes

Take an intertwiner \(T:W_\nu\otimes W_\mu\to W_{\mu'}\), \(p\in M_\nu\), \(u\in E_\mu^j\). Only \(\nu\) is required to be fixed. We claim
\[
                         T(p\otimes u)\in E_{\mu'}^{j-C_\nu}
                                                                    \tag{1}
\]
for a fixed integer \(C_\nu\), interpreting negative orders as no constraint. The coefficient of this output at \(gH\) is the pairing of \(T^*v_{\mu'}\) with \(\pi_\nu(g)p\otimes\pi_\mu(g)u\). In the weight decomposition of \(T^*v_{\mu'}\), every second-factor vector has weight \(\mu'-\gamma\) with \(\gamma\) a weight of \(W_\nu\). The highest weights \(\mu',\mu\) differ by a uniformly bounded amount, by the Weyl character estimate in [L, Section 2](duality_max_groups.md). Consequently
\[
                       \mu-\mu'+\gamma
\]
is a nonnegative combination of simple roots of uniformly bounded total height whenever the corresponding weight vector occurs. For central coordinates that difference is zero. Weight vectors at this depth are linear combinations of products of at most \(C_\nu\) simple lowering operators applied to \(v_\mu\). This uses just generation of the highest-weight module by those lowering operators.

Replacing \(v_\mu\) in \(F_u\) by such a vector takes a linear combination of left derivatives of orders at most \(C_\nu\). This follows by differentiating the matrix coefficient in its left variable, using real derivatives and complex linear combinations to account for conjugation in the first slot. Such derivatives lower vanishing order by at most \(C_\nu\). The first-factor coefficients are analytic functions and their multiplication cannot lower that order. This proves (1), with no bound on the norm of the intertwiner needed.

Suppose now that an entry from \(M_{\nu,c}\otimes M_{\mu,j}\) to \(M_{\mu',j'}\) is nonzero. By (1) and the orthogonal filtration, \(j'\ge j-C_\nu\). For the opposite bound, the adjoint of \(u\mapsto T(p\otimes u)\) is obtained by inserting \(\bar p\) into the intertwiner
\[
           \overline W_\nu\otimes W_{\mu'}\longrightarrow W_\mu
\]
defined by contracting \(T^*\) in its first factor. The vector \(\bar p\) is \(H\)-invariant even if its vanishing-order label differs. Apply (1) to the reverse nonzero entry to obtain \(j\ge j'-C_{\bar\nu}\). This is condition 3 in BR, for all intertwiners including those arising from longer chains. Conjugation compatibility of the filtration is unnecessary, by the real-coordinate construction in BR. Section 2 of BR also proves that the added label grows at most linearly with \(\|\mu\|\). This completes TR. \(\square\)

## 4. Example with growing multiplicities

Consider \(SO(5)/SO(3)\) with the irreducible five-dimensional real embedding of \(SO(3)\) and the quotient normal metric. The dimension is seven and a Borel of \(\mathfrak{so}(5)_\mathbb C\) has dimension six. We exhibit one with zero intersection with the stabilizer algebra.

Under the double cover, the complexification of the five-dimensional module is the binary quartic representation \(\operatorname{Sym}^4\mathbb C^2\) of \(\mathfrak{sl}_2\). Its invariant symmetric form is a nonzero multiple of the quadratic form \(ae-4bd+3c^2\) on the coefficient list of
\[
                         a z^4+4b z^3w+6c z^2w^2+4d zw^3+e w^4.
\]
For example this follows by contracting four tensor factors with the alternating form on \(\mathbb C^2\). The quartic \(z^4+4zw^3\) is null for this form and has four distinct projective roots. Its line has zero Lie stabilizer in \(\mathfrak{sl}_2\), since a projective transformation preserving four distinct points belongs to a finite group. Extend this null line to a full isotropic flag. The flag stabilizer is a Borel in the orthogonal Lie algebra, and its intersection with \(\mathfrak{sl}_2\) is zero. At the base point its tangent image therefore has dimension six as required.

The bound is sharp at eight Euclidean dimensions for every separating complete band on this quotient, including the envelope condition at exponent seven. The mechanism genuinely permits unbounded multiplicities. If all top multiplicities were bounded, the \(O(k^2)\) possible top weights of size at most \(k\), each of dimension \(O(k^4)\) by the four positive roots, would give at most \(O(k^6)\) states. The separating polynomial filtration instead gives at least \(c k^7\) states at those weights up to a constant enlargement of \(k\).
