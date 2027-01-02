# Uniform geodesic derivatives across action and observation singularities

Work on the compact connected analytic cover \(X\) of the full-rank experiment. Use the action space \(E\), ambiguity group \(W\), moment map \(\mu:T^*X\to E/W\), carrier lattice, local compact actions, and homogeneous quadratic center in [MO](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/monodromy.md). Write \(b\) for any lift of the moment value. In particular
\[
 H(x,p)=\tfrac12|p|_x^2=\tfrac12\langle b,Sb\rangle,\qquad
 J(x,p)=\tfrac12|b|^2\asymp H(x,p),
\]
with \(S\) symmetric and \(W\)-equivariant. Denote the \(H\)-flow by \(G^t\). All derivatives below are on the **actual cotangent bundle**. Norms on bounded momentum sets are measured using any fixed smooth metric. The conclusions for \(G^t\) descend to the original manifold by the finite cover.

Three approaches give complementary results.

* NT1–NT6 prove degree-\(k\) bounds in derivative order \(k\) for arbitrary **abelian** action ambiguity and a larger fixed-point-free block class. In particular this settles the full first-derivative question when \(s=d\) and the reached multiplicities are bounded, since [RX2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-AX.md) gives an elementary abelian group then.
* SW1–SW4 treat **arbitrary** ambiguity along simple reflection walls at \(s=d\). Only a finite union of codimension at least two in action space can still support a limiting failure in this full-phase case.
* BP1–BP6 apply at arbitrary phase dimension and arbitrary ambiguity. A failure requires unbounded phase poles and a real position at which even local invariant jet interpolation has pole cost at least linear in order. The proof replaces true long times by a definable family of compact angular shifts with identical jets at a chosen state.

The general case with nonabelian ambiguity and this pole obstruction is unresolved here. The arguments use the singular local actions and the polynomial center, without a continuum limit.

The new point in NT is to use one compact leaf at maximum tensor rank as a place to estimate derivatives on **every** leaf. The large auxiliary conormal in this argument costs nothing in the position experiment. After a short displacement it permits us to replace the momentum by one as small as the active part of the actions. This also handles multiple simultaneously small actions of arbitrarily disparate sizes. The compact-leaf argument grew from an exchange with the author of [the sign analysis](signs.md).

## NT1. A class with a global linear bound

Suppose there is an orthogonal decomposition
\[
    E=L_1\oplus\cdots\oplus L_m
\]
into rational \(W\)-stable subspaces with the property
\[
  v\in L_j\setminus\{0\},\quad Rv=v,\quad R\in W
       \quad\Longrightarrow\quad R|_{L_j}=1.                  \tag{NT1}
\]
We may assume each \(L_j\) is \(S\)-stable. Indeed one may combine all summands having the same kernel for the \(W\)-action. Property (NT1) persists. An equivariant map between summands with different kernels vanishes, by choosing an element acting trivially on one and without fixed vectors on the other. The resulting blocks are preserved by **every** equivariant matrix.

**Theorem NT.** In this class,
\[
      \sup_{|p|\le P}\|dG^t_{(x,p)}\|\le C_P(1+|t|)
                   \qquad(t\in\mathbb R,\ P<\infty).             \tag{NT2}
\]
The same bound holds for the flow of every invariant quadratic in the actions, with no definiteness requirement. On unit states the upper bound for the geodesic flow is sharp in order whenever \(\operatorname{rank}S>1\). For rank one the unit flow has bounded derivative. The theorem permits arbitrary spectral multiplicities, arbitrary phase dimension and singularities of the original observation and of all the quadratic tensors.

For example **every abelian ambiguity group** qualifies. On the complexification simultaneously diagonalize this finite orthogonal group, then collect characters by their kernels. Each such sum is defined over the rationals. Explicitly the projector to characters trivial on \(N\le W\) is the average over \(N\). Subtract projectors to exact larger kernels recursively, in decreasing order of subgroup size. The exact-kernel projectors are rational and orthogonal, and their images satisfy (NT1). No product hypothesis on the independent signs or rotations is needed. Condition (NT1) also permits some nonabelian representations, such as the fixed-point-free action of the quaternion group by left multiplication on the quaternions.

## NT2. Freedom to add conormals

For an arbitrary rational \(W\)-stable \(L\le E\), write
\[
  K=K_L=\tfrac12|P_L b|^2=\tfrac12 B_x(p,p),\qquad
  \mathcal D_x=\operatorname{im} B_x,\quad
  N_x=\ker B_x=\mathcal D_x^\perp\subset T_x^*X .
\]
Here \(B_x\) denotes both the symmetric nonnegative tensor and its map on covectors. Use \(N_x\) in the annihilator sense. No splitting condition (NT1) will be used through NT4. Denote the flows of invariant quadratics \(Q_A=\langle b,Ab\rangle/2\) supported on \(L\), meaning \(A=P_L A P_L\) is symmetric and \(W\)-equivariant, by \(\Phi_A^u\). They are analytic, commute with one another and \(G\), and are complete by preservation of \(H\). Let \(\Psi=\prod_i\Phi_{A_i}^{t_i}\) be any such product.

For \(x\) in the dense open locus of independent position gradient coordinates,
\[
                  \pi\Psi(x,p+\eta)=\pi\Psi(x,p)
                       \qquad(\eta\in N_x).                    \tag{NT3}
\]
In fact the signals of every original gradient expression agree for such momenta at **every** \(x\). To prove the latter, take one fixed linear combination of the generating quadratics and use its flow with variable time \(u\). On regular phase tori a fixed gradient expression is a trigonometric polynomial from a fixed finite list of characters, by [MO5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/monodromy.md). Its time frequencies have absolute values bounded by \(C|P_L b|\). Its amplitudes after grouping are bounded by the global supremum by time averaging. Consequently its \(k\)-th time derivative at zero is bounded by \(C_k|P_L b|^k\), first on the dense regular locus, then everywhere by continuity. That derivative is a polynomial in the initial momentum since the Hamiltonian is quadratic in it. The bound is constant on the affine space \(p+N_x\), so the polynomial is constant there. All the jets agree, hence all the signals by analyticity in time. At a regular \(x\) invert the gradient coordinates for small times and continue the identity of the actual positions analytically. Taking the coefficients of the linear combination to be the desired \(t_i\) proves (NT3).

We also need a tangent-space observation at arbitrary states. Every invariant polynomial of \(P_Lb\) is a polynomial in momentum by [AX](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/action-extension.md) and bounded on each \(p+N_x\), so the finite orbit of \(P_Lb\) is constant there. If \(v\in L\cap\operatorname{Fix}(W_b)\), the local action Hamiltonian \(\langle v,I_b\rangle\) of MO2 has zero momentum derivative along \(N_x\) at \((x,p)\), since its values along this affine space locally belong to a finite set. Therefore its Hamiltonian generator projects into \(\mathcal D_x\).

## NT3. Existence of a compact maximum-rank leaf

Choose \(x_*\) at both maximum rank of \(B\) and full gradient rank. The regular distribution \(\mathcal D\) on the maximum-rank open set is involutive by MO5. The \(K\)-trajectory through **every** \((x_*,p)\) stays over this open set. In fact at an endpoint \((y,q)=\Phi_{P_L}^t(x_*,p)\), varying \(q\) by any element of \(N_y\) leaves the gradient signals unchanged for reverse times. At reverse time \(t\) the trajectory is over \(x_*\). On a short interval about this time the position variation is zero by full gradient rank. So is the variation of the base velocity \(B_x p\). The inverse differential thus injects the vertical copy of \(N_y\) into the vertical copy of \(N_{x_*}\). This proves maximal rank at \(y\), even if \(y\) is singular for the observations.

On the regular leaf through \(x_*\), the cometric induced by \(B\) gives an ordinary intrinsic Riemannian metric. In foliated coordinates the intrinsic equations for position and leaf covector are the projections of Hamilton's equations for \(K\), since \(K\) is independent of the conormal components. All geodesics from \(x_*\) therefore exist for all time in the intrinsic leaf. The Hopf–Rinow theorem gives completeness.

