# Fixed-scale placement at maximal transverse phase rank

**Geometric consequence and counterexample.** Sections 12–14 show that finite module rank forces every reached finite sum to be constant on each connected regular fiber component in codimension one, and in all codimensions with conformal horizontal transport. In codimension two this fails without the geometry: §15 gives an explicit rank-three reached module for which a pair of finite spectral letters sees additional drift. Section 15.3 proves sharpness of its one-clock minima for every parameter at every prescribed clock. Those letters are not a complete eigenband.

**Main result.** At transverse rank four and maximal transverse phase rank, the exact bounds are four directed under concentration and five reversible under the algebraic and order assumptions of §§1–2. The same hypotheses give the sharp rank and rank-plus-one bounds through rank three and in every rank for semidefinite twists. The ordering is automatic for semidefinite twists. Section 6 gives a direct way to descend formal spectral operators even on singular observation quotients. Sections 8–10 replace algebraic drift by a finite module and the scalar drift-measurability test, with the automatic order conclusion still valid for semidefinite twists. Section 11 gives a separate sufficient criterion at indefinite rational drift. In this chapter **rational drift** means rationality in the measured function field, not rationality of the coefficients of the kinetic form.

Use [PH and PAH](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/partial-actions.md) and [HQ, HA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/horizontal-spectra.md). The ambient connected closed smooth manifold \(X\) may have dimension \(d\) strictly above the differential rank \(e\) of the measured gradient algebra \(\mathcal A\). Write \(\mathcal H\) for the reached Hilbert space and \(\mathcal W\) for its finite spectral sums. The horizontal phase dimension is \(s=e\). On a regular chart take the transverse kinetic matrix \(S\) and integral phase periods as in HQ. The generic time line is dense, so \(\ker S\cap\mathbb Q^e=0\). All original differential words applied to one have finite spectral support.

Assume only that the drifts \(Lu_i\) of one independent gradient tuple \(u=(u_i)_{i=1}^e\) are **algebraic over** \(\mathcal K=\operatorname{Frac}\mathcal A_\mathbb C\), in the sense of HA. They need not be single-valued functions of the transverse tuple, and different connected components may have different densities. The rational case includes an invariant finite span of eigenletters attaining rank \(e\) somewhere. The coefficient issue is separate from ambient ellipticity and from the rank \(s\).

## 1. Linear preparation cost from a transverse chart

Use \(W_j\) for the half space from \(1\) through at most \(j\) original multiplications interleaved with arbitrary numerical spectral projections, and \(V_R\) for all reached energies at most \(R^2\).

**Theorem AP.** Under the algebraic drift assumption,
\[
                         V_R\subseteq W_{\lceil C R\rceil}
                                \quad(R\ge1).                    \tag{AP1}
\]
This part uses the regular local geometry of PAH and algebraicity, without requiring \(s=e\).

**A finite module of samples.** Every member of \(\mathcal W\) on a fixed generic regular branch lies in a common finite extension of \(\mathcal K\), by the separable differentiation and Laplace chain rule of HA §8.1. Relations over \(\mathcal K\) obtained on the branch hold wherever their denominators are defined on \(X\). Indeed clear denominators in \(\mathcal A_\mathbb C\). Products of one gradient expression with any member of \(\mathcal W\) lie in \(\mathcal W\), so the cleared linear relation extends globally by finite spectral unique continuation. The same argument gives an injective restriction on the module of fractions: each numerator is one finite spectral sum. Consequently \(\mathcal K\mathcal W\) has finite dimension over \(\mathcal K\). Choose a finite spanning list \(w_1,\ldots,w_b\) from \(\mathcal W\), including the real and imaginary parts so that the list can be taken real.

As in PAH §2 take the finite gradient tuple \(J=(1,F,u,\Gamma(u,u))\) and simple graph locus, adding the finite discriminant and leading-coefficient exclusions needed for the drift equations after clearing denominators. Choose an interior regular graph box. The proper submersion over a smaller \(u\)-box has finitely many components, with the drift and all reached sums analytic functions of \(u\) on each component by the algebraic branch argument. To localize to the chosen graph, restrict first to a small neighborhood of its \(J\)-value. Near that value the graph is unique by the simple root equations. Compactness and the positive coordinate Gram determinant permit a smaller closed \(u\)-box with its full graph preimage inside this neighborhood, disjoint from any other sheet in the \(J\)-image. In particular the full preimage of a sufficiently small ball in \(J\)-values lies in the resulting component boxes. Points on different components over the same graph need not be identified.

Let \(W(y)\) denote the finite matrix of branch values of the \(w_i\), with one row per component over \(y=u\). Every reached spectral vector \(f\) has a value column in its span almost everywhere because the coefficients in a cleared module relation are the same rational functions of \(J\) on this whole graph. Restrict to a smaller box where the rank is constant and a maximal minor is invertible. Continuity gives the same span identity everywhere there. Using the indicated rows and columns of the minor gives analytic coefficients \(a_i(y)\) such that
\[
                        f=\sum_i a_i(u) w_i                       \tag{AP2}
\]
on all the selected components. The inverse minor extends holomorphically to a fixed smaller complex box. No pointwise rank equal to the abstract field rank is being presumed. The covering and the selected expressions are fixed independently of the spectral frequency.

**Analytic upper bound and smooth lower bound.** For a real normalized reached eigenfunction of frequency at most \(R\), the common components in (AP2) have supremum \(\le \exp(CR)\) on a fixed complex polydisk. Indeed the branch operators \(-A^{ij}\partial_i\partial_j+(Lu_i)\partial_i\) have analytic coefficients on the regular box and positive definite real principal metric. For the local analytic elliptic estimate apply it to \(e^{\sqrt{\lambda}t}f(y)\) with the additional negative second derivative in \(t\). This is a solution of a fixed analytic elliptic equation on a product box. The real supremum there is bounded by a polynomial in \(R\) times \(e^{CR}\) by ambient smooth elliptic regularity. The local analytic derivative estimate used in [SC §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/lead_scale.md) thus gives a fixed-radius disk and the asserted bound, also for the \(a_i\) after matrix inversion. Only the transverse box is required to be analytic.

