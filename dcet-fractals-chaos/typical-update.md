# Recovering the past almost surely and measuring the ambiguity that remains

Use the cosine experiment, [the parameter estimates](overlap-law.md) and the notation \(\nu_r,\mu_r,\phi_r,\psi_r,h,\chi,D_*=h/\chi\) there. Write \(p_r(z)\) for the real next-plus probability given the past \(z\), newest sign first. For an observed sign \(s\) the updated probability is \(p_r(sz)\). All logarithms are natural. Fix a sufficiently small positive strength \(\epsilon\).

**The distinction between topological and stationary ambiguity is sharp away from the entropy threshold.**

* For almost every nearby parameter with \(h<\chi\), the scalar forecast determines the entire past on a Borel set of full stationary probability. Each one-sign update therefore has a deterministic measurable version. In the overlapping transition window, no continuous version exists even locally on any nonempty relatively open portion of the support.
* Below that threshold, recovery of \(n\) newest signs with scalar error at most \(e^{-qn}\) succeeds with exponentially small failure when \(q>\chi\), for the same generic parameters. At \(q<\chi\) the success probability from a grid of that mesh is exponentially small at **every** parameter. No claim at \(q=\chi\) is needed.
* For almost every parameter in the window with \(h>\chi\), conditional on the current probability, the updated probability after **either sign** has an exact-dimensional law of dimension
  \[
                         \frac{h-\chi}{\chi_2},\qquad
                         \chi_2=4|\log r|+O(\epsilon^2).
  \tag{U1}
  \]
  Here \(\chi_2\) is a second contraction exponent, defined below. This uses the positive conditional information rate in [the fiber calculation](fiber-information.md). In particular these conditional laws are nonatomic, supported on zero-length sets, and no deterministic measurable scalar update works almost surely.

The two almost-everywhere statements concern parameter first, then stationary law. They leave \(h=\chi\) open. The topological failure persists even at parameters with almost-sure determinism, since two histories of the same probability can be exceptional for the measurable inverse.

## 1. Precision, typical competitors and transversality

Fix \(r_0\) with \(h_0<\chi_0\) in the neighborhood of (34)–(37) of [Theorem 15](overlap-law.md). Put \(h_0=h(r_0)\), \(\chi_0=\chi(r_0)\). Take \(q>\chi_0\), choose \(\chi_0/q<\gamma<1\), and fix \(D_*(r_0)<a\le1\). In a small interval \(I\) about \(r_0\) allow any probability \(\eta\) on parameters with \(\eta(J)\le C_\eta |J|^a\) for intervals \(J\). Lebesgue measure after normalization is the case \(a=1\).

For \(n\) requested signs set \(N=\lceil n/\gamma\rceil\). Retain words \(u\) of length \(N\) satisfying, at **every** prefix \(v\) of length \(m\le N\),
\[
 \left|\log\nu_{r_0}[v]+h_0m\right|\le\zeta N,\qquad
 \left|\log W_v(r_0)+\chi_0m\right|\le\zeta N.                   \tag{U2}
\]
Here \(W\) is in the scaled \(A\) coordinate and \(\zeta>0\) is a small fixed tolerance. For large \(N\) the probability that the actual word fails these tests is \(\le C e^{-cN}\), uniformly on a sufficiently small \(I\). Indeed the left sides are bounded by \(C(m+1)\), so only \(m\gtrsim\zeta N\) need testing. The Gibbs and width estimates reduce each test to a deviation of a fixed Hölder sum, exponentially unlikely by the pressure argument of Theorem 15, §3. The comparison \(\nu_r[v]\le e^{Cm|I|}\nu_{r_0}[v]\) preserves this estimate after shrinking \(I\).

Choose a fixed representative of each retained word. At \(r\in I\) the forecast of any past in that cylinder differs from the representative by at most \(C e^{-\chi_0 N+2\zeta N}\), by (34) and a further shrinking of \(I\). This bound also dominates the proposed measurement error \(e^{-qn}\) at large \(n\). Call two retained words competitors if their first \(n\) symbols differ and their representative forecasts are within \(C' e^{-\chi_0 N+2\zeta N}\) of one another. Choose \(C'\) large enough that nearest-representative decoding, with any fixed tie rule, works for **every** allowed perturbation in the absence of a competitor.

