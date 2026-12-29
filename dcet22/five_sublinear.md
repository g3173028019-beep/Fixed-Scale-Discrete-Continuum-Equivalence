# FSL. A transition at asymptotically linear spectral growth

## 1. The generator and the answer

Use the smooth orthogonal rotation \(U\), positive definite constant metric matrix \(Q\), operator \(P\), frequency spaces and fixed nine-function embedding cutoff of [RQ](rank_fractional.md). The rotated generator is now
\[
              L=U^*\Phi(P)U+\varepsilon(I-P_0).
\]
Assume \(\Phi\) continuous at zero, \(\Phi(0)=0\), continuously differentiable, increasing and positive on \((0,\infty)\), and, for large \(x\),
\[
        0<\delta\le\frac{x\Phi'(x)}{\Phi(x)}\le1,\qquad
                       \frac{\Phi(x)}x\longrightarrow0 .          \tag{FSL1}
\]
Assume also that \(e^{-t\Phi(P)}\) is Markov for all \(t>0\). The examples in Section 5 have this property, proved there directly. All finite low spectral choices can use a strictly increasing \(\Phi\) on the entire positive axis, which we assume below. Fix sufficiently small \(\eta>0\) in the rotation and \(\varepsilon>0\) as in RQ.

**Theorem FSL.** At every finite list of rational rank \(r\ge2\), through five observations, at arbitrary fixed positive spacing, the exact minimum is
\[
                                   n_5=r+2 .
\]
The full cutoff and its action, the simultaneous observed moments and the dimension-one comparison for the unrotated case are as in RQ. The operators in the rotated case give a conservative symmetric Markov semigroup with smooth strictly positive kernels for all positive times. The lower bound on the union-support volume at each fixed center is, at an unbounded sequence \(D=q^2\) with \(q\) any sufficiently large convergent denominator from a pair of independent times,
\[
                  |B_{\lceil C D\rceil}(o)|\gtrsim
                        D^{r+1}\log\frac{q}{\Phi(q)} .           \tag{FSL2}
\]
At rank two this logarithmic factor is the exact improvement available from the stable input count on those radii, up to fixed constants. If an independent pair has bounded ratios of consecutive denominators the conclusion extends to every sufficiently large \(D\), with \(q\) replaced by \(\sqrt D\).

In particular the rank-two minimum can be four even with an ambient energy count \(E^{2+o(1)}\) and an arbitrarily slowly diverging excess over \(E^2\). The logarithmic growth exponent of the count therefore cannot replace exact quadratic counting in a potential theorem for ordinary Laplacians. This example changes the generator while keeping the smooth manifold four-dimensional and the spectral band fixed.

## 2. Verification of the smooth hypotheses

Integrating (FSL1) gives \(c x^\delta\le\Phi(x)\le Cx\) at infinity, and for \(y\ge x\) large,
\[
                    (y/x)^\delta\le\Phi(y)/\Phi(x)\le y/x .
\]
The unperturbed Fourier spectrum on \([E,2E]\) is therefore contained in a fixed ratio annulus in \(Q(k)\) around \(F(E)=\Phi^{-1}(E)\), since the constant shift \(\varepsilon\) is negligible there. The annulus contains a fixed ratio subannulus. Its frequency scale is \(\sqrt{F(E)}\). The derivative bounds and the number-field separation of RQ give inverse-polynomial separation for distinct sign pairs in the active \(A\)-list. The analogues of RQ4 are
\[
  N_E\asymp F(E)^2,\qquad
  N(I)\le C F(E)^2
                     \left(|I|/E+F(E)^{-1/2}\right)
                         \quad(I\subset[E,2E]).                 \tag{FSL3}
\]
Indeed pass first to the radial quadratic variable using the derivative lower bound on the annulus. Unit cubes around the lattice points enlarge that quadratic interval by at most \(C\sqrt{F(E)}\) at each end. Its four-dimensional volume then gives the count. A box in the positive orthant with first coordinate restricted modulo four gives the lower estimate.

Since the growth in the quadratic variable is at most linear, conjugation by \(U=I+\text{smooth kernel}\) changes \(\Phi(P)\) by a smooth kernel of size \(O(\eta)\) in any fixed finite collection of smooth norms. The same positivity argument as in [FRQ §1](five_review_rq.md) works with \(J=\varepsilon P_0-(U^*\Phi(P)U-\Phi(P))\) strictly positive as a kernel. The assumed Markov property and the \(x^\delta\) lower bound give smooth kernels and the positive one-insertion contribution for the perturbed generator. Strict monotonicity and \(Q\) close to the identity give the common nine-function cutoff.

The smoothing matrix elements of \(U-I\) and the power upper bound on \(F(E)\) imply polynomial count and polynomially bounded eigenfunctions. Fixed frequency shifts change the multiplier by a relative \(o(1)\) at high frequencies by (FSL1). Hence the separated-energy high multiplication entries decay rapidly. The original observed pair tails in the rotated basis have the bound \(C e^{-c i^{2/3}}\) by RQ3 and its two low plane rotations, since the sorted index is \(O((1+|k|)^4)\) independently of the choice of strictly increasing symbol. [RQ §6](rank_fractional.md) gives the upper bound \(r+2\). All estimates can be made uniform over the symbols of Section 5 when their lower slope and the coefficient sum are fixed, except constants tied to the chosen actual time list.

## 3. Counting stable columns

Take \(q\to\infty\) a convergent denominator of one fixed independent pair \(\tau,\tau\alpha\) in the original list, and set \(D=q^2\). Put
\[
          E_{\min}=\Phi(C_1 q),\qquad
          E_{\max}=\min\{c_2 q,\Phi(q^{4/3})\}.
\]
Here \(C_1\) can be large and \(c_2>0\) small, both fixed independently of \(q\). By (FSL1),
\[
       \log(E_{\max}/E_{\min})
                                   \asymp \log(q/\Phi(q)).
\]
For the \(c_2 q\) term the ratio has logarithm \(\log(q/\Phi(q))+O(1)\); the other term has logarithm at least \((\delta/3)\log q-O(1)\), and \(q/\Phi(q)\le Cq^{1-\delta}\). Both diverge. Take geometric octaves with fixed sufficiently large ratio \(A_0\) between these scales.

On each chosen octave \([E,2E]\), use \(k=\lfloor cD\rfloor\) distinct entries of the \(A\)-list selected by uniform stride. There are enough nodes by (FSL3). Their normalized negative logarithmic gap sums are \(O(k)\), since the upper count bound divided by the stride gives \(Ck(u+F(E)^{-1/2})\) neighboring selected entries at relative distance \(u\), excluding the chosen node itself. Integrate from the inverse-polynomial minimum gap exactly as in [FRQ §2](five_review_rq.md). Their reciprocal input coefficients are bounded by
\[
                       C e^{C F(2E)^{4/3}}
                           \le C e^{C q^{16/9}}=e^{o(D)} .
\]
In this estimate the coefficient of the frequency \(k'\) is \(\eta\exp(-|k'|^{8/3})\) and \(Q(k')\asymp|k'|^2\).

Use times of size \(T=D/E\), so \(T\ge q/c_2\) and \(Tq\ge D/c_2\). In RQ §5, take the first integer coefficients in a fixed comparable range of size \(T\), second coefficients through \(q/4\), and extract \(k\) sums by uniform stride. The rational estimate on residues gives gaps \(\gtrsim T/k\) exactly as there. The proof only needs \(T\) a large fixed multiple of \(q\) and \(Tq\) a large fixed multiple of \(D\); divergence of these ratios is unnecessary. The within-octave cofactor estimates cost \(e^{O(D)}\). After imposing the first \(\lfloor k/2\rfloor\) vanishing moments on each group and choosing \(A_0\) sufficiently large, the other-octave interactions are exponentially smaller than this inverse cost, with the same estimates as RQ5. The constants here are uniform over the growing set of octaves, independent of \(A_0\) before the relative separation step. Restore the input coefficients once at the end. The resulting input dimension is at least \(c D\log(q/\Phi(q))\) at inverse cost \(e^{C D}\).

One can also impose the genuine width tolerance \(e^{-D}\) by using \(D'=\theta D\) with a sufficiently small fixed \(\theta>0\) but the same denominator \(q\). Replace \(c_2 q\) by \(c_2\theta q\). The logarithmic ratios change by at most a fixed constant and the count \(k=\lfloor cD'\rfloor\) still works. The cost of the input coefficients is \(e^{o(D')}\) since \(\theta\) is fixed. The cofactor cost constant in the remaining \(e^{C D'}\) bound does not depend on \(\theta\) for large enough \(q\): the chosen time ranges are in the same fixed ratios to \(D'/E\), the stride times are still separated by \(cT/k\), and the minimum normalized energy gaps cost at most a fixed multiple of \(\log q\). Choose \(\theta\) last. An approximation of the original columns to \(e^{-D}\) has operator error at most their number's square root times \(e^{-D}\), proving the same lower order at that tolerance.

For the volume estimate use \(D\) itself. The \(A\)-input tail above energy \(D^2-1\) is \(O(e^{-cD^2})\) and every lifted unit input is bounded by \(e^{CD}\). Choose an output frequency \(B\) dyadic just above \(D^{C_3}\) with \(C_3\) sufficiently large for \(\sqrt{F(D^2)}\ll B^{1/8}\) and for the output group count to dominate \(D^r\). All the window estimates (RQ5) are unchanged. Their ordering is preserved by strict monotonicity. For every group the output still lies in the reached pair space and the positive-gap variation argument gives a multiplier of order \(D^r\) on the input rank, proving (FSL2). This finishes the lower bound. No upper spacing restriction on the microscopic jumps is specified in advance.

## 4. A matching input-width upper bound at rank two

Let \(z\) be any fixed finite family of unit-norm smooth-space inputs. At accuracy \(e^{-D}\) and time rank two the entire collection of their translates by nonnegative time sums has width
\[
                         O\!\left(D\left[1+
                 \log^+\frac{\sqrt D}{\Phi(\sqrt D)}\right]\right).
                                                                    \tag{FSL4}
\]
This includes time zero. No arithmetic hypothesis is needed here.

Indeed retain the full spectral space through \(E_0=\Phi(\sqrt D)\) at a cost \(O(D)\). For times \(s\le 3\sqrt D\) include the individual vectors at those times, also \(O(D)\) by rational rank. On energies \(\lambda\ge\sqrt D\) every remaining time has tail at most \(e^{-3D}\) per input. For the intervening octaves \([E,2E]\) with \(E\ge E_0\), omit times \(s>3D/E\) on that octave, and approximate the rest by a polynomial in \(\lambda\) of degree at most \(C D\). Taylor expansion at zero has uniform remainder at most \((6D)^{m+1}/(m+1)!\) for \(m=\lceil C D\rceil\), so a fixed sufficiently large \(C\) gives \(e^{-3D}\). Each octave costs \(O(D)\) powers applied to its part of each input. The number of octaves is \(O(1+\log^+(\sqrt D/\Phi(\sqrt D)))\). Their total error is below the required tolerance. At the radii of Section 3, the lower result for one specific observed pair matches (FSL4). When the ratios of neighboring denominators are bounded, comparability of \(\Phi(cq)\) to \(\Phi(q)\) for every fixed \(c>0\), followed by monotonicity, fills the intermediate radii.

## 5. Explicit symbols

For \(a\in(0,1)\), one example is
\[
            \Phi(x)=\frac1{1-a}\int_a^1 x^u\,du
                     =\frac{x-x^a}{(1-a)\log x},
\]
with the continuous values at zero and one. The logarithmic derivative in (FSL1) is a weighted average of powers in \([a,1]\), and \(\Phi(x)\asymp x/\log x\) at infinity. This gives the excess \(\log\log D\) in (FSL2). At arbitrary large \(x\), the ratio \(x/\Phi(x)\) may instead be made to tend to infinity as slowly as desired. Take a nondecreasing function \(g(x)\to\infty\) and pick \(x_j\to\infty\) with \(g(x)\ge j^2\) for \(x\ge x_j\). Use
\[
          \Phi(x)=\sum_{j\ge1}\frac{x^{1-\epsilon_j}}{j(j+1)},
                       \qquad \epsilon_j=1/\log x_{j+1},
\]
requiring \(x_1>e^2\). All exponents are at least \(1/2\), and the ratio \(\Phi(x)/x\to0\) by dominated convergence. When \(x_j\le x<x_{j+1}\), its terms indexed by \(l\ge j\) give \(\Phi(x)/x\ge e^{-1}/j\). Hence \(x/\Phi(x)\le e\sqrt{g(x)}\), tending to infinity. For a prescribed diverging allowance \(h(E)\) on the Weyl ratio \(N(E)/E^2\), use \(g(x)=h(x^{1/2})\), taking a nondecreasing minorant and increasing \(x_1\) if necessary. Since \(\Phi(x)\ge x^{1/2}\) at large \(x\), the count ratio is \(O(h(E))\) while tending to infinity. One may cap \(h\) by \(\log(2+E)\) for an example of exponent exactly two.

Each symbol satisfies the Markov hypothesis: approximate the indicated average by positive finite combinations of powers using convergence at each \(x\). The finite sums of powers have Markov heat because the constituent commuting fractional heats do, by RQ §4. The limit is strong on \(L^2\) by spectral domination, hence retains positivity and constant preservation. The polynomial lower bound gives smooth kernels directly. These examples demonstrate a transition at arbitrarily small superquadratic counting losses for a nonlocal generator. No realization or obstruction is deduced at an exactly quadratic upper count beyond the earlier bounds.
