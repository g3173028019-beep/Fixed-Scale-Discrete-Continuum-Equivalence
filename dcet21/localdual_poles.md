# Genuine angular poles cost at least half of the axial lattice

**Main conclusion.** Section 6 proves the sharp threshold \(3/2\) for arbitrary Laurent-independent eigenphases, including sources where the joint angular differential rank is not prescribed. The first five sections give the complete argument for algebraic poles of total transverse degree at least two and the simpler case of a full-rank patch.

## 1. Removing the Laurent assumption

In the setting of [LE](localdual_extreme.md), let \(U=(U_1,\ldots,U_s)\) be the complex eigenphases and let the source be smooth with normalized Riemannian volume. Let \(X\) be the joint graph of a full scalar local operator dual, \(o\) its unit root, and \(W_R\) its smooth word space through length \(R\) under the Laplacian \(L\) and the original embedding multiplications, applied to the unit.

**Theorem LP.** Assume the phase map has differential rank \(s\) at one point. If
\[
                     \liminf_{R\to\infty}
                         |B_X(o,R)|/h_s(R)<3/2,                   \tag{LP1}
\]
then \(d=s\), \(U\) is an angular diffeomorphism onto the torus, every specified embedding observable is axial, normalized volume is Haar and the cometric is axial of the form (LE4). This includes the four-dimensional classification LE5. Conversely any such system admits the scalar Fourier model with axial graph. The strict threshold \(3/2\) is optimal already on four-manifolds with a complete angular cutoff by [LV, Section 4](localdual_volume.md).

The same implication holds with \(\dim W_R\) in place of \(|B_X(o,R)|\), without positing a prior scalar representation. Indeed every root word lies in the indicated ball in any actual dual, and the proof uses only these words. Unlike the unconditional \(7/6\) theorem LE7–8, this proof uses joint angular rank somewhere. If only \(d=s\) and Laurent independence are assumed, (LP1) itself still gives the angular rank, by the argument below.

### Reduction to a smooth angular torus

