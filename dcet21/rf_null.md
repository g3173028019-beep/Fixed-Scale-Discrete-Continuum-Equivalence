# The singularity of order two and a polar classification in dimension four

## 1. Result

**Theorem RN.** On \(S^4\) and \(\mathbb{CP}^2\), assume an effective isometric two-torus action. Suppose its orthogonal connection on the interior of the orbit disk is flat, or equivalently the orthogonal complement to the principal orbits is integrable. At a complete nonconstant Laplace band with a gradient embedding, the minimum in the two high-rank settings of [BR](rf_round.md) is five exactly on the round and Fubini–Study metrics up to scale and the relevant equivariant diffeomorphisms. Otherwise it is infinite. In a prescribed finite positive list of rank \(r\) this exclusion applies only in \(n<r\).

The new ingredient is to force the reflected orbit curvature to be constant. The order-two case of [RD](rf_divisor.md) is especially sensitive, because the induced Laplacian on the orbit is weighted by angular volume. We extract a conformal Killing field and a quadratic Killing tensor by examining the geodesic recurrence on the complex null cone.

## 2. Inputs at the surface level

Use the reflected orbit sphere \(S\) and sign group \(W\) of BR. Under the model hypothesis the residual invariant functions in the gradient algebra descend to analytic functions on \(S\), of rank two somewhere and closed under gradient products. Their evaluations separate the chamber. Indeed horizontal lifts of reflected geodesics are geodesics, and analytic normal charts on the reflected surface follow from [AQ §2](lead_analytic.md) using the radial invariant Jacobian and its nonzero gradient determinant. This argument applies to the smooth reflected orbit metric since the invariants and their gradient entries have entire trigonometric radial restrictions. In the flat gauge the signed section gives analytic restrictions also for the functions of nonzero torus weight. On the regular chamber one can take analytic horizontal sections by the same local isometric arguments as RD. Along each reflected geodesic the section lifts globally with fixed phases, expressed in the signed coordinates. Thus in the following proof all continuation in the initial Fermi chart uses the flat gauge.

Apply the meromorphic Jacobi construction of [GS §§2–3](geo_surfaces.md) on a generic base geodesic in the interior, using two independent radial invariant functions \(u,v\), their gradient products and the angular data of RD. If any pole of the meromorphic curvature occurs then there is a nearby Fermi coordinate patch with
\[
                 2H=P^2+p T^2,\qquad p=x^2 h(t,b),\qquad
                  x=t-a(b),\quad h(a(b),b)\ne0,                  \tag{RN1}
\]
by RD. Here \(P,T\) are the cotangent components of the radial Hamiltonian. The local argument below only needs (RN1), a generic analytic horizontal expansion for the radial functions, and the existence of two independent ones on the continued patch. Angles and the weighted spectral hypothesis need not enter it further.

## 3. Recurrences on the full and null phase spaces

Let \(f\) be one of the real invariant functions from the gradient algebra. Write \(X\) for the Hamiltonian geodesic vector field of \(H\) on the reflected surface \(S\). The infinite Hankel matrix on the initial jets \(a_j=X^j f\) has finite rank at every state with a uniform bound. Its minors vanish identically above that bound. This remains true in complex cotangent coordinates wherever \(H,f\) have holomorphic continuation. We use the following elementary recurrence facts.

On a connected complex phase patch, work over the field of meromorphic germs and let \(r\) be the rank of the Hankel matrix. When \(r>0\) the first \(r\) shifted columns are independent and the leading \(r\times r\) block is nonsingular over that field. Indeed a dependence of successive columns propagates by shifting, so the maximal initial independent list has length \(r\), and the same holds for rows. If the leading block had a dependence the column dependence would hold on all rows by spanning. There is a unique monic least recurrence
\[
          p_f(X)f=X^r f+\sum_{l=1}^r c_l X^{r-l}f=0,
           \quad
       X^{j+r}f+\sum_{l=1}^r c_l X^{j+r-l}f=0\quad(j\ge0).
\]
Differentiating and subtracting the shifted equations gives \(Xc_l=0\). The coefficients are homogeneous of velocity degree \(l\) wherever fiber scaling is available and are analytic at every holomorphic phase point, including at singular Hankel matrices. For this last step the ring \(R\) of holomorphic germs is integrally closed and Noetherian. The \(R\)-module spanned by the shifted \(r\)-vectors of the jets is finitely generated in \(R^r\) and full rank over its fraction field. It is preserved by the companion matrix. The characteristic polynomial of its action on any finite generating list gives a monic annihilator for that matrix over the fraction field. Hence all its eigenvalues and their elementary symmetric functions are integral over \(R\). The rational coefficients thus lie in \(R\). This is the argument of [AC §3](audit_rc.md) applied also on the null line bundle. For \(r=0\) take polynomial one and zero traces.

