# A plane curve that recovers its generating dynamics

One unmarked plane curve can retain an entire dense orbit. We use an auxiliary irrational rotation and a single scalar probe with one singular point in phase. Even the origin, orientation, radial coordinate, phase parametrization, rotation number and discount can be forgotten. The probe can be as many times continuously differentiable as prescribed, with one more derivative required of a change of ambient coordinates.

## 1. The data and the inverse

Fix an integer \(r\ge1\), put \(k=r+1\), and choose a smooth cutoff supported inside \((-\pi/2,\pi/2)\) and identically one near zero, taking values in \([0,1]\). Let \(X\) be compact metrizable with a topological embedding \(f=(f_1,\ldots,f_q):X\to(0,1)^q\). Define a real \(2\pi\)-periodic function by extending the following expression about zero by zero, including at the origin.
\[
 H(y,u)=\chi(u)u^k
 \left(\cos(\log|u|)+
        \sum_{j=1}^q 2^{-j}f_j(y)\cos((j+1)\log|u|)\right).
\]
In phase this is \(C^r\) with uniformly Lipschitz \(r\)-th derivative. No other point of the phase circle is irregular. The measurement depends on the embedding, independently of the map \(T\). For any continuous \(T:X\to X\), \(0<\lambda=e^{-a}<1\), and irrational \(\omega/(2\pi)\) define
\[
 F_x(u)=\sum_{n\ge0}\lambda^n H(T^nx,u-n\omega),\qquad
 C_x=\{(2+\kappa F_x(u))(\cos u,\sin u):u\in\mathbb R\},              \tag{Tr1}
\]
where \(\kappa>0\) is small enough that all radii lie in \([1,3]\). Each \(C_x\) is a rectifiable Jordan curve. The sum uses one unchanged probe at every step of an autonomous product map. Its rotation contributes zero topological entropy.

**Theorem Tr.** Keep only the class of a curve \(C_x\) under arbitrary \(C^k\) diffeomorphisms between neighborhoods in the plane. Two records are equivalent exactly when
\[
 \lambda=\lambda',\qquad
 \omega'\equiv\pm\omega\pmod{2\pi},\qquad
 q=q',\qquad
 f(T^n x)=f'((T')^n x')\quad(n\ge0).                             \tag{Tr2}
\]
A record of a dense orbit therefore determines the entire embedded compact system, and any record determines its orbit closure. The set of records of all initial states suffices without transitivity. Independent ambient changes are allowed. As in [P](phase.md), the measurement protocol is specified and may resolve more than the conjugacy class.

## 2. A coordinate-independent local datum

At a regular \(C^1\) arc point use any smooth plane coordinates \((s,v)\) in which the tangent is nonvertical, and write it as a graph \(v=G(s)\) centered at \(s=0\). At every point there is an expansion
\[
 G(s)=P(s)+s^k U(\log|s|)+o(|s|^k),                              \tag{Tr3}
\]
where \(P\) has degree at most \(k\) and \(U\) is a zero-mean \(2\pi\)-periodic trigonometric polynomial. This representation is unique, by first comparing lower powers, then letting \(s\to0\) at a fixed logarithmic phase and averaging the last coefficient.

In angular and radial coordinates the points with \(U\ne0\) are exactly \(u_n=n\omega\bmod 2\pi\). Indeed all summands other than a possible one centered at that point have a Taylor expansion through degree \(k\) there. The order-\(k\) difference after subtracting the degree-\((k-1)\) polynomial and dividing by \(s^k\) is uniformly bounded before discount by the common Lipschitz bound on the last derivative. Dominated convergence gives the degree-\(k\) ordinary coefficient of their sum even when other centers come extremely close. The remaining term at \(u_n\) gives the displayed logarithmic wave of the probe multiplied by \(\kappa\lambda^n\).

Under a \(C^k\) change of coordinates \((A,B)\), write \(b=G'(0)\), \(p=A_s+bA_v\ne0\), \(b'=(B_s+bB_v)/p\), all derivatives evaluated at the point. The new oscillatory coefficient is
\[
 U'(t)=(B_v-b'A_v)p^{-k} U(t-\log|p|).                          \tag{Tr4}
