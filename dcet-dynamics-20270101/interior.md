# Superpolynomially small intervals and a binary family of fractal functions

The positive-length, disconnected cosine supports from the [December 31 overlap theorem](../dcet-fractals-chaos/overlap-law.md) have holes throughout every algebraic range of scales. The mechanism is a rigidity property of a continuous function determined by binary dynamics. A dyadic point and a rational point with a nonconstant periodic tail have different logarithmic slopes of this function. This prevents persistent alignment of holes with the overlaps that could hide them.

Conversely, the function determines its binary geometry. Sections 5–7 recover a full shift on a fat Cantor set of nowhere differentiable functions, characterize its exact affine copies, and compute the multiplicity of a single midpoint measurement. These functions are Taylor coefficients of normalized forecasts. Their dyadic gluing is exact at this order, even when the original forecast has holes.

At **fixed positive strength**, §§8–11 show that a cross-ratio of four actual forecasts determines the entire reversed prefix. A single regulated forecast function detects its exact restriction intervals and the pressure curve through its jumps. Almost every parameter above pressure zero gives graph dimension \(1+\mathcal P(\phi)/\log2\), including a range with zero ordinary derivative almost everywhere.

## Statement

Use the [transition notation](../dcet-fractals-chaos/transition.md), with newest symbol first,
\[
 r=\tfrac12+\tfrac12\epsilon^2+\rho\epsilon^4,\qquad
 |\rho|\le1,\qquad \rho\le\rho_U(\epsilon)-\eta
\]
for a fixed \(\eta>0\). Normalize each scalar cylinder image \(Y_w\) by the increasing affine map from its hull \(I_w\) to \([0,1]\), and call the result \(K_w\). This includes the entire support at the empty word. A hole below means an open interval disjoint from the stated set.

**Theorem 1.** Fix \(A>0\). There exist \(B<\infty,\ c>0,\ \epsilon_0>0\), depending only on \(A,\eta\), such that whenever \(0<\epsilon<\epsilon_0\), every interval of length \(t\in[\epsilon^A,1]\) contains a hole of \(K_w\) of length at least \(c\,t\epsilon^B\), uniformly in the prefix \(w\). Consequently
\[
 \sup_w\ \sup\{|J|:J\subset K_w\text{ an interval}\}
                       =o(\epsilon^A)\qquad\text{for every }A>0 .
\]
This replaces the earlier \(O(\epsilon^4)\) component bound [away from the upper endpoint](../dcet-fractals-chaos/interior.md). The new statement is uniform in the parameter and needs no typicality assumption. It applies in particular on any closed subwindow of the disconnected positive-pressure regime. An interval at a fixed strength is still possible as far as this argument goes. There is no uniformity asserted as \(\eta\downarrow0\).

The stronger local input allows arbitrary relative placements.

**Theorem 2.** Fix \(m\ge0\) and \(C\ge1\). For all sufficiently small strengths, every union
\[
               \bigcup_{i=1}^m (a_i+b_iK_{w_i}),
       \qquad a_i\in\mathbb R,\quad C^{-1}\le b_i\le C ,
\]
misses an interval of length at least \(c(m,C,\eta)\epsilon^{4m}\) in \([0,1]\). The copies use the same parameters. In particular any interval in the support requires a number of comparable cylinder images meeting it that tends to infinity as the strength tends to zero.

## 1. The binary deformation and its exact logarithmic slopes

For a tail \(z\) write \(x=x(z)=\sum_{j\ge0}(1+z_j)2^{-j-2}\). Let \(T_w(z)\) be the normalized forecast in \(K_w\). At any dyadic ambiguity retain both addresses. Uniformly over prefixes and tails,
\[
                 T_w(z)=x+\epsilon^2 H_w(x)+O(\epsilon^4),        \tag{1}
\]
where \(H_w\) are continuous functions of \(x\) in a precompact subset of \(C[0,1]\). In particular their second-order displacements agree for both binary expansions of every dyadic. Put
\[
 c_k=\tfrac12\,8^{-k}-2\,2^{-k}<0,\qquad
 E(v)=\sum_{0\le i<j<|v|} c_{j-i}v_i v_j .
\]
For a word \(v\) of length \(n\), write \(l_v\) for the left endpoint of its ordinary binary interval. The deformations satisfy
\[
 H_w(l_v+2^{-n}u)=H_w(l_v)+2^{-n}
         \big[(E(wv)-E(w))u+H_{wv}(u)\big].                    \tag{2}
\]

Here is a derivation. Write \(W_w=|I_w|\) in the scaled first coordinate and \(a_{w,s}=W_{ws}/W_w\). The normalized affine-fraction formula (T6) and the analytic contraction bounds in the [transition calculation](../dcet-fractals-chaos/transition.md) give uniform Taylor remainders for these ratios. In detail, the common first derivative factor cancels in each ratio, the remaining denominator is near \(2\), and the normalizer ratios are bounded on a fixed complex disk by summing log differences along contracting states. The functions are even in \(\epsilon\) by reflection of Fourier modes and the even dependence of \(r\).

For each finite word the coefficient of \(\epsilon^2\) in \(\log(W_w/W_\varnothing)\) is exactly \(E(w)\). Indeed follow the two constant endpoints through a word from oldest to newest. At each stage denote the first coordinates by \(A_+,A_-\), the second-mode coordinates by \(B_+,B_-\), and let \(D\) be the coefficient of \(\epsilon\) in \((B_+-B_-)/(A_+-A_-)\). Initially \(D=0\) by reflection. The heat update gives
\[
 D'=\tfrac18(D+s/\sqrt2),\qquad
 [\epsilon^2]\log\frac{A'_+-A'_-}{A_+-A_-}
         =sD/\sqrt2-s(A_+^0+A_-^0),
\]
where \(0\) denotes the constant coefficient and \(s\) is the next applied sign. The unit contribution from \(\log r\) cancels the constant from the normalizing denominator. At the application of sign \(v_i\), one has \(A_+^0+A_-^0=2\sum_{k=1}^{|v|-1-i}2^{-k}v_{i+k}\) for the word being applied, and \(\sqrt2 D=\sum_{k=1}^{|v|-1-i}8^{-k}v_{i+k}\). Summing gives the formula. Thus
\[
 a_{w,s}=\tfrac12+\epsilon^2sL_w+O(\epsilon^4),
 \qquad L_w=\tfrac12\sum_{k=1}^{|w|} c_k w_{|w|-k}.
\]
The exact child charts are \(a_{w,-}T_{w-}\) and \(1-a_{w,+}+a_{w,+}T_{w+}\) after deleting the first tail digit. Substitution gives (1) with
\[
 H_w(x)=-\sum_{j\ge0}2^{-j} L_{w v_j(x)}\,d(\{2^j x\}),
 \qquad d(u)=2\min(u,1-u),
\]
where \(v_j(x)\) is the first \(j\) signs of \(x\). The tent vanishes where the prefix changes. Each summand is continuous, the tails are uniformly small, and any fixed truncation is uniformly Lipschitz. The \(O(\epsilon^4)\) remainder follows by summing the one-step errors under child contractions bounded by \(2/3\). Applying the same exact chart identity to the whole prefix \(v\) yields (2).

