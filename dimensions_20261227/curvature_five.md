# A bounded-degree realization through five insertions on every smooth target

27 December 2026. The heat step is sufficiently long for the fixed metric and band. It is fixed throughout each realization. A sparse tridiagonal matrix with orthogonal changes of coordinates between successive blocks permits a dense prescribed multiplier **compression** at the last block. The multiplication defect on the high space need not be killed, so this result stops at five.

## 1. Statement

**Theorem CV.** Fix a closed connected smooth manifold \(Y\) with probability volume and a nonconstant complete real Laplace band \(V\) through \(\Lambda\). For every sufficiently large \(\tau\) there exists one countably infinite bounded-degree graph with positive stationary probability masses and a reversible positive semidefinite stochastic transition \(P\) of finite propagation. It matches the unit, inner product and entire spectral cutoff at \(e^{-\tau\Lambda}\), and all stationary multilinear words on \(V\) through **five** insertions at arbitrary strictly positive integer waits. Every positive transition probability has a common positive lower bound for this fixed realization. Edge lengths may all be any chosen \(a>0\).

Write \(V=\operatorname{span}\{1,f_1,\ldots,f_m\}\) in a real orthonormal eigenbasis, \(K=e^{-\tau L}\) with \(L=\Delta_g\), and let \(H=V^\perp\) with orthonormal eigenvectors \(\phi_i\), energies \(\lambda_i>\Lambda\) and heat multipliers \(b_i=e^{-\tau\lambda_i}\). Define
\[
   T=K|_H,\quad \mathsf A_p=\Pi_H M_{f_p}|_H,\quad h_{pq}=\Pi_H(f_p f_q),
   \qquad \lambda_*=\min_i\lambda_i .
\]
Choose \(\Lambda<\gamma_0<\gamma_1<\lambda_*\), and set \(\eta=e^{-\gamma_1\tau}\).

## 2. A finite matrix device

Let \(n\) energies be specified. For a symmetric real matrix \(A\) on those indices we construct an isometry \(Q_0\) to rows at \(l+1\) levels of size \(n\), a diagonal matrix \(D\), and a positive semidefinite real symmetric \(S_0\) satisfying
\[
 S_0 Q_0=Q_0\operatorname{diag}(b_i),\qquad
 Q_0^*D Q_0=A,\qquad
 \|S_0\|\le6\eta,\quad \|D\|\le2\|A\| .                          \tag{1}
\]
Every row of \(S_0\) has at most five entries, \(l=(n+1)^2\), and the required smallness condition is
\[
                 \max_i b_i/\eta\le 1/(8l^2).
\]

Use first the scalar tridiagonal form on \(0,\ldots,l\)
\[
            \sum_{k=1}^{l-1}(x_k-x_{k-1})^2
                        +(x_{l-1}-x_l/\sqrt l)^2+d x_0^2 .
\]
For any \(0<\theta\le1/(8l^2)\), choose \(d\ge0\) to give this matrix an eigenvector with eigenvalue \(\theta\) and normalized last entry at least \(1/\sqrt2\). Set \(x_l=\sqrt l\), \(x_{l-1}=1-l\theta\). For \(k=l-1,\ldots,1\) use \(x_{k-1}=(2-\theta)x_k-x_{k+1}\), using the effective value 1 in place of \(x_l\) in this recurrence only. These are the last and interior eigenvector equations. While proceeding backwards each decrement is the preceding decrement plus \(\theta x_k\). Thus each decrement is at most \(2l\theta\), and inductively \(1-2l^2\theta\le x_k\le1\) for \(k<l\). The first equation gives \(d=\theta+(x_1-x_0)/x_0\), which lies in \([0,1]\). The form has norm at most 6 by the absolute row sums. Normalizing gives the claimed last entry.

Take one such path per energy at \(\theta_i=b_i/\eta\), multiply the matrices by \(\eta\), and embed the \(i\)-th basis vector by its normalized path eigenvector. Let \(F\) be the diagonal matrix of final entries. Choose an orthogonal \(O\) with
\[
                        O^{\mathsf T} D_l O=F^{-1}A F^{-1}
\]
for diagonal \(D_l\). Factor \(O=G_l\cdots G_1\) by ordinary elimination with plane rotations and signs, padding with identities. Each factor has at most two entries per row and column. Conjugate all path coordinates at level \(k\) by \(G_k\cdots G_1\), with level zero unchanged. The diagonal blocks remain diagonal since they are scalar except at level zero. Each off-diagonal block is a scalar times \(G_k\) or its transpose. The transformed embedding has final block \(OF\). Take \(D\) zero except for \(D_l\) there. This proves (1).

