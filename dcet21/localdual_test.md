# Scalar full duality from rooted moments and finite matrix tests

## 1. What must be supplied

Use the full operator problem of [UD1](../dcet2/duality.md) with specified smooth embedding \(x=(x_1,\ldots,x_b)\), positive Laplacian \(L\) and normalized Riemannian volume of a closed connected \(d\)-manifold. No orthonormal basis, site map, support or Hilbert-space embedding is in the data. For a polynomial \(p\) abbreviate \(p(x)\) by \(p\). It suffices to supply the two countable lists
\[
       a_\alpha=\int x^\alpha,\qquad
       b_{\alpha\beta}=\langle x^\alpha,Lx^\beta\rangle,       \tag{LT1}
\]
where the inner product is linear in its second variable and \(\alpha,\beta\in\mathbb N_0^b\). For abstract input these follow after smooth operator recognition on a cyclic representation. These are full operator moments. This test does not infer them from an arbitrary list of compressed measurements.

**Theorem LT.** For each positive integer \(n\) there is a countable tree of finite polynomial tests on (LT1) whose having an infinite branch is equivalent to scalar full local duality in dimension \(n\) with prescribed separation \(a>0\) and some finite jump bound. The same applies with a prescribed Euclidean ratio of the jump bound to separation. No infinite matrix for \(L\) need be posited, and no a priori bound on its entries or their growth is used. The least \(n\) admitting a branch is the scalar minimum. Allowing uniformly bounded site dimension gives the same minimum when the jump bound is free.

At criticality for analytic data, a geometric reduction is also available. If \(n=q(x)\), one can use a single finite-rank system of first-order differential equations and a countable list of rational coefficients in the functions of the gradient algebra. See Section 4 for the precise statement, including the restriction away from singular loci.

## 2. Finite matrices with prescribed separation and jump bound

Take \(J>0\) as the jump bound and write \(s=J/a\). Rescale the geometry to unit separation. A locally finite separated subset of \(\mathbb R^n\) with a specified root lies in a rooted array of slots indexed by \(i\in\mathbb Z^n\), one per cube
\[
                  \kappa(i+[-1/2,1/2]^n),\qquad
                        \kappa=1/(2\sqrt n).
\]
Put the root at \(0\) by translation. Each cube has diameter \(1/2\). Boundary points may use either slot, with at most one occupied slot per cube. Conversely slot displacements are compact variables and all separation conditions can be imposed pairwise. Any edge of length at most \(s\) has index jump at most \(H=\lceil s/\kappa\rceil+1\) in sup norm. The unconstrained-jump problem takes a union over positive integer \(s\). Alternatively use lattice coordinates directly by dilation and rounding when the bound is free.

At each slot choose \(p_i=0\) or \(1\) with \(p_0=1\), and a point \(z_i\) in its cube with \(z_0=0\). Require pairwise distance at least one for occupied slots. Seek \(b\) Hermitian matrices \(X_h\) with entries zero if either index is unoccupied or the physical distance exceeds \(s\). The latter means a disjunction of zero entry and distance at most \(s\). Limit each entry in absolute value by a common integer \(B\), chosen in the tree. Require \(X_h X_k=X_k X_h\) entrywise. With zero extension to unoccupied indices and counting coordinate vectors \(e_i\), impose the moment identities
\[
                     \langle e_0,X^\alpha e_0\rangle=a_\alpha .
                                                                  \tag{LT2}
\]
Hermitian matrices over complex scalars use pairs of real variables. The same proof works for real symmetric matrices in the real Hilbert-space version. Each word from a specified slot is computed using only slots at most its length times \(H\) away, whether or not global commutation has yet been checked.

To require cyclicity, for every slot \(i\) and integer \(j>0\) choose a polynomial \(Q_{ij}\) with rational complex coefficients satisfying
\[
                   \|p_i e_i-Q_{ij}(X)e_0\|^2\le 2^{-2j}.       \tag{LT3}
\]
A distinct polynomial may be chosen at every test. This list of choices is countable.

