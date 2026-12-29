# Bounded degree and the sharp multiplier ideal can coexist

27 December 2026. This note uses the positive-gap protocol and H1 of the [countable boundary chapter](../reconstruction_20261226/countable_boundary.md). All occurrences of a scale in the proof are internal to a single countable graph or estimates on its operators. There is no limit of models.

**Theorem K.** Let \(d\ge1\). For every sufficiently small \(\eta>0\) there exists a connected countable bounded-degree support graph, a positive probability on its vertices, and a reversible positive semidefinite stochastic step matching the entire first band of the square \(d\)-torus with heat multipliers \(\eta^{2|p|^2}\), \(p\in\mathbb Z^d\), and all stationary words with strictly positive integer gaps in that band. In the forced isometry \(U\), for each first-band probe \(f\),
\[
 s_n(M_{Uf}U-UM_f)\ \le\ C_f\,\frac{n^{-1/d}}{\log(2+n)}
 \qquad(n\ge1).
 \tag{K1}
\]
Consequently every defect belongs to all \(S_{d,q}\), \(q>1\), simultaneously. The exclusion at \(q=1\) for the whole tuple from H3 survives. In particular bounded degree permits \(S_4\) defects for the point-separating first band of a four-torus. Give the edges of the support graph any common elementary length \(a>0\). One step then has propagation at most \(a\). This graph is not asserted to admit a Euclidean placement. The construction uses a sufficiently long positive heat step relative to radius squared. Any given positive heat time can instead be used by choosing the torus radius accordingly.

Here and below the constant in a norm bound can depend on \(d\) and on choices made before taking \(\eta\) sufficiently small. In particular this does not make the full defect norm arbitrarily small at bounded degree. The estimate is for the tail of the singular values.

## 1. A sparse matrix problem on the high frequencies

Use the real observed orthonormal functions \(f_1,\ldots,f_m\), \(m=2d\), given by all \(\sqrt2\cos x_j,\sqrt2\sin x_j\). Write \(H\) for the high space with complex Fourier coordinates indexed by
\[
 \Omega=\mathbb Z^d\setminus\{0,\pm e_1,\ldots,\pm e_d\}.
\]
The real form is conjugate symmetry of the coefficients. Put
\[
 A_i=\Pi_H M_{f_i}|_H,\quad
 b_{ij}=f_i f_j-\delta_{ij},\quad
 \Lambda_{pp}=\eta^{|p|^2}\quad(p\in\Omega).
\]
All \(b_{ij}\) belong to \(H\), since no signed sum of three first phases is zero. The \(A_i\) are Hermitian nearest-neighbor matrices with at most two entries per row. Let \(E\) include into \(H\) the coordinate space of a finite symmetric set of frequencies containing the supports of the \(b_{ij}\), for example \(\Omega\cap\{\|p\|_1\le2\}\). Write \(b_{ij}=E c_{ij}\).

We first construct the following objects on a countable collection of coefficient rows, with counting measure.

* An isometry \(Q\) from \(H\), diagonal real matrices \(D_i\) with a uniform bound, and a bounded matrix \(J\) on the finite domain of \(E\), supported on finitely many distinguished rows called anchors. All \(D_i\) vanish on the anchors.
* A self-adjoint matrix \(S\) of bounded row support, with \(\|S\|\le C\eta^{3/2}\), such that
\[
 \begin{split}
  Q^*D_i Q&=A_i,\qquad Q^*J=E,\qquad SQ=Q\Lambda,\\
  SD_iQ&=Q\Lambda A_i,\qquad SJ=Q\Lambda E .
 \end{split}
 \tag{K2}
\]
All row support bounds, the number of anchors and the bounds for \(D_i,J\) are independent of small \(\eta\).
* For high inputs supported on \(|p|>N\), uniformly for \(N\ge2\),
\[
 \|(D_iQ-Q A_i)u\|\le \frac{C}{N\log(2+N)}\|u\|.
 \tag{K3}
\]
The rows outside the principal ones introduced next separately satisfy \(\|Q_{\rm other}u\|\le C\|u\|/(N\log(2+N))\).

Complex matrices in this intermediate problem suffice. Restrict inputs to their real form, split every output coordinate into its real and imaginary parts, and use the usual real \(2\)-by-\(2\) representation of complex entries of \(S\). This preserves the identities as real Hilbert space identities, the support bounds up to a factor two and the estimates. Restrict \(J\) to the corresponding real form of the finite domain. No conjugation symmetry is needed of the intermediate rows.

## 2. Principal rows with slowly changing profiles

Write
\[
 b_p^0=((3+|p|)\log(3+|p|))^{-1}.
\]
Choose \(b_p\) comparable to \(b_p^0\), equal to one on a fixed large ball containing the finite set for \(E\) and its neighbors, equal to \(b_p^0\) beyond twice its radius. We use \(0<b_p\le1\). A discontinuity on the fixed transition annulus is harmless. We specify the large ball below.

For \(r>1\) put \(s(r)=\log_2(\log r)\). On \(k\le s\le k+1\), set \(\phi_k(s)=\cos(\pi(s-k)/2)\), \(\phi_{k+1}(s)=\sin(\pi(s-k)/2)\), all other coordinates zero. This is a Lipschitz unit vector. Set
\[
 w_j(p)=\sqrt{1-b_p^2}\,\phi_j(s(|p|))
\]
when \(b_p<1\), and set all profiles to zero otherwise. Extend by zero off \(\Omega\). Only a half-line of indices \(j\) occurs. Each support lies in \(R_j\le |p|\le R_j^4\), \(R_j=\exp(2^{j-1})\). We choose the fixed ball so large that all active \(R_j\) exceed all fixed lower bounds required below. At neighboring high frequencies \(p,q\),
\[
 \sum_j w_j(p)^2=1-b_p^2,\quad
 \|w(p)-w(q)\|_2\le C b_p,\quad
 0\le1-\langle w(p),w(q)\rangle\le C b_p b_q .
 \tag{K4}
\]
Indeed away from the fixed ball the derivative of \(s\) is \(1/(r\log r\log 2)\), and the last inequality follows from the squared difference and the norm deficits. On a fixed ball enlarge the constant.

