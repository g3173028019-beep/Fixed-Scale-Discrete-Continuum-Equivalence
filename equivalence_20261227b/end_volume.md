# Exact support growth \(r^{3d+2}\) with compact multiplier errors

**Theorem EV.** Fix a flat \(d\)-torus, \(d\ge1\), a complete finite Laplace cutoff containing the signed basis phases, a heat time \(\tau>0\) and a spacing \(a>0\). There is a countable reversible positive semidefinite stochastic step with strictly positive stationary probability, the exact complete cutoff and restricted action, and all stationary words with one retained factor at each instant and positive integer gaps. The multiplier errors are compact on the whole reached space. Give every nonloop support edge length \(a\). Uniformly over the support graph,
\[
               c r^{3d+2}\le |B(x,ar)|\le C r^{3d+2}
                     \qquad(r\ge1).
 \tag{EV1}
\]
In particular the first four-torus band has a compact-error comparison with a **uniform \(O(r^{14})\)** bound, with no diverging factor.

This is a statement about the support metric. The graph constructed below still contains the geometry obstructing a bounded-jump separated placement in \(\mathbb R^{3d+2}\). Thus the four-torus conclusion concerns exact polynomial growth, leaving the integer Euclidean minimum open. The distinction from [TU](focus_torus_upper.md) is that a single graph here satisfies the critical-power estimate with a fixed constant.

There are two changes to the method. Each principal Fourier row travels through its **own** finite tree. A node carries at most two packets between successive binary subdivisions. At a subdivision the child remembers the packet of its parent as well as the packet requested from the child. This makes all later adjoint contributions local despite the lack of a unitary slot transformation. The trees split at geometrically decreasing distances from the terminal level, so they have uniformly linear ball growth. Different terminal packets may refer to widely separated frequencies. The second change routes Hermitian charges for those pairs explicitly, using the central coordinates of the existing nilpotent group.

## 1. Ingredients and scales

Use the angular laws, high frequency split and near-sector amplitudes of [KT](../dimensions_20261227/kernel_anytime.md), with the small-window profiles of [CT §2](compact_tracks.md). We use [CR](compact_reservoirs.md) for the stationary realization after constructing a new high frame and its connected reservoirs. All estimates below are uniform as the auxiliary cutoff \(H\) of KT increases. The final \(H\) will be one sufficiently large fixed integer.

Write \(R=2^j\) for a sufficiently large dyadic frequency scale, and choose
\[
   \alpha=\frac1{4d+4},\quad
   L=64^h,\quad h=\lfloor\alpha\log_{64}R\rfloor,\qquad
   s=\lfloor h/(4d)\rfloor,\quad m=2^s,\quad
   M=(4m)^d=2^u,\quad u=d(s+2).
 \tag{EV2}
\]
Thus \(L\asymp R^\alpha\), \(m\asymp R^{\alpha/(24d)}\), \(u\le h/2\) eventually, \(M^4=o(L)\), and \(L/64^u\to\infty\). In particular \(m\to\infty\), very slowly. The windows have centers \(c\in m\mathbb Z^d\) and cubes of side \(4m\) with \(M\) slots \(k\). Each used cube has \(R/3\le |k|\le3R\) throughout. Use the cosine partition of CT at radius \(R\) with this mesh and the fixed guards. For clarity, putting \(\sigma=\alpha/(24d)\), the profile vector \(\phi(p)\) has norm one and neighboring variation \(O(|p|^{-\sigma})\) on the far region by finite overlap. Use
\[
   t(r)=\arctan(\xi(r)r^\sigma/R_0^2),\qquad
   w(p)=\sin(t(|p|))\phi(p),\qquad b_p=\sin\theta_p\cos(t(|p|))
\]
with the KT ramp \(\xi\), head angle \(\theta_p\) and starting radius \(R_0\), and \(t=0\) below it. The estimate (KT3) is unchanged from CT. In fact \(|t'|/\cos t\) and \(|(\log\cos t)'|\) are \(O(R_0^{\sigma-3})\) on the ramp and \(O(1/r)\) above it, and the profile variation times \(\tan t\) is \(O(R_0^{-2})\). The near region is unchanged. On the positive support \(b_p^{-1}\) is bounded polynomially in \(1+|p|\), uniformly in large \(H\). For fixed \(H\), \(b_p=O_H(|p|^{-\sigma})\) at infinity.

