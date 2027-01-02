# What equality of scheduled words can force on hidden matrices

Use the stationary one-observation-per-tick convention of [schedule](schedule.md). A nonempty list \(u=(s_1,\ldots,s_j)\) of permitted gaps has transition \(T_u=T_{s_1}\cdots T_{s_j}\). Summing all intermediate letters tests this list as one gap. Distinct gap names may be abstract controls. All ranks of operators below are algebraic ranks unless stated otherwise. The hidden system has positive stationary masses after deletion of zero-mass sites.

The context quotient identifies the transition equalities actually detected by words. On an interval, even finite-rank errors in all the hidden addition identities are impossible for a locally placed model reproducing a nonconstant ordinary heat table. An explicit finite test gives a discrepancy at every site. In a reversible model this discrepancy lies outside the reached context space.

## CS1. Audit of the integer grading

The necessity argument SG is valid under the common stationary probability, common row-local finiteness and exact product identities assumed there. Here are the checks needed to use it.

For a positive stationary law, every positive edge of an individual product is reversible by a directed path of that same product. Indeed the forward reachable set from its endpoint is closed. The balance formula excludes any strictly positive incoming edge from outside a closed set. A finite-support complex row fixed by the product gives a closed finite support for its absolute value by the row triangle inequality and equality of total masses. Under exact commutation, the translates of one finite stationary class measure by all products are again finitely supported stationary measures for this product. Their supports cover the common class. If a product \(UV=VU\) has only finite classes, \(U,V\) act inversely on its invariant probability simplex. Its extremal laws are the individual class laws. Each induced permutation has finite cycles by preservation of a probability positive on every class, proving the asserted factor property.

At one fixed site the compactness needed is only finite-dimensionality of the linear span of the one-step rows. Quotienting the commuting algebra by the kernel of row evaluation is legitimate by commutation. Passing to a minimal prime under the row-sum character does not discard any infinite-class step. Membership of \(a_t-1\) in that prime yields a nonzero annihilator by the minimal-prime localization argument of SG, hence a finite-support invariant row. Conversely a finite class gives algebraic dependence of powers at the chosen site, so the image in the domain is constant, necessarily one. This verifies the key equivalence (SG3).

For the norm grading, integrality over a polynomial normalization makes the field norm a polynomial. Its degree vanishes precisely at the units. In a fixed span the polynomial coefficients of the norm have uniformly bounded total degree in the normalizing variables, by computing the one multiplication determinant and interpolating. Applied to the augmentation-one slice, the top homogeneous equations for constant norm are the nonconstant polynomial coefficients of the norm of an augmentation-zero vector. Their only common zero is zero, since a nonzero such vector cannot be a unit. The homogeneous reduction in SG therefore makes the normalized unit list finite. The positive-relation exclusion is needed at this point: commuting invertible generators without the stationary factor argument need not have a common positive weight.

The field-norm valuations in SG separate the finite-rank unit subgroup because a nonconstant unit combination can be put in a transcendence basis. Their integer restrictions span the rational dual, and the determinant degree bound also bounds each such valuation on a fixed finite-dimensional span. Thus a sufficiently large integer multiple of the first degree plus a separating integer combination gives exactly the required zero set, uniformly bounded on the generators. Each test uses finitely many vanishing conditions in row coordinates, so it also gives the stated Borel assertion. For the continuous refinement SP, padding by infinity on **both** sides of a fixed degree gives the full divisor on the sphere, even across degree drops. This ensures multiplicativity for lists of different lengths. The unit masks are locally constant near the finitely many units; the remaining compact set has a uniform disk containing a numerator root for each element of it. These facts justify the two stages making the least occupied degree strictly positive. A continuous deterministic grading is not needed for this refinement.

For SI the overlap argument is valid for arbitrary dense additive subgroups with both endpoints. Finite rank in a sum matrix is supplied by just the first-step neighbors. In the propagation of zeros a triangular matrix may be taken with entries at successive displacements \((i-j)d\) at any proposed interior boundary. This argument needs neither continuity nor analyticity of the entries. The least step count giving strict overlap is \(\lfloor a/(c-a)\rfloor+1\), so a contact of the endpoints cannot be used as an open overlap. The four-site example at \(a=1,c=2\) has \(w^t v=0\), \(u^t v=u^t w=0\), and zero sums of all three vectors. Its square-zero correction disappears after two factors and at the single value \(s=2\). This explains the extra unit at this contact. I do not infer sharpness at the other integer contacts from SI alone.

## CS2. The transition quotient seen by all contexts

