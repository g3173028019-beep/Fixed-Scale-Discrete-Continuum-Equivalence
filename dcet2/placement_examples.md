# Matched growth profiles with different placement dimensions

Use the uniform ball count \(V_X(r)=\sup_x|B_X(x,r)|\) and intrinsic placement dimension \(e(X)\) of [Theorem P](placement.md). The lower estimates for \(V_X\) concern the supremum and need not hold at every center.

**Theorem PX.** For each integer \(k\ge2\) and real \(0\le b<k\) there are connected bounded-degree graphs \(H_+,H_-\) satisfying
\[
   V_{H_+}(r)\asymp V_{H_-}(r)\asymp
       \frac{r^k}{(\log(2+r))^b},\qquad
   e(H_+)=k,\quad e(H_-)=k+1 .
   \tag{PX1}
\]
For \(k=1\) this holds with \(b=0\).

At \(k\ge2\), the obstruction for \(H_-\) survives taking a product with any graph of matching two-sided power growth and optimal placement in its growth dimension. In particular it survives a tensor construction comparing **all** positive-gap words on the first square four-torus band, as shown in Section 4.

## 1. The upper example

Use a ray whose vertices carry their integer heights. At heights
\[
                h_j=\sum_{i=1}^j\lceil(\log(i+2))^b\rceil
\]
attach a copy of \(\mathbb Z^{k-1}\) by identifying its origin with the ray vertex. This is a subgraph of the ordinary \(k\)-grid. Since the successive spacings do not decrease and \(h_j\asymp j(\log(j+2))^b\), an interval of length \(2r\) contains \(O(r/(\log(2+r))^b)\) attachment heights. A ball meets at most this many attached lattices, up to one further partial lattice. Each contributes \(O(r^{k-1})\). The origin sees at least \(c r/(\log(2+r))^b\) attachment heights within distance \(r/2\). This proves the claimed uniform profile. Packing excludes \(k-1\) coordinates.

## 2. A lower example using regular expanders

