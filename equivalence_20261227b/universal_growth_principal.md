# Triaxial tops with a mixed circle direction along a principal axis

28 December 2026. This note gives a **local** obstruction for a family in which genericity among all cometrics does not settle any individual case. It uses [the axial dichotomy](universal_max_axes.md), in particular the conversion from algebraic eigenvalue independence to independent diagonal substitutions. Sections 1–5 prove an exponential obstruction away from integral resonance. Section 6 covers every remaining parameter by an independent binary-tree construction.

## 1. Statement

Use (G1) of [the global operator chapter](universal_growth.md) on \(SU(2)\times S^1\), with
\[
       Q=a_x J_x^2+a_y J_y^2+a_z J_z^2,\qquad B=bJ_z,\qquad b>0,
                   \qquad a_x\ne a_y .
\]
Use a complete separating band containing the two circle phases, a single prescribed positive step and all positive-gap words. Such bands are available since the fundamental coefficient space and the phases lie in finite spectral sums. Set
\[
       A=a_z-\frac{a_x+a_y}{2},\qquad
       C=\frac{a_x-a_y}{4},\qquad
       \Delta_*=A^2-4C^2=(a_z-a_x)(a_z-a_y).
\]
Interchanging the transverse axes by a rotation allows \(C>0\).

**Theorem T.** If \(\Delta_*\le0\), or if \(\Delta_*>0\) and
\[
                         \frac b{2\sqrt{\Delta_*}}\notin\mathbb Z ,
                                                                    \tag{T1}
\]
no countably atomic reversible comparison with positive masses and bounded observed representatives can have bounded jumps on a separated subset of any finite-dimensional Euclidean space. Uniform support-ball growth is at least exponential. This holds at every fixed positive heat time. In particular there are no exceptional mixed magnitudes along the middle principal axis of a triaxial metric. The case \(a_z=a_x\) or \(a_z=a_y\) was already covered by the perpendicular obstruction of [Theorem A](universal_max_axes.md).

The nonrationality step below explains exactly where this restriction on the exponential estimate enters. At integral resonance, Section 6 still proves superpolynomial support growth. The global measured operator algebra is exponential even at those parameters by [Theorem G](universal_growth.md).

## 2. Monodromy in a prime-dimensional parity block

Write \(N=J_x+iJ_y\). Discarding a scalar multiple of the Casimir, the pencil at circle frequency \(s\) is
\[
              Q_0+s bJ_z,\qquad Q_0=A J_z^2+C(N^2+(N^*)^2).
                                                                    \tag{T2}
\]
Choose an odd prime \(p\) and spin \(j=p-1/2\). The weight chain \(r_i=-j+2i\), \(0\le i<p\), is invariant. On it (T2) is an irreducible symmetric tridiagonal matrix for every real \(s\), because \(C\ne0\). Order the branches at large positive \(s\) by increasing slopes \(b r_i\). Continuation to large negative \(s\) along the real axis and back by a large semicircle permutes the labels by reversal. Indeed the real spectrum is simple and near infinity the slopes distinguish the Laurent branches.

An orbit \(S\) of the monodromy group is reversal-invariant. Its eigenvalue sum is affine since it is single-valued, bounded near finite points and \(O(1+|s|)\) at infinity. To show transitivity we use high-order coefficients at infinity. The following fact is proved in Section 3.

**Lemma T1.** In the full spin space, expand the eigenvalue of \(J_z+\epsilon Q_0\) starting at weight \(r\) as
\[
                r+\sum_{h\ge1} \epsilon^h P_{h+1}(r).
\]
For fixed spin \(j\), \(P_{h+1}\) is the restriction of a polynomial of degree at most \(h+1\). It has parity \(h+1\), and for every \(h=2d\ge2\) its leading coefficient at degree \(2d+1\) is nonzero. The latter coefficient is independent of \(j\).

