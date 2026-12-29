# A graph-free recognition theorem at bounded transition rank

**Reduced criterion.** The [DMP audit](dual_review_mp.md) proves that (MP2) and (MP3) follow from (MP1) under the given packet frame and overlap hypotheses. They are retained here to isolate the positive completion step. The [second review](hom_review_mp.md) checks the geometric argument.

## 1. The data

Use the smooth all-order positive-gap record of [SG](lead_sparse.md). The observed gradient algebra has full rank somewhere and each individual block \(\Pi_\mu A_p\Pi_\lambda\) has rank at most a common finite \(s\). There is no bound on whole-energy multiplicity or on the number of levels in a short interval. We ask for existence in some finite separated dimension \(n\) on some list of rational rank greater than \(n\). The test below uses finite systems at each spectral scale. It needs no proposed microscopic space, graph or numerical observation time.

First impose test 1 of SG, equivalently bounded overlap of the initial spaces of the individual blocks. Use the paired singular features of [HR §4](hom_relation.md), chosen by the componentwise singular decomposition of the AM bases there. Write \(r_i\) for a feature of energy \(\lambda_i\). Use the unweighted expansion
\[
      A_p=\sum_{i:p(i)=p}\sigma_i r_i r_{\bar i}^*,\qquad
      \sigma_i=\sigma_{\bar i}.
\]
Negative signs on diagonal singular lines are allowed. The Gram graph and reversal edges have the addresses of (SG2), and adjacent energies have \(1+\lambda_i\asymp1+\lambda_{\bar i}\) by [SC](lead_scale.md). Each level has polynomial feature count. Fix a partition into **dyadic** packets \(P\), with one boundary in each \([2^j,(5/4)2^j]\) for \(j\ge0\) and a finite initial packet. Choose each boundary away from all energies by an inverse polynomial in \(2^j\), using Weyl counting and the largest gap. Drop empty packets. Write \(h_P=1+\min P\), so \(1+\max P\le C h_P\). Say \(P,Q\) are incident if \(\Pi_P A_p\Pi_Q\ne0\) for some \(p\). Include all self-pairs. Uniformly \(h_P\asymp h_Q\) for incident pairs, and each packet has only boundedly many neighbors.

At each \(P\) take a real Parseval family \(v_a\) of \(H_P=\Pi_P\mathcal H\), of polynomial cardinality in \(h_P\), with a uniform bound on the total number of nonzero feature pairings per row. Thus \(v_a\) meets at most that many energies. Let \(E_P\) have the following formal coordinate basis with synthesis \(V\):
\[
        [a,\lambda]\longmapsto v_{a\lambda}=\Pi_\lambda v_a,
             \qquad [i]\longmapsto r_i\quad(\lambda_i\in P).
\]
Omit zero components. Put \(E=\bigoplus_P E_P,\ b_a=\sum_\lambda[a,\lambda]\). On \(E\) let \(D\) be the diagonal energy. Set
\[
       G=\sum_a b_a b_a^*,\quad R=G V^*,\qquad
       Y_p u=\sum_{i:p(i)=p}\sigma_i\langle r_{\bar i},u\rangle[i].
\]
Thus \(VR=I,\ VY_p=A_p,\ VD=LV\). Unheated identities shall be checked on finite blocks. A null is a coefficient vector in one \(E_P\) killed by \(V\). Use \(\equiv\) for equality modulo sums of nulls each supported on at most a common finite number of coordinates. At packet \(P\) the sum of the absolute coefficient costs must be at most \(C e^{C h_P}\). In a tensor \(E_P\otimes E_Q\) allow a null in either leg times a single coordinate in the other. The cost is at most \(C e^{C(h_P+h_Q)}\). For maps on a physical source space use columns in an orthonormal basis. Constants and all polynomial bounds are global. As in [HR §1](hom_relation.md), conic reduction gives polynomial lengths for all certificates. Nulls may always be split into their separate pure-energy parts because different energy spaces are orthogonal.

## 2. The exact test

