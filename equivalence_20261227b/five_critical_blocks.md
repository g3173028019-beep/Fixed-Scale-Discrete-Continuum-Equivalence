# Failure of line localization with arbitrary small square tails

The counterexample [UC](five_critical.md) prescribes an entire bounded high-high fifth matrix but uses very rapidly decreasing coefficients of the square. We now keep completely arbitrary nonzero coefficients in a small \(\ell^2\) ball. The loss of line localization still occurs. The fifth matrix will be selected as part of the construction.

## 1. Statement

**Theorem UB.** Under the hypotheses on \(s,b,\lambda\) of [UC](five_critical.md), fix the spacing. There are constants \(t_*,c_*>0\) such that for every strictly decreasing sequence \(0<t_i<t_*\) tending to zero and every real \(c\in\ell^2(\mathbb N)\) with \(c_i\ne0\) and \(\|c\|_2<c_*\), one can realize (U2)–(U3) for a suitable compact symmetric \(B\) on a line with exactly the same conclusions on the critical exponent \(2s\), complementary top \(\lambda\), bounded jumps and probability floor. An optional small nonzero cubic again gives cyclicity of the square alone. For this choice of \(B\), no bounded-probe line model with a gap can have the same data through five. In the precise sense of UC1 no finite-rank correction or deletion of finitely many spectral lines restores the polynomial range approximation.

In particular this failure can occur for \(t_i=t_0 e^{-a\sqrt i}\) with any sufficiently small \(t_0>0\), \(a>0\), and even for the coefficient magnitudes and multipliers of a sufficiently high simple-spectrum tail of a smooth first-probe square, provided all selected coefficients are nonzero. We only prescribe the tail and the top residual multiplier. The remaining low coefficients and the particular signed fifth matrix of a specified smooth source are not covered by that assertion.

## 2. An infinite Jacobi channel and finite copies

Retain the mean and first-label channels of UC, the geometric masses, \(r>1\), \(\alpha=s-2\in(1/2,1)\), the amplitude \(g=r^k Y/\sqrt A\), and the conditional law (U4), now with **three** high slots \(Z_0,Z_1,Z_2\) instead of two. Use three independent auxiliary signs. With \(\|\gamma_k\|\le1/4,\ \|T_k\|\le1/8\), all identities in (U5) persist, and \(\|Z\|\le4\). The cubic modification also persists. The slots operate in normalized counting coordinates, meaning that the coefficients of a site function \(v\) at level \(k\) are \(\sqrt{\pi_k}\mathbb E_k(Zv)\). A symmetric counting-coordinate action \(\mathcal S\) on the three slots may connect adjacent and equal levels. The contribution to the normalized transition quotient is
\[
              \frac{ Z(k)^{\mathsf T}\mathcal S_{kl}Z(l)}
                         {\sqrt{\pi_k/\pi_l}(B_1)_{kl}} .
\]
The denominator has a positive uniform lower bound on these edges by the formulas in UC. Thus if \(\|\mathcal S\|\le\sqrt{t_*}\) with \(t_*<\lambda\) sufficiently small, all required positivity margins persist. The full half step is again squared.

Use the high abstract basis \(\delta_i\) in \(\ell^2(\mathbb N)\), with diagonal half heat \(T=\operatorname{diag}(\sqrt{t_i})\). Partition the indices into fixed input indices \(a_i=2i-1\) and the remaining even indices. We define an isometry \(J\) from this space to the high slots, satisfying
\[
               \mathcal S J=JT,\qquad
               \|(Jc)_k\|\le C r^{-\alpha k}\|c\| .             \tag{B1}
\]
The counting coordinates of the actual eigenvectors \(e_i\) in (U2)–(U3) are \(J\delta_i\).

Choose successive nonoverlapping intervals of levels of lengths \(L\), starting at \(K\), with \(K\to\infty\). For each interval designate a positive integer \(l\), with every fixed \(l\) recurring infinitely, and choose \(L\) a multiple of \(16l\). Make the lengths grow at least geometrically, and take \(L\) so large compared with \(K\) that
\[
                   (1-\alpha)k-\alpha K\ \ge\ 0
                  \qquad (K+L/8\le k<K+L).                    \tag{B2}
\]
Begin far enough out that \(\sum_{k\ge K_{\rm first}} r^{-2\alpha k}\le1/4\). These intervals and their lengths are selected before any spectral indices are assigned.

For the interval of length \(L\), select a fresh set \(I\) of \(L\) even spectral indices, in increasing order, whose successive \(\log t_i\) have gaps greater than \(L\). This is possible since \(t_i\to0\). Use a real orthogonal matrix \(O\) carrying \(c|_I\) to \(\|c|_I\|\delta_1\) and making \(OT|_I O^{\mathsf T}\) tridiagonal. Here and below this notation means conjugating the restricted diagonal. Take the successive orthogonal differences of the spans of powers of this diagonal applied to \(c|_I\). Simplicity and nonzero entries make each increment one-dimensional by the Vandermonde determinant.

