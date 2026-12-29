# The normal congruence of the exceptional bigon

## 1. Common meridian period and the equatorial return

Work under the same gradient embedding and all-order high-rank hypotheses as [NP](geo_poles.md), but now in [FL](../dcet21/rf_final.md), Alternative 2. The reflected sphere \(S\) has two mirrors. Their fixed circles will be called \(E\) for the mirror preserving all interval leaves, and \(F\) for the other. The two orientations of \(E\) are the exceptional periodic leaves. Normalize the central return torus to have common prime period \(2\pi\). A unit normal to \(E\) lies on that torus. The two mirror circles meet orthogonally at two vertices.

**Lemma NB1.** Every central geodesic is simple and meets \(E\) at precisely two points, orthogonally. The two crossings are separated by time \(\pi\). Writing \(b\in\mathbb R/2\pi\mathbb Z\) for positively oriented arclength on \(E\) rescaled to circumference \(2\pi\), with vertices \(b=0,\pi\), choose one unit normal \(n_b\) pointing into a fixed hemisphere. Put
\[
                \gamma_b(s)=\exp_{E(b)}(s n_b).
\]
There is a real analytic fixed-point-free involution \(\tau\) on the parameter circle with
\[
               \gamma_b(\pi+s)=\gamma_{\tau(b)}(-s).
                                                               \tag{NB1}
\]
In fact \(\tau(b)=b+\pi\), as proved in Section 3.

Every orbit on the central torus has the same prime period. Simplicity is open by compactness and immersion and closed within such a family: if a limit developed a transverse self-intersection, nearby curves would have one too. Equal tangent velocities at distinct parameters force shorter period, and opposite velocities at the same point are impossible by reflection of time around the midpoint of the segment. Parameter coincidences shrinking to zero are excluded by the injectivity radius. The circle \(F\) is a simple member, hence all central orbits are simple by connectedness. The unit normal section \(n_b\) in the central torus is transverse to the geodesic flow, since its projected tangent runs along \(E\) and its projected velocity is perpendicular. Its image in the orbit circle of the free periodic action on the torus is therefore open and closed, hence surjective. For each such normal geodesic reflection in \(E\) reverses its parametrization. Simplicity implies every time on \(E\) equals its own negative modulo \(2\pi\), giving just the two indicated crossings. The normal at either crossing follows by differentiation. The orientation of the normal at the second crossing is opposite, since it exits the original hemisphere. This proves (NB1) and the asserted properties of \(\tau\). The other mirror preserves the initial hemisphere and acts on \(E\) by \(b\mapsto -b\).

## 2. A rational meridian parametrization

Let \(\mathcal B\) be the residual-torus-invariant complexified gradient algebra. Denote its pullbacks by \(f(s,b)=f(\gamma_b(s))\), using the same letter for the scalar on \(S\). Write \(x=\cos b,\ z=\cos s\). Before identifying \(\tau\), one has
\[
              f(s,b)\in\mathbb C(x)[z],\qquad
              \mathbb C(f(0,b):f\in\mathcal B)=\mathbb C(x).
                                                               \tag{NB2}
\]
At \(s=0\) each \(f\) is a trigonometric polynomial of \(b\) by restriction to the closed geodesic \(E\), even under the second mirror. These restrictions separate \(-1\le x\le1\) by chamber separation. They are closed under \(R^{-2}\partial_b f\,\partial_b g\), where \(2\pi R\) is the length of \(E\), since the two normal derivatives vanish by reflection. The radial field lemma G3 in [G1](../dcet21/geo_warps.md) therefore gives the second assertion.

