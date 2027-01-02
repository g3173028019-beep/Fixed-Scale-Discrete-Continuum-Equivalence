# The exact placement transition on the three-sphere

Equip \(G=SU(2)=S^3\) with any left-invariant Riemannian metric and normalized Haar probability. Use the fixed positive mixed heat gaps and either placement criterion of [realization §1](realization.md), including concentration for the stationary-word version. Use any complete finite band containing the four real coordinate functions of \(S^3\). A change of orthogonal Lie algebra axes diagonalizes the cometric, using a round oriented basis with \([X_1,X_2]=2X_3\) and cyclic variants. In the notation of [RF2–RF3](review-frames.md) the nonnegative Laplacian is
\[
          L=aJ_1^2+bJ_2^2+cJ_3^2,\qquad J_i=-\mathrm i X_i,\qquad
                            0<a\le b\le c .
\]
The coordinate energy is \(a+b+c\).

**Theorem TR.** For both placement criteria the minimum dimension is three if any two coefficients coincide. If \(a<b<c\), there is no finite placement dimension. The obstruction already uses only the four coordinate marks, their real linear combinations and the blank. No exceptional triples of unequal coefficients are removed.

Consequently on the plane \(a+b+c=3\) arbitrarily close to the round metric the minimum jumps from three to infinity, even with identical measured band, identical heat action on it and identical subspaces propagated from the constant at every depth. Indeed for \(a>1/2\) every degree at least two has energy greater than four, so cutoff four gives precisely the constant and coordinates. At depth \(m\) the propagated span is the sum through round degree \(m\): the heat preserves degrees, and monomials of degree at most \(m\) are accessible by interpolating the gaps on finite harmonic sums as below.

## TR1. A test confined to a single spin

We record explicitly why coincidences of energies across different spins impose no losses. Write \(\mathcal H_l\) for the round harmonic degree \(l\). Multiplication by a coordinate raises or lowers degree by one. All heat steps preserve the degrees. Given any **finite** degree bound, a finite real linear combination of allowed positive heat steps acts on those degrees exactly as any prescribed function of \(L\). The exponentials \(e^{-s\lambda}\) for the finite set of distinct energies \(\lambda\) are linearly independent as functions of \(s\) on the gap interval, by differentiation and the Vandermonde determinant. The same assertion holds for a time set with a positive accumulation point by analyticity. Thus one may insert identities, isolated numerical energy projections or \(L\) itself, at cost one jump at each location. The construction controls only the finite degrees used.

Here is the relevant local form of the [alternating-cut bound](realization.md). Let \(v\) be a real unit vector prepared exactly from the constant by finite signed measured lists. Suppose \(A_1,\ldots,A_N\) are such lists of operators, each with at most \(s\) positive steps per summand and padded by steps at both ends, satisfying
\[
                         A_i^* A_j v=\delta_{ij}v .
                                                               \tag{TR1}
\]
Then \(N\le V(2s)\), where \(V(r)\) bounds the number of sites within \(r\) jumps in the undirected step support. Indeed the alternating matrix formed from \(k\) such pairs between the two preparations is exactly the \(N^k\)-dimensional identity by successive application from the right. The hidden calculation uses formal list reversals at the indicated places, with no hidden reversibility. Restrict the first central cut to a finite set \(F_k\) of complement mass at most \(e^{-Ak}\). The retained rank is at most \(|F_k|V(2s)^{k-1}\) by the alternating outer-product decomposition. The error norm is bounded by \(C^ke^{-Ak}\) from stationarity and bounded signed coefficients and marks, incorporating the matrix-size factor into \(C\). The lists, including the two outer preparations, are fixed before \(k\) varies. Choose \(A>\log C\). For large \(k\) the retained matrix has full rank. Concentration gives \(\log|F_k|=o(k)\), proving the claim. No global norm bound on the measured lists or on their off-spin action appears.

All real vectors in \(\mathcal H_l\) admit the required preparations, by polynomial expansion with interpolated identities between marks and at the ends. The following operator identity on smooth functions supplies a short measurement of a derivative:
\[
              \sum_{\nu=1}^4 M_{X_3x_\nu}[L,M_{x_\nu}]
                              = -2c X_3 .                       \tag{TR2}
\]
In fact \(Lx_\nu=(a+b+c)x_\nu\), the scalar part vanishes by \(X_3|x|^2=0\), and \(\sum_\nu(X_3x_\nu)(X_jx_\nu)=\delta_{3j}\). Each \(X_3x_\nu\) is a linear combination of the coordinates. Thus, for any energies \(E,F\), the action of \(P_F X_3 P_E\) on \(\mathcal H_l\) can be implemented by real lists with two marks and three positive steps, including both ends. The three slots implement left, middle and right spectral functions, combining adjacent functions when needed. Interpolation through degree \(l+2\) gives the same exactness for the formal adjoint on \(\mathcal H_l\). The ideal operators and their adjoints preserve \(\mathcal H_l\), so repeated paired lists on this degree remain exact. Other degrees with the same energy need not be separated.

