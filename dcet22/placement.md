# An exact reduction of the logarithmic endpoint to finite metric placement

## 1. Why a finite comparison is relevant

Fix \(n\ge2\), use maximum norm in the target and \(\ell(r)=\log(2+r)\). A placement is an injective Lipschitz map to the integer lattice, equivalently a uniformly separated real placement with bounded jumps, by [P](../dcet2/placement.md). For a finite metric space \(S\) of minimum nonzero distance one and \(N=|S|\ge2\), put
\[
 \Delta_n(S)=\sup_{x\in S,\ r\ge1}|B_S(x,r)|^{1/n}/r,\qquad
 J_n(S)=\inf_{p:S\hookrightarrow\mathbb Z^n}\operatorname{Lip}(p).
\]
The normalized worst finite ratio is
\[
                     F_n(N)=\sup_{2\le |S|\le N}
                                      J_n(S)/\Delta_n(S).
\]
We distinguish two universal thresholds. One is the infimum of \(\alpha\) for which \(F_n(N)=O(\ell(N)^\alpha)\). The other is the infimum of \(b\) for which every connected unit-edge graph with uniform ball bound \(O(r^n/\ell(r)^b)\) admits placement in dimension \(n\). Only the number of coordinates is prescribed. The jump constant may depend on the graph.

**Theorem PE.** For each \(b\ge0\) there is a connected graph \(X=X(n,b)\) of degree at most \(2n+3\), with
\[
                 V_X(r)\asymp r^n/\ell(r)^b,
\]
for which placement in \(n\) dimensions implies the uniform estimate
\[
                        F_n(N)\le C\,\ell(N)^{b/n}.              \tag{PE1}
\]
The graph can be one-ended. It is assembled from finite blocks, each one of polynomial size and diameter in the number of points represented. For each \(N\) the obstruction can therefore already be tested on finite bounded-degree graphs. An arbitrary finite metric, with no initial degree, aspect ratio or geodesic assumptions, can be used as the datum of one block.

More precisely, for every such \(S\) and sufficiently large \(N=|S|\) there is a finite graph \(G(S)\) with the same degree bound, \(V_{G(S)}(r)\le C_{n,b} r^n/\ell(r)^b\), and
\[
               J_n(G(S))\ \ge\
          c_{n,b}\frac{J_n(S)}{\Delta_n(S)\,\ell(N)^{b/n}}.       \tag{PE2}
\]
The [quantitative converse for the same blocks](placement_blocks.md) shows this reduction is sharp up to constants. This identifies the exact finite obstruction inside one explicit family of unit-edge graphs. It does not by itself identify the threshold for unrestricted infinite graphs.

In particular a positive result at the bare volume deficit \(b=n\) requires an \(O(\log N)\) bound for the normalized finite placement problem on **all** \(N\)-point metrics. The finite theorem of [PU3](../dcet21/power_uniform.md) presently gives \(O((\log N)^{1+1/n})\) by the additive method, whose scheduling barrier is [PB](../dcet21/power_barrier.md). Conversely, a family of finite metrics requiring a larger exponent than \(b/n\), or an unbounded extra factor at equality, directly gives a counterexample to the profile-only assertion at \(b\).

## 2. Encoding the metric by a bounded-degree core

Write \(\Delta=\Delta_n(S)\), \(a=N^{10}\), \(L=N^5\). We may replace the original distance \(d\) by \(d'(x,y)=\min(d(x,y),N)\). This metric retains its minimum distance and \(\Delta\), since \(N^{1/n}/N\le1\le\Delta\). A Lipschitz bound with respect to \(d'\) also holds for the original metric. The truncated metric will be used for the upper volume and lower placement estimates.

