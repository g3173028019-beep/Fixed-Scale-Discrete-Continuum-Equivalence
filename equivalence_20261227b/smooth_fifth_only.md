# A sole equal-gap fifth sequence at arbitrary volume

The [geodesic covering theorem](smooth_rigidity.md) admits a version with **no fourth-order data** even without a numerical spectral gap. The extra hypothesis is on the geodesic dynamics of the source. A sign constraint on the resonant matrix errors replaces the vanishing missing-rank estimate used at minimum volume in [Theorem 9 of the December 26 analysis](../reconstruction_20261226/curved_scalar.md).

Assume \(d\ge4\) and the generic source conditions there and in [Lemma JJ](smooth_rigidity.md). The real unit probes \(f,g\) are first positive eigenfunctions, with the target first level simple. Assume \(\int g^3\,d\mu_Y\ne0\) or prior agreement of the first eigenvalues. Compare only the equal-gap fifth sequence at any unbounded subset of positive integer multiples of the fixed heat step.

**Theorem J5.** Suppose the geodesic flow of \(X\) is weakly mixing for \(m_X\). If \(D=d\) and the target geodesic flow is ergodic for \(m_Y\), the scalar probability laws agree, the exact multiplier compression (J1) holds and all three conclusions of Theorem JR hold. In particular with either flow Anosov the single fifth sequence is equivalent to the existence of the marked Riemannian covering. Neither a fourth-order nor a sixth-order correlation is required. The same conclusions hold, including \(D=d\), in the presence of one visible limit \(\nu=m_Y\) instead of those two target hypotheses.

