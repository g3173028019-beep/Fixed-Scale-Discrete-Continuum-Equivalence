# Local algebraic restrictions on reversible rows at a two-dimensional branching multiplicity

For the unrestricted \(U(5)\to U(3)\times U(2)\) and \(Sp(4)\to Sp(3)\times Sp(1)\) problems, [PF7](frames.md) excludes low-order coherent copies. Here is a different obstruction, applying also to **generic orthogonal rotations** and generic Parseval copies. A prospective sharp realization must use directions having a bounded-order differential annihilator which is nonzero as an operator on the multiplicity space. The bound is independent of the high weight. The proof recovers the cost of the other representation factors even when a row is entangled between them or has many colliding energy labels.

The main spectral result is **BF8 in §8**. At a single tick for a list-scalar metric, even a genuine reversible realization in *any* finite dimension cannot resolve a noncentral invariant differential operator into uniformly bounded spectral packets. This covers every fixed differential order. Section 9 gives quantitative costs, including a linear sum-of-ranks bound. Read §§3, 7–9 for that argument. Sections 4–6 give independent low-order or restricted proofs, including two explicit nonrecurrent trajectories. The obstruction concerns methods for resolving the multiplicities. It does not determine the unrestricted reversible minima.

Throughout, let \(G=U(5)\) or \(Sp(4)\), \(K=U(3)\times U(2)\) or \(Sp(3)\times Sp(1)\) respectively, \(d=\dim G\). Use a separating complete band of a left-invariant metric on \(G\), and the mixed-time reversible comparison of [F](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_frame.md), on an infinite set of times with common bounded jumps or on a list of rational rank exceeding the placement dimension. A metric scalar on the indicated branching lists is an important special case. The row bound below does **not** require the eigenvalue to distinguish the lists. In particular one can use the bi-invariant metric on \(Sp(4)\).

Resolve the right Peter–Weyl factor just once, to \(K\). For a list \(\sigma=(\lambda,\beta)\), with \(\beta\) denoting the two child types together, the complex space of functions is
\[
    W_\sigma=S_\sigma\otimes B_\sigma,\qquad
    S_\sigma=V_\lambda^*\otimes V_\beta,\qquad
    B_\sigma=\operatorname{Hom}_K(V_\beta,V_\lambda).
\]
Call \(S_\sigma\) the spectator representation of the left \(G\) and right \(K\). The lattice rank \(r\), total number \(p\) of positive roots on the spectators, and their relation to \(d\) are

| Parent | \(d\) | \(r\) | \(p\) | \(d-r-p\) |
|---|---:|---:|---:|---:|
| \(U(5)\) | 25 | 9 | 14 | 2 |
| \(Sp(4)\) | 36 | 8 | 26 | 2 |

