# RE. Linear-exponential formulas cannot realize even a single phase

## 1. The obstruction

Take the actual Fourier row equation (RG1) of [RG](route_grid.md) with \(B=H,\ D=T_\nu H\). We permit arbitrary rows on a grid of any fixed dimension \(h\), with at most \(N\) channels per site and displacement bound \(J\). Empty channels are padded by zero and equations tested there as well. A linear-exponential polynomial in physical position \(x\in\mathbb Z^h\) means
\[
                   \sum_{l=1}^M p_l(x)\exp(\alpha_l\cdot x)
\]
where amplitudes \(p_l\) are complex polynomials and frequencies \(\alpha_l\in\mathbb R^h\) are arbitrary. Their values and coefficients may depend on the entire chosen test region. Growth, smallness and conditioning of the numerical data are unrestricted. The degree below is the maximum total degree of the \(p_l\).

More explicitly, a test cube is a translate of \(\{0,\ldots,R-1\}^h\). It is occupied at \(x\) if at least one value \(f_i(x)\in\mathbb C^{\mathbb Z^d}\) is nonzero. Let \(P_{ij\delta},Q_{ij\delta},P'_{ij\delta},Q'_{ij\delta}\) be proposed linear-exponential polynomials for \(1\le i,j\le N,\ \delta\in[-J,J]^h\cap\mathbb Z^h\), with separate formulas for the different tensor indices. Each of these finitely many formulas is fixed throughout that cube, with no requirement of agreement between distinct test cubes. Require at each tested position simultaneously
\[
 Hf_i(x)=\sum_{j,\delta}\frac{P_{ij\delta}(x)}{Q_{ij\delta}(x)} f_j(x+\delta),\qquad
 T_\nu Hf_i(x)=\sum_{j,\delta}\frac{P'_{ij\delta}(x)}{Q'_{ij\delta}(x)} f_j(x+\delta)
                       \quad(1\le i\le N).
\]
Use a zero numerator and denominator one for an identically missing displacement. Values on the outer \(J\)-layer of the box need no test. The equations are vector identities, including at zero channels. One site where any of them fails, or any indicated denominator is zero, contributes one exception. No expression for \(f_i\) itself is assumed. Thus a subset of a lattice requires suitable extensions of the two equations to its empty sites, for instance by using padded coefficient arrays zero on rows corresponding to missing channels. The statement does not cover arbitrary position-dependent choices between finitely many formulas, unless those choices can also be expressed in the specified class or absorbed by a fixed periodic refinement.

**Theorem RE.** Fix \(M,N,h,J,Q,\nu\). In each case each of the four kinds of exponential polynomials has at most \(M\) summands.

1. On side-\(R\) grid cubes occupied at a fixed positive proportion, a coefficient array of quotients of such linear-exponential polynomials, with at most \(M\) terms per numerator and denominator, requires degree \(\gtrsim R\), or at least \(cR^h\) exceptional positions. Each position where an equation fails or a denominator vanishes counts as exceptional. The positive constants may depend on the occupancy proportion. This extends RG even if the frequencies are chosen in exact resonance with \(2Q(\nu)\).
2. Without an occupancy condition and for every fixed finite degree bound, no arbitrarily large such cubes can be centered at a nonzero row and have no exceptions. Thus on a sparse array each occupied site has a defect within a uniform radius, as in [RSQ](route_sparse.md).

Both conclusions hold for the phase and unit rows themselves. For example if a model is on a full lattice, rational formulas of bounded complexity in the spatial coordinates, geometric weights \(r_i^{x_i}\) and a finite periodic index cannot describe its transition and phase-weighted transition arrays on unbounded boxes. One can enlarge the finite channels for the periodic index. Even on a sparse placement one still has the second restriction when the padded equations are modeled. Unlike [RA](route_affine.md) there is no formal packet hypothesis or recentered monomial-order choice.

This theorem detects a difference between affine and quadratic exponential weights. For example, omitting the stochastic and compact-error conditions, take \(h=d\) and the row \(f(x)\) equal to the Fourier basis vector at \(p=x\). Then \(Bf(x)=e^{-Q(x)}f(x)\) and \(Df(x)=e^{-Q(x)}f(x+\nu)\). Thus quadratic exponentials do suffice for just the two directed identities. This last array has no claim to be a reversible comparison.

## 2. Positive words and their group identities

