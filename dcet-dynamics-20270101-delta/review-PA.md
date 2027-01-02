# The full radial action belongs to the polynomial center

The local result in [PA–PB](phase-growth.md) controls derivatives in the image of the quadratic twist. The following argument recovers the **whole** Euclidean action norm, including directions orthogonal to that image. It uses the poles of a single scalar rational function and the angular-velocity integrality of PA. There is no assumption that a real kernel is rational for the period lattice.

## RA1. Review of PA and PB

I use the analytic cover and regular phase identities stated in §§1–3 of [PA](phase-growth.md), also derived locally in [SF §4.1](sharp-flow.md) and [AA §3](action-algebra.md). I find no gap in PA or PB given these inputs.

* The shift-module argument can take place in the complexification of the real analytic germ ring. Indeed odd time derivatives after multiplication by powers of \(i^{-1}\) need this convention. The leading minor can vanish **at** the tested point but remains nonzero as a germ by connected analytic continuation. Vanishing of all larger minors shows that the first \(k\) coordinates detect any combination of translates in the fraction field. The determinant trick on a generating list of the embedded module proves integrality of the roots of the minimal recurrence. Normality of the local ring then gives holomorphic coefficients; real values on the original patch and analytic continuation give real coefficients on the real bundle. The discriminant of a particular pencil need not be nonzero for every chosen direction. Interpolation uses generic choices incorporating \(H\) and recovers the coefficients also at nongeneric combinations.
* The center and the spaces of angularly tangent polynomial integrals can be interchanged in this proof. On the regular patch the Hamiltonian field of such a function is a combination of the angular fields, and the field of any geodesic first integral annihilates these action functions by invariance on dense phase lines. For the converse, centrality uses that the differentials of the polynomial first integrals have common annihilator precisely the phase distribution on the dense regular locus, as stated in PA §1. There is no need to assume that the phase variables exhaust all coordinates. In particular a polynomial first integral can depend on the other, frozen variables; it is the **central** functions which become functions of \(I\). Smooth invariance of a polynomial with analytic coefficients and the bracket identities on a nonempty open patch extend globally by analyticity. Finiteness of each degree also follows from the jet argument in AA §3.
* The transports in PB are actual finite-dimensional equations. In a fixed basis of \(V_j\), evaluation at \(x+t\nabla K(x)\) solves one common linear system. Thus its vector of germs is a matrix of scalar germs independent of \(x\), times the initial vector of evaluations. The transported norm uses this matrix for \(V_{2j-2}\), together with the fixed time-dependent coefficients of \(F_t\). A common radius of continuation up to any pole is unnecessary. The family in (PA4) lies in a finite-dimensional space of germs and consists of rational germs, so a basis of its span drawn from the family has only finitely many poles in total. Nonzero residues of the *double-pole terms* cannot cancel, since the numerators are real squared norms at the initial point. The locally constant collision pattern argument detects every nonzero eigenspace, including those invisible to the geodesic Hessian alone.

## RA2. Statement and first denominator

Use the ambient convention of PA. On a connected open regular chart let \(E\subset\mathbb R^k\) be the rational phase subspace, \(Q\) its orthogonal projector, \(I\in E\) the local actions and
\[
                  \lambda=SI,\quad W=\operatorname{ran} S,
        \qquad  P_W I=S^\dagger\lambda ,
\]
where \(S\) is real symmetric, extended by zero on \(E^\perp\), and \(P_W\) denotes orthogonal projection. The inverse \(S^\dagger\) acts by zero off \(W\). The values of \(S\) may depend on the chart for now.

**Theorem RA.** There is a single \(J\in\mathcal Z_2\) whose expression on every regular chart is
\[
                        J=\tfrac12 I\cdot I.                     \tag{RA1}
\]
In particular the full identity of the angular Euclidean space and the projection to \(\ker(S|_E)\) belong to the quadratic matrix algebra. The simultaneous table in PA may include \(I\) itself as a column. The individual regular action coordinates have uniformly bounded first derivatives on compact speed annuli, even through approach to singular strata and collisions.