For gap lists \(u,v\), say \(u\equiv v\) if replacing one by the other between two observations, summing away all intervening letters of that list, preserves the resulting word probabilities for **all** finite preceding and following observed contexts. This is a semigroup congruence: further gaps with no intervening observations can be produced by summing letters. For a nonconstant ordinary heat experiment this is exactly equality of total elapsed time. The forward implication follows already by taking one nonconstant likelihood at both ends, because
\[
           \sum_{j:E_j>0}e^{-tE_j}
                       |\langle \ell,\phi_j\rangle|^2
\]
is strictly decreasing on \(t>0\). The reverse follows by the heat semigroup law in the whole context. Thus the congruence is intrinsic even if gap coordinates are not supplied.

On a hidden state space with positive stationary law put \(H_\pi=L^2(\pi)\), use \(M_i\) for multiplication by a likelihood, and define two closed spaces
\[
 \begin{split}
  \mathcal R&=\overline{\operatorname{span}}\{
          M_{i_0}T_{s_1}M_{i_1}\cdots T_{s_l} M_{i_l}1\},\\
  \mathcal L&=\overline{\operatorname{span}}\{
          M_{i_0}T_{s_1}^*M_{i_1}\cdots T_{s_l}^* M_{i_l}1\}.
 \end{split}
\]
Include \(l=0\), and allow the blank \(M_0=I\) by summation. Each transition is a contraction by stationary Jensen. The definition has one observation at each permitted tick. It does not presume access to products of different likelihoods at a single tick.

**Theorem CQ.** Put \(N=\mathcal R\cap\mathcal L^\perp\). All the \(T_s\) preserve both \(\mathcal R\) and \(N\), and the gap operators on \(\mathcal R/N\) satisfy
\[
                   T_u=T_v\text{ there}
                         \quad\Longleftrightarrow\quad u\equiv v . \tag{CQ1}
\]

Consequently, if both context spans are dense then every such identity is forced on the actual hidden matrices. In a reversible family the spans coincide, \(N=0\), and every identity holds on the whole reducing subspace \(\mathcal R\). If both spans have finite codimension, every difference \(T_u-T_v\) for \(u\equiv v\) has rank at most
\[
                     \operatorname{codim}\mathcal R+
                     \operatorname{codim}\mathcal L .
\]
Indeed \(T_s\mathcal R\subseteq\mathcal R\) by the blank, and \(T_s^*\mathcal L\subseteq\mathcal L\) likewise. The defining equalities are exactly \(\langle l,(T_u-T_v)r\rangle_\pi=0\) on the two sets of generators. By density in their respective spans they say \((T_u-T_v)\mathcal R\subseteq N\), proving all the assertions. The rank bound uses the possible extra image of a complement to \(\mathcal R\).

**Counterexample with distinct likelihoods and strict positivity.** Even commutation need not hold elsewhere. On two visible states use
\[
 P_s=\tfrac12
 \begin{pmatrix}1+e^{-s}&1-e^{-s}\\1-e^{-s}&1+e^{-s}\end{pmatrix},
                 \qquad \ell(1)=1/4,\quad \ell(2)=3/4 .
\]
Take a uniform four-state factor with \(r=(-3,-1,1,3)^t\), and choose a Euclidean orthonormal basis \(a,b\) of the plane perpendicular to both \(r\) and the constant. Set
\[
  w_s=a\cos s+b\sin s,\qquad
  Q_s=\mathbf1\mathbf1^t/4+\eta w_s w_s^t,
                    \qquad 0<\eta<1/4 .
\]
Use \(T_s=P_s\otimes Q_s\) with the two complementary likelihoods \(\ell(i)+r_j/32\) and \(1-\ell(i)-r_j/32\) at \((i,j)\). All eight first likelihoods are different, and every hidden transition on positive gaps is strictly positive, analytic and reversible for uniform mass.

Every stationary word has its original two-state probability. Indeed expand the products and take the last factor containing \(r\) in any nonconstant-factor term. It is killed by the preceding \(Q_s\), or by the initial mean if it is the first position, because subsequent factors on the auxiliary chain are constant. Yet for generic pairs of times the two rank-one projections do not commute. Distinct emissions, irreducibility and reversibility together therefore do not replace the context hypothesis. In this example the invisible factor can be made commuting but nonadditive instead, by using a fixed unit \(w\) in the same plane and constant \(0<\eta<1/4\) in \(Q_s\).

## CS3. A finite interval certificate at every site

A target has the **infinite-return property** if for each nonempty gap word \(u\), repeating it periodically and recording only at block boundaries gives an ergodic stationary single-step law of infinite word Hankel rank. Every ordinary heat target in SH has this property by the finite-transfer rank contradiction and mixing of [schedule §4.1](schedule.md). In any common stationary hidden realization every \(T_u\)-class must then be infinite. Indeed a finite class has positive mass; its normalized restriction yields a stationary component, which by ergodicity must be the whole observed law, contradicting infinite rank.

