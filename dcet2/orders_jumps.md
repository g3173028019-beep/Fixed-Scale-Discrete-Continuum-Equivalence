# O12. All symmetric torus jump perturbations with a nondegenerate Gaussian part

The sharp Fourier threshold survives much larger perturbations than the bounded case of [O11](orders_rough.md). The proof uses first-coordinate shifts in finite return prefixes, a fixed set of small loops repeated different numbers of times, and one long loop to distinguish widely separated clusters. It requires no asymptotic condition on any individual nearest-neighbor second difference.

## 1. Result

Let \(A=A^{\mathsf T}>0\) and let \(\nu\) be any symmetric nonnegative Borel measure on the punctured torus, finite away from zero and satisfying \(\int |y|^2\,d\nu(y)<\infty\) in principal angle coordinates. On \(\mathbb T^d\), \(d\ge1\), take
\[
 K_t\chi_p=e^{-t\lambda(p)}\chi_p,\qquad
 \lambda(p)=p^{\mathsf T}Ap+b(p),\qquad
 b(p)=\int(1-\cos(p\cdot y))\,d\nu(y).                         \tag{O12.1}
\]
Use any complete finite cutoff containing both coordinate phases along every axis. Use all stationary word orders with nonempty gaps as before.

**Theorem O12.** At each positive time, and also for a common model on any fixed compact positive time interval, the least separated Euclidean dimension is exactly \(d+1\). The extra requirement of a uniform support-ball envelope \(C(1+r)^d L(1+r)\), for nondecreasing \(L\ge1\), is possible if and only if \(\sum_j L(2^j)^{-1}<\infty\). The upper comparison can use the full lattice, common positive stationary masses and commuting reversible positive semidefinite steps with the full cutoffs. In any comparison the actual uniform support-ball volumes \(V(r)\) satisfy \(\sum_{r\ge1} r^{d-1}/V(r)<\infty\). If some evaluation row has infinite Fourier support then at its own center \(|B_r(x)|\gtrsim r^{d+1}\) at every large radius.

These are statements about translation-invariant heat with a possibly nonlocal jump part. The Gaussian term is required to be positive definite. The proof includes arbitrary finite jump laws and infinite activity subject only to the stated second-moment integrability on the torus.

## 2. Positivity and the mixed-difference estimate

First truncate \(\nu\) away from zero. The corresponding jump motion is the convolution exponential of a finite symmetric measure, with total mass one, as in a compound Poisson process. Its convolution with the Gaussian heat has density bounded below by the minimum Gaussian density. Removing the truncation gives (O12.1) in every Fourier coefficient, and uniform convergence of the heat kernels on any compact positive interval by the Gaussian majorant. Thus these kernels are stochastic with the required positive minimum. This approximation establishes a property of the continuum kernels only. All discrete models below are exact at a single fixed spacing. The upper proof and the graph-envelope construction in [O8 §1](orders_counterexample.md) and [O9 §3](orders_return.md) apply directly.

