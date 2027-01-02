# Every compact normal homogeneous space has sharp directed placement

Let \(G\) be a compact connected Lie group and \(H\) any closed subgroup, possibly disconnected. Give \(X=G/H\) a normal homogeneous metric, induced by a bi-invariant metric on \(G\). Write \(d=\dim X>0\).

**Theorem NH.** Every complete finite band on \(X\) has a directed realization in \(d\) separated coordinates at arbitrary fixed positive spacing, with all mixed-gap word, commutation, two-sided band and strict norm cutoff properties (C12) of [the January construction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md). The same holds on any further finite free isometric quotient. If the measured gradient algebra has full differential rank somewhere, the minimum is \(d\) for both this comparison and the stationary directed comparison with (AC2). This includes every separating complete band. No bound on the dimensions of the \(H\)-fixed spaces in irreducible representations is required.

The argument also applies to a \(G\)-invariant metric whose Laplacian is scalar on each entire \(G\)-isotypic component of \(L^2(X)\). Normal homogeneous metrics have this property because their Laplacian is the full bi-invariant Casimir restricted to right \(H\)-invariants. The fibers of the group projection are translates of totally geodesic subgroups, hence have zero mean curvature, which gives this restriction by taking the trace of the Hessian of a lifted function.

The issue is to label a large fixed-vector multiplicity without paying for an entire auxiliary representation. We encode its vectors by restricting certain matrix coefficients to a transverse slice. Differentiation on this slice introduces denominators. An elementary change of variables makes the localized polynomial ring a **finite free module** over a polynomial ring of the same dimension. In the resulting redundant coordinates multiplication and the required derivatives have bounded displacement. The adjoint of this encoding supplies exactly the one-sided synthesis needed for placement.

## 1. Label budget from a transverse calculation

Work over \(\mathbb C\) first. Use [the compact representation conventions](Lie2.md) and denote by \(\pi_\lambda\) a unitary irreducible on \(V_\lambda\) with \(V_\lambda^H\ne0\). For convenient orientation let \(\lambda\) designate the highest weight of its **dual**, and choose a unit highest covector \(\ell_\lambda\). The occurring labels form a set \(\Lambda\). The functions
\[
              h_{\lambda,w}(g)=\ell_\lambda\pi_\lambda(g)w,
                   \qquad w\in V_\lambda^H,                     \tag{NH1}
\]
are right \(H\)-invariant and highest for the left action \(a\cdot h(g)=h(a^{-1}g)\). Write \(r'\) for the dimension of the real span of \(\Lambda\), and \(b'\) for the number of active positive roots, meaning those pairing nontrivially by their coroot with some member of \(\Lambda\). The top weight needs \(r'\) lattice coordinates. As in [LC §6.2](Lie2.md) the dual factor can be synthesized with \(b'\) ordered negative-root exponents: put the inactive lowerings last so every monomial using one annihilates the highest vector.

Write \(\mathfrak b=\mathfrak t_{\mathbb C}+\mathfrak n^+\) for the complex Borel subalgebra, and \(\mathfrak h_{\mathbb C}\) for the complexified Lie algebra of \(H\). We will choose \(g_0\in G\) so that the codimension
\[
       c=\operatorname{codim}_{\mathfrak g_{\mathbb C}}
                      (\mathfrak b+\operatorname{Ad}_{g_0}\mathfrak h_{\mathbb C})
                \quad\text{satisfies}\quad c+r'+b'\le d .          \tag{NH2}
\]

Choose \(r'\) independent labels spanning the weight span, and one nonzero function (NH1) for each. These functions are real analytic and nonzero on a common open set by irreducibility and connectedness. Choose \(g_0\) there. For \(Z\in\mathfrak b\cap\operatorname{Ad}_{g_0}\mathfrak h_{\mathbb C}\), the infinitesimal left action of \(Z\) on every right-invariant function vanishes at \(g_0\). On the chosen highest functions this forces the Cartan component of \(Z\) into the common kernel of the \(r'\) independent weights. For the nilpotent part of the intersection we claim that projection onto the inactive root directions is injective.

