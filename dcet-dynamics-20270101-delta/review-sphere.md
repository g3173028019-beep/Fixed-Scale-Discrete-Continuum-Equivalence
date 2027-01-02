# The meridian scaling and the reached spectrum on the four-sphere

I checked [the sphere argument](sphere.md) through (SA10) against the frozen [SP and SPA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_periodic.md), [AST and ASJ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_spherical.md), [SN, ST and STA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md), [GI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/geo_inertia.md) and [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md). The two scalings, signs and spectral shift check out. Below are details and two simplifications. One can eliminate a growing mixed row directly by setting the angular momenta of the rotations to zero in the fast system. Also the corrected angular Jacobi primitive is rational directly, with no need to compare two meromorphic shears. These give a proof of the new steps retaining the frozen geometric results as inputs.

## 1. Dependencies and conventions

The relevant case is a complete nonconstant Laplace band, torus-stable by completeness, whose gradient algebra attains rank four at one point. In the original high-rank comparisons the finite-support, geodesic and analytic consequences are the inputs to ASR. For the concentrated directed mixed-gap setting, [SR §§3–5](sumrank.md) gives closure of finite reached sums under measured multiplication, finite spectral support of every gradient expression, and a uniform finite term bound for its signal on every geodesic. [AQ §§2–4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md) supplies analytic metric and expressions, and identification with the invariant space on the finite cover, which is the original simply connected sphere here. The finite group centralizes the torus because the complete band is stable and the torus is connected. In particular the chamber and angular identities in the polar part of ASR use the same inputs. The use of weight **eigenletters** in AST is justified by taking the weight decomposition within each measured eigenspace. Taking products and gradient pairings only adds weights, so if the band weights did not span two real directions, the entire algebra would have a rotation direction in its differential kernel on the principal part. This contradicts rank four on a nonempty open subset.

