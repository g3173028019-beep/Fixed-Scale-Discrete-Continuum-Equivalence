# Nowhere analytic conformal density and a one-letter heat-range obstruction

Use the random even conformal sphere of [NO §3](next_octaves.md). Write \(g=\rho g_0\) with \(g_0\) the round metric, \(L=\rho^{-1}L_0\) the positive Laplacian, and \(K_\tau=e^{-\tau L}\). Write \(f_1,f_2,f_3\) for the three real first positive eigenfunctions, all odd under the antipodal map. The small ball can be taken as in [LC](last_coeff.md), sufficiently near the round metric in \(C^k\) for the fixed orders used in the first cluster.

**Theorem LAH.** With probability one the density \(\rho\) is real analytic on no nonempty open subset in the round analytic structure. For every such density and every \(\tau>0\),
\[
       \{u\in\operatorname{ran}K_\tau:
                  f_i u\in\operatorname{ran}K_\tau
                      \text{ for }i=1,2,3\}=\mathbb C\,1 .       \tag{LAH1}
\]
The conclusion holds for real vectors with real constants. In particular a nonzero odd vector cannot pass this test, and the only even vectors passing it are constants. For the near-round first triple the conclusion already holds for **any one** of the three letters. The full heat range is used, not a range restricted to the finite observed band. The metric can be chosen on the same probability-one event as the spacing and visibility conclusions of [LSQ](last_spacing.md) and LC.

The deterministic part applies simultaneously to all positive times. The times of the two range memberships can even differ, since each vector lies in the heat range at their positive minimum.

## 1. High derivatives on round great circles

Fix a countable dense set of points \(p\) of the sphere and one round unit tangent vector \(e\) at each such point. Write \(c_p(t)=p\cos t+e\sin t\) in \(\mathbb R^3\). For dyadic \(B\ge2\) consider the real linear functional
\[
                 \mathcal L_{p,B}(\rho)
                       =\left.\frac{d^B}{dt^B}\rho(c_p(t))\right|_{t=0}.
\]
It is continuous on the logarithmically weighted space of NO by its embedding in every fixed smooth norm. A direction in the degree-\(B^2\) block is
\[
              w(\omega)=\operatorname{Re}\!\left[
                          \big((p+\mathrm i e)\cdot\omega\big)^{B^2}\right].
\]
Here the real part is taken after exponentiation. The polynomial is even, nonzero, and has modulus at most one since \(p,e\) are orthonormal. It restricts to \(\cos(B^2 t)\) on this great circle. Thus the variation of \(\mathcal L_{p,B}\) along the round \(L^2\)-normalized direction has magnitude at least \(B^{2B}\), since \(B\) is even.

Condition on all random blocks except the one at \(B\). That block has real dimension \(D_B=O(B^4)\) and the uniform Euclidean ball law of radius \(\varepsilon_B=e^{-8\log^2 B}\) in round \(L^2\). For any fixed integer \(C\ge1\), each parallel line in this block meets
\[
                   |\mathcal L_{p,B}(\rho)|\le C^{B+1}B!
\]
in a set of length at most \(2 C^{B+1} B! B^{-2B}\), independently of the contribution from the other blocks. The projection volume divided by the full ball volume is at most \(C_0\sqrt{D_B}/\varepsilon_B\), by the central slice estimate of NO. Hence the unconditional probability is at most
\[
                 C_1 B^2 e^{8\log^2 B} C^{B+1} B^{-B},
\]
summable over dyadic \(B\). By Borel–Cantelli, simultaneously for every chosen \(p\) and integer \(C\), the displayed derivative bound fails for all sufficiently large dyadic \(B\). If the density were real analytic on a nonempty open patch, a chosen \(p\) would lie in that patch. The one-variable function \(\rho(c_p(t))\) would be analytic near zero, giving the bound for all derivative orders with some finite integer \(C\). This contradiction proves the first assertion. It avoids any assertion about independence of the high derivatives.

## 2. Local recovery in the fixed analytic structure

For a smooth positive density on the round sphere let \(f\) be any real eigenfunction of energy \(\lambda>0\). Suppose \(u\) and \(fu\) belong to \(\operatorname{ran}K_\tau\). We first take \(u\) real. All three functions \(u,f,fu\) are heat vectors at this time, since \(f\) itself is an eigenvector. The product identity is
\[
       \rho\,b=2\langle df,du\rangle_{g_0},\qquad
                   b=\lambda f u+f Lu-L(fu).                    \tag{LAH2}
\]
If the round gradient pairing is nonzero at any point, choose a round stereographic disk with compact closure where \(|b|\ge b_0>0\). Write \(g_0=s(y)(dy_1^2+dy_2^2)\) in that disk. The known function \(s\) is positive and analytic. With \(\Delta_{\mathrm e}=\partial_1^2+\partial_2^2\), the two-dimensional conformal formula gives
\[
              -\Delta_{\mathrm e}=aL,\qquad
              a=s\rho=\frac{2\nabla_{\mathrm e} f\cdot\nabla_{\mathrm e}u}{b}.
                                                                    \tag{LAH3}
\]
We will prove that the existence of these heat vectors forces \(a\) to be analytic in this very disk. In particular the conclusion is in the round analytic structure, with no change to eigenfunction coordinates.

