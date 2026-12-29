# Long-range action of the pair projection in any cubic model

For the exact exponential threshold at an arbitrary prescribed rank-two list, see [TX](focus_rank_lower_exact.md). Sections 5–6 below give the matching estimates in two four-coordinate realizations.

At fixed positive steps \(1,\sqrt2\), there is a sharp distinction between the measured pair orbit and its once-multiplied, propagated compression. [ER](mixed_endpoint_rank.md) limits stable pair directions to \(O(D)\) at exponential inverse cost \(e^{O(D)}\). [TR](focus_rank_lower_fourier.md) gives \(D^{3/2-o(1)}\) stable compressed three-factor directions for a single smooth four-dimensional source. At order five the physical representatives of the latter can be different from their projections. The proposition below measures the necessary discrepancy.

## 1. Statement

Take any smooth four-torus metric in the residual set of [TR](focus_rank_lower_fourier.md). Let \(K_t=e^{-tL}\), and \(f\) be the normalized first eigenfunction. Use the common reversible comparison through five observations at all nonempty mixed gaps of [FM](five_mixed_lower.md). Assume a bounded normalized atomic eigenprobe \(g\) at the indicated two heat multipliers, and an upper spectral gap off constants for one step. Write \(B_D=B_D(o)\) for the support ball from any one fixed center, \(\chi_D\) for its indicator and \(\chi_D^\perp=1-\chi_D\). With the square cyclic, the observations supply the unique pair isometry \(U\) on the entire smooth \(L^2\). Set
\[
                     \Pi=UU^* .
\]
Every \(P_t\) leaves this range and its orthogonal complement invariant. For a nonempty sum \(u\), let \(P_u\) denote any one chosen composition at this sum. All orders of the steps are allowed, with no requirement that the different choices agree globally.

For the lists of [TR](focus_rank_lower_fourier.md), write
\[
    \mathscr W=(P_u M_g P_s g^2)_{u,s},\qquad
    \mathscr V=(K_u M_f K_s f^2)_{u,s},\qquad
    \Delta=\mathscr W^*\mathscr W-\mathscr V^*\mathscr V .
\]
These are column operators on Euclidean coefficient spaces, with the respective stationary \(L^2\) spaces as targets. The discrepancy \(\Delta\) consists of differences of sixth observations after dividing out the two known outer eigenvalue factors. Indeed the two outer squares correspond to two observed pairs, and the central gap of the Gram entry is a reversed outer word followed by another outer word. All these gaps are positive. By the fourth and fifth identities of [FM, Section 2](five_mixed_lower.md) and density,
\[
        P_tU=UK_t,\quad U^*M_gU=M_f,\quad
        U^*\mathscr W=\mathscr V,\qquad
        \Delta=\mathscr W^*(I-\Pi)\mathscr W\ \ge 0 .            \tag{LP1}
\]
The equality for \(M_f\) extends from the dense pair span by boundedness.

