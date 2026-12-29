# Independence of shifted heat rows and a \(3d+1\) lower bound

27 December 2026. We strengthen [K-plus](kernel_lower.md) by retaining the endpoint displacement of each word in addition to its heat length and displacement sum. A typical individual sequence can have many shift relations, even if its support is dense on long intervals. The argument applies to the entire family of rows because one-step heat multiplication takes each row to a finite linear combination of neighboring rows.

## 1. Statement and application

Take a flat \(d\)-torus with heat multipliers \(U(p)=e^{-Q(p)}\) for a positive-definite quadratic form \(Q(p)=D(p,p)\) including the positive time. On sequences indexed by \(\mathbb Z^d\), use the same letter \(U\) for pointwise multiplication by this function. The forced isometry in this note is denoted by \(J\), to keep \(U\) available for this multiplier. Put
\[
 X_i(p)=e^{2D(p,e_i)},\qquad (T_v h)(p)=h(p-v),\qquad
 X^w=\prod_i X_i^{w_i}.
\]
Use all integer powers on unrestricted sequences. The vector equations from observations themselves involve only forward heat steps. Negative powers below are algebraic operators on sequences, never assumed bounded on the Hilbert space.

**Theorem KF.** Suppose all stationary words of the signed first phases and unit at strictly positive integer gaps are matched together with the restricted action on a countable reversible probability space, and the first-phase multiplier errors \(L_s=M_{J\chi_s}J-JM_{\chi_s}\) are compact on the entire reached continuum space with values in the atomic space. Both signs in a lattice basis give the full torus \(L^2\) as the reached space. Write \(h_x(p)\) for the Fourier coefficients of the evaluation row of \(J\) at a site \(x\). With uniformly bounded degree, for every finite set of distinct triples \((u,w,v)\in\mathbb Z\times\mathbb Z^d\times\mathbb Z^d\) one can choose a row \(h_x\) so that the following sequences are linearly independent over \(\mathbb C\).
\[
                         U^u X^w T_v h_x .
 \tag{KF1}
\]
The site can be chosen outside any prescribed finite set. In particular, with \(V_d(t)=\#\{v:\|v\|_1\le t\}\),
\[
 \sup_x |B_{(2d+6)t+1}(x)|
           \ \ge\ (t+1)(2t^2+1)^d V_d(t)\qquad(t\in\mathbb N,\ t\ge1).
 \tag{KF2}
\]
The ball conclusion also holds for unbounded degree, by the infinite supremum. Consequently any uniform polynomial upper exponent satisfies \(n\ge3d+1\). An \(a\)-separated Euclidean set with bounded jumps requires at least **13 dimensions for the first square four-torus band with compact defects**, at every fixed positive heat time. For arbitrary finite bands containing those phases restriction to their words gives the same bound.

The algebraic statement behind the proof is as follows. Call a family \(\mathcal H\) of complex sequences **uniformly dependent over \(I\)**, \(I\subseteq\{1,\ldots,d\}\), if for some finite \(R\) every member \(h\) has a nonzero linear relation among (KF1) with all indices bounded in absolute value by \(R\) and \(v\) supported in \(I\). Coefficients may vary arbitrarily with the member. For \(I=\varnothing\) this is the statement that the support of each member is contained in the zero set of some nonzero Laurent polynomial in the \(X_i,U\) of uniformly bounded degrees.

**Lemma KF-A.** Suppose \(U\mathcal H\subseteq\operatorname{span}_{\mathbb C}\mathcal H\), with a common finite bound on the number of summands. If the family is uniformly dependent over any set \(I\), it is uniformly dependent over \(\varnothing\).

The proof in Sections 2–5 uses elementary skew polynomial operations and a formal difference equation. First we give the consequence for observations. The adjoint row identity of [C6](../reconstruction_20261226/dimension_count_flat.md) with the unit letter expresses \(U h_x\) as a linear combination of uniformly boundedly many neighbor rows, so KF-A applies. The pure multiplication dependence for the empty set is impossible under compactness. Indeed for any fixed bound \(R\), choose an integer line direction \(v_*\) with \(D(v_*,w)\) distinct for the finitely many \(w\)'s. As in [K-plus](kernel_lower.md), the square matrix obtained by evaluating all the bounded monomials \(U^u X^w\) at consecutive line points \((m+k)v_*\), starting at a sufficiently large \(m\), is invertible. For signed \(u\) the determinant is a Laurent polynomial in \(e^{-2mQ(v_*)}\), and the extreme coefficient is a product of nonzero Vandermonde determinants. Compact errors give (KP2), so the requisite finite pattern is present in the support of one row arbitrarily far away. KF-A now excludes uniform dependence even with every shift direction allowed. Failure for each bound is exactly the independence assertion, apart from the finite exclusion of centers. For that exclusion use the variant in Section 5.

For (KF2), use words with letters \(M_{\chi_s}K\), \(s\in\{0,\pm e_i\}\). If length, endpoint and sum of pre-letter displacements are \(N,v,S\), their action on row Fourier coefficients is a nonzero scalar times
\[
                      U^N X^{Nv-S} T_v h_x .
\]
This follows by writing the original frequency as \(p-v\) and expanding the quadratic form along the word. Choose a zero-endpoint block of length \(2dt\) with any \(S\in[-t^2,t^2]^d\) as in K-plus. Prepend from zero to \(t\) idle letters to vary \(N\). Append a block of length \(5t+1\) with any endpoint \(v\) of one-norm at most \(t\) and with displacement sum zero, as in C6. Explicitly list the signed unit vectors of \(v\) as \(b_i\) and use letters \(b_i,b_i,-b_i\) at weights \(t+i,2t+i,3t+2i\) in the weighted sum of letters, filling every other slot with zero. The chosen triples are distinct, with all their lengths at most \((2d+6)t+1\). By (KF1) there is a single row giving independence. Every resulting vector lies in the span of rows in the common ball by the propagated multiplication identity. This proves (KF2). Euclidean packing gives the dimension assertion. \(\square\)

## 2. Removing one direction of a hypothetical uniform relation

Suppose KF-A fails. Choose an inclusion-minimal set \(I\) giving uniform dependence. It is nonempty. Choose \(i\in I\) and write \(J_0=I\setminus\{i\}\). Fix the uniform complexity bound \(R\ge1\) for \(I\). Since \(J_0\) does not give uniform dependence, choose \(h_m\in\mathcal H\) with no relation for \(J_0\) within bound \(m\).

Use a nonprincipal ultrafilter on the positive integers, and denote the corresponding ultrapower of \(\mathbb C\) by \(\mathbb F\). The only facts needed are the following. Scalars and vectors represented by sequences are identified if they agree on an ultrafilter-large set. Nonzero scalars have inverses, by taking coordinatewise inverses where nonzero. For every finite partition exactly one cell is large. Coordinatewise operations are well-defined. In particular if each component has a relation of the same finite support bound, there is a nonzero such relation over \(\mathbb F\), because one coefficient can be normalized to one on a large set. Conversely, independence at all sufficiently large indices for a fixed finite support precludes any nonzero such relation in the ultrapower. Equivalently one can use a maximal filter extending the cofinite filter, obtained by the maximal principle.

On the ultrapower of the sequence spaces write \(h=[h_m]\). It has no relation at any finite bound over \(J_0\). The only additional property of \(h\) needed below is that for each fixed positive integer \(B\) there is an identity
\[
                 U^B h=\sum_{\nu=1}^{q_B} c_\nu y_\nu
 \tag{KF3}
\]
with \(q_B<\infty\), \(c_\nu\in\mathbb F\), and each \(y_\nu\) satisfying the same bounded \(I\)-relation condition as \(h\).

This follows by iterating the assumed bound on the number of summands and padding shorter sums. The number of terms may depend arbitrarily on \(B\), but it must be finite at the ultrapower stage. Section 5 explains why the uniform bound over rows matters.

### The coefficient division ring

Use the formal algebra \(\mathcal A\) over \(\mathbb F\) with monomial basis \(U^u X^w T_v\), \(v\) supported in \(J_0\). The \(U,X_i\) commute, the \(T_j=T_{e_j}\) commute with each other, and
\[
 T_j X_k T_j^{-1}=e^{-2D(e_j,e_k)}X_k,\qquad
 T_j U T_j^{-1}=e^{-Q(e_j)}X_j U .
 \tag{KF4}
\]
These are exactly the identities on sequences. Adjoining each shift in turn is a skew Laurent extension by an automorphism, so the indicated monomials form a basis and the algebra has no zero divisors, by taking the highest skew Laurent coefficient at every step. The same holds before adjoining \(U\), with \(X\)'s and \(J_0\)-shifts only. Denote that subalgebra by \(\mathcal A_0\).

We record the fraction and degree facts explicitly. These algebras admit left and right common multiples of every two nonzero elements. For a direct dimension argument in \(\mathcal A\), take the span \(V_m\) of monomials with \(U\)- and shift-exponents in \([-m,m]\) and all \(X\)-exponents in \([-m^2,m^2]\). For fixed nonzero \(a,b\), both \(V_ma\) and \(V_mb\) lie in a box enlarged by \(O(1)\) in the first coordinates and \(O(m+1)\) in the \(X\)-coordinates, by (KF4). Its dimension divided by \(\dim V_m\) tends to one, whereas each image has dimension exactly \(\dim V_m\). Thus the images intersect nontrivially. The same works for \(aV_m,bV_m\) and with \(U\) omitted. This proves both common-multiple conditions.

Take the resulting division rings of fractions \(D_0,D_1\) of \(\mathcal A_0,\mathcal A\). For clarity, these can be built inside skew Laurent series division rings, adjoining one variable at a time. At a step with variable \(z\) and automorphism \(\tau\), series \(\sum_{k\le k_0}a_k z^k\) multiply by \(z a=\tau(a)z\). A nonzero series has an inverse by factoring out its leading term and using the geometric series in negative degrees. The common-multiple condition makes the subset of left fractions \(a^{-1}b\) closed under addition, multiplication and inversion of nonzero elements, by clearing the relevant pair of denominators. Automorphisms of an original algebra extend to its fractions by \(a^{-1}b\mapsto \tau(a)^{-1}\tau(b)\). In particular
\[
 \mathcal A=\mathcal A_0[U,U^{-1};\tau],\qquad
 \tau(X_k)=X_k,\quad \tau(T_j)=e^{Q(e_j)}X_j^{-1}T_j
               \quad(j\in J_0),
\]
and \(D_1\) embeds in the division ring
\[
                   \widehat D=D_0((U^{-1};\tau)).
\]
All scalar fields \(\mathbb F\) are central, and the exponentials in the formulas above are constant complex scalars.

Define \(d_X(c)\) on nonzero \(\mathcal A_0\) to be the largest exponent of \(X_i\) occurring, and set \(d_X(0)=-\infty\). It is additive on products because the leading coefficient in \(X_i\) cannot cancel in the skew Laurent domain. It is submaximal on sums, meaning \(d_X(c+c')\le\max(d_X(c),d_X(c'))\). On a fraction take the numerator degree minus the denominator degree, well-defined by common multiples. Both properties extend immediately. The automorphism \(\tau\) preserves \(d_X\) since \(i\notin J_0\).

