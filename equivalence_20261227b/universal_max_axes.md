# Exact axial dichotomy on \(SU(2)\times S^1\)

27 December 2026. This note settles every parameter of the first-band example in [U, Sections 1–3](universal_max.md). It uses the quotient bound U1, the closed incidence argument of Section 4 there, and the exponential-pencil lemma U2. The proof below of the all-parameter statement does not use a group spectral-gap theorem.

## 1. Statement and the measured condition

Use the normalized infinitesimal generators of (U4)–(U5) on \(SU(2)\times S^1\). For unit vectors \(v,a\in\mathbb R^3\), put
\[
            \Delta=J^2+J_v^2+b H J_a+H^2,\qquad 0<b<1 .          \tag{A1}
\]
Use the complete cutoff \(\lambda\le1\) at an arbitrary single heat time \(\tau>0\). Its nonconstant modes are precisely the four quaternion coordinates and two circle coordinates, all of energy one. Require the stationary records of all lengths with one band factor per observed instant and strictly positive integer waits. The unital band isometry is unknown.

**Theorem A.** At any prescribed separation \(a_{\rm site}>0\), a bounded-jump reversible realization on a separated subset of a finite-dimensional Euclidean space exists **if and only if**
\[
                           |v\cdot a|=1,\qquad n\ge5.              \tag{A2}
\]
If \(|v\cdot a|<1\), every countably atomic comparison, even without completeness on the hidden spectrum, satisfies
\[
            \sup_y |B_{102k+76}(y)|\ \ge\ 8\cdot 2^k
                                    \qquad(k=0,1,2,\ldots).       \tag{A3}
\]
Here balls count edges in the actual support graph. The center may depend on \(k\). Within (A1), [U4](universal_max.md) recovers \(|v\cdot a|\) from one fourth tensor of unit waits and the band data. Thus (A2) can be tested without a supplied factor decomposition. This is a test of feasibility of the **full** positive-gap protocol under the stated family hypothesis.

At \(|v\cdot a|=1\), the proof of the sharp threshold is already in [U, Section 3](universal_max.md), using [IH](../dimensions_20261227/duality_max_indefinite.md) for necessity and [D](../dimensions_20261227/duality_max.md) for sufficiency. Changing the sign of the circle parameter reverses the sign of the coupling if necessary. The remaining proof treats every nonparallel axis, including the perpendicular one.

Rotate coordinates and choose the sign of \(v\) so that \(a=e_z\), \(v=u e_x+c e_z\), \(0\le c<1\), \(u=\sqrt{1-c^2}>0\). On a spin-\(j\) coefficient block and fixed left index, omit scalar terms from the exponent and use
\[
        Q=(uJ_x+cJ_z)^2,\qquad B=bJ_z,\qquad
        F_h=\exp[-\tau(Q+(m+h)B)],\qquad h=0,\pm1,\pm2.            \tag{A4}
\]
Here \(m\) is the circle frequency. When \(c=0\) we use one invariant subspace specified below. With \(z_{\rm circ}=e^{i\theta}\), the letters \(K,M_{z_{\rm circ}}K,M_{\bar z_{\rm circ}}K\) give the following five words returning to the same circle frequency:
\[
    L_0=F_0,\qquad L_{\pm1}=F_{\pm1}F_0,\qquad
    L_{\pm2}=F_{\pm1}F_{\pm2}F_{\pm1}F_0 .                         \tag{A5}
\]
For the last two take the two steps in the indicated direction followed by two in the opposite direction. Their costs in observed letters are \(1,2,4\) respectively. Omitted scalar factors are nonzero. For a vector \(\xi\), denote by \(W_l(\xi)\) the span of products of the five words of total cost at most \(l\) applied to \(\xi\), including the empty product.

We prove that for each \(k\) there is a block, in fact one at every sufficiently large positive \(m\) at a suitable spin, such that
\[
       \dim W_{102k+76}(\xi)\ \ge\ 8\cdot 2^k
                                 \quad\text{for every }\xi\ne0.   \tag{A6}
\]
By (U8) all these blocks are reached. The block map intertwines the five short operators. A nonzero projection of some atomic row exists by totality. The proof of U1 with the indicated individual costs proves (A3). It is important that no step here needs to prepare the projected vector from the unit in bounded time.

