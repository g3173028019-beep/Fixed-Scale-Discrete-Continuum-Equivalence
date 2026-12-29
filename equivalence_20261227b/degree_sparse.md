# Sparse symmetric propagation of a finite multiplier list

This lemma supplies the matrix part of the [bounded-degree theorem](degree.md). It addresses one obstruction in the previous [sparse solver](../dimensions_20261227/kernel_sparse.md). A product of an eigenfunction with an observed function can have infinitely many nonzero Fourier coefficients. We first choose layers adapted to the operators, then use short blocks of words to route each dense finite matrix action. Reversibility is imposed after routing. All spaces and matrices are real.

## 1. The sparse propagation lemma

Let \(R\ge2\), \(s>0\), and let a Hilbert space \(H\) be an orthogonal sum of finite-dimensional layers \(H_k\), \(k\ge0\), with
\[
 \dim H_k\le \exp(C L_k),\qquad L_k=1+\lceil\log R\rceil+k .
\]
An empty layer causes no difficulty. The notation \(C\) permits different constants independent of large \(R\) and \(k\). Suppose \(T=T^*\) and \(A_p=A_p^*\), \(1\le p\le m\), move a layer by at most one, the \(A_p\) are uniformly bounded, and
\[
                  \|T|_{H_k}\|\le \exp(-sR2^k).
                                                        \tag{D1}
\]
Let \(E:H_0\to H\) be inclusion. Suppose \(A_p\) are compressions of multiplication by the coordinates of a bounded tuple \(f\) on a compact probability space, in the following finite-dimensional sense. For any finite sum \(V\) of layers there are finitely many \(v_z\in V\) and \(y_z\) in a fixed compact convex set \(\mathcal C\subset\mathbb R^m\), with zero in its interior, such that
\[
     \sum_z v_zv_z^*=I_V,\qquad
     \sum_z y_{z,p}v_zv_z^*=\Pi_V A_p|_V,\qquad
     \#\{z\}\le C(1+\dim V)^2.
                                                        \tag{D2}
\]
For the smooth application take \(\mathcal C=\operatorname{conv} f(M)\). The components of \(v_z\) are the values of a real orthonormal basis of \(V\) multiplied by the square root of a positive cubature weight. Finite-dimensional convexity gives (D2) for continuous representatives.

Fix \(\delta>0\), a small angle \(\vartheta\in(0,\pi/2)\), and a positive number \(b\). For all sufficiently large \(R\), there exist

* an isometry \(Q:H\to\ell^2(X)\), where the counting coordinates consist of one finite head block and countably many individual coordinates,
* a matrix \(J:H_0\to\ell^2(X)\) supported on that head block,
* symmetric block diagonal \(D_p\), diagonal away from the head with their joint values in \((1+2\delta)\mathcal C\),
* a symmetric \(S\) with at most \(R^C\) entries per row and
  \(\|S\|\le e^{-sR/2}\),

such that, with \(A_0=I\), \(D_0=I\),
\[
 Q^*J=E,\qquad Q^*D_p Q=A_p,\qquad
                S D_p Q=Q T A_p\quad(0\le p\le m),\qquad
                S J=Q T E .
                                                        \tag{D3}
\]
All constants may depend on the fixed bounds, \(m,\mathcal C,\delta,\vartheta,b,s\). More precisely there is a fixed integer \(W\) and a finite space \(V_*=\bigoplus_{0\le k<W}H_k\). The head is \(V_*\oplus H_0\), in layer coordinates. There
\[
 Q_{\rm head}=(U,0)^{\mathsf T},\qquad
 J_{\rm head}=(E_*/\cos\vartheta,b I)^{\mathsf T},\qquad
 D_{p,\rm head}=(\Pi_{V_*}A_p|_{V_*})\oplus0
                           \quad(p>0),
                                                        \tag{D4}
\]
where \(E_*\) includes \(H_0\) into \(V_*\), and \(U\) is restriction to \(V_*\) times the cosines of angles increasing from \(\vartheta\) to \(\pi/2\). The second summand of the head is used to terminate equations in the \(J\) columns.

The conclusion concerns exact equalities of bounded operators. The subsequent choice of a large finite \(R\) makes the signed lift small enough for use inside a Markov transition.

## 2. An initial frame with room for auxiliary rows