Indeed let \(Z=\sum_\alpha z_\alpha E_\alpha\) be in the intersection and supported only on active positive roots. If nonzero, take a root \(\beta\) of smallest height among the nonzero coefficients. Use a chosen highest function \(h\) with \(\lambda(H_\beta)\ne0\), where \([E_\beta,F_\beta]=H_\beta\). Left differentiation preserves right \(H\)-invariance, so \(Z(F_\beta h)(g_0)=0\). But \(Zh=0\), and the brackets with all terms except \(E_\beta\) are zero or positive-root operators, by the minimal height. Thus this value equals \(z_\beta\lambda(H_\beta)h(g_0)\ne0\), a contradiction. This proves the claim. The intersection therefore has dimension at most \(\dim\mathfrak b-r'-b'\), giving (NH2).

Choose \(c\) negative root vectors \(F_1,\ldots,F_c\) complementing the sum in (NH2), possible since all negative roots together span a complement to the Borel. In local complex Lie coordinates put
\[
             g(z)=\exp(z_1 F_1)\cdots\exp(z_c F_c)g_0,\qquad
             p_{\lambda,w}(z)=h_{\lambda,w}(g(z)).              \tag{NH3}
\]
One needs only local complexification around \(g_0\), obtained by complexifying the analytic Lie charts and finite-dimensional representations. The formula for the matrix products on the right defines the polynomial \(p_{\lambda,w}\) on all of \(\mathbb C^c\). Each \(F_i\) is nilpotent in every irreducible, of index \(O(R)\) for \(R=2+|\lambda|\) by the weight bound. Thus \(p_{\lambda,w}\) has degree \(O(R)\). The map \(w\mapsto p_{\lambda,w}\) is injective. Indeed the two orbit directions and the slice span the tangent at \(g_0\). The local product map from left Borel, slice and right complexified subgroup to the group is a submersion there. On this product \(h_{\lambda,w}\) is its slice value times the left character, with right factor invisible. Vanishing on the slice would force vanishing on an open set and then globally. This also covers \(c=0\), when each nonzero multiplicity is one.

## 2. Differentiation and finite shifts

There is a single polynomial \(f(z)\), with \(f(0)\ne0\), for which the following holds. The restriction to the slice of any fixed left-action differential word applied to (NH1) is obtained from \(p_{\lambda,w}\) by a differential operator of bounded order in \(z\), with coefficients in
\[
                   \mathcal R=\mathbb C[z_1,\ldots,z_c,1/f].
\]
For bounded word length and generators in a fixed basis, the coefficients are in the span of a fixed finite subset of \(\mathcal R\), with scalar coefficients polynomially bounded in \(R\).

To see this, trivialize tangents by \(\dot g g^{-1}\). The Borel directions are constant, the right subgroup directions are \(\operatorname{Ad}_{g(z)}Y\) for \(Y\in\mathfrak h_{\mathbb C}\), and the slice directions are \((\partial_i g)g^{-1}\). All are polynomial in \(z\) since the \(F_j\) are ad-nilpotent. Take a square maximal minor nonzero at zero as \(f\). Inverting this matrix expresses differentiation by any fixed infinitesimal left action along the slice using tangential derivatives and the two orbit actions, with coefficients in \(\mathcal R\).

For a word of length \(k\), apply this decomposition to its outermost generator acting on the other \(k-1\) derivatives. The right subgroup action still vanishes, since it commutes with all left actions. Commute each Borel generator through the other \(k-1\) generators. Each bracket term has at most \(k-1\) derivatives, and the Borel generator reaching the original highest function acts by its character differential, linear in \(\lambda\). The tangential terms differentiate the already restricted shorter words. This proves the assertion by induction, since \(\mathcal R\) is closed under the partial derivatives. All identities hold as rational functions by the local calculation near zero.

**The module coordinates.** Suppose \(c>0\). Make a fixed invertible linear coordinate change so that \(f\), after a constant rescaling, is monic of degree \(D\) in the final variable \(x=z_c\), using a direction on which its highest homogeneous term does not vanish. Keep \(y=(z_1,\ldots,z_{c-1})\), and put \(u=x+1/f(y,x)\). Then
\[
   \mathcal R\cong
     \mathbb C[y,u][x]\big/\big((x-u)f(y,x)+1\big).              \tag{NH4}
\]
The inverse map sends \(1/f\) to \(u-x\). The relation is monic of degree \(D+1\) in \(x\), so there is a unique expansion in the basis
\[
                      y^a u^b x^j,\qquad 0\le j\le D.             \tag{NH5}
\]
The constant-polynomial case \(D=0\) is included. For \(c=0\) simply use the one-dimensional coefficient space.

