# Review of finite recognition and two invisible eigenvalues

**Verdict.** The main tree test [R2](recognition.md), the Jacobi obstruction to an \(F_\sigma\) test, the 16-site example [H](recognition_hidden.md), and the positive definite 34-site example [P2](recognition_positive.md) pass the checks below. The revised R2 includes the nonempty step hypothesis and the padding qualification for a negative complementary upper bound. The two examples actually force the hidden obstructions from finite records through five. Sections 2–4 prove this strengthening, including initially unbounded comparison labels.

## 1. Quantifiers and compactness in R2

The step set is nonempty. It may be finite or countably infinite. One fixed reference step supplies the concentration constants. Its lazy operator has spectrum in \([0,(1+r)/2]\) off constants even when the original step has eigenvalue \(-1\). The lower bound on the average squared Euclidean row norm of the \(k\)-step probabilities follows from Cauchy–Schwarz on at most \(D_k\) destinations. The resulting inequality gives \(\sum_i w_i^2\ge1/(2D_{k_0})\), hence the stated largest mass lower bound. The centered indicator estimate at this atom gives the uniform tail of the ordered masses. No lower bound on all masses, all positive entries or nonzero label values is used.

At a fixed label cap \(M\), one integer at a node belongs to each initial step-accuracy pair. A branch fixes these integers **before** passing to any limit of finite matrices. Its witnesses at different levels need not be compatible. A countable tree can lose vertices at only countably many distinct successor stages, and any stabilization without loss persists. A surviving vertex at stabilization has a surviving child. Conversely a branch survives every deletion by transfinite induction. Thus the quantifier is existence of a single \(M\) with the root surviving all countable stages. Feasibility at every depth without this survival test would permit an infinitely branching tree of arbitrarily long finite branches. The argument gives a reduction to survival, with no converse descriptive-complexity hardness result.

For necessity of (R2.6), \(p_m(A_s)-V p_m(T_s)V^{\mathsf T}\) on the full space is zero on the band and is the \(m\)-th power of a positive semidefinite contraction on its complement. The lower spectral bound \(-1\) is enough. Its limit is exactly the complementary spectral projection at \(\beta_s\). Weighted diagonal convergence follows by domination by one. Principal compression of the full polynomial dominates the polynomial of the finite compression entry by entry, by nonnegative path weights. The band subtraction has exactly the original diagonal on the retained slots. One must allow a negative finite difference. There is no error factor growing with the selected powers in this necessity argument.

Conversely, for any slot \(i\) of positive limiting mass and a fixed included step, subinvariance and symmetry imply \(A_s(l,i)u_i\le u_l\) in every array. Thus the squared column tail past \(D_k\) is bounded by \(h_k/u_i^2\), uniformly at sufficiently large levels. Mass convergence makes \(u_i\) uniformly positive there. This proves strong convergence on the occupied limiting space. No uniform estimate on columns indexed by disappearing masses is needed, since the limiting occupied space is decoupled from them and all array norms are at most one. Fixed polynomial degrees now suffice for convergence of the endpoint tests. The limiting full-band difference is positive semidefinite, so a limiting endpoint projection of zero weighted diagonal sum vanishes on every occupied coordinate, even if the endpoint is accumulated by other spectral values. The finite word errors tend to zero separately at each fixed word. For geometry, every finite union subgraph eventually has all its positive edges witnessed, using at most one step per edge. The reference step is connected by simplicity of the stationary direction. Rooted compactness on finite connected exhaustions suffices for a common placement.

**One padding caveat.** Replacing the bound in (R2.3) by a prescribed \(\gamma_s<\beta_s\) while simply padding with zeros works for \(0\le\gamma_s<\beta_s\). If arbitrary negative \(\gamma_s\) are intended, use
\[
              A_s\preceq\gamma_s D_+
                         +V(T_s-\gamma_s I)V^{\mathsf T},
       \qquad D_+=\operatorname{diag}(1_{\{u_i>0\}}).
\]
Choose the occupied set by a finite disjunction. The limiting inequality on every fixed finite set of positive slots is unchanged. There is even a closed polynomial formulation for negative \(\gamma_s\). The matrix
\[
   \operatorname{diag}(u)\big[\gamma_s I+
               V(T_s-\gamma_s I)V^{\mathsf T}-A_s\big]
                  \operatorname{diag}(u)
\]
must be positive semidefinite. This is precisely the unpadded inequality on the occupied slots, with no restriction on an irrelevant zero block. Without a qualification, take a one-site model with band \(1\), \(T_s=1\), \(J>0\), and \(\gamma_s=-1/2\). The complementary bound is vacuous in the model. At a level with \(N>1\), the unmodified finite inequality would imply \(0\le A_s(i,i)\le-1/2+(3/2)u_i^2\) for each slot. In fact once \(N>3\) this contradicts \(\sum u_i^2\le1\). The original endpoint test has strictly positive \(\beta_s\) and is unaffected.

