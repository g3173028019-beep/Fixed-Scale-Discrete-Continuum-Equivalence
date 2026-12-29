# CE. Exact freedom of the scalar observed range at prescribed steps

The [rare-state law CL](cubic_law.md) allows an arbitrary bounded fifth compression under a no-heat relation condition. Here the time list is fixed in advance. We derive a weaker test on the full additive time semigroup, then use it to classify the possible observed ranges at a scalar first cutoff. The result applies even when a square has extremely fast spectral decay.

## 1. Programming covariance by all sums of the listed times

Keep the low-mode notation of CL and work with any auxiliary list of positive times \(t_a\). Write \(\mathcal S_+\) for the set of their distinct nonempty sums, with repetitions permitted and duplicate numerical values identified. For positive unobserved energies \(\mu>\Lambda\), write \(\mathcal V_\mu\) for the space of real symmetric matrices
\[
            \left(\int f_p f_l h\right)_{p,l},\qquad Lh=\mu h .
\]
Form the closed subspace
\[
   \mathcal D=\overline{\operatorname{span}}\{
        s\mapsto e^{-s\mu}V:\ \mu>\Lambda,\ V\in\mathcal V_\mu\}
                  \ \subset\ c_0(\mathcal S_+,\operatorname{Sym}_m).
                                                               \tag{CE1}
\]
The norm is the uniform norm on the time set. All quantities are intrinsic to the pair data. At a fixed proposed value \(a\in\mathbb R^m\) let \(m_s=D_s^{\rm obs}a\) and \(J(v)_{pl}=\sum_j v_j\int f_p f_l f_j\), where \(j\) runs through observed letters. Test whether there exists \(D\in\mathcal D\) such that
\[
       I+J(m_s)+D(s)\ \succ\ m_s m_s^\top
                                      \qquad(s\in\mathcal S_+).   \tag{CE2}
\]
The strict inequality concerns symmetric matrices. As the difference tends to \(I\) and bounded intervals contain only finitely many sums, a positive answer gives a uniform positive margin.

**Status of the test.** Strict inequality tests the availability of an interior sequence of second moments at a single site. The weak inequality is necessary for existence of that site in an actual comparison. For several observed functions an additional successive consistency requirement enters a construction. We solve the infinite-support scalar case below.

**Dual version.** The criterion (CE2) holds exactly when, for every nonzero summable family \(C_s\succeq0\) annihilating the subspace in (CE1),
\[
       \sum_{s\in\mathcal S_+}
                  \operatorname{tr}\big(C_s[I+J(m_s)-m_s m_s^\top]\big)>0 .
                                                                    \tag{CE3}
\]
Here annihilation means \(\sum_s e^{-s\mu}\operatorname{tr}(C_s V)=0\) for every \(V\in\mathcal V_\mu\). Indeed the target is that one particular vector of \(c_0\) plus \(\mathcal D\) meet the open convex set of functions \(b\) with \(I+b(s)\succ0\) for all \(s\). If disjoint they separate by a nonzero continuous functional, necessarily summable and annihilating \(\mathcal D\). Choose its sign so that it is bounded below on the open convex set. Nonnegativity on each positive coordinate ray forces \(C_s\succeq0\). The infimum there equals \(-\sum_s\operatorname{tr}C_s\), by taking functions equal to \((-1+\epsilon)I\) on larger finite subsets and zero elsewhere. This gives failure of (CE3). Conversely a feasible vector gives a strict lower bound by its positive margin.

**Necessary condition.** Every value \(a=g(x)\) in any comparison through four satisfies (CE3) with \(\ge0\) in place of \(>0\). To prove it, take the evaluation row at \(x\) of the reached pair isometry, with normalization \(h_x=U^*(\mathbf1_x/\pi_x)\). The matrix of conditional second moments of the next tuple at composition time \(s\) equals
\[
          I+J(m_s)+\sum_{\mu>\Lambda}
               e^{-s\mu}\left(\int f_p f_l\,\Pi_\mu h_x\right)_{p,l}.
\]
The last series converges uniformly on \(\mathcal S_+\) by Cauchy–Schwarz and spectral orthogonality. Its sum belongs to (CE1). The conditional mean is \(m_s\), so Jensen gives the assertion. In particular if the conditional covariance is positive definite for each of the nonempty sums, the value satisfies the strict test. A sufficient condition for such definiteness is that every one-step neighbor set at this site have full affine span in the observed values and that every site have a positive loop. In that case later steps can hold. Positive loops alone are not used to infer positive definiteness.


