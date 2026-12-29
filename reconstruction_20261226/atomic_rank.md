# Site lower bounds without identifying the continuum image

26 December 2026. These results remove the joint-image hypothesis of [Theorem N](cardinality.md) by using **finite delayed observations**, or static information when the relevant products are already retained. They apply to arbitrary configurations of the transported band values, with no assumed uniform bound on individual site values or inverse masses.

## 1. Main conclusions

Let \(M\) be a closed connected smooth Riemannian manifold, of dimension \(d\), with normalized volume and positive Laplacian \(H\). Write \(H_t=e^{-tH}\) for the fixed positive step. A finite comparison has positive stationary masses and a reversible stochastic transition \(P\), and carries the real retained probes under a unital linear isometry. Observations are stationary tensors as in [the repeated-observation note](time_moments.md), including zero gaps when stated. All lower bounds count **distinct evaluations of the specified probes**, hence also sites. Site identifications with points of \(M\) are unnecessary.

1. On **every** such smooth manifold there is a finite cutoff beyond which the static fourth tensor, the band action, and just the two delayed fourth tensors with central gaps 1 and 2 suffice to force \(N\ge c(1+t^{-d/2})\). A checkable trace inequality can certify this already at smaller cutoffs. No pair product need belong to the band. If the chosen pair products do belong, static fourth and the band action suffice for this criterion.
2. At **any** cutoff, if some \(q\) real probes have independent differentials at just one point, a fixed finite protocol forces \(N\ge c(1+t^{-q/2})\). For \(q\ge2\) one may take tensors through \(2q+2\) insertions with only zero or unit gaps. In dimension four, local rank four at one point therefore suffices with order ten. Below, the proof actually gives a criterion based on one observable squared simplex volume and three types of error bounds.
3. For any finite all-wait realizability problem of [Theorem B](time_moments.md) through \(2r\) or \(2r+1\), \(2r\ge2d+2\), with local differential rank \(d\) and finite reached rank, this lower estimate matches the upper bound from [Theorem U](bounded_degree.md). The trace test often reduces the requirement to four. For real-analytic metrics the same matching upper bound holds for each fixed finite protocol by [Theorem UA](atomic_audit_protocols.md).
4. [The warped example](atomic_rank_warped.md) has a four-dimensional source but fixed-horizon cost of order \(1+t^{-1/2}\). Its visible differential rank is one. Accordingly, a universal four-dimensional site lower bound needs a visibility hypothesis even when delayed observations are included.
5. At fixed positive step, the [horizon theorem](atomic_rank_horizon.md) determines the least number of sites through four insertions to within a bounded additive constant as the wait horizon grows, and gives a single countable model for all waits. There are also two distinct sharp five-insertion growth laws under a sign symmetry. Section 6 below gives a finite test using only strictly positive gaps under a uniform return condition.

No step is sent to zero to obtain equivalence. The lower estimates hold separately at every sufficiently small positive value, with constants uniform on that interval. Add the constant term by adjusting constants and using \(N\ge1\) at larger times. Under a common geometric rescaling \(R^2g\) and cutoff rescaling the dimensionless parameter is \(t/R^2\).

## 2. A finite convex estimate for stationary chains

Let \(X,Y\) be two consecutive states of any stationary finite chain, with masses \(\pi_i>0\). Use any tuple \(F\) of \(q\) real functions on the states; it can be unbounded as the model varies. Put
\[
 \xi=F(Y)-F(X),\quad
 m_i=\mathbb E_i\xi,\quad
 M_i=\mathbb E_i\xi\xi^\top,\quad
 b_i=\min_{|v|=1}\mathbb E_i|v\cdot\xi|,
\]
where \(\mathbb E_i\) conditions on \(X=i\). Let \(Z\) be the set of distinct \(F(i)\), \(n=|Z|\), and \(a_z=\sum_{i:F(i)=z}\pi_i b_i\).

