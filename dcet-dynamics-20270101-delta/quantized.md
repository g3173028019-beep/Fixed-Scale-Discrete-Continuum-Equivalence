# Exact spectral labels from a full-dimensional phase torus

There is an exact, rather than asymptotic, spectral consequence of the quadratic action law. At maximal phase dimension \(s=d\), the reached spectrum is a subset of a single shifted quadratic list on \(\mathbb Z^d\), with a distinct lattice point for each independent eigenvector in an adapted basis. The argument uses leading powers on a complexified phase torus. It does not quantize a putative set of commuting classical operators.

## 1. Assumptions and statement

Use the analytic full-gradient-rank setting of [SE §2](singular-entropy.md) and [PA–PB](phase-growth.md), on the finite analytic cover when appropriate. Specifically:

* The real measured marks generate a unital gradient algebra \(\mathcal A\) with full differential rank somewhere. Every differential word in the marks and \(L=-\Delta\), applied to \(1\), is a finite reached spectral sum. The algebraic reached spectral sums \(\mathcal W\) are generated linearly by such words, and are analytic. These hypotheses follow as in [SR §§3–5](sumrank.md) under the concentrated mixed-time comparison.
* The regular phases described in [SH §3](phase-shear.md) have a component of dimension \(s=d=\dim X\). On the corresponding regular action chart the marks have finite trigonometric expressions in the angles with fixed characters. Their gradient expressions do also. In local angular units with period \(2\pi\), [PB](phase-growth.md) gives the kinetic Hamiltonian \(H=\tfrac12 I^{\mathsf T} S I\) with \(S\) constant real symmetric. The chart may use a finite cover of the phase torus. These assertions concern an open set of regular states, not just a formal time series on one orbit.

For a vector \(\xi\) of rationally independent real entries use \(N_\xi(F)\in\mathbb Z^d\) for the exponent of the leading Laurent monomial of a nonzero rational function \(F(z)\) with \(z_j=e^{i\theta_j}\). For polynomials maximize \(\xi\cdot m\) on monomials; for quotients subtract the two leading exponents. Write \(n_\xi(F)=\xi\cdot N_\xi(F)\). These definitions are multiplicative in the additive convention.

**Theorem QL.** There is a regular action value \(I_0\) at which restriction of every member of \(\mathcal W\) to the projected phase torus is rational in \(z\), with injective restriction. There is a nonempty open ball \(\mathcal B\) of directions and a fixed \(h\in\mathbb Z^d\) such that for every rationally independent \(\xi\in\mathcal B\) and every nonzero reached eigenfunction \(\psi\) of energy \(\lambda\),
\[
           \lambda=Q(m):=m^{\mathsf T}S m-\tfrac12 h^{\mathsf T}S m,
                  \qquad m=N_\xi(\psi).                           \tag{QL1}
\]
At each such direction the multiplicity at \(\lambda\) is at most the number of integral points of \(Q(m)=\lambda\). Every spectral projection on a finite reached sum weakly decreases the leading order \(n_\xi\), with zero assigned order \(-\infty\). No nondegeneracy or sign hypothesis on \(S\) is used.

## 2. A projection patch and leading powers

Since \(s=d\), the local action tori are Lagrangian. Indeed the commuting Hamiltonian generators span a \(d\)-plane on which the symplectic pairing vanishes. Use a canonical local action-angle chart. It suffices to work on one angular patch with the angular coordinates inherited from the torus: an extra closed two-form in the actions in symplectic coordinates can be removed locally by a shift of the angles depending only on \(I\). Such a shift changes the Laurent coefficients but not their support.

The projection of a regular torus to \(X\) has full rank on some open set. Otherwise take an open patch of constant maximal projection rank \(k<d\). Over a fixed base point of the local projected \(k\)-submanifold, the vertical tangent of the torus is exactly the annihilator of the tangent of that submanifold: inclusion follows by the Lagrangian property and dimensions agree. Thus the local fiber in the cotangent space is an open set in an affine subspace of dimension \(d-k\), since its tangent is constant. It lies on a fixed positive kinetic-energy ellipsoid, impossible by strict convexity. Shrink to an open product of angle and action variables on which projection has full angular rank. Choose it meeting the regular gradient-coordinate locus.

