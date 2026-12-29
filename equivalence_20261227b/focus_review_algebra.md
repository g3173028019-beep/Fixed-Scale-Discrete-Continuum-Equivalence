# Independent audit of critical coordinates, separator pencils and local nulls

**Verdict.** I find no blocking defect in [PV](focus_pivots.md), [FC](focus_torus_lower_coordinates.md), the [Laurent pencil (A1)–(A4), TA and TAR](focus_torus_algebra.md), or [GAN](focus_torus_algebra_null.md). I also checked the [rational response extension RAP](focus_torus_algebra_response.md). Its independence assertion uses a uniform degree bound, including before the growth argument. Throughout PV one must take one word for each distinct label when saying that the forward words are independent.

Section 5 strengthens GAN. At critical growth, each row after localization belongs to the span of the images of **uniformly local null vectors under any one prescribed signed phase**. The proof gives a bounded polynomial denominator on the original graph, before any localization. It leaves the unrestricted spatial minimum open.

## 1. The fraction valuation and PV

The lexicographic order of \(b,v,w\) is invariant on both sides. A change of the central term by multiplication affects the comparison only if the horizontal coordinates were tied, and in that case that change is common. The largest product monomial is therefore unique and has nonzero coefficient. To check the extension to right fractions, replacing a numerator and denominator by their products on the right with the same nonzero element does not change \(\nu(P)\nu(Q)^{-1}\). Common right multiples compare two representatives. For \(QX=RY\) the formula \(PQ^{-1}RS^{-1}=PX(SY)^{-1}\) has the correct order, giving multiplicativity also for noncommuting leading exponents. The sum rule follows after a common right denominator. Ordinary elimination over the central field then proves the exact pivot count for any finite-dimensional subspace.

The passage to the pointed localization is valid. If one initially has only independence of the translates by distinct forward products, any finite set of arbitrary labels may first be multiplied on the left by a common sufficiently large pure time translation, by (CE5) of [CE](compact_equality.md). Thus the root remains free under the full algebra. Local finite sets in the ultrapower have finite enumerations, so row propagation and the upper packing bound pass to them. A left-linear functional with value one at the root exists on the localized vector space. Applying it to the row identities needs no bound on its operator norm.

For each pivot label \(g\), the distinct left translates by words of length at most \(R\) stay within right-invariant distance \(O(R)\) of \(g\), irrespective of \(g\). They number at least \(cR^m\) by the positive cone. They also occur as pivots of the enlarged physical span by the exact row inclusions. Disjoint translated sets and the upper packing estimate prove PV. The argument does not identify the new pivots of a union with those of its pieces. Cancellations can give additional pivots.

## 2. The simultaneous local polynomial chart in FC

