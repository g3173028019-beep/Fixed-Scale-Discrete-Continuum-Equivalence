# Three active indices suffice with unrestricted redundancy

## 1. Statement

Use the closed smooth all-order setting of [SG](lead_sparse.md), including the one-point rank and the uniform bound on ranks of the individual transition blocks. Retain the notation \(r_i,z,C_\lambda\) from SG. In this chapter no limit is imposed on redundancy. All support bounds refer to scalar indices. A change of orthonormal basis inside a space of dimension \(s>1\) need not preserve the number three.

**Theorem ST.** Suppose test 1 of SG holds. Suppose at every energy a Gram factorization \(C_\lambda=W^*W\) is possible with at most **three** nonzeros in each row of \(W\), in some choice of the original feature bases. Then the all-order free high-rank comparison exists in finite dimension. In particular no bound on the diameter of the factor supports, on the number of rows using one index, on the conditioning of nonzero overlaps or on the dimension of the relation space is required. The times obtained can be used throughout a sufficiently late ray as in SG.

At rank one the hypothesis holds if each level has a Parseval family meeting at most three individual transition indices per vector. For a single centered probe these indices are precisely the output energies. A uniform bound on the two-step count is still required. No necessity at this **particular** sparsity is asserted. A theorem for arbitrary bounded sparsity would give the unrestricted UJ7 converse at bounded transition rank.

The previous [antiperiodic cycle example](../dcet21/unbounded_new_gram.md) shows why the old diameter argument cannot establish this implication. A three-index factorization need not have any replacement whose factors are local in the original overlap graph. Here we use no graph containing every factor support as a bounded-diameter set.

## 2. Which short relations need to be manufactured?

Temporarily fix a level and suppress \(\lambda\). Write \(v_a\) for a real Parseval family whose pairings with \(r_i\) give the rows of \(W\). By conic Carathéodory keep at most \((\dim H_\lambda)(\dim H_\lambda+1)/2\) rows, including the new weights in their magnitudes. Let \(R\) and \(V\) denote synthesis of \(r_i\) and \(v_a\) respectively. Thus \(W=V^*R,\ C=R^*R,\ VV^*=I\). Denote the number of rows plus indices by \(P\), polynomially bounded in \(1+\lambda\). All norms of individual vectors and absolute entries of \(W\) are at most one.

For every feature \(i\) consider the relation
\[
                 r_i=\sum_a W_{ai}v_a.                           \tag{ST1}
\]
We will give, separately for each \(i\), a list of at most \(C P^2\) terms
\[
          d_1 v_{a_1},\ldots,d_Lv_{a_L},\qquad |d_l|\le1,
\]
whose sum is (ST1), with coefficients summing to the prescribed \(W_{ai}\) at each \(a\). Indices may repeat. Every partial sum has support bounded by a single constant independent of the energy. This is the precise form that will be converted to local relations. A bounded number of nonzero entries in \(r_i\)'s own feature evaluation is not by itself enough for such a conclusion.

## 3. The two-entry circuit argument

Put \(E_i=\{j:C_{ji}\ne0\}\), a set of bounded size containing \(i\). Restrict \(a\) to rows with \(W_{ai}\ne0\). Form a matrix \(D\) with these \(a\)'s as columns and indices \(j\notin E_i\) as rows, \(D_{ja}=W_{aj}\). Then \(D c=0\) for \(c_a=W_{ai}\). Every column of \(D\) has at most two nonzero entries.

Write \(c\) as a sum of at most \(P\) null vectors each supported on a minimal linearly dependent set of columns, conformal to \(c\) in each coordinate. Here conformal means zero or the same sign and each summand is coordinatewise no larger in magnitude than \(c\). To prove this, take a nonzero null vector of minimal support in the orthant of \(c\), fixing its zero entries. Its restricted kernel has dimension one, since otherwise one could vary along another kernel direction until an entry vanishes while preserving signs. This is a minimal dependence. Scale up to the first coordinate saturation against \(c\) and subtract. The residual obeys the same sign condition and has smaller support. Iterate.

Consider one such dependence with \(m>1\) columns and \(u\) active rows. Every active row has degree at least two by cancellation, and every column has degree one or two. The bipartite incidence graph is connected by minimality, and \(m-1\le u\le m\) by rank and degree. Hence the total excess of row degrees over two is at most two. There are at most two rows of degree greater than two, and at most two columns of degree one. Delete only the exceptional rows of degree greater than two. The remaining graph has degree at most two on both sides. Its nontrivial connected components are paths and cycles, with degree two at every surviving row.

Order the columns by following these paths and cycles consecutively, taking isolated columns anywhere between components. At a prefix, at most two ordinary rows can have both processed and unprocessed incident columns. The exceptional rows add at most two. The contribution of this dependence to a partial sum therefore vanishes outside \(E_i\) except at at most four indices. For a singleton dependence the column is zero outside \(E_i\). Concatenate the orders for all conformal summands. Completed summands contribute only on \(E_i\), proving the asserted bound \(|E_i|+4\) and length at most \(P^2\). No small nonzero entry is inverted in the estimates.

If different bases have to be used for the polynomial-growth graph of SG §2, take one such ordered relation for every old feature. Each new feature is a combination of at most \(s\) old ones with coefficients of modulus at most one. Concatenate the rescaled lists. Supports in the new coordinates increase by at most a factor \(s\), and a completed old list represents a single old feature of bounded support. The coefficients sum to the correct entries by linearity. Hence the following steps may use the graph bases, even if the three-entry condition was tested in other bases.

