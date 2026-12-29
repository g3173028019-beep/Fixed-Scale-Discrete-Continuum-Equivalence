# A two-component observed multiplier resolves the triaxial resonances

This completes [TF](homogeneous_tilt.md). Keeping a two-dimensional auxiliary vector while applying the actual observed words gives a change of basis with a square-root factor. This factor cannot be rational when the quadratic form has three different eigenvalues.

**Theorem TX.** In the positive definite left-invariant family
\[
 \Delta=Q(J)+H J_{\mathbf b}+cH^2,\qquad
             \begin{pmatrix}A&-\mathbf b/2\\
                        -\mathbf b^\top/2&c\end{pmatrix}>0 ,
\]
on \(SU(2)\times S^1\), take \(Q\) the symmetrized quadratic with real symmetric matrix \(A\), \(H=-\mathrm i\partial_\theta\), and \(\mathbf b\ne0\). Use a complete separating finite band containing the circle phases, arbitrary lengths and strictly positive integer gaps at any one fixed heat time \(\tau>0\). If \(A\) has three distinct eigenvalues and \(\mathbf b\) is not a principal direction, every reversible atomic comparison with bounded representatives has exponential lower growth of the supremum of support-ball sizes. Thus no separated Euclidean placement with bounded jumps exists in finite dimension.

Together with TF4, [the axial theorem](universal_max_axes.md) and the commuting construction of [G](universal_growth.md), the conclusion for every nonzero coupling is as follows. Finite-dimensional placement is possible exactly when \(A\) is invariant under all rotations about \(\mathbf b\). In that case dimension five suffices. For axisymmetric \(A\) with unequal axial and transverse entries, the nonparallel obstruction follows from the axial proof with the two nonscalar coefficients rescaled, as in its Section 7. In that application the group coefficients at frequency zero mentioned there are needed only to ensure full reach. Here this follows from separation, and the circle shifts themselves are assumed observed. No such inference of band membership from separation is needed. This conclusion does not address zero coupling, and the two-component resonant proof uses the defining representation of the simply connected group.

## 1. The remaining parameters

Use (F2), writing the coefficient of \(Z^2\) there as \(A_0\) to distinguish it from the full matrix \(A\), and \(b=|\mathbf b|>0\). Assume (F3) fails. For \(\alpha>0\) the logarithmic differential in (F4) then has only simple poles with integral residues. It is regular at infinity. It is the logarithmic derivative of a rational function, by taking the corresponding powers of the linear factors and comparing at infinity. Thus \(P\) in (F4) is rational.

In positively oriented principal coordinates write the eigenvalues as \(a,a+u,a+u+v\), with \(a,u,v>0\), and \(D_*=u+v\). Denote the components of \(\mathbf b\) there by \(b_1,b_2,b_3\). We claim
\[
              b_2=0,\qquad |b_1|\ge\sqrt{uD_*},\qquad
                  |b_3|\ge\sqrt{vD_*},\qquad b\ge D_* .         \tag{X1}
\]