Suppose the allowed controls include the following arithmetic progression of \(B+1\) distinct positive gaps:
\[
         s_j=a+j(c-a)/B,\qquad 0\le j\le B,\qquad
                    n a=m c,\quad n>m\ge1\text{ integers}.       \tag{CI1}
\]
Assume the common one-step successor set at each site has size at most \(B\). A separated placement with a uniform jump bound has such an integer \(B\). Every nondegenerate interval of allowable gaps includes such a progression for every fixed \(B\).

**Theorem CI.** If \(T_a\) has only infinite classes, at **every site** \(x\) some pair of equal-total lists in (CI1) of lengths at most \(nB\) gives different rows. In a separated placement with bounded jumps at least one of this fixed finite list of matrix differences has infinite rank. The same claim holds for a stationary realization of an infinite-return target. In a reversible realization of an equal-total table, there are infinitely many pairwise disjoint, uniformly finitely supported nonzero vectors in the orthogonal complement of the reached context space, supplied by the discrepancies.

In fact take any \(B+1\) distinct commensurable gaps, write them \(s_i=k_i\delta\) with positive integers \(k_i\) and \(\delta>0\), and let \(s_0\) be any one whose matrix has only infinite classes. The length bound becomes \(\max k_i\). Only these tests are needed:
* equality at equal totals among all lists of length \(k_0\);
* comparison to the \(j\)-fold repetition of \(s_0\) when such a length-\(k_0\) total is \(j s_0\).

For (CI1) take \(k_i=m B+(n-m)i\), \(\delta=a/(mB)\).

**Proof.** Fix \(x\). There is a nontrivial relation \(\sum c_i\delta_x T_{s_i}=0\) since the rows are supported on at most \(B\) coordinates. Let \(F(z)=\sum_i c_i z^{k_i}\), nonzero since the exponents are distinct. Multiplying over the \(k_0\)-th roots of unity gives
\[
                   \prod_{\zeta^{k_0}=1}F(\zeta z)
                                  =P(z^{k_0})\ne0 .              \tag{CI2}
\]
Indeed the left side is invariant under all those rotations. Its ordinary degree is at most \(k_0\max k_i\). Form the ordered matrix product
\[
                  \delta_x\prod_{\zeta^{k_0}=1}
                         \left(\sum_i c_i\zeta^{k_i}T_{s_i}\right),
\]
placing the factor with \(\zeta=1\) first. This row is zero. If all indicated equalities held at \(x\), group the expansion by total exponent. The terms at nonmultiples of \(k_0\) cancel by (CI2); those at \(j k_0\) sum to the coefficient of \(z^j\) in \(P(z)\) times \(\delta_x T_{s_0}^j\).

It follows that \(\delta_x P(T_{s_0})=0\). This would put all forward powers of this row in the span of finitely many of them, by the nonzero polynomial recurrence with constant coefficients. Each such row has finite support. Their finite union contains the entire class of \(x\) by positivity and stationarity, impossible. No untested commutations were used in the calculation.

For the rank assertion, in a separated placement each of the finitely many difference matrices has finite propagation in a metric with uniformly finite balls. Thus a matrix with infinitely many nonzero rows has infinitely many linearly independent rows, by taking rows with disjoint supports. At least one difference has this property. More generally the rank conclusion holds with just common row-local finiteness and bounded one-step successor count if the model is reversible, since the uniform bound then also holds on predecessors. In that case CQ gives \((T_u-T_v)\mathcal R=0\) for the equal-total tests of an infinite-return heat table. The rows of a discrepancy, divided coordinatewise by \(\pi\), give the claimed finitely supported vectors by the \(L^2(\pi)\) pairing. \(\square\)

For the conclusion about actual finite-rank differences we henceforth impose finite incoming as well as outgoing neighborhoods, as is automatic in the fixed-spacing placement model. The sitewise conclusion itself uses no incoming-neighborhood condition.

**Quantitative form.** If jumps have length at most \(J\), let \(M=\max_i k_i\), let \(N_*\) be the number of tested pairs, and let \(V(r)\) bound the number of occupied sites in any radius-\(r\) ball. For any finite set \(F\) of occupied sites some tested difference has rank on rows in \(F\) at least
\[
                          \frac{|F|}{N_*V(2MJ)} .
\]
Indeed one difference is nonzero at that many rows before the packing loss \(V(2MJ)\), and greedy thinning gives disjoint supports. This is a rank statement at actual sites and makes no lower bound on the probability discrepancy of any one entry.
