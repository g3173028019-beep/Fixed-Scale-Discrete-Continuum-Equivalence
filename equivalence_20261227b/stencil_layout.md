# Routing the five-insertion construction in paired coordinate groups

**Theorem FLay.** For \(d\ge3\), the conclusions of [Theorem FE](five_max.md) hold already for
\[
                         n\ge 2\lceil d/2\rceil.
\]
In particular **four lattice dimensions suffice for every closed connected smooth four-manifold**, at each fixed positive heat step and each fixed elementary spacing. This is an upper bound. The protocol has at most five insertions, as in FE.

We replace FE §§5.2 and 6. All estimates below are uniform as the auxiliary \(R=2^J\) is enlarged after the other parameters are fixed. Use FE's notation, \(h=\lceil d/2\rceil\ge2\), \(E_j=2^j\), \(N_j=\dim H_j\le C E_j^{d/2}\), \(q=m|I|\), and the prescribed family \(\mathcal Z\) satisfying (FE8). The mean motion is constructed in the actual dimension \(n\) before choosing \(R\). Sections 1–4 first give the bound \(2h+1\) with one index \(k\) for the larger block number. Section 5 removes that extra coordinate by local orthogonal transformations on a tree. Simply giving each original pair the same index \(k\) would leave an unbounded number of full-width upper circuits sharing that location.

## 1. A single upper path for all lower blocks

Fix a probe \(p\) and an upper block \(k\). Include all nonzero interactions of FE §5.2 with \(J\le j<k\), including the adjacent one when present. Write
\[
  Z_j=E^p_{H_j,H_k},\qquad \omega_j=\|Z_j\|/\kappa,\qquad
  M_j=Z_j/(\kappa\omega_j),\qquad \Omega=\sum_j\omega_j.
\]
Skip the summand when \(\Omega=0\). Each \(M_j:H_k\to H_j\) is a contraction. Define
\[
       B_j=\sqrt{\omega_j/\Omega}\,M_j,\qquad
       B_*=\left(I-\sum_j B_j^{\mathsf T}B_j\right)^{1/2}.
\]
The square root exists since the sum is at most \(I\). Let \(L_j\) be orthogonal on \(H_j\) such that every \(L_j z|_{H_j}\) and \(L_j M_j z|_{H_k}\), \(z\in\mathcal Z\), is supported on the first \(2q\) positions. Choose \(L_*\) on \(H_k\) similarly for \(L_* B_* z|_{H_k}\) with \(q\) positions. These conditions require spans of dimensions at most \(2q\) and \(q\), respectively.

Run one lower path of width \(N_j\), scale \(E_j\), terminal map \(L_j\), for each included \(j\). Scale its inputs by \(\sqrt{\omega_j}/F_i\) with the path's own normalized terminal factors from FE §4. Run a **single** upper path at scale \(E_k\), with terminal isometry the stack of \(L_j B_j\) and \(L_* B_*\), allowing arbitrary zero padding between those blocks. Its width after padding will be \(O(E_k^{d/2})\). Scale its inputs by \(\sqrt{\Omega}/F_i\) using its own factors. All padded outputs are included when completing the isometry to an orthogonal matrix, as in FE.

Match each lower terminal to the corresponding row interval of the upper terminal. On each matched pair use the sum and difference rotation and the values \(+\kappa e_p,-\kappa e_p\) of FE §5.2, conjugating the path transitions by the same rotations. Use zero values elsewhere. The compression between \(H_j\) and \(H_k\) is
\[
        \kappa\sqrt{\omega_j\Omega}\, L_j^{\mathsf T}L_j B_j
                   =\kappa\omega_j M_j=Z_j .
\]
Distinct lower blocks do not interact. Their terminal pairs are disjoint and the multiplier is zero elsewhere. The squared Gram cost at a lower input is at most \(2\omega_j\), at an upper input at most \(2\Omega\). These are exactly the same **bounds** as before, even though the individual \(F_i\)'s have changed. Thus FE's adjacent and far sums still leave the prescribed Gram slack. Complete the diagonal deficit using FE §5.3 with its new values. The intertwining, norm and positivity statements in (FE10) survive by orthogonal conjugation. Only locality and the pointwise estimate remain.

