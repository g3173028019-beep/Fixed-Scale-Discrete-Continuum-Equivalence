# The pressure boundary has zero length

Use the cosine forecast in the window \(r=1/2+\epsilon^2/2+\rho\epsilon^4\), with sufficiently small positive \(\epsilon\), and the normalized forecast charts of [the first interior note, §§8–10](interior.md). Write \(\Sigma=\{-,+\}^{\mathbb N}\). A chart \(\mathcal T_p:\Sigma\to[0,1]\) corresponds to a finite or infinite **reversed prefix** \(p\), and \(K_p=\mathcal T_p(\Sigma)\). The empty prefix gives the full scalar support up to affine change. The statement below concerns **every** parameter at critical pressure.

**Theorem A.** Whenever \(\mathcal P(\phi)=0\), equivalently \(S=1\), one has
\[
                        |K_p|=0
              \qquad\text{for every finite or infinite }p.
\]
All these supports are Cantor sets. In particular the positive-length conclusion above pressure zero, which holds for almost every parameter, cannot be extended to equality. Combined with the separate [all-parameter dimension theorem](critical2.md), this gives dimension-one Cantor sets of zero length throughout the pressure boundary. The zero-length proof is independent of that theorem. The argument does not establish empty interior at positive pressure.

Positive length would make the limiting charts exact measure partitions. A density blow-up then produces an interval in a chart admitting perturbations of both signs. On an interval, the infinitesimal motion of two colliding codes is incompatible with such a two-sided family of partitions. The proof varies the reversed prefix at a single fixed parameter. It requires no generic transversality assumption. Corollary A1 extends the obstruction to finite-state restrictions. Theorems B and C quantify the transition in a family of exact experiments, with the integrated correlation growing like \(\min(\log(1/t),1/\delta)\) at resolution \(t\) and positive pressure offset \(\delta\) in the \(\rho\) coordinate.

## 1. Critical pressure forces an exact partition if any chart has positive length

Put \(A_v(p)=\operatorname{diam}\mathcal T_p(v\Sigma)\) for finite words \(v\), with \(A_\varnothing=1\), and write \(\bar v\) for the reversal of \(v\). The normalized restriction is \(\mathcal T_{\bar v p}\), so the restricted image is an increasing affine copy of \(K_{\bar v p}\) with ratio \(A_v(p)\). The [width comparison](../dcet-fractals-chaos/overlap-law.md) and bounded distortion give
\[
 A_v(p)\asymp a_v=\exp(S_{|v|}\phi(z)),\qquad z\in[v],\qquad
 1/3\le A_{vs}(p)/A_v(p)\le2/3 .
\]
These estimates hold first on finite prefixes and then by continuity, uniformly in \(p,v\). At pressure zero the equilibrium measure \(\nu\) of \(\phi\) therefore satisfies \(\nu[v]\asymp A_v(p)\). In particular \(\sum_{|v|=n} A_v(p)\asymp1\).

If any finite chart has positive length, the level-\(n\) covers supply words \(v_n\) with \(|K_{\bar v_n p}|\ge c>0\). A convergent subsequence gives a positive-length infinite chart. Here length of a compact image is upper semicontinuous under uniform convergence of charts, by outer regularity.

On the space of infinite reversed prefixes put
\[
       L(p)=|K_p|,\qquad
       \mathcal L H(p)=\sum_{s=\pm} A_s(p)H(sp).
\]
The weights are Hölder by the contracting pullbacks of [§8](interior.md). Since \(\mathcal L^n1=\sum_{|v|=n} A_v\asymp1\), there is a strictly positive continuous eigenfunction \(h\) with \(\mathcal L h=h\). Indeed take a uniformly convergent subsequence of the Cesàro means of \(\mathcal L^n1\), which are uniformly positive, bounded and equicontinuous by summing the variations of the logarithmic weights.

Assume some chart has positive length. The upper semicontinuous function \(L/h\) on infinite histories has positive maximum \(\lambda\). Since \(L\le\mathcal L L\), both children of a maximizer maximize too. Its descendants are dense, and upper semicontinuity now implies
\[
                     L(p)=\lambda h(p)\quad(p\in\Sigma).            \tag{A1}
\]
Every infinite chart consequently partitions its length exactly over the two children. All incomparable cylinder images meet in sets of length zero. Except on a null set every point of \(K_p\) has a unique address. For every \(p\in\Sigma\), every cylinder image has length at least \(c A_v(p)\), with \(c>0\) allowed to depend on the fixed experiment.

