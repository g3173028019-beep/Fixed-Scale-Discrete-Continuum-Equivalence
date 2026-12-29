# Exponential tails counted by required spectral interactions suffice on a line

The [finite-rank criterion](five_line_positive.md) treats compact compressed multiplication without requiring a decay estimate for the individual coefficients of pair products. Here the compressed multiplication need not be compact. The sufficient condition concerns its entries in a heat eigenbasis. The construction uses one line and one prescribed positive time.

## 1. A test on the pair-generated operators

Use the smooth setting, pair space \(\mathcal H\) and notation of [LF](five_line_positive.md). Choose a real orthonormal eigenbasis \(1,\phi_1,\phi_2,\ldots\) of \(\mathcal H\) ordered by energy, beginning with the observed nonconstant modes \(\phi_p=f_p\), \(1\le p\le m\). Repeated energies are allowed. Write
\[
         A^p_{ij}=\langle\phi_i,f_p\phi_j\rangle,\qquad
                        \gamma_{ij}=\max_p|A^p_{ij}| .
\]
Suppose the pair space is infinite dimensional. Assume the following two conditions in some such basis.

1. For constants \(C,c>0\),
\[
                         \gamma_{ij}\le C e^{-c|i-j|}
                                   \quad (i,j\ge1).              \tag{M1}
\]
2. At arbitrarily large complete energy cuts through \(N\) nonconstant pair-space indices put, for \(j\ge1\),
\[
              a_{N,j}=\left(\sum_{p\le m}\sum_{i\le N}
                                |A^p_{i,N+j}|^2\right)^{1/2}.
\]
The positive entries of (M2), counted with their occurrences, have decreasing rearrangement bounded by \(C'e^{-c' l}\) at position \(l\), with constants uniform over those cuts.
\[
              \sqrt{\gamma_{N+j,N+k}}\,(a_{N,j}+a_{N,k})
                          \qquad (1\le j<k).                    \tag{M2}
\]
Equivalently at most \(C''(1+t)\) entries exceed \(e^{-t}\), \(t\ge0\), with a common finite upper bound on the entries. Zero terms are immaterial.

**Theorem LM.** Under (M1)–(M2), all conclusions of LF hold. In particular the five-insertion comparison exists on the whole prescribed line lattice for every fixed positive heat step.

The following elementary sufficient cases clarify the counting in (M2).

* If (M1) holds and the number of nonzero entries in each row of the union of the multiplier supports is uniformly bounded, then (M2) holds. Indeed \(a_{N,j}\le C_1 e^{-cj}\) by summing the geometric series in (M1), and at most a fixed number of pairs start at any \(j\).
* If \(\gamma_{ij}\le C e^{-c(i-j)^2}\), then (M2) holds without sparsity. In fact its entries are bounded by \(C_1 e^{-c_1(j^2+(k-j)^2)}\) for \(j<k\), and only \(O(1+t)\) lattice pairs exceed \(e^{-t}\).
* Ordinary exponential decay of a dense matrix in \(|i-j|\) alone gives an \(O((1+t)^2)\) count by this estimate. LM does not convert that weaker bound into a line comparison. Similarly, exponential decay in the square root of the energy can correspond to very different counts in different dimensions, as [L4A](five_line_analytic.md) shows.

## 2. Splitting the high part at a complete cutoff

We give the proof because a cardinality estimate on the raw eigenvectors would miss the additional pair interactions. We use the low-label and primary-block idea of [CV-A](../dimensions_20261227/curvature_five_anytime.md), replacing its paths and branching graph by uniformly bounded groups in single cells.

