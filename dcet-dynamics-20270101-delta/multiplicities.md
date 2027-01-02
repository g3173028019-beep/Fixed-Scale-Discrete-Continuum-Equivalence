# Cyclic cuts give a linear rank bound at arbitrary multiplicity

For mixed-time exact placement one can use an entire short operator space as the alphabet at each cut. Taking a trace around the continuum product, with one finite preparation at the ends, moves the two tensor factors into opposite parity classes. A Hilbert–Schmidt norm on operator space then gives a bound with **exactly linear** dependence on starting rank, replacing the power \(3/2\) in (RS2) and (F3) at the same jump radius. A second consequence detects the local growth of short words even when no bounded-rank resolution is known.

## 1. A cyclic estimate

Use the mixed-time setup of [realization](realization.md) and the spaces \(\mathcal W_m\) of [realization2](realization2.md). Thus \(\mathcal W_m\) is the real algebraic span of lists
\[
             P_{e_m} M_{i_m}\cdots M_{i_1}P_{e_0}
\]
and shorter ones, with all spectral projections allowed. Each element has finite rank, and restrictions on the heat times are imposed on the actual measured words. Assume a common separated placement of finite jump cap, bounded marks, stationary word equality and the concentration condition \(\log N_\pi(e^{-u})=o(u)\). Write \(V(l)\) for the maximum size of a ball of \(l\) jumps in the undirected union of supports.

For a finite-dimensional real adjoint-closed subspace \(R\subset\mathcal W_m\) choose a Hilbert–Schmidt orthonormal basis \(B_i\), \(1\le i\le p\), and define
\[
  \Phi_R(X)=\sum_i B_i X B_i^*,\qquad
  \lambda_R=\|\Phi_R\|_{\mathrm{HS}\to\mathrm{HS}},\qquad
  L(m)=\sup_{R\subset\mathcal W_m}\lambda_R,                       \tag{M1}
\]
where the supremum uses just these finite adjoint-closed spaces. The map is basis independent. On real tensors it is \(\sum_i B_i\otimes B_i\), self-adjoint since \(R=R^*\).

**Theorem M.** Under the preceding assumptions,
\[
                         L(m)\le V(m+1).                         \tag{M2}
\]

**Proof.** First, each spectral projection is approximable in **Hilbert–Schmidt norm** by real signed sums of measured heat steps. The analytic-continuation proof for operator norm works in this norm too. On every smaller right half-plane the diagonal series for \(K_z\) converges locally uniformly in Hilbert–Schmidt norm since \(\sum_e \operatorname{rank}(P_e)e^{-2te}<\infty\) for \(t>0\). Annihilators of the measured steps annihilate every positive step. Extract the projections by successive rescaled limits at infinity, with norm convergence by the same summability. Products with bounded marks preserve the approximation by telescoping and the ideal inequality. Thus each \(B_i\) can be approximated by a fixed finite signed list \(C_i\) of at most \(m+1\) steps per summand, beginning and ending with positive heat. Choose the \(B_i\) each symmetric or skew-symmetric by diagonalizing the adjoint involution on \(R\), and symmetrize the approximations accordingly. The synthesis \((a_i)\mapsto\sum_i a_i C_i\) into Hilbert–Schmidt space has norm at most \(1+\epsilon\). The self-adjoint operator \(T=\sum_i C_i\otimes C_i\) differs from \(\sum_i B_i\otimes B_i\) in norm by at most \(\epsilon\) for sufficiently accurate approximations.

Choose a finite-dimensional \(F\) containing all ranges and initial spaces of the \(B_i\). By cyclicity approximate an orthonormal basis of \(F\) by finite real signed measured lists applied to \(1\), with positive steps at each end. This follows by strong convergence to the identity of short heat times, by the signed span argument above at each fixed time, and by multiplication of finitely many bounded operators. Orthonormalize these vectors within their finite span. Let \(P\) be projection onto the resulting space. For arbitrarily accurate choices there is a unit \(z\in\operatorname{ran}(P\otimes P)\) with \(|\langle z,Tz\rangle|\ge\lambda_R-2\epsilon\), by projecting a norm-attaining eigenvector of the original finite-rank tensor.