Each of these geodesics returns arbitrarily close to \(x_*\) **intrinsically** at arbitrarily large positive times. Indeed MO2 gives translation by \(P_Lb\) on the torus at the initial state. The velocity lies in the rational subspace \(L\cap\operatorname{Fix}(W_b)\). Near the identity in its subtorus, the projected angular paths stay on a single regular plaque through \(x_*\) by the tangent-space observation of NT2. Returns in the compact subtorus thus give returns in the topology of that plaque. The zero velocity case is immediate. A noncompact complete leaf would have a unit minimizing ray from \(x_*\), obtained by taking limits of minimizing segments to points escaping intrinsic balls. This contradicts these returns. We have proved that the leaf is compact and hence embedded. The zero-rank case gives a point.

In particular, for arbitrary \(x\in X\) we can find an \(\eta\in N_x\) with \(|\eta|\le\operatorname{diam}(X)\) whose original \(H\)-geodesic reaches this compact leaf at time one. Take a minimizing segment to its nearest point. The terminal covector annihilates the leaf and \(K\) is conserved, so the initial covector is in \(N_x\). The constant segment is allowed.

## NT4. Normal transport of the derivative

Fix the above \(L\) and a product \(\Psi\) supported on it. Put \(e=|P_L b|\). Consider a regular-gradient start \((x,p)\) with \(|p|\le P\). Choose \(\eta\) from NT3, held fixed under vertical variations of \(p\). For a sufficiently large positive \(D\) set
\[
    (y_j,q_j)=G^{\tau_j/D}(x,p+D\eta),\qquad
                \tau_1=1,\quad\tau_2=1+c ,
\]
where \(c>0\) is small and fixed. Both \(y_j\) lie in a fixed relatively compact open subset of maximum tensor rank by compactness of the leaf and short-time continuity. Indeed by kinetic scaling they are the positions at time \(\tau_j\) from \((x,\eta+p/D)\). Consequently
\[
     |q_j|\le C D,\qquad
     \|\partial_p y_j\|\le C/D,\qquad
     \|\partial_p q_j\|\le C .                                  \tag{NT4}
\]
Take fixed local vector bundle charts from finite covers. Orthogonally project \(q_j\) off \(N_{y_j}\), obtaining \(p_j\). The projection is smooth with uniformly bounded first derivatives on this set. Conservation of \(K\) and (NT4) show
\[
             |p_j|\le C e,\qquad \|\partial_p p_j\|\le C .         \tag{NT5}
\]
Here the large momentum pays only the factor \(D\) paired with \(D^{-1}\) in the derivative of the projection. Identity (NT3) holds on the whole maximum-rank set by continuity, using the smooth kernel bundle there.

By commutation and (NT3), the two positions
\[
           \pi\Psi(y_j,p_j)
       =\pi G^{\tau_j/D}\Psi(x,p+D\eta)                           \tag{NT6}
\]
belong to a single original geodesic with its time variable divided by \(D\). Its speed in that variable is at most \(\operatorname{diam}(X)+1\) for large \(D\). Choose \(c\) small enough that the two positions recover its state at parameter \(1\) by the short exponential inverse, and hence its position at parameter zero, with a **uniformly bounded** differential. That last position equals \(\pi\Psi(x,p)\) by (NT3). These identities also hold under the vertical variations. Thus a position derivative bound for the normalized product at the two regular starting points suffices. Importantly, no derivative of the choice of nearest point is taken.

More explicitly, for any \(r\ge e,\ r>0\), let \(\Psi_r\) denote the product with all times multiplied by \(r\). Kinetic scaling changes the left side of (NT6) to \(\pi\Psi_r(y_j,p_j/r)\). The starting momenta are now uniformly bounded. If \(\|d\Psi_r\|\le B_*\) at these two normalized states, (NT4)–(NT6) yield, taking \(D\) as large as necessary,
\[
               \|\partial_p(\pi\Psi)(x,p)\|\le C B_*/r .          \tag{NT7}
\]
In stating the estimate for \(r\) depending on the tested state, all constants \(r,D,\eta\) are held fixed in taking the derivative. A common bound for the whole differential at the normalized states is convenient, but one for the position projection there also suffices.

