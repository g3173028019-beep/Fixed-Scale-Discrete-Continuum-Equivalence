# Five observations in dimension four with several independent heat times

## 1. Result

**Theorem MD.** Fix a closed connected smooth Riemannian manifold of dimension \(d\le4\) with probability volume. Fix a complete finite Laplace band through \(\Lambda\) containing nonconstants and a finite nonempty list of positive heat times of rational rank \(r\ge2\). All stationary words through **five** insertions at arbitrary strictly positive mixed gaps admit a common reversible realization on the entire lattice
\[
                                  a\mathbb Z^{r+2}
\]
at any given spacing \(a>0\). The probability masses, unital band isometry and support bound are common to the list. Each transition is positive semidefinite, has the entire required cutoff, assigns positive probability to every loop and nearest-neighbor pair, and has a common positive floor on positive entries. No global commutation on hidden vectors is required or claimed.

In particular this improves the bound \(2(r+1)\) of [FMU](five_mixed_upper.md) to \(r+2\) in dimension four for the common mixed protocol. Together with [Theorem J](five_joint.md), the sharp universal dimension through five for smooth four-manifolds is **exactly \(r+2\)** for every \(r\ge4\). There is even one four-manifold and one point-separating complete band attaining this lower bound for the lists specified in J, and for almost every list of each such length. This refers to the worst case over sources and lists. The examples of [FM4](five_mixed_active.md) have minimum \(r+1\) at the same smooth dimension. For \(r=1\), [FP](five_max_plane.md) gives the sharp universal dimension two by taking positive integer powers of one step. For \(r=2,3\), MD supplies an upper bound, while a matching obstruction does not follow from the scale argument of J.

The proof combines [the radial construction](mixed_device_radial.md) with [the two-index fold DF](mixed_device_fold.md). A ball of dimension \(r\) replaces the product of \(r\) scalar paths. There is one radial direction with slow decay. The \(r-1\) angular labels have exponential decay. The remaining index is a row coordinate on which the fifth multiplication is prescribed. At radial depth \(m\) a shifted version of this row coordinate can be controlled by approximating heat multipliers on just the high energies still active at that depth. This variable-width estimate permits the two-index fold into three coordinates. The total is \(3+(r-1)\).

## 2. Reduction and parameters

By the elementary simplex argument of [FMU Section 1](five_mixed_upper.md) choose \(r\) positive generator times \(2\sigma_1,\ldots,2\sigma_r\) such that every listed time satisfies \(t=2\sum_a k_a\sigma_a\) for some \(k_a\in\mathbb N_0\). We reserve \(\sigma_a\) for the half-generator times throughout. Briefly, in rational coordinates for the given time span, normalize the finitely many positive vectors onto the affine hyperplane where the time functional equals one. Enclose them strictly in a simplex of normalized positive rational directions, by rational approximation of the vertices. The unnormalized directions form a rational basis and give positive rational coefficients. Clear denominators by dividing each basis vector by one common integer. Construct the auxiliary steps at times \(\sigma_a\). For a listed sum use \(k_a\) copies of each auxiliary step, then multiply by the adjoint product as in Section 7. This avoids any need for commutation on the entire atomic space.

Use [FE](five_max.md) Sections 2–3 with the finitely many half-generator times, the minimum heat density over those times, the absolute heat bound at the smallest of them and the minimum of their cutoff multipliers in the reference motion. All the angles and conditional moment requirements in FE are independent of time. Take its auxiliary dyadic cutoff \(R\), low index set \(I\), finite primary set \(I_*\), complementary high space \(H\) and masks \(U_0,V_0\). Write
\[
            \mathcal Z=\{z_{pi}:p\le m_0,\ i\in I\},\qquad
                                q=m_0|I|,
\]
where \(m_0\) is the number of nonconstant observed modes, to distinguish it from the radial index \(m\). The norms of the vectors in \(\mathcal Z\) are \(O_L(R^{-L})\) for every \(L>0\), uniformly in the family, by summing (FE8). On the high space use the enumeration of [the radial construction](mixed_device_radial.md), starting afresh at \(i=1\). Then (D1) holds by Weyl counting in \(d\le4\).

