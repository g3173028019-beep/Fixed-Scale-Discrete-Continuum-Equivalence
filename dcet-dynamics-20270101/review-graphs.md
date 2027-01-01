# Graph spectra across all charts

I checked [the rank spectrum](regularity.md), especially (R15)–(R21), and [the fixed-strength charts](interior.md), especially (11)–(17). I found no blocking error. Their estimates together give a stronger fixed-parameter conclusion. **Every chart has the same Hausdorff dimension on every chosen subset of the input graph, and the same pointwise exponents outside one zero-dimensional set.** This remains true at exceptional heat steps where the common dimensions may be unknown. The generic graph and chart formulas also hold along the critical curve.

## 1. Fixed-parameter transfer

Fix a sufficiently small positive cosine strength and any \(|\rho|\le1\). Write \(T_p(z)=\mathcal T_p(z)\) for a normalized chart with arbitrary finite or infinite reversed history \(p\). Use one of the following horizontal coordinates \(X\), fixed for the whole comparison.

* Stationary rank, with potential \(\psi_H=\psi\).
* Ordinary binary rank, with \(\psi_H=-\log2\).

Use the same one-sided convention for all charts. For \(v\) a word of length \(n\), define
\[
       L_v\asymp e^{S_n\psi_H},\quad
       a_v=e^{S_n\phi},\quad b_v=e^{S_n\xi},\quad
       d_v=b_v/a_v=e^{S_n\Delta},\qquad \Delta=\xi-\phi .
\]
Here \(L_v\) is the actual horizontal length and arbitrary tails in \([v]\) may be used in the other quantities, with bounded distortion. The vertical width of this cylinder in any chart is comparable to \(a_v\). Use \(\gamma=\chi_+/\lambda_+\) for the constant-tail exponent in these horizontal coordinates.

**Theorem.** There is one set \(Z\) of rank points of Hausdorff dimension zero, with graph image of dimension zero in every chart, such that the complement is a countable union of pieces on each of which the maps
\[
      (X(z),T_p(z))\longmapsto(X(z),T_q(z))
\]
are bi-Lipschitz simultaneously in all \(p,q\). The oscillation exponents \(H_p(x)\) coincide on the complement. In particular the dimensions of the graphs restricted to any fixed subset of ranks agree across all charts. The dimensions of their exponent-level graphs agree as well, with the usual zero-dimension convention for an empty set. This theorem concerns Hausdorff dimension. The box upper bounds still follow from the individual rectangle covers.

**Proof.** Let \(g(\omega)\) be the signed relative gap for a reversed word \(\omega\), including its extension to infinite words, as in (T6)–(T8) of [the transition proof](../dcet-fractals-chaos/transition.md). If the current \(\rho\) is a root for an infinite reversed word \(\tau\), declare a word \(v\) exceptional when its reversal equals the first \(|v|\) digits of \(\tau\) or their simultaneous reflection. There are at most two such words per level by the exact order of the roots. If there is no such \(\tau\), there are no exceptional words. Discard ranks with infinitely many exceptional prefixes, and all double-address ranks. This is \(Z\). The claimed zero dimensions follow from the exponentially shrinking horizontal and vertical widths and the two cylinders per level.

For every sufficiently long nonexceptional \(v\), uniformly in \(p\),
\[
                    |g((\operatorname{rev}v)p)|\gtrsim_\epsilon d_v.
                    \tag{G1}
\]
If there is no infinite root at this parameter, compactness and uniform convergence from long finite words give a positive lower bound. Otherwise reflect the word if needed so its first digit agrees with \(\tau\), and let \(k\) be the common length. Then \(1\le k<n\). The comparison in (T9) at the fixed parameter gives a normalized pullback difference with second entry of magnitude \(t_0\) and third entry of magnitude at least \(\epsilon t_0/2\). Pairing it with the difference of the inner endpoint states, whose second entry vanishes and whose third is \(4C\epsilon^2+O(\epsilon^4)\), gives magnitude \(\gtrsim\epsilon^3 t_0\). The root functional vanishes on this difference. The normalizer and width terms in (T6) are bounded above and below after removing the common derivative.

