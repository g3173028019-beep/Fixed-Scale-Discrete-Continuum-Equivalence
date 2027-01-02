# Quadraticity in the regular actions by straight characteristics

Finite-dimensional closure of quadratic functions under gradient products alone does not suffice. We use in addition the characteristic polynomials of the angular velocities of higher-degree integrals. The pole test below extends the idempotent-flow test communicated by the author of [the transnormal argument](action-normal.md). It does not require an idempotent decomposition, nondegenerate twist or a generic full-dimensional projected orbit torus.

## AA1. Statement

Use the regular phase charts of [SF §4](sharp-flow.md) and [SH](phase-shear.md) on the slit cotangent bundle of the finite analytic cover. Fix a connected regular piece with independent angular action generators \(U_1,\ldots,U_s\), momenta \(I_j=\vartheta(U_j)\) and angular velocity \(\omega\), allowing a finite covering of the torus. The convention is
\[
 dI_j=\iota_{U_j}(-d\vartheta),\qquad
 X_H=\sum_j\omega_j U_j,\qquad H=|p|^2/2.
\]
In particular \(dI\) is onto on regular charts and \(H\) is locally a function of the actions with \(\omega=\partial_I H\). Use the distinct generic frequencies of the original cleared tuple, not repetitions in an auxiliary list. Write \(m_1,\ldots,m_k\in\mathbb R^s\) for the fixed columns expressing those frequencies as \(m_i\cdot\omega\). They span. In action coordinates use the constant positive matrix
\[
               G=\sum_i m_i m_i^{\mathsf T}
\]
in gradient contractions. A constant linear change of action coordinates makes \(G=I_s\); the angular coordinates and frequency rows are transformed too. We use these Euclidean coordinates for Hessians.

**Theorem AA.** On each such piece
\[
             H=\tfrac12 I^\mathsf T S I,\qquad
             \omega=S I,\qquad S=S^\mathsf T\ \text{constant}.     \tag{AA1}
\]
There are only finitely many matrices for the geodesic energy in the fixed coordinate conventions of SF–SH. Consequently the nonzero absolute eigenvalues of the twist are uniformly bounded below. The two-endpoint linear shear coefficient in (SH12) is uniformly bounded. In angular directions belonging to \(\operatorname{ran}S\) the pointwise angular derivatives are uniformly bounded, even if \(\ker S\ne0\).

## AA2. Abstract action-algebra lemma

Let \(O\) be a connected open subset of Euclidean action space. Suppose there are finite-dimensional vector spaces \(\mathcal B_j\) of smooth functions on \(O\), indexed by positive integers, with the following properties.

1. \(H\in\mathcal B_2\) is locally Nash, meaning real analytic and algebraic in action coordinates.
2. For \(K\in\mathcal B_2,\ F\in\mathcal B_j\), one has \(\nabla K\cdot\nabla F\in\mathcal B_j\).
3. For \(F\in\mathcal B_j,\ j\ge2\), the coefficients of
   \[
                \prod_{i=1}^k (z-m_i\cdot\nabla F)              \tag{AA2}
   \]
   belong to finite-dimensional spaces \(\mathcal B_l\), with \(l\) allowed to depend on the coefficient and \(j\). The list of rows is fixed, spans and has sum zero. For \(H\) require the numbers \(m_i\cdot\nabla H\) to be pairwise distinct on a dense set.

Then \(\operatorname{Hess}H\) is constant. No homogeneity assumption is needed for this conclusion.

**Straight characteristics.** In \(\mathcal B_2\) solve the finite-dimensional polynomial differential equation
\[
             \partial_t H_t=-\tfrac12|\nabla H_t|^2,\qquad H_0=H.
\]
Along its gradient characteristics the gradient stays constant by the chain rule. For \(x\in O\) and small \(t\) this gives
\[
  L_t x=x+t\nabla H(x),\qquad
  \nabla H_t(L_t x)=\nabla H(x),\qquad
  H_t(L_t x)=H(x)+\tfrac t2|\nabla H(x)|^2 .                    \tag{AA3}
\]
These are local identities of germs in \(t\), and \(L_t\) need not preserve the whole of \(O\). In a fixed basis of \(\mathcal B_2\) the coefficients of \(H_t\) are algebraic functions of \(t\). Indeed finitely many evaluations determine a function in this finite-dimensional space. At each of those points the last formula uses the inverse of \(x\mapsto x+t\nabla H(x)\) near \(t=0\), a Nash inverse by the implicit function theorem for Nash maps. Equivalently the coordinates of this map are algebraic over \(\mathbb R(x,t)\) and the nonsingular Jacobian gives algebraic independence of the new coordinates together with \(t\), so each inverse germ is algebraic. One may choose the evaluation points generically within small neighborhoods preserving the evaluation determinant to avoid exceptional specializations.

