# RQ. Polynomial bounds for finite placements and quantitative delocalization

## 1. A regular map cannot hide the higher growth in long folds

Let \(Y\) be a torsion-free finitely generated nonabelian nilpotent group of Hirsch length \(d\), with any word metric. Let \(Q>d\) be its homogeneous growth degree. Constants below may depend on this group and the fixed metric. The conclusions apply to any bounded-degree graph quasi-isometric to \(Y\), with constants also depending on the quasi-isometry data.

**Theorem RQ1.** There are constants \(A,C<\infty\) such that every map
\[
       f:\{0,\ldots,N\}^d\longrightarrow Y
\]
with jumps at most \(J\) on coordinate edges and point multiplicities at most \(M\) satisfies
\[
                        N\le C(1+M+J)^A.                         \tag{RQ1}
\]
Thus at the same topological dimension and with a larger growth degree in the target, the obstruction is at least polynomial in the side length. Injective maps of finite boxes require maximum jump at least \(c N^\alpha\) for some \(\alpha>0\) and large \(N\).

The argument gives an effective alternative to the minimal-cap extraction in [RG](regular.md) when growth degrees are strictly ordered. The key is to lift **one target path at a time** and use the union of the lifted endpoint balls. There is no need to pass to a smaller cap or to subdivide a growing sequence of subballs.

### Polynomial fillings in the target

Use the real simply connected nilpotent Lie completion \(G\) with its cocompact lattice \(Y\), and the lift \(Z\) of a fixed finite triangulation of its compact quotient. We work with the one-skeleton metric on \(Z\). It is quasi-isometric to \(G\) and to \(Y\). We use the standard nilpotent coordinate facts recalled in [PD, Section 2](../dcet2/placement_degree.md) and the [growth formula in PT](../dcet2/placement_transitive.md). In particular \(Z\) has dimension \(d\), and vertex balls have two-sided bounds of order \(R^Q\).

Fillings of finite simplicial cycles in \(Z\) can be made within polynomial distance of their supports whenever the support is in a given ball. Here are details for this radius bound. Translate the center of a vertex ball to a fixed finite set of representatives. By following an edge path, all vertices reached in at most \(r\) edges differ by a product of at most \(r\) members of a fixed finite subset of the lattice, followed by one of a fixed set of offsets. In triangular exponential coordinates multiplication in position \(i\) adds the two \(i\)-coordinates and a polynomial in earlier coordinates. Induction on \(i\), summing the polynomial bound on each increment along the path, bounds all the coordinates by a fixed polynomial in \(1+r\). The lifted simplices meeting the ball are in lattice translates of a fixed compact set, so the same holds for their whole geometric images.

Contract that coordinate box radially to zero in the vector space of exponential coordinates of the first kind. Such coordinates also have the triangular polynomial law in a basis adapted to the descending central series, by the finite Baker–Campbell–Hausdorff expansion. The contraction stays within polynomial metric radius because \(t\mapsto\exp(tV)\) has length at most \(\|V\|\) on the unit interval for a left-invariant metric. The whole contracted set lies in the subcomplex of simplices meeting this polynomial metric ball. Its vertices are within polynomial graph radius by the quasi-isometry. The contraction makes the original reduced cycle zero in the singular homology of this finite subcomplex, hence zero in simplicial homology by the natural simplicial comparison. This supplies a finite simplicial filling there. Only a radius bound is used. Coefficients may be taken in \(\mathbb F_2\).

### A tagged cycle over a finite source box

Replace the target by \(Z\), increasing \(1+J\) and \(M\) by at most fixed factors. Use the cubical chain complex of the source box \(K\) and let \(c_K\) denote its sum of top cubes over \(\mathbb F_2\). Construct \(P\) as in [RG, Section 2](regular.md) by filling the image of each boundary. The number of filling dimensions is fixed, hence the preceding polynomial control gives \(R_0\ge1\), bounded by a polynomial in \(1+J\), with all image vertices of an input cube within \(R_0\) of every image of its vertices.

