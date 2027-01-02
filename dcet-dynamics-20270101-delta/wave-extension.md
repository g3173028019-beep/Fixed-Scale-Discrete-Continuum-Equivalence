# Exact spectra from analytic returns and fixed-point heat coefficients

The four-dimensional argument in [sphere](sphere.md) ends with the scalar fourth-order heat invariant. In higher dimensions the coefficient of \(|\mathrm{Ric}_0|^2\) in that invariant is \(8/(d-2)-2\), negative for \(d>6\). The following argument avoids that sign problem. Analyticity of the return gives exponential spectral accuracy. Smoothness of *all* the equivariant heat defects then forces the entire joint spectrum.

## 1. Statements

Write \(L=-\Delta\). A rotation variable lives in \(T=\mathbb T^m\). An isolated fixed point will be called standard here if its tangent representation consists of independent rotations in the \(m\) coordinate planes, up to inversions and permutation, in dimension \(d=2m\).

**Theorem WE (spectral determination).** Let \(g\) be a real-analytic metric on \(S^{2m}\), \(m\ge1\), invariant under the standard coordinate torus on the ordinary sphere in \(\mathbb R\oplus\mathbb C^m\), up to equivariant diffeomorphism. All unit geodesics have common prime period \(2\pi\). Suppose a finite group of isometries \(\Gamma\) and a number \(q>0\) satisfy
\[
        \exp(-2\pi i\sqrt{L+q^2})=\sigma I
             \quad\text{on }L^2(S^{2m})^\Gamma,\qquad |\sigma|=1.   \tag{WE1}
\]
Then \(q=(d-1)/2\), \(\sigma=-1\), and the full torus spectrum of \(L\) agrees with the unit round spectrum at every energy, including low energies and all multiplicities.

The proof uses [the eventual cluster character theorem EC](sphere2.md). In particular (WE1) is used only to make the full wave return analytic modulo the scalar. The group in (WE1) need not commute with the torus. Real analyticity is required of the metric in an analytic atlas, with no assumption on the regularity of the chosen equivariant diffeomorphism beyond smoothness.

**Theorem WR (roundness).** In addition to WE assume the following geometric and measurement hypotheses.