\]
In fact replace \(G\) first by \(P\) and take the new ordinary graph of that polynomial arc. Its argument shifts by \(A_v s^kU+o(|s|^k)\) on restoring the wave. Subtracting its value at the shifted argument leaves \((B_v-b'A_v)s^k U+o(|s|^k)\). Use \(s=s'/p+o(|s'|)\) and uniform continuity of the wave. The nonzero factor in (Tr4) follows from the nonzero Jacobian. For corresponding angular charts along two whole curves it is continuous with absolute value bounded above and below, by regularity, compactness and invertibility.

Consequently the ratio of the modulus of harmonic \(j+1\) to that of harmonic one recovers \(2^{-j} f_j(T^n x)\) independently at every exceptional point. Strict positivity gives the number of channels. The magnitude of the first harmonic itself, in arbitrary smooth charts, is multiplied by a bounded positive function. Intrinsic versions use Euclidean arc tangents and normals as coordinate frames. Compactness gives the same bounds because the curves are regular \(C^1\).

## 3. Recovering time without ordering by size

Suppose a correspondence sends the exceptional points to their counterparts by a permutation \(\pi\) of the nonnegative integers. Comparing fundamental amplitudes gives
\[
                 |a n-a'\pi(n)|\le C,\qquad a'=-\log\lambda'.
\]
Count either set of amplitudes up to log depth \(L\). The counts differ after shifting \(L\) by at most a constant, giving \(a=a'\). Hence \(|\pi(n)-n|\) is bounded.

Write \(h\) for the circle homeomorphism in the original angular coordinates. The images of \(0,\omega,\ldots,(N-1)\omega\) differ as a set from the first \(N\) primed angles by a bounded number of entries. Both sequences are equidistributed by the geometric-sum test on trigonometric polynomials. It follows that \(h\) preserves uniform measure. A circle homeomorphism with that property is a rotation or reflection, by comparing lengths of all arcs. Consecutive differences now give
\[
       \pm\omega\equiv(\pi(n+1)-\pi(n))\omega'\pmod{2\pi}.
\]
Irrationality makes the integer difference constant, and bijectivity on the half-line forces \(\pi(n)=n\). Thus the time origin and every time label are fixed, with at most a reflection of the angular chart. The ratios above prove (Tr2). Conversely align the angular coordinates by the prescribed sign. Differences of cutoff profiles vanish near the singularity, so their discounted sum after alignment is smooth in the phase variable by uniform derivative bounds of every order. For a reflection include the sign \((-1)^k\) from \(u^k\) in the radial scaling. An affine change of the radial coordinate with nonzero constant slope and smooth phase-dependent additive part therefore maps the curves on suitable annular neighborhoods. This proves the converse.

The conclusion has an explicit reconstruction. Read the intrinsic first-harmonic magnitude at each exceptional point, and order the points by decreasing magnitude with ties broken arbitrarily. The logarithmic decay per rank gives \(a\). The resulting ordering differs from the true time order by bounded displacement, because the log errors are bounded. The limiting empirical measure defines angular length on the circle up to a rigid motion. In that coordinate the exceptional points form a one-sided irrational orbit. The unique rotation taking that set into itself and omitting exactly one point is the forward step. Indeed it must take the initial point to some point of the orbit, and a shift by \(j\) omits precisely \(j\) points. The omitted point starts the orbit. The successive pairs of recovered vectors give the graph of the dynamics by taking their closure. This procedure uses only the unmarked curve.

## 4. A single small arc

A modification removes the need for the complete curve. The cost is a fixed probe with countably many singular points. In (Tr1) use in place of \(H\)
\[
             \sum_{\ell\ge1}2^{-\ell}H_\ell(y,u-\theta_\ell),
\]
where \(\theta_\ell\) enumerates the rational turns without repetition and \(H_\ell\) is the same probe with one added harmonic of frequency \(q+2\) and coefficient \(1/(2+\ell)\). Its \(C^{k-1,1}\) bounds are uniform before multiplication by \(2^{-\ell}\). The centers \(n\omega+\theta_\ell\) are all distinct. The last nonzero harmonic gives \(q\), then its relative modulus identifies the tag \(\ell\). The discarded information is now an arbitrary portion of the output, leaving any nonempty open arc known only up to a local ambient \(C^k\) change of coordinates.

**Local theorem.** Such a fragment determines \(\lambda,\omega\), the embedded orbit and the system on its closure. The angle here is recovered even with its sign relative to the measurement protocol.

Indeed divide the fundamental amplitude at each distinguished point by \(2^{-\ell}\), calling the result \(A\). The expansion and transformation law give exactly
\[
             A(z)=B(z)\lambda^n ,
\]
where \(B>0\) is continuous on the open arc, with no dependence on \(n,\ell\) at a given location. Use local tangent-normal charts. The upper limit of \(A\) along distinguished points approaching any arc point is \(B\) itself, because the tag centers at time zero are dense. Hence \(A/B\) gives precisely the discrete list \(1,\lambda,\lambda^2,\ldots\), every member occurring in every open piece. This identifies the discount and all time labels in that piece. Each time-zero point has known angular coordinate \(\theta_\ell\) by its last harmonic. By density and continuity the angular coordinate of the entire fragment is determined. Subtract \(\theta_\ell\) at any time-one point to read the rotation angle. Harmonic ratios give every state vector as before. Conversely equal embedded orbits with the same discount and angle give identical whole curves with the same probe and scale. Different radial scales or admissible cutoffs give equivalent curves by the same smooth radial adjustment.

## 5. Sharp symmetry boundary and the size of the singular part

Every pair of records of either construction is related by an ambient \(C^{k-1,1}\) map on neighborhoods. Simply subtract the first radial graph and add the second one in polar coordinates. At this regularity all records flatten, including restrictions to short arcs. The gain of one derivative in the inverse theorem therefore has a concrete role. At each smoothness order the curve itself still has dimension one. The sharp data reside in the oscillatory remainder.

Consider just the collection of all recovered **ordered** state tracks with the norm
\[
             \sup_{n\ge0}\lambda^n|f(T^nx)-f(T^ny)|.
\]
This metric is part of the data derived from (Tr2), with no phase chart. For a smooth embedding on a closed manifold it is comparable with \(D_a\), so [D1](readings.md) applies for smooth dynamics. Every record can be a single arc and the set of records can have Hausdorff dimension strictly larger than the manifold dimension. Alternatively the intrinsic cap problem in [the metric theorem](light.md) is recovered by topological conjugacy alone.

The single-point probe draws its moment of singularity from the auxiliary phase, while the sequence of local amplitudes comes from the dynamics. The local version pays for its robustness to restriction with a dense set of known tags. They do not specify a map or a state-to-state identification. This is an intentionally designed measurement and is different from recovery by the [arrows of positive dimension](common.md).
