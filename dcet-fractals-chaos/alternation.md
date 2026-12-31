# How a nearly alternating mode enters the entropy lower bound

Use the square four-torus at a single late time \(t\), \(\rho=e^{-t}\). The eight transported real first modes are a vector \(G\) centered with identity covariance. Write \(h\) for the stationary entropy rate of its actual mark sequence. The full upper cutoff implies \(P|_{1^\perp}\le\rho I\). Negative eigenvalues are allowed.

**Theorem 12.** For arbitrary exact realizations, even if the alphabet changes with time,
\[
                  \liminf_{t\to\infty}\frac{h}{t\rho}\ge\sqrt7.
                                                                    \tag{27}
\]
If the spectrum is uniformly bounded away from \(-1\), this improves to \(\sqrt8\). The angular construction attains this second coefficient with an absolute gap bounded away from zero. Under positive semidefiniteness a sharper argument [gives \(8/(\sqrt{11}-1)\)](entropy-extension.md). These bounds allow any number of distinct mark tuples.

## 1. Concentration at low entropy

It suffices to treat sequences with \(h\le C t\rho\). For each mark event \(B\), let \(b\) be its indicator and \(q=\mathbb E b\). Conditioning on the preceding site and using binary entropy gives
\[
        \langle b,(I-P^2)b\rangle
                        =\mathbb E[(Pb)(1-Pb)]\le h/2.
\]
Put \(v=b-q\). By the upper spectral gap,
\[
  q-2q^2+\Pr(B_0\cap B_1)
    =\langle v,(I+P)v\rangle
    \le (1-\rho)^{-1}\langle b,(I-P^2)b\rangle .
\]
Applying this to the less probable of the event and its complement shows that **every** event mass is within \(O(t\rho)\) of \(0,1/2\) or \(1\). Consequently at most two mark values carry all but \(O(t\rho)\) of the mass. Indeed if the small atoms together had mass greater than twice the common error, a union obtained by accumulating them up to just above the error would lie in the forbidden range. All other atoms are close to one half or one. In the two-atom case the same inequality shows that consecutive visits to either of those atoms have probability \(O(t\rho)\). This forces alternation up to an error of that order per step in stationarity.

If \(P|_{1^\perp}\ge(-1+\eta)I\) for a fixed \(\eta>0\), then the first bound instead gives \(q(1-q)=O_\eta(t\rho)\) for every event. A single atom carries all but \(O_\eta(t\rho)\) of the mass. Conversely if two half-mass atoms persist, the centered indicator above has norm squared near \(1/4\) and Rayleigh quotient for \(I+P\) of order \(O(t\rho)\). Thus the lower spectral edge must tend to \(-1\).

## 2. The rare directions carry the variance

Use \(k=7\) directions orthogonal to the difference of the two dominant marks, or all \(k=8\) directions if there is one. Write \(Z\) for this orthonormal projection of \(G\), and \(v_0\) for the common value on the dominant atoms. Then \(|v_0|=O(\sqrt{t\rho})\), by centering and Cauchy on the exceptional mass. The exact first and second moment identities imply
\[
           PZ=\rho Z,\qquad P(GG^\top)=I_8+E,\quad
                \|E\|_{L^2({\rm HS})}=O(\rho^2),\quad P|G|^2=8 .
\]
Indeed each centered product on the square torus has energies two and four only. This bound is uniform under the chosen projection. Use the threshold \(T=\rho^{-1/2}/t^2\) and \(A=\{|Z|>T\}\). Write \(b=Z\mathbf1_{A^c}=v_0+d\). The variable \(d\) vanishes on the dominant atoms and is bounded by \(T+|v_0|\), so
\[
          \mathbb E|d|=o(\sqrt\rho),\qquad \mathbb E|b|^2=o(1).
\]
Entrywise positivity and the upper cutoff yield
\[
      |\langle d,Pd\rangle|\le\langle |d|,P|d|\rangle
                \le (\mathbb E|d|)^2+\rho\mathbb E|d|^2=o(\rho).
\]
All vector pairings here are summed over components. Hence
\(\langle b,Pb\rangle=|v_0+\mathbb E d|^2-|\mathbb E d|^2+\langle d,Pd\rangle\ge-o(\rho)\). It follows that
\[
     \langle Z\mathbf1_A,P(Z\mathbf1_A)\rangle
                    =k\rho-2\rho\,\mathbb E|b|^2+\langle b,Pb\rangle
                    \ge k\rho-o(\rho).
\]

## 3. The angular bound

Set \(u=Z/|Z|\) on \(A\). On a pair in \(A\times A\), use
\(Z\cdot Z'\le (|Z|^2+|Z'|^2)|u\cdot u'|/2\). Reversibility and conditional Cauchy give
\[
\begin{aligned}
 \langle Z\mathbf1_A,P(Z\mathbf1_A)\rangle
  &\le \mathbb E\left[\mathbf1_A
       \sqrt{(P|Z|^2)\, u^\top P(ZZ^\top)u}\right]\\
  &\le \sqrt k\,\pi(A)+O(\rho^2).
\end{aligned}
\]
For the second line the elementary bound \(\sqrt{ab}\le(a/\sqrt k+\sqrt k\, b)/2\) controls both errors by the \(L^1\) matrix error. Thus \(\pi(A)\ge(\sqrt k-o(1))\rho\). Each row has \(P\mathbf1_A\le 8/T^2=8\rho t^4\). By conditioning on the previous hidden site,
\[
            h\ge \mathbb E H_{\rm bin}(P\mathbf1_A)
              \ge \pi(A)(t-4\log t-\log8).
\]
This proves (27) and the stated strengthened bound. The general angular upper construction in [the single-sphere note](entropy-extension.md) has complementary norm tending to zero, so it has a uniform absolute gap for sufficiently late times. In particular any improvement of the coefficient below \(\sqrt8\) requires the two dominant marks and a nearly alternating component.
