# Simultaneous separation by variation of spectral sums

Use exactly the law of [NO §3](next_octaves.md). The fixed background is perturbed by independent uniform volume elements of the real even round polynomial balls of degree at most \(B^2\), radius \(e^{-8\log^2 B}\), for dyadic \(B\ge B_0\). Radius refers to \(L^2(d\sigma)\) for round probability measure. The support has uniformly positive lower and finite upper density bounds and every fixed smooth norm bounded. Exact collisions have probability zero by NO. The following proof controls small nonzero spacings.

**Theorem LSQ.** Almost surely at every sufficiently large dyadic \(B\), every two distinct even eigenlines with energies in \([0,10B^2]\) have energies differing by at least
\[
                              \exp(-41\log^2 B).                  \tag{LSQ1}
\]
The upper multiplier 10 can be replaced by any fixed finite constant.

## 1. A compact pencil including the constant constraint

On the orthogonal complement of the round constant in the even space put \(A=L_0^{-1/2}\) for the nonnegative round Laplacian, extended by zero on constants. Write \(\bar v=\int v\,d\sigma\). Consider
\[
            K_\rho=A\left(M_\rho-
                         \frac{|\rho\rangle\langle\rho|}{\bar\rho}
                         \right) A .
\]
This is compact, positive and injective on the complement. Its positive eigenvalues \(\kappa_j\) in decreasing order equal \(1/\lambda_j\) for the positive even energies of \(L_0 v=\lambda\rho v\). Indeed for a unit eigenvector \(u_j\) put \(v_j=A u_j-\overline{\rho A u_j}/\bar\rho\). Then \(L_0 v_j=\kappa_j^{-1}\rho v_j\), with converse by applying \(L_0^{1/2}\). These \(v_j\) are orthonormal for gradient energy and \(\int\rho v_i v_j\,d\sigma=\delta_{ij}\kappa_i\). Differentiating gives
\[
        \langle u_i,K_\rho'[h]u_j\rangle=\int h v_i v_j\,d\sigma .
\]
Along any round unit polynomial direction of degree at most \(B^4\), the first and second derivatives in operator norm are bounded by a fixed polynomial in \(B\) throughout the admissible segment. This follows from the polynomial supremum estimate and \(\bar\rho\) bounded away from zero.

By comparison with the round Rayleigh quotients all indices of interest are \(\le C_1 B^2\), and conversely for indices through \(C_1B^2+2\) the energies are \(O(B^2)\). Hence \(cB^{-2}\le\kappa_j\le C_2\). For neighboring indices on the simple locus take \(v=v_j,w=v_{j+1}\). Then
\[
       \|v^2-w^2\|_2^2+4\|v w\|_2^2=\|v^2+w^2\|_2^2\gtrsim B^{-4}.
\]
The two functions on the left are even. We can replace each by its projection through degree \(B^4\), with norm errors \(o(B^{-2})\). Indeed \(\|v\|_{H^s}+\|w\|_{H^s}\le C_s B^s\) for each fixed integer \(s\ge2\) by the equations. The \(H^4\) product bound costs \(O(B^8)\), and projecting the tail to \(L^2\) gains \(B^{-16}\). Thus in a fixed round orthonormal basis of the even polynomials through degree \(B^4\) some direction \(h\) satisfies
\[
   |\partial_h(\kappa_j-\kappa_{j+1})|\ge B^{-C_3}
       \quad\text{or}\quad
                    |\langle u_j,K_\rho'[h]u_{j+1}\rangle|
                                                \ge B^{-C_3} .   \tag{LSQ2}
\]
There are \(O(B^8)\) fixed directions, all contained in the random block at scale \(B^2\).

## 2. A line estimate for both alternatives

Condition on all other blocks and integrate along lines in one direction \(h\) in that block. Write \(F_l=\sum_{i\le l}\kappa_i\), with \(F_0=0\). It is the supremum of \(\operatorname{tr}(QK_\rho)\) over rank-\(l\) orthogonal projections \(Q\), by expanding in an eigenbasis with weights between zero and one summing to \(l\). Thus \(F_l\) is uniformly Lipschitz with polynomial bound and \(F_l+C B^{C_4} t^2\) is convex along the line with parameter \(t\) for \(l\le C_1B^2+2\). Their first derivatives have polynomial total variation on each admissible segment of length at most two by monotonicity of the corrected derivative, including jumps at collisions. On almost every line the exact collision set has length zero by NO and Fubini.

On the locus simple through the required indices,
\[
 F_j''=\operatorname{tr}(Q_j K_\rho'')+
       2\sum_{i\le j<k}
          \frac{|\langle u_i,K_\rho'[h]u_k\rangle|^2}
                           {\kappa_i-\kappa_k},                 \tag{LSQ3}
\]
where \(Q_j\) projects onto the first \(j\) eigenvectors. Differentiate the normalized eigenvector equations, project off each line and sum. Pairs within the prefix cancel. The tail converges by the gap at the cut and the finite number of inputs. All remaining terms have the same sign. The integral over the simple locus of the displayed sum is polynomially bounded by the second derivative measure of the corrected convex function.

Put \(d=\kappa_j-\kappa_{j+1}\). The off-diagonal alternative in (LSQ2) together with \(0<d<\delta\) thus occupies length \(O(B^{C_5}\delta)\). For the other alternative use \(d=2F_j-F_{j-1}-F_{j+1}\). The derivative \(d'\) has polynomially bounded variation and supremum. Integration by parts against \(\min(d,\delta)\) gives
\[
       \int_{\{0<d<\delta\}} |d'|^2\,dt
                  \le \delta(2\|d'\|_\infty+\operatorname{Var}(d')) .
\]
Use the almost everywhere derivative of the clipped Lipschitz function and a bounded-variation representative of \(d'\). Thus the diagonal alternative also occupies length \(O(B^{C_6}\delta)\). No control on the number of avoided crossings is needed.

Integrate over the parallel lines as in NO §3. The volume ratio costs at most \(C B^4 e^{32\log^2 B}\) times the length bound, since the dimension is \(O(B^8)\) and the radius is \(e^{-8\log^2(B^2)}\). Summing over the polynomially many directions and neighboring indices gives a summable estimate over dyadic scales for \(\delta=e^{-40\log^2 B}\). The zero level is simple and uniformly separated. For the positive energies \( |\lambda_i-\lambda_j|=|\kappa_i-\kappa_j|/(\kappa_i\kappa_j)\). The denominators are bounded above. Increasing 40 to 41 absorbs constants and proves LSQ. \(\square\)

A smaller perturbation space would suffice. As pointed out in an independent calculation, put \(w_0=v^2+w^2\). Pair the Laplacian of \(w_0\) with \(w_0\), using positivity of the Laplacian, to get
\[
 \int w_0(|\nabla v|^2+|\nabla w|^2)\,d\sigma\le C B^2\|w_0\|_2^2 .
\]
The sum of squared gradient norms of \(v^2-w^2\) and \(2vw\) equals four times the integrand pointwise. Consequently a degree cut \(C'B\) with \(C'\) large already captures half the squared norm. We retain the less sharp cut above to make the common probability law explicit.
