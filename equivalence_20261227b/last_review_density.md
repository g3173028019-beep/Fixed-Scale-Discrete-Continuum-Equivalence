# Independent audit of even-level separation and volume growth

**Verdict.** I found no blocking defect in [LSQ](last_spacing.md) or in the derivation of [LD](last_density.md) from (LD1), (NO8) and the product structure of [NR](next_ranks.md). The proof of the second line of (LD1), concerning the individual square coefficients, is outside this audit. The lower volume exponents follow with precisely the stated distinction between all large radii and unbounded subsequences. The optional argument at the end of LSQ permits a smaller spacing constant in the same probability law, as detailed in Section 3 below.

## 1. The compact pencil and a uniform splitting direction

Work on the real even mean-zero subspace of round \(L^2\). Set \(A=L_0^{-1/2}\) there and let \(c(u)=\overline{\rho Au}/\bar\rho\). The identity
\[
        \langle z,K_\rho u\rangle
             =\int\rho (Az-c(z))(Au-c(u))\,d\sigma
\]
shows positivity and injectivity, since \(Au\) is round mean zero. For \(K_\rho u_j=\kappa_j u_j\), the function \(v_j=Au_j-c(u_j)\) has weighted mean zero. Applying \(L_0^{1/2}\) first gives \(\rho v_j=\kappa_j L_0^{1/2}u_j\), since the left hand side already has zero round mean. This yields the stated equation and conversely the eigenvector \(L_0^{1/2}v_j\) for any positive even eigenline. The constant line is absent from this pencil and remains uniformly separated in the original spectrum by min–max. The \(v_j\) have gradient norm one and weighted squared norm \(\kappa_j\).

Differentiation of the bilinear identity at fixed \(z,u\) gives the formula \(\int h v_i v_j\,d\sigma\), since all derivatives of the subtracted constants pair with weighted mean-zero functions. All line directions used in this proof should be understood as **even** polynomials. A round unit vector through degree \(B^4\) has supremum \(O(B^4)\) by the diagonal kernel of that finite harmonic sum. Thus the first two norm derivatives of the compact pencil are polynomially bounded throughout the conditional line segment, since \(\bar\rho\) is uniformly bounded below.

For the consecutive indices in the proof, uniform Rayleigh comparison gives \(\lambda_j\le C B^2\), \(\kappa_j\ge cB^{-2}\) and \(\kappa_j\le C\). Therefore for real eigenvectors \(v,w\),
\[
 \|v^2-w^2\|_2^2+\|2vw\|_2^2
  =\|v^2+w^2\|_2^2
  \ge \left(\int(v^2+w^2)\,d\sigma\right)^2\gtrsim B^{-4}.
\]
The uniform \(H^4\) bound on each eigenvector is \(O(B^4)\) by twice applying the fixed round elliptic estimate to \(L_0v=\lambda\rho v\). Multiplication in \(H^4\) costs \(O(B^8)\) for the products. Projection above degree \(B^4\) gains \(O(B^{-16})\) in \(L^2\), so both errors are \(O(B^{-8})\). Some direction in the fixed even orthonormal basis of dimension \(O(B^8)\) therefore has a coefficient at least \(cB^{-6}\) on one of the two functions. Simplicity identifies the first coefficient with the derivative of the adjacent gap and the second with twice the off-diagonal derivative of the pencil. This verifies (LSQ2), allowing an enlarged exponent to absorb constants.

## 2. Small gaps along lines and the probability estimate