The fixed Laurent description of the marks holds for varying \(I\) on this patch by the phase characters. It extends to every fixed gradient expression by products and the canonical identity
\[
      \Gamma(f,g)=\{F,X_H G\},\qquad
      X_H G=(SI)\cdot\partial_\theta G ,                           \tag{QL2}
\]
where \(F,G\) are the angular pullbacks and
\(\{F,G\}=F_\theta\cdot G_I-F_I\cdot G_\theta\). In particular no \(I\)-derivative of a Laurent polynomial with locally fixed finite support introduces a new exponent. All arguments below can be made using the coefficient germs at one generic action value, avoiding zeros of the nonzero coefficients in the finitely many expressions under consideration.

## 3. The leading exponents have full rank

Choose \(d\) fixed gradient functions \(u_j\) with independent differentials on the projection patch. Work with the field \(F=\mathbb C(u_1,\ldots,u_d)\), viewed by pullback as a subfield of \(K(z)\), where \(K\) is the finitely generated field over \(\mathbb C\) of the finitely many coefficient germs of the \(u_j\) as functions of \(I\). Use a direction \(\xi\) with rationally independent entries and the valuation \(-n_\xi\). Coefficients in \(K\) have value zero. We must obtain independent leading exponents for functions of position with **constant** scalar coefficients. Row elimination with coefficients depending on the actions would not suffice.

Let \(r\) be the rank of the exponent group of \(F^*\), \(P\subset\mathbb R^d\) its real span, and \(k\) the transcendence degree of the residue field of \(F\) over \(\mathbb C\). The residue of an element of value zero is its leading coefficient in \(K\), since its leading exponent is zero. Then
\[
                              r+k=d .                            \tag{QL2a}
\]
Here is a direct proof. For any extension of valued fields, elements with values rationally independent modulo the smaller value group, together with elements of value zero having algebraically independent residues over the smaller residue field, are algebraically independent over the smaller field. Indeed, in a polynomial relation group the terms by powers of the first set. In each nonzero coefficient polynomial in the second set the lowest valuation among its scalar coefficients is attained without cancellation, by dividing by a coefficient of that valuation and reducing. Distinct groups then have different valuations. Applying this argument to \(\mathbb C\subset F\) gives \(r+k\le d\). Applying it to \(F\subset K(z)\) gives
\[
             (d-r)+(\operatorname{trdeg}_{\mathbb C}K-k)
                 \le\operatorname{trdeg}_{F} K(z)
                 =\operatorname{trdeg}_{\mathbb C}K .
\]
This proves (QL2a).

Every element \(g(I)\) of the residue field is a ratio of leading Laurent coefficients of two positional polynomials \(A,B\) in the \(u_j\) with the **same** exponent \(m\). It satisfies
\[
                  I\cdot\partial_I g=0,\qquad
                  v\cdot\partial_I g=0\quad(v\in P).               \tag{QL2b}
\]
For the first identity rescale the covector positively. The action labels scale by the same factor, and the geodesic signal as a function of rescaled time is unchanged. At a generic nonresonant point its time coefficient of character \(m\) is the angular coefficient multiplied by \(e^{im\cdot\theta}\); the phase factors cancel in the ratio. This proves the first identity independently of the angular origin. For the second, pair \(A\) and \(B\) separately with a positional polynomial of leading exponent \(v\) in the canonical Poisson bracket. Both brackets vanish. In the terms of exponent \(m+v\), division by the two nonzero leading coefficients and subtraction give \(v\cdot\partial_I g=0\). Polynomial exponents span \(P\) because fraction exponents are their differences.

