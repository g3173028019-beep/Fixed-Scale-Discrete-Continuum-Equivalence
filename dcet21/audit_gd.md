# AG. Verification of the geodesic growth arguments and quantitative jet bounds

**Verdict.** [GD, GD3 and GD4](geo_final_dynamics.md) pass under the stated full-rank-at-one-point and high-time-rank hypotheses. The stronger uniform polynomial estimate [GU](lead_uniform.md) also passes. The finite invariant data used in these arguments are available by the gradient algebra and the reached finite quotient. There is no assumption that an observation chart differentiates injectively on a singular trajectory. The finite list obstruction still concerns the proposed dimensions strictly below its rational time rank.

**Further results.** Sections 6–9 prove four refinements. All geodesic closures, including those on singular strata, are embedded isotropic tori. All initial derivatives of reached finite spectral sums on each trajectory are polynomials in time with analytic quasiperiodic coefficients. Each individual differential cocycle is comparable in norm to the exponential of one nilpotent symplectic generator. This gives an integer growth power for every nonzero Jacobi datum and linear growth as an upper bound whenever a Lagrangian subspace consists of bounded data. On a compact torus extension the linearized cocycle admits an exact analytic frame in which the dynamics are given by that constant nilpotent generator.

Sections 1–3 audit the proofs. Section 4 gives a uniform **linear** differential bound, and degree-\(j\) bounds at every derivative order \(j\), when a tuple from the finite-frequency algebra is immersive everywhere. Section 5 gives another uniform polynomial proof in the singular case. It works by resolving one fixed ideal of time jets and taking a small complex circle in a bounded time interval. The method does not use any return assumption or any volume-preservation argument to propagate estimates. We make no assertion of linear growth under just the singular hypotheses.

## 1. The fixed-state arguments

Work on the analytic finite cover \(X\) of [AQ](lead_analytic.md), with finite isometry group \(D\), unit tangent bundle \(Y=SX\), and geodesic flow \(G^t\). Pullback from the base respects all smooth operator domains. In particular the reached smooth domain consists of all smooth invariant functions. The span \(\mathcal W\) of words in \(L\) and observed multiplications on the unit contains the entire algebraic direct sum of invariant energy spaces by [V §2](lead_valence.md). For precision, its elements have finite spectral support, so applying one spectral projection to an individual element requires only a polynomial in \(L\) on that finite list. Hence every projected generating vector belongs to the span, and closure on a fixed finite-dimensional energy space changes nothing. Conversely each word is a finite reached spectral sum. Smooth spectral truncation gives density in each fixed \(C^j\) norm on invariant functions by elliptic estimates. On the positive Gram determinant locus the angular derivative and Laplace formulas of V are formulas in the localization \(\mathcal A[a^{-1}]\). They also compute the Christoffel symbols and contractions of the jets used in GD3. Thus a finite list of these smooth global functions admits one nonnegative power clearing all denominators, and the identities then extend everywhere by continuity.

The recurrence argument [AC §3](audit_rc.md) applies to each scalar gradient expression, including ones with degenerate differential. It can be applied on \(TX\), which is connected even in dimension one, before restricting to \(SX\). The analytic companion equation \(p_w(\partial_t)f_t=0\) has only imaginary roots for real states by continuity from the maximal Hankel locus. For a state derivative of order \(l\) at a fixed \(w\), differentiating the equation gives an inhomogeneous equation in which the terms on the right involve lower-order state derivatives and their time derivatives. Induction gives the common annihilator \(p_w(\partial_t)^{l+1}\). This verifies the exponential-polynomial assertion without differentiating a colliding list of individual frequencies.

For a finite list with common denominator \(A=a^m\), at a fixed state some homogeneous initial-state jet of \(A_t=A\circ\pi G^t\) is nonzero already at zero time, by analyticity of \(a\) and submersivity of \(\pi\). For the lowest time-nontrivial jet of degree \(j\), every lower jet vanishes for all \(t\). Multiplication of homogeneous polynomials is bounded below on the product of fixed-degree unit spheres, since there are no zero divisors. Selecting one nonzero scalar coefficient \(b(t)\) of the \(j\)-jet controls the whole jet norm from below. Its product with its time shift by a fixed short \(\epsilon\) is a nonzero entire exponential polynomial. Translation on a finite span enlarged by lower powers of each time polynomial has inverse norm growing polynomially in the translation time, as follows by the binomial formula and the imaginary frequencies. Restriction to any nondegenerate real interval gives a genuine norm. This proves GD4 in its equation-number sense, and the same argument applies when one also inserts the numerator of the invariant Gram determinant. Products of nonzero analytic functions here cannot vanish identically. Polynomial upper bounds on the other factors turn the product lower bound into simultaneous lower bounds. Division of jets through order two in the equation \(A_t h_t=(Ah)_t\) is then legitimate at both selected times even if the original value \(A_t\) vanishes.

For the return argument, an isometry in \(D\) fixing the initial state fixes the entire trajectory. An element fixing the base point but not the velocity fails to fix any sufficiently short nonzero point along the trajectory, by the inverse short exponential map. Elements moving the base point are excluded by continuity and finiteness. The two small balls of GD §4 therefore admit the indicated invariant jets by radial cutoff and translation. Density in \(C^2\) preserves tangent independence and the strictly positive Hessian needed after canceling the tangent gradient. Gradients at a fixed point are invariant covectors, so vanishing on the fixed tangent space is full gradient vanishing. Freezing the coefficients of the combination at the target is essential. It removes the uncontrolled second derivative of \(\pi G^t\) by the chain rule. The map to two positions a fixed time \(\epsilon<\operatorname{inj}(X)\) apart has a smooth inverse on its image with bounded differential, so controlling the two position differentials controls the whole state differential. Uniformity over the short translations then gives the return estimate in either time direction.

On the compact unit tangent bundle of \(Y\), the normalized derivative cocycle has no singularities because the maps \(G^t\) are diffeomorphisms. The logarithmic observable is bounded continuous. For each invariant probability the pointwise ergodic averages and the simultaneous recurrent subsequence exist almost everywhere. The base state of a recurrent lifted state returns arbitrarily close to itself, so the polynomial return estimate forces the limiting average to be nonpositive. Empirical measures of arbitrary putative long expanding segments have invariant weak limits by telescoping. This proves the asserted uniform upper exponential rate, and time zero supplies the lower bound zero for the logarithm of the supremum. The inverse flow gives the opposite time direction. Thus the subexponential conclusion does not require any uniform choice of the recurrent neighborhoods.

For GD3 the maximal rank along a single orbit is an attained integer. The determinant of one maximizing list is positive on an interval and belongs after clearing the common denominator to the measured gradient algebra. Taking the same scalar coefficient of the degree-\(j\) jet in the product identity for this determinant gives \(b(t)\Delta(\pi G^t w)\), which is an exponential polynomial, nonzero on some open interval. The simultaneous translation estimate therefore yields an inverse-polynomial Gram determinant at both selected times. Maximality gives full spanning of the invariant first and second jets at those times. Solving for the invariant pair \((0,g_y)\) by the Gram matrix costs at most a polynomial by cofactors. This proves the unrestricted fixed-state estimate, including the speed correction when one passes from unit velocities to Jacobi fields with arbitrary initial data.


## 2. Limiting signals and the polynomial component count

In GD §7, write \(h_t(w)=A(t)/B(t)\) as there. The leading time-polynomial degree of \(A\) cannot exceed that of \(B\). Otherwise take arbitrarily large returns to a phase with nonzero leading numerator and use boundedness of the original signal. On the compact torus obtained from a rational frequency basis, each shifted leading denominator \(s\mapsto B_b(ze^{is\omega})\) is nontrivial by density. It determines the continuous limiting signal even where it vanishes, since its real zeros are isolated. Formally one can take the intersection of the compact closures of the joint phase-state trajectories over all positive tails. Its projection covers the torus, and the limiting signal at zero is constant on each projection fiber. It therefore descends continuously. This verifies the compactness step without assuming the limiting state itself is unique.

Analyticity of the original metric, the finite word functions and the short-time flow gives a common bounded complex extension on a small time disk at all real states by a finite chart cover. At each phase choose a circle on which the leading denominator does not vanish. Compactness of the phase torus gives finitely many circles and a common positive lower bound on at least one of them for each phase. The real identities continue analytically inside. On the chosen circle both normalized leading approximations have error \(O(1/|t|)\), in either direction, so the maximum modulus principle gives the estimate at zero. Taking synchronous returns of two phase rotations gives the implication in GD7 about the two ends of time. Separation of the finite quotient by invariant smooth functions suffices here. Equality of geodesic states in the cover is not inferred from equality of an individual limiting signal.

