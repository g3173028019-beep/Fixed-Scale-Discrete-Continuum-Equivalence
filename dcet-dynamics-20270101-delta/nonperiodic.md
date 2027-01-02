# Symmetry restrictions on nonperiodic reflected dynamics

Assume the geometric and measurement hypotheses of [HS](higher-sphere.md) on the standard \(\mathbb T^m\)-sphere \(S^{2m}\), **without** assuming periodicity of the reflected sphere. Denote the reflected metric sphere by \(S\), its independent sign reflections by \(W=(\mathbb Z/2)^m\), and the total torus by \(T\). The Laplace polynomial identities are imposed on the total sphere.

**Theorem NM.** For \(m=3\), if the reflected three-sphere has at least two independent Killing fields, its metric is round and the original metric on \(S^6\) is round up to scale and equivariant diffeomorphism. This includes noncommuting pairs, without assuming that either Killing field lifts. Thus a remaining nonperiodic example in this dimension has reflected isometry group of dimension zero or one.

In arbitrary reflected dimension \(m\ge3\), Theorem NM+ in §6 gives roundness when the reflected connected isometry group has cohomogeneity at most one, in particular whenever its dimension exceeds \(\binom{m-1}{2}\). Two further conclusions hold.

* A rotationally symmetric reflected metric is round. A reflected metric obtained from a round one by adding a nonzero diagonal constant quadratic form in independent coordinate rotation momenta is excluded. The identification with the round model need not align its coordinate axes with the original mirrors.
* If a total invariant quadratic integral restricts at a vertex to a horizontal tensor with simple spectrum, the angular connection is flat. In particular a nonflat example cannot have enough such integrals to distinguish every pair of coordinate axes at the same vertex.

Trigonometric functions along geodesics force the possible rotation laws and eliminate the angular connection in the nonperiodic cases here. The full Laplace identities then exclude a complex degeneration of either odd multiplicity or even multiplicity with odd elementary orders. The latter case matters for two simultaneous rotational corrections.

## 1. General facts on the reflected sphere

Use the signed chamber coordinates of [HS §1](higher-sphere.md). On the principal part the total metric has the form
\[
      g_S+(d\phi+\mathcal B)^{\mathsf T} C^{-1}(d\phi+\mathcal B),
\]
where \(C\) is the vertical inverse metric, and \(\phi\) denotes the original \(m\) angular coordinates. The curvatures \(\Omega_j=d\mathcal B_j\) extend as analytic \(W\)-invariant two-forms. The divided-row calculation of [GW §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/geo_weight.md) applies independently at each collapsing plane. In ordinary analytic slice variables the covariant entries in its angular row are divisible by the square of the signed radius. The angular entry with its own radial direction is of order at least three by isotropy. Off-diagonal entries of two collapsing angles are divisible by both squares, and the divided diagonal has positive limiting value. Thus after division the linear systems for horizontal lifts and for mixed components of any invariant symmetric covariant tensor extend analytically. A sign reversal is a constant angular rotation, proving invariance.

There are \(m\) invariant gradient expressions with independent differentials at a principal point in \(S\). Indeed a finite torus-stable list of expressions has full total rank on a nonempty open set. At a point where every nonzero weight coordinate present in the list is nonzero, the isotropy of its evaluation acts trivially on the list representation. One may prescribe an arbitrary conormal to the evaluation orbit by an invariant smooth germ using a tubular neighborhood, then approximate in \(C^1\) by polynomials and average. Their differentials span the conormal by finite dimensionality. Pulling back gives the assertion. The same rank argument gives nonzero expressions of \(m\) independent torus weights. Invariant expressions have uniformly finite-frequency signals on every reflected geodesic by the zero-momentum lifts. Their pairings are again invariant expressions. None of this requires separation on a singular mirror.

### 1.1. A simple quadratic spectrum forces a flat connection

Let \(K\) be the horizontal part of a torus-invariant quadratic integral and write its mixed terms as \(2\sum_j\eta_j\,g_S(X_j,v)\) in the reduced velocity \(v\) and constants \(\eta_j\). The fields \(X_j\) are analytic and \(W\)-invariant by the same divided-row argument. Put \(g_S(B_j v,w)=\Omega_j(v,w)\). To first order the reduced equation is \(\nabla_t v=-\sum_j\eta_j B_j v+O(|\eta|^2)\). Differentiating the integral gives
\[
                  g_S(\nabla_v X_j,v)=K(B_jv,v).                 \tag{NM1}
\]
At a vertex \(p\) use normal coordinates with the independent mirror signs. Suppose \(K(p)\) has distinct eigenvalues. Near \(p\) take analytic orthonormal eigenfields \(e_i\) with \(e_i(p)=\partial_i\). This is possible by simple eigenvalues and the initial mirror symmetries. Evaluating (NM1) at \(e_i\) gives zero on the right. If a first nonzero homogeneous Taylor term of \(X_j\) has degree \(r\), then \(r\ge1\) and each component \(P_i\) of that term is odd in \(x_i\). The degree \(r-1\) equation is \(\partial_iP_i=0\), contrary to oddness unless every \(P_i=0\). Thus \(X_j\) vanishes identically. The remaining identity \(K(B_jv,v)=0\) says the skew map commutes with the simple symmetric one, so \(B_j=0\) near the vertex, and everywhere by analyticity. Taking generic real linear combinations gives the asserted pair-distinguishing criterion. No common orthogonal coordinate foliation of the eigenfields was used.


## 2. An odd elementary order on the base is impossible in flat gauge