For each slot \(i\) introduce a positive integer \(B_i\). For every polynomial \(P\) with rational complex coefficients impose the inequality
\[
        \left|\langle Q_{ij},L P\rangle\right|
           \ \le\ B_i
                \left(\sum_{k:\ p_k=1,\ |z_k-z_i|\le s}
                          |(P(X)e_0)_k|^2\right)^{1/2}
                +2^{-j} C_P,\qquad j\ge1 .                      \tag{LT4}
\]
For an unoccupied \(i\) take the sum to be zero. The positive integer \(C_P\) is any upper bound for \(\|LP\|\). It can be included in the tree with the following countable tests over rational complex polynomials \(D\),
\[
                      |\langle D,LP\rangle|^2
                                    \le C_P^2\langle D,D\rangle .
\]
This is exact by density. No coordinates of \(L\) other than (LT1) are used. At a finite stage a neighborhood sum in (LT4) may use any selected subset of eligible neighbors. The existential finite choice of a subset with occupied endpoints within distance \(s\) is a closed disjunction. This avoids strict tests on a pair at distance exactly \(s\). Square roots of nonnegative quantities are ordinary real algebraic tests.

## 3. Proof of LT

**The tree.** Enumerate the discrete choices and tests above. At depth \(l\) prescribe the first \(l\) choices, including all needed for the first \(l\) tests, ordering the choices by first use. One may first fix \(s,B\). Use a fixed ordering of the inequalities for these choices. Each selected polynomial has finite degree and hence uses finitely many array variables, even if its degree exceeds the test index. Include local finite conditions on any newly introduced entries, and require feasibility of each prefix. This gives finite real polynomial conditions on finitely many entries from (LT1) at each node. Equivalently one may use quantifier elimination. A branch allows all these choices to be made coherently. The criterion need not be decidable by a terminating algorithm.

**Necessity.** Use the coordinate matrices of an actual dual, extending by zero on unused slots. Bounded multiplication gives \(B\), and the finite norm of \(L\) on each site gives \(B_i\). Density supplies each \(Q_{ij}\). The left side of (LT4), after replacing \(Q_{ij}\) by the actual slot vector, is bounded by the norm of its Laplace image times the norm of the neighbor projection of \(P\). The replacement costs at most \(2^{-j}C_P\). This proves the tests.

**Sufficiency.** A branch fixes all integer choices. A compact product of disks, cubes and binary occupancies contains the remaining variables. Every finite collection of the closed conditions is feasible on some prefix. Thus the intersection is nonempty by compactness. Entries bounded by \(B\) and degree bounded by \((2H+1)^n\) give bounded operators, Hermitian and commuting. By (LT2), the map \(U:P\mapsto P(X)e_0\) is an isometry on the polynomials. Its domain is dense by the embedding, and its range dense in the occupied space by (LT3). Thus \(U\) extends unitarily, intertwining the coordinate multipliers and taking the unit to the root.

For \(v_i=U^*e_i\) at any occupied slot, take \(j\to\infty\) in (LT4). By continuity in the coefficients the result holds for all polynomials,
\[
           |\langle v_i,LP\rangle|\le B_i
                         \|\Pi_{\mathcal N(i)}UP\| ,
\]
with \(\mathcal N(i)\) the occupied closed geometric neighborhood. The functionals on the left consequently factor through the finite-dimensional projection on the right, and are represented there by vectors \(u_i\) of norm at most \(B_i\). The coordinate polynomials are a core for \(L\), by ambient smooth approximation through two derivatives on the compact embedded manifold, as in [UD1](../dcet2/duality.md). The adjoint of this core restriction is exactly \(L\). Thus \(v_i\in\operatorname{Dom}L\) and \(Lv_i=U^*u_i\). This gives exact finite propagation for the transported self-adjoint Laplacian with its full domain. The finite-support core claim also follows from the root polynomial orbit. A uniformly finite number of states per site can be placed individually by dilation and separated offsets when \(J\) is free. This proves LT.


## 4. Critical dimension forces a finite differential system

Suppose \(M,g,x\) are real analytic, the dimension \(d>0\) and \(q=q(x)<\infty\). Choose a real algebraically independent family \(t_1,\ldots,t_q\) in the gradient algebra \(\mathcal A_x\). Let \(K=\mathbb C(t_1,\ldots,t_q)\), and let \(F\) be the fraction field of the complexified gradient algebra. The latter is a domain by analytic continuation on connected \(M\). Nonzero analytic functions have null zero sets, so \(F\) acts on measurable functions modulo equality almost everywhere. For this null-set fact, at any zero take a partial derivative of one order below the first nonvanishing derivative. Its regular zero hypersurface contains that point. The countably many derivatives and charts give a countable union of null hypersurface patches. For a complex function apply this to a nonzero real or imaginary part.

