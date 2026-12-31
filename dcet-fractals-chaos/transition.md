# Two thresholds and a Cantor set of transitions

Take the single letter \(f=\sqrt2\cos x_1\) on the square torus in [the binary forecast experiment](prediction.md). Use the same maps \(F_s\), state \(v\), first coordinate \(A\), and convention that the newest sign is written first. All results refer to the shared word law. They apply in particular on the four-torus. Every experiment below has positive readout strength and positive heat time.

## Result

Set
\[
 r=\tfrac12+\tfrac12\epsilon^2+\rho\epsilon^4,\qquad
 a=\tfrac18,\quad b=\tfrac1{256},\quad
 C=\frac{1-2/512}{4\cdot15\cdot511}.
\]
For definiteness take \(|\rho|\le1\) and sufficiently small \(\epsilon>0\). There are two thresholds \(\rho_L<\rho_U\) with
\[
 \rho_L=\frac1{60}-\frac C2\,\frac{254}{1785}+O(\epsilon^2),
 \qquad
 \rho_U=\frac1{60}+\frac C2\,\frac{256}{1785}+O(\epsilon^2).
 \tag{T1}
\]

* A single next-plus probability determines the entire past **if and only if** \(\rho\le\rho_L\). In this region the coding is strictly increasing in lexicographic order, and the support is Cantor.
* The support is an interval **if and only if** \(\rho\ge\rho_U\). For every \(\rho<\rho_U\) infinitely many open holes accumulate at each extreme.
* For every \(\rho>\rho_L\), there are pasts with the same forecast whose forecasts differ after either possible next sign. Thus no deterministic update of that single number by the observed sign works on all pasts. This is a statement about the full support, with no claim about almost sure failure.
* **Two probabilities recover every past throughout the window.** Use the current next-plus probability and the next-plus probability after any fixed hypothetical two-sign continuation. In particular the conditional law of the next three signs always suffices. At the root touching, even the entire conditional law of the next two signs fails.
* For each fixed \(\rho<1/60\) and sufficiently small strength, the support has Hausdorff dimension strictly below one and is Cantor. In particular **ambiguity can occur on a zero-length Cantor support** throughout a nonempty parameter interval.

The interval between the thresholds has internal structure. Take the convex hull of forecasts for each finite prefix and find the value of \(\rho\) at which its two child hulls just touch. The accumulation set of these parameter values is Cantor, has endpoints \(\rho_L,\rho_U\), and has Hausdorff dimension tending to \(1/3\) as \(\epsilon\downarrow0\). The root split occurs strictly between the endpoints. The parameter set and the set of forecast probabilities live on different lines.

## 1. A formula uniform over every prefix

Use the orthonormal centered basis \(e_j=\sqrt2\cos(jx_1)\), \(j\ge1\), with heat multipliers \(\lambda_j=r^{j^2}\). Write \(v_\pm\) for the constant tails and put
\[
 x=F_+v_-,\qquad y=F_-v_+,\qquad \Delta=x-y.
\]
For a prefix \(w\), let \(F_w\) be its composition, so the rightmost map acts first. Put
\[
 W_w=A(F_wv_+)-A(F_wv_-),\qquad
 G_w=A(F_wx)-A(F_wy).
\]
The coordinatewise cone argument in [prediction.md](prediction.md) holds uniformly here, since \(\lambda_2/r\) stays strictly below one. Thus \(W_w>0\) is the cylinder width and \(G_w\) the signed child gap, both in the \(A\) coordinate. The probability coordinate rescales both by \(\epsilon^2/2\). In particular \(W_{w-}+W_{w+}=W_w-G_w\).

Read \(w\) in **reverse**, oldest sign first, as \(\tau_0,\ldots,\tau_{N-1}\). Define
\[
 S(\tau)=\sum_{0\le i<j<N} b^i a^{j-i}\tau_i\tau_j .
\]
The key estimate is
\[
 \frac{G_w}{W_w}
   =\epsilon^4\left[\frac1{30}-2\rho+C S(\tau)+O(\epsilon^2)\right].
 \tag{T2}
\]
The error is uniform in the word and its length. We will also need exact order for arbitrarily close transition values, for which an additive error estimate alone would be insufficient.

### The endpoints

