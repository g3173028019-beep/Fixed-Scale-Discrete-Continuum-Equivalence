# O3. Local equations for polynomially many seeds and commuting heats

Two integer coordinate blocks alternately record the current input and the raw index being selected. All the heats on the smooth-side Hilbert space commute. Their common powers are indexed by tuples with polynomial relative counts.

## 1. Data

Fix \(R\ge2\), and let \(H=\bigoplus_{k\ge1} H_k\) have orthonormal raw vectors \(e_i\) at levels \(k_i\). Suppose
\[
 \dim\bigoplus_{h\le k}H_h\le C(Rk)^C,\qquad
 T_a H_k\subset H_{k-1}\oplus H_k\oplus H_{k+1},\qquad
 \|T_a|_{\oplus_{h\ge k}H_h}\|\le e^{-cR k}.                 \tag{O3.1}
\]
Here \(H_0=0\) and there are finitely many commuting \(T_a\). Group positive levels into shells with successive lower endpoints \(1,2,4,16,256,\ldots\), squaring each endpoint after \(2\). Indices in any fixed number of neighboring shells bound one another by fixed powers with a constant.

A seed is a vector of norm at most one supported on one shell, supplied with a nonnegative integer address. Write \(k\) for the lower endpoint of this shell. Suppose at most \(C(RK)^C\) seeds have \(k\le K\). For a fixed \(0<\varepsilon<1/4\) the addresses have sup norm \(o(k^\varepsilon)\) as \(k\to\infty\), uniformly in \(R\), are uniformly bounded in \(R\) for each bounded range of \(k\), and have multiplicity at most \(CR^C\). All dimensions below are finite and independent of \(R\). Coordinates can be padded with zeros.

**Lemma O3.** There is a countable list of vectors \(v\) of norm at most one including the seeds at their addresses and a distinguished copy of each raw vector. Assign each vector a declared lower level \(l(v)\ge1\). Its support is at or above \(l(v)\), in a single shell enlarged by one shell on either side. The entries with \(l(v)\le K\) number at most \(C(RK)^C\). Address occupancy is at most \(CR^C\).