Conjugation by \(T_i\), which has not been inverted into the coefficients, induces an automorphism \(\sigma\) of \(\mathcal A,D_1,\widehat D\) by (KF4), fixing the other shifts. Its restriction to \(D_0\) preserves \(d_X\). For every integer \(j\), \(\sigma^j(U)=c_j X_i^j U\) with \(c_j\ne0\) a scalar. Therefore
\[
 \sigma^j(a U^r)=\widetilde a U^r,\qquad
             d_X(\widetilde a)=d_X(a)+jr
                    \quad(a\in D_0).
 \tag{KF5}
\]
This includes negative powers. The automorphism extends to series coefficient by coefficient since it preserves the \(U\)-degree and the displayed multiplication rule.

### Localizing the rows

Extend the ultrapower module to the left \(D_1\)-space \(D_1\otimes_{\mathcal A} M\), where \(M\) is the original ultrapower of the sequence spaces. The image of \(h\) remains nonzero because a vector goes to zero precisely when some nonzero \(a\in\mathcal A\) annihilates it. One elementary verification writes \(D_1\), as a right \(\mathcal A\)-module, as the directed union of \(a^{-1}\mathcal A\), each a free copy of \(\mathcal A\), ordered using common left multiples. In the tensor product the image of \(1\otimes h\) is zero exactly when it vanishes in one of the copies, which says \(ah=0\). The directed union argument uses only the finitely many relations in any tensor equality.

