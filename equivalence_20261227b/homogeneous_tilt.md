# A two-flag rank argument for tilted triaxial metrics

Use the left-invariant metric (G1) of [the operator-growth note](universal_growth.md) on \(SU(2)\times S^1\), with nonzero mixed direction, a separating finite band containing the first circle phases, and all positive-gap words at a single fixed time \(\tau>0\). Sections 1–6 give a **local** exponential obstruction using the actual matrices at large integer circle frequencies, without diagonal substitutions or a monodromy assertion. Section 7 uses the earlier principal monodromy calculation to strengthen the principal resonance bound. [The two-component argument](homogeneous_tilt_complete.md) handles the remaining nonprincipal parameters for complete separating bands containing the circle phases.

## 1. A sufficient flag test

Consider a fixed finite dimension \(p\), and two Hermitian positive definite matrices \(A_s,B_s\) at large positive integer \(s\). Their ordered eigenvalues decrease with index \(i=0,\ldots,p-1\). Suppose both lists satisfy
\[
                 \lambda_{i+1}(s)/\lambda_i(s)
                                \le C_p e^{-c_p s},\qquad c_p>0 .
\]
Use the \(A_s\)-eigenbasis as coordinates. Let \(T_s\) take coordinate vectors to the \(B_s\)-eigenbasis in those coordinates. Assume \(T_s\) is unitary for real \(s\), analytic in \(1/s\) at zero and tends to the identity. Write \(P_k\) for the span of the first \(k\) coordinates and \(Q_k=T_s P_k\). Assume for \(1\le k<q\le p\) the rectangle
\[
                 T_s[k:q,\ 0:k]                                 \tag{F1}
\]
has full row rank for large \(s\) whenever \(q=k+1\) or \(q\le2k-h\), with one fixed nonnegative integer \(h\). Endpoint notation is half-open. Full rank here is equivalently nonvanishing of some maximal minor as an analytic germ.

**Lemma TF.** With the two letters \(A_s\) and \(B_s A_s\) assigned respective costs one and two, words of cost at most \(C_h(1+\log p)\) applied to every nonzero vector span the whole \(p\)-space for all sufficiently large integers \(s\). The starting frequency threshold can depend on the dimension and the matrices. The cost constant depends only on \(h\).

**Proof.** Call an error rapid if it is bounded by \(C_N s^{-N}\) for every fixed \(N\), with constants allowed to depend on \(p\). Only finitely many steps occur at fixed \(p\). Every nonzero singular value needed for a full rank test is bounded below by an inverse polynomial in \(s\), by a nonzero Taylor minor and uniform boundedness of entries. These estimates persist under rapid errors. Every initial square \(T_s[0:k,0:k]\) is uniformly invertible for large \(s\).

We first reduce any input to within rapid error of the first coordinate line using normalized operations. In this proof work in application order. A word ending in an \(A_s\) operation can either be extended by another \(A_s\), or have its final \(A_s\) paired with \(B_s\), followed by a new \(A_s\). The resulting words in both cases use only the two allowed letters.

Start by applying \(A_s\) and normalizing the output, which lies in \(P_p\). Suppose a unit vector obtained at the current stage lies within rapid error of \(P_q\). For \(k<q\) satisfying (F1), the two projections to \(P_k,Q_k\) together on \(P_q\) have least singular value bounded below by an inverse polynomial. Indeed the first measures the first \(k\) entries, and on the remaining entries the second has matrix \(T_s[k:q,0:k]^*\) in its own coordinates. Thus at least one of the two projections of the actual unit vector has norm at least an inverse polynomial for large \(s\). Applying the corresponding matrix \(A_s\) or \(B_s\) and normalizing makes the output rapidly close to its own initial \(k\)-space, by the consecutive eigenvalue ratio bound. In the latter case apply \(A_s\) once more, since projection from \(Q_k\) onto \(P_k\) is uniformly invertible. The result again ends in \(A_s\). This reaches \(k=1\) in \(O_h(1+\log p)\) steps, taking \(k=\lceil(q+h)/2\rceil\) when \(q\ge h+2\), and decreasing by one thereafter. All estimates are uniform in the original unit input. A phase choice now gives a vector differing rapidly from \(e_0\).

