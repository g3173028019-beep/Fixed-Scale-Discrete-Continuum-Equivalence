# CM. A sharp bound-or-escape criterion for all observed directions

## 1. The finite tests

Consider a closed connected smooth manifold with probability volume. The complete observed band consists of the unit and the first nonconstant eigenspace of energy \(\lambda\), with real orthonormal basis \(f=(f_1,\ldots,f_m)\). Assume
\[
    \int f_p f_l f_j=0,\qquad
    f_p f_l\text{ has finite spectral support},\qquad
                         \Pi_{2\lambda}(f_p f_l)=0                \tag{CM1}
\]
for all indicated indices. These are hypotheses about the individual smooth record. The finite-heat-range theorem below is complementary to [CL](cubic_law.md).

For each positive energy \(\mu\) in the products write \(\mathcal V_\mu\subset\operatorname{Sym}_m(\mathbb R)\) for the space of matrices
\[
                      \left(\int f_p f_l h\right)_{p,l},
                               \qquad h\in\ker(L-\mu).
\]
These finitely many matrix spaces and their labels \(\mu\) are determined by observations through four at a single positive step. Indeed the matrix-valued measure of projected pairs is the spectral measure recovered by the pair Gram construction. Its Gram matrix at \(\mu\) has the same image on the pair coordinates as the above rectangular map on the eigenspace. In forming symmetric matrices use unordered coordinates consistently. For a nonzero subspace \(U\subset\mathbb R^m\), let \(\mathcal V_\mu|_U\) denote the space of compressions to \(U\).

**Cone test.** For every nonzero \(U\) there is at least one \(\lambda<\mu<2\lambda\) with
\[
             \mathcal V_\mu|_U\ \cap\
                    \{B:B\succeq0,\ B\ne0\}\ne\varnothing .       \tag{CM2}
\]
The intersection is with one individual level at a time. This is a finite real semialgebraic test. Use orthonormal frame variables for \(U\) for each possible dimension, matrix variables in the indicated images, and trace equal to one for each required positive witness.

**Theorem CM.** Under (CM1) the cone test is necessary and sufficient for the following property. For every sufficiently late positive time \(t\), the supremum of \(\|P_U g\|_\infty\) over all reversible bounded-mark comparisons through four at that step is infinite for every nonzero \(U\), where \(g\) denotes the identified observed vector and \(P_U\) orthogonal projection. More precisely:

* If (CM2) fails at some \(U\), then at any fixed positive time the norm of \(P_U g\) has a finite upper bound depending only on this time and the smooth data, in **every** such comparison. The conclusion does not require a placement or a uniform jump bound.
* If (CM2) passes, any prescribed finite set of values in \(\mathbb R^m\) can occur simultaneously among the observed labels of one comparison at any fixed finite nonempty list of sufficiently late times. The model can preserve every word through five, all mixed positive gaps, the complete cutoffs and positive semidefinite steps. It has a finite site set and fits on a line at any prescribed positive spacing. The threshold on times is independent of the prescribed values.

The theorem concerns variation of the finite **bound** over comparisons. Every individual realization used here has bounded marks. The second statement allows the support and jump cap to depend on the prescribed values. Under (CM1) the pair space itself is finite dimensional. Thus these examples study the freedom in extending the observation structure rather than a high minimal placement dimension.

## 2. Necessity, with a uniform bound on the failing projection

Suppose (CM2) fails at \(U\) and there are comparisons with \(M=\|P_U g\|_\infty\to\infty\). Use \(u=P_Ug\). Write \(P\) for the step of an individual comparison, with \(t>0\) fixed throughout. For every integer \(j\ge1\), its conditional second moment at site \(x\) satisfies
\[
       P^j(uu^\top)(x)=I_U+
           \sum_{\mu>\lambda}e^{-\mu jt} B_\mu(x),
                   \qquad B_\mu(x)\in\mathcal V_\mu|_U .            \tag{CM3}
\]
Indeed the paired Gram isometry sends a propagated pair to the corresponding propagated discrete product. Expand the smooth pair over its finitely many spectral projections. Evaluation on the positive-mass site is a bounded functional on each such space and hence given there by a vector in the corresponding eigenspace. This proves the assertion, including vanishing of the \(\lambda\)-term by (CM1). It uses no identification of the instantaneous product with its lift.