## 2. A row order with repeated returns near zero

Use \(h\) coordinates for row placement, \(h\) for depth and one for the index \(k+1\). Fix a tile length \(L_R\) with
\[
        (s_0+4)q+R^{d/2}\le L_R\le C R^{d/2}
\]
where \(s_0\) is the FE alphabet size. This meets the prefix requirements even in odd dimensions. Write \(b=k-J\), \(i=j-J\), and use \(i=b\) for the upper remainder \(L_* B_*\). We construct an injective nearest-neighbor path in \(\mathbb Z^h\), split into consecutive segments \(\mathcal P_0,\ldots,\mathcal P_b\), with
\[
\begin{split}
    L_R|\mathcal P_i|&\ge N_{J+i},\qquad
    L_R\sum_{i=0}^b|\mathcal P_i|\le C E_k^{d/2},\\
    \|\mathcal P_i(0)\|_\infty&\le 2i,\qquad
    \max_{x\in\mathcal P_i}\|x\|_\infty\le C\,2^{id/(2h)}
                                               \le C E_{J+i}/R .
\end{split}
\tag{1}
\]
The segment size counts vertices. Missing interactions may keep their entire segment as padding.

Choose an even side \(a_i\ge2\) of order \(2^{id/(2h)}\) with a sufficiently large fixed coefficient to guarantee \(L_R a_i^h\ge N_{J+i}\). Put \(s_i=1+\sum_{\ell<i}a_\ell\). At first two coordinates \((0,-2i)\), remaining coordinates zero, take the horizontal path to \((s_i,-2i)\) and ascend to \((s_i,0)\). Now visit every point of
\[
           [s_i,s_i+a_i-1]_{\mathbb Z}\times
                        [0,a_i-1]_{\mathbb Z}^{h-1}
\]
exactly once, exiting at \((s_i+1,0)\) with the other coordinates zero. Descend to \((s_i+1,-2i-1)\) and move horizontally to \((0,-2i-1)\). Shared endpoints of consecutive portions within a segment are counted once. The next segment begins one step away.

For the cube traversal, order the last \(h-1\) coordinates along any serpentine nearest-neighbor path starting at zero. Treat that order as a single index \(y\) from \(0\) to \(a_i^{h-1}-1\). Traverse the first column in increasing \(y\), then snake along the remaining columns alternating downward and upward between \(y=1\) and the top. Since \(a_i\) is even, the last column ends at \(y=1\). Move to \(y=0\) and return on that row to column one, with columns numbered from zero.

The cubes are disjoint in the first coordinate. For \(i>0\) the horizontal approach and return are below the full routes of earlier segments. Their two connecting vertical portions lie strictly to the right of those earlier routes. The outward horizontal run stops before the descending column. This proves injectivity, including at \(i=0\) where the first ascent has length zero. The lengths are \(a_i^h+O(s_i+i+1)\) and the radius in each segment is \(O(s_i+a_i+i+1)\). The geometric sums and \(L_R=O(R^{d/2})\) give (1).

## 3. Placement and bounded multiplicity

The upper circuit has width \(L_R\sum_i |\mathcal P_i|\). Put each matrix of the stack at the **start** of its row interval of length \(L_R|\mathcal P_i|\), padding the rest by zeros. For an upper row of local index \(u\) within that interval, use \(\mathcal P_i(\lfloor u/L_R\rfloor)\) as its row coordinates. Use the same coordinates for a lower row of index \(u\) in the circuit of block \(J+i\). All indices start at zero. The lower rows occupy a prefix of their own interval. For every path, at reverse depth \(v\) from the terminal use \(\gamma(\lfloor v/L_R\rfloor)\) from FE §6 in the depth coordinates. In particular all matched terminal pairs are in the same cell.

With \(k+1\) in the remaining coordinate, each upper circuit has at most \(L_R^2\) slots per cell, and so do all its lower circuits **together**, since their row segments are disjoint. Upper adjacent rows remain neighbors across the joins of two intervals. The only inter-path couplings added by the terminal transformations are between a matched pair or to one of their original neighboring slots. Hence all transitions still lie at sup distance at most one. With at most \(m\) probes per index \(k\), the slot count per cell is \(O(L_R^2)\).

