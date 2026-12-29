# O9. A common subspace in local spans forces summable excess growth

This result is independent of the construction of [O7](orders_growth.md). It concerns all-order lower bounds in a general Hilbert-space record, including cases where the heat dispersion gives no quadratic Fourier interpolation. It extends the nested defect argument of [SE1](../equivalence_20261227b/review_sheet.md) to all polynomial exponents and yields the full summability obstruction.

## 1. A dimension count on every graph

Give a graph \(X\) any assignment of vectors \(h_x\) in a common vector space. Write \(E(A)=\operatorname{span}\{h_x:x\in A\}\) and \(V(r)=\sup_x |B_r(x)|\). Use unit edges, and the convention \(1/\infty=0\).

**Lemma O9.** Suppose that for every sufficiently large integer \(r\) there is a common subspace \(W_r\subset E(B_r(x))\) for **all** \(x\), with \(\dim W_r\ge c r^\alpha\), \(\alpha>0\). Then
\[
                     \sum_{r=1}^\infty \frac{r^{\alpha-1}}{V(r)}
                                    <\infty .                    \tag{O9.1}
\]
In particular a uniform upper bound \(C(1+r)^\alpha L(1+r)\) with finite nondecreasing \(L\ge1\) requires \(\sum_j1/L(2^j)<\infty\).

Assume the uniform volumes are finite, since otherwise the conclusion is immediate. Put \(s_i=8^i\). Start with \(X_0=X\). For \(i\ge1\) take a maximal subset \(X_i\subset X_{i-1}\) at mutual distances at least \(s_i\). Every point in \(X_{i-1}\) has a nearest parent in \(X_i\) at distance at most \(s_i\). Assign one, keeping points of \(X_i\) fixed. Let \(Q_i(z)\) be the set of original vertices with ancestor \(z\in X_i\). These sets partition the graph at each level and are nested by ancestry. They satisfy
\[
                   B_{\lfloor s_i/4\rfloor}(z)
                          \subset Q_i(z)\subset B_{2s_i}(z).
\]
Indeed a point in the first ball has an ancestor at level \(i-1\) at distance at most \(\sum_{l<i}s_l<s_i/7\) from it. This ancestor is strictly closer to \(z\) than to any other member of \(X_i\). The second inclusion follows by summing the full path lengths.

Fix one top cube \(Q=Q_k(z)\) and let \(A_i\) count its level-\(i\) descendants. Then \(A_k=1,\ A_i\ge |Q|/V(2s_i)\). For a finite set define \(D(S)=|S|-\dim E(S)\). Whenever one parent merges \(l\) children whose spans contain a common \(b\)-dimensional space, its defect exceeds or equals the sum of their defects plus \((l-1)b\), by quotienting by the common space. For a fixed large \(i_0\) and all \(k>i_0\),
\[
 |Q|\ge D(Q)\ge c'\sum_{i=i_0}^{k-1}s_i^\alpha(A_i-A_{i+1})
       \ge c'\left((1-8^{-\alpha})
          \sum_{i=i_0+1}^{k-1}s_i^\alpha A_i-s_{k-1}^\alpha\right).
