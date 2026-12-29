# C1. A gap-free transfer theorem on a line

## 1. Result

Take the exact comparison through five observations of [CT](cubic_time.md), with one complete Laplace band, centered real letter basis \(f_1,\ldots,f_m\), arbitrary finite nonempty list of positive steps, every positive mixed gap and prescribed spacing. Let \(\mathcal S_1\) be the [signed criterion D2](../dcet2/dimension_arrays.md) on a separated line. It concerns the recovered pair data and does not specify the time list.

**Theorem C1.** If \(\mathcal S_1\) holds, the comparison on a line exists at every prescribed finite positive list admitting the large-mark law of [CL](cubic_law.md) at its half-times. There are **no spectral gap, weight, or packet-size assumptions**. One can take the full lattice, bounded observed marks of finite image, full cutoffs, positive semidefinite reversible stochastic transitions, bounded jumps with all nearest neighbors and loops and a positive floor on the nonzero entries. In particular at every list of rational rank \(r\ge2\) admitting this law,
\[
                   n_5=1\quad\Longleftrightarrow\quad\mathcal S_1 .
                                                               \tag{C1.1}
\]
For a complete first band with one centered mode this equivalence holds for **all** prescribed finite lists of rank at least two, since the infinite-square case admits the construction of [CE](cubic_dual.md), and the finite-square case is immediate by cubature as in [CE5](cubic_early.md).

The distinction from [CP](cubic_packet.md) is the absence of any bound on the number of near-coincident energies, even locally in an entire connected component. We use a bounded number of spectral entries in each individual row, decompose local cancellations into small real circuits and transport skew corrections along common intervals. The last step uses the geometry of the line.

## 2. Scalar components with interval support

Use a D2 witness \(Q,d,S,\Delta_p\) at time \(s>0\), in counting slots of bounded multiplicity on \(\mathbb Z\). Fold this to the half-line by taking absolute position, keeping the two original sets of slots at each position separate. This preserves all original equations, bounded propagation and exponential localization of \(d\). Let \(\mathcal H\) denote the reached pair space above the observed band and \(Z\) the column matrix of projected observed products, using unordered pairs of nonconstant indices. Its number of columns is \(q=m(m+1)/2\). Thus
\[
               SQ=Q T,\qquad Sd=QTZ,\qquad
                        T|_{\mathcal H_\lambda}=\tau_\lambda I,\quad
                        \tau_\lambda=e^{-s\lambda}.
\]
Every original cell sees at most a fixed number of distinct energies. Each \(\mathcal H_\lambda\) has dimension at most \(q\).

At one energy \(\lambda\) take all cells where the column block \(Q_\lambda\) is nonzero. Split their sorted list into components at gaps greater than \(2L\), where \(L\ge1\) bounds the propagation of \(S\). Each component \(c\) has an interval \(I_c\) from its least occupied position \(a_c\) to its greatest, or to infinity as appropriate. At each integer \(x\) only a bounded number of intervals occur, since every such interval has an occupied position within \(2L\) of \(x\). For \(Q_c\) the restriction of \(Q_\lambda\) to \(c\), extended by zero, one has \(SQ_c=\tau_\lambda Q_c\): the possible outputs for different components at a given energy are disjoint, so the total identity separates. Put \(G_c=Q_c^*Q_c\). Then
\[
               Q_c^*d=G_c Z_\lambda .                          \tag{C1.2}
\]
Indeed \(Q_c^* S d=\tau_\lambda Q_c^*d\), and \(Q_c\) is orthogonal to \(Q_\mu\) for \(\mu\ne\lambda\), by self-adjointness and distinct multipliers. The same-level overlap with the entire \(Q_\lambda\) equals \(G_c\).