**Theorem LP.** Suppose \(|B_D|\le C(1+D)^3\) for all \(D\). Along the successful sequence of TR, write \(R=K^4,\ S=R(\log K)^2\). There are constants \(a,c,A,C'>0\), independent of the scale, such that for \(D=\lfloor aK^6\rfloor,\ L_0=\lceil A S\rceil,\ h=\lfloor c K^6\rfloor\),
\[
 \begin{split}
        s_h(\chi_D^\perp\Pi\chi_{L_0})&\ge e^{-C'S},\\
        s_h(\chi_D^\perp(I-\Pi)\mathscr W)&\ge e^{-C'S},\\
        \lambda_h(\Delta)&\ge e^{-C'S}.
 \end{split}                                                     \tag{LP2}
\]
Here singular values and eigenvalues are in nonincreasing order. The same estimates hold for a larger finite list containing these two times, using the larger union graph. Only one listed step has to be gapped. The constants can depend on the comparison and center.

**Corollary LPC.** In particular no comparison on a positively separated subset of \(\mathbb R^3\) with bounded jumps is possible if, for some \(0<\rho<1\), \(\gamma>2/3\), \(b>0\) and integer function \(q(D)=o(D)\), one has
\[
            s_{1+q(D)}(\chi_D^\perp\Pi\chi_{\lfloor\rho D\rfloor})
                                \le C e^{-bD^\gamma}.             \tag{LP3}
\]
In this class four coordinates are necessary for the example. Indeed \(L_0=o(D)\), and \(D^\gamma/S\to\infty\). The hypothesis includes stretched exponential decay of the projection between separated balls after arbitrary removal of \(o(D)\) directions. The theorem does not assume such decay or derive it from the five observations.

## 2. Counting translated approximants

We use a direct form of the argument of [MA, Section 4](lead_mixed.md). Set \(e_x={\bf1}_x/\sqrt{\pi_x}\) and
\[
            E_D=\operatorname{span}\{U^* e_x:x\in B_D\}.
\]
Then \(K_1^i K_{\sqrt2}^j E_D\subset E_{2D}\) for \(i+j\le D\), by finite propagation in the union graph. Take the isometry \(V=\mathscr V T\) of TR. Let \(v_1,\ldots,v_k\) be any orthonormal family in its range. Suppose \(D\) is a positive integer at most a fixed power of \(R\), and
\[
          \operatorname{dist}(M_f v_i,E_D)\le e^{-2\sqrt R}
                                    \quad (1\le i\le k).
\]
For every sufficiently large successful scale, uniformly in these choices,
\[
                           |B_{2D}|\ge k {D+2\choose 2}.          \tag{LP4}
\]

To prove this take approximants \(y_i\in E_D\) at the indicated tolerance. If the ball has fewer sites, the monomial translates of these very \(k\) vectors are dependent. There are real polynomials \(p_i\) of total degree at most \(D\), not all zero, with
\[
                    \sum_{i=1}^k p_i(K_1,K_{\sqrt2})y_i=0.
\]
Put \(b_i(\lambda)=p_i(e^{-\lambda},e^{-\sqrt2\lambda})\). Irrationality makes at least one component a nonzero exponential polynomial. The real vector \(u(\lambda)=b(\lambda)/\|b(\lambda)\|\) is defined except at polynomially many energies and has polynomial total variation on the complementary intervals. In detail, \(k=O(K^6)\), all component exponential polynomials have \(O((D+1)^2)\) terms, and every derivative numerator
\[
               b_i'\|b\|^2-b_i\sum_j b_j b_j'
\]
has polynomially many terms. A nontrivial sum of \(m\) real exponentials has at most \(m-1\) distinct real zeros by Rolle induction after factoring one term. A vanishing numerator means a constant component on each interval. Partitioning by the remaining zeros gives polynomially many monotonicity pieces with component variation at most two each.

At each output window \(\mathcal I_l\) in (MA3), let \(Y_l\) have columns \({\bf1}_{\mathcal I_l}(L) M_f v_i\). The mean-zero condition, (TR9) and (MA3) give
\[
              \sigma_{\min}(Y_l)\ge\tfrac12 e^{-\sqrt R},\qquad
              \|Y_l\|/\sigma_{\min}(Y_l)\le3e^{R^{1/4}} .
\]
There are \(\asymp\exp(R^{1/3}/16)\) disjoint windows. One has no exceptional energy and oscillation of \(u\) at most \(e^{-2R^{1/4}}\). Fix a value \(u_*\) on it. At each spectral energy in that window the relation on the \(y_i\)'s is exact with direction \(u(\lambda)\). Subtracting that relation from the combination of \(M_f v_i\) in direction \(u_*\), and summing the orthogonal squared errors, gives
\[
       \sigma_{\min}(Y_l)\le\|Y_l u_*\|
          \le e^{-2R^{1/4}}\sqrt{k}\|Y_l\|+\sqrt k e^{-2\sqrt R}.
\]
This contradicts the preceding bounds, proving (LP4). This direct dependence of translated approximants avoids selecting a separate basis of local rows.

## 3. Projection and hidden sixth discrepancy

Consider the operator \(F_D=\chi_D^\perp M_g U V\) on \(\mathbb R^\ell\). If \(k\) of its singular values are at most \(e^{-2\sqrt R}\), their orthonormal right directions give \(k\) orthonormal \(v_i\) as in Section 2. Indeed
\[
              M_f v_i=U^* M_g U v_i,\qquad
                       U^*\chi_D M_g U v_i\in E_D .
\]
Thus uniformly for the radii there,
\[
         \#\{i:s_i(F_D)\le e^{-2\sqrt R}\}
                 \le |B_{2D}|/{D+2\choose2}.                    \tag{LP5}
\]
With cubic growth the right side is \(O(1+D)\). Choose \(D=\lfloor a K^6\rfloor\) with \(a>0\) sufficiently small that it is below \(\ell/2\). Hence for \(h\) as in LP, reducing \(c>0\) if necessary,
\[
       s_h(\chi_D^\perp\Pi\mathscr W T)
          = s_h(\chi_D^\perp U V)
                    \ge \|g\|_\infty^{-1}e^{-2\sqrt R}.           \tag{LP6}
\]
This bound holds in the normalized smooth directions. We now control their physical lifts before projection.

Every column of \(\mathscr W\) is bounded in absolute value by \(\|g\|_\infty^3\) by the Markov property. As in [FM](five_mixed_lower.md), the lazy operator from the gapped step has norm \(\delta<1\) on the orthogonal complement of constants. Its \(j\)-th power applied to \({\bf1}_o/\pi_o\) vanishes outside \(B_j\), giving \(\pi(B_j^c)\le\pi_o^{-1}\delta^{2j}\). Therefore
\[
            \|\chi_j^\perp\mathscr W T\|
                      \le C K^3 e^{C S}\delta^j .
\]
For \(j=L_0=\lceil A S\rceil\) with \(A\) sufficiently large, and also for \(j=D\), this is \(O(e^{-S})\). Replace \(\mathscr W T\) in (LP6) by \(\chi_{L_0}\mathscr W T\), losing \(O(e^{-S})\). Since \(\|\mathscr W T\|\le C K^3 e^{C S}\), the singular value inequality for products gives the first assertion of (LP2). Alternatively subtract \(\chi_D^\perp\mathscr W T\) from the operator in (LP6). Its norm is \(O(e^{-S})\), so removing \(T\) gives the second assertion. Finally (LP1) gives the third by squaring and adjusting the constant. \(\square\)

## 4. Scope

The first assertion quantifies the transport needed from radii \(O(D^{2/3}(\log D)^2)\) to beyond \(D\). The rank is a positive proportion of \(D\), at a singular threshold \(e^{-O(D^{2/3}(\log D)^2)}\). This tests the projection as an operator, separately from the single-mode tail tests of [RT](focus_rank_metric.md) and the hidden functional-calculus discrepancy of [HD](focus_rank_smooth_defect.md). The second and third assertions give finite witnesses to the size and rank of a sixth-order mismatch inside a hypothetical cubic comparison through five.

The measured identity \(U^*\mathscr W=\mathscr V\) alone controls the projected three-factor columns. On a general five-observation comparison the unmeasured component \((I-\Pi)\mathscr W\) can cancel their remote part. Positivity of the sixth discrepancy gives its lower bound in (LP2) and supplies no upper bound of the needed order. Excluding this mechanism without an extra assumption remains open here.

## 5. A sharp restricted dimension with smoothing on the projection

In fact the large transfer persists if the projection is first smoothed by a growing number of genuine waits. Write \(P\) for the step of length 1. With \(D,L_0,h\) as in LP, taking \(a\) smaller if necessary, put \(j(D)=\lfloor D^{1/6}\rfloor\). Then
\[
          s_h(\chi_D^\perp \Pi P^{j(D)}\chi_{L_0})
                                     \ge e^{-C'S}.               \tag{LP7}
\]
Indeed all outer sums in (TR4) have at least \(K\) copies of the first step, and \(j(D)\le K\). Order these copies on the outside. Strip \(P^{j(D)}\) from each physical column, obtaining a matrix with the same uniform column bound and exponential tail bound used in Section 3. Formula (LP6) is unchanged after reapplying \(P^{j(D)}\), because \(U^*\mathscr W\) depends only on the smooth time sum. Truncate the stripped columns at \(L_0\) and use contraction of the stripped-off power to obtain (LP7).

**Corollary LPS.** Among comparisons at \(1,\sqrt2\) satisfying, for some \(0<\rho<1,\ \gamma>2/3,\ b>0,\ q(D)=o(D)\),
\[
       s_{1+q(D)}(\chi_D^\perp\Pi P^{\lfloor D^{1/6}\rfloor}
                                  \chi_{\lfloor\rho D\rfloor})
                          \le C e^{-bD^\gamma},                   \tag{LP8}
\]
the sharp worst-case dimension through five for smooth closed connected four-manifolds with a nontrivial complete band is four. Here \(\Pi\) is the projection on the propagated pair space. One can instead take the projection on a reducing extension carrying the full smooth heat representation, when such an extension is supplied. In the cyclic lower example these versions coincide for a full smooth intertwining extension of \(U\). One may choose a complete point-embedding band for the lower example. The same conclusion holds with any fixed finite rank-two list containing \(1,\sqrt2\).

The lower estimate follows from (LP7). For the upper estimate, take the four-coordinate construction [MD](mixed_device.md) and its isometry \(U\). We verify the stronger bound
\[
                 \|\chi_D^\perp U K_{\lfloor D^{1/6}\rfloor}\|
                                \le C e^{-bD^{23/30}} .           \tag{LP9}
\]
Since the pair projection is \(U E U^*\) for a smooth projection \(E\) commuting with heat, (LP9) implies (LP8) even without the inner cutoff and with \(q=0\).

Here the scale \(D\) grows on the one completed model. All parameters of MD, including its high cutoff and the number of slots per site, are fixed. Low eigenfunctions are represented by bounded labels and hence have exponentially small stationary tails by the gap. Primary high coordinates occupy the root cell. For a high eigenfunction of energy \(\lambda_i\) and secondary coordinate number \(i\), [MD, Sections 3–4](mixed_device.md) shows that every contributing slot of its image satisfies
\[
             m\le L_i\le C(1+i),\qquad
             u'\le C(1+i),\qquad i\le C(1+\lambda_i)^2 .
\]
The second estimate uses (MD3)–(MD4) on the individual input, and the last one is Weyl counting. By [DF, (D13)](mixed_device_fold.md), the spatial radius of such a slot is at most
\[
                         C(1+(1+\lambda_i)^{5/3}+\ell)
\]
where \(\ell\) is the angular degree. This bound holds in graph distance as well, since every nearest neighbor edge of the final lattice is present and the fixed cell placement has bounded diameter.

Take \(X=c_0D^{3/5}\) for sufficiently small fixed \(c_0>0\). For all \(\lambda_i\le X\), slots outside \(B_D\) therefore have \(\ell\ge cD\). In the [radial construction, Section 5](mixed_device_radial.md), the squared norm at fixed \(m,\ell>0\) before the row rotation is bounded by
\[
          C(1+\ell)^2(\rho_i^2/\delta_{L_i})^\ell
                                  \le C(1+\ell)^2 e^{-c'\ell}.
\]
The inequality follows from (D9) and its proof, with sufficiently large fixed cutoff. The orthogonal change of rows at each level and angular degree preserves the bound after summing over those rows. There are only polynomially many contributing levels and low columns, so the Hilbert–Schmidt norm of the outside restriction through energy \(X\) is \(O(e^{-c''D})\). For all higher energies the full operator norm after heat is \(\le e^{-\lfloor D^{1/6}\rfloor X}\), proving (LP9). This yields the required four-coordinate upper comparison. \(\square\)

The restriction (LP8) involves a single smoothed projection between two separated regions, and allows arbitrary behavior on an exceptional space of sublinear dimension. It does not ask for pointwise control of the individual transported eigenfunctions. In (LP7) the unavoidable transfer in a cubic comparison survives \(D^{1/6}\) steps even from the substantially smaller inner radius \(O(D^{2/3}(\log D)^2)\).

## 6. The power \(2/3\) occurs for the same smooth source

The extra hypothesis (LP8) is genuinely model dependent. For every cyclic source of TR and the same observed complete band, the [unfolded four-coordinate realization FA](focus_rank_smooth_amplitudes.md) has constants \(C_1,C_2,c_1,c_2>0\) such that for all sufficiently large integers \(D\), all integers \(0\le j\le\sqrt D\) and \(h=\lfloor c_1D\rfloor\),
\[
     s_h\big(\chi_D^\perp\Pi P^j\chi_{\lceil C_1\sqrt D\rceil}\big)
                     \ge e^{-C_2(1+j)\sqrt D}.                  \tag{LP10}
\]
Moreover for \(1\le j\le\sqrt D\),
\[
                        \|\chi_D^\perp\Pi P^j\|
                              \le C_2 e^{-c_2 j\sqrt D}.         \tag{LP11}
\]
In particular for \(j=\lfloor D^{1/6}\rfloor\) both exponential powers equal \(2/3\). The same smooth five-record thus has a four-coordinate model satisfying (LP8) and another four-coordinate model violating it, even with a much smaller inner ball. For the latter model the upper norm bound has the borderline power. This sharp comparison of decay rates does not decide whether the same mechanism fits in three coordinates.

**Proof.** The cyclic square makes \(\Pi=UU^*\) in both models. In FA each high input \(i\) has image supported within graph radius \(C(1+i)\) by the support statements in [FA, Section 3](focus_rank_smooth_amplitudes.md) and presence of all nearest-neighbor edges. Low labels have exponentially small tails. All high inputs with \(i>c_0D\) have \(\lambda_i\ge c\sqrt D\), by Weyl. Taking \(c_0>0\) small enough and splitting off those modes proves (LP11).

For the lower bound take the first \(N=\lceil A_0 D\rceil\) high indices strictly beyond the fixed primary range, with \(A_0\) a large fixed constant. These have \(\lambda_i\le C_{A_0}\sqrt D\) by the other Weyl inequality. We will access each of them separately from a normalized atomic vector supported within \(C_{A_0}\sqrt D\). In the notation of MD look at the last radial level \(m=L_i=Bq+(B+1)i\), angular degree zero and the row \(u=i\). All preceding indices have ended there. Thus the recentered label is \(u'=1\), and \(W_{L_i}O e_i=\pm e_i\) by elimination. No other input contributes to this slot by isometry.

In the final conditional law take the associated unit slot vector \(b_i\), namely its extra orthonormal label on that cell divided by the square root of the cell mass and extended by zero. These vectors are orthonormal, even when several slots share a cell. They are orthogonal to the low labels by [FE, Section 7](five_max.md). The placement \((u_0,\gamma_2(m),\ell)\) of FA puts each in graph radius \(O(\sqrt D)\), since \(u_0=0,\ m=O(D),\ \ell=0\). Hence, up to sign,
\[
           U^*b_i=d_i\phi_i,\qquad
              d_i=F_i P_{L_i}^0(\rho_i^2)\ge e^{-C_{A_0}\sqrt D}.
\]
Indeed \(F_i\) is uniformly bounded below, and [the radial root estimate](mixed_device_radial.md) preceding (D6) gives
\[
           P_{L_i}^0(\rho_i^2)\ge \tfrac12 P_{L_i}^0(0)
                      = \tfrac12\epsilon e^{-\alpha\sqrt{L_i}},
\]
using the choice of \(\rho_i^2\) in (D9). Here \(\phi_i\) uses the high enumeration.

At the opposite end, the terminal level \(m=0\) of each of the selected images is exactly \(F_i Oe_i\). At most \(C_3(1+D)\) terminal rows can be housed in cells meeting \(B_D\). In fact the first coordinate before fixed grouping is \(\lfloor(u-1)/q\rfloor\), and all microscopic steps have bounded displacement. Choose \(A_0\) so large that this number is less than \(N/2\). On a subspace of dimension at least \(N/2\) the terminal map of the selected inputs vanishes on all those rows. Its remaining norm there is bounded below by \(\inf F_i>0\) by isometry of \(O\). Counting whole outside cells prevents cancellation from other labels in those cells. Thus the outside restriction of \(U\) on these \(N\) modes has at least \(N/2\) singular values bounded below by this constant.

Finally \(\Pi P^j b_i=\pm d_i e^{-j\lambda_i} U\phi_i\). The smallest diagonal factor is \(\ge e^{-C_{A_0}(1+j)\sqrt D}\). Applying the product lower bound for an invertible diagonal factor on the finite input space proves (LP10). \(\square\)
