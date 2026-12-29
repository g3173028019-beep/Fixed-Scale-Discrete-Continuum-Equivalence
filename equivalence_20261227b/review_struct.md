# Independent audit of the conditional-rank and graded-word criteria

**Verdict.** I found no blocking issue in [R, A and F](universal_struct.md) or [W](universal_struct_words.md). They characterize existence with the specified complete finite band, a reversible stationary step, positive masses and bounded probes. The unknown moments extend the prescribed data. Realizations passing two separate finite tests need not agree on their extensions. The single common extension, including the endpoint schedule when needed, is essential.

The uncolored rank criterion detects whether *some* finite Euclidean dimension suffices. The exact positive integer minimum in A and W uses a graded extension and a quotient by loop displacements. Section 5 below gives a redundant inequality in W and a three-state counterexample to deleting all nonsingleton path-positivity tests.

## 1. Positivity and completeness in the tree reconstruction

For the commutative tree algebra, if \(\omega(a^2)=0\), then \(\omega((ta)^2)\le C_t^2\omega(a^2)=0\) for every monomial tree \(t\). Cauchy–Schwarz gives the null ideal property by linearity. The adjoint equations give \(\omega(dP_h a)=0\) for every polynomial \(d\), and taking \(d=P_h a\) proves that \(P_h\) descends. This latter step does not require the null ideal to be an order ideal.

On the support of the joint multiplication spectrum the polynomial span separates points and is uniformly dense. The localized square inequality first gives \(P_h(d^2)\ge0\) on this support for each polynomial \(d\), by uniform approximation of a bump on any open set of violation. For arbitrary \(d\), test \(P_h d\) against \(a^2\) and use
\[
 \left|\omega(a^2P_hd)\right|
      =\left|\omega((P_{-h}a^2)d)\right|
      \le \|d\|_\infty\,\omega(a^2P_h1).
\]
The key input here is positivity of \(P_{-h}(a^2)\), already established. Localization yields a uniform contraction since the \(P_h1\) sum to one. This closes the extension argument before positivity is claimed on general continuous functions. The kernels are weakly continuous, and the adjoint equations imply reversed equality of the finite two-point measures by density of products. For the total kernel this gives stationarity and reversibility. In particular the real \(L^2\) contractions follow from subprobability Jensen and domination by the total invariant measure.

The upper form bound in R3 on the observed complement follows by density, as does W2 in the word version. On \([-1,\beta]\), \(p_N(t)^2\) decreases to \({\bf1}_{\{\beta\}}\). Removing all observed contributions before taking the limit is justified by the finite orthonormal eigenfamily, including any observed vectors at \(\beta\). Vanishing on all monomial trees or all words removes the remaining endpoint projection by totality. No quantitative gap below the closed cutoff is needed. A separate upper bound strictly below \(\beta\) makes that endpoint step unnecessary.

## 2. From rank and an upper gap to a countable stochastic process

At a character \(x\), uniform density on the compact spectrum gives density in \(L^2\) of the finite cumulative transition measure \(\sum_{j=0}^kP^j(x,\cdot)\). Hence the finite principal ranks in R5 determine its support cardinality. Vanishing of all squared determinant integrals gives a pointwise upper bound since every determinant is continuous and the chosen measure has full support. In the necessity direction it is enough that a graph ball contain the support of all the paths. One does not need the original tree functions to distinguish every original site.

The signed Chebyshev kernel \(q_k(P)\) has row mass one and is absolutely continuous with respect to the cumulative nonnegative kernel. On a finite partition a row with \(N_k(x)<\infty\) has at most \(N_k(x)\) nonzero coordinates, even when cancellations occur. The squared sum is thus at least \(1/N_k(x)\) by Cauchy–Schwarz. An infinite \(N_k(x)\) contributes the trivial lower bound zero. Applying the norm bound on the complement of the constants gives
\[
 \sum_C\|q_k(P){\bf1}_C\|_2^2
    \le \sum_C \mu(C)^2+s_k^{-2}\big(1-\sum_C\mu(C)^2\big).
\]
Refining a sequence of finite partitions that separates points makes the associated pair events decrease to the diagonal. Their probabilities converge to the sum of the squared point masses. Thus an essential upper bound strictly below \(s_k^2\) already gives a point atom, and the stronger uniform bound used in R suffices. This calculation also applies to the measurable compression in W.