## TR2. An angular-momentum distribution at regular energies

On each degree the three \(J_i\) have identical copies of the size-\(l+1\) matrices in [RF3](review-frames.md). In one copy \(J_3\) is diagonal with weights \(l-2r,\ 0\le r\le l\). The operators \(J_1\pm\mathrm i J_2\) move \(r\) by one with nonzero coefficients until the appropriate boundary. Thus \(L\) preserves the two chains \(r\) even and \(r\) odd. On each it is irreducible real symmetric tridiagonal: its off-diagonal part is
\[
      \frac{a-b}{4}\left[(J_1+\mathrm i J_2)^2+
                             (J_1-\mathrm i J_2)^2\right].
\]
Each chain has simple spectrum, since the first component determines every component by the eigenvalue recurrence. The diagonal \(J_3\) preserves both chains.

Put \(Q_i=J_i/l\), \(H=L/l^2\), and fix \(a<e<b\). In each sufficiently large degree choose a unit eigenvector \(v_l\) in one chain with energy \(H v_l=e_lv_l,\ e_l\to e\). To verify existence, choose a unit \(n\in\mathbb R^3\) with \(a n_1^2+b n_2^2+c n_3^2=e\). The matrix \(n\cdot Q\) has top eigenvalue one by rotating axes (equivalently by the same raising and lowering argument with Casimir \(l(l+2)\)). For a unit top vector \(w\),
\[
            \sum_i\|(Q_i-n_i)w\|^2=2/l .
\]
Hence \(\|(H-e)w\|=O(l^{-1/2})\). Spectral resolution gives the desired eigenvalue, and a corresponding eigenvector can be taken in one chain.

**Lemma TR2.** For any such choice of eigenvectors the spectral probabilities of \(Q_3\) in \(v_l\) converge weakly to the probability with density proportional to
\[
   \frac{\mathbf 1_{\{|z|<R\}}}{\sqrt{F(z)}},\qquad
   F(z)=16[b-e+(c-b)z^2]\,[e-a-(c-a)z^2],\qquad
   R=\sqrt{\frac{e-a}{c-a}} .
                                                               \tag{TR3}
\]

**Proof.** We give a polynomial calculation for the limiting angular dynamics. In commuting variables \(x,y,z\) write \(h=ax^2+by^2+cz^2\) and define the derivation
\[
        D x=4(c-b)yz,\quad D y=4(a-c)zx,\quad D z=4(b-a)xy .
\]
Use any fixed ordering for putting the matrices \(Q_1,Q_2,Q_3\) into polynomials. Products of fixed polynomials respect this rule up to \(O(1/l)\) in norm since \([Q_i,Q_j]=-2\mathrm i Q_k/l\) cyclically and \(\|Q_i\|\le1\). For fixed \(j\ge0\) and any polynomial \(p\),
\[
       \big(\mathrm i l\,\operatorname{ad}_H\big)^j p(Q)
                          =(D^j p)(Q)+O_{j,p}(1/l).
                                                               \tag{TR4}
\]
To justify iteration, on each generator the commutator acts exactly by the displayed quadratic with the product replaced by the average of the two possible orders. Apply the noncommutative product rule throughout before reordering. For fixed \(j\) this is a finite expression with coefficients independent of \(l\), reducing to \(D^jp\) in commuting variables.

Both \(x^2+y^2+z^2\) and \(h\) are invariant under \(D\). On \(v_l\) calculations modulo the ideal generated by
\[
                 x^2+y^2+z^2-1,\qquad h-e
\]
are valid up to \(o(1)\) in vector norm. Move each defining factor to the right before application, using the Casimir and \(e_l\to e\). Modulo this ideal
\[
  x^2=\frac{b-e+(c-b)z^2}{b-a},\qquad
  y^2=\frac{e-a-(c-a)z^2}{b-a},\qquad
  (Dz)^2=F(z),\qquad D^2z=F'(z)/2 .
                                                               \tag{TR5}
\]
The last identity follows directly by differentiating \(4(b-a)xy\).