For a fixed retained \(u\), the number of possible competitors with longest common prefix \(v\) of length \(m<n\) is at most
\[
           \nu_{r_0}[v] e^{h_0N+\zeta N}
                 \le e^{h_0(N-m)+2\zeta N}.                      \tag{U3}
\]
The prefix mass in this estimate allows recovery arbitrarily close to the exponent \(\chi\). For each pair \(W_v(r)\ge e^{-\chi_0m-2\zeta N}\). Thus the normalized secant (36) must have absolute value at most \(C_\epsilon e^{-\chi_0(N-m)+4\zeta N}\), with the fixed conversion between probability and \(A\) absorbed in \(C_\epsilon\). Since \(m<n\le\gamma N\), this is small for all the pairs at once. The parameter interval where this can happen has length bounded by a constant times the same quantity, by transversality.

Weight \(u\) by \(\nu_r[u]\le e^{\zeta N}\nu_{r_0}[u]\), integrate in \(r\) against \(\eta\), and sum (U3). The resulting probability of a retained word with a competitor is at most
\[
 C_\epsilon C_\eta \sum_{m<n}
       \exp\{-(a\chi_0-h_0)(N-m)+(3+4a)\zeta N\}.
\]
Choose \((3+4a)\zeta<(a\chi_0-h_0)(1-\gamma)\), shrinking \(I\) after this choice. The sum decays exponentially. Markov's inequality and summability imply that for \(\eta\)-almost every parameter, the stationary failure probability is exponentially small at all large \(n\).

Using countably many such neighborhoods and rational \(q\) proves the precision assertion simultaneously for all \(q>\chi(r)\). The set of parameters where it fails within \(\{D_*\le d\}\), \(d<1\), has Hausdorff dimension at most \(d\). Indeed take any \(a>d\) up to one and apply the Frostman argument to the Borel failures of the displayed exponential estimates on a countable cover. Those estimates are explicit finite-word tests and can be used as the exceptional sets.

With exact input \(p_r(z)\), the decoded blocks agree eventually with the actual first \(n\) signs for \(\nu_r\)-almost every past. The coordinatewise limit, arbitrarily extended where it fails to exist, is a Borel inverse there. Composing it with \(z\mapsto p_r(sz)\) gives the claimed measurable update. Stationarity and a countable intersection give simultaneous validity along almost every trajectory.

For the converse fix \(0<q<\chi\) and \(q/\chi<\gamma<1\). The length \(m=\lceil\gamma n\rceil\) prefix typically has forecast diameter at most \(e^{-qn}\), with at most \(e^{(h+\zeta)m}\) typical prefixes. Each meets at most a bounded number of grid cells, so a decoder selects at most that many length-\(n\) words per prefix. Each typical length-\(n\) word has probability \(\le e^{-(h-\zeta)n}\). The atypical event has exponentially small probability by the same Gibbs deviations, and taking \(\zeta\) small proves the assertion. Randomization cannot improve the maximum success probability in a cell.

### Exceptionally shared probabilities

Call a past typical if its two prefix rates in (U2), now measured at \(r\) and divided by prefix length, converge to \(h(r),\chi(r)\) with the displayed signs. At almost every subcritical parameter the forecasts shared by two distinct **typical** pasts have dimension at most \(\max(0,2D_*-1)\). When \(2D_*<1\) no such pair exists generically. Indeed all typical pasts eventually pass (U2) in a sufficiently small reference neighborhood, by continuity and the log derivative bounds. Fix first difference \(m\). There are at most \(e^{2(h_0+\zeta)N}\) pairs. Each collision occurs in a parameter set of length \(\le C_{\epsilon,m}e^{-\chi_0 N+4\zeta N}\), and for each such parameter its forecasts lie in a cylinder of diameter \(O_\epsilon(e^{-\chi_0N+2\zeta N})\). The expected sum of \(s\)-powers of these diameters decays exponentially for \((1+s)\chi_0>2h_0\) and small \(\zeta\). Use summability, a countable cover, and countably many \(m\) and rational \(s\ge0\). At \(s=0\) the estimate counts pairs.

On the other hand, in every relatively open piece of the overlapping window there are forecasts \(t\) with histories \(z,z'\) such that \(p_r(sz)\ne p_r(sz')\) for both signs, by [the fixed-parameter collision argument](interior.md) in the mixed case, and by strict overlaps in every prefix at and above \(\rho_U\). Every set of full stationary past measure is dense in the past space. Approaching each history through such a set gives two distinct limits of the update at \(t\). A continuous function on that relatively open piece cannot agree with the update almost surely, even if the point \(t\) itself is discarded from the almost-sure statement. Here \(\rho_L<\rho\) is required.

