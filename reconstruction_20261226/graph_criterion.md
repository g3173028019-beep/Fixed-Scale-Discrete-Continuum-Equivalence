# An intrinsic criterion on a prescribed finite or countably infinite graph

## 1. What is fixed

The input is the inner product and unit of a real finite-dimensional band \(V\), its restricted transition with spectrum in \([\beta,1]\) for \(0<\beta<1\), and all stationary multilinear words at strictly positive integer gaps. A smooth source with a fixed heat step and a complete cutoff supplies such data. Their reached space \(\mathcal H\), unit \(e\), transition \(T\) and multipliers \(A_f\) are intrinsic by the construction in [the reverse theorem](reverse.md). We assume that the Gram representation is consistent. The reached space and bounded operators exist, \(T\) is injective and self-adjoint, \(A_1=I\), \(A_f e=f\), and \(T A_f\) acts by the indicated half-word extension. They reproduce every tensor and the entire cutoff of \(T\) is \(V\). These properties hold for a smooth source even without separation by restricting to its reached space.

Fix a finite or countable vertex set \(X\), permitted symmetric pairs \(E\subset X^2\) including the desired loops, and optional positive probability weights \(w_x\). Seek a reversible stochastic transition with support contained in \(E\) and an exact word equivalence. One may demand positive semidefiniteness by taking \(\alpha=0\), or allow negative spectrum by taking \(\alpha=-1\). Entries are always nonnegative. We distinguish a uniform upper bound \(0\le\gamma<\beta\) on the hidden spectrum from requiring only that the entire spectral projection on \([\beta,1]\) is observed.

The test has a generally nonconvex frame part. Given the frame, the transition variables admit a convex dual test on finite-rank trace expressions. There is no assertion of a finite algorithm for infinite data.

## 2. Necessary and sufficient conditions

**Theorem G.** For a prescribed uniform upper bound \(\gamma\), the following conditions are jointly necessary and sufficient.

**Frame and values.** There exist weights \(w_x>0\) summing to one (the prescribed weights when given), and vectors \(z_x\in\mathcal H\) satisfying
\[
 \langle z_x,e\rangle=1,\qquad
 \sum_x w_x\,z_x\otimes z_x=I_{\mathcal H},\qquad
 \sup_x |g_f(x)|<\infty,\quad g_f(x)=\langle z_x,f\rangle\quad(f\in V),
\]
\[
 \sum_x w_x g_f(x)\,z_x\otimes z_x=A_f \qquad(f\in V).
\]
All sums have their operator meaning by boundedness and the first frame identity. Write \(J:\mathcal H\to\ell^2(X)\), \((Ju)_x=\sqrt{w_x}\langle z_x,u\rangle\). In unweighted counting coordinates let
\[
  L_f=\operatorname{diag}(g_f)J-JA_f,\quad
  Z_0=\overline{\operatorname{span}}\{\operatorname{ran}L_f:f\in V\},
  \quad Q=I-JJ^*-\Pi_{Z_0}.
\]
The identities imply \(J^*L_f=0\), so \(Q\) is a projection. The entire \(Z_0\) must be killed by the transition.

**Support and spectrum.** Put \(S_0=JTJ^*+\alpha Q\). Require, for every real symmetric matrix \(Y\) with only finitely many nonzero entries and \(Y_{ij}\ge0\) on \(E\),
\[
         \operatorname{Tr}(Y S_0)
               +(\gamma-\alpha)\operatorname{Tr}\big((QYQ)_+\big)
                     \ \ge\ 0 .                                \tag{G}
\]
Here the positive spectral part of a finite-rank operator has a finite trace even when \(Q\) has infinite rank. To prescribe lower bounds \(b_{ij}\ge0\) on entries in **symmetric** coordinates for allowed pairs, put \(\sum_{(i,j)\in E}Y_{ij}b_{ij}\) on the right. For exact support one can existentially choose a strictly positive symmetric array on the permitted pairs, with no common positive lower bound assumed. The corresponding lower bound on actual transition entries is \(b_{ij}\sqrt{w_j/w_i}\).