**Lemma R1.** For \(q\ge1\),
\[
       \|a\|_{\ell^{q/(q-1)}(Z)}\le 2\,\mathbb E|m_X|,
\qquad
       \mathbb E b_X\le2 n^{1/q}\mathbb E|m_X|,
\tag{R1}
\]
using the supremum norm at \(q=1\). Consequently, with \(B_4=\mathbb E|\xi|^4\),
\[
 n^{1/q}\ \ge\
    \frac{(\mathbb E\lambda_{\min}(M_X))^{3/2}}
          {2\,\mathbb E|m_X|\sqrt{B_4}} .
\tag{R2}
\]
Use (R2) when its numerator is positive. The proof then shows that both denominator factors must be positive as well. Neither reversibility nor a continuum model is needed here.

**Proof.** Given any positive numbers \(r_z\) with \(\sum_z r_z^q=1\), construct a convex 1-Lipschitz function \(U\) on \(\mathbb R^q\) whose subgradient at \(z\) contains a set of diameter at least \(r_z\). Let \(\sigma\) be uniform probability on the Euclidean unit ball and minimize over \(h\in\mathbb R^Z\)
\[
    \int\max_z (v\cdot z-h_z)\,d\sigma(v)+\sum_z r_z^q h_z .
\]
The objective is invariant under adding a common constant. With \(\min h_z=0\) the integral is bounded below by \(-\max_z |z|\), and the positive linear term controls the largest height, so a minimum exists. Ties in the maximum have probability zero since all points in \(Z\) are distinct. Differentiation in each height at the unrestricted minimum gives winning sets \(K_z\) of measure \(r_z^q\), taking ties in the closed sets. Each set has diameter at least \(r_z\) by comparison with a ball about a point in it. The function
\[
          U(x)=\sup_{|v|\le1}\left(v\cdot x-\max_z(v\cdot z-h_z)\right)
\]
equals \(h_z\) at \(z\), and every \(v\in K_z\) is a subgradient there.

Take two slopes \(v_z^\pm\) at distance at least \(r_z\), with midpoint \(c_z\). For \(F(i)=z\) the two supporting inequalities give
\[
     \mathbb E_i[U(F(Y))-U(z)]
        \ \ge\ c_z\cdot m_i+
              \tfrac12 \mathbb E_i|(v_z^+-v_z^-)\cdot\xi|
        \ \ge\ -|m_i|+\tfrac12 r_z b_i .
\]
The left side averages to zero. Thus \(\sum_z r_z a_z\le2\mathbb E|m_X|\); by continuity allow zero components, and take the dual norm. This proves (R1). Choose a minimizing direction in \(b_i\). Hölder interpolation on that one-dimensional increment gives
\[
    \lambda_{\min}(M_i)
          \le b_i^{2/3}(\mathbb E_i|\xi|^4)^{1/3}.
\]
Average and apply Hölder again to obtain (R2). \(\square\)

**Projection variant.** For \(b\ge q\) coordinates, use the \(q\)-th largest eigenvalue \(\lambda_q\). There is a fixed subset of \(q\) coordinate indices, possibly depending on the finite model, whose principal block has mean least eigenvalue at least \(\mathbb E\lambda_q(M_X)/\binom bq\). Indeed for each \(i\), take \(E\) with orthonormal columns along a top \(q\)-plane of \(M_i\). Then \(M_i\ge\lambda_q(M_i)EE^\top\). For a set \(S\) of \(q\) rows, the smallest eigenvalue of \(E_S E_S^\top\) is at least its determinant, since all eigenvalues are at most one. The sum of these determinants is 1 by Cauchy–Binet. Average and choose a best subset. Formula (R2) therefore holds with the numerator replaced by \(\big(\mathbb E\lambda_q(M_X)/\binom bq\big)^{3/2}\), retaining the original drift and fourth-moment bounds. The number of distinct values of the whole tuple is at least that of the selected subtuple.

## 3. A fourth-order test with two short delays

