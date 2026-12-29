# A fixed planar support with unbounded possible minimum smooth dimension

The microscopic dimension in this section is Euclidean placement dimension with a prescribed positive minimum spacing and a finite jump bound. The target dimension is that of a closed connected unweighted smooth realization of the complete low spectral band and all positive-gap words at one fixed time. We write \(s\) for the number of independent Jacobi coordinates observed. In the product examples below this is their maximum differential rank.

**Theorem P.** For the product of \(s\) affine beta interval records of [Theorem F](intrinsic_finite.md), with at least the first polynomial in each coordinate observed, the minimum Euclidean dimension is **exactly \(s+1\)**. This holds at arbitrary fixed positive time and spacing, also for larger complete finite bands. The general uniform graph-ball envelope \(O(R^s L(R))\), with \(L\ge1\) finite nondecreasing, is attainable exactly when \(\sum_{j\ge0}1/L(2^j)<\infty\). In the doubling case the two-sided order is attainable uniformly. The lower bounds are [Theorem J](intrinsic_jacobi.md).

**Theorem P2 (same microscopic support).** Fix \(s\ge1,\ n\ge s+1\), elementary spacing \(a>0\), and \(\tau>0\). There is one support on the **entire** \(a\mathbb Z^n\), containing all nearest-neighbor pairs and of bounded Euclidean jump range, with the following property. For each finite \(K\ge4\) there is a common probability mass on the sites, one observed \(s\)-tuple \(Y_i\), a complete cutoff \(\lambda>0\), and a norm-continuous family of reversible positive semidefinite stochastic matrices \(P_z\) on this support, \(z\in[3,K]^s\).

* The complete band through multiplier \(e^{-\tau\lambda}\) is exactly \(\langle1,Y_1,\ldots,Y_s\rangle\). The restricted step, all measured instantaneous tensors, and all words through order three are independent of \(z\).
* If all \(z_i\) are integers, the possible smooth dimensions of the entire positive-gap record are precisely
\[
                             D\ge \sum_{i=1}^s z_i.                \tag{1}
\]
If any \(z_i\) is nonintegral, there is no such smooth realization in any dimension.
* On a prescribed countable subset of this parameter box the matrices can even be chosen unitarily equivalent by unitaries fixing every band function. Thus, within one weighted lattice at each fixed \(K\), arbitrarily small norm changes can destroy existence while preserving these data.

In particular a single unweighted planar jump support realizes rank-one records with every integer minimum smooth dimension \(D\ge3\), including four. The separation, support and jump bound do not depend on the upper end \(K\). The common mass, microscopic probe values and time multiplier can depend on \(K\). A uniform marked family for unbounded \(z\) would in fact contradict boundedness of a fixed \(Y\), because its compression has norm \(\sqrt{z+1}\).

## A common spatial construction

We give the needed extension of the [Euclidean hierarchy D](duality_max.md) and [growth construction GE](growth_max_envelopes.md). It allows the real Jacobi conditional variables of D to be used on the more general head graphs of GE. The same hierarchy will give a fixed jump support in Theorem P2.

Use an infinite connected graph \(X\) of maximum degree \(\Delta<\infty\) and root \(o\), with maps \(F_u:X\to X\) for \(u\in\mathbb N_0^s\), satisfying
\[
 F_0(x)=x,\quad d_X(F_u(x),F_v(x))\le d_0
                       \quad(\|u-v\|_\infty\le1),\qquad
             \sup_y\#\{u:y\in F_u(X)\}<\infty.                  \tag{2}
\]
Here \(d_0\ge1\) is a fixed integer. For the Euclidean statement take \(X=\mathbb Z^n\) with sup-neighbor edges and the maps of D, Lemma D1, **before** its level-one split. These have \(d_0=3\), and the base partitions for each type are singletons or dyadic cells nested across levels. Image locations need not distinguish those cells. For the envelope statement use the bit and gate graph and maps of GE, Lemmas GE1–GE2, with \(d_0=s(s+1)\). They have the stated uniform ball orders in the doubling case. For other \(L\) satisfying the summability test use the smaller doubling envelope from GE §6.