1. The measured band is complete through a positive energy containing a nonconstant eigenfunction. Its functions are polynomial restrictions in the ordinary sphere coordinates of an equivariant polar identification
\[
                             (x_0,x')=(\cos s,\sin s\,v),
                                  \qquad v\in S^{d-1}.
\]
2. For each nonconstant measured eigenfunction of leading generic meridian Laurent index \(n\) in \(Y=e^{is}\) the eigenvalue is \(n(n+Q)\), where \(Q=2q\). Here the index is the highest exponent of \(Y^{-1}\) at zero.

Then \(g\) is round in this very polar identification. In particular the all-dimensional extension of the arithmetic step in [sphere §4](sphere.md) suffices for global rigidity under these hypotheses. That step supplies (WE1) when \(Q\) is integral and the reached Hilbert space is the finite-group invariant space. The identification of the reached space follows from [AQ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md) in the full-gradient-rank setting on simply connected spheres.

The polynomiality and arithmetic inputs in WR are genuine extra conditions. Neither theorem asserts general spectral rigidity of arbitrary metrics on spheres. We give the spectral part first and return to the elementary geometric endgame in §5.

## 2. Analytic return gives exponential accuracy

We require the following consequence of the analytic Fourier integral operator calculus. On a closed real-analytic Riemannian manifold, for \(q>0\) and \(P=\sqrt{L+q^2}\), if the homogeneous geodesic flow has identity return at \(T_0\), then \(e^{-iT_0P}\) is an analytic pseudodifferential operator of order zero in the classical analytic calculus. In this calculus a zero formal total symbol leaves an operator with real-analytic kernel. In particular, if \(e^{-iT_0P}-\sigma I\) kills the finite-group invariants, its kernel is real analytic.

For precision, the external input is [Deleporte, Proposition 6.1](https://arxiv.org/pdf/2306.15382#page=51), for a self-adjoint analytic degree-one pseudodifferential generator. It gives an analytic Fourier integral operator on the bicharacteristic graph. At identity return the graph is the diagonal, and [Propositions 4.14–4.16](https://arxiv.org/pdf/2306.15382#page=31) give the pseudodifferential description, total symbol and elliptic inversion. The formal analytic convention is important. A general smooth Fourier integral operator with this graph would give only the superpolynomial estimate of [the wave review](review-wave.md).

Here are details checking the square-root input. Put \(A=L+q^2\), which is strictly positive. On the analytic cylinder \(M\times\mathbb R\) the Green kernel of \(A-\partial_s^2\) has the operator formula
\[
                       (2P)^{-1}e^{-|s-s'|P}.
\]
This follows mode by mode by solving the one-dimensional Green equation. Near the diagonal it is an analytic pseudodifferential kernel of order \(-2\). Indeed an analytic elliptic parametrix of that order exists locally by the formal inversion and realization in the cited calculus. The Green kernel minus this two-sided parametrix is analytic jointly in both variables, since applying the sum of the elliptic operators in those variables gives an analytic kernel, and the sum is elliptic. Off the diagonal the same elliptic argument applies directly.

Restriction to \(s=s'=0\) gives an analytic pseudodifferential operator of order \(-1\). In local left-symbol coordinates one integrates the order-\(-2\) amplitude in the extra real momentum \(\tau\) with factor \(1/(2\pi)\). This converges absolutely for each nonzero tangential momentum \(\xi\). More explicitly, the degree \(-2-j\) coefficients on a fixed smaller complex conic neighborhood satisfy bounds \(C^{j+1}j!|(\xi,\tau)|^{-2-j}\). Integration gives homogeneous degree \(-1-j\) coefficients with bounds \(C_1^{j+1}j!|\xi|^{-1-j}\). The same estimates hold for truncated remainders up to truncation index \(c|\xi|\), since \(|(\xi,\tau)|\ge|\xi|\). To see the statement directly for realizations, use the cutoff summation of [Deleporte, Proposition 3.5](https://arxiv.org/pdf/2306.15382#page=13), with the \(j\)-th term switched on at \(|(\xi,\tau)|\) comparable to a large multiple of \(j+1\). The integrated realization and the ordinary cutoff sum of its integrated coefficients agree term by term for \(j+1<c|\xi|\). The tail terms are exponentially small in \(|\xi|\), uniformly on smaller complex **base** neighborhoods. Indeed for \(j+1\ge c|\xi|\) integrate using the larger of \(|\xi|\) and the activation radius as the lower size of the full momentum. The factorial bound then gives a summable geometric tail for sufficiently large activation constant. Its inverse Fourier transform is analytic by exponential convergence. The restriction identity holds distributionally by testing in the tangential variables first, where arbitrary integrations by parts give integrability in \(\xi\). Thus \((2P)^{-1}\) is analytic pseudodifferential, and applying \(2A\) gives precisely the required generator \(P\).

Let \(D=e^{-2\pi iP}-\sigma I\). On the dense open locus of points with trivial stabilizer in the effective finite group, the kernel of \(D\) is analytic near the diagonal. Indeed composing with the invariant projection kills \(D\), while every nonidentity translate of its kernel is analytic there because its arguments are off the diagonal. Isometries of analytic metrics are analytic by geodesic normal coordinates. Every homogeneous coefficient of the formal total symbol of \(D\) therefore vanishes on the free locus and then everywhere by continuity. Equivalently the smooth total symbol has all classical coefficients zero, and these are the same coefficients in the analytic expansion. The analytic realization of the zero formal symbol has analytic kernel, proving the claim. This is the step where one upgrades the smoothing conclusion, without assuming the group acts freely.

The resulting spectral estimate is
\[
                  |e^{-2\pi i\rho}-\sigma|\le C e^{-c\rho}
                     \qquad (\rho\in\operatorname{Spec} P).     \tag{WE2}
\]
For a direct proof, on finitely many smaller analytic coordinate neighborhoods the kernel of \(D\) extends holomorphically a fixed distance in its first variable. Cauchy estimates on \(N\) nested neighborhoods with steps comparable to \(1/N\) give \(\|A^N D\|_{2\to2}\le C(C_1 N)^{2N}\), since \(A\) has analytic coefficients and order two. Test on a normalized eigenvector and take \(N=\lfloor\rho/(2C_1)\rfloor\).

Set \(s_0=(d-1)/2\). By EC the high frequencies of \(P\) lie within \(O(l^{-1})\) of \(l+s_0\), in clusters with exactly the round torus characters. The scalar shift between \(P\) and \(\sqrt L\) is \(O(l^{-1})\) and cannot move modes between these clusters for large \(l\). Equation (WE2) now forces \(\sigma=e^{-2\pi i s_0}=-1\) and improves the width to \(O(e^{-c' l})\).

## 3. All the fixed-point heat defects vanish

Write \(P_0=\sqrt{L_{\rm rd}+s_0^2}\) and
\[
         D(t,\theta)=\operatorname{Tr}(R_\theta e^{-tP^2})
                          -\operatorname{Tr}(R_\theta e^{-tP_0^2}).
\]
For large \(l\) match each individual high mode with a round mode of the same torus weight and frequency \(\rho^0=l+s_0\), allowing repetitions. This is possible by the character equality. The remaining modes on either side are finite in number and need no matching. For each fixed integer \(j\ge0\), the \(j\)-th derivative in \(t\) of a matched difference is bounded on \(0\le t\le1\), uniformly in \(\theta\), by
\[
                      C_j(1+l)^{2j+1} e^{-c'l}.
\]
This follows by differentiating \(e^{-t\rho^2}\) in \(t\), then using the mean-value theorem in \(\rho\). Polynomial counting makes the sum convergent. Consequently \(D\) is smooth in \(t\) down to zero with continuous Taylor coefficients \(D_j(\theta)=\partial_t^j D(0,\theta)/j!\) on the **whole** torus.

Now restrict to \(\theta\) with no angle zero modulo \(2\pi\). The only fixed points are the two poles. For each \(j\) the coefficient has the form
\[
            D_j(\theta)=4^{-m}\prod_{i=1}^m(1+u_i^2)
                         \,\mathcal P_j(u_1,\ldots,u_m),
                    \qquad u_i=\cot(\theta_i/2),                 \tag{WE3}
\]
with \(\mathcal P_j\) an ordinary polynomial. This is [Donnelly's fixed-point expansion](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0224/PPN235181684_0224.pdf#page=177) in the isolated-point case. The scalar shifts in \(P^2,P_0^2\) only take finite linear combinations of lower coefficients.

For clarity the all-orders polynomial structure follows directly by changing variables in the local heat parametrix. In geodesic normal coordinates at a pole the isometry acts by its orthogonal derivative \(R\). Put \(B=(I-R)^{-1}\) and \(x=\sqrt t\,Bv\). Then the two arguments of the heat kernel are \(\sqrt t Bv\) and \(\sqrt t(B-I)v\). The Jacobian gives \(t^{d/2}|\det B|\). The principal Gaussian becomes \(\exp(-|v|^2/4)\). Every higher Taylor coefficient of the squared distance and of the heat and volume amplitudes, after substitution and expansion to any fixed order, is a polynomial in \(v\) and the entries of \(B\). Gaussian integration kills the odd terms. One may perform this expansion first for \(|v|\le t^{-\eta}\) with \(\eta\) sufficiently small for the order used and use Gaussian decay outside. This is done at fixed \(\theta\), with no uniform angular remainder claim. The entries of \(B\) in each rotation plane are \(1/2\) on the diagonal and \(\pm u_i/2\) off the diagonal, and its determinant is the factor in (WE3). Thus no curvature matching between the poles and the round metric is needed in this step.

As the angles vary, \(u\) fills \(\mathbb R^m\). Since \(D_j\) is continuous on a compact torus, the polynomial on the right of (WE3) is bounded on all of \(\mathbb R^m\). It must be constant, and divisibility by \(\prod(1+u_i^2)\) makes that constant zero. Hence
\[
                              D_j(\theta)=0
                     \qquad\text{for every } j,\theta .          \tag{WE4}
\]
Only superpolynomial widths are needed in this step. Flatness of the heat difference at zero alone would not imply its identical vanishing.

## 4. The cosine difference is analytic at zero

For a fixed \(\theta\), form the difference of the cosine wave traces, pairing high terms as before. Each pair, with its common unit weight factor suppressed, contributes
\[
                              \cos(z\rho)-\cos(z\rho^0).
\]
This is bounded on compact subsets of \(|\operatorname{Im}z|<c'/2\) by \(C_z e^{-c'l/2}\) by (WE2) and the derivative of the cosine in its frequency. The paired series, including the finite remaining terms, is therefore a holomorphic function \(W(z,\theta)\) on that strip. Its even derivative of order \(2j\) at zero is \(j!D_j(\theta)\), and its odd derivatives vanish. Hence \(W\) vanishes identically.

On the real line this is precisely the distributional difference of the two wave traces. For example, the mean-value bound \(C|z| e^{-c'l}\) controls the paired series against every Schwartz test function, while the two separate spectral series converge distributionally by polynomial counting. Taking Fourier transforms of the identical distributions matches the discrete symmetric frequency measures including their torus characters. Frequencies are positive, so the positive parts agree separately. At the identity rotation the least positive frequencies are \(q,s_0\) because both Laplacians have constants as their ground states. This gives \(q=s_0\). Subtracting the common square shift proves the full spectral assertion WE.

The use of analytic continuation in the **wave** variable matters. Even exponentially small displacements of frequency \(l\) do not in general give an analytic series in heat time near zero, because heat uses squared frequencies.

## 5. A first eigenspace test needing no prior polar identification

The following strengthens WR. Keep WE and band completeness. Let \(p\) be one torus pole. It suffices that every real measured eigenfunction of eigenvalue \(d\) have trigonometric degree at most one along the unit-speed meridians from \(p\). Under WR this holds because WE gives \(Q=d-1\), and the only nonnegative solution to \(n(n+Q)=d\) is \(n=1\). A real trigonometric polynomial has conjugate extreme coefficients, so its generic Laurent index controls both ends. Continuity extends the degree bound in the initial direction. More generally the same argument works for arbitrary finite Laurent meridian signals with the stated eigenvalue formula, without polynomiality on the ordinary sphere.

By WE the first positive eigenvalue of the full manifold is \(d\) and has multiplicity \(d+1\). The complete nonconstant band contains this eigenspace \(E\). Every unit meridian \(\gamma_v(t)=\exp_p(tv)\) has the **same** position at time \(\pi\). Indeed simultaneous rotation by \(\pi\) in all complex planes reverses it at \(p\) and fixes \(\gamma_v(\pi)\) by periodicity. The fixed set of that involution is the pair of poles, so connectedness of the unit direction sphere makes the endpoint independent of \(v\). Call it \(p'\).

For \(f\in E\) the degree bound now gives
\[
 f(\gamma_v(t))=a_f+c_f\cos t+df_p(v)\sin t,\qquad
 a_f=\frac{f(p)+f(p')}{2},\quad c_f=\frac{f(p)-f(p')}{2}.
\]
Since \(Lf(p)=d c_f=d f(p)\), one has \(a_f=0\). The map \(f\mapsto(c_f,df_p)\) is injective because the exponential map is onto. Equality of dimensions makes it an isomorphism. This also precludes \(p'=p\), without having to analyze the direction transfer at the second pole.

Choose an orthonormal cotangent frame at \(p\), and use the inverse linear map to obtain \(d+1\) eigenfunctions giving the vector \(\Phi\) with
\[
                         \Phi(\gamma_v(t))=(\cos t,\sin t\,v).
\]
Thus \(\Phi\) maps onto the ordinary unit sphere and \(|\Phi|^2=1\) everywhere. No prior nonsingularity of the polar chart is needed. The eigenvalue equation and \(L|\Phi|^2=0\) yield
\[
             \operatorname{tr}_g \Phi^* g_{\rm rd}
                   =\sum_i |d\Phi_i|_g^2=d .
\]
The arithmetic-geometric mean inequality for squared singular values gives \(|\mathrm{Jac}\Phi|\le1\), with equality only when the differential is isometric. The two volumes agree by Weyl's law and WE. The area formula and surjectivity give
\[
  \operatorname{Vol}(S^d,g_{\rm rd})\le\int|\mathrm{Jac}\Phi|\,dV_g
                      \le\operatorname{Vol}(S^d,g)
                      =\operatorname{Vol}(S^d,g_{\rm rd}) .
\]
Continuity forces equality everywhere. This local isometry is global by completeness and simple connectedness of the target. It is equivariant for the tangent action at the pole by the meridian formula, and in the setting of WR it equals the given polar identification.

This closes the final rigidity step in every even dimension **whenever** the measured arithmetic and degree hypotheses are available. Neither the ordinary scalar heat-sign inequality nor a choice of radial volume density in advance is required.

## 6. Arbitrary isolated torus weights

A useful extension of §§2–4 removes the standard-weight restriction in the heat comparison. On two compact manifolds with all components of positive dimension, carrying torus actions with isolated torus fixed points, use positive square-root shifts \(P_i=\sqrt{L_i+q_i^2}\). Suppose their high frequencies can be paired with equal torus weights and exponentially small differences, up to finitely many unmatched low modes. Then their entire equivariant spectra and shifts agree.

Indeed the same \(D_j\) are continuous. At a rotation generating a dense subgroup the isolated fixed-point calculation now gives a sum of rational Laurent functions in the circle variables \(z_i\). Each summand is a polynomial in the entries of \((I-R)^{-1}\) times the reciprocal of \(\det(I-R)\). All denominators factor into powers of \(1-z^w\), for nonzero integral weights \(w\). This identity holds on the open set avoiding these denominators by continuity from dense rotations there. If there are no fixed points the sum is zero.

A reduced rational Laurent function with these denominators which is bounded on the compact real torus off its denominators has no denominator except a Laurent unit. Indeed a primitive character can be made the first coordinate by an integral basis change. Factoring each nonprimitive binomial now gives irreducible divisors \(z_1=\zeta\) for roots of unity \(\zeta\). If a factor survives in a reduced denominator, choose the other coordinates on their unit circles so the numerator and other factors are nonzero there. This is possible by Laurent polynomial uniqueness. Approaching along the first circle contradicts boundedness.

Finally this Laurent polynomial is zero. Put \(z_i=e^{t v_i}\) for a real vector \(v\) with rationally independent components. As \(t\to+\infty\) or \(t\to-\infty\), every block of \((I-R)^{-1}\) is bounded, since in a fixed complex weight basis its entries are \(1/(1-z^{\pm w})\) on the diagonal. Each reciprocal determinant tends to zero. A nonzero Laurent polynomial cannot decay in both directions, by its unique extreme exponents on this line. Thus all the heat defects vanish, and §4 applies unchanged.

## 7. Complex projective spaces

On \(\mathbb{CP}^m\) use the standard effective torus of \(m+1\) coordinate phases modulo their diagonal. Normalize the reference metric \(g_0\) as four times the metric of the Hopf Riemannian submersion from the unit \(S^{2m+1}\). Its geodesics have prime length \(2\pi\). The reference eigenvalues are \(l(l+m)\) for \(l\ge0\). Indeed lift functions to circle-invariant spherical harmonics. A homogeneous harmonic polynomial of degree \(j\) restricts to eigenvalue \(j(j+2m)\) on the unit sphere by separation of variables. Circle invariance gives equal holomorphic and antiholomorphic degrees, hence \(j=2l\). Integration over the constant-length circle fibers identifies the Laplacian on the base by its quadratic form, and the metric scaling divides eigenvalues by four. The first eigenspace consists of the trace-free Hermitian forms at unit representatives, of real dimension \((m+1)^2-1\).

**Theorem WP.** Let \(m\ge2\), and let \(g\) be an analytic metric on \(\mathbb{CP}^m\) invariant under this standard torus, with common prime unit geodesic period \(2\pi\). Assume (WE1) for some finite isometry group, \(q>0\) and scalar \(\sigma\). Then \(q=m/2\), \(\sigma=(-1)^m\), and the entire equivariant spectrum is that of \(g_0\).

If every real first eigenfunction of \(g\) has trigonometric degree at most one along geodesics starting at one specified coordinate point, then \(g\) is isometric to \(g_0\). As in WR, this additional hypothesis follows for a complete nonconstant band from finite Laurent meridian signals of generic index \(n\) satisfying \(\lambda=n(n+2q)\). It is only the meridian signals from that single point that are needed.

### 7.1. Distances to the opposite projective hyperplane

Write \(p_i\) for a coordinate point and \(H_i\) for the opposite coordinate hyperplane. The involution \(\sigma_i\) changing the sign of the \(i\)-th coordinate fixes precisely \(p_i\) and \(H_i\). Its derivative is minus the identity at \(p_i\) and on the normal plane to \(H_i\), by the standard action. A minimizing segment from \(p_i\) to \(H_i\) has length at most \(\pi\) by the common period. It meets \(H_i\) normally. The involution reverses it at both ends, so twice its length is a period. Hence this distance is \(\pi\).

Every unit geodesic from \(p_i\) is reversed there by \(\sigma_i\), so at time \(\pi\) it is again at a fixed point. Connectedness of the initial sphere and the preceding segment put all such endpoints in \(H_i\). All these segments minimize and meet the hyperplane normally. The time-\(\pi\) geodesic map from the unit sphere at \(p_i\) to the unit normal bundle of \(H_i\) is an injective immersion between compact manifolds of equal dimension. The target is connected, so it is a diffeomorphism. The endpoint projection thus has differential kernel of dimension one, precisely the initial common phase variation. This circle fixes \(H_i\) pointwise and acts by scalar complex rotations on the initial tangent space.

### 7.2. The projective equators and their linearized motion

The coordinate projective lines \(\Sigma_{ij}\) are totally geodesic two-spheres, as components of fixed sets of coordinate subtori. Each has the effective rotation of relative phase. Its fixed points are \(p_i,p_j\). Its polar metric from \(p_i\) has form \(ds^2+a(s)^2d\phi^2\), \(0<s<\pi\), with meridians all minimizing until \(p_j\) by §7.1. There is no earlier conjugacy or cut, and every point is reached since intrinsic minimizing arcs have length at most \(\pi\) by periodicity. Each critical latitude gives a geodesic parallel, of length \(2\pi a\), so every interior critical value is one. A constant interval is impossible, since a flat cylindrical strip has a linearly growing Jacobi field on a parallel, contrary to identity of the return differential. Hence there is exactly one critical latitude, the equator. By the standard action the only torus-fixed oriented geodesics are the two orientations of these equators over all pairs. Indeed preservation implies all point orbits along the geodesic have dimension at most one. A geodesic through a coordinate point cannot be preserved since the induced time translations would have to fix a point, leaving the whole geodesic pointwise fixed. Away from the coordinate points, orbit dimension one means exactly two nonzero homogeneous coordinates.

On \(\Sigma_{ij}\), each other coordinate \(k\) gives an oriented normal two-plane bundle. They are mutually orthogonal and parallel along the line because parallel transport intertwines the independent fixing rotations. Along a geodesic in the line the Jacobi equation in each parallel plane frame is a scalar equation on both components, since the curvature endomorphism is symmetric and commutes with the rotations.

The scalar fundamental matrix at time \(2\pi\) tensored with the plane holonomy is the identity. Both must therefore be scalar signs, constant by connectedness of the unit tangent bundle of the line. In contrast with the even sphere they are **negative**. To check the sign use a meridian from \(p_i\) to \(p_j\). Its second half is the reversed first half under \(\sigma_i\). At \(p_i\) this derivative is minus the identity, whereas on the normal \(k\)-plane at \(p_j\) it is the identity, since that plane is tangent to \(H_i\). The two transports thus compose to minus the identity.

The solution of scalar initial data \((0,1)\) has no zero inside \((0,2\pi)\) for this normal equation along that meridian. Before \(\pi\) this follows by minimality, at \(\pi\) it follows from the one-dimensional endpoint kernel of §7.1 which is tangent to the line, and thereafter by the stated reversal and endpoint data. The zero count stays constant as the geodesic varies in the line, since the endpoint data ensure simple zeros there and any other zero would be simple. On the equator the curvature coefficient is constant by rotation symmetry. The sign and zero count force that constant to be \(1/4\). In the transverse direction within the two-sphere the same argument has exactly one interior zero, at \(\pi\), and gives curvature one at the equator. These values agree with the reference metric by the very same argument.

One must still match the normal connection along the equator, since its holonomy alone only specifies the rotation rate modulo integers. In a normal \(k\)-plane let \(\Omega_g\) be the curvature two-form of the oriented orthonormal connection. Every prime geodesic on the axis is embedded. A nonmeridian has angular momentum of constant nonzero sign, and its winding number over one period is constant on each of the two connected subsets of the unit tangent bundle where this sign is prescribed. The equators have winding numbers \(1,-1\), so strict angular monotonicity proves the claim. A meridian is embedded by the polar description and reversal. Each oriented geodesic therefore bounds a left disk.

The integral of \(\Omega_g\) over that disk is an odd multiple of \(\pi\) by the negative holonomy and Stokes' theorem. It depends continuously on the geodesic and is therefore constant. Reversal shows it equals half the integral over \(\Sigma_{ij}\). The latter total integral agrees for \(g\) and \(g_0\), since the normalized plane bundles are identified by positive fiber scaling and two oriented orthonormal connections differ by a global one-form. On the hemisphere of the equator containing \(p_i\) use the smooth normal frame from the \(k\)-th affine coordinate in the chart based at \(i\), normalized for each metric. This chart contains the closed hemisphere since it misses only \(p_j\) on the line. The relative-phase rotation of coordinate \(j\) preserves that frame. Thus its connection coefficient along the equator is constant, and its integral is the hemisphere curvature integral just matched. The two connection coefficients agree exactly.

Consequently the equators in the two metrics admit equivariant tubular identifications under which the two kinetic Hamiltonians have identical two-jets along the tangential unit covectors. To spell this out, identify oriented equators by the relative angle and the normal fibers by the normalized frames just used, together with the oriented normal in the line. The torus acting on the \(k\)-frame uses the relative phase \(k-i\) on both sides. The identification preserves parallel transport along the equator. Extend it locally by the respective normal exponential maps. In parallel Fermi frames the metrics have identical values and zero first derivatives along the central geodesic. Only the second position derivatives of the tangential metric entry enter the Hamiltonian two-jet at a tangential covector. Its quadratic part is \(-\langle R(Y,\dot\gamma)\dot\gamma,Y\rangle\) on a normal displacement \(Y\), by the Jacobi equation for the parallel normal variation. The computed curvature coefficients match every block, so the required jets agree. The parallel frames may be used on short arcs even though a global parallel frame around the loop would have the wrong holonomy.

### 7.3. Exact projective spectra

Section 2 gives (WE2). The comparison of the return symbol along one equator, by [the wave review §2](review-wave.md) with the matching just proved, yields the sign of the reference half-wave \(e^{-2\pi i\sqrt{L_0+m^2/4}}\), namely \((-1)^m\). Hence all high frequencies lie exponentially close to \(l+m/2\), allowing initially for empty clusters.

At a fixed rotation generating a dense subgroup the only solutions in the unit oriented geodesic quotient are the isolated equators of §7.2. Their invariant tangent spaces on the quotient vanish by equivariant exponential coordinates there. Apply [the pointwise stationary phase comparison and Lemma WM](review-wave.md) with \(d=2m\). The time cutoff has the same cardinal interpolation property since the grid spacing is one. The \(2dr+1\) variables in the trace of \(r\) small steps have one-dimensional critical sets, and the \(2dr\) normal variables cancel the full \((2\pi h)^{-dr}\) normalization. The Hessian kernel consists just of time translation along the oriented equator by the same projection argument. The local identifications above match the critical values, linearized propagators, torus action and signatures. Thus the character difference of the entire cluster is \(O_\theta(l^{-1})\) for each such rotation. The global bound \(O(l^{2m})\) suffices in WM. The high cluster characters therefore agree exactly. At \(p_i\) the tangent weights are \(e_j-e_i\) for \(j\ne i\), so §6 applies at the isolated fixed points, and §4 gives the full equivariant spectrum and \(q=m/2\).

### 7.4. Recovering the metric from first modes

Fix the pole \(p=p_0\) in the extra hypothesis and identify \(T_pM\) unitarily with \(\mathbb C^m\) by its rotation planes and the given metric. Take a real first eigenfunction \(f\), so \(Lf=(m+1)f\). Write \(a=f(p)\). Its meridian formula is
\[
 f(\gamma_v(t))=a-(1-\cos t)b(v)+\sin t\,df_p(v),\qquad
                   b(v)=-\operatorname{Hess}_p f(v,v).
\]
The endpoint at \(\pi\) is fixed by the common phase circle fixing \(H_0\), and this circle acts on \(T_pM\) by scalar rotations. Thus \(b\) is phase-invariant and equals \(v^*Bv\) for a Hermitian matrix \(B\). Taking its trace gives \(2\operatorname{tr}B=(m+1)a\).

Let \(c\in\mathbb C^m\) represent \(df_p(v)=\operatorname{Re}(c^*v)\). Put
\[
 M_f=\begin{pmatrix}a&c^*\\c&a I_m-2B\end{pmatrix},
 \qquad Z(t,v)=(\cos(t/2),\sin(t/2)v).
\]
Then \(\operatorname{tr}M_f=0\) and the meridian formula is precisely \(Z^* M_f Z\). The map \(f\mapsto M_f\) is injective since the exponential map is onto, hence onto by the exact first multiplicity. The whole set of these eigenfunctions therefore defines a single smooth map \(\Phi\) to the reference projective space, given on meridians by \([Z(t,v)]\). Indeed all trace-free Hermitian evaluations together determine the rank-one orthogonal projection \(ZZ^*\) uniquely, so the formula is independent of any chosen meridian reaching a point. The map is onto because these representatives cover projective space.

In the Euclidean space of trace-free Hermitian matrices with the Hilbert–Schmidt inner product the embedding
\[
               [Z]\longmapsto \sqrt2\,\big(ZZ^*-I/(m+1)\big),
                               \qquad |Z|=1
\]
is isometric for \(g_0\). Its squared differential on a Hopf-horizontal variation \(V\) is \(4|V|^2\). Its squared radius is \(2m/(m+1)\). The components after composition with \(\Phi\) are first eigenfunctions, so applying \(L\) to the squared radius gives \(\operatorname{tr}_g\Phi^*g_0=2m\). Now use the same volume equality and Jacobian argument as in §5. This proves projective rigidity under the stated meridian condition. In particular the argument covers real dimension four with the standard effective projective two-torus.

The projective theorem takes prime periodicity, the shifted invariant spectrum and the optional first-mode meridian hypothesis as inputs. A torus action or an arbitrary discrete placement alone has not been shown here to entail them.