These hypotheses on the **source** are compatible with genericity, for instance within a nonempty open set of strictly negatively curved metrics on a fixed manifold with \(d\ge4\). Their geodesic flows are Bernoulli and hence weakly mixing, as recalled in [Wilkinson's introduction](https://www.math.uchicago.edu/~wilkinso/papers/geostable.pdf#page=3). No generic claim about weak mixing in the space of all metrics is needed.

## Errors with one sign

Use the conclusion of [Theorem 7 of the December 26 analysis](../reconstruction_20261226/curved_scalar.md), including its irreducible-shift proof. The first energy \(\lambda\), cubic \(\gamma\ne0\) and all projection weights \(w_a=\|P_a f^2\|^2=\|P'_a g^2\|^2\) at the source levels agree. Use the orthonormal source basis \(\varphi_a=P_a f^2/\sqrt{w_a}\), with the indicated signs. The isometry \(U\varphi_a=P'_a g^2/\sqrt{w_a}\) intertwines the Laplacians. All extra active shifts on the target are sums of at least two positive source shifts \(a-\lambda\).

Put \(C=U^* M_g U-M_f\). The entries with indices \(0,\lambda\) vanish by the first-level and constant identities. For \(a,b>\lambda\) one has the exact formula
\[
 C_{ab}=-\frac{2\gamma}{(2-\mathbf 1_{a=b})\sqrt{w_a w_b}}\,
                              \|P'_{a+b-\lambda}g^2\|^2 .       \tag{S1}
\]
Indeed at the sum of shifts \((a-\lambda)+(b-\lambda)\) any other pair of positive source shifts is excluded by pair-sum uniqueness. A sum of \(k\ge3\) positive source shifts would require
\[
               a+b+(k-2)\lambda=\sum_{i=1}^k c_i,\qquad c_i>\lambda,
\]
excluded by the source nonresonance lemma since the left side uses at most three distinct positive levels. The indicated sum of two shifts is not a single positive source shift either. Thus the only possible extra contribution pairs the zero shift with the extra target level \(a+b-\lambda\), in both orders, giving \(2\gamma\|P'_{a+b-\lambda}g^2\|^2\). Dividing by the multiplicity of the pair and its normalizing weights gives (S1). In particular every entry has the same weak sign. For any finite index block \(I\),
\[
               \sum_{a,b\in I}|C_{ab}|
                 =\left|\left\langle\sum_{a\in I}\varphi_a,\,
                                C\sum_{a\in I}\varphi_a\right\rangle\right|
                 \le |I|\|C\| .                                \tag{S2}
\]
This estimate does not count target levels. It remains useful when \(D>d\).

## Diffuse rows of a centered observable

For any classical order-zero source operator \(B\) with principal symbol \(b\) of Liouville mean zero, write \(B_{ij}=\langle\varphi_i,B\varphi_j\rangle\) in an energy-ordered eigenbasis, with frequencies \(\omega_i\). Under weak mixing,
\[
             \lim_{N\to\infty}\frac1N\sum_{j\le N}
                      \sup_i |B_{ij}|^4=0,                     \tag{S3}
\]
where it suffices to use the spectral cutoffs of [Theorem J](smooth_joining.md).

For a direct proof let \(W_t=e^{it\sqrt{\Delta_X}}\). For each fixed \(t\) the quantity
\[
    u_j(t)=\sum_i |B_{ij}|^2 e^{it(\omega_i-\omega_j)}
           =\langle\varphi_j,B^* W_t B W_{-t}\varphi_j\rangle
\]
has mean-square limit \(c(t)=\int\overline b(b\circ\Phi_X^t)\,dm_X\) over the eigenvectors. This is diagonal quantum ergodicity for the order-zero operator in the display, from Egorov and ergodicity. Explicitly, subtract the symbol mean from the operator and average its conjugates by \(W_s\) over \(0\le s\le L\). The diagonal entries do not change. Cauchy–Schwarz and the local Weyl law bound the limsup of their averaged squared magnitudes by the squared \(L^2(m_X)\)-norm of the time-averaged centered symbol. The mean ergodic theorem makes this tend to zero as \(L\) grows.

For every \(T>0\), the triangular time weight \(T^{-1}(1-|t|/T)_+\) has nonnegative Fourier transform and integral one, being the autocorrelation of \(T^{-1}{\bf1}_{[0,T]}\). Hence
\[
   \sup_i|B_{ij}|^4\le\sum_i|B_{ij}|^4
             \le \frac1T\int_{-T}^{T}(1-|t|/T)|u_j(t)|^2\,dt .
\]
All series here are absolutely summable and \(|u_j(t)|\le\|B\|^2\). Average over \(j\), take the limit at fixed \(T\) by dominated convergence, and then use weak mixing, which gives vanishing Cesàro mean of \(|c(t)|^2\). This proves (S3).

By (S2)–(S3),
\[
              N^{-1}\operatorname{Tr}(\Pi C\Pi B)\longrightarrow0
                          \quad\text{for centered }b.           \tag{S4}
\]
In fact columns with \(\sup_i |B_{ij}|>\epsilon\) are \(o(N)\), each contributing at most \(\|B\|\|C\|\) in absolute value by Cauchy–Schwarz. On all other columns use \(\epsilon\) times the sum in (S2). This argument controls the mixed trace without asserting \(\|C\Pi\|_{\rm HS}=o(\sqrt N)\).

## Recovering the conditional mean

Repeat (J4) of [Theorem J](smooth_joining.md). Its state construction, invariance and marginal assertions require only the spectral intertwiner. In the calculation with \(M_g\), (S4) gives the original answer for every centered test symbol. The undetermined constant is fixed by the second marginal. Thus
\[
         \mathbf E_\rho[g_t(w)\mid z]=f_t(z)+b_0,\qquad
                              b_0=\int g_0\,d\nu .              \tag{S5}
\]
In particular (J6)–(J7) remain valid since time differentiation removes \(b_0\). Under \(\nu=m_Y\), automatic if \(D=d\) and the target flow is ergodic, \(b_0=0\) and the two scalar variances agree. Thus \(g_t(w)=f_t(z)\) on the support for all times. At zero time the Liouville marginals imply equality of the scalar laws in probability volume. In particular the fourth moments agree. By Parseval all extra target levels in the expansion of \(g^2\) now have zero mass since the common levels already account for \(\|f^2\|_2^2=\|g^2\|_2^2\). Formula (S1) gives \(C=0\) exactly. Theorem JR applies with its original compression hypothesis. This proves Theorem J5. \(\square\)

For any visible limit, [the entropy argument](smooth_entropy.md) also holds with \(G\) centered by \(b_0\) in each component, and \(\ell\) replaced by \(\mathrm{Var}_\nu(g_0)-1\). This last quantity is the mean conditional variance in (S5). The comparison alone has not established equality of the fourth-order observations in every target class.
