# RA. Leakage, hidden spectra and simultaneous independent word vectors

**Verdict.** The [leakage law RL](ranktwo_leakage.md) and [hidden-spectrum theorems RH](ranktwo_hidden.md) pass. In particular the lower singular bound is uniform even when the propagation word is arbitrarily long. The commuting joint box and all four Gevrey thresholds follow under the given cubic hypothesis. These are obstructions for a candidate cubic comparison. No existence of such a comparison is established.

Two consequences sharpen RH1. In the product case a **full rectangle** of monomials, of side lengths comparable to \(T\) and \(E/T\), is available at every sufficiently large radius, including the exceptional clock scales. There is also a common hidden input subspace of dimension \(\gtrsim E\) on which the rectangle of \(\asymp E\) compressed operators acts with jointly independent images and quantitative lower bound \(e^{-CD}\). One subspace works simultaneously for every choice of order of the letters in every monomial. In the TX case the corresponding subspace has dimension \(\gtrsim R^{3/4}\) on the scales and polynomial list of HP. Sections 4–6 contain the additional proofs.

## 1. The compressed column count and its physical meaning

Take the fixed product metric of [U4+](../dcet2/upper_four.md) and a finite list of positive times of rational rank two. Use [RK](ranktwo.md) and its [arithmetic audit](audit_rk.md), with the notation \(K_1(D)\) for the surface count. The 16-mode band has tensor basis of units and the first odd triples. Products of two factor letters have either a fixed even product or a first odd eigenfunction, including the constant square cases. A third insertion followed by projection to the pair space produces only a fixed finite odd family or a translated even product at one of the two times \(u,u+s\), with scalar coefficients uniformly bounded. The orbit upper test of RK applies to the whole finite family at either time. Tensoring the two approximating spaces costs \(O(K_1(D)^2)\) dimensions and a fixed factor in error. The latter is absorbed by replacing \(D\) by \(D+O(1)\). Bounded linear combinations of the tensor basis terms cover the three unit balls since the band dimension is fixed.

For the lower test multiply \(f_1\otimes f_2\) by \(1\otimes f_2\) before the first heat. Its first factor is the eigenfunction \(f_1\), so after multiplying by \(f_1\otimes1\) the projected product is already in the even-even space. The final heat yields exactly (RL1). On the rectangle of \(k^2\) product energies, the matrix (RL2) factors as two families of \(k\)-by-\(k\) exponentials and diagonal rescalings. In order of application use the input \(s\) rescaling, the \(\eta_j\) heat matrix for every \(u\), the \(u,j\) rescaling, and the \(\xi_i\) heat matrix for every \(j\), with the spectral square coefficients included in their corresponding factors. Each direct sum has inverse norm the maximum of the block inverse norms. Every rescaling costs at most \(e^{C D}\), since \(T E=D\). Thus the rectangle least singular value is at least \(e^{-CD}\). Applying the test at a sufficiently small fixed multiple of \(D\) absorbs the factor \(k\) in converting a columnwise error to operator norm. This proves the stated lower width at the requested exponential tolerance.

In the physical comparison write \(U\) for the propagated pair isometry and \(\Pi=UU^*\). For a power word of total time \(s\), the actual propagated pair is \(U K_s(vw)\) by the construction from Gram matrices, and \(U^*P_\omega=K_t U^*\) for a word of total time \(t\). The second identity follows from reduction under each individual reversible step. The fifth insertion supplies \(U^* M_{\widehat b}U=\Pi_{\mathcal P}M_b|_{\mathcal P}\). Hence the physical column operator of RL satisfies \(U^*B=V\). This uses no identity for the unprojected three-letter Gram. The same proof applies after restriction of a larger cutoff to the indicated smaller observed band, using the smaller pair projection throughout.

## 2. Radius inversion and the all-word lower bound