Take any subsequential weak limit \(\nu\) of the probabilities on \([-1,1]\). From the identity for \(y^2\), testing on the vectors \(g(Q_3)v_l\) for polynomials \(g\), positivity gives \(\int g^2(R^2-z^2)\,d\nu\ge0\). Thus \(\nu\) is supported on \([-R,R]\). The expectation in \(v_l\) of every commutator with \(H\) vanishes. Apply (TR4) to \(p=g(z)Dz\) and use (TR5) to obtain
\[
                   \int \left(Fg'+\tfrac12F'g\right)d\nu=0.
                                                               \tag{TR6}
\]
It holds for every \(C^1\) function by polynomial approximation of its derivative and integration. On the open interval \(F>0\), the integrand equals \(\sqrt F(g\sqrt F)'\). Consequently \(\sqrt F\,\nu\) is a constant multiple of Lebesgue measure there, by testing compactly supported derivatives. The roots at \(\pm R\) are simple, so this density for \(\nu\) is integrable and already satisfies (TR6) by integration. Any remaining endpoint atoms vanish by the nonzero values of \(F'\) there. Normalization now gives (TR3) and uniqueness of the limit.

## TR3. Diverging spectral support and the placement dichotomy

The scalar \(z\) generates an unbounded list of independent time derivatives on this regular energy surface. Explicitly let \(p_0(z)=z\) and
\[
      p_{j+1}(z)=F(z)p_j''(z)+\tfrac12 F'(z)p_j'(z).
\]
Then \(D^{2j}z=p_j(z)\) modulo the same ideal by (TR5). Since the leading term of \(F\) is \(Bz^4\) with \(B=-16(c-b)(c-a)\ne0\), a leading term \(uz^r\), \(r\ge1\), yields \(Bur(r+1)z^{r+2}\). Thus \(\deg p_j=2j+1\).

The vectors
\[
     \big(\mathrm i l(H-e_l)\big)^{2j} Q_3 v_l
       =\big((\mathrm i l\,\operatorname{ad}_H)^{2j} Q_3\big)v_l
       =p_j(Q_3)v_l+o(1)
\]
have, for any fixed number of consecutive indices starting at zero, a Gram matrix converging to that of the \(p_j\) in (TR3). It is positive definite since the interval has positive length and the degrees are distinct. Hence \(Q_3v_l\) has nonzero projections to a number \(N_l\to\infty\) of distinct energies of \(H\). Otherwise the powers applied to that vector would lie in the span of too few spectral projections. The same holds for \(X_3v_l=\mathrm i l Q_3v_l\).

Put \(E=l^2 e_l\) and let \(F_j\), \(1\le j\le N_l\), be those energies in the original normalization of \(L\). Define \(B_j=P_{F_j}X_3P_E\). Within the selected copy and parity chain the initial \(E\)-eigenspace is one-dimensional. All the operators in this expression and their adjoints preserve the chosen chain, including when other chains or other degrees have the same numerical energy. Thus
\[
       B_i^*B_j v_l=\delta_{ij}\|B_jv_l\|^2v_l .
\]
Since the operators \(B_j\) are real, one nonzero real or imaginary part of \(v_l\), normalized, satisfies the same identities with the same positive factors. Applying (TR1) to the lists implementing \(B_j/\|B_jv_l\|\) gives \(N_l\le V(6)\). This contradiction proves the triaxial assertion. No uniform error tolerance for the finite interpolations is claimed.

Even the number of immediate spectral neighbors is unbounded. Indeed (TR2) gives a finite sum on this input after inserting intermediate spectral projections, so \(D_E(2)\ge N_l\) in the notation of [realization §1](realization.md). A uniform one-mark neighbor bound would imply \(D_E(2)\le D(1)^2\). This counting consequence alone would lose the input multiplicity in the ordinary obstruction. The exact return to one prepared state in (TR1) is what avoids that loss.

When two coefficients coincide, relabel axes so that \(L\) is a linear combination of the Casimir and \(J_3^2\). The degree and two opposite-side weights give the bounded-fiber grid in three coordinates described after [RF3](review-frames.md), with the circle coordinate omitted. Every fixed complete band lies in finitely many degrees by ellipticity. Each of its functions is therefore a polynomial of bounded degree, and multiplication has bounded displacement in this grid. The upper theorem of [realization §4](realization.md) applies. The coordinate experiment reaches all round polynomial degrees through \(m\) in \(m\) marks, of dimension comparable to \(m^3\). For example (TR1) applies to the maps sending the unit to an orthonormal basis of that span and vanishing on its orthogonal complement, implemented on the degrees needed for the pair by a rightmost constant projection and interpolated blank steps. Their cost is at most \(m+1\). Packing gives the matching minimum three. This completes Theorem TR.

