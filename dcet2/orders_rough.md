# O11. Sharp Fourier dimensions with rough lower-order changes of dispersion

The separability and limiting Hessian assumptions in [O8](orders_counterexample.md) can be replaced by an increment bound. The proof below uses a set of return words with well-separated weighted sums. It gives a dimension obstruction even when the perturbation of the quadratic energy fluctuates at every Fourier index.

Let \(A\) be any positive definite real symmetric \(d\times d\) matrix. On \(\mathbb T^d\) let a real translation-invariant self-adjoint Markov semigroup have
\[
     K_t\chi_p=e^{-t\lambda(p)}\chi_p,\qquad
                    \lambda(p)=p^{\mathsf T}Ap+b(p).
\]
Assume the constant is the unique stationary line and the kernels at positive times are strictly positive. Assume
\[
       \omega(r)=\sup_{p\in\mathbb Z^d,\ \|h\|_\infty\le r}
                   |b(p+h)-b(p)|<\infty,\qquad
                               \omega(r)=o(r).                  \tag{O11.1}
\]
There is no smallness or convergence restriction on a bounded \(b\). Take any finite complete band containing both phases of all coordinate characters.

**Theorem O11.** The exact Euclidean minimum for all positive-gap orders is \(d+1\), for each individual \(t>0\) and for one common comparison on any compact interval of positive times. The precise additional criterion for the uniform support-ball envelope \(C(1+r)^d L(1+r)\), with \(L\ge1\) finite and nondecreasing, is
\[
                               \sum_{i\ge0} L(2^i)^{-1}<\infty .
\]
The upper construction can have commuting, positive semidefinite, reversible stochastic steps on the full lattice. For every comparison, with \(V(r)\) the uniform ball count of its support graph, one has \(\sum r^{d-1}/V(r)<\infty\).

A concrete class covered by (O11.1) is the generator of any flat torus Brownian motion plus a finite-rate independent compound Poisson process with symmetric jump law. This gives \(b(p)=c(1-\widehat\mu(p))\), \(c>0\), bounded for every probability \(\mu\). The positive density follows by retaining the no-jump term. The radial and one-axis resolvent examples of O8 are included.

## 1. Upper bound and suffixes

The Fourier coefficients satisfy Gaussian summability since \(\lambda(p)=p^{\mathsf T}Ap+o(|p|)\). The uniform positive minimum on compact time intervals follows by continuity from the assumed positivity. The proof of [O8 §1](orders_counterexample.md) therefore applies with the same bounded-change Fourier labels. For the prescribed envelope use the spatial variants [E](../dimensions_20261227/duality_max_growth.md) and [F](../dimensions_20261227/duality_max_embedding.md).

Fix one \(t>0\) for the lower bound. As in O8 §3 an input frequency can be shifted by any \(v\in\{0,\dots,k\}^d\) in \(5dk+1\) letters. We will isolate the frequencies before this suffix exactly, so only its nonzero multiplier and its endpoint matter. Write the sequence of shifts occurring just before successive heats as \(q_l\). For a return word, meaning one of endpoint zero, the multiplier is
\[
      \exp\!\left(-t\sum_l \lambda(p+q_l)\right).
\]
Concatenating return words adds the weighted sums \(\sum_l q_l\).

## 2. Many return words with controlled relative errors

Use letters in a single coordinate, with signed unit shifts or zero. A block of length \(4m\) with endpoint zero can realize any integer weighted sum from \(-4m^2\) to \(4m^2\) by the opposite-pair construction of O8 §4. Choose a large integer \(B\), to be fixed once. For digit \(j\ge0\) take \(m_j=\lceil\sqrt{B3^j}\rceil\). Fix one such block with weighted sum \(-B3^j\) and one block of the same length consisting entirely of unit letters (zero shifts). The first block has \(\max_l|q_l|\le 4m_j\). With \(h\) digits, all choices give distinct values
\[
              s=B\sum_{j<h}\epsilon_j3^j,\qquad
                         \epsilon_j\in\{0,1\}
\]
of the negative weighted sum. Use a separate group of blocks for every coordinate. The prefix length is \(4d\sum_{j<h}m_j\le C_d\sqrt{B3^h}\), and the resulting choices of vectors \(s\) form a product grid. In particular, for \(h=\lfloor\log_3(k^2)\rfloor\) there are at least \(\tfrac12 k^\beta\) choices per axis, \(\beta=2\log_3 2>1\), and the common length is at most \(C_{B,d}k\).