For GD4 in its theorem-number sense, the finite separating family of quotient observables follows by Noetherianity **and** continuation on connected incident analytic strata. A generating list of germs alone would not give a common neighborhood for all the remaining differences. A locally finite stratification leaves only finitely many nearby strata at the chosen point. Discard closures of nonincident ones and continue each remaining germ identity on its original connected stratum, including after the neighborhood is shrunk. Compactness then gives the stated finite list. The same argument gives the finite Gram-rank list of GU §3.

On the dense regular part the cometric, numerator functions, regular-sheet indicator and their required derivatives are algebraic over the regular \(u\)-coordinates, by V. One must omit the finitely many discriminants, leading coefficients and norms of the nonzero algebraic denominators before ordering roots. Within a connected open component of the remaining parameter set, a choice of real simple branches which is realized at any regular point is realized throughout. Openness follows by the inverse function theorem. Closedness follows by compactness of \(X\) and the exclusion of zeros of the regular-sheet indicator and the Gram determinant. This gives a finite semialgebraic description. Since the tuple of [AT](lead_lifts.md) separates the regular sheets modulo \(D\), the actual preimages project by a finite covering of degree at most \(|D|\). Adjoining velocity coordinates by the invertible regular differential preserves this covering property. It is enough to work on these open pieces. No parametrization at singular points is required. At each fixed \(T\) the extra finitely many conditions \(A(\pi G^{j\tau}w)>0\) preserve density by invertibility of the finite-time maps.

