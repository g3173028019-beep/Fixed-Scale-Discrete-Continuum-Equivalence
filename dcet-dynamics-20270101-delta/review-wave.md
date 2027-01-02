# Equivariant wave review and a shorter proof by logarithmic means

**Finding.** The wave, character and heat implications in [sphere §§5–7](sphere.md) hold given its geometric inputs and (SA10). There is a simpler exact-character argument. Ordinary clean stationary phase at *each fixed generic rotation* suffices, without any control over how the stationary phase constants diverge near exceptional rotations. The required extra ingredient is the nonnegative logarithmic mean of a nonzero integral Laurent polynomial.

## 1. From pointwise decay to eventual equality

**Lemma WM.** Let \(A_l\) be Laurent polynomials in a fixed number \(b\) of variables, with integer coefficients. Suppose
\[
 \|A_l\|_{L^\infty(\mathbb T^b)}\le C(1+l)^m,\qquad
 |A_l(\theta)|=O_\theta(l^{-a})\quad\text{for almost every }\theta,
 \qquad a>0 .
\]
Then \(A_l=0\) for all sufficiently large \(l\).

**Proof.** Use probability Haar measure. A nonzero integral Laurent polynomial satisfies
\[
                   \int_{\mathbb T^b}\log |A|\,d\theta\ge0.     \tag{WM1}
\]
For one variable remove a monomial and factor over \(\mathbb C\). The mean of \(\log|e^{it}-z|\) is \(\log^+|z|\), by the power series for the logarithm inside the disk, inversion outside, and integration of the logarithmic singularity on the boundary. The leading coefficient contributes the logarithm of its modulus. In several variables use this inequality in the last variable with the leading coefficient polynomial in the other variables. That coefficient is nonzero almost everywhere, by induction using the elementary zero count in one variable. Iterate to obtain (WM1). The positive part of the integrand is bounded, so Tonelli on the negative part also proves integrability in this argument.

If infinitely many \(A_l\) were nonzero, work along that subsequence with \(l\ge2\). The functions \(\log|A_l|/\log l\) have a common constant upper bound and pointwise limsup at most \(-a\) almost everywhere. Reverse Fatou gives
\[
 0\le \limsup_l \frac{1}{\log l}\int\log|A_l|\,d\theta
      \le \int\limsup_l\frac{\log|A_l|}{\log l}\,d\theta
      \le -a .
\]
This is impossible. \(\square\)

Apply WM to \(A_l=\chi_l-\chi_l^0\). The coefficients are integral weight multiplicity differences. The bound \(O(l^4)\) is immediate by counting all eigenvectors through a slightly larger frequency, without a multiplicity asymptotic. The pointwise \(O_\theta(l^{-1})\) estimate needed by WM is proved in §3. Thus (SA12) holds, including at the identity. The conclusion concerns each **entire cluster**, without requiring absence of splitting within a cluster.

This supersedes the caution in sphere §6 about pointwise asymptotics if “pointwise” includes the indicated power saving. An unquantified convergence statement alone would not yield the negative logarithmic exponent used here.

## 2. Wave return via a fixed frequency annulus

Here is a derivation of (SA11) using only the local semiclassical construction in the next section. Throughout, principal and subprincipal symbols are for half-densities. I checked the following inputs against the earlier arguments.