**Theorem MP.** There is a free high-rank comparison in some finite dimension exactly when test 1 of SG passes and the packet frames above can be found with the following properties.

1. On all indicated blocks require
\[
       DG-GD\equiv0,\qquad RA_p\equiv Y_p .                       \tag{MP1}
\]
2. There are symmetric marked matrices \(B_p\) with the following common decomposition. Take columns \(c_z\) each a combination of boundedly many \(b_a\)'s from one incident pair or a single packet, and uniformly bounded real marks \(d_{pz}\). Require polynomially many columns touching each packet, uniformly bounded coefficients, and
\[
          \sum_z c_zc_z^*=G,\qquad B_p=\sum_z d_{pz} c_zc_z^* .
                                                               \tag{MP2}
\]
3. On the incident pairs require
\[
                         B_p\equiv Y_p R^*.                      \tag{MP3}
\]

All tests are on the recovered spectral data, with finitely many real variables per packet and incident pair for fixed integer bounds. One can impose them on growing finite patches by compactness, as detailed in Section 8. The result characterizes finiteness, with existence for sufficiently late times. It does not determine the least integer or settle an arbitrary prescribed early interval.

For clarity, transposes of formal matrices in these formulas mean ordinary coordinate transposes. In a congruence both legs are interpreted as synthesis coordinates. Applying any physical synthesis to one of the legs sends nulls there to zero and retains the allowed relations in the other. Applying arbitrary powers of the diagonal energy to a leg preserves nulls by the orthogonal splitting just noted. This last rule is crucial at small gaps.

## 3. Necessity with dyadic packets

Start with an actual high-rank comparison. Use symmetric counting coordinates and write \(J\) for its analysis with rows \(w_x\), \(D_p^{\rm obs}\) for the diagonal bounded marks and \(d_p(x)\) for their entries. Each row has uniformly finite energy and feature support by [HR §2](hom_relation.md). The arguments of HR extend from packets of width one to our dyadic packets. The dimension count is polynomial by Weyl. For the selector \(S_P\) take the smooth cutoff to be one on the packet with two smooth transitions through the exterior gaps, zero elsewhere on the reached spectrum. Its derivatives of any fixed order have polynomial size. The heat-variable interpolation of HR16 now costs \(C e^{C(1+\max P)}\le C'e^{C'h_P}\), also with an inserted factor of energy. The radius is uniform. Thus
\[
        S_P J=J\Pi_P,\qquad S_P D_p^{\rm obs}J=J\Pi_P A_p
\]
and both identities hold for a second symmetric selector with \(L\Pi_P\) in place of \(\Pi_P\).

Compress the projected \(w_{xP}\) by equal feature supports as in HR5, obtaining \(v_a\) and uniformly sparse coefficient vectors \(\rho_{xP}\) with \(\sum_x\rho_{xP}\rho_{xP}^*=I\). In the formal coordinates put \(q_{xP}=\sum_a \rho_{xP,a} b_a\). These synthesize to \(w_{xP}\). We have
\[
   \sum_x q_{xP}q_{xP}^*=G_P,\qquad
   \sum_x q_{xP}w_x^*=R_P\quad\text{on }H_P .
\]
In the second formula restrict the domain as indicated. Also \(\sum_x\|q_{xP}\|_1^2\le C h_P^C\). Termwise,
\[
 \sum_y S_P(x,y)q_{yP}\equiv q_{xP},\qquad
 \sum_y S_Q(x,y)d_p(y)q_{yP}\equiv (Y_p)_P\Pi_Q w_x .
                                                               \tag{MP4}
\]
Indeed their syntheses agree and each difference is itself short, since \(w_x\) uses boundedly many features. The sum over \(x\) of squared costs is at most \(C e^{C(h_P+h_Q)}\) by the degree and norm bounds, the finite packet count and Parseval. The second identity uses a selector of the **source** packet \(Q\). It follows by adjunction from \(S_Q D_p^{\rm obs}J=J\Pi_Q A_p\).