**Slope invariant.** For any uniform limit \(H\) of these functions and any rational \(x\in(0,1)\), the following right limit exists,
\[
 \lim_{h\downarrow0}\frac{H(x+h)-H(x)}{h\log_2(1/h)}
        =\sum_{k\ge1}c_k\,\overline{z_jz_{j+k}}=:\Lambda(x),     \tag{3}
\]
where the bar denotes average over the eventual period in the binary expansion. In particular \(\Lambda(x)\ge\sum_k c_k\), with equality precisely at dyadics.

To see this, use the terminating expansion at dyadics. The fractional parts of \(2^n x\) are bounded away from \(1\). Thus \(x,x+h\) lie in a common closed dyadic interval of depth \(n=\log_2(1/h)+O_x(1)\), with \(2^{-n}/h\) bounded. By (2) the secant slope is \(E(v_n(x))+O_x(1)\), since the cross terms are bounded by \(\sum k|c_k|\). This bound passes to uniform limits for each fixed \(h\). Divide by \(\log_2(1/h)\) and use the periodic averages and summability. All coefficients are negative and the lag-one correlation is strictly less than one for any nonconstant periodic binary word. This proves (3).

**Rigidity.** Suppose \(H,\widetilde H\) are such limits, \(g(x)=a+bx\) with rational \(a,b\), \(b>0\), and
\[
            H(x)-b^{-1}\widetilde H(g(x))\quad\text{is affine}    \tag{4}
\]
on an open interval taken into \((0,1)\). Then \(b\) is an integer power of two and \(a\) is dyadic. In fact (3) implies \(\Lambda(x)=\Lambda(g(x))\) at all rationals there. Both \(g\) and its inverse preserve the local dyadics. Differences of consecutive fine dyadics show that \(b\) and \(1/b\) are dyadic rationals, and evaluating at a dyadic gives the translation. Such a map preserves the final digits of all sufficiently deep dyadic centers: their terminating expansions end in the same prescribed number of digits, since multiplication shifts the binary point and the translation has bounded denominator.

## 2. Removing a chart unless a large overlap intervenes

We use only the following geometric facts from (T2), (T7), (T8) of the [transition proof](../dcet-fractals-chaos/transition.md). All child widths are between \(1/3\) and \(2/3\) times the parent width and tend uniformly in ratio to \(1/2\). Each child retains the appropriate outer endpoint. Every sibling hull overlap has length at most \(C_0\epsilon^4\) times its parent width. There are \(L=L(\eta)\) and \(d_0=d_0(\eta)>0\) such that a prefix ending with \(L\) identical signs has a positive central gap at least \(d_0\epsilon^4\) times its width.

Prove Theorem 2 by induction with \(m=0\) immediate. Suppose it fails for \(m\). There is a sequence \(\epsilon_j\downarrow0\) and configurations whose largest missed interval is \(o(\epsilon_j^{4m})\). Discard any charts disjoint from \([0,1]\), taking a subsequence. Fewer than \(m\) charts already contradict the induction hypothesis. Take limits of translations \(a_{ij}\to a_i\), scales \(b_{ij}\to b_i>0\), and first variations \(H_{w_{ij}}\to H_i\). Some open subinterval of \((0,1)\) must lie inside the limiting hull of a chart, numbered \(1\). Write it as \(a_1+b_1 U\), \(U\subset(0,1)\) open.

Consider any dyadic center \(x=(2k+1)2^{-n-1}\in U\) whose \(n\)-digit parent \(v\) ends in \(L\) identical signs. Such centers of arbitrarily large depth are dense. Fix \(x\) before passing to the limit in \(j\). The first chart has a gap \(J_j\) at \(v\) with length \(h_j\asymp_x\epsilon_j^4\), inside \((0,1)\). This is a real hole of the first chart for large \(j\). At every strict ancestor of \(v\), the other child's limiting dyadic hull stays a positive distance from \(x\), since \(x\) is interior to the dyadic parent \(v\). Both endpoints of \(J_j\) have location
\[
                a_{1j}+b_{1j}(x+\epsilon_j^2 H_1(x)+o(\epsilon_j^2)).
                                                                    \tag{5}
\]

**Claim.** Eventually some sibling overlap in another chart meets \(J_j\) and has length at least \(4^{-m}h_j\).

Otherwise, start with \(J_j\) and process the other charts one at a time. In the current chart follow the only child hull meeting the remaining test interval, discarding the chart if none does, until either the current width is at most \(10h_j\) or both children meet the test interval. In the latter case with width \(>10h_j\), trim to an open subinterval of at least one quarter the current length meeting at most one child. This is possible since any overlap is shorter than \(4^{-m}h_j\), and previous charts have each trimmed at most once. If the chosen child still meets this subinterval, all test points in the child lie within \(2h_j\) of its inner endpoint: the test interval of length at most \(h_j\) met both children. At each further split of width \(>10h_j\), the child not retaining that endpoint stays at least a third of the width away. Thus no further trim is needed in this chart.

The remaining open interval has length at least \(4^{-(m-1)}h_j\). Each other chart can contribute there through at most one subchart of width between \(10h_j/3\) and \(10h_j\). After rescaling the test interval, these are again copies of the allowed form with uniformly comparable sizes. The induction hypothesis gives a hole of length \(\gtrsim h_j\epsilon_j^{4(m-1)}\gtrsim_x\epsilon_j^{4m}\), a contradiction. This proves the claim.

## 3. The required alignments contradict the slope invariant

For fixed \(x\) the overlap in the claim has bounded depth, since a depth-\(p\) overlap has length at most \(C C_0\epsilon_j^4(2/3)^p\). Along a subsequence for this \(x\), take one chart \(i\ne1\) and one fixed parent of that overlap. Its dyadic center \(y\) must be
\[
             y=g_i(x):=(a_1+b_1x-a_i)/b_i.
\]
The locations of the overlap endpoints have expansion (5) with \(i,y\) replacing \(1,x\). The gap and overlap meet, so
\[
 R_{ij}(x)+b_1H_1(x)-b_iH_i(g_i(x))\longrightarrow0,\qquad
 R_{ij}(x)=
 \frac{a_{1j}+b_{1j}x-a_{ij}-b_{ij}g_i(x)}{\epsilon_j^2}.         \tag{6}
\]

Before considering individual centers we may pass to a single subsequence on which, for each of the finitely many \(i\), the affine functions \(R_{ij}\) either converge in coefficients to \(R_i\), or their coefficient norm diverges and the normalized functions converge to a nonzero affine function. In the latter case at most one \(x\) can satisfy (6) along any further subsequence. Also, any \(g_i\) taking two dyadics to dyadics has rational coefficients, so irrational maps account for at most one center each. Finally a power-of-two dilation with dyadic translation cannot supply the claimed overlaps for any sufficiently deep candidate: the terminating expansion of \(y\) retains the last \(L+1\) bits of that of \(x\), including the final \(1\) of a center. Its parent therefore ends in \(L\) identical signs and has a **positive gap**.

