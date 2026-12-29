# A convexity inequality for positive semidefinite pair laws

## 1. Hyperbolic moment convexity

Let \(\mu\) be a symmetric probability measure on ordered pairs of points of a measurable space. Call the pair law positive semidefinite if \(\int\overline{h(x)}h(y)\,d\mu\ge0\) for every bounded complex \(h\). Write \(\Delta U=U(y)-U(x)\) and
\[
       M(U)=\mathbb E_\mu\cosh(\Delta U),\qquad
       \mathcal F(U)=\operatorname{arcosh}\sqrt{M(U)} .
\]

**Lemma PV.** For a positive semidefinite pair law, \(\mathcal F\) is convex on real measurable potentials with \(M(U)<\infty\).

The proof uses the scalar cosine comparison of [PS](lead_spectral.md) in a second-derivative estimate. Write \(u=\Delta U,\ z=\Delta Z\) for bounded real potentials. For \(0\le t<1\), minimize a hyperbolic expression over \(u\) to get
\[
 \begin{split}
  (1+t^2+z^2)\cosh u-2z\sinh u
     &\ge\sqrt{4t^2+(z^2-(1-t^2))^2}\\
     &\ge\frac{(1+t)^2}{2}
          +\frac{(1-t)^2}{2}\cos\left(\frac{\pi z}{\sqrt{1-t^2}}\right).
 \end{split}                                                     \tag{PV1}
\]
The first inequality follows by completing the hyperbolic square, including the zero-infimum case by continuity. For the second put \(v=z/\sqrt{1-t^2}\). If \(|1-v^2|\ge1\), the square root is at least \(1+t^2\). Otherwise subtract \(2t\) and rationalize. The denominator is at most \((1+t)^2\), so the difference is at least \((1-t)^2(1-v^2)^2\). Now use \(|\cos(\pi v/2)|\le |1-v^2|\). For \(|v|\le1\) this follows from convexity of \(x\mapsto\cos(\pi\sqrt x/2)\) on \([0,1]\) and its endpoint chord. For \(|v|>1\) use the derivative bound \(\pi/2\) from 1 and evenness.

