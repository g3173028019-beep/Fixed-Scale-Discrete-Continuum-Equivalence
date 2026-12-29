# A symmetry obstruction for curved angular connections

## 1. Scope

A weighted version of the surface theorem [GS](geo_surfaces.md) fails without additional data. A smooth two-dimensional metric on the sphere and smooth positive density already allow the family
\[
       g=ds^2+\frac{\sin^2 s}{1+\kappa\sin^2s}\,d\phi^2,\qquad
       w=\sqrt{1+\kappa\sin^2s},\qquad \kappa>-1 .
\]
For the positive weighted Laplacian of \(w\,d\operatorname{vol}_g\) the operator is the round Laplacian minus \(\kappa\partial_\phi^2\). The spherical harmonics are a simultaneous basis, with bounded multiplication shifts in the standard degree and absolute azimuthal frequency coordinates for every finite observed band. The normalized measure is round. Thus the construction of [D](../dimensions_20261227/duality_max.md) gives dimension three for every complete embedding cutoff on compact positive time intervals. It uses precisely the positive kernel and summable weighted heat expansion, both valid here by ellipticity and compactness, plus the label condition just stated. The restriction to every geodesic of each letter is trigonometric as well. The Hamiltonian is the round geodesic Hamiltonian plus \(\kappa p_\phi^2/2\), a commuting correction, so a trajectory is a great circle followed by an arclength-linear azimuthal rotation. For \(\kappa\ne0\) the curvature is nonconstant. Indeed the angular radius \(a\) has \(a(s)=s-(1/6+\kappa/2)s^3+O(s^5)\), giving curvature \(-a''/a=1+3\kappa\) at the pole and \(1/(1+\kappa)\) at the equator.

We now use the **total** geometry in the orbit problems of [BR](rf_round.md) and [RN](rf_null.md). This supplies a mechanism forcing an integrable angular distribution that is independent of the weighted Laplacian on the quotient.

Consider a smooth invariant metric for the standard two-torus action on \(S^4\) or \(\mathbb{CP}^2\), with the smooth full-rank finite-frequency data in BR. On a principal orbit patch write
\[
  g=g_S+(d\phi+\mathcal B)^\top C^{-1}(d\phi+\mathcal B).
\]
Here \(S\) denotes the reflected base sphere, \(\phi\) the angles, \(C\) the vertical inverse metric and \(\mathcal B\) the connection one-form in a local section. The reflection group \(W\) flips the first two coordinates of the sphere in the bigon and all three coordinates in the triangle. The real analytic metric and Hamiltonian tensors below can be taken in local analytic slice coordinates. This follows in the finite-frequency application by [AQ](lead_analytic.md), the analytic isometric torus action and the analytic exponential slices at each stratum. It is enough that the base metric, tensors and connection curvature in the statement be analytic on the reflected sphere. Smoothness combined with the analyticity on a dense principal patch alone is not used to infer vanishing from a zero Taylor series.

**Theorem GW.** Let a real analytic torus-invariant quadratic first integral of the geodesic Hamiltonian on the total space restrict at zero angular momenta to a nonscalar quadratic first integral of the reflected base metric. Here nonscalar means it is not a constant multiple of kinetic energy. Then the angular connection is flat. Under the other hypotheses of RN this implies the standard round or Fubini–Study classification and its dimension \(d+1=5\). In particular any high-rank comparison in these classes with a nonflat angular connection would force **every** such total quadratic integral to have scalar horizontal restriction.

## 2. The projected linear equation

Let \(v\) denote base velocity and \(\eta\) the conserved angular covector. Write the torus-invariant integral in terms of these data as
\[
        \mathcal I=K(v,v)+2\sum_j\eta_j g_S(X_j,v)
                              +\sum_{j,l}R_{jl}\eta_j\eta_l .
\]
Only \(K\) and \(X_j\) will be needed. Both extend to analytic reflection-invariant tensors on \(S\). Here are details of the extension, since the mixed term differentiates at fixed momentum instead of fixed angular velocity.