## 4. Preserving the normalization and the formal identities

The new partial sums must become genuine frame rows. A sum of small additional positive terms would change the Gram matrix. More subtly, a repair using an arbitrary positive Gram factorization could create new null relations of unbounded complexity. The following construction controls both issues.

Use the coefficient space of the original \(v_a\), with coordinate vectors \(e_a\). Write \(w_i=W e_i\) for the feature coefficient columns, using \(e_i\) in the feature space on the right. For each partial sum from Section 3 let \(c_\nu\) be its vector of accumulated scalar coefficients in the \(v_a\). Then \(V c_\nu\) has uniformly bounded feature support. The final coefficient column of each list equals \(w_i\) **as an equality of coefficients**, with no null relation needed. There are polynomially many \(c_\nu\) and their norms are polynomially bounded. Let \(D_0\) be the matrix of all these columns. In this construction we may keep zero physical rows with their prescribed coefficients and assigned energy.

Use two equal-weight parts of the ordinary frame. The first part consists of the columns of the following three matrices, each divided by \(\sqrt2\), with physical synthesis by \(V\):
\[
       I-\delta WW^*,\qquad \sqrt\delta W,\qquad
                  \sqrt\delta W F,\qquad FF^*=I-\delta C .
\]
Choose a fixed small \(\delta>0\) and the one- and two-coordinate factorization of the diagonally dominant matrix as in [SG §3](lead_sparse.md). The sum of outer products **in coefficient space** is \(I/2\). Indeed the terms quadratic in \(\delta\) cancel by \(C=W^*W\), as do the linear terms. No eigenvalue condition enters this step.

For the second part choose \(\tau\) bounded below by a fixed inverse polynomial in \(P+1\), small enough that \(I-\tau^2D_0D_0^*\) is diagonally dominant with nonnegative diagonal. Use columns, divided by \(\sqrt2\), of
\[
                 \tau D_0,\qquad F_0,\qquad
                    F_0 F_0^*=I-\tau^2D_0D_0^* ,
\]
again with at most two nonzeros per column of \(F_0\). To make individual old coordinates available, one may replace this entire second part by its product with \(1/\sqrt2\) and add \(I/2\) as a further array of columns. We make that choice. The resulting coefficient columns \(b_a\), indexed now by new rows, satisfy \(\sum_a b_a b_a^*=I\) exactly. All their physical vectors \(Vb_a\) have bounded feature supports. For the first array this follows from sparsity of each original \(v_a\) and bounded support of the \(r_i\), and for \(D_0\) it follows from the partial-sum conclusion.

These lists include distinguished rows for every original \(v_a\), every \(r_i\) and every partial sum, with scaling factors bounded below by an inverse polynomial. In coefficient space their relations of bounded arity are the successive partial sum differences, the two endpoint identities of each list, the literal short formulas for every other column in terms of old coordinates and features, and the fixed normalizations. For instance \((I-\delta WW^*)e_a=e_a-\delta\sum_i W_{ai}w_i\) involves a bounded number of \(w_i\). Every equality here holds before application of \(V\). Each new column can be reduced to a combination of old coordinates using these relations with total absolute coefficient cost polynomial in \(P+1\). Explicitly eliminate the short formula first and replace any feature by the terminal partial sum. Then telescope the consecutive partial sums without recursively duplicating earlier terms. The individual coefficients and lengths in the original lists are polynomially bounded. The polynomial loss due to the normalization factors occurs once per entry when expressing relations in terms of the scaled rows.

For each \(i\) the column identity
\[
                  \sum_a b_a\langle Vb_a,r_i\rangle=w_i
\]
follows from \(V^*r_i=w_i\). Reducing every term on both sides to old coordinates leaves the zero coefficient vector. Consequently the required relations (SG5) for this **new** frame are sums of short relations with polynomial total cost. This argument bypasses possible long dependencies among the original \(v_a\)'s. For zero physical rows keep the distinguished identity address in SG and allow an empty feature support. They carry no nonzero directed row terms. The bounded region of the correction still permits every required short relation.

## 5. Conclusion and generalization

The distinguished feature rows have common factor \(\sqrt{\delta/2}\), so [SG §§4–6](lead_sparse.md) applies with \(\delta\) there replaced by \(\delta/2\). It uses only the existence of the indicated bounded-cost short expansions for (SG5), the common support bound, polynomial row counts and the common feature displacement. The routing dimension can be enlarged for the new arity. This proves ST. \(\square\)

**Corollary ST2.** The same proof works at any fixed support size provided that for each \(i\) the dependence \(D c=0\) of Section 3 admits a decomposition into polynomially many signed dependences of polynomial coefficient cost, each admitting a column order with a uniformly bounded number of rows straddling every cut. The estimates can even allow costs of order \(e^{C\lambda}\) if the number of terms remains polynomial and all lists reconstruct their coefficients exactly. In that case decrease \(\tau\) to an exponential scale. The transfer estimate in SG absorbs the corresponding row factors on heating.

The two-entry proof works because in a minimal dependence the rank deficit forces at most two units of excess degree on the constraint side. For three entries in that matrix this counting argument permits a linear excess. The general problem at feature support four and above requires additional reasoning. The bound in ST2 concerns cuts inside each dependence separately. It places no restriction on distances between columns in their original graph.
