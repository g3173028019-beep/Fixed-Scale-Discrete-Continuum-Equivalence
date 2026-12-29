# Entropy obstruction for one genuine smooth fifth record

The proof here and the [horizontal Fourier calculation](five_genuine_fourier.md) give a fixed-time version in dimensions at least four. The [angular refinement](five_genuine_angular.md) reuses the analytic estimates and reaches all dimensions at least three simultaneously over positive times. The [bundle argument](five_genuine_bundle.md) gives further topologies, and [GEG](five_genuine_growth.md) replaces the line by a quantitative bound on graph growth.

## 1. A generic result on a fixed torus topology

Fix \(d\ge4\) and a positive heat time \(\tau\). On \(M=\mathbb T^d\) allow all smooth metrics, without a flatness assumption. Write \(L=\Delta_g\) on probability volume and \(f\) for a real normalized simple first eigenfunction. Set
\[
             b=e^{-\tau\lambda_1},\qquad b_2=e^{-\tau\lambda_2}.
\]
Either local sign for \(f\) is allowed. Consider the reduced fifth array
\[
             W_{ij}(g)=\langle T^i f^2,f T^j f^2\rangle,
                   \qquad i,j\ge1,\quad T=e^{-\tau L}.          \tag{E1}
\]
The actual scalar fifth word with the two outer waits 1 and these two inner waits is \(b^2 W_{ij}\).

**Theorem GE.** On a residual set of metrics on \(\mathbb T^d\), \(d\ge4\), the array (E1) cannot equal
\[
                       \mathbb E\big[G(X_{-i})^2G(X_0)
                                                  G(X_j)^2\big]   \tag{E2}
\]
on any stationary reversible probability chain on a positively separated bounded-jump line with a spectral gap below the unit and \(G\in L^{5+\epsilon}\) for some \(\epsilon>0\). The chain in (E2) need not have \(G\) as an eigenprobe. Even the entrywise closure for each fixed collection of bounds on the geometry, inverse gap and \(L^{5+\epsilon}\) norm is excluded. The residual set in this statement may depend on the fixed time.

**Consequence GE1.** For the single generic smooth first-band record on this topology, the infimum common upper complementary spectral bound for finite-list fitting by positive semidefinite line models with an exact normalized first eigenprobe is
\[
                            \boxed{\max\{b_2,S_{5/2}(b)\}} .      \tag{E3}
\]
This holds for exact finite-list fitting and for arbitrary approximation on finite lists, in both cases with common uniform geometry over the family. It addresses the remaining strict interval of [PFT](five_tails_psd.md) on the stated topology, including dimension four. No assertion about attainment at the infimum is required.

Indeed a bound below \(b_2\) is excluded by the successive residual fourth moments, using [EC](../dimensions_20261227/generic_cyclicity.md) for the nonzero second coefficient. For a bound \(\theta<S_{5/2}(b)\), the scalar fourth word at waits \((1,2,1)\) and the [PS3 estimate](lead_spectral.md) give a uniform \(L^{5+\epsilon}\) bound on the bounded first probes, including under errors tending to zero. The gap is automatic since \(\theta<b<1\). The two outside eigenvalue factors are fixed, so finite-list fitting would put (E1) in the closure excluded by GE. Conversely [PS5](lead_spectral.md) gives exact finite fitting for every \(\theta\) strictly between the right side of (E3) and \(b\). This proves (E3) even when the probes are bounded only separately in each model. The argument uses the actual smooth fifth record. The examples [UG](five_critical_smooth.md) and [UF](five_critical_finite.md) demonstrate why a condition on the fourth measure alone would be insufficient.

We give the proof of GE below and in the [Fourier calculation](five_genuine_fourier.md). The estimates use the size of the array in both delay indices. All comparisons are at fixed spacing.

