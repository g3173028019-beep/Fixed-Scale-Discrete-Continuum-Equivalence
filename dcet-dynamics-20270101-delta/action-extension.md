# The full polynomial central algebra in effective actions

Use the regular action pieces, Euclidean action normalization and homogeneous spaces \(\mathcal C_m\) of [AA](action-algebra.md). Include \(\mathcal C_0=\mathbb R\). Thus an element is a global smooth homogeneous polynomial in cotangent momenta, invariant under the kinetic flow, with Hamiltonian field tangent to the generic angular tori. Work on a connected regular action chart. Write \(I\in\mathbb R^s\) for the actions. The character rows \(m_i\) span and have \(\sum_i m_i m_i^\mathsf T=1\). All references to derivatives in action coordinates use the Euclidean normalization.

**Theorems AX and AF.** There exist a constant real linear subspace \(E\subseteq\mathbb R^s\) and a finite group \(W\le O(E)\) such that the restriction map gives an isomorphism of graded algebras
\[
           \bigoplus_{m\ge0}\mathcal C_m
                  \ \simeq\ \mathbb R[J]^W,
                  \qquad J=P_E I .                              \tag{AX1}
\]
Here \(P_E\) is orthogonal projection. The effective space \(E\) is the span of the gradients of all the restricted functions at a generic point. In particular every such integral is an ordinary homogeneous polynomial of its own degree in the actions. No prior full-rank quadratic form is required.

In the geodesic setting **\(E=\mathbb R^s\)**. All action coordinates, including directions in the kernel of the geodesic Hessian, are integral over the polynomial center. The quadratic element \(|I|^2/2\) has full-rank Hessian in those coordinates. The action differentials are uniformly bounded on the regular pieces. The valuation proof in AX2–AX6 first uses the effective span to clarify where independence is needed. AX7 supplies that independence directly.

These spaces are the homogeneous parts of the Poisson center of all polynomial first integrals. Indeed, by [AS4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_singular.md) and [PA §1](phase-growth.md), on a dense open set the joint kernel of the differentials of polynomial first integrals is exactly the angular distribution. Hence commuting with them is equivalent to tangency of the Hamiltonian field there, with extension by continuity on regular charts. Those results also already supply independence of \(s\) central differentials, so readers using AS4 may take \(E=\mathbb R^s\) from the start and omit AX7. The new issue is polynomiality in the actions and integrality of the actions themselves, stronger than recovery by fractions at regular points.

The proof combines the frequency-pencil calculation with a valuation argument. The point is that adjoining the angular derivatives produces a finite orthogonal group. Any ramification threatening a pole of an action derivative would have to be a real reflection, which is incompatible with the required order of the pole.

## AX2. Local algebraicity and the effective subspace

Write \(A\) for the complexified algebra in (AX1) viewed on the chart, \(F=\operatorname{Frac} A\). The following facts make this notation legitimate.

**Analyticity and restriction to one fiber.** Polynomial first integrals are real analytic here. Indeed the metric is analytic by [AQ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md). For a homogeneous integral of degree \(m\), fix a point \(x_*\) and use the covector \(p_0(x)\) carrying a nearby \(x\) to \(x_*\) at time one along the short geodesic. It depends analytically on \(x\). At \((x,p_0(x))\), the momentum derivatives of the integral through order \(m\) are computed by the chain rule from the order-\(m\) jet of its coefficient tensors at \(x_*\) and the analytic flow. They are therefore analytic in \(x\). The finite Taylor formula in each fiber gives the assertion. In particular restriction to any phase open set is injective.