**The Jacobi family.** For each \(k\ge1\) the return probability is \(c+(1-c)\int t^k\,d\rho(t)\). In the split-root model the odd sign eigenfunction has square equal to \(1/c\) times the split-root indicator. Multiplying alternatingly by the sign and propagating verifies the factor \(c^{1-l}\) in every word of \(2l\) such letters. In an arbitrary comparison the second and third moments make \(f^2-1\) orthogonal to the two-dimensional band. The positive moments of its spectral measure determine that measure away from zero, hence determine the atom at \(\beta>0\) even with negative spectrum allowed. If the comparison labels are initially only square integrable, absolute integrability of the four-letter all-unit-wait word already gives \(f\in L^4\) by §2. The continuous preimage of admissibility is the dense \(G_\delta\) of laws with zero atom at \(\beta\), whose complement is dense and meagre. The Baire argument rules out \(F_\sigma\) in the stated record topology. It gives no hardness theorem for the special trees produced by the finite tests.

## 2. Finite records suffice for H and P2

**Proposition RH.** Keep each source's prescribed Hilbert band, its common identification and action, and the weak upper bound on the orthogonal complement. To force impossibility above the threshold and the invisible eigenvector at equality it suffices to require the following finite tensor sets. Wait sequences are in order. Each tensor allows arbitrary band letters, including the unit.

| Source | Fifth tensors | Additional fourth tensors |
|---|---|---|
| H | \((1,1,1,1)\) | \((1,k,1)\), \(k=2,3,4\) |
| P2 | \((1,1,1,1)\), \((1,1,2,1)\) | \((1,k,1)\), \(k=4,5\) |

The same finite sets characterize existence with the exact complete cutoff in the two one-parameter families. Below their thresholds the source itself works. At equality the forced vector is invisible to all propagated words of the comparison, including longer words whose values were never specified. The comparison requires only a reversible Markov step and positive masses, with no sign restriction on its spectrum, no holding or edge floor, no bound on the geometry and no initial label bound beyond the Hilbert band and absolute integrability of the prescribed word products. The proof also applies to reversible probability kernels with almost-everywhere statements.

For an eigenlabel \(v\) with nonzero multiplier \(b\), positivity and Jensen give \(P(|v|^j)\ge |b|^j|v|^j\) for \(j\ge1\), allowing an infinite nonnegative integral before the estimate. Starting at the last observation and conditioning backwards,
\[
  \mathbb E\prod_{i=0}^{m-1}|v(X_i)|
       \ \ge\ |b|^{m(m-1)/2}\int |v|^m .
\]
Thus absolute integrability of the fifth all-unit-wait tensor gives \(L^5\) for every eigenlabel and hence the finite band. The same argument at four suffices in the Jacobi example. This reasoning only uses \(P\) preserving order, not a sign of its quadratic form.

For the two finite sources write
\[
  \mathcal K_j=\operatorname{span}\{P_0^a(uv):1\le a\le j,\ u,v\in V\},
                 \qquad j=1,2.
\]
The band belongs to \(\mathcal K_1\) by invertibility of its prescribed step. With \(T=P_0|_V\) and using the same letters for their images, the fourth tensor at \((1,a+b,1)\) on \(T^{-1}u,v,w,T^{-1}z\) gives
\[
                \langle P^a(uv),P^b(wz)\rangle .
\]
The fifth tensor at \((1,a,b,1)\) with central letter \(g\) gives \(\langle P^a(uv),g P^b(wz)\rangle\). These identities use reversibility and the prescribed action. Hölder and the Markov contractions justify all products. Unit insertion and reversal supply any missing symmetric choices. Both finite tests therefore identify \(\mathcal K_2\) by a Gram isometry \(J\), preserving the step from \(\mathcal K_1\) into \(\mathcal K_2\). H gives the multiplication compression on \(\mathcal K_1\). P2 also gives the mixed entries between \(\mathcal K_1\) and \(\mathcal K_2\). The fourth tensor at central wait five for P2 gives the last entries of the full quadratic form of \(P\) on \(J\mathcal K_2\), since \(a+b+1\le5\). This last assertion concerns a compression and makes no invariance assumption.

## 3. The 16-site example