## 3. The simultaneous high compression

Partition the high eigenbasis by dyadic energy blocks \(2^j\le1+\lambda_i<2^{j+1}\). The number of indices through energy \(R\) grows at most polynomially by Weyl's estimate. On pairs of blocks whose indices differ by at least two, the entries of each \(\mathsf A_p\) decrease faster than every inverse power of the larger energy. Indeed
\[
 (\lambda_i-\lambda_k)^l(\mathsf A_p)_{ik}
                  =\langle\phi_i,\operatorname{ad}_L^l(M_{f_p})\phi_k\rangle .
\]
The commutator on the right is a smooth differential operator of order at most \(l\), by the scalar principal symbol of \(L\). Its norm on \(\phi_k\) is \(O_l((1+\lambda_k)^{l/2})\) by elliptic estimates. The energy difference is comparable to the larger shifted energy. In particular the far entries have uniformly bounded absolute row sums.

For each \(p\) decompose \(\mathsf A_p\) as the sum of the following symmetric finite matrices on specified index sets.

* Use each single diagonal block, and each interaction of two adjacent blocks as one matrix on their union with zero diagonal blocks. These norms are bounded by \(\|\mathsf A_p\|\), and each coordinate belongs to at most three such sets per probe.
* For the remaining entries use one symmetric off-diagonal pair matrix for each unordered pair with nonzero entry, with norm \(|(\mathsf A_p)_{ik}|\).

Assign each first-kind matrix a weight \(\delta>0\), and each pair matrix weight \(\delta |(\mathsf A_p)_{ik}|\). Choose \(\delta\) independent of \(\tau\) so the sum of the weights at every coordinate is at most \(1/2\), counting all probes. In each such summand of weight \(w\), apply (1) to the matrix divided by \(w\) and use the embedding \(\sqrt w Q_0\) on that index set. The diagonal multiplier acts only for its designated probe. Fill the remaining squared norm in each coordinate by one scalar row with transition \(b_i\) and all diagonal multipliers zero.

The smallness hypothesis in (1) holds for every matrix simultaneously for sufficiently large \(\tau\). For adjacent or single blocks \(l\) is bounded by a fixed polynomial in the largest shifted energy, which is at most four times the smallest. Then \(\max_i e^{-\tau(\lambda_i-\gamma_1)}l^2\) on such blocks tends to zero uniformly. The far pair paths have fixed length. Direct summation therefore gives an isometry \(Q:H\to\ell^2(X)\) with counting coordinates on a countable row set \(X\), bounded real diagonal matrices \(D_p\), and a positive semidefinite symmetric matrix \(S\) of degree at most four off the diagonal, with
\[
       S Q=QT,\qquad Q^*D_p Q=\mathsf A_p,\qquad \|S\|\le6\eta.          \tag{2}
\]
Indeed \(Q^*Q\) is the identity by the coordinate weight sums. The multiplier identities follow on all basis pairs and extend by boundedness, since the divided matrix norms are uniformly bounded.

Order the rows by the largest shifted energy in their summand, breaking ties arbitrarily and starting at 1. The number of rows through a given shifted energy is at most polynomial in that energy, counting even all pairs and all path vertices. For any fixed smooth \(h\in H\) and every \(a>0\),
\[
                          |(Qh)_x|\le C_{h,a}(1+x)^{-a} .        \tag{3}
\]
For the first-kind summands use the rapid spectral tail of a smooth vector and comparability of their energies. For the far pairs use the rapid decay of the square root of their weight even when one energy is small. For the individual rows use ordinary spectral decay. These bounds and all preceding norm and degree constants are independent of sufficiently large \(\tau\).

## 4. A sparse mean motion

