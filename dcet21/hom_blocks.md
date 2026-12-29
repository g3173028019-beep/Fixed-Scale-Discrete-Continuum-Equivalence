# Uniform time intervals with unbounded spectral multiplicities

## 1. The criterion

Use a closed connected smooth Riemannian manifold with probability volume, nonnegative Laplacian \(L\), and a nonconstant complete finite band through \(\Lambda\), with centered real orthonormal eigenletters \(f_1,\ldots,f_m\). Let \(\mathcal H\) be a real closed subspace containing the band, reducing the heat and all letter multiplications. One can take the full space, or the reached space of the all-order comparison. Suppose the continuous kernel of \(e^{-t_0L/2}\Pi_{\mathcal H}\) has positive minimum for some \(t_0>0\). This holds at all \(t_0>0\) on the full space, or on reached spaces closed under absolute values, and at sufficiently large \(t_0\) on arbitrary reached spaces by [SG, Section 4](../dimensions_20261227/spectral_graph.md).

Take an orthogonal decomposition into nonzero finite-dimensional real spaces
\[
             \mathcal H=\bigoplus_{x\in X} H_x,\qquad
             L|_{H_x}=\lambda_x I,\qquad
             T^p_{yx}=\Pi_y M_{f_p}|_{H_x}.
\]
Here \(\Pi_x\) projects onto \(H_x\), and different blocks may have the same energy. Include identities among the allowed arrows. Suppose the following hold.

1. The number of target blocks \(y\) with a nonzero arrow out of \(x\) is at most \(\Delta\), uniformly in \(x\).
2. With all intermediate vertices and letters free,
\[
 d_x(k)=\dim_{\mathbb R}\operatorname{span}
   \{T_l\cdots T_1:H_x\to\mathcal H,\quad
         l\le k,\quad\text{successive arrows composable}\}
                         \ \le C(1+k)^C                              \tag{HB1}
\]
uniformly in \(x\). Include the empty product. This counts **operators on one source block**, not the sum of dimensions of the individual reachable subspaces.

**Theorem HB.** Under these hypotheses one common positive-mass countable model exists with bounded observed labels and bounded jumps on a full Euclidean lattice of some finite dimension at every prescribed positive spacing. The model works for all \(t\ge t_0\), with one law and one identification, jumps bounded by \(C_0(1+t)\) and positive entries bounded below on every compact time interval on their respective supports. Each step is reversible and positive semidefinite and has exactly the designated full cutoff. One unital isometry \(U\) from \(\mathcal H\) into the stationary space satisfies
\[
 \begin{split}
   P_tU&=Ue^{-tL},\qquad U^* M_{Uf_p} U=M_{f_p}|_{\mathcal H},\\
   P_t M_{Uf_p}U&=Ue^{-tL} M_{f_p}|_{\mathcal H}.
 \end{split}                                                       \tag{HB2}
\]
In particular every stationary word at all orders with positive mixed composition gaps is correct. The steps need not commute on the unseen complement. The dimension is independent of the upper time endpoint. The jump constant and the model can depend on \(t_0\). The [normal homogeneous application](hom_casimir.md) covers arbitrary compact connected groups and their closed subgroups.

The graph of nonzero arrows can have more vertices in a ball than are reachable by nonzero products of the corresponding length. We never assume polynomial ball growth of that graph. Nor is any bound assumed on \(\dim H_x\) or the numerical gaps between the energies. We give the proof in sufficient detail to indicate where uniformity in time and independence of multiplicities enter.

## 2. Localized profiles on spaces of actual paths

The following lemma is independent of the manifold. Write \(H=\bigoplus H_x\), allowing a restriction to any union of blocks. The compressed multiplications are denoted by \(A_p\). Their blocks and their transposes are among the arrows. On a restriction the product spans in (HB1) can only decrease.

