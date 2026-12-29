# What surface-rank control does not give for the pivot filtration

## 1. A failure at every dyadic scale

In the notation of [PV](focus_pivots.md), consider the implication from approximate invariance and near additivity of ranks to a spatial realization of a positive fraction of the group pivots. The following example shows where this implication fails. It works in the actual twisted Laurent algebra, with the actual letter labels, and can be taken on a single infinite set of sites. It is a counterexample to a proposed **intermediate inference**. It is not a discrete comparison.

Write \(m=3d+1\) for \(d\ge1\). The sites are \(y\in\mathbb N_0^m\) with their usual unit separation. For Laurent rows \(a_y\) let
\[
 V(S)=\operatorname{span}_{\mathbb F}\{a_y:y\in S\},
 \qquad
 L(S)=\{\operatorname{lead}(u):0\ne u\in V(S)\},
\]
where \(\operatorname{lead}\) takes the greatest exponent in a bi-invariant order. The scalar field may be \(\mathbb C\) or a complex ultrapower. The multiplication uses arbitrary nonzero twisting factors consistent with the group law, in particular those of the torus.

**Proposition EP.** There are rows with the following simultaneous properties.

1. Every finite \(S\) has \(\dim V(S)=|S|\). Thus the sums of dimensions over all partitions are exactly additive. The whole algebraic row span is invariant under every positive letter \(A_{s_\nu}\), with \(s_\nu=(1,\nu,\nu)\), \(\nu=0,\pm e_i\).
2. If \(Q\) is **any aligned dyadic cube** of side \(n\), and \(A_h\) is a product of \(k\) letters, then
\[
       \dim (V(Q)+A_h V(Q))-\dim V(Q)
                       \le C_d\min(n^m,k n^{m-1}).
                    \tag{EP1}
\]
   The same surface estimate, with a changed constant, holds for each fixed group element. If \(B\) is any physical ball of radius \(r\ge1\), the full growth estimate of [FC](focus_torus_lower_coordinates.md) holds,
\[
                  \dim\mathcal A_t V(B)\le C_d(r+t)^m
                               \qquad(t\ge1).
                    \tag{EP2}
\]
3. Put \(Q_R=[0,R)^m\cap\mathbb Z^m\), \(R\) dyadic. For every bi-invariant order, if distinct sites \(y_i\in Q_R\) are assigned pairwise distinct labels \(g_i\) that are locally realizable in the sense
\[
               g_i\in L\big(B_r(y_i)\big),\qquad 1\le r\le R ,
\]
   then
\[
               \#\{i\}\le C_d R^m (r/R)^{(m-1)/m}.
                    \tag{EP3}
\]
   For the reverse lexicographic comparison in \(b,v,w\), meaning that the smaller entry in the first differing coordinate is greater, the same-scale dyadic pivot sets even coincide exactly.

In particular, a relative pivot construction based on any filtration of the sites can assign distinct labels using cancellations with earlier rows. If a positive fraction of these assignments must also be witnessed by combinations within distance \(o(R)\) of the assigned sites, (EP3) rules this out. No uniform choice of order is required as \(R\) varies.

## 2. The digit tiles

Use the group law
\[
           (b,v,w)(c,u,z)=(b+c,v+u,w+z+c v).
\]
Set \(\beta=(1,\ldots,1)\in\mathbb Z^d\), and change coordinates by the automorphism
\[
            \Psi(b,v,w)=
              (b,v+b\beta,w+\tfrac12 b(b+1)\beta).
\]
The cross term in \(\tfrac12(b+c)(b+c+1)\) gives the automorphism identity. In the changed coordinates the letters become
\[
                     (1,\eta,\eta),\qquad
                       \eta=\nu+\beta\in\{0,1,2\}^d.
\]
Write \(\bar A_h=A_{\Psi^{-1}(h)}\), so the multiplication still has the displayed group law up to nonzero scalars. This is a relabeling of the basis and imposes no symmetry on the twisting factors. The change and its inverse preserve group norm bounds up to a constant on the lattice, by the norm comparison \(|b|+|v|+\sqrt{|w|}\).