On real phase space the homogeneous extensions across the zero section are fiber polynomials. Write \(\Sigma\) for the sum of the squares of the roots of the full recurrence, a global real quadratic polynomial first integral (zero allowed), equal to \(c_1^2-2c_2\) with undefined coefficients taken zero. The roots here use the time derivative, without division by \(i\). The Fermi continuations of the full coefficients above are meromorphic by the jet formulas and holomorphic around (RN1), since \(f\) is holomorphic there and the Hamiltonian is holomorphic, even though its quadratic form is now degenerate.

On an oriented analytic surface the complex null lines in each complexified cotangent fiber are defined by the two eigenlines of the Hodge star. Each is invariant under the geodesic equation by conservation of \(H=0\). Restrict the Hankel matrix separately to the two null line bundles and use its own least recurrence on each. On real base charts the coefficients are complex-valued analytic germs in the base and polynomial in the complex scalar along the null line, by the preceding argument in the complexified base charts. The two root sums \(T_+,T_-\) are conjugate in this sense. They define a real fiber-linear function \(T_0\) by the direct sum of the two complex lines. On each line it is a first integral. Consequently \(T_0\) is a conformal Killing integral, since the quadratic polynomial \(\{H,T_0\}\) vanishes on both null lines and is a multiple of \(H\) pointwise. Its vector field is invariant under \(W\), since an isometry fixing \(f\) preserves the two recurrence systems, exchanging the two if it reverses orientation.

For continuation to (RN1), first go from the initial real chart through regular complex \(t\)'s avoiding zeros and poles of the metric and of the relevant detecting minors, then to the branch of a null line in (RN1). Choosing a square root of \(-p\) labels each branch. One can use a path in a single \(t\)-plane, shrinking the \(b\)-neighborhoods over a finite chain of disks, since these exceptional sets are analytic and discrete on a generic line. A nonzero minor on the regular patch cannot vanish on a later open patch by analytic continuation. At \(x=0\) the formulas \(P=\pm i x\sqrt h\,T\) give two separate smooth parameter charts \((t,b,T)\) for the null branches. The restricted vector fields are holomorphic there. Thus each of the two generic least recurrences along this continuation has analytic extension by the same local ring argument. The labeling can be interchanged without affecting any real conclusion.


## 4. Linearization at a complex equilibrium

At a fixed point \(w_0\) of a holomorphic vector field \(X\), every root of the specialized least recurrence lies in the additive monoid generated by the eigenvalues of \(dX(w_0)\). Here is a proof allowing rank drop at \(w_0\). The module \(\mathcal M\subset R\) spanned over local holomorphic germs by the \(X^j f\) is finitely generated and stable under \(X\), but the least recurrence on its fiber might have smaller rank than the ambient recurrence. We instead use the recurrence module with formal generators \(1,Y,\ldots,Y^{r-1}\) and the quotient relation \(p_f(Y)=0\), evaluating powers \(Y^j\) as \(X^j f\) by a linear map. The coefficients of \(p_f\) are \(X\)-invariant.

Suppose a root \(\lambda_*\) at \(w_0\) is outside the monoid. Separate its root cluster by a small circle and analytically split \(p_f\) into two monic coprime factors, using invertibility of the differential of polynomial multiplication at coprime factors. Their coefficients are \(X\)-invariant by uniqueness of the factorization and invariance of the coefficients of \(p_f\). The same is true of the Bézout projectors to the two factors, taken modulo \(p_f\), by the analytic inverse of their resultant matrix. Apply the projector onto the unwanted cluster to \(f\), interpreting \(Y\) as \(X\). The result \(g\) is a holomorphic germ annihilated by the monic cluster factor applied to \(X\). If \(g\ne0\), let \(g_j\) be its least-degree nonzero homogeneous Taylor term at \(w_0\). On degree \(j\) the induced linear derivation has eigenvalues sums of \(j\) eigenvalues of \(dX(w_0)\), with repetition. This follows by triangularizing that matrix. The constant-coefficient cluster factor at \(w_0\) is invertible on this degree, contradicting its annihilation of \(g_j\). Hence \(g=0\). The complementary factor then annihilates \(f\) and all its shifts, contradicting minimality over the field of germs. This proves the root assertion.

