# RA. A quantitative obstruction to affine recoding with rare large jumps

## 1. Main result

Use the local Laurent equations (RT1) of [RT](route.md) or [RV](route_vertical.md), in physical dimension \(n=m+1=3d+2\). Fix a real linear form \(\ell\) with \(\max_i|\ell e_i|=1\) and a real \(a\) with \(0<|a|\le1\). The single position of a monomial \(g=(b,v,w)\) is
\[
                       \xi(g)=a b+\ell(v).
\]
Assume at most \(K\) values of \(\xi\) occur in any row. There is no bound on the number of terms at one such value and no lower bound on \(|a|\). Split each row into packets at those values, retaining the physical site. Each packet carries the projected greatest monomial
\[
              g_y=(b_y,v_y,w_y)\in G_1,\qquad
               (b,v,w)\mapsto(b,\ell(v),\ell(w))
\]
in a common bi-order comparing time first. Here \(y\) denotes a packet and the angular coordinate of its mark is scalar. Use the right-invariant Carnot distance \(\rho\) of RT, and write \(D(y,z)=\rho(g_y,g_z)\).

Count the following incidences, including only pairs for which both packets occur.

1. A directed term of a projected (RT1) equation, with nonzero scalar coefficient. Thus the destination packet has position increased by \(a+\ell(\nu)\).
2. A pair of packets at distance at most \(2J\) with the same position, where \(J\ge1\) bounds physical jumps. Only the two-edge turns of the idle current of Section 2 are necessary here.

The total degree of these incidences is bounded by occupancy, \(K\) and \(J\). All measurements of physical balls use the Euclidean coordinates.

**Theorem RA.** There exist \(c>0,R_0<\infty\) depending only on \(d,K\), the jump and occupancy bounds and the distance convention, such that in each radius-\(R\) ball centered at an occupied packet with \(R\ge R_0\) there are at least
\[
                       c R^{n-2}\quad\text{incidences with}\quad
                       D(y,z)>cR .                                \tag{RA1}
\]
The equations are only needed inside that ball. In particular
\[
       \sum_{y,z\text{ incident inside the ball}}
                    \min(R,D(y,z))^2 \ \ge\ c' R^n\log R .        \tag{RA2}
\]
The form, slope, order, scalar field of the Laurent presentation and amplitudes can be chosen separately on each tested ball, as in [VC](../equivalence_20261227b/focus_torus_currents.md).

This is an obstruction in dimension **14** for \(d=4\). In particular directed recodings with only one \((b,\ell v)\) per row and arbitrary transverse polynomials cannot use bounded relative leading-label displacement in the reversible model. For this special case one can take the untwisted pair \((b,\ell v)\) as position in the proof. A generic slope in the stated range also separates all distinct pairs on any fixed finite system. Even a bounded *mean squared* displacement is impossible. Inequality (RA1) says that arbitrarily sparse exceptional walls do not suffice. We make no unconditional assertion that \(14\) is impossible. The obstruction concerns the specified recoding.

The proof uses the central time filtration in [CA](critical_affine.md). The changes are threefold. A paired current recovers the missing dimension. A rank-growth argument survives removing sparse large jumps. Finally one rules out translations carrying nonzero group velocity before factoring out the vertical paths. The time width of the **original** row and that of each individual scalar-position packet are unrestricted.

## 2. Current at a scalar position

Projecting (RT1) onto the packet value at the destination gives the local equation on each packet because addition by \(a+\ell(\nu)\) is invertible on the real line. Any list of linearly independent packet vectors over a physical \(r\)-ball has cardinality \(O(r^m)\), provided the fixed multiple enlargement is in the domain.