**Lemma HB3.** For any \(\eta>0\) there is a countable family \(V_s\) of block-diagonal operators on \(H\) such that
\[
 \sum_s V_s^*V_s=I,\quad
 \left\|\sum_s V_s^*A_p V_s-A_p\right\|\le\eta
                                            \quad(1\le p\le m).
                                                                  \tag{HB3}
\]
Each \(V_s\) vanishes outside at most \(C_\eta\) blocks, and each block occurs in at most \(C_\eta\) members of the family. In both incidence statements, pairs of incident blocks are joined by nonzero products of length at most \(C_\eta\) to their common center. The constants depend only on the uniform bounds, the letter norms and \(\eta\).

**Proof.** From each source \(s\) let \(F^s_j\) be the span of the images of all products through length \(j\) on \(H_s\), with \(F^s_{-1}=0\). These spaces split by blocks. Write \(P^s_{x,j}\) for the projection in \(H_x\) to the \(x\) part of \(F^s_j\ominus F^s_{j-1}\). For an arrow \(T:H_x\to H_y\),
\[
         P^s_{y,i} T P^s_{x,j}=0 \quad\text{if } |i-j|>1.
\]
Indeed \(T,T^*\) raise the respective filtrations by at most one. They also preserve the closed reachable spaces and their orthogonal complements in the appropriate source and target blocks. If \(P^s_{x,j}\ne0\) then some nonzero product of length at most \(j\) connects \(s\) to \(x\). As a function of the start, the number of distinct endpoints attainable by nonzero products through \(j\) is bounded by (HB1), since the ranges in distinct blocks are orthogonal. Reversal and adjunction give the same bound on sources at a fixed endpoint.

Take \(0<a<1/2\), \(J=\lceil a^{-2}\rceil\). Form the column
\[
      Z_x=(Z_{sx})_s,\qquad
      Z_{sx}=\sum_{j=0}^J e^{-aj}P^s_{x,j},\qquad
      X_x=(Z_x^*Z_x)^{1/2},\qquad W_x=Z_xX_x^{-1}.
\]
The direct sum target uses one copy of \(H_x\) for each \(s\). We have \(I\le X_x\le C a^{-C}I\), since \(s=x\) contributes the identity, and there are only polynomially many contributing \(s\). Write \(\widetilde T\) for the direct sum of copies of \(T\), and put \(E_T=Z_y T-\widetilde T Z_x\). We claim
\[
                       \|E_T X_x^{-1}\|\le C a\|T\|.             \tag{HB4}
\]
For the three diagonals \(i-j=0,\pm1\) with \(i,j\le J\) the weight difference has modulus at most \(2a e^{-aj}\). For each diagonal separately, square the norms on a vector \(u\), using orthogonality of output shells within each \(s\). Summing over \(s\) gives a bound \(4a^2\|T\|^2\|Z_xu\|^2\) per diagonal. The two boundary terms have norm at most \(C(1+J)^C e^{-aJ}\|T\|\) by the same count through \(J+1\), hence are \(O(a)\|T\|\). This proves (HB4), including its reverse for \(T^*\).

The normalization has to work in operator norm independently of dimension. Set \(B=(X_y T-T X_x)X_x^{-1}\). Expanding the difference of squares gives
\[
 \begin{split}
 X_y B+B X_x&=X_y C_T,\\
 C_T&=W_y^* E_T X_x^{-1}
               -(E_{T^*} X_y^{-1})^* W_x .
 \end{split}
\]
Thus \(\|C_T\|\le C a\|T\|\). Integrating the Sylvester equation yields
\[
 \|B\|\le\|C_T\|\int_0^\infty
                   \|X_y e^{-uX_y}\| e^{-u}\,du
          \le C a(1+|\log a|)\|T\|.
\]
The integral uses \(\min(\|X_y\|,1/(eu))\) for the first factor. From \(W_y T-\widetilde T W_x=E_T X_x^{-1}-W_y B\), the same estimate holds for the normalized difference. Put \(V_s|_{H_x}=Z_{sx}X_x^{-1}\). The \(y,x\) block error of the compression is bounded by \(C a(1+|\log a|)\|T\|\), since \(W_y\) is an isometry. At most \(\Delta\) blocks occur in any row and column, so Cauchy–Schwarz or the Schur bound finishes (HB3) for sufficiently small \(a\). The incidence bounds follow from the count through \(J\). \(\square\)


