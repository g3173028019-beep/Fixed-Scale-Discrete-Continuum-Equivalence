# The single-line cutoff and the eleven moves on one fixed metric

**Finding.** The degree-two splitting and Morse estimate of [U4+, Section 6](upper_four.md), the ten nonconstant moves, the 225-dimensional starting bound and the time count of [RU, Sections 5–9](review_upper.md) all pass. The nonresonance condition [WB](review_windows.md) suffices for the eleven moves. The stronger RU selection implies WB and is compatible with the same first Morse line and all the UW windows. This chapter derives a common formula for every intervening cutoff. It also strengthens the starting bound to independence modulo the union of the positive-time heat ranges.

The comparison uses the full cutoff, bounded measured representatives, one unit-preserving isometry, the given finite positive time list and all nonempty compositions for gaps. The measurement order is specified below. For the five-observation minimum at rank two the precise common statement is
\[
                      3\le n_{17}\le \cdots\le n_{26}\le4 .
\]
Equality between the two endpoint minima at rank two is open. The statements at rank one and every rank at least three are exact.

## 1. One choice of density, scaling and cutoffs

The following order of choices reconciles the three proofs.

1. Work on the even conformal two-sphere in [UW](upper_windows.md). Choose the open low-frequency conditions of U4+ first. At the round metric the five traceless quadratics span a space whose symmetric square maps isomorphically to homogeneous quartics in three variables. The displayed identities of U4+ generate the four monomial types \(x^4,x^3y,x^2y^2,x^2yz\) and their permutations. Restriction of homogeneous quartics to the sphere is injective. Thus the fifteen products are independent before any projection. The mass variation \(-6\int h u_i u_j\,d\sigma_{\rm round}\) realizes every real symmetric splitting matrix, by inverting their Gram matrix. Choose a simple lowest line proportional to \(x^2-y^2\) in that matrix. Its six critical points are the coordinate axes with the two signs and are all nondegenerate. A sufficiently small splitting followed by the further odd splitting in UW makes the first positive even eigenfunction Morse. This is open in the logarithmic ball by continuity of the simple projection in \(C^2\).
2. Impose UW on this smaller ball. In addition use **either** the finite-prefix choice of WB to separate unordered even energy pairs, including comparisons against a single energy padded by zero, **or** the stronger RU selection excluding every integer relation on at most four distinct positive even energies. The latter implies the former, so one may simply take RU here. There is no need to intersect two independently constructed sets of limiting densities. Both perturbation arguments leave all previous open conditions in force.
3. Take this fixed sphere twice. Scale the second generator by \(\sigma\in(1,1.01)\), satisfying U42 and avoiding all the countably many coincidences of distinct spectral-value pairs. U42 holds for almost every relative scale in this interval by UW1 and the summable dyadic union bound. This rescaling preserves the one-factor nonresonance on each copy. Nonresonance of arbitrary sums of the **product** eigenvalues is neither used nor generally true.
4. The ten solitary even lines \(g_i\otimes1,1\otimes g_i\) of the first positive even cluster now have distinct energies. The first is \(g_1\otimes1\) with \(g_1\) Morse. The highest product in the initial \(4\times4\) band lies below 5. Every one of the ten new lines lies strictly between 5 and 7, and mixing any with a nonconstant on the other factor exceeds 7. Therefore there are eleven complete embedding bands \(V_{16+p}\) for \(p=0,\ldots,10\), defined by retaining the first \(p\) new lines in increasing energy order. Here subscripts count dimensions. The endpoint notation in U4 instead uses the energy cutoffs 5 and 7.
5. Only now choose the finite positive time list. The same metric and all eleven cutoffs work regardless of the list. Constants in estimates, selected interpolation times, spatial jump bounds and the actual comparisons may depend on the list.

### Check on the extra spectral selection

The RU finite derivative argument works on a simple even prefix. The generalized equation and normalization are analytic from \(H^2\times\mathbb R\times L^2_{\rm even}\) into \(L^2_{\rm even}\times\mathbb R\) with even functions in the first slot. The two-dimensional embedding \(H^2\subset L^\infty\) controls the products. At a simple line the eigenvalue variable supplies the missing Fredholm component and normalization fixes the component along the line. This argument about derivatives does not assert positivity of arbitrary nearby \(L^2\) functions.

