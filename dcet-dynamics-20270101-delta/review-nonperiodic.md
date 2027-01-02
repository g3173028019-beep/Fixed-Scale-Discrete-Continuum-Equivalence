# One reflected rotation and a rotation on its section

Use the hypotheses of [NM](nonperiodic.md) in reflected dimension three. Write \(S\) for the signed reflected three-sphere of the invariant metric on the total \(S^6\). The following weakens the two-field condition by requiring the second field only on a two-dimensional section.

**Theorem R.** Suppose \(S\) has a nonzero Killing field. If its Killing algebra is one-dimensional, let \(J\) be any coordinate mirror reversing a generator and put \(B=\operatorname{Fix}(J)\). Such a mirror always exists. If \(B\) with its intrinsic metric has a nonzero Killing field, then \(S\) is round, hence the total metric is round up to scale and equivariant diffeomorphism. In particular an example with exactly one reflected Killing field would require **every** such two-sphere section to have finite isometry group. The section field is not assumed to extend, preserve the circle radius, or act on the total metric.

For dimension at least two of the reflected Killing algebra, NM already gives the conclusion. The proof below uses the one-field assumption only to obtain a circle normalized by the mirrors. The main obstruction to extending a section symmetry is the scalar coefficient of its missing angular momentum. We determine this coefficient. A potentially noncommuting case leads to a nested Casimir correction, for which §6 extends the flatness argument of NM.

## 1. The global section for a single circle

The one-dimensional connected isometry group is a circle by compactness. Use a generator \(K\) with primitive period \(2\pi\). Every element of the sign group sends \(K\) to \(K\) or \(-K\). The character cannot be trivial: at a vertex the independent coordinate signs fix no vector or skew endomorphism, and a Killing field is determined by its one-jet. Choose a reversing coordinate mirror \(J\). Its fixed set \(B\) is a totally geodesic two-sphere. At its points \(K\) is normal to \(B\). Write \(K=f n\) for a global signed unit normal \(n\) to \(B\); thus \(f\) is analytic.

There is a zero of \(f\). Otherwise rotating the section would give a local isometry \(B\times S^1\to S\) for the pullback metric \(g_B+f^2d\theta^2\), impossible by compactness and simple connectivity of the target. At a zero, the nonzero skew derivative of \(K\) anticommutes with \(J_*\). It therefore rotates a two-plane spanned by \(n\) and a tangent to \(B\), with unit angular speed in absolute value. Indeed periodicity gives an integer speed; a larger absolute value would give a nonidentity group element with identity one-jet. In particular \(|df|_{g_B}=1\) there and the zero set is a compact smooth union of circles.

Take the closure \(D_+\) of any complementary component. Rotate it, collapsing the angular circle over its boundary. The resulting compact connected model maps by a local isometry onto \(S\). At the boundary this follows by ordinary normal exponential coordinates of the fixed curve: rotating the inward unit normal to the curve in \(B\) traverses the whole normal circle once. Thus the map is a diffeomorphism. The model retracts to its section \(D_+\) by forgetting the angle and choosing a fixed one, so \(D_+\) is simply connected. As a subsurface of the two-sphere it is a disc. This holds for every complementary component, forcing a single zero circle \(D\). The angular half-turn preserves \(B\) and fixes \(D\), acting as the normal reflection there. It exchanges the two sides. Thus \(B\) is exactly the signed double of the circle quotient. On its ordinary charts the reflected cometric is
\[
                       g_B^{-1}+C(x)\partial_\theta^2,
                  \qquad C=f^{-2}.                            \tag{R1}
\]
The two other original coordinate mirrors preserve \(B\), act as distinct intrinsic reflections on it, and preserve \(C\). This uses only normalization of the circle, not commutation with its oriented generator.

## 2. An intrinsic field makes the section a twisted round model

Assume \(B\) has a nonzero Killing field. It has a rotational metric with two ordinary poles. For completeness, choose a circle in its compact connected isometry group. A circle generator has a zero by the Euler characteristic. Each zero is a unit-speed rotation in primitive normalization and has index one, so there are exactly two. Elsewhere any isotropy element fixes the orbit tangent and preserves orientation, hence is the identity. An orthogonal geodesic therefore supplies the arclength interval between the poles. Write the metric as \(ds^2+a(s)^2d\psi^2\), pole distance \(L\).

The invariant expressions from the total space give a finite list of functions on \(S\) with full generic rank, whose gradient pairings also have finite trigonometric signals on every geodesic of \(S\) by [NM §1](nonperiodic.md). The meridians of every rotated copy of \(B\) are geodesics of \(S\) with common period \(2L\). Their signals have uniformly bounded Fourier degree as the meridian angle and the section angle vary, by closedness of each degree bound, Baire, and analyticity of each Fourier coefficient in those angles. The same finite list of frequencies thus suffices for the two angular derivatives, by differentiating the coefficients. Through a generic full-rank point in the coordinates \((s,\psi,\theta)\), invert the **three-dimensional** differential against the gradient Gram matrix along a meridian. This shows \(a^{-2}\) rational in \(e^{i\pi s/L}\). On that rotated section at least one restricted test is nonconstant. No Laplace identities on the section are asserted.

By (NM5), after rescaling,
\[
           g_B^{-1}=g_{\mathbb S^2}^{-1}+\kappa Z^2,\qquad
            Z=\partial_\psi,\quad \kappa>-1 ,
                                                               \tag{R2}
\]
where \((x,y,z)=(\sin s\cos\psi,\sin s\sin\psi,\cos s)\) are round coordinates. At \(\kappa\ne0\), every isometry preserves the rotation axis as a pole pair. Indeed the curvatures at the pole and equator are \(1+3\kappa\) and \(1/(1+\kappa)\), distinct in the admissible range. Two independent Killing fields on a surface would give transitivity: independent at a point they give a compact open orbit, and if everywhere collinear the Killing equation makes them constant multiples locally. Thus the connected isometry group is the axial circle, which is normalized by every isometry. Preserving its pole pair and the meridian orthogonality forces an isometry to have the form \((s,\psi)\mapsto(s\text{ or }\pi-s,\ \pm\psi+\psi_0)\). An involution with a fixed circle is consequently an equatorial or meridian reflection. For \(\kappa=0\) use any round frame adapted to the reflection with fixed circle \(D\).