Here is the reverse growth argument. Suppose a span of words ending in \(A_s\) contains a column matrix differing from the first \(k\) coordinate vectors by rapid errors. Apply \(B_s\) to these columns. Their projections before application to \(Q_k\) form an invertible matrix with uniformly bounded inverse. We can therefore combine the new columns to get the first \(k\) basis vectors of \(Q_k\) up to rapid errors. More generally, for a bounded column matrix whose projection to the first \(q\) eigenvectors of the next applied operator is surjective with right inverse of polynomial norm, prescribe the projected input equal to the desired coordinate vector divided by its eigenvalue. The coefficient norm costs at most a polynomial divided by \(\lambda_{q-1}\); the output error in the higher coordinates costs at most that polynomial times \(\lambda_q/\lambda_{q-1}\), interpreted as zero for \(q=p\). This proves the asserted approximation without propagating an uncontrolled inverse through the low coordinates.

Now use both the original and the new columns. Their projections to \(P_q\) are surjective with polynomially bounded right inverse by (F1), using the identity on the first \(k\) rows and the rectangle on the rest. Apply \(A_s\) and use the preceding prescription to obtain the first \(q\) coordinates up to rapid errors. The cost increases by at most two and all resulting words end in \(A_s\). Increase \(k\) first by ones up to \(h+1\) or \(p\), then to \(\min(p,2k-h)\). The excess over \(h\) doubles at each unsaturated step. At \(p\) we have full rank. This proves TF. \(\square\)

## 2. How to verify the rectangle test with a scalar series

Assume \(T_s\to I\) is analytic in \(1/s\) and that its consecutive subdiagonal entries do not vanish identically. Suppose positive diagonal scalings \(D_s\) give
\[
                 D_s T_s D_s^{-1}\longrightarrow P(J)
\]
where \(J\) is a single nilpotent shift with all consecutive weights nonzero, and \(P(0)=1\) is a nonrational analytic germ with logarithmic derivative \(P'/P=U/V\), \(\deg U\le1,\deg V\le4,\ V(0)=1\). The shift weights may be negative. A fixed diagonal similarity changes them to one, without changing any rank test.

**Lemma TF2.** These assumptions give (F1) with \(h=3\).

**Proof.** The consecutive-entry assumption handles \(q=k+1\). Put \(m=q-k\le k-3\). The limiting rectangle has entries \(p_{k+i-j}\), \(0\le i<m,\ 0\le j<k\), with \(P(z)=\sum p_a z^a\). A nonzero relation \(y\) among its rows would mean that
\[
       B(z)=\sum_{i=0}^{m-1}y_i z^{m-1-i},\qquad
                     F(z)=B(z)P(z)-A(z)
\]
satisfy \(\operatorname{ord}_0 F\ge k+m\) for a polynomial \(A\) of degree at most \(m-1\). Indeed the missing coefficients of \(BP\) run consecutively from \(m\) to \(k+m-1\). The case \(A=0\) is impossible since \(P(0)=1\). Otherwise
\[
          BV F'-(B'V+BU)F=-BV A'+(B'V+BU)A
\]
is a polynomial of degree at most \(2m+1\). It cannot vanish identically, since then \(A/B\) would have the same logarithmic derivative as \(P\), contradicting nonrationality. But its order is at least \(k+m-1\ge2m+2\). This proves full row rank of the limit. A nonzero minor persists for large \(s\) and diagonal scaling preserves its nonvanishing. \(\square\)

The next sections produce precisely these limits from the spin pencils. The use of the logarithmic derivative is related to [the series argument in A1](universal_max_axes.md). Here a rectangular rank estimate replaces the substitutions on five eigenbases.

## 3. Nonprincipal directions and the test polynomial

Align the mixed direction with \(Z=J_z\), writing \(b>0\) for its coefficient. Put \(N=J_x+\mathrm iJ_y,\ M=N^*\). Drop the scalar Casimir part of the quadratic operator and rotate the other two axes to write
\[
    Q=A Z^2+\alpha(N^2+M^2)+
                        \gamma\{Z,N\}+\bar\gamma\{Z,M\},
      \qquad \alpha\ge0,\quad A\in\mathbb R ,
                                                                  \tag{F2}
\]
where \(\{X,Y\}=XY+YX\). The direction is nonprincipal precisely when \(\gamma\ne0\), assumed henceforth. If \(\alpha=0\), take \(\gamma>0\) real by another transverse rotation. The following are sufficient conditions for the exponential obstruction:
\[
 \begin{array}{ll}
 \alpha>0:&
 D(w)=\alpha+2\gamma w+A w^2-2\bar\gamma w^3+\alpha w^4,\qquad
               b w/D(w)\text{ has a multiple pole or a nonintegral residue},\\[1mm]
 \alpha=0:& b/\sqrt{A^2+16\gamma^2}\notin\mathbb Z .
 \end{array}                                                      \tag{F3}
\]
Here a nonreal residue counts as nonintegral. This is a test of the actual coefficients at any given positive step, with no genericity quantifier. At each fixed nonprincipal direction all but a discrete set of positive magnitudes satisfy it.

