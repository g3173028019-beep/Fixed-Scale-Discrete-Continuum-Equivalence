# The minimum mark entropy at a given late time

Let \(t>0\) and \(\rho=e^{-t}\) on the square four-torus, with periods \(2\pi\). Measure the entropy rate of the **actual eight-component mark process**, in nats per step. Let \(h_{\min}(t)\) be its infimum over all exact all-order comparisons at that time. The microscopic spacing may be fixed at any prescribed positive value.

**Theorem 7.** As \(t\) grows,
\[
            h_{\min}(t)\asymp t e^{-t}.
\]
The same two-sided order holds with exactly 42 observed joint values, five placement coordinates and positive semidefinite reversible steps. The proof below gives elementary bounds \(1/4\) and \(8\). The [alternating-mode argument](alternation.md) and [angular construction](entropy-extension.md) sharpen the unrestricted coefficient to \(\sqrt7\) and the positive semidefinite coefficient to \(8/(\sqrt{11}-1)\). The optimal coefficient with exactly 42 joint values lies in the [narrower range proved separately](entropy42.md).

## 1. A fixed-time lower bound

Let \(Z\) be the transported complex character \(e^{ix_1}\), \(V=|Z|\). Its mean square is one. From [the quadratic propagation identity](alphabet-lower-review.md),
\[
              PZ=\rho Z,\qquad PV^2=1 .
\]
These identities use the eigenmode and propagated pair, so the argument applies to any observed unit-modulus mode with this property. Reversibility gives
\[
     \mathbb EV=\langle V,PV^2\rangle
       =\langle PV,V^2\rangle\ge\rho\,\mathbb E V^3.
\]
Cauchy gives \((\mathbb E V)(\mathbb E V^3)\ge(\mathbb E V^2)^2=1\), hence
\[
                         \mathbb E V\ge\sqrt\rho.                 \tag{15}
\]
This prevents the variance being carried entirely by arbitrarily rare outcomes at a fixed step. Each row also satisfies \(V(x)\le1/\rho\) by Jensen.

In the conditional law of the next \(Z\) from \(x\), select a most probable value and let \(\delta_x\) be the probability of all other values. The absolute mean contribution of these other values is at most \(\sqrt{\delta_x}\) by \(PV^2=1\). The modulus of the main contribution is at most \(\rho V(x)+\sqrt{\delta_x}\), by the triangle inequality. Averaging both contributions gives
\[
                  \mathbb E\sqrt{\delta_x}\ge
                     a_\rho:=\frac{(1-\rho)\sqrt\rho}{2}.          \tag{16}
\]
Conditioning the future mark on the current hidden site lower bounds the entropy rate by the mean of the conditional row entropies \(H_x\) of \(Z\). This assertion also follows first for finite partitions and then by increasing partitions, so the lower bound permits an infinite alphabet.

For any such row, \(H_x\ge-\delta_x\log\delta_x\) by combining all but its largest atom. Also \(H_x\ge-\log(1-\delta_x)\ge\delta_x\) by the largest atom bound. With \(u=\sqrt{\delta_x}\), the function \(G(u)=u^2(3-2\log u)\), \(G(0)=0\), is increasing and convex on \([0,1]\). Therefore \(4H_x\ge G(u)\) gives
\[
                h\ \ge\ \tfrac14 a_\rho^2(3-2\log a_\rho)>0 .     \tag{17}
\]
For the sharper leading constant use \(F(u)=-2u^2\log u\) near zero. It is convex on \([0,e^{-3/2}]\). Its tangent at \(a_\rho\) has positive slope for small \(\rho\) and is below \(H_x\) on that interval. On the rest of \([0,1]\), \(H_x\ge u^2\ge e^{-3}\) and the supremum of the tangent tends to zero. Taking expectations and using (16) gives \(h\ge F(a_\rho)\) for sufficiently late times. This is \((1/4+o(1))\,t e^{-t}\).

## 2. Matching upper order with the minimal alphabet

Use [the 42-value construction](torus42.md), fixing its signed witness, node law and slot constants. In (14) the functions \(b(U)\) have a uniform bound independent of the shell radius \(R\), so the auxiliary outcomes have size \(O(\sqrt R)\). Choose
\[
              R=c\,\rho^{-1/2},\qquad 0<c<1/\sqrt8 .
\]
This choice is made once for a target time \(t\). For larger times the same outcomes can be retained. We specify a positive semidefinite variant of [F §§3–5](../dcet2/lead_frame.md) to avoid losing a factor of two in the time exponent.

Use the initial witness time \(s>0\), \(u=t/s\), \(\beta=e^{-s}\). The next energy above the band is two. In F6 take \(\sigma=e^{-\gamma s}\) with \(3/2<\gamma<2\), choosing the intermediate cutoff \(\sigma_0\) between \(e^{-2s}\) and \(\sigma\). In the high channel use
\[
        \mathcal I(S'_{u/2})^2\mathcal I^*
\]
in place of \(\mathcal I S'_u\mathcal I^*\). This matrix is positive semidefinite. Its three required actions on \(J,D_pJ,C_{pi}^*\alpha\) before the slot isometry follow by applying F6 twice, since after the first action the range on these inputs is in \(QH\). Its norm is \(O(\sigma^u)\). By the entrywise bounds of F6 and the two slot maps, it is dominated between cells by
\(C\sigma^u\sum_{j=0}^{6l}B^j\) in the notation of F. Indeed a bounded number of powers multiply and their degrees add. Replace \(3l\) by \(6l\) in the positive averaging term of \(B_u\) and in the minimum allowed \(k_u\). Its centered norm bound \(\beta^u/4\) still holds. The conditional means and the eight low channels \(B_u,\rho B_u\) are positive semidefinite because \(B\) is positive semidefinite. All complementary eigenvalues are strictly below \(\rho\) for large \(u\). Thus the whole assembled transition can be used at time \(t\) itself.

For entrywise positivity, the relative low correction has magnitude at most \(8\rho R^2=8c^2<1\). The high correction divided by the mean entry is bounded by
\[
         C R\,\frac{\sigma^u}{\beta^u}
                    =O(\rho^{\gamma-3/2})=o(1),
\]
with zero entries where the mean vanishes. Every within-cell pair still communicates. The exact propagation and compression calculations use precisely the same conditional moments. Fixed separation is preserved. The jump bound is finite at each prescribed step, with no uniformity required as \(t\) grows.

The stationary alphabet probabilities are \(1-p\) at zero and \(p\nu_*\) on the shell, with \(p=\rho/c^2\). Hence
\[
         h\le H_{\rm bin}(p)+pH(\nu_*)
              =(c^{-2}+o(1))\,t e^{-t}.
\]
Taking the infimum and then \(c\uparrow1/\sqrt8\) proves the upper coefficient bound. At every such time the support is the full 42-shift. In a fixed first-disagreement metric the dimension of typical histories can therefore be of order \(t e^{-t}\) even at maximal support entropy for this alphabet.
