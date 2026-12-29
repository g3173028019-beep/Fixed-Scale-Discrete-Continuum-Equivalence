# Realizing every admissible support-growth bound on the minimal Euclidean lattice

27 December 2026. This note strengthens [Theorem E](duality_max_growth.md) by arranging the binary strings as integer heights in a different order in each spatial column. The order changes slowly enough for the support to have uniformly bounded Euclidean jumps. It can still put all the bit changes needed at a particular column within bounded height differences.

## 1. A joint criterion

**Theorem F.** Let a flat torus have a finite complete observed band of frequency rank \(r\ge1\), and let \(L:[1,\infty)\to[1,\infty)\) be nondecreasing. A countable reversible realization with the strictly positive-gap protocol of Theorem D exists on an \(a\)-separated subset of \(\mathbb R^n\), with a fixed finite Euclidean jump bound and with uniform transition-support graph ball bound \(C(1+R)^rL(1+R)\), **if and only if**
\[
                 n\ge r+1,\qquad
                 \sum_{k\ge0}\frac{1}{L(2^k)}<\infty .              \tag{1}
\]
For the upper construction at \(n=r+1\), the subset can be the entire lattice \(a\mathbb Z^{r+1}\). Embed this lattice in higher dimensions if needed. The same sufficient condition using label dimension \(r\) applies to all the smooth sources in Theorem D. All positive times, complete finite cutoffs, and compact intervals of positive times are allowed as there.

The radii in the growth requirement count support-graph steps. On the full lattice its Euclidean ball counts necessarily have dimension \(r+1\). The sparse support in this result need not contain the lattice nearest-neighbor edges. Theorem D separately gives all nearest-neighbor edges when order \(R^{r+1}\) support growth is allowed. In fact including all of them would contradict any strictly smaller uniform upper order on the entire lattice.

Necessity follows from Theorem D, Section 8, and Theorem E, Section 2. We prove simultaneous sufficiency below. A concrete consequence at \(r=4\) is a single law on \(a\mathbb Z^5\) with finite jumps and uniform two-sided support growth comparable to
\[
                   (1+R)^4(\log(2+R))^{1+\epsilon}
\]
for any fixed \(\epsilon>0\). The four-torus is exactly matched at every positive integer wait in its chosen band.

## 2. Leaving space between the bit changes

Put \(A=11,\ B=2^A=2048\). Define
\[
 a_0=0,\qquad a_{j+1}=\min\{a_j+1,\lfloor\log_2 L(B^{j+1})\rfloor\},
 \qquad b_k=a_{\lfloor k/A\rfloor}.
\]
Then \(a_{j+1}-a_j\in\{0,1\}\), \(2^{b_k}\le L(2^k)\) and \(\sum_j2^{-a_j}<\infty\) by the same geometric-series majorant as in (4) of Theorem E, now using the subseries at \(B^j\). Choose words \(d_j\) of length \(a_j\) with bounded prefix overlap by the prefix-tree argument of Theorem E. Set
\[
                              c_k=d_{\lfloor k/A\rfloor}.
\]
The \(c_k\) have length \(b_k\) and at most \(A\) times the former overlap. Using these \(b_k,c_k\) in Theorem E preserves all its arguments. In particular the location graph \(X=\mathbb Z^r\times\Omega\) has the same uniform order
\[
                       (1+R)^r2^{b_{\lfloor\log_2(1+R)\rfloor}}
                         \le (1+R)^r L(1+R).                       \tag{2}
\]
Both binary moves of Theorem E are trivial unless the 2-adic valuation of the first spatial coordinate \(x\ne0\) is a positive multiple \(Aj\) of \(A\). At such a column the allowed masks lie in the first \(a_j\) bits and are fixed by \(j\). In particular they are a list of at most two elements of that finite binary vector space. We may impose a stronger condition on the placement by keeping the same list short at every column with \(B\)-adic valuation \(j\), the largest \(j\) with \(B^j\mid x\). At \(j=0\) take the list empty. No condition is required at zero.

## 3. A permutation lemma

Identify finite-support bit strings with \(\mathbb N_0\) by their binary expansions, starting with the least significant bit. Write \(s_j=2^{a_j}\) and partition the integers into consecutive blocks
\[
                  [hs_j,(h+1)s_j)\cap\mathbb N_0,\quad h\ge0 .
\]
These are the classes of strings with a fixed tail beyond the first \(a_j\) bits.

