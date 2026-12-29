# An order-optimal periodic stencil for every positive resolution and order

This proves the upper assertions of [C1–C2](finite_cost.md). Let \(0<t\le1,\ q\ge2\) be fixed, with first multiplier \(e^{-t}\). The construction has a positive definite symmetric step with uniform stationary masses on a Cartesian product of \(d\) cycles, and uses the first complete square-torus band. All word identities through **\(2q+1\)** insertions at all nonnegative integer waits hold on the same graph. The constants below are chosen for a short proof.

## 1. Reduction to one coordinate

Construct a real symmetric probability on the integers modulo \(N>2q+1\), with positive multipliers at every frequency, these equal to \(e^{-t j^2}\) for \(|j|\le q\) and strictly below \(e^{-t}\) for every other least absolute residue. The product step then has exactly the desired complete first band. Map the first phases to the coordinate characters. Each half word through \(q\) factors has frequencies in the prescribed box. Propagation is exact for arbitrary integer waits by multiplication of eigenvalues, and the final average with a possible middle factor is exact because \(N>2q+1\) prevents aliasing. This proves the comparison using reversibility to work from both ends.

## 2. The regime \(qt\ge16\)

Use \(N=2q+3\) and define
\[
        Q_z=N^{-1}\sum_{|j|\le q+1} e^{-tj^2}e^{2\pi\mathrm i jz/N}.
\]
The sum extended to all \(j\) is the periodized Gaussian density in angular units relative to normalized Haar measure, by calculating its Fourier coefficients. It is at least \(\sqrt{\pi/t}\exp(-\pi^2/(4t))\) at every angle from the nearest Gaussian term. The omitted tail is bounded by \(3e^{-t(q+2)^2}\le3e^{-256/t}\) by a geometric series, strictly less than half the lower bound. Thus every probability is at least \(c q^{-1}t^{-1/2}e^{-\pi^2/(4t)}\). Orthogonality on the cycle gives the complete list of multipliers directly. This proves the claimed sharp exponential rate of the smallest probability after taking \(d\) factors.

## 3. The regime \(qt\le16\)

Put
\[
  N=\left\lceil 2\pi\sqrt{50q/t}\right\rceil,\quad
  \theta=2\pi/N,\quad v=2t/\theta^2,\quad p=5000q .
\]
Then \(100q\le v\le110q,\ q\theta\le0.57,\ N>2q+1\). Let \(X\) be a centered Gaussian of variance \(v\), with density \(g(x)=(2\pi v)^{-1/2}e^{-x^2/(2v)}\). Use integer nodes \(-p,\ldots,p\). For \(-q\le j\le q\) put
\[
  L_j(z)=\prod_{\substack{-q\le l\le q\\ l\ne j}}
          \frac{\sin(\theta(z-l)/2)}{\sin(\theta(j-l)/2)},\qquad
  a_j= E L_j(X)-\sum_{|k|\le p} g(k)L_j(k).
\]
Set \(a_j=0\) on the remaining nodes. Assign weights \(g(j)+a_j\), adding weights of equal residues modulo \(N\) if needed. The \(L_j\) form the cardinal basis of the \(2q+1\) trigonometric modes \(|m|\le q\) at these central nodes. Indeed they have the required point values, each is in the mode span by multiplying \(2q\) sine factors, and the nodes are distinct modulo \(N\). Thus the formula integrates the constant and these modes **exactly**, giving the desired low multipliers by the Gaussian characteristic function. Reflection gives symmetry. The Gaussian expectation is a finite formula by expanding the trigonometric polynomial.

### The central corrections are small

We give uniform estimates including arbitrarily small \(\theta\). On the complex plane
\[
           |L_j(z)|\le[5(1+|z|/q)]^{2q}e^{q\theta|\operatorname{Im}z|}.
 \tag{C7}
\]
Each denominator is at least \(\theta|j-l|/\pi\) in absolute value. Use \(|\sin w|\le |w|e^{|\operatorname{Im} w|}\), the product of the index differences \((q+j)!(q-j)!\ge(q!)^2\), and \(q!\ge(q/e)^q\).