1. At a seed \(l(v)=k\), and at a distinguished raw vector \(l(v)=k_i\). Every address has sup norm \(\le C l(v)^\varepsilon\).
2. Each \(T_a v\) has an exact expression \(\sum_u c_u u\) with \(|c_u|\le C\exp(-c'R l(v))\). There are also relations \(v=\sum_u d_u u\), \(|d_u|\le1\), ending after a finite tree at the distinguished raw vectors. On each edge the address displacement is bounded independently of \(R\), and \(l(u)\ge l(v)-1\). A relation has at most \(CR^C\) terms.
3. In an identity decomposition starting at \(v\), the declared levels lie between \(c_1 l(v)\) and \(C(l(v)+1)^2\). The number of nodes is \(\le C(R l(v))^C\). The same estimates hold for a first heat relation followed by the identity trees.

## 2. Starting positions

Put \(L(k)=2^{\lfloor\varepsilon\log_2 k\rfloor}\). Give each raw label a nonnegative integer code \(z_i\) of norm \(O(k_i^{\varepsilon/4})\) with multiplicity at most \(CR^C\). For this, enumerate by increasing level and put \(\lceil C R^{C_0}\rceil\) items per point in order of increasing sup norm in a sufficiently high-dimensional orthant. A tag distinguishes coincident codes. For a whole shell starting at \(k\), all its raw codes are \(o(L(k))\).

Use two equal coordinate blocks, each with positions for a code and a heat exponent tuple in \(\mathbb N_0^r\), \(r\) the number of operators. Use one additional nonnegative integer coordinate. At a start one block is occupied and the other and the additional coordinate are zero. The occupied block is either the prescribed seed address, padded with zeros, or \((z_i,\alpha)\) for a raw start
\[
      v=\exp(c_2 R k_i |\alpha|)\, T^\alpha e_i,\qquad
                   |\alpha|\le 8L(k_i),                       \tag{O3.2}
\]
with \(0<c_2<c/10,\ T^\alpha=\prod_a T_a^{\alpha_a}\) and \(|\alpha|=\sum_a\alpha_a\). Include the raw starts actually needed and the distinguished raw vectors with \(\alpha=0\) in the first block. A raw start may have either orientation.

For a seed start put \(a=k\), its shell lower endpoint. For a raw start put \(k=k_i,\ a=k_i-|\alpha|\). Declare level \(a\). The construction of a block below applies only for sufficiently large starting \(k\). There \(a\ge k/2\), and (O3.2) has norm at most one since each heat acts on vectors supported at or above \(k_i-8L(k_i)\). Small starts are handled directly in §4.

## 3. The splitting and erasure steps

A block splits the starting vector \(v\) according to its raw components while advancing a multi-index of heats. Put \(L=L(k)\). Start with one piece containing the entire support. At each of \(L\) successive ticks refine the partition, possibly keeping it unchanged. At the end every piece is a singleton. The new codes travel from zero to the corresponding \(z_j\), with bounded movement and bounded occupancy per code apart from the tags.

For this schedule use the box \([0,L)^d\) of raw codes. During the first \(L/2\) ticks split into its dyadic children and move the lower corner toward each child lower corner at speed at most one per coordinate. Repeat within each child for \(L/4\) ticks, then \(L/8\), down to unit boxes. At travel distance \(u\) inside a parent of side \(2m\) the child addresses are its lower corner plus the vectors in \(\{0,u\}^d\), \(1\le u\le m\). They stay inside the parent. The last tick resolves any raw tags at a singleton point. Empty pieces may be omitted.

At splitting tick \(t\), a piece \(I\) of raw labels and exponent \(\beta\) with \(|\beta|\le t\) represent
\[
          v_{t,I,\beta}
           =\exp(c_2 R a|\beta|)\,T^\beta \Pi_I v .             \tag{O3.3}
\]
The old block remains fixed. The new block consists of the moving code and tuple \(\beta\). The extra coordinate is \(t\). The declared floor is \(a-|\beta|\). At \(t=0\) this is the starting vector. Equation (O3.1) bounds the norm by one since \(L=o(k)\). To apply \(T_b\), refine the piece and use the next tuple \(\beta+\mathbf e_b\) on the children, with common coefficient \(\exp(-c_2 R a)\), where \(\mathbf e_b\) is a tuple unit. To decompose the vector itself refine with \(\beta\) unchanged and coefficient one. These identities are exact by linearity and commutation. There is no division by the norm of a partially canceled sum.

At the singleton tick, with raw label \(j\), replace (O3.3) by the raw start formula (O3.2) at \((j,\beta)\) keeping the remaining coordinates for the moment. The transition to this vector acquires an additional scalar
\[
              \langle e_j,v\rangle
                   \exp(c_2 R (a-k_j)|\beta|).
\]
Its modulus is at most one since \(k_j\ge a\). Use floor \(k_j-|\beta|\).

During erasure the new raw code \(z_j\) stays fixed. At each tick decrease every old coordinate and the extra coordinate by \(100\) towards zero, stopping each at zero. Simultaneously advance the tuple on the new block by one unit for a heat, or leave it unchanged for the identity. The vectors are (O3.2) at \((j,\beta)\). The coefficients are \(\exp(-c_2 R k_j)\) or one, respectively. Retain only the current coordinates, orientation and raw tag, identifying coincident states. Once the old positions and extra coordinate are all zero, the next start is reached with the two roles interchanged.

Initially the old block has maximum coordinate at most \(8L\) and the extra coordinate is \(L\). Erasure takes at most \(\lceil8L/100\rceil\) ticks. The resulting \(|\beta|\le2L(k)\) is at most \(4L(k_j)\), since for seed starts \(k_j\ge k\), and for raw starts \(k_j\ge k-8L(k)\) so \(L(k_j)\ge L(k)/2\) when \(k\) is sufficiently large. Also \(k_j-|\beta|\ge k_j/2\). Thus the next raw start is legal. Erasing the old code while applying further heats avoids keeping the entire branching history.

## 4. Bounds and termination

During splitting the old block determines the start up to \(CR^C\) tags, the extra coordinate determines the tick, and the new block determines the piece and tuple up to \(CR^C\) tags. During erasure the new block specifies the raw index up to its tags and the actual tuple. No discarded history is part of the state. These occupancy bounds, the available number of shells, and the bounds on all codes imply the required count through each declared level. In particular during erasure the old coordinates are bounded by \(C L(k_j)\) even when the seed had much smaller lower endpoint. Every tick has bounded displacement. The declared floor decreases by at most one on any directed or identity edge, including the change from \(a\) to \(k_j\).

Following identity choices through a partial block and one complete block ends at a raw start with tuple zero, because the new exponent in a complete identity block is zero. If this start is in the second block, one additional identity block takes it to the distinguished first-block copy. A raw vector with exponent zero remains that vector during transport to the first block. For a partial block the pieces partition the initial support. Each subsequent identity block partitions supports of size polynomial in \(R,k\), and the last raw reorientation gives one branch. Hence the total number of nodes is polynomial, including tags at coincident codes. The level bound holds because a change from \(k\) to an index up to \(k^2\) can occur only at the original seed split. Subsequent raw starts use levels within \(O(L(k_j))\) of \(k_j\). There are only a bounded number of blocks in an identity decomposition, also after one initial heat choice. The shell-support bound follows since powers of length \(O(k^\varepsilon)\) extend a shell by at most that length on each side.

Choose a fixed threshold so all preceding estimates hold above it. For starts below it expand both the heat and identity directly in distinguished raw vectors. This involves only bounded levels independent of \(R\). A raw start of positive exponent below the threshold is included only if produced by a large start and then already satisfies the norm and floor estimates. The raw children have levels at least the declared floor minus one. Their coefficients satisfy the hypotheses by (O3.1) and the unit norm bound. Direct edges have bounded displacement since all relevant addresses are bounded independently of \(R\). The shell-support bounds here use either a prescribed single-shell seed or a raw start produced at the boundary of the large range. This proves O3. \(\square\)