Reflection \(x_1\mapsto x_1+\pi\) acts by \((-1)^j\) on \(e_j\) and interchanges the signs. Write \(v_+=\sum h_j e_j\). Its fixed point equations are
\[
 h_1(1+\epsilon^2 h_1)=r(h_1+1+\epsilon h_2/\sqrt2),\qquad
 h_j(1+\epsilon^2 h_1)=\lambda_j[h_j+\epsilon(h_{j-1}+h_{j+1})/\sqrt2]\quad(j\ge2).
\]
Thus
\[
 h_1=1+\epsilon^2/30+O(\epsilon^4),\quad
 h_2=\epsilon/(15\sqrt2)+O(\epsilon^3),\quad
 h_3=\epsilon^2/(2\cdot15\cdot511)+O(\epsilon^4).
\]
Indeed the second equation first gives the coefficients of \(h_2,h_3\), and substitution in the first gives the correction to \(h_1\). The Taylor coefficient of order \(k\) is supported on \(j\le k+1\) with \(j\equiv k+1\bmod 2\), by these recurrences. Contraction gives convergence in \(\ell^2\). By the opposite-sign identity (7) of [prediction.md](prediction.md),
\[
 \Delta_j=2h_j\frac{1-2\lambda_j+\epsilon^2 h_1}{1-\epsilon^2h_1}\quad(j\text{ odd}),
 \qquad \Delta_j=0\quad(j\text{ even}).
\]
Consequently
\[
 \Delta_1=2\epsilon^4(1/30-2\rho)+O(\epsilon^6),\qquad
 \Delta_3=4C\epsilon^2+O(\epsilon^4),\qquad
 \|\Delta_{\ge5}\|=O(\epsilon^4).                                  \tag{T3}
\]
At a near-touching first split, the third harmonic is much larger than the first.

### Pulling the forecast functional back through the observed signs

Start at \(z_0=y\) and set \(z_{i+1}=F_{\tau_i}z_i\). The derivative of \(A\circ F_w\) at \(y\) is a positive scalar \(c_w\) times a functional \(e_1+u\), using the real inner product and \(u\perp e_1\). To find \(u\), start with \(u^{(N)}=0\) and work backwards to \(u=u^{(0)}\). At step \(i\), with \(s=\tau_i\), \(U=u^{(i+1)}\) and \(U_1=1\), the map is
\[
 u^{(i)}_j=
 \frac{\lambda_j U_j+s\epsilon(\lambda_{j-1}U_{j-1}+\lambda_{j+1}U_{j+1})/\sqrt2}
 {r+s\epsilon\lambda_2 U_2/\sqrt2-s\epsilon^2\langle e_1+U_{\ge2},z_{i+1}\rangle},
 \qquad j\ge2.                                                     \tag{T4}
\]
This is the transpose derivative of (3) normalized at its first entry. The denominators are positive at small real strength. At zero strength this map contracts the transverse functional by at most \(a\). For small strength it preserves a fixed ball and contracts uniformly on it. These claims also hold for bounded initial states other than \(y\) in the invariant state ball.

The formulas extend analytically to a fixed complex neighborhood of \(\epsilon=0,\ |\rho|\le1\) using bilinear pairings. The state and functional recursions retain strict inward and contraction margins on fixed balls by continuity in operator norm. Hence the Taylor estimates and their \(\rho\) derivatives below are uniform in length, by Cauchy's estimate. Infinite reversed words also give analytic functionals by uniform convergence, since each extra step changes the result by a geometrically decaying amount.

In (T4) the constant coefficient in each transverse entry is zero. The first order enters only in entry 2. At second order only entry 3 can occur. The denominator is \(r+O(\epsilon^2)\), and the numerator changes index by at most one per factor of \(\epsilon\), giving
\[
 u_2=\frac{\epsilon}{\sqrt2}\sum_{i<N}a^i\tau_i+O(\epsilon^3),
 \qquad
 u_3=\frac{\epsilon^2}{2}S(\tau)+O(\epsilon^4),\qquad
 \|u_{\ge4}\|=O(\epsilon^3).                                       \tag{T5}
\]
In particular the second sign interaction comes from the two successive mode transfers \(3\to2\to1\) in the forward dynamics.