Use the tagged chain maps \(P_R\) of RG for \(R\ge R_0\), where a tag of a target simplex \(\sigma\) is a connected component in \(K\) of the vertices mapping within \(R\) of every vertex of \(\sigma\). Cubical faces have connected one-skeleta, so the same lifting proof applies. A tag has cardinality and diameter at most
\[
                           B_R=C_0 M(1+R)^Q
\]
with \(C_0\) fixed sufficiently large. The reverse maps \(Q_R\) to the cubical box and homotopies between \(Q_RP_R\) and the inclusion have support control at most \(C_1 B_R\), with \(C_1\) independent of \(R,J,M,N\). Indeed one fills every finite cycle in a cubical box by staying in its coordinate bounding box. Its diameter in the coordinate graph is at most \(d\) times the diameter of the original support. For each tagged simplex, all containing facet tags meet its own tag and have diameter at most \(B_R\), so induction in the fixed number of dimensions gives the claimed linear bound. The same argument constructs the homotopy on successive source cubes. If the box is small relative to \(B_R\) there is nothing further to prove at this scale.

Assume \(N>C_2 B_R\), taking \(C_2\) sufficiently large. The homotopy identity on \(c_K\) shows that the coefficient of a central unit cube in \(Q_RP_Rc_K\) is one, as the boundary of \(K\) is beyond the homotopy radius. Thus there is a contributing top simplex \((\sigma_0,C_*)\) with nonzero coefficient in \(P_Rc_K\). Its whole tag stays at distance \(O(B_R)\) from the central cube, hence misses \(\partial K\). For \(R\ge 4(R_0+3)\), use the small-scale chain \(P_{R_0}c_K\) on the dual graph ball of radius \(\lfloor R/2\rfloor\) about \(\sigma_0\). Keep tags contained in \(C_*\) and having coefficient one. The coefficient sum at the center is odd by change of tags. Along adjacent top simplices every facet tag meeting \(C_*\) lies in it. The small-scale boundary has no term on such a tag because the input would have a vertex on \(\partial K\) in \(C_*\). Exactly as in RG, each fiber now has odd cardinality at most \(H=B_{R_0}\). The representatives of the selected tags on adjacent dual vertices have equal parities in each component formed by joining pairs within source distance \(H\). The representatives lie within location distance \(R_0\) of every vertex of their respective target simplex.

### The endpoint count

Take any dual path of length \(l\le R/2\) from the center. Form a graph on all its tagged representatives, keeping the occurrences separate and inserting the preceding joining edges for every successive pair of fibers. Each component has the same parity in all the fibers, by summing the local balances. At least one component therefore meets every fiber. Its diameter measured in the source is at most
\[
                             (l+1)H^2 ,
\]
since it has at most \((l+1)H\) vertices with jumps bounded by \(H\). The endpoint label of this path has a lift within that radius of **one of the at most \(H\) representatives in the center fiber**. The choice can change with the path.

There are \(\gtrsim R^Q\) target simplices in the dual ball by quasi-isometry and bounded geometry. All these simplices lie within \(R_0\) of the location images from at most \(H\) source balls of radius \(O(R H^2)\). Each source vertex accounts for at most \(C_3(1+R_0)^Q\) such simplices. Consequently
\[
                 R^{Q-d}\le C_4 (1+R_0)^Q H^{2d+1}.              \tag{RQ2}
\]
The exponent \(Q-d\) is strictly positive. Choose an integer \(R\ge4(R_0+3)\) larger than the bound in (RQ2), still polynomial in \(1+J+M\). At this \(R\) we must have \(N\le C_2 B_R\). This proves RQ1. \(\square\)


## 2. A finite delocalization rate for probability and signed transfers

Keep \(Y,Q,d\) from Section 1. For every label \(p\) in the integer cube \(K_N=\{0,\ldots,N\}^d\) let \(\mu_p\) be a probability measure on \(Y\), with
\[
           \sum_{p\in K_N}\mu_p(y)\le C_*,\qquad
           W_1(\mu_p,\mu_q)\le K\quad(p\sim q).                   \tag{RQ3}
\]
Here the latter bound only means a coupling with expected distance \(\le K\), or couplings arbitrarily close to this bound. No absolute first moment about a common location is needed. We may take \(K,C_*\ge1\).