Take \(0<\delta<1/8\), reducing it if necessary. Set
\[
 \theta_k=\vartheta+(\pi/2-\vartheta)\min(k/W,1),\qquad
 u_k=\cos\theta_k,\quad v_k=\sin\theta_k.
\]
Write \(U,V\) for these layer multipliers, treating \(U\) as a restriction as appropriate. In addition to (D4) we seek rows of \(Q\) of the form \(q^*V\) where the rows \(q^*\) form a Parseval frame and their joint weighted Gram matrices are
\[
                B^p_{kl}=\frac{1-u_ku_l}{v_kv_l} (A_p)_{kl}.
                                                        \tag{D5}
\]
This yields the first two identities in (D3). The scalar factor is 1 on each layer. For \(|k-l|=1\) it differs from 1 by at most \(\pi^2/(8W^2\sin^2\vartheta)\). All other off-diagonal blocks vanish.

For an integer \(N\) let \(w(k)\) be a unit vector on the nonnegative integers. For \(k=jN+h\), \(0\le h<N\), set
\[
       w(k)=\cos(\pi h/(2N))e_j+\sin(\pi h/(2N))e_{j+1}.
\]
Each coordinate \(a\) is present on an interval of at most \(2N\) layers. Apply (D2) there. Multiply the resulting row on layer \(k\) by \(\sqrt{1-\delta}\,w_a(k)\), and assign it diagonal tuple \(y_z/(1-\delta)\). The latter belongs to \((1+2\delta)\mathcal C\). Summed over \(a\), the ordinary Gram is \((1-\delta)I\), and the \(p\)-weighted Gram has blocks \(\langle w(k),w(l)\rangle(A_p)_{kl}\).