Write \(F=(f_1,\ldots,f_b)\) for a fixed tuple of probes. For three consecutive states in stationarity put \(\xi_1=F(X_1)-F(X_0)\) and \(\xi_2=F(X_2)-F(X_1)\). Define the four observed scalars
\[
    S=\mathbb E|\xi_1|^2,\quad B_4=\mathbb E|\xi_1|^4,\quad
    D_2=-\mathbb E(\xi_1\cdot\xi_2),\quad
    L_2=\mathbb E(\xi_1\cdot\xi_2)^2 .
\]
The past and future are conditionally independent given \(X_1\), and reversibility gives the same conditional transition in both directions. Hence
\[
   S=\mathbb E\operatorname{tr}M_X,\qquad
   D_2=\mathbb E|m_X|^2,\qquad
   L_2=\mathbb E\operatorname{tr}(M_X^2).
\]
They are recovered from the static fourth tensor and the two central-gap fourth tensors at 1 and 2, with the band action. In detail \(M_{ab}=P(f_af_b)-f_a Pf_b-f_b Pf_a+f_af_b\). Products of two propagated pair terms pair across gap 2, one propagated pair term across gap 1, and the remaining terms are static products on the band. For \(B_4\), terms with a singleton on one side of the gap reduce by the action on the band. If all the \(f_af_b\) belong to the band, exact static fourth moments enforce their transported identities by the squared norms of the differences, and the two extra tensors are unnecessary.

**Theorem R2.** For \(1\le q\le b\), if
\[
               \Delta_q=S-\sqrt{(q-1)L_2}>0,
\]
then, writing \(n\) for the number of distinct evaluations of \(F\),
\[
 n^{1/q}\ge
   \frac{1}{2\sqrt{D_2 B_4}}\,
   \left(\frac{\Delta_q}{(b-q+1)\binom bq}\right)^{3/2}.
\tag{R3}
\]
This is a finite-data inequality with no geometric premise. In particular on the continuum let
\[
       \Gamma(x)=(\langle df_i,df_j\rangle_x)_{ij}.
\]
If
\[
     \left(\int\operatorname{tr}\Gamma\,d\mu\right)^2
       >(q-1)\int\operatorname{tr}(\Gamma^2)\,d\mu ,
\tag{R4}
\]
then \(n\ge c(1+t^{-q/2})\) in every matching model.

**Proof.** For a positive semidefinite matrix,
\[
       \operatorname{tr}M\le
       \sqrt{(q-1)\operatorname{tr}(M^2)}+(b-q+1)\lambda_q(M).
\]
Average, apply Cauchy–Schwarz and use the projection variant of R1, with \(\mathbb E|m_X|\le\sqrt{D_2}\). This proves (R3). For the continuum, the fixed finite list of smooth functions satisfies \(H_t f=f-tHf+O(t^2)\) uniformly, by integrating the heat equation twice and using contraction in the uniform norm. The product formula gives
\[
     m=-tHF+O(t^2),\qquad M=2t\Gamma+O(t^2),
        \qquad B_4\le C t^2 .
\]
The fourth bound follows by applying the same expansion to \(|F(y)-F(x)|^4\) in \(y\) at \(x\), where both the value and the second derivatives vanish. Consequently \(\Delta_q\ge c_1 t\) under (R4), \(D_2\le C t^2\), and the result follows. \(\square\)

At \(q=1\) the criterion needs only one nonconstant probe, one delayed fourth entry \(\langle f^2,P f^2\rangle\), and the static fourth tensor and band action. In higher dimension (R4) can fail because the differential is very anisotropic, even on a smooth embedding. Its failure is not a low-dimensionality test.

### Every sufficiently high complete band passes the test

For \(q=d\), (R4) holds for some tuple in a fixed finite complete band of **every** closed smooth manifold. Here is a construction independent of any preferred embedding. Cover by finitely many small normal coordinate charts \(x_{a1},\ldots,x_{ad}\) in which \(\sum_j dx_{aj}^2\) is as close to \(g\) as desired in relative operator norm. Use smooth \(\chi_a\) compactly supported in these charts with \(\sum_a\chi_a^2=1\), by normalizing an ordinary subordinate partition. Extend by zero the tuples
\[
  \delta\chi_a\cos(x_{aj}/\delta),\qquad
  \delta\chi_a\sin(x_{aj}/\delta).
\]
Their sum of differential squares is
\[
       \sum_a\chi_a^2\sum_j dx_{aj}^2+
                d\delta^2\sum_a d\chi_a^2 .
\]
Fix a sufficiently small positive \(\delta\). Approximate the finitely many resulting smooth functions in \(C^1\) by their finite spectral sums, possible by elliptic regularity and Sobolev embedding. The final tensor of differential squares can be made to lie between \((1-\varepsilon)g\) and \((1+\varepsilon)g\). Its \(d\) eigenvalues relative to \(g\) are the nonzero eigenvalues of \(\Gamma\). Choose \(\varepsilon\) with \(d(1-\varepsilon)^2>(d-1)(1+\varepsilon)^2\). Then (R4) holds strictly. A single cutoff containing these finitely many approximants works, as does every larger complete band. The approximation is used only to choose a test tuple satisfying a strict inequality. All required observations of that tuple and the comparison itself remain exact.