Choose \(t>0\) sufficiently small and set
\[
 b=t^2/\Delta,\qquad \delta=t^{4d_0+2},\qquad
 \mu(x)=c_b b^{d_X(o,x)},\qquad
 p_u=Z^{-1}\delta^{\|u\|_\infty}.
\]
Both normalizing sums converge. At each location \(y\) put a head of mass \(p_0\mu(y)\), of type zero. Each type of level \(j=\|u\|_\infty\ge2\) has total mass \(p_u (F_u)_*\mu(y)\) at each \(y\in F_u(X)\). In the Euclidean construction keep one cluster of mass \(p_u\mu(C)\) for **each original dyadic base cube** \(C\), even when distinct cubes have the same location \(y\). D1 bounds this multiplicity. In the general construction a single cluster per type at its image point suffices. The balancing argument uses only the total mass. At level one begin with one cluster per type per base \(x\), of mass \(p_u\mu(x)\), initially at \(x\).

We balance the total mass at each location to be exactly \(\mu(y)\). For all levels \(j\ge2\) route \(p_u\mu(x)\) along a fixed simple shortest path **from \(F_u(x)\) to \(x\)**, length at most \(d_0j\) by (2). The outgoing sum at \(y\) is bounded by
\[
 \frac{\mu(y)}{Z}\sum_{j\ge2}[(j+1)^s-j^s]\,
                 \delta^j (\Delta+1)^{d_0 j} b^{-d_0j}
                     =\frac{\mu(y)}{Z}\,O(t^{4d_0+4}).
\]
Each path visits a location at most once, and its base mass is at most \(b^{-d_0j}\mu(y)\) for the indicated bases. This bound is smaller than the mass \(\delta\mu(y)/Z\) of one reserved level-one type. Split that type at each base \(y\) according to outgoing flows, moving the corresponding pieces one edge each and leaving the positive remainder in place. The net change is exactly the deficit, by cancellation of internal path vertices. The long paths only compute the weights. The split positive pieces and their locations are independent of sufficiently small \(t\), since positivity of an outgoing sum means that some assigned path uses the edge.

The cluster law is denoted \(\pi\). Every location has at least one and uniformly boundedly many clusters by (2) and the level-one rule. Let \(J\) lift functions of locations to functions of clusters. Then \(E_*=JJ^*\) is conditional averaging by location, with head mass \(p_0\) there. For each nonempty unit face \(A\) of the type grid, including a singleton vertex, write \(p_A=\sum_{u\in A}p_u\). We need a positive semidefinite contraction \(E_A\) supported on its types, reversible for \(\pi\), which sends any function of the type to its average with weights \(p_u/p_A\) on \(A\).

On the Euclidean hierarchy take exactly the projection of D, averaging all clusters of the indicated types over their coarsest common base cells and retaining all finer pieces. The level-one split does not alter the mass at a base. The necessary proportions follow by addition. Its support is independent of \(t\), and the diameter of each group is bounded by a constant fixed by (2). In fact each finer cluster lies within \(d_0+2\) of the coarsest type's location, by choosing a common base and allowing the level-one moves.

For arbitrary (2) one can use a contraction without nested cells. In the probability space conditional on types in \(A\), first draw a base \(x\) with law \(\mu\) and independently a type \(u\) of law \(p_u/p_A\). Given these choose the corresponding cluster, including the splitting probabilities at level one. Let \(Q_A\) average cluster functions conditional on \(x\). Then \(E_A=Q_A^*Q_A\) on this normalized space, extended by zero elsewhere, has the required properties. Every pair coupled through a common base has locations at bounded distance by (2) and the bounded modifications at level one. At level one, \(F_u(x)\) was itself within \(d_0\) of \(x\), so \(3d_0+2\) is a sufficient common bound. In both cases put
\[
 E=3^{-s}\sum_A E_A+\operatorname{diag}(1-3^{-s}m(u)),
\]
where \(m(u)\le3^s\) counts incident faces. This is stochastic, positive semidefinite and reversible, as in D.