The shift \(T_i\) acts on this localization as an invertible \(\sigma\)-semilinear transformation \(T\) by \(T(c\otimes v)=\sigma(c)\otimes T_i v\). Each of the finitely many vectors \(h,y_\nu\) in (KF3) still satisfies a relation
\[
                  \sum_{j=-R}^{R} a_j T^j y=0
 \tag{KF6}
\]
with \(a_j\in\mathcal A\) not all zero, and all underlying \(U,X\) exponents in the coefficients bounded by \(R\). Indeed group the original monomials by their \(i\)-shift, writing \(T_i^j\) on the right. At both extreme indices with nonzero coefficients the coefficients are invertible in \(D_1\). Hence the two-sided shift span over \(D_1\) of each vector has dimension at most \(2R\), by forward and backward recurrence. The combined span is a finite-dimensional semilinear space. The number of vectors in this span is irrelevant for the uniform estimates below.

## 3. A difference equation model for one cyclic subspace and its extensions

We need a way to detect at least one nonzero vector, here \(h\), and simultaneously retain all relations (KF6). We give the construction instead of requiring a structure theorem for difference modules.

The shift span of \(h\) has a basis \(h,Th,\ldots,T^{k-1}h\), where \(k\ge1\) is the first dependence index, and relation \(P(T)h=0\) for \(P=\sum_{j=0}^k a_j T^j\), \(a_j\in D_1\), \(a_0a_k\ne0\). If the first coefficient were zero, inverse shift would give an earlier relation. For a nonzero series in \(\widehat D\), let \(d_U\) be the largest \(U\)-exponent. Choose a rational number \(s\) such that
\[
                   \max_{a_j\ne0}\{d_U(a_j)+js\}
\]
is achieved at least twice. Such a point occurs as the maximizing line changes between the two extremes for \(s\) running from negative to positive infinity. Write \(s=p/m\) in lowest terms with \(m\ge1\).