The source of the obstruction is visible in a single integrable reduced dynamics. On the regular orbit with fixed \(h=e\) and unit squared radius, \(x\) has fixed sign, \(z\) oscillates between the two simple turning points of \(F\), and the period is \(2\int_{-R}^R dz/\sqrt{F(z)}\). Formula (TR3) is its normalized time distribution. The functions \(D^{2j}z\) are independent even on one such periodic orbit, which precludes finite Fourier support of its coordinate as a function of time. Unbounded local spectral reach here does not require a chaotic reduced orbit.

## TR4. Finite left quotients, including \(SO(3)\)

Let \(\Gamma\) be a finite subgroup acting by left multiplication on \(G\). Every left-invariant metric descends to \(\Gamma\backslash G\). For every triaxial triple, all sufficiently high complete finite bands on this quotient have no finite placement under either criterion. If \(\Gamma\) lies in a circle subgroup, the minimum in the axisymmetric case is three for all sufficiently high bands. In particular the dichotomy holds on \(SO(3)\).

**Replacing the missing coordinates.** There is a finite real polynomial embedding \(f=(f_1,\ldots,f_s)\) of this quotient, equivariant for right multiplication on \(G\) with orthogonal action on the target. One choice uses the entries of
\[
                  \sum_{\gamma\in\Gamma}(\gamma g)^{\otimes j},
                   \qquad 1\le j\le 2|\Gamma|,
\]
in real quaternion coordinates. Right multiplication is orthogonal. Orbit separation follows by applying a polynomial of degree at most \(2|\Gamma|-1\) that is one at one point of one orbit and zero at all other points of two distinct orbits. Use a product of affine factors. Equivariance and transitivity give constant differential rank. Injectivity on the quotient rules out rank less than three by the constant rank theorem, and compactness gives the embedding.

Write \(G_{ij}=\sum_\nu (X_i f_\nu)(X_j f_\nu)\). Its determinant is a positive constant. Indeed \(f^*\delta\) is right-invariant upstairs, and its volume relative to round volume is constant by transitivity. The frame \(X_i\) is round orthonormal. Consequently \(G^{-1}\) has invariant polynomial entries by the adjugate formula, since the fields commute with left translation and preserve polynomial degree. Define
\[
                  h_\nu=\sum_i(G^{-1})_{3i}X_i f_\nu .
\]
All these functions descend and \(\sum_\nu h_\nu X_j f_\nu=\delta_{3j}\). In place of (TR2) use
\[
     \sum_\nu M_{h_\nu}[L,M_{f_\nu}]
           - M_{\sum_\nu h_\nu Lf_\nu}=-2cX_3.
\]
All functions used as multipliers here are fixed invariant polynomials, so a sufficiently high complete band contains them. The three-step interpolation applies again, now on degrees raised by at most twice a fixed polynomial degree. Every real vector in a finite sum of descended harmonic degrees is exactly preparable: polynomials in the embedding coordinates are uniformly dense, and applying a spectral projection onto a sufficiently large finite set of energies yields dense span in its finite-dimensional range. That span is the whole range. Each polynomial and the following projection require only finite interpolation on the degrees visited.

The descended \(L^2\) is the left-\(\Gamma\)-invariant space. Infinitely many degrees contain nonzero invariant vectors by harmonic completeness and infinite dimensionality. In each such degree \(J_i\) still preserve the descended space, with the same Casimir and hence at least one full copy by the ladder calculation. The triaxial proof applies on this unbounded sequence of degrees.

Finally, for \(\Gamma\) in a circle choose the opposite-side rotation axis in the grid proof to contain that circle. The invariant vectors are exactly the allowed opposite weights, so restricting the grid gives the same upper bound for the axisymmetric metric. For the lower bound choose three embedding coordinates independent in differential on a patch. Their ordinary monomials through degree \(m\) are linearly independent because their joint image contains an open set in \(\mathbb R^3\). The same constant-root bound as in TR3 applies. No upper classification for other finite subgroups in the axisymmetric case is needed for the triaxial obstruction.