**Proof.** Any realization gives the isometry from [H1](countable_boundary.md) on the source reached space. In counting coordinates this is \(J\); apply the Riesz representation to its rows. Compressing the observed multipliers proves the frame identities. The reducing image of \(J\) carries \(T\), and every \(L_f\) takes values in the kernel. Thus all self-adjoint completions before imposing signs and graph support are exactly
\[
             S=S_0+R,\qquad 0\le R\le(\gamma-\alpha)Q .
\]
On \(Z_0\) the eigenvalue is necessarily zero. A negative upper bound \(\gamma\) would additionally require \(Z_0=0\).

The interval is weak-operator compact, by compactness of the operator norm ball in that topology and weak closedness of positivity and order constraints. Its image in any finite collection of entries is compact convex. On a finite list it intersects the required equalities and inequalities exactly when there is no separating linear functional. Such functionals are precisely the symmetric finite-support \(Y\) in (G), allowing arbitrary signs on forbidden entries. The maximum of \(\operatorname{Tr}(YS)\) over the interval is its left side since \(R\) can be the positive spectral projection of \(QYQ\) times \(\gamma-\alpha\). Thus each finite list is feasible. Compactness and the finite intersection property give **one** completion meeting all entry requirements.

Conversely a completion fixes \(Je=(\sqrt{w_x})_x\), so \(P_{ij}=S_{ij}\sqrt{w_j/w_i}\) is reversible stochastic with the specified support. Row sums follow by pairing each row of \(S\) with \(Je\). It intertwines the transition and kills the multiplication defects. Applying H1 on the reached space gives exact agreement of the words. The complement is invisible above the chosen threshold. \(\square\)

## 3. No uniform margin

**Theorem G'.** Replace the interval on the free space \(Q\ell^2\) by
\[
                  0\le R\le W=(\beta-\alpha)Q-D
\]
for some positive trace-class operator \(D=QDQ\) strictly positive in quadratic form on \(Q\ell^2\) and bounded above by \((\beta-\alpha)Q\). For zero free space take \(D=0\). Replace the second term of (G) by \(\operatorname{Tr}((W^{1/2}Y W^{1/2})_+)\). With this existential choice the tests characterize exactly completeness of the projection on \([\beta,1]\), with no imposed uniform bound.

**Proof.** On the free space completeness requires \(S_{\rm free}\le\beta I\) and \(\ker(\beta I-S_{\rm free})=0\). A bounded positive injective \(B=\beta I-S_{\rm free}\) dominates a positive injective trace-class operator. Take a strictly positive diagonal trace-class contraction \(D_0\) in any orthonormal basis and set \(D=B^{1/2}D_0B^{1/2}\). Conversely domination of such a \(D\) forces injectivity. Every \(0\le R\le W\) factors as \(W^{1/2}CW^{1/2}\) with \(0\le C\le I\). Define a bounded form on \(\operatorname{ran} W^{1/2}\) by \((W^{1/2}x,W^{1/2}y)\mapsto\langle Rx,y\rangle\), extend by continuity and set it to zero on the orthogonal complement. This gives the stated trace test and the same compactness argument applies. \(\square\)

## 4. Additional observations and the smooth reverse theorem

Specified instantaneous moments are equations on the frame alone:
\[
              \sum_x w_x\prod_{i=1}^k g_{f_i}(x)
                       =C_k(f_1,\ldots,f_k;0,\ldots,0).
\]
They should not be silently included when only positive gaps are stipulated. For equality with zero gaps at **every** order impose \(L_f=0\) for all \(f\). This is incompatible with countable atomicity for any nonconstant smooth probe. If an \(n\)-dimensional Euclidean lattice of spacing \(a\) and jump bound \(L\) is required, take \(E=\{(x,y):|x-y|\le L\}\) on \(a\mathbb Z^n\). The tests remain valid. The restrictions in [C6](dimension_count_flat.md) and [C3](dimension_count.md) can exclude entire spatial classes without searching for frames.

The free operator in G or G' can be noncompact. If one requires the entire orthogonal complement to have transition zero, the completion is forced to \(S=JTJ^*\). The sign and support conditions then reduce directly to the entries \(\langle z_x,Tz_y\rangle\), with the appropriate factors of \(\sqrt{w_xw_y}\).

Under the separation and spanning assumption of [Theorem V](reverse.md), its tests I–IV characterize the smooth target of dimension four by choosing rank four. The present tests characterize the corresponding exact reversible microscopic realizations on a prescribed graph. Both start from the **same abstract measured tensors**, without postulating common points. These are necessary and sufficient conditions for a specific class of equivalences. Preservation of all microscopic observables would be a different question.