After moving a little along a regular geodesic, we may assume that \(p\mapsto I(x,p)\) at a fixed basepoint has rank \(s\). Here is the argument. The independent torus fields along that geodesic give Jacobi fields by projection since they commute with the flow. They are isotropic in the symplectic space of initial data. Take a basis with a first part having independent position projections at zero and a second part spanning the kernel of position projection. The initial covariant derivatives of the second part are independent by uniqueness of the Jacobi equation, and perpendicular to all initial positions by isotropy. At small nonzero time, dividing the second part by time therefore gives a list of independent positions. By the moment identity \(dI_j=\iota_{U_j}(-d\vartheta)\) the position rank is the momentum-derivative rank of the actions. One may simultaneously choose a regular base chart with the gradient coordinates independent. All the conditions are open, and the latter patch is dense.

By [AA4](action-algebra.md) the action map is Nash there. Holding \(x\) fixed, a local Nash section in the momentum variables expresses each member of \(A\) as a Nash function of \(I\) since it is a polynomial on that fixed cotangent fiber. In particular that fiber alone gives an injective restriction of \(A\) to \(\mathbb C[p_1,\ldots,p_d]\). It follows that \(F\) is finitely generated over \(\mathbb C\). Indeed a transcendence basis for \(F\) extends to one for \(\mathbb C(p)\). The degree of every finite algebraic subextension over the first basis is bounded by the degree after adjoining the remaining independent variables, hence by one common finite bound. We may choose finitely many homogeneous real generators for the field by including the constituent functions of the relevant fractions.

**A constant effective space.** Let \(f_1,\ldots,f_t\) be a transcendence basis from the homogeneous real elements, \(t=\operatorname{trdeg}F\). Their gradients in \(I\) have rank \(t\) generically by algebraic independence in the algebraic function field over \(\mathbb C(I)\). Every other gradient lies in their span by separability. On a small constant-rank box all functions in \(A\) are locally functions of this tuple. More is true: all components of every \(\nabla f_j\) are algebraic over \(F\), because each projection \(m_i\cdot\nabla f_j\) satisfies the monic equation [AA2](action-algebra.md) with coefficients in \(A\). For degree one use the same pencil proof [AA7](action-algebra.md): the resulting homogeneous degree-zero first integrals are constants since a function of the base alone invariant under all geodesics is constant.

Shrink to avoid the denominators and discriminants of the finitely many separable equations for these gradient components. Thus the components are locally functions of the \(f_j\) too. Each Hessian \(\nabla^2 f_j\) kills the common tangent space of their levels. By symmetry its entire image lies in the current span of the gradients. Differentiating the gradient-frame columns therefore stays in their own span in **every** direction. The span is a constant plane \(E\), by the linear ordinary differential equation on each segment. Analyticity propagates independence of the complementary variables. Use orthonormal coordinates \(J_1,\ldots,J_t\) on \(E\) and restrict to a smaller open box as necessary. We have reduced to \(t\) independent variables, with all the character rows now restricted to \(E\), still forming a spanning family.

## AX3. The derivative extension is finite and orthogonal

Let \(L\) be the field obtained from \(F\) by adjoining the components of all action gradients in the \(J\) coordinates, and let \(B\) be the integral closure of \(A\) in \(L\). Derivatives of the selected transcendence basis suffice by separability, so \(L/F\) is finite. It is Galois: it is the splitting field of the finitely many monic frequency polynomials of the selected \(f_j\). All gradients of members of \(A\) have components in \(B\), by the same argument and spanning. Partial derivatives \(\partial_i=\partial/\partial J_i\) preserve the field \(L\), by differentiating a minimal polynomial over \(F\). Partial derivatives of \(F\) already take values in \(L\), by the quotient rule.