For \(\alpha>0\), the four zeros of \(D\) in (F3) correspond to the four null rays where the Casimir and the quadratic both vanish. In the coordinates \(N,M,Z\) of the aligned frame the rays have representatives \((1,-w^2,w)\), and \(D(w)\) is that quadratic. A ray with \(N=0\) is impossible since the coefficient of \(M^2\) is nonzero. In principal Cartesian coordinates representatives are
\[
                 n=(\sqrt v,\ \eta\mathrm i\sqrt{D_*},\
                                 \sigma\sqrt u),\qquad
                      \eta,\sigma\in\{1,-1\}.
\]
All four are distinct. The leading commutator vector with \(Q\) on these rays equals \(\kappa n\), where \(\kappa=-2\sigma\eta\sqrt{uvD_*}\). To check this discard the scalar Casimir and use \(Q=-uJ_1^2+vJ_3^2\). Its three leading commutators on \(n\) are \(2\mathrm i v n_2 n_3,-2\mathrm i(u+v)n_1 n_3,2\mathrm i u n_1 n_2\). In the other frame the leading commutator with \(N\) at \(N=1\) is \(q_Z-2w q_M=D'(w)\), using the commutative quadratic in the coordinates \(N,M,Z\). By homogeneity this equals \(\kappa/N(n)\) after normalizing the representative. The residues of (F4) are therefore
\[
            \frac{b w}{D'(w)}
            =\frac{\mathbf b\cdot n}{\kappa}
            =-\sigma\eta\frac{b_1}{2\sqrt{uD_*}}
               -\eta\frac{b_3}{2\sqrt{vD_*}}
               -\mathrm i\sigma\frac{b_2}{2\sqrt{uv}} .
\]
Integrality gives \(b_2=0\), and the sums and differences of the two real fractions are integers. Neither component can vanish since the direction is nonprincipal. This gives (X1).

For \(\alpha=0\) the transverse plane has scalar restriction of \(A\), necessarily the middle eigenvalue by interlacing. For the form \(\operatorname{diag}(-u,0,v)\) this plane is totally isotropic and contains the middle axis, since projecting to the other two coordinates gives at most a line. Elementary orthogonality gives \(b_1^2/b^2=u/D_*,\ b_3^2/b^2=v/D_*\). In (F2) the principal gap is \(\sqrt{A_0^2+16\gamma^2}=D_*\), by diagonalization of the \(x,z\) block after choosing \(\gamma>0\) real. Failure of (F3) gives \(b\ge D_*\), as required.

## 2. A unitary matrix of measured functions

Put \(A'=A-\mathbf b\mathbf b^{\mathsf T}/(4c)>0\), and let \(h\) be a nonnegative integer nearest to \(b/(4c)\). In the frame with \(J_{\mathbf b}=b Z\), spin \(1/2\) has a pair of ground modes at right weights \(\delta=\pm1/2\) and circle frequencies \(-2h\delta\), of energy
\[
                 E_*=\operatorname{tr}(A')/4+
                            c\operatorname{dist}(b/(4c),\mathbb Z)^2 .
\]
Indeed the quadratic is \(Q_{A'}+c(H+bZ/(2c))^2\).

We claim the band contains these modes, with every left index. If \(E_*\le c\) this follows from inclusion of the circle phases and the complete cutoff. Otherwise write \(L_1\le L_2\le L_3\) for the eigenvalues of \(A'\). For half-odd-integral spin \(j\ge3/2\),
\[
       Q_{A'}\ \ge\ \operatorname{tr}(A')/4 + L_2(j-1/2).
\]
Indeed every principal \(J_i^2\ge1/4\) on such a spin, and the sum of the two excess squares in directions 2 and 3 is at least \(j(j+1)-j^2-1/2\). If \(L_2\ge c/4\) this excludes lower energies than \(E_*\). Separation requires some half-odd-integral spin, since integer spins identify the two central translates. It remains to rule out \(L_2<c/4\) when \(E_*>c\). Restriction to \(\mathbf b^\perp\) gives \(a\le L_2\) by the min-max principle. Positivity at the first principal coordinate and (X1) imply \(u^2\le uD_*\le b_1^2<4ac<c^2\). Consequently
\[
       \operatorname{tr}(A')=3a+u+D_*-b^2/(4c)
                    \le3a+u+D_*-D_*^2/(4c)<11c/4,
\]
using \(D_*-D_*^2/(4c)\le c\). This contradicts \(E_*>c\).

Thus the four entries of the unitary matrix
\[
         C(g,\theta)=\rho_{1/2}(g)\operatorname{diag}
                            (e^{-2\mathrm i h\delta\theta})_{\delta=\pm1/2}
\]
and their conjugates belong to the complexified observed space. This argument does not assume that both columns at a common circle frequency were observed.

## 3. Two flags on a product spin

Work with two copies of the reached space. The operators \(\mathcal A=K\otimes I_2\) and \(\mathcal B=C^*\mathcal A C\) give the available letters
\[
                          \mathcal A,\qquad \mathcal B\mathcal A
\]
at costs one and two. Indeed every entry of the second is a sum of products \(M_{\bar f}K M_g K\) of measured letters. Constant coordinate projections in the auxiliary space cost zero, since they only take linear combinations of the two output vectors. By [U1](universal_max.md), words in these operators on \(h_y\otimes e_\delta\) have rank at most \(2|B_R(y)|\) at total cost \(R\). The observed band separates, so as in TF3 the reached space is the full Hilbert space. Here \(h_y\) is the evaluation row of the isometry forced by the comparison.

Fix integer spin \(j\ge1\), one left index, and a large integer \(s\). At auxiliary index \(\delta\) take the circle frequency \(s+2h\delta\) on the spin-\(j\) coefficient. This gives a block identified with \(V_j\otimes\mathbb C^2\). Let \(S_x,S_y,S_z\) denote the spin-\(1/2\) matrices in the aligned frame and use \(S_\pm=S_x\pm\mathrm i S_y\). On the block:
\[
\begin{split}
 \mathcal A|_\delta
   &=\exp\big[-\tau\big(Q_{\rm full}(J)+(s+2h\delta)b Z+
                                      c(s+2h\delta)^2\big)\big],\\
 \mathcal B
   &=\exp\big[-\tau\big(Q_{\rm full}(J+S)+s b(Z+S_z)+cs^2\big)\big].
\end{split}                                                        \tag{X2}
\]
Here \(Q_{\rm full}\) restores the removed Casimir term. In fact applying \(C\) to the indicated basis functions puts them at common frequency \(s\) and inserts the second defining representation beside \(\rho_j(g)\). Right differentiation therefore acts on the product vector by \(J+S\). Applying \(C^*\) undoes this change. The operators in (X2) are self-adjoint, so the block and its complement are invariant. The two coordinate projections also reduce it.

Use indices \(i=0,\ldots,2j\) for \(Z=-j+i\) and signs \(\pm\) for \(\delta=\pm1/2\). Give \((i,-)\) grade \(i\) and \((i,+)\) grade \(i+1\), the total weight shifted by \(j+1/2\). In \(\mathcal A\)-eigenbasis coordinates, with separate frames \(V_{s+2h\delta}\) from TF, put
\[
              P_k=\operatorname{span}\{e_{i,\delta}:
                                     \text{grade}<k\},
                 \qquad 1\le k\le 2j+1 .
\]
Its dimension is \(2k-1\). Within either sign the \(\mathcal A\) eigenvalues have successive ratios \(O_j(e^{-\tau b s})\). We do not compare their orders between signs.

For \(\mathcal B\) take the frame \(V_s^{\rm tot}\) obtained by diagonalizing the nonscalar pencil in each of the two total spins \(j\pm1/2\), using the near-identity eigenframes of TF in those irreducibles. Conjugate that direct sum back to the product coordinates by the fixed Clebsch–Gordan change. The resulting unitary tends to the identity. It carries each total weight space to the corresponding spectral cluster, since the original scalar Casimir commutes with this frame. Every eigenvalue in grade \(k\) divided by any in grade \(k-1\) is \(O_j(e^{-\tau b s})\), as the cluster slopes differ by \(b\) after removing the circle scalar. Define
\[
            T_s=\left(\bigoplus_{\delta=\pm1/2}
                        V_{s+2h\delta}^*\right)V_s^{\rm tot},
                         \qquad Q_k=T_s P_k .
\]
Thus \(Q_k\) is an actual \(\mathcal B\)-spectral subspace in \(\mathcal A\)-coordinates. All these frames and transitions are analytic in \(1/s\) near zero. For the adjoints this refers to the analytic continuation of the real-parameter formula.

## 4. The relative frame has a nonrational scalar factor

Use the scaling \(D_s=s^Z\otimes I_2\), acting on the first spin only. We will prove that, after the fixed diagonal rescaling making \(N\) a unit shift, the limit of \(D_s T_s D_s^{-1}\) is multiplication by
\[
                   T(\zeta)=d(\zeta) R(\zeta)
             \quad\text{modulo }\zeta^{2j+1},                    \tag{X3}
\]
where \(R\) is a two-by-two rational matrix invertible at zero, the scalar \(d\) is nonrational with rational logarithmic derivative, and the germs are independent of \(j\). Both diagonal entries of \(T\) have constant term one and nonzero linear coefficient.

### 4.1. Nonzero \(\alpha\)

First replace each \(V_{s+2h\delta}\) in \(T_s\) by the common \(V_s\). The resulting relative matrix is denoted \(T_s^0\). We justify the existence of its scaled limit. Use the universal near-identity diagonalization by successive factors \(\exp(\epsilon^a L_a)\), \(\epsilon=1/s\), described in TF, Section 4. The generators have degree at most \(a+1\) in the spin variables and are skew-adjoint at real parameters. The same construction in total spin is precisely substitution of \(J+S\) for \(J\) because the displacement components are taken with respect to total \(Z+S_z\). The Casimir part does not enter. The choice of phases in these finite Taylor constructions is immaterial: the order-one generators have zero diagonal in each irreducible. Therefore relative to the true frames with positive diagonal in those irreducibles the residual diagonal phases start at order two. In the product coordinates such a phase change on the total side preserves each grade, so it changes \(i\) by at most one. After the scaling its difference from the identity is still \(O(1/s)\). One can take the Taylor approximants through any fixed order larger than \(2j+2\), suppressing the remaining errors after scaling.

In the relative product of these two constructions, the coefficient of order \(a\) has degree at most \(a\) in the first spin, allowing matrix coefficients on the auxiliary spin. Indeed the update by the next pair of exponential factors is generated on a relative matrix \(X\) by
\[
      X\longmapsto [X,L_k(J)]+X\big(L_k(J+S)-L_k(J)\big),
\]
at order \(k\). The first term increases degree by at most \(k\) since \(L_k(J)\) is scalar on the auxiliary space. The second increases it by at most \(k\) since the leading pure first-spin terms cancel. This proves the assertion by induction starting from \(I\). Scaling retains just displacement \(a\) at that order, a constant matrix times \(N^a\). The constants are universal by the spin commutator algebra. Denote the resulting two-by-two series by \(T^0\), with \(T^0(0)=I\). As in TF, identities of all formal coefficients can be checked at arbitrarily large fixed spins before truncating.

Write \(U,V,W,w,D(w)\) as in TF, Section 4, so that \(V=-Uw^2,\ W=Uw,\ w=-\alpha\zeta/b\) and \(U/\zeta=\alpha/D(w)\). The total frame commutes with the total Casimir. Subtract the two scalar Casimirs and divide the identity for its conjugation by \(s\). The mixed Casimir term is \(NS_-+MS_++2ZS_z\), so
\[
             T^0\,\zeta S_-\, (T^0)^{-1}
                         = U S_-+V S_++2W S_z .                  \tag{X4}
\]
Similarly conjugate the nonscalar total pencil by the common first-spin frame, scale and divide by \(s\). Its unperturbed part tends to \(b Z+b S_z\), and the mixed quadratic terms converge to
\[
                     C_0=q_U S_++q_V S_-+q_W S_z ,
\]
where \(q\) is the commutative quadratic evaluated at \((U,V,W)\). Its pure auxiliary quadratic part tends to zero. On the other side, conjugating first by the total frame gives a diagonal matrix in total-spin coordinates, with leading part \(b(Z+S_z)\) and order \(1/s\) correction after division. That correction preserves grades, and **its displacement-one part in the first spin may survive the scaling**. We compute it explicitly.

The nonscalar part \(Q\) of (F2) has diagonal \(A_0 Z^2\) in every irreducible. Hence the order \(1/s\) term of the diagonalized nonscalar pencil after division is exactly \(A_0(Z+S_z)^2/s\), diagonal also in the product basis. The potentially dangerous Casimir term has already been removed from both pencils and commutes with their own frames. All further errors are \(O(s^{-2})\) within grades and are suppressed after scaling. Therefore, with \(\partial=\zeta\,d/d\zeta\),
\[
                 b\partial T^0=b[T^0,S_z]-C_0 T^0 .              \tag{X5}
\]
Trace after right multiplication by \((T^0)^{-1}\) shows \(\det T^0=1\), by the constant term and tracelessness of \(C_0\).

In the order \(+,-\) for the auxiliary spin, put \(d=T^0_{--}\). Equation (X4) gives \(d^2=U/\zeta=\alpha/D(w)\) and \(T^0_{+-}=wd\). The determinant then gives
\[
         T^0=d\begin{pmatrix}
                 D(w)/\alpha+w x&w\\ x&1
              \end{pmatrix},\qquad x=T^0_{-+}/d .
\]
Subtract the two lower-row equations of (X5) in the quotient rule for \(x\). This yields
\[
              (\partial-1)x=-\frac{q_V}{b d^2}
                              =-\frac{2\zeta}{b}(\bar\gamma w-\alpha w^2).
\]
Thus \(x\) is a polynomial of degree at most three with zero constant. Its linear coefficient need not be determined. Since \(D\) has four distinct roots by Section 1, \(d\) is nonrational and \(d'/d\) rational. The two diagonal linear coefficients are \(-\gamma/b,\gamma/b\).

Finally the shift in the two first-spin frames contributes left multiplication by \(\operatorname{diag}(P^{-2h\delta})_{\delta=\pm1/2}\), using (F4) and the relative-frame identity in TF. These are rational here, with constant one and zero linear coefficient. This proves (X3).

### 4.2. Vanishing \(\alpha\)

In this case keep \(D_s=s^Z\otimes I_2\), not the stronger scaling used for the single-spin test (F6). Each pencil before division by \(s\) changes the first weight by at most one, and the same is true of the total weight. In the iterative diagonalization at Taylor order \(a\), the coefficients for both the conjugated pencil and its frame have first-spin displacement at most \(a\). Indeed the perturbation at order one has this property, each generator is obtained by retaining the nonzero total displacements and dividing by their signed gaps, and matrix multiplication adds displacement bounds. Moreover a term of displacement exactly \(a\) in the first spin preserves the auxiliary weight. To reach that displacement every order-one contribution must raise the first spin, and those terms only involve \(N,Z,S_z\). This property is preserved by extracting total displacements. The same phase and finite-remainder argument as in Section 4.1 applies.

Thus the limiting scaled total frame preserves the sign \(\delta\), is triangular with diagonal one, and conjugates \(b(Z+\delta)\) to
\[
                  b(Z+\delta)+\gamma\{Z+\delta,N\}.
\]
Here again the removed Casimir is omitted, and the diagonalized order-one perturbation is \(A_0(Z+S_z)^2/s\) after division by \(s\). The unique unit-diagonal triangular frame within each sign is
\[
              \exp\big(-\gamma\{Z+\delta,N\}/b\big),
\]
since the anticommutator has displacement one. The limiting scaled first-spin frame, even at the fixed shifted frequencies, is the same formula with \(\delta=0\). Put \(R_0=\{Z,N\}\). As \([R_0,N]=2N^2\), we have
\[
 e^{tR_0} N e^{-tR_0}=\frac{N}{1-2tN},\qquad
 e^{tR_0}e^{-t(R_0+2\delta N)}=(1-2tN)^\delta
\]
by differentiation, with unit initial value. Thus the relative frame has diagonal entries \((1-2\gamma\zeta/b)^{\pm1/2}\), and zero off-diagonal entries. This is (X3) with \(d=(1-2\gamma\zeta/b)^{-1/2}\). Both diagonal linear coefficients are nonzero.

## 5. Rank growth in the actual heat words

For \(2\le k<q\le2j+1\), take the rows of \(T_s\) in grades \(k,\ldots,q-1\) and columns of grades \(0,\ldots,k-1\). We claim this rectangle has full row rank at sufficiently large \(s\) whenever \(q\le2k-L_0\) for a fixed constant \(L_0\) depending only on the metric and the chosen \(h\).

Indeed we may check the scaled limit (X3) and use only columns of first-spin indices \(0,\ldots,k-2\) in both signs. Put \(m=q-k\). A row relation gives two polynomials
\[
                 B_\delta(\zeta)=
                       \sum_i y_{i,\delta}\,\zeta^{q-1-i}
\]
with the sums taken over the indicated rows of that sign. Both degrees are at most \(m\) since the first-spin indices lie between \(k-1\) and \(q-1\). Each component of the row \((B_+,B_-)T\) has zero coefficients at indices \(m+1,\ldots,q-1\), by the column equations. These indices are below the truncation length \(2j+1\). Hence after subtracting a polynomial of degree at most \(m\), each component has order at least \(q\). Clearing a fixed common denominator of \(R\) nonzero at zero, the component takes the form
\[
                               B d-A'
\]
up to that subtracted polynomial, where the two polynomial degrees are at most \(m+C_1\) for a fixed \(C_1\). If the relation is nonzero at least one \(B\) is nonzero by invertibility of \(R\). For this component, the differential elimination in TF2 gives order at most \(2m+C_2\) with fixed \(C_2\), since the logarithmic derivative of \(d\) has fixed rational degree. Nonrationality excludes identically zero. Taking \(L_0>C_2\) proves the claim. The fixed diagonal rescaling making \(N\) a unit shift changes none of these rank tests.

We now work in unscaled \(\mathcal A\)-eigenbasis coordinates. All the needed nonzero minors have at worst polynomially small size at infinity, since the entries are analytic in \(1/s\). As in TF, rapid errors are smaller than every inverse power of \(s\) at each fixed \(j\).

For each large \(s\), choose a site row so that the projection of \(h_y\otimes e_-\) to the block of (X2) is nonzero and, after normalization, has modulus at least \(1/\sqrt{2(2j+1)}\) at \((0,-)\). This uses the full isometry, not just totality. Indeed the mass-weighted sum of squared entries in that coordinate over all site rows is one. The mass-weighted sum of squared norms of the projections onto the whole minus block is \(2j+1\). The assertion follows by comparison. Applying \(\mathcal A\) and renormalizing gives the first vector of \(P_1\) up to rapid error. All subsequent words may be chosen for this fixed row.

Suppose a span of projected words ending, in application order, with \(\mathcal A\) contains a matrix of columns rapidly close to the coordinate vectors of \(P_k\). Apply \(\mathcal B\) to these columns by pairing it with the final \(\mathcal A\). Their projections before application onto \(Q_k\) are uniformly invertible since \(T_s\to I\). By the prescription in the proof of TF, the new span contains columns rapidly close to the basis of \(Q_k\) given by \(T_s\). The proof only uses the spectral ratio across the entire grade cut, since arbitrary projected input can be prescribed by inverting \(\mathcal B|_{Q_k}\).

Use the columns for both \(P_k\) and \(Q_k\). The rectangle test implies that their projection to \(P_q\) is surjective with a right inverse of polynomial norm. Project the columns separately to each sign before applying \(\mathcal A\). Within each sign the same prescription as in TF now gives columns rapidly close to every coordinate vector of \(P_q\). This avoids any comparison of spectral scales between signs on the input side. The total cost has increased by at most two and all resulting words end in \(\mathcal A\).

The same two-step growth works for \(q=k+1\) at small \(k\), even if the full rectangle rank is unavailable. It suffices that in each sign the single new row be reached from at least one old column of \(T_s\), since the sign projections can be made separately. For \(k\ge2\) choose the predecessor of that same sign. The nonzero linear diagonal coefficients of (X3) give the required entries. At \(k=1\) the only old column is \((0,-)\). It still gives the entry at \((1,-)\). For the new coordinate \((0,+)\), use the unscaled first-order eigenframe expansion. At the same first weight \(r=-j\) the order-one coefficient of the total nonscalar pencil between signs is \(2\gamma r\), from the mixed anticommutator. The first-spin frames do not mix signs. Thus this relative entry is \(-2\gamma r/(bs)+O(s^{-2})\ne0\). This argument uses \(j\ge1\) and nonprincipality.

Grow by ones up to \(L_0+1\), then to \(q=\min(2j+1,2k-L_0)\) at successive stages, stopping when the first \(2j+1\) grades are reached. Their dimension is \(4j+1\), omitting only the very last coordinate. The rapid errors preserve independence. At each fixed spin all the operations just used are finite linear combinations of admissible words on the two copies. The rank is realized at sufficiently large **integer** circle frequencies. Therefore
\[
             \sup_y |B_{\lceil C(1+\log j)\rceil}(y)|
                                       \ \ge\ (4j+1)/2 .
\]
The constant \(C\) does not depend on \(j\), and monotonicity gives exponential growth. The frequency and center may vary with the desired rank. This completes the exceptional set left by TF3 and proves TX. \(\square\)

The measured data in this argument are just those of the original complete band and its strictly positive-gap observations. The two auxiliary components package finite linear combinations of test operators. They add no new observations, times or microscopic assumptions.

**Finite diagnostics.** In independent numerical block calculations at auxiliary frequency \(10^6\) and integer spins \(1,2,4\), the scaled common-frequency transitions of Section 4 were tested at \((\alpha,\gamma,A_0,b)=(1/5,-3/10,-6/5,\sqrt{20})\) and \((0,1/2,0,2)\). I used a positive scalar Casimir coefficient three to split the total-spin lines and normalized the projected grade columns by polar orthogonalization. The maximum relative Frobenius discrepancy from the stated limiting matrices was below \(1.4\cdot10^{-6}\). The six unscaled grade-one seed entries multiplied by the frequency agreed with \(2\gamma j/b\) within \(5\cdot10^{-6}\). For the single-spin stronger scaling (F6), the cases \((0,1/2,0,2)\) and \((0,1/2,3/2,2)\) had relative errors below \(1.3\cdot10^{-5}\) at those spins. These finite calculations test signs and normalizations. They are separate from the rank argument at arbitrarily large spins.