For \(k\ge1\) form the \(p^k\)-square scalar matrix
\[
 H_k(\mathbf i,\mathbf j)
    =\operatorname{tr}\big(P C_{i_1}C_{j_1}\cdots C_{i_k}C_{j_k}\big).
\]
The projection costs one sum over a fixed orthonormal family of endpoint preparations, independent of \(k\). Its place in the trace is fixed. The matrix satisfies
\[
   \|H_k\|\le(1+\epsilon)^{2k},\qquad
   \|H_k\|_{\rm F}^2
   =\operatorname{tr}\big((P\otimes P)T^{2k}\big)
   \ge(\lambda_R-2\epsilon)^{2k}                                \tag{M3}
\]
for \(2\epsilon<\lambda_R\). For the first bound identify each Hilbert–Schmidt operator with its two-index tensor. The \(k\) odd tensors and the \(k\) even tensors are paired by a permutation of their \(2k\) legs, with \(P\) acting on one of those legs. Both synthesis maps have norm at most \((1+\epsilon)^k\) and the middle map has norm at most one. Equivalently, expand a matrix trace in cyclic indices \(a_1,b_1,\ldots,a_k,b_k\): the odd factors have entries \(C_{i_l}(a_l,b_l)\), the even factors \(C_{j_l}(b_l,a_{l+1})\), with the final link contracted through \(P\). Finite-coordinate compression and Hilbert–Schmidt convergence justify this also in infinite dimension. The equality in (M3) follows by squaring each real trace and summing the indices independently. The final bound follows from positivity of \(T^{2k}\) and scalar Jensen on \(z\).

Evaluate these lists on the stationary realization. The two endpoint preparations include the reverse of the left list, interpreted as the formally reversed measurements, never as a hidden adjoint. Every seam has positive steps. Cut between each pair of consecutive \(C\)'s, giving \(2k-1\) cuts. For fixed sites and endpoint label the contribution factors into a row and column. Between consecutive cuts there are at most \(m+1\) jumps. Keeping the first cut in \(F_k\), with \(\pi(F_k^c)\le e^{-Ak}\), gives an approximant \(H'_k\) of rank at most
\[
                 \operatorname{rank}(P)|F_k| V(m+1)^{2k-2}.
\]
Its Frobenius error is at most \(C_\epsilon^k e^{-Ak}\) by bounded list coefficients and mark norms, stationarity at the first cut and the matrix size. All choices other than \(k\) and \(F_k\) have already been fixed. Take \(A\) large and \(|F_k|=\exp(o(k))\). Since \(\|H'_k\|_{\rm F}\le\sqrt{\operatorname{rank}H'_k}\|H'_k\|\), (M3) gives \(\lambda_R-2\epsilon\le V(m+1)(1+\epsilon)^2\) after taking \(2k\)-th roots. Let \(\epsilon\downarrow0\). \(\square\)

## 2. The linear rank law

**Corollary.** For any subspace \(\mathcal A\subset\mathcal W_m\) whose members vanish on the orthogonal complement of a fixed space \(E\) of dimension \(r\),
\[
                   \dim\mathcal A\le r\,V(2m+2).                 \tag{M4}
\]
In particular
\[
   \dim\mathcal A_e(m)\le \operatorname{rank}(P_e)\,V(2m+2),
   \qquad
   \dim(\mathcal W_m A)\le\operatorname{rank}(A)\,V(2m+2h+2)
          \quad(A\in\mathcal W_h).                               \tag{M5}
\]
There is no requirement that \(E\) itself admit a short preparation, or even be a spectral space.

**Proof.** Take \(D\) Hilbert–Schmidt orthonormal maps \(A_i\in\mathcal A\). Let \(R=\operatorname{span}\{A_i A_j^*\}\subset\mathcal W_{2m}\). Its adjoint closure is automatic. Let \(Q\) denote the orthogonal projection of \(H\otimes E\) onto the span of the vectorized \(A_i\). For a Hilbert–Schmidt orthonormal basis \(B_\alpha\) of \(R\), Parseval gives
\[
\begin{aligned}
 D^2/r
 &\le\operatorname{tr}\left[\left(\sum_i A_i^*A_i\right)^2\right]
   =\sum_{ij}\|A_i A_j^*\|_{\rm HS}^2\\
 &=\sum_{ij\alpha}|\langle A_i,B_\alpha A_j\rangle_{\rm HS}|^2
   =\langle Q,(\Phi_R\otimes\mathrm{id})(Q)\rangle_{\rm HS}\\
 &\le \lambda_R\,D .
\end{aligned}                                                     \tag{M6}
\]
The first inequality uses trace \(D\) on a space of dimension \(r\). In the last step, the amplification acts separately on each \(E\)-matrix block, so its Hilbert–Schmidt norm as a map is still \(\lambda_R\). Also \(\|Q\|_{\rm HS}^2=D\). Apply (M2) and take arbitrary finite \(D\). For the second bound in (M5), use the common input \(\operatorname{ran} A^*\) and \(\mathcal W_m A\subset\mathcal W_{m+h}\). \(\square\)

In fact (M2) directly gives \(V(2m+1)\) in (M4), and similarly one less jump in each bound of (M5). The displayed weaker version facilitates comparison with (RS2) and (F3). In (M6), the algebraic inequality alone is sharp: all maps between spaces of dimensions \(r,p\) have \(D=rp\), with \(R\) the full output matrix space and \(\lambda_R=p\).