Each automorphism \(\sigma\) of \(L/F\) acts on these gradients by a common constant real orthogonal matrix \(R_\sigma\). To see this use the joint polynomial
\[
                   \prod_a
                   \left(z-\sum_{j=1}^t u_j\,m_a\cdot\nabla f_j\right)
\]
in indeterminates \(z,u_j\). Its coefficients are in \(F\) by the finite-pencil version of [AA7](action-algebra.md). Alternatively raise each \(f_j\) to a positive integer power to make all degrees equal. Apply (AA2) to arbitrary real linear combinations and interpolate. Undo the nonzero scalar factors in the gradients of the powers, which are in \(F\). Unique factorization makes \(\sigma\) permute the joint rows. In matrix notation, if \(M\) has the projected character rows and \(D\) consists of the \(t\) independent gradient columns, then \(M\sigma(D)=P M D\) with \(P\) a permutation matrix. Thus \(\sigma(D)=R_\sigma D\) with \(R_\sigma=M^\mathsf T P M\), since \(M^\mathsf T M=1\). Orthogonality follows by taking the Gram matrix on both sides, and the same rule on every gradient follows by the differential chain rule over \(F\).

By Euler's formula \(D^\mathsf T J=(\deg(f_j)f_j)_j\). Thus
\[
            J\in L^t,\qquad \sigma(J)=R_\sigma J .                \tag{AX2}
\]
The matrix action is faithful since \(L\) is generated by the gradients. The set of these matrices is a finite orthogonal group \(W\), with reversal of multiplication if one uses pullback conventions. At this point the entries of \(J\) are in the field; their integrality has not yet been assumed.

## AX4. Which valuations suffice?

We give details because \(A\) has not been assumed finitely generated or integrally closed. Restrict to a base coordinate box and let \(M_0\) be the subfield of complex meromorphic germs generated over \(\mathbb C\) by the finitely many polynomial coefficients of a homogeneous field-generating list from AX2. Then
\[
                 F\subset M_0(p),\qquad A=F\cap M_0[p].         \tag{AX3}
\]
For the inclusion from left to right of the ring identity, every member of \(A\) is polynomial in \(p\) over the field of all base meromorphic germs. A member of \(M_0(p)\) polynomial over that larger field is already polynomial over \(M_0\), by polynomial division or linear coefficient comparison.

Conversely take a fraction \(P/Q\in F\), \(P,Q\in A\), polynomial in the generic momenta of degree at most \(n\). Over any basepoint where \(Q\) is not the zero polynomial on the fiber, multiplication by \(Q\) on polynomials of degree at most \(n\) is injective. Solvability of \(Q R=P\) in that space holds by vanishing of the augmented minors, first generically on the original box and then everywhere by real analyticity of the global coefficient tensors. One can take the exterior product of the multiplication columns with \(P\), in degrees through \(\max(n+\deg Q,\deg P)\), to express the vanishing independently of chart. Thus \(R\) is analytic in the base wherever \(Q\) is a nonzero fiber polynomial, a dense open set.

At a remaining basepoint take a fixed time and a small product box of covectors whose geodesics at that time end over the dense open set. Pull back the regular expression for \(R\). On nearby good basepoints this equals the initial polynomial on the whole box, since both \(P,Q\) are geodesic invariants and the nonzero-denominator directions there are dense. Interpolate in the box at fixed determining momenta for degree \(n\). This extends all coefficients analytically across the original basepoint and gives the global geodesic first integral by density. Tangency of its Hamiltonian field follows on regular charts by the quotient rule and continuity. All homogeneous parts separately have both properties: the kinetic field has the usual degree shift and the torus distribution on the slit bundle is preserved by radial dilation. The latter follows from the rescaling of the same observed trajectories and their local phase coordinates, or from homogeneity of the \(I_j\). Thus the fraction belongs to \(A\), proving (AX3).

**Finite character and residues.** Restrict the orders at irreducible polynomials of \(M_0[p]\) to \(F\), discard trivial restrictions and normalize the others to value group \(\mathbb Z\). Let \(\mathcal V\) denote the resulting distinct valuations. By (AX3), \(A\) is the intersection of their valuation rings. Each nonzero field element has nonzero order at only finitely many of them. Every residue field has transcendence degree \(t-1\) over \(\mathbb C\). Indeed if \(d=\dim X,\ b=\operatorname{trdeg}_{\mathbb C}M_0\), the ambient polynomial-divisor residue field has transcendence degree \(b+d-1\). The residue extension over that of \(F\) has transcendence degree at most \(b+d-t\): residues independent over the smaller residue field lift to elements independent over \(F\), by dividing a relation by a coefficient of least value. The reverse inequality follows since independent residues together with a uniformizer lift to an independent list in \(F\).