## 2. A sufficient interpolation condition

**Theorem CE.** If \(\mathcal D=c_0(\mathcal S_+,\operatorname{Sym}_m)\), then at the given steps all conclusions of CL hold, replacing (CL1) by this completeness condition. If the condition holds at every finite list then all conclusions of CLS hold as well. At the steps satisfying the hypothesis, any finite family of prescribed marks may be included in addition to the \(2m\) large values in CL. As in CL, a transition in this assertion is the preliminary stochastic step. To require positive semidefiniteness of the final matrices one uses the test at the corresponding half-times. A finite time list can also be treated by the same auxiliary generators as in CLS.



**Proof.** Replace only Section 2 of CL. The key is to use two different stopping times. First reduce the observed values into a finite self-contained collection of low moments. Then continue through this collection with a common unobserved offset until that offset decays. This avoids any norm constraint on the vector provided by the approximation in (CE1).

Choose an initial finite low prefix through a fixed sufficiently large \(R_0\). Use the old unperturbed core from CL Section 3 with the five-valued noise on that prefix. Its full label vectors \(w\) are in \(\mathbb R^{I_0}\), with \(I_0\) the initial positive low indices. Let \(Z\) be the finite set of such values, extended by zero to the remaining coordinates. Denote a full vector's observed part by \(w_{\rm obs}\). By the original heat approximation choose \(R_0\) so each kernel
\[
                     1+\sum_{i\in I_0} e^{-t\lambda_i} w_i w'_i
\]
has a common positive lower bound at all \(w,w'\in Z\), for every preliminary time \(t\). The same bound, halved if needed, holds when only \(w\in Z\) and \(w'\) is from a core constructed at an arbitrarily large cutoff, restricted to \(I_0\). In fact the heat series gives strict positivity for every two smooth evaluation points with any two noise outcomes, by the same estimate as CL5.

Write
\[
   K=\operatorname{conv}\{(w,w_{\rm obs}w_{\rm obs}^\top): w\in Z\}
                   \subset \mathbb R^{I_0}\times\operatorname{Sym}_m .
\]
This is full dimensional because at a given cubature outcome the product noise has five values independently per coordinate. A polynomial of the displayed degrees vanishing on that product grid has all coefficients zero. By the strictly positive core kernel and the cubic identities, for \(w\in Z\)
\[
                   \big(D_t w,\ I+A D_t w\big)\in\operatorname{int}K .
\]
This also holds at \(w=0\) by the stationary moments. There is a common strictly positive interior tolerance for the finitely many targets.

For each desired mark \(a\), put \(m_s=D_s^{\rm obs}a\). Choose \(T>1\) outside the additive semigroup so that if \(u<T<u+t\), then both \(m_u\) and \(m_{u+t}\) are as small as desired relative to the preceding tolerance. Take \(T\) larger than the largest listed step. For every \(0<s<T\) in the semigroup prescribe
\[
             B_s=m_s m_s^\top+\rho_s I-I-J(m_s)
\]
on the unobserved coordinates. The \(\rho_s>0\) are chosen as in CL Section 2, with every \(\rho_s\) small enough that the prescribed balls at the last layers fit the tolerance at zero. Take \(B_s=0\) at all sums greater than \(T\).

By completeness, choose a single finite unobserved vector \(y\) with
\[
                \|A D_s y-B_s\|\le\epsilon_*
                                \quad(s\in\mathcal S_+).           \tag{CE5}
\]
The tolerance can be chosen arbitrarily small before \(y\), since the initial interior conditions concern a finite list and are independent of the size of unobserved coordinate support by the product-ball argument of CL. A norm on symmetric matrices can be chosen once since the observed dimension is fixed.

Use the finite unobserved coordinate space needed for \(y\) and \(I_0\). In layers \(0<s<T\) take the states of CL, with labels \((m_s,D_s y)\) plus their small deviations. The root is \((a,y)\). As in CL, (CE5) gives strict interior for every transition with destination before \(T\), since the new error in second moments is at most \(\epsilon_*\). A possible deviation outside the coordinates \(I_0\) can throughout the construction be taken to be **zero**. Indeed every transition sends the common tail \(D_s y\) exactly to \(D_{s+t}y\) in the mean. For the small reverse perturbations it is useful instead to permit a small ball in these tail coordinates. Use a fixed radius \(\gamma\) small enough compared with every first-stage tolerance, and a product of the original balls on \(I_0\) with this tail ball. At each transition the required change of the tail mean lies strictly inside that ball by contraction, and the impact on the quadratic target is at most \(\gamma\|A\|\). The choice of \(\gamma\) can be made before the approximation.