Thus even if the retained polynomial functions have **no nontrivial quadratic identities**, the large cardinality bound can follow from delayed fourth values. In particular this result does not depend on whether the quadratic locus resembles \(M\), or even has its dimension.

## 4. A finite simplex test for any local differential rank

The next test removes the near-isotropy condition. Take exactly \(q\ge2\) probes \(F\), and a stationary path \(X_0,\ldots,X_q\). Define \(\xi_j=F(X_j)-F(X_{j-1})\). The following statistics are finite observations:
\[
 \begin{split}
 J&=\mathbb E\det[\xi_1,\ldots,\xi_q]^2,\quad
 B_{2q+2}=\mathbb E|\xi_1|^{2q+2},\\
 R_1&=\mathbb E(\xi_1\cdot\xi_2)^2,\qquad
 R_2=\mathbb E(\xi_1\cdot\xi_3)^2 .
 \end{split}
\]
Use an additional state \(X_3\) for \(R_2\) if \(q=2\). The determinant is a simplex volume multiplied by \(q!\), since adding preceding columns transforms increments to differences from the initial vertex. Its square is the square of the determinant with one column of units and one row per vertex containing that vertex's \(q\) coordinates. Thus its degree at each time is at most two. Two insertions per time, using constants to pad, give \(J\) within order \(2q+2\) with only zero and unit gaps. The same bound covers the other statistics: \(R_1\) uses at most two factors per time over three times, \(R_2\) at most one per time over four times. For \(B_{2q+2}\), the terms at just one time use static moments. More economically, \(R_1,R_2\) follow from the central-gap pair-product tensors through gap 3 and the band action.

**Theorem R3.** Suppose \(dF\) has rank \(q\) at a single point of the smooth source. Every matching finite reversible model for these statistics, \(B_4\) and \(D_2\) of Section 3, satisfies
\[
                        n\ge c(1+t^{-q/2}) .
\]
In particular it suffices that the transported coordinates be independent in **one open patch of the continuum**. No immersion elsewhere, no injectivity, no control on the hidden evaluations, and no spectral closure of the pair products are required.

**Proof, the continuous statistics.** As before \(M(x)=2t\Gamma(x)+O(t^2)\) uniformly. Every increment has conditional absolute moment of order \(2k\) at most \(C_k t^k\), by the heat Taylor formula through \(k-1\) applied to \(|F(y)-F(x)|^{2k}\) in \(y\) at \(x\), using the uniform bound on its \(k\)-th Laplace power. Thus \(B_{2q+2}\le C t^{q+1}\). We have
\[
          J/t^q \longrightarrow 2^q q!\int\det\Gamma(x)\,d\mu(x)>0 .
\tag{R5}
\]
For a direct finite remainder estimate, expand the squared determinant of the scaled columns \(Z_j=\xi_j/\sqrt t\) as a signed sum of products of entries of \(Z_j Z_j^\top\), one per step. Condition first on the history through \(X_{q-1}\). Its last factor becomes the corresponding entry of \(M(X_{q-1})/t\). Replace this by \(2\Gamma(X_0)\) with \(O(\sqrt t)\) error in \(L^2\): the entries of \(\Gamma\) are smooth, and over a fixed number of steps their differences have \(L^2\) norm \(O(\sqrt t)\) by the same second-moment bound. The product of previous factors has bounded \(L^2\) norm by the fixed-order continuum moment bounds and Hölder. Repeat backward, leaving only the signed contraction of \(q\) copies of \(2\Gamma(X_0)\), equal to \(2^q q!\det\Gamma(X_0)\). This proves (R5) with \(O(\sqrt t)\) remainder. Rank at one point implies positivity on an open neighborhood.