## 2. Prime-dimensional pencils and rational independence of branches

Let \(p\ge5\) be any odd prime. We use the eigenvalues of \(Q+sB\) as algebraic functions of the complex variable \(s\). Near positive infinity they have Laurent series with linear leading terms given by the distinct slopes of \(B\). Index the branches in order of increasing slopes. All continuations are bounded near every finite complex point by the polynomial matrix itself. The monodromy group acts on the branches by continuation around loops avoiding the finite discriminant set. In particular a sum over one orbit is single-valued with removable finite singularities. Its growth at infinity is \(O(1+|s|)\), so that sum is affine.

**Oblique axes, \(0<c<1\).** Use the full integer spin \(j=(p-1)/2\). In the \(J_v\)-weight basis the pencil is tridiagonal with all consecutive off-diagonal entries nonzero for real \(s\ne0\), by \(u>0\) and (U5). Its spectrum is simple there since an eigenvector of such a tridiagonal matrix is determined by its first entry. At zero the positive double eigenvalues \(r^2\), \(r=1,\ldots,j\), have first derivatives \(\pm b c r\). Indeed the two weights \(r,-r\) differ by at least two, so the transverse linear generator has no entry between them. On the isolated two-dimensional block the matrix is \(r^2 I+s\,\mathrm{diag}(b c r,-b c r)+O(s^2)\) in an analytic frame. Such a frame follows by projecting the two original vectors with the isolated cluster projection. Dividing off \(s\) after subtraction of \(r^2 I\) gives simple analytic branches. Thus the ordered positions interchange within each pair on crossing zero, with the lowest position unchanged.

Start at large positive \(s\), continue along the real axis to large negative \(s\) with small detours where needed, then return along a large semicircle. The continuation at infinity preserves slope labels. The permutation on indices \(0,\ldots,p-1\) is therefore reversal composed with the swaps \((1\,2),(3\,4),\ldots,(p-2\,\,p-1)\). This is a single cycle. Starting at zero, its successive images alternate between the descending positive even indices \(p-1,p-3,\ldots,2\) and ascending odd indices \(1,3,\ldots,p-2\), then return to zero.

**Perpendicular axes, \(c=0\).** Use the half-integer spin \(j=p-1/2\). As \(Q=J_x^2\) changes the \(J_z\) weight by zero or two, take the invariant chain
\[
                    r_i=-j+2i,\qquad 0\le i<p .
\]
Throughout the real axis the restricted pencil is an irreducible symmetric tridiagonal matrix and has simple eigenvalues, including at zero. Continuation around the same real path and semicircle acts by reversal, with no swaps. Let \(S\) be any monodromy orbit. The coefficient of \(s\) in its affine eigenvalue sum is
\[
                       b\sum_{i\in S} r_i=-b|S|/2
\]
because \(S\) is reversal-invariant and \(r_i+r_{p-1-i}=-1\). At \(s=0\), the eigenvalues in the chain are exactly \((l+1/2)^2\) for \(0\le l<p\), since there are \(p\) possible values and the restricted spectrum is simple. The derivative of every branch except the lowest is zero at zero. In the full space the \(J_x\)-weights \(\pm(l+1/2)\) differ by at least three for \(l>0\), and \(J_z\) has only nearest-weight entries in that basis. The compression of \(B\) to the corresponding double eigenspace is zero. The derivative of the lowest branch must therefore be the entire trace derivative \(-bp/2\). Comparing the affine slope at zero and infinity forces \(|S|=p\) for a nonempty orbit.

**Several shifts.** In both cases the monodromy is transitive on \(p\) branches. It contains a \(p\)-cycle, by orbit-stabilizer and Cauchy's theorem for a group of order divisible by \(p\). On rational coefficient vectors of coordinate sum zero this action is irreducible. Indeed already the \(p\)-cycle has irreducible minimal polynomial \(1+x+\cdots+x^{p-1}\) there, by Eisenstein after translation. The branch set at finite points with nonidentity local permutation is nonempty. Otherwise small loops at finite discriminant points would all act trivially, hence so would the whole monodromy.