For one window use the state group \(G\) from [KL §3](../dimensions_20261227/kernel_lattice.md), with
\[
 (b,v,T)(b',v',T')=(b+b',v+v',T+T'+b'v)
\]
on \(\mathbb Z\times\mathbb Z^d\times\mathbb Z^d\). Edges are given by right multiplication by individual coordinate unit generators and inverses. In particular a \(b\)-step changes \(T\) by \(v\) or \(-v\). The word norm is comparable to \(|b|+|v|+\sqrt{|T|}\), using rectangular commutators for the upper bound as in TU §1. Thus balls of radius \(r\ge1\) have cardinality \(\asymp r^{3d+1}\).

We denote the central location coordinate by \(t_*\) when it includes the window translation, reserving \(T\) for the local state. The variable \(\ell\) is circuit depth. Use the raw matrices \(H_g\) of (KL3) with offset zero,
\[
    (H_g z)_k=w_{\rm win}(k)
        \eta^{\,b(a_0(k)-c_* R^2)+2a_0(k,T)} z_{k+v},
        \qquad g=(b,v,T).
 \tag{EV3}
\]
Here \(\eta\in(0,1)\) is the fixed half-time exponential base, \(a_0(k)\) is the energy quadratic form with polar form \(a_0(k,T)\), and \(c_*>0\) is small. Acting on the right by the high half-time \(\Lambda\) and then an observed shift of input \(s'\), including zero, gives
\[
    H_g\Lambda\,{\rm shift}_{s'}
       =\eta^{c_*R^2+a_0(v)} H_{g(1,s',0)} .
 \tag{EV4}
\]
All windows used here are far outside the split, including these bounded shifts. The input convention is that the shift evaluates at \(p+s'\) on row \(p\).

## 2. A bounded-degree packet circuit without a unitary factorization

Let \(f_i\), \(1\le i\le M\), be the individual rows of unitary Fourier synthesis on the cube, with the actual cyclic phases of KT. The principal channels are \(f_i H_1\), where \(1\) is the group identity, with their ordinary scalar phase tuples. Their locations may be unrelated for different \(i\). The principal Gram calculations and pointwise multiplication on principal channels remain those of KT. For a set \(D\) of raw slots write
\[
                    q_i(D,g)=f_i\mathbf1_D H_g .
\]
Here \(\mathbf1_D\) is the diagonal projection on the raw slots. For any partition of \(D\), the corresponding child vectors sum exactly to \(q_i(D,g)\). This identity and (EV4) will suffice to solve all internal equations.

Take a fixed binary partition of the \(M=2^u\) slots by successive halvings, ending with singletons. At depth \(\ell\) there are tree nodes carrying lists of packets. A packet occurring twice may retain two indices. Root \(i\) carries one packet, the whole cube. At positive depths each node carries a list of one or two packets except for the intermediate subdivision nodes, which carry at most four. Use the same tree for every \(i\). Its partition schedule is as follows.

* Put \(r_j=L/64^j\) for \(0\le j\le u\). At depth \(L-r_j\), for \(1\le j\le u\), each existing branch has an intermediate node whose list is the two children of each packet on that branch one level earlier.
* At the next depth the intermediate node has one child node for every ordered pair \((C,D)\) of indices of its list. This child carries the two indicated packets, in that order. This gives at most 16 children. Use every ordered pair, including repetitions.
* At all other steps keep one successor with the same list. All packets are singletons on the last \(r_u-1\) levels. In particular the final two levels have the same list on each branch.

There are at most \(16^u=M^4\) leaves. Take a common finite state list \(\mathcal G_0=\{1\}\), and at each next depth include all successors of the current states under (EV4) and all preceding-depth states for reversal. The negative-depth list is empty. Equal states are identified within a list. Each admissible edge of state labels has a displacement from a fixed finite set closed under inverses. Indeed an actual forward edge uses (EV4), and a return edge copies the state at the other end of an incoming edge. As in KL,
\[
            0\le b\le L,\qquad \|v\|_\infty\le C L,\qquad
                            \|T\|_\infty\le C b L .
 \tag{EV5}
\]
Every positive-depth node uses every state at its depth and every packet on its list. For each of these give all signed copies of KT the same high row \(a_\ell q_i(D,g)\), where \(a_\ell=R^{-B_0\ell}\), and use the scalar diagonal tuples \(\pm c_0 e_j\) of that proof. Here \(j\) indexes the observed real multipliers, and \(c_0>0\) is the fixed admissible small number. All channels, including unused copies, are retained in these lists. In particular the lists and amplitudes do not depend on \(i\).

Let \(m_*\) denote the number of real probes. Write \(F=[Q,C'_1 Q,\ldots,C'_{m_*} Q]\) and \(G_{\rm out}=Q\Lambda_{\rm out}[I,A_1,\ldots,A_{m_*}]\) in the notation of CR. We construct a Hermitian \(S^0\) with nonzero entries only between consecutive depths of one tree for one \(i\), and with \(S^0 F=G_{\rm out}\) on its internal rows.

At each internal row subtract its already prescribed incoming adjoint contributions. The direct requirement is a sum of vectors \(q_i(D,g')\) at successor states times scalar block coefficients by (EV4). Every incoming term is a scalar multiple of \(q_i(D',g')\) from a preceding packet and state, since the multiplier on any single row, including a principal row, is scalar in each block. In particular the first reversal has no raw cyclic permutation to perform. For each requested packet vector we specify a bounded decomposition and a destination.

1. At a step with unchanged lists use the requested packet at the successor node. This is possible after an unchanged incoming step. Immediately after a branch, all incoming packets to a child \((C,D)\) will be \(D\) by rule 3.
2. At the step into an intermediate node, decompose each requested packet into its two children on that node. The preceding step has unchanged lists, using the large spacings of the schedule.
3. At an intermediate node decompose any incoming preceding packet into its two current children, and leave direct requests unchanged. For a current row with packet \(D\), send every requested current packet \(C\) to the **first** packet of the child \((C,D)\). Thus the incoming adjoint terms at that child all have packet \(D\), which is available there even when \(C,D\) are far apart in the cube.

Use the two-signed-copy right inverse of KT at each destination. For coefficient \(z\) in the unit block, assign \(z/(2a_{\ell+1})\) to each copy of the first signed pair. In a multiplier block use opposite coefficients \(\pm z/(2c_0a_{\ell+1})\) on its signed pair. Add any repeated assignments and set the reverse entries to their adjoints. This solves the row and gives exactly the incoming terms used at the next depth. The induction starts with the principal row and zero incoming contribution. At an unchanged step after a branching step, the request for packet \(D\) in rule 1 is a packet at the same partition scale, so it creates no repeated subdivision of older packets. This is the purpose of the second packet in the child.

The degree of the resulting matrix is uniformly bounded in both directions. Each node has one preceding node and at most 16 successor nodes, boundedly many packets, boundedly many signed copies and a fixed finite set of possible neighboring state displacements. Each scalar magnitude between consecutive levels is bounded by the recursion
\[
 x_\ell\le C\big(R^{B_0}\eta^{c_*R^2}+R^{2B_0}x_{\ell-1}\big),
                    \qquad x_{-1}=0 .
\]
Thus the maximum is bounded by \(C\exp(-c'R^2+C_{B_0}L\log R)\). All slots in (EV3) and their incident frequencies have radius comparable to \(R\). Its exponent is nonnegative for large \(R\) by (EV5) and \(L=o(R)\).

The positive-depth Gram is exactly diagonal after summing over \(i\), because at each fixed node, packet and state
\[
      \sum_{i=1}^M q_i(D,g)^*q_i(D,g)=H_g^*\mathbf1_D H_g .
\]
This step uses the common lists over all \(i\). No assertion of diagonality for one tree is needed. Each weighted Gram is zero in signed pairs. All counts per dyadic shell are polynomial in \(R\), including the numbers of windows, trees, nodes and states. Every subprincipal row has amplitude at most \(R^{-B_0}\) and an unscaled norm at most one. As in CT, increasing \(B_0\) and then \(H\) bounds this positive-depth Gram by \(\nu b_p^2/8\) on frequency \(p\). All finite-width blocks, pair corrections, final singletons and simplex budgets of KT therefore remain available.

At a terminal leaf carrying singletons \(k_1,k_2\), every frequency in its \(F\) or in its residual \(H'=G_{\rm out}-S^0 F\) lies in
\[
                   v+\{k_1,k_2\}+\mathcal E ,
 \tag{EV6}
\]
where \(\mathcal E\subset\mathbb Z^d\) is a fixed finite set including zero. Indeed the last step has unchanged lists, all state differences in \(v\) are bounded, and the direct actions have bounded shifts. The two singletons in (EV6) need not be close. This is the only new frequency interaction in the remaining completion.

## 3. Uniformly linear growth in the extra graph coordinate

Make a graph \(Y\) with integer height function \(l\). In a height interval of length \(2L\) place a copy of the tree in §2 over its first \(L\) levels, and a reflected copy over its last \(L\) levels, identifying the corresponding leaves. The endpoints have one vertex each. Call this finite graph a diamond. Attach such diamonds in disjoint intervals of the ordinary integer line in place of the corresponding segments. All other segments keep the unit line edges. A vertex has a path monotone in height to every higher or lower height, and every edge has height change one. Fix a monotone path through the entire line, by making one choice of branch in each diamond. We use the unique vertex at height zero as origin, with all diamonds placed at positive heights.

Every graph of this form has uniformly bounded degree and
\[
                       |B_Y(y,r)|\asymp r\quad(r\ge1)
 \tag{EV7}
\]
with uniform constants. Here are details for the upper bound. A diamond of half-length \(t\) has two single outer stems of length \(t-t/64\) and at most 16 parallel diamonds of half-length \(t/64\) between their inner endpoints, or is just a path if the subdivisions are exhausted. At the common endpoints of the parallel diamonds the unique vertices are identified. Counting edges down this recursion gives at most \(2t\sum_{j\ge0}(16/64)^j\) edges in total.

For a height interval of length \(2r\), consider a connected component of the part of one diamond in that interval. If the half-length \(t\le 4r\), its whole size is \(O(r)\). Otherwise, if neither inner endpoint is in the interval, the component either lies on one stem or descends into just one of the parallel diamonds. In the latter case repeat until a size bound or an inner endpoint is met. If an inner endpoint is met, the two outer stems contribute \(O(r)\). Each of the at most 16 parallel diamonds has size \(O(r)\) if \(t/64\le4r\). If \(t/64>4r\), only its unbranched stem at the encountered endpoint is accessible within the interval, since the stem is longer than \(2r\). This proves the uniform bound for a component. In the entire line, complete diamonds inside the interval have total length \(O(r)\) by summing their heights. At most two cut diamonds remain. When just one end of a cut diamond lies in the interval, every vertex of its intersection connects monotonically to that end. When the interval lies inside a single diamond, use the component bound. A ball is connected and lies within such a height interval. Monotone height paths give the opposite bound in (EV7).

Use the Cartesian product location graph \(X=G\times Y\). Its balls have uniform two-sided growth \(r^{3d+2}\), and it has bounded degree. Write \(o\) for its origin. The rest of the proof uses bounded displacements in this graph. At a location several conditional channels are allowed, with total count polynomial in \(1+H\) uniformly over locations.

## 4. Tiling the windows and reserving heights

Fix integer constants \(A,B\) sufficiently large for the bounds \(\|v\|_\infty\le A L\), \(\|T\|_\infty\le B L^2\) of (EV5) with room for all fixed shifts. Set \(P=\lceil C_1 L^2\rceil\) with \(C_1>100(B+A+10)\). Decompose each center \(c\) uniquely as
\[
          c=c^\circ+\rho,\qquad c^\circ\in P\mathbb Z^d,\quad
                                      \rho\in\{0,\ldots,P-1\}^d .
\]
For each residue vector use its base-\(P\) index \(j(\rho)\) and reserve the interval starting at
\[
                   I=20R+100Pj(\rho)
\]
of length \(100P\). Intervals may share endpoints. All lie between heights \(20R\) and \(21R\) for large \(R\), since \(P^{d+1}=O(R^{1/2})\). Distinct dyadic scales are disjoint even using the expanded ranges \([14R,21R]\). In each reserved interval, starting at height \(I+6P\), put \(M\) diamonds successively, one for each \(i\). They fit since \(2M L=o(P)\). The rest of the interval is a line.

All windows of a scale and residue use these same diamonds. Put every circuit row for state \(g=(b,v,T)\) at
\[
                        (b,v,c^\circ+T,y)\in X ,
 \tag{EV8}
\]
where \(y\) is the corresponding tree vertex of its diamond. Use the tree's first half only. Different tiles \(c^\circ\) have disjoint central boxes of radius \(B L^2\). A fixed tile and residue determine at most one window at this scale. The height, node, \(b,v,c^\circ+T\) thus bound the occupancy of (EV8) uniformly. The internal jumps are bounded by §2 and left invariance of the group placement under central translations. All locations in (EV8) have distance \(O(R)\) from the origin.

## 5. Frequency-pair paths

We construct additional subsets of \(X\) carrying simplex groups for individual frequency labels. When a residual equation joins two far frequencies \(p,q\) at a leaf, a path carrying both labels will run to a common location depending only on \(p,q\). Nearby-frequency matching uses the ordinary Hausdorff condition of CR, proved below by truncating the same paths from each label's own anchor. All bounded jumps on these paths may be treated as single steps for path indexing.

### 5.1. The templates and the available codes

At each leaf record, independently of \(i\), take all ordered choices
\[
       f=k_s+e,\qquad f'=k_{s'}+e',\qquad
       s,s'\in\{1,2\},\quad e,e'\in\mathcal E,\qquad f\le_{\rm lex} f'.
\]
We call the leaf record and this choice a template. Include equal choices. Put \(\delta=f'-f\). Both labels at velocity \(v\) are then \(p=v+f\) and \(q=p+\delta\) in a fixed order, and \(\|\delta\|_\infty=O(m)\). Each possible pair in (EV6) is represented. A template has
\[
                   \|f-c^\circ\|_\infty\le 2P,\qquad
                   \|c^\circ\|_\infty\le 4R .
\]
There are at most \(C M^4=o(P)\) templates for each window, since the leaves are determined by a bounded record at each subdivision. Number them injectively by integers \(s_*\in[1,P/10]\), using the same numbering for all its \(i\). Choose once and for all an injective map \(\delta\mapsto n_\delta\) from integer vectors to positive integers with \(n_\delta\le C(1+\|\delta\|_\infty)^d\), by shell enumeration. For the present scale \(n_\delta=O(M)=o(P)\).

Use two central addresses
\[
             t_{\rm fin}=c^\circ+n_\delta e_1,\qquad
             t_{\rm tmp}=c^\circ+s_*e_1,
\]
where \(e_1\) is the first central unit coordinate. Codes from the two lists need not be disjoint. At any given \(R\), either central address determines its tile and its own code. For active windows \(|t_{\rm fin}|\asymp R\), since their centers have radius comparable to \(R\) and \(P=o(R)\).

### 5.2. A common path for the two labels at \(b=0\)

Use \((v,t_*,y)\) for the coordinates on \(b=0\). Moving a single central coordinate, changing height along an edge, and changing \(v\) by a bounded amount all cost bounded distance there. Define
\[
      a_p=(p,0,y_0),\qquad
      a_{p,q}=(p,0,y_{-n_\delta}),
\]
where a subscript on \(y\) denotes the vertex of the chosen monotone line at that height. The first point is a single-label anchor, the second the common pair location. For every integral \(p\), set \(q=p+\delta\), regardless of whether the circuit has such a frequency incidence. Start a path for \(p\) at \(a_p\) and go directly to \(a_{p,q}\) along the negative line. For \(q\) start at \(a_q\) and go to height \(-n_\delta\) with \(v=q\). There move \(t_*\) from zero to \(\|\delta\|_\infty e_1\) at \(v=q\), then back to zero changing \(v\) from \(q\) to \(p\) in parallel by unit coordinate amounts. This reaches the same pair location. Use a fixed interpolation depending only on \(\delta\), also when \(\delta=0\).

From \(a_{p,q}\) use the following common path to a specified terminal leaf of orientation \(i\). Coordinate changes along an interval of heights use fixed integer schedules, with bounded changes per step. Unless a move is prescribed keep the coordinate fixed.

1. At height \(-n_\delta\), move \(t_*\) from zero to \(t_{\rm fin}\) by the coordinate path. Ascend the chosen monotone line to height \(14R\) with \(v=p\).
2. On \([14R,20R]\) change \(v\) from \(p\) to \(p-c^\circ\) while ascending the line. Continue to the private height \(I+s_*\) of the template with \(t_*=t_{\rm fin}\).
3. At that height move \(t_*\) to \(t_{\rm tmp}\) along the first central axis. Continue to \(I+P\). On \([I+P,I+5P]\) change \(v\) to \(p-f\) while ascending. There are enough steps since \(\|f-c^\circ\|_\infty\le 2P\).
4. Continue up to the specified terminal leaf, taking the appropriate path in its diamond. At that leaf move \(t_*\) coordinatewise to any prescribed value satisfying
\[
                \|t_*-c^\circ\|_\infty\le (B+A+1)L^2 .
 \tag{EV9}
\]

All paths have length \(O(R)\). At fixed template, terminal choice and terminal \(t_*\), each entire path for either label depends on that label only by translation of \(v\). This includes the two distinct initial segments from \(a_p,a_q\).

**Multiplicity.** Even before truncating the paths, at any point of \(X\) the number of distinct frequency labels carried is uniformly bounded. We count coincidences of a label just once. The initial vertical segments have label \(v\). On a negative private height the value of \(\delta\) is fixed by that height for all horizontal moves. During the short return of \(v\) the progress is determined by \(t_*\) and the prescribed interpolation. During the longer move of \(t_*\) the labels are \(v,v+\delta\). During the vertical ascent to \(14R\), the coordinate \(t_{\rm fin}\) permits only boundedly many scales by \(|t_{\rm fin}|\asymp R\), and then recovers \(\delta\).

Between \(14R\) and \(21R\) the scale for the remaining moves is fixed. The first interpolation and the following vertical movement at \(t_{\rm fin}\) recover \(c^\circ,\delta\) from this address and hence \(p\) from \(v\) and the height. No window residue is needed there. On a private move between \(t_{\rm fin},t_{\rm tmp}\), the central coordinate identifies the tile, and the height identifies the residue and template index. On the subsequent vertical movements at \(t_{\rm tmp}\) the address and interval determine the tile, residue and template, independently of which orientation uses the path. Finally the movement in (EV9) is on the specified terminal leaf, determining the leaf record. The whole movement stays within \(P/4\) of the tile in the sup norm. Only the fixed number of offsets and packet choices remain at that leaf. These are a fixed number of types of path pieces, so their overlaps have the same uniform bound.

### 5.3. Truncation and the remaining \(b\)-coordinates

For a frequency label \(p\) take the union of the prefixes of all paths starting at its own anchor, in either role, through at most \(C_2(1+\|p\|_\infty)\) steps. The integer \(C_2\) is fixed sufficiently large below. Include its anchor in any case. Each prefix is connected to the anchor, lies at ambient distance \(O(1+|p|)\) from \(o\), and the union has bounded multiplicity by §5.2. It is a finite set by bounded degree. For nearby \(p,\widetilde p\) the unions are at bounded Hausdorff distance. Indeed each template supplies paths for **all** values of the parameter, changing only \(v\) by the label difference at matching indices. The prefix lengths differ by a bounded amount. This is why paths were first described without a frequency cutoff.

At each leaf with its two offsets \(f,f'\), take the following additional points for both \(p=v+f,\ q=v+f'\), using the same \(v\) for both,
\[
 \begin{split}
   1\le b&\le h(v)=\min\{L,((A+1)L-\|v\|_\infty)_+\},\\
   \|t_*-c^\circ\|_\infty&\le B L^2+(L-b)(A+1)L .
 \end{split}                                                       \tag{EV10}
\]
Here and in §5.2 the terminal \(Y\)-vertex is fixed on this part. Whenever \(h(v)>0\) both labels have norm comparable to \(R\). Thus \(C_2\) can be fixed so that the entire paths in §5.2 to every needed level-zero slice of (EV10) are included for both labels, also after any of the fixed bounded frequency changes. These slices satisfy (EV9). A negative \(b\)-step subtracts \(v\) from \(t_*\), within the enlargement of the next slice. Every point of (EV10) can reach level zero in at most \(L\) steps while carrying both labels. Multiplicity is uniformly bounded since the leaf and the central coordinate determine the tile and window, leaving boundedly many choices of offsets.

For nearby labels the heights \(h(v)\) differ by at most the sup norm of the label difference. Lower any excess levels first, then adjust \(v\) at fixed \(t_*\), which costs bounded distance. This proves the Hausdorff bound also for (EV10), including the transition to level zero. Denote the resulting sets, including prefixes and anchors, by \(E_p\). They have the finite-set properties of TU §4. In addition, for any two labels in (EV6) at a terminal location, both sets contain the location and their intersection has a bounded-jump path from that location to \(a_{p,q}\) in the ball of radius \(O(R)\) about \(o\). In this assertion order the two labels lexicographically. Indeed use their template, lower \(b\) by (EV10) and traverse the common portion of §5.2 backwards. Membership at the original location follows from (EV5), also when \(b=0\).

## 6. Infinite reservoirs and stationary weights

The use of reflected trees in \(Y\) ensures that the sparse infinite reservoir construction of [TU §5](focus_torus_upper.md) works. We give the details to handle the choice of branch. For a frequency \(p\), take the clipped and folded type \(u(p)\) of CR §2, which is zero for \(\|p\|_\infty\le H_1=C_3(1+H)\), with \(C_3\) sufficiently large. In the \(d+1\) horizontal coordinates \(x=(v,l)\) use the unsplit center map of [D1](../dimensions_20261227/duality_max.md). Its image for this type is a product \(C_p=\prod_j A_{p,j}\) of subsets of the integer line, since each output coordinate uses only its own input coordinate at fixed type. Write \(c_p=F_{u(p)}(0)\). The map moves points by \(O(1+|p|)\), and at every fixed input moves by \(O(1)\) for bounded changes of \(p\). The sets \(C_p\) have pointwise multiplicity polynomial in \(1+H\), by D1 and the clipped type fibers. They fill the horizontal lattice for the near frequencies.

Keep every \(t_*\) and every vertex of each permitted height. Let \(W_p\) be the union of

* all locations with \(x\in C_p\) and \(b\) free,
* for each \(j\), all locations with \(b\in A_{p,j}\), \(x_i\in A_{p,i}\) for \(i\ne j\), and \(x_j\) free.

Each component tests the entire product \(C_p\) on a specified set of coordinates. These sets have polynomial pointwise multiplicity in \(1+H\), and for nearby frequencies have uniformly bounded Hausdorff distance by the fixed-input property of D1. Here a change in \(b\) may cause an arbitrary central drift since \(t_*\) is free, and a bounded change in height can always be lifted along \(Y\).

Use \(o_p=(b=0,x=c_p,t_*=0)\) on the chosen monotone line in \(Y\). Add a path \(I_p\) from \(a_p\) to \(o_p\) by moving \(t_*\) from zero to \(p\) at \(v=p\), changing \(x\) from \((p,0)\) to \(c_p\) in coordinate order at \(t_*=p\) on the chosen monotone line, and returning \(t_*\) to zero. Multiplicity is bounded by the marks \(v=p,t_*=p,x=c_p\) on the three respective portions, using D1 on the last. These coordinate paths have bounded Hausdorff distance for nearby frequencies. Put
\[
                       \mathcal R_p=E_p\cup I_p\cup W_p .
\]
The sets have the asserted multiplicity and Hausdorff bounds, are all of \(X\) for \(\|p\|_\infty\le H_1\), and each point \(z\in\mathcal R_p\) has a path with bounded jumps to \(o_p\) inside the set such that every point \(w\) visited satisfies
\[
            d_X(o,w)+d_X(w,z)\le d_X(o,z)+C(1+|p|).
 \tag{EV11}
\]

On \(E_p\cup I_p\) the radius bound and connectivity prove this. For \(W_p\), put \(r_p=1+|p|\). An initial point in a replacement component can first restore the free coordinate to a center within \(O(r_p)\) steps. From a first-component point, take an ambient shortest path to \(o\) and move every visited point to a first-component point at distance \(O(r_p)\), by applying \(F_{u(p)}\) to \(x\) with \(b,t_*\) unchanged, lifting the height change along a monotone path in \(Y\). Retain the initial point and choose \(o_p\) at the end.

The new images of consecutive points can be connected within \(W_p\) in a ball of radius \(O(r_p)\) about the first original point. Make the original \(b\)-step if any. To adjust each coordinate \(x_j\), temporarily move \(b\) to a nearest element of \(A_{p,j}\), move \(x_j\) freely there, and restore \(b\). For the height coordinate, undo the first chosen monotone lift, traverse the original \(Y\)-edge if there is one, then follow the second chosen lift. This joins the actual vertices even on different branches and costs \(O(r_p)\) steps. At this stage only the central coordinate may still differ. Its necessary adjustment is \(O(r_p^2)\) by the group norm estimate, since the two points are within \(O(r_p)\) of one another with the same horizontal coordinates. Coordinatewise central unit steps remain within ambient distance \(O(r_p)\) of the target throughout. Thus the new paths stay within \(O(r_p)\) of the chosen geodesic, proving (EV11). Only the distance bound on their points is needed. Loops can be erased.

Use the location probability
\[
             \mu(z)=C_\rho\rho^{d_X(o,z)},\qquad 0<\rho<1
\]
with \(\rho\) sufficiently small as in TU §6. By (EV7) and the group growth, \(\sup_w\sum_z\rho^{d_X(w,z)}<\infty\). The anchors imply
\[
   e^{-C(1+|p|)}\le Z_p=\mu(\mathcal R_p)\le1,\qquad
   Z_p=1\quad(\|p\|_\infty\le H_1).
\]
Use the head and ordinary clusters and replicated frame in counting coordinates of [CR §3](compact_reservoirs.md). The head high block is present at every location with amplitude \(\sqrt{\mu(z)}\). Principal rows and all their packet circuit rows are present exactly once as in (EV8). Bounded-width correction rows, pairs and singletons replicate over \(\mathcal R_p\) for a chosen supporting \(p\), with factors \(\mathbf1_{\mathcal R_p}\sqrt{\mu/Z_p}\). The simplex group with total Gram \(\nu b_p^2/4\) at every positive residual amplitude replicates by these same factors. This preserves both Gram identities by §2 and KT. In particular each local simplex restriction \(R_{p,z}\) of \(F\) to its own frequency block satisfies
\[
 \|R_{p,z}^{-1}\|\le C(1+|p|)^C\mu(z)^{-1/2},
       \qquad \|R_{p,z}\|\le C e^{C|p|}\sqrt{\mu(z)} .
 \tag{EV12}
\]
All channel counts are polynomial in \(1+H\) uniformly over locations.

## 7. Hermitian completion, including far pairs

Use the near operator of CR §4, namely the direct sum over locations of \(\mu(z)^{-1}Q_z\Lambda_{\rm in}Q_z^*\). Every contributing row is present at every location with common factor \(\sqrt{\mu(z)}\), using the cutoff separation and a sufficiently large \(C_3\). No circuit approaches this near range. The two Gram identities therefore give the required propagated identities for the near part. Its norm is at most \(e^{-cH^2}\).

On the outer sector write \(H'=G_{\rm out}-S^0F\). Its internal rows vanish by §2. For every nonreservoir incidence \(H'_{a,p}\ne0\), couple to a simplex group \((p,z')\) within bounded distance by
\[
                      X_{a,(p,z')}=H'_{a,p}R_{p,z'}^{-1}
\]
and its adjoint. At terminal rows choose the **same location** by §5.3. For replicated bounded-width rows this uses the Hausdorff property at bounded frequency shifts. The split margin in KT ensures \(b_p>0\) whenever needed. Each group has at most polynomially many uses in \(1+H\) by uniform ball growth. The new residual \(H''=H'-XF\) is supported on simplex groups and \(F^*H''\) is Hermitian by the two Gram identities and the Hermitian couplings.

All estimates (CR6)–(CR7) hold here with a common exponent \(\kappa\) strictly between 1 and 2. More explicitly a nonzero incidence at frequency \(p\) on a nonreservoir row at \(z\) satisfies
\[
       \|H'_{a,p}\|\le C e^{-c|p|^\kappa}\sqrt{\mu(z)},\qquad
       \|F_a\|\le C e^{C|p|}\sqrt{\mu(z)} .
\]
For terminal rows use §2, \(d_X(o,z)=O(R)\) and \(|p|\asymp R\). The bounded-width rows use the replication factors and Gaussian heat decay. With the same estimates on the original simplex data, (EV12) and comparability of neighboring weights give
\[
 \|T_{(p,z),q}\|\le C e^{-c|p|^\kappa}\mu(z),\qquad
                 T_{(p,z),q}=R_{p,z}^*H''_{(p,z),q}.
 \tag{EV13}
\]
Indeed every new term is a coupling times a frame row. If an added term connects \(p\) to \(q\) with no fixed bound on \(|p-q|\), both frequencies arise at a single terminal leaf of (EV6). Then \(|p|\asymp |q|\asymp R\) and both template labels are present at that location. This is the only change from the bounded-width estimate. Polynomial factors in \(1+H\) are absorbed by decreasing \(c\) since all nonzero outer requirements are at frequencies of norm at least \(c_4H\) for fixed \(c_4>0\).

For distinct \(p,q\) the bipartite charges on their lists are \(T_{(p,z),q}\) and \(-T_{(q,z),p}^*\). They sum to zero by Hermiticity and are absolutely summable by (EV13). We solve the row totals by matrix flows on edges of bounded displacement.

* When \(p,q\) differ by at most the fixed shift bound for all nonterminal contributions, use (EV11) exactly as in CR §5. Move a \(q\)-vertex first to a nearby \(p\)-vertex and replace each edge along the \(p\)-path by two edges through a nearby \(q\)-vertex. All resulting paths lead to the same \(p\)-root and satisfy (EV11) with a changed constant.
* For every other pair all nonzero charges are at terminal locations as checked above. Order \(p,q\) lexicographically. From each charged vertex use the common path in \(\mathcal R_p\cap\mathcal R_q\) to \(a_{p,q}\) of §5.3. Both lists exist along this entire path. Alternate the two frequencies as needed, using a same-location edge at the start or end to finish on the \(p\)-side. The common root is independent of the window, slot, offset and orientation. Every visited location is at distance \(O(R)=O(1+|p|)\) from \(o\), so (EV11) again holds with a fixed enlarged constant.

Erase loops and send the charges along the paths. For an edge at \(w\) the sum of the norms of the contributions is bounded by
\[
 C e^{-c|p|^\kappa}\!
     \sum_{z:\,w\ {\rm visited\ from}\ z}\mu(z)
  \le C e^{-c|p|^\kappa+C(1+|p|)}
                  \mu(w)\sum_z \rho^{d_X(w,z)}
  \le C' e^{-c'|p|^\kappa}\mu(w).
\]
There are at most two initial vertices per location for a fixed pair. Absolute convergence gives the desired divergence including at the common root. For \(p=q\) use the Hermitian part on the diagonal and route the skew-Hermitian parts by (EV11) as in CR. Denote the edge totals by \(Y_{\alpha\beta}\) in the \(p\)-to-\(q\) orientation and put \(Y_{\beta\alpha}=Y_{\alpha\beta}^*\) for the reverse. The charge signs give the required row sums on both sides.

The actual couplings are \(R_\alpha^{-*}Y_{\alpha\beta}R_\beta^{-1}\). By (EV12) their magnitudes decay faster than every power of \(H\). The total row and column counts are polynomial in \(1+H\) even when many different far frequency differences occur in a window. Indeed the number of available groups over the entire bounded spatial neighborhood of any location is polynomial in \(1+H\) by §6. This counts all possible endpoints simultaneously. Consequently the outer Hermitian operator solves \(S_{\rm out}F=G_{\rm out}\) and has norm smaller than every inverse power of \(H\). Realifying the ordinary rows as in KT only changes local multiplicities by a fixed factor. Together with the near part this proves all four identities (KT2).

## 8. Positivity, exactness and the dimension statement

Let \(\Delta\) bound the degree of \(X\). On neighboring distinct vertices use the Metropolis kernel \(K(z,z')=(4\Delta)^{-1}\min(1,\mu(z')/\mu(z))\), filling the diagonal to total one. Choose \(2\Delta\rho<1\). It is lazy and reversible with uniform edge and holding lower bounds. For \(g=f-f(o)\), summing the elementary squared-difference inequality along one chosen predecessor of each nonroot point gives
\[
 (1-2\Delta\rho)\|g\|_{L^2(\mu)}^2
          \le 8\Delta\langle f,(I-K)f\rangle_\mu .
\]
Indeed each predecessor has at most \(\Delta\) incoming children and each child has mass \(\rho\) times that of its predecessor. This is the norm gap used in TU §6. A fixed power \(K^N\) therefore has complementary norm below half the desired half-time cutoff multiplier and a uniform positive lower bound on every required spatial displacement. The displacement bounds in §§2–7 were independent of \(H\).

Use \(K^N\) with the KT cluster proportions on the mean and low coefficients and the high operator just constructed on the counting channels, zero on the remaining directions, as in CR §6. The KT angular head law gives a positive uniform lower bound for the low heat bracket at this fixed time. On the allowed displacements the conditional mass ratios are bounded, the number and supremum norms of conditional labels are polynomial in \(1+H\), and the high operator norm is smaller than any inverse power of \(H\). Thus for one sufficiently large fixed \(H\) the half-step is nonnegative and positive between all atoms over equal or neighboring locations. It fixes the unit and is self-adjoint. Its complementary norm is below the retained threshold by the gap and the high norm. The Gram identities and the two propagated identities prove \(P_*U=UK_{\tau/2}\), \(P_*M_{Uf}U=UK_{\tau/2}M_f\) on the full reached space by the same head and boundary checks in CR §6. In particular the low-to-high boundary channel occurs on all heads with the common counting amplitude, and high-to-low recovery uses the same cluster averaging as there. Squaring gives the positive semidefinite step, exact entire cutoff and all strictly positive-gap words.

For compactness the principal rows are exactly the original cyclic Fourier rows, merely placed separately. The shift errors on them have tail norm \(O_H(N^{-\sigma})\) outside frequency radius \(N\) by the profile variation and the zero guards. The remaining tail Gram is bounded by \(\operatorname{diag}(b_p^2)\), giving the same norm order for nonprincipal errors since the observed values are bounded. Thus even \(s_j(L_f)\le C_{H,f} j^{-\sigma/d}\) follows by removing \(O(N^d)\) Fourier inputs. All statements use one fixed \(H\), heat time and spacing.

The number of physical atoms per location is positive and uniformly bounded after fixing \(H\). Every support edge projects to bounded distance in \(X\), and every location edge lifts to positive transitions between all its atoms, also after squaring by holding. The ball bounds of §3 prove (EV1).

The chosen monotone line in \(Y\) gives a full copy of \(G\times\mathbb Z\) with all its generator edges represented in the physical graph. A separated bounded-jump placement into \(\mathbb R^{3d+2}\) would, by flooring and splitting the bounded fibers, give a Lipschitz injection of this group into \(\mathbb Z^{3d+2}\). The equal-growth nonabelian obstruction used in [RCT §5.3](review_compact.md) excludes this. Thus (EV1) removes the switching overhead in polynomial growth while retaining a separate obstruction to integer placement. \(\square\)
