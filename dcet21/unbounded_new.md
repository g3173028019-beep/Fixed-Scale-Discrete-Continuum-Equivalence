# UX. A sharp counterexample to bounded-valence necessity in packet geometry

## 1. What fails and what survives

There is a single infinite real Hilbert-space record with a compact heat, a cyclic observed multiplication, one centered observed eigenletter, and the following properties.

1. The projected vector test [UJ7](unbounded_channel.md) holds with exponent two, and its optimal exponent is exactly two. Even the spaces of vectors with any given small set of output energies have uniformly bounded dimension, linearly in the size of that set.
2. Every orthogonal splitting into subspaces of energies has unbounded valence for multiplication. This excludes the hypotheses of [HB](hom_blocks.md) and includes splittings with unbounded summand dimensions. Even an arbitrary signed or positive same-energy resolution with identity edges has unbounded valence by Section 8. A bounded-length resolution with uniformly bounded ranks in [UB](unbounded.md) or [UT](unbounded_dual.md) is impossible, regardless of valence.
3. There is a Parseval dilation with one energy per row and bounded symmetric multiplier lift of uniform polynomial growth two. It has just one excess coordinate per large repeated-energy packet. Some infinite compact positive time set has one common exact reversible positive-mass realization at fixed spacing, and the least dimension in this freely timed high-rank problem is **three**.
4. In the finite packets, for an \(L\times L\) two-dimensional square torus grid, the least possible maximal degree of an orthogonal splitting is between \(c\sqrt L\) and \(C L^{2/3}\). For a cycle of length proportional to \(L\) in place of a grid the argument would fail at the isoperimetric step. The obstruction uses the geometry of the packet, not merely its vector-space dimension.

The spectral representation of this example is a compactly supported probability measure and multiplication by its scalar variable. The generator is a diagonal positive self-adjoint operator in the chosen Hilbert-space basis. It is **not asserted** to be the Laplace–Beltrami operator of a manifold. Section 9 shows that the reference heat can itself be required to be stochastic at all the actual observation times. The exact reversible realization in part 3 concerns the recorded band and all its positive-gap scalar words. In particular this example does not refute sufficiency of UJ7, and leaves open potential stronger necessities specific to smooth geometry. It does disprove any deduction of the bounded-valence orthogonal or bounded-rank short-loop hypotheses from UJ7 plus the elementary dimension bound on small-support spaces, even if one also assumes existence of the discrete comparison. All the graph and algebra obstructions already hold in finite dimensions.

## 2. A single packet

Take \(L\ge5\) and \(Y=(\mathbb Z/L)^2\), with the ordinary nearest-neighbor edges, one orientation per edge. Let \(N=L^2\), \(D\) its set of oriented edges, and \(d:\mathbb R^Y\to\mathbb R^D\) the forward difference on each oriented edge. Write
\[
              P=I-\mathbf1\mathbf1^\top/N,\qquad
        E=P\mathbb R^Y,\qquad \mathcal P=E\oplus\mathbb R^D .
\]
Give \(E\) a single energy and every edge coordinate its own separate energy. Use the symmetric matrix
\[
             A=\begin{pmatrix}0&d^*\\ d&B\end{pmatrix},\qquad
                 B=\operatorname{diag}(b_e),\quad1<b_e<2.
                                                               \tag{UX1}
\]
Its norm is bounded by \(\sqrt8+2\). A positive scalar multiple of \(A\) will have the same graph and rank properties.

The inclusion into \(\mathbb R^Y\oplus\mathbb R^D\) is an isometry with rows \(P e_y\) and \(e_j\) in the respective summands. These are Parseval. Formula (UX1) on the larger space extends it with the extra constant vector in the kernel. Each row meets boundedly many neighbors there. The graph is the edge subdivision of the square torus grid, with loops on edge sites. Scalar energy projections act diagonally, selecting all vertex coordinates for the central energy. Thus from each frame vector the span of projected products of length through \(k\) has dimension at most \(C(1+k)^2\), uniformly in \(L\). Starting at an edge it has dimension at least \(c k^2\) for \(1\le k\le L\). Indeed any two consecutive incident edges connect by a nonzero two-step product through \(E\), since their edge differences have nonzero inner product. Different final edges occupy orthogonal lines.