Full phase rank somewhere implies Laurent independence. By [AE4](audit_extreme.md), or the argument of LE7, each specified embedding observable \(x_i\) equals an axial Laurent polynomial \(P_i(U)\) on a common open set \(D(U)\ne0\), for a nonzero Laurent polynomial \(D\). To recall the argument, if there is no identity \(D_i(U)x_i=P_i'(U)\), then \(A_R(U)+x_i A_{R-1}(U)\) already has asymptotic ratio two. If the reduced denominator is nonconstant, the powers of \(x_i\) add at least \(h_s(R)/2+o(R^s)\) dimensions by the one-variable width argument of LE7 with \(c=1\). A high Laurent frequency on that open set produces the same excess by the signed support formula of AE4, clearing powers of the common denominator in any relation. These arguments apply directly to the smooth words, irrespective of the existence of a scalar presentation.

On this nonempty open set \(x=P(U)\), so \(U\) has differential rank \(d\) and \(d\le s\). Thus \(d=s\) under either hypothesis. The same derivative relation holds on the closure. At every point of that closure \(U\) is therefore a local diffeomorphism, so the complement of the zero set of \(D(U)\) is dense on a neighborhood there. This proves the closure is open. Connectedness now gives \(x=P(U)\) globally, so \(U\) is a diffeomorphism to the torus by the embedding property and compactness.

The phases being eigenfunctions, the angles \(\theta_j\) are locally harmonic and the angular cometric \(A\) has constant positive diagonal. On \(Z_j=e^{i\theta_j}\) and Laurent monomials \(Z^p\), the Laplacian is given by
\[
        L=\sum_{i,j}A_{ij}(Z)D_iD_j,\qquad D_i=Z_i\partial_{Z_i},
         \qquad L Z^p=(p^\top A(Z)p)Z^p .                         \tag{LP2}
\]
The differential expression agrees with its complex rational version on every open patch where its coefficients are rational. A multiplication by \(A_{ij}\) has bounded word cost: use the double commutator to extract the signed phase gradient product, then multiply by the inverse phases. If an entry had no representation as a rational function on some dense open set, the two word families \(A_R(U), A_{R-c}(U)A_{ij}\) with that fixed cost \(c\) would again give asymptotic ratio two. Hence all entries are rational. Their restrictions to the real torus wherever the denominators do not vanish extend smoothly everywhere by the original geometry. All word vectors are represented by rational functions. A formal linear independence assertion for them implies actual independence by restriction to this open dense subset. We show that any genuine pole would violate (LP1).

## 2. Two sheets over the same transverse variables

Assume an entry is not Laurent. In the Laurent polynomial ring in \(Z\) take reduced fractions for the entries of \(A\). Some irreducible denominator involves a variable with positive width, say \(Z_s=z\). Write \(u=(Z_1,\ldots,Z_{s-1})\) and \(K=\mathbb C(u)\). In \(K[z]\), ignoring factors of \(z\), the union of the poles is a finite set of nonzero roots in an algebraic closure of \(K\). Let \(H(z)\) be the square-free product of the distinct monic irreducibles in this union. At least two roots, counting distinct sheets, occur.

Indeed the involution conjugating constants and replacing every variable by its inverse fixes each entry of \(A\) by reality on the real torus. It therefore preserves the pole set as a divisor up to the induced coordinate inversion. If the union had just one root it would belong to \(K^\times\), say \(z=b(u)\). The involution gives \(b^* b=1\), where the star on \(K\) conjugates coefficients and inverts the variables. At almost every \(u\) on the real torus we would have \(|b(u)|=1\), and the entry with an actual pole there would remain singular in \(z\). The leading Laurent coefficient is nonzero at generic \(u\) since it is a nonzero rational function. This contradicts smoothness on the real torus by approaching \(b(u)\) in the unit circle with \(u\) fixed. This proves \(\deg H\ge2\).

The argument will count contributions \(\deg h\) for each irreducible \(h\mid H\). We use the degree of the residue field without assuming that individual roots are rational or that the polar order is the same for distinct irreducibles.

## 3. Order descent of the differential operator

Fix one irreducible \(h\) of degree \(b\), and let \(\xi\) be one root, \(E=K(\xi)\). Expand rational functions at the generic point \(z=\xi\) using \(t=z-\xi(u)\), with Laurent coefficients in \(E\). This is purely formal and uses only one variable. Every derivative of \(K\) extends uniquely to \(E\) by implicit differentiation, since the minimal polynomial is separable. The extensions commute, since their commutators vanish on \(K\) and a derivation vanishing on \(K\) vanishes on its finite algebraic extension. Let \(\partial_i\) denote the Euler derivative in \(u_i\) acting at fixed \(t\). Then the original Euler derivatives are \(\partial_i-(\partial_i\xi)\partial_t\) for \(i<s\) and \((t+\xi)\partial_t\) for the last variable. Write (LP2) in normal form as
\[
              L=\sum_{j+|\alpha|\le2} a_{j\alpha}(u,t)
                                \partial_t^j \partial^\alpha ,
                  \qquad a_{j\alpha}\in E((t)).
\]
Put
\[
                r=\max_{a_{j\alpha}\ne0}
                                (j-\operatorname{ord}_t a_{j\alpha}).
\]
Then \(r\ge1\). The principal coefficient matrix has a pole in its original Euler frame, and the frame change on the second-order coefficients is invertible over \(E[[t]]\), since \(\xi\ne0\). Thus some transformed coefficient still has a pole. Collect like derivative terms, using symmetry for the mixed terms.

For \(f=t^{-N}g+O(t^{-N+1})\), \(g\in E\), the coefficient at \(t^{-N-r}\) in \(Lf\) is
\[
     T_N g=\sum_{j-\operatorname{ord}a_{j\alpha}=r}
        a_{j\alpha}^{\rm lead}
                 (-N)(-N-1)\cdots(-N-j+1)\,\partial^\alpha g .
\]
Terms of higher order in \(t\) cannot contribute. For fixed \(\alpha\) the falling factorials of distinct lengths have different degrees. Hence some coefficient of \(T_N\) is a nonzero polynomial of \(N\) over \(E\). There is an integer \(N_0\) such that for all \(N\ge N_0\) the differential operator \(T_N\) is nonzero. A differential expression \(\sum_\alpha b_\alpha\partial^\alpha\) with coefficients in \(E\) and nonzero symbol acts nontrivially even on \(K\), by evaluating on \(u^p\) and using that the integer lattice is Zariski dense. Products of nonzero such operators are nonzero by multiplication of their highest-order symbols.

Take a multiplier \(f_h\) of fixed word cost with a pole of order \(N\ge N_0\) here and no pole at any other irreducible in \(H\). To obtain it, take a high enough power of an entry with a pole here and multiply by a Laurent polynomial clearing all other denominator factors in \(K[z]\), without vanishing identically modulo \(h\). Clear any \(u\)-denominators also. This costs a fixed number of words independent of future lengths. Denote its leading coefficient by \(g_h\in E^\times\).

For a transverse Laurent polynomial with coefficients in \(E\), the \(l\)-step leading action at pole order \(N+lr\) is
\[
                    T_{N+(l-1)r}\cdots T_{N+r}T_N ,
\]
a nonzero differential operator of order at most \(2l\) with coefficients in \(E\). Applied to \(g_h G\), it remains a nonzero differential operator of the same order acting on \(G\). This does not assert that it has trivial kernel.

A separation issue remains: differentiation by \(L\) can introduce new poles at other irreducibles, even if \(f_h\) had none there. For the joint count below we choose a fixed starting pole order \(N_h\) at each \(h\) and use the same integer time \(l\) at all \(h\). At any other \(h'\), the order of the pole after \(l\) applications is at most \(l r_{h'}\) since the starting vector is regular there. This is strictly below the intended leading order \(N_{h'}+l r_{h'}\). Contributions from earlier times are also below the leading order in their own and all other components.


