# Uniform polynomial coordinates for critical row spans

At the critical dimension \(m=3d+1\), each physical ball of radius \(r\) admits a bounded number of rational anchors such that all rows on that ball are linear combinations of those anchors by Laurent polynomials of group radius \(O(r)\). This holds simultaneously for the entire ball, with constants independent of its center and radius. The total number of terms in one polynomial can be \(O(r^m)\). The bounded quantity is the number of anchors.

## 1. The growth hypothesis

Let \(\mathcal A\) be the twisted group algebra of \(\Gamma_d\) over a field \(\mathbb F\), as in [PV](focus_pivots.md). Use \(\mathcal D\) for its fraction division ring and \(A_g\) for the monomials. Let \(\mathcal A_t\) denote the span of those of group norm at most \(t\) for a fixed homogeneous Carnot norm, with \(t\ge1\). The norm is symmetric and subadditive. The algebra acts on a left vector space over \(\mathcal D\). All vector space dimensions and spans below are over \(\mathbb F\) unless a different scalar ring is indicated.

The hypotheses for the result are that \(r\ge1\) and that the subspace \(U\) of the vector space satisfies
\[
                          \dim \mathcal A_t U\le C(t+r)^m
                          \qquad(t\ge1).
                         \tag{FC1}
\]
Here \(\mathcal A_t U\) means the linear span of all the products. This estimate is uniform for the span of all localized rows in a physical ball of radius \(r\). Indeed there is a common monomial carrying the whole group ball of radius \(t\) into the positive words of length at most \(C_d t\) by multiplication on the left. To see this, multiply by a pure time translation \((N,0,0)\) with \(N=\lceil C_d' t\rceil\). The \(v,w\) coordinates are unchanged and the new time is large enough for [CE5](compact_equality.md). Increasing \(C_d'\) covers the minimum word length there. The translated space lies in the span of the physical rows in a ball of radius \(r+O(t)\) by the local equations. The offset is invertible, so packing gives (FC1). This also works before choosing a scalar-valued functional on the localized module.

**Theorem FC.** Under (FC1), fix any \(D_*>1\). There are \(k\le M\) anchors \(b_j\) in the \(\mathcal D\)-span of \(U\), a radius \(r\le T\le C_1 r\), and maps
\[
                  u=\sum_{j=1}^k F_j(u)b_j,\qquad
                  F_j:U\longrightarrow \mathcal A_{T}
                  \quad \mathbb F\text{-linear}.
                          \tag{FC2}
\]
The bound \(M\) depends only on the growth bound and group. The constant \(C_1\) may additionally depend on \(D_*\). Every coefficient map respects **all** relations of radius \(r\) on \(U\), meaning
\[
             \sum_l p_l u_l=0,\qquad u_l\in U,\quad
             p_l\in\mathcal A_r
       \quad\Longrightarrow\quad
             \sum_l p_l F_j(u_l)=0 .
                          \tag{FC3}
\]
In particular each map extends to an \(\mathbb F\)-linear map on \(\mathcal A_r U\) carrying \(p u\) to \(p F_j(u)\) there. The extended list still gives (FC2) on that larger space.

Any map \(F:U\to\mathcal A_{D_*T}\) satisfying (FC3) is a right \(\mathcal D\)-linear combination of the maps \(F_j\), with each coefficient a rational fraction of radius \(O(D_*T)\). The anchors \(b_j\) are left rational combinations of a fixed list of \(k\) elements of any prescribed spanning set of \(U\), with coefficient radii \(O(T)\). A fraction has radius at most \(l\) when its Laurent numerator and denominator have supports in the norm ball of radius \(l\). Either handedness of the fraction is possible with adjustment of absolute constants.

One can prescribe any fixed multiple of \(r\) as the relation radius by applying the result with that larger radius. The constants in the support estimate change accordingly.

## 2. Cutting out a polynomial by an annulus

We use two elementary group estimates. Balls meet the lattice in \(\asymp t^m\) points by the comparison \(|b|+|v|+\sqrt{|w|}\) for the norm. In the real Carnot group a ball has Haar volume \(c t^m\). For \(T\ge 10s\), \(s\ge1\), the norm annulus \([T-2s,T+2s]\) of integer elements is covered by \(O((T/s)^{m-1})\) **left translates** of the norm ball of radius \(s\) by integer elements. Use a maximal separated family in the left-invariant metric. The disjoint real balls of radius \(s/2\) around these centers lie in the annulus enlarged by \(s/2\), whose volume is \(O(s T^{m-1})\). Both left and right metrics use the same norm at the identity.