Only adjacent blocks need correction. For each \(p\) and consecutive pair of layers, let \(B'\) be the symmetric discrepancy on that pair with zero diagonal blocks. Its norm is at most
\[
      \|A_p\|\left(\frac{\pi^2}{8 W^2\sin^2\vartheta}
                         +1-\cos(\pi/(2N))\right).
\]
Choose \(c>0\) with every vector \(\pm c e_p\) in \(\mathcal C\), and \(W,N\) large enough that this bound is at most \(c\delta/(8m)\). Take a full orthonormal eigenbasis of \(B'\), weighted by \(\sqrt{\delta/(8m)}\), with diagonal tuples \(8m/\delta\) times the eigenvalues on coordinate \(p\) only. These rows fill the discrepancy exactly. The cost is scalar on each layer and at most \(\delta/4\). A scalar remainder at least \(3\delta/4\) is available on every layer.

The rows constructed so far are called initial rows. All off-head rows are supported on at most a fixed number of consecutive layers. The number with first layer \(k\) is at most \(\exp(C L_k)\), and the norms of the rows are bounded independently of \(k,R\). We will add rows with zero total weighted Gram and then fill the ordinary Gram exactly. The prescribed diagonal tuples never need to leave \((1+2\delta)\mathcal C\).

## 3. Finite dictionaries for densely coupled layers

Use an orthonormal basis in each layer, with coordinate vectors called raw vectors. In this section the vectors are in the **actual** coordinates of \(Q\), after multiplication by \(V\). We construct finite lists \(\mathcal L_k\) of vectors in \(H_k\), all of norm at most one, with the following properties.

1. The size of \(\mathcal L_k\) is at most \(\exp(C L_k)\). It contains the raw vectors. The component in \(H_k\) of every initial row, normalized if necessary, is included. Include also the normalized vectors \(e_i\pm e_j\) in a layer, where \(e_i,e_j\) are distinct raw vectors.
2. For \(0\le p\le m\) and \(|l-k|\le2\), the application of
   \(\Pi_l A_p T|_{H_k}\) to a listed vector is a linear combination of at most a fixed number of listed vectors at \(l\). The coefficients have magnitude at most \(C e^{-sR2^k}\).
3. Every listed vector in \(H_k\) can be decomposed into raw vectors by a tree of depth at most \(C L_k\) with fixed branching. Each internal equality expresses that vector as a linear combination of its children, all in the list at the same layer, with coefficients of magnitude at most a fixed constant. A raw vector needs no decomposition.

Here and below \(\Pi_l\) is the orthogonal projector to \(H_l\). Treat the operators in item 2 divided by \(C_0 e^{-sR2^k}\) as letters from \(k\) to \(l\), with \(C_0\) chosen so they are contractions. Include the identity as an extra letter at every layer. The number of possible next letters is bounded, including the choice of displacement. A product of \(j\) letters starting at \(k\) changes the index by at most \(2j\).

We give the full list construction. A block starting in layer \(k\) has length
\[
                      a_k=\max(1,\lfloor L_k/16\rfloor).
\]
Take \(R\) large so \(L_0\ge32\). Within any block the current \(L\) and its starting \(L\) have ratio in \([7/8,9/8]\). Fix a branching integer \(B\) so large that \(B^{a_k}\ge\dim H_k\) for every \(k\). For each layer choose a rooted partition tree of its raw indices to depth \(a_k\), branching at most \(B\), ending in singleton or empty pieces. Empty terms can always be omitted.

A vector at the beginning of a block in layer \(k\) is one of the seed vectors in item 1, or the product of a **full preceding block** of letters applied to a single raw vector of its starting layer, ending in layer \(k\). Call this vector \(v\). At depth \(j\), \(0\le j<a_k\), include every vector
\[
                      L_j\cdots L_1 \Pi_I v ,
                                                        \tag{D6}
\]
where \(I\) is a depth-\(j\) piece of the partition of layer \(k\), and \(L_1,\ldots,L_j\) are compatible letters starting at \(k\). The vector is listed at its ending layer. Here \(\Pi_I\) is coordinate restriction, and at \(j=0\) the product is the identity. Repetitions are allowed. The starts of the current and preceding blocks have \(L\) comparable to the final \(L\). The numbers of starting layers, seeds, raw indices, words through two blocks and partition pieces are each at most exponential in that final \(L\). This proves item 1 with the stated bound.

For a new letter append it to (D6) and split \(I\) into children. At the block end a singleton \(\{i\}\) contributes its scalar \(v_i\) times a full block applied to \(e_i\), an allowed starting vector for the next block. The scalar is bounded by one. This proves item 2. To decompose a vector in a fixed layer, append identity letters only. Finish the current block, then a whole block of identities. The resulting vectors are raw, and no intermediate vector leaves the layer. This gives item 3. Processing a full matrix product while splitting the **preceding** product is what keeps the branching bounded for arbitrary dense matrices. All lists are finite in each layer.

## 4. Completing the frame and specifying the equations

For every dictionary entry \(v\) in layer \(k\) add rows of \(Q\) equal to \(a'_k v^*\) for each of the diagonal values
\[
                d=0,\quad +c e_p,\quad -c e_p\quad(1\le p\le m).
\]
Here \(a'_k=e^{-C_1 L_k}\) with \(C_1\) large enough that the total ordinary Gram in layer \(k\), **before** multiplication by \(V\), has norm at most \(\delta/(8(1+\dim H_k))\). This follows from the list size and \(v_k\ge\sin\vartheta\) in (D5), with \(v_k\) there denoting a scalar. These rows have zero total weighted Gram. Include distinct designated rows for the raw vectors with the same diagonal values and amplitudes if needed.

The remaining ordinary Gram on each layer is a positive scalar of size at least \(3\delta/4\) times the identity minus a matrix with absolute row sums at most \(\delta/8\). For every off-diagonal entry \(z_{ij}\), \(i<j\), use a row \(\sqrt{|z_{ij}|}(e_i+\operatorname{sgn}(z_{ij})e_j)^*\), assigning diagonal tuple zero. Fill the remaining positive diagonal by individual raw rows, also with tuple zero. Multiply these new rows by \(V\) as required. Their directions were included in item 1 of Section 3 regardless of the signs or amplitudes used. No lower bound on the initial or filling amplitudes is needed. This completes \(Q^*Q=I\), \(Q^*D_p Q=A_p\) and \(Q^*J=E\).

Introduce the column space \(\mathcal K=H^{m+1}\oplus H_0\) and set
\[
 F=[Q,D_1Q,\ldots,D_mQ,J],\quad
 L=[I,A_1,\ldots,A_m,E],\quad G=QT L.
\]
We seek \(S F=G\). The compatibility identity is
\[
                    F^*G=L^*T L=(F^*G)^* .
                                                        \tag{D7}
\]
Off the head call each of the current rows a **type**. Its layer index is the first layer of its specified support interval, denoted \(k(i)\) for type \(i\). Row vectors will be manipulated without distinguishing them from their transposes. Every such vector \(F_i\) has bounded norm and consists of one vector \(q_i\) in the actual \(Q\) coordinates repeated with coefficients \((1,d)\), with last slot zero. The last slot of \(G_i\) is \(E^*T q_i\) and vanishes for \(k(i)>1\). All nonzero head rows and their targets involve only a fixed number of initial layers. Their counts and the dimensions of these layers are polynomial in \(R\).

Designated raw rows at each coordinate with tuples \(0,c e_1,\ldots,c e_m\) form, ignoring the common factor \(a'_k\), a basis of its \(m+1\) slots with uniformly bounded inverse. The last slot has the head rows \(b e_j\) from the second summand of (D4). Taken without their nonzero scalar factors, these rows give a basis \((r_\alpha)\) of \(\mathcal K\) with uniformly bounded change of coordinates and inverse. In particular the raw rows together allow exact coordinate decompositions. The same tuple basis applies to each dictionary entry.

Section 3, item 2, now gives for each ordinary type \(i\) an expansion
\[
                    G_i=\sum_{j} t_{ij} F_j
                         +\text{last-slot terms}.
                                                        \tag{D8}
\]
The \(j\)'s here are **dictionary types**. Their number is bounded by a constant independent of \(R,k\). Their layer indices differ from \(k(i)\) by at most a fixed constant \(K_0\). Indeed split the initial row into its bounded number of layer components, use the letters for \(A_p T\), then use the tuple basis. The coefficient bounds are
\[
                    |t_{ij}|\le e^{C L_{k(i)}} e^{-sR 2^{k(i)}} .
                                                        \tag{D9}
\]
The last-slot terms for the finitely many early layers can use the head rows \(b e_j\) directly. We likewise use ordinary raw basis rows and these head rows directly for every head target. The total number of such exceptional terms is polynomial in \(R\), and their magnitudes are at most \(R^C e^{-sR}\).

Every \(F_i\) of an ordinary type can also be decomposed into the \(r_\alpha\) basis by a finite tree using dictionary types. At the first stage separate its layer components and resolve the tuple \((1,d)\) into the tuple basis. Apply item 3 with the same tuple at every descendant. Each tree has bounded branching, depth \(O(L_{k(i)})\), and all intermediate row factors that must be divided out have inverses at most \(e^{C L_{k(i)}}\). Only the designated raw copies and last-slot head rows are regarded as terminal, even if some other row is parallel to a basis vector. For a head row use the raw basis directly, with polynomially many terms.

## 5. Repetition and the transpose error

A directed solution of (D8) alone could have unbounded incoming degree. Also its transpose need not act correctly on \(F\). We address both problems by making copies of the ordinary types. The number of copies is always finite for a given type.

First consider the directed graph of ordinary terms in (D8), respecting multiplicities of terms. Its outdegree is at most a fixed \(D\), edges change the index by at most \(K_0\), and the number of types at \(k\) is at most \(e^{C L_k}\). For any fixed \(A>0\) one can choose multiplicities \(M_i\) with
\[
       e^{A L_{k(i)}}\le M_i\le e^{C_A L_{k(i)}},\qquad
                         \sum_{i\to j}M_i\le C_A M_j.
                                                        \tag{D10}
\]
To prove it, let \(\mathcal A\) sum over incoming edges and take the vector \(b'_i=e^{A L_{k(i)}}\). For a type at level \(k\) the number and initial weights of paths of length \(l\) ending there are bounded in total by
\[
         D^l\sum_{|h-k|\le K_0l,\ h\ge0} e^{(C+A)L_h}.
\]
For a sufficiently large constant \(C'\), the series \(z=\sum_{l\ge0}(C')^{-l}\mathcal A^l b'\) therefore converges componentwise with the required exponential upper bound. It satisfies \(\mathcal A z=C'(z-b')\). Taking \(M_i=\lceil z_i\rceil\le2z_i\) proves (D10).

Replace each ordinary row of \(Q\) by \(M_i\) equal copies divided by \(\sqrt{M_i}\), keeping its tuple. This divides both \(F_i,G_i\) by \(\sqrt{M_i}\) at each copy and preserves (D7) and all frame equations. The head is not repeated. In particular, a term \(t_{ij}\) now requires each source copy to receive coefficient
\[
                      c_{ij}=t_{ij}\sqrt{M_j/M_i}
\]
times the common target copy row. A copy row here means a row in the column space, not a site of the probability model.

For one directed term let \(a_1,\ldots,a_M\) be all \(M=M_i\) source copies. Choose \(M\) target occurrences \(b_1,\ldots,b_M\) of type \(j\). Across **all** incoming terms at \(j\), allocate their target occurrences by cycling through the \(M_j\) copies. By (D10) any one copy is used at most a fixed number of times. Distinct occurrences may coincide. Place the directed entries
\[
          X_{a_l b_l}\mathrel{+}=l c_{ij},\qquad
          X_{a_{l+1} b_l}\mathrel{+}=-l c_{ij}\quad(l<M)
                                                        \tag{D11}
\]
where the first assignment runs over \(1\le l\le M\). Each source row sum for this term is \(c_{ij}\). All target column sums except the last cancel, leaving \(M c_{ij}\) at \(b_M\). Cancellation holds even for repeated targets since source copies have identical \(F\) rows. The matrix \(X+X^*\) therefore solves this directed demand, with **one** extra transpose contribution \(M c_{ij} F_{a_1}\) at \(b_M\). This additivity includes an entry on the diagonal, which contributes through both \(X\) and \(X^*\).

For an exceptional last-slot term from an ordinary type use a single head row as every target occurrence in (D11). Incoming degree there is polynomial in \(R\) since these sources are confined to the initial layers. For a head source simply add one directed entry per required basis term, rescaling for the copies used as targets. The exceptional transpose errors are again one per type term. All incoming and outgoing occurrence counts are now bounded by \(R^C\), and the entries for an ordinary term of index \(k\) have size at most
\[
                    e^{C_A L_k}e^{-sR2^k}.
\]
This uses (D9), (D10) and the bounded layer changes. Exceptional entries are bounded by \(R^{C_A}e^{-sR}\). Denote the accumulated symmetric matrix by \(S_1=X+X^*\).

## 6. Finite routing of the residuals

The residual \(G-S_1F\) is a sum of simple demands. Each one prescribes a multiple of a single copy row \(F_b\) at a copy \(a\), including the head when applicable. Importantly their **number** is bounded by the number of directed terms at the type level, independent of the \(M_i\). We explain the remaining operations explicitly.

Suppose at \(a\) the outstanding demand is \(t F_b\). Write \(F_b=\sum_j d_j F_{b_j}\) using the first branching of its decomposition tree from Section 4, selecting copies of the indicated types. For an already terminal raw row one may use one fresh identical copy with coefficient one. Add symmetric edges of weights \(t d_j\) from \(a\) to \(b_j\). The prescribed demand has been paid, and the residual on each \(b_j\) is now \(-t d_j F_a\). Resolve \(F_a\) using its first branching at the next stage. Continuing alternately traverses the two decomposition trees. Once the current site and desired vector are both raw, leave the resulting demand for the final operation. A last-slot basis vector has only its designated head site. It can be reused whenever a fresh copy of this vector would have been chosen. This occurs only in the initial layers. Self-coincidences, if present, are treated additively as in (D11), with each symmetric assignment counted in both directions.

For every ordinary demand at index \(k\), the two trees have total depth at most \(C L_k\) and fixed branching. The number of occurrences needed is at most \(e^{C L_k}\), all within a fixed number of layers of \(k\). The corresponding exceptional counts are polynomial in \(R\). The counts include the possible repetition of a terminal row while its partner continues splitting. These are combinatorial bounds independent of the multiplicities in (D10). Since the number of original type terms is at most \(e^{C L_k}\), the **total** request for fresh occurrences of any type at \(h\) is at most \(e^{C_2 L_h}\), with \(C_2\) independent of \(A\). Choose \(A\) sufficiently large in (D10) from the outset. We can then use a distinct ordinary copy for every such request, avoiding the designated endpoints of transpose errors if desired. Prior use in the directed matrix \(X\) does not prevent allocating an additional bounded number of edges at those copies.

The magnitude of a coefficient in a branching is at most \(e^{C_A L_k}\), including the division by the new copy's scalar factor. The only divided row factors are those of designated dictionary rows, raw basis rows or the fixed number \(b\) in (D4). The head itself is decomposed directly. Thus after at most \(C L_k\) stages the bound for each entry or outstanding coefficient is
\[
                    e^{C_A L_k^2}e^{-sR2^k}
                                                        \tag{D12}
\]
for its originating term, with \(e^{C_A L_0^2}e^{-sR}\) sufficient for the exceptional ones. Repeated scalar additions within a bounded layer range only enlarge the constant. At this point every residual is supported on rows that are nonzero multiples of the \(r_\alpha\). Its desired vector is a finite sum of such basis vectors.

## 7. Final symmetric matrix on raw copies

Let the symmetric matrix already assigned be \(S_2\), and \(Z=G-S_2F\). Then \(F^*Z\) is symmetric by (D7). For a terminal row \(a\) write
\[
              F_a=\gamma_a r_\alpha,\qquad
              Z_a=\sum_\beta z_{a\beta} r_\beta .
\]
Here \(\gamma_a>0\) includes the copy scaling. Its inverse at level \(k\) is at most \(e^{C_A L_k}\). The designated raw basis is a basis of the whole column space with uniformly bounded change of coordinates. Hence for distinct types \(\alpha,\beta\) symmetry says exactly
\[
              \sum_{a\in\alpha}\gamma_a z_{a\beta}
                      =\sum_{b'\in\beta}\gamma_{b'}z_{b'\alpha}.
                                                        \tag{D13}
\]
For a fixed pair use the finite lists of copies carrying these requests, adding fresh zero-request copies to the shorter side to make their sizes equal. If a side has repeated requests at the same copy for this pair, sum them. For nonexceptional levels fresh copies are available with a bound independent of \(A\) as in Section 6, since the total list size across all pairs is at most twice the previous number of terminal occurrences. For pairs involving a last-slot vector, direct reuse of that head site and a star instead of a path is sufficient. This costs at most polynomial degree in \(R\).

On an alternating path through the two lists place edge numbers \(Y_{ab'}\) having respective row and column sums \(\gamma_a z_{a\beta}\) and \(\gamma_{b'} z_{b'\alpha}\). Successively pay the outstanding total of the first vertex to its only forward edge and subtract it at the next vertex. The last total agrees by (D13). Every number is bounded by the sum of the absolute input totals. The identical procedure works on the exceptional stars. Add symmetric entries \(Y_{ab'}/(\gamma_a\gamma_{b'})\). For same-type requests a diagonal entry \(z_{a\alpha}/\gamma_a\) suffices. These corrections solve \(S F=G\) with bounded row support. The endpoints of (D11) were used a bounded number of times, all later ordinary occurrences were allocated distinctly, and the exceptional initial layers cost at most polynomial degree. No copy needs a separate incident edge for all the raw types of its layer.

All contributions to one final pair come from indices within a fixed distance \(K_1\) of its index \(k\), because the decomposition trees do not broaden layer supports. There are at most \(e^{C L_k}\) requests to sum. Including the inverse factors, (D12) gives a bound
\[
       \exp\!\left(C_A L_k^2-sR\,2^{\max(0,k-K_1)}\right)
\]
at that pair, enlarging constants for initial layers. This is at most \(e^{-3sR/4}\) uniformly in \(k\) for all large \(R\). Indeed \((1+\log R+k)^2/(R\,2^{\max(0,k-K_1)})\) tends to zero uniformly, with \(K_1\) fixed. The same bounds apply to the earlier matrix entries, including the sum over repeated uses. The symmetric row count is at most \(R^C\), so the norm is at most \(e^{-sR/2}\). This also justifies the bounded-operator calculations at the earlier stages. The constructed \(S\) satisfies (D3). \(\square\)

The sparse matrix may have either sign in its entries and in its spectrum. Its role is the high-channel part of a stochastic half step. The [probability construction](degree.md) supplies entrywise positivity, and a square then supplies a positive semidefinite full step. No continuous range of times or common point evaluation of all continuum functions is required.

## 8. A finite family of operators

The same \(Q,D_p,J\) can be used for a fixed **finite family** \(T_1,\ldots,T_u\) of symmetric operators satisfying the one-layer displacement and (D1) with a common \(s>0\). Include the finitely many normalized letters \(\Pi_l A_p T_j|_{H_k}\) in Section 3. The size and depth estimates are unchanged in form. Take the union, with multiplicities, of all directed requests in (D8) to choose one list of copy counts. This graph still has fixed outdegree and a fixed bound on layer displacement. Solve separately for \(S_j F=Q T_j L\) with this common frame and these common counts. The allocations of auxiliary copies for different equations may be reused because the matrices are separate. Their union support has degree at most \(u R^C\). No commutativity assumption is needed for the sparse lemma.

The [finite diagnostic](degree_checks.py) checks Sections 5–7 using exact integer arithmetic on 16,193 copies in ten types with unequal multiplicities. It verifies the symmetric residual after concentrating to 31 transpose demands, after routing to 165 terminal demands, and after the final paths. The maximum final row size is 18. This tests the algebra and signs on the indicated example. The dictionary construction and the bounds for infinitely many layers use the proof above.