On slot 1 in this interval use that tridiagonal action and define
\[
                         (Jx)_{\rm block,1}=r^{-\alpha K}O x|_I .
\]
On some of the last \(7L/8\) levels, to be specified in Section 3, assign slot 2 to an input index \(a_i\), \(1\le i\le l\). Give that slot diagonal action \(\sqrt{t_{a_i}}\) and set \((Jx)_{k,2}=r^{-\alpha k}x_{a_i}\). All unassigned slots of types 1 or 2 have zero action and zero input. Contributions so far to \(J^*J\) are diagonal and each at most \(1/4\), since the sets \(I\) are disjoint and avoid all inputs. Use a diagonal matrix \(D\) with positive entries to fill the remaining **squared** budget, so \(D^2\) is identity minus those contributions.

On slot 0 along the whole ray put the Jacobi representation of \(T\) generated by \(Dc\). Explicitly Gram–Schmidt applied to the powers of \(T\) on \(Dc\) gives a complete orthonormal sequence. Indeed a vector annihilating those powers defines a finite signed spectral measure annihilating all polynomials, hence zero. Denote by \(O_0\) the orthogonal map to these coordinates. Use \(O_0 T O_0^*\) on slot 0 and set \((Jx)_{\bullet,0}=O_0 Dx\). The resulting \(\mathcal S\) has the asserted norm, \(J\) is isometric and all three channel types intertwine. The image of \(c\) is supported only at the first coordinate of each Jacobi channel and the assigned slot-2 coordinates, giving (B1). To realize the high projection of \(g^2\), take
\[
             \gamma_k=\frac{A r^{\alpha k}}{\epsilon\sqrt{1-\rho}}
                                                    (Jc)_k .
\]
By (B1) the required covariance bound holds for sufficiently small \(c_*\). The same verification as (U7) now gives the entire high projection of the square exactly as \(Jc\), with no other component in any active channel.

## 3. Many test matrices using only orthogonality

The following selection uses no condition number estimate on the Jacobi change of basis. Split the \(L\) columns of \(O\) into consecutive batches of \(4l\) in the selected spectral order. Initially allow the last \(7L/8\) rows. Choose \(L/(16l)\) different batches and in each one a set of \(l\) columns and \(l\) fresh allowed rows so that the selected minor has determinant of absolute value at least \(c_l L^{-l/2}\) for some \(c_l>0\) independent of \(L,O\). Remove a batch once used and remove the chosen rows.

To see this, at each stage at least \(3L/4\) columns remain in complete batches and at most \(3L/16\) rows have been removed or forbidden. By orthogonality the total squared column norm lost to those rows is at most \(3L/16\). Some remaining batch therefore has restricted squared Frobenius norm at least \(3l\). Its singular values are at most 1, so at least \(l\) of them are at least \(1/\sqrt2\). Otherwise their squared sum would be at most \((l-1)+(3l+1)/2<3l\). The sum of squared order-\(l\) minors is at least \(2^{-l}\), by the exterior-power norm formula, while there are at most \(L^l\binom{4l}{l}\) minors. This proves the selection.

On the \(l\) selected rows of each batch assign the \(l\) input indices \(a_1,\ldots,a_l\) bijectively to slot 2. Let \(i(k)\) denote the input ordinal at such a row. Choose signs \(\sigma_k\) so that the \(l\times L\) matrix
\[
              W_{ij}=\frac{\xi}{L}\sum_{k:i(k)=i}\sigma_k O_{k j}
                              \qquad (j\in I)
\]
has at least \(2^{-l}L/(16l)\) of the designated column minors of determinant at least \(c_l \xi^l L^{-3l/2}\) in absolute value. Here \(O_{kj}\) denotes the row at the actual level \(k\) and the column of spectral index \(j\), and \(\xi>0\) is fixed. Indeed take independent signs temporarily. Conditional on all except the \(l\) signs assigned to one batch, the determinant of that batch's designated columns has a multilinear coefficient at the product of the \(l\) free signs equal up to sign to \((\xi/L)^l\) times the selected minor of \(O\). Its maximum absolute value is at least the absolute coefficient by the uniform sign average. Thus probability at least \(2^{-l}\) suffices for each batch separately. Expected count gives the claimed simultaneous choice, even though different batches need not behave independently.