The case of an infinite reflected isometry group is already handled by ASR, case 3. On the remaining periodic bigon use SP. The original relation between Hamiltonians is
\[
        2H=2H_*+\eta^{\mathsf T}A\eta,\qquad
        G=G_*+\operatorname{diag}(0,A).
\]
Here \(G\) denotes the full three-dimensional angular **cometric**, in the fixed polar chart, and \(A\) is a constant torus block. In this note \(s\) is the meridian arclength after rescaling the common corrected prime period to \(2\pi\). The [prime-period theorem of Radeschi and Wilking, Theorem A](https://www.uni-muenster.de/imperia/md/content/theoretische_mathematik/diffgeo/rmwb2017.pdf#page=3) applies to the positively definite Besse metric \(g_*\) on the four-sphere. SPA identifies this scale with the reflected meridian scale. More explicitly, a minimizing segment between the two reflected poles reaches the opposite pole at the half-period. The lifted horizontal meridians have the same length, and both endpoints are fixed by the torus. Zero torus momentum makes the flows of \(H\) and \(H_*\) identical there. AST gives the orthogonal equivariant endpoint direction transfer and the polynomial pullbacks. The tangent metrics agree at the poles since both generators vanish there. The section and orientation convention \(x=|v_2|^2\) in (SA2) exchanges \(x\) and \(1-x\) compared with the convention on some of the earlier pages.

For each weight expression the corrected unit signals have one fixed finite list of integer frequencies. Indeed the generic list in SP is finite. On a simple-frequency patch it obeys the prime return, so its frequencies after normalization are integers, even if the period originally used in the shear argument was a longer multiple. Analytic continuation of the corresponding differential identity on cotangent space yields (SA4). In particular for the order \(2q\) annihilator, substitution \(t=\epsilon^\sigma\tau\) and multiplication by \(\epsilon^{2q\sigma}\) give the exact operator
\[
              \prod_{j\in J_f}
                  \left(\partial_\tau^2+\epsilon^{2\sigma}j^2 E_\epsilon\right),
                  \qquad E_\epsilon=2H_*(0).
\]
Each \(E_\epsilon\) is constant in the trajectory variable. If the energies are bounded and \(\sigma>0\), any analytic limiting germ with convergent initial jets is a polynomial of degree at most \(2q-1\). This assertion applies after any time-independent scalar normalization of the signals. At complex initial data only finitely many Hamiltonian differentiations and the meromorphic identity at time zero are necessary, since one can also apply all its further time derivatives. No global complex geodesic is used.

To check rationality, work in the function field of the ordinary model sphere. Select an independent expression tuple and invert its differential matrix against its gradient Gram matrix. All entries of the latter are polynomials on the model by AST. The angular one-forms \(d\phi_i\) are the ordinary skew linear differentials divided by the corresponding squared radius, and \(dx\) is rational as well. The torus-fixed subfield of the complex quadric is generated by \(z\) and the two products of the opposite-weight coordinates, with their sum \(1-z^2\). For instance on a dense chart use \(z,x\) and the two positive-weight coordinates as generators, solving for their opposite coordinates. The torus then scales the last two generators independently, giving fixed field \(\mathbb C(z,x)\). The entries of \(G,G_*\) are therefore rational over this field, real on the real chart.

At \(x=0\), normal Cartesian coordinates \(v\) on the direction sphere have \(x=v\cdot v\) in complex bilinear notation. By SN the corresponding normal block at \(v=0\) is \((1-z^2)^{-1}I\). The half-turn \(v\mapsto-v\) makes this block even in \(v\), so evaluating it on \(dx=2v\cdot dv\) gives
\[
                  D(z,x)=4x/(1-z^2)+O(x^2)
\]
over \(\mathbb C(z)\), initially at ordinary real \(s\). The angular correction itself annihilates \(dx\). This expansion is not a uniform remainder at meridian infinity.

## 2. Newton slopes

Write \(D=P_1/P_2\) with polynomial numerator and denominator. For each leading monomial \(z^a x^b\) the order at \(z\sim(2\epsilon)^{-1}e^{-iu}\), \(x=\epsilon^\kappa X\), is \(\epsilon^{-a+\kappa b}\). A product of a nonzero charged eigenletter with its conjugate is weight zero. On the real sphere it is nonnegative, and its holomorphic continuation uses the conjugate **polynomial**, with opposite weight. The resulting \(F\) is a nonzero polynomial of \(z,x\), divisible by \(x\) because the second circle fixes the axis and acts with nonzero weight. Thus on every open interval of strict leading terms its normalized limit contains \(X^l\) with \(l\ge1\). Only finitely many slopes have to be removed to achieve strictness for the three polynomials.

For such a positive \(\kappa\) write \(\delta=a-\kappa r\), \(\rho=\delta+2\kappa>0\). The integer \(r\) is the difference of the leading \(x\)-exponents. With zero rotation momenta the equations in the four variables \(s,P,x,p\) close identically. In particular the azimuth velocities \(Bp\) need not be estimated. The vanishing signal identity for \(F\) restricts to a rational identity in this four-variable system **before** scaling. Put \(D_\epsilon=\epsilon^\delta D\), \(p=\epsilon^{\delta/2}Q\) and \(t=\epsilon^{\rho/2}\tau\) as in §2 of the main note. Both the \(X'\) and \(Q'\) equations have common prefactor
\[
                        \epsilon^{\rho/2-\kappa-\delta/2}=1,
\]
whereas the two radial equations retain \(\epsilon^{\rho/2}\). The derivative in \(P'\) is at fixed \(X\), so there is no derivative of the chosen \(\epsilon\)-scale. The leading denominator is a unit near \(u=0,X=1\) after normalization, giving convergence there with all derivatives. This reasoning also allows negative \(\delta\) and unbounded unscaled \(p\).

The limiting system with \(X(0)=Q(0)=1\) conserves \(d_0 X^r Q^2=d_0\ne0\), with \(u=P=0\). The branch at one gives \(X'=d_0 X^{r/2}\). For \(r=2\), \(X^l=e^{ld_0\tau}\). For \(r>2\),
\[
                X^l=(1-(r/2-1)d_0\tau)^{-l/(r/2-1)}.
\]
Neither is a polynomial germ for any nonzero complex \(d_0\), by its Taylor coefficients at zero. The limiting signal is a nonzero scalar multiple of this function, so the scaled annihilator excludes both cases. We conclude \(\rho'=2-r\ge1\) on every open affine segment with \(\rho>0\). Continuity across the finitely many excluded ties ensures that every positive value persists to the right. Since \(\rho(\kappa)=\kappa-2\) for all sufficiently large \(\kappa\) by the axial expansion, any positive value at \(\kappa_0\) satisfies \(\rho(\kappa_0)\le\kappa_0-2\). This includes the endpoint \(\kappa_0=0\) by a one-sided limit. Thus (SA8) follows and \(D\) is bounded at infinity in the generic angular field. The same statement holds at the other mirror by reversing the circle labels.


## 3. Fast azimuths and a rational corrected primitive

Here is a version of the proof that needs the inertia sign only **after** all poles at infinity have been excluded. If \(m>0\) is the largest growth degree of a matrix entry, put
\[
 \mathcal G_\epsilon=\epsilon^m G_*(i\log(1/\epsilon)+u,x),
 \qquad
 \mathcal G_\epsilon\longrightarrow e^{-imu}
              \begin{pmatrix}0&b(x)^{\mathsf T}\\ b(x)&C_0(x)\end{pmatrix}.
\]
The first argument in this formula means the meridian coordinate \(s\). The entire \(xx\) leading coefficient vanishes as a rational function by §2, so its \(x\)-derivative vanishes too. At generic \(x_0\) this limit and all its derivatives hold locally. For \(\zeta=(Q,\lambda)\), the scaled equations at \(t=\epsilon^{m/2}\tau\), \((p,\eta)=\epsilon^{m/2}\zeta\), are
\[
 \begin{aligned}
 u'&=\epsilon^{m/2}P,& P'&=-\tfrac12\epsilon^{m/2}
                    \partial_u(\zeta^{\mathsf T}\mathcal G_\epsilon\zeta),\\
 (x,\phi)'&=\mathcal G_\epsilon\zeta,&
 Q'&=-\tfrac12\partial_x(\zeta^{\mathsf T}\mathcal G_\epsilon\zeta),
                         &\lambda'&=0 .
 \end{aligned}
\]
Use \(u=P=0\) initially. For any fixed initial \(Q,\lambda\), the initial energy is bounded.

First take \(\lambda=0\), \(Q(0)=1\). Then \(x=x_0\), \(Q=1\), \(\phi'=b(x_0)\) in the limit. For a weight \(w\) the leading normalized polynomial at the limiting \(x_0\) has nonzero coefficient times \(\exp(iw^{\mathsf T}\phi)\) outside finitely many exceptional \(x_0\), by the weight factorization in §3 of the main note. Two independent weights force \(b(x_0)=0\) by the polynomial germ test. This holds generically, so \(b\) vanishes identically in the leading matrix. The fact that the limiting energy in this first test is zero makes no difference to the annihilator calculation.

Now let \(\lambda\) be arbitrary. The limiting equations have
\[
              x=x_0,\qquad \phi'=C_0(x_0)\lambda,\qquad
              Q'=-\tfrac12\lambda^{\mathsf T}C_0'(x_0)\lambda .
\]
The last velocity can be nonzero but no longer enters the first two equations. The same two independent weights give \(C_0(x_0)\lambda=0\) for all \(\lambda\), contradicting the choice of \(m\). This proves boundedness without a sign assumption in the fast equations. The shorter sign argument of the main note also works since the constant correction disappears on multiplication by \(\epsilon^m\), and a semidefinite matrix with a zero diagonal entry has the corresponding row zero.

**The corrected constant coefficient.** One can compute this directly, independently of the shear normalization in ASJ. Take a regular real meridian point \(s_0,v\) with a full differential expression minor. Vary the three angular momenta by \(\epsilon e\) there on the corrected unit shell, keeping initial positions fixed, using the positive radial root. The first variation of the radial pair is zero, and that of the angular momenta is the constant vector \(e\) in this chart. The angular position variation \(\theta_e\) at meridian position \(s\) satisfies
\[
                        \partial_s\theta_e=G_*(s,v)e .
\]
This is an identity on a small regular annulus. Select three expressions with independent angular differentials at \(s_0,v\). Their angular derivative matrix along the meridian is Laurent polynomial in \(Y=e^{is}\) by AST. Their corrected variation signals are also Laurent polynomials, since the unit frequencies in (SA4) are from one fixed list, independent of the variation. More explicitly the actual periodic signals have only those Fourier coefficients, and taking the first variation under the finite-period Fourier integrals preserves this assertion. Any chosen expression decomposes into finitely many weights.

Inverting this matrix on the annulus gives \(\theta_e\) rational in \(Y\), allowing poles at isolated values. Hence \(G_*e=iY\,d\theta_e/dY\) holds meromorphically and has zero constant Laurent coefficient at \(Y=0\). Use three independent \(e\)'s. There is no integral along a real contour passing through poles. The same initial annulus works generically in \(v\) because a rank-four minor is nonzero on a dense open set, and these are rational identities. Since the corrected matrix is bounded by the preceding scaling argument, it tends to zero at \(Y=0\) and at \(Y=\infty\) by its dependence on \(z\).

## 4. Inertia and spectral arithmetic

The imaginary-slice sign is
\[
                   -G(it,v)\succeq0
\]
at generic real \(t,v\), for the **original** cometric. The sign is from multiplying the continued radial metric by \(-1\) to restore a positive radial line element at \(s=it\). In [GI §§3–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/geo_inertia.md) the crossing test uses [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md) for the original Laplacian, and its generic-line argument takes place in the full initial-state variables before specializing to meridians. In particular the test does not infer an inertia statement from determinant parity alone. The determinant order and the odd-jet constraints on the continued Gaussian cometric both enter. Those hypotheses are available from finite spectral support of the original gradient descendants, including the nonzero constant projection of a power of their real Gram determinant. None of these identities has to hold for the corrected Laplacian.

Passing to large positive \(t\) in the sign gives \(-A\succeq0\). One may pass along generic pairs with \(v\) in a compact neighborhood on which the rational leading denominators are nonzero. [STA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md) gives the zero diagonal of \(A\). Its use of ST is substantive: a simple axial zero of \(1+A_{ii}\sin^2s\) alone would be insufficient if a transverse pole were present in the joint chart. With ST the simple zero gives a noncharacteristic divisor of the original determinant, excluded by SI. Now \(|A_{12}|^2\le A_{11}A_{22}=0\). This fixes the sign and the entire correction.

Apply GI at the other pole. In the original angular coordinates the continued point corresponds to \(s=\pi-it\), so \(z=-\cosh t\). The orthogonal direction transfer of AST is independent of \(s\) and contributes only a real invertible angular congruence. Consequently \(-G\) is semidefinite generically on both real ends in \(z\). A real symmetric \(1/z\) coefficient would change sign on a fixed real test vector unless zero. Thus \(G=O(z^{-2})\). Its determinant has a nonzero generic leading coefficient because it is nonzero on the ordinary real chart. Its order is at least six and even by its fixed sign at both ends. This proves (SA9) including the possibility that the coefficient matrix of \(z^{-2}\) has deficient rank.

For (SA10) the exact spectral statement concerns the **reached** eigenspaces. For each finite spectral word, polynomial interpolation realizes any one spectral filter on the finite set of energies then present. Closure under measured multiplication ensures that this can be repeated. Finite words generate a dense linear span in the reached Hilbert space, invariant under spectral projections, so projection onto a finite-dimensional reached eigenspace spans it exactly. The original Laplacian in an ordinary rational chart has rational coefficients, including the drift since it uses the logarithmic derivative of the volume density. All marks are polynomial in the ordinary sphere model by AST. The resulting eigenvectors are rational. This argument needs no polynomial restriction of a reached eigenvector.

At a generic direction the meridian Laurent series begins with \(Y^{-n}b(v)\), \(b\ne0\). Its exponent is integral, since both \(\sin s\) and \(\cos s\) are Laurent polynomials. Write \(\det G=Y^{2Q}\widetilde d(v)(1+O(Y))\) with \(\widetilde d\ne0\). Angular differentiation preserves the order estimates away from the generic coefficient zeros and poles. The angular drift has order at least two since \(\partial_a\log\det G=O(1)\). With \(\partial_s=iY\partial_Y\), the radial part contributes
\[
 -(-in)^2+\tfrac12(2iQ)(-in)=n^2+Qn.
\]
Here the positive sign of the logarithmic drift in \(L=-\Delta_g\) uses \(\sqrt{\det g}=(\det G)^{-1/2}\). This proves \(\lambda=n(n+Q)\) and \(\sqrt{\lambda+Q^2/4}=|n+Q/2|\) with the stated sign. As a useful check the round case has \(\det G\) proportional to \((1-z^2)^{-3}\), giving \(Q=3\).

I found no gap in (SA1)–(SA10) conditional on the cited frozen theorems. The direct arguments of §3 avoid two potential dependencies without changing their conclusions. This review covers the periodic reduction and the arithmetic input to the wave argument. It does not independently certify the subsequent uniform trace estimates or reprove the nonperiodic exclusion.