In a slice with signed radii \(r_i\) at collapsed angles, write \(H=g_{\phi\phi}\) for the angular block. A normal complex slice is rotated independently by its corresponding primitive stabilizer circle. The noncollapsed torus directions can be chosen by extending these primitive circles to an integral basis. Coordinates on the signed section consist of the \(r_i\) and remaining real coordinates \(s\). Restrict tensors in these analytic coordinates, using a local angular section. The horizontal lift of a signed tangent vector \(v\) is \(\widehat v=(v,-\mathcal B v)\), with \(\mathcal B=H^{-1}g_{\phi S}\) smooth analytic in signed coordinates. Indeed after division of each collapsed row by \(r_i^2\), the matrix \(H\) extends as an invertible analytic matrix. Its limit has positive entries on the collapsed diagonal and zeros in every other position of the corresponding undivided columns at zero radii. Off-diagonal terms involving two collapsing circles are divisible by both squared radii. Mixed entries \(g_{\phi_i r_i}\) are odd and their linear coefficient vanishes by isotropy of the normal plane, hence they are \(O(r_i^3)\). The entries \(g_{\phi_i r_l}\) with \(i\ne l\) and \(g_{\phi_i s}\) are divisible by \(r_i^2\), since they are even in \(r_i\) and vanish there. The same statements hold for the covariant symmetric tensor \(I\) defining \(\mathcal I\) in the total velocities \( (v,-\mathcal B v+C\eta)\). The coefficient of the mixed term is obtained from \(I(\partial_\phi,\widehat v)\) by multiplying by \(C=H^{-1}\). The required cancellation follows from exactly the same divided-row argument. The horizontal coefficient is \(I(\widehat v,\widehat v)\). These two tensors are gauge independent. The signs of the radial coordinates correspond to fixed angular rotations, so they are reflection invariant across every wall. The same reasoning gives analytic extension of the curvature two-forms \(d\mathcal B_j\), which patch independently of the chosen local section.

Write \(\Omega_j=d\mathcal B_j=\kappa_j\,dA_S\) for the curvature scalar using the orientation on the sphere, and \(J\) for positive rotation by \(\pi/2\) on its tangent spaces. With the convention \(dA_S(v,u)=g_S(Jv,u)\), the base equation at first order in \(\eta\) is
\[
             \nabla_{\dot\gamma}v
                =-\sum_j\eta_j\kappa_j Jv+O(|\eta|^2).
\]
Indeed the reduced Lagrangian is \(\tfrac12 |v|^2+\langle\eta,\mathcal B(v)\rangle-\tfrac12\eta^\top C\eta\). Differentiating the quadratic integral at order zero gives the Killing equation for \(K\). Comparing each linear coefficient yields
\[
                g_S(\nabla_v X_j,v)=\kappa_j K(Jv,v)
                              \qquad\text{for all }v.             \tag{GW1}
\]
The trace on the right vanishes by symmetry of \(K\). It follows that \(X_j\) is divergence free. Since \(S\) is simply connected and oriented there is a globally defined analytic stream function \(\psi_j\) with \(X_j=J\nabla\psi_j\), chosen to have zero mean. Under every orientation-reversing reflection its value changes sign, because \(X_j\) is invariant and \(J\) reverses. In particular \(\psi_j\) vanishes on every mirror. In orthonormal principal directions of \(K\), (GW1) applied to the first direction gives
\[
                  \operatorname{Hess}\psi_j(e_1,e_2)=0.         \tag{GW2}
\]
The condition holds at every point with distinct eigenvalues of \(K\).


## 3. A nonumbilic vertex forces flatness