For a concrete mean motion on \(X\), choose a tree parent one step closer to \(o\) for each nonroot vertex. The sum of child-to-parent mass ratios is at most \(\Delta b=t^2\). Move to the parent with probability \(p=(1+t)^{-2}\), to each child with probability \(pb\), and otherwise hold, omitting the parent step at the root. As in the [tree motion](intrinsic_common.md), the parent shift \(V\) vanishing at the root has norm at most \(t\). The matrix \(I-p(I-V)^*(I-V)+p\Pi_o\) is positive semidefinite with norm at most \(1-p(1-t)^2\le4t\) off constants, by the Rayleigh bound on functions vanishing at the root. Mix it with weight \(t\) of the averaging motion on **all** edges of \(X\), obtained by summing the two-site conditional projections with coefficient \(1/\Delta\) and adding unused diagonal holding. The resulting \(H_X\) has norm at most \(5t\) off constants, and positive entries on all neighbor pairs. On the clusters put
\[
 D=(1-3t)JH_XJ^*+t(I+E_*+E),\qquad B=D^N .
\]
Then \(D\) has norm at most \(8t\) off constants. For any fixed integer \(N\ge1\), entrywise
\[
       B\ge t^N I,\qquad B\ge t^N E_*,\qquad
                        B\ge 3^{-s}t^N E_A \quad\text{for every }A. \tag{3}
\]
The motion has bounded location displacement, uniform for fixed \(N\), and joins all clusters at the same or neighboring locations. Its support is independent of sufficiently small \(t\).

## The arbitrary-time upper bound

For a product of beta intervals the heat input of D is valid. Each factor has a strictly positive continuous kernel at every positive time and an absolutely uniformly summable expansion with coefficients bounded by \(e^{-\tau E_j}\|e_j\|_\infty^2\), by the last section of [Theorem I](intrinsic_scalar.md). The proof there applies to affine changes and common positive energy rescalings by scaling time. Products preserve these properties, uniformly on any compact positive time interval. The coordinate polynomial multi-index is its own label. Multiplication by a retained polynomial moves it by at most the degree of that polynomial on each axis, by orthogonality in both orders.

Use the real conditional construction of D §§5–6, with the preceding cluster motion, and take \(N\) so large that \((8t)^N\) is below the smallest required cutoff multiplier. In its constants (6)–(8) replace \(4^N\) by \(t^{-N}\). The face factor \(p_A/\min_{u\in A}p_u\le 2^s/\delta\) remains valid because the levels on a face differ by at most one. For a profile \(\alpha(u)=w(u)/\sqrt{p_u}\) supported on \(A\), the matrix \(W=p_A M_\alpha E_A M_\alpha\) is a positive semidefinite contraction even in the nonnested construction. Indeed \(p_A Q_A(\alpha^2)=1\), so conditional Cauchy–Schwarz gives \(p_A\|Q_A(\alpha f)\|^2\le\|f\|^2\). Its entrywise domination follows from (3). Its action on other profiles is exactly as in D (13), because these profiles are functions of type. Thus no later step of the conditional cubature, positivity or cutoff proof requires \(E_A\) to be a projection. The head projection stays unchanged.

In Euclidean space use the finite duplication and block assignment of D §6 to fill all of \(a\mathbb Z^n\). On the other head graphs the number of sites per location is uniformly bounded and every pair at the same or neighboring locations communicates. Thus support balls are bounded above and below by head balls at fixed rescalings of radius, up to fixed multiplicative constants and small radii. This proves the upper claims of Theorem P. No conclusion concerning a Euclidean placement follows from a growth envelope alone.

## A direct common construction for varying smooth dimensions

For Theorem P2 use the symmetric normalized intervals of [Theorem U](intrinsic_common.md) in product. A coordinate has variance one, support \([-\sqrt{z_i+1},\sqrt{z_i+1}]\), and energies \(\lambda(j+j(j-1)/z_i)\). For a multi-index \(l\in\mathbb N_0^s\) put
\[
 b_l(z)=\eta^{\sum_i [l_i+l_i(l_i-1)/z_i]},\qquad
          N=4d_0+4,\quad \eta=(9t)^N,\quad \lambda=-\tau^{-1}\log\eta .
\]
Then \(b_l\le\eta^{|l|_1}\). The only positive modes retained through \(\lambda\) are the \(s\) unit indices. All scalar multiplication matrices have zero diagonal, with the only nonzero entries between degrees differing by one. Their coefficients are continuous in \(z_i\) and bounded by \(\sqrt{K+1}\). We take \(t\) sufficiently small below, keeping \(N\) fixed.