On each fixed nonempty open subset of \(X\) the squared integral of the normalized eigenfunction is at least \(e^{-C' R}\). Here the real doubling estimate used in SC is the smooth-metric estimate. One can use the harmonic lift \(e^{\sqrt{\lambda}t}f(x)\) on fixed product balls and propagate the three-ball inequality over finitely many such balls to the whole compact manifold. The global upper bound on that product region is \(e^{C R}\) while some ball has norm at least \(e^{-C R}\). This uses no analytic extension of the ambient metric.

**Cutoff.** Choose the center \(J_0\) in the smaller box and \(b_0=1-c|J-J_0|^2\) with \(c>0\) so small that \(0\le b_0\le1\). Taylor approximation of the \(a_i\) to degree \(m\) on a smaller real box, followed by (AP2), gives
\[
    P_m=\sum_i p_{i,m}(u)w_i,\qquad
    \sup_{\mathcal O}|P_m-f|\le e^{C R-\gamma m},\quad
    \sup_X|P_m|\le e^{C R+C_1m}.
\]
Here \(\mathcal O\) is the full preimage of a small \(J\)-neighborhood, containing all components over the center. The global bound uses boundedness of \(u,w_i\). Choose \(L_0\) so that \(b_0^{L_0}\le e^{-C_1-\gamma}\) outside \(\mathcal O\), then a nonempty smaller open set with \(b_0^{L_0}\ge e^{-\gamma/2}\). As in SC,
\[
          \int_X f b_0^{L_0m}P_m
                    \ge e^{-C'R-\gamma m/2}-2 e^{C R-\gamma m}>0
\]
for \(m\) a sufficiently large fixed multiple of \(R\). The \(w_i\) have fixed preparation cost. Every factor in \(J\) has fixed multiplication cost by the double commutator. Thus \(b_0^{L_0m}P_m\in W_{O(1+m)}\). Orthogonality in each reached energy proves (AP1). \(\square\)

## 2. A common chamber for a finite algebraic drift

Use the coefficient field on one chosen regular transverse component of HA §8.1. Require at first a **safe direction** \(\xi\in\operatorname{im}S\) with rationally independent coordinates: all entries of the logarithmic drift one-form (HQ4) have nonpositive leading order there for one series embedding of the angular field. This condition uses just a finite algebraic field and the transverse cometric on one torus. We give several automatic cases below.

**Lemma AS.** There are one integer \(N_0\), a finitely generated additive monoid \(D\subseteq N_0^{-1}\mathbb Z^e\) with strictly positive \(\xi\)-weights on its nonzero generators, and an open ball about \(\xi\) on which all the following hold simultaneously.

* The reached algebraic sums have compatible expansions supported in finite unions of translates of \(-D\). Their order functions are convex and piecewise linear. The same systematic choice of sheet is used throughout the ball.
* The transverse Laplacian never raises order, and at index \(m\) its diagonal value is
\[
                Q(m)=m^t S m+b\cdot m,\qquad
                               b\in\operatorname{im}S\ \text{real}.   \tag{AS1}
\]
All lower shifts belong to \(-D\). Each fixed real multiplier in a chosen finite set of gradient expressions has one top shift and all its other shifts subtract elements of \(D\).

Here is a justification of the common monoid beyond the separate-direction construction of HA. Call a series admissible if its support is contained in a translate of a finitely generated monoid of strictly negative shifts on a fixed rational lattice. A finite union of such supports is allowed. Every subset of one such support is contained in a finite union of translates of the same monoid **based at points of that subset**. Indeed lift its indices to the nonnegative integral tuples of generator coefficients. The componentwise minimal tuples are finite by the elementary increasing-subsequence argument in each coordinate, and each tuple dominates a minimal one. Consequently any nonzero admissible series is its top monomial times a series \(c+\) strictly negative terms in a finitely enlarged negative monoid. The inverses obtained by geometric series, finite algebraic operations and logarithmic variable derivatives are admissible as well.

The splitting algorithm of HA §8.2 stays in this class. More explicitly, remove the next-to-leading coefficient of a monic polynomial by translation. If the remaining polynomial is a pure power the root is known. Otherwise rescale its variable by a rational monomial so every coefficient has nonpositive order and at least one term below top degree has order zero. Take the largest of the finitely many leading weights divided by the corresponding positive degree deficits. The reduced complex polynomial has at least two distinct roots: a sole repeated root would have to be zero since the next-to-leading coefficient vanishes. Split it into two coprime monic factors. The Hensel corrections use the inverse of a coefficient matrix with invertible constant part, and never leave the common finitely generated negative monoid of the normalized coefficients. The errors double in strictly negative order norm at each step, so each coefficient stabilizes in the same monoid. Repeating on smaller degrees gives a finite tree of enlargements and one fixed denominator. This proves admissibility for the generating algebraic drift branches with the chosen embedding. One may equivalently take the corresponding root of a primitive element as in HA.

The finitely many comparisons used for the drift entries, the rational principal matrix and the multipliers persist on a small ball where all of the final monoid's nonzero generators keep strictly positive drop. Every identity in the expansions persists by equality of coefficients. The top symbol (HQ2), closed-form argument (HQ4) and chain rule give (AS1), with reality forced by the independent attained labels as in HQ. Every actual differential word now has support of the indicated form, and projections are polynomial interpolation in \(L\) on actual finite spectra. The order function is a finite maximum of linear functions on the ball by the subset observation. No common bound on the size of the translating indices of arbitrary words is needed. \(\square\)

**Automatic cases.** Positive semidefinite \(S\) works in every transverse dimension: the lexicographic choice in HQ §4 can be taken in \(\operatorname{im}S\), since it uses \(P=S\). It works for the finite list of candidate rational exponents in HA §8.3 as well. For nonsingular \(S\) the ordering condition (HQ7) is sufficient with no further restriction. More generally the same proof works if that ordering matrix \(P\) has image contained in \(\operatorname{im}S\).

There is a separate case useful for singular twists. If \(\operatorname{im}S\) contains at most one rational line, a safe direction always exists. Any genuinely positive drift exponent \(\delta\) has \(q(\delta)\ne0\) and \(h_\delta=S\delta/q(\delta)\) rational by HQ §3, with the rational denominator variant of HA. If there is no rational line this is already impossible. Otherwise fix a nonzero rational generator \(u\) of the line. Then \(h_\delta=u/(u\cdot\delta)\). Choose a **real** gradient Laurent polynomial with a nonzero exponent pairing with \(u\); this is possible by the rank assertion and taking real and imaginary parts. Its maximum \(u\)-weight is strictly positive by symmetric support. Take \(\xi\) in \(\operatorname{im}S\) sufficiently close to \(u\) that its top exponent still has positive \(u\)-weight and every possible offending \(\delta\) with \(\xi\cdot\delta>0\) has \(u\cdot\delta>0\). There are only finitely many candidates, and each under consideration has \(u\cdot\delta\ne0\). Rationally independent such directions exist by the absence of a rational radical. This contradicts (HQ6) for the chosen polynomial. In particular **every singular \(S\) in transverse dimension at most three is covered**: a rational two-plane in a rank-two image in dimension three would have a rational normal in the kernel.

## 3. Uniform propagation and a finite alphabet on the reached space

Assume AS for the remainder unless otherwise stated. After a fixed common rational rescaling of the label lattice, write it as \(\mathbb Z^e\). All estimates below use its new coordinates and the corresponding transformed \(S,b\).

**Theorem AL.** The following hold:
\[
 \begin{split}
       V_R&\subseteq W_{\lceil C R\rceil},\qquad
                     W_j\subseteq V_{C(1+j)},\\
       |m|&\le C(1+\sqrt\lambda)
                    \quad\text{for every occurring echelon label at }\lambda,\\
       |\sqrt\lambda-\sqrt\mu|&\le C j
              \quad\text{for a nonzero numerical block of cost }j .
 \end{split}                                                     \tag{AL1}
\]
The actual reached dimension of \(W_j\) is comparable to \((1+j)^e\). There is a finite alphabet of shifts for each fixed measured or auxiliary gradient multiplication in the sense of TS, and every nonzero numerical path has a lift as in TL with \(Q\) given by (AS1).

**Proof.** The first inclusion is AP. On a compact smaller direction ball in AS, every original multiplication raises order by at most \(C_0\). Numerical projections and arbitrary scalar numerical multipliers on finite spectra cannot increase it. Thus \(n_\xi(f)\le C_0j\) on \(W_j\). A projected word \(U1\) of this length pairs nontrivially with any given nonzero \(f\in W_j\) for a suitable \(U\), since such words span. Applying \(P_0U^*\) gives the reverse bound. These are continuum adjoints and use no discrete reversibility. AS gives convex profiles on the ball for the entire countable family of words. Difference quotients on a still smaller ball bound every occurring slope by \(C_1j\). The diagonal identity (AS1) then proves the second inclusion. Apply AP on each energy level to get the label estimate.

For the last inequality use the profiles of the ranges of a nonzero block \(T\) and its adjoint, exactly as in [LF](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-label.md). They differ by \(O(j)\), and their gradients are bounded by \(C(1+\sqrt\lambda+\sqrt\mu)\). The integrated difference identity now has the second factor \(S\nabla(F+G)+b\) in place of the determinant drift. Positivity of the convex Hessians after interior convolution gives \(|\lambda-\mu|\le Cj(1+\sqrt\lambda+\sqrt\mu)\), yielding (AL1). The proof uses no positivity of \(S\). The number of labels of \(W_j\) is \(O((1+j)^e)\) by echelon elimination, with the lower bound from the independent leading products of HQ. Even on different actual drift sheets the leading coefficient in the selected germ is one complex scalar and the restriction is injective.

In the formal eigenseries at a generic label \(x\), all lower terms subtract elements of \(D\), and the indicial divisors \(Q(x-w)-Q(x)\) are nonzero affine polynomials for every nonzero rational \(w\). Thus the construction of TS goes through. For each fixed surviving generic shift \(w\), projection of the additive monomial family at high generic labels \(m\) realizes an actual nonzero block to \(Q(m+w)\). On the open subcone where \(m^t Sm>0\), the last bound of (AL1) gives \(|Sw|\le C\) exactly as in TS. Such a subcone exists since the independent monoid is attained, its leading quadratic is nonnegative there by dilation and the quadratic cannot vanish identically. The choice \(\xi\in\operatorname{im}S\) bounds \(|\xi\cdot w|\), proving finiteness in the strictly decreasing monoid. In particular this conclusion is unaffected by the infinite algebraic lower tails.

In the finite truncations used for TL the Laplacian matrix entries are polynomial in the common perturbation of lattice exponents, even for algebraic angular coefficients, since only finitely many fixed series coefficients enter and differentiation acts by the exponent. The triangular eigenbasis is rational in the perturbed exponents. The same high Hermite zeros kill all projected paths whose unperturbed diagonal energies do not match. The initial and terminal preparations for a nonzero path cost \(O(1+\sqrt\lambda+j)\) by (AL1). Consequently there is a simultaneous integer lift of that path with indices of that same size. This proves the claims. \(\square\)

## 4. The linear drift need not have rational center

For the upper test choose any real \(c\) solving \(Sc=-b/2\), so \(Q(x)=q(x-c)-q(c)\), \(q(x)=x^tSx\). An irrational \(c\) prevents the literal coefficient splitting in TP2 as written for a rational center. The following modification restores all the needed conclusions. Let
\[
      S=\sum_l \gamma_l S_l,\qquad b=\sum_l\gamma_l b_l
\]
in one rational basis for the entries of both, with rational symmetric \(S_l\) and rational \(b_l\).

Use the exhaustive preferred pattern \(u_i\) of [TP](angle.md). Any competitor \(v_i\) giving \(Q(x+v_i)=Q(p+u_i)\) at integral labels must satisfy the equalities separately for \(Q_l(m)=m^t S_l m+b_l\cdot m\). For generic \(p\), the same linear relations argument forces \(v_i=A u_i\) with \(A\) invertible rational. The stacked equations in the differences have full column rank for \(x\), since the \(S_l\) have zero common kernel by (TS1) and rationality. They give a rational affine solution \(x=R p+r\). Substitute into the full equations and discard exceptional proper polynomial loci as in TP. Comparison of quadratic terms and of the linear parts of differences yields
\[
                   R^t S_l R=S_l,\qquad A^t S_l R=S_l .
\]
The latter forces \(R\) invertible, then \(R=A\). The coefficients of degree one in the initial equations give
\[
                       2 A^t S_l r+A^t b_l=b_l.
\]
For each possible \(A\) this determines at most one translation \(r\). Every actual affine map so obtained preserves \(Q\), and its linear part permutes the finite alphabets.

For a reversed test the linear part sends each preferred alphabet to its negative. Include all affine rational \(Q\)-isometries with linear part in the finite group generated by those permutations and \(-I\). They still form a finite group: the kernel consists of rational translations \(r\) with \(Sr=0\), hence only zero. There is a rational fixed point \(c_*\) by averaging, which need not equal \(c\). Folding and path lifting use \(c_*\). Representatives of integer inputs have bounded denominators. Whenever the original coercivity estimate is needed on these representatives it persists by finiteness and invariance of \(Q\).

The generic preliminary offset, finite truncation and bounded-rank arguments of TP now give real probe spaces \(U_m\) spanning the numerical levels. A nonzero pairing through a product of length \(j\), with numerical projections, implies quotient displacement \(O(1+j)\) for these finite affine orbits. Indeed the lifting and bounded losses proven in AL are the only analytic inputs required in the probe proof. A reverse lifted test involving negative alphabets uses one of the affine isometries just described; the existence of a rational affine lift of \(-I\) itself is not assumed.

## 5. Sharp lower bounds and orthogonal grids

**Theorem AG.** In the setting of AL the one-clock lower bounds are \(e\) directed under stationary concentration and \(e+1\) reversible. Under the usual complete-band implementation hypotheses these are the exact minima, for a compact interval of positive times and for a single tick with all words, in each of the following cases:

1. \(S\) has no nonzero rational isotropic vector, including every positive semidefinite twist here.
2. \(S\) has positive index one.
3. \(e\le3\).

The rank of the actual gradient algebra is used. Full ambient rank and equality of the reached space with the \(L^2\) space of the gradient quotient are not assumed. The safe direction in §2 is part of the assumptions, with its automatic cases there.

**Lower bounds.** Use the window \(V_M\) in AL and the calculation of [TO](angle.md), or the short-block version in [AT4](review-angle.md). Every whole nonzero path has a common lift with the required \(O(1+M+j)\) bound by AL. At the auxiliary gradient factors include all expanded partial shifts. The fixed first independent cumulative displacements, repeated tests for their quadratic pairings, and long-run Laurent masks use the identity
\[
                   Q(x+u)-Q(x)=2u^t Sx+Q(u).
\]
There is no requirement on the arithmetic of the linear term. All relations on shifts are over the rational lattice, rescaled once in AS. On the quotient by the interpolation defect space the degree-\(O(M)\) interpolation and compression of powers into \(O(\sqrt M)\) ticks apply exactly as in TO. In the short-prefix bound replace every centered difference row by \(2u^t S_l x+u^t S_l u+b_l\cdot u\), using the splitting of §4. The stacked rows have full rank. Thus the original lift has norm \(O(1+\sqrt\lambda)\) at the testing start, where \(\lambda\) is the original input energy. On the surviving fixed translates of the totally isotropic space \(Q\) grows at most linearly. This again leaves only bounded starting energies, removed apart from the unit by a fixed heat polynomial. The selector, the independent columns from the leading products and the stationary and reversible cuts of TO give the stated bounds with \(e\) in place of the ambient dimension. These are conditional one-tick conclusions for continuum models with the stated local spectral assumptions; the assumptions are not deduced from the lone tick.

**Equal-energy clusters.** Use the finite affine probe orbits in §4. At one numerical energy connect probes whose ranges are not orthogonal and identify equal orbits. A path in this graph lifts successively to representatives of its orbits with bounded differences in a fixed rational lattice. Center at \(c_*\) for the group action. In the new coordinates the form is \(q(x)+l(x)+c_0\) with a fixed linear form and constant. In a fixed finite-step path, every displacement \(u\) from its start \(x\) satisfies
\[
                       2u^t Sx=-q(u)-l(u).                       \tag{AG1}
\]
The proof of TC for case 1 therefore applies with no change to the rank estimate. In case 2 any repeated restriction of the functional \(v\mapsto v^t Sx\) on the span of the steps gives a nonzero null displacement \(z\) orthogonal to the initial point after translating by the true center \(c\). The orthogonal of a nonzero null vector with \(Sz\ne0\) has nonpositive quadratic restriction when the positive index is one, by the two-dimensional hyperbolic splitting modulo the real kernel. Thus the energy is at most \(-q(c)\). All those low levels together have finite dimension. On the remaining levels every component has bounded size by the bounded-prefix argument of TC. Orthogonalize each component span and fold the finite affine group about \(c_*\) as in TC.

For case 3 use [AT7](review-angle.md). To clarify the role of the translation, its finite-step pigeonhole proof replaces the right side for a spanning pattern by (AG1). A repeated pattern gives a nonzero rational radical displacement \(z\) and \(2z^t S x=-l(z)\). Thus all starting labels of sufficiently long simple paths lie within bounded distance of a finite list of **linear** hyperplanes \(\ker(z^t S)\). In dimension at most three the restriction of \(q\) there has rank at most one since the hyperplane contains its radical vector \(z\). In dimension two a null radical line has zero restriction, and in dimension one (TS1) excludes any null vector. By AL the nonpositive cases have bounded labels. On the remaining planes \(\sqrt{Q(m)}\) differs by \(O(1)\) from the absolute linear square root of the restricted quadratic on the projection of the centered label. Indeed the linear term and the bounded correction change the square by \(O(1+|m|)\), and \(\sqrt{Q(m)}\gtrsim |m|\) on large actual labels.

The cone fold and the height filtration of AT7 now apply verbatim about \(c_*\). For each energy the filtration is generated by words from probes of height plus a fixed large multiple of length at most the filtration index. The pairing estimate in §4 puts each orthogonal difference in a bounded height strip when tested against probes. Components of bounded diameter reduce the filtration, and the other layers are placed at their numerical square-root frequency and their layer number, with last coordinate zero. The rank-one hyperplane square roots give bounded occupancy by the invertible pieces of the fold; the paired word estimate, the adjoint filtration inclusion and AL give bounded edge displacement. All these constructions use orthonormal bases of actual numerical eigenspaces.

**Positive implementation without a positive reached projection.** A proper reached space need not visibly have a positive heat kernel. It suffices to adjoin finitely many invisible low eigenfunctions in the implementation. Let \(D_0\) exceed the measured cutoff and put
\[
       \mathcal H'=\mathcal H\ \oplus\
               \bigoplus_{\lambda\le D_0}
                       \left(E_\lambda(X)\cap\mathcal H^\perp\right).
\]
On any prescribed compact time interval bounded away from zero, including the required auxiliary half-times, its heat kernel is uniformly positive for sufficiently large \(D_0\). Indeed the omitted terms are a tail in the ambient heat expansion, converging uniformly and absolutely by the ambient smooth sup norm and Weyl bounds. Use the same basis on the reached summand and any real orthonormal basis on the finite complement. Compress the multiplications to \(\mathcal H'\). The reached summand reduces all these operators, so this leaves every measured word on \(1\) unchanged. The complete low band remains the ambient one. The added indices can all be put at the origin since there are finitely many and they have no edges to the reached part.

The [directed implementation](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization.md) now uses precisely these compressed triple matrices and the uniformly positive truncated kernel. For [the reversible construction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) use the same eigenfunctions and the ambient probability for cubature, with grid padding as in [PF](frames.md). The identities involving multiplication only require the compressed triple entries; they are composed on the reducing reached summand. All heat and sup-norm sums used in either proof are bounded by the corresponding ambient estimates, and the finite enlargement is chosen once before the later cutoffs. This proves AG. \(\square\)

## 6. Polynomial multipliers descend by clearing on the right

Here is a replacement for global geometric continuation of [R3](rational-four.md) on a singular transverse quotient. It also shortens that step at full rank. There is no hypothesis that the transverse sheet extends to a complete Riemannian manifold.

Let \(\mathcal D\) be the real differential word algebra generated by \(L\) and multiplications by the measured functions. It contains all gradient multipliers. Use one generic real regular transverse branch on which \(\mathcal W\) restricts injectively. In local variables \(u_i\),
\[
 L=-w^{-1}\partial_i(w A^{ij}\partial_j),\qquad
 h=w^{1/2},\qquad
 h Lh^{-1}=L_0+V,\qquad L_0=-\partial_i(A^{ij}\partial_j).
\]
The density is the smooth positive branch density. The logarithmic derivatives of \(h\) are algebraic over the real gradient fraction field \(K\) by (HQ4). Thus \(V=-L_0 h/h\) is algebraic over \(K\), even if \(h\) itself is transcendental. Work in the differential field \(K_1=K(V)\), finite algebraic and closed under the coordinate derivatives. Write \(\mathcal D'=h\mathcal D h^{-1}\) on this branch.

**Lemma AC.** For any finite-order differential expression \(T'\) over \(K_1\) there is a nonzero real \(a\in\mathcal A\) for which \(T'M_a\) belongs to \(\mathcal D'\) on the patch. One may take \(a\) to be a square, strictly positive almost everywhere on the ambient manifold.

**Proof.** Adjoin the inverses of nonzero real gradient multipliers to \(\mathcal D'\). The commutators with the \(u_i\) of \(L_0+V\) are \(-2A^{ij}\partial_j-\partial_j A^{ji}\), with the last term meaning the derivative of the coefficient. The inverse Gram matrix and those scalar entries are in \(K\). This supplies every coordinate derivative, then multiplication by \(V\) by subtraction. Since \(V\) is algebraic, all of \(K(V)\) is obtained by addition and multiplication from \(K,V\). Thus every \(T'\) in the statement is in this localization.

The localization can be cleared on the right, without assuming that the denominators commute with the words. For a word \(P\) of differential order at most \(l\) and a denominator \(a\), repeated commutation gives
\[
                M_{a}^{-1} P M_{a}^{l+1}
                    =\sum_{j=0}^{l}\binom{l+1}{j}
                      M_{a}^{l-j} C_j,\qquad
            C_0=P,\quad C_{j+1}=[C_j,M_a].
\]
Indeed the next commutator is zero. All terms on the right belong to the unlocalized algebra. This identity combines two right fractions into one, and sums use a common product denominator. A final multiplication by the denominator itself gives a square. Nonzero gradient expressions vanish only on a null set by finite spectral unique continuation. \(\square\)

**Theorem AD.** Let \(T\) be a finite-order formal triangular differential operator on the selected angular chart, commuting with the reached Laplacian, with a real differential quotient
\[
                           D_* T=D_p,\qquad D_*,D_p\in\mathcal D,
                                                                    \tag{AD1}
\]
where \(D_*\) is nonzero as a transverse differential expression. Suppose \(T\) is formally symmetric for the transverse volume on the regular branch. Then \(T\) defines a real symmetric operator on each actual reached energy with its indicated formal action, including at resonant integer labels.

**Proof.** The scalar division in [R3](rational-four.md) works over a finite algebraic coefficient field as well. Compare the highest differential symbols in (AD1), divide by a nonzero full-column minor of multiplication by the symbol of \(D_*\), subtract, and descend in degree. In the angular chart this makes \(T\) a genuine differential expression over the angular algebraic field. The formal series embedding is injective, and this division expresses the coefficients in the embedded field, so all the identities hold on the original branch as identities of local differential operators. Pass to \(u\)-coordinates and conjugate by \(h\). Both factors \(D_*',D_p'\) have coefficients in \(K_1\), so the same unique division gives \(T'=hTh^{-1}\) over \(K_1\). The quotient is real in the ordinary derivative convention. In particular division makes no assumption about a globally analytic ambient operator.

Use AC and conjugate back to obtain a genuine global word \(A_*\in\mathcal D\) whose transverse expression is \(TM_a\), with \(a\ge0\) and positive almost everywhere. Formal word reversal gives another word \(A_*^*\) with local expression \(M_a T\): the actual gradient multipliers and the actual \(L\) are symmetric for this density on the box. This step only uses a formal adjoint identity on the patch.

For a reached energy \(E_\lambda\), the finite-dimensional map \(P_\lambda M_a|_{E_\lambda}\) is positive definite by the choice of \(a\). Hence for any \(f\in E_\lambda\) take \(v\in E_\lambda\) with \(f=P_\lambda(av)\). On the finite spectrum of \(av\) the projection is a polynomial in \(L\). Choose it simultaneously on the spectrum of \(A_*v\), also finite. Since \(T\) commutes locally with \(L\), we obtain an identity of actual germs
\[
                     T f=P_\lambda A_* v .                     \tag{AD2}
\]
This is the restriction of a globally smooth reached vector at the original energy. Its uniqueness follows from injectivity of restriction. Thus the local formula extends to all the true finite energy spaces, with no need to estimate a singular inverse of \(M_a\). Once this is proved, \(A_*^*g=aTg\) holds globally for every reached eigenvector \(g\): both sides are finite spectral sums agreeing on the chosen patch. For \(g\) of energy \(\lambda\),
\[
        \langle Tf,g\rangle=\langle A_*v,g\rangle
                    =\langle v,aTg\rangle=\langle f,Tg\rangle .
\]
This proves the assertion. \(\square\)

The use of \(K(V)\), rather than adjoining the drift coefficients as free multipliers, matters. In the gauged coordinates the commutators directly recover \(L_0\) and the scalar potential, and these are all the field elements needed for the division. In particular the proof does not assume a first-order drift is itself a measured multiplication.

## 7. Dimension four, including a singular transverse twist

**Theorem A4.** Under the hypotheses of AL, with \(e=s=4\), the directed and reversible dimensions in AG are exactly \(4\) and \(5\), respectively, under the same implementation assumptions. No arithmetic or extra commutation hypothesis on \(S\) is needed. The leading direction condition of AS and the algebraic drift hypothesis remain in force. The invisible dimension \(d-e\) is arbitrary.

The proof uses AD, [R1–R6](rational-four.md) and the quotient-space observation in [rational-end §1](rational-end.md). We specify the parts affected by a possibly irrational drift, a singular physical quotient and the real kernel of \(S\).

### 7.1. The formal quotient construction

Use \(c\) as in §4 and \(\pi:\mathbb R^e\to V=\mathbb R^e/\ker S\). The induced form \(\bar S\) is nonsingular. Set \(z=\pi(x-c)\), so \(Q(x)=\bar q(z)-q(c)\). The projection of the lattice is injective as an additive group by (TS1), whether or not it is discrete in \(V\). Denote by \(G\) the finite linear group of rational \(S\)-isometries permuting the scattering alphabets and put \(G^\pm=\langle G,-I\rangle\). In this paragraph these are linear groups. They act on \(V\).

Take an exhaustive preferred pattern with cumulative displacements \(u_i\). Its projected increments span \(V\). The numerical energy differences therefore recover \(z\) by an affine map. For a competing pattern \(v_i\) use the same polynomial elimination as R1 with the projected displacements. A deficient pattern in \(V\) can be eliminated by an affine equation. If a spanning competitor cannot be eliminated, its projected pattern is the image of the preferred one by a single linear \(\bar S\)-isometry, by comparing the initial centered quadratic and all differences. This isometry lifts to a rational element of \(G\). Indeed it carries every projected alphabet into itself by exhaustiveness; the images specify the corresponding integral shifts uniquely. Every rational linear relation among the shifts is preserved since its projected image is zero and the rational kernel is zero. Their real span is the full original space. Thus the lifted rational map is well-defined and invertible, permutes the alphabets and preserves \(S\) because it has the prescribed quotient action. Distinct shift patterns have distinct energy lists at generic \(z\) by injectivity on the lattice. The additional interpolation of R1 therefore makes \(D_*\) nonzero as a transverse word. For every real \(G^\pm\)-invariant polynomial \(P\) on \(V\) the formal multiplier \(p(x)=P(\pi(x-c))\) has the word quotient (AD1), with the same \(D_*\).

### 7.2. Crossing the poles and the drift in the adjoint

The proof of TJ applies over the generic formal label field after replacing \(x\) by \(x-c\). All indicial equations concern integer differences. At a null hyperplane the resonant loss lattice \(\{w:Sw\in\mathbb R Sb\}\) can have rank greater than one; the translated-primary-basis proof of TJ uses precisely that lattice. It uses only finite lower truncations, the alphabet and (TS1). At a non-null hyperplane the pole is simple, and except at finitely many \(b\) the action on \(V\) of a member of \(G\) is its \(\bar S\)-reflection. None of these arguments uses a real-geometric differential continuation.

If
\[
           p(x)=p(x-b)\quad\text{on } 2b^t S(x-c)=q(b)
                   \quad\text{for every actual pole }b,          \tag{A41}
\]
the residue cancellation of R2 gives a differential operator \(R_p\) of order at most \(\deg p\) in formal angular coefficients. This proof compares polynomials in \(x\) at each loss and uses no rationality of the infinite series coefficients. AD1 and the division in AD identify it as an actual local operator over the angular algebraic field.

In the bilinear transpose for the local branch density \(w\), the angular logarithmic derivative \((1/i)\partial_{\theta_j}\) has transpose
\[
             -(1/i)\partial_{\theta_j}-i\,\zeta_j,
                        \qquad \zeta=-d\log w .
\]
Write \(z_0\) for the constant vector of \(\zeta\), so \(i S z_0=b_{\rm drift}\) by HQ. Consequently \(-i z_0\) projects to \(2\pi(c)\) in the complexification of \(V\), because \(2Sc=-b_{\rm drift}\). The top multiplier of the transpose is thus \(P(-\pi(x-c))=P(\pi(x-c))\). Derivatives of strictly lower terms do not raise order. The transpose commutes with \(L\); any first nonzero loss of its difference from \(R_p\) contradicts the affine indicial difference as in R3. This proves formal symmetry on the chart. Since the operator is real, AD gives real symmetric actions on the reached energies. They commute there by their formal diagonal action and injectivity. In particular neither the actual density nor its square root is being asserted algebraic.

### 7.3. The orthogonal grid

On \(V\) take a \(G^\pm\)-invariant positive definite form \(V_0\). As in R4 take \(U\) to be the product of the squared affine equations of all the finitely many exceptional walls and their group translates, in the centered variable \(z\). Both \(U,UV_0\) satisfy (A41), at ordinary poles by reflection and at exceptional ones by vanishing on the two opposite walls. The affine rational group of §4 preserves these polynomials on the original labels: every affine \(Q\)-isometry \(x\mapsto Ax+r\) therein satisfies \(Ac+r-c\in\ker S\). Use the joint values \(Q,U,UV_0\) in the probe tests, keeping the different rational fixed point \(c_*\) for lattice folding. This separates the two uses of centering.

The finite-window Hermite proof of joint probes in R4 applies by AL and the polynomial coefficients in the formal exponents from R2. Actual joint projections act on finite reached vectors by AD. Thus the uniform-rank and common-lift estimates are as in §4 above. At \(U\ne0\) the quadratic value \(V_0\) on the quotient is fixed. Its pullback has no nonzero rational null vector. Bounded-component counting still works since the comparison of differences in the prefix proof only needs a fixed linear term after any translation.

On \(U=0\) use the same-color argument R5 with \(Q(x)=q(x)+b_{\rm drift}\cdot x\). For two positions of a repeated step pattern the common functional is determined by (AG1). Their nonzero difference \(v\) is rational, null, orthogonal to the true centered earlier position \(x-c\), and orthogonal to the repeated wall normal \(b\) for \(S\). The wall normal is non-null and \(Sv\ne0\). The two normal covectors \(Sb,Sv\) are therefore independent even if \(S\) is singular: in the nonsingular quotient a null vector cannot be proportional to a non-null vector. The component label is within bounded distance of an affine translate of
\[
                  \ker(b^t S)\cap\ker(v^t S).
\]
Only finitely many such translates occur. In the rationally centered coordinates \(x-c_*\) the same estimate holds relative to the linear planes, enlarging the fixed widths. Each plane contains the radical vector \(v\), hence its restricted quadratic has rank at most one. The coercivity and height estimates in §5 give the R6 grid with two vanishing transverse coordinates for the large layers. All piecewise linear folds use the finite linear action about \(c_*\); the frequency comparison uses the exact value of \(Q\). The implementation and one-clock proofs of §5 complete A4. \(\square\)

The same argument in any dimension supplies the two commuting operators and the finite wall restriction. It does not reduce a general \((e-2)\)-plane to rank one when \(e>4\).

## 8. Finite differential modules without algebraic logarithmic drift

Here assume (PAH4), so reached functions are scalar smooth functions on regular quotient boxes, and assume
\[
                     r=\dim_{\mathcal K}\mathcal K\mathcal W<\infty .
\]
The latter is necessary at the directed threshold under the concentration hypothesis by [HM](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/horizontal-spectra.md). Do not assume the \(Lu_i\) are algebraic. With \(w,h,V\) as in §6, (HQ10) and its scalar half-density calculation give the following facts. The space \(h\mathcal K\mathcal W\) is stable under differentiation, the scalar potential \(V=-L_0h/h\) acts on it by multiplication, and \(K_1=\mathcal K(V)\) is a finite differential field extension. Indeed \([L_0+V,M_{u_i}]\) gives the coordinate derivatives after inverting the Gram matrix. Subtract \(L_0\) to obtain \(V\). Finite dimension and injectivity of any nonzero multiplier give algebraicity and closure under inverses. In this paragraph complex scalars are allowed; the ordinary branch values and the adjoint in §6 can always be computed over the real form.

On a smaller regular graph \(V\) is an analytic algebraic branch. Thus \(h\), solving the analytic elliptic equation \((L_0+V)h=0\), is analytic there as well. The reached eigenvectors obey scalar analytic elliptic equations, and the proof of AP1 applies with no component matrix: PAH4 identifies every reached smooth function as a single-valued function on this graph. No analyticity of the total ambient manifold is assumed.

Choose a basis of \(h\mathcal K\mathcal W\) over \(K_1\) among the \(h w_j\), \(w_j\in\mathcal W\). Restriction to any generic branch is faithful on this space: after division by \(h\), clearing the gradient denominators leaves one genuine reached vector, to which finite spectral unique continuation applies. On a regular torus change half-densities to the angular coordinates, multiplying by the local square root of the absolute angular Jacobian of \(u\). Write the resulting basis column as \(Y=(\chi w_j)_j\) and \(D_i=(1/i_{\mathbb C})\partial_{\theta_i}\). It satisfies
\[
             D_i Y=C_iY,\qquad
             D_i C_j-D_j C_i+C_j C_i-C_i C_j=0.                 \tag{AM1}
\]
The matrices are algebraic over the angular rational field. Flatness holds before the angular substitution by commuting coordinate derivatives and independence over \(K_1\); pullback and the logarithmic Jacobian change preserve it. This justification avoids assuming that independence survives extension of the angular coefficient field. The angular half-density operator is
\[
                   \widehat L=\sum D_i a^{ij}D_j+\widehat V,
\]
with the last potential algebraic by coordinate change in the gauged equation.

**Regular connection test.** Suppose at one direction \(\xi\in\operatorname{im} S\) with rationally independent entries there is an algebraic gauge and a consistent ordered-series embedding in which every \(C_i\) and \(\widehat V\) has nonpositive order. If a basis change is used keep track of the original basis by its invertible algebraic matrix. Then **AL, AG and A4 hold also in this setting**, without the algebraic drift hypothesis.

**Proof.** The proof of AS gives one lattice and a common finitely generated drop monoid \(D\) for the connection matrices, the potential, the cometric and the finite auxiliary operations. The constant parts \(C_{i,0}\) commute by (AM1). Choose a simultaneous eigenvalue vector \(\nu\) minimizing \(\xi\cdot\Re\nu\) among their joint eigenvalues, and a common eigenvector \(c_0\). There is a formal column solution
\[
                         Y_*=z^\nu\sum_{b\in D}c_b z^{-b}.
\]
Indeed the equations at a positive loss \(b\) have constant matrices \(T_i=(\nu_i-b_i)I-C_{i,0}\). They have no joint zero eigenvalue, by the minimizing choice. Some scalar linear combination of them is invertible by simultaneous triangularization and avoidance of finitely many hyperplanes. The right sides \(d_i\) satisfy \(T_i d_j=T_j d_i\) by extracting this order in the flatness identity applied to the partial solution. Solving the invertible combination therefore solves all the equations. Undo any gauge after constructing this column.

For a reached vector \(f\), express \(\chi f\) as its coefficient row against \(Y\) and replace \(Y\) by \(Y_*\). Denote the resulting formal scalar by \(J(f)\). This operation intertwines the Laplacian with \(\widehat L\) and all gradient multiplications with their ordinary Laurent expansions by (AM1) and differentiation of the coefficient rows. Its kernel is a subspace stable under \(L\) and all measured multiplications. It is not the whole space, since some basis component is nonzero. If its kernel contained a nonzero \(f\), some projected word \(U1\) would pair nontrivially with \(f\). Formal reversal and projection onto constants would put \(1\) in the kernel, and cyclicity would then give the whole space. All spectral projections here use polynomial interpolation separately on finite input spectra. Thus \(J\) is injective. This argument replaces any claim that the actual transcendental basis functions themselves have Laurent expansions.

Divide by \(J(1)\). The resulting \(\Phi\) maps the unit to \(1\), fixes the gradient multipliers and gives a common series model for \(\mathcal W\). The possibly complex exponent \(\nu\) cancels. All coefficients of \(J(1)^{-1}\widehat L J(1)\) have nonpositive order by logarithmic differentiation; its zeroth term vanishes. Writing \(J(1)\) with leading exponent \(\nu+a_0\), the diagonal polynomial is
\[
                 x^t Sx+2(\nu+a_0)^t Sx .
\]
It is real on a full-rank monoid of attained exponents and hence its linear part is real. The same proof of AS gives the common chamber. The additive products, costs, convex order profiles, spectral lifts and one-clock bounds therefore apply exactly as before.

For the operator descent of A4 the formal model is now gauged by \(J(1)\), which need not be an algebraic series. We give the precise replacement. Conjugate (AD1) **back** by \(J(1)\) in the formal variables. This involves only its logarithmic derivatives in the differential coefficients and removes \(\nu\) from the coefficient supports. The two word factors then have the ordinary angular half-density coefficients of \(\widehat L\) and the Laurent multipliers. These coefficients are algebraic. The same finite-order symbol division recovers the intermediate factor over this field, and in \(u\)-half-density coordinates over \(K_1\). Its angular bilinear transpose relative to the unweighted angular density has multiplier obtained by reversing the gauged exponent. Explicitly the original multiplier is \(P(\pi(x+\nu+a_0))\), so after conjugation it is \(P(\pi x)\), even. The lower terms of the conjugated operator have strictly decreasing order. The transpose commutes with \(\widehat L\); the first-lost-term test uses the difference of the quadratic at a fixed shift, with the constant potential canceling. Hence formal symmetry holds. The real division recovers a real expression in ordinary derivatives, as the ungauged polynomial coefficients of the original energy masks are real. In the physical \(u\)-coordinates conjugate back by the actual \(h\). AC applies in the half-density coordinates since all recovered coefficients belong to \(K_1\).

Finally (AD2) supplies the true eigenvectors. Their normalized formal action is exactly \(R_p\): for \(f=P_\lambda(av)\) interpolate the same polynomial in \(L\) on \(av\) and \(A_*v\) as in AD. Applying \(\Phi\) and the right-cleared formal identity \(A_*=R_p M_a\) gives \(\Phi(Tf)=R_p\Phi(f)\). The identity with \(M_a\) holds coefficientwise because the two half-density expressions are equal over the embedded algebraic field before normalization. This proves the claimed extension. \(\square\)

## 9. Linear preparation in every finite-rank module

There is a stronger statement about (AP1) that does not require either algebraic drift or (PAH4), or maximal transverse phase dimension. Assume only the PAH setting and finite module rank \(r\) of HM. Then (AP1) still holds. The issue is that the \(r\) formal basis functions need not be pointwise linearly independent on an actual fiber. Their **pointwise span over the fibers** has its own analytic local reduction.

Use a real basis \(w_1=1,w_2,\ldots,w_r\) of the fraction module, taken from the reached finite sums, and the row \(W=(w_i)\). Use the matrices of (HQ10) on a regular box where all their rational coefficients have no pole. The real choice is possible by complexification of real fractions. On the full graph box, writing \(y=u\) as before, the first-order commutator equations are
\[
       \nabla u_j(W)=\tfrac12 (Lu_j) W-\tfrac12 W B^j .
\]
The \(Lu_j\) in this equation may depend on the hidden point. Along the horizontal lift of a prescribed base path the fields \(X_i=\sum_j (A^{-1})_{ij}\nabla u_j\) therefore evolve the row \(W\) by an analytic matrix equation in the base variables, plus a scalar multiple of the row itself. Ignore the scalar by using projective coordinates. Since the first coordinate is one, this loses no information.

More explicitly, identify all nearby fibers with a fixed compact fiber over \(y_0\) by lifting straight radial segments. The lift and its inverse exist on the full fibers by the regular proper submersion on a smaller graph box. There is one analytic invertible matrix \(M(y)\), with \(M(y_0)=I\), satisfying
\[
       W(y,z)=
        \frac{W(y_0,z)M(y)}{(W(y_0,z)M(y))_1}
          \qquad (z\text{ in the fixed fiber}).
\]
Here \(M(y)\) is the fundamental solution of the remaining matrix equation along the chosen segment, with analytic dependence on the endpoint; no flatness for varying paths is assumed. The formula follows by restoring the scalar common factor through the first component. On a sufficiently small fixed complex box all denominators are bounded away from zero by compactness of the real starting rows. Thus the dependence of \(W\) on \(y\) in these particular identifications is analytic and uniformly bounded on that complex box, even when the ambient fields are merely smooth.

Choose a maximal independent set of initial rows, and a fixed set of column indices \(I\) giving an invertible minor on them. The span of all actual rows has constant dimension \(b\) locally by the formula. On a smaller box the restriction to the \(I\) columns of the sample matrix is uniformly invertible. Any reached sum \(f\) is represented throughout that box on all fibers as
\[
                              f=W_I v(y)
\]
with a smooth column \(v\) determined by the \(b\) sample values. Indeed the representation holds wherever its fraction expression has nonzero denominator, hence everywhere by continuity. The representation is unique for these \(b\) columns. Evaluating (HQ10) on the selected rows and multiplying by that inverse minor produces a system on \(v\) with scalar elliptic principal part \(-A^{ij}\partial_i\partial_j\) and analytic matrix lower coefficients. To justify the calculation for the smooth column itself, expand the ordinary product formula for \(L(w_i v_i(u))\); the drift and mixed terms combine into exactly \([L,M_{u_j}]w_i\), even without pointwise scalar descent of \(Lu_j\). Thus the system holds for every actual eigenvector, with right side \(\lambda v\). The sample values and the bounded inverse control the real supremum of \(v\) by the ambient supremum of \(f\). Applying the local analytic elliptic system estimate to its extra-variable harmonic lift gives the same \(e^{CR}\) bound as in AP. The cutoff and lower-mass argument there now proves (AP1).

This establishes linear upper preparation cost even for a finite module whose pointwise fiber rank is greater than one. Extending the scalar spectral and shift arguments to that case would require additional control of its matrix indicial equations.

## 10. A scalar potential test implies a regular connection

In §8 it is enough that \(\widehat V\) have nonpositive order at the chosen rationally independent \(\xi\in\operatorname{im} S\). An algebraic gauge putting all the connection matrices at nonpositive order then exists. This includes indefinite \(S\) with rational isotropic vectors. The proof has to address characteristic leading directions, where the squared principal term alone gives no contradiction.

Work over the field of the embedded algebraic coefficients on the chosen torus. Extend it by rational monomials of bounded denominator whenever needed. The weight \(\omega\) of a scalar is its largest \(\xi\)-order, taking \(-\infty\) at zero. Its valuation ring consists of \(\omega\le0\); its residue field is \(\mathbb C\). Scalar Euler derivatives \(d_i=z_i\partial_{z_i}\) never raise order and send the valuation ring into the strictly negative ideal. Use the free vector module obtained by scalar extension of the gauged module in §8, with commuting covariant Euler derivatives \(D_i\). Here the connection acts on sections, so in a basis it is \(d_i\) plus a matrix. A basis change on sections is equivalently a change of the column system (AM1) by transposition of the coefficient convention.

Choose an initial basis \(e_j\) of gauged actual eigenvectors before scalar extension. This is possible since the reached eigenvectors span the module. Write
\[
            \mathscr L=\sum D_i a^{il}D_l+\widehat V,\qquad
                     \mathscr L e_j=\lambda_j e_j .
\]
Each \(g^N e_j\) for a gradient multiplier \(g\) lies in a finite-dimensional complex invariant space of \(\mathscr L\), by the original word hypothesis. These are identities of sections before the coefficient extension.

### 10.1. A common lattice and a nonzero leading character

For each \(i,j\) take the first linear dependence
\[
               D_i^a e_j=\sum_{l<a}c_l D_i^l e_j ,
\]
so \(1\le a\le r'\), the module dimension. Let \(\rho\) be the maximum of zero and all the finitely many numbers \(\omega(c_l)/(a-l)\). Choose a rational exponent \(\delta\) of weight \(\rho\) by taking the corresponding leading exponent divided by \(a-l\), or zero if \(\rho=0\). Put \(t=z^\delta\). Take the module over the valuation ring generated by
\[
         t^{-|\alpha|}D^\alpha e_j,\qquad
                     0\le\alpha_i<r'\quad\text{for every }i .    \tag{AM2}
\]
It is a full free lattice: finitely many columns over a valuation ring can be reduced by repeatedly choosing an entry of greatest weight as pivot and using ratios of nonpositive order to eliminate. Each \(t^{-1}D_i\) preserves the lattice. Indeed apply the remaining commuting derivatives to the first relation whenever a derivative count is at least \(a\). In each term the drop in total count is at least \(a-l\), paying for the coefficient of weight at most \((a-l)\rho\). Scalar derivatives never raise order. Induction on total count proves the assertion for all normalized powers; differentiating the normalizing monomial adds only admissible terms.

If \(\rho=0\) this gives the required algebraic gauge. Suppose \(\rho>0\). In a lattice basis write
\[
                   D_i=d_i+t C_i,\qquad B_i=\overline{C_i}.
\]
The \(B_i\) commute by flatness. At least one has a nonzero eigenvalue. Indeed take a recurrence attaining the positive maximum. In its own cyclic basis \(t^{-l}D_i^l e_j\), \(0\le l<a\), the reduction of \(t^{-1}D_i\) is a companion matrix with at least one nonzero coefficient. Its cyclic initial vector is not eventually killed by its powers. The normalized iterates \(t^{-n}D_i^n e_j\) have the same reductions as these matrix powers since differentiating normalizing factors costs strictly lower order. They cannot tend to weight \(-\infty\) in that cyclic basis or in the full lattice, by equivalence of the finite coordinate norms on the cyclic subspace. If \(B_i\) were nilpotent, a fixed length product of the factors \(t^{-1}D_i+n\delta_i/t\) generating successive normalized iterates would decrease all orders by a fixed positive amount. In the expansion of that product the top coefficient matrix is nilpotent to that power modulo the negative ideal, and every term with a scalar derivative or the added \(n\delta_i/t\) has loss at least \(\rho\). These estimates are independent of the integer \(n\) because constants have weight zero. This would contradict the cyclic calculation.

**Direction of the leading character.** All joint eigenvalue vectors of the \(B_i\) are proportional to \(\delta\). In fact for any constant vector \(v\) let \(C_v=\sum v_i C_i,\ B_v=\sum v_i B_i,\ d_v=\sum v_i d_i\). Flatness gives
\[
      [C_v,C_i]=t^{-1}
        (\delta_i C_v-(v\cdot\delta)C_i+d_i C_v-d_v C_i).
\]
Multiply by \(C_v^j\), take the trace, cancel \(t^{-1}\), and reduce. The derivative terms disappear. Thus
\[
     \operatorname{tr}\big(B_v^j(\delta_i B_v-(v\cdot\delta)B_i)\big)=0
                            \qquad(j\ge0).
\]
For generic \(v\), distinct joint eigenvalue vectors have distinct \(v\)-pairings and \(v\cdot\delta\ne0\). Simultaneous triangularization and Vandermonde inversion, grouping equal joint characters with their multiplicities, give the claim.

### 10.2. A null direction cannot support the slope

The reduction of \(t^{-2}\mathscr L\) on the lattice is the matrix \(\sum S_{il} B_i B_l\). In fact the expression of the operator in the lattice basis has order bound \(\rho\), one full slope lower. To prove this, apply \(\mathscr L\) to (AM2). Commute it through \(D^\alpha\). The remaining term uses the eigenvalue equation on \(e_j\); all commutator terms have at least one scalar derivative on a coefficient of \(\mathscr L\), of order at most zero, and at most \(|\alpha|+1\) covariant derivatives on \(e_j\). This gives the bound after normalization. Commuting past the normalizing monomial also gives at most \(\rho\). For linear combinations over the valuation ring the product rule adds at most one covariant derivative, proving the bound on every lattice basis vector. In particular \(\sum S_{il} B_i B_l=0\). Any nonzero character \(c\delta\) now forces \(\delta^t S\delta=0\).

Let \(C\) be the reduction of \(t^{-1}\mathscr L\) applied to the lattice basis columns. With \(B=(B_i)_i\), the order bound just proved gives the following rules for terms of input exponent \(m\) and coefficient vector \(w\):
\[
 \begin{array}{c|c|c}
       &\text{output exponent at the bound}&\text{coefficient there}\\ \hline
 D_i &m+\delta&B_i w\\
 \mathscr L&m+\delta&(C+2m^t S B)w .
 \end{array}                                                       \tag{AM3}
\]
They follow by differentiating the monomial. Scalar differentiations of lower terms cannot reach the indicated order. The commutator \([\mathscr L,D_i]\) has order strictly below \(2\rho\), since its two-derivative coefficients differentiate \(a\), whose constant part is \(S\). Consequently
\[
                  [C,B_i]=-2(\delta^t S B) B_i .                 \tag{AM4}
\]

Choose a nonzero joint character \(\gamma=c\delta\). The matrix \(C\) preserves the corresponding generalized character space. Indeed the right side of (AM4) is block diagonal, so an off-diagonal part of \(C\) must intertwine distinct joint characters and is zero. On this space pass to the quotient by the sum of the images of \(B_i-\gamma_i I\). That quotient is nonzero by simultaneous triangularization. It is \(C\)-invariant because \(\delta^t S\gamma=0\), so the right side of (AM4) takes values in the same sum of images. Projection to this quotient carries each \(B_i\) to \(\gamma_i I\). Some original \(e_j\) has nonzero projection of its lattice residue there, since the reductions of (AM2) are \(\prod B_i^{\alpha_i}\bar e_j\) and span.

Take a gradient expression \(g\) of leading exponent \(m\) with \(m^t S\delta\ne0\), possible by (TS1) and full exponent rank. For an integer \(N\) large and outside finitely many exceptions the induced matrix
\[
                            C+2N c\,m^t S\delta
\]
on this quotient is invertible, scalar additions denoting identity multiples. The leading coefficient of \(g^N e_j\) has nonzero projection there. Each application of \(\mathscr L\) to that term at exponent \(Nm+l\delta\) uses the **same** invertible matrix by (AM3) and nullity. Thus its successive powers have strictly increasing orders, contradicting the finite spectral support of \(g^N e_j\). This eliminates the positive slope and proves the regular connection test from the potential alone. \(\square\)

In particular when the transverse half-density potential is a rational or algebraic function bounded at one compatible ordered direction, finite module rank under PAH4 suffices for the conclusions through dimension four. The argument controls a gauge of the connection, not the ordinary logarithmic derivative of the physical ground state on every algebraic branch.

### 10.3. Automatic safe directions for the scalar potential

The order assumption on \(\widehat V\) itself follows under the same ordering criteria as in §2, using the potential's finite list of candidate exponents in place of the drift list. In particular the finite-rank module theorem under (PAH4) needs **no drift or potential test** when \(S\) is positive semidefinite, or when its image contains at most one rational line.

To see this, repeat the lattice construction of §10.1 without the order bound on \(\widehat V\). Let \(\beta=\omega(\widehat V)>0\) at a putatively bad direction. Necessarily \(\beta\le2\rho\). Indeed the second-order part has weight bound \(2\rho\) in the constructed lattice basis. Apply the eigenvalue equation to any original basis vector at its actual highest order there: a scalar potential of larger weight would give an uncanceled higher term. Thus \(\rho>0\). In the proof of the sharper order bound for \(\mathscr L\) the new commutator terms from \(\widehat V\) have at least one scalar derivative and at most \(|\alpha|-1\) covariant derivatives, hence normalized weight at most \(\beta-\rho\le\rho\). All other terms are unchanged. If \(\beta<2\rho\), the null-direction proof of §10.2 again gives a contradiction. Therefore \(\beta=2\rho\), the potential's top exponent is \(2\delta\) by rational independence, and we can write \(v\ne0\) for its top scalar.

The two reduction identities now read
\[
        \sum S_{il} B_i B_l+vI=0,\qquad
        [C,B_i]=-2(\delta^t SB) B_i-2\delta_i v I .
\]
The extra term in the second is the leading coefficient of \(-d_i\widehat V\). Every joint character is of the form \(\gamma=c\delta\) with \(c^2 q(\delta)=-v\); in particular \(q(\delta)\ne0\). The right side of the second identity still vanishes after projection to the character quotient, so \(C\) preserves the same quotients as before. Choose \(e_j\) with nonzero projected residue. Its residue is killed by \(C\), since the eigenvalue equation has no output at weight \(\rho\). For any gradient expression of top exponent \(m\), the recurrence at successive highest orders of \(\mathscr L^l(g e_j)\) is now scalar multiplication on that residue line by
\[
                        2c\big(m^t S\delta+l q(\delta)\big).
\]
Some factor must vanish because the actual powers span a finite space. Hence
\[
           \frac{(S\delta)^t m}{q(\delta)}\in-\mathbb N_0
               \qquad\text{for every gradient top exponent }m .  \tag{AM5}
\]
In particular \(S\delta/q(\delta)\) is rational. This is exactly the obstruction used for the ordering in HQ. All possible \(\delta\)'s form a finite rational list, by balancing two terms of an algebraic equation for \(\widehat V\) and dividing the resulting candidate exponent by two. Apply the ordering argument of §2 to that list to obtain the asserted safe direction. Equations (AM3)–(AM5) did not suppose that the physical ground state itself lies in an algebraic extension.



## 11. A face test for indefinite rational drift

There is an independent sufficient test which uses **ties** of the drift orders. Work in the rational drift setting of HQ with nonsingular \(S\). In the angular expression \(L=-a^{ij}\partial_{\theta_i}\partial_{\theta_j}+B^j\partial_{\theta_j}\), write the actual first-order vector \(B=N/D_0\) with one common Laurent denominator. Here this \(B\) denotes the drift, not a connection matrix. For any real direction \(v\), including ties, write \(n_v(N)\) for the maximum weight of any term of any numerator and \(N_v\) for the vector of faces at this joint maximum, putting zero in a position that does not reach the maximum. Use the corresponding scalar notation for \(D_0\). Set
\[
                       a_*(v)=n_v(N)-n_v(D_0).
\]
On a rationally independent direction a positive leading drift order is equivalent to a positive order of the logarithmic density one-form by HQ §3. Nonpositive order of \(B\) is sufficient since \(S\) is nonsingular there. Orders of a zero drift are harmless.

**Theorem AN.** Suppose \(a_*(v)>0\) for every nonzero \(v\). Then for some nonzero \(v\), the entries of \(N_v\) have a common zero in the complex torus. In particular, if every such joint numerator face is free of common zeros, either there is a safe direction or the zero set of \(a_*\) contains a nonzero direction even though every open chamber has positive \(a_*\). The condition tests only finitely many faces. It should be used with common factors removed; artificial common factors can make it weaker.

**Proof.** Take a real gradient Laurent function \(g\) with a nonzero exponent. Its support function \(F(v)\) is positive somewhere by symmetry. Maximize \(F\) over the compact set \(a_*(v)=1\), and let \(v\) be a maximizing direction. The leading action of \(L\) at this possibly tied direction is the first-order derivation
\[
                     Z=\sum_j (N_v)_j/(D_0)_v\,\partial_{\theta_j}.
\]
Indeed the principal coefficients \(a^{ij}\) have order at most zero in every direction by continuity of the support-function differences and (HQ2). The derivation raises homogeneous weight by one when its value is nonzero. On the leading form of **every** gradient expression it is locally nilpotent: otherwise its successive nonzero powers are the leading forms of the actual powers of \(L\) at strictly increasing orders, contradicting finite spectral support. This applies separately to any finite number of expressions. It does not require that the leading derivation preserve the initial algebra.

The rational torus coordinates are algebraic over the field generated by these leading forms. To check it for \(z_j\), take an algebraic equation for \(z_j\) over the configuration field, with coefficients in the gradient algebra after clearing denominators. Such equations exist by the transverse rank on this fixed torus. Take its largest combined weight, including each power of \(z_j\). At least two distinct powers occur, so the resulting relation is nontrivial over the leading-form field.

Start the rational \(Z\)-flow at a generic complex point of the torus. Each of the finitely many leading forms used in these equations, and the leading form of \(g\), is polynomial in the new time \(t\) along this trajectory. Choose the start off their relevant zeros and the poles, and where the vector field is nonzero. Hence all \(z_j(t)\) are algebraic functions of \(t\), since their polynomial equations retain nonzero coefficients. On a branch towards infinity write
\[
                    z_j(t)=c_j t^{h_j}(1+o(1)),\qquad c_j\ne0,
\]
with rational \(h_j\), by the ordinary local parameter on an algebraic curve. Equivalently use the Puiseux expansions at infinity; differentiation gives \(z'_j/z_j=O(t^{-1})\). The continued identities are meromorphic, so no assertion about a complete real flow of \(Z\) is required.

The nonzero leading polynomial of \(g\) along the trajectory gives
\[
                 n_h(\operatorname{in}_v g)\ge0.
\]
Indeed evaluation at the algebraic trajectory can only lower the largest predicted weight. Since \(F(v)>0\) is maximal at \(a_*(v)=1\), differentiating \(F\le F(v)a_*\) one-sidedly at \(v\) along \(h\) gives
\[
               n_h(N_v)-n_h((D_0)_v)\ \ge0 .
\]
But \(Z\)-motion gives \((N_v)_j(z(t))=O(t^{-1})(D_0)_v(z(t))\), by logarithmic differentiation. Thus all numerator coefficients at the joint highest \(h\)-weight must cancel at \(c=(c_j)\). This is exactly a common zero of the numerator face at \(v+\epsilon h\) for sufficiently small positive \(\epsilon\). This proves AN. \(\square\)

The use of the **actual** vector drift matters at a tie: the cometric need not reduce to its constant matrix there. The argument never replaces the tied cometric by \(S\).

### 11.1. A zero cone

There is a relative version when \(a_*\) has zeros. Suppose \(a_*\ge0\), every full-dimensional chamber has positive order, and \(\eta\) is in the relative interior of a zero cone of maximal dimension of a common fan for the supports. Write \(W\) for the linear span of that cone. Then
\[
                 a_\eta(v)=n_v(N_\eta)-n_v((D_0)_\eta)
\]
is invariant under translation by \(W\) and strictly positive outside \(W\). Indeed it is the one-sided derivative of the original piecewise linear function. A vanishing derivative off \(W\) would produce a larger zero cone adjoining the chosen interior. For the zero cone \(\{0\}\) this is the preceding case.

Assume a complement \(T\) to \(W\) contains the values of the vector \(N_\eta\), meaning all its coefficient vectors lie in \(T_\mathbb C\). Then the conclusion of AN holds for a refined face of \(N_\eta\). Choose a gradient expression whose \(\eta\)-face has some exponent with nonzero restriction to \(T\). This exists by the algebraicity argument in AN, since otherwise the initial functions have deficient transcendence degree. Maximize the support function of that face on \(a_\eta(v)=1,\ v\in T\), obtaining a strictly positive maximum. Use the two-stage lexicographic weight \((\eta,v)\). The top drift vector now has shift \((0,1)\), strictly higher than every principal term, so its action on all initial gradient forms is locally nilpotent as before. The algebraicity proof applies to the two-stage faces as well. The trajectory exponents \(h\) lie in \(T\), since \(t(z'_j/z_j)_j\) lies in \(T_\mathbb C\) and tends to \(h\). The maximizing argument within \(T\) and the same comparison at infinity give a common zero on the further refined face, as asserted.

When \(W\) has codimension one there is also a direct exclusion independent of the complement condition. In opposite small generic perturbations of \(\eta\) across that cone, all positive maximal drift exponents lie in its one-dimensional annihilator. Their signs are opposite. The same holds for the maximal logarithmic density exponents because positive leading terms of the two vectors coincide in each generic chamber by HQ. Take a generator \(\delta\) of that line oriented toward the first side and \(h_\delta=S\delta/q(\delta)\); nullity is impossible by (HQ5). Perturb \(\eta\) first by \(+h_\delta\) and then by \(-h_\delta\), with a still smaller generic tie breaker. Equation (HQ6) forces the maximum \(h_\delta\)-weight on the \(\eta\)-face of each gradient polynomial to be nonpositive and its minimum to be nonnegative. All exponents there are therefore orthogonal to \(h_\delta\), contradicting full initial transcendence degree. Thus a maximal zero cone of codimension one cannot occur if there is no safe chamber.

### 11.2. A common zero must be nilpotent

There is a stronger conclusion in both face tests. If \(P\) is the final vector numerator face, the common zero \(c\) constructed above satisfies
\[
                  \left((z_l\partial_{z_l}P_j)(c)\right)_{j,l}
                             \ \text{is nilpotent}.             \tag{AN2}
\]
Thus a nonzero trace or any nonzero characteristic coefficient at every candidate common zero suffices to exclude this mechanism. The assertion does not require the chosen denominator face to be nonzero at \(c\).

Indeed treat the initial torus point as generic parameters \(u\). The polynomial-in-time leading signals in AN have rational coefficients in \(u\), by the finitely many applications of \(Z\). Consequently each solution coordinate is algebraic *jointly* in \(u,t\) over \(\mathbb C(u,t)\), by the same polynomial equations. Take the matrix \(Y(t)\) of logarithmic derivatives of the trajectory with respect to logarithmic initial coordinates. It is algebraic by separable differentiation and invertible since it is the identity at zero. It solves \(Y'=J(t)Y\), with \(J\) the logarithmic velocity derivative along the trajectory. Take the same Puiseux branch towards infinity, with generic parameters or after a regular specialization. Put \(\gamma=n_h(N_v)\), \(\theta=n_h((D_0)_v)\) and let \(\theta'\le\theta\) be the actual growth exponent of \((D_0)_v(z(t))\), finite for a generic initial point. Use the two-stage versions of these polynomials in the relative case. We know \(\gamma\ge\theta\).

When differentiating the quotient \(N_v/(D_0)_v\), the numerator terms coming from the denominator derivative are, before division by \((D_0)_v\), bounded by \(O(t^{\theta-1})\) since the actual quotient is \(O(t^{-1})\). The other terms at weight \(\gamma\) are exactly the logarithmic derivatives of \(P\) at \(c\). Thus \(J\) has weight at most \(b=\gamma-\theta'\ge0\) with coefficient at that weight a nonzero scalar multiple \(J_0\) of the matrix in (AN2), the scalar including the angular factor \(i\). In
\[
       Y^{(j+1)}Y^{-1}=(Y^{(j)}Y^{-1})'+(Y^{(j)}Y^{-1})J
\]
the coefficient at weight \((j+1)b\) is therefore \(J_0^{j+1}\) by induction. But the algebraic matrices \(Y,Y^{-1}\) have fixed polynomial growth bounds and each time differentiation lowers the upper Puiseux exponent by one. Accordingly \(Y^{(j)}Y^{-1}\) has upper weight at most \(C-j\). For large \(j\) the claimed coefficient must vanish, proving (AN2).

In particular the sufficient test can be performed on finitely many joint numerator faces by excluding simultaneous torus solutions of the face equations and vanishing of all nonconstant characteristic coefficients of the derivative. These are exact internal algebraic conditions on a proposed branch. No claim is made that they hold for every rational density.

## 12. A circle fiber cannot carry a nonconstant finite reached module

There is a geometric simplification in codimension one. It removes (PAH4) from the finite-module criterion, even when individual regular fibers have several components.

**Theorem AC1.** Assume the regular PAH setting and \(d=e+1\). If the module of HM has finite rank, then on a generic regular graph box every reached finite sum is constant along each *connected* fiber component. In particular the drift is scalar on any one such component. This conclusion does not identify the sheets of a disconnected fiber. The proof uses neither an algebraic drift hypothesis nor maximal phase dimension.

Take a small box with the regular trivialization of AP. Work on one connected component of the fibers, hence on a circle with a smooth parameter. Use real coordinates \(y\) on the base, angular coordinate \(t\) on the fibers, and let
\[
          X_i=\partial_{y_i}+b_i(y,t)\partial_t
\]
be the horizontal lifts. Write the probability density locally as \(h(y,t)^2\,dy\,dt\). The real finite-dimensional fiber space
\[
        \mathcal F_y=\operatorname{span}_{\mathbb R}
              \{h(y,\cdot)\,f(y,\cdot): f\in\mathcal W
                                      \text{ real}\}
\]
is smooth of constant rank on a smaller box. To see this, use §9 first on the chosen component. The pointwise row span there is transported by the same invertible matrix, up to a nonzero scalar on each row. Select a fixed sublist with an invertible sample minor. Every other reached function on this component is its smooth linear combination by clearing denominators and continuity as in §9. Multiplication by \(h\) is invertible on each circle. The positive function \(h(y,\cdot)\) itself belongs to \(\mathcal F_y\).

**Straightening the fiber density.** Each horizontal half-density derivative
\[
                  \nabla_i=X_i+\tfrac12\partial_t b_i
\]
preserves the finite-rank bundle of these spaces. Indeed the horizontal cometric on the base is \(A^{ij}(y)\). The commutator \(h[L,M_{u_i}]h^{-1}\) is \(-2A^{ij}\nabla_j-\partial_j A^{ji}\), directly from the divergence formula. The commutator acts within the smooth sections of the indicated bundle because it acts on the original reached basis, and its product rule adds only scalar base derivatives for variable coefficients. Invert the Gram matrix. Along a base path the transport of \(\nabla_i\) is the usual unitary transport of circle half-densities by the horizontal diffeomorphism: differentiating the composition and square-root Jacobian gives the displayed formula. Consequently it takes \(\mathcal F_y\) onto the next fiber subspace.

For a local orthonormal frame \(\psi_a(y,t)\) with respect to \(dt\), the positive density
\[
                         \sum_a\psi_a(y,t)^2\,dt
\]
is independent of the frame, has constant mass equal to the rank, and is transported by every horizontal lift. Positivity uses \(h>0\) in the space. Change the circle coordinate smoothly with \(y\) to make this density a constant times \(dt\), by integration from a fixed local section. Always transform the fiber spaces as half-densities and use the new square root \(h\) of the ambient density. In this coordinate the horizontal lifts preserve uniform circle measure, so every \(b_i\) is independent of \(t\). Their transports are rotations.

If the connection has nonzero curvature anywhere on the box, small contractible loops there give rotations through an interval of angles. Indeed the integral of the \(b_i\,dy_i\) around a small variable rectangle varies nontrivially by the curvature. Transport to any other basepoint gives the same rotations since rotations commute. Thus every \(\mathcal F_y\) is rotation invariant and all are the same subspace. If the curvature vanishes identically, the one-form of the \(b_i\) is exact on the box. A shift of the angular coordinate by its primitive makes all \(b_i\) zero. Again the spaces are one fixed space \(\mathcal F\subset C^\infty(S^1)\). This argument does not assume any isometry of the original fiber metrics.

**The vertical coefficient.** In the new coordinates the tangential metric is fixed by the transverse cometric, and the vertical length element is a positive base factor times \(h^2dt\), by the determinant formula in the horizontal and vertical frame. Thus the vertical inverse metric is \(c(y)h^{-4}\) for a positive base factor. Conjugating by \(h\) gives
\[
                 hLh^{-1}=-X_i A^{ij}X_j
                          -\partial_t(c(y)h^{-4}\partial_t)+V(y,t)
\]
with a scalar potential. The horizontal fields have zero coordinate divergence since the \(b_i\) depend only on the base. This conjugated operator preserves the smooth sections of \(\mathcal F\): on the original spanning sections use invariance of \(\mathcal W\) under \(L\); for arbitrary smooth base coefficients use the first-order commutator just proved. The first term separately preserves them, since \(\nabla_i=X_i\) now. Therefore at each \(y\) the ordinary circle differential operator
\[
                       T_y=-\partial_t(c(y)h^{-4}\partial_t)+V
\]
preserves the same finite-dimensional \(\mathcal F\).

For \(f,g\in\mathcal F\) consider the Wronskian \(W=f g'-f'g\). Then
\[
          (c(y)h(y,\cdot)^{-4} W)'=(T_y f)g-f(T_y g).
\]
The right sides for all \(y\) lie in the fixed span of products of two elements of \(\mathcal F\). On any interval where \(W\ne0\), integrate and divide by \(W\). It follows that the family \(h(y,\cdot)^{-4}\) belongs to a single finite-dimensional space of functions on that interval. The fourth powers \(h(y,\cdot)^4\) already do, since \(h(y,\cdot)\in\mathcal F\).

**A finite family of invertible directions.** Suppose \(U,V\) are finite-dimensional spaces of continuous complex functions on a connected interval and \(a_y\in U,\ a_y^{-1}\in V\) vary continuously with a connected parameter \(y\). Then \(a_y/a_{y_0}\) is constant on the interval. To prove it first use an integral domain of functions. Consider
\[
      \{([u],[v])\in\mathbb P(U)\times\mathbb P(V):
                                             uv\in\mathbb C1\}.
\]
It is a closed projective algebraic set by the multiplication map into the finite span of \(UV,1\). It is disjoint from the hyperplane \(uv=0\) inside that set, since the ambient algebra is a domain. More explicitly in Segre coordinates a linear functional on that span taking \(1\) to \(1\) gives a linear form nonvanishing on the set. A projective algebraic set disjoint from a hyperplane is finite: each irreducible component lies in an affine chart, so every affine coordinate is a regular function on a projective component and is constant. Equivalently the projective dimension theorem intersects every positive-dimensional component with the hyperplane. This proves finiteness of the possible projective classes.

For ordinary continuous functions there may be zero divisors. Take the complex Zariski closure of the evaluation tuples of bases of \(U,V\) and apply the domain argument in the coordinate ring of each of its finitely many irreducible components. Multiplication identities hold on that whole closure. On each component the possible classes are finite and the given family is continuous in its coefficients and nowhere zero, so the class is fixed there. For any selected \(y\), the ratio on the original interval thus takes only finitely many constant values. It is constant by continuity. This proves the assertion without presuming analyticity of the fiber functions.

If \(h(y_1,t)/h(y_0,t)\) is nonconstant on the circle for any \(y_0,y_1\), its derivative is nonzero on some open interval. Use those two functions as \(f,g\) in the Wronskian calculation. The finite-family assertion applied to \(a_y=h(y,\cdot)^4\) shows that their ratio is constant on that interval, a contradiction. Therefore
\[
                             h(y,t)=a(y)b(t).
\]
If there is any nonzero \(b_i\) in the chosen coordinates, the horizontal drift of a basic function also involves \(b_i\,\partial_t\log b\), so this factorization alone would not suffice. In the flat-connection case we already chose all \(b_i=0\). In the curvature case \(\mathcal F\) is finite-dimensional and rotation invariant, hence consists of finite Fourier sums and contains a nonvanishing Fourier monomial after complexification. In this case \(b\) is constant as well, as follows.

For fixed basepoint the conjugated operator kills \(h\). Its scalar potential is
\[
            V=h^{-1} X_i(A^{ij}X_j h)
                          +h^{-1}\partial_t(c(y)h^{-4}\partial_t h).
\]
All terms are rational in \(z=e^{it}\) since the Fourier support is fixed. If \(h\) has a zero of multiplicity \(l\ge1\) at a finite nonzero complex \(z\), the last term in \(V\) has pole order \(4l+2\), with nonzero leading coefficient from \(l(-3l-1)\) in a local angular coordinate. The horizontal term has pole order at most \(l\). Applying \(T_y\) to a Fourier monomial in \(\mathcal F_\mathbb C\), the differentiated second-order term has pole order at most \(4l+1\), so it cannot cancel the scalar pole. The output should be Laurent, a contradiction. Thus \(h\) has no such zero. A nonzero Laurent polynomial without roots in \(\mathbb C^*\) is a monomial; positivity on the circle makes it constant there.

In either case \(L\) preserves local functions of \(y\) alone on this component. Indeed the base cometric depends only on \(y\), and each horizontal logarithmic density derivative \(X_i\log h\) depends only on \(y\) as just proved. All measured functions are basic on this graph and the differential words on one span \(\mathcal W\). It follows by induction that every reached vector in \(\mathcal W\) is constant on that connected component. This proves AC1. \(\square\)

**Consequences.** If regular graph fibers are connected almost everywhere then AC1 gives (PAH4) under finite module rank alone. For disconnected fibers we can still use §§8–10. Choose one actual component over a generic graph box, on which the drift and reached functions are scalar by AC1. Restriction of the fraction module there is faithful by clearing denominators and unique continuation. The local half-density commutators and subtraction in §8 give the same finite differential field of the scalar potential on this component. For (AP1) use §9, which did not require component equality. Thus all of the finite-module conclusions apply for \(d=e+1\) without assuming (PAH4). In particular at \(e=s=4,\ d=5\), a semidefinite transverse twist and finite module rank suffice for the sharp dimensions \(4,5\), even when the quotient is singular or several regular components lie over a graph point.

## 13. Higher-dimensional fibers with conformal horizontal transport

The Wronskian argument also gives a higher-dimensional conclusion. On a regular graph box assume the horizontal transport maps between connected fiber components preserve the conformal class of their induced Riemannian metrics. At fiber dimension one this condition is automatic. Assume that the restrictions of the reached finite sums to each component form a smooth finite-rank bundle over the box. This last assumption follows from finite module rank as in §9, but the following result is local and only needs the bundle assumption.

**Theorem AC2.** Under these assumptions the reached finite sums are constant along each connected component. In particular the conclusions at the end of AC1 extend to any positive fiber dimension with the stated conformal transport. In the proof, horizontal transports may have nontrivial holonomy.

Use the same fiber half-densities as in §12. The commutator calculation in any fiber coordinates has \(\tfrac12\operatorname{div}_z b_i\) in place of \(\tfrac12\partial_t b_i\), with the same proof of unitary transport on the finite bundle. The sum of squares of an orthonormal basis is a positive, horizontally transported density \(\rho_y\) on every fiber. In the given conformal class choose the unique metric \(g_{0,y}\) with volume \(\rho_y\). The horizontal transports are isometries for these metrics by uniqueness. Identify fibers over a smaller base box with a fixed compact connected fiber \(Z\) by a smooth family of transports. The reference metric \(g_0\), volume \(\rho\) and the finite function space \(\mathcal F\) in the \(\rho\) half-density convention are now all fixed. In these identifications the horizontal lifts are \(X_i=\partial_{y_i}+B_i(y)\), with \(B_i(y)\) a Killing field on \(Z\) whose flow preserves \(\mathcal F\). Indeed the infinitesimal transport to a neighboring fiber, composed with the chosen trivializations, is through isometries preserving \(\mathcal F\); differentiate to obtain these assertions, and exponentiate the finite-dimensional action. Thus \(X_i\) have zero reference divergence.

Use the ambient density \(h^2\,dy\,d\rho\) and let \(k=\dim Z\). The original fiber cometric is
\[
                          c(y) h^{-4/k}g_0^{-1},
\]
since its volume relative to \(\rho\) is a positive base factor times \(h^2\), and it belongs to the chosen conformal class. The vertical part left after half-density conjugation and subtraction of \(-X_i A^{ij}X_j\) is
\[
                T_y=-\operatorname{div}_{g_0}(\alpha_y\nabla_{g_0})+V_y,
                 \qquad \alpha_y=c(y)h(y,\cdot)^{-4/k}.
\]
It preserves \(\mathcal F\) as in §12. For any \(f,g\in\mathcal F\) the vector field \(Z_{fg}=f\nabla g-g\nabla f\), with this fixed metric, satisfies
\[
             Z_{fg}\alpha_y+(\operatorname{div} Z_{fg})\alpha_y
                            =(T_y f)g-f(T_y g).
\]
Restrict to any one short integral curve of \(Z_{fg}\). This is a scalar first-order linear equation with fixed coefficients and right sides in a fixed finite-dimensional space of functions on the curve. Its solutions therefore form a finite-dimensional family, including the one homogeneous initial parameter. Consequently \(h(y,\cdot)^{-4/k}\), and by taking \(k\)-th powers \(h(y,\cdot)^{-4}\), range in finite-dimensional spaces on the curve. The positive fourth powers are in a finite span because \(h(y,\cdot)\in\mathcal F\).

By the invertible-directions argument of §12 the ratio \(h(y_1,\cdot)/h(y_0,\cdot)\) is constant along that curve. Taking \(f=h(y_0,\cdot)\) and \(g=h(y_1,\cdot)\), its derivative along \(Z_{fg}\) is \(f^2|\nabla(g/f)|^2\). It vanishes everywhere. Connectedness gives \(h(y,z)=a(y)b(z)\).

To deal with holonomy, fix \(y\) and a one-parameter group of isometries \(k_t\) generated by one of the \(B_i(y)\). The conjugates of \(T_y\) under \(k_t\) preserve \(\mathcal F\), with scalar coefficients \(c(y)h(y,k_t\cdot)^{-4/k}\). The functions \(h(y,k_t\cdot)\) belong to \(\mathcal F\). Apply the very same curve argument to this connected family instead of the base variation. It gives that \(b(k_t z)/b(z)\) is constant in \(z\), and the constant is one by positivity and preservation of its \(L^2(\rho)\) norm. Thus every \(B_i(y)\) annihilates \(b\). It follows that \(X_i\log h\) is basic, and the differential-word argument proves AC2. \(\square\)

This also gives a second proof of the curved-connection part of AC1 without Fourier pole counting. The finite-rank assumption concerns the actual restrictions to the fibers and does not follow merely from finite-dimensionality of one measured band.

## 14. A necessary jet defect without the conformal hypothesis

Retain the finite-rank fiber bundle assumption of AC2 but drop conformal transport. Trivialize by horizontal transport, use its preserved density \(\rho\) and the fixed function space \(\mathcal F\). The same commutator argument gives \(X_i=\partial_{y_i}+B_i(y)\), with \(B_i(y)\) preserving \(\rho\) and \(\mathcal F\). After half-density conjugation and subtraction of the horizontal term one has a scalar second-order operator \(T_y\) on the fixed fiber preserving \(\mathcal F\). Its principal cometric \(C_y(z)\) is the actual vertical cometric in this trivialization.

**Proposition AJ.** If \(k=\dim Z>0\), the map to second jets
\[
                    \mathcal F\longrightarrow J^2_z(Z,\mathbb R)
\]
cannot be onto on a dense open subset of the connected fiber. If the transported fiber functions are real analytic in a common analytic structure, it cannot be onto at even one point. The statement also applies to the original restricted function space, since multiplication by the positive half-density factor is an invertible transformation on jets.

Indeed on a coordinate patch with a fixed invertible jet minor, evaluate \(T_y\) on the associated basis functions. The vector of results lies componentwise in a fixed finite span. Inverting the jet matrix, which depends on the fiber coordinate but not on \(y\), shows that the second-order coefficients as functions on the patch lie in a fixed finite-dimensional space as \(y\) varies. The determinant of the vertical cometric therefore does too. But the volume identity gives
\[
                       \det C_y(z)=c(y)c_0(z)h(y,z)^{-4}
\]
with the fixed coordinate factor \(c_0\) from \(\rho\) and a positive horizontal factor \(c(y)\). The invertible-directions argument applied on a connected patch gives constant ratios of the \(h(y,\cdot)\) there. If the full-rank patches are dense, continuity of the first derivatives makes the ratios constant on the entire fiber.

The same argument applies to conjugates of \(T_y\) by the flows of \(B_i(y)\). These are \(\rho\)-preserving, so the determinant formula still uses the same fixed factor and the translated \(h\), without a requirement that the flows be isometries. As before \(h=a(y)b(z)\) with \(b\) preserved by every \(B_i(y)\). The physical drift is then basic on the component, so all reached finite sums are constant on that component. This would make \(\mathcal F\) a line, contrary to even one full second-jet minor in positive dimension. In the analytic case full rank at one point implies the dense-open hypothesis by analytic continuation of minors. \(\square\)

## 15. Two hidden coordinates can sustain a genuine rank-three module

The codimension and conformal hypotheses have content. The following example has an exact finite-displacement spectral grid, including a sharp one-clock lower bound, but the gradient-quotient drift test fails. Its observed functions are finite spectral sums rather than a complete eigenspace band. Thus it does not assert failure of a complete-band rescue theorem.

Use angles \(y,\theta,\phi\) of period \(2\pi\), \(t=\theta-y\), \(c=\cos t,\ s=\sin t\). Fix \(0<\epsilon<1/4\) and set
\[
       h=1+\epsilon c,\qquad
       \alpha=\frac{2\epsilon}{2-\epsilon^2},\qquad
       a=1+\alpha c,\qquad
       ds_X^2=dy^2+a^{-1}d\theta^2+a h^4 d\phi^2 .
\]
All coefficients are strictly positive. Use normalized probability volume proportional to \(h^2\,dy\,d\theta\,d\phi\) and the two measured functions \(\cos y,\sin y\). Their gradient algebra consists of the real trigonometric polynomials in \(y\), and horizontal motion has \(y\) affine in time with unit \(y\)-cometric. Thus \(e=s_{\rm phase}=1\). The drift of the actual Laplacian on a base function is
\[
                      L f=-f''-2(\partial_y\log h) f',
\]
where the derivative of \(h\) holds \(\theta\) fixed. It varies along a connected regular fiber, so (PAH4) fails.

On the \(\phi\)-invariant subspace conjugate by the normalized factor \(h\) to flat measure. In the \(y,t\) coordinates the operator becomes
\[
      \widehat L=-\partial_y^2+2\partial_y\partial_t
                    -\partial_t((1+a)\partial_t)+\alpha\epsilon-2\alpha c .
\]
Indeed before changing variables the additional potential is
\[
      h^{-1}\big(\partial_y^2h+\partial_\theta(a\partial_\theta h)\big)
        =\frac{\alpha\epsilon-2\epsilon c-2\alpha\epsilon c^2}{1+\epsilon c}
        =\alpha\epsilon-2\alpha c .
\]
Write \(\mathcal F=\operatorname{span}_{\mathbb C}\{1,c,s\}\). The \(t\)-only part \(T\) of \(\widehat L\) satisfies
\[
        T1=\alpha\epsilon-2\alpha c,\qquad
        Tc=-\alpha+(2+\alpha\epsilon)c,\qquad
        Ts=(2+\alpha\epsilon)s.
\]
In particular \(Th=0\). Each Fourier space \(e^{iny}\mathcal F\) reduces \(\widehat L\), with matrix \(n^2+2in\partial_t+T\) there. The measured multiplications connect only \(n\) and \(n\pm1\).

These entire three-dimensional spaces occur in the reached representation. Starting from \(h\) one obtains \(e^{iny}h\) by measured multiplication. For \(n\ne0\) the operator on the block gives the direction \(s\) from \(h\), then \(c\) from \(s\), and the constant from \(h,c\). Multiplying back also gives the full \(n=0\) block. Conversely the displayed direct sum is invariant. Thus \(\mathcal W\) consists in the physical variables of the finite sums of \(e^{iny}\mathcal F/h\), and \(\mathcal K\mathcal W\) has rank exactly three over \(\mathbb C(e^{iy})\). Evaluating over a single real fiber already gives independence of its three directions. The measured functions themselves lie in the two finite \(n=\pm1\) blocks, so the differential words have the required finite support. The dependence of the two vertical metric factors on \(t\) is not conformal in the horizontal trivialization, in accordance with AC2.

Taking a product with a flat \((e-1)\)-torus and measuring the sine and cosine of each added coordinate gives the same phenomenon in every \(e\), in ambient dimension \(e+2\). The horizontal metric and phase space of the gradient quotient are flat and of full transverse rank \(e\); the rank-three defect persists. Real orthonormal eigenbases of the reached sums are obtained by pairing complex conjugate Fourier blocks, using the frequency lattice modulo overall sign, and choosing an eigenbasis of size at most three in each complex block. Folding each coordinate by absolute value gives bounded occupancy and bounded edge distances on an \(e\)-grid. No diagonalization of the measured functions as extra letters is assumed.

### 15.1. Exact placements for the specified finite-sum letters

For these letters the grid gives the upper dimensions \(e\) directed and \(e+1\) reversible for bounded stationary marks on any compact interval of positive times. For clarity about the finite-sum issue, here are the modifications to the constructions in §5. Center and orthonormalize the nonconstant letters, including the blank separately, and put the union \(J\) of their finite numerical supports in the low core. Multiplication matrices are those of the **specified letters**, not of all the modes in \(J\). In the directed formulas [C14–C17](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) the inserted letters in the sign sum and the triple quadrature use this orthonormal family. These formulas need only its orthonormality and the asymmetric heat factorization. C18 diagonalizes individual eigenmodes, which is unnecessary for the word law; the whole low system still has its usual heat matrix. The boundary sign positions avoid all of \(J\). The tail estimates are unchanged.

For [S §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md), designate all indices of \(J\) in the conditional independent-sign part, taking them and their mark neighbors in the core. A letter \(f_p=\sum_{j\in J} c_{pj}\phi_j\) has sign variable \(\sum_{j\in J}c_{pj}\xi'_j\). Use that variable in the correction \(F_{ik}\) in place of the individual sign associated to a letter. The new variables are centered with identity covariance because the rows of \(c\) are orthonormal, and are bounded by a fixed constant. Choose the profile tolerance smaller by that fixed factor. The same conditional triple computation applies by covariance. When an index belongs to \(J\), all nonzero triples through it are already at the constant profile. This proves the claimed word identities. The finite ambient low completion of §5 supplies the positive kernel. These are placements of the prescribed record, without claiming that extra unmeasured letter multiplications have been matched.

### 15.2. Sharpness even at one clock for a generic parameter

Fix any one positive tick \(\tau\). Outside a countable exceptional set of \(\epsilon\in(0,1/4)\) the same two dimensions are necessary for this record at that tick, under concentration for the directed lower bound. The proof uses an interpolation different from a scalar quadratic formula: here each Fourier position can split into three energies.

Write the added angular variables as the other \(e-1\) coordinates, and use signed complex combinations of the observed cosines and sines to shift Fourier indices by the coordinate vectors. All powers and signed filters below can be realized using positive waits. At any *specified* position the heat has at most three distinct positive eigenvalues, so an identity between consecutive shifts or a desired spectral projection can be interpolated in at most three positive powers. The coefficients of a word may depend on its intended position. On other inputs even the untuned words still shift the Fourier index by the prescribed amount. This gives at least \(c m^e\) independent columns from the constant at cost \(O(m)\), using distinct target indices. All adjoint pair products of columns stay in a frequency box of side \(O(m)\). Real and imaginary parts, or complexification of the real rank test, give the same dimension lower bound.

On the three-dimensional block at first-coordinate index \(n\) write \(\lambda_i(n,\epsilon)\) for its energies without the other additive squares. They can be chosen real analytic in \(\epsilon\) for each fixed integer \(n\) in a neighborhood of \(0\) and throughout the positive interval. At zero the three labels are
\[
                    n^2+2 i n+d_i,\qquad
               i\in\{-1,0,1\},\quad d_0=0,\quad d_{\pm1}=2 .
\]
Here \(i\) is an integer index. To check analyticity directly, the normalized real basis \(1,\sqrt2 c,\sqrt2 s\), with a fixed complex phase on the last vector, gives a real symmetric tridiagonal matrix with nonzero consecutive couplings proportional to \(\alpha,n\) for \(n\ne0,\epsilon>0\). The first row and then the next determine an eigenvector by its first coordinate, so all roots are simple. At \(n=0\) the constant ground state and its orthogonal cosine mixture give the two-by-two block, separate from the sine. At zero an isolated double root if present splits analytically: remove the simple root by the implicit function theorem and use the real analytic square root of the remaining quadratic discriminant, nonnegative on a two-sided interval. There is no triple root. The zero-coordinate ground eigenvalue is zero throughout.

Take \(b=\lceil C_0\sqrt m\rceil\) with \(C_0\) a sufficiently large fixed constant and a fixed short displacement \(a=5\), increasing \(b\) if needed for the first finitely many \(m\). On the constant make a path of \(b\) positive first-coordinate shifts with identities interpolated at the prescribed successive labels. At positions \(0,a,b\) include the desired spectral projections. The channels at \(a,b\) are chosen to be the continuations of the modes \(i=0\) at \(\epsilon=0\); the initial projection selects the zero mode. The ideal output is nonzero at \(\epsilon=0\), because the starting \(h\) there is precisely the constant mode. Thus it is nonzero except for a discrete exceptional set for each \(m\), by real analyticity of the simple target projections.

Insert at these checkpoints a polynomial in the two heat ratios. On any numerical expansion the values at an initial first-coordinate position \(n\), for a fixed triple of channel choices \(i,j,k\), are
\[
  X_n=\exp[-\tau(\lambda_j(n+a,\epsilon)-\lambda_i(n,\epsilon))],
  \qquad
  Y_n=\exp[-\tau(\lambda_k(n+b,\epsilon)-\lambda_i(n,\epsilon))].
\]
Other coordinate energies cancel. The target point is the triple \((0,0,0)\) at \(n=0\). At zero parameter each competing triple has
\[
              (X_n,Y_n)=(A z_n^u,B z_n^v),\qquad
 z_n=e^{-2\tau n},\quad u=a+j-i,\quad v=b+k-i ,
\]
where \(A,B>0\) are constants for that tuple. Both integers \(u,v\) are positive and \(u\le7\). For an input box \(|n|\le C_1m\), omit a fixed bounded interval \(|n|\le C_2\) from the competitors. The interval can be chosen independently of \(m\) to contain every integral \(n\) having target \(X\) at zero parameter, using the fixed \(a\) and the nine possible first two indices.

Choose \(l=\lceil C_3\sqrt m\rceil\) large enough that the monomial grid \(X^rY^s,\ 0\le r,s\le l\), has more columns than the number of competitors plus the target. Choose \(C_0\) so large that \(v>7l\). The exponents \(ur+vs\) are all distinct. At \(\epsilon=0\) evaluation on the competing points alone has full row rank by the generalized Vandermonde argument: a nonzero linear combination of \(k\) distinct real powers on the positive line has at most \(k-1\) distinct positive zeros, by division by the least power and Rolle induction. If the target lies on the same positive monomial curve it gives a further independent row by the same argument. Otherwise add the two monomials needed for \((X/A)^v-(Y/B)^u\), which vanishes on the curve and not at the target. Thus the augmented evaluation matrix has full row rank, with all individual exponents \(O(\sqrt m)\). A nonzero minor persists outside a discrete exceptional set of parameters. This gives a polynomial equal to one at the actual target and zero at the indicated actual competitors for each tuple. Multiply all 27 factors. Clearing negative powers of the initial heat costs \(O(\sqrt m)\) additional steps; normalize at the target. The zero statements are purely numerical and hold on every path, including off-target intermediate branches.

On the remaining coordinates append one run of \(b\) shifts in each required coordinate. In these runs use plain positive heats between the shifts. All three internal channels are unchanged, since the squared frequencies of the added coordinates act by scalars on the three-dimensional block. At a short and a long checkpoint of displacements \(1,b\) the ratios relative to the start of that run, divided by the target ratios, are \(e^{-2\tau n_j}\) and its \(b\)-th power. A univariate interpolation killing all \(0<|n_j|\le C_1m\), normalized at zero, has degree \(O(m)\). Replace each exponent by its quotient and remainder modulo \(b\) on the two ratios. The cost including clearing is \(O(b+m/b)\). The ideal target after the first run is a single nonzero channel, so this operation preserves it up to a known nonzero scalar.

The resulting word sum kills all inputs in the box except possibly \(|n|\le C_2\) with other coordinates zero. A fixed initial heat polynomial kills their nonconstant energies, preserving the unit. The total selector length is \(O(\sqrt m)\). Its adjoint product on one is supported in the testing box for all sufficiently large \(m\), since every term has the same prescribed displacement. Normalize to obtain the constant projector there as in [TO](angle.md). The alternating cut and reversible nested packing then give the lower bounds. All exceptional sets used here form a countable union of discrete sets for the fixed \(\tau\). This proves sharpness at that clock and on any compact interval containing it for the same parameter.

### 15.3. Removing the exceptional parameters

In fact the same sharpness holds for **every** \(0<\epsilon<1/4\) and every prescribed positive tick. Here is a separated interpolation estimate replacing the analytic-minor argument in §15.2. It uses bounded errors rather than exact quadratic channels and also works for any fixed bounded Hermitian perturbation of the three-channel pencil in this proof.

Order the channels at each integer \(n\) so that
\[
       \lambda_i(n)=n^2+2i n+d_i(n),\quad i\in\{-1,0,1\},
                  \qquad |d_i(n)|\le\|T\|.
\]
This is the min–max inequality applied to the diagonalizable \(2\sqrt{-1}\,n\partial_t\) term. More explicitly the unperturbed row has eigenvalues \(n^2-2n,n^2,n^2+2n\), matched by increasing order on both sides. No regularity of \(d_i(n)\) is needed. At the initial index zero choose the true ground projection. At \(a,b\) choose any channel projections making the target output nonzero. This is possible by summing over the complete resolutions at both indices: with identities there the translated ground vector is nonzero.

For one competing channel triple use \(u=a+j-i\) and \(v=b+k-i\) as before, and divide \(X,Y\) by \(e^{-\tau(a^2+2ja)}\) and \(e^{-\tau(b^2+2kb)}\), respectively. On row \(n\) the scaled ratios are
\[
        \exp[-2\tau(un+\eta_n)],\qquad
        \exp[-2\tau(vn+\zeta_n)]
\]
with \(|\eta_n|+|\zeta_n|\le C\). At the target, inserted as a single row of index zero, the channel choices can differ from this tuple. Nevertheless \(|\eta_*|\le C\) and \(|\zeta_*|\le C b\) with a uniform constant, since \(a\) is fixed. These estimates concern the exponent errors after dividing out \(2\tau\).

Use the monomials \(X^rY^s\), \(0\le r,s\le l\), with \(l=O(\sqrt m)\) and \(b\) chosen so large that \(v>2u l\) and \(v\ge b/2\) for all tuples. Write \(\mu=ur+vs\). The \(\mu\)'s are distinct integers and every two satisfy
\[
             |r-r'|+b|s-s'|\le C'|\mu-\mu'|.
\]
For \(s=s'\) this is immediate; otherwise \(v|s-s'|-ul\ge v|s-s'|/2\). Therefore the error \(e_{ij}=r_j\eta_i+s_j\zeta_i\) for row \(i\) and column \(j\) satisfies
\[
                  |e_{ij}-e_{il}|\le L|\mu_j-\mu_l|
\]
for a constant \(L\) independent of \(m\), even on the target row.

Choose a fixed integer \(M\ge4L+1\), increased below depending on the tick. Split all competitors with \(|n|\ge M\) into their congruence classes modulo \(M\). For each class separately insert the target row \(0\), order the row indices \(n_i\) increasingly, and choose as many of the monomials as there are rows, ordering their \(\mu_j\) decreasingly. The size of the monomial box in §15.2 suffices. Consecutive row gaps are at least \(M\). The evaluation matrix now has entries
\[
                     \exp[-2\tau(n_i\mu_j+e_{ij})] .
\]
Take column offsets \(c_{j+1}-c_j=(n_j+n_{j+1})(\mu_{j+1}-\mu_j)/2\), multiply column \(j\) by \(e^{2\tau c_j}\), and normalize each diagonal entry by row scaling. In the exponent difference from the diagonal, before the factor \(-2\tau\), the \(j>i\) terms are bounded below by
\[
      \sum_{k=i}^{j-1}
         \left(\frac{n_k+n_{k+1}}2-n_i-L\right)(\mu_k-\mu_{k+1})
                     \ \ge\ \tfrac14 M(j-i)^2 .
\]
For \(j<i\) the same inequality follows by reversing the sum. Every off-diagonal entry is thus at most \(e^{-\tau M(j-i)^2/2}\). Increase \(M\) so twice the sum over positive differences is below one. Strict row diagonal dominance proves invertibility. This is an exact rank argument, with no assertion about the conditioning of the original evaluation matrix.

Each class therefore has a factor equal to one at the target and zero on its competitor rows. Multiply over the fixed \(M\) classes and channel triples. All exponents remain \(O(\sqrt m)\). The only untreated first coordinates have \(|n|<M\), a fixed list removed at the end of §15.2 after the other coordinates are filtered. The selector and the lower bounds go through for every parameter and clock, superseding the countable exception of §15.2.


## 16. Single-clock selectors for matrix Fourier systems

The interpolation above extends to genuinely nonseparable channel energies, including noncommuting matrix pencils. The following statement is independent of the angular drift arguments.

Use reached Fourier blocks indexed by \(n\in\mathbb Z^e\), all of the same finite dimension \(r\). Assume the measured signed span contains the scalar coordinate shifts by \(\pm e_j\) and the blank, and the unit is in the zero block with simple energy zero. For the lower bound it suffices to test just those shifts. Suppose the positive-time heat is diagonal by blocks and the \(r\) component energies, with multiplicities, can be listed as
\[
               \lambda_i(n)=n^t S n+u_i(n),\qquad
               |u_i(n)-u_i(n')|\le C|n-n'|                     \tag{AM6}
\]
for one invertible real symmetric \(S\). Here \(S\) is necessarily positive definite for nonnegative energies. For example \(u_i\) can be the ordered eigenvalues of an arbitrary affine Hermitian pencil on the internal space, by the min–max principle. There is no commutation assumption on the coefficient matrices.

**Theorem AF.** On the frequency cube \(|n|_\infty\le m\) there is a constant selector at one prescribed positive tick with length \(O(1+m^{2/3})\). If \(u_i(n)=v_i\cdot n+O(1)\) for a fixed list of linear functionals, one can take \(O(1+\sqrt m)\). Thus in the stationary setting the directed and reversible lower bounds are \(e,e+1\) with their usual respective hypotheses. For a smooth compact ordinary-heat realization with these finite spectral letter shifts, the exact upper dimensions follow as in §15.1. The latter conclusion also permits finitely many additional finite-sum letters with bounded Fourier displacement.

**A list of checkpoints.** Take two integers \(a,b\), and visit displacements \(a e_j,b e_j\) for \(j=1,\ldots,e\) by unit shifts, in a fixed order with total length \(O_e(b)\). Insert identities by positive heat interpolation on the intended intermediate blocks. On the initial and checkpoint blocks use spectral projections. Some choice of the latter gives a nonzero product from the ground state, because summing over all choices gives the nonzero scalar shift. With target measurements fixed in this way, consider any tuple of other energy indices at the same checkpoints and initial position. There are at most \(r^{2e+1}\) such tuples independent of \(m\). Allowing repeated values never causes a problem.

Divide the checkpoint heat factors by the initial heat and by the uniform scalar corresponding to the pure quadratic displacement \(q(a e_j)\) or \(q(b e_j)\). For initial index \(n\) the two vectors of ratios have logarithms, scaled by \(-1/(2\tau)\), of the form
\[
             A_n=a S n+E_n,\qquad B_n=b S n+F_n .
\]
The vector errors need not be affine, but are uniformly Lipschitz in \(n\) for each fixed tuple, with \(E_0=O(a)\) and \(F_0=O(b)\). The target values \(A_*,B_*\) have these same bounds at the origin, even if their channel choices differ. We will interpolate any one tuple separately, prescribing zero at all its competitors except a bounded neighborhood of the origin, and one at the target.

### 16.1. Lipschitz errors

Set \(a=\lceil m^{1/3}\rceil,\ b=a^2,\ L=b/a=a\), excluding finitely many small \(m\). Use the row coordinates
\[
      x_n=(A_n-A_*)/a,\qquad
      y_n=(B_n-B_*)/a=Lx_n+\Delta_n .
\]
The target is \((0,0)\). On the box \(|\Delta_n|\le C_0(1+m)\). For the same tuple the map \(n\mapsto x_n\) is uniformly bi-Lipschitz once \(a\) is large, because \(S\) is invertible and the error Lipschitz bound is divided by \(a\). Also \(|x_n|\ge c|n|-C_1\). These statements do not require differentiable eigenvalue branches.

Put \(R=C_2(1+m)/L\), with \(C_2\) fixed large. Partition the \(x\)-space into cubes \(R l+[-R/2,R/2)^e\), \(l\in\mathbb Z^e\), and separate their indices into classes modulo three in each coordinate. Within one class two points from different cubes have distance at least \(R\). Include the target in each class; its central cube is separated from every noncentral cube by at least \(R/2\) when measuring from the target itself. Also subdivide the competitor lattice by coordinate residues modulo a fixed large integer \(M\), omitting \(|n|_\infty\le M\). Thus in each interpolation problem all rows, including the target, have \(x\)-coordinates at mutual distance at least a fixed large constant \(D\), obtained by increasing \(M\). The number of problems is bounded independently of \(m\).

For each row \(j\) choose an integer vector \(s_j\) by rounding minus its cube center divided by \(L\). Use \(s=0\) at the target. Then take \(r_j\) by rounding \(-x_j-Ls_j\). The monomial exponents \((r_j,s_j)\) have norms \(O(R+L)\) and \(O(1+m/L)\), respectively. Set
\[
                 \mu_j=r_j+Ls_j=-x_j+e_j,\qquad |e_j|\le C_3.
\]
Distinct rows give distinct monomials since \(D>2C_3\). Within a cube the \(s_j\) coincide; for different cubes the separation gives
\[
                       |s_j-s_i|\le C_4|x_j-x_i|/L.
\]
The constants here do not depend on \(C_2\) once \(R\ge L\). Centering the ratio vectors by their target values only rescales the monomial columns. Their evaluation entries are therefore
\[
            \exp[-2\tau a\,(x_i\cdot\mu_j+\Delta_i\cdot s_j)] .
\]
Add to the bracket in column \(j\) the constant \(\tfrac12|x_j|^2-x_j\cdot e_j\), and normalize each row by its diagonal. These are nonzero scalar row and column operations. The bracket difference from the diagonal becomes
\[
      \tfrac12|x_i-x_j|^2+(x_i-x_j)\cdot e_j+
                                      \Delta_i\cdot(s_j-s_i).
\]
The last term is zero in the same cube. Otherwise it is at most \(C_0 C_4(1+m)|x_i-x_j|/L\) in absolute value, absorbed by one eighth of the squared distance by choosing \(C_2\) large. The middle term is also absorbed by one eighth by taking \(D\) large. Thus the normalized diagonal is one, with off-diagonal entries at most \(\exp[-\tau a |x_i-x_j|^2/2]\). By Euclidean packing of \(D\)-separated points their row sums off the diagonal are less than one after a fixed enlargement of \(D\). This proves invertibility.

Consequently each interpolation uses Laurent monomials with absolute exponents \(O(m^{2/3})\). Multiply the bounded number of factors, clear all negative powers at every checkpoint and at the initial position, then renormalize on the target. No number of summands enters the length, only the largest simultaneous power cost. Including the shifts this costs \(O(m^{2/3})\). A fixed initial heat polynomial removes the omitted bounded cube except for the unit. The selector is nonzero on the target and kills the rest of the input box. Its normalized adjoint product is the desired projector there, because all terms have the same net displacement.

### 16.2. Affine branches up to bounded errors

Now take \(a\) a sufficiently large **fixed** integer and \(b=\lceil\sqrt m\rceil\), increasing it for finitely many small \(m\). For every fixed tuple the unscaled matrices of the linear parts are \(M=aS+O(1),\ N=bS+O(1)\), both invertible with uniformly controlled inverses of size \(O(1/a)\) and \(O(1/b)\). Put
\[
     x_n=A_n-A_*,\qquad y_n=B_n-B_*=C x_n+\Delta_n,\quad C=NM^{-1}.
\]
The centered errors in these two affine representations are \(O(1)\) and \(O(b)\), respectively, the latter allowing the different target tuple. Thus \(|\Delta_n|\le C_5 b\). Take \(a\) large enough to dominate the bounded *within*-tuple errors by the linear slope for distinct integer positions. The separation argument, or just the Lipschitz assumption in (AM6), applies as before.

Use cubes of side \(b\), with the same finite coloring and extra fixed separation. Round \(-C^{-t}\) times the cube center for \(s_j\), and round \(-x_j-C^t s_j\) for \(r_j\). Their norms are \(O(1+m/b)\) and \(O(b)\). On different cubes \(|s_i-s_j|\le C_6 |x_i-x_j|/b\), and within a cube it is zero. The preceding calculation with \(\mu_j=r_j+C^t s_j\) now has error bounded by \(O(|x_i-x_j|)\), absorbed by the squared distance after a fixed enlargement of \(D\). The same diagonal dominance proves the bound \(O(\sqrt m)\).

For either version, \(c m^e\) independent columns are obtained by translating the ground vector to distinct indices using identities interpolated on the finitely many local channels, at cost \(O(m)\). Their adjoint pair products stay in a fixed multiple of the input cube. Since both selector lengths are \(o(m)\), the alternating and nested packing arguments of TO apply. The upper word construction in the smooth setting uses just the sparse orthogonal grid of the bounded-dimensional Fourier blocks, with the finite-sum letter modification in §15.1. For real-valued data the usual real structure pairs opposite Fourier blocks. Forming real and imaginary parts after conjugate pairing and folding signs gives bounded occupancy and displacement. This completes AF. \(\square\)