## 3. A polynomial filtration with tridiagonal arrows

Write \(s_0=t_0/2\). Use the head parameters \(\delta,\vartheta,b,d_0\) of [O1](../dcet2/orders_replication.md) and [D, Sections 1–3](../equivalence_20261227b/degree.md) with the kernel minimum at \(s_0\) and the absolutely summable heat bound there. Positivity persists for every later time by applying the full heat in one variable. All finite probability arguments in D apply to this reducing space: the eigenfunctions in use are smooth, multiplication by an observed letter preserves \(\mathcal H\), and its projected heat kernel supplies the positive lower bound.

For \(R>\Lambda+1\) include all blocks of energies \(<R\) in the low space, and let \(H\) be the orthogonal complement in \(\mathcal H\). Define \(F_0\) to be the low space and, recursively, \(F_k\) the span of \(F_{k-1}\), all blocks of energy \(<R(k+1)\), and all \(T^p_{yx}\Pi_x F_{k-1}\). These spaces split by blocks. For \(k\ge1\) take raw levels \(H^{(k)}=F_k\ominus F_{k-1}\) with orthogonal real bases respecting the block splitting. Using (HB1) at every starting block of energy \(<R(k+1)\), one obtains
\[
              \dim F_k\le C(1+k)^C
                     \sum_{\lambda_x<R(k+1)}\dim H_x
                 \le C'(R(1+k))^{C'} .                            \tag{HB5}
\]
Indeed every descendant of a spanning vector is a product of length at most \(k\) on a starting vector in that prefix. The last estimate uses the smooth Weyl upper bound. Thus all spaces are finite, smooth and their union dense. The projections to raw levels commute with all the block projections and every heat. Adjoint closure shows that all arrows are tridiagonal in the raw levels. The raw space \(\Pi_x H^{(k)}\) is zero unless \(\lambda_x\ge Rk\). All high cross products \(h_{pi}=\Pi_H(f_p\phi_i)\) of [O1](../dcet2/orders_replication.md) lie in \(H^{(1)}\). This filtration makes **no** assertion that an individual large block enters at a single raw level.

Write \(A_p=\Pi_H M_{f_p}|_H\), \(T_s=e^{-sL}|_H\), and use \(E_0:H^{(1)}\hookrightarrow H\). The objective of Sections 4–6 is a single counting-coordinate high frame \(Q\), a map \(J\), and symmetric local matrices \(D_p,S_s\) satisfying
\[
 \begin{split}
 Q^*Q&=I,\quad Q^*D_pQ=A_p,\quad Q^*J=E_0,\\
 S_sQ&=QT_s,\quad S_sJ=QT_sE_0,\quad S_sD_pQ=QT_s A_p,\qquad
                           \|S_s\|\le C e^{-c R},\quad s\ge s_0 .
 \end{split}                                                     \tag{HB6}
\]
All common placement constants below are independent of \(R\), with the polynomial occupancy dependence explicitly permitted in O1.

## 4. Boundedly many blocks in the initial directions

Use the head and the slack of [O4, Section 3](../dcet2/orders.md) with raw level \(k\) as shell \(k-1\). In detail, for \(j=k-1\) set
\[
  u_k=\cos(\vartheta+(\pi/2-\vartheta)\min(j/W,1)),
  \qquad v_k=\sqrt{1-u_k^2}.
\]
Write \(U_0,V_0\) for the corresponding diagonal operators. The head has space \(V_*\oplus H^{(1)}\) with \(V_*=\bigoplus_{k\le W}H^{(k)}\). At the head take \(Q=(U_0,0)^\top\), \(J=(E_*/\cos\vartheta,bI)^\top\) with \(E_*\) the inclusion into \(V_*\), and \(D_p=(\Pi_{V_*}A_p|_{V_*})\oplus0\). Elsewhere \(J=0\), and \(D_p\) must be diagonal with tuples in \((1+2\delta)\operatorname{conv} f(M)\). Before weighting the ordinary rows on the right by \(V_0\), their required ordinary Gram is \(I\) and weighted Gram is
\[
             B^p_{kl}=\frac{1-u_k u_l}{v_k v_l}(A_p)_{kl}.
\]
Here the subscripts denote raw levels. The quotient is one on the diagonal and differs from one by \(O_\vartheta(W^{-2})\) for neighboring levels.

