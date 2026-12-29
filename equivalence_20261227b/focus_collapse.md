# Local spectral collapse forced by a compact-error torus realization

## 1. An obstruction on the actual transition entries

Use the first signed basis phases on a flat \(d\)-torus, \(d\ge1\), all strictly positive integer waits of one fixed step, a countably atomic reversible probability comparison with positive masses, bounded observed representatives and compact multiplier errors on the whole reached space. Let \(P\) be its stochastic matrix, without assuming positive spectrum. Suppose its degree is bounded and write \(m=3d+1\). Denote the uniform growth function of its support graph by \(V(R)=\sup_x |B_R(x)|\). A separated Euclidean placement with bounded jumps in \(\mathbb R^n\) gives \(V(R)\le C(1+R)^n\).

For a finite set \(S\) use counting coordinates, conjugating \(P\) by the square root of the masses, so the compression \(P_{SS}\) is Hermitian and has the eigenvalues of the original principal stochastic submatrix, which can be substochastic. Let \(H(S)\) be the span in the site space on \(S\) of the restrictions of all reached inputs. Its dimension is the rank of the evaluation rows at \(S\). Set
\[
      D(S)=\dim H(S),\qquad
      e_l(S)=|\{x\in S:\operatorname{dist}(x,S^c)\le l\}|.
\]
If no edge leaves \(S\) the inner boundary is empty. In all finite tests the implied constants are independent of the sizes of the probabilities and of the conditioning of the evaluation rows.