Consequently there is one finite set \(E\subset\mathbb C\) of possible singular values, independent of \(x\), outside which the germ of the coefficient vector can be continued along every path. Take the zeros of leading coefficients and discriminants of the finitely many minimal polynomials. The starting point zero might itself be in that set, in which case start the continuation a little away from it within the original germ.

**Finite-dimensional transport.** On each \(\mathcal B_j\) the operator \(D_t=\nabla H_t\cdot\nabla\) is a matrix with coefficients linear in those of \(H_t\). Solve
\[
                   T_j'(t)=T_j(t)D_t,\qquad T_j(0)=1 .
\]
The solution and its inverse continue along the same paths outside \(E\), by linear ODE theory. Near zero,
\[
                  (T_j(t)F)(x)=F(L_t x).
\]
This follows by differentiation in (AA3) for every member of a basis simultaneously. It holds as a smooth identity in \(x\) near any one \(x\) with sufficiently small \(t\), even if \(F\) was only assumed smooth. In particular, with \(S(x)=\operatorname{Hess}H(x)\),
\[
          \nabla F(L_t x)
              =(1+t S(x))^{-1}\nabla(T_j(t)F)(x).               \tag{AA4}
\]

**Pole removal.** For \(j\ge2\), every scalar projection of the right hand side of (AA4) along an \(m_i\) satisfies the monic equation (AA2) for \(F\), whose coefficient functions at \(L_t x\) are given by the corresponding \(T_l(t)\) applied to the coefficients in \(\mathcal B_l\). This identity of germs continues along paths avoiding \(E\) and the finitely many poles of the displayed matrix inverse. At a point \(t_*\notin E\) where \(1+t_* S(x)\) becomes singular, continue along any such path into a punctured disk and fix a branch there. The linear equations extend regularly across the center in that disk, preserving invertibility of \(T_j\). All coefficients of the monic equation are bounded there. Hence all \(m_i\)-projections of (AA4) remain bounded, and so does the vector since the rows span.

If \(S(x)\) has eigenvalue \(\mu\ne0\) with \(t_*=-1/\mu\notin E\), a unit eigenvector \(v\) must therefore satisfy
\[
                    v\cdot\nabla(T_j(t_*) F)(x)=0
                   \qquad(F\in\mathcal B_j,\ j\ge2).
\]
By invertibility this annihilates every \(\nabla F(x)\) in those spaces. It suffices to apply this to the coefficients of (AA2) for \(H\) of degrees at least two. If the sum of the \(m_i\) is not zero, include degree one in this argument by requiring that degree-one functions have their own monic equation with constant coefficients. In our application \(\sum m_i=0\) by conjugation, so the first coefficient is identically zero.

Where the roots for \(H\) are distinct, differentiating their defining equation along \(v\) now gives
\[
                  m_i\cdot S(x)v=0\qquad\text{for all }i.
\]
This contradicts \(\mu\ne0\). This step does not need the gradients of the integrals to span the entire action space. Their span already contains the image of \(S(x)\) at simple-root points.

