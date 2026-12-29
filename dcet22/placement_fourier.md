# Sharp spatial depth of the Fourier circuit

## 1. A locality assertion on a balanced grid

Take integers \(k\ge1\), \(M=2^h\), and a rectangular grid of exactly \(M\) sites in \(\mathbb Z^k\) with side lengths powers of two differing by at most a factor two. Slots index these sites in an arbitrary order. Permitted operations at one step are arbitrary unitaries in disjoint nearest-neighbor pairs and arbitrary unit phases on singletons. Interpreting a real sine-cosine basis via complexification is optional.

**Theorem EFF.** The unitary discrete Fourier transform on a product of cyclic groups of orders powers of two, with product cardinality \(M\), is a product of at most \(C_k M^{1/k}\) such steps in the prescribed ordering, uniformly over all numbers of cyclic factors. The same holds after arbitrary input and output permutations, unit-modulus diagonal factors and a fixed number of disjoint-pair basis changes. Conversely, when all coefficients of the transform are nonzero, depth \(\gtrsim_k M^{1/k}\) is required as \(M\to\infty\).

In the slot architecture of [RM](route_mesh.md), at spacing \(D\) rather than one, the corresponding depth is \(O_k(D M^{1/k})\). Every slot returns to its prescribed translation. The number of overlapping slot neighborhoods of radius \(D/10\) is at most two at any physical depth. For a full Fourier transform with all entries nonzero this depth order is necessary if the initial and terminal positions are the prescribed slot grids and each nonzero matrix entry travels at most unit coordinate distance at each layer.

**Proof.** In a rectangular box of largest side \(l\) an arbitrary permutation routes in at most \(C_k l\) nearest-neighbor matchings by the Hall factorization in [PRL](../dcet21/power_routing.md). The same proof works for unequal side lengths by taking layers perpendicular to one axis and coloring by all slots in a layer. To apply an arbitrary disjoint-pair operation, route the pairs to a fixed perfect matching, operate, and undo the permutation, for cost \(O_k(l)\).

For \(M>1\) choose any cyclic factor of order \(2h'\). Separate its input into even and odd positions. The two halves each require the Fourier transform on the product with this factor replaced by one of order \(h'\), followed by diagonal twiddles and a disjoint-pair butterfly. Explicitly the coefficient for frequency \(j\), \(0\le j<h'\), is the even contribution plus \(e^{2\pi i j/(2h')}\) times the odd contribution, divided by \(\sqrt2\), and the one for \(j+h'\) uses the opposite sign. Reverse signs for the inverse convention. Other factors commute with this identity.

Split a longest grid side into halves. These two subboxes are again balanced. A permutation routes the two input classes into their respective subboxes, and we execute the smaller transforms in parallel, independently of their internal order. A global permutation, one arbitrary pair layer and a final permutation finish this recursion. Extra singletons can be diagonal factors. Thus
\[
        T_k(2^h)\le T_k(2^{h-1})+C_k\,2^{h/k},\qquad T_k(1)=O(1).
\]
The geometric series gives the asserted depth. At mesh \(D\) use the move, operate and return convention of RM, costing \(2D+1\) layers per matching. Axis-aligned unit grid edges with distinct endpoints in a matching are at sup distance at least one from one another and from all nonparticipating vertices. Hence their swept translations at mesh \(D\) keep the required overlap bound. Finally the support of a product of unit-jump matrices cannot join any pair of endpoints farther apart than the number of steps. Opposite corners in a full matrix have sup distance at least \(M^{1/k}-1\) in unit spacing, proving the lower bound there and after multiplication by \(D\). \(\square\)

## 2. Consequence for separated state sectors

The angular grid and velocity-resolved sector placement of [EF](placement_fibers.md) can therefore use
\[
                   D=O(L^{p/k}),\qquad
         T_{\rm actual}=O_k(L^{p/k} M^{1/k}).
\]
Different **scales** are placed in disjoint auxiliary boxes with margins by RM. Choose the state placement at the given scale once for all depths and reversed copies there. The proof needs no pairwise comparison of \(J\) on different scales. These observations also apply to the longer depths of [RL](route_long.md).

For a lower-radius window with \(M\le C_0 R^{bd}\) angular slots and \(L=\lceil C_1 R^t\rceil\), it now suffices that
\[
                          bd\le t(k-p).
\]
At equality \(C_1\) can be chosen sufficiently large because \(p/k<1\). The geometric errors and overlap constants in EF are independent of \(C_1\) when expressed using \(L\). If the scale contains \(O(R^{d(1-b)})\) such windows in the narrow case, all of them together use side \(O(L^{p/k}R^{d/k})\) in auxiliary coordinates, choosing the balanced rectangular packing from RM. The depth overhead is simultaneous within each separate window region.

This sharpens the circuit and spatial cost estimates only. In the original sufficient inequalities (RL1), the strict restriction \(tp+d<3k\) and the reservoir and weighted-tail hypotheses are separate. At their simultaneous boundary a new suppression argument is required even after removing the two routing losses.