At each \(x\in S\) take a rooted binary tree with \(N-1\) leaves, one for every \(y\ne x\), depth at most \(\lceil\log_2 N\rceil+1\) and \(O(N)\) vertices. Replace every tree edge by a separate path of length \(L\). Connect the leaf for \(y\) at \(x\) to the leaf for \(x\) at \(y\) by a separate path of length \(\lceil a d'(x,y)\rceil\). Call the roots \(o_x\). Their distances satisfy
\[
                a d'(x,y)\le d_G(o_x,o_y)\le 2a d'(x,y).
                                                                   \tag{PE3}
\]
Indeed traveling between trees costs at least the corresponding scaled distance and the triangle inequality applies. The direct cable gives the upper bound since travel within each tree costs \(O(L\log N)=o(a)\). A decoration attached at a single root cannot decrease distances within this core.

Each core ball of radius \(1\le r<L/3\) meets just a bounded number of initial segments of subdivided edges by the lower length bound and degree. Its size is \(O(r)\). For \(r\ge L/3\) each of the \(O(N^2)\) paths contributes \(O(r)\) vertices even if the ball center is in the interior of a path. To see this, any such vertex is either within distance \(r\) along that path of a path endpoint or within that distance of the center on the same path. Since \(N^2\le C r^{n-1}/\ell(r)^b\) in this regime, the desired volume bound holds on the core. These arguments remain valid for the core part of a ball in the final graph, by entering through an attaching root.

## 3. Thickened vertices with small uniform volume

Give every root its own decoration. Let \(u=\lceil \ell(N)^{b/(n-1)}\rceil\) and let \(k=\lfloor a/(4n\Delta u)\rfloor\). Take the integer \(n\)-cube \(\{0,\ldots,k\}^n\) with ordinary unit edges, subdivided into paths of length \(u\). Identify its zero corner with that root. For sufficiently large \(N\), \(a/\Delta\ge N^{10-1/n}\) ensures \(k\gtrsim a/(\Delta u)\). These are disjoint decorations of diameter at most \(a/(4\Delta)\), each with
\[
              M\asymp k^n u\asymp
                     \frac{a^n}{\Delta^n\ell(N)^b}                 \tag{PE4}
\]
vertices. The constants in all comparisons may depend on \(n,b\). A ball in one decoration has size \(O(r+r^n/u^{n-1})\) by the same subdivision count, using \(O(r)\) at \(r\le u\) and counting \(O((r/u)^n)\) incident original vertices when \(r\ge u\).

The degree of the assembled graph is at most \(2n+2\), since a tree root receives only the \(n\) positive-direction incidences of its cube. Its diameter is \(O(aN)\), and its total size is polynomial in \(N\). To bound the full ball volume, it suffices to use \(1\le r\le C aN\), so that \(\ell(r)\le C'\ell(N)\). Below \(a/3\) the ball can meet only one decoration, by (PE3), since distinct decorations are at least \(a\) apart. For \(r\ge a/3\), project the center to its attaching root if needed. Among the decorations that meet the ball, choose one. Every other such root is within \(2r\) of that root, since any path between different decorations passes through both roots. Consequently at most
\[
                         C \Delta^n(r/a)^n
\]
decorations meet the ball. This follows from (PE3) and the definition of \(\Delta\), using the minimum distance for \(2r/a<1\). Their combined size is \(O(r^n/\ell(N)^b)\) by (PE4). Increasing the constant at bounded radii and using eventual monotonicity above the diameter proves the full upper bound.

## 4. Extracting the finite metric placement

Suppose \(G(S)\) has an integer placement of jump at most \(J\). All \(M\) occupants of the decoration at \(x\) lie in the target cube of radius \(Ja/(4\Delta)\) about the image of \(o_x\). Divide the lattice into disjoint integer boxes of side
\[
                           k_0=\lfloor M^{1/n}\rfloor .
\]
Every subfamily of \(l\) decorations occupies at least \(l\) boxes, since their images are disjoint and a box holds only \(k_0^n\le M\) lattice vertices. By the finite marriage theorem choose a distinct occupied box for each decoration. Its box index \(p(x)\) is an integer vector, and
\[
             \|p(x)-p(y)\|_\infty
                  \le 1+J(2a d'(x,y)+a/(2\Delta))/k_0
                  \le C J\,\Delta\,\ell(N)^{b/n} d(x,y).
\]
This proves (PE2) using no assumed alignment of the decoration with the coarse placement.

## 5. A single graph and a finite reduction

Restrict first to a sequence \(S_j\) on sizes \(N_j\) tending strictly to infinity, chosen so that \(J_n(S_j)/(\Delta_n(S_j)\ell(N_j)^{b/n})\) is unbounded if that is possible. The estimate \(J_n(S)\le\lceil N^{1/n}\rceil\) by arbitrary assignment to a box and \(\Delta_n(S)\ge1\) ensure the sizes can tend to infinity. If these ratios are bounded, any sequence with sizes increasing sufficiently fast works. Pass to a subsequence for which \(D_j=N_j^{11}\) at least doubles. Use blocks \(G(S_j)\), joined by one extra edge each to a single integer ray at distinct addresses \(p_j=\lceil 10 D_j\rceil\). The sizes are \(O(D_j^n/\ell(D_j)^b)\) by the diameter and ball bound. Add a second class of blocks on that ray. At every dyadic integer \(s\) sufficiently large attach an \(n\)-dimensional box with grid edge length \(u_s=\lceil\ell(s)^{b/(n-1)}\rceil\), side \(\lfloor s/u_s\rfloor\) before subdivision, by one extra edge at address \(s\). Choose distinct ray addresses for these two lists by moving any coinciding \(p_j\) forward by one. There is no loss of geometric separation of consecutive addresses in either list. The added boxes have size \(\asymp s^n/\ell(s)^b\) and uniform ball upper bounds as in Section 3. No root degree exceeds \(2n+3\).

In a ball of radius \(r\) around a ray vertex, all blocks of size parameter \(\le r\) add at most \(O(r^n/\ell(r)^b)\) by geometric summation. For a direct proof split small parameters at \(\sqrt r\), summing powers of the parameter in the first portion and using comparability of the logarithms in the larger portion. The segment of length \(2r\) meets a bounded number of the remaining attachment addresses. Apply the uniform internal estimates to these. A ball centered off the ray is bounded by the contribution in its own block plus one ball around its ray address. The matching lower bound follows by choosing an added dyadic box of diameter at most \(r\) and size parameter comparable to \(r\). Removing a long enough finite initial segment of the ray and all its incident finite blocks leaves exactly one infinite connected remainder. Thus the graph is one-ended.

Restricting any placement of the assembled graph to each of its blocks preserves the jump bound, which proves (PE1). If the goal is a fixed, explicitly universal family, concatenate blocks for every finite rational metric with minimum distance one, along the same ray choosing the addresses successively at least twice the preceding one and at least \(10N^{11}\). For this variant fix a sufficiently large starting \(N\). Sizes smaller than this are irrelevant to the finite placement estimate. The graph ball bound still holds by charging each block to its **address**, which upper bounds the size parameter. Every finite metric normalized as above is approximable for this purpose by a rational one between \(d\) and \(2d\) preserving the minimum, for instance by ceiling the distances. Then \(\Delta_n\) only decreases, and \(J_n(d)\le 2 J_n(\lceil d\rceil)\). This proves PE. \(\square\)

The reduction is valid for any fixed \(b\ge0\), including the bare \(n+1\) and the expander threshold \(n\). The same argument with \(\ell(r)^b\) replaced by a positive slowly increasing denominator \(B(r)\) applies if \(B(r)\) is nondecreasing, \(B(r)/r^\epsilon\to0\) for every \(\epsilon>0\), \(B(t^{12})=O(B(t))\), and \(r^n/B(r)\) is eventually increasing. In this version use \(u\asymp B(N)^{1/(n-1)}\), \(u_s\asymp B(s)^{1/(n-1)}\). Then the necessary finite estimate is \(F_n(N)=O(B(N)^{1/n})\).