The original four-class block has trace \(a+p+d+a\), the claimed null direction, eigenvector \(g\) at \(1/2\) and the stationary vector. Its fourth eigenvalue is \(-3/14\). The two coupled blocks have characteristic polynomial \(\lambda^2+\kappa\lambda-tq/2\). At \(1/20\) this is strictly positive even at the smallest \(\kappa=.11\), and it is negative at zero. The selector is null and \(XY\) has multiplier \(\theta\). The satellite signs and leaf marks have multipliers \(a,b\). Detailed balance uses \(\pi_S(1-a)=\pi_H a,\ \pi_H q=\pi_L t,\ \pi_T(1-a)=\pi_L a\). The resulting dimensions are \(3+2+4+4=13\) reached and three missing. All parameters meet the claimed bounds throughout the interval.

For the finite transfer, \(A=\operatorname{span}\{\chi_C,\chi_D,g\}\subset\mathcal K_1\). Indeed \(P_0s^2,P_0r^2\) give the first two indicators, and \(g\) is not constant on the two unions. The space equals the aggregate range and is invariant, hence \(JA\) reduces \(P\) using only the step identity on \(\mathcal K_1\). The nonnegative images of \(\chi_C,\chi_D\) are orthogonal and sum to one, hence are indicators. Jensen puts \(s,r\) on their respective unions. In fact \(a^2s^2\le(a/\pi_S)\chi_C\), and similarly for \(r\). Reversibility gives \(\int s^2P\chi_D=0\) and its reverse, proving the required absence of communication.

Let \(v=|s|/\int|s|-|r|/\int|r|\). On the supports of the two terms every generator of \(A\) has its modeled value at \(S,T\) respectively, using \(\chi_C,\chi_D,P\chi_D\) as the spanning triple. The projection onto \(JA\) is exactly \(Je\) of (H1), since the inner product against every aggregate is the difference of those two values. Positivity gives \(\langle v,Pv\rangle\ge a\|v\|^2\). The model has \(\langle e,P_0e\rangle=a\|e\|^2\), and the spectral top on \((JA)^\perp\) is \(a\), with equality confined to \(s,r\). The latter uses \(b,\beta<a\) and the fact that \(g,1\in JA\). Subtraction therefore forces \(v-Je\in\operatorname{span}\{s,r\}\). This is the crucial step forcing \(Je=0\) on the two remaining sets, so (H1) recovers the four classes. Pairing \(Je\) against the two unions gives their individual satellite masses. The equation for \(PJe\) then gives \(P\chi_S=a\chi_C,\ P\chi_T=a\chi_D\), since there is no entrance from the opposite union by reversibility. All aggregate rows now have their stated values.

The four identities \(P f_i^2=(P\chi_D-a\chi_D)/\pi_L\) belong to this finite transfer. They bound the four marks by Jensen, and pairing with \(\chi_S\) puts them off \(C\). The vectors \(X,Y\) are in \(\mathcal K_1\) by their respective propagated products. Conditional Cauchy–Schwarz makes them vanish on \(S\), the measured multiplication by \(g\) puts them on \(H\) by its strict maximum there off \(S\), and their norms saturate \(|X|,|Y|\le1\) there. This gives two actual signs. Their product \(Z=XY\) is orthogonal to the band because all labels are constant on \(H\) and \(\langle X,Y\rangle=0\).

The pointwise transfer of \(U,W\) in H can be avoided. Integrate \((1+XX')(1+YY')\) over directed stationary transitions with both endpoints in \(H\). One obtains
\[
 0\le p\pi_H+\langle X,PX\rangle+\langle Y,PY\rangle
                         +\langle Z,PZ\rangle
      =-\theta\pi_H+\langle Z,PZ\rangle .
\]
The two single-sign quadratic forms are \(-\kappa\pi_H\) by the isometry and step on \(\mathcal K_1\). This proves the obstruction using just the indicated waits.

## 4. The 34-site positive definite example

The aggregate spectral bound follows from \(p-\sqrt{eA}-\sqrt{qt}>.0708\) and the three larger row bounds. For the coupled blocks the extreme character values are \(.0095,.0415\). The absolute off-diagonal sums are at most \(.003\) for each character row and \(.0015\) for each leaf row of diagonal \(.005\). Thus all these blocks are strictly positive, with upper endpoint at most \(.0445\). The leaf kernel bracket is positive since \(d-c>9(b-c)\). The split between the nine observed signs, the proper characters and their corresponding leaf monomials, the residual leaf space, the aggregate functions and the triple character accounts for all 34 dimensions. The nine signs separate the 24 leaf states and vanish off that class. Invertibility of the finite source step puts the observed multiplication algebra on the reached space. This gives all leaf indicators and then all six proper characters by (P2.4). The triple character is an eigenvector and every observed label is constant on its support, giving reached dimension 33.