* After the correction vanishes, [SP and SPA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_periodic.md) put us on a Besse four-sphere with common prime period \(2\pi\). The relevant external statement is [Radeschi and Wilking, Theorem A, p. 913](https://www.uni-muenster.de/imperia/md/content/theoretische_mathematik/diffgeo/rmwb2017.pdf#page=3). It covers topological spheres of dimension at least four and rules out exceptional shorter geodesics. Thus the homogeneous flow has identity return on every nonzero cotangent vector, with identity differential, and the action on the unit cosphere is free.
* The fixed axes are round by SPA. In the polar identification [SN §6 and ST §7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md) supply the parallel normal frame and the **symmetric** quadratic gauge as well as the sectional curvatures. In their notation the quadratic normal Hamiltonian is \(D|\nu|^2/2+b l\,v\cdot\nu+c l^2|v|^2/2\) with \(D=\csc^2s\). Comparing signs of \(\dot s\) in the Jacobi equation gives \((b/D)'=0\). The polar cometric limit at the pole makes the constant zero. The remaining coefficient is the round one \(c=D\). This checks equality of the full Hamiltonian two-jets on both oriented equators after including the tangential terms. Passing to the square root at a nonzero covector preserves the equality.
* On simply connected \(S^4\), [AQ §§3–4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md) gives the reached space as the range of the average \(\Pi\) of a finite isometry group. With \(P=\sqrt{L+Q^2/4}\) and \(U(t)=e^{-itP}\), (SA10) gives \((U(2\pi)-(-1)^Q)\Pi=0\) exactly. For negative initial Laurent index, the absolute value in (SA10) leaves the same sign.

For a smooth real cutoff \(\beta\) supported in a compact annulus in \((0,\infty)\), equal to one near 1, write
\[
              D_h=(U(2\pi)-(-1)^Q)\,\beta(hP)^r
\]
with a large fixed integer \(r\). This operator has a semiclassical pseudodifferential expansion on a compact momentum annulus. To see this, write the wave term as \(r\) small steps \(U(2\pi/r)\beta(hP)\), each with the local mixed phases of sphere §6.2. For the cutoff one applies [compact-manifold functional calculus, §10.10](https://math.mit.edu/classes/18.157/S2012/semistart.pdf#page=285) to \(h^2 L+h^2 Q^2/4\), using a smooth compact function of squared frequency. The generator \(hP\) can also be replaced on the cutoff by a smooth compact function of this operator agreeing with the square root near the active annulus. The replacement is exact there by the spectral theorem. The coefficient of order \(h\) in the Weyl symbol of the square root vanishes there by squaring, since the half-density Laplacian has zero subprincipal symbol.

For the small steps see [Evans–Zworski, Theorem 10.9 and the half-density transport, pp. 173–178](https://math.mit.edu/classes/18.157/S2012/semiclassicalEvansZworski.pdf#page=173), including the remark covering symbols with corrections of order \(h^2\). The [Camus formulas (10)–(14)](https://arxiv.org/pdf/math/0610308#page=8) cited in sphere give the same local mixed phase and subprincipal transport. The special critical-level trace result of that paper is not needed. Subdividing the fixed interval and taking a finite partition on the active annulus stay within these local constructions. The transport expansion can be taken to arbitrarily high order. Duhamel and the bounded-time unitarity on spectral Sobolev spaces absorb the fixed derivative losses needed for kernel remainders.

Off the diagonal the full-period composition is nonstationary. To recover the symbol near the diagonal use an input plane wave with prescribed momentum in a small chart, with amplitude identically one locally and supported in the chart. At prescribed final position the stationary equations determine one broken trajectory with this initial momentum. The endpoint position is exactly the initial position. The Hessian in the integration variables is invertible, since a vector in its kernel solves the linearized matching equations with zero initial momentum variation and zero terminal position variation. The identity return differential forces the initial position variation to vanish as well, and hence all variations vanish. The Hamiltonian is homogeneous of degree one on the relevant annulus, so the integrated action is zero and the surviving phase is the final plane wave. Stationary phase supplies the full symbol expansion with smooth coefficients, including its parameter derivatives, by this local Fourier inversion. One can use a cutoff annulus slightly larger than the symbol support to avoid chart boundaries.

Since \(D_h\Pi=0\), localization on any small base ball whose distinct group translates are disjoint gives \(D_h=O(h^\infty)\) there after cutting on both sides to that ball. Each nonidentity summand is off diagonal. This kills every coefficient of the local symbol above the free locus. Its density follows since the group is finite effective and an isometry fixing an open set is the identity. Coefficient continuity and the compact-annulus expansion now give \(\|D_h\|=O(h^\infty)\) globally. At a large eigenvalue \(\rho\) of \(P\), taking \(h=\rho^{-1}\) gives
\[
                    |e^{-2\pi i\rho}-(-1)^Q|=O_N(\rho^{-N})
                                      \quad\text{for every }N .
\]
It also proves (SA11) by elliptic regularity, since all double Sobolev powers of the spectral multiplier are bounded.

The sign is determined by this same symbol calculation at an equatorial unit covector. Use the same charts and cutoffs there for the given and round metrics. Each mixed phase at the broken trajectory has the same Hessian for the two metrics because its first derivatives encode the canonical map, whose linearization agrees by the two-jet input. The leading transport factors agree as well. This fixes the stationary phase signature and leading coefficient without a separate Maslov convention. For the unit round sphere \(\sqrt{L_0+9/4}\) has spectrum \(l+3/2\), so the sign is \(-1\) in both cases. All sufficiently large eigenvalues lie in superpolynomially narrow clusters about these same centers, with multiplicities still to be determined.

## 3. Pointwise comparison of full characters

Fix one rotation \(\theta\in\mathbb T^2\) whose integer iterates are dense, a full Haar measure condition. Its fixed set on the compact manifold of oriented unit geodesics is exactly the torus fixed set, by continuity. Moreover the invariant tangent subspace at each such point equals the torus invariant tangent subspace, which is the fixed-manifold tangent space by the exponential map of an invariant auxiliary metric.

There are exactly four fixed geodesics. The torus acts by translations on each preserved oriented orbit and a circle in the kernel fixes it pointwise. In the polar model of [AST](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_spherical.md) any nontrivial circle has either the two poles or one of the coordinate two-spheres as fixed set. On those round spheres only the two oriented equators are preserved by the other rotation. Thus the four fixed geodesics are isolated and the linearized displacement on the geodesic quotient has no kernel at them. In this argument it matters that the geodesics are oriented and their period is prime on the unit cosphere.

Use \(\psi,\beta,h=1/(l+3/2)\) as in (SA13). With the factor \(1/(2\pi)\) the Fourier transform of the time cutoff interpolates 1 at zero and 0 at each other integer by the partition of unity. Its derivative is bounded. Thus, summing over the \(O(h^{-4})\) eigenvectors in the cutoff annulus, the errors in replacing the true frequencies by their cluster centers sum to \(O(h^\infty)\). This proves (SA13), even uniformly in the rotation. No assumption that an individual cluster is nonempty is needed.

For the fixed rotation, write the oscillatory integral for \(I_l\) using the \(r\) short steps of §2, summing the mixed phases and adding the time variable \(t\) to the phase. The critical equations are those of matching positions and momenta including the rotated terminal match, with common energy \(p=|\xi|=1\) from the time derivative. The critical locus is the finite union, in bounded time, of the four unit cotangent orbits at their respective signed return times modulo \(2\pi\). The time derivative of the rotation parameter is not part of the stationary equations.

To check cleanness, a Hessian kernel vector gives linearized matching. In particular all recorded variations come from an initial covector variation and a variation \(\dot t\) of the total time. The linearized time equation imposes \(dp=0\), because the matched energies of all the steps are equal and invariant under the flow. Differentiating the closing equation gives, with a consistent rotation convention,
\[
               (d(R_\theta\Phi^t)-I)\dot z+
                                 \dot t\,X_p(z)=0
                         \quad\text{in }T_z S^*M .
\]
Projection to the geodesic quotient kills the second term and forces the projection of \(\dot z\) to vanish by the preceding fixed-tangent argument. Thus \(\dot z\) is a multiple of \(X_p\), which is fixed by the differential. Hence \(\dot t=0\). This leaves exactly the tangent to the critical circle.

There are \(8r+1\) integration variables, with \(8r\) transverse to each circle. The normal stationary phase factor \((2\pi h)^{4r}\) cancels the normalization of the \(r\) kernels. At this fixed rotation ordinary stationary phase in straightened normal coordinates therefore gives the leading integral with an \(O_\theta(h)\) remainder. The phase values and critical branches for both metrics coincide. The two-jet agreement from §2 also gives equality of the time derivatives in each Hessian by Hamilton–Jacobi, and equality of the leading half-density amplitudes. The coordinate torus and trace identification use the same maps. Thus the two leading integrals coincide, including their signatures, and
\[
                       \chi_l(\theta)-\chi_l^0(\theta)
                                     =O_\theta(l^{-1}) .
\]
Lemma WM finishes the proof of (SA12). This proof needs no estimate of the Hessian inverse as \(\theta\) varies.

## 4. Audit of the stronger uniform estimate

If (SA16) is retained for its own interest, its derivation also works. The following checks describe the uniformity required.

1. On the quotient, near each isolated fixed point the invariant exponential chart identifies displacement with that of a finite orthogonal character representation. Away from the fixed neighborhoods, a finite cover by smaller orbit tubes has smooth equivariant projections onto their central orbits. A nonzero character killing each proper stabilizer exists even for disconnected stabilizers, by the character group of the nontrivial quotient torus. The projection followed by this character is Lipschitz on the smaller closed tube, uniformly over the finite cover. These are exactly the estimates of (SA14). Truncating the distance to the exceptional kernels at one changes only constants. Passing to the unit cosphere first bounds distance to the fixed orbit circles by the quotient bundle charts. Comparison with a nearest point on the corresponding embedded circle then bounds the signed time error modulo the prime period, giving (SA15).
2. For the local oscillatory integral, the mixed phases are nondegenerate in the incoming position versus momentum description. A gradient error \(e\) controls the matching error of every segment, including rotated closure, by \(Ce\) with a fixed number of segments and bounded chart derivatives. The energy equation controls the error in the initial energy by the same order, since all segment energies are within \(O(e)\) of it. Normalization in the compact annulus and (SA15) then control distance to the actual critical data by \(Ce/\delta\). Use enlarged charts at this step, with original supports a fixed positive distance from their boundaries. This gives (SA17) with the distance truncated at one, even if a local support misses the exact stationary point.
3. In straightened coordinates the normal inverse Hessian is \(O(\delta^{-1})\) by dividing (SA17) by the length of an infinitesimal normal displacement. The critical circles and their tubular charts are uniformly regular. The first initial-state coordinate and the time variable separate distinct circles, even if their chosen return times happen to approach one another. Away from tubes of radius \(c_0\delta^2\), each integration by parts therefore costs \(h\) times a fixed inverse power of \(\delta\). Inside, \(H_0^{-1}H-I=O(c_0\delta)\) and its first derivative in the normal variable is \(O(\delta^{-1})\). Multiplication by the normal coordinate in the change of variables makes the derivative error \(O(c_0\delta)\). The convergent square root is self-adjoint for the \(H_0\) pairing because \(H\) is symmetric. This verifies the quadratic reduction also at indefinite signature. After normalization the error in the Gaussian Fourier formula is bounded by
\[
 C h |\det H_0|^{-1/2}\|H_0^{-1}\|
                      \int (1+|\zeta|^2)|\widehat b(\zeta)|\,d\zeta .
\]
Here \(b\) is the transformed compact normal amplitude. A fixed number of its derivatives bounds this Fourier moment, and each costs at most a fixed inverse power of \(\delta\). One also includes the order-\(h\) amplitude correction at the critical point. This proves the claimed \(O(h\delta^{-M})\) with a finite \(M\).

The Laurent-polynomial multiplier of sphere §6.3 therefore works if one chooses the uniform route. It suffices that its zero set contain all exceptional kernels. Lemma WM provides a shorter independent passage to the same exact conclusion.

## 5. Closing by heat coefficients

For large \(l\), (SA12) gives equality of the multiplicities at every torus weight in the full cluster. Group the summands by weight, replacing each true \(L\)-eigenvalue by \(l(l+3)+c\), \(c=(9-Q^2)/4\), with the **same** weight. For every \(N\) the individual replacement error is \(O_N(l^{-N})\) since taking the square of the shifted frequency loses only one power of \(l\). If \(a,b\) are nonnegative, then
\[
                      |e^{-ta}-e^{-tb}|/t\le |a-b| .
\]
Applying this after ignoring finitely many low labels, then summing with polynomial spectral counting, gives the continuous uniform first-order expansion in (SA18). No derivative of a varying character in its rotation parameter is used.

At any fixed rotation with both coordinate angles nonzero the only fixed points are the poles. The local coefficient of order zero is \(1/|\det(I-R_\theta)|\) per pole and the next depends only on its linear action and curvature tensor. This is the isolated-point expansion of [Donnelly, Theorems 4.1 and 5.1](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0224/PPN235181684_0224.pdf#page=175). One can check the required consequence independently using exponential coordinates at each pole. The squared distance to its rotated point starts with \(|v-R_\theta v|^2\), has no cubic term, and has quartic term determined by curvature. This follows from the metric expansion applied to the straight segment, since perturbation of that segment by the geodesic equation starts at cubic order and its first Euclidean energy variation is zero. The volume and leading parametrix factor through quadratic order depend only on curvature. The diagonal order-one heat amplitude uses scalar curvature. Gaussian integration with \(v=\sqrt t\,w\) gives agreement through order \(t\) by [SN §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md), including the flat-normal-connection calculation for the remaining mixed curvature component. No uniformity of that isolated-point expansion as a rotation angle tends to zero is assumed.

Thus \(D_0=0\) on a dense set and \(D_1=2c/\big((2-2\cos\theta_1)(2-2\cos\theta_2)\big)\) there. Continuity of the spectral replacement coefficients forces \(D_0=0\) globally and \(c=0\). In particular \(Q=3\). At the identity the heat traces now differ by \(O(t)\), so their first three ordinary heat coefficients agree. With the full curvature tensor norms of [Arias-Marco and Schueth, p. 1](https://www.mathematik.hu-berlin.de/~schueth/a3.pdf#page=1), the fourth-order integrand is
\[
  5S^2-2|\mathrm{Ric}|^2+2|\mathrm{Rm}|^2
                 =\frac{29}{6}S^2+2|\mathrm{Ric}_0|^2+2|W|^2 .
\]
Indeed \(|\mathrm{Rm}|^2=|W|^2+2|\mathrm{Ric}_0|^2+S^2/6\) in dimension four. The first two heat coefficients fix the volume and mean scalar curvature. The nonnegative defect integral therefore vanishes, forcing unit sectional curvature.

**Scope.** This checks the passage from the reached arithmetic (SA10), the common prime period and the earlier fixed-axis geometry to global roundness. It does not reprove the Newton-slope and imaginary-slice inputs used to obtain those hypotheses. The result uses the exact arithmetic before passing to the full space. Knowing only ordinary \(O(l^{-1})\) widths for a general Zoll spectrum would not justify the character interpolation error or the heat replacement estimate as written.

## 6. An optional weakening for the character identity alone

The argument for (SA12) can even use ordinary \(O(1/l)\) widths by changing the time cutoff. Suppose the high spectrum of each operator is contained in such clusters around the same unit-spaced centers and the geometric comparison of §3 holds. Let \(W_0\) be the Fourier transform of a smooth compactly supported function, with \(W_0(0)=1\). Given \(N\), take
\[
  W(s)=\left(\frac{\sin\pi s}{\pi s}\right)^N W_0(s)R(s)
\]
where \(R\) is the degree-\((N-1)\) Taylor polynomial of the reciprocal of the first two factors at zero. This is the Fourier transform of a smooth compactly supported function, by convolution with \(N\) interval densities and then a constant-coefficient differential operator. It equals one to order \(N-1\) at zero and vanishes to order at least \(N\) at every nonzero integer. Since its \(N\)-th derivative is bounded, the interpolation errors on the active annulus are uniformly \(O(h^N)\) per eigenvector. In dimension four \(N\ge5\) gives the \(O(h)\) total error needed in §3. Choose the number of small propagation steps after fixing this cutoff. The same proof by WM now gives eventual equality of full torus characters. This weakening does not supply the summable eigenvalue errors used in §5.