After dividing by a positive row factor and a positive column factor, the prefix multiplier matrix has entries
\[
                       \exp\big(x(p)\cdot s+E(p,s)\big),
       \qquad x(p)=2t A p,\quad
       E(p,s)=-t\sum_l (b(p+q_l)-b(p)).
\]
In fact the row factor is the original time-\(t\) multiplier raised to the common length, and the column factor is \(\exp(-t\sum_l q_l^{\mathsf T}A q_l)\).

For each \(\epsilon>0\) a sufficiently large \(B\) ensures that for any pair of grid points differing in only coordinate \(a\)
\[
                     |E(p,s)-E(p,s')|
                              \le \epsilon |s_a-s'_a|           \tag{O11.2}
\]
uniformly in \(p\) and in the number of digits. Indeed if \(j\) is the highest differing digit, then \(|s_a-s_a'|\ge B3^j/2\). Each changed block of index \(l\le j\) contributes at most \(4t m_l\omega(4m_l)\). The unchanged blocks cancel exactly, independently of their positions, since all blocks return to zero. By (O11.1) the sum is at most \(o_{B\to\infty}(1) B3^j\), uniformly in \(j\), using the geometric sum of \(m_l^2\). For bounded perturbations the same proof gives \(C\sqrt{|s_a-s'_a|}\).

## 3. A stable square minor for any prescribed separated lattice frequencies

Let \(\mathcal P\subset\mathbb Z^d\) be a finite set. The \(x(p)\) have mutual sup separation at least \(10\delta\) for a fixed \(\delta>0\) since \(A\) is invertible. On each axis \(a\) consider the occupied bins \([\delta h,\delta(h+1))\), indexed in increasing order by
\[
              h_{a,1}<\dots<h_{a,m_a}.
\]
Assume \(m_a\le 2^h\) for every \(a\), so we can select distinct increasing grid points \(s_{a,1}<\dots<s_{a,m_a}\) on that axis, each gap at least \(B\). Choose \(B\) sufficiently large that (O11.2) holds with \(\epsilon=\delta/4\). Define a column correction on each axis by \(F_a(s_{a,1})=0\) and
\[
 \frac{F_a(s_{a,i+1})-F_a(s_{a,i})}{s_{a,i+1}-s_{a,i}}
                =\frac{\delta}{2}(h_{a,i}+h_{a,i+1}+1).
\]
Use the product grid of the selected columns. On row \(p\), with occupied bin indices \(r_a\), choose a column \(s(p)\) maximizing the **actual** adjusted log entry
\[
               H(p,s)=x(p)\cdot s+E(p,s)-\sum_a F_a(s_a).
\]
This choice includes the perturbation. It avoids any need to separate a slope from a bin boundary.

Here are bounds independent of \(\mathcal P\). Hold all but one coordinate fixed and omit its subscript. At each step of the column index from \(i\) to \(i+1\) with \(i\ge r+1\), the slope of \(F\) exceeds \(x\) by at least \(\delta\), so \(H\) falls by at least \(3\delta B/4\). The reversed statement holds on moving left below \(r-1\). A first step to an adjacent *occupied* bin separated by two or more actual bin units costs at least \(\delta B/4\), since the midpoint of the two bin centers is at least \(\delta/2\) past the nearer boundary. Thus the maximizing column uses actual bins within one bin unit of \(h_{a,r_a}\) in each coordinate. The chosen columns \(s(p)\) must be distinct because two row slopes differ by at least ten bin units on some axis.

