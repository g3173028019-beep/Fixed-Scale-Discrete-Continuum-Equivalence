# A sparse frame criterion for exact polynomial-dimensional realizations

27 December 2026. This sufficient criterion replaces the orthonormal eigenbasis with bounded label changes in Theorem D by a redundant system. A sparse extension of the measured multipliers need only be self-adjoint and bounded. Its action on the extra directions can be noncommuting and need not come from any pointwise products. The proof turns such an extension into the conditional moments required for an exact reversible chain.

## 1. Hypotheses and conclusion

Let \(X\) be a closed connected Riemannian manifold with probability volume. Observe the complete cutoff through \(\Lambda_*\) of its positive Laplacian \(\Delta\), with real orthonormal Laplace eigenbasis \(1,f_1,\ldots,f_m\). The restricted heat can first be diagonalized on the centered band, rotating the extension matrices by the same orthogonal change. See [the basis clarification](review_fock.md) for the local-box version. Assume the compact image
\[
                   K=\{(f_1(x),\ldots,f_m(x)):x\in X\}
\]
is a real algebraic set. It suffices that it be the common zero set of a list of real polynomials in a fixed large box containing the spectra described below. The list can be infinite. In Section 6 we verify this condition on every compact homogeneous manifold for every group-invariant finite band. Alternatively the extension operators below may already commute with joint spectrum contained in \(K\), in which case the algebraicity condition is unnecessary. Take \(m\ge1\).

The following data are a **sparse extension** of the measured operators, in real Hilbert spaces.

* A countable index set \(I\), labels \(\nu_i\in\mathbb N_0^s\) of uniformly bounded multiplicity, and numbers \(\lambda_i\ge0\). For \(h_i=\|\nu_i\|_\infty\) there are fixed \(c,C>0\) with
\[
           c(1+h_i)^2\le 1+\lambda_i\le C(1+h_i)^2.                \tag{1}
\]
* A Hilbert-space isometry \(Q:L^2(X)\to\ell^2(I)\), intertwining heat with the diagonal multipliers \(b_i(\tau)=e^{-\tau\lambda_i}\) at one positive time, equivalently at all of them. In particular \(q_i=Q^*e_i\) is either zero or an eigenfunction of energy \(\lambda_i\). Rows may be redundant.
* Bounded real self-adjoint matrices \(T_p\) with \(T_p Q=Q M_{f_p}\). Their entries vanish whenever \(\|\nu_i-\nu_j\|_\infty>l\) for one fixed \(l\). No commutation condition is imposed away from \(Q L^2(X)\).

**Theorem SF.** These hypotheses suffice for exact positive-gap stationary word equivalence at every prescribed positive heat step on the entire lattice \(a\mathbb Z^n\) whenever \(a>0,\ n\ge s+1\). There are positive probability masses, a positive semidefinite reversible stochastic step of finite Euclidean jump length with all lattice nearest neighbors in its support, and a common unital band isometry intertwining the complete cutoff at \(e^{-\tau\Lambda_*}\). Every length and all strictly positive integer gaps are allowed. The construction can work on the same masses with commuting steps for a prescribed compact interval of positive times, including all mixed words.