Use the operators on unrestricted sequences, and write
\[
 \lambda=e^{-2Q(\nu)},\qquad
 C=D B D^{-1}B^{-1}.
\]
Direct substitution gives \(C(p)=\exp(2\langle p,\nu\rangle_Q-Q(\nu))\) as a diagonal operator. Thus
\[
    BC=CB,\qquad D C D^{-1}=\lambda C,\qquad
            [D^j,B^j]_{\rm grp}=\lambda^{a_j} C^{j^2},           \tag{RE1}
\]
with \([X,Y]_{\rm grp}=XYX^{-1}Y^{-1}\) and \(a_j\in\mathbb Z\). The exponent of the scalar in the last formula is immaterial. It follows by moving a single \(B\) past \(j\) copies of \(D\), then repeating \(j\) times.

We will use these identities after localization of a module invariant under \(B,D\), where their inverses are available only after localization. The following detail justifies the passage. Modulo nonzero scalar multiples, a positive word of length \(l\) in these two letters translates by \(t\nu\) for \(0\le t\le l\), has quadratic coefficient \(l\) and linear coefficient a scalar multiple of \(\langle p,\nu\rangle_Q\) with integer index \(O(l^2)\). This follows by summing the quadratic terms from successive translated heats. Thus the number of projectively distinct positive elements through length \(l\) is polynomially bounded. Left cancellation holds because the operators are invertible on unrestricted sequences. For any two positive elements \(u,v\) of lengths \(\le l_0\), the two right ideals \(uS,vS\) of the projective positive monoid \(S\) intersect. Otherwise the counts would satisfy \(|S_{\le l+l_0}|\ge 2|S_{\le l}|\) for all \(l\), an impossibility. Including all nonzero scalars gives exact common right multiples.

Consequently each expression with inverses can be reduced to \(p q^{-1}\) with \(p,q\) positive words times scalars using only equalities of positive words and cancellation of inverses. Indeed replace \(b^{-1}c\) by \(a d^{-1}\) when \(ba=cd\). An identity with inverses holding on the original sequence space thus reduces to one equality \(p=q\) there. This equality survives on any invariant submodule and after localization. Hence the original identity holds whenever the localized positive operators are invertible. The argument applies to ultraproducts as well, with the same identities.

## 3. A finite-dimensional valuation lemma

Let \(L\) be a division ring with a real-valued non-Archimedean valuation \(\omega\), using \(\omega(0)=+\infty\) and \(\omega(ab)=\omega(a)+\omega(b)\). Assume the residue field is the image of a **central** field \(K\subseteq L\) on which the valuation is trivial, and \(\lambda\in K^*\) has infinite multiplicative order. In particular each occurring value of the associated graded division ring has a one-dimensional component over \(K\). Let \(E\) be a left \(L\)-vector space of finite positive dimension.

**Lemma RE2.** Invertible \(L\)-linear maps \(B,D\) on \(E\) cannot satisfy (RE1).

**Proof.** In any basis let \(\omega(A)\) be the minimum valuation of the entries of a matrix. This is superadditive under multiplication. From the commutator in (RE1) we have \(\omega(C^{\pm j^2})\ge-cj\). By multiplying by \(O(j)\) additional copies of \(C^{\pm1}\) between consecutive squares it follows that
\[
                      \omega(C^{\pm l})\ge-c'(1+\sqrt l).        \tag{RE2}
\]
This estimate holds after changing basis, after restriction to any invariant subspace, and after passage to any invariant quotient, since one can choose an adapted basis first.

We record why this sublinear loss implies the existence of a basis in which **both** \(C,C^{-1}\) have integral entries. Fix a nonzero vector \(v\) and the cyclic basis \(e_i=C^i v,\ 0\le i<s\), up to its first relation
\[
                      C^s v=\sum_{i<s} u_i e_i,\qquad u_0\ne0 .
\]
Its span is invariant under both \(C,C^{-1}\). Put \(\theta=\min_{i<s}\omega(u_i)/(s-i)\). In the weighted vector filtration
\[
                 \omega_\theta\left(\sum a_i e_i\right)
                       =\min_i(\omega(a_i)+i\theta)
\]
the map \(C\) increases filtration by at least \(\theta\). Equality persists under arbitrary positive powers on a nonzero vector. In detail, let \(i_0\) be the smallest index attaining the minimum for \(u_i\). On the leading graded terms the tail \(e_{i_0},\ldots,e_{s-1}\) is preserved, with shifts of degree \(\theta\), and its last basis vector maps to a combination including \(e_{i_0}\) with nonzero coefficient. This induced map is injective on that tail. Indeed a vanishing output would first require the input coefficient at \(e_{s-1}\) to vanish by the \(e_{i_0}\) output. All other inputs then vanish by the shift. Equivalently in an ordinary vector with its minimum attained only in tail indices, the lowest terms remain in the tail and at least one survives at precisely the next predicted order. The argument uses no discreteness of the value group. Starting with \(e_{i_0}\) gives growth exactly \(l\theta\) in the order of its iterates. If \(\theta<0\) this contradicts (RE2), since a fixed weighted filtration differs by a bounded amount from the ordinary minimum on vector coordinates.