The lower proof uses only the following condition on the perturbation. With sup norms on lattice points and \(\Delta_u b(p)=b(p+u)-b(p)\), put
\[
 M(r)=\sup_{p,\ u\ne0,\ \|h\|_\infty\le r}
                \frac{|\Delta_u\Delta_h b(p)|}{\|u\|_\infty}.
\]
Then
\[
                        M(r)<\infty,\qquad M(r)=o(r).           \tag{O12.2}
\]
Indeed the expression is at most \(C_d\int |y|\min(2,C_d r|y|)\,d\nu(y)\). After division by \(r\), dominated convergence applies with the integrable bound \(C_d'|y|^2\).

Fix \(t>0\). A letter acts by \(M_{\chi_j}K_t\), \(j\) zero or a signed coordinate. In a length-\(l\) return word the input frequency \(p\) passes through shifts \(q_0,\dots,q_l\), with \(q_0=q_l=0\) and increments of the indicated form. Divide its multiplier by \(e^{-tl\lambda(p)}\), so the logarithm becomes
\[
                B_q(p)=t\sum_{i=0}^{l-1}
                           [\lambda(p)-\lambda(p+q_i)].
\]
These logarithms add upon concatenation. For two loops of the same length the exact quadratic identity and (O12.2) give
\[
 \left|\Delta_u(B_q-B_{q'})(p)-
             2t(Au)\cdot\sum_{i=0}^{l-1}(q'_i-q_i)\right|
   \le t\|u\|_\infty\sum_{i=0}^{l-1} M(\|q_i-q'_i\|_\infty).
                                                               \tag{O12.3}
\]

## 3. Separating one cube in frequency

For each axis \(a\), use a loop of \(m\) negative steps followed by \(m\) positive ones. Its negative shift sum is \(m^2 e_a\). Denote its log function by \(F_a(p)\). Apply (O12.3) against the zero loop. For \(F=(F_a)_a\),
\[
 \|F(p+u)-F(p)-2t m^2 Au\|_\infty
                         \le 2t m M(m)\|u\|_\infty .
\]
Consequently for one sufficiently large fixed \(m\) there are \(\delta>0,\ C_1<\infty\) such that
\[
       10\delta\|u\|_\infty\le\|F(p+u)-F(p)\|_\infty
                                \le C_1\delta\|u\|_\infty.      \tag{O12.4}
\]
As \(m\) grows we can take \(\delta\) arbitrarily large with \(C_1\) fixed. We specify below how large it must be.

Fix \(k\ge1\). For a center \(p_i\) use \(u\in I_k=[-k,k]^d\cap\mathbb Z^d\) and set
\[
 y_i(u)=\frac{F(p_i+u)-F(p_i)}{\delta},\qquad
                     n_i(u)=\operatorname{round}(y_i(u)).
\]
These integer labels have mutual sup separation at least nine within a center. They all have sup norm at most \(Hk\) with \(H\) a fixed integer. For each column \(v\in I_k\) take \(Hk+n_i(v)_a\) copies of the small loop of coordinate \(a\), padding to \(2Hk\) copies with zero loops, independently on the \(d\) axes. All these prefixes have a common length \(4mdHk\).

At rows \(p_i+u\) the resulting matrix for columns of the same center, modulo positive row and column factors, is
\[
                        \big(e^{\delta y_i(u)\cdot n_i(v)}\big)_{u,v}.
\]
Multiply each column by \(e^{-\delta \|n_i(v)\|_2^2/2}\), then normalize the diagonal entries to one. A wrong entry is bounded by
\[
 \exp\!\left(-\frac{\delta}{2}\sum_a |D_a|(|D_a|-1)\right),
                          \qquad D=n_i(v)-n_i(u),
\]
since the rounding errors have modulus at most \(1/2\). Summing over the distinct \(D\)'s of sup norm at least nine gives a bound tending to zero as \(\delta\) grows. Choose \(m\) so this is at most \(1/2\). The normalized determinant has modulus at least \(2^{-|I_k|}\) by the row-sum bound on the eigenvalues of the off-diagonal matrix. The diagonal product is the largest permutation product. Thus the unscaled block determinant divided by its largest permutation product has this same lower bound. It is uniform in the center.

## 4. Simultaneous interpolation on up to \(k\) cubes

Suppose \(J\le k\) centers satisfy, for some common axis \(a\) and threshold \(G\),
\[
               (A(p_j-p_i))_a=\|A(p_j-p_i)\|_\infty\ge G
                                        \quad(j>i).              \tag{O12.5}
\]
Append one further loop to every prefix. For columns of center \(j\) use the same loop
\[
           q_s^{(j)}=-e_a\min(s,Bj,3Bk-s),
                  \qquad 0\le s\le 3Bk,
\]
with \(B\) a fixed integer chosen sufficiently large after \(m,H\). It affects the matched within-center block only by row factors. Put \(Z_j=B_{q^{(j)}}\). For \(h>l\) the negative shift difference is directed along \(a\), is at most \(B(h-l)\) per slot and equals \(B(h-l)\) on at least \(Bk\) slots. Thus (O12.3) gives
\[
 \Delta_u(Z_h-Z_l)(p)\ge
       2t B^2 k(h-l)(Au)_a-3t Bk\,M(B(h-l))\|u\|_\infty
                                                               \tag{O12.6}
\]
whenever \((Au)_a\ge0\).

Take \(u=(p_j+v')-(p_i+v)\), \(j>i,\ v,v'\in I_k\), and write \(D=\|A(p_j-p_i)\|_\infty\). Once \(G\ge C_A k\), (O12.5) gives \((Au)_a\ge D/2,\ \|u\|_\infty\le C'_A D\). The small-loop part of any difference of two column log functions has increment bounded in modulus by \(C_2 k D\) by (O12.4), since its coefficient vector has sup norm at most \(2Hk\). By (O12.2) and (O12.6) one may fix \(B\) so the combined increment, for any column of block \(h\) minus any column of block \(l\), is at least \(c k D\) for all \(h>l\). First ensure the error in (O12.6) is below half the leading lower bound uniformly over \(h-l\ge1\), then absorb the small-loop increment. Constants depend on the fixed time and dispersion, not \(J,k\).

As in [O8a](orders_counterexample.md), every permutation failing to match like-numbered blocks has an inversion involving distinct row blocks and distinct column blocks. Exchanging that inversion multiplies the product by at least \(e^{ckG}\) by the combined increment bound. The largest permutation product therefore matches blocks. After division by it, the determinant contribution from matching permutations is at least \(2^{-N}\) in modulus, \(N=J|I_k|\), by §3. The other permutations contribute at most \(N!e^{-ckG}\) in absolute sum. Choose \(G=G(k)\) large enough for all \(J\le k\) that the latter is smaller. This proves interpolation on these \(J\) complete cubes by prefixes of one common length \(C_3 k\).

## 5. Counting and the sharp threshold

For any evaluation row with sufficiently many Fourier frequencies one can select \(J=k\) such centers. Indeed greedily select points separated by \(G(k)\) in the norm \(\|A p\|_\infty\), then use the finite pair-color argument of O8a with the axis of maximal absolute difference. Sorting the points by that common coordinate gives (O12.5). At each fixed \(k\), how many points suffice depends only on the data and \(k\), since every ball of fixed radius in this norm contains uniformly boundedly many lattice points.

Interpolate the cardinal functions of the centers on the union of their cubes. Append the shifts \(w\in\{0,\ldots,k\}^d\) in a further \(dk\) steps, using units to pad. Testing the coefficient of \(p_j+v\) after the indicated shift tests input \(p_j+v-w\) within its cube. The resulting matrix on pairs of center and shift is diagonal with nonzero diagonal because every heat multiplier is positive. Thus the support graph satisfies
\[
                          |B_{(C_3+d)k}(x)|\ge k(k+1)^d
\]
whenever the selection was possible at row \(x\). An infinite row gives this at every \(k\), and unbounded row cardinalities give the same lower bound for \(V\). If row supports instead have a common finite bound, recover the constant by spectral interpolation on each row in boundedly many steps. The common subspaces of [O9](orders_return.md) then have dimension at least order \(r^d\). Either case proves the uniform-volume summability, hence the envelope obstruction and exclusion through dimension \(d\). This proves O12. \(\square\)

The lower argument in fact only requires (O12.2), a simple stationary multiplier, strictly positive Fourier multipliers and the indicated observed phases. The rest of the semigroup assumptions provide the matching upper construction.