**Proof, transport through the chain.** The statistics \(R_1,R_2\) give exactly
\[
       R_1=\mathbb E\|M(X_1)\|_F^2,\qquad
       R_2=\mathbb E\operatorname{tr}\big(M(X_1)M(X_2)\big).
\]
For the second equality condition on the two middle states, with the first and last increments conditionally independent. Therefore in every matching model
\[
       \mathbb E\|M(X_1)-M(X_2)\|_F^2
                  =2(R_1-R_2)\le C t^3.
\tag{R6}
\]
The upper estimate holds in the continuum by \(M=2t\Gamma+O(t^2)\) and the smooth coordinate difference bound just proved. This is the mechanism that prevents a chain from simulating \(q\) independent directions merely by changing low-rank directions rapidly between successive steps.

In the finite model set \(A=M/t,\ Z_j=\xi_j/\sqrt t\) and \(L=\sum_j |Z_j|^2\). We have \(\mathbb E L^{q+1}\le C\) by the observed \(B_{2q+2}\), stationarity and the power-sum inequality. The squared scaled determinant is bounded by \(L^q\), so by (R5) there is a constant \(K\) with
\[
    \mathbb E\big[\det[Z_1,\ldots,Z_q]^2\,\mathbf1_{\{L\le K\}}\big]\ge c_0>0 .
\]
Indeed the lost expectation is at most \(\mathbb E L^{q+1}/K\). On this event the least eigenvalue of \(\sum_j Z_j Z_j^\top\) is at least its determinant divided by \(K^{q-1}\). Choose, separately at each starting site \(X_0\), a unit least-eigenvalue direction \(v=v(X_0)\) of \(A(X_0)\). It follows that
\[
    0<c_0/K^{q-1}
      \le \mathbb E\sum_{j=1}^q |v\cdot Z_j|^2
       =\sum_{j=1}^q\mathbb E\,v^\top A(X_{j-1})v
       \le q\,\mathbb E\lambda_{\min}(A(X_0))+C_q\sqrt t .
\]
The equality is conditional second-moment evaluation with a direction measurable at the starting state. The last bound uses (R6), the triangle inequality over at most \(q-1\) steps and stationarity. Hence \(\mathbb E\lambda_{\min}(M)\ge c_1t\). Now (R2) applies, using \(D_2,B_4=O(t^2)\), and proves the result. \(\square\)

**A direct data-only version.** Without assuming a continuum, let \(L'=\sum|\xi_j|^2\), choose any \(K'>0\) and put \(r_*=\sqrt{2(R_1-R_2)}\). The same proof yields
\[
 \mathbb E\lambda_{\min}(M_X)
    \ \ge\
  \frac{J-q^{q+1} B_{2q+2}/K'}{q(K')^{q-1}}
                           -\frac{q-1}{2}\,r_* .