Apply this with \(\epsilon=1/(bs)\), multiplying the resulting eigenvalue by \(bs\). For every \(d\ge1\), affineness forces \(\sum_{i\in S}P_{2d+1}(r_i)=0\). The same holds on the full chain by its affine trace. Set \(t_i=r_i+1/2=2i-p+1\). The average of \(P_{2d+1}(r_i)\) on a reversal pair is
\[
          \tfrac12\{P_{2d+1}(t_i-1/2)+P_{2d+1}(-t_i-1/2)\}.
\]
This is an even polynomial of exact degree \(2d\), with leading coefficient \(-(2d+1)/2\) times the old one. By triangular elimination, the normalized even moments of \(t_i\) in \(S\) agree with those of the whole chain through \(2d=p-1\). The \((p+1)/2\) distinct values of \(t_i^2\) are distinguished by interpolation at precisely those degrees, including the zeroth moment. A nonempty reversal-invariant subset with the same distribution must include every pair and the central index. This proves transitivity.

As in [Section 2 of the axial proof](universal_max_axes.md), a transitive group of prime degree contains a full cycle, irreducible on the rational zero-sum module. Different integer shifts of the pencil give pairwise inequivalent modules under simultaneous continuation, by their distinct nonempty translated branch sets. Hence (A7) of that proof holds on the chosen chain for every finite set of shifts. In particular, rank failure at infinitely many positive integer frequencies would persist at every sufficiently large real \(s\) with the eigenvalue factors of the different shifted pencils replaced by independent diagonal entries as in Section 3 there.

## 3. Proof of the leading coefficient lemma

The coefficient argument is formal, at fixed spin. There is no large-spin approximation in the lemma. Use the algebra on \(Z=J_z,N,N^*\) with relations
\[
       [Z,N]=N,\qquad [Z,N^*]=-N^*,\qquad [N,N^*]=2Z .
\]
The degree filtration counts factors. Commutation of words of degrees \(d,e\) gives degree at most \(d+e-1\), and each word has a definite weight displacement. Starting with \(Z+\epsilon Q_0\), at order \(h\ge1\) conjugate by \(\exp(\epsilon^h L_h)\) on the right and its inverse on the left to remove the off-diagonal coefficient of that order. Divide each nonzero displacement component of the undesired coefficient by the negative of its displacement to form \(L_h\). By the commutator bound the order-\(h\) coefficients have degree at most \(h+1\) throughout and \(L_h\) has this bound as well. The construction is independent of the spin and evaluates in each finite spin representation to the ordinary simple-eigenvalue series at \(\epsilon=0\).

The diagonal, weight-zero polynomials reduce to polynomials in \(Z\) and the Casimir \(\mathcal C=Z^2+(NN^*+N^*N)/2\), counting \(\mathcal C\) with degree two. This follows by moving \(Z\) past the other factors and using \(NN^*=\mathcal C-Z^2+Z\), \(N^*N=\mathcal C-Z^2-Z\). At fixed spin \(\mathcal C=j(j+1)\). Thus the claimed degree bound holds, and a leading coefficient of degree \(h+1\) in \(Z\) can be calculated in the commutative highest-degree symbols with the quadratic Casimir set to zero. The substitution \(Z\mapsto-Z,\ N\leftrightarrow N^*\) preserves \(Q_0\). Comparing the diagonalization at \(\epsilon\) and \(-\epsilon\) gives parity \(h+1\). Equivalently the eigenvalue at \(-r,\epsilon\) is the negative of that at \(r,-\epsilon\). The formal removal rule is equivariant under this substitution and sign change, since opposite displacements have opposite denominators.

To compute the symbols put
\[
              Z=y,\qquad N=y t,\qquad N^*=-y/t .
\]
The leading commutator becomes
\[
      \{f,g\}=\partial_y f\, t\partial_t g-t\partial_t f\,\partial_y g .
\]
Indeed these assignments satisfy the three displayed commutation relations at the level of the bracket, and the Leibniz rule then proves the claim for all highest-degree symbols. The weight-zero quadratic Casimir vanishes on the assignment. Thus the coefficient of \(y^{h+1}\) in the symbol of the final diagonal series is the desired coefficient of \(r^{h+1}\).