### Profiles independent of the range of parameters

Set \(w_*=(\sqrt{p_u})_u\). Use \(w_l=w_*\) for \(1\le |l|_1\le2\). For the higher modes use the nonnegative unit vector
\[
  w_l=\bigotimes_{j=1}^s
      \sigma((l_j-3)_+/2),\qquad
  \sigma(x)=\cos(\pi\{x\}/2)e_{\lfloor x\rfloor}
                    +\sin(\pi\{x\}/2)e_{\lfloor x\rfloor+1},
\]
where the basis vectors in this formula are type vectors and \(\{x\}\) is fractional part. Write \(\alpha_l(u)=w_l(u)/\sqrt{p_u}\) and call a mode active where this is positive. At each type at most \(D_*=2\cdot 6^s\) modes are active. Indeed if \(u_j=0\) then any high active \(l_j\) is at most four, and if \(u_j>0\) there are at most three choices for \(l_j\). The remaining low modes number at most \(3^s\).

Adjacent nonconstant multi-indices have profile overlap at least \(1/\sqrt2\), for sufficiently small \(t\). In the high regime just one factor changes by an angle at most \(\pi/4\). At the transition from degree two to three the latter vector is the pure head, and \(\sqrt{p_0}\ge1/\sqrt2\). For any adjacent pair put \(\omega_{lm}=\langle w_l,w_m\rangle^{-1}\). Choose
\[
 W_l=\begin{cases}
    B& |l|_1=1,\\
    E_*& |l|_1=2,\\
    p_A M_{\alpha_l}E_A M_{\alpha_l}& |l|_1\ge3,\quad A=\operatorname{supp} w_l .
 \end{cases}
\]
The high support is the vertex set of a face. The \(W_l\) are positive contractions, with \(W_l\alpha_l=\alpha_l\), and for adjacent modes \(W_m\alpha_l=\omega_{lm}^{-1}\alpha_m\). In the degree-two output case the incoming vector is constant or supported on heads, using exactly the head balance. For degree one the input of degree two is constant. Entrywise
\[
               0\le W_l\le 6^s t^{-N}\delta^{-1} B.             \tag{4}
\]
For the Euclidean hierarchy the \(W_l\) of degree at least two are orthogonal projections of infinite rank because they project onto one line per each of infinitely many disjoint averaging groups.

### Fixed local law for the measured tuple

Let \(X_i\) denote the measured continuum coordinates and \(\phi_l\) the orthonormal product polynomials. At a cluster prescribe the desired local marked entries among active modes by
\[
        T_{i,lm}=\omega_{lm}\langle\phi_l,X_i\phi_m\rangle
\]
for adjacent indices and zero otherwise. All entries are bounded by \(\sqrt{2(K+1)}\). For two observed indices these entries vanish. For an observed index and a hidden one the coefficient is the original triple because the profiles have overlap one.

Take independent real \(\zeta_i\) of values \(0,\sqrt2,-\sqrt2\) with probabilities \(1/2,1/4,1/4\), and an independent Bernoulli event \(A\) of probability \(M^{-2}\), with \(M>1\) to be chosen only in terms of \(K,s\). Set \(Y_i=M{\bf1}_A\zeta_i\). The \(Y_i\) are centered orthonormal with all third moments zero. For \(i\le j\) put \(Q_{ij}=Y_iY_j-\delta_{ij}\). The covariance \(G\) of this column \(Q\) has diagonal-index block \(M^2 I+(M^2-1){\bf1}{\bf1}^t\) and off-diagonal-index block \(M^2 I\), with zero cross block, by independence of the \(\zeta_i\) and their fourth moments equal to two. In particular \(G\ge M^2 I\).