For clarity, \(t_0\asymp\epsilon d_u\) for \(u\) the length-\(k\) suffix of \(v\). This is the wedge calculation of [equation (14)](interior.md), now at the fixed inner endpoint instead of zero. The two residual functionals at the split have first entry one, second-entry difference comparable to \(\epsilon\), and wedge transverse remainder \(O(\epsilon^2)\). Their pullback through \(DF_u\) has wedge norm comparable to \(\epsilon a_u b_u\), and the first entries are comparable to \(a_u\). The change of initial state costs bounded factors by summable distortion of states and the two invariant slopes. The normalized wedge norm is comparable to \(t_0\) by (T9). Simultaneous reflection preserves the scales by cosine symmetry. Finally \(d_u\gtrsim d_v\) by uniform negativity of \(\Delta\) and bounded distortion. This proves (G1).

For a pair first separating after \(v\), the thin-cylinder bound of [§11](interior.md) gives, with \(\delta_p=|T_p(z)-T_p(z')|\),
\[
                           \delta_p\le C(\delta_q+b_v).
                           \tag{G2}
\]
It follows by comparing each chart to the empty chart. In particular it also applies to the two adjacent addresses of an internal rank boundary. At a nonexceptional word their jumps satisfy \(|J_{v,p}|\gtrsim b_v\) by (G1). Thus the absolute jumps in all charts are mutually comparable at those words.

Set \(\delta=|X(z)-X(z')|\). For \(\delta\ge b_v\), (G2) gives the required graph comparison. If \(\delta<b_v\), the two points are within \(\delta\) of the common boundary on their respective sides. By the endpoint-cylinder calculation [equation (R16)](regularity.md) the two vertical errors from the one-sided values are at most
\[
               C a_v(b_v/L_v)^\gamma=o(b_v)
                       \qquad (n\to\infty),                    \tag{G3}
\]
uniformly. To check the strict inequality of rates, the log of the ratio to \(b_v\) is
\[
          S_n\big((\gamma-1)\Delta+\gamma(\phi-\psi_H)\big)+O(1).
\]
Write \(c_H=41/14\) for stationary rank and \(27/14\) for binary rank. The order-\(\epsilon^2\) pair coefficients of \(\phi-\psi_H\) in [equation (13)](../dcet-fractals-chaos/dimensions.md) are all negative and sum to \(-c_H\). Hence \(\sup(\phi-\psi_H)\le c_H\epsilon^2+O(\epsilon^4)\), \(\gamma-1=c_H\epsilon^2/\log 2+O(\epsilon^4)\), and \(\Delta=-3\log2+O(\epsilon^2)\). The displayed potential is at most \(-2c_H\epsilon^2+O(\epsilon^4)\). This proves (G3).

At a sufficiently deep nonexceptional split the jump therefore gives \(\delta_p\gtrsim b_v\) for every \(p\) when \(\delta<b_v\). Equation (G2) now compares the two graph distances in both directions. Partition the surviving ranks by a depth beyond which all their prefixes are nonexceptional and by the prefix at that depth, increasing that depth to cover the uniform bounds above. This proves the countable bi-Lipschitz assertion.

For the pointwise statement, the fixed marker (R3) works for every chart, since the two oldest digits in the reversed gap test are fixed by appending the marker. Thus (R5) holds for each. At \(x\notin Z\), all sufficiently deep ancestral jumps are comparable between charts. If \(c_v\) approaches \(x\) while \(x\) is outside the rank cylinder of \(v\), then \(|x-c_v|\gtrsim L_v\). The marker jump in that cylinder for any other chart has magnitude \(\gtrsim a_v\ge c|J_{v,p}|\), at distance \(O(|x-c_v|)\) from \(x\). These comparisons in both directions and (R5) give identical oscillation exponents. Countable stability of Hausdorff dimension completes the proof.

## 2. Consequences for both horizontal coordinates and the critical curve

For binary rank replace \(\psi\) by \(\psi_H=-\log2\) in (R8)–(R12). The requisite inequalities (R9) hold because the constant and alternating order-two coefficients of \(\phi+\log2\) are \(-27/14\) and \(11/18\), and \(S=1+O(\epsilon^4)\). The full-shift equilibrium at \(t=0\) for this horizontal coordinate is the fair law. Horizontal cylinders have length \(2^{-n}\), and all boundary and forced-block estimates in (R15)–(R21) use precisely that length in place of stationary mass. In particular rank-level formula (R10) holds at every parameter for this coordinate too. The graph level formula (R12) holds for almost every parameter simultaneously over all chart histories, for either coordinate. The previous theorem provides simultaneity without a net over charts.

The same formulas and the dimensions in [Theorems 7 and 9](interior.md) also hold for almost every strength **along** \(r_M(\epsilon)\). Here are the details to avoid inferring anything about this curve from a planar full-measure statement.

* On compact subintervals of small positive strengths, [critical transversality (C6)](critical.md) is exactly the input needed in (R17). The nets used in (R17) and (R20) still have subexponential cardinality, since the potentials are continuous on the compact parameter ranges and have uniform Hölder bounds there. Therefore (R17) holds for almost every strength along the curve, simultaneously for these sample families. It concerns the empty chart, which differs from \(\pi\) by a bounded affine rescaling there. Consequently the graph-spectrum proof works along the curve. For the whole graph, the stopping-cover upper bound is \(1+\max(0,\beta(1))\), where \(P(\phi+\beta(1)\psi_H)=0\). The \(t=1\) equilibrium gives the matching lower bound by (R19) if \(\beta(1)>0\). This specializes to (17) for binary rank.
* For the metric of the **chart family**, use its two coordinates \((\pi,R)\) from (13) and the exact distance comparison (14) for \(R\) at every split. The lower graph estimate (R19) only uses a horizontal lower bound at those splits. Thus one may take the horizontal cost to be \(-S_n\Delta+O(1)\), independently of any rank presentation. At an ergodic Gibbs sample \(\eta\) it gives the lower local dimension
  \[
      G\left(\frac{h_\eta}{\chi_{2,\eta}-\chi_\eta},
             \frac{\chi_\eta}{\chi_{2,\eta}-\chi_\eta}\right)
       =\min\left(\frac{h_\eta}{\chi_\eta},
                  1+\frac{h_\eta-\chi_\eta}{\chi_{2,\eta}-\chi_\eta}\right).
  \]
  This is the smaller of the two rectangle-cover upper bounds since \(\chi_{2,\eta}-\chi_\eta>\chi_\eta\) in the window. The stationary law and the equilibrium of \(\phi+u\Delta\) with \(P(\phi+u\Delta)=0\) give the stated dimensions in the positive-pressure case. When \(P(\phi)\le0\) use the equilibrium of \(S\phi\) for the set bound. These are again compact Gibbs families for (R17). In particular the chart law has dimension one on the generic critical curve, while the chart set has dimension \(1+B\epsilon^4/(6\log2)+O(\epsilon^6)\), \(B=3-1/5+1/252\). Either graph over a rank line has dimension \(1+B\epsilon^4/(2\log2)+O(\epsilon^6)\) there.

## 3. Checks on the original arguments

* In (R19) minimization over \(0<j\le\Lambda_m\) gives precisely \(G\), with possible minima at the upper endpoint and at \(V_m\) if accessible. In the forced blocks the minus before the long plus run is prescribed. This prevents a split against another sampled code there, while still permitting a split for oscillation against arbitrary outside codes. The two lower bounds use different partner sets correctly.
* In the fixed-strength projective comparison the cross-ratio differential on the four second-mode coefficients equals \(1/(16\sqrt2)\). Projecting the denominator covector by \(Q_l\) leaves contraction \(1/16+O(\epsilon)\), strictly faster than the \(1/8+O(\epsilon^2)\) second-coordinate separation. The reversal of the leading minors follows from \(M'K=KM^*\) on finite principal blocks, without any inverse of the infinite heat operator.
* The small-interval induction uses one trim per intervening chart because the test interval then stays near the retaining endpoint down to width \(10h_j\). Its quantifiers remain essential. Neither this comparison nor (G1) establishes empty interior of an individual fixed-strength disconnected positive-pressure support.
