# Every prescribed list of rational rank at least three in dimension four

## 1. Quantifiers and statement

**Theorem ML.** Fix an arbitrary finite list of positive heat times of rational rank \(r\ge3\). The least positive Euclidean dimension sufficient through five observations for *all* closed connected smooth four-dimensional targets with a complete nonconstant finite band is exactly \(r+2\). The lower bound already holds on a residual subset of a nonempty full open set of metrics on the four-torus, for the normalized first eigenfunction and the unit. On this subset every countable reversible comparison with a bounded probe satisfying the eigenprobe and gap hypotheses of [MA](lead_mixed.md) has
\[
                     \limsup_{D\to\infty}
                     \frac{|B_D(o)|}{D^{r+1}}=\infty
                                    \qquad\text{at every site }o .   \tag{ML1}
\]
An enlargement to a point-embedding finite complete band is allowed. The residual set in this assertion may depend on the list. Countably many prescribed lists can be handled on a common residual set in the same open neighborhood. In contrast, MA gives a near-logarithmic gain for a simultaneous class including almost every list. No Diophantine condition on the chosen times beyond their rational rank is used in ML.

The proof also gives (ML1) for \(d\ge4,\ r\ge3\), without a matching general upper bound in higher dimensions. The upper bound for \(d=4\) is [MD](mixed_device.md). The present argument treats the previously missing lists in the lower direction.

## 2. An elementary sparse sequence of dense sums

Choose three rationally independent elements \(t_0,t_1,t_2\) of the list. Put \(\alpha=t_1/t_0,\ \beta=t_2/t_0\). Denote distance to the nearest integer by \(\|\cdot\|_{\mathbb T}\) and let
\[
       \delta(H)=\min_{1\le h\le H}
             \max(\|h\alpha\|_{\mathbb T},\|h\beta\|_{\mathbb T}).
\]
We will only need
\[
                      \limsup_{H\to\infty}H\delta(H)=\infty.        \tag{ML2}
\]


To prove (ML2), let \(q_j\) be the successive positive denominators at which the minimum strictly improves. These tend to infinity by pigeonhole in the two-dimensional torus, and the errors tend to zero. Write \(v_j=(q_j,p_j,s_j)\) with nearest-integer choices in the last two positions. Consecutive \(v_j,v_{j+1}\) are linearly independent because the denominator increases and the error strictly decreases. If \(H\delta(H)\) were bounded, using \(H=q_{j+1}-1\) gives error at \(q_j\) at most \(C/q_{j+1}\). Subtracting the appropriate multiples of the first column in the three-row determinant gives
\[
   |\det(v_{j-1},v_j,v_{j+1})|
      \le 6 q_{j+1}
               \max(\|q_{j-1}\alpha\|_{\mathbb T},\|q_{j-1}\beta\|_{\mathbb T})
               \max(\|q_j\alpha\|_{\mathbb T},\|q_j\beta\|_{\mathbb T})
      \le 6 C^2/q_j .
\]
This integer is eventually zero. All sufficiently late vectors then lie in one fixed rational plane, since each consecutive pair spans a plane. Dividing by their first coordinates gives \((1,\alpha,\beta)\) in that plane, contradicting rational independence. This proves (ML2).

**Lemma ML3.** For integers \(H\ge10\) and \(M\) with \(M\delta(H)\) sufficiently large, the points
\[
             n_1\alpha+n_2\beta\bmod1,\qquad 0\le n_i\le2M
\]
come within \(C_0/H\) of every point of the unit circle \(\mathbb R/\mathbb Z\), with absolute constants.

We supply a Fourier proof to keep the dependence free of logarithmic factors. Let \(m=\lfloor H/3\rfloor\) and
\[
             K_m(x)=\left|\sum_{j=0}^{m-1} e^{2\pi i j x}\right|^4 .
\]
Uniformly for \(|x|\le1/2\), \(K_m(x)\le C\min(m^4,|x|^{-4})\). Also \(K_m(x)\ge c m^4\) for \(|x|\le1/(4m)\) by the sine formula. Thus \(\int K_m\asymp m^3\) and \(\int (1-\cos 2\pi x)K_m(x)\,dx\le C m\). For sufficiently large fixed \(B\), put
\[
             P_H(x)=(B/m^2-1+\cos 2\pi x)K_m(x).
\]
It is a real trigonometric polynomial of degree at most \(H\), nonpositive outside \(\|x\|_{\mathbb T}\le C_0/H\), with positive mean at least \(c_B m\) and every Fourier coefficient of magnitude at most \(C_B m\). This uses the \(L^1\) bound on the two terms separately.