The matrix \(W\) has norm at most \(\xi/\sqrt L\) since it is a scaled disjoint-row sum followed by an orthogonal matrix. Use all these blocks as interactions from the even target coordinates in \(I\) to the odd inputs, together with their transposes. Their symmetric sum \(B\) converges in norm to a compact operator by geometric growth of the lengths. The block \(W\) is exactly its restriction to the indicated rows and columns since the target sets are disjoint. Each designated good minor has least singular value at least \(c'_l L^{-3l/2}\), using the uniform norm bound. For each fixed \(l\) this happens on linearly many groups of columns in \(L\), with successive log-multiplier gaps greater than \(L\).

## 4. Realizing the chosen operator and checking the forms

At a selected row \(k\) in the block starting at \(K\), take \(T_k\) in (U4) to have its only nonzero entries between slots 1 and 2, both equal to
\[
          \frac{\sqrt A\,\xi}{L}\sigma_k r^{\alpha K-(1-\alpha)k}.
\]
Take zero matrices elsewhere. By (B2) the norms are at most \(1/8\) if \(\xi\) is fixed sufficiently small. In counting coordinates the local fifth interaction between these slots now contributes
\[
     \frac{r^k}{\sqrt A} r^{-\alpha K} r^{-\alpha k}
                   (T_k)_{12}\, O_{k j}
                  =\frac{\xi}{L}\sigma_k O_{k j}.
\]
Thus the full high-high matrix is exactly \(B\), and the remaining entries are those of (U3), with the optional cubic as stated in UC.

Here are convergence details for the unbounded form. On slot 0, each fixed eigenvector of the compact tridiagonal operator \(S_0=O_0TO_0^*\) at a positive multiplier \(\nu\) has tails decreasing faster than every fixed geometric rate. With \(P_{\ge n}\) denoting projection onto the ray from \(n\), its coordinate vector \(w\) satisfies
\[
            \|P_{\ge n}w\|\le \nu^{-1}\|P_{\ge n}S_0\|
                                      \|P_{\ge n-1}w\|.
\]
The factor tends to zero by compactness. Thus this slot contributes finite norm in the measure \(|g|d\pi\) for every fixed basis vector. On slot 1 any fixed target eigenvector occurs in at most one finite block, and on slot 2 the inputs have finite weighted norm by \(2\alpha>1\) as in UC. The propagated pairs are in that same weighted space because \(g\in L^{5+\epsilon'}\) for some \(\epsilon'>0\). The integrated high-high form on basis vectors and on actual pair states is therefore absolutely defined. Per cell its conditional integral uses only the indicated entries of \(T_k\), after (U5). Grouping by entire finite blocks is legitimate by absolute integrability. On each block these grouped entries are exactly \(W\) and its transpose compressed onto the indicated coordinates of the two abstract vectors. Summing these identities uses the operator norm convergence just proved. In particular no extra density assumption in the multiplication graph norm is needed. The entries against the mean and first-channel vectors also follow from their conditional identities. This proves the claimed fifth form.

For the obstruction take any putative localized polynomial approximation as in [UC1](five_critical.md), after a fixed finite-rank correction if desired. For a proposed range rank \(r_0\) choose \(l>r_0+\operatorname{rank}(\text{correction})\). Use the first \(l\) odd inputs and blocks of this fixed \(l\) with \(L\to\infty\). Set \(R=\lceil C_l\log L\rceil\) so the claimed exponential errors are \(o(L^{-3l/2})\), and use projection accuracy \(O(e^{-D})\) with \(D=(2l+2)\log L\). By the envelope argument of [LA](five_line_analytic.md), \(O(\log L)\) exceptional multipliers and switches cannot cover the linearly many successful groups. Their log intervals are separated by more than \(L>2D\). On a remaining group choose a unit perpendicular to the fixed approximating plane and the range of the correction on the inputs. This contradicts the least singular value bound just as in UC1.

After deleting a fixed finite set of spectral atoms, choose \(l\) large enough to leave more than \(r_0+\operatorname{rank}(\text{correction})\) of the input rows. Restricting each well-conditioned square array to those rows retains its lower bound on the norm of any unit linear combination of rows, by filling the omitted coefficients with zeros. All sufficiently late blocks avoid the deleted target indices. This proves UB. \(\square\)

## 5. Scope

The proof groups the high coefficient vector into many orthogonal representations of the same compact diagonal. Each copy has a short **initial support for the square**, even though its individual eigenvectors have no such common support. This is why an arbitrarily slow \(\ell^2\) tail of the square alone does not prevent the counterexample. The line obstruction for this abstract record is detected on fixed eigenline inputs, whose extraction is legitimate in any competing bounded model. The present unbounded model need not have the corresponding localization.

The compact operator \(B\) chosen here is specialized. Its construction does not identify the high matrix of a smooth first eigenfunction, which need not be compact and has many additional relations. The parameter \(d\) in (U2) is fixed by the geometric component used in the construction. Thus UB resolves a proposed universal route to the last interval in PFT negatively, while leaving the full generic smooth comparison in that interval open.

[UG](five_critical_smooth.md) varies \(d\) and the low spectrum to match entire generic smooth fourth records. [UF, Section 6](five_critical_finite.md) also removes the compactness feature of this particular high matrix, preserving the obstruction with nonzero entries throughout that high matrix and a prescribed compact essential spectrum.