We need an isometry \(Q\) of \(H\) into counting slots, symmetric positive semidefinite motions \(S_a\) intertwining \(K_{\sigma_a}|_H\), and common diagonal tuples of multipliers \(D_p\) realizing
\[
                  Q^*D_p Q=B^p,\qquad
              B^p=V_0^{-1}(A^p-U_0 A^p U_0)V_0^{-1},
                    \qquad A^p=\Pi_H M_{f_p}|_H.               \tag{MD1}
\]
The slot tuples are required to lie in \((1+2\delta)\mathcal C\), with \(\mathcal C=\operatorname{conv} f(Y)\) and \(\delta\) as in FE. We also need uniformly polynomial slot counts per lattice cell, neighbor propagation, \(\|S_a\|\) exponentially small in \(R\), and
\[
             \sup_{x\ne0,\ z\in\mathcal Z}
                 \|(Qz)_x\|/\sqrt{\pi_x}=O_L(R^{-L})
                                     \qquad(L>0),                \tag{MD2}
\]
where \(\pi\) is the common cell motion's stationary probability from FE in dimension \(r+2\). These are precisely the high-space requirements for FE Sections 7–8.

### The finite alphabet

Choose \(\kappa>0\) with \(\pm\kappa e_p\in\mathcal C\) and FE's finite alphabet \(g_\alpha\in(1+\delta/4)\mathcal C\) with convex hull containing \(\mathcal C\). The tuple \(A^p\) has a representation by positive semidefinite effects \(G_\alpha\) summing to \(I\), with \(\sum_\alpha (g_\alpha)_pG_\alpha=A^p\). Indeed compress the multiplication operators of measurable barycentric coefficients of \(f\) in the alphabet. One may take the first simplex from a fixed finite list of affinely independent subsets containing \(f(y)\) and calculate its barycentric coordinates there.

The neighboring-block differences of \(B^p-A^p\) have norm at most \(M_p(\pi/(2W))^2/(2\sin^2\theta_0)\), the single diagonal blocks vanish, and the remaining matrix has Hilbert–Schmidt norm tending to zero, by (FE2)–(FE6). Thus we can make \(\|B^p-A^p\|\) as small as desired by taking a sufficiently large fixed \(W\), then sufficiently large \(R\).

Let \(B_0\) be the size of the enlarged alphabet consisting of \(g_\alpha/(1-\delta/2)\) and \(\pm\kappa e_p\). These tuples all belong to \((1+2\delta)\mathcal C\). Choose the integer \(B\) of (D2) sufficiently large in terms of \(B_0\), as specified in Section 3. Then choose the radial parameters \(\alpha,\epsilon\) of (D9)–(D12), first \(\alpha\) sufficiently small and next \(\epsilon\) sufficiently small. The resulting diagonal terminal normalization \(F=\operatorname{diag}(F_i)\) from (D8) satisfies \(\|F^{-1}\|\) arbitrarily close to one uniformly at large \(R\). Choose so that
\[
             Z_p=F^{-1} B^p F^{-1}-A^p,\qquad
                              \|Z_p\|\le\delta\kappa/(2m_0).
\]
The following \(B_0\) effects, indexed in their listed order by \(b\), are positive semidefinite:
\[
              (1-\delta/2)G_\alpha,\qquad
                 \frac{\delta}{4m_0}I\ \pm\frac{Z_p}{2\kappa}.
\]
Denote them by \(H_b\). They sum to \(I\), and summing against each enlarged alphabet coordinate gives \(F^{-1} B^p F^{-1}\). This part uses the same finite alphabet argument as FMU Section 4.1.

## 3. An isometry adapted to heat packets

For dyadic time scales \(s_j=(\sigma_*/2)2^j,\ j\ge0\), use the following list of vectors in the high coordinates:
\[
   e_i\quad(i\ge1),\qquad Fz\quad(z\in\mathcal Z),\qquad
   \left(F_i z_i\,\lambda_i^k e^{-(3/2)s_j\lambda_i}\right)_i
                      \quad (z\in\mathcal Z,\ j,k\ge0).
\]
Here \(e_i\) denotes the coordinate vector and \(\sigma_*=\min_a\sigma_a\). The vectors in the last family are square summable because the heat powers are positive. Give the first family score \(i/q\), the second score one, and the last score \(2^{j/2}(k+1)\). Order all vectors by nondecreasing score, breaking ties arbitrarily. For \(T\ge1\), the number of items of score at most \(T\) is at most
\[
                C q T,\qquad C=2+(1-2^{-1/2})^{-1}.
\]
The list is locally finite, and its span is dense because of the coordinate vectors.