## 4. A lower rank bound over the residue field

Let \(m=s-1\). Write \(P_D\) for the space of transverse Laurent polynomials with exponent \(\ell^1\)-norm at most \(D\), and let \(e_1,\ldots,e_b\) be any \(K\)-basis of \(E\), for instance \(1,\xi,\ldots,\xi^{b-1}\).

**Lemma LP3.** Let \(T\) be a nonzero differential operator of order at most \(k\) over \(E\) in the transverse Euler derivatives. Then the dimension over \(\mathbb C\) of
\[
               T\left(\sum_{j=1}^b e_j P_D\right)
\]
is at least \(b\,h_m(D-\lceil k/2\rceil-m-1)\), with \(h_m(t)=0\) for negative \(t\).

**Proof.** For \(m=0\) the assertion is immediate. Otherwise use jets at one generic regular complex point \(u^0\) of the torus. Order the integers \(0,1,-1,2,-2,\ldots\), writing \(p_j\) for the term of index \(j\) starting at zero. Thus \(|p_j|=\lceil j/2\rceil\). The ball of exponents defining \(P_D\) contains the grid
\[
            (p_{j_1},\ldots,p_{j_m}),\qquad
                      j_i\ge0,\quad \sum_i j_i\le 2D-m .
\]
Its size is \(\binom{2D}{m}\) when \(2D\ge m\). Consequently the Taylor jets through order \(N=2D-m\) of \(P_D\) fill the whole jet space at \(u^0\). Indeed in local coordinates \(u_i=u_i^0 e^{w_i}\) the derivatives at zero through total order \(N\) evaluate monomials of that order on the displayed grid, up to nonzero column factors. Its evaluation matrix is invertible: replace monomials \(x^\alpha\) by \(\prod_i\prod_{j<\alpha_i}(x_i-p_j)\), a unit triangular change, and order by total degree to obtain a triangular matrix with nonzero diagonal. For \(2D<m\) the claimed lower bound is zero.

Choose \(u^0\) avoiding the poles of the algebraic coefficients, the zeros of the discriminant of the defining polynomial for \(\xi\), and the zero loci of a fixed nonzero leading coefficient of \(T\) in every branch. Such a choice exists by avoiding the zeros and poles of finitely many nonzero rational functions, taking norms of nonzero field elements where necessary. The \(b\) distinct local roots are analytic by the implicit function theorem. The matrix of their evaluations on \(e_j\) is invertible there by the Vandermonde determinant for the power basis and an invertible change of basis. Multiplication by this matrix is invertible on \(N\)-jets. Thus the inputs in the lemma realize arbitrary \(N\)-jets independently on all \(b\) branches.