Multiplication by any fixed element of \(\mathcal R\) is a matrix of polynomials in \(y,u\) on the \(D+1\) slots. It shifts \((a,b)\) by a bounded amount. Differentiation in the original variables does the same: the product rule differentiates one of \(y,u,x^j\), lowers one exponent at most, and multiplies by fixed elements of \(\mathcal R\). Its coefficients grow at most linearly in \(1+|a|+b\). Thus every bounded-length differential operation above has bounded displacement and polynomial coefficient growth. This explicit module avoids both an infinite Taylor tail from \(1/f\) and any extra unbounded index for its powers.

## 3. Conditioning of the encoding

Let \(I_\lambda\) send \(w\in V_\lambda^H\) to the coefficient array of (NH3) in (NH5). Its support satisfies \(|a|+b\le C R\) for a fixed \(C\). Indeed (NH3) is a polynomial of degree \(O(R)\) in the original variables; each multiplication by one of those variables has fixed finite shift in (NH5). Retain the whole resulting finite box with \(D+1\) slots and Euclidean coefficient norm. We have
\[
       e^{-C R\log R}\|w\|\ \le\ \|I_\lambda w\|\
                                    \le e^{C R\log R}\|w\| .       \tag{NH6}
\]
For the upper bound each fixed generator has norm \(O(R)\), by the Casimir comparison. Exponential series in (NH3) therefore have total absolute operator-coefficient norm at most \(\exp(CR)\). The fixed coordinate change and \(O(R)\) fixed-variable multiplication matrices on (NH5) increase this by at most another exponential in \(R\).

For the lower bound, (NH5) evaluated in a fixed small closed polydisc about zero, away from \(f=0\), gives
\(\sup |p_{\lambda,w}|\le e^{CR}\|I_\lambda w\|\), increasing \(C\). The submersion in §1 gives a fixed real open neighborhood of \(g_0\) where the same estimate holds for \(h_{\lambda,w}\), with a changed constant. Indeed the left character on a fixed small Borel neighborhood has modulus at most \(e^{CR}\), since its differential is linear in the weight.

Here is an interpolation proof of propagation from this neighborhood to all of \(G\). Choose a real Lie algebra basis consisting of periodic generators of period \(2\pi\). Such generators span because the integral lattice spans a maximal torus algebra and every element lies in a conjugate torus algebra. A product of the corresponding exponential maps has open image near the identity. Some fixed finite repetition of the product covers \(G\), since a symmetric identity neighborhood generates the connected group and compactness gives a finite power. Translate this product by \(g_0\). In its fixed number of variables the pullback of (NH1) is a trigonometric polynomial of degree \(O(R)\) separately, by the generator norm and integrality of its weights. In a fixed small cube at the origin it obeys the preceding neighborhood bound.

For degree \(n\) in one variable, multiply by the phase of degree \(n\) to get an ordinary polynomial in \(e^{it}\) of degree at most \(2n\). Interpolate at \(2n+1\) equally spaced points of the small interval. Every distinct pair of nodes is separated by at least \(c_0/n\), and each numerator factor is at most two on the unit circle. The whole circle costs at most \((2n+1)(2n/c_0)^{2n}\) times the small-interval bound for \(n\ge1\). Apply this successively in the fixed number of variables. Finally Schur orthogonality gives \(\|h_{\lambda,w}\|_2=\|w\|/\sqrt{\dim V_\lambda}\), and the dimension is polynomial in \(R\). This proves (NH6).

## 4. Local tensor couplings on the fixed-vector side

