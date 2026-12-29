# AN. Review of the polynomial Gram formula and the symplectic reduction

**Verdict.** [AG4, AG5 and AG6](audit_gd.md) pass, including the singular-orbit case. The calculations require the full cotangent flow before restriction to the unit shell. The lifted torus of AG6 can have greater dimension than the orbit closure. Section 5 below gives a reduction on a finite cover of the actual orbit torus, at the price of retaining a commuting compact rotation in the constant generator. Section 6 separates the compulsory radial shear and sharpens the general bound on the individual growth powers. These statements concern each fixed orbit closure. They do not assert uniform conjugacy on a family of such closures.

## 1. The denominator and its derivatives

Take the analytic cover, invariant functions \(\mathcal W\), denominator \(A\), and fixed state \(w\) of AG Sections 6–7. The scalar recurrence for each gradient expression and its differentiated versions give exponential-polynomial state jets at \(w\). The crucial use of the least nontrivial homogeneous order \(j\) is valid even when the projected orbit stays in the zero locus of \(A\). By definition every lower state jet vanishes for all real times. Taking \(j\) time derivatives preserves these vanishing identities. Pulling back by the inverse time map at an individual target proves the lower-jet vanishing there for \(B=A\circ\pi\), \(Z^j B\) and \((Ah)\circ\pi\). Here \(Z\) is the kinetic generator. At order \(j\) only the first derivative of the flow enters the pullback, so contracting by the \(j\)-fold Poisson pairing commutes with the pullback. Base indices in the first tensor force pure momentum derivatives in the second. The term of \(Z^j B\) containing \(j\) derivatives of \(A\) is the evaluation of its \(j\)-th differential on \(j\) copies of \(g^{-1}p\). Every other term vanishes at the selected base point for all momenta. Thus the contraction is exactly
\[
                    j!\,|\nabla^j A|^2(\pi G^t w).
\]
The sign is positive with the pairing indicated in AG. At order zero this is the square of the value. Substituting \(Ah\) in the first slot multiplies the result by \(h(\pi G^t w)\). The two quantities are bounded exponential polynomials with imaginary exponents, hence trigonometric polynomials. This gives the nonzero trigonometric scalar denominator used later. No division by a vanishing point value is needed.

For the algebraic division in AG4 let \(P\) be the homogeneous degree-\(j\) Taylor term, absorbing the Taylor factorial into the linear functional recovering the denominator. In the multiplication matrix on degree-\(l\) forms, the rows indexed by \(\alpha+\beta\) and columns by \(\beta'\) have entries \(P_{\alpha+\beta-\beta'}\), with negative indices omitted. Once the coefficients higher than \(\alpha\) in lexicographic order are set to zero this is triangular with diagonal \(P_\alpha\). In the quotient by the ideal of these maximal minors, powers of all \(P_\alpha\) therefore vanish, by descending induction. A single power of their ideal vanishes by finite generation and the pigeonhole principle. The contracted denominator belongs to this ideal after substitution and multiplication by the given exponential-polynomial coefficients. Each minor times the identity is obtained by its adjugate applied to the corresponding row selection. This proves the asserted left inverse after multiplication by a power of the trigonometric denominator. The argument uses polynomials over a commutative coefficient ring, so zeros of the denominator on the real trajectory cause no failure of the cleared identity.

For the contour step fix a phase \(z\). The denominator restricted to \(ze^{iu\omega}\) is not identically zero since real translates fill the torus densely. Choose a small circle avoiding its zeros and the common local holomorphic time radius. This radius applies also to a long-time state derivative, since one writes \(G^{T+u}=G^u\circ G^T\) and uses the short analytic flow around the real target. The long-time derivative factors may be large but are constants with respect to \(u\). Uniformity of their sizes is unnecessary. On the circle one can divide the identity and apply the Cauchy integral for the actual holomorphic jet. Expanding \((T+u)^r\) gives the precise coefficients in AG4. Comparison at unbounded returns into the open set where the denominator is nonzero identifies first the leading coefficient, then successively the others, with the original rational expressions. The local extensions agree by continuity on the dense nonzero locus. Closure of the rational graph gives semialgebraicity for Laurent-polynomial data. With analytic phase data the same proof yields analytic coefficients, without requiring semialgebraicity.