The final step requires algebraic, not merely analytic, control of these residues. Every gradient expression is algebraic over the \(u_j\): on one fixed regular projected torus it is Laurent, and the \(u_j\) are independent there. The algebraic identity on an open spatial patch extends by analyticity. In these position coordinates the cometric entries are themselves gradient expressions, and differentiation preserves the resulting algebraic function field by implicit differentiation in characteristic zero. Hence the geodesic jets \(X_H^j A,X_H^j B\) are algebraic over \(\mathbb C(u,p_u)\), where \(p_u\) are coordinate momenta.

For a finite positional Laurent signal its active time frequencies and their corresponding complex time coefficients are algebraic over this same field on a generic phase patch. Indeed the leading Hankel system for a signal with \(q\) distinct frequencies has nonzero determinant by the Vandermonde formula at nonzero amplitudes. Its first \(2q\) jets give an annihilating polynomial, and solving the Vandermonde system gives the coefficients. Distinct torus characters have distinct generic time frequencies by the dense-line hypothesis. Thus a residue \(g\) is algebraic over \(\mathbb C(u,p_u)\) by taking the ratio of those two time coefficients. For any finite list all arguments take place on a common open patch after removing the finite exceptional zero sets.

If \(r<d\), (QL2b) bounds the differential rank of any such list by \(d-r-1\) at generic \(I\notin P\). Algebraic independence would imply independent differentials there: extend an independent list to a transcendence basis in the finite algebraic extension containing it, then differentiate the algebraic equations of the \(2d\) independent coordinate functions \(u,p_u\) over that basis. Separability shows the basis differentials span, hence are independent. This contradicts \(k=d-r\). Therefore **\(r=d\)**. We may select \(d\) positional polynomials in the \(u_j\), with fixed complex coefficients, whose leading exponents are independent as coefficient germs. Complex coefficients are harmless in the bilinear extension of (QL2).

## 4. Leading symbol of the Laplacian

Fix such functions \(f_j\), and an action value \(I_0\) where their leading coefficients are nonzero and projection is regular on an angular patch. Write \(F_j\) for their angular pullbacks, \(m_j\) for the leading exponents and \(c_j\) for the leading coefficients. On an open ball of directions about the one used above all these choices of leading term persist. Angular differentiation is \(i z_i\partial_{z_i}\). If \(F,G\) are two of these positional functions, with leading terms \(c z^m,e z^n\), the coefficient of \(z^{m+n}\) in (QL2) is
\[
                -(m^{\mathsf T}S n)\, c e .                      \tag{QL3}
\]
Indeed \(X_H G\) has coefficient \(i(n\cdot SI)e\) at \(n\). In the bracket, the terms from differentiating either amplitude are \(i(n\cdot SI)\) times the leading coefficient of \(\{F,G\}\), hence vanish since both are positional. Differentiating the frequency gives precisely (QL3). No higher term is possible.

Let \(D\) have rows \(\partial_\theta F_j\) at \(I_0\) and let \(a=(a^{ij})\) be the contravariant metric in the projected angular coordinates. Then
\[
                 a=D^{-1}\big(\Gamma(f_i,f_j)\big)D^{-\mathsf T}.
\]
The formula holds on an open patch since the leading coefficient of \(\det D\) is nonzero. Divide row \(j\) of \(D\) by \(c_j z^{m_j}\), and apply the analogous division on both legs of the Gram matrix. The constant matrices now read \(i M\) and \(-M S M^{\mathsf T}\), with rows \(m_j^{\mathsf T}\) of \(M\). All remainders have strictly negative order. Inverting the constant-invertible normalized derivative matrix by the adjugate formula proves
\[
                     a^{ij}=S_{ij}+\text{terms of negative order}.
                                                                    \tag{QL4}
\]
The entries are rational functions. Their determinant is nonzero as a rational function, by the full-rank projection, even if \(S\) is singular. Shrink to an open ball \(\mathcal B\) on which the leading exponent \(h\) of \(\det a\) is fixed. This uses only finite Laurent denominators and numerators. If \(S\) is nonsingular then \(h=0\).