For any finite list of distinct integer shifts \(h\), take the simultaneous continuation on the complement of the union of shifted discriminant sets. Its projection onto each individual monodromy group is onto, since paths can avoid the extra finite set. The rational zero-sum modules of different shifts are pairwise nonisomorphic. Their nontrivial finite branch sets are different translates of the same nonempty finite set. A small loop at a point belonging to just one of two such branch sets acts nontrivially on one module and trivially on the other. The permutation action on the zero-sum module is faithful.

Let \(\lambda_i(s)\) be the selected branches. The map from the direct sum of these rational modules to algebraic germs modulo constants given by summing the corresponding combinations of \(\lambda_i(s+h)\) is equivariant. Its kernel is invariant and contains no full summand since the slopes within a summand are distinct. It must be zero. Indeed a nonzero invariant kernel of finite dimension would contain a minimal nonzero invariant subspace. Every nonzero coordinate projection of that subspace is an isomorphism onto the corresponding irreducible module. Pairwise inequivalence permits only one such projection. We have proved the strengthened version of (U13):
\[
     \sum_{h,i} n_{hi}\lambda_i(s+h)\ \text{constant},\qquad
     n_{hi}\in\mathbb Z,\qquad \sum_i n_{hi}=0\ \text{for each }h
                     \quad\Longrightarrow\quad n_{hi}=0.         \tag{A7}
\]

## 3. What may be specialized at large frequency

For fixed \(l,M,p\), call a tuple of the five matrices \(F_h\) bad if \(\dim W_l(\xi)<M\) for at least one nonzero complex vector \(\xi\). This is a closed algebraic condition. Impose the vanishing of the size-\(M\) minors of the matrix of the finitely many word vectors on the product with projective \(\xi\)-space. Projecting gives a closed set by projectivity, as in [U, Section 4](universal_max.md). Each word vector has its own fixed multidegree in the five matrices. Thus the bad set is invariant under independent nonzero scalings of the \(F_h\) and has multihomogeneous defining equations.

Suppose the tuple is bad for infinitely many positive integers \(m\) in (A4). By (A7) and the proof of [Lemma U2](universal_max.md), **for every sufficiently large real \(s\)** the tuple remains bad when the eigenvalue factors of each \(Q+(s+h)B\) are replaced by any independent scalars. To recall the argument, each defining polynomial becomes a finite sum of algebraic coefficients times exponentials of sums of eigenvalue branches. Grouping by real slope at infinity gives analytic coefficients in \(1/s\) times real exponentials. Infinitely many positive integer zeros force the whole germ to vanish by its largest surviving slope. Distinct multi-indices have exponents differing by nonconstant algebraic functions by (A7). The exponential independence argument of U2 then makes all coefficients vanish individually, so the five sets of eigenvalue factors are free. This proof works unchanged with five shifts. It applies for each fixed \(\tau>0\).

We will contradict this conclusion using real scalar choices and a simultaneous change of basis, which also preserves badness. In this auxiliary matrix test some scalar choices can be zero. They are substitutions in polynomial identities and do not prescribe zero heat eigenvalues. All actual blocks used to conclude (A6) have the original positive time and integer circle frequency.

## 4. A triangular limit of the changes of basis

Work first on the full spin-\(j\) space, also in the perpendicular case. Write \(N=J_x+iJ_y\), \(D_s=s^{J_z}\) for \(s>0\), and let \(V_s\) be the real orthogonal matrix of normalized eigenvectors of \(Q+sB\) tending to the identity as \(s\to+\infty\). It is analytic in \(1/s\) near zero by the simple eigenvalues of \(B\). For any matrix \(R\) write \(\widehat R=D_s V_s^{-1}R V_s D_s^{-1}\).

**Leading terms of the three generators.** The limits
\[
         X=\lim_{s\to\infty}s^{-1}\widehat J_x,\qquad
         Y=\lim_{s\to\infty}s^{-1}\widehat J_y,\qquad
         Z=\lim_{s\to\infty}s^{-1}\widehat J_z
\]
exist and are polynomials in \(N\) with zero constant terms. Here all limits are at a **fixed finite spin**. We justify the degree control, since entrywise convergence of \(V_s\) alone would not justify this assertion.