In particular \(D\) is either \(z=0\) or, after choosing longitude, \(x=0\). At least one meridian reflection preserves \(C\): for the latter case use the reflection in \(D\), and for the former case use one of the two other, mutually distinct mirrors. The unit zero slope and evenness under the half-turn imply that \(C-C_0\) is analytic across the real sphere, where
\[
         C_0=\begin{cases}
               z^{-2},& D=\{z=0\},\\
               (1+\kappa y^2)/x^2,&D=\{x=0\}.
              \end{cases}                                      \tag{R3}
\]
Indeed the leading coefficient in a transverse coordinate \(u=z\) or \(x\) is \(|du|_{g_B^{-1}}^2\) on \(D\). The displayed extensions of those coefficients are even, so the remainder is regular. In the equatorial case take a meridian symmetry as the origin of longitude. The correction \(C-C_0\) is invariant under a meridian reflection in both cases.

## 3. An angular variation excludes finite poles

### 3.1. Polynomial sections and a primitive

On every rotated section the invariant expressions are polynomial restrictions on the round model (R2). Indeed for \(\kappa\ne0\) the base geodesic from a round orthonormal covector frame \((u,v)\) is the great circle followed by rotation of angular speed \(\kappa l\), \(l=Z(u)\cdot v\). For generic frames the two phases have irrational ratio. As in [NM §3.1](nonperiodic.md), finite-frequency time dependence and density imply finite Laurent support on their phase torus, by character averaging. Setting the second phase to one gives finite degree on a residual set of great circles. Baire and analyticity in frame and section angle give a uniform degree on all such circles and all rotated sections for this expression. The same conclusion is direct for \(\kappa=0\). Homogenization by antipodal parity then gives the polynomial claim.

In fact the dependence on \(\theta\) also has finite Fourier support. For the fixed finite-dimensional space of polynomial restrictions of bounded degree, a finite jet at any member of \(D\) is injective, by analyticity and stabilization of the decreasing jet kernels. That point is fixed by the circle, so in normal coordinates the jets as the section rotates depend trigonometrically on \(\theta\), by the linear action on the tangent space. This proves the assertion. Thus we may also use a nonconstant \(\theta\)-invariant test \(F\) polynomial on \(B\), with finite-frequency signals on all geodesics of \(S\). Take any real expression with nonzero angular derivative, which exists by full rank, and average its squared angular derivative over rotations. It vanishes on \(D\) and is nonzero elsewhere. Differentiation in the rotation angle and this averaging are finite linear combinations of rotations on the indicated finite Fourier space; rotating a test preserves the geodesic term bound.

Applying the polynomial assertion to all gradient pairings as well, inversion at a regular point shows \(C\) is rational on \(V=\{x^2+y^2+z^2=1\}\) over \(\mathbb C\). In particular the rational \(C-C_0\) has no polar divisor through the real locus by its analytic extension there.

Let \(x(t)\) now denote a base geodesic, and let \(\eta\) be the momentum of the auxiliary circle on \(S\). In (R1) the reduced base Hamiltonian is \(H_B+\eta^2 C/2\). At \(\eta=0\) the first variation of the base position in \(\eta\) is therefore zero, and \(\dot\theta=\eta C\). For a section test \(G\) with nonzero angular derivative the first variation is
\[
           \partial_\theta G(x(t),\theta_0)
                                   \int_0^t C(x(u))\,du .       \tag{R4}
\]
This variation has bounded Hankel rank at all ordinary initial states, by taking a difference quotient of two signals of uniformly bounded rank. The rank bound persists on complex initial data by the rational jet formulas of the metric and the polynomial section tests, fixing a generic \(\theta_0\). Thus (R4) is the germ of an entire exponential polynomial at any regular complex starting point. Since the first factor is entire along the explicit complex geodesic and generically nonzero as a germ, **the primitive of \(C\) along that geodesic is meromorphic**. In particular the residue of \(C(x(t))\,dt\) at a generic transverse intersection with a polar divisor vanishes. One can start a little before that intersection in complex time. For generic crossing data the prefactor is nonzero at some such nearby point, by transversality and nonvanishing on an open set. This argument does not assume actual completeness of the metric for complex times.

### 3.2. A pole would be a totally geodesic curve

