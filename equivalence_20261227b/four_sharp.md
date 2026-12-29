# Four mixed observations with one extra spatial coordinate in smooth dimension four

## 1. Result

Fix a closed connected smooth manifold \(Y\) of dimension \(d\le4\) with probability volume, heat \(K_t=e^{-tL}\) for the nonnegative Laplacian, and any complete finite spectral band \(V\) through \(\Lambda\) containing nonconstants. Let the allowed times be a nonempty finite list of positive numbers of rational rank \(r\). A gap is any nonempty composition of the allowed steps.

**Theorem FS.** For any prescribed \(a>0\), all stationary multilinear records through four insertions admit one common realization on the full lattice
\[
                             a\mathbb Z^{r+1}.
\]
The common probability masses are strictly positive. The listed steps commute on the entire atomic space, are reversible and positive semidefinite, have bounded jumps and include every loop and every nearest-neighbor pair. There is a common positive lower bound on their nonzero probabilities. One unital linear isometry identifies \(V\) with the entire atomic cutoff for each listed time. Its representatives have finite image.

Thus for \(d=4,\ r\ge2\) the universal minimum through four is between \(r\) and \(r+1\), by the generic lower bound [FM](five_mixed_lower.md). In particular **three spatial coordinates suffice through four for two independent clocks**. With a single commensurability class [CF](../dimensions_20261227/curvature_four.md) gives a line. In dimensions at most two the bound \(r\) already follows from [FMU](five_mixed_upper.md).

The proof uses only pair products. On the shell of energies \(\asymp E\) there may be order \(E^2\) independent directions. We split them among \(E\) copies, each of size \(O(E)\), with the same initial moments for one heat operator. A common initial Jacobi matrix for that operator permits a local change of the copy coordinates. Only one copy then has a large product component near the beginning of its array. The others can start far from the root. The remaining \(r-1\) heat motions occupy \(r-1\) ordinary path coordinates, with lengths proportional to energy. No folding into separate pairs of coordinates is required.

We give the new finite constructions first. All orthogonal transformations are real. An operator has bandwidth \(b\) if its entries vanish for index differences greater than \(b\).

## 2. Splitting a discrete measure efficiently

**Lemma FS1.** On \(N\) labels suppose a list of \(J\) real functions is prescribed, including the constant. For any power of two \(M\) there exist weights \(w_{ci}\ge0\), \(0\le c<M,\ 1\le i\le N\), satisfying
\[
 \sum_c w_{ci}=1,\qquad
 \sum_i w_{ci} F(i)=M^{-1}\sum_i F(i)
                        \quad\text{for every prescribed }F .     \tag{F1}
\]
Each row has at most \(N/M+2(J+1)\) positive entries.

Start with weights one. For any current row of positive weights \(w_i\) on a set \(S\) of size \(s\), take a vertex of the nonempty polytope
\[
    0\le x_i\le1,\qquad
    \sum_{i\in S} w_i x_i F(i)=\tfrac12\sum_{i\in S} w_i F(i),\qquad
                   \sum_{i\in S}x_i=s/2 .
\]
The point with all \(x_i=1/2\) is feasible, and at a vertex at most \(J+1\) entries can be strictly between 0 and 1. Otherwise a common null direction of the equality constraints supported there would allow two opposite small displacements. Give the children weights \(w_i x_i,\ w_i(1-x_i)\). Since the number of ones and the number of zeros are each at most \(s/2\), each child has at most \(s/2+J+1\) positive entries and half of each parent moment. Iterating \(\log_2 M\) times proves the assertion. \(\square\)

The real functions used below are the entries of matrix moments. The extra unweighted cardinality equation is important. An arbitrary extreme decomposition with the same moments need not achieve the stated simultaneous bounds on the number and size of the rows.

## 3. A local change from a band matrix to a diagonal one

**Lemma FS2.** Let \(D\) be a real diagonal matrix on \(N\) coordinates and let \(O\) be orthogonal with \(O D O^*\) of bandwidth at most \(b\ge1\). There is a sequence \(U_0=O,U_1,\ldots,U_{2N}\) of orthogonal matrices with the following properties. Each \(U_{p+1}U_p^*\) is a direct sum of orthogonal changes on disjoint adjacent pairs and signs on single coordinates. Throughout, \(U_p D U_p^*\) has bandwidth at most \(2b\). The final \(U_{2N}\) is a signed permutation.