**Theorem RQ2.** There are \(A_0,A_1\ge1\), depending only on the target, such that if every \(\mu_p\) has an atom of mass at least \(\epsilon\in(0,1]\), then
\[
   \log(2+N)\le
       \exp(A_0/\epsilon)\,\log\big(A_1(2+K+C_*+\epsilon^{-1})\big).
                                                                    \tag{RQ4}
\]
In particular for fixed \(K,C_*\) some label in every large cube of side \(N\) has
\[
                      \|\mu_p\|_\infty\le
                       \frac{C}{\log\log(3+N)} .                   \tag{RQ5}
\]
The conclusion holds for signed transports supported at distances at most \(J\) with \(\sum_{x,y}|T_{pq}(x,y)|\le B\) on each neighboring pair, taking \(K=\max(1,JB)\). No domination of individual entries by the endpoint masses is required.

For the signed assertion take real parts first if the coefficients are complex. The positive path construction in [RT4](regular_stationary.md) realizes each neighboring transfer by a probability coupling with expected path length at most its absolute total variation, hence expected distance at most \(JB\). This also explains why imposing a uniform total variation bound is distinct from arbitrary signed transport. Compared with [LC and LC4](localdual_lift.md), the new features are the finite rate and the distributional jump condition.

### A monotone concentration functional

For a vertex probability \(\mu\), a scale \(r\ge1\) and \(\delta=\epsilon/8\) put
\[
    E_r(\mu)=\sup_{\mathcal P}
                   \sum_{D\in\mathcal P}(\mu(D)-\delta)_+,
\]
where \(\mathcal P\) ranges over finite pairwise disjoint families of sets of diameter at most \(r\). This is nondecreasing in \(r\), between zero and one. One may omit sets of mass at most \(\delta\).

Here is the useful consequence of a short increase in this functional. Let \(T\ge 10r\) and \(D\) be any set of diameter at most \(4T\) and mass at least \(\epsilon/2\). If
\[
                      E_{8T}(\mu)-E_r(\mu)<\epsilon/40 ,
\]
there is a subset of \(D\) of diameter at most \(r\) and mass at least \(\mu(D)-\epsilon/30\). Indeed in a family within \(\epsilon/200\) of the supremum for \(E_r\) retain only the sets of mass above \(\delta\). Merge all the sets meeting \(D\), together with \(D\), into one set of diameter at most \(4T+2r\). If none met it the gain is at least \(\epsilon/2-\delta\). If two or more did the gain is at least \(\delta\). Both are impossible. With exactly one set meeting \(D\) the gain equals the mass missed inside \(D\), at most \(\epsilon/40+\epsilon/200<\epsilon/30\), as required.

### A good scale would yield a forbidden near-section

Fix \(r\ge1\), and put \(J_0=\lceil1000 K/\epsilon\rceil\). For a chosen integer \(l\ge1\) take
\[
                        T=100(r+d l J_0).
\]
Suppose a label cube of side \(l\) has
\[
                    E_{8T}(\mu_q)-E_r(\mu_q)<\epsilon/40
                       \quad\text{for every label }q.
                                                                    \tag{RQ6}
\]
Choose a label \(p\) there and an atom at \(y_0\) of mass at least \(\epsilon\). For each \(q\), by composing neighboring transports of expected cost at most \(2K\) along a shortest path, at most \(\epsilon/100\) of this atom escapes \(B_{T/2}(y_0)\). Here the estimate follows by Markov's inequality at distance \(T/2\), since the path uses at most \(dl\) edges. Set \(D=B_{2T}(y_0)\). Each \(\mu_q(D)\) is at least \(99\epsilon/100\). The concentration consequence gives a set \(F_q\subset D\) of diameter at most \(r\) missing at most \(\epsilon/30\) of this mass. In particular \(F_q\) meets \(B_{T/2}(y_0)\), so it is contained in \(B_T(y_0)\).