Suppose \(K\) has distinct eigenvalues at some vertex of the reflected chamber. Reflection invariance makes its principal lines the tangent lines of the two meeting mirrors. Choose local analytic unit eigenvector fields \(e_1,e_2\). Take analytic coordinates \(u,v\) tangent to these eigenlines on the whole neighborhood. For example integrate the two nonsingular one-dimensional line fields separately, taking analytic first integrals transverse to the other field. Each mirror stays a principal curve since reflection preserves \(K\) and fixes the mirror. Thus both axes are mirror arcs. The metric is diagonal in the resulting coordinates and (GW2) reads
\[
             \partial_{uv}\psi_j=A\,\partial_u\psi_j+
                                      B\,\partial_v\psi_j
\]
with analytic \(A,B\). The data on the axes are zero. A first nonzero homogeneous Taylor polynomial would consist entirely of mixed monomials since both axis restrictions vanish. Its mixed derivative cannot be zero, contrary to the equation in its lowest degree. Hence all Taylor coefficients vanish. By analyticity \(\psi_j=0\) on \(S\). By (GW1), \(\kappa_j\) vanishes wherever \(K\) has distinct eigenvalues, a dense open set. Thus \(d\mathcal B_j=0\) everywhere. The same proof applies for each component.

## 4. The all-umbilic case

A nonzero trace-free part of a surface quadratic Killing tensor has at most four zeros on the sphere, counted with their complex multiplicities. Here is the calculation, also giving the needed behavior at a fixed point. In a local oriented isothermal coordinate \(z=x+iy\), write \(g_S=\rho(dx^2+dy^2)\) and \(p_z=(p_x-ip_y)/2\). Express the quadratic integral in momenta as
\[
                 A(z,\bar z)p_z^2+\overline A(z,\bar z)p_{\bar z}^2
                                      +B(z,\bar z)p_zp_{\bar z}.
\]
The coefficient of \(p_z^3\) in its Poisson bracket with \(2p_zp_{\bar z}/\rho\) is, up to a nonzero scalar, \(\rho^{-1}\partial_{\bar z}A\). Thus \(A\) is a holomorphic section of the square of the holomorphic tangent line. Its vanishing is exactly equality of the two eigenvalues. If it vanished identically the remaining integral would be \(\mu(q) |v|^2\), and differentiating along all geodesics forces \(\mu\) constant. This is excluded.

By the genus-zero uniformization theorem use the Riemann sphere as the conformal coordinate surface. In a plane chart \(A\) is entire and transforms at infinity to \(z^{-4}A(z)\) in the inverted coordinate. Thus \(A\) is a polynomial of degree at most four with exactly four zeros counted with multiplicity and including infinity. Each vertex fixed by a product of the two meeting reflections is fixed by a conformal half-turn. Its tangent action is minus the identity. Invariance of \(A(z)\partial_z^2\) therefore forces any zero there to have even order, by comparing the first nonzero Taylor term with its pullback. This already rules out all vertices being umbilic in the triangle. There the sphere has six distinct vertices. In the bigon there are two, so if both are umbilic they account for all zeros with order two at each.