Write \(V_j\) for the span of the first \(j\) rows of \(O\), considered as vectors in input coordinates. Let \(V_0=0\). Then \(DV_j\subset V_{\min(N,j+b)}\). Choose an ordering of the coordinate vectors, with successive spans \(E_i\), so that
\[
                             E_i\oplus V_{N-i}=\mathbb R^N .
\]
Inductively \(E_{i-1}\cap V_{N-i}=0\), and the next coordinate vector can be chosen outside their sum, of dimension \(N-1\). This also gives \(E_i\cap V_j=0\) whenever \(i+j\le N\).

At integer time \(p=0,\ldots,2N\) take the flag of spaces
\[
 \begin{split}
      a_j(p)&=\min\big(j,\max(0,\lfloor(p+j-N)/2\rfloor)\big),\\
      V_j(p)&=E_{a_j(p)}\oplus V_{j-a_j(p)}
                            \quad(0\le j\le N).                  \tag{F2}
 \end{split}
\]
These are nested spaces of dimension \(j\), since \(a_j\) and \(j-a_j\) are nondecreasing in \(j\). They start at \(V_j\) and finish at \(E_j\). Choose rows of \(U_p\) as unit vectors in their successive orthogonal differences, starting at \(O\). During a single time increment the only proper prefix spaces which can change have indices of one parity. A change at \(j\) can therefore affect only rows \(j,j+1\) within their common two-dimensional span, with these pairs disjoint. All unaffected one-dimensional spaces require at most signs.

If \(a_j(p)=j\), the space \(V_j(p)\) is invariant under \(D\). Otherwise, for \(j+2b\le N\),
\[
        a_{j+2b}(p)\le a_j(p)+b,\qquad
                      j+2b-a_{j+2b}(p)\ge j-a_j(p)+b .
\]
This follows from the explicit floor formula since the upper truncation is inactive at \(j\). Hence \(D V_j(p)\subset V_{j+2b}(p)\), and the inclusion in the full space suffices at later indices. Symmetry proves the bandwidth assertion. This argument allows repeated eigenvalues. \(\square\)

## 4. Energy shells and the shared moment constraints

As in [FMU Section 1](five_mixed_upper.md), choose \(r\) positive generator times \(\tau_1,\ldots,\tau_r\) whose nonnegative integer sums include all prescribed times. In rational coordinates for the positive list, normalize the vectors onto the hyperplane where the time functional equals one. Enclose them strictly inside a simplex of normalized positive rational directions, take those directions as the rational basis and clear a common denominator in the representations. This construction needs no arithmetic spacing assumption. For \(r=1\), take CF at the common positive divisor and tensor its line step with an independent line mean motion as in FE Section 2, of norm off constants strictly below the generator cutoff. Use the original band labels independent of the extra coordinate. The tensor preserves the observations and the entire cutoff and gives all loops and nearest neighbors on the full plane. Positive integer powers give the prescribed times. Thus we may assume \(r\ge2\) below. Set \(\tau_*=\min_a\tau_a\).

Write \(1,f_1,\ldots,f_m\) for the observed real orthonormal eigenbasis and \(q=m(m+1)/2\). Retain the full smooth spectrum at energies below a large dyadic cutoff \(R>\Lambda+1\). At higher energies retain just the span at each energy of the projections of the \(q\) products \(f_p f_l\), \(1\le p\le l\le m\). Denote its orthogonal sum by \(H\). This is a reducing space of the heats. The low space together with \(H\) contains every band pair product. Work on one shell of \(H\) with energies in \([E,2E)\), where \(E=2^j,\ j\ge\log_2 R\). Let its size be \(N\le C_Y E^2\) by Weyl counting. Omit empty shells. Diagonalize there in an orthonormal basis, writing \(\lambda_i\) for its energies and \(z_p\), \(1\le p\le q\), for the coordinates of the projected pair vectors, using one index for unordered pairs. Smoothness gives
\[
              \max_p\|z_p\|\le C_A E^{-A}\qquad(A>0).           \tag{F3}
\]
For each repeated energy these vectors span its entire retained component. Put \(D=\operatorname{diag}(e^{-\tau_1\lambda_i})\).