## 2. A density blow-up produces an interval with a two-sided parameter

Fix an infinite \(p_0\) and radius \(t>0\). Stop words the first time \(A_v(p_0)\le t\). For \(x\in K_{p_0}\) retain all stopped hulls meeting \([x-t,x+t]\). Each has width in \([t/3,t]\) and lies in \([x-2t,x+2t]\). By (A1) and almost disjointness their number is bounded independently of \(x,t\).

We ensure that none of the limiting charts is indexed by an eventually constant sequence. Sample \(x\) with normalized length on \(K_{p_0}\). For a fixed word \(d\) of length \(l\), once \(t\) is sufficiently small, the probability that some retained \(v\) satisfies \(\bar v p_0\in[d]\) is at most
\[
                 C(2/3)^l .                                      \tag{A2}
\]
Indeed such a word ends in \(\bar d\), and its probability of retention is at most \(Ct\). For \(v=u\bar d\), the product comparison \(A_v(p_0)\asymp A_u(p_0)a_{\bar d}\) puts the eligible \(u\)'s in a fixed-factor band of widths about \(t/a_{\bar d}\). Any branch passes through only a bounded number of vertices in this band. Summing \(\nu[u]\asymp A_u(p_0)\) gives a bounded sum, proving (A2).

Cover the countably many eventually constant sequences by cylinders \([d_j]\) for which the sum of the bounds (A2) is below \(1/2\). Choose \(t_n\downarrow0\) sufficiently small that the first \(n\) exclusions apply, and choose \(x_n\) avoiding those bad events with
\[
            |[x_n-t_n,x_n+t_n]\setminus K_{p_0}|=o(t_n).
\]
Such a choice is possible by the density theorem, since the probability of relative loss above \(1/n\) tends to zero at each fixed \(n\). Rescale these intervals to \([-1,1]\). Along a subsequence the finite lists of retained affine charts have constant cardinality, convergent translations and scales in \([1/3,1]\), and convergent reversed histories. Their limits avoid all the excluded cylinders because cylinders are clopen. The limiting finite union of compact images covers \([-1,1]\), as any missed open interval would contradict the density estimate. Some chart in the union thus has interior. Its index \(p\) has infinitely many signs of each kind, and can be approached in lexicographic order from either side.

## 3. Straightening the chart motion

Use the covectors from [the projective measurement proof](interior.md). At reference state zero let \(l_p=e_1+u_p\) be the normalized first-coordinate pullback, \(b_p\) the logarithmic normalizer derivative and \(\beta_p=b_p-(b_p)_1l_p\). Write
\[
        G_p(z)=\frac{l_p(v(z))}{1+\beta_p(v(z))},\qquad
        t=t(q,p)=(u_q-u_p)_2 .
\]
This is the Möbius correction of the raw chart. Each \(\mathcal T_p=m_p\circ G_p\) for an increasing fractional linear map whose derivative and inverse derivative are uniformly bounded on the chart range. The maps \(m_p\) depend continuously on \(p\). The pullback comparison gives
\[
 \operatorname{sgn}t=\operatorname{sgn}(q-p),\quad
 \|u_q-u_p\|\le C|t|,\quad \|\beta_q-\beta_p\|\le C\epsilon^2|t|,   \tag{A3}
\]
using lexicographic order. In particular the two quotients on the state ball defining \(G_q,G_p\) differ in \(C^1\) norm by \(O(|t|)\). Their difference quotients restricted to the compact state set are uniformly bounded and equicontinuous.

For infinite \(p\), lift **unnormalized Lebesgue length** on \(\widehat K_p=G_p(\Sigma)\) to a measure \(\mu_p\) on \(\Sigma\) via the almost-everywhere unique inverse. Such an inverse is Borel, for example by choosing the least address in each compact fiber. By (A1) and the bounded Möbius change, \(\mu_p\) has full support. The crucial comparison is
\[
        (1-C|t|)\mu_p\le\mu_q\le(1+C|t|)\mu_p                    \tag{A4}
\]
for all sufficiently close \(q,p\). In particular the larger first-coordinate variation of \(b_q-b_p\) does not enter this estimate.

