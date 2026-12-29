# Polynomial operator growth suffices even for positive semidefinite comparisons

## 1. Strengthening O7

**Theorem OG.** Under the growth assumption (O7.1) of [O7](orders_growth.md) at the given finite positive time list, all conclusions (O7.2), including the full lattice and complete cutoffs, can be obtained with positive semidefinite reversible stochastic steps. No growth hypothesis at the half-times is needed. Work on real \(L^2\) and with real closed reducing subspaces, or their complexifications. The role of the half-heats in the proof is internal to a signed symmetric factorization. The comparison has one physical step per listed time.

The proof below uses the filtration and local operator mechanism of [O7](orders_growth.md) and [O6](orders_network.md) through the symmetric solution [O2](orders_routing.md). It changes the Hilbert space for that part of the construction. Only after returning to the original Hilbert space do we use [O1](orders_replication.md) to realize stochastic motions.

### The tagged operators

Index the listed times by \(a=1,\ldots,u\). Put \(J_a=e^{-t_aL/2}\), so \(J_a^2=K_a\). On \(\widetilde{\mathcal H}=\bigoplus_{b=0}^u L^2(M)\), with tag inclusions \(\iota_b\), use
\[
 \begin{split}
   \widetilde T_a&=\iota_a J_a\iota_0^*
                      +\iota_0 J_a\iota_a^*,\\
   \widetilde M_p&=\iota_0 M_{f_p}\iota_0^*,
                \qquad \widetilde W=\bigoplus_{b=0}^u W ,\\
   \widetilde B_i&\in\{\widetilde T_a,\ 
                        \Pi_{\widetilde W}\widetilde M_p\widetilde T_a\}.
 \end{split} \tag{OG1}
\]
The unit letter uses \(\widetilde T_a\) itself. The operators \(\widetilde T_a\) are symmetric, commute with the diagonal energy projections and reduce \(\widetilde W\). They need not commute with one another. They have norm at most \(e^{-t_a Rk/2}\) on the complement of the diagonal energy prefix \(<Rk\).

The span of the words in (OG1) has polynomial growth. First, on the original \(L^2\) the span for the alphabet \(K_a,\Pi_W M_{f_p}K_a\) has polynomial growth by the triangular argument in O7 §2. Explicitly, on \(W\) it is (O7.1). A word starting on \(W^\perp\) first uses a commuting product of heats, then either finishes or enters \(W\) by one projected letter, after which (O7.1) applies.

In (OG1) fix the starting and ending tags of a word. From any tag a given letter has at most one possible output tag. A nonzero route consists of at most one initial move \(b\to0\) if it starts outside zero, a string of excursions \(0\to a\to0\), and at most one final move \(0\to c\). The projected letter can only act into zero. Each excursion therefore uses the **same** \(a\) twice and is either \(K_a\) or \(\Pi_W M_{f_p}K_a\) on the central tag. The two unpaired end factors are drawn from fixed finite lists. The empty word is included separately. Summing the dimension estimates for these finitely many tag blocks gives the polynomial bound. Inserting either projection onto \(\widetilde W,\widetilde W^\perp\) preserves the bound by splitting the input into those two spaces. Pure half-heat moves preserve them, and a projected letter enters \(\widetilde W\). Tag projections merely restrict the possible routes. Taking adjoints preserves dimensions. A single shared auxiliary tag for unequal times would have allowed mixed half-time sums and would not justify this argument.

### Applying the signed construction

Take the low prefix, including constants, in every tag. Let \(H\) be the original high spectral space and \(\widetilde H=\bigoplus_b H\). Form (O7.3) with the tagged operators and diagonal energy prefixes. Each filtration subspace splits by tag. Indeed every operator used there and each adjoint maps one tag into at most one tag, and the complement projections preserve all tags. Use an orthonormal basis respecting both tags and \(\widetilde W,\widetilde W^\perp\). The first high level \(\widetilde H_1\) contains the original high cross terms in the central tag. The proof of (O7.4)–(O7.5) uses exactly the forward and adjoint inclusions and the stated decay, now with \(s_*=\min_a t_a/2\). The raw count still grows polynomially by (OG1).

