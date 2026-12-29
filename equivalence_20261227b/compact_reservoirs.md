# Direct placement by connected infinite reservoirs

27 December 2026. The previous proofs first place the finite coefficient lists in a type lattice, then lift all the types to balanced copies in one extra spatial dimension. This note removes that last dimension. It replicates finite-width corrections and simplex rows on connected sets in the physical lattice while leaving every principal Fourier circuit in a single copy. The remaining Hermitian equations are solved by absolutely convergent matrix flows with bounded jumps.

**Theorem CR.** Let \(Y\) be any closed flat \(d\)-manifold with a prescribed complete finite Laplace cutoff containing nonconstants. Fix one heat time \(\tau>0\) and one spacing \(a>0\). There is a strictly positive probability on all of \(a\mathbb Z^n\) and a reversible positive semidefinite stochastic step of uniformly bounded jump length, including every lattice loop and nearest-neighbor edge, giving that complete cutoff, its restricted action and all stationary words in the band with strictly positive integer waits. The forced multiplier errors on the whole reached space satisfy
\[
 \begin{array}{c|c}
 n\ge 3d+3 & s_j(L_f)\le C_f j^{-\sigma/d}\quad
                       \text{for some }\sigma=\sigma(d)>0,\\
 n\ge 4d+3 & s_j(L_f)\le C_f j^{-1/d},\\
 n\ge 5d+4 & s_j(L_f)\le C_f j^{-1/d}/\log(2+j).
 \end{array}
\]
Each row is a separate existence claim. The first four-torus phase band thus has compact-error minimum in **\([13,15]\)** by [KF](../dimensions_20261227/kernel_freedom.md), and the stronger upper dimensions are **19** and **24**. No equality for coincident measurements or common stencil is asserted.

The input constructions are [KT and KTQ](../dimensions_20261227/kernel_anytime.md), [KL](../dimensions_20261227/kernel_lattice.md), [CF](compact_frames.md), [CT](compact_tracks.md) and [CI](compact_immersion.md). We retain their finite angular laws, Gram budgets and sparse internal circuit equations. The replacement starts before the reservoir completion. We give the details since neither infinite lists nor arbitrary spatial placement would on their own guarantee positivity.

## 1. Finite sets of addresses at the terminal rows

Use the integer coordinates of CI for one of the three desired estimates, before any contraction near the auxiliary cutoff \(H\), sign folding or balanced lifting. Append zero coordinates for larger \(n\). For each \(p\in\mathbb Z^d\) these give a finite set \(E_p\subset\mathbb Z^n\) with the following properties. Distances in the placement proof can be measured by the integer sup metric.