Let \(\mathcal D_q\) be the span of words of length at most \(q\) in \(J_z,N,N^*\). The commutation identities of (U5) give \([\mathcal D_q,\mathcal D_r]\subset\mathcal D_{q+r-1}\) for \(q,r\ge1\) by the derivation rule. Each word has a definite weight displacement, the number of \(N\)'s minus the number of \(N^*\)'s. Taking a particular displacement preserves \(\mathcal D_q\). In \(\mathcal D_q\) the displacement \(q\) part is a multiple of \(N^q\).

Set \(\epsilon=1/s\). To any desired Taylor order one can diagonalize \(B+\epsilon Q\) by successive right multiplications of its eigenvector frame by \(\exp(\epsilon^r L_r)\), \(r=1,2,\ldots\), starting at the identity. The matrices \(L_r\) can be taken real skew-symmetric in \(\mathcal D_{r+1}\). Inductively the coefficient of order \(h\) in the conjugated pencil belongs to \(\mathcal D_{h+1}\), initially true at orders zero and one. Commutation with \(\epsilon^r L_r\) raises the order by \(r\) and the degree bound by at most \(r\). To remove the order-\(r\) off-diagonal part, solve \([B,L_r]\) equal to its negative. This divides each nonzero displacement \(d\) by \(bd\), so it preserves the required degree and gives the asserted skew symmetry. The finite-order orthogonal frame obtained this way agrees with \(V_s\) to the indicated order. Indeed the conjugated pencil differs from a diagonal one to the next order and the limiting diagonal is simple, so its normalized eigenvectors differ from the coordinate vectors by the next order, by the simple spectral projections.

The same commutator estimate applied to any single generator gives coefficient of order \(h\) in \(\mathcal D_{h+1}\) after conjugation by \(V_s\). Conjugation by \(D_s\) scales displacement \(d\) by \(s^d\). After the additional factor \(s^{-1}\), only \(d=h+1\) can survive. Only finitely many orders are needed since displacement never exceeds \(2j\). This proves the polynomial limits, with linear terms \(X=N/2+\cdots,\ iY=N/2+\cdots\), and \(Z\) starting at degree two.

