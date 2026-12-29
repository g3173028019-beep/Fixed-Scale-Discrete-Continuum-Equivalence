# Independent review of global operator growth and the extremal spin expansion

**Finding.** I found no blocking defect in [Theorem G](universal_growth.md) or [Theorem E](universal_growth_top.md). For nonzero mixed circle coupling the dichotomy for the larger operator algebra is valid at every positive time. For the uncoupled triaxial top on \(SU(2)\times S^1\) the proof gives exponential growth outside a countable time set. There is no assertion here that exceptional times actually occur. These are global operator dimensions. They are compatible with polynomial growth from each fixed finite spectral input.

The distinction between the two lists in G matters. The larger algebra can use recovered multiplication operators on the reached space. Recovering these operators uses injectivity of the continuum heat and does not insert zero waits into \(g_+\). For the shorter positive-gap list the exponential conclusion proved from these particular free pairs requires the indicated circle or fundamental coefficient in the observed complex span. Nor does either proof give a spatial lower bound solely from the dimension of the operator span.

## 1. The mixed pencil and its free pair

With the conventions of [U §§3,5](universal_max.md), the right coefficient at fixed circle index \(m\) carries \(Q+mJ_b+cm^2 I\). Align \(b\) with the positive \(z\)-axis and write \(b_0=|b|\). The off-axis terms in \(Q\) have coefficients
\[
    \alpha=(A_{xx}-A_{yy})/4-\mathrm i A_{xy}/2,\qquad
    \gamma=(A_{xz}-\mathrm i A_{yz})/2
\]
on \(N^2\) and \(J_zN+NJ_z\), respectively, plus their adjoints. They vanish simultaneously exactly for rotational invariance about the axis. In spin one the two off-diagonal entries from weight \(-1\) toward \(+1,0\) are \(2\alpha,-\sqrt2\gamma\). The simple branch from the least eigenvalue of \(b_0J_z+Q/s\), after multiplying back by \(s\), therefore has coefficient
\[
              [s^{-1}]\lambda(s)
                 =-2(|\alpha|^2+|\gamma|^2)/b_0<0
\]
in the nonaligned case. A discarded scalar Casimir term only changes the constant in that branch. This establishes the sign and nonvanishing in (G2) with no arithmetic restriction.

For a finite list of translates and a relation affine in \(s\), the coefficient of \(s^{-1-j}\) is the preceding nonzero coefficient times \((-1)^j\sum_h d_h h^j\) plus contributions of lower moment orders. Induction thus gives all vanishing moments, forcing every \(d_h=0\) by the Vandermonde determinant.

For a word with exactly \(r\) raising letters, its heat counts at input frequencies \(m,\ldots,m+r\) determine the word. The first \(r\) counts include the heat applied before raising; only the last may be zero. Different \(r\)'s separate by the final circle frequency. At a fixed \(r\), the quadratic exponential slope is \(-\tau c L\), \(L\) the total number of letters. For a fixed \(L\), the largest linear slope available for a list is
\[
                    -2\tau c\sum_h h n_h+\tau b_0L.
\]
It occurs only when the least-slope branch is selected at each occupied pencil. This statement uses one spectral resolution per occupied power, and no redundant projection at a zero power. Minimizing \(L\) and then \(\sum h n_h\) leaves only those least-branch terms at the largest slope pair. Their algebraic coefficients tend to one before multiplication by the proposed word-relation coefficients, since each spectral projection tends to the weight \(-1\) projection. The empty word is handled either directly or as the unique list of length zero.