The entries of \(B_\mu(x)\) are bounded by \(C_t(1+M^2)\) uniformly at all sites, by evaluating (CM3) at the first finitely many positive integers \(j\) and inverting the fixed Vandermonde matrix on the distinct nonzero multipliers. Select \(x\) with \(|u(x)|\ge M/2\), divide \(u(x)\) by \(M\) and all the matrices there by \(M^2\), and pass to a convergent subsequence with limits \(w\ne0,\ B_\mu^*\). By Jensen applied to each \(P^j\), using \(P^j u=e^{-\lambda jt}u\), one obtains
\[
              \sum_{\mu>\lambda} e^{-\mu jt} B_\mu^*
                             \succeq e^{-2\lambda jt} w w^\top
                                        \quad(j\ge1).           \tag{CM4}
\]
There is a least \(\mu\) with \(B_\mu^*\ne0\). It cannot exceed \(2\lambda\) by (CM4), and cannot equal it by (CM1). Multiplying by \(e^{\mu jt}\) and sending \(j\to\infty\) forces this nonzero matrix to be positive semidefinite. This contradicts failure at \(U\). The same argument gives the necessary test allowing equality \(\mu=2\lambda\) when the nonresonance clause is dropped.

## 3. A hierarchy of positive matrices

Suppose (CM2) passes. Starting with \(U_1=\mathbb R^m\), choose one \(\mu_j\in(\lambda,2\lambda)\) and \(V_j\in\mathcal V_{\mu_j}\) with compression to the current \(U_j\) nonzero positive semidefinite. Let \(U_{j+1}\) be its kernel there, \(F_j=U_j\ominus U_{j+1}\) and \(W_j=P_{F_j} V_j P_{F_j}\), extended by zero. We use the \(P_{F_j}\) now as Euclidean projections on label space. Scale so \(W_j|_{F_j}\ge I\). Stop when the kernel is zero, after at most \(m\) choices. The matrices \(W_j\) have orthogonal supports summing to the entire space. No increasing ordering of the energies \(\mu_j\) is required.

Use positive coefficients \(b_j\). With \(s\ge0\) define
\[
       C_s=I+\sum_j b_j e^{-\mu_j s} V_j,\qquad
       D_s=I+\sum_j b_j e^{-\mu_j s} W_j .
\]
For any prescribed \(M\ge1\), all \(b_j\) can be chosen \(\ge M^2\) so that
\[
                       \tfrac12 D_s\preceq C_s\preceq
                          \tfrac32 D_s\qquad(s\ge0).              \tag{CM5}
\]
In fact all blocks of \(V_j-W_j\) vanish except those having at least one endpoint in \(F_i\) with \(i<j\). On this endpoint the inverse square root of \(D_s\) has norm at most \(b_i^{-1/2} e^{\mu_i s/2}\), and on the other at most one. Hence the normalized block norm is bounded by
\[
             C\,b_j b_i^{-1/2}\exp[-s(\mu_j-\mu_i/2)].
\]
Here \(\mu_j>\lambda>\mu_i/2\). Choose \(b_j\) successively from last to first to make every such bound sufficiently small. Summing the finitely many bounds proves (CM5).

In particular, writing \(\beta=\max_j\mu_j<2\lambda\),
\[
               C_{s+t}\succeq \tfrac13 e^{-\beta t} C_s ,
                  \qquad \lim_{s\to\infty}C_s=I.                 \tag{CM6}
\]
The constants in the first bound do not depend on \(M\). Choose \(M\) larger than twice the maximum Euclidean norm of every desired mark. For each \(V_j\) choose a finite spectral vector realizing it at \(\mu_j\), in unobserved modes. Let \(y\) be the sum of those vectors with coefficients \(b_j\). By construction, if \(A\) denotes the quadratic coefficient array and \(D_s^{\rm heat}\) the diagonal heat on unobserved positive modes, then \(C_s=I+A D_s^{\rm heat}y\).



## 4. Sufficiency

Choose a fixed \(K>2\sqrt m\) and then \(\tau>0\) so large that
\[
                      \sqrt3 K e^{-(\lambda-\beta/2)\tau}<1/4 .
\]
This choice is independent of \(M\). Use any finite nonempty list of times at least \(2\tau\) and work first at their halves \(t_a\). Use the same low modes and noise law as [CL Section 3](cubic_law.md), retaining the entire finite pair space among the low modes. This is possible at sufficiently large cutoff \(R\). The core moment and step argument of CL Sections 3–5 used the heat-range hypothesis only for constructing its finite tree. Here is a direct substitute under (CM1)–(CM2).

