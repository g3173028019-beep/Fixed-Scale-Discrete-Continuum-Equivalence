# Five insertions on a plane for every smooth source

## 1. Main theorem and reduction

**Theorem FP.** All the conclusions of [Theorem FE](five_max.md), including (FE1), hold for every \(n\ge2\), for every closed connected smooth \(Y\) of every dimension \(d\ge1\), at every chosen positive heat step. In particular, the full microscopic lattice can be \(a\mathbb Z^2\), with every nearest-neighbor pair and loop positive. The same one-step operator realizes the whole complete finite band and all stationary multilinear words through five insertions at arbitrary positive integer waits. Combined with [F5](five_lower.md), this gives generic minimum exactly two for every nontrivial complete band on each closed connected smooth manifold of dimension \(d\ge2\). This includes \(d=4\).

The proof replaces the high-space construction of FE. A sign-equivariant symmetric matrix depending on a frame can still be put in band form in a suitable frame, with a prescribed initial subspace. This allows individual paths representing a heat matrix to start at depths proportional to their row indices. A perturbation of a positive matrix with known kernel then realizes the precise heat operator. Finally, rapidly increasing energy scales allow only a bounded number of finite arrays to overlap at any radius.

We retain FE Sections 2, 3, 7 and 8 with the changes to block scales and localization specified below. In particular \(I\) is the nonconstant low index set below shifted energy \(R\), \(q=m|I|\ge1\), \(H\) is the remaining high space, \(\eta=e^{-\tau R/2}\), \(\mathcal Z=\{z_{pi}\}\) is the prescribed family of at most \(q\) vectors from (FE7), and the mean motion is the one on \(\mathbb Z^n\) with (FE5). We must establish (FE10) and (FE14) using polynomially many slots per cell, uniformly as \(R\) increases. The lattice placement of all cells and the conditional probability argument will then be unchanged.

## 2. A moving symmetric matrix can be put in band form

**Lemma P1.** Let \(\mathcal A:O(N)\to\operatorname{Sym}_N(\mathbb R)\) be smooth and satisfy

\[
            \mathcal A(DU)=D\mathcal A(U)D
                         \quad (D\text{ diagonal signs}).         \tag{P1}
\]

Given any family of at most \(q\ge1\) vectors in \(\mathbb R^N\), there exists \(U\in O(N)\) sending every one into the first \(q\) coordinates, with \(\mathcal A(U)_{ij}=0\) whenever \(|i-j|>q\).

If \(q\ge N\) take any \(U\). Otherwise fix an orthonormal basis \(v_1,\ldots,v_N\) with the family in the first \(q\) span. Restrict to frames whose first \(q\) rows are \(v_i^{\mathsf T}\). The remaining rows constitute a copy of \(O(N-q)\), acted on freely by changes of the last \(N-q\) row signs. The number of equations \(i>j+q\) is \((N-q)(N-q-1)/2\), the dimension of this compact manifold.

Use as model \(\mathcal A_0(U)=U B U^{\mathsf T}\), where

\[
       B=\sum_{j=1}^{N-q}
                      (v_{j+q}v_j^{\mathsf T}+v_j v_{j+q}^{\mathsf T}).
\]

At a zero, induction over \(j\) forces row \(j+q\) to be \(\pm v_{j+q}^{\mathsf T}\). Indeed, writing \(u_i\) for the row transposed, \(B u_j\) must be in the first \(j+q\) row span, and its component perpendicular to the first \(j+q-1\) rows is \(\pm v_{j+q}\). There is exactly one orbit of zeros. At the all-positive frame a tangent variation is a skew matrix \(X\) on the last \(N-q\) rows and the derivative in equation \((i,j)\), \(i>j+q\), is

\[
               X_{i,j+q}+X_{i,j-q}-X_{i-q,j}-X_{i+q,j}
\]

with unavailable indices omitted. The first term uses the variable with column \(j+q\), and all remaining terms have smaller column index in the lower triangle or vanish. The differential is triangular and invertible. The sign action preserves regularity.

If the asserted equations for \(\mathcal A\) had no zero, use the homotopy