Use the real nonnegative unit profiles \(w(k)\) of [O4, Section 3](../dcet2/orders.md), supported at consecutive indices and rotated through a quarter circle over \(N\) levels. Thus each index \(\alpha\) is active on at most \(2N+1\) consecutive levels. Write \(C_\alpha\) for the diagonal weight \(w_\alpha(k)\). We have \(\sum_\alpha C_\alpha^2=I\). For each \((s,\alpha)\) use the finite-rank map \(Y_{s\alpha}=V_s C_\alpha\) of (HB3). Its domain support lies in at most \(C_\eta\) blocks and \(2N+1\) consecutive raw levels, despite the possibly large range of \(V_s\) in its own block. Its image consists of smooth functions.

On an orthonormal basis of the image take finite probability cubature matching the inner products and the inner products after each letter multiplication. Finite convexity gives at most \(1+(m+1)(\dim\operatorname{ran}Y_{s\alpha})^2\) outcomes. Pull the evaluation rows back through \(Y_{s\alpha}\), weighting by the square roots of the probabilities and by \(\sqrt{1-\delta}\). Use tuple \(f(y)/(1-\delta)\) at a cubature node \(y\), taking \(\delta\) small as in O4. The total ordinary Gram is \((1-\delta)I\). The weighted Gram for \(p\) is
\[
             \sum_\alpha C_\alpha
                      \left(\sum_s V_s^* A_p V_s\right) C_\alpha .
\]
Its difference from \(B^p\) has operator norm at most \(\eta+C(N^{-2}+W^{-2})\). Indeed averaging by the \(C_\alpha\) is a unital contraction, and averaging \(A_p\) itself changes just the adjacent raw diagonals by \(O(N^{-2})\). The residual is supported on the block graph since \(V_s\) is block diagonal. The average of \(A_p\) alone is supported on adjacent or equal raw levels. For the part involving \(\sum_s V_s^* A_p V_s-A_p\) the raw level difference can instead be as large as \(2N\).

Here is the precise correction, to account for that larger width. Regard \(\Pi_x H^{(k)}\ne0\) as one subspace. Each is incident with at most \((4N+1)\Delta\) subspaces in the residual, including itself. Fix \(c_0>0\) with \(0,\pm c_0 e_p\) in the convex hull of the observed tuple. Take \(W=N\) large first, then \(\eta\) sufficiently small, so the displayed error bound is less than \(c_0\delta/(8m(4N+1)\Delta)\). This is possible since the non-\(\eta\) terms are \(O(N^{-2})\). Decompose the symmetric residual for each \(p\) into each diagonal subspace restriction and each off-diagonal pair with its transpose, each of norm at most the same bound. On the entire one- or two-subspace space of each piece, use its real orthonormal eigenbasis as rows with squared amplitude \(\delta/(8m(4N+1)\Delta)\). Use the eigenvalue divided by this squared amplitude as tuple coordinate \(p\), with the others zero. This corrects the weighted Grams exactly, costing at most \(\delta I/8\) of ordinary Gram, diagonal in the raw basis.

After right multiplication by \(V_0\), call the resulting off-head rows initial rows. The remaining ordinary Gram is diagonal and bounded below by \((\delta/2)\sin^2\vartheta\). The initial rows have norm at most one by the ordinary Gram bound. Each is supported on a bounded number of level-block pairs and the numbers through initial level \(n\) are polynomial in \(Rn\), uniformly in \(R\), by (HB5) and the two incidence bounds of HB3. This completes the initial step.


## 5. Networks with a fixed source block