\]
The top cube satisfies \(|Q|\ge c's_k^\alpha\) by the same common-subspace hypothesis. Divide by \(|Q|\) and use the bound on \(A_i\). The partial sums of \(\sum s_i^\alpha/V(2s_i)\) are bounded uniformly in \(k\). Grouping the integers into intervals \([2s_i,2s_{i+1})\) proves (O9.1). The envelope statement follows by the dyadic integral comparison. \(\square\)

## 2. A word condition

Suppose an all-order comparison gives evaluation rows \(h_x\) with \(\langle h_x,1\rangle=1\) and every forward letter \(M_b K\) carries a row into its neighboring span. As usual one includes conjugate letters after complexification. If the rank-one projection onto the unit lies in the span of words through a fixed length \(l\), every radius-\(l\) span contains \(1\). More generally this conclusion alone suffices, even if the expression for the unit depends on \(x\). If the word orbit of \(1\) through length \(r\) has dimension \(\gtrsim r^\alpha\), propagation gives O9 with a loss of the fixed radius \(l\). A uniform finite bound on the number of spectral levels in each row also puts \(1\) in the local spans by single-step polynomial interpolation whenever stationarity is simple.

## 3. The exact threshold for the product Poisson semigroup

On the \(d\)-torus take
\[
                  K_t\chi_p=e^{-t\sum_a b_a |p_a|}\chi_p,
                       \qquad b_a>0 .
\]
Use any complete finite band containing the two coordinate phases for each \(a\). Then the least separated dimension at all orders is exactly **\(d+1\)** at any prescribed \(t>0\), also for one common model on any compact positive interval. If a graph envelope \(C(1+r)^d L(1+r)\) with \(L\) nondecreasing and finite is prescribed, an additional necessary and sufficient condition is \(\sum_j 1/L(2^j)<\infty\). The conclusions concern nonempty mixed waiting times. The generator here is nonlocal.

Indeed put \(q_a=e^{-t b_a}\), \(S_a=M_{\chi_{e_a}}\). The forward algebra includes
\[
        S_a^{-1}K_t S_a K_t+S_aK_t S_a^{-1}K_t
                          -(q_a+q_a^{-1})K_t^2
          =(q_a-q_a^{-1})\mathbf 1_{p_a=0}K_t^2.              \tag{O9.2}
\]
For \(p_a\ne0\) the ratios of the two neighbor multipliers to the present one are \(q_a,q_a^{-1}\) in either order. At zero both are \(q_a\). The product over the \(d\) axes is a nonzero multiple of the stationary projection. The forward orbit of the unit includes every \(\chi_p\) with \(\|p\|_1\le r\) through length \(r\). Thus the lemma gives necessity of summability and excludes all placements through dimension \(d\) by packing.

For sufficiency use the bounded-change labels of [O8 §1](orders_counterexample.md). The continuum kernels here are products of the strictly positive Poisson factors \((1-q_a^2)/(1-2q_a\cos x_a+q_a^2)\). They have positive lower bounds and absolutely summable Fourier expansions uniformly on compact positive time intervals. As in O8 §1 these are precisely the kernel inputs to [the one-extra-dimension construction D](../dimensions_20261227/duality_max.md). If the additional graph envelope is required, use its spatial replacements [E](../dimensions_20261227/duality_max_growth.md) and [F](../dimensions_20261227/duality_max_embedding.md). Their labelwise conditional probability equations use the same Fourier basis and weights and require only the same positivity and tail estimates.

The same proof works for separable even dispersions \(\sum_a g_a(p_a)\) with \(g_a(0)=0,\ g_a(n)>0\) for nonzero \(n\), each eventually \(b_a|n|+c_a\), provided the heat kernels are strictly positive. Each left side of (O9.2) is then supported on a bounded slab in its coordinate and is nonzero at zero since \(2e^{-t g_a(1)}<q_a+q_a^{-1}\). Their product has finite spectral support and nonzero stationary value. Multiply by a polynomial in \(K_t\) to remove the remaining nonstationary levels.

## 4. Sharp envelopes also for the perturbations of O8

The exact envelope criterion of §3 holds for both [O8 and O8a](orders_counterexample.md), including the second-difference version, and the actual uniform volumes of **any** such comparison obey (O9.1) with \(\alpha=d\). If \(V(r)\gtrsim r^{d+1}\) eventually, (O9.1) follows directly. Otherwise take arbitrarily large radii with \(V(r)=o(r^{d+1})\), and set \(k=\lfloor(r-1)/(9d)\rfloor\). The return-word tests of O8 §§4–6 use at most \(9dk+1\) steps and give \(J(k+1)^d\) independent columns if the specified configuration exists. Take \(J=\lfloor k/(2b)\rfloor\) with \(b=10(d+1)\). At one sufficiently large such \(r\) every row must avoid that configuration. The fixed test's thresholds and the finite packing or Ramsey argument give a uniform finite bound on row Fourier support, however large. Thus §2 applies. Sufficiency with the envelope is the same substitution of E and F as in §3.

For ordinary quadratic dispersions the envelope was already known by the different incidence argument of [Q](../dimensions_20261227/duality_max_quotients.md). The return-projection method needs neither diagonal interpolation nor a bound on individual row Fourier support once the common local subspaces have been found.