Hence all \(u_i\) are integral. Apply the same argument to \(C^{-1}\) starting with \(e_{s-1}\). Its reverse cyclic basis has constant coefficient \(u_0^{-1}\), so \(u_0\) has value zero. The cyclic subspace now has the required basis. Apply induction on dimension to its quotient and lift that basis to \(E\). Multiplying the lifted vectors on the left by a common scalar of sufficiently positive value makes all the off-diagonal block entries of both matrices integral, while conjugating their quotient block by that scalar preserves all valuations. Such values exist by taking powers of a positive-value element, unless the valuation is trivial when the assertion is automatic.

The residue matrix \(C_0\) is therefore invertible over \(K\). For each \(j\ge1\), take the initial form of \(D^j\) at the minimum valuation of its matrix entries. After identifying that single graded degree with a copy of \(K\), this is a nonzero matrix \(A_j\) over \(K\). The relation \(D^j C=\lambda^j C D^j\) gives
\[
                            A_j C_0=\lambda^j C_0 A_j,
\]
using column conventions over the opposite division ring. Indeed only degree-zero entries of \(C\) contribute to these initial forms, and all their residue representatives are central. Thus the spectrum of \(C_0\) over an algebraic closure meets its \(\lambda^j\)-multiple, since a nonzero intertwiner sends some generalized eigenspace nontrivially to another. All eigenvalues are nonzero and there are only finitely many ratios. This contradicts the infinite order of \(\lambda\). \(\square\)


## 4. Difference modules with character coefficients

For the positive-density case take the same ultrafilter over a contrary sequence of growing grid boxes as in RG, and denote the scalar ultraproduct field by \(\mathbb F\). Let \(\mathscr P\) be sequences of polynomials in \(h\) variables with total degree \(o(R_i)\), modulo equality on an ultrafilter-large set. Its fraction field \(F_0\) is the field of RG. For the finitely many sequences of frequencies in the proposed coefficients let \(G\) be the subgroup generated by them in the ultraproduct of \(\mathbb R^h\). This is a finitely generated torsion-free abelian group and we choose an integer basis \(\alpha_1,\ldots,\alpha_r\). Each given frequency is an integer combination of them with a fixed integer tuple, almost everywhere in the ultrafilter sense. Translations act on the corresponding characters by scaling by nonzero elements of \(\mathbb F\). Put
\[
              F=F_0(z_1,\ldots,z_r),\qquad
                z_j(x)=\exp(\alpha_j\cdot x)
\]
formally. This field acts by actual multiplication on the vector-valued arrays modulo negligible sets, as we now show.

A nonzero function \(\sum_{j\le l}p_j(x)e^{\gamma_j\cdot x}\) with distinct real exponent vectors and polynomial degrees at most \(D\) vanishes on at most \(C_{l,h}(1+D)R^{h-1}\) points of a side-\(R\) grid cube. In dimension one with real coefficients the claim follows by factoring off the first exponential and differentiating \(D+1\) times. The remaining terms are exponential polynomials of the same degree at nonzero shifted frequencies, and the operator on each nonzero polynomial factor is injective. Rolle's theorem and induction on the number of terms give the bound. For complex coefficients use a nonzero real or imaginary part. In several dimensions group by the last frequency component and powers of the last coordinate. At least one coefficient in the first \(h-1\) variables is a nonzero exponential polynomial with at most \(l\) terms, by the distinctness of the original exponent vectors and independence in fewer variables. Use its zero estimate on the bad fibers, then the one-variable estimate on all other fibers. This proves the count and the independence assertion by induction.