On \(X\) include all edges of \(S\) and the rooted binary tree edges joining \(x>1\) to \(\lfloor x/2\rfloor\). Fix a common upper degree bound \(D_*\ge7\). Let \(t>0\) be small, \(\rho=t^2/D_*\), and take \(\pi_x\) proportional to \(\rho^{\operatorname{dist}(x,1)}\). The total unnormalized mass is bounded by \(1/(1-t^2)\) by the degree bound. Consecutive graph neighbors have mass ratios between \(\rho\) and \(1/\rho\). By the binary tree bound on distance, \(\pi_x\) has a polynomial lower bound in \(1+x\), uniform in \(\tau\). Thus (3) bounds all \((Qh_{pq})_x/\sqrt{\pi_x}\) uniformly.

Choose a shortest-path parent for each nonroot. Move toward the parent with probability \(1-6t\), to each child with probability \((1-6t)\rho\), along each remaining edge \(xy\) with probability \((t/D_*)\min\{1,\pi_y/\pi_x\}\), and use the remainder to hold. Denote this reversible motion by \(B_0\). The holding probabilities are at least \(4t\) for small \(t\) and off the root are at most \(6t\). In symmetric coordinates the tree off-diagonal part has norm at most \(2t\), since the parent pullback has norm at most \(\sqrt{D_*\rho}=t\). The remaining off-diagonal part has norm at most \(t\) by reversible row sums. Hence \(B_0\ge0\) in quadratic form and its norm off constants is at most \(9t\) by the bound on vectors vanishing at the root and the two-dimensional variational argument of [CF](curvature_four.md).

Choose \(t\) sufficiently small that
\[
       9t<1,\qquad
       \gamma_0\frac{\log(1/t)}{\log(1/(9t))}<\gamma_1 .
\]
Take \(N=\lceil\gamma_0\tau/\log(1/(9t))\rceil,\ B=B_0^N\). Its complementary norm is at most \(e^{-\gamma_0\tau}\). On every diagonal and graph edge, \(\widehat B_{xy}=\sqrt{\pi_x/\pi_y}B_{xy}\ge c_t t^N\) for some \(c_t>0\), by using one allowed move and the remaining holds. Thus
\[
                  \sup_{S_{xy}\ne0}|S_{xy}|/\widehat B_{xy}
                          \le 6e^{-\gamma_1\tau}/(c_t t^N)
                                      \longrightarrow0 .       \tag{4}
\]
All positive entries of \(B\) have a common positive lower bound for a fixed \(\tau\) by the finite step count and the uniform lower bound on each allowed elementary probability.

## 5. Conditional labels and positivity

At each \(x\) take centered variables \((A_1,\ldots,A_m,C)\) with identity covariance and the following third moments, where \(D_p(x)\) denotes the diagonal value.
\[
 \begin{split}
     \mathbb E_x A_p A_q A_l&=\int f_p f_q f_l,\\
     \mathbb E_x A_p A_q C&=(Qh_{pq})_x/\sqrt{\pi_x},\\
     \mathbb E_x A_p C^2&=D_p(x),\qquad \mathbb E_x C^3=0 .
 \end{split}                                                     \tag{5}
\]
These form a uniformly bounded family of real symmetric tensors by (2) and (3). Every such bounded family admits finite probability realizations of uniform cardinality, positive mass floor and bounded amplitudes. Indeed choose finitely many fixed unit vectors \(u_j\) whose cubes form a basis of the symmetric third tensors, using polarization. Expand the prescribed tensor as \(\sum_j c_j u_j^{\otimes3}\) with bounded coefficients. With probability \(\delta_0\) per basis vector output \(u_j Z_j\), where \(Z_j\) has mean zero, variance one and third moment \(c_j/\delta_0\). A two-point variable with values \(z,-1/z\) for \(z>0\) and mean zero has third moment \(z-1/z\), taking all real values. Take \(\delta_0\) fixed so the total of these probabilities is below \(1/2\). Fill the remaining probability by a fixed centrally symmetric finite law with the remaining covariance, which is positive definite after subtraction of \(\delta_0\sum_j u_j u_j^{\mathsf T}\). This proves the assertion, retaining repeated outcomes as separate sites.