On \(\operatorname{ran}G_c\) use the normalized isometry \(q_c=Q_cG_c^{-1/2}\) and the pair matrix \(z_c=G_c^{1/2}Z_\lambda=q_c^*d\). Split the finite-dimensional input into scalar orthonormal directions indexed by \(i\). Retain their common \(I_i=I_c,\ a_i=a_c,\ \lambda_i=\lambda,\ \tau_i=\tau_\lambda\). Write \(z_i\in\mathbb R^q\) for the respective rows of \(z_c\). By exponential localization of \(d\) and (C1.2),
\[
                               |z_i|\le C e^{-c a_i}.           \tag{C1.3}
\]
The original high inputs embed isometrically by the \(G_c^{1/2}\)'s into these scalar directions, since \(\sum_{c\text{ at }\lambda}G_c=I\). This map intertwines all heats. The normalized column blocks \(q_c\) have mutually orthogonal ranges by the component and energy decompositions, and recompose the original \(Q\) after that input embedding. Denote their scalar entries at one original slot \(u\) at cell \(x\) by \(q_{u i}\). A scalar direction is supported in \(I_i\) and \(\sum_u |q_{u i}|^2=1\). At each \(x\) there are at most \(D\) directions with \(x\in I_i\), for fixed \(D\). For every \(j=1,\ldots,D\),
\[
                     \left\|\sum_i q_{u i}\tau_i^j z_i\right\|
                                   \le C e^{-c x}.               \tag{C1.4}
\]
This is the entry of \(S^j d\), using the full list of directions before any low cutoff.

## 3. Local group cancellation