The active hidden indices are those of degree at least two. Use the matrix \(\Gamma_{l,ij}=T_{i,e_j\, l}\) on hidden \(l\) and unordered pairs \(i\le j\). The entries are symmetric in \(i,j\) by the overlap observation. Put \(U=\Gamma G^{-1}Q\) for this local column only. It is centered and orthogonal to the \(Y_i\), with \(\mathbb E[U Q^t]=\Gamma\) and covariance \(C=\Gamma G^{-1}\Gamma^t\). Write \(T_i\) for the hidden-hidden part of \(T_{i,lm}\). With independent fair signs \(\xi\), one per hidden index, take the hidden labels
\[
        A_{\rm hid}=U+ M{\bf1}_A
              \left(I-C+M^{-1}\sum_i\zeta_i T_i\right)^{1/2}\xi,
                     \qquad A_{e_i}=Y_i .
\]
Since all matrices have bounded size and bounded entries depending only on \(s,K\), \(M\) can be chosen uniformly so that \(\|C\|\le1/4\) and \(M^{-1}\|\sum_i\zeta_i T_i\|\le1/4\) at every cluster and parameter. Every label is then bounded by a common finite \(C_{s,K}\) independent of \(t\), since \(Q=O_s(M^2)\).

The active labels are centered orthonormal. The conditional noise has mean zero given all \(Y_i,\zeta_i,A\), and unconditional covariance \(I-C\). Its covariance weighted by \(Y_i\) is \(T_i\) since \(\mathbb E\zeta_i\zeta_j=\delta_{ij}\). The contribution \(\mathbb E(Y_i U U^t)\) is zero by joint sign reversal. Together with the defining identity for \(\Gamma\), this gives
\[
                    \mathbb E(Y_i A_l A_m)=T_{i,lm}.             \tag{5}
\]
All these expectations refer to the finite law at a cluster. In particular the law of the underlying outcomes, including the auxiliary signs, does not vary with \(z\).

### The transition and its spectrum

Add an independent fair sign \(Z'\). If a nonempty countable set of parameters is specified, partition the clusters into infinite classes indexed by the pairs \((z',l)\) of such parameters and indices of degree at least two, and put \(b_*=b_l(z')\) on that class. Otherwise put \(b_*=0\). The channel is fixed over the whole box. For conditional coefficients against \(1,A_l,Z'\), respectively, put
\[
               P_z f=B f_0+\sum_{l\ne0} b_l(z) A_l W_l f_l
                                      + Z'b_* f_{Z'} .           \tag{6}
\]
Absent coefficients are zero. Orthogonality and positivity of the blocks give a positive semidefinite reversible operator fixing \(1\). For each matrix entry divided by the conditional mass at its destination, the absolute correction to \(B\) is bounded by \(B\) times
\[
       s C_{s,K}^2\eta+
         D_* C_{s,K}^2 6^s \eta^2 t^{-N}\delta^{-1}
                   +\eta^2 t^{-N}.
\]
Here the observed \(W_l=B\), and (3) and (4) handle the other entries. The bound tends to zero with \(t\) because \(N>4d_0+2\). Choose a single \(t>0\) making it less than one. This proves stochasticity and the common positive support. The mean block on the orthogonal complement of constants has norm at most \((8t)^N<\eta\). The observed blocks have one top eigenvalue \(\eta\) each and smaller remaining norm. All hidden blocks have norm at most \(\eta^2\).