Use masses \(\pi_x\) times these conditional masses. On the mean channel take \(B\), on the \(A_p\) channels \(e^{-\tau\lambda(f_p)}B\), on the \(C\) channel in normalized counting coordinates take \(S\), and on all remaining directions take zero. The normalized \(C\) coordinate of a function \(G\) is \(\sqrt{\pi_x}\mathbb E_x(CG)\). The operator \(P\) is self-adjoint, positive semidefinite and fixes the unit. On a positive \(B\) entry divide the transition by \(B_{xy}\) times the destination conditional mass. The quotient is
\[
           1+\sum_p e^{-\tau\lambda(f_p)} A_p(x) A_p(y)
                              +C(x) C(y) S_{xy}/\widehat B_{xy}.
\]
The outcomes are implicit. The quotient exceeds \(1/2\) for all sufficiently large \(\tau\) by uniform boundedness and (4). Off these pairs every term vanishes. This gives positivity and the asserted floor. Connect the finite outcomes of each cell to one another and those of adjacent cells. The elementary graph is bounded-degree, and the transition moves at most \(N\) edges. The norms \(e^{-\gamma_0\tau}\) and \(6e^{-\gamma_1\tau}\) are below threshold for sufficiently large \(\tau\), giving exactly the complete observed cutoff.

## 6. Five insertions

Define \(U1=1,\ Uf_p=A_p,\ (Uh)(x)=C(x)(Qh)_x/\sqrt{\pi_x}\) for \(h\in H\). This is a unital isometry with \(PU=UK\) by (2). Equations (5) give
\[
    (Uu)(Uv)-U(uv)\in\ker P\quad (u,v\in V),\qquad
    U^* M_{Uf_p} U=M_{f_p}\quad(1\le p\le m).                   \tag{6}
\]
For the first identity the two low factors have precisely the needed mean and low coefficients, and their normalized \(C\)-coefficient is \(Qh_{pq}\). All other directions are killed. For the second identity the low-low entries are the specified third moments and covariance. The low-high entries pair \(Qh_{pq}\) with \(Qh\). The high-high entries give \(Q^*D_pQ=\mathsf A_p\). Boundedness extends these identities to the entire Hilbert space.

For five insertions group the outer two pairs around the middle factor. Propagating each pair toward the center by its positive gap removes the kernel error in (6), as in CF. The central factor now acts between two vectors in \(U L^2(Y)\), where the second identity in (6) gives its exact compression. Four and fewer insertions follow directly by the same pair argument or padding with units. This proves CV. \(\square\)

For six insertions the middle propagation would test an excursion to the orthogonal complement of \(U L^2\). The construction does not prove \(P(M_{Uf_p}U-UM_{f_p})=0\) on high inputs. For a cyclic square, six insertions already amount to the full protocol by [CF, Section 7](curvature_four.md). Thus the order-five theorem does not decide bounded-degree existence for all words.

## 7. Why this concrete construction fails at six for cyclic squares

Every individual coordinate in \(X\) lies in a **finite** summand of \(S\), and its row of \(Q\) has finite support in the eigenbasis of \(L\). Each evaluation row \(h_x\) of \(U\) thus has finite spectral support. Moreover \(B_0\ge tI\) by the bounds in Section 4, so neither the mean nor the low channels have spectrum arbitrarily near zero. For each site separately, the diagonal spectral measure of \(P\) vanishes on some \((0,\epsilon_x)\). There is no common lower bound on \(\epsilon_x\).

Suppose a scalar square is cyclic and this construction matched through six insertions. Then by CF the full intertwining would hold on the same \(U\), since the dense propagated pairs already fix it uniquely by (6). Let \(h_x=U^*(\mathbf1_x/w_x)\) use the full site mass. Every row has constant coefficient 1. A polynomial in \(K\) extracts 1 from any such row by finite interpolation. The row identities of the full protocol imply that each \(K^j h_x\), and then each word in \(K,M_f K\) applied to 1, is a combination of finitely many rows because the transition has finite degree. In particular \(M_f K M_f K1=e^{-\tau\lambda(f)} f^2\) has finite spectral support, contradicting cyclicity on an infinite-dimensional space. The constructed law therefore really distinguishes five from six. This argument does not exclude a different bounded-degree law with infinitely supported rows.

The [finite diagnostic](curvature_five_checks.py) checks 28 scalar paths in rational arithmetic, then tests the orthogonal changes, sparse matrix equations, positivity, diagonal compressions and finite conditional third tensors numerically. It does not truncate the actual infinite graph.