For each nonzero Laurent polynomial in the \(z_j\)'s over \(F_0\), clear the finitely many polynomial denominators. On an ultrafilter-large set of indices, all remaining finitely many distinct character exponents evaluate to distinct real frequency vectors, and at least one polynomial coefficient is nonzero. By the preceding count this finite sum has zeros of relative size tending to zero. This proves that \(F\) acts as claimed, including the inverses. The operators \(B,D\) thus act on a nonzero finitely generated module over the difference ring for \(F\) exactly as in RG. By the localization proof of RG2 up to its last paragraph, for a maximal subset \(I\) of translation directions one obtains a nonzero finite-dimensional space over the fraction division ring \(L\) of the corresponding shift ring. The two endomorphisms are invertible there. Thus (RE1) holds there by Section 2.

We explain how to handle arbitrary polynomial degrees \(o(R_i)\) in the valuation argument. The polynomial coefficient field \(F_0\) itself has an ordered non-Archimedean degree group that need not embed in \(\mathbb R\). It is unnecessary to use that degree group in Lemma RE2. Take real weights rationally independent on the finite list of character variables \(z_j\) and shifts \(t_i,\ i\in I\). On a finite character and shift sum
\[
                 \sum_{\beta,\delta} f_{\beta,\delta}
                                           z^\beta t^\delta,
                            \qquad f_{\beta,\delta}\in F_0 ,
\]
take the minimum weighted degree. It is multiplicative, since the minimizer is unique and the commutation rules only change its coefficient by a translation automorphism and a nonzero scalar. These finite sums form a domain with common multiples by the box argument of RG2, now using all character and shift directions and left coefficients in \(F_0\). Its fraction ring is \(L\), since the fraction ring already contains \(F\). Extend the valuation by subtraction on fractions. The residue division ring is \(F_0\). Indeed two numerator and denominator terms of equal weight have identical exponent tuple, so a value-zero fraction agrees with their quotient to positive order. The quotient of these leading monomials is an element of \(F_0\). Conversely every nonzero member of \(F_0\) has value zero.

This residue field need **not** be central in the full division ring. We use the first half of Lemma RE2, independent of the residue field, to obtain a basis in which \(C,C^{-1}\) are integral. Each initial form of \(D^j\) then gives a nonzero matrix over \(F_0\) twisted by the common translation \(\sigma_{\delta_j}\) of its leading monomial. In the opposite division ring either the translation or its inverse occurs, which only changes the choice of sign of \(\delta_j\). Explicitly, writing the degree-zero coefficients first and the common monomial last, one obtains
\[
                   A_j\,\sigma_{\delta_j}(C_0)
                                  =\lambda^j C_0 A_j .           \tag{RE3}
\]
Thus the characteristic polynomial \(p(X)=\det(XI-C_0)\in F_0[X]\) and its translated counterpart after scaling the variable by the corresponding power of \(\lambda\) have a common root. The constant term of \(p\) is nonzero.

This is impossible for arbitrarily many \(j\), even though the integer translations may vary. Here is an elementary elimination argument. Take the monic irreducible factors of \(p\) over \(F_0\). Put \(z=\lambda^j\) or \(z=\lambda^{-j}\), as dictated by the translation convention. A common root means that for some such monic pair \(p_1,p_2\) of equal degree \(l\ge1\),
\[
                         p_1(X)=z^{-l}\sigma_{\delta_j}p_2(zX).
\]
This is because the translation and rescaling are field isomorphisms and preserve irreducibility. Comparing constant terms and applying the translation-invariant leading coefficient of \(F_0\) from RG gives
\[
              z^l=\chi(p_2(0))/\chi(p_1(0)).
\]
There are only finitely many such ratios. The powers of \(\lambda\) have infinite order. This proves the contradiction in the positive-density case.


## 5. Sparse placements

For the fixed-degree assertion we can avoid the preceding issue at infinity by using an ordinary algebraic variety in the localized coordinates. A qualification is needed here. The previous sparse proof [RSQ](route_sparse.md) uses irreducible components of the Zariski closure of the occupied positions in affine space. With exponentials we instead use the graph of the character map.

