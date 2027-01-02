# Quadratic labels when the full phase rank is transverse

On an incomplete observation quotient the transverse Laplacian has a drift coming from integration along invisible fibers. It is not in general the volume Laplacian of the transverse metric. This changes the linear part of the spectral labels. The leading quadratic law still holds under a rational drift test and a semidefinite twist, even for a singular twist with irrational kernel. A second criterion allows indefinite twists. The proof combines [PAH](partial-actions.md) and [QL](quantized.md) with an ordering argument ruling out a positive leading drift.

## 1. Hypotheses and the label law

Use the notation and assumptions of [partial-actions](partial-actions.md), with transverse rank \(e\ge1\) on a closed connected Riemannian manifold. Recall \(\mathcal A\) is the gradient algebra of the real marks, \(\mathcal H\) the reached Hilbert space, and \(\mathcal W\) the complex algebraic sum of reached energy spaces. All measured differential words on \(1\) have finite spectral support and span \(\mathcal W\) by finite spectral interpolation. In particular \(\mathcal W\) is invariant under \(L\) and multiplication by every member of \(\mathcal A\). The following assumptions are additional.

* On a component of the regular horizontal dynamics the angular torus has dimension \(s=e\). Use a lattice angle basis of period \(2\pi\) and its dual action coordinates. The transverse Hamiltonian and angular velocities are
\[
              H=\tfrac12 I^\top S I,\qquad \lambda=S I
\]
with \(S\) symmetric constant on that chart, by (PAH3). We use the effective phase torus with a dense generic time line. Thus \(S\) has no nonzero rational vector in its kernel.
* In a transverse chart \(u_1,\ldots,u_e\) from the gradient algebra, the drifts \(Lu_i\) belong to \(\mathcal K=\operatorname{Frac}(\mathcal A_\mathbb C)\), meaning equality wherever their nonzero denominators are defined. This holds, for example, when the measured finite space is \(L\)-invariant and attains rank \(e\) somewhere. The condition is invariant under passing to another transverse tuple from \(\mathcal A\) by the diffusion chain rule.

The second condition implies (PAH4). Indeed it gives measurability in the completed gradient algebra, by finite spectral unique continuation for nonzero denominators. All finite reached sums belong to \(\mathcal K\) on the ordinary regular chart: coordinate derivatives preserve this field by the inverse Gram formula, and
\[
      Lr=\sum_i(Lu_i)\partial_i r-\sum_{ij}\Gamma(u_i,u_j)
                                             \partial_i\partial_jr .
\]
Thus \(L\) preserves the rational expressions as germs, and these compute the actual differential words wherever defined. Equalities extend across any exceptional denominators by continuity for the smooth vectors. A nonzero finite spectral sum has no open zero set.

**Theorem HQ.** Suppose in addition that \(S\) is positive semidefinite. On one fixed regular transverse action torus, the angular restriction of every member of \(\mathcal W\) is rational in \(z_j=e^{i\theta_j}\), with injective restriction. There is a nonempty open ball of leading directions and a fixed real vector \(b\) such that for every rationally independent direction \(\xi\) in this ball and every nonzero reached eigenfunction \(\psi\),
\[
             E(\psi)=Q(m)=m^\top S m+b\cdot m,\qquad
                              m=N_\xi(\psi)\in\mathbb Z^e .        \tag{HQ1}
\]
Here \(N_\xi\) is the largest Laurent exponent in the order given by pairing with \(\xi\), extended to rational functions by subtraction. The linear coefficient includes the transverse drift. It is not prescribed by the determinant of the transverse cometric alone.

Every spectral projection on \(\mathcal W\) weakly decreases leading order. Each eigenspace admits a basis with distinct labels, and labels of different energies are disjoint at a fixed ordering. The actual spectrum contains \(Q(\sum k_i m_i)\), \(k_i\in\mathbb N_0\), for \(e\) independent integral labels \(m_i\), with at least the indicated multiplicities at collisions. Section 4 gives an extension of the theorem to other signs of the twist.

## 2. The local input from the action calculation

The regular horizontal phase chart is an ordinary transverse cotangent chart, even though the global observed space can be singular. Its local angular orbits are Lagrangian by isotropy and dimension. As in [QL §2](quantized.md) their projection has full rank somewhere. Otherwise over a point of an angular projection patch of maximal rank \(l<e\), the fiber has constant tangent equal to the annihilator of the projected tangent space by the Lagrangian property. Its image in the momentum fiber contains an open set in an affine plane of dimension \(e-l\), impossible on a positive kinetic ellipsoid. Work on a product of small regular angle and action neighborhoods where the projection is a local diffeomorphism in the angle variables. In canonical coordinates, an action-dependent angular origin shift changes Laurent coefficients but not supports.

The marks and all gradient expressions are Laurent on this patch, with coefficients depending analytically on the actions. Indeed the original angular expansion is part of the regular phase chart, and products and the canonical Poisson bracket
\[
             \Gamma(f,g)=\{F,X_H G\},\qquad
                       X_H G=(S I)\cdot\partial_\theta G
\]
preserve this class for positional observables. These are identities of the transverse metric. In particular the field \(\mathcal K\) embeds into the rational Laurent field over the coefficient germs. Restriction at any action value having open angular projection is also faithful on positional functions in \(\mathcal K\), by unique continuation of their algebra numerators on the lifted open set.

Write \(a^{ij}\) for the transverse cometric in the projected angular coordinates at a fixed action. The following simultaneous form of (QL4) is useful. One can fix **one** action value with open projection such that
\[
            a^{ij}=S_{ij}+\text{strictly lower order terms}       \tag{HQ2}
\]
for every rationally independent leading direction. Terms identically zero have order \(-\infty\).

