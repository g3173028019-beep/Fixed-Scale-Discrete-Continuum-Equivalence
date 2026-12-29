# Independent review of the paired-coordinate layout

**Finding.** I found no blocking defect in [FLay](stencil_layout.md). The proof replaces the pair summands and the spatial routing of [FE](five_max.md) and gives \(n\ge2\lceil d/2\rceil\) for \(d\ge3\), in particular \(n=4\) suffices for five insertions in dimension four. It is a sufficient placement, with no assertion of minimality. I checked the final removal of the tag as well as the intermediate layout that keeps it.

## 1. Combining all lower blocks

For a fixed probe and upper block the Gram of the stack is
\[
   \sum_j B_j^{\mathsf T}L_j^{\mathsf T}L_jB_j
               +B_*^{\mathsf T}L_*^{\mathsf T}L_*B_*
        =\sum_j B_j^{\mathsf T}B_j+I-\sum_j B_j^{\mathsf T}B_j=I .
\]
The square root exists because the scalar weights \(\omega_j/\Omega\) sum to 1 and the \(M_j\) are contractions. At the terminal, dividing each input by its own \(F_i\) cancels its terminal attenuation before the matrix is applied. Thus the paired off-diagonal compression is
\[
 \kappa\sqrt{\omega_j\Omega}\,L_j^{\mathsf T}L_jB_j
                  =\kappa\omega_j M_j=Z_j .
\]
Conjugating the two opposite diagonal values by the sum-difference matrix gives the off-diagonal coefficient \(\kappa\), without a factor two. Different lower intervals have disjoint terminal pairs. Orthogonal conjugation preserves the heat intertwining and the ordinary Gram. The upper cost \(2\Omega\) equals the sum of the previous upper cost bounds, and every lower cost is at most \(2\omega_j\). Each block may participate both as upper and as lower, exactly as in the adjacent and far sums of FE §5.2. The estimates also cover the rectangular lower maps used after padding in §5. The case \(\Omega=0\) is skipped.

## 2. The row itinerary

Write \(\nu=d/(2h)\), so \(0<\nu\le1\). The side lengths can be chosen even with \(a_i\asymp 2^{\nu i}\), uniformly for large \(R\), by the bound \(N_{J+i}\le C R^{d/2}2^{id/2}\) and \(L_R\ge R^{d/2}\). This implies both \(s_i=O(2^{\nu i})\) and \(i+1=O(2^{\nu i})\).

The cube traversal is a Hamiltonian path. The serpentine index in the last \(h-1\) coordinates joins consecutive indices by unit steps and begins at zero. Column zero visits all indices. Subsequent columns traverse indices one through the top, with the last column ending at index one since the number of columns is even. Returning through the unvisited bottom row ends at column one. This includes the \(2\times2\) base case. The approach at column \(s_i\) and the descent at \(s_i+1\) hit distinct cube corners. The descent crosses the height of the outgoing horizontal segment strictly beyond its endpoint. Earlier routes lie to the left of both connecting columns and above both new horizontal runs. These observations prove injectivity, including the first segment's zero-length ascent. Consecutive segments join by one step along the second coordinate.

The total size of segment \(i\) is \(a_i^h+O(s_i+i+1)\) and its maximum radius is \(O(2^{\nu i})\). Summing the sizes and multiplying by \(L_R=O(R^{d/2})\) gives \(O(E_k^{d/2})\) through \(i=k-J\). The first vertex \((0,-2i,0,\ldots)\) stays only distance \(2i\) from zero. The smaller choice \(L_R\asymp R^{d/2}\) also works in odd dimensions. The bound for the original FE folding becomes \(1+(E^{d/2}/L_R)^{1/h}\le C(1+E/R)\), which is all that is needed.

## 3. Placement with one tag

The upper row intervals tile the itinerary consecutively. The floor maps for row and depth preserve unit or zero displacement on every adjacent index pair, including a change of row interval. Each upper path contributes at most \(L_R^2\) slots in one cell. All lower paths for a given upper block and probe together satisfy the same bound since their row segments are disjoint. Group and completion tags have at most one of each kind at an index. The orthogonal transformations of matched terminals take place within the same cell, preserving cell locality even when the two path lengths or diagonal entries differ.