We vary the subdivision lengths of [Munaro's construction, Theorem 3.6](https://arxiv.org/pdf/2608.04659#page=9), which gives the case without a logarithmic gain for finite graphs. We will use the existence of cubic edge expanders at every sufficiently large even size, [Bollobás as stated in Lemma 1.2 there](https://arxiv.org/pdf/2608.04659#page=3). The placement obstruction below counts vertices near a typical image of the original expander. This also handles extra product factors.

For every sufficiently large integer \(j\), take a cubic graph on \(m=2^{(k-1)j}\) vertices with edge expansion at least a fixed \(h>0\). Replace each edge by its own path of length
\[
     L=\left\lceil(m(\log m)^{b-k})^{1/(k-1)}\right\rceil,
     \qquad D_j=L\log m .
\]
Call the resulting block \(E_j\). Its size is comparable to
\[
          mL\asymp D_j^k/(\log D_j)^b,
          \qquad m/L^{k-1}\asymp(\log m)^{k-b}\longrightarrow\infty .
          \tag{PX2}
\]
Its diameter is \(O(D_j)\). In fact balls in the original cubic graph increase by a factor at least \(1+h/3\) until they exceed half the vertices, and two larger balls intersect. Also \(D_{j+1}/D_j\to2\).

The bound \(V_{E_j}(r)\le C r^k/(\log(2+r))^b\) holds uniformly. For \(r\le L\) each ball has size \(O(r)\) by the subdivision lengths. For \(L\le r\le c_0 D_j\), count paths by their original cubic graph edges to bound the ball by \(C L\,2^{r/L}\). Choose \(c_0\) so small that this is \(O(L\sqrt m)\). The latter is \(O(L^k/(\log L)^b)\) by the definition of \(L\). For \(r\ge c_0 D_j\) use the total size in (PX2). The comparison function \(r^k/(\log(2+r))^b\) is increasing for \(r\ge1\).

Place one block \(E_j\) at each ray vertex of height \(\lceil D_j\rceil\), identifying an original vertex there. These blocks and the ray form \(H_-\). The total size of blocks with \(D_j\le r\) is \(O(r^k/(\log(2+r))^b)\) by geometric increase. An interval of length \(2r\) on the ray meets only a bounded number of larger blocks, each with the same upper bound for its portion in a ball. A ball starting in a block can always be bounded by that block's estimate plus the estimate from its attachment point. The matching lower bound follows by selecting a whole block with diameter at most \(r\) and \(D_j\asymp r\).

Now consider a map from \(E_j\) to \(\mathbb R^u\) with edge jumps at most \(J\) in maximum norm. In each coordinate \(f\), adjacent original vertices differ by at most \(JL\). Integrating the edge expansion inequality for the superlevel sets above a median \(M_f\), and for the sublevel sets below it, gives
\[
    h\sum_{\text{original }x}|f(x)-M_f|
      \le\sum_{\text{original }xy}|f(x)-f(y)|
      \le \tfrac32 m JL.
\]
Summing in the coordinates yields at least \(m/2\) original vertices within a target ball of radius \(C_u JL\) centered on the vector of medians. All vertices on their incident subdivided edges lie in the ball enlarged by \(JL\). There are at least \(c mL\) such vertices.

Consequently a uniformly separated placement in dimension \(u=k\) with fixed \(J\) would require \(mL\le C' L^k\), contradicting (PX2). Theorem P supplies the matching upper bound \(k+1\). The same proof gives a jump-to-spacing ratio at least \(c(\log m)^{1-b/k}\) for each individual block in dimension \(k\), for all large \(m\).

## 3. Linear growth

The ray supplies \(H_+\). For \(H_-\), attach complete binary trees of all heights \(j\ge1\) at their roots to ray vertices \(4^j\). In a height-\(j\) tree the top two edges have length \(4^{j-1}\), and recursively the next pair at each child has one quarter the length, down to unit edges. Each length denotes a subdivision into unit edges. The tree has \(O(4^j)\) vertices by geometric summation.

Every radius-\(r\) ball within one tree has size \(O(r)\), uniformly in the tree. To see this truncate the tree at the first level where the next edge length is at most \(r\). The remaining skeleton has edge lengths greater than \(r\). A ball contains at most two skeleton vertices before subdivision, since three would include two at distance greater than \(2r\). It therefore meets only a bounded number of skeleton edge segments, each of length at most \(2r\), and at most a bounded number of hanging trees of size \(O(r)\). A ball lying entirely inside one hanging tree already satisfies that estimate. The argument for assembling blocks in Section 2 now gives \(V_{H_-}(r)\asymp r\). In fact the lower bound holds at every center.

Suppose there were a bounded-jump injection into \(\mathbb Z\). Give each vertex at coordinate \(i\) the interval \([i,i+J]\), where \(J\) is an integer jump bound. Adjacent vertices have intersecting intervals, and no point belongs to more than \(J+1\) intervals. Yet a subdivided complete binary tree of height \(j\) with intersecting intervals on edges forces an overlap of at least \(1+\lfloor j/2\rfloor\). For the induction take three of the four disjoint grandchild subtrees. In each select a point of overlap at least \(1+\lfloor(j-2)/2\rfloor\). Order the three points on the line. Join vertices covering the two extreme points by the tree path outside the middle subtree. The path's intervals have connected union, adding at least one interval at the middle point. The induction starts at heights zero and one. This proves the obstruction, and Theorem P gives \(e(H_-)=2\).

## 4. The same complete four-dimensional record

**Corollary PX4.** For every integer \(N\ge7\) and \(0\le b<N-5\), the same first-band square four-torus record, with one fixed positive heat step and every positive-gap order, admits two comparisons with
\[
       V(r)\asymp r^N/(\log(2+r))^b
\]
and intrinsic placement dimensions \(N\) and \(N+1\), respectively. Both use reversible positive semidefinite steps with positive probability floors on their supports. The unrestricted minimum for this record is five by [the visible-rank theorem](../dimensions_20261227/duality_max_quotients.md). No compact-error hypothesis is used here.

**Proof.** More generally, take a comparison with support \(G\) of placement dimension \(s\) and \(|B_G(x,r)|\asymp r^s\) uniformly over its centers. For the stated torus use \(s=5\) and [the finite-label Cayley construction](../dimensions_20261227/growth_max_stencil_cayley.md), whose cells form a full box stencil on \(\mathbb Z^5\) with fixed finite multiplicity. Take \(k=N-s\ge2\) and use [the tensor construction](placement_realizations.md) with either of the graphs in (PX1). Its formula (PR3) proves the growth estimate. For \(H_+\) the separate placements use \(s+k=N\) coordinates in total, and for \(H_-\) they use \(N+1\).

To exclude \(N\) coordinates in the second case, restrict a putative placement to \(\{x_0\}\times E_j\). By (PR3) its jumps along subdivided edges are at most twice the original cap. Section 2 gives \(c mL\) points in a common target ball of radius \(O(L)\). Taking all products of their second coordinates with \(B_G(x_0,L)\) enlarges that radius by \(O(L)\) and gives at least \(c' mL^{s+1}\) distinct points. Packing in \(N\) dimensions contradicts \(m/L^{k-1}\to\infty\). The lower bound for the first comparison follows from the uniform exponent. \(\square\)