**Lemma F1.** For a nondecreasing sequence \(a_0=0,\ a_{j+1}-a_j\le1\) and arbitrary lists \(S_j\) of at most two masks supported on the first \(a_j\) bits, there are permutations \(\pi_x:\mathbb N_0\to\mathbb N_0\) for \(x\in\mathbb Z\) such that
\[
 \begin{split}
  &\pi_0=\mathrm{id},\qquad
       \sup_h|\pi_{x+1}(h)-\pi_x(h)|\le5,\\
  &|\pi_x(h\oplus v)-\pi_x(h)|\le3
             \quad(x\ne0,\ j=\operatorname{ord}_B x,\ v\in S_j).
 \end{split}                                                        \tag{3}
\]
Here \(\oplus\) is addition of the binary vectors. We take \(S_0\) empty, or equivalently allow only its zero mask.

**Proof, local order.** Inside a block of level \(j\), take a basis of the mask span with distinct highest nonzero bit positions. Reduce it so that each of these pivot positions is zero in all the other basis vectors, using the coordinates in descending order. Complete the basis with the ordinary unit vectors at nonpivot positions in increasing order. Use the coefficients in this basis as new binary digits, with the coefficients of the at most two mask basis vectors first in the least significant bits. This defines a permutation \(R_j\) of the \(s_j\) positions. Adding one of the masks affects only the first two output bits, changing the integer by at most three.

For any \(i\le j\), strings agreeing beyond the first \(a_i\) input bits have differences with no pivot coefficient at positions above \(a_i\). The remaining pivot vectors have no support there either. All nonpivot coefficients that may differ therefore come from positions at most \(a_i\). The output differences affect at most the first \(a_i+2\) digits. Consequently any level-\(i\) subblock inside a level-\(j\) block has image diameter at most \(4s_i\) under this local order. Call a permutation **of level \(j\)** if it moves whole level-\(j\) blocks to arbitrary consecutive level-\(j\) blocks by a permutation of block indices, and uses \(R_j\) within each. Such a permutation satisfies both the stated mask bound at level \(j\) and the subblock diameter bound at every lower level.

