# Intermediate growth and remote obstructions at one clock

A single strictly positive smooth symmetric kernel on the **circle**, observed through four strictly positive analytic likelihoods, can require any prescribed stretched-exponential jump growth. This separates zero exponential growth rate from polynomial placement. The lower test for directed models uses stationary concentration. It needs no tail assumption in a reversible model.

The strongest examples are in **Theorem CC, Section 8**. Both are nonlocal Markov semigroups at all positive times. The second has analytic kernels, a realization with linear ball growth at each fixed site and linear stationary covering count in log accuracy, yet every concentrated directed realization needs exponentially large balls somewhere. Both lower proofs use just one clock. The simpler construction in Sections 1–4 only specifies one kernel. **Theorem CS, Section 5** gives the positive upper construction for sparse orthonormal bases without a regularity requirement on those bases. None of these examples is asserted for the ordinary Laplace–Beltrami heat generator.

## 1. Precise statement

Fix \(0<\alpha<1\). For a countable Markov model let \(V(R)\) be the supremal number of sites within \(R\) jumps of a starting site, using support edges in either direction. Write \(N_\pi(\epsilon)\) for the least number of sites capturing stationary mass \(1-\epsilon\). Use the full stationary word table at one tick, with arbitrary lengths, and include the blank by summation. The fixed readout on normalized Haar measure of the circle is
\[
          \frac{1+\delta\cos\theta}{4},\quad
          \frac{1-\delta\cos\theta}{4},\quad
          \frac{1+\delta\sin\theta}{4},\quad
          \frac{1-\delta\sin\theta}{4},\qquad 0<\delta<1.
\]

**Theorem CG.** There is a real symmetric stochastic kernel \(K\) on this circle with the following properties.

1. \(K\) is positive and injective as an \(L^2\) operator. Both \(K\) and \(K^{1/2}\) have strictly positive \(C^\infty\) densities.
2. There is a stationary irreducible aperiodic directed realization with strictly positive site likelihoods, bounded degree,
\[
          V(R)\le \exp(C(1+R)^\alpha),\qquad
          \log N_\pi(e^{-u})\le C(1+u)^\alpha .                           \tag{CG1}
\]
3. Every stationary directed model with \(\log N_\pi(e^{-u})=o(u)\) satisfies
\[
                  V(R)\ge \exp(cR^\alpha)\quad(R\ge R_0).                 \tag{CG2}
\]
The same lower bound holds without concentration for every reversible model. Other tail-free sufficient hypotheses are specified below.

Thus the least possible asymptotic order of \(\log V(R)\) in the concentrated directed class is \(R^\alpha\). In particular a bounded-degree support with \(\lim R^{-1}\log V(R)=0\) is possible, while every finite-dimensional separated Euclidean placement with bounded jumps fails in that class. The example does not resolve whether a sufficiently heavy-tailed directed realization can evade its growth obstruction.

## 2. A ray with sparse extra edges

Construct a graph \(G\) on the nonnegative integers with the ordinary nearest-neighbor edges and a matching whose endpoints are pairwise at least six integer places apart. Leave 0 and 1 unmatched. Write \(\rho(j)\) for distance to 0 in \(G\). We need
\[
 \begin{split}
 e^{cR^\alpha}\le |B_G(0,R)|\le\sup_x|B_G(x,R)|
                         &\le e^{C(1+R)^\alpha},\\
             1+j&\le e^{C(1+\rho(j))^\alpha}.
 \end{split}                                                              \tag{CG3}
\]
The first lower bound is for large \(R\).

Begin with an auxiliary tree. Its spine is an infinite ray through \(b_1,b_2,\ldots\). Attach a complete binary tree of height \(j\) with root \(b_j\). Subdivide the spine edge from \(b_j\) to \(b_{j+1}\) and each binary-tree edge from depth \(j-1\) to depth \(j\) into
\[
                          \ell_j=\lceil j^{1/\alpha-1}\rceil
\]
unit edges. The same depth convention is used independently in every attached tree. Thus reaching depth \(j\) from a tree root and reaching \(b_{j+1}\) from \(b_1\) both cost \(\asymp j^{1/\alpha}\). The \(2^j\) leaves at \(b_j\) give the desired lower growth. For the upper bound, the portion of a path inside any one binary tree ascends and then descends, with either part possibly absent. Each length-\(R\) part of monotone depth meets at most \(C(1+R)^\alpha\) branching vertices, by the nondecreasing edge lengths. The number of possible branch choices in a single tree is thus at most \(\exp(C(1+R)^\alpha)\), up to polynomial factors accounting for the turn and positions inside edges. A ball meets at most \(2R+1\) additional spine roots. All polynomial factors are absorbed in the stated bound.

Traverse each attached finite tree in depth-first order, returning along each edge once, then advance to the next spine root. Each vertex occurs at most three times in this infinite walk. Replace each occurrence by a run of twelve consecutive integers, beginning at index 1. Link consecutive occurrences of the same vertex by matching position 9 in the earlier run to position 3 in the later run, with positions counted from 1. Add index 0 at the start. The spacing condition holds. Collapsing the runs to their corresponding vertices has bounded fibers of uniformly bounded graph diameter, sends every edge to a point or a tree edge, and reaches every tree edge. In particular tree paths lift at bounded multiplicative and additive cost. This proves the first line of (CG3). All indices through the traversal at \(b_j\) and the following spine segment are at most \(C2^j(1+j)^C\), and the distance of any index in that stage from 0 is at least \(c(j-1)^{1/\alpha}\). This proves the second line.

## 3. Fourier pairs and a local spectral code

Write \(e_j(\theta)=e^{ij\theta}\). In the positive Fourier modes, replace each matched pair of vectors by its normalized sum and difference, assigning the new vectors to the two old indices, in that order. Leave unmatched vectors unchanged. Denote the new vectors by \(h_j\) and take \(h_{-j}=\overline{h_j}\), \(h_0=1\). This is an orthonormal basis.

