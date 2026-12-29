# Review of sparse factor routing and a dimension bound using unions of anchors

**Verdict.** The geometry and cancellation arguments in [SG §§5–6](lead_sparse.md) pass. They apply as stated to the short formal relations of [ST](lead_three.md) when distinguished zero rows are retained with identifiers. The unbounded number of copies of a feature causes neither an extra growth exponent nor an exchange of conditionally convergent infinite sums. The previously established [PP §3](../dcet21/lead_pure.md) uses the resulting matrix identities row by row before heating. Section 5 gives a smaller explicit sufficient number of coordinates for this routing step.

## 1. The copies and the isometry

Let \(v_a\) denote the rows of the isometry \(Q\), \(\lambda_a\) their assigned energies and \(\iota(i)\) the common positive multiple of feature \(r_i\). For a nonfeature row write \(S_a\) for the set of its feature addresses and one private identifier. For a feature row take just its own address. Keep a fixed ordering with the identifier first. A zero row used as a formal symbol has just its identifier. The maximal cardinality is \(D\), independent of the level. Polynomially many identifiers through each energy are sufficient. For example, for \(O((1+E)^c)\) identifiers through energy \(E\) one can use a \(q\)-grid with \(q\ge 2c\) by nondecreasing enumeration in boxes, padding the original feature grid by zero coordinates if necessary. Rescaling and reserving disjoint residue classes changes all jump and radius constants by fixed factors. In particular all addresses of a row at level \(\lambda\) have norm \(O(\sqrt{1+\lambda})\).

Let an orientation be an injection of \(S_a\) into the \(l\) coordinate blocks. The position in each remaining block is arbitrary. A fixed position \(y\) can support at most \(l\) possible original row identities, since its entries include their distinct identifiers. An occurrence of a feature address also serving as an anchor of another row never changes that row's own identifier. Including all orientations at the same position costs at most \(l\cdot l!\) copies. At each orientation the sum of the squared weights in SG over all free blocks is \(1/(l)_{|S_a|}\), where \((l)_d=l!/(l-d)!\). The total is one. The copying map is therefore an isometry even though there are countably many copies.

Connect the occupied copies by the required jumps, retaining the underlying full grid, for example by adding one zero vector at every grid point and edges between all copies at positions at distance at most the fixed jump bound enlarged to at least one. The graph is connected and has ball volume \(O((1+R)^{ql})\). Each energy-zero row has its finitely many anchors at bounded coordinates. The exponential law in the free blocks consequently bounds the unit coefficients by \(C e^{-c\|y\|_1}\), which is at most \(C' e^{-c' d(o,y)}\) since the extra grid edges give a linear upper bound on graph distance in these coordinates. Only finitely many original rows lie at energy zero. Zero padding does not interfere with this estimate.

