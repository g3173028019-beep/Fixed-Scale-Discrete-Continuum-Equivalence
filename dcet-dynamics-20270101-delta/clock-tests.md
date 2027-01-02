# Finite tests with an unknown spectral clock

This note audits and strengthens [C3–C4](review-sensors.md) and gives a finite-depth clock dichotomy. The step is \(K=k(L)\), where \(L\) is a nonnegative weighted Laplacian on a closed connected Riemannian manifold with smooth positive probability density. A universal clock preserves positivity on every such manifold and fixes constants. In the identification results the clocks on **both** sources are universal, strictly decreasing and positive on the positive axis, with \(k(0)=1\). They may be different. Only the stationary conditionally independent bits of a single sensor are observed, at one fixed step.

**Main conclusion.** For any nonconstant trigonometric sensor on a flat torus of any positive dimension, a finite list of individual positive-gap probabilities certifies the entire law against *all* smooth closed connected competitors of this class if and only if the universal clock has finite mixing support. In the finite case it also identifies the entire clock up to the same change of units as the metric, and, for a separating sensor, forces the geometric quotient of [B1](sensors.md). In the infinite case even all integer gaps at an arbitrarily large fixed order need not suffice to identify a torus metric. CT6 removes separation for the full-law statement. CT7 shows that for a separating sensor the geometry alone is finitely forced precisely when the inverse metric is rational up to scale or the mixture is finite. CT8 proves finite determination of minimum dimension and confinement of the shape to arbitrarily small neighborhoods even for nonuniversal clocks.

## CT1. Audit of the universal positivity argument

I checked the universal-clock and extension assertions in C3–C4, including the concentration of circle measures, the Jacobi construction, the endpoint at zero and the distinction between universal and single-geometry tests. I found no blocking error. In particular the two orthogonal coordinates in the finite path step are related by the square roots of the masses. With \(h=J^{-1}e_1\), the row sums of \(\operatorname{diag}(h)J\operatorname{diag}(h)\) are zero except at vertex one where the required extra conductance is \(h_1\). The zero path energy stays fixed in the approximation. The powers at zero use \(x^0=1\) even for \(x=0\). The condition on distinct energies in C4 is a uniqueness test for *all* mixing measures, not a necessity for identifying one particular finitely supported measure. That difference is essential below.

### A stronger universal test, without monotonicity or regularity

Let \(k\) be any real symbol on \([0,\infty)\) with \(k(0)=1\). On each tested manifold assume the spectral operator is defined as a positivity-preserving bounded operator on \(L^2\). No a priori range, measurability, continuity or monotonicity of \(k\) is needed, since the tested spectra are discrete. For any **one** \(d\ge2\) it suffices to test just
\[
             g=\Omega(x_1)^2\sum_{j=1}^d dx_j^2
\]
on the unit period torus, for all smooth positive periodic \(\Omega\). The result is equivalent to
\[
               k(s)=\int_{[0,1]}x^s\,d\nu(x)\quad(s>0)
               \tag{CT1}
\]
for a probability \(\nu\). Thus positivity forces complete monotonicity on the open positive axis. Dimension one with only unweighted metrics is insufficient.

