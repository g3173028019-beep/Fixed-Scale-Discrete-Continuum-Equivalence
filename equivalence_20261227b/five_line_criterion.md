# A finite interval criterion for exact line comparison

## 1. Statement

Fix a real finite band with unit and orthonormal nonconstant eigenprobes \(f_1,\ldots,f_m\), multipliers \(b_i\in(0,1)\), and stationary word data through five insertions at arbitrary strictly positive integer waits. No smooth completion is needed in this test. For smooth data use the given band and heat step. The probes are understood by linearity, so the finitely many arguments at each horizon can be restricted to the band basis. If the identification of two input bands is unknown, allow one common orthogonal alignment preserving the unit and the restricted action in each finite test. Compactness gives a single alignment along a subsequence.

Fix separation \(a>0\), jump cap \(J\), \(D=\lfloor J/a\rfloor\ge1\), a bound \(M\ge1\) on each probe and \(0<\kappa\le1\). We seek a finite or countable reversible probability model on a separated subset of a line, with all site masses positive and
\[
             \langle u,Pu\rangle\le
             (1-\kappa)\|u\|^2+\kappa\langle1,u\rangle^2.        \tag{C1}
\]
We can independently require positive semidefiniteness. We may also prescribe an upper bound \(0\le\theta<\min_i b_i\) on the spectrum off the unit and designated band. In particular a strict margin below a complete cutoff is allowed. The case of equality with the cutoff but no atom there is handled separately in Section 5. The case \(D=0\) permits no nontrivial band with (C1), since the transition is then the identity.

Choose an integer \(h\ge1\) so large that
\[
     w_*^{-1}(1-\kappa/2)^{2h}\le
                 \frac{1}{2^{10}(m+2)^2(M+1)^6},
              \qquad w_*=\frac1{4(1+4D/\sqrt\kappa)}.          \tag{C2}
\]
Any larger fixed \(h\) also works.

**Theorem LC.** The desired exact comparison exists if and only if the following finite test passes at every integer \(L\ge1\). Equivalently it suffices to pass at arbitrarily large \(L\).

Use a finite subset of the integers \([-DhL,DhL]\), positive stationary probability masses, a reversible stochastic matrix \(Q\) of bandwidth \(D\) in those integer coordinates, and real vectors \(g_i\) bounded by \(M\). Take \(g_0=1\). A passing system satisfies all three conditions below.

* The matrix satisfies (C1) with \(Q\) in place of \(P\), and is positive semidefinite if required. If the complementary bound was prescribed, impose \(\langle u,Qu\rangle\le\theta\|u\|^2\) on the perpendicular to \(\langle1,g_1,\ldots,g_m\rangle\).
* All Gram entries including the unit agree with the prescribed orthonormal Gram entries to within \(2^{-L}\). For each probe require \(\|Qg_i-b_i g_i\|^2\le2^{-L}\).
* All stationary words through five insertions with **total elapsed wait at most** \(L\) agree to within \(2^{-L}\).

Norms and inner products use the finite stationary probability. Each test is finite real polynomial feasibility, allowing a finite choice of occupied indices and universal quadratic-form tests or their quantifier elimination. There are at most \(2DhL+1\) sites. For unrestricted finite jump, amplitude and reciprocal gap bounds it suffices to try integer \(D,M\) and rational \(\kappa>0\). Thus for the basic problem there are only finitely many **common scalar parameters** before the quantifier over finite tests, with no unknown sequence of site positions, mass floors or rates of approximation. The criterion remains an infinite one without a guaranteed stopping rule for existence.

The useful restriction is the combination of a linear number of sites, the exact bandwidth, the same gap and exponentially small tolerances. The escape theorem [F5e](review_escape.md) illustrates why allowing the probe bound to change with the horizon would change the problem. The statement refines the general [JT test](../dimensions_20261227/joint_feasibility.md) in this line setting, by using the geometry and the gap to remove the general countable layout and mass parameters.

## 2. Geometry and the stationary tail

Order the sites of a separated subset of the line from left to right and use consecutive integer indices. Such an indexing on a finite interval, half-line or the whole integer line exists by separation. The original jump cap gives index differences at most \(D\). Conversely the integer indices scaled by \(a\) meet the stated geometric conditions.