For \(E=\sqrt R\), \(D\) determined by \(K_1(D)=E\) and \(T=D/E\), put \(q\le R^{1/4}<q'\) and \(B_0=\log q'\). On this denominator interval both candidates for \(K_1(D)\) increase. At the initial value \(D=R^{3/4}\) the first candidate is \(E\), and the second may be smaller. At the next denominator endpoint \(D=(q')^3\) the minimum already reaches \((q')^2>E\) for large \(q'\). Solving \(Dq(1+D/B_0)=R\) by comparing the larger of its two terms with \(R\) gives
\[
 D\asymp\max\{R^{3/4},\ \min(R/q,\sqrt{R B_0/q})\}.
\]
This also proves \(D=o(R)\), \(R^{1/4}\le T=o(E)\), and the conclusion at \(R=q^4\). In particular the lower source radius \(C_0 D\) is a vanishing fraction of \(R\), regardless of exceptional approximation quality. The graph itself and the elementary separation remain fixed.

The partial physical truncation error for all \(\ell=k^2\asymp R\) columns is bounded by \(C\sqrt{\ell}\) times the square root of the exterior stationary mass. Indeed each column is uniformly bounded by the Markov contraction and bounded representatives. The lazy gap bound from the chosen center absorbs this loss with \(C_0\) sufficiently large, so the compression \(Z\) retains \(s_\ell(Q_{\mathcal L}Z)\ge e^{-C_1D}\). The constant \(C_1\) can be fixed before taking the truncation error to be \(e^{-AD}\) with arbitrarily large fixed \(A\).

At energy through \(C_2 E\), the complement to the positive-positive even-even sector in the 17-mode pair space consists only of strips of total dimension \(O_{C_2}(E)\), including the two constant strips. Killing these rows of \(Z\) by restriction costs \(o(R)\) dimensions. On the rectangular projection the least singular bound survives restriction and is multiplied by at least \(e^{-4tE}\) under the heat. The complementary tail above the cut costs at most
\[
    e^{-C_2tE}(C\sqrt\ell\, e^{-c C_2D}+e^{-AD}),
\]
since each selected outer time is bounded below by \(cT\). Thus normalization by the inverse Gram square root leaves an error at most \(e^{-2D}\), uniformly in \(t\ge0\). It is essential to kill the low strips **before** this normalization. Even a tiny fixed low-strip error that was merely bounded prior to heating might overwhelm \(e^{-4tE}\) as \(t\) increases.

The leading columns now lie in product energies \(\le C_2 E\) and have least singular value at least \(1-e^{-2D}\). Their first-factor mean is zero. For the U411 test take a UW scale \(B_*\) between two sufficiently large fixed powers of \(R\). The intervals have gaps \(\gtrsim B_*^{3/2}\gg C_2E\), and there are \(\gtrsim B_*^{1/16}\) of them. On every projected interval the condition number is \(O(B_*^{1/64})\), and the least singular estimate from U411 is \(\ge e^{-C\log^2 R}\). The error \(O(e^{-\sqrt D})\) caused by testing a hypothetical small exterior subspace and the \(O(e^{-2D})\) normalization error are both negligible. Multiplication by \(g\otimes1\) maps the leading columns into the pair space, so the fifth compression genuinely tests this operation there.

More explicitly a dependence among translates through length \(d_0=\lfloor aR\rfloor\) gives a nonzero vector exponential polynomial with \(J=\binom{d_0+2}{2}\) rates, testing zero at each projected energy after applying the column map. It has at most \(J-1\) common zeros. The unit directions over the remaining ordered samples have total angular variation \(\le\pi(J-1)\) by the Gaussian sign test and Rolle's theorem. For complex columns use the underlying real space, so the same sign test applies. Choosing the lower power of \(R\) in \(B_*\) sufficiently large ensures \(J=o(B_*^{3/64})\). Thus a whole window misses the zero set and has variation \(o(B_*^{-1/64})\). Telescoping from its first unit direction contradicts the lower bound since each terminal part of the column map has norm bounded by the same upper bound. This proves the translated-column estimate in RL on an arbitrary linear subspace of the normalized domain.

The resulting dimension bound \(|B_{2d_0}|/J\le C'(1+aR)\) is below half the remaining domain dimension by taking \(a\) sufficiently small. The approximation-number inequality \(s_j(ABC)\le\|A\|s_j(B)\|C\|\) then removes the physical input matrix and coefficient inversion. This yields the lower estimate of RL5. The upper estimate uses \(\lambda_j\gtrsim\sqrt j\) for large \(j\) from ambient Weyl counting and the lower bound on the listed times. Both estimates hold for \(U e^{-tL}U^*\) at arbitrary real \(t\ge0\) with \(t\) in place of \(p\), without asserting existence of any new atomic steps. For actual words with \(p+C_0D\le aR\), finite propagation makes the hidden exterior block the negative of the measured one.

## 3. The transfer, polynomial tests and Gevrey exponents

The transfer argument (RH5)–(RH7) needs only that the multiplier is bounded below on all but \(c_1R\) coordinates of the test rectangle. Intersect the coefficient domain with the kernels of those omitted rows and of the complementary low strips. If \(c_1\) is small enough this costs less than half the initial dimension. Use a cut \(C_4 E\) with \(C_4>4\), \(C_4\ge C_3\) and \(b C_4>M+C+4\). The tail inequality (RH6) and \(\|Z\|=O(\sqrt R)\) give the required normalized error. In this product argument the further bound above \(R^2\) is redundant once (RH6) holds. The tested physical operator has propagation less than \(aR-C_0 D\) for large radii, giving the same exterior identity for the transfer. For the [TX](../equivalence_20261227b/focus_rank_lower_exact.md) version the hypotheses on the selected sequence are exactly [HP4–HP6](../equivalence_20261227b/end_projection.md) after replacing their physical radius by \(R\). One removes the bottom \(c_0 E\) as additional exceptions of dimension \(O(c_0^2R)\). The upper cut there has order \(R^{4/3}\). This uses the earlier TX construction and its successful scale estimates as input.

The normalized deleted determinant of [JI](../equivalence_20261227b/five_joint_filters.md) costs \(O(TE)\) in the logarithm for the rate and energy ranges here. A zero rate is harmless. On the product rectangle the log cost from individual energy gaps and factorials is \(O(E\log^2 R)=o(D)\). The selected rate list of RK costs \(O(D)\) by RK6. Thus any polynomial normalized by its maximal coefficient can fall below the exponential threshold at fewer than the number of its monomials in distinct even-even energies. The exceptional count is \(O(E)=o(R)\) on this sector. All missing strips also have dimension \(O(E)\) through the test energy. These estimates concern the measured spectral values only. Operators and words on the hidden space can remain noncommuting.

For \(0<\delta<1\), the shifted Chebyshev filter satisfies the necessary estimate since \(\operatorname{arcosh}((1+\delta)/(1-\delta))=2\operatorname{artanh}\sqrt\delta\). The formula includes the final factor at \(\delta=1/2\) used in RH. Every root belongs to \([\delta,1]\), and the normalized value at zero is one. A product of such filters of total degree \(O(R)\) and smallest threshold at least \(1/R\) is therefore at least \(1/2\) on \(0\le x\le e^{-cE}\) for large \(R\). With \(J=\lceil T\rceil\), the lower cost on the measured rectangle is \(e^{-O(JE)}=e^{-O(D)}\). The two power and Chebyshev filters respect the propagation budget. Removing the two exterior parts of the spectral projection of \(H\) uses only the spectral theorem for \(H\), and the norm of the middle polynomial is bounded by the number of terms. No reduction by the individual steps is needed in RH1. In the joint case the replacement powers \(\prod_i P_i^J\) kill every region with a small individual coordinate, proving the claimed stronger test.


The four Gevrey exponents in RH3 are correct. At \(D\asymp R^\sigma,\ E=\sqrt R\), let \(\kappa=2(1-\sigma)/\nu\). In the hidden box \(h\le\delta=B(D/R)^2\), every coordinate has size at most \(C_B R^{-\kappa}\). Thus with Taylor order \(L=\lfloor E\rfloor\) one has \(\rho(L+1)^{2\kappa}=O_B(1)\). The multi-index factorial from the Taylor formula changes the derivative exponent \(1+2\kappa\) to the coefficient exponent \(2\kappa\), by the binomial identity \(\sum_{a+b=j}1/(a!b!)=2^j/j!\). The same estimate for the remainder uses the integral formula on a segment in the fixed neighborhood. The minimal-type condition at equality is used to choose the geometric decay parameter after \(B\). A fixed large derivative constant at equality is not justified by this proof. The smaller Gevrey orders imply minimal type at the stated threshold by factorial domination.

For the measured curve the initial nonzero monomial of least rate is unique, including the possibility of a nonzero constant. The finite low-degree terms have strictly positive relative gaps and the other terms cost \(O(j\log(2+E))\) in coefficient logarithm against decay of order \(jE\). Thus (RH10) holds uniformly for \(\lambda\ge c_0E\), with the same leading term for all sufficiently large truncations. With power \(J\), the measured cost is \(O(D)\) and the Taylor degree expense is \(LJ=O(D)=o(R)\). In the annulus indexed by \(i\), the possible high-degree growth is at most \(\exp(C(i+1)D)\) after fixing a sufficiently small Taylor constant, since \(J\log(C_\epsilon(L+1))=o(D)\). A factor of degree \(\lfloor c_*R(i+1)2^{-i/2}\rfloor\) at threshold \(2^i\delta\) gives negative log of order \(\sqrt B(i+1)D\), while the degrees sum to a fixed small multiple of \(R\). The final threshold \(1/2\) is within a factor two of its designated threshold. Thus one first fixes the propagation budget and measured transfer cost, then \(B\), then the Taylor tolerance and sufficiently small minimal-type parameter, and finally the scale. The filtered norm outside the desired joint set is below the lower transfer bound. This argument correctly permits a germ depending on two independent coordinates when there are more than two listed steps. It does not apply to flat germs with identically zero Taylor series.

## 4. A full anisotropic rectangle of tests at all large radii

**Theorem RA1.** At every sufficiently large \(R\) in the 17-mode setting of RH, one may use all pairs
\[
            \mathcal I_R=\{0,\ldots,\lfloor c_0 T\rfloor\}
                       \times\{0,\ldots,\lfloor c_0 E/T\rfloor\}
                                                                  \tag{RA1}
\]
in (RH1) and in its commuting variant (RH2), with \(c_0>0\) fixed sufficiently small. In particular the family includes the constant and a full triangular set through degree \(\lfloor c_0 R/D\rfloor\) at every sufficiently large radius. Its cardinality is \(\asymp E\). The two lengths are comparable at the good scales and can be very different at the exceptional scales. The variables can be interchanged. All ordered products corresponding to each monomial are allowed as in RH.

**Proof.** Put \(W=E/T=R/D\). Then \(W\le T\), \(W\to\infty\), and with \(B_0=\log q'\),
\[
              W\le q(1+D/B_0),\qquad T\le q'.
\]
The first inequality follows by squaring \(K_1(D)\le[Dq(1+D/B_0)]^{1/2}\) and dividing by \(D\). The second is proved in RK §4. As before, \(q\le R^{1/4}<q'\). The rates in units of \(\tau\) are \(a+b\alpha\). Group by \(aq+bp\), where \(p/q\) is the convergent and the index bounds are those in (RA1). The variation of the displacement \(b(\alpha-p/q)\) over this rectangle is at most \(c_0/q\), so the distance between groups is at least \((1-c_0)/q\). Within a group there are at most \(\lfloor c_0 W/q\rfloor\) other points. Their gaps are at least \(1/(2q')\) by the convergent lower bound. Hence the total rate-spacing log loss at any row is bounded by
\[
                C E\log R+ C \lfloor c_0 W/q\rfloor B_0=O(D).
\]
Indeed the second term is zero unless \(W/q\ge1/c_0\). In the other case the bound \(W/q\le1+D/B_0\) implies \(B_0\le c_0 D/(1-c_0)\), which then gives the estimate. Choosing \(c_0\le1/4\) suffices. When interchanging the long and short variable, the bound on the intergroup displacement still follows from \(b\le c_0 T\). Within a group the short \(a\)-coordinate moves by integral multiples of \(p\), which is comparable to \(q\) since \(\alpha>0\) is fixed. Use a smaller \(c_0\) if necessary.

The number of terms is comparable to \(E\), the largest rate \(O(T)\). The deleted-determinant proof uses only these bounds and the just-proved logarithmic loss. Hence (RH8), (RH7) and the two filtering arguments apply without change. Since \(W=R/D\), the square contained in (RA1) implies the stated triangle. \(\square\)

The product-degree tradeoff in RA1 has a simple source. The full rectangle fits \(E\) columns into time range \(O(T)\) by paying \(O(D)\) in the spacing logarithm, while capping only the shorter coordinate to avoid near-duplicates. A rectangular test cannot be replaced in this argument by the whole long square when \(T^2/E\) is unbounded.


## 5. A common finite input for every polynomial and ordering

Write \(\mathcal I\) for the chosen rectangle, \(N=|\mathcal I|\), and use the spectral projection \(E_R\) of RH. For each list of orderings \(\varpi\), one per monomial, let \(W_i^\varpi\) be the corresponding word in the two steps, including the identity at the zero monomial. Define
\[
                 A_i^\varpi= E_R W_i^\varpi E_R .
\]
The operators are contractions on the hidden Hilbert space. Constants in rank bounds can depend on the candidate and the scale construction.

**Lemma RA2.** There is a **single** subspace \(Y_R\subset\operatorname{ran} E_R\), of dimension at most \(C R\), such that for every ordering and real coefficient list
\[
       s_{\lfloor cR\rfloor}\left(\left.
              \sum_{i\in\mathcal I} a_i A_i^\varpi
                                      \right|_{Y_R}\right)
                           \ge e^{-C D}\max_i |a_i| .             \tag{RA2}
\]
For the product this holds at every sufficiently large \(R\) with (RA1). For TX use the successful sequence and take all monomials through degree \(c R^{1/8}\), with \(D=R^{2/3}\). If the hidden steps commute one may use the projection onto the simultaneous joint box in RH2, dropping the condition on the polynomial value, in place of \(E_R\).

**Proof.** The proof of RH7 actually gives the singular estimate for
\[
                      W|_{\mathcal H}(I-\Pi)B_R ,
\]
where \(B_R=\chi_{C_2D}B\) in the product case and is the fixed column operator of HP4 in the TX case. Its domain dimension is at most \(C R\) and \(\|B_R\|\le e^{C_2'D}\). These matrices are independent of the filter, polynomial and ordering. Indeed the removal of exceptional measured energies and the strip restrictions in RH7 merely restrict the domain, and all such restrictions are contractions. The inverse Gram factors have already been paid for in that proof. Before removing \(B_R\) the lower bound is therefore still at least \(e^{-C_3'D}\). The same statement holds in HP6 at the TX scales. The arithmetic argument in HP depends only on measured monomial rates. Permutation of the letters does not change those rates and changes neither the degree nor the operator norm bound on the physical words.

Normalize \(\max_i |a_i|=1\). In both cases take the same contraction
\[
            F_0=Q_\delta(H)H^{\lceil T\rceil}
\]
as in RH. HP uses this same power up to rounding. Choose \(A,B\) defining the hidden interval sufficiently large so that the cost of replacing \(F_0\) on both sides by \(F_0 E_R\), on \(\mathcal H\), is less than \(\tfrac12 e^{-C_3'D}\) even after multiplication by \(B_R\). This is possible since the two tail norms are bounded by \(e^{-AD}+2e^{-c\sqrt B D}\), the sum of coefficients has size at most \(N\), and the measured transfer constant is independent of those choices. Now take
\[
                Y_R=\operatorname{ran}
                         \big(E_R F_0|_{\mathcal H}(I-\Pi)B_R\big).
\]
This is the same space for all polynomials, even though the discarded measured rows in the proof can vary. Remove the outer contraction and the right map of norm \(\le e^{C_2'D}\) by the approximation-number product inequality. This proves (RA2). In the commuting case use the common filter \(Q_\delta(H)\prod_l P_l^{\lceil T\rceil}\) and the joint box as in RH. The projection is still independent of the coefficients. \(\square\)

## 6. Joint independence on many common inputs

**Theorem RA3.** In each case of RA2 there is a single subspace \(Y'_R\subset Y_R\) of dimension \(\lfloor c'R/N\rfloor\), for a fixed \(c'>0\), such that for every list of orderings \(\varpi\) and every \(v_i\in Y'_R\) one has
\[
         \left\|\sum_{i\in\mathcal I} E_R W_i^\varpi v_i\right\|
               \ \ge\ e^{-C'D}\left(\sum_{i\in\mathcal I}
                                                 \|v_i\|^2\right)^{1/2}.
                                                                    \tag{RA3}
\]
The statement works with the joint box in the commuting case as well. Thus the \(N\) compressed images of this one subspace are in direct sum, with a quantitative lower bound simultaneously over the permitted orders. The input dimension has order \(\sqrt R\) on the product and \(R^{3/4}\) on TX. For comparison, testing only scalar combinations on *one* input vector does not directly imply this joint conclusion.

**Proof.** All spaces and matrices can be taken real. At the end complexify the inequality if desired. Put \(h=\dim Y_R\), \(r=\lfloor cR\rfloor\) as in RA2, and \(m=\lfloor r/(8N)\rfloor\). Increase the lower starting scale so that \(m\ge1\). Choose independent Gaussian vectors \(z_1,\ldots,z_m\) in \(Y_R\) with covariance \(I/h\), and let \(Z:\mathbb R^m\to Y_R\) have these columns. With probability at least \(3/4\), \(\|Z\|_{\rm HS}\le2\sqrt m\), by its mean squared norm.

For a fixed ordering and any fixed \(N\)-by-\(m\) matrix \(b\) of Frobenius norm one, at least one column \(b_{\bullet j}\) has maximum entry modulus at least \((Nm)^{-1/2}\). Condition on all random columns except \(z_j\). The resulting sum
\[
                     \sum_{i,j} b_{ij} A_i^\varpi z_j
\]
is a fixed vector plus a centered Gaussian with at least \(r\) orthogonal scalar components of standard deviation at least \(e^{-CD}/\sqrt{Nmh}\), by (RA2). Use the left singular directions of the chosen linear combination restricted to \(Y_R\). The probability that the norm is below \(2\epsilon\), for \(\epsilon=e^{-L D}\), is at most
\[
             (C_4\epsilon\sqrt{Nmh}\,e^{C D})^r .                \tag{RA4}
\]
Indeed each of those independent scalar components must land in a prescribed interval of length \(4\epsilon\). No assertion about independence among the different words is made.

On the event \(\|Z\|_{\rm HS}\le2\sqrt m\), the linear map in \(b\) has norm at most \(2\sqrt{Nm}\) by the contraction bounds. Take a deterministic \(\epsilon/(2\sqrt{Nm})\)-net of the unit sphere of coefficient arrays, of size at most \((1+4\sqrt{Nm}/\epsilon)^{Nm}\), by disjoint-ball volume. The number of ordering lists is at most \(2^{N L_{\max}}\), where \(L_{\max}\) is the maximal word length in the list. Its logarithm is \(O(D)\) on the product by \(N=O(E)\), \(L_{\max}=O(T)\), and \(o(D)\) on TX. The union bound from (RA4) has total logarithm at most
\[
       r[-(L-C)D+O(\log R)]
         +Nm[LD+O(\log R)]+O(D).
\]
Since \(Nm\le r/8\), this tends to minus infinity for a fixed sufficiently large \(L\). Thus some \(Z\) with the stated norm bound gives a lower bound \(\epsilon\|b\|_{\rm F}\) for all arrays simultaneously and all orderings. Taking the identity monomial alone shows \(Z\) is injective. Put \(Y'_R=\operatorname{ran}Z\), or use any subspace of the stated integer dimension with \(c'\) slightly decreased. Writing \(v_i=Z b_{i\bullet}^{\top}\), the factor \(\|Z\|\le2\sqrt m\) is absorbed in \(e^{C'D}\). This proves RA3. \(\square\)

The output projection in RA3 occurs after the entire word. The proof gives no insertion of \(E_R\) between letters. In the commuting case the joint box projection reduces each letter, so interleaved projections are then harmless. All assertions concern actual hidden directions at a fixed positive spacing and comparison. They do not give a construction of a cubic model.