Use integer spins \(j\ge1\), dimension \(p=2j+1\), with weights \(-j,\ldots,j\). Define
\[
      H_s=Q+s bZ,\qquad A_s=e^{-\tau H_s},\qquad B_s=e^{-\tau H_{s+1}} .
\]
The slopes of \(H_s\) at infinity are \(b r\) for the respective weights \(r\). The eigenframe \(V_s\) tending to the identity is unitary at real \(s\) and analytic in \(1/s\), since \(bZ+\epsilon Q\) has simple spectrum at zero. One may choose its eigenvector phases by the successive skew-adjoint conjugations of [the axial proof, Section 4](universal_max_axes.md), to any required finite order. Equivalently use the spectral projections with each leading coordinate positive. Two choices differ by a diagonal unitary tending to the identity, which commutes with the scaling and affects neither limits nor ranks.

The consecutive ratios of the two heat spectra are \(O(e^{-b\tau s})\) at each fixed spin. In \(A_s\)-coordinates the second eigenframe is \(T_s=V_s^*V_{s+1}\). Its first off-diagonal correction follows from \(V_s=I+s^{-1}L_1+O(s^{-2})\), with \(L_{1,ij}=-Q_{ij}/(b(i-j))\) off the diagonal. Thus \((T_s)_{i+1,i}=s^{-2}Q_{i+1,i}/b+O(s^{-3})\). Each such \(Q\)-entry is \(\gamma(2r+1)\) times the nonzero raising coefficient at the corresponding integer \(r\). This checks the additional condition of TF2 even where the limiting series has zero linear coefficient.

## 4. Nonzero second-neighbor coefficient

Assume \(\alpha>0\). Use the notation
\[
                   \widehat X=s^Z V_s^* X V_s s^{-Z}.
\]
The three limits \(U=\lim s^{-1}\widehat N,\ V=\lim s^{-1}\widehat M,\ W=\lim s^{-1}\widehat Z\) are polynomials in \(N\), with linear coefficients \(1,0,0\) and no constant terms. For clarity, this is the degree argument for the high-frequency frame. Conjugate \(bZ+\epsilon Q\) successively on the right by \(\exp(\epsilon^h L_h)\) and on the left by its inverse. Each order-\(h\) off-diagonal coefficient is removed by dividing its displacement-\(d\) component by \(-bd\) to get \(L_h\). The coefficient and generator have word degree at most \(h+1\) in \(Z,N,M\), because Lie commutation lowers total degree by one, and displacement components preserve this bound. The same degree statement follows for the order-\(h\) coefficients of each conjugated generator. After multiplying by \(s^{-1}\) and applying \(s^Z\), only the displacement \(h+1\) survives, necessarily a scalar times \(N^{h+1}\). These scalars are independent of the spin by the universal commutation relations. Taking the Taylor order beyond \(2j\) controls the error for any fixed spin. Hence one may compute identities of these series formally by using arbitrarily large spins and then truncate.

Represent \(N\) by \(\zeta\), and let \(\partial=\zeta\,d/d\zeta\). Denote the commutative quadratic polynomial in \(U,V,W\) from (F2) by \(q\). The Casimir and the diagonalized pencil imply
\[
                   UV=-W^2,\qquad q(U,V,W)+bW=0 .
\]
The leading commutators with \(Z,N\), respectively, give
\[
           b\partial W=-U q_U+V q_V,\qquad
           b\partial U=U q_W-2W q_V+bU .
\]
Indeed \(\widehat H_s/s\to b Z\), and the brackets are \([Z,N]=N,\ [Z,M]=-M,\ [N,M]=2Z\). Set \(w=W/U\) as formal series. Then \(V=-U w^2,\ q=U^2D(w)\), whence
\[
       b\partial w=-q_U-wq_W+w^2q_V-bw
                          =-2q/U-bw=bw.
\]
The initial coefficient follows from \(q+bW=0\), so
\[
              w=-\alpha\zeta/b,\qquad W=-b w^2/D(w).
\]
The scaled matrix \(\widehat H_{s+1}/s\) tends to \(bZ+bW\), triangular with distinct diagonal. Its eigenframe \(s^Z T_s s^{-Z}\) has diagonal entries tending to one. Simple spectral projections and this normalization give the limit \(P(N)\), where
\[
        P(0)=1,\qquad \zeta P'/P=-W,\qquad
                       d\log P= b\,w\,dw/D(w).                 \tag{F4}
\]
Indeed \(P Z P^{-1}=Z+W\). The logarithmic derivative in \(\zeta\) has numerator of degree one and denominator of degree four, after removing the factor \(\zeta\). A rational function has logarithmic derivative with only simple poles and integral residues, so the first test of (F3) suffices for nonrationality.

