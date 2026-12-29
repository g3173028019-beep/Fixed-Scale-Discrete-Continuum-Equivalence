# A one-coordinate lifting theorem and the exact subdivision threshold

The [subdivided expander obstruction PX](../dcet2/placement_examples.md) forces an extra dimension for every deficit \(b<n\) in \(O(R^n/\log^b R)\). Here the obstruction is sharp for entire families of subdivisions. Uniformly subdividing bounded-degree expanders cannot disprove \(n\)-dimensional placement at **any** \(b\ge n\). The positive construction also applies to graphs whose edges have different lengths, including arbitrarily many length scales.

## 1. Lifting a multiscale network

Let \(G\) be a finite or countable multigraph of maximum degree \(D\), counting a loop twice. Give edge \(e\) an integer length \(L_e\ge1\), and write \(S(G)\) for the graph obtained by replacing each edge by its own path of that length with distinct interior vertices. Distances on the original vertices are measured with those lengths. An integer placement of bounded occupancy and bounded jumps is equivalent to a separated placement with bounded jumps in the same dimension, by the residue argument of [P](../dcet2/placement.md).

**Theorem PRL.** Fix \(n\ge2\). Suppose the original vertices admit a map \(p:V(G)\to\mathbb Z^{n-1}\) with at most \(M\) vertices at one address and
\[
             \|p(v)-p(w)\|_\infty\le J L_e\qquad(e=vw).
\]
Then \(S(G)\) admits a bounded-occupancy Lipschitz map into \(\mathbb Z^n\) restricting on original vertices to \((p,0)\). All interior vertices have positive last coordinate. The constants depend only on \(D,M,J,n\), without a condition on the number or ratio of lengths. A vertex on a path of length \(L_e\) lies within \(C L_e\) of either endpoint image. The maximum last coordinate on that path is at most \(L_e\).

In particular, consider a connected graph laid out on its weighted original vertices and assume only
\[
 \sup_{v\in V(G)}\#\{w\in V(G):d_{S(G)}(v,w)\le R\}
                     =O(R^{n-1}/\log^b R),\qquad b>n .           \tag{PRL1}
\]
Then \(S(G)\) admits a separated placement in \(\mathbb R^n\). One may also take \(b=n\) with the corresponding iterated-logarithm gain of [PW](power.md) or [PWA](audit_power.md) in dimension \(n-1\). These are conditions only on the original vertices. No growth condition on the total number of interior path vertices in such a ball is required. In fact, the construction only uses a metric with uniformly bounded multiplicities of assigned original addresses.

**Why these growth tests apply.** In the proofs of P, RP, PW and PWA on finite subsets, all density bounds and all constructed Lipschitz estimates use only distances between the tested vertices and a minimum nonzero distance of one. None of the intermediate points of ambient shortest paths needs to be present. Take the weighted original vertex metric, obtain the bounded-occupancy map in \(n-1\) dimensions, and apply PRL. Alternatively, exhaust by finite sets containing a root and pass to a rooted diagonal subsequence of the integer maps with common pairwise Lipschitz constants. Disconnected components for which the conclusion requires a common original map are already covered by the stated hypothesis of PRL.

### Routing permutations

A permutation of the vertices of \(\{0,\ldots,h-1\}^k\), \(k=n-1\), can be performed in \(C_k h\) simultaneous steps with each token moving at most one coordinate unit and all token positions distinct at each integer time. For \(k=1\), alternate the adjacent comparisons \((0,1),(2,3),\dots\) and \((1,2),(3,4),\dots\) by destination order, making the swaps whenever inverted. Here is a bound of \(2h\) steps. Thresholding the keys at any cut commutes with comparison, so it suffices to sort zeros and ones. Number zeros from the left and ones from the right. An inverted pair consisting of zero \(i\) and one \(j\), with numbering starting at one, crosses by step \(2(i+j)\). Indeed all ones initially between this pair have smaller numbers than \(j\), and all intervening zeros have smaller numbers than \(i\). By induction on \(i+j\) these have crossed the appropriate member of the pair by time \(2(i+j-1)\). No new key can enter between them while inverted, since equal keys preserve order and crossings only resolve inversions. If the pair remains inverted it is adjacent and stays so until swapped within the next two steps.