After removing the common quadratic and linear exponent, the selected group has a convergent Taylor germ in \(1/s\). A nonzero germ cannot be canceled by the other groups along positive integers, whose slope losses give exponential or faster decay. The exponent differences within the top group are nonconstant by the translate test. The quadratic heat terms contribute only constants to these differences. The independence argument of U2 applies to any finite number of translates here. The algebraic branches are roots of monic characteristic polynomials, bounded near finite branch points. A nonconstant difference must have a pole on some continuation at infinity. Otherwise the symmetric functions of all its branches would be bounded entire functions after removing the finite singularities, forcing a constant germ. Its exponential on a pole branch cannot be algebraic by exponential growth on a suitable ray. Differentiating a shortest nontrivial algebraic-coefficient relation after division by one term then gives a strictly shorter relation unless each remaining coefficient times its exponential is constant. The latter is equally impossible. This rules out the selected relation and proves freeness separately for each fixed \(\tau>0\). Spin one is available on both groups in G.

## 2. The polynomial bound and low-band recovery

The raw basis argument is cleanest with the algebraic coordinate entries \(C^N_{ij}(g)=(e_i^{(N)})^\vee(\rho_N(g)e_j^{(N)})\), where the dual row extracts a monomial coefficient. Taking the Hermitian scalar product with an unnormalized monomial instead can introduce binomial norm factors.  Number fundamental indices \(a,b\) from zero. The two intertwining summands give the explicit identity
\[
\begin{split}
   (N+1)C^N_{ij}\,C^1_{ab}
            ={}&p_a(i) C^{N+1}_{i+a,j+b}\\
               &+(-1)^{a+b}q_b(j) C^{N-1}_{i+a-1,j+b-1},\\
   p_0(i)&=N+1-i,\quad p_1(i)=i+1,\qquad
   q_0(j)=j,\quad q_1(j)=N-j .
\end{split}
\]
Out-of-range coefficients are zero. This follows by multiplying and contracting on the input and using \(\iota_+,\iota_-\) on the output. In particular \(\kappa\iota_-=I\) on degree \(N-1\), because \(\partial_y(yG)+\partial_x(xG)=(N+1)G\), and the two projections sum to the identity by Euler's formula. The signs, linear degrees and one denominator are exact. For \(N=0\) the second term vanishes.

At elementary length \(k\), the final offset has \(O(k)\) size. All intermediate domain restrictions reduce to lower bounds for \(N,i,j,N-i,N-j\) after subtracting the known offsets. There are only polynomially many resulting masks. On a fixed mask every required denominator is nonzero because the current degree plus one is positive. Raising the product of the admissible \(N+t\) factors to the power \(k\) clears every path denominator, at a total degree cost \(O(k^2)\). The exponent of the product of heat factors depends on the input through the number of heat factors and the sum of offsets, of sizes \(O(k)\) and \(O(k^2)\). All other factors are scalars independent of the input. This gives a polynomial upper bound on the operator span on the dense coefficient domain. Restriction to that domain is injective on bounded operators, so no separate norm bound on the rational path expressions is required. For \(SO(3)\) the restriction to even \(N\) at the end is harmless.

The orthonormal weight basis used for the spatial argument is different from this raw coordinate count. Conjugation pairs \((i,j,m)\) with \((N-i,N-j,-m)\) up to phase. Its real combinations retain bounded multiplicity in the four absolute-value labels of G. Allowed displacements remain bounded because every observed multiplier is a fixed finite polynomial of fundamental entries and circle phases. Thus [D](../dimensions_20261227/duality_max.md) gives the five-dimensional upper bound. On the multiplicity-free highest-weight span with coordinates \((N/2,N/2-j,m)\) the quadratic determinant is \(a(dc-b_0^2/4)\), explaining the nonsingularity qualification in the lower bound from [IH](../dimensions_20261227/duality_max_indefinite.md).

For a general separating complete band the left-group-invariant product filtration contains each required isotypic space at a finite stage. Indeed its algebra is dense by separation, and averaging against the appropriate character preserves every finite stage. The projected increasing subspaces have dense union in a finite-dimensional space and therefore eventually fill it. This applies to the first circle phase in G and to the full fundamental coefficient space in E. It gives a fixed word-length overhead in the larger algebra. A free pair then gives an exponential lower bound, and a finite generator list gives an exponential upper bound. This argument does not assert the same fixed overhead in literal positive-gap words.