Lifting the symmetric feature matrix \(B^p\) at a common feature orientation and the same free coordinates amounts to a disjoint direct sum of that matrix, extended by zero on all other copies. The copy weights on such a block do not depend on the feature. Thus \(B'\mathcal DQ=\mathcal DB^p Q\), the operator norm is controlled, and its jumps are bounded by the feature jump bound.

## 2. Exact marginals, including zero totals

Fix an original pair \((a,b)\), with \(b=\iota(j)\) a feature. Treat its copies as two disjoint classes of a bipartite graph, even when \(a=b\). Set \(k=K(a,b)\), and let \(c_{a,b'}\) be the signed column demand assigned by the short relations. The row demand at \(a'\) is \(w(a')^2 k\), with absolutely summable total \(k\). The column demand has finite support and total \(k\), also when \(k=0\). The equations for the scalar entries \(t(a',b')\) are precisely
\[
         \sum_{b'\text{ over }b}t(a',b')=w(a')^2 k,\qquad
         \sum_{a'\text{ over }a}t(a',b')=c_{a,b'} .
\]
There is no restriction that \(t\) be positive or symmetric. Along a path its alternating signs cancel at internal vertices, with the same signs at the ends of an odd path and opposite signs at the ends of an even path. Thus one can move like-side demands to a reference vertex on that side and join the two remaining opposite-side vertices by a single edge. The equal total condition is exactly what is needed there.

Every column relation is supported on a single energy on the left, and all contributions to that relation use the same right copy. This ensures \(\sum_a c_{a,b'}v_a=0\) at every right copy, even when many relations use that copy. There are finitely many contributing terms since the original feature column has boundedly many reversal neighbors, each at a finite energy of finite multiplicity, with a finite relation list on each such level. The formal relation \(\sum_a c_{a,b'}v_a=0\) is enough. Terms cannot be removed solely on the ground that \(K(a,b)=0\).

For a coincident pair with disjoint anchor slots, changing a jointly free value by one unit can be effected by moving the left copy and then the right one. To change a single pinned block, prepare its value in a spare free block by such unit steps, change the pin at the same position and then free the old block. Permutations of occupied slots can be performed with a spare block. Consequently all placements of such coincident pairs used for a fixed original pair are in the same component as a standard reference pair. All moves remain within \(O(1+\sqrt{1+\lambda_a})\) of zero in the column construction. In fact \(x_j\) is within the fixed feature jump of the initiating \(x_i\) of (SG5), and that \(i\) is on the same level as every left participant, even when \(\lambda_b\) is very different from \(\lambda_a\). Thus the estimate costs only the output energy. At a fixed energy the product of the route length, the number of visits to a given edge, the polynomial count of terms and the two reciprocal weights is bounded by \(C e^{C\sqrt{1+\lambda_a}}\) before inserting any exponential coefficient factor. All polynomial factors can be absorbed into the stated exponential bound.

## 3. Infinite free trees

For the distributed row demand \(k\ne0\), fix an orientation and a left anchor within \(J\) of \(x_j\). Use this block for the right anchor. Write \(u\) for the tuple of all free left coordinates and suppress the orientation. At a child \(u\) and its parent \(u^-\) obtain a common right copy \(b'_u\) by replacing the selected left anchor by \(x_j\), leaving all other blocks at their values in the child. This puts the right vertex within \(J+1\) of both left vertices.

Take any parent rule on the free grid reducing its \(\ell^1\) norm by one. In the subtree of \(u\), at depth \(r\) the number of vertices is at most \((2r+1)^{ql}\), and each squared weight is \(e^{-r}w(u)^2\). Thus the subtree sum \(t_u\) of the signed row demands has
\[
         |t_u|\le |k|\,w(u)^2
                       \sum_{r\ge0}(2r+1)^{ql} e^{-r}.
\]
Put \(t_u\) on the child edge to \(b'_u\) and \(-t_u\) on the parent edge there. For any fixed orientation the sum of the absolute values of all these edge entries is finite, by summing the preceding estimate over \(u\). The right marginals are zero. The row marginal at a nonroot is \(t_u-\sum_{v^-=u}t_v=w(u)^2 k\). At the root the residual demand is the total for that orientation. This is a finite identity with absolutely convergent subtrees, so no limiting boundary term has been assumed zero.

The cancellation of large free coordinates in the reciprocal weights can be seen explicitly:
\[
        \frac{w(u)}{w(b'_u)}
           =\sqrt{\frac{l}{(l)_{|S_a|}}}
                  \prod_{x\in S_a\setminus\{x_*\}}\mu(x)^{-1/2},
\]
where \(x_*\) is the chosen close anchor. For the parent edge there is at most an additional factor \(e^{1/2}\). The large free coordinates cancel identically, giving \(O(e^{C\sqrt{1+\lambda_a}})\), uniformly over their values. From each root move a free block to \(x_j\) using the same two-edge steps. This supplies the disjoint-anchor reference connections of Section 2. No such infinite tree is needed if \(k=0\).

## 4. Recovering the operator identities and the ST input

A single copy has only boundedly many candidate neighbors, by the fixed jump bound and the occupancy bound. Each ordered pair of copies belongs to only one original ordered pair. Summing coefficients of the finite routes and the distributed trees therefore leaves uniformly bounded support in **both** directions, with
\[
                 |U(a',b')|=|t(a',b')|/(w(a')w(b'))
                                      \le C e^{C\lambda_a}.
\]
With \(Q'_{a'}=w(a')v_a^*\), every matrix entry in
\[
  (U Q')_{a'}=\frac1{w(a')}\sum_b w(a')^2 K(a,b)v_b^*,\qquad
  (U^*Q')_{b'}=\frac1{w(b')}\sum_a c_{a,b'}v_a^*
\]
is a finite sum at the indicated copy. The equations yield \(\mathcal DKQ\) and zero, respectively. In the PP heating step the factors \(e^{-\tau\lambda_a/2}U(a',b')\) are uniformly bounded for sufficiently large \(\tau\). Uniform row and column counts imply bounded operator norm by the elementary row and column sum estimate. The proof uses neither bounded norm of \(U\) before heating nor any hypothesis about how often a given energy occurs in the lifted graph.

For ST, with \(W=V^*R,\ C=W^*W\), the first part's coefficient matrix has covariance
\[
       \tfrac12\{(I-\delta WW^*)^2+\delta WW^*
                      +\delta W(I-\delta C)W^*\}=I/2 .
\]
The two copies of the remaining half have covariances \(I/4\) each. The physical synthesis \(V\) is applied only after these identities. A partial coefficient vector \(c_\nu\) may have zero image under \(V\). Retaining it with its private identifier and no required feature addresses still gives a valid row. In the telescoping relation it has its actual coefficient and its zero physical image. If some formal row contribution has total zero, its column-only routes remain available as in Section 2. The bounded support, polynomial number of rows and total coefficient bound of ST §§3–4 are therefore exactly the required inputs.

## 5. Fewer coordinates by reusing equal anchors

Let \(D\) again bound the individual anchor counts, and let
\[
             A=\max_{\mathcal R}
                    \left|\bigcup_{a\in\mathcal R} S_a\right|
\]
over the row indices occurring together in any one assigned short relation. With no relations use \(A=0\). It suffices to take
\[
                             l=\max(D+2,A+1).
\]
In assigning a column demand, reserve one block for \(x_j\) and a single block per distinct anchor in this union. Each left participant has its own injection, disjoint from the reserved right slot. The use of a block by more than one left participant is allowed, since all their copies lie at this one position and the scalar-pair routes are independent. Even when \(x_j\) belongs to the union, keep its right block separate. To move any individual pair there are at most \(D+1\) pinned blocks, leaving a spare for the swaps. This proves the bound. The dimension for the preliminary equations is \(q l\). The previous argument did not claim minimality of this cost.



## 6. Compressing identical supports and retaining zero relations

One can remove the private address of every nonfeature row while controlling occupancy. This refinement uses only short relations for the specific columns (SG5), so applies also to ST. Work on one energy after passing to the feature bases used for the geometry. Keep the distinguished feature rows \(\sqrt\delta r_i\) separately. Partition all **other** rows \(v_a\) by their exact common nonempty support \(S=\operatorname{supp} z(v_a)\). Distinct energies cannot give the same nonempty support, since the feature addresses include their energy indices. Put
\[
                         G_S=\sum_{a\text{ in }S} v_a v_a^* .
\]
Its range lies in the intersection of the kernels of all feature evaluations outside \(S\). The dimension of this intersection is at most \(|S|\) by injectivity of \(z\). Diagonalize \(G_S\), retaining the orthogonal eigenvectors multiplied by square roots of the positive eigenvalues, denoted \(u_{S,t}\), \(t\le |S|\). These replace the original rows of the group. Keep **all** of \(S\) as their anchor set, even if some new evaluations vanish. All physical zero rows can now be omitted, with the following transfer of relations.

There is a rectangular matrix \(C_S\), with orthonormal rows, such that
\[
             v_a=\sum_t C_S(t,a) u_{S,t},\qquad
             u_{S,t}=\sum_a C_S(t,a) v_a.
\]
In fact take \(C_S(t,a)=\langle u_{S,t},v_a\rangle/\|u_{S,t}\|^2\). The two identities follow from orthogonality and the eigenvalue equation, and \(C_SC_S^*=I\). In particular every coefficient has modulus at most one independently of the smallest eigenvalue. Combine these matrices into \(C\), extending by the identity on the distinguished feature rows and assigning empty columns to zero physical rows. A vector of formal old coefficients \(c\) is sent to \(Cc\). Its synthesized vector is unchanged. An original short relation with \(h\) terms produces a short relation with at most \(hD\) terms, where now \(D\) is the maximal nonempty support size of a nonfeature row, or one if there are no such rows. Its union of feature addresses is contained in the original union. The \(\ell^1\)-cost increases by at most \(D\). The aggregate identity (SG5) becomes exactly the required identity for the new Parseval frame by the second displayed relation. This procedure preserves all physical zero cancellations even if those zero columns had separate roles as formal symbols. In particular it can be performed **after** ST's coefficient-space construction.

At one position of the product grid there are at most \(2^l\) possible nonempty subsets of its block values, at most \(D\) compressed rows over any such set, and at most \(l\) original distinguished feature rows. This proves bounded occupancy without requiring a private identifier. The proof of Section 5 applies with the new \(D\) and with \(A\) counting only distinct feature addresses. For the graph before compression the support of \(T^p\) at a nonfeature row was obtained from its feature evaluations. This remains true of each replacement row, so a nonzero \(K(a,\iota(j))\) still supplies at least one close anchor, the only access hypothesis in the infinite-tree step.

## 7. Dimension from the measured feature graph

An additional quantitative bound follows under the hypotheses of [SC1](lead_scale.md) for the observed band, with bounded ranks and bounded overlap as in SG. Let \(\Gamma_*\) be the scalar feature graph used in that proof and \(\rho\) its upper uniform volume exponent. Every feature at energy \(\lambda\) has graph distance at most \(C(1+\sqrt{\lambda})\) from a root feature at energy zero. Indeed the feature is in the half space \(W_k\) at \(k=\lceil C(1+\sqrt{\lambda})\rceil\). Some projected word of that length on the unit has a nonzero pairing with the feature, since otherwise it would be orthogonal to the whole space. Expanding that word by the scalar block formulas, one nonzero term gives a chain of alternating reversal and Gram edges from a unit feature to the specified feature, of length at most \(2k+1\). The energy-zero features are all connected by Gram edges since they lie on the same line. This also applies to the closure definition of \(W_k\), by continuity of the pairing.

Consequently any bounded-jump placement of \(\Gamma_*\) already supplies (SG2). In particular one may take \(q=e(\Gamma_*)\le\lfloor\rho\rfloor+1\) by [P](../dcet2/placement.md). Let \(A,D\) count only the original feature addresses after the compression of Section 6. The high-rank minimum obeys the explicit upper bound
\[
                  n_* \le 1+e(\Gamma_*)\max\{D+2,A+1\}.          \tag{PSG1}
\]
Indeed the graph for the PP criterion has uniform growth exponent at most \(lq\), hence [PP §3](../dcet21/lead_pure.md) and [US](../dcet21/unbounded_signed.md) give a positive realization in \(lq+1\) coordinates. No spacing assumption on the energies is used for this upper bound. The extra coordinate in (PSG1) accounts for the passage through US. The preliminary matrix equations alone use \(lq\).

One can sometimes reduce the factor \(A\) further. In ST each prefix of a minimal-dependence walk has support in \(E_i\) and at most four more indices in the original coordinates. A consecutive-prefix relation uses just the union of this set and the support of one old term, since the new prefix is their sum. When concatenating old lists to realize a feature in new bases, retain the bounded union of completed lists and increase the bound by the fixed change-of-basis factor. Thus the quantity \(A\) can be read directly from the uncompressed lists. It does not grow with their number or with the length of a cycle.



## 8. An intrinsic product bound with no Euclidean address step

In the setting of Section 7 let \(\rho=\rho(\Gamma_*)\) be the uniform volume exponent of the scalar feature graph. Then one may strengthen (PSG1) to
\[
                         n_* \le \lfloor l\rho\rfloor+1,
                     \qquad l=\max(D+2,A+1).                     \tag{PSG2}
\]
The correction uses a Cartesian product of the original graph instead of independent Euclidean address grids. In particular when \(\rho\) is nonintegral, a separate rounding of \(\rho\) per coordinate is unnecessary. At an integer \(l\rho\), the bound improves to \(l\rho\) if \(V_{\Gamma_*}(r)=O(r^\rho/\ell(r)^b)\) for \(lb>l\rho+1\), where \(\ell(r)=\log(2+r)\).

**Proof.** Use the compressed rows of Section 6. Keep the graph \(Z=\Gamma_*\) itself, with fixed zero-energy root \(o\). The anchor of feature \(i\) is vertex \(i\). By Section 7 every anchor of a row at energy \(\lambda\) has \(Z\)-distance at most \(C(1+\sqrt\lambda)\) from \(o\). In any relation used for the column indexed by \(j\), the right anchor \(j\) is one reversal step from an initiating feature \(i\) of the output energy, giving the same bound with that output energy. For nonzero \(K(a,b)\), the matching left anchor belongs to the fixed graph neighborhood of \(j\), exactly as in SG. No comparison between input and output energies is needed.

Repeat the preceding construction on \(Z^l\) with maximum distance, taking \(\mu(z)=c\exp(-d_Z(z,o))\) and allowing unused free coordinates to run over all of \(Z\). This is a probability law since the rooted volume is polynomial. Replace movement in coordinate grids by single-edge steps on shortest paths in \(Z\), going first to \(o\) and then to the desired destination if necessary. This costs \(O(1+\sqrt{\lambda_a})\) steps in the bounded part of a routing. In the free blocks of the infinite-tree part take any parent reducing by one the sum of the distances to \(o\). The depth-\(r\) descendant count is bounded by \(V_Z(r)^l\), hence by a fixed polynomial, and their individual squared weights decrease by \(e^{-r}\). The ratio across parent edges remains bounded. Thus all estimates, both marginal identities and the exponential unit bound hold in this product. The support has bounded occupancy, bounded jumps and volume \(O(V_Z(Cr)^l)\) after adding the zero padding and grid edges. PP and US give (PSG2) and its logarithmic improvement. \(\square\)

The filtration and rotation steps do not require a private identification of a row after compression. Every nonempty support is a subset of the \(l\) entries of its position, and the bounded multiplicity follows from its rank. Thus this product estimate holds for ST as well. It assumes the original graph growth and the rooted distance bound checked in Section 7. The separate Euclidean argument of SG does not depend on SC.