**Rounding an endpoint.** Suppose \(\pi\) is of level at least \(i\). Reorder the level-\(i\) blocks by the minima of their images under \(\pi\), using consecutive destination blocks in this order and \(R_i\) inside them. This gives a level-\(i\) permutation \(\pi'\) at uniform distance at most \(5s_i\) from \(\pi\). To prove it, let the minimum of the image of the block at rank \(h\), starting at zero, be \(m\). Every integer before \(m\) belongs to the earlier block images, so \(m\le hs_i\). Those earlier images all fit strictly below \(m+4s_i\), by the diameter bound, so \(hs_i\le m+4s_i\). The old block image lies in \([m,m+4s_i]\), while the new one lies between \(hs_i\) and \(hs_i+s_i-1\). This proves the bound for each position.

**Routing an order of bounded displacement.** If a permutation of nonnegative block positions moves each by at most \(D=20\), then at most
\[
                2\binom{2D}{2}+\binom{D}{2}=1750                 \tag{4}
\]
layers of disjoint adjacent transpositions suffice. To see this, group the positions into chunks of \(D\) consecutive positions. Each object goes to the same chunk or a neighboring chunk. At each boundary the numbers crossing in opposite directions are equal because the initial segment to its left is finite and has the same number of final positions. Exchange exactly the objects crossing that boundary, first at all even-numbered boundaries and then at all odd-numbered boundaries. In each phase choose pairwise exchanges across a boundary, fixing the other objects at the end of that phase. An object never needs two exchanges, so the second phase remains possible. Each exchange phase has disjoint pairs of chunks. Any permutation on \(2D\) positions can be performed in at most \(\binom{2D}{2}\) adjacent transpositions by inversion sorting, and the separate pairs of chunks can be worked on simultaneously, padding by idle steps. The final permutation within each chunk needs at most \(\binom{D}{2}\) such layers. This proves (4) on the whole half-line.

**Filling an interval.** Consider a column interval of length \(B^{i+1}\) between consecutive multiples of that length. Suppose its endpoint permutations have levels at least \(i+1\) and are at uniform distance at most \(5s_{i+1}\). Round both to level \(i\) as above. The rounded orders are at distance at most
\[
                 10s_i+5s_{i+1}\le20s_i .
\]
Since each uses the identical within-block order \(R_i\), the permutation relating their block positions moves each by at most 20 blocks. Use (4) to pass between the two rounded orders through level-\(i\) permutations, each step displacing heights by at most \(s_i\). Include the initial and final rounding steps. The total number of steps is at most \(1752<B\). Pad by repeating a rounded order until there are \(B\) steps. Assign the \(B-1\) intermediate orders to the interior multiples of \(B^i\) in the interval. Every interior multiple has valuation \(i\), and all consecutive assigned orders now differ by at most \(5s_i\).

**Starting and terminating the construction.** It suffices to work on the nonnegative columns and reflect by \(\pi_{-x}=\pi_x\). Set \(\pi_0=\pi_1=\mathrm{id}\). At each column \(mB^j\) with \(1\le m<B\) take the canonical level-\(j\) order, which fixes the block indices and applies \(R_j\) inside each. These prescribed columns are unambiguous. Each interval
\[
                         [mB^j,(m+1)B^j],\quad 1\le m<B,
\]
has endpoints of level at least \(j\), at most \(3s_j\) apart in uniform distance, since the canonical orders at levels \(j,j+1\) each move every point by less than \(s_j,s_{j+1}\), respectively. These intervals cover \([1,\infty)\) with disjoint interiors. On an interval with \(j\ge1\), apply the preceding filling rule down to unit intervals, recursively. Each interior integer is assigned at its precise valuation. The endpoint distance hypothesis passes to every subinterval. On unit intervals the distance is consequently at most \(5s_0=5\). The level orders give the second bound in (3). Every finite column is determined after finitely many operations within its own interval. This proves Lemma F1. \(\square\)

## 4. Placement on the full lattice

Use Lemma F1 with the mask lists in Section 2. The map
\[
     \Phi((x_1,\ldots,x_r),\omega)
               =(x_1,\ldots,x_r,\pi_{x_1}(\omega))
\]
is a bijection from \(X\) to \(\mathbb Z^r\times\mathbb N_0\). The spatial edges of Theorem E change its last coordinate by at most five, and bit edges by at most three. Thus every edge has image of sup length at most five. This already supplies a separated subset of the required Euclidean dimension after scaling, once the finite multiplicity of sites per location has been handled.

To fill the whole lattice, take two copies of \(X\). Use \(\Phi\) on one and replace its final height \(z\) by \(-1-z\) on the other. Add just one edge between the copies, joining the two vertices with spatial coordinate zero and string zero. Its Euclidean length is one by \(\pi_0=\mathrm{id}\). The new connected bounded-degree graph \(X^\pm\) has ball sizes comparable to the same function (2). Each ball contains its original same-copy ball, and reaching the other copy adds at most a ball about the joining vertex there at the original radius. A route leaving and re-entering the same copy through that sole bridge cannot shorten a path.

Use the type cells of Theorem E separately in each copy. The conditional estimates, bounded multiplicities, distance inequalities and groups are unchanged. Apply Section 6 of Theorem E on \(X^\pm\), with the degree bound increased by one. The biasing measure is defined on the connected graph, so its motion has the required gap and includes the bridge. The resulting support connects every pair above adjacent locations and has uniform propagation at most \(12N\) in this graph, where \(N\) is the fixed parameter in the heat comparison. Thus its locations differ by at most \(60N\) in sup length under the placement.

Finally use Theorem D's atom duplication within each location to fill exactly \(m^{r+1}\) positive sites there, for one sufficiently large integer \(m\). Assign the atoms over a location of image \(y\in\mathbb Z^{r+1}\) to
\[
                     a\big(my+\{0,\ldots,m-1\}^{r+1}\big).
\]
This leaves every conditional requirement intact and fills \(a\mathbb Z^{r+1}\) bijectively. All jumps have Euclidean length at most \(a\sqrt{r+1}\,m(60N+1)\). By the ball comparisons in Theorem E, the uniform two-sided support order (2) is preserved. All other spectral and moment assertions follow there as well. This proves Theorem F. \(\square\)

For the specific logarithmic example in Section 1, take \(L(u)=(1+\log_B u)^{1+\epsilon}\) on \(u\ge1\). The target integer \(\lfloor(1+\epsilon)\log_2(1+j)\rfloor\) in the recurrence for \(a_j\) is eventually incremented by at most one and is sublinear. The recurrence therefore eventually agrees with it, proving the claimed two-sided order. The simple constants above also give two-sided pure powers \(R^{r+\epsilon}\) on the minimal lattice for \(0<\epsilon\le1/11\) by \(L(u)=u^\epsilon\). The next refinement reaches the entire interval of exponents.

## 5. Every intermediate power, with uniform two-sided growth

**Corollary F2.** For every real \(0<\epsilon\le1\), one can require the lattice in Theorem F at \(n=r+1\) to have transition-support ball cardinalities comparable to \((1+R)^{r+\epsilon}\) uniformly over centers and radii.

**Proof.** For \(\epsilon=1\) use Theorem D. Otherwise choose an integer \(A\ge6\) so large that \(\epsilon A\le A-5\). Now let
\[
  B=2^A,\quad u=A-5,\quad Q=2^u=B/32,\quad
  a_j=\lfloor\epsilon A j\rfloor,\quad b_k=a_{\lfloor k/A\rfloor}.
\]
The letter \(u\) here is a scalar bound on the number of bits introduced at a single scale. Consecutive \(a_j\) differ by at most \(u\), so \(s_{j+1}\le Qs_j\) for \(s_j=2^{a_j}\). The reciprocal series converges, and
\[
                    2^{b_{\lfloor\log_2(1+R)\rfloor}}
                                \asymp (1+R)^\epsilon .             \tag{5}
\]

**Changes to Theorem E.** Choose the same prefix list for the \(a_j\) and repeat words for \(A\) dyadic scales. At a bit change allow the earlier prefix mask and one separate single-bit edge for **each** of the at most \(u\) newly introduced bits. The degree of \(X\) is bounded by \(3^r+u\). In the upper bound in E1 there are now at most \(u+1\) high masks and all other masks are supported in the first \(b_{m+1}\le b_m+u\) bits. In the lower bound use all required single-bit flips during the same horizontal traversal, spending \(b_j\le uj\) flips, and \(b_m-b_{m-4}\le4u\). Thus (5) of E1 still holds with fixed new constants.

In E2 the horizontal traversal to set a prefix costs at most \(4q+uk\) for \(q=2^k\), and the same spatial move costs at most \(4q\). Hence the first distance bound holds with \(10\) replaced by \(8+u\). At a parent transition the spatial cost stays at most three, and the bit cost is at most \(u+1\), giving neighbor distance at most \(u+4\). There are at most \(Q\) bit choices for finer cells within a coarser one. The face diameters are bounded by \(2(u+4)+2\) after the split. These are the only changes needed in the mass and operator constructions. In particular the exponential flow bound still holds after replacing \(10\) by \(8+u\) and using the enlarged degree bound, so some positive \(\delta\) suffices.

**Faster routing in Lemma F1.** We record an elementary linear bound for adjacent-transposition layers. Every ordering on \(m\) positions can be sorted in at most \(2m\) layers by alternately comparing the disjoint neighboring pairs starting at odd, then even positions. A failure on distinct keys would survive thresholding between two inverted keys, since a compare-exchange commutes with thresholding. For binary keys, label the zeros from left to right starting at one. After \(2i\) layers the \(i\)-th zero is either at position \(i\) or moves left in every subsequent layer until it is there. Indeed the first zero starts within two layers if not already placed and then moves in consecutive layers. Inductively after \(2(i-1)\) layers the preceding zero is settled or moving at each layer. An unsettled \(i\)-th zero adjacent to it must have a moving predecessor, which vacates its position in the next layer. With a one on its left, the \(i\)-th zero starts within two layers by parity. Once it starts, the alternating comparisons move it at each layer until its target, since the preceding zero keeps moving or is already at \(i-1\). Thus \(2i+(m-i)\le2m\) layers suffice.

At a column of \(B\)-adic valuation \(j\), the mask list now has rank at most \(u+1\). The local order of Lemma F1 places these pivots first. It bounds all mask changes by \(2Q-1\) and the diameter of a lower-level block of length \(s_i\) by \(2Q s_i\). The rounding cost is at most \(M s_i\), where \(M=2Q+1\). Use endpoint distance bound \(M s_{i+1}\), preserved initially because \(s_{i+1}/s_i\le Q\). The rounded endpoints move each block by at most \(D=M(Q+2)\) block positions.

The three chunk phases in (4) now need at most \(4D+4D+2D=10D\) adjacent-transposition layers by the linear sorting estimate. Retain one intermediate order every \(M\) layers, padding with idle steps as necessary. Consecutive retained orders move each block by at most \(M\) places and hence displace heights by at most \(M s_i\). Including the endpoint roundings, the number of steps is at most
\[
                         10(Q+2)+2\le B
\]
because \(Q=B/32\) and \(B\ge64\). The filling argument therefore works unchanged with bound \(M\) on the final unit column displacement. This gives a finite Euclidean jump bound. Using the same two-copy placement and (5) completes the proof. \(\square\)

For the flat torus the allowed uniform two-sided power exponents on its minimal full lattice thus form precisely \((r,r+1]\). The lower endpoint is excluded by C6, and the upper endpoint follows from Euclidean packing. At the level of the logarithmic growth exponent \(\lim\log |B_R|/\log R\), the excluded endpoint \(r\) is attained by the logarithmically enlarged examples. These two meanings of growth dimension have different endpoint behavior.
