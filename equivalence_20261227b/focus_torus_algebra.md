# Exact separator ranks in every direction of the twisted monomial algebra

The heat-only boundary argument of [CB](compact_sharp_cuts.md) uses the discrete eigenvalue equation on a finite set. The shift \(T_v\) and central weight \(X^w\) need not themselves be observed local operators. The argument below transports **arbitrary Laurent polynomials of these operations** to the same boundary by a matrix pencil. Its leading matrix may be singular. Reversibility removes precisely the singular directions without a bound on their number. A second argument gives a full hierarchy of upper and lower localized ranks in the critical dimension.

## 1. Setting

Take the full signed basis phases of a flat \(d\)-torus at one positive step, \(d\ge1\), with compact multiplication errors on the whole reached space. Use the stationary reversible atomic comparison of [KF](../dimensions_20261227/kernel_freedom.md), with a common finite degree bound. The latter follows in particular from positive Euclidean separation and a finite jump bound. Use the rows \(h_x=U_{\rm obs}^*(\mathbf1_x/\pi_x)\), where \(U_{\rm obs}\) denotes the observed isometry. On unrestricted Fourier sequences write
\[
 U(p)=e^{-Q(p)},\qquad X^w(p)=e^{2D(p,w)},\qquad
       (T_v h)(p)=h(p-v),\qquad A_{b,v,w}=U^bX^wT_v .
\]
The time factor is included in the positive quadratic \(Q\) with associated symmetric form \(D\). The operators multiply as the integer group \(\Gamma\) up to nonzero scalar factors,
\[
        (b,v,w)(b',v',w')=(b+b',v+v',w+w'+b'v).
\]
Set
\[
       m=3d+1,\qquad
       C_r=\{(b,v,w):|b|\le r,\ \|v\|_\infty\le r,\
                                           \|w\|_\infty\le r^2\}.
\]
Here \(C_r\) is a set of formal labels, and \(B_r(x)\) is a physical support ball. Use the two-sided monomial algebra \(\mathscr A\) with finite Laurent sums of the \(A_g\) as formal elements. It has no zero divisors by the leading term in the two-sided lexicographic order on \(b,v,w\), in which multiplication preserves the first differing coordinate. Positive words use the letters \(T_\nu U\) for \(\nu=0,\pm e_i\). Every resulting operator acts on the site rows by a scalar matrix of propagation at most its length, by the observed adjoint identities. For the unit letter \(U h_y=\sum P(y,z)h_z\).

The following elementary consequence of the positive word cone will be used on both sides. There is a constant \(D_d\) such that for \(r\ge1\) and sufficiently large even \(M\) of order \(D_dr\),
\[
                  A_g U^M,\qquad U^M A_g\qquad (g\in C_r)        \tag{A1}
\]
are nonzero scalar multiples of positive words of lengths at most \(M+r\). Indeed their labels are \((M+b,v,w+Mv)\) and \((M+b,v,w)\), respectively. Every \((N,v,w')\) with \(|v|_1\le c_d N,\ \|w'\|_\infty\le c_d N^2\) is reached for sufficiently large \(N\) by [CE, Section 2](compact_equality.md). Taking \(D_d\) large gives these inequalities simultaneously. The first assertion of (A1) is used to move a relation to the boundary. The second is used to count independent rows. No inverse of an atomic step is taken.

## 2. A matrix pencil on a finite set

Let \(A\) be any nonzero finite linear combination of monomials indexed by \(C_r\). The operator may have negative time powers. Put \(l=M+\lceil r\rceil\), with \(M\) as in (A1). Then there is a scalar matrix \(T\) on sites with propagation at most \(l\) satisfying
\[
                       A (P^M h)_y=(T h)_y .                    \tag{A2}
\]
Here \(h\) denotes the column of all row vectors and the physical matrices mix entries of this column. The identity follows from \(P^M h=U^M h\) and the first assertion of (A1).

For any finite \(S\) put \(B=\partial_l S=\{z\notin S:\operatorname{dist}(z,S)\le l\}\). Pass to counting coordinates by replacing \(h_y\) by \(\sqrt{\pi_y}h_y\) and conjugating the two physical matrices accordingly. This does not affect linear ranks. In this convention \(P=P^*\). Let \(Z_S\) be the range of \(G=(P^M)_{SS}\) in \(\mathbb C^S\). Then
\[
                 h_S\in Z_S\otimes \mathbb C^{\mathbb Z^d}       \tag{A3}
\]
with only the finite index \(S\) involved in this tensor product. Indeed \(G\) is positive semidefinite because \(M\) is even. Any \(v\in\ker G\), extended by zero, satisfies \(P^{M/2}v=0\). Thus \(U^{M/2}(v^* h_S)=0\) by self-adjointness and the unit-letter equation, giving \(v^* h_S=0\) by smooth injectivity. This is valid even if the global atomic null space is infinite dimensional.

Use isometric coordinates on \(Z_S\), with inclusion \(J\). If this space is zero the interior rows vanish. Otherwise put \(a=J^* h_S,\ G_0=J^* G J,\ T_0=J^*T_{SS}J\). The equations in \(S\) give
\[
        (A G_0-T_0)a
               =(J^*T_{SB}-A J^*(P^M)_{SB})h_B.
\]
The matrix \(Z G_0-T_0\) in one indeterminate has nonzero determinant \(d(Z)\) because \(G_0\) is positive definite. Its adjugate gives
\[
                     d(A)h_S=C(A) h_B,\qquad
                           \deg d,\deg C\le |S| .                \tag{A4}
\]
The entries of \(C\) and all formulas here are scalar polynomials in this one formal operator \(A\). No invertibility of \(d(A)\) on any actual sequence space is needed. In particular (A4) holds for a pure central multiplier or a pure translation, cases where the positive-degree argument in CB would not have given a local scalar matrix for \(A\) itself.

## 3. Uniform finite tests with arbitrarily long powers

**Theorem TA.** Fix integers \(r,R\ge1,\ L\ge0\). There is a root \(x\) outside any prescribed finite set such that the following holds simultaneously for every \(1\le t\le R\), every finite
\[
                  B_{D'_d t}(x)\subseteq S\subseteq B_{D'_d R}(x)
\]
and every nonscalar Laurent polynomial \(A\) supported in \(C_r\). Here \(D'_d\) used as a constant in a radius is a sufficiently large number depending only on \(d\). The boundary \(\partial_l S\), with \(l\le D'_d r\), contains \(q\) rows whose lists \(A^j h_y,\ 0\le j\le L\), are jointly independent over \(\mathbb C\), with
\[
 \begin{array}{ll}
 q\ge c_d t^{m-1},&
    \text{if some monomial of } A\text{ has }(b,v)\ne0,\\
 q\ge c_d t^{m-2},&
    \text{if }A\text{ is purely central}.
 \end{array}                                                       \tag{A5}
\]
The selected rows may depend on the boundary and the operator. In particular the first bound holds for \(A=T_\nu\) and for arbitrary nonconstant polynomials in the signed translations alone. The second bound holds even for \(A\) a rational-coordinate generator \(X^{e_i}\) of the commutative weight algebra. No amplitude, coefficient support per row, or denominator hypothesis on the comparison is needed.

**Proof.** If the horizontal part \((b,v)\) has some nonzero entry on the support of \(A\), choose that coordinate, negating if necessary so that its maximum on the support is positive. The chosen coordinate is additive under group multiplication. In \(C_t\) retain the labels with that coordinate zero. If \(A\) is purely central, choose a signed central coordinate with positive maximum there and retain labels where it vanishes. Though a central coordinate is not in general additive, it is additive for left multiplication by central elements. The number of retained labels has the lower bound in (A5).

For each retained \(g\), put \(f_g=U^{M_t} A_g h_x\) using (A1) at radius \(t\). These vectors belong to the span of \(h_S\). Their labels are distinct, with a common value of the chosen signed coordinate. For any finitely supported list of polynomials \(p_g\), not all zero, the formal sum
\[
                        \sum_g p_g(A)U^{M_t} A_g                  \tag{A6}
\]
is nonzero. At the largest power used, its leading coordinate part is the product of the corresponding power of the maximal-coordinate part of \(A\) and a nonzero linear combination of distinct monomials. This is nonzero by the domain property, and smaller powers cannot meet that coordinate. This works for all complex choices of coefficients.

Take a maximal set of \(q'\) boundary rows with independent powers through \(L\). For every boundary row \(h_y\) there is an identity
\[
      d_y(A) h_y=\sum_{j=1}^{q'} p_{yj}(A)h_{z_j},
           \quad d_y\ne0,\qquad\deg d_y,\deg p_{yj}\le L,
\]
by maximality and independence, using \(d_y=1\) for a selected row. Multiplying (A4) by the product of these denominators gives \(d_*(A) f_g=\sum_j C_{gj}(A)h_{z_j}\) with all polynomial degrees at most \(|S|+L|B|\) and \(d_*\ne0\) formally. If there were more retained labels than \(q'\), scalar elimination over \(\mathbb C(Z)\) would give a nonzero left syzygy of this rectangular matrix with polynomial entries of degree at most \(q'(|S|+L|B|)\), by a maximal minor and one additional row. For rank zero use a coordinate vector. Consequently a nontrivial sum (A6) of degrees at most \((q'+1)(|S|+L|B|)\) would kill \(h_x\).

All \(|S|,|B|,q'\) have a common finite upper bound depending on the original degree bound and \(R,r,d\). Thus these degrees are bounded in advance independently of the selected operator or boundary. All monomials that could occur in (A6) lie in a fixed finite set by the group multiplication rule. Applying KF to this set at the outset yields one root for which no such relation is possible. This proves TA. \(\square\)

One can decrease the boundary width for a pure basis translation. If \(P\ge0\) as a quadratic form, (A2) for \(T_\nu\) holds with \(M=l=1\) by the single phase letter. For the kernel assertion (A3) use \(\langle v,Pv\rangle=0\Rightarrow Pv=0\). Thus the first bound applies to the actual one-edge boundary. Even without positivity of \(P\), the two-letter word with first shift \(\nu\) and the second idle gives \(U T_\nu U\), and the one with first idle and second shift \(\nu\) gives \(T_\nu U^2\). The latter yields \(M=l=2\) in this case. For \(X^\nu\), the return word \(T_\nu U T_{-\nu} U=e^{-Q(\nu)}X^\nu U^2\) gives \(M=l=2\) without a positivity assumption.

## 4. A simultaneous hierarchy on the pointed systems

One can take all directions of the group at once, without restricting to powers of a single polynomial. Use the pointed enlargements of [CE, Section 5](compact_equality.md) at roots with independence through increasing boxes as supplied by KF. Write \(\mathbb F\) for their scalar ultrapower field. Every ordinary finite graph ball is finite with the inherited degree and packing bounds. The rows are taken in the ultrapower of unrestricted sequence spaces. Work in the localization over the division ring \(\mathscr D\) of the twisted monomial algebra over \(\mathbb F\). The root survives, since any fixed finite monomial relation over \(\mathbb F\) would contradict the chosen independence on an ultrafilter-large set.

For a subgroup \(H\le \Gamma\) write
\[
  a_H=\operatorname{rank}_{\mathbb Z}\{(b,v):(b,v,w)\in H\},
   \qquad c_H=\operatorname{rank}_{\mathbb Z}(H\cap Z(\Gamma)),
   \qquad h=a_H+2c_H .
\]
Let \(\mathscr D_H\) denote the division subring generated by the monomials of \(H\) and the scalars. For a finite set of vertices \(S\) define \(r_H(S)\) to be the left dimension over \(\mathscr D_H\) of the span of their localized rows, inside the common \(\mathscr D\)-space. Thus torsion killed by the full localization is discarded before taking any of these ranks. Write \(B_j(S)\) for the \(j\)-neighborhood of the set.

**Theorem TAR.** In a separated placement in dimension \(n\), for each fixed subgroup \(H\), all \(t\ge1\), and any vertex \(x\) whose localized row is nonzero,
\[
 \begin{split}
       r_H(B_t(x))&\ge c_H' t^{m-h},\\
       r_H(S)&\le C_H'\inf_{j\ge1}
                        \frac{|B_{\lceil D'_d j\rceil}(S)|}{j^h}.
 \end{split}                                                     \tag{A7}
\]
If \(H\ne\{1\}\), a fixed width \(l_H\) works across **every** finite subset:
\[
      \operatorname{span}_{\mathscr D_H} h_S
         \ \subseteq\ \operatorname{span}_{\mathscr D_H} h_{\partial_{l_H}S}.
                                                                    \tag{A8}
\]
Consequently at \(n=m\), every ball about a surviving row and every fixed-width external boundary as in (A8) around that ball (inside a ball of comparable radius) has two-sided rank comparable to \(t^{m-h}\). More generally, if a finite \(S\) contains \(B_t(x)\) and the boundary in (A8) is covered by any finite collection of physical balls of radii \(r_i\ge1\), then
\[
                              \sum_i r_i^{n-h}\ge c_H'' t^{m-h}.
                                                                    \tag{A9}
\]
Constants can depend on \(H\), dimension and packing data. The pointed system is the same for all these assertions.

**Proof.** First \(|H\cap C_t|\asymp_H t^h\). For the upper bound, the horizontal coordinates lie in a lattice of rank \(a_H\) and, above each choice, the central coordinates in a coset of a lattice of rank \(c_H\). For the reverse choose lifts in \(H\) of independent horizontal generators and \(c_H\) independent central elements. Take the product in one fixed order with the former exponents between zero and \(\lfloor\epsilon t\rfloor\), and the latter through \(\lfloor\epsilon t^2\rfloor\). The central cross terms cost \(O_H(\epsilon^2t^2+\epsilon t)\), so small fixed \(\epsilon\) gives the assertion at large \(t\). All products differ by the horizontal and central independence.

The twisted group ring of \(H\) is an Ore domain. For instance the boxes \(H\cap C_t\) have a subsequence for which enlarging \(t\) by any prescribed bounded amount changes cardinality by a factor tending to one, by polynomial growth and telescoping. Multiplication on either side by a fixed finite support enlarges the box by just such an amount by the group law. Thus two left translates of the corresponding monomial span by nonzero polynomials have nontrivial intersection by dimension counting, and likewise for right translates. This proves both common multiple conditions exactly as in KF. Hence elements of \(\mathscr D_H\) admit common left denominators in the subgroup ring.

Write \(h_x\) also for a surviving localized row. Monomials \(A_g h_x\) at representatives of distinct left \(H\)-orbits \(Hg\) are independent over \(\mathscr D_H\). Clear a common left denominator. The resulting monomial sums have disjoint supports, and a nonzero element acts invertibly in the full division space. In the box \(C_j\), each orbit has at most \(O_H(j^h)\) elements, by taking differences \(g'g^{-1}\in C_{Cj}\cap H\). For the first inequality of (A7) take instead the positive word cone of lengths at most \(t\). It is contained in \(C_{C t}\) and has at least \(c t^m\) elements by CE, Section 2. Their actual row translates are in the scalar span of \(B_t(x)\). Taking representatives proves the lower inequality.

Conversely, from a maximal \(\mathscr D_H\)-independent row list in \(S\), take translates by every \(g\in H\cap C_j\). All are jointly independent over \(\mathbb F\), by the monomial basis in the subgroup ring. A common left multiplication by \(U^{M_j}\) preserves independence and converts every translate to a positive word by (A1). The resulting list lies in the scalar span of the indicated neighborhood. This proves the second inequality.

Finally choose any nonidentity \(g\in H\). Apply (A4) with \(A=A_g\) and \(l_H\) the width required in (A1). This finite argument passes to the pointed system by taking representatives of the finite set and enumerating its finite neighborhood. One can normalize \(d\) to be monic before taking the ultraproduct, fixing its degree on an ultrafilter-large set. The resulting \(d(A_g)\) is nonzero in \(\mathscr D_H\), since the group has no torsion and the distinct powers are distinct monomials. Division now proves (A8). Covering the boundary, using subadditivity of row rank and applying the upper inequality of (A7) at \(j=\lceil r_i\rceil\) in each ball gives (A9) by physical packing. \(\square\)

## 5. Positive pencils on the central variables

The pencil for a Laurent polynomial in Section 2 is not generally Hermitian. There is a useful positive refinement in all the commuting frequency variables at once.

Let \(p(U,X)=\sum_{b,w} c_{b,w} U^bX^w\) be any nonzero Laurent polynomial with real or complex coefficients, with \(|b|\le r,\ \|w\|_\infty\le r^2\). Put \(A=p^\dagger p\), where the dagger conjugates the coefficients and fixes \(U,X\). Thus the spectral multiplier of \(A\) on the smooth side is \(|p(e^{-Q(k)},e^{2D(k,e_1)},\ldots,e^{2D(k,e_d)})|^2\). One can arrange (A2) with even \(M\le l\le D'_d r\), \(T\) positive semidefinite, and the matrix
\[
                         G_0^{-1/2}T_0G_0^{-1/2}
\]
positive semidefinite on its whole compressed space, even if \(P\) has negative spectrum. In particular (A4) can be taken with \(d\) the product of **distinct linear factors with nonnegative real roots** \(Z-\lambda\). No root multiplicity enters, even for a highly degenerate finite corner.

To prove it, choose \(m_0\) sufficiently large of order \(r\). Each \(U^{m_0+b}X^w\) is a positive word followed in application order by one unit step, up to a nonzero scalar. Indeed use the forward cone at length \(m_0+b-1\) with zero total displacement, and apply the last \(U\) on the left, which leaves \(w\) unchanged. The resulting word is a product alternating heat and shifts with heat at **both** ends. Its scalar row matrix is a product alternating \(P\) and phase diagonals with \(P\) at both ends, with the composition order reversed by the row convention. The adjoint scalar matrix therefore represents the adjoint smooth word, since conjugate phase letters are available and \(P=P^*\) in counting coordinates. Omitted scalars are conjugated as well.

Take the corresponding linear combination \(J_p\) representing \(U^{m_0}p\), and use \(T=J_pJ_p^*\) with \(M=2m_0\). The two smooth operators commute and their product is \(U^{2m_0} A\). Its scalar row identity has propagation at most \(l=2(m_0+r)=O_d(r)\). For support with \(b\le0\) one can take \(l=M\). On the common compressed space of Section 2 the leading form is positive definite. Diagonalizing the displayed Hermitian matrix gives the solution on each eigenspace by multiplication by \(Z-\lambda\), with scalar affine boundary terms. Clearing the distinct factors proves the assertion. In particular \(p=X^w\) has the equal-width version without any shift of the physical time.

## 6. Consequences specific to the four-torus

At \(n=13\), pass to the pointed system as above. The exponent in each column below is a two-sided growth order for the indicated rank on all large balls centered at any surviving row and also on their external boundaries of a fixed sufficiently large thickness.
 
| Subgroup determining the division ring | Weighted dimension \(h\) | Rank exponent \(13-h\) |
|---|---:|---:|
| \(U\) alone or one basis translation alone | 1 | 12 |
| One central coordinate \(X_i\) | 2 | 11 |
| All four \(X_i\) | 8 | 5 |
| \(U\) and all \(X_i\) | 9 | 4 |
| All four \(T_i\) and all \(X_i\) | 12 | 1 |
| \(U,T_1,\ldots,T_s\) and their commutators, \(1\le s\le4\) | \(1+3s\) | \(12-3s\) |

At \(n=14\) the same lower exponents apply and each upper exponent can increase by at most one. For example, over the division ring generated by all four \(T_i,X_i\), all the localized rows of an arbitrary radius-\(R\) ball have rank \(O(R)\) in dimension 13, and every cut surrounding a comparable inner ball has rank at least \(cR\) in that same division space. This statement allows completely dense Fourier or central support. It does not force an order bound on the rational expressions of individual rows in a chosen basis. It therefore does not yet imply an exclusion of dimension 13 or 14.