Here are the details. At position \(h\in\mathbb R\), write
\[
              V_j(y)=U^{-j}u_{y,h+ja},\qquad
              W_j(y)=U^{j}u_{y,h-ja}
\]
with \(U=L_0\) and zero for a missing position. In this display \(y\) is a physical site. After changing to counting coordinates as in RT, the recurrences \(P V_{j+1}=V_j,\ P W_j=W_{j+1}\) hold. The edge current
\[
                 P(y,z) W_j(y)^* V_{j+1}(z)
\]
has vertex charge \(W_j(y)^*V_j(y)\), positive at time zero. Apply the rank and integral flow argument of RT §2 with terminal sinks at \(N=\lceil r\rceil\) and exterior sinks outside a physical margin of \(2JN\). For each position run a flow for the selected independent sublist at that position. Every current edge marks \(h-ja\) at its earlier site and \(h+(j+1)a\) at its later site. Their difference \((2j+1)a\) determines \(j\) exactly, then \(h\), because \(a\ne0\). Thus congestion over all paths and positions is bounded independently of \(r,a\). All paths have at least \(N\) edges, giving the claimed rank bound by packing. The passage to counting coordinates changes no leading labels.

This has two immediate consequences.

* The physical occupancy of every such radius-\(r\) ball centered at an occupied site is at least \(c r^n\), after adjusting the radius by a fixed factor. Indeed a packet there generates \(\gtrsim r^m\) independent forward translates by [TC §1](../dcet2/torus.md). Choose that number of independent packets in their propagation ball and follow their vertical current paths for length \(\lceil r\rceil\). Bounded congestion gives the claim.
* The marks over every such physical ball are covered by at most \(M\) Carnot balls of radius \(Cr\). For a list with well-separated marks, the forward translates through length \(\lceil r\rceil\) have mutually distinct greatest monomials across and within the list. Their joint dimension is at least \(c r^m\) times the list size, and is \(O(r^m)\) by the current. This gives the claim by a maximal separated family, including for projections with irrational coefficients.

As in [CA §2](critical_affine.md), any consecutive portion of a path whose physical jumps are \(\le2J\) and mark jumps \(\le\epsilon R\) has mark diameter
\[
                              C_0(1+l+\epsilon R)                 \tag{RA3}
\]
over \(l\) ticks. The physical locations are in a ball of radius \(1+2Jl\), so only boundedly many covering mark balls are needed. Successive jumps connect these balls by a chain. Remove repetitions to obtain (RA3). All subsequent statements use only interior regions with the margins required for this estimate.

## 3. Sparse deletions and growth on large scales

Suppose (RA1) fails along a sequence of systems with radii tending to infinity. Thus there are numbers \(\epsilon_i\downarrow0\) for which the number of bad incidences with \(D>\epsilon_i R_i\) is \(o(R_i^{m-1})\). We can, and do, rescale about the same centers at radii \(R\to\infty\) with the available margins divided by \(R\) tending to infinity, so that the threshold is still \(o(R)\) and the bad count is still \(o(R^{m-1})\). Indeed divide the original radius by a factor tending to infinity sufficiently slowly for both bounds. Denote the new threshold by \(\epsilon R\), \(\epsilon\to0\). Throughout, a fixed multiple of the scale refers to this new \(R\). The notation \(o\) is along the sequence.

Call an occupied site good if, in every radius-\(l\) ball centered there, \(l\ge1\), at most \(\eta l^{m-1}\) bad directed terms have initial site in the ball. Count only the bad terms of the original test. Fix \(\eta>0\) sufficiently small below. All but \(o(R^n)\) sites are good. For a failing center choose an offending ball. Its radius is \(o(R)\) since the total bad count is \(o(R^{m-1})\). By decreasing-radius disjoint selection and covering the original centers by the corresponding tripled balls, the number of failing sites is at most
\[
              C\sum_l l^n
          \le C(\max l)^2 \eta^{-1}\#\{\text{bad directed terms}\}
          =o(R^n).
\]
The sum is over selected balls. One can take integer radii or dyadic radii with a fixed adjustment of constants. There is a good occupied site within \(o(R)\) of the central site by the physical lower estimate of Section 2.