To justify the use of QL, its leading-independence argument in §§2–4 is local on a regular Lagrangian phase patch. The needed inputs are the fixed Laurent characters, algebraicity of the gradient expressions in the \(e\) transverse coordinates by [PH §5](horizontal.md), the positive homogeneous speed scaling on the cotangent chart and the dense generic time line. None involves the first-order drift. In particular the residue argument of (QL2a–b) works on the transverse patch: equal leading exponents cancel angular origin shifts in a coefficient ratio, and the positional bracket kills derivatives of this ratio in the span of the leading exponents. Together with homogeneity this leaves at most \(e-r-1\) independent residues if that span has rank \(r<e\), whereas the valuation dimension count requires \(e-r\). Algebraicity of the residues over the transverse field and momenta follows from the same finite Hankel reconstruction. Thus for each direction there are \(e\) positional polynomials, with constant complex coefficients, whose leading exponents as action germs are independent.

Using these polynomials in the Gram formula for \(a\) gives (HQ2) first over the field of action germs. In detail, divide each angular derivative row by the leading term of its polynomial. With the leading exponents as the rows of \(M\), the normalized derivative matrix has leading matrix \(iM\), and the normalized Gram matrix has leading matrix \(-MSM^\top\) by (QL3). This implies (HQ2) by inversion. To specialize simultaneously, write all entries of \(a-S\) using the original transverse coordinate tuple and the adjugate formula, with **one fixed finite list** of Laurent denominators and numerators over action germs. Avoid the zeros of their finitely many nonzero coefficient germs and retain open angular projection. All Newton supports are unchanged, so every strict order comparison just proved persists at the chosen action. The cometric is rational and nonsingular as a matrix of rational functions, even when its leading matrix \(S\) is singular.

On this angular chart the actual reached generator has the coordinate form
\[
                     L=-a^{ij}\partial_i\partial_j+B^j\partial_j,
                         \qquad \partial_i=\partial_{\theta_i}.   \tag{HQ3}
\]
Its drift \(B\) is rational by the chain rule, the rational \(Lu_i\), and the invertible angular Jacobian. Moreover
\[
            \zeta_i=(a^{-1})_{ij}
                             \big(B^j+\partial_l a^{lj}\big)
                 \quad\text{is a closed rational one-form}.       \tag{HQ4}
\]
Indeed the pushforward density for the measure on the regular quotient is smooth and positive locally by the proper submersion and [PAH §10](partial-actions.md). In angular coordinates the generator is symmetric with respect to that density \(w\). One can test with functions supported on this quotient box, smoothly extended by zero after pullback. The only symmetric real diffusion on the box with this cometric and annihilating constants is the divergence-form one, giving \(\zeta=-d\log w\). Closedness on the open real box is a rational identity. The density itself need not be rational.

## 3. Why a growing drift is severely restricted

All orders below are calculated on the single chosen torus. For any translation-invariant total order on \(\mathbb Z^e\), the leading exponents of the Laurent polynomials coming from \(\mathcal A_\mathbb C\) span rank \(e\). At this stage constant-coefficient positions suffice: the field generated by their restrictions has transcendence degree \(e\) by the open angular projection, so the full rational Laurent field is algebraic over it. In an algebraic equation for \(z_j\), at least two terms have the same largest order, after writing the coefficients as fractions of the algebra elements. It follows that a positive multiple of the \(j\)-th unit vector belongs to the exponent group of those fractions. This proves the rank assertion even for a lexicographic order which is not given by a single real direction.

Fix a rationally independent direction \(\xi\). Suppose some entry in (HQ4) has positive order. Let \(\delta\ne0\) be the largest exponent of the one-form entries, and \(c\) their common vector of coefficients at that exponent. Closedness gives \(\delta_i c_j=\delta_j c_i\) since angular derivatives multiply the leading terms by \(i\delta_i\). Thus \(c=c_0\delta\) with \(c_0\ne0\). By (HQ2), \(B\) then has that same largest exponent with coefficient \(c_0 S\delta\ne0\). This conclusion uses the absence of an integral null vector and does not require that \(a^{-1}\) be bounded in the chosen order.

For a nonzero finite reached sum of leading exponent \(m\), the only possible coefficient at \(m+\delta\) in its image under \(L\) is its original leading coefficient times
\[
                              i c_0\,\delta^\top S m .
\]
No higher term can occur. Indeed the second-order coefficients and the differentiated cometric in (HQ4) have order at most zero. Therefore
\[
     \delta^\top S(m+j\delta)=0
                   \quad\text{for some integer }j\ge0            \tag{HQ5}
\]
for **every** leading label \(m\) of \(\mathcal W\). Otherwise all successive powers of \(L\) would produce strictly increasing orders and hence independent vectors, contradicting finite spectral support. The full exponent rank on the algebra excludes \(\delta^\top S\delta=0\) in (HQ5). Consequently
\[
       h_\delta=\frac{S\delta}{\delta^\top S\delta}\in\mathbb Q^e,
       \qquad h_\delta\cdot m\in-\mathbb N_0
                    \quad (m\text{ any reached leading label}).  \tag{HQ6}
\]
Rationality follows by solving this system on \(e\) independent integral labels. An individual eigenfunction has \(h_\delta\cdot m=0\). Such an order cannot in general be ruled out merely by counting eigenfunctions, because cancellation between different eigencomponents could change the leading label of their sum.

## 4. Choosing a safe order

Let \(\mathcal D\subset\mathbb Z^e\setminus\{0\}\) be the finite set of possible differences of a numerator and a denominator exponent in each of the rational entries of \(\zeta\), retaining only those \(\delta\) with \(\delta^\top S\delta\ne0\) and \(h_\delta\in\mathbb Q^e\). In particular every possible positive leading exponent from §3 occurs in this list.

**Ordering criterion.** The conclusion of Theorem HQ holds if there is a symmetric positive semidefinite matrix \(P\) with no nonzero integral vector in its kernel such that
\[
                   P\delta=c_\delta h_\delta,\qquad
                      c_\delta>0\qquad(\delta\in\mathcal D).       \tag{HQ7}
\]
For positive semidefinite \(S\) use \(P=S\). If \(\mathcal D\) is empty one can take the identity. In particular an indefinite twist is allowed when \(S\delta\) is never proportional to a rational vector for nonzero integral \(\delta\). A single possible line of troublesome \(\delta\)'s is also harmless: for one representative use \(P=h_\delta h_\delta^\top+\Pi_{\delta^\perp}\), which is positive definite and sends \(\delta\) to \(h_\delta\) since \(h_\delta\cdot\delta=1\).