Define a left \(D_1\)-space of bi-infinite sequences
\[
 \mathcal E_s=\{Y=(Y_n)_{n\in\mathbb Z}:Y_n\in\widehat D,\quad
             \sup_{n}(d_U(Y_n)-sn)<\infty\}
\]
with zero assigned degree \(-\infty\). Define an invertible \(\sigma\)-semilinear map \((\Sigma Y)_n=\sigma(Y_{n+1})\). For \(t\in m^{-1}\mathbb Z\), a coefficient at level \(t\) is the coefficient \(Y_{n,t}\in D_0\) of \(U^{t+sn}\). It occurs only for \(n\) in the progression \(K_t=\{n:t+sn\in\mathbb Z\}\) of step \(m\). When nonzero \(Y\) has a highest nonvanishing level, it is the maximum of its nonempty discrete set of levels bounded above. In particular every nonzero \(Y\in\mathcal E_s\) has such a level.

**Claim.** Every nonzero finite Laurent difference polynomial \(A(\Sigma)=\sum a_j\Sigma^j\) with coefficients in \(D_1\) maps \(\mathcal E_s\) onto itself. If the maximum \(H=\max_j(d_U(a_j)+js)\) occurs at least twice, the polynomial has a nonzero kernel.

**Proof.** Solve \(A(\Sigma)Y=Z\) from high levels down. The highest level of the image is at most the highest input level plus \(H\). To solve at output level \(t+H\) after the strictly higher input levels have been fixed, take \(n\in K_{t+H}\). The terms containing new unknowns are precisely the leading coefficients of \(a_j\) at maximizing indices \(j\), applied to \(Y_{n+j,t}\). Each application is an invertible additive operation on \(D_0\). First apply \(\sigma^j\) with the factor in (KF5), then the automorphism \(\tau^{d_U(a_j)}\), then left multiplication by the nonzero leading coefficient. Every other term uses a strictly higher input level, and at this fixed level only finitely many terms occur, even if \(a_j\) is an infinite series. Each maximizing \(j\) maps the output progression to the same input progression by \(n\mapsto n+j\). In particular their differences are multiples of \(m\).