The sum \(F_l\) of the largest \(l\) eigenvalues is a supremum over **fixed** rank-\(l\) projections. The Lipschitz bound is \(l\sup\|K_\rho'\|\). Adding a quadratic with second derivative at least \(l\sup\|K_\rho''\|\) makes every function in the supremum convex, hence also its supremum. On a chord of length at most two this controls the total variation and supremum of the one-sided derivative by a polynomial in \(B\). No estimate on the number of crossings is required.

On the simple prefix locus, differentiation of the eigenvector equations and cancellation between indices in the same prefix give (LSQ3) with the positive sign and the factor two. The infinite sum for each input converges because of the gap at the prefix cut and square summability of the derivative matrix column. The density of the second derivative measure of the corrected convex function on this open locus dominates the nonnegative sum, including its factor two, when the correction is chosen as above. Its total mass on the chord is polynomially bounded. Thus the portion where \(0<d<\delta\) and the off-diagonal alternative holds has length \(O(B^C\delta)\). This argument needs no lower bound on the gap at nearby points outside the simple locus.

For the diagonal alternative, \(d=2F_j-F_{j-1}-F_{j+1}\) is a Lipschitz function with derivative of bounded variation. With \(z=\min(d,\delta)\), \(z'=d'{\bf1}_{\{0<d<\delta\}}\) almost everywhere, since the derivative vanishes almost everywhere on any fixed level set. The one-dimensional integration by parts formula gives
\[
 \int d' z'\,dt=[d'z]_{\rm endpoints}-\int z\,d(d')
     \le\delta \big(2\|d'\|_\infty+\operatorname{Var}(d')\big).
\]
Endpoint traces may be taken from inside the segment. The same length bound follows on \(|d'|\ge B^{-C_3}\). Jumps of the derivative are included in the variation bound.

For dyadic \(B\), the block at dyadic scale \(B^2\) in [NO, Section 3](next_octaves.md) has degree cutoff \(B^4\), dimension \(O(B^8)\) and radius \(e^{-32\log^2 B}\). Conditioning on all other blocks leaves exactly uniform volume on this ball. Almost-sure even simplicity from NO gives zero length of collisions on almost every relevant chord by Fubini. The two alternative length estimates apply to each fixed basis direction. Integrating chords costs a factor \(O(B^4 e^{32\log^2 B})\), the ratio of the projected ball volume to the full ball volume. Union over the \(O(B^8)\) fixed directions and \(O(B^2)\) indices still gives a bound \(B^{O(1)} e^{-8\log^2 B}\) at \(\delta=e^{-40\log^2 B}\). This is summable. Dependence of these events across dyadic scales is harmless. Adjacent gaps suffice for the sorted list, and division by \(\kappa_i\kappa_j\le C\) proves (LSQ1) with 41 for all sufficiently large dyadic scales.

## 3. Optional improvement of the spacing constant

The last observation of LSQ works uniformly on the entire support. With \(w_0=v^2+w^2\), testing
\[
       L_0 w_0=2\rho(\lambda_j v^2+\lambda_{j+1}w^2)
                            -2(|\nabla v|^2+|\nabla w|^2)
\]
against \(w_0\) gives the claimed weighted gradient bound by nonnegativity of \(L_0\). The sum of the gradient squares of \(v^2-w^2\) and \(2vw\) is exactly \(4w_0(|\nabla v|^2+|\nabla w|^2)\). Round spectral projection above degree \(C_* B\) therefore loses at most \(O(C_*^{-2})\|w_0\|_2^2\) in their combined squared norms. Fix \(C_*\) large enough to retain half.

In the same law one can condition on the smallest dyadic block \(b\ge\sqrt{C_* B}\). Its polynomial space contains the required fixed directions, and its inverse radius is
\[
                  e^{8\log^2 b}=\exp(2\log^2 B+O(\log B)).
\]
The other costs remain polynomial in \(B\). For any fixed \(\epsilon>0\) one may use \(\delta=\exp(-(2+\epsilon/2)\log^2 B)\) and absorb the conversion from reciprocal energies to obtain eventual separation \(\ge\exp(-(2+\epsilon)\log^2 B)\) almost surely. A countable intersection over \(\epsilon=1/n\) gives this for every fixed positive \(\epsilon\). This improvement is unnecessary for LD and makes no claim of an optimal constant.

## 4. The density argument conditional on (LD1)

The free antipodal quotient has linear eigenvalue count in the energy variable. In the original surface interval \([B^2,2B^2]\) its count is \(c B^2+o(B^2)\) for \(c>0\). Even simplicity makes these distinct lines. Fixed rescaling of the second metric changes gaps by a constant and preserves the normalized eigenfunctions. A choice \(k=\lfloor c_0B^2\rfloor\) with \(0<c_0<1\) sufficiently small is valid for all large dyadic \(B\).

For the square projection matrix the exact factorization is
\[
            \left(\langle h^2,\phi_i\rangle e^{-s_j\mu_i}\right)_{ij}
                =\operatorname{diag}(\langle h^2,\phi_i\rangle)
                           (e^{-s_j\mu_i})_{ij}.
\]
The diagonal inverse has log norm \(O((1+\log B)^4)\) under the assumed second line of (LD1). For the exponential matrix the normalized determinant comparison of [JI](five_joint_filters.md) costs \(O(TB^2)\) in the logarithm of each deleted-minor ratio. The restored Vandermonde and factorial factors cost at most
\[
     \log((k-1)!)+(k-1)(C_1T+C\log^2 B)=O(T B^2).
\]
There are \(k-1\) gaps of each kind in a cofactor ratio. With fixed \(a\), \(T\asymp B^{2/a}\) eventually dominates \(\log^2 B\). The matrix-norm and coefficient one-norm conversions cost \(O(\log B)\) in the logarithm. This proves (LD4), including injectivity on the full \(k\)-dimensional coefficient space.

The positive pair identity on \(f\otimes W\) uses the genuine two band letters in LD. Transporting an individual column costs a factor \(e^{s_j\lambda_f}\le e^{O(T)}\) in addition to the bounded observed product and the Markov contraction. Thus the entire input subspace has the stated \(2\)-to-\(\infty\) bound. Since every chosen time is at least the minimum listed step, the high tail beyond second-factor energy \(B^6\) has norm \(\le\exp(-c B^6+C T B^2)\), which tends to zero even at \(a=1\). This use of \(B^6\) avoids a borderline comparison against \(T B^2=O(B^4)\).

At \(D=\lceil C_5 T B^2\rceil\), choose \(C_5\) sufficiently large relative to the exponential stationary tail supplied by the full cutoff. The truncated multiplier then has operator error \(O(e^{-c'D})\) on the whole input space. On the dyadic upper scale \(Q\asymp B^{5r+8}\), the \(O(Q)\) disjoint tests of (NO8) number at least \(cQ\), whereas \(\binom{D+r}{r}=O_r(B^{4r})\). The gaps are \(\gtrsim Q\gg B^6\), and the logarithmic amplitude loss is \(O_r(\log^2 B)=o(D)\). The ordered total-energy test intervals therefore stay disjoint, each with a near-isometric scale for the truncated input map. The Gaussian angular-variation argument of [NG, Section 6](next_review_gevery.md) is independent of the input dimension. It uses all \(r\) independent translates, and requires no quantitative separation on those \(r\) rates. This verifies (LD5).

## 5. Rates, quantifiers and the input ceiling

For an admissible \(a\)-tuple, \(T=\lceil B^{2/a}\rceil\) gives \(T^a\ge B^2\) distinct sums with coefficients in \([1,T]\). All pairwise differences are covered by the linear-form hypothesis. For \(a=1\) the spacing is bounded below by the fixed time. At any fixed \(a\),
\[
           D\asymp B^{2+2/a},\qquad
           k\asymp B^2\asymp D^{a/(a+1)} .
\]
The dyadic \(B\)'s give bounded successive ratios of \(D\), and the factor two in the radius of (LD5) changes only constants. Monotonicity therefore gives the all-large-radius statements. Real algebraic times linearly independent over \(\mathbb Q\) have the needed polynomial separation after clearing one fixed denominator and bounding the remaining conjugates of the nonzero integer norm. The finite irrationality exponent assertion follows by applying the rational-approximation lower bound to the second coefficient as denominator.

For an arbitrary irrational ratio choose reduced approximants \(p/q\) of error at most \(q^{-2}\), and the largest dyadic \(B\le q/4\). Then \(q/8<B\le q/4\). A nonzero second-index difference \(v\) has \(|v|<q/4\), so \(|u+v\xi|\ge 1/q-|v|/q^2\ge3/(4q)\). A zero second difference gives an integer of modulus at least one. This yields the required separated sums at \(T=B\), hence the exponent \(r+2/3\) on an unbounded sequence. No bounded ratio of successive good denominators is needed. For \(r=2\), the two unconditional powers are \(5/2\) and \(8/3\) with the stated different quantifiers.

For the last section of LD, positive sums through \(D^{1/(r+1)}\) number \(O(D^{r/(r+1)})\), and the surface cut through \(D^{r/(r+1)}\) costs the same order. Later columns have the asserted exponential tail. Conversely a subspace approximating all \(k\) sampled columns to accuracy \(\epsilon\) gives operator error at most \(\sqrt k\,\epsilon\). Taking the logarithmic accuracy constant larger than the one in (LD4) makes this smaller than the least singular value, forcing dimension at least \(k\). Bounded scale ratios transfer this exponent between comparable scales. The optimality applies to the stated single-factor input family only. The integer minimum continues to use the separate NR upper construction.