**Reduction to weighted circles.** Constant rescalings realize every positive number as an eigenvalue. A positive unital operator contracts the supremum norm on real bounded functions by the order inequalities, so \(|k(s)|\le1\) everywhere. In the resistance coordinate of C3 a weighted circle has form \(\int |u'|^2dz\) and measure \(\rho(z)\,dz\), up to a common normalization. In its warped product construction put
\[
       dr=\rho^{(d-2)/(2(d-1))}dz,\qquad T=\int dr.
\]
Choose the auxiliary flat fiber metric to be \(T^2\sum_{j=2}^d dx_j^2\). In \(x_1=r/T\) the resulting metric is precisely \(T^2\rho^{1/(d-1)}\sum dx_j^2\). Functions of \(x_1\) give the desired reducing subspace. We may therefore test any smooth positive circle mass.

**Exact interpolation of finite spectra.** Fix distinct \(0<s_1<\cdots<s_N\), and a small closed box of ordered positive tuples \(y=(y_1,\ldots,y_N)\) centered at \(s\). For fixed \(0<\delta<1\) take a Jacobi matrix \(J_\delta(y)\) with nodes \(0,y_1,\ldots,y_N\) and weights \(1-\delta,\delta/N,\ldots,\delta/N\) at the first coordinate. Orthogonalize the monomials in this discrete measure, alternating their signs so neighboring entries are strictly negative. The coefficients depend continuously on \(y\). The positive unit nullvector \(h\) is obtained by the elementary irreducible Perron argument applied to \(I-J_\delta/R\) for large \(R\). As in C3, use masses \(h_i^2\) and consecutive conductances \(-h_i h_{i+1}(J_\delta)_{i,i+1}\). The resulting path Laplacian in orthonormal mass coordinates is exactly \(J_\delta(y)\), because both matrices have the prescribed off-diagonals and kill \(h\).

Realize the path on a resistance circle, closing it by conductance \(\eta\) and approximating the vertex masses by smooth positive densities. For fixed \(\eta,\delta\) this can be done continuously in \(y\), for example with periodic smooth bumps at the vertices and a small uniform background, in circle coordinate normalized to period one. The first \(N\) positive eigenvalues converge **uniformly in \(y\)** to the cycle eigenvalues as the smoothing tends to zero. Indeed a countersequence has \(y\) converging in the box. The circle lengths remain bounded above and below for fixed \(\eta,\delta\). In the normalized coordinate the energy is the fixed derivative integral multiplied by the reciprocal length. Piecewise linear testing gives the upper bounds. Bounded-energy normalized eigenfunctions are equicontinuous and uniformly bounded by the unit mass and the one-dimensional derivative estimate. Their subsequential limits are orthonormal on the limiting vertices and satisfy the finite weak equations by testing with fixed \(H^1\) functions. This gives the ordered eigenvalues and also convergence of the vertex hat coefficients, up to choices of bases in multiple eigenspaces. For each hat the tail outside these \(N+1\) eigenvectors tends to zero in norm by subtraction from its converging squared norm. This is the compactness argument of C3 applied also to a varying parameter.

As \(\eta\downarrow0\), the cycle matrices converge uniformly to the path matrices. At fixed \(\delta\) their eigenvalues are uniformly separated for sufficiently small \(\eta\), since the path gaps on the box are bounded below. Thus the preceding approximations can also be taken uniformly for the individual spectral projection pairings of the hats. Take a sequence of decreasing \(\eta\) and sufficiently fine smoothings, giving continuous maps \(F_j(y)\) of the first \(N\) positive circle eigenvalues with \(\|F_j-\mathrm{id}\|_\infty\to0\) and the corresponding projection and tail estimates. Continuity for each smooth family follows directly from min–max. For large \(j\), the map \(y\mapsto s+y-F_j(y)\) maps the box into itself. A fixed point gives \(F_j(y_j)=s\) **exactly**, with \(y_j\to s\).

Apply positivity to two nonnegative vertex hats. Their pairings converge to the path pairings for \(k(J_\delta(s))\) in the corresponding mass coordinates. All nonconstant low eigenvalues hit the specified numbers exactly, and the tail is controlled by \(|k|\le1\). There is no continuity step at any positive energy. Dividing by the positive hat normalizations shows that \(k(J_\delta(s))\) is entrywise nonnegative.

**Discard the zero node.** The upper left entry of \(J_\delta(s)\) tends to zero, as does its first off-diagonal by the variance of the node measure. The lower block tends to the Jacobi matrix \(J\) on the \(s_i\) for weights proportional to \(s_i^2\). Indeed the second coordinate has spectral weights proportional to \((x-\bar x)^2\) times the first weights, where \(\bar x=O(\delta)\), and these converge to the stated weights with no mass at zero. Along any converging matrix subsequence the second coordinate now sees only the lower block. Its limiting measure charges all \(N\) nodes, so that block is cyclic and has strictly negative neighboring entries. Monomial orthogonalization identifies it uniquely. Since all full matrices have exactly the fixed spectrum \(0,s_1,\ldots,s_N\), a single interpolating polynomial represents \(k\) there. Passing to the limit gives entrywise nonnegativity of \(k(J)\). The corner entry proves
\[
                       (-1)^{N-1}k[s_1,\ldots,s_N]\ge0
\]
for *all* distinct positive nodes. The cases \(N=1,2,3\) imply nonnegativity, monotonicity and convexity, hence continuity on the positive axis. The Bernstein moment argument at the end of C3 now gives (CT1), including the possible jump at zero. Conversely (CT1) is a mixture of heat, identity and constant projection, so it works on all closed connected weighted manifolds.

**Why unweighted circles differ.** On a circle of arbitrary length the symbol \((1-\sqrt{s})_+\) gives multipliers \((1-c|j|)_+\) in integer frequencies for some \(c>0\). These are the constant projection if \(c\ge1\), and otherwise a convex combination of the neighboring Fejér sequences \((1-|j|/n)_+\) and \((1-|j|/(n+1))_+\) with \(1/(n+1)\le c\le1/n\). Their kernels are nonnegative by the squared geometric sum formula. Mixing with a positive fraction of \(e^{-s}\) gives a positive strictly decreasing example still failing (CT1), by the corner at \(s=1\).


## CT2. Finite comparison spaces and a linear test for possible energies

Assume the reference sensor \(p\) belongs to a unital algebra of smooth functions made of finite spectral sums and stable under \(L\). Write \(V_s\) for the span of words on \(1\) with at most \(s\) copies of \(M_p\) separated and preceded by arbitrary nonnegative powers of \(K\), including zero powers. Each \(V_s\) is finite dimensional, and each whole spectral projection preserves it. Write \(m_s\) for its number of positive energies. These spaces are independent of the particular strictly decreasing positive clock, by finite interpolation.

**Transfer at depth \(s\).** Agreement of the positive-gap probabilities through order \(2s\) and successive gaps at most \(2m_s+1\) gives a unital isometry onto \(V_s'\) carrying each \(V_i\) onto \(V_i'\) for \(i\le s\). It intertwines the steps and intertwines \(M_p\) with \(M_q\) from depth \(s-1\) into \(s\). This is exactly the finite Gram proof [F1](finiteband.md), which uses only self-adjointness, positivity of all step eigenvalues and the spectral finiteness on the reference. For clarity, if \(P\) vanishes precisely at the \(m_s\) nonconstant step values, the centered one-more-letter vector \(v_0\) has \(\langle v_0,KP(K)^2v_0\rangle=0\). This enforces the same finite support on the competitor, after which positive powers of degrees \(1,\ldots,m_s+1\) give interpolation even for the identity. The possible nonzero accumulation value of an unknown clock does not affect this argument.

The competitor's generator pulls back to
\[
       D=\sum_{\lambda\in S_s}F(\lambda)P_\lambda\big|_{V_s},
       \qquad k'(F(\lambda))=k(\lambda),\qquad F(0)=0,
                                                       \tag{CT2}
\]
where \(S_s\) denotes the distinct energies in \(V_s\) and \(k'\) here denotes the second clock, not differentiation. Strict monotonicity makes \(F\) strictly increasing on its finite domain. It would be unjustified at this point to equate \(D\) to \(L\). But any smooth elliptic competitor satisfies the linear equations
\[
          [M_p,[M_p,[M_p,D]]]\,v=0
                  \qquad(v\in V_{s-3}).                 \tag{CT3}
\]
Indeed on the other side the second commutator is multiplication by a gradient pairing up to a constant, and the third is zero. All terms stay within the transferred depths. These equations are explicit linear constraints on the possible energy list, computable from the finite comparison tuple without knowing candidate points.

One useful general criterion follows. If the reference satisfies Theorem F of [the finite certificate](finiteband.md) at depth \(s_0\le s\), and every admissible solution of (CT2)–(CT3) is proportional to the reference energies on \(V_{s_0}\), then finite data already force the geometric quotient up to scale. Indeed rescale the other metric so the generators agree on those transferred vectors. The finite table proof F2–F3 then works verbatim for the **heat laws** of the rescaled generators, and [I1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md) gives the quotient. If arbitrary smooth probability densities are allowed on the competitor, the double commutator and propagation still hold, and the same pullback argument gives the weighted quotient. Identifying the original clock away from this depth is a separate issue.

## CT3. Calibration by an exposed Fourier direction

Let \(X\) be a flat torus, \(p\) a nonconstant trigonometric polynomial, and suppose the union of \(V_s\) is dense in \(L^2(X)\). This holds for every gradient-separating sensor in Theorem F. Indeed the double commutator gives all the generated coordinate multipliers on the reached space, and Stone–Weierstrass applies. More generally density alone suffices for the calibration step.

Choose an exposed nonzero vertex \(v\) of the real sensor's finite Fourier support, so some linear functional strictly maximizes there. Write \(\lambda_*=\|v\|^2\) and \(p_v\ne0\) for its Fourier coefficient. For every integer \(M\ge2\), some finite depth \(s\) forces
\[
                  F(j^2\lambda_*)=j^2 F(\lambda_*)
                          \qquad (1\le j\le M).           \tag{CT4}
\]
Here the energy labels need not be simple and no flatness of the competitor is assumed.

Work on the complexification. Every individual character belongs to some finite \(V_i\). Project the dense union onto its finite-dimensional energy space. The projection of each \(V_i\) stays in \(V_i\), and the increasing union of these projected subspaces must already equal the whole eigenspace. Thus we can choose \(s\) so that the modes \(e^{ijv\cdot x}\) for \(-1\le j\le M\) all lie in \(V_{s-3}\). In (CT3) take the coefficient at \((j+3)v\) on input \(jv\), for \(-1\le j\le M-3\). In each term three shifts must sum to \(3v\), so every shift is \(v\), by exposure. The matrix coefficient is, up to a fixed sign, \(p_v^3\) times the third forward difference of
\[
                          d_j=F(j^2\lambda_*).
\]
This calculation is valid even if other individual modes of intermediate words do not belong separately to the finite space. Extend \(D\) as a diagonal multiplier with these values on the relevant whole energy spaces and arbitrary values elsewhere. Each intermediate vector in the computation is one on which that extension agrees with \(D\). Therefore these third differences vanish. Since \(d_0=0\) and \(d_{-1}=d_1\), the sequence is the pure quadratic in (CT4). The negative initial mode removes a possible linear term.

### A finite list of powers determines an atomic universal clock

Let a probability \(\nu\) on \([0,1]\) have \(r\) distinct interior atoms and \(e\in\{0,1,2\}\) occupied endpoints, with no other support. Then its moments of exponents
\[
                         0,\ 1^2,\ 2^2,\ldots,(2r+e)^2
\]
identify it among **all** probabilities on \([0,1]\). More generally any strictly increasing list of that many positive real exponents works.

In the span of the indicated powers choose a nonzero function vanishing twice at each interior atom and once at each occupied endpoint. There are \(2r+e\) homogeneous conditions and one more coefficient. A combination of \(h\) distinct powers has at most \(h-1\) positive roots counted with multiplicity, unless zero. This follows by dividing by its lowest power, differentiating and using Rolle's theorem inductively. If the function vanishes at zero its constant term is absent, reducing the positive-root budget by one. All allowed roots in \([0,1]\) are thus exhausted, the interior ones are exactly double, and the function can be made nonnegative. Any competing probability with matching moments must be supported on these same zeros. The weights are determined by the nonsingular evaluation matrix of the initial powers, using the same root bound.

### Finite certification of the geometry and the entire clock

Suppose now that \(p\) separates by the algebra of products and \(\Gamma\), and the clock has finite support as just described. Use \(M=2r+e\) in (CT4), with \(r\ge1\) by strict decrease. Enlarge the chosen depth also to contain the finite presentation of Theorem F. For a competitor agreeing on the rectangle of CT2, the probabilities obtained from the two mixing laws by
\[
           x\longmapsto x^{\lambda_*},\qquad
           x\longmapsto x^{F(\lambda_*)}
\]
have equal moments at the listed powers by (CT2) and (CT4). The atomic uniqueness lemma gives equality as measures. Consequently with \(c=F(\lambda_*)/\lambda_*>0\),
\[
                   k'(c z)=k(z)\quad(z\ge0).
\]
This holds at every energy, including off the spectrum, with no analyticity at zero required. Strict monotonicity now forces \(F(\lambda)=c\lambda\) throughout \(S_s\). Apply CT2 to obtain the sensor-preserving weighted Riemannian submersion in the calibrated units. It intertwines the original steps by the clock equality. Conversely that quotient and the clock equality give every word. Thus a finite reference-dependent rectangle of *individual probabilities* suffices against arbitrary smooth closed connected competitors with universal clocks. If both sensors separate, the quotient is an isometry after scaling.

For a pure heat clock there is only one interior atom. In that case the calibration uses just \(d_2=4d_1\), and the moment test says that equality in strict Jensen for \(x^4\) forces a point mass. This works even when the competitor is not assumed to be pure heat.


## CT4. Infinite mixing support defeats finite comparison depth

Let \(p\) be any nonconstant smooth sensor on a closed connected reference for which all the \(V_s\) are finite dimensional. This includes finite spectral sensors in F4. Suppose the universal clock has infinite mixing support. **For each fixed order \(q\) there is another universal strictly positive decreasing clock on the very same geometry and sensor giving all the same moments through \(q\), at all positive gaps, but a different full law.** The perturbation can be arbitrarily small in total variation of the mixing measure.

Indeed use any finite energy list containing the supports used in these words, for example \(S_q\). The full reached space has infinitely many energies. It contains all powers of \(p\) by the finite-depth interpolation, and their linear independence follows from the interval range of a nonconstant continuous function on a connected space. Choose a reached energy \(\lambda\) outside that list. In \(L^2(\nu)\) subtract from \(x^\lambda\) its orthogonal projection onto the span of \(1,x^a\) for the finitely many positive energies \(a\) in the list. The residual \(h\) is bounded and nonzero by the root count in CT3 and the infinite support. Replace the mixing law by
\[
                            (1+\delta h)\nu
\]
for sufficiently small nonzero real \(\delta\). This remains a probability with positive interior mass and identical specified moments, and changes the multiplier at \(\lambda\) by \(\delta\|h\|^2\). All the short words agree by induction on their depth.

The full reached space does not depend on which strictly decreasing positive clock is used. The closed word span reduces \(K\) and its spectral projections, hence every other clock step. It is invariant under multiplication by \(p\) by canceling an injective leading step on the reducing complement. Applying this argument in both directions gives equality of the two reached spaces. If the full laws agreed, the infinite positive-gap Gram isometry of [B1](sensors.md) would preserve the decreasing sequence of distinct reached step values. The underlying reached energies are the same ordered sequence, so the changed value is impossible. No separation hypothesis is needed for this obstruction.

Together with CT3 this proves the finite-depth dichotomy stated at the beginning. It also shows why a finite interpolation argument on reached energies alone cannot extrapolate an arbitrary clock with infinite support. In contrast, a smooth probe with a full half-word span at a fixed depth \(b\) can still determine every word against any smooth injective self-adjoint competitor at order \(2b+2\) by [J1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md). There the gaps may be unbounded and that finite depth already sees an infinite energy set.

### Even the metric can be hidden

Fix \(d\ge2\), including \(d=4\), a diagonal torus inverse metric \(Q(k)=\sum a_i k_i^2\) with positive, strictly increasing, rationally independent \(a_i\), and a finite real trigonometric sensor. Choose a universal clock with infinite mixing support. For any prescribed order \(q\), all words involve only finitely many frequencies. Indeed spectral steps preserve frequency and every multiplication translates it by a member of the finite support. Equality of the energies of two such frequencies means equality of their coordinate squares separately. Consequently every sufficiently small diagonal change preserves all ties and strict orders on this finite list. Fix \(a_1\) and perturb \(a_d\). The smallest positive eigenvalue stays fixed while volume changes, so the tori are not homothetic.

Write \(s_i\) for the distinct positive energies on the finite list and \(y_i\) for the corresponding perturbed energies. With \(b_0(x)=1,b_i(x)=x^{s_i}\), the Gram matrix of the \(b_i\) in \(L^2(\nu)\) is positive definite by the same root bound. Therefore
\[
 \int x^{y_i}\Big(1+\sum_j c_j b_j(x)\Big)\,d\nu(x)=k(s_i)
                 \quad(i\ge0),\qquad y_0=s_0=0
\]
has solutions \(c_j\to0\) as \(y\to s\), by continuity and invertibility at \(s\). The new mixing measure is positive with infinite support. Its multipliers agree along each original frequency path, giving exact equality through the prescribed order. A whole finite alphabet of trigonometric sensors can be treated simultaneously by using the union of their supports.

One can fix a single reference sensor separating by gradient iterates and take separating competitors too. For example use an affine rescaling of
\[
           \sum_i b_i(\cos\theta_i+\varepsilon\sin2\theta_i)
\]
with small positive \(\varepsilon\). Each one-dimensional summand has just two Morse critical points and nonzero third derivative there. Choose positive \(b_i\) so all critical values of the sum are distinct and all critical Hessian eigenvalues are rationally independent at each critical point. Only finitely many critical lists and countably many hyperplanes need be avoided. The Hessian eigenvectors are the coordinate directions. The criterion in [F6](finiteband.md) applies simultaneously to any prescribed countable list of nearby diagonal metrics, by the same avoidance, or one can first choose the reference and then avoid the countable bad values when varying \(a_d\). The full laws must differ by B1. Thus the failure at finite order can persist at a fixed separating reference in each dimension \(d\ge2\).

### The obstruction survives a common continuous time semigroup and rate normalization

For this stronger example fix \(b>0\) and a nonnegative smooth compactly supported \(g\) on \((0,\infty)\) positive on an open interval, and take
\[
 \phi(s)=bs+\int(1-e^{-st})g(t)\,dt,\qquad k_\tau(s)=e^{-\tau\phi(s)}
                    \quad(\tau>0).
\]
These are universal clocks. One can expand the exponential to obtain heat at random time \(b\tau\) plus a sum of jumps, with count Poisson of mean \(\tau\int g\) and jump density \(g/\int g\). They form a semigroup, strictly decreasing at every positive time. The drift and jump mass may be held fixed, as may any prescribed finite number of derivatives of \(\phi\) at zero.

Indeed in the preceding finite perturbation solve instead
\(\phi_{\rm new}(y_i)=\phi(s_i)\)
with \(g_{\rm new}=g(1+\sum_j c_j h_j)\). Use as test functions \(h_j\) the monomials \(1,t,\ldots,t^p\) for the desired jet constraints and the exponentials \(e^{-s_i t}\) for the positive energies. Keep all polynomial moments through degree \(p\) fixed. With the total mass fixed the remaining equations are for \(\int e^{-y_i t}g_{\rm new}(t)\,dt\), with targets continuous in \(y\) and correct at \(s\). These functions are linearly independent on the positive interval since analyticity extends an identity to all positive \(t\), growth at infinity kills its polynomial, and successive slowest exponentials kill the rest. The same invertible Gram argument applies. The density stays smooth and positive on its original positive set. Thus the two experiments match even with **arbitrary independently chosen positive time gaps** for every word through the fixed order. No rescaling of time between the two experiments is being used.

## CT5. Why the universal requirement on the competitor matters

Even a pure heat reference generally has no such finite certificate among clocks only required to be positive Markov multipliers on the proposed geometry. For any nonconstant probe with all finite-depth spaces finite dimensional, choose an unused reached energy as in CT4. On the same manifold perturb the heat multiplier there by a sufficiently small nonzero real amount. Its smooth projection kernel is bounded, and the original heat kernel has a positive minimum by compactness and connectedness. The new step is positive preserving, unital, injective and still strictly decreasing on the spectrum. It extends by monotone interpolation between energies if a symbol on the whole axis is wanted. Short data agree and the reached-value argument proves full-law discrepancy. In this example CT3 forces exact relative energy calibration at the specified points once the depth is large enough. It is extrapolation of the *clock* that fails without universality.


## CT6. Removing the separation hypothesis for trigonometric sensors

The full-law and clock dichotomy of CT3–CT4 holds for **every nonconstant trigonometric polynomial on a flat torus**. Global separation is needed for the asserted smooth quotient onto the whole original reference, but not for finite determination of all words and the clock up to scale. The key is to control the triple commutator on the part seen through a finite symmetry, even if individual Fourier characters are unavailable.

### The reduced torus and the reached space

Take the subgroup of the character lattice generated by the Fourier support \(S\) of \(p\), with the inherited Euclidean inner product. Its dual torus, with this frequency metric, has exactly the same sensor law at every step since all frequency paths stay inside the subgroup. Henceforth use this reduced torus \(X\), of dimension \(d>0\), so \(S\) generates the whole dual lattice. Work in lattice coordinates of period \(2\pi\), and let \(G\) be its group of affine isometries preserving \(p\). The linear parts permute the finite spanning frequency set, and a pure translation fixing \(p\) must be the identity. Thus \(G\) is finite and its elements have distinct linear parts.

**Lemma.** The algebra \(\mathcal A\) generated from \(1,p\) by products, linear combinations and \(\Gamma\) has full differential rank on a dense open set. At any such point its joint coordinate fiber is exactly the \(G\)-orbit. In particular the closed reached space equals \(L^2(X)^G\).

To prove the rank assertion, choose a maximal-rank tuple \(h\) of \(r\) functions of \(\mathcal A\) on a small constant-rank patch. Every generated function there factors smoothly through the coordinates \(h\), by the local rank theorem after shrinking to a product box. In particular \(p=P(h)\) and the positive cometric matrix \(B_{ij}=\Gamma(h_i,h_j)\) depends only on \(h\). The horizontal geodesics starting at the points of one local plaque with initial velocity \(\nabla p\) have identical \(h\)-coordinates for small time. Indeed in local coordinates \((h,z)\) with fiber variables \(z\), the geodesic Hamiltonian on covectors with zero fiber momenta is \(\xi^\top B(h)\xi/2\). The fiber momenta remain zero, and the initial base momentum is \(dP\) at the common \(h\). Thus the base Hamilton equations agree.

On the flat cover these paths are straight lines. Choose a point \(x\) in the patch at which all numbers \(\langle k,\nabla p(x)\rangle\), \(k\in S\), are distinct. Each excluded equality is a nontrivial analytic equation. Were the directional derivative identically zero, the corresponding nonzero difference of dual frequencies would be orthogonal to every frequency, which span. At nearby points \(y\) of the same plaque the functions of time
\[
      p(y+t\nabla p(y))
         =\sum_{k\in S}p_k e^{i k\cdot y}
               e^{it\langle k,\nabla p(y)\rangle}
\]
agree with the one at \(x\). Distinct real frequencies in a finite exponential sum are unique, and nearby the labeling cannot permute. Each coefficient therefore agrees, forcing \(y=x\) by lattice generation. Hence \(r=d\). The nonzero analytic rank minor gives the dense open set.

If \(x\) has full rank and \(y\) has the same generated values, choose a full chart \(h\) at \(x\). The determinant of \(B\) is the same at \(y\), so \(h\) gives a chart there too. All chart derivatives of every generated function agree at the two points, since the rule
\[
              \partial_i u=\sum_j(B^{-1})_{ij}\Gamma(h_j,u)
\]
iterates in the field of fractions of \(\mathcal A\) with denominators powers of \(\det B\). Analyticity identifies the two germs of \(B\) and \(p\). The chart identification is a local isometry preserving \(p\), hence lifts to an affine Euclidean isometry. Equality of the trigonometric polynomials on an open set forces its linear part to permute \(S\). It therefore descends by lattice generation to an element of \(G\). The converse follows from invariance.

The exceptional analytic set has measure zero. One can use a countable list of generated expressions and exhaust the regular part by compact invariant sets. On their orbit spaces the joint coordinate map is injective and continuous with continuous inverse onto its image. Hence these coordinates generate the invariant measurable functions modulo null sets. Their polynomial algebra is dense in invariant \(L^2\) by bounded cylinder approximation. The heat logarithm is not needed to identify the abstract reached subspace. On the reference every finite spectral vector admits interpolation of \(L\) by the strictly ordered step, and the double commutator supplies the generated functions as reached vectors. The opposite inclusion follows by invariance under \(G\). Projecting onto each finite eigenspace as in CT3 shows that **every invariant trigonometric polynomial** is available at some finite depth.

### A rigidity lemma for arbitrary diagonal symbols

Let \(D\) be a diagonal Fourier operator on trigonometric polynomials with real even symbol \(d(k)\), not assumed bounded or even of polynomial growth. Suppose \(d(0)=0\) and
\[
                   \operatorname{ad}_{M_p}^{\,3}D=0
               \quad\hbox{on invariant trigonometric polynomials}.
                                                        \tag{CT5}
\]
Here \(\operatorname{ad}_{M_p}D=[M_p,D]\). Then on the invariant space \(D\) agrees with a homogeneous quadratic symbol. In particular, for any nonzero lattice vector \(v\) with trivial stabilizer under the linear parts,
\[
                            d(jv)=j^2 d(v)\qquad(j\ge1).
                                                        \tag{CT6}
\]

**Eliminating the other group terms.** Use the formal Fourier series \(K_D(z)=\sum_k d(k)e^{ik\cdot z}\). All identities below are coefficient identities. Only derivatives, integral linear changes of variables and multiplication by finite polynomials are used, so growth is immaterial. Write \(g(y)=A_g y+b_g\). Applying (CT5) after averaging the input over \(G\) gives the kernel identity
\[
      (p(x)-p(y))^3\sum_{g\in G} K_D(x-A_g y-b_g)=0 .
\]
This uses only the commutation of averaging with \(M_p\), and can also be checked on individual input characters.

For each \(g\ne1\) choose an integer vector \(u_g\) so that the nonzero vectors \(w_g=(A_g-I)u_g\) are pairwise nonparallel. This is possible because any rank-one image of \(A_g-I\) determines an orthogonal reflection in the flat metric, so two such images cannot coincide. In a higher-rank image avoid the finitely many forbidden lines after first handling all rank-one cases. The derivative \(u_g\cdot\partial_y+(A_g u_g)\cdot\partial_x\) kills the term for \(g\). If \(a^m T=0\), then \(a^{m+1}\partial T=0\) by the product rule. Applying all these commuting derivatives and putting \(z=x-y\) therefore gives
\[
       (p(y+z)-p(y))^{3+h}
             \sum_k P(k)d(k)e^{ik\cdot z}=0,
       \qquad P(k)=\prod_{g\ne1}(w_g\cdot k),\quad h=|G|-1.
                                                        \tag{CT7}
\]
An immaterial common complex constant was dropped. The product is one for a trivial group.

The expression is now finite in \(y\). Evaluating at finitely many \(y\)'s spans the individual Laurent polynomials \(e^{ik\cdot z}-1\) for nonzero \(k\in S\), by Fourier independence. Each evaluation of the difference in (CT7) has a common power killing the series. Any element of their Laurent-polynomial ideal consequently has some power killing it, by multinomial expansion. Since \(S\) generates the lattice, this applies to every \(e^{iz_j}-1\) by the product and inverse identities for characters. Thus sufficiently high pure finite differences of the sequence \(P(k)d(k)\) vanish along every coordinate. Iterated univariate polynomial interpolation on the integer grid gives a polynomial \(R(k)\) agreeing with this sequence everywhere, including negative indices.

The polynomial \(R\) vanishes on the integer points of each hyperplane \(w_g\cdot k=0\), and so on the whole hyperplane, since its integer sublattice has full rank there. The distinct linear factors of \(P\) divide \(R\) simultaneously. Hence
\[
                     d(k)=Q(k)\quad\text{if }P(k)\ne0
\]
for a polynomial \(Q\), necessarily even by the lattice identity off a finite union of hyperplanes.

**Bounding the degree.** On lattice vectors outside finitely many proper affine subspaces, the shifts from the distinct linear images \(A_g^\top k\) by up to three sensor frequencies are disjoint between images, and \(P\) is nonzero on all shifts from \(k\). Apply (CT5) to the invariant average of the character at \(k\) and isolate the shifts from the identity image. It follows that \(\operatorname{ad}_{M_p}^3 Q(-i\partial)\) annihilates that character. All of its shifted coefficients are polynomials in \(k\), hence vanish identically by polynomial density of the remaining lattice points. If \(Q\) had degree \(m\ge3\) with homogeneous top part \(Q_m\), the degree \(m-3\) symbol of this commutator would give
\[
                     (dp(x)\cdot\partial_k)^3 Q_m(k)=0 .
\]
This follows by keeping the first derivative on the multiplier at each commutator in the product rule.

The set of \(dp(x)\) has nonempty interior. Indeed the determinant of the coordinate Hessian of \(p\) is a sum over independent \(d\)-subsets of frequencies, by Cauchy–Binet, with coefficients \((-1)^d(\det[k_1,\ldots,k_d])^2\prod p_{k_i}\). Choose a generic linear functional giving all frequencies distinct weights. The maximum-weight independent basis is unique: scan in decreasing order accepting vectors increasing the rank, which maximizes every prefix count and strictly beats any other basis in total weight. Its frequency sum can therefore receive no other nonzero term. The Hessian determinant is not identically zero. The inverse function theorem proves the interior assertion. All third directional derivatives of \(Q_m\) would then vanish, an impossibility. Thus \(Q\) is at most quadratic.

**Eliminating the exceptional frequencies.** Put \(E=D-Q(-i\partial)\). Its outputs are supported on \(P=0\) and so killed by \(P(-i\partial)\). It still satisfies (CT5). For every invariant polynomial \(u\), its first three values on \(p^n u\) determine the others by that third commutator:
\[
 E(p^n u)=p^{n-2}\left[
 p^2 Eu+n p(E(pu)-p Eu)
 +\binom n2 (E(p^2u)-2p E(pu)+p^2 Eu)\right]\quad(n\ge2).
\]
The identity is just the third finite recurrence, since every \(p^n u\) remains invariant. Apply \(P(-i\partial)\) to the right and divide by \(p^{n-2}\) on an open set where \(p\ne0\) and \(P(dp)\ne0\), which exists by the Hessian argument. This gives a polynomial in \(n\) identically zero. Its leading term is the highest coefficient of the bracket times \(P(-i\,dp/p)\) at degree \(h\) plus the bracket degree, by differentiating the power at each step. Descending through the coefficients forces the bracket to vanish there, so \(Eu=0\) there and everywhere by analyticity. Thus \(D=Q(-i\partial)\) on invariants. The constant term of \(Q\) is zero by \(u=1\), and evenness gives homogeneity of degree two. Each \(jv\) in (CT6) has a nonzero identity coefficient in its averaged character, proving the claim.

### From the infinite linear implication to finite tests

Choose \(v\) avoiding the fixed subspaces of the finitely many nonidentity linear parts. Every \(jv\) for \(j\ge1\) occurs in the reached spectrum by its nonzero invariant average. Put \(\lambda_*=\|v\|^2\). Treat the energy values \(F(\lambda)\) on the reached energies as **arbitrary real unknowns** for the moment. Consider the homogeneous linear equations \(F(0)=0\) and all the equations (CT3) at all finite depths. Every row uses finitely many variables. Any simultaneous solution defines an even real diagonal symbol by \(d(k)=F(\|k\|^2)\) at reached energies and zero otherwise. It satisfies (CT5), since all invariant trigonometric polynomials occur at finite depth. Therefore the relations (CT4) hold for every simultaneous solution.

Each fixed such relation lies in the **finite linear span** of the equations. Otherwise a linear functional on the space of finitely supported rows could be chosen zero on their span and nonzero on the proposed relation, by extending a basis. Its values on the coordinate rows give a contradictory simultaneous solution. This algebraic argument is why no growth or positivity assumption was imposed in the rigidity lemma. Finitely many target relations thus require just one sufficiently large finite depth.

Finally the full differential rank lemma supplies exactly the chart needed in F2 of [the finite certificate](finiteband.md) on the reduced torus. The finite rational presentation and F3 propagate identities to all heat words without needing global separation. Enlarge the depth to contain this presentation and the finite linear tests for \(M=2r+e\) in CT3. Finite mixing support again gives the complete clock calibration by the power-moment argument. After rescaling, the transferred presentation gives all heat words, hence all original clock words by spectral calculus on their reached spaces, or by interpolation at each successive finite spectral vector. This proves the finite-data assertion for arbitrary nonconstant trigonometric sensors. The converse was CT4. A constant sensor is exceptional since its law is already fixed by two positive-gap moments and strict step positivity, while its clock is invisible.


## CT7. A separate sharp criterion for finite metric determination

For separating trigonometric sensors the geometry has a different dichotomy from the full law. Write \(A\) for the positive definite matrix of the **dual** norm in a lattice basis. Say it is rational up to scale if \(A=aA_0\) with \(a>0\) and \(A_0\) rational. This is basis independent.

**Metric theorem.** Among arbitrary smooth connected weighted competitors with unknown strictly decreasing positive universal clocks, a finite list of readings forces the geometric quotient onto this reference up to scale if and only if
\[
      \boxed{\quad A\ \text{is rational up to scale}
                 \quad\text{or}\quad \nu\ \text{has finite support}.\quad}
\]
The quotient here means sensor and probability preserving and Laplace intertwining up to scale. It does not by itself assert an off-depth equality of the two clocks. With separating competitors the conclusion is an isometry in the rescaled units. In the rational branch geometric sufficiency works even without universality on either side, provided the actual steps are positive, strictly spectrally decreasing Markov operators of the specified form.

**Rational rigidity.** On a separating reference the reached space is full. In the formal system at the end of CT6 any solution \(F\) of the linear equations therefore gives
\[
                       F(k^\top A k)=k^\top Bk
                       \qquad(k\in\mathbb Z^d)
\]
for a real symmetric matrix \(B\). No exceptional frequencies remain, since the symbol proof applies to all characters. If \(A\) is rational up to scale, the equality constraints imply \(B\) is a scalar multiple of \(A\). Indeed for any rational nonzero vector \(w\), the \(A\)-orthogonal reflection
\[
              R_w x=x-2w\,\frac{w^\top A x}{w^\top Aw}
\]
has rational entries. For rational \(x\) clear a common denominator of \(x,R_wx\). Equality of the integer \(A\)-norms gives equality of the \(B\)-forms there and hence at the rational pair. Continuity extends invariance to all real reflections and all vectors. The \(A\)-sphere is transitive under these reflections, proving proportionality.

Apply the finite-row argument of CT6 to force this proportionality just on the finite list of energies needed by the F2 presentation, normalized by one positive reached energy. Choose the comparison depth large enough for those rows, and use the CT2 rectangle. Strict monotonicity makes the resulting factor positive. The finite generator criterion of CT2 yields the quotient. This includes the square four-torus with **any** separating trigonometric sensor. Under finite-support universal clocks CT3 already works regardless of rationality.

**Irrational flexibility.** The real subspace of symmetric \(B\) satisfying
\[
                k^\top Bk=l^\top Bl\quad\text{whenever}\quad
                k^\top A k=l^\top A l,\qquad k,l\in\mathbb Z^d
\]
is cut out by rational linear equations, equivalently by a finite subcollection since the ambient space is finite dimensional. It contains \(A\). If one dimensional, it would have a rational generator, contrary to irrationality up to scale. Choose a nonproportional \(B\) there. For small \(t\) the metric \(A+tB\) is positive definite and preserves all ties and strict comparisons on any specified finite frequency list. Choose \(t\) avoiding homothety to the reference since each integral lattice automorphism supplies one ray of homothetic forms, meeting this line at most once. In fact one can exclude every finite covering homothety too by avoiding the countably many rays from nonsingular **rational** matrices. Indeed a homothetic Riemannian submersion between equal-dimensional flat tori lifts to a Euclidean affine homothety after change of units, with its linear part carrying one lattice into the other at finite index. It thus gives just such a rational equivalence of dual forms.

For infinite mixing support, CT4's invertible Gram perturbation adjusts the clock to these new energies at every frequency used through the given order. This produces a smooth competitor with all the required short data and no such quotient. It rules out even a certificate allowing unbounded gaps at fixed finite order. This is the necessity statement against arbitrary competitors. For examples retaining gradient separation on both sides see the diagonal construction in CT4.

Thus the full-law and metric tests distinguish three situations. Finite mixing support gives both conclusions. With infinite mixing support a rational metric is still forced, while unmeasured clock values can vary. With infinite mixing support and irrational metric even the geometric quotient is not forced by any finite order.


## CT8. Finite determination of dimension and approximate shape, even for nonuniversal clocks

There is a positive result in the flexible case of CT7. The word equalities below are exact. Only the comparison between the reference metric and a nearby one allows a tolerance. Neither clock is required to be universal in this section. It suffices that each actual step is a Markov spectral multiplier strictly decreasing and positive on the distinct energies.

**Local classification.** Let \(p\) be any separating trigonometric sensor on a flat torus of positive dimension with inverse metric \(A\). Fix *any* neighborhood of its shape up to constant scaling. There is a finite rectangle of positive-gap tests such that every smooth weighted competitor agreeing on it has an exact sensor-preserving, probability-preserving, Laplace-intertwining quotient onto a torus with the **same trigonometric sensor** and inverse metric \(B\) in that shape neighborhood. \(B\) can be chosen to preserve every norm tie of \(A\). One can require the candidate clock at the new energies to agree with the reference clock at the old ones on any prescribed finite set of frequencies. In particular every such competitor has dimension at least \(d\). If the competitor's own gradient algebra separates almost everywhere, it is isometric to the nearby torus, and its dimension is exactly \(d\).

For a nonseparating trigonometric sensor the same result holds on the reduced torus with the conclusion of **equality of all heat words** there, in place of the smooth quotient. Every competitor still has dimension at least that of the reduced torus. Thus even in this case some finite tests fix the minimum possible dimension of a smooth realization. A constant sensor is excluded.

### Finite linear constraints force approximate shape

Use the reduced torus and \(G\) of CT6. Call a frequency \(k\) visible here if its character has nonzero \(G\)-average as a function. This includes the complement of finitely many proper linear subspaces, by the distinct linear parts. Every reached energy has at least one visible frequency. Indeed the reached space consists of all invariants and the invariant projection of an energy space is spanned by the averages of its characters. In particular every frequency occurring with nonzero coefficient in an invariant finite sum is visible.

By CT6 each formal solution \(F\) of all the linear constraints satisfies
\[
             F(k^\top A k)=k^\top B k
                   \quad\text{on every visible frequency}.
                                                     \tag{CT8}
\]
Choose finitely many visible \(k\)'s whose quadratic evaluations determine the symmetric matrix \(B\) uniquely. Such vectors exist by polynomial density. Use them as coordinates to express \(B\) *linearly* in \(F\). Any finite list of the identities (CT8) can now be forced at some finite comparison depth by the finite-row argument in CT6. We may also enforce all linear norm-tie equations on visible frequencies, since their span in the dual of the matrix space is finite dimensional. In the separating case all frequencies are visible.

For every prescribed shape neighborhood there is a finite list of strict reference norm comparisons between visible frequencies which forces a symmetric \(B\) obeying them to be positive definite and in that neighborhood up to scale. To see this, first note that a symmetric matrix preserving **weakly** every strict \(A\)-comparison of visible lattice points must be a nonnegative multiple of \(A\). For two real vectors with strictly ordered \(A\)-lengths, approximate them simultaneously by rational vectors off all the exceptional subspaces and clear a common denominator. Taking limits gives the same weak comparison for real vectors. Scaling one vector by factors tending to one yields equality of the \(B\)-forms on each \(A\)-sphere. The claimed proportionality follows. Now normalize \(B\) to unit Frobenius norm. By compactness, finitely many weak comparisons already confine it to the required open positive-definite neighborhood of the normalized \(A\). Strict comparisons follow from the step order and (CT8), and exclude the zero matrix once a positive energy is included. The shape neighborhood can also be made so small that every affine symmetry of \(p\) isometric for \(B\) is already isometric for \(A\), because there are only finitely many linear permutations of the generating Fourier support and at most one translation per permutation.

Consequently, given a fixed target depth \(s_0\), we can force \(D=L_B\) on \(V_{s_0}\) and all the preceding shape and tie conditions by a sufficiently deep finite rectangle. Include (CT8) for every frequency appearing in a basis of \(V_{s_0}\) and the desired additional finite list. The spaces \(V_i\) in this argument belong to the original reference, not to an initially known model with inverse metric \(B\). Since \(D\) preserves \(V_i\) for \(i\le s_0\), so does \(L_B\) there. This gives the required transfer of all vector identities involving \(L_B,M_p\) through cost \(s_0\).

### Uniform cost of the finite differential table

The remaining point is that \(s_0\) can be chosen *before* knowing \(B\). For a fixed generating trigonometric polynomial \(p\), the finite presentation of F2–F3 has a common finite cost bound as \(B\) ranges over **all positive definite symmetric matrices**. Here are the specialization details.

Use polynomial torus coordinates \(x_i=\cos\theta_i,\ y_i=\sin\theta_i\), with relations \(x_i^2+y_i^2=1\). This is exactly the real vanishing ideal. After complexification the ring is Laurent polynomials by \(z_i=x_i+iy_i,\ z_i^{-1}=x_i-iy_i\), with uniqueness of the Fourier expansion. Both \(L_B\) and \(\Gamma_B\) act polynomially in the matrix parameters and the torus coordinates since the angular derivatives are polynomial vector fields.

Proceed by Noetherian induction on algebraic subsets of the real matrix parameter space, restricting attention to their positive definite points. Replace a set by the Zariski closure of these points and split it into finitely many irreducible components, discarding components without a dense set of such points. On one component work over its real function field. Some \(d\)-tuple of generated expressions has nonzero gradient determinant as a torus polynomial over this field. Choose the tuple at one positive definite specialization by the rank lemma of CT6. The proof of F2 over this field now supplies a finite list \(H\) including \(p\), and rational expressions in \(H\) for all the \(\Gamma_B(H_i,H_j)\) and \(L_B H_i\). In particular the subfield generated by the entire gradient algebra is finitely generated by the same transcendence basis and finite-extension argument. For the generator in chart coordinates the constant volume factor from \(B\) cancels. Alternatively the F2 coordinate formula is a rational identity at every positive definite specialization where the chart has nonzero determinant, so holds over the field. Clear all denominators, retaining the condition that the common denominator evaluated on \(H\) is not the zero torus polynomial. All expressions and identities specialize on a nonempty relative Zariski open set by keeping finitely many parameter denominators and a nonzero coefficient of that torus polynomial nonvanishing.

To get the actual ideal of relations at every retained specialization, take the graph ideal generated by the torus equations and \(Z_i-H_i(x,y)\), and a Gröbner basis over the function field for an elimination order removing \(x,y\). Record expressions in both directions between the generators and the basis and the finitely many zero reductions of the basis S-polynomials. Excluding the finitely many coefficient poles and the vanishing of leading coefficients ensures that these certificates still hold and the leading monomials do not change. The specialized basis is therefore a Gröbner basis for the specialized graph ideal. Its \(Z\)-only members give the full specialized ideal of relations by elimination and the torus-ring identity above. No new \(Z\)-only member can appear by dropping mixed terms under specialization, since under this elimination order the leading monomial of a mixed member uses a removed variable.

Thus on this relative open set the fixed finite list of costs suffices. The complement lies in a proper closed subset, handled by the induction. Taking the finite maximum proves uniformity. This proof gives an existence bound, not a practical numerical estimate.

### Propagation and dimension

Use the uniform cost as \(s_0\). For the resulting \(B\), all table identities transfer to the competitor, and the common denominator there is a nonzero finite spectral sum by the finite-space transfer. The open-set argument of F3 therefore propagates to **all** heat words for \(L_B\) and \(L_Y\). In the separating case the original \(G\) was trivial, and the chosen shape neighborhood precludes any new affine symmetry of \(p\). The rank lemma of CT6 now gives essential separation on the nearby torus. The weighted inverse B1 applied to the two heat laws yields the claimed quotient with scale one in these \(B\)-units, since the heat clocks are identical and injective. The original unknown spectral clocks need only agree on the finitely many enforced frequencies.

In the nonseparating case the full differential rank of a generated tuple on the reduced torus still holds. Its integrated gradient Gram determinant is strictly positive. Equality of all heat words transfers that same determinant by the double commutator, so \(\dim Y\) is at least the dimension of the reduced torus. That reduced torus already realizes the original data with its original metric and clock. This proves the minimum-dimension assertion without assuming either sensor separates.

A shorter proof of the last dimension bound alone avoids the specialization argument. Choose just one full-rank tuple on the reference, and let \(s_0\) cover its integrated Gram determinant. The determinant integral for the same formal expressions is continuous in the normalized positive definite matrix \(B\), positive on a sufficiently small shape neighborhood and stays positive under a scalar change of \(B\) if homogeneous expressions are used. Such a tuple exists by taking individual homogeneous product and gradient monomials from the generated algebra. The finite transfer then gives the bound directly.



## CT9. Four readings detect a pure heat clock for any eigenfunction probe

Here the reference may have an arbitrary smooth elliptic cometric and smooth positive density. Suppose \(f=p-\int p\ne0\) is a single eigenfunction, \(Lf=\lambda f\), and the step is pure heat in sampling units. Let the competing smooth source have any strictly decreasing positive universal clock \(k'\). **Equality through order four at all positive gaps forces the competing clock itself to be pure heat up to a rate factor**, without separation, a Fourier assumption or a rank hypothesis. If \(f^2\) is a finite spectral sum, the finite rectangle of CT2 at depth two suffices.

Two-point data make the competing centered probe \(f'\) an eigenfunction at some \(\lambda'>0\), with \(k'(\lambda')=e^{-\lambda}\), by uniqueness of the positive spectral measure of the step. Four-point data with the first and last gaps fixed at one give the spectral measure of the step on \(f^2\), since
\[
     \mathbb E[f(X_0) f(X_1) f(X_{1+m}) f(X_{2+m})]
        =e^{-2\lambda}\langle f^2,K^m f^2\rangle .
\]
Here the scalar moments are obtained by centering the separate bit observations. The same formula with the same prefactor holds on the other source. The common spectral measure has no atom at zero step value, so all positive powers determine its total mass also.

Put \(H(s)=-\log k'(s)\) with \(H(0)=0\). The mixture representation gives concavity by Hölder's inequality, including the possible jump at zero. On either source the spectral probability of its generator in the squared probe has mean \(4/3\) times its probe energy. Indeed
\[
 \langle f^2,Lf^2\rangle=4\int f^2\Gamma(f,f)
   =\tfrac43\langle f^3,Lf\rangle=\tfrac43\lambda\|f^2\|^2 .
\]
Thus if \(Z\) has the competing spectral probability on \((f')^2\), equality of the measured step distributions gives
\[
 \tfrac43\lambda=\mathbb E H(Z)\le H(\tfrac43\lambda')
                          \le\tfrac43 H(\lambda')=\tfrac43\lambda .
\]
All inequalities are equalities. Equality at the interior point \(\lambda'\) of the chord from zero to \(4\lambda'/3\) forces the mixture in (CT1) to be a point mass by strict Jensen for \(x\mapsto x^{4/3}\) applied to \(x^{\lambda'}\). Hence \(k'(s)=e^{-s\lambda/\lambda'}\) everywhere. This detects the clock type, not necessarily the geometry of a single eigenfunction. The finite-support assertion follows also directly by testing the annihilating polynomial for the finitely supported step measure as in F1.