Using the \(L\Pi_P\) selector in the first formula of (MP4) gives \(Dq_{xP}\) on the right. Multiply by \(q_{xP}\) in the other leg and sum. Symmetry of that selector proves \(DG-GD\equiv0\). On a pair \(P,Q\), define provisionally
\[
           B^0_{p,PQ}=\sum_x d_p(x)q_{xP} q_{xQ}^* .
\]
Use the first identity of (MP4) at \(Q\) on the second leg, transpose the selector and use the second identity on the first leg. We get
\[
           B^0_{p,PQ}\equiv (Y_p)_P\Pi_Q R_Q^* .
\]
Contracting the second leg with physical \(u\in H_Q\) now gives \((Y_p)_P u\), since \(VR=I\). To see the other description of the same contraction, apply the first identity of (MP4) at \(P\) to the first leg of \(B^0\), transpose, and use the actual identity \(S_P D_p^{\rm obs}Ju=J\Pi_P A_pu\). This gives \(R_P A_pu\). Thus (MP1) and (MP3) hold with the required costs on incident pairs. All contractions use Cauchy–Schwarz on the square sums in (MP4), justifying the passage to finite-dimensional relation balls even for infinite site sets. Outside incident pairs both desired right sides vanish.

It remains to realize just the incident blocks in (MP2), including the exact unmarked covariance. Color the graph of distinct incident packets into \(m-1\) matchings using its bounded degree, for fixed sufficiently large \(m\). Include one additional color for the diagonal. In its diagonal color use \(q_{xP}/\sqrt m\) with marks \(m d_p(x)\). For a matched pair use the two columns
\[
           (q_{xP}\pm q_{xQ})/\sqrt{2m}
                  \quad\text{with marks }\ \pm m d_p(x).
\]
For any unmatched packet use its own \(q_{xP}/\sqrt m\) with zero marks in that color. This gives (MP2) exactly with the incident blocks of \(B^0\) and zero elsewhere. To make each list finite, apply convexity to the coefficient vectors in the \(b_a\) basis on each pair and color. Normalize nonzero vectors to Euclidean norm one, with their squared sizes as weights. The total weight is polynomial, the normalized sparse supports and closed bounded mark box form a compact set, and the simultaneous ordinary and marked second moments use polynomially many real coordinates. Carathéodory gives polynomially many points. Split large weights into summands at most one. This preserves all identities with bounded coefficients. Necessity is proved.

## 4. Completing the formal coordinate space

We prove sufficiency. Adding individual pure slots as frame vectors could destroy cancellation at arbitrarily close energies. Instead we add a covariance whose physical synthesis is zero on each side. This procedure also keeps the marked moments exact.

Within one packet use \(B\) temporarily for the matrix of the columns \(b_a\), so \(G=BB^*\). Set
\[
            W=I-RV=I-BH,\quad H=B^* V^*V,\qquad
            G'=G+\tau_P^2 WW^* .                                 \tag{MP5}
\]
The scalar \(\tau_P\) will be an inverse polynomial in \(h_P\). Since \(VW=0\), we have \(G' V^*=R\) and \(V G' V^*=I\).