The first assertion needs control of the **normal** jets along \(E\). We give the details since the mirror itself is singular for the quotient. Use a finite torus-invariant linear space of real gradient expressions furnishing an embedding \(U\) of the four-manifold into Euclidean space with its torus action orthogonal. Its total differential has full rank everywhere. The scalar contractions of all finite covariant derivative tensors of a fixed algebra member, combined with covariant derivatives of \(U\), the cometric and constant invariant tensors on the target, are ratios of gradient expressions with a common torus-invariant denominator nonvanishing at all real points whenever the entire scalar is torus invariant. To verify this, for a four-coordinate subtuple \(U_I\) set \(a_I=\det\Gamma(U_I,U_I)\). Its four differentials give local coordinates where \(a_I>0\). The inverse Gram matrix computes their ordinary partial derivatives by contractions with \(\Gamma\). Thus all coordinate formulas for any specified finite number of covariant derivatives are fractions with a power of \(a_I\) as denominator. Derivatives of fundamental torus fields are allowed in the formula since their action on \(U\) is by fixed matrices. Clear each denominator with a common large power, extend by continuity, and sum over \(I\). Any identically zero minor can be omitted. Dividing by the positive sum of powers gives the result, averaging numerator and denominator over the torus to secure invariant expressions. This averaging stays within the algebra. The same reasoning allows inversion of fixed finite Gram matrices known nonsingular on an open dense arc of \(E\), at the cost of further denominators, by first forming their scalar contractions.

The circle fixing the preimage of the open \(E\)-arc has a generator \(Z\) with primitive \(2\pi\)-period. Along that arc \(-(\nabla Z)^2\) is the orthogonal projection onto its normal two-plane. Indeed the isotropy representation is a single unit rotation of that plane, acting trivially on its tangent complement, by the smooth linear action model. A normal horizontal geodesic of \(S\) lifts to a total geodesic with a unit initial velocity in that plane, by the signed-section lift as in [BO §2](../dcet21/rf_orbit.md). For each invariant \(f\), all directions in this plane give identical signals by the circle action. Its order-\(2j\) initial jet is consequently the contraction of its symmetrized covariant derivative with the uniform \(2j\)-moment of the unit circle in that normal plane. The latter tensor is a constant linear combination of products of the displayed projection with the cometric, as follows by the rotation-invariant identity \(\int\langle v,\xi\rangle^{2j}=c_j|\Pi\xi|^{2j}\) and polarization. This yields a ratio of invariant expressions and therefore a rational function of \(x\) on the mirror. Odd normal jets vanish.

Along \(\gamma_b\) all scalar signals are even, \(2\pi\)-periodic and trigonometric. Their finite degree bound is uniform in \(b\) for each fixed expression, by Baire on the circle and analyticity of the Fourier coefficients, exactly as in [GP](../dcet21/geo_final_polar.md). The finitely many normal jets recover their coefficients by Vandermonde inversion. This proves (NB2).

Where the parametrization by \(s,b\) is regular, the base metric is
\[
                         ds^2+D(s,b)^{-1} db^2,\qquad
         D(0,b)=R^{-2},\qquad D_s(0,b)=0 .                        \tag{NB3}
\]
The gradient Gram identity for two independent invariant functions gives \(D\) rational in \(z,x\), even about \(s=0\) and \(b=0\). The inverse determinant may have poles where the meridian map ceases to be an immersion. Formula (NB3) is valid on the whole small initial collar. Rational identities extend meromorphically across any later caustics.


## 3. First twist and the opposite normal involution

Let \(p\) be momentum conjugate to \(b\) on the unit Poincaré section \(s=0,\ p_s>0\). The first nonidentity coefficient of the full normal return has the form
\[
 b'=b+A(b)p^j+O(p^{j+1}),\qquad
 p'=p-\frac{A'(b)}{j+1}p^{j+1}+O(p^{j+2}),\qquad A\not\equiv0 .
                                                               \tag{NB4}
\]
Here \(j\ge1\), by the same area-preserving and contact calculation as [ASJ2](../dcet21/audit_spherical.md). More explicitly the return fixes \(p=0\) pointwise. If \(b'=b\) identically, the section area form forces \(p'=p\). The return time is then identically \(2\pi\) by the contact identity \(dT=p'\,db'-p\,db\), giving periodicity on an open tube and hence on the whole analytic unit bundle. Otherwise the first changed coefficient of \(b\) has some integer order \(j\), the displayed change of \(p\) follows from area preservation and \(T=2\pi+O(p^{j+1})\).