Choose \(d\) coordinates \(u_i\) from the embedding independent near one point. They are local coordinates on the dense open set where \(D=\det A\ne0\), \(A_{ij}=\Gamma(u_i,u_j)\). Use the derivatives in these local coordinates on that open set. They commute, act on \(F\) by the inverse matrix formula of UD2, and make \(F\) a differential field generated by the finitely many \(x_i,A_{ij}\). It is a finite algebraic extension of \(K\). Indeed the derivatives of the \(t_i\) and these finitely many generators already generate a finite ordinary extension of \(K\). Differentiating minimal polynomials in characteristic zero proves it is stable under all the derivatives. Write \(D_F=[F:K]\).

For a scalar fully local presentation let \(v_s\) be its orthonormal site vectors in the smooth Hilbert space, \(v_o=1\). They are smooth since each lies in every domain of \(L^l\) by propagation and finite-support preservation. Put
\[
  \mathcal V=\operatorname{span}_{\mathbb C}\{v_s:s\in S\},
  \qquad
  \mathcal W=\operatorname{span}_{F}\{v_s:s\in S\}.
\]
The span over the field is taken in measurable functions and need not lie in \(L^2\). Given the specified separated placement write \(J_t\) for a common finite propagation bound of the multiplications by all \(t_i\), which exists by the commutator formula in [UD2](../dcet2/duality_dimension.md).

**Theorem LR.** In critical dimension \(n=q\) the rank \(h=\dim_F\mathcal W\) is finite, with
\[
                           D_F h\le q!(2J_t/a)^q .                \tag{LT5}
\]
In arbitrary finite dimension \(n\ge q\), the \(F\)-rank of the vectors in every ball of radius \(aR\) is \(O((1+R)^{n-q})\), uniformly over centers. These assertions hold also without a Euclidean placement for a polynomial graph ball estimate, using propagation radii in its metric and the corresponding ball bound in place of the packing constant.

In critical dimension choose an \(F\)-basis \(v=(v_1,\ldots,v_h)^\top\) among the site vectors, with \(v_1=1\). Then on a common dense open subset of \(M\) all the site vectors are analytic. This open subset has complement in the zero set of a single nonzero real analytic function. The basis solves a flat first-order system on it
\[
          \partial_i v=B_i v,\qquad B_i\in\operatorname{Mat}_h(F),
 \qquad
      \partial_iB_j-\partial_jB_i+B_j B_i-B_i B_j=0.               \tag{LT6}
\]
Every other site vector is a row over \(F\) applied to this basis, with smooth extension on \(M\). In particular no family in \(\mathcal V\) of nonzero functions with pairwise disjoint supports has more than \(h\) members. Nor can any finite-support vector have infinitely many algebraically independent derivatives over \(F\) on the regular set.

