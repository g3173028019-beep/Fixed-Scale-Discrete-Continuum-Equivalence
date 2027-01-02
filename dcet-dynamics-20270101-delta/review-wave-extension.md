# Analytic returns, first spherical modes and the finite quotient

This review concerns [WE, WR and WP](wave-extension.md), including the use of WE and WR in [HS §7](higher-sphere.md). The implications hold under their stated inputs. Below I detail the analytic qualification, the geometric endgame and a separate result for smooth metrics with a torus-normalized finite invariant space. The latter result is about the invariant spectrum; it does not replace the full-spectrum input to WR.

## 1. The analytic return

The external statement used by WE is the first sentence of [Deleporte, Proposition 6.1, p. 51](https://arxiv.org/pdf/2306.15382#page=51), with generator an analytic self-adjoint order-one pseudodifferential operator on a compact analytic manifold. It gives the propagator as an analytic Fourier integral operator on the flow graph at every fixed real time. Use the diagonal reduction and formal left symbol of [Propositions 4.14–4.15, p. 31](https://arxiv.org/pdf/2306.15382#page=31), the formal elliptic inverse of [Proposition 4.16, p. 35](https://arxiv.org/pdf/2306.15382#page=35) and the realization in [Proposition 3.5, p. 13](https://arxiv.org/pdf/2306.15382#page=13). The proof printed around equation (16) has a notational omission if read as an ordinary differential equation: differentiating \(R=U_0 e^{-isQ}\) gives \(R'=(U'_0-iU_0Q)V_0 R\) modulo the analytic remainder, with \(V_0\) an inverse of \(U_0\). The final \(R\) belongs on the right. Section 5 below gives an independent route around this propagator input at common prime period.

**Square root.** The cylinder construction in WE is local. In analytic coordinate charts on \(M\times\mathbb R\), construct a two-sided analytic elliptic parametrix for \(A-\partial_s^2\), \(A=-\Delta+q^2>0\), by the homogeneous inverse symbol recursion. Applied in the two kernel variables, the sum of the elliptic operators is elliptic on the product. The local Green kernel minus the parametrix has an analytic source for that sum, so is jointly analytic by analytic elliptic regularity. The density convention can be fixed using the analytic volume density, in which both differential expressions are self-adjoint.

For restriction to both zero heights, the \(j\)-th left-symbol coefficient, of degree \(-2-j\) in \((\xi,\tau)\), is integrable in the normal momentum \(\tau\) for \(\xi\ne0\). Its integral is analytic of degree \(-1-j\) in \(\xi\) and satisfies the same factorial bound with a changed constant. If activation of term \(j\) requires full momentum magnitude at least \(R(j+1)\), the integral of its absolute majorant is at most
\[
    C^{j+1}j!\,\max\{|\xi|,R(j+1)\}^{-1-j}
\]
after enlarging \(C\), by splitting at \(|\tau|=\max\{|\xi|,R(j+1)\}\). In the first region use the activation condition as well as the tangential lower bound. Terms where the normal and tangential activations can differ have \(j+1\gtrsim|\xi|\). Taking \(R\) large gives exponential decay of the tail also on smaller complex base neighborhoods. Thus its inverse Fourier transform is analytic. For distributional restriction, tangential testing gives arbitrary polynomial decay there by integration by parts on compact subcharts, with the normal momentum then integrable. The cylinder Green function is \(e^{-|s-s'|\sqrt A}/(2\sqrt A)\) by the scalar mode equation. Its restriction gives the actual inverse square root divided by two. Applying \(2A\) proves the analytic order-one assertion with principal symbol \(|\xi|_g\).

**The finite group.** Put \(D=e^{-2\pi i\sqrt A}-\sigma I\), and let \(\Pi\) average the effective group action. At a point of trivial stabilizer an open ball is disjoint from all its nontrivial translates. In this ball the identity term of \(D\Pi=0\) is cancelled by terms whose kernels are analytic off the diagonal. Thus the classical total symbol vanishes to all orders there and on the entire manifold by continuity and density. In the analytic calculus these are the homogeneous coefficients of the same formal left symbol. Its vanishing gives analytic regularization. This does not require commuting the finite group with any torus.

There is a useful safeguard concerning the meaning of an analytic remainder. For the frequency bound it suffices that \(D\) send each \(L^2\) input to a real-analytic output. Indeed for each such input \(u\), local Cauchy estimates on finitely many charts imply \(\|A^N Du\|_2\le C_u^{N+1}(2N)!\). The operators \(A^N D\) are bounded on \(L^2\) for fixed \(N\) by smooth regularization. The closed sets
\[
    \{u:\|A^N Du\|_2\le k^{N+1}(2N)!\ \text{for all }N\},\qquad k\ge1,
\]
cover \(L^2\). One contains a ball by Baire. Subtract its center and rescale to obtain uniform bounds \(C^{N+1}(2N)!\) on the unit ball. Testing on a frequency \(\rho\) and taking \(N\) a sufficiently small fixed multiple of \(\rho\) gives (WE2). Thus the conclusion is independent of whether one first formulates the analytic symbol equivalence in terms of joint kernels or analytic output spaces.

## 2. Fixed-point comparison and the spectral conclusion

The shift from \(\sqrt L\) to \(P=\sqrt{L+q^2}\) is \(O(l^{-1})\), so [EC](sphere2.md) identifies whole large clusters without ambiguity. The exponential estimate and \(s_0=(d-1)/2\) give \(\sigma=e^{-2\pi i s_0}\), and inversion of the phase on the small interval about each cluster center has a uniform Lipschitz bound. Exact torus character equality is used to pair by weight before summing. The differentiated heat-pair estimate \(O_j((1+l)^{2j+1} e^{-c l})\) suffices for continuity in the rotation at every Taylor order by polynomial counting.

The change \(x=\sqrt t(I-R)^{-1}v\) at a fixed isolated point has the second argument \(\sqrt t((I-R)^{-1}-I)v\). The leading distance term is \(t|v|^2\). There are no angular denominators in the higher Taylor amplitudes other than those in \((I-R)^{-1}\) and its determinant. At fixed rotation one can localize the expansion to a growing small power of \(1/t\) in \(v\), using Gaussian tails outside. Odd polynomial terms integrate to zero. This gives (WE3) and also the rational version of §6 of WE. Every nonzero character comes paired with its opposite in a real tangent rotation block. For generic angles the fixed set is exactly the torus fixed set. In the rational argument reduced binomial divisors meeting the real torus would give an unbounded function along that torus. A generic real exponential line makes the remaining polynomial decay in both directions because of the reciprocal determinant of every **positive-dimensional** tangent space. In this extension one should explicitly assume positive-dimensional manifolds. An isolated zero-dimensional component is a finite spectral summand and is not covered by this vanishing argument.

The cosine-trace proof then uses only finitely many unpaired terms and a normally convergent paired series on a horizontal strip. The factor \(j!\) relating the \(2j\)-th cosine derivative to the heat Taylor coefficient is correct, with signs \((-1)^j\) on both sides. Vanishing of all Taylor coefficients suffices precisely because the paired cosine difference is holomorphic through the origin. Distributional Fourier transformation matches each positive frequency with its torus character. Positivity of the shifts then identifies them from the ground modes.

## 3. WR and the last step of HS

The meridian argument in §5 of WE is sufficient before any polar map has been shown globally smooth or one-to-one. Choose just one pole \(p\) with the degree bound. The common half-turn fixes only the poles and reverses all geodesics from \(p\). Periodicity makes their time-\(\pi\) endpoints fixed points and connectedness gives one common endpoint. The expansion
\[
       f(\gamma_v(s))=a+c\cos s+df_p(v)\sin s
\]
has \(a,c\) independent of \(v\) by evaluating at the common endpoints. The signed convention \(L=-\Delta\) gives \(Lf(p)=dc\) by tracing the second derivative over an orthonormal frame. Since the eigenvalue is \(d\), \(a=0\). In particular the linear map \(E_d\to\mathbb R\oplus T_p^*M\), \(f\mapsto(f(p),df_p)\), is injective by surjectivity of \(\exp_p\) and therefore an isomorphism by the exact multiplicity. This also rules out coincident endpoints.

The resulting vector of eigenfunctions maps onto \(S^d\) by the meridian formulas and has squared norm one. Its energy density in the trace convention is identically \(d\). The absolute Jacobian is at most one by arithmetic-geometric mean on the squared singular values. Surjectivity and equality of volumes force equality everywhere, even if the map had initially been allowed critical points. Completeness and simple connectedness of the target give a global isometry. No orthogonality of the selected basis in the global \(L^2\) inner product is required. In fact one needs only \(\dim E_d\ge d+1\) and \(\operatorname{Vol}_g\le\operatorname{Vol}_{\rm rd}\) at this step.

For [HS §7](higher-sphere.md), the order-\(Y^{-n}\) coefficient of the positive Laplacian is \(n^2+Qn\). With \(Y=e^{is}\), one has \(\partial_sY^{-n}=-inY^{-n}\) and \(\tfrac12\partial_s\log\det G=iQ+O(Y)\). Thus the resulting frequency is \(|n+Q/2|\), giving phase \((-1)^Q\) even for negative \(n\). This calculation requires boundedness of the angular logarithmic derivatives at generic direction, supplied by the nonzero leading determinant there, and angular coefficients of order \(O(Y^2)\). After WE fixes \(Q=d-1\) the first-band signals are real finite Laurent polynomials, so nonzero nonconstant signals have generic degree \(n\ge1\). The equation forces \(n=1\), and the missing higher Fourier coefficients vanish at every direction by continuity. Consequently the meridian-only form of WR applies. This check starts with the geometric and arithmetic conclusions of HS §§1–6 and the full finite-group invariant-space identification, without re-proving those steps.

## 4. Projective checks

For WP the point-hyperplane distance argument uses the half-period bound for minimizing geodesics, with two reversals forcing equality at a minimizing normal. For every outgoing direction at the coordinate point the endpoint is in the fixed set of the same involution at time \(\pi\). Connectedness excludes switching to the isolated point. The initial unit sphere maps injectively and immersively into the unit normal bundle by geodesic flow. Their dimensions are \(2m-1\), and connectedness gives surjectivity. The phase vector gives a nonzero vector in the kernel of the endpoint projection, which is one-dimensional by the circle normal fibers.

For a normal coordinate plane on a projective axis, the scalar Jacobi transfer times plane holonomy over a full period is identity. The meridian reversal acts negatively at the first pole and positively on this normal plane at the other pole. Hence the holonomy is minus identity. The meridian has no interior normal zero: there is none before the opposite point by minimization, none there by the computed endpoint kernel, and reversal about that point transfers the remaining question to the earlier half with reversed endpoint data. In the tangential transverse line the one zero at the opposite point is simple. These zero counts are constant on the connected unit tangent bundle by simplicity and the fixed endpoint data. They give the respective constant equatorial curvatures \(1/4\) and \(1\).

The connection integral needs its integer lift, as noted in WP. Rotational momentum never vanishes along a nonmeridian, whose winding is the equator's winding by connectedness on each sign component. Hence these curves are embedded. Smooth variation of the geodesic and the embedded collar give continuity of the left-disk integral. The negative holonomy restricts its value to odd multiples of \(\pi\). Taking the reversed curve gives the complementary disk, so the common integral is half the total curvature of the plane bundle. The normalized affine frame on that hemisphere is defined everywhere on the closed disk. Its equatorial connection coefficient is constant by the rotation, and equality of the integrals determines that coefficient exactly. This supplies the claimed equivariant two-jet comparison in Fermi coordinates. The clean-intersection argument of [WM](review-wave.md) then uses \(2dr\) transverse variables for \(r\) short steps, cancelling \((2\pi h)^{-dr}\) in dimension \(d=2m\).

The reference projective metric scale gives eigenvalues \(l(l+m)\), since the circle-invariant spherical harmonics have degree \(2l\) before metric multiplication by four. In the matrix reconstruction \(-\operatorname{Hess}_p f(v,v)=v^*Bv\) has real trace \(2\operatorname{tr}B\). The resulting Hermitian matrix is trace-free by the eigenvalue equation. The off-diagonal pair produces exactly the sine term. The trace-free Hermitian projection multiplied by \(\sqrt2\) has tangent norm squared \(4|V|^2\) on horizontal vectors and constant squared radius \(2m/(m+1)\). Hence the energy density is \(2m\), as required for the same volume comparison. The projective conclusion has the extra meridian hypothesis stated in WP.

## 5. A cosine proof avoiding the propagator theorem and analytic square root

Here is a backup for the exact exponential step. It uses the local analytic FIO calculus in §4 of Deleporte, including analytic stationary phase, but neither the global propagator theorem in §6 nor analytic functional calculus for a square root. It applies to the scalar return in WE1 and WP, on connected analytic manifolds of positive even dimension.

Let \(A=-\Delta+q^2\) and \(C(t)=\cos(t\sqrt A)\). If the homogeneous geodesic flow returns identically at \(T_0>0\), then \(C(T_0)\) is an analytic pseudodifferential operator. If the half-wave acts by a scalar \(\sigma\) on finite-group invariants at that time, the cosine defect \(C(T_0)-\operatorname{Re}(\sigma) I\) is analytically regularizing. When \(\sigma=\pm1\), this gives the exponential half-wave estimate directly since
\[
       |e^{-iT_0\rho}-\sigma|^2
            =2|\cos(T_0\rho)-\sigma|.
\]
In WE the smooth principal-symbol or cluster comparison first forces \(\sigma=-1\), since the invariant subspace has infinitely many eigenvalues (arbitrary smooth test functions on a free ball can be averaged). In WP the smooth equatorial symbol gives the sign as in its proof. The same observation applies whenever a real sign is already given.

### 5.1. Short-time kernel

Write \(X=\exp_y^{-1}x\), \(r=|X|\), and \(J(X,y)>0\) for the volume density in geodesic normal coordinates relative to Euclidean tangent volume, with \(J(0,y)=1\). Put
\[
 \beta=(1-d)/2,\quad R_\gamma(s)=s_+^\gamma/\Gamma(\gamma+1),
               \qquad c_d=\Gamma(3/2)/\pi^{d/2},
\]
continuing the distributions by differentiation, \(R_\gamma'=R_{\gamma-1}\). For \(0<t<t_0\) sufficiently small the kernel of \(\sin(t\sqrt A)/\sqrt A\) equals
\[
    c_d\sum_{j\ge0}u_j(X,y)R_{\beta+j}(t^2-r^2),\qquad
    u_0=J^{-1/2},\qquad
    u_j=-\frac{J^{-1/2}}4\int_0^1 v^{j-1}
                   (J^{1/2} A_x u_{j-1})(vX,y)\,dv .            \tag{CW1}
\]
It is zero outside the small normal neighborhood. Indeed, applying \(\partial_t^2+A_x\) to one summand gives the term \((A_xu_j)R_{\beta+j}\) and the coefficient
\[
      4\left(j+r\partial_r+\tfrac12 r\partial_r\log J\right)u_j
\]
at \(R_{\beta+j-1}\), by \(sR_{\gamma-1}=\gamma R_\gamma\). The recurrence cancels these. The leading normalization follows from
\(\int_{\mathbb R^d}R_\beta(1-|z|^2)\,dz=\pi^{d/2}/\Gamma(3/2)\),
by the beta integral and continuation across the regular unit sphere. Substitution \(X=tz\) gives initial value zero and derivative the identity, the \(j\)-th term scaling by \(t^{2j+1}\) on testing. Uniqueness follows mode by mode.

For convergence, take complex normal coordinate neighborhoods with \(X\) in a ball about zero and complex base \(y\) in a fixed smaller chart. For a bound on \(u_j\), nest \(j\) balls in \(X\) over a fixed radius loss. Each \(A_x\) costs at most \(C j^2\) by Cauchy estimates and the coefficients are uniformly bounded after shrinking once. The integrations and the normalization each have a uniform constant besides the successive factors \(1/i\), \(1\le i\le j\). The substitutions \(X\mapsto vX\) preserve every ball. Consequently \(\|u_j\|\le C^{j+1} j^{2j}/j!\le C_1^{j+1}j!\) on the smaller sets. Since the dimension is even, \(\beta\) is nonintegral. One can factor out \(R_\beta\) in (CW1), leaving an analytic power series in \(t^2-r^2\) by the gamma denominator. The cosine kernel, obtained by differentiating in \(t\), likewise has the factor \(R_{\beta-1}\) and an analytic amplitude. This justifies distributional differentiation, the initial testing argument and the support statement for small times. All radii are uniform by compactness.

For fixed small \(t>0\), near \(r=t\) the last distribution is an analytic conormal kernel with phase \(\tau(t^2-r^2)\) on the two half-rays of \(\tau\). Indeed the transform of \(R_{\beta-1}\) is a fixed phase times \(|\tau|^{-\beta}\) on either ray by the elementary Laplace integral and continuation. Low frequencies are analytic. If a positive complex phase is used, locally deform the ray by \(\tau\mapsto\tau+i\varepsilon|\tau|(t^2-r^2)\); the resulting imaginary part of the phase is \(\varepsilon|\tau|(t^2-r^2)^2\), and the homogeneous power has its analytic branch on each deformed sector. Equivalently this is the boundary-value representation with small positive damping and analytic continuation of the homogeneous amplitude. The two real canonical graphs are the geodesic maps at times \(t\) and \(-t\), by the first variation of the distance inside the injectivity radius. Away from the distance sphere the kernel is analytic.

### 5.2. Two coprime subdivisions

Use the analytic composition and parameter elimination of [Deleporte, Propositions 4.7–4.9](https://arxiv.org/pdf/2306.15382#page=26), the analytic wavefront containment of [Proposition 4.24](https://arxiv.org/pdf/2306.15382#page=41), and the diagonal reduction of §1. In the kernel composition there are no zero-component conormal covectors, since both endpoints of a distance-sphere conormal have the same nonzero length. The stationary matching at each intermediate point equates the two cotangent vectors there, so all the step lengths in momentum agree as well. Composition on a chosen sequence of signs is transverse because all relations are graphs of diffeomorphisms. The base of integration is compact. These observations justify the usual local composition on analytic wavefront neighborhoods: only the finitely many matched paths over a given direction can contribute there, and nonmatching relations are microlocally analytic. One need not cut the *base* kernel by nonanalytic partitions and then suppose the cut errors analytic.

Let \(N\) be large and odd, and use the Chebyshev polynomial \(T_N\). The exact spectral identity
\[
                       C(T_0)=T_N(C(T_0/N))
\]
expresses the left side by odd powers of the short cosine kernel, all of exponents at most \(N\). The signed analytic wavefront relation is therefore contained in the union of graphs at times \(jT_0/N\) with \(|j|\le N\) and \(j\) odd. Near the diagonal cotangent relation, when the prime period is \(T_0\), only \(j=\pm N\) contribute, from the two constant-sign paths of length \(N\). There the kernel is microlocally analytic pseudodifferential, with a formal analytic total symbol. Oddness excludes the zero-time mixed term.

Repeat with a coprime large odd \(M\). A point common to the two graph unions must have its source covector fixed by time \((j/N-k/M)T_0\). At prime period this forces \(j/N-k/M\in\mathbb Z\), whence \(N\mid j\) and \(M\mid k\). Thus the full analytic wavefront relation is diagonal. The same argument works without prime period if \(N,M\) are distinct sufficiently large odd primes. The isotropy orders of the circle flow on the unit cosphere are bounded since the generating vector field is nowhere zero on that compact space. A finite flow-box cover gives a uniform positive lower bound for a nonzero period. Multiplying the rational difference by the isotropy order then gives the same divisibility conclusion.

Apply this result to \(C(T_0)-\operatorname{Re}(\sigma)I\). The nonidentity translates are analytic near the diagonal on the free locus, and the invariant average kills the defect. Every homogeneous symbol coefficient is therefore zero, first on that locus and then everywhere. With no off-diagonal analytic wavefront left, the formal analytic zero-symbol conclusion and §1 yield the desired exponential bound. This proof uses analyticity of the local metric coefficients, compactness, and the local analytic microlocal calculus only.

## 6. A smooth invariant-spectrum theorem for the polar problem

Here is a second route for HS, independent of **all** the analytic wave propagation in WE and §5 above. It uses the smooth character theorem [EC](sphere2.md), its equatorial two-jet computation, and the pointwise stationary phase comparison in [WM](review-wave.md). It needs the torus stability of the reached invariant space available in HS, unlike the full-spectrum theorem WE.

**Theorem WQ.** Let a smooth metric on the standard torus sphere \(S^{2m}\), \(m\ge1\), have common prime geodesic length \(2\pi\). Suppose a finite group \(\Gamma\) of isometries centralizes the coordinate torus and the scalar return (WE1) holds on its invariant functions. Then \(q=(d-1)/2\), \(\sigma=-1\), and the exact **invariant** torus spectrum equals that for a corresponding finite group on the unit round sphere. The correspondence is described below, and includes every low energy.

It suffices that the invariant space be torus stable. Indeed invariant smooth functions separate different finite orbits. A torus element must therefore carry orbits of \(\Gamma\) to orbits of \(\Gamma\), applying also its inverse. Conjugating a group element by a rotation gives an isometry which at each point agrees with some group element. One of these finitely many closed equalities has interior, hence is global by isometric uniqueness. The connected torus normalizing this finite effective group centralizes it.

### 6.1. The possible pole exchange

A pole-fixing isometry commuting with the torus is itself a torus rotation, since its orthogonal derivative centralizes independent rotations on the tangent planes. The derivative and value determine the isometry. Write \(\Gamma_0=\Gamma\cap T\), of index at most two. A pole exchanger commutes with the rotations and preserves each axial sphere and its sole geodesic parallel, as in EC §2. It acts on that equator by translation of its angular coordinate. Divide out the torus element giving all these translations to get a pole exchanger \(J\) fixing every axial equator pointwise. Then \(J^2\) fixes the poles and hence belongs to \(T\). It fixes each equator pointwise, so \(J^2=I\).

In polar distance \(s\) from the first pole \(p\), the second distance is \(\pi-s\) by the minimizing meridians. Thus \(J\) reverses \(s\). Each of the axial equators is at \(s=\pi/2\), since \(J\) fixes it. For each pair \(i,j\) the corresponding coordinate four-sphere is preserved. Its middle section \(s=\pi/2\) is an equivariant three-sphere by the polar map at the first pole. The induced involution on its quotient by the two rotations is an interval homeomorphism fixing both ends, hence is the identity. On the open interval \(J\) therefore acts on the fibers by torus translations of order dividing two, constant by connectedness. At the two ends these translations fix the respective circles pointwise, forcing both phases to be trivial. This proves pointwise fixation of every such middle three-sphere.

Consequently at any axial equator the derivative of \(J\) fixes the whole tangent space of the middle hypersurface: the axial tangent and each of the other coordinate normal planes are covered by the preceding argument. For \(m=1\) the axial tangent suffices. On the radial normal the sign is negative. Since \(J\) restricts to an isometry of the connected middle hypersurface, it is the identity there by its value and derivative at one point. Normal geodesics give
\[
                       J(s,v)=(\pi-s,v).
\]
In particular the group action in the equatorial tubes is represented by the same rotations and the same equatorial reflection \(J_0(x_0,x')=(-x_0,x')\) in the round model. One need not assume a linear direction transfer at the opposite pole. The correspondence \(\gamma=R_\alpha J^\epsilon\mapsto R_\alpha J_0^\epsilon\) gives the stated finite group \(\Gamma_{\rm rd}\).

### 6.2. High characters including the reflection

The ordinary high cluster characters and \(O(l^{-1})\) width follow from EC. For the reflection, let
\[
                B_l(\theta)=\operatorname{Tr}(R_\theta J|_{\mathcal C_l})
\]
on the full \(l\)-th cluster, and use \(B_l^0\) for the reference. The difference is a Laurent polynomial with integer coefficients, since \(J^2=I\) and \(J\) commutes with the torus. Its absolute value on the torus is polynomially bounded by cluster counts. We claim \(B_l-B_l^0=O_\theta(l^{-1})\) at every \(\theta\) for which \(R_{2\theta}\) generates a dense subgroup.

Indeed any fixed point of \(R_\theta J\) on the manifold of oriented geodesics is fixed by its square, hence by the torus. These are precisely the axial equators with both orientations, all fixed by \(J\). The invariant vectors in the tangent of the geodesic quotient vanish by the same square argument and isolation of the torus fixed points. The displacement operator used in WM §3 is thus nonsingular transversely. In the tubular normal exponential identifications of EC §2 the two actions agree: \(J\) fixes each equator pointwise and its normal action is the sign change in the radial line and identity on every other normal plane. The two kinetic Hamiltonians have identical two-jets along the tangential covectors in those tubes.

To make the interpolation precise, use the cardinal cutoff of WM §6 with order \(N>d+1\), centering the annulus at \(l+(d-1)/2\). It has value one to order \(N\) at zero and zeros of order \(N\) at the other integer offsets. The \(O(l^{-1})\) frequency errors of EC cost \(O(l^{d-N})\) in the trace, by the \(O(l^d)\) count on the active annulus. The time cutoff is smooth and compactly supported, so use enough short steps for its whole time support. At the chosen rotation the rotated closing equations on the unit cosphere have just the above critical circles and their discrete time translates. As in WM, the Hessian kernel consists only of time translation on the geodesic. The \(2dr\) transverse variables cancel the normalization for \(r\) short steps. Critical values, Hessians and leading transport coincide by the two-jet and action comparison, with zero subprincipal symbol on half-densities. Thus the stationary phase leading integrals cancel and the claimed \(O_\theta(l^{-1})\) estimate follows. Lemma WM gives equality of \(B_l,B_l^0\) for all large \(l\).

Averaging these characters and the ordinary ones over the two corresponding finite groups now matches high invariant cluster characters. Because the invariant subspace is infinite dimensional, (WE1) and the \(O(l^{-1})\) widths force \(\sigma=-1\), and every high **invariant** frequency of \(P=\sqrt{L+q^2}\) equals its center exactly. Only these invariant frequencies need coincide at this stage.

### 6.3. Low frequencies by an invariant heat trace

The difference between the invariant heat traces twisted by \(R_\theta\), using the two mass shifts \(q,(d-1)/2\), is therefore a finite sum of exponentials with continuous character coefficients. For generic \(\theta\) each term from an element of the pole-exchanging coset in the finite-group average has no fixed point. Its square generates a dense subgroup of the torus and the poles are exchanged. Such terms have zero small-time expansion. For the other elements one obtains the same isolated-pole rational expressions as in WE §6, with angle shifts from the finite rotations. The possible denominators are products of \(1-\zeta z_i^{\pm1}\), for roots of unity \(\zeta\). Continuity on the compact torus cancels every divisor, and the reciprocal determinants give decay at both ends of a generic real exponential line. Thus all Taylor coefficients of the difference vanish. The finite sum is entire in heat time, so it vanishes identically. The least frequency on both invariant spaces is the constant frequency, giving \(q=(d-1)/2\). This proves WQ using only smooth wave and heat results.

## 7. A differential endgame for HS without the full spectrum

Assume the geometric and spectral inputs reached at the beginning of HS §7. Thus the original smooth torus metric has common prime period \(2\pi\), the polar cometric is \(p_s^2+G^{ab}(s,v)p_a p_b\) with meridian coefficients rational and \(G=O(Y^2)\) at \(Y=e^{is}=0\) in generic directions. The reached space is the finite isometry group invariant space and is torus stable. Its individual eigenvectors are rational in the polar variables with the stated Laurent arithmetic \(n(n+Q)\), and \(L\) does not increase the generic Laurent index. Finite reached spectral sums are stable under multiplication by a measured letter. The band is complete, nonconstant, with gradient algebra of full rank, and the measured eigenfunctions have finite real meridian signals. In particular (WE1) holds with \(q=Q/2>0\). Theorem WQ gives \(Q=d-1\) and the full **invariant** spectrum of the corresponding round quotient.

These inputs suffice for roundness. Analytic propagation is not needed in the remaining argument. Importantly the reasoning uses no closure of arbitrary reached eigenfunctions under multiplication with one another.

### 7.1. Exact bandwidth from signed indices

Let \(\mathcal E_l\) denote the invariant eigenspace of eigenvalue \(l(l+Q)\). The generic Laurent index \(n\) of a nonzero vector in this space is either \(l\) or \(-Q-l\). Write \(\mathcal E_l^-\) for the kernel of the coefficient of \(Y^{-l}\) and \(\mathcal E_l^+\) for its orthogonal complement. Every nonzero vector in each piece has the corresponding signed index. The index of a sum is at most the maximum of the indices. Any spectral projection applied to a finite reached sum cannot increase the index, since on that finite support it is a polynomial in \(L\). This is the point at which the polar Laurent bound matters.

For a real measured eigenfunction \(f\) of generic meridian degree \(n_f\ge0\), multiplication sends each reached eigenvector \(g\) into a finite reached sum. Suppose \(g,h\) belong individually to signed pieces at \(l,l'\) and \(\langle fg,h\rangle\ne0\). Projection of \(fg\) to \(\mathcal E_{l'}\) has index at least \(n(h)\). If \(h\) is in the positive piece, its nonzero pairing requires a nonzero positive component. If it is negative, either possible index suffices. Consequently
\[
             n(h)\le n(fg)=n_f+n(g).
\]
Self-adjointness of multiplication gives the reverse inequality with \(g,h\) exchanged. The signed labels on different levels differ in absolute distance by at least \(|l-l'|\), even on opposite branches. Thus the **entire** measured multiplication has bandwidth
\[
                P_{l'} M_f P_l=0\qquad(|l-l'|> n_f)              \tag{WB1}
\]
on the invariant space, without discarding low levels or proving the absence of the negative branch.

### 7.2. A cubic identity for the first letters

For \(l=1\) as the degree of a measured eigenletter, all nonzero matrix entries of its multiplication connect levels of distance at most one. For \(\lambda,\lambda'\) the corresponding eigenvalues put \(\Delta=\lambda'-\lambda\). The elementary identity
\[
               \Delta\big(\Delta^2-2(\lambda+\lambda')+1-Q^2\big)=0
\]
holds when those indices are equal or adjacent. Therefore the differential operator
\[
    \operatorname{ad}_L^3(M_f)
      -2\left(L\operatorname{ad}_L(M_f)
                         +\operatorname{ad}_L(M_f)L\right)
      +(1-Q^2)\operatorname{ad}_L(M_f)                          \tag{WB2}
\]
vanishes on smooth invariant functions. Here \(\operatorname{ad}_L(B)=[L,B]\). Finite spectral sums suffice by smooth spectral convergence. At a free point extend any smooth germ to an invariant function by taking a cutoff in a small ball disjoint from its nontrivial translates and summing its translates. Thus this local differential operator vanishes everywhere by density of the free locus.

For \(p=|\xi|_g^2\), the degree-three symbol of (WB2) is
\[
                   i\left(H_p^3 f+4pH_p f\right),
\]
since each commutator contributes \(H_p/i\). On unit covectors \(H_p\) generates twice the geodesic time. Thus **along every unit geodesic**
\[
                                f'''+f'=0 .                     \tag{WB3}
\]
This step upgrades degree one on meridians to degree one everywhere. It does not require an Egorov remainder estimate.

### 7.3. Obtaining the height or all transverse coordinates

The ground mode is simple. Since the band is complete and nonconstant, its first positive energy is the least positive invariant energy and includes all its eigenfunctions. If the group fixes the poles, the invariant round model contains the height at degree one. In particular the torus-fixed part at eigenvalue \(d\) is nonzero. The meridian argument of §3 gives \(f=c\cos s+\sin s\,df_p(v)\) without using the multiplicity. For a torus-fixed first mode the differential at \(p\) vanishes, so \(X=\cos s\) is a measured eigenfunction.

Suppose instead that some group element exchanges the poles. In the round invariant spectrum no height survives. The torus-fixed degree-two subspace has dimension exactly \(m\): it consists of the linear combinations of \(X^2,|x_1|^2,\ldots,|x_m|^2\) modulo the radial trace, all fixed even by rotations followed by the reflection. If the complete measured band reaches this quadratic level, a real torus-fixed mode there has on the meridians the form
\[
                           f=a+c(v)\sin^2s .
\]
Indeed the degree is two by its arithmetic, the common torus half-turn makes it even in \(s\), and the pole values agree by the exchange. The coefficient \(c\) is the restriction of the torus-invariant quadratic form \(\operatorname{Hess}_p f/2\). Its spherical mean is \(-(d+1)a/d\) by the eigenvalue equation. The map from this \(m\)-dimensional eigenspace to the space of torus-invariant quadratic forms on the tangent, also of dimension \(m\), is injective by the mean identity and polar coverage. Taking \(c=-1\) gives \(f=X^2-1/(d+1)\). Thus
\[
 L(X^2)=2(d+1)X^2-2,\qquad |\nabla X|^2=1-X^2
                         \quad\Longrightarrow\quad LX=dX.
\]
Here \(X\) is smooth at both poles because \(s\) and \(\pi-s\) are their respective polar distances. The conclusion holds first away from \(X=0\), then everywhere. Band completeness now places the height in the invariant space, a contradiction.

There remains the possibility of a pole exchange and a measured band strictly below the quadratic level. Then all nonconstant measured modes have eigenvalue \(d\), since no other positive invariant energy lies below that level. Their meridian formulas have zero height coefficient by the pole exchange. As a real torus representation they are therefore identified by the differential at \(p\) with a sum of coordinate rotation planes. No plane may be absent. Otherwise a whole circle acts trivially on the measured band, hence on every gradient expression, contradicting full rank on the principal part. Consequently all the coordinates
\[
                             f_j=\sin s\,v_j
\]
in real orthonormal tangent coordinates are measured first modes. This last argument needs no smoothness of these formulas as ordinary model coordinates at the far pole, since the functions were obtained from global eigenfunctions.

### 7.4. Conservation determines the full angular metric

Let \(H=(p_s^2+G^{ab}p_a p_b)/2\) be the kinetic Hamiltonian in the regular polar cylinder. For each first eigenletter, (WB3) says that \(f''+2Hf\) is constant along all affinely parametrized geodesics by rescaling. Put
\[
                      B(s,v)=2\cos s\,G+\sin s\,\partial_sG .
\]
For \(X=\cos s\), Hamilton's equation \(\dot p_s=-\tfrac12\partial_sG^{ab}p_a p_b\) gives
\[
                      X''+2HX=\tfrac12 B^{ab}p_a p_b .
\]
The coefficient of \(p_s p_a p_b\) in the derivative along the flow forces \(\partial_s B=0\). For \(f=\sin s\,h(v)\), the same computation gives
\[
                  f''+2Hf=p_s(B\,dh)^a p_a+C^{ab}(s,v)p_a p_b
\]
for a tensor \(C\) whose value is immaterial. In particular there is no \(p_s^2\) term. The coefficient of \(p_s^2p_a\) in the flow derivative therefore gives \(\partial_s(B\,dh)=0\). In the second case of §7.3 the \(dv_j\) span the angular cotangent spaces, so again \(\partial_s B=0\).

The Laurent estimate \(G=O(Y^2)\) implies \(B=O(Y)\) since \(\partial_s=iY\partial_Y\). Hence this constant tensor is zero at generic directions and then everywhere. Thus \(\partial_s(\sin^2s\,G)=\sin s\,B=0\). Its value at the first pole is the inverse round metric on the unit tangent sphere by the usual leading normal-coordinate expansion. The entire polar metric is therefore
\[
                        ds^2+\sin^2s\,g_{S^{d-1}}.
\]
The regular-cylinder isometry extends over the poles by metric completion, since the intrinsic distance off finitely many points of a manifold of dimension at least two agrees with the restricted distance by arbitrarily small detours. A Riemannian distance isometry is smooth, for instance by nearby distance-coordinate charts. It is torus-equivariant by construction. This finishes the second proof of the final inference of HS, independent of the analytic wave argument.

### 7.5. General bandwidth and a real-volume alternative

The differential argument works at every integer bandwidth \(n\). With commuting operations \(\mathcal D(B)=LB-BL\), \(\mathcal S(B)=LB+BL\), the relevant operator is
\[
   \mathcal D\prod_{j=1}^n
     \big(\mathcal D^2-2j^2\mathcal S+j^4-j^2Q^2\big)M_f .
\]
Indeed for \(l'=l\pm j\) the identity
\((\lambda'-\lambda-j^2)^2=j^2(4\lambda+Q^2)\)
holds. Taking the leading symbol as before gives
\[
            \frac{d}{dt}\prod_{j=1}^n
            \left(\frac{d^2}{dt^2}+j^2\right)f(\gamma(t))=0
\]
on every unit geodesic. Thus every real multiplier with (WB1) has actual trigonometric degree at most \(n\) along every geodesic. In particular for a measured eigenletter one can use its signed Laurent index directly to get (WB1): multiplication by a nonzero real letter has a nonzero symmetric matrix coefficient and the two signed inequalities of §7.1 imply its index is nonnegative. This upgrades mere rationality and the Laurent arithmetic to the meridian degree bound. The higher-order identity then supplies the full geodesic bound without a separate assumption of trigonometricity on the measured eigenletters.

There is also a real-geometric way to finish §7.4 once \(\partial_s B=0\) is known. Write \(C_s=\sin^2 s\,G(s,v)\). Integration gives
\[
       C_s=(1-\theta)C_0+\theta C_\pi,\qquad
                          \theta=(1-\cos s)/2 .
\]
Both endpoint tensors are positive definite. The first is the inverse round metric of the initial unit sphere. The other is the inverse metric for the pullback of the opposite unit sphere by the smooth meridian transfer diffeomorphism, which need not be linear. Hence their volume densities have equal integrals. On positive definite matrices \(C\) the function \((\det C)^{-1/2}\) is strictly convex: \(-\log\det C\) has positive second variation \(\operatorname{tr}(C^{-1}D C^{-1}D)\) in each nonzero symmetric direction \(D\). Integrating the strict convexity bound for \(C_s\), then weighting by \(\sin^{d-1}s\) in the radial integral, shows that the volume is at most round and is strictly smaller if the endpoint tensors differ anywhere. The equality of total volumes already follows from EC and ordinary Weyl asymptotics. Thus \(C_s=C_0\) everywhere without using the complex angular bound at this last step. This does not remove the earlier use of the angular estimate in the valuation argument.