Thus all eigenvalues of \(S\) on a dense set belong to the single finite list consisting of zero and \(-1/t\) for \(t\in E\setminus\{0\}\). By continuity on a connected domain the eigenvalue multiset is constant everywhere. In particular the Euclidean Laplacian \(\Delta H=\operatorname{tr}S\) and \(\|S\|_{\rm HS}^2\) are constant. Each entry of \(S\) is harmonic since \(\Delta S_{ij}=\partial_i\partial_j\Delta H\), hence
\[
                 0=\Delta\|S\|_{\rm HS}^2
                        =2\sum_{i,j}|\nabla S_{ij}|^2 .
\]
This proves the lemma. The pole argument only uses the monic equations of \(H\) and of its own coefficient functions. If all these requirements hold and every \(K\in\mathcal B_2\) is locally Nash, one can also apply the lemma to \(H+\epsilon K\) at generic small \(\epsilon\) whose roots are distinct at a chosen point. Analyticity gives dense simple roots on the connected domain. Subtraction proves quadraticity up to affine terms for \(K\) as well.

## AA3. The finite homogeneous spaces from the geodesic experiment

Here are details supplying the lemma's hypotheses. Use the fixed real tuple \(U\) of [SF](sharp-flow.md), including a regular gradient coordinate tuple \(u\), its clearing determinant power and the cleared separating functions. Include the constant as well. Denote its maximal number of active distinct frequencies by \(k\). The regular cone pieces under consideration have this maximal count and a nonzero determinant somewhere on the orbit. They form a dense open set in the slit bundle, by the analytic Hankel and determinant arguments in SF. At a regular chart the angular velocity list and amplitudes satisfy
\[
     U\big(\pi \Phi^\theta(w)\big)=
                 \sum_{i=1}^k C_i(w)e^{\mathrm i m_i\cdot\theta}.
                                                               \tag{AA5}
\]
Here \(\Phi^\theta\) is the local lifted torus action. Indeed at generic states this follows from the dense geodesic translation and the finite covering convention, then extends to the local chart by continuity. The \(m_i\) span by choosing the effective angular space, and their sum is zero since real signals have opposite pairs (and possibly zero). One may choose the fixed integral basis by the integer relations among the original active frequencies on each connected piece. A supplementary finite lift multiplies the character rows by a fixed factor. The local generator and action identities needed here are [SF §4.1](sharp-flow.md) and [SH, (SH9)](phase-shear.md) on the speed cone.

Let \(\mathcal C_j\) be the real space of smooth functions on the cotangent bundle polynomial homogeneous of degree \(j\) in the momenta, invariant under the geodesic flow, whose Hamiltonian fields are tangent to the regular angular tori on all regular charts. This is a linear condition. We can use it in place of abstract Poisson centrality. Tangency is equivalent to local dependence on the actions since the \(U_i\) are independent and \(dI_i=\iota_{U_i}(-d\vartheta)\). Write \(D_I K\) as a column of partial derivatives in these action coordinates. Then \(X_K=\sum_i(D_I K)_i U_i\). The actions are constant under all \(U_i\), by equivariance of the canonical form and commutativity of the torus. Thus, for \(K,L\) in these spaces,
\[
       H+aK+bL\quad\text{moves angles locally at velocity}\quad
          \omega+aD_I K+bD_I L .
                                                               \tag{AA6}
\]
Only local flow in time is needed, and the letters \(a,b\) are real scalar parameters.

Each \(\mathcal C_j\) is finite dimensional, by a short jet argument. If the coefficient tensors of a geodesic first integral through spatial order \(j\) vanish at one point \(x_0\), take any \(x\) close enough to be joined to \(x_0\) by a short geodesic at time one. At the corresponding starting covector over \(x\), the integral vanishes through momentum derivative order \(j\), by pulling it back from time one. Every derivative there of total order at most \(j\) vanishes by the coefficient assumption. A polynomial of degree \(j\) vanishing to this order on the fiber is zero on that fiber. This gives vanishing on a neighborhood, then throughout the connected manifold by the same argument at boundary points. Equivalently one can use geodesic connectivity directly.

**Pencil of recurrence polynomials.** Fix \(K\in\mathcal C_j,\ L\in\mathcal C_l\). The coefficients in \(z,a,b\) of
\[
    \prod_{i=1}^k
        \Big[z-m_i\cdot(\omega+aD_I K+bD_I L)\Big]               \tag{AA7}
\]
are **global** homogeneous polynomial first integrals with tangent Hamiltonian fields. More precisely the coefficient of \(z^{k-n}a^u b^v\), \(u+v\le n\), belongs to \(\mathcal C_{n+(j-2)u+(l-2)v}\) when the degree is positive. The labels in the product may be given in different torus conventions on different charts. This coefficient assertion includes their compatibility.