Let \(\widetilde A_p\) be the compression of \(\widetilde M_p\) to \(\widetilde H\). Its shell displacement is at most one by the slow multiplier clause and symmetry. The head and initial rows of [O4 §3](orders.md) remain available. Use the ordinary cubature on the central part of any finite group of shells. On each auxiliary tag take orthonormal coordinate rows with tuple zero, then apply the same shell weights as on the central tag. Their compression gives precisely zero on these tags and in all cross blocks. Zero is admissible since the letters are centered. The correction and Gram budgets now apply verbatim. The head uses \(\widetilde H_1\) for its last summand, and both head portions split by tag.

Apply O6 and O7 §§3–7 to the tagged directions. The middle column restriction is \(\widetilde E=\widetilde W\cap\widetilde H\). No positivity or commutation of the individual \(\widetilde T_a\)'s is needed in these steps. The target in (O4.3) has the same compatibility because \(\widetilde T_a\) is symmetric. After O2 and its head compression we obtain the signed slots with
\[
 \begin{split}
 \widetilde S_a\widetilde Q&=\widetilde Q\widetilde T_a,\qquad
 \widetilde S_a\widetilde J=\widetilde Q\widetilde T_a\widetilde E_0,\\
 \widetilde S_a\widetilde D_p\widetilde Q|_{\widetilde E}
    &=\widetilde Q\widetilde T_a\widetilde A_p|_{\widetilde E},\\
 \widetilde Q^*\widetilde Q&=I,\qquad
 \widetilde Q^*\widetilde J=\widetilde E_0,\qquad
 \widetilde Q^*\widetilde D_p\widetilde Q=\widetilde A_p .
 \end{split} \tag{OG2}
\]
Here \(\widetilde E_0\) includes \(\widetilde H_1\) into \(\widetilde H\), and the \(\widetilde T_a\)'s in these identities are restricted to \(\widetilde H\). The \(\widetilde S_a\)'s are symmetric, exponentially small in \(R\), with bounded jumps and polynomial address occupancy.

### Squaring before removing the auxiliary head

Let \(H_1^0=\iota_0^*\widetilde H_1\), and use \(\iota_0\) also for the central inclusions on \(H\) and \(H_1^0\). Set \(E_0:H_1^0\hookrightarrow H\). Let \(C\) restrict output slots to **all** ordinary slots and the central tag of both parts of the head, so \(C^*C\) is that coordinate projection. Define
\[
 \begin{split}
       Q&=C\widetilde Q\iota_0,\quad
       J=C\widetilde J\iota_0,\quad D_p=C\widetilde D_p C^*,\\
       S_a&=C\widetilde S_a^{\,2} C^* .
 \end{split} \tag{OG3}
\]
The ranges of \(\widetilde Q\iota_0,\widetilde J\iota_0,\widetilde D_p\widetilde Q\iota_0\) are fixed by \(C^*C\), by the block form of the head. No purity of the ordinary slot vectors in the tag decomposition is needed. Thus \(Q^*Q=I,\ Q^*J=E_0,\ Q^*D_p Q=A_p\). Applying the first identity of (OG2) after each of its three directed identities, then using \(\widetilde T_a^2\iota_0=\iota_0 K_a\) and \(\widetilde A_p\iota_0=\iota_0 A_p\), gives
\[
       S_a Q=QK_a|_H,\quad S_aJ=QK_a E_0,\quad
       S_aD_p Q|_{W\cap H}=Q K_a A_p|_{W\cap H}.
\]
In particular (O1.1) holds at the **given** times. Squaring in (OG3) comes before discarding any head slot. The square can pass through auxiliary slots. Each \(S_a\) is positive semidefinite by compression, has exponentially small norm and has at most twice the original jump cap. The surviving head has exactly the prescribed form, now on central smooth functions, with \(H_1^0\) containing all required cross terms.

Apply O1 with the given times as working times and stop before its final squaring. Its copy-space compressions preserve positive semidefiniteness. The quotient motion is positive semidefinite, as are its multiples by the low heat coefficients. The high motion is now positive semidefinite by (OG3), and all remaining directions carry zero. Entrywise positivity, cutoffs, full lattice and (O7.2) follow from O1, with \(W\subset {\rm low}\oplus(W\cap H)\). This proves OG. \(\square\)

## 2. Independent checks of O6 and O7

The conclusions of O6 and O7 follow under the stated polynomial **operator-span** hypothesis with the real-space convention above. The following points identify where stronger assumptions might otherwise appear to be necessary.

### Operator algebra versus individual vectors