Use the following modification of [O6](../dcet2/orders_network.md). A finite alphabet of bounded real operators on \(H\) is formed from the heat \(T_{s_0}\) and the partial shifts that act on \(H_x\) by
\[
                         e^{-s_0\lambda_x}T^p_{y x} ,            \tag{HB7}
\]
where for each \(x\) the high neighbors are enumerated in at most \(\Delta\) slots, \(y\) is the neighbor in the specified slot, and absent choices give zero. Each letter is well-defined and bounded by the uniform degree and multiplier norm. The operator associated with a word on a **specified source** \(x\) has range in a single block, computable from the word and \(x\). Its span through length \(l\) has dimension at most \(C(1+l)^C\) by (HB1), since each such word differs from an actual path by a scalar on that source. Identity choices may also be used.

**Local version of O6.** For \(L=2^{2^h}\) and any fixed scale factor \(D\ge1\), there is for each \(x\) a length-\(L\) network as in O6, evaluating the letters (HB7) and \(T_{s_0}\) multiplied by \(D\), together with the unscaled identity. At every state the operator on \(H_x\) maps to a single block. In addition to the common digit schedule and all bounds of O6, the live digits and the original \(x\) determine the value and the current output block. Terminal symbols consist of words.

For the verification take the maximal determinant bases of O6 separately on the source \(x\) for each length budget. Choose them from the nonempty scaled words and retain a formally independent empty word. Any basis so chosen splits by final block because maps with different final blocks lie in a direct sum. Consequently an expansion and all its partial sums for a nonzero word still have the same final block. At the start of a new child interval in Section 3 of O6, the old word \(CB\) on \(H_x\) has a single target \(H_y\). While expanding it in the new basis, run the fresh child network with source \(y\). Before any old digits are erased the selected basis number is complete, so it determines this same \(y\) thereafter. The partial-sum factor remains a map \(H_x\to H_y\) throughout. During the child network its own output block is determined recursively from \(y\) and its digits. This proves the one-block and digit assertions by induction. Zero products may be omitted in splits. A zero partial product produced by composition may be left as a tagged zero until the next split, carrying the nominal target of the last factor. Undefined choices are omitted. The same base rule storing all choices over a fixed bounded interval works, with the formal empty path kept unique. The coefficient and word bounds use only the uniform polynomial dimension at each source. The schedules can hence be fixed identically for all sources. At a fixed source the uniform count in every digit window and at every terminal tick is exactly as in O6, Section 4. We will keep the source determined by other live labels whenever such a network is in use.

### Choice of levels and outer codes

Use integer \(k\ge1\) for a raw level. Fix the initial head and rows of Section 4. Reserve a filling row in every raw direction \(e_i\), and in both directions \(e_i\pm e_j\) for \(i\ne j\) whose raw levels have ratio between \(1/4\) and \(4\). Their final scalar amplitudes may be zero. Split every initial and potential filling direction into its raw level-block pieces, normalizing nonzero pieces as seeds. Give each occurrence its own code. The number of siblings is bounded independently of \(R,k\), and the levels of siblings are comparable. The number through level \(k\) is polynomial in \(Rk\). Include all raw basis vectors as additional distinguished starts.

At a sufficiently large level \(k\), use
\[
       L=L(k)=\max\{2^{2^h}:2^{2^h}\le k^{1/4}\},\qquad
       D=D_L=\exp(s_0 R L^3/20).
\]
Then \(k^{1/8}< L\le k^{1/4}\). A stage starts with a seed, a raw \(e_i\), or \(C e_i\) for a preceding terminal symbol \(C\) evaluated on the block of \(e_i\), where \(k\) denotes the level of \(e_i\). For a seed its level is \(k\). We retain only starts generated by the following recursion.

For an incoming direction \(v\), its coordinates lie in a single block \(H_x\). Perform the raw-label split and old-code erasure of [O7, Section 4](../dcet2/orders_growth.md) over a simultaneous run of the source-\(x\) network. Thus the values are \(C_t \Pi_I v\) for partial subsets \(I\) of the raw coordinates of \(v\). During the first third, split these coordinates by binary prefixes to singletons \(j\), transferring the last coefficient to its edge, thereafter using \(C_t e_j\). Erase the old code only in the last third, and enter the new start \(C_L e_j\) at the end. Until the raw label is complete the original start code specifies \(x\). After this split the new raw label \(j\) lies in the same \(H_x\) and therefore specifies the same network. All erasures are legitimate. No code for an arbitrary trajectory of block choices is needed. An identity-only run from a start resolves it into distinguished raw vectors. From any intermediate state, take identity choices to the end and then through one further fresh stage to do the same. For bounded starting levels use direct expansions into the distinguished raw basis, both for the identity and for each requested target. Bounded levels can be treated simultaneously because the raw shifts are at most one.