The necessary bound in GE1 also applies to unbounded competing probes if the specified words are absolutely integrable. Include the fourth wait \((1,2,1)\). Conditioning on the two intermediate states and using the exact eigen-equation gives \(b^2\mathbb E[G(X_0)^2G(X_2)^2]=b^2\|PG^2\|_2^2\), by reversibility and nonnegative integration for the last expression. This is at least \(b^6\|G\|_4^4\) by Jensen. Choose \(5/2<p<3\) with \(\theta<S_p(b)\). If any individual critical exponent \(2s\) were at most \(2p\), then \(s\ge2\) and [PT](five_tails_sign.md) would imply \(\theta\ge S_s(b)\ge S_p(b)\). Hence the \(2p\)-moment is finite on every competitor. The estimate of PS3 at this exponent now gives a uniform bound because \(4p/3<4\). This is sufficient in Section 2.

## 2. A uniform cover for line records

Fix integer bandwidth \(D\), positive gap \(\kappa\), an exponent \(p>5\), and a norm bound \(M\). Order the sites on the line as in [LC](five_line_criterion.md). Center at an index carrying mass bounded below by a positive constant depending on \(D,\kappa\), by the same median argument as LC. Let \(\mathscr C\) be the closure in the product topology of the arrays (E2) with these bounds. It includes their negatives since \(-G\) is allowed.

There exist constants \(c,C>0\), depending only on the bounds, such that for integers \(R\ge1,\ 1\le J\le R\), the square of entries \(1\le i,j\le J\) in this class admits a cover in maximum norm with radius \(C e^{-cR}\) and cardinality at most \(\exp(CR^2)\). To see this, restrict the initial site at time \(-i\) to the interval of radius \(DR\) centered as above. Its complementary probability is exponentially small by the lazy contraction estimate (C3) of LC. Hölder with stationary marginals bounds the contribution of any event of probability \(e\) by \(M^5 e^{1-5/p}\). The trajectory from a retained initial site stays in the interval of radius \(D(R+2J)\). Clip the probe there at \(\exp R\). The exceptional event at the three reading sites has probability at most \(3M^p e^{-pR}\), and the same Hölder bound handles its contribution, with a factor two for the clipped product.

