# Unbounded probes on a line can realize arbitrary bounded fifth matrices on the high subspace

## 1. An obstruction to a universal regularity upgrade

For \(s>2\), \(0<b<1\), write \(\mathcal H_s(b)=H_s(\sqrt b)^2\) and \(S_s(b)=D_s(\sqrt b)^2\) as in [PFT](five_tails_psd.md). The first of these is the sharp lower bound on the top of the square after projecting off the unit and probe at critical moment \(2s\). Fix
\[
      5/2<s<3,\qquad \mathcal H_s(b)<\lambda<b .
\]
In particular for **every** point in the open unresolved interval
\[
           \mathcal H_3(b)<\lambda<S_{5/2}(b)                    \tag{U1}
\]
one can choose such an \(s\), by continuity. We construct examples inside (U1). The abstract fourth-order spectrum is compact and the fifth multiplication form has a bounded extension, even though the probe is unbounded in both signs.

**Theorem UC.** Fix these \(s,b,\lambda\), spacing \(a_0>0\), and a bound \(M>0\). There exist a positive number \(d\), a threshold \(t_*>0\), and positive upper bounds \(\epsilon_i\) for which the following statement holds. Choose any strictly decreasing positive sequence \(t_i<t_*\) tending to zero and any \(0<|c_i|\le\epsilon_i\). For **each** real bounded symmetric operator \(B\) on \(\ell^2(\mathbb N)\) with norm at most \(M\), one reversible positive semidefinite probability step on a separated line with bounded jumps has a real normalized eigenprobe \(Pg=bg\) and all the following properties.

1. Its spectral subspace at \([b,1]\) is exactly \(\langle1,g\rangle\), and its complementary top is exactly \(\lambda\). The probe belongs to \(L^p\) precisely for \(0<p<2s\). In particular all the five-letter words are absolutely integrable.
2. The pair space is the closed span of orthonormal eigenvectors
\[
                  1,\quad g,\quad v,\quad e_1,e_2,\ldots
\]
at multipliers \(1,b,\lambda,t_1,t_2,\ldots\), respectively. Here the pair space includes the unit and probe, as in [LA](five_line_analytic.md). For \(n\ge1\) one has
\[
                  P^n g^2=1+d\lambda^n v+\sum_i c_i t_i^n e_i . \tag{U2}
\]
3. On finite linear combinations of this basis, and also on all finite combinations of the actual propagated pairs, the bilinear form of multiplication by \(g\) is the bounded matrix
\[
                  \begin{pmatrix}
                       0&1&0&0\\
                       1&0&d&c^{\mathsf T}\\
                       0&d&0&0\\
                       0&c&0&B
                  \end{pmatrix}.                               \tag{U3}
\]
Thus the whole high-high block of the fifth form is arbitrary. The \(v\)-to-high entries are zero here. All words through four are independent of \(B\), and the reduced fifth matrix for delays \(i,j\ge1\) is
\[
        \langle P^i g^2,g P^j g^2\rangle
                   =\langle (t_k^i c_k)_k,\ B(t_k^j c_k)_k\rangle.
\]
4. The masses, observed probe, line positions and the positive probability floor on allowed edges may all be chosen in common for this entire ball of \(B\)'s. One may arrange \(\mathbb E g^3\ne0\) and make the square alone cyclic on this pair space by the variant in Section 6.

Only an abstract record is asserted. No smooth manifold realizing these data is assumed or deduced. In particular the \(c_i\) here can be very small, with the displayed construction using \(\epsilon_i\) of Gaussian order in the index. Even under the spectral bound in (U1), neither compactness of the square nor boundedness of the signed fifth form suffices for the local compression conclusion of F5. Section 7 makes this failure quantitative even after deleting spectral atoms.

For a different high matrix [UB](five_critical_blocks.md) removes the Gaussian-order restriction. [UG](five_critical_smooth.md) then calibrates all fourth data from a class of generic smooth four-manifolds. [UF](five_critical_finite.md) gives exact matching on every finite list by bounded finite lines for these abstract fifth forms, with a uniform moment exponent above five and no single bounded line for all the lists. The fifth form of the smooth source remains a separate question.

## 2. The two sign tails and the complementary top

