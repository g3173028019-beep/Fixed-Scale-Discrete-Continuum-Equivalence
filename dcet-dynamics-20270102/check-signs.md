# Flags, wall reduction and a check of the sign classification

Use [the sign analysis](signs.md), including its full phase and analytic assumptions. Write \(k\) for the number of nonlinear actions, \(m=d-k\) for the linear torus dimension and \(b\) for the number of nonlinear supports that project to lines modulo this torus. The following are the main additions.

* **All \(k\) supports project to lines if \(b\ge k-2\)**, or if their successive projected spans can be ordered to have dimensions \(1,\ldots,k\). This rules out strictly nested chains of all the nonlinear supports for \(k\ge2\). See CF, CT and CW.
* Outside the line classification one can remove the \(b\) lines on a compact fixed component of dimension \(d-2b\). There remain \(k-b\ge3\) independent periodic roots, **all** still projecting with rank at least two. The residual torus has dimension \(m-b\ge1\), or at least two if \(k-b=3\). See §§4–5 and §8. Finite spectral identities enter on the original manifold.
* In particular, a projected plane cannot contain a projected line, even in the presence of arbitrarily many other nonlinear actions. The key step in §7 treats a moving complex zero whose normal might be null. Its characteristic equation and the curvature at two meridian positions prove incompatible on the compact frame bundle.

The independent check and the prime-period implication are in §6. Sections 1–2 give a second argument excluding the four-dimensional case with support ranks \(2,3,4\), starting at the two-sphere leaves and using §16 of the sign analysis. The reduction and the final periodicity obstruction were shared with its author, who obtained a parallel route starting at the three-dimensional leaf.

## 1. A preserved axis from a transverse rank deficit

Use the finite cover carrying the linear circle. Write \(q_i=2K_i\) and let \(J_i=\sqrt{q_i}\) on its positive locus. Normalize these pairs by fixed positive constants as convenient. Their positive-root flows have fixed periods and commute. Let \(\eta\) be the single linear momentum. Suppose \(D_1,D_2\) are minimal of ranks two and three, \(D_3\) has rank four and all horizontal ranks are at least two. By the compact maximum-rank leaf argument of signs §2, \(D_3=TX\) everywhere. In particular \(X\) has compact simply connected finite cover. The one linear momentum and the three nonlinear ones are independent generically. By signs §13 the first two generic leaf covers are round. As in signs §16 both \(q_2,q_3\) restrict to positive definite symbols on the two-dimensional conormal of \(D_1\), proportional by a fixed positive constant. The linear circle is transverse to \(D_1\) and tangent to \(D_2\).

Take a foliated box for \(D_1\), using transverse coordinates \(z\) and local round unit sphere coordinates \(y\) on the leaf. Such coordinates can be chosen analytically by normal exponentials of an analytic orthonormal frame along a local transverse section. The round radius is constant locally since the common period after lifting and doubling allows only a discrete list of positive round radii, and curvature depends analytically on the transverse position. Normalize \(q_1=|M|^2\) with \(M=y\times p_y\), identifying covectors by the unit round metric.

Commutation with \(q_1\) makes each coefficient of the polynomial \(q_2\) in \(p_z\) a first integral on the round leaf. The scalar terms in the leaf momenta are independent of \(y\), the degree-one terms are rotation fields and the degree-two terms are quadratics in \(M\). For the last two claims one can use the local plane argument in signs §16.1. A first integral is locally a function of \(M\) at nonzero speed. On the planes \(M\perp y\) it is of the indicated polynomial degree. Varying \(y\) along the same short geodesic tests the next derivative in an open set of directions at a fixed \(M\), hence that derivative vanishes. Polynomial uniqueness and homogeneity finish the argument.

Completing the square in \(p_z\) gives
\[
         q_2=g^{ab}(z)(p_a+A_a(z)\cdot M)(p_b+A_b(z)\cdot M)
                               +M^{\mathsf T}B(z)M .
\]
Here \(g^{ab}\) is positive definite. Since the total rank is three, the restriction of \(B\) to each moving plane \(M\perp y\) has rank one and is nonnegative. Its determinant is \(y^{\mathsf T}\operatorname{adj}(B)y\) in orthonormal plane coordinates. Thus \(\operatorname{adj}(B)=0\), and the nonzero \(B\) has rank one with positive coefficient. Write the remainder as \(b(z)(w(z)\cdot M)^2\) with \(w\) a local analytic unit vector and \(b>0\).

The horizontal fields in the completion of squares are lifts of \(\partial_{z_a}\) by infinitesimal rotations. Their brackets with the field of \(\ell=w\cdot M\) are tangent to \(D_1\cap D_2\) by involutivity of \(D_2\). Thus each resulting rotation is pointwise proportional to \(\ell\) on a sphere patch. The axes themselves are proportional since the cross products of two independent axes with \(y\) are nonparallel at generic \(y\). But the resulting axis is perpendicular to \(w\), being its derivative plus a skew rotation of \(w\). It vanishes. Changing the round frame analytically in \(z\) makes \(w\) constant and the lifted connection rotations multiples of \(\ell\). This is a cotangent change of coordinates including its induced shifts of \(p_z\).

In polar coordinates about that axis one has
\[
                q_1=p_x^2+P(x)\ell^2,\qquad P(x)=\csc^2 x,
\]
with \(\ell=p_\theta\). The second quadratic is independent of \(x,p_x,\theta\). Thus the \(D_2\)-leaves are \(x=\mathrm{constant}\) in the box, with one fixed round metric in the variables \(\theta,z\) after a constant normalization. The field of \(\eta\) is tangent to these leaves. Comparing coefficients in \(\{\eta,q_1\}=0\) shows that \(\eta\) is independent of \(x\) and commutes with \(\ell\). Both are independent Killing momenta on the local round three-sphere.

## 2. A periodicity obstruction in the round three-sphere chart

Write
\[
               q_3=a p_x^2+2p_x D+R .
\]
Commutation with \(q_2\) makes \(a\) a function of \(x\) only, \(D\) a Killing momentum on this sphere and \(R\) a quadratic first integral there, possibly parameterized by \(x\). Commutation with \(q_1\), using \(\{x,p_x\}=1\), gives successively
\[
 \partial_x a=0,\quad \partial_x D=0,\quad
 R=aP\ell^2+2\cot x\,\ell E+Q,\qquad
 E=\{D,\ell\},\quad \{E,\ell\}=-D,\quad\{Q,\ell\}=0 ,
\]
where \(Q\) is independent of \(x\). Indeed \(\partial_xR=aP'\ell^2-2P\ell E\), and the constant term of the bracket is \(2P\ell\{R,\ell\}-2D P'\ell^2\). Commutation with \(\eta\) makes all these coefficients invariant under its action.

The conormal of \(D_1\) is \(p_x=\ell=0\). Hence \(Q-cq_2\) is divisible by \(\ell\) for a positive constant \(c\). Its linear quotient is a Killing momentum on the round three-sphere commuting with \(\ell,\eta\), by the product rule. The centralizer of two independent commuting rotations there is their two-dimensional span. Consequently
\[
      q_3=a q_1+2p_x D+2\cot x\,\ell E+cq_2+b_0\ell^2+e\ell\eta .
                                                               \tag{CS1}
\]

If \(D=0\), then \(\ell\) commutes with all the quadratics and \(\eta\). It is an extra local Killing momentum for the original elliptic energy, a constant combination of these quadratics and \(\eta^2\). It continues to the compact simply connected finite cover. This contradicts the one linear direction, by the finite-cover argument in signs §18.3. In detail, on each generic dense geodesic torus every global periodic Killing generator on that cover acts by translations, since the torus is Lagrangian and the Killing momentum is constant there. The canonical one-form evaluates the momentum as a rational linear combination of the actions in period units. Countability gives a single combination on a patch. The independent square classes of the nonlinear quadratics over a generic momentum fiber forbid a fiber-linear expression involving any nonlinear root. Every Killing field in the compact isometry group is a linear combination of periodic generators.

Suppose \(D\ne0\). Use the two commuting three-dimensional rotation algebras of the round three-sphere. Concretely on the unit quaternions their fields arise from left and right multiplication by imaginary quaternions. They span the six-dimensional Killing algebra since the first jet bound for the dimension is six. Locally each Killing field is of this form by the same first-jet argument. A nonzero element in either factor has a one-dimensional centralizer within the factor. Since the two noncommuting fields \(\ell,D\) commute with \(\eta\), the latter belongs entirely to one factor. In the other choose momenta \(L_1,L_2,L_3\) for an equi-length basis with brackets normalized to unit structure constants, allowing a sign. The equation \(\{\{D,\ell\},\ell\}=-D\) gives
\[
            \ell=L_1+c_0\eta,\qquad D=d_0 L_2,\qquad
            E=\pm d_0 L_3,\qquad q_2=L_1^2+L_2^2+L_3^2
\]
after the allowed positive normalization of \(q_2\), with \(d_0\ne0\). Indeed the double bracket kills components along \(\eta\) and along the axis of \(\ell\), and on its orthogonal plane is minus the squared length of that axis in these bracket units.

We may test at a point with
\[
                     \eta=0,\qquad L_1=L_3=0,\qquad L_2=t>0 .
\]
The two quaternionic moment vectors differ by a rotation given by conjugation up to the convention of inversion, so the direction in the second factor can be chosen perpendicular to the axis of \(\eta\). This need not happen inside the starting coordinate patch. To continue that patch, choose an interval of \(x\) and a starting point on the round sphere common to the local charts. Follow the \(K_2\) exponential from it with \(p_x=0\) and the round initial covector to parametrize the round three-sphere minus its antipode by regular exponential coordinates. The ambient quadratic has complete flow. The resulting map is analytic in both \(x\) and the sphere position. All tensor pushforward identities continue by analyticity, since the sphere fields and (CS1) are regular throughout this region. In particular the pushforward of the continued original cometric is elliptic, so the map is a local diffeomorphism everywhere. The third quadratic is therefore positive definite here as well. A choice of the indicated position avoids the single omitted point.