The adjoint orbit bound in O7 §1 does not require polynomial growth of the algebra generated jointly by the letters and their adjoints. On \(W\) write \(C_p=\Pi_W M_{f_p}|_W\), \(C_0=I\). An adjoint word of positive length is \(K_a D_{w'}C_p\), with the two end letters chosen from finite sets and \(|w'|\le k-1\). The maximal evaluation-rank argument therefore bounds the dimension of the length-\(k\) operator space by
\[
       s(k)\{2+u(m+1)s(k-1)\},\qquad
       s(k)=\max_{v\in W}\dim\operatorname{span}_{|w|\le k}D_wv ,
\]
for \(k\ge1\). Indeed an operator killing a maximizing vector maps into the maximizing orbit by the perturbation argument there, and its adjoint is determined by its values on that finite-dimensional orbit. The Baire step is valid because each finite orbit rank test is a closed Gram condition, and the smooth subspace of \(W\) is complete in its spectral smooth topology and dense in \(W\). These arguments establish sufficiency of the uniform or pointwise-on-all-vectors versions. Polynomial growth on a distinguished orbit alone is not used as a substitute.

In the untagged proof the extension from \(W\) to the whole space requires both the reducing hypothesis and the triangular orientation \(\Pi_W M_{f_p}K_a\). These ensure at most one entrance from \(W^\perp\). In the tagged proof the same reduction takes place after paired central excursions. An arbitrary inserted sequence of **high** projections between letters is not known to preserve such a count. The use of global products above the stage threshold avoids this extra hypothesis.

### Local evaluation network

The determinant-maximizing basis in O6 needs no condition-number estimate. Replacement by a scaled word gives each coefficient separately of modulus at most one. At a recursive boundary the old product consists of a completed child word times one selected basis word. It is a single scaled word, so no accumulation of expansion norms enters this determinant estimate. In the interior partial sums from nested blocks do multiply their absolute coefficient sums. Their logarithms add to \(O(\sum_{i\le h}\log L_i)=O(\log L)\). The formal extra scalar coordinate separates the unit from every linear combination of nonempty words, including nonempty words evaluating as the identity on the actual space. The convention keeps one empty terminal symbol per fixed length. A zero nonempty product may have an empty expansion.

The two key timing bounds are consistent. Event groups of constant size suffice because the base level is fixed and the parent budget in a child of length \(\lambda\) grows as \(\lambda^{2/5}\) against \(O(\log \lambda)\) stored digits. The base terminal count may affect the fixed group size. For a \(2r+1\) tick window, valuations with \(\lambda^{3/5}>8r\) supply at most one event jointly, since their ticks share divisibility by a power of two greater than \(2r+1\), and exact valuations separate the levels. The smaller levels live in blocks of length at most \((8r)^{10/3}\), up to the fixed base. The largest such block length exceeds the window unless it is the entire mechanism or the fixed base case. A lower-level erasure cannot discard an external digit since a fresh child mechanism begins with empty storage. These observations bound the unfrozen digits at any fixed tick by \(O(\log(2+r))\), including near terminal ticks.

For the outer stages of O7 a complete old label persists until the new raw label is fixed. Moving the scalar coefficient of the selected raw input onto the last split edge is necessary for the subsequent erasure. Afterwards the vector is \(C_t e_j\), independent of the discarded data. At a long-stage boundary the outgoing initial segment freezes its old digits and the preceding terminal segment freezes the raw index. In a walk of length at most \(2r\) through such a boundary, switching incoming lengths can occur only at the empty symbol. The interval (O7.10) has boundedly many length choices since \(\log L_h\) doubles. Removing return excursions into other lengths leaves a path in one terminal window, with its digit count bounded as in O6. Short stages are globally polynomial in \(R,1+r\), by the positive exponent \(\epsilon\) in (O7.6) and the through-scale enumeration. The tag alphabet contributes only a fixed power of \(R\). This verifies the all-center growth estimate, including possible returns without advancing the tick.

### Support and the two different exponential estimates

The adjoint clause in \(F_{k-1}\) puts \(B_w^*F_{\lfloor\sqrt{k-2}\rfloor}\) inside \(F_{k-1}\) simultaneously for \(|w|\le k-1\). This proves (O7.4), including the lower bound for all intermediate products. A raw input \(e_j\) to a previous stage of length \(L'\le C k_j^{2\epsilon}\) therefore absorbs its normalization \(D_{L'}\) once per nonidentity letter because \(2\epsilon A<1/2\). For the next stage on a partially selected input the lower level is \(c\sqrt k\). Applying the same lemma again gives the smaller \(c' k^{1/4}\) lower level, still sufficient for \(D_L\) and the entire polynomial absolute sum of O6. The shell span is bounded because the ratio of the logarithms of the upper and lower endpoints is bounded. This justifies the spare shell pairs in O7.

The small coefficient of a directed physical relation is obtained by dividing by \(D_L\), even for a vector whose representation contains a formal unit term. Since \(L\ge k^{\epsilon/2}\) and the new scale is at most \(C k^2\), this gives the power \(b=\epsilon A/4\) in (O7.9). Along a directed term and its two identity trees there are only a bounded number of shell changes and level squarings, with the bound independent of \(\epsilon\). Hence the identity paths and trees cost at most \(\exp(C n^{M\epsilon}\log(2Rn))\), where \(M\epsilon<b\) by \(A=100M\). The exponential absorption in O2 works uniformly for large \(R\). The bounded starting levels use the actual high heat norm and direct expansions, avoiding all normalizations at those levels.

### Symmetric routing and conditional lift

For a nonhead slot with direction \(v\), write its unweighted column row
\[
             r(v,d)=(v,(d_p\Pi_Ev)_p,0).
\]
To make the use of O4 §5 explicit, an **arbitrary** initial tuple \(d\) should be resolved at the seed split, before carrying signed tuples down the identity trees. For every seed piece the identity is
\[
 r(v,d)= r(v,0)+\sum_p (d_p/c_0)
                        \{r(v,c_0 e_p)-r(v,0)\}.
\]
Only these standard tuples need be present on intermediate rows. Their coefficients are uniformly bounded, and the same formula at a distinguished raw vector resolves a negative tuple. The power weights belong to O2's \(\gamma_i\) rather than to these unweighted directions. Filling amplitudes stay in the directions with \(\gamma_i=1\). This verifies the decomposition requirement including very small filling amplitudes. In the directed equations the middle component follows from
\[
   \Pi_E\Pi_W M_{f_p}K_a v=\Pi_E A_p(K_a|_H)v,\qquad v\in H .
\]
Before a high-stage transition the global product remains high by (O7.4), so resolving \(\Pi_E\) on the child does not require a new list of directions. In the bounded-level calculation the low coordinates can be removed explicitly. The same equalities hold with the tags in (OG1).

For the address estimate the temporary paths to an orthant have lengths \(\lceil n^\zeta\rceil\). Only polynomially many paths can be entirely crossed in \(2r\) steps. Every longer path incident to the remaining neighborhoods contributes at most \(O(r+1)\) points there. This verifies the uniform growth required in O7 §6. Choosing \(j_0=O(\log(2R))\) with sufficiently large constant in P lets a strict power margin absorb \(R^C\) in every dependency estimate. The resulting unexpanded floor map retains uniform Lipschitz constant and polynomial occupancy. Radius interpolation has bounded drops since \(2\nu<\epsilon/2\). On the two trees the lower radius exponent \(\nu/M\) exceeds the address exponent \(M\zeta\). Thus all partners in O2.1 exist. The triangular distinguished rows form a Riesz basis with fixed bounds by their zero and positive copies and the fixed head factor \(bI\). The compatibility \(F^*G=(L')^*T_aL'\) requires only symmetry. Compressing the duplicated head before (OG3) is legitimate by O2 because both its direction and target columns are constant on each duplicated fiber.

O1's second compression uses the common constant function on each slot's copy space. Its scalar nonhead tuples and the common partition on the head preserve the required columns, including the low-to-high \(J\) column. The head probabilities in O1.4 give counting coefficient \(\sqrt{\nu_y}J_{\rm head}c_{pi}\) on a low product and probability coefficient \(d_0^{-1}\langle h_{pi},v\rangle\) at the head on a high input. The latter is averaged with weight \(d_0\). This verifies the two cross terms at the working step. The bound on high label norms uses the moment restoration in [D §§2–3](../equivalence_20261227b/degree.md), which requires smoothness and polynomial head dimension but no uniform supremum control of an orthonormalized raw function. In the untagged proof O1 at the given times supplies stochasticity and an absolute complementary spectral bound before its final square. In OG those very same working times are used, with positive semidefiniteness already supplied by (OG3). All gap and cutoff claims concern the original listed times.

These checks address sufficiency. They do not show that every finite-dimensional comparison forces polynomial dimension of the full operator span. The growth on all vectors and growth on actual site rows are distinct hypotheses.