Let \(\beta=\sqrt b,\ \zeta=\sqrt\lambda\). Choose \(0<h<\zeta\) small enough that
\[
             \frac{\zeta-h}{1-h}>H_s(\beta).
\]
There exists \(b_0\in(\beta,1)\) with \(H_s(b_0)=(\zeta-h)/(1-h)\), by the strictly increasing ratio \(H_s\) as a function of \(b_0\). This follows from (T1) since both defining ratios decrease in their argument \(t>0\). Choose \(r=e^t>1\) accordingly, \(\rho=r^{-2s},\ a=r^2,\ p=(1+\rho)^{-1}\). Use levels \(k\ge0\) of masses \(\pi_k=(1-\rho)\rho^k\). From [FT, Section 6](five_tails.md), let \(B_0\) be the birth-and-death transition with inward probability \(p(1-a^{-k})\), outward probability \(\rho p(1-a^{-k-1})\), and the balance on holding. Put
\[
   C_0=B_0-\operatorname{diag}\big(p(1-1/r)(1-\rho/r)a^{-k}\big),\quad
   B_1=h I+(1-h)B_0,\quad
   C_1=\chi\big(h I+(1-h)C_0\big),\quad
                 \chi=\frac{\beta}{h+(1-h)b_0}<1 .
\]
All entries of \(C_1\) lie between zero and \(\chi\) times the corresponding \(B_1\)-entries. Put
\[
       A=\mathbb E_\pi r^{2k},\qquad
       V^2=\operatorname{Var}_\pi(r^{2k}),\qquad
                         v_k=(r^{2k}-A)/V .
\]
Then \(B_1 v=\zeta v\) and \(C_1(r^k)=\beta r^k\). The norms on the remaining parts of these channels are bounded by \(\zeta\) and \(\chi\zeta\) respectively, after removing \(1\) from \(B_1\) and \(r^k\) from \(C_1\), by the absolute estimates of FT. Both removed eigenlines are simple. In particular \(C_1\) has the stated bound on its whole complement, irrespective of the signs of its spectrum. The observed probe below is \(g(k,z)=r^k Y(z)/\sqrt A\).

Choose \(0<\epsilon<1/4\) so small that \(\chi(1+\epsilon)<1\). In every cell use two independent symmetric signs \(X,H\) and a pair \(\xi\) of further independent symmetric signs. Set \(Y=X\sqrt{1+\epsilon H}\). At later stages specify a real vector \(\gamma_k\in\mathbb R^2\), \(\|\gamma_k\|\le1/4\), and a real symmetric \(2\times2\) matrix \(T_k\) of norm at most \(1/8\). Set
\[
     Z=\gamma_k H+
       (I-\gamma_k\gamma_k^{\mathsf T}+Y T_k)^{1/2}\xi .         \tag{U4}
\]
The covariance is uniformly positive definite. There are sixteen equally probable conditional outcomes at each level and \(|Z_j|\le3\). The labels \(1,Y,Z_1,Z_2\) are orthonormal. Conditioning on \(X,H\) verifies
\[
   \mathbb E Y^3=0,\quad \mathbb E Y^2 Z=\epsilon\gamma_k,\qquad
   \mathbb E YZZ^{\mathsf T}=T_k .                              \tag{U5}
\]
Indeed \(\mathbb E(ZZ^{\mathsf T}\mid X,H)=I+YT_k\).

Define a half step \(Q\) by \(B_1\) on cell means, \(C_1\) on the \(Y\) channel and a local diagonal action with entries in \([0,\sqrt{t_*}]\) on the two \(Z\) slots, with zero on everything else. Choose \(t_*<\lambda\) so small that \(18\sqrt{t_*}/h < (1-\chi(1+\epsilon))/2\). This direct sum is reversible, fixes 1 and is entrywise nonnegative. In fact dividing any allowed transition by the destination conditional probability times the mean-channel entry, the \(Y\) error from 1 has absolute value at most \(\chi(1+\epsilon)\). The remaining two terms arise only within a cell and have absolute sum at most \(18\sqrt{t_*}/h\). Thus there is a common strict margin. All mean-channel steps between consecutive levels have a positive probability floor, and so do all holds. Take \(P=Q^2\). Its spectrum and eigenvectors have the required properties in part 1 by the two channel bounds. The probe has exactly the stated moment range by the geometric masses. Number the sixteen outcomes consecutively on the half-line lattice \(a_0\mathbb N_0\). All positive transition probabilities have a uniform floor and the jumps of \(P\) span at most two cells. This is a positively separated subset of a line.