Call \(v\in\mathcal V\) essential if some \(g\in F^*\) has negative order there and nowhere else in \(\mathcal V\). The essential valuations alone test membership in \(A\). In fact given a nonmember, take a nonempty inclusion-minimal pole set among field elements with poles confined to its finite pole set. Let \(g\) realize this minimal set. For every \(a\in A\setminus\{0\}\) the ratios \(v(a)/(-v(g))\) must be identical on the set. Otherwise multiplying a power of \(g\) by a power of \(a\) cancels at some but not all of the poles, by choosing the rational exponent ratio between two different ratios. Proportionality on \(A\) gives proportionality on \(F\), impossible for distinct normalized valuations. The minimal set is therefore a singleton.

At an essential valuation \(v\) one has \(\mathcal O_v=A_{\mathfrak p}\), \(\mathfrak p=\{a\in A:v(a)>0\}\). Indeed write a \(v\)-integral element as \(a/b\) with \(a,b\in A\), and let \(g\) have the lone pole of order \(k\) at \(v\). Multiply numerator and denominator by \(b^{k-1}g^{v(b)}\). The new denominator has value zero, the numerator nonnegative order, and both are in \(A\) by the intersection description. In particular
\[
                   \partial_i\mathcal O_v\subseteq\mathcal O_w
                                                               \tag{AX4}
\]
for every extension \(w\) to \(L\), since the gradients of members of \(A\) are integral. Also \(B\) is exactly the intersection of all those extended valuation rings. For this last assertion, an element integral in all extensions has its Galois conjugates integral there too. The symmetric coefficients of its orbit polynomial belong to \(F\) and are integral at all essential valuations, hence lie in \(A\). The other inclusion is immediate.

## AX5. The ramification test

**Lemma.** At every extension \(w\) of an essential valuation \(v\), all the action derivatives preserve \(\mathcal O_w\).

Normalize \(w\) to value group \(\mathbb Z\), so its restriction is \(e v\). Choose \(r\in F\) with \(v(r)=1\), and \(y_2,\ldots,y_t\in\mathcal O_v\) lifting a residue transcendence basis. The extensions of residue fields are finite over \(\mathbb C(\bar y)\): \(F\) is finite over \(\mathbb C(r,y)\) and \(L/F\) is finite. Here finiteness of the residue extension follows by lifting independent residue vectors and reducing a linear relation after dividing by a least-value coefficient.

We record the local series argument explicitly. In the complete discretely valued field at \(w\), lift its residue field \(\kappa\) over \(\mathbb C(y)\) by lifting a primitive element of the finite separable extension by its minimal polynomial. The derivative is a unit, so ordinary successive correction to higher valuation gives the unique root with the specified residue. The same construction for the smaller residue field is compatible by uniqueness. Expansion in a uniformizer now identifies the completed field with \(\kappa((\tau))\) by successive subtraction of leading terms, and the completion of \(F\) uses series in \(r\) over its own lifted residue field. After extending coefficients to an algebraic closure, take the \(e\)-th root of the unit \(r/\tau^e\) by the same correction. Then we may use a new parameter \(u\) with \(r=u^e\) by an invertible formal change of parameter of order one.

Let \(\delta_r,\delta_j\) be coordinate derivatives for \(r,y_2,\ldots,y_t\). On \(L\) they agree with the formal derivatives \(e^{-1}u^{1-e}\partial_u\) and coefficientwise differentiation in \(y_j\), by uniqueness of extension across separable algebraic fields. Consequently, for \(g\ne0\),
\[
 w(\delta_j g)\ge w(g)\ (j>1),\qquad
 w(\delta_r g)\ge w(g)-e ,
\]
with equality in the last inequality if \(w(g)\ne0\). Also \(u\mapsto\zeta u\) with \(\zeta\) primitive of order \(e\) fixes \(F\) and preserves the image of \(L\) by normality. Its restriction is of order \(e\) since \(L\) contains an element of value one. This automorphism \(\sigma\) acts trivially on residues.