Define the global isometry \(\mathscr U1=1,\ \mathscr U\phi_l=\alpha_l A_l\). Its step intertwining is immediate from \(W_l\alpha_l=\alpha_l\). In each marked product the mean is \(\delta_{l,e_i}\), with \(\alpha_{e_i}=1\), and the \(Z'\) coefficient is zero. Equation (5) and the overlap identity give
\[
               P_z M_{Y_i}\mathscr U=\mathscr U K M_{X_i}.
\]
This proves all positive-gap words. In particular the sign symmetries and common first rate give the same data through three factors, while the fourth statistic of [Theorem U](intrinsic_common.md) separates each coordinate parameter. In the Euclidean hierarchy the hidden projections of infinite rank supply only the eigenvalues \(b_l(z)\) and zero on their respective blocks. The extra sign channel supplies every listed rate in advance with infinite multiplicity. The unused orthogonal directions include an infinite-dimensional kernel. Matching the hidden orthonormal eigenbases and fixing the common mean and observed blocks gives the claimed unitary equivalence for the designated countable set.

To prove norm continuity, note that even a low label can share a cluster with arbitrarily high modes. All single-coordinate coefficients \(c_j(z_i)\) have bounded continuous dependence uniformly in \(j\) on \([3,K]\), as their explicit squared formula for \(j\ge1\) is
\[
     c_j(z_i)^2=(z_i+1)\frac{(j+1)(j+z_i-1)}
                                      {(2j+z_i-1)(2j+z_i+1)} .
\]
They converge uniformly to \((z_i+1)/4\) in square. The local square roots above have spectra in a fixed positive compact interval; their uniform continuity follows by uniform polynomial approximation. Thus all local label changes are uniformly small in the cluster, including on the low channels. The norm of the tail of (6) beyond degree \(q\) is at most \(\eta^{q+1}\). This proves norm continuity.

The number of conditional outcomes per cluster is bounded solely in terms of \(s\), and the number of clusters per lattice location solely by \(s,n\). Duplicate and split masses of the conditional atoms in a fixed way to fill exactly \(m^n\) sites per location, for a common integer \(m\) independent of \(K\), as in D §6. This leaves the local identities and positivity unchanged. The resulting assignment to \(a(my+\{0,\ldots,m-1\}^n)\) has all nearest-neighbor pairs and a finite jump bound depending only on \(a,s,n\). This proves the common support assertions.

## Why the least smooth dimension adds

On any smooth competitor the positive-gap isometry into its reached subspace intertwines the actual observed multipliers by heat injectivity. Hence all polynomial identities of the product record, and all their Laplacians, hold on the corresponding smooth probes \(f_i\). In particular
\[
 |\nabla f_i|^2=\lambda(z_i+1-f_i^2)/z_i,\qquad
          \langle\nabla f_i,\nabla f_j\rangle=0\quad(i\ne j).
\]
The joint law has full support on the product of the intervals, so every corner is attained. At a corner all gradients vanish. By the scalar Hessian calculation in Theorem I, the Hessian endomorphism \(S_i\) is a nonzero scalar times an orthogonal projection of rank \(z_i\), forcing integrality. The mixed identity differentiated twice gives \(S_i S_j+S_j S_i=0\). For orthogonal projections this implies mutually orthogonal images, by testing on the image of one projection. Therefore \(D\ge\sum_i z_i\). For integral parameters the product of the individual minimal models from Theorem B has precisely the common complete cutoff and all the required words. Adding a sufficiently small flat torus gives any larger dimension. This proves (1).

The same corner calculation for arbitrary asymmetric beta coordinates gives \(D\ge\sum_i\max(k_{i,-},k_{i,+})\) and all endpoint codimensions integral. The one-dimensional bundle obstruction can be stronger than its individual rank bound. Equality of the summed bound is asserted here for the symmetric family with \(z_i\ge3\).

## The joint dimension test needs only two fourth forms

**Proposition P3.** Among smooth targets of the band in Theorem P2, the dimension and existence conclusions (1), and the entire smooth word law, are already forced by the two homogeneous fourth forms
\[
                  v\longmapsto C_4^v(n),\qquad n=1,2
\]
on the nonconstant band, measured at all equal gaps \(n\tau\). The four insertions here are the same scalar \(v\). It suffices to check the coordinate basis and its pairwise sums and differences. The basis in a comparison is transported by one band isometry. Neither an ordered mixed fourth tensor nor any instantaneous products are required. For any single positive middle gap there is a rival of dimension \(2s\) reproducing the full ordered fourth words with that middle gap and arbitrary outer gaps, as well as all lower words.

**Intrinsic axes, including equal parameters.** Put \(a_1=e^{-2\tau\lambda}\). In the product model, with \(v=\sum_i v_i X_i\), the first measured quartic gives
\[
  (1+2a_1)\|v\|^4-\eta^{-2}C_4^v(1)
     =\sum_i\left[2a_1-\frac{2z_i}{z_i+3}
                      \exp(-\tau\lambda(2+2/z_i))\right] v_i^4.
\]
Indeed the centered square consists of the separate centered coordinate squares and the mixed products \(2v_i v_j X_i X_j\), orthogonal across these terms. Every displayed weight is strictly positive and strictly decreasing with \(z_i>0\). Polarize the left-hand side into a symmetric tensor \(D_4\). For any nonzero \(u\), the kernel of the positive form \(D_4(u,u,\cdot,\cdot)\) has dimension equal to the number of zero coordinates of \(u\). Thus the unit vectors attaining kernel dimension \(s-1\) are exactly the signed axes. This recovers all the lines from the first quartic alone, even with repeated weights. Evaluating there recovers the individual parameters within the family. The second quartic forces the conclusion against arbitrary smooth competitors.

**Proof.** On a smooth competitor let \(f_i\) be the orthonormal transported axes. The two scalar statistics on each \(f_i\) force the symmetric quadratic gradient identity by [Theorem F](intrinsic_finite.md), and
\[
          H(f_i^2-1)=E_i(f_i^2-1),\qquad
                 E_i=\lambda(2+2/z_i)>2\lambda,\qquad H=\Delta .
\]
For \(i\ne j\) put \(u=f_i f_j\), \(d=\|u\|^2-1\), \(a_1=e^{-2\tau\lambda}\), \(b=e^{-\tau E_j}<a_1\), \(K_0=e^{-\tau H}\). Self-adjointness gives
\[
             \langle f_i^2,K_0^n f_j^2\rangle=1+d b^n .
\]
For \(v=f_i\pm f_j\) the heat factors at the outer gaps are common because \(v\) is in the same eigenspace. Add the two fourth equations, expand \((f_i\pm f_j)^2=f_i^2+f_j^2\pm2u\), and subtract the individual equations. In the product model \(d=0\) and \(u\) has energy \(2\lambda\). Thus on the competitor
\[
      V_n=\langle u,K_0^n u\rangle=a_1^n-\tfrac12 d b^n,\qquad n=1,2 .
\]
By Cauchy–Schwarz,
\[
  0\le(1+d)V_2-V_1^2
     =d(a_1^2+a_1 b-b^2/2)-3d^2 b^2/4 .
\]
Hence \(d\ge0\). Integration by parts gives
\[
     4\int f_i f_j\langle df_i,df_j\rangle
            =\langle f_i^2,H f_j^2\rangle=E_j d,
     \qquad
     \langle u,H u\rangle=2\lambda(1+d)-E_j d/2 .
\]
If \(d>0\), Jensen's inequality in the normalized spectral law of \(u\) gives
\[
           V_1\ge(1+d)\exp[-\tau\langle u,H u\rangle/(1+d)]
                           > a_1,
\]
contradicting the measured equation. Thus \(d=0\). Equality in Cauchy–Schwarz gives \(K_0u=a_1 u\), so the product rule forces \(\langle df_i,df_j\rangle=0\) pointwise.

The individual and mixed equations imply that the Laplacian on any polynomial of the tuple is the sum of the scalar polynomial operators. In particular each product of individual orthogonal polynomials is an eigenfunction with the sum of its scalar energies. Its integral vanishes unless all degrees are zero. Expanding arbitrary polynomials therefore gives the product law and determines every finite stationary word as in Theorem F. The corner and dimension arguments apply without change.

Finally, for just one prescribed middle gap, use the product of the \(s\) surfaces in [Proposition F2](intrinsic_finite.md), one for each \(z_i\), at the same \(\lambda\). It has precisely the required cutoff. Each ordered fourth term using multiple independent factors reduces to lower words within those factors, while terms using a single factor agree by F2. The product rival thus gives dimension \(2s\). In particular the second gap excludes these rivals even when the two forms use only repeated insertions of the same chosen linear combination.
