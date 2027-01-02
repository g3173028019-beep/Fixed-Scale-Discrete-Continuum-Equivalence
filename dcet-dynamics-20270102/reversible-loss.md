# A strict number-of-states penalty for reversible prediction

For every \(k\ge2\) a visible \(k\)-dimensional torus gives a strictly larger leading state cost for reversible prediction than for directed prediction. This persists when the approximants may use arbitrary jumps, arbitrary stationary masses and any emission vectors. Even time-reversal symmetry of every target word does not remove this cost.

We use the experiment of [PC](predict.md), with strictly positive trigonometric likelihoods, complex linear span containing all the support characters, and a lattice basis among those characters. Time \(\tau>0\) is fixed. Set \(K=\{x:A(x)\le1\}\), and \(m(u)=|K|(u/(2\tau))^{k/3}\) as in [SS](stationary.md). The last section removes the lattice-basis restriction. A finite model is stationary with conditionally independent site emissions. For a law \(Q'\) on the same alphabet let \(Q'_L\) be its \(L\)-letter marginal. Write
\[
 e_L(Q')=\|P_L-Q'_L\|_{\rm TV}.
\]
We allow \(Q'\) to depend on the precision and horizon.

**Theorem RP.** Suppose \(L=L(u)\) satisfies \(L/u^{1/3}\to\infty,\ \log L=o(u)\). For the condition \(e_L(Q')\le e^{-u}\) the minimal numbers of states satisfy
\[
 \frac{m_{\rm dir}(u)}{m(u)}\to1,\qquad
 1<\liminf_{u\to\infty}\frac{m_{\rm rev}(u)}{m(u)}
             \le\limsup_{u\to\infty}\frac{m_{\rm rev}(u)}{m(u)}
             \le\frac{\Delta_{\rm pack}(K)}{|K|}                  \tag{RP1}
\]
when \(k\ge2\). Here \(\Delta_{\rm pack}\) is the infimum of covolumes over full lattices whose translates of \(K\) have disjoint interiors. For \(k=1\) both ratios converge to one. The same conclusions hold for stationary mismatch tolerance \(e^{-u}\) or the uniform log prediction criterion of SS. In the latter criterion use all finite pasts, including the empty past. Upper bounds are achieved by positive semidefinite reversible models for the reversible comparison.

The issue is a property of the experimentally determined **action body**. We do not assume a prescribed hidden Fourier truncation.

## 1. A strict convexity estimate

Put \(L_0=\max_{z\in C}|z|\) for the velocity body of PC and let \(Q(z)\ge c_0 |z|^2\). Given paths to \(p,q\), prepend waits at zero to give them identical duration, which can be made at least \(|p-q|/(4L_0)\). Their pointwise convex combination is still admissible. On the last \(|p-q|/(4L_0)\) time units the two positions differ by at least \(|p-q|/2\). Integrating the polarization identity for \(Q\), and approaching the two infima, gives
\[
       A(\theta p+(1-\theta)q)
        \le\theta A(p)+(1-\theta)A(q)
              -\frac{c_0\theta(1-\theta)}{16L_0}|p-q|^3 .
                                                                    \tag{RP2}
\]
Thus \(K\) is strictly convex. In dimension at least two it cannot be a polytope, so by the [convex spectral-set theorem of Lev and Matolcsi](https://arxiv.org/abs/1904.12262) it cannot have an orthonormal basis of exponentials. This observation, also obtained in the dilation analysis, applies to every finite admissible step body, irrespective of its faces.

## 2. Every reversible model yields the forbidden dilation

For fixed \(0<\delta<1\) take
\[
        D=\{p:2\tau A(p)\le(1-\delta)u\},\qquad N=|D|.
\]
For each \(p\) choose the short cylinder statistic \(g_p\) of (PC6) with conditional expectation \(e_p\). The length is \(O_\delta(u^{1/3})\), and the sup norm is at most \(e^{(1-\delta/2)u/2}\) for all large \(u\). The same statistics on the reversed strict past have the same conditional expectations. Define \(W\) on the \(N\) Fourier columns by evaluating their strict future conditional expectations at the sites of the proposed stationary reversible model, multiplying by square root of site mass. Delete zero masses. The backward conditional vectors are identical by reversibility. Denote by \(L_i\) the diagonal matrices of site likelihoods. They are nonnegative contractions summing to \(I\).

For \(A_i\) the continuum multiplication matrix compressed to \(D\), conditional independence at the central site gives
\[
        \|W^*W-I\|,\quad \|W^*L_i W-A_i\|
                                      \le 2 N e^{-\delta u/2} .   \tag{RP3}
\]
Indeed test the two side statistics with a central blank or with the central letter \(i\). Each entry error is bounded by the product of the two sup norms times twice the assumed block error. All tests fit in the specified horizon. Mismatch tolerance \(e^{-u}\) gives at most the test length times that tolerance by coupling. Log conditional tolerance gives the same bound up to a fixed factor by telescoping one-step probabilities. For those criteria use a polynomially growing horizon, for example \(\lceil u\rceil\). Polynomial losses are immaterial. Normalize \(W\) on the right by \((W^*W)^{-1/2}\). This gives an isometry with all compressed effects within \(O(N e^{-\delta u/2})\) up to such polynomial factors, by \(\|L_i\|\le1\).

If a sequence of models had state count at most \((1+o(1))m(u)\), let \(\delta\downarrow0\) along a subsequence so slowly that the estimates at each fixed shrink still hold and the errors are at most \(e^{-R}\), \(R=(u/(2\tau))^{1/3}\). Then \(D\) is squeezed between the required dilates of \(K\) in [DL](dilation.md), and \(N/m(u)\to1\). The row count of the isometry is \(N+o(N)\). DL forces the forbidden exponential basis. This proves a strictly positive excess in the lower limit. The proof uses the motion of the approximant only to equate the two half tests. In particular it also rules out asymptotically optimal mixtures that retain central letters and impose equality of conditional future and reversed past.

## 3. Sharp comparison with the directed count

The upper directed assertion and its matching lower bound are [SS](stationary.md) and [BD](bar-d.md). For the reversible upper bound, fix a full lattice with disjoint interiors for translates of \(K\). Inflate it slightly so no nonzero lattice vector lies in a small enlargement of \(2K\). After scaling by \(R\), round a basis to integer vectors. For large \(R\) the resulting sublattice has no nonzero vector in \(2RK+S\). Indeed only bounded integer combinations of the scaled basis can land there, so the fixed pre-rounding margin suffices.

Use the uniform finite subgroup of torus points annihilating this sublattice. Evaluation on it is isometric on \(RK\cap\Lambda\) and exactly represents the compressed likelihoods by multiplication, by character orthogonality and the preceding exclusion. Use the heat on that band and zero on the complement, conjugated by this isometry. It fixes the constant and has positive entries for all sufficiently large \(R\), by uniform convergence of the truncated heat kernel. This realizes the exact compressed stationary law. Take \(2\tau R^3=(1+o(1))u\), increasing it slowly enough for the SS bound and, where needed, the subexponential horizon loss. The number of sites is the covolume of the rounded lattice, hence the upper bound of (RP1) by taking the infimum and removing the fixed inflation. For an interval in dimension one the infimum is the length. This proves RP.

## 4. Removing a coordinate assumption and an exact tail consequence

Only the lower-bound part of DL is needed for the obstruction. If \(S\) generates the effective lattice, every basis step is a fixed word in \(S\). Use the joint exceptional rows for the finitely many elementary shifts in DL and propagate their products on the same good row set. The fixed length changes the interior margin by only a constant for each elementary basis step. More explicitly one may use the corresponding product of diagonal operators: compression of a product differs from the product of the compressions by rank at most the word length times the row excess, by inserting the complementary projection. To retain small error **without changing rank** use the good-subspace propagation of DL along the actual \(S\)-word, restricting each intermediate column to the common interior. The induced phase for a basis generator is the product of its elementary phases on the good rows, with its inverse on the reversed word. All factors there have unit modulus up to the exponential tolerance of DL. This gives the same proof of RP in effective lattice coordinates, as detailed in the companion chapter.

For an exact countable reversible model, retain the \(N_\pi(e^{-u})\) heaviest sites and form the same matrix \(W\) just on these sites. The omitted sites contribute at most \(e^{-u}\) times the product of the two sup norms to each tested entry. This gives (RP3) again, with no condition on the motion of the omitted sites. Hence for \(k\ge2\) there exists a uniform \(\gamma>0\), depending only on the experiment, such that
\[
       N_\pi(e^{-u})\ge(1+\gamma)m(u)
\]
for all sufficiently large \(u\), uniformly in the exact reversible model. This assertion does not need bounded degree. For \(k=1\), [HC and HR](tail-constant.md) instead give the obstruction for fixed models and distinguish it from models varying with precision.