The step from one atom to full atomic mass uses finite rows at atoms. Each positive destination then has positive stationary mass by the one-step stationarity equation. The countable set of atoms is closed under the kernel, and stationarity gives no incoming mass from its complement. Its indicator is an invariant vector, hence constant almost everywhere by the simple eigenvalue one. The same argument on components proves connectedness. At an atom the support of the cumulative row is a finite union of finite sets. Each reachable endpoint has a positive path weight, so the count agrees with the actual closed graph ball. This rules out loss of cardinality to non-atomic limit points of the compact spectrum.

I checked the external embedding step against [Bernshteyn and Yu, Corollary 1.9](https://arxiv.org/pdf/2302.04727#page=7) and their [definition of asymptotic growth](https://arxiv.org/pdf/2302.04727#page=2). Their growth function is the supremum over centers, as required here. A bound \(C(1+k)^s\) gives asymptotic exponent at most \(s\). For an infinite connected graph their injection has dimension \(O_\epsilon(s)\) and bounds the \(\ell^\infty\) length of an edge by a graph-dependent constant, hence also its Euclidean length in that fixed dimension. Finite graphs admit a placement on a line. This step does not infer the least possible dimension from the exponent.

## 3. Additive returns and the finite linear hierarchy

For color words \(v,w\) of equal degree in \(\Gamma=\mathbb Z^q/L\), (A1) on \(\bar v w\) and the signed adjoint relation give
\[
   \int\!\!\int (t(x')-t(x''))^2
           P_v(y,dx')P_w(y,dx'')\,\mu(dy)=0 .
\]
The integrand after integrating both endpoints is continuous in \(y\) and nonnegative, so vanishes everywhere. Taking \(v=w\) gives singleton support for each nonzero word row, using separation by trees. Two nonzero rows at the same degree then have the same endpoint. Finitely many generators in a finitely generated abelian group give at most polynomially many distinct degrees up to any length, including torsion. This establishes atomicity before invoking the loop argument.

For both A and W, displacements of loops at a fixed root form a subgroup \(H\) of the grading group. The existence of positive reverse paths is from color adjointness at positive-mass atoms in A and from the invertible partial transports in W. Two root paths to the same site differ by a loop degree. In the reverse direction, equality of cosets lets one first concatenate a root loop to one path to equalize the two degrees. The common-endpoint property then gives the same site. It follows that the orbit injects into \(\Gamma/H\). Using the quotient is necessary since the same site might have been accessible by two different path degrees.

Write \(\Gamma/H\simeq\mathbb Z^r\times F\), with \(F\) finite. For \(r>0\), the injection \((z,j)\mapsto |F|z+je_1\) in the article has edge increments bounded by \(|F|\) times the free-coordinate generator bound plus \(|F|-1\). It need not be a homomorphism. For \(r=0\) there are only finitely many sites. Rounding a separated placement into sufficiently small integer cubes gives the converse in the same positive dimension, with a different finite jump constant. The kernel of the integer increment map is saturated. This proves equality of the minimum ranks even if saturation changes the extension, without claiming that saturating the subgroup of one given extension preserves its test equations.

The forest hierarchy F treats determinants as products inside the formal algebra before taking moments. Thus their constraints are linear in the unknown monomial moments, while the cutoff constraints have degree at most two. Fixing the common integer bounds and the whole schedule makes the new linear system countable with compact variable ranges. All its finite prefixes being feasible yields one common solution by compactness. On each finite cube the Bernstein approximants to a fixed polynomial have uniformly bounded degree after cancellation, by the binomial factorial-moment identity. This justifies coefficientwise convergence under the initially algebraic functional. Positivity on the Bernstein basis then gives a sup-norm bound, and the same weighted tests force every original constraint throughout the support of the resulting probability law. Each support point supplies a simultaneous scalar extension. This conclusion would not follow if an independently chosen schedule were allowed on each finite prefix.

## 4. The graded-word reconstruction and loop holonomy

In W the left multiplication estimates preserve the null space. Every balanced word is self-adjoint and every product of balanced words is balanced. The resulting real operator algebra is therefore commutative and self-adjoint. Its action need not initially be cyclic for \(\Omega\), and the vector-state measure need not have full support on the algebra spectrum. The argument in W respects both distinctions.

For pure words \(W,V\) the positive diagonal \(D_W=WW^*\) defines the domain of \(T_W\). The identity for multiplicativity of (W8) uses \(W^*W\) in the diagonal algebra, so it commutes with every balanced function. The estimate \(D_{WV}\le\|V\|^2D_W\) also shows that the composite cannot have a larger domain than its first operation. On the domain of \(W\), (W9) gives the exact remaining condition. The reversed word gives the inverse partial map. A balanced word has endpoint equal to its starting point wherever defined because it commutes with every diagonal function. These identities verify the order of composition and the common-endpoint assertion for \(W^*V\).

For the orthogonal projection \(Q_0\) of (W10), the balanced cyclic space is reducing for the diagonal algebra. The one-letter tests (W5) imply nonnegativity of \(p_h\) by integration against squares, using the regular finite signed measure \(p_h\,d\mu\). They sum to one since \(P\Omega=\Omega\). The identity \(D_{S_h}S_h f=(S_h f S_h^*)S_h\) gives (W10) on the positive domain. On its complement the spectral projection of \(S_hS_h^*\) at zero kills \(S_h\). This argument does not require dividing by a uniformly positive \(D_{S_h}\). The resulting kernel agrees with \(Q_0P|_{\mathcal H_0}\) on continuous functions, hence on \(L^2\) by stationarity and density. A null set of exceptional starts for the kernel is harmless by stationarity over every finite time. In particular the compression has the polynomial row bound almost everywhere and the same upper gap estimate off constants. It yields an atom by Section 2. No use is made of identities between powers of a compression and compressions of powers.

The nonzero joint eigenspace at this atom generates a countable orbit of joint eigenspaces. On an allowed path, \(WW^*\) and \(W^*W\) take equal positive scalar values at the two respective characters. The normalized operator maps the terminal eigenspace isometrically onto the initial one, with the normalized reversed operator as inverse. Thus the countable Hilbert direct sum is reducing. Every bounded operator in the commutant acts by a scalar on \(\Omega\), by simplicity of eigenvalue one, and therefore by that same scalar on the dense word-cyclic span. The orbit projection is consequently the identity.

The sign step is essential. For two paths \(W,V\) with the same start and degree, the operator \(WV^*\) restricts to a scalar multiple of \(U_WU_V^*\), which is orthogonal. The nonnegative scalar sign required in (W4) gives \(U_W=U_V\). Thus transports depend only on degree and starting character. Identify the fibers by chosen paths \(F_x\) from \(o\) to \(x\). For an edge \(E:x\to y\), the identified transport is represented by the root loop \(F_x E F_y^*\). All such operators commute with any common loop transport since the loop-degree subgroup is abelian. The commutant argument forces each common loop operator to be \(+I\) or \(-I\). Applying (W5) to the loop and continuous functions decreasing pointwise to the indicator at \(o\) forces the positive sign, since the component \(\Omega_o\) is nonzero. The strong limit follows from dominated convergence on the countable direct sum. Once every transport is the identity in the chosen coordinates, arbitrary common fiber endomorphisms commute with all symbols. The scalar commutant forces each fiber to be one-dimensional.

The counting-coordinate sum is then a nonnegative symmetric contraction. The eigenvector \(|\Omega|\) also attains its top Rayleigh value. Simplicity and connectivity give the choice \(\Omega(x)>0\) at every site. Conjugating by this strictly positive vector gives exactly the stated reversible row probabilities. The unitary identification involves the original Hilbert space, so the prescribed words and the full spectral cutoff are preserved. In the uniqueness statement for actual integer increments, paths with identical labels are translates. The tests \(WW^*\) identify their squared counting weights. Translation between two indistinguishable starting points would preserve every such weight and the positive stationary unit vector. Nonzero translation has infinite orbits in the lattice, contradicting square summability. This uniqueness is for the indicated fixed graded data and literal integer labels.

## 5. One redundant sign test and a failure of a weaker alternative

The separate inequalities \(\varphi(a^*Da)\ge0\) in (W4) for pure balanced \(D\) can be dropped **if all of (W5) is retained**. Keep the operator self-adjointness requirement of (W4). Everything through construction of the countable orbit and its normalized transports uses only that requirement and the one-letter part of (W5). Now fix equal-degree paths \(W,V\) starting at any orbit point \(x\), and choose a path \(F:o\to x\). The pure balanced word \(FWV^*F^*\) acts as a nonzero real scalar on \(\mathcal H_o\). Its normalized action is
\[
                 U_F(o) U_W(x) U_V(x)^* U_F(o)^* .
\]
Localizing (W5) at \(o\) as above makes the scalar positive, and so the displayed orthogonal operator is the identity. This gives \(U_W(x)=U_V(x)\) throughout the orbit. One can then use the same abelian loop argument and conclude entrywise nonnegativity in the recovered representation. Every deleted inequality follows there. The more symmetric original presentation with (W4) intact is also valid.

In contrast, using only the single-letter cases of (W5), even with the original (W4), need not give a positive representation of the **fixed extension**. Here is a three-state example. On real counting coordinates let \(E_{ij}\) be the matrix units, \(\Omega=(1,1,0)^{\mathsf T}/\sqrt2\), \(G_1=\operatorname{diag}(1,-1,0)\), and \(0<r<\beta\le b<1\). Choose \(0<t<1\) and set
\[
\begin{split}
 S_0 &=\operatorname{diag}((1+b)/2,(1+b)/2,r),\\
 S_{e_1}&=(1-b)E_{12}/2,\qquad S_{-e_1}=S_{e_1}^*,\\
 S_{e_2}&=t(E_{13}-E_{31}),\qquad S_{-e_2}=S_{e_2}^* .
\end{split}
\]
Use the indicated \(\mathbb Z^2\) grading and the vector state of \(\Omega\). The sum is the two-state symmetric stochastic block of multiplier \(b\) plus the scalar \(r\) in the last coordinate. Its cutoff and all ordinary records are the valid two-state ones. The word span is cyclic because \(S_{e_2}\Omega\) reaches the third direction. Every balanced word is diagonal. Indeed the \(e_1\) moves must occur equally often in each direction, so the path has no net change in membership of state 2. The number of moves between 1 and 3 is even, hence these moves also cancel in net count. In a pure balanced word their product sign is positive, since the number of moves from 3 to 1 and the number with label \(-e_2\) are both half that even count. Thus (W4) holds. For the last two letters the localized single-letter tests give zero since their actions on \(\Omega\) are supported at state 3. The remaining single-letter tests are nonnegative. Yet
\[
                         \varphi(S_{e_2}^2)=-t^2/2<0 .
\]
A nonnegative path representation cannot have this moment. This example tests the recovery of a proposed extension. Its uncolored data already admit another, positive extension, so it does not claim failure of the existential uncolored comparison.