For \(k>1\) partition into layers of fixed last coordinate. Make a bipartite multigraph from starting layers to destination layers, placing one edge per token. It is regular of degree \(h^{k-1}\), so it decomposes into perfect matchings by Hall's theorem and successive deletion. Color the matchings by the \(h^{k-1}\) available addresses in one layer. Inside every starting layer route tokens to their color addresses. On each last-coordinate line route by target layer. In every destination layer route tokens to their final addresses. This gives \(C_k=2C_{k-1}+2\). For a partial bijection of two subsets of one box, complete to a permutation and then discard unused tokens. One can compress any such routing to \(t\ge1\) steps by sampling a monotone subsequence of integer times (allowing repetitions). The jump bound becomes at most \(\lceil C_k h/t\rceil\) and distinctness per integer time persists.

### Proof of PRL

Color the edges in finitely many classes so that in one class the endpoint addresses of different edges are disjoint. Greedy coloring uses at most \(2DM+1\) classes by the bounded number of incidences at each address. Within a class orient the edges arbitrarily. Each edge of length \(L<8\) can use its starting address at all interior vertices with successive last coordinates \(1,\ldots,L-1\). All jumps are bounded by \(7(1+J)\), and the occupancy from these short edges is bounded.

For \(L\ge8\), put \(H=2^{\lfloor\log_2 L\rfloor}\). A path will ascend over its starting address to height \(H/4\), move by a compressed permutation routing as its height increases from \(H/4\) to \(H/2\), and descend over its final address to zero. We describe the uniformity of the horizontal steps. In each edge class at each \(H\), divide the starting addresses into aligned cubes of side \(H\). For one cube, all starting and ending addresses lie in the same enlarged cube of side at most \(C_J H\), using the length bound \(L<2H\). They give a partial bijection in that enlarged cube. Route it in \(H/4\) steps. Enlarged cubes have bounded overlap. In fact at a point of \(\mathbb Z^{n-1}\) only \(O_{J,n}(1)\) original cubes can have that point in their enlargement. Thus the routing occupation at a fixed height and fixed scale is bounded. At most two dyadic scales have any given height in their routing slab \([H/4,H/2]\). Vertical ascents and descents at a given address contribute only \(O(DM)\) over **all** scales since they stay over endpoints. This includes the case when a loop uses the same address twice.

The described path has exactly \(H\) steps. To use \(L\) steps duplicate \(L-H\) of its positive-height states, at most two extra copies per state since \(L-H\le H-1\). Every duplicate corresponds to a distinct vertex of the subdivided path. This affects occupancy by at most a fixed factor and adds only zero jumps. The residue argument separates all sites if desired, without changing the dimension. This proves PRL. \(\square\)


## 2. Exact threshold and cost for the expander obstruction

Fix \(n\ge2\) and a family of connected bounded-degree edge expanders on \(m\) vertices with expansion constant bounded below uniformly. In the following quantitative statement all edge lengths lie in \([L,CL]\) with fixed \(C\ge1\). The minimum possible jump-to-separation ratio for an \(n\)-dimensional placement of the subdivided block satisfies
\[
             J_{\min}\asymp \max\{1,(m/L^{n-1})^{1/n}\}.
                                                               \tag{PRL2}
\]
Both constants depend only on the dimension and the fixed degree, expansion and length-ratio bounds. In particular this is sharp for the exact subdivided expanders of PX at every real logarithmic deficit \(b\ge0\).

**Lower bound.** In each coordinate spread the original vertices about a median and integrate the edge expansion inequality as in PX. At least \(m/2\) original vertices lie in one ball of radius \(O(JL)\) when the spacing is one. Every incident path lies within the enlarged \(O(JL)\)-ball by the upper bound on lengths. Hence \(\gtrsim m L\) vertices must be separated in that ball. This gives (PRL2) from below by packing and the elementary bound \(J\ge1\).

**Upper bound.** If \(m\le L^{n-1}\), put original vertices at distinct addresses of the integer \((n-1)\)-box of side \(L\) and use PRL. For \(m>L^{n-1}\), use the same box with at most \(B=\lceil m/L^{n-1}\rceil\) vertices at each address. The proof of PRL gives occupancy \(O(B)\), since it uses only \(O(B)\) edge classes and every class has an absolute occupancy bound. Replace an integer address \(z\) of the resulting \(n\)-dimensional map by the box
\[
       a z+\{0,\ldots,a-1\}^n,\qquad
       a=\left\lceil(\text{maximum occupancy})^{1/n}\right\rceil .
\]
Assign occupants injectively to this box. This gives unit separation at jump \(O(B^{1/n})\), proving the bound.