### Uniform control of vectors and coefficients

At a start of large level \(k\), its support lies in levels \(k+O(k^{1/4})\) and its norm is at most one. Indeed a seed and a distinguished raw vector have these properties. At the next start \(C_L e_j\), with raw label at level \(k_j\), the preceding support estimate gives \(k_j=k+O(k^{1/4})\), so \(L\le 2 k_j^{1/4}\). Each letter moves a raw level at most one. This closes the support induction with constant two for starts, once the initial threshold is large. The same estimate with a larger constant holds for all intermediate states. Newly generated direct starts below threshold stay in a fixed level bound and the support-ratio bound of four holds for their incoming words by taking the threshold large. The scaled letter norm along all paths in a large stage is bounded by
\[
                C D_L e^{-s_0 R k/2}\le e^{-s_0 R k/4}.
\]
This uses (HB5) and applies also to partial subsets of the starting vector. Terminals are words. Intermediate states have coefficient absolute sums bounded by \((2L)^C\), with the empty word separate, proving the norm bound. The coefficients placed on split edges have modulus at most one.

Every stage vertex is thus in a single block \(H_y\) and in raw levels of ratio at most four. For any \(s\ge s_0\), applying the true heat or a partial shift after it to such a vertex requires just multiplying the corresponding scaled-letter expression by
\[
                  D_L^{-1} e^{-(s-s_0)\lambda_y}.
\]
The coefficients of a directed term from scale \(k\) therefore have modulus at most \(C e^{-cRk^{3/8}}\), uniformly in \(s\), before any polynomial prefactors. This uniform scalar conversion is the essential change from the finite-list result. Direct starts also satisfy this bound after changing constants. For an initial or filling row use the sum over its bounded number of seeds, multiplying by the appropriate outgoing coefficient on each seed separately. A head row can instead be expanded directly on its bounded set of raw levels.


## 6. Growth, placement and symmetry

### Geometry of the stage graph

Use the undirected graph of the local relations including identities, connecting an initial or filling row to its seed rows. A direct use of a seed relation from its parent therefore costs at most two. At bounded levels include the finite head and all direct edges as specified above.