## 5. Vanishing second-neighbor coefficient

If \(\alpha=0\), the preceding scaling has trivial limit. Instead put \(D_s=s^{2Z}\) and write \(\epsilon=1/s\). Set
\[
    \Lambda=V_s^*(bZ+\epsilon Q)V_s,\qquad
                U_\epsilon=\epsilon V_s^* Z V_s,\qquad
                V_\epsilon=\epsilon V_s^* M V_s .
\]
These are unscaled in the weight index. With \(J=j(j+1)\), the following commutators are exact:
\[
\begin{split}
   [\Lambda,U_\epsilon]&=-\epsilon\Lambda+bU_\epsilon+
             A U_\epsilon^2+2\gamma\{U_\epsilon,V_\epsilon\},\\
   [\Lambda,V_\epsilon]&=-bV_\epsilon-A\{U_\epsilon,V_\epsilon\}
                 +\gamma(6U_\epsilon^2-2\epsilon^2 J I)
                                         -2\gamma V_\epsilon^2 .
\end{split}                                                       \tag{F5}
\]
For the second identity, \([\{Z,N\},M]=4Z^2-\{M,N\}=6Z^2-2JI\). In the first use \([Q,Z]=-Q+AZ^2+2\gamma\{Z,M\}\).

The order-\(h\) coefficient of each of \(U_\epsilon,V_\epsilon\) has displacement at most \(\lfloor h/2\rfloor\), as an upper bound on signed displacement. At order one the matrices are \(Z,M\). For the induction \(\Lambda\) is diagonal with constant term \(bZ\). The terms of lower order and their products in (F5) obey the claimed bound by subadditivity of displacements. The equations for displacement \(d\) at the current order have coefficients \(b(d-1)\) and \(b(d+1)\). Their exceptional displacements are already allowed when \(h\ge2\). The order-two displacement-one coefficient of \(U_\epsilon\) is \(-\gamma\{Z,N\}/b\) by first-order perturbation, and that of \(V_\epsilon\) is zero.