We first prove RA1 on one nonempty regular open patch where the selected \(d\) base coordinates \(u\) are independent. All calculations until global comparison are made in these labels. Set
\[
       q=I\cdot I,\qquad
       R=\prod_{i<j}(\lambda_i-\lambda_j)^2,\qquad
       N=k(k-1).
\]
The ordinary recurrence gives global polynomial \(R\), homogeneous of degree \(N\). Distinctness on the selected patch gives \(R\ne0\) there. It is central by action dependence. If the list has length one, the empty product below already finishes the pole argument.

**Initial clearing.** The scalar \(q\) is the restriction of a globally meromorphic function and
\[
                              Rq\in\mathcal Z_{N+2}.              \tag{RA2}
\]
For detail, let \(\mathbb K\) be the fraction field of the global complex-valued real analytic functions on \(T^*X\), injected into germs at a regular point. Adjoin the \(k\) roots \(\lambda_i\) as labelled germs. The resulting finite splitting field \(\mathbb L\) is Galois over \(\mathbb K\). Each automorphism permutes the labels and preserves the rational linear relation space, since these relations are identities of germs. Thus the permutation commutes with \(Q\).

Write \(c_i^u\) for the vector of amplitudes of the tuple \(u\) at label \(i\). By Vandermonde inversion each belongs to \(\mathbb L^d\) with denominator dividing \(\prod_{j\ne i}(\lambda_i-\lambda_j)\), and numerators polynomial in the roots and the first geodesic jets of \(u\). Put
\[
            a_i=\mathrm i\,p\big((du_x)^{-1}c_i^u\big).
\]
Then \(I=Qa\): for every phase direction in \(E\), its position derivative in the \(u\)-chart is the corresponding linear combination of \(\mathrm i c_i^u\), and evaluation of the tautological form gives this formula. This is precisely the ambient, unmultiplied phase convention. The dot products here are algebraic bilinear extensions of real pairings. The amplitude vector \(a\) is permuted by the Galois action, so \(q=a^t Q a\) belongs to \(\mathbb K\).

Let \(D_u\) be the determinant of the cometric of these base coordinates. Multiplying the inverse \(du_x\) by \(D_u\) clears its denominator, by the adjugate formula and the coordinate gradients. Thus \(D_u^2 R q\) is polynomial in analytic functions and the roots, and belongs to \(\mathbb K\). It is integral at every analytic local ring and hence analytic there by normality. In particular \(Rq\) is analytic over the open set of regular basepoints and homogeneous of degree \(N+2\), so it is a polynomial in each such cotangent fiber.

There is no need to retain the base denominator in (RA2). At any other basepoint \(x_0\), choose a covector and a fixed geodesic time carrying it over a regular basepoint, by geodesic connectivity. Pull back \(Rq\) from the latter region on a product neighborhood of this covector. This agrees with the original meromorphic function wherever both sides are regular: the geodesic invariance is an analytic identity after clearing denominators, first for short times on the selected open patch and then for every real time by analytic continuation on the full bundle times the real line. Interpolate in that product neighborhood at finitely many covectors in its fiber box determining a homogeneous polynomial of degree \(N+2\). The analytic coefficients so obtained agree on the dense set of regular basepoints with the prior polynomials. Consequently the resulting polynomial over the whole base neighborhood represents the same meromorphic function. This proves analytic polynomial extension everywhere, and its centrality follows from action dependence and analytic continuation. This establishes (RA2).


## RA3. Pole removal by differentiating powers of the discriminant

Take the complex analytic local rings at real points of the full cotangent bundle. These are regular local rings of convergent power series. Divisor orders below mean the orders at their irreducible hypersurface germs. Nonnegative orders at every such divisor are equivalent to holomorphicity of a meromorphic germ by factoriality, or the height-one criterion for normal domains. In applying a divisor order \(v\) to \(\mathbb L\), first use the same splitting polynomial over the local fraction field, choosing a field embedding of \(\mathbb L\) in its algebraic closure extending the embedding of \(\mathbb K\). A valuation extending \(v\) on this finite extension has a discrete value group up to rescaling. One can equivalently work at a generic smooth transverse disk to the divisor, with a common ramified parameter for the roots. All roots have nonnegative order. The residue field has characteristic zero.