Let \(C_f=\operatorname{conv}\{(f_p(y))_p:y\in Y\}\). It contains a ball about zero by centering, orthonormality and full support. As in LF choose \(\epsilon,c_0,\sigma\) for the low labels, writing
\[
      c_0=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
      r_0=\frac{1+\epsilon\sqrt{c_0}}{\sqrt{1+\epsilon^2}}>1 .
\]
Choose \(0<\delta<1/8\) small enough that \(r_0>1+10\delta\). As in CV-A choose finitely many nonnegative continuous \(u_l\) of positive integral and \(v_l=\int u_l f/\int u_l\) so that
\[
                 r_0\operatorname{conv}\{v_l\}\supset(1+6\delta)C_f.
                                                                  \tag{M3}
\]
This follows by uniform approximation of the support function by finitely many evaluation points and then by averages near the chosen points, using the inner ball for a relative error. Fix \(\kappa>0\) with the signed coordinate vectors of size \(\kappa\) in \(C_f\).

Use the mean motion of CF on cells \(k\in\mathbb Z\), with small parameter \(s\le\beta/32\), \(\pi_k=\pi_0 s^{2|k|}\), \(\pi_0=(1-s^2)/(1+s^2)\). Choose \(s\) and \(0<\theta_0<\pi/2\) small enough that
\[
        \left(\frac{1/(\sqrt{\pi_0}\cos\theta_0)-1}{\sigma^3}\right)^2
                                 \sum_p\|f_p\|_\infty^2<1/4 .    \tag{M4}
\]

Above a cut from (M2), write \(j=1,2,\ldots\) for the relative index \(N+j\) in the high space \(H\), and \(T=K|_H\). Partition these indices into consecutive blocks \(a\ge0\) of an integer width \(B\) to be fixed. On block \(a\) let the angle \(\theta_a\) increase in equal increments from \(\theta_0\) to \(\pi/2\) over \(W\) blocks and remain there. Use diagonal matrices \(U_0,V_0\) with entries \(u_j^*=\cos\theta_a,\ v_j^*=\sin\theta_a\). Their first component is supported on the \(WB\) primary indices \(H_*\). Use \(A^p\) with high indices for the high submatrix and set
\[
           B^p_{jk}=\frac{1-u_j^*u_k^*}{v_j^*v_k^*} A^p_{N+j,N+k}.
\]
Then \(U_0 A^p U_0+V_0 B^p V_0=A^p\) on \(H\). For observed \(p\) and each pair-space low \(i\le N\), write \(h_{pi}=(A^p_{i,N+j})_j\). Define a vector \(R_{pi}\) on the primary slots, extended by zero elsewhere, by
\[
 R_{pi,j}=
 \begin{cases}
    u_j^* h_{pi,j}/\sqrt{\pi_0},&i\le m,\\
    h_{pi,j}/(\sqrt{\pi_0}u_j^*),&i>m,\ 1\le j\le B,\\
    h_{pi,j},&i>m,\ B<j\le WB .
 \end{cases}
\]
Define \(z_{pi}=V_0^{-1}(h_{pi}-\sqrt{\pi_0}U_0 R_{pi})\). Thus \(z_{pi}=V_0h_{pi}\) for \(i\le m\), and for \(i>m\) it vanishes on \(1\le j\le B\). In particular, with constants independent of the widths and the cut,
\[
 \begin{split}
   \left(\sum_{p,i}|z_{pi,j}|^2\right)^{1/2}&\le C_2 a_{N,j},\\
   \sum_{p,i}\|z_{pi}\|^2&\le C_3(e^{-2cB}+e^{-2c(N-m)}).
 \end{split}                                                     \tag{M5}
\]
The second estimate uses (M1) on the first \(m\) input columns and the geometric sum of \(a_{N,j}^2\) beyond the first block.

## 3. Bounded groups and ordering them on a line

We construct an isometry \(Q\) from \(H\) to a countable orthogonal sum of finite groups, denoting its components by \(Q_g\). Each group is a coordinate restriction followed by diagonal weights and a real isometry. There is a diagonal multiplier tuple \(D_p\) on its rows with values in \((1+2\delta)C_f\), and a block diagonal symmetric \(S\ge0\), one block per group, with
\[
             SQ=QT,\quad\|S\|\le\|T\|,\qquad Q^*D_p Q=B^p.
                                                                  \tag{M6}
\]
Indeed for each group isometry \(O\) use the high heat diagonal on its selected coordinates conjugated to \(O T_{\rm selected} O^*\), zero on the unused perpendicular. Since the input weights are diagonal, this intertwines exactly. The construction only needs group sizes bounded after the integer parameters are fixed.

