# Sharp Laplace growth at every scalar lattice dimension

## 1. The full lattice problem

Consider the full scalar operator duality of [LT](localdual_test.md) on a flat \(d\)-torus. Include all real and imaginary parts of its basis characters among the specified multipliers. Any additional finite list of trigonometric polynomials is allowed. The full lattice requirement here is that the sites be precisely \(a\mathbb Z^n\), with one state per site and the root at the origin. Write \(E(R)\) for the norm of the Laplacian compressed to the root ball of radius \(aR\), as in [LD](localdual.md).

**Theorem LA.** A full scalar lattice dual exists precisely for \(n\ge d\). At each such \(n\) the exact minimum growth of its Laplacian is
\[
                             E(R)\asymp R^{2n/d}.                   \tag{LA1}
\]
One may simultaneously arrange that each sufficiently distant diagonal entry at \(az\) is comparable to \(|z|^{2n/d}\), and that the joint support graph metric is bi-Lipschitz equivalent to the nearest-neighbor distance on the lattice, using the given site coordinates. In particular this support has intrinsic placement dimension \(n\). No assumption \(d\mid n\) is needed. For the four-dimensional square torus the sharp powers at \(n=4,5,6,7\) are \(2,5/2,3,7/2\).

The lower dimension bound is the word count of UD2. The full lattice contains order \(R^n\) orthogonal states in the root ball, so the Weyl lower bound for their maximal Rayleigh quotient gives (LA1) from below. The upper bound requires distributing the Fourier states with controlled inverse radial growth. A forward distance upper bound alone need not guarantee this property.

## 2. A lattice bijection with two radial bounds

**Lemma LA2.** If \(1\le d\le n\), there is a bijection \(f:\mathbb Z^d\to\mathbb Z^n\) with \(f(0)=0\), bounded jumps on all coordinate edges, and
\[
                    1+|f(v)|\asymp (1+|v|)^{d/n} .              \tag{LA2}
\]
All norms in this proof may be taken to be sup norms.