The two independent lists compressed in a lower interval have total dimension at most \(2q\). The used terminal positions therefore lie at their segment's initial vertex, since \(2q\le L_R\). The remainder uses at most \(q\) slots, also fitting in one tile. If an original interval has fewer than this many positions, its entire span already fits within the stated prefix. On the compressed family, the terminal radius is \(O(1+k)\). Elsewhere it is \(O(1+k+E_j/R)\) on the lower circuit and \(O(1+k+E_k/R)\) on the upper circuit. The bound for a group uses scales comparable by fixed factors depending only on its fixed width \(T\).

## 4. Removing the tag

The approach, cube and return route form a connected vertex set of intrinsic graph radius \(O(s_i+i+h a_i)\) when all lattice-neighbor edges on that set are allowed. In particular a return-route vertex is reached through the cube's exit corner without traversing the Hamiltonian path. A shortest-path tree from the initial vertex has this depth and degree at most \(2h\). For the image of the prescribed span under the transformations already performed, its projection onto any two slot sets has dimension at most \(2q\). Since a single vertex has \(L_R\ge2q\) slots, an orthogonal change on parent and child slots can place that projected span in the parent alone. Proceeding from deepest level upward, the disjoint sibling rounds require at most \(2h\) layers per level and never reactivate a processed descendant. A final root change puts the span into the first \(2q\) slots there.

The lower circuit can consequently have length \(O(1+2^{\nu i})\) independently of \(k\). The recurrence of FE §4 works at any integer length \(l\ge2\) when \((D_{E_j}+1)l^2\vartheta\le1/4\). Here \(l\) grows at most polynomially in \(E_j\), so the same uniform large-\(R\) choice is possible. The output is the restriction to the active columns of an orthogonal matrix on the padded slots. Zero-parameter extra paths introduce no input cost. Cumulative layer conjugation leaves all noninitial within-level matrices scalar and the initial diagonal unchanged. Between levels the resulting matrix is a scalar times a single local layer. Within-cell dense changes are allowed because the number of slots at a cell is bounded by a polynomial in \(R\).

The second itinerary in the depth coordinates has enough room. An upper, completion or group width at tag \(k+1\) is at most \(C E_k^{d/2}\), including the fixed group scale offsets. Thus its full depth including the two endpoints fits when the depth side coefficient is chosen sufficiently large after the row side coefficient. The translated itineraries are disjoint over upper tags. On the lower straight lines the second depth coordinate is \(-2b-1\), so distinct lower tags are disjoint as well. Upper and lower routes may coincide for many vertices, including along an entire horizontal run. Each depth location meets at most one upper tag and one lower tag. For a given lower tag and probe each row location lies in only one of its row intervals. The straight line has a single depth level at any given depth location. Thus the total number of slots per cell remains \(O(L_R^2)\) even at these coincidences. No depth location is zero, since unshifted upper vertices with first coordinate zero have nonpositive second coordinate, and every lower line has negative second coordinate. The root remains free of secondary coordinates.

The lower terminal lies at exactly the upper terminal depth \(y_b\), using the same row location for every matched slot, including padding. Each crossing from one depth to the next moves each set of coordinates by at most one in sup norm. This remains true for a local layer using a nearest-neighbor tree edge that is far apart in the original Hamiltonian order. The ambient cell motion uses sup-norm adjacency as required.

## 5. Tails and final use of FE

Since there are only boundedly many summands at a cell, it suffices to check each contributing norm after division by its stationary square root. Terminal costs are polynomial in \(E_k\). Interior costs add at most \(\exp(C E_j/R)\) or \(\exp(C E_k/R)\) on their own sides. For \(R\) sufficiently large these are absorbed by the corresponding factor in (FE9), leaving at least \(\exp(-\tau E_j/16)\) or \(\exp(-\tau E_k/16)\). The upper path uses the rapid bound (FE8) at \(k\) and only a bounded \(\Omega\). The lower path uses (FE8) at \(j\) on adjacent interactions, and the rapid decay of \(\sqrt{\omega_j}\) in \(E_k\) on far interactions. This remains uniform when \(j\) is fixed and \(k\) diverges. Terminal rotations preserve the cell norm. The argument therefore proves (FE14), with constants allowed to depend on the fixed ambient dimension, width and time.

The other input to the probability construction is (FE10), verified in Section 1 of this review. The new placement has polynomial slot count and does not change the rest of the conditional moment argument. Extra ambient coordinates may be zero for the secondary placement while the mean motion still occupies the full lattice. The review was analytic and uses the previously checked conditional-law and final cutoff arguments of [FE](review_five_max.md).