For the main groups use the following partition. For block number \(a=bT_0+k,\ 0\le k<T_0\), set
\[
            w(a)=\cos(\pi k/(2T_0))e_b+\sin(\pi k/(2T_0))e_{b+1}.
\]
Each coordinate of \(w\) is active on at most \(2T_0\) consecutive blocks. A group for that coordinate uses weights \(\sqrt{1-\delta}\,w_b(a)\) and a finite cubature isometry \(O_{zi}=\sqrt{\nu_z}\phi_i(y_z)\) integrating pair products on its selected indices and their products with each \(f_p\). Use \(f_p(y_z)/(1-\delta)\) for the diagonal values. The finite convex hull bound gives at most \(1+(m+1)(2T_0B)^2\) rows. The squared budget is \(1-\delta\) per index. The compression obtained is
\[
             \langle w(a),w(a')\rangle A^p_{N+j,N+k}
\]
for indices in blocks \(a,a'\).

The residual \(E^p\) to \(B^p\) vanishes on diagonal blocks. Its restriction to neighboring blocks has norm at most
\[
        \|f_p\|_\infty
        \left(\frac{(\pi/(2W))^2}{2\sin^2\theta_0}
                               +1-\cos(\pi/(2T_0))\right).
\]
This follows from the angle formula \(1-\cos(\theta_a-\theta_{a'})\), and the scalar block overlap above. For each adjacent pair and each \(p\), allocate weight squared \(\delta/(8m)\) on the union. Orthogonally diagonalize the symmetric off-diagonal interaction divided by this weight squared, using its eigenvalues as diagonal values only for probe \(p\). Choose \(W,T_0\) large enough to give diagonal magnitudes at most \(\kappa\). The total adjacent squared budget at each coordinate is at most \(\delta/4\).

For every remaining nonzero far pair \(j<k\) in each \(p\), use a two-coordinate group of weight squared \(|E^p_{jk}|/\kappa\) on the two endpoints and the same diagonalization of the symmetric off-diagonal interaction. The diagonal values are \(\pm\kappa\) on that probe. Here \(|E^p_{jk}|\le C_4\gamma_{N+j,N+k}\) and the index separation is greater than \(B\). By (M1), after increasing \(B\) the total far squared budget at each coordinate is at most \(\delta/4\). Fill any remaining budget by a singleton group with zero diagonal values. This proves (M6). No path length grows with \(N\) or the ordinal of a group.

For each group put
\[
                       t_g=\left(\sum_{p,i}\|Q_g z_{pi}\|^2\right)^{1/2}.
\]
Its positive decreasing rearrangement obeys
\[
              t_{(l)}\le C_5e^{-c_5 l},\qquad
               \sup_g t_g\le C_6(e^{-cB}+e^{-c(N-m)}),           \tag{M7}
\]
with constants independent of \(B,N\). The second assertion follows from (M5). For the first, any main, adjacent or singleton group whose least index is \(j\) costs at most \(C e^{-cj}\) by summing the tail of (M5). At most a fixed number of those groups can have that least index, independently of the width. Each far group costs at most \(C\sqrt{\gamma_{N+j,N+k}}(a_{N,j}+a_{N,k})\) by its weight. Use (M2) with at most \(m\) occurrences per pair and combine the two counting bounds.

Pack the positive list consecutively into cells \(k\ge1\) in groups of \(L\) entire summands per cell, for a fixed sufficiently large integer \(L\). Zero groups can go on the negative ray. Pad with inactive rows so that all nonroot cells have the same finite slot count. The first group in cell \(k\ge1\) has ordinal at least \(1+(k-1)L\). Interpolating the two inequalities (M7) by the geometric mean and taking \(c_5 L/2>\log(1/s)\) yields
\[
       \sup_{k\ne0}
         \frac{\left(\sum_{p,i}\|(Q z_{pi})_k\|^2\right)^{1/2}}{\sqrt{\pi_k}}
                 \le C_7(e^{-cB}+e^{-c(N-m)})^{1/2}.             \tag{M8}
\]
Here \((Q z_{pi})_k\) denotes the whole finite vector in the cell. The constants and this choice of \(L\) do not depend on \(B\). Thus one can now take \(B\) large and then select \(N\) large in the specified family so that the right side is as small as needed. The high transition \(S\) acts **within** each cell. No edges are required between the different positions at which an input eigenvector is copied.

Give the root the primary block with the true diagonal high heat entries, and the nonroot cells the groups above. With zero slots omitted, the high isometry is
\[
         \mathcal Q h=(U_0 h,Q V_0 h).
\]
It intertwines the restricted step with the indicated high transition \(\mathcal S\). The target high multiplier compression is obtained by using \(A^p\) on the primary slots and \(D_p\) elsewhere, by (M6) and the defining identity for \(B^p\).

## 4. Conditional realization with boundedly many rows per cell

Extend the low basis through this full energy cutoff by any invisible smooth eigenvectors. Use all these low labels in each cell, with their actual heat multipliers in the transition. For this paragraph denote the **total** number of nonconstant low labels by \(n_0\), retaining indices \(1,\ldots,N\) for the low pair-space members. Use a common finite positive cubature through third order on all low and primary eigenfunctions, also integrating \(u_l,u_l f_p\) from (M3). Use the low labels \(Y_i\) from [LF, Section 3](five_line_positive.md), with the same \(\sigma\). The noise products \(T_{pi}=V_p V_i-\delta_{pi}\) used below count each unordered pair once.

At the root use primary labels of the same form as the low labels, replacing their auxiliary variables by
\[
      V_* = F+(I-\Gamma)^{1/2}\omega,\qquad
      F=\sigma^{-3}\sum_{p,i}(R_{pi}-h_{pi}|_{H_*})\,T_{pi},
                     \qquad\Gamma=\mathbb E FF^{\mathsf T}.
\]
Here \(\omega\) consists of independent symmetric signs, and the sum uses only low pair-space indices. By (M4) the operator norm contribution to \(\Gamma\) from \(i>m\) is at most \(1/4\). Indeed the change for each probe is the common factor from (M4) times its multiplication block at \(1\le j\le B\). The contribution from the finitely many observed pairs is \(o(1)\) by (M1). Thus \(\|\Gamma\|\le1/2\) for large \(N\). These auxiliary variables, together with the low ones, are centered with identity covariance. By parity the auxiliary third moments involving one observed and two primary variables vanish. The third moments involving one observed, one low pair-space and one primary label become exactly \(R_{pi}\), by orthonormality of \(T_{pi}\). The smooth contribution is unchanged because \((1+3c_0\epsilon^2)/(1+\epsilon^2)^{3/2}=1\). This gives precisely the desired root high and cross entries. Third moments involving an unseen low input and a primary label need not be prescribed.

In a nonroot cell \(k\) define
\[
    d_{pi,k}=(Qz_{pi})_k/\sqrt{\pi_k},\qquad
    F_k=\sigma^{-2}\sum_{p,i} d_{pi,k}T_{pi},\qquad
                         \Gamma_k=\mathbb E F_kF_k^{\mathsf T}.
\]
Choose a fixed \(0<\zeta<1\) so small that \((1+2\delta)/(1-\zeta)<1+6\delta\). By (M8) take \(B\) and then \(N\) sufficiently large to have \(\|\Gamma_k\|\le\zeta/2\) for all \(k\ne0\). For every slot \(x\) in the cell write \(D(x)/(1-\zeta)=r_0\sum_l\alpha_{xl}v_l\) using (M3), with nonnegative coefficients summing to 1. Put
\[
   W_x=\frac{\mathbf1_{\mathcal A}}{\mathbb P(\mathcal A)}
                      \sum_l\alpha_{xl}\frac{u_l(y)}{\int u_l},
   \qquad \mathcal A=\{Z=+1,\ V_1=\cdots=V_m=0\}.
\]
These weights are nonnegative, uniformly bounded and of mean 1. Since the observed tuple is \(r_0 f(y)\) on this event, \(\mathbb E(Y_p W_x)=D_p(x)/(1-\zeta)\). Use the high labels
\[
     C_k=F_k+\left(\zeta I+(1-\zeta)\operatorname{diag}_x W_x
                                                -\Gamma_k\right)^{1/2}\omega_k .
\]
The root is positive definite and bounded by fixed constants. The extra signs \(\omega_k\) have identity covariance and are independent of the other outcomes. As in (L4), conditioning and parity give
\[
  \mathbb E C_k=0,\quad \mathbb E C_k C_k^{\mathsf T}=I,\quad
  \mathbb E Y_i C_k=0,\quad
  \mathbb E Y_pY_i C_k=d_{pi,k}\ (i\le N),\quad
  \mathbb E Y_p C_k C_k^{\mathsf T}=\operatorname{diag}_x D_p(x).
\]
The use of the whole covariance matrix, including the subtraction of \(\Gamma_k\), prevents spurious mixed entries between slots sharing a cell.

All nonroot high label norms are bounded by a polynomial in \(1+n_0\) because the slot count is fixed after the widths are fixed and \(\|F_k\|^2\le\|\Gamma_k\|\sum T_{pi}^2\). The same argument applies to the auxiliary primary vector at the root. The \(WB\) additional primary eigenfunctions need not be among the first \(n_0+WB\) ambient modes, so their unweighted values need not have a polynomial bound in the low cutoff energy \(E\). Their respective heat factors absorb their amplitudes. More precisely the estimate needed at the root is the weighted bound
\[
    \sum_{j\le WB} e^{-\tau\lambda_{N+j}}
                   |Y_{N+j}^{\rm primary}|^2
      \le C\sum_{j\le WB}e^{-\tau\lambda_{N+j}}\|\phi_{N+j}\|_\infty^2
                                   +C(1+n_0)e^{-\tau E}=o(1).
\]
The first sum is bounded by a smooth heat tail and the second uses polynomial ambient eigenvalue counting. This weighted argument avoids imposing any upper growth hypothesis on gaps in the pair-space spectrum. The nonroot high term is also \(o(1)\) since \(\|S\|\le e^{-\tau E}\).

## 5. Verification

Define the transition by the orthogonal sum of the mean motion, its copies weighted by the low heat multipliers, the normalized high action \(\mathcal S\), and zero on unused labels. The quotient check of LF applies to the mean and low terms. High entries occur only within a cell. At the root use the preceding weighted estimate and Cauchy–Schwarz between the two outcomes. At other cells use the norm estimate for \(S\) times the polynomial label bound. Divide by the corresponding positive mean holding probability, bounded below independently of \(E\). For one sufficiently large complete cutoff all allowed entries are strictly positive with a common probability floor. Pad the finite conditional laws with unused independent signs if needed to obtain equal cardinalities in the root and other cells. In the construction one may take a single common list of auxiliary signs long enough for the largest cell, ignoring unused ones. Thus consecutive placement as in LF gives the whole prescribed line lattice, with the required jumps, communication and cutoff.

Map the low pair-space functions to their labels and \(h\in H\) to its normalized high coefficients \(\mathcal Qh\) in the high labels. This gives an isometry intertwining the steps. The mixed tensor in counting coordinates is \((\sqrt{\pi_0}R_{pi},Qz_{pi})\). Its pullback by \(\mathcal Q^*\) is \(h_{pi}\), and for observed \(i\le m\) it equals \(\mathcal Q h_{pi}\) itself. Consequently observed pair products differ from their isometric images only by a vector in the kernel. This includes the projections on invisible low labels, which vanish because the products belong to \(\mathcal H\). The high-high compression was verified after (M8). The low-low entries are the smooth third moments. Grouping the outer pairs and compressing one middle letter proves all five-insertion identities at the original step. \(\square\)

## 6. An analytic example with noncompact compressed multiplication

Take the two-dimensional scalar factor of [LF, Section 5](five_line_positive.md), with \(0<c_*<\sqrt2-1\) in place of its parameter \(c\). Set \(\lambda=1+c_*\), choose its fiber sufficiently thin that all nonconstant fiber modes lie above \(2\lambda\), and take the product with a round two-sphere of radius \(\sqrt{2/\lambda}\). Use the complete cutoff through \(2\lambda\). On the scalar factor the second nonconstant radial energy is at least \(4/(1+c_*)>2\lambda\), by comparison of the weighted Neumann Rayleigh quotient with the ordinary one, since \(1/(1+c_*)\le w\le1\) and \(L\le\pi\). On the sphere the first two nonconstant energies are \(\lambda,3\lambda\). Thus the band is exactly
\[
              \langle1,f\rangle\otimes(\mathbb R1\oplus W_1),
\]
where \(W_1\) is the span of the three linear spherical harmonics. Its pair space is
\[
              (\mathcal E\oplus\mathbb R f)\otimes
                        (\mathbb R1\oplus W_1\oplus W_2).
\]
Here \(\mathcal E\) consists of reflection-even radial functions and \(W_2\) denotes degree-two spherical harmonics. Indeed products of the spherical letters span the displayed finite space. Products on the scalar side give \(1,f,f^2\). For each spherical eigenfunction factor the propagated powers of \(f^2\) recover its spectral projections on the scalar side. Hence they also recover the closed span of all \(\Delta^j f^2\), by spectral truncation. Together with 1 these contain every even polynomial in \(X\) by (L6) and the nonzero leading coefficient. Even polynomials are dense in \(\mathcal E\) by reflection and polynomial approximation. The reverse containment follows from parity.

In the scalar pair space the matrix of multiplication by \(f\) has entries only between its odd line and the even basis vectors. These entries decay exponentially in the radial index. To verify this, the coefficient norm (sum of absolute polynomial coefficients) of \(\Delta^j f^2\) is at most \(C^{j+1}((j+1)!)^2\) by (L6), since one application to degree \(k\) costs at most \(C'(k+1)^2\) and raises the degree by two. This also bounds the \(L^2\) norm. The radial eigenvalues grow quadratically in their index \(n\), so division by the eigenvalue to the \(j\)-th power gives exponential decay on choosing \(j\) a sufficiently small positive multiple of \(n\), rounded down. More precisely conjugation by \(\sqrt w\) gives a bounded smooth potential perturbation of the interval Neumann Laplacian, with the same Neumann endpoints because \(w'=0\) there. The radial eigenvalues are therefore \((n\pi/L)^2+O(1)\). Their eigenfunctions have alternating reflection parity by simplicity, symmetry and Sturm oscillation.

Order the tensor eigenbasis by increasing energy. The finite spherical shifts change the order of each radial block by a uniformly bounded number of slots, by the eigenvalue estimate just given. Multiplication by a spherical probe compresses to the identity on the radial pair space tensored with a fixed finite matrix, so has uniformly bounded bandwidth. It is noncompact because this finite matrix is nonzero. Multipliers with scalar factor \(f\) have entries only incident on a fixed finite set of odd radial slots, with exponential tails. This proves (M1). Above any sufficiently large cut only the uniformly banded spherical multipliers contribute to high-high entries, so the bounded-degree argument for (M2) applies there. Theorem LM gives every five-letter observation on a line at every fixed step. Four already need infinitely many sites by the infinite scalar square orbit. This analytic four-dimensional example is outside the compact-compression hypothesis of LF.
