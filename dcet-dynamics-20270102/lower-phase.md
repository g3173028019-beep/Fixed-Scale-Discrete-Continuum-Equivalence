# Single-clock bounds and orthogonal grids below full geodesic phase rank

Let \(X\) be the compact connected analytic cover in the full **position-gradient** rank setting of [SE](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/singular-entropy.md), [MO](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/monodromy.md). Write \(d=\dim X\), \(L=-\Delta\), \(D\) for the finite reached isometry group, and use the full \(D\)-invariant finite spectral sums for the reached algebraic word space \(\mathcal E\). Every measured multiplier preserves these finite sums, as do the gradient multipliers by the double commutator identity. Assume the linear preparation estimate (LC4) in [LC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-label.md), which uses a regular position chart and does not require a torus of dimension \(d\). Use the regular phase model of MO, of dimension \(s\), with action \(I\), integral angular coordinates and
\[
                  H=\tfrac12 I^t S I,\qquad
                     \ker S\cap\mathbb Q^s=0 .
\]
Here \(H\) is the original kinetic Hamiltonian. The case of interest has \(s<d\). This differs from a shortfall of the measured position rank. In particular it is distinct from [the transverse-spectrum problem](angular-limit.md).

**Principal results.** The full position rank does not prescribe \(s\). Sections HC13–HC15 prove the one-clock lower bounds \(d\) directed under concentration and \(d+1\) reversible for every \(s\) under the hypotheses above. Sections HC16–HC18 match them when \(s=d-1,\ d\le4\) without any additional symmetry. In particular dimension four with three geodesic phases has the sharp pair four and five. Together with [R4](rational-four.md) this settles the full-phase and one-deficient-phase cases in dimension four. The proofs use the transverse variables as coefficients of differential operators, retaining uniformly many perturbation coefficients at resonances.

Sections HC1–HC12 give the earlier geometric route, which works also with several added circles. HC19 combines the two methods. At \(d=4,s=2\) one noncentral Killing direction suffices. At \(s=1\) two independent added rotations suffice. The sharp upper bounds are conditional in the other cases. The lower bounds rely on the analytic phase and spectral hypotheses, which are not recognition claims from one clock alone.

**Geometric completion condition.** There is an isometric torus \(T\) of dimension \(a=d-s\) on \(X\) whose cotangent torus fields are independent modulo the regular geodesic phase fields at some regular state. No joint spectrum, extra multiplier letters or measurements at a second clock are assumed.

**Theorem HC.** Under this completion condition the single ordinary heat clock lower bounds are \(d\) directed with concentration and \(d+1\) reversible. For \(s\le3\), if either \(a=1\) or \(D\) normalizes \(T\), the reached eigenspaces have a real orthonormal eigenbasis with a bounded-occupancy \(d\)-coordinate grid and bounded jumps for all measured letters. In the usual complete-band implementation setting the two minimum dimensions are therefore sharp. In particular the pair is four and five for \(d=4,s=3\) with **any** transverse isometric circle. The finite group need not preserve that circle. The auxiliary elliptic symbol below is only a device for computing with the original angles.

## HC1. Augmented angles and the two quadratic symbols

We first use only the independence assumption, leaving normalization by \(D\) aside. Write \(Y_1,\ldots,Y_a\) for the infinitesimal isometries in a period basis, \(J_i=p(Y_i)\) for their momenta. Every polynomial central integral of the original motion commutes with the \(J_i\), since these are first integrals. Thus on the MO free cover their fields preserve the lifted actions and commute with the phase torus fields. More explicitly the lift keeps the original label fixed, since the connected isometries fix the entire central tuple. The resulting \(d\) generators are independent on an open regular neighborhood, using compact orbits to work over a small saturated action box. They commute and preserve the canonical form, with action variables \((I,J)\). This gives ordinary local action-angle coordinates up to a finite covering torus. One can retain the product period lattice, allowing a finite ineffective stabilizer. For example use an analytic section of the independent moment submersion and apply the product action to it. Its map has invertible differential near every angle. The possible base-base term of the symplectic form is removed by an analytic shift of the angle origins. The last \(a\) angular derivatives are the physical \(Y_i\)'s.

The projected angular torus has full rank somewhere by [LC §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-label.md). Indeed the orbit is Lagrangian and lies on one positive energy level of a positive definite kinetic Hamiltonian. A patch of maximal but deficient projection rank would have an open affine momentum slice at a fixed position on that shell, impossible. Every measured or gradient expression is Laurent on the augmented tori, with a fixed finite list per function. On the first \(s\) angles this is the geodesic character property. It holds throughout the free torus action chart by analytic continuation of the finite character identity from a dense regular set. On the last \(a\) angles each finite spectral sum has finite support by finite-dimensionality of its full upstairs energy spaces and isometry invariance. Separate finite supports give joint finite support by Fourier expansion, valid also at positions where the observation loses rank.

For a positive definite form \(B\) on the \(J\) coordinates and \(\tau>0\) introduce
\[
       H_\tau=H+\tfrac{\tau}{2}J^t B J,\qquad
       L_\tau=L-\tau\sum_{i,j} B_{ij}Y_iY_j .
\]
This is an elliptic differential operator symmetric for the **original** volume. Its symbol is the twice-kinetic symbol for \(H_\tau\). Its use as a weighted operator avoids any volume-change assumption. The matrices of \(H,H_\tau\) in these action coordinates are \(S_0=S\oplus0\) and \(S_\tau=S\oplus\tau B\); in particular the latter has zero rational radical. Its generic time line is dense in the product torus.

Here and below use labels \((m,k)\in\mathbb Z^s\oplus\mathbb Z^a\), denoting characters of the first and last groups of angles. The angular contravariant coefficient matrix \(g\) of \(L\) is rational and independent of the last angles. It has constant leading term \(S_0\) simultaneously for all rationally independent orders at a suitable common specialization. The determinant exponent is \((h,0)\) in a chamber with \(h\in\mathbb Z^s\). Hence the angular formulas for these operators are triangular with leading values
\[
       Q(m)=m^t S m-\tfrac12 h^t S m,\qquad
       Q_\tau(m,k)=Q(m)+\tau k^t Bk.                            \tag{HC1}
\]
All strictly lowering coefficients of \(L\) shift only the first \(s\) indices. The added operator has exactly constant coefficients. These statements concern rational coefficients on an angular projection chart, not a claim that \(L_\tau\) has been measured.

**Verification of the leading calculation.** Use the ordered leading terms of [QL and LC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/quantized.md) for the augmented coordinates. We may use either a rationally independent scalar order on the whole lattice or the lexicographic order comparing first a rationally independent scalar weight in \(m\), then one in \(k\). The latter is still an ordered additive value group distinguishing all exponents. Here are the checks for the two altered hypotheses.

For a fixed gradient tuple \(u\) of full spatial rank, both \(\Gamma(u_i,u_j)\) and \(Y_l u_j\) are Laurent on a single regular torus: the latter are its last angular derivatives. They are algebraic over \(\mathbb C(u)\) there by finite transcendence degree and independent \(u\). The resulting identities persist on the open projected position patch. Thus the kinetic coefficients of **both** Hamiltonians in the \(u\) coordinates are algebraic there and so are their finite initial jets. In the proof of LC §1 take amplitude ratios at equal exponents from the generic \(H_\tau\)-time signal. The Hankel and Vandermonde calculation therefore gives algebraicity over the actual canonical coordinates for the ratios, without requiring finite spectral support for any new products under \(L_\tau\).

For clarity the rank argument for the ordered group proceeds as follows. Use the positional field \(\mathbb C(u)\) in the angular rational function field over the finitely generated field of its coefficient germs, of transcendence degree \(b\) over \(\mathbb C\). If \(r\) is the rational rank of the subgroup of positional leading exponents and \(l\) the residue transcendence degree, the elementary valuation inequality used in LC gives \(r+l\le d\) and \((d-r)+(b-l)\le b\). Only rational independence of exponent vectors and uniqueness of leading monomials enter, so this holds in the lexicographic order too. Residues are leading coefficient ratios of positional polynomials of equal leading exponent. Their differentials are in the moment variables only. They annihilate the leading exponent span by taking the leading term of the vanishing positional Poisson brackets. They also annihilate the radial moment vector by homogeneity, since scaling momentum reparametrizes the kinetic time line and any change of angular origin cancels in the ratio.

If \(r<d\), these annihilations give generic differential rank at most \(d-r-1\), contradicting independence of \(l=d-r\) algebraically independent residues by the algebraicity over the canonical phase coordinates just established and separability. Thus positional gradient polynomials supply \(d\) independent leading shifts. They can be real by the extension-of-scalars argument of [AT3](review-angle.md).

For two such polynomials with leading exponents \(v,w\), the coefficient of their gradient pairing at the sum of the exponents is \(-v^t S_0w\) times the product of their top coefficients by the double Poisson bracket with the **original** Hamiltonian. No rational-radical restriction on \(S_0\) is used. Inversion of the independent angular derivative matrix gives leading matrix \(S_0\) for \(g\). It is rational by the differential and Gram matrices of the initial tuple. Physical isometry in the last angles makes \(g\) independent of them. Since the simultaneous specialization in LC §2 uses only a countable dense list and any other prescribed finite set of orders, we can include one chosen lexicographic order above. This proves (HC1) by the angular divergence formula, with the determinant from \(g\) in both cases.

## HC2. Propagation for the original energies

Use the common torus of HC1 and the original word span. The [LC–LF proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-label.md) gives
\[
 \begin{split}
     &W_j\subseteq V_{C(1+j)},\qquad
     |(m,k)|\le C(1+\sqrt\lambda) \text{ for attained leading labels at }\lambda,\\
     &|\sqrt\mu-\sqrt\lambda|\le C j
                \text{ for nonzero blocks of mark cost }j .    \tag{HC2}
 \end{split}
\]
Here \(W_j\) uses numerical spectral projections of \(L\) and \(V_R\) includes all reached energies of \(L\) through \(R^2\). For the label estimate take a fixed scalar order extending the desired lexicographic specialization on the finite initial chart data, or a scalar chamber order. In the lexicographic argument below the label estimate is not needed for arbitrary eigenvectors in that order.

The facts needed for (HC2) are the common Laurent denominator ring, triangularity of numerical projections and (LC4). The first follows by rational \(g\) and its determinant, the second by polynomial interpolation on finite spectra and (HC1). Indeed on a scalar chamber the order profile of every nonzero \(W_j\)-vector is bounded by \(Cj\) in absolute value by forward application and by pairing with a reversed preparation of the same depth. The profiles are convex there since the denominator has a fixed top monomial. Thus on smaller balls their slopes are \(O(j)\). This gives the window bound and, using (LC4), the stated eigenvector bound at the scalar orders. For a nonzero block the profiles of its range and adjoint range differ by at most \(Cj\), and their gradients give the respective energies by (HC1). Integrating the quadratic difference by parts against a fixed interior cutoff gives \(Cj(1+\sqrt\lambda+\sqrt\mu)\), since the positive distributional Hessians of the profiles have masses bounded by their slope bounds there. This is LF without any use of the radical condition. In particular propagation here is for the old operator, including when \(D\) does not normalize the torus.

## HC3. A finite alphabet before adding any quantum observable

In this section and HC4 drop the normalization assumption on \(D\). The ensuing lower bound will use just the existence of the transverse isometries. Fix a lexicographic order as in HC1 whose first weight is \(\xi=S v\) rationally independent in the original \(s\) coordinates. Use a fixed second weight \(\theta\) rationally independent in the \(a\) additional coordinates. Denote the angular variables by \(z,y\) respectively. For indeterminates \(x\in\mathbb C^s,\ \eta\in\mathbb C^a\), there are unique formal series
\[
 F_{x,\eta}=z^x y^\eta
        \left(1+\sum_{b\in\mathcal D\setminus0}
                             c_b(x,\eta) z^{-b}\right),
       \qquad L F_{x,\eta}=Q(x)F_{x,\eta} .                       \tag{HC3}
\]
The normalization is **in a single last-angle character**. All lower shifts of \(L\) are in a finitely generated monoid \(-\mathcal D\) with strictly positive \(\xi\)-loss on its nonzero generators.

The recursion only divides by \(Q(x-b)-Q(x)\) for nonzero \(b\), valid by \(\ker S\cap\mathbb Q^s=0\). For a fixed finite list of measured and auxiliary gradient multipliers include the differences between the largest first-exponent and each smaller first-exponent of each multiplier in \(\mathcal D\), ignoring zero differences. For a multiplier \(f\) with leading first-exponent \(u\), triangular elimination gives
\[
            f F_{x,\eta}=\sum_{w\in u-\mathcal D}
                         \sum_{\nu\in K_f} A_{w,\nu}(x,\eta)
                                      F_{x+w,\eta+\nu},           \tag{HC4}
\]
where \(K_f\) is the original finite last-angle support of \(f\). The coefficients are rational functions. The set of \(w\)'s with a nonzero coefficient is finite too.

To prove the last assertion, fix \(w\) and take the **largest** \(\nu\) in the second order for which the corresponding coefficient is nonzero. Work through the bounded first loss \(u-w\). Use the \(d\) independent leading exponents in HC1 and any integral monoid combination \((m,k)\) of them. Project the corresponding product from the constant to the **original** energy \(Q(m)\). The top monomial survives; normalize its coefficient to one. Exclude only the finitely many proper algebraic tests needed for the chosen scattering coefficient and for distinct first-index energies in the input and output windows. The latter require only the first-coordinate radical condition. The triangular changes in a single last-angle character have denominators depending only on the first variable. Thus they specialize simultaneously at all last-angle indices in the finite calculation.

