# The sharp Euclidean obstruction for Jacobi coordinates

For a product of \(s\) independent interval records of Jacobi type, the exact Euclidean threshold is \(n=s+1\). In particular the scalar threshold is **two**, whatever the endpoint codimensions of the interval. The proof below handles a nonzero diagonal in the three-term recurrence as well as two unequal off-diagonal entries in each row. Those entries are significant for singular scalar records with large minimum smooth dimension.

## Scope and statement

We use a real \(L^2\) space with orthonormal basis \(e_p\), \(p\in\mathbb N_0^s\), \(e_0=1\). Suppose all the distinguished coordinates \(X_j\) act by the separate real Jacobi matrices
\[
        J_j e_m=a_{j,m}e_{m+1}+d_{j,m}e_m+a_{j,m-1}e_{m-1}
\]
on their respective factors, omitting a negative index. The coefficients are bounded with \(a_{j,m}>0\) uniformly bounded below for each \(j\). The step on this space is the product \(K=\bigotimes_j K_j\), where
\[
 K_j e_m=b_{j,m}e_m,\qquad b_{j,m}=\exp[-Q_j(m)],\qquad
 Q_j(m)=\alpha_j m^2+\beta_j m,\qquad \alpha_j>0,\quad \alpha_j+\beta_j>0.
\]
The \(Q_j\) increase strictly on the nonnegative integers. One can equivalently take this representation as an invariant sector of a larger continuum. We compare all stationary words in \(1,X_1,\ldots,X_s\) with strictly positive integer waits, by a single unital band identification preserving the restricted step. Extra observations can only strengthen an obstruction.

**Theorem J (lower bound).** In any matching reversible chain on countably many positive atoms with bounded marked functions and undirected support balls \(B_R(x)\), a bound
\[
             \sup_x |B_R(x)|\le C R^s L(R)\quad (R\ge1)             \tag{1}
\]
with finite nondecreasing \(L\ge1\) requires
\[
                            \sum_{j\ge0}1/L(2^j)<\infty .           \tag{2}
\]
Consequently finite Euclidean jump range and a positive separation in \(\mathbb R^n\) imply \(n\ge s+1\). For products of the affine beta intervals of [the finite test](intrinsic_finite.md), (2) is also sufficient for the upper envelope (1), and the sharp integer threshold is attained on the entire lattice, as proved in [the construction](intrinsic_plane.md).

The observed coordinates have rank \(s\) throughout the regular product of intervals. The result concerns the differential rank in this class. It does not assert a rank characterization for arbitrary smooth probes.

## A one-coordinate propagation estimate with arbitrary vector coefficients

We first give an estimate for \(K_1,J_1\), omitting their coordinate subscript. Let \(\mathcal B\) be any real Hilbert space. For a vector \(h=(h_m)_{m\ge0}\) with \(h_m\in\mathcal B\) square summable, consider the span \(\mathcal V_k(h)\) of all words of length \(N=6k\) in \(K,JK\), applied to \(h\), using at most \(k\) occurrences of \(JK\). The operators act only in the displayed integer coordinate. For an ordered finite list of distinct output indices, call an index a pivot if a vector in the span has all previous listed components zero and its component at this index nonzero. This is a condition on the projection to the finite list, regardless of the unlisted components.

**Lemma J1.** For all sufficiently large integers \(k\) put \(J_0=\lfloor k^{1/3}\rfloor\).

1. Every nonzero \(h\) has a list with at least \(k\) pivots.
2. There is a finite \(T(k)\), depending on the fixed Jacobi and step coefficients but independent of \(\mathcal B,h\), such that every \(h\) supported at more than \(T(k)\) integer indices has a list with at least \(J_0 k\) pivots.