## 2. A second exponent governs the next probability on a fiber

This part holds at **every** parameter in the narrow transition window. Let \(e_j=\sqrt2\cos(jx_1)\), \(\lambda_j=r^{j^2}\), and work on the centered cosine space. For a past \(z\) set
\[
     L(z)=D F_{z_0}(v(\sigma z)),\qquad
     P_k(z)=L(z)L(\sigma z)\cdots L(\sigma^{k-1}z).
\]
Use the real Hilbert exterior square with orthonormal \(e_{ij}=e_i\wedge e_j\), \(i<j\). The maps \(L\) and \(\bigwedge^2 L\) are uniformly \(O(\epsilon)\) perturbations of a diagonal operator and its exterior square. Their top entries at zero strength are respectively \(\lambda_1,\lambda_1\lambda_2\), with complementary norm ratios \(\lambda_2/\lambda_1,\lambda_3/\lambda_2\) strictly below one.

In either space normalize a vector by its leading coordinate. On a fixed slope ball the normalized map is strictly contracting in the slope and maps that ball to itself, uniformly for small strength. At zero strength these assertions follow from the two ratios and they persist by bounded perturbation of the quotient. Iteration from the remote past gives the invariant leading directions, at distance \(O(\epsilon)\) from the coordinate vectors. Write \(\phi^{[2]}\) for the logarithm of the leading factor on the exterior-square direction and retain \(\phi\) from [the dimension calculation](dimensions.md) on the first space. Both are Hölder by contraction. Put
\[
             \xi=\phi^{[2]}-\phi,\qquad \chi_2=-\int \xi\,d\nu_r .
\]
The first-order multiplication perturbation has zero diagonal, so each leading factor differs from its unperturbed value by \(O(\epsilon^2)\) on its invariant direction. Hence \(\xi=4\log r+O(\epsilon^2)<0\). With
\[
 c_1=\langle e_1,P_k e_1\rangle,\qquad
 c_2=\langle e_{12},(\bigwedge^2P_k)e_{12}\rangle ,
\]
we have \(c_1,c_2>0\) and \(c_2/c_1\asymp\exp(S_k\xi(z))\). Indeed starting the normalized evolution at the coordinate vector instead of the invariant direction costs a summable geometric error in the logarithms of the factors.

