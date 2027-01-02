# Triaxial check, coupled spins and compact group branching

The finite-quotient and spectral arguments in [TR](triaxial.md) and [LA](review-axes.md) work under their stated band hypotheses. The upper bound extends to a hierarchy of coupled spins and to compact groups with multiplicity-free branching chains. These extensions attain the manifold dimension. The last part gives an obstruction on groups not required to have any particular branching rule.

## 1. Independent checks

**Scale, sign and limiting law in TR.** For \(J_i=-\mathrm i X_i\) one has \([J_1,J_2]=-2\mathrm iJ_3\) and its cyclic variants. With \(Q_i=J_i/l\), \(H=\sum a_iQ_i^2\), the first generator of \(\mathrm i l[H,\cdot]\) is \(2(c-b)(Q_2Q_3+Q_3Q_2)\). Thus the sign of \(D\) in TR is correct. Iteration by the product rule before taking commutative symbols is important: an \(O(1/l)\) error in an unrestricted operator cannot simply be iterated through that commutator. The coherent top vector for \(n\cdot Q\) has total squared displacement \(1+2/l-2+1=2/l\); this proves existence of eigenvalues tending to each chosen regular energy without selecting a parity beforehand.

On the joint level surface, put \(u=b-e+(c-b)z^2\), \(v=e-a-(c-a)z^2\). Then \(x^2=u/(b-a)\), \(y^2=v/(b-a)\), \((Dz)^2=16uv\), and \(D^2z=16z((c-b)v-(c-a)u)\). This last expression is \(F'/2\) everywhere on that surface, including the turning points. For \(a<e<b<c\), \(u>0\) and \(v\) has two simple roots. The positivity test with \(g(Q_3)v_l\) confines the limit to the closed allowed interval. Testing \(g(z)Dz\) gives exactly the distributional equation in (TR6). Interior density \(1/\sqrt F\) is integrable and already accounts for that equation without boundary terms, so separate endpoint atoms vanish by testing the two endpoint values. The leading coefficient in the even derivative recursion is multiplied by \(-16(c-b)(c-a)r(r+1)\) on degree \(r>0\). Consequently every fixed finite initial Gram determinant has positive limit. This argument requires no rate in the number of resolved output energies.

**Exactness in one copy.** The coefficient of the two-step ladder terms is \((a-b)/4\). Both \(J_3\) and each numerical projection of \(L\) preserve the chosen chain. The initial energy line is simple *within* that chain. The scaled list and its formal reverse therefore give the required scalar return even at coincidences on other chains or degrees. The real and imaginary parts of the resulting identity are valid for the same list on the real space. The four-coordinate commutator cancels its scalar term and has derivative coefficient \(-2c\). Three positive-time slots suffice after merging adjacent spectral functions. Exact synthesis on the finite intermediate degrees applies to the formally reversed list as well. It is only the action of the ideal derivative, rather than each term in its synthesis, that must preserve the copy.

**Quotients and activation.** For the orbit tensor embedding the differential has constant rank by right equivariance; the finite free quotient is immersive by injectivity and the constant rank theorem. The pullback volume is a constant multiple of Haar volume. Thus the Gram determinant in a left-invariant frame of fixed Haar volume is constant, even when its individual entries vary. The adjugate calculation in TR4 and the full inverse cometric in LA4 give polynomial multipliers. The quotient subspace at torus frequencies annihilating the finite torus projection is exactly the space fixed by the projected sphere group. For several active factors it suffices to use vectors invariant under the individual projections. Products of those vectors always descend, even if the finite group is not a product. Arbitrarily large even spin degrees occur by adjoining the antipodal element to each projected group and using harmonic completeness.

In LA4 the transverse activation's furthest component after \(k\) powers takes exactly \(k\) outward steps. Neither the diagonal terms nor an arbitrary auxiliary Hamiltonian can enter that component. For the return, multiplication by the conjugate of a degree-\(d\) auxiliary vector produces only degrees through \(2d\) on the auxiliary factor. The displayed polynomial in the recovered individual Casimir therefore takes its exact partial inner product against that vector. The final energy projection acts on the resulting original block, which avoids any collision with other copies. For the two-neighbor switch, the auxiliary vector is an eigenvector of its own Hamiltonian after the earlier transverse exclusions. No two auxiliaries are active together. The arguments for arbitrary reversible tails use an extra positive-step projection before the squared-distance comparison as in [L §1](axes.md). Concentration is required for the corresponding directed statements.

The quotient upper bound for a noncyclic finite subgroup uses [descent](descent.md), not an assumption that individual weight eigenvectors descend. For the stronger separating-band claim on the cover, a product space of bounded mark degree is invariant under the left translations, hence under the opposite Casimirs and the torus generators. The finite-block projection argument of LA3 is valid. It does not automatically give that stronger claim on a general left quotient.

## 2. A sharp upper bound for a forest of coupled spins

Let \(G=SU(2)^p\times\mathbb T^q\). Choose a rooted forest with the \(p\) spin factors as leaves. Equivalently prescribe a family of nested or disjoint subsets and include the singletons and component roots. Rotate the spin frames independently once. At each node \(S\) write \(J_S=\sum_{i\in S}J_i\) for the diagonal spin in those frames. At each root \(R\) fix a unit axis \(v_R\). Let the nonnegative Laplacian be
\[
       L=\sum_S a_S J_S^2+
          B\big((v_R\cdot J_R)_R,D_1,\ldots,D_q\big),            \tag{CT1}
\]
where \(B\) is a real quadratic form and the **total** cometric is positive definite. Coefficients may vanish or have either sign subject to that condition. The root weights and torus frequencies commute. All displayed fields have zero Haar divergence.

**Theorem CT.** Every complete finite band of (CT1) has a directed (C12) realization in \(3p+q\) coordinates. Both concentrated directed minima equal \(3p+q\) for every separating band on the cover and for every sufficiently high complete band on any finite left quotient. The same minimum holds on any finite free isometric quotient once a complete band has full differential rank somewhere.

**Proof.** Refine the forest to binary trees, assigning coefficient zero to all added nodes. In a fixed product of harmonic degrees \(l_i\), the Peter–Weyl decomposition has one copy of each tensor product of spin spaces on the acting side for each choice of opposite weights \(w_i\). At a binary node join the two child representations of degrees \(a,b\) under the diagonal spin. The available degrees are
\[
                    |a-b|,\ |a-b|+2,\ldots,a+b
\]
each once. Indeed the product of the two weight characters \(\sum_{r=0}^a z^{a-2r}\) and \(\sum_{s=0}^b z^{b-2s}\) is precisely the sum of the indicated characters, by counting terms at each power. Orthogonal decomposition and the weight ladder give the rule. Iterating gives a single line for each choice of all internal degrees \(l_S\) and one weight \(u_R\) at each root along \(v_R\), together with the leaf and opposite labels and the torus frequency \(k\). Its energy is
\[
          \sum_S a_S l_S(l_S+2)+ B((u_R)_R,k).
\]
Thus for \(c\) components the number of coordinates is
\[
            p+p+(p-c)+c+q=3p+q.                                 \tag{CT2}
\]
An isolated leaf is also a root and requires no internal label.

Multiplication by a fixed band function shifts **every** internal degree by a bounded amount. In fact the finite band lies in finitely many product harmonic and torus blocks by the lower ellipticity bound relative to the product round metric. Its orbit under the diagonal subgroup at any node lies in a fixed finite-dimensional representation. A basis vector of label \(l_S\) belongs to the isotypic space of degree \(l_S\) there. Multiplication is equivariant for that subgroup. The same character rule gives \(|l'_S-l_S|\le L_S\), with \(L_S\) the largest degree in the mark orbit at that node. This test applies separately at every node even when the subgroups do not commute. The leaf degree bound follows likewise. Opposite and root weights and torus frequencies shift by bounded amounts by additivity of weights.

Complex conjugation reverses the signed weights and leaves the degree labels unchanged. Since every full label is a line, pair conjugates into two real normalized modes, taking a real generator for a fixed line. Folding signed labels by absolute value produces bounded fibers and bounded displacement for every nonzero real matrix entry. [Spectral locality](realization.md) now supplies the upper bound on the cover, and [descent](descent.md) supplies it on the quotient.

The coordinate-count lower bound follows by the [AC chart argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). A separating finite-dimensional smooth map has full differential rank somewhere, by the constant rank theorem at a point of maximal rank. The orbit tensor embedding in LA1 supplies such a band for every finite left quotient. This proves CT. \(\square\)

## 3. Generic nonexistence on every compact connected nonabelian Lie group

Fix an invariant Euclidean inner product on the Lie algebra \(\mathfrak g\) of a compact connected group \(G\), obtained by averaging. Describe a left-invariant cometric by a positive symmetric operator \(A\) on \(\mathfrak g\). Use the mixed-time, bounded-mark, concentrated setting of [SR](sumrank.md), which includes the complete directed cutoff model.

**Theorem CG.** If \(G\) is nonabelian, there is a countable union of proper real algebraic subsets of the space of symmetric \(A\), depending only on the Lie algebra and the fixed inner product, outside which no such finite placement exists on \(G\) or on **any finite free isometric quotient**, for any finite complete band whose gradient algebra has full differential rank somewhere. This includes every separating complete band. Thus the admissible cometrics have measure zero and are meagre. The same exclusion holds individually for any \(A\) preserving a three-dimensional simple subalgebra on which it has three distinct eigenvalues.

**Recovering spatial velocity.** Suppose a placement exists. By [SR §5](sumrank.md), every gradient expression restricts to a finite trigonometric sum along every geodesic. Lift \(d=\dim G\) expressions with independent differentials at some point to \(G\). They are finite spectral sums: products and gradient expressions on the constant have this property by SR §3–4, and a local isometric covering intertwines Laplacians. Every left translate has the same geodesic property because the covering projects every geodesic and left translation is an isometry upstairs. The span of the left translates is finite dimensional since the Laplacian commutes with left translations and the eigenspaces are finite dimensional.

Using a real orthonormal basis of this span form an evaluation map \(F:G\to\mathbb R^N\). It satisfies \(F(ag)=\rho(a)F(g)\) for an orthogonal representation \(\rho\), and is immersive everywhere by transitivity. Let \(e_1,\ldots,e_d\) be the fixed orthonormal Lie algebra basis. The columns of
\[
                   U(g)=\big(d\rho(e_j)F(g)\big)_{j=1}^d
\]
are the derivatives along \(\exp(te_j)g\). The Gram determinant \(\det U^*U\) is constant and positive, since \(U(ag)=\rho(a)U(g)\operatorname{Ad}_{a^{-1}}\) and both exterior actions are orthogonal. Along a geodesic \(g(t)\) the components of its spatial velocity are
\[
             \dot g\,g^{-1}=(U^*U)^{-1}U^*\frac{dF}{dt}.          \tag{CG1}
\]
Every entry on the right is a polynomial in \(F,\dot F\) divided by a nonzero constant. It follows that the squared bi-invariant speed of every geodesic is a finite trigonometric sum. No matrix coefficient used to recover it needs to descend to the quotient.

**A polynomial scalar test.** Write \(g^{-1}\dot g=Ap\) in body coordinates. The momentum satisfies
\[
                   \dot p=[p,Ap],\qquad s_A(t)=|Ap(t)|^2.         \tag{CG2}
\]
Indeed the conserved quantities of left translations pair the velocity with fields tangent to \(\exp(tX)g\), giving constant \(\operatorname{Ad}_g p\). Differentiating gives the stated sign. Ad-invariance identifies \(s_A\) with the squared speed from (CG1). This is the speed for the **fixed bi-invariant** inner product, which need not be the conserved speed for the chosen metric. For any fixed initial \(p_0\), every derivative of \(s_A\) at zero is polynomial in \(A\), by iterating the polynomial vector field of (CG2) on \(|Ap|^2\).

There is a three-dimensional cross-product subalgebra in every such \(\mathfrak g\). Choose unit \(e_1,e_2\) maximizing \(|[e_1,e_2]|=\kappa>0\); they are orthogonal by maximality. Put \(e_3=[e_1,e_2]/\kappa\). Ad-invariance makes this an orthonormal triple and gives \(\langle[e_2,e_3],e_1\rangle=\kappa\). By maximality the bracket is exactly \(\kappa e_1\), and similarly \([e_3,e_1]=\kappa e_2\). More generally this form holds in any three-dimensional simple subalgebra after choosing its orientation.

Choose \(A\) preserving this subalgebra with eigenvalues \(a<b<c\) in the indicated axes. Write \(\alpha=b-a,\ \beta=c-b\). At unit momentum and energy \(\langle p,Ap\rangle=b\), use the initial vector
\[
           p_0=(\sqrt{\beta/(\alpha+\beta)},\,0,\,
                              \sqrt{\alpha/(\alpha+\beta)}).
\]
The solution of (CG2) stays in the subalgebra. With \(p=(x,y,z)\) it has \(z=\sqrt{\alpha/\beta}\,x\) and \(\dot y=-\kappa\sqrt{\alpha\beta}(1-y^2)\), as is also verified by substitution. Hence
\[
             s_A(t)=b^2+\alpha\beta\,
                           \operatorname{sech}^2(\kappa\sqrt{\alpha\beta}\,t).
                                                                    \tag{CG3}
\]
It is nonconstant and tends to a constant at \(+\infty\). A finite real-frequency sum with a limit is constant by averaging against each nonzero frequency. This already gives the individual exclusion.

For the generic assertion fix one triple, one such positive \(A_*\) and the corresponding \(p_0\) once and for all. The infinite Hankel matrix
\[
                  \big(s_A^{(i+j)}(0)\big)_{i,j\ge0}
\]
has finite rank for every admissible \(A\). At the witness \(A_*\) it has infinite rank. Indeed finite rank gives a nonzero constant-coefficient linear combination of derivatives of \(s_{A_*}\) with every derivative zero at zero. Real analyticity of (CG3) gives a constant-coefficient differential equation on the whole line. A solution bounded at both ends is a finite trigonometric sum by the exponential-polynomial solution formula, contradicting (CG3). For every \(k\) select a size-\((k+1)\) minor nonzero at \(A_*\). Its determinant is a polynomial in \(A\) and vanishes whenever the Hankel rank is at most \(k\). Their countable union of zero sets proves CG. In particular the exceptional set is independent of the finite quotient and of the measured band. \(\square\)

For the triaxial case of TR, CG gives a second obstruction, now for every full-rank band on a finite isometric quotient. The original single-chain construction has the separate advantage of explicit local selectors and reversible-tail exclusions. The speed test is necessary only: a constant \(s_A\) on a trajectory need not force the full position signal to have finite Fourier content.

## 4. Sharp positive classes from compact group branching

Use the standard subgroup chains
\[
\begin{aligned}
 U(N)&\supset U(N-1)\supset\cdots\supset U(1),\\
 SU(N)&\supset U(N-1)\supset\cdots\supset U(1),\\
 SO(N)&\supset SO(N-1)\supset\cdots\supset SO(2).
\end{aligned}
\]
Allow the spin cover of the third chain as well. For the second chain embed \(U(N-1)\) by \(A\mapsto\operatorname{diag}(A,\det(A)^{-1})\). The branching facts used below are the ordinary multiplicity-free restrictions for the general linear and orthogonal Lie algebras, including the interlacing inequalities, as in [Molev, §§2 and 4](https://arxiv.org/pdf/math/0211289). For the special unitary step extend an irreducible to \(U(N)\) with highest weight \(\lambda_N=0\). Under the indicated subgroup the ordinary \(U(N-1)\) row \(\mu\) changes to
\[
           \mu-(|\lambda|-|\mu|)\mathbf 1,
                \qquad |\lambda|=\sum_i\lambda_i .
\]
This map of rows is injective by summing entries. Thus that restriction remains multiplicity free.

Consider products of these groups and a torus. In the acting side of each chain take arbitrary linear combinations of invariant quadratic Casimirs of the successive subgroups and arbitrary quadratic forms in the infinitesimal central directions of all chain levels and torus directions, allowing cross terms between those directions. Assume the total cometric is positive definite. One may also take a product with the coupled-spin forests of CT, allowing their root weights in that common quadratic form.

**Theorem CB.** For these left-invariant metrics every complete finite band admits directed placement in the dimension of the group. This dimension is minimal for every full-rank band on the cover or any finite free isometric quotient, in both concentrated senses of [realization](realization.md).

**Proof.** By the [Peter–Weyl decomposition and highest weight theory](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/resources/lecture-notes/), on one factor record the top highest weight and the two chains of successively restricted labels on the representation and dual sides. These are orthogonal lines by multiplicity-free restriction down to a circle. Each subgroup Casimir acts as a scalar on its isotypic components, as does its center. The chosen Laplacian is therefore diagonal in this basis. A fixed band lies in finitely many top blocks by form comparison with a bi-invariant Laplacian.

To verify locality, consider any subgroup level on either side. A basis function with label \(\lambda\) lies in a sum of copies of that type for the subgroup. Multiplying by a measured function can only produce types \(\nu\) contained in \(\lambda\otimes W\), with \(W\) in a fixed finite list of irreducible types at this level. The difference \(\nu-\lambda\) is bounded in weight coordinates. Indeed \(\nu\) is a weight of that tensor product, so \(\nu-\lambda\) is bounded above in each simple-root coordinate of the semisimple part by the maximum over weights of \(W\); weights of \(\lambda\) differ from its highest weight by subtracting nonnegative combinations of simple roots. Tensor duality places \(\lambda\) in \(\nu\otimes W^*\), giving the lower bound. Central weights add exactly. The label displacement is therefore bounded simultaneously at every recorded level. This proof requires no formulas for coupling coefficients.

Write \(r_j\) for the rank of the group at level \(j\), with rank zero for missing levels. There are \(r_N+2\sum_{j<N}r_j\) coordinates. These counts are
\[
        N^2,\qquad N^2-1,\qquad
        \lfloor N/2\rfloor+2\sum_{j=2}^{N-1}\lfloor j/2\rfloor
                     =N(N-1)/2
\]
respectively. Use conventional integral weights, doubling half-integral orthogonal labels. At a general linear level duality negates and reverses the row. At the special unitary top use Dynkin coordinates, on which duality reverses the row. At an orthogonal level duality preserves the row up to signs in the conventional coordinates. Replacing each row by its sorted absolute entries is invariant under duality, has bounded fibers, and does not increase the sup distance. As in CT this gives real modes and a bounded-fiber grid of the stated dimension. Product and torus labels concatenate. Spectral locality, descent and the chart lower bound prove CB. \(\square\)

This argument uses multiplicity-free chains. In particular it does not infer a symplectic chain result from the existence of a basis called a Gelfand–Tsetlin basis: the ordinary restrictions \(\mathfrak{sp}_{2j}\downarrow\mathfrak{sp}_{2j-2}\) have multiplicities.

## 5. A dimension drop on Stiefel manifolds

For \(G_j=U(j)\) or \(SO(j)\), take \(1\le k<N\) and the standard inclusion \(G_k\subset G_N\). On \(G_k\backslash G_N\) take the normal homogeneous metric induced by the standard bi-invariant metric. Every complete finite band admits placement in **exactly the available upper dimension**
\[
                   d=\dim G_N-\dim G_k ,
\]
with equality of the minima to \(d\) whenever the band has full differential rank somewhere. This remains true after any finite free isometric quotient. In particular the coordinates of the last \(N-k\) rows of the group matrix embed the first quotient: two frames determine the same coset exactly when their remaining rows differ by \(G_k\), and the orbit map is immersive on the quotient. These coordinates are finite sums of matrix coefficients, so sufficiently high complete bands have full rank.

The bi-invariant metric makes the fibers totally geodesic, hence heat downstairs is the restriction to left \(G_k\)-invariants. Equivalently, in an orthonormal frame lifted from the base with vertical completion, the vertical trace of the Hessian of a lifted function is zero by total geodesy, and the horizontal trace is the lifted base Laplacian. In the branching labels one side has trivial type at level \(k\). Its lower rows are all zero. Removing further forced zeros by interlacing saves precisely the additional coordinates needed to attain \(d\), improving on applying the general descent theorem directly.

For \(U(j)\), the row of length \(j\ge k\) on this side has at least \((2k-j)_+\) prescribed central zeros. This follows by moving upwards from the trivial row: a consecutive block of zeros forces a block one shorter in the next row. At the top the dual row on the other side has the same central zeros; interlacing downwards shortens the block by one again at each step. Put \(a=(2k-N)_+\). The number of deleted entries is
\[
     \sum_{j=1}^{k-1}j+\sum_{j=k}^N(2k-j)_+
                              +a(a-1)/2=k^2 .
\]
For orthogonal rows of length \(r_j=\lfloor j/2\rfloor\), the ordered absolute values interlace. Above level \(k\) the first side has at most \(j-k\) nonzero entries, since moving up can add at most one. On the other side moving down can never increase their number, so at most \(N-k\) entries may be nonzero. The number of deletions is
\[
     \sum_{j<k} r_j+\sum_{j=k}^{N}(r_j-j+k)_+
                    +\sum_{j<N}(r_j-N+k)_+= k(k-1)/2 .
\]
For the last identity, at \(N=k\) the expression is \(2\sum_{j<k}r_j+r_k\). On increasing \(N\) by one, the added contributions are \((r_{N+1}-N-1+k)_+\) and \((r_N-N-1+k)_+\). The loss in the old last sum is the number of \(j<N\) with \(r_j\ge N+1-k\), namely \((2k-N-2)_+\), equal to the two added terms.

These zero positions are fixed across the invariant basis. In the unitary case duality preserves the central interval of prescribed positions, and in the orthogonal case it preserves the trailing interval. Delete the prescribed positions **before** sorting absolute entries for the real folding. Bounded fibers and bounded shifts survive. The locality and dimension arguments of CB finish the proof.

## 6. Fourier lifting through a finite stabilizer

**Theorem FL.** Let \(G\) be a compact connected Lie group, \(F:G\to\mathbb R^s\) an immersion satisfying \(F(ag)=\rho(a)F(g)\) for an orthogonal representation, and \(g(t)\) a continuous path. If \(F(g(t))\) is a finite trigonometric sum, then so is every finite-dimensional matrix coefficient of \(g(t)\). All resulting frequencies belong to the group generated by the original frequencies divided by a single fixed integer depending only on the stabilizer of \(F(1)\).

Consequently, under the finite-placement hypotheses of CG, every matrix coefficient of every lifted geodesic on \(G\) has finite trigonometric content. For a fixed coefficient the number of terms can be taken uniform over all geodesics by [SV §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md), applied to the real and imaginary parts. This holds even if the measured functions on the quotient did not separate points.

**Proof.** Put \(\Sigma=\operatorname{Stab}_G F(1)\). The immersion implies zero-dimensional stabilizer, hence \(\Sigma\) is finite. Its right cosets are the fibers, and \(F:G\to F(G)\) is a finite covering onto the embedded compact orbit.

Every right-\(\Sigma\)-invariant representative function on \(G\) is a polynomial in the coordinates of \(F\). A representative function means a finite complex linear combination of matrix coefficients. The polynomials are uniformly dense in \(C(G/\Sigma)\) by separation, and each bounded-degree polynomial subspace is finite dimensional and invariant under left translation. The orthogonal projection onto a finite list of left isotypic components preserves each such subspace by unitary decomposition. The full target of this projection on \(L^2(G/\Sigma)\) is finite dimensional by Peter–Weyl on \(G\). The projected polynomial span is therefore onto by density. Apply this to the finite types of the specified function.

Choose a \(\mathbb Z\)-basis \(\omega_1,\ldots,\omega_l\) of the additive group of the original frequencies. Then \(F(g(t))=H(t\omega)\) with \(H\) a trigonometric polynomial on the standard \(l\)-torus. The line \(t\omega\) is dense, since no nonzero integer character is constant on it. Thus \(H\) takes values in \(F(G)\). The constant case is immediate by discrete fibers. For \(M=|\Sigma|!\), the map \(H(M\theta)\) lifts to a smooth map \(b:\mathbb T^l\to G\) with \(b(0)=g(0)\). Monodromy permutes at most \(|\Sigma|\) sheets and precomposition multiplies every fundamental loop by \(M\). Path-lifting uniqueness gives \(g(t)=b(t\omega/M)\).

Fix a finite-dimensional unitary representation \(\pi\) and a matrix entry \(u(\theta)\) of \(\pi(b(\theta))\). In each variable separately with the others fixed and real, (CG1) applied to the curve \(b\) gives a trigonometric polynomial for \((\partial_j b)b^{-1}\), using \(F(b)=H(M\theta)\) and the constant Gram determinant. Thus \(\pi(b)\) solves a linear system with entire coefficients in the complexified variable \(\theta_j\), by left multiplication by \(d\pi((\partial_j b)b^{-1})\). It extends to an entire periodic solution in that variable. Entire extension follows by iterating the integral equation on each disk and periodicity follows from the identity on the real line.

Entire periodicity alone would allow infinitely many modes. For each entry \(\pi_{ab}\), the monic polynomial
\[
                  \prod_{\sigma\in\Sigma}
                           (z-\pi_{ab}(g\sigma))
\]
has right-invariant representative coefficients, hence polynomial coefficients in \(F(g)\). Substituting \(g=b(\theta)\) gives a monic equation for \(u(\theta)\) whose coefficients have fixed finite Fourier support. It holds on the entire complex line in each variable by analytic continuation. The elementary monic root bound gives
\[
                   |u(\theta+\mathrm i y e_j)|\le C e^{D|y|}
\]
with \(D\) independent of the other real variables. Shift the contour for the \(n\)-th one-variable Fourier coefficient towards \(-\mathrm i\infty\) for \(n>D\) or \(+\mathrm i\infty\) for \(n<-D\). Periodicity cancels the vertical sides and the coefficient vanishes. Doing this in each coordinate confines the joint coefficients to a finite box. Restricting to \(t\omega/M\) proves FL. \(\square\)