For window \(j\) let \(M\) be the smallest power of two exceeding \(8R_j^4\). Use the centered frequency cube of side \(M\) and the unitary Fourier synthesis matrix \(F_0\) on the finite product of \(d\) cyclic groups of that order. A principal block is
\[
 Q_{\rm root}=F_0\,\operatorname{diag}(w_j),\qquad
 D_{i,\rm root}=\operatorname{diag}(f_i(\text{grid point})).
\]
The diagonal in the first expression includes restriction and zero padding. Consequently \(F_0^*D_{i,\rm root} F_0\) is precisely the cyclic two-shift matrix for \(f_i\). No shift wraps on a nonzero coefficient. The principal Gram is the diagonal \(1-b_p^2\). Its compressed multiplications have entries \((A_i)_{pq}\langle w(p),w(q)\rangle\). The error \(D_iQ-Q A_i\) on these rows is the sum over the two shifts of the corresponding profile differences, bounded on high tails as in (K3) by (K4).

## 3. Sparse elimination of the heat equations on the principal rows

We now impose the last three identities of (K2). Denote the row blocks on their two sides by
\[
 F=[Q,D_1Q,\ldots,D_mQ,J],\qquad
 G=Q\Lambda[I,A_1,\ldots,A_m,E].
 \tag{K5}
\]
The desired equation is \(SF=G\). We add boundedly branching trees below the principal blocks, and solve the remaining equations at leaves by a symmetric completion in Section 5. The size of a block is unbounded. The support of each matrix row will remain bounded.

Write the inverse discrete Fourier algorithm in the form
\[
 F_\ell=B_\ell F_{\ell+1},\qquad 0\le\ell<L,\qquad F_L=I ,
\]
where \(L\le C_d\log R_j\), and each unitary \(B_\ell\) has at most two entries per row and column. Here \(F_\ell\) denotes a Fourier factor, distinct from the unindexed data matrix \(F\). For clarity, splitting a cyclic transform into even and odd inputs gives a pair of half-size transforms followed by two-output sums and differences with unit phase factors and normalization \(1/\sqrt2\). Iteration and a permutation give these factors in one coordinate. Concatenate over \(d\) coordinates.

Every node \(v\) of depth \(\ell\) has the same block size and
\[
 Q_v=F_\ell H_v,
\]
where \(H_v\) has at most one nonzero per row and column, each entry connecting a raw cube slot \(k\) to one frequency of \(\Omega\). Initially \(H_v=\operatorname{diag}(w_j)\). At positive depths the vector of \(D_i\) values is constant on a node and is one of the signed coordinate vectors of \(\mathbb R^m\). All these nodes have \(J=0\). The only tree edges from a node to its children have blocks \(t_\ell B_\ell\), in the reverse direction their adjoints, with
\[
 t_\ell=\eta^{3/2} R_j^{-B(L-\ell)},\qquad 0\le\ell<L .
 \tag{K6}
\]
Here \(B\) is a sufficiently large fixed exponent.

Suppose all rows through depth \(\ell<L\) have been specified. Subtract from \(G_v\) the contribution of its parent to \(SF\), if present, and multiply by \(F_\ell^*\) on the left. In each of the first \(m+1\) blocks the result is a sum of a bounded number of matrices \(T\) having at most one entry per row and column. The last block, involving \(E\), is zero. To check this explicitly, \(G_v\) contributes \(H_v\Lambda\) or \(H_v\Lambda A_i\), the latter split into two shifts. The parent contributes \(t_{\ell-1}H_{\rm parent}\) and scalar multiples thereof, except when it is a principal block. Then its \(D_i\) term gives the cyclic two-shift matrix times \(t_0 H_{\rm parent}\). These claims use \(B_{\ell-1}^*F_{\ell-1}=F_\ell\). Rows with zero coefficient carry no frequency. Every nonzero entry at raw slot \(k\) has frequency within \(2\ell+2\) of \(k\), since each forward operation moves by one or copies a parent slot, with one extra shift at the first reversal. The slots involved start on the support of \(w_j\) or one step from it. For sufficiently large \(R_j\) no wrap occurs, and every frequency arising has norm between \(R_j/2\) and \(2R_j^4\), disjoint from the domain of \(E\).

For each term \(T\) in the zeroth block create two children with \(H_+=H_-=T/(2t_\ell)\), with \(D\)-values \(+e_1,-e_1\) in \(\mathbb R^m\). For a term in block \(i\ge1\), take \(H_\pm=\pm T/(2t_\ell)\) and values \(\pm e_i\). Each pair contributes exactly the requested term and zero to the other blocks. This proves \(SF=G\) on every nonleaf. Moreover, each pair contributes zero to every matrix \(Q^*D_iQ\), and its ordinary Gram is diagonal.

Here are uniform size estimates. The number of individual scalar rows below one window is bounded by a fixed power \(R_j^{C_0}\), from \(M^d\), bounded branching and the depth bound, independently of the exponent \(B\). For large \(R=R_j\) and \(0<\eta\le1/2\),
\[
 \max_{\ell<L}\frac{\eta^{R^2/4}}{t_\ell}
 \le \eta^{R^2/4-3/2} \exp(C_d B(\log R)^2)\le R^{-B}.
\]
Also \(t_{\ell-1}/t_\ell=R^{-B}\). The explicit term-by-term recurrence gives every entry of \(H_v\) below the root magnitude at most \(R^{-B}\) by induction. Choose \(B>C_0+30\) first and then increase the initial radius. At any one \(p\), the possible \(j\) are uniformly bounded by \(R_j/2\le |p|\le2R_j^4\). The entire tree Gram below the roots is therefore diagonal and at most \(b_p^2/8\). The leaf rows are individual coordinate rows or zero, since \(F_L=I\). The contribution to their equation from the parent is a scalar multiple of \(H_{\rm parent}\) in each relevant block, because \(B_{L-1}^*F_{L-1}=I\) and \(L\ge2\). This exact cancellation is important for the sparsity of the completion.


