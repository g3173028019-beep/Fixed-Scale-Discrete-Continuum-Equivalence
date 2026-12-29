# A separated Euclidean placement with the same small support growth

**Theorem TUE.** In [TU](focus_torus_upper.md) one can simultaneously require a placement on an \(a\)-separated subset of \(\mathbb R^{3d+3}\) with bounded Euclidean jumps, for the very same system satisfying (TU1). In particular, for the first square four-torus band the spatial support can have uniform graph growth exponent 14 inside \(\mathbb R^{15}\), with \(O(r^{14}h(r))\) for any prescribed slowly divergent \(h\) as in TU. This includes the full reversible stochastic step with compact errors, all retained positive-gap words and the complete cutoff. The subset does not fill the ambient lattice.

The requirement here is simultaneous. [CR](compact_reservoirs.md) fills the whole lattice and has support growth of degree \(3d+3\). The graph in TU has smaller growth but its product with a branching depth line was not placed in Euclidean space there. We change that line so that only two tracks ever move at one height, and label all static tracks by perturbations of the normal vectors from [CI](compact_immersion.md). Both changes are needed in the proof below. [TUV](focus_torus_upper_volume.md) gives a placement in which even counting all sites in ambient Euclidean balls has exponent \(3d+2\).

## 1. A line with separately scheduled switches

Use \(G\) and its word metric as in TU. Write \(Q=3d+2\). Fix the scale base \(B\) sufficiently large as specified in §3. Choose an increasing sequence of distinct positive integers \(k_i\) for \(i\ge1\) such that
\[
 D_i=B^{k_i},\qquad
 i+1\le\min(h(\sqrt{D_i}),\log(2+\sqrt{D_i})).
\]
The graph \(Y'\) has vertices \((l,i)\in\mathbb Z\times\mathbb N_0\). At each \(i\) give it all unit height steps. Permitted extra edges join \((l,i-1)\) to \((l,i)\) for individual scheduled pairs \((l,i)\), \(i\ge1\). Require
\[
   |l-l'|\ge 2D_i+2D_{i'}
       \quad\text{for different scheduled pairs }(l,i),(l',i').
 \tag{E1}
\]
Every \(i\ge1\) occurs at least once. The location graph is \(X'=G\times Y'\).

