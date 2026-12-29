# Independent review of spectral tails and the finite fifth-order threshold

**Verdict.** I found no blocking flaw in [FT](five_tails.md), [PV and PFT](five_tails_psd.md) or their applications to the fixed-spacing line problem. I checked the relation to [PS, PS3 and PS5](lead_spectral.md) and the actual quantifiers of [F5e](review_escape.md). In the positive semidefinite class the stated individual-record infimum is justified when \(b_2\ge U\) or \(b_2<V_0\), where \(U=S_{5/2}(b)\) and \(V_0=H_3(\sqrt b)^2\). This covers every \(b_2\) for \(0<b\le b_c\), with
\[
                    0.132896342633072392 < b_c
                              <0.132896342633072394 .
\]
The estimates leave the individual-record interval \(V_0\le b_2<U\) open. No assertion of attainment at the infimum is warranted by these proofs. The critical-exponent examples concern spectral integrability, and have a much smaller square orbit than a generic smooth comparison.

## 1. Recovering the square orbit

In an exact normalized eigenprobe comparison at \(0<b<1\), the three-letter word with unit delays is \(b^2\mathbb E g^3\). The four-letter word with waits \(1,i,1\) is \(b^2\langle g^2,P^i g^2\rangle\). Reversibility and the eigen-equation justify these identities, with all terms integrable for \(g\in L^{4+\epsilon}\) by Hölder. In particular only positive \(i\) are supplied. On \([-1,1]\), polynomials with no constant term are uniformly dense among continuous functions vanishing at zero. Thus only an atom at zero can differ in the two finite spectral measures of the squares. There is no possible cancellation of occupied negative spectrum against the positive smooth spectrum.

Simple first energy on the smooth side gives squared projection masses \(1\) and \(m^2\) at \(1\) and \(b\), where \(m\) is the common cubic. On the other side \(\langle1,g^2\rangle=1\) and \(\langle g,g^2\rangle=m\) already saturate those masses, including when \(m=0\). This proves the precise projections even if those eigenvalues have multiplicity in the chain. Hence \(F=g^2-1-mg\) has spectral support in \([0,h_\square]\), with finitely many occupied levels above any positive threshold. Cyclicity in the generic simple-spectrum case gives \(h_\square=b_2\). The argument uses no spectral assertion about the rest of the chain.

## 2. FT and the endpoint of integrability

Suppose \(p_*=2s<\infty\), so \(s>2\). I checked the interpolation in (T4) with fixed \(2<q<u<s\), \(1/q=\vartheta/2+(1-\vartheta)/u\). For any occupied \(a>0\), isolate it above \(d<a\) by a polynomial as in FT. The successive differences of the approximants to its spectral projection have norm bounded in \(L^q\) by a constant times \((d^\vartheta/a)^n\). This is summable for small enough \(d\). The argument works at any exponent below \(s\), so one may first prove the projection belongs to \(L^u\) using a slightly larger exponent. After removing finitely many atoms, the remainder then has a bounded \(L^u\) orbit and an \(O(d^n)\) orbit in \(L^2\). For arbitrary fixed \(\rho>\lambda\), a fresh choice of \(d^\vartheta<\rho\) gives (T4). The constants and \(d\) may depend on \(q\). The rate \(\rho\) need not. If the only support is zero, the assertion holds directly since \(PF=0\).

For \(X=1+|g|\) and the resolvent series \(Y\) at \(\eta>\rho\), keeping the \(n=0\) square and discarding later nonnegative squares bounds \(Z=(X^2-Y)_+\) by \(C\eta^{-k}X\) plus an \(L^q\) tail of size \(O_q((\rho/\eta)^k)\). The term from \(1+mg\) is just \(1+mb^n g\) at time \(n\). To check the exponents, take \(k=\lfloor e\log T\rfloor\) with \(0<e\log(1/\eta)<1/3\). The first probability exponent then exceeds \(s\), and the second does too when \(s/(1+e\log(\eta/\rho))<q<s\), with \(q>2\). This proves \(Z\in L^{s+\delta}\) for some \(\delta>0\). The bounded negative part of the quadratic \(F\) gives the admissible error \(R=PZ+\eta\|F_-\|_\infty\). The supersolution uses positivity of the Markov step on functions. Neither a positivity-preserving inverse nor a spectral gap on the full complement is needed.