## 4. Completing the two Gram identities and reserving rows

The unfilled rows in the following construction are all treated as leaves with no parent. For every unordered adjacent high pair \(p,q\) and every \(i\) for which \((A_i)_{pq}\ne0\), put
\[
 r=(A_i)_{pq}(1-\langle w(p),w(q)\rangle).
\]
For \(r\ne0\) take the pair of rows
\[
 Q_\pm=\sqrt{|r|/(2C_1)}\,
          (e_p^*\pm (r/|r|)e_q^*),\qquad D_\pm=\pm C_1 e_i .
\]
Here \(D_\pm\) lists the real multiplier values on that row. Their ordinary Gram is diagonal and their weighted Gram for \(i\) fills exactly \(r,\bar r\) in the indicated two entries. All other weighted Grams vanish. By (K4), bounded nearest-neighbor incidence and comparability of \(b_p,b_q\), a fixed sufficiently large \(C_1\) makes the total diagonal cost at most \(b_p^2/8\).

Add a finite anchor block \(Q=E^*/4,\ J=4I,\ D_i=0\), costing at most \(b_p^2/16\) since \(b_p=1\) there. Add a second anchor block \(Q=0,\ J=I,\ D_i=0\), called the special reservoir. All other rows have \(J=0\). Then \(Q^*J=E\).

For each \(p\) add \(N_p\) equal groups of \(m+1\) reservoir rows. Take \(N_p\) a fixed polynomial upper bound in \(3+|p|\) with positive leading coefficient, rounded up, sufficiently large as specified below. Within a group the rows have
\[
 Q_a=\frac{b_p}{2\sqrt{(m+1)N_p}}\,e_p^*,
 \qquad D_a\in\{e_1,\ldots,e_m,-\textstyle\sum_{i=1}^m e_i\},
\]
using each vector once. They contribute zero weighted Gram and ordinary diagonal cost \(b_p^2/4\). Finally add a single row supported at each \(p\) with \(D=0\) and amplitude the positive square root of the remaining budget to make \(Q^*Q=I\). The preceding estimates leave a positive remainder. We have now obtained \(Q^*D_iQ=A_i\) and the required estimates on \(Q_{\rm other}\), since its exact Gram is \(\operatorname{diag}(b_p^2)\). Bounded \(D_i\), finite shift of \(A_i\) and the principal estimate give (K3).

## 5. Symmetric sparse completion at the leaves