For a set \(S\) of proposed output energies and any initial energy \(\lambda\), put
\[
          W_{\lambda,S}=\{v\in H_\lambda:A v\in
                                         \bigoplus_{\mu\in S}H_\mu\}.
\]
At the central energy the dimension is at most \(|S|\), since \(d\) is injective on \(E\) and the output has at most \(|S|\) edge coordinates. A leaf has dimension one and its image is nonzero. So the same bound holds there. This is a strong linear version of the small-window rank test suggested by the null-direction argument.

## 3. No sparse orthogonal splitting

Let \(\Delta\ge1\) bound the number of neighboring summands at any one summand of an orthogonal splitting respecting all energies. The leaves are necessarily singletons. Thus, for each central summand \(E_\alpha\), all its differences are supported on a fixed set of at most \(\Delta\) edges, and \(\dim E_\alpha\le\Delta\) by injectivity. The dimension estimate can be ignored for the next observation.

Assume \(\Delta<L/2\), since otherwise a linear lower bound already holds. Any \(v\in E_\alpha\) is constant on each row and column free of the exceptional edges in its own direction. There are at most \(\Delta\) exceptional rows and at most \(\Delta\) exceptional columns, shared by the whole summand. Every nonexceptional row meets every nonexceptional column, so all those lines have the same value \(c_v\). It follows that
\[
                    v=P w,\qquad
          w=v-c_v\mathbf1,\qquad \#\operatorname{supp}w\le\Delta^2 .
\]
The map \(v\mapsto w\) is linear on this summand. Let \(A_\alpha\subset Y\) be the set of points where some such \(w\) is nonzero. It has size at most \(\Delta^2\). Each point belongs to at most \(C\Delta^3\) sets \(A_\alpha\). Indeed from any such point one can move along its row to a nonexceptional column within \(\Delta+1\) steps. Some edge of that path must carry a nonzero difference of the corresponding \(w\). Each edge belongs to at most \(\Delta\) active summands by the degree bound at its leaf. In fact the count is at most \(\Delta(\Delta+1)\), by always moving in the same positive coordinate direction. We use this sharper count.

Choose orthonormal bases in the summands, form the \(N\)-by-\((N-1)\) matrix \(W\) of the corresponding \(w\)'s, and put \(H=WW^\top-I\). Then \(P H P=0\), since the \(P w\)'s form an orthonormal basis of \(E\). Hence \(H=\mathbf1 a^\top+a\mathbf1^\top\) for some real vector \(a\), by expanding with the complementary constant projection. But each row of \(WW^\top\) is supported on the union of those \(A_\alpha\)'s containing its index, of cardinality at most \(\Delta^3(\Delta+1)\). If \(N>2(\Delta^3(\Delta+1)+1)\), every pair \(i,j\) has a common column \(h\) at which both rows of \(H\) are zero. Thus \(a_i=-a_h=a_j\) for every pair, and the existence of a zero then implies \(a=0\). This gives \(WW^\top=I\), impossible by its number of columns. Consequently
\[
                        \Delta\ge c\sqrt L .                     \tag{UX2}
\]


For the upper bound partition each coordinate cycle into \(\lfloor L^{1/3}\rfloor\) consecutive intervals of lengths differing by at most one. The resulting rectangular tiles number \(T=O(L^{2/3})\) and have side \(O(L^{2/3})\). Inside each tile take an orthonormal basis of contrasts, recursively bisecting the longer side of each current subrectangle until singletons remain. At a division use one normalized function constant on each child and of zero integral on the parent. These functions are orthogonal by nesting and have the correct count. Each touches \(O(L^{2/3})\) edges, since a difference is confined to the boundary and one cutting line. Each edge meets only \(O(\log(2+L))\) such contrasts since each endpoint has that many ancestors.

The remaining central space consists of tile-constant functions with total sum zero. Write \(e_j\) for normalized tile indicators, \(a_j=\langle e_j,\mathbf1/\sqrt N\rangle\), and designate one tile as tile \(T\). For \(1\le j<T\) use the vectors
\[
                P w_j,\qquad w_j=e_j+
                         \frac{a_j}{1-a_T}e_T .
\]
Indeed \(\langle w_j,\mathbf1/\sqrt N\rangle=a_j/(1-a_T)\), so \(\langle P w_i,P w_j\rangle=\delta_{ij}\). Each vector touches only the two tile boundaries, and each edge sees at most \(T-1\) such vectors. This gives the stated upper bound. There is nothing to add if \(T=1\).