## 3. The triaxial expansion

Put \(l=j-m_z\), with \(m_z\) the right weight. The residual before division by \(j\) is
\[
      u(J_x^2+J_y^2)-\tfrac v2(J_+^2+J_-^2).
\]
The diagonal after division is \(u(2l+1-l^2/j)\). For the upper off-diagonal the scalar square root in E has expansion
\[
  \sqrt{(1-l/(2j))(1-(l+1)/(2j))}
       =1-\frac{2l+1}{4j}-\frac1{32j^2}
                +O\big((1+l)^3j^{-3}\big)
\]
uniformly for \(l\le j/2\) and sufficiently large \(j\). The second-order cancellation is \(l(l+1)/8-(2l+1)^2/32=-1/32\). Multiplying by \(-v\sqrt{(l+1)(l+2)}\) proves the signs in \(T_1,T_2\). For \(A=2N+1\) the alternative expression for \(T_1\) has diagonal \(-u l^2\) and off-diagonal factor \(v(2l+1)/4\), as required.

Write \(d=a\cosh\theta-a^*\sinh\theta\). Its Schrödinger realization is a coordinate dilation of the ordinary annihilation operator, preserving parity. Substitution gives the claimed \(T_0=w(2d^*d+1)\). On the normalized dilated ground state \(v_0\),
\[
 A v_0=(u/w)v_0+(\sqrt2 v/w)v_2,\qquad
 \langle v_0,(a^2+(a^*)^2)v_0\rangle=v/w .
\]
Thus \(T_1v_0=(w-u)v_0/2-(3\sqrt2 v/4)v_2\), and the excited energy denominator is \(w-5w=-4w\). The resulting second-order coefficient on the scaled matrix is
\[
              \frac{v^2}{32w}-\frac{18 v^2}{64w}
                      =-\frac{v^2}{4w}.
\]
Restoring the factor \(j\) places this term at order \(1/j\) in the unscaled energy. The coefficient vanishes in the transverse axisymmetric limit \(v=0\), outside the triaxial hypotheses.

For the full asymptotic series, at each fixed order the Taylor coefficients of the square root are polynomials in \(l\); multiplying the raising and lowering coefficients yields polynomials in oscillator operators. In the dilated basis these take any finitely supported vector to another such vector. Projecting onto \(v_0\) and choosing the vector corrections perpendicular to it gives the recursive formal coefficients without infinite-dimensional inverse estimates. Every fixed-order vector has geometric decay with a polynomial factor in the original coefficient basis. Cutting to \(l\le j/2\) therefore costs an exponentially small norm error even after applying the finite-band matrix, whose entries grow only polynomially in \(j\). On the retained part the fixed-order Taylor remainder is bounded after multiplication by these vectors by \(O_L(j^{-L-1})\). This supplies a genuine nearby eigenvalue by the finite-dimensional spectral theorem.

The identification of this eigenvalue as the least eigenvalue uses **strictly half-integer** starting spins \(2j\) odd. The lower form bound follows from
\[
     2l-l^2/j=l(2j-l)/j\ge\min(l,2j-l).
\]
Hence bounded spectral values imply uniform tightness in the two endpoint coordinates. Splitting the two ends and padding by zeros gives norm-precompact vectors. The coordinate equations in the limit are the even oscillator at the upper end and the odd oscillator at the lower end. Reversing the finite tridiagonal entries gives the same oscillator coefficients at the lower end with this parity change. Testing against the exponentially decaying Hermite eigenvectors is justified by absolute convergence even if the limiting vector is initially only square summable. Completeness then identifies all possible limiting eigenvalues. The least limiting energy is \(w\) and appears once, while the odd end begins at \(3w\). Any lower eigenvalue than the constructed quasimode along a subsequence would yield two orthogonal unit limits at \(w\), impossible. This proves (E2) to every finite asymptotic order, without assuming a convergent perturbation series in \(1/j\).