Take a small representation \(V_\tau\) from a fixed finite list, a fixed \(H\)-invariant vector \(v\) there, and any isometric \(G\)-intertwiner \(J:V_\nu\to V_\lambda\otimes V_\tau\). The map of fixed spaces is
\[
                    A w=J^*(w\otimes v).
\]
We claim that some matrix \(D_A\) of uniformly bounded displacement in (NH5), and of polynomially bounded coefficient size, satisfies
\[
                      I_\nu A=D_A I_\lambda .                    \tag{NH7}
\]
Indeed
\[
       h_{\nu,Aw}(g)=
       (\ell_\nu J^*)\big(\pi_\lambda(g)w\otimes\pi_\tau(g)v\big).
\]
In the covector on the right, every weight of the first leg is at bounded lowering depth from \(\ell_\lambda\). To recall the argument of [LC §3](Lie2.md), the difference \(\nu-\lambda\) is bounded by tensoring with a fixed small type and conversely tensoring with its dual. Each of the two containments gives an upper bound in the simple-root coordinates of the corresponding weight difference, and the central coordinates shift by actual small weights. The first-leg weight differs from \(\nu\) by a small weight. Hence the difference from \(\lambda\) is a bounded nonnegative sum of simple roots. The finite-depth lowering expansion of [LC §2.1](Lie2.md) gives bounded-length derivative words with polynomially bounded coefficients. It follows there by iterating the positive Casimir identity on the nonhighest weight spaces.

Thus the displayed function is a finite combination of boundedly many left-action derivatives of \(h_{\lambda,w}\) multiplied by small matrix coefficients. The latter are fixed polynomials on the slice. The derivative and multiplication bounds in §2 give the required local matrix on infinite arrays. Retain the chosen input and output boxes of §3. Dropping entries outside the output box is exact on \(I_\lambda V_\lambda^H\), since the actual image is the polynomial encoding \(I_\nu Aw\). This proves (NH7). The same proof works for intertwiners of bounded norm without an isometry condition.

Placement needs a surjection rather than an injection. Set \(S_\lambda=I_\lambda^*\) on the fixed-space side. For the desired \(A\), its adjoint is again of the preceding form with a dual small representation. Explicitly, for an orthonormal basis \(e_j\) of \(V_\tau\), define
\[
 \widehat J:V_\lambda\longrightarrow V_\nu\otimes V_\tau^*,
 \quad \widehat J x=\sum_j J^*(x\otimes e_j)\otimes e_j^* .
\]
It intertwines, has norm at most \(\sqrt{\dim V_\tau}\), and \(\widehat J^*(y\otimes v^*)=A^* y\), with \(v^*\) the unitary dual of \(v\). Apply (NH7) to this reverse map and take adjoints. We obtain
\[
                       A S_\lambda=S_\nu D_{A^*}^*.              \tag{NH8}
\]
This is a local forward lift of every coupling, with the same bounds. By (NH6) each \(S_\lambda\) is onto with a right inverse of norm at most \(e^{CR\log R}\). An orthogonalization in the transverse variables is unnecessary.

## 5. Assembly

The complex Peter–Weyl space on \(G/H\) of type \(\lambda\) is \(V_\lambda^*\otimes V_\lambda^H\), with the usual unitary normalization by \(\sqrt{\dim V_\lambda}\) on matrix coefficients. Use the dual-side synthesis by ordered active lowering monomials, from [LC §§2–4](Lie2.md) with the terminal trivial group, and use (NH8) on the fixed-vector side. For clarity, in that unrestricted lowering construction any ordering of the root basis respects the lower central filtration as a set, so all inactive letters can be put last. The procedure reorders the bounded number of additional letters before discarding zero monomials. A term involving an inactive root in the final ordered product has a killing letter on the far right. Thus the active-coordinate count does not affect locality.

Each measured function is a finite sum of representative functions. This follows from comparison with a normal metric, for which the Casimir on the entire block tends quadratically to infinity in the top weight. For a finite quotient take the lift first. In multiplying by each small representative function, decompose the tensor product by isometric embeddings \(J\) on the two sides. Each term acts on the fixed-vector factor by \(A\) and on the dual factor by the corresponding tensor projection. The normalizing dimension ratios and number of summands are polynomially bounded. Using the local lifts on both sides gives on labels \(S T_i=M_i S\) and we take \(T_0=I\) for the unit. The top labels change by bounded amounts and both internal coordinate systems have bounded displacement. Use a lattice basis on the generated top-weight lattice and fold signs. The \(D+1\) choices of the module slot \(j\) are a fixed finite multiplicity. To realify, retain two real slots per complex label and take the real part of synthesis with the realified matrices for real marks. Inclusion of real functions into the complex space supplies a right inverse after the complex right inverse is applied.