The unmarked and marked covariance pair \(G',(B_p)_p\) can be represented by columns \(h_z\) of uniformly bounded support in \(E\), with bounded marks \(m_{pz}\). Each column meets at most two incident packets. Every formal coordinate \(e_i\) is present on rows with columns positive multiples of \(e_i\) alone, of size at least an inverse polynomial in its packet height, with zero and all signed unit coordinate marks. There are polynomially many rows touching any packet.

Indeed retain (MP2) with columns divided by \(\sqrt2\) and marks doubled. We still need \(G/2+\tau_P^2 WW^*\) on the present packet. Represent this last matrix as the congruence by \([B,I]\) of
\[
 \begin{pmatrix}
       I/2+\tau_P^2 HH^* &-\tau_P^2 H\\
       -\tau_P^2 H^*     & \tau_P^2 I
 \end{pmatrix}.
\]
After rescaling the last coordinates by \(1/\tau_P\) the diagonal blocks are \(I/2+\tau_P^2 HH^*\) and \(I\), the off-diagonal block \(-\tau_P H\). Absolute row and column sums of \(H\) and \(HH^*\) are polynomial in \(h_P\) by the finite counts and bounded inputs. A sufficiently small inverse polynomial leaves the matrix diagonally dominant even after reserving \(I/2\) in the last block. Decompose the remainder into one- and two-coordinate outer products by charging each off-diagonal entry to equal diagonal amounts at both ends. Undo the scaling and apply \([B,I]\). Set the new marks to zero except on the reserved singletons. Split each reserved singleton equally among zero and the opposite signed coordinate marks, giving zero marked covariance. This proves the claims. The \(h_z\) here are columns and are distinct from the packet heights \(h_P\).

## 5. A symmetric two-leg test

Choose a large fixed \(t>0\). Write \(T=e^{-tL}\), \(D_t=e^{-tD}\). With \(b\) centered probes use columns in \(E^{b+1}\)
\[
    F_z=(h_z,(m_{pz}h_z)_p),\qquad
    Z_z=(D_t h_z,(Y_p T V h_z)_p).
\]
Their physical syntheses in the separate legs are the inputs and desired outputs of the symmetric step. We shall show
\[
                   \sum_z Z_z F_z^* \equiv \sum_z F_z Z_z^* .      \tag{MP6}
\]
The congruence uses coordinate nulls in one letter component at a time. Only packet pairs of comparable height occur. The total cost in each block of height \(h=\max(h_P,h_Q)\) is bounded by
\[
                        C(1+t)e^{C h-c t h}                       \tag{MP7}
\]
on high packets, with \(c>0\) uniform. On finitely many blocks involving bounded heights the cost can depend on the chosen \(t\).

First \(D_tG-GD_t\equiv0\). In a pure energy pair of (MP1) use the ratio
\((e^{-t\lambda}-e^{-t\nu})/(\lambda-\nu)\), using zero on the diagonal. It is bounded by \(t e^{-t\min(\lambda,\nu)}\). Project the separate energy coordinates in both legs before applying the ratio. Projections preserve nulls, and the polynomial number of terms fits (MP7). In particular
\[
                 D_t R-R T\equiv0,\qquad
                C_t=D_t W-W D_t=-(D_t R-R T)V\equiv0 .
\]
The latter congruence uses nulls only on the left. Thus
\[
 D_tWW^*-WW^*D_t=C_t W^*-W C_t^*\equiv0 .
\]
This proves \(D_tG'\equiv G'D_t\). Multiplication by matrices on the unrestricted leg of a null certificate is legitimate by expanding in coordinates. No matrix is applied to a null leg unless it preserves nulls, annihilates them, or is a scalar.

By (MP1) and (MP3), \(B_q\equiv R A_q R^*\), hence \(B_qV^*\equiv R A_q\) with nulls only on the left, and \(V B_q\equiv A_q R^*\) with nulls only on the right. The four types of blocks of \(\sum Z_z F_z^*\), in order, are
\[
 \begin{array}{ll}
   D_tG' , &D_t B_q \equiv R T A_q R^*,\\
   Y_p T V G'=Y_p T R^* \equiv R A_p T R^*,&
   Y_p T V B_q\equiv R A_p T A_q R^* .
 \end{array}
\]
In the upper right use \(D_tR\equiv R T\). In the lower right first use the congruence for \(VB_q\), then (MP1) on the resulting left factor. All products satisfy (MP7) by comparability of heights along a bounded number of incidents, polynomial dimension and one heat factor, including the divided-difference bound. The last displayed array is symmetric modulo the allowed nulls. Notice that no identity \(T A_p=A_p T\) is used.

## 6. From the tensor certificate to row marginals

Let \(F,Z\) be the matrices of these columns. Use the reserved singletons to define a right inverse \(I_0\) of \(F\). Each unmarked basis vector is represented by its multiple on the zero-mark singleton. Each marked-leg basis vector uses the difference of two opposite marks, divided by the corresponding factors. This right inverse has bounded column support and polynomially bounded coefficients on the corresponding packet.

Write \(T_0=Z^* I_0^*\) in original row indices, so \(T_0 F^*=Z^*\). Each \(Z_z\) is supported on boundedly many indices by the common support bound, bounded feature overlap and the paired expansions. Its entries have size at most \(C e^{-ct h}\) on high packets of comparable heights. The entries of \(T_0\) inherit this bound with a polynomial factor. The rows are uniformly sparse. The columns may have larger cardinality.

We claim the skew matrix \(T_0-T_0^*\) is a sum of short physical nulls in either leg, of cost (MP7) up to adjusted constants. Here a physical null is a coefficient list \(a\) on the original row indices with \((V\oplus\cdots\oplus V)F a=0\). Indeed replace the skew matrix on the two sides by its sandwich with \(I_0 F\) and its transpose. The difference is a sum with either leg a column of \(I-I_0 F\), a uniformly short exact null. The sandwich itself is \(I_0(FZ^*-ZF^*)I_0^*\), so (MP6) gives the remaining assertion. Each lifted basis vector involves a bounded number of physical rows. If a single short null has participants in two incident packets after lifting, all their energies are comparable in the sense of \(1+\lambda\), which suffices. All lists in a fixed dyadic range have polynomial length, using conic reduction of (MP6).

By skew symmetrization write \(T_0-T_0^*=A-A^*\), where each row of \(A\) is a sum of uniformly short physical nulls. Transpose each left-null term to turn it into a right-null term with the sign of the skew symmetrization. The same bounds hold. Thus \(T_0-A\) is symmetric. We distribute the nulls at different copies of each row.

## 7. Geometry of a distributed symmetric lift

Use the integer feature addresses of SG. Assign each formal coordinate \([i]\) its single feature address. To \([a,\lambda]\) assign all feature addresses on which its physical representative is active and a private integer identifier. Private identifiers can be assigned injectively at radius \(O(\sqrt h)\) in an enlarged fixed-dimensional lattice by the polynomial counts. Reserve disjoint residue classes. To each physical row assign the union of lists of the nonzero formal coordinates of \(h_z\), with repetitions removed. For the reserved singletons take exactly that formal coordinate list. Other rows get one further private identifier. Zero columns may be omitted. Each row has boundedly many anchors. At any position occupied by such a list the private identifier, or the formal identifier and bounded mark choice on a reserved singleton, bounds the number of possible rows.

Whenever \(T_0(z,y)\ne0\), **all** anchors of \(y\) can be matched injectively to a subset of those of \(z\) with bounded displacement. Indeed the unmarked component \(D_t h_z\) uses only formal coordinates already present. Its targets in \(I_0\) are singletons with exactly those lists. A marked component uses a single reversed feature as each target. If the input is \([a,\lambda]\), its list already has the relevant partner before reversal. If it is \([i]\), first use a nonzero Gram entry and then reversal. Both have bounded displacement. Proximity of different anchors of one row is unnecessary.

Make copies with the orientation and product probability weights of [SG §5](lead_sparse.md), choosing the fixed number of product coordinates larger than twice the total anchor count in a short relation together with an extra row and four spare coordinates. Write \(d(z')>0\) for the copying amplitude of \(z'\) over \(z\), with \(\sum_{z'} d(z')^2=1\) for each \(z\). For each original pair prescribe row marginals
\[
                m(z',y)=d(z')^2 T_0(z,y)-a(z',y).
\]
Assign each whole short relation in \(A(z,\cdot)\) to one copy \(z'\) at a position with disjoint anchor lists for the row and every participant, all unused coordinates zero. Its contributions to \(a(z',y)\) are exactly its coefficients. Thus \(\sum_{z'}a(z',y)=A(z,y)\), and every \(a(z',\cdot)\) is a physical null. The column marginal at \(y'\) for this pair is \(m(y',z)\). The two totals agree by symmetry of \(T_0-A\).

For a pair with \(T_0(z,y)\ne0\), in any given orientation of \(z\) use the matching to anchor \(y\) on the corresponding subset of coordinates. Leave all other coordinates unchanged. The right copy can mediate nearest-neighbor changes of any free coordinate of \(z\). The subtree transport of [SG §6](lead_sparse.md) therefore takes the distributed row mass back to the free-coordinate origin, with zero column contribution. The norm bound after division by \(d(z')d(y')\) loses at most \(C e^{C\sqrt h}\), since unmatched anchors of \(z\) appear as free probability factors on the right. Next move free coordinates to a disjoint list of all anchors of \(y\) and switch the right orientation there. Do this also in reverse for the distributed column. At a coincident position with disjoint lists, both sides may move unused coordinates in alternating steps. Anchor assignments can be permuted by moving one anchor at a time through a spare coordinate, as in SG. Thus all assigned marginals, including the localized nulls, can be connected to one coincident pair with disjoint lists at cost \(O(1+\sqrt h)\) in path length, staying inside coordinate radius \(O(1+\sqrt h)\). Matching the two totals realizes the required row and column sums by alternating signed paths.

On these paths the reciprocal copying weights cost at most \(C e^{C\sqrt h}\). Polynomially many contributing rows, columns and prescribed relations in any fixed range of comparable heights preserve the bound of (MP7) with changed constants. Only the subtree transport can use arbitrarily remote positions. There each pair at a fixed copy needs just the bounded sum over orientations, with subtree mass comparable to the squared weight there. This proves bounded entries after division by the two weights, on choosing \(t\) sufficiently large. Uniform occupancy and displacement bound the number of neighbors as well. Choose transposed solutions for reversed pairs. On a diagonal pair symmetrize the bipartite solution. The two marginals agree as functions on the respective copies, so this preserves them.

Let \(S\) denote the resulting symmetric bounded matrix after division by the weights. Let \(J\) have rows \(d(z')Vh_z\) and let \(M_p\) denote the diagonal marks \(m_{pz}\) repeated at all copies. Then
\[
                    S J=J T,\qquad S M_p J=J T A_p .
\]
Indeed the row marginals multiply the physical synthesis of \(F_y\) in every leg. The assigned nulls vanish jointly. After division by \(d(z')\), the target is exactly the physical synthesis of \(d(z') Z_z\). Also \(J\) is an isometry by (MP5). Every row has uniformly bounded spectral support. Only finitely many original rows have any constant projection, and their copies satisfy exponential unit decay in the grid distance. Pad the testing graph by zero rows and include all grid adjacencies. Apply [US](../dcet21/unbounded_signed.md), with its bounded mark splitting, for a positive comparison in finite dimension. This completes sufficiency. \(\square\)

## 8. Finite patches

After fixing all integer bounds, test the equations over larger finite spectral patches. At a given height include all neighboring packets needed by any equation imposed. Impose a row or block equation only when all variables in it are present, with every fixed equation eventually required. Formal zero slots can be padded throughout. Include at most a fixed bounded number of named energy indices per row, allowing zero values at some. An unused slot representing zero can be removed by a singleton null. All support restrictions are finite closed alternatives. Energy sets, packet dimensions and the singular choices can be fixed once using the recovered data. In particular every candidate support need not be chosen in advance.

Use fixed lengths for the null certificates up to polynomial bounds by convexity and zero padding. The packet Parseval condition bounds the vectors, and the coefficients in (MP2), the marks and every relation list have compact bounds at fixed height. Round constants upward to integers and if necessary use \(2^{C\lceil h\rceil}\) for exponential bounds. Product compactness now gives a single system iff all finite patches pass with the same integer bounds. All finite conditions are real polynomial equations and inequalities in the unknowns. Their coefficients come from the given spectral data. This is an infinite hierarchy with a common parameter choice. The proof provides no uniform finite decision depth.