Place these two vertices at \(z=0,\infty\) on the Riemann sphere. Each mirror reflection fixes both individually and is antiholomorphic. After a constant rotation the two reflections are \(z\mapsto \overline z\) and \(z\mapsto-\overline z\), since their tangent axes meet at right angles. In these coordinates \(A(z)=c z^2\) with \(c\ne0\) real by reflection invariance. On the cylinder \(s+i\phi=\log z\), the base metric and integral can therefore be written
\[
             g_S=\rho(s,\phi)(ds^2+d\phi^2),\qquad
             I_0=c' p_s^2+2\mu H,\qquad
             H=(p_s^2+p_\phi^2)/(2\rho),
\]
with \(c'\) a nonzero real constant. Hamilton's equation for \(I_0\) gives \(\mu_s=-c'\rho_s,\ \mu_\phi=0\). Thus \(\rho\) is a sum of a function of \(s\) and a function of \(\phi\). Since it tends to zero uniformly at either end by smoothness at the two poles, it is independent of \(\phi\).

The tensor has distinct eigenvalues on the entire cylinder and its axes are the \(s,\phi\) coordinates. Equation (GW2) gives
\[
           \partial_s(\rho^{-1/2}\partial_\phi\psi_j)=0 .
\]
The first mirror \(\phi=0\) determines the additive constant in integration over \(\phi\). Consequently \(\psi_j=\sqrt{\rho(s)}\,u_j(\phi)\). Each \(\psi_j\) and its differential vanish at each pole. Indeed the derivatives along the two transverse mirrors there vanish. In coordinates \(z=e^{s+i\phi}\) near the first pole this gives \(\psi_j=O(e^{2s})\), while \(\sqrt{\rho(s)}\) is comparable to \(e^s\). Letting \(s\to-\infty\) proves \(u_j=0\). Apply (GW1) as before to obtain \(d\mathcal B_j=0\). This finishes the proof of GW.

## 5. When does a total integral suffice?

It suffices that a real analytic quadratic Killing tensor on the total space have nonscalar base restriction **after averaging** the horizontal part over the angular group. Indeed torus averaging preserves the Killing equation, and yields exactly this restriction. In particular, for a torus-invariant scalar analytic function \(f\) with uniformly finite real geodesic frequency count, the sum of the squares of its finitely many generic frequencies is a global torus-invariant analytic quadratic integral, by [AC](audit_rc.md), Section 3. When testing this condition, the total recurrence must be used before restricting to the zero angular momenta. Some roots of that recurrence may specialize with zero amplitudes on the horizontal subspace. The proof above cannot infer nonscalarity of the total integral merely from the existence of a nonscalar base recurrence. This distinction is relevant at complex equilibria.

Neither the weighted counterexample nor the first-order calculation involves taking a continuum limit of atomic models. The obstruction depends on the total torus geometry, and the mixed linear equation (GW1) has no analogue for freely prescribed radial weights.


## 6. All double zeros, including angular double poles

The preceding theorem removes the order-two obstruction in [RM](rf_mixed.md) even when \(Q\) has a pole. In fact the argument allows any finite pole orders for the two angular coefficients.

**Theorem GW2.** Continue the notation and high-rank assumptions of RM, with a gradient embedding as in RN. No generic branch divisor of order \(k=2\) can occur.

**Proof.** Near a generic point work in the chart of RM with \(x=t-a(b)\), \(p=x^2 g(t,b)\) and \(g\) holomorphic and nonzero. Write \(P,T,\eta\) for the momentum variables of (RM1). The cometric is meromorphic in \(t,b\), and the reduced Hamiltonian vector field on functions independent of \(\phi\) has the following components, with all partial derivatives of \(p,h,Q\) taken in the original coordinates \((t,b)\).
\[
 \begin{split}
 X t&=P,\quad X b=pT+h^\top\eta,\quad X\eta=0,\\
 X P&=-\tfrac12 p_t T^2-T h_t^\top\eta-\tfrac12\eta^\top Q_t\eta,\\
 X T&=-\tfrac12 p_b T^2-T h_b^\top\eta-\tfrac12\eta^\top Q_b\eta.
 \end{split}
\]
Choose an integer \(N\) larger by at least four than all pole orders in \(h,Q\). Change coordinates off \(x=0\) by
\[
                P=xA,\qquad \eta=x^N U,\qquad t=x+a(b).
\]
This change need not be symplectic. The point is that the derivation \(X\) itself now extends holomorphically. Indeed
\[
 \begin{split}
 Xx &= x(A+O(x)),\qquad Xb=O(x^2),\qquad XT=O(x),\\
 XA&=-g T^2-A^2+O(x),\qquad XU=-N(A+O(x))U .
 \end{split}                                                     \tag{GW3}
\]
All remainders are holomorphic. In the first equation use \(Xx=P-a'(b)Xb\). For the fourth, \(x^{-1}XP=-gT^2+O(x)\) since a first derivative of a meromorphic coefficient loses at most one order. Importantly, division by \(x\) in \(XA\) and \(XU\) does not change affine time.

At \(x=0,\ b=b_0,\ T=\tau\ne0,\ A=\lambda=i\sqrt{g(a(b_0),b_0)}\,\tau,\ U=0\) there is an equilibrium. Ordering the variables as \(x,b,T,A,U\), the linearization is block lower triangular with eigenvalues
\[
                       \lambda,\quad0,\quad0,\quad -2\lambda,
                                      \quad -N\lambda
\]
where the last one repeats over the angular variables.

Take the real invariant function \(f=pJ^2\) of RD, the gradient Gram determinant of two independent invariant algebra functions. Its continued expression is holomorphic with positive order \(l=2+2\operatorname{ord}J\) in \(x\). The least geodesic recurrence on the total space for \(f\), including the angular variables, is precisely the generic recurrence on these reduced coordinates. Its initial jets are computed by this vector field, without angular positions since the function is invariant. The change of coordinates is invertible away from the divisor, so the minimal order and coefficients transfer meromorphically. The total recurrence is the one used here, even though we evaluate it below at zero angular momenta.

By the analytic local-ring and equilibrium lemmas of [RN §§3–4](rf_null.md), all coefficients extend holomorphically at the new equilibrium and every specialized root is a sum of the linearized eigenvalues with nonnegative integer multiplicities. Thus all roots are integer multiples of \(\lambda\). At least one is nonzero. Indeed \(X\) preserves the ideal \((x^l)\). For a function \(x^l v\) the coefficient after applying \(X\), dividing by \(x^l\) and evaluating at the equilibrium is \(l\lambda\,v(0,b_0,\tau,\lambda,0)\). Iteration gives the root \(l\lambda\) in the specialized recurrence by evaluating its leading term on \(f\).

The sum of squared recurrence roots therefore has value \(\lambda^2\) times a strictly positive integer. Up to a fixed sign convention this sum is the analytic torus-invariant total quadratic Killing integral of AC, since generic real frequencies have purely imaginary derivative roots. Suppose its restriction to horizontal variables were a constant multiple of kinetic energy. This real identity at \(\eta=0\) continues meromorphically to the Fermi chart and after the coordinate change to \(U=0\). But there \(2\mathcal H=x^2(A^2+gT^2)\) vanishes at the equilibrium, a contradiction. A pointwise scalar restriction would also have constant scalar by the Killing equation.

GW now makes the angular connection flat. The complete flat-connection result [RN](rf_null.md) implies a round reflected metric. Its normal Jacobi quotient has no branch point, contrary to the proposed divisor. This proves GW2. \(\square\)

The remaining obstruction to reducing RM completely by this method is a simple zero with nonvanishing mixed column and regular total cometric. The coordinate change above specifically uses \(p=x^2g\) or higher vanishing. At a simple zero the transverse momentum equation in the normal direction has a nonzero constant term at \(P=0,T\ne0,\eta=0\).


## 7. A rotational reflected metric forces a flat connection

The following result uses the two mirrors through the rotation poles, as in the end of [RN §5](rf_null.md). The residual azimuthal symmetry here concerns the reflected orbit metric. It need not be induced by any isometry of the original total metric.

**Theorem GW3.** In the bigon setting of [RM](rf_mixed.md) with the gradient embedding, suppose the reflected base has a rotational metric and its two mirrors are meridians through the rotation poles. Then the entire angular connection is flat, and the standard conclusion of [RN](rf_null.md) holds.

**Step 1. Radial test functions become ordinary polynomials on the model sphere.** The proof of [RN §6](rf_null.md) up to the last application of RD uses only the radial invariant trigonometric geodesic data, their gradient products and their separation of the bigon. All those properties follow in the presence of a connection as well. Horizontal lifts of base geodesics at zero angular momenta are still geodesics. Thus after scaling the base one may put \(z=\cos s\), \(0<s<\pi\), azimuth \(\phi\), and write
\[
                   g_S=ds^2+D(s)^{-1}d\phi^2,\qquad
                   D(s)=\csc^2s+\kappa,\qquad \kappa>-1 .
                                                                    \tag{GW4}
\]
If \(\kappa=0\), use [BR](rf_round.md) directly. Suppose \(\kappa\ne0\). Write
\[
                    X_+=\sin s\, e^{i\phi},\qquad
                    X_-=\sin s\, e^{-i\phi},\qquad
                    X_+X_-=1-z^2.
\]
The radial invariant members of the algebra are trigonometric polynomials jointly in the signed meridian parameter \(s\) and \(\phi\), by meridian jets at a pole as in RN. Smoothness at the poles implies they are polynomials in \(z,X_+,X_-\). Indeed a fixed azimuthal frequency \(a\) has a trigonometric amplitude in \(s\) whose parity at both endpoints is \((-1)^a\) and whose Taylor coefficients through degree \(|a|-1\) vanish there when \(|a|>0\). This follows by Taylor expansion in the smooth polar normal coordinates. For even \(a\) the amplitude is a polynomial in \(\cos s\). For odd \(a\) it is \(\sin s\) times such a polynomial. The vanishing at both poles supplies the remaining factors \(\sin^{|a|}s\) by divisibility in \(z\), with the initial factor counted in the odd case. Multiplication by \(e^{ia\phi}\) gives the claim.

Use the signed angular section on the reflected sphere away from mirrors, writing the two total-space angles as \(\xi_{\rm ang}\) and the connection as \(\mathcal B\). For any nonzero torus character component \(f=h\,e^{i w\cdot\xi_{\rm ang}}\) in the gradient algebra put
\[
                   q=|h|^2,\qquad
                    \alpha=d\log h-i w\cdot\mathcal B .
\]
Here \(d\log\) denotes the logarithmic derivative with no choice of a logarithm. Then \(q\) is a nonzero polynomial as above. On \(h\ne0\), \(\alpha\) is a rational one-form on the affine quadric \(X_+X_-=1-z^2\). Indeed its contraction with any invariant gradient \(\nabla u\) is \(\Gamma(f,u)\bar f/q\), a ratio of invariant polynomials. Two independent gradients exist on an open patch, and the cometric of (GW4) itself is rational on the quadric. Inverting the two equations gives a rational expression on the principal chart, with the identity extending across the real points of every open chamber by the invariant formulas. We use the coordinates \((z,X_+)\) where \(X_+\ne0\), and \(X_-\) is eliminated. On this chart \(q\in\mathbb C[z,X_+^{\pm1}]\).

**Step 2. A double Laurent cover of a generic geodesic.** Choose a real \(l\) with \(0<|l|<1\) and \(\kappa l\) irrational, and put \(A=(1-l^2)^{1/2}\). The base geodesics having unit speed for the round part of the kinetic Hamiltonian and axial momentum \(l\) satisfy
\[
 \begin{split}
         z&=A\sin t,\qquad X_+= e^{i\kappa l t}(\cos t+i l\sin t),\\
           \dot z&=A\cos t,\qquad
      \dot X_+/X_+=-\frac{z\dot z}{1-z^2}
                  +i l\left(\frac1{1-z^2}+\kappa\right).
 \end{split}                                                      \tag{GW5}
\]
The omitted azimuthal initial rotation can be chosen zero. This follows from adding the commuting axial drift to the ordinary great circle. Put \(y=e^{it}\), \(v=e^{i\kappa l t}\) and let \(\delta\) be the derivation \(\delta y=i y,\ \delta v=i\kappa l\,v\). Write \(\Phi_l(y,v)=(z,X_+,X_-)\) for the Laurent substitution in (GW5), with \(X_-=v^{-1}(\cos t-i l\sin t)\). It is a dominant map onto the quadric. Over an ordinary value of \(z\), the two sheets have opposite values of \(\dot z\) and \(X_+\) is free. Its induced field extension is obtained from \(\mathbb C(z,X_+)\) by adjoining \(\sqrt{A^2-z^2}\).

The horizontal lift of the real trajectory gives a finite exponential sum \(u(t)\) for the value of \(f\), with squared modulus \(\Phi_l^*q\) and logarithmic derivative \((\Phi_l^*\alpha)(\delta)\). For the derivative identity one may take any real open arc with \(h\ne0\) in a chamber, and then continue. Such arcs exist by density of \((y,v)\) on the real two-torus and the regularity of \(q\). In the rational linear span of all frequencies appearing, every difference of frequencies of \(u\) lies in the span of \(1,\kappa l\). Otherwise a rational functional killing \(1,\kappa l\) and nonconstant on the frequencies of \(u\) would give a nonzero nonconstant extremal group in \(|u|^2\). The product of the extreme groups cannot vanish because exponential polynomials form a domain. Thus for some integer \(D_*>0\), some real \(\sigma\), and a Laurent polynomial \(P\),
\[
       u=e^{i\sigma t}P(Y,V),\qquad
               Y^{D_*}=y,\quad V^{D_*}=v,\qquad
                   P P^*=\Phi_l^*q ,
\]
where \(Y=e^{it/D_*}\), \(V=e^{i\kappa l t/D_*}\) along the trajectory and star conjugates coefficients and inverts both variables. The last identity holds in the entire Laurent ring by independence of the real frequencies. The derivation \(\delta\) extends to this ring by differentiating the power equations. The logarithmic derivative identity gives
\[
        (\Phi_l^*\alpha)(\delta)=i\sigma+\delta P/P .
\]
It holds rationally, by clearing denominators and the same independence argument. The left side lies in \(\mathbb C(y,v)\). Multiplying \(P\) over the \(D_*^2\) root-of-unity substitutions of \(Y,V\) gives a Laurent polynomial \(R(y,v)\) dividing \((\Phi_l^*q)^{D_*^2}\), since the corresponding identity for \(P^*\) is also invariant. Taking logarithmic derivatives and averaging gives
\[
           (\Phi_l^*\alpha)(\delta)=
                   i\sigma+D_*^{-2}\,\delta R/R.                 \tag{GW6}
\]

**Step 3. Every nonvertical factor descends.** Factor \(q\) in \(\mathbb C[z,X_+^{\pm1}]\). Separate the vertical factors depending only on \(z\), monomial units, and the irreducible factors \(q_j\) depending genuinely on \(X_+\) up to monomial units. Choose the original \(l\) so that each such factor remains irreducible as a Laurent polynomial in \(X_+\) over the extension \(\mathbb C(z,\sqrt{A^2-z^2})\). This excludes just finitely many additional values. Indeed \(\mathbb C(z)[X_+^{\pm1}]/(q_j)\) is a finite field extension after localization in \(z\). For all but finitely many \(A\) the element \(A^2-z^2\) has valuation one at a place of that extension over \(z=A\). To see this, avoid zeros of the extreme coefficients and the discriminant of the polynomial obtained by clearing monomial units in \(X_+\). At a simple nonzero root the implicit function theorem gives a local analytic branch in \(z\), hence valuation one since \(A>0\). The field cannot contain a square root. The tensor product with the quadratic extension remains a field, proving irreducibility after extension.

Over \(\mathbb C(y)\), the coordinate \(X_+\) is \(v\) times a unit. Thus in \(\mathbb C(y)[v^{\pm1}]\) the only nonunit factors of \(R\) in (GW6) are the substituted \(q_j\). The units are monomials in \(v\) times nonzero rational functions of \(y\). Their logarithmic derivatives along \(\delta\) depend on \(y\) only. Consequently some rational numbers \(r_j\) give a rational one-form
\[
            \beta=\alpha-\sum_j r_j\,d\log q_j
\]
with \((\Phi_l^*\beta)(\delta)\in\mathbb C(y)\), hence independent of \(X_+\) on both sheets over \(z\). Write \(\beta=B\,dz+C\,d\log X_+\) with coefficients rational in \(z,X_+\). On the two sheets the contraction is
\[
              \left(B-\frac{z C}{1-z^2}\right)(\pm\sqrt{A^2-z^2})
                   +i l \left(\frac1{1-z^2}+\kappa\right) C .
\]
Adding and subtracting the two values shows that both \(B\) and \(C\) depend only on \(z\). This implies that \(d\alpha=d\beta\) is invariant under all axial rotations and changes sign under meridian reflection, since \(d\log X_+\) changes into \(d\log(1-z^2)-d\log X_+\). On the real interior, however, \(d\alpha=-i w\cdot d\mathcal B\) is invariant under the meridian mirror as a two-form. These are the same form on both sides of the mirror by Step 1. It must vanish. The available \(w\)'s span the two angular directions by the embedding, so \(d\mathcal B=0\). This proves GW3. \(\square\)

In particular if a nonround rotational base arose from a high-rank comparison, its nonzero deformation parameter in (GW4) would already lead to a contradiction by the simple-pole argument of RD after the connection is flattened. Finite frequency of the lifted observables, rather than a prescribed lift of the extra azimuthal isometry, gave this conclusion.


## 8. Rank-one phase closures on the reflected projective triangle

There is a second symmetry reduction, independent of the quadratic mixed equation. In the triangle case under the same embedding hypotheses, suppose on a nonempty open set of reflected base unit states the joint geodesic frequencies of a finite invariant tuple separating the principal orbit points have rational rank at most one on a nonmeagre subset. In particular it suffices that the generic joint frequencies on one such patch have rational rank one. The conclusion of BR then holds.

Here is a precise tuple choice. Enlarge the given embedding by its finite torus translates and choose character coordinates. Their squared moduli and real and imaginary parts of all invariant products separate torus orbits. Finitely many suffice. For each subset of the finite available character list, use a finite integral generating list of its integer relation lattice and the corresponding products of positive powers of the coordinates and their conjugates, putting each integer sign into the respective positive or conjugate power. For a fixed nonzero support, equal moduli and equal products say that the ratio of the phase lists annihilates the relation lattice. That ratio belongs to the image torus, by an integer diagonalization of the character matrix. The same construction handles every support. Thus the resulting tuple separates the chambers modulo \(W\).

At a generic state in a regular frequency patch the minimal recurrence detects finitely many analytic frequency functions, by Section 2 of GS. This applies on the reflected sphere by the horizontal argument of BR. On a nonmeagre subset of rank one, all frequency functions must be proportional over \(\mathbb Q\) on some open patch. Indeed the countable union of the closed sets for the possible integer proportions covers this subset off a nowhere dense analytic rank-drop set. On such a patch one common positive analytic frequency \(\omega(v)\) gives period \(2\pi/\omega(v)\) for the tuple along the geodesic.

Equality of the tuple on the principal chamber identifies states up to signs. More explicitly at each time the shifted base point belongs to the \(W\)-orbit of the initial point at that same time. Around an interior time the sign relating the two points is fixed by continuity and freeness there, hence by differentiation relates the velocities. Geodesic uniqueness makes the shifted geodesic the same fixed reflected geodesic at every time. Doubling the period suffices. We thus have smoothly varying periods \(4\pi/\omega(v)\) for the actual unit base geodesics on an open patch. The first variation of length for this smooth family of closed geodesics proves that these periods are constant there. The period map of the geodesic flow at this fixed time is real analytic and is the identity on a nonempty open set, hence everywhere on the connected unit tangent bundle. No global integration of a period function is needed.

For the triangle the reflected metric has antipodal symmetry. The quotient metric on the real projective plane therefore has all geodesics closed. By [Pries, *If all geodesics are closed on the projective plane*](https://arxiv.org/abs/0710.0951) it has constant curvature. This implication is also discussed in [Lange, *On metrics on 2-orbifolds all of whose geodesics are closed*](https://arxiv.org/abs/1603.08455). Lifting and applying BR proves the assertion.

For the bigon the same argument until the last paragraph leaves a sphere all of whose geodesics are closed, without an automatic antipodal symmetry. Rotationality still suffices by GW3. No general inference of roundness from closedness of all geodesics on a two-sphere is made.

## 9. Remaining case

The conclusions here resolve all order-two branch divisors of RM. With a nonflat angular connection, a nonround example in this approach would have to pass all of the following tests.

* The complex normal Jacobi quotient can branch only at simple zeros of its derivative after a suitable real projective change of coordinate. At such a point the total cometric in the meridian chart must be holomorphic and nonsingular, with nonzero mixed term.
* Every analytic torus-invariant quadratic integral on the total space has scalar horizontal restriction.
* A rotational reflected bigon of the stated type is impossible. On the reflected triangle generic invariant frequency lists have rank at least two.

This leaves the simple-zero test and does not assert sufficiency of any of these necessary conditions.