Since the metric acts by one scalar on the whole block, synthesis and its right inverse respect the heat energies. Ellipticity and comparison give \(E_\lambda\ge c_1|\lambda|^2-C_1\) for fixed constants. The label count below any energy is polynomial, and the synthesis and right inverse grow subexponentially in energy by (NH6) and the lowering bounds in LC. We have used only
\[
                         r'+b'+c\le d
\]
unbounded grid coordinates. This verifies every hypothesis of [the one-sided positive implementation PB1](review-Lie.md), giving the full directed model. On a further finite free isometric quotient its pullback is a reducing subspace for heat and the measured multiplications; PB1 uses the quotient's own low space. The matching lower bound under the rank hypothesis follows from [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). This proves NH. \(\square\)

The upper construction uses scalar heat on isotypic blocks. For a general invariant metric, a nontrivial operator on \(V_\lambda^H\) may move the transverse labels by an unbounded amount after exponentiation. The theorem does not treat such an operator as if it were scalar.

## 6. A joint slice for subgroup chains

There is a stronger version in which the eigenvalue may vary across a branching tree. We give the details because counting a separate transverse slice at every level can overcount when the permitted weight lists lie on walls.

Let
\[
       G=G_0\supset G_1\supset\cdots\supset G_s\supset H
\]
with each \(G_j\) compact connected and \(H\) closed. In \(L^2(G/H)\) resolve the right factor by successive restrictions through this chain. Write \(V_j\) for the irreducible at level \(j\), \(\lambda_j\) for the highest weight of \(V_j^*\), and \(\boldsymbol\lambda=(\lambda_0,\ldots,\lambda_s)\). At a fixed occurring list the Peter–Weyl space is
\[
 V_0^*\otimes \mathcal M_{\boldsymbol\lambda},
 \qquad
 \mathcal M_{\boldsymbol\lambda}=
 \bigotimes_{j<s}\operatorname{Hom}_{G_{j+1}}(V_{j+1},V_j)
                     \otimes V_s^H .                              \tag{NH9}
\]
Composition of intertwiners is the ordinary isometric decomposition, with the normalized intertwiner norms of [LC](Lie2.md).

**Theorem JC.** Let a \(G\)-invariant Riemannian metric on \(G/H\) have Laplacian scalar on each whole space (NH9), with different lists allowed different scalars. Then the upper and lower conclusions of NH hold in dimension \(\dim(G/H)\), including finite free isometric quotients. This includes subgroup-Casimir metrics restricted to the right \(H\)-invariants when this restriction is the quotient Laplacian.

### 6.1. The algebra of joint highest functions

On \(Y=\prod_{j=0}^s G_j\) encode a pure tensor \(C_0\otimes\cdots\otimes C_{s-1}\otimes w\) in (NH9)'s multiplicity space by the function
\[
       h(y)=\left(\prod_{j<s}
              \ell_j\pi_j(y_j) C_j v_{j+1}\right)
                          \ell_s\pi_s(y_s)w .                    \tag{NH10}
\]
Here each \(\ell_j\) is a unit highest covector and \(v_{j+1}\) a unit highest vector of \(V_{j+1}\). Extend linearly. This gives an injection, with function norm equal to the tensor norm divided by \(\prod_j\sqrt{\dim V_j}\), by Schur orthogonality and isometry of the map \(C_j\mapsto C_jv_{j+1}\) in the normalized intertwiner norm.

Call the image \(\mathcal F_{\boldsymbol\lambda}\). These spaces form a graded algebra under pointwise multiplication:
\[
       \mathcal F_{\boldsymbol\lambda}\mathcal F_{\boldsymbol\mu}
                      \subset\mathcal F_{\boldsymbol\lambda+\boldsymbol\mu}.
\]
Indeed the left covector at each level is highest of its full group and the right vector highest of the next subgroup, with the terminal vector \(H\)-fixed. Products have the sum weights and are still highest by the product rule. Conversely, by Peter–Weyl and restriction, the representative functions with those left and right highest conditions and terminal invariance are exactly the indicated spaces. The right weight at each intermediate level is the dual transform of the next left weight, which respects addition. Nonzero analytic functions on connected \(Y\) have nonzero product.