Give each desired mark \(a\) a rare root with low vector \(w=(a,y)\), separating the observed and the unobserved entries. The norm of \(C_0^{-1/2}a\) is at most one by the choice of \(M\). At each later layer \(s\) below a large \(T\), use finitely many states with observed values \(u\) satisfying
\[
                       |C_s^{-1/2}u|\le K
\]
and unobserved values in a small ball about \(D_s^{\rm heat}y\), in a fixed finite coordinate space containing every occupied unobserved coordinate and all nonzero pair coefficients. Outside this space use zero. A transition from layer \(s\) to \(s+t_a\) needs mean \((e^{-\lambda t_a}u,D_{t_a}^{\rm heat}w_{\rm unobs})\) and raw observed second moment \(I+A D_{t_a}^{\rm heat}w_{\rm unobs}\). The normalized observed mean at the new layer has norm below \(1/4\) by (CM6). The normalized second moment is arbitrarily close to \(I\) by (CM5) and small unobserved deviations. Here normalization means applying \(C_{s+t_a}^{-1/2}\) on the observed space, on both sides for a matrix. The vanishing third tensor in (CM1) removes every contribution of the previous observed coordinates to the next raw second moment.

For every vector \(v\) of norm at most \(1/4\), the normalized moments \(v,I\) are strictly interior in the moment hull of the radius-\(K\) ball. For instance take the image of the uniform distribution on the ball of radius \(\sqrt{m+2}\) by \(w\mapsto v+(I-vv^\top)^{1/2}w\). Its support lies strictly inside the radius-\(K\) ball, it has the required moments, and it gives positive measure to an open set. This proves strict interior as in CL. The margin is uniform in \(v\) by compactness. Choose the unobserved deviation radius sufficiently small in all layers, independently of \(R\). The unobserved mean constraint has strict room on every transition since the heat on that finite space has norm below one. Thus finite sets of states with the required interior properties exist.

Choose \(T\), outside the semigroup, so large that for all coordinates used above \(D_s^{\rm heat}y\) is small in the weighted norm of CL when \(s\ge T\), and \(C_s\preceq2I\) there. The deviation radius may be made still smaller. For any transition whose target time exceeds \(T\), the normalized estimate on the observed mean now gives norm at most \(\sqrt6 K e^{-(\lambda-\beta/2)t_a}\). In CL4 the weighted norm on this first eigenspace costs the fixed factor \((1+\lambda)^P\). Increase \(\tau\), before \(M\) is chosen, to make the displayed bound meet the observed part of CL4. The core parameters can be chosen independently of all \(t_a\ge\tau\), since the heat tail tends to zero uniformly as \(\tau\to\infty\) and the same fixed noise amplitude is then admissible. This verifies the final interior condition for every terminal transition in the tree.

Apply CL Sections 3–5 without primary slots. The low-label system is finite and reversible, each observed product minus its low expansion belongs to the common kernel, and the smooth third tensor is reproduced on every low index. Thus every word through five is correct by pairing across the central observed letter on the finite pair space. The full cutoff follows from the low-eigenvalue prescription and the small hidden norm. Squaring each step recovers the listed time with a positive semidefinite transition and unchanged labels. The site set is finite with strictly positive masses, so its placement on a line at spacing \(a_0>0\) has a finite jump bound. This proves CM. \(\square\)

## 5. Checks and limitations

If the observed squared norm is constant on the smooth source, each \(\mathcal V_\mu\) at positive energy has trace zero. Then (CM2) fails for \(U=\mathbb R^m\). In this case (CM3) gives explicitly
\[
           I_m\succeq0,\qquad
              e^{-2\lambda t}|g(x)|^2\le
                        \operatorname{tr}P(gg^\top)(x)=m .
\]
Thus the scale of all possible observed values is uniformly bounded at that step. The same argument controls an individual projection when a positive definite quadratic form on it is constant. The general obstruction instead uses the separate time exponents, and can hold with no constant positive definite quadratic relation.

The proof uses a list-dependent finite site count and does not produce one fixed comparison with unbounded observations. The cone test classifies the possibility of simultaneous arbitrarily large values in all directions under (CM1). For a given direction in a failing system it may leave the range open. The resonance \(\mu=2\lambda\) requires a different covariance argument. No sufficiency at that resonance is asserted.



