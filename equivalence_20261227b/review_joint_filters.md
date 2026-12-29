# Audit of the separated-time interpolation and joint five-insertion lower bound

28 December 2026. I checked the interlacing recursion and filters (I1)–(I4) in [JI](five_joint_filters.md) and their use in [Theorem J](five_joint.md). I used the simultaneous coefficient and window statement of [JW](five_joint_windows.md) as input. The audit includes the passage from (J11) to (J17), the growing number of columns in the minor argument and the single-example assertion for all integer ranks \(r\ge4\).

**Verdict.** I found no blocking error. The proof supports the positive limsup in (J12) at each fixed center, hence the Euclidean lower bound \(n\ge r+2\) for these particular lists. It does not assert a uniform positive lower bound on the ratio at all sufficiently large radii. The example in smooth dimension four works because the three-index sector supplies enough separated energies below the time-combination threshold.

## 1. Interlacing and normalization

Let \(n\) be the matrix size and write \(Y=\sum_{j=1}^n y_j\), with \(y_1<\cdots<y_n\). Factoring \(e^{x_n y_j}\) from column \(j\), then replacing column \(j+1\) by its difference with column \(j\) in descending order, leaves last row \((1,0,\ldots,0)\). The cofactor sign is \((-1)^{n+1}\). Each remaining row of differences supplies a factor \(x_i-x_n\) and each column an integral over \([y_j,y_{j+1}]\). Thus
\[
 \begin{split}
 \det(e^{x_i y_j})
 &=e^{x_nY}(-1)^{n+1}\prod_{i<n}(x_i-x_n)\\
 &\quad\cdot\int_{\prod_{j<n}[y_j,y_{j+1}]}
         e^{-x_n\sum z_j}\det(e^{x_i z_j})_{i,j<n}\,dz.
 \end{split}
\]
The cofactor sign times the product is \(\prod_{i<n}(x_n-x_i)\). After dividing by the two Vandermondes and multiplying by the factorial product, the leftover integer normalization is exactly \((n-1)!\), as in (I1).

The integral of \(\Delta(z)\) over the interlacing box is \(\Delta(y)/(n-1)!\). Integrate its determinant by columns. The entries become \((y_{j+1}^i-y_j^i)/i\) for \(1\le i,j<n\). Removing the factors \(1/i\) leaves the determinant obtained from \(\Delta(y)\) by the same descending column differences and expansion in its first row. In particular the interlacing measure is a probability measure. Any repeated \(z\)'s are on boundary faces of measure zero. The base case is \(D_1=e^{x_1 y_1}\), and positivity follows by induction, regardless of the order of the \(x_i\)'s.

For two distinct-node lists \(x,x'\), the integrands of (I1) have ratio between \(\exp(\pm\max_j|y_j|\sum_i|x_i-x'_i|)\), by induction and \(y_1\le Y-\sum z_j\le y_n\). This proves the logarithmic comparison directly without requiring a path of lists with separated entries. Symmetry gives the other comparison. To compare the deleted determinant with \(D_R\), first put the deleted \(x_i\) last. Each interlacing \(z_\ell\) differs from the corresponding coordinate after deleting \(y_j\) by at most \(y_{\ell+1}-y_\ell\). Thus the full change costs at most \(\max_i|x_i|(y_R-y_1)\) in the logarithm for the smaller determinant. The extra exponential in (I1) costs at most \(\max_i|x_i|\max_j|y_j|\). With \(x_i=-t_i\), \(y_j=\lambda_j\), both costs are \(O(TE)=O(R)\). Integrating the lower comparison against the probability measure gives the desired upper bound on the ratio of the normalized minor to the full determinant.