## 3. A heat tower with first derivatives in the coefficient

Set \(Y=(u,f,fu)\) and \(V_l=(L^lY,L^{l+1}Y)\), \(l\ge0\), so \(b\) is a polynomial in the entries of \(V_0\). Equation (LAH3) becomes the tower
\[
                        -\Delta_{\mathrm e} V_l=a V_{l+1}.       \tag{LAH4}
\]
This has a fixed constant-coefficient principal part. We adapt the factorial proof of [HA §§2–3](lead_analytic.md) to the two first derivatives in the numerator of \(a\).

Use a disk \(B\) with closure inside the preceding disk, \(\delta(y)=\min(1,\operatorname{dist}(y,\partial B))\), and
\[
      [v]_k=\sup_{y\in B}\delta(y)^k |D^k v(y)| ,
\]
where the maximum is over ordered partial derivatives and vector entries. We prove for constants \(M,H,A\ge1\)
\[
 [V_l]_0\le M H^l l!,\qquad
 [V_l]_k\le M H^l A^{k-1}\frac{(k+l)!}{(k+1)^3}
                                  \quad(k\ge1,\ l\ge0).         \tag{LAH5}
\]
The zeroth and first orders hold by splitting the heat time in half. Evaluation in a fixed \(C^1\) norm is bounded after half the time, and \(\sup_{t\ge0}t^j e^{-\tau t/2}\le (2/\tau)^j j!\) bounds the other half. Taking \(H>2/\tau\) also absorbs the extra factor \(l+1\) for the second half of \(V_l\). Fix \(M,H\) before the large spatial constant \(A\).

Assume the estimates through spatial order \(k\ge1\) for every \(l\). Products and the reciprocal of \(b\) satisfy
\[
      [b^{-1}]_j\le C_b A^{j-1} j!/(j+1)^3\quad(1\le j\le k),
                 \qquad [b^{-1}]_0\le b_0^{-1},                 \tag{LAH6}
\]
where \(C_b\) is independent of \(k\) and sufficiently large \(A\). Indeed the product rule for positive orders uses the convolution \(\sum_{i=0}^j (i+1)^{-p}(j-i+1)^{-p}\le C_p(j+1)^{-p}\) for \(p>1\), obtained by splitting at the midpoint. Every product of two positive orders saves \(1/A\). First apply this to the polynomial \(b\), then differentiate \(b b^{-1}=1\) and isolate \(b D^j b^{-1}\). The endpoint with all derivatives on \(b\) is bounded using \(b_0^{-1}\) twice, and the internal sum is absorbed into the induction constant by choosing \(A\) large. This proves (LAH6).

For the numerator gradients use the extra distance weight
\[
 \sup_B\delta^{i+1}|D^i\nabla_{\mathrm e} v|
       \le M A^i\frac{(i+1)!}{(i+2)^3}
       \le M A^i\frac{i!}{(i+1)^2}
                       \quad(v=u,f,\ 0\le i< k).
\]
At \(i=k\) the left side is bounded by \([V_0]_{k+1}\), which is finite on this fixed disk but not yet estimated inductively. Thus for
\[
                       Q_j=\sup_B\delta^{j+2}|D^j a|
\]
the triple product in (LAH3), (LAH6) and the same convolution with \(p=2\) give
\[
             Q_j\le C_a A^j\frac{j!}{(j+1)^2}
                        +C_a\mathbf1_{\{j=k\}}[V_0]_{k+1}
                                              \quad(0\le j\le k).
                                                                    \tag{LAH7}
\]
The last term is needed only when all \(k\) derivatives fall on one gradient. Its other factors are of order zero, and no derivative falls on a distance weight. The two extra powers of distance pay for both gradients. The numerator has exactly two factors and the denominator uses only the entries of \(V_0\), a fact used essentially in (LAH7).