Take a contrary sequence and its infinite fixed-grid ultraproduct at a nonzero root, as in RSQ. The scalar field is the algebraically closed field \(\mathbb F\). The finite set of characters \(\chi_j(x)\) takes values in \(\mathbb F^*\) and remains multiplicative on \(\mathbb Z^h\) under addition. Spatial points become elements
\[
                  \iota(x)=(x,\chi_1(x),\ldots,\chi_r(x))
                   \in \mathbb G_a^h\times\mathbb G_m^r
\]
in the product of additive and multiplicative groups. Every proposed coefficient is a rational function of these coordinates with denominator nonvanishing at every grid point by the ultraproduct construction. Choose a maximal-dimensional irreducible component \(Y\) of the closure of the occupied points, restrict to one orbit of components, and pass to functions on the preimage of \(Y\) modulo nondense support precisely as in RSQ §3, now using translations by \(\iota(x)\). The same proof applies because all such translations are automorphisms of the ambient algebraic group and \(\iota\) is injective. The result is a nonzero finitely generated module over the difference ring with coefficient field \(\mathbb F(Y)\) and shifts of the subgroup
\[
                    U=\{u:\iota(u)Y=Y\}\subseteq\mathbb Z^h.
\]
The notation in this display denotes group composition.

To describe this field, let \(u_1,\ldots,u_s\) be a lattice basis of \(U\). The closure of \(\iota(U)\) is the product of the additive span of the \(u_i\) and a subtorus. Here are details covering the nonstandard coefficient field. The characters on \(U\) generated by the coordinate characters form a finitely generated free abelian group, since their values are ultraproducts of positive real numbers, which have no nontrivial roots of unity. The kernel of the map from \(\mathbb Z^r\) to this free abelian group is primitive. By integral basis change in the torus, some \(r'\) characters are independent on \(U\) and all the others are trivial there. Identify the additive span with \(\mathbb F^s\). A Laurent polynomial vanishing on \(\iota(U)\) after removing the trivial variables has the form
\[
                    \sum_\beta p_\beta(k)\chi^\beta(k)=0
                                 \qquad(k\in\mathbb Z^s)
\]
with distinct multiplicative characters of \(U\). These are independent over polynomials. To see this, separate any chosen term from another by a translation \(u\) where their eigenvalues differ. Apply the translation minus the eigenvalue of the unwanted term, to a power above the degree. On the unwanted polynomial this is repeated finite differencing up to a scalar, so it kills that term. On the desired term, on polynomials up to that degree the operator is triangular with nonzero diagonal, hence injective. Repeating for every unwanted term isolates the chosen one. A polynomial zero on the entire integer grid vanishes identically, proving independence. This proves the closure assertion including \(s=0\).

The whole product subgroup therefore preserves \(Y\), by closedness applied to each of its points and then to inverse translations. Splitting the additive coordinates and the torus coordinates gives
\[
                Y=Y_0\times\mathbb A^s\times\mathbb G_m^{r'} .
\]
Indeed every fiber of projection to the complementary coordinates is empty or a whole orbit, and the section at additive zero and multiplicative one identifies the nonempty base \(Y_0\) as a closed irreducible variety. The stabilizing shifts act trivially on \(Y_0\), by ordinary translations on the \(s\) affine variables and by fixed scalar multiplications on the \(r'\) multiplicative variables.

Now apply Section 4 with \(\mathbb F(Y_0)\) as the field of constants of the rational functions in \(s\) additive variables. All field and valuation steps there work over this field. In particular the leading coefficient in the additive variables is translation invariant and fixes \(\lambda\). The contradiction proves the sparse statement of RE. \(\square\)

## 6. Interpretation

The theorem concerns the full list of proposed physical coefficients in the two identities. For a genuine torus realization it applies, for example, if the transition entries and the observed phase values are all rational functions of the indicated bounded complexity, since taking the product and shifting the argument preserve those bounds up to fixed factors. Arbitrary choices of distinct formulas at individual sites, without controlling how their choice depends on the site, are outside the theorem. The argument gives no general integer lower bound beyond the previous ones. It shows why both the formal q-binomial recoding of [RQ](route_symbol.md) and low-complexity modulation of an actual lattice array encounter algebraic obstructions.


**Open problem.** For the full first square four-torus band at one fixed time, determine whether a separated model with bounded jumps and compact multiplication defects exists in dimension 14, or already in dimension 13. The present theorems require local algebraic simplicity of the **proposed coefficient arrays**. Even for a full lattice with no empty channels, the construction in dimension 15 and a possible construction in 14 may use unrestricted arrays. In particular no bound on rational or exponential complexity follows from the dimension and propagation hypotheses here. The alternative problem of proving a bounded-complexity consequence from a hypothetical 14-coordinate realization, even on one subsequence of large boxes, would make these conditional obstructions decisive.