There is an index of mass at least \(w_*\). To see this subtract a median of the index from the coordinate and clip at \(\pm T\). The Dirichlet form is at most \(D^2/2\), so the variance is at most \(D^2/(2\kappa)\). Since zero is a median, the squared mean is at most twice the variance by considering the mass on the opposite side of zero. Removing the clipping gives second moment at most \(3D^2/(2\kappa)\). Thus at least half the mass lies within \(2D/\sqrt\kappa\) of the median, where there are at most \(1+4D/\sqrt\kappa\) indices.

Translate one index of mass at least \(w_*\) to 0. The lazy step \(P_0=(I+P)/2\) has norm on the mean-zero subspace at most \(1-\kappa/2\). Write \(B\) for the sites in the interval \([-DhL,DhL]\), \(E\) for its complement, and \(e=\pi(E)\). The support of \(P_0^{hL}\mathbf1_0\) is inside \(B\), so
\[
       e\le \|P_0^{hL}(\mathbf1_0/\pi_0)-1\|_2^2
                               \le w_*^{-1}(1-\kappa/2)^{2hL}.
                                                                  \tag{C3}
\]
In particular \(e\le [2^{10}(m+2)^2(M+1)^6]^{-L}\) by (C2).

## 3. Censoring without loss of the spectral bound

Take the trace of the chain on \(B\), meaning the process observed at successive visits to \(B\), counting a one-step stay as another visit. Its transition on \(B\) is
\[
        Q=P_{BB}+P_{BE}(I-P_{EE})^{-1}P_{EB}.                 \tag{C4}
\]
If \(E\) is empty omit the second term. The upper Rayleigh bound on \(P_{EE}\) is at most \(1-\kappa\pi(B)\), by (C1) and Cauchy–Schwarz. Entrywise nonnegativity gives the same absolute norm bound by testing the quadratic form on absolute values. The inverse therefore exists by a convergent nonnegative Neumann series. Formula (C4) is self-adjoint in the restricted masses, nonnegative and fixes 1. Its probability masses are \(\pi_B=\pi|_B/\pi(B)\). Positive semidefiniteness is preserved when required, because \(P_{BB}\ge0\) in quadratic form then and the added term is positive semidefinite.

An excursion through \(E\) cannot switch from one exterior ray to the other. Its endpoints inside \(B\) must both lie within the same strip of \(D\) consecutive integer indices adjacent to that end. Thus \(Q\) retains bandwidth \(D\), without adding any transition joining the two ends. The Schur complement identity gives
\[
        \pi(B)\langle v,(I-Q)v\rangle_{\pi_B}
          =\inf_{\tilde v|_B=v}\langle\tilde v,(I-P)\tilde v\rangle_\pi .
\]
Every extension has variance at least \(\pi(B)\operatorname{Var}_{\pi_B}(v)\), so (C1) persists. For \(v\) orthogonal to the restricted band including 1, every extension has squared distance to the full band at least \(\pi(B)\|v\|_{\pi_B}^2\). On that full band \(I-P\) is nonnegative, and on its perpendicular it is at least \(1-\theta\) when the complement bound is imposed. This yields the asserted complementary inequality on the finite interval.

Restrict the exact probes without rescaling. Gram entries change by at most \(2M^2 e\). At an interior starting site \(x\) the difference between the one-step expected probe and the first-return expected probe is at most \(2M P(x,E)\). Its squared mean under \(\pi_B\) is at most \(4M^2e/(1-e)\). To compare any word, start the original chain with \(\pi_B\) and use the same trajectory up to its first exit. Conditioning the original stationary start costs at most \(2M^5e\), and disagreement can occur only on an exit by time \(L\), of probability at most \(Le/(1-e)\). Hence the word error is at most \(2M^5 e(1+L/(1-e))\). All three bounds are below \(2^{-L}\) by (C3). This proves necessity.

## 4. Sufficiency by compactness