The last cosine in (PV1) has nonnegative mean by testing positive semidefiniteness on a complex exponential of \(Z\). Use \(M,M',M''\) for the value and first two derivatives of \(M(U+aZ)\) at \(a=0\). Apply (PV1) with \(Z\) multiplied by an arbitrary real number \(l\) to obtain
\[
         l^2 M''-2lM'+(1+t^2)M\ge (1+t)^2/2 .
\]
When \(M>1\), take \(t=(2M-1)^{-1}\) and optimize \(l\). This gives
\[
                 (M')^2\le \frac{2M(M-1)}{2M-1}\,M''.           \tag{PV2}
\]
If \(M''=0\) the inequality follows directly from the linear term. Equation (PV2) is exactly the nonnegative second derivative of \(\operatorname{arcosh}\sqrt M\) along the line. Where \(M=1\), the nonnegative function \(\mathcal F\) attains zero. On an affine line this occurs either everywhere or at at most one parameter, since the corresponding potential difference vanishes \(\mu\)-almost surely. The two convex pieces therefore join convexly.

For finite moments without boundedness, clip each potential at height \(L\). Each endpoint moment converges by dominated convergence, since clipping cannot increase its absolute differences. At a convex combination use Fatou's lemma and the already proved inequality. This proves PV. \(\square\)

As a check, PV recovers the sharp [PS1](lead_spectral.md) scalar estimate. Give a stationary pair the new density proportional to \(|g(x)g(y)|^p\), writing \(m=\langle |g|^p,P|g|^p\rangle/\|g\|_{2p}^{2p}>0\) for the normalized mass. The reweighted law is positive semidefinite, by testing on \(|g|^p h\) and using the \(L^2\) extension of positivity. Take \(U=p\log|g|\) on the nonzero vertices and arbitrary values elsewhere. Then \(M(U)\le1/m\), with the inequality allowing pairs with a zero endpoint, and \(M((1-1/p)U)\ge b/m\) by \(P|g|\ge b|g|\). Convexity with \(\mathcal F(0)=0\) yields
\[
      b\le m\cosh^2\!\left((1-1/p)\operatorname{arcosh}(1/\sqrt m)\right),
\]
equivalently \(m\ge D_p(\sqrt b)^2=S_p(b)\). Here \(m>0\) also follows by observing that \(P|g|(x)\ge b|g(x)|\) gives positive probability of a nonzero partner from every nonzero \(g(x)\), almost everywhere.

## 2. Critical moment of a compact square orbit

**Theorem PFT.** Under the assumptions of [FT](five_tails.md), if \(P\) is positive semidefinite and \(p_*=2s<\infty\), then
\[
                 \lambda\ \ge\ \mathcal H_s(b):=H_s(\sqrt b)^2. \tag{PV3}
\]
This bound is attained by the squared example in FT, Section 6, even with a complete simple cutoff and a uniform jump bound on a separated line. Sharpness here refers to the spectral integrability problem.

Retain FT Sections 2–3 including its positive supersolution \(V\), the probe majorant \(X=1+|g|\), and the error \(R\) in (T5). In Section 4 of FT choose all the parameters \(t,w_0,x_0,z_0,d,A,\alpha,\gamma\) for \(\sqrt b\) in place of \(b\). This leaves the exponent \(s\) unchanged. Define
\[
    \Psi(u,v)=\cosh^2\!\left(\alpha\operatorname{arcosh}\sqrt u+
                                       \gamma\operatorname{arcosh}\sqrt v\right).
\]
It equals \((1+\Phi(2u-1,2v-1))/2\) for the concave function \(\Phi\) from FT, so is concave on \(u,v\ge1\). Its tangent at \((\cosh^2 w_0,\cosh^2 z_0)\) has coefficients
\[
            D_1=\alpha\frac{\sinh(2x_0)}{\sinh(2w_0)},\qquad
            D_2=\gamma\frac{\sinh(2x_0)}{\sinh(2z_0)}.
\]
Its constant term vanishes since
\[
     D_1\cosh^2 w_0+D_2\cosh^2 z_0=
       \tfrac12\sinh(2x_0)(\alpha\coth w_0+\gamma\coth z_0)=\cosh^2 x_0
\]
by (T6). Thus \(\Psi(u,v)\le D_1 u+D_2 v\) and \(b=D_1+D_2\mathcal H_s(b)\).

Use exactly the weights \(W=X^{A-\epsilon}V^{-d}\min(X,T)^{2\epsilon}\) from FT. Reweight the stationary pair measure by \(\sqrt{W(x)W(y)}\) and normalize to a probability law. This preserves positive semidefiniteness, since \(\sqrt W\in L^2\) for each finite \(T\). The FT differences \(w,z\) are now \(\Delta U_1,\Delta U_2\) with \(U_1=\tfrac12\log W,\ U_2=U_1-\log V\). All their hyperbolic moments at argument 1 are finite by (T5) and the error bound following (T9). By PV and \(\alpha+\gamma<1\),
\[
              M(\alpha U_1+\gamma U_2)
                \le\Psi(M(U_1),M(U_2))\le D_1M(U_1)+D_2 M(U_2).
\]
As in FT the actual difference \(w-\Delta\log X\) is \(\alpha' w+\gamma' z\) with coefficients differing by \(O(\epsilon)\) from \(\alpha,\gamma\). They depend on the pair, so we compare **before** integrating. The difference of the two hyperbolic cosines is bounded in absolute value by
\[
       C\epsilon (|w|+|z|)\exp\big((1-c)\max(|w|,|z|)\big)
               \le C'\epsilon(\cosh w+\cosh z)
\]
for some \(c>0\), by the mean value theorem and \(\alpha+\gamma<1\). This proves (T9) with \(D_1,D_2\) in place of \(C_1,C_2\), after undoing normalization. Using (T5), (T8) and the same order of limits now gives \(\eta\ge\mathcal H_s(b)\) and then (PV3). \(\square\)

## 3. Sharp finite-test infima in two regimes

Take the generic smooth simple first-band problem of [F5](five_lower.md) in \(d\ge2\). Write \(b_2\) for the next multiplier, which equals \(h_\square\) of FT by cyclicity. Restrict to positive semidefinite line models with uniform positive separation and bounded jumps, exact normalized \(b\)-eigenprobe, and a complementary upper bound \(\theta<b\). Competing probes are bounded in their own model. We ask for the infimum of the possible common \(\theta\) over families matching **every finite list**, allowing a different chain for each list. One common finite jump bound must suffice for the family, and the spacing is fixed. The same conclusions hold if the family need only approximate each finite list arbitrarily well. Existence below a threshold is ruled out at each fixed jump bound separately.

Set
\[
                          U=S_{5/2}(b),\qquad V_0=\mathcal H_3(b).
\]
Then the infimum is
\[
                              \boxed{\max(b_2,U)}
          \qquad\text{if } b_2\ge U\ \text{ or }\ b_2<V_0 .       \tag{PV4}
\]
For the first case the lower bound comes from the observed fourth measure as in [PS5](lead_spectral.md). This argument works also for approximate data since each fixed moment inequality passes under arbitrary approximation. In the second case, if \(\theta<U\), [PS3](lead_spectral.md) gives a uniform \(L^{5+\epsilon}\) estimate from the prescribed fourth data. Compactness as in [FT2](five_tails.md) gives an exact limit in \(L^{5+\epsilon}\). Positive semidefiniteness passes first on finitely supported functions and then by density. By PFT, \(b_2<V_0\) forces the limiting \(g\) to have a moment of order strictly greater than 6. This violates F5. The upper bound in both cases, including exact fitting of each finite list, follows from PS5 for every \(\theta>\max(b_2,U)\) below \(b\). We assert an infimum, not necessarily attainment at its endpoint.

In the remaining regime \(V_0\le b_2<U\), the present lower and upper bounds for this individual-record infimum are \(b_2\) and \(U\). The lower bound \(U\) for **free prescription** in PS5 addresses a different quantifier. An exact line comparison with an \(L^5\) probe in this remaining regime must have a finite critical moment \(2s\in[5,6]\) and \(b_2\ge\mathcal H_s(b)\). If the complementary top is also below \(U\) and the comparison arises as a compactness limit with the moment estimate of PS3, one has \(2s>5\).

### A single crossing

The second regime in (PV4) includes every \(b_2<U\) when \(b\) is sufficiently small. To identify the crossing take \(z>0\) with \(\sqrt b=\cosh(3z)/\cosh(5z)\), and set \(x=\cosh z\). Thus \(\sqrt U=1/\cosh(5z)\). From (T3), \(V_0\ge U\) exactly when
\[
               (\cosh(3z))^2(\cosh(5z)+3)-(\cosh(5z)+1)^2\ge0 .
\]
In \(y=x-1>0\) the left side is
\[
  y(256y^{10}+2560y^9+10816y^8+25024y^7+34240y^6+
    27712y^5+12276y^4+2244y^3-99y^2-55y-3).
\]
There is exactly one positive root by the sign rule and continuity. The ratio \(\cosh(3z)/\cosh(5z)\) decreases in \(z\), hence \(V_0\ge U\) for \(0<b\le b_c\), with \(b_c\) approximately \(0.1328963426\). In that range (PV4) applies without a further condition on \(b_2\). More generally \(\lambda_2\ge2\lambda_1\) gives \(b_2\le b^2<V_0\) at every step.

The [finite checks](five_tails_checks.py) verify the crossing polynomial by rational interpolation and bracket \(b_c\) strictly between \(0.132896342633072392\) and \(0.132896342633072394\). They also check 80 signed birth–death rows with rational arithmetic and test (PV2) on 200 potential pairs across four finite positive semidefinite cycle laws. Only the analytic arguments establish the infinite-dimensional claims.