To convert this derivative to a gap, let \(q_w(z)\) be the product of successive normalizers \(1+s\epsilon^2 A\) along the orbit starting at \(z\). Products of the unnormalized linear density maps make \(q_w\) affine on starting states and \(A\circ F_w\) a ratio of affine functionals. Exactly,
\[
 A(F_w z)-A(F_w y)=c_w\,\frac{q_w(y)}{q_w(z)}
                          \langle e_1+u,z-y\rangle .              \tag{T6}
\]
The derivative of \(\log q_w\) is bounded by \(O(\epsilon^2)\) on the state ball, by summing the geometric state contraction. Hence \(q_w(y)/q_w(z)=1+O(\epsilon^2)\) there. In particular \(W_w=c_w(2+O(\epsilon^2))\) by the endpoint estimates. The exact sign of \(G_w\) is that of
\[
 g_\tau(\rho)=\frac{\langle e_1+u,\Delta\rangle}{2\epsilon^4}
     =1/30-2\rho+C S(\tau)+O(\epsilon^2).
 \tag{T7}
\]
This proves (T2). The analytic estimates give \(\partial_\rho g_\tau=-2+O(\epsilon^2)\) also for infinite \(\tau\), so each \(g_\tau\) has a unique zero \(R(\tau)\) in the window. For finite words reflecting all signs fixes the zero and the gap sign, which suffices to restrict to \(\tau_0=+\). The empty and one-sign words have exactly the same zero, since \(\Delta_2=0\) and a one-step pullback has no entries above 2.

## 2. Exact order and the dimension of the transition set

