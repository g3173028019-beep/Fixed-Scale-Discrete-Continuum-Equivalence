# RCp. Sharp spectral cost of a non-superexponential spatial tail

## 1. The exact scalar obstruction

Suppose \(P\) is a bounded self-adjoint operator of propagation at most an integer \(l\ge1\) on an infinite graph with finite balls. Site spaces may have finite dimension greater than one. Let \(u\) be a unit eigenvector at value \(z\in\mathbb R\), and let \(K=\sigma_{\mathrm{ess}}(P)\), a nonempty compact subset of the line. Define
\[
   \vartheta_o(u)=\limsup_{r\to\infty}
                  \|\mathbf1_{\{d(o,\cdot)>r\}}u\|^{1/r},
 \quad
   t_k(K,z)=\inf\{\|p\|_{C(K)}:\deg p\le k,\ p(z)=1\},
 \quad
   t(K,z)=\lim_{k\to\infty}t_k(K,z)^{1/k}.
\]
Multiplication of normalized polynomials gives submultiplicativity, so the last limit is the infimum over positive \(k\). The first quantity is independent of the center in a connected graph by the triangle inequality.

**Theorem RCp.** One has
\[
                     \vartheta_o(u)^l\le t(K,z).               \tag{RCp1}
\]
If \(z\notin K\), this implies
\[
         \operatorname{cap}(K)\ \ge\
                    \operatorname{dist}(z,K)\,\vartheta_o(u)^l. \tag{RCp2}
\]
The capacity here is the ordinary logarithmic capacity. For every nonempty compact \(K\subset[0,1)\) there is a positive semidefinite reversible birth-and-death transition on the entire half-line, with all edge probabilities strictly positive and a strictly positive stationary probability, whose essential spectrum is exactly \(K\) and
\[
                     \lim_{r\to\infty}
                   \|\mathbf1_{\{d>r\}}1\|_{L^2(\pi)}^{1/r}
                                    =t(K,1).                    \tag{RCp3}
\]
The chain has an upper spectral gap off constants. Self-loops are allowed, and the positions may be \(a\mathbb N_0\) for any fixed \(a>0\). Sharpness here concerns unrestricted reversible chains with a stationary vector. Exact agreement with a particular smooth band is an additional condition.

**Proof of necessity.** For any normalized polynomial \(p\) of degree \(\le k\), \(p(P)u=u\). Its propagation is \(\le lk\) and its essential norm is \(\|p\|_{C(K)}\), by self-adjoint functional calculus in the quotient by compact operators. Directly one may use the spectral theorem, discarding finitely many isolated eigenvalues outside any given neighborhood of \(K\). Repeat the exterior recurrence in [RE5](ranktwo_essential.md). For every \(\epsilon>0\), at all sufficiently large integers \(r\),
\[
        \|\mathbf1_{\{d>r\}}u\|\le
          (\|p\|_{C(K)}+\epsilon)
                 \|\mathbf1_{\{d>r-lk\}}u\| .
\]
Iteration and passage to \(r\)-th roots give \(\vartheta_o(u)^{lk}\le\|p\|_{C(K)}\). Taking the infimum and then the limit gives RCp1.