This upper construction needs no expansion assumption. It applies to **every** graph with \(m\) vertices of degree at most \(D\) and arbitrary lengths at least \(L\), regardless of upper length ratios. When \(L\) is comparable to \(m^{1/(n-1)}\), every bounded-degree base graph has a subdivision admitting jumps bounded independently of \(m\). For \(n=2\) this needs length of order \(m\), for \(n=4\) order \(m^{1/3}\), and for \(n=14\) order \(m^{1/13}\).

### The assembled graph

Take the family used in PX, now allowing arbitrary \(b\ge0\). Thus \(m_j=2^{(n-1)j}\), the uniform subdivision length is
\[
       L_j=\left\lceil\big(m_j(\log m_j)^{b-n}\big)^{1/(n-1)}\right\rceil,
       \qquad D_j=L_j\log m_j ,
\]
and blocks attach to an integer ray at heights \(\lceil D_j\rceil\) by identifying one original vertex at each height. Finitely many initial blocks may be omitted. The resulting connected graph \(X_b\) has
\[
               V_{X_b}(R)\asymp R^n/\log^b R,\qquad
        e(X_b)=\begin{cases}n+1&b<n,\\ n&b\ge n.\end{cases}     \tag{PRL3}
\]
The constants in the volume comparison can depend on \(b\). The verification in PX holds for every fixed \(b\ge0\), restricting monotonicity of its comparison function to sufficiently large radii. Indeed \(D_{j+1}/D_j\to2\), and \(m_j L_j\asymp D_j^n/\log^b D_j\). Below \(L_j\) each ball meets \(O(R)\) points in its block. Between \(L_j\) and \(cD_j\) the bound \(O(L_j\sqrt{m_j})\) suffices for small fixed \(c\), since \(L_j^{n-1}/(\sqrt{m_j}\log^b L_j)\to\infty\). Above that radius use total block size and sum across the ray as in PX.

When \(b\ge n\) the placements above have uniform jumps. Translate each to send the attaching vertex to the ray address \(\lceil D_j\rceil e_1\). All its block images lie in a ball of radius \(O(L_j)\) there. Since consecutive attaching heights differ by \(\asymp D_j\), these balls are eventually pairwise disjoint. Keeping the ray straight adds at most one occupant per lattice address. A single residue coding now gives the required common injective map. The reverse exclusion below \(n\) follows by packing. The other regime follows from (PRL2) and P. This proves (PRL3).

## 3. Products and finite-width lifts

If \(Y\) has \(V_Y(R)=O(R^s)\), \(|B_Y(o,R)|\gtrsim R^s\) at some fixed origin, and a separated placement in dimension \(s\), then \(X_b\times Y\) with the Cartesian graph product has uniform volume \(\asymp R^{n+s}/\log^b R\) and placement minimum \(n+s\) for \(b\ge n\), \(n+s+1\) otherwise. For \(b\ge n\) take the product placement. For \(b<n\) apply the expander-median argument inside one \(Y\)-slice and enlarge by a ball of radius \(L_j\) in \(Y\). The lower packing obstruction at \(n+s\) follows as in PX §4. The upper bound in that case follows by P. These conclusions persist under a uniform bounded change of graph distances in both directions and a uniformly bounded nonzero number of sites per vertex, using residue splitting and the section that chooses one site per vertex. In particular the [PR tensor lift](../dcet2/placement_realizations.md) of a comparison with this growth and sharp placement has exactly the same dichotomy.

The threshold in (PRL3) is a theorem about the specific obstruction family. The argument does not imply that general graphs with the same volume profile fit at \(b=n\).


### Finite routing checks

The [diagnostic script](power_checks.py) checks every permutation of one-dimensional boxes through size seven and deterministic samples of permutations in dimensions two through four. For three target dimensions in the subdivision construction it also verifies the exact assigned lengths, jumps and integer-address occupancies on sample boxes. These checks concern finite instances. The arguments above give the uniform bounds.