**From vertical position derivatives to the whole differential.** If such a uniform vertical bound \(B\ge1\) holds throughout a momentum disk, it bounds \(d\Psi\) there up to a fixed multiple. This holds for every symplectic map commuting with \(G^s\) and preserving \(H\). Otherwise take maps and states with \(\|d\Psi\|/B\to\infty\). By compactness, pass to limits in source and target states, and divide the differentials by their norms to obtain a limit map \(M\) of norm one and isotropic image by symplecticity. Along the two limiting original geodesics transport this map as
\[
           M(s)=dG^s_{\rm target}\, M\,(dG^s_{\rm source})^{-1}.
\]
Its upper-right block is zero for every small \(s\), by commutation and the vertical bound at the translated starts. Use parallel Jacobi coordinates \((J,\nabla_s J)\), identifying vectors and covectors by the metric. Write \(M(s)=\left(\begin{smallmatrix}A&0\\D'&F\end{smallmatrix}\right)\). The derivative equation is
\[
    \dot M=\begin{pmatrix}0&1\\-R_2&0\end{pmatrix}M
                -M\begin{pmatrix}0&1\\-R_1&0\end{pmatrix}
\]
with the two curvature operators. The upper-right equation says \(F=A\). The diagonal equations then give \(\dot A=D'=-\dot F\), so \(D'=0\). The image of \(\operatorname{diag}(A,A)\) can be isotropic only for \(A=0\), a contradiction.

## NT5. Proof of the global estimate

Use one fixed supported invariant quadratic \(Q_{A_j}\) for each block \(L_j\) of NT1. We prove for any subset \(I\) and any independent times
\[
    \left\|d\!\prod_{j\in I}\Phi_{A_j}^{t_j}\right\|
                  \le C_P(1+T),\qquad T=\max_{j\in I}|t_j|,     \tag{NT8}
\]
on \(|p|\le P\), by induction on \(|I|\), simultaneously for every finite speed cap. The empty case and \(T\le1\) are immediate. Let \(L=\bigoplus_{j\in I} L_j\) and take \(r=\max(e,1/T)\) in NT4. For \(r=1/T\) the normalized times are bounded and so are the normalized initial data, giving \(B_*=O(1)\) in (NT7).

When \(r=e>1/T\), the normalized states have \(|P_L b|=1\). Indeed adding the conormal, the original short flow and the momentum projection all preserve \(K_L\), and the final dilation divides it by \(r^2\). Some block \(j\in I\) has \(|P_{L_j} b|\ge |I|^{-1/2}\). On the compact set of such normalized data the \(j\)-th flow is an analytic compact action at varying velocity on finitely many saturated neighborhoods. At a given lift \(b_0\), (NT1) implies that \(L_j\subset\operatorname{Fix}(W_{b_0})\). By MO2 the \(L_j\) translations act there and \(v_j=A_j b\) is a smooth local function of the moment value. Thus \(\Phi_{A_j}^{u}\) translates by \(u v_j\) throughout that neighborhood. The action differential at fixed angle and the angular generators are uniformly bounded after shrinking to relatively compact saturated neighborhoods and taking a finite cover. The local coefficient \(v_j\) is invariant under every other factor.

Apply the \(j\)-th factor last, and denote the product of the other normalized factors by \(\Psi'\). Differentiation at the original normalized state gives the sum of the fixed-angle differential times \(d\Psi'\) and the angular generators at the output applied to \(r t_j\, d v_j\). The equality \(v_j\circ\Psi'=v_j\) is essential for the latter term. The neighborhood contains the entire common moment fiber. By induction and these bounds,
\[
                       B_*\le C(1+rT).
\]
Thus (NT7) gives \(O(T)\) in either case. The vertical position estimate extends by continuity from starts of full gradient rank to the whole disk at each fixed list of times. The Jacobi argument of NT4 gives (NT8), completing the induction. Taking \(A_j=S|_{L_j}\) extended by zero and all \(t_j=t\) proves (NT2).

For the unit lower bound at rank greater than one, the differential of \(Sb\) on the unit shell has positive rank on an ordinary regular torus. Differentiating the time-dependent angular translation there gives a nonzero linear term with norm bounded below by a positive multiple of \(|t|\), since the action is locally free on that compact torus. The fixed-angle term there is bounded. At rank one the lifted unit velocity takes only finitely many values because \(\langle b,Sb\rangle=1\). It is locally constant in each MO2 model, so the actual unit flow on that neighborhood is a fixed one-parameter subgroup of its compact action. A finite cover proves the bounded estimate.

## SW1. A simple wall at full phase dimension

Here is a different result for **nonabelian** ambiguity, with no assumptions on vanishing orders at the singularity. Assume \(s=d\). Fix an attained \(b_0\ne0\) such that

1. \(W_{b_0}\) is generated by one reflection, with fixed space \(L\) of dimension \(d-1\).
2. The \(L\)-torus of MO2 is locally free throughout the fiber over \([b_0]\).

**Theorem SW.** The differential of the original geodesic flow is \(O(1+|t|)\) uniformly on a saturated neighborhood of this fiber. Hence, on a compact speed annulus at full phase dimension, a failure of the global bound must accumulate over a higher stabilizer or over values where the stabilizer-fixed torus loses rank. By MO3 these exceptional lifted values lie in finitely many rational subspaces of codimension at least two. The assertion about the location concerns a sequence witnessing failure with ratios tending to infinity.

In the branch ball of MO2 write \(u=P_L b\), \(f=|P_{L^\perp}b|^2\), \(\rho=\sqrt f\). Both \(u\) and \(f\) are analytic. By properness we may shrink the saturated neighborhood to retain local freeness everywhere. Since \(S\) commutes with the reflection, the Hamiltonian splits as
\[
               H=\tfrac12\langle u,S_Lu\rangle+\tfrac12 a f .
\]
The first term translates in a smooth compact action with velocity depending on the conserved \(u\). By the chain rule used in NT5 it suffices to prove the linear estimate for the \(f\)-flow alone.

On \(f>0\), \(X_\rho\) is a fixed rational-line generator in the lifted free action. Its period can be taken to be one constant \(P_0>0\) by MO2. Thus \(X_f=2\rho X_\rho\) has period \(P_0/(2\rho)\). We need only bound its differential for
\[
                     |t|\rho\le P_0.                           \tag{SW1}
\]
Indeed \(\|X_f\|\le C\rho,\ \|d\rho\|\le C\) by nonnegativity and bounded second derivatives of \(f\). To see the gradient bound, use the Taylor inequality on a fixed smaller real chart along either sign of the gradient, with step proportional to the gradient norm and small fixed proportionality constant. Subtracting \(j\) whole periods at the tested state, keeping \(j\) fixed when differentiating, adds a derivative term of size at most \(C|j|/\rho\le C'|t|\). The estimate at \(f=0\) follows at each fixed time by density. We henceforth study (SW1) with \(\rho>0\).

## SW2. Local transverse area and a lower period bound

Near any \(L\)-orbit use a tube parametrized, allowing a finite local cover, by \((\alpha,u,y)\), with \(\alpha\) on the \(L\)-torus and \(y=(z,p)\) in a two-dimensional disk. The form is
\[
                         d\alpha\wedge du+dz\wedge dp .
\]
In this formula the first pairing is in dual coordinates. Here are details of the local construction. Translate an analytic transversal to the orbit by the torus. The resulting map is a local diffeomorphism throughout a smaller tube by compactness, finite-to-one there after shrinking. The pullback form differs from \(d\alpha\wedge du\) by a closed form on the transversal, nondegenerate in the two variables at fixed \(u\). The variables \(u\) are independent there by local freeness. Integrate the transverse area density in one variable to obtain \(dz\wedge dp\) on each disk. The remaining closed form has no disk-disk components. Its mixed coefficients for each \(du_i\) are closed one-forms in the disk variables. Integrate them to shift \(\alpha_i\) by a function on the transversal. The remaining form in the \(u\)'s alone is absorbed by a further shift using a local primitive. These constructions are analytic. In this tube \(f=f(u,y)\), the \(u\)'s are constant and the two-dimensional equation is the Hamiltonian equation for this function with \(u\) held fixed.

Two bounds in these coordinates are crucial.

* On compactly contained disks, uniformly in \(u\),
  \[
         \operatorname{area}\{y:f(u,y)<q^2\}\le C q
                      \qquad(0<q<q_0).                          \tag{SW2}
  \]
  Indeed the lifted density in MO4–MO5 is bounded when \(s=d\). Integrating over any \(u\)-box and \(|P_{L^\perp}b|<q\) gives at most \(Cq\) times the volume of the box, since there are only the finitely many translates of those coordinates to count. The finite local parametrization has bounded multiplicity on a compact subdomain by the local diffeomorphism property. Integration in \(\alpha\) and then \(u\) gives (SW2) almost everywhere, and lower semicontinuity for the strict sublevel extends it to each \(u\).
* Every small **regular closed curve** of a positive \(f\)-level lying in the transverse disk has \(X_\rho\)-period at least a fixed \(c_0>0\). Such a curve continues under small changes of \(u\) and of the level, with continuous period, by the transverse implicit function theorem on a compact annulus. We may therefore check the bound at ordinary chamber values. A return in the disk means return up to an \(L\)-translation. In the carrier torus the transverse line maps to a circle modulo \(L\) with one fixed positive period. The stabilizer order on chamber fibers is uniformly bounded by MO4 at \(s=d\). Thus the projected transverse period is bounded below by this circle period divided by the order bound. The same bound holds on the original curve by continuity. The argument only uses actual returns in the chosen disk, so the finite covering ambiguity causes no problem.

At \(f(u_0,y_0)=0\) the \(y\)-Hessian has rank one or zero. A positive definite Hessian would give small closed levels with bounded \(X_f\)-period by ordinary linear rescaling to a limiting ellipse, hence \(X_\rho\)-period tending to zero. In rank zero the first possible Taylor term is a quartic since \(f\ge0\). It is **positive definite**. Indeed put \(y=y_0+\sqrt q\,Y\) in (SW2) and apply Fatou on successively larger disks. The sublevel \(P_4(Y)<1\) of the homogeneous quartic term must have finite area. A zero quartic fails this. A nonnegative quartic vanishing at one unit direction also fails, since the polar area integral has integrand proportional to \(P_4(\theta)^{-1/2}\) and a zero has order at least two.

## SW3. A rank-one estimate stable in analytic families

The argument will also apply to functions \(f=f_\lambda(u,z,p)\) analytic in a finite list of further parameters \(\lambda\) near limiting ones. Nonnegativity on common real charts and the lower period bound in SW2 are needed only at the parameter values in the family being estimated. We allow limiting parameters. A regular closed level at a limit persists nearby, so the lower bound extends to it.

At a zero with rank-one disk Hessian first choose the \(p\)-direction with \(f_{pp}>0\). Solve \(f_p=0\) and complete the square analytically with parameters, obtaining
\[
       f=w^2+V(u,z),\qquad w=w(u,z,p),\qquad w_p\ge c>0.          \tag{SW3}
\]
The extra parameters are suppressed. On a smaller box the following estimates hold uniformly for the real members of the family:
\[
       |V_z|+|V_{zz}|\le C V,\qquad
       |V_u|+|V_{uz}|\le C\sqrt V .                              \tag{SW4}
\]

**Compactness of normalized profiles.** For any analytic germ \(g(a,z)\), where \(a\) includes all its parameters, center the interval at zero. Its coefficient functions \(g_j(a)\) in \(z\) generate an ideal of analytic germs in \(a\) generated by \(g_0,\ldots,g_N\) for some \(N\). Moreover \(g=\sum_{j=0}^N g_j(a)h_j(a,z)\) with analytic \(h_j\). Indeed all Taylor polynomials in \(z\) lie in that extended ideal. In the quotient local ring their common limit belongs to every power of the ideal of \(z\), hence vanishes by Krull intersection. Thus on a fixed smaller disk the profiles divided by \(\max_{j\le N}|g_j(a)|\), when nonzero, have subsequences converging analytically to **nonzero** profiles as \(a\) tends to its central value. The nonzero claim follows from their first \(N+1\) Taylor coefficients. In particular on small fixed nested real intervals each prescribed derivative on the inner one is controlled by the supremum on the outer one, by compactness and the identity theorem. This bound holds locally in the parameters.

Apply this to \(V\). Every nonzero limiting normalized profile is nonnegative. It cannot vanish at the central point in \(z\). Indeed such a zero would have finite even order \(2m\). Write \(V=M^2 V_*\) for the normalization and set \(w=M W\). In the reduced variables \((z,W)\) the Hamiltonian for the normalized period test is \(\sqrt{W^2+V_*}\) with area density \(1/w_p\), evaluated at \(w=MW\). The two factors of \(M\) in Hamiltonian and area have canceled. For the limiting profile the small level \(\sqrt{W^2+V_*}=\delta\) forms a closed regular curve about that zero, of period \(O(\delta^{1/m})\). Explicitly change \(z\) locally so that \(V_*=Z^{2m}\). Its period is bounded by a constant times
\[
      \int_{-\delta^{1/m}}^{\delta^{1/m}}
                \frac{\delta\,dZ}{\sqrt{\delta^2-Z^{2m}}}.
\]
The density remains bounded above and below. This curve persists for sufficiently close members after fixing a sufficiently small \(\delta\), contradicting the lower period bound. If the normalizing factors do not tend to zero, pass to a subsequence with positive limit and choose \(\delta\) small enough for the same chart argument. The case of a nonzero unnormalized profile at the limiting parameters is included.

Thus on a sufficiently small fixed interval the nonzero \(V\)'s are uniformly comparable to their normalization, with derivatives bounded by a constant times the same normalization. Otherwise an offending sequence tending to the central parameters and interval center gives a nonzero limiting profile with a zero there. Identically zero profiles have zero \(z\)-derivatives. Nonnegativity and the uniform second derivative in \(u\) give \(|V_u|\le C\sqrt V\) by the Taylor inequality. The nested-interval estimate for each analytic component of \(V_u\), together with the comparability for \(V\), now gives the last bound in (SW4).

**Variational bound.** Let \(h\ge\rho,\ 0<h\le1\). Use variation sizes measured in
\[
                \big(\delta\alpha,\delta u/h,\delta z,\delta w/h\big)
\]
and time \(s=h t\). The vector field in these variables has uniformly bounded first derivatives along the trajectory. In fact before time rescaling
\[
   \dot u=0,\quad \dot z=2w w_p,\quad
   \dot w=-w_p V_z,\quad
   \dot\alpha=2w\,\partial_u w|_{z,p}+V_u .
\]
Here \(|w|\le h\), \(V\le h^2\). In the scaled \(w\)-equation (SW4) controls \(V_{zz}/h^2\) and \(V_{zu}/h\). In the angle equation it controls \(V_{uz}/h\), and \(V_{uu}\) is bounded by smoothness. All derivatives of the fixed coordinate changes on smaller boxes are bounded. These estimates prove the assertion.

For a bounded scaled interval the estimate is uniform even across several such charts about rank-one zeros. More precisely, on their smaller boxes the scaled norm is uniformly equivalent to
\[
       |\xi|+h^{-1}\big(|du\,\xi|+|\nabla_\xi df|\big).           \tag{SW5}
\]
Use any smooth background connection. In the displayed coordinates the \(dw\)-component of the ordinary derivative of \(df\) is \(2\delta w\). All other components are bounded by \(C(|\delta u|+h|\delta z|)\) by (SW4), and the connection term costs \(O(h|\xi|)\). This proves the equivalence. The base trajectory speed in scaled time is uniformly bounded by \(|df|\le C h\). Thus a bounded number of chart changes suffices on any fixed scaled interval for a trajectory lying in a compactly covered part of this rank-one region. Apply the variational equation in each chart and (SW5) at changes. For \(|t|\rho\le P_0\) take \(h=\max(\rho,1/|t|)\) when \(|t|\ge1,\rho\le1\). Conversion to the ordinary norm at both ends gives \(O(1+|t|)\). Shorter times have the same conclusion by smoothness.

## SW4. A quartic zero requires just one further rescaling

Suppose the bound of SW1 fails along segments in a fixed smaller saturated neighborhood. Necessarily \(\rho_n\to0\) and \(|t_n|\to\infty\). Take the compact set of all subsequential limits of points on these segments. If it consists only of zeros with rank-one disk Hessian, SW3 applies with a finite cover and gives a contradiction. Otherwise a subsequence passes arbitrarily close to a zero \((u_0,y_0)\) with positive definite quartic as in SW2. The entire such segment stays in its orbit tube. Indeed choose a disk centered at \(y_0\) on whose boundary \(f(u_0,\cdot)>0\). For nearby \(u\) a level tending to zero cannot cross this boundary. The segment lifts in the tube in either direction from the chosen close point, using the compact angle torus and uniqueness of the Hamiltonian equations there.

Choose an analytic center \(y=c(u)\) near \(y_0\) where two selected third partial derivatives in \(y\) vanish. This is possible by the implicit function theorem. At the quartic zero the derivatives of the third partials span both directions, since a direction annihilating them all would annihilate the quartic by directional differentiation, contrary to positivity. Fix these two partials once. Denote the resulting invertible two-row matrix of fourth derivatives at the central point by \(D_4\).

For the constant value \(u_n\) of a segment put \(c_n=c(u_n)\) and
\[
 r_n=\max\left(\sqrt{\rho_n},
       \max_{0\le j\le3}\|D_y^j f(u_n,c_n)\|^{1/(4-j)}\right).
\]
These positive numbers tend to zero. Use \(r=r_n\) held fixed and the substitution
\[
 u=u_n+r^2 U,\qquad y=c_n+r Y,\qquad
 F_n(U,Y)=r^{-4} f(u_n+r^2 U,c_n+rY),\qquad s=r^2 t .           \tag{SW6}
\]
The angle is unchanged. The symplectic form is multiplied by \(r^2\), so the normalized equations in time \(s\) are precisely Hamilton's equations for \(F_n\) in the fixed canonical coordinates. Furthermore the period of the normalized square-root flow is unchanged. Its lower bound on regular closed curves in bounded disks persists, since their images are in the original chart.

The normalized segments have \(U=0\), bounded \(Y\), and \(\sqrt{F_n}=\rho_n/r^2\le1\). For the boundedness in \(Y\), Taylor expansion through degree three gives a lower bound
\[
       f(u_n,c_n+y')\ge c |y'|^4-C\sum_{j=0}^3 r^{4-j}|y'|^j
\]
on a fixed small disk by strict positivity of the fourth derivative in each direction. Use \(f=\rho_n^2\le r^4\). The disk can be chosen to contain the preceding trapped segment by starting with a smaller tube.

After extracting a subsequence, \(F_n\) belong to a single analytic family as used in SW3 on every needed bounded box. To check this, expand \(f\) about \((u_n,c_n)\) in \((r^2U,rY)\). The coefficients of terms of weighted degree below four, after division by \(r^4\), are bounded. For the pure \(Y\) terms this is the definition of \(r\). For the terms linear in \(U\) use \(|f_u(u_n,c_n+rY)|\le C r^2\) for bounded \(Y\) by nonnegativity and the fourth-order Taylor upper bound on \(f\). At \(Y=0\) this bounds the constant term of \(f_u\), and first differences to each unit direction with the bounded second \(y\)-derivative of \(f_u\) give \(\|D_y f_u(u_n,c_n)\|\le C r\). Treat the finitely many bounded normalized coefficients as separate parameters converging along the subsequence. The remaining series is jointly analytic in \((u_n,c_n,r,U,Y)\) down to \(r=0\), by ordinary absolute convergence after extracting the common factor \(r^4\). Thus all derivatives needed in SW3 are uniformly bounded as well.

If \(\rho_n/r^2\) stays away from zero, then \(|s|\) is bounded in (SW1) and the normalized differential is bounded. Otherwise pass to \(\rho_n/r^2\to0\). The limiting polynomial \(F_\infty(0,Y)\) is nonnegative with quartic part the original positive definite quartic. At least one term of degree less than four is nonzero by the choice of \(r\). Every zero has disk Hessian of rank one. Indeed rank two is excluded by the same small-ellipse period test in SW2, using persistence of each fixed small regular closed curve. At a rank-zero minimum all third partials vanish. The two selected third partials of the limiting polynomial equal \(D_4Y\) by centering. Hence such a minimum must be \(Y=0\), which would force all coefficients of degree below four to vanish. This is impossible.

It follows that for \(\rho_n/r^2\to0\) all normalized segments eventually lie in a finite union of smaller rank-one boxes of SW3 about their limit points. The proof there, with the finite analytic parameter enlargement just verified, applies on the entire segment since \(|s|\sqrt{F_n}\le P_0\). Thus in both alternatives the normalized differential is bounded by \(C(1+|s|)\). When \(|s|\ge1\), undoing (SW6) costs at most \(C/r^2\), giving \(O(|t|)\). When \(|s|<1\), the normalized differential is the identity plus \(O(|s|)\) in the common coordinates, by the uniformly bounded derivative of the vector field. Only the latter term pays the scaling cost, again giving \(O(1+|t|)\). The tube map and its local inverse at either endpoint have uniformly bounded derivatives on the fixed smaller tube. This contradiction completes the estimate in SW1.

For the last assertion of Theorem SW, at values with trivial stabilizer the smooth MO2 action already gives the linear estimate locally. A stabilizer with fixed space of codimension one consists of identity and the reflection. Over its hyperplane the rank defects of the fixed torus are contained in finitely many proper rational subspaces of that hyperplane by the face refinement in MO3. All other nontrivial stabilizers have fixed space of codimension at least two. Compactness now gives the stated location of any failure. The proof uses the two-dimensional transverse disks and the bounded density at \(s=d\). No corresponding conclusion for higher-complexity transverse disks is inferred.

## NT6. All orders by three short displacements

There is a stronger version of NT. Under (NT1), for the products in (NT8) and every \(k\ge1\),
\[
             \sup_{|p|\le P}\|D^k\Psi\|\le C_{P,k}(1+T)^k .       \tag{NT9}
\]
Use compact coordinate charts or covariant derivatives. In particular the result for arbitrary abelian ambiguity is independent of any global immersion by trigonometric position tests. We prove this using an elliptic estimate for the real flow map. No complex-time extension of the angular action is used.

**Induction to obtain pure vertical estimates.** Induct on the number of blocks as in NT5, assuming the full estimates at every fixed order for fewer blocks. For a bounded normalized time list the full estimates follow by compactness. Otherwise in NT5 write the final block as an analytic action on \(\Psi'\) with angle \(r t_j v_j\) depending on the **initial state**, since \(v_j\) is invariant. All derivatives of \(v_j\) and of the action on the indicated compact smaller sets are bounded. The chain rule gives normalized order-\(a\) estimates \(C_a(1+rT)^a\) at every order.

For the vertical variations in NT4, derivatives of order \(a\ge1\) of \(y_j,q_j\) are \(O(D^{-a}),O(D^{1-a})\) respectively by the same kinetic scaling. The bound for \(q_j\) also holds after the smooth projection to \(p_j\). With \(D\ge \max(1,r)\) the scaled input \((y_j,p_j/r)\) has order-\(a\) vertical derivatives \(O(r^{-a})\), since \(D^{1-a}/r\le r^{-a}\). The fixed two-position inverse has bounded derivatives of every order. Differentiating (NT6), with the scaling constants frozen, gives
\[
             \|\partial_p^k(\pi\Psi)\|\le C_k(1+T)^k             \tag{NT10}
\]
because \(1/r\le T\) in the case \(T\ge1\). Continuity again removes the gradient-rank condition.

**The elliptic system.** It remains to pass from (NT10) at all orders to (NT9) for this number of blocks. Write \(R=1+T\). On a small fixed ball in rescaled source coordinates \(\zeta=R(w-w_*)\), the map \(F(\zeta)=\Psi(w)\) and its first derivatives are uniformly bounded by NT5. By shrinking the ball we work in a single compact target chart, using a slightly larger momentum cap in the estimates. Choose three distinct fixed short times \(s_1,s_2,s_3\) such that every pair of their position projections gives a local diffeomorphism on these momentum disks. This follows by the short exponential inverse. Put \(P_i=\pi G^{s_i}\). The spaces \(V_i=\ker dP_i\) in the **source** are pairwise complementary, and so are the three kernels in the target. Use smooth frames \(v_{ij}\) for \(V_i\) obtained by pulling vertical coordinate fields back under \(G^{s_i}\). All such constructions have uniform bounds in finitely many compact charts.

By commutation, \(P_i\Psi=(\pi\Psi)G^{s_i}\). Applying any \(k\) of the rescaled fields \(v_{ij}(w)\cdot\partial_\zeta\) with the same \(i\) to \(P_i(F)\) gives a uniformly bounded result by (NT10). The order-\(k\) principal terms of these equations on \(F\) are
\[
              dP_i(F)\ D^k F[v_{ij_1},\ldots,v_{ij_k}].           \tag{NT11}
\]
The remaining terms are bounded coefficients times products of derivatives of \(F\) of orders \(a_\ell<k\) with total order at most \(k\). The principal symbol is injective at every nonzero covector \(\xi\). Indeed \(\xi\) can kill at most one source space \(V_i\), and the other two target projections have jointly injective differentials. On unit covectors the symbol is uniformly bounded below by compactness. The coefficient tensors in (NT11) are uniformly Lipschitz on the rescaled ball by the first-order estimate.

**Details of the local estimate.** Fix \(k\ge2\). For a vector function \(g\) compactly supported in a sufficiently small rescaled ball, freeze (NT11) at the center. Plancherel and the symbol inequality give
\[
         \|D^k g\|_2\le C_k\|\mathcal L g\|_2 ,
\]
where \(\mathcal L\) collects (NT11) with coefficients evaluated along \(F\) and derivatives acting on \(g\). In fact the same statement for the frozen coefficients follows by pointwise Fourier comparison. Restoring the coefficients costs at most \(C_k\) times their oscillation times \(\|D^k g\|_2\), absorbed by the choice of ball radius. The radius can depend on \(k\) and the compact cap.

Apply the estimate to \(g=\chi F\), where \(\chi=1\) on a ball of radius \(a\) and is supported in a concentric ball of radius \(b>a\). Use radii between one half and all of the fixed small radius. Cutoff derivatives of order \(j\) cost \(O((b-a)^{-j})\). For \(1<l<k\) the interpolation bound on the outer ball is
\[
    \|D^l F\|_{2(k-1)/(l-1)}
            \le C_k(1+\|D^k F\|_2)^{(l-1)/(k-1)} .              \tag{NT12}
\]
Here one uses the ordinary Gagliardo–Nirenberg inequality on a ball for \(DF\) with its bounded sup norm. For a direct proof, for compactly supported \(U\) the norms \(A_j=\|D^j U\|_{2m/j}\) for \(1\le j\le m\), \(A_0=\|U\|_\infty\), obey \(A_j^2\le C_m A_{j-1}A_{j+1}\) at interior indices by integrating one derivative in the integral of \(|D^j U|^{2m/j}\) by parts and applying Hölder. Interpolation of the logarithms gives \(A_j\le C_m A_0^{1-j/m}A_m^{j/m}\). On a ball extend \(U\) across the boundary in a thin fixed collar by a finite linear combination of radial reflections of depths \(l\delta\) at exterior depth \(\delta\), with coefficients satisfying \(\sum_{l=1}^m c_l(-l)^j=1\) for \(0\le j<m\). The Vandermonde equations give matching derivatives through \(m-1\). Cut off smoothly, and mollify if needed. The extension has bounded sup norm and order-\(m\) derivative norm controlled by the sum of the interior \(L^2\) derivative norms through \(m\). The intermediate norms are absorbed by the compact-support interpolation just proved, since their exponents are strictly below one. Taking \(U=DF\) and \(m=k-1\) yields (NT12) uniformly over the specified radii.

Each lower product in the equation or from a cutoff derivative now costs at most
\[
       C_k(b-a)^{-k}\bigl(1+\|D^k F\|_{L^2(B_b)}\bigr)^\theta ,
           \qquad \theta\le(k-2)/(k-1)<1,
\]
by Hölder and (NT12). Indeed the sum of \(a_\ell-1\) is at most \(k-2\) for at least two positive orders, and a single lower derivative has order at most \(k-1\). Thus for arbitrary \(\epsilon>0\), writing \(U(a)=\|D^k F\|_{L^2(B_a)}\), we have
\[
          U(a)\le\epsilon U(b)+C_{k,\epsilon}(b-a)^{-k(k-1)} .
\]
Iterate on radii increasing geometrically to the outer radius, with successive gaps halved, choosing \(\epsilon<2^{-k(k-1)}\). The terminal term tends to zero since each individual map is smooth on the closed ball. This gives uniform interior \(L^2\) estimates at all orders. The ordinary Sobolev embedding on smaller balls gives uniform derivatives of any prescribed order in \(\zeta\). Undoing the scalar rescaling gives (NT9), completing the induction.

## BP1. A single denominator, with arbitrary finite ambiguity

There is a further criterion of a different kind. Keep the full-rank analytic experiment and let \(D\) denote its finite position isometry group. Write \(\mathcal E\) for the reached finite spectral sums, dense in the \(D\)-invariant smooth functions in each finite smooth norm. Say a position function has *finite angular support* if on one regular phase patch its pullback to the phase tori is a trigonometric polynomial with one fixed finite character list. Allowing the common finite torus covering in MO2 makes no difference to the proof.

**Theorem BP.** Suppose there is a nonzero analytic \(D\)-invariant function \(B\) on \(X\) such that
\[
                      B h\text{ has finite angular support}
                                 \quad(h\in\mathcal E).           \tag{BP1}
\]
Then \(\sup_{|p|\le P}\|dG^t\|\le C_P(1+|t|)\) for every finite speed cap, with arbitrary \(s\le d\) and arbitrary \(W\). For each invariant analytic position test \(h\), the order-\(k\) derivatives of \(h\circ\pi G^t\) are \(O_{k,h,P}((1+|t|)^k)\) at every fixed order. The support bound in (BP1) may depend without restriction on the member of \(\mathcal E\).

This applies if at **each** phase prime of [SY](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/symbols.md) the pole orders of the reached finite spectral sums are bounded, with a bound allowed to depend on the prime. Indeed on the regular configuration chart one common nonzero gradient Gram determinant \(a\) has the property that every reached finite sum becomes a gradient expression after multiplication by some power of \(a\). This follows by iterating the rational coordinate Laplace formula, as in [SE](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/singular-entropy.md). Thus in the Laurent ring of SY only the finitely many primes dividing \(a\) can supply poles. Under the indicated bounds one fixed power \(B=a^m\) removes them for all \(h\), proving (BP1). The Laurent ring on the analytic phase patch uses exactly the character lattice of the generic frequency line. The time identities transfer to the torus by density, after clearing denominators.

Consequently any failure of a uniform linear bound forces a prime with **unbounded** poles. In particular it forces the unbounded case of [VS3 and VS5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-symbols.md), including their rational ruling obstruction. Merely finding a nontrigonometric eigenfunction would not supply this failure. The proof below uses both the finite quotient in position space and the finite ambiguity of the action labels. These are different groups.

## BP2. Replacing long times by a definable family

For a scale \(T\ge1\) and a regular lifted value \(b\), put \(x=T b\). We shall use a bounded angular vector \(a\in E\) obeying
\[
        R a-a=S'(R x-x)\quad\text{if }|Rx-x|\le1,\qquad
          R\in W,\quad S'=S\ \text{or}\ -S.                     \tag{BP2}
\]
Take \(|a|\le C_0\) with the fixed constant specified below. These are semialgebraic constraints, with no unbounded angles. Actual time \(t=\pm T\) is represented by some such \(a\) equal to \(S'x\) modulo the carrier lattice. Indeed let \(K\) be generated by the indicated near elements. Every \(R\in K\) has \(|Rx-x|\le |W|\) by writing it as a word of length at most \(|W|\) and using orthogonality. Thus \(S'x\) is within \(\|S\||W|\) of its average in \(\operatorname{Fix}K\). Subtract a nearest period in this rational subspace. There are only finitely many possible \(K\), so the resulting vector has a common bound \(C_0\).

For every admissible pair \(x,a\) there is a \(W\)-invariant rational function \(\phi\) on \(E\) with
\[
      \nabla\phi(x)=a,\qquad
      |\phi(z)|+|\nabla\phi(z)|\le C\quad (|\operatorname{Im}z|<c) . \tag{BP3}
\]
The constants do not depend on \(T,x,a\), and the function is a semialgebraic choice in its real parameters. Here and below gradients in the complexification use the bilinear extension. To construct it, cluster the finite orbit \(Wx\) by chains of gaps at most one. Within a cluster \(C\) the assigned gradients \(R a\) at \(R x\) have the form \(S' R x+d_C\), with \(d_C\) fixed, by (BP2). This assignment is well defined even at repeated points. The cluster diameter is at most \(|W|\). Let \(y_C\) be its barycenter and put
\[
        q_C(z)=\tfrac12(z-y_C)^\top S'(z-y_C)
                             +(S'y_C+d_C)\cdot(z-y_C).
\]
The linear coefficients are bounded. For \(u\in Wx\) put \(g_u(z)=\big((z-u)^2/(1+(z-u)^2)\big)^2\), using the Euclidean bilinear square. Set
\[
     h_C=\prod_{u\notin C}g_u,\quad
     k_C=1-\prod_{u\in C}g_u,\qquad
     \phi=\frac{\sum_C h_C k_C q_C}{\sum_C h_C}.
\]
Use distinct orbit points in these products. On the real space the denominator is uniformly bounded below. If a point is within \(1/3\) of an orbit point, use its cluster, and otherwise use any cluster. Each \(g_u\) and its derivatives have uniform bounds on a fixed small tube, so the lower bound persists on a smaller tube. There \(k_C=O((1+|\operatorname{Re}z-y_C|)^{-2})\), proving the uniform bound on \(\phi\) and, after shrinking, on its gradient. The weights ensure the prescribed first jets at orbit points and the formula is invariant by permutation of the clusters.

The associated invariant Hamiltonian on phase space is
\[
             Q(w')=T^{-1}\phi(T b(w')) .                         \tag{BP4}
\]
Here \(x,a,T\) and hence \(\phi\) are held fixed, and \(b(w')\) denotes any lift of \(\mu(w')\). This Hamiltonian is analytic and commutes with \(H\), as follows by invariant descent or the rational formula and MO2. Its flow \(\Psi^v\) is complete. On a regular torus \(\Psi=\Psi^1\) translates by \(\nabla\phi(T b(w'))\). For the representative of actual time at a given regular \(w\), the endpoints agree, \(\Psi(w)=G^t w\). Moreover
\[
                    \|dG^t_w-d\Psi_w\|\le C T                     \tag{BP5}
\]
on compact speed ranges away from zero. Indeed the fixed-angle differential is identical, since the angles differ by a period at \(w\). The derivatives of their two varying angles are \(O(T)\) by (BP3), Cauchy, and bounded derivatives of regular \(b\)-branches from [RA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-PA.md). The output angular generators are uniformly bounded there by RA. This comparison is needed only on the dense regular locus.

## BP3. Estimates for the auxiliary angular translations

Consider **all** the Hamiltonians (BP4) constructed with \(|x|\le C_1 T\) and (BP2), independently of the state where we estimate their flows. The constant \(C_1\) is fixed large enough for the original compact speed range. For any fixed analytic position test \(g\) of finite angular support and any \(k\ge0\),
\[
   \|D_w^k(g\circ\pi\Psi)\|\le C_{g,k}
                      \big(T\log(2+T)\big)^k .                  \tag{BP6}
\]

**Complex lift estimate.** On a fixed compact coordinate box every lift of the complexified invariant values at a point within \(\delta\) of a real state has imaginary part \(O(\delta)\). Here is a proof. Complex lifts exist because the polynomial map of the finite group is finite onto the affine variety of relations of its generators. Explicitly each coordinate satisfies its monic orbit polynomial over the invariant ring, so the polynomial ring is integral and finite over that ring. Lying-over and the complex Nullstellensatz give surjectivity to its variety. The real analytic identities of relations continue on the box. Finite orbits over the complex numbers are separated by polynomial interpolation followed by averaging, as over the reals. The monic equations for the individual coordinates give local boundedness of all lifts.

For a monic orbit polynomial \(p(w,z)\) of degree \(l\) in \(z\), the real roots are locally uniformly Lipschitz in ordered form by hyperbolicity, as in RA. At a real \(w_0\) and a bounded \(z\) at distance at least \(K\delta\) from every root there, one has
\[
   |p(w,z)/p(w_0,z)-1|\le C/K
           \quad(|w-w_0|\le\delta,\ w\ {\rm real})
\]
by multiplying the root ratios. On that real ball and the corresponding complex ball the order-\(l\) Taylor approximation in \(w-w_0\) has error at most \(C\delta^{l+1}/(K\delta)^l\) after division by \(p(w_0,z)\). Finite-dimensional norm equivalence for degree-\(l\) polynomials on the unit real and complex balls therefore keeps the ratio within \(1/2\) of one on the complex ball for \(K\) large. Thus every complex root is within \(K\delta\) of some real root. Apply this to the coordinate orbit polynomials.

It follows that on complex balls of radius \(c'/T\) centered at real states, (BP4) is holomorphic and \(O(1/T)\), by choosing \(c'\) small in (BP3). To see holomorphicity directly, off the fixed spaces a lifted value is a local analytic function of the invariant coordinates by first-jet interpolation, and invariance makes the answer independent of the lift. The exceptional images are contained in a proper invariant algebraic zero set. For instance use the product over nonidentity group elements of the bilinear squares \((b-Rb)^2\), which is nonzero on the real free part. Its composition with the moment map is not identically zero on any chart by analytic continuation. Bounded holomorphic functions extend across this analytic zero set, and continuity of the finite quotient gives their prescribed values there. The same reasoning applies to bounded invariant symmetric expressions in the velocities \(\nabla\phi(T b)\).

**A bounded spectrum in the auxiliary time.** For the test \(g\) take a finite character list \(\mathcal M\) valid on a regular patch. Along the \(Q\)-flow its frequencies there are \(m\cdot\nabla\phi(Tb)\), \(m\in\mathcal M\). Enlarge by all \(W\)-translates of \(m\). The product of the corresponding first-order time annihilators has coefficients holomorphic and uniformly bounded on the preceding balls. The annihilation identity at time zero holds globally by real analyticity, first on the regular patch and then on the connected cotangent bundle. Its coefficients are invariant along the \(Q\)-flow, so this is the full time recurrence. The initial jets \(X_Q^j(g\circ\pi)\) through the required fixed order are holomorphic on slightly smaller balls with at most polynomial growth in \(T\), by the preceding bound on \(Q\) and finitely many Cauchy estimates. Solving the bounded companion equation up to auxiliary time one gives a holomorphic extension of \(g\circ\pi\Psi\) on balls of radius \(c_g/T\) bounded by \(C_g T^{m_g}\) for some fixed \(m_g\). This uses no complex trajectory at time one.

On the real balls the bound is \(\|g\|_\infty\). Restrict to any real coordinate line and rescale the smaller disk to unit size. Its Taylor polynomial through degree \(C\log(2+T)+k\) is bounded on the middle half of the real interval by the real bound plus one, by the complex bound and the geometric series. The interior polynomial Bernstein estimate (or the cosine substitution in [AG1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_gd.md)) gives the derivative estimate at the center through order \(k\). Polarization proves (BP6).

## BP4. Definability and removal of the fixed denominator

We record precisely which uses of definability enter. All refer to the restricted analytic structure on finite compact charts. Its polynomial boundedness and one-variable monotonicity imply that an unbounded definable germ at \(+\infty\) grows in absolute value at least as a positive power, by applying polynomial boundedness to its eventual inverse. Thus a definable germ bounded by any fixed power of \(\log(2+T)\) is bounded. These facts also apply to finitely many parameters selected definably as functions of \(T\).

On a dense open set of starts for each fixed choice of parameters, the position observations of \(\Psi\) by any fixed finite list of analytic \(D\)-invariant functions, and every fixed order of their initial derivatives, are definable in this whole family. Here is an explicit verification. Take the joint regular tuple \(U\) of PA containing the regular position coordinates, a clearing factor \(A\) nonzero only at their full-rank points, and the products \(A h_i\) with a finite analytic separating tuple on \(X/D\) as in [PR9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/pole-removal.md). Use MO with these labels. Restrict to starts with full distinct active list, trivial action-label stabilizer, \(A\) nonzero at the start and at the output. On these starts a lift \(b\) and the coefficients \(c_l\) for \(U\) are obtained by the invariant equations and Vandermonde inversion with the entries of \(S b\). The labelled consistency on regular patches and the simultaneous permutation under changes of lift are MO1. At the output the values of \(U\) are
\[
                 \sum_l c_l \exp\!\big(i(\nabla\phi(Tb))_l\big).
\]
The arguments are bounded. The condition on the output \(A\) can be tested from this same formula. It therefore defines a definable open set for each fixed parameter, dense by the analytic flow diffeomorphism and by density of the regular starts. The formula holds there by the regular angular expression and continuity. These values determine a unique position modulo \(D\), since division by \(A\) recovers the separating tuple. This proves definability by projection from compact position charts. Derivatives in the initial variables on this open set are definable by the difference-quotient definition, always keeping the choice of Hamiltonian fixed.

We claim that for **every** fixed analytic \(D\)-invariant function \(h\),
\[
             \|D_w^k(h\circ\pi\Psi)\|\le C_{h,k}T^k
                                \quad(k\ge0).                     \tag{BP7}
\]
The proof uses (BP1). First, parameter sets at bounded \(T\) have uniform real smooth bounds of any fixed order for \(Q\) by BP3, hence for its time-one flow on compact speed disks by the finite-time variational equations. If (BP7) fails, density allows a violating sequence on the definable open sets of the preceding paragraph at \(T\to\infty\). Definable choice gives a definable family of parameters and starts \(w_T\) there with unbounded rescaled derivative as \(T\to\infty\), working in fixed charts. Indeed the finite suprema at fixed \(T\) are definable and one may choose points above half the supremum. Choose representatives \(y_T\) of the output position orbits definably. By compactness and monotonicity they converge to a point \(y_0\) after restricting to a chart.

For an initial coordinate direction \(v\), write \([h]\) for the **formal** Taylor series at \(z=0\) of
\[
             h\big(\pi\Psi(w_T+zv/T)\big).
\]
Its coefficients belong to the field of real definable germs at \(+\infty\). Denote the subring of bounded germs by \(\mathcal O\). By (BP6) and the preceding definability, \([B g]\in\mathcal O[[z]]\) for each \(g\in\mathcal E\), including \(1\). Moreover \([B]\ne0\) for at least an open set of constant directions \(v\). Indeed some jet of fixed bounded degree of \(B\circ\pi\Psi\) is nonzero at every tested start. The vanishing order is the order of \(B\) at the target by submersivity, uniformly bounded by analyticity and compactness. At least one homogeneous derivative is therefore a nonzero polynomial over the germ field, and it is nonzero in an open dense set of constant real directions, by polynomial interpolation or expansion in a real basis of its finitely many coefficients.

**Uniform invariant interpolation.** For each fixed \(n,k\ge0\), the \(k\)-jet of \(h^n\) at \(y_T\) can be matched by a linear combination of a fixed finite list in \(\mathcal E\) with **bounded coefficients** as \(y_T\to y_0\). Here the list can depend on \(n,k,y_0\). The uniformity across changes of isotropy is important. In invariant normal coordinates at \(y_0\) choose homogeneous polynomial generators \(q_1,\ldots,q_l\) of the finite stabilizer invariants, of maximum degree \(m\). Invariant analytic germs are convergent power series in these generators by the homogeneous reduction in PR9. In particular a remainder vanishing through degree \(mk\) in the normal variables has a representative in generator variables vanishing through ordinary degree \(k\), since the reduction preserves weighted degrees.

For every monomial \(q^\beta\), \(|\beta|\le k\), match its jet through degree \(mk\) at \(y_0\) by one element of \(\mathcal E\). Use an invariant local cutoff, translate to the finite orbit, and use density and finite-dimensionality of the jet space. By the preceding reduction the chosen functions have analytic representatives in independent variables \(q\) whose \(k\)-jets at zero are the ordinary monomials. These are representatives on an ambient neighborhood, even when the \(q_i\) satisfy relations. Their entire jet matrix in that ambient space remains invertible with bounded inverse on a smaller neighborhood. Match the ambient \(k\)-jet of an analytic representative of \(h^n\) at \(q(y_T)\) and compose back. This proves the assertion at \(y_T\), and by invariance also at the actual target. No closure of \(\mathcal E\) under multiplication is assumed.

Consequently
\[
                  [B]\,[h]^n\in\mathcal O[[z]]
                                  \qquad(n=0,1,2,\ldots).         \tag{BP8}
\]
Indeed for each coefficient of order \(k\) use the matched jets just constructed. The coefficients of the linear combination are frozen under initial differentiation. Now let \(A\ne0\) and \(U\) be series over the definable germ field with \(A U^n\in\mathcal O[[z]]\) for all \(n\ge0\). If \(a\) is the first nonzero coefficient of \(A\) and \(u_0\) the constant term of \(U\), then \(a u_0^n\) is bounded for every \(n\). A nonzero definable germ is bounded below in absolute value by an inverse power, while an unbounded one grows at least as a positive power. Thus \(u_0\) is bounded. Replace \(U\) by \((U-u_0)/z\). The same property holds by the binomial theorem, so induction makes every coefficient bounded. Apply this observation to (BP8) in each direction with \([B]\ne0\). A finite selection of those directions determines the entire symmetric derivative of the offending order by polarization. This contradicts the violating family, proving (BP7).

## BP5. Lifting the estimates from finite-orbit positions

Choose a finite analytic invariant tuple \(h\) separating \(X/D\) and generating the local analytic invariant germs as in PR9. On source balls rescaled by \(T\), (BP7) bounds its pullbacks by \(\pi\Psi\) in every fixed smooth norm. On a uniformly smaller ball the position itself lies in one of the local quotient charts upstairs. Here are details to handle changes of sheets. Around each point choose a normal chart for its finite stabilizer where the local invariant generators are analytic in \(h\). Use a smaller chart, with its translates by elements outside the stabilizer disjoint from its closure. Compactness and separation ensure that, for starts with output in a still smaller chart, small changes of \(h\) confine the output to the union of these translates. A connected source ball stays in the original chart by continuity. Use a finite cover of the output space and the uniform first derivative bound in scaled variables.

In such a chart each normal coordinate \(q\) is a continuous root of its monic orbit polynomial
\[
                 \prod_{\gamma\in D_{y_0}}
                        \big(Y-q(\gamma y)\big) .
\]
The coefficients are analytic functions of \(h\) there. Their pullbacks on the scaled real ball have uniform smooth bounds of every fixed order, and the polynomial is hyperbolic. The local quantitative Lipschitz estimate for hyperbolic roots used in [PA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/phase-growth.md) now bounds the coordinate derivatives at the center uniformly. One can apply it on real lines and select a constant ordering index on a subsequence in taking each difference quotient. Undoing the scaling yields
\[
                        \|d(\pi\Psi)\|\le C T .
\]
This holds at all starts for the same auxiliary maps. They commute with \(G\), so the two positions \(\pi\Psi(w)\) and \(\pi\Psi(G^\sigma w)\) at a fixed sufficiently small \(\sigma>0\) recover the full output state with the same bound by the short exponential inverse. Estimate (BP5) gives the desired bound for \(G^t\) on compact speed annuli by continuity. The bounded-speed disk follows by kinetic scaling, or by noting that the regular angular generators and \(d b\) in (BP5) stay bounded down to speed zero by their homogeneities (degree one in momentum for \(b\), degree zero for its vertical derivative). At the zero section itself \(G^t\) has exactly the elementary linear shear from the kinetic Hamiltonian. This proves BP.

For the assertion about the true invariant tests to order \(k\), in BP2 replace the exponent \(2\) outside the fraction defining \(g_u\) by \(k+2\). The same argument proves (BP3), with constants allowed to depend on \(k\). At each orbit point the new \(\phi\) agrees with the local quadratic \(q_C\) through order \(k+1\), since all interfering weights vanish to higher order. Consequently at \(x=T b\), the jet through order \(k\) of the angular prescription \(\nabla\phi(T b')\) agrees with that of \(T S'b'\) modulo the one fixed period for the actual-time representative. On each regular chart the two phase translations have identical jets to this order as maps of the starting state. Applying (BP7) with this interpolation yields the asserted invariant-test estimate by continuity on the full momentum disk. For a **free** \(D\)-action it also proves the true \(O((1+|t|)^k)\) bounds for all state derivatives, by regular position coordinates and the short two-position inverse. With branching, the hyperbolic-root argument above only yields first derivatives upstairs.

## BP6. A local linear pole-cost obstruction

Even (BP1) can be relaxed. Fix a nonzero analytic invariant clearing test \(A\) of finite angular support, for instance the gradient Gram determinant used in BP1. Define \(m_y(k)\) to be the least \(m\ge0\) such that the analytic invariant functions \(g\) for which \(A^m g\) has finite angular support span the invariant \(k\)-jets at \(y\). One may impose \(g\in\mathcal E\) as well, giving a possibly larger cost. Both costs are finite for the indicated Gram determinant by the separate denominator formulas and invariant jet density. They are nondecreasing in \(k\). For either choice the conclusion of BP holds if
\[
                   \liminf_{k\to\infty} m_y(k)/k=0
                                 \qquad\text{at each }y.         \tag{BP9}
\]
Thus failure would require an actual real position with a **linear lower bound at all large jet orders**, even allowing analytic invariant tests outside the reached span. In particular the failure cannot be explained solely by isolated large poles in superfluous reached tests.

To prove this, repeat BP4 at the limiting target \(y_0\). Let \(d_0\) be the maximum generator degree there. Use a sequence \(k\to\infty\) for which \(m=m_{y_0}(d_0 k)=o(k)\), possible by monotonicity and (BP9). At each such \(k\) the ambient invariant interpolation in BP4 uses only matching of jets at \(y_0\) through degree \(d_0 k\), so choose all interpolating functions with this common cost \(m\). The conclusion is that
\[
                         [A]^m[h]^n
\]
has bounded coefficients through degree \(k\) for every fixed integer \(n\ge0\). This is a statement about boundedness as \(T\to\infty\) separately for each \(k,n\). When several \(n\)'s are used at that \(k\) no common numerical bound is needed.

As before, take a direction with \([A]\ne0\), of order \(l\) and first coefficient \(a\). If \(u_j\) is the first unbounded coefficient of \([h]\), its index satisfies \(j\ge1\). Subtract the polynomial of lower terms \(P\). The binomial formula shows the same coefficient bounds through degree \(k\) for \([A]^m([h]-P)^n\). Choose \(n=\lfloor k/(2j)\rfloor\). Its coefficient of order \(lm+jn\le k\) is \(a^m u_j^n\). Since \(|a|\ge T^{-C}\) and \(|u_j|\ge T^\delta\) eventually for some fixed \(C,\delta>0\), this is unbounded for any sufficiently large selected \(k\). This contradiction replaces (BP8) and proves the claim.