Here are the uniform counts needed from [O7, Sections 5–6](../dcet2/orders_growth.md), with the present level conventions. Enumerate raw and seed indices through increasing level using \(O(\log(2+k))\) bits and a tag of at most \(C R^C\) values, by (HB5) and the seed bound. For a fixed stage length \(L\), all old and new levels are at most a fixed power of \(L\). The incoming length \(L'\), when present, belongs to \([c k^{1/8}, C k^{1/4}]\). Only boundedly many values \(2^{2^h}\) occur in this range. Include the incoming length and the terminal bits in the old start code. Pad the outer start and raw labels to the same lengths for all stages of length \(L\). The tag identifies an index within a group and does not affect event times. There are \(O(\log(2L))\) ordinary bits and at most two tags. The O6 digits are scheduled independently of the particular source and its actual operator values. Split and erase the outer digits and tags in the first and last thirds on transitions of valuation \(\lfloor(3/5)\log_2 L\rfloor\), above the valuations used in O6. Each tag needs just one event.

All states of a fixed length and tick are now specified by the same live digits, independent of the source convention. Indeed the source of every operator is determined by the old start code or the already complete new raw label. This also specifies which binary expansions are used at nested subintervals, by the source version of O6. Consequently on any interior window of \(2r+1\) ticks the possible states at any one destination tick within distance \(r\) of a fixed state number at most \(C R^C(1+r)^C\). O6 gives this for the inner digits, and only \(O(\log(2+r))\) outer bits can change, since if \(L^{3/5}>8(r+1)\) at most one outer event occurs. The two tags give just a fixed polynomial in \(R\).

At a terminal boundary identify each terminal state with the corresponding next start, with the formal empty terminal output using the distinguished raw start. Keep nonempty histories separate for different incoming lengths. Inside a fixed incoming length and for a fixed new raw index, a nonempty terminal symbol already determines that state, since the old code was erased. This applies even when the terminal symbol coincides as a vector with a different one. Thus degrees are polynomial in \(R\). There are polynomially many states through scale \(k\) in \(Rk\), with the old level used as scale in the first part and the new level once erasure begins.

To see the uniform ball bound, separate all short stages \(L^{3/5}\le 100(r+1)\). These and the direct initial range together contain polynomially many states in \(R(1+r)\). A long stage cannot be traversed from end to end by \(2r\) steps. Within \(2r\) of either end there are no outer events. At a seed boundary the outgoing initial window retains the entire start code, so that the only changes of start there use its parent and boundedly many siblings. At an ordinary boundary the raw label is fixed on both sides. Visits to the initial windows of outgoing stages return to the same boundary state since the whole start is frozen. Within any incoming length the terminal window is controlled by the interior estimate, and changes to a different incoming length for this raw label can only use the unique empty terminal state. Each of the boundedly many such windows can be entered at the initial label or the empty label, so the count remains polynomial. For a path meeting a short stage, restart this estimate after the last short vertex. Taking their union gives the required bound over the original ball. This proves
\[
                     \sup_v |B_r(v)|\le C R^C(1+r)^C .            \tag{HB8}
\]
The argument also covers the uniformly bounded number of tuple copies per vertex, and the edges of length two mentioned at the start. It gives polynomial dependence on \(R\), as required for the final probability step.

### Completing the frame

At every network vertex with vector \(u\) take rows in direction \(u\) with tuples \(0,\pm c_0 e_p\), using equal amplitudes \(\gamma=c_1(Rk)^{-C_1}\) at its scale \(k\). Their total weighted Grams vanish. Choose \(C_1\) large and then \(c_1\) small, so their ordinary Gram in the raw basis has absolute row sums below \(\delta\sin^2\vartheta/4\). This follows by summing \(\gamma^2\|u\|_1^2\), since the norm bound and raw support estimate of Section 5 give \(\|u\|_1^2\le C(Rk)^C\), and the count through each scale is polynomial. The ordinary off-diagonal entries occur only on reserved pairs. For each remaining required entry \(z_{ij}\), \(i<j\), use the row \(\sqrt{|z_{ij}|}(e_i+\operatorname{sgn}(z_{ij})e_j)\) on one of its reserved places. Use zero on the unused place and the zero tuple on all these rows. At each diagonal the expense equals its required absolute off-diagonal row sum and is less than the reserved slack. The remaining diagonal is filled by the individual raw rows. This proves the first line of (HB6).

### Applying the symmetric routing lemma

With \(\mathcal K=H\oplus H^m\oplus H^{(1)}\), form the operators
\[
 F=[Q,D_1Q,\ldots,D_m Q,J],\qquad
 B=[I,A_1,\ldots,A_m,E_0],\qquad G_s=Q T_s B .
\]
We have \(Q^*F=B\), so \(F^*G_s=B^*T_sB\) is symmetric. A nonhead row \(q\) of \(Q\) with tuple \(d\) contributes \((q,(d_p q)_p,0)\) to the rows of \(F\), and \((T_s q,(A_p T_s q)_p,E_0^* T_s q)\) to \(G_s\). The heat preserves each raw level. The last component therefore occurs only at bounded levels, where all expansions are direct. Use the row scales \(\gamma\) from the network and \(\gamma=1\) on all other rows, including filling rows. In particular no small cubature weight, filling amplitude or nonzero block singular value needs to be inverted.

At a distinguished raw vector keep its row directions with zero and positive tuples as basis vectors of the first \(m+1\) summands. Their fixed triangular change of basis is uniformly invertible. The final summand comes from the second part of the head with pure directions \(b e_i\). These are the Riesz basis required in [O2](../dcet2/orders_routing.md). Resolve arbitrary tuples by the zero and positive tuples at the same vertex, using the difference divided by \(c_0\) to isolate each middle channel. Apply the identity trees of Section 5 to these directions to obtain the required finite decompositions of every \(F\)-row after removal of its scalar \(\gamma\). A head expansion is direct. For directed targets use the one-step network expressions of Section 5, summed over at most \(\Delta\) neighbors for the corresponding multiplier. Isolate the middle channel at each target in the same way. This proves the directed relations. All directed coefficients of scale \(k\) satisfy
\[
                    |t_{ij}(s)|\le C (Rk)^C e^{-c R k^{3/8}} .   \tag{HB9}
\]
Indeed \(L^3>k^{3/8}\) and \(D_L^{-1}\) occurs on each such term in an unbounded stage. The identity tree depths are \(O(1+k^{1/4})\) and by the degree bound their sizes and products of coefficients are at most \(\exp(C k^{1/4}\log(2Rk))\). All levels on either tree for a directed term are comparable to \(k\). For initial rows and filling rows this includes multiplying by the constant allowed ratio of their seed levels.

Apply the address lemma [O7, Section 6](../dcet2/orders_growth.md) to (HB8), taking small fixed exponent \(\zeta=1/100\). Thus the integer addresses are bounded by \(C k^\zeta\), have occupancy \(C R^C\), and edge jumps bounded independently of \(R\). Put the entire head at zero. For a stage vertex take copy radius \(\lceil C_2 k^{1/20}\rceil\), using the old level before erasure and the new level thereafter. Because \(|k_j-k|\le 2k^{1/4}\), these two radius choices differ by a bounded amount independently of the level. On initial and filling rows take the radius of their smallest seed level. All directed radius drops and address differences are bounded. A fixed large \(C_2\) gives (O2.1) since all identity-tree levels are comparable and \(\zeta<1/20\). The head radii are fixed, and every \(\gamma^{\pm1}\) on a tree has the required polynomial bound.

O2 applies simultaneously with the same duplication, head compression, geometry and decompositions for every \(s\ge s_0\). Indeed the proof of O2 routes each directed coefficient linearly along trees and terminal pairs determined independently of the numerical targets, then uses symmetry of \(F^*G_s\) separately at each \(s\). By (HB9), its norm bound is uniform since \(1/4<3/8\). Taking the union of possible supports does not increase the fixed displacement. Repeating the scalar tuples on copies and compressing the head back as in O2 proves the remaining line of (HB6).

## 7. Completion and time range

Use [O1](../dcet2/orders_replication.md) on half times \(s\in[s_0,2s_0]\). Its proof requires only a single positive lower bound for the reached kernel, a summable absolute heat estimate at \(s_0\), a positive lower bound for the band multiplier at the upper time, and (HB6) with uniform geometry and decay. These hold here. In detail the fixed quotient motion and head probability depend on the interval endpoints. The conditional variables and cubature are chosen once. Every half step has the same allowed positive pairs and uniform probability floor there, since the relative correction is bounded by \(R^{C}e^{-cR}\) on every allowed pair for sufficiently large fixed \(R\). Complementary norm is strictly below \(e^{-s\Lambda}\), and (HB6) proves the half-time versions of (HB2). Squaring gives positive semidefinite steps at \(t\in[t_0,2t_0]\). The construction is on a full lattice with a fixed positive separation and finite radius independent of \(t\) there.

For an arbitrary \(t\ge t_0\), take \(j=\lfloor t/t_0\rfloor\) and use the \(j\)-th power of the already constructed step at \(t/j\), using the original step when \(t=2t_0\) if desired. The spectral restriction on the complement passes to the strict bound \(e^{-t\Lambda}\), (HB2) follows by composition, and jumps grow at most linearly in \(t\). For bounded \(t\) only bounded powers are required so the floors persist on compact subintervals. Induction gives all mixed positive-gap words. This proves HB. \(\square\)

With positivity assumed only at \(t_0\) the same proof uses the original times before squaring, and yields reversible stochastic steps with the absolute complementary spectral bound, allowing a negative complementary spectrum. At the stated hypothesis one has the stronger positive semidefinite conclusion.