If the first \(m\) derivatives of a relation on \(m\) simple lines all vanish, the first variation makes the weighted sum \(S_1\) of eigenfunction squares vanish through derivative order \(m-1\). Applying the identity \(L_0S_l=2\rho S_{l+1}-2G_l\) and differentiating once in a variable direction \(h\), in addition to the fixed directions, leaves multiplication by \(2D^k S_{l+1}\) on \(h\) plus compact terms. All other terms involving \(h\) factor through finite-dimensional scalar derivatives or through \(H^2\) and at most one spatial derivative. Compactness into \(W^{1,4}\) in dimension two suffices. Symmetric disjoint indicators rule out a nonzero compact multiplier. This gives all the successive \(S_l\) needed for the Vandermonde contradiction. For WB alone, vanishing of the first two variations and equality of the pair sums already give equality of their sums of squares. This recovers the same unordered pair and proves why order two suffices in the weaker construction.

In RU the countable family of test directions may be taken dense before rescaling each direction separately to sup norm at most one. This rescaling preserves nonvanishing of any pure directional derivative by homogeneity. Every fixed task is revisited after its lines lie inside the controlled prefix. With \(A=2(C_*+100)\), the extra radius \(e^{-A\log^2 B}\) is negligible for UW4 even with the inverse-gap loss \(e^{42\log^2 B}\), and is \(O_N(a_B B^{-N})\) relative to the leading packets in the required sense. The future tail is \(O(e^{-8K^2\log^2 B})\), with \(8K^2>4A\). If a prescribed relation vanished at the limit, the corresponding nonzero derivative of order \(j\le4\) would stay bounded away from zero on every sufficiently late test segment of the chosen direction. A finite difference forces the chosen maximum to exceed \(c e^{-jA\log^2 B}\), which the future tail cannot erase. The prescribed spacing \(B_{\rm next}=B^K\) of stages is preserved. This is a construction within the UW scheme, as opposed to a density argument about the space of all smooth metrics.

## 2. The seventeenth line