Let \(r\) be the rank of the lattice generated by the occurring lists and \(b\) the number of active roots at the **top** level, as in §1. Form all ratios \(h/h'\) of nonzero functions in the same graded space, defined off their denominators. Let \(c\) be the largest number of such ratios with complex-linearly independent differentials at some point of \(Y\), using the complexified tangent. Choose \(c\) such ratios \(R_1,\ldots,R_c\). We claim
\[
                                 r+b+c\le d .                    \tag{NH11}
\]

To see this, the \(R_i\) are algebraically independent by the complex inverse function theorem on a transverse disk. With a common denominator obtained by multiplying their denominators one has \(R_i=h_i/h_0\), with all \(h_i\) in one fixed degree \(\boldsymbol\beta\). For \(c=0\) take \(h_0=1\). Choose \(r\) independent lists \(\boldsymbol\gamma_j\) spanning the label space and nonzero \(f_j\) at those degrees. For large positive integer \(n\) the distinct lists
\[
             n\boldsymbol\beta+\sum_j k_j\boldsymbol\gamma_j,
                    \qquad n\le k_j\le 2n
\]
each have multiplicity at least \(\binom{n+c}{c}\). Independent elements are
\(
  h_0^n R^a \prod_j f_j^{k_j}
\)
for \(|a|\le n\), actual representative functions by cancellation. Their top representations have dimensions at least a constant times \(n^b\) by the Weyl dimension formula: every active positive coroot pairs positively with at least one of the chosen top components. The entire list of spaces lies below energy \(C n^2\) for the normal homogeneous Laplacian. Weyl counting on \(G/H\) now gives (NH11).

### 6.2. Differentiation across a joint slice

Choose a common real point \(y_0\) where \(dR\) has rank \(c\) and all chosen numerators, denominators and \(f_j\) are nonzero. This is possible by analyticity. The ratios are killed by all left Borel infinitesimal actions, by equality of the characters. Choose \(c\) left negative root directions on the product in which the derivative matrix is invertible. Use these directions to form the polynomial slice \(y(z)\) as in (NH3). On a fixed complex neighborhood of \(y_0\), use \(R=(R_1,\ldots,R_c)\) as the first \(c\) local coordinates, so the slice maps biholomorphically onto an open neighborhood in the \(R\)-variables after shrinking. When \(c=0\) the slice is a point.

For each occurring list write \(\boldsymbol\lambda=\sum_j a_j\boldsymbol\gamma_j\) with rational \(a_j\). These coefficients are \(O(2+|\lambda_0|)\), since restriction bounds all intermediate weights by a constant times \(2+|\lambda_0|\). Choose local logarithms of the nonvanishing \(f_j\). For every vector field \(Z\) in the kernel of \(dR\) and every \(h\in\mathcal F_{\boldsymbol\lambda}\),
\[
                    Zh=h\sum_j a_j\,\frac{Z f_j}{f_j}.           \tag{NH12}
\]
Indeed clear the denominators of the \(a_j\) by a positive integer \(M\). The ratio \(h^M\prod f_j^{-M a_j}\) is a ratio of two actual homogeneous elements of the same degree, moving the negative exponents to the denominator. Its differential vanishes on \(\ker dR\) by maximality of \(c\). This holds holomorphically near \(y_0\), since the corresponding minors vanish on the real form and hence on its local complexification. Logarithmic differentiation gives (NH12) off the zero set of \(h\) and continuity gives it everywhere, with \(h=0\) trivial.

Consequently \(h\exp(-\sum_j a_j\log f_j)\) depends locally only on \(R\), on a fixed product-coordinate neighborhood with connected fibers. Its restriction to the transverse slice determines it there. This proves injectivity of restriction, and bounds the supremum on a fixed ambient patch by \(e^{C(2+|\lambda_0|)}\) times the supremum on a fixed small slice neighborhood. The bounds of §3 therefore hold with \(R\) in the growth bound there replaced by \(2+|\lambda_0|\), using trigonometric interpolation on the product \(Y\) and the norm identity of (NH10).

Here is why the derivative assertion of §2 still holds, although (NH12) now uses variable coefficients. In a fixed frame of infinitesimal left actions the entries of \(dR\) are rational functions of representative functions because the latter are closed under these derivatives. Solve for a basis of the kernel using the selected invertible minor. This gives vector fields \(Z\) with rational coefficients on the ambient neighborhood. Their values along the slice, together with the slice tangent vectors, form a basis. Decomposition in this basis along the slice is rational in \(z\), since representative functions restrict to polynomials there and the left-action coordinates of slice tangents are polynomial by ad-nilpotence.

For a word of \(k\) left-action derivatives, decompose its outermost direction in this basis along the slice. The tangential terms differentiate the restriction of a shorter word. Commute each remaining \(Z\) through the shorter word. Brackets with a frame generator have rational coefficients, differentiating those coefficients keeps them rational, and applying (NH12) at the end leaves words of length at most \(k-1\) with rational coefficients. All these rational functions have fixed denominators nonzero at \(y_0\) for a fixed bound on \(k\); their dependence on the \(a_j\) is polynomial. Restrict them to the slice and take the product of the finitely many required denominators as \(f(z)\) in §2. This gives the same finite-shift calculus (NH4)–(NH5) and conditioning (NH6) for the joint spaces.

### 6.3. Couplings and realization

For a small mark, expand its multiplicity tensor in a fixed finite sum of pure tensors as in (NH10). Under multiplication, at each level resolve the tensor product into irreducibles via isometric embeddings \(J_j:V'_j\to V_j\otimes W_j\), with \(W_j\) the small representation at that level. The map on the local intertwiner at level \(j<s\) is
\[
                   C_j\longmapsto J_j^*(C_j\otimes D_j)J_{j+1},
                                                                    \tag{NH13}
\]
and the terminal map is \(w\mapsto J_s^*(w\otimes v)\). This follows by inserting the resolution of the identity from the \(J_{j+1}\) between successive intertwiners. The number of terms and normalization factors are polynomially bounded in \(2+|\lambda_0|\).

By the bounded-lowering-depth argument in [SF1](review-sumrank.md), each output function of (NH13) is a bounded-order differential expression in the original local function times fixed small coefficients. Indeed the first leg of the coupled highest covector has bounded lowering depth, as in §4. The same applies to the first leg of \(J_{j+1}v'_{j+1}\) relative to \(v_{j+1}\). The latter lowerings transfer to right derivatives by the intertwining relation of \(C_j\). Right-action derivatives on \(Y\) are linear combinations of left-action derivatives with representative coefficients from the adjoint representation. The finite-depth expansions have polynomial cost by [LC §2.1](Lie2.md). Apply these differential operators in separate variables on \(Y\) and extend linearly over (NH10). The joint derivative argument now gives (NH7) for the whole encoded multiplicity tensor. The adjoint couplings have the same form by moving both small legs across (NH13) using the dual embeddings of §4, with at most dimension ratios from the normalized intertwiner inner products. Thus (NH8) holds as well.

On the top dual factor use exactly the active monomials from §5. List shifts are bounded separately at each level by tensoring with the small types and their duals. There are \(r+b+c\le d\) coordinates by (NH11). All coefficient estimates are subexponential in energy by the comparison with the normal Casimir. The assumed scalar action on (NH9) gives energy-preserving synthesis and right inverse. Realification, PB1, finite descent and the lower bound are exactly as in §5. This proves JC. \(\square\)

**Consequence for partial flags.** On \(U(N)/\prod_j U(n_j)\) any allowable hierarchy of [FLG](review-sumrank.md) gives the subgroup-chain metric described in its sufficiency proof. Choose the successive block subgroups by splitting one node at a time, ending at the specified block subgroup itself. Each Casimir is scalar on its recorded type, and the central terms at each level are given by the corresponding characters. The quotient Laplacian is therefore scalar on (NH9). We conclude that **every finite case has minimum \(N^2-\sum_j n_j^2\)** in both placement comparisons under FLG's rank hypothesis, including the stated further finite quotients. The two forbidden color patterns still imply infinite minimum by FLG.