It follows that \(D_s U_\epsilon D_s^{-1}\) and \(D_s V_\epsilon D_s^{-1}\) have limits \(U,V\) respectively, supported only on strictly positive displacements. Their first entries and (F5) determine them successively as polynomials in \(R=\{Z,N\}\), a single weighted shift with nonzero consecutive weights at integer spin. Indeed on displacement \(d\ge2\) all products involve lower displacements, and the coefficients \(b(d\mp1)\) are invertible. The recursion does not involve \(j\), so compute with \(R=\zeta\) in formal series:
\[
   b\partial U=bU+AU^2+4\gamma UV,\qquad
   b\partial V=-bV-2AUV+6\gamma U^2-2\gamma V^2 .
\]
These are the two signed partial derivatives with respect to \(V,U\) of
\(bUV+A U^2V+2\gamma U V^2-2\gamma U^3\). Its \(\partial\)-derivative vanishes and its constant is zero. Put \(w=V/U\). Dividing that invariant by \(U^2\) and taking the derivative of \(w\) gives
\[
           bw=U(2\gamma-Aw-2\gamma w^2),\qquad
           b\partial w=-2bw+3U(2\gamma-Aw-2\gamma w^2)=bw.
\]
From \(U=-\gamma\zeta/b+\cdots\) obtain \(w=-2\gamma^2\zeta/b^2\). As in Section 4, the scaled second eigenframe converges to \(P(R)\), using the simple triangular limit \(bZ+bU\) and the diagonal normalization. Here
\[
        \frac{P'(\zeta)}{P(\zeta)}
            =-\frac{U}{\zeta}
            =\frac{\gamma/b}
                    {1+(A\gamma/b^2)\zeta-(4\gamma^4/b^4)\zeta^2}.
                                                                   \tag{F6}
\]
The two residues are \(\pm b/\sqrt{A^2+16\gamma^2}\). This proves the second test of (F3).

## 6. Local conclusion

**Theorem TF3.** Under (F3), the reversible comparison has at least exponential growth of the supremum of support-ball sizes, at every fixed positive step. Consequently no positively separated placement with bounded jumps works in any finite Euclidean dimension.

Indeed TF2 and TF apply with the numerical \(h=3\). At circle frequency \(s\), spin \(j\) and fixed left index, the returning words \(K\) and \(M_{\bar z}K M_z K\) for \(z=e^{\mathrm i\theta}\) act as \(A_s\) and \(B_s A_s\) up to scalar factors depending only on the block. The factors are nonzero and have no effect on word spans. Both complete words preserve the block and its complement. Each block belongs to the reached space by the separating hypothesis: the reached space reduces the smooth heat, and by injectivity it is invariant under the band multipliers, which generate a dense algebra. In a reversible comparison the resulting isometry has total evaluation rows, and the adjoint word operations send a row into the span of rows in the corresponding support ball. This is [U1](universal_max.md). Some row has nonzero block projection. TF forces that row's ball of radius at most \(C(1+\log p)\) to contain at least \(p\) sites. Take \(p=2^k+1\) for \(k\ge1\). The cost is \(O(k)\) with one common constant, proving the assertion by monotonicity. The center need not stay fixed.

## 7. A separate consequence for all principal resonances

The flag method also improves [the principal-axis result](universal_growth_principal.md) from superpolynomial to exponential growth at every integral resonance there. This application uses that chapter's monodromy and diagonal-substitution proof, which is not used in TF3.

**Theorem TF4.** Under the hypotheses of Theorem TR in that chapter, the supremum of support-ball sizes grows at least exponentially. Thus all nonzero principal couplings with unequal transverse coefficients have the exponential obstruction.

**Proof.** The proof of TF needs the rectangle condition only for the successive pairs in a chain of prefix sizes
\[
                              1,2,4,\ldots,p
\]
ending at \(p\) after the last distinct power of two below it. Use those sizes in reverse to reset, and then in forward order to grow. This gives cost at most \(1+4\lceil\log_2 p\rceil\).

Take the real orthogonal frame on the prime-dimensional chain of that chapter at successive frequencies \(s,s+1\), with \(T_s=V_s^* V_{s+1}\). By its triangular limit (T5) and its inverse, every entry is \(O(s^{-2|i-j|})\). In one of the two directions all the leading coefficients at positive distances are nonzero. For \(A<0\) in the notation there, the denominator factors as \((1-\lambda z)(1-\lambda' z)\) with \(\lambda,\lambda'>0\), so the coefficients of \(P\) are positive by integration and exponentiation. For \(A>0\) use the positive coefficients of \(1/P(-z)\). The inverse scaled limit controls the opposite direction by real orthogonality. Reverse the initial order of indices if needed, so entries in rows \(i>j\) have nonzero leading coefficients.

Reorder the two eigenbases by the following common permutation. Initially mark the first position of the entire ordered interval of \(p\) indices. At each stage split every interval of length \(h\ge2\) from left to right into lengths \(\lfloor h/2\rfloor,\lceil h/2\rceil\), retaining singleton intervals. Mark the first position of each new right interval. Append all new marks to the ordering, without moving old ones. The intervals at any stage differ in length by at most one, so the prefix lengths after full rounds are the indicated successive sizes.

For a given round take the rectangle of new rows and old columns. Select one column per split, the first point of that interval before splitting. In the original order the new point is at distance \(\delta=\lfloor h/2\rfloor\) to the right of its own selected column. Every other selected column is farther away, except possibly the immediately following column, which can tie on the right. Order the selected pairs from left to right for this minor and multiply each row by \(s^{2\delta}\) for its own \(\delta\). The limiting matrix is upper triangular with nonzero diagonal. This proves full row rank. The common reordering leaves the limit \(T_s\to I\) unchanged.

Now suppose failure of full rank at the stated cost from some input at infinitely many integer frequencies for this fixed prime block. By the substitution consequence of [the principal proof, Section 2](universal_growth_principal.md) this failure persists at all sufficiently large real \(s\) for arbitrary diagonal assignments in the two eigenbases. In the reordered bases give each matrix the respective diagonal \((1,e^{-s},\ldots,e^{-(p-1)s})\). For these specialized matrices the spectral ratio and all required rectangle hypotheses of TF hold. This contradicts the failure. Thus the actual heat words have full rank from every input at some positive integer frequency, for each odd prime \(p\ge5\). By Bertrand's postulate there is a prime between \(2^k\) and \(2^{k+1}\) for every \(k\ge2\). U1 gives
\[
                   \sup_y |B_{\,1+4(k+1)}(y)|\ \ge\ 2^k .
\]
The frequency, rank tests and auxiliary coefficients can depend on \(p\). The cost does not depend on the chosen integer frequency. \(\square\)
