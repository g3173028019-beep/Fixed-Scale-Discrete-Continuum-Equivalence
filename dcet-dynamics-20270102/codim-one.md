# One invisible direction does not permit a cyclic heat ambiguity

**Results.** CO in §§1–5 works across singular fibers and continuous observations. CT in §6 uses three-point evaluation of vertical brackets on two-dimensional fibers. Section 7 audits [the five-dimensional examples](small-dual.md). In §§8–9 the classification CS of positive Fourier-dual ternary sextics gives a nonround projective obstruction, including an exceptional three-conic family which is an actual Fourier pair but fails the metric determinant test. CN in §10 and CR in §11 rule out cyclic ambiguity in dimension four with full projective or even just full rotation transport on the indicated two-dimensional fibers. No universal dimension-four exclusion is claimed.

## 1. The obstruction

Throughout, ordinary heat uses probability volume on closed connected smooth Riemannian manifolds, and \(F\) is a continuous tuple of probability letters. The word space is called cyclic here when it is the entire real \(L^2\) space, as in [T](transplant.md). Use all stationary words at one positive tick, in common units. Let \(p:M\to Z\) be the coarsest marked submetry of [QW](quotient.md), with \(d=\dim M\) and \(r=\dim_H Z\).

**Theorem CO.** Suppose the reference realization \(M\) is cyclic and
\[
                               r\ge d-1.
\]
Every equal-dimensional smooth competitor with the same law admits a unique marked finite Riemannian covering onto \(M\), even if the competitor is not cyclic. Conversely every such covering gives the law. The reference has least smooth dimension, is the unique least-volume representative in that dimension, and is the only cyclic smooth realization in any dimension, up to marked isometry.

In particular a nonisometric pair of cyclic four-dimensional ordinary heat realizations must have \(r\le2\). For smooth likelihoods even **one** patch with three independent gradient expressions excludes such ambiguity. Indeed the gradient expressions are \(p\)-basic by the ball identity of QD, and a smooth basic tuple of rank three on a patch forces \(r\ge3\). One can use the regular base charts below, or map \(Z\) by the three descended Lipschitz functions whose joint image contains an open set.

There is no requirement that the fibers be connected, or even manifolds over exceptional values. No choice of fiber coordinates or orientation is part of the data. The argument uses a relation of high-frequency supports in operator norm. In one vertical dimension, a single vertical direction supplies all the missing covectors. At two vertical dimensions this fails, as seen geometrically in [SD](small-dual.md).

## 2. The high-frequency relation

Let \(A:L^2(M)\to L^2(N)\) be a real linear isometry intertwining the two heat operators and extended complex linearly. Suppose there are submetries \(p:M\to Z,\ q:N\to Z\) to the same compact metric space and that
\[
                       A M_{u\circ p}=M_{u\circ q} A
                            \qquad(u\in C(Z)).
                                                                    \tag{CO1}
\]
The word isometry of a cyclic reference satisfies precisely these hypotheses by QW, because its domain is the entire \(L^2(M)\). The range may be proper. Write \(L=-\Delta\) on each manifold. Spectral calculus gives \(A\psi(L_M)=\psi(L_N)A\) for bounded Borel \(\psi\).