For the shorter test, the four-class partition in P2 §1 needs only the propagated squares and the band action. Positivity gives \(Q_i=P i^2=P i\ge0\), and they sum to one. Orthogonality of \(Q_s,Q_r\) forces \(Q_l=Q_r=0\) on the support of \(s\), and \(Q_s=Q_h=0\) on the support of \(r\), using the strict positive coefficients of the relevant two rows. These two supports are disjoint. The equations (P2.1) then give \(s=1\) or \(r=1\) on the respective support. Off them \(Q_s=A h,\ Q_r=z l\) make \(h,l\) nonnegative, disjoint and summing to one. The signs have become bounded automatically as well, since the source identity
\[
               \sum_{J,m}P f_{Jm}^2=9P\chi_L\le9
\]
transfers, and \(b^2 f_{Jm}^2\le P f_{Jm}^2\).

Every needed \(X_I\) and \(U_{JI}\) belongs already to \(\mathcal K_2\). Each \(U_{JI}\) is a product of two observed signs divided by three. For a fixed proper \(I\), let \(k\in\{1,2\}\) be the number of pairs containing it, and \(U_*=\sum_{J\supseteq I}U_{JI}\). The two-dimensional block on \(X_I,U_*\) has determinant \(\lambda_I c-ktq/3>0\) by the preceding strict positivity. The two vectors \(U_*,P_0U_*\) are independent since the latter has \(X_I\) coefficient \(kq/3\). Applying the invertible block gives independence of \(P_0 U_*,P_0^2 U_*\), both available. The differences of the \(U_{JI}\) are recovered at one power because they have eigenvalue \(c>0\). This proves the assertion for every needed character and monomial.

Take \(Q=P(f_{Ji}f_{Jj})\in J\mathcal K_1\) and take \(W\in J\mathcal K_2\) to be the image of its modeled restriction to \(H\), either \(q\chi_H\) or \(q X_I\). The actual class indicator \(h=\chi_H\) has been recovered. The measured entries give
\[
        \|hQ-W\|^2=\langle Q,hQ\rangle
                   -2\langle W,hQ\rangle+\|W\|^2=0
\]
since the corresponding source quantity vanishes. This uses the two indicated fifth tensors and the ordinary Gram isometry. No fifth insertion between two second powers is needed. Thus all proper \(X_I\) are supported in \(H\) and the conditional Gram matrix (P2.6) holds in the comparison. Its positivity and the known norms force signs of absolute value one on \(H\), and the rank-one equality gives \(X_{ik}=X_iX_k\). In particular \(Z=X_1X_2X_3\) has mean zero by \(\langle X_{12},X_3\rangle=0\) and is orthogonal to the band. Here one also uses that the nine observed signs vanish on \(H\), as follows directly from \(\langle f_{Jm},h f_{Jm}\rangle=0\) by the first fifth tensor.

Integrate the forbidden-flip expression of P2 §4 over directed stationary transitions with both endpoints in \(H\). Each proper character term is now a measured quadratic form \(\langle X_I,P X_I\rangle=\pi_H\lambda_I\). The finite tests supply this form by §2. The combined value of all terms except the triple is
\[
    \pi_H(p-\lambda_1-\lambda_2+\lambda_3+
                      \lambda_{12}-\lambda_{13}-\lambda_{23})
                           =-\theta\pi_H .
\]
This leaves \(\langle Z,PZ\rangle\ge\theta\pi_H\) exactly as for the full data.

In both examples \(\|Z\|^2=\pi_H>0\). At \(\theta>\beta\) the weak complementary upper bound is impossible. At equality the positive semidefinite operator \((\beta I-P)|_{V^\perp}\) annihilates \(Z\). Moreover \(PZ=\beta Z\) and \(M_j Z=c_j Z\) for every observed label \(j\), since each is constant on \(H\). The span of \(Z\) reduces all these operators and is orthogonal to one. This proves invisibility for every length in the finite-test comparison itself. The argument needs no assumption that words beyond the tested lengths equal the original record. \(\square\)

## 5. Numerical scope

For [H](recognition_hidden_checks.py) the exact checks passed at \(\theta=.070,.083,.090,.101,.110\). For [P2](recognition_positive_checks.py) they passed at \(.056,.059,.060,.061,.064\). H uses rational orthogonalization, P2 uses reduction modulo \(1000003\) for the rank lower bound and a separate orthogonal direction for the upper bound. The finite calculations test only the source matrices. The arbitrary-comparison conclusions follow from the preceding analytic arguments.