**Proof.** Write \(\langle x,y\rangle_P=x^\top P y\). We construct a lexicographic order using, successively, the functionals \(\langle m_j,\cdot\rangle_P\), where each \(m_j\) will be a leading exponent of one chosen algebra element. Suppose the independent vectors \(Pm_1,\ldots,Pm_j\) do not yet span \(\operatorname{ran}P\). Take the faces of all the algebra polynomials maximizing the current list of functionals lexicographically. Some such face contains an exponent \(m\) with \(Pm\) outside the current span. Otherwise, refine the list to any translation-invariant total order. All algebra leading exponents would map into that same proper span, contrary to the beginning of §3.

On this one finite face choose \(m_{j+1}\) maximizing \(\langle m,m\rangle_P\). All vectors of the face have identical orthogonal projection onto the span of the previous vectors in the Euclidean quotient by \(\ker P\). Some have nonzero perpendicular component, so the maximizer also does. Moreover it is the **unique** maximizer of \(\langle m_{j+1},\cdot\rangle_P\) on that face by Cauchy–Schwarz: two distinct integral exponents cannot have the same image modulo \(\ker P\). This fixes \(m_{j+1}\) permanently as the leading exponent of the chosen polynomial. The initial step uses the whole support as the face. After \(\operatorname{rank}P\) steps the list gives a total order on the lattice.

Realize all the finitely many needed comparisons by an ordinary direction in a small open ball about
\[
                   Pm_1+\epsilon Pm_2+\cdots+
                            \epsilon^{l-1}Pm_l,\qquad l=\operatorname{rank}P,
\]
with sufficiently small \(\epsilon>0\). The comparisons include the supports of the chosen polynomials and the sign of each \(\delta\in\mathcal D\) relative to zero. For an offending positive leading exponent \(\delta\), the first \(j\) with \(\langle m_j,\delta\rangle_P\ne0\) would give \(\langle m_j,\delta\rangle_P>0\), so \(h_\delta\cdot m_j>0\) by (HQ7). This contradicts (HQ6) on the very polynomial just selected. Thus every rationally independent direction in the ball gives all entries of \(\zeta\) order at most zero.

Shrink the ball to keep all the finitely many leading comparisons of the entries of \(\zeta\) fixed. Let \(z_0\) be the vector of their coefficients at exponent zero, using zero for entries of strictly negative order. The order-zero coefficient of \(B\) is \(S z_0\) by (HQ2)–(HQ4). We obtain on every leading term \(c z^m\) the diagonal coefficient
\[
                      m^\top S m + i(S z_0)\cdot m ,
\]
with no terms of greater order. In particular \(L\) never raises the chosen order on \(\mathcal W\). The same holds for each energy projection on a finite spectral sum by polynomial interpolation in \(L\). At least one spectral component of every nonzero sum retains its leading exponent. The corresponding eigenvalue makes this coefficient real. Full exponent rank now gives \(b=i S z_0\in\mathbb R^e\), in the range of \(S\).

Finally, within each finite eigenspace, ordinary elimination using a common Laurent denominator gives a basis with distinct leading labels. A label cannot occur at two energies by (HQ1). Select \(e\) independent leading labels from algebra polynomials at one direction, shrinking the ball further to preserve these choices. Products realize their entire additive semigroup, and projection onto the leading energy retains the exponent just proved. Distinct exponents at the same energy still witness independent eigenfunctions. This proves the theorem. \(\square\)

## 5. A test for rational drift from the observed degree counts

The rational drift assumption of HQ can be checked by a growth condition that does not mention quotient derivatives. This section does not need \(s=e\). Define
\[
       W_m=\text{the mixed propagated span through }m\text{ marks},
       \quad A_m=\text{the span of gradient expressions of cost }\le m,
           \qquad D_m=\dim W_m,\quad a_m=\dim A_m .
\]
Use complex scalars. The propagated spans are finite dimensional and spectral, and \(\bigcup W_m=\mathcal W\). The product and gradient commutator rules give \(A_j W_m\subset W_{j+m}\). By [PH §5](horizontal.md), \(a_m\asymp (1+m)^e\). All spaces and their dimensions are identified on the observed Gram space.

Inside the algebra of measurable functions modulo null sets, use denominators nonzero almost everywhere. More precisely let
\[
              \mathcal V=\mathcal K\mathcal W
\]
be the span over the field \(\mathcal K\) inside the algebra of measurable functions modulo null sets. Each member can be written \(w/a\) with \(w\in\mathcal W,\ 0\ne a\in\mathcal A_\mathbb C\), by the multiplication rule. Every nonzero numerator is nonvanishing almost everywhere by finite spectral unique continuation. Thus every nonzero member has a measurable reciprocal, even though \(\mathcal V\) itself need not be a field.

**Theorem HM.** Writing \(r=\dim_\mathcal K\mathcal V\) with infinity allowed,
\[
                        r\le\liminf_{m\to\infty} D_m/a_m .        \tag{HQ8}
\]
In particular a lower limit less than two forces the rational drift condition, with no assumption on whether the original measured gradients have rank \(e\). A placement in exactly \(e\) coordinates with the mixed stationary concentration hypothesis forces \(r<\infty\). Thus if the drift is not rational, at least two independent copies of the growing algebra are necessary in the reached degree counts.

**Proof.** Take a finite list of \(l\) independent vectors over \(\mathcal K\) from \(\mathcal W\), all of depth at most \(h\). Multiplying each by \(A_{m-h}\) gives a direct sum inside \(W_m\), so \(D_m\ge l a_{m-h}\). A shift in a merely polynomially bounded sequence need not preserve its asymptotic ratio at every index. Here one has the required stronger property
\[
                            a_{m-h}/a_m\to1                       \tag{HQ9}
\]
for each fixed \(h\). For completeness, this follows from the leading-section count below. When \(r=1\), the unit is a basis, so every finite spectral vector, in particular \(Lu_i\), belongs to \(\mathcal K\). At placement dimension \(e\), [AC3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) bounds \(D_m=O((1+m)^e)\), proving finiteness.