For two cotangent points \(\lambda=(x,\xi)\in T^*M\) and \(\mu=(y,\eta)\in T^*N\), write \(\lambda\sim\mu\) if in every pair of their open neighborhoods there are smooth compactly supported symbols \(a,b\) supported respectively there, with
\[
                \limsup_{h\downarrow0}
                    \|\operatorname{Op}_h(b) A\operatorname{Op}_h(a)\|>0
                                                                    \tag{CO2}
\]
in \(L^2\) operator norm. This relation is closed by definition. Use a fixed local semiclassical quantization patched by a partition of unity. Changes within the principal symbol calculus of these compact symbols cost \(O(h)\) in norm. The symbol calculus and compact-time Egorov theorem used here are those of [Dyatlov, §§2.1–2.3](https://math.mit.edu/~dyatlov/files/2016/qenotes.pdf#page=6).

**Lemma CO1.** The relation has the following properties.

1. Each \((x,\xi)\) has a partner. Related points have \(p(x)=q(y)\) and \(|\xi|_M=|\eta|_N\).
2. The relation is invariant under simultaneous real scaling of the covectors, and simultaneous geodesic flow for all times, with Hamiltonian \(|\xi|^2/2\).
3. It is invariant under adding \((d(u\circ p)_x,d(u\circ q)_y)\) to the covectors for every real \(u\) for which both lifts are \(C^1\).

**Proof of 1.** If base values differ, two disjoint base cutoffs equal to one on the projected supports of sufficiently small symbol boxes give zero by (CO1). On each side the cutoff can be inserted up to \(o(1)\) by the compact-symbol kernel decay off the diagonal. No differentiation of the cutoff is needed.

For a compact symbol \(a\) and \(\chi\in C_c^\infty(\mathbb R)\) we use
\[
         \chi(h^2 L)\operatorname{Op}_h(a)
             =\operatorname{Op}_h(\chi(|\xi|^2)a)+o(1)
                                                                    \tag{CO3}
\]
in norm, and its right-hand version. For a short verification, for each fixed \(t\) compare \(e^{it h^2L}\operatorname{Op}_h(a)\) with the quantization of \(e^{it|\xi|^2}a\). The evolution residual is \(O_t(h)\) by the differential operator composition rule, uniformly on compact time intervals. Duhamel's formula gives the same norm error. Fourier inversion for \(\chi\) now gives (CO3), since the symbol norm bounds grow at most polynomially in \(|t|\). A cutoff separating the two energy ranges thus precludes (CO2) for unequal lengths.

Fix \(\lambda\) and suppose it has no partner. Cover the compact target shell \(|\eta|=|\xi|\) by finitely many open boxes witnessing failure of (CO2). Intersect their corresponding source neighborhoods. The union of the boxes covers all target shells with energy sufficiently close to that of \(\lambda\), by compactness. Shrink the source intersection accordingly and take a symbol \(a\) there identically one near \(\lambda\). For every fixed compact target symbol \(b\) the norm in (CO2) tends to zero: partition its support into pieces in the boxes and pieces separated in energy from \(a\), using (CO3) for the latter.

There is no escape to infinite target frequency. For \(v=A\operatorname{Op}_h(a)w\) with \(\|w\|\le1\),
\[
      \|v\|+\|h\nabla_N v\|\le C_a
\]
by intertwining the quadratic form and the compact symbol bounds. On a finite atlas use smooth cutoffs followed by Euclidean Fourier cutoffs to \(|h\zeta|\le 2R\), equal to one through \(R\), then larger coordinate cutoffs. Choose the initial cutoffs to sum to one. Their recombined output is a compact semiclassical symbol operator up to \(O_R(h)\), and its error on \(v\) is at most \(C'_a/R\) by Plancherel. Consequently \(\limsup\|A\operatorname{Op}_h(a)\|\le C'_a/R\) for every \(R\). This contradicts isometry because \(\operatorname{Op}_h(a)\) has norm bounded below, as seen by a localized oscillating function with phase gradient \(\xi\) where \(a=1\).

**Proof of 2.** Positive scaling follows by rescaling \(h\) in the quantization formula. Simultaneous sign reversal follows by realness and complex conjugation. Zero scaling follows by closure. Conjugate the two outer operators in (CO2) by their respective unitary propagators \(e^{-ith L/2}\). The middle operator intertwines these, so the norm is unchanged. Egorov transports compact symbols along the two geodesic flows with \(O_t(h)\) error for each fixed time. This proves simultaneous invariance, including passages through conjugate points.

**Proof of 3.** Use multiplication by \(e^{i\phi/h}\) on both sides, with \(\phi=u\circ p\) or \(u\circ q\). Again these unitaries intertwine exactly. For a smooth phase, conjugation takes the symbol \(a(x,\xi)\) to \(a(x,\xi-d\phi_x)\) up to \(O(h)\). For \(C^1\) phases it suffices to approximate the two phases **after** using the exact norm identity. Indeed
\[
 \|e^{i\phi/h}\operatorname{Op}_h(a)e^{-i\phi/h}
        -e^{i\psi/h}\operatorname{Op}_h(a)e^{-i\psi/h}\|
            \le C_a\|\phi-\psi\|_{C^1}
\]
uniformly for \(0<h\le1\). The pointwise phase factor difference in the kernel is bounded by the Lipschitz constant of \(\phi-\psi\) times \(d(x,x')/h\), and the resulting integral kernels satisfy uniform Schur bounds by rapid decay in scaled distance. Given neighborhoods of the shifted pair, first choose original boxes so their continuous translations land strictly inside them after taking compact supports. Then choose symbols with positive limsup in (CO2). Approximate the phases smoothly in \(C^1\), separately on the two manifolds, keeping the translated supports in the prescribed neighborhoods and the norm error below half this limsup. The smooth-phase calculation proves the claim. \(\square\)

## 3. Obtaining a whole tangent graph from a single direction

Assume \(\dim M=\dim N=d\) and \(r=d-1\). Use the canonical regular subset \(Z_{\rm reg}\) and its distance charts from [Kapovitch–Lytchak, Theorem 1.2 and §§10–11](https://arxiv.org/pdf/2007.01325#page=36). It is open dense, with a Lipschitz Riemannian metric on a \(C^{1,1}\) atlas. Both \(p,q\) restrict to \(C^{1,1}\) Riemannian submersions over this same regular set. Its preimages are open dense by the ball identities. A local \(C^1\) function in these coordinates supported inside a chart, extended by zero, supplies a phase of Lemma CO1. Thus every differential in \(T_b^* Z_{\rm reg}\) is available simultaneously at all lifts of \(b\). This use of a common distance atlas avoids imposing smoothness on regular fibers beyond the cited theorem.

Use metric duality to write the relation in tangent variables. At a pair \((x,v)\sim(y,w)\) over \(b\in Z_{\rm reg}\), addition of all horizontal lifts of the same vector preserves the lengths' equality. Expanding squared lengths gives
\[
                  dp_x v=dq_y w,\qquad
                       |v_{\rm vert}|=|w_{\rm vert}|.           \tag{CO4}
\]
If the vertical part is nonzero, there is a unique linear isometry \(D:T_xM\to T_yN\) carrying corresponding horizontal lifts to each other and \(v_{\rm vert}\) to \(w_{\rm vert}\). It has the full graph property
\[
                   (x,u)\sim(y,Du)\qquad (u\in T_xM).           \tag{CO5}
\]
Indeed subtract the horizontal parts, scale the remaining pair by any real number, and then add arbitrary corresponding horizontal parts. The vertical spaces are lines. At every regular \(x\) we obtain at least one such \(y,D\) by starting with any nonzero vertical vector and using existence of a partner.

## 4. Geodesic continuation and the missing metric entry

Choose a fixed radius \(4a\) smaller than both injectivity radii. There is a dense set of regular centers \(x\) with the following property. For a dense set of \(u\in T_xM\) the geodesic arriving at time one from \(u\) lands over \(Z_{\rm reg}\) with nonhorizontal terminal velocity. Indeed the regular nonhorizontal vectors form an open dense subset of \(TM\), and pulling back by time-one geodesic flow preserves this. In a local product chart for \(TM\), for each ball of a countable basis of the velocity space the projection of the open dense subset restricted to that ball is open dense in the center chart. Take a countable intersection and use Baire. Intersect also with the regular centers.

For such \(x\), choose \(y,D\) satisfying (CO5), and define
\[
           \Psi=\exp_y\circ D\circ\exp_x^{-1}
                    : B(x,4a)\longrightarrow B(y,4a).
\]
All corresponding endpoints have the same base value by simultaneous geodesic flow. The terminal radial velocities \(v,w\) are related, and \(d\Psi(v)=w\). On the dense subset of regular nonhorizontal arrivals use (CO4) again. The pullback \(d\Psi^*\) carries the covectors \(dq^*\lambda\) to \(dp^*\lambda\), for \(\lambda\in T_b^*Z_{\rm reg}\). Gauss's lemma also gives \(d\Psi^*(w^\flat)=v^\flat\), by differentiating half the squared distances to the respective centers. These covectors span the cotangent spaces because the radial velocity is nonhorizontal. All their Gram entries match: the horizontal block by submersion, the radial length by construction, and the cross terms by (CO4). Thus \(\Psi\) is a local isometry there. Its derivative is exactly the isometry determined by the arrival pair, including the vertical sign. It satisfies (CO5) there as well.

By continuity of the smooth metric and derivative, and closedness of the relation, \(\Psi\) is an isometry of the normal balls satisfying (CO5) at **every** point. This includes any singular values met on the way. In particular one has recovered the missing metric entry without differentiating a singular chart or requiring a dense family of full-rank observables.

Recenter at any interior point \(x'\) of this ball. The radius-\(4a\) exponential formula at \(x'\) with the current value and derivative is again a base-preserving isometry with (CO5). For a center in the dense set this follows by the preceding argument, and for any other center it follows by convergence of the exponential formulas at nearby good centers. They agree as germs with the current map since an isometry takes short geodesics to geodesics with the given initial derivative. One can now continue along every path with a uniform radius and uniqueness of the continuing germ. Subdivision of a homotopy square into cells of image diameter less than \(a\) proves path independence on the universal cover. This yields a local isometry of universal covers preserving the lifted base maps. It is a global isometry by completeness, since a local isometry from a complete connected Riemannian manifold to a connected manifold is a covering and the target is simply connected. Equivalently continue inverse germs by the same rule.

If \(r=d\), [QD](quotient.md) already gives the conclusion under the cyclicity hypothesis. For \(r=d-1\) we have proved a more general implication: the existence of a heat-intertwining isometry as in (CO1) on the **full** source \(L^2\) implies a common marked isometric universal cover. No positivity or pointwise interpretation of that isometry of Hilbert spaces has been presumed.

## 5. Descent and arbitrary-dimensional cyclic competitors

On the common universal cover all stationary word columns of the two manifolds agree as functions, by lifting. To justify the heat step on possibly noncompact covers, both lifts solve the same bounded heat Cauchy problem, with the same initial function. Here is a direct uniqueness argument. Lift a finite partition of unity on \(M\) supported in small evenly covered coordinate balls to their individual sheets. Weight each lifted cutoff by one plus the distance from a fixed origin to that sheet's chosen center. The sum \(\rho\) is smooth, positive and proper, since it differs from one plus the distance by a bounded amount. Its Laplacian is uniformly bounded: at each point subtract a common weight in the differentiated sum, using the partition identity, uniform overlap bound and bounded diameters. The positive barriers \(\epsilon(\rho+Ct)\) with \(C>\sup|\Delta\rho|\) give uniqueness for bounded solutions by the maximum principle on each bounded time interval and then \(\epsilon\downarrow0\). This proves equality for continuous initial data and hence, by induction, every lifted word.

The word columns on \(M\) separate every pair of points. Indeed if two evaluations agree for every column, they agree after prefixing one heat step to each column. The two heat kernel sections are then equal by cyclicity. Testing against all smooth eigenfunctions and using their nonzero heat factors gives equality of the points, since smooth spectral approximation separates points. Consequently two universal lifts of one point of \(N\) project to the same point of \(M\). This gives the required map \(N\to M\), a finite Riemannian covering by compactness. It preserves the observations. Conversely the pullback of words along any such covering preserves their normalized integrals. The same separation proves uniqueness.

The full spectrum of the cyclic reference embeds with multiplicity in any smooth competitor by the word isometry. Weyl growth gives the lower bound \(d\) on the latter's dimension and forces equality when both are cyclic. A nontrivial covering has proper pullback subspace and therefore cannot be cyclic. At dimension \(d\), the degree is the ratio of total volumes, so the least volume is attained only at degree one. This proves CO. \(\square\)

## 6. A three-point obstruction in every vertical dimension

There is a second way of supplying the full graph (CO5). It gives new restrictions for codimension two, where the single-direction lemma is insufficient.

**Theorem CT.** Let the cyclic reference admit a smooth Riemannian submersion \(p:M\to X\) onto a closed connected base with positive-dimensional fibers. Suppose the marks are basic and, for every smooth competitor with the same words, the word isometry intertwines the full algebra \(C(X)\) as base multipliers. This hypothesis holds for the QW map when it is a smooth Riemannian submersion, and for a submersion with smooth basic marks whose gradient algebra separates \(X\).

Use vertical fields obtained as brackets of horizontal lifts, subtracting lifts of projected brackets, taking further vertical brackets and brackets with lifts, and allowing transport by finite compositions of horizontal flows. Take their linear span \(\mathfrak v\). Suppose at one base point \(b\) the evaluations
\[
                \mathfrak v\to \bigoplus_{j=1}^3 T_{x_j}M_b,
                     \qquad V\mapsto (V(x_j))_{j=1}^3           \tag{CO6}
\]
are onto for **any three distinct points** \(x_j\) of that fiber. Then every cyclic competitor is marked isometric to the source. It suffices that the vertical moment spaces in the proof below have full fiber dimension, those from any two different points intersect only at zero, and every projective line in their union lie in one such space.

**Proof.** The word isometry \(A\) to a cyclic competitor is unitary. The common dimension follows by Weyl growth. The multiplier assumption gives \(q:N\to X\) with (CO1). In the gradient-separating case the same statement follows by the double commutator and uniform approximation as in [TD, §10](transplant.md). Smooth coordinates times base cutoffs pull back smoothly to \(N\) by elliptic regularity applied to \(A(p^*u)\). Thus \(q\) is smooth. Another double commutator gives the Riemannian submersion identity everywhere, so \(q\) is onto. In particular Lemma CO1 applies and the relation also projects onto every target covector by applying it to the adjoint. Both orientations of the relation agree, by taking adjoints of compact-symbol quantizations.

For a horizontal lift \(\widetilde W\) and its counterpart \(\widehat W\), the first Laplace commutator intertwines \(\mathcal D_{\widetilde W}\) and \(\mathcal D_{\widehat W}\), with \(\mathcal D_V=V+(\operatorname{div}V)/2\). For gradients this follows immediately, and for arbitrary base fields use smooth base coefficients and the product rule. Intertwining extends to brackets, differences of lifts, and finite transports by the flows, since the conjugated half-density actions integrate the infinitesimal identities on smooth functions. Connectedness of the base and transport show that (CO6) holds on every fiber. Use a common real vector space \(\mathcal V\) of formal expressions for these vertical fields on the two sides, denoted \(V,W\) for a matching pair.

Each related covector pair satisfies
\[
                              \xi(V_x)=\eta(W_y).                \tag{CO7}
\]
Indeed use the intertwiners of the unitary half-density flows at time \(ht\) for fixed \(t\). On compact symbols the time-\(ht\) action has principal multiplier \(e^{it\xi(V)}\), with sign depending only on the common pullback convention. This follows by the Duhamel argument for (CO3) with the first-order generator \(-ih\mathcal D_V\) in place of \(h^2L\). Fourier integration of smooth compact scalar cutoffs and separation as in (CO3) give (CO7).

For \(x\in M_b\) write
\[
       E_x=\{\mathcal V\ni V\mapsto \xi(V_x):
                               \xi\in T_x^*M_b\}\subset\mathcal V^* .
\]
Define \(E'_y\) from the matching expressions at \(y\in N_b\). If \(c=\dim M_b\), then the \(E_x\)'s have dimension \(c\) and any three distinct ones form a direct sum by (CO6). In particular any linear subspace contained in their union lies in just one of them if nonzero. Otherwise the sum of two nonzero vectors from distinct members has nowhere to lie, by two- and three-point independence. The alternative projective hypothesis gives the same assertion.

Apply surjectivity of the target projection to every vertical covector at \(y\). By (CO4) its partner is vertical of the same norm, since the horizontal part is zero. By (CO7) its evaluation functional is identical. Hence \(E'_y\subset\bigcup_{x\in M_b}E_x\), and evaluation at \(y\) is injective on the vertical covectors, because zero functional at \(x\) requires zero covector. Thus \(E'_y\) has dimension \(c\) and equals a unique \(E_x\). Write \(x=\pi(y)\). Equality of the moment functionals gives a linear isometry between vertical cotangent spaces, and the horizontal identification completes it to an isometry \(D_y:T_yN\to T_{\pi(y)}M\) in tangent variables. For every nonhorizontal \(w\), the only partner is \((\pi(y),D_y w)\), and all horizontal vectors have this partner too by closure or translation.

A geodesic of a Riemannian submersion is either horizontal throughout or never horizontal. Indeed a horizontal initial velocity gives the horizontal lift of a base geodesic by the submersion connection formula, and uniqueness applies in both directions. It follows by geodesic invariance that
\[
                     \pi(\exp_y w)=\exp_{\pi(y)}D_y w
                              \quad(w\text{ nonhorizontal}).     \tag{CO8}
\]
The map \(\pi\) is continuous. For \(y_j\to y\) choose unit vertical vectors \(w_j\to w\) there. A convergent subsequence of the partner unit vectors lands at the unique partner of \((y,w)\), giving \(\pi(y_j)\to\pi(y)\) by compactness. Thus (CO8) holds for every \(w\). In normal balls it gives smoothness of \(\pi\), and \(d\pi_y=D_y\). This is a marked finite Riemannian covering. Cyclicity on the competitor forces a single sheet. \(\square\)

**Why three points matter.** The full projective action of \(\mathfrak{sl}_3\) on \(\mathbb {RP}^2\) has moment subspaces represented, under the trace duality, by rank-one matrices \(z w^\top\) with \(w\perp z\). Their union has two projective line families, fixing \(z\) or fixing \(w\). The second family is precisely the alternative ruled out by (CO6). Three collinear projective points do not admit independent infinitesimal displacements since projective transformations preserve collinearity. By contrast the infinitesimal Möbius action on \(S^2\) satisfies (CO6): place any distinct triple in a finite complex coordinate chart and use the complex quadratic vector fields, interpolating the three complex values. Thus a four-dimensional example with full such vertical transport cannot have inequivalent cyclic competitors.

### 6.1. Even a noncyclic equal-dimensional competitor in vertical dimension two

In CT let \(c=\dim M_b\) and replace three points in (CO6) by \(c+1\) points when \(c>2\). For \(c=2\) keep precisely (CO6). Then **every equal-dimensional competitor** is a marked finite Riemannian covering of \(M\), without assuming cyclicity on the target. The converse and uniqueness hold by §5.

First, for an isometry \(A:L^2(M)\to L^2(N)\) in equal dimension the target projection of the relation has positive cotangent volume. Take a nonzero compact symbol \(a\) in a single source chart. With coordinate cutoffs chosen in the quantization,
\[
 \|\operatorname{Op}_h(a)\|_{\rm HS}\asymp h^{-d/2},\qquad
 \|\operatorname{Op}_h(a)\|_{\rm tr}=O(h^{-d}).
\]
The first estimate follows by Plancherel in the coordinate kernel, with negligible tails off the diagonal. For the second write this kernel as an integral over the compact momentum support of rank-one kernels with uniformly bounded factors, times \((2\pi h)^{-d}\). Chart volumes only change bounded smooth factors. For any fixed smooth compact target symbol \(\beta\), the same Plancherel estimate with a fixed finite atlas gives
\(\limsup h^{d/2}\|\operatorname{Op}_h(\beta)\|_{\rm HS}\le C\|\beta\|_{L^2(T^*N)}\),
with \(C\) independent of \(\beta\).

Let \(K\) be the compact set of partners of the support of \(a\), using length preservation, and take \(\beta=1\) near \(K\). Then
\[
             \|(I-\operatorname{Op}_h(\beta))A
                                   \operatorname{Op}_h(a)\|=o(1).
\]
Indeed first restrict to a fixed large target frequency box as in the no-escape argument of §2. For compact target symbols supported away from \(K\), partition the source and target supports into finitely many pieces so each Cartesian product lies in a rectangle witnessing failure of (CO2). This is possible by a Lebesgue number for the finite product cover. Use symbol composition inside the frequency box. The complement is \(O_a(1/R)\) before the fixed bounded multiplier \(I-\operatorname{Op}_h(\beta)\), with \(R\) arbitrarily large. The claimed norm limit follows. This error has trace norm \(O_{a,\beta}(h^{-d})\), hence Hilbert–Schmidt norm \(o(h^{-d/2})\) by the singular value inequality. The remaining term has Hilbert–Schmidt norm at most
\(\|\operatorname{Op}_h(\beta)\|_{\rm HS}\|\operatorname{Op}_h(a)\|\).
Since \(A\) is isometric, \(\|\beta\|_2\) cannot be arbitrarily small. Thus \(K\) has positive volume.

Enlarge the family of paired vertical fields by arbitrary common transports by the flows of the vertical fields themselves and horizontal lifts. They remain vertical, and intertwining of the half-density actions persists under conjugation. The relation is invariant under the corresponding paired cotangent lifts of these flows. This follows by conjugating the localized operators in (CO2) and using the principal symbol change of coordinates. Equivalently use the fixed smooth coordinate diffeomorphisms in the oscillatory integral. The smooth Jacobian multipliers cancel on the principal diagonal.

Let \(O\subset N\) consist of points \(y\) at which a positive-measure set of covectors has partners. This is nonempty by the size estimate and Fubini. It is invariant under all the preceding target flows since their cotangent actions are linear isomorphisms on fibers. At \(y\in O\), a positive-measure set of nonzero **vertical** covectors has partners, by Fubini and horizontal translation. The image \(E'_y\) has dimension at most \(c\), and intersects at most \(c\) of the \(E_x\)'s nontrivially. Indeed a choice of one nonzero vector in each of \(c+1\) intersections contradicts their direct-sum property. Every matched nonzero vertical covector gives one of these nonzero intersections by (CO7), (CO4), and source evaluation injectivity. For at least one \(x\), therefore, a positive-measure subset of the target vertical covectors maps into \(E_x\). By linearity the whole evaluation map lands there. Compose with the inverse source evaluation map. The resulting linear map from target to source vertical covectors preserves norms on a positive-measure subset, hence everywhere by the quadratic polynomial identity. Thus \(E'_y=E_x\), and \(x=\pi(y)\) is unique.

At every such point the matched vertical fields span the target vertical space, since their covector evaluation is injective. Their flows and those of the horizontal lifts therefore make \(O\) open. For \(y_j\in O\) tending to \(y\), choose a convergent subsequence of \(x_j=\pi(y_j)\) and of the vertical linear isometries in local orthonormal frames. Taking limits of (CO7) for the full vertical identification at \(y_j\) gives full evaluation rank at \(y\). Its flow orbit contains a neighborhood, hence meets \(O\). Invariance now implies \(y\in O\). So \(O=N\).

By transporting a matched covector with nonzero vertical restriction under each paired flow, one sees that \(\pi\) carries the target flow to its source counterpart. Indeed the transported covectors still have nonzero vertical restrictions because each flow is fiber preserving over a base diffeomorphism, and the source point is uniquely specified by the matched moment. Locally compose finitely many such flows whose initial velocities give a basis at \(y\). The inverse function theorem in the time parameters proves smoothness of \(\pi\). Its derivative carries all lifted horizontal fields and vertical fields to their counterparts. It is therefore isometric, by the horizontal submersions and the vertical linear isometry just obtained. This proves the asserted finite covering.

## 7. Audit of the five-dimensional pair

I checked [SD, §§1–4](small-dual.md) against [TR and TD, §§9–11](transplant.md), including the passage to smooth competitors of arbitrary dimension. The argument gives the stated two-family classification. Here are the load-bearing points.

* The sum of the three quadratic squares is \(1/3+z_3^2\), while the sum of squared matrix actions is \(13/12+7z_3^2/4\). Since \(D_S^2 1=-3|Sz|^2+21q_S^2/4\), the constant correction in (SD2) is \(+3/2\) inside the coefficient of \(\epsilon^2\). The vertical Schur complement in (SD1) is the unchanged round cometric. This differs from the earlier five-horizontal-field construction.
* The scalar separation argument needs independent jets at two points for the same, possibly nonflat, base metric. The product of a trigonometric factor vanishing to order \(2m+1\) at the unwanted point with polynomials of shifted sines through order \(2m\) realizes the required jets independently in the stated box. At a noncritical point, the highest derivative coefficient after \(j\ge2\) steps is twice the \(j\)-fold gradient contraction. This gives the required triangular submersion even with connection terms. At two critical points the separate equal-value incidence has the same dimension bound.
* At the common stationary angle used in SD, \(X_j^2 H_i\ne0\) for \(i\ne j\), since simultaneous vanishing of the first two trigonometric derivatives would imply \(\sin^2(2s+\pi/4)+\cos^2(2s+\pi/4)\le1/4\). The first vertical curvature brackets give the three skew matrices. In a further bracket the term of order \(\epsilon\) coming from the frame derivative is nonzero in the symmetric summand and cannot cancel the order-\(\epsilon^3\) term for small \(\epsilon\). Vertical brackets differentiate no base coefficients. A finite nonvanishing minor therefore suffices on a dense open set.
* In TD the conditional isometry at an individual fiber follows by testing against arbitrary smooth base weights and continuity of the fiber integrals. Half-density brackets transfer on the range even when that range is proper. This is enough for TR. In particular the maximum argument there does not require a bracket representation on every competitor function. The inequality in (T16) follows by completing the square in \(\delta\), losing exactly \((F-2/3)^2/8\). The equality case kills diagonal inputs of \(B\), and the diagonal versus off-diagonal bracket at simple spectrum forces \(a_{ij}^2=(q_i-q_j)^2\). Substitution gives the stated incompatible trace-free norm. Componentwise correction by \(U\) is used only on the corresponding connected component. The alternatives for \(JP\) have disjoint closed spectral sets, so continuity and connectedness of the whole competitor impose one sign, without an assumption on connectedness of a fiber.
* The first variation of base Ricci is nonconstant in all three independent angular variables. The rectangular limit has no isometry preserving that tensor except the identity. The normalized displacement argument also excludes small isometries converging to identity, since a limiting parallel field cannot annihilate the three independent angular dependences. In the product variation argument it is important that the perturbed base has no Killing fields. The remaining vertical Killing derivatives are orthogonal to gradients. The asymmetric eigenvalues of \(S_3\) then exclude the required sign reversal. Thus the two cyclic representatives differ even as unmarked manifolds.

This verifies the construction's stated conditional hypotheses and deduction, independently of the separate two-horizontal-direction determinant arguments. It does not assert that every two-dimensional hidden fiber admits projective coordinates.

## 8. The missing nonround case for a projective-plane transform

In the projective mechanism of [SD](small-dual.md), round conditional volume is a substantive restriction in dimension four. A nonround density can be absorbed into half-densities, but the volume determinant and the constant vector then impose a Fourier constraint. The following classification describes exactly its possibilities, including one nontrivial family.

**Theorem CS (positive sextics).** Let \(P,Q\) be real homogeneous sextics in three variables, strictly positive off the origin. Suppose, with a nonzero constant of proportionality, that the Euclidean Fourier transform takes \(P^{-1/4}\) to \(Q^{-1/4}\) as tempered distributions. Work up to positive constants and mutually dual real linear changes of variables. The list of pairs is
\[
 \begin{aligned}
  P_a(x,y,z)&=(x^2+y^2+z^2)(a x^2+y^2+z^2)(x^2+a^{-1}y^2+z^2),\\
                   Q&=P_{1/a},\qquad P=P_a,\qquad a>0.
 \end{aligned}                                                     \tag{CO9}
\]
Thus the projectively round case \(a=1\) is only one member of the list.

**Why this is the constraint.** In local product coordinates over a smooth base use the reference product density of a base measure and round measure on \(Y=\mathbb {RP}^2\). Let the two ordinary total volumes have square-root density functions \(f_+,f_-\) relative to it. Suppose after unitary identification with that product measure the word isometry acts fiberwise by \(U|_{\mathcal H_{2j}}=(-1)^j\) as in T. In particular \(Uf_+=f_-\). The homogeneous extension of degree \(-3/2\) turns \(U\) into the unitary Euclidean Fourier transform. Indeed extend a degree-\(l\) harmonic as \(H_l(z)|z|^{-l-3/2}\) with \(H_l\) solid harmonic. Write the radial power as a gamma integral of \(e^{-t|z|^2}\). Fourier transformation of the harmonic times the Gaussian gives
\[
      (-i)^l(2t)^{-l-3/2} H_l(\xi)e^{-|\xi|^2/(4t)}
\]
by differentiation and harmonicity. Substitution \(s=1/(4t)\) in the gamma integral recovers the same homogeneous extension times \((-i)^l\). The interchanges hold on Schwartz tests by integrability at zero and rapid decay at infinity, and smooth harmonic approximation gives the assertion.

After this density change the transformed operators are formally self-adjoint in the reference measure with unchanged principal symbols. The first commutator argument of S4 therefore still intertwines the horizontal half-density derivatives, now taken in the reference volume. Subtracting the sum of their squares leaves vertical operators \(L_{G_\pm}-M_{V_\pm}\) with a free zeroth-order term and the respective vertical cometrics \(G_\pm\). The kernel calculation in [SK and S4](small-dual.md) off incidence gives
\[
       w^\top R_+(z)w=z^\top R_-(w)z,\qquad
   R_\pm=\tfrac52 G_\pm-\tfrac12(zB_\pm^\top+B_\pm z^\top)
                             -\tfrac23 V_\pm zz^\top ,
\]
where \(B_\pm=L_{G_\pm}z\) and the cometrics are zero on the normal. Evaluating at six test vectors shows that each \(R_\pm\) extends as a homogeneous quadratic matrix. Hence the cometric on tangent covectors is \(w^\top H_\pm(z)w\) with \(H_\pm=2R_\pm/5\) homogeneous quadratic. For unit \(z\) its determinant equals \(z^\top\operatorname{adj}(H_\pm(z))z\), the restriction of a homogeneous sextic. Coarea makes \(f_\pm\) proportional on each fiber to the inverse fourth root of this determinant. This proves applicability of CS. It does not by itself produce a metric having either prescribed determinant.

### 8.1. Restrictions on the complex plane curves

Write \(g=Q^{-1/4}\). Transform the equations
\(P\partial_j(P^{-1/4})+P_jP^{-1/4}/4=0\).
The distributional identities hold at the origin as well by local integrability and the vanishing polynomial factors. In dual variables \(\eta\) they give
\[
                \eta_j P(\partial)g+\tfrac34P_j(\partial)g=0 ,
                    \qquad P_j=\partial_j P.                     \tag{CO10}
\]
After division by \(g\) these are rational identities, so are valid in complex coordinates. They are invariant under dual coordinate changes. The same equations hold on interchanging the sextics since Fourier inversion acts by reflection.

Every complex irreducible factor has even degree. An odd-degree factor with no zero on the real unit sphere would normalize to an odd map \(S^2\to S^1\). Lifting the map to a real argument would give a constant odd multiple of \(\pi\) as the argument increment under the antipode, impossible on applying it twice. In particular there are no linear factors.

Take a smooth generic point of a component \(C\) of \(Q=0\) occurring with multiplicity \(m\), and a reduced local equation \(u=0\). The order-six leading pole of (CO10) after division by \(g\) gives \(P(du)=0\), since the falling factorial of \(-m/4\) is nonzero. Therefore the dual of \(C\) is a component of \(P=0\). Duality gives a bijection of components. For clarity, an irreducible nonlinear plane curve in characteristic zero has generically varying tangent with nonvanishing derivative. Differentiating the incidence of the point and its tangent shows the original point is the tangent of the dual at a regular value. This gives biduality and the birational Gauss map here.

**Only one tangent at each point.** Suppose at \((1,0,0)\) the first transverse homogeneous term of \(Q\) is \(x^{6-m}B(y,z)\), where \(B\) is binary of degree \(m>0\). Taking the most singular terms of (CO10) for \(j=x\) under \((y,z)\mapsto t(y,z)\) gives
\[
                    P(0,\partial_y,\partial_z) B^{-1/4}=0.       \tag{CO11}
\]
The differential polynomial is nonzero since \(P\) has no linear factor. The binary constant-coefficient equation (CO11) forces \(B\) to be a power of one linear form. Here is the detail. Write \(\lambda=-m/4<0\), and use the affine chart \(y=1\) avoiding all relevant roots at infinity. The equation on functions homogeneous of degree \(\lambda\) is an order-six scalar ODE away from the characteristic directions. For each constant directional derivative factor of multiplicity \(l\) and a linear form \(L\) annihilated by it, the functions
\[
                           y^j L^{\lambda-j},\qquad 0\le j<l,
\]
solve it. Choose \(y\) independent of every such \(L\). They are independent by their distinct singular expansions at the zeros of the respective \(L\), so exhaust the solutions locally. If \(B\) has several roots, at least one root multiplicity is not divisible by four, since \(m\le6\). Analytic continuation around that root multiplies \(B^{-1/4}\) by a nontrivial scalar. All basis terms with other singularities are single-valued there, hence have zero coefficients. The remaining terms cannot produce the second root singularity. This proves the claim, also for \(P\). Consequently there is no common tangent line to branches at two distinct points, since that would give two distinct tangents at one point of the dual.

**Component multiplicities agree.** Use coordinates \((x,y,z)\) and dual \((X,Y,Z)\) at a generic ordinary tangent pair \((1,0,0),(0,0,1)\). Give \(y,z\) weights \(1,2\) and \(X,Y\) weights \(2,1\), keeping \(x,Z\) of weight zero. The initial weighted terms, up to nonzero constants and scaling, are
\[
        Q_0=x^{6-2m}(xz-y^2)^m,\quad
        P_0=Z^{6-2n}(XZ-Y^2/4)^n
\]
where \(n\) is the dual multiplicity. Indeed the local graph \(z=y^2+\cdots\) has tangent coordinates \((y^2,-2y,1)\) to leading order. The lowest weighted terms of \(P\) give the highest derivative weights in (CO10) since differentiation in \(x,y,z\) has weights \(0,1,2\), respectively. Thus the \(j=x\) equation holds for \(Q_0^{-1/4}\) and \(P_0\). This substitution and the analogous ones below can be justified by scaling the variables on a compact set away from the initial divisor and taking the leading power of the scaling parameter.

Set \(\lambda=(m-3)/2,\ \nu=-m/4,\ B=\lambda+\nu+1/2\). The operator \(D=\partial_x\partial_z-\partial_y^2/4\) maps
\(x^\lambda(xz-y^2)^\nu\) to \(\nu B x^\lambda(xz-y^2)^{\nu-1}\). Therefore the coefficient from \(x D^n+(3n/4)\partial_z D^{n-1}\) is proportional to
\[
       (\nu)_{\underline n}(B)_{\underline{n-1}}
                            (B-(n-1)+3n/4),
\]
where falling factorials are used. The common \(\partial_z^{6-2n}\) cannot kill the resulting power. The last parenthesis is \((m-n)/4\), and the other factors are nonzero for \(1\le m,n\le3\). This proves equality.

**A simple branch at a smooth point cannot flex.** Suppose the curve of a sextic is irreducible, and a smooth point has tangent contact \(q>2\). The dual has just one branch there by the one-tangent property and biduality. In normalized local coordinates the leading graph is \(z=a y^q\), \(a\ne0\). Now give \(y,z\) weights \(1,q\), and \(X,Y\) weights \(q,q-1\). The initial terms are
\[
   Q_0=x^{6-q}(x^{q-1}z-a y^q),\qquad
   P_0=Z^{6-q}(X^{q-1}Z-bY^q),\qquad
        ab=(-1)^q (q-1)^{q-1}/q^q .
\]
This follows from the leading dual coordinates
\(((q-1)a y^q,-qa y^{q-1},1)\). The indicated binomial is the initial equation because \(q,q-1\) are coprime and the tangent parameter gives one branch of multiplicity \(q-1\) in the dual. Equivalently multiply the \(q-1\) conjugate local graph expansions over the dual \(Y\) coordinate.

Evaluate the leading \(j=x\) equation at \(y=0,\ x=z=1\). The needed terms of \(Q_0^{-1/4}\) are
\[
        x^{-5/4}z^{-1/4}
          \big(1+(a/4)y^q x^{1-q}z^{-1}+O(y^{2q})\big).
\]
After removing the nonzero common factor \((-5/4)_{\underline{6-q}}\), the required zero is
\[
        \frac{q}{16}(-5/4)_{\underline{q-2}}
                             -\frac{ab}{4}q! .
\]
For \(q=3,4,5,6\) the values are \(-7/576,\ 9/128,\ -255261/640000,\ 416635/165888\). This excludes all possibilities by the degree bound. The same is true on the dual curve.

### 8.2. Only conics remain

If a quartic irreducible factor occurs, the other factor is a conic. Then the dual quartic component must also have degree four, since a conic is dual to a conic and cannot also be dual to the quartic. If the sextic is irreducible its dual likewise has degree six. In both cases the component is real and has no real projective point.

Here are the numerical details excluding both cases. For a degree-\(d\) plane component of genus \(g\) with dual of degree \(d\), let \(p_j\) denote the multiplicities of its individual branches. Then
\[
   e=\sum_j(p_j-1)=d+2g-2,\qquad
   \delta=\binom{d-1}{2}-g\ \ge e .
\]
Indeed on the normalization the exterior product of the three coordinate sections with their derivatives is a vector of sections of the squared hyperplane bundle tensored with the canonical bundle. Its common zero orders are \(p_j-1\), directly in a local parameter. Removing them gives the birational dual map, proving the first formula. For the second use the [plane curve genus formula with infinitely near points](https://www.imo.universite-paris-saclay.fr/~joel.merker/Enseignement/Memoires-L3-M1-M2-doctorats/Huynh/Huynh-thesis.pdf#page=83). The genus loss \(\delta\) is the sum of \(\binom{m_P}2\) for point multiplicities including successive blowups. Just the first multiplicities dominate the branch sum. Every contribution occurs in conjugate pairs since there are no real points. A quartic consequently has odd \(g\ge1\), giving \(e\ge4\) against \(\delta\le2\). A sextic has even genus with \(4+2g\le10-g\), so \(g=2\) or \(0\).

Use branch coordinates \(y=t^p,\ z=a t^q+\cdots\), \(a\ne0,\ q>p\), at an incident point and tangent. The dual branch has multiplicity \(q-p\) and tangent contact \(q\), by differentiating the tangent line. If an ordinary one-branch cusp \(p=2,q=3\) is the only branch at its point, it gives a smooth flex of the dual, excluded above. Indeed the one-tangent condition on the dual forbids any extra original point supplying another branch there. At \(g=2\) equality \(\delta=e\) forces precisely such cusps: first multiplicity two, one branch, and no further blowup contribution. This is impossible.

At \(g=0\) we have \(e=4,\ \delta=10\). A conjugate pair with \(p=3\) would exhaust \(e\). At either point there can be no extra branch since point multiplicity four already costs six, exceeding the budget five per conjugate pair representative. If \(q=4\) the dual has a smooth flex. If \(q=6\), the first and next multiplicities are both three, again too costly. If \(q=5\), they are three and two, costing at least four. The dual would have used only two units of its own \(e=4\), so another original pair of points must give dual ramification. These would have smooth individual branches since the original ramification is exhausted. Such branches cannot be alone at their points by the smooth flex exclusion. Distinct smooth branches at one point have the same tangent, costing at least two from the original and first infinitely near points. There is no room.

Thus there are four multiplicity-two branches at distinct points: two such branches at the same point already cost six. If any had a further smooth branch at its point, point multiplicity at least three and a common tangent would cost at least four in that conjugate pair representative. The remaining pair would have to cost just one each and be ordinary one-branch cusps, impossible. Hence the four branches are alone, and each costs at least two. No additional singular points remain possible, since a meeting of smooth branches costs at least two per representative. The rational curve now has exactly four singular points and is everywhere locally irreducible, so the normalization identifies it homeomorphically with the projective line. By [Koras–Palka's four-cusp theorem](https://arxiv.org/abs/1905.11376) it must have degree five. This final contradiction rules out the irreducible sextic.

### 8.3. The simultaneous conic calculation

The three conic factors counted with multiplicity include a real one. Make it \(I\), in matrix notation. Restrict another conic to the null conic of \(I\), parametrized quadratically by \(\mathbb P^1\). The resulting quartic has no simple root, since all common tangents at an intersection agree. Hence it is a square of a binary quadratic, which is the restriction of a linear form. Subtracting that square gives a multiple of \(I\). The multiple is nonzero by nonsingularity. Therefore, up to scalar, the other conic has matrix \(I+c\,uu^\top\). The same rank-one difference statement holds between any two conics after relative rescaling. For real matrices the distinguished repeated eigenvalue and rank-one axis can be taken real.

If two axes \(u,v\) are independent, there must be \(\lambda\) such that
\[
         (1-\lambda)I+c\,uu^\top-\lambda d\,vv^\top
\]
has rank one, with \(c,d\ne0\). We have \(\lambda\ne1\) by independence. Its kernel is contained in the span of \(u,v\), thus equals that span. Applying the matrix to \(u\) gives \(v^\top u=0\). This excludes independent conjugate axes since then \(v=\bar u\) is possible. Thus in the independent case both other conics are real. Normalize to orthogonal unit axes. The two diagonal equations give \(\lambda=1+c\) and \(\lambda(1+d)=1\). This is (CO9).

In all remaining cases there is a common real axis, including when two factors are conjugate: a common complex line invariant under conjugation is the complexification of a real line. In suitable complex dual coordinates the two sextics are now proportional to
\[
           Q=\prod_{i=1}^3(xz-a_i y^2),\qquad
           P=\prod_{i=1}^3(XZ-Y^2/(4a_i)),\qquad a_i\ne0 .
\]
Let \(s_1,s_2,s_3\) be the elementary symmetric functions of the \(a_i\). Insert these expressions in (CO10) for \(j=x\), and read the coefficients of \(1,y^2,y^4\) at \(x=z=1\). After nonzero scalar rescaling they are
\[
\begin{aligned}
 0={}&60s_1^3-281s_1s_2+909s_3,\\
 0={}&60s_1^4-315s_1^2s_2+471s_1s_3+248s_2^2,\\
 0={}&1092s_1^5-6651s_1^3s_2+8567s_1^2s_3
                          +8776s_1s_2^2-13560s_2s_3 .
\end{aligned}
\]
For reproduction, expand \(g=(xz)^{-3/4}\sum_{h\ge0}b_h(y^2/(xz))^h\) with \(b_h\) the coefficients of \((1-s_1 t+s_2t^2-s_3t^3)^{-1/4}\). For the coefficient at \(y^{2j}\) sum over \(i=0,1,2,3\) the terms
\[
 \frac{(-1/4)^i s_{3-i}}{s_3} b_{i+j}
 \frac{(2i+2j)!}{(2j)!}
 (u)_{\underline{3-i}}
 \left[(u)_{\underline{3-i}}+\tfrac34(3-i)(u)_{\underline{2-i}}\right],
 \qquad u=-\tfrac34-i-j,
\]
with \(s_0=1\) and the second term in brackets omitted at \(i=3\).
Eliminating \(s_3\) from the last two equations gives, up to constants,
\[
 (s_1^2-3s_2)(1095s_1^2-3131s_2)=0,\qquad
 s_1(s_1^2-3s_2)(29913s_1^2-86813s_2)=0 .
\]
Since \(s_3\ne0\), the first equation in the original list forces \(s_1\ne0\). Thus \(s_2=s_1^2/3\), then \(s_3=s_1^3/27\). The three factors coincide. This is the round member of (CO9).

### 8.4. Sufficiency, including the exceptional family

Let \((w,u,v)\) vary in the positive simplex \(w+u+v=1\) with density proportional to \((wuv)^{-3/4}du\,dv\). The elementary gamma integral, followed by division by the sum of the three gamma variables, expresses \(P_a^{-1/4}\) as the average of
\[
        (A x^2+B y^2+z^2)^{-3/4},\qquad
           A=1+(a-1)u,\quad B=1+(a^{-1}-1)v .
\]
The unitary Fourier transform gives \((AB)^{-1/2}(X^2/A+Y^2/B+Z^2)^{-3/4}\), by the radial transform and linear substitution. The average and transform commute on Schwartz tests by uniform positive definiteness for fixed \(a\). Make the change
\[
         u'=au/A,\qquad v'=a^{-1}v/B,\qquad w'=w/(AB).
\]
The sum is one, \(1/A=1+(a^{-1}-1)u'\), and \(1/B=1+(a-1)v'\). The inverse is the reciprocal substitution with \(a\) replaced by \(a^{-1}\). Its forward Jacobian is \((AB)^{-2}\). Thus the pullback of the primed density is exactly the original density times \((AB)^{-1/2}\). The transformed average is \(P_{1/a}^{-1/4}\). This proves CS. \(\square\)

In particular the exception is a genuine Fourier identity, even before considering the remaining Laplace and metric restrictions. It prevents inferring a projectively round fiber volume from the ground-state equation and determinant degrees alone.

## 9. The exceptional Fourier pair cannot be a pair of vertical cometrics

**Lemma CI.** Let \(H(z;w)\) be a real biquadratic on the incidence \(z\cdot w=0\) in three dimensions. Suppose its tangent determinants in \(w\) and in \(z\), respectively, as defined in §8, are nonzero constant multiples of \(P_a(z)\) and \(P_{1/a}(w)\) from (CO9). Then \(a=1\).

The argument is invariant under mutually dual linear changes of coordinates. For instance if \(z=L\tilde z,\ w=L^{-\top}\tilde w\), the transverse determinant on the \(w\) side is given by the restricted quadratic on two vectors with cross product \(\tilde z\). Their transformed cross product is \((\det L)^{-1}L\tilde z\), giving the transformation of the determinant polynomial by this substitution and a constant factor. This also shows that adding terms divisible by \(z\cdot w\) has no effect.

**Proof.** Assume \(a\ne1\). Work over \(\mathbb C\) with the bilinear pairing. The sextic in \(z\) has six singular points, the three pairs
\[
      (0,\pm i,1),\qquad (\pm i,0,1),\qquad
                            (1,\pm i\sqrt a,0).
\]
Each is an intersection of two smooth tangent conics, away from the third. The singular points of the other sextic have the same list with \(\sqrt a\) replaced by \(1/\sqrt a\). Each point on the first list is incident with precisely one on the second, its corresponding point with matching sign.

At each of these six incident pairs the function \(H\) restricted to the incidence variety vanishes with all first derivatives. Here is the justification, including possible rank-zero symbols in the complex domain. In a chart over \(z\), the incidence fiber is a projective line and \(H\) is a two-variable quadratic with varying symmetric matrix \(G\). The determinant in this local frame differs from the sextic by a nonvanishing smooth algebraic factor. If \(G\) has rank one, its kernel vector \(w\) gives the desired singularity by differentiating the determinant, since \(\operatorname{adj}G\) is a nonzero multiple of \(ww^\top\) in the frame. If \(G=0\), the determinant of the first variation pencil has rank-one quadratic form, a nonzero square of one linear form by the two tangent conics. Choose tangent coordinates in which the pencil is \(sA+tB\) with determinant \(c s^2\), \(c\ne0\). If \(B\ne0\), its kernel vector annihilates the quadratic of \(A\) by the vanishing mixed coefficient, and if \(B=0\) choose any complex isotropic vector for \(A\). Either gives a singular point of \(H\) on the incidence variety. In the opposite projection, any such singularity necessarily lies over a singular determinant point, by the same derivative identity or vanishing adjugate. The uniqueness of the incident partner proves the assertion.

Write \(z=(x,y,t)\), \(w=(u,v,s)\), and set
\[
                \ell=(ys-tv,\ tu-xs,\ a x v-yu).
\]
Each of these three bilinears vanishes on the six pairs. The singularity conditions imply
\[
                           H=\ell^\top C\ell                     \tag{CO12}
\]
on incidence for a constant symmetric \(C\). To verify this, decompose by simultaneous sign changes of corresponding coordinates of \(z,w\). The singular pairs are invariant as a set under this group, so all character parts satisfy the same conditions.

* The even part is a linear combination of \(z_i^2 w_j^2\). Indeed on incidence \(z_iw_i z_jw_j\) can be written using the three diagonal squares. Restrict to \(z_k=w_k=0\) for the index \(k\) complementary to \(i,j\), and take \((w_i,w_j)=(-z_j,z_i)\). The resulting binary quartic has double zeros at both prescribed points, so is a multiple of the restriction of \(\ell_k^2\). Subtract the three corresponding squares. The vanishing of every restricted quartic sets every off-diagonal coefficient to zero and every pairwise sum of diagonal coefficients to zero. Hence the remainder vanishes.
* The part changing sign in coordinates \(i,j\) can be written
\[
             z_i z_j \sum_l b_l w_l^2+
                         w_i w_j\sum_l c_l z_l^2
\]
by eliminating \(z_k w_k\). On \(z_k=w_k=0\) the restricted quartic is \(z_i z_j\) times a diagonal quadratic, so its two prescribed double zeros force the quadratic to vanish. This gives \(b_j=c_i,\ b_i=c_j\). At a pair with \(z_i=w_i=0\), independent first variations in \(z_i,w_i\) give \(b_j w_j^2+b_k w_k^2=0\) and \(c_j z_j^2+c_k z_k^2=0\). Swapping \(i,j\) gives the remaining two equations. Since all the displayed nonzero coordinates are nonvanishing, the entire solution is determined by \(b_k\). The product \(\ell_i\ell_j\) is a nonzero solution, proving the claim.

For fixed \(z\) write \(\ell=D(z)w\). The cross product of the images under \(D\) of two vectors with cross product \(z\) equals
\[
        n(z)=\operatorname{adj}(D(z))^\top z=(a x q_3,y q_2,t q_1),
\]
where \(q_1=x^2+y^2+t^2,\ q_2=a x^2+y^2+t^2,\ q_3=x^2+y^2/a+t^2\). Thus the first determinant is \(n^\top\operatorname{adj}(C)n\). After division by its proportionality constant the matrix in this expression must be diagonal by the three distinct mixed sign characters, and evaluation on the axes gives \(\operatorname{diag}(1/a,1/a,1)\). But
\[
       a x^2 q_3^2+(y^2/a)q_2^2+t^2 q_1^2-q_1q_2q_3
                     =-\frac{(a-1)^2}{a}x^2 y^2 t^2 .
\]
This contradiction proves CI. \(\square\)

**Theorem CU.** In [S4](small-dual.md) replace the requirement that the round harmonic sign operator be unitary on the two original volume spaces by the following weaker one. Upon the natural identifications with one product density by multiplication by the positive square roots of the two volume densities, the intertwiner is \(U\) and preserves the original unit. If the base dimension is at most two, this cannot give cyclic ambiguity. In fact the basic functions are heat invariant.

**Proof.** CS and CI give only the conic-cube case for the two vertical determinants. Consequently
\[
 f_+(b,z)=c(b)|B(b)z|^{-3/2},\qquad
 f_-(b,z)=c(b)|B(b)^{-\top}z|^{-3/2}
\]
with \(B\) positive definite symmetric of determinant one. The first matrix is smooth in the base because \(f_+^{-4/3}\) on the unit sphere gives its quadratic form up to scale, determined smoothly by six evaluations and determinant normalization followed by the positive square root. The second formula follows by the Fourier relation, including equality of the scalar factors. The projective map \(z\mapsto Bz/|Bz|\) has round volume Jacobian \(|Bz|^{-3}\), by polar coordinates. With \(T_B\) its half-density pullback, \(U T_B=T_{B^{-\top}}U\) by the ordinary Fourier change of variables on the homogeneous extensions. Make these two smooth fiberwise changes of coordinates in the respective models. Their new volumes are the same product density with base factor \(c^2\), and their unweighted intertwiner remains the round \(U\). S4 now applies. Since the changes preserve base coordinates, this proves the assertion in the original models as well. \(\square\)

The argument of CU only uses the symbols and determinants locally over the base until the final invocation of S4. Its two-sided determinant step is local. In particular one must not assume that a higher-dimensional competitor projecting to a dual projective-plane bundle has the Riemannian volume of that bundle: its projected density may differ, in which case CI has no second determinant input.

## 10. One nonround projective source suffices

**Theorem CN.** In [SH](small-dual.md) retain the Riemannian submersion of \(M=X\times\mathbb{RP}^2\), the smooth basic likelihoods with gradient algebra separating \(X\), the projective horizontal connection, and the full vertical bracket hypothesis at one point. Remove the round conditional-volume assumption completely. If \(\dim X\le2\), every equal-dimensional ordinary smooth heat competitor is a unique marked finite Riemannian covering of the source. The source is cyclic and hence is the unique cyclic smooth realization, even if the competing dimension was initially unspecified.

**Proof.** Let \(\sigma\) be round projective probability and \(f_b^2\,d\sigma\) the conditional probability volume of the given source fiber over \(b\), with \(f_b>0\). All \(f_b\) vary smoothly by coarea. As usual the projection onto the word space commutes with the horizontal half-density derivatives, their brackets, and their flows, by the first commutator and smooth-domain intertwining. Vertical bracket fields on a fiber have divergence taken in its conditional volume. Conjugating by multiplication by \(f_b\) changes their half-density derivatives to those for round \(\sigma\). This is an identity of first-order differential operators since the change of log density is \(2\log f_b\).

First prove cyclicity. Near the basepoint in the full bracket hypothesis, smooth base coefficients of finitely many vertical brackets furnish every fixed trace-free projective generator, by a nonvanishing matrix minor. Restrict to a smaller patch, extending the controlling functions by base cutoffs. In round coordinates for half-densities the word space contains the localized \(f_b\)'s since all base multiplications are available. Acting by the skew generators and averaging their compact rotations gives the localized nonzero fiber constant \(\int f_b\,d\sigma\), which is smooth and strictly positive. A base multiplier normalizes it on any smaller closed patch. The projective raising argument of [T, §3](transplant.md) gives all finite even harmonic sums there with smooth base cutoffs. Thus the full local \(L^2\) space is reached. Transport by horizontal half-density flows of base vector fields, whose positive Jacobians preserve the full supported spaces, reaches all of \(M\). This proves cyclicity for the nonround source.

For a competitor let \(J:L^2(M)\to L^2(N)\) be its word isometry. As in [TD, §10](transplant.md) it gives a smooth Riemannian submersion to \(X\), with fiberwise isometries \(J_b\) for the two conditional probabilities. Use the common projected base probability, which need not be ordinary base volume. In the source round coordinates set
\[
                   A_b v=J_b(v/f_b),\qquad A_b f_b=1.
\]
On the chosen patch the vertical brackets imply \(\mathcal D_{Z_S}A_b=A_bD_S\) for all trace-free projective generators, now using the competitor's actual fiber density on the left. The maps \(A_b\) are isometries with smooth outputs for smooth inputs. It is crucial that \(A_b1\) is strictly positive, despite the absence of any order assumption on \(J_b\).

Indeed every rotation \(R\in SO(3)\) is an exponential of a skew matrix of norm bounded by an absolute constant. Its action on \(f_b\) transfers to the half-density pullback of \(1\) by the corresponding smooth competitor flow. This is strictly positive, bounded below uniformly over the bounded set of skew matrices on the compact competitor fiber. Average over rotations. The left input becomes \(\int f_b\,d\sigma\), proving strict positivity of \(\rho_b=A_b1\). The argument works for embeddings as well as onto isometries. All flow identities here can be obtained on the fixed fiber by the global smooth intertwining applied to separated tests. In particular \(A_b\) acts continuously on smooth functions, by smooth extension of a fiber input and the global elliptic bounds.

Now \(\rho_b^{-1}A_b\) is a unital isometric embedding using the modified probability \(\rho_b^2\,d\mu_{N_b}\) on the competitor. The same change on the half-density derivatives gives exactly (T13) of [TR](transplant.md). On every component there is a projective map \(p_b\) with
\[
          A_b v=\rho_b\,(v\circ p_b)
          \quad\text{or}\quad
          A_b v=\rho_b\,((Uv)\circ p_b).                        \tag{CO13}
\]
The map is a submersion by the skew derivatives of \(p_b p_b^\top\) in TR, which span the projective tangent.

To propagate (CO13) along an arbitrary base path realized by horizontal flows, express the source transports in round coordinates on the two endpoint fibers. The source density factors then cancel the original conditional Jacobians, leaving a projective half-density pullback \(T_B\), since the underlying connection is projective. The base Jacobian is common and cancels as well. The identity \(UT_B=T_{B^{-\top}}U\) holds with the usual absolute determinant factor even without determinant normalization. Conjugating the two alternatives by the transports therefore gives precisely the same alternatives times a positive weight, and their maps remain submersive. Applying to \(1\) identifies the weight as \(A_b1\) at the new fiber. This proves positivity, (CO13) and submersivity everywhere by connectedness of the base. The global smooth matrix obtained by applying \((A_b1)^{-1}A_b\) to the rank-one coordinate projector distinguishes the disjoint spectral types, so connectedness of \(N\) gives a single choice and a smooth surjective submersion \(q:N\to X\times Y\).

In the direct case \(A_b f_b=1\) cancels the factor after returning to the original source measure. Thus \(J=q^*\) and the Laplacian identity gives a Riemannian submersion with minimal fibers. In the dual case put \(g_b=Uf_b\), which is strictly positive by \(A_b f_b=1\) and surjectivity. Then
\[
                J=q^* V,\qquad Vh=g_b^{-1}U(f_b h).
\]
The operator \(V\) is unitary onto the product with conditional probabilities \(g_b^2\,d\sigma\) and the same base probability. Its smooth inverse is \(f_b^{-1}U g_b\). The isometry of \(J\) identifies \(q_*\mu_N\) with precisely that target probability.

At equal dimension \(q\) is a finite smooth covering. The identity
\(\Delta_N q^*h=q^* V\Delta_M V^{-1}h\)
on all smooth functions shows, by restriction to each local inverse, that \(V\Delta_M V^{-1}\) is an ordinary Laplacian with the transported metric. Principal symbols identify these metrics on overlaps. Its probability volume is \(q_*\mu_N\), since the covering is now Riemannian. In the two natural reference coordinates the conjugating operator is exactly \(U\); hence CU contradicts cyclicity in this alternative. In the direct case we obtain the asserted marked finite Riemannian cover, unique by cyclicity. Weyl growth and the argument in §5 finish the proof. \(\square\)

The pointwise classification (CO13) still holds for larger competing dimensions, and in the dual case the induced operator is still differential by local sections. The proof here uses equal dimension specifically to infer the dual ordinary volume, as distinguished after CU.

## 11. Full rotation transport already suffices on a two-dimensional sphere or projective plane

There is no need to assume that the horizontal connection fields themselves are projective. It suffices to recover the **rotations** inside the available vertical fields.

**Theorem CR.** Let \(M=X\times Y\), where \(Y=S^2\) or \(\mathbb{RP}^2\), be a closed connected ordinary heat manifold with projection a Riemannian submersion to \(X\), \(\dim X\le2\). Assume the word space is cyclic and the smooth basic observations have gradient algebra separating the base. Assume that near each basepoint the three ordinary rotation fields of the displayed \(Y\) are smooth base-linear combinations of the vertical bracket and transport fields of CT. The metric, conditional volume on \(Y\), and vertical parts of the horizontal lifts may be arbitrary smooth ones. Every cyclic smooth competitor with continuous observations is marked isometric to the source.

For a rotational connection it suffices to have full rotation brackets at one point, because conjugation by horizontal flow transports the full rotation algebra onto itself and connectedness propagates the statement. The hypothesis is also met by full projective transport as in CN.

### 11.1. Recovering a common spherical harmonic coordinate system

Take a cyclic competitor \(N\). As in CT, it has equal dimension, a smooth Riemannian submersion onto \(X\), and a fiberwise word intertwiner, now unitary. Indeed apply the same conditional isometry argument to its inverse, with smooth restrictions in both directions. Write \(A_b\) in the source round half-density coordinates as in §10. For a coordinate rotation, the first commutator and bracket calculation gives a corresponding fiber field on \(N_b\) intertwining the two half-density derivatives. Integrating as in §10, every rotation is intertwined with the weighted pullback of a smooth diffeomorphism on \(N_b\), the weight being the positive square root of the Jacobian. These are genuine rotation actions. Conjugation by a unitary respects products, and a weighted pullback with nonzero weight determines its diffeomorphism, first on the unit and then by separation. Smooth dependence follows in exponential coordinates using the transferred linear combinations of fields.

The positive function \(\rho_b=A_b1\) from rotation averaging makes \(\rho_b^{-1}A_b\) a unital unitary intertwining ordinary rotations and ordinary pullbacks for the invariant probability \(\rho_b^2\,d\mu_{N_b}\). The latter action is transitive. Otherwise a nonconstant continuous invariant function separating two compact orbits, obtained by averaging, would contradict the one-dimensional source invariant space. A transitive \(SO(3)\) action on a smooth surface gives either the sphere or the projective plane. The isotropy has dimension one, its identity component is conjugate to the axis rotations, and its entire group is contained in their normalizer, which has just two components. Thus the normalized measure is round under an equivariant identification. The two possibilities have different rotation representations: the sphere has all degrees \(l\ge0\) and the projective plane precisely the even ones. Hence the competitor fiber is of the same type.

For clarity, the real spherical harmonics of each degree are irreducible and pairwise inequivalent, with only real scalar commuting endomorphisms. One elementary proof complexifies and uses the axial angular frequencies \(-l,\ldots,l\), each occurring once in harmonic homogeneous polynomials, with the infinitesimal raising and lowering rotations nonzero between successive frequencies. The latter follows from the rotation Casimir \(l(l+1)\) giving the squared raising coefficient \((l-m)(l+m+1)\) at frequency \(m\). Thus the normalized fiber unitary is a sign \(\sigma_l\) on every degree, with \(\sigma_0=1\), followed by the coordinate pullback.

The coordinates themselves are smooth globally. In the sphere case choose the antipodal convention so that \(\sigma_1=1\), and use the images of the three coordinate functions. In the projective case apply \(\rho_b^{-1}A_b\) to \(P=zz^\top\). Its value is a rank-one projector or \(2I/3\) minus such a projector. The disjoint spectra and connectedness give a single choice, recovering the smooth projective map. Smoothness here follows directly from the global smooth-domain intertwiner applied to the coordinate functions divided by \(f_b\), and to \(1/f_b\). Thus \(N\) is identified diffeomorphically with \(X\times Y\) over \(X\). In these coordinates the competitor half-density normalization is multiplication by \(1/\rho_b\), since \(\rho_b^2\,d\mu_{N_b}\) is round. Each harmonic sign is continuous in \(b\), hence constant. We have obtained a fixed rotation-equivariant unitary \(S\) with \(S|_{\mathcal H_l}=\sigma_l\), intertwining the two Laplace operators written against the common reference product probability.

### 11.2. A displacement lemma for second-order operators on the sphere

Consider any real differential operator \(B\) of order at most two on the sphere or projective plane such that
\[
                            S B S=\epsilon B,\qquad \epsilon=\pm1.
\]
Call \(d\ge0\) active if it has a nonzero block between some occurring degrees \(l,l+d\) in either direction. Then an active \(d\) occurs for all sufficiently large admissible \(l\) in the sense that \(\sigma_{l+d}\sigma_l=\epsilon\) there. Moreover on \(\mathbb {RP}^2\) any nonzero operator with \(\epsilon=-1\) activates \(d=2\).

Here is a proof. Take the symmetric and skew parts with respect to round volume. They retain the sign equation. Isolate individual rotation types \(j\) by averaging conjugations, which also preserve the sign equation. To detect a specified nonzero block this only uses ordinary finite-dimensional representation theory of the space of that block: some type and matrix entry in its rotation span survives. Equivalently Haar integration against matrix entries projects an operator to equivariant families \(B_v\) indexed by degree-\(j\) harmonics \(v\), preserving differential order and the sign equation. Indeed all finite-dimensional complex irreducible \(SO(3)\) types are the usual integer-degree harmonics, by the same axial raising and lowering argument, and the block projection is equivariant.

On \(S^2\) every such symmetric family is a linear combination with fixed real coefficients of
\[
    M_v,\qquad \Delta M_v+M_v\Delta,\qquad
    [\Delta,[\Delta,M_v]],\qquad [\Delta,Z_v],
       \qquad Z_v=(z\times\nabla v)\cdot\nabla .                  \tag{CO14}
\]
The last two are needed only at \(j\ge2\). For a skew family the list is
\(
                      [\Delta,M_v],\ Z_v
\)
for \(j\ge1\), and none at zero. To verify completeness, a real symmetric operator is determined by its symmetric principal symbol and its value on constants, and a real skew operator of order at most two by its vector field. At the north pole equivariance under axial rotations allows two scalar slots and a weight-two plane in the symmetric case, and a weight-one plane in the skew case. Since each positive weight occurs once with two real commuting parameters, the upper dimensions are four and two for \(j\ge2\), dropping exactly the missing weights for smaller \(j\). The displayed families realize those dimensions: the last two symbols in (CO14) give the trace-free Hessian and its quarter-turn in the weight-two plane up to nonzero factors. Nonvanishing of that Hessian at the pole follows by taking an axial frequency-two harmonic, whose leading tangential term is a nonzero multiple of \((z_1+i z_2)^2\) in oriented pole coordinates. The first two and the skew pair supply the remaining slots. For the projective plane lift the operators to \(S^2\) and keep the antipode-invariant families. This requires even \(j\) without \(Z_v\), odd \(j\) for the terms using \(Z_v\).

For \(d\ge0\) the multiplication family has a nonzero block from degree \(l\) to \(l+d\) precisely for
\[
              d\le j\le 2l+d,\qquad d\equiv j\pmod 2 .
\]
For \(Z_v\) the corresponding conditions are
\[
              d\le j-1,\qquad j\le2l+d-1,\qquad d\not\equiv j\pmod 2 ,
\]
with \(l,j\ge1\). One direct verification tests the integrals on powers of three complex null linear forms, of degrees \(l,l+d,j\), which span by rotation irreducibility. In a Gaussian integral, equivalent up to a positive radial factor to sphere integration at fixed total degree, pairings cannot be internal to any null power. This gives exactly the triangle and parity conditions for the first formula. For the second, differentiation leaves powers \(l-1,l+d,j-1\) times the linear form from the cross product of the first and third coefficient vectors. It must pair with the second power, so the triangle test now uses \(l-1,l+d-1,j-1\). In either calculation choose three null vectors with nonzero pairings and nonzero determinant, for instance \((1,i,0),(0,1,i),(i,0,1)\). All allowed pairings have the same product, so there is no cancellation.

Write \(E_l=l(l+1)\). In the symmetric family of multiplication parity the factor multiplying the nonzero multiplication block is
\[
                    A+B(E_l+E_{l+d})+C(E_l-E_{l+d})^2
\]
for constants \(A,B,C\). In the opposite parity it is a multiple of \(E_l-E_{l+d}\) times the \(Z_v\) block. The skew families give the analogous single factors. Thus an active displacement has a nonzero polynomial factor in \(l\), eventually nonzero on all allowed degrees. The sign conclusion follows. In particular for an anticommuting operator on the projective plane, any symmetric contribution with even \(j\) has zero diagonal, forcing \(A=B=0\). If it survives it has \(j\ge2\) and activates \(d=2\). A symmetric contribution with odd \(j\) can survive only at \(j\ge3\) and activates the same displacement. In a skew family a surviving even \(j\) gives the commutator at \(d=2\), whereas an odd \(j\) multiple of \(Z_v\) alone would have a nonzero diagonal and cannot survive. This proves the lemma.

### 11.3. The sign constraints

Write the two reference-measure Laplacians in local base coordinates with all base derivatives on the right. Each coefficient is a real vertical differential operator of order at most two. Corresponding coefficients are conjugate by the fixed \(S\), by testing arbitrary jets of the base factor in separated functions. Their half-sums and half-differences are the operators of §11.2. Thus each active displacement in any of these coefficients has a **single** sign \(\epsilon(d)\), determined by the large-\(l\) rule. A given displacement cannot be active for both signs, even at different base points. It follows that conjugation on every actual block, including low degrees, is by this same sign for its displacement.

On the sphere, if some odd \(d\) is active, compare \(d\) successive shifts by \(e\) with \(e\) successive shifts by \(d\) at a sufficiently large starting degree. Then
\[
            \epsilon(e)^d=\epsilon(d)^e,\qquad
                         \epsilon(e)=\epsilon(d)^e .
\]
Thus conjugation of all differential coefficients is either identity or conjugation by the geometric antipode. The two metrics agree under the corresponding diffeomorphism by their principal symbols. If no odd displacement occurs, the entire source operator commutes with the antipode. Its metric then has that fiberwise isometry, which fixes all measurements and contradicts cyclicity.

On the projective plane either every sign is positive, giving agreement of metrics, or \(d=2\) has sign \(-1\) by the lemma. Iteration gives \(\epsilon(e)=(-1)^{e/2}\) at every active displacement. Consequently replacing \(S\) by the round harmonic sign \(U\) still conjugates the differential operators exactly. It also carries the positive normalized source ground state to the positive target ground state. Indeed the real kernel is one-dimensional on each connected model, and \(U\) preserves integration in the common product probability, excluding the negative choice. Theorem CU rules out cyclicity in this case. This proves CR. \(\square\)

The equal-dimensional vertical rotations giving CR are a substantial hypothesis. The result does not exclude ambiguity on a base of dimension one with a three-dimensional fiber, or for all possible vertical transport algebras in dimension two.

## 12. Two four-dimensional tests outside full projective transport

Both examples have a flat two-torus base, projection a Riemannian submersion by declaring the displayed horizontal lifts orthonormal and perpendicular to the vertical spaces. Use the basic sine and cosine pairs in a strictly positive affine alphabet, or the single generic real analytic binary likelihood of [SD, §2](small-dual.md). The base multipliers are recovered in either case, hence QW is precisely the flat base.

**Three-point evaluation without a sphere.** Use a second flat two-torus as vertical fiber. List as \(V_j\), \(1\le j\le m\), a real basis of trigonometric vector fields of degree at most two in each vertical coordinate. Take
\[
                 H_1=\partial_1,\qquad
                 H_2=\partial_2+\sum_{j=1}^m\sin(j x_1)V_j.
\]
The first \(2m\) positive powers of \(\operatorname{ad}_{H_1}\) on \(H_2\) span all \(V_j\) with smooth base coefficients. The distinct nonzero roots \(\pm ij\) give an invertible differentiated Fourier Vandermonde matrix after complexification. At three distinct fiber points, to prescribe a vector value at one point and zeros at the other two, multiply a constant vector by a rescaled product of two functions
\(2-\cos(y_1-a_1)-\cos(y_2-a_2)\)
with \(a\) the two unwanted points. This gives (CO6). The volume is product, and the half-density fields of \(V_j\) operate on the reached smooth functions by the commutator argument. In particular for each vertical axis the complexified field \(e^{\pm i y_j}\partial_{y_j}\) sends a Fourier mode of label \(n\) to the shifted mode times \(i(n_j\pm1/2)\), never zero. Starting at \(1\) gives every Fourier mode, hence cyclicity. Section 6.1 gives a marked finite covering for every equal-dimensional competitor.

**Pure rotation connection with nonround conditional volume.** Let \(Y=S^2\), and let \(R_1,R_2\) be infinitesimal rotations about two distinct orthogonal axes. Take \(H_j=\partial_j+R_j\) with vertical metric \(e^{2\delta z_3}g_{S^2}\), \(\delta>0\). The vertical curvature and its two further horizontal brackets span the three rotations. In the round half-density coordinates the original constant becomes a positive multiple of \(e^{\delta z_3}\). This function has nonzero projection to every degree: integrating its product with the Legendre polynomial of degree \(l\) by parts \(l\) times using Rodrigues' formula gives a positive multiple of
\(\delta^l\int_{-1}^1 e^{\delta t}(1-t^2)^l\,dt\).
Thus the closed span of rotations of that vector contains every harmonic, by compact group projection and irreducibility. Localized base functions and the transferred rotation flows show that the word space is cyclic. CR gives marked rigidity against every cyclic competitor even though the original gradient rank stays two.