**Proof of the rank estimate.** Take a finite subset of \(h'\) site vectors independent over \(F\) in a ball of radius \(aR\). Choose a \(K\)-basis \(b_1,\ldots,b_{D_F}\) of \(F\) lying in the complexified gradient algebra, by clearing a common denominator. Each multiplication by \(b_i\) has propagation bounded by a fixed \(J_b\). The functions
\[
                 t^\alpha b_j v_s,\qquad
               |\alpha|\le l,\quad 1\le j\le D_F
\]
for these \(h'\) sites are independent over \(\mathbb C\), by the three independence conditions over \(F,K,\mathbb C\) in succession. They fit within the enlarged ball. Packing gives
\[
          h' D_F\binom{l+q}{q}
                  \le (1+2R+2J_b/a+2lJ_t/a)^n .                 \tag{LT7}
\]
For \(n=q\) fix the finite subset and send \(l\) to infinity. For the general bound use \(l=\lceil1+R\rceil\). The same proof applies with graph balls. Disjointly supported nonzero functions are independent over \(F\), since any nonzero field element is nonzero almost everywhere.

**Proof of the system.** For each site vector \(v_s\),
\[
         \partial_i v_s
            =\frac12\sum_j (A^{-1})_{ij}
                    \big((Lu_j)v_s-[L,M_{u_j}]v_s\big)
                            \quad(D\ne0).                         \tag{LT8}
\]
The functions \(Lu_j\) lie in \(F\) by the metric expression (5) in UD2. The commutators act inside \(\mathcal V\), so these derivatives belong to \(\mathcal W\). The product rule gives the same conclusion for rational linear combinations, away from their finitely many denominators. Choose the \(F\)-basis as stated. Equality of mixed partials and \(F\)-independence give (LT6). Here derivatives of functions defined almost everywhere are interpreted on the dense open subset where the finitely many expressions in use are smooth. Equality almost everywhere implies equality of these smooth representatives on that open set. In particular all iterated derivatives lie in the same finite-dimensional span, which gives the algebraic dependence assertion as well.

On the common open set where \(D\) and the finitely many denominators of the system are nonzero, the \(B_i\) are analytic. Take the product of squared moduli of these analytic denominators and \(D^2\) to obtain the claimed single exceptional equation. The basis is analytic there. For example integrate the analytic linear system from a point on radial segments in a coordinate ball. The iterated-integral series in the endpoint extends holomorphically locally by the factorial bound for its terms, and uniqueness gives the original solution on real points.

Each other \(v_s\) is smooth and satisfies a local identity \(Qv_s=P\) on that open set, with \(Q,P\) analytic and \(Q\) not identically zero on any open patch. Smooth divisibility implies analytic divisibility here. An elementary justification is useful. Center at a possible zero. Choose a closed real cube of directions \(w\) with nonempty interior where the first nonzero homogeneous part of \(Q\), of degree \(j\), is bounded away from zero. Along \(z w\) the analytic numerator vanishes to order at least \(j\) by smooth divisibility. After division by \(z^j\), the denominator stays bounded away from zero on a uniform complex disk for these directions. The Taylor terms of \(v_s\) of degree \(l\), evaluated at \(w\), are consequently bounded by \(C^{1+l}\) by Cauchy's estimate. This bounds all their coefficients by \(C'^{\,1+l}\). Indeed change the fixed real cube affinely to \([-1,1]^d\) and use the tensor-product Chebyshev expansion. Each coefficient is bounded by \(2^d\) times the supremum there by cosine orthogonality, and monomial coefficient sums grow at most exponentially in the degree by the three-term recurrence and the fixed affine substitution. Thus the Taylor series converges near the center, and multiplying by \(Q\) gives \(P\) by equality of Taylor coefficients. The sum equals \(v_s\) first off the zero set and then everywhere by continuity. This proves analyticity for every site on the same open set. \(\square\)

## 5. A restricted critical test and placement consequences

For analytic data a scalar dual in dimension \(q\) exists exactly when the following data can be found.

1. Choose a finite \(h\), the flat matrices (LT6) and a column \(v\) of \(F\)-independent global smooth functions beginning with \(1\), satisfying (LT6) off the exceptional set.
2. Choose countably many rows \(a_s\in F^{1\times h}\) including the coordinate rows. Require that \(a_s v\) extend to smooth functions on \(M\), orthonormal for the given volume. Use the first coordinate row as root.
3. Compute multiplication rows \(x_i a_s\). Compute the Laplacian row by the local metric formula of UD2, replacing \(\partial_i a\) in first derivatives by \(\nabla_i a=\partial_i a+aB_i\), and second derivatives by \(\nabla_i\nabla_j a\). Require every resulting row to be a finite complex linear combination of the \(a_t\). On the graph joining nonzero coefficients require \(e(X)\le q\).

All row equalities after a basis has been chosen are field identities. Global smooth extendibility and orthonormality remain real analytic and integral conditions. The test does not replace these by formal identities. Necessity is LR. For sufficiency the span includes \(1\) and is invariant under the coordinates, so contains the dense polynomial orbit. It also contains a core for the Laplacian. The calculated row identities give the exact generator on the transported domain. This proves the characterization. Unlike LT it has no infinite search over unrelated smooth functions, although it still requires a countable set of rows.

For a graph of exponent strictly below the candidate integer, and for the upper logarithmic envelope in [P](../dcet2/placement.md), the placement part is automatic. In the critical problem with \(q\) independent coordinates a root ball already has at least \(cR^q\) sites, so these strict upper tests cannot settle it. For a graph with exponent \(q\) that is vertex-transitive the placement condition is equivalent to quasi-isometry to \(\mathbb Z^q\) by [PT](../dcet2/placement_transitive.md). For support in the class of equal-dimensional manifolds of [PM](../dcet2/placement_manifolds.md) the same restriction holds when their dimension and asymptotic dimension are \(q\). An intrinsic scalar placement above the critical dimension is governed by [LS](localdual_support.md). No claim that all analytic data admit critical scalar placement follows from these criteria.