At the equilibrium \(x=P=0,\ b=b_0,\ T=\tau\ne0\) in (RN1), the full vector field has eigenvalues \(\lambda,-\lambda,0,0\), where \(\lambda=i\sqrt{h(a(b_0),b_0)}\,\tau\ne0\). Indeed \(x'=P+O(x^2),\ P'=-x h\tau^2+O(x^2)\), \(b'=O(x^2)\), \(T'=O(x)\). On the branch \(P=i x\sqrt h\,T\) the eigenvalues are \(\lambda,0,0\). Thus full roots at the equilibrium are integer multiples of \(\lambda\), and the null roots on this branch are **nonnegative** integer multiples. For the particular invariant
\[
             f=\det\Gamma((u,v),(u,v))=pJ^2
\]
the order \(j=2+2\operatorname{ord}J>0\) gives the nonzero null root \(j\lambda\). In fact the vector field on this branch has \(x'=\lambda x+O(x^2)\), \(b'=O(x^2),\ T'=O(x)\). Inserting the first nonzero \(x\)-coefficient of \(f\) into its recurrence gives this assertion, for generic \(b_0\). The same root is present in the full recurrence since that equation restricts to the null branch.

On a connected small equilibrium patch the integer multisets above are constant by continuity of polynomial roots as multisets. Consequently the null root sum is \(j_1\lambda\) for some positive integer \(j_1\), and the full sum of squares is \(j_2\lambda^2\) for some positive integer \(j_2\). On the null branch both quantities are first integrals. Their identity
\[
                       \Sigma=c\,T_0^2,\qquad c=j_2/j_1^2>0      \tag{RN2}
\]
holds throughout a neighborhood there. Indeed a holomorphic first integral vanishing on this equilibrium patch would have to vanish identically nearby, since its first nonzero \(x\)-coefficient of positive order \(a\) would have derivative coefficient \(a\lambda\) times itself. Apply this to the difference, with \(T_0\) interpreted as the chosen null root sum. In particular the latter sum is not identically zero.

Continue back on the chosen line bundle to a real patch, then use complex conjugation for the opposite null line and analytic continuation over the real sphere. The resulting real conformal Killing field \(Y\), defined by \(T_0(p)=p(Y)\), is nonzero and \(W\)-invariant. The quadratic integral satisfies
\[
                         \Sigma=c\,p(Y)^2+\mu(q)|p|_g^2          \tag{RN3}
\]
for a smooth real function \(\mu\), since the difference vanishes on both null lines.

## 5. Reflection geometry

At a vertex two distinct orthogonal mirrors meet. The only vector fixed by both reflections there is zero. A nonzero conformal vector field on a sphere has at most two zeros, counted with multiplicity. Indeed in local oriented isothermal coordinates its complex component is holomorphic by the conformal Killing equation. Its isolated zeros have positive integer index and the sum is two. Thus the triangle is impossible.

In the bigon the two zeros are simple and these are all the zeros. The derivative of \(Y\) at each vertex is a nonzero real multiple of the identity. It commutes with each of the two reflections there, so its conformal linear derivative has no rotation part. On the punctured sphere consider the one-forms dual to \(Y,J_0Y\) in the basis of these two fields, with \(J_0\) the positive quarter turn. In a conformal coordinate where the field has holomorphic component \(f(z)\), their complex combination equals \(dz/f(z)\), so they are closed. The real part has zero period about each pole by the real nonzero derivative. The imaginary part has a nonzero period \(L\) up to sign, by the residue theorem. Integrating gives coordinates \((s,\phi)\) in \(\mathbb R\times(\mathbb R/L\mathbb Z)\). They are global. The map is locally invertible and proper, because the real logarithmic divergence at both ends sends compact sets into bounded-away-from-pole regions. It is onto by openness and closedness, a covering by properness, and of degree one in absolute value by the period about a pole. In these coordinates
\[
             Y=\partial_s,\quad J_0Y=\partial_\phi,\quad
               g_S=\rho(s,\phi)(ds^2+d\phi^2),\quad
                          \rho=|Y|^2\to0
\]
uniformly at each end.

The integral (RN3) is \(c p_s^2+2\mu H\) for \(H=(p_s^2+p_\phi^2)/(2\rho)\). Hamilton's equations give \(\dot p_s=H\rho_s/\rho\). Setting the derivative of the integral to zero yields \(\mu_s=-c\rho_s,\ \mu_\phi=0\). Thus \(\rho_s\) is independent of \(\phi\), and vanishing of \(\rho\) at infinity makes \(\rho\) independent of \(\phi\). The reflected metric is rotational, with round-angle form
\[
                   du^2+a(u)^2d\psi^2,\qquad
                   0<u<L_0,\quad \psi\in\mathbb R/2\pi\mathbb Z
\]
after using meridian arclength and normalizing the rotational parameter. Here \(a(0)=a(L_0)=0\) and \(|a'|=1\) at the endpoints by smoothness and the simple zeros.

## 6. Rotational orbit metric

We include the argument that a rotational reflected metric in RN can only have simple complex zeros of the relevant inverse angular coefficient, up to the round case. The rotation need not act by isometries of the **original four-manifold**, so direct averaging of the original finite band under that rotation would require justification.

Instead, take a generic real meridian at angle \(\psi_0\) where two independent radial invariants \(u_1,u_2\) are regular somewhere. On that meridian their values and their derivatives with respect to the initial azimuth are trigonometric polynomials in \(e^{i\pi u/L_0}\). Indeed each meridian is a geodesic of period \(2L_0\), and the derivatives can be taken termwise after obtaining a common degree by Baire and analytic continuation in the meridian parameter, as in [BR §2](rf_round.md). Analyticity in these coordinates follows also by using the analytic normal exponential chart at the vertex, with arclength \(u\) and ordinary tangent angle, and then continuing along the meridian. The gradient entries of the radial invariants have the same property. The metric inversion identity
\[
             \det(\Gamma(u_i,u_j))_{i,j=1,2}
                 =a(u)^{-2}
                    \det\frac{\partial(u_1,u_2)}{\partial(u,\psi)}^2
\]
therefore makes \(D(u)=a(u)^{-2}\) a rational function of the meridian exponential.

The restriction of each such invariant function \(f\) to meridian variables is in fact a finite trigonometric polynomial jointly in the two variables. For fixed meridian degree \(N\), recover its coefficients by the first \(2N+1\) velocity jets at the pole \(u=0\) via Vandermonde inversion. Each such jet is a homogeneous polynomial in the unit tangent components \(\cos\psi,\sin\psi\), allowing a fixed choice of angular origin. Thus only finitely many angular frequencies occur. In particular, averaging \(f\) over the rotations of the reflected metric is a **finite** linear combination of translates. The resulting functions are radial and trigonometric on every reflected geodesic, since these rotations are isometries of the reflected metric.

The family of these averages separates the meridian interval \([0,L_0]\). Indeed the original invariant functions separate the chamber and are uniformly dense in its continuous functions, by Stone–Weierstrass. Continuous functions of \(u\) are invariant under both mirrors, which are the two reflections through meridians of the rotational metric by construction of the conformal cylinder. Thus they are uniformly approximable after taking the same rotation averages. Every average is an even \(2L_0\)-periodic trigonometric polynomial. This use of additional isometries does not assert finite **spectral** support of the rotation averages in the four-manifold.

Put \(\beta=\pi/L_0\), and take any nonconstant average \(f(u)\). The rotational surface equations give
\[
                       \dot u^2=E-D(u)
\]
for angular momentum one and variable squared speed \(E\). For every complex \(E\), the analytic germ of \(f(u(t))\) starting with regular nonzero \(\dot u\) extends to an entire exponential polynomial. Indeed the finite Hankel identities hold for all real initial states and continue meromorphically in \(u\) and polynomially in the velocities. The initial jets therefore give an entire exponential polynomial as in BX Section 5. For continuation of this argument along a complex path in \(u\), one simply restarts at any desired regular point with the chosen complex initial velocity.

Suppose \(u_*\) is a finite pole of \(D\) of order \(m\ge1\). Local affine time \(t\) obtained by integrating \((E-D)^{-1/2}du\) from that point is a nonzero unit times \((u-u_*)^{(m+2)/2}\), with the indicated choice on a slit disk. Thus a loop about \(t=0\) replaces \(u\) by an analytic germ \(\zeta_E(u)\) fixing \(u_*\), of derivative \(\exp(4\pi i/(m+2))\ne1\). To see this explicitly, take the local coordinate \((u-u_*)\) times the analytic unit raised to \(2/(m+2)\). The loop simply rotates that coordinate. For all \(E\) in a small disk this construction is analytic also in \(E\). Every radial rotation average satisfies
\[
                     f(\zeta_E(u))=f(u),
\]
by entirety of its composition with the local solution. More explicitly, choose one ordinary value \(u\) sufficiently close to \(u_*\) and the corresponding nonzero \(t\) on the branch. The exponential polynomial determined by the jets there continues the composition around the loop and returns to the same value. This works for every nearby \(u\).

For a single nonconstant \(f\) the analytic symmetry germs fixing \(u_*\) are finite. They are rotations in a coordinate extracting the first nonconstant order of \(f-f(u_*)\). Hence \(\zeta_E\) is independent of \(E\), say \(\zeta\). The differential equation gives
\[
                     (\zeta')^2(E-D(u))=E-D(\zeta(u)).
\]
Varying \(E\) forces \((\zeta')^2=1\). Thus \(m=2\), \(\zeta(u)=2u_*-u\), and \(D\) is even about that pole. Composing this reflection on the averages with their evenness at zero shows that \(2u_*\) is a common period of every average. A nonconstant real trigonometric polynomial cannot have a nonreal period by independence of its nonzero frequencies. The separating property on \([0,L_0]\), together with the common period \(2L_0\), forces every common real period to be an integer multiple of \(2L_0\), since any shorter positive period or its complement modulo \(2L_0\) identifies two points of this interval. Thus the finite poles of \(D\) occur precisely at the meridian endpoints and their translates. Their principal parts are fixed by smoothness there.

Finally \(D\) has no pole at either end of the exponential cylinder \(z=e^{i\beta u}\). Otherwise by evenness take degree \(m>0\) at \(z=\infty\). Put \(u=-i\log(1/\epsilon)/\beta+v\), and use angular momentum \(\epsilon^{m/2}\). The limiting equation is \(v''=-(i m\beta/2)c e^{im\beta v}\), \(c\ne0\). A nonconstant radial average with largest degree \(n>0\), multiplied by \(\epsilon^n\), tends in all initial jets to a nonzero multiple of \(e^{in\beta v}\). Choosing \(v=(2i/(m\beta))\log(1+\lambda t)\) with \(\lambda^2=m^2\beta^2 c/4\) gives a non-entire test germ proportional to \((1+\lambda t)^{-2n/m}\), contrary to the same finite Hankel argument.

Thus the rational function \(D-\beta^2\csc^2(\beta u)\) has no pole anywhere on the exponential sphere and is constant, say \(\kappa\). If \(\kappa\ne0\) then \(D\) has a finite **simple zero** at some complex \(u\), because \(\kappa=-\beta^2\) would contradict strict positivity at the real equator. In meridian Fermi coordinates this is \(p=D\) with \(k=1\). The proof of RD applies directly to these coordinates. The radial invariants and all torus character amplitudes are holomorphic along meridians with parameter-neighborhood continuation because the flat gauge supplies the signed section on the sphere. Each restriction is periodic on the continued meridian and trigonometric by the original four-dimensional frequency property. Its degree is locally uniformly bounded by Baire and analyticity in the parameter as above. A meridian for which the chosen Jacobians do not vanish identically exists by rank. RD excludes the simple zero. Consequently \(\kappa=0\), so the orbit metric is round. This finishes the rotational case.

## 7. Conclusion

If a branch divisor in a generic base geodesic occurred, Sections 4–6 would imply the reflected sphere was round, impossible for a branch of its Jacobi quotient. Therefore the Gaussian curvature extends to an entire function along each generic base geodesic by (GS3). The translated exponential-polynomial compactness argument of GS Section 6 shows it is constant along each such geodesic. Hence its directional derivatives vanish on the dense regular set and therefore everywhere. This gives constant curvature on the sphere, positive by Gauss–Bonnet. Apply BR to obtain RN. \(\square\)