There is a stronger exact statement about the **least excess dimension** of same-energy Parseval dilations with a local symmetric multiplier. For every degree cap at least four and all sufficiently large \(L\), it is precisely one. The old edge coordinates each have their own distinct energies and the central coordinates one energy. The explicit dilation of Section 2 has degree at most four and one extra central slot. A zero-excess Parseval dilation is an orthogonal identification of the whole packet, inducing an orthogonal splitting of the original energies. Equation (UX2) rules it out even with arbitrary orthogonal blocks as its vertices. Here degrees count nonloop edges, and the cap is fixed before increasing the packet size.

## 4. Why bounded-length windows also fail

For every loop of bounded length from the central energy to itself, regard its matrix as acting on the **full** \(\mathbb R^Y\). Interpret the empty path as \(I_Y\). Any nontrivial loop involving a leaf kills the constant on both sides, since its first and last nonidentity multiplications at the central energy are differences or their adjoints. Incoming and outgoing differences at leaves separated by more than the path length in the line graph cannot have nonzero product. The extension is therefore supported on pairs of grid vertices at distance at most a fixed multiple of the length. In more detail, when the path passes through the central energy between two leaf energies, its scalar contribution is the inner product of their two edge differences. This inner product vanishes unless those edges meet. Returning to the same leaf or using a diagonal scalar leaves the edge fixed. The same conclusion holds if \(M_0=I\) is used as an additional letter.