**Extreme coefficients.** A word chooses a subset \(A\subset\{1,\ldots,N\}\) at which \(JK\) occurs, numbered in order of application. Put \(n=|A|\), \(d_\ell=\#(A\cap\{1,\ldots,\ell\})\) for \(0\le\ell<N\), and
\[
            S=\sum_{\ell=0}^{N-1}d_\ell=\sum_{i\in A}(N-i),
                  \qquad V=\sum_{\ell=0}^{N-1}d_\ell^2 .
\]
The extreme path from \(p\) to \(p+\sigma n\), \(\sigma=\pm1\), is unique whenever it stays nonnegative. Its coefficient is
\[
       c_{\sigma,n}(p)\, b_p^N
             \exp[-\sigma(2\alpha p+\beta)S-\alpha V],             \tag{3}
\]
where \(c_{\sigma,n}(p)\) is the product of the \(n\) traversed positive edge coefficients, independent of the schedule. For \(n\) chosen times in a consecutive block of length \(l\), all \(n(l-n)+1\) consecutive possible sums \(S\) are attained. For example move the last chosen time to the last position one unit at a time, then the penultimate to the penultimate position, and so on from the earliest schedule to the latest.

We use two distinct consequences of (3).

**Consequence A, prescription of outer diagonals.** Restrict outputs to \(m\) distinct indices \(i\) with \(i\) sufficiently large compared to \(k\) and \(|\beta|/\alpha\). For any fixed \(1\le n\le k\) with \(n(N-n)+1\ge 2m\), linear combinations of words having exactly \(n\) occurrences can assign all the matrix entries from \(i-n\) and \(i+n\) into each listed \(i\) arbitrarily and independently. All larger displacements vanish. Indeed the \(2m\) numbers
\[
               \exp[-\sigma(2\alpha(i-\sigma n)+\beta)]
\]
are distinct positive numbers, with the two signs on opposite sides of one. Formula (3) at consecutive \(S\), after nonzero row and column scaling, is a Vandermonde matrix. In particular, by descending from \(n=k\) to \(n=J_0\), one can prescribe all entries with \(J_0\le |i-p|\le k\) on up to \(m=2J_0 k\) listed rows. Indeed \(n(N-n)+1\ge5J_0 k\) in this range. At every stage only smaller displacements remain uncontrolled.

**Consequence B, a rank estimate for sparse vector-valued rows.** We claim that enough nonzero input positions supply arbitrarily separated output indices for which the projection of \(\mathcal V_k(h)\) onto any \(m\le k^2+1\) of the selected indices has dimension at least \(m\). The required finite count and separation may depend on \(k\). This claim must allow wildly different amplitudes of the \(h_p\).

Give each input index the weight
\[
                             H_p=\|h_p\|\, b_p^{3k}.
\]
In a block of \(4k+1\) consecutive indices with nonzero weight somewhere, take a maximizing \(p\). At least \(2k\) consecutive indices on one side remain in the block. Call that direction \(\sigma=+1\) on the right, \(-1\) on the left. Thus \(H_{p+\sigma d}\le H_p\) for \(1\le d\le2k\). From twice the desired number of separated blocks we may retain the desired number with common direction. We use only large indices and arbitrarily large fixed distances between the blocks, to be specified below.

For direction \(+1\), use schedules with \(n=k\) occurrences in the **last** \(2k\) positions. At output \(i=p+k\), the leading term is (3) times \(h_p\). Any other contributing input is \(p+d\), \(1\le d\le2k\). For the first \(4k\) times it pays the relative factor \((b_{p+d}/b_p)^{4k}\). At each subsequent time its position before the next step is at least \(p+d_\ell\), because even moving up at every remaining occurrence must allow the final position. Thus the remaining heat factors are no larger than for the leading path. The norm of its input relative to \(\|h_p\|\) is at most \((b_p/b_{p+d})^{3k}\). Counting paths and comparing their bounded multiplication coefficients with the uniformly positive leading product, the total error relative to the norm of the leading term is at most
\[
                   C_k\max_{1\le d\le2k}(b_{p+d}/b_p)^k .
\]

For direction \(-1\), take the **first** \(2k\) positions instead. At output \(p-k\) all other contributing inputs are \(p-d\), \(1\le d\le2k\). Their positions during the first \(2k\) steps differ from the all-down path by a deficit between zero and \(d\). The deficit can only decrease, and is zero when the last marked occurrence has passed. By convexity and monotonicity of \(Q\) on integer indices, each relative heat factor is at most \(b_{p-d}/b_p\), and the last \(4k\) factors agree. The relative input norm is at most \((b_p/b_{p-d})^{3k}\). The total relative error is at most
\[
                     C_k\max_{1\le d\le2k}(b_p/b_{p-d})^k .
\]
Both bounds tend to zero as \(p\) increases with \(k\) fixed. No hypothesis on the original relative amplitudes has been used.

At each selected row \(i=p+\sigma k\), apply the scalar functional given by the unit vector \(h_p/\|h_p\|\). Choose \(m\) schedules with consecutive \(S\), possible up to \(k^2+1\) in the selected block of times. After scaling the rows and columns by (3), the resulting matrix is
\[
          \left(e^{-2\sigma\alpha p_l j}(1+\epsilon_{lj})\right)_{
                      1\le l\le m,\ 0\le j<m}.
\]
By taking all indices sufficiently large we have \(|\epsilon_{lj}|\le1/4\). If the \(p_l\) are separated by at least \(D_k\), the largest absolute unperturbed determinant monomial comes from one ordering of the columns. Every other monomial is smaller by a factor at least \(e^{2\alpha D_k}\), by exchanging an inversion in the ordering of the exponents. Take \(D_k\) so large that
\[
            (k^2+1)!\,(5/3)^{k^2+1}e^{-2\alpha D_k}<1 .
\]
The leading determinant term still strictly dominates after the relative perturbations. This proves the rank claim. In particular it holds simultaneously for any selected sublist, by using the required number of schedules for that sublist.

**Combining the two estimates.** For a listed output index \(i\), let
\[
                   D_i=\dim\operatorname{span}\{h_{i-k},\ldots,h_{i+k}\}.
\]
All components of \(\mathcal V_k(h)\) there belong to this space. Select by Consequence B a common-direction list of
\[
                         2J_0 k+4J_0^2 k
\]
indices, at most \(k^2+1\) for large \(k\). A sufficiently large finite \(T(k)\) guarantees enough separated blocks: discard the fixed initial segment, select nonzero centers greedily deleting a neighborhood of radius \(D_k+8k\) around each center, and take blocks of radius \(2k\). Each choice deletes at most \(2D_k+16k+1\) possible support indices. This also gives the required separation of the maximizing positions.

If at least \(m=2J_0k\) rows have \(D_i\ge4J_0\), keep \(m\) of those rows. Quotient the \(i\)-th output space by the span of its local inputs with \(|i-p|<J_0\), a space of dimension at most \(2J_0-1\). Consequence A gives the entire direct sum of the resulting quotient spaces. Hence the dimension of the projection of \(\mathcal V_k(h)\) to the full listed rows is at least
\[
                       \sum_i D_i-(2J_0-1)m .
\]
Order those rows in any way. At each row, the dimension of projection onto the growing list increases by at most \(D_i\), and increases strictly exactly at a pivot. Thus the sum of \(D_i\) over nonpivots is at most \((2J_0-1)m\). At least \(m/2=J_0 k\) rows are pivots.

Otherwise at least \(m'=4J_0^2 k\) selected rows have \(D_i<4J_0\). Keep that many. Consequence B gives projection dimension at least \(m'\). Since each pivot adds at most \(4J_0\), at least \(J_0 k\) pivots again result. This proves part 2. For part 1, infinite support is covered by part 2, and finite nonempty support has a largest index \(p\). The rows \(p+k,p+k-1,\ldots,p\) are pivots in that order by the extreme paths with \(k,k-1,\ldots,0\) occurrences. This finishes Lemma J1.

## The product estimate and the incidence obstruction

For a nonzero vector \(h\in\ell^2(\mathbb N_0^s)\), consider words in \(K,J_1K,\ldots,J_sK\) of total length \(6sk\). Their span on \(h\) has dimension at least \(k^s\). If the projection of the support of \(h\) to any one axis has more than \(T(k)\) indices, with the maximum threshold over the \(s\) coordinates, that dimension is at least \(J_0 k^s\).

Indeed, order the axes with the specified one first, and apply \(s\) consecutive blocks of length \(6k\), using just the marked letter for the corresponding axis and plain steps in each block. In the first block all transverse coordinates undergo the same \(K_\perp^{6k}\), which is injective, so the set of nonzero vector-valued input indices is unchanged. Apply Lemma J1. For each pivot choose a linear combination vanishing on all earlier pivot rows and nonzero on that row. The remaining blocks act on the first coordinate by diagonal nonzero factors and on that nonzero row by the remaining product system. By induction they generate at least \(k^{s-1}\) independent outputs there. The combined outputs for all pivots are independent by the triangular vanishing property. This proves the estimate, including the scalar case \(s=1\).

For a matching chain with transition \(P\) and marked functions \(g_j\), the usual half-word isometry \(U\) satisfies
\[
             U1=1,\qquad PU=UK,\qquad P M_{g_j}U=U K J_j.
\]
The whole product basis is reached, since the nonzero raising coefficient permits induction on degree and the heat factors never vanish. The representing vector \(h_x\) of evaluation \((Uf)(x)\) exists by positive mass at \(x\). Taking adjoints gives
\[
             K h_x=\sum_yP(x,y)h_y,\qquad
             J_j K h_x=\sum_yP(x,y)g_j(y)h_y .
\]
Consequently the span at length \(6sk\) on \(h_x\) has dimension at most \(|B_{6sk}(x)|\). The constant coefficient of every row is one.

Suppose (1) holds and (2) fails. There are arbitrarily large \(l\) with \(L(2^l)\le l^2\). Take \(k=\lfloor 2^l/(6s)\rfloor\). For sufficiently large such \(l\), \(J_0 k^s>C2^{sl}l^2\). Fix one. The product estimate forces every row to have at most \(T(k)\) indices in each coordinate projection. Thus the full support cardinality is at most the same finite constant \(T_*=T(k)^s\) at every atom.

For a multi-index \(p\), put \(I_p=\{x:(Ue_p)(x)\ne0\}\). For \(p_j>0\), the three vectors \(P^l M_{g_j}Ue_p\), \(l=1,2,3\), are linear combinations of \(Ue_{p-e_j},Ue_p,Ue_{p+e_j}\) with the corresponding heat multipliers raised to these powers. The multipliers are pairwise distinct and nonzero. Vandermonde inversion isolates the nonzero multiple of \(Ue_{p-e_j}\), even if the diagonal coefficient vanishes. Thus each site of \(I_{p-e_j}\) is at distance at most three from \(I_p\). Since \(I_0\) is the whole graph, \(I_p\) is \(3|p|_1\)-dense.

Balls of radius \(3|p|_1\) centered on \(I_p\cap B_{2R}(o)\) cover \(B_R(o)\) whenever \(1\le |p|_1\le R/3\). Counting incidences gives
\[
    T_* \frac{|B_{2R}(o)|}{|B_R(o)|}
       \ \ge\ \frac1{C3^s}\sum_{1\le j\le R/3}
                \frac{\binom{j+s-1}{s-1}}{j^s L(3j)} .          \tag{4}
\]
The right side diverges by dyadic grouping and monotonicity under failure of (2). The ball ratio eventually exceeds \(2^{s+1}\) at every dyadic radius. Iterating contradicts (1) on the infinite subsequence \(L(2^l)\le l^2\). This uses the incidence principle of [GE](growth_max_envelopes.md), with the row bound above replacing Fourier interpolation. Euclidean packing gives \(|B_R(x)|\le(1+2AR/a)^n\) for jump bound \(A\) and separation \(a\), proving the claimed Euclidean necessity.

## The coefficients for interval records

For the quadratic \(q(x)=\kappa(x-a)(b-x)\) of [Theorem F](intrinsic_finite.md), the normalized law in \(y=(x-a)/(b-a)\) has density proportional to \(y^{u-1}(1-y)^{v-1}\) with \(u=k_-/2,\ v=k_+/2>0\). The polynomial energies are \(m\lambda+\kappa m(m-1)\). The orthogonal multiplication recurrence has positive off-diagonals tending to \((b-a)/4>0\). For clarity, if \(w\) denotes the unnormalized beta density, the polynomial
\[
      w^{-1}\frac{d^m}{dy^m}\big[y^{m+u-1}(1-y)^{m+v-1}\big]
\]
has degree \(m\), leading coefficient \((-1)^m(m+u+v-1)_m\) in rising factorial notation, by Leibniz expansion and the binomial identity for falling factorials. Integration by parts \(m\) times gives orthogonality to lower degrees and monic squared norm
\[
          N_m=\frac{m!\,{\rm B}(m+u,m+v)}{(m+u+v-1)_m}.
\]
The endpoint terms vanish because \(u,v>0\). The off-diagonal for multiplication by \(x\) is \((b-a)\sqrt{N_{m+1}/N_m}\), whose limit follows by the beta recurrence. This verifies all assumptions of Theorem J for these intervals, including arbitrary positive nonintegral parameters. For multiple intervals the eigenbasis and energies are the ordinary tensor products and sums.