Restoring ordinary determinants in absolute value supplies just one factorial \((R-1)!\) in the numerator. If \(i,j\) denote ordered positions, the two products of distances from deleted nodes have joint lower bound
\[
      (c^2 TE/R^2)^{R-1}
           (i-1)!(R-i)!(j-1)!(R-j)! .
\]
Since \(TE=R\), the ratio of factorial and spacing factors is at most
\[
           \frac{(4R/c^2)^{R-1}}{(R-1)!}\le e^{C R}.
\]
The remaining factor at most \(R\) for passage from an entrywise cofactor estimate to the Euclidean operator norm is absorbed in the exponential. The same lower singular-value bound applies to \(A^\mathsf T\), which is the actual evaluation map from time coefficients to energy nodes. The proof uses no lower bound on singular values beyond this estimate and no regular grid assumption.

## 2. The node selections and dependence of constants

The count of indices with all three \(n_i\in[\sqrt E,2\sqrt E]\) is comparable to \(E^{3/2}\). On the sequence in JW, the estimates \(\mu_n^{(i)}=n^2+O(1)\) for the three fixed weights imply, for \(n\ne n'\) in this range and large \(E\),
\[
        |\mu_n^{(i)}-\mu_{n'}^{(i)}|
                       \ge c\sqrt E\,|n-n'| .
\]
For each pair of distinct triples, conditioning on the two other scaling parameters leaves a linear inequality in the remaining parameter with the indicated slope. A slab of absolute half-width \(\delta E/R\) therefore has probability \(O(\delta\sqrt E/(Rj))\) at index sup distance \(j\). Summing \(O(j^2)\) candidates per index over \(j\le C\sqrt E\) gives \(O(\delta M^2/R)\) in expectation, uniformly over the scale progression. With the proposed constants Markov's inequality bounds the bad-scale probability by \(1/4\). At a good scale an independent set has size at least
\[
                  \frac{M^2}{M+M^2/(4R)}>R
\]
for large \(R\), since \(M/R\to\infty\) uniformly. Every unwanted exact equality of two energies defines a proper affine hyperplane, by strict individual spectral simplicity. Removing their countable union does not change any probability estimate.

For each \(R\), the expected bad fraction is at most \(1/4\), so at least half the scales are good with probability at least \(1/2\). The union of the events beyond any threshold has measure at least \(1/2\), hence the decreasing intersection of these tail unions has measure at least \(1/2\) as well. This is valid along the JW subsequence, chosen before the random parameters. Repeated \(R\)'s from the ceiling operation can be removed by passing to an increasing subsequence. No independence over scales is needed.

At the opposite end of (I2), \(T=R/E\) gives
\[
       \inf_E M/R\gtrsim R^{3\beta_-/2-1},\qquad
       \inf_E T^r/R\ge R^{r(1-\beta_+)-1}.
\]
Both exponents are positive precisely under the strict choices used in the proof. For \(r=4\), in particular, the interval \((2/3,3/4)\) is nonempty. A coefficient box for the times has \(c_r T^r\) or more integer points at large \(T\). Its endpoints give sums between \(T\) and \(3T/2\). For \(\theta=2^{1/r}\) the irreducible monic polynomial \(X^r-2\) gives linear independence of the first \(r\) powers over the rationals. The norm of any nonzero difference of sums is a nonzero integer. The other conjugates are \(O_r(T)\), proving the claimed minimum separation \(c_r T^{1-r}\). A greedy deletion interval of radius \(c'T/R\) removes at most \(1+C_r c' T^r/R\) values. A sufficiently small constant \(c'\), followed by large \(R\), leaves enough choices for \(R\) selected sums. This argument is specific to the stated time lists or lists meeting the stated quantitative spacing property.

All constants for JI may be fixed for a given \(r\) before choosing the geometric scale ratio \(L\). The common separation constant is the smaller of the energy and time constants. Neither depends on \(L\). The energy parameter selection can then be made once. For the simultaneous example take fixed \(\beta_\pm\) in \((2/3,3/4)\), a single progression \(L_0^j\), and a single successful vector of scaling parameters. At rank \(r\) split the good exponents into residue classes modulo a fixed \(s=s(r)\) with \(L_0^s\ge L(r)\). The largest class gives the needed separation at a cost of only the factor \(s\) in the number of scales. The class may vary with \(R\), and the metric does not change.

## 3. Moment cancellation and the weighted projection in (I3)–(I4)

For \(m=\lfloor R/2\rfloor\) the scalar moment constraints through degree \(m-1\) are independent by the Vandermonde determinant on distinct times. Their kernel has dimension \(R-m\). Restricting the full evaluation matrix to an orthonormal basis of this kernel preserves its lower singular-value estimate, even though the block is now rectangular.

For a unit coefficient vector the \(\ell^1\) norm is at most \(\sqrt R\). At a lower-scale node \(0\le\lambda\le bE/L\) the degree-\((m-1)\) Taylor polynomial cancels after summation. The absolute derivative of \(e^{-x}\) at nonnegative \(x\) is at most one at every positive integer order. Hence the error at that node is bounded by
\[
              \sqrt R\,\frac{(2bR/L)^m}{m!}
                     \le\sqrt R\,(6eb/L)^m
\]
for \(m\ge R/3\). At a higher-scale node \(\lambda\ge aLE\), use \(t_\nu\ge T=R/E\) to get \(\sqrt R\,e^{-aLR}\). Taking \(L\) large makes both estimates smaller than \(e^{-(C+3)R}\). The time and energy intervals at different scales are then disjoint. There are \(O(R\log R)\) total rows and columns in the rectangular block map, so the off-diagonal operator norm is at most \(O(R\log R)e^{-(C+3)R}\) by the Hilbert–Schmidt inequality. The diagonal direct sum therefore retains least singular value at least \(e^{-CR}/2\) after adding the off-diagonal blocks. The number of input directions is comparable to \(R\log R\).

Every selected triple satisfies \(1\le n_i\le 2R^{\beta_+/2}\le R\) for large \(R\), and the triples are distinct across separated scales. The corresponding eigenvectors belong to \(\mathcal V_R\) of JW. On those coordinates the heat-filter map is the rectangular evaluation matrix multiplied on the left by a diagonal matrix with absolute entries at least \(e^{-3\sqrt R}\). Thus projection onto those coordinates alone gives a least singular value at least \(e^{-CR-3\sqrt R}/2\). Adding the remaining output coordinates of \(\mathcal V_R\) can only increase this bound, giving (I3). Taking an orthonormal basis of the full range in that space and pulling it back costs at most \(e^{C_1R}\) in Euclidean norm. The \(\ell^1\) cost adds only \(O(\sqrt{R\log R})\), proving (I4) with a fixed larger constant. The orthonormality here is after projection, exactly as required.

If any \(n_i>R\), the corresponding energy is at least \(cR^2\) for large \(R\), uniformly under the positive scalings. Every selected time is at least one. Thus the norm of the discarded part on these indices is bounded by \(\|F^2\|_2 e^{-cR^2+C_2R}\). In the remaining discarded subspace \(n_1=0\), the first coordinate after multiplication by \(F\) is exactly \(\phi^{(1)}_1\), hence is orthogonal to every high first-coordinate window. No smallness of this second discarded part before multiplication is needed. These facts explain why the projected normalization suffices despite the potentially large norm of an unprojected filter.

## 4. The five-insertion obstruction

The normalized metric density in (J14) separates into the three weights and the uniform last circle. On the indicated sector the positive Laplacian has precisely the stated three scaled one-dimensional terms. The even, last-coordinate-independent sector is reducing and contains \(F\) and \(F^2\). Simple sums and the nonzero coefficients in JW give cyclicity there under positive powers of the one-time heat operator. A collision with an energy outside the sector has no effect on this cyclic space. The pairing argument of [FM Section 2](five_mixed_lower.md) gives (J15) on this whole sector, since the multiplication output \(F K_\alpha F^2\) still belongs to it. Any selected nonempty sum can use one chosen microscopic composition. Agreement on propagated pair columns is all that is needed, and hidden steps need not commute.

The bound on \(b_j\) is \(e^{C_2R}\|g\|_\infty^3\) even when the mixed gap is long. Its length does not count toward the truncation radius of a new spatial test. The truncation uses the stationary gap of a single listed step. With the lazy norm \(\delta<1\), it suffices to choose \(A\) with \(A|\log\delta|>C_2\) when \(0<\delta<1\). If \(\delta=0\) the positive-power tail vanishes already. Under the optional \(L^{6+\epsilon}\) assumption use \(p=2+\epsilon/3\) and \(\|g P_\alpha g^2\|_p\le\|g\|_{6+\epsilon}^3\). Hölder replaces \(\delta^D\) by \(\delta^{(1-2/p)D}\), still allowing a fixed larger \(A\). This proves the uniform-in-column estimate (J16).

On the input subspace the projected filter columns give an isometry. Composition with the window map in (J11) cannot lower its least singular value or raise its norm. By the two discarded-part checks of Section 3, the remaining perturbation has operator norm \(O(\sqrt{\ell}\,e^{-cR^2})\), negligible compared with \(e^{-2(\log N)^2}\). This gives both inequalities in (J17), including the stated factor two for the relative bound. Each first-coordinate index differs from its center by at most \(O(N^{1/4})\), and all centers are \(O(N)\). Thus the energy radius is \(O(N^{5/4}+R^4)\) while the adjacent center spacing is \(\gtrsim N^{3/2}\). The window tests need only lie in disjoint real intervals. The estimates do not require consecutive energy indices.

Suppose the ratio in (J12) tends to zero at one center. Every translate of degree at most \(D\) of a row in that ball lies in \(E_{2D}\). The count of distinct monomials is \(\binom{D+r}{r}\) by rational independence. Hence the number \(b\) of jointly free rows is \(o(D\log D)=o(R\log R)\), as \(D=\lceil AR\rceil\) for a fixed \(A\). Each dependent row supplies one relation with nonzero denominator. The common product and cleared entries have degree at most \(D|B_D|\), allowing the convention \(d_x=1\) for selected rows. A maximal nonzero minor with one further row gives a nonzero cofactor vector in the left kernel, since the number of columns of the filter list exceeds \(b\). If the coefficient matrix is zero, a constant coordinate vector suffices. This includes \(b=0\). The resulting degree bound \(O(R^{r+3}(\log R)^2)\) is valid.

For a degree bound \(D_c\) on this vector the number of terms after substitution is at most \(\binom{D_c+r}{r}\) per coordinate. The normalized-coordinate derivative numerators use degree at most \(3D_c\), and identically vanishing numerators give constant coordinates on each regular interval. Counting real zeros by Rolle's theorem and then monotonicity intervals gives total variation bounded by a polynomial in \(R\), including the factor \(\ell\) for all coordinates. The simultaneous zero set is bounded by the zeros of any one nonzero coordinate. The denominator contributes a further polynomial exceptional set. There is no dependence on coefficient magnitudes or a quantitative lower bound on minor values.

Finally \(R=\lceil(\log N)^3\rceil\) and \(\varepsilon_N=e^{-4\sqrt{\log N}}\) give
\[
       \operatorname{poly}(R)(1+\varepsilon_N^{-1})=o(N^{1/16}).
\]
Thus at least one good window avoids all exceptions and has the required small oscillation. Subtracting the annihilating unit vectors energy by energy gives the Hilbert–Schmidt estimate in Section 4 of J. The replacement of truncated columns by the true columns costs \(O(\sqrt{\ell}e^{-cR})\) using (J16). Relative to the lower bound in (J17) this tends to zero. The norm term divided by the least singular value is at most \(2\sqrt{\ell}\,e^{-2\sqrt{\log N}}\), which tends to zero as well. This proves the contradiction. Euclidean packing rules out \(n\le r+1\), giving (J13). The cited general upper bound \(2r+2\) in the four-dimensional case agrees with [FMU](five_mixed_upper.md).

This audit checks the analytic implications of the JW estimates and the stated simultaneous scale selection. It does not independently rederive the perturbation argument producing the three weights in JW.
