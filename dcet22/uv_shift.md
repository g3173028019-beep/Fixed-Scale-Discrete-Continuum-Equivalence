# QS. Sharp dimension by the symplectic rank of spectral shifts

## 1. Result and proof architecture

Take a smooth closed connected Riemannian manifold of dimension \(d\) with probability volume, a nonconstant complete finite real Laplace band and every stationary positive-gap word. Suppose the measured gradient algebra has differential rank \(d\) **at one point**, and suppose the individual reached energy multiplicities are uniformly bounded by a finite \(m\). Use the two high-rank minima of [VH](uv_holonomic.md), at arbitrary fixed positive separation. Write \(H_\lambda\) for the reached energy spaces and \(M_p\) for the measured centered multiplications.

**Theorem QS.** The following statements are equivalent.

1. A separated finite-dimensional comparison exists for some finite list of rational time rank higher than the placement dimension, with a complete cutoff.
2. A common separated finite-dimensional comparison exists on any prescribed infinite subset of a compact positive time interval with one common jump cap.
3. The whole-level valence is finite,
\[
          \sup_\lambda \#\{\mu:\ \Pi_\mu M_p|_{H_\lambda}
                                    \ne0\text{ for some }p\}<\infty .
\]
In the finite case the two least dimensions are **exactly \(d+1\)**. With any one prescribed finite list the upper bound is \(d+1\), and equality follows when its rank is greater than \(d\). No lower assertion is made for smaller rank beyond those separately known.

The equivalence of finiteness and the lower bound are [V](../dcet21/lead_valence.md). The new assertion is the sharp upper bound even when the common complex characteristic cone in [UV](../dcet21/unbounded_symbol.md) is large. In particular no independence hypothesis on classical geodesic frequencies or a given set of commuting quantum integrals is required.

The proof uses the filtered differential domain \(R\), its fraction division ring \(D\) and the centralizer field \(C=\operatorname{Cent}_D(L)\) of [QV](uv_ore.md). The adjoint is defined by formal reversal on the original word algebra with the given symmetric generators. We use symbols with \(-i\partial_j\mapsto \xi_j\) so the formal adjoint is conjugation on symbols. We prove
\[
       \operatorname{trdeg}_{\mathbb C}\operatorname{Frac}(\operatorname{gr} C)
             =\operatorname{trdeg}_{\mathbb C}C=d.                 \tag{QS1}
\]
The first equality of dimensions follows once the leading-symbol field has rank \(d\), since algebraically independent homogeneous symbols lift to independent fractions and [VH-F](uv_holonomic.md) gives the opposite bound. We establish the rank by counting the independent characters of a commutative algebra obtained from finite-dimensional bimodules. A positive conditional expectation, proved using estimates on the original finite spectral spaces, ensures that no character disappears on taking leading terms. The resulting grading gives commuting derivations preserving both the symplectic form and the Euler vector field. Their isotropy gives exactly the missing dimension bound. This is a proof at the fixed generator without taking a continuum limit of the discrete comparison.

## 2. Diagonal projection in the fraction algebra

Assume finite valence. By QV the centralizer \(C\) is a commutative field. Set \(\partial a=[L,a]\). Every \(P\in R\) satisfies a finite right recurrence over \(C\) for this derivation. Its finite right span
\(\sum_{j\ge0}(\partial^j P)C\)
equals \(CPC\). Indeed its independent initial segment of length \(h\) up to the first dependence gives a recurrence of order \(h\), which every element of \(CPC\) satisfies since \(C\) is commutative. The equation \(\sum_{j=0}^h \partial^j y\,c_j=0\) bounds **left** \(C\)-dimension by \(h\) by the division-ring Wronskian argument in QV. To check the right dimension without reversing this convention, use the *left* dependence of the iterates as well. If its order is \(h'\), the corresponding equation with coefficients on the left holds throughout \(CPC\) and bounds its right dimension by \(h'\). Hence \(h\le h'\) and \(h'\le h\), and both equalities hold. Thus the iterates span from both sides.

Consequently
\[
                        A=R C=C R=C R C
\]
is a star algebra, the increasing union of finite-dimensional \(C\)-bimodules. Here product spaces always mean finite sums of products. Any finite set in \(A\) belongs to such a bimodule, which may also be taken to contain \(1\) and be invariant under adjoint. The derivation \(\partial\) preserves these finite modules because \(L\in C\).