Summing the sampled Gaussian times \(L_j\) over the full integer lattice differs from its integral by the sum over nonzero integers \(m\) of
\[
       \int_{\mathbb R}g(x)L_j(x)e^{-2\pi\mathrm i mx}\,dx
           =e^{-2\pi^2 m^2 v}E L_j(X-2\pi\mathrm i m v).
\]
The summation identity follows by taking the Fourier series of the smooth 1-periodization of \(gL_j\) at zero, with absolute convergence by Gaussian decay and two integrations by parts. The displayed equality follows termwise by the Gaussian characteristic formula on each of the finitely many modes of \(L_j\). Since \(\|X\|_{2q}\le\sqrt{2qv}\le15q\), (C7) and the triangle inequality in \(L^{2q}\) bound each term by
\[
      e^{-2\pi^2m^2 v}(3600|m|)^{2q}e^{0.57\cdot 2\pi |m|v}
                            \le e^{-1500 q m^2}.
\]
The integer tail beyond \(p\) is smaller still. For \(x\ge5000q\),
\[
       (1+x^2)[5(1+x/q)]^{2q}\le e^{x^2/(1000q)} .
\]
This follows by taking logs at the left endpoint and comparing derivatives thereafter. Since \(v\le110q\), the sum of \(g(k)(1+k^2)(1+|L_j(k)|)\) over \(|k|>p\) is at most \(e^{-2000q}\), by comparison to the geometric series from \(k^2\ge5000q|k|\). Hence
\[
                       |a_j|\le e^{-1400q}.
\]
The central Gaussian weights are at least \(e^{-10q}\), and all original Gaussian weights on the support are at least \(e^{-130000q}\). In particular every node is positive, and a common lower bound \(e^{-130001q}\) survives even before merging residues.

### Positive definiteness and the complete cutoff

For any real \(|u|\le\pi\) use the trigonometric polynomial of the unmerged weights
\[
        F(u)=\sum_{|k|\le p}(g(k)+a_k)e^{\mathrm iku}
             =\sum_{m\in\mathbb Z} e^{-v(u-2\pi m)^2/2}+R(u).
\]
Use the same elementary periodization formula with \(g(x)e^{\mathrm iux}\). The correction and tail bounds give \(|R(u)|+|R''(u)|\le e^{-1300q}\). Thus \(F(u)>0\), since the central term is at least \(e^{-110q\pi^2/2}\).