Keep FE's group and completion paths with the original \(\gamma\) on both row and depth, using this \(L_R\). Replace their two equal tag coordinates by the single common integer. They add at most two paths per cell. The radius estimate for a path of own scale \(E\) uses
\[
             1+(E^{d/2}/L_R)^{1/h}
                 \le C(1+(E/R)^{d/(2h)})\le C'(1+E/R).
\]
No secondary slot is at the root. As in FE, every cell can be padded to a polynomial number of slots and any extra ambient coordinates can be set to zero for these placements.

## 4. The pointwise bound

For the combined summand at upper block \(k\), the full radius of a lower circuit for block \(j\) is at most \(C(1+k+E_j/R)\) by (1) and the depth bound. The upper circuit's radius is at most \(C(1+k+E_k/R)\). On the family \(\mathcal Z\) the terminal values are supported in the first \(2q\) slots of each matched interval and the first \(q\) of the remainder. Their row positions are the **initial vertices** in (1). Thus the full radius on the used terminal slots is \(O(1+k)\) uniformly across all intervals.

Using (FE5), this costs at most \(C E_k^{C'}\) at the terminals and an additional \(\exp(C'' E_j/R)\) or \(\exp(C'' E_k/R)\) in the respective interiors. Choose \(R\) so \(C''/R<\tau/16\). The entire upper path on a prescribed \(z\) has norm at most \(\sqrt{2\Omega}\|z|_{H_k}\|\) before terminal mixing. On its interior this has the additional factor \(e^{-\tau E_k/8}\). Since \(\Omega\) is bounded and (FE8) applies at \(E_k\), the upper contribution satisfies (FE14). The argument does not require \(\Omega\) to be rapidly decreasing when the adjacent interaction is present.

The lower contribution is bounded by \(\sqrt{2\omega_j}\|z|_{H_j}\|\), with the additional interior factor \(e^{-\tau E_j/8}\). For \(j=k-1\), (FE8) suffices. For \(j<k-1\), \(\sqrt{\omega_j}\) itself is smaller than every inverse power of \(E_k\). Thus the lower contributions satisfy the same estimate. At each cell there is at most one lower circuit per combined summand and the terminal rotations preserve the local norm. This proves (FE14) without a multiplicity loss depending on \(k\). All bounds used by FE §§7–8 now hold in dimension \(2h+1\).

## 5. Removing the remaining index

Write the \(2h\) coordinates as a row location \(x\in\mathbb Z^h\) and a depth location \(y\in\mathbb Z^h\). The obstacle is the repeated use of a lower block \(j\) as \(k\) grows. The lower terminal orthogonal has only one prescribed task. It must concentrate two lists of at most \(q\) vectors. We implement this task in a number of layers controlled by the spatial diameter.

### Local orthogonal reduction

Take the entire segment \(\mathcal P_i\) in §2, \(i=j-J\), with \(L_R\) slots at **every** vertex. Regard its vertex set as a lattice graph with all nearest-neighbor edges, including those joining nonconsecutive vertices of the cube traversal. There is a rooted spanning tree at the initial vertex of depth at most
\[
            C_h(s_i+a_i+i+1)\le C'_h\, 2^{id/(2h)}.
 \tag{2}
\]
Indeed the approach reaches the cube in \(s_i+2i\) steps, the cube has graph diameter at most \(h(a_i-1)\), and the return path starts at a neighboring cube corner. Use a shortest-path tree. Degrees are at most \(2h\).

Pad \(H_j\) isometrically by coordinate inclusion into all \(L_R|\mathcal P_i|\) positions. For the two lists \(z|_{H_j}, M_j z|_{H_k}\), let \(A\) be the resulting span, of dimension at most \(2q\le L_R\). There is a product of at most \(2h\) times the depth in (2), plus one, orthogonal layers carrying \(A\) into the first \(2q\) slots at the root. Process successive depths from leaves to root. At a given depth merge one child per parent in parallel, with at most \(2h\) rounds. On the parent and child slots together the projection of the current image of \(A\) has dimension at most \(2q\). An orthogonal matrix on these two slot sets carries that projection into the parent slots alone. Distinct pairs in one round are disjoint. Processed descendants remain zero on the image of \(A\). Finish with an orthogonal transformation on the root. Every individual layer couples only identical or nearest-neighbor row locations.

Call the resulting orthogonal matrix restricted to the original inputs \(L_j\). Now \(L_j\) is rectangular and \(L_j^{\mathsf T}L_j=I\). The corresponding upper row interval is occupied by \(L_j B_j\) over its full length, and every lower terminal slot in that interval is matched, including the padded positions. The calculations in §1 use only \(L_j^{\mathsf T}L_j=I\), so all Gram and compression statements hold without change.

For the lower circuit take the path form of FE §4 with any integer length \(l\ge2\) accommodating these layers, for example the layer count plus two with identity padding. Thus
\[
              l=O(1+2^{id/(2h)})=O(1+E_j/R).
\]
FE's length \(2N+1\) was used to fit a general orthogonal factorization. Its scalar backward recurrence, the terminal factor (FE9), and the norm and positivity proof apply at any \(l\ge2\) satisfying \((D_{E_j}+1)l^2\vartheta\le1/4\), which holds uniformly here. Use zero-parameter paths for padded inputs. Conjugate the levels by the cumulative product of the local layers, keeping the initial level fixed. The off-level matrix is a scalar times a single local layer. All within-level matrices are diagonal before the final matched rotations. The correction \(1/F_i\) uses the terminal factor for the new length, so the input lists compressed by \(L_j\) are precisely the prescribed ones at the terminal. Denseness within two cell slot sets is permitted because the stochastic construction uses the operator norm bound on the extra channels.

### Placing the depth levels

For the upper, group and completion paths replace the integer tag by another copy of the traversal in §2, now in the depth coordinates. For the former tag \(k+1\), \(b=k-J\), use the entire segment \(\mathcal P'_b\) of this second traversal translated by \(-e_2\), with coordinate
\[
                 y=\mathcal P'_b(\lfloor v/L_R\rfloor)-e_2
\]
at reverse depth \(v\). Use one common infinite list of depth segments. Increase the fixed coefficient of their side lengths after the row segments are chosen. This allows every required depth because the upper widths are at most \(C E_k^{d/2}\) by (1), the group and completion widths obey the same bound up to constants depending on \(T\), and the usual lengths are at most twice these widths plus one. Thus \(|\mathcal P'_b|\ge(l+1)/L_R\) for all paths bearing that tag. The depth radius is \(O(E_k/R)\), and the terminal depth location is
\[
                   y_b=(0,-2b-1,0,\ldots,0).
\]
For a lower path \(j<k\) use instead the straight line
\[
                              y=y_b+v e_1 .
\]
Its radius is at most \(C(1+k+E_j/R)\) by the shorter length just proved. Its matched terminal again has the upper path's depth location. The upper and lower depth maps each move by at most one in sup norm per layer. Together with the locality in \(x\), this puts every interaction within one cell step, also after the matched rotations.

Different upper tags are disjoint in \(y\), as are different lower tags. An upper and a lower tag can meet. At any location there is at most one of each kind. For each lower tag and probe, only one lower circuit can meet the given row location because its row segments are disjoint. It occupies at most \(L_R\) slots there at any fixed \(y\). The former upper, group and completion bounds are \(O(L_R^2)\) per cell. This gives one uniform polynomial bound on the total slot count. No depth location is zero. For the upper paths, vertices with first coordinate zero in the unshifted traversal have second coordinate nonpositive, and for the lower paths the second coordinate is negative.

The terminal locations on the prescribed vectors have radius \(O(1+k)\). The upper and lower interior radii satisfy the bounds of §4 at their respective energy scales, and each cell still receives only boundedly many summands. Consequently the proof of (FE14) in §4 applies. Using the remaining conditional laws, matrix positivity and final full-lattice placement of FE §§7–8 proves FLay. \(\square\)

**Scope and checks.** The construction requires \(h\ge2\) for the two-coordinate traversal. It gives no improvement for \(d=1,2\). As a finite check of §2, the explicit traversal passed 108 tests for \(2\le h\le5\) and every three-segment choice of sides from \(2,4,6\), checking distinct vertices, nearest-neighbor steps, capacity and initial location. These tests are separate from the proof of the infinite construction.