Let \(Z\) be multiplication by \(e_1\). On the nonnegative indices make an undirected graph \(G'\) of the nonzero entries of \(Z\) in this basis, retaining the edge from 0 to 1. Conjugation reflects the other half of the full support. Each edge of \(G'\) has \(G\)-length at most three, since its contributing frequencies differ by one and the basis changes only within matched pairs. All ordinary consecutive edges occur, since two consecutive frequencies cannot both be matched endpoints. Both entries of a matched pair also connect to the singleton immediately to the right of the earlier endpoint. Thus each \(G\)-edge has \(G'\)-length at most two. In particular \(G'\) has bounded degree and its rooted and uniform growth have the same order as (CG3).

Color the positive indices by finitely many colors so that any two distinct positive \(G'\)-neighbors of the same vertex have different colors. A greedy coloring of the square graph suffices. Assign distinct numbers \(b_c\in[1,3/2]\) to the colors. Define the eigenvalues of \(K\) by
\[
         \lambda_0=1,\qquad
         \lambda_j=\lambda_{-j}=\epsilon b_{c(j)}4^{-\rho(j)}
                         \quad(j\ge1).
\]
Choose the fixed \(\epsilon>0\) sufficiently small. In particular every set of positive neighbors of a vertex has distinct eigenvalues. All ratios \(\lambda_i/\lambda_j\) with \(i,j\ne0\) across support edges of \(Z\) lie in a fixed finite set \(F\) independent of \(\epsilon\), because the two distances differ by at most three.

Both kernels with eigenvalues \(\lambda_j\) and \(\sqrt{\lambda_j}\) are smooth. Indeed the frequencies in \(h_j\) are bounded by \(\exp(C(1+\rho(|j|))^\alpha)\) by (CG3), since a partner changes the distance by at most one. Every fixed derivative of either kernel series sums absolutely uniformly using the ball bound and exponential spectral decay in \(\rho\). The kernels are real by conjugation. The constant term is one and the sums of the sup norms of the remaining terms tend to zero as \(\epsilon\downarrow0\). Hence both kernels are strictly positive for a single sufficiently small \(\epsilon\), preserve the constant, and are symmetric and injective.

## 4. One-clock lower bound

Use just \(K\) and \(T=K Z K\) together with \(T^*=K Z^* K\). In the measured algebra these cost one or two ticks per factor, respectively, because \(e_1,e_{-1}\) are linear combinations of the fixed letters. On a hidden chain use \(P\), \(P D P\), \(P\overline D P\), where \(P\) is its step and \(D\) multiplies by the same combination of hidden likelihoods. Products of these factors use at most one observation per tick. When reversing a list, interchange the symbols \(T,T^*\) and conjugate coefficients. This realizes the continuum adjoint in all scalar word computations, without claiming a hidden adjoint.

Let \(L_K,R_K\) denote left and right multiplication by \(K\) on operators. The finite expression
\[
                 B=\prod_{b\in F\cup\{1/\lambda_1\}}
                                  (L_K-b R_K)\,T
\]
means application of the product of commuting linear maps to \(T\). Every entry is multiplied by the corresponding product of eigenvalue differences. All edges between nonzero indices disappear. The only edge to 0 is from \(-1\), which also disappears. The edge from 0 to 1 survives, by taking \(\epsilon\) small so that \(\lambda_1\notin F\cup\{1/\lambda_1\}\). Hence \(B\) is a nonzero multiple of \(|h_1\rangle\langle1|\). Normalizing \(B^*B\) gives the projector \(P_0=|1\rangle\langle1|\) as one fixed signed word combination.

Along any path from 0 in \(G'\) apply \(T\) or \(T^*\) to move from the current basis vector to the desired neighbor. After each factor apply a polynomial in \(K\) retaining just that output vector and normalizing its coefficient. This uses bounded degree by the local coloring. On a nonnegative path, use \(T\) when leaving 0, and neither factor at a positive vertex sends any mass to a negative vertex. The possibility of an unwanted output at 0 causes no collision because its eigenvalue is distinct. Thus the following operators are all word combinations with at most \(C(1+R)\) ticks per term:
\[
            W_j=|h_j\rangle\langle1|,\qquad j\in B_{G'}(0,R).
\]
Indeed apply the path operators after \(P_0\). Their coefficients need not be bounded uniformly in \(R\).

Write \(D_R=|B_{G'}(0,R)|\), \(m=\lceil C(1+R)\rceil\). The equalities \(W_i^*W_j=\delta_{ij}P_0\) imply that the scalar matrix of products of \(k\) such pairs between constants is the \(D_R^k\)-square identity, also after interchanging the row and column labels at alternate pairs. In a hidden model cut between the halves of every pair, retaining at the first cut a set of mass at least \(1-e^{-Ak}\). With the sites at all cuts specified, the scalar contribution is an outer product. Indeed each interval between consecutive cuts involves only row labels or only column labels by alternation, and the end intervals depend on a single label each. The retained matrix has rank at most
\[
                      N_\pi(e^{-Ak})V(2m)^{k-1}.
\]
The omitted operator norm is bounded by \(C_R^k e^{-Ak}\), by stationarity at the first cut, finite signed expansion, bounded entries of the marks and the matrix size. Choose \(A\) large at this fixed \(R\). The retained matrix has full rank for all sufficiently large \(k\). Taking \(k\)-th roots under concentration gives \(V(2m)\ge D_R\), hence (CG2).

### 4.1. A localized reachable vector suffices in place of stationary concentration

Denote by \(\mathcal Y\subset L^2(\pi)\) the closed span of the images of \(1\) under the hidden versions of all products in \(K,T,T^*\), including the identity. Write \(W_i^{\rm rev}\) for the hidden version of the formally reversed operator. In formulas below hidden interpretations of the other operators are implicit. For every \(v\in\mathcal Y\),
\[
           \langle1,W_i^{\rm rev} W_j v\rangle
                         =\delta_{ij}\langle1,v\rangle .                 \tag{CG4}
\]
Indeed on word columns this is exactly the known scalar identity. Pass to the closure by boundedness.

If \(\mathcal Y\) contains a finitely supported vector of nonzero mean, (CG4) shows that its images under the \(W_j\) span \(D_R\) dimensions while supported in at most \(|\operatorname{supp}v|V(m)\) sites. This proves (CG2) with no tail hypothesis. In particular it applies to a cyclic hidden model \(\mathcal Y=L^2(\pi)\).

More generally let \(\mathcal P\) be the closed span of adjoints of hidden products applied to \(1\). Equation (CG4) holds for all \(v\in\overline{\mathcal Y+\mathcal P^\perp}\), since both functionals vanish on \(\mathcal P^\perp\). This covers every reversible chain by \(\mathcal P=\mathcal Y\). It suffices also that \(\mathcal P\cap\mathcal Y^\perp\) be finite dimensional. In fact the space in the displayed closure is its orthogonal complement. Take a finite coordinate projection injective on \(\left(\mathcal P\cap\mathcal Y^\perp\right)+\mathbb C1\), which exists by finite dimensionality. The projected constant lies outside the projected intersection. Subtract its orthogonal projection onto the latter to obtain a finitely supported vector in the closure with nonzero mean. Reversing the hidden chain gives the corresponding alternative with the roles exchanged.

In all these statements one can replace finite support by \(\log N_{\pi_v}(e^{-u})=o(u)\) for the probability with weights
\(\pi_v(x)=|v(x)|^2\pi(x)/\|v\|_2^2\).
Indeed the alternating identity for \(k\) pairs with terminal \(v\) instead of \(1\) equals \(\langle1,v\rangle\) times the identity matrix by the same closure argument. Restrict \(v\) to a set of at most \(N_{\pi_v}(e^{-Ak})\) sites with \(L^2\) error at most \(\|v\|_2 e^{-Ak/2}\). The matrix error is at most \(C_R^k\) times that error by bounded operator norms. Begin counting cut sites at the end next to \(v\). There are at most \(N_{\pi_v}(e^{-Ak})V(m)\) possibilities at the nearest cut. Each further cut costs \(V(2m)\). This again proves (CG2) when these ball sizes are finite, and infinite sizes already imply the bound.

Thus any finite-dimensional directed placement escaping the lower bound would have to exclude **every** such localized nonzero-mean vector from both closures.

## 5. From a sparse basis to positive stationary words

The following upper criterion supplies the other half of CG. It can also be used to collapse the [four-port construction RP](realize.md) to an ordinary line or grid when localized cells are available. The sparse basis may consist of very irregular \(L^2\) functions. Only the dominating smoothing operator needs a regular eigenbasis.

Let the continuum transfer operators \(X_{s,i}\) on real \(L^2(\mu)\) include finitely many observed letters and a nonempty set of controls \(s\). Work on a compact probability space with full support. Assume the following.

* The kernels of \(X_{s,i}\) are continuous and bounded below by a common positive constant. The operator \(K_s=\sum_i X_{s,i}\) and its adjoint preserve 1. The vectors \(X_{s,i}^*1\) are independent of \(s\).
* There is a positive compact operator \(G\) with a real continuous orthonormal eigenbasis \(\phi_\ell\) containing \(1\), eigenvalues \(\lambda_\ell\) in nonincreasing order, and
\[
 \sum_\ell\sqrt{\lambda_\ell}(1+\|\phi_\ell\|_\infty)<\infty,\qquad
 |\langle u,X_{s,i}v\rangle|
         \le C\|G^{1/2}u\|\|G^{1/2}v\| .                                  \tag{CS1}
\]
* The full word law is \(\langle1,X_{s_1,i_1}\cdots X_{s_k,i_k}1\rangle\), where \(s_j\) is the gap preceding letter \(i_j\). The first control is arbitrary. If measurability of hidden kernels is wanted, assume weakly Borel dependence on the controls.

For example take \(X_{s,i}=K_{s-a}M_{f_i}K_a\) for ordinary heat over a compact positive interval with lower endpoint larger than \(a>0\). One may use \(G=K_{2\min(a,\inf S-a)}\). For one clock, the symmetric transfer \(X_i=K^{1/2}M_{f_i}K^{1/2}\) uses \(G=K\). The latter applies to Section 3.

Fix a common reducing subspace \(\mathcal H\) for the transfers containing \(1\), possibly the whole space. At stage \(j\), choose an orthogonal decomposition of \(\mathcal H\) into finite-dimensional cells, with uniformly bounded dimensions at that stage. A central cell contains \(1\). Use a connected undirected graph on the cells with maximum degree \(D_j\ge1\), allowing empty cells. A transfer between distinct cells must vanish unless they are adjacent. No bound on a matrix inside adjacent cells is imposed beyond (CS1). Let \(Q_j\) project onto the sum of the noncentral cells.

**Theorem CS.** Suppose \(Q_j\to0\) strongly and
\[
                D_j\|G^{1/2}Q_j\|_1\ \longrightarrow\ 0,                 \tag{CS2}
\]
where the subscript denotes the trace norm. For one sufficiently large fixed \(j\), an exact stationary directed model exists on the cell graph with finitely many slots per vertex, plus two renewal lanes attached to the center. Its stationary law has exponential tails in graph distance from the center. In particular a common polynomial ball growth bound on that graph gives polynomial jump growth, and a grid gives Euclidean placement in the same dimension.

When \(D_j\) is uniformly bounded, strong convergence suffices in (CS2) by finite-rank approximation in trace norm.

### 5.1. Positivity in an arbitrary central subspace

Add to the central cell a finite-dimensional portion of \(\mathcal H^\perp\), exhausting that complement strongly with \(j\). Denote the enlarged central projection by \(F_j\). Thus \(F_j\to I\) strongly. Ignore the unused part of \(\mathcal H^\perp\). Compressing all transfers to \(F_j+Q_j\) changes no word between constants because \(\mathcal H\) reduces the transfers.

We construct a finite probability grid and an isometry \(U_j\) from \(F_j L^2\) to the grid space with \(U_j1=1\). With grid weights \(w_r>0\), the matrices \(R_{s,i}=U_j F_j X_{s,i} F_j U_j^*\) will satisfy
\[
                  c w_l\le R_{s,i}(r,l)\le C' w_l                         \tag{CS3}
\]
uniformly at all sufficiently large stages. For this first choose a fixed finite spectral subspace \(E\) spanned by the first \(m\) eigenfunctions of \(G\), including \(1\). For large \(j\), the polar isometry \(W_j:E\to F_j E\) of \(F_j|_E\) tends to the inclusion in operator norm. It fixes 1 because \(F_j1=1\).

Choose a finite positive quadrature integrating all products of two eigenfunctions in \(E\), by finite-dimensional convexity. Represent \(W_j\phi_\ell\) by the evaluation of \(\phi_\ell\) on this grid. In \(F_j L^2\ominus F_j E\) use an orthonormal basis diagonalizing the compression of \(G\) there. Represent these basis vectors by separate independent uniform signs, adjoining the sign space to the grid. This gives the required isometry. The added subspace is contained in \(E^\perp\), since for \(v=F_j v\) one has \(\langle v,\phi\rangle=\langle v,F_j\phi\rangle\). Thus the sum of square roots of its compressed eigenvalues is at most \(\sum_{\ell>m}\sqrt{\lambda_\ell}\) by the minimax characterization, using indices starting at 1.

For a grid-represented orthonormal basis \(v_a\) of the central cell define its cost by
\[
             \sum_a \|U_j v_a\|_\infty\,\|G^{1/2}v_a\|.
\]
The first \(m\) vectors have cost at most \(1+\sum_\ell \sqrt{\lambda_\ell}\|\phi_\ell\|_\infty\) for large \(j\) at the fixed \(m\). The remaining vectors have cost bounded by the square-root tail just estimated. A block between any two groups of represented vectors contributes to the kernel before destination weights at most \(C\) times the product of the two costs by (CS1). Thus the terms touching the added sign space are uniformly small when \(m\) is large. The main grid block approximates the kernel with eigenfunction indices at most \(m\), uniformly in the controls for large \(j\), since \(W_j\) tends to inclusion and (CS1) bounds the operator norms. Those truncated kernels in turn approximate the true kernels uniformly as \(m\) grows by the absolute series estimate in (CS1). Equality of the continuous limit with the original kernel follows from full support. Choosing \(m\) and then \(j\) proves (CS3) and a uniform bound on the total cost.

In each noncentral cell \(C_x\), independently diagonalize the compression of \(G\). Represent that cell's orthonormal basis by independent signs on a common finite auxiliary probability space, reusing the same signs across cells. The cost of each such cell is
\[
 \operatorname{tr}\sqrt{\Pi_{C_x}G\Pi_{C_x}}
        =\|G^{1/2}\Pi_{C_x}\|_1\le\|G^{1/2}Q_j\|_1.
\]
As a result all blocks touching at least one noncentral cell have absolute entries before destination weights bounded uniformly by \(C'\|G^{1/2}Q_j\|_1\). Rotation within a cell has no effect on its list of possible neighbors.

### 5.2. The jump probabilities

For completeness choose the scalar carrier on the given connected cell graph as follows, with the central cell as root. At any other vertex take a parent decreasing graph distance by one. Give probability \(11/12\) to that move and spread \(1/12\) uniformly over the vertex and all its neighbors. The chain killed at the root contracts \(2^{\rm distance}\) by a factor at most \(5/8\). At the root hold with probability \(p=1/4\) and give a small fixed total probability to the graph neighbors uniformly, or zero if none. The first-return masses contributed by graph excursions are at most half of \(p(1-p)^{k-1}\) for \(k\ge2\), by the contraction estimate. Supply the remaining geometric return masses on the two lanes of [RP Section 12.3](realize.md), and split the root equally into two copies as there. With scalar transition \(B\), invariant law \(\xi\), root column \(a=(2/p,0)^\top\) and root row \(b=(p/2,1-p/2)\), extended by zero, one has
\[
              \xi a=b{\bf1}=1,\qquad bB^k a=1\quad (k\ge0).               \tag{CS4}
\]
All ordinary graph edges in either direction and ordinary loops have scalar probabilities at least \(c/(1+D_j)\), including edges meeting the root copies. Stationary tails in graph distance are exponential by the geometric return law and bounded speed.

Use a common auxiliary probability space \(\Omega\), the grid of Section 5.1 times the new high-cell sign space, with weights \(w_l\) on the product. Write \(U_0\) for the central isometry extended to be independent of the new signs, \(U_x\) for each noncentral sign isometry, and \(\Pi_0=F_j,\ \Pi_x=\Pi_{C_x}\). For each block use the matrix
\[
              A^{xy}_{s,i}=U_x\Pi_x X_{s,i}\Pi_y U_y^*
\]
on the auxiliary space. Here its entries include the destination weights \(w_l\). In particular \(A^{00}=R\) extended to the product grid. Use the following matrices on states \((x,r)\), with \(x\) the actual scalar vertex, including the two root copies and additional lanes:
\[
 M_{s,i}(x,r;y,l)=B_{xy} A^{00}_{s,i}(r,l)+
 \begin{cases}
   a(x)A^{0y}_{s,i}(r,l),&x\text{ a root copy},\ y\text{ noncentral},\\
   b(y)A^{x0}_{s,i}(r,l),&x\text{ noncentral},\ y\text{ a root copy},\\
   A^{xy}_{s,i}(r,l),&x,y\text{ noncentral},\\
   0,&\text{otherwise}.
 \end{cases}                                                            \tag{CS5}
\]
Here noncentral means a cell distinct from the root, excluding both lanes.

By (CS2), (CS3) and the scalar lower bounds, the second terms are smaller than half the baseline wherever they can occur, for a single large \(j\). Products of (CS5) split into low intervals using the scalar carrier and ordinary high excursions using the second terms. High images are orthogonal to all functions independent of the high signs. Thus switching between a low factor and a high block is possible only at a root end of the high block, and internal high products contract the exact cell matrices by sign orthogonality. Intermediate low intervals contribute the scalar \(b B^k a=1\) even at length zero. Initial and final factors contract by the other identities in (CS4). Since \(U_0^*U_0=I\) on the central cell, the result between \(\nu=\xi\otimes w\) and the constant is exactly the original transfer product between constants.

For precision, \(P_s=\sum_i M_{s,i}\) is stochastic and preserves \(\nu\). Terms touching high signs vanish upon averaging at that end. The remaining off-diagonal contributions vanish on constants by \(\Pi_x K_s1=\Pi_x K_s^*1=0\) at noncentral cells. The low sum preserves both constants by the same identities at the central cell. Also the row \(\nu M_{s,i}\) is independent of \(s\). After averaging source signs, the only terms left use a component of \(X_{s,i}^*1\), which is independent of \(s\).

Finally choose a common \(0<\gamma<1\) small enough that \(M_{s,i}\ge\gamma P_s/q\) for all letters, using the uniform upper and lower bounds. Augment the sites by an arrival label with transition probabilities to the new label \(i\) given by \((M_{s,i}-\gamma P_s/q)/(1-\gamma)\), independent of the old label. Emit the stored label with probability \(1-\gamma\), otherwise a uniform letter. The common row identity just proved gives a common stationary law on the enlarged sites. Summing over labels recovers (CS5) at every observation, including the first one. This proves CS.

### 5.3. Consequences for finite-dimensional placement

If \(\mathcal H\) admits any real orthonormal basis including the constant, assigned to the integer grid in \(n\) coordinates with uniformly bounded fibers and bounded displacement on every nonzero matrix entry of the transfers, the model fits in \(n\) separated coordinates. Center the constant at zero and group the grid into cubes of side \(2j+1\), with the central cube centered at zero. Use the sup-neighbor graph on the grouped grid, including empty cells. Its degree is uniformly bounded, the central projections exhaust \(\mathcal H\), and for large \(j\) no transfer skips a cell. Apply CS and place the two extra lanes in reserved slots on a coordinate ray. The finite number of slots per cell is fixed after choosing \(j\), so a single dilation gives any prescribed spacing and a common finite jump bound. The assumptions do not require that these basis elements be eigenfunctions, continuous, bounded, or subject to any quantitative approximation rate.

For a single symmetric transfer tuple \(X_i\), let
\[
 \mathcal H_l=\operatorname{span}\{X_{i_1}\cdots X_{i_k}1:0\le k\le l\}.
\]
If \(\sup_l(\dim\mathcal H_{l+1}-\dim\mathcal H_l)<\infty\), there is an exact concentrated line realization. Indeed the closed union is reducing by symmetry, and orthonormal bases of the successive differences give a block tridiagonal representation. All hypotheses about the transfer kernels and \(G\) in CS remain in effect. The dimension condition can be checked from the table as ranks of Gram matrices, since a reversed word computes the adjoint. This gives a direct compression criterion for a one-clock response with no prescribed basis. Bounded increments are sufficient here, with no necessity claim.

### 5.4. Completing CG

Apply CS to the circle kernel with the symmetric transfer at one tick. Group conjugate vectors into their real cosine and sine combinations, using one two-dimensional cell at each positive index. The only possible off-diagonal entries still lie on \(G'\). The conditions of (CS1) follow from the uniform bounds of the Fourier pairs and the spectral decay in (CG3). The transfer kernels are strictly positive because the half-step kernels are strictly positive.

At stage \(j\) collapse all indices with \(\rho\le j\) to the central cell. The quotient graph has degree at most \(\exp(C(1+j)^\alpha)\), counting the finitely many former central vertices and their neighbors. The trace norm in (CS2) is at most \(C e^{-c j}\) by (CG3), so CS applies. For the single chosen stage, the collapsed root changes the ball bound only by constants. Paths through it can be counted by the union of balls about the finitely many original central vertices, and paths avoiding it by the original ball estimate. Additional lanes and finitely many slots per scalar vertex preserve the same upper exponent. The exponential distance tails from CS therefore imply (CG1). This completes the proof of CG.

## 6. A smooth Markov semigroup at every positive time

The one-clock phenomenon also holds in a true smooth symmetric Markov semigroup on a connected compact manifold. The generator below is nonlocal.

**Theorem CT.** For every \(0<\alpha<1\) there is a real symmetric Markov semigroup on the ordinary two-torus with strictly positive smooth kernels at all positive times, and a fixed separating analytic observation alphabet, such that

* at **every** one positive time the lower bound (CG2) holds under the hypotheses there or in Section 4.1,
* on every compact positive interval of gaps, one common stationary directed model realizes all mixed words with (CG1).

The hidden steps in the second assertion need not commute. Both powers are sharp in the concentrated directed class even when testing just one time. This uses no variation of the spectral clock in the lower proof.

### 6.1. Building a Markov generator

Use the graph of Section 2. It also satisfies
\[
                   \rho(j)\le C(1+\log(1+j))^{1/\alpha}.                \tag{CT1}
\]
Indeed indices in the stage at \(b_m\) after the first stage come after a traversal with at least \(2^{m-1}\) leaves. All vertices in that stage are at graph distance \(O(m^{1/\alpha})\) from 0 by the lifted tree routes.

Write \(p=1/\alpha>1\) and define on the horizontal circle
\[
        \Phi(s)=\int_0^{1/e}(1-e^{-us})(\log(1/u))^{p-1}\,\frac{du}{u},
        \qquad A e_j=\Phi(j^2)e_j .
\]
This function is strictly increasing and \(\Phi(s)\asymp(\log s)^p\) at large \(s\), by splitting the integral at \(1/s\). For the upper estimate at smaller \(u\) use \(1-e^{-us}\le us\). Each \(e^{-tA}\) is Markov. Truncate the integral away from zero, so the generator is \(mI-C\) with \(C\) a positive mixture of circle heat steps of total mass \(m\). Exponentiation gives a positive, constant-preserving operator. Removing the truncation gives strong convergence by the Fourier multipliers and the \(L^2\) contraction bound.

Now rotate each matched Fourier pair \(e_i,e_j\) through a strictly positive angle smaller than \(\pi/4\), using the same real rotation on the conjugate pair. Let \(U\) denote the resulting real unitary and \(h_j=Ue_j\). Choose the angles sufficiently small that
\[
                            R=U A U^*-A
\]
has a bounded smooth kernel. For example choose each angle less than \(e^{-(i+j)^2}/(1+\Phi(i^2)+\Phi(j^2))\). Each four-entry difference is bounded by an absolute constant times \(e^{-(i+j)^2}\), and all derivative series converge absolutely. The identity holds first on the finite Fourier sums, which are a core for both operators since each pair is finite, and hence after closure. Also \(R1=0\).

For \(c>\sup|R(x,x')|\) and projection \(P_x\) onto horizontal constants put
\[
         A_1=U A U^*+c(I-P_x)=A+c I-C,\qquad C=cP_x-R .
\]
The kernel of \(C\) is nonnegative. Therefore \(e^{-tA_1}\) is positivity preserving, by expanding in bounded insertions of \(C\) between the positive \(e^{-s(A+cI)}\). The term with \(m\) insertions has norm at most \((t\|C\|)^m/m!\), and the convergent integral expansion solves the evolution equation by bounded perturbation. The constant is preserved by \(A_1 1=0\).

In the vertical variable use \(|D_y|e_k=|k|e_k\), whose positive semigroup is given by the elementary Poisson kernel. On the full torus take
\[
          L=A_1\otimes I+I\otimes |D_y| + b(I-P_{00}),\qquad b>0,
\]
where \(P_{00}\) projects onto the global constant. These summands commute. The kernel of \(K_t=e^{-tL}\) is bounded below by \(1-e^{-bt}\), since the final factor mixes with the constant projection. The energies at \(h_j(x)e_k(y)\) are
\[
            \Phi(j^2)+c\,{\bf1}_{j\ne0}+|k|
                           +b\,{\bf1}_{(j,k)\ne(0,0)} .
\]
They dominate \(c_1(\rho(|j|)+|k|)-C_1\) by (CT1). Thus all positive kernels are smooth and satisfy the spectral summability in (CS1) by the growth and frequency bounds of (CG3).

### 6.2. Exactly isolating the constant

Use the eight likelihoods \((1\pm\delta h)/8\) for \(h=\cos x,\sin x,\cos y,\sin y\), \(0<\delta<1\). Fix any \(t>0\), write \(K=K_t\), and put \(T_y=K M_{e^{iy}} K\). The vertical multiplier shifts \(k\) to \(k+1\) without changing the horizontal vector. The ratio of receiving to sending heat eigenvalues is in \(\{e^t,e^{-t}\}\) except on entry to or exit from the global constant. Those two ratios are \(e^{t(1+b)}\) and \(e^{-t(1+b)}\), respectively. Hence
\[
 \prod_{\gamma\in\{e^t,e^{-t},e^{t(1+b)}\}}(L_K-\gamma R_K)\,T_y
\]
is a nonzero multiple of the single edge leaving the constant. Composing with its adjoint gives \(P_{00}\) up to a nonzero scalar.

Now move through horizontal indices at vertical index zero by the two horizontal multipliers sandwiched by \(K\). All the sparse graph statements of Section 3 hold for the new nonzero rotations. In particular the singleton next to one matched endpoint has a nonzero entry from both corresponding mixed vectors. The eigenvalues on the nonnegative horizontal indices at vertical index zero are distinct by strict increase of \(\Phi\). The same bounded-degree local filters and constant projector therefore give all the rank-one operators of Section 4. This proves the lower bound for every single fixed tick.

For the mixed upper construction take \(a>0\) below the compact interval of gaps and \(X_{s,i}=K_{s-a}M_{f_i}K_a\). Group the real and imaginary parts of the modes at absolute indices \((|j|,|k|)\) in real cells of dimension at most four. The graph is contained in the product of \(G'\) and a ray, using one coordinate move at a time. Collapse the finite center \(\rho(|j|)+|k|\le l\) as in Section 5.4. The degree after collapse is \(\exp(O((1+l)^\alpha))\) and the trace norm in (CS2) decays exponentially. The product with the ray changes ball sizes by at most a polynomial factor, absorbed by the growth estimate. Thus CS gives the common model and (CG1). The lower bound at one time applies to any such common model by selecting that step alone.

## 7. Polynomial growth at every fixed site and exponential local requirements

The preceding examples have the same growth order at the root and uniformly over all sites. The two notions can be separated much more strongly.

**Theorem CX.** There exists a symmetric Markov semigroup with strictly positive real-analytic kernels at positive times on the two-torus, with the same separating alphabet as CT, such that the following statements hold.

1. Every compact positive interval of gaps has one common stationary directed model of bounded degree. For every fixed site \(x\) in that model and every \(R\ge1\),
\[
                  |B(x,R)|\le C_x(1+R)^2,\qquad
                  N_\pi(e^{-R})\le C(1+R)^2.                             \tag{CX1}
\]
2. At **any single fixed positive gap**, every concentrated stationary directed model has
\[
                    \sup_x |B(x,R)|\ge \exp(c R)
                       \qquad\text{for all large }R.                     \tag{CX2}
\]
The lower bound holds also for every reversible model without concentration.

Thus even a quadratic estimate at every chosen starting site, with its own constant, and very strong stationary concentration can coexist with an unavoidable exponential **uniform** growth rate. A Euclidean placement would give one polynomial bound with a common constant. The obstruction here uses remote preparations, with the cost of reaching a particular remote position paid only at the two ends of an arbitrarily long test.

### 7.1. Widely separated finite trees

Use the graph construction of Section 2 with two changes. The binary edges now have unit length, and the spine segment from \(b_m\) to \(b_{m+1}\) has length \(4^m\). Use the same walk, runs and matching. Write \(\rho\) again for distance from 0. Then
\[
                            c j\le\rho(j)\le j\quad(j\ge1) .             \tag{CX3}
\]
For a point at \(b_m\)'s attached tree the preceding spine length is of order \(4^m\) for \(m\ge2\). The total walk through that stage is \(O(4^m)\), including the traversal of all earlier binary trees. The same comparison holds on the outgoing spine segment. The lower bound follows by projection to the tree, and the upper bound by the original ray.

Choose one marked positive index \(a_m\) in the first run at \(b_m\). In \(G'\) the \(2^m\) leaves at this tree have representatives within \(C m\) of \(a_m\), while all other marked indices and the root are at distance at least \(c4^{m-1}\) for large \(m\). These statements follow respectively by lifting paths and projecting them as in Sections 2–3. The same holds after reflecting the horizontal graph about zero, counting both signs of the marked indices.

### 7.2. A remote projector of fixed word length

Use the horizontal construction of Section 6.1, now with \(A=|D_x|\) and with angles bounded by \(e^{-(i+j)^2}/(1+i+j)\). Its unperturbed semigroup is Poisson. The same bounded-kernel correction \(c(I-P_x)\) gives a Markov generator \(A_1\). Write
\[
   L_0=A_1\otimes I+I\otimes|D_y|,\qquad
   L=L_0+b(I-P_{00})+F.
\]
Here \(F\) is diagonal in \(h_j e_k\). It vanishes except at \(k=0,\ j=\pm a_m\), where its eigenvalue \(s_m\) is strictly positive and less than \(\min(1/4,e^{-a_m^2})\). The kernel of \(F\) is bounded and \(F1=0\). Take \(b>\max(1,\|F(\cdot,\cdot)\|_\infty)\), with the norm of its kernel. Then \(L\) is Markov by the same positive expansion, now with insertion \(bP_{00}-F\) against \(L_0+bI\). The insertion kernel has a strictly positive lower bound. The term with one insertion already bounds the positive-time kernel below by \(t e^{-bt}(b-\|F(\cdot,\cdot)\|_\infty)\), since \(L_0\) preserves both constants. The eigenvalues of \(L\) are
\[
      |j|+c{\bf1}_{j\ne0}+|k|
      +b{\bf1}_{(j,k)\ne(0,0)}+s_m{\bf1}_{\{j=\pm a_m,\ k=0\}},
\]
where the final term means zero at all unmarked positions. The kernel series at time \(t>0\) converges absolutely on a complex strip of width sufficiently smaller than \(t\) in all input and output angles. For a matched pair, the coefficient of the partner frequency in \(h_i\) is bounded by \(e^{-(i+j)^2}\), which absorbs any exponential strip weight there. This proves real analyticity.

Fix \(t>0,\ K=e^{-tL}\). At vertical index zero the horizontal eigenvalues are distinct on nonnegative indices since \(s_m<1/4\). All one-step horizontal preparations therefore work, with bounded length per edge. For any single horizontal index \(j\), a possibly very long finite preparation \(H_j\) sends \(1\) to \(h_j e_0\). No initial projector is needed for this statement.

With \(T_y\) as in Section 6.2 define the fixed expressions
\[
         B=(L_K-e^t R_K)(L_K-e^{-t}R_K)T_y,\qquad Q=B^* B .
\]
The vertical shift is a weighted permutation in the eigenbasis. Hence \(Q\) is diagonal. On vertical index 0 it vanishes outside the root and the marked horizontal indices, and is strictly positive on every marked index. Indeed for \(j=\pm a_m\) the vertical outgoing ratio is \(e^{-t(1-s_m)}\), different from both killed ratios. No uniform size of this diagonal entry is required.

For a fixed large \(m\) write \(x=a_m\) and let \(z\) run over the \(2^m\) chosen leaf indices of its tree. At vertical index zero use a horizontal path operator \(A_z\) of \(O(m)\) ticks taking \(h_x e_0\) to \(h_z e_0\), by local filters. Define
\[
            W_z=A_z Q/\langle h_x e_0,Q h_x e_0\rangle .
\]
These operators have only \(O(m)\) ticks per term. For the next two identities suppress the common vertical index zero. Then
\[
                  W_z h_x=h_z,\qquad W_z^*h_{z'}=\delta_{zz'} h_x.        \tag{CX4}
\]
For the second identity, \(A_z^* h_{z'}\) is supported within \(O(m)\) horizontal jumps of the tree, entirely at vertical coordinate zero. Only the marked index \(x\) there can survive \(Q\), since every other marked index and the root are much farther away. The coefficient follows from the first identity.

### 7.3. The two growth bounds

Between \(h_x\) and itself the alternating \(k\)-pair matrix of Section 4 is now the identity of size \(2^{mk}\) by (CX4). Use \(H_x\) and its formal reverse at the two ends. Their lengths and coefficients are fixed when \(m\) is fixed. With concentration the same cut count gives
\[
                                  V(Cm)\ge 2^m .
\]
The two initial preparations affect the error constants, but none of the distances between the cuts. This proves (CX2).

For the reversible case the scalar product identities put the continuum word span isometrically into the hidden space by sending continuum words on the constant to their hidden versions. Indeed the hidden products now have genuine adjoints given by formal reversal. Denote the image of \(h_x\) by \(v_x\) and the images of the leaves by \(v_z\). These vectors exist by the finite preparations. Select one positive-mass site \(y\) with \(v_x(y)\ne0\). By (CX4),
\[
       \langle v_{z'}, W_z {\bf1}_{\{y\}}\rangle
              =\delta_{zz'}\langle v_x,{\bf1}_{\{y\}}\rangle .
\]
The hidden \(W_z {\bf1}_{\{y\}}\) are therefore linearly independent inside a ball of radius \(Cm\) at the chosen \(y\). That site may depend on \(m\), as it must for this argument about uniform growth. No tail estimate enters here.

For the upper bound the cell graph of Section 6.2 has quadratic growth from 0 by (CX3) and the graph comparison, with \(O((1+R)^2)\) cells through radius \(R\). The graph is locally of bounded degree. Collapsing the finite center as in Section 6.2, the degree is \(O((1+l)^2)\) and the trace-norm tail decreases exponentially. CS supplies the common realization. From the center, the resulting support has quadratic growth and exponential stationary distance tails. From every other site a ball is contained in a centered ball with an additive radius constant depending on that site. This proves (CX1).

Consequently controlling the number of high-probability hidden states, the entropy at a fixed starting site, or the growth of balls at each fixed site separately cannot replace the uniform local growth condition.

## 8. A four-letter circle semigroup for both separations

The auxiliary vertical coordinate can be removed. This yields the strongest versions of Sections 1, 6 and 7 on a single smooth circle.

**Theorem CC.** Keep exactly the four first-harmonic likelihoods of Section 1. There are true symmetric Markov semigroups on the circle with strictly positive kernels at all positive times as follows.

* For each \(0<\alpha<1\), a smooth semigroup realizes (CG1) on every compact positive interval simultaneously and forces (CG2) at every single positive tick.
* A real-analytic positive-time example has an exact directed model on each compact positive interval with
\[
           |B(x,R)|\le C_x(1+R),\qquad N_\pi(e^{-R})\le C(1+R)
                        \quad(R\ge1).                                     \tag{CC1}
\]
At every single positive tick this example forces the exponential uniform lower bound (CX2).

The lower bounds hold for concentrated directed models and for all reversible models. These are nonlocal semigroups. In the second example even linear rooted volume and exponential spatial concentration from a chosen root do not guarantee any polynomial uniform support bound.

### 8.1. Modified matching

In the walk of Section 2 or Section 7.1, use runs of length 96 instead of 12, and matching positions 84 in an earlier run and 12 in the next occurrence of that vertex. Ordinary matching endpoints are now separated by at least 24. In selected first runs at spine vertices insert one more matched pair at positions 42 and 48 of that same run. Call these the special pairs. Use just the first spine root for the intermediate-growth example, and the first run at every \(b_m\) for the remote-tree example. All endpoints of other pairs are at least 24 away from either endpoint of a special pair. Every extra matching edge lies inside a run and the comparisons of Sections 2 and 7.1 are unchanged, up to constants.

Use just the horizontal generator \(A_1\) constructed in Section 6.1, with the modified matching and nonzero small rotation angles there. For the first example take the original \(\Phi\) from Section 6.1. For the second use \(|D_x|\) as in Section 7.2. The kernels are strictly positive at every positive time already from the first insertion of \(cP_x-R\), whose kernel is bounded below by a positive constant. Their smoothness, and analyticity in the remote example, follow from the same frequency estimates as before. The energies on positive indices are strictly increasing and have no accidental repetitions except the conjugate modes. In the mixed upper proof the graph is now just \(G'\). Condition (CS2) holds in the first example by (CT1) and (CG3), and in the remote example by (CX3) and exponential decay in the index. Thus the upper statements follow, with the exponent one in (CC1) because the rooted graph has linear growth.

### 8.2. Detecting a special pair without any new letters

Fix a positive tick and let \(K\) be its step. Use \(T=K Z K\) with the first harmonic as in Section 4. Form
\[
      C=[K,T^*T]=K[K,Z^*K^2 Z]K,\qquad P=C^* C,\qquad B=P T^7 P.           \tag{CC2}
\]
These are fixed-length measured expressions. Analyze them in the original Fourier coordinates, before rotation. Include the reflected negative matching pairs in the following discussion.

For every matched pair \(i<j\), the step \(K\) has a real symmetric two-by-two block on \(e_i,e_j\) with nonzero off-diagonal entry. Its square has the same property. All remaining indices have scalar diagonal entries. The shifted operator \(Z^* K^2 Z\) has its nontrivial blocks at \(i-1,j-1\). By the spacing, all original pair planes and predecessor pair planes are mutually disjoint. On the original pair the shifted operator is diagonal with distinct entries, from the two consecutive successors. On the predecessor pair \(K\) is diagonal with distinct entries. Each commutator block is therefore a nonzero real skew-symmetric two-by-two matrix, and remains so after multiplication on the two sides by the invertible block of \(K\). Elsewhere the commutator vanishes. Consequently \(P\) is a positive scalar times the identity on each of these planes and zero outside their union.

The operator \(B\) vanishes on every ordinary pair and its predecessor plane. Indeed in \(T^7\) a path advances seven times by one Fourier index, with possible mixing only at matched indices. Starting at an ordinary pair, the initial \(K\) can mix its two members, but the next seven increments meet no other matching endpoint. Starting at an ordinary predecessor, there can instead be mixing after the first increment, followed by six increments through singletons. In either case the final \(P\) kills the result.

Thus \(B\) is supported on the separate four-dimensional spaces
\[
                   E_{ij}=\operatorname{span}\{e_{i-1},e_i,e_{j-1},e_j\},
                  \qquad j-i=6,                                          \tag{CC3}
\]
one for each special pair, including its reflection. No path in \(T^7\) can link two such spaces. On each one,
\[
                              B e_{i-1}\ne0.                              \tag{CC4}
\]
In fact the first increment leads to \(i\). Taking the positive diagonal part of \(K^2\) there and the six successive increments through singleton intermediate frequencies leads to \(j\), where the last \(K\) is invertible on the pair. The off-diagonal alternative at \(i\) goes first to \(j\) and then ends at \(j+6\), which the last \(P\) kills. This verifies noncancellation directly.

### 8.3. Selecting a local starting state

For a positive special pair \(i,j=i+6\), the four-dimensional space in (CC3) reduces \(K\). Its eigenvectors are \(e_{i-1},h_i,e_{j-1},h_j\) with distinct eigenvalues. Use a real polynomial \(p_i\) of degree at most three in \(K\) to retain \(e_{i-1}\) and kill the other three eigenvalues there. Then
\[
            Q_i=p_i(K)B^* B p_i(K)/\|B e_{i-1}\|^2
\]
equals the projection onto \(e_{i-1}\) inside this packet, is supported only on special packets and preserves each of them. Its expression has bounded tick cost independently of the pair. If there is only one positive special pair, we can also kill all eigenvalues in its reflected packet, still at bounded cost. Indeed the absolute indices in that packet are \(i,i+1,j,j+1\), distinct from \(i-1\). In this case \(Q_i\) is the global projection onto \(e_{i-1}\).

For the first example a fixed horizontal path from \(e_{i-1}\) back to the constant, with local filters at each step, gives \(A e_{i-1}=1\). Thus \(A Q_i A^*=P_0\), and Section 4 applies verbatim.

For the second example prepare \(e_{i-1}\) at the selected \(b_m\) from the constant. Each path to a leaf then costs \(O(m)\) ticks. Use \(Q_i\) at the beginning of each such path operator in (CX4). Every other special packet is farther than \(c4^{m-1}\) for large \(m\), and the three other directions of the local packet are killed by \(Q_i\). This gives (CX4) again and proves the exponential uniform lower bound by Section 7.3.

The mechanism only uses integer powers and two ordered measured factors corresponding to opposite first harmonics. In particular neither high spatial harmonics in the observation alphabet nor simultaneous independent readings at the same instant are needed.
