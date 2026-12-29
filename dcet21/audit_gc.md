# AGC. Smooth calibration across singular sets and one averaging for every class

**Verdict.** [Theorem GC](lead_calibration.md) passes. In particular the finite-frequency Poisson closure, the two-time estimate for covariant jets and the continuity argument for the derivatives across singular points hold as written. Sections 1–4 give the checks. Sections 5–8 strengthen the conclusion: for a dense full-measure set of real period classes **one cometric average** suffices to make every degree-one cohomology class parallel. This single averaging preserves the original frequency bound and its torus contains translations accounting for all virtual abelian directions.

## 1. Finite-frequency closure

Write \(\pi\) for base projection and \(G^t\) for geodesic flow. A signal \(a(t)=\sum_{j=1}^m c_j e^{it\omega_j}\) with distinct real frequencies and all \(c_j\ne0\) has leading derivative Hankel determinant of size \(m\) nonzero by Vandermonde factorization, and all larger ones zero. Thus if the maximum term count for \(f\) is \(K\), the set with at least \(j\) terms is the union over \(j\le m\le K\) of the corresponding nonzero-determinant sets. It is open, even at collisions where smaller leading determinants might vanish. Off the union of the finitely many boundaries, the term count is locally constant. On positive-count pieces solving the leading recurrence and taking simple roots gives smooth local ordered frequencies and amplitudes by Vandermonde inversion. A zero-count open piece has zero differential for its signal at every time.

For two such functions, the phase-space differential of each signal is a sum of terms \((a_j'+it a_j\omega_j')e^{it\omega_j}\). Geodesic flow preserves the Poisson bracket. Thus the bracket signal on the common dense open locus has at most \(K_fK_h\) frequencies, with polynomial coefficients of degree at most two. Group equal frequencies before using boundedness. The leading positive-degree trigonometric coefficient, if nonzero, has positive limiting mean squared modulus, whereas boundedness of the displayed polynomial signal would force this coefficient to tend to zero. This proves the term bound there.

At a limiting state in a compact speed disk the trajectories remain in that disk. Every exponential coefficient of the bracket at nearby regular states is bounded by the supremum of the original smooth bracket on this disk, by Fourier means. After padding to the fixed cap and extracting a subsequence, the coefficients converge and the frequencies converge in the extended line. Testing against compactly supported smooth functions of time removes all escaping frequencies by integration by parts. Smooth dependence of the flow gives the actual bracket signal on the left. Both resulting functions are continuous in time, so the limit is pointwise and the term cap persists. The argument uses boundedness separately on each compact speed disk and needs no global bound on all of \(T^*M\). It also applies to repeated brackets including the kinetic energy, which is constant on every trajectory. For the convention \(\{f,h\}=\partial_q f\,\partial_p h-\partial_p f\,\partial_q h\) the expression \(\{f,\{h,H\}\}\) is precisely \(\Gamma_g(f,h)\) for base functions. This proves GC1.

Consequently the determinant \(a\) belongs to the finite-frequency algebra. Its nonzero set is dense whenever nonempty, since a geodesic from the interior of a zero set to a nonzero point would give an analytic signal vanishing on an interval but not later. The normal-coordinate argument of [AQ](lead_analytic.md) then needs no elliptic eigenfunction hypothesis. In the analytic metric atlas the nonzero real analytic determinant vanishes only on a null set.

## 2. The regular graph and bounded shear