With \(\delta_s(b,v,w)=(sb,sv,s^2 w)\), take the digit set
\[
             D=\{(a,\gamma,\xi-a\beta):
                             a\in\{0,1\},\
                             \gamma\in\{0,1\}^d,\
                             \xi\in\{0,1,2,3\}^d\}.
\]
It has \(2^m\) elements. For \(n=2^j\) define
\[
                 D_n=D\,\delta_2 D\cdots \delta_{2^{j-1}}D ,
                  \qquad D_1=\{1\},
                   \tag{EP4}
\]
with the low digits on the left, and \(1\) the group identity. The nested tiles have diameter \(O_d(n)\). For nonnegative integers \(b,u\) with binary digits \(b_k,u_k\), put
\[
         H(b)=\sum_{k\ge0}4^k b_k,\qquad
         f(b,u)=\sum_{k\ge0} 2^k u_k
                         \big(b-(b\bmod 2^{k+1})\big).
\]
The tile \(D_n\) consists of all
\[
       0\le b,v_i<n,\qquad
       F_i(b,v)\le w_i<F_i(b,v)+n^2,\qquad
                  F_i(b,v)=f(b,v_i)-H(b).
                    \tag{EP5}
\]
Indeed the cross terms from the product in (EP4) pair a lower angular digit with all higher time digits, giving \(f\). The central digits give \(-H(b)\) plus an unrestricted integer of \(j\) base-four digits. This proves uniqueness of the digit products and \(|D_n|=n^m\). The bound on the group norm follows since \(f(b,v_i)\le b v_i\) and \(H(b)\le b^2\).

## 3. Exact invariance of the union and surface estimates for the tiles

The union \(D_\infty\) is described by \(b,v_i\ge0\) and \(w_i\ge F_i(b,v)\), since the upper bounds of (EP5) disappear. In the changed coordinates a letter first increases \(b\) by one, then increases each \(v_i\) by \(\eta_i\), adding the new \(b\) to \(w_i\) per unit angular increment. Both elementary moves preserve \(D_\infty\).

Indeed if \(b\) has \(p\) trailing ones, adding one increases \(f(b,u)\) by at most
\[
                  \sum_{k<p}2^k 2^{k+1}
                     =\tfrac23(4^p-1),
\]
whereas \(H(b+1)-H(b)=4^p-(4^p-1)/3\). Thus all the lower bounds \(F_i\) decrease. Their changes in absolute value are \(O(4^p)\). If instead \(u\) has \(p\) trailing ones, put \(c_k=b\bmod 2^{k+1}\). Then
\[
         f(b,u+1)-f(b,u)= b-\left(2^p c_p-\sum_{k<p}2^k c_k\right).
\]
The parenthesis is nonnegative because \(0\le c_k\le c_p\) for \(k<p\), and is \(O(4^p)\). Thus the new central lower bound increases by at most \(b\), justifying the angular move. The discrepancies of the actual central increments from the changes of the lower bounds are \(O(4^p)\) in both elementary moves.

For each elementary move \(s\) we have
\[
                              |sD_n\setminus D_n|
                                          \le C_d n^{m-1}.
                         \tag{EP6}
\]
Horizontal overflow of the incremented coordinate costs at most \(n^{m-1}\) labels. For the remaining horizontal points, the corresponding central box of side \(n^2\) loses at most \(C_d 4^p n^{2d-2}\) labels by the discrepancy estimate, counting the union of the displaced face slabs. There are \(n/2^{p+1}\) integers with exactly \(p<j\) trailing ones in \([0,n)\). Their weighted sum with weights \(4^p\) is \(O(n^2)\). Including the other \(d\) horizontal coordinates gives total loss \(O_d(n^{2d-2} n^2 n^d)=O_d(n^{m-1})\). This proves (EP6), including \(n=1\) by enlarging the constant.

The inverse elementary moves have the same loss by equal cardinalities, and losses for products are subadditive by translation invariance of the counting measure. Each transformed positive letter is a bounded product of the elementary moves. Together with inverses these moves generate the group by the commutator identity. This proves the tile estimate underlying (EP1).

## 4. Rows with coincident pivots

Identify \(D\) bijectively with \(\{0,1\}^m\), matching the identity to the zero digit. Choose an invertible scalar matrix \(C=(C_{\epsilon,d})\) with row zero equal to the coordinate unit vector at the identity, and all entries in each other row nonzero. For example use ones in the first column and the identity plus the all-ones matrix in the nonzero row and column block. For the \(k\)-th vector of binary digits \(\epsilon_k(y)\) of \(y\) define
\[
              r_{k,\epsilon}
                      =\sum_{d\in D} C_{\epsilon,d}
                                       \bar A_{\delta_{2^k}d},
             \qquad
              a_y=\prod_{k\ge0}^{\longrightarrow}
                                       r_{k,\epsilon_k(y)} .
                         \tag{EP7}
\]
The product puts low digits on the left and is finite since \(r_{k,0}=1\). As usual the basis is normalized at the identity. A scalar rescaling there gives this normalization if necessary.

For \(Q_n\), the coefficient matrix of the rows in the basis \(\{\bar A_g:g\in D_n\}\) is a tensor power of \(C\) followed by nonzero diagonal factors. This is because each product of digits in (EP4) occurs exactly once and the twist depends only on the chosen monomial digits. Therefore those rows are a basis of the tile space
\[
                        W_n=\operatorname{span}\{\bar A_g:g\in D_n\}.
\]
Every finite set of physical sites lies in such a cube for large \(n\). This gives independence of every finite row list. The total row span is the span of the union \(D_\infty\) and is invariant by Section 3.