The product is connected and has bounded degree. For a radius \(r\) ball the accessible heights are contained in a length \(2r\) interval. If that interval contains a switch with \(D_i>r\), it contains no other switch by (E1). Otherwise the switches it contains act within the first \(1+\#\{i:D_i\le r\}\) tracks, indexed from zero. A starting track outside them stays fixed. Thus
\[
 c r^Q\le |B_{X'}(x,r)|\le
     C r^Q\big(2+\#\{i:D_i\le r\}\big).
 \tag{E2}
\]
As in TU this gives the desired growth under any fixed enlargement of radii. We next place this entire graph in \(3d+3\) integer coordinates.

## 2. The marked central coordinates

Use all constants and frames in CI §§1–5. In particular \(L_k=B^k\), \(B^\gamma=B e^{-1/100}\), \(c_k\in[e^{-2A_0},1]\), \(P_k\) acts on \(N=\mathbb R^{d+1}\), and
\[
 W_k=G_m\cdots G_{k+1},\quad
 G_ka'_j=P_k e_j,\quad G_ke_j=a'_j\quad(1\le j\le d),\qquad
 G_ke_0=P_ke_0 .
\]
Here \(m\) is a finite truncation level. The map before subtracting the value at the identity in CI is
\[
       f_m(g)=\sum_{k=0}^m L_k^\gamma c_k W_k h_k ,
       \qquad g=(b,v,T).
\]
All these frames and functions are evaluated at \(g\). Put
\[
       n_{m,k}(g)=W_k P_k e_0,\qquad \|n_{m,k}(g)\|=1 .
\]
For each positive track \(i\) let \(S_i\) be the set of heights of all switches incident to track \(i\), and set \(\lambda_i(l)=\min(1,\operatorname{dist}(l,S_i)/D_i)\). At a switch joining \(i-1,i\), all positive tracks involved have value zero there. At every height at most two positive tracks have value less than one, by (E1) and \(D_{i-1}<D_i\). On each track the function is \(1/D_i\)-Lipschitz.

With a small constant \(\epsilon>0\) to be fixed independently of large \(B\), define
\[
 \begin{split}
    F_m(g,l,i)&=f_m(g)+E_m(g,l,i),\\
    E_m(g,l,i)&=\epsilon\lambda_i(l)L_{k_i}^\gamma
                  c_{k_i} n_{m,k_i}(g)
                   \quad(1\le i,\ k_i\le m).
 \end{split}                                                    \tag{E3}
\]
Use \(E_m=0\) on track 0 or when \(k_i>m\). An edge of \(Y'\) has bounded change in (E3) since both marks vanish at a switch and a height step costs at most \(\epsilon D_i^{\gamma-1}\). The frame estimates of CI give changes bounded by \(C_B L_k^{-1}\) for \(c_k n_{m,k}\) under group generators, uniformly in \(m\), and changes bounded by \(C L_k^{-2}\|\Delta\|_\infty\) when \(T\) changes by \(\Delta\) at fixed \(b,v\), with \(C\) independent of \(B\). For the first bound sum the generator estimates for the orthogonal factors of \(W_k\) and use (CI6). For the second sum the central estimates, noting that \(c_k\) is independent of \(T\). The \(f_m\) terms have uniformly bounded generator changes by CI. Hence \(F_m\) has uniformly bounded edge changes on \(X'\).

## 3. Separation with the marks

Fix \(b,v,l\). It suffices to separate the following pairs of central arguments and track indices by a uniform positive amount as soon as the truncation is sufficiently large for each pair.

1. Points on the same track with \(T\ne T'\), regardless of \(\lambda_i(l)\).
2. Points on distinct static tracks. Here track 0 is static by definition, and a positive track is static when \(\lambda_i(l)=1\).

The exceptional moving tracks will be counted separately. This avoids any need to keep a changing track separated from all the static ones during a switch.

Write \(D=\|T'-T\|_\infty\). For \(D=0\) and distinct static tracks take the larger positive mark index \(j=\max(k_i,k_{i'})\), omitting the zero track from this maximum. For \(m\ge j\) the reverse triangle inequality gives mark separation at least
\[
                 \epsilon L_j^\gamma(e^{-2A_0}-B^{-\gamma}).
\]
For \(D>0\) use the smallest \(k\) with \(D\le a_k L_k^2\) as in CI §5, so
\[
      \delta/B^2<x=D/L_k^2\le a_k\le 9/20 .
\]
Take \(m\) large enough to include \(k\) and any marks of the pair. We record three uniform consequences of that proof for the ordinary unmarked difference.

* Its norm is at most \(C L_k^\gamma\). Indeed terms of index at most \(k\) give a geometric sum, and all coarser terms have central changes at most \(C D L_j^{\gamma-2}\).
* For \(x>\delta\) the separation is at least \(c L_k^\gamma\).
* For \(x\le\delta\) the absolute projection on \(\xi=W_kP_k e_p\) at the first point, for an index \(p\) attaining \(D\), is at least \(c x L_k^\gamma\).

Here \(c,C\) can be fixed independently of sufficiently large \(B\). In CI the ordinary small-difference comparison retains a margin \(6r_p-4.7r_p\) before errors tending to zero, the exceptional comparison retains at least \(3c_1/4\), and \(c_k\ge e^{-2A_0}\). The large-difference comparison is on the compact ordinary range. These give the claimed uniformity.

First suppose the pair has different static tracks and its larger mark index \(j\) exceeds \(k\). Its mark difference has norm at least \(\epsilon L_j^\gamma(e^{-2A_0}-B^{-\gamma})\), even though the normals are evaluated at different central points. This dominates \(C L_k^\gamma\) for \(B\) large after fixing \(\epsilon\). If the points are on one track of index \(j>k\) in the scale list, the common amplitude and the central Lipschitz bound instead give a change at most
\[
        C\epsilon D L_j^{\gamma-2}
               \le C\epsilon x L_k^\gamma B^{\gamma-2}.
\]
This can be absorbed in the corresponding lower estimate for either \(x\) regime.

It remains to allow any two mark indices at most \(k\), including the possibility of zero marks. For \(x>\delta\) the cost is at most \(2\epsilon L_k^\gamma\). For \(x\le\delta\), at the first point the normal \(n_{m,k}\) is perpendicular to \(\xi\). The same is true of \(n_{m,k-1}\), since \(W_{k-1}N=W_kG_kN\) is orthogonal to \(W_k G_k a'_p\). At the second point these orthogonalities hold relative to its own direction, differing from \(\xi\) by at most \(C x\) by the central frame estimates. Thus the total projected cost of marks of indices \(k,k-1\) is at most \(C\epsilon x L_k^\gamma\). The remaining two marks, if present, cost at most
\[
          2\epsilon L_k^\gamma B^{-2\gamma}
            \le (2 e^{1/50}/\delta)\epsilon x L_k^\gamma .
\]
Choose \(\epsilon\) small in terms of the fixed comparison constants, then choose the integer \(B\) sufficiently large for CI and the preceding estimates. This gives in every case a positive lower bound independent of the points and of all sufficiently large truncations. Indeed \(x>\delta/B^2\) in the only estimate with a small factor \(x\).

Subtract \(F_m(o)\), and take a diagonal limit over the countable graph. The uniform edge estimates and connectedness give pointwise boundedness of the differences, hence a subsequence. The separation estimates pass to the limit. After fixed rescaling and integer floors the resulting map \(J:X'\to\mathbb Z^{2d+1}\) separates the two classes of pairs above. Therefore
\[
          (b,v,T,l,i)\longmapsto(b,v,l,J(b,v,T,l,i))
                     \ \in\ \mathbb Z^{3d+3}
 \tag{E4}
\]
has bounded jumps and fibers of size at most three. At any fixed \(b,v,l\), the static tracks together contribute at most one preimage, and each of the two possible moving tracks at most one. This proves the placement assertion for every schedule satisfying (E1).

## 4. Schedules for the actual comparison

We specify all changes to TU §§2–6. Retain the depth \(L=\lfloor R^{1/(4d+4)}\rfloor\), choose \(m_R=2^{s_R}\) with the same adjacent-scale condition, \(M_R=(4m_R)^d\), and now require
\[
                 10 M_R^2 D_{M_R}\le L^{1/2}.
\]
The maximal integer \(s_R\) satisfying this for large dyadic \(R\) tends to infinity and increases by at most one at each doubling. The slow profile and amplitude proof remains valid. Use tracks \(0,\ldots,M_R-1\) in any fixed ordering of the raw slots. Factor the Fourier unitary by consecutive-slot rotations as in CT. Reserve the full triangular sequence of pairs even if a particular rotation happens to be the identity. The sequence, independent of the window center, visits each consecutive pair at least once.

With \(P,j(c)\) from TU §3 take the terminal height exactly \(R+Pj(c)\). Reserve the height interval of length \(L\) ending there. Make these reservations for every residue code at every sufficiently large scale, sharing the schedule for equal codes. Their interiors and endpoints are disjoint. Indeed \(P\gg L\) and the whole extra offset at scale \(R\) is \(O(R^{1/2})\). In a reserved interval allot \(4D_i+1\) successive layers to a rotation of tracks \(i-1,i\). Schedule its switch at the middle initial height of these layers and use identity factors everywhere else in this allotment. The consecutive allocations have switch distances at least \(2D_i+2D_{i'}\). Include a diagonal layer and pad by identities. The allocated rotations use \(O(L^{1/2})\) layers in total, leaving at least \(L/2\) at the end with no switches. These prescriptions across intervals give (E1) and every positive track eventually occurs.

Each nonzero rotation entry travels at most two steps of \(Y'\). At a terminal height any two distinct tracks are at distance at least \(L/2\), since reaching any switch requires that much height travel for large \(R\), including switches in other reserved intervals. This dominates \(O(m_R)\) and gives the within-window bound for (TU5). Starting at height zero on track zero, all \(M_R\) tracks at the terminal height are reachable with \(O(R)\) steps. First reach the interval, then visit the switches for the desired successive pairs in it, at cost \(O(M_R L)=O(R)\), allowing backtracking. This proves the bound used to place (TU7) over (TU6). All other separation and incidence estimates in TU §§3–4 use only the center and residue heights, the group steps and the Cartesian metric on the base. They are unchanged.

TU §5 works on \(X'\) verbatim with the track index replacing the string. Each track has every vertical step and the free-height excursion can visit the original switch height for an edge of \(Y'\). Uniform growth, the flow estimate and the positive walk in TU §6 now follow using (E2). All required jumps in that proof are controlled in \(X'\) itself, before applying (E4).

The physical locations after completing the stochastic step have at most a fixed number of atoms per location of \(X'\). Compose the location projection with (E4), multiply integer addresses by a common integer exceeding the fiber bound including these atoms, and distinguish atoms in each fiber by consecutive offsets on the first axis. Multiply the result by \(a\). This gives an \(a\)-separated placement with a finite jump bound. The support growth satisfies (TU1), since the support did not change under placement. No extra edges are added at accidental Euclidean contacts.

Finally the growth ratio to \(r^Q\) remains unbounded. For a reserved interval at scale \(R\), from track zero at its end one can reach each track below \(M_R\) at the same height in \(O(M_R L)\) steps. A ball of a sufficiently large fixed multiple of \(M_R L\) therefore contains a group ball and a height interval of radius \(M_R L\) on each such track. The resulting ratios are bounded below by a positive multiple of \(M_R\to\infty\). This holds also after the physical transfer since all neighboring location pairs communicate. Thus the construction itself cannot be placed with bounded jumps at \(3d+2\) in separated Euclidean space. This completes the proof. \(\square\)

## 5. Interpretation for the integer threshold

For this system, \(3d+3\) is the least Euclidean dimension by the final count and (E4). The support growth exponent can therefore be one less than the minimal placement dimension of a particular comparison, with the excess above the critical power as small as prescribed. A reduction of the general integer minimum to 14 on the four-torus would need additional changes. These locations retain a whole fixed-track copy of \(G\times\mathbb Z\), which independently carries the equal-degree obstruction of [RCT](review_compact.md).