By [HS1](hom_audit_as.md) the minimizing potential has Lipschitz differential and the graph of its dual field \(V\) consists of calibrated states, even at singular points. The characterization by \(hD=1\) is required only over \(a>0\), where recurrence gives it. The drift \(D\) of [AS](audit_singular.md) is definable because locally the frequency data are definable and only finitely many bounded integer homology matrices enter the formula at generic states. The closure of this finite union of candidate graphs still has the finite-choice property on every regular component. On a connected cell with fixed coincidence pattern a continuous selection cannot switch between distinct candidates, by local separation. Closing the graph over the regular locus gives the actual graph by continuity. Thus \(V\) is definable and smooth on a full-measure open subset. For both the dense smooth locus and eventual analyticity one can use [van den Dries and Miller, p. 1367](https://www.numdam.org/article/AIF_1994__44_5_1367_0.pdf#page=2). In particular finite \(C^N\) cell decomposition followed by Tamm's theorem on the open pieces suffices for each fixed definable function, and avoids needing an a priori analytic description of the full graph of \(V\).

For the vertical tensor \(J_x(t)\), the derivative of the observed coordinates in any initial velocity direction is a sum of frequencies times polynomials of degree at most one. The continuation along finitely many lines of initial velocities uses that the maximal leading determinant at the chosen origin is a nonzero polynomial of velocity. The meromorphic labels obtained in the real-root argument of [RF1](../dcet2/review_frequency.md) cannot have poles, because the bounded-speed Fourier means of all time derivatives bound every \(|\omega_j|^l\|A_j\|\). Each continued amplitude is bounded meromorphic, thus analytic, and cannot vanish to infinite order without vanishing identically. This proves the linear bound for \(du\,J_x\). At a fixed regular origin the determinant signal \(a(\phi_t x)\) is not identically zero. The closure of its translates in the finite-dimensional trigonometric span is compact and contains no zero signal, since translations preserve the supremum norm. For each nonzero nonnegative signal \(D\) in the closure, the product \(D(s)D(s+\epsilon)\) is nonzero somewhere in the chosen interval. This follows from analyticity and nonnegativity. Taking the supremum of the minimum of the two values gives a positive continuous function of \(D\) on that compact set. The resulting two positions have uniformly invertible differentials of \(u\) for this fixed origin. Their separation is exactly \(\epsilon\) because the speed is one and \(\epsilon\) lies below the injectivity radius. The smooth short logarithm and bounded backward shift therefore give the full estimate for \(J_x\), with the allowed dependence on \(x\).

On a smooth open piece of the graph, \(Y(t)=d_x\phi_t\) is invertible since each fixed flow map is bi-Lipschitz. The symmetry of \(\nabla V\) is exactly closedness of the dual form. The formula \(J=Y\int Y^{-1}Y^{-\top}\) follows by differentiating twice with the Jacobi equation. Writing \(P\) for the trace of the integral gives \(P(t)\le C_x(1+t)\sqrt{P'(t)}\). Integrating \(P'/P^2\) from \(t\) to \(T\) and retaining only the lower bound \(1/P(T)\ge0\) gives \(P(t)\le C_x^2(1+t)\) as \(T\to\infty\). No asymptotic for \(P(T)\) is assumed.

For the determinant estimate the change-of-variables inequality applies on the smooth pieces since each fixed-time map is Lipschitz and the complement has measure zero. Any nonzero leading positive power in the exterior product of the observed variation forces unbounded time-average norm on dyadic intervals. This follows from mean square, boundedness of each coefficient, and dominance over lower powers. Fatou then eliminates every such leading coefficient almost everywhere. At a regular starting point with this conclusion, \(|\det Y(t)|\) is bounded whenever \(a(\phi_t x)\ge\eta>0\) by the coordinate minor \(\sqrt{a}\). If the linear variation \(Z_x\) were nonzero, the product \(a(\phi_t x)Z_x(t)\) would be a nonzero trigonometric sum. Its mean square and boundedness give a fixed positive lower fraction of times in every long dyadic interval at which both factors have positive lower bounds. There \(\|Y(t)\|\gtrsim t\) and \(\|Y(t)^{-1}\|\gtrsim t^{1/(d-1)}\), contradicting the preceding integral estimate. This argument works even if the other times approach singularities arbitrarily closely. It proves the fixed finite frequency list on connected pieces and, using interpolation at fixed times, its validity on the entire graph.


## 3. The quantitative jet estimate at a singular trajectory

Fix \(k\) and \(x\) in the smooth locus \(O\) of GC, contained in \(a>0\). In the \(u\)-coordinates of a regular target, the covariant \(k\)-jet of a map uses its ordinary coordinate derivatives up to order \(k\), target Christoffel coefficients and their finite derivatives, and smooth coefficients at the source. The target coefficients and all their required derivatives are quotients of gradient expressions by powers of \(a\), by the coordinate derivation rule. The same is true of all entries used to contract the target metric. A common exponent \(m_k\) exists because only finitely many terms occur at a fixed order. Thus
\[
    N_x(t)=a(\phi_t x)^{m_k}\|\nabla^k\phi_t(x)\|^2,\qquad
    D_x(t)=a(\phi_t x)^{m_k}
\]
belong to fixed finite trigonometric spans. To obtain the first identity one uses (GC4) with all the finitely many target numerator functions included. Fixed-time samples of \(u\circ\phi_t\) are smooth on \(O\), so derivatives in \(x\) do not differentiate the frequencies. Equalities across singular times hold by continuity in \(t\) of the fixed-source jets and the nonvanishing of \(a(\phi_0 x)\).

Take a finite determining sample \(t_i\) for the numerator space, with bounded inverse interpolation norm, so that
\[
   \sup_t |N_x(t)|\le C_k\sup_t D_x(t)
                           \max_i\|\nabla^k\phi_{t_i}(x)\|^2 .
\]
Divide the translated denominator by its full supremum norm. The resulting nonnegative functions lie in a compact subset of the unit sphere of the same finite-dimensional trigonometric space. The joint two-sample estimate from Section 2 is now uniform over this compact set. At the selected times \(T+s,\ T+s+\epsilon\), divide by \(D_x\). The unknown scale cancels before taking a square root. Thus there is no loss as the determinant amplitude tends to zero with the starting point.

All derivatives of the map
\[
        (q_0,q_1)\longmapsto (q_0,\epsilon^{-1}\exp_{q_0}^{-1}q_1)
\]
are uniformly bounded on a fixed compact neighborhood of the pairs on these calibrated segments. After the smooth time shift \(-s\), the chain rule gives (GC6). The choice of \(s\) can depend on \(x,T\): for estimating a derivative at that point one freezes this value and uses the identity for the **entire map near the point** with that fixed shift. The selected times need not vary differentiably with \(x\). This is valid because the two-position formula holds wherever the input field has unit length, independently of the determinant test that selected the times.

For order one, \(V\) is Lipschitz, so the derivative bound on \(O\) is uniform. Each fixed-time map is Lipschitz, and integration on almost all chart lines extends the bound uniformly to all pairs, including for inverse times. On \(O\), \(Y(T)\) and its inverse are now uniformly bounded. The Jacobi identity gives the lower bound \(\sigma_{\min} J_x(T)\ge cT\) there, which by continuity at fixed \(T\) holds everywhere. For higher orders, the covariant chain formula in (GC8) is tensorial. At the highest order only the vertical derivative of the fixed-time geodesic map acts on \(\nabla^kV\), and all connection corrections involve lower derivatives. The same lower bound \(cT\) applies to the norm of a tensor after this map acts on its output index. Choose one fixed \(T>2C_k/c\) to absorb the highest derivative in (GC6)–(GC8). The resulting bound on \(O\) is uniform in \(x\), even though the fixed-time remainder may grow rapidly with this chosen \(T\). Using the resulting uniform-in-time bound on \(\nabla^k\phi_t\) then yields the \(O(1/T)\) approximation by continuous tensor fields as \(T\to\infty\). The approximation estimate on a dense subset makes them uniformly Cauchy everywhere.

For the last passage to true derivatives, an almost-everywhere statement alone would not suffice for arbitrary continuous functions. Here the closed exceptional set is definable and null. Almost every compact coordinate segment parallel to a chosen coordinate axis meets it in finitely many points, by Fubini and one-dimensional definability. Integrate on the resulting intervals, taking their endpoints by continuity, and pass to arbitrary parallel segments. The continuous tensor limits therefore give the classical derivative of the preceding order including the coordinate connection terms. This completes the check of the induction, also at \(k=1\).

## 4. Compact group and iteration

The average of the pulled back metrics has uniformly positive lower bound by the inverse derivative estimate. Smooth precompactness follows from all the jet bounds on compact \(M\). Any smooth limit along a sequence of increasing averaging lengths is invariant under every fixed flow time by the bounded end-interval estimate. Its isometry group gives a compact Lie group containing the flow. The closure is connected abelian. In the description by frequencies, a kernel element preserves \(u\) and permutes a finite fiber made entirely of regular points, which exists by Sard and local openness at one regular point. The stabilizer of a point of that fiber fixes an open patch and is trivial by uniqueness for isometries of the auxiliary metric.

For the cometric average, translation by a closed form and removal of the cotangent lift give exactly the oscillatory Hamiltonian used in [RA, Section 3](rf_average.md). The original and averaged velocities need only be bounded on the fixed compact tube in the moving variables. A fixed character on the compact torus is integrated along the dense flow, so no small-divisor condition is involved. At most \(K\) original vector frequencies survive across all demodulation slots together, since a term can have bounded offset from at most one of the distinct fast frequencies. This argument can be performed on the entire line by testing on arbitrary compact time intervals and taking a single subsequence for the finite list of amplitude and offset parameters. It proves the common term bound. Poisson closure then rebuilds the determinant for the new metric. Since the tuple itself is unchanged, the one-point rank hypothesis persists.

The old parallel directions are Killing for the metric at their own averaging stage, and their flows act trivially on cohomology. They preserve the unique subsequently chosen extremal representative and commute with its dual. Evaluating the new closed form on an old field gives a constant, proving invariance of the old closed dual under the new flow as well. Thus averaging preserves the previous pairings and parallelism. The final translation submersion and the finite cover of its base give the asserted product with the totally geodesic fiber. The smooth-product assertion makes no claim that all universal deck actions on the fiber have finite order.


## 5. Variation of a whole family of period classes

The following refinement uses the original cometric throughout the construction of the compact action. All identifications in Sections 5–7 are on the finite cover \(M\) of GC with \(\pi_1(M)=\mathbb Z^b\), \(b>0\). Use period coordinates \(h\in(\mathbb R^b)^*\setminus\{0\}\). Write \(m(h)=\|h\|_{\nu^*}\), and let \(\alpha_h\) be the minimizing representative in its **actual** scale with \(V_h=g^{-1}\alpha_h\) and flow \(\phi^h_t\). Thus \(V_h\) has speed \(m(h)\), varying with \(h\). Let \(T_h\) be the smooth compact torus given by GC, the closure of this flow. Write
\[
                     \bar g_h^{-1}=\int_{T_h} k^*g^{-1}\,dk
                                                                  \tag{AGC1}
\]
for its normalized average, with the pullback convention for contravariant tensors.

**Theorem AGC.** For a dense full-measure set of \(h\), the one metric \(\bar g_h\) has \(b\) linearly independent parallel one-forms. They are dual for \(\bar g_h\) to infinitesimal generators of \(T_h\). Every degree-one real class has a parallel representative for this metric. Its universal Riemannian cover and a smooth finite cover split as in GC, and the original frequency bound on \(u\) is preserved. Thus GC's iterative construction can be performed in one averaging for a generic choice of class.

**Proof, parameter regularity.** The graph of \((x,h)\mapsto V_h(x)\) on a compact parameter annulus and each compact analytic base chart is definable over restricted analytic functions. Indeed on unit velocities the drift \(D\) is continuous and definable by GC. At any one regular point \(x_0\)
\[
                      m(h)=\max_{|v|=1} hD(x_0,v),
\]
by the supporting-functional and attainment argument of [AS](audit_singular.md). Hence \(m\) is definable, and at \(a(x)>0\) the unique unit maximizer is \(V_h(x)/m(h)\). The continuous extension to all \(x,h\) is definable by closure. Joint continuity follows from the locally uniform Lipschitz bound in \(x\) and the compactness-uniqueness argument of [HS2](hom_audit_as.md) for varying periods. Here the argument for the potentials gives convergence in \(C^1\) on compact subsets of the universal cover. The real vector fields and one-forms transform analytically under the fixed metric. Normalizing by \(m(h)\) is legitimate throughout the annulus.

In particular there is an open full-measure subset of the product on which \(V_h(x)\) depends smoothly, even analytically, on both variables. It is important that for **every** fixed \(x\) the map
\[
                         h\longmapsto V_h(x)
\]
is injective. Equality of two values gives equality of their norms and hence equality of the corresponding normalized velocities. The very same line is a calibrated geodesic for both normalized classes. Its drift is the same stable boundary point, and uniqueness of its supporting functional follows from HS1. Therefore the periods agree.

It follows that the partial derivative \(\partial_h V_h(x)\) has rank \(b\) on an open full-measure subset of the product. Indeed in the analytic open pieces the rank-deficient locus is definable, and if it had interior then on a product box choose a point of maximal such rank. A nonzero minor of this maximal rank persists nearby if the rank is positive. For fixed \(x\) the map would have constant rank less than \(b\) on an open parameter set, contradicting injectivity by the rank theorem. Rank zero on an open box gives the same contradiction. The exceptional definable set has empty interior and hence measure zero. By Fubini, at almost every fixed \(h\) these full-rank product patches meet a dense open full-measure set of \(x\). Intersect that set with \(a>0\). This step does not require any assertion of uniform differentiability across the parameter exceptional locus.

## 6. A common phase list over a parameter patch

For fixed \(h\) apply (GC4) to \(u\), rescaling the time variable from unit to actual speed. Drop the frequencies whose vector amplitude vanishes identically. The remaining list has at most the original common bound \(K\) on the number of vector frequencies in a single geodesic. In fact the amplitude functions on \(M\) are analytic: compute them by a fixed finite interpolation from \(u\circ\phi^h_{t_i}\), using analyticity of the metric, tuple, and the individual \(V_h\). Each nonzero analytic vector amplitude is nonzero on a dense open subset of connected \(M\). Hence some regular \(x\) sees every remaining frequency, so the total count is no greater than the initial cap on individual signals.

Write \(k(h)\) for the number of frequencies in this minimal global list. It is lower semicontinuous and definable on compact parameter annuli. The criterion \(k(h)\ge j\) is the existence of \(x\) and a real scalar combination of the tuple whose leading Hankel determinant of size some \(l\in[j,K]\) is nonzero there. Indeed finitely many nonzero amplitude vectors can be detected by one common real scalar combination. The time jets are analytic functions of the initial state, restricted to the definable graph. The nonzero determinant test is open by continuity at each fixed \(x\). Thus \(k(h)\) is locally constant off a closed null definable set.

On the open set of constant count choose a fixed detecting origin \(x_0\) and scalar component at one parameter. The top determinant is still nonzero on a smaller neighborhood. For all parameters there this one detection recovers the entire global frequency list. On a full-measure open subset of that neighborhood \(V_h(x_0)\) is analytic in \(h\). The scalar recurrence and ordered simple roots therefore give a common ordered analytic list \(\omega=(\omega_1,\ldots,\omega_k)\) there. One may use countably many such parameter neighborhoods and take connected open pieces. Every \(h\) in these pieces has
\[
                u(\phi^h_t x)=\sum_j A_j(x,h)e^{it\omega_j(h)}
                      \quad\text{for all }x,t.                    \tag{AGC2}
\]
Amplitude recovery from the first \(k\) vector jets is valid even at \(x\) where some of the terms vanish. It gives joint analyticity at every point where \((x,h)\mapsto V_h(x)\) is analytic.

Fix one connected parameter piece. Each integer relation among the \(\omega_j\) either holds identically there or holds only on an analytic null set. Off the countable union of the exceptional null sets define
\[
            \mathfrak t_h=\{\zeta\in\mathbb R^k:
                      m\cdot\zeta=0\text{ whenever }m\in\mathbb Z^k,
                                      \ m\cdot\omega(h)=0\}.
\]
For every parameter direction \(\eta\), \(\partial_\eta\omega(h)\in\mathfrak t_h\), since all the numerical relations at such an \(h\) hold identically near it. The image of \(T_h\) on the observed coefficient functions in (AGC2) is exactly the phase closure of \(\omega(h)\), with Lie algebra \(\mathfrak t_h\). Indeed translating along the flow multiplies the amplitude functions by the corresponding phases, and taking closure gives the homomorphism on the entire compact group. A group element determines a unique list of phase values, since no retained coefficient function is identically zero. The map from group elements to phase values can have a finite kernel, as proved in GC §7. It is therefore an isomorphism on Lie algebras. Denote the smooth infinitesimal generator on \(M\) lifting \(\partial_\eta\omega(h)\) by \(X_\eta\). By differentiation in the compact group,
\[
                         du_x X_\eta(x)
                         =\sum_j i A_j(x,h)\partial_\eta\omega_j(h).
                                                                  \tag{AGC3}
\]
The generator is a Killing field of the averaged metric (AGC1). At this stage it is not known to be parallel.

## 7. The derivative of the phase is a parallel field of the average

Fix \(h\) satisfying the generic conditions of Sections 5–6, and any regular \(x\) in one of the full-rank jointly analytic patches at that \(h\). Let
\[
      Y(t)=d_x\phi^h_t,\qquad J(t)=d_v\exp_x(tv)|_{v=V_h(x)}.
\]
In the second formula the differential is with respect to \(v\), so \(J'(0)=I\) in parallel frames. Since the dual form is closed, the Wronskian identity of GC and [RA4](rf_average.md) gives
\[
    \frac{Y(t)^{-1}J(t)}{t}
        =\left(\frac1t\int_0^t ((\phi^h_r)^*g^{-1})_x\,dr\right)g_x^\flat
                            \ \longrightarrow\ (\bar g_h^{-1})_x g_x^\flat .
                                                                  \tag{AGC4}
\]
The identity holds also at nonunit speed: the Jacobi equation and the parallel-frame initial derivative use the actual velocity, and symmetry of \(\nabla V_h\) is unchanged. The convergence is normalized Haar averaging for the dense translation, by uniform approximation by finite character sums.

Choose \(t_j\to+\infty\) with \(\phi^h_{t_j}\to\mathrm{id}\) in the smooth torus action. Then \(Y(t_j)\to I\) in a chart and all the phases \(e^{it_j\omega_l(h)}\to1\). Differentiate (AGC2) in \(\eta\) at the fixed \(x,h\) for each **fixed** \(t_j\). The original metric is independent of \(h\), so the derivative on the left is precisely \(du_{\phi^h_{t_j}x} J(t_j)\partial_\eta V_h(x)\). Divide by \(t_j\). Each amplitude derivative on the right is a fixed finite vector times an exponential divided by \(t_j\), hence negligible. Using (AGC3)–(AGC4) gives
\[
            du_x\,(\bar g_h^{-1})_x\partial_\eta\alpha_h(x)
                                     =du_x X_\eta(x).
\]
Regularity of \(x\) permits cancellation of \(du_x\). On the jointly analytic open set of these regular points,
\[
                         \bar g_h^\flat X_\eta
                                     =\partial_\eta\alpha_h .     \tag{AGC5}
\]
The right side is closed there by differentiation of \(d\alpha_h=0\) in both variables. The left side is a smooth global one-form, so its exterior derivative vanishes everywhere by density. Thus \(X_\eta\) is Killing with closed metric dual, and hence parallel. At any one full-rank patch the right side has rank \(b\) in \(\eta\), giving \(b\) independent parallel fields and their duals. No globally uniform \(h\)-derivative of the original representative was assumed. In particular the proof does not require interchanging differentiation in \(h\) with integration over a loop meeting the singular set.

A parallel form which is exact on the compact base is zero by evaluating at an extremum of a primitive. Since the first real cohomology has dimension \(b\), the parallel forms obtained account for all classes. Integral representatives, the universal isometric splitting and the smooth finite product cover now follow as in GC §8. The single average preserves the original term cap by the moving-frame argument of GC §8. The good parameters form a full-measure set on every bounded annulus and hence a dense full-measure subset of the nonzero classes. This proves AGC. \(\square\)

**Pointwise consequence for the initial metric.** At each of these generic parameters the partially defined \(\partial_\eta\alpha_h\) on the regular jointly analytic locus has the unique smooth extension \(\bar g_h^\flat X_\eta\) and full rank \(b\) at every point in that extension. The proof establishes no invariance of the initial metric under the whole torus and no pointwise linear dependence of \(\alpha_h\) on its periods.


## 8. The Hessian of the dual stable energy

There is an intrinsic normalization of the fields in (AGC5). On the period vector space put
\[
                   \mathcal E(h)=\tfrac12\|h\|_{\nu^*}^2 .
\]
For \(\eta\) a period direction put \(\beta_\eta=\bar g_h^\flat X_\eta\) at a good parameter. Then for almost every nonzero \(h\),
\[
 \begin{aligned}
          {}[\beta_\eta]&=\eta,\\
          D^2\mathcal E(h)(\eta,\zeta)
                         &=\bar g_h^{-1}(\beta_\eta,\beta_\zeta).
 \end{aligned}                                                     \tag{AGC6}
\]
The right side is constant on the manifold. In particular the Hessian is positive definite at these parameters. The statement is pointwise in parameter, with no uniform lower bound on the eigenvalues being claimed.

**Recovering the periods after differentiation.** Restrict first to a small compact rectangular parameter box avoiding zero and one compact spatial coordinate box. Every coordinate of \(\alpha_h(x)\) is bounded, continuous and definable in both variables. Its restriction to a line parallel to one parameter axis is absolutely continuous. Indeed it is \(C^1\) and monotone on finitely many open subintervals, and its integral derivative gives the full increment on each by taking endpoint limits and continuity. The number of monotonicity intervals is bounded uniformly over the parameters and spatial point by definable cell decomposition. Thus the partial derivatives in \(h\) have uniformly bounded integrals in the coordinate line variable, and are locally integrable in all variables. Integration by parts along lines and Fubini justify differentiation in the sense of distributions under any fixed smooth spatial integral, and the resulting derivatives are the classical ones on the jointly analytic locus almost everywhere.

Here one may recover cohomology by smooth integrals without reference to singular loops. Choose a smooth metric on \(M\) and the corresponding harmonic representatives for a basis of the degree-one classes. Pair a closed form with each harmonic representative in the integrated metric inner product. These functionals vanish on exact forms by integration by parts and distinguish cohomology classes by the positive definite harmonic Gram matrix. Alternatively take the already available \(b\) independent parallel forms of one of the smooth averaged metrics from Section 7, using that metric for all parameter values in the calculation. This avoids any extra regularity theorem on harmonic forms. The integrals of the closed forms \(\alpha_h\) are linear functions of their periods \(h\). Hence differentiation gives the corresponding functionals for class \(\eta\) almost everywhere in \(h\), first for the finitely many coordinate directions, then for all \(\eta\) by linearity. Intersecting with the full-measure set of Section 7, their derivatives in the integrals agree with the globally smooth \(\beta_\eta\) by (AGC5) and Fubini. This proves the first identity in (AGC6).

**Lower estimate.** Fix such a parameter where \(\mathcal E\) is also analytic locally, which holds almost everywhere by definability. Use normalized volume \(\mu\) of \(\bar g_h\), invariant under \(T_h\). For any period \(k\), integration of \(\alpha_k-\alpha_h-\beta_{k-h}\) on the vector field \(V_h\) has mean zero, as this form is exact and the measure invariant. Moreover \(\beta_\eta(V_h)=D\mathcal E(h)\eta\) pointwise by differentiation on the regular patches and continuity. Expanding the original pointwise squared norm of \(\alpha_{h+t\eta}\) and integrating gives
\[
  \mathcal E(h+t\eta)-\mathcal E(h)-tD\mathcal E(h)\eta
                   =\tfrac12\int_M|\alpha_{h+t\eta}-\alpha_h|_{g^{-1}}^2\,d\mu .
\]
After division by \(t^2/2\), Fatou's lemma and (AGC5) give
\[
       D^2\mathcal E(h)(\eta,\eta)
                 \ge\int_M|\beta_\eta|_{g^{-1}}^2\,d\mu
                 =|\beta_\eta|_{\bar g_h^{-1}}^2 .
\]
Indeed \(T_h\) preserves \(\beta_\eta\) since it is the averaged-metric dual of a generator of this abelian isometry group. Averaging the integrand over this action gives the pointwise constant on the right by (AGC1) and parallelism.

**Upper estimate.** Write \(c(x)=\tfrac12|\beta_\eta|_{g^{-1}}^2\) and \(C=\tfrac12|\beta_\eta|_{\bar g_h^{-1}}^2\). Time averages of \(c\) along \(\phi_t^h\) converge uniformly to \(C\). This follows by approximating the continuous function on \(M\times T_h\) by finite sums of products of continuous functions on \(M\) and characters of \(T_h\). Each nonconstant character has nonzero frequency on the dense one-parameter subgroup. Put
\[
             q_T(x)=\int_0^T(1-r/T)c(\phi_r^h x)\,dr .
\]
Then \(V_h q_T+c\) is precisely the time average through \(T\). For fixed \(\epsilon>0\) choose a finite \(T\) making that average within \(\epsilon\) of \(C\). Test the class \(h+t\eta\) by the smooth closed form \(\alpha_h+t\beta_\eta+t^2dq_T\). Taking half its squared pointwise norm in the original metric and then the supremum gives
\[
        \mathcal E(h+t\eta)\le
          \mathcal E(h)+tD\mathcal E(h)\eta+t^2(C+\epsilon)+O_T(|t|^3).
\]
Here \(T\) is fixed before \(t\to0\). Letting \(\epsilon\downarrow0\) proves the reverse inequality. Polarization proves (AGC6). \(\square\)

In particular the variations of the extremal representatives converge strongly in \(L^2(\mu)\) in each direction at those parameters. Indeed the difference quotients converge pointwise almost everywhere to \(\beta_\eta\), and their squared norms converge by the exact energy expansion and (AGC6). Boundedness in \(L^2\) and convergence in measure give weak convergence to the same limit, hence norm convergence. This last assertion concerns parameter variation of the smooth metric problem alone.