**Theorem SC.** Suppose \(V(R)\le C(1+R)^m\). For every sufficiently large integer \(R\), there is a root \(x\) outside any prescribed finite set and a radius \(s\in[R,2R]\) for which the actual compression \(P_{SS}\), \(S=B_s(x)\), has at least \(c R^m\) eigenvalues, counted with multiplicity, in
\[
                          0<|\lambda|\le e^{-c'R^2}.             \tag{SC1}
\]
The constants \(c,c'>0\) can depend on the degree, volume bound and torus data. In particular for the first square four-torus in any putative thirteen-dimensional placement, a positive fraction of the local spectrum is forced into this range on arbitrarily large balls. A large exact null space cannot supply these eigenvalues.


## 2. A compressed phase is unitary outside a boundary rank

Use complex counting coordinates. Write \(J\) for the unital reached isometry, \(K\) for diagonal smooth heat, \(T\) for a signed basis shift, and \(M\) for multiplication by the corresponding bounded discrete phase. The data give
\[
                  PJ=JK,\qquad PMJ=JKT,\qquad
                                    J^*M J=T .
\]
They also give the corresponding statements for adjoints. In particular \(PM^*J=JKT^{-1}\), and \(J^*MP=T K J^*\), the latter by the adjoint of this last equation. This last identity holds on **all** site inputs, not only the reached ones.

Let \(F=H(S)\) embedded by zero extension into the counting space, \(E_F\) its orthogonal projection, \(D=\dim F\) and \(e=e_1(S)\). The map \(H=J^*|_F\) is injective, since \(F\) is the range of the restriction of \(J\). We have \(J^* w=H E_F w\) for every vector supported in \(S\). Introduce the finite matrices
\[
                         B=E_F P|_F,\qquad A=E_F M|_F .
\]
The matrix \(B\) is self-adjoint of norm at most one. For \(u\in F\) vanishing on the inner boundary, \(P u\) is supported in \(S\). To see what is needed for membership in \(F\), choose \(h\) with \(\mathbf1_S J h=u\). In the interior \(P u\) agrees with \(JKh\), but at the boundary the missing exterior input could change this assertion. We deal with this by imposing the additional vanishing conditions below.


The block \((I-E_F)\mathbf1_S P|_F\) has rank at most \(e\), because \(\mathbf1_S P u\) differs from \(\mathbf1_S JKh\in F\) only on the boundary. Also \(\mathbf1_{S^c}P|_F\) has rank at most \(e\) by propagation. Thus there is a subspace \(F_0\subset F\) of codimension at most \(2e\) such that \(P u=B u\in F\) on \(F_0\). On it
\[
             H B u=K H u,\qquad H A B u=T K H u,\qquad
                                    H A^* B u=T^{-1}K H u .      \tag{SC2}
\]
The first follows by \(J^*P=KJ^*\), the others by the exact identities above and the fact that \(M B u,M^*B u\) are supported on \(S\). Since \(H,K\) are injective, \(B\) is injective on \(F_0\). In particular
\[
              \dim\ker B\le2e,\qquad
              H A v=T H v,\qquad H A^* v=T^{-1}H v
                                             \quad(v\in B F_0).
\]
The last two identities can fail on at most \(2e\) dimensions. It follows by intersection of a space and a preimage, and injectivity of \(H\), that \(\operatorname{rank}(A^* A-I)\le4e\). More explicitly for \(v\in B F_0\) with \(Av\in B F_0\), \(H A^* A v=T^{-1}T H v\). Polar decomposition therefore supplies a unitary \(V\) on \(F\) agreeing with \(A\) except for rank at most \(4e\). One may take \(A\) itself on the isometric subspace and extend it by arbitrary orthonormal bases of the remaining two subspaces of equal dimension. Thus
\[
 \operatorname{rank}(HV-TH),\quad
 \operatorname{rank}(HV^{-1}-T^{-1}H)\ \le6e,\qquad
                 \operatorname{rank}(HB-KH)\le2e .                \tag{SC3}
\]
The use of an orthogonal compression before forming \(A\) is essential. No bound on \(\|H^{-1}\|\) has entered.


## 3. Quadratic decay by a finite matrix identity

Let \(q=\exp(-2Q(\nu))\in(0,1)\) for the selected signed basis direction \(\nu\). The Gaussian identity of [GAN](focus_torus_algebra_null.md) is
\[
                     T^k K T^{-2k} K T^k=q^{k^2} K^2
                                     \qquad(k\ge1).
\]
Use (SC3) on each factor, expanding by telescoping. Every error contributes at most its rank, even when its norm becomes large. Injectivity of \(H\) gives
\[
              \operatorname{rank}
             (V^k B V^{-2k} B V^k-q^{k^2}B^2)\le (24k+8)e.      \tag{SC4}
\]
For any \(0<t<1\) let \(n_t\) count the singular values of \(B\) at most \(t\), including exact zeros. If
\[
                         D>(24k+8)e+2 n_t ,
\]
there is a unit vector \(v\) in the kernel in (SC4) with \(V^k v\) and \(V^{-2k} B V^k v\) both perpendicular to the small right singular subspace of \(B\). The two restrictions cost at most \(2 n_t\) linear conditions, without any invertibility assumption. Then
\[
                  t^2<\|V^k B V^{-2k} B V^k v\|
                       =q^{k^2}\|B^2v\|\le q^{k^2}.
\]
Set \(t=q^{k^2/2}\). The contradiction gives at least \((D-(24k+8)e)/2\) singular values at most \(t\) on \(F\). To transfer them to the actual matrix, restrict the small singular subspace additionally to \(F_0\). At most \(2e\) dimensions are lost. On this restricted subspace \(\|P_{SS}v\|\le t\|v\|\). Counting only positive singular values requires one more precaution. Since \(P_{SS}\) is self-adjoint, for \(v\in F_0\cap\ker P_{SS}\) one has \(B v=0\) and hence \(v=0\). Thus the orthogonal projection of \(\ker P_{SS}\) to \(F\) has dimension at most \(2e\). Indeed for any \(w\in\ker P_{SS}\), \(E_F w\) is orthogonal to \(B F_0\), of codimension at most \(2e\) in \(F\). Imposing this additional orthogonality and applying min–max on \((\ker P_{SS})^\perp\) gives the bound
\[
    \#\{\lambda\in\sigma(P_{SS}):0<|\lambda|\le q^{k^2/2}\}
                          \ \ge\ \frac D2-(12k+8)e.              \tag{SC5}
\]
Multiplicity is understood throughout. In fact on the resulting subspace even \(\|Pv\|\le t\|v\|\), so these vectors are approximate null vectors of the full step.


By [KF](../dimensions_20261227/kernel_freedom.md), for each sufficiently large integer \(R\) there is a root \(x\) off any prescribed finite set with \(D(B_R(x))\ge c_0 R^m\), since the independently tested distinct positive products all belong to its row span. There is \(R\le s\le2R\) with inner boundary size at most \(C_0 R^{m-1}\) by summing disjoint shells and using the volume bound. At \(S=B_s(x)\), take \(k=\lfloor c_1 R\rfloor\) for a sufficiently small fixed \(c_1>0\). Monotonicity of \(D(S)\) and (SC5) prove SC. \(\square\)

## 4. An arithmetic consequence

**Corollary SCQ.** In the setting of SC, if the entries on each finite ball are rational transition probabilities, define \(L_y\) as the least common positive denominator in the row at \(y\). The balls above must satisfy
\[
                     \sum_{y\in S}\log L_y \ \ge\ c R^{m+2}.
                                                                  \tag{SC6}
\]
In particular they have average log denominator at least order \(R^2\). Even an arbitrarily large set of exact zero modes cannot pay this cost.

Indeed the product of the nonzero eigenvalues, up to sign, is the lowest nonzero coefficient of \(\det(tI-P_{SS})\). The polynomial may be computed in probability coordinates since diagonal conjugation preserves it. Clearing row denominators shows that the coefficient has absolute value at least \(\prod_{y\in S}L_y^{-1}\). Every eigenvalue has modulus at most one. By (SC1) the same absolute value is at most \(e^{-cR^{m+2}}\), proving the claim.

For algebraic entries in a fixed number field the same conclusion holds with \(\log L_y\) replaced up to constants by
\[
  1+\log L_y+
       \sum_\iota \log\max(1,\max_z|\iota(P_{yz})|),
\]
where \(L_y\) clears denominators into the algebraic integers and the sum is over embeddings into the complex numbers. Apply the nonzero integer field norm to the cleared coefficient and use the determinant expansion over principal minors. Each conjugate's absolute coefficient is bounded by \(2^{|S|}\) times the product of the row sum bounds \(L_y(1+\Delta)\max(1,\max_z|\iota(P_{yz})|)\) for a fixed degree bound \(\Delta\) including loops. This proves the estimate by taking logarithms. The lower bounds concern the actual transition probabilities alone. The normalized mass at a planted root may be arbitrarily small.



## 5. A parameter bound without a number-field hypothesis

The same spectral obstruction has a useful consequence without assuming the transition entries algebraic. In this paragraph the entries of \(M\) and their conjugates are included among the parameters. For a fixed finite list \(\mathcal S\) of complex scalars including \(0,1,-1\), let \(h_y\ge1\) be an integer such that all entries of the transition row at \(y\), its phase value and the conjugates can be expressed as sums of at most \(e^{h_y}\) products of at most \(h_y\) members of the list. A missing expression means \(h_y=\infty\).

**Theorem SCA.** In the same balls as SC, for any fixed \(\mathcal S\),
\[
                       \sum_{y\in S} h_y\ge c_{\mathcal S}R^{m+2}. \tag{SC7}
\]
Thus an average cost is forced even when large parameters are permitted on sparse sets of sites. The earlier [GU4–GU5](../dimensions_20261227/growth_max_uniform_obstructions.md) apply without a spatial growth hypothesis and give a maximum-cost obstruction on all balls. Here the compactness and critical growth give extra information.


### A finite pencil without an unknown isometry in its entries

The argument uses a different Gaussian identity, now on actual forward words of fixed length. Let \(\eta=e^{-Q(\nu)}\in(0,1)\) and use the successive phase shifts
\[
                    (+\nu)^k,\quad(-\nu)^{2k},\quad(+\nu)^k .
\]
Apply multiplication and then heat at every position. The \(4k\) successive displacements add to zero and their sum of squared signed counts is
\[
                      M_k=2\sum_{i=1}^{k}i^2+
                                  2\sum_{i=1}^{k-1}i^2
                           =(4k^3+2k)/3 .
\]
Thus the smooth operator is \(\eta^{M_k}K^{4k}\), since the term linear in the initial frequency cancels. Write \(D_{\pm}\) for the two physical phase diagonals, \(B=P_{SS}\) and \(C_k\) for the same physical product on \(S\) with all steps replaced by \(B\). Here \(B\) means the full compression rather than the smaller one in (SC2). In the interior away from the boundary strip of thickness \(4k\), the equality of the two smooth actions gives
\[
           (C_k-\eta^{M_k} B^{4k})v=0
                        \quad\text{in that interior for all }v\in F .
\]
Use any reached lift of \(v\). No path from the interior can leave \(S\) in the prescribed number of steps.

One can charge at most \(8ke\) dimensions instead of counting this thick strip. At each intermediate step the error of the truncated recursion on a true lifted solution is a vector supported on the inner boundary, of dimension at most \(e\). Subsequent steps apply a fixed product of the compressed matrices to that error. Summing the \(4k\) errors costs at most \(4ke\) dimensions, for each of the two products. Therefore
\[
           \operatorname{rank}\big((C_k-\eta^{M_k} B^{4k})|_F\big)
                                        \le 8ke.                \tag{SC8}
\]
This also follows by telescoping after inserting the coordinate projection after each step. Neither stationary masses nor coefficients of \(F\) will appear in the pencil itself.


Let \(t=\operatorname{rank} B\). In counting coordinates \(B\) is Hermitian, hence \(B^{4k}\) has the same rank and kernel. The range of \(C_k\) lies in \(\operatorname{ran}B\), but the input need not kill \(\ker B\). To remove this issue multiply both sides on the right by \(B\), and note that for \(v\in F_0\) we have \(Bv\in F\), with \(\dim F_0\ge D-2e\) and \(B\) injective on it. The pencil
\[
                         (C_k-z B^{4k})B
\]
has maximum rank exactly \(t\), since the leading matrix has rank \(t\) and the kernel contains \(\ker B\). At \(z=\eta^{M_k}\) the kernel contains in addition a subspace of \(F_0\) of dimension at least \(D-(8k+2)e\) by (SC8), independent of \(\ker B\). Hence **every** nonzero \(t\)-minor of this pencil has a root at \(\eta^{M_k}\) of multiplicity at least
\[
                              l=D-(8k+2)e .                     \tag{SC9}
\]
This follows by multilinearity after an invertible change of columns in that minor. Using probability coordinates preserves the entire rank statement because both matrices are conjugated by the same diagonal, and the phases commute with it. Some \(t\)-minor is not identically zero by maximum rank.

### Parameter height via multiplicity

Fix such a minor \(p(z)\). Its coefficients can all be expressed over the same finite generating set as sums of at most \(\exp(C k\sum_{y\in S}h_y)\) products of length at most \(C k\sum_{y\in S}h_y\). To justify the row-summed cost, one must expand by intermediate **minors**, not by individual paths. In detail use Cauchy–Binet on the product
\[
          [\,C_k\ \ B^{4k}\,]
                     \binom{I}{-zI} B .
\]
The first rectangular matrix is \([I\ I]\) times the block diagonal of the two products. It is thus a product of \(4k\) block diagonal step matrices with at most two copies of each site at one layer, interspersed with the appropriate diagonal phase matrices. Each intermediate minor has an expansion with at most \((1+\Delta)^{2|S|}\) terms by bounded row support. Each row parameter is used at most twice per layer per term. There are at most \(2^{2|S|}\) choices of intermediate index set per step. This proves both estimates, including after taking coefficients of the scalar variable \(z\).


If \(\eta\) is transcendental, choose a finite transcendence basis over \(\mathbb Q\) for the field of the generators and \(\eta\) containing \(\eta\). Represent the field as a finite-dimensional extension of the resulting rational function field by its regular representation. The finitely many fixed generating matrices have a common polynomial denominator. On multiplying by that denominator to power \(C k\sum h_y\), the polynomial matrix of \(p(z)\) has entries of degree \(O(k\sum h_y)\) in the basis variables. At least one entry is nonzero, and all retain the root and multiplicity in (SC9) since \(\eta\) acts as a scalar. Over the polynomial ring the monic divisor \((z-\eta^{M_k})^l\) divides this nonzero entry by ordinary division in \(z\). Degrees in \(\eta\) add, giving \(l M_k\le C k\sum h_y\).

If \(\eta\) is algebraic, choose the basis of transcendentals over the number field \(\mathbb Q(\eta)\) and proceed in exactly these matrix coordinates. The cleared coefficient polynomials in the basis variables have coefficients in \(\mathbb Q(\eta)\). Their logarithmic sizes under all field embeddings are \(O(k\sum h_y)\), and one common fixed positive integer raised to that order clears all denominators into algebraic integers. Indeed each generator matrix has a fixed finite coefficient list after clearing the polynomial denominator. Expansion of a product of length \(j\) costs at most exponentially many terms in \(j\), with the fixed matrix size included in the exponential. Padding shorter products by the cleared identity does not change the estimate. Extract any nonzero coefficient in the transcendence variables of an entry after these clearings. This gives a nonzero algebraic integer polynomial \(p_0(z)\) of degree at most \(t\) still having this root of multiplicity \(l\). Remove any power of \(z\) dividing it. Its remaining constant coefficient has absolute value at least \(\exp(-C k\sum h_y)\) by the nonzero integer field norm, including when there are no transcendence variables.

The remaining polynomial is bounded on the unit disk by \(\exp(C' k\sum h_y)\) since its degree is at most \(|S|\). Divide by the \(l\)-th power of the disk factor \((z-\eta^{M_k})/(1-\eta^{M_k}z)\). This quotient is holomorphic on the disk and has unchanged modulus on its boundary. The maximum principle at zero gives
\[
               e^{-C k\sum h_y}\le
                     \eta^{l M_k}\exp(C' k\sum h_y).
\]
Thus in both cases \(\sum h_y\ge c_{\mathcal S} l k^2\). Choose \(s\) as above and \(k\) a sufficiently small fixed positive multiple of \(R\), rounded down. Then \(l\gtrsim R^m\). This proves (SC7). \(\square\)

This arithmetic argument uses the word identity, the boundary rank and the many reached inputs. It does not rely on preserving the rank of a transcendental matrix under specialization, which would require additional care.