The growth input (FC1) follows using **left** multiplication by \((N,0,0)\), which leaves the \(v,w\) labels unchanged. Choosing \(N\) a sufficiently large fixed multiple of \(t\) puts the entire norm ball of radius \(t\) into the forward cone with word lengths \(O(t)\). The common multiplication is injective before applying the upper volume bound. In the annulus argument, the set of inverse labels in the definition of \(V\) is the same annulus by symmetry of the norm. It can therefore be covered directly by left translates. Disjoint real balls of radius \(s/2\) around separated integer centers lie in an annulus of volume \(O(s(T')^{m-1})\), so the needed number of left translates of radius \(s\) is \(O((T'/s)^{m-1})\). Each contributes dimension at most \(C(2s)^m\) for \(s\ge r\). This gives the stated \(O(s(T')^{m-1})\) dimension bound, dominated by the independent translates of one nonzero \(w\) through \(T'/2\) once \(C_2\) is fixed large enough.

For \(g=hl\) the cocycle identity is \(A_g^{-1}A_h=c(h,l)A_l^{-1}\). A mismatch between the two truncations at \(T'\) places \(l\) within \(s\) of the boundary. The functional kills the corresponding coefficient of \(u\in U\), which proves the exact shift identity of (FC4). On the larger space \(\mathcal A_s U\) the same expression agrees with the extension by linearity. The chosen coefficient on \(w\) is inside the truncation, so this extension detects \(w\).

The dimension count giving common left multiples has the correct handedness. Multiplication by a fixed polynomial of radius \(l\) takes \(\mathcal A_{C_3l}\) into \(\mathcal A_{(C_3+1)l}\). The difference in dimensions is at most \(O(C_3^{m-1}l^m)\) by the annulus bound, whereas the smaller dimension is at least \(c C_3^m l^m\). Both highest-term injectivity and the reverse-handed argument apply. A bounded number of scalar operations over the division ring consequently costs \(O(l)\) in radius, including converting the handedness of a fraction by a common multiple. Inverting the bounded square matrix by pivots uses a bounded number of these operations.

For a right-independent list of coefficient maps on \(U\), a square invertible evaluation matrix exists on the prescribed spanning set by row and column rank over a division ring. If the spanning set is infinite, take a finite spanning subset first. Its selected input vectors admit no nontrivial left relation with coefficients in \(\mathcal A_r\), by the relation tests on the maps. This gives the asserted uniform rank bound \(M\), before fixing \(D\). The \(M+1\) successive comparisons of \(k(t)\) force a plateau. The degree loss \(C_4\) in clearing the left denominator of \(\Phi(u)B^{-1}\) depends on \(M\) and the group alone. Thus one can choose \(D\ge C_2 C_4,D_*\) before selecting the plateau. If the cleared relation of Section 4 were nonzero, the annular map with \(s=C_4T\) would belong to \(\mathcal L_{DT}\), contrary to (FC5). This checks the order of the choices and the recovery of the actual rows.

The extended factorization uses the actual cleared relation only, hence permits outputs in any left division space when the relation radius is increased to \(C_4 C_1 r\). Uniqueness follows by evaluation on the invertible square matrix. This proves the exact composition rule for nested charts under the stated scale separation. The transition matrices can be rectangular. There is no assertion of a joint finite set of anchors at all scales. The subgroup-rank estimate (FC6) also follows from the translate count in Section 3 below.

## 3. The Laurent pencil and the rank hierarchy

For the right time offset in (A1), the central coordinate is \(w+Mv\). With \(M\) an even integer of size \(D_d r\), its magnitude is at most \(r^2+Mr\). The ratio to \((M-r)^2\) is \(O(1/D_d)\). The left offset has no mixed term. Thus a common \(D_d\) works for both versions of (A1), including the minimum length in (CE5). The scalar matrix for \(A U^M\) acts on the column of site rows in reverse operator order. Its propagation bound is the maximum word length.

In counting coordinates \(P=P^*\). For \(v\) supported on \(S\) and killed by \(G=(P^M)_{SS}\), the identity
\[
                  \langle v,Gv\rangle=\|P^{M/2}v\|^2
\]
forces \(P^{M/2}v=0\) on all sites. Thus \(U^{M/2}(v^*h)=0\) and \(v^*h=0\). This is precisely (A3), with no closure question in the finite site index. Compressing to the range of \(G\) produces an invertible leading matrix \(G_0\). The resulting scalar determinant in \(Z\) has nonzero leading coefficient and degree \(\dim Z_S\). Multiplication by the adjugate against the affine boundary term gives degree at most \(\dim Z_S\) as well. Substitution of \(A\) uses only one operator and does not require inversion on actual sequences.

For TA, the retained labels in \(C_t\) give the required numbers by removing one horizontal or central coordinate respectively. The common left offset adds the same chosen coordinate to them all. In the central case that coordinate is additive under multiplication on the left by the support of \(A\). In the horizontal case it is additive unconditionally. The leading piece of the largest power, multiplied by the nonzero combination of the retained labels, survives by the domain property. This proves nontriviality of (A6) even with complex coefficients and a scalar term in \(A\). The product of the boundary denominators and the pencil denominator has degree at most \(|S|+L|B|\). If the rectangular matrix after clearing denominators has rank \(r_0\le q'\), a maximal nonzero minor and one further row produce coefficients of degree at most \(r_0(|S|+L|B|)\). The final bound in TA includes one more factor for the common denominator. All support boxes are bounded before choosing the operator, coefficients, separator or root. One KF root therefore suffices simultaneously. The reduced widths for a basis translation or central generator use the stated operator orders. The width-one case indeed needs the extra positivity of \(P\).

For TAR the horizontal projection and each central fiber are lattice cosets of the claimed ranks. Fixed-order products of small integer powers of independent horizontal lifts and central elements stay in \(C_t\) for large \(t\) and give the required lower count. The central terms from powers of a single lift are also \(O_H(\epsilon^2t^2+\epsilon t)\). Enlarging \(C_j\) under any fixed multiplication costs only a fixed additive change in \(j\), since the central mixed terms are \(O(j)\). The polynomial count gives a subsequence of arbitrarily good dimension ratios for each such finite support. This establishes both Ore conditions.

Clearing a common **left** denominator in a relation on representatives of \(Hg\) leaves disjoint sets of formal monomials acting on one surviving vector. This yields the rank lower bound. Conversely multiplying an independent list by the monomials of \(H\cap C_j\) gives an independent family over the scalar field, and (A1) translates it to a common physical neighborhood. For (A8), normalizing the determinant to monic before passage to the ultrapower ensures a nonzero polynomial. The distinct powers of the chosen nonidentity group element are distinct monomials. Its polynomial denominator is therefore invertible in \(\mathscr D_H\). The boundary cover estimate follows by summing the upper rank estimate on the covering balls. These conclusions require \(H\ne\{1\}\) for the boundary part. Applying (A7) alone to the trivial group does not give (A8).

For the positive pencil in Section 5, the extra unit step gives a heat factor at each end of the smooth word. In counting coordinates the reversed alternating scalar product has \(P\) at both ends. Taking its adjoint thus represents the adjoint smooth word, with the omitted scalar conjugated. This verifies the order of \(J_pJ_p^*\). The commuting smooth multipliers give exactly \(U^{2m_0}p^\dagger p\). Compression yields a positive semidefinite Hermitian matrix after conjugation by \(G_0^{-1/2}\), so the product of the distinct nonnegative linear factors suffices even at a repeated eigenvalue.

## 4. GAN on the original graph

The two heat exponents in (G4) are \(Q(p+k\nu)\) and \(Q(p-k\nu)\), whose sum is \(2Q(p)+2k^2 Q(\nu)\). In (G5) the three defect locations are the starting site and the sites after one and two heat steps. The listed operators propagate each of these defects with the remaining exact shifts and heat factors. The geometric bases may vanish. With the convention at exponent zero the corresponding Hankel matrix still has rank one, while the Gaussian Hankel determinant is a nonzero scaled Vandermonde determinant. The finite operator list is independent of the site. Conjugation of smooth functions preserves the real evaluation rows and exchanges the two signs, so their ranks agree.

The restrictions in (G6) use zero values at both ends of every cut edge. This gives a null vector on extending each piece by zero. Distinct distance-two components of a piece cannot share an observed neighbor, even one outside the piece. Thus the separate component restrictions are null too. In the norm identity \(J^*\bar\psi=0\) and \(J^*(\bar g_\nu\bar\psi)=0\) follow from the real structure and the stated vanishing assumptions. Finite support suffices for every multiplication in this step. The resulting image-rank bound has a loss of only \(|F|\).

The frontier strip estimate in the fixed-size cube partition has constant independent of the selected side \(L\) for \(R\ge L\), by enlarging the strips and counting separated balls. The resulting graph-diameter bound on every retained component is fixed after \(L\) is chosen. Choosing an image basis from individual component images and retaining one member per represented component loses at most the fixed site count per cube. This proves the disjoint-support assertion. In the alternative without visible finite null vectors, the two designated shells for each intermediate ball cover every frontier endpoint and any site is counted at most twice. The extra power of \(R\) follows. No quantitative lower bound on a nonzero singular value is produced.

## 5. Stronger local generation using only one signed phase

Here is a consequence on the original row system. Fix a signed basis phase, write \(T=T_\nu\), \(g=g_\nu\), and assume
\[
      U h=P h,\qquad T U h=P M_g h,\qquad
         h_y=J^*(\mathbf1_y/\pi_y),\qquad PJ=JU .
\]
Let \(\Delta\) be a finite degree bound. For a finite set \(A\) put
\[
 \begin{aligned}
 d_y&=T h_y-g(y)h_y,\qquad D(A)=\operatorname{span}\{d_y:y\in A\},\\
 V(A)&=\{J^*M_g\psi:P\psi=0,\ \operatorname{supp}\psi\subseteq A\}.
 \end{aligned}
\]
Keep the full signed basis letters for the forward word count. The definition of \(V(A)\) uses just the one prescribed sign.

**Local generation.** If \(\sup_x |B_R(x)|=o(R^{m+1})\), in particular at a separated bounded-jump placement in dimension \(m=3d+1\), there are fixed \(r_*,N\) and a finite list \(\mathcal L\) of monomials such that at **every** vertex \(x\)
\[
                 p_x h_x=\sum_{A\in\mathcal L} A J^*M_g\psi_{x,A},
                  \qquad
           0\ne p_x\in\mathscr A,\quad
           P\psi_{x,A}=0,\quad
           \operatorname{supp}\psi_{x,A}\subseteq B_{r_*}(x).
                                                               \tag{AR1}
\]
Every \(p_x\) is supported in the same finite label box \(C_N\) of TA. Nonzero here means formally nonzero. At a surviving row the left side also survives localization. In particular, in the pointed division space the row at \(x\) is a left rational combination of the indicated local null images with uniformly bounded numerator and denominator radii. No compactness assumption is needed for the identity. Compactness supplies the KF roots where it cannot become a trivial torsion relation.

**Proof.** First remove the opposite-sign defect from (G2). Put \(K=2\Delta^2+1\), \(q=e^{-2Q(\nu)}\) and \(B=T^{2K}U^2T^{2K}\). For \(0\le k\le2\Delta^2\),
\[
        T^{K+k} U T^{2K-2k} U T^{K+k}
                            =q^{(K-k)^2}B .                   \tag{AR2}
\]
Indeed the arguments of the two heat multipliers are \(p-2K\nu\) shifted by \(\pm(K-k)\nu\), and the total shift is \(4K\nu\). All three shift powers are strictly positive. Expand each by
\[
        T^a h_y=g(y)^a h_y+
               \sum_{j=0}^{a-1}g(y)^{a-1-j}T^j d_y .
\]
Between the blocks apply \(U h=P h\). The defect-free contribution on a two-step path \(y,z,w\) has its \(k\)-dependence given by
\[
                   (g(y)g(w))^{K+k}g(z)^{2K-2k}.
\]
This is identically zero if any factor vanishes. Otherwise it is a scalar geometric progression in \(k\). There are at most \(\Delta^2\) paths. The Hankel matrix of \(q^{(K-k)^2}\) through order \(\Delta^2\) is obtained from \((q^{2ij})_{0\le i,j\le\Delta^2}\) by invertible row and column scalings. Thus as in GAN one can annihilate all path progressions and retain the left factor \(B\). The finite set of possible remaining monomials on the defect terms is a common list \(\mathcal L\), independent of \(y\). Consequently
\[
                 B E(S)\subseteq
                  \sum_{A\in\mathcal L} A D(B_2(S)),
             \qquad E(S)=\operatorname{span}\{h_y:y\in S\}.
                                                               \tag{AR3}
\]
This argument gives the individual sign rank estimate directly without pairing the two signs.

Next let \(F\) contain both ends of every edge crossing the boundary of a finite set \(A\). Then
\[
                       V(A)\subseteq D(A)
                          \subseteq V(A)+D(F).                \tag{AR4}
\]
For the first inclusion \(J^*\psi=0\) follows from \(P\psi=0\) and heat injectivity, so \(J^*M_g\psi=-\sum_{y\in A}\pi_y\psi(y)d_y\). For the second, take any complex linear functional \(\Lambda\) killing \(V(A)+D(F)\). The function \(v(y)=\Lambda(d_y)\) satisfies \(Pv=0\), and \(v=0\) on \(F\). Hence \(\psi=\mathbf1_A\bar v\) is a finitely supported null vector by the real kernel and the two-ended boundary condition. We obtain
\[
   0=\Lambda(J^* M_g\psi)
     =\Lambda(T J^*\psi)-\sum_{y\in A}\pi_y |v(y)|^2
     =-\sum_{y\in A}\pi_y |v(y)|^2 .
\]
Thus \(\Lambda\) kills \(D(A)\), proving (AR4). This proof needs no control on the functional away from finite spans.

The independently added (G7) in GAN Section 4 uses the same frontier inclusion, and its offset proof checks. In fact (AR3) gives that inclusion with just the chosen signed multiplier. For a fixed large \(b\), all \(U^b B^{-1}A'\) and \(U^b B^{-1}A'T\), \(A'\in\mathcal L\), are nonzero multiples of positive words by (A1), of length at most \(b\). This length bound follows from the two heat factors of \(B\) and at most two in each \(A'\). Here \(B^{-1}\) may first be taken formally on unrestricted sequences. Thus, for \(I_A=\{y:B_2(y)\subseteq A\}\),
\[
      U^b E(I_A)\subseteq E(B_b(F))+
          \sum_{W\in\mathcal W_\nu} W V(A) .
\]
The word list is fixed independently of the cut. The same common left factor \(U^b B^{-1}\) converts the polynomials and operators in (AR1) to linear combinations of positive words while preserving formal nonvanishing.

For any integer \(R\ge1\), choose \(j\) from \(R+2,\ldots,2R+2\) minimizing the combined size of the graph shells at \(j,j+1\) about \(x\). These shells form an admissible \(F\) in (AR4) for \(A=B_j(x)\), with
\[
                    |F|\le 2|B_{2R+3}(x)|/(R+1).
\]
By (AR3) and (AR4) the dimension of \(B E(B_R(x))\) modulo \(\sum_{A\in\mathcal L} A V(B_{2R+2}(x))\) is at most \(|\mathcal L|\,|F|\). Meanwhile a family \(\mathcal F_R\) of at least \(c_d R^m\) distinct forward labels of length at most \(R\) gives \(A_g h_x\in E(B_R(x))\). Therefore the space of formal polynomials in
\[
                     \operatorname{span}\{B A_g:g\in\mathcal F_R\}
\]
whose value on \(h_x\) belongs to that sum of local images has codimension at most
\[
                        2|\mathcal L|\,|B_{2R+3}(x)|/(R+1).
                                                               \tag{AR5}
\]
Here the polynomial space has dimension \(|\mathcal F_R|\) even when the actual translated rows are dependent. Indeed \(B\) is a nonzero scalar times a single invertible formal monomial. At critical packing the loss in (AR5) is \(O(R^{m-1})\). Under the stated weaker growth hypothesis it is \(o(R^m)\) uniformly. Choose one sufficiently large \(R\) once for all vertices. A nonzero polynomial in the kernel gives (AR1) with \(r_*=2R+2\), and its finite support box depends only on this \(R\), the degree bound and the group.

To pass (AR1) to a pointed enlargement, choose coefficients with one nonzero polynomial entry normalized to one and select a common such entry on an ultrafilter-large set. The support radius and the number of vertices in it are fixed. The null equations and the finite row sums defining the images thus pass directly, even if some coefficients have unbounded ordinary magnitudes. Inverting \(p_x\) in the division ring proves the rational assertion. In a chart of FC the same equality transfers whenever the chart contains the listed row neighborhoods and its relation radius covers the finite monomial supports in (AR1). This follows from (FC3), because \(J^*M_g\psi\) is an ordinary finite scalar combination of rows. \(\square\)

The estimate is invariant under replacing the additional \(T\)-letters in (AR2) by the chosen opposite sign throughout. It says nothing about the size of the coefficients needed to clear \(p_x\) or the norm of a visible image. Thus local generation does not contradict compactness of the multiplication errors.

## 6. The response extension and the faithful local denominator

In [RAP](focus_torus_algebra_response.md), compactness supplies simultaneous nonvanishing for each fixed finite frequency pattern. The scalar inequality follows by writing
\((1-|g|^2)a=(a-\bar g b)+\bar g(b-ga)\) and dividing the absolute value by \(1+|g|\). Thus normalized phase transport does not require a uniform lower bound on \(|g|\). In the empty-shift test, choose a **nonzero** integral direction \(a\) avoiding the finitely many equality hyperplanes. Evaluation along long rays separates exponential-polynomial coefficients, including after excluding a finite list of transverse hyperplanes. Translation of a rectangular monomial list is an invertible triangular change of columns. After shifting the common evaluation set to \(Na+S\), the strict ordering of \(D(a,p)\) gives a unique largest exponential grouping by \(b\), with the block determinants nonzero. This proves the claimed finite pattern obstruction.

The bounded-degree assumption in RAP should accompany the independence assertion explicitly. The use of (KF3) in the shift extension requires a uniformly bounded number of summands in each fixed \(U^B h\). In the separated bounded-jump setting this is automatic. Adjoining the polynomial variables preserves the Ore box argument, since integer translations do not increase a polynomial's coordinate degrees. The omitted \(i\)-shift changes \(Z_i\) by a translation, which preserves nonzero leading coefficients in \(X_i\). The automorphism used to adjoin \(U\) affects only other central exponents. In particular (KF5) and the two uniform coefficient degree bounds in (KF9) remain unchanged, so the normalized growth contradiction does apply.

For the commuting response, applying \(U^M T_{v_j}\), then \(F U^k\), then \(U^M X^{(M+k)v_j}T_{-v_j}\) gives the claimed new heat operation. Evaluation at \(p+v_j\) contributes exactly \(e^{-(M+k)Q(v_j)}X^{-(M+k)v_j}\) in addition to the untranslated heat, canceling the assigned central weight. Clearing one common polynomial denominator preserves the independence test at integer points. The gradient argument for a nonzero decaying rational function is sound. Vanishing of a directional derivative on the full lattice implies the rational identity, and a rational function of one variable with zero derivative is constant in characteristic zero. Approximate integer returns of that direction would contradict decay at a regular lattice point with nonzero value. The final example with a compressed covariance uses two extra hypotheses, reduction by the full operator and rational diagonal dependence. Neither is automatic.

I also checked the subsequent [FD](focus_torus_algebra_denominator.md). The input bound \(N\ge c_d r^m\) follows from one nonzero vector in the division space. Taking \(s\ge C_d N/r^{m-1}\) thus gives \(s\ge10r\) and
\[
  \frac{N}{s^m}\le C_d^{-1}(r/s)^{m-1},\qquad
  \frac{\dim E}{s^m}\le C_d'/C_d .
\]
Hence the evaluation rank \(\dim\mathcal A_s-\dim E\) is at least \(N\) for \(C_d\) sufficiently large. For a fixed nonzero input the independent translates span a space of dimension \(\dim\mathcal A_s\). Restricting the functionals to annihilate the annulus removes at most \(\dim E\) dimensions. The shift calculation is the same as in FC. If a maximal-rank test has a nonzero kernel vector \(f\), adjoining that vector as the last input in the perturbed minor makes its first-order term the determinant with last column \(\Phi_\mu(f)\). All other first-order contributions contain the old zero last column. The determinant is nonzero for some perturbation over the infinite field. This proves simultaneous injectivity on the entire indicated space, along with preservation of all the short relations. The normalized fractions use a common **right** denominator, so left multiplication in the row equations is unchanged. For a fixed radius exceeding the finite support bound of (AR1), FD also preserves the local null identities whenever the necessary row neighborhoods lie in its chart.