Fix a packet \(y\) at any good site in a bounded scaled region. Let \(\mathcal V_l\) be the span of the packets reachable from \(y\) by at most \(l\) directed nonbad incidences. Let \(k_l\) be the dimension of its projection onto terms of time \(b\ge b_y\). Then uniformly for \(1\le l\le A R\) for every fixed \(A\),
\[
                              k_l\ge c_0(1+l)^m .                \tag{RA4}
\]
Here \(b_y\) is the leading time in the seed packet.

To see this, take the leading exponents of the nonzero members of \(\mathcal V_l\) whose leading time is at least \(b_y\), obtaining a finite set \(F_l\) of cardinality \(k_l\) by echelon elimination and the time-first order. The space \(\mathcal V_l+\sum_\nu L_\nu\mathcal V_l\) projects to dimension at least \(|F_l\cup\bigcup_\nu s_\nu F_l|\). For every finite nonempty set \(F\) in the label group,
\[
           |F\cup\bigcup_\nu s_\nu F|\ge |F|+c_1|F|^{1-1/m}.
\]
Indeed among the \(\gtrsim t^m\) positive products through length \(t=\lceil C |F|^{1/m}\rceil\) there is one with overlap \(|gF\cap F|\le |F|/2\), by counting pairs of \(F\). The triangle inequality for symmetric differences along that word gives the bound. This calculation involves the **full** group, regardless of how many positions are retained at the physical vertices.

Every image in the preceding projection estimate is generated by \(\mathcal V_{l+1}\) together with at most \(\eta (1+J l)^{m-1}\) extra packet vectors, one per discarded directed term of the explored ball. Hence
\[
               k_{l+1}\ge k_l+c_1 k_l^{1-1/m}
                                      -\eta(1+J l)^{m-1}.
\]
Take \(c_0\le1\) small enough for \(m2^{m-1}c_0\le c_1c_0^{1-1/m}/2\), then \(\eta(1+J)^{m-1}\le c_1c_0^{1-1/m}/2\). Induction from \(k_0=1\) proves (RA4). Importantly, the translated vectors are compared by their **actual leading exponents**, so a deleted lower-time term is never implicitly propagated after projection.


## 4. Tangent sets and absolute continuity of auxiliary motions

Use the physical coordinate and the projection into \(G_1\) above, with their maximum metric and joint dilations. Take all closed local limits \(S\) of **packets at good sites**, about good marked origins, along sequences with the sparse-deletion estimates of Section 3 on domains whose scaled margins tend to infinity. Use right translation on group marks before dilation. The threshold and exceptional set are fixed on each member of an approximating sequence, so the good set is defined before any further recentering. More precisely one can keep the whole original finite domain with its bad incidences, recenter at any good packet deep inside it, and use any scale with original threshold \(o(R)\), total bad count \(o(R^{m-1})\) and margin divided by \(R\) tending to infinity. These classes are preserved by fixed dilations, recenterings in limit sets and further local pointed limits. In a diagonal choice at stage \(j\), require the ratio errors below \(1/j\) after that stage's fixed dilation and the margin ratio above \(j\). Nonemptiness follows from Section 3 and compactness of distance functions on bounded sets. The bounded mark cover persists.

Here is a useful statement for **any** independent list of packet rows in a bounded scaled product region, including packets not at good sites. Give each mass \(R^{-m}\). Suppose along the sequence defining \(S\) these measures have weak limit \(\mu\). The masses are uniformly bounded by Section 2. There is a measure on uniformly Lipschitz paths in \(S\) with initial law \(\mu\) and with time-integrated physical projection bounded by a constant times Lebesgue measure. The constants are uniform on fixed bounded regions.

To obtain it, run the idle current for \(\lceil R\rceil\) steps. A path has physical sites \(y_i\) and layers \(j_i\), starting at \(j_0=0\) and stepping by \(\pm1\). A nonzero edge joining layers \(j,j+1\) marks the earlier-layer site with \(h-ja\) and the later-layer site with \(h+(j+1)a\), in either direction of travel. Use the plus packet \(h+j_i a\) wherever present, including at the start. It is present whenever a neighboring layer is lower. Missing plus packets are isolated, since the two neighboring layers are then higher and have the required plus positions. At a missing tick use one adjoining plus packet. Consecutive actual plus packets are either idle incidences in one orientation or two-edge turns at equal position across a missing tick. Thus the path through these representatives has physical jumps \(\le2J\). The global current congestion bound implies bounded usage, counted across all path steps, for each site and each incidence. In particular only \(o(R^{m-1})\) paths encounter any bad incidence. Discard them.

