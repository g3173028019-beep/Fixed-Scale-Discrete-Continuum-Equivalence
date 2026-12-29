# Stable directions from disjoint heat-time ranges

## 1. Separated exponential interpolation

**Lemma JI.** Let \(R\ge2\) be an integer. Suppose \(R\) distinct times in \([T,2T]\) have spacings at least \(cT/R\) and \(R\) distinct energies in \([aE,bE]\) have spacings at least \(cE/R\), where \(0<a<b<\infty,\ c>0,\ TE=R\). Then the matrix
\[
                             A_{ij}=e^{-t_i\lambda_j}
\]
has \(\|A^{-1}\|\le e^{C R}\), with \(C\) depending only on \(a,b,c\).

**Proof.** For lists of distinct real numbers \(x_i,y_i\) of length \(n\) write
\[
      D_n(x,y)=
      \frac{\det(e^{x_i y_j})\ \prod_{j=0}^{n-1}j!}
           {\Delta(x)\Delta(y)},\qquad
     \Delta(x)=\prod_{i<j}(x_j-x_i).
\]
It is symmetric within each list and under interchange of lists. Assume \(y\) increasing. Factoring \(e^{x_n y_j}\) out of column \(j\), taking consecutive column differences from right to left, and expanding along the last row gives the recursion
\[
 D_n(x,y)=\int_{\prod_{j=1}^{n-1}[y_j,y_{j+1}]}
       e^{x_n(\sum y_j-\sum z_j)}
       D_{n-1}(x_{<n},z)\,\frac{(n-1)!\Delta(z)}{\Delta(y)}\,dz .  \tag{I1}
\]
Indeed the differences in row \(i<n\) are integrals with integrand \((x_i-x_n)e^{(x_i-x_n)z}\). The signs from expansion cancel those from \(\prod_{i<n}(x_i-x_n)\). The last density integrates to one. This follows by integrating the determinant of \(1,z,\ldots,z^{n-2}\) in its separate columns, giving the determinant of differences of powers of the \(y_j\)'s divided by \((n-1)!\), which equals \(\Delta(y)/(n-1)!\). In particular \(D_n\) is positive. As \(\sum y_j-\sum z_j\) lies between \(y_1\) and \(y_n\), iteration proves that changing \(x\) to \(x'\) changes \(\log D_n\) by at most \(\max|y_j|\sum_i |x_i-x'_i|\). By symmetry the same statement holds for changes in \(y\), with the other list as bound.

In (I1) reorder \(x\) so the last entry is any desired omitted index. The interlacing list \(z\) is within \(\ell^1\) distance at most \(y_n-y_1\) of the list omitting any one \(y_j\), since the \(i\)-th entry of that latter list is either \(y_i\) or \(y_{i+1}\). Set \(x_i=-t_i,\ y_j=\lambda_j\). The preceding comparison and (I1) show that the ratio of any deleted-row, deleted-column \(D_{R-1}\) to \(D_R\) is at most \(e^{C R}\). Restoring the Vandermonde factors, the ratio of the ordinary minor to the determinant is bounded by
\[
  e^{C R}\frac{(R-1)!}
     {(c^2 T E/R^2)^{R-1}
              (i-1)!(R-i)!(j-1)!(R-j)!}
               \le e^{C'R},
\]
where the indices are ordered within each list. For the last step use \(TE=R\), \(\binom{R-1}{k}\le2^{R-1}\) and \((R-1)!\ge((R-1)/e)^{R-1}\). The inverse norm follows from the cofactors. \(\square\)

## 2. A supply of scales with many energies

Let three spectra \(\mu^{(i)}_n=n^2+O(1)\) be as in [JW](five_joint_windows.md), and \(c_n^{(i)}\) the corresponding square coefficients. For \({\bf a}\in[1,2]^3\), write
\[
                   \lambda_{\bf n}=\sum_{i=1}^3 a_i\mu^{(i)}_{n_i}.
\]
All these sums are distinct off a countable union of proper affine hyperplanes.

Fix an integer \(r\ge4\) and constants
\[
                        2/3<\beta_-<\beta_+<1-1/r .             \tag{I2}
\]
For each sufficiently large \(R\) consider scales \(E=L^j\) in \([R^{\beta_-},R^{\beta_+}]\), with \(L\) a large fixed number to be chosen in Section 4. There are \(\asymp \log R\) such scales. At a scale \(E\) use only multi-indices with \(\sqrt E\le n_i\le 2\sqrt E\) for all \(i\). Their number \(M\asymp E^{3/2}\) satisfies \(M/R\to\infty\) uniformly. All these energies lie in \([aE,bE]\) for fixed \(a,b>0\), say \(a=1,b=30\).

For a uniform random \({\bf a}\) in the parameter cube, the probability that a given distinct pair has difference below \(\delta E/R\) in absolute value is at most
\[
                   C\delta\sqrt E/(R\|{\bf n}-{\bf n}'\|_\infty).
\]
Indeed vary the coordinate with largest difference, using the gap \(\ge c\sqrt E\,|n_i-n_i'|\) in that spectrum. The expected number of unordered close pairs is at most \(C'\delta M^2/R\), since the number of differences at sup distance \(k\) is \(O(k^2)\) per index. Fix \(\delta>0\) sufficiently small for this expectation to be at most \(M^2/(32R)\). With probability at least \(3/4\), there are at most \(M^2/(8R)\) close pairs. In a graph with \(M\) vertices and \(e\) edges there is an independent set of size at least \(M^2/(M+2e)\), by retaining vertices earliest among their closed neighbors in a random ordering and applying Cauchy–Schwarz. Thus for large \(R\) each such good scale supplies \(R\) energies with spacings at least \(\delta E/R\).

For each \(R\), with probability at least \(1/2\) at least half the scales are good, by Markov's inequality applied to the bad fraction. Since each event has measure at least \(1/2\), its limsup along **any fixed unbounded sequence** of \(R\)'s has measure at least \(1/2\). In particular we can fix a single \({\bf a}\) with simple sums and infinitely many \(R\)'s from JW enjoying this conclusion. Neither independence of scales nor uniform goodness at every large \(R\) is needed.

## 3. A fixed finite set of times

Take the \(r\) positive times
\[
                      1,\ \theta,\ldots,\theta^{r-1},
                         \qquad \theta=2^{1/r} .
\]
Their rational rank is \(r\) by Eisenstein's criterion. For each scale let \(T=R/E\). There are \(\gtrsim T^r\) distinct nonnegative integral combinations of these times in \([T,2T]\), by taking all coefficients in \([T/(r\theta^i),3T/(2r\theta^i)]\) for \(i=0,\ldots,r-1\). Any two such sums differ by at least \(c_r T^{1-r}\). Indeed their difference is a nonzero algebraic integer and each of its other \(r-1\) conjugates has modulus at most \(C_r T\). Its norm is a nonzero integer. Since \(T^r/R\to\infty\) uniformly by (I2), a greedy selection gives \(R\) sums with spacing at least \(c'T/R\). At each choice delete the sums within this distance, numbering at most \(1+C' c' T^r/R\) for a fixed constant \(C'\). A small fixed \(c'>0\) suffices. Every selected sum is a nonempty positive mixed gap. These times are fixed once and for all, and their sums only serve to test the given mixed record.

## 4. Filters with many simultaneous directions

For each good scale choose the \(R\) energies and times of Sections 2–3. Form linear combinations
\[
                 p_E(\lambda)=\sum_{\nu=1}^R d_\nu e^{-t_\nu\lambda}
\]
with the first \(m=\lfloor R/2\rfloor\) moments zero, meaning \(\sum_\nu d_\nu t_\nu^q=0\) for \(0\le q<m\). This leaves at least \(R/2\) dimensions. For coefficients of Euclidean norm one, Lemma JI gives a lower bound \(e^{-C R}\) on the norm of the values at the \(R\) chosen energies of that scale. Here \(C\) is independent of \(R,E,L\).

For energies of a smaller scale, \(\lambda\le bE/L\), the Taylor remainder of the exponential on the positive axis gives
\[
       |p_E(\lambda)|\le \sqrt R(2 b R/L)^m/m!
                                      \le \sqrt R(C_0/L)^m .
\]
For a larger scale, \(\lambda\ge a L E\), the direct bound is \(\sqrt R e^{-a L R}\). Fix \(L\) sufficiently large for both quantities to be less than \(e^{-(C+3)R}\) for large \(R\). We may also require \(L>4b/a\). Choosing this \(L\) before selecting \({\bf a}\) is legitimate since the estimates in Section 2 use the same separation constant for all scales and all fixed \(L\).

Take an orthonormal basis in each coefficient subspace and their direct sum. The map from all these coefficient vectors to the values on all chosen energy nodes has least singular value at least \(e^{-C R}/2\). The diagonal blocks satisfy the preceding lower estimate, while the off-diagonal blocks have operator norm at most a polynomial in \(R\) times \(e^{-(C+3)R}\), by the number of entries. Thus the number of stably independent vectors is at least \(c R\log R\).

On the three-variable weighted sector use the notation of JW and the diagonal heat \(K_t\) at the energies \(\lambda_{\bf n}\). The scalar observable is \(F=f_1 f_2 f_3\). Each chosen node lies in the input subspace \(\mathcal V_R\) of JW, and the coefficient of \(F^2\) on that node is the product of the three square coefficients, at least \(e^{-3\sqrt R}\) in absolute value by JW. Consequently the map
\[
       d\longmapsto \Pi_{\mathcal V_R}\sum_{E,\nu}d_{E,\nu}K_{t_{E,\nu}}F^2
                                                                  \tag{I3}
\]
on the direct sum of the filter subspaces has least singular value at least \(e^{-C_1 R}\), for a fixed \(C_1\) and all sufficiently large good \(R\). Choose an orthonormal basis of its **range**, and pull these vectors back to the coefficient subspace using the inverse on that range. This gives \(\ell\ge c R\log R\) vectors
\[
          v_j=\sum_{E,\nu} d_{j,E,\nu} K_{t_{E,\nu}}F^2,\qquad
          \|d_j\|_1\le e^{C_2 R},\qquad
          \Pi_{\mathcal V_R}v_j\ \text{orthonormal}.             \tag{I4}
\]
Their number is \(O(R\log R)\) by construction. The part with any \(n_i>R\) in each \(v_j\) has norm \(O(e^{-c_3 R^2})\), since all times are at least 1, all such energies exceed \(c R^2\), and \(F^2\) has finite norm. The only other discarded components have \(n_1=0\). After multiplying by \(F\), these are killed in the output tests of JW. This is why the input normalization in (I3) suffices. No positivity is required of the filter coefficients, since they test exact linear combinations of observations.