## 3. Isometric columns with different sizes at a pair of slots

Put \(\alpha=s-2\), so \(1/2<\alpha<1\). Choose \(D>0\) so that \(\sqrt A M /D^2\le1/8\). Choose an integer \(K\) so large that
\[
       D^2\sum_{k\ge K}\left(r^{-2\alpha k}
                          +r^{-2(1-\alpha)k}\right)\le1/4,
           \qquad (4/3)\sqrt A M r^{-K}\le 1/8 .
\]
For each \(1\le i\le j\) use the unique cell
\[
                    k_{ij}=K+j(j-1)/2+i-1 .
\]
At \(k=k_{ij}\) for \(i<j\), assign slot 1 to index \(i\), slot 2 to \(j\), with column amplitudes
\[
                  w_{ki}=D r^{-\alpha k},\qquad
                  w_{kj}=D r^{-(1-\alpha)k}.                   \tag{U6}
\]
At \(k_{ii}\) assign only slot 1 to \(i\), with the positive amplitude completing \(\sum_k w_{ki}^2=1\). This last amplitude is at least \(\sqrt{3/4}\). Set all unassigned amplitudes to zero. These choices are independent of the operator \(B\).

Give a slot assigned to \(i\) the half-step multiplier \(\sqrt{t_i}\), and define \(e_i\) on each such slot's cell by \(w_{ki} Z_{\rm slot}/\sqrt{\pi_k}\), zero when unassigned. The \(e_i\)'s are orthonormal by the distinct slots and (U5), and \(P e_i=t_i e_i\). Although a slot has just one multiplier, the same multiplier may occur in many cells.

At an assigned slot choose
\[
             \gamma_{k,\rm slot}
                =\frac{A c_i w_{ki}}{\epsilon\sqrt{\pi_k}r^{2k}}
                =\frac{A c_i w_{ki} r^{\alpha k}}
                          {\epsilon\sqrt{1-\rho}}.              \tag{U7}
\]
All unassigned slots have zero \(\gamma\) and zero multiplier. It suffices to require
\[
                       |c_i|\le\epsilon_i=\epsilon_* r^{-\alpha k_{ii}}
\]
for a common sufficiently small \(\epsilon_*>0\). Indeed when \(i\) is the smaller index in a pair, \(w_{ki}r^{\alpha k}=D\). When \(i\) is larger the product is \(D r^{(2\alpha-1)k}\) with \(k\le k_{ii}\) and \(2\alpha-1\le\alpha\). The singleton case is immediate as well. Thus (U7) obeys the required uniform covariance bound. The different exponents in (U6) are essential. One fixed low index can have non-negligible square coefficient at every later interaction. The newly introduced higher index has a much smaller coefficient and can carry the larger column amplitude.

The normalized counting coefficient of \(g^2\) at a slot of \(i\) is \(\sqrt{\pi_k}r^{2k}\epsilon\gamma_{k,\rm slot}/A=c_i w_{ki}\). The mean projection is \(r^{2k}/A=1+(V/A)v_k\) and the \(Y\) projection is zero. All other components are killed. This proves (U2) with \(d=V/A\). Every \(t_i\) and \(\lambda\) occurs because the coefficients are nonzero. The projections onto these distinct eigenvalues are in the closed span of the strictly positive powers of the square by spectral calculus. Together with the unit and probe this proves the pair-space assertion.

## 4. Prescribing the signed fifth form