For capacity, take the monic polynomial \(F_k\) vanishing on a \(k\)-point Fekete set of \(K\) when \(K\) is infinite. By [Saff, Theorem 1.18](https://pages.cs.wisc.edu/~deboor/sat/papers/14/14.pdf#page=12), \(\|F_k\|_{C(K)}^{1/k}\to\operatorname{cap}(K)\). Since \(|F_k(z)|\ge\operatorname{dist}(z,K)^k\), the normalized test \(F_k/F_k(z)\) yields RCp2. For finite \(K\) use the polynomial with roots exactly \(K\) to see \(t(K,z)=0\) when \(z\notin K\). In particular positive exterior rate and \(z\notin K\) exclude a countable essential spectrum. A probability supported on a countable compact set has an atom and infinite logarithmic energy.

## 2. Sharpness by a reversible Jacobi matrix

Choose \(b<1\) larger than \(\max K\). Let \(\mu\) be a probability on \([0,b]\) with infinite support such that the set of accumulation points of its support is exactly \(K\). One may put mass at a sequence of distinct points outside \(K\) around each isolated point, and include a countable dense subset of \(K\) itself. For isolation sequences take the new points within \(2^{-j-k}\) of the \(j\)-th isolated point at the \(k\)-th choice, so no additional accumulation points arise. If \(K\) is infinite, also put a fixed positive fraction of \(\mu\) on the mixture, over \(k\ge1\), of uniform measures on \(k+1\) Fekete points of \(K\), with weights proportional to \((k+1)^{-2}\). This keeps the same accumulation set.

When \(K\) is infinite this choice gives, for every polynomial of degree at most \(k\),
\[
          \|p\|_{C(K)}\le C(k+1)^{5/2}\|p\|_{L^2(\mu)}.           \tag{RCp4}
\]
Indeed the fundamental interpolation polynomial of each Fekete point has modulus at most one on \(K\), by the maximizing property of the Vandermonde product. The least of the assigned masses on this list is \(\gtrsim(k+1)^{-3}\). Interpolate and sum the pointwise bounds.

Fix \(0<a_0<1\) and put \(\omega=a_0\delta_1+(1-a_0)\mu\). In the orthonormal polynomial basis \(p_j\) for \(L^2(\omega)\), with positive leading coefficients, multiplication by the coordinate is a self-adjoint tridiagonal matrix \(J\) with strictly positive off-diagonals, by degree and symmetry. The polynomials are dense by uniform approximation on the interval and restriction to the support. The diagonal entries are nonnegative because the support is nonnegative. The essential spectrum is precisely \(K\) by construction. The unit vector \(\mathbf1_{\{1\}}/\sqrt{a_0}\) is the top eigenvector with components \(v_j=\sqrt{a_0}p_j(1)>0\). To see positivity without using root separation, the \(j\)-by-\(j\) leading compression has top eigenvalue strictly below one. No nonzero polynomial can vanish on all of the infinite support of \(\mu\). Its characteristic polynomial equals the monic multiple of \(p_j\) by the tridiagonal recurrence. This proves the sign.

The matrix \(P_{ij}=J_{ij}v_j/v_i\) is reversible stochastic for \(\pi_i=v_i^2\). The symmetric conjugate is \(J\) and the top gap is at least \(1-b\). In this model
\[
 \|\mathbf1_{\{d>k\}}1\|_{L^2(\pi)}
          =\inf_{\deg p\le k}
                     \|\mathbf1_{\{1\}}/\sqrt{a_0}-p\|_{L^2(\omega)} .
\]
If \(|p(1)|<(2\sqrt{a_0})^{-1}\), the right-hand norm is at least \(1/2\). Otherwise, by RCp4 applied to \(p\), it is at least \(c(k+1)^{-5/2}t_k(K,1)\). Thus the lower limit of the \(k\)-th roots is at least \(t(K,1)\) for infinite \(K\). The upper limit is bounded by RCp1. If \(K\) is finite the upper bound is zero and no additional argument is needed. This proves RCp3. \(\square\)

For the interval \(K=[0,b]\) with \(0<b<1\), one gets the explicit bound and equality example
\[
                    t([0,b],1)=
                \frac{1-\sqrt{1-b}}{1+\sqrt{1-b}} .
\]
Indeed the optimal normalized polynomial is \(T_k(2x/b-1)/T_k(2/b-1)\). A strictly smaller norm forces the difference to have alternating signs at its \(k+1\) extreme points as well as vanish at 1, impossible in degree \(k\). The formula follows from the hyperbolic cosine expression. Similarly the essential interval \([-b,b]\) gives \(t([-b,b],1)=b/(1+\sqrt{1-b^2})\).

## 3. Consequences at the rank-two dimension threshold

In the cubic cases of [RE](ranktwo_essential.md), write \(\vartheta=\vartheta_o(1)\) for the stationary exterior rate. Then \(0<\vartheta<1\), by RE1 and the lazy stationary gap. The measured smooth step is compact on its reached range, and each step has an upper gap off constants by the complete cutoff. Consequently every listed step on the hidden space has **positive logarithmic capacity** of essential spectrum. In fact if its complementary upper cutoff is \(\beta_i=e^{-t_i\Lambda}\),
\[
                \operatorname{cap}
                 \big(\sigma_{\rm ess}(P_i|_{\mathcal H})\big)
                     \ge (1-\beta_i)\vartheta .                 \tag{RCp5}
\]
Indeed the measured step adds at most the isolated value zero to the union of the essential spectra. A single point cannot change logarithmic capacity, since every finite-energy probability gives it zero mass. Apply RCp2 to the whole transition. No positive-semidefiniteness assumption on the step is needed.

More generally, for every self-adjoint word polynomial \(W\) of degree at most \(l\ge1\), with scalar values \(w_0\) at the stationary tuple and \(w_1\) at the probe tuple of RE, write \(K=\sigma_{\rm ess}(W)\). Then
\[
 \operatorname{cap}(K)\ \ge\
     \max\{\operatorname{dist}(w_0,K)\vartheta^l,\
                \operatorname{dist}(w_1,K)\vartheta_o(g)^l\}.
\]
The capacity equals that of the hidden restriction since on the measured range the polynomial is a scalar plus a compact operator. If \(W\) has zero constant term and any one of \(w_0,w_1\) lies a positive distance from the union of zero and the hidden essential spectrum, the latter must carry positive logarithmic capacity. This is an obstruction to implementations with sparse hidden spectral sets, independent of the shrinking-box tests of [RH](ranktwo_hidden.md).