After discarding these finite exceptions and shallow candidates, a dense set in \(U\) must be covered by the finitely many relatively closed sets
\[
 \{x\in U:g_i(x)\in[0,1],\
       R_i(x)+b_1H_1(x)-b_iH_i(g_i(x))=0\}
\]
for rational maps outside the power-of-two, dyadic-translation class. One set contains an open interval, on which (4) holds after shortening to avoid the endpoints. Rigidity rules out that map. This contradiction completes the induction.

## 4. From finitely many copies to every algebraic scale

Work in a normalized root chart and stop paths the first time the hull width is at most \(t\). Retain only paths whose hulls meet a test interval of length \(t\). At a branching vertex of width \(W\) both child hulls meet the interval. Points of the test interval inside either child are within \(t+C_0\epsilon^4 W\) of its inner endpoint. Until descendant width falls to \(3(t+C_0\epsilon^4 W)\), only the branch retaining this endpoint can meet the test interval. Consequently consecutive branching widths satisfy
\[
                         W'\le 3t+3C_0\epsilon^4 W.
\]
After \(q=\lceil A/4\rceil+1\) such transitions one has \(W'\le 6t\) for sufficiently small strength and \(t\ge\epsilon^A\). A fixed number of additional levels suffices to stop by the \(2/3\) contraction. Thus at most \(m(A)<\infty\) stopped hulls meet the interval, uniformly as \(\epsilon\downarrow0\). Their widths are in \([t/3,t]\). Rescale by \(t\), apply Theorem 2, and take \(B=4m(A)\). This proves Theorem 1, using any larger exponent in place of \(A\) for the little-oh conclusion.

The dimension and length statements of the earlier work concern a fixed positive strength. The new estimates compare a family of those exact experiments, all at positive microscopic spacing. They permit a fat Cantor support and also permit interval components below every algebraic scale. The unresolved issue is whether an unbounded number of overlapping charts can sustain interior at a fixed parameter.

## 5. The function family is a fat Cantor set carrying the full shift

In this and the next two sections write \(p=(p_1,p_2,\ldots)\) for the **reversed** prefix. Use \(\mathcal H_p=H_w\) when \(p=\operatorname{rev}w\), and allow arbitrary infinite \(p\) by taking uniform limits. Define
\[
 D_p=\sum_{k\ge1}p_k2^{-k},\quad E_p^*=\sum_{k\ge1}p_k8^{-k},
 \quad U_b(x)=\sum_{j\ge0}b^{-j}d(\{2^jx\}),
\]
stopping the first two sums at termination for a finite \(p\). The notation \(E_p^*\) is a digit sum, distinct from the pair energy \(E(v)\). The series in §1 gives the exact identity
\[
 \mathcal H_p(x)=\mathcal H_\varnothing(x)+D_p\,4x(1-x)
                              -\tfrac14E_p^* U_{16}(x).          \tag{7}
\]
Indeed in \(L_{wv}\) the contribution from \(w\) is
\(\tfrac14\,8^{-|v|}E_p^*-2^{-|v|}D_p\), and \(U_4=4x(1-x)\) by its two-branch recursion. This proves uniform convergence and shows that all infinite histories arise as limits of deep cylinders.

For \(J=[a,a+b]\) let
\[
 (\mathcal Z_J F)(x)=\frac{F(a+bx)-(1-x)F(a)-xF(a+b)}{b}.
\]
For the left and right half, write \(\mathcal Z_-\) and \(\mathcal Z_+\). By (2),
\[
         \mathcal Z_s\mathcal H_p=\mathcal H_{sp}.
\]
Two midpoint defects recover \(p\). Set \(M=\mathcal H_p(1/2)\) and \(M_s=(\mathcal Z_s\mathcal H_p)(1/2)\), for either sign. Then
\[
       M=D_p-E_p^*/4,\qquad
       M_s=\tfrac12 M+\tfrac{15}{32}s+\tfrac3{32}E_p^*.           \tag{8}
\]
Thus \(E_p^*\) is known. Its first differing digit dominates the entire later tail, including in comparisons with a terminating code. This gives an exact decoder even if an unknown affine function has been added, by taking midpoint defects relative to the appropriate chords. For the original normalized function, whose two endpoint values vanish, just the values at \(1/2\) and \(1/4\) suffice.

**Theorem 3.** The compact family \(\mathcal F=\{\mathcal H_p:p\in\{-,+\}^{\mathbb N}\}\) with the uniform norm is bi-Lipschitz to a positive-length Cantor subset of the line. Its one-dimensional Hausdorff measure is \(2\). Normalized length corresponds to the fair binary law. The two half-restrictions have disjoint images covering the family, and undoing the restriction is conjugate to the full one-sided shift. Both its topological entropy and the entropy for normalized length are \(\log2\).

For the metric assertion, (7)–(8) compare the distance above and below with \(|\Delta D|+|\Delta E^*|\). Both coordinates are nondecreasing in lexicographic order, so their sum parametrizes the family bi-Lipschitzly. The range of that sum is a Cantor set by the strict ordering of \(E^*\) and compactness. To compute length in the actual uniform norm, take a fixed \(n\)-digit cylinder of functions. Within it the diameters of \(D\) and \(E^*\) are \(2\cdot2^{-n}\) and \((2/7)8^{-n}\), respectively. Thus each depth-\(k\) descendant has diameter at most \(2\cdot2^{-k}+O(8^{-k})\) by (7). Its midpoint image is the whole interval of length
\[
                       2\cdot2^{-k}-\tfrac1{14}8^{-k}.            \tag{9}
\]
In fact the midpoint weights \(a_j=2^{-j}-8^{-j}/4\) are positive and each is less than the sum of its successors, so the child hulls cover, at every depth. Midpoint evaluation is \(1\)-Lipschitz. Summing the lower bounds (9) over disjoint compact descendants and using their diameters for an upper cover gives length \(2\cdot2^{-n}\) on taking \(k\to\infty\). This proves both length statements. Continuity, (8), and compactness give the asserted conjugacy.

Every individual \(\mathcal H_p\), including those for finite histories, is nowhere finitely differentiable and has graph of Hausdorff and box dimension one. Indeed, if it were differentiable at \(x\), the midpoint defects on the nested dyadic intervals at \(x\), divided by interval length, would tend to zero. These are the successive \(M\)'s in (8), and \(|M_s-M/2|\ge15/32-3/(32\cdot7)>0\). This argument includes one-sided derivatives at the exterior endpoints. Each level of the tent series has a bounded Lipschitz constant and a uniform bound \(O(2^{-j})\). Hence the modulus is \(O(h\log(2/h))\), giving the graph dimension by a square cover and projection to the horizontal axis.

## 6. Recovering the binary intervals without specifying their positions

The dyadics themselves admit a test using just the function. Write \(M_0=\sum c_k=-27/14\). For any \(\mathcal H_p\), a point \(x\in[0,1]\) is dyadic **if and only if**
\[
 \frac{\mathcal H_p(x+h)-\mathcal H_p(x)}{h}
                   -M_0\log_2(1/|h|)                            \tag{10}
\]
stays bounded as \(h\to0\) within the domain. At every other point this tends to \(+\infty\).

In fact for \(n=\lfloor\log_2(1/|h|)\rfloor\) the secant slope equals \(E(v_n(x))+O(1)\) uniformly. On a depth-\(n\) cell the function is a chord of slope \(E(v)+O(1)\) plus a remainder bounded by \(C2^{-n}\), by (2), also for limits. Neighboring cells have energies differing by \(O(1)\). Binary carrying flips an entire suffix and only cross terms change, by at most \(2\sum k|c_k|\). The secant intersects at most two cell interiors, proving the estimate. Now
\[
 E(v)-nM_0
    =2\sum_{\substack{i<j<n\\v_i\ne v_j}}|c_{j-i}|+O(1).
\]
The sum including the factor two is bounded above by the number of changes times \(2\sum k|c_k|\), and below by twice the number of changes times \(|c_1|\). It grows without bound precisely for non-eventually-constant expansions. This proves the test. More generally every existing logarithmic slope is the corresponding limiting pair-energy average. In particular an ergodic coding law gives the almost-sure slope \(\sum c_k\mathbb E(z_0z_k)\) by the ergodic theorem.

**Theorem 4.** For any finite or infinite \(p\), a nondegenerate interval \(J\subset[0,1]\) has \(\mathcal Z_J\mathcal H_p=\mathcal H_q\) for some finite or infinite \(q\) exactly when \(J\) is an ordinary dyadic cylinder. For the binary address \(v\) of that cylinder,
\[
                              q=(\operatorname{rev}v)p .
\]
Consequently proper exact copies of a function in itself, with this chord subtraction and scaling, occur precisely for purely periodic infinite histories. Their allowed depths are the multiples of the least period.

Indeed (10) shows that the affine parametrization \(x\mapsto a+bx\) and its inverse preserve dyadics locally. The difference argument after (4) implies \(b=2^{-n}\) and \(a\) dyadic, without any prior rationality assumption. If \(a\) is not an integer multiple of \(2^{-n}\), write \(a=m2^{-N}\) with \(m\) odd and \(N>n\). The leftmost subcell of depth \(N-n\) in the rescaled chart is the cell of index \(m\) at depth \(N\) in the original one. Their first reversed digits would have to be respectively minus and plus, which (8) forbids. The composition law for the chord-normalized restrictions is immediate, and (2) proves the converse and the digit formula. Thus the family detects its own exact restriction intervals. From any one function the accumulation set of its depth-going-to-infinity dyadic restrictions is all of \(\mathcal F\), by (7).

## 7. One midpoint versus the whole history

**Theorem 5.** A single midpoint ranges over \(I=[-27/28,27/28]\). Its law under normalized length on \(\mathcal F\) has density \(N(x)/2\), where \(N(x)\) counts the histories with midpoint \(x\). Almost every \(x\in I\) in length has finite multiplicity. Yet the set with continuum many histories is residual and has Hausdorff dimension exactly \(1/3\) in every nonempty open subinterval. The set of all infinite multiplicities has the same dimension.

Let \(I_v\) in this section denote the midpoint interval for prefix \(v\) of the reversed history. Let \(N_n(x)\) count these intervals at depth \(n\) containing \(x\). They cover their parents, so \(N_n\) increases to \(N\), interpreting infinite cardinalities as \(+\infty\). Every such prefix extends to a history and finitely many distinct histories separate at finite depth. By (9),
\[
             \int N_n=2-\tfrac1{14}4^{-n}\longrightarrow 2.
\]
The measures \(N_n(x)\,dx/2\) converge weakly to the midpoint law, since each interval contributes mass \(2^{-n}(1-O(4^{-n}))\) and their diameters tend uniformly to zero. Monotone convergence proves the density and almost-everywhere finiteness.

At the \(j\)-th digit, a parent's two midpoint intervals overlap about its center in an interval of radius
\[
                   \sum_{k>j}a_k-a_j=\tfrac3{14}8^{-j}.
\]
Infinite multiplicity requires membership in infinitely many such overlaps, by the integer increments of \(N_j\). Covering by \(2^{j-1}\) intervals at stage \(j\) gives the upper dimension \(1/3\).

For the reverse bound require, for every finite prefix \(v\) and every \(N\), that either \(x\notin I_v\) or \(x\) lies in the interior of an overlap at a descendant of \(v\) at digit \(j\ge N\). This is an open dense condition relative to \(I\). Indeed the descendant centers form a \(C2^{-j}\)-net in \(I_v\) by (9) and covering. The countable intersection is residual. At any such \(x\), every prefix compatible with \(x\) has an extension with two compatible children. Its compact fiber of histories therefore contains a full binary tree and has continuum cardinality.

For completeness, the intersection has dimension at least \(1/3\) inside every open interval of \(I\). Start with a closed subinterval there and enumerate the conditions. At stage \(k\) choose one common digit depth \(j_k\) satisfying the current requirement and so large that \(j_k/(k+\sum_{i<k}j_i)\to\infty\). In each current interval of length \(\ell\), take a subinterval of length \(\ell/4\) either inside the prescribed \(I_v\) or disjoint from it, using its two endpoints to partition. In the former case use the descendant net, in the latter an ordinary grid, to choose at least \(c\ell 2^{j_k}\) centers in the middle part with separation \(c2^{-j_k}\). The net assertion gives this by taking targets spaced by a large constant times \(2^{-j_k}\). Retain closed intervals of length \(c'2^{-3j_k}\) about them with \(c'\) small. These enforce the condition and stay in the parent.

Equal splitting gives each level-\(k\) interval mass at most \(2^{-j_k+2\sum_{i<k}j_i+O(k)}\), hence at most a constant times its length to any fixed power \(s<1/3\). For an intermediate test length \(r\) between consecutive construction lengths, a test interval hits at most two parents and at most \(C(1+r2^{j_k})\) children per parent. For \(r\le 2^{-j_k}\) use the child mass bound. Otherwise the fraction of each parent mass met is at most \(Cr/\ell\), giving \(O(r^s)\) by the parent bound. This proves the dimension claim.

Thus the fair symbolic entropy and the positive length of the function family coexist with topologically typical, metrically exceptional, complete failure of the single-midpoint decoder. A second midpoint resolves every one of these fibers.

## 8. At fixed positive strength a projective measurement recovers every chart

We now work with the original cosine forecasts at **one** sufficiently small fixed \(\epsilon>0\), throughout the window \(|\rho|\le1\), including the connected regime. Use binary tails as the chart domain so that both sides of any dyadic jump are kept. For finite reversed prefix \(p\) put \(\mathcal T_p=T_{\operatorname{rev}p}\). Denote four fixed tails by
\[
 z_0=-^\infty,\quad z_L=--+^\infty,\quad
 z_M=-+^\infty,\quad z_1=+^\infty .
\]
Their zero-strength binary positions are \(0,1/4,1/2,1\). For a chart set \(X_i=\mathcal T_p(z_i)\) and form the log cross-ratio \(R\), distinct from the parameter roots of the earlier transition calculation,
\[
 R(p)=\log\frac{(X_L-X_0)(X_1-X_M)}
                  {(X_M-X_0)(X_1-X_L)}.                         \tag{11}
\]
Here \(X_0=0,X_1=1\), so the two interior readings suffice. Even without normalization the same statistic works directly on four forecast values, since it is invariant under fractional linear changes of output.

**Theorem 6.** The charts extend by uniform convergence to all infinite reversed prefixes. The number \(R(p)\) strictly increases in lexicographic order, placing termination between minus and plus, on finite and infinite prefixes together. If \(p,q\) first differ after \(k\) common signs, then
\[
 c\epsilon^2(1/8-C\epsilon^2)^k
 \le |R(p)-R(q)|\le C\epsilon^2(1/8+C\epsilon^2)^k.              \tag{12}
\]
The closed family of infinite charts is conjugate to the full binary shift by undoing one normalized restriction. Its uniform metric is bi-Lipschitz equivalent at fixed strength to the Euclidean metric on **either** of the two pairs
\[
           (X_L,X_M),\qquad (\pi(p),R(p)),
           \qquad \pi(p)=A(v(p)).                              \tag{13}
\]
Here \(\pi(p)\) is the original scalar forecast in the scaled coordinate, with \(p\) now read as an ordinary newest-first tail. Being able to evaluate the chart on designated tails is part of this observation. The bare unlabelled scalar support provides no such evaluations.

### Cancelling the slowly varying denominator

Start the updates in order \(p_1,p_2,\ldots\) at state zero. Write \(\zeta_i\) for the reference state after \(i\) updates and \(P_i=DF_{p_{i+1}}(\zeta_i)\). At stage \(i\) let \(l_i=e_1+u_i\) be the pullback of the final first-coordinate derivative normalized to first entry one. Let \(b_i\) be the derivative of the logarithm of the remaining product of normalizers at \(\zeta_i\). For finite \(p\) their terminal values are \(e_1,0\), and the recursions are
\[
 l_i=\frac{P_i^*l_{i+1}}{(P_i^*l_{i+1})_1},\qquad
 b_i=B_i+P_i^*b_{i+1},\qquad
 B_i=\frac{p_{i+1}\epsilon^2 e_1}{1+p_{i+1}\epsilon^2 A(\zeta_i)}.
\]
These contract uniformly by (T4) and the state contraction. Hence the initial data converge for infinite prefixes and are continuous in the digits. We have \(u_i=O(\epsilon)\), \(b_i=O(\epsilon^2)\). At input zero the exact affine-fraction identity (T6) identifies chart values, up to a common increasing affine change, with
\[
                   F_p(v)=\frac{l_0(v)}{1+b_0(v)}.
\]
The endpoint difference is near two, proving convergence of the normalized charts. Here covectors act by real inner products.

Define \(Q_l b=b-b_1l\) for \(l_1=1\), and \(\beta_i=Q_{l_i}b_i\), where the subscript \(1\) in this definition refers to the first Fourier coordinate. Then
\[
               \beta_i=Q_{l_i}(B_i+P_i^*\beta_{i+1}).
\]
The norm of \(Q_{l_i} P_i^*\) on the transverse subspace is \(1/16+O(\epsilon)\) by the spectral gap. Since \(Q_{l_i}B_i=O(\epsilon^3)\), one has \(\|\beta_i\|=O(\epsilon^3)\).

Compare \(p>q\) in the common segment of length \(k\). The pullback difference estimate (T9) in the [transition proof](../dcet-fractals-chaos/transition.md), based on the common reference states, gives
\[
 t_i=(\Delta u_i)_2>0,\quad t_k\asymp\epsilon,\quad
 t_i=(1/8+O(\epsilon^2))t_{i+1},\quad
 \|(\Delta u_i)_{\ge3}\|\le2\epsilon t_i.
\]
The initial difference at the split uses (T5), also for termination. Subtracting the \(\beta\) recursions gives
\[
 \|\Delta\beta_i\|\le (1/16+O(\epsilon))\|\Delta\beta_{i+1}\|
                                             +C\epsilon^2 t_i .
\]
The strict comparison \(1/16<1/8\) and the bound at \(k\) imply
\(\|\Delta\beta_0\|\le C\epsilon^2 t_0\).

Postcompose \(F_p\) by \(x\mapsto x/(1-(b_0)_1 x)\). This leaves (11) unchanged and replaces \(F_p\) by \(G_p(v)=l_0(v)/(1+\beta_0(v))\). For each tail \(z\), write \(A^0(z)=2x(z)-1\) and \(B(z)=[\epsilon]v(z)_2\). The expansions \(v_2=\epsilon B+O(\epsilon^3)\), \(\|v_{\ge3}\|=O(\epsilon^2)\), together with the comparison of \(\beta\)'s, give uniformly
\[
 G_p(v(z))=A^0(z)+O(\epsilon^2),\qquad
 G_p(v(z))-G_q(v(z))=\epsilon t_0(B(z)+O(\epsilon^2)).
\]
The second-coordinate recursion \(B(sz)=(B(z)+sA^0(z)/\sqrt2)/16\) yields
\[
 B_0=B_1=1/(15\sqrt2),\quad
 B_M-B_0=-1/(8\sqrt2),\quad B_L-B_0=-9/(128\sqrt2).
\]
The differential of (11) at \((-1,-1/2,0,1)\) on this vector equals
\[
             \tfrac83(B_L-B_0)-2(B_M-B_0)=1/(16\sqrt2).
\]
Therefore \(R(p)-R(q)=\epsilon t_0(1/(16\sqrt2)+O(\epsilon^2))\), proving strict order and (12). This cancellation matters at arbitrarily long common prefixes: the discarded component of \(b_0\) can vary much faster in size than the measured difference.

### Recovering the chart metric and the shift

Put \(d_p=(b_0)_1\). For any tail state \(v=v(z)\) write \(G=G_p(v)\) and \(G_j=G_p(v(z_j))\) for the endpoints. The exact normalized value is
\[
        \mathcal T_p(z)=\frac{G-G_0}{G_1-G_0}\,
                                     \frac{1+d_pG_1}{1+d_pG}.
\]
All \(G\)'s vary by at most \(C|R(p)-R(q)|\) between charts. At the middle tail the partial derivative of this expression in \(d_p\), with \(G\)'s fixed, is \(1/2+O(\epsilon^2)\). Since (11) is uniformly Lipschitz in the normalized pair, it follows that
\[
 \|\mathcal T_p-\mathcal T_q\|_\infty
 \asymp |\Delta X_L|+|\Delta X_M|
 \asymp |\Delta R|+|\Delta d|.
\]
Finally \(d_p=\epsilon^2\pi(p)/r\) exactly. For a finite prefix the unnormalized density updates are \(M_s=K(1+s\epsilon f)\), with parentheses denoting multiplication. The linear functional giving the total normalizer has representing vector \(g=M_{p_1}^*\cdots M_{p_k}^*1\). Since \(K M_s^*=M_s K\), one has \(Kg/\langle g,1\rangle=1+\epsilon v(p)\) for the finite prediction initialized at zero. Differentiating the normalizer on \(1+\epsilon v\) at zero gives \(d_p=\epsilon\langle g,e_1\rangle/\langle g,1\rangle\), proving the identity because \(Ke_1=re_1\). It passes to infinite \(p\). This proves (13).

Restricting \(\mathcal T_p\) to tails beginning with \(s\) and normalizing by the endpoints of that restriction yields \(\mathcal T_{sp}\), first for finite histories and then for infinite ones. Compactness and (12) give a homeomorphic coding, establishing the shift assertion. No Taylor approximation replaces the output in this theorem.

## 9. The exact chart dimension uses an exponent difference

Write \(\phi,\xi\) for the first and second log contractions of the [scalar](../dcet-fractals-chaos/dimensions.md) and [exterior-square](../dcet-fractals-chaos/typical-update.md) calculations, with stationary means \(-\chi,-\chi_2\), and write \(h\) for the entropy of the stationary signs. Let \(\Delta=\xi-\phi\), uniformly \(-3\log2+O(\epsilon^2)\). As above the parameters are fixed unless an almost-everywhere statement explicitly varies \(\rho\).

**Theorem 7.** The projective coordinate \(R\) of infinite histories has a regular Cantor image of dimension the unique \(s\) with \(\mathcal P(s\Delta)=0\) at every parameter. Its stationary law is exact dimensional of dimension \(h/(\chi_2-\chi)\). For Lebesgue-almost every \(\rho\) at each sufficiently small fixed strength, the family of normalized charts in the uniform metric has Hausdorff dimension
\[
 D_{\rm chart}=
 \begin{cases}
   S,\quad\mathcal P(S\phi)=0,&\mathcal P(\phi)\le0,\\
   1+u,\quad\mathcal P(\phi+u\Delta)=0,&\mathcal P(\phi)>0 .
 \end{cases}
\]
Its stationary law is exact dimensional with dimension
\[
             \min(1,h/\chi)+(h-\chi)_+/(\chi_2-\chi).
\]
The chart expressions are upper bounds at every parameter, with the law bound interpreted as an almost-sure upper local bound. Compared with [the predictive-state formula](../dcet-fractals-chaos/state-dimension.md), saturation of the scalar dimension changes the leading slope to one third in place of one quarter. Concretely, if \(A=2\rho-1/30\), \(B=3-1/5+1/252\) and \(g(x)=\min(x,0)+\max(x,0)/3\), the set and law expressions are respectively
\[
        1+\epsilon^4g(A)/\log2+O(\epsilon^6),\qquad
        1+\epsilon^4g(A-B/2)/\log2+O(\epsilon^6).
\]

### Matching reversed and forward scales

For a finite word \(v\) of length \(k\) and any infinite \(z\) beginning in \(v\), set \(a_v=\exp S_k\phi(z),\ b_v=\exp S_k\xi(z)\), up to bounded distortion. If \(p,q\) have longest common prefix \(v\), we claim
\[
                 |R(p)-R(q)|\asymp\epsilon^2 b_v/a_v .           \tag{14}
\]
First take \(P=DF_{\operatorname{rev}v}(0)\) on centered states. Pull the two residual covectors at the split back through \(P^*\). The first components of the resulting covectors have size \(\asymp a_{\operatorname{rev}v}\). The norm of their wedge is \(\asymp\epsilon\, a_{\operatorname{rev}v} b_{\operatorname{rev}v}\): before pullback their wedge has \(e_1\wedge e_2\) component of magnitude \(t_k\asymp\epsilon\) and transverse remainder \(O(\epsilon t_k)\). These comparisons use the invariant narrow cones of the derivative and its exterior square. In detail \(Pe_1\) and \(\bigwedge^2P(e_1\wedge e_2)\) have transverse slopes \(O(\epsilon)\) and leading components comparable to the two respective scale products. Pairing gives the lower bounds, and the operator norms give the upper bounds by the triangular estimate in [the predictive-state proof, §2](../dcet-fractals-chaos/state-dimension.md). Starting at zero instead of an invariant tail costs a bounded factor, since the differences of states, then slopes and log factors, are summable. Dividing the wedge by the two first components gives the wedge of the normalized \(l_0\)'s, of norm comparable to \(t_0\). The comparison of \(R\) in §8 now gives (14) with the reversed word.

For reversal, let \(M=M_{v_1}\cdots M_{v_k}\) on the full space including the constant mode \(e_0=1\). The leading principal \(d\)-minor of the centered derivative \(DF_v(0)\), \(d=1,2\), is the leading principal \((d+1)\)-minor of \(M\) divided by \(M_{00}^{d+1}\), by the Schur complement of \(M_{00}\). These principal minors agree for \(v\) and \(\operatorname{rev}v\): the reversed product \(M'\) satisfies \(M'K=KM^*\). On the first finitely many coordinates this identifies the principal blocks by transpose and diagonal similarity. Only the finite diagonal block is inverted. Therefore \(a_v\asymp a_{\operatorname{rev}v}\) and \(a_vb_v\asymp a_{\operatorname{rev}v}b_{\operatorname{rev}v}\), proving (14).

### Covering and slicing

Equation (14) gives the Cantor dimension directly. On histories, first-difference distances \(\exp(\sup_{[v]} S_k\Delta)\) define an ultrametric with child ratios bounded strictly between zero and one, by negativity and bounded distortion. The Gibbs mass for \(s\Delta\) is comparable to the \(s\)-th power of this distance scale, giving Ahlfors regularity. The stationary mass has exponential rate \(-h\) at typical histories and the distance rate is \(\chi-\chi_2\). This proves the first assertions for every parameter.

By (13) a chart cylinder is represented in the plane inside a rectangle of lengths \(O(a_v)\) and \(O(b_v/a_v)\). One ball of the larger scale or \(O(a_v^2/b_v)\) balls of the smaller scale suffice. The pressure sums for these covers give the stated set upper bound. Restricting to typical cylinders of mass \(\exp(-k(h+o(1)))\) gives the respective law bounds \(h/\chi\) and \(1+(h-\chi)/(\chi_2-\chi)\). To pass from counts to upper local bounds, a cover of at most \(e^{k(c+\delta)}\) balls at a typical exponential radius loses at most \(e^{-k\delta}\) mass on balls carrying less than \(e^{-k(c+2\delta)}\). Enlarge surviving balls by a factor two about their covered points, use summability, and let \(\delta\downarrow0\).

For matching lower bounds, in the subcritical cases project to \(\pi\) and apply the [overlap theorem](../dcet-fractals-chaos/overlap-law.md). In the supercritical cases use either the stationary law or the equilibrium of \(\phi+u\Delta\). The latter depends analytically on the parameter locally and has \(h_\nu=\chi_\nu+u(\chi_{2,\nu}-\chi_\nu)>\chi_\nu\). For both laws, at almost every parameter, the scalar projection is absolutely continuous and conditional cylinder information has rate \(h_\nu-\chi_\nu\), by [the fiber theorem](../dcet-fractals-chaos/fiber-information.md) and its analytic Gibbs extension in [the predictive-state proof, §3](../dcet-fractals-chaos/state-dimension.md). Hence (14) gives conditional exact dimension \((h_\nu-\chi_\nu)/(\chi_{2,\nu}-\chi_\nu)\) in the \(R\) coordinate. Adding one is justified by restricting to bounded scalar densities and a uniform conditional ball estimate \(r^s\) for any smaller exponent \(s\), then exhausting and differentiating in the plane. Indeed on each restriction a planar ball of radius \(r\) meets a scalar interval of length \(2r\) and each nonempty restricted slice has mass at most \((2r)^s\). This proves the lower bounds, and substituting the [pressure and entropy expansions](../dcet-fractals-chaos/overlap-law.md) gives the stated leading terms.

The function family in Theorem 3, the projective coordinate in Theorem 6, and the full chart in Theorem 7 retain the same binary deletion dynamics. Their metrics need not give the same dimensions. In particular the normalized length law of the infinitesimal family is the fair symbolic law, distinct from the stationary sign law used in Theorem 7.

## 10. A single actual function recovers the pressure and the dyadic geometry

Render \(\mathcal T_p\) on \([0,1]\) using the binary coordinate \(x(z)\), with the terminating expansion at interior dyadics and the unique endpoint expansions. This gives a regulated function \(F\), right-continuous except for the endpoint convention. Its completed list of **one-sided values** includes both expansions at dyadics. No vertical segments are added. In this section \(p\) can be any finite or infinite reversed prefix, including the empty one. Throughout the window at every sufficiently small positive strength, the following assertions hold.

**Theorem 8.**

1. A subinterval \(J\) gives another chart, after increasing affine reparametrization of \(J\) and normalization by its two interior-facing endpoint values, exactly when \(J\) is a dyadic cylinder. For its binary word \(v\), the resulting chart is \(\mathcal T_{(\operatorname{rev}v)p}\). This includes all exact self-copies, which therefore detect pure periodicity as in Theorem 4.
2. For each \(q>0\), the \(q\)-variation \(\sup_{\text{partitions}}\sum|F(x_{i+1})-F(x_i)|^q\) is finite exactly when \(q>S\), where \(\mathcal P(S\phi)=0\). The same criterion holds for summability of the \(q\)-th powers of the jumps. More precisely, writing \(j_v\) for the signed jump at the center of the binary interval \(v\),
\[
             \sum_{|v|=n}|j_v|^q\asymp_q
                   \epsilon^{4q}\exp(n\mathcal P(q\phi)),
                   \qquad n\ge 2 .                              \tag{15}
\]
Thus one function determines the entire positive pressure curve, including the part where first-coordinate projection has saturated. When \(S<1\), \(F\) is a pure jump function of bounded variation. At \(S=1\) its total variation is already infinite.
3. No finite nonzero derivative exists anywhere. There is a threshold \(\rho_F(\epsilon)\) above the interval threshold such that \(F'=0\) at Lebesgue-almost every domain point below it. At and above it there is no finite derivative at Lebesgue-almost every point. The threshold is
\[
         \rho_F=\frac1{60}+\frac14
               \left(\frac43-\frac2{15}+\frac1{252}\right)
                    +O(\epsilon^2).                             \tag{16}
\]
In particular the disconnected positive-pressure functions have zero derivative almost everywhere and infinite total variation. The domain measure here corresponds to fair binary digits, irrespective of the actual stationary sign law.

### Recognizing the subintervals

Continuity of the symbolic chart implies ordinary continuity at every nondyadic. The jump at the center of \(v\) is the width of its restricted chart times the relative signed gap for reversed prefix \((\operatorname{rev}v)p\). The width is strictly positive by the child ratio bounds. The exact root test (T7)–(T8) passes to infinite reversed prefixes by continuity and the uniform positive normalizer bounds. At each depth \(n\ge1\), at most two of the \(2^n\) centers can have zero jump. Indeed one root value determines its reversed word up to simultaneous sign reflection among words of that fixed positive length, or among infinite words. Thus there are jumps even at parameters where the support fills an interval.

Suppose a parametrization \(x\mapsto a+bx\) gives another chart as in part 1. It and its inverse take jumps to jumps in the respective interiors. There are pairs of consecutive dyadic centers at every sufficiently fine depth in any chosen open subinterval for which both jumps are nonzero. Subtract their dyadic images. This forces \(b\) and \(1/b\) to be dyadic rationals and then \(a\) dyadic. The parity argument of Theorem 4 now applies verbatim, using the fixed-strength decoder (11) instead of (8). Restricting in two stages with interior-facing endpoint conventions is the same as restricting once. This proves part 1.

### Jumps and variation

Let \(W_v(p)\) be the restricted width. Bounded distortion gives \(W_v(p)\asymp a_v\) uniformly, by taking the ratio \(W_{wv}/W_w\) in (34) of the [overlap theorem](../dcet-fractals-chaos/overlap-law.md), then passing to limits. All jumps are bounded by \(C\epsilon^4 W_v(p)\). For each parent \(u\), compare \(v=u++\) and \(v'=u-+\). Their reversed words start with \(++\) and \(+-\), respectively. The quantitative root separation (T8) bounds the distance between their roots below by a fixed constant. At least one has distance from the chosen \(\rho\) bounded below, and (T6)–(T7) give a jump of magnitude at least \(c\epsilon^4 W_u(p)\). Summing this comparison two levels back and using the pressure partition bounds gives (15), including an upper bound with the same exponential rate.

Any finite set of jumps can be approached by disjoint partition increments, so divergent jump sums force infinite variation. Conversely assign each increment of a partition to the longest common binary prefix of its endpoints. Its magnitude is bounded by that cylinder width. Each prefix is used at most once because an increasing partition can cross its child boundary only once, with the fixed expansion convention. Thus the variation is bounded by \(\sum_v W_v(p)^q\), finite for \(q>S\). For \(S<1\) the sum of widths on level \(n\) tends to zero. Subtract all jumps of depths less than \(n\) from an increment by partitioning at those centers and using one-sided values. The residual is bounded by the level-\(n\) width sum, proving the pure jump assertion.

### Differentiation

If a finite derivative \(d\ne0\) existed at \(x\), the two interior-facing endpoint values on a nested depth-\(n\) cell at \(x\) would differ by \(d2^{-n}+o(2^{-n})\), by passing to one-sided limits. All other values inside the same cell differ from their affine approximations by \(o(2^{-n})\) uniformly. Normalization would give charts converging uniformly to the identity \(z\mapsto x(z)\). Yet the collection of finite and infinite charts together is compact by the pullback contraction, and every one has nonzero jumps. This is impossible.

Let \(\lambda\) denote the fair Bernoulli law and \(\chi_f=-\int\phi\,d\lambda\). Almost every binary coordinate \(x\) has typical cylinder rates and terminal runs of length \(O(\log n)\) at level \(n\), by summability of the fair tails. If \(\chi_f>\log2\), then for \(|h|\asymp2^{-n}\) the coordinates \(x,x+h\) share at least \(n-O(\log n)\) initial signs. Indeed crossing a coarser grid boundary requires an equally long near-terminal constant run, as seen by first using a cell depth \(n-2\). Their values differ by at most \(\exp(-n\chi_f+o(n))\). This gives derivative zero.

For \(\chi_f<\log2\), the ratios \(W_{v_n}(p)/2^{-n}\) along typical paths tend to infinity and exclude derivative zero by the same endpoint argument. At equality put \(U=\phi+\log2\), of zero fair mean. The asymptotic variance of \(U\) is positive for small fixed strength. To see this, (13) of the [dimension calculation](../dcet-fractals-chaos/dimensions.md) gives in the Hölder norm
\[
       \phi=-\log2+\epsilon^2\sum_{k\ge1}c_k z_0z_k+O(\epsilon^4),
       \qquad \operatorname{Var}_{\rm as}(U)
            =V\epsilon^4+O(\epsilon^6),\quad
       V=\sum c_k^2=\frac43-\frac2{15}+\frac1{252}.
\]
Here the distinct sign pairs are orthogonal. The zero-mean exponential-moment argument of [the critical integrability proof, §4](../dcet-fractals-chaos/overlap-review.md) gives \(\sup_n S_n U=\infty\) almost surely. Explicitly, boundedness above is shift invariant. Were it almost sure, \(\exp(t S_nU/\sqrt n)\) would have limsup at most one for fixed \(t>0\), with uniformly bounded second moments by the Gibbs partition estimate at \(2t/\sqrt n\). Its expectations have liminf at least \(c\exp(t^2\operatorname{Var}_{\rm as}(U)/2)\) by the same estimate at \(t/\sqrt n\), a contradiction for large fixed \(t\). Thus the endpoint ratios are unbounded at equality too.

Finally \(\mathcal P(\phi)=(2\rho-1/30)\epsilon^4+O(\epsilon^6)\). Taylor expansion about the constant potential gives \(\mathcal P(\phi)=\log2-\chi_f+V\epsilon^4/2+O(\epsilon^6)\), with uniform first derivatives in \(\rho\). The unique crossing is (16). This derivative criterion applies simultaneously to all \(p\), since the width comparisons are uniform.

## 11. Scalar saturation creates excess graph dimension

The preceding jump theorem works even if the scalar dimensions at exceptional parameters are unknown. A complementary generic statement concerns the actual planar graph over binary input. The two conventions of keeping or omitting the second dyadic value change only countably many points.

**Theorem 9.** At each fixed sufficiently small positive strength, for almost every \(\rho\) in the whole window, **simultaneously for all finite and infinite \(p\)**,
\[
 \dim_H\operatorname{graph} F
 =\dim_B\operatorname{graph} F
 =1+\frac{\max(0,\mathcal P(\phi))}{\log2}.                      \tag{17}
\]
The upper bound holds at every parameter, so equality below and at pressure zero is unconditional. In the disconnected positive-pressure regime, almost every parameter therefore gives a graph of dimension strictly above one whose ordinary derivative vanishes almost everywhere. The excess comes from multiplicity in the fibers of the forecast.

At mesh \(2^{-n}\), cover each depth-\(n\) cylinder by \(O(1+2^n W_v(p))\) squares. Summing gives the upper box bound, and horizontal projection gives the lower bound one.

Suppose \(\mathcal P(\phi)>0\). First take the empty prefix, so the vertical coordinate is affine in \(\pi(z)\). Sample tails with the equilibrium probability \(\nu\) of \(\phi\), which satisfies \(h_\nu-\chi_\nu=\mathcal P(\phi)>0\). By the same analytic Gibbs form of the [fiber theorem](../dcet-fractals-chaos/fiber-information.md) used in §9, almost every parameter gives an absolutely continuous vertical law with conditional cylinder information rate \(\mathcal P(\phi)\). In the binary horizontal coordinate the conditional dimension is \(\mathcal P(\phi)/\log2\). Indeed the level-\(n\) intervals have width \(2^{-n}\). At \(\nu\)-typical points the distance to both exterior endpoints is at least \(2^{-n-o(n)}\), because runs starting there are sublinear by exponential run tails and summability. The latter follows also directly from the Gibbs property: both conditional one-digit probabilities after any prefix are bounded below. These typical points have full conditional mass in almost every slice. Comparing balls at the two indicated scales proves the conditional dimension. The bounded-density slicing argument of §9 gives the lower bound in (17) on every full-\(\nu\)-mass set of the graph.

To transfer the conclusion simultaneously, write \(z,z'\) for two tails, \(v\) their common prefix of length \(n\), and \(\delta v_{\rm state}=v(z)-v(z')\) for the difference of the two predicted states. The thin-cylinder estimate of [the predictive-state proof, §2](../dcet-fractals-chaos/state-dimension.md) gives
\[
           \delta v_{\rm state}=(\pi(z)-\pi(z'))(e_1+u)+O(b_v),
           \qquad \|u\|=O(\epsilon).
\]
Indeed the cylinder lies within \(O(b_v)\) of a line with that slope. The normalized fractional formula of §8 has derivative along this slope bounded above and bounded strictly away from zero on the common state ball, with uniformly bounded full derivative. Integration on the joining segment yields for every \(p\)
\[
 c|\pi(z)-\pi(z')|-Cb_v
 \le|\mathcal T_p(z)-\mathcal T_p(z')|
 \le C|\pi(z)-\pi(z')|+Cb_v .
\]
Here \(b_v\le C\,2^{-3n}\) for sufficiently small strength. Exhaust a full-\(\nu\)-mass subset by the sets on which every run starting at position \(k\ge N\) has length at most \(k\). For two distinct tails in the same such set,
\(|x(z)-x(z')|\ge c_N2^{-2n}\). Indeed after the first unequal signs, approaching the common dyadic boundary on either side requires a run of the opposite sign, bounded by \(n+O_N(1)\). Thus \(b_v\le C_N|x(z)-x(z')|\). On each exhaustion set the change from the empty-prefix graph to **any** other chart graph, keeping the horizontal coordinate, is bi-Lipschitz. The lower dimension of their countable union transfers to every chart at the very same parameter. This proves (17).

The graph and the family of charts answer different questions. Equation (17) quantifies the fractal geometry of the response to a varying binary input. Theorem 7 measures the set of possible response functions in the uniform norm. The transfer from symbolic dynamics requires the cosine forecast law and the stated binary presentation. Entropy of an abstract shift alone does not specify either metric.