At a basepoint \(x\) over which the regular cone has a witness, choose a real scalar combination of the observed tuple detecting all \(k\) roots there. Its successive initial time derivatives for (AA6), divided by \(\mathrm i^n\) at order \(n\), are polynomials in the cotangent variables \(p\) and the parameters \(a,b\). This follows directly by differentiating the Hamiltonian equations in time. On a nonempty open set over \(x\) and near \(a=b=0\) their Hankel matrix has rank \(k\) by (AA5)–(AA6), with nonzero leading minor. Thus all larger minors vanish identically as polynomials. Over the rational function field in \((p,a,b)\) form the shift on this \(k\)-dimensional column span. Its characteristic coefficients are polynomials: in the first \(k\) rows the column module is a submodule of a finite free polynomial module, hence finitely generated. The shift preserves it. Cayley–Hamilton on any finite generating list implies integrality of the eigenvalues, and the rational characteristic coefficients are integral and therefore polynomial. This is the argument of [BR2](beyond-roots.md) with the two extra parameters.

The shift characteristic polynomial agrees with (AA7) whenever the scalar detects the full list at \(a=b=0\), by geometric-sequence independence for small \(a,b\). The exceptions within any regular chart in this fiber have empty interior, by the single nonzero leading-minor polynomial at \(a=b=0\). Hence the identity holds throughout the regular fiber by continuity. Scaling \(p\) by \(t>0\), and \(a,b\) by \(t^{2-j},t^{2-l}\), scales the time derivative of order \(n\) by \(t^n\) from Hamilton's equations. This proves the homogeneity claimed. Coefficients are real because they are so on the regular open set.

For completeness, the open set of basepoints with a regular witness is dense since the regular phase set is dense. Over this open set the coefficients just found depend smoothly on the base: recover them by evaluating on finitely many nearby regular covectors determining homogeneous polynomials of the prescribed degrees. Such covectors exist within any nonempty open box by polynomial uniqueness. The identities are invariant under the original geodesic flow on the regular set by action dependence, and the symmetric expressions do not depend on a relabeling of the frequencies. Intrinsically they were obtained as the shift characteristic polynomial with all terms detected. One can equivalently use the same integral angular basis along each orbit as in SF.

The smooth extension at other basepoints uses [FK](beyond-roots.md). At any such basepoint choose a covector and a fixed time taking it to a point over the regular base open set. This is possible by geodesic connectivity. Pull back the smooth coefficients by that flow on a product neighborhood of this covector. Over the dense regular base set the pulled-back functions agree with the known homogeneous polynomials on the covector box, first on regular phase points and then everywhere by continuity. Indeed in each regular base fiber the full-count determinant is nonzero generically, and the clearing determinant is nonzero somewhere along a generic geodesic from that point by analyticity and its nonzero values on an open base set. Interpolate at a fixed determining list inside the box. This gives a smooth family of homogeneous polynomials over the entire neighborhood. Uniqueness on overlaps and global first-integral invariance follow by density. The fields are tangent on each regular chart by the displayed local action dependence. This proves the claim about (AA7).

**Closure.** For fixed \(n\) take \(u=n,\ v=0\) in (AA7). This gives the coefficients of (AA2) for \(F=K\), of degrees \(n(j-1)\). For \(n=2,\ u=v=1\) the coefficient is
\[
                         -(D_I K)^\mathsf T G\,D_I L ,
\]
because the character list has sum zero. This belongs to \(\mathcal C_{j+l-2}\), in particular to \(\mathcal C_l\) if \(j=2\). Restricting to a local action box and taking the images of these finite-dimensional spaces gives precisely the spaces in AA2 after the stated constant linear change to Euclidean coordinates. The flow of a higher-degree integral need not be geodesic or preserve a positive cometric for this argument.

## AA4. Algebraicity in action coordinates