For neighboring \(q,q'\), probability from \(F_q\) that travels farther than \(J_0\) is at most \(\epsilon/500\). The rest lies inside \(D\), and its mass exceeds \(\epsilon/30\), so some of it must enter \(F_{q'}\). Select a point \(y_q\) in each \(F_q\). Then
\[
 d_Y(y_q,y_{q'})\le 2r+J_0,\qquad
  \#\{q:y_q=y\}\le 2C_* |B_Y(y,r)|/\epsilon .
\]
The second inequality follows by summing the masses of the sets \(F_q\) lying inside the common ball. By RQ1 choose an integer \(l=l(r)\) exceeding the resulting polynomial bound, so that (RQ6) on such a cube is impossible. The choice satisfies
\[
                    l(r)\le C_4(2+r+K+C_*+\epsilon^{-1})^{C_5}.
\]

### Iteration with control of the spatial box

The absence of (RQ6) alone gives a label where the functional increases. The increase propagates to every point of the same cube by allowing a modestly larger scale. To see this, transport between two labels at distance at most \(dl\) using the preceding paths. Choose any disjoint family of diameter at most \(8T\) at the starting label. Its sets enlarged by \(T\) may overlap. To retain disjointness, one needs an argument beyond enlarging each set separately. We give a finite transport bound that is sufficient here.

In a near-maximizing family ignore the sets of mass \(\le\delta\), leaving at most \(1/\delta\) sets. Merge their \(T\)-neighborhoods according to connected components of the intersection graph. The resulting sets are disjoint and have diameter at most \(10T/\delta\) by chaining. The total loss of mass from the original sets to the outside of their respective unions is at most \(2Kdl/T\le\epsilon/500\), in fact at most \(\epsilon/50000\) by the choice of \(T\). Each merge only decreases the number of penalties subtracted. Passing to the supremum shows that for any two labels \(q,q'\) in the cube,
\[
                    E_{10T/\delta}(\mu_{q'})
                         \ge E_{8T}(\mu_q)-\epsilon/500.           \tag{RQ7}
\]

Start at \(r_0=1\) and put \(r_{i+1}=\lceil10T(r_i)/\delta\rceil\), using \(l(r_i)\) in \(T\). If the original side \(N\) exceeds all \(l(r_i)\) through step \(i\), every label lies in some such subcube at each step. In that subcube there is a \(q\) failing (RQ6), so (RQ7) and the minimum of \(E_{r_i}\) over the original box give
\[
        \min_{q'} E_{r_{i+1}}(\mu_{q'})
                   \ge \min_q E_{r_i}(\mu_q)+\epsilon/50 .
\]
This cannot persist for more than \(50/\epsilon\) steps. Thus \(N\) is bounded by the maximum of \(l(r_i)\) over at most \(2+50/\epsilon\) iterations, each increasing the scale by at most a fixed polynomial in \(2+r_i+K+C_*+\epsilon^{-1}\). Taking one logarithm proves (RQ4) after increasing the constants. For (RQ5), if \(\epsilon^{-1}\ge\log\log(3+N)\) the desired inequality already holds. Otherwise a second logarithm in (RQ4) bounds \(\log\log(2+N)\) by \(A_0/\epsilon+o(\log\log(2+N))\) for fixed \(K,C_*\). This proves the theorem. \(\square\)

## 3. Consequences

For an angular unitary dual on the above targets, take \(\mu_p(y)=|v_p(y)|^2\) as in [LC3](localdual_lift.md). The local unitary operators give the two-sided neighborhood inequalities of LC1. They imply positive couplings supported at bounded distance. For a direct proof, solve the finite bipartite flow problem for the first \(k\) source vertices and their finite neighbor union, with column capacities the target masses. All finite cut inequalities hold by LC1, so the flows saturate those rows. Take pointwise subsequential limits. The finite neighbor counts preserve all row equalities and the column upper bounds. Equality of total masses forces each column to have equality. Thus (RQ5) gives
\[
                 \min_{p\in K_N}\|v_p\|_\infty
                         \le C(\log\log(3+N))^{-1/2} .
\]
Here \(v_p\) denotes the lifted Fourier character in counting coordinates. The same bound holds for the norms over individual site blocks if those blocks have uniformly bounded dimensions. A unitary dual with additional directions of unbounded site multiplicity need not have a uniform occupancy constant \(C_*\).

For signed incidences in [NI](nil_incidence.md), uniformly bounded total variation between neighboring labels and a bounded overlap again give (RQ5). More precisely, a fixed positive lower atom bound on a label box of side \(N\), with the other constants fixed, forces \(\max_{p\sim q} \sum |T_{pq}|\ge c_\epsilon N^{\alpha_\epsilon}\) on that box for all sufficiently large \(N\). The assertion follows by solving (RQ4) for \(K\). The allowed exponential entry bound of NI can still be much larger. No unconditional exclusion of that regime is asserted.