Take passing finite tests with \(L\to\infty\). Translate an index of mass at least \(w_*\) to 0 as in Section 2. By the same lazy-step estimate the measures are uniformly tight on \(\mathbb Z\). Extend them and the probes by zero off occupied indices, and use holding rows there. Extract a diagonal subsequence of all masses, probe values, and matrix entries in the fixed bandwidth. The limiting mass sums to 1 by tightness. A positive-mass row sends no mass to a zero-mass site by detailed balance. Discard those zero-mass sites. The surviving transition is stochastic by finite bandwidth and reversible in the limiting masses.

For fixed waits the words converge by finite propagation, tightness of the initial index and uniform probe bounds. The Gram and residual tests give the specified orthonormal eigenprobes, and the alignment, if used, converges along a further subsequence by compactness. On finitely supported functions (C1) and positive semidefiniteness, when imposed, pass to the limit and hence extend by continuity. To pass the complementary bound, project a finitely supported test function off the finite trial band using its Gram inverse. That Gram matrix tends to the identity. The resulting quadratic forms and squared norms converge by the same bounded-vector argument. Density gives the required inequality on the limiting perpendicular. This proves LC. \(\square\)

## 5. A closed cutoff without any strict hidden margin

Suppose the entire spectral subspace at \([\beta,1]\), \(\beta>0\), is required to be exactly the specified band. A complementary upper bound of \(\beta\) by itself allows a further eigenvector at \(\beta\), so an extra endpoint test is necessary unless a strict margin is available.

Use LC with the same formula for the complementary bound now at \(\theta=\beta\le\min_i b_i\), and require the trial mass at 0 at least \(w_*\), as already available in the necessary construction. Seek a common sequence of increasing positive integers \(N_j\ge j\). At level \(L\) impose (C5) for each \(N_j\le L\) and all integers \(|x|\le j\), with the indicator at an unoccupied site interpreted as zero.
\[
  v_x=\mathbf1_x-\sum_{i=0}^m\langle g_i,\mathbf1_x\rangle g_i,
        \qquad
       \left\langle v_x,\left(\frac{I+Q}{1+\beta}\right)^{N_j}
                                       v_x\right\rangle\le 1/j . \tag{C5}
\]
These are still finite polynomial tests. The formula for \(v_x\) is used even before the finite Gram matrix is exactly orthonormal.

For an exact model center the heavy index as before. On the actual perpendicular, the operator in (C5) is a positive semidefinite contraction with no eigenvalue 1. By the spectral theorem the actual (C5) values tend to zero with the power. For each \(j\) choose a common \(N_j\) giving at most \(1/(2j)\) on the finitely many indicated sites. Censoring introduces less than \(1/(2j)\) error whenever \(L\ge N_j\). In detail write \(S=2+mM^2\), so the full and restricted expressions for \(v_x\) are bounded by \(S\). Restricting the full one differs from recomputing it by at most \(2Se\) in supremum norm, since its indicator coefficients are rescaled by \(1/(1-e)\). The lazy-step coupling as in Section 3 and the factor \((2/(1+\beta))^{N_j}\) give total error at most
\[
                        2^L\, 10 S^2 (L+1)e
                                  \le 1/(2L)
\]
by (C3). The selected sites \(|x|\le j\le L\) are inside the finite interval. Thus every exact comparison supplies the required sequence.

Conversely the center is now fixed in the finite tests and the same compactness argument applies without translating. Each individual test (C5) passes to the limit. In the limit \(v_x\) is the true projected indicator. Its squared norm in the unwanted \(\beta\) eigenspace is bounded by every corresponding (C5) value, thus is zero. Projected indicators are total in the perpendicular. This excludes a hidden atom at the cutoff and proves the extension of LC. The extra time sequence is explicitly retained in this version, since the approach of the complementary spectrum to \(\beta\) is unrestricted.

The finite intervals here serve as certificates. They need not themselves have the exact probes, and no physical or geometric limit of spacings is taken.

The [finite diagnostic](five_line_checks.py) constructs three reversible finite examples of bandwidths 1, 2 and 3. It verifies retention of the bandwidth, stochasticity and positivity in quadratic form under (C4), and compares the upper Rayleigh bounds for three different restricted spectral subspaces in each example. These computations check the finite censoring formulas. The compactness and endpoint arguments are analytic.