For \(U(5)\) the parent and child weight sums coincide. The exterior powers of the defining representation give five independent parent labels. At fixed parent the children of these powers are pairs of columns of respective heights \(a,b\), \(a+b\) fixed, \(0\le a\le3,\ 0\le b\le2\). Their differences generate every \(e_i-e'_j\) for a row in either child, by comparing \((i,j-1)\) to \((i-1,j)\). This gives four independent additional directions. For \(Sp(4)\) the primitive exterior power of order \(j=1,2,3,4\) on \(6+2\) gives respectively the children
\[
\begin{array}{c|l}
 1&(\omega_1,0),(0,1)\\
 2&(\omega_2,0),(\omega_1,1),(0,0)\\
 3&(\omega_3,0),(\omega_2,1),(\omega_1,0)\\
 4&(\omega_3,1),(\omega_2,0).
\end{array}
\]
Subtract the exterior power of order \(j-2\) from that of order \(j\), using symplectic contraction as in [SY4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chains.md). The first two rows give three independent differences and the third gives a fourth.

All roots are active and both local ratio ranks are therefore exactly two by [CH1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chains.md). In particular there are occurring lists \(\sigma_0\), regular in every factor, such that on their multiples
\[
                 \dim S_{N\sigma_0}\asymp N^p,\qquad
                 \dim B_{N\sigma_0}\asymp N^2.                   \tag{BF1}
\]
Take the degree supporting two independent local ratios with a common denominator and add spanning degrees to make all roots active. Their products and powers give the lower bound, the local polynomial slice the upper bound. We may replace \(\sigma_0\) by a further fixed multiple to make the ray algebra of \(B_{N\sigma_0}\) generated in degree one, as in [PF7](frames.md).

## 1. The restriction on every local row

Let \(\mathcal D=U(\mathfrak g_{\mathbb C})^K\), with its ordinary enveloping filtration, acting on the local multiplicity by the parent leg. For a counting-coordinate evaluation row \(h_x\) of the recovered reversible isometry, take its complex projection to \(W_\sigma\). In an arbitrary unitary translate of the highest direction of the spectator representation, retain that highest coefficient, obtaining \(v\in B_\sigma\). In the dual-row convention one uses the dual representation throughout. The dimension bounds are identical, since transposes reverse the filtered algebra.

**Theorem BF1.** For the lists of (BF1) and any \(n\)-coordinate reversible comparison as above,
\[
         \dim \mathcal D_{\le t} v
            \ \le\ C (1+t)^{\,n-d+2},\qquad 1\le t\le N .        \tag{BF2}
\]
Constants can depend on the comparison and the fixed ray. In particular the exponent is three in the proposed sharp dimension \(d+1\). For a spectral frame on a bounded-fiber \(d\)-grid with bounded-displacement lifts of measured multiplication as in PF4 or a one-sided synthesis as in NH, the exponent is two. The statement applies to every row, with no lower bound on its amplitude.

### 1.1. Operations of bounded cost

The span of rows in radius \(C t\) about \(x\) contains any word of length at most \(t\) on \(h_x\) using a fixed finite set of left or right Lie generators and multiplications by fixed representative functions. Indeed by [PF5–PF6](frames.md) the left generators and every polynomial in the band are accessible by fixed words in the Laplacian and mark multipliers. Separation and finite-dimensional translation spans make every representative function a polynomial in the band, by the isotypic projection argument of PF6. Right generators are combinations of left generators with representative coefficients from \(\operatorname{Ad}_g\). The row support and interpolation of [C](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_cost.md) give the local realization of those words. For an eigenframe this last step follows instead from the sparse lifts and diagonal energy. Every enveloping element of order \(t\), including any such invariant operator, thus has radius \(O(t)\) independently of its coefficients.

### 1.2. Selecting a list locally, including inside collisions

For every fixed \(A>0\) there is a differential operator \(P_{\sigma,t}\) of order \(O_A(1+t)\) acting by one on \(W_\sigma\) and by zero on all different lists with \(|\sigma'-\sigma|\le A t\). Its behavior outside that window is immaterial. The bound does not involve the size of the center \(\sigma\).

Here is a direct verification of the central-character calculus needed for these two families. For \(U(m)\) the symmetric power sums on the diagonal, and for \(Sp(m)\) the power sums of the squared coordinates, extend to invariant polynomials by traces of powers in the defining representation, with the obvious scalar change for the two opposite weights of the symplectic representation. Their enveloping symmetrizations are central. The scalar of a degree-\(k\) such operator on highest weight \(\eta\) is polynomial of degree at most \(k\) with top part the prescribed power sum. Reorder into negative, Cartan and positive factors and evaluate at the highest line, where any commutator lowers degree. To see shifted Weyl invariance, on a highest-weight Verma module a central operator has the same scalar polynomial. For a simple root \(\alpha\) with \(m_\alpha=\eta(H_\alpha)\) a nonnegative integer, the nonzero vector \(F_\alpha^{m_\alpha+1}v_\eta\) is highest of weight \(s_\alpha(\eta+\rho)-\rho\). This follows from the rank-one commutator and commutation with the other simple raisings. The two scalars agree. These hyperplanes as \(m_\alpha\) varies are Zariski dense, giving the shifted invariance polynomially. Consequently all polynomials invariant under the Weyl group in \(\eta+\rho\) of degree at most \(k\) are scalars of central operators of order at most \(k\), by generation by the power sums and induction on leading degree. Products of factors and the dual top label cause no change.

Collect all coordinate values of the shifted lists in the window and all their Weyl images, separately in each coordinate. There are \(O_A(1+t)\) values per coordinate, since the Weyl operations here are signed permutations or permutations of a fixed number of intervals of lattice values. A product of univariate Lagrange polynomials of total degree \(O_A(1+t)\) selects the shifted target. Sum its Weyl translates and normalize at the target. No two dominant shifted lists are in the same orbit. Apply the preceding calculus to the left \(G\) and right \(K\) actions. This proves the selector claim.

### 1.3. Recovering the full spectator cost

Write \(q=\Pi_\sigma h_x\). First apply elements of \(\mathcal D_{\le t}\) to obtain \(m_t=\dim\mathcal D_{\le t}v\) vectors whose highest spectator coefficients are independent. The operations act on \(B_\sigma\) alone and preserve every list. Next apply to each vector the same family of spectator lowering monomials, of order at most \(C t\), with independent values on the highest line of \(S_\sigma\). We can take at least \(c t^p\) such monomials by [PF8](frames.md) on \(S_\sigma\), (BF1), and reordering the words on the highest vector. This uses the translated root basis for the chosen highest direction.

All \(c t^p m_t\) or more resulting vectors are independent. In any dependence retain the highest occurring output weight of the monomials on the highest line, ordering weights by a strictly dominant generic functional. The lower components of the original vectors contribute strictly below their own monomial's highest output. At the retained weight, independence follows from the tensor product of the independent highest coefficients and the independent lowering outputs at that weight. Remove it and descend. This argument is why arbitrary entanglement between the spectator and the harder multiplicity costs no power of \(t\).

### 1.4. Recovering the list lattice, without selecting remote tails

Choose nonzero functions \(g_1,\ldots,g_r\) of linearly independent single lists. Multiplication by \(g^a=\prod_i g_i^{a_i}\), \(0\le a_i\le t\), has bounded list displacement \(C t\), by the small tensor rule for each fixed function. Its top projection on \(W_\sigma\) maps into the list \(\sigma+\sum_i a_i\deg g_i\) and is injective. To see this, pull the functions to \(G\times K\) by \((u,k)\mapsto uk\) and take the Cartan product at both factors. A common translate makes the highest components of two nonzero single-list functions nonzero simultaneously. Their product is a nonzero analytic function at the sum of the highest weights, and lower types cannot contain those weights, as in [CC4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md). Each \(a\) therefore gives the same dimension of outputs in its top projection. The top lists are distinct, and a linear order strictly respecting dominance gives independence across all \(a\).

To apply this argument on the original row, first use \(P_{\sigma,t}\) with \(A>2C\), then the operations of §1.3, then the stated multiplications. Finally look only at the projection of the resulting local span to the lists within distance \(Ct\) of \(\sigma\). This last projection is for the rank estimate alone. It deletes all contributions from input lists beyond the selector window by the displacement bound. Thus the dimension of the span of the rows in radius \(C't\) is at least \(c(1+t)^{p+r}m_t\). Euclidean packing bounds the same dimension by \(C''(1+t)^n\). Substitution of \(p+r=d-2\) proves BF1.

## 2. Generic vectors need a whole extra dimension

**Theorem BF2.** Write \(F_N=B_{N\sigma_0}\) and let \(\mathcal D_{\le t}(N)\) denote the image of the filtered invariant algebra on \(F_N\). On the ray fixed above there are constants \(c,C>0\) with
\[
\begin{split}
  \dim\mathcal D_{\le Ct}(N)&\ge c t^4
                                          &&(1\le t\le N),\\
  \operatorname{rank}T &\ge \dim F_{N-u}
          &&(0\ne T\in\mathcal D_{\le u}(N),\ 0\le u\le N),\\
  \dim\mathcal D_{\le Ct}(N)v&\ge c\min(t^4,N^2)
                                      &&(1\le t\le N)
\end{split}                                                       \tag{BF3}
\]
where the third line holds on a Zariski open dense set of \(v\in F_N\). The same holds on the dual. The estimate for every nonzero operator is uniform over all linear combinations, including operators whose coefficients vary with \(N\).

Thus for \(n\le d+1\) there is a **fixed order** \(t_0\), depending on the proposed comparison, such that for all sufficiently large \(N\), every row component \(v\) in BF1 has
\[
                        T v=0
                   \quad\text{for some}\quad
                   0\ne T\in\mathcal D_{\le t_0}(N).             \tag{BF4}
\]
More precisely these components belong to an algebraic cone of dimension \(O(N)\) inside a space of dimension comparable to \(N^2\), including the zero vector. This holds simultaneously for every choice of translated spectator highest direction. In particular lifting generic orthogonal or Parseval copies fails even if their ordinary covariance is exactly right. The assertion refers to generic directions in the fixed multiplicities, with no restriction on unrelated blocks. It does not exclude a basis or a frame entirely contained in the exceptional cones.

### 2.1. Order needed to span the matrix algebra

Use [PF8 §§9.1–2](frames.md) on the left regular action of \(\mathcal D\) on \(\operatorname{End}(F_N)\) with cyclic vector the identity. All matrix units are reached at order \(O(N)\) by averaging the parent matrix preimages. The graded ring of the filtered invariant algebra is commutative and finitely generated. Hence the down-set estimate there applies with total cardinality \((\dim F_N)^2\asymp N^4\), exponent four and radius scale \(N\). In that estimate the small cube is contained in **filtration degree** \(O(t)\). This proves the first line. For an upper bound on the dimension at fixed \(t_0\), the corresponding filtration space before taking any representation is finite dimensional independently of \(N\).

### 2.2. A uniform rank lemma for differential operators

Use the graded realization \(F=\bigoplus_N F_N\) by the local highest functions, generated in degree one as in [PF7](frames.md), and write \(d_N=\dim F_N\). Here is a general bound for such a graded domain, on any connected analytic manifold with analytic differential actions. For a nonzero differential map \(T\) on \(F_N\) of order at most \(u\le N\), there exists a nonzero linear section \(\ell\in F_1\) such that
\[
                     \ker T\cap \ell^u F_{N-u}=0 .               \tag{BF5}
\]
The rank is therefore at least \(d_{N-u}\). On the dual this rank conclusion follows by transpose.

Indeed, choose \(x_0\ne0\) in \(F_1\), and take a maximal independent set of differentials of ratios \(z_i=x_i/x_0\), \(x_i\in F_1\), on a regular patch of the local complexification. Every \(h/x_0^N\) for \(h\in F_N\) is locally a holomorphic function of \(z\). This follows in product coordinates because all degree-one ratios have differentials vanishing on the other coordinate directions and the algebra is generated in degree one. Choose the patch where some \(Th\) is nonzero, possible by analyticity. Fix the other local coordinates there. Applying \(T\) to \(x_0^N p(z)\) and restricting the output to this slice gives a nonzero differential operator in \(z\) of order \(j\le u\), by the chain rule. The zero-order case gives injectivity directly. For \(j>0\) choose a regular point of the leading symbol and an affine coordinate \(w\), vanishing at the point, for which the coefficient of \(\partial_w^j\) is nonzero there. This is possible by evaluating the symbol on an appropriate covector.

A holomorphic solution of the resulting homogeneous equation which vanishes to order \(j\) on \(w=0\) vanishes identically near the point. Solve for \(\partial_w^j\) and differentiate the equation successively in \(w\). Every higher normal derivative on the hyperplane is zero by induction, using tangential derivatives of the earlier zero functions. Now \(\ell=x_0 w\) is a degree-one section, and every member of \(\ell^u F_{N-u}\) gives such vanishing Cauchy data after normalization. Zero on the slice implies zero on the ambient patch since the normalized function depends only on \(z\). Analytic continuation gives (BF5).

In particular \(\dim\ker T\le d_N-d_{N-u}=O(uN)\) here for \(1\le u\le N\), by the eventual degree-two Hilbert polynomial of [PF9](frames.md). No lower bound on a nonzero matrix entry and no assumption about joint diagonalizability of these operators is involved.

### 2.3. Exceptional directions

For a linear family \(\mathcal T\) of operators on a complex \(D\)-space with \(\dim\mathcal T=m\) and rank at least \(h\) on every nonzero member, the set of vectors killed by some nonzero member has dimension at most \(D-h+m-1\). Indeed parameterize operators projectively and cover them by the finite choices of an invertible \(h\)-minor. In each piece the kernel equations solve for \(h\) coordinates rationally in terms of the other \(D-h\) coordinates and the operator parameters. Equivalently the exceptional set is where the \(m\) images under a basis of \(\mathcal T\) are dependent, a closed determinantal condition.

Use a subspace of \(\mathcal D_{\le Ct}(N)\) of dimension \(\lfloor c_1 t^4\rfloor\) with small \(c_1\) when \(t\le c_2\sqrt N\), taking the identity alone if necessary. The first two lines of (BF3) imply the evaluation map on that subspace is injective for generic \(v\). Intersect these finitely many open dense sets at each \(N\) and use monotonicity beyond the square-root scale. This gives the third line. For (BF4), choose a fixed integer \(t\) large enough that the first line of (BF3) is larger than the right side of (BF2) at \(Ct\), since the exponents are four and at most three. Take \(t_0=\lceil Ct\rceil\). The image dimension at this **fixed** order is bounded independently of \(N\). The second line and the same incidence bound give dimension \(O(N)\) for the exceptional cone.

In real comparisons the complex direction test remains substantive. The projection of the real spectral space containing the specified block and its conjugate has complex span the entire block, and contraction with any fixed nonzero spectator is onto after complexification. Any real linear space with complex span the whole target is Zariski dense there, by polynomial uniqueness on a real basis. Thus the determinantal exclusions cannot be avoided merely by imposing the real structure.

There is also a necessary lower bound on how many order-\(t_0\) annihilators a proposed scheme uses. The contracted rows span \(F_N\) for every fixed nonzero spectator contraction, by separation or surjectivity of the spectral synthesis. At the coherent contractions of BF1 each is killed by some nonzero member of the fixed-order operator image, but a single such kernel has dimension \(O(N)\) by (BF5). Hence covering all these directions needs at least \(cN\) different kernels. In this statement the operators may be chosen anew for each degree.

## 3. A stronger obstruction to spectral packets

A natural way to resolve these multiplicities is to diagonalize extra \(K\)-invariant operators in the parent enveloping algebra. There is an obstruction even when the extra operators have simple orthogonal spectra and the proposed rows are allowed to mix packets of eigenvalues. We first prove an algebraic symbol test for it. It uses no positivity of the extra operator.

Let \(D\) be a formally self-adjoint invariant differential operator on the group, acting by right differentiation in \(U(\mathfrak g_{\mathbb C})^K\), of order \(m\ge2\). It acts by a Hermitian matrix on each list. Write \(p\) for its real principal symbol, with the convention that a self-adjoint momentum \(-i\partial_x\) has symbol \(\xi\). Work on the metric and comparison of BF1. In addition, for a metric scalar on the indicated lists, allow a reversible comparison at just **one** time with all words and bounded jumps, without any high-energy cutoff assumption.

**Theorem BF3.** Suppose that for every row \(h_x\) and every list \(\sigma\), the vector \(\Pi_\sigma h_x\) uses at most \(B\) distinct eigenvalues of \(D|_{W_\sigma}\), uniformly in both indices. Then each component of the group position and the body momentum along **every** trajectory of \(p\) is a finite trigonometric polynomial in time, with a uniform bound on the number of terms. The conclusion holds also for local eigenframe lifts as in BF1. In particular, if the classical Euler equation of \(p\) has even one nonrecurrent momentum trajectory, the proposed packet size must be unbounded in any such construction.

### 3.1. Local operations in a single list

Both \(D\) and Lie derivatives acting within a list have the local row identities of [PF7](frames.md). For the one-tick variant, a fixed differential expression on an input in a specified list visits only a bounded number of neighboring lists and hence of numerical energies. The interpolation of [PF5 §6.3](frames.md) applies to the entire expression. In particular a Lie derivative \(A\) on the right, even one changing the child type, satisfies
\[
               \Pi_\tau A\Pi_\sigma h_x
                   \in\operatorname{span}\{\Pi_\tau h_y:y\in B_a(x)\}
                                                                     \tag{BF6}
\]
with a common \(a\). To see this, fix the output \(\tau\), test on \(w\in W_\tau\) and apply \(A^*\). This action changes the child type by one of boundedly many shifts, since the Lie algebra is a fixed \(K\)-module, and leaves the parent type unchanged. Project to the input \(\sigma\) by the selector of §1.2 on that bounded window. This entire adjoint expression has uniformly bounded word length, although its coefficients depend on the two lists. This proves (BF6) by testing against the row. The same calculation without one-time interpolation applies in the mixed comparison. The radius for a fixed product of such operations grows at most linearly in the product length.

For each list split every projected row into its occupied \(D\)-eigenvectors by polynomials of degree \(<B\) in \(D\). This only costs a fixed radius. They span \(W_\sigma\) by separation and the reached isometry. On any one of these vectors the output of \(A\) is supported in at most a fixed number \(b\) of \(D\)-eigenvalues in total: there are only boundedly many target lists, each has (BF6) with a fixed larger ball, and each row in that ball has the stipulated packet size there. This derivation does not require the extra operator \(D\) to commute with the actual heat.

### 3.2. A differential rank test

Let \(E_N\) be the space of polynomials through degree \(N\) in entries of the defining group representation and their conjugates, restricted to the compact group. It is finite dimensional, contains constants, and is left and right translation invariant, hence a sum of full Peter–Weyl blocks. Its dimension \(e_N\) satisfies \(e_{N-j}/e_N\to1\) for each fixed \(j\), by homogenizing with an extra generator for the unit and the elementary Hilbert series argument of [PF9](frames.md). All the Lie derivatives and \(D\) preserve \(E_N\).

For a real body momentum coordinate use the corresponding self-adjoint first-order operator \(A\), with symbol \(a\). Form the matrix
\[
                 Q_{ij}=\operatorname{ad}_D^{\,i+j} A,
                              \qquad 0\le i,j<k .
\]
On each \(D\)-eigenvector of the preceding spanning family, with eigenvalue \(\lambda\), the \(k\) input columns yield combinations of at most \(b\) vectors of the form
\[
                \big((\nu-\lambda)^i \Pi_\nu^D A v\big)_{i<k}.
\]
Here the exponent zero is interpreted as one. Select an independent subfamily on \(E_N\). Then \(\operatorname{rank}(Q|_{E_N^{\oplus k}})\le b e_N\).

The orders of the entries are at most \(a_i+b_j\) with \(a_i=(m-1)i\), \(b_j=(m-1)j+1\). Their symbols of those orders are \(i_{\mathbb C}^{-(i+j)} H_p^{i+j}a\), where \(i_{\mathbb C}=\sqrt{-1}\) and \(H_p\) denotes Hamiltonian differentiation, up to the common choice of bracket sign. This is the differential commutator rule from the product formula for the highest derivatives. The phases are just row and column factors.

If the determinant of this symbol matrix is nonzero at a real covector, choose a real linear combination \(w\) of defining entries and their conjugates, plus a constant, vanishing at that point with differential the given covector. Such combinations exist because the defining representation embeds the group. Complete \(w\) to real analytic coordinates there. The matrix of pure normal coefficients of degrees \(a_i+b_j\) is invertible along an open part of \(w=0\).

For \(M=\max_i a_i+\max_j b_j\), the operator \(Q\) is injective on \((w^M E_{N-M})^{\oplus k}\). Indeed suppose \(Qu=0\) there with \(u\ne0\). Let \(s\) be the least order in \(w\) of a component \(u_j\), minus its associated \(b_j\), minimizing the differences \(\operatorname{ord}_w u_j-b_j\). This is finite by analyticity on the connected group and \(s\ge\max_i a_i\). In row \(i\), the coefficient of \(w^{s-a_i}\) comes only from the pure normal terms of the indicated orders acting on the coefficients of \(w^{s+b_j}\) of \(u_j\). Their matrix is the invertible normal symbol with row and column factors \(1/(s-a_i)!\) and \((s+b_j)!\). The coefficients must all vanish, contradicting the choice of \(s\). Multiplication by \(w^M\) is injective, so the matrix rank is at least \(k e_{N-M}\).

Taking \(k>b\) and then \(N\) large shows that every such leading Hankel determinant of \(H_p^j a\) vanishes identically. For clarity, the same proof with any chosen increasing derivative indices in place of \(0,\ldots,k-1\) on the two axes yields every minor of size \(>b\), with the orders and \(M\) changed accordingly. For a component of the position, take \(A\) to be multiplication by a real or imaginary defining coordinate. It has fixed finite list displacement, and (BF6) holds by the same adjoint argument. In the proof replace \(b_j\) by \((m-1)j\). The target space may be \(E_{N+1}^{\oplus k}\), which changes neither rank estimate.

### 3.3. Consequence for the flow

At any initial state the infinite Hankel matrix of derivatives of its body momentum coordinate therefore has rank at most \(b\). Its successive columns satisfy a constant-coefficient recurrence, since deleting the first entry shifts each column to the next. The analytic trajectory solves the corresponding scalar differential equation locally by the Taylor series, hence on the entire real time axis by continuation. The body momentum follows a Lie–Poisson equation \(\dot X=[X,\nabla p(X)]\) up to bracket convention. Its coadjoint orbit is compact, so it is globally defined and bounded. A bounded exponential polynomial on the entire line has only purely imaginary exponents and constant polynomial prefactors. This proves BF3.

## 4. The cubic missing label for \(U(5)\) is impossible

**Theorem BF4.** In the unrestricted \(U(5)\to U(3)\times U(2)\) split, no nonscalar Hermitian \(K\)-invariant missing-label operator of order at most three can have uniformly bounded spectral packets as in BF3. Here nonscalar means not scalar on every branching list. Thus even an arbitrary rotation mixing a bounded number of its eigenspaces per row is excluded, with no bound on individual eigenspace dimensions. This is a necessary condition for the physical reversible comparison itself, including the single-tick case of BF3. It also excludes sparse spectral lifts built in this way. It does not prove impossibility for arbitrary rotations depending on the list.

Identify the compact Lie algebra dual with Hermitian matrices by the trace pairing. Use the blocks
\[
                   X=\begin{pmatrix} A&C\\ C^*&B\end{pmatrix},
              \qquad P(X)=\operatorname{tr}(A C C^*).
\]
Let \(D_0\) be the symmetric quantization of \(P\) in self-adjoint right momenta. It commutes with \(K\). Up to the direction of time, the principal Euler equation is
\[
       \dot X=i[X,\nabla P(X)],\qquad
       \nabla P=\begin{pmatrix}CC^*&AC\\ C^*A&0\end{pmatrix}.
\]
Thus \(A,B\) are fixed and
\[
                      \dot C=i(A^2 C-A C B-C C^* C).
\]
Set \(A=\operatorname{diag}(1,-1,0)\), \(B=\operatorname{diag}(1,-1)\), and take the last row of \(C\) zero with upper two rows the symmetric matrix having diagonal \(x\) and off-diagonal \(y\). These conditions are preserved. Diagonalize this two-by-two matrix by the constant sum and difference basis and put \(u=e^{-it}(x+y)\), \(v=e^{-it}(x-y)\). They satisfy
\[
                    i\dot u=v+|u|^2 u,\qquad
                    i\dot v=u+|v|^2 v .
\]
In real variables \(a+ib=2u\overline v,\ z=|u|^2-|v|^2\), differentiation gives
\[
                  \dot a=z b,\qquad \dot b=z(2-a),\qquad
                  \dot z=-2b .
\]
For \(u(0)=2,\ v(0)=0\) the solution is
\[
             a=4\tanh^2(2t),\qquad
             b=4\operatorname{sech}(2t)\tanh(2t),\qquad
             z=4\operatorname{sech}(2t).
\]
Substitution checks the equations and the initial values. If every momentum entry were trigonometric, so would be \(z\). A finite trigonometric polynomial tending to zero at positive infinity vanishes identically, by its time-averaged squared modulus. This contradicts \(z(0)=4\). Theorem BF3 excludes packets for \(D_0\).

It remains to check that this covers **all** order-three possibilities. Modulo polynomials in the traces of powers of \(A,B,X\), the space of invariant polynomials through degree three is spanned by \(P\) alone. Indeed diagonalize \(A,B\) independently. The central phases force the same number of \(C\) and \(\overline C\) factors. The separate diagonal phases leave, at this degree, only terms \(|C_{ij}|^2\) multiplied by an affine form in the two lists of eigenvalues. Row and column permutations leave just the two indexed eigenvalues and the two total traces in that affine form. The pure block terms are symmetric polynomials. Finally
\[
 \operatorname{tr} X^2=\operatorname{tr}A^2+\operatorname{tr}B^2+2\operatorname{tr}(C C^*),
 \qquad
 \operatorname{tr} X^3=\operatorname{tr}A^3+\operatorname{tr}B^3
                           +3P+3\operatorname{tr}(B C^*C).
\]
All trace polynomials used in this reduction lift, at the same order, to products of central operators of the parent and child. They act by scalars within each list. Subtracting leading symbols and descending in order therefore writes any operator in question as \(\kappa D_0\) plus list scalars. For a nonscalar operator \(\kappa\ne0\), so its per-list eigenspaces are exactly those of \(D_0\). This proves BF4.

The proof works for any unitary split of sizes at least two, with zero rows and columns added to the displayed momentum. In particular it explains why the known sharp solution at \(2+2\) by orthogonal order layers cannot simply be replaced by cubic eigenvectors. A polynomial of fixed degree in the cubic with central coefficients also cannot work if its specialization on every list is a nonconstant polynomial: any one of its eigenvalues accounts for at most that degree many cubic eigenvalues.

## 5. The quartic missing label for \(Sp(4)\) is impossible

**Theorem BF5.** For \(Sp(4)\to Sp(3)\times Sp(1)\), every nonscalar Hermitian invariant missing-label operator through order four fails the bounded-packet test of BF3. This includes the ordinary bi-invariant group heat, already at a single tick, resolving the right factor by this split. The proof works for \(Sp(n)\to Sp(n-1)\times Sp(1)\) for all \(n\ge3\).

Use skew-Hermitian quaternionic matrices with pairing \(-\operatorname{Re}\operatorname{tr}(XY)\) and set
\[
          X=\begin{pmatrix} A&C\\ -C^*&b\end{pmatrix},
             \qquad b\in\operatorname{Im}\mathbb H,\quad
             P(X)=\|A C\|^2 .
\]
Here \(C\) is one column. Put \(s=C^*C\), \(S=C C^*\) and \(w=C^* A C\), so \(s\) is real and \(w\) is imaginary. The gradient of \(P=-\operatorname{Re}(C^* A^2 C)\) has diagonal blocks \(AS+SA,0\) and upper off-diagonal block \(-A^2 C\). Hence \(\dot X=[X,\nabla P]\) keeps \(A,b\) fixed and gives
\[
                \dot C=-A^3 C+A^2 C b-s A C-C w .              \tag{BF7}
\]
Choose \(A=\operatorname{diag}(\mathbf i a_j)\) with real \(a_j\), and \(b\) parallel to the unit quaternion \(\mathbf i\). Each component length \(|C_j|\) is constant, since (BF7) acts on that component by left and right imaginary scalars. Put \(p_j=a_j\overline C_j\mathbf i C_j\). The left terms in (BF7) commute with \(\mathbf i\), giving
\[
           \dot p_j=[a_j^2 b+w,p_j],\qquad w=\sum_j p_j .
\]
The bracket is twice the ordinary cross product on imaginary quaternions.

Take \(a_1=2,\ a_2=1,\ b=2\mathbf i/3\), with the other components zero. Use initial components so that \(p_1=p_2=\mathbf j\), possible by quaternionic conjugation and \(|C_j|^2=1/a_j\) for \(j=1,2\). In time \(\tau=2t\), remove the common rotation of angular vector \(5\mathbf i/3\) about the \(\mathbf i\)-axis. The two unit vectors in this rotating frame, called \(P_1,P_2\), satisfy
\[
                  P_1'=(P_2+\mathbf i)\times P_1,\qquad
                  P_2'=(P_1-\mathbf i)\times P_2 .
\]
Rotation by \(\pi\) about \(\mathbf j\) exchanges the equations and the initial data. Thus in oriented axes \((\mathbf j,\mathbf k,\mathbf i)\) we have \(P_1=(x,y,z)\), \(P_2=(x,-y,-z)\). The reduced equations and their solution are
\[
\begin{split}
     x'&=-y,\qquad y'=x(1-2z),\qquad z'=2xy,\\
     x&=\operatorname{sech}\tau,\qquad
     y=\operatorname{sech}\tau\tanh\tau,\qquad z=\tanh^2\tau .
\end{split}
\]
Direct substitution verifies the initial values and signs. The \(z\) coordinate is unchanged by the common rotation. It is a real quadratic expression in the entries of \(C\), has a limit and is nonconstant. This contradicts BF3 for the symmetric quantization of \(P\).

To classify the symbols, diagonalize \(A=\operatorname{diag}(\mathbf i a_j)\), \(b=\mathbf i b_0\). In a polynomial invariant of degree through four, terms depending only on \(A,b\) are generated by the traces of even powers, using permutations and sign changes. The central element \((-I,1)\) forces the number of \(C\) factors to be even. With four such factors the invariant is a multiple of \(s^2\) by transitivity on the quaternionic unit sphere. With two, write \(C_j=z_j+\mathbf j w_j\) for complex \(z_j,w_j\). The independent left diagonal phases and the right phase leave only \(|z_j|^2,|w_j|^2\). Reversing the sign of \(a_j\) interchanges the two moduli in that row, while reversing the sign of \(b_0\) interchanges them in every row. The coefficient of their sum is therefore even in all the variables. The coefficient of their difference is odd in \(a_j\) and \(b_0\), even in the other variables. Permutation invariance and the remaining degree at most two leave, apart from products of \(s\) with block invariants, just
\[
                 P=\sum_j a_j^2|C_j|^2,\qquad
                 Q=\operatorname{Re}(C^* A C b)
                      =-\sum_j a_j b_0 (|z_j|^2-|w_j|^2).
\]
The scalar \(s\) follows from the three quadratic traces. Squaring \(X^2\) gives
\[
 \operatorname{Re}\operatorname{tr} X^4
     =\operatorname{Re}\operatorname{tr} A^4+|b|^4
                         +4P+4s|b|^2+2s^2-4Q .
\]
Thus modulo parent and child central symbols only \(P\) is needed. As in BF4 subtract central lifts in descending order. Every nonscalar operator through order four is a nonzero multiple of the chosen quantization plus operators scalar on the lists. The obstruction therefore applies to each such operator.

## 6. A two-by-two restriction excludes selectors of arbitrary order

The cubic is only the first unitary obstruction. A large class of principal symbols can be excluded by reducing the Euler equations at regular two-by-two blocks and inspecting a weighted leading equation. We give the proof because testing a special low-order polynomial alone would not justify this conclusion.

**Theorem BF6.** Take a real \(U(p)\times U(q)\)-invariant polynomial Hamiltonian on Hermitian matrices of size \(p+q\), \(p,q\ge2\). Suppose all body momentum entries along all its Euler trajectories have uniformly finite trigonometric expansions. Freeze all but two axes in each block by giving the other axes arbitrary scalar diagonal entries and putting their cross terms equal to zero. On the remaining four axes the restricted Hamiltonian is constant at generic fixed values of the spectra of \(A,B,X\). Equivalently its restriction on that regular set is a function only of those three spectra and the frozen entries.

In particular a principal symbol varying over a regular reduced two-by-two surface cannot be a bounded-packet selector of BF3, whatever its order. The restriction is a necessary test only. A polynomial can vanish on all these four-axis slices without vanishing on the full \(3+2\) problem.

### 6.1. Coordinate algebra of the reduced surface

The four-axis slice is preserved because the independent phase rotations of the omitted axes fix it and the diagonal spectators remain constant. Diagonalize the two active blocks as \(A=\operatorname{diag}(a_1,a_2)\), \(B=\operatorname{diag}(b_1,b_2)\), where \(a=a_1-a_2\ne0,\ b=b_1-b_2\ne0\). They are conserved along the flow, by invariance. For the active cross block \(C\) use
\[
 \begin{split}
    r_{ij}&=|C_{ij}|^2,\qquad \xi=C_{11}C_{22}\overline{C_{12}C_{21}},\\
    s&=\sum r_{ij},\qquad
    m=\sum (a_i+b_j)r_{ij},\qquad
    k=\sum a_{3-i}b_{3-j}r_{ij}-|\det C|^2,\\
    u&=\sum a_i r_{ij},\qquad v=|\det C|^2,\qquad y=2ab\operatorname{Im}\xi .
 \end{split}
\]
The three constants \(s,m,k\) encode the remaining spectral data of \(X\). Indeed in \(\det(z-X)\) the correction to \(\det(z-A)\det(z-B)\) is
\[
              -\sum r_{ij}(z-a_{3-i})(z-b_{3-j})+v.
\]
Its three coefficients give precisely these constants by an invertible affine change with the block spectra fixed.

Write \(R=r_{11}+r_{12}\), \(S=r_{11}+r_{21}\) and \(r=r_{11}\). Then
\[
       R=(u-a_2s)/a,\qquad S=(m-u-b_2s)/b,\qquad
       ab r=k+v-a_1b_1s+a b_1 R+a_1 b S .
\]
Put \(D_1=r(s-R-S+r)\), \(D_2=(R-r)(S-r)\). We have \(2\operatorname{Re}\xi=D_1+D_2-v\) and
\[
      y^2=W(u,v)
         =a^2 b^2\big(-(sr-RS)^2+2v(D_1+D_2)-v^2\big).
                                                                   \tag{BF8}
\]
Every invariant polynomial on this slice is a polynomial in \(u,v,y\) at fixed constants. Indeed monomials invariant under the independent row and column phases reduce to products of \(r_{ij},\xi,\overline\xi\): after canceling opposite powers at each entry the remaining difference matrix has zero row and column sums and is a multiple of the signed four-cycle. This proof permits coefficients depending on the diagonal entries of the blocks.

At positive \(r_{ij}\) and \(\operatorname{Im}\xi\ne0\), the five variables \(s,m,k,u,v\) range over an open set and both signs of \(y\) occur. This follows by varying the four moduli and the angle of \(\xi\), then using the displayed inversion. Consequently polynomial identities on the real reduced data also hold in the complex algebra modulo (BF8), by reducing to \(f(u,v)+y g(u,v)\) and using both signs. It suffices to use the generic choices of the constants in this open family.

The Poisson bracket on the reduced algebra, in the convention of §4, is
\[
                    \{u,v\}=-y,\qquad
                    \{u,y\}=-W_v/2,\qquad
                    \{v,y\}=W_u/2 .
\]
For the first identity differentiate \(v\) by the flow of \(u\) in §4. The \(A^2 C\) and \(C C^* C\) terms rotate the determinant by phases and only \(-iA C B\) changes its norm, giving \(-2ab\operatorname{Im}\xi\). The other identities follow from (BF8). All spectra are central in this invariant algebra. For the block spectra this follows because their Hamiltonian fields are infinitesimal block conjugations. Thus the calculation at diagonal blocks determines the bracket for all the restricted invariant polynomials.

### 6.2. Leading equation and its two-variable parametrization

Assign weights \(3,4,6\) to \(u,v,y\). In (BF8), \(r\) has leading part \(v/(ab)\) and \(RS\) has leading part \(-u^2/(ab)\). The weight-twelve part of \(W\) is
\[
                              W_0=4v^3-u^4.
\]
Let \(h\) denote the restricted Hamiltonian, reduced to degree at most one in \(y\). If it is nonconstant, its highest weighted part \(h_0\) has positive degree \(w\) and is nonzero modulo \(y^2=W_0\).

By the trajectory hypothesis every fixed polynomial in the entries, in particular \(u,v,y\), has uniformly finite translate rank. Thus the derivative Hankels of all three coordinates for the derivation \(\{h,\cdot\}\) have all minors of sufficiently large sizes zero identically in (BF8). These are polynomial identities. They hold also on the leading surface \(y^2=W_0\) for the derivation of \(h_0\). Indeed replace \(u,v,y\) by \(T^3 u,T^4 v,T^6 y\), divide the defining equation by \(T^{12}\), divide the Hamiltonian by \(T^w\), and rescale the original derivation by \(T^{1-w}\). The resulting bracket has the same formulas with \(T^{-12}W(T^3u,T^4v)\). Nonzero scaling of time and amplitudes preserves the rank identities by row and column factors. Reduction to degree one in \(y\) uses a monic relation, so passage to the leading coefficients preserves all the zero identities.

One can test this last surface explicitly. Put
\[
 \begin{split}
    f_6&=x z(x^4-z^4),\\
    f_8&=x^8+14x^4z^4+z^8,\\
    f_{12}&=x^{12}-33x^8z^4-33x^4z^8+z^{12}.
 \end{split}
\]
Direct expansion gives \(f_8^3-f_{12}^2=108 f_6^4\) and
\(\partial(f_6,f_8)/\partial(x,z)=-8 f_{12}\). Hence
\[
          (u,v,y)=(108^{1/4} f_6,\ 4^{-1/3} f_8,\ f_{12})
\]
maps the plane dominantly to the leading surface. The Jacobian gives the indicated bracket up to a fixed nonzero scalar, the other brackets following from the defining relation. Dominance follows from independence of the first two coordinates and irreducibility of \(y^2-4v^3+u^4\).

### 6.3. A finite complex singularity contradicts the Hankels

The pullback \(H\) of \(h_0\) is a nonzero homogeneous binary form of degree \(2w\). The three displayed forms are invariant under
\[
      (x,z)\mapsto(i x,-i z),\qquad (x,z)\mapsto(z,-x),\qquad
      (x,z)\mapsto
         \big(\zeta(x+z),\overline\zeta(-x+z)\big)/\sqrt2,
                         \qquad \zeta=e^{i\pi/4}.
\]
Substitution checks \(f_6,f_8\) and the Jacobian checks \(f_{12}\), since the transformations have determinant one. On the projective line the first two transformations have no common fixed point, and the only invariant two-point sets for them are \(\{0,\infty\},\{1,-1\},\{i,-i\}\) in \(x/z\). The third permutes these sets cyclically. Thus \(H\) has at least three distinct projective roots. Some root has multiplicity \(e<\deg(H)/2\).

Use determinant-one coordinates near this root so that \((x,z)=(R,Rq)\) and \(H=R^l\phi(q)\), \(l=\deg H\), with \(\phi\) vanishing to order \(e\) at zero. On a branch of \(H=1\), \(R=\phi(q)^{-1/l}\). The Hamiltonian equation for the plane gives \(dq/dt=c l/R^2\) for a nonzero constant \(c\), by Euler's formula for \(H\). Along a small ray toward \(q=0\) the integral of \(dt/dq\) converges, since \(2e/l<1\). But \(R\) tends to infinity, and at least one of the coordinates \(u,v\) diverges, since \(f_6,f_8\) have no common projective zero.

This is impossible. At any regular starting point of the branch, the Hankel identities of §6.2 imply that the three coordinate germs have constant-coefficient linear differential equations as in §3.3. They extend to entire functions of complex time. Their continuations along a curve reaching a finite complex time cannot diverge. This contradiction forces the reduced polynomial to be constant. The weighted leading equation here is a test on polynomial identities, with no change of the discrete spacing or of the observation times. This proves BF6.

## 7. A general reduction to an invariant quadratic

The preceding explicit obstructions can be superseded for the actual packet problem. The essential additional information from BF3 is that both **position and momentum** are trigonometric. This permits the use of the polynomial action algebra even for a Hamiltonian of arbitrarily high degree, possibly singular and indefinite.

**Theorem BF7.** Let \(G\) be either group of §1, \(K\) its child, and \(p(X)\) a real homogeneous polynomial of positive degree on the body momentum, invariant under \(K\). Suppose the flow on \(T^*G\) has uniformly finite trigonometric signals in every entry of the group position and body momentum. On a nonempty open set there is a real homogeneous **quadratic** \(Q(X)\), globally polynomial and \(K\)-invariant, such that for generic states there the closures of the \(Q\)-trajectory and the \(p\)-trajectory coincide. Furthermore \(p\) is a homogeneous polynomial of its own degree in the local action coordinates of that common torus.

We prove the reduction using only the effective-space part of [AX §§2–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/action-extension.md). We verify the needed differential and ring hypotheses here. In particular there is no inference that \(p\) is initially quadratic, that it is elliptic, or that its flow is transitive in the base.

### 7.1. Phase translations and their momentum functions

Left trivialize \(T^*G\) as \((g,X)\). Denote the tautological form by \(\theta\), with symplectic form \(-d\theta\). The flow is complete by compactness of \(G\) and of the coadjoint orbits. Use the joint real tuple of all position and momentum entries. On an open set of maximal distinct frequency count \(k\), list the distinct real frequencies in order as \(\lambda_j(X)\). Left translation and right \(K\)-translation act by invertible linear transformations on the tuple, so its frequency set is independent of \(g\) and invariant under \(K\). The case of identically zero flow is immediate and can be discarded.

The list and its vector amplitudes are locally analytic and algebraic in \(X\) at \(g=1\). Indeed, at a state of maximal count choose a real linear combination detecting all modes. The first \(k\)-square Hankel matrix of its time derivatives is invertible by the Vandermonde determinant and nonzero amplitudes. The next column recovers the monic recurrence by rational functions of the initial jets. Those jets are polynomials in \(X\), since the body equation is polynomial and the position equation has the form \(\dot g=g\,\nabla p(X)\) under the matrix identification. Simple roots and Vandermonde inversion give the assertion, locally also for the full tuple. On the complete open locus of maximal count the ordered list is unambiguous by uniqueness of the expansions.

On a connected regular patch let \(V\subset\mathbb R^k\) be the smallest rational subspace containing the frequency vectors there. At a dense set of states the line \(t\lambda(X)\) is dense modulo \(2\pi\) in the torus of \(V\), since any additional integer relation cuts out a proper analytic subset. For \(\alpha\in V\) multiply each amplitude by \(e^{i\alpha_j}\) and sum. This gives the initial state of a phase translation \(\Phi_\alpha\) on this patch. Here are details justifying the construction. For a dense-line state it is a limit of actual translates, belongs to \(T^*G\) and has exactly the phase-shifted tuple at every subsequent time by continuity of the flow. The same follows at every state on the patch by approximation with dense-line states. No amplitude becomes zero, so the translated states have maximal count. The phase maps are analytic by the local amplitude formulas and obey the group law. The infinitesimal generators \(U_c\), \(c\in V\), are pointwise independent in independent directions. Indeed an infinitesimal stabilizer would give an identically zero variation of the entire subsequent tuple, forcing \(c_j=0\) at every nonzero amplitude. Translations commute with the left \(G\) and right \(K\) actions.

Write \(I\in V\) by \(\langle I,c\rangle=\theta(U_c)\), and use the ambient Euclidean metric on \(V\). If \(m=\deg p\), momentum dilation rescales time by the factor of degree \(m-1\) and preserves the phase convention. Hence \(I\) is homogeneous of degree one. It is independent of \(g\), \(K\)-invariant and algebraic locally in \(X\) by the preceding formulas. We check exact preservation of \(\theta\) by the phase action. For the actual Hamiltonian flow \(\varphi_t\), Cartan's formula gives
\[
                  \varphi_t^*\theta=\theta+t(m-1)\,dp .
\]
In \(\varphi_t(z)=\Phi_{t\lambda(z)}z\) the derivative in the varying phase adds the term \(t\langle I(\Phi_{t\lambda(z)}z),d\lambda\rangle\) to the pullback for fixed phase. Divide the identity by \(t\) and take sequences of positive times tending to infinity with phases approaching any prescribed \(\alpha\) at a dense-line state. The fixed-phase pullbacks are bounded on the compact phase torus. Therefore
\[
             \langle I(\Phi_\alpha z),d\lambda_z\rangle
                         =(m-1)dp_z .
\]
Returning to the undivided equality gives \(\Phi_\alpha^*\theta=\theta\) by density of the line, then continuity in \(z\). Thus \(d\langle I,c\rangle=\iota_{U_c}(-d\theta)\), \(I\) is a submersion, and \(I\) is constant on the angular tori. In particular \(dp=\langle\lambda,dI\rangle\). Locally \(p=p(I)\) and \(\nabla_I p=\lambda\), identifying \(V\) with its Euclidean coordinates.

### 7.2. The polynomial pencil for the effective action algebra

Let \(A\subset\mathbb C[X]\) consist of the polynomials which on a fixed small regular box are functions of \(I\). This is a graded algebra: dilation and a finite Vandermonde separation of the homogeneous pieces preserve the property. We may shrink the box in this definition, since the vanishing of the tangential derivatives extends analytically and the box can be taken in product coordinates of the submersion. All these polynomials are \(K\)-invariant for the connected \(K\) here, first by infinitesimal invariance locally, then by a polynomial identity globally. They include \(p\).

For any finite pencil of real members \(f\) of \(A\), the elementary symmetric functions of the \(k\) components of \(\nabla_I f\), viewed in \(V\subset\mathbb R^k\), belong to \(A\). Indeed add \(p\) as a pencil member. For generic parameters the \(k\) velocities are distinct at the fixed point detecting the original frequencies. The Hamiltonian field of \(f\) is tangent to the local tori with these velocities and hence the coordinate tuple has exactly the original amplitudes with these new velocities, at least for short times. At \(g=1\) the chosen detecting combination has a sequence of jets in \(\mathbb C[X]\). The minimal recurrence over the fraction field has degree \(k\) and coefficients polynomial in \(X\): its shifted derivative sequences form a module inside \(\mathbb C[X]^k\) by taking their first \(k\) coordinates, injective by the rational recurrence. This module is finitely generated by Noetherianity. Its shift satisfies a monic polynomial with coefficients in \(\mathbb C[X]\) by the determinant identity on generators. Thus all roots of the minimal recurrence are integral and its rational coefficients are polynomial by integral closure. The harmless factors of \(i\) convert the roots into real frequencies. Interpolation in the pencil parameters proves the claim, including coincidences. These polynomial coefficients are functions of \(I\) on the box, so they belong to \(A\).

### 7.3. Application of the effective-space lemma

Here are the precise inputs for [AX §§2–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/action-extension.md). The actions have rank \(s=\dim V\) already on \(X\) alone since they are independent of \(g\). A local algebraic section of \(X\mapsto I\) is obtained by fixing the complementary coordinates at a point of full rank and inverting the resulting analytic algebraic map. Consequently the members of \(A\) are algebraic functions of \(I\). Its field \(F=\operatorname{Frac}A\) lies in \(\mathbb C(X)\) and
\[
                        A=F\cap\mathbb C[X] .
\]
For the reverse inclusion, differentiate the fraction tangentially where the denominator is nonzero and extend by the polynomial representative. The character rows are the coordinate projections of \(V\) restricted to \(V\), so their outer products sum to the identity in an orthonormal frame. Section 7.2 gives exactly the joint monic pencil of AX3. Thus the effective-space proof applies with coefficient field \(\mathbb C\) in AX4. There is no analytic continuation across missing basepoints to perform.

For clarity, the algebraic conclusions used from that proof are as follows. For a homogeneous transcendence basis the gradients span a **constant** real plane \(E\subset V\) on a regular subbox, by the algebraicity of the gradients over \(F\) and symmetry of their Hessians. Adjoining those gradients gives a finite normal extension whose automorphisms act by constant orthogonal matrices on \(E\), as follows by permuting the joint velocity tuples in the monic pencil. Euler homogeneity then puts \(J=P_E I\) in this extension with the same orthogonal action. AX4–5 show that the \(J\)-derivatives preserve the integral closure of \(A\) there, by the valuation and reflection argument using the intersection identity above. By AX6, all iterated derivatives of an element of \(A\) of order above its degree vanish by negative homogeneity. Thus it is polynomial in \(J\), the \(J_i\) are integral over \(A\), and every orthogonally invariant polynomial in \(J\) belongs to \(A\). These steps of AX precede and are independent of the extra geodesic rank argument in AX7.

In particular
\[
                       Q=\tfrac12|P_E I|^2\ \in A
\]
is a real quadratic in \(X\), and \(p\) is polynomial in \(J\). Its gradient \(\lambda\) lies in \(E\), so the rational hull of \(E\) in \(\mathbb R^k\) is exactly \(V\). The angular velocity of \(Q\) is \(P_E I\), ranging over an open set of \(E\) by submersion. Hence at a dense set of states the phase line of \(Q\) is dense in the same torus as that of \(p\). To justify using all angles, the polynomial identity \(Q=|P_E I|^2/2\), initially on the box, extends along the connected phase torus by analytic continuation of the ordered amplitudes and frequencies, whose values stay regular. Equivalently the two Hamiltonian fields commute by the local identity and polynomial continuation, so their equality to the indicated phase fields propagates along every dense \(p\)-line and then its closure. This proves BF7.

## 8. All invariant differential missing labels are excluded

**Theorem BF8.** For both unrestricted splits of §1, a Hermitian operator
\[
                       D\in U(\mathfrak g_{\mathbb C})^K
\]
of **any fixed order** satisfies the uniformly bounded per-list spectral-packet condition of BF3 only if it acts by a scalar on every list. More precisely it must belong to the algebra generated by the two enveloping centers of \(G\) and \(K\). Conversely those operators act by list scalars and automatically pass this packet condition. This is also true for the unitary splits \(U(p+q)\to U(p)\times U(q)\), \(p,q\ge2\), and the symplectic splits \(Sp(n)\to Sp(n-1)\times Sp(1)\), \(n\ge3\).

Thus the obstruction includes simultaneous spectral resolutions by extra commuting invariant differential operators, even after mixing a uniformly bounded number of joint packets per row. It applies to genuine reversible comparisons at one tick for list-scalar metrics, and to the more general mixed and eigenframe cases of BF3. The criterion puts no restriction on diagonalizing the already available parent and child central operators. It leaves open non-spectral choices of rows and selectors whose differential orders grow with the list.

### 8.1. The old spectral tori contain the new phases

By BF3 and BF7 the principal symbol \(p\) of such a \(D\) is polynomial in local actions \(I\), and its generic phase torus is also the closure of an invariant quadratic flow. At orders zero and one the desired conclusion follows directly from block invariance. The invariant quadratics in the two families are all polynomials in spectral traces of \(X,A,B\), where \(B=b\) for the quaternionic case. This follows from §§4–5 already at degree two: on the off-block there is just the norm square, determined by the three quadratic traces. On the block-diagonal part one has the ordinary invariant quadratics and products of traces.

At a state \((g,X)\) where \(X\) and \(X_K=\operatorname{diag}(A,B)\) are regular, take their compact centralizer tori \(T_X\subset G\), \(T_{X_K}\subset K\). For the old spectral functions the common orbit is the compact image
\[
      (l,k)\longmapsto
             \big(g l k,\ \operatorname{Ad}_{k^{-1}}X\big),
                       \qquad(l,k)\in T_X\times T_{X_K}.        \tag{BF9}
\]
Indeed parent spectral gradients commute with \(X\) and span its Cartan at a regular point, and child spectral gradients act by the cotangent right action and span the child's Cartan. The two sets of flows commute since parent spectral functions are conjugation invariant. Consequently the \(Q\)-flow of BF7 stays in (BF9) at all times. By density the entire phase torus of \(p\) lies in (BF9) at generic points.

The kernel of (BF9) is the anti-diagonal copy of \(T_X\cap K\). On a dense open set this intersection is exactly the scalar center of \(G\). In the unitary case, after diagonalizing \(A,B\) independently, each entry of \(C\) can be taken nonzero. Commutation then identifies all the diagonal phases. In the symplectic case diagonalize the regular quaternionic blocks on the \(\mathbf i\)-axis. A nonzero entry \(C_j\) with both complex components nonzero forces a phase in the last \(Sp(1)\) circle to lie in the intersection of that circle and a distinct conjugate circle, leaving only \(\{\pm1\}\). Nonzero entries in the other rows identify all signs. These conditions also show that quotienting the product torus by its kernel gives an embedded torus on this regular set, by the differential of (BF9) and compactness.

### 8.2. Periods give linear combinations of spectra

The pullback of the tautological form by (BF9) is
\[
        \langle X,l^{-1}dl\rangle+\langle X_K,k^{-1}dk\rangle.
\]
For the second term use that \(k\) centralizes \(X_K\). In diagonal torus angles the coefficients are the signed eigenvalue coordinates of \(X\) and the blocks, with a fixed normalization. It follows that every period on this embedded torus is \(2\pi\) times a linear form from a **countable fixed list** in those spectra. For the continuous unitary kernel, lift a loop to a path in the product and close it inside the kernel, on which the form vanishes. For the finite quaternionic kernel, traversing twice suffices to lift to a closed loop.

Choose a basis of the period lattice in the rational phase space \(V\) of §7. Integrating \(\theta\) along its generator loops gives the corresponding pairings with \(I\), since the angular action preserves \(\theta\). At the generic states of BF7 these loops lie in (BF9), so the pairings are chosen from the countable list just described. On a connected regular box with ordered eigenvalues the actions and the eigenvalues are analytic. The generic states used here include a dense \(G_\delta\): only countably many nonidentity analytic frequency relations were excluded for both flows. Baire's theorem and the identity principle therefore give one fixed linear form for each lattice basis vector on the entire box. As \(p\) is polynomial in \(I\), on that box
\[
                 p(X)=P\big(\operatorname{spec} X,
                       \operatorname{spec} A,\operatorname{spec} B\big)
                                                                   \tag{BF10}
\]
for a homogeneous polynomial in **ordered** eigenvalue coordinates. For the symplectic factors use the nonnegative angular eigenvalues in a fixed chamber.

### 8.3. Removing the ordering

We check that (BF10) can be represented by a polynomial invariant under the independent Weyl groups of the three lists. This step matters: a local choice of ordered eigenvalues does not itself yield a central differential operator.

The set where all three lists are regular is connected. For a unitary Hermitian matrix a repeated eigenvalue imposes real codimension at least three, by the dimension of its conjugacy orbit and loss of a free eigenvalue. For a skew-Hermitian quaternionic matrix the corresponding stabilizer increases from \(U(1)^2\) to \(U(2)\) at a repeated positive eigenvalue and from \(U(1)\) to \(Sp(1)\) at a zero angular eigenvalue, again giving codimension at least three with the lost eigenvalue. Higher collisions only increase codimension. For the blocks pull these strata back by surjective linear projections. The complement of the finite union of such strata is path connected: from either prescribed point the rays through the strata form a measure-zero set of possible intermediate vertices for a two-segment path. The ordered eigenvalues are real analytic locally on the regular set, so (BF10) holds throughout it.

For each simple Weyl wall of one list there exists a matrix hitting just that wall, with the two other lists regular.

* At a parent double eigenvalue, place the two copies in different blocks of a diagonal matrix. Choose the other numbers distinct, with exactly the desired ordering. For a quaternionic parent zero, use a two-coordinate skew block \(\mathbf i\begin{pmatrix}a&\sqrt{ab}\\ \sqrt{ab}&b\end{pmatrix}\), \(a,b>0\), across the split. Its two angular eigenvalues are zero and \(a+b\), while the diagonal entries are regular in their respective blocks.
* At a child double eigenvalue, couple one of the equal coordinates to a coordinate of the opposite block by a small nonzero off-diagonal entry. This splits the parent eigenvalues while leaving the children unchanged. For a child zero in the quaternionic case couple it to a nonzero opposite coordinate in exactly the same way. The two new parent angular eigenvalues are nonzero and distinct in absolute value for a sufficiently small generic coupling. Choose all other entries separated. This includes a zero in the last \(Sp(1)\) block.

Near any such point, split the relevant pair by real parameters \(+t,-t\) about their mean, or use \(t\) in place of a zero angular coordinate. For a parent wall do this in a parent eigenbasis, allowing that basis and the other diagonal values to vary near the chosen ones. For a child wall do the same inside the block and vary the remaining entries freely. The unaffected two ordered lists remain analytic as \(t\) crosses zero. Along the family the expression on one side with the two labels continued in their unsorted order is analytic across the wall and equals the polynomial \(p(X)\). On the other side this yields (BF10) with the corresponding simple reflection applied to \(P\). Varying the eigenbases and eigenvalues as stated gives an open set of regular matrices on that side, by the ordinary regular spectral coordinates. Hence the reflected identity holds everywhere on the connected regular set. The argument uses only that the starting polynomial represents \(p\), so it can be repeated for every successive reflection.

Average over the three independent Weyl groups. This gives a polynomial representative symmetric in the three lists separately, and in the symplectic case even in each entry as well. By the power-sum generators in §1.2 it is a polynomial in the parent and child central symbols. This averaging argument needs no algebraic independence assertion about the three lists together.

### 8.4. Descent in differential order

Lift the invariant polynomial of §8.3 to a Hermitian polynomial in the parent and child central operators of the same order. These commute and act by scalar matrices on each list. Subtract it from \(D\). The order drops and the packet bound is preserved on every list since subtracting a scalar merely translates the eigenvalues. If the new order is still at least two, reapply BF3 and the argument just proved. At orders zero and one an invariant linear form belongs to the center of the child Lie algebra, since the block complement has no fixed vectors. This terminates the induction and proves BF8.

## 9. A quantitative lower bound on the necessary packet size

For a nonscalar invariant Hermitian \(D\) and an \(n\)-coordinate candidate in BF3, let
\[
      K_D(R)=\sup_{\|\lambda\|\le R,\ \beta,\ x}
            \#\{\nu:\Pi_\nu^D\Pi_{(\lambda,\beta)}h_x\ne0\}.
\]
The same definition can use the sparse eigenframe rows and their grid dimension. No lower bound on a nonzero component is imposed.

**Theorem BF9.** For every sufficiently large \(R\),
\[
                         K_D(R)\ge c R^{1/(n+1)}.                 \tag{BF11}
\]
The constants depend on the specified comparison and the fixed operator. In the proposed sharp dimensions \(26,37\) the forced exponents are \(1/27,1/38\), respectively. A fixed sparsity assumption on the matrices of the extra labels themselves is unnecessary.

**Proof.** Subtract list scalars of successively lower orders until the remaining operator has principal symbol outside the algebra of parent and child central symbols. Such an order is reached by the last argument of §8, and the packet sizes are unchanged. Write its order as \(m\). By §§7–8, at least one of the finitely many position and momentum coordinates fails to have uniformly finite trigonometric signals. For this fixed coordinate every leading \(k\)-square Hankel determinant of time derivatives is nonzero somewhere. Otherwise the Wronskian of the function and its first \(k-1\) derivatives vanishes identically on every trajectory. For analytic functions this forces linear dependence over constants: if independent, elimination on Taylor coefficients gives a basis with strictly increasing leading orders, whose Wronskian has nonzero leading coefficient by the Vandermonde determinant. The resulting linear equation and boundedness on the real time axis would give a uniform trigonometric bound.

Apply the rank proof of §3.2 with \(k=\lfloor\eta N\rfloor\) for a small fixed \(\eta>0\), so \(M\le N/2\). This minor is nonzero somewhere and hence the operator rank is at least \(k e_{N-M}\ge c_1 N e_N\), since \(e_N\) is eventually polynomial. There is no requirement to bound the numerical values of the symbols or the size of a regular patch uniformly in \(k\).

All input lists in \(E_N\) and the lists reached by the chosen \(A\) have parent norm at most \(c_2(1+N)\), by tensoring at most \(N+1\) defining or conjugate-defining factors. Put \(K=K_D(c_2(1+N))\). The interpolation on each projected row in §3.1 now costs radius \(C K\): each use of the **fixed** operator \(D\) preserves the same list, so its bounded-radius identity can be iterated \(K\) times even in the one-tick setting. Equation (BF6) then shows that applying \(A\) to a selected \(D\)-eigenvector encounters at most
\[
                          C K\,\sup_x |B_{C K}(x)|\le C' K^{n+1}
\]
eigenvalues. The counts of neighboring lists and their initial activation radii are constant. Thus the Hankel rank is at most \(C' K^{n+1}e_N\). Comparison and monotonicity prove (BF11).

The lower bound concerns the worst row and list through each radius. It does not claim a lower bound for every list, many of which can have one-dimensional multiplicities. It identifies a necessary cost of any future sharp construction even in the two families where the spectral strategy fails.

**A linear spectral rank cost.** With \(A\) chosen as in the proof, let \(P_\alpha\) project to a joint list and one \(D\)-eigenvalue therein. This projector is unchanged by any of the subtractions of list scalars. The stronger, geometry-independent inequality
\[
                     \sum_{\alpha,\beta}
                    \operatorname{rank}(P_\beta A P_\alpha|_{E_N})
                         \ \ge\ c N e_N                         \tag{BF12}
\]
follows by splitting the Hankel operator into these pairs. On a single pair each entry is its fixed matrix times the corresponding power of the difference of the two adjusted eigenvalues. The scalar array of powers is an outer product, so the rank contributed is exactly the rank of that matrix. Summing bounds the Hankel rank from above.

Consequently if orthogonal packets partition the joint spectral labels into sets of at most \(K\) eigenvalues on a list and \(A\) maps each packet into at most \(b\) target packets, then \(bK\ge cN\) on the relevant windows. For each source eigenvalue all target ranks sum to at most \(bK\) times its source dimension. In particular uniformly bounded packet incidence requires **linear** packet size. In the simple-spectrum case, rotating an eigenbasis inside disjoint packets of at most \(K\) vectors while retaining bounded column degree for \(A\) gives \(b=O(K)\), and hence \(K\gtrsim\sqrt N\). This latter statement assumes simple joint labels, unlike (BF11)–(BF12).

## 10. The row obstruction in arbitrary compact subgroup chains

The two-dimensional multiplicities in §§1–2 are the first examples of a general dimension law for generic rotations. Let \(G=G_0\supset G_1\supset\cdots\supset G_s\supset H\) be as in [JC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/normal.md) with \(G_j\) compact connected and \(H\) closed. Use a separating complete band and the mixed comparison of BF1. Write a list block as \(S_\sigma\otimes F_\sigma\) with \(S_\sigma=V_{\lambda_0}^*\) the unrestricted top representation and \(F_\sigma\) the product of all the local multiplicities, including \(V_{\lambda_s}^H\). When \(H\) is trivial, one can instead put \(V_{\lambda_s}\) in the spectator part as in §1. Let \(r\) be the list rank, \(p\) the active root count of the spectator factors, and
\[
                  k=d-r-p,\qquad d=\dim(G/H).
\]
By [CH1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chains.md), \(k\) is precisely the sum of the ratio ranks in \(F_\sigma\). There are rays \(\sigma=N\sigma_0\) with \(\dim S_\sigma\asymp N^p,\ \dim F_\sigma\asymp N^k\), by simultaneous multiplication of the independent ratios as in [PF8](frames.md). Assume \(k>0\).

**Theorem BF10.** On those rays take any coherent spectator contraction \(v\) of any projected row. With \(\mathcal D\) now the tensor product of the invariant enveloping algebras acting on the chosen multiplicity factors, in their sum filtration, every \(n\)-dimensional comparison satisfies
\[
                  \dim\mathcal D_{\le t}v \le C(1+t)^{k+n-d}
                              \quad (1\le t\le N).                 \tag{BF13}
\]
For generic vectors the left side is bounded below by \(c\min(t^{2k},N^k)\). Consequently whenever \(n<d+k\), there is a fixed \(t_0\) such that all the contracted rows lie in the cone of vectors with a nonzero annihilator from \(\mathcal D_{\le t_0}(N)\). That cone has dimension \(O(N^{k-1})\), compared with \(N^k\) for the whole multiplicity. Thus \(d+k\) is necessary for using generic directions, with no claim of a placement attaining this upper target. The same calculation applies to sparse eigenframe lifts with their own grid dimension in place of \(n\).

**Proof.** Three details extend the proofs of §§1–2.

1. In every compact connected factor the central symbols needed for the local selector are available. The powers \(\langle\eta,\cdot\rangle^j\) of integral weights span the homogeneous degree-\(j\) polynomials on a Cartan: by polarization, a functional killing them would determine a polynomial vanishing on a full lattice. Weyl averaging gives a spanning set of orbit sums for the invariants. Each orbit sum is the restriction of an invariant polynomial on the Lie algebra. Indeed for a dominant representative, the trace of the \(j\)-th power of the infinitesimal representation has precisely the sum over the highest orbit plus lower orbit sums with multiplicities. Induct on the lower dominant weights, a finite set at fixed starting weight. Traces and the central-symbol argument of §1.2 thus give the shifted invariant polynomials at the required orders. A finite Weyl group takes a lattice window of side \(t\) to finitely many windows of side \(O(t)\), so interpolation still costs \(O(1+t)\). On \(G/H\) the centers of the right subgroup factors act by \(H\)-invariant operators, hence descend. They and the finite generating set of the multiplicity algebras are available by the representative coefficient argument of [PF6–PF7](frames.md).
2. The coherent highest-line count of §1.3 uses the active spectator roots only, by PF8. For the list shifts, the injective Cartan product holds on the product of the chain groups with the pullback by their multiplication, exactly as in [CC4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md). Thus §1.4 forces the factor \(t^{r+p}\) also in the quotient. This proves (BF13).
3. On the joint ray use the highest functions on the product of the parent groups as in (NH10). The degreewise tensor product of the local algebras is generated in degree one after a common Veronese choice, since the multiplication maps are separately onto. It is a domain by connectedness and analyticity. The action of \(\mathcal D_{\le t}\) is by differential operators on the separate variables of total order at most \(t\). Thus (BF5) applies with \(d_N=\dim F_{N\sigma_0}\asymp N^k\). In §2.1 the regular module now has dimension \(\asymp N^{2k}\), so the down-set lemma gives a short operator space of dimension at least \(c t^{2k}\) at order \(Ct\). Use the incidence argument of §2.3 up to \(t\asymp\sqrt N\), then monotonicity, and decrease constants to pass from \(Ct\) to \(t\). For the fixed-order annihilator the kernel bound is \(d_N-d_{N-t_0}=O(N^{k-1})\) by the Hilbert polynomial. This proves the theorem.

At the sharp reversible target \(d+1\), this obstruction to generic directions begins precisely when \(k\ge2\). It does not account for all sharp families by itself. For instance a chain may have several independent order-one factors, allowing the tensor product of their special orthogonal layers despite the generic obstruction for their combined multiplicity.

## 11. Recovering the same row obstruction at one tick

There is a one-time version of BF10 without any upper bound on the number of energies carried by a row. Its key is to isolate a **high starting list locally** by a time word of length linear in the window radius, with constants independent of the center on the chosen ray. An injective output at a different list suffices. The interpolation is the one in [CC §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md), now applied in translated windows.

Suppose that \(E(x)=B(x,x)+\ell(x)\) is the scalar energy of each list. On the rational span \(V\) of the list lattice assume
\[
                  \dim_{\mathbb Q} U+\dim_{\mathbb Q} U^\perp
                      \le \dim_{\mathbb Q}V
             \quad\text{for every rational subspace }U,          \tag{BF14}
\]
where the orthogonal complement uses \(B\) on rational vectors. In particular real nondegeneracy suffices. For every normal homogeneous \(G/H\) this applies to its **top list alone** with the terminal fixed-vector space, since the parent Casimir is positive definite. It also applies to the explicitly resolved \(3+2\) or symplectic split when the corresponding joint quadratic is positive definite on its list span. A normal group metric alone need not satisfy (BF14) after adding unused child labels.

**Theorem BF11.** Under (BF14), the conclusions of BF10 hold for a reversible model of the separating complete band at a single positive tick on a rich ray chosen to avoid a finite set of proper linear conditions. No concentration or absolute norm cutoff is needed.

**Fixed local operations.** On a specified list a bounded-length differential expression in the original marks and heat generator can be implemented by a signed sum of measured words of bounded elapsed length. Indeed the finite list of possible intermediate shifts bounds the number of visited numerical energies and one interpolates in the given positive tick, as in PF5 §6.3. The signed word has bounded list displacement on **all** other inputs as well, since the number of genuine multiplications is bounded. In particular this applies to taking the top projection of the product by any fixed representative function of single list. Use the central selector of §1.2 on the bounded output window, with the extension of §10 to all compact connected groups. Applied by adjunction to unrestricted rows, fixed bounded-word expressions give local identities **after projection** to the specified list whenever the target operation preserves it.

**A probe with a moving center.** Choose fixed single-list functions with independent degrees \(\tau_1,\ldots,\tau_r\), \(r=\dim V\). On a source \(\sigma\), use the preceding exact top-product implementations in order. Put \(a_j=\sum_{i\le j}\tau_i\). The successive targets are \(\sigma+a_j\) and the final map on \(W_\sigma\) is injective. There are only finitely many possible tuples of actual cumulative shifts \((u_1,\ldots,u_r)\) in the signed expansion, independently of the starting list. Choose a rich ray \(\sigma=N\sigma_0\) on which
\[
                  B(\sigma_0,u_j-a_j)\ne0
                      \quad\text{whenever }u_j\ne a_j .           \tag{BF15}
\]
Indeed (BF14) rules out a rational radical, and the rich degrees can be varied by arbitrary nonnegative combinations of spanning degrees. Such combinations avoid any fixed finite union of proper hyperplanes. Taking a Veronese multiple preserves the avoidance.

For fixed \(A>0\) consider starting lists \(x\) with \(|x-\sigma|\le At\), \(1\le t\le cN\). At the initial point and after each top-product implementation insert extra heat powers. Write \(H_0,H_j\) for their one-tick multipliers in a path. The ratios \(H_j/H_0\) on this path are exponentials of \(-s\) times
\[
                2B(x,u_j)+B(u_j,u_j)+\ell(u_j),
\]
where \(s>0\) is the tick. Exact target ratios correspond to \(x=\sigma\), \(u_j=a_j\). If a tuple is different, (BF15) makes at least one of its differences from target in these exponents have magnitude at least a positive multiple of \(N\) for sufficiently small \(c\) and sufficiently large \(N\). This uses only the fixed tuple list and the window radius \(At\). For the intended tuple all ratios equal their targets only at \(x=\sigma\), since the \(a_j\) span and the rational radical is zero.

**Linear cost of filtering.** A deficient tuple of shifts has a nontrivial integral relation, so a fixed Laurent monomial in its ratios is constant on that tuple. In contrast the same monomial at the target has exponent growing linearly in \(N\), after one further finite hyperplane avoidance for the corresponding nonzero combination of the \(a_j\) in (BF15). Kill the tuple by subtracting its constant. For each full-rank tuple, its ratio set in the window is a translate of the image of the radius-\(At\) lattice box under
\[
                      x'\longmapsto
                    \big(\exp(-2s B(x',u_j))\big)_{j=1}^r.
\]
One polynomial of degree \(O_A(1+t)\) interpolates on this set together with the extra target, uniformly in the translate and the target. Here are the hypotheses of the interpolation statement in CC §2. The annihilating characters of a dimension-\(h\) subtorus give a rational span \(U\) of dimension \(r-h\) in the \(u_j\). Preimage differences of points in a translate lie in \(U^\perp\), of dimension at most \(h\) by (BF14). Their \(h\)-fold sums in the window have \(O_A((1+t)^h)\) possibilities by projection to at most \(h\) of the original lattice coordinates injective on that subspace. Adding a target point introduces only \(h+1\) choices for its multiplicity in a product. This proves the uniform interpolation bound by the torus interpolation theorem quoted there. Normalize the polynomial to be one on the target and zero on all other points.

Multiply the filters for the fixed finite tuple list. Clear the Laurent denominators and renormalize on the target. Each monomial is implemented by nonnegative extra heat powers. On \(W_\sigma\) the entire probe still has its original action: at every probe position the unmodified preceding operations have produced precisely the prescribed single list, so the added powers act by the target scalars. On any other input in the window the filter kills every expanded path. This gives a signed operator of elapsed length \(O_A(1+t)\), with displacement bounded by a **constant**, independent even of \(t\). It is zero on all other lists in the window and injects \(W_\sigma\) into \(W_{\sigma+a_r}\).

**Counting.** As in §§1.3 and 10, the span of projected rows in radius \(C t\) contains at least \(c t^p \dim\mathcal D_{\le t}v\) independent vectors at \(\sigma\), by composing the list-preserving one-tick identities. Take the same combinations before projection and apply the probe to those rows. Then apply the top-product implementations in any fixed order with each of the \(r\) functions used between zero and \(t\) times, always tuned to the current pure list. These are signed words acting on the rows by the adjoint of the reversed words. On the isolated component all outputs have exactly the intended list and the maps are injective there. Uncontrolled inputs outside the initial window move at most \(C'(1+t)\) in total, because the probe moves them by only a constant. Choose \(A\) first larger than the sum of the displacement and target-radius constants, allowing the factor \(1+t\le2t\). Projection to the target window for the rank estimate removes all such outside contributions. The distinct final lists yield the additional factor \((1+t)^r\) in one common microscopic ball of radius \(O(1+t)\). Packing gives (BF13) up to \(t\le c N\), and the trivial dimension bound \(\dim F_\sigma\lesssim N^k\) extends it to \(t\le N\) since \(n\ge d+1\) by CC6. The rest of the generic-vector and annihilator proof is independent of time. This proves BF11.