At such a state also take \(p_x>0\). Both the value and differential of \(q_3\) agree with those of
\[
                       a J_1^2+2d_0 J_1J_2+cJ_2^2 ,
          \qquad J_1=p_x,\quad J_2=t
\]
at the state, because \(\ell,E,\eta\) vanish there and \(dJ_2=dL_2\). Positivity on the two-dimensional subspace of covectors spanned by \(p_x\) and the chosen \(L_2\)-direction implies \(ac>d_0^2\). The two vector fields of \(J_1,J_2\) are independent at this state by their radial and sphere projections. Their periodic actions commute with \(J_3\), so the same linear combination giving \(X_{J_3}\) holds throughout this two-torus orbit. The common period of \(J_3\) therefore makes
\[
            \frac{(a p_x+d_0t,\ d_0 p_x+ct)}
                 {\sqrt{a p_x^2+2d_0p_xt+ct^2}}
\]
belong to a countable set independent of \(p_x,t>0\), using the period lattice of \(J_1,J_2\) and the finite stabilizer of each such orbit. This continuous vector cannot be constant because \(ac>d_0^2\). The contradiction proves the exclusion.


## 3. A flag criterion in arbitrary dimension

**Theorem CF.** Assume the split-sign full-phase hypotheses of [signs](signs.md), with \(k\) nonlinear indices, \(m=d-k\) independent linear momenta and regular vertical distribution \(V\) from the linear torus. Assume the nonlinear indices can be ordered so that, at generic points,
\[
      \dim\left((V+D_1+\cdots+D_j)/V\right)=j,\qquad
                                         1\le j\le k.             \tag{CF1}
\]
Then **each nonlinear distribution has horizontal rank one**. Conversely this property gives (CF1) in any order. Thus the quotient, determinant and joint label conclusions of signs §§6–10 hold under (CF1). For \(k>0\) this implies \(d\ge2k+1\) and singular twist.

The condition concerns the sums of the projected distributions. An individual new support may initially contribute old directions as well as its one new direction. We will exclude all such mixing. Two consequences are useful.

* If at least \(k-1\) of the nonlinear supports project to lines, all do. In particular any counterexample to the line classification needs at least two supports of horizontal rank at least two.
* A strictly nested chain of all nonlinear supports is impossible for \(k\ge2\). More generally any family that admits (CF1) and has a containment between two distinct supports is impossible.

We first prove the theorem. The only step using the original Laplacian spectrum is the final complex divisor test. We use [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md), so no separate fourth-order resonance analysis is required.

### 3.1. Simultaneous coordinates from the flag

Set \(F_j=V+D_1+\cdots+D_j\) and \(F_0=V\). On the open generic region each \(F_j\) is integrable by [MO5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/monodromy.md) applied to the sum of these sign squares and a positive definite sum of the linear squares in the orthogonal convention. Work near a point of all the required maximal ranks. There are local coordinates \(x_1,\ldots,x_k,\theta_1,\ldots,\theta_m\) straightening the flag with angular momenta \(\eta\), in which each \(q_j=2K_j\) has the form
\[
       q_j=p_j^2+Q_j(x_1,\ldots,x_j;p_1,\ldots,p_{j-1},\eta).
                                                                  \tag{CF2}
\]

Start at \(j=k\) with a local transverse coordinate \(x_k\) constant on \(F_{k-1}\). The coefficient \(q_k(dx_k)\) is positive and depends on this coordinate alone by characteristic transport. Indeed \(q_k\) commutes with the defining nonnegative sum for \(F_{k-1}\), hence is constant along the characteristic plaques of its conormal, with the dual transverse momentum held fixed. Normalize this coefficient to one. The vector field \(Y_k=B_k dx_k\) satisfies \(Y_k x_k=1\) and commutes, as a linear momentum, with every earlier \(q_i\) and the linear torus. This is the Jacobi identity applied to \(\{x_k,K_k\}\), as \(x_k\) commutes with those inner Hamiltonians. Transport the remaining coordinates by \(Y_k\) from one slice. The cross terms with \(p_k\) disappear and the inner tensors on this slice are independent of \(x_k,p_k\). Repeat on the slice. Its earlier distributions are the restrictions of \(F_i\), the bracket identities concern just the slice variables, and the same argument gives the successive normalized coordinates. End with the local torus coordinates. This proves (CF2).

### 3.2. Removing dependence on the inner meridians

We will prove successively that
\[
        q_j=p_j^2+\sum_{i<j} b_{ji}(x_j)\,q_i+
                                V_j(x_j)[\eta,\eta]             \tag{CF3}
\]
and that the entire potential \(q_j-p_j^2\) is nonconstant in \(x_j\). For \(j=1\) the form is already clear. The nonconstancy proof below applies to all \(j\), including the first.