For large \(R\) keep the active energies \(1+\lambda\ge R\) as the high space, and use the first-shell mask of CT with upper shifted boundary \(R'\) near \(2R\). We may take \(R\) on an unbounded sequence, \(2R\le R'\le2R+1\), with both boundaries at distance at least \(c R^{-C}\) from every shifted energy. This follows by deleting intervals about the polynomially many shifted levels in a unit window, using Weyl counting. Write \(v_i\) for the sine mask on the retained input, constant on either side of \(R'\). Put \(\zeta_i=v_i z_i\). The high isometry after reassembly must reproduce the column matrix with these rows.

At each slot \(u\) of position \(x\), sort the at most \(D\) distinct multipliers occurring there, **including** unretained ones, and also the node zero. Separate into groups at successive gaps \(>e^{-\beta x}\), with \(\beta>0\) small. In each group the diameter is at most \(D e^{-\beta x}\). A group will be called small if its minimum is at most \(e^{-\beta x/2}\). Its members then all satisfy \(\tau_i\le (D+1)e^{-\beta x/2}\). For every non-small group \(G\) one has
\[
                  \left\|\sum_{i\in G}q_{u i}z_i\right\|
                                       \le C e^{-c'x}.             \tag{C1.5}
\]
To see this, interpolate the indicator of \(G\) at this finite list of nodes. A smooth function equal to one on the group interval and zero on all other nodes can be chosen with derivatives through order \(D\) bounded by \(C_D e^{D\beta x}\) by the gaps on both sides, with a one-sided modification at the outer edge. Newton divided differences then bound all coefficients of its interpolating polynomial by \(C_D' e^{D\beta x}\), even with arbitrarily small internal gaps. The constant coefficient vanishes by the zero node. Apply (C1.4), choosing \(\beta<c/(2D)\).

For \(x\le C_0 R\), classify **all retained directions** at \(u\) as small, regardless of their group. Here \(C_0\) is a large fixed constant. They satisfy \(e^{-t\lambda_i}\le C e^{-c_0 x}\) for every preliminary time \(t\) in the finite list, since \(1+\lambda_i\ge R\). For \(x>C_0R\), choose \(C_0\) large enough that a non-small group cannot meet both sides of either cutoff. Indeed a pair of levels on opposite sides must differ in multiplier by at least \(c R^{-C}e^{-s(2R+2)}\), whereas the group's diameter is at most \(D e^{-\beta x}\). Thus every non-small high group is fully retained with constant \(v_i\). It follows that (C1.5) holds with \(\zeta_i\) in place of \(z_i\) on each such group. Moreover, for fixed \(t>0\),
\[
            \left|e^{-t\lambda_i}-e^{-t\lambda_j}\right|
                              \le C_t e^{-\beta' x}\quad(i,j\in G)
                                                                    \tag{C1.6}
\]
by Hölder continuity of \(u^{t/s}\) on the unit interval, with \(\beta'>0\) uniform on the finite list. Small retained directions will be handled separately. In both cases the actual heat factors are at most \(e^{-t(R-1)}\).

## 4. Conformal decomposition of each group

Take one retained non-small group at \(u\). Let \(b=\sum_{i\in G} q_{u i}\zeta_i\). Use the matrix of vectors consisting of \(\zeta_i\) for \(i\in G\) and the \(q\) unit vectors in \(\mathbb R^q\). The coefficient vector \(((q_{ui})_{i\in G},-b)\) is in its kernel. Decompose it into a sum of real kernel vectors each supported on a minimal dependent subset, with coordinate signs conforming to the original vector. Here zeros must stay zero. To prove existence take the cone of kernel vectors in this closed orthant, restrict to coordinates of the original support, and normalize by the sum of signed coordinates. This is a compact polytope. At each vertex the kernel on the support is one-dimensional, since otherwise there is a nonzero tangent direction with zero normalization and one can perturb in both directions. No smaller dependent subset can exist. A convex decomposition at the vertices, followed by undoing the normalization, proves the claim. For a zero vector take the empty sum. Each coordinate's sum of absolute values over the decomposition equals its original absolute value.

For one such summand write \(r_i\) for its physical coefficients on the scalar directions \(i\), omitting zero entries. Its support has at most \(q+1\) members. We have
\[
      \left|\sum_i r_i\zeta_i\right|\le C e^{-c'x},\qquad
            |r_i|\le |q_{ui}| .                                  \tag{C1.7}
\]
Here the first inequality uses the unit-vector coefficients and their conforming signs, and (C1.5). There are at most a fixed number of summands per row since \(D,q\) are fixed. Although the circuits also explain the bounded coefficient count, the proof can take the entire non-small group as **one** summand. In that version (C1.7) is direct from (C1.5), with support bound \(D\). Neither minimality nor sign alignment is essential in what follows. Either choice gives the same estimates.



## 5. A triangular completion with controlled heat differences

We now use the whole non-small groups directly, without circuit splitting. Replace every small retained entry at a slot by its own singleton row. Denote the resulting real matrix on the retained scalar directions by \(A\), with rows still attached to the original positions. Each original retained slot is recovered by summing at most \(D\) rows of \(A\) at that position. Each row has at most \(D\) entries and each column has norm one. Hence \(\|A\|\le\sqrt D\) by row Cauchy–Schwarz. Every nonsingleton row at \(x\) joins indices with
\[
               |e^{-t\lambda_i}-e^{-t\lambda_j}|
                                \le C e^{-\gamma x}              \tag{C1.8}
\]
for all preliminary times \(t\) and fixed \(\gamma>0\), by (C1.6).

Order the retained scalar directions by nondecreasing \(a_i\), breaking ties arbitrarily. There are at most \(D\) entries at each finite origin. The list is finite or has order type \(\mathbb N\). For each \(x\in I_i\) reserve a padding row of amplitude \(w_x=\xi e^{-\alpha x}\) on direction \(i\) only, where \(\alpha>0\) will be chosen small. Put
\[
       p_i=\sum_{x\in I_i} w_x^2,\qquad
       C=I-\operatorname{diag}(p_i)-\theta^2 A^* A .
\]
Choose \(\theta>0\) with \(\theta^2D<1/4\) and \(\xi\) so small that \(\sum_{x\ge0}w_x^2<1/4\). Thus \(\tfrac12 I\preceq C\preceq I\).

There is an upper triangular matrix \(R_0\) with
\[
                      R_0 R_0^*=C,\qquad
             \|R_0\|\le1,\qquad \|R_0^{-1}\|\le\sqrt2 .          \tag{C1.9}
\]
Its diagonal entries are positive. For every nonzero \((R_0)_{ij}\) one has \(i\le j,\ a_j\in I_i\) and
\[
              |e^{-t\lambda_i}-e^{-t\lambda_j}|
                                     \le C' e^{-\gamma a_j}.    \tag{C1.10}
\]

To prove the assertions first use every finite leading principal submatrix of \(C\) and ordinary Cholesky elimination from last to first, so the factor is upper triangular in \(R_0 R_0^*\). If \(i<j\) is an original off-diagonal nonzero, the two directions occurred in a common row at some \(x\ge a_j\). Since \(I_i\) is an interval containing both \(a_i\le a_j\) and \(x\), it contains \(a_j\). All earlier neighbors of a vertex \(k\) at the moment of elimination have intervals containing \(a_k\), so the same conclusion holds for new fill entries by induction. Moreover a created link from \(i\) to \(j\) can be traced to a path of original nonzero entries whose interior vertices all have indices greater than \(j\). Concatenate the two paths at each elimination and erase loops. For a link in the factor, the same assertion holds with endpoints \(i,j\). By (C1.8) each edge of that simple path costs at most \(C e^{-\gamma\max(a_l,a_h)}\) in heat difference for its endpoints \(l,h\). Charge the cost to the endpoint of larger index. Only indices at least \(j\) can be charged, each at most twice. At most \(D\) have any prescribed origin. Summing the geometric tail proves (C1.10), uniformly in the finite restriction.

The factor and its inverse have the norm bounds in (C1.9) on every finite restriction. Extract an entrywise convergent subsequence for both, with the same bounds by testing finite vectors. Their products are the identity on taking entries because triangular multiplication at a fixed pair uses a finite sum. For the Gram products one must exclude escape to high columns. If \(i\le k\) and the finite restriction runs through \(N>k\), the part of row \(i\) on columns \(k+1,\ldots,N\) multiplied by the adjoint of the trailing triangular block equals the corresponding part of row \(i\) of \(C\). The inverse of that trailing block is the trailing block of the inverse, so the norm of this row tail is at most \(\sqrt2\) times the \(\ell^2\) norm of the corresponding tail of the fixed row of \(C\), tending uniformly to zero with \(k\). Hence the limit satisfies the full Gram identity. Every required support and heat-difference bound persists.

Form an isometry \(V\) on these scalar directions by using the rows \(\theta A\) at their original cells, one row of \(R_0^*\) at \(a_j\) for its row \(j\), and all the padding rows. This is (C1.9). At cell \(x\) all involved scalar directions have \(x\in I_i\), and their number, as well as the number of ordinary rows, is uniformly bounded. The old rows are recovered by summing the corresponding first rows and dividing by \(\theta\). No inverse for the true spectral gaps has been used.

## 6. Localized product columns

Write \(\zeta\) for the stacked matrix with rows \(\zeta_i\) and use \(U_t=\operatorname{diag}(e^{-t\lambda_i})\). Define \(d'\) on the rows of \(V\) as follows.

* On each non-small first row take that row applied to \(\zeta\). Its norm is \(\le C e^{-c'x}\) by (C1.5). On small first rows take zero.
* On padding rows take \(w_x\zeta_i\). Add a further \(q\) slots at each cell starting at the least retained origin \(a_*\), with zero \(V\) entries and \(d'\)-block \(w_x I_q\).
* For the correction rows \(R_0^*\), let their matrix of pair values be \(h\). Choose \(h\) by
\[
              R_0 h=(I-\operatorname{diag}(p_i))\zeta
                                -\theta A^* d'_{\rm first}.
\]
This makes \(V^*d'=\zeta\).

In the last equation the right side at index \(i\) is bounded in norm by \(C e^{-c'' a_i}\). The first term uses (C1.3), and the second uses Cauchy–Schwarz on the unit column of \(A\) and the exponential tail of \(d'_{\rm first}\) beginning at \(a_i\). Consequently \(\|h_j\|\le C e^{-c'' a_j}\) by the upper triangular inverse and bounded number of directions per origin. All these rates except the explicit padding rate are independent of \(\alpha,\xi\) under the prescribed norm constraints.

For each preliminary time use an initial diagonal motion \(B_t^0\) on the rows. At each first row choose the heat factor of any one of its entries. At the correction row \(j\) take \(e^{-t\lambda_j}\), and on a padding row for \(i\) use \(e^{-t\lambda_i}\). On the additional \(q\) slots take zero. Put
\[
                    M=[V,d'],\qquad
            N_t=V U_t[I,\zeta]-B_t^0 M .
\]
At each site \(x\), this target has norm
\[
                      \|N_{t,x}\|\le C e^{-\epsilon R-\epsilon x}
                                                                    \tag{C1.11}
\]
for some fixed \(\epsilon>0\), independently of \(\alpha,\xi\). Here and below \(M_x\) has nonzero columns only in the incident directions and the \(q\) pair coordinates. For the first column group \(V U_t-B_t^0 V\), the bound independent of \(R\) follows from (C1.8) and (C1.10), with exact equality on singleton or padding rows. For the pair columns, a non-small first row uses the same heat difference bound because its \(d'\) is the row times \(\zeta\). A small singleton uses the absolute estimate \(e^{-t\lambda_i}\le C e^{-c_0 x}\). On row \(j\) of \(R_0^*\), with \(x=a_j\), the part \(B_t^0 h_j\) is localized. To see that the unweighted row \((R_0^*\zeta)_j\) itself is localized, use
\[
                     R_0^*\zeta=R_0^{-1}C\zeta .
\]
All terms in \(C\zeta\) are exponentially small at their origins except possibly \(\theta^2 A_{\rm small}^* A_{\rm small}\zeta\). But the small rows are singletons. Their Gram is diagonal with entries at most one, so this part is localized by (C1.3) as well. The same upper triangular inverse estimate proves localization. Now (C1.10) controls \(R_0^*U_t\zeta-B_t^0 R_0^*\zeta\). All padding and extra row discrepancies are zero. This yields a bound \(C e^{-\epsilon_1 x}\). The separate bound \(C e^{-t_*(R-1)}\) holds on every row by bounded norms and the high cutoff, where \(t_*>0\) is the least preliminary time. Their geometric mean gives (C1.11).



## 7. Current correction along common intervals

The skew matrices \(D_x=M_x^* N_{t,x}-N_{t,x}^*M_x\) have sum zero since \(M^* VU_t[I,\zeta]=[I,\zeta]^*U_t[I,\zeta]\) is symmetric and \(B_t^0\) is symmetric. By (C1.11) the series is absolutely convergent in norm. For the edge between \(x,x+1\) put
\[
                     F_{x,x+1}=-\sum_{y>x}D_y ,
                \qquad F_{x+1,x}=-F_{x,x+1}.
\]
This is an antisymmetric flow of skew matrices with divergence \(D_x\). Its operator norm is bounded by \(C e^{-\epsilon R-\epsilon x}\). An entry connecting two columns can be nonzero only if both columns are present at **both** cells. In fact that entry needs a nonzero \(D_y\) at some \(y>x\) and at some \(y\le x\) by the zero total. The two relevant column support intervals must therefore cover \(x,x+1\). Here use \(I_i\) for direction \(i\) and \([a_*,\infty)\) for each pair column. This is precisely where the ambient line enters the proof.

Restrict \(M_x\) to incident columns. By its last row groups it has a left inverse \(J_x\) of norm at most \(C/w_x\). Indeed those rows have form \(w_x [I,\zeta|_{\rm inc}]\) and \(w_x[0,I]\). Take the Moore–Penrose choice and extend the inverse by zero on column coordinates not present. Set all absent rows to zero on the finite prefix before \(a_*\). Add the off-site matrices
\[
                  \tfrac12 J_x^* F_{xy} J_y
\]
to the preliminary motion. They are symmetric across edges and their norm is at most \(C_\xi e^{-\epsilon R-(\epsilon-2\alpha)x}\) on \(|x-y|=1\). The exact support property of the flow shows that the skew contribution on the columns at each cell is precisely \(D_x\). The remaining targets \(N'_x\) keep all their entries on incident columns, satisfy \(M_x^*N'_x\) symmetric and have norms at most \(C_\xi e^{-\epsilon R-(\epsilon-2\alpha)x}\). Choose \(\alpha<\epsilon/4\) and \(\xi\) as in Section 5. Then the on-site symmetric repair
\[
                N'_x J_x+J_x^*(N'_x)^*
                            -J_x^*(M_x^*N'_x)J_x
\]
has norm at most \(C_{\alpha,\xi} e^{-\epsilon R}\). This follows exactly as in CT11 since \(M_x J_x\) is a projection. The repaired symmetric motion satisfies
\[
        S_t V=V U_t,\qquad S_t d'=V U_t\zeta,\qquad
                         \|S_t\|\le C e^{-\epsilon'R}.           \tag{C1.12}
\]
Its propagation is at most one and every cell has boundedly many slots.

## 8. Full comparison and dimension

Precompose \(V\) with the isometry of Section 2 on the high original inputs. Recover the original local rows of \(Q\) by summing the appropriate first rows divided by \(\theta\), since the normalization \(G_c^{-1/2}\) cancels against \(G_c^{1/2}\). This operation preserves each original spatial address after folding. On the high spaces, to recover \(Q V_0^{-1}\) rather than \(Q\), also divide by the sine mask value of each group. This value is constant on every retained non-small group by Section 3 and is a single number on the singleton rows. It is bounded away from zero. Thus the lift is uniformly bounded. Apply its transpose and itself to the original bounded local multipliers \(\Delta_p\), including the factor two for the Gram weight \(1/2\) in [CT Section 4](cubic_time.md). This gives the required measured high multiplier in the first family of slots. For the pair columns in this family use \(d'/\sqrt2\). The sine mask is already included in \(\zeta\). Formula (C1.12) gives the stronger propagated identity, and \(V^*d'=\zeta\) gives the compression.

The remaining private families, unobserved low-high coefficients, and primary correction are those of CT. Their estimates use the fixed-cutoff D3 necessary tests available from D2 without any gap condition. The first-family high slots are confined to \(x\ge a_*\) and \(a_*\to\infty\) with \(R\), because each original finite lattice prefix sees only finitely many energies. Their \(d'\) coefficients have exponential localization by Section 6 with a uniform positive rate, while their norms are uniformly bounded at each cell before rescaling by stationary mass. Group into a sufficiently large fixed cell side to absorb the inverse stationary square-root cost and shift one lattice position to keep the root separate. The resulting normalized first-family coefficients tend uniformly to zero. Thus the stochastic verification of CT Section 4 and [CE5 Section 5](cubic_early.md) applies verbatim, including squaring the preliminary steps. This proves sufficiency. The converse at rank above one is D2 necessity. \(\square\)

A finite active spectrum can alternatively be handled by finite positive cubature, tensoring with a fast symmetric-counting reversible line if a full lattice is desired. The construction in this chapter uses the bounded incidence of the original line slots, triangular factorization on ordered interval starts, and a primitive of a zero-sum skew sequence on each pairwise intersection interval. It does not establish the same transfer in arbitrary Euclidean dimension.



## 9. A static interval characterization, without an auxiliary motion

The argument proves a test with **no unknown propagation matrices, no stationarity and no exact auxiliary moment equations involving heat**. This can replace the D2 signed test in the line case.

Retain \(\mathcal H,Z,T\) from Section 2, with any one \(s>0\) in \(T=e^{-sL}\). Seek the following data:

* A real isometry \(J:\mathcal H\to\ell^2(\mathcal I)\) into countably many scalar directions indexed by \(i\), intertwining each energy projection. Thus each direction has a single energy \(\lambda_i\), with repetitions unrestricted. Put \(z_i\) equal to row \(i\) of \(JZ\) and \(\tau_i=e^{-s\lambda_i}\).
* One integer interval \(I_i\subset\mathbb N_0\) of left end \(a_i\) for each direction, possibly unbounded on the right. At most \(D<\infty\) intervals meet any one position. Require \(\|z_i\|\le C e^{-c a_i}\).
* A uniformly bounded finite number of real row vectors \(v_{xu}\) at each position \(x\), supported on the directions present there, with \(\sum_{x,u}|v_{xu,i}|^2\le C\) for each \(i\). Write \(V\) for the row matrix, automatically bounded by incidence and this column estimate. Require
\[
       \left\|\sum_i v_{xu,i}\tau_i^j z_i\right\|\le C e^{-c x}
                       \qquad(1\le j\le D).                       \tag{C1.13}
\]
* A bounded symmetric matrix tuple \(D_p(x)\) in the local rows at \(x\). Require that all the measured high multipliers satisfy
\[
                 A_p=J^* V^*(\bigoplus_x D_p(x)) VJ .            \tag{C1.14}
\]

**Theorem CI.** These conditions are equivalent to \(\mathcal S_1\). It suffices that they hold for some \(s>0\). Equivalently they hold for every \(s>0\), with the exponential constants allowed to change. Consequently (C1.13)–(C1.14) and the stated incidence and size conditions replace the right side of (C1.1). In particular for a simple first probe and a rank-two list, they distinguish a one-dimensional realization from the need for at least two coordinates, independently of the list's actual times.

**Necessity.** In Sections 2–3 the map \(J\) is the orthogonal sum of the \(G_c^{1/2}\) on the normalized components. The rows \(v_{xu}\) are precisely those scalar component rows of \(q_c\). Their column norms are one, and (C1.4) gives (C1.13). The original bounded tuple gives the compression. To change \(s\) to \(s'>0\), split each row's multipliers as in Section 3. On small groups the multipliers raised to any of the fixed positive powers \(j s'/s\) are exponentially small in \(x\). On a non-small group the group sum in (C1.5) is exponentially small and \(u\mapsto u^{j s'/s}\) oscillates there by exponentially little. All constants are uniform by bounded row size. This proves (C1.13) for the new \(s'\) without any change of the other data.

**Sufficiency.** Use the proof of Sections 3–8 with the general rows of \(V\). Neither their orthogonality nor the existence of any original symmetric step enters the grouping and triangular argument. The norm bound of the split row matrix \(A\) is now \(\sqrt{DC}\) instead of \(\sqrt D\), so reduce \(\theta\) correspondingly. All other estimates are unchanged. The reconstruction at the end uses (C1.14). For this implication one can avoid both the auxiliary low cutoff and all stochastic conditions by taking only the first family in Sections 3–7, retaining every energy above \(\Lambda\) with mask identically one. Use one fixed positive \(t\) and a constant replacement for \(R\) in (C1.11). There is no need to separate a low initial band from the high inputs since the row hypotheses are already on \(\mathcal H\). The columns \(V_{\rm new}J\) and \(d'\), the motion \(S_t\) of (C1.12) and the lifted multipliers then solve the signed equations D2. Their rows have uniformly bounded spectral support by interval incidence, the pair columns are exponentially localized, and the sum map on the split original rows is bounded. This proves CI. \(\square\)

A useful check on the information content of this static test is that \(\mathcal D_1(w)\) already follows. Indeed \(\|P_\lambda Z\|_{\rm HS}^2=\sum_{\lambda_i=\lambda}\|z_i\|^2\), and there are at most \(D\) starts per unit position. The sum of these squared amplitudes after start position \(k\) is exponentially small. Hence every energy with weight above \(e^{-R}\) has some start at \(O(1+R)\), giving the count. The additional intervals, the mixed directions and their controlled cancellations account for the fifth multiplier freedom, including the mechanism of [CG](cubic_gap.md).