For the tangent estimate in (T6), the coefficients satisfy
\[
      \alpha+\gamma=1-2/A<1,\qquad
                   s\alpha+(s-2)\gamma=s-1 .
\]
The right side of the coth equation starts below the desired value and ends above it by strict convexity of \(\coth\) on positive arguments. The Hessian bound for \(\Phi\) follows by weighted Cauchy–Schwarz with weights \(\coth w,\coth z\), then concavity of \(\tanh\) with the unused weight at zero. Tangency gives zero intercept precisely by the coth equation. Small changes of \(A\) preserve positive coefficients and the strict sum bound. Smooth change in the intercept costs at most \(O(\epsilon)\cosh w\).

For fixed truncation height, \(W\le T^{2\epsilon}X^{2s-\epsilon}\). If the increasing expectations stayed bounded, Hölder on \(X^{A+\epsilon}V^{-d}\) and \(V^q\) would give an \(X\)-moment of order \((A+\epsilon)q/(q+d)\), approaching \(2s+\epsilon s/(s+d)>2s\) as \(q\uparrow s\). This verifies divergence even at an attained critical moment. The pointwise identity \(2w=A'\Delta\log X-d\Delta\log V\) uses the difference quotient of the truncation of \(\log X\), in \([0,1]\), and is valid at equal \(X\) as well. Reversibility turns the three weighted coshes into the three expectations in (T9). The error is uniformly bounded since
\[
 W/V\le X^{2s-2+\epsilon},\qquad
  (2s-2+\epsilon)\frac{s+\delta}{s+\delta-1}<2s
       \quad\text{when }0<\epsilon<2\delta/(s+\delta).
\]
One must first fix \(\rho,\eta\), then a sufficiently small \(\epsilon\), then let \(T\to\infty\), then \(\epsilon\downarrow0\), and finally let \(\eta\downarrow\lambda\) with intermediate \(\rho\). FT takes these limits in the necessary order.

If the general probability-space formulation uses an abstract Markov operator without an explicit kernel, the pair calculation can equivalently be made on the joint real variables used in the proof. For a finite list of real functions, map each into a bounded interval by an invertible continuous compression such as \(\arctan\). On the resulting compact box define pair expectations on finite sums of product functions by \(\langle a,Pb\rangle\). Uniform approximation of each factor by step functions on common finite rectangular partitions gives a positive functional bounded by the uniform norm, since the induced finite pair weights are nonnegative and sum to one. Product density gives a probability on the pair of boxes. The marginals put no mass on artificial boundary points. Bounded measurable factors follow by marginal \(L^2\) approximation and unbounded nonnegative factors by truncation. In the countable-chain application the pair kernel is already given.

## 3. Positive semidefinite pair laws

Writing \(A_0=1+t^2+z^2\), the first square root in (PV1) is \(\sqrt{A_0^2-4z^2}\). At \(t=0,\ |z|=1\) the infimum is zero even though it is approached only as \(|u|\to\infty\). For \(|1-v^2|<1\), rationalization after subtracting \(2t\) has denominator at most \((1+t)^2\), giving the claimed lower bound by \((1-t)^2(1-v^2)^2\). Adding \(2t\) to \((1-t)^2\cos^2(\pi v/2)\) gives exactly the right side of (PV1). On the remaining region the root is at least \(1+t^2\), sufficient by itself.

The complex exponential of the potential increment has nonnegative mean in real part by operator positivity. Substituting \(lZ\) in (PV1) thus yields the quadratic in \(l\). At \(M>1\), minimizing over \(l\) uses
\[
       (1+t^2)M-(1+t)^2/2
          =M-1/2-t+(M-1/2)t^2 .
\]
Its minimizer is \(t=1/(2M-1)\) and the minimum is \(2M(M-1)/(2M-1)\). This is precisely the coefficient obtained by twice differentiating \(\operatorname{arcosh}\sqrt M\). The isolated zero of that function, if present on a line, joins two convex pieces at their common minimum. For unbounded potentials, clipping each endpoint separately gives dominated convergence there and Fatou at a convex combination. This also proves finiteness at the combination.

For the [PS1](lead_spectral.md) check, reweighting by \(|g(x)g(y)|^p\) is legitimate since \(|g|^p\in L^2\). The normalization is nonzero from \(P|g|\ge b|g|\). Zero endpoints may reduce the first hyperbolic moment, so the inequality \(M(U)\le1/m\) is required. For the second, the numerator reduces to \(\langle|g|^{2p-1},P|g|\rangle\) and the zero endpoints contribute zero when \(p>1\). Inversion of the resulting ratio gives \(S_p(b)=D_p(\sqrt b)^2\) with the positive square root of \(b\).

For PFT the new weight \(\sqrt{W(x)W(y)}\) is integrable by Cauchy–Schwarz, strictly positive almost surely and preserves operator positivity. The two endpoint moments are finite by (T5) and the error bound above. The tangent of \(\Psi\) has zero intercept since \(\cosh^2 u/\sinh(2u)=\frac12\coth u\). Thus \(b=D_1+D_2H_s(\sqrt b)^2\) with \(D_2>0\). The pair-dependent coefficient perturbations cannot be taken outside the expectation in PV. The proof instead first compares hyperbolic cosines pointwise, using the fixed gap \(1-\alpha-\gamma=2/A>0\) to absorb the linear prefactor. Undoing the normalization now gives (T9) with \(D_1,D_2\). This verifies the stronger threshold.

One additional check shows the improvement is strict for every \(s>2\). Take the coefficients of (T7) at \(b\) and let \(u\) be the parameter of (T1) for \(\sqrt b\). Put \(w=su\,\xi,\ z=(s-2)u\,\xi\), where \(\xi\) is the sum of two independent symmetric signs. Then \(\alpha w+\gamma z=(s-1)u\,\xi\). The tangent inequality is strict at \(w=z=0\). Indeed the Hessian test for \(\Phi\) is strict in nonzero directions in the positive interior by strict concavity of \(\tanh\) with the unused weight at zero. The segment from the positive tangency point to \((1,1)\) therefore gives strict inequality at that endpoint. Since \(\Pr(\xi=0)>0\) and \(\mathbb E\cosh(a\xi)=\cosh^2a\), averaging and dividing by \(\cosh^2(su)\) gives
\[
       b<C_1+C_2H_s(\sqrt b)^2,\qquad
                     H_s(\sqrt b)^2>H_s(b).
\]
Moreover \(H_3(\sqrt b)^2>S_3(b)\), directly by the factor \(\cosh^2t\) in the numerator for \(s=3\). The two thresholds use different hypotheses. The first concerns the visible spectral measure of an exact square, the second an a priori upper bound on all unobserved modes.

## 4. Sharpness of the spectral integrability constants

In the signed birth-and-death example, direct substitution gives
\[
  \frac{B(r^k)}{r^k}=b+c\,a^{-k},\qquad
  B(a^k)=H_s(b)a^k+p(1-a^{-1})(1-\rho).
\]
The added constant equals \((1-H_s(b))(1-\rho)/(1-\rho a)\), and the signed subtraction exactly cancels \(c\,a^{-k}\). The stationary \(q\)-moment series of \(g\) converges precisely for \(\rho r^q<1\), so the critical exponent is \(2s\), with divergence at equality.

For \(Du(k)=u(k+1)-u(k)\) the reversible edge mass is \(\pi_k q_k\). Subtracting adjacent rows of \(B\) gives the three coefficients \(p_k,1-p_{k+1}-q_k,q_{k+1}\) in the asserted order. The middle coefficient is \(a^{-k-1}\), and \(\pi_kq_kq_{k+1}=\pi_{k+1}q_{k+1}p_{k+1}\) gives edge symmetry. The positive eigenvector bound on \(T\) is an absolute norm bound by weighted Schur. In the polar decomposition of \(D\), the initial space is \(1^\perp\), since the ray is connected. An edge vector in the kernel of \(D^*\) vanishes at the first edge by the root equation, and then at all edges by induction. Commutation of \(B\) with \((I-B)^{1/2}\) therefore transports the bound through the partial isometry.

On the sign channel \(C\le B\) as forms gives the codimension-one upper estimate. The counting-coordinate off-diagonal magnitude is at most \(p\sqrt\rho\) and the diagonal is nonnegative. The strict inequality \(2p\sqrt\rho<H_s(b)\) follows from \(a^{-1}+\rho a>2\sqrt\rho\) for \(s>2\). Thus no negative level can overtake the visible square after squaring. Start the example with eigenvalue \(\sqrt b\) to attain \(H_s(\sqrt b)^2\) at final eigenvalue \(b\). This proves sharpness even for the complete simple first cutoff in the spectral problem, without giving an exact generic smooth line comparison.

## 5. Stable exclusion, F5e and the order of the quantifiers

For fixed positive spacing, common jump bound and complementary top \(\theta<b\), suppose a family matches every finite list, or can approximate each such list arbitrarily well. Enumerating the scalar words and demanding success on the first \(n\) to tolerance \(1/n\) produces a single sequence of candidates. It suffices to retain the tail of the sequence including the fourth word at waits \(1,2,1\). For the reduced entry \(X_2^{\rm disc}\) one has
\[
            b^4\|g\|_4^4\le \|P(g^2)\|_2^2=X_2^{\rm disc}
\]
by Jensen and \(Pg=bg\). Thus one gets a uniform fourth moment, even when a uniform pointwise bound fails. In the larger finite family of FT2 one uses the separate fourth bounds on every member as in F5c.

The hypotheses that each candidate probe is individually bounded, and that \(\theta<U\), suffice for [PS3](lead_spectral.md) with \(p\) just above \(5/2\). Indeed \(S_p(b)>\theta\) by continuity, and \(p<3\) makes both \(p\) and \(4p/3\) at most four. The spectral inequality therefore gives a common \(L^{5+\epsilon}\) estimate. For indefinite steps use \(D_p\) in place of \(S_p\) under the corresponding stricter bound of FT2. This argument does not assume the desired fifth-power integrability of the family.

In this setting the upper gap to the stationary eigenvalue is uniform. For a larger observed family it is bounded below by \(1-\max(\theta,\max_i b_i)>0\). The median and clipped-coordinate variance argument in [F5b](five_lower.md) gives tight stationary laws after translations. Bins of width less than the spacing and a common finite bin range permit a coordinatewise converging subsequence. On positive limiting masses the uniform moment bound controls each probe value. Removed zero-mass sites receive no transition from a positive-mass site by detailed balance. Row sums pass by the finite range. On finitely supported functions both positive semidefiniteness, when imposed, and the upper gap inequality pass directly. The spectral upper bound on the scalar complementary subspace passes by the quadratic-form inequality subtracting the two normalized projections. The limiting stationary step is contractive, so density extends the tests to \(L^2\).

To pass the words, clip the probes at a fixed height. Only finitely many bin sequences need be retained up to arbitrarily small error by initial tightness and bounded jumps at each fixed observation pattern. At fixed clipping heights one may use further diagonal extraction on all bins. Uniform integrability of the fifth absolute powers then allows removal of the clipping. On any exceptional path the product of at most five factors is bounded by the fifth power of its largest absolute factor above the clipping height when that height exceeds one. Stationarity controls this contribution by the sum of the corresponding single-site tails. Normalization passes the same way, and the limiting eigen-equation follows also from the second moments at waits one and two. Consequently the limit has **exact** positive-gap words through order five. No common \(L^6\) bound on the approximants was used.

In the generic first-band case \(h_\square=b_2\). In the positive semidefinite class with \(b_2<V_0\), PFT now forces the limiting probe into \(L^{6+\epsilon'}\) for some \(\epsilon'>0\). Indeed a finite critical exponent at most six contradicts the strict decrease of \(H_s(\sqrt b)^2\) in \(s\). This gives the [F5](five_lower.md) contradiction. The identical implication with \(h_\square<H_3(b)\) proves FT1–FT2 without operator positivity. The strict inequality at six matters, since an attained critical exponent six would not suffice for the approximation estimate in F5.

The other obstruction to a small complementary top uses just the fourth data. With the prescribed unit, normalization and cubic removed, the positive residual moments of a candidate with spectrum in \([0,\theta]\) satisfy \(R_{i+1}\le\theta R_i\). The same inequalities hold on the smooth data after taking the approximating sequence, since the cubics converge and each test has fixed finite length. The limiting smooth ratios tend to the highest occupied level \(b_2\) by cyclicity and isolation. This proves the lower bound \(b_2\) separately, including at \(b_2=U\).

For the upper bound I checked the use of [F5e](review_escape.md) in PS5. At \(r=\rho^{-1/5}\) and \(x=-\frac12\log\rho\), the zero-hold endpoint gives \(\eta^2=\operatorname{sech}^2x=U\) when \(\cosh(3x/5)/\cosh x=\sqrt b\). Decreasing \(x\) slightly raises the probe ratio strictly above \(\sqrt b\) while keeping \(\eta<\sqrt\theta\). A sufficiently small positive hold preserves both margins. The core parameter and exterior bond can then be made small enough for an absolute norm margin at \(\sqrt\theta\) on both sides of the half-step spectrum off the two designated levels. All unobserved low channels have norm at most \(\sqrt{b_2}\), the Jacobi residual is strictly below \(\sqrt\theta\) and a perturbation of each bond by at most \(\delta\) costs at most \(2\delta\) in norm, independently of the horizon. The cubic rotation changes no eigenvalue. Thus the spectral and probability margins can precede the finite interpolation.

For each finite horizon the first \(M\) Jacobi bonds have a triangular return-moment Jacobian with diagonal \(2d_i\prod_{l<i}d_l^2>0\). No uniform condition number is needed, since the junction distance may depend on \(M\). The far-cell moment factor at power five is constant along the segment interior for a fixed junction. Adding finitely many cells for each Vandermonde coordinate permits an arbitrary fifth matrix while preserving the tuned lower data. Each individual probe is bounded, and no uniform fifth-power integrability follows. The family has one jump bound for every fixed \(\theta>\max(b_2,U)\) below \(b\). It need not obey an arbitrarily small jump bound fixed externally. Thus the upper and lower results concern the same infimum over admissible common bounds. Free interpolation of arbitrary fifth matrices has the stronger lower bound \(U\) regardless of \(b_2\). Using that lower bound for a single specified smooth fifth matrix would be unjustified.

## 6. Exact check of the crossing

Take \(z>0\) with \(\sqrt b=\cosh(3z)/\cosh(5z)\), and abbreviate \(a=\cosh(3z)\), \(c=\cosh(5z)\). Then \(\sqrt U=1/c\). With \(F(h)=h(1+h)^2/(1+3h)\), (T3) gives \(F(\sqrt{V_0})=b\). The derivative \(F'(h)=(1+h)(1+3h+6h^2)/(1+3h)^2>0\). Hence \(V_0\ge U\) is equivalent to
\[
                      a^2(c+3)-(c+1)^2\ge0 .
\]
I independently expanded this expression in \(y=\cosh z-1\) with exact integer polynomial arithmetic using \(a=4(1+y)^3-3(1+y)\) and \(c=16(1+y)^5-20(1+y)^3+5(1+y)\). Its coefficients in descending powers from degree eleven to zero are
\[
       (256,2560,10816,25024,34240,27712,12276,2244,-99,-55,-3,0).
\]
After removing the zero at the origin there is one sign change. The remaining polynomial is negative at zero and has positive leading coefficient, so there is exactly one positive root. For an independently reproducible bracket I evaluated the original expression with rational arithmetic at
\[
           y_-=\frac{126903091}{906693104},\qquad
           y_+=\frac{235988449}{1686082645}.
\]
The signs are negative and positive respectively. Substituting both endpoints into \(a^2/c^2\) and comparing with the two decimal rationals in the verdict gives the stated bracket for \(b_c\). The map \(z\mapsto a/c\) is strictly decreasing by its logarithmic derivative, so the nonnegative side corresponds to \(0<b\le b_c\). Equality of \(V_0\) and \(U\) causes no gap in the cases of (PV4), since \(b_2=U\) is already handled by the fourth moments.