Assume \(q\) has a pole somewhere. For every such divisor \(v\), write
\[
                 d_v=v(R),\qquad h_v=-v(q)>0,\qquad
                 \sigma=\inf_{h_v>0} d_v/h_v .
\]
By (RA2), \(1\le\sigma<\infty\). For any positive integers \(a,b\) with \(b/a\le\sigma\), the global meromorphic scalar
\[
                              K=R^a q^b
\]
has no poles at any of these local rings, hence is globally analytic. Homogeneity at zero makes it a polynomial of degree \(aN+2b\). It is central because on the selected patch it is a function of \(I\). By PA every component of \(\theta_K\) is integral over each local ring, since the elementary symmetric functions of the components are global analytic functions. This holds for our particular branches: the formula for the gradient on the selected patch belongs to \(\mathbb L\), and its monic identities are identities in that field. Thus the projection \(P_W\theta_K\) has nonnegative orders too.

Consider a divisor with \(h_v>0\). The linear forms
\[
             \ell_{ij}(y)=(e_i-e_j)^t S y\quad(i<j)
\]
on \(W\) are nonzero by distinctness on the patch. Put \(y=S^\dagger\lambda=P_W I\), integral componentwise. The gaps are \(\ell_{ij}(y)\). Taking a logarithmic derivative **only along \(W\)** gives the identity in \(\mathbb L\)
\[
 \frac{P_W\theta_K}{K}
        =2a\sum_{i<j}\frac{\ell_{ij}^{\sharp}}{\ell_{ij}(y)}
                              +\frac{2b y}{q}.                    \tag{RA3}
\]
Here \(\ell^\sharp\) is the constant coefficient vector of the form in the Euclidean space \(W\). The final term is integral regardless of poles in the unprojected \(I\), since \(v(q)<0\). This projection is essential when \(S\) has kernel.