For each effect \(H_b\), apply \(H_b^{1/2}\) to the list and take orthonormal coordinates of its closed range adapted to successive spans, skipping dependencies. The result is an operator \(O_b\) with \(O_b^*O_b=H_b\), using zero padding if necessary. Interleave equally numbered rows of the \(O_b\)'s to form an isometry \(O:\ell^2(\mathbb N)\to\ell^2(\mathbb N)\), where indices begin at one. With a fixed \(B\ge2+B_0\lceil C\rceil\) this gives the bounds
\[
 \begin{split}
   O e_i &: \quad u\le B(i+q),\\
   O Fz &: \quad u\le Bq,\\
   O\left(F_i z_i\lambda_i^k e^{-(3/2)s_j\lambda_i}\right)_i
                     &: \quad u\le B q\,2^{j/2}(k+1).
 \end{split}                                                      \tag{MD3}
\]
The inequalities refer to the row support. They require only the sizes of the lists, not any conditioning of their Gram–Schmidt procedure. Using the corresponding alphabet value on each terminal row realizes (MD1) at the eventual terminal map \(O F\).

### Elimination and the moving row

Eliminate each successive column \(i\) of \(O\) by adjacent-row rotations from the bottom upwards. Only rows through \(B(q+i)\) are needed, since prior columns have smaller support bounds. Give the rotation acting on rows \(u-1,u\), \(u>i\), the time
\[
                     t(i,u)=Bq+(B+2)i-u+1 .
\]
Within columns order is preserved. Across columns a tie or reversal requires \(u'-u\ge(B+2)(i'-i)\) when \(i'>i\), so only disjoint rotations change order. Each layer \(G_m\) of the resulting schedule is finite, since \(t(i,u)\ge2i+1\). For every \(i\), by depth
\[
                            L_i=Bq+(B+1)i
\]
the \(i\)-th column is isolated as a signed coordinate at \(i\), and all later rotations fix its row. Indeed all rotations of columns through \(i\) have been executed by \(L_i\). Subsequent columns do not touch those rows, and reordering disjoint rotations preserves the finite elimination. For rigor one can truncate the column list far enough to include all operations through a given time. The finite reordered schedule through \(L_i\) is then the actual one, and inverting its remaining layers fixes the isolated column.

Set \(W_m=G_m\cdots G_1\) with \(W_0=I\). At radial level \(m\) remove the ended slots and recenter the rows by
\[
              d(m)=\#\{i:L_i<m\},\qquad u'=u-d(m)\ge1 .
\]
The point of choosing exactly these ending depths is the following bound:
\[
  \text{If }y\text{ is supported through }p,\ \text{then }W_m y
       \text{ on active slots is supported in }u'\le C_B(p+q).   \tag{MD4}
\]
To reach a row \(u>p\) some chain of matrix entries must cross from row \(j-1\) to \(j\) for every \(p<j\le u\), in increasing time order at the first crossings. The column numbers at successive such crossings strictly increase, because the recorded times decrease with row number in a fixed column and in any earlier column. At the final first crossing the column number is therefore at least \(u-p\). The time is at least \(Bq+(B+1)u-(B+2)p+1\). This bounds \(u-d(m)\) by a fixed multiple of \(1+p\). The case \(u\le p\) is immediate. In particular (MD4) holds even for vectors that may have components in the removed rows before restriction.

## 4. Simultaneous local motions

Use one copy of the finite matrices \(J_{a,i}\) of (D10) for each high input \(i\). Send its unit vector to its own normalized evaluation vector \(F_i e(x_i)\). Add the infinite uncorrected matrices \(J_a\) of (D8) tensored with \(\mathcal D=(\operatorname{ran}O)^\perp\), with zero input there. For each radial level \(m\) and each angular label \((\ell,\nu)\), the current coordinates consist of the active input indices \(L_i\ge m\) and one copy of \(\mathcal D\). Change them unitarily to the active rows \(u>d(m)\) by
\[
                             (x,w)\longmapsto W_m(Ox+w).
\]
Here the vector \(x\) is zero on ended indices. This map has precisely the stated range, because the excluded columns of the isometry \(W_m O\) are already isolated on the ended indices. This proves unitarity even when \(O\) has proper range. Let \(J'_a\) be the conjugated symmetric matrices and \(Q\) the transformed input embedding. The terminal map at \(m=0\) is exactly \(O F\), since the constant polynomial is one and it is the only slot per input at that level. Put the common diagonal tuples there as in Section 3, and zero on all other levels. Thus \(Q^*Q=I\) and (MD1) holds.

All \(J'_a\) have a common finite propagation bound in the raw indices \((u',m,\ell_r,\ldots,\ell_2)\), with the bounded multiplicities of the angular labels. For the terms of the infinite recurrence at a fixed radial level the coefficient on the row indices is scalar, so the common change of basis has no effect. For the couplings between consecutive levels it is scalar on the continuing indices. In the new coordinates it becomes a scalar times the restriction of the layer \(G_{m+1}\), because any index lost on passing from \(m\) to \(m+1\) was isolated at \(m\). The boundary corrections (D10) are confined to the individual ended-at-\(m\) input, which is a signed coordinate there. Hence all changes in the original row \(u\), radial index \(m\) and individual angular indices are at most one. In the recentered index \(u'\) the bound is two since \(d(m)\) increases by at most one.

By the common eigenvector equations of the radial device, \(J'_a Q=Q\operatorname{diag}(x_{a,i})\) and \(\|J'_a\|\le2\). Set
\[
                       S_a=\eta^2 (J'_a)^2 .
\]
It is positive semidefinite, of norm at most \(4\eta^2\), with at most twice the preceding displacement bounds. By (D2) its eigenvalue on input \(i\) is \(\eta^2 x_{a,i}^2=e^{-\sigma_a\lambda_i}\), so \(S_a Q=Q K_{\sigma_a}|_H\). The possible failure of joint commutation on hidden vectors will be immaterial.

## 5. Localization from the lower energy still present

We prove the uniform estimate for each prescribed \(z\in\mathcal Z\) and each active slot
\[
 |(Qz)_{u',m,\ell,\nu}|\ \le\ C\|z\|
      \exp\left[-c\Big(\sqrt{1+m+y}
                       +y^{2/3}(1+m+y)^{1/6}+\ell\Big)\right],
                   \qquad y=u'/q .                              \tag{MD5}
\]
This estimate is what lets the radial and row indices share three spatial coordinates.

Fix a row of the matrix \(W_m O\) at original index \(u=u'+d(m)\). Its norm as a functional on the inputs is at most one. Its columns can contribute only if \(L_i\ge m\). By (MD3)–(MD4) they also require \(u'\le C_B(i+q)\). Therefore at every contributing column,
\[
                   R+\sqrt i\ \ge\ c'\sqrt{1+m+y}.               \tag{MD6}
\]
Indeed \(q\le C_0R^2\), and both \(m\) and \(u'\) are \(O_B(i+q)\) there. All cancellations of functions of the full input list by this row remain valid on its active support, since ended columns vanish on it.

The coefficient of this slot is the row applied to the sequence \(F_i z_i\) times the polynomial (D8) evaluated at \(x_i\). The constant term occurs only at \(\ell=0\), where it is \(p_m\). Its contribution is supported in \(u'\le C_B' q\) by (MD3)–(MD4) and is bounded by \(|p_m|\|z\|\), proving (MD5) for that term. For the remaining monomials put \(b=|{\bf a}|\ge\max(1,\ell)\) and \(s=s_{\bf a}=\sum_j a_j\sigma_j/2\). We must estimate the row on
\[
                     F_i z_i\,c_{\bf a}\eta^{-b}e^{-s\lambda_i}.
\]
If \(y\) is bounded, (D12) and (MD6) already suffice. For large \(y\) select the scale \(s_j\le s<2s_j\). Use the approximation
\[
 e^{-(3/2)s_j\lambda}
              \sum_{k=0}^{K_j-1}\frac{[-(s-(3/2)s_j)\lambda]^k}{k!},
         \qquad K_j=\left\lfloor c_2 y\,2^{-j/2}\right\rfloor ,
\]
where \(c_2>0\) is a sufficiently small fixed number. A zero value of \(K_j\) means the zero approximation. Each retained term on multiplication by \(F_i z_i\) has zero value against the row, since its recentered support is bounded by \(C_B q(1+2^{j/2}K_j)\) by (MD3)–(MD4). Take \(c_2\) small enough and use this argument only above a sufficiently large fixed \(y\).

For nonnegative \(\lambda\), the approximation error satisfies
\[
 \begin{split}
   e^{-(3/2)s_j\lambda}
            \sum_{k\ge K_j}\frac{(|s-(3/2)s_j|\lambda)^k}{k!}
      &\le 2^{-K_j} e^{-(3/2)s_j\lambda+2|s-(3/2)s_j|\lambda}\\
      &\le 2^{-K_j}e^{-s\lambda/4}.
 \end{split}
\]
Here \(s_j\) is comparable to \(b\), with constants depending only on the generators. Thus \(2^{-K_j}\le 2e^{-c_3 y/\sqrt b}\). For each degree \(b\) the remaining coordinate sequence has norm at most
\[
         2\|z\| \exp[-c_4\{y/\sqrt b+b\sqrt{1+m+y}\}],
\]
by (D12), (MD6) and \(F_i\le1\). This bound uses (D12) pointwise in the input index before multiplying by the square-summable sequence \(z_i\). It incurs no factor from the number of contributing columns. Since for \(H'>0\)
\[
                  y/\sqrt b+bH'\ \ge\ c_5 y^{2/3}(H')^{1/3},
\]
we may spend half of the exponent on this inequality with \(H'=\sqrt{1+m+y}\). Summing the other half over \(b\ge\max(1,\ell)\) gives the remaining \(\sqrt{1+m+y}+\ell\) decay and proves (MD5).

## 6. Lattice placement

Write \(u_0=\lfloor(u'-1)/q\rfloor\). Apply [DF](mixed_device_fold.md) to \((u_0,m)\) and append the \(r-1\) angular indices \((\ell_r,\ldots,\ell_2)\). This gives \(r+2\) integer coordinates. Before grouping, a lattice point represents at most \(Cq\) distinct slots, counting the final angular multiplicity two. All steps \(S_a\) have uniformly bounded displacement there. The maximum angular label is \(\ell\), and the first three coordinates have radius bounded by a constant times the expression in (MD5), by (D13).

Divide all coordinates by one large fixed integer \(M\), take floors and translate the first coordinate by one. The original first coordinate is nonnegative by (D14), so the root is unused. Taking \(M\) larger than the common displacement bound makes every step a sup-distance-one motion on cells, with a uniformly polynomial number \(O(qM^{r+2})\) of slots per cell. The mean motion in dimension \(r+2\) from FE has \(\pi_x^{-1/2}\le C e^{C'\|x\|_\infty}\) with constants independent of \(M,R\). Choose \(M\) so large that the exponent cost after scaling uses at most half the decay exponent in (MD5). Thus
\[
              \sup_x\|(Qz)_x\|/\sqrt{\pi_x}
                              \le C\sqrt q\,\|z\|
                                  \quad(z\in\mathcal Z).
\]
The fixed loss and polynomial factor are absorbed by the rapid high tails in (FE8). This is (MD2). Pad unused slots by zero motions and zero multiplier values.

## 7. Conditional laws and the given mixed words

The low and primary angles and all prescribed cross vectors in Section 2 are independent of the chosen generator. The needed properties (MD1)–(MD2) and \(\|S_a\|\le4e^{-\sigma_*R/32}\) now hold. Use [FE Sections 7–8](five_max.md) with these common conditional laws. For each \(a\), take the common mean motion, its low copies scaled by \(e^{-\sigma_a\lambda_i}\), a diagonal primary motion with the same multipliers on its own indices, \(S_a\) in the secondary coordinates and zero elsewhere. The finite probability construction and its operator identities depend only on the common orthonormal labels, the multiplier compression and the scaled cross coefficients. For clarity, (FE7) identifies the normalized cross vector of two observed factors exactly with its isometric image and identifies the cross vector for one arbitrary low input after compression. Equation (MD1) gives the high-high entries. Thus on one common isometry \(U\) the resulting half-generator steps \(P_a\) satisfy
\[
       P_a U=U K_{\sigma_a},\qquad
       (Uf)(Ug)-U(fg)\in\bigcap_a\ker P_a\quad(f,g\in V),\qquad
                       U^* M_{Uf}U=M_f\quad(f\in V).
\]
The common heat minimum over the half-generator times controls the low perturbation, and the high contribution to the normalized transition density is bounded by a polynomial in \(R\) times \(e^{-\sigma_* R/32}\) divided by the fixed mean edge floor. One sufficiently large finite \(R\) ensures stochasticity, strict cutoff bounds, positive transition floors and the full nearest-neighbor lattice placement of FE.

For any listed time \(t=2\sum_a k_a\sigma_a>0\), take \(D\) to be a product of \(k_a\) copies of \(P_a\) for each \(a\), in any fixed order. Each \(P_a\) is self-adjoint and preserves the smooth image. Consequently \(DU=D^*U=U K_{t/2}\). The actual listed step is \(D^*D\), which is stochastic, reversible and positive semidefinite, satisfies \(D^*D\,U=U K_t\), and kills the pair defect since \(D\) has a first applied factor. Each \(P_a\) preserves the orthogonal complement of \(UV\) with norm strictly below \(e^{-\sigma_a\Lambda}\). The product estimate bounds the norm of \(D\) there strictly below \(e^{-t\Lambda/2}\), hence that of \(D^*D\) strictly below \(e^{-t\Lambda}\). The finite list, loops and uniform nonzero floors give the remaining support assertions. Every mixed gap is a nonempty composition, so the two inward propagations kill the defects of the outer pairs. The common compression then gives all fifth words, and padding by units gives shorter ones. This proves MD. \(\square\)

## 8. Finite diagnostics

For the radial construction I tested \(r=2,3,4\) at \(L=5\). The radial measure used the first 17 Jacobi slots with \(\alpha=0.1,\ \epsilon=0.35\) and the finite path form, preserving the moments needed for the displayed matrices. Radial orthogonal polynomials were obtained by weighted QR. I formed the angular coordinate blocks with equally spaced circle quadrature and successive Gegenbauer quadratures, then used the degree recursion (D10) at radius \(0.019\). The axis direction in each case was the angular quadrature node one-third of the way through the list rounded down, indexing from zero. The dimensions were 36, 91 and 196. Before the correction the maximum coordinate-equation residual ranged from \(0.088\) to \(0.093\). After it, the maximum residual in the eigenvector, squared-motion and symmetry equations was below \(1.4\cdot10^{-14}\). Every entry above \(10^{-10}\) had at most unit displacement in each radial and angular label.

I also evaluated (D14) on \(0\le u<1250,\ 0\le m<900\), finding maximum fibre 16 and maximum neighbor displacement four. On 300,000 further sampled pairs at each of three scales \(10^5,10^9,10^{12}\) the maximum observed displacement was again at most four. These are diagnostics of the finite formulas. No numerical bound on all fibres or on all displacements is asserted from them. The infinite estimates follow from the analytic proofs.

## 9. A dimension-dependent version

**Corollary MDh.** For integer \(h\ge2\), if \(d\le 2h\), then \(n=r+h\) suffices for the same mixed five-insertion protocol. In particular the sufficient excess above the rational rank is independent of the number of times. The four-dimensional proof is the \(h=2\) case.

Retain the proof with the following replacements. In (D1) use \(\lambda_i\ge c_0(R+i^{1/h})\), \(q\le C_0R^h\). Use the radial profile \(p_j=\epsilon e^{-\alpha j^{1/h}}\) at \(j>0\). All estimates (D3)–(D8) are unchanged. The growth of \(\log\delta_m^{-1}\) is at most \(2\alpha(m+1)^{1/h}+O(\log(m+2))+O_\epsilon(1)\), and \(L_i^{1/h}\le C(R+i^{1/h})\). Thus (D9)–(D12) hold with \(i^{1/h}\) replacing \(\sqrt i\). The sum of the squared radial profile is still finite. The rows and the angular coupling are independent of this change.

In (MD6) replace both square roots by \(h\)-th roots. The approximation error is bounded per degree by
\[
        2\|z\|\exp[-c\{y/\sqrt b+b(1+m+y)^{1/h}\}] .
\]
The same minimization and the constant-term argument give exponential decay with exponent proportional to
\[
           (1+m+y)^{1/h}+ y^{2/3}(1+m+y)^{1/(3h)}+\ell .
\]
Now use (D15) from [the extended fold](mixed_device_fold.md) for the row and radial pair, with \(h+1\) coordinates, and retain the \(r-1\) angular coordinates. Every remaining argument is identical, including the polynomial upper bound on slot counts since \(h\) is fixed. This proves MDh. For \(h=1\), one instead has the sharper existing [FMU](five_mixed_upper.md) construction at \(n=r+1\), which even retains global commutation.