For exclusion of extra modes a uniform absolute error would not suffice when \(t\) is arbitrarily small. Write \(G(u)=F(u)-e^{-vu^2/2}\). Then \(G(0)=G'(0)=0\) by the exact mass and symmetry. On \([-\pi,\pi]\) one has \(|G''(u)|\le e^{-400q}\). Indeed for \(m\ne0\), \(|u-2\pi m|\ge\pi(2|m|-1)\), and
\[
 \left|\frac{d^2}{du^2}e^{-v(u-2\pi m)^2/2}\right|
      \le 10 v\, e^{-0.45v(u-2\pi m)^2}.
\]
Here \((1+x^2)e^{-x^2/2}\le10e^{-0.45x^2}\). Summing the displayed bound using \(100q\le v\le110q\) and adding the bound on \(R''\) gives the stated estimate. Hence \(|G(u)|\le e^{-400q}u^2/2\).

For \(2\theta\le|u|\le\pi\) write \(x=vu^2/2\); then \(t\le x/4,\ t\le1\). For \(x\le2\), \(e^{-t}-e^{-x}\ge(3x/4)e^{-2}\), and for \(x\ge2\) it is at least \(e^{-1}-e^{-2}\). Both bounds strictly exceed \(e^{-400q}u^2/2\). Thus \(F(u)<e^{-t}\) on that range. The eigenvalues on the finite cycle are obtained at multiples of \(\theta\), unchanged by merging residues. This proves the full cutoff.

## 4. Joint costs

In the first regime \(N\asymp q\). In the second \(N\asymp\sqrt{q/t}\), comparable to \(B=\max(q,\sqrt{q/t})\) since \(qt\le16\). In each construction the \(d\)-fold product has \(N^d\asymp B^d\) sites and all lattice nearest neighbors. The number of destinations is \(\asymp q^d\), with jumps of at most \(5000d q\) elementary edges. Angular displacements are at most \(C_d\min(1,\sqrt{qt})\), and angular separation is \(2\pi/N\). The minimum positive entry is at least \(c_d q^{-d}e^{-C_d\min(q,t^{-1})}\) in both regimes. Together with [C1–C2](finite_cost.md), these give the sharp geometric orders and sharp logarithmic probability cost. The step may depend on the chosen order. For one fixed finite graph the inverse ceilings in that note apply.

## 5. An exact order test on a specified finite grid

There is also a finite-size test without asymptotic constants when the required order reaches the width of the allowed angular stencil. Let \(m\ge4,\ q=\lfloor m/2\rfloor\), and fix integers \(1\le p\le q,\ N\ge3\). Work in the class of positive semidefinite reversible steps whose **recovered first phase tuples**, after constant rotations, have as their image the full grid of \(N\)-th roots in \(d\) coordinates. Every jump changes each phase by an integer in \([-p,p]\) times \(2\pi/N\). These are tests on the transported evaluation tuples and support. The class permits arbitrary hidden repetitions, masses and row dependence. The complete observed band is the first square-torus band with multiplier \(\beta\in(0,1)\).

**Theorem C3.** Such a realization exists through \(m\) factors with all nonnegative integer waits if and only if the following finite tests pass.

1. \(N>m\).
2. With \(\theta=2\pi/N\), the unique solution \(w_0,\ldots,w_p\) of
   \[
             \sum_{j=0}^p w_j\cos(kj\theta)=\beta^{k^2},
                             \qquad k=0,\ldots,p
   \]
   is nonnegative. Write \(r_k\) for the left side at any integer \(k\).
3. \(r_k=\beta^{k^2}\) through \(k=q\), and \(0\le r_k<\beta\) for \(2\le k\le\lfloor N/2\rfloor\).

For positive definiteness replace the last lower bound by a strict one. Every realizing row then has exactly these **marginals**, with masses \(w_j/2\) at signed increments \(\pm j\) for \(j>0\) and \(w_0\) at zero. If \(q\ge dp\), the entire joint row law on phase ratios is forced to be the product of the marginals.

**Proof.** The \(N\)-th power of a first phase is constant on the grid, so it would violate a static moment for \(N\le m\). Otherwise the cosine equations from [C2](finite_cost.md) on each row have distinct interpolation arguments \(\cos(j\theta)\), \(0\le j\le p\), with cosine multiples the Chebyshev basis. Their unique solution gives the unsigned probabilities. The sine equations vanish and their matrix on the nonzero positive angles has full rank by the nonzero factors \(\sin(j\theta)\) times the second-kind Chebyshev basis of degrees zero through \(p-1\). Thus the two signs have equal probabilities. Every power of that phase is now an eigenfunction with multiplier \(r_k\). The entire Cartesian image guarantees the omitted coordinate characters are linearly independent of the band by finite Fourier independence on the image, regardless of the weights. Completeness and operator positivity imply the asserted bounds. If \(q\ge dp\), the Fourier moments of all ratios in the frequency box \([-p,p]^d\) are available. Each equals the product of its marginals by the smooth heat formula. The tensor product of the one-coordinate Vandermonde matrices at the allowed increments is invertible, proving the last uniqueness assertion.

Conversely take the product convolution of the marginal laws on the ordinary grid. Its frequencies have multipliers given by products of the individual \(r_k\). Positivity and the strict upper bounds put exactly the required first band at or above \(\beta\). Half-word propagation and \(N>m\) give all the stated tensors. This proves sufficiency without any need to require independence in the original search.

**A generic obstruction.** If \(\beta\) is transcendental, \(q>p\) is impossible. Indeed the additional equation at \(p+1\) expresses \(\beta^{(p+1)^2}\) as a linear combination of the lower powers with algebraic coefficients, since all the cosines are algebraic. More generally, on any given row whose phase ratios are roots of unity, at least \(q+1\) distinct cosine values are required for a transcendental \(\beta\). With fewer, the real moment vectors \((\cos(k\theta_j))_{0\le k\le q}\) have a nontrivial common annihilator over the algebraic numbers. Applying it to their prescribed linear combination gives a nonzero polynomial for \(\beta\). This argument only needs the one-coordinate row condition and does not assume a uniform grid law across rows.

**A specified boundary at nine factors.** Take \(N=41,\ \beta=e^{-1/100},\ p=4\). The [80-digit interval test](finite_cost_checks.py) gives the cosine masses approximately
\[
 (0.4321752569,\ 0.4808513916,\ 0.0825028845,\ 0.0043979791,\ 0.0000724880).
\]
All are positive. Every omitted univariate multiplier lies strictly between \(0.03\) and \(0.961\), whereas \(\beta>0.99\). This realizes every word through nine factors. But \(r_5-e^{-25/100}\) is approximately \(7.05546\cdot10^{-9}\), with zero excluded by the interval test. Thus **no** allowed model reaches ten factors. Narrowing the stencil to \(p\le3\) already makes eight factors impossible since the fourth cosine mass is forced positive. For \(d=4\) the product witness has \(41^4=2825761\) sites and \(9^4=6561\) destinations per row. The exact equations determine the model, with the [diagnostic source](finite_cost_checks.py) used only for strict signs. This fixed-size threshold does not rely on any transcendence assertion.