If the maximum is unique the unknowns are determined separately. Otherwise this is a finite-order additive recurrence on that progression with invertible first and last operations. Assign any initial block of length \((j_{\max}-j_{\min})/m\) there, and solve forward by the last operation and backward by the first. This works without any continuity or growth assumption in the progression index. Begin with all levels above the highest needed level zero. Solve successively in steps \(1/m\). The coefficients define an element of \(\mathcal E_s\) since at each \(n\) only a formal Laurent series bounded above is required. For the homogeneous equation with multiple maxima take the top input level to be zero and choose a nonzero initial block there, then solve all lower levels. This proves the claim. \(\square\)

Apply the claim to the polynomial \(P\) of \(h\), with the chosen \(s\). Send \(h\) to a nonzero \(Y\) in its kernel and extend by the cyclic basis. The resulting \(D_1\)-linear map intertwines \(T,\Sigma\), including inverses. To extend it to the finite span in Section 2, if one more cyclic generator is needed, take its first dependence modulo the existing invariant span. The lift of this dependence has right side in the existing span. Use surjectivity in the claim to solve the corresponding inhomogeneous equation for the new generator's image. The shorter iterates extend the basis modulo the existing span, so this defines a well-defined intertwiner. The extreme coefficients are nonzero since the quotient shift is invertible. Finitely many such steps give a map \(\Phi\) with
\[
              \Phi(h)\ne0,\qquad \Phi(Tz)=\Sigma\Phi(z).
 \tag{KF7}
\]
The value of \(s\) was chosen from the orbit of \(h\) alone. A uniform bound on \(|s|\) will follow from (KF6).


## 4. Uniform degree growth of the images

For a nonzero image \(Y=\Phi(y)\) of any one of the specified rows, (KF6) annihilates \(Y\) with the same coefficient bound \(R\). Write \(a_j=\sum_u a_{ju}U^u\). Each nonzero \(a_{ju}\in\mathcal A_0\) has \(|d_X(a_{ju})|\le R\), and \(|u|,|j|\le R\). By the uniqueness part of the top-level recurrence, the maximum \(H=\max_{j,u:a_{ju}\ne0}(u+js)\) must occur at least twice. Otherwise the highest level of a nonzero solution would be killed by a single invertible operation, which is impossible. Applying this to \(\Phi(h)\) gives \(|s|\le2R\).

For every level \(t\) and \(n\in K_t\) define the real-valued or negative-infinite quantity
\[
 W_Y(n,t)=d_X(Y_{n,t})+tn+\tfrac12 s n^2 .
\]
We need a uniform coefficient \(C\) but no uniform intercept. Set \(C_0=R+R^3\), \(C=2C_0+1\). We show:
\[
 \begin{array}{ll}
 W_Y(n,t)\le Cn+C_{Y,t}
    & (n\ge0,\ n\in K_t),\\
 W_Y(n,t_0)\ge -Cn-C_Y'
    & \text{for arbitrarily large }n\in K_{t_0},
 \end{array} \tag{KF8}
\]
where \(t_0\) is the highest nonvanishing level of \(Y\). The first line holds also for zero images.

