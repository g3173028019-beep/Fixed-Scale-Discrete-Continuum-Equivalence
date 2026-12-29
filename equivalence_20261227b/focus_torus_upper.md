# A compact-error construction with uniform growth exponent \(3d+2\)

**Theorem TU.** Let \(d\ge1\), \(Q=3d+2\), and let \(h:[1,\infty)\to[1,\infty)\) be any nondecreasing function tending to infinity. Fix a flat torus, a complete finite cutoff containing the signed basis phases, a time \(\tau>0\) and an elementary spacing \(a>0\). There is a countable reversible positive semidefinite stochastic step with positive stationary masses and bounded degree, with the exact complete cutoff, restricted action and all stationary words with one retained factor at each instant and positive integer gaps. All forced multiplier errors are compact. Give each nonloop edge of the support length \(a\). Its balls in edge counts satisfy
\[
 c r^Q\le |B(x,r)|\le C r^Q h(r)
 \qquad(x\text{ any site},\quad r\in\mathbb N,\ r\ge1).
 \tag{TU1}
\]
The upper bound can also be arranged with \(h(r)\) replaced by \(\min(h(r),\log(2+r))\). Hence the uniform polynomial growth exponent, the infimum of the powers giving a uniform bound, is \(Q\).

The distinction between growth and Euclidean placement matters. On the first four-torus band this gives exponent 14, with arbitrarily slowly diverging loss, for an actual comparison including the positivity and completion layers. It does **not** give a separated placement in \(\mathbb R^{14}\). In fact the growth ratio to \(r^{14}\) is unbounded in this construction. The integer Euclidean upper bound from [CR](compact_reservoirs.md) remains 15.

The idea is to use the nilpotent group directly and carry the growing Fourier slot set by binary switches which can operate only at sparse depths. The switch spacing also separates terminal frequencies. A connected reservoir construction with one replaceable coordinate preserves the volume estimate under the Hermitian completion. All choices below define one fixed discrete system.

## 1. The location graph