1. Each \(E_p\) lies in the ball of radius \(C(1+|p|)\) about zero and is connected by steps of size at most \(C\). Nearby \(p,q\) have sets within bounded Hausdorff distance. Here and throughout, nearby frequencies may differ by any fixed bounded amount required by KT.
2. The family has bounded pointwise multiplicity. It has an anchor \(y_p\in E_p\) with the nonzero coordinates of \(y_p\) confined to a fixed block of at most \(2d\) axes. The map \(p\mapsto y_p\) is injective and Lipschitz.
3. The principal and intermediate circuit rows, including terminal rows, have uniformly bounded multiplicity and the internal couplings have bounded displacement. If a terminal row \(a\) has frequency \(p\) incident in the data \(F_a\) or in its outstanding equations \(H'_a\) after the internal couplings, its position is a bounded distance from \(E_p\).

The following descriptions of \(E_p\) ignore the finite copy indices in the earlier lists.

* In CT take the graph \(z\mapsto(z,p-\Phi(z))\) on the box of (CT5), with \(z\in\mathbb Z^{2d+3}\) after CI. Its anchor is \((0,p)\). The claims are CT Sections 3–4 and connectedness follows by moving \(z\) to zero.
* For the weak Schatten bound take the images of the word ball in (KL8) under the coordinates \((p,\ell,b,v,J(g))\), with \(g=(b,v,T)\) and \(J\) from CI. The anchor has only the \(p\) coordinates nonzero.
* For the logarithmic bound take the same word ball convention in the enlarged group of KL Section 8.4, with coordinates \((\Psi(p-v),j,\ell,b,v,J(g))\). The anchor has only \(\Psi(p)\) nonzero.

In the last two cases the sets are connected by generator paths to the identity. The word radii at nearby \(p,q\) differ by a bounded amount, and the coordinates are Lipschitz on generators, including \(\Psi(p-v)\) in the last case. Move excess points towards the identity by that bounded amount before changing \(p\) to \(q\). This proves the Hausdorff assertion. Injectivity in the group coordinates and recovery of \(p\) from \(p\) or \(\Psi(p-v),v\) prove the multiplicity assertion. The terminal incidence property is (KL7)–(KL8) or (KL12), including at slots used by an adjoint contribution. All constants are independent of \(H\) for large \(H\).

## 2. A connected sparse set for each frequency

Split \(\mathbb Z^n=X_1\times X_2\) into two coordinate blocks of dimensions at least \(d+1\) each, with the anchor coordinates in \(X_2\). This is possible in all three ranges by Section 1. Write \(y_p=(0,\iota(p))\). Let \(H_1=C_1(1+H)\) with fixed sufficiently large integer \(C_1\). Clip the signed coordinates of \(p\) by
\[
           p_i\longmapsto \operatorname{sgn}(p_i)(|p_i|-H_1)_+
\]
and fold the resulting integers by \(j\mapsto2j\) for \(j\ge0\) and \(j\mapsto-2j-1\) for \(j<0\). Denote the resulting type by \(u(p)\in\mathbb N_0^d\). This is uniformly Lipschitz with fibers of size \(O((1+H)^d)\). It is zero throughout \(\|p\|_\infty\le H_1\).

In each block use the unsplit center map \(F^{(i)}_u(x_i)\) of [D1](../dimensions_20261227/duality_max.md), with type dimension \(d\). Write
\[
  C_{i,p}=\{F^{(i)}_{u(p)}(x_i):x_i\in X_i\},\qquad
  c_{i,p}=F^{(i)}_{u(p)}(0).
\]
We use only D1's geometric estimates. At a fixed \(x_i\) these centers vary Lipschitzly with \(p\), \(\|c_{i,p}\|_\infty\le C(1+|p|)\), and any fixed coordinate lies in \(C_{i,p}\) for at most polynomially many \(p\) in \(1+H\). For \(u=0\) every point is a center.

Take the union of the following subsets, with a single representative at coincident sites for each \(p\):
\[
 \begin{split}
 W_p&=(C_{1,p}\times X_2)\ \cup\ (X_1\times C_{2,p}),\\
 I_p&=\{(a,\iota(p)):a\text{ lies on the coordinate path from }0
                                   \text{ to }c_{1,p}\},\\
 \mathcal R_p&=E_p\cup I_p\cup W_p .
 \end{split}                                                      \tag{CR1}
\]
Use the same coordinate order along every such path, moving one unit at a time. Its image is a union of finitely many coordinate intervals. Its Hausdorff distance to the path at a nearby \(q\) is bounded by a fixed multiple of the change of endpoints. The paths have bounded pointwise multiplicity across \(p\) by injectivity of \(\iota\). The anchor and the last point of this path connect \(E_p\) to \(W_p\). Consequently

* the sets \(\mathcal R_p\) have polynomial pointwise multiplicity in \(1+H\), and equal \(\mathbb Z^n\) when \(\|p\|_\infty\le H_1\).
* \(\mathcal R_p,\mathcal R_q\) have uniformly bounded Hausdorff distance at nearby frequencies, by the fixed-base property of D1 and Section 1.
* every point of \(\mathcal R_p\) has a path in \(\mathcal R_p\) to \(o_p=(c_{1,p},c_{2,p})\) with uniformly bounded jumps and with
\[
       |w|_1+|y-w|_1\le |y|_1+C(1+|p|)                           \tag{CR2}
\]
for every point \(w\) along the path starting at \(y\).

For (CR2), when the first block of \(y\) is constrained to be a center, first move the second block coordinatewise to \(c_{2,p}\), then the first to \(c_{1,p}\). Reverse block order if only the second block is constrained. This path is monotone in each coordinate, so the left side is at most \(|y|_1+2|o_p|_1\). Points in \(E_p,I_p\) first use the connecting paths of Section 1 and (CR1), which stay in the \(O(1+|p|)\) ball. Erase loops if necessary. This proves all assertions, including for small \(p\).

## 3. Conditional channels and the replicated frame

Put \(\mu(y)=C_\rho\rho^{|y|_1}\), \(\rho=1/16\), on the locations \(\mathbb Z^n\). At every location use a head of conditional probability \(p_0\) and one ordinary cluster of probability \(1-p_0\), with \(p_0<1\) sufficiently close to one as in KT Section 2. Thus cluster weights are \(\pi(y,h)=\mu(y)p_h\), where \(p_h\) denotes the corresponding one of the two probabilities. Use the angular laws of that section within each cluster. Each head has the low and head high modes there. On the ordinary cluster request one scalar channel per active ordinary row at that location, subject to realification as in KT. There will be at most polynomially many in \(1+H\), uniformly over \(y\). The allowed values, pointwise multiplication on the principal channels and the polynomial label bounds of KT Section 2.1 are therefore valid.

Describe the high frame \(Q\) in **counting coordinates** on these cluster channels. A coefficient at location and cluster \((y,h)\) represents the channel function with that coefficient divided by \(\sqrt{\pi(y,h)}\). Write
\[
 Z_p=\sum_{y\in\mathcal R_p}\mu(y),\qquad
     \theta_p(y)=\mathbf1_{\mathcal R_p}(y)\sqrt{\mu(y)/Z_p}.
\]
Here \(\theta_p(y)\) denotes a replication amplitude only. The angle used to define the head amplitude \(\alpha_p\) in KT is unchanged. By the anchor in Section 1,
\[
               e^{-C(1+|p|)}\le Z_p\le1 ,
          \qquad Z_p=1\ \text{for }\|p\|_\infty\le H_1 .
 \tag{CR3}
\]
Construct \(Q\) as follows.

1. Replicate each angular head high row at every head with amplitude \(\sqrt{\mu(y)}\). In particular the high frequency at a low-to-high boundary has channel function \(1/\sqrt{p_0}\) times its angular label on heads, and vanishes on ordinary clusters.
2. Place every row of each principal block and its entire internal and terminal circuit once, at its address of Section 1, in an ordinary channel. No replication or further weight occurs on these rows.
3. For a finite-width block row, two-row correction or final singleton from KT Section 3.2, choose any frequency \(p\) in that row's support. Replicate the row over \(\mathcal R_p\) with factors \(\theta_p(y)\). Keep the same scalar diagonal tuple on each copy. Any row supported at no frequency and with no required equation can be omitted.
4. At every \(p\) with positive residual amplitude \(b_p\), take **one** simplex group with total ordinary Gram \(\nu b_p^2/4\) as in KT. Replicate it over \(\mathcal R_p\) with factors \(\theta_p(y)\). This gives a square invertible restriction \(R_{p,y}\) of \(F=[Q,C'_1Q,\ldots,C'_m Q]\) to its own frequency block at each \(y\in\mathcal R_p\). The \(C'_i\) are the conditional compressed multiplications. On these ordinary channels they have the scalar diagonal values of KT. With constants independent of large \(H\),
\[
  \|R_{p,y}^{-1}\|\le C(1+|p|)^C \mu(y)^{-1/2},\qquad
  \|R_{p,y}\|\le C e^{C|p|}\sqrt{\mu(y)}.                         \tag{CR4}
\]
These bounds follow from the fixed invertible simplex matrix, the polynomial bound on \(b_p^{-1}\) on its positive support and (CR3).

Only boundedly many original finite-width, pair and singleton rows choose one fixed \(p\), with constants allowed to depend on the fixed width. Thus the asserted polynomial local counts follow from Section 2 and the finite head count. The two Gram identities \(Q^*Q=I\) and \(Q^* C'_i Q=A_i\) follow exactly as in KT, since each replicated row has total squared replication factor one, and the entire head block at a given location uses the same factor. These are identities on high inputs. As in KT, nonhead rows can first be computed in complex coordinates. On real inputs they are eventually split into real and imaginary rows. The head is in its conjugate real form.

## 4. The near and internal high equations

Use the split \(\Lambda=\Lambda_{\rm in}+\Lambda_{\rm out}\) of KT Section 4 for the high half-time multipliers. The new near operator must be local. All rows meeting a column of \(\Lambda_{\rm in}\) are replicated at **every** location with the same factor \(\sqrt{\mu(y)}\), provided \(C_1\) in Section 2 is sufficiently large. Indeed they consist of the heads and a bounded-width neighborhood of these frequencies, including the relevant simplex groups. All such frequencies are \(O(1+H)\). The circuits are separated from this neighborhood. At each location let \(Q_y\) be the restriction of \(Q\) to the channels there and put
\[
      S_{\rm in}(y)=\mu(y)^{-1}Q_y\Lambda_{\rm in}Q_y^* .
 \tag{CR5}
\]
Take their direct sum. For a column \(p\) of \(\Lambda_{\rm in}\), the \(p\)-th rows of \(Q_y^*Q_y\) and \(Q_y^* C'_iQ_y\) are precisely \(\mu(y)\) times their global rows. This follows by the common replication on every contributing row, including the whole head block where \(C'_i\) is not diagonal. Thus (CR5) has norm at most \(\|\Lambda_{\rm in}\|\le e^{-cH^2}\), and
\[
    S_{\rm in}Q=Q\Lambda_{\rm in},\qquad
    S_{\rm in}C'_i Q=Q\Lambda_{\rm in} A_i.
\]

For the outer equation let
\[
             G=Q\Lambda_{\rm out}[I,A_1,\ldots,A_m].
\]
Head rows of \(G\) vanish. On ordinary rows, \(F^*G\) is Hermitian by the two Gram identities and the zero head contribution. This holds in the intermediate complex calculation of KT Section 4 as well. All outer frequencies that occur in the outstanding equations have \(b_p>0\), including the bounded shifts in the subsequent completion. This is exactly the separation by \(W_0\) in that section.

Use the internal circuit couplings \(S^0\) of CT or KL unaltered. They are Hermitian, sparse, solve every internal equation and decay exponentially in the squared lower window radius up to the stated subquadratic losses. Set \(H'=G-S^0F\). For a nonreservoir row \(a\) at \(y\) with some nonzero block \(H'_{a,p}\), all frequencies of \(F_a,H'_a\) are at bounded distance from \(p\), \(y\) is at bounded distance from \(\mathcal R_p\), and
\[
 \|H'_{a,p}\|\le C e^{-c|p|^\kappa}\sqrt{\mu(y)},\qquad
 \|F_a\|\le C e^{C|p|}\sqrt{\mu(y)}.                             \tag{CR6}
\]
Here \(C,c>0\) and \(\kappa>1\) are independent of \(H\). Reservoir rows satisfy these bounds for their own data and nonzero requirements as well.

For replicated ordinary rows this follows from (CR3), bounded shift range, (CR1) and Gaussian heat decay. No row meeting the inner split but contributing to the outer equations has a low-frequency incidence, by the fixed split margin. For a terminal circuit row the original estimates use its window radius \(R\), and whenever a requirement occurs \(|p|\asymp R\) in the two narrower cases. In the logarithmic case \(R/3\le |p|\le 2R^{25/16}\) up to fixed shifts, by KL Section 8.3. The decay is at least \(\exp(-c R^2)\) after absorbing the layer costs. Thus one may take any fixed \(1<\kappa<32/25\) in all three cases, reducing \(c\) as necessary. The incidence property of Section 1 ensures \(|y|_1=O(1+|p|)\) for the terminal rows, so inserting \(\sqrt{\mu(y)}\) costs only an exponential in the first power of \(|p|\). This proves (CR6), including for a zero terminal row with a nonzero requirement. Only terminal rows and replicated rows enter this estimate. The internal couplings themselves have uniformly bounded jumps and norm decreasing faster than any inverse power of \(H\).

## 5. Infinite Hermitian completion

For each nonreservoir incidence \(H'_{a,p}\ne0\), choose a group \(\alpha=(p,y')\) at bounded distance from \(a\), and couple by
\[
                  X_{a,\alpha}=H'_{a,p}R_\alpha^{-1}
\]
and its adjoint. A group may be reused. The number of uses is polynomial in \(1+H\) since only a bounded spatial neighborhood is needed, with the local multiplicity of Section 3. By (CR4) and (CR6) the coupling is bounded by \(Ce^{-c'|p|^\kappa}\) after a harmless decrease of \(c'\). Now \(H''=H'-XF\) vanishes on all nonreservoir rows and \(F^*H''\) is Hermitian. Each group \((p,y)\) has nonzero requirements only at nearby \(q\), and
\[
 \|H''_{(p,y),q}\|\le C e^{-c|p|^\kappa}\sqrt{\mu(y)},\qquad
 \|T_{(p,y),q}\|\le C e^{-c|p|^\kappa}\mu(y),\qquad
       T_{(p,y),q}=R_{p,y}^*H''_{(p,y),q}.
 \tag{CR7}
\]
Indeed the added terms are products of the couplings with the \(F_a\) in (CR6), and neighboring \(\mu\)'s are comparable. The first-power exponentials are absorbed since \(\kappa>1\), and polynomial local counts in \(1+H\) are absorbed since nonzero outer requirements have \(|p|\ge c_0 H\) for some fixed \(c_0>0\). Constants may decrease in the decay exponent from line to line.

For two distinct interacting frequencies \(p,q\), give the vertices of the \(p\)-list matrix charges \(T_{(p,y),q}\), and those of the \(q\)-list charges \(-T_{(q,y),p}^*\). Their absolutely convergent sum is zero by the Hermiticity of \(F^*H''\). Seek a matrix flow with these divergences on bounded-length edges of the bipartite graph between lists.

Every \(q\)-vertex may first move to a nearby \(p\)-vertex. From a \(p\)-vertex use the path to \(o_p\) in (CR2), replacing each edge by two bipartite edges via a \(q\)-vertex near its starting point. These choices exist by the Hausdorff estimate. Erase loops. The resulting paths have bounded jumps and satisfy
\[
             |w|_1+|y-w|_1\le |y|_1+C(1+|p|)
\]
at every vertex \(w\) visited from the initial location \(y\), since the initial and intermediate changes are bounded. Send each charge along its path to \(o_p\) and add flows with signs. For an edge incident to \(w\), the total absolute flow is bounded by
\[
 C e^{-c|p|^\kappa}\sum_{y:\, w\text{ visited}}\mu(y)
 \le C' e^{-c|p|^\kappa+C'(1+|p|)}\mu(w)
                   \sum_{z\in\mathbb Z^n}\rho^{|z|_1}
 \le C''e^{-c'|p|^\kappa}\mu(w).
 \tag{CR8}
\]
There are at most two starting vertices at any location in this pair of lists. This proves absolute convergence at every edge. The divergence identity holds at every vertex by summing the finite paths, including the root by zero total charge. Each vertex has boundedly many potential neighbors in the other list. Give the resulting oriented flow from a \(p\)-vertex \(\alpha\) to a \(q\)-vertex \(\beta\) the name \(Y_{\alpha\beta}\) and put \(Y_{\beta\alpha}=Y_{\alpha\beta}^*\). The sign and adjoint in the charges give precisely the required row totals on both lists.

For a single frequency \(p\), put the Hermitian part of \(T_{(p,y),p}\) on its own diagonal. The skew-Hermitian parts sum to zero. Transport these on the paths of (CR2) to \(o_p\). A skew-Hermitian matrix on an edge has negative matrix on reversal, which is exactly its adjoint. The same argument gives (CR8).

The remaining couplings are \(R_\alpha^{-*}Y_{\alpha\beta}R_\beta^{-1}\). By (CR4) and (CR8) their entries decay as \(Ce^{-c|p|^\kappa}\), since the neighboring \(\mu\) weights are comparable. The row and column counts are bounded by a polynomial in \(1+H\), and every nonzero frequency is beyond the growing auxiliary split up to bounded shifts. Consequently the full outer operator \(S_{\rm out}\) is Hermitian, has bounded jumps independent of \(H\), solves \(S_{\rm out} F=G\), and has norm decreasing faster than every negative power of \(H\). These are bounded-operator identities by the degree and entry bounds. Realify the ordinary solution as in KT Section 4. Adding (CR5) gives a real self-adjoint operator \(S\) satisfying all four identities of (KT2) on the real form.

## 6. Positive motion without another spatial coordinate

For \(\mu\) take the product \(H_X\) of the one-dimensional reversible geometric walks in [D Section 4](../dimensions_20261227/duality_max.md). It has a strict norm gap off the constants and positive entries on all pairs of sup distance at most one, with a fixed positive lower bound there. Let \(K_N=H_X^N\). Choose \(N\) independently of \(H\), at least the full spatial jump bound of Sections 4–5 and large enough that the norm of \(K_N\) off constants is below \(\beta/2\), where \(\beta\) is the desired half-time cutoff multiplier. Thus every required spatial pair has \(K_N(y,y')\) bounded below by a fixed positive number. This includes all equal or neighboring locations.

On cluster means and on each low coefficient use the motion
\[
           B((y,h),(y',h'))=K_N(y,y')p_{h'}
\]
with the half-time multiplier \(\lambda_p\) on each nonconstant low coefficient. On the high channels use \(S\) in counting coordinates, and set the operator to zero on all remaining conditional directions. This gives a self-adjoint half-step \(P_*\) fixing the unit.

Divide a matrix entry by the destination probability **within its cluster**. The mean and low part is \(B\) times
\[
           1+\sum_{p\in\mathcal L\setminus\{0\}}
               \lambda_p Y_p(y,h,\xi)
                       \overline{Y_p(y',h',\xi')}.
\]
As in KT Section 5 this bracket is bounded below by a fixed positive number for sufficiently large \(H\), by the minimum of the heat density and the small angular perturbation. A high entry from channel \(i\) to \(j\) contributes its coefficient \(S_{ij}\) multiplied by the two conditional labels and the factor
\[
                       \sqrt{\pi(y',h')/\pi(y,h)}.
\]
This ratio is bounded on all relevant displacements. The number of labels and their norms are polynomially bounded in \(1+H\), and the high operator is smaller than every inverse power of \(H\). On every pair having a high contribution, \(B\) has a fixed positive lower bound by the choice of \(N\) and \(p_0\). Thus one finite large \(H\) gives a stochastic \(P_*\) with positive entries between every pair of conditional sites at the same or neighboring locations. The only eigenvectors at or above \(\beta\) are the prescribed global ones, since \(B\) has the required complementary gap and the high norm is below \(\beta/2\).

For the exact product equations use \(U\chi_p=Y_p\) on the low set and \(Q\) on the high channels with the counting normalization of Section 3. The two Gram identities and the two propagated high equations hold by Sections 3–5. Low-to-high products occur on boundary frequencies with head amplitude one. Their conditional coefficients \(1/\sqrt{p_0}\) on the heads equal the counting-coordinate lift by Section 3. Conversely high-to-low products have low coefficient \(1/p_0\) at heads and zero on ordinary clusters for the prescribed output. The first cluster averaging in \(B\) sends this to the constant one. All other coefficient checks are the conditional moment identities of KT Sections 2 and 5. Hence \(P_*U=UK_{\tau/2}\) and \(P_*M_{Uf}U=UK_{\tau/2}M_f\).

For a flat quotient perform the invariant low projection of KT Section 6 before squaring. Its lower bracket bound follows by averaging the same positive heat densities. The choice of an invariant shape for the finite cutoff changes only the constants in \(H_1\) and the near and outer estimates. Squaring gives the prescribed positive semidefinite step and all positive-gap words. Conditional atom duplication to the same number \(m_*^n\) at every location, followed by the cube assignment of KL Section 7, gives the whole lattice \(a\mathbb Z^n\) with finite jumps and every nearest-neighbor edge and loop. Finally the replication factors preserve all ordinary Gram budgets on the high-frequency tail, and the principal channels still carry pointwise phase multiplication. The singular-value estimates of CT and CF therefore persist with these new placements. This proves CR. \(\square\)