Average \(P_H(n_1\alpha+n_2\beta-x)\) where each \(n_i\) is the sum of two independent uniform integers in \(\{0,\ldots,M-1\}\). At frequency \(h\) the averaging factor has modulus at most
\[
       \prod_{\xi=\alpha,\beta}\min(1,(2M\|h\xi\|_{\mathbb T})^{-2}).
\]
For \(h=0,1,\ldots,H\) the points \((h\alpha,h\beta)\) are \(\delta(H)\)-separated in the sup metric on the two-torus. Represent them in the centered square and divide each signed half-axis into consecutive bins of length \(\delta(H)/2\), intersecting with the square. Each product cell contains at most one point. For positive \(h\), at least one absolute bin index is positive by separation from zero. Summing the last display over \(h=1,\ldots,H\) costs at most
\[
              4\left[\left(1+
                      \sum_{k\ge1}(M k\delta(H))^{-2}\right)^2-1\right].
\]
This tends to zero as \(M\delta(H)\to\infty\), uniformly in \(H\). The same holds for negative frequencies by conjugation. The mean term therefore dominates at every \(x\). Strict positivity of the average implies the required point. \(\square\)

Consequently there is a constant \(C_t\) such that if \(T\) is sufficiently large and \(T\delta(H)\ge C_t\), nonnegative sums of the prescribed three times cover \([T,2T]\) to mesh \(C_t/H\). Indeed take \(M=\lfloor c_t T\rfloor\) small enough that the contribution of the last two times is at most \(T/2\), approximate the desired residue in units of \(t_0\) and then add a nonnegative integer multiple of \(t_0\). For interior target intervals the selected sums stay inside \([T,2T]\).


## 3. Working above the critical scale with a slowly widening range

Take unbounded \(H\) from (ML2), put \(Z=H\delta(H)\) and \(w=Z^{1/5}\). Pass to a subsequence along which \(w\to\infty\) strictly and set
\[
                R=\lfloor H^2/w^4\rfloor,\qquad
                \sqrt R\, w^{1/4}\le E\le\sqrt R\,w .             \tag{ML4}
\]
In particular \(R\to\infty\), since \(w\le H^{1/5}\). Use scales in a geometric progression of fixed large ratio as in MV. Their count is comparable to \(\log w\), with endpoint ratio \(w^{3/4}\). On every scale, for \(T=R/E\), we have uniformly
\[
             T\delta(H)\ \gtrsim\ Z/w^3=w^2,\qquad
             E/H\ \lesssim\ 1/w .
\]
The clock mesh is therefore \(o(1/(E(1+\log\log w)))\), as required by VT2 with inverse cost \(D_R=R(1+\log\log w)\). The minimum \(T\) tends to infinity. The number of candidate Fourier labels at each scale has ratio to \(R\) at least a constant times \(w^{1/2}\), since \(d\ge4\). Also \(E\le R^{3/4}\) for all sufficiently large scales, for example from \(w\le H^{1/5}\) and the definition of \(R\). Hence all fixed derivatives of the reference carriers retain polynomial bounds in \(R\).

Apply [MV](mixed_volume.md) with (ML4) instead of (V1) and \(H_R=\log\log w\), for large \(w\). We verify this adaptation since the excess in (ML2) need not exceed any fixed positive power of \(H\). In Section 3 of MV the expected close-pair bound uses \(M_E/R\to\infty\), which we have uniformly, and separations at a fixed fraction of \(E/R\). No power saving is needed. Within a common horizontal index the angular spacing is of order \(\sqrt E\), greater than the required spacing. The selected progression has \(\asymp\log w\) scales. Their block inverse bounds and the errors across blocks use only \(TE=R\) and the fixed large ratio. There are \(O(\log R)\) blocks, so those estimates hold unchanged. The common lower determinant has size at least \(\exp(-C R M)\) with \(M\asymp R\log w\). The field of Fourier carriers has every fixed derivative norm polynomially bounded before the small amplitude is applied. The splitting, first-variation and holomorphic transfer arguments of MV and VT1 thus retain \(M\) in the exponent throughout. The last shrinking interval loses the factor \(1+H_R\) there. The argument still produces \(\gtrsim R\log w\) good singular directions of size at least \(e^{-C D_R}\).


The growing output estimates (MA3) are unaffected, since they use only \(R\) and a smoothly converging sequence of first-simple Morse base metrics. They still hold on every one of the packet parameter values at which the determinant transfer is tested. The open dense unions can be taken along the fixed \(H\)-subsequence. Taking their intersection with the same square-cyclicity set gives a residual subset of \(\mathcal U\) for this list.

Finally the mesh bound established above is uniform over the selected scales, so VT3–VT4 give \(\ell\gtrsim R\log w\) orthonormal mean-zero input vectors from actual allowed mixed waits at cost \(\exp(C D_R)\). Take \(r\) rationally independent list elements for the row count, whether or not all of them were used in the three-time sums. At \(D=\lceil A D_R\rceil\), (MA8)–(MA9) again give
\[
         \frac{|B_{2D}(o)|}{D^{r+1}}
                        \gtrsim\frac{\log w}{1+\log\log w}
                                   \longrightarrow\infty .
\]
Indeed \(D,\ell\) are still polynomially bounded in \(R\), \(D\ge R\), and the omitted tails \(O(\exp(CD_R-R^2))\) are negligible. The exceptional-energy and variation estimates use the fixed rational rank only. This proves (ML1). Countably many fixed lists have a common residual intersection by Baire, choosing the same simple Morse neighborhood of the four-torus throughout. The thresholds for thickness and the selected sequences may vary with the lists. No part of the proof needs a continuum limit or identification of individual points. \(\square\)