The coefficient \(A\) is rational in \(e^{ib}\), even if caustics occur on the normal family. To see this, start at a small positive regular section \(s=s_0\) so that a pair of invariant functions has nonsingular Jacobian on an open arc. Geodesic derivatives of every order with respect to the initial section momentum have entire exponential polynomial extensions in affine time at a meridian. This follows by finite differences with bounded Hankel rank for each fixed order and analyticity. By (NB2) the signal Jacobian has meromorphic inverse along a generic meridian. Inverting those signal jets recursively gives single-valued meromorphic variations of the \(s,b\) positions and velocities. These are actual variations on the final annulus at period \(2\pi\) by the return identity of the meridian coordinates, and the same argument applies to the series reparametrized by \(s\). Successive coefficient equations are obtained first from momentum and then from angle in
\[
       dp/ds=-D_b p^2/(2\sqrt{1-Dp^2}),\qquad
       db/ds=Dp/\sqrt{1-Dp^2}.
\]
As in ASJ2, each primitive of a polynomial in \(s\) with rational \(e^{is}\)-coefficients admitting single-valued meromorphic continuation in the finite plane is again polynomial in \(s\) with rational \(e^{is}\)-coefficients. Indeed vanishing residues at every period translate first force all residues of the leading rational term to vanish at nonzero \(e^{is}\) and allow integration by parts down the degrees. The same operation works over the field of the meridian parameter \(e^{ib}\), by generic continuation of the algebraic coefficient identities or rational partial fractions and descent under the finite root permutations. This proves rational dependence at the return. Changing back to \(s=0\) conjugates the map by one with \(b\mapsto b+O(p),\ p\mapsto p+O(p^2)\), leaving the first twist unchanged. The coefficient is analytic on the whole real section, so its rational restriction extends there.

The same scaling of the return as in ASJ2 gives the limiting Hamiltonian
\[
                        A(b)q^{j+1}/(j+1)
\]
on setting \(p=\epsilon q\) and using \(\epsilon^j\) as the slow time step. The discrepancy of the total elapsed affine time from the sampled multiples of \(2\pi\) on bounded slow intervals is \(O(\epsilon)\). Along the limiting curves all the \(f(0,b)\) have uniformly finite Hankel rank, by sampling the original signals on sums of the nearest integer multiples of the period, then letting \(\epsilon\to0\). In detail, every finite matrix of measured values at such sums has rank bounded by the uniform term count, because each exponential gives one rank-one matrix. Its limit is the analogous matrix on the slow curve by convergence of the return map iterates on compact regular intervals. Taking scalar differences at close sampling times recovers every finite derivative Hankel minor. Thus all these limiting scalar germs extend to entire functions. By (NB2) the function \(x=\cos b\) is meromorphic on every nonconstant slow curve. It is entire because some nonconstant polynomial in \(x\) is entire.

