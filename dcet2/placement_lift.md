# The joint spectrum of uniform growth and placement

## 1. Statement

Consider the record class in [PR](placement_realizations.md). Here we allow a single step or any fixed finite list with a common stationary probability. Each \(P_i\) is reversible and its spectral subspace on \([\beta_i,1]\) has finite rank, where \(0<\beta_i<1\). No commutation of different steps on the unseen complement is imposed. The conditions may require positive semidefinite steps, a positive floor on the nonzero probabilities or compact multiplication errors on the reached subspace. We use one common band identification. The result applies to finite or infinite prescribed word lists.

Set \(V_G(r)=\sup_x|B_G(x,r)|\) for the union support and \(\rho(G)=\limsup\log V_G(r)/\log r\). Let \(e(G)\) be its least separated placement dimension with a finite jump bound. Define
\[
        \rho_\infty=\inf\{\rho(G):G\text{ is an infinite admissible support}\},
        \qquad\inf\varnothing=+\infty.
\]
Connectivity follows from the simple stationary eigenvalue. Thus \(\rho_\infty\ge1\). The infimum concerns the record, before specifying Euclidean coordinates.

**Theorem PL.** For every finite real \(\sigma>\rho_\infty\), the exact possible pairs with first entry \(\sigma\) are
\[
   (\rho(G),e(G))=
   \begin{cases}
       (\sigma,\lceil\sigma\rceil),&\sigma\notin\mathbb Z,\\
       (\sigma,\sigma)\ \text{and}\ (\sigma,\sigma+1),&\sigma\in\mathbb Z .
   \end{cases}
   \tag{PL1}
\]
No positive exponent below \(\rho_\infty\) occurs. At a finite attained endpoint \(\rho_\infty\), the nonintegral case again has the stated unique placement value. For an attained integer endpoint \(k\) the value \(k+1\) always occurs. The value \(k\) occurs precisely if some comparison fits in \(k\) dimensions **and has infinite support**. In the absence of a finite comparison, the latter condition may be checked by the existing [phase criterion](../equivalence_20261227b/universal_struct_phase.md) in its one-step setting.

A finite comparison itself contributes \((0,1)\). If one exists, then \(\rho_\infty=1\) and both \((1,1)\) and \((1,2)\) occur, by tensoring it with the two linear-growth examples in [PX](placement_examples.md) using [PR](placement_realizations.md). Formula (PR3) transfers the growth exponent, and the placement dimension equals that of the infinite factor since the other factor has fixed finite size. For the lower direction restrict to a slice, on which each infinite-factor edge costs at most two steps. For the upper direction encode the finite labels by distinct residues.

Thus the remaining endpoint issues are the attainment of the infimum and, when integral, the existence of a comparison at the critical integer. The result does not calculate the infimum from dimension of a continuum alone. For instance, the [flat visible-rank criterion](../dimensions_20261227/duality_max_quotients.md) gives \(\rho_\infty=4\) attained for the first square four-torus at one step and all positive-gap orders. Use the envelope \(L(r)=(1+\log r)^2\) there. The critical placement four is impossible. Exactly \((4,5)\) and all pairs in (PL1) with \(\sigma>4\) occur.

The upper restrictions follow from [Theorem P](placement.md). To fill the indicated ranges, we construct a family of finite fibers over the vertices of an arbitrary infinite support. The fibers grow at distant vertices while edge jumps split into boundedly many choices. This permits increases in the exponent by a noninteger less than one.

## 2. A common exterior cutoff lemma

**Lemma PL1.** Let \(G\) be an infinite admissible support of finite \(\rho(G)\). Fix an origin \(o\). There is a finite integer radius \(R\) such that every nonempty finite \(S\subset G\setminus B_G(o,R)\) satisfies
\[
        \lambda_{\max}(\mathbf1_S P_i\mathbf1_S|_{\ell^2(S,\pi)})
                    <\beta_i
                   \quad\text{for every }i.
        \tag{PL2}
\]

**Proof.** Fix a single step. If no such radius exists, choose an arbitrary number of finite bad sets successively outside balls containing the previous sets and their one-step neighborhoods. On each choose a nonzero vector with Rayleigh quotient at least \(\beta_i\). These vectors have disjoint support and zero pairwise cross terms for \(P_i\). Thus their span has Rayleigh quotient at least \(\beta_i\). If its dimension exceeds the finite rank of \(\mathbf1_{[\beta_i,1]}(P_i)\), some nonzero vector in the span belongs to the spectral subspace below \(\beta_i\). Its Rayleigh quotient is strictly below \(\beta_i\), even when the spectrum accumulates at the endpoint. This contradiction gives the radius. Take the maximum over the finite list. \(\square\)

The strict bound in (PL2) need not be uniform over the finite sets. The proof below only uses these finite compressions.

## 3. Lifting with observations fixed