## 4. Raising words and the determinant

On the highest left index, multiplication by the highest fundamental matrix entry kills the lower tensor summand. The right deficit \(l\) is preserved with a positive coefficient. In a normalization using unit vectors in the representation and Haar-orthonormalized input/output matrix coefficients, multiplication by the unscaled fundamental entry gives factor \(\sqrt{(2j+1-l)/(2j+2)}\). In particular no allowed right weight is annihilated. Both integer and strictly half-integer intermediate spins have a simple positive ground vector on the selected even-deficit chain by strict negativity of successive off-diagonals and the tridiagonal recurrence. The possible spectral degeneracies with other parity chains do not contribute.

For each fixed raising count \(r\), the obligatory heat factors in \(M_g K M_g K\) contribute the same total \(L_j\) in every column at starting spin \(j\). The remaining waits are \(n_h\) at \(j+h\). The smallest decay exponent is attained by the ground projectors at all occupied intermediate powers, with a positive coefficient from consecutive overlaps. A zero final wait still has the prescribed ground test vector. Distinct raising counts separate by final left spin. This is why the expansion is required only at \(j+h\) with \(2j\) odd, and why the proof does not automatically transfer to \(SO(3)\).

For a difference of count vectors let \(M_k=\sum_h(n_h-n'_h)h^k\), using the first nonzero \(M_m\). For \(m=0,1\) the quadratic energy gives a difference with nonzero quadratic or linear leading term. For \(m\ge2\) the polynomial part is constant and the first varying term is
\[
          (-1)^m\,\frac{-v^2}{4w}\,M_m\,j^{-m-1}.
\]
All higher inverse powers contributing at this same order use earlier moments and vanish. Taking the expansion through two further orders controls the discrete difference at step one and gives eventual strict monotonicity. The order of the column-cost increments for one increasing row pair therefore holds for every increasing pair in the chosen large-spin list. If an assignment places a column with smaller increment at the earlier row and one with larger increment later, swapping strictly reduces the total cost. This proves uniqueness of the leading permutation. Its coefficient cannot cancel in the determinant because a non-ground path always raises its own decay exponent.

The determinant for each fixed finite word list is a nonzero finite sum of exponentials with real exponents. It has finitely many positive zeros by the repeated Rolle argument, and there are only countably many lists. The proof selects an auxiliary set of rows for each list before excluding times. It never uses multiple observation times to establish the rank at one admissible fixed step.

## 5. Independent diagnostics

I checked the displayed raw-coordinate tensor identity with exact rational arithmetic for \(0\le N\le10\), all \(i,j,a,b\), on the determinant-one matrices
\[
                \begin{pmatrix}2&3\\1&2\end{pmatrix},\qquad
               \frac15\begin{pmatrix}3&-4\\4&3\end{pmatrix}.
\]
All 4,048 identities passed, including the lower summand boundaries. The first matrix tests the underlying algebraic identity with no use of unitarity.

Independently of the author's tridiagonal eigensolver, I used 40-decimal bisection on the sign of the leading pivots of the shifted even chain. The following numbers estimate \(j(\lambda_j-a_zj(j+1)-wj-(w-u)/2)\).

| \(u,v\) | \(j=80.5\) | \(j=160.5\) | \(j=320.5\) | Predicted limit |
|---|---:|---:|---:|---:|
| \(5,3\) | \(-0.57233046\) | \(-0.56737407\) | \(-0.56492695\) | \(-0.5625\) |
| \(13,12\) | \(-7.52556469\) | \(-7.35768240\) | \(-7.27764651\) | \(-7.2\) |

These are finite checks of normalization, signs and the first inverse-spin coefficient. The global freeness and polynomial bounds use the analytic proofs. I did not review the separate local obstruction chapter here.