The frequency variables are bounded on bounded speeds by the analytic recurrence of Section 1. The amplitude variables are bounded by time averages. Hence \(\tau\) may be chosen once with the required short inverse and uniform phase margin. Writing \(t_i=\tan(\tau\omega_i/2)\) works on a fixed larger box, and its derivative is \((\tau/2)(1+t_i^2)\) in that coordinate. Clearing positive denominators introduces polynomial degree \(O(1+T)\) in all sign tests, including the sampled \(A\)-tests. The number of such tests is \(O_\epsilon(1+T)\) with fixed ambient dimension. I checked the estimates in [Gabrielov and Vorobjov, Theorems 3.4 and 3.7, pp. 7–8](https://www.math.purdue.edu/~gabriea/GV02.pdf#page=7). After the optional parametrization of the box by all of \(\mathbb R^m\), the enlarged fixed chain length \(k'\) includes the \(m\) functions \((1+x_i^2)^{-1/2}\). Their derivatives are polynomial in their coordinate and chain value. The sign-count exponent \(2(m+k'+1)\) and the component exponent \(2m+k'\) add to \(4m+3k'+2\), as stated. Each sign condition is a conjunction of equalities and strict inequalities after choosing the signs. Connected components of the restricted analytic sign sets are path connected by the local stratification property. Lifting through the bounded covering multiplies the count by at most \(|D|\).

Finally, independently at each sampling instant, the connected image of one lifted piece lies in the union of the \(|D|\) small balls about translates of one reference trajectory position. It lies in one connected chain of these balls. Bounding diameter by \(2|D|\delta\) thus requires no coherent choice among translates as time changes. The extra last sample controls the final speed by the inverse short exponential map. The same argument includes zero velocity on a bounded speed disk. Taking closures of the finitely many pieces at each fixed \(T\) covers all states by density and does not increase their segment diameters beyond the chosen margin. This checks the difference between counting signs on the quotient and controlling the complete lifted flow.

## 3. Uniformity in GU

The companion equation for each fixed derivative order has bounded dimension and bounded analytic coefficients on the compact unit bundle. Triangularization by a unitary matrix and successive integration give polynomial growth of both forward and inverse evolution, without lower bounds on any frequency gap. The simultaneous bound GU3 follows from compactness of the companion coefficients and normalized nonzero initial derivative vectors. A limit vector of norm one gives a nontrivial analytic signal. It and its translate are simultaneously nonzero somewhere in the interval since their zero sets are discrete, giving a positive minimum for the maximum of the smaller norm. This proof also works for vector-valued jets.

The sets \(F_{j,r}\) of GU §4 are exactly the analytic zero sets indicated in GU4. If the first nonzero state jet has order \(j\), the last vanishing condition is the time identity for this jet multiplied by \(\Delta_{r+1}\). Since the nontrivial factor is analytic in time, the other factor vanishes identically. If the first order exceeds \(j\), the last condition is automatic. At any smaller order one of the preceding equations fails. Uniformly finite orders follow from the analytic zero-time denominator on the compact bundle and from the companion equations. Including the invariant metric in the space of admissible second jets ensures rank at least one, so that \(F_{j,0}=F_{j+1,N}\). At \(w\) in a consecutive difference the lower-order equations at the preceding set already vanish, and the analytic distance inequality applied to the complete preceding equations gives precisely the required lower bound on the remaining jet data. This explains why no lower-dimensional tangent restriction appears in GU6.

To check the stability step, use normalized Riemannian tangent frames along one comparison trajectory. A smooth positive invariant density bounds every determinant of its derivative cocycle above and below independently of the elapsed time. Estimates on whole initial products therefore control inverses by cofactors, and hence control every subproduct \(B_{k,l}\). For \(|u_0|\le (8m C_0 P(T)^2)^{-1}\), with the additional stated fixed chart-radius restriction, insertion of \(2P(T)|u_0|\) in the quadratic error sum gives at most \(4m C_0 P(T)^3 |u_0|^2\le P(T)|u_0|/2\). The differentiated error sum has coefficient at most \(2m C_0 P(T)^2|u_0|\le1/4\) times the largest derivative norm. This closes both inductions in the reference charts. Fractional times and negative times have the same estimates. Liouville density on the unit bundle meets these requirements. The finite induction over the closed analytic filtration proves the uniform polynomial bound. Higher derivatives follow by iterating the chain rule with the polynomial transition estimates for first derivatives on arbitrary subintervals. I find no gap in GU.


## 4. The immersive case has linear differential growth

**Theorem AG1.** Under GD, suppose a finite tuple \(U\) from \(\mathcal A\) is immersive at every point. For every integer \(j\ge1\) there is a constant \(C_j\) such that
\[
                \sup_{w\in SX}\|D^j_w G^t\|\le C_j(1+|t|)^j .
                                                                    \tag{AG1}
\]
Use covariant derivatives or fixed relatively compact analytic charts. The same estimates hold on each fixed bounded-speed disk bundle, with constants depending on the speed cap. For the observed trajectories \(f(\pi G^t w)\) the corresponding degree-\(j\) bound holds for every \(f\in\mathcal A\) even without the immersion assumption.

**Proof.** The scalar companion equation exists on all real velocities as explained in Section 1. Its coefficients and initial data are analytic on a compact real chart closure, and extend holomorphically to a common complex tube in that chart. Extend the velocity range slightly past the specified disk if necessary. The matrix exponential formula gives for real \(t\) a holomorphic extension of the scalar signal in the initial state to that fixed tube of supremum at most \(C e^{C|t|}\). On the real chart the supremum is bounded by \(\|f\|_\infty\) independent of time. The extension is defined by the scalar companion equation, without following complex geodesics for large time.

For a direct interior Bernstein estimate, restrict to any real unit coordinate line at a point of a smaller chart and choose a fixed complex parameter disk of radius \(2r\) inside the extension. The Taylor polynomial of degree \(N=\lceil C_1(1+|t|)\rceil+j\) about the center approximates the signal to within one on \([-r,r]\) by the geometric series of Cauchy bounds for sufficiently large \(C_1\). It has the exact derivatives of interest at zero. If \(P\) is that polynomial, then \(P(r\cos z)\) is a trigonometric polynomial of degree at most \(N\) and bounded on the real axis by \(1+\|f\|_\infty\). At complex \(z\) its modulus is at most this same number times \(e^{N|\operatorname{Im}z|}\), by the maximum modulus principle applied to the ordinary polynomial obtained by multiplying its Laurent form by the \(N\)-th power of the phase and using the reciprocal phase for the other side. Cauchy on radius \(1/N\) about \(\pi/2\) gives a bound \(C_j N^j\) for each \(j\)-th derivative there. The cosine change has nonzero derivative at \(\pi/2\). The same degree bound holds after inverting it and polarizing the resulting directional derivatives. A finite cover makes each constant uniform.

If \(U\) is immersive, the map
\[
              w\longmapsto (U(\pi w), U(\pi G^\epsilon w))
\]
is an immersion for \(\epsilon\) sufficiently small relative to the speed cap, by the inverse short exponential map. A finite collection of local left inverses has bounded derivatives of each fixed order on smaller patches covering the source. The chain rule applied to this map after \(G^t\), using the observed estimates at \(t,t+\epsilon\), proves (AG1). Products of derivatives whose orders sum to \(j\) have total power at most \(j\). This proves the theorem. \(\square\)

The linear power is attained by the unit geodesic flow on a flat torus in dimension at least two by varying the direction of the initial velocity. The estimate alone gives polynomial entropy exponent at most \(2d-2\) on the unit bundle by covering it by finitely many short flow boxes, sampling the time-change direction at fixed spacing and the transverse directions at spacing proportional to \(1/(1+T)\). The sharper \(s-1\) estimate of [DG](../dcet2/audit_geodesic.md) uses the phase parametrization when an embedding is available.


## 5. Independent uniform proof by analytic division

The following lemma also works for trajectories of analytic flows without an invariant volume. It requires only the displayed finite family of scalar equations, and gives a bound on every fixed state derivative of a quotient known in advance to be analytic.

**Lemma AG2.** Let \(Y\) be compact real analytic and \(\Phi^t\) a real analytic complete flow. Suppose analytic functions \(b,f,h\) satisfy \(b h=f\), and \(b\) vanishes identically on no component of \(Y\). Suppose each of \(b_t=b\circ\Phi^t\) and \(f_t=f\circ\Phi^t\) satisfies a monic constant-in-time differential equation of fixed order, with real analytic coefficients in the initial state and purely imaginary roots on all real states. Then all fixed state derivatives of \(h_t\) have uniform polynomial bounds in \(1+|t|\). In particular the nontriviality of \(b(\Phi^t w)\) on the trajectory through \(w\) is not necessary.

**Proof.** Let \(k\) be the order of the equation for \(b_t\). On \(Y\) use the fixed analytic ideal generated by \((\partial_t^j b_t|_{t=0})_{0\le j<k}\), containing \(b\). Principalize it by [Bierstone and Milman, Theorem 1.10 and its Jacobian consequence, p. 7](https://arxiv.org/pdf/alg-geom/9508005#page=7). This theorem applies to real analytic manifolds and finite-type analytic ideals on the compact manifold. We obtain a proper surjective analytic map \(\sigma:\widetilde Y\to Y\) by a finite composition of blowings-up with smooth centers. In each of finitely many local coordinate boxes of the compact resolved space the pulled-back ideal is generated by a monomial \(m(u)\), and the local determinant of \(D\sigma\) is a nowhere-zero analytic factor times another monomial. To see simultaneous monomiality, use the normal crossings of the product of the Jacobian and pulled-back ideal and factor in the local convergent power series ring. Shrink boxes as needed, retaining larger boxes for derivative estimates.

The initial data of \(b_t\circ\sigma\) are divisible by \(m\). After division the \(k\) data have no common zero and their Euclidean norm has a positive minimum on the smaller closed box. All higher time derivatives at zero are likewise divisible by \(m\) by the recurrence. Every initial time derivative of \(f_t\circ\sigma\) is divisible by \(m\) as well, by \(f_t=b_t h_t\). Solve the two companion equations on this box with the divided data and pulled-back coefficients. Denote the solutions by \(B(t,u)\) and \(F(t,u)\). Equality of the original signals after multiplying by \(m\), and the identity
\[
                    B(t,u) h_t(\sigma u)=F(t,u),                 \tag{AG2}
\]
hold everywhere for real times by uniqueness and density. The initial data and coefficients of these divided equations are analytic and bounded with all their fixed derivatives on closed smaller boxes.

Both \(B(T+z,u)\) and \(F(T+z,u)\), with \(T\) real and \(|z|\le r\) fixed, have polynomial bounds in \(1+|T|\) on every fixed initial derivative at all real \(u\). Use the companion estimate of GU2 for the real part \(T\) and the fixed-radius matrix exponential estimate for the bounded complex increment. The same argument for the inverse evolution bounds the \(k\)-vector of time derivatives of \(B\) at \(T\) below by a fixed inverse power of \(1+|T|\), uniformly in real \(u\). In this assertion it is crucial that the divided data at time zero had **no common zero**.

Choose \(r>0\) so small that the short-time signal \(h_z(\Phi^T(\sigma u))\) extends holomorphically to a neighborhood of \(|z|\le r\), uniformly over these real arguments, by compactness and analytic flow dependence. Its initial-state derivatives of any fixed order extend to the same disk. This last statement requires no bounds on those derivatives yet: the initial dependence through \(\Phi^T\) is at a fixed real time before the short complex increment. The set of bounded companion matrices and normalized \(k\)-vectors at \(T\) has compact closure. No scalar \(B\) in this normalized family is identically zero, by its initial vector. For each family member choose a radius strictly between \(r/2\) and \(r\) on whose circle it has no zeros. Continuous dependence and compactness give a finite list of such radii and a common positive lower bound on at least one circle for each member. Undoing the normalization gives on the chosen circle
\[
                \min_{|z|=r_i}|B(T+z,u)|\ge c(1+|T|)^{-C}.
\]
The circle may depend on \(T,u\). For that point use the same circle for all derivatives.

Differentiate (AG2) in real \(u\) and extend in \(z\) by analyticity. Induction through any fixed derivative order gives a uniform polynomial bound for the corresponding derivatives of \(h_{T+z}\circ\sigma\) on the selected circle, by dividing by \(B\) there. Cauchy's formula gives the same bound at \(z=0\), since the actual quotient signal and its derivatives were already known to extend holomorphically across any interior zeros.

It remains to descend this estimate through \(\sigma\). In a target chart each first derivative of \(h_T\), pulled back, equals a smooth cofactor combination of first derivatives of \(h_T\circ\sigma\) divided by the analytic unit and the Jacobian monomial. Division by a fixed coordinate monomial costs only a fixed derivative loss on nested boxes when the quotient is smooth. For one factor \(u_j\), apply
\[
        \frac{g(u)}{u_j}
          =\int_0^1 \partial_j g(u_1,\ldots,s u_j,\ldots,u_l)\,ds
\]
when the numerator vanishes on \(u_j=0\). Iterate for higher powers and other coordinates. Here the smooth quotient is precisely the pullback of the true derivative, so the required vanishing at every stage holds by continuity. Use centered boxes at points of the exceptional locus and absorb nonzero coordinates into the unit. Iteration of this procedure on derivatives of any fixed order, starting from the already proved bounds on arbitrarily many derivatives upstairs, gives the stated polynomial estimates downstairs by surjectivity and compactness. This proves AG2. \(\square\)


### Recovering the full flow differential through the finite quotient

Apply AG2 to \(Y=SX\), \(b=a^m\circ\pi\), \(h\circ\pi\) for each \(h\in\mathcal W\), and numerator \((a^m h)\circ\pi\). Analyticity and the two finite equations are provided by Sections 1–2. Thus every fixed state derivative of every selected \(h_t\) is polynomially bounded. To lift these estimates to ordinary differentials it suffices to pass from a finite selected list to arbitrary smooth invariant functions, with bounds on any fixed finite number of derivatives.

Here is a local argument. At \(x\in X\), let \(D_x\) act linearly on the tangent space in normal coordinates. Take a list \(p_1,\ldots,p_s\) of homogeneous generators of the invariant polynomial algebra with independent classes modulo the square of its positive-degree ideal. Such a list exists by finite generation, choosing a homogeneous basis of that quotient and inducting on degree. Use [Schwarz's smooth invariant theorem, as stated in Michor, Chapter 3](https://www.mat.univie.ac.at/~michor/tgbook.pdf#page=13) on this finite orthogonal representation: smooth invariant germs are smooth functions of \(p=(p_1,\ldots,p_s)\), by first using an invariant radial cutoff. For clarity one may select the generators without linear dependencies in their own degrees modulo decomposables since any discarded homogeneous generator is a linear combination of retained ones of its degree and products of smaller degrees.

For each \(i\) choose \(h_i\in\mathcal W\) with the same Taylor polynomial through order \(m=\max\deg p_i\) as \(p_i\). Such jets are prescribed by radial cutoff and disjoint translation to smooth \(D\)-invariant functions followed by density of \(\mathcal W\) and finite dimensionality of the jet target. Write \(h_i=H_i(p)\) as germs by Schwarz. In each homogeneous degree through \(m\), all terms from the nonlinear Taylor part of \(H_i\) are decomposable invariant polynomials, while the derivative \(dH_i(0)\) determines exactly the indecomposable terms. Therefore \(dH(0)=I\) by the chosen jets. By the inverse function theorem every smooth \(D\)-invariant function is locally a smooth function of these \(h_i\). Taking finitely many slightly smaller such neighborhoods gives polynomial derivative bounds on each fixed smooth invariant function transported by the flow, via the ordinary chain rule. No global inverse of a map with singular orbit differential is used.

Choose a finite list \(\psi_j\) of smooth real functions on \(X\) whose differentials span at every point, for example coordinate functions times cutoffs equal to one on smaller charts. For each one form the real-rooted monic polynomial
\[
           P_j(y,z)=\prod_{\sigma\in D}(z-\psi_j(\sigma y)).
\]
Its coefficients are invariant functions, so after \(y=\pi G^t w\) they have polynomial bounds on every fixed state derivative. The value \(\psi_j(\pi G^t w)\) is a continuous root. On a coordinate-line segment of fixed length in an initial-state chart, apply the uniform Lipschitz bound of [Parusiński and Rainer, Theorem 2.1, pp. 2–3 and Corollary 2.3](https://arxiv.org/pdf/1309.2150#page=2). For an explicit way to meet even the hypothesis that the maximum multiplicity equals the full degree \(h=|D|\), pad the coefficient curve outside the line segment by shrinking **all** its roots by a smooth nonnegative cutoff \(\chi\) equal to one on the smaller segment and zero near the outer endpoints. The coefficient of order \(l\) is then multiplied by \(\chi^l\), preserving polynomial \(C^{h-1,1}\) bounds. The polynomial becomes \(z^h\) in the outer part and the chosen continuous root is multiplied by \(\chi\). The theorem now gives a Lipschitz bound polynomial in \(1+|t|\) with fixed chart constants, uniformly through all root collisions. For \(h=1\) take the coefficient itself.

The actual root \(\psi_j(\pi G^t w)\) is smooth, so its differential is bounded by this Lipschitz estimate. The spanning differentials have a uniformly bounded left inverse on the compact manifold. Thus \(d(\pi G^t)\) has polynomial growth, and the two-position argument of Section 1 gives the same for \(dG^t\). Higher derivatives of the flow follow by the time-one variational argument in GU. This completes an independent proof of GU under the stated observation hypotheses.

One consequence of this proof is a general quotient principle: for any analytic flow on a compact analytic state space, the hypotheses of AG2 for a family locally generating the smooth invariant germs of a finite target group suffice for uniform polynomial bounds on the differentials of the corresponding target maps. When those target maps and finitely many fixed time shifts immerse the initial-state manifold via composition with the flow, the full derivative follows too. This avoids any assumption about a preserved measure or about recurrent states in passing from divided data to uniform differential growth.


## 6. Exact quasiperiodicity and recurrence even on singular trajectories

The time-polynomial factors in GD7 can be removed **exactly** for the position signals themselves, including along a geodesic lying wholly in the critical set of the observation tuple. The key is that jets of the lowest nonzero order transform as tensors, and that their complete contraction with the invariant Poisson bivector cancels the differential of the long-time geodesic map.

**Theorem AG3.** Under GD every geodesic orbit closure in \(SX\), and also in \(SM\), is an embedded isotropic torus in the cotangent bundle after metric identification. Its dynamics are conjugate to a translation with dense positive orbit. Every projected position signal of a smooth finite spectral sum in the reached space is exactly a quotient of two trigonometric polynomials with nonzero denominator as a function of time, interpreted by continuous extension at zeros. For any one finite family these quotients are real analytic functions of a common finite list of phases on the whole real phase torus, with a semialgebraic graph in the phase variables. In particular every state is recurrent and two distinct initial states cannot approach one another synchronously as \(t\to+\infty\) or as \(t\to-\infty\). In fact their synchronous distances are bounded away from zero over all real times.

### 6.1. Killing polynomial factors by a symplectic contraction

The calculation must take place on the **full** cotangent bundle, not its unit hypersurface. We use \(G^t\) now for the Hamiltonian flow of the kinetic energy \(\mathscr H(x,p)=g^{ij}(x)p_i p_j/2\) and write \(Z\) for its generator. On real velocities, including arbitrary speeds, the scalar recurrence and polynomial-coefficient conclusions of Section 1 apply by time rescaling and analytic continuation of the coefficients. On an orbit of a fixed state \(w\) every fixed initial-state derivative of \(F\circ\pi G^t\), for \(F\in\mathcal A\), is therefore an exponential polynomial in \(t\) with purely imaginary frequencies.

Fix a finite list \(h_1,\ldots,h_l\) of real functions of \(\mathcal W\). Choose a common denominator \(A=a^m\) with \(m\ge1\), so \(A,Ah_i\in\mathcal A\). Write \(B=A\circ\pi\) on \(T^*X\). For this orbit let \(j\) be the least integer for which the order-\(j\) jet at \(w\) of \(B\circ G^t\) is nonzero for some time \(t\). This integer exists by analyticity already at zero time. All lower derivatives vanish there as functions of time. Thus the same lower derivatives of
\[
                   (Z^jB)\circ G^t=\partial_t^j(B\circ G^t)
\]
vanish identically at \(w\), by smooth differentiation. They vanish as well for \(((Ah_i)\circ\pi)\circ G^t\) by the product rule. By the inverse flow the corresponding functions before composition have every lower derivative zero at \(w_t=G^t w\). For functions with this vanishing, the order-\(j\) derivative at the point, without the Taylor factorial, is an intrinsic symmetric covariant tensor, denoted \(\partial^j\). At \(j=0\) it is just the value of the function. In these expressions
\[
 \partial^j_w (B\circ G^t)=(d_wG^t)^*\partial^j_{w_t} B
\]
and the same applies to the two other functions above, with no terms involving higher derivatives of the flow.

Use the canonical Poisson pairing with sign convention
\[
             \mathbb P(dF,dH)
                =\sum_i(F_{x_i}H_{p_i}-F_{p_i}H_{x_i}).
\]
Its \(j\)-fold tensor product contracts two order-\(j\) tensors. Define
\[
   b(t)=\mathbb P_w^{\otimes j}
        \left(\partial^j_w(B\circ G^t),
              \partial^j_w((Z^j B)\circ G^t)\right).
\]
By the scalar jet equations and time differentiation, \(b\) is an exponential polynomial. By symplectic invariance, it is also the contraction at \(w_t\) of \(\partial^j B\) with \(\partial^j(Z^j B)\). At the target the first tensor has only horizontal coordinate indices because \(B\) is pulled back from the base. Thus only the purely vertical \(j\)-derivative of \(Z^jB\) is needed in the second factor. In canonical coordinates
\[
        Z^j B
          =(\partial_{i_1}\cdots\partial_{i_j} A)
                     (g^{i_1 k_1}p_{k_1})\cdots(g^{i_j k_j}p_{k_j})
               + \text{terms using fewer than }j
                   \text{ position derivatives of }A .
\]
This follows by induction on \(j\) using Hamilton's equations. At the target all the lower base derivatives vanish, independently of momentum at that base point. The purely vertical derivative therefore gives the raised order-\(j\) tensor times \(j!\). We obtain
\[
                 b(t)= j!\,|\nabla^j A(\pi w_t)|_g^2 .            \tag{AG3}
\]
The covariant derivatives agree with the coordinate ones at the required order by the same lower-jet vanishing. For \(j=0\) the formula reads \(A(\pi w_t)^2\). In every case \(b\) is bounded and nonzero at some time by the definition of \(j\). A bounded exponential polynomial with imaginary exponents is trigonometric: if the top positive power of \(t\) had a nonzero trigonometric coefficient, its mean square over intervals of increasing length would contradict boundedness after division by that power.

Replace the first input of the contraction by the corresponding derivative of \(((Ah_i)\circ\pi)\circ G^t\). The new value is \(b_i(t)=h_i(\pi w_t)b(t)\), by the product rule, and once again is a bounded exponential polynomial. Therefore **both** \(b_i\) and \(b\) are trigonometric polynomials. No bound on the order of tangency of this trajectory to the regular subset was used. The order \(j\) refers to state jets, not to the time order of \(A\) on the trajectory.

### 6.2. A continuous quotient on the full phase torus

Take a rational basis of the frequencies divided by a common positive integer to write the joint functions as \(b(t)=B_0(e^{it\omega}),\ b_i(t)=B_i(e^{it\omega})\) with fixed Laurent polynomials and rationally independent entries of \(\omega\). The phases fill their torus \(T\) densely. Use the point torus in case there are only constant functions. Consider the compact closure of the pairs \((e^{it\omega},G^t w)\). At a point \((z,v)\) of this closure one has
\[
        B_0(ze^{iu\omega})h_i(\pi G^u v)
                         =B_i(ze^{iu\omega})\qquad(u\in\mathbb R).
\]
The denominator on this line is never identically zero, by phase density and \(B_0\not\equiv0\). Hence the continuous time signal is uniquely determined even at its zeros. In particular the value at zero depends only on \(z\). It descends to a continuous function \(H_i\) on \(T\) by compactness. Its graph is semialgebraic, since it is the closure of the rational graph on \(B_0\ne0\).

For analyticity, at a fixed phase select a small circle in the complex \(u\)-plane enclosing zero on which the denominator never vanishes. This is possible because it is entire and nontrivial. Take the radius within the common holomorphic time disk of the analytic functions \(h_i\) on real trajectories of the given speed. The denominator stays nonzero on that circle for all nearby phases, even in a complex neighborhood in the complexified phase torus. For real nearby phases the ratio restricted to the circle is the analytic continuation of the associated genuine trajectory signal by the time identity. Thus
\[
       H_i(z)=\frac{1}{2\pi i}\int_{|u|=r}
            \frac{B_i(ze^{iu\omega})}{B_0(ze^{iu\omega})}\,\frac{du}{u}
\]
on that real neighborhood. The integral gives a holomorphic extension in the phase parameter. This proves analyticity at every phase and the exact identity \(h_i(\pi G^t w)=H_i(e^{it\omega})\) for **all** real \(t\). In particular the \(O(1/|t|)\) term of GD7 can be set to zero.


### 6.3. From observed phase translations to actual state tori

Take the fixed finite separating list of \(\mathcal W\) from GD4. If two states \(v,v'\in SX\) have identical position signals for this list for all real times, their positions at every time are in a common \(D\)-orbit. Some single group element identifies their full states: choose distinct times tending to zero for which the position-matching element is fixed by finiteness of \(D\). Equality at zero and equality of velocity by difference quotients follow. Conversely the action of \(D\) commutes with the flow and preserves the functions. Thus the map from the state quotient \(SX/D\) to the space of continuous signals with the compact-open topology is injective, and is a homeomorphism onto its image by compactness.

At the fixed initial state of (AG3) put \(H=(H_i)\). The torus \(T\) maps continuously onto the closure of the quotient orbit by
\[
                        z\longmapsto (H(ze^{iu\omega}))_{u\in\mathbb R}.
\]
Equality of the images of \(z,z'\) is equivalent by density to \(z'/z\) belonging to the closed subgroup \(N=\{n:H(\cdot n)=H(\cdot)\}\). Thus the quotient orbit closure is a minimal translation on the torus \(T/N\). To see the torus assertion explicitly, the integral frequency indices of nonzero Fourier coefficients of the components of \(H\) generate a subgroup of the character lattice. Its annihilator is \(N\) by density of characters. Choosing a basis of this subgroup gives an onto torus homomorphism with kernel \(N\), a submersion admitting analytic local sections. Thus the signals are analytic functions also on \(T/N\).

Write \(K_w\) for the actual orbit closure on \(SX\). It maps onto the above minimal quotient. Choose any compact minimal invariant subset \(K_*\subseteq K_w\), which exists by compactness and nested intersections. It projects onto the entire quotient by minimality there. Therefore \(w\in d K_*\) for some \(d\in D\), and minimality of \(d K_*\) gives \(K_w=d K_*\). The action of a given group element fixing any one state of \(K_w\) fixes all of \(K_w\), by commutation and density of that orbit. Consequently the stabilizer of a state is one fixed subgroup \(D_*\) on \(K_w\). Every translate \(d K_w\) either agrees with \(K_w\) or is disjoint by minimality. Thus \(K_w\to T/N\) is the quotient by the finite group of setwise symmetries of \(K_w\) inside \(D\), modulo its pointwise stabilizer. This group acts freely. The map is a finite covering since a sufficiently small neighborhood of each state is disjoint from its nonidentity translates. The space \(K_w\) is connected as the closure of a continuous orbit. A connected finite cover of a torus is a torus, here with the lifted translation flow by uniqueness of path lifting. In particular every state is recurrent, even if its entire projected geodesic lies in the rank-deficient locus.

For the embedding assertion it is important that the ambient observations may be singular. At \(v\in K_w\), choose two short positive times \(s,s+\epsilon\) with \(\epsilon\) below the injectivity radius, at which the position stabilizers are \(D_*\), as in GD §4. On the common fixed submanifold of this subgroup near each such target, finitely many functions of \(\mathcal W\) have independent differentials giving a coordinate system, by the cutoff jet and approximation argument of GD. We can include them without changing the phase torus already constructed. Indeed choose a common power of \(a\) clearing the prescribed finite list and these additional functions. Section 6.2 realizes the enlarged set on a new phase torus. Forming the quotient by its signal kernel again gives the same quotient orbit closure because the original list separates quotient states. The resulting topological isomorphism between the two quotient tori is a group isomorphism after fixing their initial phases: it agrees on their dense one-parameter subgroups and extends the addition law by continuity. A continuous homomorphism of tori is analytic, by lifting to the real universal covers to obtain an additive linear map preserving the lattices. Hence **every** \(h\in\mathcal W\) gives analytic position signals on the original actual orbit torus.

On \(K_w\) the two nearby position maps at \(s,s+\epsilon\) take values in those fixed submanifolds near the chosen targets, since \(D_*\) fixes every state in the closure. The coordinate functions just selected are analytic, and the inverse function theorem on those submanifolds gives analyticity of the two position maps on the parameter torus. Applying the analytic short inverse exponential map and flowing back by time \(s\) proves analyticity of \(K_w\hookrightarrow SX\) locally. Its rank is constant: any rank-drop set is closed, translation invariant by the flow-conjugacy identity, and hence empty or all by minimality. A maximal rank smaller than the domain dimension would contradict injectivity by the constant rank theorem in its maximal-rank open set. Thus it is an analytic embedding.

The pulled-back symplectic form is translation invariant under a dense subgroup, hence constant in angular coordinates, and is exact. Integrating over coordinate two-tori forces all entries zero, proving isotropy. The conclusions descend from \(SX\) to \(SM\). Indeed the finite Riemannian cover in AQ is a quotient by a subgroup of \(D\), and the action of that subgroup on \(SX\) is free. The translates of \(K_w\) are either disjoint or equal. The setwise stabilizer acts on its torus as translations, since each element commutes with the dense one-parameter subgroup. Quotienting by these finitely many translations gives an embedded torus downstairs. Alternatively the lifted cover can be chosen normal as in AQ.

Finally for any two states the orbit of the pair is a translation in the product of their individual tori. Its closure is a translate of a compact subgroup, so the pair trajectory is minimal on its own closure. If their synchronous distance had infimum zero, the closure would meet the invariant diagonal. Minimality would put the original pair on the diagonal. This proves the stronger distance assertion, including limits along arbitrary subsequences. \(\square\)


## 7. Exact polynomial time dependence of all observed variations

**Theorem AG4.** Fix \(w\in SX\). For each \(h\in\mathcal W\) and each order \(l\ge0\), its initial-state \(l\)-jet along the entire trajectory through \(w\) is of the form
\[
     \partial_w^l(h\circ\pi G^t)=
                         \sum_{k=0}^{B_l} t^k H_{k,l}(e^{it\omega}).       \tag{AG4}
\]
Here the jet uses any fixed local coordinates, the frequency vector and finite-dimensional torus may be chosen commonly for each finite list of functions and orders, and every coefficient is analytic on that torus. The coefficients in this formula may be taken semialgebraic as functions of the real phase variables. In particular these are exact formulas at singular trajectories, with no inverse time remainders. The first jets may be taken on the full cotangent space as well as on the unit bundle.

**Tensor division using the contraction.** Use the full cotangent argument of Section 6 with a common \(A\), and the same least exponent \(j\). At the initial state write \(P(t)\) for the degree-\(j\) Taylor polynomial of \(A\circ\pi G^t\). The contraction (AG3) gives a linear functional on homogeneous degree-\(j\) polynomials, with exponential-polynomial coefficients in \(t\), whose value on \(P(t)\) is \(b(t)\), after accounting for \(j!\). The functional's entries are the fixed Poisson contractions with the corresponding order-\(j\) tensor of the time derivative.

Work initially with exponential polynomials as elements of a ring of functions of \(t\), and allow denominators which are powers of \(b(t)\). Over that ring, multiplication by \(P(t)\) from polynomials of degree \(l\) to degree \(j+l\) has a left inverse. Here is an elementary algebraic verification. In the homogeneous coefficient bases use all rows indexed by the monomials \(\alpha+\beta\), with \(\alpha\) any one fixed monomial of degree \(j\) and \(\beta\) running over the degree-\(l\) monomials. Write \(M_\alpha(P)\) for the corresponding square minor, of size \(N_l\). Order the degree-\(j\) monomials lexicographically from largest to smallest. The determinant has the form
\[
     M_\alpha(P)=P_\alpha^{N_l}
          +\sum_{\gamma>\alpha} P_\gamma\, Q_{\alpha\gamma}(P).
\]
Indeed after all higher coefficients are set to zero the square submatrix is triangular with diagonal \(P_\alpha\). In the polynomial ring on the formal coefficients modulo the ideal of these minors, the largest coefficient is nilpotent. Inductively every coefficient is nilpotent, since the ideal generated by the finitely many earlier nilpotents is nilpotent. Hence some fixed power of the entire coefficient ideal is contained in the minors ideal. Substitution at \(P(t)\) shows that \(b(t)^N\) is a polynomial combination of these minors with exponential-polynomial coefficients, for some \(N\), because \(b(t)\) is a linear combination of the coefficients of \(P(t)\). Summing the corresponding adjugate inverses **before** division yields a matrix with exponential-polynomial entries which, when multiplied by the multiplication matrix, gives \(b(t)^N I\). This also covers \(j=0\).

The Taylor product identity (GD5) and induction on \(l\) now give every component as an exponential polynomial divided by a power of the **trigonometric** function \(b(t)\), since all other differentiated inputs in that identity are finite-frequency signals and their jets. This reasoning is a polynomial identity after clearing denominators. It makes no assumption of a pointwise division at a zero of \(b\).

**Removing the real singularities of the coefficient functions.** With a common rational frequency basis as in Section 6 each component has an identity
\[
         B(e^{it\omega}) J(t)=\sum_{r=0}^N t^r P_r(e^{it\omega}),
                                                                    \tag{AG5}
\]
where \(P_r,B\) are Laurent polynomials and \(B\not\equiv0\). At a fixed phase \(z\) choose a circle about zero in the complex time variable \(u\) such that \(B(ze^{iu\omega})\ne0\) everywhere on the circle. Keep the disk within the uniform short-time holomorphic neighborhood. On a complex neighborhood of that phase define analytic functions
\[
    C_{k}(z')=\frac{1}{2\pi i}\int
       \frac{\sum_{r=k}^N \binom rk u^{r-k} P_r(z'e^{iu\omega})}
            {B(z'e^{iu\omega})}\,\frac{du}{u} .
\]
The integral is positively oriented around the chosen circle. At every return time \(T\) into this phase neighborhood, \(J(T+u)\) extends holomorphically to the whole disk, by applying the short-time analytic flow to the real state \(G^T w\) and differentiating in its initial parameters. Identity (AG5) therefore gives
\[
                   J(T)=\sum_{k=0}^N T^k C_k(e^{iT\omega}).
\]
At each nearby real phase with \(B\ne0\), take a sequence \(T_i\to+\infty\) tending to this phase. Comparing with (AG5) after dividing by \(T_i^N\) shows \(C_N=P_N/B\) on that open phase set. Subtract the top term and repeat to get \(C_k=P_k/B\) for every \(k\). The local continuations therefore agree on overlaps by density. Their graphs on the whole real torus are the closures of the rational graphs, hence semialgebraic. The resulting formula extends to all real times by continuity. This proves (AG4). The argument needs no uniform bound on the derivatives of the long-time real flow. Only the short complex time increment needs a uniform disk. \(\square\)

### A Poisson closure consequence

For a smooth formulation see [GC1](lead_calibration.md). Among analytic functions on the full cotangent bundle, take those with a uniform finite bound on the number of trigonometric frequencies on trajectories on each compact energy range. These form a Poisson algebra. Indeed their product and sum have the property directly. For the Poisson bracket, symplectic invariance writes its signal as the contraction of the first initial-state jets of the two signals. These jets are exponential polynomials by the scalar recurrence, with bounded frequency counts depending only on the given order bounds, as in Section 1. The resulting scalar is bounded along the trajectory because the energy shell is compact. It therefore is trigonometric with a uniform finite term bound. The scalar recurrence here is applied on an open connected energy range a little larger than the one of interest. The analytic-germ argument in AC uses analytic coefficients and jets, not their polynomiality in momenta, to obtain analytic recurrence coefficients. This proves the analytic Poisson assertion. It gives a larger source of possible observables to which the immersive estimate of Section 4 can be applied if their differentials span. It does not require adding these functions to the initial observations.


## 8. The full linearized flow on each singular orbit

A stronger conclusion than an upper polynomial bound is available even without an immersive tuple. At every fixed unit state the entire growth of the differential of the kinetic flow is described by one nilpotent symplectic generator. The statement uses the full \(2d\)-dimensional tangent space of \(T^*X\) along the orbit. The restriction to tangent vectors of the unit bundle inherits the same estimates.

**Theorem AG5.** For each fixed \(w\in SX\) there is a real nilpotent endomorphism \(N_w\) in the symplectic Lie algebra on \(T_w(T^*X)\), and constants \(0<c_w\le C_w<\infty\), such that for all real \(t\) and all tangent vectors \(v\),
\[
            c_w\|\exp(tN_w)v\|\le\|d_wG^t v\|
                           \le C_w\|\exp(tN_w)v\|.               \tag{AG6}
\]
In particular every nonzero Jacobi datum has two-sided growth comparable to \((1+|t|)^j\) for an integer \(0\le j\le 2d-1\). The same exponent works at both ends of time. Comparability here concerns the norm of the pair consisting of the Jacobi field and its covariant derivative. A field alone may have zeros. If the space of data with bounded differential orbit contains a Lagrangian subspace, then \(N_w^2=0\) and all data at \(w\) grow at most linearly. This holds in particular on the calibrated graphs of [GC](lead_calibration.md). No uniformity of the constants in \(w\) is claimed.

### 8.1. An exact matrix polynomial over the phase torus

Use the analytic positive definite metric \(g'\) on a neighborhood of the unit bundle in \(T^*X\) pulled back from the product metric on \(X\times X\) by
\[
                           v\mapsto(\pi v,\pi G^\epsilon v),
\]
where \(\epsilon\) is a fixed small positive time. The inverse short exponential map guarantees positivity. Fix a basis of the initial tangent space and put
\[
       M(t)=(d_wG^t)^*g'_{G^tw},\qquad \Omega=\Omega_w .
\]
Here and below a pullback of a bilinear form means congruence. The matrix \(\Omega\) is the canonical symplectic form in that fixed basis.

We first obtain
\[
              M(t)=P(z_t,t),\qquad z_t=e^{it\omega}\in T,
                   \quad P(z,r)=\sum_{k=0}^m P_k(z)r^k,          \tag{AG7}
\]
on a compact torus \(T\) with dense phase translation and continuous real analytic matrix coefficients. The phases also determine the target state continuously and analytically through a map \(z\mapsto w(z)\) into \(SX\). To construct \(T\), take the joint closure of the phase lists of the finite calculations below and of the actual torus orbit of AG3. A finite product of circle phase coordinates has connected torus closure under a continuous real one-parameter subgroup, so all of these coordinates are characters of a single such torus. Include the required time shifts as the same phases multiplied by their fixed initial factors.

For the position derivative part of \(M\) use the maximal jet-rank family of GD3 for this fixed trajectory. Let \(h_i\) be its members and \(\Delta\) its Gram determinant for the first and covariant second jets. On the open set of orbit times where \(\Delta>0\), the invariant pair \((0,g_y)\) at \(y=\pi G^t w\) is in the span. Inverting the Gram expresses it as a linear combination of the jets with coefficients \(c_i(y)/\Delta(y)\). Explicitly \(c\) is the adjugate of the Gram applied to the column of pairings with \((0,g_y)\). These \(c_i\) and \(\Delta\) are analytic functions on \(X\), and their signals along this orbit are analytic functions of its actual phase by AG3. With coefficients frozen at the target, the Hessian chain rule gives
\[
      \Delta(\pi G^t w)\,(d_w(\pi G^t))^*g
                     =\sum_i c_i(\pi G^t w)\,\partial_w^2 (h_i)_t .
                                                                    \tag{AG8}
\]
The derivative on the right is in fixed initial coordinates. The identity extends to all real times by continuity from the dense positive-determinant times, since \(\Delta\) is nonzero analytic on the trajectory. The analogous formula holds for the second position at \(t+\epsilon\). By AG4 the right side is a polynomial in \(t\) with analytic phase coefficients. Multiplying the two denominators together gives an identity of type (AG5) for \(M\), now with analytic coefficients on the torus instead of Laurent polynomials. The denominator is not identically zero. The contour argument following (AG5) works unchanged. Indeed the coefficient functions have common small holomorphic time shifts by compactness of their real analytic phase torus, and the actual pullback metric along the real trajectory has a common short complex time increment by the variational equation at a real initial state after the long flow. This proves (AG7). One may keep just real symmetric coefficients since their imaginary and skew parts vanish along the dense orbit in the polynomial identity sense described next.

### 8.2. Simultaneous congruence under time-polynomial translation

A useful identity principle is that if \(Q(z,r)\) is polynomial in \(r\) with continuous coefficients on \(T\), and \(Q(z_t,t)=0\) for all \(t\), it vanishes identically. Divide by the top power and take \(t\to+\infty\) along returns to each \(z\) to eliminate the top coefficient, then descend. The same reasoning applies to an equality with a continuous function of \(z\) alone. Since symplectic volume is preserved, \(\det M(t)\) is the ratio of the squared metric densities relative to symplectic volume at the target and initial state, times \(\det M(0)\). This is positive and depends continuously only on \(w(z_t)\). Thus \(\det P(z,r)\) is independent of \(r\), bounded above and bounded away from zero. The matrix \(P(z,r)\) is positive definite throughout \(T\times\mathbb R\) by connectedness, symmetry and invertibility. Its inverse is again polynomial in \(r\) with continuous phase coefficients.

For any finite collection of real shifts \(s\), form the endomorphisms
\[
          P(z,r)^{-1}P(zz_s,r+s), \qquad P(z,r)^{-1}\Omega .
\]
At \(z=z_t,\ r=t\), simultaneous conjugation by \(d_wG^t\) takes these to the corresponding target endomorphisms on \(T_{w(z_t)}(T^*X)\), namely
\[
                (g')^{-1}(G^s)^*g',\qquad (g')^{-1}\Omega_{\rm can}
\]
evaluated there. This follows from the cocycle identity and symplectic invariance. Every trace of a word in these endomorphisms is consequently a continuous function of \(z_t\) alone. By the identity principle the same trace equality holds for arbitrary \((z,r)\).

In particular set \(z=1\). For each real \(r\), this tuple has the same word traces as at \(r=0\). Use orthonormal bases for the inner products \(P(1,r)\) and \(P(1,0)\) respectively. In each basis the first family is symmetric and the final member is skew. Appending their transposes adds only repetitions and sign changes, so the same traces include all words with transposes. By the [real simultaneous orthogonal similarity criterion, Geerts §5.1, p. 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol155-icdt2020/LIPIcs.ICDT.2020.12/LIPIcs.ICDT.2020.12.pdf#page=5), there exists a real isometry \(Y_r\) from the \(P(1,r)\) inner product to the \(P(1,0)\) inner product conjugating these endomorphisms. In the fixed initial basis this says
\[
        Y_r^*\Omega=\Omega,\qquad
                Y_r^*M(s)=P(z_s,r+s) .
\]
This holds simultaneously for all real \(s\). Indeed for the fixed \(r\), the isometries between the two inner products form a compact set, and the constraints are closed and finitely consistent. Applying the identity principle to the second equality in the variable \(s\) now gives
\[
                      Y_r^*P(z,u)=P(z,u+r)
                                \qquad(z\in T,\ u\in\mathbb R).    \tag{AG9}
\]


### 8.3. The translating generator

The pairs \((r,Y)\) of translation parameters and symplectic matrices satisfying (AG9) form a closed subgroup of \(\mathbb R\times{\rm Sp}(2d,\mathbb R)\). Its projection onto \(\mathbb R\) is surjective. One can extract an infinitesimal lift directly. If no Lie algebra element had nonzero projection, the projection would be locally constant by the closed subgroup theorem and local exponential coordinates. A second-countable Lie group has only countably many components, so surjectivity would fail. Hence there is a symplectic Lie algebra element \(A\) with
\[
               A^\top P(z,u)+P(z,u)A=\partial_u P(z,u).
\]
Take the real additive Jordan decomposition \(A=A_s+N\) into commuting semisimple and nilpotent parts. For completeness, on a complex generalized eigenspace of \(A\) with eigenvalue \(\lambda\), \(A_s\) acts by \(\lambda\). The symplectic Lie algebra identity makes two generalized eigenspaces orthogonal for the complex bilinear symplectic form unless their eigenvalues add to zero. This follows by moving a high power of \(A-\lambda I\) to the opposite argument, where \(-A-\lambda I\) is invertible in the nonopposite case. Thus \(A_s\) and \(N\) separately belong to the symplectic Lie algebra and preserve the real structure by conjugation.

On symmetric bilinear forms let \(\mathcal L_A(B)=A^\top B+BA\). Its semisimple and nilpotent parts are \(\mathcal L_{A_s}\) and \(\mathcal L_N\), since the first is diagonalizable in eigenvector coordinates and the second is nilpotent by the binomial formula. The relation above implies \(\mathcal L_A^{m+1}P(z,u)=0\), since the polynomial degree is at most \(m\). Such tensors belong to the generalized zero eigenspace and are therefore killed by \(\mathcal L_{A_s}\). Consequently
\[
           P(z,r)=\exp(rN)^\top P(z,0)\exp(rN).
\]
The positive-definite matrices \(P(z,0)\) have uniform upper and lower eigenvalue bounds on the fixed torus. Substitution at \(z=z_t,\ r=t\) proves (AG6). For nonzero \(v\) the norm of the polynomial vector \(\exp(tN)v\) is comparable to \((1+|t|)^j\) with \(j\) the greatest index satisfying \(N^j v\ne0\). Indeed the leading term dominates for large absolute time, and invertibility gives the bounds on compact intervals. This also shows that the bounded data form the vector space \(\ker N\).

If a Lagrangian subspace \(E\) lies in \(\ker N\), the symplectic Lie algebra identity gives \(\operatorname{im}N\subset E^\Omega=E\). Thus \(N^2=0\). On the graph of a smooth extremal closed form in GC, the tangent spaces are Lagrangian, and the derivative of the compact torus action on the graph is uniformly bounded. Hence these spaces are in the bounded-data kernel. In fact on a nonzero normalized calibrated graph the vertical Jacobi estimate GC7 implies that no nonzero vertical vector is bounded. The kernel has dimension precisely \(d\), is equal to the tangent space of the graph, and \(\operatorname{im}N=\ker N\) by rank-nullity. The global geometric distinction here is between the actual metric and an auxiliary invariant metric. Only boundedness of the graph action in the actual smooth norms on a compact set was needed. This completes AG5. \(\square\)

### 8.4. Consequences for singular initial states

The same proof gives a linear differential bound along any fixed trajectory that reaches a regular point of the finite-frequency gradient tuple. In fact there is an open arc of regular positions after such a visit. Taking a pair of sufficiently close regular times, the local inverse derivative has a uniform bound for positions in a slightly smaller pair of neighborhoods. The minimal phase torus returns to these neighborhoods with bounded waiting times by compactness and dense translation. The derivative estimates of AG1 for the observed functions then recover the full differential at these times, and bounded short time shifts give the estimate along the whole trajectory. This forces \(N^2=0\) there.

For a trajectory entirely in the singular locus, one obtains an explicit additional bound from the jet degree. Choose the finite list in (AG8) and a common denominator \(A\) for its functions and determinant as in GD3. Let \(j\) be the least nontrivial derivative order along the trajectory as in (AG3). Let \(m_0\) be the largest time-polynomial degree of the entries of the order-\(j\) state tensor of \(A_t\) at \(w\), written as exponential polynomials. By the observed estimate of AG1, \(m_0\le j\). Then
\[
                \|d_wG^t\|\le C_w(1+|t|)^{j+1-m_0}.             \tag{AG10}
\]
Indeed take a phase where the leading degree-\(m_0\) tensor is nonzero and the target Gram determinant in (AG8) is positive. Such phases form a dense open set in the joint connected torus by analyticity. Use a small fixed positive shift so both conditions remain true there and at the shifted phase. On a smaller open neighborhood these quantities have positive lower bounds. Returns to that neighborhood have bounded waiting times. At those return times and their shifts the leading tensor norm is bounded below by \(c|t|^{m_0}\) for large \(|t|\), and the Gram determinant is bounded below by a positive constant. By AG1 the derivative of the numerator at order \(j+l\) is \(O((1+|t|)^{j+l})\). The same bound holds for the denominator derivatives at this order. The product equation as in GD5 with \(l=1\) gives a bound \(O((1+|t|)^{j+1-m_0})\) on the first derivatives of the selected \(h_i\). At \(l=2\) it gives \(O((1+|t|)^{2(j+1-m_0)})\) on the second derivatives. The two-position identity (AG8) and return-time shift prove (AG10). Thus full leading degree \(m_0=j\) is another sufficient condition for linear growth at that state. This does not assert the equality of these degrees on every unobserved normal direction.


## 9. Exact symplectic reduction on each orbit torus

The norm comparison in AG5 can be strengthened to a linear cocycle identity, including on wholly singular trajectories.

**Theorem AG6.** Under GD, for each \(w\in SX\) there is a compact torus \(T\), a dense one-parameter subgroup \(z_t=e^{it\omega}\), an analytic projection \(z\mapsto w(z)\) onto the actual orbit torus of \(w\), and a real analytic family of symplectic isomorphisms
\[
             R(z):T_w(T^*X)\longrightarrow T_{w(z)}(T^*X),
                    \qquad w(1)=w,\quad R(1)=I,
\]
such that for the nilpotent \(N\) of AG5
\[
 \begin{split}
                d_wG^t&=R(z_t)e^{tN},\\
          d_{w(z)}G^s R(z)&=R(zz_s)e^{sN}
                               \qquad(z\in T,\ s,t\in\mathbb R).
 \end{split}                                                       \tag{AG11}
\]
The phase torus here may have higher dimension than the actual orbit torus. The phase representation first includes the finitely many frequencies of selected jets and then permits a connected finite cover. It asserts no common trivialization on a neighborhood of a singular torus.

### 9.1. Extracting homogeneous tensors at a fixed stabilizer

Let \(R_t=d_wG^t e^{-tN}\), so \(R_t\) and its inverse are uniformly bounded at the given initial state by AG5. The maps are symplectic. By AG3 the set of states \(K_w\) in the orbit closure is an analytic torus, and their common stabilizer is \(D_*\). For each state \(v_0\in K_w\) choose two short positive times \(s_1,s_2\) as in Section 6.3 such that the points \(y_i(v)=\pi G^{s_i}v\) have stabilizer exactly \(D_*\) for \(v\) in an open neighborhood of \(v_0\) **inside \(K_w\)**, and the two-position map has invertible differential on the full cotangent space. Use small connected neighborhoods of \(y_i(v_0)\) in the fixed submanifold of \(D_*\), with no other stabilizer elements. Parallel transport along the unique short segments from \(y_i(v_0)\) gives analytic orthonormal frames identifying the \(D_*\)-actions, by isometry equivariance.

In one such tangent frame take a finite family of homogeneous \(D_*\)-invariant polynomials \(p\) of positive degrees separating the \(D_*\)-orbits of vectors. These may include the Euclidean squared norm. For an elementary choice, take all coefficients in \(\xi\) and \(Z\) of
\[
                     \prod_{\delta\in D_*}
                           (Z-\langle \xi,\delta v\rangle).
\]
The coefficients of each \(Z\)-power are homogeneous in \(v\), and the polynomial determines the orbit by unique factorization of its monic linear factors. For each degree \(k\) occurring, realize the invariant Taylor jet with zero terms below \(k\) and homogeneous term \(p\) at \(y=y_i(v)\) by a linear combination of a **fixed finite list** of \(h\)'s from \(\mathcal W\). Indeed at \(y_i(v_0)\) choose a basis of the invariant jets through order \(k\) by invariant cutoff polynomials, density and finite dimensionality as in Section 1. In the chosen frames and analytic normal coordinates, the matrix of this basis remains invertible after shrinking the neighborhood. Its entries are analytic in the target point, and the space of invariant jets in these coordinates is constant by the fixed group representation. Inverting the finite matrix gives analytic coefficients \(c_{p,h}(v)\). A finite number of such neighborhoods covers \(K_w\).

Put
\[
               B_i(v)=d_v(\pi G^{s_i}) .
\]
At each time \(t\) with \(G^t w\) in the selected neighborhood, the polynomial
\(p(B_i(G^t w)R_t u)\) in the initial tangent vector \(u\) equals
\[
      \frac1{k!}\sum_h c_{p,h}(G^t w)\,
                 \partial_w^k h_{t+s_i}
                        (e^{-tN}u,\ldots,e^{-tN}u).               \tag{AG12}
\]
Here the derivative uses any fixed initial chart and the coefficients are frozen. All terms involving derivatives of the flow of order higher than one vanish by the lower-jet cancellations at the chosen target. Use AG4 on the full cotangent space and one common phase torus \(T_0\) adjoining the actual orbit as in AG5. The right side of (AG12) is polynomial in \(t\) with analytic coefficients in the phases on the inverse image of this neighborhood. Its left side is bounded coefficientwise, since \(B_i\) and \(R_t\) are bounded. Dividing by the highest positive power of time and taking unbounded returns to **each** phase in the open set kills its leading coefficient. Repeating removes every positive power. Thus these tensor polynomials are analytic functions of the joint phase alone.

### 9.2. Lifting the recovered tensor data

Write \(E=T_w(T^*X)\). For one of the two positions at a fixed state, the map
\[
                A\longmapsto (p\circ A)_p,
                   \qquad A:E\to\mathbb R^d\text{ onto},
\]
has fibers precisely the left \(D_*\)-orbits. Indeed for an equal pair \(A,A'\), every \(u\in E\) satisfies \(A'u=\delta Au\) for some group element. A finite union of proper real subspaces cannot exhaust \(E\), so one such equality holds on all \(E\). The polynomial map also has injective differential. At any vector with trivial stabilizer in the **effective** representation, the invariant polynomials in the selected list have independent differentials spanning the cotangent space. To see this choose \(\xi\) for which all distinct orbit points have different pairings. If the differential of all coefficients along a vector vanishes, differentiate the product as a polynomial in \(Z\) and divide formally by it. At the separate poles, each residue forces the pairing of \(\xi\) with the corresponding variation to vanish. Equal factors due to a common ineffective kernel merely multiply residues by a positive integer. Vary \(\xi\) in this open set to conclude zero variation. Since trivial-stabilizer vectors are dense open for a faithful finite action, and \(A\) is onto, a variation of \(A\) killing all the polynomials must vanish on a dense open set of inputs. This proves the injectivity.

Now take a phase \(z\in T_0\) with target state \(v\) in the chosen neighborhood. Any two cluster values \(R,R'\) of the \(R_t\)'s there are symplectic and satisfy
\[
                   B_1(v)R'=\delta_1 B_1(v)R,\qquad
                   B_2(v)R'=\delta_2 B_2(v)R
\]
with the group elements acting on the two tangent frames respectively. In fact a **single** element acts on both. The covector pairing
\[
     C(\ell_1,\ell_2)
              =\mathbb P_v(B_1(v)^*\ell_1,B_2(v)^*\ell_2)
\]
is nondegenerate. The two pulled-back covector spaces are complementary Lagrangian subspaces by the symplectic flow and invertibility of the two-position differential. The displayed pairing is invariant under \((\delta_1^*,\delta_2^*)\) by symplecticity of \(R'R^{-1}\), and under \((\delta_1^*,\delta_1^*)\) by equivariance of the two projections and cotangent action. Nondegeneracy makes \(\delta_2\) and \(\delta_1\) identical in the second frame. Thus \(R'\) is the cotangent differential of \(\delta_1\) times \(R\) by the invertible two-position differential. The same argument applies to any other symplectic solution of the two tensor lists at the given phase.

Take the closure of all pairs \((z_t,R_t)\) in the bundle over \(T_0\) of maps \(E\to T_{w(z)}(T^*X)\) and include all its translates by \(D_*\) on the output fibers. This compact set projects onto the entire phase torus. Each fiber is exactly one orbit under \(D_*\), by the preceding argument and (AG12). It has constant finite cardinality after discarding any ineffective kernel, since an isometry fixing a point with identity derivative is globally the identity. The projection is a covering map: the finite effective action on this compact set is free, and its quotient maps continuously and bijectively onto the compact Hausdorff torus. Its local branches are analytic by the injective differential of the polynomial tensor map just proved, using the two-position isomorphism and the known analytic phase data. More explicitly one can select a full-rank minor in the variables of \(R\) and apply the analytic implicit function theorem, then use continuity of the local branch.

The connected component through \((1,I)\) is a finite covering torus of \(T_0\), with its analytic structure from the local projection maps. The path \(t\mapsto(z_t,R_t)\) is the unique lift through that point of the initial dense one-parameter subgroup. It is itself a dense one-parameter subgroup of the cover, since a positive power of each character descends. The resulting frame gives the first part of (AG11). For \(z=z_t\) the second identity is the flow cocycle law with the commuting factors \(e^{tN}\) removed. Passing to the closure proves it at every phase. This proves AG6. \(\square\)

In particular the same growth constants work at every base state of this orbit closure by choosing the initial frame there to be \(R(z)\). When an orbit is periodic, a finite cover may still be insufficient to absorb irrational elliptic multipliers into the base orbit phase alone. The enlargement by the observed jet frequencies in this argument allows such rotations.