Write \(w\) of a vector for the minimum of its component orders. Put \(a=w(\nabla r)\ge0\) by (AX4). The identity
\[
           \nabla g=(\delta_r g)\nabla r+
                      \sum_{j>1}(\delta_jg)\nabla y_j           \tag{AX5}
\]
implies the claim if \(a\ge e-1\), since on units the leading constant term has zero \(u\)-derivative. Suppose instead \(a<e-1\). Then \(e\ge2\). Whenever \(w(g)\ne0\) the normal term strictly dominates the tangential terms and
\[
                       w(\nabla g)=w(g)-e+a.
\]
In particular **none of the \(J_i\) has a pole** there: its gradient is a constant coordinate vector.

Reduce \(dy_j=\sum_i(\partial_i y_j)dJ_i\) in the residue field, using integral coefficients by (AX4). Concretely apply the coefficient derivatives \(\delta_l\), \(l>1\), and take constant terms in \(u\). This shows the \(\bar J_i\) have differential rank at least \(t-1\). By (AX2), \(R_\sigma\) fixes the vector \(\bar J\) and its \(t-1\) independent tangential derivatives. A nonidentity finite real orthogonal matrix whose fixed space has complex dimension at least \(t-1\) is a reflection. Therefore \(e=2,\ a=0\).

Now \(\overline{\nabla r}\ne0\) is fixed by this same reflection. Indeed the action on gradients of elements of \(F\) is \(R_\sigma\) by the chain rule, and \(\sigma\) acts trivially on residues. But reducing \(dr=\sum_i(\partial_i r)dJ_i\) tangentially shows this vector is perpendicular to the whole fixed hyperplane, spanned by the tangential derivatives of \(\bar J\). The complexified real fixed hyperplane remains nondegenerate over the residue field. This is impossible, including in dimension one when the hyperplane is zero. This proves the lemma.

## AX6. The algebra is a polynomial invariant ring

By AX4–AX5, \(\partial_i B\subset B\). Every iterated action derivative of a homogeneous \(f\in A\) is therefore integral over \(A\). If the differentiation order exceeds the degree, its homogeneous degree is negative and the derivative must vanish. Indeed otherwise evaluate its monic integral equation on the ray \(\lambda J\) near a point of nonvanishing, using the individual nonnegative homogeneous degrees of all coefficient functions. The resulting Laurent-polynomial identity in \(\lambda\) holds on an open interval and hence for every \(\lambda>0\). As \(\lambda\) decreases toward zero the root would diverge while all monic coefficients stay bounded. This argument requires no extension of the chart to its vertex.

Thus \(f\) is an ordinary homogeneous polynomial of its own degree in \(J\), locally by Taylor's theorem and then on the entire connected action chart by analyticity. The linear forms given by all derivatives of order \(m-1\) of the \(f\in A_m\), over \(m\ge1\), span the dual of \(E\). A vector killing all of them would kill every polynomial's directional derivative, contrary to the definition of \(E\). These linear forms are in \(B\). Hence all \(J_i\) are integral over \(A\).

We now have \(L=\mathbb C(J)\) since all the generators are polynomial functions and \(J\) belongs to the field. Its Galois fixed field is \(F\). Every \(W\)-invariant polynomial belongs to \(F\) and is integral over \(A\), so it belongs to \(A\) by (AX3). Conversely all of \(A\) consists of invariant polynomials. The real form follows by taking real coefficients since the \(J_i\) are real independent variables and \(W\) is real orthogonal. This proves (AX1). In particular no assumption about finite generation of the original integral algebra was needed.