Let \(m_v=\max_{i<j}v(\ell_{ij}(y))\). Then \(m_v\ge d_v/N>0\). The vector sum in (RA3) has order **exactly** \(-m_v\), where the order of a vector is the least component order. To prove this, take a scalar \(\pi\) of order \(m_v\), for example one of the gaps attaining the maximum. Let \(A\) be the set of maximizing pairs. For them the residues
\[
                  u_{ij}=\overline{\ell_{ij}(y)/\pi}
\]
are nonzero. They lie together in the image of the linear map \(Y\mapsto(\ell_{ij}(Y))_{A}\) over the residue field. Indeed every constant linear relation among the rows still holds after dividing by \(\pi\) and reducing, and those relations define the image over any scalar extension. Choose a preimage \(Y\) there. After multiplying the vector sum by \(\pi\) and reducing, its pairing with \(Y\) is \(\sum_{A}u_{ij}/u_{ij}=\#A\ne0\). This rules out leading cancellation, even for high multiplicities and isotropic complex directions.

It follows that \(v(K)\ge m_v\) at **every** pole divisor of \(q\). Equivalently
\[
                 a d_v-b h_v\ge d_v/N .
\]
Taking the infimum over \(d_v/h_v\) gives
\[
                  (a-1/N)\sigma\ge b
             \qquad\text{whenever }a,b>0,\ b\le a\sigma .       \tag{RA4}
\]
Choose \(a\) with fractional part \(\{a\sigma\}<1/N\), and \(b=\lfloor a\sigma\rfloor\). For rational \(\sigma\) take a denominator, and for irrational \(\sigma\) use density of the positive multiples modulo one. Since \(\sigma\ge1\), (RA4) is impossible. This avoids any global finiteness assumption on the divisor list. There are no poles. Thus \(J=q/2\) is a homogeneous polynomial of degree two in the center.

**Global identification.** The same construction on any other regular open patch supplies \(J'\in\mathcal Z_2\) agreeing with its own \(|I|^2/2\). On the first patch \(\mathcal B(J,J')=2J'\) by Euler homogeneity. On the second \(\mathcal B(J,J')=2J\). PA extends this same pairing globally, so \(J=J'\). Extend on any regular components across exceptional initial positions by continuity. The elementary symmetric polynomials of the entries of \(I=\theta_J\) now extend globally by PA. The polynomial is hyperbolic on the real bundle by density. The root Lipschitz theorem used after PA gives bounded first derivatives of every smooth branch on compact annuli, by following an ordering index along a subsequence of directional difference quotients. This proves RA.

In particular all the infinitesimal angular generators are uniformly bounded, by the Hamiltonian relation on the full speed cone or [SF8](sharp-flow.md). For each actual generic torus, continuity of its analytic phase map extends this derivative bound from regular returns to every angle. This gives uniform **Lipschitz** bounds for the phase maps of SF in every direction, including the nullspace of the original twist. Nothing here bounds the derivatives with respect to the initial torus parameter.


## RA4. One global permutation class of matrices and frequency cones

Use a basis \(K_1,\ldots,K_b\) of \(\mathcal Z_2\) including \(H\) if nonzero. On one regular patch let \(A_i\) be the Hessian on \(E\) of \(K_i\), extended by zero on the orthogonal complement. The same tuple \(U\) and the same ambient row convention are used on every patch. Define the linear graph in \((\mathbb R^k)^{1+b}\)
\[
               \mathscr L=\{(x,A_1x,\ldots,A_bx):x\in E\}.
\]

**Theorem RG.** The simultaneous graph of matrices on every regular component is obtained from \(\mathscr L\) by one permutation of its \(k\) rows, applied to all columns at once. Thus a single real orthogonal permutation class suffices in PB and PC. The same conclusion for the frequency cone alone follows even without RA.

Indeed PA and RA make every simultaneous permutation invariant of the tuple \((I,\theta_{K_1},\ldots,\theta_{K_b})\) a global analytic polynomial. Take as invariant the product over all simultaneous permutations \(\sigma\) of squared Euclidean distances to the linear spaces \(\sigma\mathscr L\). This is a polynomial, and vanishes on our patch, hence everywhere. On each other regular patch the tuple fills a relatively open set in its own linear graph \(\mathscr L'\) by submersivity. Therefore \(\mathscr L'\) is contained in one \(\sigma\mathscr L\), since a finite union of proper linear subspaces cannot have interior. Reversing the comparison proves equality. The first column determines \(E\) and the remaining columns then determine the respective operators. In particular the ranks, signatures and nonzero eigenvalue multisets of the Hessians are global, and the same conjugating permutation works for *every* linear combination. This does not identify the actually visited open sectors.

A corresponding assertion for the original frequency list alone uses the graph
\[
    \mathscr V=\{(y,z): y\in W,\ z=y^t S^\dagger y\}
                      \subset\mathbb R^k\times\mathbb R .
\]
The **real Zariski closure** of the unordered-in-the-sense-of-all-permutations frequency and squared-speed image on the full cotangent bundle is exactly
\[
                          \bigcup_{\sigma\in S_k}\sigma\mathscr V.  \tag{RA5}
\]
For inclusion, take the product over permutations of the defining squared errors
\[
           \|(1-P_W)y\|^2+(z-y^t S^\dagger y)^2 .
\]
Its symmetric evaluation at \((\lambda,2H)\) is globally analytic, zero on our patch and hence zero everywhere. For the reverse inclusion the actual image in this patch contains an open piece of the graph over \(W\), by \(dI\) onto and \(\lambda=SI\). A polynomial vanishing on that piece vanishes on the entire polynomial graph, and the same holds on its permutations. These arguments use only PB and the original recurrence for \(\lambda\). They show that the intrinsic cone and energy form, including the sign and sizes of the twist eigenvalues, are already determined by the all-permutation frequency image and speed. One may obtain it equally from the unit-speed image by radial extension. No assertion that the entire quadric is attained in the ordinary topology is needed.

Even without RA this identifies the regular \(E\) as the smallest rational linear subspace containing \(W\), since the regular frequencies fill an open part of \(W\) when speed varies. Its dimension, the phase rank, can differ from \(\dim W\). In particular a proposed frequency cloud fails the experiment if configurations in open pieces force two nonconjugate quadratic graphs of maximal frequency rank. One can check this at the level of global polynomial identities, without matching phase coordinates across collisions.

## RA5. The positive quadratic deformation and its entropy

For \(J\) from RA and the original kinetic \(H\), let \(H_\tau=H+\tau J\), \(\tau\ge0\). The new kinetic tensor is positive definite. Indeed on regular states the eigenvalue bound gives \(2H\le\|S\||I|^2\), so \(J\ge H/\|S\|\) by continuation, including the singular states, and an upper bound by \(C H\) is automatic on the compact unit bundle. Thus \(J\) itself is the kinetic energy of an analytic Riemannian cometric.

These flows use the **same angular maps** on the same phase charts with velocities \((S+\tau\,\mathrm{Id}_E)I\) in the ambient convention. For clarity, the original unit shell may be replaced by any of \(2H_\tau=1\) or \(2J=1\), all compact graphs of smooth positive radial factors over the original shell. On the generic original tori \(I\) and \(J\) are constant and the local phase formulas hold at every point by density and continuity. Therefore the new flow there is the stated translation, using the original period convention and multiplying positions along the frequency coordinates of \(U\) by the unchanged phases. The angular maps in the full state norm remain equi-Lipschitz by RA and radial homogeneity. The regular states are dense also on the new shells.

**Consequence.** On these shells the actual covering counts for the flow of \(H_\tau\) satisfy, for fixed sufficiently small accuracy,
\[
             N(T,\epsilon)\asymp_{\tau,\epsilon}
                        (1+T)^{\operatorname{rank}(S+\tau I_E)-1}. \tag{RA6}
\]
Here \(I_E\) in the matrix is the identity. In particular the flow of \(J\) has exponent \(s-1\) and the same holds for all but finitely many \(\tau\ge0\). This is a statement about the new geodesic dynamics on the analytic cover. It does not presume that the new cometric has the original finite spectral placement property.

For the upper bound use the angular maps of PC on the radially rescaled tori. On a shell, velocities lie in a compact part of the unit quadric for the corresponding pseudoinverse on the matrix range. The number of permuted forms is finite by RG. The quadric is smooth since its defining quadratic is nonzero there. A finite uniform net of angular maps and a frequency mesh of order \((1+T)^{-1}\) suffice as in PC. This first covers states dense in the new shell and then their closures for each horizon.

For the lower bound some new velocities may coincide identically on a chart, making a proof using only the old coefficient signal unsafe. Instead fix a small regular phase box **in state space**. At a generic original center the actual lifted torus map is a local immersion with uniformly positive minimum separation between angle zero and the sphere of any sufficiently small fixed angular radius. The same lower separation holds for any pair of angles at that radius on the reference torus: its only identifications form a finite subgroup of the source torus by the finite-cover description in SF. Moreover, the old lifted maps vary uniformly on nearby generic tori in a fixed piece. To verify this, take a uniformly convergent subsequence by RA. On the reference dense orbit line the limit is determined by continuous dependence of the original geodesic flow, the original frequencies and the initial position, using (SF3). Continuity determines the limit on the entire torus. Radial changes are continuous as well. Shrink the box accordingly.

If two new velocities differ by more than a constant divided by \(T\), the angle difference, lifted from zero, reaches that fixed small radius at some time no later than \(T\). At that time the two states are uniformly separated by the preceding estimate. This applies also on a compact subbox after passage to limits of generic points for the finite comparison, using a strict margin. The velocity map has rank \(\operatorname{rank}(S+\tau I_E)-1\) on the shell by submersivity of \(I\). Covering its local rank box gives the lower bound. For \(J\) take the identity in the same argument.

The deformation commutes with the original flow by centrality. Thus it realizes the full angular rank by a positive quadratic integral even when the original frequency image has irrational missing directions. The finite exceptional nonnegative deformation parameters, with their rank losses, are determined by (RA5).


## RA6. The quadratic center from one finite group

Keep the splitting field of RA2 over the global meromorphic field. Denote its permutation group on the labels by \(\Gamma\). This is **not** an unrestricted choice of all permutations stabilizing the visible quadric. In particular, imposing extra symmetries of that quadric could lose central integrals. There are canonical identifications on the fixed chart
\[
        \mathcal Z_1=E^\Gamma,\qquad
        \mathcal Z_2=\operatorname{Sym}(E)^\Gamma,                \tag{RA7}
\]
using \(v\cdot I\) in the first degree and \(\tfrac12 I^t A I\) in the second.

Indeed the entries of \(I\) are in the splitting field and permuted by \(\Gamma\) by the computation in RA2. They are now integral over each local analytic ring by RA and PA. Thus every real \(\Gamma\)-invariant polynomial in \(I\) is globally meromorphic, and integral, hence analytic everywhere. Its homogeneous components are central polynomial integrals by scaling and action dependence. Conversely every degree-one central integral has constant gradient because its velocity entries are roots of a fixed polynomial with constant coefficients, by PA. Every degree-two integral is quadratic by PB. Applying any field automorphism to its expression and using the open action image proves invariance of the coefficient vector or matrix. This proves (RA7). In particular the identity of the full phase space is visible in degree two even if degree one is zero. The argument also shows that if an arbitrary higher-degree element is polynomial in the actions, it belongs to exactly this same invariant ring. The higher-degree polynomiality question is separate from (RA7).

**Dimension information.** Let \(s=\dim E\). There is a sharp bound
\[
   \dim\mathcal Z_j\le {s+j-1\choose j},\qquad
   \sum_{i=0}^j\dim\mathcal Z_i\asymp(1+j)^s,\qquad
                  s\le d .                                     \tag{RA8}
\]
For the upper bound choose a regular trajectory and move a small time if needed until the position projections of its angular fields are independent, as in [AX2](action-extension.md). Briefly, their Jacobi initial data form an isotropic space. Separate a basis into independent positions and vertical data. The initial vertical derivatives are independent and perpendicular to all those positions by the Wronskian. At small nonzero time divide each vertical column by time; the limiting columns are now independent. By the momentum equation this gives rank \(s\) of the derivative of \(I\) in a single cotangent fiber. Choose an \(s\)-dimensional **linear** slice through its origin containing the tested covector with the same rank. This is possible by Euler's equation, since the radial derivative is \(I\ne0\). Restriction of every \(\mathcal Z_j\) to this slice is injective: a vanishing restriction vanishes as a function of actions on a nonempty open set by the inverse function theorem, then globally by analyticity. Counting homogeneous monomials gives the bound.

For the lower bound use the elementary symmetric polynomials of the entries of \(I\), available by PA. On an open action image outside a finite collection of proper hyperplanes these entries are distinct: equality of any two coordinate restrictions on \(E\) would also force equal corresponding \(\lambda\)'s. The elementary symmetric differentials then span on \(E\) by the simple-root formula. Some \(s\) of these homogeneous invariants are algebraically independent. Counting their monomials through degree \(j\) proves the cumulative lower bound. In particular full phase rank \(s=d\) is equivalent to maximal degree of this cumulative growth.

In the extremal case \(\dim\mathcal Z_1=d\), the cover is a flat torus. Indeed the \(d\) central linear Hamiltonians give commuting Killing fields on \(X\). Their positions are independent somewhere by the preceding argument or (RA7). The joint orbit there is open and its Gram matrix is invariant under all their flows. The same positive Gram determinant persists at every limit point, which gives an open orbit through that point meeting the original orbit, hence the same orbit. It is therefore closed and all of the connected manifold. The action of \(\mathbb R^d\) has discrete cocompact stabilizer and pulls the metric back to a constant one, proving the assertion. More generally (RA7) is a test involving the actual phase permutation group and need not be read from the frequency cone alone.

Finally the space in (RA7) has a rational basis in the ambient phase convention: it is defined by commuting with finitely many permutation matrices and by \(A=QAQ\) with rational \(Q\). Consequently \(H\) can be approximated in all smooth norms by positive **cometrics on the manifold** with rational, invertible action Hessians. Approximate its symmetric matrix within this rational space, avoiding the determinant hypersurface on \(E\) since it contains the identity, and use compactness of the original unit shell for positivity. Each such deformation commutes with \(H\) and has full exponent \(s-1\) by the proof of (RA6). Positivity refers to the physical cotangent fibers, not an assertion that an indefinite action matrix can be approximated by positive action matrices.