The interior estimate on a Euclidean disk of radius \(r\) is
\[
        |Dw(y)|\le C(r^{-1}\|w\|_{\infty,B_r(y)}
                            +r\|\Delta_{\mathrm e}w\|_{\infty,B_r(y)}).
\]
For example scale to the unit disk and use the Poisson formula with the Green potential. At the center the harmonic kernel has bounded first derivatives and the derivative of the Green kernel is bounded by \(C(1+|y'|^{-1})\) at the integration point \(y'\), which is integrable in two dimensions. Apply the estimate to \(D^k V_l\) with \(r=\eta\delta(y)/(k+1)\), \(0<\eta<1/4\). Since \(\delta\) is 1-Lipschitz, all distance ratios through power \(k+2\) on that disk are uniformly bounded. Multiplying by \(\delta(y)^{k+1}\) and using (LAH4) gives
\[
 [V_l]_{k+1}\le C\left(\frac{k+1}{\eta}[V_l]_k
       +\frac{\eta}{k+1}\sum_{j=0}^k {k\choose j} Q_j [V_{l+1}]_{k-j}
                                                            \right).
                                                                    \tag{LAH8}
\]
The source term has exactly the distance power \(k+2=(j+2)+(k-j)\) required above.

Divide by \(T_l=M H^l A^k(k+1+l)!/(k+2)^3\) and put \(z_l=[V_l]_{k+1}/T_l\). The first term costs at most \(C'/(\eta A)\). For \(j<k\) the factorial ratio in the remaining terms satisfies
\[
             \frac{k!}{(k-j)!}\frac{(k-j+l+1)!}{(k+l+1)!}\le1 ,
\]
and the weight sum satisfies
\[
    \sum_{j=0}^{k-1}\frac{(k+2)^3}{(j+1)^2(k-j+1)^3}
                                                       \le C'(k+1).
\]
The second inequality follows again by splitting at the midpoint. Their full cost is at most \(C''\eta H/A\). At \(j=k\) use the zeroth-order bound on \(V_{l+1}\). The two terms of (LAH7), after division, cost at most
\[
  C'''\eta H\left(
       \frac{(k+2)^3}{(k+1)^3}\frac{k!(l+1)!}{(k+l+1)!}
           + M z_0\frac{(k+1)!(l+1)!}{(k+1)(k+l+1)!}\right).
\]
Both factorial ratios including the factor \(1/(k+1)\) in the second are at most one. All fixed constants being absorbed into \(C_*\), we have
\[
                 z_l\le C_*\big((\eta A)^{-1}+\eta/A
                                             +\eta(1+z_0)\big).
\]
Choose \(\eta\) sufficiently small and then \(A\) sufficiently large that the right side is at most \(1/4+z_0/4\). At \(l=0\) this implies \(z_0\le1/3\) since that seminorm is finite. Substitution bounds every \(z_l\) by one. There is no assumed uniform bound over the unknown order at the infinitely many tower levels. This closes the spatial induction and proves (LAH5).

At \(l=0\) the factorial bounds imply analyticity on each smaller concentric disk by Taylor's theorem, since \(\delta\) is bounded away from zero there. The quotient in (LAH3) and the nonvanishing analytic factor \(s\) imply that \(\rho\) is real analytic there.

## 4. Consequences for even and odd heat vectors

Now assume \(\rho\) is analytic on no open patch. For each observed \(f\) with \(u,fu\in\operatorname{ran}K_\tau\), the preceding argument forces
\[
                      \langle df,du\rangle_{g_0}=0
                                       \quad\text{everywhere}.   \tag{LAH9}
\]
For the three first letters this implies \(du=0\) by their immersion, so \(u\) is constant on the connected sphere. Conversely a constant and its products with the eigenfunctions are heat vectors. The same argument applies to real and imaginary parts separately, proving (LAH1).

In fact for a single such letter \(f\) with finitely many critical points, (LAH9) already suffices. Along every trajectory of the round gradient of \(f\), \(u\) is constant. The trajectory is defined for all positive time on the compact sphere. The derivative of \(f\) on it is \(|df|_{g_0}^2\), whose time integral is bounded by the oscillation of \(f\). A sequence of times tending to infinity has gradient norm tending to zero and a subsequence converging to a critical point. Thus every value of \(u\) belongs to its finite set of values on the critical points. Continuity and connectedness make \(u\) constant. For each of the near-round first three modes the critical set consists of one antipodal pair, by \(C^2\) closeness to a normalized linear coordinate as in LC §2.

Constant rescaling of the sphere metric preserves the conclusion by changing the positive time. On a product, taking a partial inner product in the other factor against any fixed normalized eigenfunction sends a heat vector at time \(\tau\) to a heat vector of the first factor at that time. Indeed on the preimage this operation is multiplied by the other heat eigenvalue. It commutes with multiplication by \(f\otimes1\). Thus (LAH1) applies to each such slice whenever the **full** multiplied slice is in the heat range. A mere projection of the product into a smaller subspace requires an additional argument before invoking this conclusion.