**Consequences.** Since the invariant polynomials of a finite linear group separate its orbits, the action data in the effective space are determined by the global polynomial integrals up to this one finite ambiguity. For instance use invariant polynomial interpolation on the union of two finite orbits. The canonical positive quadratic on the effective space is \(|J|^2/2\), with Hessian \(P_E\) in the ambient action coordinates. Its presence follows even if all initially given quadratic Hessians had a common additional kernel within \(E\).

For any fixed effective linear coordinate \(\ell(J)\), the monic polynomial
\[
                     \prod_{R\in W}\big(z-\ell(RJ)\big)         \tag{AX6}
\]
has global homogeneous polynomial first-integral coefficients by (AX1). These are analytic by AX2. The expression is hyperbolic on the regular chart and its continuation stays hyperbolic on that chart's closure. For the uniform differential bound it is simpler to use the pencil in AA3 with the global quadratic \(|J|^2/2\). The characteristic coefficients of its angular velocities extend by the same polynomial argument to the entire phase manifold, and the roots are real on the full dense regular locus, including charts with other conventions. Indeed on every such chart the velocity list is the list of real projections of its action gradient. Thus the roots are real everywhere. The uniform Lipschitz estimate for hyperbolic roots used in [SH](phase-shear.md) applies on compact speed charts. The velocities in our chart are exactly \(m_i\cdot J\). Each of these smooth branches is locally Lipschitz with a common bound even at a repeated value: its derivative on any straight line at the point is a limit of slopes of the finitely many Lipschitz ordered roots taking that value there. Since the projected rows span \(E\), this bounds \(dJ\) uniformly. Analytic continuation of the polynomial identities in the actions across a connected regular piece and finiteness of the fixed character conventions give the stated uniformity.

The distinction between the effective space and the entire angular space matters before using the geometric rank input. The next argument rules out a proper effective space directly.

## AX7. Recovering the missing actions by symmetrizing the frequency labels

For the actual geodesic experiment we can rule out a proper effective subspace. The key is to clear a frequency discriminant before using a position chart. Arbitrary permutations of the roots would spoil the angular relations. A polynomial weight discards exactly the incompatible permutations at generic states.

**Theorem AF.** In the setting of AA, \(E=\mathbb R^s\). In particular the central algebra on each regular action chart is the entire invariant ring of a finite orthogonal group on **all** the action variables. There is a global positive-on-regular-directions quadratic first integral restricting to \(|I|^2/2\), and all the action differentials are uniformly bounded on the regular pieces.

### The rational subspace of frequency labels

Fix a reference regular cone chart, and let \(M\) be the matrix with rows \(m_i^\mathsf T\), in the normalization \(M^\mathsf T M=1\). The ordered frequency list is \(\lambda=M\omega\). Put \(V=\operatorname{ran} M\subset\mathbb R^k\). This is the smallest **rational** subspace containing the local frequency image by the definition of the generic torus. Rationality refers to the original \(k\) frequency axes and is unchanged by the Euclidean normalization of the actions. Finite covers of the angular torus do not change \(V\).

All regular pieces have the same \(V\) up to coordinate permutations. Indeed write \(\mathscr V=\{\pi V:\pi\in\mathfrak S_k\}\), with repetitions suppressed. The polynomial
\[
              \prod_{V'\in\mathscr V}\operatorname{dist}(z,V')^2
\]
is symmetric in the \(k\) labels, using the ordinary squared Euclidean distance to a linear subspace. Evaluated on the ordered frequencies it is a polynomial in the global analytic recurrence coefficients of the original tuple, hence analytic even at collisions. It vanishes on the reference open set, so vanishes identically on the connected cotangent bundle. The analytic frequency list on any other regular piece therefore lies in a single one of these rational subspaces, by the identity theorem for the product. Its smallest rational subspace has no larger dimension. Interchanging the pieces proves equality and the claim.