By (RA3) the remaining interpolated paths have uniformly convergent subsequences on the unit time interval, and all limit paths are Lipschitz with a common bound. This follows by the uniform modulus \(C(|t-t'|+\epsilon+1/R)\) for the tail, with interpolation on short Carnot arcs between vertices. The total number of visits at sites that are not good is \(o(R^n)\), by the same congestion bound and Section 3. With path mass \(R^{-m}\) and tick duration \(O(1/R)\), this means every limit path measure has occupation concentrated on \(S\). Indeed sample the ticks, since the interpolation error goes to zero and the good marked sets converge locally. Closedness and continuity then put almost every entire limiting path in \(S\), including its endpoints. The starting measure is unchanged in the limit. Bounded congestion and physical packing give the claimed occupation bound.

In particular **every** such independent-list limit \(\mu\) is supported on \(S\). The argument also gives
\[
                   c r^n \le \sigma(B(z,r))\le C r^n,\qquad
                             \sigma=\mathcal H^n|_S.             \tag{RA5}
\]
The upper bound follows by covering the physical ball by small balls and applying the mark cover. For the lower bound choose good seeds tending to \(z\), use (RA4) with \(l=\lfloor c_2 r R\rfloor\) and select \(\gtrsim(rR)^m\) independent packets in the nonbad directed neighborhood. By (RA3) their marks are within \(C(c_2 r+\epsilon+1/R)\) after scaling. Use paths through these packets as above for \(\lfloor c_2 rR\rfloor\) ticks. For any fixed \(r>0\) the argument is unchanged with that duration. For sufficiently small \(c_2\) the whole limiting occupation lies inside the marked \(r\)-ball. Its mass is \(\gtrsim r^n\) when integrating with actual scaled duration, and its physical projection has uniformly bounded density. Since physical projection is Lipschitz this proves the lower estimate.

## 5. Eliminating group-valued translations

Choose \(S\) with maximal dimension of its horizontal translation space \(W\) in \(\mathbb R^n\times G_1\). This means \(\exp(tV)S=S\) for every real \(t\) and every \(V\in W\), with \(V\) at the identity in the horizontal layer. The space is linear and abelian because a nonzero commutator would give by iteration infinitely many marks over a single point, whereas the cover gives at most \(M\). Its projection to the physical factor is injective by the same argument.

We show that \(W\) is pure physical. **Every Lipschitz path in \(S\) has group horizontal velocity commuting with the group components of \(W\) almost everywhere.** Indeed translate a short subarc on the left by \(\exp V\), \(V\in W\). The translated marks vary continuously and their physical projection stays in a ball of radius \(O(t)\) for an arc of parameter length \(t\). Their group diameter is \(O(t)\) by connectedness and the bounded mark cover. Thus the translated path is also Lipschitz in the Carnot metric. The untransformed and transformed increments have central components \(O(t^2)\) in logarithmic group coordinates. Their difference is exactly the bracket of the group component of \(V\) with the horizontal increment of the original path, by conjugation in the two-step group. Dividing by \(t\) proves the assertion by differentiability of the horizontal projection. Equivalently one may sum over arbitrarily fine partitions to get commuting horizontal increments on every subinterval. If any group component in \(W\) is nonzero, all path increments in horizontal projection lie on its one-dimensional span.

We construct two path families in \(S\) whose group horizontal increments are nonparallel. Pass to a subsequence with \(a\to a_\infty\), allowing zero, and with fixed signed directions of \(\ell\)-increments \(+1,-1\). For the first family use the two signed directions in a sequence arranged so that the number of plus signs through tick \(k\) is \(\lfloor k(1-a)/2\rfloor\). The total position increment at any tick has modulus at most two. For the second family use a constant signed letter with \(|\xi(s_\nu)|\ge1\), passing to a subsequence where this increment tends to \(h\), \(|h|\ge1\).


Choose a small fixed \(\varepsilon>0\) and take (RA4) at the good origin at length \(l=\lfloor\varepsilon R\rfloor\). Let \(b_0\) be its leading time. Choose at least \(c_\varepsilon R^m\) packet rows projected independently onto \(b\ge b_0\), all reached along nonbad paths from the origin. By (RA3) their own leading times lie in \([b_0,b_0+R/4]\) for sufficiently small \(\varepsilon\) and large \(R\). This uses only the time-first order and the bounded cover.

Move this list along the first letter sequence for \(\lfloor R\rfloor\) steps, raising the projection threshold by one each tick. The letter maps the old projected list injectively to the new projected space, since time always increases by one. At each tick delete every path whose current packet has a bad outgoing directed incidence. At most \(o(R^{m-1})\) are lost at each tick since the surviving list is independent and hence all packets are distinct. Expand the nonzero exterior product of the remaining translated projections by the projected equations. Some choice of one successor per packet preserves independence of the newly projected list. Iterate. The total loss is \(o(R^m)\). Discard the deleted paths at their initial points as well. Every surviving path has
\[
       b_{\rm last}-b_{\rm first}\ge\lfloor R\rfloor-R/4
\]
and bounded total \(\xi\)-increment at every tick. It has physical speed bounded and scaled mark modulus (RA3). For each fixed time the normalized packet measure is a limit of independent lists, so is supported on \(S\) by Section 4. A countable dense set of times then implies that almost every limit path lies entirely in \(S\). At least one such path exists since the normalized starting mass stays positive. Its first horizontal component increases by at least \(1/2\) and \(a_\infty b+v\) stays constant. The second letter sequence applied to the same starting list, with the same deletion and independence rule, gives a path in \(S\) with \(a_\infty b+v\) increasing at strictly nonzero slope \(h\). Their horizontal increments are nonparallel. This proves that \(W\) has zero group projection.

## 6. Dominated paths and a commutator contradiction

For every independent-list limit \(\mu\) in a fixed bounded region, the path law of Section 4 has occupation bounded by \(C\sigma\) by physical projection. Almost every such path is constant after factoring out \(W\). Indeed [the maximal translation lemma NTb](../equivalence_20261227b/next_transport.md) applies in our product group. Its proof requires the horizontal almost everywhere derivative of a Carnot-Lipschitz curve, (RA5) and closure under pointed blowups, all available here. To recall the first fact in this case, horizontality of a path follows from \(w(t+s)-w(t)-b(t)(v(t+s)-v(t))=O(s^2)\). Thus \(w'=b v'\) and at Lebesgue points of the horizontal derivatives the remainder above equals \(s^2 b'(t)v'(t)/2+o(s^2)\). This is precisely differentiability after right translation and dilation. If a positive proportion of velocities were outside \(W\), the corresponding approximate tangents on a compact set of positive \(\sigma\)-measure would give a new horizontal translation by blowup at a density point, as in NTb. Since \(W\) is physical, the remaining horizontal coordinates and the physical quotient coordinates then have a.e. derivative zero. The central derivative vanishes too. This proves constancy.

As in RT §4, writing \(S=W\times S'\) and \(\mathfrak p:S\to S'\) for the projection, we have
\[
                    \mathfrak p_\#\mu\le C'\mathcal H^{n-\dim W}|_{S'} .
                                                               \tag{RA6}
\]
The constant is uniform over all such lists in a fixed bounded region. Indeed project their bounded occupation measures from a bounded cylinder and use the ball estimates (RA5). The quotient has the same finite-cover estimate as \(S\).

Take limiting first path laws from Section 5 in the quotient. Their paths satisfy \(b(1)-b(0)\ge1/2\), \(a_\infty b+v=\mathrm{constant}\), and all fixed-time marginals satisfy (RA6). To make the two distinct motions occur above a common measure, launch the second constant-letter process from the surviving first list **at every tick**, using fresh projected exterior products with nonbad successors. At each launch at most \(o(R^m)\) paths are lost uniformly. Average the resulting second path laws over the launch times. The initial limiting measure of the second law is the occupation measure of the first by uniform equicontinuity in the limit and the vanishing mass losses. All second fixed-time marginals still satisfy (RA6). To justify this for averages, for any nonnegative continuous test function take the launch maximizing the integral at the specified time. Every convergent subsequence of these individual measures satisfies (RA6) by independent lists. This bounds the upper limit of the averages. The group projection of every second limiting path has \(a_\infty b+v\) affine with slope \(h\).


These are exactly the hypotheses of the short concatenation proof in [CA §§4–5](critical_affine.md), in the quotient instead of the original product. We give details to specify the measure argument. Shift both limiting laws to random interior times. At first path times with \(b'\ge1/4\) (positive total measure), the velocities \(X\) have \(a_\infty X_b+X_v=0\). At almost all second times the velocities \(Y\) have \(a_\infty Y_b+Y_v=h\). Thus the absolute value of their bracket is at least \(1/4\). The shifted second starting law dominates the original second starting law in the sense of absolute continuity. In fact the second time marginals converge on Borel sets as time tends to zero by weak convergence and their common bound relative to a finite reference measure on a fixed compact region. This gives a common positive-measure starting set for both laws of shifted arcs.

Approximate the full physical and horizontal velocities by fixed sufficiently fine finite net choices for each law, requiring each actual short arc to approximate its corresponding motion within \(\tau t\) in product distance for every \(0\le t\le1/j\). Here \(\tau>0\) is arbitrarily small and \(j\) is some integer. Differentiability and countability give a common set of positive reference measure for some two choices and some \(j\), with both restricted starting densities bounded below by a fixed positive number there. The chosen bracket still has modulus at least \(1/8\). Disintegrate each restricted path law at its start. The kernels at each short time send the restricted reference measure into uniformly dominated measures, by the lower bound on the starting densities and the fixed-time upper bounds (RA6) after averaging the shifts. Their mass leaving the common set tends to zero as time tends to zero, again by convergence on Borel sets. Consequently any three prescribed successive motions of lengths at most \(r\) can be executed with a loss \(o(1)\) of the initial mass as \(r\downarrow0\), by discarding arrivals outside the common set. This holds also for finitely many prescribed choices from one common initial point by a finite union bound on starts where any choice has probability zero.

Choose \(M+1\) triples of motions of types \(X,Y,X\) and lengths \((1-\lambda)r,r,\lambda r\), with \(\lambda=0,1/M,\ldots,1\). The predicted physical endpoints coincide and the predicted group endpoints have separation \(\gtrsim_M r\) by the bracket. Their actual endpoints have errors \(o_{\tau\downarrow0}(1)r\) after three motions by continuity on bounded sets in coordinates right translated to the start and dilated by \(1/r\). Taking \(\tau\) small contradicts the finite cover in \(S'\), proving (RA1).

## 7. Summing the lower bound

Take maximal \(3l\)-separated families of occupied centers in the middle half of the physical ball at each dyadic \(l\) between \(R_0\) and \(R/8\). There are at least \(c(R/l)^n\) by Section 2 and physical packing. Apply (RA1) to their disjoint \(l\)-balls. This gives \(\gtrsim R^n/l^2\) incidences of size at least \(c l\). Multiply by \(l^2\) and sum over the dyadic levels. A single incidence of size \(D\) contributes at most \(C\min(D^2,R^2)\) by the geometric series. This proves (RA2). \(\square\)

The exponent of the lower count in (RA1) reflects the loss of one dimension between independent lists and the full set of sites. We make no claim of optimality for that exponent. In contrast to the baseline critical case treated in CA, the present theorem uses the reversible equation and the nonzero idle shift of \(\xi\). A scalar projection purely on angular labels would need a different vertical current. No upper construction at 14 is inferred.