The following local obstruction generalizes the simple-zero part of [RD](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/rf_divisor.md). Assume the connection is flat and use a parallel section so that the total cometric on a principal chart splits as
\[
         \partial_s^2+P(s,y)^{ab}\partial_{y_a}\partial_{y_b}
                        + C(s,y)^{ij}\partial_{\phi_i}\partial_{\phi_j}
                                                                  \tag{NM2}
\]
in tensor notation. Suppose it continues near a smooth complex hypersurface \(s=s_*\), with \(P\) holomorphic, generically invertible off that hypersurface and singular along it, and \(C\) at first merely meromorphic. Assume the expression coordinates extend holomorphically with full generic rank, and similarly for an independent invariant coordinate tuple on the base. The meromorphic Laplace and finite-frequency Hankel identities are continued from the ordinary chart. Then **every elementary divisor of \(P\) has even order** at a generic point. The order of the determinant alone need not detect this obstruction.

### 2.1. Recovering odd order in the invariant algebra

Write \(x=s-s_*\) and take a base coordinate tuple \(u\) of invariant expressions with generically invertible differential. The Gram determinant \(H=\det\Gamma(u,u)\) is an invariant expression of positive order \(l\), since it is \(\det P\) times the square of the coordinate Jacobian. In the fraction field of the invariant expressions the derivation
\[
                    \mathcal D=lH\,\Gamma(H,\cdot)/\Gamma(H,H)
\]
is defined and is a holomorphic Euler field at a generic point of the divisor. Indeed \(H=x^l h\) with \(h\) a unit and \(\Gamma(H,H)\) has order \(2l-2\). Use \(\zeta=H^{1/l}\) and transport tangential coordinates to obtain \(\mathcal D=\zeta\partial_\zeta\), as in [SI §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md). There exist order-zero fractions \(v_a\), holomorphic generically on the divisor, with independent tangential differentials there. In the transported coordinates the coefficients \(f_{ij}\) of \(u_i=\sum_j f_{ij}\zeta^j\) have full joint tangential rank by generic independence of \(du\). Each nonzero coefficient to the \(l\)-th power is the restriction of
\[
      H^{-j}\left(\frac1{j!}\prod_{b=0}^{j-1}(\mathcal D-b)u_i\right)^l .
\]
Taking powers preserves independence generically.

Form in that fraction field the matrix
\[
            B_{ab}=\Gamma(v_a,v_b)-
                     \frac{\Gamma(H,v_a)\Gamma(H,v_b)}{\Gamma(H,H)} .
\]
Its elementary orders over the local discrete valuation ring are exactly those of \(P\). Indeed in the original coordinates subtract \((\partial_x v_a/\partial_x H)dH\) from \(dv_a\). This leaves a tangential row \(w_a\) of full tangential rank at zero, since \(d_y H/\partial_x H=O(x)\). Such subtractions do not change \(B\). The resulting matrix is the congruence by \(w\) of
\[
                 P-\frac{P q q^\mathsf T P}{1+q^\mathsf T P q},
                             \qquad q=d_y H/\partial_x H .
\]
This is \(P\) times an invertible holomorphic matrix, since \(q=O(x)\). If some elementary order is odd, some initial sum of the ordered elementary orders is odd, so a minor of \(B\) has odd order by the determinantal ideals. Write that minor as \(f/g\) with \(f,g\) invariant expressions. Then \(F=fg\) is a holomorphic invariant expression of **positive odd** order \(b\). This supplies an odd-order witness even in the case of several simultaneous zeros.

### 2.2. A vertical pole is incompatible with that witness

Suppose \(C=x^{-r}(C_{-r}(y)+O(x))\) with \(r\ge1\). Fix generic \(y_0\) and choose a constant rotation covector \(e\) with \(c=e^\mathsf T C_{-r}(y_0)e\ne0\). Set \(x=\epsilon X\), \(\eta=\epsilon^{r/2}e\) for the rotation momenta and \(t=\epsilon\tau\). Start at \(X=1,y=y_0\) with tangential momentum zero and radial momentum \(\lambda\), \(\lambda^2=-c\). The scaled base equations are regular near these data since \(P\) is holomorphic, \(x\) is a Gaussian variable, and \(s_*\) is constant. In the limit \(y\) and its momentum are constant and
\[
        X''=\tfrac r2 c X^{-r-1},\qquad
        X=(1+(r+2)\lambda\tau/2)^{2/(r+2)} .
\]
The angular variables need not be evaluated, since the tests are invariant. All initial jets converge. The tests \(F\) and \(\Gamma(F,F)\), normalized by their respective leading powers, tend to nonzero constants times \(X^b\) and \(X^{2b-2}\). The Hankel minors for each analytic geodesic signal extend meromorphically in the initial coordinates and polynomially in momenta. They are unchanged as rank bounds by time rescaling and signal normalization, and persist under jet limits. Thus each limiting germ satisfies a constant-coefficient ODE and is entire. Consequently
\[
                    (r+2)\mid 2b,\qquad (r+2)\mid 4b-4 .
\]
The two right sides have greatest common divisor two since \(b\) is odd, a contradiction.

Hence \(C\) is holomorphic along the generic divisor. Its full cometric is now holomorphic with noncharacteristic conormal \(dx\). Apply SI to the **total** Laplacian. The elementary orders of a direct sum consist of the combined elementary orders of its blocks. SI therefore rules out the odd order of \(P\). This proves the obstruction.


## 3. A flatness test using lifted exponential sums

We now prove flatness of the original angular connection in two concrete nonperiodic models of the reflected sphere. Normalize the round reference radius to one and denote its cometric by \(g_0^{-1}\). The two candidate reflected cometrics, assumed positive definite, are