Every finite reached spectral sum pulls back to a rational function on this angular patch by applying the rational Laplace formula and the Laurent mark multipliers to \(1\). The map is injective since the patch projects to an open set, and all such sums are analytic. With summation over repeated indices, the positive Laplacian is
\[
          L=-a^{ij}\partial_i\partial_j+
                 \left(-\partial_i a^{ij}
                   +\tfrac12 a^{ij}\partial_i\log\det a\right)\partial_j .
\]
Logarithmic differentiation of a nonzero rational function of leading exponent \(m\) gives \(i m_j\) plus a remainder of strictly negative order. Hence \(L\) never raises order, and at exponent \(m\) it multiplies the leading coefficient by the number in (QL1). This gives the eigenvalue formula including its drift sign. It also proves the projection claim by polynomial interpolation in \(L\) on each finite spectral sum.

Within each eigenspace choose an echelon basis by leading order. There are only finitely many possibilities at that energy, using a common denominator for any initial basis. The leading coefficient is one complex scalar, so the exponents are distinct. Across different energies they are distinct by (QL1). This proves QL. \(\square\)

### 4.1. Entire additive families occur exactly

Let \(m_1,\ldots,m_d\) be as in §4. For every vector \(k\in\mathbb N_0^d\) the monomial \(\prod f_i^{k_i}\) is a finite reached spectral sum with leading exponent \(m=\sum k_i m_i\). Its projection to \(Q(m)\) retains that leading term: decompose into eigenfunctions and use the distinct echelon exponents. Thus the spectrum contains the entire quadratic list on this full-rank additive semigroup, **counting equal energies with their indicated multiplicities**. At any finite collection of different exponents the chosen projected vectors are independent. In particular the reached counting function through energy \(R^2\) is \(\gtrsim R^d\), since \(|Q(m)|=O(1+|k|^2)\); ambient elliptic Weyl counting supplies the matching upper bound. Positivity forces \(S\) to be nonnegative on the closed cone generated by these \(m_i\), by taking large positive multiples. This is not a claim about every vector in the action space.

## 5. A spectral graph without a prescribed correspondence

Here is an arithmetic condition on the **classical** action matrix under which the new spectral list suffices to recover both placement dimensions. Suppose a finite affine group \(\mathcal G\) preserving \(\mathbb Z^d\) and \(Q\) has the property
\[
           Q(m)=Q(n)\quad\Longrightarrow\quad
                         n\in\mathcal G m\qquad(m,n\in\mathbb Z^d).
                                                                    \tag{QL5}
\]
It is enough to assume this for pairs of labels at reached energies. For instance if the upper triangular entries of \(S\) are rationally independent, completing the square about \(h/4\) gives
\[
       (m-h/4)(m-h/4)^{\mathsf T}
               =(n-h/4)(n-h/4)^{\mathsf T}
\]
at equality. The two labels coincide or \(n=h/2-m\). Retain the second symmetry only when it preserves the lattice.

**Theorem QS.** Under (QL5), multiplication by each fixed observed mark has bounded displacement between the corresponding finite label orbits. There exists a bounded-fiber grid in \(d\) coordinates for an orthonormal real eigenbasis of the reached system, with bounded displacement for the mark entries. For full-rank complete-band comparisons the sharp mixed-time dimensions are therefore \(d\) directed under concentration and \(d+1\) reversible. The upper bounds also work at one time.

**Proof.** For each \(\xi\) as in QL and each eigenvalue choose an orthonormal basis adapted to its leading-order filtration, by orthogonalizing in increasing order. A leading coefficient cannot disappear on subtracting lower orders. For a nonzero entry of a real mark \(f\) between vectors of labels \(m,n\), (QL1) and orthogonality of the filtration give
\[
                    |\xi\cdot(m-n)|\le n_\xi(f).
\]
Indeed applying \(M_f\) raises order by \(n_\xi(f)\), and projection to the output energy cannot increase it. The transposed entry gives the opposite inequality. All entries here act on reached finite spectral sums. The right side is bounded above uniformly on a smaller ball \(\mathcal B\), since \(f\) is Laurent.