## 6. A scalar criterion at every fixed time, including the resonant level

**Theorem CM1.** Let the first positive eigenvalue \(\lambda\) be simple with normalized eigenfunction \(f\) and suppose \(\int f^3=0\) and \(f^2\) has finite spectral support. Use the cutoff \(\Lambda=\lambda\), including the whole first line. Let \(\mu\) be the least positive energy in the support of \(f^2\). For any fixed nonempty finite list of positive steps the following alternatives hold.

1. If \(\mu>2\lambda\), the suprema of the observed values in all bounded-mark comparisons through four are bounded by a common finite constant.
2. If \(\mu\le2\lambda\), every finite set of real numbers occurs simultaneously among the observed values in a single comparison through five on a finite subset of the line. All step matrices can be chosen positive semidefinite and reversible, and all mixed positive-gap words and the full cutoffs are respected.

The first assertion was proved in Section 2, which allowed a resonant level in its necessary test. For the second assertion take half-times \(t_a\), write \(b_a=e^{-t_a\lambda}\) and choose the core of CL Sections 3–5. The following proof shows how to enter that core even when a step is very short. All spectral inputs used in the tree belong to one fixed finite-dimensional space containing the support of \(f^2\).

**Two terminal states.** Add two rare states with observed label \(+1,-1\) respectively and all other spectral coordinates zero. For each half-step choose \(0<\alpha_a<b_a\) so small that the core densities \(1\pm\alpha_a Y_1\) are at least \(3/4\) everywhere. Let
\[
                          w_a=\frac{b_a-\alpha_a}{1-\alpha_a}
                              \ \in(0,b_a).
\]
A positive transition assigning \(w_a\) to the state of the same sign and the complementary mass to the core with the indicated density has observed mean \(\pm b_a\), second moment one and zero unobserved mean under the unperturbed core. The second moment uses \(\int f^3=0\). The same formula starting from any state with observed value near one of the two signs and small unobserved coordinates gives the required moments after a small adjustment of the core density. We detail the size requirement below.

**The preceding layers.** Put \(A_i=\int f^2\phi_i\) for all positive modes. Choose \(y\) in energy \(\mu\) with \(A y=B_0>0\), the scalar \(B_0\) large enough that \(1+B_0\) exceeds the square of every prescribed value. Regard \(y\) as an unobserved vector. Use it at every rare root, with that root's observed value prescribed separately. At each time \(s\) set
\[
                      C_s=1+B_0 e^{-\mu s}.
\]
Then
\[
                   C_{s+t_a}-b_a^2 C_s\ge1-b_a^2>0.             \tag{CM7}
\]
Choose small \(\delta>0\) such that for all \(s\ge0\) and each step,
\[
                     b_a(\sqrt{C_s}+\delta)<\sqrt{C_{s+t_a}} .
\]
Indeed the difference before adding \(\delta\) is bounded below by \((1-b_a^2)/(2\sqrt{1+B_0})\). For the finitely many positive sums \(s<T\), at layer \(s\) allow observed values in the two small intervals of radius \(\delta\) about \(\pm\sqrt{C_s}\), and unobserved values in a small ball of radius \(\delta'\) about \(D_s^{\rm heat}y\). Here \(\delta'\) may be chosen after \(\delta\). Values at the roots need only satisfy the original inequality on their squares.

For each internal transition the target mean \(m'\) and observed second moment \(c'\) satisfy
\[
           |m'|<\sqrt{c'},\qquad
                      |\sqrt{c'}-\sqrt{C_{s+t_a}}|<\delta/2
\]
with strict uniform margins by (CM7) on taking \(\delta'\) sufficiently small. Moments with this property lie in the interior of the moment hull of the two destination intervals. Indeed the two points \(\pm\sqrt{c'}\) give the required mean by positive probabilities. A small perturbation of either target moment still permits the same construction. The unobserved mean has room in its new ball by contraction. Finite outcome lists with strict margins follow as in CL. We can decrease both small constants, in the indicated order, at the outset.