In the representation modulo matrices of rank \(o(n_j)\) from QV, every element of \(C\) can be represented by matrices block diagonal in energy and every element of \(A\) by uniformly sparse matrices. Indeed the former blocks have size at most \(m\), and \(R\) has bounded propagation on the uniformly locally finite energy graph. For a fixed finite list of sums, products and adjoints involving these chosen representatives, each erroneous equality has a difference of uniformly bounded row and column counts and rank \(o(n_j)\). A matrix with at most \(K\) nonzero entries in each row and column and rank \(r\) has at most \(Kr\) nonzero rows and at most \(Kr\) nonzero columns. Take a basis among its columns to count nonzero rows, and transpose. Thus such errors remain rank negligible even after keeping only selected entries, in particular the diagonal energy blocks.

It follows that \(\ker\partial\cap\partial A=0\). The diagonal blocks of every commutator with \(L\) vanish identically in these matrices, whereas an element of the kernel belongs to \(C\) and can be represented entirely on these blocks. Faithfulness gives the assertion. Rank-nullity on the finite bimodules now supplies a canonical projection
\[
                {\cal E}:A=C\oplus\partial A\longrightarrow C .
\]
It is a \(C\)-bimodule map, commutes with adjoint, and is represented by taking diagonal energy blocks modulo negligible rank. Neither a spectral gap between distinct energies nor a bound on the norm of the chosen fraction representatives was used.


## 3. A valued positive inner product

Write \(\operatorname{ord} a\in\mathbb Z\) for the differential order of a nonzero fraction and \(\operatorname{ord}0=-\infty\). For \(a,b\in A\) put
\[
                   \langle a,b\rangle_C={\cal E}(a^*b) .
\]
We prove
\[
     \operatorname{ord}{\cal E}(a^*a)=2\operatorname{ord}a
          \quad(a\ne0),                                         \tag{QS2}
\]
together with positivity of its leading coefficient in a common ordering of the real residue field. This is what permits scalar extension without losing information in the graded algebra.

### 3.1. Singular values on the actual filtered spaces

Use the growing projected spaces \(W_{m_j}\) and let \(r=m_j\), \(n=n_j=\dim W_r\asymp r^d\). For every fixed \(a\in D^\times\), every representative \(a_r\) in the matrix limit of QV, and every \(\varepsilon>0\), there are constants \(0<c_\varepsilon<C_\varepsilon\) such that, for all sufficiently large \(j\), all but \(\varepsilon n\) singular values of \(a_r\) lie in
\[
       [c_\varepsilon r^{\operatorname{ord}a},
                      C_\varepsilon r^{\operatorname{ord}a}].      \tag{QS3}
\]
All constants can depend on the fixed element. Changing by rank \(o(n)\) is harmless by the singular value minimax principle, intersecting the relevant test spaces with the kernel of the change. The product and inverse rules follow by intersecting and pulling back the subspaces on which the individual upper and lower estimates hold. More explicitly, for a product \(AB\) retain a subspace on which \(B\) is controlled between the two bounds and whose image is in a corresponding good subspace of \(A\). Its codimension is at most the sum of the codimensions. An inverse modulo negligible rank agrees with the inverse on the image of a good subspace after an additional loss of \(o(n)\) dimensions. Thus it suffices to prove (QS3) for a nonzero differential operator \(P\in R\) of order \(l\).

By (QV5), \(W_r\) lies in the **ambient** spectral cutoff \(V\) through frequency \(C_0 r\) with fixed \(C_0\). The action \(P:W_r\to L^2\) differs from its compression only on rank \(o(n)\) by the boundary estimate of QV. The upper bound is elliptic regularity. The following argument for the lower bound uses the analytic metric and functions from [AQ](../dcet21/lead_analytic.md), in particular the real analytic nontrivial principal symbol. Its zero locus has phase volume zero. Here one uses the elementary analytic zero-set statement, obtained in a nontrivial coordinate chart by taking the first nonzero derivative in some direction and applying Fubini, and then analytic continuation over the connected manifold. We give the packet count to avoid assuming any spectral asymptotics on the varying subspaces \(W_r\).