In the input window the formal expansion of the eigenvector has components only at first-index \(m\), possibly in many different last-angle characters. At this index all remaining last-angle indices are strictly below \(k\). Multiply by \(f\) and project numerically to \(Q(m+w)\), interpolating also on the finite first-index diagonal list in the window as in TS. In the monomial coordinate \((m+w,k+\nu)\) the only contribution is \(A_{w,\nu}(m,k)\). Indeed different output first indices have been eliminated and a lower last-angle character would need a shift larger than the selected \(\nu\), whose coefficient is identically zero.

Consequently this coefficient realizes a nonzero actual numerical block and (HC2) bounds \(|\sqrt{Q(m+w)}-\sqrt{Q(m)}|\) uniformly in \(w\). Applying the test on large generic integral rays in the full \(d\)-dimensional leading monoid gives
\[
                        |p^t S w|\le C_f\sqrt{p^t S p}
\]
for all first-coordinate projections \(p\) from a fixed open subcone of positivity, by density as in TS. The upper bound on \(|Sw|\) implies bounded \(\xi\)-weight loss, hence only finitely many \(w\)'s. This proves the finite alphabet without ever inserting the projections to \(k\) in a measured product.

**Numerical path lifting.** Each nonzero whole numerical path starting at energy \(\lambda\) with \(j\) measured or fixed auxiliary factors lifts to labels \((m_i,k_i)\) of size \(O(1+\sqrt\lambda+j)\), with numerical energies \(Q(m_i)\) and displacements in (HC4). Indeed close it by preparations and reversed preparations of that cost using (LC4) and (HC2). For the resulting scalar word of length \(N\) let \(U_i\) be the cumulative leading first shifts. Retain the horizontal windows \(U_i-\mathcal D_{\le\xi\cdot U_N}\) as in TL. The last-angle indices have norm at most \(C N\) at all stages from the constant, since \(L\) does not change them and each multiplier has fixed last-angle support. Use these finite windows or take the actual finite sums of allowable last-angle shifts through each stage. The formal conjugations are block diagonal in those indices. A common generic perturbation of the indeterminate exponents and high-order Hermite zeros at every incorrect numerical energy kill all mismatching chains, by [the finite-matrix argument AT2](review-angle.md). Equal numerical energies on different last-angle indices require the same polynomial value and cause no conflict. The finite first-index loss gives size \(O(N)\) there, and the other indices already have this size bound. This proves the claim.

## HC4. Recovering dimension \(d\) with a selector in just \(s\) variables

**Theorem HL.** The two lower bounds in HC hold without requiring \(D\) to normalize the completing torus.

Use \(d\) real gradient multipliers with independent full leading shifts \(t_i\) in the chosen order. After reordering, their first-coordinate projections \(\tau_i\) for \(i\le s\) form a rational basis of \(\mathbb Q^s\). Use the elementary blocks
\[
                    C_i=(f_1,\ldots,f_s,f_i),
                                    \qquad 1\le i\le d .
\]
The first \(s\) cumulative projected shifts in every block are independent. The full block displacements \(b_i=\sum_{l\le s}t_l+t_i\) are also independent, since their matrix in the \(t_i\)-basis has determinant \(1+s\). The first \(s\) projected block displacements are independent by the same determinant calculation.

Use the overlapping one-block and two-block tests of [AT4](review-angle.md), working with the **projected** displacements in \(\mathbb Q^s\). Here are the precise checks. The finite proposals include all displacements from the expanded original-mark differential lists by HC3. The linear equations for killing deficient proposals are nontrivial in the preferred projected starting label by the rational radical condition on \(S\). A positive integral combination \(\rho\) of the first \(s\) projected block shifts avoids all their homogeneous exceptional sets. Let \(g\) be a fixed elementary word representing this combination, with full shift \(\widehat\rho\). Start with the preparation to projected label \(T\rho\) and use \(g^K C_i\) for all \(d\) choices. The cone estimate of AT4 holds for every sequence by finiteness, taking \(K\) large then \(T\) large. Avoiding finitely many \(K\) makes the \(d\) full shifts \(K\widehat\rho+b_i\) independent and also the first \(s\) projected ones independent. The common prefix through \(s\) positions suffices for propagation of both the rational map of shifts and the error functional (AT2), since independence is required only in the projected space.

On input \(1\), every ideal numerical projection to the energy of the preferred leading label preserves its whole leading monomial, even with ties in the last-angle indices. Interpolation for an intermediate partial calculation needs just the completed preceding block, applied to a lift of that entire partial product. Formula (AT3) bounds the number of numerical possibilities in terms of the fixed projected displacement lists. Thus all prescribed projections can be implemented on \(1\) at uniformly bounded heat cost per elementary block. Using fixed-order sequences with all \(d\) counts of sum at most \(m\) gives \(\binom{m+d}{d}\) independent columns at cost \(O(1+m)\) by their distinct **full** leading monomials.

For the selector itself use runs of \(\lceil\sqrt M\rceil\) repetitions of the first \(s\) choices on the window \(V_M\). The defect-space interpolation and power encoding of AT4 apply in \(\mathbb Q^s\) at projected label size \(O(M)\) by HC3. The surviving first label \(x\) after preparation lies on one of finitely many fixed cosets of a totally isotropic rational subspace of \(S\), giving \(Q(x)=O(1+|x|)\). Lifting again the fixed prefix through the first \(s\) positions gives another projected label of size \(O(1+\sqrt\lambda)\). Splitting the equalities of the numerical differences over a rational coefficient basis as in AT4 gives the same bound on \(x\) by full stacked rank in \(\mathbb Q^s\), since the \(s\) initial projected shifts of the full lift are independent. The fixed preparation then gives \(\lambda\le C(1+\sqrt\lambda)\). There is no requirement that the **last** indices of this same lift have a bound independent of \(M\), since the energy does not use them.

Removing the fixed finite list of nonconstant energies and using the adjoint composition as in TO yields the constant projection on \(V_M\) at cost \(O(1+\sqrt M)\). The column count and (HC2) now supply the alternating cut and reversible nested packing bounds of [chain-cut §§5 and 7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md), exactly as in AT4. This proves HL. \(\square\)

## HC5. Quantum operators in the original phase dimension

For the upper bound we need additional commuting operators that also preserve the last-angle **filtration**. We construct them from the original differential words. In particular the \(Y_i\) need not preserve the reached space separately.

Let \(\Omega_f\subset\mathbb Z^s\) be the finite set of first shifts with nonzero coefficient for at least one \(\nu\) in (HC4). Write \(G\) for the group of rational linear \(S\)-isometries permuting each \(\Omega_f\), including a finite multiplier list with spanning first shifts. Put \(c=h/4\) from (HC1), \(q(b)=b^t S b\), \(E_*=\mathbb R^s/\ker S\), and let brackets denote the quotient. Then \(Q(x)=q(x-c)-q(c)\). Use \(H_b=\{x:Q(x)=Q(x-b)\}\) for nonzero horizontal losses \(b\). These are genuine hyperplanes by (TS1) in \(s\) variables. Call such a hyperplane a pole if some coefficient of (HC3) has a pole there over the field of indeterminates \(\eta\).

**Lemma HP.** Every pole has \(q(b)\ne0\), is simple and has residue a rational scalar times \(F_{x-b,\eta}\) along the generic hyperplane. Except on finitely many of these hyperplanes an element of \(G\) induces on \(E_*\) the reflection in the orthogonal hyperplane of \([b]\) for the induced form.

Here are the adaptations of [TJ](angle.md). Work throughout with \(\eta\) as an independent parameter. At a null hyperplane the horizontal resonant losses lie in the subgroup
\[
           \{w\in\mathbb Z^s:S w\in\mathbb R S b\}.
\]
They translate the hyperplane to itself and are mutually \(S\)-orthogonal. In each horizontal truncation the generalized eigenspace of \(Q(x)\) has the unique triangular basis normalized on the resonant indices, by primary projection and triangular elimination. The normalized bases restrict compatibly, and the matrix entries for a loss from a later resonant position are translates of the entries from the first, with \(\eta\) unchanged.

If the nilpotent part has any nonzero entry, take its smallest positive loss \(b_0\). In the window through \(n b_0\), the \(n\)-th power of \(L-Q(x)\) on the first primary basis vector therefore has a nonzero last coefficient: the unique minimal-loss path gives the product of the translated nonzero rational entries. Choose a multiplier with top horizontal shift \(t\) satisfying \(t^t S b\ne0\), and choose any actual last-angle character \(\nu\) in its top horizontal term. On that output character use the functional extracting the last formal eigenbasis coordinate at \(y=x-n b_0+t\). Its backward recursion is regular along \(H_b\); a putative resonance at a difference \(w\) in the displayed subgroup has energy offset \(2 t^t S w\ne0\). By (HC4) this row following multiplication by \(f\) annihilates
\[
                      \prod_{w\in\Omega_f}(L-Q(y-w)).
\]
This is a horizontal finite-window identity from a single input character \(\eta\) to the indicated output character. On the primary space the factors with other eigenvalues are invertible. Hence the row following multiplication annihilates the \(n\)-th power used above for \(n\ge|\Omega_f|\), contradicting the chosen top monomial and last coefficient. Thus the primary space is semisimple in each finite window. As in TJ the recursion through a resonant position lifts the earlier eigenvector, so its numerator vanishes on the hyperplane and there is no pole.

At a non-null hyperplane only the loss \(b\) has its denominator zero generically, by the comparison of the affine constants and (TS1). The simple residue is a multiple of the regular lower series. To prove reflection, use the identity
\[
           \prod_{v\in\Omega_f}(L-Q(x+v))\,f F_{x,\eta}=0.
\]
Taking the residue gives the same annihilation of \(f F_{x-b,\eta}\). Isolate any desired horizontal shift \(w\) on the latter by killing the other horizontal target energies, then read one nonzero last-angle coefficient of this shift. Outside finitely many hyperplanes it remains nonzero, since the fixed scattering alphabets are finite and their coefficients rational in \(x,\eta\).

Excluding also the finitely many within-alphabet differences for \(b\), comparison of the resulting top monomial gives \(Q(x+v)=Q(x-b+w)\) identically on \(H_b\) for some \(v\in\Omega_f\). The same calculation as in TJ yields
\[
                       S v=S w-2(Sb)(b^t Sw)/q(b).
\]
These matches are unique and preserve all rational relations by (TS1). They define the required element of \(G\). This proves HP.

**Lemma HQ.** If \(p(x)=p_*([x-c])\) is a real polynomial invariant on the centered quotient under \(G^\pm=\langle G,-I\rangle\), and \(p(x)=p(x-b)\) on all pole hyperplanes, then there is a real analytic symmetric differential operator on \(X\) with formal action
\[
           R_p F_{x,\eta}=p(x) F_{x,\eta}.
\]
It commutes with \(L\), the torus \(T\) and the finite group \(D\). These operators commute with one another. Their rational angular expansions are triangular with leading multiplier \(p\).

Here is the verification against [R1–R3](rational-four.md). Take the same spectral path construction on the **projected** shift lists. A preferred word using all horizontal letter-shift pairs has cumulative shifts spanning \(\mathbb Q^s\). Its numerical energy differences recover \([x-c]\) by an affine map. Polynomial equations in the energies kill competing patterns unless related by an element of \(G\). This is the quotient comparison of R1 in \(s\) variables, since the projection to \(E_*\) is injective on rational horizontal labels. To certify a nonzero denominator differential word, isolate the preferred horizontal pattern at a generic test \(x_0\) by the additional numerical polynomial of R1. Choose for each preferred horizontal step the largest last-angle shift with nonzero scattering coefficient. Their product is nonzero for generic \((x_0,\eta_0)\) since every coefficient is a nonzero rational function evaluated at fixed translates. No other choice in that horizontal pattern can contribute to the same cumulative last-angle maximum. The denominator is therefore nonzero despite the hidden characters.

We have produced actual differential words \(D_*,D_p\) in the original multipliers and \(L\) such that \(D_* R_p=D_p\) formally. The pole cancellation in R2 applies coefficientwise to (HC3), with only horizontal losses. It gives polynomial coefficients in \((x,\eta)\) of total degree at most \(\deg p\), since \(Q(x-b)-Q(x)\) has degree one in the full variables whenever \(b\ne0\). Thus \(R_p\) has finite differential order and no terms shifting the last characters.

As in R3, left division from the principal symbols downward recovers rational angular coefficients, then global meromorphic tensors on the compact cover. The symbol map is multiplication by the nonzero highest symbol of \(D_*\), and hence injective. The equations \([L,R_p]=0\) remove poles successively by inhomogeneous geodesic transport and homogeneous polynomial interpolation in the momentum variables. These steps use the **original** elliptic metric. The finite isometry invariance follows by naturality of this division and analyticity. Since the formal coefficients do not shift the last characters, the actual rational coefficients are independent of the last angular variables. Therefore the recovered operators commute with the \(Y_i\) on the regular chart and globally by analyticity. The transpose has leading multiplier \(p(2c-x)=p(x)\), with no strictly last-character terms because the density is independent of those angles. The difference is a strictly horizontally lowering commuting operator, necessarily zero by (TS1) on horizontal losses. Finally the operators commute with one another by rational expansion and analytic continuation. This proves HQ.

The two invariances in HQ are simultaneous **on the full covering space**. This will permit the use of the last-angle degree filtration even if the individual last-angle projections do not preserve \(D\)-invariance.

## HC6. Separating projected labels up to lines