Given \(s\ge r\), let \(T'=C_2 s\) for a sufficiently large constant \(C_2\). Denote by \(V\) the span of
\[
                  A_g^{-1} u,\qquad u\in U,
                      \qquad T'-2s\le |g|\le T'+2s .
\]
By inversion symmetry, the covering just given and (FC1),
\[
                     \dim V\le C' s (T')^{m-1}.
\]
Fix any nonzero \(w\in\mathcal A_s U\). The vectors \(A_g^{-1}w\) over \(|g|\le T'/2\) are independent since a nonzero polynomial is invertible in \(\mathcal D\). For \(C_2\) sufficiently large their span has dimension exceeding \(\dim V\). Choose a linear functional \(\lambda\) vanishing on \(V\) and nonzero on some such \(A_g^{-1}w\). Define
\[
                     F(u)=\sum_{|g|\le T'}
                                 \lambda(A_g^{-1}u)A_g .
                           \tag{FC4}
\]
For \(|h|\le s\) the same expression on \(A_h u\) gives precisely \(A_h F(u)\). Indeed at \(g=h l\) one has \(A_g^{-1} A_h=c(h,l) A_l^{-1}\). Crossing the boundary of the truncation forces \(\big||l|-T'\big|\le s\), where the relevant coefficient vanishes. Thus the map respects all relations of radius \(s\), and its extension to \(\mathcal A_s U\) is nonzero on \(w\). This last nonvanishing uses the particular choice of \(\lambda\). The construction works separately for every such \(w\).

## 3. Bounded elimination and stabilization

We spell out the degree estimate for rational elimination. For any nonzero \(p,q\in\mathcal A_l\), one can find nonzero \(a,b\in\mathcal A_{C_3 l}\) with \(ap=bq\). Indeed
\[
                  2\dim \mathcal A_{C_3l}>
                          \dim \mathcal A_{(C_3+1)l}
\]
for a sufficiently large \(C_3\). The annulus estimate above with \(s=l\) shows the increase is \(O(C_3^{m-1} l^m)\), whereas the original dimension is \(\gtrsim C_3^m l^m\). Apply rank-nullity to \((a,b)\mapsto ap-bq\) and use the domain property. There is an identical right version. It follows that a bounded number of sums, products and inversions of nonzero elements, starting with fractions of radius \(\le l\), gives fractions of radius \(O(l)\). For example use common left denominators for sums and write \(q_1 p_2^{-1}=a^{-1}b\) by \(a q_1=b p_2\) when multiplying \(p_1^{-1}q_1\) by \(p_2^{-1}q_2\). Zero terms may be discarded. Clearing a bounded list of denominators simultaneously uses the same estimate. Hence Gaussian elimination on invertible matrices of bounded size has this radius bound, since it uses a bounded number of such operations.

Let \(\mathcal L_t\) denote the maps \(U\to\mathcal A_t\) satisfying (FC3). Write \(k(t)\) for the dimension over the division ring of their **right** span as \(\mathcal D\)-valued maps on \(U\). The rank is finite since \(U\) has finite dimension over the field. Take a right independent family \(F_1,\ldots,F_j\in\mathcal L_t\). There exist \(u_1,\ldots,u_j\) in any fixed spanning set of \(U\) for which the matrix \((F_l(u_i))_{i,l}\) is invertible over \(\mathcal D\). Indeed column independence on the whole spanning set implies full row rank, by elimination. Any relation \(\sum_i p_i u_i=0\) with \(p_i\in\mathcal A_r\) annihilates this matrix on the left, hence is trivial. Thus
\[
                           j\dim\mathcal A_r
                                \le\dim\mathcal A_r U
                                \le C (2r)^m ,
\]
giving the uniform bound \(k(t)\le M\).

Let \(D\ge D_*\) be a constant to be fixed. The integer function \(k(t)\) is nondecreasing. Among \(T=r,Dr,\ldots,D^M r\) there is one with \(k(T)=k(DT)=k\). Take a basis \(F_1,\ldots,F_k\) from \(\mathcal L_T\) and elements \(u_i\) of the prescribed spanning set as above. Put
\[
     B=(F_l(u_i))_{i,l},\qquad
     \Phi(u)=(F_1(u),\ldots,F_k(u)).
\]
Every \(F\in\mathcal L_{DT}\) satisfies
\[
                F(u)=\Phi(u) B^{-1}
                        (F(u_1),\ldots,F(u_k))^{\mathsf t}
                          \quad(u\in U).
                      \tag{FC5}
\]
This gives the claimed degree estimate for maps with range in \(\mathcal A_{D_*T}\) by bounded elimination.

## 4. Recovering the actual vectors

For \(u\in U\), write the row \(\Phi(u) B^{-1}\) with a common denominator on the left as \(p^{-1}(p_1,\ldots,p_k)\). By Section 3, \(p\ne0\) and all the polynomials belong to \(\mathcal A_s\) for \(s=C_4 T\), where \(C_4\ge1\) depends only on \(M\) and the group. In particular it is independent of \(D,T\) and of \(u\). Take \(D\ge\max(D_*,C_2 C_4)\) in the stabilization step. The vector
\[
                         w=p u-\sum_i p_i u_i
\]
belongs to \(\mathcal A_s U\). If it is nonzero, Section 2 gives a map into \(\mathcal A_{C_2s}\) satisfying the radius-\(s\) relations whose extension is nonzero on \(w\). This map belongs to \(\mathcal L_{DT}\), contradicting (FC5), which gives \(p F(u)-\sum_i p_i F(u_i)=0\). This argument also covers the empty matrix convention at \(k=0\), when it says \(U=0\).

Thus \(u=\Phi(u) B^{-1}(u_1,\ldots,u_k)^{\mathsf t}\). Taking the entries of \(B^{-1}(u_1,\ldots,u_k)^{\mathsf t}\) as the anchors proves (FC2) and the stated bound on the radii of their coefficients. The assertion for \(\mathcal A_r U\) follows by (FC3). \(\square\)

## 5. Exact transitions for nested balls

Here is a stronger factorization than the bounded-output version of Section 3. Use the maps in Theorem FC with \(D_*\) fixed once and for all. There is \(C_5\ge1\) depending only on the stated constants such that **every** map \(F\) on \(U\) into any left \(\mathcal D\)-vector space that respects the relations of radius \(C_5 r\) satisfies (FC5). There is no support condition on its output. Indeed applying \(F\) to the identity \(p u-\sum_i p_i u_i=0\) of Section 4 is permitted when \(C_5=C_4 C_1\). Left division by \(p\) proves the formula. The resulting coefficient vector is unique by evaluating at the \(u_i\).

For each physical ball \(B\), choose one such chart \(\Phi_B\) of its localized row span \(U_B\) with parameters \(r_B,k_B\). Whenever \(B\subseteq B'\) and \(r_{B'}\ge C_5 r_B\), the larger chart respects the requisite relations. There is a unique \(k_B\times k_{B'}\) matrix \(D_{BB'}\) over \(\mathcal D\) with
\[
                \Phi_{B'}(u)=\Phi_B(u)D_{BB'}
                       \quad (u\in U_B).
\]
Its entries have fraction radii \(O(r_{B'})\) by evaluating at the selected \(u_i\). For three successively nested balls satisfying this scale condition, uniqueness implies
\[
                      D_{BB''}=D_{BB'}D_{B'B''}.
\]
The matrices need not be square or invertible. The same conclusions apply to inclusions of arbitrary subspaces with (FC1) and the corresponding scale condition.

## 6. Ranks after restriction of scalars

For comparison, (FC1) directly recovers the ball-rank part of [TAR](focus_torus_algebra.md), whose boundary conclusions use the additional reversibility equations. Let \(H\le\Gamma_d\) have growth degree \(k\) in the ambient norm, so \(|H\cap B_t|\asymp t^k\) for all \(t\ge1\). Its twisted group algebra has a division ring of fractions \(\mathcal D_H\) inside \(\mathcal D\). For the Ore condition one can take a large radius where \(2|H\cap B_t|>|H\cap B_{t+l}|\) for any fixed \(l\), since repeated doubling at additive steps would contradict polynomial growth. The same common-multiple argument as in Section 3 applies within \(H\).

Then
\[
             \dim_{\mathcal D_H}(\mathcal D_H U)
                       \ \le\ C_H r^{m-k}.
                       \tag{FC6}
\]
Indeed any independent list in \(U\) over \(\mathcal D_H\) can be multiplied on the left by all the \(A_h\) for \(h\in H\cap B_r\). The enlarged list is independent over the field and belongs to \(\mathcal A_r U\). For a physical ball centered at a nonzero row, the upper bound has a matching lower bound for large \(r\). Take the forward translates of that row by all distinct products of length at most \(c r\), with \(c>0\) small enough to remain in the physical ball. There are \(\gtrsim r^m\) by CE5. Any left orbit \(H g\) meets these labels in at most \(O_H(r^k)\) points by comparing to a single point of intersection. Choose one product per orbit. Its translates are independent over \(\mathcal D_H\) because clearing the left denominators of any relation leaves disjoint sets of monomials acting on the same nonzero vector.

The estimates do not yet give a common bounded list of support clusters in a single chart over all scales. Even in (FC2) the anchors are allowed to change when the physical ball changes. [FL](focus_torus_lower_flow.md) obstructs uniform concentration in a common polynomial representation at the critical dimension.