**Proof of (HQ9).** Choose one analytic transverse chart with coordinates \(u_1,\ldots,u_e\) from the algebra and fix a regular center. For each nonzero algebra germ take its first Taylor exponent in total-degree then lexicographic order. Products add exponents and echelon elimination gives exactly \(a_m\) distinct exponents \(S_m\subset\mathbb N_0^e\) at depth \(m\). Restriction is injective by unique continuation. These sets are nested, contain zero, satisfy \(S_j+S_m\subset S_{j+m}\), and include all coordinate units at some fixed depth by the functions \(u_i-u_i(0)\).

They lie inside \([0,C(1+m)]^e\). To justify the linear vanishing-order estimate, the transverse coefficient filtration of [H §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_horizontal.md) expresses every member as a fixed finite algebraic-field basis expansion with rational coefficients of polynomial numerator and denominator degrees \(O(1+m)\), with a common denominator at that depth. In more detail take the finite extension of \(\mathbb C(u)\) generated by the marks and their transverse cometric. Clear the finite multiplication tables, basis derivative matrices and generator coefficients with a single polynomial denominator. The spaces with denominator its \(j\)-th power and numerator degree at most \(C_0 j\) in each basis component are closed under one derivative up to a fixed additive cost and under products up to the sum of costs plus a constant. This follows by the quotient and product rules. Gradient operations satisfy the same cost bound. A degree-\(m\) expression uses at most \(m-1\) binary nodes after removing constants and expanding linear combinations. Thus the stated filtration applies.

Taking the field norm of a nonzero member gives a nonzero rational function with numerator and denominator of degrees \(O(1+m)\) by the fixed-size multiplication determinant. Choose the chart center off the common denominator, the discriminant and the fixed poles of the basis on the finitely many local algebraic sheets. All conjugates are then analytic at that center. The order of vanishing of the original germ is at most that of its norm, bounded by the numerator degree. This proves the box bound.

Let \(\Delta\) be the closed convex hull of \(\bigcup_{j\ge1} S_j/j\). It is compact with nonempty interior. Lattice Riemann sums give \(\limsup a_m/m^e\le\operatorname{vol}\Delta\). Conversely, take any finite collection of points from that union and include the scaled coordinate units. Pass to a common multiple \(j\) of the depths so \(S_j/j\) contains the selected points by repeated addition; \(S_j\) itself also contains the units by nesting. With \(P=\operatorname{conv}(S_j)\), every lattice point of \(lP\) is a sum of at most \(l+C_j\) elements of \(S_j\). Indeed round down nonnegative coefficients of total mass \(l\), leaving a bounded nonnegative integer vector filled by unit vectors. Padding with zero and taking \(l=\lfloor m/j\rfloor-C_j\) gives \(\liminf a_m/m^e\ge\operatorname{vol}(P/j)\). Finite inscribed hulls approximate \(\Delta\) in volume. Hence
\[
                      a_m\sim \operatorname{vol}(\Delta)m^e ,
\]
which proves (HQ9) and (HQ8). \(\square\)

## 6. Finite systems without the scalar drift hypothesis

Suppose \(r<\infty\) in HM, with no regularity assumed for the individual \(Lu_i\) as quotient functions. Choose \(w_1=1,w_2,\ldots,w_r\in\mathcal W\) forming a basis of \(\mathcal V\) over \(\mathcal K\). Put \(A^{ij}=\Gamma(u_i,u_j)\), and use the transverse derivatives \(\partial_i\) on \(\mathcal K\). For each \(i\), \(Lw_i\in\mathcal W\) and
\[
         [L,M_{u_j}]w_i=(Lu_j)w_i-2\Gamma(u_j,w_i)\in\mathcal W.
\]
Write the coefficient matrices for these two lists in the chosen basis as \(C,B^j\), respectively, with basis labels in the columns. For a column \(v=(v_i)_{i=1}^r\) over \(\mathcal K\) write \(Jv=\sum_i v_i w_i\). Then on the dense open set of definition,
\[
       L(Jv)=J\!\left(-A^{ij}\partial_i\partial_j v
                                   +\sum_i B^i\partial_i v+C v\right).
                                                                    \tag{HQ10}
\]
Repeated transverse indices are summed in the principal term. This follows by writing the chain rule for each rational coefficient and collecting the gradients against each basis function; all terms with \(Lu_j\) enter the indicated commutator. The generator thus has a finite matrix differential description over the transverse field, with scalar principal part. No assertion of pointwise linear independence of the basis on each fiber is made.

There is an additional restriction when (PAH4) holds but the drift is only known to be smooth in the regular quotient variables. Write \(w>0\) for the probability density in those coordinates relative to coordinate volume, \(h=\sqrt w\), and
\[
              D_0=-\partial_i(A^{ij}\partial_j),\qquad
              V=-D_0h/h .
\]
On the regular quotient one has \(h L h^{-1}=D_0+V\). The space \(h\mathcal V\) is stable under the ordinary coordinate derivatives as well as \(D_0+V\). Indeed the conjugated commutators with the \(u_i\) are
\[
                 -2A^{ij}\partial_j-\partial_j A^{ji},
\]
and \(A^{-1}\) has entries in \(\mathcal K\). Thus \(V(h\mathcal V)\subset h\mathcal V\), and the scalar potential is algebraic over \(\mathcal K\), of degree at most \(r\). More precisely the multipliers \(g\) mapping \(\mathcal V\) into itself form a field of dimension at most \(r\) over \(\mathcal K\). Evaluation on the unit embeds them in \(\mathcal V\), every nonzero one is nonvanishing almost everywhere by HM, and its action on a finite-dimensional vector space is then bijective. The same multipliers preserve \(h\mathcal V\), so the field is stable under the transverse derivatives by the product rule. These assertions use equality of functions off null sets, with the regular expressions interpreted on common dense open subsets. In particular a transcendental \(V\) rules out an \(e\)-coordinate mixed concentrated placement when (PAH4) holds.

## 7. A flat torus cannot carry arbitrary basic density