Assume \(s\le3\). Use centered variables \(u=x-c\). Let \(\mathcal B\) be the finite \(G^\pm\)-invariant list of exceptional non-null losses of HP, including their negatives and omitting repetitions. Write
\[
             \delta_b(u)=2b^t S u-q(b),\qquad
             U(u)=\prod_{b\in\mathcal B}\delta_b(u)^2 .
\]
Distinct \(b\)'s give distinct affine planes by the constant comparison in TJ. Let \(R_1,\ldots,R_N\) be real invariant polynomials on \(E_*\) separating the finite \(G^\pm\)-orbits there, and include \(R_0=1\). For instance use the coefficients in all variables of the orbit polynomial of a variable linear functional. We use the following two sets of joint polynomials:
\[
 \begin{split}
             &U(u) R_i([u]),\\
             &P_i(u)=\sum_{b\in\mathcal B}p_b(u)
                                     R_i([u-b/2]),\\
 p_b(u)&=\prod_{a\in\mathcal B,\ a\ne b}\delta_a(u)^2
              \prod_{a\in\mathcal B,\ a\ne-b}\delta_a(u-b)^2 .
 \end{split}                                                     \tag{HC5}
\]
The single-wall factors here use the construction of [the rational extension](rational-end.md). Every expression in the first two lines meets HQ. In fact invariance is immediate by permutation, and the nonexceptional poles act by quotient reflections. On \(\delta_b(u)=0\) only the \(b\)-term can survive in the second line. Its value is unchanged at \(u-b\), where the corresponding term is indexed by \(-b\), since \(p_{-b}(u-b)=p_b(u)\) and the two midpoints are equal. The first line vanishes at both points.

The joint values consist of \(Q\) and (HC5). The labels here are integer first indices \(m\) and centered representatives \(u=m-c\). They have the following properties.

1. If \(U\ne0\), the first line determines the centered label up to \(G^\pm\), by injectivity of the quotient on rational vectors.
2. If \(U=0,\ P_0>0\), exactly one plane \(\delta_b=0\) contains \(u\). The second line determines \(u-b/2\) up to the group by taking ratios. Thus the number of possible labels is bounded, and they have bounded quotient diameter.
3. If \(U=P_0=0\), each candidate belongs to one of finitely many fixed affine subspaces of codimension at least two. Indeed on \(\delta_b=0\), the vanishing of \(p_b\) gives another original plane or a translated equation \(\delta_a(u-b)=0\) with \(a\ne-b\). In the latter case \(S a=t S b\) would imply \(q(a)=t^2 q(b)\), and the translated equation on the first plane requires \(t=-1\) since \(t\ne0\). This would give \(a=-b\) by (TS1), excluded. The unshifted case is the same comparison with \(t=1\). Thus the two normals are independent.

Consequently for \(s\le3\) the last alternatives lie on fixed lines or points. Along a line on which \(Q\) is nonconstant each numerical energy admits at most two labels. The lines with constant \(Q\) contribute to only finitely many fixed numerical energies. For actual eigenfunctions those energies can always be treated separately by finite dimension. For formal lifts in one-step edge tests at those energies we will use the short-length bound of HC3.

There is a single \(G^\pm\)-invariant Lipschitz fold \(F:\mathbb R^s\to\mathbb R^s\), linear and invertible on each full cone of a finite fan, such that for each joint value the relevant folded centered labels have uniformly bounded diameter. For this assertion the relevant labels include the actual first indices and the indices of single-step lifts from HC3 **with the same joint tests**. The latter lifting follows next.

To see the fold assertion, all indices needed in a one-step lift satisfy \(|m|\le C(1+\sqrt\lambda)\) at their own numerical energy \(\lambda\), by HC3 and (HC2). The actual leading first indices of the eigenfunctions can be included using any fixed generic scalar chamber order of HC1. Indeed the coefficients of the joint operators use just first shifts, so their triangular expansions in a small chamber about the first ordering direction remain valid, as explained below. Alternatively on the exceptional lines it suffices to have the size bound for one actual representative per joint value. On a line \(u=u_0+r v\), normalize \(v\) in a group-invariant Euclidean norm. The size bound excludes unbounded labels unless \(q(v)>0\). In that case \(\sqrt\lambda=|r|\sqrt{q(v)}+O(1)\). Map every chosen positive line direction, in either orientation, to \((\sqrt{q(v)},0,\ldots,0)\). Include all group translates. Complete to an invariant fold by taking a pointed invariant fan with these as rays and equivariantly subdividing barycentrically. On unit representatives of the other one-dimensional faces assign a positive first coordinate and zeros elsewhere. On the rays of the subdivision supplied by faces of dimension \(j>1\), assign the \(j\)-th unit vector. Linear interpolation on each full cone is invertible by the face dimensions. The exceptional folded labels are thus within bounded distance of \((\sqrt\lambda,0,\ldots,0)\). For \(s=1\) one can simply use the absolute value.

**Labels and joint lifts.** Take the common eigenspaces for \(L\) and the finitely many operators of HQ on each reached energy. The joint operators are real symmetric there, and their expansions are triangular with polynomial diagonal values (HC5), so a common orthonormal echelon basis over the complex numbers has the indicated joint values. To justify a scalar chamber for these orders, the rational coefficients of the joint operators have no last-character dependence. Their Laurent leading terms are constant or strictly lower at \(\xi\). The finite numerator and denominator comparisons persist on a small open ball. The original angular metric and density have the same property. A full scalar order close to \((\xi,0)\) with first component in that ball therefore works, and (HC2) applies.

For a nonzero block between joint spaces of one original mark, close it by the same bounded-cost preparations as in HC3, refining the numerical projections by joint ones. This is possible since all the joint operators preserve the reached finite spectral sums. In the same finite windows each extra operator has only horizontal drops and its diagonal action on (HC3) is polynomial in the first variable. Add finitely many generator drops from its rational coefficients if needed. The formal eigenseries are unchanged by this enlargement by uniqueness. Hermite interpolation separately in each joint coordinate therefore gives a simultaneous lift as in [R4](rational-four.md). In particular the two first-index labels of the middle mark have the required joint values, bounded displacement, and the preceding size bound. A single representative label per joint eigenspace, mapped by \(F\) after centering, thus suffices to make all nonzero blocks have bounded first-coordinate displacement.

## HC7. The remaining coordinates

For a finite spectral vector \(g\) on the cover, write \(g_k\) for its character component under the extra torus. Each \(g_k\) is a finite spectral vector upstairs and the sum is finite. If \(g\) is a reached joint eigenvector with values \(\alpha\), its \(g_k\)'s have the same joint values by HQ. They need not be reached vectors. Nevertheless their restrictions to the chosen torus have rational first-angle coefficients. In fact the original reached eigenvector in angular coordinates is a Laurent polynomial in \(y\) with rational coefficients in \(z\) by the original differential words: every mark has this property and the rational coefficients of \(L\) depend only on \(z\). For a first angle in an open regular projection patch the formula determines the character coefficients by ordinary uniqueness, since the last torus acts isometrically and the true signal is a finite Fourier sum. Thus the \(k\)-component is one such rational coefficient times \(y^k\). Restriction is injective by the open projection and real analyticity of the upstairs eigenfunctions.

For any fixed \(k\), the complex dimension of the image of the joint reached space under this character projection is uniformly bounded. Indeed each independent echelon label of its rational restrictions must have the prescribed first-index joint values by triangularity. HC6 bounds the number of such first indices, except at finitely many low energies where the whole ordinary eigenspace has bounded dimension anyway. This argument needs no estimate on the smallest singular value of the character projection.

**One extra circle, without normalization.** In a real reached joint space let \(E_j\) be the subspace of vectors whose upstairs circle support satisfies \(|k|\le j\). The orthogonal differences \(E_j\ominus E_{j-1}\) have uniformly bounded dimension by the preceding bound on the two possible extreme characters, since their common kernel on \(E_j\) is \(E_{j-1}\). Choose real orthonormal bases there. Let \(P_\alpha\) be a reached joint projection. On any reached finite spectral vector it agrees with the corresponding **full upstairs** joint projection. Indeed all the defining operators preserve every finite Laplace energy and commute there with \(D\), so their full spectral projections restrict to the invariant spectral projections. The full projections commute with the circle by HQ. Hence applying \(P_\alpha\) on the reached space never enlarges the upstairs circle support, even if a single circle-character projection fails to preserve that space.

Each original mark has a fixed circle support. A block between joint spaces therefore enlarges this degree by a bounded amount, as does its adjoint. Matrix entries between differences have bounded displacement in \(j\). Assign as grid coordinates the \(s\) folded coordinates of HC6 and \(j\). Only boundedly many integer first-index representatives can have folded coordinates in one fixed-size cell since \(F\) has finitely many linear inverse branches. Each first-index representative belongs to just one joint tuple. The uniform layer dimension and bounded displacements prove the grid claim after taking floors.

**A normalized torus of arbitrary dimension.** If \(D\) normalizes \(T\), it acts on its character lattice through a finite subgroup of \(\operatorname{GL}(a,\mathbb Z)\). Include negation in the group. Each full projection to the characters of an orbit is real and preserves the reached joint space. Take real orthonormal bases in these orbit pieces, of bounded dimension by the same single-character estimate. Original mark products change a character only by one of a finite list of vectors. Fold the additional lattice by its finite group using the invariant barycentric construction without prescribed rays. This gives an \(a\)-coordinate bounded-occupancy grid for these orbit indices and bounded displacement, which combines with the \(s\) first coordinates as before. This proves HC. \(\square\)

The upper and lower arguments have different roles for the extra symmetries. Joint tests in the upper proof are used to construct a basis. Neither those tests nor the frequency filtration are needed as operations of the one-clock selector. In particular the selector does not require resolving a hidden character numerically within a measured energy.

## HC8. The normalizer hypothesis is unnecessary for sharp placement

One can go further even for \(a>1\). The additional character components give an auxiliary spectral space containing the reached one. Its compressed multipliers suffice for the exact realization. The issue is to bound their couplings, since multiplying a character component **outside** the reached space is not known a priori to have finite spectral support.

**Theorem HE.** Under geometric completion with \(s\le3\), both sharp placement conclusions of HC hold for every finite group \(D\), with no normalization of the additional torus. The grid may be in a larger orthogonal spectral system. The lower bound continues to use only the original reached space.

Use the centered first-index label convention and joint tests of HC6. Call a joint tuple regular for this argument if it has a finite set \(\mathcal M_\alpha\) of possible first-index integer labels. The other tuples belong to finitely many fixed low numerical energies, since an infinite set is only possible on a constant-energy line in HC6.

**A finite support lemma for a character component.** Suppose \(\psi\) is a joint eigenfunction on a single character \(k\), with rational restriction in \(z\) and tuple \(\alpha\) regular in the preceding sense. Assume \(\psi\) is a genuine analytic function on the compact cover. Then \(f\psi\), for an original mark \(f\), has finite spectral support upstairs. Every joint tuple that occurs in this product is the value of the joint polynomials at
\[
                           m+w,\qquad
                  m\in\mathcal M_\alpha,\quad w\in\Omega_f .      \tag{HC6}
\]
In particular no assertion that multiplication preserves an entire unobserved isotypic component is needed.

To prove it take an arbitrary finite first-loss window from the top of \(\psi\), enlarging the monoid by the finitely many drops of its rational denominator and numerator. Use the corresponding window from the top after multiplying by \(f\), keeping all the finite target characters \(k+\nu\). These are finite calculations just as in HC3. The joint operators \(D_j\), with \(D_1=L\) and the remaining ones from HQ, have polynomial diagonal values \(p_j(m)\) independent of \(k\). Shift the first exponents by a common generic \(\epsilon v\) as in TL, holding \(k\) fixed. In monomial coordinates all these matrices are analytic in \(\epsilon\), and meromorphically diagonal in the common triangular basis.

On the input window take the spectral cluster projection selecting precisely the indices whose joint value at zero is \(\alpha\). This projection is analytic near zero: take a real linear combination of the \(D_j\) separating the finitely many joint values at zero, and use the resolvent integral around the chosen value, grouping all coincident indices. At zero it fixes the truncated \(\psi\), since that vector is a simultaneous eigenvector. At generic nonzero \(\epsilon\) its image is spanned by the formal eigenvectors at the selected indices. This follows from diagonalization and the fixed separating circle. Apply this projection to the constant monomial-coordinate vector of the truncated \(\psi\), then multiply by \(f\). By (HC4), the perturbed output is in the span of formal eigenvectors at the shifted indices \(m+\epsilon v+w\) of (HC6) within the output window.

Consequently, for any real tuple \(b\), this perturbed output is annihilated in the window by
\[
     \prod_{m\in\mathcal M_\alpha,\ w\in\Omega_f}
          \left(\sum_j b_j D_j(\epsilon)
                    -\sum_j b_j p_j(m+\epsilon v+w)\right).      \tag{HC7}
\]
The product is finite independently of the depth of the window. At zero the same identity holds for the actual truncated product by analyticity, regardless of poles of the individual changing-basis columns. This argument uses an input cluster projection and so requires no control of the number of resonances at the possible **output** values.

Let the window grow. At zero the annihilating polynomial and its actual coefficients are fixed, hence the identities give a rational identity on the angular chart and therefore an analytic identity on the cover. First choosing only \(L\) in the linear combination proves finite spectral support by the spectral theorem. On each such energy the joint operators are commuting real symmetric matrices on the **whole upstairs** eigenspace by HQ. Allowing all \(b\) forces each occurring tuple to be in (HC6), since finitely many proper hyperplanes cannot cover coefficient space. This proves the lemma.

**The expanded spectral system.** Write \(H_\alpha\) for the original reached joint space and \(P_k\) for a character projection on the full covering space. Define
\[
             \widehat H_{\alpha,k}=P_k H_\alpha,\qquad
             \widehat{\mathcal H}=
                      \widehat{\bigoplus}_{\alpha,k}
                                       \widehat H_{\alpha,k}.
\]
Distinct summands are orthogonal by HQ and the character decomposition. They have uniformly bounded dimension by HC7 in section numbering. The space contains the reached space since each of its finite spectral vectors has a finite character expansion. It is invariant under conjugation. Choose real bases after pairing opposite characters. Use the folded representative of \(\alpha\) from HC6 and the last-index lattice modulo \(k\mapsto-k\), folded in \(a\) coordinates. Occupancy is uniformly bounded by HC6 and the character-dimension estimate. A nonzero matrix entry of a mark on this system shifts \(k\) by a member of its fixed character list before pairing.