The Morse estimate U410 is valid without a lower bound on gradient-flow speeds near critical points. For a unit mean-zero real vector of energy through \(M\), let \(H\) be a polynomial bound on its \(C^2\) norm. The gradient of the fixed Morse function is at least \(c\epsilon\) outside the radius-\(\epsilon\) critical neighborhoods. An ascent trajectory reaches one of them within \(O(\epsilon^{-2})\) time, by bounded oscillation of the Morse function. Thus every value of the vector lies within \(H\epsilon+C\epsilon^{-2}\|\Gamma(g_1,v)\|_\infty\) of one of finitely many critical-point values. Its range is a connected interval of length at least one. Taking \(\epsilon=c'/H\) small gives the supremum lower bound \(c''H^{-2}\). The Lipschitz bound \(O(H)\) for the gradient product then preserves half the bound in a ball of radius comparable to \(H^{-3}\). This proves a polynomial \(L^2\) lower bound with uniform constants in a small \(C^2\) neighborhood of the fixed Morse function. The complex case follows by taking a large real or imaginary component.

In UW the background contraction equals the final one times \(\rho/\rho_0\), a uniformly positive factor. The amplitude lower bound can therefore be used before oscillatory averaging. In taking square roots of squared norms, one must keep the averaging error smaller than the **square** of that lower bound. This holds since the former is \(O(B^{-1}(1+M)^C)\) and the latter is at least \(c(1+M)^{-2C'}\). Take the fixed exponent \(\delta\) in \(M=B^\delta\) sufficiently small for these and all packet error exponents. The leakage \(O(B^{-1/2+1/16}(1+M)^{C''})\) is then negligible even compared with \(B^{-1/128}\). The region integral is measured in uniformly equivalent background and final norms. This verifies U411, with the ratio \(O(B^{1/64})\) required in U47–U48.

Thus already \(V_{17}\) forces the U4 five-observation lower bounds. They hold at each larger band by restriction to the entire lower cutoff and its data. The upper bounds follow by restriction from the universal larger-band comparison. At rational rank one the minimum is 2 and at every rational rank \(r\ge3\) it is \(r+2\), on **all** ten enlarged bands. At rank two the proved interval and monotonicity are as stated above. A comparison for a larger band identifies the smaller spectral subspaces by the same restricted step, so restriction does not change their cutoff completeness.

At six observations the single-letter obstruction requires only the first sphere. If \(u\) and \(g_1u\) are positive-time heat vectors, cut the mean-zero part of \(u\) at \(B^\delta\). The high-frequency window lower bound U411 contradicts exponential heat decay and the \(O(e^{-c B^\delta})\) truncation error unless this mean-zero part vanishes. The constant term contributes only \(g_1\) at low frequency. This gives U49 and the separate bound \(1+2^{D-1}\) of U4+. The next sections give time-list refinements. The single-line result alone would not justify ten nonconstant moves on the 17-dimensional band.

## 3. What the heat obstruction gives for a subset of the five letters

Fix one active factor. Let \(G\) be the span of the \(q\ge1\) retained eigenfunctions \(g_i\) on it, \(W=\mathbb R1\oplus G\), \(Q_0=\Pi_{W^\perp}\) in the even space \(\mathcal E\), \(A=e^{-t L}\), and \(\mathcal A=\bigcup_{s>0}\operatorname{ran}e^{-sL}\). A key distinction is that sums of products landing in \(\mathcal A\) can come from antisymmetric coefficients among the low eigenfunctions. RU treats these correctly.

In detail, if \(u_i\in\mathcal A\) and \(y=\sum_i g_i u_i\in\mathcal A\), then
\[
       u_i=\alpha_i1+\sum_{j\ {\rm retained}}d_{ij}g_j,\qquad
                 d_{ij}=-d_{ji},\qquad y=\sum_i \alpha_i g_i.        \tag{M1}
\]
Indeed extend the \(q\)-tuple by zeros on the unused letters. In the proof of WC in [the window review](review_windows.md), after the packet argument gives vanishing of the sum of gradient products, one obtains
\[
              e^{-sL}y=\sum_i e^{-s\lambda_i}g_i e^{-sL}u_i
                                                   \qquad(s>0).
\]
The spectral series converge absolutely for positive \(s\). Comparing exponents, WB excludes each sum of two positive energies from the spectrum of a single line, and permits only transposition coincidences of such sums. Every product of two nonzero eigenfunctions is nonzero by open-set unique continuation. The coefficient of \(g_i\phi_j\) therefore vanishes for unretained positive lines, and the retained coefficients satisfy the antisymmetry in (M1). Equivalently this conclusion follows from RU3–RU4, since an identically vanishing gradient product of two positive eigenfunctions would give a single line at their sum. In particular the \(\binom{q+1}{2}\) products \(g_i g_j\), \(i\le j\), are independent even **modulo \(\mathcal A\)**. This stronger quotient is used below.

The joint packet calculation is necessary here. The lower bound for a stack on one common input in UW2 would not itself imply a statement about five different inputs. The actual packet expansion is linear in each input, and its pre-norm error is uniform for bounded low inputs. Thus one sums the expansions, uses the limiting amplitude \(\chi_\nu\sum_i\Gamma(g_i,u_i)\), and only then takes norms. This gives the identity used above, without an assumption that each summand is individually a heat vector after multiplication.

With \(T_0=A,\ T_i=M_{g_i}A\), (M1) implies the genuine low-space statement
\[
       \sum_{i=0}^q T_i x_i\in W
                         \ \Longrightarrow\ x_i\in W\text{ for all }i .
\]
For the marked terms move \(T_0x_0\) to the other side, apply (M1), and use \(A^{-1}(W)=W\) as an inverse-image statement. The marked sum is in \(W\), hence so is the unit input. This confirms RU5 and its analogue for every subset of the cluster. It does not say the individual moves preserve \(W\).

## 4. A two-step count modulo heat

Let \(Z\) be an arbitrary auxiliary Hilbert space and \(V\subset\mathcal E\otimes Z\) a finite-dimensional subspace. Set
\[
 \begin{gathered}
  P=Q_0\otimes I,\qquad
  \mathcal A_Z=\bigcup_{s>0}\operatorname{ran}(e^{-sL}\otimes I_Z),\qquad
  \mathcal T(V)=\sum_{j=0}^q(T_j\otimes I_Z)V,\\
  a=\dim PV,\qquad c=\dim(V\cap(\mathbb R1\otimes Z)),\qquad
  h=\dim V-a-c .
 \end{gathered}
\]
The quotient by \(\mathcal A_Z\) is algebraic. It need not have a Hausdorff Hilbert-space topology. Write \([E]_{\mathcal A_Z}\) for the image of a subspace in this quotient. Then
\[
 \begin{split}
  \dim [\mathcal T(V)]_{\mathcal A_Z}
             &\ge q a+\tfrac{q+1}{2}h,\\
  \dim P\mathcal T(V)
             &\ge (q+1)a+\tfrac{q+1}{2}h,\\
  \dim[\mathcal T^2(V)]_{\mathcal A_Z}
             &\ge \binom{q+1}{2}\dim V .                           \tag{M2}
 \end{split}
\]

**Proof.** Let \(V_0=V\cap(W\otimes Z)\). In a relation among the \(q\) marked images modulo \(\mathcal A_Z\), slicing in \(Z\) and applying (M1) puts every input in \(W\otimes Z\). A complement of \(V_0\) inside \(V\) therefore contributes \(qa\) independent directions modulo heat and the low-input images.

The projection of \((A\otimes I)V_0\) to \(G\otimes Z\) is a space \(H\) of dimension \(h\). The remaining constant components give marked outputs in \(\mathcal A_Z\). On \(G\otimes H\) the marked products factor through the orthogonal symmetrizer \((I+\mathrm{swap}_{12})/2\) on the first two \(G\) factors. The resulting symmetric products embed modulo \(\mathcal A_Z\) by (M1), tested against arbitrary auxiliary slices. The compression of the symmetrizer to \(G\otimes H\) has trace \((q+1)h/2\). The identity contributes \(qh/2\). For each unit \(w\) of an orthonormal basis of \(H\) the sum of \(\langle g_j\otimes w,\mathrm{swap}_{12}(g_j\otimes w)\rangle\) over \(j\) is one, giving \(h/2\) from the swap. Eigenvalues of this compression lie in \([0,1]\), so the trace is a lower bound on rank. This proves the first line.

The kernel of \(P\) lies in \(\mathcal A_Z\), and the projected unit move supplies \(a\) independent heat directions since \(Q_0\) commutes with the injective heat. Adding these to the independent classes gives the second line, which specializes to the first inequality of RU9. If \(1\otimes Z_c\) is the constant-sector part of \(V\), then \(\mathcal T(V)\) contains \(W\otimes Z_c\). Thus the new \(h\) is at least \(qc\). The first and second lines applied successively give
\[
       q\big((q+1)a+\tfrac{q+1}{2}h\big)+\tfrac{q+1}{2}qc
                       \ge \tfrac{q(q+1)}2(a+h+c).
\]
This proves the third line. In particular for \(q=5\) the two-step lower bound 15 holds modulo heat, strengthening the projection-only version of RU9. \(\square\)

This count has the correct minimum for a one-dimensional constant starting space. Its only two-step products outside heat are the symmetric products of the \(q\) eigenfunctions. The use of eigenfunctions separately is important for this last equality.

## 5. A simultaneous formula from 17 to 26 modes

Let \(p\) be any integer from 1 to 10. Write \(q_i\) for the number of the new \(p\) lines on factor \(i\), so \(q_1+q_2=p\), and define
\[
       h=\#\{i:q_i>0\},\qquad
       C_p=\prod_{i:q_i>0}\binom{q_i+1}{2}.
\]
For the given finite time list let \(s\) range over the **distinct positive** sums with repetitions permitted, and let \(\ell(s)\) be the minimum number of listed steps yielding \(s\). Set
\[
                 F(z)=\sum_{s>0} z^{\ell(s)} .
\]
The series called \(P\) in the window review is \(1+F\). Here \(P\) in Section 4 denotes a projection only.

**Theorem RM.** On the single density and relative scaling of Section 1, every six-observation comparison of \(V_{16+p}\) satisfies, at each root and each integer \(D\ge2h\),
\[
       \boxed{\quad |B_D(o)|\ \ge\
          C_p [z^{D-2h}]\frac{1+F(z)}{1-pF(z)} .\quad}              \tag{M3}
\]
With \(p=10\) this includes \(225\cdot11^{D-4}\) for every list. With \(p=1\) the independent one-factor bound \(1+2^{D-1}\) of U4+ also remains in force. These lower bounds are for the graph at fixed nonzero spacing. The graph is not assumed to reproduce unmeasured simultaneous products.

### The rows and the initial dimension

Use the even space on each active factor and the constant on an inactive factor. This tensor space lies inside the pair space because the square of \(f\otimes f\) has nonzero coefficients on every even-even line and the corresponding sums are distinct. It is invariant under each marked multiplication and each heat used here. At order six the Gram matrices of two propagated halves with at most three insertions give the isometry on triples agreeing on pairs. Restricting to this tensor space and then taking adjoints yields the moves \(S_t,M_b S_t\) for the product heat on the active tensor and each of the \(p\) single-factor multipliers \(b\). Each move raises the radius of the site-row span by at most one as in RU6. The root row has nonzero constant coefficient. These statements need no global commutation of the microscopic operators.

Let \(Q\) be the product of the \(Q_i=\Pi_{W_i^\perp}\) on the active factors, and \(\mathcal D=\bigcup_{s>0}\operatorname{ran}S_s\) there. We claim that after \(2h\) steps at a fixed listed time the projected row span contains \(C_p\) vectors independent modulo \(\mathcal D\). With one active factor this follows directly from (M2). With two, use two moves on factor one, followed by two on factor two. The first two moves have a common second-factor heat \(A_2^2\). Projecting by \(Q_1\otimes I\) after these moves gives dimension at least \(\binom{q_1+1}{2}\) by (M2). The first-factor heat \(A_1^2\) common to the next two moves is injective and commutes with \(Q_1\). Apply the last line of (M2) to the second factor with this projected and heated first factor as auxiliary. It gives at least \(C_p\) independent images modulo second-factor heat. Applying \(Q_2\) changes these only by a second-factor heat vector. Every joint heat vector is a second-factor heat vector, so independence holds also modulo \(\mathcal D\). This argument makes no claim that the entire kernel of \(Q_1\otimes Q_2\) lies in the joint heat range. That would be false for arbitrary infinite strips. Only the **last factor's** one-sided heat range is used to pass from (M2) to the joint conclusion.

Choose representatives \(v_1,\ldots,v_{C_p}\) in the actual row span whose \(Qv_j\) have the claimed independence. The projection is used for testing these representatives. It is not inserted between physical steps.

### Marked histories at one fixed cost

For any finite family of vectors \(x_{b,s}\) and positive times \(s\), one has
\[
       Q\sum_{b,s}M_b S_s x_{b,s}\in\mathcal D
             \quad\Longrightarrow\quad
            \sum_s S_s Qx_{b,s}=0\quad\text{for each }b.            \tag{M4}
\]
This is the variable-time form of RU7. For two factors slice against any eigenvector of the opposite factor outside its low space. The terms marked on that opposite factor are heat vectors in the factor being tested. Restoring the finitely many discarded low modes in the tested factor costs only heat vectors there. Applying (M1) shows that each tested input sum has zero high projection in this slice. All opposite high slices give (M4), and reversing the factors gives it for every letter. The one-factor case follows directly from (M1). In particular with a common time \(t\), adding the unit move supplies \(p+1\) independent projected images from a complement to the kernel of \(Q\), as in RU8. The uniform 11-move recurrence is therefore valid for the full band.

Form ordered histories of blocks \(M_b S_s\) starting from one of the \(v_j\), with integer cost equal to the sum of the \(\ell(s)\)'s. At cost zero use just the initial vectors. At each **fixed** cost the projected histories are independent modulo \(\mathcal D\). For induction apply (M4) to a putative relation, grouping the last block applied by letter and total time. For each letter choose the smallest numerical time \(s_0\) with a nonzero coefficient group. Cancelling the injective \(S_{s_0}\) gives its projected coefficient as a sum of strictly positive heat translates of the other groups, up to sign. This lies in \(\mathcal D\), contradicting independence at cost \(N-\ell(s_0)\). One must keep the total cost fixed but may vary the number of marks. Time differences are used only inside the smooth heat range in this argument.

Allow one last plain heat \(S_s\), including \(s=0\). At a fixed total cost the resulting projected vectors are ordinarily independent, by the same least-time cancellation followed by the modulo-heat independence just proved. A block with time \(s\) is realized by one marked step and \(\ell(s)-1\) units, choosing any fixed shortest representation of \(s\). The plain heat costs \(\ell(s)\) or zero. Thus all the vectors counted are available in the stated radius. Counting ordered marked blocks and the final optional heat gives (M3).

### Arithmetic and comparison of constants

There are polynomially many distinct sums of any bounded cost, by the spanning count of nonnegative integer tuples in the list. The radius of convergence of \(F\) is at least one, \(F(0)=0\), and \(F\) grows to infinity as \(z\) tends to one along the real interval. Let \(\rho_p\in(0,1)\) solve \(pF(\rho_p)=1\). Equality in the complex triangle inequality for another zero of the denominator on that circle would force every term to have positive real phase, excluded by the positive linear coefficient. The simple pole therefore gives
\[
   \liminf_{D\to\infty}\rho_p^D |B_D(o)|
       \ \ge\ C_p\rho_p^{2h}
                 \frac{1+1/p}{p\rho_p F'(\rho_p)} .                \tag{M5}
\]
The original RU10 count with a fixed initial marked time, without free terminal heat, has generating function \(10z/(1-10F)\) per seed. Its coefficient asymptotic \(z_*^{-N}/F'(z_*)\) is correct. Formula (M5) improves that prefactor by \(11/(100\rho_{10})\ge121/100\), using the stronger seed and terminal heat. Both arguments give the same exponential base.

For any list, at least one sum has shortest length exactly \(j\) for every \(j\ge1\), namely \(j\) times the largest listed step. Hence \(F\) dominates \(z/(1-z)\) coefficientwise and (M3) gives \(C_p(p+1)^{D-2h}\). An independent sublist of rank \(r\) instead gives the real-variable estimate \(F(z)\ge(1-z)^{-r}-1\) on \(0<z<1\), since additional steps can shorten old sums. Therefore
\[
              \rho_p^{-1}\ge\frac{1}{1-(p/(p+1))^{1/r}} .
\]
Equality holds for a rationally independent list after removing duplicates. If a distinct step lies outside the sublist, it either contributes a new sum or strictly reduces the cost of an old one, making this last comparison strict. No Diophantine spacing hypothesis, lower bound on time differences, or common bound on the jump caps across lists is used. Those arithmetic mesh issues belong to the five-observation interpolation. The base in (M5) is exact for the algebraic span of the indicated \(p+1\) kinds of moves from a nonzero starting vector in the active space. Every word reduces to this ordered block form with minimal cost at most its length, giving the matching upper growth exponent from the partial sums of the coefficients in (M3). This does not establish attainability by an actual stochastic graph.

For illustration, one time gives \(F=z/(1-z)\). Two independent times give \(F=(1-z)^{-2}-1\), hence base \(p+1+\sqrt{p(p+1)}\), equal to \(2+\sqrt2\) and \(11+\sqrt{110}\) for the 17- and 26-mode bands. The commensurable pair \(t,2t\) gives \(F=2z/(1-z)\) and base \(2p+1\), because the shortest length yielding \(jt\) is \(\lceil j/2\rceil\). Thus rational rank alone does not determine the exponential growth rate of the restricted word span.

## 6. Verification scope

I checked the symmetric-square multiplication matrix for the ordered generators \(xy,xz,yz,x^2-y^2,x^2-z^2\) by exact polynomial coefficients in the fifteen quartic monomials. The determinant has absolute value one. I also counted distinct sums directly through length eight for one time, two independent formal generators and the integer steps 1 and 2, verifying the three coefficient formulas for each \(p=1,\ldots,10\). The two-step inequalities in (M2) were checked on 1,080 small integer choices of \(q,a,c,h\). These finite checks supplement the arguments about the metric, the projections and the limiting exponential rates.
