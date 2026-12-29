# Independent review of the all-parameter axial dichotomy

**Verdict.** I found no blocking error in [Theorem A](universal_max_axes.md), including the perpendicular chain, the newer integer-spin variant, and the passage from polynomial rank failure to exponential growth of support balls. The conclusion uses the full positive-gap protocol with one common band identification. It gives an explicit exponential lower bound on the **supremum over centers**, without any claim of one center working at all scales. The uniformity in observation time means that each prescribed positive step separately satisfies the dichotomy. There is no inference of a common realization across different steps in the nonparallel case.

## 1. The branch calculation and (A7)

I use the conventions \(N=J_x+iJ_y\), \([J_z,N]=N\), \(a=e_z\), \(v=u e_x+c e_z\), \(u>0\), from [U](universal_max.md) and A.

For \(0<c<1\), spin \(j=(p-1)/2\) is integral. In the \(J_v\) basis the nonaxial component of \(B\) couples all adjacent weights when \(s\ne0\), giving simple real spectrum. At \(s=0\) each double space with weights \(r,-r\), \(r\ge1\), has compressed derivative diagonal with entries \(bcr,-bcr\), since the weights differ by at least two. The two analytic branches interchange their **ordered positions** across the crossing. A small detour realizes the same continuation, since the isolated pair after removal of its constant and division by \(s\) has simple analytic branches. At infinity \(B\) has distinct slopes, so the negative real end has the reverse ordering. If \(S\) is the product of the swaps \((1\,2),(3\,4),\ldots,(p-2\,\,p-1)\) and \(R(i)=p-1-i\), the resulting monodromy \(RS\) starts at 0, then visits \(p-1,1,p-3,3,\ldots,2,p-2\), before returning to 0. This is transitive.

For \(c=0\), the half-integer chain at \(j=p-1/2\) has \(p\) weights with paired sums \(-1\) under reversal. The nonzero second-neighbor coefficient of \(J_x^2\) gives a real symmetric irreducible tridiagonal chain, including at \(s=0\), so all \(p\) possible squared half-integer values occur once there. The continuation gives reversal with no swaps. Each orbit sum of eigenvalues is single-valued and bounded near every finite point, since every root is bounded by the matrix norm there. At infinity it has at most linear growth. It is therefore affine. Reversal invariance gives orbit slope \(-b|S|/2\). At zero the derivative of every line except the lowest is zero because the compression of \(J_z\) to the corresponding pair of \(J_x\)-weights is zero. The remaining derivative equals the trace derivative \(-bp/2\). An orbit with positive cardinality must therefore contain the lowest branch and have size \(p\). This also explains why the displaced weight average of this chain matters.

In either case the transitive degree-\(p\) group contains a \(p\)-cycle. The rational zero-sum submodule is irreducible already for this cycle, since its polynomial is \(\Phi_p\) of degree \(p-1\) and is irreducible over \(\mathbb Q\). For the simultaneous group acting on the shifted pencils, the projections onto the individual groups are onto. Extra finitely many deleted points can be avoided when deforming loops. The finite set of points supporting nonidentity local permutations is nonempty by transitivity and generation of the punctured-plane fundamental group by small loops. Its different translates are distinct. A based small loop at a point in the symmetric difference of two translated sets acts nontrivially on exactly one of those two zero-sum modules. This proves inequivalence for the common group even when other shifts also ramify at that point. It does not require disjoint branch sets or a direct-product monodromy group.

A constant relation continues to the same constant, so the kernel of the sum map modulo constants on the rational coefficient modules is invariant. A minimal nonzero invariant subspace in the kernel would project isomorphically onto each summand it meets. Pairwise inequivalence allows only one such projection, hence forces a whole summand into the kernel. Within one summand a difference of two eigenvalue branches has nonzero slope. This contradiction proves (A7) for all finite sets of distinct integer shifts.

## 2. Algebraic closure and specialization