Let \(\Pi=\{\pi\in\mathfrak S_k:\pi V=V\}\) and
\[
          D(z)=\prod_{i<j}(z_i-z_j)^2,\qquad
          b(z)=\prod_{V'\in\mathscr V,\ V'\ne V}
                           \operatorname{dist}(z,V')^2 .
\]
Empty products equal one. For generic lists in the reference open set, \(b(\lambda)\ne0\), since otherwise the list would satisfy an additional rational relation identically. Furthermore \(b(\pi\lambda)=0\) for \(\pi\notin\Pi\) and \(b(\pi\lambda)=b(\lambda)\) for \(\pi\in\Pi\). The latter follows by permutation invariance of distances and the complementary family. The matrices
\[
                         R_\pi=M^\mathsf T\pi M,\qquad \pi\in\Pi
\]
are orthogonal matrices on the action space.

### Recovering \(I\) from the angular velocities of a position chart

Use the full-rank gradient coordinates \(u_1,\ldots,u_d\) included in the original tuple. On the regular base locus of this one chart write \(p_\ell^u\) for the coefficients of the initial covector in the \(du_\ell\) frame. They are linear in the momenta with global analytic coefficients after multiplication by \(\det(\Gamma(u_i,u_j))\), by the inverse Gram formula.

For a symbolic ordered list \(z\) of distinct frequencies define \(a_{i\ell}(z)\) by Vandermonde inversion
\[
       \sum_i (\mathrm i z_i)^j a_{i\ell}(z)
            =(X_H^j u_\ell)(x,p),\qquad 0\le j<k .
\]
The vectors \(D(z)a_{i\ell}(z)\) are polynomial in the labels and the initial time jets, by the ordinary Vandermonde determinant. They are homogeneous of degree \(\deg D\) when \(z,p\) are scaled simultaneously. Put
\[
          Y(z)=\mathrm i\sum_{i,\ell} m_i\,
                                p_\ell^u D(z)a_{i\ell}(z)
                   \in\mathbb C^s .                             \tag{AX7}
\]
For the true frequency list the angular derivative of position coordinate \(u_\ell\) is \(\sum_i\mathrm i m_i a_{i\ell}(\lambda)\) by (AA5). The canonical one-form pairs this position derivative with the actual covector, so
\[
              Y(\lambda)=D(\lambda) I,\qquad
              Y(\pi\lambda)=D(\lambda)R_\pi I\quad(\pi\in\Pi).
\]
The second identity follows since permuting the input labels permutes the amplitude list in the same way and \(M^\mathsf T\pi=R_\pi M^\mathsf T\) for a stabilizing permutation. It does not require the amplitude vector itself to lie in \(V\). This recovers even action components in the kernel of the geodesic Hessian.

### Clearing the denominators and propagating

For every real homogeneous polynomial \(P\) of degree \(n\ge0\) on \(\mathbb R^s\) fixed by the \(R_\pi\), consider
\[
        K_P=\sum_{\pi\in\mathfrak S_k} b(\pi\lambda)\,
                                             P(Y(\pi\lambda)).
                                                               \tag{AX8}
\]
As a polynomial in the symbolic roots before evaluation, with jets held fixed, the sum is symmetric. Hence after evaluation it is a homogeneous polynomial in the original momentum variables on the regular base locus, with globally analytic base coefficients after multiplication by a power of the fixed Gram determinant. Its degree in the momenta is \(\deg b+n(1+\deg D)\). This uses the global homogeneous polynomial recurrence of [FK](beyond-roots.md). On the reference chart its value is exactly
\[
                |\Pi|\, b(\lambda)D(\lambda)^n P(I).              \tag{AX9}
\]
On every other regular piece reorder the frequencies once to have the same subspace \(V\). In the Euclidean action normalization the resulting character matrices differ by a constant orthogonal change of angular basis, since their columns are orthonormal bases of the same \(V\). The same calculation gives (AX9) in the corresponding coordinates. In particular these functions are real and locally functions of the actions, and they are invariant under geodesic translation on the regular phase set. For \(n=0\) this includes the symmetrized weight on its own.

We justify extension across the base coordinate singularity, since formal clearing of that denominator alone would not give a first integral. On the open base locus of the chosen frame (AX8) is a polynomial on each entire cotangent fiber. Where both endpoints of a fixed geodesic time map lie over this open base locus, the values agree: on the dense regular phase set the trajectory remains in the same regular piece with the same actions and ordered frequencies, even when the intervening base positions are singular. Equality extends by continuity there. At any missing basepoint choose a small product box of initial states and a fixed time carrying it over the good base locus. Pull back the good expression and interpolate in the covector variable at a fixed determining list in that box for the stated homogeneous degree. On the nearby dense good base set this is the original polynomial by the just-proved identity for the two endpoints. Thus interpolation extends (AX8) analytically on every fiber over the box's base and the extensions agree on overlaps. The integral and tangency properties extend by density. This proves \(K_P\in A\).

The weight \(K_1=|\Pi|b(\lambda)\) and discriminant \(D(\lambda)\) themselves belong to \(A\) and are generically nonzero on the chart. Consequently \(P(I)=K_P/(K_1D(\lambda)^n)\) belongs to the field \(F\) for every such invariant polynomial. The invariant ring of a finite group has transcendence degree \(s\), since each coordinate is integral over it by its orbit polynomial. Thus \(\operatorname{trdeg}F\ge s\); the opposite inequality was established by the Nash action chart. Hence \(t=s\). Applying AX1 now proves AF.

## AX8. Elliptic completion, angular bounds and graded dimensions

**An elliptic integral.** With \(t=s\), take \(P(I)=|I|^2/2\). This invariant belongs to the algebra by AX1, and in fact its global representative \(K_*\) has the same Euclidean expression on **every** regular component in the character normalization. To see this, use (AX9) multiplied through by the scalar factors. The equality with \(K_*\) then holds globally by analyticity of the cleared identities. On each other piece the factors are again generically nonzero and the change of character frame is orthogonal. Thus \(K_*=|I|^2/2\) there too.

On the unit shell the geodesic Hamiltonian satisfies \(2H=1=\omega\cdot I\) and the frequencies are uniformly bounded. Therefore \(|I|\) is bounded away from zero on all regular unit states. Smoothness and homogeneity give a positive **elliptic** quadratic first integral everywhere, including at collisions. The geodesic Hamiltonians \(H+\epsilon K_*\) for \(\epsilon>0\) are positive definite and their action Hessians are \(S+\epsilon\,1\) in the normalized coordinates, simultaneously invertible outside a finite set of values of \(\epsilon\). Their regular angular velocities are \(\omega+\epsilon I\). This is a classical correction, with no assertion that the original differential operators commute after quantization.

**Angular derivatives.** The characteristic pencil for \(K_*\) gives exactly the hyperbolic roots \(m_i\cdot I\). Their uniform regular Lipschitz bounds of AX6 yield \(\|dI\|\le C\) on any compact speed annulus. Via the symplectic pairing this bounds each torus generator \(U_i\) pointwise. By the angular formula on the dense phase line, and then continuity on each torus, all lifted orbit maps of [SF §1](sharp-flow.md) are uniformly Lipschitz. This conclusion includes every angular direction. It does not require that the original geodesic Hessian be invertible.

**Ring data.** The group \(W\) acts faithfully on the finite character list, by the permutation calculation in AX3 with \(t=s\), so \(|W|\le k!\). In particular the dimensions of the homogeneous polynomial center satisfy
\[
             \sum_{m\ge0}(\dim\mathcal C_m)z^m
                  =\frac1{|W|}\sum_{R\in W}\frac1{\det(1-zR)} .
\]
Indeed the degree-\(m\) invariant projection is the group average, and diagonalizing each finite-order matrix and summing the monomial traces gives the formula. The ambiguity group is the field-theoretic one of AX3. It need not be identified with all permutations preserving the rational relation subspace in AX7.