Here is one consequence for a nonsingular angular realization where the linear shift is especially constrained. Suppose the measured quotient is a whole flat \(e\)-torus with constant positive cometric \(S\), full reached \(L^2\) of a smooth strictly positive density \(w\) and weighted Laplacian
\[
                   L=-w^{-1}\partial_i(w S^{ij}\partial_j).
\]
Assume in the standard integral coordinates that \(\mathcal A_\mathbb C\) is Laurent and contains every character, all finite differential words have finite spectral support, and the drift coefficients are rational Laurent functions. The latter holds if an independent measured chart has rational drifts, or if (HQ8) forces \(r=1\). The conclusion is
\[
                              w=\mathrm{constant}.                \tag{HQ11}
\]
In fact it suffices in place of containing every character that a fixed nonzero Laurent polynomial times **each** character belongs to the graded algebra. Assume also that the marks and their \(L\)-words generate the full spectrum as in §1.

To prove this, the angular chart is already given and the cometric is exactly \(S\). The order argument of §§3–4 applies word for word; equivalently (HQ6) already excludes every positive drift term when all characters are present. Every lattice point is a leading label: use the individual characters or shift the leading exponent of the fixed common factor through the lattice. Thus the *entire* scalar Laplace spectrum with multiplicity is
\[
                 \{m^\top S m+b\cdot m:m\in\mathbb Z^e\},
\]
one occurrence per lattice point. Inclusion of every label follows by projecting the corresponding Laurent expression to its leading energy. For the reverse multiplicity bound use echelon bases as in §4, noting that each energy level of this positive definite quadratic list has only finitely many labels.

Set \(a=\tfrac12 S^{-1}b\). By Gaussian Poisson summation, the heat trace divided by the ordinary flat heat trace is
\[
                          1+t\,a^\top S a+o(t) .
\]
Indeed shifting the center of the quadratic sum by \(a\) preserves the zero dual Fourier coefficient and introduces only phases in the exponentially small other terms. Completing the square contributes \(e^{t a^\top S a}\).

On the other hand \(h=\sqrt w\) conjugates the operator to \(D_0+V\) as in §6. Relative to the flat trace the first correction is \(-t\operatorname{avg}V\), where the average uses uniform volume. To see this directly, the first Duhamel integral has trace \(-t\operatorname{tr}(V e^{-tD_0})\) by cyclicity and the flat diagonal is constant. The terms of order \(j\ge2\) are bounded in trace by \(\|V\|_\infty^j t^j/j!\) times the flat trace by kernel positivity and the semigroup identity. Integration by parts gives
\[
          \operatorname{avg}V
                    =\operatorname{avg}|\nabla\log h|_S^2\ge0 .
\]
Consequently \(a^\top S a=-\operatorname{avg}V\) forces \(a=0\) and \(h\) constant. This proves (HQ11) without any prior algebraic formula for \(w\) itself.

The full-lattice hypothesis matters. On a folded circle, spherical coordinate spectra already have a nonzero linear term. The heat-trace comparison above counts the signed lattice, not just a one-sided list.

## 8. Algebraic drift, disconnected fibers and a fixed lattice denominator

A single-valued rational drift is stronger than necessary. Suppose each \(Lu_i\) satisfies a polynomial equation with coefficients in \(\mathcal K\) and nonzero leading coefficient. All other hypotheses of HQ are retained, in particular the full transverse phase rank \(s=e\). The drift is not assumed to have the same value on every component of one regular fiber.

**Theorem HA.** For positive semidefinite \(S\), the conclusions of HQ hold with labels in \(N^{-1}\mathbb Z^e\) for one fixed positive integer \(N\). Leading exponents now mean the exponents of one consistent series embedding of the local algebraic field. The additive family can still use integral independent \(m_i\). The same extension holds under (HQ7) with the finite list of **rational** candidate drift exponents described below.

### 8.1. Choosing an actual component and its local field

Take square-free annihilating polynomials over the characteristic-zero field, discarding repetitions. Away from their leading coefficients, discriminants and denominators, the \(Lu_i\) are analytic functions of \(u\) on each chosen branch by the implicit function theorem. The exclusions have dense complement by finite spectral unique continuation after clearing algebra denominators. They are compatible with the open angular projection patch. On a small regular base box each \(Lu_i\) is constant on each connected component of each compact fiber: its values there are continuous and lie in a finite set. The proper regular submersion trivializes over a smaller box, for instance by lifting the straight radial paths of the box horizontally and using the inverse paths. One can keep any one component of its fiber. It has its own smooth positive pushforward density, and (HQ4) holds on this branch by testing with functions supported over the box and on that component alone. This does not require global equality of the density or drift between different components.

Use the field of analytic germs on the selected box generated over \(\mathcal K\) by those finitely many drift branches. It is a finite extension. The coordinate derivatives preserve it by separability, and the Laplace chain rule used in §1 still applies. Thus every differential word and hence every reached finite sum is in this field locally. Restriction is injective on these sums: a zero germ gives vanishing on a nonempty open subset upstairs. This does not assert that products of arbitrary reached sums have finite spectral support.

Fix the action value for (HQ2) in this patch. The angular field \(\mathcal L\) obtained by adjoining the drift germs to \(\mathbb C(z_1,\ldots,z_e)\) is finite over that rational field. Indeed the coordinate tuple consists of Laurent polynomials and all coefficients of the algebraic drift equations are rational on the projected angular patch. The form \(\zeta\) of (HQ4) has entries in \(\mathcal L\), and closedness still holds.

### 8.2. A finite algebraic field in one ordered series ring

Fix a rationally independent \(\xi\). For an integer \(N\ge1\) use series with exponents in \(N^{-1}\mathbb Z^e\) and with only finitely many terms of \(\xi\)-order above each real threshold. Each nonzero series has a largest term. The usual product and inversion of the leading monomial times a geometric series make these a field. Indeed a remainder of strictly negative order has powers tending to order \(-\infty\), and finite-above-threshold support is preserved by every operation. The field is complete for convergence with error order tending to \(-\infty\). Angular derivatives act termwise by \(i m_j\) on a monomial of exponent \(m\).