For \(i<j\) set
\[
                T_{k_{ij}}=\frac{\sqrt A B_{ij}}{D^2}
                          \begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
At the singleton \(k=k_{ii}\) use the diagonal matrix with entries \(\sqrt A B_{ii}/(r^k w_{ki}^2),0\). On the initial unused cells take \(T_k=0\). The uniform bounds on \(T_k\) hold by the choices of \(D,K\). Distinct columns meet at precisely their one pair cell, and
\[
                    \int g e_i e_j\,d\pi
               =\frac{r^{k_{ij}}}{\sqrt A}
                      w_{k_{ij},i}w_{k_{ij},j}
                         (T_{k_{ij}})_{12}=B_{ij}.
\]
Here and below \(d\pi\) on sites includes the conditional law. For a diagonal entry the other cells contribute zero by (U5). Absolute integrability on the diagonal follows from \(\sum_{k>k_{ii}}r^k w_{ki}^2<\infty\) since \(2\alpha>1\). The finitely many earlier cells cause no divergence. The entries against \(1,g,v\) follow from (U5) and the projections of \(g^2\). In particular \(\int g v e_i=0\) by conditional orthogonality, and \(\int g v^2=0\) by centering. This proves (U3) on finite linear combinations. The actual multiplication operator need not map those vectors into \(L^2\).

For the actual propagated pairs one must also justify the infinite series in the fifth pairing. At every site the partial high sums in (U2) involve at most two active slots. By (U7) and \(0<t_i<1\) they are bounded pointwise by a constant times \(r^{2k}\), including before convergence. Thus the absolute products with the middle \(g\) and a second such pair are dominated by \(C r^{5k}\), integrable since \(2s>5\). The same argument for mixed pair and finite-basis entries uses Cauchy–Schwarz in \(|g|\,d\pi\), since the high partial sums converge in that weighted \(L^2\). Dominated convergence and boundedness of the matrix on the right of (U3) prove equality of the forms on the specified span. In (U2) the mean and \(v\) sectors have zero mutual compression, giving the formula for the fifth matrix. The step, isometry and pair-space basis may vary with \(B\), but the site masses, geometry, probe and all four-insertion data do not. This proves parts 1–3.

## 5. The spatial tails of the transported vectors

None of the designated pair-space high eigenvectors \(e_i\) gives a square-integrable triple \(g e_i\). Indeed the cells \(k_{ij}\) for \(j>i\) contribute at least a constant times \(r^{2(1-\alpha)k_{ij}}\) each to its squared norm since \(|Y|\) is bounded below. The full chain also has individual slot eigenvectors with finite support at those multipliers. The forms of the positive and negative parts of \(g\) cannot both be bounded on the pair space, as the singleton of \(e_i\) has
\[
              \int |g|\,e_i^2\,d\pi\ \ge C r^{k_{ii}} .
\]
Their difference is bounded by (U3), so each is unbounded. Thus both conclusions predicted by [FC](five_tails_sign.md) for any evasion of its absolute bound occur here. Each fixed \(e_i\), in contrast, does have finite quadratic value in the absolute form. Control of individual diagonal entries without a uniform bound is insufficient.

## 6. A nonzero cubic

Fix a sufficiently small real \(m\ne0\). Keep \(H\) a symmetric sign but replace the independent sign \(X\) by a centered unit-variance two-point variable \(X_k\), independent of \(H,\xi\), with
\[
          \mathbb E X_k^3=
              \frac{m\sqrt A\,r^{-k}}{\mathbb E(1+\epsilon H)^{3/2}} .
\]
Indeed the centered law at \(z,-1/z\), \(z>0\), has variance one and third moment \(z-1/z\). The parameters here stay uniformly close to 1 as \(m\to0\). Then \(Y=X_k\sqrt{1+\epsilon H}\) retains zero mean, unit variance, \(\mathbb E YH=0\), \(\mathbb E Y^2H=\epsilon\) and the strict positivity margin, with the displayed choice of \(t_*\) and small enough \(m\). The sixteen probabilities remain bounded below, and (U5) only changes in the value \(\mathbb E Y^3=m\sqrt A r^{-k}\). In particular (U7) stays valid. The \(Y\) projection of \(g^2\) is now precisely \(mg\). Add \(mb^n g\) in (U2) and replace the \(gg\) entry of (U3) by \(m\). All other entries of (U3) persist. This proves the asserted cubic variant with one fixed law of the probe for the whole ball of \(B\)'s. In this variant every eigenline in the pair space, including that of \(g\), is present in the propagated square alone. \(\square\)

## 7. Why removal of a few spectral atoms or a finite-rank correction is insufficient

Choose the sequence \(t_j=t_* e^{-j^2}\) and take
\[
                        B_{ij}=\frac{\delta}{ij(i+j)}
\]
for sufficiently small \(\delta>0\), a bounded Hilbert–Schmidt matrix. Choose all \(c_i\ne0\) under (U7), and if desired a nonzero cubic. The following conclusion uses only the high coordinates.

**Corollary UC1.** Let \(S\subset\mathbb N\) be any retained index set with
\[
           \limsup_{N\to\infty}
                 \frac{|S\cap[1,N]|}{\log N}=\infty .           \tag{U8}
\]
Even after adding an arbitrary fixed bounded finite-rank matrix to \(B|_{S\times S}\), its columns on \(S\) cannot have the line localization property in the proof of [LA](five_line_analytic.md). In particular the original record through five insertions has no bounded-probe line comparison with a gap. This remains an obstruction if one attempts to restore that localization simply by discarding finitely many eigenvalues, or all but any set satisfying (U8).

For precision the localization property being contradicted is the following. There is a fixed integer \(r_0\) such that for any fixed finite list of row indices \(i_1,\ldots,i_l\in S\), one can approximate their column vectors \(v_j=(B_{i_a j})_{a=1}^l\), with the finite-rank correction included, to uniform error \(C e^{-cR}\) at columns \(j\in S\). Apart from \(O(R)\) exceptional values of \(t_j\), the approximating vectors belong to \(\operatorname{ran}H_R(t_j)\) for one \(l\times r_0\) polynomial matrix of degree \(O(R)\). Constants can depend on the row list. The Schur argument of LA gives exactly this property for bounded line comparisons: each fixed input eigenline is extracted from a positive propagated square by a spectral filter, its spatial tail is exponentially small, and multiplication is bounded. Recovering the entries of the same intrinsic matrix in such a comparison uses only the dense pair Gram and fifth form. Thus the argument applies also to an abstract record with (U2)–(U3). It requires no smooth source.

To prove failure, denote the rank of the correction by \(d_0\) and choose \(l>r_0+d_0\) fixed distinct row indices in \(S\). For any \(l\) distinct column indices \(j_1,\ldots,j_l\le N\), the uncorrected matrix has determinant of absolute value
\[
       \delta^l
       \frac{\prod_{a<a'}|i_a-i_{a'}|\prod_{b<b'}|j_b-j_{b'}|}
            {\prod_a i_a\prod_b j_b\prod_{a,b}(i_a+j_b)}
                   \ge c_l N^{-l^2-l}.
\]
This is the Cauchy determinant with diagonal scalings. It follows also by clearing the denominators in the determinant, factoring the two alternating products and determining the constant by successive residues at \(i_a=-j_a\). The uncorrected least singular value is thus \(\ge c'_l N^{-l^2-l}\), using the uniform norm bound.

Take \(R=\lceil C_l\log N\rceil\) so large that the approximation error is \(o(N^{-l^2-l})\). Set \(D=(l^2+l+2)\log N\). Discard indices \(j\le 2D\). Consecutive remaining log multipliers are separated by more than \(2D\), so the groups of \(l\) successive remaining indices have this separation as well. By (U8) there are more groups than the \(O(R)\) exceptional spectral values and the \(O(R)\) switches of the upper envelope of the wedge coefficients, along a subsequence. As in LA, on some whole group the polynomial column spaces are within \(O(e^{-D})\) in projection norm of one fixed space of dimension at most \(r_0\). If the generic rank is zero this space is simply zero.

Choose a unit vector orthogonal both to that space and to the range of the finite-rank correction restricted to the selected rows. Such a vector exists by the choice of \(l\). Its pairing with every column on this group has size \(O(e^{-D})+O(e^{-cR})\), since the corrected and approximating column norms are bounded. It annihilates the correction, giving the same estimate on the uncorrected columns, contrary to the least singular value. This proves UC1. \(\square\)

The conclusion isolates the need for **more** information than a compact square orbit, the scalar top of that orbit, bounded signed fifth form and \(L^{5+\epsilon}\) probe control. Smooth generic fourth data impose additional coefficient information which this example does not meet. In particular, the Gaussian-order restriction on the \(c_i\) is incompatible with the generic lower bounds of [FW](five_lower_windows.md). There is no conclusion here about the existence of an unbounded line comparison for a prescribed generic smooth source.