We will use a path of identical length \(l_E= C_0 E\) for each of the remaining generators and labels in this shell, with common terminal normalization factors \(F_i>0\) given in Section 5. The integer \(C_0\) can be fixed before the factors are calculated. The following construction works for any such nonzero \(F_i\), and its dimension bounds do not involve their values.

Set \(K=5E\). If there are at most \(K\) distinct energies on this shell, use \(M=1\), \(w_{0i}=1\). Then \(N\le q K\). Otherwise take \(M=E\), a power of two. Use FS1 with the constant and the functions
\[
     i\longmapsto F_i^2 z_{p,i}z_{p',i}
                          e^{-u\tau_1\lambda_i},
      \quad 1\le p\le p'\le q,\quad 0\le u\le2K+1 .             \tag{F4}
\]
Their number is \(O_q(E)\). Write \(S_c\) for the positive support of row \(c\) and \(N_c=|S_c|\). In both cases \(N_c\le C_1 E\) for a fixed \(C_1\) independent of the scale. We will take \(C_0\ge 4+2\lceil C_1\rceil\).

On \(S_c\) use the restricted diagonal operator \(D_c\) and seeds
\[
                  b_{p,c}=(\sqrt{w_{ci}}F_i z_{p,i})_{i\in S_c}.
\]
The list in increasing \(k\ge0\) and then increasing \(p\) of \(D_c^k b_{p,c}\) spans the full \(N_c\) coordinates by finite polynomial interpolation at each distinct diagonal value. Indeed the projected seed list at an energy spans the retained eigenspace, and restriction and scaling by nonzero row factors preserve that spanning assertion on the selected coordinates. Apply Gram–Schmidt in this order, skipping dependencies, and let \(O_c\) be the resulting orthogonal coordinate map.

In each \(O_c\) basis the seeds are in the first \(q\) rows. The matrix \(A_c=O_c D_c O_c^*\) has bandwidth at most \(b=2q\). Multiplying a vector through degree \(k\) by \(D_c\) raises degree by at most one, and each new degree adds at most \(q\) vectors. Symmetry gives both bounds. If \(M>1\), every \(N_c\ge K+1\), and all these initial seed coordinates and the first \(K\)-by-\(K\) corners of \(A_c\) are identical across \(c\). In fact (F1) and (F4) give identical Gram matrices through degree \(K\), each equal to \(1/M\) times the original weighted Gram matrix. They also give identical entries with one extra \(D_c\) between such vectors. The original span through degree \(K\) has rank at least \(K+1\), since a generic linear combination of the \(q\) seeds is nonzero at each of the more than \(K\) energy levels. Its first \(K+1\) translates are independent by Vandermonde. Hence the degree-\(K\) span in every copy has this same rank, and Gram–Schmidt gives the common initial coordinates with consistent signs. This proves all asserted agreements. No control of the numerical condition of these moment matrices is required.

## 5. Product paths with a common initial region

The remaining generator times are indexed by \(a=2,\ldots,r\). Write \(\eta_E=e^{-\tau_* E/2}\), and choose a fixed \(0<\rho<1\) sufficiently close to one that \(2C_0\log(1/\rho)<\tau_*/4\). For each input \(i\) and each such \(a\) take the scalar path on \(v=0,\ldots,l_E\) with quadratic form
\[
      \eta_E\left[\sum_{v=1}^{l_E}(x_v-\rho x_{v-1})^2
                                               +d_{a,i}x_{l_E}^2\right].
                                                                  \tag{F5}
\]
The coefficient \(d_{a,i}\in[0,1]\) can be chosen to give eigenvalue \(e^{-\tau_a\lambda_i}\) with normalized eigenvector
\[
                  F_{a,i}\rho^v y_{a,i}(v),\qquad
      y_{a,i}(0)=1,\qquad\sup_v|1-y_{a,i}(v)|\le C e^{-cE}.      \tag{F6}
\]
Indeed put \(\vartheta=e^{-\tau_a\lambda_i}/\eta_E\le e^{-\tau_* E/2}\), and take \(y_0=1\). The first equation and the interior recurrence are
\[
         \rho^{2(v+1)}(y_v-y_{v+1})
                            =\vartheta\sum_{u=0}^v \rho^{2u}y_u .
\]
While the \(y_v\)'s lie between zero and one, their total drop is bounded by
\(\vartheta (1-\rho^2)^{-1}l_E\rho^{-2l_E}\le C e^{-cE}\).
This verifies the assumption inductively at large \(R\). The last equation gives \(d_{a,i}=\vartheta+y_{l_E-1}/y_{l_E}-1\in[0,1]\). The normalizers satisfy \(1\ge F_{a,i}\ge\sqrt{1-\rho^2}\). Use \(F_i=\prod_{a=2}^r F_{a,i}\) in Section 4. These choices depend on the energy label and common path length, independently of the splitting.

For every copy \(c\) and input \(i\in S_c\) take a cube of \(r-1\) path coordinates \(\mathbf v=(v_2,\ldots,v_r)\). The first motion is the constant multiplier \(D_{ii}\) on this cube. The other motions act separately by (F5) in the corresponding variables. The operators on the orthogonal sum are commuting positive semidefinite contractions of norm at most \(5\eta_E\), by scalar row bounds. Embed an input with entries \(z_i\) by putting the coefficient \(\sqrt{w_{ci}}z_i\) on the tensor product of its normalized paths in copy \(c\). This is isometric by (F1), and the high operators intertwine each corresponding heat on these inputs.

Write \(v=\max_a v_a\). At each depth tuple change coordinates in copy \(c\) by the initial orthogonal map \(O_c\) for \(v\le3E\). From \(v=3E\) onward use the successive maps \(U_p\) in FS2 with \(p=v-3E\) until reaching a signed permutation. Thereafter keep that permutation. This is possible by the choice of \(C_0\). Call the new row position \(i'=1,\ldots,N_c\).

In these coordinates the first motion has row displacement at most \(2b\) and no depth displacement by FS2. Its common initial corners are those of Section 4 when \(v\le3E\). For any other motion the diagonal at fixed \(\mathbf v\) is scalar unless its own path coordinate is \(l_E\), in which case the frame is already a signed permutation. Between two consecutive depths the block is a common scalar times either the identity or one adjacent layer, according to whether the maximum depth moves by zero or one. Consequently the other motions change each index by at most one. If both depths are below \(3E\), consecutive-depth blocks are scalar identities, independent of the copy and label.

## 6. Joining the copies

If \(M>1\), then all copies contain the first \(K\) rows. On the copy indices \(0,\ldots,M-1\) choose an orthogonal \(V\) sending the constant unit vector to \(e_0\), with \(V^{-1}\) a product of \(M-1\) adjacent rotations. One may eliminate the constant vector from the last row upwards. Set
\[
                  t=\max(i'-1,v).
\]
For each fixed \((i',\mathbf v)\) rotate the copy indices by \(V(t)\), where \(V(t)=V\) for \(t\le E\). As \(t\) increases by one past \(E\), undo one adjacent layer at a time by left multiplication, then keep the identity. In particular \(V(t)=I\) by \(t=2E\), since \(M\le E\). In the region where some copies are absent we use the identity only. When \(M=1\) use the identity everywhere. Perform the corresponding conjugation of **all** motions and the same change on the isometry.

To verify locality, consider the matrix between two groups of slots with fixed indices \((i',\mathbf v)\) and \((j',\mathbf w)\). If at least one ending frame \(V(t)\) is not the identity and the block could be nonzero, then both maxima are at most \(2E+2b+1\). For \(E\) sufficiently large all the row indices are then at most \(K\), and both maximum depths are less than \(3E\). In this region the block before conjugation on the copy indices is a scalar multiple of the identity. For the first motion this is the common Jacobi corner from Section 4, and for every other motion it follows from (F5) and the initial constant frame in each copy. The conjugated block is the same scalar times \(V(t)V(t')^*\), of bandwidth at most \(|t-t'|\le2b+1\). Away from these blocks there is no mixing across copies. Thus every displacement in the indices is bounded by a constant independent of \(E\). Moreover **no copy movement is needed when both maxima are at most \(E\)**.

Denote the resulting simultaneous isometry by \(Q_E\). For each prescribed \(z_p\), its vector in the \(\mathbf v\) slice of the original copies before the two changes of frame has entries
\[
        \rho^{\sum_a v_a}\sqrt{w_{ci}} F_i z_{p,i}
                                \prod_{a=2}^r y_{a,i}(v_a).
\]
Replacing the last product by one makes an error in the norm of the entire slice of at most \(C e^{-cE}\|z_p\|\), by (F6), \(F_i\le1\) and \(\sum_c w_{ci}=1\). This bound survives the orthogonal changes. In the leading part, for \(v\le3E\), the first coordinate change sends the seeds into the first \(q\) rows and their coordinates agree exactly across the copies. If \(v\le E\), the second change therefore concentrates them in copy 0 when \(E\ge q\). For \(v>E\) the full leading part has norm at most \(\rho^{E}\|z_p\|\) regardless of the coordinate changes. Consequently for every output slot,
\[
  |(Q_E z_p)_{c,i',\mathbf v}|
       \le C\|z_p\|\left(
          \mathbf1_{\{c=0,\ i'\le q,\ v\le E\}}\rho^v
                           +e^{-c_2E}\right)                    \tag{F7}
\]
for a fixed \(c_2>0\). This estimate also holds for the single-copy case. It uses equality of the first moments in the sole direct direction and only the uniform profile estimate for the other heat directions.

## 7. Placing all shells in \(r+1\) coordinates

Use an integer tag \(j=\log_2 E\) and the following placement of the new slots before grouping:
\[
       x(c,i',\mathbf v)=\big(\xi_c(t),i'-1,\mathbf v\big),
     \qquad
       \xi_0(t)=1+j+\min(t,E),\qquad
       \xi_c(t)=1+j+E+c\quad (1\le c<M).                       \tag{F8}
\]
This is a map into \(\mathbb Z^{r+1}\). If the copy index stays the same, all displacements are bounded by Section 6 and the Lipschitz property of the maximum and minimum. If the index changes from or to zero, at least one maximum is greater than \(E\) by Section 6, so both maxima are at least \(E-(2b+1)\). The difference in first coordinates is therefore bounded by the sum of the copy displacement and \(2b+1\). Between positive copy indices the first-coordinate change is exactly their index change. Thus (F8) bounds all allowed jumps by one fixed constant.

The multiplicity at any integer site is at most two over the entire infinite construction. In fact fixing the last \(r\) coordinates fixes \(t\). For \(c=0\) the first coordinate increases strictly with \(j\). For \(c>0\) the intervals of possible first coordinates
\[
                           [\,2+j+E,\ j+2E\,]
\]
are disjoint for successive dyadic scales and determine \(c\) uniquely. This proves the multiplicity bound without an extra coordinate. The distinction between the initial common region and the later region of actual rotations is essential for the bounded displacement in (F8).

All slots of a shell have radius \(O(E)\). On the leading term of (F7) their radius is \(O(1+j+q+v)\). Take the mean motion \(\mathcal B\) of [FE Section 2](five_max.md) in dimension \(r+1\), with norm off constants below \(\min_a e^{-\tau_a\Lambda}\). It has a positive floor on all loops and sup-distance-one edges, also in symmetric counting coordinates, and cell masses \(\pi_x\) with
\[
                             \pi_x^{-1/2}\le C e^{C'\|x\|_\infty}.
\]
Divide the raw positions in (F8) by a sufficiently large fixed integer \(J_0\), take floors and translate one step if needed. Each cell then holds at most \(2J_0^{r+1}\) slots, and all high motions connect equal or neighboring cells. Choose \(J_0\) large enough that the inverse square-root mass cost absorbs at most half the exponential decay in \(E\) of the second term of (F7), and at most half the decay in \(v\) of the first. The remaining cost \(e^{C''j}\) is polynomial in \(E\) and is absorbed by (F3). Thus for the direct sum \(Q=\bigoplus_E Q_E\) with all high inputs retained we have
\[
          \sup_{x,p,l}
           \frac{\|(Q\,\Pi_H(f_p f_l))_x\|}{\sqrt{\pi_x}}
                             =O_A(R^{-A})\qquad(A>0),            \tag{F9}
\]
uniformly over both observed indices \(p,l\). The finite upper bound on the number of slots at each cell ensures that superposing the shells incurs no divergent count. There is no lower bound assumed on spectral spacings or on the sizes of nonzero pair coefficients.

## 8. Simultaneous stochastic completion

We detail the use of [CF](../dimensions_20261227/curvature_four.md) or [FTS](five_mixed_four.md) to pass from these coefficient arrays to atomic sites. Let \(1,\phi_i\) be the entire low eigenbasis, with the observed nonconstant modes first. Take a positive finite cubature for all products of at most three low modes. With its sample \(y\), take independent auxiliary variables \(Z,V_i\), independent also of \(y\). Here \(Z\) and the unobserved auxiliaries are symmetric signs. Each observed \(V_i\) takes \(0,\sqrt2,-\sqrt2\) with respective probabilities \(1/2,1/4,1/4\). Put
\[
  c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
  \sigma=\epsilon\sqrt{(1-c)/(1+\epsilon^2)},\qquad
  Y_i=\frac{1+\epsilon\sqrt c\,Z}{\sqrt{1+\epsilon^2}}\phi_i(y)+\sigma V_i .
\]
Choose \(\epsilon\in(0,1/8]\) before \(R\) as in FE, with the minimum of the finitely many heat kernel densities and the absolute heat tail at the least time. All \(Y_i\) are centered with identity covariance, and every low triple is exact since the smooth contribution has coefficient \((1+3c\epsilon^2)/(1+\epsilon^2)^{3/2}=1\) and the other terms vanish by centering and parity. We have \(|Y_i-\phi_i(y)|\le4\epsilon\|\phi_i\|_\infty\).

Pad each cell to the same fixed number of high slots, and take independent symmetric signs \(C_a\) for them. Write \(T_{pl}=V_pV_l-\delta_{pl}\) on unordered observed pairs and \(d_{pl,x}=(Q\Pi_H(f_pf_l))_x/\sqrt{\pi_x}\). Tilt the product probabilities in cell \(x\) by the density
\[
                    1+\sigma^{-2}\sum_{p\le l,a}
                                       d_{pl,x,a}T_{pl}C_a .
\]
This lies in \([1/2,3/2]\) for all large \(R\) by (F9). The \(T_{pl}\)'s are centered, orthonormal and orthogonal to every low auxiliary. Their diagonal variance is one by the fourth moment two. The tilt keeps the law of the low variables and preserves orthonormality of the unit and all \(Y_i,C_a\). Also \(\mathbb E_x Y_pY_lC_a=d_{pl,x,a}\) by the term with both low auxiliaries. The finite outcome probabilities have a common floor after \(R\) is fixed.

For generator \(\tau_a\) use \(\mathcal B\) on cell means, \(e^{-\tau_a\lambda_i}\mathcal B\) on the low coefficient functions and the high motion constructed above on the coordinates \(\sqrt{\pi_x}\mathbb E_x(C G)\) of any function \(G\). Take zero on remaining directions. These orthogonal sums commute and are positive semidefinite. For an allowed pair of cells divide the transition entry by the mean transition and the destination conditional probability. The constant and low sum differ by less than half the common minimum from the true heat density for small \(\epsilon\) and large \(R\), using the absolute summability of the heat multipliers times squared suprema. The high correction is bounded by
\[
                 C e^{-\tau_*R/2}
\]
by the fixed number of signs, the high norm estimate and the positive floor on the symmetric mean entries. There are no entries outside the allowed cell pairs. Choosing one sufficiently large cutoff yields a common positive floor on every allowed outcome pair and stochasticity since the unit is fixed. The entire cutoff at each generator consists precisely of the observed labels and the unit, by the complementary norm bound on the mean motion, the small high norm and the low energies.

The common isometry \(U\) on the low modes and \(H\) takes the unit to the unit, low modes to \(Y_i\) and \(h\in H\) to \(C^*(Qh)_x/\sqrt{\pi_x}\). It intertwines every generator. The product of two observed labels differs from the transported smooth product only in the common zero channel by the tilted third moments. Hence every positive mixed central gap annihilates that error. Propagating the two outside letters within the band and pairing the outer pairs across the central gap proves every four-letter observation. Unit padding gives all shorter ones.

For \(M_0\) conditional outcomes numbered \(z=0,\ldots,M_0-1\), place each site at \(a(M_0 x_1+z,x_2,\ldots,x_{r+1})\). This is the full lattice with bounded jumps, loops and all nearest-neighbor edges. Take products of the commuting generators corresponding to the original listed times. The common band complement has the required strict norm bound by multiplication. Products of commuting positive semidefinite operators are positive semidefinite, and the finite list retains the support bounds and floor. This proves FS. \(\square\)

## 9. Higher dimensions and active counting

**Corollary FSd.** Suppose the total number of retained high directions through energy \(E\) is \(O((1+E)^h)\) for a positive integer \(h\). For \(h\ge2\) the proof gives \(n=r+h-1\) and the same common commuting steps. For \(h=1\), [FMA](five_mixed_active.md) gives \(n=r\). In particular for \(r\ge2\) and every smooth dimension a sufficient dimension through four is
\[
                                  r+\lceil d/2\rceil-1 .
\]
For \(r=1\), CF is sharper whenever \(h>1\).

Here are the exact modifications for \(h>2\). Use copy labels \(\mathbf c\in\{0,\ldots,E-1\}^{h-1}\), taking \(M=E^{h-1}\) in FS1 whenever more than \(K\) distinct energies occur. Use \(K=(h+4)E\) in the moment constraints. The support bound of FS1 is \(O(E)\) because \(N/M=O(E)\) and \(J=O(E)\), with \(h\) fixed. If there are at most \(K\) levels, the single-copy bound is again \(O(E)\). A uniform vector on the copy grid can be brought to its corner by \((h-1)(E-1)\) layers of orthogonal changes on disjoint nearest-neighbor pairs. Along each coordinate successively apply the one-dimensional elimination on all parallel lines simultaneously. This uses no change in any of the moment constraints.

Keep the copy rotation fixed until \(t=E\) as in Section 6, then undo these layers by \(t=h E\). Start the spectral frame change of Section 5 after \(v=(h+1)E\), enlarging \(C_0\) accordingly. For large \(E\), any interaction affected by the copy rotations still lies in the common \(K\)-row prefix and the initial constant spectral frames. Thus the copy displacement is bounded in each coordinate, and (F7) holds with copy zero now the corner \(\mathbf c=0\).

In (F8) append \(c_2,\ldots,c_{h-1}\) as additional coordinates and set
\[
    \xi_{\mathbf0}(t)=1+j+\min(t,E),\qquad
    \xi_{\mathbf c}(t)=1+j+E+c_1 \quad(\mathbf c\ne0).
\]
The intervals \([1+j+E,j+2E]\) for noncorner copies are pairwise disjoint across dyadic scales. At fixed values of the remaining coordinates, the corner position still increases strictly in \(j\). Thus multiplicity is at most two. All other estimates are unchanged. There are \(h-1\) copy coordinates, one direct row, and \(r-1\) depth coordinates. This proves FSd. \(\square\)

### Finite diagnostics

For FS1 a finite test split 160 distinct nodes into four positive-weight lists carrying identical scalar moments through degree 41. Chebyshev coordinates were used for the moment equations, an invertible polynomial basis change. The four support sizes were \(73,73,71,74\). The maximum moment error was below \(8\cdot10^{-13}\) and the largest entrywise difference in the common 21-row corners was below \(5\cdot10^{-15}\). For FS2 I tested 183 frames in nine schedules of sizes \(5,10,14\) and initial bandwidths \(1,2,4\). The maximum off-band residual of the conjugated motions and frame changes was below \(6\cdot10^{-15}\). For the placement (F8), 449,376 test slots in five dyadic shells gave maximum multiplicity two. These are finite arithmetic checks. The exact simultaneous and infinite-shell conclusions rely on the proofs above.