For any aligned dyadic cube \(Q\) of side \(n=2^j\), all its higher digits \(k\ge j\) are fixed. Write \(q_Q\ne0\) for the corresponding product of factors on the right. The same basis calculation gives
\[
                          V(Q)=W_n q_Q.
                          \tag{EP8}
\]
Right multiplication by \(q_Q\) is injective by the domain property. It commutes with left multiplication by each letter. Thus the dimension excess in (EP1) equals the monomial loss \(|\Psi(h)D_n\setminus D_n|\), proving (EP1). The statement for a fixed group element follows in the same way. Cover any physical ball of radius \(r\) by boundedly many dyadic cubes of a common side in \([r,2r)\). On each such cube, \(\mathcal A_t W_n\) has support in a group ball of radius \(O_d(t+r)\) since \(W_n\) is a tile space. Its dimension is \(O_d((r+t)^m)\), unchanged by right multiplication by \(q_Q\). Summing proves (EP2).

## 5. Failure of local distinct pivot assignments

For every bi-invariant order, multiplicativity of the leading exponent gives
\[
                    L(Q)=\Psi^{-1}(D_n)\,\operatorname{lead}(q_Q).
                          \tag{EP9}
\]
At each higher digit the leading exponent of a factor has at most two choices. It is the identity for the zero digit, and the greatest of the common full digit support for every other digit. Thus for dyadic subcubes of \(Q_R\) of side \(n\) there are at most \(R/n\) possible leading exponents of the suffix, and
\[
                   \left|\bigcup_Q L(Q)\right|
                               \le (R/n)n^m .
                          \tag{EP10}
\]
With the reverse lexicographic comparison specified in Section 1 the identity is the greatest digit in every factor, since every digit in the changed coordinates has \(b\ge0\), then \(v_i\ge0\), and \(w_i\ge0\) when \(b=0\). The automorphism preserves lexicographic comparisons. Thus all the sets (EP9) coincide in this order.

Except at most \(C_m R^m r/n\) sites of \(Q_R\) within distance \(r\) of the boundaries of this dyadic partition, a physical \(r\)-ball about a site is contained in one subcube. For distinct pivot assignments, the exceptional sites contribute at most their number. All other labels must come from the union (EP10), by monotonicity of the pivot sets. Hence
\[
                   \#\{i\}\le C_m R^m\left(r/n+(n/R)^{m-1}\right).
\]
Take \(n\) dyadic within a factor two of \((rR^{m-1})^{1/m}\) to prove (EP3). This proves Proposition EP. \(\square\)

There is also a version in which the pivots coincide for **every** order simultaneously inside any prescribed large finite cube. Given \(R=2^L\), use instead a fully nonzero invertible matrix in (EP7) at digits \(k<L\), for example the identity plus the all-ones matrix on all digits. The unchanged higher digits still make the product finite and give the same invariant union argument for \(Q_n\) with \(n\ge R\). On subcubes of \(Q_R\) each suffix now has exactly the same leading exponent for any fixed order. The estimates and exact additivity persist. Every site of \(Q_R\) in this version has support equal to the entire tile \(D_R\) in changed coordinates, so the image of **each** row under a positive letter exits \(V(Q_R)\) despite (EP1).

## 6. Consequence for the proposed inference

An adapted filtration can still remove the algebraic overlap. For any ordering \(y_1,\ldots,y_{R^m}\) of the sites, the successive spans add one new pivot apiece, by monotonicity and equality of pivot cardinality with dimension. Formula (EP3) shows that at most a vanishing fraction of these distinct labels have any representative near the assigned site at scales \(o(R)\). This statement even permits arbitrary reassignments of distinct labels. The estimate persists under a common nonzero right multiplier of the rows, which translates every pivot set on the right. The construction also has the physical-ball pivot covering estimate of PV, since (EP2) bounds the common growth of the translates of any finite list in that ball.

The missing hypothesis is the exact local relation \(A_{s_\nu}a_y\in V(B_1(y))\) of PV1. Global invariance and a small codimension of the subspace satisfying a cube relation do not imply this pointwise condition. For example, a site whose time digit in the support of its polynomial can reach \(n-1\) inside \(Q_n\) can be taken far from the physical cube boundary in the construction (EP7). Choose the physical vector of digits nonzero at every one of the \(j\) positions, by taking two physical coordinates with complementary alternating binary digits, and set the other coordinates near \(n/2\). Its support contains a monomial at time \(n-1\). A positive letter sends this term to time \(n\), beyond the entire span \(W_n\), even while \(B_1(y)\subset Q_n\). Thus a route through relative pivots must use further information, for example exact locality, or must accommodate labels without local representatives. The proposition makes no assertion about excluding critical dimension under the full comparison hypotheses.
