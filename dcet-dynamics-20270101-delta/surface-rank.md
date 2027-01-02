# The missing surface entry in the dimension rectangle

**Theorem SR2.** For a closed connected smooth Riemannian surface with ordinary probability volume, a nonconstant **complete** low Laplace band of gradient rank one admitting finite directed placement under the concentration and mixed-gap hypotheses has a realization on a smooth circle. Thus its minimum smooth dimension among unweighted smooth realizations is **one**. In particular the entry \(d=2,k=1\) with minimum smooth dimension two cannot be added to [DR](dimension-rectangle.md). This obstruction uses the entire first eigenspace. A selected round height on \(S^2\) has the different minimum two, as in DR.

The proof uses the trigonometric and complex pole tests in [PH-1](horizontal.md) and [GR §§1–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/geo_rank.md). The important geometric restriction is that the transverse Jacobi determinant of a surface is a single scalar Jacobi field. All real zeros have multiplicity one. At the complex poles GR supplies exactly the conditions for trivial local monodromy away from the two real end values. The following argument needs no classification of exceptional orthogonal polynomials.

## SR2.1. One complete normal family

Take a real eigenbasis \(f_i\) of the nonconstant band with \(f_1\) in the first positive eigenspace. Choose a regular value of \(f_1\) and one connected level circle. Use arclength \(u\) on this circle, unit normal \(\nabla f_1/|\nabla f_1|\), and write \(\Psi(u,t)\) for the complete normal geodesics. In a small tube all marks are functions only of \(t\). Indeed their differentials and that of \(|\nabla f_1|^2\) are parallel to \(df_1\) by rank one. Nearby levels remain connected in the tube and integrating the reciprocal gradient length gives transverse arclength.

By PH each of these normal signals is trigonometric on the whole time line. Their agreement in a tube therefore makes the full list independent of \(u\) for all time. By the common-frequency conclusion of GR, after a constant rescaling of lengths the joint list \(F_i(t)=f_i(\Psi(u,t))\) consists of trigonometric polynomials of least common period \(2\pi\). Use the correspondingly rescaled positive energies \(\lambda_i\). The normalization changes neither the rank nor the dimension question.

Along each normal geodesic the transverse variation is a perpendicular parallel unit field times a scalar Jacobi solution \(w_u(t)\), normalized to one at the starting circle. It has only simple zeros by uniqueness. Away from its zeros the induced metric is \(dt^2+w_u(t)^2du^2\). The eigen-equation yields
\[
       \frac{w_u'}{w_u}=B(t):=-\frac{F_1''+\lambda_1 F_1}{F_1'},
          \qquad F_i''+B F_i'+\lambda_i F_i=0 .                  \tag{SR1}
\]
These are identities wherever the quotients are defined. Consequently every real pole of \(B\) is a zero of every \(w_u\), and conversely every such zero forces a simple pole of residue one by the first identity. The solutions \(w_u\) agree throughout: they agree initially, and their ratios are constant between consecutive zeros and fixed by equality of the one-sided first derivatives at each simple zero. Write \(w\) for the common solution. The notation \(t=0\) for the starting circle may now be shifted as convenient.