Fix any bounded sequence of nonnegative integers \(b_j\), \(j\ge1\), and set
\[
          B=\sup_j b_j,\qquad C_j=2^{\sum_{l=1}^j b_l},\qquad C_0=1.
\]
A vertex \(x\) has height \(t_x=\max(0,d_G(o,x)-R)\). Give it one block of \(b_j\) independent signs for each \(j\) with \(2^{j-1}\le t_x\). These are finite sets of signs at each vertex. Split its original mass \(\pi(x)\) uniformly among the resulting labels \((x,\omega)\). Every observable at \((x,\omega)\) is its original value at \(x\).

Each step first selects \(y\) by the original law \(P_i(x,\cdot)\). For any such move \(|t_x-t_y|\le1\). When the heights agree, preserve all signs. When crossing between heights \(t-1,t\), \(t\ge1\), designate
\[
                     j(t)=1+v_2(t),
\]
where \(v_2(t)\) is the exponent of two dividing \(t\). Preserve every shared block except \(j(t)\). If block \(j(t)\) is present at the destination, redraw it uniformly and independently. Moving downward through its first activation height discards the block. This defines the lifted stochastic operators \(\widetilde P_i\) and their union support \(\widetilde G\).

The joint law of the signs at the ends of a given edge is uniform with equality on the preserved blocks and independent on all other blocks. It is symmetric on reversal after exchanging the endpoint spaces. This proves detailed balance. Any specified positive floor decreases by at most the factor \(2^{-B}\). Any path in \(G\) lifts from each initial label. A path down to \(o\) ends at its unique label, so reversibility gives connectedness.

Functions constant within the fibers carry the original steps and multiplication operators. Hence all observed word values, including mixed waits, are unchanged. Isometries from reached spaces lift isometrically through the same copy, preserving compact multiplication errors from those spaces into the full space.

For the complete cutoffs, use the orthogonal Walsh decomposition within the sign fibers. For each finite subset \(S\) of specific signs, the corresponding functions have the form \(f(x)\chi_S(\omega)\), where \(\chi_S\) is the product of those signs. The coefficient space is \(\ell^2(D_S,\pi)\) where \(D_S\) consists of the vertices carrying all signs in \(S\). For the empty set this is the original space. The indicated spaces form an orthogonal direct sum equal to the entire lifted space since every fiber is finite and uniform.

For \(S\ne\varnothing\) all lifted steps preserve this subspace. In coefficient coordinates each step equals \(P_i\) on \(D_S\) with entries across a redraw of any sign in \(S\) set to zero. Indeed the corresponding conditional sign product averages to zero, and a preserved product has coefficient one. Edges leaving \(D_S\) also give zero. Thus on this subspace the step is the direct sum of its **original finite compressions** to the parts of \(D_S\) between consecutive cut heights. To see finiteness, fix any represented block \(j\). Cuts occur at every positive odd multiple of \(2^{j-1}\), with gap \(2^j\). The vertices between two consecutive cuts lie in a finite ball. All these parts are exterior to \(B_G(o,R)\), and no edge skips a cut.

Consequently the lifted steps are positive semidefinite when the original ones are. By (PL2) their additional spectral projections on \([\beta_i,1]\) vanish. A countable direct sum of matrices with upper eigenvalues strictly below \(\beta_i\) has zero spectral projection on that closed interval even if its spectrum contains \(\beta_i\) as an accumulation point. The complete cutoffs are preserved. Compressions may fail to commute, explaining the scope of Theorem PL.

## 4. The packing effect of the lift

For all large integers \(l\), write \(r=2^l\). The lift obeys
\[
 \begin{split}
   V_{\widetilde G}(r)&\le 2^{3B} C_l V_G(r),\\
   V_{\widetilde G}(3r)&\ge
       C_{l-a}\big(V_G(r)-V_G(R+2^{l-a})\big)
               \qquad(l\ge a\ge1).
 \end{split}
 \tag{PL3}
\]
For the upper bound, all vertices within \(r\) steps project into one original \(r\)-ball. Heights on any path from the center stay in an interval of length at most \(2r\). For indices \(j>l+2\), every possible redraw or activation crossing has upper height divisible by \(2^{l+2}\). There is at most one such crossing height within that interval, and it designates only one index. Thus for a fixed projected endpoint, all bits beyond block \(l+2\) except for at most \(B\) signs are determined by the initial label. Any end block newly activated along a path must have crossed its activation height. The number of endpoint labels is bounded by \(2^B C_{l+2}\le 2^{3B} C_l\).

For the lower bound, start at any lift of a center attaining \(V_G(r)\) and follow a path of length at most \(r\) to a vertex \(y\) with \(t_y\ge 2^{l-a}\). Follow a shortest path toward \(o\) for \(2^{l-a}\) steps and return to \(y\). Along that segment each block \(j\le l-a\) sees at least one cut, since the consecutive crossing heights contain a full period \(2^j\). On the return the last redraw for each such block may be prescribed arbitrarily. This yields at least \(C_{l-a}\) endpoint labels for \(y\). At most \(V_G(R+2^{l-a})\) projected vertices are excluded. This proves (PL3).