Fix the word-cost bound and target rank. The number of words is finite since every letter cost is positive. Their columns on \(\xi\) are linear in \(\xi\) and multihomogeneous separately in the five raw matrices \(F_h\), with degrees depending on the word. Each minor is homogeneous in \(\xi\), and its multidegree in the matrices is the sum of its chosen column degrees. Thus its zero set is an algebraic incidence in affine matrix space times projective vector space. Projection to the matrix tuple is closed by the projective-properness input in [U, Section 4](universal_max.md). Compactness in the ordinary complex topology alone would not have supplied the required algebraic equations. Independent nonzero scalar changes of the five matrices preserve the incidence pointwise in projective \(\xi\). Taking multihomogeneous components of a finite polynomial generating family therefore still cuts out exactly the bad set.

For a fixed such equation, after spectral expansion the exponents have fixed multiplicity totals separately at each shift. Different multi-indices therefore give nonconstant exponent differences by (A7). Near positive infinity every branch has a convergent Laurent series with at most a simple pole, and the projectors are analytic in \(1/s\). Within a real slope class the common exponential can be factored out leaving an analytic germ in \(1/s\). A largest nonzero slope class would dominate along all sufficiently large positive arguments, since its leading nonzero Taylor term is a nonzero constant times a power of \(1/s\). Infinitely many positive integer zeros preclude this. This step does not require any Diophantine condition on \(\tau\) or on the real slopes.

I checked the remaining independence argument of [U2](universal_max.md) with the enlarged branch list. A nonconstant difference \(g\) of exponents is bounded on all branches near all finite points. If it had no pole on any continuation at infinity, the elementary symmetric functions of its finite monodromy orbit would be bounded entire and constant. The germ itself would then be constant, impossible. On a continuation with a pole, \(e^g\) grows faster than every polynomial along a suitable ray, precluding algebraicity. A minimal relation over algebraic functions, divided by one term and differentiated, would give a shorter relation unless every normalized summand were constant. This would give an algebraic exponential of such a difference. The proof works over \(\mathbb C(s)\) without restrictions on the numerical constants. Each coefficient in the expansion by multi-indices thus vanishes individually. There are finitely many defining equations, and their neighborhoods at infinity can be intersected. The simultaneous free scalars, including zero, in (A11) are legal polynomial substitutions. No singular heat matrix is installed in a measured model.

## 3. Conjugation and (A10)

The weighted limit needs more than convergence of the original eigenframes. Let \(\mathcal D_m\) be the span of generator words of length at most \(m\). The generator commutators are linear in the generators, so the product rule gives \([\mathcal D_m,\mathcal D_n]\subset\mathcal D_{m+n-1}\). Weight-displacement projection preserves the filtration because each monomial in \(J_z,N,N^*\) has fixed displacement. The \(r\)-th normalizing skew generator can therefore be chosen in \(\mathcal D_{r+1}\) by division by \(bd\) on each nonzero displacement \(d\). Such division changes a real symmetric off-diagonal coefficient to a real skew one, with the required choice of sign. Iteration retains the degree constraint at every order. Simple spectral projections of \(B\) justify the finite Taylor approximant of the orthogonal eigenframe.