To verify this, evaluate the recurrence at \(n\in K_{t+H}\) and output level \(t+H\). A term \(a_{ju}\Sigma^j\) uses an input coefficient of level \(t'=t+H-u-js\ge t\), at \(n+j\). By (KF5) and preservation of \(d_X\) under \(\tau\), the \(X_i\)-degree of this term, after adding the same real quantity \(tn+s n^2/2\) to every term, is exactly
\[
 W_Y(n+j,t')+d_X(a_{ju})+\tfrac12 s j^2-(t'-t)n .
 \tag{KF9}
\]
Indeed the skew shift contributes \(j(t'+s(n+j))\) to the degree. The two constant terms in (KF9) together have absolute value at most \(C_0\). The last term is nonpositive for \(n\ge0\). Since a term of strictly larger degree than every other cannot cancel, the degree of any chosen term is at most the largest of the other degrees.

For the upper bound, take the greatest maximizing index \(j_+\) so \(t'=t\) for that term. Solve forward on \(K_t\), bounding \(W_Y(n+j_+,t)\) by \(2C_0\) plus the maximum of the earlier values at this level and the values at the finitely many strictly higher levels \(t'\) occurring in the recurrence. At the highest level there are no nonzero higher terms. For each successive level assume the asserted bound already known for all higher ones. Earlier values at the same level have index at most \(n+j_+-1\). Their bound absorbs \(2C_0\) because \(C>2C_0\). Higher-level indices may exceed \(n+j_+\) by at most \(2R\), absorbed by increasing the new intercept by \(2CR+2C_0\) beyond the finitely many relevant intercepts. Begin at a finite index large enough that all indices in this estimate are nonnegative and cover the earlier finite portion with a larger intercept if necessary. This induction proves the first line of (KF8) for every level.

For the lower bound use the least maximizing index \(j_-\) at the highest level. No higher term occurs. Starting at any index of this level with a nonzero coefficient, the same degree inequality shows that at some strictly later index of the same progression the normalized degree is at least the current degree minus \(2C_0\). This estimate holds even at negative starting indices because the last term in (KF9) vanishes at this level. Iteration reaches arbitrarily large positive indices and loses at most \(2C_0\) per step of length at least one. This proves the second line.

Now choose \(B=2C+1\) in (KF3). This choice depends only on \(R\). All previous arguments were for any such fixed \(B\). The finite right side of (KF3) still satisfies the first bound of (KF8) at every level under \(\Phi\), since \(\mathbb F\)-scalars have degree zero and only the maximum of finitely many intercepts matters. Put \(Y=\Phi(h)\ne0\). On the left side \(\Phi(U^B h)=U^B Y\). Multiplication by \(U^B\) increases the level by \(B\), applying only \(\tau^B\) to coefficients, which preserves \(d_X\). Hence
\[
 W_{U^B Y}(n,t_0+B)= W_Y(n,t_0)+Bn .
\]
The second inequality in (KF8) makes this at least \((B-C)n-C'_Y\) along an unbounded sequence. This contradicts the upper bound \(Cn+\mathrm{const}\) from the right side. The proof of KF-A is complete. \(\square\)

## 5. Exceptional sites, uniformity and the scope of the argument

For a bounded-degree graph one may use the preceding proof modulo finitely many exceptional sites. If a uniform dependence holds off a finite set, choose \(I\) minimal for this property. When the empty set is excluded even off finite sets, any proper subset \(J_0\) fails to have a uniform relation off any finite set. Choose \(h_m\) outside the \(m\)-neighborhood of the exceptional sites, with no \(J_0\) relation of bound \(m\). Those neighborhoods are finite. For fixed \(B\), every row contributing to \(U^B h_m\) then lies off the exceptions once \(m>B\). Thus (KF3) holds in the ultrapower and the same contradiction applies. Compactness already excluded empty-set relations off finite sets by (KP2). In particular the independent row for any finite word list occurs off every finite set, establishing the stated version of KF.

The common finite bound on summands in KF-A cannot be dropped. In dimension one take the family of indicator sequences of finite integer intervals, including singletons. Each has a uniform shift relation because \(h-T_1h\) has at most two nonzero coordinates and multiplication by a degree-two polynomial in \(X_1\) kills it. The family has no uniform pure multiplication relation, as witnessed on long intervals far along the positive line by the Vandermonde argument. Each \(Uh\) is a finite linear combination of singleton indicators, but there is no uniform bound on the number of summands in the family. This example also explains why independence need not follow from a single large-support row without the heat propagation property.

The argument does not require the entries of the transition to be uniformly bounded below. It does require a jointly bounded row count for the algebraic conclusion, which follows from any uniform polynomial ball bound. The compactness assumption is only used to exclude empty-set relations. Thus (KF2) remains valid under the weaker condition that for every degree bound some row support is a uniqueness set for the corresponding Laurent polynomials in \(U,X\). Conversely, below growth exponent \(3d+1\) some uniform bound on such pure multiplication relations is necessary.


## 6. What this rank argument can and cannot improve

The exponent \(3d+1\) is the largest possible from the number of distinct operators of the form considered here acting on a single row. In at most \(t\) letters the length is \(O(t)\), the displacement has \(O(t^d)\) choices, and each coordinate of the cumulative sum has magnitude \(O(t^2)\). Every operator is a scalar multiple of the corresponding monomial. A larger lower bound, if valid, would have to use further structure.

There is also an exact example for the weakened condition retaining only the linear span inclusion for rows, with no stochastic factorization or isometry requirement. Take the triples \((u,w,v)\in\mathbb Z\times\mathbb Z^d\times\mathbb Z^d\) as vertices. Join a triple to the triple obtained by left multiplication by \(A_s=M_{\chi_s}K\), up to scalar, for \(s=0,\pm e_i\), and use undirected edges. In Fourier coordinates the group law of monomials, after ignoring nonzero scalar factors, is
\[
              (u,w,v)(a,b,c)=(u+a,w+b+a v,v+c).
\]
The generator \(A_s\) corresponds to \((1,s,s)\). Together with inverses these generate the group. Indeed the zero generator supplies \(U\), the signed ones then give \(T_s\), and the commutators with \(U\) give \(X^s\). Right translations are graph isometries. From the identity a \(t\)-ball has the upper count \(O(t^{3d+1})\) by the group law, and the words of KF give a matching lower bound.

Take \(h(p)=\exp(-|p|^4)\) and assign the normalized row \(U^u X^w T_v h\) divided by its coefficient at zero. Each belongs to \(\ell^2\) on the frequency lattice, since the quartic decay dominates every quadratic. The span inclusion for every letter is exact with just one neighbor per letter. Every finite set of these rows is independent. Indeed their exponents after removal of the common quartic are polynomials of degree at most three. Distinct shifts \(v\) give distinct cubic terms \(4|p|^2\langle p,v\rangle\). At fixed shift, different \(u\) give distinct quadratic terms, and the remaining linear terms distinguish \(w\). Restrict to a single integral ray avoiding the finitely many vanishing leading differences and compare growth along it. This proves independence. All row supports are the entire frequency lattice.

This example is only a sharpness test for the abstract span and single-row counting argument. It is a complex row family on a graph, with no proof of a Euclidean placement in the same dimension. In particular it is not a stochastic comparison for the positive-gap data.

## 7. A further necessity at the putative endpoint

Let \(\mathcal B\) be the full skew Laurent algebra in \(X,U,T_1,\ldots,T_d\) over \(\mathbb F\) with (KF4), and \(\mathcal D\) its division ring of fractions, as in Section 2. In the ultrapower of the row sequence spaces consider sequences of sites whose distances from a chosen sequence of centers stay bounded on an ultrafilter-large set. Allow any fixed finite bound for each sequence. Let \(V\) be the left \(\mathcal D\)-span of the images of all these rows in the localization at \(\mathcal B\setminus\{0\}\).

If \(|B_k(x)|\le C(1+k)^{3d+1}\) uniformly, then
\[
                      \dim_{\mathcal D} V
               \ \le\ C(2d+6)^{3d+1}\,\frac{d!}{4^d}.
 \tag{KF10}
\]
Under compactness one can choose centers escaping to infinity for which \(V\ne0\).

Indeed any \(b\) independent generating rows in this division-ring span have a common finite distance bound \(R\) from the chosen centers. Apply the family of distinct words in (KF2) to each. All resulting vectors are independent over \(\mathbb F\), since a relation would group into a dependence over \(\mathcal D\), with nonzero coefficients whenever a group is nontrivial by the monomial basis. Independence in the localization implies independence before localization. For each fixed word length bound it therefore occurs at actual sites satisfying the distance bound. The row propagation inclusion gives
\[
 b(t+1)(2t^2+1)^d V_d(t)
          \le C(1+R+(2d+6)t+1)^{3d+1}.
\]
Taking leading coefficients using \(V_d(t)=2^d t^d/d!+O(t^{d-1})\) proves (KF10). The latter count follows by choosing the nonzero coordinates, their signs and positive absolute values of sum at most \(t\). For nontriviality, use KF to choose centers escaping every finite set with all monomials through increasing finite bounds independent. Their ultrapower row has zero left annihilator in \(\mathcal B\), so it survives localization. This is a restriction on all bounded neighborhoods of these moving centers together, in addition to the word count at an individual site.


## 8. Checks and limitations

[The finite checks](kernel_freedom_checks.py) enumerate the selected words and verify the exact exponent identity for a nondiagonal integral positive quadratic form. They find respectively 532, 3159 and 1458 distinct triples for \((d,t)=(1,3),(2,2),(4,1)\). They also test 6,160 instances of the normalized degree identities at signed fractional slopes using rational arithmetic, the extreme Vandermonde factors, and the Rolle recurrence used in KM. The formal recurrence extension, localization and ultrapower steps are arguments over infinite structures. These finite checks are not a substitute for their proof.