Here is a direct construction of a splitting field inside such series, after enlarging \(N\) by a bounded factor. Given a monic polynomial of degree \(l>1\), translate its unknown to kill the degree-\((l-1)\) coefficient. If the polynomial is now a power of its variable the roots are known. Otherwise, writing its remaining coefficients as \(a_j\) at degree \(l-j\), take a monomial of order
\[
                          \max_{a_j\ne0} n_\xi(a_j)/j .
\]
This requires at most a denominator factor \(l!\). Scale the variable by that monomial and normalize the polynomial to be monic. Its coefficients have nonpositive order, at least one nonleading coefficient has nonzero constant term, and the degree-\((l-1)\) coefficient is still zero. The reduction in the constant coefficients therefore has at least two distinct roots over \(\mathbb C\).

Split the reduction into two coprime monic factors and lift the factorization. Explicitly, with monic approximations \(A,B\), solve
\[
               B\,\Delta A + A\,\Delta B=P-A B
\]
with corrections of degrees below the respective factor degrees. The coefficient matrix has invertible reduction by coprimality, hence inverse entries of nonpositive order. The corrections have at most the strictly negative order of the error. The next error is \(-\Delta A\,\Delta B\), so convergence follows by doubling the order of smallness. Repeat on the two factors of strictly smaller degree. The number of degree reductions and the product of denominator factors are bounded in terms of the original polynomial degree alone.

Apply this to a primitive element of \(\mathcal L\) over \(\mathbb C(z)\). Mapping it to any one root defines a field embedding fixing the base. The same fixed denominator multiple can be used for every direction by the degree bound. The embedding commutes with angular differentiation because derivations extend uniquely over finite separable extensions. Thus the leading term of any member differentiates exactly as used in §3, even at a ramified place.

### 8.3. A direction ball with the same linear correction

For each nonzero entry of \(\zeta\) take a polynomial equation over \(\mathbb C(z)\) with nonzero constant coefficient. At least two terms have equal maximal order on substitution. Its possible leading exponents therefore belong to a finite list
\[
          \delta=\frac{m_i-m_j}{j-i}
\]
from leading exponents of its coefficients at powers \(i,j\) of the unknown. Those coefficients have fixed finite numerator and denominator supports. This gives a finite rational test list, independent of the embedding and direction. Whenever \(\delta\ne0\) is a positive leading shift, (HQ5)–(HQ6) apply unchanged: the independent integral labels from the position algebra force \(h_\delta\) rational. The absence of a nonzero rational kernel vector ensures \(S\delta\ne0\). Apply §4 to this finite list to obtain an open ball on which there are no such shifts, for **any** series embedding.

For the constant coefficient of \(\zeta\), only finitely many joint tuples are possible after avoiding finitely many tie walls in this ball. Indeed each zero-order entry must be a nonzero root of the initial scalar polynomial; all other entries have zero constant term. To ensure a single tuple works on a whole smaller ball, take a fixed generic complex linear combination of the entries separating these finitely many tuples. Use the characteristic polynomial of this element for the field extension \(\mathcal L/\mathbb C(z)\). Its roots are precisely the values in all the embeddings counted with multiplicity. All have nonpositive order, and those roots split in the same ordered series field by §8.2. The reduced characteristic polynomial therefore has as roots exactly their constant coefficients. Its coefficients, being rational functions, have fixed constant terms on a smaller open ball after one more finite exclusion of tie walls. Consequently the set of joint tuples is constant there, by the separating combination. Choose one such tuple and an embedding giving it separately at every generic direction. The same \(b=iS z_0\) works throughout. No continuity of the entire series embedding in the direction is asserted.

The final projection and echelon arguments of HQ use only a leading term, derivative control and scalar leading coefficients. Even in a series field each finite-dimensional vector space has a basis with distinct leading labels: eliminate the largest among the current basis labels from every other basis member and proceed on the smaller remaining span. This proves HA. The proof permits different analytic drift branches on different regular sheets. No global single-valued extension of an eigenfunction to an algebraic angular torus is required.

## 9. Arithmetic of the observed spectrum

Write \(\Sigma\) for the set of distinct reached generator energies in the common sampling units. In both HQ and HA,
\[
           \operatorname{span}_{\mathbb Q}\Sigma
             =\operatorname{span}_{\mathbb Q}
                  \big(\{S_{ij}:i\le j\}\cup\{b_i\}\big).        \tag{HQ12}
\]
Indeed one inclusion follows from rational labels. For the other use the \(e\) independent attained integral exponents \(m_i\), arranged as columns of an invertible matrix \(M\). The energies of their sums give
\[
       Q(m_i+m_j)-Q(m_i)-Q(m_j)=2m_i^\top S m_j .
\]
This includes \(i=j\). The matrix \(M^{-1}\) is rational, so all entries of \(S\) lie in the energy span. The linear corrections follow by evaluating on the same vectors. Thus the whole reached spectrum has rational rank at most \(e(e+3)/2\), even if the ambient Laplace spectrum does not. Rational rank here refers to additive relations of the generator eigenvalues, not the number of independently sampled heat times.

**Corollary.** If the positive reached energies are commensurable, the twist is nonsingular and the reached spectral multiplicities are unbounded for \(e\ge2\). The fixed-horizon entropy exponent of [PAH](partial-actions.md) is \(e-1\). For \(e\ge3\) multiplicities of size at least \(c R^{e-2}\) already occur below \(R^2\) for all large \(R\).