**Computing the limit.** For a formal variable \(\zeta\) representing \(N\), work modulo \(\zeta^{2j+1}\). Put \(W=uX+cZ\). The Casimir identity, the diagonal pencil, and the commutator \([Q+sB,J_v]=s b u i J_y\) give
\[
           X^2+Y^2+Z^2=0,\qquad W^2+b Z=0,\qquad
                               \zeta W'=u iY .                     \tag{A8}
\]
For the last equation use \(s^{-1}\widehat{Q+sB}\to bJ_z\), and \([J_z,N^r]=rN^r\). Consequently
\[
       (\zeta W')^2=W^2(1+2c W/b+W^2/b^2),\qquad W=u\zeta/2+\cdots .
\]
Define \(w=u\zeta/(2b)\) and \(D(w)=1-cw-u^2w^2/4\). The series \(W_*=b w/D(w)\) has the prescribed linear term and solves this equation by differentiation. It determines \(Z\) uniquely even in the truncated ring. In fact, changing the degree-\(r\) coefficient of \(W\), \(r\ge2\), changes the difference of the two sides first at degree \(r+1\) by \(2(r-1)(u/2)\) times that change. Hence \(W=W_*\) through degree \(2j-1\), enough for \(W^2\) through degree \(2j\). Thus \(Z=-b w^2/D(w)^2\).

Let \(P_*(\zeta)\) be the analytic germ at zero with
\[
                  P_*(0)=1,\qquad
                   \zeta P_*'(\zeta)/P_*(\zeta)=b w^2/D(w)^2 .
                                                                    \tag{A9}
\]
For a fixed shift \(h\) the relative eigenbasis satisfies
\[
            D_s V_s^{-1}V_{s+h}D_s^{-1}\ \longrightarrow\ P_*(N)^h .
                                                                    \tag{A10}
\]
Indeed the left side diagonalizes \(s^{-1}\widehat{Q+(s+h)B}\), tending to \(bJ_z+h b Z\). Its eigenvalues tend to the distinct diagonal entries of \(bJ_z\). Equation (A9) gives
\[
                 P_*(N)^h J_z P_*(N)^{-h}=J_z+h Z .
\]
This limit eigenbasis has unit diagonal. The diagonal entries of the proposed relative basis also tend to one, since diagonal conjugation leaves them unchanged and both original eigenbases tend to the identity. The eigenvectors converge because each limiting simple eigenline has a nonzero coordinate at its designated position and this coordinate fixes the normalization. This proves (A10) without any assumption that the diagonal conjugations are uniformly bounded.

**The selected chain.** If \(c>0\), use \(z=N\) as the chain variable and \(P(z)=P_*(z)\). If \(c=0\), the series \(P_*\) is even, \(V_s\) preserves both parity chains, and we restrict (A10) to the chain of Section 2. Write \(z=N^2\) there and \(P_*(\zeta)=P(\zeta^2)\). In both cases a fixed positive rescaling of the weight basis identifies the selected space with \(\mathbb C[z]/(z^p)\), with \(z\) acting by multiplication. The basis vectors are \(e_i=z^i\), \(0\le i<p\). We use this polynomial convention in all subsequent limits.

The analytic series \(P\) has these properties.

1. It has constant coefficient one. For \(c>0\) its degree-one coefficient vanishes and all coefficients of degrees at least two are positive. For \(c=0\) all coefficients are positive.
2. \(P'/P=U/V\) with polynomials of degrees at most one and four respectively, \(V(0)=1\). This rational function has a double pole, so \(P\) is not rational.

For \(c>0\) this follows from (A9), since \(D(w)\) has two simple nonzero roots and \(D(w)^{-2}\) has positive Taylor coefficients. For \(c=0\) the formula in the chain variable is \(P'/P=(8b)^{-1}(1-z/(16b^2))^{-2}\). In either case positivity follows also by integrating the logarithmic derivative and exponentiating the resulting series. A rational function can have only simple poles in its logarithmic derivative.

## 5. A power-series growth lemma

Fix a series \(P\) with the two properties just established. For \(q>1\) put
\[
           H_q(z)=\frac{P(z)}{P(z/q)},\qquad
           \mathcal F_l(q)=\operatorname{span}_{\mathbb C}
               \left\{\prod_{i=0}^{l-1} H_q(q^{-i}z)^{e_i}:
                                             0\le e_i\le8\right\}.
\]
Here the exponents are integers. Call the order of a nonzero series its lowest nonzero degree. Let \(S_M=\{0,1,\ldots,M\}\) if \(P'(0)\ne0\), and \(S_M=\{0,2,3,\ldots,M\}\) otherwise.

**Lemma A1.** For \(M=8\cdot2^k\), \(l=2+3k\) and every sufficiently large \(q\), the space \(\mathcal F_l(q)\) contains series of every order in \(S_M\). Representatives can be taken with leading coefficient one and with finite coefficientwise limits as \(q\to+\infty\).

**Proof.** At \(l=2\), if \(P'(0)\ne0\), use powers through eight of \(H_q(z)-1\) with leading coefficients normalized. If \(P'(0)=0\), write \(P=1+p_2z^2+p_3z^3+\cdots\) with \(p_2,p_3>0\). Use
\[
       q^2(H_q(z/q)-1),\qquad (H_q(z)-1)-q^2(H_q(z/q)-1).
\]
Their orders are two and three and their leading coefficients tend to \(p_2,p_3\), respectively. Taking products gives all the required orders through eight within the allowed exponents. All limits here are coefficientwise.

Suppose the claim holds at \(M,l\). For each normalized representative \(f_{r,q}\) from the claim, \(q^r f_{r,q}(z/q)\) tends to \(z^r\). Multiplying by \(1\) or \(H_q(z)\) gives elements of \(\mathcal F_{l+1}(q)\) whose limits span
\[
              \mathcal E=\{A(z)+B(z)P(z):
                         A,B\in\operatorname{span}(z^r:r\in S_M)\}.
\]
This space has dimension \(2|S_M|\ge2M\) by nonrationality. Every nonzero member \(F=A+BP\) has order at most \(2M+4\). To see this assume \(A,B\ne0\), the other cases being immediate. The expression
\[
             BV F'-(B'V+BU)F=BV A'-(B'V+BU)A
\]
is a polynomial of degree at most \(2M+3\) and cannot vanish identically, since otherwise \((A/B)'/(A/B)=P'/P\), making \(P\) rational. The left side has order at least \(\operatorname{ord}F-1\), proving the bound. Row reduction of Taylor coefficients therefore provides at least \(2M\) distinct attained orders among \(0,\ldots,2M+4\). At most five orders are missing there. Every order of \(S_M\) is present because of the monomials.

Before lifting these limits to actual finite \(q\), add two more small-argument factors at indices \(l+1,l+2\). Their allowed products and linear combinations have limits, after scalar normalization, equal to \(z^r\) for \(r=0,2,3,4,5,6\). For \(P'(0)\ne0\) use powers of \(q^{l+1}(H_q(q^{-(l+1)}z)-1)\). Otherwise put \(x=q^{-(l+1)}z\) in the two expressions at the start of this proof and multiply them by \(q^{2(l+1)}\) and \(q^{3(l+1)}\) respectively. They tend to \(p_2z^2,p_3z^3\). Products through order six fit the exponent bound.

Given \(M<n\le2M\), at least one of \(n,n-2,n-3,n-4,n-5,n-6\) is attained in \(\mathcal E\). All are nonnegative as \(M\ge8\). The two extra factors therefore yield a series of order \(n\) in the limit. Thus limits of elements of \(\mathcal F_{l+3}(q)\) contain representatives of all orders in \(S_{2M}\). To pass to exact orders at finite \(q\), take the square matrix of these limiting representatives on just those coefficient positions. It is triangular with nonzero diagonal, so the corresponding finite-\(q\) matrices are invertible for all sufficiently large \(q\), with convergent inverses. Combine the representatives using these inverses to give the individual coefficient vectors. In the case with a missing degree one, that degree vanishes identically on the entire family. This proves the desired orders and the coefficientwise convergence required for the next induction. \(\square\)

## 6. Access from every nonzero vector

Fix \(M=8\cdot2^k\), take a prime \(p>M\), and use the corresponding block of Section 2. Choose \(q\) as in Lemma A1 for this \(k\). Put \(A e_i=q^i e_i\) on the chain. Let \(E_i=e_i e_i^{\mathsf T}\) denote the coordinate projector, with transpose indicating the coordinate row.

Assume for contradiction that (A6) fails at infinitely many positive integer frequencies. By Section 3, for all sufficiently large real \(s\) we may choose the five diagonal factors in their respective normalized eigenbases to be
\[
          A,\quad A^{-1},\quad E_0,\quad
                      I+E_{p-1},\quad I+E_{p-2}
           \quad\text{at shifts }0,1,2,-1,-2,\text{ respectively}.
                                                                    \tag{A11}
\]
Every such tuple is bad. Express it first in the \(V_s\) basis and then conjugate by the diagonal scaling \(D_s\) followed by the fixed change to the chain convention. Write \(T_h\) for the resulting relative basis in (A10), so \(T_h\to P^h\) as a multiplication operator modulo \(z^p\). In this basis the five matrices are
\[
 \begin{split}
       &F_0=A,\qquad F_1=T_1 A^{-1} T_1^{-1},
               \qquad F_2=T_2 E_0 T_2^{-1},\\
       &F_{-i}=I+T_{-i}E_{p-i} T_{-i}^{-1},\qquad i=1,2 .
 \end{split}                                                       \tag{A12}
\]
The first two words \(L_0,L_1\) tend to \(A\) and \(P A^{-1}P^{-1} A=H_q(z)\), respectively, using \(A f(z) A^{-1}=f(qz)\) for multiplication operators. These limits alone would have a common invariant line. The remaining short words are needed to handle vectors near the end of the chain.

**Two rank-one products.** In the linear spans at cost two and four respectively we have
\[
 \begin{split}
        U_1&=L_{-1}-L_0=(F_{-1}-I) A ,\\
        U_2&=L_{-2}-3L_{-1}+2L_0
            =F_{-1}(F_{-2}-I)F_{-1} A ,
 \end{split}
\]
where \(F_{-1}^2=3 F_{-1}-2I\). Set \(G_1=I,\ G_2=F_{-1}\). Then
\[
     L_2 U_i =
       \big(F_1 T_2 e_0\big)
       \underbrace{\big(e_0^{\mathsf T} T_2^{-1}F_1 A G_i
                                                T_{-i}e_{p-i}\big)}_{\chi_i}
       \big(e_{p-i}^{\mathsf T} T_{-i}^{-1}G_i A\big).
                                                                    \tag{A13}
\]
The middle scalar tends to zero, but is nonzero at every sufficiently large \(s\). To verify this before dividing, temporarily undo the two diagonal changes of basis, keeping just the real orthogonal basis \(V_s\). The \(T_h\) are then orthogonal and the \(F_h,A,G_i\) are symmetric by (A11). Transposition there makes nonvanishing of \(\chi_i\) equivalent to nonvanishing of
\[
                e_{p-i}^{\mathsf T} T_{-i}^{-1}G_i A F_1 T_2 e_0.
\]
Both expressions are single entries of matrix products. Conjugating back by the diagonal changes only multiplies each by a nonzero scalar, so this equivalence still holds. The transposed expression now tends to the coefficient of degree \(p-i\) in
\[
                                  P(z)^{i+1}P(qz).
\]
Indeed \(A F_1\to P(qz)P(z)^{-1}\), and for \(i=2\) the correction in \(G_2\) has limiting image in the top line \(\mathbb C e_{p-1}\), killed by \(e_{p-2}^{\mathsf T}P^2\). The displayed coefficient is strictly positive by Section 4, since \(p-i\ge2\). This proves the required nonvanishing.

Divide (A13) by its own \(\chi_i\), which is allowed in a span of word vectors at that \(s\). The two normalized operators, each of cost at most eight, converge to
\[
       R_i=w_*\,e_{p-i}^{\mathsf T}P(z)^i A,\qquad
                         w_*=P A^{-1}P e_0,\qquad i=1,2 .          \tag{A14}
\]
The vector \(w_*\) has constant coefficient one. Thus \(R_1\) maps a nonzero vector supported just at the top index to a nonzero multiple of \(w_*\). The operator \(R_2\) does the same for vectors of order \(p-2\), independently of their top coefficient. Normalizing **before** taking the limit avoids the spurious common invariant line of the triangular limits.

**Rank in the limiting tuple.** Let \(l=2+3k\). By multiplying the two limiting letters \(H_q(z)\) and \(A\) in words
\[
                  H_q(z)^{e_0}A\,H_q(z)^{e_1}A\cdots
                                      H_q(z)^{e_{l-1}}A,\qquad
                                      0\le e_i\le8 ,
\]
one obtains, at cost at most \(17l\), the span of
\[
                      f(q^{l-1}z) A^l,\qquad f\in\mathcal F_l(q).
\]
The scalar substitution does not change orders. For a nonzero input \(\xi\), let \(d=p-1-\operatorname{ord}\xi\) be the number of available upward shifts before reaching the top. If \(d\ge M\), applying the representatives of orders in \(S_M\) gives at least \(M\) vectors with distinct leading orders. If \(d<M\) and \(d\in S_M\), use a representative of order \(d\) and then \(R_1\), obtaining a nonzero multiple of \(w_*\). The only missing case is \(d=1\) when the structural linear coefficient is absent, handled directly by \(R_2\). In both short cases use the preceding large-\(d\) argument on \(w_*\), since \(p-1\ge M\). This proves the uniform lower bound \(M\) at cost
\[
                            34l+8=102k+76 .
\]

For clarity, passing to the limit is justified even though the two normalizing scalars in (A13) may be arbitrarily small. At each \(s\) take a unit vector in the **scaled** coordinates witnessing badness. The word vectors obtained using \(A,L_1,\chi_i^{-1}L_2 U_i\) at costs \(1,2,8\) are in the original span of the same or smaller cost. Every size-\(M\) minor of these vectors vanishes. Along a sequence \(s\to+\infty\) the unit vectors have a convergent subsequence to a nonzero vector. All the normalized matrices have the asserted finite limits. The minors still vanish there, contradicting the rank just proved. Thus (A6) holds for all sufficiently large positive integer \(m\) at the selected spin. Equations (A3) and (A2) follow. \(\square\)

## 7. Scope

The large-frequency calculations are tests of a polynomial identity implied by rank failure. They do not vary the physical heat time, send the discrete spacing to zero, introduce simultaneous observations, or use an inverse step on any observed chain. The quotient vectors arise from totality of the measured row representation. The two rank-one products use scalar multiples and sums of actual positive-gap words inside the rank test.

The distinction concerns more than one isolated homogeneous example. The same impossibility proof works for left-invariant metrics of the form
\[
            d_1 J^2+d_2 J_v^2+d_3 H J_a+d_4 H^2
\]
on \(SU(2)\times S^1\), with a positive cometric, \(d_2d_3\ne0\), \(a\) not parallel to \(v\), and a complete cutoff containing the fundamental coefficient space at \(m=0\) and the circle phases. Omit the scalar terms in each block. Divide the pencil by \(d_2\) and orient \(a\) to give \(b=|d_3/d_2|>0\). This changes the common real exponential coefficient to \(-\tau d_2\), still nonzero, which suffices in the slope and independence argument. All chosen quotient blocks are reached by the stated probes. The obstruction also applies on \(SO(3)\times S^1\) with any band reaching all integer spin blocks and containing the circle phases. The oblique case already uses integer spins. The following replacement for the perpendicular chain completes that assertion.

## 8. An integer-spin perpendicular chain

For \(c=0\) take integer spin \(j=p-1\) and restrict to the \(p\)-dimensional chain of \(J_z\) weights \(-j,-j+2,\ldots,j\). Again the pencil \(J_x^2+s bJ_z\) is irreducible symmetric tridiagonal for real \(s\). Its simple spectrum at zero is exactly \(r^2\), \(0\le r\le j\), since these are all \(p\) possible values on the full space. Write \(D=j(j+1)\). The coefficients of \(s^2\) on the corresponding branches at zero are
\[
        a_0=-b^2D/2,\qquad
        a_1=b^2\left(D/2-(D-2)/12\right),\qquad
        a_r=\frac{b^2(D+r^2)}{2(4r^2-1)}\quad(2\le r\le j).
                                                                    \tag{A15}
\]
To verify this, use the \(J_x\)-weight basis in the full representation. The perturbation \(bJ_z\) connects only neighboring weights. It preserves the selected parity chain and the orthogonal projection to each \(J_x^2\) eigenspace preserves that chain as well. Thus the squared norms of the projected images in the ordinary simple-eigenvalue perturbation formula on the chain can be computed in the full space. At \(r=0\) the entire image has squared norm \(b^2D/2\) and lies at energy one. The energy-one line of the chain therefore couples back to zero with this same squared norm. Its squared norm toward energy four is \(b^2(D-2)/4\), as the two signs go to different weights. For \(r\ge2\), the two squared norms toward \((r\pm1)^2\) are \(b^2[D-r(r\pm1)]/4\), again because the two signs have disjoint targets. Dividing by the corresponding signed energy differences and adding gives (A15).

Exactly one coefficient is negative and the sum is zero by the affine trace. No nonempty proper subset can therefore have zero sum of these coefficients. A monodromy orbit gives an affine sum of eigenvalue branches and would have zero coefficient of \(s^2\). This proves transitivity and supplies (A7) by the same prime-dimensional argument. All subsequent steps use only \(z=N^2\) on a chain of length \(p\) and apply without further change.

## 9. Finite diagnostics

The [matrix and series checks](universal_max_axes_checks.py) compare the relative eigenbases and the normalized rank-one products with (A10) and (A14) at real auxiliary argument \(10^6\), for \(p=5,7\), \(b=7/10\) and cosines \(3/5,0\). These calculations use 220 decimal digits to accommodate the small normalizing scalars. The series test certifies ranks 64 and 65 over the rationals modulo \(z^{65}\) at \(q=17\) and depth eleven, by nonzero minors after reduction modulo a prime. It also checks the signs and trace in (A15) by rational arithmetic. These checks test finite identities and normalizations. The all-parameter and unbounded-rank assertions rest on the proofs above.