There is a subtle point in using (HC6) to control grid coordinates. A formal integer candidate on one of the exceptional lines can be much larger than \(1+\sqrt\lambda\) if \(Q\) is merely affine there. The following stronger version of the finite support argument fixes that issue, including the finitely many low levels. It also removes the regular-tuple restriction in the lemma.

### A bounded start for every perturbed lift

Insert once, before any preparation from the constant, a fixed nonzero scalar experiment starting and returning at energy zero. Its first part prepares a large but fixed label \(p\) in the projected top-shift monoid, followed by one auxiliary prefix with independent cumulative first shifts \(a_1,\ldots,a_s\), retaining all the preferred numerical energies. Use the ideal gradient multipliers directly in this auxiliary continuum calculation. Return by reversing the whole calculation and projecting to the constant. The value on \(1\) is strictly positive by the top coefficient argument.

Choose \(p\) to avoid the finitely many affine equations for deficient proposals at the indicated prefix, just as in HC4. Every first-index lift of the prescribed numerical list, even if it starts at a formal zero-energy index other than zero, has a bounded testing start. In fact the cumulative actual shifts \(v_i\) there must be independent. Otherwise a rational relation gives one of the excluded equations on \(p\). For each independent choice the fixed differences
\[
            2v_i^t S(x-c)+q(v_i)=Q(p+a_i)-Q(p)
\]
determine at most one rational \(x\) by (TS1). Thus there are only finitely many possible lifted starting indices, since the preparation before the prefix uses only a fixed number of shifts. In this proof lifts are needed as a condition on finite expansions, without any assertion that every such lift is physically present.

Take any reached joint eigenvector of numerical energy \(\lambda\). By (LC4) express it as a combination of paths of length \(O(1+\sqrt\lambda)\) in measured letters and original numerical projections, and apply the desired joint projection at the end. Prepend the fixed positive scalar experiment divided by its value on the constant to every summand. Finally take any individual last-angle character. All these are operations on actual finite spectral vectors, since the only character projection so far is last. We will apply one more multiplier \(f\).

In arbitrary finite horizontal loss windows translate the first indices by \(\epsilon v\). At **every specified projection before the multiplier**, including the fixed scalar experiment, use the analytic cluster projector of the preceding proof. The fixed character projection is ordinary coordinate selection, since (HC3) is within a single last-angle character. At zero the perturbed product gives the correct truncation. To verify that claim for the intermediate spectral projections, restrict an actual finite spectral decomposition to the retained monomial window. For each eigencomponent its restriction is an eigenvector there or zero. All its terms fit the window's upper support bound before truncation, because interpolation in the actual differential operators applies to the preceding finite spectrum and those operators only lower first order. Consequently the cluster projector gives precisely the truncated projection. The same argument covers a joint projection. If a desired cluster is absent take the zero operator. Include all finite denominator drops as needed to accommodate the initial data.

At generic nonzero \(\epsilon\), a surviving path in diagonal coordinates has all the **unperturbed** numerical values prescribed by the cluster selections and all prescribed joint tests. Thus its initial first index is from the fixed bounded list just proved, regardless of window depth. Each \(m\) at the last character projection, before \(f\), satisfies
\[
                      |m|\le C(1+\sqrt\lambda).                 \tag{HC8}
\]
Indeed this follows simply by adding the bounded alphabet increments along the preparation. The input monomial at zero may have arbitrarily deep components in the changing basis. The initial scalar test controls exactly that possible source of spurious labels.