Indeed after rescaling all entries of \(S,b\) are rational by (HQ12). A singular rational matrix would have a nonzero integral kernel vector, impossible on the dense-line action chart. The entropy conclusion follows from (PAH3). On the attained semigroup choose coefficient vectors in \(\{0,\ldots,\lfloor c'R\rfloor\}^e\) for small fixed \(c'>0\). Their energies are nonnegative, at most \(R^2\) and have a common denominator after the rescaling. There are order \(R^e\) independent leading labels and only \(O(R^2)\) energies, giving the power bound.

Here is the argument for unbounded multiplicity also in rank two, including the linear correction. Work directly in the attained semigroup coordinates \(m=Mx\), so all \(x\in\mathbb N_0^e\) occur. Put \(A=M^\top SM,\ c=M^\top b\) after the rational rescaling. Complete the square about \(x_0=-\tfrac12 A^{-1}c\). Take a nonzero integral matrix \(Z\) with \(Z^\top A+AZ=0\), obtained by clearing denominators in \(A^{-1}\) times a nonzero skew matrix. Choose an interior positive integer vector \(v\) with \(Zv\ne0\) and \(v^\top A v>0\). This exists since the quadratic form is nonnegative on the positive orthant by the large multiples of the attained vectors, and is not identically zero.

Take a positive integer \(d_0\) clearing denominators in \(x_0\). For arbitrarily many distinct sufficiently small parameters \(t=d_0/l\) with \(\gcd(l,d_0)=1\), the Cayley maps
\[
                 R_t=(l I+d_0 Z)(l I-d_0 Z)^{-1}
\]
preserve \(A\), and \(R_t v\) are positive and pairwise distinct by the nonzero derivative at zero. Write \(R_t-I=d_0 B_t/b_t\) with integral \(B_t,b_t\) and \(b_t\) coprime to \(d_0\), using the adjugate and the determinant modulo \(d_0\). For the chosen finite list let \(D\) be a common multiple of the \(b_t\) coprime to \(d_0\). Solve
\[
                       d_0 x\equiv d_0 x_0\pmod D
\]
componentwise in integers. Increase \(x\) by a sufficiently large integer multiple of \(Dv\). Then all the points
\[
                  x_0+R_t(x-x_0)
                 =x+B_t(d_0 x-d_0 x_0)/b_t
\]
are distinct positive integer vectors, with exactly the same shifted quadratic energy. They supply arbitrarily high multiplicity by the leading projection argument. This congruence step is needed when the center of the quadratic does not lie in the attained lattice.

Under (PAH4), positive definite \(S\) gives also the volume bound
\[
                 \mathcal H^e(Y_1)
                       \le (2\pi)^e N^e/\sqrt{\det S}            \tag{HQ13}
\]
by (PAH14) and counting all points of \(N^{-1}\mathbb Z^e\) in the translated energy ellipsoid. Only the leading volume term is used. One can take \(N=1\) in the rational-drift theorem.

## 10. An incomplete but complete-band family with three sharp dimensions

There is an explicit class where the horizontal rank, the minimum smooth dimension and the reversible placement dimension can all be calculated from the same experiment. It also shows why the shift of the angular spectrum in (HQ1) cannot be suppressed even for an ordinary unweighted Laplace–Beltrami operator.

Fix \(e\ge1\) and \(d_1,\ldots,d_e\ge3\). There are smooth Riemannian metrics on \(\prod_j S^{d_j}\) with a complete low spectral band spanned by the unit and the \(e\) height functions \(x_j\), with
\[
 \begin{split}
        Lx_j&=c_j d_j x_j,\\
        \Gamma(x_i,x_j)&=\mathbf1_{i=j}\,c_j(1-x_j^2),\\
        \Sigma&=\left\{\sum_j c_j m_j(m_j+d_j-1):
                                     m\in\mathbb N_0^e\right\} .   \tag{HQ14}
 \end{split}
\]
Here \(c_j>0\) can be independently chosen in small intervals about \(1/d_j\), and \(\Sigma\) is the reached spectrum, counting one eigenvector per label. For the measurements of the band, including any spanning probability alphabet, the following hold.

* The horizontal action rank is \(s=e\) and \(S=\operatorname{diag}(c_j)\) in the height angle coordinates. The entropy exponent of the continuous observation quotient is \(e-1\).
* The least dimension of a closed smooth Riemannian heat realization is \(\sum_j d_j\), even if a competitor need not use a complete band. The minimum is already attained with the complete-band requirement. There are continuously many nonisometric realizations at that minimum.
* In the mixed comparison at fixed positive spacing, the directed minimum with concentration and the full directed minimum are \(e\). The reversible minimum is \(e+1\). These assertions use the same comparison and finite-gap hypotheses as [the spectral placement argument](quantized.md).

### 10.1. Isolating a height as the entire first eigenline

First work on \(S^d\), \(d\ge3\), with round polar coordinates \(r\in(0,\pi)\), \(\theta\in S^{d-1}\), so \(x=\cos r\). Take a smooth self-adjoint trace-free endomorphism \(A(\theta)\) of the angular tangent bundle, invertible on a nonempty open set. For example in a local orthonormal frame take diagonal entries \(1,\ldots,1,-(d-2)\), multiply by a nonzero smooth interior bump and extend by zero. Fix a nonnegative nonzero smooth \(\chi\) supported in a compact subinterval of \((0,\pi)\) and set
\[
            b_N(r)=\chi(r)(\cos Nr-\beta_N),
       \qquad \int_0^\pi b_N(r)\sin^{d-1}r\,dr=0 .
\]
Thus \(\beta_N\to0\). Keep the radial block \(dr^2\) with no mixed terms and use the angular metric
\[
       \sin^2 r\,g_{S^{d-1}}\big(e^{-\epsilon b_N(r) A_\theta}
                                                \,\cdot,\cdot\big).
\]
It is round near both poles. Its volume is unchanged because the exponential has determinant one. In particular the radial generator is unchanged, and the radial subspace and its angular-mean-zero complement reduce the Laplacian. On the radial part \(x\) has energy \(d\); all other nonconstant radial energies exceed \(d\).

On the angular-mean-zero complement let \(E\) be the old round energy-\(d\) space, consisting of \(\sin r\,Y(\theta)\) for linear coordinate functions \(Y\) on \(S^{d-1}\). Write \(F\) for its orthogonal complement within that mean-zero space. On \(F\), \(R=(L_0-d)|_F\) is strictly positive with compact inverse by the ordinary spherical spectrum. We show that for a fixed large \(N\) every small nonzero \(\epsilon\) moves the whole angular-mean-zero spectrum above \(d\).

In the Dirichlet form the only change is the angular inverse block \(e^{\epsilon b_N A}\). Write \(T_N,U_N\) for the first and second coefficients of \(L_\epsilon-L_0\), using \(b_N A\) and \(b_N^2 A^2/2\) respectively in that block. The \(E,E\) compression of \(T_N\) vanishes by the integral defining \(\beta_N\); the two \(\sin r\) factors cancel the inverse radial scale. The \(E,E\) compression of \(U_N\) is uniformly positive for large \(N\). Its radial integral tends to \(\frac14\int\chi^2\sin^{d-1}r\,dr>0\), and the angular form is the integral of \(|A\nabla Y|^2\), positive for every nonzero linear harmonic by the open set of invertibility. Compactness of the unit sphere of \(E\) gives a common positive bound.

Moreover \(T_N v\to0\) weakly in \(L^2\) for each \(v\in E\). There is no radial derivative of \(b_N\) in this operator: it consists of angular divergence on the fixed interior support multiplied by the oscillating radial factor. The assertion follows by the Riemann–Lebesgue lemma. Hence
\[
                   \|R^{-1/2}\Pi_F T_N|_E\|\longrightarrow0
\]
by compactness and finite dimensionality. For \(v\in E,w\in F\) the diagonal \(F,F\) form of \(L_\epsilon-d\) is at least \(\langle w,Rw\rangle/2\) for small \(|\epsilon|\), since the round energy there is controlled by \(R\) and the coefficient perturbation is \(O(|\epsilon|)\). The mixed term is bounded in absolute value by
\[
   2\big(|\epsilon|\|R^{-1/2}\Pi_F T_N|_E\|+C\epsilon^2\big)
                       \|v\|\,\langle w,Rw\rangle^{1/2}.
\]
For the second-order remainder use the analytic matrix exponential and the same form estimate. The \(E,E\) form is at least \(c\epsilon^2\|v\|^2\). Choose \(N\) large before taking \(\epsilon\) small. Completing the square gives a strictly positive lower bound on the whole angular-mean-zero unit sphere for each such fixed \(\epsilon\ne0\). This proves the spectral isolation.

### 10.2. Product, labels and sharpness

Choose the deformations separately and rescale the factors so the product operator is \(\sum_j c_j L_j\). The strict individual gaps allow an interval of choices about \(1/d_j\) and a common cutoff above all heights but below every additional eigenline, including products of two nonconstant modes. They can be made rationally independent. Small open intervals of the deformation parameters still work by uniform metric comparison. The stationary law of the heights is unchanged by the deformations, including all positive mixed gaps, since both the volumes and radial operators are unchanged. A spanning alphabet can be taken using small affine multiples of the heights.

The reached space is exactly the product radial space. Indeed polynomials in the heights are dense there by compactness. The one-variable generator on polynomials is
\[
              c_j\big(-(1-x_j^2)\partial_j^2+
                                               d_j x_j\partial_j\big).
\]
Its orthogonal degree differences are eigenlines, giving (HQ14) and a nearest-neighbor multiplication graph in the \(e\) degree indices. The compact radial quotient has the continuous strictly positive heat kernel by pullback and restriction as in [PH-1](horizontal.md). The orthogonal-grid upper bounds of [directed placement](realization.md) and [reversible spectral placement](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) give \(e\) and \(e+1\) respectively. The independent coordinate monomials give the matching lower bounds by [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) and [the reversible gradient bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_cost.md). Each meridian motion has height \(\cos(r_j+v_jt)\) with the natural reflection at the poles. The canonical angular momenta give velocities \(c_j I_j\); on the open regular part all \(e\) velocities can vary before fixing the speed. The frequency torus therefore has generic dimension \(e\) and the unit-speed frequency rank is \(e-1\).

For the smooth lower bound on any competitor, the pure positive-gap Gram intertwining and gradient commutator calculation transfer both identities in the first two lines of (HQ14) to its observed coordinates, as well as their joint distribution. Their compact joint image is the whole cube, so they attain \(x_j=1\) simultaneously. At that point every gradient vanishes. The Hessian endomorphisms \(H_j\) satisfy
\[
        H_j^2=-c_j H_j,\qquad -\operatorname{tr} H_j=c_j d_j,
                     \qquad H_iH_j+H_jH_i=0\quad(i\ne j).
\]
These are the second derivatives of the gradient identities together with the drift identities. Thus \(-H_j/c_j\) are orthogonal projections of ranks \(d_j\), with mutually orthogonal ranges by the anticommutator relations. Their ranks add. This forces ambient dimension at least \(\sum_j d_j\). The constructed manifolds attain it.

In fact four smooth-source readings already certify this smooth dimension and the entire law at one time, with positive integer gaps at most \(e(e+3)+1\). The depth-two positive energies are among the \(e\) linear, \(e\) same-coordinate quadratic and \(\binom e2\) distinct-coordinate quadratic levels. Apply [F1](finiteband.md) with the mixed alphabet to transfer the drift and gradient identities. The generator on every coordinate polynomial is then the displayed sum of one-variable generators on both systems by the chain rule. Integration of a monomial against stationarity expresses its moment through lower degrees, since the diagonal coefficient is positive except for constants. Thus the joint cube law and every heat word transfer. The Hessian argument now applies unchanged. This order statement compares smooth continuum heat sources and is separate from the all-word placement statements.

Finally these minimal metrics are genuinely different. On a single factor the shape operator of \(r=\mathrm{constant}\) is \(\cot r\,I-\epsilon b_N' A/2\). The normal Ricci formula gives
\[
          \operatorname{Ric}(\partial_r,\partial_r)
                  =d-1-\tfrac14\epsilon^2 (b_N')^2
                                             \operatorname{tr}(A^2).
\]
Its infimum along normalized gradients of the unique first eigenline varies strictly with \(|\epsilon|\). In the product use the simple distinct height energies and multiply the corresponding Ricci value by the fixed scale \(c_j\). An isometry must preserve each such eigenline and hence this infimum. Varying a single positive parameter in its admissible interval gives the claimed continuum of nonisometric metrics with the very same complete-band observation law.