In the rational Laurent variable \(z=e^{\mathrm i t}\), \(B\) is bounded at zero and infinity by the two extreme nonzero coefficients of the real polynomial \(F_1(t)\). At a nonreal complex time pole, the first alternative of GR Test B is impossible. Indeed evenness of a nonconstant real trigonometric polynomial about a complex center implies that center is real, by comparing the absolute values of its extreme Fourier coefficients. Thus at each such pole \(B\) has even integer residue and \(V=B'/2+B^2/4\) has no simple term in the **time variable**.

## SR2.2. No real pole

In this case \(B\) vanishes identically. Indeed the mean of the rational function \(V\) around the real period is its value at \(z=0\), by residues applied to \(V(z)\,dz/z\). All other residues inside the unit disk vanish by the preceding time-variable assertion. At \(z=0\), the derivative \(B'=\mathrm i z\partial_z B\) vanishes and \(B(0)\) in the Laurent variable is purely imaginary by (SR1), using the lowest exponent of \(F_1\). Hence \(V(0)\le0\). But its real-period average is the nonnegative mean of \(B(t)^2/4\). Thus \(B=0\).

It follows that the law is precisely the law of the tuple \(F_i\) on a round circle. To see this without postulating any global orbit fibration, restrict the differential words in \(L,M_{f_i}\) on \(1\) to the original open tube. They agree there with the circle calculation by (SR1). All such words have finite spectral support by PH. Every polynomial identity of the differential words valid on the circle therefore holds globally by unique continuation of finite spectral sums. Each heat gap on a given word vector can be replaced on the circle by interpolation at its finite spectral support; the annihilating polynomial identity transfers, so the same replacement works upstairs. Finally projection to the constant by finite interpolation on the resulting vector gives the identical mean. This proves all mixed word identities. The circle need only provide smooth marks, as required for the minimum smooth dimension in DR.

## SR2.3. Real poles give a smooth spherical cover

Suppose there is a pole, and take it to time zero. Since its residue is one, GR Test B forces every mark to be even there. Thus \(F_i=P_i(\cos t)\) with \(P_i\) polynomials, and \(B\) is odd at zero and at \(\pi\). Every other real pole is another joint reflection center. Two reflections compose to a translation, so by primitivity of the joint period the only possible real poles modulo \(2\pi\) are \(0,\pi\).

Use the consecutive pole times \(0,T\), with \(T=\pi\) if both poles occur and \(T=2\pi\) otherwise. Choose the original regular level in such an interval, reversing time if needed. The map \(\Psi\) collapses the whole level circle at each end to a point since its \(u\)-derivative vanishes there. The outgoing unit directions at the first point, as functions of \(u\), trace its unit tangent circle at the constant nonzero speed \(|w'(0)|\). This follows by commuting the two variation derivatives at the collapsed endpoint. Thus they give a covering of that tangent circle. Repeated initial directions give identical geodesics, so we may parametrize by the angle \(\theta\) on the tangent circle itself, traversed once. The metric on the interior becomes
\[
               dt^2+W(t)^2 d\theta^2,\qquad
               W(t)=|w(t)|/|w'(0)| .
\]
At the other endpoint the incoming directions also give a constant-speed covering. It has degree of absolute value one: two coincident final directions would give the same geodesic backwards and thus the same initial direction. Consequently \(W'(0)=1,\ W'(T)=-1\). Near both ends the map is a smooth local isometry by ordinary polar exponential coordinates, because the end direction parametrizations are circle isometries. This gives a smooth sphere mapped by a local isometry onto the surface, onto by compactness and connectedness. In particular the map is a covering and the sphere is the universal cover.

Each covering transformation preserves the two-point set of poles. These are the isolated critical points of the lifted \(f_1\), since any interior critical points occur on whole latitude circles and \(F_1\) is a nonconstant trigonometric polynomial. A nonidentity deck transformation cannot fix a point, so there is at most one, and it exchanges the poles. It therefore carries the radial distance \(t\) to \(T-t\). If \(T=\pi\), such an exchange would give \(F_i(\pi-t)=F_i(t)\) for every mark and hence the smaller joint period \(\pi\), impossible. If \(T=2\pi\), all functions of \(\cos t\) descend, as does every radial test obtained by even reflection at \(t=\pi\). Here \(W\) is even about \(\pi\) by (SR1) and oddness of \(B\).

## SR2.4. An integer test for the radial ordinary differential equation

Set \(x=\cos t\) on \(0<t<\pi\) and write \(W_x/W\) for the logarithmic derivative in this variable. It is rational in \(x\) by (SR1) and the polynomial formulas for the marks. It is \(O(1/x)\) at complex infinity, again by (SR1). The equation at a trial energy \(\lambda\) is
\[
 (1-x^2)Y''+
       \big[-x+(1-x^2)W_x/W\big]Y'+\lambda Y=0 .                \tag{SR2}
\]
At \(1\) the logarithmic derivative has residue \(1/2\), from the simple zero of \(W\) in \(t\). At \(-1\) its residue is \(\kappa/2\) with \(\kappa=1\) when \(T=\pi\) and \(\kappa=0\) otherwise. Every other finite pole is simple with even integer residue, since the variable change is unramified there. Thus
\[
       W_x/W=b/x+O(x^{-2}),\qquad
                 b\in(1+\kappa)/2+2\mathbb Z .                  \tag{SR3}
\]
The exponents at an endpoint in powers of the distance in \(x\) are \(0,0\) at a pole and \(0,1/2\) at a regular end. At infinity the two powers \(x^n\) are specified by \(\lambda=n(n+b)\).

**All other finite singularities are apparent for every \(\lambda\).** In the local time coordinate \(y\), the meromorphic gauge \(\exp(\frac12\int B\,dt)\) is single-valued since the residue is an even integer \(2s\). Conjugation gives \(-\partial_y^2+V\), with leading coefficient \(l(l+1)y^{-2}\), \(l=\max(-s,s-1)\). The coefficients at powers \(-1,1,\ldots,2l-1\) vanish by GR Test B. For the Frobenius solution \(y^{-l}\sum_{j\ge0}a_j y^j\), the indicial recurrence has nonzero denominator up to \(j=2l\), and all odd \(a_j\) up to that index vanish by induction. The right side at the only resonance \(j=2l+1\) is therefore zero, including the case \(l=0\). The two local series exist without logarithms and converge by the regular-singular Frobenius theorem. Both are meromorphic, proving trivial monodromy.

**Claim.** For every integer \(n\), \(\lambda=n(n+b)\) is nonnegative. In the two-pole case it is a smooth radial eigenvalue on the sphere. In the one-pole case it has a nonzero solution regular at \(t=0\) and either even or odd at \(t=\pi\).

Indeed the monodromy \(U\) at \(x=1\) is a nonidentity unipotent matrix. There is one analytic solution with nonzero constant term, and reduction of order gives a logarithm in the other solution: the Wronskian is proportional to \(1/(W\sqrt{1-x^2})\), with a simple pole there. Let \(V_-\) denote the monodromy at \(-1\), using a common basepoint in \((-1,1)\). It is likewise unipotent at a collapsed end, otherwise an involution of eigenvalues \(1,-1\). The latter two lines correspond to even and odd continuations in the regular variable \(t-\pi\), by the exponent pair and odd drift.

When \(n\) is integral the product \(UV_-\) has trace \(2\) for \(\kappa=1\) and zero for \(\kappa=0\). In fact the other exponent at infinity is \(-b-n\), all other finite monodromies are trivial, and the eigenvalues of the inverse infinity monodromy are thus \(1,1\) or \(1,-1\), respectively. In a basis with \(U=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) we have \(\operatorname{tr}(UV_-)-\operatorname{tr}(V_-)=(V_-)_{21}\), which must vanish. Hence the regular line at \(1\) is also a monodromy eigenline at \(-1\). This proves the stated endpoint conditions. Integration against the conjugate solution with weight \(W\,dt\) gives \(\lambda\ge0\) since the boundary terms vanish. At a collapsed end an analytic function in \(x\) is smooth radially.

Taking \(n=\pm1\) shows \(-1\le b\le1\). By (SR3) only \(b=1,-1\) are possible in the two-pole case and only \(b=1/2\) in the one-pole case.

## SR2.5. The first eigenvalue forces the round metric

If \(T=\pi\) the sphere is the surface itself. For either allowed \(b\), energy \(2\) occurs by the claim. The measured \(f_1\) has first positive energy, so \(\lambda_1\le2\). The polynomial \(P_1\) of degree \(N\ge1\) has
\[
                        \lambda_1=N(N+b)
\]
by its leading term at infinity. Thus \(N=1\) if \(b=1\), and \(N=2\) if \(b=-1\). In the latter case the only possible extra finite pole of \(W_x/W\) is the single real root \(z_0\) of \(P_1'\), by (SR2). Both endpoint residues are fixed, so the extra pole is necessary and has residue \(-2\); in particular \(z_0\notin[-1,1]\). Partial fractions force
\[
                   W(t)=C\sin t/(\cos t-z_0)^2 .
\]
The two absolute endpoint slopes cannot both equal one. This excludes \(b=-1\).

If \(T=2\pi\), use \(n=-1,1\) for \(b=1/2\), obtaining energies \(1/2,3/2\) in the endpoint claim. If either solution is even at \(\pi\), it gives a positive eigenvalue at most \(3/2\) on the surface after reflection. If both are odd, take their two restrictions on \([0,\pi]\). They are orthogonal by the Dirichlet boundary condition at \(\pi\) and the regularity at \(0\), and every nonzero combination has Rayleigh quotient at most \(3/2\). Choose one with zero weighted mean and reflect it evenly at \(\pi\). The reflected radial function is \(H^1\) and descends through any deck exchange of the two poles. It has the same Rayleigh quotient and zero mean. Thus \(\lambda_1\le3/2\) also in this case, which forces \(N=1\).

We are left with \(N=1\) in all cases. Then \(W_x/W\) has no other finite poles, so the two endpoint residues, the decay at infinity and the slope at zero determine \(W\). For \(T=\pi\), \(W=\sin t\). For \(T=2\pi\), \(W=2\sin(t/2)\). These are round metrics of radii one and two respectively. A freely acting group on the round two-sphere is trivial or antipodal: any nonidentity rotation fixes a point, and a fixed-point-free orthogonal involution is minus the identity. In the spherical case the complete first eigenspace gives the three coordinates, of gradient rank two. In the antipodal case the complete first eigenspace gives all traceless quadratic forms on sphere coordinates, also of gradient rank two since \(x\mapsto xx^\mathsf T\) is immersive on the sphere. Both contradict the rank-one premise. This excludes real poles and completes the proof of SR2.

## SR2.6. Audit of the higher-dimensional rectangle

The construction of DR passes the mixed-time checks. The quotient identifies an odd angular mode with a half-integral first translation frequency, of extra cost at least \(1/4\). For the untwisted modes the energies are exactly the indicated integral Fourier costs. Pullback of the compact radial and circle product gives both the ordinary heat and the measured multiplications. Its kernel is positive and continuous by compact orbit averaging, and its entire band through energy one is the specified one. Thus the directed upper and the reversible spectral upper are applied on the **reached quotient**, without low hidden frequencies in the implementation. The independent monomials and gradient rank give the respective lower bounds in the hypotheses of DR. The pole Hessian calculation keeps the sign \(B^2=-B/m\), with trace \(-1\), and the circle differentials then contribute \(k-1\) independent kernel directions.

The F1 argument extends to the finite alphabet by including each allowed mark at each word slot; no scalar mixing assumption is needed. At depth two the positive energies are among \(1,2,4,2(m+1)/m\), with repetitions or omissions harmless. Thus the F1 bound \(2m_2+1\le9\) is valid in units of a single tick. The stronger three-gap argument and the check of the trace-free angular perturbation for sphere dimensions at least three are in [the height selector](height-selector.md). Neither finite-gap certificate should be read as requiring those nine or three numerical settings to fit inside a prescribed compact interval: the all-mixed law supplies the mixed-time conclusion, and the finite protocols use consecutive multiples of one available tick.

One endpoint wording refinement is useful. At an isolated spherical pole with no circle directions the generated gradients all vanish, so the only horizontal initial velocity there in the strict \(E_x\) convention is zero. Meridian passages through the pole arise by continuation from ordinary horizontal starts. This distinction leaves the unit signal rank and the covering exponent unchanged.