Fix a nonzero whole block between two energies. For every such direction at least one basis entry is nonzero. Although its labels may change, at most \(|\mathcal G|^2\) label pairs are available by (QL5). A strip \(|\xi\cdot(m-n)|\le C\) in a fixed ball has volume \(O(1/|m-n|)\) for distinct labels. These strips cover a full-measure subset of the ball. Therefore some pair has bounded Euclidean difference, uniformly over all blocks. By the group property one can start at **any** representative in the first orbit and choose a representative in the second at bounded distance, increasing the constant by a fixed factor. This proof does not assume a single basis adapted to every angular order.

For clarity, a finite affine lattice group has a Lipschitz orbit-invariant map into \(\mathbb R_+^d\) with uniformly bounded occupancy of the integer floor cells. Translate the common fixed point obtained by averaging to the origin. Take a full-dimensional invariant polytope around zero, for example the convex hull of all images of the signed coordinate vectors. Subdivide its boundary by barycentric subdivision and cone from zero. Send the barycenter of every face of dimension \(j\) to the \((j+1)\)-st unit vector, extending linearly on each cone. The map agrees on common faces and is invariant. It is Lipschitz by the finite subdivision, and invertible linear on each full cone, so the inverse image of a unit cube is a union of a bounded number of sets of bounded diameter. Apply this map and take floors. The eigenspace multiplicity is at most \(|\mathcal G|\), so any real orthonormal eigenbasis gives the claimed grid. For the two-point reflection case just folding coordinates after translation suffices.

Apply [spectral locality](realization.md) on the reached system, identified with the finite invariant quotient as in [SE §2](singular-entropy.md); its heat kernel is continuous strictly positive by finite averaging. The orthogonal criterion [S](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) gives the reversible upper on the same spectrum, since the multiplication graph has uniform ball size \(O((1+m)^d)\) by the grid. Its proof uses only the compact heat bounds and the ordinary finite-dimensional quadratures on this space. The two lower bounds are [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) and [C](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_cost.md). \(\square\)

## 6. A single measured heat time

**Theorem QT.** Under the continuum hypotheses of §1 and (QL5), both minima in QS are already sharp at a single positive heat time if \(S\) is nonsingular, or if \(v^{\mathsf T}S v\ne0\) for each nonzero rational \(v\). The second case includes rational independence of the entries on and above the diagonal. The one-time directed lower assumes (AC2) and the reversible lower assumes no tail condition. The continuum hypotheses are retained here; we are not deriving them from a single experimental clock.

**Proof.** We give the replacement of the joint-type ingredients in [chain-cut](chain-cut.md). Assign to each reached numerical energy the finite orbit in (QL5), using any one of its leading labels. Each path of nonzero blocks of measured multiplications lifts to a path with bounded integral increments, beginning at any representative of its first orbit, by the final strip argument of QS. The heat powers do not change the label. This is a bookkeeping device for expanding measured lists by their numerical projections. It requires no operator splitting inside an eigenspace. A bounded label window contains finitely many energies and finite total multiplicity.

Use one fixed \(\xi\in\mathcal B\) with rationally independent entries. The leading map of §3 gives \(d\) fixed gradient polynomials with independent labels \(m_j\), and a product adds these labels exactly. A projection to the energy \(Q(m)\) of any leading label \(m\) retains that leading term, by §4. Thus the projected leading paths used there exist. At each fixed number of multiplications, an input supported at one numerical energy passes through a bounded number of other energies: bounded shifts from one label suffice. This works for a fixed differential expression as well, by the gradient commutator and bounded displacement for each original mark. Interpolating numerical projections, identities and polynomials in \(L\) on those finite spectra costs a bounded number of positive powers of the chosen heat, independently of the starting energy. Consequently every monomial in the \(d\) polynomials of degree at most \(l\), with a projection to its current leading energy after each factor, is implementable on \(1\) with \(O(1+l)\) steps. Its leading exponent is the indicated sum. This directly supplies \(\gtrsim l^d\) independent columns without the calibration of CC §8.