Write \(H(y,t)=y+\epsilon D(t)y^2\), \(D(t)=A+C(t^2+t^{-2})\). The successive leading-symbol operations just described are Hamiltonian conjugations, obtained by exponentiating \(H\mapsto\{H,L\}\) with the corresponding formal generators of positive \(\epsilon\)-order. We give a direct invariant determining their final diagonal series \(E(y)\). For a formal level \(h_0\) solve \(H(Y,t)=h_0\) by \(Y=h_0+O(\epsilon)\). The constant Laurent coefficient \([t^0]Y\) is unchanged by each conjugation. Indeed with conjugation parameter \(v\) one has \(\partial_v H=\{H,L\}\). Implicit differentiation, including \(t\partial_tY=-(t\partial_t H)/H_y\), gives
\[
                 \partial_vY=-t\frac{d}{dt} L(Y,t).
\]
Its constant Laurent coefficient vanishes. At each finite \(\epsilon\)-order only finitely many operations and Laurent monomials enter. The final diagonal level at \(h_0=E(r)\) is \(Y=r\). Thus at the original level \(h_0=E(r)\) the formal solution has constant Laurent coefficient \(r\).

For the sign calculation replace \(+\epsilon D\) by \(-\epsilon D\), which leaves even powers of \(\epsilon\) unchanged. If \(A<0\), change the sign of the whole \(Q_0\) first and conjugate by a rotation taking \(N\) to \(iN\). These changes keep all even coefficients and allow \(A\ge0,\ C>0\). For the pencil with the minus sign, let \(Y_d\) denote the coefficient of \(\epsilon^d\) on the level with \([t^0]Y=r\). The equation \(Y-\epsilon D Y^2=E(r)\) gives
\[
       Y_0=r,\qquad
       Y_d=(I-[t^0])\,D\sum_{u+v=d-1}Y_uY_v,\qquad
       [\epsilon^d]E(r)=-[t^0]\,D\sum_{u+v=d-1}Y_uY_v
                                                        \quad(d\ge1).
                                                                    \tag{T3}
\]
Here \(I-[t^0]\) removes the constant Laurent term. Each \(Y_d\) is \(r^{d+1}\) times a Laurent polynomial with nonnegative coefficients. At even order \(d=2k\ge2\) the final constant term on the right is strictly positive before the minus sign. For example in the terms using \(Y_0Y_{m-1}\) successively, choose \(C t^2\) in the first \(k\) multiplications and \(C t^{-2}\) in the last \(k\). No proper partial sum of the displacements is zero, so every intermediate monomial survives the deletion. This proves nonvanishing at every even order and completes Lemma T1. \(\square\)

## 4. The relative eigenbasis at high frequency

For fixed spin use the real orthogonal eigenbasis \(V_s\) of \(Q_0+s bJ_z\) tending to the identity, and \(D_s=s^{J_z}\). As in [Section 4 of the axial proof](universal_max_axes.md), the limits
\[
       U=\lim s^{-1}D_s V_s^{-1}N V_s D_s^{-1},\quad
       V=\lim s^{-1}D_s V_s^{-1}N^* V_s D_s^{-1},\quad
       Z_0=\lim s^{-1}D_s V_s^{-1}J_z V_s D_s^{-1}
\]
are polynomials in \(N\), with linear terms \(N,0,0\). In fact their coefficients are the top displacement components of the same universal conjugations from Section 3. Consequently the equations below can be used as formal series to all orders and then truncated at the finite spin. More explicitly, the coefficient of degree \(h+1\) is the displacement \(h+1\) component in a word polynomial of degree at most \(h+1\). It is necessarily a universal scalar times \(N^{h+1}\). Evaluating at arbitrarily large finite spins proves any coefficient identity from the corresponding finite matrix identities.