Suppose the claims for smaller indices. Fix \(x_j\) temporarily. A quadratic commuting with all the inner \(q_i,\eta\) can be reduced in the order \(i=1,\ldots,j-1\). At step \(i\) the earlier \(q_l\) appear only as formal parameters of momentum weight two. This is legitimate since the lower triangular momentum Jacobian for the \(q_l\) has nonzero diagonal \(2p_l\) on an open set. Write the current quadratic as \(a p_i^2+2p_i B+C\), where \(B\) is linear in the remaining momenta and \(\eta\). Put \(U_i=q_i-p_i^2\). Commutation gives
\[
             a'=0,\quad B'=0,\quad C'=a U_i',\quad B U_i'=0,
\]
with primes denoting \(x_i\)-derivatives. The term involving brackets of the earlier parameters vanishes by commutation. Since \(U_i'\) is not identically zero, \(B=0\), and one may replace \(a p_i^2+C\) by \(a q_i+C_0\) with coefficients independent of \(x_i\). This proves (CF3) for \(q_j\).


### 3.3. The meridian potential

The following argument gives both the nonconstancy needed for induction and the form of the coefficients in (CF3). For each \(j\) they belong to a common real two-dimensional span
\[
            \csc^2(\beta(y-y_0)),\qquad
            \sec^2(\beta(y-y_0)),\qquad y=x_j,\quad\beta>0 .     \tag{CF4}
\]
The frequency and origin may depend on \(j\).

The measured tuple and its polynomial combinations have uniform finite Fourier lists along each coordinate line of (CF2). For an \(x_i\)-line take \(p_i=1\), all other momenta zero, and follow \(K_i\). The linear torus has the same finite-support property. The lists follow from the regular angular formulas and analytic continuation of the annihilating equations, as in signs §2. The same holds for the gradient pairings for each tensor \(B_i\), by the Poisson calculation on full phase charts. Consequently both the measured tuple and these pairings are Laurent in the separate meridian and angle exponentials, by interpolation on a box. Invert the full position differential against the pairings. In (CF3) this gives rational dependence of \(b_{ji},V_j\) on a single exponential \(Y=e^{i\omega y}\), using the common period of \(J_j\) for the frequency unit \(\omega\). Indeed one can hold the inner coordinates at generic fixed values and solve for these coefficients by the independence of the earlier quadratics and the angular monomials.

Here are details of the averaging argument generalizing signs §11.1. Fix the outer position coordinates. On a generic cone of inner momenta prescribe the ratios \(\lambda\) of the list \((J_i:i<j,\eta)\) to a common positive scale \(l\), chosen as the Euclidean length of this list. A regular open set with \(p_i\ne0\) for \(i<j\) is available by the triangular formula. On its local sign sheet the inner variables in that list may be varied freely by the lower triangular Jacobian. At fixed ratios an open box of the inner positions and \(y\) is therefore available by continuing the inner momenta, with the same scale. The potential reads
\[
           q_j-p_j^2=l^2 b_\lambda(y).
\]
There is an open parameter set on which it is positive at the start, since \(q_j\) is nonnegative of rank at least two. There is always an inner momentum variable for this argument, since \(q_1\) is nonlinear.

Average a polynomial of the measured position tuple over the \(j-1\) normalized inner circles and the linear torus, at the given inner actions. Locally the average depends on \(y,\lambda\) alone with the outer positions fixed. In fact the orbit tangents project onto the inner positions by triangularity, and the inner flows do not involve any outer momenta, including \(p_j\), nor do their projected equations change on scaling the inner momenta together. These assertions for local shifts extend to arbitrary shifts by analyticity, since the positive initial roots are conserved. For fixed \(\lambda\), the average is Laurent in \(Y\) by the same continuation from small shifts, where the shifts of the inner variables are independent of \(y\). It has finite Laurent support in time along unit \(J_j\) trajectories by the regular joint angular expansion. Its products, conjugates and derivative pairings \(u_y v_y\) have the same two properties, because \(\{u,X_{K_j}v\}=u_y v_y\) here. The outer position variables, \(\lambda\), and \(y,p_j\) commute except for the last canonical pair. The Poisson calculation and finite support of each angular translation follow as in signs §§4 and 11.1.

Some such average is nonconstant in \(y\) at fixed regular ratios. Otherwise the compact pushforwards by the measured tuple of the averaging orbits would all have the same support by polynomial approximation. Each image has dimension at most \(m+j-1\). But their union contains the image of an open box of the \(m+j\) position coordinates at a point of full rank. Varying the inner positions gives the same local orbit at fixed scale and ratios by triangularity. Nonconstancy persists on an open set of parameters.

At such fixed \(\lambda\), form the field of the resulting Laurent functions and adjoin \(b_\lambda\). By signs §11.1 the enlarged field is rational along unit \(J_j\) trajectories. Explicitly,
\[
          l^2 b_\lambda(y(t))=1-\frac{(d u/dt)^2}{u_y^2}
\]
for a nonconstant average \(u\). An embedding of \(\mathbb C(Y)\) fixing the field must be \(Y\mapsto cY\) or \(c/Y\), by differentiating the fixed \(u\) and using the fixed \(u_y^2\). Thus the extension is Galois with a finite cyclic or dihedral group, and \(|c|=1\) by reality. In the cyclic case a power of \(Y\) belongs to the field and its time signal must be a single Laurent monomial. Indeed a real nonconstant Laurent polynomial in that power is Laurent in time, forbidding finite nonzero poles or zeros of the rational time signal of the power. This would constrain the initial \(\dot y\) to a discrete list as \(l\) varies, impossible by positivity of \(b_\lambda\).

In the dihedral case \(z=\cos(q(y-y_0))\) generates the enlarged field, \(q\) a positive integer multiple of \(\omega\). Its time signal is Laurent because a nonconstant polynomial in it is Laurent. The identity
\[
              \dot z^2=q^2(1-z^2)(1-l^2 b_\lambda(z))
\]
leaves no finite pole on the right. A nonconstant real Laurent signal \(z\) has poles at both ends and attains every finite complex value at a nonzero finite argument. At infinity the rational function on the right has degree two by comparison of leading powers in time. Its quadratic coefficient is fixed up to the discrete choice of Laurent degree. Varying \(l\) forces \(b_\lambda\) to have zero constant term at infinity. This proves (CF4) for \(b_\lambda\), with \(\beta=q/2\). Its poles are among those of the fixed rational functions of \(Y\) in (CF3). There is at least one pole by positivity and the zero limit. A pole fixes the phase up to the interchange of the two basis functions. Thus there are at most countably many such spans. Baire and polynomial dependence on the inner actions give a single span for all the coefficients, since the quadratic monomials in the parameters come from restricting homogeneous quadratics to an open cone. In particular the potential is nonconstant. This completes the induction.


### 3.4. Equal residues without a prior description of the outer leaf

Assume some \(b_{ji}\) is nonzero and choose the **largest recipient** \(i\) of any nonzero coefficient, with all sources \(j>i\) satisfying \(b_{ji}\not\equiv0\) denoted by \(j\in S\). Thus no \(q_j\) occurs as a summand of a later quadratic, for \(j\in S\), and no term with index greater than \(i\) occurs on the right in any potential in (CF3). For each \(j\in S\), \(b_{ji}\) is exactly the coefficient of \(p_i^2\) in \(q_j\). It is positive on the generic real patch.

Fix such a source and write \(x=x_i,\ y=x_j,\ b=b_{ji}\). The intrinsic \(K_j\)-geodesics with only \(p_i,p_j\) nonzero stay on a totally geodesic two-dimensional plaque of metric
\[
                            dy^2+b(y)^{-1}dx^2 .
\]
Indeed (CF3) has no mixed meridian terms, and on this momentum plane the Hamiltonian is \((p_j^2+b(y)p_i^2)/2\), independent of every other coordinate. Its equations allow arbitrary initial velocities in the indicated position plane. In particular the plaque belongs locally to a single \(D_j\)-leaf. Choose a good compact regular leaf as in signs §2.

Continue the \(y\)-meridians from a small \(x\)-interval by the complete analytic geodesic exponential of this leaf. Write their position as \(f(y,x)\). The identity \(|\partial_x f|^2=1/b(y)\) continues on the entire real line by first clearing the trigonometric denominators. In particular \(b\) has no real zero off its poles and every actual inverse-square pole has positive coefficient. For a pole at \(y_*\) with coefficient \(\gamma\) the point \(f(y_*,x)=o\) is independent of \(x\). Write \(A(x)=\partial_y f(y_*,x)\), a unit vector at \(o\). By total geodesicity one has
\[
             \nabla_x\partial_x f=-\tfrac12(1/b)'(y)\,\partial_y f.
\]
This identity continues too. Differentiating covariantly in \(y\) at \(y_*\) gives \(A''=-A/\gamma\), since \(\partial_x f=0\) there, and all derivatives of vectors over the constant curve at \(o\) are ordinary ones. Thus \(A\) describes a great circle with least period \(2\pi\sqrt\gamma\).

This period is intrinsic to the continued family. In fact
\[
                         f(y,x)=\exp_o((y-y_*)A(x))
\]
defines its analytic continuation to all real \(y,x\). Every other pole gives an extension agreeing on the same patch, hence everywhere. A period in \(x\) common to this family must also be a period of its \(y\)-derivative at each pole. Conversely the displayed exponential makes every period at one pole a period for the entire family. This proves that all actual pole coefficients coincide, without a primitivity assumption on a meridian coordinate at a distant collapse. By (CF4) and the double-angle identity,
\[
                 b_{ji}(x_j)=a_j\csc^2(\nu_j(x_j-\delta_j)),
                      \qquad a_j>0,\quad \nu_j>0 .               \tag{CF5}
\]
The frequency can be doubled when both pole terms occur.

### 3.5. An odd elementary divisor

The original squared speed is \(\sum c_l q_l+A_0[\eta,\eta]\). Every \(c_l\ne0\) by the rational sign line and the dense angular velocity hypothesis, and each \(c_j>0\) for \(j\in S\), because its meridian entry receives no further contribution. Its \(p_i^2\)-coefficient is
\[
                       D=c_i+\sum_{j\in S}c_j b_{ji}(x_j).
\]
It stays bounded below by a positive constant on the regular real source box. For detail, use compact elliptic comparison \(2H\ge \delta q_i\) with \(\delta>0\).

On the initial box the meridians of all the sources are straight independent motions. Continue them simultaneously using the unnormalized commuting \(K_j\)-flows at \(p_j=1\) for the sources, zero other momenta. The continued position map is analytic for all real source parameters. Vary also the remaining initial position coordinates to obtain the full map of the continued position box. On the initial patch this is exactly the original chart by the maximal choice of \(i\). The pushforward identities of \(2H,q_l\) continue after clearing denominators. At every finite regular real parameter the ellipticity on the target therefore forces the continued map to have full differential. The same comparison then gives \(D\ge\delta\) since the coefficient of \(p_i^2\) in \(q_i\) is one. The infimum at the simultaneous minima of the factors in (CF5) is thus strictly positive by continuity, even if another coefficient has a pole at that parameter.

There is a simple complex hypersurface of zeros of \(D\) with nonisotropic normal away from poles of the chart coefficients. For one source the sine-square value is \(-c_j a_j/c_i\), neither zero nor one, and every pole of every coefficient in that variable is real. With at least two sources one may fix generic remaining source coordinates and solve for a simple complex zero in the first. One can ensure nonisotropy explicitly. Put \(t_j=c_j b_{ji}\), \(d_j=c_j a_j>0\). The squared normal is
\[
         \Gamma(D,D)=\sum_{j\in S}
                    \frac{4 c_j\nu_j^2}{d_j}\,t_j^2(t_j-d_j).
\]
On \(\sum t_j=-c_i\) this is nonzero generically if there are three or more sources, since eliminating one variable gives nonzero mixed cubic terms. For two, write \(B=-c_i\), \(t_2=B-t_1\) using local numbering. If the expression vanished identically, its values at \(t_1=0,B\) would give \(d_1=d_2=B\ne0\), since \(c_i\ne0\). But then at \(t_1=B/2\) both terms are strictly negative. This proves the assertion. Each \(t_j\) can be prescribed generically in the complex plane, since the sine-square is a nonconstant rational function of the meridian exponential. All poles of the coefficients in the respective \(x_j\) are at finitely many phases in a common period. The freely varying \(t_j\) in the multisource case avoid them generically.

The cometric is holomorphic at the chosen generic divisor, and the continued position tests are Laurent with full generic differential rank. The original spectral polynomial identities continue as meromorphic identities in these coordinates. The \(p_i\) row and column are isolated with diagonal coefficient \(D\), of order one. This gives an elementary divisor of order one even if other blocks become singular there. It contradicts SI. Consequently all \(b_{ji}\) vanish. Now (CF3) makes every projected support a line, as claimed. The converse follows by dimension since the \(k\) lines must span the quotient.

In particular in signs §11.3, independently of this flag proof, the isolated coefficient \(u/q+c_2\) at \(q=-u/c_2\) already gives the same SI contradiction for every determinant multiplicity. This shortens the separate spectral argument in the fourth-order case.


### 3.6. Consequences of the flag argument

The case of \(k-1\) projected lines follows from their automatic independence by signs §14. The following strictness assertion handles nested supports.

**Lemma CT.** If \(D_j\subset D_i+V\) generically, then \(D_j\subset D_i\) generically. In particular a proper inclusion between two supports gives a proper inclusion after projection modulo \(V\).

Choose a good compact regular \(D_i\)-leaf \(Y\) and let \(A\) be its stabilizer in the linear torus \(T_0\). The saturation \(N=T_0Y\) is a compact embedded manifold, locally a product of \(Y\) and a box in \(T_0/A\). Indeed the linear fields preserve the regular foliation, so the kernel of the transverse evaluation is constant along the leaf. It is the Lie algebra of the stabilizer, by compactness. Translates either coincide or are disjoint, giving the indicated smooth bundle by the same rank argument as signs §5. All points of \(N\) have the same rank of \(D_i+V\), maximal by the chosen starting point. The assumed containment on a generic locus is an analytic rank test and hence holds throughout \(N\).

The projection \(N\to T_0/A\) sends \(B_j\) to a well-defined translation-invariant quadratic. Extend a local quotient covector to the conormal of \(D_i\) in \(X\). Its \(B_j\)-value is independent of extension since \(D_j\subset TN\) there. Transport along a leaf preserves this value by commutation with \(K_i\), or equivalently by constancy along the characteristic plaques of the conormal. On \(N\) this transport agrees with transport of the quotient covector because both are given by fixed transverse components in a foliation chart. If the projected tensor is nonzero, choose a constant one-form of positive constant square for it. Through a common good point the compact \(D_j\)-leaf stays in \(N\) by tangency and intrinsic geodesic reach. The closed one-form pulled back to its compact simply connected leaf cover has everywhere positive norm in the \(B_j\)-metric, impossible at an extremum of a primitive. Hence the projected tensor vanishes, giving the desired containment by nonnegativity.

In a strictly increasing chain of \(k\) supports the projected ranks must therefore be strictly increasing integers between one and \(k\). This gives (CF1), completing the proof of the stated consequences.

For **any** subset of \(j\) nonlinear indices the horizontal rank of the sum is at least \(j\), since the \(d\) action functions consisting of the positive roots and the linear momenta have independent fiber derivatives at a generic point in the full-phase setting of QL. The derivatives of these \(j\) roots lie in their respective supports. Consequently, starting with the full set, remove an index whenever the rank drops. Each successful step drops the rank by exactly one. If the empty set cannot be reached, a nonempty subset of size \(r\) and rank \(r\) remains in which deleting any one index leaves the whole rank unchanged. This reduces the residual question to such subsets, without implying the spectral assumptions intrinsically on them.


## 4. All but two projected lines suffice

**Theorem CW.** In Theorem CF, the conclusion already holds if at least \(k-2\) nonlinear supports project to lines. Thus any remaining split-sign case outside the line classification must have at least **three** horizontal ranks at least two.

It suffices to handle exactly \(b=k-2\) projected lines, the cases with more lines being covered by CF. The notation \(b\) now denotes the number of lines. Their independence follows from signs §14. Number them first. We show that one of the two remaining supports projects to a line modulo \(V+D_1+\cdots+D_b\). This gives a flag, so CF then gives a contradiction to having exactly \(k-2\) lines. For \(b=0\) the argument reduces to ST and the coincidence test in signs §12.

### 4.1. A corner with the full transverse dynamics

On a generic product chart use the simultaneous meridians \(x_1,\ldots,x_b\) of signs §§6,14, two further coordinates \(z\), and the linear angles. Normalize each meridian origin by the countable pole and shift argument in signs §11. In detail the lifts \(Y_i\) commute, the \(P_i\) are constant along the other lines, the possible radii are discrete by a common period and the possible endpoint vectors are countable in the angular lattice. For each fixed choice the strictly increasing derivative of \(\operatorname{tr}P_i\) determines the meridian origin on a pole interval. One choice holds on an open set by Baire, and the shifts then depend analytically only on \(z\). Thus \(q_i=p_i^2+P_i(x_i)[\eta,\eta]\) for the selected lines, with the one- or two-pole formula of SP. The same momentum comparison as in §3.2 gives for each of the two other indices \(l\)
\[
                 q_l=\sum_{i=1}^b a_{li}(z)q_i+
                                    R_l(z;p_z,\eta).              \tag{CW1}
\]
No term involving \(p_i p_z\) or \(p_i\eta\) survives because \(P_i'\not\equiv0\).

Choose one endpoint at \(x_i=0\) for each meridian with angular generator \(v_i\), so the pole is \(v_i v_i^{\mathsf T}/x_i^2\). The \(v_i\) are independent by signs §14. Complete them to a real angular basis. Write \(\theta_i\) for the first \(b\) angle coordinates in this basis and use \(\eta'\) for the remaining momentum variables. The map of the position chart into \(X\) extends analytically through the common corner. Indeed use the simultaneous complete \(K_i\)-flows with \(p_i=1\), zero other momenta, and vary the starting angles and \(z\) as parameters. These flows translate the \(x_i\) separately on the initial chart. At \(x_i=0\) the angle field of \(v_i\) vanishes, first by the intrinsic rotation at the corresponding pole for nearby other parameters, then throughout the wall by analyticity.

Here is a rank check that does not require nondegeneracy of the original observations at this corner. For the continued map \(f\) use the columns
\[
       \partial_{x_i} f,\quad x_i^{-1}\partial_{\theta_i}f
       \quad (1\le i\le b),\qquad
       \partial_z f,\quad\partial_{\theta'} f .
\]
All extend analytically. In these columns the original cometric has regular coefficients since its poles come only from the individual terms \(v_i v_i^{\mathsf T}/x_i^2\). The pushforward identity to the actual elliptic cometric continues, by clearing denominators along the way, and forces full column rank also at the corner. The same regular formula holds for each \(q_l\).

The common fixed locus has dimension exactly \(d-2b\) there. The last columns are fixed. Each circle moves its own \(\partial_{x_i}f\) since the infinitesimal derivative of this field is the corresponding nonzero rescaled angular column. The other circles fix that vector pointwise by their wall identities. The moving summands for different indices are disjoint and require at least two dimensions each in a real orthogonal representation. Dimension equality follows. In particular successive fixed components through this corner drop by two dimensions each. Let \(\Sigma\) denote the final connected component. Its open position chart is \((z,\theta')\), and the remaining torus has effective dimension \(m-b\).

On the fixed cotangent manifold over \(\Sigma\) the restricted \(q_i\) for \(i\le b\) are constant angular quadratics. To see this use the same rescaled columns. The radial column is entirely in the moving plane by the half-turn identity of signs §14, and the rescaled angular column is its infinitesimal rotation. Both pair to zero with fixed covectors. The regular remainder of \(P_i\) is a constant angular matrix at the chosen endpoint, restricted to \(\eta_i=0\) for all collapsed angles. These identities continue on \(\Sigma\). For \(l>b\) the restriction of \(q_l\) at \(\eta'=0\) is exactly
\[
                           A_l(z;p_z)=R_l(z;p_z,0).
\]
The two remaining quadratics commute with one another and the linear torus, and retain their periodic positive-root flows since all fields preserve this fixed symplectic submanifold.


### 4.2. Descent of the rank test at a torus wall

We supply the input for the compact-leaf arguments on \(\Sigma\). Even if every original position test restricts to a constant there, an analytic position tuple of full intrinsic rank exists with a finite frequency list along each \(K_l\)-flow, of the form \(c\sqrt{q_l}\) for a finite set of constants \(c\) depending on the test and \(l\). This is a codimension-two version of [SD](spheres.md). The positive spectral hypothesis on \(X\) need not hold intrinsically on \(\Sigma\).

Consider one step to a connected codimension-two fixed component \(B\) of a circle. Inductively start with a full-rank analytic position algebra having the stated finite lists along the commuting quadratic flows and closed under the gradient pairing of the current elliptic metric \(H\). It may be made stable under the remaining linear torus by adjoining translates. Finite lists are preserved under such translations and under Haar averaging by invariance of \(q_l\). They are preserved under sums and products by including all sums of frequencies. For the gradient pairing use \(\{u,X_H v\}\). The transported time signals of \(X_H v\) have the same annihilating equation as those of \(v\) since \(X_H\) commutes with \(X_{K_l}\) and preserves \(q_l\). Initial jets of fixed order satisfy the recurrences with increased multiplicities by differentiation. Computing the bracket from transported functions by symplectic invariance gives exponential polynomials with the stated form of frequencies. They are bounded for each original momentum since \(H\) is conserved. Thus all polynomial time factors disappear.

The circle-invariant algebra has generic rank one less than the current dimension. One can see this using finitely many torus coefficients as in NM §1 of [the symmetry argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/nonperiodic.md). If needed first take finite Fourier approximations of the position tests under the linear torus, which retain the same lists by averaging and suffice by openness of the rank condition. At a generic evaluation point of the resulting torus-stable tuple its circle stabilizer acts trivially on the tuple representation, since every occurring weight is nonzero there. Arbitrary transverse first jets are obtained from invariant tubular germs and then by polynomial approximation and averaging.

Write \(r\) for distance to \(B\) in the current metric. The leading coefficient of any circle-invariant function of order \(k\) is a scalar \(u_k(y)\) times \(r^k\) in normal coordinates, with \(k\) even. Along the fixed cotangent locus, the \(k\)-fold symplectic jet contraction of \(u\circ\Phi_{K_l}^t\) with \((X_H^k u)\circ\Phi_{K_l}^t\) gives a nonzero numerical multiple of \(u_k^2\) at the endpoint. As in SD all lower jets vanish, and the contraction is \(k!\) times the squared norm of the pure normal tensor. Rotation invariance makes the factor relating this norm to \(u_k^2\) constant. This proves the frequency assertion for the squared leading coefficients, and polarization gives all equal-order products. Restrictions of order-zero tests are included directly. These new functions and their intrinsic gradient products retain the indicated lists by the preceding bracket argument on the fixed locus.

They have full rank on \(B\) by the coefficient-recovery argument in SD. For clarity, a tuple of invariant functions of rank \(\dim B+1\) has a gradient determinant vanishing at \(r=0\), nonzero at generic points nearby. In the variables \(r,y\) the invariant gradient pairing gives a regular analytic cometric in the signed radius, with unit radial coefficient by the tubular distance and zero mixed radial entries. The tangential block is regular since invariant base coordinates extended along the normal rays are smooth. Apply the Euler derivation in SD in this quotient chart, using that determinant as \(H_0\). Its leading coefficients of even order, recovered by the contractions, determine all transverse Taylor coefficients and thus have rank \(\dim B\) somewhere. This proves the assertion for one step. Iterating gives the required algebra on \(\Sigma\).


### 4.3. Independence after the collapse

Here is a general rank statement valid with **any** number \(r=k-b\) of remaining roots. In §4.1 replace the two transverse coordinates by \(r\) coordinates. All preceding arguments still work. Each \(A_l\) is nonzero on an open set by the ambient momentum rank applied to the selected lines together with this index. On the original box consider the coisotropic
\[
                  \eta=0,\qquad p_i=0\quad(1\le i\le b)
\]
with the remaining \(q_l>0\). Use the subtorus of the remaining \(r\) positive roots and the original \(m\) linear directions. It has zero infinitesimal stabilizer at generic points on the coisotropic. Otherwise a lattice circle would fix an open patch there by Baire. Its differential is then unipotent by the symplectic coisotropic test in signs §3 and hence is the identity by compactness. This contradicts independence on ordinary open sets. The selected \(b\) roots are not used as flows on this zero set.

By (CW1), at these points the differential of each remaining \(q_l\) is \(d A_l\) plus a combination of the \(d\eta\). There are no first-order terms involving the \(p_i\). Hence the \(d A_l\) are independent on a generic transverse phase patch. It follows that on the fixed component the \(r\) remaining quadratics and the \(m-b\) residual angular momenta have full joint rank \(d-2b\) somewhere. The restricted original kinetic energy is elliptic and is a constant linear combination of these quadratics and pure angular terms. If needed pass to the orientable finite cover and divide out a finite torus kernel. This gives a smaller full commuting family of periodic roots with a full-rank finite-signal test. The restricted positive norms may become linear on a further cover. No spectral descent has been used.

Return to \(r=2\), and suppose both remaining projected contributions have rank two.

Now apply §§2,5 and 12 of signs to this compact system. Each of the two surviving supports projects onto the full two-dimensional quotient by the remaining torus. The maximum-rank leaf argument uses the rank tests of §4.2. Involutivity follows directly as well. On any maximal-rank patch the jets of a position test are constant on adding a conormal by the bounded polynomial argument of signs §2. The resulting position equality for trajectories starting at an ordinary test point implies \([B_l\alpha,B_l\beta]\in\operatorname{im} B_l\). Indeed for a conormal addition \(b\nu\), the initial velocity is unchanged and the coefficient of \(b\) in the derivative of that velocity, paired against a one-form \(\alpha\), is up to sign \(\nu([B_l p,B_l\alpha])\), using the Hamilton equations and extending \(p\) as a constant one-form. The vanishing holds by continuity throughout the rank patch. Thus ST there applies to both and gives coincident constant-rank supports. Restricting to the common compact leaf with the tangent torus gives the forbidden toric system of signs §12. This proves that the two remaining projections cannot both have rank two. Neither is zero by the generic momentum rank of the ambient actions. The line among them completes (CF1), proving CW.


## 5. A further exclusion in the range \(d\le 2k-2\)

**Theorem CX.** Suppose at least \(k-3\) nonlinear supports have horizontal rank one. If \(d\le 2k-2\), the full line classification of signs §§6–10 holds. In particular the alternative with exactly \(k-3\) lines is impossible in this range.

Here the new case is \(b=k-3\) with \(k\ge3\). The fixed component of §4 now has dimension \(d'=d-2b\) and residual torus of dimension \(m'=d'-3\), with three remaining roots. Thus \(d'\le4\).

### 5.1. Reduction of a small residual system

Apply §4.3 and write \(r=3\). If one of the remaining supports projects to a line modulo the selected ones and \(V\), include it as the next member of the flag. More precisely use the following argument on the fixed component. If that projected tensor has rank one intrinsically, its root is a linear momentum on a finite cover. Include it among the linear directions. The other two projected ranks modulo this enlarged torus cannot both be two, by the saturation and coincidence arguments of §4.3, so a further line completes the flag. If the tensor has rank at least two intrinsically, the same proof of §4 applies with this one selected line on the fixed component, again producing a further projected line. The second reduction uses only the compact torus action, the rank tests and the intrinsic elliptic energy, with no spectral test. In either case any zero projected rank for a remaining root is excluded by full momentum rank. The latter follows also on the reduced component by the argument of [QL §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/quantized.md) for the projected Lagrangian torus. This completes a flag in the original positions because the required projected ranks are exactly the ranks of the \(A_l\) of §4.1 and their sums, upon setting the residual linear momenta to zero. This is contrary to CF for exactly \(b\) lines.

Suppose then that all three remaining horizontal ranks are at least two. If \(m'=0\), apply VT to the three positive norms as in signs §16.2. For \(m'=1\) the classical part of signs §§16–20 applies. We make explicit the needed inputs.

* There is a full analytic commuting family of periodic roots and one linear direction by §4.3. The restricted quadratic energy is a constant combination of the three squares with their original **nonzero** coefficients and a linear angular square. It is elliptic. By §4.2 there are full-rank tests with finite lists on each normalized trajectory. On an open joint torus their simultaneous angular lists are finite by separate Fourier expansion, and on regular action charts brackets preserve finite support by ordinary angular differentiation.
* Consequently the maximum-rank leaf, conormal, roundness and independence proofs of signs §§2–5, 12–14 apply. In particular the argument on minimal supports needs commutation and the ambient compact periods, which persist on the fixed cotangent manifold. The occurrence of an extra local Killing field in signs §§18,20 contradicts independence here as well. Indeed the additional fields there commute with **all** the quadratics and the linear direction by their explicit formulas. They extend on a compact universal cover in the indicated cases. Their torus closures preserve this whole family. On a regular Lagrangian torus they act by translations, so the same rational linear combination and independent square-class argument works without invoking density of the original energy flow.
* In signs §§16–20 only §17.1 needs the intrinsic finite spectral test. Before that step the residual system left by the arguments is the product of round two-spheres of §17. Therefore at a generic point it has ordinary unit round coordinates \(x,y\in S^2\) with independent angular momenta \(M=x\times p_x,\ L=y\times p_y\), and after positive rescaling the three restricted squares are
\[
                  |M|^2,\qquad |L|^2,\qquad |M+L|^2 .
\]
The remaining linear momentum is \(\eta'=\langle e,M+L\rangle\) in suitable units with \(e\) a fixed unit axis. The restricted original cometric equals the one in §17.1. We will use its complex equator in the **ambient** divisor test.

### 5.2. No residual dependence on the earlier meridians

Use \(s_i\) for the earlier meridians and \(\mu\) for momenta of the \(b\) collapsed angular generators. Write \(q_\alpha\), \(\alpha=M,L,D\), for the corresponding three ambient squares, with their restrictions denoted \(h_M,h_L,h_D\) in the order just listed. In product sphere coordinates at \(\mu=0\), (CW1) reads
\[
                 q_\alpha=h_\alpha+
                        \sum_i a_{\alpha i}(x,y)(q_i-\widehat q_i),
\]
where \(\widehat q_i\) is the constant multiple of \((\eta')^2\) obtained at the corner. All the coefficients are invariant under the simultaneous axial direction. This is an identity after angular reduction at zero collapsed momentum, so brackets may be computed with these formulas. Since \(q_i-\widehat q_i\) commute with every displayed factor and their \(p_i^2\)-coefficients are independent, the commutation equations at first order in these parameters give
\[
                    \{a_{\alpha i},h_\beta\}
                          +\{h_\alpha,a_{\beta i}\}=0 .
\]
For \(\alpha=M,\ \beta=L\) this makes \(a_{Mi}\) independent of \(y\) and \(a_{Li}\) independent of \(x\). For \(\alpha=M,\ \beta=D\) the terms linear in \(L\) and independent of \(M\) force the rotational derivative of \(a_{Mi}(x)\) against all \(L\perp y\) to vanish. Varying \(y\) gives constancy. The other pair gives constancy for \(a_{Li}\), and these same equations then make \(a_{Di}\) constant.

In fact they all vanish. A positive coefficient \(a=a_{\alpha i}\) gives a nonzero test state with only \(p_i>0\) and all angular and other momenta zero. The Hamiltonian \(J_\alpha-\sqrt a\,J_i\) fixes this state. Since all coefficients of the \(p_l^2\) terms are constant and there are no mixed \(p_i\) terms in (CW1), its Hessian at the state is supported in momentum variables. Its linearization is therefore nilpotent. It belongs to a compact torus on the positive set of these two roots. The invariant metric one-jet test now contradicts generic independence. Negative coefficients were impossible by nonnegativity. Thus the three remaining squares depend only on the two sphere variables, their momenta and \(\mu\).


### 5.3. The angular corrections are regular at the complex equator

We prove the needed continuation by first computing the allowed magnetic terms. This is local on the product of spheres. For fixed \(\mu\) the two individual sphere quadratics take the forms
\[
          q_M=|\pi_x|^2+U,\qquad q_L=|\pi_y|^2+V,\qquad
               \pi_x=p_x+A_x,\quad\pi_y=p_y+A_y ,
\]
where the one-forms are linear in \(\mu\) and \(U,V\) are scalar quadratics in \(\mu\). Indeed positivity excludes each mixed term with momenta of the missing sphere. We identify vectors and covectors by the unit round metrics. In the translated momenta the magnetic form is the exterior derivative of \(A_x+A_y\), up to sign. Commutation of these two Hamiltonians forces the mixed component of this form to vanish by the terms bilinear in \(\pi_x,\pi_y\). The linear terms imply \(U=U(x),\ V=V(y)\), with the \(\mu\)-dependence suppressed. Closedness gives separate magnetic two-forms on the two spheres. A local shift of the collapsed angles, linear on the dual variables, makes each potential depend on its own sphere only.

Write
\[
           m=x\times\pi_x,\qquad n=y\times\pi_y .
\]
Where \(x,y\) are not parallel the map \((\pi_x,\pi_y)\mapsto m+n\) is onto. Positivity of the third quadratic and its value at \(\mu=0\) give
\[
                    q_D=|m+n|^2+2B\cdot(m+n)+W ,
\]
since its linear cross term must vanish on the kernel. Here \(B\) is vector-valued and linear in \(\mu\), and \(W\) is scalar quadratic in \(\mu\).

Under the \(q_M/2\) equations the part of \(\dot m\) linear in \(\mu\) is \(F(x)\dot x\) for the signed magnetic scalar \(F\), linear in \(\mu\). Indeed \(\dot x=\pi_x\), and the magnetic acceleration is a scalar times \(x\times\dot x\), whose cross product with \(x\) returns a signed multiple of \(\dot x\). The order-one equation in \(\mu\) in \(\dot q_D=0\) gives
\[
                (m+n)\cdot(F(x)\dot x+d_x B(\dot x))=0 .
\]
Varying \(n\) first makes the parenthesis parallel to \(y\). Then varying \(m\) with \(m\cdot y\ne0\) makes the parenthesis zero. Thus \(d_x B=-F(x)\,dx\). Exterior differentiation gives \(dF=0\) in the two sphere coordinates, since \(dx\) has rank two. The second sphere gives the analogous identity with a constant signed scalar \(G\). Therefore
\[
             B=-Fx-Gy+C,\qquad M'=m-Fx,\quad L'=n-Gy ,
\]
where \(C\) depends only on \(\mu\). The quantities \(M'\) are conserved by the magnetic kinetic energy on the first sphere, and similarly for \(L'\). In these variables write \(q_D=|M'+L'+C|^2+W'\). The \(n\)-dependent part of its derivative by \(q_M/2\) is the scalar product of \(n\) with a fixed multiple of \(x\times\nabla_x U\). Varying \(y\) and \(n\) shows \(U\) is constant. The same gives constant \(V\). The remaining equation along arbitrary \(\dot x,\dot y\) gives constant \(W'\).

The generator lifting the residual axial rotation has momentum
\[
                         \langle e,M'+L'\rangle+C_0(\mu)
\]
for a constant linear form \(C_0\). Indeed its difference from the indicated magnetic angular momentum is initially a function of position and \(\mu\) only. Commuting with both sphere kinetics makes it constant in position. Hence in a longitude-latitude chart with height \(u\) and longitude \(\phi\), use the analytic potential proportional to \(u\,d\phi\) of the constant magnetic form, and similarly on the second sphere. All these coefficients are holomorphic along the complex equator on the universal longitude chart, including where the longitude difference is nonreal. No global choice of magnetic gauge is required.

### 5.4. The simple divisor survives before taking the corner

In the actual ambient cometric the \(p_i\)-rows are isolated with strictly positive constant entries, since (CW1) now has no \(q_i\)-terms. The angular part corresponding to \(\mu\) has leading form
\[
                      \sum_{i=1}^b c_i\mu_i^2/s_i^2,\qquad c_i>0,
\]
plus a regular even function of the meridians \(s_i\). Its couplings to the remaining variables are regular. The limiting Schur complement is the original cometric on the fixed component, since the inverse of the diverging block tends to zero and evaluation at \(\mu=0,\ s=0\) keeps precisely the regular angular endpoint values. Thus the full determinant multiplied by \(\prod_i s_i^2\) tends to a nonzero constant times the determinant on the fixed component, with regular even dependence on \(s_i\). Each statement concerns coefficients in the analytic gauge of §5.3.

For the fixed component use the notation of signs §17.1. At \(u=v=0\) and \(t=x\cdot y\) with \(c^2t^2=AB\) the determinant has a simple zero since \(AB>c^2,\ S>0\). Its normal there is nonisotropic since \(\Gamma(t,t)=(a+b)(1-t^2)\ne0\). Here \(a+b>0\) follows by testing \(M=-L\). The zero continues to a simple noncharacteristic zero for all sufficiently small nonzero real meridian parameters by the implicit function theorem. Indeed the normalized determinant is independent of the collapsed angles, so its gradient does not test the diverging block. Its meridian derivatives tend to zero by evenness, and the remaining pairings converge to the restricted ones.

For precision we verify the continuation of the original observations to this test. At \(\mu=0\) the individual \(K_M,K_L\) motions project to ordinary round geodesics with constant meridian coordinates. The collapsed angles shift by integrating the corresponding analytic connection one-forms against velocity, with a fixed sign. On a real chart one can thus continue the position map to any desired equatorial arc by a finite chain of short great-circle exponential charts on the two spheres, carrying the collapsed angles by these analytic shifts. The construction uses the complete ambient quadratic flows and coincides with the chart on each initial overlap. The pushforward identities continue by analyticity and give full rank on the real charts by ambient ellipticity. One can stay in longitude charts away from poles. Continue the meridian parameters to a small positive interval at their chosen corner by the \(K_i\)-motions as in §4.1.

Starting with real equatorial positions, keep the second point fixed and vary the first along its equator through complex time. One may choose the initial longitude difference zero, and a solution \(s_*\) of \(\cos s_*=t\) purely imaginary. Small perturbations of the initial first latitude and the same easterly unit initial direction give a holomorphic coordinate system along the chosen arc. The latitude derivative of the round exponential on the equator is proportional to \(\cos s\), nonzero throughout this arc. The angle shifts continue by the connection formulas. Every original gradient expression along these \(K_M\)-trajectories is Laurent in the time exponential with a fixed list and analytic initial-parameter coefficients, by the angular recurrence and interpolation. This continues the functions holomorphically near the desired complex hypersurface. When solving for the initial angles at complex time, take their finite Fourier expansion in the collapsed torus variables, so imaginary shifts of any finite size are permitted. Meromorphic identities for gradient expressions and their spectral annihilators continue from the ordinary regular charts. Full generic differential rank persists by the analytic identity theorem along the overlaps.

Consequently SI applies in the **original** ambient dimension at the continued simple zero with small nonzero meridian parameters. Even its determinant-order conclusion contradicts this zero. This excludes the residual product and proves CX.


## 6. Coincident supports, prime periods and the proof check

**Prime-period test.** If two supports coincide generically, their compact regular leaves through a common good point agree and both cometrics are positive definite there, by the compact-leaf argument in signs §13. Lift to the compact simply connected universal leaf cover \(Y\). Their positive norms \(J,J'\) are independent somewhere by ambient fiber rank and commute intrinsically. At least one of these Besse metrics on \(Y\) must have unequal prime periods.

In fact, if their respective prime periods were constant \(T,T'\), at a maximum or a minimum of \(J'\) on \(J=1\) the differential would be \(dJ'=c\,dJ\) with \(c=J'\) by homogeneity. The flow directions then remain related by this same coefficient along the orbit by commutation. Thus \(T'=T/c\) at both extrema. They coincide, contradicting independence. This also works for any two commuting smooth positive degree-one norms on a common slit cotangent bundle.

Combining this with [Radeschi and Wilking, Theorem A and the cohomology statement in their introduction](https://www.uni-muenster.de/imperia/md/content/theoretische_mathematik/diffgeo/rmwb2017.pdf#page=3) excludes coincident supports whenever the intrinsic cover is a topological sphere of dimension at least four. In particular this applies in every odd dimension at least five. The cohomology of a simply connected Besse manifold is that of a compact rank-one symmetric space, and only the sphere has odd dimension. A simply connected integral homology sphere is a homotopy sphere by Hurewicz and Whitehead, hence a topological sphere in these dimensions. For the nonspherical case [Nifa's preprint, Theorem A and Remark 1.1](https://cvgmt.sns.it/document/11415/#page=1) also excludes complex projective type in real dimensions through sixteen. In particular the coincidence test covers ranks \(6,10,14\) by that result. We use the latter statement as a cited preprint, without independently verifying its proof. The intrinsic arguments for ranks four and five in signs §§19,22 do not require this citation.

**Scope of the internal check.** I found no remaining obstruction to the classifications in signs §§1–21 under the split-sign full-phase assumptions and the analytic and spectral inputs cited there. The following are the points that bear on the new reductions.

1. **Maximum rank and characteristic transport.** Independence of the observed time jets along affine conormal lines follows by polynomiality and boundedness, even for unbounded initial conormals. At a point of full observed rank one recovers actual position variations in a short time interval. Analyticity then propagates the equality, and applying the same argument in reverse gives both inclusions in (SC1). Completeness is established from one good initial point for the entire intrinsic tangent fiber. Thus the covering and compactness arguments take place on actual leaves. The torus stabilizer used in §3 acts effectively up to a finite kernel because a lattice circle fixing an open coisotropic set would have identity derivative. Propagation along a single compact characteristic leaf suffices, without assuming that every conormal trajectory stays over a constant-rank base region. The intrinsic bracket with \(K_i\) indeed gives the leaf gradient pairing, since \(dK_i=0\) there and the normal Hessian is the leaf cometric.
2. **Independence at the boundary of a support.** In signs §13 the lift \(p_q=\rho v\) leaves \(\rho\) fixed under all the circle fields. Local existence up to one period near a stationary solution is enough for the Baire argument. If the circle fixes a boundary patch, its derivative is the identity tangentially and on the normal quotient. The period identity removes the possible off-diagonal unipotent term. This proves local freeness for the countable original lattice circles, including those belonging to a leaf stabilizer subtorus. On the symplectic cotangent of the compact characteristic leaf the count \(r-a+a=r\) is exact. Compactness of the characteristic leaf uses finite holonomy following from the finite fundamental group. These facts justify the minimal-support deduction.
3. **Determinants and the quotient.** In signs §7 the single-pole rank and the positivity on open faces justify the separate degree bound and exclude branching on the polar walls. The nonisotropic normal calculation via a logarithmic affine line is valid over the complex torus, since differentiating the squared normal equation gives a pregeodesic vector field along the divisor. Once this is known, SI and determinant multiplicity at most two give constancy directly. For the triangular test the derivative \(dF=F\,dZ\,F\) is taken at variable background. In a minimal directed cycle the missing two-step edge gives two nonzero products of opposite signs. This forces both indicated diagonal entries to be nonconstant, contradicting the identically zero product for partners. The source order then gives the claimed triangular matrix. Corner independence in §9 uses the nonzero highest polar coefficient, and primitivity uses the normal rotation speed on the actual ambient space. The latter avoids allowing spurious finite isotropy at a wall. The label descent in §10 uses generic independence of the square classes on **cotangent fibers**, which follows by real unique factorization of the nonproportional rank-at-least-two semidefinite quadratics. A finite cover need not be normal for injection into the upstairs joint eigenspaces.
4. **Nesting and coincidence.** For a strict pair §§3.4–3.5 here give an independent exclusion including every determinant multiplicity. For coincident supports in signs §§12–13 the orientation on a facet-normal plane is symplectic before restriction to the shell, so reversal acts on the relative disk classes by a negative permutation. In dimensions at least four reversal acts trivially on the shell's second cohomology by the sphere fibration. The fixed-slice facet count is therefore valid, with a simplex giving the stated contradiction by the Euler class. In dimension three the at most one even exceptional orbit argument works because a map to \(\mathbb Z/2\) supported on two even peripheral loops kills both filled meridians. Quotienting a regular two-torus of the remaining actions by reversal produces four fixed points of inversion, exceeding the count from the sole possible even exceptional orbit.
5. **Dimension four.** The exclusion in signs §15 uses no intrinsic spectral assertion on an inner leaf. The smooth double-wall argument is a contradiction between divisibility by both squared wall equations and diagonal order two. The final simple zero in the outer coordinates is covered by SI. In §16.1 two independent transverse translations force separate commuting lifts, and the continued cometric identity gives full rank along the entire real strip. This is the condition needed to compare endpoints after small changes of the leaf momentum. In §17 the entire equatorial tensor calculation after finding a simple noncharacteristic zero can be replaced by SI, with no hypothesis on \(a-b\). In §18.1 the lower singular-value estimate uses the ambient elliptic tensor and the order-two bound for the local inverse metric. Distinct collapsed directions then yield the four period-lattice bases. The parity argument for the last mixed Fourier coefficient uses \(|a_0b_0|=2\), hence one factor really has absolute value one. Sections 1–2 here independently recover the final mixed-rank contradiction.
6. **Two positive norms.** In signs §19 the low-degree equivariant classes on the minimum inject because every closed invariant one-form has zero Reeb period by Stokes on its contact volume. A negative plane contributes a nonzero equivariant Euler class when restricted to the stabilizer circle. Taking the last level of index two excludes the possibility of later attachments removing the resulting negative class. The free involution on the minimum quotient must lift inversion of the principal circle. The equatorial clutching relation then forces even degree, contrary to simple connectivity. For the five-dimensional extension a locally free circle quotient of the five-dimensional minimum has rational Poincaré duality by its finite orientation-preserving rotation charts. Its reversal trace in degree two is at least minus one, so the free involution has a positive Lefschetz number. These checks concern the stated Morse–Bott arguments and assume their usual compact group slice and handle theorems.


## 7. No nested line and plane, even with arbitrarily many other directions

**Theorem CN.** In the full split-sign setting there are no two projected supports \(U_i=(D_i+V)/V,\ U_j=(D_j+V)/V\) of ranks one and two with \(U_i\subset U_j\) generically. This imposes no conditions on the other projected ranks. In particular **a strict nesting starting at a projected line must jump to horizontal rank at least three**.

The extra directions pose two problems. The relevant coefficients may vary transversely, making the complex zero characteristic. In addition, a linear combination of outer corrections might identically erase that zero. We address both problems.

### 7.1. The two-variable chart

Suppose such a pair exists, called 1 and 2. By CT the containment holds before projection too. Use a meridian \(x\) for the first and \(y\) for the second on the integral manifold of \(D_2+V\), keeping the other coordinates \(z\) as parameters. In this section \(V\) denotes the distribution of the linear torus. The same two-step flag normalization as in §3.1 works since \(D_1+V\subset D_2+V\) and these two tensors are tangent to the latter distribution. The inner formula \(q_1=p_x^2+P(x)[\eta,\eta]\) is made independent of \(z\) by the endpoint-vector and origin choice of §4.1. Changes of \(x\) depending on \(z\) do not change either tensor's independence of \(p_z\). Commutation gives
\[
                 q_2=p_y^2+b(y,z)\,q_1+V_2(y,z)[\eta,\eta] .
\]
The coefficient \(b\) is positive by strict containment. At each fixed generic \(z\) the arguments of §§3.3–3.4 apply as written. In the averaging argument restrict positions to the \(m+2\) coordinates of the leaf of \(D_2+V\), and use the ambient finite angular lists. In the collapse argument use the compact regular \(D_2\)-leaf. Thus \(b\) after a shift has the form
\[
                    b=\gamma\csc^2(\nu y),\qquad \gamma,\nu>0 .
\]
Both constants may be fixed on a patch. Indeed the frequency is from a discrete list given by the \(J_2\)-period. The inverse-square residue is \(\gamma/\nu^2\). Its square root times \(2\pi\) is the common \(x\)-period of the continued family in §3.4, which divides the fixed \(J_1\)-period since the \(x\)-lines are these unit trajectories. The shift for a specified pair of constants is recovered analytically from the logarithmic derivative on the pole interval. The countable closed-list argument of signs §11 thus applies. The shift of \(y\) depends only on \(z\). The term \(V_2\) has only real poles in the complex meridian and lies in the span (CF4) with the original, possibly undoubled, frequency.

Apply the brackets with \(q_1,q_2\) to any remaining square or the original energy. The first comparison leaves the form
\[
               a p_y^2+2p_y C+d q_1+R
\]
with \(C,R\) linear and quadratic in \(p_z,\eta\) and coefficients depending on \(y,z\). The second comparison gives \(a_y=C_y=0\). The term with \(q_1\) and no \(p_y\) gives \(Cb'=0\), so \(C=0\). The coefficient of \(p_y\) gives \(d=ab+d_0(z)\) and \(R=aV_2+R_0(z)\) in quadratic notation. In particular the original cometric reads
\[
              2H=A(z)q_2+B(z)q_1+G_0(z;p_z,\eta), \qquad A>0 .
                                                               \tag{CN1}
\]
The remaining bracket gives \(\partial_z V_2\cdot\partial_{p_z}G_0=0\), hence \(V_2\) is independent of \(z\) by the positive definite transverse momentum block. The derivation also covers the case with no transverse variables.

Put
\[
             h=A^{-1/2},\qquad \rho=B/(\gamma A),\qquad
             t=\sin^2(\nu y),\qquad D=\gamma A(1/t+\rho).
\]
The \(p_x^2\) coefficient is \(D\). We have \(1+\rho>0\). Indeed the comparison \(2H\ge c q_2\) on the compact manifold yields \(D\ge c b\) along the regular real meridian, hence also as \(t\to1\). To extend this comparison along the meridian continue the position chart by the complete \(K_2\)-flows with only \(p_y=1\) nonzero. The pushforward identity of (CN1) forces the position differential to be invertible on every real regular patch as in §3.5.


### 7.2. The characteristic equation and two curvature values

If \(\rho\) is nonzero on a patch, \(D\) has a simple complex zero in \(y\), with \(\sin^2(\nu y)=-1/\rho\). This is a nonreal meridian point, so all blocks in (CN1) are holomorphic there. The position tests are Laurent in the \(y\)-exponential with analytic coefficient functions of the other variables, by the unit \(K_2\)-motion and interpolation from the regular chart. Their spectral and gradient identities continue meromorphically. If this hypersurface were noncharacteristic, the isolated \(p_x^2\) row would violate [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md). Its normal must therefore be null. For the metric \(g_Z\) with cometric \(G_0(z;p_z,0)\), the equation is
\[
               |\nabla\rho|_{g_Z}^2=
               4\nu^2 A\,\rho^2(1+\rho) .                     \tag{CN2}
\]
Indeed the square of the \(y\)-derivative of \(\csc^2(\nu y)\) at the zero is \(-4\nu^2\rho^2(1+\rho)\).

We show that (CN2) cannot persist on the geometric continuation. With
\[
             f=D^{-1/2}=\frac{h\,\sin(\nu y)}
                               {\sqrt\gamma\sqrt{1+\rho t}}
\]
on a positive interval, the original metric on the meridian and horizontal transverse directions is \(g_Z+h^2dy^2+f^2dx^2\). The horizontal lifts of the \(z\)-directions differ from the coordinate fields by angular shifts depending only on \(z\), by completing the \(G_0\)-square in \(p_z\). They commute with the two meridian fields. The vertical torus block may depend on all the meridian coordinates, but the Koszul formula gives the usual doubly warped sectional calculation for this meridian plane. In particular, its sectional curvature at \(y\) is
\[
           \mathcal K=-\frac{f_{yy}}{h^2 f}
                         -\langle\nabla\log f,\nabla\log h\rangle_{g_Z}.
\]
For example the horizontal derivatives of the two meridian lengths give exactly the transverse parts \(-h\nabla h,\ -f\nabla f\) of the two diagonal covariant derivatives. The mixed derivative has only the \(x\)-component \(f_y/f\). The two unit meridian vectors are parallel along every horizontal transverse direction. Along a \(y\)-line the normalized \(x\)-vector is parallel.

Take the curvature values \(\mathcal K_0,\mathcal K_1\) at \(t=0,1\), by continuation. We obtain
\[
\begin{split}
 h^2\mathcal K_0&=\nu^2(1+3\rho)-|\nabla h|^2,\\
 h^2\mathcal K_1&=\frac{\nu^2}{1+\rho}-|\nabla h|^2+
                  \frac{h}{2(1+\rho)}\langle\nabla h,\nabla\rho\rangle .
\end{split}                                                      \tag{CN3}
\]
The two values are uniformly bounded by compactness of the original metric. We justify below exactly how they continue in the transverse direction, including through failures of the coordinate chart.

### 7.3. Continuation on the compact frame bundle

Fix a regular value \(y=y_0\) in the starting chart, \(t_0=\sin^2(\nu y_0)>0\). Use orthonormal frames containing the unit \(y\)-vector \(U\) and the unit \(x\)-vector \(W\), and write \(\flat\) for duality by the original metric. The following formulas define analytic functions on the open frame domain where both positive roots are nonzero.
\[
            h^2=q_2(U^\flat),\quad F^2=q_1(W^\flat),\qquad
            \rho=\frac{h^2}{\gamma F^2}-\frac{1}{t_0}.           \tag{CN4}
\]
Here and below we use the positive roots \(h,F\). They coincide with the preceding functions since \(U^\flat=h\,dy\) and \(W^\flat=f\,dx\), with \(F=f(y_0)\). Use horizontal derivatives on this bundle, defined by covariantly constant frames in the original metric. At the chosen frames these give the ordinary base gradients of the lengths even in directions where the chosen frame varies. Indeed the two vectors are eigenvectors of the corresponding self-adjoint tensors, so differentiation of the unit vectors contributes zero. Thus the horizontal derivatives of \(h,\rho\) are exactly the horizontal lifts of the \(g_Z\)-gradients above. Moreover \(|\nabla h|\) is bounded uniformly on the whole frame domain. For instance the smooth nonnegative function \(q_2(U^\flat)\) on the compact frame bundle has bounded second derivatives, so its positive square root has bounded first derivatives by Taylor's inequality.

The curvature values in (CN3) also have analytic extensions on this frame domain. Start the \(K_2\)-flow at \(U^\flat/h\), which has unit \(J_2\)-value. Take its position at the two fixed times from \(y_0\) to the chosen zero and extremum of the sine. Along this curve transport \(W\) in parallel and take as the other vector the projected velocity divided by the starting \(h\). Evaluate the curvature tensor on this pair in sectional order. These constructions depend analytically on the initial frame when \(h>0\), by completeness and analytic dependence. For the initial frames, the \(K_2\)-motion is the \(y\)-line and the vectors are exactly the unit meridian vectors. Their orthonormality and the curvature formula continue to the specified times even when the position chart fails, by analyticity of the transported vectors and the formula expressed using \(t\). The apparent singularity at \(t=0\) is removable.

Follow the horizontal lift of \(\operatorname{sgn}(\rho)\nabla \rho\) from such a frame with \(\rho\ne0\). At first this remains a frame of the indicated type, by the transverse parallelism just proved. Along the entire maximal interval with \(h,F>0,\ \rho\ne0,\ 1+\rho>0\), the equations (CN2), (CN3) hold with horizontal derivatives by the analytic identity theorem. The two transported pairs at the fixed times stay orthonormal by the same argument. Thus the curvature bound remains valid throughout, without a global meridian chart.

Now \(|\rho|\) increases and is bounded away from zero. The first identity in (CN3) bounds \(\rho\) above. Multiplying the second by \(1+\rho\) and using
\[
            |h\langle\nabla h,\nabla\rho\rangle|/2
                      \le \nu|\nabla h|\,|\rho|\sqrt{1+\rho}
\]
from (CN2) keeps \(1+\rho\) bounded away from zero. Also \(h\) stays bounded below. Otherwise take a sequence with \(h\to0\) and \(\rho\to r\ne0\). The first equation of (CN3) gives \(|\nabla h|^2\to\nu^2(1+3r)\), in particular \(r\ge-1/3\). The second gives
\[
           h\langle\nabla h,\nabla\rho\rangle/2
                         \longrightarrow\nu^2 r(4+3r).
\]
Cauchy–Schwarz would imply \((4+3r)^2\le(1+3r)(1+r)\), impossible since \(15+20r+6r^2>0\) on \(r\ge-1/3\).

By (CN4), \(F\) is then bounded below as well. The trajectory stays in a compact part of the analytic domain, so it exists for every positive time. But (CN2) makes the derivative of \(|\rho|\) equal to \(|\nabla \rho|^2\), bounded below by a positive constant. This contradicts boundedness. Consequently \(B\) vanishes identically in (CN1).


### 7.4. An erased coefficient contradicts the visible angular frequencies

Finally suppose \(B=0\) identically. Work over the principal part at zero linear angular momentum \(\eta=0\). Quotient by the linear torus. In this chart the reduced original squared speed is
\[
           A(z)\big(p_y^2+\gamma\csc^2(\nu y)p_x^2\big)
                            +G_0(z;p_z,0).
\]
This is a scalar family of round two-sphere cometrics in \(x,y\), with a transverse kinetic term independent of these variables. The parenthesis is the reduced \(q_2\). In particular all local rotations of this round two-sphere commute with the reduced geodesic flow.

Take a finite torus-invariant polynomial tuple \(u\) in the measured expressions whose position rank on the quotient is \(k\) somewhere. The invariant-polynomial argument of §4.2 applies. Choose it with full rank on a generic part of the box. Along each fixed-\(z\) two-sphere patch the components of \(u\) have one fixed finite frequency list along the unit round geodesics, from the \(K_2\) equations. This yields a finite-dimensional span of their dependence on the rotation parameter, uniformly for nearby \(z\). Here are details. On one connected small round patch the space of local analytic solutions of the geodesic recurrence with this fixed list is finite dimensional, since the initial jets of bounded order at one point determine the function along all short rays. It contains the functions for every nearby \(z\). It is stable as germs under local rotations, since those preserve the equation. On a smaller box evaluation on a basis of germs gives analytic coefficient functions of the rotation parameter. Thus rotating an initial unit tangent frame of the sphere at fixed two-sphere speed and fixed transverse data gives, at every sufficiently small geodesic time, a signal in a **single** finite-dimensional space of functions of that rotation parameter. Indeed the initial and evolved two-sphere positions are rotated by the same rotation, and the transverse motion is unchanged. As functions of time the span of these signals is therefore finite dimensional as well, by evaluating at a finite determining set of rotations. Analytic continuation gives the same time identities on the whole real line. In particular the union of all frequencies of this small rotation family is finite.

This is incompatible with full phase rank. To see it, use the coisotropic \(\eta=0\) on the locus of positive roots. There the period torus of all \(J_l,\eta\) is locally free at generic points as in §4.3. The restricted \(J_l\) have independent differentials there. Thus one can choose a starting point also of full observed quotient rank with the nonlinear angular velocities \(c_l J_l\) rationally independent in their period units. The \(c_l\) are the original nonzero coefficients of the sign squares, irrespective of the vanishing of \(B\) in (CN1). The time line is dense in the nonlinear torus at this point. The active characters of \(u\) on it span all \(k\) directions. Otherwise a nonzero infinitesimal angle would kill the whole position signal, and by commutation also the first time derivative. In quotient coordinates the initial pair of jets is \((u,du\cdot v)\) for the velocity of the reduced elliptic cometric. Its differential is injective on the reduced phase space, so the angular tangent would be a linear torus tangent before reduction. This contradicts local freeness.

Select \(k\) spanning characters. They stay active under small rotations of the chosen state by continuity. The character list near this family is finite from the original joint angular formulas, or by the separate fixed frequency lists for each root. Distinct active time frequencies stay distinct after shrinking, including separation from any other members of the fixed list by the initial rational independence. Each selected frequency is therefore constant on a connected small rotation neighborhood because the union was finite. It follows that all \(J_l\) are constant there. Yet \(J_1=|p_x|\) at \(\eta=0\) varies on an open family of rotated round frames. This contradiction proves CN.


## 8. Removing all the lines simultaneously

**Theorem CR.** Let \(L\) be the sum of all projected lines and let \(U_j\) be any remaining projected support. Then
\[
                         \dim((U_j+L)/L)\ge2 .
\]
In particular the smaller system of §4.3 is intrinsically free of projected lines. The statement does not impose any bound on the number of remaining supports.

To prove this, write the \(b\) projected lines first, with simultaneous meridians \(x_i\) and \(q_i=p_i^2+P_i(x_i)[\eta,\eta]\). Rank zero after projection is excluded by ambient momentum rank. Suppose the indicated dimension is one. The involutive distribution \(V+D_j+\sum_{i\le b}D_i\) supplies one additional coordinate \(y\) and transverse parameters \(z\). Choose \(y\) constant along the inner lines and torus, normalized by \(q_j\) as in §3.1, transporting the inner chart by \(B_j dy\). Use the common choice of meridian origins from §4.1 and the shifts depending on transverse parameters as in §7.1. The brackets put
\[
                 q_j=p_y^2+\sum_i b_i(y,z)\,q_i+V_*(y,z)[\eta,\eta].
\]
Call an index active if \(b_i\not\equiv0\). At least one is active since otherwise \(U_j\) itself is a line. The \(b_i\) are nonnegative. On a patch of positive active coefficients the corresponding \(D_i\) lie inside \(D_j\) by CT. All these statements are local at generic points.

As in §3.3, averaging over the selected normalized motions and linear angles at fixed \(z\) puts all the coefficients in a common span (CF4). Each nonzero \(b_i\) has equal residues as in §3.4, with constants locally fixed by the two period lists as in §7.1. For two active coefficients, their pole sets cannot meet. Indeed the metric
\[
                      dy^2+\sum_{i\ {\rm active}} b_i^{-1}dx_i^2
\]
is totally geodesic on a good compact intrinsic \(D_j\)-leaf. Use the same argument with zero remaining momenta as in §3.4. At a common pole the sectional curvature of the \(x_i,x_l\) plane would diverge like \(-1/(y-y_*)^2\), by the formula \(-f_i'f_l'/(f_i f_l)\) with \(f_i=b_i^{-1/2}\). These identities continue up to the pole on the real meridian as in §3.4, or by analytic continuation of the normalized curvature expression with the parallel unit \(x_i,x_l\)-vectors. Thus there are at most two active coefficients. If there are two they are necessarily proportional to the inverse squared sine and cosine, respectively, of the same argument. One common choice of \(y\)-origin therefore makes all \(b_i\) independent of \(z\) on the patch.

The momentum comparison with the original elliptic energy gives
\[
               2H=A(z)q_j+\sum_{i=1}^b B_i^*(z)\,q_i+
                                   G_0(z;p_z,\eta).
\]
In fact, after eliminating the \(x_i\) variables successively, the term independent of \(p_y\) and linear in a formal \(q_i\) in the remaining bracket makes the linear mixed coefficient of \(p_y\) vanish since \(b_i'\not\equiv0\) for any active index. The other comparisons are those of §7.1. In particular \(V_*\) is independent of \(z\). For each active \(i\), §§7.2–7.3 apply to its coefficient \(A b_i+B_i^*\), with \(x=x_i\). The added meridians are orthogonal, have no mixed rows and do not change the two-direction sectional curvature formula or the parallelism along horizontal transverse directions. Thus \(B_i^*=0\) for all active indices.

At \(\eta=0\) the reduced \(q_j\) is the round kinetic form in the active meridians and \(y\), up to constant rescaling of the meridian angles and metric. For one active direction it is the polar chart of a round two-sphere. For two it is the ordinary two-plane rotation chart of a round three-sphere. The remaining original Hamiltonian, including the inactive meridians, depends on this block only through \(A(z)q_j\). Consequently the local rotation and frequency argument of §7.4 applies, since the fixed-list tests on this round block are determined by finite jets in either dimension. A normalized momentum of any active line varies under the rotations. This contradiction proves CR.

Thus a configuration outside the line classification has a fixed component of dimension \(d-2b\), with \(k-b\ge3\) remaining directions, all of horizontal rank at least two. Moreover \(m-b\ge1\) by VT applied to that smaller system. If \(k-b=3\), the case \(m-b=1\) is excluded by §5, so \(m-b\ge2\) in that case. The spectral test in §5 takes place in the ambient system.