Any linear combination \(R\) of loops of length at most \(h\) consequently has an extension to \(\mathbb R^Y\) with propagation at most \(C h\), restriction \(R\) on \(E\), and with the constant as an eigenvector of some eigenvalue \(a_R\). If \(a_R\ne0\) every row is nonzero. Take a maximal set of grid vertices separated by more than \(2Ch\). Its size is at least \(N/[C'(1+h)^2]\) by the elementary ball bound, and the corresponding rows are independent by disjoint supports. Hence
\[
                  \operatorname{rank}R
                      \ge N/[C'(1+h)^2]-1
                      \quad\text{if }a_R\ne0.                      \tag{UX3}
\]
For any fixed rank and length bounds, on all sufficiently large packets every such \(R\) must kill the constant in this extension. Its extension is then unique with that property. A sum resolving the identity on \(E\) would sum to \(P\) on the enlarged space. This is impossible, since every such sum has bounded propagation, whereas \(P\) has a nonzero entry at every pair of distinct vertices. The same proof applies to signed sums and requires neither positivity nor bounded reuse. Even with energy labels interleaved with arbitrary bounded scalar functions of energy, projection to the central level acts on intermediate differences exactly as its extension by the whole vertex identity, so these additional scalar operations do not remove the obstruction.

## 5. One cyclic infinite record

Form a half-line of singleton sites \(s_i,\ i\ge0\), called the spine. Attach one copy of the packet of side \(L=2^j\) at \(s_{2^j}\), for every \(j\ge3\), by a single edge from that site to a chosen leaf of the packet. Give each vertex of the spine and each leaf a distinct energy. Each packet center has its own energy distinct from every other energy. Assign energy zero at \(s_0\), energy one at \(s_1\), and positive integers greater than one bijectively to the remaining energy labels. The resulting positive self-adjoint diagonal operator \(L_0\) has simple zero and compact resolvent. Its heat is compact and injective at every positive time. Assign symmetric nonzero real weights to the spine and attaching edges, with first weight one and all other weights bounded by one. Set all spine diagonal entries to zero and use a nonzero scalar multiple, at most one, of (UX1) on each packet. Write \(A_0\) for the resulting bounded self-adjoint operator. Set \(\Omega=e_{s_0}\) and \(f=e_{s_1}\). Thus \(A_0\Omega=f,\ \langle \Omega,f\rangle=0,\ \|f\|=1\).

We may choose the weights so that \(\Omega\) is cyclic for \(A_0\) itself. We give details to ensure that this is a scalar multiplication example.

**A cyclic packet.** For one finite packet with arbitrary positive \(b_e\in(1,2)\), denote the characteristic polynomial of (UX1) by \(p(z,b)\). It is
\[
             p(z,b)=z^{N-1}\det(zI-B-z^{-1}d d^*).
\]
Over the field \(\mathbb R(z)\) the determinant is irreducible as a polynomial in the independent diagonal variables \(b_e\). Indeed it is multiaffine with full-degree coefficient nonzero. In any proper factorization the variables therefore split into two nonempty disjoint groups. For two variables in different groups the product of the coefficients missing just one of the variables would equal the product of the full coefficient and the coefficient missing both. The principal minors of sizes one and two give this identity only if the off-diagonal entry between those indices is zero, since the matrix is symmetric. This is impossible for a nontrivial partition of the connected line graph. The content of \(p\) over \(\mathbb R[z]\) divides \(z^{N-1}\), its full diagonal coefficient up to sign. At zero the full matrix (UX1) is nonsingular, since \(B>0\) and \(d\) is injective on \(E\). Indeed \(d^*w=0\) and \(dv+Bw=0\) imply \(\langle Bw,w\rangle=0\) and then \(v=w=0\). Thus the content is a unit. It follows by Gauss's lemma, first in these diagonal variables and then using monicity in \(z\), that \(p\) is irreducible over \(\mathbb R(b)\) as a polynomial in \(z\).

For a chosen leaf \(e\), its principal cofactor is \(-\partial p/\partial b_e\). It is nonzero and of smaller degree in \(z\). Hence \(p\) and this cofactor are coprime over \(\mathbb R(b)\). Outside the zero set of their nonzero resultant they have no common root. Real choices in the open box \((1,2)^D\) therefore make the leaf cyclic. An eigenspace of dimension greater than one or an eigenvector vanishing on that leaf would produce a common eigenvalue with the deleted matrix. This proves the claim.

**Inductive extension.** Start with the finite spine \(s_0,s_1\) and append one new spine vertex at a time. Each new packet is included when its site is appended. When a packet is present choose it cyclic at its port as above and scale it by a sufficiently small positive number. The two new couplings, to the previous spine vertex and to the packet, are nonzero and arbitrarily small. To maintain cyclicity at the initial spine vertex, consider an eigenvector vanishing there. Propagation along the initial spine forces vanishing at all subsequent vertices until the first packet at which the eigenvalue belongs to that packet's spectrum. If there is no such packet, the eigenvector vanishes everywhere. It suffices, for every packet, to keep its spectrum disjoint from the spectrum of the finite tail of the spine strictly to the right of its attachment including all later packets. Indeed at the first such collision the spine value there is zero. The disjoint tail has to vanish. Then the equation at this vertex forces the packet port value to be zero, so that packet component is zero as well. All remaining components have already vanished. This proves cyclicity in the finite system by symmetry. The disjointness condition is preserved at each finite extension by making the new terms sufficiently small. The limiting new zero block is disjoint from every earlier packet spectrum, and the previous finite tail spectra were disjoint by induction. The newest packet has no tail at the stage it is introduced.

Choose these small extensions to ensure cyclicity of the limiting infinite operator as follows. Fix orthonormal bases of the new finite summands at each stage. In the \(m\)-th finite system all its basis vectors are polynomials of \(A_0\) applied to \(\Omega\). Choose one polynomial per vector and a positive tolerance \(\varepsilon_m\) such that an operator-norm perturbation of the finite system padded by zeros of less than \(\varepsilon_m\) changes each listed polynomial value by less than \(1/m\). At stage \(l>m\) bound the added operator norm by
\[
                  2^{-l-1}\min(1,\varepsilon_1,\ldots,
                                                  \varepsilon_{l-1}).
\]
All finite conditions have just required sufficiently small positive weights, so this is possible. The norm limit is compact, and all fixed basis vectors lie in the closed cyclic space by the estimates with \(m\to\infty\). The initial two-site spine and every extension use nonzero couplings. This proves cyclicity.

By the spectral theorem the resulting space is \(L^2(\sigma)\) for a compactly supported probability measure \(\sigma\), with \(\Omega=1\) and \(A_0\) multiplication by the coordinate \(f\). The observed band \(\operatorname{span}\{1,f\}\) is exactly the cutoff through energy one of \(L_0\). All-order positive-gap reach is the whole Hilbert space. Indeed the closed reached space reduces the self-adjoint heat and its injectivity gives invariance under \(A_0\) as in [F](../dcet2/lead_frame.md). The algebraic and degree arguments of Sections 2–4 persist, because the single attachment gives no shortcut between different leaf sites of any one packet. In particular any bounded-length loop through the exterior returns at the same port.


## 6. Exact dimension and growth of the infinite example

The enlarged spaces of Section 2 give a pure-energy Parseval isometry \(Q\) on the infinite example, equal to the identity on the spine. Denote the union graph of the lifted multiplier edges by \(X\), omitting loops. Its uniform ball growth is \(O((1+k)^2)\). Indeed every radius-\(k\) ball meets at most one packet of side \(>4(k+1)\), except possibly its own initial packet, since attachment positions are dyadic. Inside a single packet the ball count is \(O((1+k)^2)\) by the grid. The smaller packets together contain \(O((1+k)^2)\) vertices by dyadic summation, and the spine contributes \(O(1+k)\). Conversely the growth of the root ball is at least \(c(1+k)^2\) by considering one entire dyadic packet of side comparable to \(k\) at distance \(O(k)\) from the root, with a sufficiently small fixed comparison constant for the side.

The projected orbit of \(\Omega\) has dimension at least \(c(1+k)^2\) through length \(k\). One can proceed up the spine selecting singleton energies, then pass to the attached leaf and on to all the leaves by pairs of multiplications and projections as in Section 2. The upper bound on the projected vectors applies at every frame vector by locality of the multiplier and the diagonal energy projections on the enlargement. This proves the optimal quadratic exponent in UJ7, even if a different test frame is allowed at every depth, since the starting unit space is one-dimensional. The one-step small-output bound has at most the same constants as in Section 2. Every spine or leaf energy is a singleton with nonzero action.

Any all-order comparison of the high-rank kind in dimension \(n\) must satisfy
\[
                \sum_j 2^{-jn}D_0(2^j)<\infty
\]
by the [nested defect proof](../dcet2/lead_spectral.md). It uses only reached heat injectivity, pure discrete energy spectrum with a simple constant, bounded observed multiplication and the high-rank comparison. Thus \(n\ge3\).

For the upper bound use the bounded symmetric extension from (UX1) on \(X\). The diagonal heat on the enlarged space intertwines \(Q\), and multiplication intertwines by construction. Split this sparse symmetric multiplication into finite alphabet marks by the local edge and vertex splitting in [UJ8](unbounded_channel.md), Section 10. The same proof uses only the diagonal heat and bounded-degree multiplier support, so it applies on \(X\) even though the projection \(QQ^*\) is dense on each individual central packet. The new unit column still has finite support and the graph growth remains quadratic. The scalar test of [US](unbounded_signed.md) therefore passes. Its upper construction works in dimension three.

For precision on applying US, its only smooth input in the sufficiency part is the signed-frame theorem [F](../dcet2/lead_frame.md). That theorem's proof on the full reached space uses just spectral isolation of the finite band and the next energy, the bounded multiplications and symmetric third moments of the observed functions, the signed equations, and finite-dimensional probability laws realizing bounded third tensors. In particular the cross vector \(z_{11}=\Pi_{\{1,f\}^\perp}(f^2)\) is well-defined since \(f\) is bounded in \(L^2(\sigma)\). No positive smooth-side heat kernel or eigenfunction bound enters the late-ray construction. Thus one obtains genuine reversible positive semidefinite stochastic steps on positive-mass atoms with a complete observed cutoff, bounded marks, prescribed positive spacing, and a common jump cap on every compact subinterval of a sufficiently late ray. All observation lengths and all positive mixed compositions agree. This proves part 3.

## 7. A family at every upper integer at least three

Take the Cartesian product of this operator system with the ordinary angle characters of a flat \(a\)-torus, \(a\ge1\), on its real probability-volume space. Choose the product generator \(L_0\otimes I+I\otimes c\Delta_{\mathbb T^a}\), where \(c\) is irrational and \(1<c<2\). At cutoff \(c\) the band consists exactly of \(1,f\), and the real and imaginary parts of the \(a\) coordinate phases, with suitable scalar normalizations. The product energy determines the original energy and the torus energy separately, since both original energy sets lie in the nonnegative integers before scaling. The full space is reached by the tensor product of cyclicity and Fourier density.

The product of the previous dilation with the ordinary real character basis has a bounded-degree graph of uniform exponent \(2+a\). Use the real tensor sine/cosine basis, in which individual coordinate multiplications move their Fourier labels by bounded jumps with bounded multiplicity. Each of the extended multiplications is bounded and symmetric. The root reaches order \(k^{2+a}\) independent projected directions by spending half its length on packets and half on torus shifts. For the latter assertion one may use the complexification, multiplying by a phase or its conjugate and selecting the resulting energy at each step. Complexification preserves the real dimensions of the word spans. The lower argument and upper construction of Section 6 now give the exact least dimension \(3+a\).

The obstruction to bounded-valence orthogonal splitting persists on the tensor factor with constant Fourier character, because this factor is a union of entire energy levels and \(M_f\) acts there as before. For the short-loop rank obstruction, any projected product on the product decomposes into the two specified factor paths by irrationality and individual letter action. On returning to a zero Fourier mode the Fourier contribution is scalar. Thus the extension argument of Section 4 applies unchanged. In particular at \(a=2\) the projected exponent is four and the exact spatial minimum five, while bounded-rank short-loop resolutions and all bounded-valence orthogonal splittings still fail.

This family separates three questions. Existence of a stochastic comparison, existence of a sparse Parseval dilation, and existence of a sparse orthogonal splitting are genuinely distinct hypotheses in the general linear-algebra arguments. The first two hold together here and the third fails. None of these examples supplies a nonflat smooth Laplace–Beltrami source with those properties.


## 8. Stronger obstruction without measured loops or a rank bound

In fact **no** resolution of the identity on the original energy spaces has uniform bounded valence in the sense of UB, even allowing signed self-adjoint summands, arbitrary ranks, arbitrary space-dependent coefficients and no restriction at all on their definitions. In particular this excludes the UJ channel-stable degree criterion and every bounded-valence version in UP. The distinction is sharp. A sparse symmetric multiplier lift exists with just one extra slot per packet, but its projection onto the physical subspace cannot also have bounded valence. The following proof is entirely finite-dimensional.

Let \(R_\alpha=R_\alpha^*\) sum to the identity on each energy and have ranges \(E_\alpha\). Count edges including the identity and any multiplier entry between these ranges. On a packet let \(\Delta\) be an upper bound on these valences, counting the vertex itself. There is at least one slot at every leaf, and the number of nonzero slots there is at most \(\Delta\), since all such ranges are the same line. A central range touches at most \(\Delta\) edge coordinates, while each edge coordinate is touched by at most \(\Delta\) central ranges. Consequently \(r_\alpha\le\Delta\) for every central range by injectivity of \(d\). There are at most \(2N\Delta\) central slots, since every nonzero range touches an edge. Thus infinite redundant sums cannot alter the argument.

Assume \(\Delta<L/2\). As in Section 3, choose lifts \(w\) of every central range on at most \(\Delta^2\) grid vertices. More precisely, for each \(\alpha\) there is a set \(A_\alpha\) of size at most \(\Delta^2\), and all vectors in \(E_\alpha\) have lifts supported on \(A_\alpha\). As proved there, take \(A_\alpha\) to be the union of the actual supports of these lifts, so any one vertex belongs to at most \(\Delta(\Delta+1)\) sets. Use an orthonormal eigenbasis of the range of \(R_\alpha\), multiplied by square roots of absolute eigenvalues and lifted as above. Assemble the columns into \(W\) and take \(D\) diagonal with the corresponding signs. We have
\[
                P W D W^\top P=P .
\]
The sparse row argument in Section 3, now with \(W D W^\top\), shows that either \(N\le 2(\Delta^3(\Delta+1)+1)\) or \(W D W^\top=I\). In the latter case the slots having a column of nonzero sum must cover the grid. Indeed \(W D W^\top\mathbf1=\mathbf1\). There are at least \(N/\Delta^2\) such slots.

Fix one of these nonzero-sum slots \(\alpha\). Every other nonzero-sum slot with \(A_\beta\cap A_\alpha=\varnothing\) must be a neighbor of \(\alpha\) through the identity arrow. For chosen nonzero-sum lifts \(w,z\) the scalar product
\[
           \langle P w,P z\rangle
                      =-\langle w,\mathbf1\rangle
                              \langle z,\mathbf1\rangle/N
\]
is nonzero. The number of slots with intersecting supports is at most
\(\Delta^2\Delta(\Delta+1)\), by the point incidence bound. Thus
\[
         N/\Delta^2\le \Delta+\Delta^3(\Delta+1),\qquad
                                  \Delta\ge c L^{1/3}.             \tag{UX4}
\]
Both alternatives exclude uniform degree. For positive resolutions \(R_\alpha=Q_\alpha^*Q_\alpha\) this applies exactly to the compressed entries \(Q_\beta A Q_\alpha^*\) and \(Q_\beta Q_\alpha^*\). It does not apply to an arbitrary sparse symmetric extension of \(A\) whose action on the hidden space can be nonzero and whose physical projection can be dense. The lift of Section 2 already works with zero hidden action of the multiplier and dense physical projection.

For clarity the finite packets also separate two numerical diagnostics. For the center the support projections of the first-step positive matrices onto leaf energies are precisely the projections onto the normalized edge differences. Their sum is \(d^*d/2\), of norm at most four. The closure of any one such range under all these projections is the entire central space, since incident edge differences have nonzero inner product and all differences span \(E\). Thus the central support in that algebra is the identity for each of \(2N\) leaves. Its detection length in (UP5) grows at least linearly with \(L\) by propagation of the difference vectors. This is a concrete failure of the uniform central detection assumption, even though the raw overlap in (UJ1) and the first-order small-output bound are uniformly controlled.




## 9. The scalar reference heat can itself be stochastic at all sufficiently late times

The construction allows a further choice which removes a potential objection to the reference law at the actual observation times. In the spectral representation of \(A_0\) all of the chosen eigenbasis vectors of \(L_0\) are bounded functions of the scalar variable, separately for each vector. No uniform bound across levels is claimed.

Indeed let \(s_i(z)\) denote the function representing the spine vector at position \(i\). We have \(s_0(z)=1\) and \(s_1(z)=z\). At a spine attachment the column of functions of its packet is determined from \(s_i(z)\) by the finite resolvent \((zI-A_j)^{-1}\) applied to the weighted port coordinate, whenever the inverse exists. Here \(A_j\) is the chosen scaled packet matrix on the physical packet space. It is nonsingular at zero by Section 5. Substituting into the spine equation and dividing by the nonzero coupling to the next vertex determines \(s_{i+1}(z)\). Thus for every fixed finite prefix all corresponding functions agree almost everywhere near zero with rational functions regular at zero. Outside that neighborhood the spectral measure has only finitely many atoms by compactness of \(A_0\). Every fixed \(L^2\) function has finite value at each such atom. This proves boundedness, including on a possible zero atom since the identities hold as \(L^2\) equations.

Keep the eigenvalues zero and one at the two designated spine sites as before. Replace the assignment of the remaining energies by a strictly increasing sequence of **positive integers at least two**, allowing gaps. Enumerate the remaining labels and choose their energies \(m_j\) successively so that for a fixed \(s>0\) with \(e^{-s}\|f\|_\infty^2\le1/4\),
\[
               e^{-s m_j}\sum_{u\in\mathcal E_j}\|u\|_\infty^2
                                                 \le 2^{-j-2},
                         \qquad j=1,2,\ldots ,
\]
where \(\mathcal E_j\) is any chosen orthonormal basis of the corresponding finite energy space. The original condition of bijection with all integers is no longer used. No projection, transition rank, label graph, growth bound or spectral cutoff in the proofs changes. The diagonal reference heat on \(L^2(\sigma)\) has uniformly absolutely convergent kernel at every \(t\ge s\) and
\[
             1+e^{-t}f(x)f(y)+
                \sum_j e^{-tm_j}\sum_{u\in\mathcal E_j}u(x)u(y)
                                     \ge \tfrac12 .
\]
It is therefore a reversible Markov operator for every such \(t\), and these operators obey the exact semigroup identities at all sums in that ray. This is a genuine stationary probability law on the scalar reference space at the observation times, in addition to the constructed bounded-jump realization. The argument does not force Markov positivity at arbitrarily short times or a smooth Riemannian reference space. The products in Section 7 preserve late Markov positivity, since the flat factor is itself positive at all positive times.