## 3. A second linear law independent of starting multiplicity

Even the improved rank factor may be large for an irrelevant reason. An isometry copied on an arbitrarily large common input has high rank, yet its return operator conveys only a scalar. For any nonzero finite-dimensional \(\mathcal A\subset\mathcal W_m\), set
\[
       S=\operatorname{span}\{A^*B:A,B\in\mathcal A\},
       \qquad t=\dim S,\qquad D=\dim\mathcal A.
\]
Then
\[
                       D\le t\,V(2m+2).                          \tag{M7}
\]
For instance, \(\mathcal A=\{A\otimes I_s:A:\mathbb R^r\to\mathbb R^p\}\) has \(D=rp\), input rank \(rs\), and \(t=r^2\) independently of \(s\). For a family of isometries with the same input and mutually orthogonal images, \(t=1\). The bound uses only the linear space of returns, even if those returns generate a large noncommutative algebra.

**Proof.** On a common finite-dimensional input space supporting \(S\), select \(t\) matrix entries
\[
             f_l(T)=\langle x_l,T y_l\rangle,\qquad
             \|x_l\|=\|y_l\|=1
\]
maximizing the absolute determinant of their evaluations on a fixed basis of \(S\). Compactness gives a maximum, positive because the entries separate \(S\). Write \(C_l\in S\) for the dual basis, so \(T=\sum_l f_l(T)C_l\). Replacing entry \(l\) by an arbitrary unit matrix entry multiplies the determinant by that entry on \(C_l\). Hence \(\|C_l\|\le1\).

Let \(\tau\) be the average of the \(2t\) unit vector states from \(x_l,y_l\). Then \(\tau(A^*A)>0\) for \(0\ne A\in\mathcal A\), since otherwise \(A\) kills all these vectors and every selected entry of \(A^*A\) vanishes. Choose \(A_1,\ldots,A_D\) orthonormal for \(\tau(A^* B)\). Define \(X_l e_i=A_i x_l,\ Y_l e_i=A_i y_l\). Thus
\[
       \sum_l (X_l^*X_l+Y_l^*Y_l)=2t I_D .
\]
By reconstruction and adjoint symmetry,
\[
 [A_i^* A_j]_{ij}=\tfrac12\sum_l
       \big(X_l^*Y_l\otimes C_l+Y_l^*X_l\otimes C_l^*\big).
\]
This is a compression of a direct sum of contractions by the column stacking all \(X_l,Y_l\) tensored with the input identity, divided by two: the middle blocks are \(\begin{pmatrix}0&C_l\\ C_l^*&0\end{pmatrix}\). It has norm at most \(t\). The block matrix with \(i,j\) interchanged satisfies the same estimate by exchanging \(X_l,Y_l\), using real scalars.

Now \(\tau(\sum_i A_i^*A_i)=D\). The alternating trace proof of [§2](realization.md) with a maximizing unit vector therefore has trace at least \((D-\epsilon)^k\) and norm at most \((t+\epsilon)^k\) after fixed signed approximation. The same cut count proves (M7). \(\square\)

## 4. Scope

Combining the two laws, the quantity in (F1) may use the smaller denominator \(\operatorname{rank} A\), and the [frame criterion](realization2.md) remains valid with this strengthened profile. Its sufficiency follows directly since the old profile is smaller. In particular the strengthened exponent also lies between the minimum placement dimension and that dimension divided by an absolute constant under the frame hypothesis. At arbitrary multiplicity (M2), (M4) and (M7) are necessary conditions. They do not by themselves construct a local frame.

The [unconcentrated consequences](realization2.md) also apply to strict violations of (M2) and (M7). For (M7) the trace and norm argument there is unchanged. For (M2), if \(\lambda_R>V(m+1)\), choose \(\epsilon\) in (M3) so \((\lambda_R-2\epsilon)/(1+\epsilon)^2>V(m+1)\). For sufficiently small \(\delta>0\), the squared Frobenius contribution of singular values at most \(\delta^{2k}\) is at most \(p^k\delta^{4k}\). Thus at least
\[
         \tfrac12\big((\lambda_R-2\epsilon)/(1+\epsilon)^2\big)^{2k}
\]
singular values exceed \(\delta^{2k}\). The \(2k-1\) cuts cost a fixed endpoint factor times \(V(m+1)^{2k-2}\), with only polynomial extra factors when prefixed by \(O(k)\) blanks. This is precisely the surplus needed for the reversible-control and finite-set escape arguments. All endpoints are positively padded. No unrestricted heavy-tail exclusion is inferred.