Our construction uses the cross and the linear coding in [Stong, Mapping \(\mathbb Z^r\) into \(\mathbb Z^s\) with maximal contraction, pp. 132–135](https://link.springer.com/content/pdf/10.1007/PL00009375.pdf#page=2). Stong proves a global upper Hölder bound. Here we use a different enumeration of the cross, needing only bounded edge jumps, and verify the reverse radial inequality directly.

It suffices to pass from \(r\) to \(r+1\) and compose. Put \(B=2^r\). Write base-\(B\) digits from low to high, using eventual digits \(B-1\) for a negative integer, so \(-u-1\) has the complementary digits of \(u\). Define
\[
       X=\{(m,n)\in\mathbb Z^2:\text{at each digit the two entries agree
                                     or sum to }B-1\}.
\]
The set is invariant under \(m\mapsto -m-1\) and \(n\mapsto -n-1\) separately. Use adjacency at sup distance one within \(X\).

### A path through concentric shells

Let \(S_h=X\cap[0,B^h)^2\) for \(h\ge0\). This is a singleton for \(h=0\). For \(h\ge1\) it is the union of \(2B\) translates of \(S_{h-1}\), with block positions on the two diagonals of the \(B\)-square. These diagonals are disjoint at integer positions, since \(B\) is even. The set contains all four corners and is connected by induction, using touching corners in adjacent diagonal blocks and the four central blocks. Hence \(|S_h|=(2B)^h\).

Set \(r_h=B^h/2\) for \(h\ge1\), and let \(C_h=X\cap[-r_h,r_h)^2\). Its nonnegative quadrant consists of \(B/2\) consecutive diagonal blocks of size \(S_{h-1}\), starting with the lower-left one. The other quadrants are reflections. Thus
\[
                    |C_h|=4(B/2)(2B)^{h-1}=(2B)^h .
\]
The upper half of \(C_{h+1}\setminus C_h\), meaning \(n\ge0\), is connected. To see this in the nonnegative quadrant first take the copy of \(S_h\) at zero. Removing its lower-left quarter leaves the other three diagonal arms joined near the center. Any further blocks on the positive diagonal of \(C_{h+1}\) attach at corners to this remainder. The reflected part at negative \(m\) joins along the edge from \((-1,B^h-1)\) to \((0,B^h-1)\). The assertion follows also for \(B=2\), where the first quadrant has just the block at zero.

Every finite connected graph has an ordering from any vertex \(u\) to any different vertex \(v\), using each vertex once, such that successive vertices are at distance at most three. Take a spanning tree and the unique path from \(u\) to \(v\). At each path vertex other than the last visit its attached subtrees by a depth-first tour, recording the local root first and descendants on first entry at even depth and last departure at odd depth. The last recorded vertex is within one step of the local root. Between consecutive recordings there are at most three traversals. Indeed a downward step skips only an odd-depth entry and an upward step skips only an even-depth exit. At a turn from upward to downward travel at most one of each can be skipped on successive steps. At the final path vertex reverse the ordering of its attached tree to end at the specified vertex. Moving between attached trees costs at most three. This proves the ordering claim, including trivial attached trees.

On each upper half-shell \(h\ge2\) use this ordering from \((r_h,r_h)\) to \((r_{h+1}-1,r_{h+1}-1)\). These are distinct vertices of that half-shell. Successive shells join at distance one. Enumerate the finite upper half of \(C_2\) first in any order, and use the reflected lower enumeration for the negative integers. The finite initial and joining jumps are harmless. This gives a bijection \(g:\mathbb Z\to X\) with bounded edge jumps such that
\[
                        1+|g(t)|\asymp(1+|t|)^{r/(r+1)}
\]
by the cardinalities and radii of \(C_h\).

### The radix carry and inverse control

Use the linear map on \(X^r\)
\[
       F((m_1,n_1),\ldots,(m_r,n_r))
                     =\bigg(\sum_{i=1}^r2^{i-1}m_i,n_1,\ldots,n_r\bigg).
\]
We prove both bijectivity and \(1+|F(w)|\asymp1+|w|\). Given output \((P,n_1,\ldots,n_r)\), suppose the lowest \(h\) base-\(B\) digits in every \(m_i\) have been chosen. Their least nonnegative residues are \(m_i^{<h}\). Put
\[
                      t_h=\frac{P-\sum_i2^{i-1}m_i^{<h}}{B^h}.
\]
Start with \(h=0\). Choose the next digits \(a_i\) of \(m_i\) to satisfy \(\sum_i2^{i-1}a_i\equiv t_h\pmod B\). Consider the \(i\)'s successively in order. After the preceding choices the next binary bit of this equation forces the parity of \(a_i\). The two choices, the digit of \(n_i\) and its complement, have opposite parity, so each is uniquely determined. The next carry \(t_{h+1}\) is integral.

Choose the smallest \(h\ge0\) with \(\max(|P|,|n_1|,\ldots,|n_r|)<B^h\). Then \(-B<t_h<1\) since the weights sum to \(B-1\) and the chosen residues lie in \([0,B^h)\). Hence \(t_h\in\{1-B,\ldots,0\}\). All further digits of \(n_i\) are constant zero or \(B-1\), so \(a_i\in\{0,B-1\}\). Their weighted sum is \((B-1)c\) with \(0\le c<B\). The congruence forces \(c=-t_h\), and the new carry is
\[
                t_{h+1}=\frac{t_h-(B-1)c}{B}=t_h.
\]
All subsequent digits are therefore the very same in each input. This gives genuine integers \(m_i\) of absolute value at most \(B^h\), satisfying the equation at every modulus and hence exactly. Uniqueness was already forced by the digit choices. The bound on the \(m_i\), with minimality of \(h\), proves the reverse radial comparison. The forward comparison follows from linearity. Now \(F\circ g^{\times r}\) has the required properties. Translating the output by a fixed vector ensures the root convention. Composition proves LA2. \(\square\)

## 3. Operator construction

Use the Fourier basis and put frequency \(v\) at \(a f(v)\). Coordinate multipliers shift by a fixed finite set, so have bounded jumps. The Laplacian is diagonal, with entry a positive definite quadratic form of \(v\). Equation (LA2) gives both upper and lower radial bounds for each entry far from zero.

For a joint graph comparable to the physical lattice, add the omitted nearest-neighbor edges by [the pair rotations in LS3](localdual_support.md). One uses a bounded number of layers of rotations between physical neighbors only, fixing the root. Every lattice edge then costs at most a fixed constant in the new graph, including the finite exceptions at the root. Conversely every new edge has bounded lattice length. Also every new basis vector belongs to the span of old ones in a fixed physical radius. The diagonal of the transformed Laplacian at a site is a convex combination of the former energies in that radius, giving the same two-sided power at large radius. The quadratic form on any entire root ball is bounded above by the former largest diagonal in a bounded enlargement. This proves the energy upper bound without using the signs of individual new entries. The self-adjoint domain is transported exactly and the finite-support core is preserved. The joint graph now has intrinsic dimension \(n\) by packing. \(\square\)

When \(n>d\), the higher energy exponent in LA comes from occupying the entire lattice and requiring every site to carry an independent state in the unitary dual. A sparse \(d\)-dimensional sublattice inside the same ambient space would not by itself have this growth cost.