Use the group \(G\) of [KL, §3](../dimensions_20261227/kernel_lattice.md), with law
\[
 (b,v,T)(b',v',T')=(b+b',v+v',T+T'+b'v)
\]
on \(\mathbb Z\times\mathbb Z^d\times\mathbb Z^d\). Use the symmetric generators given by individual unit changes at the identity, acting by right multiplication. A positive \(b\)-step adds \(v\) to \(T\). For a displacement from the identity the word norm is comparable to
\[
 |b|+|v|+\sqrt{|T|}.
\]
The lower bound follows by counting changes during a word. For the upper bound, first reach \(b,v\) in that order. Each integer central amount of magnitude \(N\) is a product of a commutator with horizontal side lengths at most \(\lceil\sqrt N\rceil\) and a remainder of at most that many unit steps. Norms on the finite coordinate blocks can be chosen freely.

Let \(\Omega\) be the finite-support binary strings on indices \(j\ge1\). Choose powers of two \(D_j\), strictly increasing with \(D_{j+1}\ge 4D_j\), \(D_1\ge4\), so large that
\[
 2^j \le \min\big(h(\sqrt{D_j}),\log(2+\sqrt{D_j})\big).
\]
Use a graph \(Y\) with vertices \((l,\omega)\in\mathbb Z\times\Omega\), vertical unit edges at fixed string, and a switch of bit \(j\) only at heights \(l\equiv D_j\bmod 2D_j\). There is at most one available switch at any height. The location graph is the Cartesian graph product \(X=G\times Y\). It is connected with bounded degree. Write \(o\) for the all-zero vertex and \(d_X\) for its distance.

Set \(N(t)=\#\{j:D_j\le2t\}\). In a height interval of length \(2t\), at most one bit of index \(>N(t)\) can be switched. Indeed all such heights are multiples of the smallest remaining \(D_j>2t\), and a nonzero multiple has only one relevant 2-adic valuation. Thus for \(t\ge1\)
\[
 c t^Q\le |B_X(x,t)|\le C t^Q 2^{N(t)}.
 \tag{TU2}
\]
The lower bound uses just fixed-string copies of \(G\times\mathbb Z\). For any fixed \(C_0\), \(2^{N(C_0t)}\le C_{C_0}\min(h(t),\log(2+t))\), since \(\sqrt{2C_0 t}\le t\) for large \(t\). This choice allows arbitrary fixed enlargements of support radii. Conversely a ball about \(o\) of radius \(10D_j\) contains all \(2^j\) settings of the first \(j\) bits, each with a full group ball and a height interval of radius \(D_j\). Travel up to \(D_j\) and back, switching the desired bits on the outward path, then make the other moves. Thus the ratio to \(t^Q\) is unbounded.

## 2. Slowing the Fourier mesh

Use [KT](../dimensions_20261227/kernel_anytime.md) and [CT, §2](compact_tracks.md) with the following mesh and depth. Fix \(\alpha=1/(4d+4)\), and for large dyadic frequency radii \(R\) put \(L=\lfloor R^\alpha\rfloor\). Choose integers \(s_R\to\infty\) with
\[
 s_R\le s_{2R}\le s_R+1,\qquad m_R=2^{s_R},\qquad
 M_R=(4m_R)^d=2^{u_R},\qquad
 M_R^2(2D_{2u_R})\le L^{1/2}.
 \tag{TU3}
\]
For example the maximal admissible integer \(s_R\ge0\) exists at all sufficiently large scales and tends to infinity. Increasing \(s_R\) by one multiplies the left side by at least four, so the increment condition holds there. Initial scales are avoided by the large auxiliary cutoff \(H\) of KT. Use \(M_R\) slots as in CT. Let \(m(r)\) interpolate the values \(m_R\) linearly on each dyadic interval. Then \(m(r)\asymp m_R\) on the comparable radii used in CT and \(|m'(r)|\le C m(r)/r\) almost everywhere.

For clarity, the mesh replaces \(r^\sigma\) in the amplitude argument. The CT profiles \(\phi\) satisfy
\[
 \|\phi(p)-\phi(q)\|_2\le C/m(|p|)
\]
for bounded observed shifts at large radii. This follows directly from the finite overlap and the scaled cosines. In the far sector use the same KT ramp \(\xi\), start \(R_0\), angle \(\theta_p\) and amplitudes
\[
 t(r)=\arctan(\xi(r)m(r)/R_0^2),\qquad
 w(p)=\sin(t(r))\phi(p),\qquad b_p=\sin\theta_p\cos(t(r)).
\]
Below \(R_0\) set \(t=0\). Beyond the ramp both \(|t'|/\cos t\) and \(|(\log\cos t)'|\) are \(O(1/r)\). On the ramp they are \(O(m(R_0)/R_0^3)\), using \(|\xi'|\le C/R_0\). The profile difference times \(\tan t\) is \(O(R_0^{-2})\). Integrating these bounds on bounded intervals gives the same small relative squared-distance bound for \((w,b)\) as in CT, hence (KT3). The head transitions are unchanged. On the positive support \(b_p^{-1}\) grows at most polynomially uniformly in \(H\), and for fixed \(H\), \(b_p\to0\).

Give each window its own copy of the depth-\(L\) solver (KL3)–(KL5). Use the scaled signed copies and the auxiliary cutoff split of KT. The slots \(k\) lie in a cube of side \(4m_R\) about the center \(c\in m_R\mathbb Z^d\). Number them by a Gray ordering of the strings on bits \(u_R+1,\ldots,2u_R\), putting zero in every other bit. Such an ordering is obtained recursively by concatenating the preceding ordering with its reverse, changing the new bit between them. Consecutive slots differ in one bit.

At successive depths \(\ell=0,\ldots,L\), the actual height will be \(l_\mathrm{end}-L+\ell\), with \(l_\mathrm{end}\) divisible by \(2D_{2u_R}\). As in CT, factor the unitary Fourier synthesis by at most \(M_R(M_R-1)/2\) consecutive-slot rotations and one diagonal. For a rotation changing bit \(j\), insert identity layers until its initial height allows that switch, a wait of less than \(2D_j\). A nonzero entry of this layer travels at most two edges in \(Y\), switching before the height step if needed. The adjoint uses the reverse path. By (TU3) the factors fit in \(O(L^{1/2})\) layers. Pad at the end by identities. In particular the last factor is the identity.

The scalar recombination, reverse couplings and diagonal Gram estimates in CT apply unchanged. In more detail, \(b\le L,\ |v|\le C L,\ |T|\le C b L\) for the state of (KL3), with uniformly many offsets and signed copies. The exponent bound uses \(L=o(R)\). The shell has polynomially many rows even counting all windows, so the positive-depth Gram on a given frequency is at most \(\nu b_p^2/8\) for large \(H\) after increasing the fixed amplitude exponent \(B_0\) in \(R^{-B_0\ell}\). Here \(\nu\) is the KT reserve fraction. The signed copies cancel in the weighted Gram. The scalar norm estimate is \(C\exp(-c'R^2+C_{B_0}L\log R)\). All nonzero incident frequencies satisfy \(|p|\asymp R\). These statements use only unitarity, bounded row and column counts of each factor, and the unchanged root Fourier identity.

## 3. Disjoint locations and a terminal frequency map

Place each circuit at
\[
    (b,v,c+T,\ l_\mathrm{end}-L+\ell,\ \omega_k)\in X .
 \tag{TU4}
\]
The \(G\)-coordinates are a left translate by a central element. Thus every internal edge has bounded length by the group displacement rule of KL and the switch schedule. We give the translations in height explicitly, allowing room for the terminal connections as well.

Fix large constants \(A,B\) such that \(A L\) bounds every terminal \(\|v\|_\infty\) with room for the bounded incident shifts, and \(B L^2\) bounds every \(\|T\|_\infty\). Take an integer \(P=\lceil C_1 L^2\rceil\) with \(C_1\) sufficiently large compared to \(A+B+1\). Encode the residue vector \(c\bmod P\) by its base-\(P\) number \(j(c)\in[0,P^d-1]\). As \(l_\mathrm{end}\) use the first multiple of \(2D_{2u_R}\) at least
\[
                        R+Pj(c).
\]
The extra height is \(O(P^{d+1})=O(R^{1/2})\). At the same scale differing residue vectors give height separation at least \(P-2D_{2u_R}\), and equal residue vectors at different centers give a central-coordinate separation at least \(P\). At different scales the height separation is comparable to the larger \(R\). This proves disjointness and uniformly bounded multiplicity in (TU4).

For the base \(b=0\) use
\[
 Z=\mathbb Z^d_T\times Y
\]
with its Cartesian graph metric, the central factor using unit steps. It is important here to use the ordinary central lattice distance intrinsic to this base. It need not be comparable to the distance in the full group. On \(Z\) prescribe \(\Phi(0)=0\) and
\[
 \Phi(t,l_\mathrm{end},\omega_k)=k
           \qquad(\|t-c\|_\infty\le (B+A+2)L^2)
 \tag{TU5}
\]
for every window and slot. Within a fixed window, distinct slots have \(Y\)-distance at least \(D_{u_R+1}\), since one of those bits must switch and the end height is divisible by all relevant periods. This dominates the raw slot diameter \(O(m_R)\). Between windows of the same scale the separation is \(\gtrsim L^2\) by the choice of \(P\), and \(\|k-k'\|_\infty\le\|t-t'\|_\infty+O(L^2)\). Between scales, or from zero, the height separation suffices. Thus the prescribed values are uniformly Lipschitz. Extend componentwise to all \(Z\) by the infimum formula of CT with a common integral Lipschitz constant.

## 4. Finite sets of reservoir incidences

The base portion of \(E_p\) consists of all
\[
 (0,p-\Phi(z),z),\qquad d_Z(z,0)\le C_2(1+\|p\|_\infty).
 \tag{TU6}
\]
The tuple here uses the \(G\)-coordinates \(b,v\), followed by the \(Z\)-coordinates \(t,l,\omega\). These sets are connected by bounded jumps and have bounded Hausdorff distance for nearby \(p\), using shortest paths to zero for the bounded excess in radii. The anchor is \((0,p,0,0,0)\). All base points lie at distance \(O(1+|p|)\) from \(o\) in \(X\), since every path in the base lifts with bounded jumps. Each address determines \(p\).

For a window and slot put
\[
 h_p(k)=\min\{L,\ (A L+L-\|p-k\|_\infty)_+\}.
\]
Use integral \(A,B\) in the choices above. For \(1\le b\le h_p(k)\), adjoin
\[
 (b,p-k,t,l_\mathrm{end},\omega_k),\qquad
 \|t-c\|_\infty\le B L^2+(L-b)(A+1)L .
 \tag{TU7}
\]
For a nonempty addition one has \(|p|\asymp R\). Its level zero is already included in (TU6) for \(C_2\) sufficiently large. Indeed the prescribed central coordinates have size \(O(R)\), and reaching the string from zero at the end height costs \(O(R)\), since the largest relevant switch height is \(o(R)\). This proves the assertion by (TU5). Lowering \(b\) by one subtracts \(p-k\) from \(t\), within the enlargement of the next slice. Thus every point connects to the base in at most \(L\) steps. Nearby \(p,q\) have heights differing by at most \(\|p-q\|_\infty\). Lower any excess levels first, then change \(v\) by \(q-p\) at fixed \(t\). At level zero, the target is in (TU6) by the same estimate, enlarging \(C_2\) for bounded shifts. This proves a uniform Hausdorff bound. Equations (TU5) and (TU7) give pointwise multiplicity one across \(p\). The wider slices at smaller \(b\) are needed because the change of \(t\) in the group step can have size comparable to \(L\).

For the terminal slot \(k\), incident frequencies in the frame and outstanding equation are \(p=k+v+O(1)\) by the last identity factor and the KL state rule. Thus (TU6)–(TU7) meet every required incidence within bounded distance by changing \(v\) alone. The same argument covers a zero terminal row with a nonzero equation. This verifies all finite-set requirements of [CR, §1](compact_reservoirs.md) in the metric of \(X\).

## 5. Infinite reservoirs with one replaceable coordinate

Apply the clipping and folding of [CR, §2](compact_reservoirs.md) to \(p\), obtaining the type \(u(p)\), zero on \(\|p\|_\infty\le H_1=C_3(1+H)\). In the \(d+1\) integer coordinates \(x=(v,l)\) use the unsplit moving centers of [D1](../dimensions_20261227/duality_max.md). Write
\[
             C_p=\prod_{i=1}^{d+1} A_{p,i},\qquad c_p=F_{u(p)}(0).
\]
The product structure follows directly from (3) of D1, since for fixed type each coordinate only uses its own base cell. Each \(A_{p,i}\) is \(O(1+|p|)\)-dense, and has bounded Hausdorff distance from \(A_{q,i}\) for nearby \(q\), by D1 at a common base point. Each point of \(\mathbb Z^{d+1}\) belongs to at most polynomially many \(C_p\) in \(1+H\). Near frequencies have every point as a center.

Keep \(t,\omega\) free. Define \(W_p\) as the union of the following \(d+2\) sets.

* In the first set, \(x\in C_p\) and \(b\) is free.
* For each \(i\), impose \(b\in A_{p,i}\) and \(x_j\in A_{p,j}\) for \(j\ne i\), leaving \(x_i\) free.

Each set tests a copy of \(C_p\) on specified coordinates. This gives the polynomial multiplicity bound and the near-frequency covering. Changing each constrained coordinate by a bounded amount suffices to pass to \(W_q\) for nearby \(q\). Changes to \(b\) use the group step with its central drift, allowed since \(t\) is free.

Connect the anchor of \(E_p\) to \((b=0,x=c_p,t=0,\omega=0)\) by first moving \(t\) to \(p\) coordinatewise with \(v=p,l=0\), then \(x\) to \(c_p\) coordinatewise at \(t=p\), then \(t\) back to zero. Call this path \(I_p\). Multiplicity on the three legs is bounded respectively by the marking \(v=p,\ t=p,\ x=c_p\), the last using D1. Their Hausdorff distances at nearby frequencies are bounded by the variation of the endpoints, with the same coordinate order. These paths have length \(O(1+|p|)\).

We claim that \(\mathcal R_p=E_p\cup I_p\cup W_p\) satisfies the analogue of (CR2). With \(o_p=(b=0,x=c_p,t=0,\omega=0)\), each \(y\in\mathcal R_p\) can reach \(o_p\) along a path inside the set with uniformly bounded jumps and
\[
 d_X(o,w)+d_X(w,y)\le d_X(o,y)+C(1+|p|)
 \tag{TU8}
\]
for every visited \(w\). This is immediate on \(E_p\cup I_p\) by the established radius and connectivity bounds. For the infinite set write \(r_p=1+|p|\). Snap an arbitrary point of \(X\) to the first set of \(W_p\) by applying \(F_{u(p)}\) to \(x=(v,l)\), at fixed \(b,t,\omega\). This costs \(O(r_p)\) in the ambient distance. In particular the snap of \(o\) is \(o_p\). An initial \(y\) in the first set can instead snap to itself. For \(y\) in the \(i\)-th replacement set, first restore the free coordinate to its snapped value while the others stay fixed. This reaches the first set in \(O(r_p)\) steps.

It remains to join snaps of adjacent points through \(W_p\) inside a ball of radius \(O(r_p)\) about the first point. Start from the first snap and adjust \(b\) by the original \(b\)-step, if any. To move a constrained \(x_i\) to its next center, temporarily move \(b\) to a nearest element of \(A_{p,i}\), then move \(x_i\) inside the replacement set, then restore \(b\). Do this one coordinate at a time. If the original edge switches a bit, free \(l\) this way, visit the original switch height, switch the bit, and reach the new snapped height before restoring \(b\). All the horizontal displacements and the total length so far are \(O(r_p)\). The two snaps and the point reached are within \(O(r_p)\) of the first original point. The latter point and the desired second snap now differ only by a central displacement, necessarily of size \(O(r_p^2)\) by the group norm estimate. Correct it by coordinatewise central unit steps. All intermediate central displacements have norm \(O(r_p)\) in the ambient group metric, so the required ball bound holds even if this final path has length \(O(r_p^2)\).

Apply this joining procedure to successive points on a shortest path in \(X\) to \(o\) from the initial first-set point. Every visit is within \(O(r_p)\) of some point of that geodesic. This proves (TU8) by the triangle inequality, including the possible initial adjustment. Loops may be erased. This proof uses a bound on the visited positions and needs no bound on the length of the detours.

## 6. Completion, positive motion and growth

Put \(\mu(y)=C_\rho \rho^{d_X(o,y)}\), \(0<\rho<1\) a sufficiently small fixed constant. Uniform polynomial ball bounds give normalization and \(\sup_w\sum_y\rho^{d_X(w,y)}<\infty\). Use the two clusters, the head and ordinary laws and the replication amplitudes of [CR, §3](compact_reservoirs.md). In particular the principal circuits occur once, and the simplex groups and bounded-width corrections replicate with squared amplitudes \(\mu(y)/\mu(\mathcal R_p)\) on their respective sets. The anchor gives \(\mu(\mathcal R_p)\ge e^{-C(1+|p|)}\), and near frequencies give one. Uniform bounded-radius ball counts in \(X\), polynomial multiplicity in \(H\) and bounded neighboring probability ratios give (CR3)–(CR7). The roles of the near and outer sectors are unchanged. In particular all near couplings use rows present at every location with common factor \(\sqrt{\mu(y)}\), and the terminal estimate uses \(|p|\asymp R\) and \(d_X(o,y)=O(R)\).

Use (TU8) and the bounded Hausdorff distance to transport the residual matrix charges along the same bipartite paths as in CR §5. In (CR8) the bound is now
\[
 \sum_{y:\,w\text{ visited from }y}\mu(y)
 \le C e^{C(1+|p|)}\mu(w)\sum_y\rho^{d_X(w,y)} .
\]
Thus the same absolutely convergent Hermitian solution has uniformly bounded jumps and norm smaller than every inverse power of \(H\). This also verifies that the number of channels at a location is polynomial in \(1+H\) independently of that location.

For the spatial motion a product walk is unnecessary. Let \(\Delta\) bound the degree of \(X\). For adjacent distinct \(x,y\) put
\[
 K(x,y)=(4\Delta)^{-1}\min(1,\mu(y)/\mu(x)),
\]
and fill the diagonal to total one. This reversible kernel is lazy, with positive uniform lower bounds on all holds and edges. It has a norm gap off constants. To see this, choose for each nonroot \(y\) a predecessor \(y^-\) one step nearer \(o\). For \(g=f-f(o)\), the pointwise inequality \(|g(y)|^2\le 2|g(y)-g(y^-)|^2+2|g(y^-)|^2\) gives
\[
 (1-2\Delta\rho)\|g\|_{L^2(\mu)}^2
 \le 2\sum_{y\ne o}\mu(y)|f(y)-f(y^-)|^2
 \le 8\Delta\langle f,(I-K)f\rangle_\mu .
\]
Take \(2\Delta\rho<1\) and use \(\operatorname{Var}_\mu f\le\|g\|_2^2\). Laziness supplies nonnegative spectrum. Take a fixed power \(K^N\) giving the complementary norm bound in CR §6 and dominating all required spatial displacements. Both the power and its positive lower bound on those pairs are independent of large \(H\).

The half-step argument of CR §6 therefore applies. The retained low density has a strictly positive lower bound, and polynomial conditional counts and label bounds are dominated by the high operator decay. Fix \(H\) sufficiently large. The resulting nonnegative half-step is positive between every pair of conditional atoms over equal or neighboring locations. It preserves the unit, has the exact cutoff and satisfies both isometry propagation identities. Squaring gives the required positive semidefinite step and all strict-gap words. For compactness, the principal shift error on the frequency tail is bounded by the supremum of neighboring profile differences, which tends to zero by §2. All nonprincipal high channels have tail Gram bounded by \(\operatorname{diag}(b_p^2)\), whose tail norm tends to zero, and the observed multipliers are bounded. The same compactness follows for every retained linear combination.

Each location has a positive finite number of atoms uniformly bounded after fixing \(H\). Every support edge projects to a bounded-length jump in \(X\), and every path of neighboring locations lifts with arbitrary choices of atoms. The estimates of §1 now give (TU1) and unbounded ratios to \(r^Q\) on a sequence of balls. This finishes the proof. \(\square\)

## 7. What the construction leaves open

The argument reduces the growth cost of the Fourier slots to an arbitrarily slowly diverging factor. It retains the two-step nilpotent state geometry and the separate reversal depth. Even a single fixed-string copy contains \(G\times\mathbb Z\). Thus there is also the equal-growth obstruction of [RCT, §5](review_compact.md) to a placement at \(Q\) using these locations. Neither the exponent nor the loss in (TU1) is asserted to be optimal among general comparison graphs. The unrestricted Euclidean minimum for the first four-torus band is unaffected by this argument.