Work at an initial state over the regular base patch where the specified \(u\) give local coordinates, and restrict the regular cone chart if necessary. Such states are dense. In these coordinates the base cometric, and the finite tuple \(U\), are analytic algebraic germs by [V §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_valence.md) and the local coordinate description of the finite spectral span. In particular the geodesic Hamiltonian is Nash in \((u,p)\). Its time derivatives of each order on \(U\) are Nash. On the simple full-count locus recurrence and Vandermonde inversion therefore give Nash frequencies and amplitudes. It is enough to choose a detecting scalar on the small patch.

The pair consisting of \(u\) and its first geodesic derivative is the chart \((u,A^u p)\), with \(A^u\) the invertible cometric matrix. Differentiating (AA5) and its first time derivative at angle zero gives the action generators in this chart as finite sums of the amplitudes and their products with frequencies, with fixed angular coefficients. Thus these generators and the actions \(I_j=\vartheta(U_j)\) are Nash. By submersivity choose a Nash local section of the action map, by filling out its coordinates to a diffeomorphism using ordinary coordinate projections. On this section the local energy \(H(I)\) is Nash. None of these steps requires frequencies to extend as individually analytic branches at collisions.

Apply AA2. The local Hessian of \(H\) is constant and the possible affine terms vanish by \(I\cdot\partial_I H=2H\) from (SH9). This holds on a dense open subset of the regular piece with fixed global character convention. The unique matrix in \(d\omega=S\,dI\) is smooth everywhere there since \(dI\) is onto. Its derivative vanishes on the dense open subset, hence everywhere. Connectedness gives one matrix on the piece. This proves (AA1), including any regular starts whose initial base coordinates were singular. Finiteness of pieces is the definable regular decomposition in [SF](sharp-flow.md).

In particular (SH8) gives a uniform bound for \(S^\dagger d\omega\), where \(S^\dagger\) is the Moore–Penrose inverse, taken separately for the finitely many matrices. The angular generators \(U_j\), as columns of a matrix \(\mathsf U\), give the Hamiltonian fields of \(\omega\) as \(\mathsf U S\) by symmetry. These fields are uniformly bounded by (SH8). Therefore \(\mathsf U\) restricted to \(\operatorname{ran}S\) is uniformly bounded by \((\mathsf U S)S^\dagger\), including at both ends of any regular torus trajectory. This proves the asserted shear bound.

## AA5. The nullspace does not obstruct fixed-horizon entropy

**Theorem AE.** Under the hypotheses of [SE](singular-entropy.md), on the whole unit bundle, the cover and the original manifold have
\[
                N(T,\epsilon)\asymp_\epsilon (1+T)^{r_*}
\]
at every sufficiently small fixed positive accuracy. No rank, twist or codimension assumption on singular strata is needed beyond SE's full gradient rank somewhere.

**A single direction is enough.** Work on one regular piece with its fixed phase torus and \(\omega=S I\). Fix a single vector \(b\in\operatorname{ran}S\) whose real line is dense modulo the period lattice. Such a vector exists because the piece contains a generic state \(w_*\) where the actual velocity has a dense phase line; just take \(b=\omega(w_*)\). One could instead avoid the countably many proper character kernels. This direction is fixed while the starting states vary. The angular maps
\[
                    H_w:\mathbb T^s\longrightarrow SX
\]
for generic starts in (SF3), with the fixed covering convention, have uniformly bounded derivative in direction \(b\). Indeed along the dense actual trajectory their derivative in that direction is \(\mathsf U(G^t w)b\) by uniqueness of the local action. It is uniformly bounded by AA4. Continuity in the angular variable for each individual analytic map extends the estimate everywhere on its torus.

**Recovering all angular directions.** The cleared separating tuple \((A,Ah)\) is evaluated on the actual projected torus maps by Laurent polynomials \(B_w(\theta),P_w(\theta)\) on **one fixed finite character list**, by (AA5) and density of the actual line. They satisfy
\[
                    P_w=B_w\,(h\circ\pi H_w).
\]
The denominator is not identically zero for a regular start. Normalize its Fourier coefficient norm to one. The numerator coefficients are uniformly bounded by Parseval and boundedness of \(h\). Given a sequence of starts \(w_n\), pass to a subsequence on which both normalized lists converge to \(B,P\), with \(B\ne0\).