Let \(\rho=\rho(G)\). There are integers \(l_i\uparrow\infty\) such that
\[
   \log_2 V_G(2^{l_i})=(\rho+o(1))l_i,\qquad
   V_G(2^{l_i})-V_G(R+2^{l_i-a})\ge\tfrac12 V_G(2^{l_i})
   \tag{PL4}
\]
with a single fixed \(a\), for instance \(a=4\). Indeed \(V_G(2^l)\) has the same upper growth exponent by monotonicity. Choose a sequence of positive \(\epsilon_i\downarrow0\), each smaller than \(\rho/2\). For each \(i\) take a new arbitrarily late record high of \(V_G(2^l)2^{-l(\rho-\epsilon_i)}\). Compare with level \(l-a+1\), using \(R+2^{l-a}\le2^{l-a+1}\) for large \(l\). The ratio of that previous count to the chosen count is at most \(2^{-(a-1)(\rho-\epsilon_i)}\), which is less than \(1/2\) since \(\rho\ge1\).
 
Thus whenever \(\log_2 C_l/l\to\alpha\ge0\), (PL3) and (PL4) imply
\[
                      \rho(\widetilde G)=\rho+\alpha .
                      \tag{PL5}
\]

## 5. Choosing the desired placement integer

If \(\sigma>\rho_\infty\), fix an infinite admissible support with \(\rho<\sigma\) and set \(\alpha=\sigma-\rho>0\). For nonintegral \(\sigma\), choose \(C_l=2^{\lfloor \alpha l\rfloor}\), which indeed arises from bounded nonnegative integers \(b_j\) by differencing the exponents. Equations (PL5) and (P2) give the unique value.

For integer \(\sigma\) we tune the subpower factor. We use a simple envelope. For any sequence \(a_l\ge1\) with \(\log_2 a_l=o(l)\) and fixed \(\delta>0\), let
\[
       L_l=\sup_{m\ge0} a_m 2^{-\delta(m-l)_+}.
\]
This is finite, nondecreasing, at least \(a_l\), and \(L_{l+1}/L_l\le2^\delta\). Also \(\log_2 L_l=o(l)\), since for each \(0<\eta<\delta\) we can bound \(a_m\le K_\eta 2^{\eta m}\) and hence \(L_l\le K_\eta 2^{\eta l}\).

To obtain \(e=\sigma\), take \(B_0>2\sigma+2\), \(0<\delta<\alpha\) and
\[
 a_l=(1+l)^{B_0}\max(1,2^{-\rho l}V_G(2^l)),\qquad
 C_l=2^{\left\lfloor\alpha l-\log_2(L_l/L_0)\right\rfloor}.
\]
The exponents of \(C_l\) start at zero, have bounded nonnegative integer increments, and have slope tending to \(\alpha\) in the sense of (PL5). By the upper bound in (PL3),
\[
    V_{\widetilde G}(2^l)\le C\,2^{\sigma l}(1+l)^{-B_0}.
\]
Monotonicity gives the same order at all radii. The logarithmic clause of Theorem P yields \(e(\widetilde G)=\sigma\).

To obtain \(e=\sigma+1\), allow also \(\alpha=0\) if the integer endpoint is attained and \(G\) is an attaining graph. For the record sequence (PL4) take
\[
 a_l=
 \begin{cases}
   \max(1,l\,2^{\rho l}/V_G(2^l)),&l=l_i\text{ for some }i,\\
   1,&\text{otherwise},
 \end{cases}
 \qquad
 C_l=2^{\left\lfloor\alpha l+\log_2(L_l/L_0)\right\rfloor}
\]
with any fixed \(\delta>0\). Again these are admissible exponents. By (PL3) and (PL4) at \(l=l_i\), using \(C_{l-a}\ge2^{-aB} C_l\),
\[
         V_{\widetilde G}(3\cdot2^l)
           \ge c C_l V_G(2^l)\ge c' l\, 2^{\sigma l}.
\]
Packing excludes \(\sigma\) coordinates, while (PL5) and Theorem P supply \(\sigma+1\). This proves (PL1) and the assertion at an attained integer endpoint. \(\square\)

The construction preserves the process on the old observed subspace exactly at every step. Branches are added at integer heights in a fixed graph. No sampling of a continuous field, limit of the spacing or identification of the sites with continuum points enters the proof.

**Finite check.** [The rational arithmetic test](placement_checks.py) lifts two different steps on a 39-vertex path to 160 vertices. It verifies exterior cutoff inequalities by positive pivots, detailed balance, 10,264 Walsh entries and an example mixed word with a common scalar label. It does not test the asymptotic placement assertion.