\[
     (1-s)\mathcal A_0(U)+s\mathcal A(U)+s(1-s)U Z U^{\mathsf T}
                       \qquad (0\le s\le1)
\]

with \(Z\) an auxiliary real symmetric matrix. On \(0<s<1\), differentiation in \(Z\) is onto the displayed equations. By Sard's theorem applied to projection of the interior zero manifold to the \(Z\)-space, we may choose \(Z\) for which the equations are regular throughout the interior. The endpoint at 0 is already regular and the endpoint at 1 has no zeros. The full zero set is therefore a compact smooth one-dimensional manifold with boundary. Its free sign quotient is a compact one-dimensional manifold with exactly one boundary point, impossible since each interval component has two. This proves the lemma, including cases of repeated eigenvalues and dependent initial vectors. \(\square\)

## 3. A triangular array for a finite heat matrix

Fix a scale \(E\ge R\) and a finite real diagonal heat matrix \(\operatorname{diag}(b_i)\) of size \(N\), each participating shifted energy at least \(E\). Set \(\Theta=\operatorname{diag}(b_i/\eta)\). Then

\[
                     \|\Theta\|\le \chi_E=e^\tau e^{-\tau E/2}. \tag{P2}
\]

Fix an integer \(B\ge2\) independent of all scales. Allow an integer offset \(s\ge0\) and \(N'\ge N\) total paths, subject to \(N'\le s+BN\) and \(\log(2+s+N')=o(E)\) uniformly as \(R\) increases. The scales of Section 4 will ensure this. Each path \(j=1,\ldots,N'\) has depths

\[
                         0\le v\le l_j=s+(B+2)j+2 .             \tag{P3}
\]

Depth 0 is the terminal measurement. First work on the \(N\) active paths. On each path take the quadratic form

\[
 \sum_{v=2}^{l_j}(x_v-x_{v-1})^2+(x_1-x_0/\sqrt D)^2,
                     \qquad D=\exp(\tau E/32).
\]

Let \(L_0\) be their orthogonal sum, \(L_*=\max_{j\le N'} l_j\), and \(J_0\) the isometry onto the kernel using the normalized vectors \((\sqrt D,1,\ldots,1)/\sqrt{D+l_j}\). Then \(\|L_0\|\le4\) and the nonzero spectrum is at least \(g=L_*^{-2}\). For the latter, compare each path to the kernel vector with the same terminal value \(x_0\). Every remaining difference telescopes from the successive edge errors, so the squared distance to the kernel is at most \(l_j^2\) times the form.

Let \(J_\partial\) include one slot at \(v=l_j\) on each active path, and \(C_0=\operatorname{diag}((D+l_j)^{-1/2})\). For a real symmetric \(A\) define

\[
                L(A)= L_0+J_\partial C_0^{-1} A C_0^{-1}J_\partial^*.
                                                                  \tag{P4}
\]

### 3.1. Exact inversion of the small spectral block

There is a smooth map \(\Psi\) on the real symmetric ball \(\|T\|\le\chi_E\), with \(\|\Psi(T)\|\le2\chi_E\), and a real isometry \(W(A)\) into the active paths for which

\[
                   L(\Psi(T))W(\Psi(T))=W(\Psi(T))T.             \tag{P5}
\]

The map is equivariant under conjugation by signs. If \(T\ge0\), then \(L(\Psi(T))\ge0\) and its norm is at most 5.

To prove this, work temporarily with complex symmetric \(A\), using transpose for the holomorphic extension. Put \(r_E=e^{-\tau E/6}\). For \(\|A\|\le 2r_E\) the perturbation norm in (P4) is at most \(2(D+L_*)r_E=o(g)\) by the subexponential size hypothesis. The spectral projection \(\Pi(A)\) around the circle of radius \(g/2\) is defined by the resolvent integral. Its Neumann series converges uniformly, and

\[
             \|\Pi(A)-J_0J_0^{\mathsf T}\|
                            \le C (D+L_*)\|A\|/g=o(1).
\]

The matrix
\[
            W(A)=\Pi(A)J_0 (J_0^{\mathsf T}\Pi(A)J_0)^{-1/2}
\]
is analytic there by the binomial series and has norm at most 2. For real symmetric \(A\) it is an isometry onto the selected spectral subspace. Set \(F(A)=W(A)^{\mathsf T} L(A) W(A)\). This analytic function has norm at most 20 on that ball, \(F(0)=0\), and derivative \(DF(0)[A]=A\), since \(L_0J_0=0\) and \(J_\partial^{\mathsf T} J_0=C_0\).

By Cauchy estimates in one complex variable, \(\|F(A)-A\|\le C\|A\|^2/r_E^2\) for \(\|A\|\le r_E/2\). Applying the derivative estimate on scalar lines through \(\|A\|\le2\chi_E\) with increment of norm \(\chi_E\) gives

\[
                  \|DF(A)-I\|\le C\chi_E/r_E^2=o(1).
\]

These constants are dimension independent, by testing the output against arbitrary unit vectors. Thus \(A\mapsto T-(F(A)-A)\) is a strict contraction of the ball \(\|A\|\le2\chi_E\) into itself. Its unique fixed point is the smooth inverse \(\Psi(T)\), by the implicit function theorem. Equivariance follows by conjugating by signs constant along each path and using uniqueness. The remaining spectral block of \(L(\Psi(T))\) is positive by the gap and the bound in (P4), proving the sign claim and (P5).

Apply Lemma P1 to \(\mathcal A(U)=\Psi(U\Theta U^{\mathsf T})\) with the prescribed family of at most \(q\) input vectors. We obtain a frame \(U\) sending these vectors into the first \(q\) coordinates, with \(A=\mathcal A(U)\) of bandwidth at most \(q\). The path embedding \(W(A)U\) is isometric and intertwines the true heat matrix with \(\eta L(A)\). Its unrotated terminal block \(P_0\), of size \(N\times N\), is invertible with

\[
                       \|P_0\|\le1,\qquad \|P_0^{-1}\|\le 1+o(1).
                                                                  \tag{P6}
\]

Indeed \(W(0)\) has terminal singular values \(\sqrt{D/(D+l_j)}=1-o(1)\) and \(\|W(A)-W(0)\|=O(\chi_E/r_E)=o(1)\).

Write \(W(A)=\sum_{b\ge0} W_b(A)\) in homogeneous terms of degree \(b\). For large \(R\), Cauchy estimates yield

\[
         \|W_b(A)\|\le 2(2\chi_E/r_E)^b\le 2e^{-\tau E b/4}.     \tag{P7}
\]

Every term of degree \(b\) connects input and output path indices differing by at most \(bq\). The unperturbed resolvent and \(J_0\) preserve path indices, while each factor of the perturbation in (P4) changes the index by at most \(q\). This proves the statement for the projection series. It persists under the binomial series because degrees add under products and the same is true of bandwidth upper bounds. Hence for any prescribed \(z\) the vector \(W_b(A)U z\) occupies only paths \(j\le (b+1)q\).

### 3.2. Terminal rotations with staggered starts

Choose any terminal isometry \(O:\mathbb R^N\to\mathbb R^{N'}\) satisfying

\[
                          O_{ij}=0\quad\text{if } i>s+Bj.         \tag{P8}
\]

We can make the terminal output \(O P_0\) while preserving the bandwidth properties below. Extend \(O\) to an orthogonal matrix, denoted by the same letter. The remaining columns satisfy (P8) automatically by \(N'\le s+BN\). Include the unused paths with their unperturbed form and with zero input.

In ordinary bottom-up QR elimination by adjacent rows, the rotation for row \(r>c\) in column \(c\) can be omitted for \(r>s+Bc\), since earlier columns touch smaller rows only. Schedule each retained rotation at time

\[
                         t(c,r)=s+(B+2)c-r+1 .
\]

The times are positive. Within a column they increase in the required order. Reversals or ties across columns involve disjoint row pairs, since a weakly earlier time in column \(c'>c\) implies \(r'\ge r+(B+2)(c'-c)\). Commuting the recorded rotations therefore gives the same elimination. By time \(l_i\) the first \(i\) columns have been reduced to signed coordinate vectors and later rotations do not touch their rows. Indeed a later column \(c>i\) uses only rows of index at least \(c\), and every rotation in columns \(c\le i\) is finished by \(l_i\).

Let \(R_0=O\) and \(R_v=G_v R_{v-1}\), where \(G_v\) is the layer at time \(v\), padding by identities. At depth \(v\) use the restriction of \(R_v\) to the path indices still present, i.e. \(l_j\ge v\). This restriction is orthogonal, since any absent index is already isolated as a signed coordinate. Conjugate the full operator and transform the embedding on each level by these orthogonal matrices. Denote the resulting operator, including scaling by \(\eta\), by \(S\).

All within-level terms of the unperturbed form are scalar except for the ending path at \(v=l_j\), already isolated. Between successive depths the unperturbed coupling is scalar on the continuing paths, so the transformed coupling is that scalar times the indicated restriction of \(G_v\), connecting only row indices at distance at most one. The perturbation (P4) is between isolated endpoints \(j,j'\) with \(|j-j'|\le q\), hence with \(|l_j-l_{j'}|\le(B+2)q\). Thus all edges have both row and depth displacements bounded by \((B+2)q\). The terminal output is as asserted. By orthogonal conjugation \(0\le S\le5\eta I\) and the intertwining is exact.

For a prescribed \(z\), the contribution of degree \(b\) after all rotations is supported in

\[
                  \max(u,v)\le C_B\big(1+s+(b+1)q\big),          \tag{P9}
\]

where \(u\) denotes spatial row index. Indeed it uses only paths \(j\le(b+1)q\) before rotation. Column \(j\) starts in the first \(s+Bj\) rows at the terminal level and each following layer can shift support by at most one. Thus \(u\le s+Bj+v\) and \(v\le l_j\). The norm bound (P7) on each contribution is unchanged. These are the two estimates that put the full construction in the plane.

## 4. Energy scales, angle choices and the finite families

The fast growth of the energy scales serves two different purposes. A group of a fixed number of consecutive blocks has subexponential size in its smallest energy. Meanwhile the low side of a sufficiently distant rectangular interaction has total size \(O(\log E)\) measured at the higher scale \(E\).

Retain the constants \(\epsilon,\delta,r,c_*,t,\theta_0,\kappa\), the finite alphabet \(g_s\) of size \(s_0\), and the averaging functions of FE. The present constant \(B\) controlling path lengths is an integer at least \(\max(2,s_0+1)\), independent of the mean stochastic motion of FE. Choose the angle widths \(W,T\) just as in FE Section 5.2, so

\[
 M_p\left[\frac{(\pi/(2W))^2}{2\sin^2\theta_0}
                      +1-\cos\left(\frac{\pi}{2T}\right)\right]
                                   \le\kappa\delta/(16m)          \tag{P10}
\]

for every \(p\). Choose integers \(C>2T+W+4\) and \(A_*>2d+10\). Write \(E_0=R\) and set

\[
       E_j=R^{A_*^j}\quad(0\le j<C),\qquad
                        E_{j+C}=\exp(\sqrt{E_j})\quad(j\ge0).
                                                                  \tag{P11}
\]

For sufficiently large \(R\), \(E_{j+1}\ge E_j^{A_*}\) for every \(j\). This is immediate before and at the first recursive step, and then follows by induction using \(\sqrt{E_{j+1}}\ge A_*\sqrt{E_j}\). In particular

\[
 \begin{split}
 \log E_{j+C}&=\sqrt{E_j}=o(E_j),\\
 E_{j+1}^{d/2+1}&=o(\log E_{j+C+2}) .
 \end{split}                                                     \tag{P12}
\]

All estimates are uniform in \(j\ge0\) as \(R\) increases.

Use high blocks \(H_j=\operatorname{span}\{\phi_i:E_j\le1+\lambda_i<E_{j+1}\}\), indexed from 0. The primary angles of FE rise from \(\theta_0\) to \(\pi/2\) over \(W\) steps starting at block 0. The primary index set therefore has polynomial size and polynomial suprema in \(R\), since \(W<C\). In (FE7) use the first block \(H_0\) in place of \(H_J\). The identities there and (FE8) hold at the new scales, including uniformity over the growing finite family. Indeed beyond \(H_0\) the shifted energy is at least \(2R\) while the low index has shifted energy below \(R\). For the fixed smooth products and for (FE2) one sums squared coefficient bounds over **dyadic subdivisions** between \(E_j\) and infinity, using the polynomial Weyl bound on each subdivision. In particular the resulting block norm costs no power of \(E_{j+1}\).

Similarly for two nonadjacent blocks \(H_j,H_k\), \(j<k-1\), the norm of \(A^p_{H_j,H_k}\) is \(O_L(E_k^{-L})\) for every \(L>0\). This follows by the same summation of squared (FE2) entries, using at most polynomially many lower indices below each higher energy. The same bound holds with the lower side replaced by the **whole union** of all blocks up to \(k-2\), and after multiplication of the matrix entries by uniformly bounded factors.

## 5. Exact high-space compression

Use the overlapping vectors \(w(j)\) of FE Section 5.1, now with \(j=aT+k,\ 0\le k<T\), and the target secondary matrices \(B^p\) of (FE6). We construct \(Q,S,D_p\) satisfying (FE10). All summands below are orthogonal in the row space and are extended by zero on unused inputs. Each use of Section 3 takes a list of at most \(q\) vectors as its prescribed family. When an input has scalar or diagonal weights we use the restrictions of the **weighted** \(z\in\mathcal Z\). We suppress empty summands.

### 5.1. Groups and the Gram filler

For each overlapping group, its active input space has \(N\) basis elements in at most \(2T\) consecutive blocks. Let \(j\) be its first participating block, \(E=E_j\), \(s=0\), \(N'=(s_0+1)N\). The bound \(\log(2+N')=o(E_j)\) follows from \(N'\le C' E_{j+2T}^{d/2}\) and (P12). Scale the inputs by \(\sqrt{1-\delta}\,w_a(j(i))\). The squared Gram cost is exactly the square of these factors, because Section 3 gives an isometry before this scaling.

As in FE Section 5.1, on this group take positive matrices \(G_\alpha\) summing to \(I\) and giving \(\sum_\alpha (g_\alpha)_p G_\alpha=A^p\). Use the invertible unrotated terminal block \(P_0\) of (P6) to define

\[
   H_\alpha=(1-\delta/4)P_0^{-\mathsf T}G_\alpha P_0^{-1},\qquad
                   H_{\mathrm{extra}}=I-\sum_\alpha H_\alpha .
\]

These are positive semidefinite for large \(R\), by (P6). For each of the \(s_0+1\) matrices choose a square \(N\times N\) factor \(J_\alpha\) with \(J_\alpha^{\mathsf T}J_\alpha=H_\alpha\) and column \(i\) supported in the first \(i\) rows. Indeed an orthogonal change of output basis on the square root does this by successive spans of its columns, also for singular matrices. Stack the factors with their rows interleaved, first row of every factor, then second row of every factor, and so on. This is the isometry \(O\) of (P8) with at most \((s_0+1)i\) initial rows used by column \(i\).

Put terminal values \(g_\alpha/[(1-\delta)(1-\delta/4)]\) on the ordinary factors, zero on the extra factor, and zero on all interiors. These tuples lie in \((1+2\delta)C_{\rm obs}\), writing \(C_{\rm obs}=\operatorname{conv} f(Y)\) to distinguish it from the integer \(C\) of (P11). This follows from

\[
               (1+\delta/4)\le(1+2\delta)(1-\delta)(1-\delta/4)
                         \quad (0<\delta<1/8).
\]

Using the exact output \(O P_0\), the contribution to compression is \(w_a(j(i))w_a(j(k)) A^p_{ik}\). All groups together cost \(1-\delta\) in each input coordinate.

Let \(Z^p\) denote the discrepancy from \(B^p\) after these groups. It vanishes on each diagonal block, has norm on each adjacent rectangular block bounded by (P10), and by Section 4 its norm on a union of earlier nonadjacent blocks against block \(k\) decreases faster than every power of \(E_k^{-1}\), meaning \(O_L(E_k^{-L})\) for every \(L>0\). The entrywise factors used in this discrepancy are uniformly bounded.

After the interactions below, the remaining Gram cost to fill is a nonnegative diagonal matrix \(\operatorname{diag}(\xi_i)\). On each \(H_j\) use one more Section 3 construction with \(E=E_j,\ s=0,\ N'=N=\dim H_j\), inputs scaled by \(\sqrt{\xi_i}\), terminal isometry the identity, and zero multipliers everywhere. This supplies exactly the missing Gram matrix with the required localization.

### 5.2. Pairs at a bounded difference of block indices

Call the pair \(j<k\) near if \(k-j\le C+1\). Treat each probe and each nonzero rectangular block \(Z=Z^p_{H_j,H_k}\) of such a pair separately. With \(\pm\kappa e_p\in C_{\rm obs}\) put

\[
                         \omega=2\|Z\|/\kappa .
\]

On the two input spaces run separate devices as in Section 3 with scales \(E_j,E_k\) respectively, offsets zero, and widths twice the respective input dimensions. Each input is multiplied by \(\sqrt\omega\). Write \(P_j,P_k\) for their unrotated terminal blocks before this scaling. They satisfy (P6). Thus

\[
                   M=P_j^{-\mathsf T} Z P_k^{-1}/(\omega\kappa)
                                                                  \tag{P13}
\]

is a contraction for sufficiently large \(R\).

There exist two isometries \(O_j,O_k\) with common-row overlap \(O_j^{\mathsf T} O_k=M\), interpreting missing rows as zero, and with column \(i\) of each supported in the first \(2i\) rows. To prove this, realize the positive semidefinite matrix

\[
                         \begin{pmatrix}I&M\\M^{\mathsf T}&I\end{pmatrix}
\]

as a Gram matrix. Order its columns by alternating the two lists, omitting nonexistent columns. Choose an orthonormal output basis adapted to successive spans. The \(i\)-th column of either list then uses at most \(2i\) rows. Consequently each list needs only twice its own column count, removing or adding zero rows. This proves the claim and (P8).

After the terminal changes of Section 3.2, pair the two sides at identical terminal row indices wherever both exist. Apply to these slots the orthogonal change \((u,v)\mapsto((u+v)/\sqrt2,(u-v)/\sqrt2)\), conjugating the motion as well. Set the two corresponding diagonal tuples to \(+\kappa e_p,-\kappa e_p\), and set zero elsewhere. This realizes precisely the symmetric interaction with rectangular block \(\omega\kappa P_j^{\mathsf T} M P_k=Z\). Its Gram cost on each input is \(\omega\). Only matching terminal locations have been mixed, with no change to the locality bounds.

### 5.3. All further pairs for one upper block at once

For each probe and each \(k\ge C+2\), take one rectangular matrix

\[
        Z=Z^p_{\mathcal L_k,H_k},\qquad
               \mathcal L_k=\bigoplus_{j=0}^{k-C-2} H_j .
\]

Skip zero matrices. Section 4 gives \(\|Z\|=O_L(E_k^{-L})\) for every \(L>0\). The total lower dimension \(N_{\rm low}\) satisfies

\[
         N_{\rm low}\le C' E_{k-C-1}^{d/2}
                         \le C'\log E_k,                         \tag{P14}
\]

by (P11) and the lower bound \(E_{k-C}\ge E_{k-C-1}^{A_*}\).

Use \(\omega=2\|Z\|/\kappa\) and multiply every involved input by \(\sqrt\omega\). Run an individual Section 3 device on each nonempty lower \(H_j\), with its own scale \(E_j\), offset zero, no padding and identity terminal change. Concatenate their row indices in successive disjoint intervals of total length \(N_{\rm low}\), at every depth, retaining all originally blank positions where paths have ended. The lower terminal block \(P_{\rm low}\) before scaling is the direct sum of their \(P_j\)'s. Its inverse has norm at most \(1+o(1)\), independently of the number of blocks. Every lower row and depth here is bounded by \(C_B(1+N_{\rm low})\).

On the upper input of size \(N=\dim H_k\) use \(E=E_k,\ s=N_{\rm low},\ N'=N_{\rm low}+N\) in Section 3. This satisfies its size conditions by (P12) and (P14). Use the contraction \(M\) in (P13) with \(P_j\) replaced by \(P_{\rm low}\). The terminal isometry on this upper side is

\[
                     O_k=\begin{pmatrix}M\\J\end{pmatrix},
             \qquad J^{\mathsf T}J=I-M^{\mathsf T}M ,
\]

where column \(i\) of \(J\) has support in the first \(i\) rows as in Section 5.1. This is (P8) with the chosen offset. The initial \(N_{\rm low}\) terminal slots line up with the lower intervals. Apply the same two-by-two changes and diagonal values as in Section 5.2 in these positions. The resulting rectangular block is \(Z\). This arrangement uses only two slots at any given row and depth before spatial grouping, even when the lower side contains arbitrarily many blocks. Its total width is allowed to grow, but at a fixed low energy no path length on the low side is charged to a higher energy.

### 5.4. Total budget

For adjacent blocks the sum of \(\omega\)'s incident to any input is at most \(\delta/4\) by (P10) and at most two neighbors per probe. All remaining near blocks have discrepancy of arbitrarily high inverse-power decay in the upper scale. There are at most \(2(C+1)m\) such near incidences per input. For all further pairs an input in \(H_j\) is charged at most once per probe as the upper block and once per probe per \(k\ge j+C+2\) as a lower block. Thus the combined cost of nonadjacent pairs is bounded by a constant times \(E_j^{-L}+\sum_{k>j}E_k^{-L}\), arbitrarily small for large \(R\), in particular below \(\delta/4\). The diagonal deficits in Section 5.1 therefore exist. This proves (FE10). Gram sums and matrix entries give bounded-operator identities because the maps sum isometrically and the multiplier tuples remain in a common compact set.

## 6. Bounded overlap in the plane

Use integers \(a_j=\lceil\log E_j\rceil\). Tag a group by its first block \(j\), a Gram filler by \(j\), a near pair by its lower block \(j\), and the combined interaction of Section 5.3 by the upper block \(k\). At each tag there are boundedly many summands independent of \(R\) and the tag, since \(T,C,m\) are fixed. A group spans at most \(2T\) consecutive indices, also bounding how many groups may start at one block.

Use one common tile side \(L_R=(B+3)(q+1)\) and send a slot of row \(u\ge1\) and depth \(v\ge0\) in a summand tagged by \(j\) to the cell

\[
             x=\big(a_j+\lfloor(u-1)/L_R\rfloor,\ 
                           \lfloor v/L_R\rfloor,\ 0,\ldots,0\big)
                       \in\mathbb Z^n .                         \tag{P15}
\]

Use the concatenated row index on the lower side of Section 5.3. Matching terminals always share a cell. From Section 3.2 every nonzero entry connects cells at sup distance at most one. The two-slot bound per row and depth also holds in a near pair. The total contribution to any cell from one summand is at most \(2L_R^2\) slots.

A summand tagged by \(j\) lies entirely in the annulus

\[
                a_j\le\|x\|_\infty\le C' E_{j+C+2}^{d/2+1}.
                                                                  \tag{P16}
\]

In fact every participating space uses modes below shifted energy \(E_{j+C+2}\). The width and largest depth are at most fixed multiples of the number of participating inputs plus a constant, by (P3), Section 5 and Weyl counting. The crude upper bound includes the tag itself. By (P12) the right endpoint in (P16) is strictly below \(a_{j+2C+3}\) for sufficiently large \(R\), uniformly in \(j\). Consequently any cell sees at most \(2C+3\) different tags. This proves a uniform polynomial bound in \(R\) on the number of slots per cell. Unused slots may be padded by zero with zero transition. No secondary row occurs at the origin.

### 6.1. The prescribed cross vectors

Fix \(z\in\mathcal Z\). In groups, fillers and near pairs the norm of its weighted restriction to the inputs of a summand tagged by \(j\) is at most \(C_L E_j^{-L}\) for every \(L>0\), by (FE8) and the uniformly bounded weights. For a combined interaction tagged by \(k\), both weighted restrictions have the analogous bound at \(E_k\), since \(\sqrt\omega=O_L(E_k^{-L})\) while the full input norm is uniformly bounded.

For a single device of scale \(E\), offset \(s\) and tag \(j\), the rotated degree-\(b\) contribution for its weighted restriction \(z'\) has norm at most \(2e^{-\tau E b/4}\|z'\|\), by (P7). By (P9) and (P15) all cells of that contribution satisfy

\[
                       \|x\|_\infty\le C'(1+\log E_j+b).          \tag{P17}
\]

Indeed \(q/L_R\le1\), and \(s\) is either zero or \(O(\log E_j)\). The concatenated lower intervals in Section 5.3 add at most \(O(\log E_j)\) by (P14). The terminal pair changes mix only slots already in the same cell and preserve its norm.

Apply (FE5) to (P17). Dividing by \(\sqrt{\pi_x}\) costs at most \(C' E_j^{C'} e^{C' b}\). All contributing scales \(E\) are at least \(R\). For a collection of lower paths in Section 5.3 take the direct sum of their degree-\(b\) terms before estimating the norm, obtaining the same estimate with \(e^{-\tau R b/4}\) and the norm of their combined weighted input. Thus the bound at each cell for each summand is at most

\[
              C_L E_j^{C'-L}\sum_{b\ge0} e^{(C'-\tau R/4)b}.
\]

The series is uniformly bounded for sufficiently large \(R\). Only boundedly many summands meet a cell by (P16). Increasing \(L\) proves exactly

\[
             \sup_{x\ne0,\ z\in\mathcal Z}
                   \|(Qz)_x\|/\sqrt{\pi_x}\le C_L R^{-L}
                                    \quad\text{for every }L>0.   \tag{P18}
\]

This is the pointwise estimate (FE14). In particular there is no demand for an exponential spectral tail of the original smooth products.

## 7. Completion and scope

We have constructed a secondary isometry satisfying (FE10) with \(5\eta\) in place of \(6\eta\), multiplier tuples in \((1+2\delta)\operatorname{conv} f(Y)\), and (P18). The number of extra slots per cell, the primary dimension and all primary suprema are bounded by polynomials in \(R\). These are precisely the hypotheses of FE Sections 7 and 8. For clarity, the root uses the primary angles of Section 4 and the same cross formula (FE7). Its first-block estimate uses (FE4), unchanged, and its remaining observed-pair error is a smooth tail. At other cells the small vector in (FE16) is provided by (P18), permitting the positive covariance correction there. Use the same mean motion, low channels, primary and secondary motions, and the zero operator on all unused components. The heat-density lower bound dominates their \(O(e^{-\tau R/2})\) times polynomial contribution for one sufficiently large finite \(R\). The unit, cutoff, stationary masses, probability floor, lattice placement and identities (FE1) now follow exactly as proved in FE Section 8. This proves FP. \(\square\)

Every individual row still has finite spectral support. Thus the argument at the end of FE rules out six insertions for this construction whenever a square is cyclic. Generic failure at six for every finite Euclidean dimension needs the separate generic growth theorem. The existence proof at five has assumed neither simplicity nor cyclicity. The very large auxiliary finite dimensions, jump bound and spectral widths can depend on the source and step. No transition is obtained by taking a continuum limit.

### Finite diagnostics

The [FP diagnostic](five_max_plane_checks.py) checks 78 exact integer Jacobian matrices for the model zero in Lemma P1. It also solves the nonlinear inverse and the moving-frame equation on two three-input arrays, then checks the staggered rotations, locality in both coordinates, positivity, intertwining, terminal output and compressed form in counting coordinates. The arrays have 252 and 244 slots with respective offsets 0 and 5. The largest residual in the displayed operator identities was below \(3\cdot10^{-15}\). The tests use finite synthetic matrices. The parity, infinite placement and analytic estimates are proved above, independently of these checks.