For reversed words beginning in \(+\), compare the remaining signs lexicographically, placing termination strictly between \( - \) and \( + \). **The roots \(R(\tau)\) are strictly increasing in this order.** This includes finite and infinite words. More quantitatively, for a first difference at index \(k\ge1\),
\[
 c_0(a-M\epsilon^2)^k\le |R(\tau)-R(\tau')|
                    \le C_0(a+M\epsilon^2)^k                      \tag{T8}
\]
with fixed positive constants.

Here is the uniform comparison. Work at common \(\rho\) and with a common starting state, so the forward states coincide until index \(k\). At that index subtract the two residual functionals in (T4), larger word minus smaller. By (T5) their difference \(D\) has \(D_2\asymp\epsilon>0\) and \(\|D_{\ge3}\|\le2\epsilon D_2\). Indeed the leading signed sum for a nonempty suffix has its first term of magnitude one and tail at most \(1/7\), and \(|S|\le256/1785\). The empty suffix gives zero.

For each common step of (T4) the difference \(D'\) satisfies
\[
 D'_2=(a+O(\epsilon^2))D_2,\qquad
 \left\|D'_{\ge3}-\frac{s\epsilon}{\sqrt2}D'_2 e_3\right\|
       \le (2b/a+O(\epsilon))\epsilon D'_2.                        \tag{T9}
\]
In fact the two denominators differ by \(O(\epsilon D_2)\). Their contribution to the difference is \(O(\epsilon^2D_2)\) in entry 2 and \(O(\epsilon^3 D_2)\) above it. The diagonal block above entry 2 has norm \(b+O(\epsilon^2)\) after normalization, and its off-diagonal perturbation has norm \(O(\epsilon)\). The remaining term there is the indicated transfer from entry 2. Since \(2b/a=1/16\), this proves invariance of the difference cone and \(sD'_3>\epsilon D'_2/2\).

The last common pullback has sign \(\tau_0=+\). Thus \(\langle D^{(0)},\Delta\rangle\) is strictly positive and comparable to \(\epsilon^3 D^{(0)}_2\) by (T3), where \(D^{(0)}\) denotes the final transverse difference. Dividing by \(2\epsilon^4\), iterating (T9), and using the uniform negative \(\rho\) derivative proves the order and (T8).

The extrema over infinite words are attained at \(+---\ldots\) and \(++++\ldots\). Their sums \(S\) are respectively \(-254/1785\) and \(256/1785\), yielding (T1) from (T7). Every finite root lies strictly between the extrema, and appending either sign gives roots on opposite sides. Infinite roots are precisely the accumulation set of finite roots by (T8) and compactness of the sign space. The infinite coding is a homeomorphism onto this Cantor set. Covering by cylinders for the upper bound and using fair binary masses for the lower bound in (T8) squeeze its dimension between
\[
 \frac{\log2}{|\log(a-M\epsilon^2)|}\quad\text{and}\quad
 \frac{\log2}{|\log(a+M\epsilon^2)|}.
\]
The limit \(1/3\) comes from the relative decay \(\lambda_2/\lambda_1=r^3\) at the central step.

## 3. From signed gaps to actual forecast geometry

If \(\rho\le\rho_L\), every finite gap is strictly positive, including at equality. Distinct histories separate at their first differing sign. If \(\rho\ge\rho_U\), every finite gap is strictly negative. Each hull is covered by its two child hulls and all diameters shrink uniformly, giving an interval.

For the converses two facts about nested intervals matter.

**Overlapping sibling hulls always have common forecasts.** Each child has between \(1/3\) and \(2/3\) of the parent width for small strength. To see this, apply (T6) at both endpoints of the child relative to the parent map. At zero strength the relative width is \(1/2\), with a uniform perturbation \(O(\epsilon^2)\) by (T5), the normalizer estimate, and the state equations. In particular the two sibling widths have ratio at least \(1/3\) in either order. Start with two intersecting sibling hulls. Split the longer of the current two intervals. Some child still intersects the other interval, since otherwise that interval must fit entirely in a central gap of relative size \(O(\epsilon^4)\) by (T2). Retain such a child. The shorter-to-longer ratio remains at least \(1/3\), and the product of the widths decreases by a factor at most \(2/3\). Both nested sequences converge to a common point, coded by pasts with different signs at the original split. For every \(\rho>\rho_L\) some nonempty finite prefix has negative gap, by approximation to the minimum infinite root. This proves the converse for injectivity.

**Long constant-prefix gaps are true holes.** For \(\rho<\rho_U\), all sufficiently long \(w=+^N\) have positive gaps. At any shorter ancestor \(+^j,\ j<N\), the rightmost point of its minus child is \(A(F_{+^j}y)\). Both gap endpoints at level \(N\) exceed this. Indeed for \(m=N-j\ge1\) the first coordinates of \(F_+^m x,F_+^m y\) exceed that of \(y\) by at least \(1/3\) for small strength, uniformly in \(m\), since the zero-strength differences are \(1-2^{-m}\) and coding is uniformly continuous in the parameters. The transverse differences are \(O(\epsilon)\), so the narrow cone of [prediction.md](prediction.md) preserves the inequality through the \(j\) common signs. Thus no outside cylinder can fill the gap. These distinct holes accumulate at the maximum by contraction, and reflection gives the other end. This proves the converse for interval support.

### Why the ambiguous probability cannot be updated on its own

Choose a nonempty prefix \(w\) with overlap. The common forecast just constructed has codes \(w+\cdots,w-\cdots\). Denote their states before applying the common prefix by \(x',y'\), respectively. Then
\[
 x'-y'=\Delta+h,\qquad h=(x'-x)+(y-y').
\]
Both terms in \(h\) are coordinatewise ordered differences, so \(h_1\ge0,\ \|h_{\ge2}\|\le M_1\epsilon h_1\). Use (T6) based at \(y'\) instead of \(y\). Equality of the forecasts says \(\langle e_1+u,\Delta+h\rangle=0\). By (T3) and (T5) the contribution from \(\Delta\) is \(O(\epsilon^4)\), whence \(h_1=O(\epsilon^4)\) and \(\|h_{\ge2}\|=O(\epsilon^5)\).

Reflect signs if necessary so the oldest sign of \(w\) is plus. Adding a new observed sign means appending that sign to the **reversed** word. Compare each such extension with termination via (T9), still based at \(y'\). The contribution from \(\Delta\) to the ordered difference is bounded below by a positive constant times \(\epsilon^3 D^{(0)}_2\). The error from \(h\) is \(O(\epsilon^5 D^{(0)}_2)\) since the functional differences have no first entry. Thus the two extensions give strictly opposite forecast orderings. Either next sign distinguishes the two pasts.

### A sharp finite prediction horizon

Let \(p(z)\) denote the forecast for past \(z\). Fix any signs \(s,t\), to be observed in that chronological order. Then
\[
                         z\longmapsto (p(z),p(tsz))
\]
is injective throughout the window. Indeed, take **any** two distinct pasts with equal current forecasts. Extract their maximal common prefix \(w\). The same decomposition \(\Delta+h\) and bounds apply since they used only equality and coordinatewise order. If \(w\) is nonempty, the comparison with termination in (T9) applies unchanged to the extension by both signs, since the difference already starts at the first added sign. If \(w\) is empty, equality says \((\Delta+h)_1=0\). By (T5) the two-step functional has \(u_3=\epsilon^2 a s t/2+O(\epsilon^4)\). Its pairing with the difference is \(2Ca s t\,\epsilon^4+O(\epsilon^6)\) by (T3) and the transverse bound on \(h\). This too is nonzero.

The pair is continuous, hence a homeomorphic coding of the compact past space onto its image. Erasing the latest sign there recovers the full binary shift even when the scalar support is an interval. Both coordinates are obtainable from the conditional law of the next three signs, since every finite continuation has positive probability. For sharpness, at \(\rho=R(\varnothing)\) the two inner endpoints \(x,y\) have \(\Delta_1=\Delta_2=0\). They give equal current forecasts and equal forecasts after either one sign by (T4), hence identical two-sign conditional laws. Their three-sign laws differ.

### Three signs suffice in a fixed neighborhood of the transition

There are \(\delta,\epsilon_0>0\) such that the full three-sign conditional law determines every past whenever \(|r-1/2|<\delta\) and \(0<\epsilon<\epsilon_0\). This includes fixed \(r>1/2\) where the scalar support is an interval for all sufficiently small strengths. Here we use all three consecutive conditional moments. For the predicted state \(v\) and future signs \(s_1,s_2,s_3\), they are
\[
\begin{aligned}
 \mathbb E[s_1\mid z]&=\epsilon^2 v_1,\\
 \mathbb E[s_1s_2\mid z]&=\epsilon^2 r(1+\epsilon v_2/\sqrt2),\\
 \mathbb E[s_1s_2s_3\mid z]&=\epsilon^4 r[(1+\lambda_2/2)v_1+(\lambda_2/2)v_3].
\end{aligned}
\]
These follow by integrating \(f,\ fKf,\ fK(fKf)\) against \(1+\epsilon v\) with the indicated readout powers. They recover \(P v=(v_1,v_2,v_3)\) by a triangular system.

For opposite initial signs consider the state difference \(H=v(z)-v(z')\). The functions \(H_1,H_3/\epsilon^2\) extend continuously to zero strength, and \(\|(I-P)H\|=O(\epsilon^3)\) uniformly. Indeed at each Taylor order \(k\), the state recurrence involves modes only through \(k+1\), and convergence on the compact past space is uniform by the same analytic contraction argument as before. At \(r=1/2,\epsilon=0\), the affine binary expansion has just one opposite-sign pair, up to exchange, with \(H_1=0\). These are the inner endpoints, whose \(H_3/\epsilon^2\) has nonzero limit by (T3). Compactness gives a uniform positive lower bound for \(|H_1|+|H_3/\epsilon^2|\) in some fixed neighborhood. Consequently \(\|P H\|\gtrsim\epsilon^2\) there and \(\|(I-P)H\|\le\|P H\|\) at every initial split.

Under any common sign the averaged derivative on the joining segment is \(K+O(\epsilon)\) on centered states. In this last cone the projected norm after the step is at least \((\lambda_3-O(\epsilon))\|P H\|\), and the complementary norm is at most \((\lambda_4+O(\epsilon))\|P H\|\). The uniform gap \(\lambda_3>\lambda_4\) preserves the cone and nonvanishing through all prefixes. Thus the three conditional moments code the past injectively.

## 4. A dimension bound even with reversals

Let \(L_N=\sum_{|w|=N}W_w\), counting any overlaps with multiplicity. The level average of \(S(\tau)\), weighted by \(W_w/L_N\), is \(O(\epsilon^2)\) uniformly in \(N\). To prove this, consider \(w=p s q\) and fix every sign except \(s\). We claim
\[
 W_{p s q}=c_p\,r W_q(1+O(\epsilon^2))
\]
uniformly. Indeed \(F_qv_\pm\) have narrow-cone difference, so \(W_{s q}=(r+O(\epsilon^2))W_q\) by the one-step derivative. For the remaining prefix \(p\), subtract (T6) at the two inputs \(F_{s q}v_\pm\). The scalar normalizer ratio differs from one by \(O(\epsilon^2)\) and has Lipschitz constant \(O(\epsilon^2)\). The linear factor on the difference is \(W_{s q}(1+O(\epsilon^2))\) by the narrow cone and \(\|u\|=O(\epsilon)\). This proves the claim. Each conditional sign mean given all other signs is therefore \(O(\epsilon^2)\), as is each pair correlation. Absolute summability of the coefficients of \(S\) yields the asserted average.

Summing the exact width recurrence and using (T2) gives
\[
 L_{N+1}/L_N=1-\epsilon^4(1/30-2\rho+O(\epsilon^2)).
\]
For fixed \(\rho<1/60\) this is bounded by some \(\eta<1\) at sufficiently small fixed positive strength. For \(s<1\) sufficiently close to one, \(2^{1-s}\eta^s<1\). The cover by level \(N\) hulls then satisfies
\[
 \sum_{|w|=N} W_w^s\le 2^{N(1-s)}L_N^s\longrightarrow0.
\]
The support has dimension below one. It is compact and perfect since each shrinking cylinder has distinct realized endpoints, so it is Cantor. The estimate is uniform on closed parameter subintervals below \(1/60\). In particular it applies above \(\rho_L\) on any fixed compact interval strictly between its limiting value and \(1/60\).

The [overlap analysis](overlap-law.md) gives the dimension for almost every parameter, including the disconnected upper regime. The existence of interior there remains open.