If \(\theta_n,\theta'_n\) approach the same \(\theta\), then for arbitrarily small real \(t\) one has \(B(\theta+tb)\ne0\). Indeed a nonzero trigonometric polynomial cannot vanish identically on a translate of the fixed dense line, and its one-variable restriction is analytic. For each such \(t\), the values of \(h\circ\pi H_{w_n}\) at \(\theta_n+tb,\theta'_n+tb\) converge to the same quotient \(P/B\) there. Returning both arguments along direction \(b\) costs at most \(C|t|\) by the uniform derivative bound and the smoothness of \(h\). Letting \(t\to0\) proves equicontinuity of the position readings on the full torus. This reasoning uses **one bounded direction with dense line**, without controlling the angular derivatives on \(\ker S\) or any rate of recurrence of the line.

For a fixed small positive \(\tau\), the same estimates apply at the phases translated by \(\tau\omega(w)\). Hence both position readings at times \(0,\tau\) are uniformly equicontinuous. Their joint map from the unit tangent bundle has fibers of size at most \(|D|^2\): \(h\) distinguishes the position orbits and the short two-position map is injective before quotienting. This suffices to lift equicontinuity. If arbitrarily short angular segments had images of diameter bounded below on the covering bundle, a subsequence of those compact connected images would converge in Hausdorff distance to a nontrivial connected compact set. Uniform equicontinuity puts it in one fiber of this two-reading map, impossible for a finite fiber. Thus the actual maps \(H_w\) are uniformly equicontinuous.

Arzelà–Ascoli supplies a fixed finite net of these maps at any chosen tolerance. The velocity image has covering count \(O_\epsilon((1+T)^{r_*})\) at mesh \(c_\epsilon/(1+T)\) by [SE §2](singular-entropy.md), since velocities are fixed linear extractions of the ordered roots. Combining velocity boxes and the map net gives the claimed upper bound on generic starts by (SF3). Taking closures over the finite regular pieces covers every start at that same horizon. Projection gives the original upper bound; the signal lower bound in SE applies on both bundles. This proves AE.

### Quantitative angular modulus

There is a common positive Hölder exponent for the actual torus maps, including when the kernel is irrational relative to the period lattice. Let \(N\) be the number of possible denominator characters on one piece, combining identical ones. Their evaluations on the fixed \(b\) are distinct. For a normalized denominator, any initial phase and small \(0<\tau<\tau_0\), some \(0\le t\le\tau\) satisfies
\[
                      |B_w(\theta+tb)|\ge c\tau^{N-1}.
\]
For \(N=1\) this is immediate. Otherwise use \(N\) equally spaced samples on that interval. The inverse Vandermonde matrix has norm \(O(\tau^{1-N})\) by the Lagrange formula, since each pair of sampled frequency nodes differs by at least a fixed multiple of \(\tau\). All constants use just \(b\) and the fixed character support.

Write \(f_w=h\circ\pi H_w\). The normalized numerator and denominator polynomials have uniformly bounded angular derivatives. Between phases at distance \(\delta\) this gives
\[
 |f_w(\theta)-f_w(\theta')|
       \le C\left(\tau+\delta\,\tau^{1-N}\right)
       \le C'\delta^{1/N},\qquad \tau=\delta^{1/N},
\]
for small \(\delta\). Indeed at the translated phases subtract the product identities \(P_w=B_w f_w\), using boundedness of \(f_w\) and only the one lower denominator bound.

On the compact cover the distance of two points modulo \(D\) is bounded by a fixed power of their \(h\)-difference times a constant by the compact subanalytic Łojasiewicz inequality, since \(h\) is analytic and separates the finite orbits. Equivalently use a finite analytic embedding of the cover and the minimum of the finitely many translated chord distances; a sufficiently rich finite Laplace family embeds by smooth approximation of embedding coordinates. Thus each short angular segment projects in position into the union of \(|D|\) balls of radius \(C\delta^\eta\) for some \(\eta>0\), centered at the orbit of the initial position of that segment. Connectedness bounds its diameter by \(2|D|C\delta^\eta\). Apply the same argument to the translated segment at the fixed short time and use the smooth inverse of the two-position embedding on its compact image. This gives a common Hölder bound on the covering bundle, taking the smallest exponent over the finite pieces.