For the constant selector the windows are indexed by orbit representatives of size \(\le m\). A path with fixed boundedly many true marks from this window uses representatives of size \(O(1+m)\); conversely boundedly many such marks applied to the constant only involve a fixed label window. These are the support conditions of CC §§3–4 and 6. Use the \(m_j\) as the independent leading labels. The rational radical of \(S\) is zero because a nonzero integral null vector would give a permanent relation on the frequencies \(S I\), contrary to the dense time line in the actual angular torus. For nonsingular \(S\) every full-rank shift list gives ordinary injective linear interpolation as in [MT §3](matrix-time.md). In the second case of QT, the minimal defect-maximizing subspace in CC §2 is zero because it is totally isotropic. Thus the interpolation there has bounded surviving fibers without using the coercivity estimate (CC2). All relevant equations use \(B=S,\ \ell(m)=-h^{\mathsf T}S m/2\). They use only the energy values of the chosen representatives. No assertion that the path actually follows a prescribed joint eigenvector is needed, since the leading vector survives the numerical projection.

The replicated prefix construction of CC §6 now gives constant selectors of length \(o(m)\). The two rank arguments of CC §§5 and 7 applied to the independent columns just obtained give \(n\ge d\) in the concentrated directed case and \(n\ge d+1\) in the reversible case. \(\square\)

## 7. The central operation and a flatness consequence

The arithmetic condition has a separate geometric implication. Use the [central invariant description (RA7)](review-PA.md). In integral angular coordinates let \(\Gamma\) be its finite rational linear action on the action variables. The coordinates differ from the ambient torus convention by a rational linear identification using the period lattice and the finite covering. In particular \(A^{\mathsf T} S A=S\) for every \(A\in\Gamma\).

**Theorem QF.** If the entries of \(S\) on and above the diagonal are rationally independent, the metric is flat.

**Proof.** For every \(A\in\Gamma\), comparison of rational coefficients in \(A^{\mathsf T} S A=S\) gives \(A^{\mathsf T} T A=T\) for every real symmetric matrix \(T\). Hence \(A=\pm I\), by testing all rank-one forms. Consequently every product \(I_j I_k\) is a global central quadratic integral by RA7.

At a point of full angular projection the map \(p\mapsto I(x,p)\) has rank \(d\), since its momentum derivative is the transpose of the matrix of projected action generators. Work on an open neighborhood where this persists. Each \(I_j^2\) is a quadratic polynomial in the momenta by [RA](review-PA.md). If a nonzero \(I_j^2\) were not proportional to a square of a linear form, its squarefree part over the reals would have degree two. The polynomial identity
\[
                            I_j^2 I_k^2=(I_j I_k)^2
\]
would force the same squarefree part in every \(I_k^2\), making all of them proportional at that base point. This contradicts the momentum rank for \(d\ge2\). Thus on a smaller regular open set every \(I_j\) is a linear form in momenta, with analytic coefficients obtained by choosing the sign at a nonvanishing momentum and taking the local square root of the rank-one form.

These linear Hamiltonians give \(d\) independent commuting local Killing fields: the brackets with each other and with \(H\) vanish on an open momentum patch and hence as fiber polynomials. Local coordinates straightening the commuting frame have constant metric coefficients by the Killing equations. The curvature vanishes on an open patch and thus everywhere by analyticity. For \(d=1\) flatness is automatic. \(\square\)

In particular, under the largest rational independence condition QS and QT coincide with the flat geometry results. The quadratic list theorem QL itself has no such independence requirement.