1. \(g_0^{-1}+\sum_{i,j}B_{ij}Z_i\otimes Z_j\), where the \(Z_i\) generate rotations in disjoint coordinate two-planes and \(B\) is real symmetric constant,
2. \(g_0^{-1}+\kappa\sum_{i<j}Z_{ij}\otimes Z_{ij}\), where \(Z_{ij}\) are all coordinate rotations among the last \(m\) coordinates of \(\mathbb R^{m+1}\).

The first assertion of this section allows a nondiagonal matrix. The nontrivial twists in these formulas need not lift to the total space.

### 3.1. Freely varying the geodesic phases

Use a unit round frame \((u,v)\), \(u\cdot u=v\cdot v=1,\ u\cdot v=0\), specifying position and the covector corresponding to \(v\) in the reference metric. In model 1 write \(\ell_i=Z_i(u)\cdot v\). The geodesic is the great circle \(u\cos t+v\sin t\) followed by the rotations with angles \(t B\ell\), since the two kinetic terms commute. Take as extra phase torus the closure of the rotations with angles in the image of \(B\). Choose integral angular coordinates on that torus. In model 2 write \(u',v'\) for the last \(m\) components and use
\[
        A=v'{u'}^\mathsf T-u'{v'}^\mathsf T,\qquad
        l^2=(u'\cdot u')(v'\cdot v')-(u'\cdot v')^2 .
\]
The extra flow rotates the last \(m\) coordinates by \(\exp(t\kappa A)\). Indeed the moment matrix \(A\) is preserved under the angular Casimir flow, and the derivative of that quadratic Hamiltonian acts by the infinitesimal rotation \(\kappa A\). On \(l\ne0\), \(A^3=-l^2 A\), so this is a single circle phase of speed \(\kappa l\) with generator \(A/l\). Take the positive root on ordinary frames. Use no extra phase for zero twist.

Write \(\Phi_p(y,\xi)\) for the resulting position when the phases are freed, with \(p\) the frame data, \(y=e^{it}\) and \(\xi\) the extra torus phases in exponential coordinates. It is Laurent polynomial in these variables with algebraic dependence on the frame. We work on the complex frame variety, adjoining \(l\) for model 2 and excluding \(l=0\) there. Use the irreducible component containing an open ordinary patch. The frame variety is irreducible since the complex special orthogonal group acts transitively; adjoining the nonzero square root either leaves an irreducible cover or separates two isomorphic sheets. The ordinary patch is Zariski dense in its component by real analyticity in full real dimension.

The real flow is dense in the freed phases for a residual set of ordinary frames. In the first model no nonzero integral functional on the extra torus annihilates the image of \(B\) by definition. No nonzero linear combination of the independent moments can be constant, by reversal and evaluation on the individual coordinate circles. In the second model \(l\) is nonconstant on each ordinary open patch. Analyticity and the countable list of possible integral relations now suffice. Denote the phase derivation along the flow by \(\delta\), so \(\delta y=iy\), with the other rates given above. It depends algebraically on the frame.

Every invariant expression on \(S\) is a polynomial restriction on this round model. Indeed on a dense phase orbit its signal has bounded finite Fourier support in time. The Fourier coefficients of its continuous pullback to the phase torus are time means at the corresponding distinct character frequencies, by uniform trigonometric approximation. Thus that pullback is a trigonometric polynomial. Restricting the extra phases to one gives a trigonometric polynomial on the ordinary great circle. A uniform degree on all great circles follows by Baire. The conditions of degree at most a prescribed integer are closed on the real frame manifold and contain a residual set in their union, so one has interior. Each Fourier coefficient on a great circle is analytic in the frame, giving that same bound everywhere. An analytic isometry between the reflected analytic metric and the displayed analytic model is implicit here; a smooth isometry is analytic in normal charts. Finally a smooth function of uniformly finite degree on great circles is polynomial on the sphere. For each antipodal parity, homogenize to the largest allowed degree of that parity. Its restriction to any real two-plane is an ordinary homogeneous polynomial by the great-circle assertion, and hence it is polynomial by interpolation on coordinate lines. This gives the claimed global statement without assuming that the original mirrors act linearly in the model.

### 3.2. A logarithmic derivative on the quadric

For any nonzero total weight expression, locally \(f=h e^{iw\cdot\phi}\), take
\[
                Q=|h|^2,\qquad
                \alpha=d\log h-iw\cdot\mathcal B .
\]
Then \(Q\) is a polynomial of the round model by §3.1. The contraction \(\alpha(\nabla u)=\Gamma(f,u)\bar f/Q\) is rational for each invariant expression \(u\). Using \(m\) independent \(u\)'s and the rational model cometric proves that \(\alpha\) is a rational one-form on the complex affine unit quadric \(V\). This proof also shows that the rational form agrees with the physical expression on the dense regular real locus across all chambers. In particular \(d\alpha=-i w\cdot\Omega\) there.

Along the lifted geodesic of a generic ordinary frame, the scalar \(f\) gives an exponential sum \(U\), with
\[
             |U|^2=\Phi_p^* Q,\qquad
             U'/U=(\Phi_p^*\alpha)(\delta).
\]
These identities initially hold on ordinary open chamber arcs, then by continuation after clearing denominators. The angular obstruction concerns the original \(T\)-connection, regardless of the auxiliary rotations in §3.1.

Every difference of frequencies of \(U\) belongs to the rational span of the phase rates. Otherwise choose a rational linear functional killing the rates and separating two frequencies. The most positive difference in \(|U|^2\) has a nonzero group of terms by multiplying the extreme exponential sums, impossible by Laurent independence. Therefore after one integer root cover of the phases \(U=e^{i\sigma t}P\) for a Laurent polynomial \(P\). Taking the product of \(P\) over the finite deck group and averaging the logarithmic derivatives gives
\[
             (\Phi_p^*\alpha)(\delta)
                       =c_p+\frac1{N}\frac{\delta R}{R},           \tag{NM3}
\]
for an integer \(N\ge1\), a scalar \(c_p\), and a nonzero Laurent polynomial \(R\) in the original phases. The equality is rational on the whole phase torus by density and clearing denominators.