This step both enforces self-adjointness and keeps the number of incident edges bounded. Let \(S^0\) consist of the tree edges already assigned, in both directions. It is bounded and Hermitian by bounded row support and the entry estimates. Put \(H'=G-S^0F\). This is zero at all nonleaves. The operator
\[
 F^*G=[I,A_1,\ldots,A_m,E]^*\Lambda[I,A_1,\ldots,A_m,E]
\]
is Hermitian by the completed Gram identities. Thus \(F^*H'\) is Hermitian as well. The formulas use bounded operators on counting Hilbert spaces.

Group the columns of \(F\) by frequency \(p\), with one slot for \(Q\) and \(m\) for \(D_iQ\), and one finite special group \(*\) for \(J\). Let \(\mathcal R\) denote the reservoir rows, including \(*\). At each reservoir group \(\alpha\) of type \(p\), \(F_\alpha\) is supported in its own column group and there is an invertible square matrix \(R_\alpha\) on that group. Indeed its rows are a common nonzero factor times the affinely independent vectors \((1,D_a)\). At \(*\) the matrix is the identity. At all ordinary groups \(\|R_\alpha^{-1}\|\le C\sqrt{N_p}/b_p\).

We give the support and size bookkeeping explicitly.

1. Each nonreservoir leaf \(a\) has \(F_a\) and \(H'_a\) together supported in boundedly many groups within a fixed distance of each other. A row involving \(*\) only involves a fixed finite set. For added rows this follows from the two-frequency formula and the nearest-neighbor matrices in \(G\). For tree leaves \(F_a\) involves at most one frequency. Its parent contribution involves at most one, from the same raw slot. Frequencies at consecutive nodes in a slot, when both are present, differ by at most two. A child is generated from a shift of its current node by at most one or by returning to its parent. In the first return from a principal block the additional shift costs at most one more. A zero intermediate entry cannot create a larger difference between two nonzero adjacent entries, since a term returned from a zero parent is zero. Thus the bound follows by induction. A leaf with zero \(F_a\) can still have a one-frequency \(H'_a\).
2. The total number of incident leaves at \(p\) is bounded by a fixed polynomial in \(3+|p|\), by the \(R_j^{C_0}\) bound and \(R_j/2\le|p|\le2R_j^4\), plus the added rows. Choose \(N_p=\lceil C_2(3+|p|)^K\rceil\) dominating this bound. The exponent \(K\) depends only on branching and the Fourier depth, not on \(B\). Ratios at boundedly separated frequencies are bounded in both directions.
3. Entries of \(H'\) in ordinary groups are bounded by \(C\eta^{3/2}(3+|p|)^{-A}\) for any preselected fixed exponent \(A\) by taking \(B\) large enough. For \(G\) this follows from \(\eta^{|q|^2}\) with \(q\in\Omega\) and \(|p-q|\) bounded. For the parent contribution it follows from \(t_{L-1}=\eta^{3/2}R_j^{-B}\). At fixed exceptional groups only \(C\eta^{3/2}\) is needed. All \(F\) entries here are bounded uniformly in \(\eta\). The choices are noncircular. Fix the branching bound, \(K\), and then \(A\) larger than, for example, \(10K+100\), increase \(B\) past \(4A+30+C_0\), and choose the fixed initial radius large enough. Constants in the estimates may depend on this radius.

First couple each nonreservoir leaf \(a\) to one distinct reservoir group \(\alpha\) of type \(p\) for each nonzero block \(H'_{a,p}\), using
\[
 X_{a,\alpha}=H'_{a,p}R_\alpha^{-1},\qquad
 X_{\alpha,a}=X_{a,\alpha}^*.
\]
Distinctness is within a given type and is possible by the count bound. The special group may be reused a fixed finite number of times. This Hermitian correction solves all nonreservoir equations. Put \(H''=H'-XF\). It is supported on \(\mathcal R\), and \(F^*H''\) is Hermitian. Each reservoir group now has requirements at boundedly many nearby types only. Indeed the newly subtracted rows are scalar combinations of \(F_a\) for the associated leaves.

It remains to couple the reservoir groups among themselves. Write \(T_{\alpha q}=R_\alpha^* H''_{\alpha,q}\) and seek blocks \(Y_{\alpha\beta}=Y_{\beta\alpha}^*\) with
\[
 \sum_{\beta\ {\rm of\ type}\ q}Y_{\alpha\beta}=T_{\alpha q}.
\]
Then the final correction on these groups is \(R_\alpha^{-*}Y_{\alpha\beta}R_\beta^{-1}\). For two distinct types \(p,q\), Hermiticity says exactly that the sum of the prescribed row totals \(T_{\alpha q}\) equals the sum of the prescribed column totals \(T_{\beta p}^*\). Choose a bipartite tree on the two finite lists with bounded degree. Alternate along a path through the shorter list and equally many members of the longer list, then distribute the excess as leaves as evenly as possible. The ratio bound ensures bounded degree. On this tree, assign each leaf's outstanding total to its unique edge, subtract from the other endpoint and continue. The equality of totals solves the last equation. Every block is bounded by the sum of the norms of the initial totals. For a single type take a path on its groups. Successively assign the outstanding total at the first remaining vertex to the forward edge and its adjoint to the reverse edge, and adjust the next vertex. The last total is Hermitian, since the sum of all totals was Hermitian. Put it on the last diagonal. The same norm bound holds.

The number of types interacting with one group is uniformly bounded. All group sizes are bounded, including \(*\). The corrections thus have bounded scalar row support. The only growth factors in the size estimates are three inverse matrices of size \(O((3+|p|)^{K/2+2})\) in norm, counting the first correction and both sides of the last correction, and a sum over \(O((3+|p|)^K)\) nearby reservoir groups. The chosen \(A\) absorbs them. All resulting entries are \(O(\eta^{3/2})\), and the bounded row and column counts give the same operator norm bound. Adding the two corrections to \(S^0\) proves all of (K2).

The construction has so far avoided a positivity condition. A sparse Hermitian matrix of small norm can carry the high action. We next realize it inside a positive stochastic matrix with the correct observed functions and with almost multiplicative action on the principal rows.


## 6. Bounded-degree clusters and a positive mean motion

Pass now to the real form of Section 1. Combine the finitely many anchor coordinates into a single vertex \(o\) carrying that many real channels. Each other vertex carries one real channel. On the resulting countable set \(X\) take the graph of nonzero off-diagonal blocks of \(S\) and add a path through an enumeration of \(X\) for connectivity. There is a uniform finite degree bound \(D_*\) independent of small \(\eta\). The actual support may depend on \(\eta\).

Use a small fixed \(0<\rho<1/10\) with \(7\rho\le\rho^{9/10}\). Choose \(r,\epsilon>0\) sufficiently small that \(D_*r+\epsilon\le\rho^2\). On \(X\) put probability \(p_x\) proportional to \(r^{\mathrm{dist}(x,o)}\). We can and do have \(p_o>1/2\), by the bounded-degree growth estimate. Weights at adjacent vertices have ratio in \([r,1/r]\).

A history \(h\) is a finite word in \(X\setminus\{o\}\), including the empty word. Give words masses \(v_h\) with
\[
 v_{hx}=\epsilon(p_x/p_o)v_h,\qquad \sum_h v_h=1.
\]
The normalization exists by the geometric sum. Use clusters \((h,x)\) with masses \(\pi(h,x)=v_h p_x\). Within each word use the edges of \(X\). Also join \((h,x)\) to \((hx,o)\) for \(x\ne o\). The latter edges are disjoint pairs, leaving only \((\varnothing,o)\) unpaired. Let \(E_0\) be conditional averaging on these pairs and the singleton. Call \((h,o)\) a head and put
\[
 d_h=\begin{cases}1&h=\varnothing,\\
 \epsilon/(1+\epsilon)&h\ne\varnothing,\end{cases}
 \qquad a_h=\sqrt{v_hp_o/d_h}.
\]
The conditional mass of the head of its pair is \(d_h\). In particular \(\sum_h a_h^2=1\). The graph has bounded degree although the history alphabet is countable.

Choose a distance-decreasing parent for each nonhead along a shortest path to its head and take the paired nonhead as parent of a nonempty head. These edges form a rooted tree. The sum of child mass ratios is at most \(D_*r+\epsilon\le\rho^2\). Define a reversible cluster motion \(D\) with parent move \(1-3\rho\), child moves determined by reversibility and all remaining graph edges \(x'\sim y'\) assigned
\[
 \frac{\rho}{D_*+2}\min\{1,\pi(y')/\pi(x')\}.
\]
Use the remainder to hold. There is holding at least \(\rho\), and every allowed edge probability is bounded below by a positive constant independent of \(\eta\). We have
\[
 \|D|_{\mathbf 1^\perp}\|\le7\rho .
\]
Indeed the parent pullback, set to zero at the root, has norm at most \(\rho\) by the child mass sum. The remaining off-tree part has norm at most \(\rho\) by reversibility and row sums. The diagonal off the root is bounded by \(3\rho\). Thus \(D\) is a nonnegative rank-one diagonal at the root plus a self-adjoint operator of norm at most \(6\rho\). This bounds the negative spectrum, and bounds the upper spectrum off the invariant constant by the two-dimensional variational argument using a vector vanishing at the root. The displayed weaker constant suffices.

Put
\[
 N=\left\lceil\frac{5\log\eta}{4\log\rho}\right\rceil,\qquad
 B_0=D^N,\qquad B_1=E_0 D^{N-2}E_0 .
\]
Take \(\eta\) small enough that \(N>2\). Both are reversible, self-adjoint and preserve constants. The norm of \(B_0\) off constants is at most \(\eta^{9/8}<\eta\), and the norm of \(B_1\) there is strictly below one. Entrywise \(E_0\le C D\), so \(B_1\le C^2 B_0\). On the diagonal and all elementary edges \(B_0\ge c\rho^N\ge c\rho\eta^{5/4}\), by holding on all but at most one step.

## 7. Conditional sites implementing real multipliers

Each cluster is replaced by a uniformly bounded finite probability space. Use real functions \(g=(g_1,\ldots,g_m)\) with centered symmetric law and covariance \(I_m\), and as many high labels \(z_l\) as there are channels at this vertex. Together \(1,g_i,z_l\) must be orthonormal in the conditional space. All labels will be uniformly bounded, independently of \(\eta\).

At a nonhead vertex carrying one coefficient with prescribed \(D\)-value \(v\in\mathbb R^m\), require
\[
 g_i z=v_i z,\qquad \mathbb E(g_i g_j z)=0.
\]
Assign a fixed small mass \(\delta>0\) to \(v\) and another \(\delta\) to \(-v\), counted as separate outcomes even at zero. On the designated first outcome let \(z\) be an independent symmetric sign divided by \(\sqrt\delta\), zero elsewhere. Complete the remaining \(g\)-law symmetrically to covariance \(I\) by splitting \(I-2\delta vv^\top\) into its positive spectral components. This is possible uniformly since the \(D_i\) are bounded. For example take the remaining total mass divided equally over opposite pairs on the eigenvectors with radii giving the required second moments. All orthogonality and product assertions follow.

At a head use the finite vector of channels at \(o\) and require
\[
 \mathbb E(g_i z_l z_k)=0,\qquad
 \mathbb E(g_i g_j z_l)=d_h^{-1/2}(Jc_{ij})_l.
 \tag{K7}
\]
Here \(Jc_{ij}\) is read on the anchor block only. For an explicit existence argument, take a finite symmetric random vector \(Y\) of covariance \(I\) such that the linear span of \(YY^\top\) over its outcomes is the entire space of real symmetric matrices. One can use independent entries taking \(0,\pm\sqrt2\) with probabilities \(1/2,1/4,1/4\). Set \(g=LY\) with probability \(L^{-2}\), and zero otherwise. The centered quadratic products of \(g\), indexed by \(i\le j\), have Gram matrix \(L^2\mathbb E[(Y_iY_j)(Y_kY_l)]-\delta_{ij}\delta_{kl}\) in entry notation. Its least eigenvalue tends to infinity by the spanning property. Linear combinations of the centered products therefore realize (K7)'s second equation with a Gram matrix of the resulting labels bounded above by \(I\), for a single sufficiently large finite \(L\). Complete that Gram to \(I\) using independent centered signs and a matrix square root. The labels are even under simultaneous reversal of \(g\), giving the first equation and orthogonality to the linear labels. The prescribed right sides are uniformly bounded, since \(d_h\) takes two fixed positive values and \(J\) is bounded with a fixed anchor count. This constructs the asserted uniform finite spaces. In particular \(\mathbb E(g_i g_j g_k)=0\) everywhere.

## 8. The stochastic transition and the forced defects

Use product of cluster and conditional masses, with the conditional law allowed to vary across clusters as above. Decompose the site Hilbert space orthogonally by the conditional labels. For the mean channel use \(B_0\). On each of the \(m\) low channels use \(\eta B_1\). On the high channels, use counting coordinates, meaning the coefficient in cluster \((h,x)\) is multiplied by \(\sqrt{\pi(h,x)}\). For each fixed word use a copy of \(S\) on these coordinates. Set the remaining operator equal to zero. Denote this real self-adjoint step by \(P\).

The operator is stochastic for small enough \(\eta\). It fixes \(1\). Divide a matrix entry by the conditional mass of the destination site. The mean contribution is \(B_0(x',y')\) on cluster pairs. The low corrections together have absolute value at most \(C\eta B_0(x',y')\). A high correction only connects the same cluster or adjacent vertices of \(X\) within one history. Its entries have the form
\[
 \sqrt{\pi(y')/\pi(x')}\,
        \sum_{l,k} z_l(x',\mathrm{site}) S_{x l,y k} z_k(y',\mathrm{site}).
\]
The square root is uniformly bounded and the labels and channel counts are bounded. Thus the high correction is \(O(\eta^{3/2})\) where \(B_0\ge c'\eta^{5/4}\). Both corrections together are strictly dominated by the mean for sufficiently small \(\eta\). Therefore \(P\) is entrywise nonnegative, with connected support and positive holding. Its row support is uniformly bounded since \(N\) is finite and the elementary degree and conditional sizes are bounded. On the orthogonal complement of the global constant and the \(m\) global functions \(g_i\), its norm is strictly below \(\eta\), by the bounds for \(B_0,B_1,S\).

Define \(U1=1,\ Uf_i=g_i\). On \(H\) use high counting coordinates \(a_h Q\) for each word. This gives an isometry. It intertwines \(P\) with the heat step \(K\) having multipliers \(\eta^{|p|^2}\) by (K2). We claim
\[
 P M_{g_i}U=UKM_{f_i}.
 \tag{K8}
\]
On \(1\) the equality holds directly. On \(f_j\) the mean of \(g_i g_j\) is \(\delta_{ij}\) and its low coefficients vanish. Its high counting coefficients are at the heads only and equal
\[
 \sqrt{v_hp_o}\,d_h^{-1/2} Jc_{ij}=a_h Jc_{ij}.
\]
Their image under \(S\) is \(a_h Q\Lambda b_{ij}\), as required.

On a real high input \(u\), the conditional mean of \(g_i Uu\) vanishes. Its high coefficient in counting coordinates is \(a_h D_i Q u\), including at the heads where it is zero by (K7). The high equation follows by (K2). Its coefficient on \(g_j\), in probability coordinates, is supported on heads. There it equals
\[
 \frac{a_h}{\sqrt{v_hp_o}}\ d_h^{-1/2}
       \langle Jc_{ij},Q u\rangle
       =d_h^{-1}\langle b_{ij},u\rangle .
\]
The first averaging \(E_0\) in \(B_1\) turns this into the constant \(\langle b_{ij},u\rangle\) on every pair, and the remaining factors preserve it. This is precisely the low coefficient needed after multiplication by \(f_i\). This proves (K8).

The actual step in the theorem is \(P^2\), with continuum step \(K^2\). It is positive semidefinite and stochastic. Because the discarded spectrum of \(P\) has norm strictly below \(\eta\), the entire cutoff through \(\eta^2\) consists of \(1\) and the \(g_i\). The positively propagated multiplier identity for the square follows from (K8) and the intertwining. Applying it from right to left gives every word at strictly positive integer gaps. Every continuum character is reached by multiplying first phases and propagating, so the reached space is total. H1 identifies \(U\) with the forced isometry once the retained modes are identified.

Finally, for a high input supported on \(|p|>N'\) beyond the fixed anchor frequencies and their neighbors, the anchor components of \(Qu\) vanish. All nonhead high labels satisfy the *pointwise* identity \(g_i z=v_i z\). There is no conditional remainder on these inputs. Neither does \(f_i u\) have a low component. Consequently
\[
 \|(M_{g_i}U-UM_{f_i})u\|=\|(D_iQ-QA_i)u\|
                \le \frac{C}{N'\log(2+N')}\|u\|
\]
by (K3) and \(\sum_h a_h^2=1\). The real dimension of the discarded Fourier ball is \(O((N')^d)\). Approximation by restricting the input to this ball proves (K1), since all sufficiently large integer radii may be used. Finite linear combinations of the probes preserve the same tail estimate. Summing \(n^{q/d-1}s_n^q\) gives convergence for \(q>1\). This proves Theorem K. \(\square\)

The estimate concerns one graph at a fixed positive spacing. Arbitrarily large blocks occur in the design of its coefficients. Within the graph the edges between such blocks use only the sparse factors, bounded branching and bounded-degree reservoir couplings. In particular a large Fourier matrix is never used as a one-step transition. The construction does not use a tensor product of one-dimensional errors with identity operators, which would generally destroy compactness. The point-separating \(d\)-dimensional tuple is handled at once.


## 9. A spatial obstruction specific to compact leakage

The existence assertion changes sharply on imposing a polynomial ball bound. The following statement is independent of the construction above. In particular it does not assume small \(\eta\).

**Theorem K-local.** On a flat \(d\)-torus let the signed first characters in a lattice basis be observed, with an arbitrary positive heat step \(K\chi_p=e^{-Q_0(p)}\chi_p\) for a positive-definite quadratic form \(Q_0\). In any countable reversible positive-gap comparison, if all the first-character multiplication errors are compact then
\[
 \sup_x |B_{2dt}(x)|\ \ge\ (2t^2+1)^d \qquad(t=1,2,\ldots).
 \tag{K9}
\]
Here balls are for the actual one-step support. Thus a uniform upper growth exponent \(n\) must satisfy \(n\ge 2d\). On an \(a\)-separated Euclidean set with bounded jumps this excludes \(n<8\) for \(d=4\). This strengthens the bound for unrestricted leakage on the smaller subclass. It does not give a matching placement at \(2d\).

More quantitatively, fix \(t\) for which every ball in (K9) has strictly fewer than \((2t^2+1)^d\) sites, and put \(h=t^2,\ V=(2h+1)^d\). In *every* frequency cube \(C=p+[-h,h]^d\) we have
\[
 \sum_{q\in C}\sum_{s\in\{\pm e_1,\ldots,\pm e_d\}}
             \|L_{\chi_s}\chi_q\|^2\ \ge\ \frac{1}{18 V d h}.
 \tag{K10}
\]
In particular some error has strictly positive essential norm and the average squared errors over expanding frequency boxes have a positive lower bound for their sum over letters.

**Proof.** Write \(u_q=U\chi_q\), \(G_s=M_{U\chi_s}\). By H1 the step identities hold on the entire Fourier basis. For \(s\) normalize the transported character to unit modulus, with value 1 at zeros, obtaining diagonal unitary \(Z_s\). The pointwise polar normalization argument of [TD](../reconstruction_20261226/dimension_bands_stability.md) gives the vector inequality
\[
 \|Z_su_q-u_{q+s}\|
       \le 2\|L_{\chi_s}\chi_q\|+\|L_{\chi_{-s}}\chi_{q+s}\|.
 \tag{K11}
\]
Indeed \((|G_s|+I)(|G_s|-I)u_q
 =G_s^*(G_su_q-u_{q+s})+(G_s^*u_{q+s}-u_q)\), and both divided operator coefficients are contractions. Here \(Z_{-s}=Z_s^*\). For each \(v\) with \(\|v\|_\infty\le h\), telescope along a monotone path inside \(C\) from \(p\) to \(p+v\). Its length is at most \(dh\). With \(A\) denoting the left side of (K10), Cauchy–Schwarz and (K11) give
\[
 \|Z^v u_p-u_{p+v}\|^2\le 5dh A.
\]
Indeed the directed edge errors used along such a path and its reverse are distinct. The weaker constant 18 in (K10) leaves slack. If (K10) failed, summing over the \(V\) offsets would give a result strictly below one. At a site where even one \(u_{p+v}\) vanished the corresponding squared difference would equal \(|u_p|^2\). Since \(\|u_p\|=1\), some site \(x\) must have every frequency of \(C\) nonzero in its row.

For clarity, the row argument needs only the zero-endpoint portion of [C6](../reconstruction_20261226/dimension_count_flat.md). Write \(h_x\) for the evaluation row of \(U\) on continuum \(L^2\). The adjoint of the propagated multiplication identity gives \(M_{\chi_s}K h_x\) in the span of the neighbor rows, also for \(s=0\). Iterating gives the same inclusion in the \(2dt\)-ball for every product of \(2dt\) such factors. The words returning to frequency displacement zero act on \(\chi_q\), up to nonzero scalars independent of \(q\), by
\[
 e^{-2dt Q_0(q)} e^{-2D_0(q,S)},
\]
where \(D_0\) polarizes \(Q_0\), and \(S\) is the sum of the displacements before each letter. Every integral \(S\) with \(\|S\|_\infty\le t^2\) occurs. Allocate \(2t\) consecutive positions per coordinate and put opposite signs or two zeros at matched positions from the two ends. The signed sums of \(1,3,\ldots,2t-1\) fill the interval \([-t^2,t^2]\) by induction, allowing coefficient zero at each pair. Each block has zero net displacement.

Testing these words on the nonzero Fourier coefficients of \(h_x\) at \(q=p+v\) gives, after nonzero row and column scalings and replacing \(S\) by \(-w\), the square matrix \(\exp(2D_0(v,w))\) on the offset cube. This matrix is strictly positive definite. Expanding the exponential into symmetric tensor powers shows that a null vector annihilates every polynomial on the distinct offsets, hence vanishes by interpolation. Thus the ball contains at least \(V\) sites, a contradiction. This proves (K10).

If all defects were compact, the left side of (K10) would go to zero in translates of a fixed cube escaping to infinity, since the characters form an orthonormal basis. Equivalently, at least one defect has essential norm at least \((36d^2hV^2)^{-1/2}\) when the ball test fails, by taking translates and a subsequence of a fixed letter and offset. Tiling large boxes by disjoint translates of \(C\) proves the average lower bound. The Euclidean consequence follows from \(|B_k(x)|\le(1+2kL/a)^n\) for jump length at most \(L\). \(\square\)

Thus the graph dimension problem with compact defects differs from the unrestricted positive-gap problem, even though the retained functions and all the tensors being matched are the same. The obstruction uses the weighted row amplitudes, beyond the statement that each frequency must occur somewhere.


## 10. All flat finite quotients and complete finite bands at long positive steps

**Theorem K-flat.** Let \(Y\) be a flat \(d\)-torus or a smooth quotient of one by a finite group of isometries, with the quotient metric. Fix any complete Laplace cutoff \(s>0\) containing nonconstants. For every sufficiently large fixed positive heat time, a connected bounded-degree countable graph with a reversible positive semidefinite stochastic transition matches the complete cutoff and every stationary positive-gap word. Its forced defects satisfy (K1) for every probe in the band. If the retained evaluation has differential rank \(d\) at some point, the joint Lorentz exclusion at \(q=1\) is sharp even among bounded-degree comparisons. This includes every closed connected flat manifold by the finite torus cover used in [TF](../reconstruction_20261226/dimension_bands_flat.md).

**Proof.** Lift the continuum functions isometrically into invariant functions on the covering torus with Haar probability. The torus frequency energies are \(a(p)\), a positive-definite quadratic form. Take an orthonormal basis \(1,f_1,\ldots,f_m\) of the invariant cutoff consisting of real eigenfunctions of energies \(0,\lambda_1,\ldots,\lambda_m\). Each has finite Fourier support. Use the high space of **all** torus frequencies with \(a(p)>s\), restricting the final comparison to invariant high inputs. Products of invariant functions stay invariant, so
\[
 f_i f_j=\delta_{ij}+\sum_{k=1}^m C_{ijk}f_k+b_{ij},\qquad
 C_{ijk}=\int f_if_jf_k,\qquad b_{ij}\in H.
\]
Again \(b_{ij}=E c_{ij}\) for a finite frequency inclusion. The target heat time will be \(-2\log\eta\) with \(\eta\) sufficiently small. Write \(\sigma=\min_{a(p)>s}a(p)>s\), and choose constants \(s<l<h<\sigma\).

**High solver.** Use \(\Lambda_{pp}=\eta^{a(p)}\), \(A_i=\Pi_H M_{f_i}|_H\) and replace the power \(3/2\) in (K6) and the bound on \(S\) by \(h\). Sections 2–5 apply with the following replacements. Each \(A_i\) is a bounded sum of finitely many weighted shifts of fixed maximum length \(J_0\), with zero diagonal because \(f_i\) is centered. Use the same \(f_i\) on the principal grids, taking the initial radius sufficiently large that all shifts are unaliased on the supports. The profile estimates (K4) hold for distances at most \(J_0\) by the same derivative estimate. Split the parent and forward products into their finitely many shifts. Raw frequency drift at depth \(\ell\) is at most \((2\ell+2)J_0\), and the bound at consecutive nonempty slots is \(2J_0\). The estimate for the heat term divided by \(t_\ell\) now uses \(\eta^{c R_j^2-h}\) for a fixed \(c>0\). The correction for every nonzero entry of each \(A_i\) uses the same two-row formula of Section 4. The column groups of the reservoir are still at bounded distances and bounded incidence. The decay estimates use \(a(p)\ge\sigma>h\) on the high set. This proves (K2)–(K3) with the new exponent, on the full torus high space.

**Conditional labels with prescribed third moments.** We use an elementary finite-dimensional fact. A centered random vector can have any prescribed positive-definite covariance and any prescribed symmetric third tensor, on a finite space. The supports and number of outcomes can be uniformly bounded if the covariance is uniformly bounded and bounded below and the tensor stays bounded in fixed dimension. To see this, choose finitely many fixed vectors \(v_j\) whose cubes span the symmetric third tensors, by polarization. Write the target as \(\sum_j c_j v_j^{\otimes3}\) using a fixed linear right inverse. Use independent scalar variables of a common small variance \(u>0\) on these directions, so that the sum of their covariances is strictly below the target covariance. For the \(j\)-th variable choose the two roots of \(x^2-(c_j/u)x-u=0\), with the unique probabilities giving zero mean. The second and third moments are \(u,c_j\) by the equation. Complete the remaining positive covariance by a linear transformation of independent symmetric signs. Independence and centering make the third tensors add. This proves the fact, including uniform bounds.

At the heads apply the fact to the joint vector \((g,z)\) with covariance the identity. Specify the \(ggg\) entries to be \(C_{ijk}\), the \(ggz\) entries by (K7), and the \(gzz\) and \(zzz\) entries to be zero, respecting symmetry. At a nonhead retain the two small atoms \(\pm v\) and the sign on the first from Section 7. Use the fact on the remaining centered \(g\)-law with covariance \((I-2\delta vv^\top)/(1-2\delta)\) and tensor \(C/(1-2\delta)\). Thus \(g_i z=v_i z\) still holds exactly there. All conditional \(g\)-laws have the same required first three moments. Their full distributions need not agree.

**Motion and cutoff.** Use Section 6 with a number \(\alpha<1\) satisfying \(\alpha l>s\), with \(7\rho\le\rho^\alpha\) and \(N=\lceil l\log\eta/\log\rho\rceil\). The mean off-constant norm is at most \(\eta^{\alpha l}\). Its allowed elementary entries are at least \(c\rho\eta^l\), dominating the high corrections \(O(\eta^h)\). Use \(\eta^{\lambda_i}B_1\) on coefficient \(i\). The low correction relative to the mean is \(O(\eta^{\min_i\lambda_i})\), and each low coefficient orthogonal to its designated constant has norm at most \(\eta^{\lambda_i}(7\rho)^{-2}\eta^{\alpha l}<\eta^s\) for small \(\eta\). Hence the complete cutoff after squaring is exactly the prescribed one. The term \(\sum_k C_{ijk} f_k\) adds precisely the constant low channel coefficients \(C_{ijk}\) in the multiplication calculation of Section 8. For invariant high inputs all omitted low terms vanish by invariance. The proof of (K8) therefore holds on the entire quotient space, and (K1) follows by the same high tail estimate. Restricting \(U\) to the reached space when it is smaller preserves the singular-value upper bound. The rank obstruction follows from H3 or its reached-space version in [the endpoint chapter](../reconstruction_20261226/audit_compact_endpoint.md). \(\square\)

This extension permits finite bands rich enough to recover the quotient geometry, subject to the separate smooth-side identification conditions. It makes no small-time assertion. The earlier arbitrary-time bounded-degree result TF does not include compact leakage.

## 11. An intrinsic rank test using only bounded-degree models

Consider data at an arbitrary positive original time. For each fixed positive integer \(k\), retain the same functions and inner product, take the \(k\)-th power of the restricted step, and keep all words whose gaps are multiples of \(k\), indexing them by the divided gaps. Call these data \(\mathcal D_k\). The construction only reads existing tensors.

**Corollary.** Suppose the data come from a complete finite band on a closed flat manifold of dimension \(d\) with evaluation of rank \(d\) somewhere. Then
\[
 d=\inf\{p\ge1:\ \text{some }\mathcal D_k\text{ has a bounded-degree reversible}
      \text{ realization with all }L_f\in S_p\}.
\]
For \(d>1\) the infimum is attained. At first index \(d\) the Lorentz version of feasibility holds for every \(q>1\) simultaneously, and fails for \(q=1\). One may demand the complete cutoff and positivity of the step as an operator. For \(d=1\) the Schatten infimum is unattained. The test only requires one finite integer \(k\) in the upper bound.

**Proof.** Every individual \(\mathcal D_k\) still has the original manifold, the same evaluation rank and an injective smooth heat operator at time \(k\) times the given one. Hence the reached-space Lorentz obstruction holds separately for each \(k\). For the upper bound choose a single \(k\) placing this time in the range of K-flat. Estimate (K1) implies all the asserted inclusions. \(\square\)

The test identifies a property of the original data by looking at their specified subfamilies. Feasibility for that \(k\) does not furnish a stochastic \(k\)-th root matching the intermediate waits.

## 12. Verification and scope

[The finite algebra check](kernel_checks.py) uses a four-slot Fourier factorization with guard slots, two real multipliers with complex shift coefficients, a separate anchor, two generations of the solver and finite reservoir groups. It checks the ordinary and weighted Gram equations, the interior row equations, self-adjointness after the reservoir correction, and the complete equation \(SF=G\). In one run the tree had 844 rows and the full system had 6867 rows. The respective maximum residuals were below \(4.3\cdot10^{-14}\), \(7.2\cdot10^{-20}\), \(1.8\cdot10^{-20}\), and \(9.7\cdot10^{-19}\). This tests the finite matrix mechanisms only. It does not truncate the stochastic process to assert an infinite theorem. Positivity, infinite summability, propagation, complete-band identification and the Lorentz statement rely on the written estimates.