Represent \(N\) by \(\zeta\), and let \(L=\zeta\partial_\zeta\). The Casimir and the diagonal pencil give
\[
        UV=-Z_0^2,\qquad A Z_0^2+C(U^2+V^2)+b Z_0=0 .
\]
The commutators of the pencil with \(J_z,N\), respectively, give
\[
              b L Z_0=2C(V^2-U^2),\qquad
              b L U=2A Z_0 U-4C Z_0 V+b U .                     \tag{T4}
\]
For example \([(N^*)^2,N]=-2(N^*J_z+J_z N^*)\), fixing the sign in the second identity. Put \(w=Z_0/U\), a formal series of positive order. Then \(V=-U w^2\), and the quadratic relation gives \(U(C+A w^2+C w^4)=-bw\). Substitution in (T4) gives
\[
                 b L w=-2U(C+A w^2+C w^4)-bw=bw .
\]
Hence \(w=-C\zeta/b\) from its linear term. In particular
\[
                Z_0=-\frac{(C/b)\zeta^2}
                           {1+(AC/b^2)\zeta^2+(C^4/b^4)\zeta^4}.
\]
On the selected parity chain use \(z=N^2\) as a unit shift by fixed diagonal rescaling. The limiting relative eigenbasis for a fixed integer shift \(h\) is multiplication by \(P(z)^h\), where
\[
           P(0)=1,\qquad \frac{P'(z)}{P(z)}
                      =\frac{C/(2b)}{1+(AC/b^2)z+(C^4/b^4)z^2}.
                                                                    \tag{T5}
\]
Indeed \(D_s V_s^{-1}V_{s+h}D_s^{-1}\) diagonalizes a scaled matrix tending to \(bJ_z+h bZ_0\) and has diagonal tending to one. The latter triangular limit has simple diagonal entries; its eigenbasis with this normalization is \(P(z)^h\) since \([J_z,z]=2z\) and \(2zP'/P=-Z_0\). This is the normalization argument of (A10).

The logarithmic derivative in (T5) has a double pole when \(\Delta_*=0\), and simple poles with residues \(\pm b/(2\sqrt{\Delta_*})\) otherwise. A rational function has only integral residues in its logarithmic derivative. Thus under the theorem's assumptions \(P\) is nonrational. Also \(P'(0)\ne0\). In the omitted resonant case (T5) integrates to a rational power with integral exponent of a ratio of two linear polynomials.

## 5. Obtaining a nonzero return without coefficient sign assumptions

The proof of [Lemma A1](universal_max_axes.md) for \(P'(0)\ne0\) uses just that derivative, nonrationality and the degree bounds on \(P'/P\). Thus for \(M=8\cdot2^k\), \(l=2+3k\) and all sufficiently large \(q>1\), products of \(P(z)/P(z/q)\) and its \(q\)-scaled copies with the affine dilation \(D e_i=q^i e_i\) supply operators \(f(z)D^l\) of every order \(0,\ldots,M\) at cost at most \(17l\). As in the axial proof \(e_i=z^i\) in \(\mathbb C[z]/z^p\). We take an unbounded sequence of primes \(p\) with \(M<p<2M\), using Bertrand's postulate for each \(M\). Equivalently one can use any unbounded sequence of primes and the largest such dyadic \(M<p\); monotonicity at all scales then uses the prime interval bound.

Use the same specialized matrices as (A12), at shifts \(0,1,2,-1\) only, with the notation \(T_h\) for the relative eigenbases and \(D\) replacing the dilation named \(A\) there. Thus \(F_0=D,\ F_1=T_1D^{-1}T_1^{-1}\), and
\[
         F_2=T_2 E_0 T_2^{-1},\qquad
         F_{-1}=I+T_{-1}E_{p-1}T_{-1}^{-1}.
\]
Here \(E_i\) is a coordinate projector. Use the words \(L_0=F_0,L_1=F_1 F_0,L_{-1}=F_{-1}F_0,L_2=F_1 F_2 F_1 F_0\) from (A5). For a combination \(R\) of words in \(L_0,L_1\), form \(L_2 R(L_{-1}-L_0)\). Its outer column and row are those of (A13) with \(i=1\), namely
\[
                      F_1 T_2 e_0,\qquad e_{p-1}^{\mathsf T}T_{-1}^{-1} D .
\]
We must ensure the inner scalar is nonzero. Transpose in the original real orthogonal frame as in (A13). The equivalent nonvanishing test after restoring the diagonal scaling is
\[
           e_{p-1}^{\mathsf T}T_{-1}^{-1} R^{\rm rev}
                                       D F_1 T_2 e_0\ne0,         \tag{T6}
\]
where reversal reverses the order of the individual \(F\)-factors inside every word. Only real coefficients are used. The diagonal changes of basis multiply the two tested matrix entries by nonzero scalars.

The limiting reversed generators are \(D\) and \(D H_q(z) D^{-1}\), where \(H_q=P(z)/P(z/q)\) and the latter expression means conjugation of its multiplication operator. Indeed \(F_1 F_0\to H_q\) and \(F_0 F_1\to D H_q D^{-1}\). Apply Lemma A1 also with target \(2M\), increasing \(q\) if necessary. Conjugation by \(D\) preserves orders. Hence choose \(R\) of cost at most \(17(l+3)\) so that the limiting \(R^{\rm rev}\) is \(f(z)D^{l+3}\) of order \(p-1\). The vector \(D F_1 T_2 e_0\) has limiting constant entry one. So (T6) has nonzero limit, since the last multiplication \(T_{-1}^{-1}\to P\) also has constant entry one. This avoids any sign requirement on higher coefficients of \(P\).

For sufficiently large \(s\), divide the rank-one word combination by its actual inner scalar before passing to the limit. Its limit sends any nonzero top vector to a multiple of \(P D^{-1}P e_0\), a vector of order zero. Given an input of order \(r\), if \(p-1-r\ge M\) use the first \(M\) distinct orders directly. Otherwise use order \(p-1-r\), apply the normalized return, and then use the first \(M\) orders. At cost at most \(34l+17(l+3)+6=153k+159\), every nonzero input therefore has rank at least \(M\).

Exactly as in Sections 3 and 6 of [the axial proof](universal_max_axes.md), failure of that rank at infinitely many positive integer frequencies would be a closed projective incidence condition, invariant under independent scaling of the four matrices. The monodromy result and Lemma U2 force failure after all the indicated substitutions at every large real \(s\). A subsequence of unit witnesses in the scaled basis would contradict the limiting rank. The four operators are actual positive-gap words using circle phases, and each selected block occurs on the reached space. Thus [U1](universal_max.md) gives
\[
                     \sup_y |B_{153k+159}(y)|\ \ge\ 8\cdot2^k .
\]
This proves Theorem T. \(\square\)

## 6. The resonances by binary trees

**Theorem TR.** Assume \(\Delta_*>0\). The nonexistence of a finite-dimensional Euclidean comparison holds without (T1). In fact for every odd prime \(p\ge5\),
\[
                       \sup_y |B_{\lceil C_0(1+\log p)^4\rceil}(y)|
                                      \ \ge\ p                    \tag{T6a}
\]
for a numerical constant \(C_0\). The proof uses only two short circle words.

**Proof.** Transitivity of the monodromy and independent substitutions in Section 2 are available without (T1). In the polynomial convention of Section 4, all positive-degree coefficients of at least one of \(P,P^{-1}\) are nonzero. Indeed for \(A<0\) the denominator in (T5) factors as \((1-\lambda z)(1-\lambda' z)\) with \(\lambda,\lambda'>0\). Integrating \(P'/P\) at zero and exponentiating shows the Taylor coefficients of \(P\) are strictly positive. For \(A>0\) the same argument applies to \(1/P(-z)\). This proof would also work with repeated real factors.

Test the substitutions \(F_0=D,\ F_1=V_{s+1}Y V_{s+1}^*\) in the following precise convention. The first matrix is diagonal with specified nonzero real entries in the eigenbasis \(V_s\) of (T2). The second is diagonal with entries \(Y\) in the eigenbasis \(V_{s+1}\). From now on express **both** in the orthonormal \(V_s\) basis, without the large diagonal scaling. For every pair of distinct indices \(i,j\),
\[
            s^{2|i-j|}(F_1)_{ij}\longrightarrow c_{ij}\ne0          \tag{T7}
\]
for one common choice of \(Y\). For \(i>j\), conjugate by the scaling in Section 4. The resulting matrix tends to \(P Y P^{-1}\), so the limit in (T7) equals a fixed nonzero basis factor times
\[
               \sum_{a=j}^i [z^{i-a}]P\;Y_{aa}\;[z^{a-j}]P^{-1}.
\]
This is a nonzero linear form. One of its two extreme coefficients is nonzero by the preceding observation. Avoid the finitely many zero hyperplanes in choosing the diagonal \(Y\). For \(i<j\) use the symmetry in the original orthonormal coordinates. In particular (T7) controls **both** directions of any edge using the same scaling exponent.

We now specify the colors giving the diagonal \(D\). Order the \(p\) indices consecutively and divide them into intervals of lengths \(2^a-1\) by repeatedly removing the largest permitted length. Each step leaves at most half the previous count of indices, so the number of intervals and the largest \(a\) are \(O(1+\log p)\). In each interval place the perfect binary tree of \(a\) levels in symmetric order. Its root is at position \(2^{a-1}\) in one-based local coordinates. At depth \(l\) the positions are
\[
                  (2h+1)2^{a-l-1},\qquad 0\le h<2^l .
\]
Use a separate color for every interval, depth and side of the child, with its own root color. Here the side is left or right relative to that child's immediate parent. There are \(m=O((1+\log p)^2)\) colors. Give the positions of each color a common scalar, different for different colors, all nonzero. This defines \(D\).

For each color the coordinate projection is a polynomial in \(F_0=D\) of degree at most \(m-1\). The sum of the two side projections gives the whole depth. Also \(D^{-1}\) is a polynomial of the same degree. The two available operators \(L_0=F_0\), \(L_1=F_1 F_0\) of costs one and two thus give \(F_1=L_1 D^{-1}\) and the compressions \(E' F_1 E\) between any such projections at total cost \(O(m)\). In the matrix span this is ordinary polynomial interpolation on the chosen diagonal; there is no inverse heat operation on any measured system.

For each nonterminal depth \(l\) take \(E\) for that depth and \(E'\) for the left children of depth \(l+1\) in the same interval. The minimum cross-distance of their index sets is \(\delta_l=2^{a-l-2}\), attained precisely between each parent and its own left child. Other cross-distances are at least \(3\delta_l\). By (T7), \(s^{2\delta_l}E'F_1E\) therefore tends to a weighted map taking each parent basis vector to a nonzero multiple of its left child. Interchange the projections to get the transpose. The right children give two more maps in the same way. At each boundary of successive intervals take the two boundary colors from those intervals. The unique closest pair is the consecutive boundary positions. Multiplication by \(s^2\) gives exactly their single edge in the limit, and reversing the projections gives the edge in the opposite direction. These observations include singleton intervals, whose boundary color is the root color.

From any nonzero vector choose one nonzero coordinate. Project onto its depth in its interval. The product of the upward maps for its sequence of sides gives a nonzero multiple of that interval's root. No other coordinate can contribute, since the path from that root with those sides is unique. From the root, the downward maps give any intended coordinate of the interval. Move to any other interval through the consecutive boundary edges and tree paths, retaining a nonzero multiple of a single basis vector at every step. There are at most \(O((1+\log p)^2)\) maps in each resulting product. Thus at cost \(O((1+\log p)^4)\) the limiting maps yield all \(p\) independent coordinate vectors from **every** nonzero input.

For this fixed \(p\), failure of full rank for some nonzero input at the stated cost is a projectively closed matrix condition, separately scaling-invariant in \(F_0,F_1\), as in Section 3 of [the axial proof](universal_max_axes.md). If it held at infinitely many positive integers \(s\), it would hold after the indicated diagonal substitutions at all sufficiently large real \(s\). The scaled compressions used above are in the corresponding short word spans for each such \(s\). Pass to a convergent subsequence of unit witnesses and then to the limits of these finitely many normalized matrices. Full rank there contradicts closed failure. Hence at some integer frequency the two actual short words give full rank from every nonzero input. The row bound U1 proves (T6a). No prime interval estimate is needed for exclusion of every polynomial bound. \(\square\)

**Consequence for the original dimension question.** Among the left-invariant \(SU(2)\times S^1\) metrics with a nonzero circle coupling along any principal axis and a complete separating band containing the circle phases, there is no finite minimum strictly greater than five. Coincident transverse coefficients give an upper bound of five by [Theorem G](universal_growth.md). Unequal transverse coefficients exclude every finite Euclidean dimension by T and TR. Global operator freeness in the latter case does not by itself imply this last conclusion.