Write \(k=j+1\), \(E=A q^k\ne0\). The identity
\[
                  (x')^{2k}=(1-x^2)^k A^2 E^{2k-2}
\]
has rational right side in \(x\), by the symmetry \((b,p)\mapsto(-b,-p)\) from the second mirror. As in ASJ2 this rational function can have no finite pole and no degree greater than \(2k\) at infinity. Indeed a complex path to such a value avoiding other zeros and poles has finite total inverse-quadrature time by taking a branch of the \(2k\)-th root. This contradicts entirety at the endpoint. The zeros at both \(x=\pm1\) have order at least \(k\), since \(A\) is bounded and \(A^2\) is rational in \(x\). Hence \(A^2\) is a nonzero constant. The coefficient \(A\) is constant by continuity. The second-mirror symmetry makes \(j\) odd.

Now take the half-return from \(E\) to \(E\) followed by the first reflection, restoring the positive normal side. This is an analytic symplectic map near \(p=0\) with square the full return. In particular it commutes with the full return and has initial terms
\[
                  (b,p)\mapsto(\tau(b)+O(p),\,p/\tau'(b)+O(p^2)).
\]
Commutation in the angle coefficient of order \(j\) gives \(\tau'(b)^{j+1}=1\). As a fixed-point-free circle involution \(\tau\) is orientation preserving, so \(\tau'=1\). This proves \(\tau(b)=b+\pi\).

Every nonconstant analytic first integral at unit energy, after subtracting its constant central value, has a first nonzero angular momentum coefficient **constant and nonzero** on the section. As in ASJ2, if this term is \(p^k B(b)\), the coefficient at degree \(k+j\) of the change is \(A B'(b)\), since the momentum correction starts at order \(j+2\). Thus \(B'(b)=0\). The same conclusion also applies to the degree-zero term, proving the assertion about the central value.


## 4. The meridian line count in the normal chart

Work in a small collar about \(E\). Let \(E_0=\operatorname{Frac}\mathcal B\) in the normal coordinates of (NB2), and \(K=\mathbb C(z,x)\). By rank \(K/E_0\) is finite separable. For a generic real point, every field conjugate \((z',x')\) can be used in complex coordinates \((s',b')\) with \(z'=\cos s',\ x'=\cos b'\). As in [NP §2](geo_poles.md), preservation of the invariant functions and their gradient Gram matrices makes this a local isometry of the meromorphic metrics off the exceptional loci. The covector \(\alpha=ds'\) is unit for the complex bilinear cometric. Its projective direction is algebraic, since that direction is the one of \(dz'\).

Write \(N\) for the number of distinct conjugates of this projective line. Sections 3–4 of NP apply with these changes.

* The real analytic separating tuple and nonperiodicity give generic frequency lattice rank two by FL. Finite Galois invariants on that lattice give the two homogeneous even first integrals of degrees two and at most six. Their coefficients are rational in the invariant field in any two independent invariant coordinates. The argument uses only the field property for differentiation by the gradient Gram matrix, independent of the coordinates used for \(K\).
* If both integrals were constant at unit energy, the generic frequency list would be fixed. At a regular interior point of a normal meridian, all derivatives in the initial state of the measured signals would then be bounded uniformly in time. The inverse from two short position samples gives the same for the full \(2\pi j\)-return jets at that point. The first nonzero return coefficient of Section 3 grows linearly with the iterate count, impossible. Thus a nonscalar integral exists.
* Subtract a multiple of \(H^{m/2}\) at its meridian value as in NP, where \(m\le6\) is its even degree and \(H\) the kinetic Hamiltonian. By Section 3 the leading angular power \(T^kP^{m-k}\) has constant nonzero coefficient. The second mirror sends \(b,T\) to \(-b,-T\) and fixes \(s,P\), making \(k\ge2\) even. Counting roots as in (NP4) gives \(N\le3\).

For a generic conjugate the germ identity of (NP6) now becomes
\[
              f(\exp_q(t\alpha^\sharp))
                          =F_f(\cos(s'+t),x'),                  \tag{NB5}
\]
where \(F_f\in\mathbb C(x)[z]\) is given by (NB2). The identities follow by analytic continuation of the rational formulas. In particular no full real normal parametrization away from the collar has been assumed. When \(\alpha\) is real, the left side is real on real \(t\) for real \(f\). Some such signal is nonconstant, since the coordinates have full rank at the generic point. Comparing coefficients of any nonzero opposite-frequency pair gives \(\operatorname{Im}s'=0\).

Take the invariant expression \(\rho\) equal to the squared norm, in an equivariant Euclidean embedding from the algebra, of the infinitesimal circle generator fixing the orbits over \(E\). It vanishes exactly on the mirror \(E\), including its vertices, because the other mirror has a different stabilizer. The function belongs to the invariant algebra by differentiation of the finite-dimensional angular action. In particular \(F_\rho(1,x')=0\) identically. Hence any real conjugate trajectory hits \(E\) at time \(-s'\). Generically this is not a vertex since the variable \(x'\) is transcendental over \(\mathbb C\) and some invariant restriction there is a nonconstant polynomial of \(x'\). The signal is even about that crossing for every invariant. By orbit separation and freeness off the mirrors, a geodesic through a nonvertex point with this symmetry must be normal to \(E\): the reversed points are related by the first mirror on a small arc, and differentiating gives the normal direction. The alternative of a geodesic in the mirror is impossible for an interior start.

In a sufficiently small collar off \(E\) this normal congruence is single-valued as projective directions. Indeed every such geodesic belongs to the compact central family by NB1. That family meets \(E\) exactly at \(s=0,\pi\), so the images of the remaining compact subintervals of \(s\) stay a positive distance away. Near the second crossing use (NB1) to write the corresponding arc in the original tubular coordinates. Thus at a generic point in this collar the only real conjugate line is the original normal line. This proves \(N=1\) or \(3\), by complex conjugation.

## 5. Excluding three lines at the exceptional circle

If \(N=3\), the nonzero integral just obtained is a square as in [NP §6](geo_poles.md), after constant normalization. Its real analytic cubic root in the whole collar has form
\[
                     I=T(P^2+B(s,b)PT+C(s,b)T^2).
\]
The two extra lines cannot ever coincide with the radial line there. Reflection in \(E\) sends \(s,P\) to \(-s,-P\) and fixes \(b,T\), so \(B(0,b)=0\). The value \(C(0,b)=C_0\) is constant since \(E\) is itself a geodesic and its unit tangent covectors have fixed \(T=R,\ P=0\). The normalization of the cubic root is fixed by its leading coefficient, so the cubic Poisson equation follows by cancellation as in NP.

Write \(D_0=R^{-2}\). We have \(C_0\ne D_0\). Otherwise the holomorphic cubic symbol of \(I\) as in NP §6 would vanish all along \(E\), hence identically on the connected collar. At a generic nearby point both nonradial directions would then be null, contrary to their unit representatives. Thus at a point on \(E\) the limiting normalized alternate covectors are bounded and satisfy
\[
                T^2=(D_0-C_0)^{-1},\qquad
                P^2=-C_0/(D_0-C_0).                             \tag{NB6}
\]
In particular \(T\ne0\). Both right sides are constant. The case \(C_0<0\) is impossible by the absence of real extra directions in the neighboring collar. When \(C_0=0\) both alternate lines are tangent to \(E\) there, and a separate argument is needed below.

Choose a generic point of \(E\) and a limiting covector in (NB6). The analytic signal of at least one invariant along that complex direction is nonconstant, since some restriction \(f(0,b)\) has nonzero derivative at a generic \(b\), the normal derivatives vanish by the first reflection and \(T\ne0\). All opposite-frequency coefficients of (NB5) have limits along the approaching generic points: they are fixed finite linear combinations of the analytic time jets at the actual points and bounded covectors. The identities extend as analytic germs on the continued geodesic with the limiting coefficients. At a point where \(T\) is real and \(P\) is purely imaginary, the limiting signal of every real invariant is real on real time, since reflecting the geodesic in \(E\) has the same effect as complex conjugation of its initial vector. In this case the nonconstant real signal forces \(\operatorname{Im}s'\) to stay bounded and tend to zero. Indeed one opposite pair has limiting coefficients of equal nonzero modulus, and their ratio of moduli is \(e^{-2j\operatorname{Im}s'}\).

We next rule out \(C_0>D_0\), when \(T\) would be purely imaginary. The two nonradial roots there are distinct, so on a small simply connected neighborhood of any arc of \(E\) each chosen sign of one line extends analytically, as does the corresponding closed one-form \(\alpha\). Its primitive \(s'\) on the arc satisfies \(ds'/db=T\), a constant. Choose the additive constant by continuation from a generic conjugate on an adjacent chart. Since \(z'=\cos s'\) is algebraic over \(\mathbb C(z,x)\), it satisfies a polynomial relation with coefficients in \(\mathbb C[z,x]\). Divide out every common factor \(z-1\) before restricting to \(E\). The identity holds on that arc by continuity and gives a nonzero polynomial relation over \(\mathbb C(\cos b)\) for \(\cos(Tb+\delta)\). It follows that \(T\) is real rational: \(e^{i(Tb+\delta)}\) is algebraic over \(\mathbb C(e^{ib})\), so shifting \(b\) by \(2\pi j\) gives only finitely many distinct values at any generic fixed \(b\), by analytic continuation of the cleared relation. This contradicts a purely imaginary nonzero \(T\). Thus \(0\le C_0<D_0\).

First suppose \(C_0=0\). At a generic point of \(E\) a limiting alternate covector is a real unit tangent to \(E\). Its actual geodesic remains in \(E\), so its \(\rho\)-signal is identically zero. We just proved \(\operatorname{Im}s'\to0\) at such a point. Choose a subsequence with \(s'\) convergent modulo \(2\pi\), denote its real limit by \(\delta\), and apply the inverse shifts to the convergent Fourier coefficients of all needed functions. Every \(F_f(1,x')\) then converges to the actual value of \(f\) on \(E\) a time \(-\delta\) along the tangent trajectory. To avoid exceptional values at that endpoint we use the following fixed trigonometric test at \(E\).


Observe that
\[
                   \partial_s^2\rho(0,b)
\]
is the restriction of a **rational contraction given by invariant functions** with denominator strictly positive on the whole real sphere, by the normal-jet proof in Section 2. This denominator is a sum of powers of embedding Gram minors, torus averaged. No extra angular Gram inverse is needed since the normal projection at \(E\) is read directly from \(-(\nabla Z)^2\). At the vertices the same generator still rotates a unit normal plane, and the quadratic leading term stays positive by immersion. Hence the value of the continued normal second derivative at \(x'\) must converge to this positive value at the actual limiting point, by the lifted rational identity on the mirror and the convergent values of all invariant numerator and denominator functions. This contradicts the zero second derivative of the limiting \(\rho\)-signal, proving \(C_0>0\).

For \(0<C_0<D_0\), \(T\) is real nonzero constant up to sign and \(P\ne0\) purely imaginary at the mirror. The alternate line has an analytic continuation near it without coalescence or a null direction. Choose a sign and a primitive \(s'\) on the universal covering of a thin collar, by continuing a generic germ. The restriction to the real line of \(b\)'s has the form \(Tb+\delta\). It is real by the Fourier-coefficient argument above, initially on any regular subarc and therefore everywhere. The analytic continuation can be carried around arbitrarily many turns of the circle because the line and normalized sign are distinct and fixed by the displayed constants at \(s=0\). In particular \(s'\) reaches a multiple of \(2\pi\).

At such a point, take a sequence of generic nearby points on which this primitive gives an actual conjugate coordinate. To justify this choice, on any compact subarc the polynomial identities expressing agreement of the invariant functions with their Laurent meridian formulas hold for the continued germ. Indeed the horizontal coordinate \(z'\) is algebraic over \(E_0\), and the remaining \(x'\) is rational in \(z'\) and the invariants by the following elementary angular-field observation.


**Angular-field observation.** In fact \(K=E_0(z)\). A conjugacy fixing \(z\) can be represented at a generic point as an angular change \((s,b)\mapsto(s,b')\). The cometric equality implies \(\partial_s b'=0\) there, by pairing \(ds\) and \(db'\). Continuing the identities in \(s\) to zero at fixed generic complex angles yields \(f(0,b)=f(0,b')\) for all invariant functions. It already suffices to use a finite sublist with rational recovery of \(\cos b\) in (NB2). Thus \(x=x'\), and separability implies the claim. This observation can also be used whenever a limiting argument in (NB5) chooses a normalized primitive starting at a generic patch.

By this observation \(x'\) is meromorphic near the continued subarc in the initial real-analytic complexification. Evaluate (NB5) at \(t=-s'\) on the generic sequence tending to the selected point of the collar. The inverse shift is now by a multiple of a full period in the limit. Every \(F_f(1,x')\) therefore tends to the actual value of \(f\) at the selected mirror point. The finite coefficient convergence argument applies to each of the finite list of numerator and denominator functions needed for the normal second derivative, which must again tend to the positive value \(\partial_s^2\rho(0,b)\). However the actual limiting second derivative on the alternate geodesic at that point is
\[
                         P^2\,\partial_s^2\rho(0,b) <0 ,
\]
since the gradient of \(\rho\) vanishes on the mirror and its Hessian annihilates tangent directions there. This contradiction eliminates \(N=3\).

## 6. When the meridian line is unique

Suppose \(N=1\). Every conjugate has \(\alpha=\pm ds\) on its generic patch, so its primitive is \(s'=\pm s+\delta\). By the real argument of Section 4, \(s'\) is real at generic real points and the shifted trajectory hits \(E\). By NB1 every normal geodesic hits \(E\) precisely at integer multiples of \(\pi\). Thus \(\delta\in\pi\mathbb Z\), so \(z^2\in E_0\). The involution \((s,b)\mapsto(\pi-s,b+\pi)\) sends \((z,x)\mapsto(-z,-x)\) and fixes every \(f\) by (NB1). Since \(K=E_0(z)\), the invariant field is exactly
\[
                          E_0=\mathbb C(z^2,zx).
\]
In particular \(x^2\in E_0\), and off \(z=0\) the angular variable \(x\) can be read as \(zx/z\) after adjoining only the choice of sign for \(z\).

The following consequence is useful. On any complexified base geodesic germ near an ordinary point, every invariant expression has finite derivative-Hankel rank by meromorphic continuation of the jets. Hence \(z^2,zx,x^2\), as rational functions of invariants, continue meromorphically in the affine parameter when the chosen initial denominators do not vanish identically. The entire argument is an identity of complex jets for fixed positive-spacing data. It neither assumes a complex global geodesic flow nor varies the spacing.

## 7. Consequence for angular poles

On the regular meridian cylinder \(D(s,b)\) is rational in \(z,x\). Let \(y=e^{ib}\). Consider a moving finite nonzero angular pole \(b=b_*(s)\) over a generic \(s\) away from \(z=0\), with \(x\ne\pm1\). The proof of [NP §9](geo_poles.md) applies unchanged using the meromorphic observable \(zx\in E_0\) in place of \(x\). Indeed on the arc \(b-b_*(s)=\tau^2\) the times and meridian displacements have order at least \(m+2\), with the time of exact order \(m+2\), whereas \(zx\) varies to order two because of its nonzero angular derivative at the pole. Thus \(D\) has no moving finite angular poles. If the divisor lies at a fixed angular value, including \(x=\pm1\), a separate extension across complex angular values is needed. We supply it below from the measured signals.

A finite rational function of \(s,b\) in this argument means rational in \(z,x\), including the denominators from (NB2). For any fixed \(b\), a possible fixed angular pole of an invariant \(f\) comes from a meridian Fourier coefficient. Those coefficients are rational in \(x\) and have no real pole. This alone does not exclude complex poles. The following lemma treats the metric and the invariants simultaneously.


**Lemma NB2.** Every invariant function belongs to \(\mathbb C[z,x]\). The rational metric coefficient \(D\) has no finite nonzero angular poles and is independent of \(b\).

Suppose first \(D\) has a fixed pole \(y=y_*\ne0,\infty\). Positivity and smoothness throughout a real initial collar exclude \(y_*\) on the unit circle. In particular \(x\ne\pm1\). The argument just made for moving poles also works with constant \(b_*\). Indeed \(x=\cos b\) has nonzero derivative there, and the trajectory construction of NP §9 has even simpler equations when \(b_*'=0\). The invariant denominator for \(zx\) may itself have a pole or zero along this divisor. In either case it is a fixed integral power of the local defining coordinate times a nonvanishing meromorphic unit at a generic point. It is therefore nonzero at the regular nearby starting point on the transverse arc. This proves the no-pole assertion. Consequently \(D\in\mathbb C(z)[y^{\pm1}]\), with the only possible polar sets in the meridian variable \(z\).

The coefficients of this last Laurent polynomial are holomorphic near \(s=0\) and its value there is \(R^{-2}\) as a Laurent polynomial. Indeed one may recover the finite list of coefficients by interpolation in a fixed finite set of distinct real angles where the chosen rational formula agrees with the real expression on the initial collar. Thus for any fixed nonzero finite complex \(y_*\) there is a small \(s_*\) with \(D(s_*,y_*)\ne0\) and holomorphic coefficients in a complex neighborhood. If an invariant \(f\in\mathbb C(x)[z]\) had an angular pole there, choose \(s_*\) additionally avoiding its finitely many leading-coefficient zeros. The analytic geodesic initial problem at this point with nonzero angular velocity has a solution transverse to that divisor. Start its measured signal at a nearby regular time. The meromorphically continued finite Hankel identities give an entire signal at such a start. But its continuation on the local geodesic has a pole at the crossing, impossible. Hence \(f\in\mathbb C[z,x]\), since every finite complex \(x\) has preimages in the angular exponential cylinder.

Finally use [GP](../dcet21/geo_final_polar.md) to exclude positive Laurent degrees of \(D\) at \(y=0,\infty\). Its proof uses only two independent angular Laurent polynomials with their gradient entries and the geodesic polar form \(ds^2+D^{-1}db^2\). All of these hypotheses hold on the collar even though \(E\) is a circle instead of a point. Explicitly, a pole of order \(m>0\) at infinity would give \(D\sim y^m d(s)\). Scaling \(y=\epsilon^{-1}Y,\ T=\epsilon^{m/2}U,\ t=\epsilon^{m/2}\tau\) freezes \(s=s_0\) at a generic point. With \(Y(0)=U(0)=1\) the angular solution limits to
\[
                        Y=(1-i m d(s_0)\tau/2)^{-2/m}.
\]
The leading positive angular term \(a(s)y^l\) of any real invariant depending on \(b\), after multiplication by \(\epsilon^l\), gives the non-entire germ \(a(s_0)Y^l\), impossible by finite Hankel rank. Reflection treats zero. This proves NB2.

## 8. Conclusion

Thus \(\partial_b\) is a nonzero local Killing field of the reflected metric on the collar. The analytic continuation theorem for local isometries of complete simply connected real analytic manifolds, as used in [ASR, case 4](../dcet21/audit_spherical.md), extends each small local angular translation to a global isometry of the sphere. The resulting isometry group is infinite. Apply ASR, case 3. The standard round metric it gives has a periodic reflected geodesic flow, contradicting the nonperiodic assumption.

**Theorem NB.** The exceptional bigon in Alternative 2 of FL cannot occur in the high-rank comparison with a complete gradient embedding cutoff. Together with [NP](geo_poles.md), this excludes every nonperiodic reflected flow for the two-torus actions on \(S^4\) and \(\mathbb{CP}^2\) under those assumptions. In the triangle even the periodic case has to be round by the antipodal argument of [GW §8](../dcet21/geo_weight.md). The periodic bigon requires a separate argument.

All restrictions here concern exact all-order observations with an infinite common time set and uniform jumps, or with a finite list whose rational rank exceeds the proposed dimension. Neither the complex-time calculations of the scalar identities nor the return-map limit changes the prescribed positive spacing.