Use (HC7) with the finite candidate set restricted by (HC8) in every window. The same limiting proof shows that \(f\psi\) is a genuine finite spectral vector and its joint values satisfy (HC6) with (HC8), now for every input character component and every joint tuple. Since \(Q\) is quadratic, \(|Q(m+w)-Q(m)|\le C'(1+\sqrt\lambda)\), which implies the two square roots differ by a bounded amount. Thus \(m+w\) also satisfies the required size bound at its own numerical energy.

By HC6 the folded first coordinates therefore change by bounded amounts across each nonzero compressed entry on \(\widehat{\mathcal H}\), including entries involving the exceptional low values. Together with the last-index grid this gives the asserted \(d\)-coordinate assignment.

### Implementing the auxiliary spectral space

The reached space is contained in \(\widehat{\mathcal H}\), and reduces the compressed heat and mark operators since it reduces the original ones. Thus the stationary scalar words on the constant are unchanged. For completeness the standard grid implementations work for this intermediate space just as for the covering-space extension in [RO §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/reversible.md). Through a large energy threshold retain only the original reached orthonormal basis and above it retain the new orthonormal channels. This hybrid subspace still contains the reached space. The low heat kernel is the truncation of the strictly positive heat kernel averaged over the recovered finite group. The active measured band is included. All high channels are normalized eigenfunctions upstairs, so the heat tail and sup norm estimates hold on the covering manifold. Low labels may be placed in the entire low core of the grid, with high neighbors next to that core, since every retained low vector is a linear combination of the original auxiliary channels of its energy. This proves the reversible implementation by RO.

For the directed construction group the folded grid into cells of side larger than both the edge bound and all low coordinates, after taking absolute values. Keep the low system in the core. Send every high cell to its original grouped cell plus the all-ones vector. High-to-high displacement is bounded by one, and every high neighbor of any retained low vector has radius at most two by expansion in the preexisting low auxiliary eigenbasis. Use the carrier of [RZ §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization.md) with that fixed radius. At every cell include in the boundary set all low basis vectors linked to a high mode. The boundary frequencies tend uniformly to infinity by the just-proved frequency bound, so the same heat-tail perturbation estimates hold for those boundary sets. Grouped multiplicity is uniformly finite at each chosen threshold. The quadratures are on the covering manifold with the compressed matrix coefficients, and the low positivity just checked supplies the stochastic baseline. These are exactly the low-high grouping and summability estimates of [the frame implementation](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization2.md), here with an orthonormal system. Thus the two constructions work with no normalization of the filling torus by \(D\). This proves HE. \(\square\)

## HC9. Closing the entire rotated measurement algebra

The perturbed cluster argument has a stronger consequence, without any restriction on \(s\). Let \(T\) satisfy the independence assumption. Enlarge the measured tuple by all its \(T\)-translates. These belong to one finite-dimensional space since the original letters have finite spectral support, so use a finite real spanning tuple with the original letters included.

**Theorem HS.** Every differential and projected word on \(1\) for this enlarged tuple has finite spectral support. Its reached space is exactly the invariant space of
\[
                           D'=\bigcap_{t\in T} t D t^{-1}.        \tag{HC9}
\]
The group \(D'\) centralizes \(T\). The enlarged reached finite sums are also stable under the separate last-angle character projections. These conclusions do not require the original reached space to be stable under them.

First consider arbitrary finite calculations from \(1\) by the original multiplications, numerical projections and **any individual last-angle character projections**. All the results have finite spectral support, by induction over the multiplications. Indeed a numerical projection or character selection preserves finite spectral support, and a character component of a rational chart expression of the indicated form is again rational in \(z\) times an individual \(y\)-monomial. All intermediate expressions after the preceding stages are rational, since a numerical projection on a finite spectrum is polynomial in \(L\). If needed insert identity steps and omit numerical projections at arbitrary intervening positions.

To prove the next multiplication has finite spectral support, prepend the fixed scalar experiment of HC8. In every finite first-loss window replace **all** numerical projections by the analytic cluster projectors under a common perturbation, using ordinary coordinate selection at every inserted character projection. These continue the original calculation at zero for the reason proved in HC8: all earlier stages have finite spectra. For generic nonzero perturbation every surviving formal path passes the bounded-start test. Therefore its first labels through the next multiplication belong to a finite set depending only on the word, bounded by \(O(1+\text{word length})\) for the fixed letter list. In particular a single polynomial in the perturbed \(L\), with roots the shifted values \(Q(m+\epsilon v)\) of all possible final first labels in that set, annihilates the whole result. Its specialization as the window grows proves finite spectral support for the next actual product. This closes the induction without any need for finite support of a new product before applying the argument.

On any single character input the multiplication by a character component of an original mark is its original multiplication followed by the appropriate output-character projection. Every finite spectral intermediate has only finitely many characters, so the preceding argument applies also to individual mark components and hence to the entire rotated tuple. The enlarged gradient expressions are available by the same double commutator argument.

Each enlarged letter is invariant under \(D'\), so its reached space is contained in the stated invariant space. A finite subset of \(T\) suffices in (HC9): start with the identity and exclude each element of the finite \(D\) outside the intersection by one further translate. The original gradient algebra separates \(D\)-orbits on a full-measure set, using the nonzero analytic clearing factor and the cleared separating tuple of SE. For the finitely many chosen translates take the corresponding cleared tests, which belong to the enlarged gradient algebra. On the common good set, equality of these tests forces two positions to be related by one isometry from each chosen finite group. Off the fixed sets of the finitely many products of unequal such isometries all these isometries must coincide. The excluded sets are null by real analyticity. Thus a finite enlarged gradient tuple separates \(D'\)-orbits on a full-measure set. It can also be required to have one full-rank coordinate patch. Taking compact subsets of that full-measure set, or the Borel inverse of its orbit injection, shows that the \(L^2\) span of its polynomial functions is the whole \(D'\)-invariant space. These polynomials are reached by the differential words, proving equality. The enlarged space is stable under \(T\) by construction, and the finite \(T\)-normalized group \(D'\) is centralized by the connected \(T\). Its finite spectral sums are therefore stable under the character selections, as claimed.

The same linear preparation bound (LC4) holds on this enlarged space. Indeed the finite tuple just used contains the clearing factors themselves, so at a generic point the entire fiber is exactly one \(D'\)-orbit, not merely after deleting a null set. The original regular full-rank chart and analytic assumptions persist. Thus the localized Taylor polynomial proof of (LC4) in [LC §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-label.md) applies. The larger alphabet is only used in establishing a spectral system for the upper construction. All hidden lower bounds remain for the original, unenlarged observations.

## HC10. Four original phases with arbitrarily many completing circles

**Theorem HF.** The upper construction of HE also works at \(s=4\) with any number \(a\) of completing isometries. Thus for \(s\le4\) and a completing torus the sharp minima are \(d=s+a\) and \(d+1\) in the respective implementation classes. For the grid one may always use the reached space of the rotated alphabet from HS.

Apply HC1–HC5 to that enlarged alphabet. All its gradient expressions remain Laurent in the original augmented coordinates: the rotated letters are finite sums of last-character components, and the gradient pairing is computed by the canonical double Poisson bracket with \(H\). In an action-angle neighborhood the derivatives change coefficients and products add characters, with no new support otherwise. One may keep exactly the same \(s\) original phases and \(a\) extra angles. The assumptions on the augmented charts and spectral words have now been verified for this calculation. Use the two horizontal polynomials \(U\) and \(U V\) in [R4](rational-four.md), with the finite exceptional list from HP and \(V\) a positive definite norm squared on the centered quotient. They meet HQ. Let \(\alpha\) denote the resulting triple of first-index joint values including \(Q\).

### Bounded rank probes with an additional character

Use joint spaces labelled by \((\alpha,\{\pm k\})\): throughout, the notation \(\{\pm k\}\) refers to \(k\) and its negative together, with \(0\) just once. Their orthogonal projections are real by conjugation, since the differential operators are real, and preserve the enlarged reached space. A nonzero product of projected multiplier blocks lifts to a sequence of full labels \((m,k)\) with all the prescribed first-index joint values and last-index pairs, and steps in the finite lists of (HC4). In fact use HC3 with the additional horizontal Hermite tests and with coordinate selection of the specified last indices in each window. If a generic perturbation also of the last exponent is used, retain the **same indices** before and after that perturbation. In the analytic monomial coordinates this operation is a constant diagonal matrix, and (HC3) respects the last index exactly. It is only the unperturbed list that is a physical projection. The argument also works on any finite backward truncation for an arbitrary input as in AT3.

Choose a fixed exhaustive horizontal test word as in [TP](angle.md), selecting for each of its steps one last-angle shift for which the rational scattering coefficient is nonzero. Use the bounded preliminary shift argument there now in \(d\) variables. Explicitly, for every actual leading pair \((m,k)\) in the lexicographic order, shift by a bounded nonnegative combination of the \(d\) independent full top-shift vectors, reaching \((p,k')\), so that:

1. the preferred horizontal test starts off the exceptional sets of (TP2), with all finite horizontal diagonal lists needed for its backward calculation separated,
2. the finitely many rational transition coefficients in the preferred pattern specialize to nonzero values with all required triangular substitutions regular,
3. the norm of \(k'\) exceeds twice the sum of the largest possible last-index lengths in this fixed test, plus one.

The first two exclusions are finitely many nontrivial polynomial tests in the full variables. For the third exclude the finite set of integer last indices in a ball by a polynomial as well. A translate of a fixed sufficiently large interpolation box in the independent full shifts avoids their product. Project after every preliminary step to the joint values and sign-pair predicted by the leading exponent. This retains the leading monomial and raises neither the first order nor the order among last terms at the top first index beyond that monomial.

In the main test project also at every step to the prescribed sign-pair. At the final preferred full coefficient, the finite backward first-index calculation is exactly TP. The input has no terms of first order above \(p\), and through the relevant losses the only allowed input first index in the formal eigenbasis is \(p\), by the horizontal noncoincidences. At this index the other possible character \(-k'\) cannot reach the preferred output character by the size choice. The intervening prescribed pairs force the same choice of sign throughout the preferred contribution. Hence the output coefficient is the input top coefficient times the product of nonzero preferred coefficients. The test detects every vector of the indicated top label. In this argument the previous arbitrary representative of a joint eigenspace is not required to have a pure character.

The test ranks are bounded independently of the input. Indeed (TP2) applies to every matching horizontal lift and bounds its possible initial first labels uniformly after the bounded preliminary offset, and the possible last labels at the input are at most two. The finite backward windows of AT3 are also finite in the last variables, since each step has bounded last shift and these endpoints have prescribed pairs. The matching part of the deformed test matrix therefore factors through boundedly many full starting coordinates. Nontarget chains vanish using Hermite orders exceeding the finite pole bounds, with mismatched last indices discarded directly. Thus the rank bound survives specialization as in AT3. Taking ranges of adjoints yields bounded-rank real probe spaces \(U_{m,k}\) spanning each joint space. As in TP, use complex order flags for detection and take real forms of the tests themselves.

For every word \(W\) of \(l\) original marks with intervening joint projections, nonorthogonality of \(W U_{m,k}\) and \(U_{n,j}\) implies
\[
       \min_{A\in G^\pm}|n-c-A(m-c)|\le C(1+l),\qquad
       \min_{\pm}|j\pm k|\le C(1+l).
\]
The first estimate is the whole-test lift, and the second follows directly from the added character pairs and the finite supports.

### Grid

At each fixed joint value and sign-pair the geometry of the first-index graph is exactly R5. For this pair there are at most two labels over an integer first index, which only doubles the packing estimate. Every large-component first label lies within bounded distance of one of the two-planes (R8). The frequency estimate needed here is coercivity of the **lexicographic** top first labels. To verify it use (LC4) for the enlarged alphabet and the order bounds in (HC2). All directions \((\xi',\theta')\) in a small Euclidean ball about \((\xi,0)\) have a common Laurent denominator leader, since the determinant and all metric coefficients are independent of the last variables. The upper and reversed-word order estimates of LC3 hold throughout that ball with uniform constants. Each rational restriction has only finitely many numerator exponents with fixed denominator. Its lexicographic leader therefore occurs at some rationally independent scalar order arbitrarily close to \((\xi,0)\), by a small perturbation in the prescribed second direction. Convexity bounds this slope by \(C(1+\sqrt\lambda)\) as required.

Use the first-coordinate fold and height filtration of [R6](rational-four.md) in the four first indices, with a separate filtration at each joint tuple and sign-pair. The generators use words with all joint projections, so concatenating a mark sends layers into the prescribed bounded height range even across sign-pair changes. The small-component ranks, the remaining layer dimensions, and the first four grid displacements are exactly those in R6, with the factor of two just noted. The numerical frequency estimate for the first coordinate is still (HC2). Append the \(a\)-coordinate fold of \(k\) modulo negation to every layer. The second displacement inequality and finite inverse branches supply the remaining estimates. In a bounded cell there are uniformly boundedly many last-index pairs, so the first-coordinate counting applies there as well. This proves the orthonormal grid.

The low-energy compression and tail argument of HC8 implements this grid for the original reached space inside the enlarged one. Only the original mark and heat words are asserted to require the lower dimensions, by HC4. This proves HF. \(\square\)

## HC11. An intrinsic isometry rank test

Let \(G_X=\operatorname{Isom}_0(X)\), using the full analytic cover. Let \(c_1\) be the dimension of the degree-one Poisson center there, equivalently the dimension of the fixed subspace of the angular ambiguity group in [AX](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/action-extension.md). These are invariant linear forms on the actions in the **full** function field of the cover. They need not be invariant under the measured finite group \(D\).

**Theorem HR.** One always has
\[
                     \operatorname{rank}G_X-c_1\le d-s .         \tag{HC10}
\]
Equality is necessary and sufficient for geometric completion by isometries. If \(s=d-1\), it suffices that one Killing momentum be noncentral. In particular a **nonabelian connected isometry group** suffices for this codimension-one result. In dimension four with \(s=3\), either condition gives the sharp pair four and five with no assumption on how the recovered finite group acts on the Killing directions.

Indeed all Killing momenta are polynomial first integrals. The degree-one central integrals are linear momenta of Killing fields, central in the Killing algebra, so their infinitesimal directions lie in every maximal torus. Fix such a torus \(T_0\) of dimension \(r\). It commutes with the local \(s\)-phase torus, and acts on the free labelled locus by fixing the moment label. On a connected open patch of maximum combined rank the kernel Lie algebra of the product torus has constant dimension. It is a fixed subspace on this patch: it varies continuously in the Grassmannian and is rational for the product lattice since stabilizers are closed, leaving only countably many possibilities. Its projection into \(\operatorname{Lie} T_0\) is injective by the generic independence of the phase generators.

Every projected direction gives a Killing field tangent on the whole patch to the original phase tori. Its momentum commutes with every polynomial first integral there: on dense nonresonant orbits those first integrals are constant on the phase torus. The commutations extend by analyticity, proving centrality. Conversely every central Killing field is an angular generator on the patch by its linear action formula, hence occurs in this projected kernel. The combined orbit rank is exactly \(s+r-c_1\). The orbit is isotropic by Hamiltonian commutation, proving (HC10). If equality holds, a rational complement to the projected kernel integrates to a completing torus. Conversely any completing torus lies in some maximal one and forces equality. For \(s=d-1\) any noncentral Killing field lies in the Lie algebra of a maximal torus strictly larger than the central part. A nonabelian Lie algebra has such an element. This proves HR.

The theorem does not deduce a Killing field from global phase rank alone. The construction covers additional periodic base isometries, and also finite quotients on which those individual motions need not descend.

## HC12. A nonlinear completion by a second kinetic tensor

There is a related criterion using a compact Lagrangian torus of commuting motions on the cotangent bundle. It does not require a new base isometry. The extra assumptions below are differential and geometric. They do require more than abstract Liouville integrability, especially finite angular support and the vanishing of a quantum commutator.

Suppose that on a regular speed-cone neighborhood the \(s\) original phase motions extend to an analytic homogeneous Hamiltonian torus of dimension \(d\), locally free, with integral product angles and momenta \((I,J)\) in which \(H=I^t S I/2\) as before. Assume the measured marks are Laurent on these full tori with fixed finite character lists. Suppose there is a real analytic \(D\)-invariant quadratic kinetic tensor \(K\) on \(X\), nonnegative and satisfying on this chart
\[
                  K=\tfrac12 J^t B J,\qquad B>0,
\]
where the same letter denotes its Hamiltonian with the factor \(1/2\). Finally assume the ordinary-volume divergence operator \(D_K=-\operatorname{div}(K\,d)\), with \(K\) in this formula the contravariant tensor, commutes with \(L\). This can also be checked by vanishing of the Ricci commutator divergence in [J §9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-quantized.md); in particular the assumption holds on Einstein metrics. The commutator here is an identity of differential operators, with no spectral correspondence supplied.

**Theorem HK.** Under these assumptions the one-clock lower bounds hold in all dimensions, and the ordinary orthonormal grid upper bound holds for \(d\le4\). Thus the same sharp conclusions as HC apply in these dimensions.

**Proof.** Use \(H_\tau=H+\tau K\), \(L_\tau=L+\tau D_K\), \(\tau>0\), with leading kinetic matrix \(S_\tau=S\oplus\tau B\). The operators \(L,D_K\) admit a joint real orthonormal basis on all the finite reached energy spaces since \(D_K\) is symmetric, commutes with \(L\) and respects the finite isometry group. Their joint values \((\lambda,\gamma)\) satisfy \(0\le\gamma\le C\lambda\) by quadratic form comparison on the compact manifold.

Avoid the countably many positive \(\tau\) at which two distinct joint pairs have equal \(\lambda+\tau\gamma\). Thus a spectral projection for \(L_\tau\) is a joint projection, and a numerical projection of \(L\) is a sum of these on each finite spectrum. All original multiplications preserve the reached finite sums by assumption. The new projections preserve them too. Every \(L_\tau\)-window of radius \(R\) therefore has preparation cost \(O(1+R)\) using the new projections by (LC4) and refinement of the original paths.

The full-torus angular leading calculation in HC1 works for \(H_\tau\), whose twist has zero rational radical. To verify algebraicity without the Killing fields used there, use the kinetic double Poisson bracket for \(H_\tau\). On the full action-angle chart it takes Laurent families to Laurent families, since derivatives in both the moment and the angle variables preserve finite supports. Applied to positional probes it gives the actual deformed gradient cometric. Likewise the **original** gradient tuple and all its original pairings are Laurent by the bracket for \(H\). Thus the entries of both cometrics in these positional coordinates are algebraic by restriction to one regular projected torus, exactly what is needed for the leading coefficient argument. This includes algebraicity of the time jets for \(H_\tau\). The original angular density is \((\det g)^{-1/2}\) for the original cometric, with determinant exponent \(h\), now possibly in all \(d\) slots. The two operators therefore have triangular diagonal polynomials
\[
 \begin{split}
   Q(m)&=m^t S m-\tfrac12 h_I^t S m,\\
   Q_\tau(m,k)&=Q(m)+\tau\big(k^t Bk-\tfrac12 h_J^t Bk\big).
 \end{split}
\]
Here \(L_\tau\) uses the **original** volume, so a zero drift is not inferred even if \(S_\tau\) is invertible. Both polynomials share the rational center \(h/4\) by completing their squares.

Apply (HC2) to \(L_\tau\) by the preceding preparation statement and angular calculation. The full TS alphabet and TL lift now hold for \(L_\tau\). For a fixed original gradient multiplier the same propagation bound follows by its fixed expression in \(L\) and original measured multiplications. Powers of \(L\) are scalar on each new numerical space. A nonzero term in that expression thus has a nonzero refined path with the prescribed bounded number of multiplications. For an original numerical path refine every projection to joint ones and take a nonzero summand. In the formal lift retain both diagonal polynomial values. Indeed \(L\) commutes with \(L_\tau\) and is triangular, so the nonresonant generic \(L_\tau\) eigenseries diagonalizes \(L\) as well, by its leading monomial and the unique recursion at rationally nondegenerate twist. Thus the joint Hermite argument of [R4](rational-four.md) gives the original energies \(Q(m)\) on that same lift. The sizes of lifted labels are bounded using \(\lambda+\tau\gamma\asymp\lambda\).

The entire selector in HC4 now applies with the full scalar order used for \(L_\tau\), projecting first to the \(s\) original indices for energy testing. It uses only projections of \(L\) in the ideal calculations and the single original heat step in their implementation. For the upper bound apply [R1–R6](rational-four.md) instead to \(L_\tau\). The weighted density causes no change beyond the rational drift center. In the symbol descent the inhomogeneous transport uses the elliptic metric of \(H_\tau\), complete on the compact manifold; in the adjoint calculation the logarithmic derivatives use the fixed original volume. The grid so obtained diagonalizes \(L\) because each \(L_\tau\)-eigenspace lies in a single original energy space. Hence the upper implementations use ordinary heat. This proves HK. \(\square\)

### A four-dimensional example genuinely requiring the nonlinear option

Take the round \(S^4\subset\mathbb R^5\) and a complete nonconstant low spherical band including the five coordinate functions. The geodesic phase rank is one. A completing isometric torus would need dimension three, while commuting real skew matrices in five variables are simultaneously rotations in at most two orthogonal planes. Thus HC cannot be applied directly. The nonlinear completion has a concrete description.

Write \(L_{ij}=x_i p_j-x_j p_i\) using tangent momenta, and
\[
                   I_j^2=\sum_{1\le u<v\le j}L_{uv}^2
                  \quad(3\le j\le5),\qquad I_2=L_{12}.
\]
Take the positive square roots on the open locus on which all are nonzero for \(j\ge3\). Each normalized flow is rotation in the plane of the first \(j\) position and momentum projections, fixing the other coordinates. Indeed the momentum bivector in those coordinates is a simple bivector of norm \(I_j\) and is conserved by this rotation. Hence the period is \(2\pi\). The squared quantities commute because the \(j\)-th is invariant under every rotation in a smaller coordinate group. They are independent on an open set. For example take \(x=e_1\) and \(p_2,p_3,p_4,p_5\) all nonzero. At fixed \(x\) the momentum derivatives are triangular with nonzero diagonal.

The joint torus has finite angular support on every spherical polynomial. Apply the commuting rotations in decreasing order of coordinate-set size when evaluating nested momenta, or use separate finite support: holding all other angles fixed, each position is a linear combination of \(1,\sin\theta,\cos\theta\) for that single rotation. Thus the simultaneous Fourier support of each degree-\(N\) polynomial is contained in the degree-\(N\) box. The original Hamiltonian is \(I_5^2/2\). Use \(K=(I_2^2+I_3^2+I_4^2)/2\); its divergence operator is a positive sum of minus squares of rotation Killing fields, so commutes with the round Laplacian. This verifies HK with \(s=1,d=4\).

In comparison, for \(S^2\times\mathbb T^2\) with the product metric and a complete band containing the basic coordinate functions on both factors, \(s=3\). On the variable-speed cone the spherical speed and the two flat momenta have no common nonzero rational relation. The rank-three isometry torus has one transverse rotation in addition to the two central translations. Thus HR applies directly. Both examples give familiar sharp dimensions by other methods too. They distinguish the geometric inputs used here.

The geometric route does not identify an arbitrary additional first integral with a periodic isometric motion or turn an arbitrary Poisson-integrable family into commuting differential operators. The following argument removes the need for such a motion in the lower bound and in the upper bound with one remaining variable.

## HC13. Removing the completing torus for the one-clock lower theorem

We now drop the entire geometric completion hypothesis. Keep the original full gradient rank, analytic cover and finite spectral word assumptions including (LC4). The remaining phase variables can be local canonical coordinates, without periods or global Hamiltonians in those directions.

**Theorem GL.** For **every** regular geodesic phase rank \(s\le d\) under these assumptions, the directed lower bound with concentration is \(d\), and the reversible lower bound is \(d+1\), already at one ordinary heat clock with all words. In addition there is a finite horizontal shift alphabet lifting every nonzero numerical path simultaneously, with a linear frequency bound from every start. All constructions below prior to turning selectors into measured words are on the continuum.

### Canonical coordinates and the coefficient field

The \(s=d\) case is TO. Let \(a=d-s>0\). Choose a phase point where the projected \(s\) angular fields are independent. This is possible by the Jacobi argument in [AX2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/action-extension.md). Namely at a point of an isotropic torus split its angular Jacobi data into independent projected positions and pure verticals. The derivatives of the pure verticals are independent and perpendicular to those projected positions by the Wronskian. At a sufficiently small nonzero time the projected fields are independent, by dividing the formerly vertical columns by time. One can simultaneously take the position regular for a fixed full gradient tuple. All arguments are local at ordinary states with the fixed angular period convention.

Use the regular position coordinates \(b=(b_1,\ldots,b_d)\) from that gradient tuple. Their cometric, all original gradient expressions and the marks belong to a finite algebraic extension of \(\mathbb C(b)\), by [PH §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/horizontal.md) and [SY §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/symbols.md). The regular actions are algebraic over the canonical coordinates \((b,p_b)\) by the frequency and amplitude formula of [RA2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-PA.md). Their momentum derivative has rank \(s\) by the independent projected fields. Take a real affine change of position coordinates so a nonsingular minor is in the first \(s\) momentum components. On an angular section fix the first \(s\) positions to constants and call the remaining positions \(u\in\mathbb R^a\), with conjugate momenta \(J\). Solve for the first \(s\) momenta in terms of \(I,J,u\). The solution is algebraic by the invertible minor and the local algebraic inverse theorem (equivalently, the independent parameters form a transcendence basis on the section). Choose the fixed position constants generically so the finite algebraic data used on the section specialize there.

Translate the section by the phase torus with angles \(\theta\). The pullback of the tautological one-form is \(I\,d\theta+J\,du\): the action preserves it and the initial section has restriction \(J\,du\). Thus \((\theta,I;u,J)\) are analytic canonical coordinates with \(H=I^t S I/2\). Their projection to the position variables at fixed \(I,J\) is locally invertible near the selected section point by the chosen minor. A gradient expression is Laurent in \(z=\exp(i\theta)\), with coefficients algebraic in \((I,J,u)\). Indeed its finite time coefficients are obtained from the kinetic jets by Vandermonde inversion at the section, since the dense line separates its finitely many characters. This last assertion is needed for only finite sets at a time. Other position field elements are rational in \(z\) over algebraic coefficient germs.

### The rank of horizontal exponents and the transverse residues

Choose a rationally independent \(\xi=S v\) on the \(s\)-lattice. Take its leading valuation on the position field of the initial \(d\) independent gradient polynomials \(b_j\), over the **constant** scalar field, before specializing the parameters. Denote the rational rank of the group of leading exponents by \(r\le s\) and the residue transcendence degree by \(l\). The valuation calculation of LC gives \(r+l=d\): for the finite-transcendence-degree coefficient field \(K\) of the \(b_j\) of degree \(t\), the two inequalities are
\[
      r+l\le d,\qquad (s-r)+(t-l)\le t+s-d .
\]
Choose \(l\) algebraically independent residues \(\beta\). They come from position fractions of horizontal leading exponent zero and are algebraic functions of \((I,J,u)\), so their differentials are independent generically by separability. In all computations the leading coefficient and all its derivatives are taken before specialization. Lowering by positive \(\xi\)-loss is preserved under each differentiation, including the logarithmic angular derivatives.

For two residues the top coefficient of the zero positional Poisson bracket gives
\[
                              \{\beta,\beta'\}_{u,J}=0 .
\]
Thus their differentials in the \(2a\) transverse variables have rank at most \(a\). For a positional function of leading exponent \(m\) and coefficient \(c_m\ne0\), the same calculation gives
\[
        -i c_m\,m\cdot\partial_I\beta+\{\beta,c_m\}_{u,J}=0 .   \tag{GL1}
\]
There is also radial homogeneity \(I\cdot\partial_I\beta+J\cdot\partial_J\beta=0\). Indeed kinetic dilation preserves the position and reparametrizes time. In the chosen section construction it rescales the momenta \(I,J\) and leaves the initial \(u\) fixed. Any choice of phase origin cancels for an equal-exponent ratio.

A linear combination of residue differentials vanishing in the transverse variables is therefore a pure \(I\)-covector annihilating the span of all \(m\)'s by (GL1), and annihilating \(I\). If \(r<s\), that space of covectors has dimension at most \(s-r-1\) at a generic \(I\). This would give \(l\le a+s-r-1=d-r-1\), a contradiction. Thus \(r=s\). Equation (GL1) then makes the transverse differential rank exactly \(l=a\). In particular we have a full set of independent transverse residues, with no assumed polynomial first integral beyond the original center.

Choose the section variables so the \(u\)-derivatives of these \(a\) residues have full rank at the tested phase value. To justify this choice, the common transverse kernel of the \(a\) independent commuting differentials is a complex Lagrangian subspace. A Lagrangian graph \(\delta J=C\,\delta u\) complementary to it can be chosen with a real symmetric matrix \(C\) arbitrarily close to zero. Indeed the complementary graphs are a nonempty Zariski-open condition on symmetric matrices: Lagrangians complementary to a fixed Lagrangian form a dense open chart in the complex Lagrangian Grassmannian, so two such charts intersect. Equivalently use a symplectic basis adapted to the intersection of the two fixed Lagrangians. Real symmetric matrices near zero are Zariski dense.

Change the momentum chart to \(J'=J-Cu\), leaving \(u\) unchanged. This is canonical, preserves \(H\) and the Laurent structure, and keeps the position projection regular by choosing a small change and a generic test point near the original one. Use the new variables from now on, suppressing the prime. The homogeneity calculation was only needed before this change.

### The horizontal leading cometric

Take \(s\) gradient polynomials of independent leading exponents and \(a\) position fractions giving the chosen residues of exponent zero. Together call these \(d\) positional functions \(f_i\), with leading terms \(c_i z^{m_i}\), some \(m_i=0\). In the position chart \((\theta,u)\) at fixed \((I,J)\), normalize each row of their derivative matrix by dividing by \(c_i z^{m_i}\). The resulting leading matrix is
\[
                 D_0=(i m_i^t,\ c_i^{-1}\partial_u c_i)_i .
\]
It is invertible over the coefficient germs by construction. For the position gradient pairing of any two such functions its coefficient at the product exponent is
\[
                   -c_i c_j\,m_i^t S m_j .                     \tag{GL2}
\]
Indeed the bracket with the kinetic generator differentiates the second leading coefficient along \(S I\). In its positional bracket with the first function, all terms multiplying the original zero Poisson bracket cancel, **including the transverse brackets**. The derivative of \(m_j^t S I\) is the sole extra term. No higher-order terms occur. Hence inversion of the normalized matrix gives for the contravariant coefficient matrix of \(L\) the leading term
\[
                           S\oplus 0_a .                         \tag{GL3}
\]
All other terms strictly lower horizontal order. Though the auxiliary fractions may be complex, the actual position chart is real. Its contravariant matrix is rational in \(z\) over analytic germs in \(u\), by the derivative and Gram formulas using the original gradient coordinates, or the selected fractions.

Specialize to generic fixed \(I,J\), leaving an open real \(u\)-box as coefficient variables, shrinking it so all fixed nonzero leading denominators are units there. This specialization is possible by the preceding open rank tests and finitely many analytic nonvanishing conditions, including the leading numerator and denominator of the determinant of the real metric. The kinetic Laplacian has scalar diagonal
\[
            Q(m)=m^t S m-\tfrac12 h^t S m                       \tag{GL4}
\]
where \(h\) is the horizontal exponent of the angular cometric determinant. Indeed the divergence in \((\theta,u)\) uses the original Riemannian volume. The leading logarithmic derivative of the determinant may depend on \(u\) in its last slots, but the corresponding columns in (GL3) vanish. Thus the order-preserving coefficient has **no differential operation in \(u\)**. Every other coefficient strictly lowers the first order. The entries are rational in \(z\) over analytic germs in \(u\). Choose a common finite product of Laurent denominators, including the determinant numerator, so the localization is stable under all coordinate derivatives. All reached finite sums restrict injectively into it, by the differential word formulas and analytic continuation from an open projected chart.

All the preceding finite leading comparisons persist on an open horizontal direction ball about \(\xi\). The determinant and common denominator have one leading exponent there, and the leading Gram calculation and metric formula are unchanged. Thus the very same convex-profile proof of HC2 applies without a last-angle support assertion: order means the leading exponent in \(z\) with nonzero coefficient germ in \(u\). The triangle inequality for each order, the bounded reversed-word comparison, and the difference-of-support-functions convexity are unchanged. Every occurring slope of a numerical eigenvector obeys (GL4). Hence the label bound and square-root frequency propagation follow at every starting level. No assertion about a scalar coefficient per horizontal exponent is made.

## HC14. Finite scattering with differential-operator coefficients

Let \(\mathcal D\) be the positive first-loss monoid from the rational coefficients of \(L\) and the finitely many fixed gradient multipliers used below. In the series of the form \(z^x w(u)\), where \(x\) is a formal horizontal exponent and \(w\) is a coefficient germ, each entry of \(L\) at a fixed loss acts as a differential operator in \(u\) of order at most two and is polynomial in \(x\). Its zero-loss entry is the scalar (GL4). Thus there is a unique triangular family
\[
      F_x w=z^x\left(w+\sum_{0\ne b\in\mathcal D}
                                z^{-b} C_b(x) w\right),
                     \qquad L F_x w=Q(x)F_x w.                   \tag{GL5}
\]
Here \(C_b(x)\) is a finite-order differential operator in \(u\), with coefficients meromorphic germs there and rational in \(x\), with scalar denominators in \(x\). Indeed the triangular recursion divides only by the nonzero scalar \(Q(x-b)-Q(x)\). For a multiplier \(f\) of top first shift \(t\), triangular elimination gives
\[
                M_f F_x=\sum_{v\in t-\mathcal D}
                                         F_{x+v} A_{f,v}(x) .   \tag{GL6}
\]
The same coefficient description applies to each \(A_{f,v}\). The order of composition in this identity matters. No commutation of the differential coefficients is used.

**Lemma GS.** The list of nonzero differential coefficients in (GL6) is finite.

Fix a nonzero coefficient at \(v\), of differential order at most \(N\). We need inputs detecting this operator, since it might annihilate a single preferred coefficient function. From HC13 choose \(a\) ratios \(g_i/h_i\) of positional gradient polynomials of equal horizontal exponents whose leading coefficient ratios \(\beta_i(u)\) have independent differentials. Put \(H_*=\prod_i h_i\). All of
\[
                       H_*,\qquad G_i=g_i\!\prod_{l\ne i} h_l
\]
are gradient polynomials of the same horizontal leading exponent \(b_*\). Their leading coefficients are \(c_*(u)\) and \(c_*(u)\beta_i(u)\).

Multiply any monomial in the \(s\) independent horizontal leading polynomials by products of \(N\) of these additional polynomials. Their common leading index is \(m=N b_*+\sum k_i t_i\), and the corresponding linear span of top coefficients includes
\[
                c_*(u)^N\prod_i c_i(u)^{k_i}
                                 P(\beta_1(u),\ldots,\beta_a(u))
\]
for every polynomial \(P\) of degree at most \(N\), where \(c_i\) are the independent-shift leaders. At a generic coefficient point these span every \(N\)-jet: the prefactor is a unit there and the \(\beta_i\)'s are local coordinates in the complexified variables. Included complex linear combinations are legitimate for the complexified numerical block test. Choose the point so the specialized differential operator is nonzero there off a proper algebraic subset of \(m\), possible by nonvanishing over the coefficient field. Enlarge \(\mathcal D\) once by all the shifts of these fixed multipliers before doing the calculation. The support of a power then introduces no new generators.

Project to the numerical energy \(Q(m)\). Each selected top coefficient is unchanged by triangularity with scalar diagonal. Exclude also the finitely many first-energy coincidences and rational denominators through loss \(t-v\) on input and output. The input truncation now equals (GL5) at that top coefficient. After multiplication by \(f\) and projection to \(Q(m+v)\), the coefficient there is exactly the differential operator \(A_{f,v}(m)\) applied to the chosen input coefficient. This follows by interpolation at both actual and formal diagonal energies as in TS. Some input gives a nonzero result by the jet argument above.

The resulting actual numerical block satisfies the square-root difference bound of HC13, uniform in \(v,N\). For this fixed proposed shift let the independent monoid run to infinity on generic rays. The fixed translation \(N b_*\) does not affect the limiting inequality \(|p^t S v|\le C_f\sqrt{p^t S p}\) on the fixed open positivity subcone. Thus \(S v\) is uniformly bounded as in TS, whence the \(\xi\)-loss is bounded. This proves GS.

**Lemma GT.** The finite shifts of GS lift every nonzero numerical path of length \(j\) with first indices of size \(O(1+\sqrt{\lambda_0}+j)\), where \(\lambda_0\) is its starting energy.

Close the path by a preparation and reversed preparation using (LC4) and the frequency bound. In the finite loss windows of [TL](angle.md), keep one space of coefficient germs per index. Use a common generic perturbation of the horizontal exponents and the same high-order interpolation in numerical energies. The triangular changes of basis and their inverses are finite matrices of differential operators of finite order on these windows, rational in the perturbation parameter with scalar denominators. In particular every product of the finitely many fixed transition and endpoint matrices has a finite pole bound, since differentiating in \(u\) never differentiates a scalar denominator in the perturbation. The diagonal interpolating polynomials are scalar in these coordinates and commute with the differential factors. Taking their zeros at unwanted values of order greater than the pole bound makes all nonmatching terms vanish at zero. The nonzero coefficient of the final constant therefore forces a matching path, as in AT2. The identical positive-loss bound gives the claimed size estimate. The calculation is an identity of differential operators on germs, or one may apply the finite products to the initial constant germ before taking the parameter limit.

## HC15. The missing \(d-s\) column coordinates

Use a generic coefficient point \(u_0\) where the nonzero leaders needed in GS are units and the \(\beta_i\) have independent differentials. Refine the horizontal leading exponent by taking, in its analytic coefficient at \(u_0\), the first Taylor multi-index, minimizing a positive rationally independent scalar weight close to \((1,\ldots,1)\). The coefficients of the gradient polynomials are analytic there. The coefficients of all finite spectral sums are analytic there too by choosing \(u_0\) off the leading denominators of the common localized ring. Each Taylor weight bound allows only finitely many terms. This defines an additive leading exponent on nonzero products; distinct exponents imply linear independence. A projection to the energy of the horizontal top exponent retains its entire coefficient and hence the refined exponent.

We can choose \(d\) gradient multipliers with independent refined exponents in \(\mathbb Z^s\oplus\mathbb Z^a\). First take the \(s\) horizontal basis polynomials of GS with top coefficients nonzero at \(u_0\). They have refined exponents \((t_i,0)\). Next use linear combinations of \(H_*,G_i\) from GS. After subtracting multiples of \(H_*\) and inverting the matrix of differentials of \(\beta\) at \(u_0\), obtain leading coefficients
\[
                  c_*(u)\big(u_j-u_{0j}+O(|u-u_0|^2)\big)
                                \qquad (1\le j\le a).
\]
These give \((b_*,e_j)\) since the Taylor order puts every first-degree monomial ahead of all higher total degrees. This construction may use complex linear combinations. Each is a sum of actual real differential words with complex coefficients. The complexified column dimension equals the original real dimension. All tests of energy values remain real, and one may choose real spanning columns and orthogonalize over the reals after the dimension count.

Now HC4 applies with the horizontal shifts of GS–GT. The preferred energy at each projection is (GL4). Its projection preserves the entire top coefficient germ, including its Taylor exponent. For the implementation of each auxiliary multiplier include all displacements in the bounded original differential expressions. After a successful prefix, (AT3) bounds all numerical possibilities through the next elementary block; GT is applied to the whole expanded partial product. Thus the ideal computations with \(d\) independent refined block shifts give \(\gtrsim m^d\) independent columns at cost \(O(m)\). Only the first \(s\) blocks are needed for the selector. The fixed-prefix comparison, isotropic-coset interpolation and power encoding of HC4 work without any transverse indices in the equations. They give a selector of length \(O(1+\sqrt M)\) on \(V_M\). The same directed alternating and reversible nested packing arguments prove GL. \(\square\)

The lower theorem still assumes the geodesic and spectral hypotheses. In particular, the proof does not derive them from an arbitrary one-clock realization.

## HC16. Horizontal quantum operators without a hidden circle

The remaining analytic variables can also give the missing grid coordinate in codimension one. We continue with the hypotheses of GL alone.

**Theorem GU.** Suppose \(s=d-1\) and \(d\le4\). There is a real orthonormal reached eigenbasis with a bounded-occupancy \(d\)-coordinate grid on which all original measured multiplications have bounded displacement. Thus the sharp dimensions in the complete-band implementation class are \(d\) directed with concentration and \(d+1\) reversible, including the case \(d=4,\ s=3\). In particular no continuous symmetry other than the recovered geodesic phases is required.

We first justify the analogues of HP and HQ for arbitrary \(a=d-s\). Throughout the following proof, polynomials in the formal exponents are in the **first \(s\) variables only**. Write \(D_u\) for the algebra of finite-order differential operators in \(u\) with meromorphic germ coefficients, complexified as needed. This algebra and its scalar extensions by rational function fields used here have no zero divisors: take principal symbols over the coefficient field and multiply their nonzero polynomials in the derivative variables. The shifts in (GL5)–(GL6) are now horizontal. The finite alphabet \(\Omega_f\) consists of the nonzero operator coefficients, finite by GS.

**Poles.** All denominators of the entries of (GL5) are scalar products of affine energy differences, with the possibility of cancellations. Call a pole a hyperplane on which at least one scalar coefficient of an operator has a pole. The pole conclusions of HP continue to hold. We give the noncommutative details.

In a finite horizontal window the diagonal entries of \(L\) are scalar and the strictly triangular entries are in \(D_u\). At the generic point of a resonant hyperplane the primary projection at a selected diagonal value is obtained by scalar polynomial interpolation with sufficiently high vanishing orders. Indeed the product of the scalar diagonal factors, including multiplicities, annihilates the triangular operator by its filtration. On the selected summand one can normalize the triangular columns to have identity matrix on all resonant rows. This basis over the right module is unique: a vector in the primary space that is zero on every resonant row would have first nonzero row at a different scalar eigenvalue, impossible. The normalized columns restrict compatibly to smaller truncations.

At a null resonance the repeated minimum-loss proof of HC5 now uses compositions of translated nonzero differential operators over the hyperplane's rational coefficient field. The composition remains nonzero by the symbol argument. The extracting row for the last target index following a top multiplier has only scalar energy denominators in its recursion, all nonzero generically on the hyperplane by exactly the orthogonality test of HC5. The polynomial annihilator with the finitely many \(\Omega_f\) shifts therefore kills this repeated minimum-loss term, a contradiction since the top coefficient of the multiplier is nonzero. The resonant nilpotent part is zero, so the compatible primary lifting argument excludes the pole itself.

At a non-null pole the eigenseries has at most simple poles and the residue is
\[
                              F_{x-b} C(x),                      \tag{GU1}
\]
where \(C(x)\) is a nonzero differential operator on the **right**. This follows by the triangular recursion because only the loss \(b\) can resonate at the generic point and no descent from \(x-b\) resonates again there. In the top-coefficient test of TJ and HC5 the surviving factor for a chosen \(w\in\Omega_f\) is, up to scalar energy differences, \(A_{f,w}(x-b)C(x)\). The first operator specializes without poles and is nonzero except for finitely many such hyperplanes, since at least one of its coefficients is nonzero rationally in \(x\) over the germ field. The second is nonzero by hypothesis. Their product is nonzero without cancellation, even though they need not commute. This proves the same reflection law as HP in the quotient \(\mathbb R^s/\ker S\). In particular all but finitely many pole normals \(S b\) belong to finitely many lines: each induced reflection has a prescribed one-dimensional minus space on the nondegenerate quotient.

**Differential realization.** Every polynomial in HQ again gives a real analytic symmetric commuting operator \(R_p\), now acting in the formal basis by
\[
                              R_p F_x=F_x\,p(x).                 \tag{GU2}
\]
For the left factor in R1 use the exhaustive first-shift pattern. Its scattering coefficients are products in \(D_u\) over rational exponents. The product of the preferred operators is nonzero, and the additional scalar interpolation mask separates it at a generic real parameter, using its nonzero leading differential coefficient. All other first patterns are treated as in R1.

In R2, the candidate coefficient \(R_b(x)\) at each horizontal loss is a differential operator of finite order, by the finite recursive calculation there. The cancellation uses (GU1) on the right and the already established identity for \(F_{x-b}\) to earlier losses. Thus the scalar poles cancel coefficient by coefficient whenever the same test \(p(x)=p(x-b)\) holds. After cancellation the coefficients are polynomial in \(x\). For the order induction count the sum of the polynomial degree in \(x\) and the derivative order in \(u\). In the commutator the top terms of total order \(\deg p+2\) cancel since their commutative principal symbols multiply. A derivative striking a coefficient instead of the test germ lowers this total order, as does taking the difference under a fixed exponent shift. The current unknown is multiplied by the scalar degree-one difference \(Q(x-b)-Q(x)\), so its total order is at most \(\deg p\). This proves finite order in all \(d\) spatial variables.

Left division from the highest symbols in R3 gives rational coefficients in \(z\) over the germ field in \(u\). The projected chart is open by HC13, and the word operators in the left-division identity are global analytic differential operators. Thus the very same meromorphic symbol division and geodesic transport remove all real singularities on the compact cover and give invariance under \(D\). The transpose has leading multiplier \(p(2c-x)\) with \(c=h/4\), since the zero-loss coefficient is scalar and involves no differentiation in \(u\). Transposition of the other terms stays strictly lowering, including derivatives acting on their \(u\)-coefficients and the logarithmic derivatives of the density. The first-loss argument in R3 proves symmetry. Commutation follows from the formal diagonal identities and analytic continuation.

In particular use all the finitely many polynomials in HC6. The joint eigenspaces on the reached finite sums are then defined without choosing any extra periodic variables. Each first-index candidate \(m\) satisfies the same scalar joint polynomial tests as in HC6. In a common open ball of order directions about \(\xi\) the additional operators retain their leading values since their coefficients are rational in \(z\) with finitely many fixed numerator and denominator supports. Thus HC13 gives the same coercivity on actually attained leading indices as before.

## HC17. Uniformly many perturbation coefficients

Two estimates are needed for the order filtration. Fix a generic real perturbation direction \(v\) such that \(b^t S v\ne0\) for every nonzero horizontal integer \(b\), possible by (TS1). At every index \(m\) write the perturbed eigenseries as \(F_{m+\epsilon v}\). We strip off the common formal factor \(z^{\epsilon v}\) in monomial coordinates throughout. A coefficient is called regular if it has no negative powers of \(\epsilon\).

**Lemma GB.** There is an integer \(B\ge0\) independent of the index and depth of truncation such that all entries of the triangular eigenseries basis and its inverse have pole order at most \(B\) in \(\epsilon\).

For the columns, each pole is simple and all pole normals lie in finitely many lines by HC16. Distinct non-null losses yield distinct affine hyperplanes. In fact if \(S b'=t S b\), then \(q(b')=t^2 q(b)\), so coincidence requires \(t=1\), hence equality by (TS1). At most one hyperplane per normal line contains any given point. The number of lines therefore bounds the pole order after restriction to a transverse parameter, including at an intersection. The same estimate holds at the dual points \(2c-m\).

For the inverse use the angular density from the original Laplacian, formally
\[
                \rho=z^{-2c}\sum_e \rho_e(u) z^{-e},
                                      \qquad \rho_0\ne0 .
\]
Take one local branch of the square root of its leading coefficient. Enlarge the drop monoid by the finitely many necessary generators if needed. For a series \(f=\sum_n z^{n+\epsilon v} f_n(u)\), supported in a finite union of descending translates, define
\[
   \ell_m f=
       \rho_0^{-1}\sum_{d',e}
          C_{d'}(2c-m-\epsilon v)^{\mathsf t}
                               \big(\rho_e f_{m+d'+e}\big),
                          \qquad C_0=1 .                        \tag{GU3}
\]
Here \({}^{\mathsf t}\) is the ordinary bilinear differential transpose in \(u\) only. The sum contributing to a fixed row is finite. This is the constant-coefficient pairing against the dual eigenseries followed by integration by parts in \(u\).

Explicitly pair the \(z\)-constant coefficient of \(\rho F_{2c-m-\epsilon v}h\, f\) in \(u\) with \(h\) arbitrary, moving the derivatives on \(h\) to the other side. One may take compactly supported smooth test functions in a coefficient chart for the finitely many terms in any one row calculation. Equivalently the bilinear transpose is an algebraic operation on differential operators. The divergence identity for \(L\) makes this pairing symmetric under moving \(L\) between the two series, since angular derivatives have zero constant coefficient on a product with integral total exponents. Therefore
\[
        \big(Q(n+\epsilon v)-Q(m+\epsilon v)\big)
                                \ell_m F_{n+\epsilon v}=0 .
\]
The scalar is nonzero over the perturbation field when \(m\ne n\). At \(m=n\) only the three leading entries contribute, giving the identity on the germ. Thus (GU3) is exactly the inverse row. Neither the transpose nor the scalar density coefficients increase the order of a pole in \(\epsilon\). This proves GB.

Fix a coefficient point \(u_0\) where the finitely many leading analytic denominators are units, and work with complex analytic germs there. One can take a point avoiding any further countable list of nonzero meromorphic denominators from the calculations. All entries of (GL5), (GU3) and the scattering coefficients at the specified integer indices have expansions with analytic germ coefficients there. In particular the uniform pole bound concerns perturbation order only, with no bound on the differential orders of inverse rows at increasing depth.

### Regular lifts of joint eigenvectors

Let \(p_j\) denote the first-index polynomials of the finite joint family of HC16 including \(p_1=Q\), let \(D_j\) be their differential operators, and let
\[
                  \mathcal M_\alpha=\{m\in\mathbb Z^s:
                                  p_j(m)=\alpha_j\ \forall j\}.
\]
For \(s\le3\), HC6 makes these sets of uniformly bounded size except possibly at a **fixed finite list of numerical energies**. Include the latter among the low exceptions. For every other joint space define a lift of an eigenvector \(\psi\) to be a family \(w_m(\epsilon,u)\), \(m\in\mathcal M_\alpha\), of formal Laurent series in \(\epsilon\) with analytic germ coefficients such that
\[
             \Psi(\epsilon)=\sum_{m\in\mathcal M_\alpha}
                                  F_{m+\epsilon v} w_m(\epsilon,u)
                                                                    \tag{GU4}
\]
is regular coefficientwise and specializes, after removing the common formal factor, to the monomial expansion of \(\psi\).

Such lifts always exist. Decompose the unperturbed monomial coefficients of \(\psi\) in the perturbed triangular basis by (GU3), retaining only indices in \(\mathcal M_\alpha\). In any finite horizontal loss window this is the cluster projection for a generic scalar linear combination of the \(D_j\) with exponents perturbed, selecting the unperturbed tuple \(\alpha\). Choose the combination to separate the finite diagonal tuples in that window. The resolvent of the triangular combination, off its scalar diagonal values, is the finite triangular inverse with differential-operator entries. It is a finite sum in the strictly lowering part with scalar resolvent denominators. Hence a contour integral around the selected cluster is regular at zero in each entry. At generic perturbation it is the claimed diagonal selector by (GU2). Its specialization fixes the truncated \(\psi\), a genuine eigenvector for that combination. Every row can be verified in such a window. In using finite windows take a finite union of descending translates containing the input supports and truncate below any desired scalar weight. Omitted lower terms cannot return to a retained coefficient. If the selected tuple is absent the corresponding projection is zero.

Conversely any lift must satisfy \(w_m=\ell_m\Psi(\epsilon)\). Thus every \(w_m\) has order at least \(-B\) by GB. Dropping its powers above \(B\) leaves regularity and the specialization in (GU4) unchanged by the column bound in GB. In particular for every joint vector we can work with just the finite tuple
\[
                 \big(w_{m,j}(u)\big)_{m\in\mathcal M_\alpha,\
                                                  -B\le j\le B}.  \tag{GU5}
\]
We do not choose a canonical representative of this tuple when defining the filtration.

## HC18. Orthogonal layers from the existence of a lift

Assume \(a=1\). For each nonexceptional reached real joint eigenspace \(H_\alpha\), let \(V_{\alpha,l}\) consist of vectors admitting **some** lift (GU5) whose entire tuple vanishes at \(u_0\) to order at least \(l\). These are real linear spaces. The coefficients of lifts may be complex. They form a decreasing filtration starting at the whole space for \(l=0\). Its dimension loss at each step is at most
\[
                         2(2B+1)|\mathcal M_\alpha|.             \tag{GU6}
\]
Indeed on the space of admissible tuples with the stipulated vanishing, passing to the next step imposes just their next complex Taylor coefficient per entry. Taking images under specialization cannot increase this codimension. The filtration eventually becomes zero. If a vector belongs to every term, each of its fixed monomial coefficients in (GU4) vanishes to arbitrarily high order. For a fixed output index the expression uses only finitely many differential operators of finite order applied to finitely many germs. That coefficient is analytic, hence zero. The restriction is injective and \(H_\alpha\) is finite dimensional.

**Locality.** Let \(b_f\) bound the differential orders in \(u\) of the finitely many nonzero \(A_{f,w}(x)\) in GS. Their Laurent expansions under the generic perturbation do not increase this differential order. A mark block \(P_\beta M_f\) from \(\alpha\) to \(\beta\) maps \(V_{\alpha,l}\) into \(V_{\beta,\max(0,l-b_f)}\) when both spaces are nonexceptional. Take the indicated lift (GU4), multiply by \(f\), then retain the perturbed-basis indices in \(\mathcal M_\beta\). The resulting tuple is
\[
         w'_n=\sum_{\substack{m\in\mathcal M_\alpha\\n-m\in\Omega_f}}
                            A_{f,n-m}(m+\epsilon v) w_m ,
                            \qquad n\in\mathcal M_\beta .        \tag{GU7}
\]

This is a lift of the actual projected output. Indeed \(f\Psi(\epsilon)\) is regular, and in every finite horizontal window the index selection is the analytic cluster projector of HC17. Its specialization on the expansion of \(f\psi\) agrees with the actual joint projection by the finite joint spectral decomposition and scalar triangularity. Enlarge the support windows by the finitely many relevant translates for the multiplication; all lower terms remain strictly lowering for the subsequent projections. Thus the output is regular in the monomial coordinates. Equation (GU3) implies the lower bound \(-B\) on the orders of the coefficients (GU7), even if individual summands have worse orders. All their \(u\)-germs have lost at most \(b_f\) vanishing orders, since every Laurent coefficient in the finite sum is obtained by operators of at most this order with analytic germ coefficients. Truncating at \(B\) gives the required lift, proving locality.

Choose real orthonormal bases of \(V_{\alpha,l}\ominus V_{\alpha,l+1}\). Nonzero mark entries have bounded displacement in \(l\) by the mapping property and its adjoint for a real mark. Exceptional low energies have arbitrary fixed bases, say at \(l=0\). They have only finitely many neighboring energies by the square-root propagation in HC13, so these choices add only a fixed displacement cost.

For the first \(s\) coordinates choose one attained representative per joint value, using the invariant fold in HC6 after centering. A nonzero mark block has a lift with the prescribed joint values, size \(O(1+\sqrt\lambda)\) at the corresponding levels, and an allowed first shift. Indeed the proof of GT works with the extra joint Hermite conditions as in HC6. The deformed matrices have differential-operator entries with scalar diagonal factors, which alone are used in interpolation. Thus the representative coordinates move by bounded amounts as in HC6, including at an affine exceptional line. Appending \(l\) gives the grid. Its cell occupancy is bounded by finite inverse branches of the fold, uniqueness of the joint tuple at an attained first index, and the uniform bound (GU6). This proves GU. \(\square\)

## HC19. Completing all but one direction

There is a mixed version with both compact and local transverse variables.

**Theorem HM.** Suppose \(s\le3\) and the rank of the connected isometry group on the cover minus the dimension \(c_1\) of its central Killing momenta is at least \(d-s-1\). Then the two sharp placement conclusions hold. There is no normalization condition on the recovered finite group. In dimension four this covers every \(s\ge3\) by GU and R4, the case \(s=2\) with one noncentral Killing direction, and \(s=1\) with two additional torus directions. In the latter case \(c_1=0\) since a linear action in phase dimension one would make the entire positive kinetic energy a square of a single linear momentum.

Take \(t=d-s-1\) independent isometry directions modulo the regular phase by the proof of HR, choosing a rational subtorus of a maximal torus. The case \(t=0\) is GU. Denote the added generators by \(Y_i\), and use their compact angular variables \(y=\exp(i\varphi)\) with momenta \(K\). The combined regular isotropic torus has dimension \(s+t=d-1\). There is one remaining canonical pair \(u,J\), with no period requirement.

**Algebraicity needed for adding a torus.** The isometric translates of the measured and gradient expressions need not initially be known to preserve the reached finite spectra. Nevertheless each such translate lies in an algebraic extension of the positional field of a full-rank gradient tuple. Here are the details. Any fixed finite list of translates has uniformly finite trigonometric geodesic signals, since the maps are isometries. Use all initial velocities near a generic one at a fixed position. Taylor coefficients at time zero are polynomial in the velocity. The generic joint frequencies and amplitudes are algebraic there by the Hankel and Vandermonde formulas. Take the fixed rational relations among the analytic frequency germs, and introduce the corresponding independent torus phases as in [PH §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/horizontal.md). For a dense set of velocities the actual time line is dense in that torus. The image for all these velocities and phases is contained in the compact position image by continuity. Since the position image has dimension at most \(d\), this algebraic parametrization also has rank at most \(d\).

Thus any \(d+1\) components satisfy a nontrivial polynomial identity, by separability of algebraic functions of the velocities and rational torus parameters. It holds on an open position patch by the short exponential inverse, hence throughout by analyticity. In particular adjoining finitely many fixed translates to \(d\) independent positional coordinates adds only algebraic elements. The functions \(Y_i b_j\) are finite linear combinations of such translates, since a full upstairs finite spectral space is finite dimensional and stable under isometries. Consequently the additional momenta \(K_i\) and the cometric of \(H+\tfrac12|K|^2\) have algebraic coefficients in the same positional field.

**The leading chart.** Apply the canonical chart construction of HC13 with the combined torus and kinetic symbol \(H+\tfrac12|K|^2\), whose generic time line is dense. Independence of the projected angular fields somewhere follows by the same isotropic Jacobi argument for this positive metric. The augmented actions are algebraic by the preceding paragraph. Each original gradient expression has fixed finite Laurent support on the combined torus: it has the original horizontal support and a finite last-character list by the upstairs isometry action. The coefficient calculation by the new generic time line is algebraic, since its initial jets use the just-verified algebraic kinetic coefficients. Use a lexicographic angular order, first \(\xi\)-weight in \(m\), then a rationally independent weight in the new \(k\)-lattice. HC13's rank and residue argument works for this ordered group without alteration: the group distinguishes all monomials, the rational-rank inequalities are unchanged, and the residue Poisson equations concern just the remaining pair \(u,J\). It yields \(d-1\) independent combined shifts and one nonconstant transverse coefficient ratio, with nonzero derivative in \(u\) after the small transverse shear. This shear leaves the added torus fields unchanged.

Compute the gradient pairing instead with the original Hamiltonian at (GL2). Its matrix on the combined actions is \(S\oplus0_t\), so the leading cometric on all position variables is \(S\oplus0_t\oplus0\). Because the last compact variables act by genuine isometries, the entire original cometric in this chart is independent of \(\varphi\). Hence every strictly lowering term shifts only the **first** indices. The scalar leading polynomial is (GL4), independent of \(k\) and the transverse germ.

**Mixed scattering.** Work at indeterminate first indices \(x\) and last indices \(\eta\). The recursion (GL5) is now in one last character as in (HC3), with differential-operator coefficients in \(u\). Its denominators still involve only scalar energy differences in \(x\). For the shift bound choose the largest last shift \(\nu\) among the nonzero operators at a proposed first shift \(w\). For a coefficient of order \(N\) use the transverse jet test in GS with \(N\) factors of common **combined** leading exponent, and arbitrary monoid products of the \(d-1\) combined leading polynomials. Through the needed bounded first losses all distinct first energies are separated for generic monoid indices. Other input characters at the top first index are strictly lower than the chosen last index. As in HC3 these cannot contribute to the requested \((w,\nu)\) output because no larger last shift exists at \(w\). The desired differential operator is detected by the transverse jet interpolation. This gives the same uniform first-shift bound by the original LF estimate. In these coordinates the coefficient germs for scalar-order convexity are meromorphic functions of \(u\), and the denominator support is independent of \(\eta\); thus HC13's argument for original LF applies. Each last-shift set is already finite.

GT, the bounded-start argument of HC8 and the saturation theorem HS now hold in this mixed chart. In a finite horizontal window keep also the finitely many possible last indices at each stage. All triangular changes preserve last indices, and their entries in the remaining variable are differential operators. Hermite interpolation uses scalar diagonal values, and the resolvent proof for an analytic cluster projector is the finite strictly triangular inverse described in HC17. In particular a fixed character selection works at every stage. Regularity at zero is coefficientwise in the transverse variable. The resulting annihilating polynomial on the angular chart is an actual analytic identity on the cover, proving finite spectral support as in HC9. Enlarge to the \(T\)-rotated letters. Their finite differential words and the new linear preparation bound are available by HS. Their additional gradient expressions are still Laurent on the combined torus by the canonical double bracket. Thus we may use the mixed calculation throughout the enlarged space, where last-character projections are available.

**Coarse operators and the remaining filtration.** The mixed version of HP, HQ and HC16 follows by the same two separate devices. In the null test retain a selected top last shift, with a nonzero top coefficient germ. In the non-null test retain a nonzero last-character operator after separating the horizontal energies. Over the residue field of the horizontal hyperplane with independent \(\eta\), compositions of these differential operators are nonzero. In the denominator word of R1 select the largest cumulative last shift on the preferred first pattern, just as in HC5. The preferred product is nonzero by the same differential-operator argument. The degree count in HC16 now uses the sum of the degrees in \(x,\eta\) and the derivative order in \(u\). The resulting HQ commuting operators again have no last-character shifts. They preserve the enlarged finite spectral sums by invariant descent. Use (HC5) for the joint values \(\alpha\).

Specify a last sign-pair \(\{\pm k\}\) as well. The uniform column and inverse bound GB applies simultaneously for both characters. In the recursion and transpose identities the possible scalar denominators depend only on the first indices. Meromorphic specialization in the last variables introduces no new denominators. In (GU3) the dual last index is \(-k\), since the density is independent of the last angles and the transposition pairs opposite characters. Hence the same finite number \(B\) works for every \(k\).

For a nonexceptional real joint vector supported in \(\{\pm k\}\), require lifts with the prescribed vanishing order in (GU5) separately on **both** characters. The estimates of HC18 now have at most twice the real codimension in (GU6). In (GU7) include the shift \(\nu\) from the incoming character to the outgoing one. The transverse order losses are uniformly bounded since there are finitely many operator entries and their differential order does not increase on specializing the last indices. The low-energy exceptions cost a fixed finite number of additional slots and jumps, since each finite spectral space has finite last-character support. Thus the \(s\) first coordinates from HC6, the last-character lattice folded modulo negation in \(t\) coordinates, and the single order coordinate of HC18 give \(s+t+1=d\) coordinates with bounded displacement and occupancy. The implementations on the original alphabet follow as in HC8. This proves HM. \(\square\)

## HC20. A spectral criterion for being at most one phase short

A direct consequence of the horizontal calculation HC13 is
\[
   \#\{\lambda\le R^2:\lambda\ \text{reached}\}\le C(1+R)^s,
   \qquad
   \max_{\lambda\le R^2}\dim H_\lambda^{\rm reached}
                                 \ \gtrsim\ R^{d-s}\quad(R\gg1). \tag{HC11}
\]
In fact the first statement follows by counting integer horizontal labels of norm \(O(1+R)\) in (GL4). The total dimension through \(R^2\) is \(\gtrsim R^d\), either by the finite quotient Weyl law or from the independent gradient monomials and the upper frequency propagation already proved. This yields the second statement. In particular bounded reached multiplicities imply \(s=d\), and the weaker condition of maximum multiplicity \(o(R^2)\) forces \(s\ge d-1\). In dimension four this weaker condition already suffices for the sharp grid by GU and R4. In terms of the ordinary Laplace energy this is a sublinear bound on multiplicities. There is no arithmetic genericity requirement.

If the coefficient span of \(S\) over the rationals has dimension \(b\), the distinct-energy bound improves to \(O((1+R)^{\min(s,2b)})\) by splitting its entries over a rational basis. The individual rational quadratic parts of (GL4) have one common denominator and absolute values \(O(1+R^2)\). No identification of multiplicities with the number of first-index representatives is used. In particular at phase rank one the entire reached spectrum lies in a single scalar quadratic progression in integers. This is a necessary restriction without a claim of metric rigidity from that progression.