To prove (A4), denote the hull width of \(G_p(v\Sigma)\) by \(\widehat A_v(p)\). Its two endpoint states have difference in the narrow first-coordinate cone from [the prediction proof](../dcet-fractals-chaos/prediction.md). On this cone the state quotient for \(G_p\) has derivative bounded below by a positive multiple of the norm on positively oriented vectors. Integrating along the endpoint segment and using (A3) gives
\[
               \widehat A_v(q)/\widehat A_v(p)=1+O(|t|)
\]
uniformly over all \(v\). Furthermore
\[
          \mu_p[v]=\widehat A_v(p)\lambda h(\bar v p)(1+o(1))
                          \quad(|v|\longrightarrow\infty).
\]
Indeed the ratio of length to hull width in the normalized chart is exactly \(\lambda h(\bar v p)\). Applying \(m_p^{-1}\) to that small hull changes the ratio by \(1+o(1)\) uniformly, by bounded distortion tending to one. Since \(h(\bar v q)/h(\bar v p)\to1\) uniformly, summing these inequalities over arbitrarily fine descendants of any fixed cylinder proves (A4). Approximation by cylinder unions extends it to measures.

## 4. Every collision has a strictly oriented relative velocity

Fix distinct \(z,z'\) with \(G_p(z)=G_p(z')\). Then
\[
                \frac{G_q(z)-G_q(z')}{t(q,p)}                   \tag{A5}
\]
has a fixed sign for all \(q\ne p\) sufficiently near \(p\), and its absolute value is bounded away from zero. Both the sign and the lower bound may depend on the pair. We give details because varying the heat time would not suffice here.

Let \(v\) be the longest common prefix of the two tails. Exchange them so the first unequal digits are plus and minus. Before the common updates their state difference is \(\Delta+h_0\) in the notation of [the transition proof, §3](../dcet-fractals-chaos/transition.md). Here \(\Delta\) is the difference of the two inner endpoint states. By coordinatewise order \(h_0\) lies in the positive narrow cone. Equality of the outputs says that their difference pairs to zero with the normalized first-coordinate pullback for reversed prefix \(\bar v p\), based at the minus-side state. Thus, by (T3)–(T6),
\[
      (h_0)_1=O(\epsilon^4),\quad \|(h_0)_{\ge2}\|=O(\epsilon^5),
      \quad \Delta_2=0,\quad
      \Delta_3=4C_*\epsilon^2+O(\epsilon^4),\quad
      \|\Delta_{\ge4}\|=O(\epsilon^4),                            \tag{A6}
\]
with \(C_*>0\) from (T2). These estimates pass from finite to infinite reversed histories by the contracting recurrence.

Replace \(\bar v p\) by \(\bar v q\) at this same base state. Write \(D\) for the difference of the normalized pullbacks, new minus old. The shared portion of the histories includes at least one sign when \(q\) is sufficiently close. By (T9), \(D_1=0\), \(D_2\) has the sign of \(t\), \(\|D_{\ge3}\|\le2\epsilon|D_2|\), and
\[
          D_3/D_2\ \text{has the sign of }(\bar v p)_1,\qquad
                        |D_3/D_2|\ge\epsilon/2.
\]
Consequently \(\langle D,\Delta+h_0\rangle/D_2\) has fixed sign and magnitude comparable to \(\epsilon^3\).

We also have \(|D_2|\asymp_v |t|\). Indeed if \(u\) is the common reversed segment of \(p,q\), the wedge estimate in [§9, proof of (14)](interior.md) gives \(|t|\asymp\epsilon b_u/a_u\), where here \(b_u=\exp S_{|u|}\xi\) is the second contraction scale. At the other base state the same estimate gives \(|D_2|\asymp\epsilon b_{\bar v u}/a_{\bar v u}\). The proof works unchanged on the invariant state ball, since changing the starting state costs bounded distortion in the products of the two leading derivative scales. Quasi-multiplicativity gives the comparison for fixed \(v\).

Finally (T6) for the normalized restriction to \(v\Sigma\) multiplies the pairing with the new pullback by positive factors bounded above and below. Returning to \(G_q\) multiplies by the parent width \(A_v(q)\) and a bounded positive Möbius secant factor. The old pairing is zero. All factors except \(A_v(q)\) are uniformly comparable to one, and \(A_v(q)\ge3^{-|v|}\). This proves (A5), including when \(v\) is empty.

## 5. Two one-sided inequalities preclude an interval

Take the index \(p\) obtained in §2. Suppose the open interval \(J\) lies in \(\widehat K_p\). Choose sequences \(q\to p\) from the two sides. By (A3) pass to subsequences on which \((G_q-G_p)/t\) converges uniformly on \(\Sigma\) to continuous functions \(V_+\) for \(t>0\) and \(V_-\) for \(t<0\). We do not need these functions to agree. By (A5), for distinct addresses of any common output their two velocity differences are strictly nonzero and have the **same** sign.

On \(J\), let \(v_\pm(y)\) denote the values of \(V_\pm\) at the almost-everywhere unique address. For \(f\ge0\) smooth with compact support in \(J\), (A4) implies
\[
       \int f(G_q)\,d\mu_p
               \le (1+C|t|)\int f(G_q)\,d\mu_q
               \le (1+C|t|)\int_J f(y)\,dy .
\]
At \(q=p\) the left side equals \(\int_J f\). Subtract, divide by \(t\), and pass to the one-sided limits to obtain
\[
        \int_J f'v_+\le C\int_J f,\qquad
        \int_J f'v_-\ge-C\int_J f .
\]
Equivalently \(v_+(y)+Cy\) is almost everywhere nondecreasing and \(v_-(y)-Cy\) is almost everywhere nonincreasing. This follows by smoothing the distributional inequalities on compact subintervals and passing to Lebesgue points.

If some \(y\in J\) had two addresses \(z,z'\), approximate each by addresses of points in the full-measure subset of \(J\) where both monotonicities and uniqueness hold. This is possible inside arbitrarily deep cylinders of the two addresses, since all have positive length and their widths shrink. The two sequences of points tend to \(y\). Passing to a subsequence and interchanging \(z,z'\) if necessary, the first points are strictly to the left of the second ones. Continuity on the address space forces
\[
                   V_+(z)\le V_+(z'),\qquad V_-(z)\ge V_-(z').
\]
This contradicts (A5). Thus every point of \(J\) has exactly one address. On a nondegenerate closed subinterval of \(J\), the inverse is continuous by compactness of its preimage. This embeds an interval into a totally disconnected space, a contradiction.

The contradiction proves Theorem A. Perfection follows from shrinking cylinders with two distinct realized endpoints. The pressure-negative case already has zero length by the cylinder sum bound. Together they give a fixed-parameter necessary condition for any positive-length chart in the window, namely **strictly positive pressure**.

### A finite-state obstruction even when the full pressure is positive

**Corollary A1.** At any parameter in the window, let \(X\) be a binary subshift of finite type. If its restricted pressure \(\mathcal P_X(\phi)\le0\), then \(|\mathcal T_p(X)|=0\) for every finite or infinite chart \(p\). Thus no positive-length subset, even in the supercritical regime, can be lifted into a countable union of finite-prefix translates of finite-type systems of nonpositive pressure. In particular the obstruction includes the exact equality of entropy and contraction at the restricted equilibrium law.

Here is the adaptation of the proof. A finite directed graph path eventually stays in one strongly connected component, so countably many prefixes reduce to the irreducible case. Strictly negative pressure is immediate by the width sum. At zero pressure use the irreducible Gibbs law on \(X\), with \(\nu[v]\asymp a_v\) for admissible words. The estimate also holds at a period greater than one by grouping a period of symbols and using the finitely many cyclic classes. Work over histories \(p\) in the reversed two-sided extension, with \(K_p\) restricted to future tails compatible with \(p\). Compatibility depends on a fixed finite initial part of \(p\). For any starting chart, even an incompatible one, a positive-length image of \(X\) produces a positive-length compatible limiting chart by passing to limits along long prefixes of \(X\), as in §1.

Use full cylinder widths but only allowed transitions in \(\mathcal L\). The sums \(\mathcal L^n1\) stay bounded above and below, since the compatible future languages have Gibbs mass uniformly bounded below over finitely many states. Equicontinuity and the maximum principle work unchanged, with irreducibility giving dense descendants. For §2 exclude the countable collection of histories having only one side of lexicographic approach in the reversed shift. Each is an extreme point of a cylinder there. The shift has no isolated points since pressure zero and strictly negative contraction potential force positive entropy in the irreducible component. Estimate (A2) still holds by the restricted Gibbs comparison. In (A4) the ratio of restricted length to **full** hull width is again \(\lambda h(\bar v p)\). Nearby histories have identical allowed futures, and after appending any common word this remains true. All velocity estimates use the unrestricted charts on these futures. The same two-sided contradiction therefore applies.

## 6. Exact mean correlation growth along the pressure boundary

We now vary the positive strength along the analytic critical curve \(\rho=\rho_P(\epsilon)\). Let \(I\) be any nondegenerate closed interval of strengths sufficiently small and bounded away from zero. Let \(\nu_\epsilon\) denote the equilibrium probability of \(\phi_\epsilon\) on this curve, and let \(\sigma_{\epsilon,p}=(\mathcal T_p)_*\nu_\epsilon\). This auxiliary law is chosen to measure the geometry of the support. It is different from the law of stationary observations.

**Theorem B.** For every fixed finite or infinite reversed prefix \(p\), uniformly in its choice,
\[
      \int_I \frac1t\iint_{\lvert x-y\rvert\le t}
           d\sigma_{\epsilon,p}(x)d\sigma_{\epsilon,p}(y)\,d\epsilon
                       \asymp_I \log(1/t)\qquad (t\downarrow0).    \tag{B1}
\]
For almost every strength on this curve, for each \(\tau>0\),
\[
             \mathcal H^{g_\tau}(K_p)=\infty,\qquad
       g_\tau(t)=t\log(1/t)(\log\log(1/t))^{1+\tau}               \tag{B2}
\]
at small \(t\). The measure \(\sigma_{\epsilon,p}\) has local dimension one almost everywhere. The exceptional strength set may depend on \(p\). In particular these conclusions hold simultaneously for all finite charts at almost every strength. By Theorem A these Cantor sets have zero ordinary length at **all** strengths on the critical curve.

### Transversality when pressure is kept zero

Consider two tails \(x,y\) starting with plus and minus, respectively. For common word \(w\) of length \(k\ge2\), put
\[
        D(\epsilon)=\mathcal T_{\bar w p}(x)-\mathcal T_{\bar w p}(y).
\]
The original difference is \(A_w(p)D\). The signed gap \(g\) of \(\mathcal T_{\bar w p}\) satisfies
\[
           g=C_*\epsilon^4 S_{\rm pair}(\bar w p)+O(\epsilon^6)
\]
by (T2) and \(\rho_P=1/60+O(\epsilon^2)\). The notation \(S_{\rm pair}\) denotes the sign sum of (T2), with weights \(a=1/8,b=1/256\). Its first term has magnitude \(1/8\), and the total absolute weight of the others is at most \(256/1785-1/8<1/8\). The analytic estimates give the differentiated expansion with remainder \(O(\epsilon^5)\).

Write \(D=g+E_++E_-\), where \(E_\pm\ge0\) are inward distances of the two points from the appropriate inner endpoints. Each \(E\) is zero identically for an endpoint tail. Otherwise, following that endpoint until the first departure gives \(E\) as a product of \(l\) child width ratios and a factor in \([1/3,1]\). The latter is a normalized endpoint distance after the departure. By uniform even analyticity of the ratios and chart values, all these factors have logarithmic derivatives \(O(\epsilon)\). Thus
\[
              |E'|\le C\epsilon E(1+|\log E|),
\]
using \(E\le(2/3)^l\). Whenever \(|D|\le c\epsilon^4\) for a sufficiently small absolute \(c>0\), the gap is negative and \(E_\pm=O(\epsilon^4)\). Therefore \(D'\le-c'\epsilon^3\) by the expansion for \(g\). On \(I\) this gives constants \(c_I,C_I>0\) with
\[
      |D|\le c_I\ \Longrightarrow\ D'\le-c_I,\qquad
      |D'|\le C_I,\qquad
      |(\log A_w(p))'|\le C_I(1+k).                              \tag{B3}
\]
The near-zero set is an interval or empty. This proof does not require a uniform separation of the empty- and one-digit roots from pressure zero.

## 7. Summing probabilities at different collision parameters

The parameter in a pair estimate can depend on the pair. A direct supremum over the whole parameter interval would introduce a growing factor. The exponential localization of the collision near the first unequal signs avoids this loss.

Fix lengths \(k\ge2,m\ge1\) and consider words \(w,u,v\) of lengths \(k,m,m\), with \(u,v\) starting in plus and minus. Complete the last two words to tails by fixed representatives \(x,y\). For triples whose \(D\) takes a value in \([-c_I/4,c_I/4]\), choose the clipped root \(\theta_*\in I\) minimizing \(|D|\), either a genuine zero or an endpoint. If two triples share the first \(j\) available signs in each of \(\bar w,u,v\), their functions \(D\) differ uniformly by \(O_I(\kappa^j)\) for some \(\kappa<1\). Exhausted words must coincide. This follows from the exponential forgetting of both the state and the normalized chart pullbacks. By (B3),
\[
                  |\theta_*-\widetilde\theta_*|
                                  \le C_I\kappa^j .              \tag{B4}
\]
For large \(j\) both minimizing points belong to the near-zero interval for the same function. If the minima differ, order the two points. The function minimized at the left one is nonpositive there unless it is a genuine zero, and the function minimized at the right one is nonnegative there unless it is a genuine zero. The derivative bound between them gives (B4). Small \(j\) are covered by increasing the constant.

For any subset of these triples,
\[
       \sum_{w,u,v}\nu_{\theta_*}[w]\,\nu_{\theta_*}[u]\,
                         \nu_{\theta_*}[v]\le C_I .              \tag{B5}
\]
In fact \(|\partial_\epsilon\log\nu_\epsilon[a]|\le C_I(1+|a|)\) on \(I\) by the analytic Gibbs bound of [the fiber proof, §2](../dcet-fractals-chaos/fiber-information.md), applied along this analytic curve. Generate the three words in order \(\bar w,u,v\), revealing one more digit of each unfinished word simultaneously at each stage. At a partial specification of depth \(j\) choose the clipped root of any admissible completion. Use this **same** parameter for all child probabilities at that node, taking the product of the corresponding conditional probabilities under three independent Gibbs samples, the first read backwards. Backward probabilities are ratios of suffix masses by invariance. At a node with no admissible completion choose any parameter. These choices define a probability on all leaves. Along an admissible leaf the logarithm of the factor at stage \(j\) differs from that using its final \(\theta_*\) by at most \(C_I(j+1)\kappa^j\), by (B4) and the cylinder derivative estimate. Summation is bounded independently of the lengths. The fixed-parameter product telescopes to the summand of (B5), proving it.

The same argument provides a uniform lower bound for this sum when every extension of a specified fixed initial block of the three strings is included and has a genuine root in \(I\). The probability of that block is bounded below by positivity and compactness. All its continuation probabilities sum to one.

## 8. Proof of the mean correlation and gauge estimates

Choose \(N\asymp\log(1/t)\) large enough that \((2/3)^N\le t/10\). In estimating pairs one can replace length-\(N\) words by representatives, enlarging the distance cutoff to \(2t\) for the upper bound, or shrinking it to \(t/2\) for the lower bound. For the upper bound one may first condition both samples to belong to the same depth-two cylinder, summing over those cylinders with an absolute constant. Indeed, split the measure into four parts and use a grid of mesh \(t\). The total pair probability is at most three times the sum of squared grid masses, by comparing neighboring cells. Each square is at most four times the sum of the four constituent squares, and pairs in the same cell have distance at most \(t\). This reduction gives common prefix length \(k\ge2\) throughout.

At each parameter the total mass of pairs agreeing through the first crossing of \(A_w(p)\le Nt\) is \(O_I(Nt)\). This follows by summing squared stopped cylinder masses, each mass \(O_I(Nt)\) by criticality. Every other pair has a longest common word \(w\), \(2\le k=|w|<N\), with \(A_w(p)>Nt\). For each representative pair \(wu,wv\) under consideration, \(|A_w(p)D|\le 2t\) implies \(|D|\le 2/N\). By (B3) it restricts the parameter to distance \(O_I(1/N)\) of the clipped root. On this interval the width and the cylinder masses of lengths at most \(N\) are within fixed factors of their values at \(\theta_*\). Thus the allowed parameter set has length at most \(C_I t/A_w(p;\theta_*)\). Its integrated pair mass is bounded by
\[
 C_I t\,
 \frac{\nu_{\theta_*}[wu]\nu_{\theta_*}[wv]}{A_w(p;\theta_*)}
     \asymp_I t\,\nu_{\theta_*}[w]\nu_{\theta_*}[u]\nu_{\theta_*}[v],
\]
by the Gibbs property at pressure zero. The sums over each \(k\) cost \(O_I(t)\) by (B5). This proves the upper side of (B1).

For the lower side, choose \(\epsilon_0\) interior to \(I\) and any infinite reversed prefix starting with opposite signs. Its two child hulls overlap strictly by the sign calculation in §6. The children have a common actual value by the [nested hull argument of the transition proof, §3](../dcet-fractals-chaos/transition.md), which applies unchanged to infinite charts since their child ratios and gap bounds are uniform. Thus some two tails starting in opposite digits give \(D(\epsilon_0)=0\) for this chart. By (B3) they give opposite strict signs at two nearby parameters inside \(I\). Exponential forgetting now supplies fixed initial blocks of \(\bar w,u,v\) for which **all** completions have roots between these two parameters, independently of \(p\).

Take all such triples with \(k\) at least the block length and \(k\le c_0\log(1/t)\) for a sufficiently small fixed \(c_0>0\), with \(m=N-k\). The bound \(A_w(p)\ge3^{-k}\) ensures \(t/A_w(p)=o(1/N)\) uniformly. By (B3), on an interval of length at least \(c_I t/A_w(p;\theta_*)\) around the root the representative difference is at most \(t/2\). Widths and masses are again comparable to their values at the root. The lower form of (B5) now gives integrated mass at least \(c_I t\) per common depth. These symbolic pair sets are disjoint over the depths. This proves the other side of (B1).

Finally use a nested grid of cells of length \(2^{-n}\). For each parameter and \(\sigma=\sigma_{\epsilon,p}\) consider
\[
           Z_n(y)=2^n\sigma(I_n(y))
\]
where \(I_n(y)\) is its grid cell. Under \(\sigma\) this is a nonnegative submartingale, since the sum of two squared child masses is at least half the squared parent mass. Its expectation integrated over \(I\) is \(O_I(n)\) by (B1). The maximal inequality up to \(n=2^j\), integrated over the parameter, bounds the probability that the maximum exceeds \(2^j j^{1+\tau/2}\) by \(O_I(j^{-1-\tau/2})\). This inequality also follows by splitting according to the first exceedance and comparing conditional expectations with that of the last variable. Apply summability and repeat for the grid translated by \(1/3\). Their boundaries at any common level are separated by at least a third of the cell width. Thus each sufficiently small ball lies in a cell of one of the grids of size at most a fixed multiple of its diameter. Interpolating between consecutive \(2^j\)'s gives, for almost every parameter and \(\sigma\)-almost every \(y\),
\[
            \sigma(B(y,t))=o(g_\tau(t)).
\]
The mass distribution argument on sets of uniform small upper density yields (B2). More explicitly, for each \(M\) restrict to a set of mass at least \(1/2\) where this upper bound is at most \(g_\tau(t)/M\) below a common radius. Every fine cover then has total gauge cost at least \(M/2\). Countably many rational \(\tau>0\) suffice. The same estimate implies lower local dimension at least one. For the reverse bound the stopped cylinder of width at most \(t\) through any address has mass comparable to \(t\) and lies in the ball. This completes the proof.

## 9. The approach from positive pressure

Keep \(I\) as in §6. Move to the curves
\[
                      \rho=\rho_P(\epsilon)+\delta
\]
for \(0\le\delta\le\delta_0(I)\), taking \(\delta_0\) sufficiently small so that the window stays strictly below \(\rho_U\). Write \(S_{\epsilon,\delta}\) for the pressure root and use the equilibrium measure of \(S_{\epsilon,\delta}\phi_{\epsilon,\delta}\). Denote its projection through a fixed chart \(p\) by \(\sigma_{\epsilon,\delta,p}\) and the support by \(K_{\epsilon,\delta,p}\).

**Theorem C.** Uniformly on these curves, for every fixed \(p\), the integral in (B1) with \(\sigma_{\epsilon,\delta,p}\) in place of \(\sigma_{\epsilon,p}\) is comparable to
\[
                         \min\big(\log(1/t),1/\delta\big)          \tag{C1}
\]
at sufficiently small \(t\), with the second entry infinite at zero. For each \(\delta>0\) the projected measure has an \(L^2\) density \(f_{\epsilon,\delta,p}\) for almost every \(\epsilon\in I\), and
\[
 \int_I\|f_{\epsilon,\delta,p}\|_2^2\,d\epsilon\asymp_I\delta^{-1},
 \qquad
 \int_I |K_{\epsilon,\delta,p}|^{-1}\,d\epsilon\le C_I\delta^{-1}.
                                                                    \tag{C2}
\]
In particular the set of strengths where the support length is below \(x\delta\) has length at most \(C_I x\). At the same time
\[
               \sup_{\epsilon\in I,\ p}|K_{\epsilon,\delta,p}|
                                 \longrightarrow0
                         \qquad(\delta\downarrow0),                \tag{C3}
\]
where the supremum includes every finite and infinite prefix. The inverse-length inequality is one-sided. The two-sided divergence in (C2) concerns the squared density norm.

To prove this, the transversality estimates of §6 persist uniformly by the strict sign margin for the leading pair sum and uniform analyticity. The two witness blocks used for the lower bound in §8 continue to work by strict signs at the two chosen parameters, decreasing \(\delta_0\) if necessary. The pressure expansion and its derivative give
\[
                c_I\delta\le S_{\epsilon,\delta}-1\le C_I\delta .
\]
The moving Gibbs estimates of §7 hold uniformly on the compact two-parameter rectangle. In the triple bound of §8 the common-prefix factor now becomes
\[
       \frac{\nu[wu]\nu[wv]}{A_w(p)}
              \asymp_I \nu[w]\nu[u]\nu[v]\,
                                A_w(p)^{S_{\epsilon,\delta}-1}.
\]
The extra factor lies between \(\exp(-C_I k\delta)\) and \(\exp(-c_I k\delta)\), where \(k=|w|\). Thus the sum over \(k\) is a truncated geometric sum of the order in (C1) in both estimates. The first-crossing remainder in the upper estimate is \(O_I((Nt)^{1+c_I\delta})\), which after division by \(t\) is bounded by \(C_I N\exp(-c'_I N\delta)\) as \(N\asymp\log(1/t)\). This proves (C1).

For each parameter the squared \(L^2\) norms of the dyadic density approximations increase with depth. Their integrated bounds follow from (C1) because same-cell pairs have distance at most the mesh. Thus for almost every strength these norms stay bounded, giving a density by weak compactness. The normalized correlation is at most \(2\|f_{\epsilon,\delta,p}\|_2^2\) and tends to this quantity by continuity of \(L^2\) translations. Integrating gives the first estimate in (C2), and Cauchy–Schwarz gives the second. Finally the family of finite and infinite prefixes is compact with termination included, and the compact supports depend continuously in Hausdorff distance on all parameters. Upper semicontinuity of length and Theorem A give (C3).

At positive pressure these estimates allow both interval components and positive-length sets with empty interior. What fails in the proof of Theorem A is precise. The transfer operator has spectral radius greater than one. The inequality \(L\le\mathcal L L\) then allows positive sibling intersections, and the length comparison (A4) for a unique inverse is no longer available. The finite-type exclusion in Corollary A1 still holds at these parameters.