In each branch an order-\(k'\) differential operator with nonzero top symbol there maps \(N\)-jets onto \((N-k')\)-jets for \(N\ge k'\). For a direct proof take a nonzero functional of the output jet of highest order \(j\). The top action of its composition with \(T\) is the product of two nonzero homogeneous symbols of orders \(j,k'\) on the input jet. It is nonzero of order \(j+k'\le N\). This proves surjectivity by finite-dimensional duality. All derivatives of the field elements agree with derivatives of their local branches by implicit differentiation. Hence the image dimension is at least
\[
                         b\binom{N-k'+m}{m}
                           \quad(N\ge k').
\]
Finally \(h_m(t)\le\binom{2t+m}{m}\) for \(t\ge0\) by writing each exponent using the signed indices above. For \(t=D-\lceil k/2\rceil-m-1\ge0\) one has \(2t\le N-k'\). This proves the lemma, including the cases with vacuous bound. \(\square\)

## 5. Summing all polar dimensions

Choose one sufficiently large fixed cost \(C\) to cover the starting multipliers \(f_h z^j\) for every \(h\) and \(0\le j<\deg h\). For \(l\ge0\), use the vectors
\[
                 L^l\big(f_h z^j u^p\big),\qquad
                     0\le j<\deg h,\quad |p|_1\le R-C-l .
\]
These are words or linear combinations of words of length at most \(R\). The leading Laurent coefficient at \(z=\xi\) and pole order \(N_h+l r_h\) is the differential expression of Section 3 applied to the corresponding \(g_h \xi^j u^p\). By LP3 its rank is at least
\[
                      \deg(h)\,h_{s-1}(R-C'-2l)
\]
for a fixed \(C'\). Select this many independent leading images, using actual vectors from the list. For the greatest \(l\) involved in a possible dependence, the coefficients of the asserted pole orders at each \(h\) see only that \(l\) and that \(h\), by the separation argument at the end of Section 3. This proves joint independence of all selected vectors and the original Laurent ball through degree \(R\). The latter contains no genuine poles at any of these sheets.

Thus, writing \(b_*=\deg H\ge2\),
\[
   \dim W_R\ge h_s(R)+b_*\sum_{l\ge0} h_{s-1}(R-C'-2l)
                     = (1+b_*/4) h_s(R)+O(R^{s-1}).
\]
The sum uses \(h_{s-1}(D)=0\) below zero. The coefficient \(1/4\) follows from the step of two in \(l\) and the leading coefficients \(2^{s-1}/(s-1)!\) and \(2^s/s!\). This contradicts (LP1). Consequently all entries are Laurent. Apply [LV](localdual_volume.md) to conclude the axial stencil and then LE5–8 for the geometric statements. This proves LP. \(\square\)

A genuine pole in several variables need not stay away from the real torus at every point. The use of a generic transverse slice and generic complex jets avoids any assertion about specialized degeneracies. The argument applies also when the nontrivial irreducible factors have different orders and the leading singular part of the Laplacian is purely tangential to some polar sheets.


## 6. Sharp threshold without any phase-rank hypothesis

The preceding theorem can be strengthened to include phases with only Laurent independence. The one-sheet argument below was also obtained independently in the [pole audit](audit_poles.md). It treats the case of a single degree-one sheet, for which the previous jet count alone would give only \(1/4\) excess. The jet count is retained because it also handles arbitrarily many algebraic branches.

**Theorem LP4.** In the full smooth operator problem with \(s\) Laurent-independent eigenphases and a specified smooth embedding tuple \(x\), the following are equivalent.

1. \(\liminf_R \dim W_R/h_s(R)<3/2\).
2. There is a fully local complex scalar representation on some bounded-degree joint graph with \(\liminf_R |B_X(o,R)|/h_s(R)<3/2\).
3. The dimension equals \(s\), the phases give a diffeomorphism onto the angular torus, normalized volume is Haar, and the cometric and all specified embedding observables have only frequencies in \(\{0,\pm e_1,\ldots,\pm e_s\}\).
4. There is a full scalar dual on \(a\mathbb Z^s\), for any fixed positive spacing \(a\), with joint support exactly the lattice edges and jump bound \(a\).

In these cases \(\dim W_R=h_s(R)\) exactly at every integer \(R\). In every other case \(\dim W_R\ge\tfrac32 h_s(R)-O(R^{s-1})\). The ratio \(3/2\) is attained by the nonaxial four-dimensional example in LV. The equivalence inherits the complete low-dimensional metric classification of LE5.

**Proof.** The direct implications \(3\Rightarrow4\Rightarrow2\Rightarrow1\) follow from the Fourier realization and word propagation. For the converse, and the quantitative lower bound when condition 3 fails, reason through the following alternatives. If an embedding coordinate has no rational relation \(D(U)x_j=P(U)\), then the direct sum with its first products gives \(2h_s(R)-O(R^{s-1})\). If the reduced fraction has nonunit denominator or has nonaxial Laurent support, the width argument or the signed polynomial calculation of AE4 gives at least \((3/2)h_s(R)-O(R^{s-1})\). The error estimate follows from the fixed finite shell shifts in the signed calculation. Likewise any \(A_{ij}\) with no such rational relation gives \(2h_s(R)-O(R^{s-1})\) by its bounded multiplier cost. We may therefore work on a common nonempty open set \(D(U)\ne0\) with all \(A_{ij}\) rational in \(U\) there and all \(x_i\) axial there. This step uses no rank assumption. The angular chain rule (LP2) holds for rational expressions on that set by the harmonicity of the angular lifts. Any formal linear independence conclusion among these expressions implies actual independence of the smooth vectors. Indeed a putative relation clears to a Laurent polynomial vanishing where \(D(U)\ne0\), enlarging \(D\) by the finitely many needed denominators. Multiplication by \(D\) then gives a global Laurent relation. Independence and the integral domain property of the formal Laurent ring give a contradiction.

If the formal \(A_{ij}\) have no genuine pole, apply LV1 on this open set, with the same leading-term count, to force the axial conclusion or the quantitative lower bound. In the axial case extend the identities globally using the flow proof of [LE4](localdual_extreme.md). The proof needs only the local polynomial identities for \(x\) and the pairings of the real and imaginary parts of the phases, which now follow from the axial angular pairings. Apply LE8 to get \(d=s\) and condition 3.

In the remaining case choose an angular variable with a genuine pole. If its square-free denominator union has degree at least two, Sections 3–5 give the required \(3/2\) bound without using full rank or real smoothness in ambient angular space. In particular no rational irreducible of degree bigger than one remains to consider. Take a single sheet \(z=\xi(u)\), \(\xi\in K^\times\). Use \(t=z-\xi\), the descent \(r\ge1\), and the leading operators \(T_N\) of Section 3. Here the entire residue field is just \(K=\mathbb C(u)\).

On \(K^\times\) the leading exponent \(\lambda(g)\in\mathbb Z^{s-1}\) of a fraction is the lexicographically greatest numerator exponent minus that of the denominator. The leading coefficient is defined by division. These are well-defined by multiplication of leading terms. For any Euler derivative \(\partial_i=u_i\partial_{u_i}\), the exponent cannot increase, and the coefficient at that exponent is multiplied by \(\lambda(g)_i\). This follows by the quotient rule, allowing zero as the coefficient when the exponent drops.

Among the rational coefficients defining the nonzero formal operator \(T_N\), with \(N\) indeterminate, choose their largest exponent \(w\), taking the exponents of the coefficients of each power of \(N\). There is a nonzero polynomial \(c(N,p)\) of total degree at most two such that for \(g\) of leading exponent \(p\), leading coefficient \(\alpha\), the coefficient of \(T_Ng\) at \(p+w\) is
\[
                            \alpha\,c(N,p).
\]
No larger exponent occurs. In detail, take the coefficients at \(w\) of the terms of \(T_N\) and use \(p^\gamma\) for \(\partial^\gamma\). At least one of these polynomials in \(N\) is nonzero by definition of \(w\), and the distinct \(p^\gamma\) terms cannot cancel formally. The total-degree assertion uses \(j+|\gamma|\le2\) in the normal form. Increase \(N_0\) so \(c(N,\cdot)\) is nonzero at every integer \(N\ge N_0\).

Start with a fixed multiplier \(f_h\) whose pole order is \(N\ge N_0\) and initial leading residue exponent is \(p_0\). Use the input \(u^p f_h\). Exclude those exponents with \(c(N,p+p_0)=0\), at most \(O((1+D)^{s-2})\) in a transverse ball of radius \(D\) when \(s\ge2\). In the case of no transverse variables there are no exclusions. For every other input the predicted leading coefficient factors
\[
                       c(N+jr,p+p_0+jw)
\]
vanish at most twice as a function of the integer \(j\), since this polynomial in \(j\) is nonzero at zero. At a bad step replace \(L\) by \(u^{-v}L u^v\), where \(v\in\{0,1,2\}^{s-1}\) makes \(c(N+jr,p+p_0+jw+v)\ne0\). Such a choice exists by polynomial interpolation on the grid. Conjugation by the transverse monomial shifts the input leading exponent by \(v\) and subtracts it again after the step, without changing the prescribed pole order. The added word cost is bounded independently of \(p,j,l\) because there are at most two such repairs along the entire path.

Thus at every length \(l\) the outputs have pole order \(N+lr\) with mutually distinct leading transverse exponents \(p+p_0+lw\). They are independent, also across lengths and from the initial Laurent ball by decreasing pole order. The additional dimension, including all \(|p|_1\le R-C-l\) for one fixed \(C\), is at least
\[
       \sum_{l=0}^{R-C}h_{s-1}(R-C-l)-O(R^{s-1})
                          =\tfrac12 h_s(R)-O(R^{s-1}).
\]
This finishes all alternatives and proves LP4. \(\square\)