One may alternatively require the support-ball upper bound \(C'(1+R)^s L(1+R)\) whenever \(L\ge1\) is nondecreasing and \(\sum_{k\ge0}L(2^k)^{-1}<\infty\). Then the full lattice of dimension \(s+1\) suffices with bounded jumps, without the requirement of all nearest-neighbor pairs. This is a sufficient condition. Minimality of the number \(s\) is not assumed.

When the measured probes separate points, the input is expressible entirely on the intrinsic reached representation. Indeed the operators \(M_{f_p}\) and heat are obtained from the positive-gap words by the isometry and injective heat argument. The compact image can be tested as their joint spectrum since volume has full support. The extension hypotheses quantify over an isometry and sparse operators, without selecting a microscopic site dictionary.

## 2. Correcting a possibly noncommuting extension

The issue is the range of the observed tuple on the extra directions. Arbitrary hidden matrix entries may be too large or mutually incompatible to arise by multiplication by near-continuum probes. The next lemma uses only polynomials of fixed finite degree in the proposed extensions.

Write \(\mathcal H_1=Q L^2(X)\), \(\mathcal H_2=\mathcal H_1^\perp\). Both reduce the \(T_p\). Let \(M\) exceed all the operator norms and all \(\|f_p\|_\infty\), and use the box \([-M,M]^m\) for the algebraicity hypothesis.

**Lemma SF1.** Given \(\delta>0\), there are bounded self-adjoint finite-displacement operators \(B_p\) on the label space, still satisfying \(B_p Q=Q M_{f_p}\). There is a continuous positive-operator-valued density \(D(y)\) on \(\mathcal H_2\), bounded in operator norm and satisfying \(\int_X D(y)\,dy=I_{\mathcal H_2}\), such that
\[
          \|B_p-C_p\|<\delta,\qquad
     C_p=(Q M_{f_p}Q^*)|_{\mathcal H_1}\ \oplus\
                                  \int_X f_p(y)D(y)\,dy .          \tag{2}
\]
The \(B_p\) can be taken of norm at most \(M\). The difference in (2) vanishes on \(\mathcal H_1\).

**Proof.** For a small tolerance \(\eta>0\), use a finite continuous partition of unity on \(K\) subordinate to small balls with centers in \(K\). For each center choose a nonnegative continuous probability density \(r_j\) on \(X\) supported where the probe tuple is close to that center. This is possible by full support. Write \(c_{pj}=\int f_p r_j\). Approximate the square roots of the partition functions uniformly on \(K\) by real polynomials \(q_j\), using Stone–Weierstrass. With small enough balls and approximation error, the functions
\[
            1-\sum_j q_j^2,\qquad x_p-\sum_j c_{pj}q_j^2
\]
have sup norm at most \(\eta\) on \(K\). Evaluate polynomials on the \(T_p\) by a fixed ordering of every monomial. Put \(P_j=q_j(T)\). Consider the finite list of self-adjoint noncommutative polynomials
\[
               I-\sum_j P_j^*P_j,\qquad
               T_p-\sum_j c_{pj}P_j^*P_j .                         \tag{3}
\]

We claim that there is a self-adjoint polynomial contraction \(W\) in the \(T_p\), equal to the identity on \(\mathcal H_1\), such that \(\|W R W\|\le2\eta\) for every \(R\) in (3). If the \(T_p\) commute with joint spectrum in \(K\), simply take \(W=I\) by the joint spectral theorem. Otherwise take a countable list \(\mathcal R\) consisting of the commutators and the ordered evaluations of polynomials defining \(K\). A countable defining subfamily suffices since the open complement in the box is second countable. For each integer \(j\ge1\) set
\[
   F_j=\sum_{\substack{R\text{ among first }j\text{ of }\mathcal R\\
                       w\text{ a word of length }\le j}}
                 (R w(T))^*(R w(T)),
   \qquad C_j'=1+\|F_j\|,\qquad
   W_j=(I-F_j/C_j')^{\lceil j^2 C_j'\rceil}.
\]
Use the whole list when shorter, including the empty word. Then \(0\le W_j\le I\), and \(W_j=I\) on \(\mathcal H_1\) because the commutative tuple there lies in \(K\). For every fixed relation and word,
\[
          \|R w(T) W_j\|^2\le\|W_j F_j W_j\|
                        \le \sup_{t\ge0} t e^{-2j^2t}\longrightarrow0 .
\]

For any fixed expression \(R\) in (3), \(\limsup_j\|W_j R W_j\|\le\eta\). Otherwise choose a subsequence of unit vectors \(v_j\) testing a larger absolute quadratic form. Put \(u_j=W_j v_j\). Pass to a further subsequence on which all inner products of formal words applied to \(u_j\) converge, by countability and the norm bound \(M\). The limiting positive Gram form on the words defines a Hilbert space after quotient and completion. Left multiplication by the \(p\)-th symbol is self-adjoint and bounded by \(M\), by passing these inequalities to the limit on each finite polynomial vector. The commutators and defining relations kill every word vector by the preceding estimate. The resulting commuting tuple therefore has joint spectrum in \(K\), by the joint spectral theorem. At the empty word, of norm at most one, the absolute quadratic form of (3) is at most \(\eta\). This contradicts the chosen subsequence. This compactness argument proves the claim for one finite choice \(W=W_j\). It introduces no limit in the final chain.

Now put
\[
      B_p=W T_p W,\qquad
      E_j=(1+2\eta)^{-1} W P_j^*P_j W .
\]
The finite family \(E_j\) consists of positive operators with \(\sum E_j\le I\), by the first expression of (3) and \(W^2\le I\). By the others,
\[
                 \left\| B_p-\sum_j c_{pj} E_j\right\|
                       \le 2\eta(1+M).
\]
Indeed a positive contraction sum bounds the norm of a real linear combination by the largest coefficient. Restrict the \(E_j\) to \(\mathcal H_2\) and use the continuous density
\[
               D(y)=I-\sum_j E_j+\sum_j r_j(y) E_j
                           \quad\text{on }\mathcal H_2 .
\]
It is positive, bounded and integrates to the identity. The means of the \(f_p\) vanish, so its first moments are exactly the indicated linear combinations. All operators constructed by polynomials reduce the two subspaces. The original action is unchanged on \(\mathcal H_1\), and every finite polynomial still has finite label displacement. Taking \(2\eta(1+M)<\delta\) proves the lemma. \(\square\)

## 3. Exact low coordinates and control of the number of active indices

Fix \([\tau_0,\tau_1]\) with \(\tau_0>0\), allowing equality. Let \(c_*>0\) be the common minimum of the heat density on this interval. Use the hierarchy of [D, Sections 2–4](duality_max.md) with \(s\) in place of its number of label coordinates. Denote its mean transition by \(B_*\), to distinguish it from the proposed multiplier extensions \(B_p\). Fix \(N\) so its norm off constants is at most \(\theta^N<e^{-\tau_1\Lambda_*}\). Its comparison constant \(C_N\) in (12) of D is fixed at this stage. Neither constant depends on the label width of \(B_p\) or on the number of conditional outcomes per cluster.

For any eigenvector \(q\) of energy \(\lambda\) with \(\|q\|_2\le1\), the heat density diagonal gives
\[
                  \|q\|_\infty^2\le C_2 e^{\tau_0\lambda/4}.
\]
This also holds for a zero row. Consequently, uniformly under isometric changes of coordinates inside the energy blocks and removal of surplus indices, we have a common finite majorant
\[
             \sum_{i\in I} b_i(\tau_0)(1+\|q_i\|_\infty)^2\le C_3 . \tag{4}
\]
Moreover the tail over \(h_i>H\) is at most \(C_4 e^{-c_4 H^2}\). Both estimates follow from (1) and bounded multiplicity.

Choose a positive \(\epsilon\le1/8\) with \(12\epsilon C_3<c_*/4\) and put, as in D,
\[
      c_\epsilon=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
      \kappa=\frac{(1-c_\epsilon)^{3/2}\epsilon^3}
                         {(1+\epsilon^2)^{3/2}} .
\]
Now fix the output of SF1 with \(\delta<\kappa/(8m)\). Its width, its norms and its density bound are fixed before taking the following truncation threshold. We keep all energies in the actual infinite model.

For a sufficiently large integer \(H\) put \(E_H=C(1+H)^2\) using the upper constant of (1). In every energy block of \(\ell^2(I)\) through \(E_H\), keep just the physical subspace from \(Q\). Give it an orthonormal coordinate basis from any orthonormal eigenbasis of \(X\), using the specified \(1,f_p\) in their blocks. There are enough old indices of that energy, so assign these coordinates distinct old labels within the block, deleting only the orthogonal extras at those energies. Leave higher coordinates intact. Formally this is compression by an isometry \(R_H\) of the new coordinate space into the old space, whose image contains \(Q L^2(X)\). Use \(R_H^*Q,\ R_H^* B_p R_H,\ R_H^* C_p R_H\), and the compressed hidden density. In the new notation keep the same names. Equations (1)–(4) and the exact intertwining \(B_p Q=Q M_{f_p}\) still hold. Every \(h_i\le H\) is now a pure physical coordinate, meaning \(e_i\in QL^2(X)\), with \(q_i\) an actual normalized eigenfunction. All observed functions have pure coordinates, of bounded labels independent of \(H\) once \(H\) is large. Designate the constant by 0 and the observed nonconstant indices by \(1,\ldots,m\).

All old indices of the altered energy blocks have labels of size \(O(1+H)\) by the lower bound in (1). Thus the new \(B_p\) have common displacement at most \(l_H\le C_5(1+H)\), with \(l_H\ge1\) integral. It is not necessary for the compressed \(C_p\) to have finite displacement. Crucially, \(B_p-C_p\) still vanishes on every pure coordinate, and in particular in all its rows and columns through label size \(H\).

Use the positive type profiles \(w_i,\alpha_i\) and coefficient matrices \(W_i\) of (9)–(13) of D for each **nonconstant** index. Use \(l_H\) for the width and \(H\) for the size through which \(W_i=B_*\). Recall that \(w_i\) starts as the common type vector through \(H+l_H\), rotates to the head vector in \(T\) further label units, stays there for width \(l_H\), then is the tensor product of adjacent rotations of period \(T\) in the \(s\) coordinates. The proof of the profile identities uses these plateaus, \(T>2l_H\) and the conditional type proportions. It does not require \(H\ge2l_H\) or the observed labels to lie below \(H-l_H\). The only additional use of these bounds in D was to keep the correction zero in triples with two observed indices. Here if either nonconstant index has size at most \(H\) and the corresponding \(B_p\) entry is nonzero, the other index has size at most \(H+l_H\), so both type vectors already coincide. This gives precisely the needed property.

For clarity the identities used below are
\[
 \begin{split}
 &\|\alpha_i\|_2=1,\quad W_i\alpha_i=\alpha_i,\quad
                 0\le W_i\le C_N B_* \quad\text{entrywise},\\
 & W_j\alpha_i=\omega_{ij}^{-1}\alpha_j,\quad
     \omega_{ij}=\langle w_i,w_j\rangle^{-1}
             \le\sec(\pi l_H/(2T))^s
       \quad\text{if }\|\nu_i-\nu_j\|_\infty\le l_H .
 \end{split}                                                        \tag{5}
\]
Each \(W_i\) is a positive semidefinite self-adjoint contraction on the cluster space, supported on the clusters at which \(\alpha_i\) is nonzero. For \(h_i\le H\), \(\alpha_i=1\) everywhere.

On nonconstant indices put \(B'_{p,ji}=\omega_{ij} B_{p,ji}\) within the stated width, zero outside it. Choose \(T>2l_H\) so that
\[
                       \|B'_p-B_p\|<\kappa/(8m)                    \tag{6}
\]
on the nonconstant block. Indeed the absolute row sums of the difference are bounded by \(M b(2l_H+1)^s(\sec(\pi l_H/(2T))^s-1)\), where \(b\) is the label multiplicity bound. Since \(\sec(u)^s-1=O_s(u^2)\) near zero, one may use \(T=\lceil C_6(1+H)^{s+2}\rceil\) with a fixed sufficiently large constant. The number \(D_H\) of active indices in each cluster is now bounded by a fixed polynomial in \(1+H\), by the count immediately following (10) of D. The comparison constant in (5) has not changed.

## 4. A finite conditional moment construction

At a fixed cluster use only its active nonconstant indices. The following random variables give exactly the conditional means, covariances and triples needed. Write \(\Pi_2\) for the orthogonal projection onto the hidden subspace of the current coordinate space. Put
\[
       G_{ij}(y)=\langle \Pi_2e_i,D(y)\Pi_2e_j\rangle .
\]
This is a continuous positive semidefinite matrix of uniformly bounded norm, say at most \(C_D\). For \(y\) of probability volume on \(X\) and an independent vector \(\sigma\) of independent symmetric signs, use
\[
              \psi_i=q_i(y)+(G(y)^{1/2}\sigma)_i .
\]
The hidden term vanishes at every pure index. In particular \(\psi_p=f_p(y)\). Since \(q_i=Q^*e_i\), the physical Gram is the compression of \(QQ^*\), and the integrated hidden Gram is the compression of \(\Pi_2\). Therefore
\[
      \mathbb E\psi_i=0,\qquad \mathbb E\psi_i\psi_j=\delta_{ij},
             \qquad \mathbb E\psi_p\psi_i\psi_j=C_{p,ji}
                                  \quad(p=1,\ldots,m).              \tag{7}
\]
The last assertion follows by conditioning on \(y\) and using (2). Also \(|\psi_i|\le\|q_i\|_\infty+\sqrt{C_D D_H}\). The joint values of these variables are compact. A finite positive cubature reproduces every listed moment, with at most \(1+D_H+D_H^2+D_H^3\) outcomes by the finite convex hull argument. It can include degree four as well by allowing \(D_H^4\) more outcomes. Retain the associated node \(y\) at each outcome. Use this finite distribution henceforth.

For independent symmetric signs \(Z,\xi_p\) and an independent sign vector \(\zeta\) on unobserved active indices, put \(V_p=\xi_p\) for the observed indices and
\[
             F=\sum_{p=1}^m \xi_p (B'_p-C_p)/\kappa,\qquad
             (V_i)_{i\ {\rm unobserved}}=(I+F)^{1/2}\zeta ,
\]
where \(F\) is compressed to those unobserved active indices. By SF1 and (6) its operator norm is at most \(1/4\). A small **operator** norm suffices here. We do not require the absolute row sums of \(B_p-C_p\) to be small. By the choice of the initial plateau, \(F\) has zero row and column at every index of size at most \(H\), so \(|V_i|=1\) there. At all indices \(|V_i|\le2\sqrt{D_H}\). The unconditional covariance of the \(V_i\) is the identity. Conditioning on the \(\xi_p\) gives
\[
                    \mathbb E V_p V_i V_j=(B'_{p,ji}-C_{p,ji})/\kappa .
\]
If either \(i\) or \(j\) is observed both sides are zero, by the pure-coordinate property and the plateau. The identity also allows a diagonal entry \(i=j\).

Now put
\[
          A_i=\frac{(1+\epsilon\sqrt{c_\epsilon} Z)\psi_i
                           +\epsilon\sqrt{1-c_\epsilon}\,V_i}
                           {\sqrt{1+\epsilon^2}} .
\]
The noise family is independent of the baseline variables \(\psi_i\). Expanding and using (7) gives
\[
        \mathbb E A_i=0,\qquad \mathbb E A_i A_j=\delta_{ij},
        \qquad \mathbb E A_p A_i A_j=B'_{p,ji}.                    \tag{8}
\]
Indeed the coefficient on \(C_{p,ji}\) is \((1+3c_\epsilon\epsilon^2)/(1+\epsilon^2)^{3/2}=1\). Mixed terms with two \(V\)'s vanish by the remaining centered baseline variable. At indices through \(H\), normalization of \(q_i\) and \(|V_i|=1\) give the bounds
\[
   |A_i-q_i(y)|\le4\epsilon\|q_i\|_\infty,\qquad
   |A_i|\le2\|q_i\|_\infty\quad(h_i\le H).
\]
At all other indices \(|A_i|\le C_7(\|q_i\|_\infty+\sqrt{D_H})\), with \(C_7\) independent of \(H\).

## 5. Exact propagation and entry signs

Give each atom its cluster mass times its conditional mass. Extend \(A_i\) and conditional coefficients by zero outside active clusters. With \(G_0\) the conditional mean of a site function \(G\) and \(G_i=\mathbb E(A_iG\mid\text{cluster})\), use
\[
    P_\tau G=B_*G_0+\sum_{i\ne0} b_i(\tau) A_i W_i G_i,\qquad
    J e_0=1,\quad J e_i=\alpha_i A_i,\quad U=JQ.                  \tag{9}
\]
The sum acts on orthogonal coefficient spaces. Each \(P_\tau\) is self-adjoint and positive semidefinite, fixes constants, and all these operators commute. Also \(J\) is an isometry by (5) and (8), \(P_\tau J=J\operatorname{diag}(b_i(\tau))\), and \(U1=1\).

To prove stochasticity, compare an entry divided by the destination conditional probability and the mean transition entry to the continuum heat kernel at the two retained nodes. If the mean entry vanishes, (5) already forces the entire entry to vanish. On positive mean entries, the terms with \(h_i\le H\) use the scalar matrix \(B_*\) and pure physical coordinates. Their accumulated error is at most \(12\epsilon C_3<c_*/4\). The continuum heat density has the expansion
\[
                \sum_i b_i(\tau)q_i(y)q_i(y')
\]
including the constant. This follows on each finite energy block by Parseval from \(Q^*Q=I\), and the sum converges uniformly by (4). Thus the omitted continuum tail and all actual high terms together cost at most \(C_8(1+D_H)e^{-c_8 H^2}\) by (4), (5) and the high bound after (8). The constants are fixed before \(H\) is chosen. Taking \(H\) once sufficiently large makes this cost below \(c_*/4\). All allowed entries are therefore positive. Conditional probabilities are positive on the retained atoms, and the support is precisely that of \(B_*\) in cluster coordinates.

The constant output in multiplying \(A_p\) by \(J e_i\) has conditional mean \(\delta_{pi}\), since \(\alpha_p=1\). In each active nonconstant output \(j\), the incoming coefficient is \(\alpha_i B'_{p,ji}\), also zero wherever \(i\) is absent. By (5), \(W_j\) sends it to \(\alpha_j B_{p,ji}\). Outside the given width the incoming coefficient is zero. For the constant input \(B_p e_0=e_p\) by the exact physical action. The constant row of \(B_p\) is the adjoint identity. These facts give
\[
          P_\tau M_{A_p}J=J\operatorname{diag}(b_i(\tau))B_p.
\]
In particular \(U f_p=A_p\), and
\[
        P_\tau U=Ue^{-\tau\Delta},\qquad
        P_\tau M_{U f_p} U=U e^{-\tau\Delta} M_{f_p}.
\]
This proves exact word agreement by propagating from the right. The two small perturbations in the proof are used only for entry signs and the existence of a positive covariance. There is no error in the transported operators.

Every observed channel is a pure coordinate of size at most \(H\). There and in the mean space the complementary norms are at most \(\theta^N\), below the selected threshold. Every redundant coordinate not removed in Section 3 has energy above \(E_H\), and every physical omitted mode has energy above \(\Lambda_*\). The whole spectral projection on \([e^{-\tau\Lambda_*},1]\) is consequently just the observed band. Since the first observed cutoff was arbitrary, the construction works also for all its smaller complete cutoffs with the same operators.

The conditional outcome count is uniformly bounded at the final \(H\). The placement of Theorem D, Section 6 now applies verbatim. For the alternative graph envelope use [E](duality_max_growth.md) and [F](duality_max_embedding.md) for the hierarchy and placement, with their own comparison constants fixed before choosing \(\epsilon\) and \(H\). They use the same type profile and conditional coefficient argument. This proves SF. \(\square\)

## 6. Algebraicity for homogeneous observables

Let a compact group \(G\) act transitively and preserve the observed space and its real inner product. In a real orthonormal basis the feature image \(K\) is the orbit of one point \(z_0\) under a finite-dimensional orthogonal representation. For any \(z\notin K\), the compact orbits of \(z,z_0\) are disjoint. A polynomial uniformly approximating 0 and 1 on these two orbits to error less than \(1/3\) exists by Stone–Weierstrass on their compact union. Average that polynomial over \(G\). The result is an invariant polynomial of the same degree bound, because the action is linear, and still separates the two orbits. Subtract its constant value on \(K\). Using one such equation for each outside point cuts out \(K\) as a real zero set. A countable family suffices by the countable base of Euclidean space. This proves the algebraicity needed in SF1 without asking for a presentation of the invariant ring.

## 7. A finite quotient and submersion consequence

Suppose a Riemannian probability space \(Y\) already satisfies the bounded-change eigenbasis criterion of D with \(s\) coordinates. Let \(X\) be a quotient whose normalized pullback is an isometry \(Q\) into \(L^2(Y)\), preserves simultaneous multiplication of smooth functions there, and intertwines heat. If the lifted band lies in a finite cutoff on \(Y\) with the bounded-change rule, use the full orthonormal basis of \(Y\) for the row coordinates and the lifted multipliers for \(T_p\). This tuple commutes with joint spectrum contained in the feature image of \(X\). Thus no algebraicity of the latter is needed. The frame hypotheses hold whenever the two-sided growth relation (1) for the label sizes holds. This applies even when an invariant projection acts densely inside high multiplicity blocks. No projection on those high auxiliary coordinates is needed.

In particular for a finite covering by a homogeneous manifold of dimension \(s\) with those labels and (1), the same Euclidean dimension \(s+1\) suffices for the quotient. The covering need not be regular. For a left-transitive normal homogeneous quotient of a compact group with a compatible chain, one may choose the covering space to be an intermediate homogeneous quotient of lower dimension, provided the same pullback conditions hold. These comparisons are existence results for the specified operators and word family. They impose no identification between the atomic sites and physical points of the quotient.