For any column with index tuple \(i\), changing each index outside \([r_a-1,r_a+1]\) to the nearer endpoint increases the log entry by at least \((3\delta B/4)\sum_a (|i_a-r_a|-1)_+\). The increase is bounded above by the deficit from the maximum. For a wrong selected column \(s(p')\), \(p'\ne p\), the deficit is also at least \(\delta B/4\) by the same one-axis estimate and the actual bin separation. Average these two lower bounds. After column scaling by \(\exp(-\sum F_a)\) and division by the row maximum, the diagonal entries on the selected square minor are one and the total off-diagonal row sum is bounded by
\[
          e^{-\delta B/8}
              \left(3+\frac{2}{e^{3\delta B/8}-1}\right)^d .
\]
This follows by summing over all possible distinct index tuples, extending to the whole integer grid for an upper bound. Taking \(B\) still larger makes the expression less than one. The square minor is therefore invertible, uniformly over the number of points, their absolute frequencies and their separations from above.

## 4. Consequence for row growth and dimension

Use the support-row formulation of [O8 §5](orders_counterexample.md). If a single evaluation row contains \(J\) Fourier frequencies \(p_j\) at pairwise sup distances greater than \(2k\), form
\[
                 \mathcal P=\bigcup_{j=1}^J
                         (p_j+[-k,k]^d)\cap\mathbb Z^d .
\]
Each image \(x(p)\) of a cube contributes at most \(C_1 k\) occupied bins per axis, for a constant depending only on \(t,A,\delta,d\). Thus \(J=\lfloor c_1 k^{\beta-1}\rfloor\) works for all large \(k\), taking \(c_1\) small enough. Section 3 gives exact interpolation of the cardinal functions of the \(p_j\) on \(\mathcal P\). Apply these prefix combinations to the given row, followed by the different suffix shifts \(v\). At frequency \(p_l+w\), the only possible input frequency is \(p_l+w-v\), in the prescribed cube. The evaluation matrix on pairs \((j,v)\) is therefore diagonal with nonzero diagonal. It follows that
\[
                     |B_{C_2 k}(x)|\ge J(k+1)^d                \tag{O11.3}
\]
for a fixed integer \(C_2\) absorbing the common prefix and suffix lengths.

If \(V(r)\gtrsim r^{d+\beta-1}\) eventually, the required summability is immediate. Otherwise there is a sufficiently large \(k\) with \(V(C_2 k)<J(k+1)^d\), by monotonicity and the preceding choice of \(J\). At this one fixed \(k\), every row support is covered by fewer than \(J\) lattice cubes of radius \(2k\). This gives a uniform finite bound on the number of occupied frequencies per row. Spectral interpolation now puts the unit in every row span of a fixed radius, since the stationary multiplier is simple and nonzero. The word orbit of the unit through length \(r\) contains every frequency of one-norm at most \(r\). Hence [O9](orders_return.md) yields the summability in either case. It implies the necessary graph-envelope condition and excludes every separated Euclidean placement in dimension at most \(d\). This proves O11. \(\square\)

The exponent \(\beta\) in (O11.3) can approach two on bounded perturbations. More generally for (O11.1), fix an integer \(h_0\ge3\), use radix \(h_0\) with digits \(0,\ldots,h_0-2\), and take \(m_j=\lceil\sqrt{h_0 B h_0^j}\rceil\). The largest differing digit gives separation at least \(B h_0^j/(h_0-1)\), so the same proof works with enlarged fixed constants and exponent \(2\log_{h_0}(h_0-1)\), tending to two. In particular the presence of a row with infinite Fourier support forces lower ball exponents at that row at least \(d+1-\epsilon\) for every \(\epsilon>0\).

### Reaching exponent two

For bounded perturbations, or more generally \(\omega(r)=O((1+r)^\gamma)\) for a fixed \(0\le\gamma<1\), one can take \(\beta=2\) exactly. Choose \(\sigma=(1+\gamma)/2<1\), and in the binary construction take integer weights
\[
                      w_j=\sum_{i<j} w_i+\lceil B2^{\sigma j}\rceil .
\]
The largest differing digit now gives a gap at least \(B2^{\sigma j}\). The partial sums satisfy \(W_j=2W_{j-1}+\lceil B2^{\sigma j}\rceil\), \(W_{-1}=0\), hence \(w_j\le W_j\le C_\sigma B2^j\). Use \(m_j=\lceil\sqrt{w_j}\rceil\) and the return word of weighted sum \(-w_j\). The sum of the errors through digit \(j\) is bounded by \(C_\sigma B^\sigma 2^{\sigma j}\). Its ratio to the gap tends uniformly to zero as \(B\to\infty\). Thus (O11.2) holds and there are \(2^h\asymp k^2\) choices fitting length \(O(k)\) by taking \(h=\lfloor\log_2(k^2)\rfloor\). A single row of infinite Fourier support in this class forces \(|B_r(x)|\gtrsim r^{d+1}\) for every large radius.