On the later layers \(s>T\) permit the states
\[
                            w+D_s y+z,\qquad w\in Z,
                    \quad z\perp\mathbb R^{I_0},\quad |z|\le\gamma,
                                                                    \tag{CE6}
\]
with \(z\) in the finite tail just selected. The offset \(D_s y\) has no observed entries. From a layer already of this form, subtracting the destination offset from the mean leaves \(D_t w+D_t z\). The second moment is \(I+A D_t w\) up to an error \(\epsilon_*+\gamma\|A\|\) by (CE5). Thus the required moments belong to the interior of the translated product of \(K\) and the tail ball, by contraction and the finite core tolerance. When entering from \(u<T\), the mean after the same subtraction has small \(I_0\) component, the tail is strictly inside its ball, and the second moment is near \(I\) by (CE5) and the smallness at the last first-stage layers. The interior at zero applies. In these arguments one may replace the tail ball by the convex hull of finitely many of its points containing the concentric ball of radius \(\gamma\max_t\|D_t\|\) strictly. The moment hull on the later layers is a translated product because the tail coordinates do not enter the observed square. Small reversals on all these finitely many layers can therefore be absorbed exactly.

After \(y\) has been chosen, select \(T'>T+\max t\) outside the semigroup so large that \((1+L)^P D_s y\) has arbitrarily small norm beyond \(T'\). At every crossing \(u<T'<u+t\) the state is as in (CE6). The unperturbed outgoing density on the **final** core is
\[
                      1+\sum_i (D_t w+D_{u+t}y+D_t z)_i Y_i .
\]
The contribution of \(w\) fits by the mixed-cutoff lower bound at the start of the proof. The other terms have arbitrarily small sup norm since \(\|(1+L)^P D_t\|\) is bounded for the finite time list and \(\gamma\) can be chosen sufficiently small. This gives the same strictly positive room as in CL. The low mean and observed second moment are exact by the core identities. The perturbation and symmetrization proof is then identical.

All auxiliary state counts and amplitudes now used may depend on the list, the prescribed values and \(y\), but all are finite and independent of the final \(R\). If a step goes from \(u<T\) directly to a later layer in (CE6), the tail mean after subtracting the offset is \(D_t\) of the previous tail deviation, giving the same strict margin as for internal transitions. This verifies every case and proves CE. \(\square\)

For comparison, (CL1) suffices for completeness by taking an annihilating summable family and its earliest occupied time, as in CL2. The sum over all later times is in a positive heat range since the earliest positive time difference is strictly positive and the coefficients are absolutely summable. The full family criterion (CE1) is weaker.

## 3. Scalar exhaustion and the complete range criterion

**Theorem CES.** Let \(\lambda\) be a simple first positive Laplace eigenvalue with normalized \(f\), \(\int f^3=0\), using the complete cutoff at \(\lambda\). At every fixed finite nonempty list of positive times one has exactly the following alternatives.

* If \(f^2\) has finite spectral support and all of its positive energies exceed \(2\lambda\), the observed suprema over all comparisons through four are uniformly bounded in terms of the record.
* Otherwise every prescribed finite set of real values occurs simultaneously in one bounded-label comparison through five, satisfying the full cutoffs at the original times with reversible positive semidefinite transitions, bounded jumps and fixed positive spacing. The placement dimension can be chosen independently of the requested values.

The through-four comparison uses the same identification in all gaps. The first assertion gives a bound also on every through-five comparison. The second does not require unbounded labels in any single realization.

For finite spectral support use [CM1](cubic_cone.md), giving one coordinate in the second case. For infinite support the annihilator of (CE1) is zero at **any** finite positive time list. Indeed it consists of summable scalars \(c_s\) with
\[
                         \sum_{s\in\mathcal S_+} c_s e^{-\mu s}=0
\]
at infinitely many unbounded distinct \(\mu\). If \(s_0\) is the earliest nonzero coefficient, multiplication by \(e^{\mu s_0}\) and passage to infinity give \(c_{s_0}=0\) by dominated convergence. Completeness follows by Hahn–Banach. For several functions the same reasoning suffices if, for example, a subsequence of energies has full matrix images \(\mathcal V_\mu\).

For the final comparison one can always use the list-independent-of-marks dimension \((r+1)\lceil d/2\rceil\) from the simultaneous paths of [FMU](../equivalence_20261227b/five_mixed_upper.md). We give the precise change because the core has additional hidden eigenvalues and the primary third tensor is no longer fixed. Work with the entire high \(H\), masks and vectors of CL Section 7, and the half-generators of FMU. The symmetric scalar target \(B\) in CL8 has norm at most \(L_0\) independent of the chosen rare values since the primary coefficients are supported on the core. Use the path profile of FMU with all \(r\) directions and terminal normalization \(F\ge I/2\). The two positive effects
\[
                 \frac12\big(I\pm F^{-1} B F^{-1}/(4L_0)\big)
\]
give a terminal isometry by taking their square roots. In each effect choose coordinates by first taking the images of the finitely many \(F z_{pi}\), then of the individual successive eigenbasis vectors, with zero padding. Interleaving the outputs gives the required linear prefix bound for every basis column and a common initial prefix for all seeds. The two diagonal terminal values are \(\pm4L_0\). All path interiors have zero multiplier. The simultaneous path recurrence and placement in FMU Sections 2–3 therefore give the exponentially small high norms and rapid bound FE14, independently of these values. Take the internal rare values in CL large enough to realize these slot moments, adding the requested values as additional roots. The core activation vectors of the low labels have unchanged prescribed values, so every positive-mass spatial cell contains those marks among its outcomes. Applying CL Section 7 establishes the asserted stochastic steps at one fixed large \(R\), with the declared dimension. This proves CES. \(\square\)

For \(d=4\) one may use \(r+2\) at \(r\ge2\) by replacing the isometry of [MD](../equivalence_20261227b/mixed_device.md) Section 3 by the two-effect isometry just given, using its ordered list of packet vectors. Its prefix estimates use only the number of effects and the input list. Every other step in MD Sections 4–6 is a high-intertwining or a localization estimate independent of the choice of tuple. At rank one, [FP](../equivalence_20261227b/five_max_plane.md) gives two coordinates. To accommodate the arbitrary target in CL8, use a single taper stopping after the first high block, and use the rapid-scale blocks of FP beginning beyond that finite block. More directly, in the notation of FP choose the primary support inside \(H_0\) by taking its mask width one. The possibly large correction \(B-A_H\) is then supported on pairs meeting \(H_0\), apart from its off-diagonal blocks due to the changed taper. The interblock discrepancy may have bounded norm without being small. In FP Section 5 choose the terminal alphabet radius arbitrarily large to pay for it, placing the fixed norm bound in the diagonal and pair terms as needed. Distant blocks still decay faster than every inverse power by FE2, since any nondecaying correction involving \(D_{\rm pr}\) is internal to \(H_0\). The same choice leaves all coefficient budgets strictly inside one. No upper improvement for unrestricted rank two follows from these changes.



## 4. Dropping the vanishing-third-moment condition in the boundedness question

**Theorem CE4.** For an arbitrary normalized real simple first positive mode \(f\), retain the complete cutoff through its energy \(\lambda\). At each nonempty finite list of positive times the following three conditions are equivalent.

1. All bounded-mark comparisons through four at that list have a common finite bound on the absolute observed value.
2. All bounded-mark comparisons through five at that list have such a common bound.
3. The square has finite spectral support and every positive energy other than \(\lambda\) in it exceeds \(2\lambda\).

When condition 3 fails one can use a fixed finite dimension and positive semidefinite transitions to witness failure of the bound in 2. The dimension may be one when the square has finite spectral support. The result concerns the minimum-independent question of a **uniform bound** across models. The additional assertion of CES about simultaneously attaining every prescribed finite set holds for an infinite square spectrum regardless of the third moment.

**Proof.** Put \(T=\int f^3\). For a finite square spectrum, the analogue of (CM3) in [CM Section 2](cubic_cone.md) is
\[
                 P^j(g^2)(x)=1+T b^j g(x)+
                          \sum_{\mu>\lambda}e^{-\mu jt}B_\mu(x),
                         \qquad b=e^{-\lambda t}.
\]
The finitely many remaining distinct levels satisfy the same Vandermonde bound \(O(1+\|g\|_\infty^2)\). On dividing by a putatively diverging squared maximum, the new linear term disappears and the same Jensen argument proves 3 implies 1. The implication from 1 to 2 is immediate. For infinite spectral support the annihilator test of Section 3 used no assumption on \(T\). Its proof yields failure of 2 for any such \(T\).

Suppose there is a level \(\lambda<\mu\le2\lambda\) in the finite square spectrum. Change the signs of both the observed basis function and its discrete representative if necessary, so \(T\ge0\). Put \(p=\mu/\lambda\), \(q(x)=x^2-Tx-1=(x-l)(x-d)\) with \(l<0<d\). Choose a vector \(h\) in the \(\mu\)-eigenspace with \(\int f^2 h=1\). Use the fixed finite low coordinates containing the full square support as part of the core. A rare state of value \(x\) will have unobserved low vector \(q(x)h\), with \(h\) identified by its coordinates. In particular its observed-pair residual is identically zero at that state.

Write \(b\) for any multiplier at a chosen **half-step**, and take \(\theta\) strictly between \(\max b^{p-1}\) and one. For \(x>d\) put
\[
                  m=bx,\qquad c=b^p q(x),\qquad z=d+\theta(x-d).
\]
A transition to rare states with means \((m,c)\) on the features \((x,q(x))\) automatically has every prescribed low mean and observed second moment because all unobserved coordinates are proportional to \(q(x)\). The key inequalities are
\[
  c-q(m)=(b^p-b^2)x^2+T(b-b^p)x+1-b^p>0,
                  \qquad c<(m-l)(z-d).
\]
For the second, \(m-l>b(x-l)\) and \(\theta>b^{p-1}\). Also \(l<m<z\), since \(\theta>b^{p-1}\ge b\). The upper chord between \(l,z\) has height \((m-l)(z-d)\) at \(m\). If \(m<d\) the lower hull of \(l,d,z\) has height zero there. If \(m\ge d\) include \(m\) itself among the available states, giving lower height \(q(m)\). Thus the feature pair \((m,c)\) lies strictly inside the convex hull of the indicated finite points. All descendants are either \(l\) or in \([d,d+\theta(x-d)]\).

Start at any finite list of desired values \(x>d\). Repeat this finite choice at every node separately for every half-step, placing the child states at a strictly later tree depth. Once a node has value \(l\) or is sufficiently close to \(d\), stop. This takes only finitely many depths by the strict contraction. Copies with identical label vectors can be kept distinct. At the remaining leaves use separate terminal states of values \(l,d\), with unobserved vector zero. For either terminal value \(u=l,d\) solve the outgoing row using mass \(w=(b-\alpha)/(1-\alpha)\) at that same state and the rest at the initial core with relative density \(1+\alpha uY_1\), taking \(\alpha\in(0,b)\) sufficiently small for positivity. This gives mean \(bu\), zero unobserved mean, and zero mean of \(q\), because \(q(u)=0\) and the core third moment equals \(T\). For previous leaves sufficiently close to a terminal coordinate the identical prescription with a small finite-prefix linear correction of the core density works exactly as in CM1. The strict complementary margin is \(w<b\).

Use the same increasing rare masses, small positive symmetric background and core repair (CL7) as in CM1. At an interior rare row the incoming reversals are all from other rare states having unobserved coordinates \(q(x)h\). The background has unobserved mean zero and mean \(q\) zero by the global low moments. Thus the required adjustments are exactly adjustments on the two features \((x,q(x))\) and the total mass. They are possible by the strict interior above without a full-dimensional thickening of the unobserved vectors. For rows reaching the core, the low and residual constraints can be corrected by the full Gram inverse. The two last self-loop norms and the remaining small contributions have the same strict cutoff bounds as in CM1. Squaring the half-steps completes the construction of finite comparisons through five with unboundedly large prescribed positive values, or negative values before the sign choice. This proves CE4. \(\square\)

The resonance \(p=2\) is included because \(\theta>b\) is available at every fixed positive time. The construction does not use a limit as \(b\to1\). In the finite-spectrum case with \(T\ne0\) we assert large marks on the indicated sign side only, which suffices for the absolute uniform bound classification.