**Fiber estimate.** If \(p_r(z)=p_r(z')\) and the two pasts have exactly \(k\ge1\) common newest symbols, then for \(s=\pm1\),
\[
               |p_r(sz)-p_r(sz')|
                       \asymp \epsilon^6\exp(S_k\xi(z)).           \tag{U4}
\]
The constants are uniform in \(k\) and the pasts. We give the calculation since the leading contraction of ordinary cylinder widths is too slow for these differences.

By exchanging the two pasts if needed, let \(y'\) be their minus-side state immediately before the common prefix and \(x'\) the plus-side state. Put \(H=x'-y'\). The equal-forecast calculation in [the transition proof, §3](transition.md), using (T3), gives
\[
 H_2=O(\epsilon^5),\qquad H_3=4C\epsilon^2+O(\epsilon^4),\qquad
                 \|H_{\ge4}\|=O(\epsilon^4),
 \quad C=\frac{1-2/512}{4\cdot15\cdot511}>0 .
\]
Use \(P_k\) evaluated along the minus-side past. The full-vector form of (T6) gives the output difference as \(P_k H\) times a positive scalar \(1+O(\epsilon^2)\). Indeed the scalar is the ratio of the two products of normalizers. Thus \(\langle e_1,P_k H\rangle=0\). The determinant identity is
\[
 c_1\langle e_2,P_kH\rangle
       =\langle e_{12},(\bigwedge^2 P_k)(e_1\wedge H)\rangle .     \tag{U5}
\]
Normalize the adjoint product on the right to \(e_{12}+u=(\bigwedge^2 P_k)^*e_{12}/c_2\). The same slope contraction applies to adjoints. In particular \(\|u\|=O(\epsilon)\) and
\[
             u_{13}=\frac{\epsilon}{\sqrt2}
                  \sum_{j=0}^{k-1}r^{5j} z_{k-1-j}+O(\epsilon^2).
\]
For this formula a single adjoint step with sign \(s\) takes the 13-coordinate to \((\lambda_3/\lambda_2)u_{13}+s\epsilon/\sqrt2+O(\epsilon^2)\). The source is the minor from columns \(1,3\) to rows \(1,2\), whose first-order term is \(s\epsilon\lambda_1\lambda_2/\sqrt2\) by the adjacent-mode multiplication rule. The geometric ratio keeps the error uniform. Since \(r^5<1/2\), the first sign dominates the remaining sum and \(|u_{13}|\asymp\epsilon\).

Pairing with \(e_1\wedge H\) now gives absolute value comparable to \(\epsilon^3\). The other contributions are \(O(\epsilon^5)\). Formula (U5) shows that the second coefficient after the common prefix has difference comparable to \(\epsilon^3 c_2/c_1\). For equal current \(A\), the update formula (4) in [prediction.md](prediction.md) multiplies that difference by \(s\epsilon r/(\sqrt2(1+s\epsilon^2 A))\) in the next \(A\) coordinate. The probability contributes \(\epsilon^2/2\) more. This proves (U4), using summable variations of \(\xi\) to interchange the two reference pasts.

## 3. Conditional dimension and a topological bound

Let \(\nu_{r,t}\) denote conditional past law given \(p_r=t\). Suppose the conditional prefix information rate exists and equals \(b\) for stationary-almost every past,
\[
           -\frac1n\log\nu_{r,p_r(z)}[z|_n]\longrightarrow b .
\]
By disintegration and the ergodic theorem, for \(\mu_r\)-almost every \(t\) both this limit and \(S_n\xi/n\to-\chi_2\) hold at \(\nu_{r,t}\)-almost every past. Restrict first to either newest symbol of positive conditional mass. For the update coordinate (U4) sandwiches a ball at radius comparable to \(\exp(S_n\xi(z))\) between cylinders of that past with depths \(n+O_\epsilon(1)\). This uses the uniform strict negativity and boundedness of \(\xi\). It gives exact dimension \(b/\chi_2\) of each restricted updated law. Mixing the two restrictions preserves the dimension by differentiation of finite measures on the line. Conditioning additionally on observing \(s\) leaves the conditional past law unchanged since the likelihood of \(s\) is constant on this fiber. Taking \(b=h-\chi\) from [the fiber information result](fiber-information.md) proves (U1).

There is also a uniform geometric restriction independent of the stationary law. Put \(\Gamma=\sup_w(-g_w)_+=O(\epsilon^4)\) for the maximal relative overlap, and let \(\alpha=1/2-O(\epsilon^2)\) be a lower bound for both child width ratios and one minus each such ratio. A fiber can split at \(w\) only if both sides stay within \(\Gamma W_w\) of the respective inner endpoints. Therefore after either choice of sign it must follow at least \(K\) opposite signs, where \(K\) is any integer with \(\alpha^{K+1}>\Gamma\). In fact a return after only \(R<K\) opposite signs costs at least \(\alpha^{R+2}W_w\) by [the endpoint bound](interior.md). Thus the fiber tree has at most \(2^{1+n/(K+1)}\) occupied length-\(n\) cylinders, by splitting into successive blocks of length \(K+1\), each allowing at most one branch along each path. Applying (U4) to these cylinders gives, for **every** \(t\) in the support and either \(s\),
\[
      \dim_H\{p_r(sz):p_r(z)=t\}
          \le \frac{\log2}{(K+1)\inf(-\xi)}
          =O(1/|\log\epsilon|)
\]
when \(K\) is chosen of order \(|\log\epsilon|\). If \(\Gamma=0\) the coding here is injective. This bound concerns a family of possible predictions on the probability line.

## Check of the integrability argument

The [annular \(L^p\) proof](overlap-review.md) uses whole parameter-independent groups before interpolating their integrated norms. The power of a group's mass is \((2-p)+(p-1)=1\), leaving precisely the moment \(\int X^{p-1}d\nu_0\). The inequality \(K_T(W)\le T^{1-d}W^{-d}\) holds on both sides of \(TW=1\) for \(0<d<2\), which gives the required negative-pressure sum. At the second pressure root the obstruction also survives overlaps, since the tilted cylinder union has vanishing original mass and projected subdensities dominated by an assumed \(L^p\) density. No additional separation or fixed-law assumption is needed in these steps.