There is one nonempty complex Zariski open set of frames on which (NM3) has solutions with fixed \(N\) and a fixed finite exponent box for \(R\). Indeed for each such choice, existence is constructible by clearing denominators, equating Laurent coefficients and applying the [Chevalley projection theorem](https://stacks.math.columbia.edu/tag/00FE). Require nonvanishing of \(R\) and of the pulled-back denominators as polynomials. These countably many constructible sets cover a residual set of ordinary frames. A proper algebraic subset has nowhere dense intersection with a full-dimensional ordinary patch, so some constructible set is dense in the chosen irreducible component and contains an open set. There is no need to choose the scalar or the factors of \(R\) continuously.


### 3.3. Descent by varying the incident velocity

Use the rational vector field \(A\alpha\) where \(A=g_S^{-1}\). This cometric is regular but can be singular on the complex quadric. With the round identification a round covector \(v\) at \(x\) corresponds to actual velocity \(Av\). In particular \((\Phi_p^*\alpha)(\delta)=\langle A\alpha(x),v\rangle_0\) at unit phases and frame \(p=(x,v)\). The same identity at arbitrary phases uses the frame obtained by advancing its ordinary great circle and then rotating **both** vectors by the freely chosen rotations. The momenta \(\ell\) in model 1 and angular matrix in model 2 are unchanged. The advanced frame depends Laurent polynomially on the phases, and the operation at fixed phases is invertible with inverse the opposite phase shifts.

Let \(D\) be a prime polar divisor of \(A\alpha\) in \(V\). Its conormal is not in the kernel of \(A\) generically. This is immediate when \(A\) is generically invertible on \(D\). Otherwise \(D\) is a component of the determinant zero set relative to the round metric. This determinant is invariant under the connected group of added rotations, hence so is each irreducible component. Every rotation field used in the correction is tangent to \(D\), so \(A\) on its conormal agrees with the nondegenerate round cometric. In particular generic actual velocities at \(D\) are transverse. This does not require nonzero **squared** conormal length.

At a generic smooth point \(x\) of \(D\) and a generic round unit tangent \(v\), we can apply (NM3) at a preimage with frame in its good open set. Take the frame hypersurface over \(D\), multiply by the phase torus, and use the inverse phase operation to produce the initial frame. At the identity phases, varying along the common flow direction contributes a transverse derivative \(Av\), up to sign, while the first factor supplies the tangent space of the frame hypersurface. Hence the projection to initial frames is dominant. This applies on each sheet used in model 2. Indeed the bilinear square \(l^2\) is nonzero for generic tangent \(v\) at generic \(x\) in any divisor. For \(x'\cdot x'\ne0\) choose a nonisotropic tangent with first component zero and last components orthogonal to \(x'\). If \(x'\cdot x'=0\) but \(x'\ne0\), the first coordinate of \(x\) is \(\pm1\). Take \(v'\) with \(x'\cdot v'\ne0\), complete to a tangent and normalize at a generic such choice. Only the two poles are excluded. Thus adjoining \(l\) is locally unramified at generic incident frames. Each component in use contains the identity phases and the same transversality argument applies. The good open set pulls back to a dense open incidence set with generic endpoint velocities. The pullback divisor is smooth there in the phase variables.

For \(m\ge3\) the affine quadric is factorial. Indeed in null coordinates its equation is \(X_+X_-=1-\sum_{a=1}^{m-1}z_a^2\). Inverting \(X_+\) gives a Laurent polynomial ring and \(X_+\) is prime since the remaining quadratic is irreducible for \(m-1\ge2\). The [Nagata criterion for a prime element](https://stacks.math.columbia.edu/tag/0AFU) gives factoriality in this Noetherian ring, by clearing powers of this prime from a factorization in the localization and canceling them by primality.

Choose a prime equation \(q_D\) for \(D\). At a generic incident point the right side of (NM3) has at most a simple pole and its coefficient of \(\delta(\Phi_p^*q_D)/(\Phi_p^*q_D)\) is an integer divided by \(N\), from the order of \(R\). A distinct polar component coming from \(R\) would be absent from the left side, so any other local factor through this point must divide its own derivative and contributes a regular term. We are away from all other polar divisors of the left side. The order along this smooth local component is bounded by the degree bound after clearing monomial denominators.

It follows first by generic linear pairing with \(v\) that \(A\alpha\) has at most a simple pole. Next
\[
           \frac{\langle (q_D A\alpha)|_D,v\rangle_0}
                {\langle A\,dq_D,v\rangle_0}
\]
takes finitely many values on a dense open subset of the incident frames. It is therefore constant, say \(r_D\), first by varying \(v\) on its irreducible unit quadric, then by varying \(x\) on the irreducible divisor. The velocities separate vectors. Consequently
\[
              \beta=\alpha-\sum_D r_D\,d\log q_D
\]
has \(A\beta\) regular on the entire affine quadric. The subtraction removes each principal vector coefficient and creates no new poles. Absence of divisorial poles gives regularity on the smooth factorial variety. We need regularity of \(A\beta\), not of \(\beta\) at a singular complex metric.

### 3.4. A Killing field removes the residual curvature

The pairing of \(A\beta\) with the advanced round frame velocity is now Laurent polynomial in all phase variables. By (NM3) it is also constant plus a sum of logarithmic derivatives along \(\delta\) of Laurent polynomials. Each such derivative is bounded at zero and infinity in each individual variable over the field of the other variables, since the derivation preserves monomial exponents. Thus the pairing is constant in every phase. On the real sphere this says that \(\beta\) evaluated on the actual geodesic velocity is conserved. The identity extends from the generic choices to all frames by smoothness, since the real cometric is invertible. Homogeneity gives all speeds. Thus \(\beta\) is a complex Killing one-form.

The identity \(d\beta=d\alpha=-i w\cdot\Omega\) extends across all real mirrors by smoothness. Average \(\beta\) under \(W\). Its exterior derivative is unchanged, and the average is still a Killing form. At a vertex a \(W\)-invariant Killing field has zero value and zero derivative since the independent signs fix no nonzero vector and commute with no nonzero skew endomorphism. The field vanishes by uniqueness from its one-jet. Thus \(w\cdot\Omega=0\). The available weights span the full angular dual, proving flatness in both models.


## 4. Eliminating the nonround metrics and recovering the warp law

In model 1 suppose \(B\) is diagonal with a nonzero entry \(\kappa\), and split off that rotation plane. Use ordinary sphere coordinates \((\sin s\,e^{i\theta},\cos s\,y)\), \(y\in S^{m-2}\). In model 2 use \((\cos s,\sin s\,y)\), \(y\in S^{m-1}\). The two reflected cometrics are respectively
\[
 \begin{aligned}
 &\partial_s^2+(\csc^2s+\kappa)\partial_\theta^2+
       \sec^2s\,g_{S^{m-2}}^{-1}+\sum_{i>1}\kappa_i Z_i^2,\\
 &\partial_s^2+(\csc^2s+\kappa)\,g_{S^{m-1}}^{-1}.
 \end{aligned}                                                     \tag{NM4}
\]
Strict positivity gives \(\kappa>-1\). For nonzero \(\kappa\) a finite complex \(s_*\) with \(\sin^2s_*=-1/\kappa\) has both sine and cosine nonzero. The vanishing factor has a simple zero. In the first case the elementary order one is present even if another angular entry vanishes at the same point. In the second every tangential order is one.

By §3 the original angular connection is flat. Start on a principal open patch of the reflected sphere with coordinates in (NM4), near a generic full-rank point. Use a local parallel angular section. The \(s\)-lines at fixed other parameters lift to total geodesics in this gauge. All expressions and their gradient pairings are holomorphic along these lines in complex \(s\), jointly in nearby parameters. Indeed the [analytic monic recurrence](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_rc.md) on the **total** kinetic bundle gives entire signals by matrix exponentiation from analytic initial data. The same applies to the torus weights or their translates. Inverting a generic differential tuple continues \(C\) meromorphically to \(s_*\), and the identities of §2 continue by the same inversion and coordinate formulas. No global section or closedness of the lifted geodesic is needed. Section 2 excludes these simple orders. Thus both classes in (NM4) must be round.

### 4.1. A criterion on a two-dimensional section

Suppose a totally geodesic rotational two-sphere has metric \(ds^2+a(s)^2d\theta^2\), with pole distance \(L\) and \(\beta=\pi/L\). Suppose \(a^{-2}\) is rational in \(e^{i\beta s}\), and there is a nonconstant analytic function on this sphere with a uniform finite trigonometric term bound along all geodesics. Then
\[
                        a^{-2}=\beta^2\csc^2(\beta s)+\kappa.        \tag{NM5}
\]
We use only the pre-spectral part of [RN §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/rf_null.md). All meridians have period \(2L\). Their finite trigonometric degrees are uniformly bounded by Baire and analyticity in the starting angle. The pole jets by Fourier inversion are polynomials in the unit tangent components, giving finitely many angular modes. Average the square of the difference of a nonconstant real test and its value at the first pole over rotations. It vanishes at the pole and is positive at some latitude. The average \(f(s)\) is even trigonometric, a finite linear combination of rotated tests after that squaring, and retains finite trigonometric term bounds along all geodesics. For \(D=a^{-2}\) and angular momentum one the equation is \(\dot s^2=E-D(s)\). The finite Hankel identities for the signals continue to complex starting data by rationality, so every regular germ of \(f(s(t))\) extends to an entire exponential polynomial.

At a finite pole \(s_*\) of \(D\) of order \(r\ge1\), the time coordinate obtained by integrating \((E-D)^{-1/2}\) is \((s-s_*)^{(r+2)/2}\) times a holomorphic unit on a slit disc. One turn in time acts on \(s\) by an analytic germ \(\zeta_E\) fixing \(s_*\), with derivative \(e^{4\pi i/(r+2)}\ne1\). It preserves \(f\) by entirety. The finite group of local symmetries of the nonconstant analytic germ \(f\) is discrete, so \(\zeta_E\) is fixed under variation of \(E\). Comparing \((\zeta')^2(E-D(s))=E-D(\zeta(s))\) at two energies makes it a reflection and \(r=2\). Consequently \(2s_*\) is a period of \(f\), forcing \(s_*\) real. Smoothness and meridian reflection permit real poles only at endpoints and their translates, with the round principal parts by unit polar slope.

Were \(D(-i\log(1/\epsilon)/\beta+v)\sim c\epsilon^{-r}e^{ir\beta v}\) for \(r>0\), scale the angular momentum to \(\epsilon^{r/2}\). The limiting radial equation \(v''=-(ir\beta/2)c e^{ir\beta v}\) admits \(v=2i\log(1+\lambda t)/(r\beta)\), \(\lambda^2=r^2\beta^2 c/4\). A radial average with top Fourier index \(n>0\) then has a normalized limiting germ proportional to \((1+\lambda t)^{-2n/r}\), forbidden by the jet Hankel test. Evenness covers the other end. The rational difference from the round expression has no poles, proving (NM5).


### 4.2. Warped and doubly warped models

If the reflected metric is a smooth rotational metric with round angular fibers,
\[
                 ds^2+a(s)^2g_{S^{m-1}},
\]
the meridians between its two smooth poles have length \(L\) and period \(2L\). A full generic rank invariant expression tuple on the reflected sphere gives \(D(s)=a(s)^{-2}\) rational in \(e^{i\pi s/L}\) by inverting its differential and gradient Gram matrix along a generic meridian. Its transverse derivatives are trigonometric by the same uniform meridian degree and parameter differentiation as above. A great-circle section of the angular sphere through an ordinary full-rank point gives a totally geodesic rotational two-sphere and a nonconstant restricted test. Apply (NM5) and scale to \(\beta=1\), obtaining model 2. Thus this case is round.

For a smooth doubly warped three-sphere write
\[
             ds^2+a(s)^2 d\theta^2+b(s)^2d\psi^2,
              \qquad 0\le s\le L ,
\]
with the first circle collapsed at zero and the second at \(L\), each angle primitive of period \(2\pi\). The full radial curves have period \(4L\). Both inverse-square functions are rational in \(e^{i\pi s/(2L)}\) by the same inversion on a generic radial curve. Fixing \(\psi\) modulo \(\pi\) gives a totally geodesic two-sphere by angular reflection, with pole distance \(2L\). The analogous statement holds for \(\theta\). Use sections through full-rank points, so on each there is a nonconstant test by restriction. This argument does not assume that an intrinsic Laplacian or gradient algebra on a submanifold is inherited. Only the term bound and the full reflected cometric inversion are used. Applying (NM5) at the appropriate end gives
\[
       a^{-2}=\beta^2\csc^2(\beta s)+\kappa_1,\quad
       b^{-2}=\beta^2\sec^2(\beta s)+\kappa_2,\quad
                       \beta=\pi/(2L).
\]
After scaling this is model 1 with diagonal \(B\). It too is round by (NM4).


## 5. Why two Killing fields suffice on the reflected three-sphere

Let \(m=3\) and fix one of the two common vertices \(p\). Write \(e_1,e_2,e_3\) for an orthonormal frame of the independent sign characters of \(W\) at \(p\). The Lie algebra of Killing fields of \(S\) injects \(W\)-equivariantly into
\[
                          T_p S\ \oplus\ \mathfrak{so}(T_p S)
\]
by value and covariant derivative. Each character here occurs once. Draw an edge \(0i\) when a field with pure value \(e_i\) occurs, and \(ij\) when a field with pure infinitesimal rotation of the \(ij\)-plane occurs. These six possibilities exhaust the algebra because averaging the signs isolates every character. The Lie bracket has the product character, or vanishes if that character is absent.

Two adjacent edges imply the entire triangle on their endpoints. For two rotations this follows by commutator at the fixed point, and for a rotation and a translation by the value of the bracket. For \(0i,0j\), both fields commute with the remaining reflection \(R_k\) and are tangent to its fixed sphere. Their values span its tangent plane at \(p\). If they commuted, the compact abelian closure of their flows would have an open compact orbit on that two-sphere, hence be transitive. A connected compact abelian homogeneous surface is a torus, impossible. Thus their bracket is nonzero.

### 5.1. An adjacent pair

For the triangle \(12,23,13\), the fields give the full connected rotation group about \(p\). Its action on the tangent space is the full \(SO(3)\), by integration of the Lie algebra and uniqueness from the isometry one-jet. The polar map from the unit direction sphere and radial parameter therefore pulls the metric back to \(ds^2+a(s)^2g_{S^2}\) until the first degeneracy. The tangential Jacobi fields vanish simultaneously if degeneracy occurs, by isotropy.

For a triangle \(0i,0j,ij\) the three fields preserve the remaining mirror sphere \(\Sigma=\operatorname{Fix}(R_k)\). Their compact connected closure acts transitively on \(\Sigma\) by the same open-orbit argument. Restriction has injective differential since a Killing field zero on a hypersurface is zero, by skewness of its derivative. Isotropy on \(\Sigma\) contains all tangent rotations, and \(\Sigma\) has constant positive curvature by transitivity and Gauss–Bonnet. Use its round coordinates, rescaled to the unit sphere, and the normal exponential map on both sides with origin at \(\Sigma\). Normal orientations are preserved by the connected group. The pullback metric is again \(ds^2+a(s)^2g_{S^2}\), now with an even warping function by the fixed reflection. The tangential Jacobi fields likewise vanish simultaneously at its first degeneracy.

In both cases degeneracy at finite distance is necessary. Otherwise the indicated warped metric, filled at its initial pole in the first case, is complete since \(s\) has unit speed and the angular factor is compact on every bounded interval. The map would be a covering by a complete local isometry onto a simply connected compact sphere, impossible for a noncompact source. At the first degeneracy the angular sphere maps to a single point since its differential is zero. The map from that sphere to the arriving unit directions is a local diffeomorphism by Jacobi uniqueness. Every nonzero tangential variation vanishing there has nonzero derivative. It is a covering of the unit two-sphere, hence a diffeomorphism. The pullback of the terminal unit metric is a constant multiple of the unit round metric by isotropy and the areas are equal. The endpoint therefore fills smoothly by ordinary normal coordinates. The same holds at the other end by reflection in the second case. The resulting compact local isometry is a diffeomorphism by simple connectivity. This is the rotational case of §4.2.


### 5.2. Two disjoint edges

There must be exactly two fields, one with edge \(ij\) and one with edge \(0k\), and they commute since the product character is absent. Call them \(R,F\). Normalize \(R\) to unit angular derivative at \(p\), so its time \(2\pi\) map is the identity by its one-jet there. The two fields generate a two-torus since the full connected isometry group has this dimension and is compact. Let \(\gamma\) start at \(p\) in direction \(e_i\). It runs on a smooth geodesic circle, the common fixed set through \(p\) of the two remaining signs. Along this circle \(R\) changes sign under \(R_j\) and is fixed under \(R_k\), and the opposite holds for \(F\). Their values are therefore perpendicular to one another and to the velocity. Until one vanishes the map
\[
               (s,\theta,\psi)\longmapsto
                \exp(\theta R)\exp(\psi F)\gamma(s)
\]
is locally isometric from a metric \(ds^2+a(s)^2d\theta^2+b(s)^2d\psi^2\), with \(a=|R|\), \(b=|F|\) along \(\gamma\). A first positive zero exists at latest when the circle returns to \(p\). Both cannot vanish together since an effective two-torus cannot act faithfully on a three-dimensional tangent space at a fixed point. At a zero of either field its derivative is a nonzero skew rotation about the axis of the other field, since they commute. The velocity is normal to that axis.

If \(R\) vanishes again first, it has unit angular speed there as well. Indeed the angular speeds at fixed points are integers for its \(2\pi\)-periodic action, and a speed exceeding one in absolute value would give a nontrivial element with identity one-jet. Keep \(\psi\) real, without imposing any period. At both endpoints the model closes the \(R\)-circle smoothly by ordinary tubular coordinates along the nonzero \(F\)-flow. At each endpoint the normal velocities of \(\gamma\) rotated by \(R\) traverse each normal unit circle once, and flowing by \(F\) transports the normal exponential charts. The completed model is a complete local isometry from \(S^2\times\mathbb R\), since \(b\) has a positive lower bound on the compact interval. This contradicts simple connectivity and compactness of the target.

Thus \(F\) vanishes first. Normalize its angular speed there to one, so it too has primitive period \(2\pi\) by its one-jet. Use the two independent angular variables modulo \(2\pi\). The same tubular argument supplies smooth local isometries at both ends, with \(R\) collapsing at the first and \(F\) at the second. The resulting compact connected model maps by a local isometry onto \(S^3\), hence diffeomorphically. This verifies that no extra finite identification of the angular lattice is present. Section 4.2 applies to the doubly warped metric.

Every edge graph with at least two edges has now been treated. Hence the reflected three-sphere is round under the stated symmetry assumption. Its flow is periodic, so [HS](higher-sphere.md) gives the total roundness conclusion.


## 6. All reflected dimensions, including cohomogeneity one

The preceding argument extends to simultaneous symmetry blocks. In particular it gives a numerical criterion independent of the location of the symmetry axes.

**Theorem NM+.** Let \(m\ge3\). Draw the same graph as in §5 on \(0,1,\ldots,m\). If it has at most two components, the reflected metric is round, hence the original metric is round by HS. This holds whenever the reflected connected isometry group acts with cohomogeneity at most one. In particular
\[
          \dim\operatorname{Isom}(S)>\binom{m-1}{2}
                       \quad\Longrightarrow\quad
                         \text{roundness}.                        \tag{NM6}
\]
The bound is a sufficient condition. We do not assert that it is a sharp symmetry threshold.

### 6.1. The graph of the connected isometry group

Every character in the one-jet representation is a singleton or an unordered pair of signs, with multiplicity one. The adjacent-edge bracket proof of §5 applies without change. For two value fields \(0i,0j\) restrict to the two-sphere fixed by all signs outside \(i,j\); both commute with those signs. Thus every connected component is a clique. The maximal edge count with three or more components is \(\binom{m-1}{2}\), attained combinatorially by one clique on \(m-1\) vertices and two isolated vertices.

For a single component the action is transitive and the isotropy contains \(SO(m)\) at the vertex. Curvature is therefore constant, and is positive by compactness and simple connectivity. More generally let the clique containing \(0\) have size \(r+1\). Its connected fields preserve the standard embedded \(S^r\) on the coordinates of that clique, fixed by all other signs. For \(r\ge1\) the compact closure of their flows acts transitively on it, by their independent values at \(p\). Its isotropy contains all rotations of the tangent \(r\)-plane. Hence this orbit is round up to scale for \(r\ge2\), and for \(r=1\) it is a circle with its arclength metric. For \(r=0\) use the pole alone. Every other clique with \(b\) vertices acts by a full \(SO(b)\) on the corresponding normal directions at \(p\), fixing \(p\); this follows from the isotropy one-jet and integration of all skew matrices on that block. These rotations fix the above orbit pointwise since the cliques commute. Indeed brackets of disjoint edges have characters absent from the one-jet representation. In a normal tube about the orbit the normal blocks are distinguished by the independent signs. The fields of the clique containing \(0\) commute with all these signs. They preserve each normal sign line and its orientation, with global unit sections obtained by normalizing the corresponding ordinary signed coordinate derivatives along the orbit. These sections exist in the smooth signed model, independently of its metric. The connected closure therefore transports this frame to itself along the orbit. The other rotations act by the same matrices in this frame at every orbit point.

It follows that near this orbit the maximal orbit dimension is \(r+\sum_b(b-1)\), the sum over cliques not containing \(0\). The lower bound follows by varying the base point and each normal direction, and the upper bound by invariance of the norm in each normal block. The rank on this open tube computes the generic rank on all of \(S\), since the Killing fields are analytic and the larger minors that vanish on the tube vanish everywhere. Thus cohomogeneity is exactly the number of components minus one.

### 6.2. Two components give a round join with two warp functions

Write the two clique sizes as \(r+1,s+1\) with \(0\) in the first, so \(m=r+s+1\). If \(r=0\) or \(s=0\), the rotational arguments of §5.1 apply in dimension \(m\): use the rotation action fixing \(p\) in the first case and the normal exponential of a homogeneous hypersphere in the second. Their angular sphere has dimension \(m-1\ge2\), so the terminal direction covering is again a diffeomorphism. These cases are round by §4.2.

Suppose \(r,s\ge1\). Use the ordinary normal exponential of the round orbit \(S^r\) with the frame just constructed. Until its first degeneracy it pulls back the metric to
\[
                       dt^2+a(t)^2g_{S^r}+b(t)^2g_{S^s},           \tag{NM7}
\]
where \(b(0)=0\), \(b'(0)=1\), \(a(0)>0\). Indeed the two independent groups act on the separate spherical factors. Each isotropy acts by the full rotation group in its tangent block, and each mixed term vanishes by the available sign reflections. In dimension one the reflection fixing the chosen point acts by minus one in the circle's tangent, giving the same conclusion. The radial orthogonality is Gauss' lemma. All the expressions are independent of the point in either sphere. If there were no finite degeneracy the local isometry on the complete noncompact model would contradict simple connectivity and compactness of the target, as before. The first vanishing at positive distance is simultaneous over the parameter spheres by transitivity.

Both radii cannot collapse together. Otherwise the endpoint is one point and the map from \(S^r\times S^s\) to its unit direction sphere is a local diffeomorphism by the Jacobi initial value theorem. The resulting covering of \(S^{r+s}\) would be a diffeomorphism, impossible by homology. If just one factor collapses, the endpoint map on the other sphere is an immersion. At a fixed point of that parameter sphere the incoming directions are a covering of its normal unit sphere by the collapsing sphere. Indeed their derivatives are normal by differentiating the orthogonality of the angular Jacobi fields in (NM7) at collapse. They are injective on tangent vectors by Jacobi uniqueness and have the required dimension. For a collapsing sphere of dimension at least two this covering has degree one in absolute value by simple connectivity. It is isometric on unit directions by the scalar metric form and equality of volumes.

For a collapsing circle one also has degree one in absolute value. The group rotating it has primitive period \(2\pi\) in its angular parametrization. For the second clique this follows from its faithful tangent action at \(p\). For a first clique of size two its period is the arclength revolution on the initial orbit, because an element returning there with trivial tangential derivative also acts trivially on the normal sign frame and hence is the identity. At a collapse its action fixes the noncollapsing orbit and acts on a normal two-plane. A speed greater than one in absolute value would give a nontrivial element with identity one-jet.

The endpoint thus fills by the ordinary normal exponential of the immersed orbit, locally on the noncollapsing parameter sphere. The unit normal identification varies smoothly there by smooth dependence of the Jacobi data. It extends linearly on each disc fiber, so this gives a smooth local isometry on the filled model. If \(b\) vanishes again first, the parameter model with both collapses is \(S^r\times S^{s+1}\). Its compact connected local isometry onto the simply connected sphere is impossible. Thus \(a\) collapses first and the model is the standard join \(S^r*S^s=S^{r+s+1}\), smoothly parametrized by the two angular spheres with opposite end collapses. The local isometry is a diffeomorphism.

### 6.3. Two Casimir terms

Let \(L\) be the interval length in (NM7). Fixing great circles in the two round factors gives totally geodesic doubly warped three-spheres. Take them through a generic full-rank point. The two warping functions are rational after inverse squaring in the meridian exponential, by the full reflected Gram inversion as in §4.2; all radial geodesics have period \(4L\). The two-sphere argument there applies inside the three-sphere and gives, after scaling,
\[
                   a^{-2}=\sec^2t+\kappa_1,\qquad
                   b^{-2}=\csc^2t+\kappa_2 .
\]
This is the round cometric plus independent angular Casimir terms on the two orthogonal coordinate blocks of dimensions \(r+1,s+1\).

The flatness proof of §3 works with these two terms simultaneously. For clarity, use one copy of the skew matrix of model 2 and its speed \(l_i\) in each block with nonzero correction. In dimension two one can use the signed angular momentum directly. Both rotations commute, preserve the moment matrices, and rotate both components of the advancing frame. The angular momenta have jointly open range. Take orthonormal pairs \(e_i,f_i\) in each block and set
\[
        u=\cos A\,e_1+\sin A\,e_2,\qquad
        v=\cos B\,f_1+\sin B\,f_2.
\]
For \(0<A,B<\pi/2\) the two speeds are \(\cos A\cos B,\sin A\sin B\), with rank two for generic \(A,B\). No nontrivial integral relation with the round speed can hold on an open set. Indeed a hypothetical local relation with chosen signs gives a polynomial identity after multiplying over the finite square-root choices; the displayed family contradicts it. The use of either signed or unsigned speeds does not affect this conclusion.

Adjoin the required nonzero square roots on a component containing an ordinary patch. It is a finite unramified cover away from their zeros. The incidence argument at a generic point of any divisor still works. In a given block the set of positions with zero vector in that block has codimension at least two. At any other generic position the squared angular momentum in that block is nonzero for generic tangent velocities, as in §3.3. Explicitly, when the block position is isotropic but nonzero, choose its pairing with the block velocity nonzero and cancel this pairing using the complementary block, whose position has square one. The two good-velocity conditions therefore hold simultaneously. Determinant divisors are preserved by both connected rotation groups and the correction annihilates their conormal. Thus (NM3), the vector residue test and the averaged Killing form argument give flatness. A nonzero \(\kappa_i\) would now give elementary orders one at an ordinary complex latitude by its tangential block, forbidden by §2. Both vanish, proving NM+.

No argument here rules out an arbitrary nonperiodic reflected metric with isometry group of cohomogeneity at least two. In particular, on the reflected three-sphere one still has to address a single circle of isometries and the case of a finite isometry group.