Let \(D'\) be an irreducible component of the affine pole divisor of \(C-C_0\). It is unrelated to the real collapse mirror, so at a generic point \(C\) itself has a pole, say \(C=q^{-r}h\) with local smooth defining coordinate \(q\) and \(h\ne0\). Write \(A=g_B^{-1}\). On a complex geodesic from a point of this divisor with initial covector \(v\) put
\[
      q(x(t))=\lambda t+\mu t^2+O(t^3),\qquad
                      \lambda=dq(Av).
\]
Whenever \(\lambda\ne0\), the residue calculation is rational in the velocity jet and holomorphic in the local coefficients off \(\lambda=0\). It holds identically by the preceding generic test. A simple pole already gives the impossible residue \(h/\lambda\). If \(r\ge2\), the coefficient of \(t^{-1}\), multiplied by \(\lambda^{2r-1}\) and restricted to \(\lambda=0\), is
\[
                   (-1)^{r-1}\binom{2r-2}{r-1} h\,\mu^{r-1}.
\]
Only the term taking the first correction \(\mu t/\lambda\) exactly \(r-1\) times can contribute. Thus every tangent initial velocity has zero second derivative of \(q\). Where \(A\) is nonsingular this says the curve is totally geodesic, including a possible null tangent. Indeed the geodesic spray is tangent to \(q=\dot q=0\) there.

The only degeneracy of \(A\) is at complex latitudes \(1+\kappa(1-z^2)=0\), if \(\kappa\ne0\). They have nonzero sine and cosine and the angular inverse coefficient \(\csc^2s+\kappa\) has a simple zero. Thus the radial normal is noncharacteristic. At zero radial momentum and nonzero angular momentum the radial acceleration there is nonzero, contradicting the same \(\mu=0\) conclusion. No such component can be a pole.

### 3.3. Every remaining algebraic geodesic curve meets the real sphere

Use the round identification for the initial covector \(v\), \(u\cdot v=0,\ u\cdot u=1\), with bilinear complex dot product. The geodesic is a round geodesic followed by the commuting rotation of speed \(\kappa l\). The resulting curve stays in \(D'\) at all complex times, by analytic continuation of its polynomial defining equations from the totally geodesic arc. Put \(X_\pm=x\pm i y\).

For \(\kappa l=0\) a nonnull round geodesic lies in a two-plane through the origin. Its intersection with the quadric is an irreducible conic, containing a real point since a complex linear equation in three real coordinates has a nonzero real solution. The conic is contained in \(D'\) by the identity theorem. A null line \(u+tv\) also meets the real sphere: the real and imaginary parts of the null direction are orthogonal of equal positive length, and the complex orthogonal complement of \(v\) is spanned by \(v\) and a real unit normal \(n\). Thus \(u=\pm n+cv\).

For \(\kappa l\ne0\) a null round covector would give \(z(t)=u_z+t v_z\) and \(X_+(t)\) a linear polynomial times \(\exp(i\kappa l t)\). Here \(v_z\ne0\): a planar null vector orthogonal to the planar part of \(u\) would have zero planar angular momentum. The exponential-linear coordinate cannot be algebraic over \(\mathbb C(z)\), by its essential singularity at infinity. This rules out a null round covector on the algebraic curve.

Otherwise normalize \(v\cdot v=1\) by affine time scaling. If \(z\) is constant it is zero and the equator meets the real locus. For nonconstant \(z(t)\), set \(w=e^{it}\). Then \(z\) is a nonconstant Laurent polynomial in \(w\). Since \(D'\) is algebraic of dimension one, \(X_+\) is algebraic over \(\mathbb C(z)\), hence over \(\mathbb C(w)\). But it is \(w^{\kappa l}\) times a nonzero Laurent polynomial. Finite monodromy forces \(\kappa l\in\mathbb Q\), so \(l\) is real.

If \(l^2\ne1\), translate the complex time origin to write
\[
       z(t)=A_0\cos t,\qquad A_0^2=1-l^2,\qquad
       X_\pm(t)=b_\pm(l\cos t\pm i\sin t)e^{\pm i\kappa l t},
                            \quad b_+b_-=1 .
\]
These follow from orthonormality and the planar determinant at \(t=0\). For \(|l|<1\), use \(t=i\tau\), \(|\tanh\tau|<|l|\). For \(|l|>1\), use \(t=\pi/2+i\tau\), \(|\tanh\tau|<1/|l|\). In both intervals \(z\in(-1,1)\) is real and \(X_+ X_-=1-z^2>0\). The modulus ratio tends to zero and infinity at the opposite ends by the two distinct vanishing linear factors. At ratio one the point is real.

Finally if \(l^2=1\) and \(z\) is nonconstant, then \(z=c w^\sigma\), \(\sigma=\pm1\), \(c\ne0\). Before the rotation the two planar coordinates are Laurent linear in \(w,w^{-1}\), with product \(1-c^2w^{2\sigma}\). One of them must be a nonzero multiple of \(w^\sigma\). If this is \(X_+\) before rotation then \(l=\sigma\) by the determinant, and otherwise \(l=-\sigma\). After rotation that coordinate is a constant times \(w^{(1+\kappa)\sigma}\). Choose a branch with \(z\) real increasing from zero to one. This coordinate tends to zero at the first end since \(1+\kappa>0\), and to a nonzero finite value at the other. The other coordinate does the reverse in modulus ordering, by the product identity. Again there is a real point. This contradicts absence of real points of \(D'\) in every case.

Thus \(C-C_0\) is regular on the smooth affine quadric and is a polynomial restriction. No factoriality of this two-dimensional quadric is required.

## 4. No polynomial correction of positive degree

Let \(P=C-C_0\). Suppose it has minimum representative degree \(N>0\) and the nonconstant angular-invariant test \(F\) of §3 has minimum degree \(L>0\). Take
\[
                   s=-i\log(1/\epsilon)+v,\qquad
                   \eta=\epsilon^{N/2}.
\]
Here \(\epsilon\downarrow0\) is only a complex coordinate parameter in a jet identity. Then
\[
 \epsilon^N P\to e^{iNv} c(\psi),\qquad
 \epsilon^L F\to e^{iLv} h(\psi),
\]
where \(c,h\) are nonzero Laurent polynomials in \(e^{i\psi}\). Indeed the leading sections are evaluated on the open part of the null conic parametrized by \((\cos\psi/i,\sin\psi/i,1)/2\). A homogeneous top term vanishing there is divisible by the ambient quadratic form and could be removed by the unit quadric identity.

The scaled \(C_0\) contribution tends to zero with derivatives away from a finite set of angles, by (R3). In the reduced Hamiltonian of §3 the limiting equations for the base are
\[
               v''=-\tfrac{iN}{2}c(\psi)e^{iNv},\qquad
               \psi''=-\tfrac{\kappa}{2}c'(\psi)e^{iNv}.         \tag{R5}
\]
For \(\kappa=0\) the limiting longitude is constant for bounded initial momenta. For \(\kappa\ne0\) arbitrary initial angular velocities are possible. These equations follow by convergence of the Hamiltonian to \((p_v^2+\kappa p_\psi^2+c(\psi)e^{iNv})/2\); in the first case keep the momentum equation as part of the limiting system.

Every signal \(e^{iLv}h(\psi)\) along this limiting system has the same uniform finite-rank Hankel test. The jet identities hold first at the ordinary regular data by the invariant geodesic signal bound, then at the complex scaled data by rational continuation, and persist on taking limits. The limiting Hamiltonian and tests are holomorphic even at angles omitted because of \(C_0\), so the same identities hold there by continuation. Each fixed-order variation in the initial conditions also gives an entire germ: an order-\(j\) directional derivative is a limit of \(j+1\) term finite differences with uniformly bounded Hankel rank at that order. Products of scalar normalizing constants leave these ranks unchanged.

If \(\kappa=0\), fix any longitude with \(ch\ne0\). For \(\kappa\ne0\) choose a complex longitude \(\psi_0\) with \(c'(\psi_0)=0,\ c(\psi_0)\ne0\). Such a longitude exists since \(P\) is invariant under a meridian reflection. After an angular shift, \(c(\psi)=p(\cos\psi)\) for a polynomial \(p\). Use 0 or \(\pi\) unless both endpoint values vanish. If they do, the roots of \(p\) account for at most \(\deg p-2\) zeros of \(p'\) with multiplicity, so \(p'\) also vanishes away from those roots. A nonzero constant \(p\) is immediate.

For the selected constant longitude there is a solution
\[
            v(t)=\frac{2i}{N}\log(1+\lambda t),\qquad
                      \lambda^2=N^2 c(\psi_0)/4\ne0 .
\]
If \(h(\psi_0)\ne0\), the signal is a nonzero multiple of \((1+\lambda t)^{-2L/N}\), impossible for an entire germ. Thus only \(\kappa\ne0\) and a zero of \(h\) of finite order \(j\ge1\) remain.

**Why vanishing at the critical longitude does not help.** Put \(w=1+\lambda t\). The first longitude variation \(u\) at the chosen solution satisfies
\[
                    u''=-\tfrac{\kappa}2 c''(\psi_0)w^{-2}u.
\]
All its solutions are available by varying the initial longitude and its velocity. In the \(j\)-th derivative of the test along any such variation, terms below the \(j\)-fold first variation drop out. Hence \(w^{-2L/N}u^j\) must extend to an entire function of time for **every** solution \(u\). Let \(d_1,d_2\) be the two indicial roots, satisfying
\[
             d(d-1)=-\kappa c''(\psi_0)/(2\lambda^2),
                      \qquad d_1+d_2=1 .
\]
If they coincide, the logarithmic solution \(w^{1/2}\log w\) contradicts entirety. If they differ, polarization in the two first variations shows that each
\[
                   w^{-2L/N+i d_1+(j-i)d_2},\qquad 0\le i\le j ,
\]
must be entire, where \(i\) is the integer index. Both roots must then be real and strictly positive by the two endpoint exponents. Consecutive exponents require \(d_1-d_2\in\mathbb Z\), impossible for distinct positive numbers summing to one. This excludes every positive \(N\), proving \(C=C_0+c_*\) for a constant \(c_*\).

## 5. The possible intrinsic metrics

The original rotated section model of \(S\) now gives explicit round coordinates. The quotient by the auxiliary circle replaces the two coordinates of its plane by their signed radius. Conversely split the coordinate transverse to \(D\) into the pair \((X_1,X_2)\) with its auxiliary angle. This identifies the smooth filled model with the usual three-sphere. In tubular coordinates the signed radius is an odd analytic function of signed normal distance with nonzero derivative, and the other coordinates are even. Thus the on-axis identification and its inverse are smooth.

If \(D\) is equatorial, (R1)–(R3) give the round cometric plus \(\kappa\) times the square of the rotation of the other coordinate pair and \(c_*\) times that of the auxiliary plane. This is [NM model 1](nonperiodic.md). In particular there are two independent fields in this case.

If \(D\) is meridional, use ambient coordinates \((X_1,X_2,y,z)\) and \(x^2=X_1^2+X_2^2\). Denote the rotations in those coordinate planes by \(Z_{ij}\), with \(y\) the third coordinate. The two additional terms from the twist are
\[
        \kappa\left((x p_y-y p_x)^2+
                            \frac{y^2}{x^2}p_\theta^2\right)
              =\kappa\big(Z_{13}^2+Z_{23}^2\big)
\]
on covectors. Consequently the reflected cometric has form
\[
       A=g_0^{-1}
              +\kappa\sum_{1\le i<j\le3}Z_{ij}^2+\alpha Z_{12}^2,
                            \qquad\alpha=c_*-\kappa.             \tag{R6}
\]
This model could have only one connected rotational direction. The next step uses the total geometry. The two-dimensional field on \(B\) alone was not assumed to lift.

## 6. Excluding the nested correction by the total equations

The flatness mechanism of [NM §§3.1–3.4](nonperiodic.md) works for (R6), with the following changes. The angular Casimir and the inner axial Hamiltonian commute, although the corresponding rotation matrices at one fixed frame need not commute. On a round orthonormal frame \(u,v\), write \(u',v'\) for the first three coordinates and
\[
       A'=v'{u'}^\mathsf T-u'{v'}^\mathsf T,\quad
       l^2=|u'|^2|v'|^2-(u'\cdot v')^2,\qquad
       l_0=u_1 v_2-u_2 v_1
\]
with bilinear products in complex coordinates. Use the ordinary great-circle phase, then the rotation in the first three coordinates generated by \(A'/l\) of speed \(\kappa l\), then the axial rotation with speed \(\alpha l_0\), omitting zero corrections. Rotate the frame, not only its position. The middle motion preserves \(A'\) and \(l_0\). The last conjugates \(A'\) and preserves both speeds. Therefore the phase maps acting on **frames** commute: applying the axial rotation first conjugates the matrix used for the middle rotation. They have inverse given by negated phases. They are Laurent algebraic on the root cover \(l\ne0\).

The speeds \(l,l_0\) vary jointly over an open set. For example take \(u=e_1,\ v=\cos b(\cos h\,e_2+\sin h\,e_3)+\sin b\,e_4\), with \(b,h\in(0,\pi/2)\). Then \(l=\cos b,\ l_0=\cos b\cos h\). A local integral relation with the round speed would extend to a polynomial identity after multiplication over both signs of the square root, impossible on these examples. The same reasoning applies to either nonzero correction alone. The polynomial and rationality step, Laurent factor argument and constructibility of (NM3) therefore apply verbatim, using irreducibility on the chosen component of the square-root cover. As in NM, at a generic point of any divisor the vector \(u'\) is nonzero and generic round tangent velocities have \(l^2\ne0\). If \(u'\) is isotropic but nonzero choose \(u'\cdot v'\ne0\) and cancel the tangent pairing with the fourth coordinate, which is then nonzero.

There is one extra issue in the vector residue step of NM. The full determinant need not be invariant under the outer rotation group. In round coordinates on the affine three-quadric it equals
\[
       H_1H_2,\qquad
       H_1=1+\kappa(1-z^2),\qquad
       H_2=H_1+\alpha(X_1^2+X_2^2),
\]
as seen by separating the radial direction and the two tangents to the sphere of the first three coordinates. The formula extends by regularity. On \(H_1=0\), \(A\,dH_1=g_0^{-1}dH_1\ne0\) generically, since \(\kappa>-1\) and the zeros are simple. On a component of \(H_2=0\) away from \(H_1=0\) the outer-only cometric is invertible. The axial correction annihilates the conormal of every such component, since the axial circle preserves each component. Hence that conormal is also not killed by the full \(A\). If a component is shared use the first test. This verifies the transversality for the incidence argument at a generic point of every divisor, without assuming an incorrect larger symmetry.

More explicitly, for each nonzero total weight the logarithmic one-form of NM has \(A\)-image with at most simple poles by varying the incident round unit tangent. Its vector residues are fixed multiples of the \(A\)-images of the corresponding conormals by the same finite-valued ratio test. Subtract those logarithmic forms on the factorial affine three-quadric. The remaining \(A\)-image is regular, so its pairing with the advanced round covector is Laurent in the phases. The logarithmic-derivative identity bounds that Laurent polynomial at each coordinate end, hence makes it constant in the phases. The remaining form is a Killing form on the real metric. Averaging over the original sign group kills it by its one-jet at the vertex, but preserves its derivative. The independent weights therefore give vanishing of all original angular curvatures.

Finally write \(z=\cos s\) and the first three coordinates as \(\sin s\) times a point of the ordinary two-sphere, with polar axis \(y\) and angles \((h,\theta)\). The base cometric becomes
\[
        \partial_s^2+(\csc^2s+\kappa)
            (\partial_h^2+\csc^2 h\,\partial_\theta^2)
                          +\alpha\,\partial_\theta^2.
\]
If \(\kappa\ne0\), a finite complex latitude with \(\sin^2 s=-1/\kappa\) gives a simple elementary order in the \(h\) direction even when the other entry vanishes too. In the flat total gauge the \(s\)-lines lift to geodesics. Continuing the full rank expression matrix and its gradient pairings as in [NM §4](nonperiodic.md) gives the meromorphic vertical block at this latitude. The odd-order obstruction in NM §2 applies and excludes it. Thus \(\kappa=0\), and any remaining nonzero axial coefficient is excluded by NM model 1. This proves Theorem R by [HS](higher-sphere.md).

## 7. All reflected cohomogeneity-two actions with a symmetric section

**Theorem R+.** In arbitrary reflected dimension \(m\ge3\), suppose the connected reflected isometry group has cohomogeneity two. In the graph of [NM §6.1](nonperiodic.md) there are then three cliques. Keep coordinate 0 and one coordinate in each of the other two cliques. The two-sphere \(B\) fixed by all remaining sign changes is totally geodesic. If its intrinsic metric admits any nonzero Killing field, the reflected and total metrics are round as in Theorem R.

We give the details because an auxiliary angular group may have several noncommuting generators, and a derivative computed intrinsically on a submanifold need not be a measured expression.

### 7.1. Reduction to three signed coordinates

Write the block sizes as \(d_0,d_1,d_2\) with \(\sum_i d_i=m+1\), and let \(b_i\) be the retained coordinate in each block (\(b_0=0\)). Call a block active if \(d_i\ge2\). Use the groups of [NM §6.1](nonperiodic.md). The first acts on the orbit through the vertex by the standard rotations of \(S^{d_0-1}\), carrying the global normal sign frame with it. The other two act on the respective normal blocks and fix the orbit. For \(d_0=2\) the arclength rotation has primitive period by the frame argument there. For \(d_0>2\) the restriction to the orbit is faithful by the one-jet argument with the same frame and is onto the connected round rotation group by dimension and compactness. The remaining groups have faithful standard normal representations at the vertex. Distinct groups commute. Their isotropy subgroups fixing the retained axis at this reference configuration fix \(B\) pointwise: they fix the vertex and act trivially on its two retained tangent directions, hence fix their geodesics. The normal frame along the first orbit gives the same statement for its isotropy.

For each omitted coordinate \(k\) in block \(i\), let \(K_{ik}\) generate the rotation in the \(b_i,k\) plane, normalized as above. Along \(B\) it lies in the normal sign line for \(k\), by its character under the omitted signs. Its norm is the same for all \(k\) of a given block by isotropy. Write this norm as \(|f_i|\), using a signed component. At ordinary points of \(B\) these fields are perpendicular to one another and to \(B\). Near an ordinary angular orbit, pullback by the commuting groups gives
\[
                     g_B+\sum_{i\ {\rm active}} f_i^2\,g_{S^{d_i-1}} .
                                                               \tag{R7}
\]
Indeed the map from each standard sphere of angular directions is defined using the stabilizer just described. At the retained direction its tangent basis maps to the fields \(K_{ik}\), and the angular group transports the displayed orthogonal metric to every other direction. This calculation requires only a local isometry on the open part. There are regular points near the vertex by the normal tube description.

For each individual \(K_{ik}\), keep coordinate \(k\) as well as the three retained coordinates and fix the other signs. This gives a totally geodesic three-sphere. The field is tangent to it since it commutes with the other omitted signs. It is nonzero there by the value or infinitesimal rotation at the vertex, and its normalization is primitive on this three-sphere, for the first clique by the initial orbit and for the other cliques by the initial rotation speed. Its reversing mirror inside the three-sphere has fixed set \(B\). Thus §1 gives a single zero circle \(D_i\) for \(f_i\), with unit normal slope. The half-turn of the field acts on \(B\) by the reflection in \(D_i\).

The two retained sign mirrors \(R_{b_1}, R_{b_2}\) act on \(B\) and preserve every \(f_i^2\) by the field characters. For each active \(i=1,2\), the corresponding half-turn agrees on \(B\) with \(R_{b_i}\) by its one-jet at the vertex. For active block 0 the half-turn exchanges the two vertices of \(B\) and commutes there with both other mirrors. It is therefore distinct from them. These statements apply also when some \(d_i\)'s equal one and no corresponding field is needed.

### 7.2. The intrinsic metric and all angular coefficients

Choose a full-rank point of the invariant expressions in the orbit patch of (R7), and the section of fixed angular directions through it. Rotations of the section are totally geodesic. If \(B\) has a field, apply the meridian inversion of §2 using **all \(m\) directions** at this point. Fourier coefficients along meridians are analytic in nearby angular directions and the initial meridian angle. Hence all the transverse derivatives needed to invert the full metric are trigonometric. This proves the rationality required in (NM5), giving (R2). The same calculation with the polynomial restrictions of §3.1 gives that every \(C_i=f_i^{-2}\) is rational on the affine two-quadric. To justify the transverse derivatives here, the polynomial degree on the rotated sections is bounded on a common angular patch by the same Baire argument. Coefficients in this finite-dimensional space depend analytically on the parameters by evaluation at a finite determining set.

Identify the three retained axes with the three coordinates \(x,y,z\) of (R2), in some order. Indeed in the round case the commuting distinct mirror reflections have orthogonal normals. In the twisted case the meridian and equatorial classification gives the same conclusion, completing an unassigned third axis if necessary. There is at least one meridian reflection preserving each \(C_i\). The correction (R3) appropriate for each active block is therefore defined.

Apply §§3–4 separately inside the three-sphere for each \(K_{ik}\). To ensure that a restricted test with a nonzero angular derivative exists there, rotate a full-rank test tuple by a fixed isometry taking a point of \(B\) to the ordinary full-rank point just chosen. The rotated tests still have the finite geodesic term bound. On restriction to this three-sphere their differentials have rank three there. The three-sphere metric is (R1) with that \(C_i\), rational already by the previous full-rank calculation. No intrinsic gradient test on the three-sphere is needed. We conclude \(C_i=C_{0,i}+c_i\) for one constant per active block.

### 7.3. Nested angular Casimirs

Relabel the blocks as \(X,Y,Z\) corresponding to \(x,y,z\), respectively. Denote the sum of squared rotations in a block \(I\) by \(C_I^{\rm rot}\), zero for a singleton. The cometric on the orbit patch agrees with
\[
    g_0^{-1}+\kappa C_{X\oplus Y}^{\rm rot}
                    +\sum_{I=X,Y,Z}\alpha_I C_I^{\rm rot},
          \qquad \alpha_X=c_X-\kappa,\quad
          \alpha_Y=c_Y-\kappa,\quad\alpha_Z=c_Z,                \tag{R8}
\]
omitting unused terms. This follows by summing the square of the rotation between each pair of coordinates in the first two blocks. Their cross sum is
\((x p_y-y p_x)^2+(y^2/x^2)C_X^{\rm rot}+(x^2/y^2)C_Y^{\rm rot}\).
Here \(g_0\) is the round metric on the full \(m\)-sphere.

This model is globally positive. The base twist is positive by \(\kappa>-1\). Relative to the round metric the internal angular factors have multipliers \(x_i^2 C_i\), positive off their mirrors with positive limits there by unit normal slope. These statements cover all points by the signed section and the angular orbits. The two compact analytic spheres are locally isometric on an open patch, hence globally isometric. Indeed a germ continues on uniform normal balls by the exponential formula and analytic equality of the metrics, using compactness for positive injectivity radii. Continue along paths and use uniqueness and simple connectivity to obtain a global local isometry, which is a covering and therefore a diffeomorphism.

The proof of §6 applies now to every active block at once. For each Casimir of dimension at least three use its angular moment matrix and the square root of its squared speed. For a two-plane use its signed angular momentum. Nested motion preserves all speeds and conjugates the outer moment matrix under an inner rotation; as before the frame operations commute. The speeds together with one have no local linear relation. Multiply a supposed relation over the square-root sign choices to obtain a polynomial identity. Test on a two-frame with its two vectors in \(X,Z\) separately to kill the constant, then in \(X,Y\) separately to kill the outer coefficient, then with both vectors in each active individual block to kill its coefficient. These tests work even if the particular frame has some zero speeds, because they test the polynomial identity. Generic velocities with all needed squared speeds nonzero exist at each generic divisor point as in NM §6.3: a vanishing whole position block of size at least two has codimension at least two. For an isotropic nonzero position block, a nonzero pairing with its velocity can be canceled by the complementary block, of squared length one.

For the residue transversality let \(r_I\) denote the squared length of the position in block \(I\). The only possible determinant factors are
\[
  H=1+\kappa(r_X+r_Y),\qquad
  H+\alpha_X r_X,\quad H+\alpha_Y r_Y,\quad 1+\alpha_Z r_Z ,
\]
with absent internal factors omitted. On \(H=0\) the conormal is unchanged by all rotations. Away from it, all inner corrections annihilate the conormal of any determinant component by its invariance under each inner rotation group, and the outer-only cometric is invertible. Thus the NM incidence, residue and Killing-form argument again gives flatness of the original connection.

If \(\kappa\ne0\), use latitude \(s\) between \(X\oplus Y\) and \(Z\). Inside \(X\oplus Y\) the angle between \(X\) and \(Y\) has cometric coefficient \(\csc^2s+\kappa\) with no cross terms. The inner corrections act only in their own spheres. At a complex zero this gives a simple elementary order, forbidden by NM §2. If \(\kappa=0\), split off each active block separately; a nonzero inner correction gives the same obstruction in each tangential direction of that block. All corrections vanish. This proves R+.

## 8. A one-vertex test producing the missing section symmetry

The intrinsic field assumption in R and R+ can be replaced by the following test. Suppose on \(B\) there is a real analytic quadratic geodesic integral \(I\), invariant under the two retained mirrors and not a constant multiple of kinetic energy. If it is scalar relative to the metric at **one** of their vertices, the conclusions hold. In particular one may use the restriction of an integral of \(S\) to this totally geodesic section, provided the restriction satisfies the hypotheses. An umbilic condition at the opposite vertex is unnecessary.

Here is the two-dimensional version of the polar integral observation shared by the semiclassical collaborator. Subtract a constant multiple of the energy so that \(I\) vanishes at the chosen vertex. The product of the two reflections has derivative \(-I_{\rm lin}\) there; invariance makes the first covariant derivative of the quadratic tensor vanish as well. Use geodesic polar coordinates with the arclength parametrization of initial directions and write
\[
             2H=p_s^2+D(s,\psi)p_\psi^2,\qquad
             I=a p_s^2+2b p_s p_\psi+c p_\psi^2 .
\]
Meridian conservation gives \(a=0\). The coefficient of \(p_s^2p_\psi\) in the bracket gives \(b_s=0\). But \(b=O(s)\), since the tensor norm is \(O(s^2)\) and the norm of \(d\psi\) is \(O(1/s)\). Thus \(b=0\), and the remaining equations are \(c_s=0,\ Dc_\psi-cD_\psi=0\). Multiplying the latter by \(s^2\) and passing to zero, using \(s^2D\to1\) in \(C^1\) of direction by normal coordinates, gives \(c_\psi=0\). Since \(c\) cannot vanish identically, \(D_\psi=0\). The local rotation extends to a global field as in §7.3. This proves the test.

Without any mirror invariance of the integral, the same proof works if its trace-free part and that part's first derivative vanish at any one point. Indeed the Killing equation then forces the derivative of its trace to vanish as well. This condition is equivalent in isothermal coordinates to a multiple zero of its holomorphic pure quadratic coefficient. The Poisson equation for the pure cubic term gives holomorphy directly.

Thus on a remaining cohomogeneity-two example every mirror-invariant quadratic integral restricting nontrivially modulo energy to the section must distinguish the two tangents at **both** vertices. The criterion concerns the section. It does not assert that such integrals extend from the section to the total sphere.

## 9. Any quadratic integral suffices on a nonperiodic section

**Theorem R2.** In Theorem R or R+, suppose the two-dimensional section \(B\) has nonperiodic geodesic flow, meaning there is no common unit period. It is enough that \(B\) have any analytic quadratic geodesic integral independent of the energy. No mirror invariance, scalar value at a vertex or independence of gradients on the entire section is required. A remaining nonperiodic section has only the energy among quadratic integrals.

Here is a useful independent surface statement. Let \(B\) be an analytic metric two-sphere carrying a finite analytic tuple of functions of rank two somewhere, with uniformly finite trigonometric signals along its geodesics, and with nonperiodic flow. Then every nontrivial analytic quadratic integral forces an intrinsic Killing field. In the application choose the rotated section through a generic full-rank point and transport back the restrictions of the rank tuple. This uses no Laplace equation on the section.

**Transfer of the term bound.** On the unit cotangent bundle let \(H\) be the kinetic Hamiltonian and \(I\) a nontrivial quadratic integral. Its restriction to this bundle is nonconstant. At regular values, each connected level component is a compact two-torus acted on transitively by the commuting flows of \(H,I\): their vector fields are independent, orbits are open, and the stabilizer of the transitive \(\mathbb R^2\) action is a full lattice by compactness. Components of regular values fill a dense subset by Sard and analyticity since any open set contains a point of nonzero differential.

Tori with dense \(H\)-flow are dense there. Take a transverse curve over a small interval of regular values. Two independent lattice vectors at one point continue smoothly as periods of the joint action by the inverse function theorem, solving the return in the two orbit directions at fixed integral value. These periods give a finite-cover angular chart on each nearby torus. The \(H\)-direction varies continuously in these lattice coordinates. If an open family had no irrational direction, the direction would be constant and rational on a subinterval. It would give a smooth positive period for the unit geodesics there. First variation of lengths for that family of closed geodesics makes the period constant, so the analytic time map would be identity on the whole connected unit bundle. This contradicts nonperiodicity.

On a torus with dense \(H\)-flow restrict a measured test to the torus. Its Fourier coefficients are the corresponding time means along \(H\), by uniform trigonometric approximation. Distinct characters yield distinct time frequencies, so the restriction has no more characters than the uniform term bound. Thus the same test has that term bound along **every** constant linear combination of the \(H,I\) flows on this torus. By density the derivative Hankel identities along any such combination hold everywhere on the unit bundle. The flows are complete there by energy conservation. Analyticity gives a global exponential polynomial from the finite-rank germ, and boundedness at both real time ends makes it a trigonometric polynomial.

**A vertical trajectory is impossible.** The trace-free part of \(I\) has a zero at some point \(x\): otherwise one of its ordered eigenlines would be a continuous line field on the two-sphere. Such a field lifts to a unit vector field by simple connectivity, impossible by Euler characteristic. Subtract a constant multiple of \(H\) to give \(J\) vanishing identically on the cotangent fiber over \(x\).

On its unit cotangent circle the Hamiltonian field of \(J\) is vertical, with velocity \(-\partial_x J(x,p)\). It is tangent to the circle and even under \(p\mapsto-p\). Its scalar angular speed is therefore odd, with zeros. If it is nonzero anywhere, there is a nonconstant trajectory on an open arc converging to a stationary endpoint in positive time. For any fixed geodesic time \(t\), every measured function of
\[
                         \pi G_H^t G_J^s(x,p)
\]
is trigonometric in \(s\) by commutation and the transferred term bound. Along this arc it has a limit at positive infinity, hence is constant by taking Fourier means. Therefore all geodesics with initial covectors on that arc have the same position readings at every \(t\). Analyticity in the initial direction extends this to the whole circle. The rank tuple is radial in a normal neighborhood of \(x\), contradicting generic rank two. Thus the vertical field is identically zero at \(x\), giving \(\nabla J(x)=0\) by polarization.

Now §8 gives a genuine rotation on \(B\), proving the statement and Theorem R2. A common candidate for \(I\) is the sum of squared frequencies in a generic scalar geodesic recurrence. It is an analytic quadratic first integral by the monic recurrence argument. A failure of the new test forces this sum, and every other analytic quadratic integral, to be a constant multiple of energy.

The transfer step uses nonperiodicity. For a completely periodic \(H\)-torus a trigonometric time trace at a single rational slope does not bound Fourier support transverse to that slope.

## 10. A periodic section with an active first clique

If the clique containing \(0\) is active in R+, an intrinsic field need not be assumed when **all section geodesics are closed**. This includes every periodic section in the one-field \(0i\) case of Theorem R. Write \(\tau\) for the auxiliary half-turn of the first clique acting on \(B\), and \(R_1,R_2\) for the two retained sign reflections. By §7.1, \(\tau\) exchanges the two vertices. It preserves both sides of each retained mirror: on the full reflected sphere the connected rotation furnishing \(\tau\) commutes with both retained signs and hence preserves each component of the complement of each mirror. This remains true on \(B\) at the half-turn. The commuting involutions therefore have fixed-point-free product \(R_1R_2\tau\): a fixed point would have to lie in both retained mirrors, and the two such points are exchanged.

The quotient is a smooth Riemannian projective plane with all geodesics closed. By [Pries' theorem](https://arxiv.org/abs/0710.0951) it has constant curvature. Hence \(B\) is round and R+ applies. In particular when the first clique is active, **any** nontrivial quadratic geodesic integral on \(B\) suffices, whether or not the section flow is periodic, by combining this argument with §9.

## 11. Audit of the nonperiodic symmetry argument

I find no substantive gap in [NM §§1–6](nonperiodic.md) under the inherited finite-signal, analytic continuation and [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md) hypotheses. The following points are important to the application above.

* The gradient rank argument in §1 uses a generic evaluation vector in a torus-stable finite family. At a point where every occurring weight component is nonzero, the isotropy acts trivially on the representation, so arbitrary conormals to the evaluation orbit do extend as invariant germs. Point separation at the vertices is unnecessary. In (NM1) the reduced magnetic acceleration is \(-\sum\eta_j B_jv\) in the stated convention. Its tensor derivative cancels the quadratic derivative of the mixed term with the indicated sign. The leading-order test against the simple eigenvectors only uses their values at the vertex. Simultaneous coordinate foliations are unnecessary.
* In §2, if \(H=x^l h\) is the horizontal Gram determinant, the normalized derivation has normal component \(x+O(x^2)\) and tangential components \(O(x^2)\). Dividing the field by \(\zeta=H^{1/l}\) gives a regular vector field with derivative one on \(\zeta\), so analytic transported coordinates exist. Taking powers of the restricted Taylor coefficients preserves generic differential rank. In the projected Gram matrix the tangential correction is right multiplication of \(P\) by an invertible matrix congruent to the identity modulo \(x\), besides the two changes of cotangent basis. Thus the *individual* elementary orders pass to the restricted field calculation. For an odd positive witness order \(b\), \(\gcd(2b,4b-4)=2\), including \(b=1\). The singular scaling excludes every vertical pole of order \(r\ge1\). Only then is the total cometric holomorphic for the indicial theorem SI.
* The phase freeing in §§3.1–3.2 uses a common generic real frame with no rational relation among the retained rates. For the frequency-difference argument, if the extreme classes had different quotient frequencies, the whole product of the two extreme exponential sums is nonzero by analyticity. Cancellation at individual difference frequencies is harmless. On the finite root cover, averaging the logarithmic derivative over deck transformations indeed gives the derivative of the norm product divided by the number of deck elements. The projection to frame parameters is constructible after clearing denominators and imposing their nonzero conditions. The countable choices of degree and root order suffice for Baire on a full-dimensional real patch.
* In §3.3 the generic transversality requirement is \(A\,dq_D\ne0\), weaker than a nonzero square of this conormal. By varying the velocity on a Zariski open subset of its irreducible unit quadric, the pole order and leading vector are tested by linear pairings. The pullback of the divisor is transverse in the time direction. The bounded-degree norm product gives a finite set of possible residues; other irreducible factors not contributing a pole are regular in their logarithmic derivative at the generic incident component. A rational function with finite image on an irreducible open set is constant. This justifies the principal-vector subtraction without assuming a global meromorphic section of the angular bundle. The affine quadric is factorial in the dimension range used for this subtraction. Our separate surface argument in §3 above only uses normality.
* At fixed frame in §3.4 each logarithmic derivative is bounded at the two ends in one variable over the field of the other variables, since the derivation is diagonal on the Laurent monomials. Thus the remaining Laurent polynomial really is constant in every variable. Conservation on a dense family of real velocities and homogeneity give the Killing equation. The sign average kills its one-jet while preserving its exterior derivative.
* For (NM5), the test obtained by angular averaging is a finite linear combination of rotated squared differences because the uniform meridian list bounds the degrees of the direction jets at the pole. The integrated local time behaves as \((s-s_*)^{(r+2)/2}\) times a unit. Nonidentity local monodromy cannot vary continuously inside the finite symmetry group of the nonconstant analytic test. The energy comparison then forces the reflection, with derivative \(-1\) and \(r=2\). A nonreal reflection center would give a nonreal period of the finite trigonometric test. The logarithmic solution at infinity has the displayed sign and coefficient, and its negative exponent contradicts entire continuation.
* In §§5–6 the distinction between an orbit of positive dimension and the isotropy representation at the vertex is essential. A field with edge \(0i\) has a pure value there, whereas an edge \(ij\) fixes the vertex. For two value fields, restricting to the common two-sphere excludes a transitive abelian closure. At a collapse of a warped factor the normal-direction map has injective derivative by Jacobi uniqueness and lies in the normal sphere by differentiating orthogonality. The possible extra covering degree in dimension one is excluded by the primitive period and the identity one-jet argument. The simultaneous collapse would cover a sphere by a product of positive-dimensional spheres, and the repeated collapse of the same factor gives a compact product model, both impossible. In the two independent Casimir case the two angular groups genuinely commute. The conjugation amendment in §§6–7 of this note is needed for the nested case only.

These arguments leave a cohomogeneity-two action unresolved when its section has no continuous symmetry, no one-vertex test as in §8, and, in the nonperiodic case, no nontrivial quadratic integral. They do not classify the reflected three-spheres with a finite isometry group.