On compact phase boxes strictly inside \(|\xi|<C_0\) with \(|\sigma_l(P)(x,\xi)|>\eta>0\), use the unit packets of [AH §4](../dcet2/audit_hankel.md) with \(h=1/r\). On disjoint spatial cubes of side \(b=\sqrt h\) in coordinates with probability density \(w(x)\,dx\) take
\[
 u_{\nu k}=w(x)^{-1/2} b^{-d/2}
              \psi((x-x_\nu)/b)e^{i \xi_k\cdot(x-x_\nu)/h},
              \qquad \xi_k=2\pi b k .
\]
The bump \(\psi\) is smooth of unit \(L^2\)-norm inside the unit cube, with \(\|\psi\|_\infty^2\) as close to one as desired. The Bessel bound is \(\|\psi\|_\infty^2\) by ordinary Fourier Parseval in each cube. Direct differentiation gives
\[
       \|(h^l P^*-\overline{\sigma_l(P)}(x_\nu,\xi_k))u_{\nu k}\|
           =O(\sqrt h),\qquad
           \|(I-\Pi_V)u_{\nu k}\|=O(\sqrt h).
\]
For the second estimate use \(h^2L\) on the packet, whose leading value is below \(C_0^2\) by a fixed margin, and the spectral theorem.

If a subspace \(B\subset V\) satisfies \(\|P f\|\le\delta r^l\|f\|\) on it, adjunction shows \(\|\Pi_B u_{\nu k}\|\le(\delta+O(\sqrt h))/\eta\). Thus each packet has squared norm at least \(1-o(1)-(\delta+O(\sqrt h))^2/\eta^2\) after projection onto \(V\ominus B\). The packet count times \(h^d\) tends to the volume of the selected region divided by \((2\pi)^d\). One can select finite boxes with union of volume arbitrarily close to that of the entire phase ball, first taking disjoint coordinate pieces covering almost all the base and then a common mesh within each, as in [AH §6](../dcet2/audit_hankel.md). This uses only fixed boxes, with a sufficiently small fixed \(\eta\). By the ordinary ambient Weyl law and the Bessel bound, first choosing the boxes and bump and then \(\delta>0\) sufficiently small shows \(\dim B\le\varepsilon' r^d\) at large \(r\), for any prescribed \(\varepsilon'>0\). Apply this to the lower singular directions on \(W_r\subset V\), and use \(n\asymp r^d\). This proves (QS3).

### 3.2. Sparse representatives and positivity