The resulting arrays are calculated by \(O(R)\) real parameters in boxes of radius at most \(e^R\). Indeed they use the restricted initial masses, the three probe occurrences from a common list of values, and a substochastic transition with at most \(2D+1\) entries per row. A change of at most \(\delta\) in every parameter changes every sum by at most \(C R e^{5R}\delta\), by telescoping the powers of two substochastic matrices in supremum norm and using the \(\ell^1\) norm of the mass difference. Empty sites can be included with zero entries. A box grid of mesh \(e^{-C'R}\), keeping one admissible representative per occupied box, proves the cover and still covers the closure with the same order of constants.

## 3. Analytic observables

Write \(m=d-1\), take \(K_0\) a large integer, and put
\[
      N\asymp K_0^m,\quad n=N(N+1)/2,\quad
      H=K_0^{m+2},\quad R=\lfloor K_0^{(3m+2)/2}\rfloor.
\]
The strict inequalities \(H=o(R)\) and \(R=o(n)\) use \(m>2\). The Fourier note specifies real polynomials \(p_i\) with zero constant term, \(1\le i\le N\), of degree \(J=O(N)\) and absolute coefficient sum at most \(\exp(C H)\). Use the \(n\) filtered entries
\[
       F_{ij}(g)=\langle p_i(T) f^2,\ f p_j(T)f^2\rangle
                                  \qquad(1\le i\le j\le N).
                                                                  \tag{E4}
\]
These are linear combinations of (E1) with coefficients independent of the tested metric. The cover of Section 2 therefore projects to a Euclidean cover of the filtered vectors of cardinality \(\exp(CR^2)\) and radius at most \(\exp(-c_1 R)\) for large \(K_0\). The factors polynomial in \(n\) and \(\exp(O(H))\) are absorbed here.

The Fourier note specifies a list of \(n\) analytic vector fields on the space of cometrics, \(V_1,\ldots,V_n\), chosen for each \(K_0\) at the reference. They are linear in the current cometric. Their operator norms in any fixed finite \(C^k\) norm are bounded by a polynomial in \(K_0\) depending on \(k\). Form the determinant
\[
                     \mathcal J(g)=\det[D F_{ij}(g)[V_a(g)]] .
                                                                  \tag{E5}
\]
A change of sign for the first eigenfunction multiplies all \(F_{ij}\) by the same sign and does the same to their differentials. We will use \(\mathcal J^2\) for analytic continuation.

Here are the local regularity facts needed for the argument. On a compact smooth path of real cometrics with simple first positive eigenvalue, one can work in finitely many fixed complex \(C^k\) balls, \(k>d+6\), using a local holomorphic eigenfunction and holomorphic continuation of the bilinear formulas (E4). In each smaller ball the first two derivatives of every entry in fixed \(C^k\) directions of norm at most 1 are bounded by \(\exp(C H)\). In particular the squared determinant is bounded by \(\exp(C H n)\). The same assertions hold inside a fixed invariant symmetry space whenever only the chosen eigenvalue within that space is simple.

To check these bounds conjugate the volume densities to a fixed background measure using their analytic square roots, with bilinear normalization for complex perturbations. Choose an integer \(j>d/2+1\) with \(j+3<k\). The conjugated Laplacian is a holomorphic map from cometrics to operators \(H^{j+2}\to H^j\), by the coordinate divergence formula. For each fixed smooth base metric, its resolvent on a fixed sectorial contour surrounding the nonnegative axis, with vertex to the left of zero, is uniformly bounded from \(H^j\) to \(H^{j+2}\). This follows by the spectral theorem and elliptic norm equivalence, since \((1+\lambda)/|z-\lambda|\) is bounded there. The same holds on the requisite isolated spectral circle. A Neumann series gives both assertions locally for the complex perturbations. The contour integral with \(e^{-\tau z}\) gives a bounded holomorphic continuation of the one-step heat operator on \(H^j\). The isolated projection gives the eigenfunction after normalization with its bilinear square. The Sobolev algebra property and the coefficient bounds of the polynomials give \(\exp(C H+O(J))\) for the entries. Cauchy estimates on smaller balls give the derivative estimates. A finite covering of the path gives uniform constants. These arguments need no continuation of high eigenlines.

## 4. A uniform line cover forces a small determinant

Work in the open dense set of metrics with simple first eigenvalue. The preimage of \(\mathscr C\) is relatively closed by continuity and sign invariance. Suppose it contains a nonempty open set \(\mathcal O\). Shrink about one smooth cometric \(g_*\) to a basic neighborhood defined by a small \(C^k\) ball, taking \(k\) sufficiently large for Section 3 and the neighborhood. In a smaller concentric ball of smooth cometrics, the determinant must satisfy
\[
                     |\mathcal J(g)|\le\exp(-c_2 R n)           \tag{E6}
\]
for all large \(K_0\), with a fixed \(c_2>0\).

Indeed take \(a>0\) small with \(4a<c_1\). If at some such metric at least \(n/2\) singular values of the matrix in (E5) were at least \(\exp(-aR)\), restrict the domain and range to the corresponding right and left singular subspaces, of common dimension \(l\ge n/2\). In the domain use the affine cometric perturbations \(\sum z_i V_i(g)\) with the directions frozen at this metric. The operator norm of this perturbation map into \(C^k\) is at most polynomial in \(K_0\), so the radius \(\exp(-2aR)\) stays within the original open set. The projected output has second derivative norm at most \(\exp(C H)\), absorbing polynomial factors of \(n\). On this ball the derivative differs from its central value by \(o(\exp(-aR))\). The projected image consequently contains the Euclidean ball of radius \(\tfrac12\exp(-3aR)\) about the central output, by applying the contraction mapping theorem to the linear inverse times the nonlinear remainder. This also follows directly by the usual quantitative inverse function argument.

But projecting the cover of Section 3 gives at most \(\exp(CR^2)\) balls of radius \(\exp(-c_1R)\). Volume comparison in dimension \(l\) requires at least \(\exp(c_3 R n)\) such balls, impossible since \(R=o(n)\). Thus at least half the singular values are below \(\exp(-aR)\), while all are at most \(\exp(C H)\). Their product gives (E6) since \(H=o(R)\).

## 5. Connecting the simple first branch to the reference

We explain the path argument to specify the topology and degeneracies used in the proof. On a fixed closed connected manifold of dimension at least three, any two smooth metrics with simple first eigenvalue can be joined by a polynomial path of smooth cometrics preserving simplicity of that eigenvalue.

For a proof take the straight path of positive cometrics. At a metric with a multiple first eigenvalue \(\lambda>0\), fix any two orthonormal members \(u,v\) of the first eigenspace. On these two vectors the trace-free part of the eigenvalue splitting form is onto the two-dimensional space of real symmetric trace-free matrices. Otherwise one can rotate \(u,v\) so that the two diagonal derivatives agree for every variation. Vary the contravariant density by \(\sqrt{\det g}\,A\) with \(A\) arbitrary symmetric and compactly supported in a chart. The variation of the mass form is its integrand times \(\operatorname{tr}_g A/(d-2)\). The derivative of the energy minus \(\lambda\) times the derivative of mass would give
\[
             du\otimes du-dv\otimes dv
                     =\frac{\lambda(u^2-v^2)}{d-2}g .
\]
The left side has rank at most two, hence \(u^2=v^2\) everywhere. This contradicts independence by unique continuation, using any open set where \(u\ne0\). The density coordinates here are valid local coordinates on metrics for \(d>2\). The eigenvalue splitting form follows also by using the finite cluster contour projection, since the moving basis terms cancel on the eigenspace.

The orthonormal pairs in such first eigenspaces along the compact path form a compact family by elliptic estimates and spectral continuity. Thus a finite list of smooth cometric directions suffices to give the two independent derivatives at every such pair. The same statement holds on a sufficiently small finite-dimensional perturbation of the path, by contradiction and compactness of any sequence of new pairs approaching the original path. Multiply the perturbation directions by \(t(1-t)\), \(0\le t\le1\), so endpoints remain fixed. Near them simplicity persists. In the space of the time and the finitely many perturbation coefficients, consider any point where the first eigenvalue has multiplicity \(k\ge2\). On a neighborhood its \(k\)-dimensional spectral cluster has an analytic orthonormal frame. The stratum of exact multiplicity \(k\) is contained there in the zero set of the two trace-free entries of the compression to the first two members of the frame. These two entries have surjective differential at the point, by the splitting computation, so locally give a codimension-two submanifold. Cover each multiplicity stratum by countably many such neighborhoods. Their codimension-two manifolds project to a null set in the perturbation coefficient space by dimension, since the time adds only one variable. Choose arbitrarily small parameters outside that set. This gives the asserted polynomial path. This argument also proves density of first simplicity by the same finite-direction calculation with the time parameter omitted.

In the notation of the Fourier calculation start from its flat cometric, with first real modes \(\sqrt2\cos y,\sqrt2\sin y\). Multiply the horizontal block \(G\) by \((1+\eta\cos 2y)^{-2/m}\), leaving the last entry 1. The volume factor is then \(1+\eta\cos 2y\). At zero the two first energy derivatives in the pure angular sector are \(-1,1\) respectively, by integrating \(\cos(2y)((f')^2-f^2)\) against flat probability measure. The two parities are preserved and the remaining spectrum is separated. For a small fixed \(\eta_*>0\) the full first eigenvalue is simple, on the cosine branch, and on the whole interval \(0\le\eta\le\eta_*\) that branch is simple within the even symmetry space. Connect \(g_*\) to this split metric by the polynomial path just obtained. All metrics here lie on the same torus.

## 6. Propagating the determinant estimate

We use the following elementary holomorphic observation. A function bounded by \(B\) on a fixed complex neighborhood of a compact real interval, and by \(b_0\le B\) on a fixed subinterval of positive length, is bounded on a smaller complex neighborhood of the whole interval by
\[
                            C B^{1-\omega} b_0^\omega
\]
for some \(\omega>0\) depending only on the two fixed neighborhoods and interval geometry. To see the local step, take a disk of radius \(r\) in the first neighborhood and an interval of length \(2h\) centered there with \(h<r/16\). Interpolate at \(k+1\) equally spaced points of the interval. On the disk of radius \(2h\), the absolute sum of the Lagrange basis is at most \(C_0^k\) by the factorial products in their denominators. The Cauchy interpolation remainder on the circle of radius \(r/2\) is at most \(C B q^k\) for a fixed \(q<1\), by the bound \(3h/(r/2-h)<1\) on each factor. Optimizing \(C_0^k b_0+C B q^k\) gives a positive exponent. A finite chain of such disks reaches the whole interval, with smaller fixed \(h\) if needed. The constants do not depend on \(B,b_0\) or the function. If the small bound holds identically at zero, use the identity theorem.

Let \(A_{K_0}(\alpha,\delta)\) denote the cometric of (F2) at \(v=0\) minus the reference flat cometric. For some fixed \(C_0\) and \(|\alpha|,|\delta|\le K_0^{-C_0}\) this is uniformly \(o(1)\) in the fixed \(C^k\) norm, even for complex arguments. This follows by (F1) and the matrix exponential, since every frequency and number of summands is polynomial in \(K_0\). For the moment use real parameters. Add this displacement along the entire connecting path. Also add the difference between the split cometric at \(\eta\) and that at \(\eta_*\), for real \(\eta\) in a fixed small interval about \(\eta_*\). At these small perturbations the full first eigenvalue stays simple on the connecting path, and a common initial time interval is inside the ball of (E6). The perturbed paths are uniformly holomorphic in the time parameter on a fixed complex neighborhood, with values in the balls used in Section 3. The squared determinant is single-valued there after shrinking the neighborhoods if needed, because local normalized choices differ only by a sign.

By (E6), the observation above and the upper bound \(\exp(C H n)\), the squared determinant at the far end of the connecting path is bounded by \(\exp(-c_4 R n)\) uniformly for all these real parameters, with \(c_4>0\). Here and below \(H=o(R)\) absorbs any fixed losses in the positive propagation exponent. These endpoints are exactly the cometrics along the split family near \(\eta_*\) plus the displacement \(A_{K_0}\). Use the same observation in \(\eta\), now within the fixed even symmetry space, to reach \(\eta=0\). The initial values agree since the full simple first branch there is even and all the direction fields preserve the symmetries on that subspace of metrics. This yields
\[
          |\mathcal J|^2\le\exp(-c_5 R n)
\]
on the real parameter square of the perturbed flat family. For parameters near this chart the even branch is isolated with a fixed margin. Rescale each parameter by \(K_0^{-C_0}\), apply the same one-dimensional observation successively in the two variables from a smaller real square, and obtain the bound \(\exp(-c_6 R n)\) on a complex bidisk of radii \(c_7 K_0^{-C_0}\) about zero. All constants \(c_i\) are positive and independent of the large frequency choice.

The Cauchy coefficient estimate now gives
\[
         \big|[\alpha^{4n}\delta^{2n}]\mathcal J^2\big|
                 \le \exp\big(-c_6 R n+O(n\log K_0)\big).
\]
This contradicts the squared lower bound from (F7), since \(N\log K_0=o(R)\). Thus the closed preimage of every fixed line class is nowhere dense on the simple first region. Take the countable union over the integer bounds \(D,M\), inverse integer gap bounds and exponents \(p=5+1/j\). This proves GE. \(\square\)

The proof uses an increase of the Fourier indices only to contradict a hypothesized open set. Both model types retain their original step and spacing. The reference flat Fourier calculation uses the torus topology. The argument here does not make a claim on arbitrary topologies by deformation through different manifolds.