## 2. The polynomial metric identity of AG5

The map from momentum states to positions at times zero and \(\epsilon\) has invertible differential near the unit bundle for a uniform small \(\epsilon>0\). Hence its pullback of the product metric is positive definite and analytic. For the jet Gram determinant of AG8, the selected functions realize the invariant pair \((0,g)\) at every time with positive determinant by maximality of the chosen rank and the invariant jet spanning property. The coefficients of the fitted linear combination must be held fixed when differentiating at the initial state. The fitted first differential is zero at the target, so all terms with a second derivative of the flow drop out of the Hessian chain rule. This proves AG8. The positive times of the Gram determinant are dense since the determinant is nonnegative real analytic and nontrivial on this orbit. Continuity proves the identity elsewhere.

Use the actual orbit torus of AG3 together with the finitely many jet phases. Its joint closure is a compact connected torus. A denominator which is a product of the Gram determinants at times zero and \(\epsilon\) does not vanish identically, since each factor is nonzero on a dense open time set. The analytic variant of the contour argument just proved now gives the exact polynomial metric identity
\[
     M(t)=P(z_t,t),\qquad M(t)=(d_wG^t)^*g'_{G^tw},
                            \qquad z_t=e^{it\omega}.
\]
The positive definite form \(g'\) is on the full cotangent bundle near the orbit. If a polynomial \(U(z,u)\) with continuous coefficients on the phase torus vanishes at every \((z_t,t)\), division by its top power and unbounded positive returns to each phase eliminate the top coefficient. Iteration proves \(U=0\). In particular the real symmetry of \(P\) holds everywhere. Symplectic volume preservation makes \(\det M(t)\) a positive function of the target state alone with a fixed basis factor. Thus \(\det P(z,u)\) is independent of \(u\) and bounded away from zero. The inertia of \(P\) is constant on the connected parameter space, so \(P\) is positive definite everywhere. Its inverse is polynomial in \(u\) by the cofactor formula. This step would fail for a nonvolume-preserving arbitrary cocycle.

## 3. Independent linear algebra verification of AG9

Fix the initial space \(E=T_w(T^*X)\) and its symplectic matrix \(\Omega\). Write \(D_t=d_wG^t\). The equalities
\[
 \begin{split}
       M(t+s)&=D_t^\top ((G^s)^*g')_{G^tw}D_t,\\
       M(t)&=D_t^\top g'_{G^tw}D_t,\qquad
                \Omega=D_t^\top\Omega_{G^tw}D_t
 \end{split}
\]
show that at \((z_t,t)\) the endomorphisms
\[
        P(z,u)^{-1}P(zz_s,u+s),\qquad P(z,u)^{-1}\Omega
\]
are simultaneously similar to the target tuple of AG5. The trace of each finite word is therefore a continuous function of \(z_t\) only. The polynomial identity argument extends this to all \((z,u)\). At \(z=1\) and arbitrary \(u=r\) the tuple has the same word traces as at zero, including transposes in the respective metric-orthonormal frames because the operators are symmetric or skew.

Here is a self-contained justification of the simultaneous orthogonal similarity step. In these two real orthonormal frames let \(\rho_1,\rho_2\) be evaluation of real noncommuting star polynomials on a finite tuple including its transposes. Equality of all word traces implies equality of \(\operatorname{tr}(\rho_i(f)^*\rho_i(f))\). Thus the kernels coincide. On complexifying, the common image algebra of paired evaluations is a unital star algebra on the direct sum of the two complex spaces. It acts by orthogonal direct sums of irreducibles since orthogonal complements of invariant subspaces are invariant. For each equivalence class the projection to the sum of its copies lies in the algebra. Indeed it commutes with the commutant by Schur's lemma. In finite dimension bicommutation here is immediate. Take as many copies of the space as its dimension, put its basis vectors into one column, and project onto the space obtained by applying the same algebra element to the whole column. This projection has entries in the commutant. An operator commuting with that commutant preserves this range, hence agrees with an algebra element on the basis column. This proves the bicommutation assertion. Equal traces of the class projections on the two original spaces give equal multiplicities of each irreducible. There is thus an invertible complex intertwiner \(U+iV\) with real \(U,V\). Since the determinant of \(U+tV\) is nonzero at \(t=i\), some real choice is invertible. This real intertwiner also intertwines the transpose tuple. Its positive polar factor commutes with the source tuple, so its orthogonal polar factor is an intertwiner as well.

Going back to the original metrics, the isometry \(Y_r\) from \(P(1,r)\) to \(P(1,0)\) thus gives
\[
        Y_r^\top\Omega Y_r=\Omega,\qquad
             Y_r^\top M(s)Y_r=P(z_s,r+s).
\]
This orientation follows by multiplying the endomorphism intertwinings by the source form on the left. For fixed \(r\) the set of all isometries between those two positive definite forms is compact, and the closed constraints for all shifts are finitely consistent. Thus the same \(Y_r\) works for every \(s\). Applying polynomial uniqueness in \(s\) now gives
\[
                  Y_r^\top P(z,u)Y_r=P(z,u+r)
                              \qquad (z,u)\in T\times\mathbb R.
\]
The set of pairs is a closed subgroup with surjective real projection. The Lie algebra projection must be nonzero since a second-countable Lie group has only countably many connected components. Differentiation gives \(\mathcal L_A P=\partial_uP\), \(\mathcal L_A(B)=A^\top B+BA\), for a symplectic Lie algebra element \(A\). On the complex generalized eigenspaces only eigenvalues of opposite sign can have a nonzero symplectic pairing, by moving powers of \(A-\lambda I\) across the form. Hence the real semisimple and nilpotent parts are separately symplectic Lie algebra elements. The derivation on symmetric forms has their respective semisimple and nilpotent derivations as its additive Jordan decomposition. As \(P\) is polynomial in \(u\), some fixed power of \(\mathcal L_A\) kills it. The semisimple part therefore kills it, giving
\[
                         P(z,u)=e^{uN^\top}P(z,0)e^{uN}
\]
for the nilpotent part \(N\). This proves AG5, including both time directions.

There is in fact **one unique nilpotent** for the norm comparison of AG5. If \(N,N'\) work, then \(e^{tN}e^{-tN'}\) is uniformly bounded by testing against \(e^{-tN'}v\). It is polynomial in \(t\), hence the identity by evaluation at zero. Differentiation gives \(N=N'\). This argument uses comparison for every \(v\) with the same constants, which AG5 supplies. It also shows that the generator is independent of the particular metric \(g'\) or the two-position construction, because all smooth norms on a compact orbit closure are uniformly equivalent.


## 4. Recovering actual frames in AG6

Put \(R_t=D_t e^{-tN}\). Its norm and inverse norm are bounded uniformly in time and it is symplectic. For each target state in the orbit closure the chosen two nearby base points have stabilizer \(D_*\) equal to the common state stabilizer. This persists on a neighborhood inside that closure, since every element of \(D_*\) still fixes the states and the finitely many other elements are excluded by continuity. Parallel transport from the chosen base point to nearby points of its fixed submanifold intertwines the stabilizer actions. The space of invariant jets is therefore identified in one analytic frame. Finite spectral sums approximate the required invariant jets to any fixed order by spectral truncation, so at the chosen point a finite list gives a basis. This persists nearby and analytic inversion yields the stated coefficient functions.

Prescribing the homogeneous part \(p\) and killing all lower jets makes the right side of AG12 exactly \(p(B_i R_tu)\), without higher derivatives of the flow. Its time-polynomial coefficients are analytic in the joint phase torus locally. The absolute left-side bound for all unit input vectors also bounds the coefficient tensor by polarization. Taking unbounded returns to every phase of the open patch successively removes every positive time power there. Thus the recovered invariant tensor list is genuinely analytic as a function of phase.

For a surjective map \(A\), equality of the invariant lists for \(A,A'\) means that every vector is in the kernel of at least one \(A'-\delta A\). A finite union of proper real linear subspaces cannot cover the space. Hence \(A'=\delta A\) for one fixed group element. The differential of the list map on surjections is injective. For a vector with trivial effective stabilizer the linear factors in the orbit polynomial evaluated at a generic covector have distinct roots, apart from repetitions from the ineffective kernel. Differentiating the product and inspecting the poles of its logarithmic derivative forces zero variation in every generic covector pairing. Thus the invariant list detects the full variation at this vector. Apply this to the dense open set of inputs whose images under \(A\) have trivial effective stabilizer. A linear variation zero on that set is zero.

The two recovered maps \(B_i R\) may initially have separate ambiguities \(\delta_i\). Their pulled-back covector spaces are Lagrangian, since each \(B_i\) is projection after a symplectic flow. They are complementary by the full-rank two-position differential. Their Poisson cross pairing is therefore nondegenerate. The simultaneous actions of \((\delta_1,\delta_2)\) and \((\delta_1,\delta_1)\) preserve it by the symplectic frame identity and equivariance respectively. These facts force the same tangent action at the second point, giving a single group element on the cotangent-state frame.

Finally the compact graph closure with all stabilizer translates has one free finite orbit in each fiber, after passing to the effective action. Its quotient is compact and continuously bijective onto the Hausdorff phase torus. This gives a finite cover. The local frame branches are analytic because the tensor map has injective differential in all matrix variables, so one can use an invertible square minor and the continuous branch. The component through the initial frame is an analytic connected torus covering, and the lifted one-parameter trajectory is dense since each character raised to a fixed positive power descends. The cocycle identity follows first along this dense subgroup and then by continuity. Thus AG6 is valid. No assertion about a single frame varying over neighboring orbit tori is needed.

## 5. Reduction on a finite cover of the actual orbit torus

**Theorem AN1.** Let \(K\) be the actual orbit torus, \(T\) the torus in AG6 and \(q:T\to K\) its phase projection, with initial state taken as the identity. A connected finite cover \(\widehat K\to K\) carries an analytic symplectic frame \(F\) in which the full variational cocycle is the constant group
\[
                              e^{t(B+N)} .
\]
Here \(N\) is the unique nilpotent from Section 3 and \(B\) is a real semisimple symplectic Lie algebra element with imaginary spectrum, commuting with \(N\). The finite cover can be chosen to have degree a power of two, with exponent at most \(\dim K\). In particular extra irrational rotations need not enlarge the phase dimension if a compact factor is retained in the generator.

**Proof.** The map \(q\) is a continuous homomorphism because it agrees with the dense translation parameter on one-parameter subgroups. It is surjective by compactness and the definition of the orbit torus. For \(h\in H=\ker q\), put \(C_h(z)=R(z)^{-1}R(zh)\), where \(R\) is the AG6 frame. Its cocycle law gives
\[
                C_h(zz_t)=e^{tN} C_h(z)e^{-tN}.
\]
The left side is bounded and the right side polynomial in \(t\). Hence both are constant in \(t\). By density \(C_h(z)\) is independent of \(z\), commutes with \(N\), and defines a compact symplectic representation \(C:H\to{\rm Sp}(E)\). In particular \(R(zh)=R(z)C_h\).

We give a convenient direct reduction first, without the degree estimate. The connected subtorus \(H^0\) is a direct factor of \(T\) by a lattice basis for its saturated integral lattice. Choose a complementary torus \(T_1\). Its projection to \(K\) is a connected finite cover. Splitting the phase velocity into its \(T_1\) and \(H^0\) parts writes \(z_t=x_t h_t\). The restriction of \(R\) to \(T_1\) then gives the constant group \(C_{h_t}e^{tN}\). The infinitesimal generator of \(C_{h_t}\) is symplectic, semisimple with imaginary spectrum by averaging a positive metric on \(E\), and commutes with \(N\).

To reduce the degree, write \(H_1=\ker(T_1\to K)\), finite abelian of rank at most \(\dim K\) in its minimal number of cyclic generators, by the elementary divisor theorem on lattices. Write \(H_2=2H_1\) in additive group notation. The representation \(C|_{H_2}\) extends to a compact symplectic representation \(\widetilde C\) of \(T_1\) commuting with \(N\) and the previous compact one-parameter group. Indeed decompose \(E_{\mathbb C}\) into simultaneous complex characters of \(H_1\). The real characters are trivial on \(H_2\). Every other character occurs with its complex conjugate. On one member of each pair extend its restricted character to \(T_1\), taking the conjugate extension on the other. For this extension, put \(H_2\) into diagonal finite cyclic coordinates of the ambient torus by integral changes of basis, and extend the integral character exponents individually. The resulting complex scalar actions on the character spaces preserve the real structure. The complex symplectic form pairs only inverse \(H_1\)-characters, so the new actions are symplectic. They commute with \(N\) and the previous rotations as those preserve every original character space.

The frame \(F(x)=R(x)\widetilde C(x)^{-1}\) on \(T_1\) is invariant under \(H_2\), so descends to \(\widehat K=T_1/H_2\). In this frame the constant factor is \(\widetilde C(x_t) C_{h_t}e^{tN}\), the product of commuting terms as required. The covering degree is \(|H_1/2H_1|\le2^{\dim K}\). This proves the theorem. \(\square\)

## 6. The radial shear and the other Jordan blocks

**Theorem AN2.** In the canonical horizontal-vertical Jacobi splitting at a unit initial state \(w=(x,v)\), write \(E_{\rm rad}\) for \(\operatorname{span}\{(v,0),(0,v)\}\) and \(E_{\rm nor}=v^\perp\oplus v^\perp\). The unique \(N\) is block diagonal for this symplectic direct sum and on the radial plane is exactly
\[
                      N(v,0)=0,\qquad N(0,v)=(v,0).
\]
The growth power of any Jacobi datum is therefore at most \(\max(1,2d-3)\). If the actual orbit torus has dimension \(s\), the power is also at most \(2(d-s)+1\), and all growth is at most linear for \(s=d\).

**Proof.** The full Jacobi equations preserve the radial and normal spaces along the trajectory. Reflection of the normal coordinates commutes with the differential when the corresponding target reflection is used. The reflections are isometries in the Sasaki metric, so conjugating \(N\) by the source reflection gives another nilpotent satisfying the same norm comparison. Uniqueness forces commutation and proves block diagonality. On the radial plane the Jacobi equation is \(a''=0\) in the parallel velocity frame. Uniqueness on that block gives the indicated shear. The normal dimension is \(2d-2\), proving the first bound by nilpotency.

The tangent space of the actual orbit torus is an isotropic \(s\)-plane in \(\ker N\), since the differential of translation on the compact embedded torus is bounded. It contains \((v,0)\) and therefore its normal part has dimension \(s-1\). For any isotropic \(s\)-plane \(U\subset\ker N\), one has \(N E\subset U^\Omega\) by the symplectic identity, and \(N\) descends to a nilpotent on the quotient \(U^\Omega/U\) of dimension \(2(d-s)\). Hence \(N^{2(d-s)+1}E\subset U\) and one further application kills it. This proves the second bound, including the Lagrangian case. The radial shear already forces power one on the full bundle. \(\square\)

For the normal block in dimension two this gives linear growth even for a trajectory wholly inside the singular set. In dimension four the full-bundle upper power is at most five, and at most three on an orbit closure of dimension three. These are upper bounds from the symplectic splitting. They are not examples attaining those powers.