For a transition with \(s<T<s+t_a\), the source label is arbitrarily close to one of the two terminal signs and the unobserved vector is arbitrarily small in its fixed finite-dimensional space on taking \(\delta,\delta'\) small and \(T\) large. Choose \(T\) outside the semigroup of sums. It suffices to assign \(w_a\) to the appropriate terminal sign and to adjust the complementary core density. Specifically the difference between the desired low mean and the vector having sole nonzero entry \(\pm b_a\) can be implemented by adding its dot product with the low labels to the outgoing core density, which originally has total mass \(1-w_a\). All these differences lie in a fixed finite spectral prefix, so a sufficiently small difference costs less than \((1-w_a)/4\) in sup norm independently of the final cutoff. By the original core moment identities this adjustment also produces exactly the desired second moment. This explains both the need for the fixed finite prefix and the uniform positive room in the construction.

**Reversibility and the spectral threshold.** Give the terminal signs the largest rare masses in the increasing hierarchy of CL Section 3, with the other layers ordered as before. Use the core corrections and background of CL Sections 3–5. When setting each outgoing terminal row, retain its self-loop of probability \(w_a\) in addition to the background. All further moment corrections from the small reversed contributions and the mass perturbations now cost \(O(R^{C-B})\) in core density, where \(B\) is the large hierarchy exponent of CL, unrelated to \(B_0\). This follows by the same Gram inverse as in (CL7). The late nonterminal rows using the terminal signs are handled by the same argument. Internal rows use strict interior. The global symmetric repair on the core and exact annihilation of the residual \(R_{11}\) are unchanged.

Relative to the rank-\((1+|I|)\) whole-law operator (CL5), the additional two loops are \(w_a\) times the orthogonal projection onto the two terminal site indicators. Their norm is exactly \(w_a\), and all other differences have norm \(o(1)\) by the rare ratios and the core perturbation estimate. The norm on the orthogonal complement of all low coordinates and the constant is therefore at most \(w_a+o(1)<b_a\) at a common sufficiently large \(R\). This is where the cutoff exactly at \(\lambda\) enters. All other retained low modes are below this same threshold on the heat side. The full low third tensor and the propagated pair identities give the five-observation comparison. Squaring the half-steps completes the proof. \(\square\)

## 7. A four-dimensional smooth source on the escape side

Use the unit quaternions \(S^3\), with the round metric of curvature one. Quotient on the left by the binary tetrahedral group and on the right by the cyclic group of order seven in a Hopf circle. The action of the product is free. Indeed a fixed point would make the two group elements conjugate up to inverse, so their orders divide both 24 and 7, forcing both identities. All functions constant along the Hopf fibers descend to \(S^2\) by \(q\mapsto q\mathbf i q^{-1}\). Left binary tetrahedral invariance there is precisely rotational tetrahedral invariance. A function with zero mean on each Hopf fiber and right order-seven symmetry has energy at least 49 by the one-dimensional Poincaré inequality along the unit-speed circle and integration. Fiber averaging commutes with the round Laplacian since it is averaging isometries. Thus energies through 48 come only from fiber-constant functions.

For clarity, the differential of the Hopf map sends a horizontal imaginary tangent vector \(u\perp\mathbf i\) at the identity to \([u,\mathbf i]\), of length \(2|u|\). By left equivariance the same dilation holds everywhere. Haar probability projects to rotation-invariant probability. The Dirichlet form on fiber-constant functions therefore gives four times the unit \(S^2\) Laplacian, with eigenvalues \(4l(l+1)\) on harmonic restrictions of degree \(l\).

Realize the tetrahedral action by pairwise sign flips and cyclic permutations of the three coordinates. An invariant monomial under the sign flips has its three exponents of the same parity. At degrees one and two the invariant harmonic spaces vanish, while at degree three the unique invariant line is \(xyz\). Thus \(f\) proportional to its Hopf lift is the simple first mode at \(\lambda=48\). Its third moment vanishes by reflection on the sphere. Its square is a polynomial of degree six on the sphere and has a nonzero degree-four projection. To see the latter, test against the harmonic restriction \(x^4+y^4+z^4-3/5\). Under the probability density proportional to \(x^2 y^2 z^2\), the expectation of \(x^4+y^4+z^4\) is \(5/11\), by the sphere monomial integral or successive beta integrals, different from \(3/5\). The degree-four level on the quotient is \(\mu=80<96=2\lambda\). All products have finite support. Append a circle whose first energy exceeds 96 and use the complete band through 48. The resulting four-manifold meets exactly the escape alternative of CM1.

By contrast the round first band has constant squared norm and consequently bounded mark norm at every fixed positive step, as seen in Section 5. The example proves that arbitrary large observed values at identical mixed words can genuinely occur on smooth sources even at fixed positive spacing and without any unbounded inputs on an individual model.