\tag{R7}
\]
Use any positive resulting lower bound in (R2). In the geometric application \(K'\) is a fixed multiple of \(t\). Equations (R3) and (R7) are two different finite certificates. They bound a property of every realization and are invariant under transport of the selected probes. The continuum source is one way to certify their size.

## 5. Comparison with the geometric covering proof

I checked the qualification in [Theorem N](cardinality.md). If \(p_i p_j\) belongs to the retained band, the sitewise conditional covariance still uses \(H_t(p_ip_j)\), whose value need not follow solely from the recovered value of \(p\). Requiring the full joint image or the indicated invariant span does supply that value. Given those hypotheses, the reversible cubic cancellation, \(C^4\) heat-potential bound \(O(s^{-1})\), and ball-volume argument are valid. In particular the theorem proves a lower count and a positive union mass, not a uniform bound on the largest hole.

Here the argument instead controls conditional movement in ordinary Euclidean evaluation coordinates by a finite convex inequality. It needs no tubular extension or presumed sitewise heat action beyond the observed tensors. This also has a cost: the result counts distinct evaluations but supplies no recovered location on the source manifold. Even a full lower exponent \(d/2\) cannot rule out additional invisible dimensions.

## 6. A finite strictly positive-wait variant

The preceding proofs use some zero gaps. Here is a way to remove them from the fourth-order test under a quantitative condition on returns. No spectral invertibility off the band is required.

**Theorem R4.** Fix \(j\ge1\) and \(c_0>0\). Consider reversible realizations satisfying \((P^j)_{ii}\ge c_0\) for every site. Assume the band identification intertwines the step and the band tuple satisfies the continuum inequality (R4) in Section 3. Then \(n\ge c(1+t^{-q/2})\) is forced by the band data and just the strictly positive fourth-order patterns
\[
        (1,s,1),\qquad s\in\{1,2,\,2j,\,2j+1,\,2j+2,\,k,\,2k\},
\]
where \(k\) is one sufficiently large **fixed** integer depending on the geometric data, tuple, \(j,c_0\). All arguments in the band are allowed. One may take \(j=1\) for a uniform holding bound, or \(j=2\) for bounded degree and a uniform upper bound on adjacent mass ratios. In the latter case, if each row has at most \(L\) nonzero entries and \(\pi_l/\pi_i\le C\) on edges, then \((P^2)_{ii}=\sum_l(\pi_i/\pi_l)P_{il}^2\ge1/(CL)\).

**Proof.** Reversibility and inverse substitution of the known invertible band action in the two outer slots recover \(\langle f g,P^s(h u)\rangle\) for each listed \(s\), with no zero wait. Write \(T=P|_B\) in the common band coordinates. For any \(u\in B\) of bounded band norm let
\[
             h_u=P(u^2)-(Tu)^2\ge0 .
\]
The number \(\|P^j h_u\|_2^2\) is determined by pair-product entries with central gaps \(2j,2j+1,2j+2\). Its continuum value is \(O(t^2)\) uniformly, because the continuous conditional variance is \(O(t)\) pointwise by the smooth heat expansion on a fixed space. Since \(h_u\ge0\), the return bound implies \(P^j h_u\ge c_0 h_u\) pointwise. Therefore \(\|h_u\|_2^2=O(t^2)\) on both sides. Expand
\[
      \|h_u\|_2^2
       =\langle u^2,P^2u^2\rangle-2\langle u^2,P((Tu)^2)\rangle
                                             +\mathbb E (Tu)^4 .
\]
The first two terms agree. The last terms on the two sides consequently differ by \(O(t^2)\). Since \(T^{-1}\) stays bounded on the band for small positive \(t\), substitute \(u=T^{-1}f\) and polarize. Every static fourth entry on bounded band arguments then differs from its continuum value by \(O(t^2)\), with a constant independent of \(k\).

Use the convex estimate on the chain with transition \(P^k\). The statistics \(S,D_2\) for this chain agree exactly by the band action. Its \(B_4,L_2\) from Section 3 are sums of delayed pair-product entries at \(k,2k\) and static fourth entries with coefficients uniformly bounded independently of \(k\), since \(\|T^k\|\le1\). Thus both differ from the continuum at step \(kt\) by at most \(C t^2\). In particular its \(\Delta_q\) is at least the continuum value minus \(C' t\), by the elementary square-root inequality. The strict continuum test yields \(\Delta_q^{\rm cont}\ge c_1 kt\) for small \(kt>0\). First fix \(k>2C'/c_1\), then take \(t\) in the resulting positive interval. Now the observed chain has \(\Delta_q\ge c_1kt/2\) and \(D_2,B_4=O((kt)^2)\). Formula (R3) proves the assertion. \(\square\)

The site hypotheses are independent of any continuum evaluation map. For unrestricted chains the implication \(P^j h_u\ge c_0h_u\) need not have a uniform constant. The proof does not extend that conclusion to a class with arbitrarily small return probabilities.

The [exact finite checks](atomic_rank_checks.py) cover a nonconstant conditional covariance calculation, a split-state spectral measure, the initial residual rotation and the \(2r+1\) compression boundary. The analytic bounds and the infinite realization are established by the arguments in the notes.