After scaling by \(s^{-1}D_s(\cdot)D_s^{-1}\), a term of Taylor order \(r\) survives only at displacement \(r+1\), hence is a multiple of \(N^{r+1}\). The discarded Taylor tail tends to zero by taking order above the fixed maximum displacement \(2j\). In particular the three limits commute as polynomials in \(N\), and \(X,iY\) have leading term \(N/2\). Diagonalization gives the two differently scaled limits
\[
    s^{-1}\widehat{Q+sB}\longrightarrow bJ_z,\qquad
    s^{-2}\widehat{Q+sB}\longrightarrow W^2+bZ=0.
\]
The commutator with \(J_v\) yields \(\zeta W'=u iY\), since \([J_z,J_x]=iJ_y\). Together with the Casimir limit this gives
\[
      (\zeta W')^2=(W-cZ)^2+u^2 Z^2
                       =W^2(1+2cW/b+W^2/b^2).
\]
For \(w=u\zeta/(2b)\) and \(D=1-cw-u^2w^2/4\), the identity
\((D-wD')^2=D^2+2cwD+w^2\) verifies \(W_*=bw/D\). The linear response of the difference of the two sides at degree \(r+1\) is \(2(r-1)(u/2)\) times a change in the coefficient of degree \(r\). Thus the truncated identity determines \(W\) through \(2j-1\), enough to determine \(Z=-W^2/b\) through \(2j\). It does not require knowledge of the last undetermined coefficient of \(W\).

The logarithmic derivative in (A9) has sign \(-Z\). Therefore
\[
 P_*^h J_zP_*^{-h}=J_z-h\zeta P_*'/P_*=J_z+hZ.
\]
The finite-\(s\) relative matrix diagonalizes a matrix converging to \(bJ_z+h bZ\), with distinct limiting diagonal entries. Its \(i\)-th column lies on the corresponding eigenline and has \(i\)-th coordinate tending to one. The limiting eigenline has that coordinate nonzero, so normalization there makes the vectors converge. This is valid even though the diagonal similarity can have unbounded condition number. It proves (A10). On the perpendicular chain \(z=N^2\) the log derivative becomes \((8b)^{-1}(1-z/(16b^2))^{-2}\). For \(c>0\) the two roots of \(D\) are simple and nonzero, and the log derivative has positive coefficients starting at degree one. These give exactly the stated positivity of \(P\) and a genuine double pole of \(P'/P\), excluding rationality.

## 4. Power-series ranks

I verified the recurrence of Lemma A1 independently. In the missing-linear-coefficient case the two initial combinations have exact orders two and three because the degree-two terms cancel in the second, and its degree-three coefficient is \(p_3(1-q^{-3})(1-q^{-1})\). Products through degree eight respect the separate exponent bounds. If the linear coefficient is present, powers of \(H_q-1\) suffice.

For the induction, the normalized shifted representatives tend coefficientwise to the monomials of \(S_M\). Adding their products by \(H_q(z)\) gives the limiting space \(\mathcal E\) of dimension \(2|S_M|\). For \(F=A+BP\) with nonzero polynomials \(A,B\) of degree at most \(M\), the polynomial
\[
                 BV A'-(B'V+BU)A
\]
has degree at most \(2M+3\) and order at least \(\operatorname{ord}F-1\). If it vanished identically, then \(A/B\) and \(P\) would have equal logarithmic derivatives, contradicting nonrationality. The pure cases are immediate from \(P(0)=1\). Taking jets through \(2M+4\) is therefore injective on \(\mathcal E\). Row reduction yields at least \(2M\) distinct orders, leaving at most five missing in that interval. For \(M<n\le2M\) the six candidates \(n,n-2,\ldots,n-6\), omitting \(n-1\), are nonnegative and distinct. At least one occurs. The two additional small-argument factors give exactly the required offsets in the limiting span. Their indices are fresh, preserving the exponent bounds. The limiting representatives at the required coefficient positions give a triangular invertible matrix. The finite-\(q\) inverses converge, and the structurally missing degree one is identically zero throughout when applicable. Thus exact leading orders in the actual finite-\(q\) spaces follow. Formal series are used before passing to the length-\(p\) chain, where every required leading order is \(<p\).

## 5. The two rank-one words and (A13)–(A14)

The short backward words are taken in the correct order. Since \(F_{-1}\) is \(I\) plus an idempotent, it obeys \(F_{-1}^2=3F_{-1}-2I\). Hence \(U_2=L_{-2}-3L_{-1}+2L_0\) is \(F_{-1}(F_{-2}-I)F_{-1}A\). Writing \(G_1=I,G_2=F_{-1}\), both products have the form
\[
           U_i=G_iT_{-i}e_{p-i}e_{p-i}^{\mathsf T}T_{-i}^{-1}G_iA.
\]
Inserting \(F_2=T_2e_0e_0^{\mathsf T}T_2^{-1}\) in \(L_2=F_1F_2F_1A\) proves (A13).

Here is a direct check on the small denominators. Let \(D'\) be the positive diagonal change from the real orthogonal \(V_s\) coordinates to the final chain coordinates, incorporating both \(D_s\) and the fixed rescaling of the weight basis. Write \(d_j=D'_{jj}\). Put
\[
             \widetilde\chi_i=
                  e_{p-i}^{\mathsf T}T_{-i}^{-1}G_i A F_1 T_2 e_0 .
\]
In the real orthogonal coordinates \(T_h^{-1}=T_h^{\mathsf T}\), and \(G_i,F_1,A\) are symmetric. There the two scalars are identical by ordinary transposition. In the final coordinates the first is multiplied by \(d_0/d_{p-i}\) and the second by its reciprocal. Consequently the exact relation is
\[
                     \chi_i=(d_0/d_{p-i})^2\,\widetilde\chi_i .
\]
This establishes nonvanishing as soon as the transposed entry has nonzero limit. It also predicts the suppression by \(s^{-2(p-i)}\) on the full chain, or \(s^{-4(p-i)}\) on the parity chain, up to fixed positive factors.

In the limit \(A F_1=P(qz)P(z)^{-1}\), \(T_2e_0=P^2e_0\), and \(T_{-i}^{-1}=P^i\). For \(i=2\), the extra term in \(G_2\) has image in the top line because \(P^{-1}e_{p-1}=e_{p-1}\). This line is killed by \(e_{p-2}^{\mathsf T}P^2\). Thus
\[
            \lim \widetilde\chi_i=[z^{p-i}] P(z)^{i+1}P(qz)>0
                     \qquad (i=1,2),
\]
including the oblique case where the first-degree coefficient is absent. The normalized word therefore converges to
\[
            \big(P A^{-1}P e_0\big)e_{p-i}^{\mathsf T}P^i A .
\]
The constant coefficient of the common output vector is one. The first operator acts nontrivially on the top line. The second acts nontrivially on every vector of order \(p-2\), irrespective of its coefficient of degree \(p-1\). This verifies precisely the exceptions to forward triangular growth.

The division by \(\chi_i\) occurs at each finite \(s\), where it is a permissible scalar in the linear span. The normalized words at finite \(s\) have costs at most six and eight, respectively. A unit bad vector can be chosen separately after each diagonal similarity. Compactness of the unit sphere gives a subsequential nonzero limit, and every vanishing rank minor still vanishes for the normalized words because the latter have finite limits. No uniform bound on the reciprocals of \(\chi_i\) is needed.

## 6. From uniform rank to the spatial conclusion

The order of the forward letters is correct. A product of blocks \(H_q^{e_i}A\) gives multiplication by the product of \(H_q(q^i z)^{e_i}\) followed by \(A^\ell\), with span equivalently \(f(q^{\ell-1}z)A^\ell\) by reversing the exponent list. The cost is at most \(17\ell\), including the final \(A\). With \(M=8\cdot2^k,\ p>M,\ \ell=2+3k\), input order \(r\) permits \(p-1-r\) further upward moves. If that number is at least \(M\), the representatives of \(S_M\) have at least \(M\) distinct surviving leading orders after multiplication. Otherwise a representative reaching the top and the first normalized operator reset to order zero, except for one missing move when the second normalized operator resets directly. This gives all nonzero inputs the required rank at cost
\[
                      2(17\ell)+8=102k+76 .
\]
The argument is simultaneous over projective input vectors. It yields (A6) for all sufficiently large positive integers \(m\) at the fixed chosen spin. It does not require a common frequency across the different \(k\)'s.

For the quotient step, a circle multiplication shifts \(m\) after the heat acts. Two shifts in one direction followed by two back therefore give \(F_{\pm1} F_{\pm2} F_{\pm1} F_0\), as claimed. Each of the five complete words preserves the specified spin, left index and final circle frequency. For the perpendicular axis it preserves the parity chains as well. Orthogonal projection onto the chosen block thus intertwines those short words, even though individual circle letters do not preserve the frequency. The omitted scalar factors are nonzero and constant on that block for each short word, hence do not affect its iterated spans.

The fundamental coefficient space and the circle phases reach the entire \(L^2\) by (U8). The atomic rows then have total span, so some row projects nontrivially onto the chosen quotient. If its support ball is finite, each composition of total cost at most \(102k+76\) applied to this row lies in the span of the rows in that ball by [U1](universal_max.md). Infinite ball sizes already satisfy the lower bound. This proves (A3) without any bound on the cost of reaching an input in the quotient from the unit. A separated subset of \(\mathbb R^n\) with positive separation \(a_{\rm site}\) and jump bound \(L\) has
\[
                   \sup_y |B_R(y)|\le (1+2RL/a_{\rm site})^n
\]
by Euclidean ball packing. It contradicts (A3) for each finite \(n\). In particular the argument needs only the comparison hypotheses of U1 and no gap on the hidden spectrum.

For parallel axes, the right axial circle resolves each right weight \(r\) independently of the spin \(j\) and circle frequency \(m\). The left group times those two circles acts transitively and multiplicity-freely. The quadratic part of \(j(j+1)+r^2\pm bmr+m^2\) has determinant \(1-b^2/4>0\). The band separates points. These are the assumptions of [IH](../dimensions_20261227/duality_max_indefinite.md). For [D](../dimensions_20261227/duality_max.md), the four absolute-value integer labels in U have bounded fibers after realification and bounded displacement under the fundamental and circle multipliers. This checks the use of the previous theorems as inputs, giving minimum five. I did not reprove IH or D. The first-band computation in (U7) is invariant under the simultaneous rotation of axes and replacing \(v\) by \(-v\). Proposition U4 thus supplies the stipulated family recognition from the fourth tensor.

## 7. Integer-spin perpendicular variant and wider metric family

I also checked (A15), added during this review. For \(j=p-1\) the selected chain has \(p\) distinct eigenvalues at zero, necessarily the \(p\) values \(0,1,4,\ldots,j^2\). In the \(J_x\) basis, for \(r\ge2\) the two signs have disjoint target weights, so the second-order coefficient is
\[
 \frac{b^2}{4}
 \left(\frac{D-r(r-1)}{2r-1}-\frac{D-r(r+1)}{2r+1}\right)
          =\frac{b^2(D+r^2)}{2(4r^2-1)} .
\]
At zero the whole projected squared norm \(b^2D/2\) goes to the energy-one line of the invariant chain. Hermitian symmetry gives the same reverse norm, and the remaining transition from that line to energy four has squared norm \(b^2(D-2)/4\). These are exactly the other two coefficients in (A15). Only the zero-energy coefficient is negative. The total vanishes by the affine trace, so no proper nonempty subset sums to zero. Each monodromy orbit gives an affine sum and must therefore be the full chain. This supplies the same (A7) argument on \(SO(3)\), with \(z=N^2\) nilpotent of order \(p\).

The extension to \(d_1J^2+d_2J_v^2+d_3HJ_a+d_4H^2\) uses the stated positivity, nonzero \(d_2d_3\), nonparallel axes and reached coefficient blocks. Removing the scalar terms is harmless in finite block rank tests. The common exponential coefficient is real and nonzero even if \(d_2<0\), sufficient for the largest-slope argument. The conclusion for this wider class is the obstruction under its observation assumptions. The sharp parallel classification and the fourth-tensor recognition were checked for (A1).

This is an analytic review. I independently derived the signs, orders, rank costs, scaling identity and branch arguments above. The author's finite diagnostics provide separate tests. I have not assessed priority in the literature.