A uniformly sparse matrix with only \(o(n)\) singular values above \(C r^l\) has only \(o(n)\) entries above that threshold in absolute value. Indeed from any list of such entries, greedily select an induced matching of row-column pairs, discarding each time at most \(2K^2\) pairs by the degree bound. The corresponding submatrix is diagonal. Its singular values are no larger than those of the full matrix in decreasing order. This also works with \(\varepsilon n\) in place of \(o(n)\), at fixed cost \(2K^2\). Thus for every \(a\in A\), (QS3) shows \(\operatorname{ord}{\cal E}(a)\le\operatorname{ord}a\), by taking diagonal blocks and comparing their singular values. Indeed for a sufficiently small fixed \(\varepsilon\), deletion of \(O_K(\varepsilon n)\) offending entries leaves norm \(O_\varepsilon(r^l)\) by row and column sums. The resulting diagonal blocks approximate a representative of \({\cal E}(a)\) with the same rank loss. For \(a^*a\) the opposite inequality follows by positive diagonals. If its block projection had order strictly less than \(2l\), then on all but \(O_K(\varepsilon n)\) scalar diagonals the squared column norms of \(a_r\) would be at most \(C_\varepsilon r^{2l-1}\), or zero if the projection vanished. Trimming those columns would leave norm at most \(C'_\varepsilon r^{l-1/2}\) by sparsity, contrary to (QS3). This proves (QS2). In particular \(|\langle a,b\rangle_C|\) has order at most \(\operatorname{ord}a+\operatorname{ord}b\), with the absolute-value notation here referring only to the order estimate.

To fix a common ordering, let \(k\) be the residue field of \(C\) at order zero and \(k_0\) its real part for the involution. Then \(k=k_0(i)\). Divide the leading homogeneous part of \({\cal E}(a^*a)\) by the principal symbol of \(L^{\operatorname{ord}a}\). The resulting element of \(k_0\) is the residue of the self-adjoint order-zero element
\[
                    d_a=L^{-\operatorname{ord}a}{\cal E}(a^*a).
\]
We claim the nonzero \(d_a\)'s all have positive residue in one ordering of \(k_0\). Indeed their representatives are positive semidefinite blockwise modulo rank-negligible errors because both the block projection of \(a_r^*a_r\) and the diagonal scalar \(L^{-\operatorname{ord}a}\) are positive, ignoring the one-dimensional constant block. Any fixed finite collection of self-adjoint elements of \(C\) is represented by self-adjoint commuting energy blocks outside \(o(n)\) exceptional blocks, using sparsity, bounded multiplicity, and the exact commutative and adjoint identities in the rank quotient. Every nonnegative integer sum of products of the \(d_a\)'s times squares of real order-zero elements is therefore represented by positive semidefinite matrices modulo negligible rank. Its residue cannot equal \(-1\), since then adding the identity would give order at most \(-1\), contradicting (QS3) or zero. Thus the generated preordering excludes \(-1\). It extends to an ordering. To recall the elementary argument, choose a maximal preordering avoiding \(-1\); if neither \(x\) nor \(-x\) lies in it one gets \(-1=a+bx=c-dx\) for preordering elements \(a,b,c,d\). Here \(b,d\) are nonzero. Then \(b+d+ad+bc=0\) is impossible because a nonzero preordering element has its inverse in the preordering and opposite nonzero elements would give \(-1\). This proves the claim.


## 4. Splitting by one-variable series

### 4.1. A common valued scalar extension

Use the order just defined, with smaller order regarded as valuation-small. The subgroup of orders of \(C^\times\) is \(g\mathbb Z\) with \(g=1\) or \(2\), since \(L\in C\) has order two. Let \(\kappa_0\) be a real closure of the ordered field \(k_0\) of Section 3 and put \(\kappa=\kappa_0(i)\). We use a field with conjugation
\[
                    K=\kappa((t)),\qquad \operatorname{ord} t=-1,
                    \qquad \overline t=t ,
\]
into which \(C\) embeds compatibly with order, involution, complex constants and residue, with \(L=t^{-2}\).

For details complete \(C\) for the order valuation. The self-adjoint part is complete, as the involution preserves order. Its residue is \(k_0\), using the real part of any lift of a real residue. Embed \(k_0\) as a coefficient field by lifting a transcendence basis over \(\mathbb R\) arbitrarily to real elements of order at most zero, then lifting each algebraic element with its specified residue. The transcendence basis remains independent by reduction. Every algebraic lift is obtained uniquely with the prescribed residue from a simple-root equation in characteristic zero, by the ordinary successive power-series correction or Newton iteration in the complete field. Compatibility follows by adjoining one element at a time, or a maximal partial lift. Complexify with the given \(i\). Choose a self-adjoint uniformizer \(u\) of order \(-g\), by taking the real or imaginary part of one of that order. Successive subtraction of leading coefficients shows that the completed field is \(k((u))\). The residue of \(u^{2/g}L\) is real and positive. For \(g=2\) take \(u=L^{-1}\). For \(g=1\) this is the residue of \(d_u\) in Section 3. Thus over a finite extension of the coefficient field in \(\kappa\) the series \(L^{-1}\) has a real square root \(t\) of order \(-1\), and the resulting variable change is invertible in the Laurent series field in the case \(g=1\). For \(g=2\) take the formal variable \(t\) with \(t^2=u\). This gives the asserted embedding. The graded extension \(\operatorname{gr}K/\operatorname{gr}C\) is algebraic in the sense that its coefficient extension is algebraic and a power of the uniformizer belongs to the original graded field.

We need the following uniqueness rule. Any homomorphism \(\theta:C\to K\) with
\[
            \operatorname{ord}(\theta(c)-c)\le\operatorname{ord}c-1
                               \qquad(c\ne0)                       \tag{QS4}
\]
extends uniquely to an automorphism of \(K\) satisfying the same estimate there. It extends continuously to the completion first. On the coefficient field \(\kappa\), algebraic over \(k\), lift each root with its specified residue using this new embedding of \(k\). For \(t\), use the unique root of \(\theta(L)^{-1}\) whose initial term is \(t\). Substitute these lifted coefficients and parameter into an arbitrary convergent formal Laurent series. On \(k((u))\) this agrees with the given map, directly for \(g=2\) and by the invertible change of variable above for \(g=1\). More explicitly in the latter case \(u\) is determined by the equation \(u^2L(u)=u^2/t^2\) after dividing by its order-zero scale and fixing the leading ratio \(u/t\); the resulting equation has a simple root in that ratio, so its lifted formal solution is unique. The map is onto by successively correcting any desired preimage one Laurent coefficient at a time, since the induced graded map is the identity. This proves the rule. A finite-order automorphism satisfying (QS4) must be the identity. Indeed, if \(\theta(c)-c\) is nonzero, its leading coefficient is unchanged by \(\theta\), and the top term of \(\theta^q(c)-c\) is \(q\) times that leading term for every positive integer \(q\).

### 4.2. Filtered Hermitian decomposition

Form the right space \(A_K=A\otimes_C K\) with the extended Hermitian inner product. We initially use right scalar extension only. The original left actions of \(A\) extend as \(K\)-linear maps. On each finite-dimensional subspace of \(A\) over \(C\), Gram–Schmidt applies since no nonzero vector has zero squared length by (QS2). If \(a_i\) are orthogonal and have orders \(d_i\), then
\[
   \operatorname{ord}\Big(\sum_i a_i x_i\Big)
                    =\max_i(d_i+\operatorname{ord}x_i)
                 \qquad(x_i\in K),
                                                                    \tag{QS5}
\]
defining the left side on the extension by half the order of the squared length. Indeed each diagonal squared length times \(t^{2d_i}\) has positive residue in \(\kappa_0\); the dominant terms cannot cancel in this ordered field. This agrees with the original order by (QS2) and proves
\[
    \operatorname{gr}A_K
       =\operatorname{gr}A\otimes_{\operatorname{gr}C}
                                       \operatorname{gr}K
\]
as graded modules, first on finite subspaces in orthogonal bases and then by union. In particular all filtrations here split without a hidden loss from approximation of coefficients.

Consider an arbitrary finite \(C\)-bimodule \(V\subset A\) containing \(1\). The right linear map \(\partial\) on \(V\) is Hermitian, since \({\cal E}((\partial a)^*b)={\cal E}(a^*\partial b)\) by the bimodule property. Its minimal polynomial over \(C\) has degree exactly \(\dim_C V\). Indeed there is a cyclic vector attaining that minimal polynomial, by the elementary cyclic decomposition of a linear map over a field (or by avoiding the finitely many proper kernels of its maximal proper monic divisors). The bimodule of this one vector has left and right dimensions equal to that degree by Section 2. The entire \(V\), being killed by the same right-coefficient differential equation, has left dimension at most that degree by the Wronskian bound. It thus equals that cyclic bimodule.

Over \(K\), every such Hermitian matrix diagonalizes in an orthonormal basis. To see this, scale the orthogonal basis vectors using the positive square roots of their lengths in \(\kappa_0((t))\), available by (QS2) and the even order. For a Hermitian matrix, subtract its normalized trace and multiply by a power of \(t\) until it has a nonscalar Hermitian reduction at order zero, unless it was already scalar. A Hermitian matrix over \(\kappa_0(i)\) diagonalizes unitarily, by taking eigenvectors over the algebraically closed field and using positivity to see that the eigenvalues are real and the orthogonal complements invariant. Distinct eigenvalue clusters in this reduction split formally into orthogonal blocks. At each successive positive power \(t^j\), conjugate by the formal exponential of \(t^j\) times a skew-Hermitian matrix whose off-block entries cancel the current off-block coefficients by division by the nonzero differences of residual eigenvalues. The product converges in the series topology. Induction on block size proves the assertion. Since the minimal polynomial degree is the full dimension, the eigenspaces have dimension one.

Every left action of \(c\in C\) on \(V\otimes_C K\) commutes with \(\partial\). On each eigenline it acts by a character \(\theta:C\to K\), a unital field homomorphism. It satisfies (QS4), because \([c,a]\) lowers the sum of orders by at least one on \(A\) and the same estimate holds on right scalar extensions by (QS5). For this estimate use left multiplication by \(c\) minus right scalar multiplication by \(c\). In an orthogonal basis the bound holds on each term and (QS5) controls their sum. Distinct lines give distinct characters since the value at \(L\) recovers the \(\partial\)-eigenvalue after subtracting \(L\). Passing to the union presents \(A_K\) as an algebraic direct sum of pairwise orthogonal lines, labeled by the corresponding near-identity automorphisms of \(K\). Each line is globally one-dimensional since any two vectors lie in a common finite bimodule after extension. The identity line is \(K\), generated by \(1\). The projection to that line is the right scalar extension of \({\cal E}\).


## 5. Multiplication and inverses after splitting

For a vector \(y\) on the line of character \(\theta_y\), define
\[
                    (a c)y=(ay)\,\theta_y(c)
                         \qquad(a\in A,\ c\in K)
                                                                  \tag{QS6}
\]
where \(ay\) on the right uses the original left action. Extend by linearity over finite sums of such vectors in the second factor. This is balanced for the tensor product in the first factor by the character identity on \(C\). The product of lines \(x,y\) has character \(\theta_y\theta_x\) whenever it is nonzero: apply the original left action of a scalar \(c\in C\) using (QS6) and the character identity on \(x\). To spell out the computation with \(x=\sum a_i c_i\), the equality \(\sum(ca_i)c_i=x\theta_x(c)\) can be evaluated against \(y\) by the balanced formula, giving \((xy)\theta_y\theta_x(c)\). Thus a nonzero product lies on the indicated line, whose extension to all of \(K\) is unique. Associativity follows by multiplying successively \(a c,b d,y\), with \(a,b\in A\), \(c,d\in K\) and \(y\) on a line. Expand \(b\) into its character components \(b_j\). Then
\[
       ((a c)(b d)) y
           =\sum_j a(b_j y)\,\theta_y(\theta_{b_j}(c)d)
           =(a c)((b d)y).
\]
If \(b_j y=0\) that summand vanishes on both sides. In this computation \(a(b_j y)=(a b_j)y\) follows directly from the original left action, before using associativity on arbitrary scalar factors. The unit remains \(1\).

By (QS5), the bound \(\operatorname{ord}(a y)\le\operatorname{ord}a+\operatorname{ord}y\) for \(a\in A\) follows on right scalar extension. For the full product reduce to \(y\) on a single character line, use an original orthogonal basis for \(x\) in (QS6), and use (QS5) again. Since the lines remain orthogonal, the same bound holds for arbitrary \(y\). For a scalar \(c\in K\) the commutator estimate with a line follows from (QS4). Expanding the product using original orthogonal bases and the commutator rule therefore gives
\[
                       \operatorname{ord}[x,y]
                             \le\operatorname{ord}x+\operatorname{ord}y-1 .
\]
Thus the graded algebra is the **commutative** scalar extension
\[
              \mathcal G=\operatorname{gr}A\otimes_{\operatorname{gr}C}
                                               \operatorname{gr}K .
\]
The commutator induces a Poisson bracket of degree minus one, extending the usual symbol bracket with a constant nonzero convention factor. Formula (QS5) with orthogonal lines, after normalizing each to order zero by powers of \(t\), gives a direct-sum decomposition of \(\mathcal G\) into free rank-one modules over \(\operatorname{gr}K\) labeled by these automorphisms. Both products and Poisson brackets respect the label multiplication whenever they are nonzero, by (QS6). For the bracket we first show that the labels commute.

Each homogeneous line generator \(y\) of order zero is a unit in \(\mathcal G\). To prove this, represent its vector lift as \(y=\sum_i a_i c_i\) in an original orthogonal basis with \(\operatorname{ord}a_i+\operatorname{ord} c_i\le0\). The right scalar extension of \({\cal E}\) is a projection \(E_K\) to the identity line which never raises order. Hence
\[
       \langle y,y\rangle_K
                 =\sum_i \overline{c_i}\,E_K(a_i^* y)
\]
has order zero. On replacing each \(a_i^* \overline{c_i}\) by its character components in the first factor, (QS6) shows
\[
             E_K\left((\sum_i a_i^*\overline{c_i}) y\right)
                =\sum_i \theta_y(\overline{c_i}) E_K(a_i^* y)
                = \langle y,y\rangle_K+\text{terms of order }\le-1 .
\]
The last bound uses (QS4) and the order bound on the products. Only a component of character \(\theta_y^{-1}\) in the first factor can have nonzero projection to the identity line. Every component of that factor has order at most zero by (QS5), the order-preserving adjoint on \(A\) and orthogonality. Thus the indicated inverse component has product with \(y\) of order zero, with nonzero scalar symbol. Rescaling by that symbol gives an inverse in \(\mathcal G\).

It follows that all labels form a group \(\Gamma\), since products of nonzero line generators have nonzero symbols. Their automorphisms commute by commutativity of \(\mathcal G\) and the directness of its line decomposition. Every label is torsion-free by (QS4). The bracket therefore respects the product of the labels, since the two ordered products in a commutator are on the same line. The labels arising from the finitely many generators of \(R\) generate \(\Gamma\) by (QS6) and \(A=R C\), so \(\Gamma\cong\mathbb Z^s\) for some finite \(s\). Choose an order-zero generator on each basis label, with leading symbol \(Y_j\). In the graded algebra the Laurent monomials in those symbols span every label line over \(\operatorname{gr}K\), with no relation across different labels. We have proved the graded algebra identity
\[
                 \mathcal G=(\operatorname{gr}K)
                               [Y_1^{\pm1},\ldots,Y_s^{\pm1}] .  \tag{QS7}
\]
In particular this algebra is a domain. A priori a finite algebraic scalar extension of a function field might have split into multiple components. The invertibility and torsion-free label argument is what prevents that possibility here.


## 6. Isotropic derivations force the sharp rank

Let \(G=\operatorname{Frac}\mathcal G\), \(F=\operatorname{Frac}(\operatorname{gr}C)\), and \(h=\operatorname{trdeg}_{\mathbb C}F\). The entire symbol field before scalar extension has transcendence degree \(2d\). Indeed \(\operatorname{gr}A\) is contained in the symbol field of QV, algebraic over the rational coordinate-cotangent field, and its fraction field contains the coordinates \(u_i\) and the linear symbols of \([L,u_i]\) with invertible coefficient matrix over the cometric field. The latter matrix is available since the cometric entries are measured multiplications. Hence the canonical cotangent coordinates \(\xi_i\) belong to this fraction field as well. Since the scalar extension \(\operatorname{gr}K/\operatorname{gr}C\) is algebraic, the field \(G\) is an algebraic extension of that same cotangent field. All derivations and the Poisson bracket extend uniquely through algebraic extensions in characteristic zero by differentiating minimal polynomials. The derivations over \(\mathbb C\) consequently have dimension \(2d\) over \(G\), with the usual nondegenerate symplectic form \(\Omega\) inverse to the symbol bracket. By (QS7),
\[
                                   2d=h+s .
\]

Write \(Y_j\) for the independent variables in (QS7) and define \(Z_j=Y_j\partial/\partial Y_j\), killing \(\operatorname{Frac}(\operatorname{gr}K)\). These are \(s\) independent commuting derivations. They preserve the Poisson bracket because it respects the label grading, so \(\mathcal L_{Z_j}\Omega=0\). They commute with the Euler derivation \(E\) of the ordinary integer grading by differential order. Indeed the \(Y_j\)'s have order zero and the coefficient field is graded by order. The degree minus one of the bracket gives \(\mathcal L_E\Omega=\Omega\). These identities may also be checked on \(u_i,\xi_i\), where \(E\) is zero on the position coordinates and the identity on each cotangent coordinate. Thus in the algebraic differential forms of \(G/\mathbb C\) the one-form \(\alpha=\iota_E\Omega\) satisfies
\[
                d\alpha=\Omega,\qquad \mathcal L_{Z_j}\alpha=0 .
\]
Here closedness of the standard symplectic form persists in \(G\), which is separable algebraic over the coordinate field. The usual differential identities follow directly from the alternating derivative formulas on derivations. For a commuting pair \(Z_i,Z_j\), invariance gives \(Z_i(\alpha(Z_j))=0\) and \(Z_j(\alpha(Z_i))=0\). Hence
\[
                         \Omega(Z_i,Z_j)=d\alpha(Z_i,Z_j)=0 .
\]
This independent isotropic family has \(s\le d\). On the other hand \(h\le d\) because the centralizer symbols Poisson commute by QV. Since \(h+s=2d\), both equal \(d\). This proves (QS1) by VH-F and hence the theorem. \(\square\)

The bounded multiplicity assumption was essential twice: to make the division centralizer commutative by the rank-quotient argument of QV, and to specialize a common finite list of rational differential identities at **every** level by the finite Hankel argument of VH-F. The exact result does not yet apply unchanged to all resolutions with bounded window ranks but unbounded whole energy multiplicities.
