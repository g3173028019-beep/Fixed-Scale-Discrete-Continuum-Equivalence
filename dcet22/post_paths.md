# Recognition from short paths even for unbounded transition ranks

## 1. Extension of MP

Use the complete smooth all-order problem and the one-point full gradient-rank hypothesis of [MP](lead_packets.md). We remove the bound on individual transition ranks whenever the following **measured path expansion** is available. It is enough to prescribe one such expansion. All ingredients of the expansion are defined in the reached space.

Take a family of nonzero maps \(P_i:H_{\lambda_i}\to H_{\mu_i}\) and an involution \(P_{\bar i}=P_i^*\), of uniformly bounded rank and with finitely many indices at each initial energy. Require a representation of each \(P_i\) by a finite real linear combination of projected words of uniformly bounded length with those specified endpoints, with bounded reuse. Thus each specification of the entire ordered list of letters and energy projections occurs in at most a fixed number of the lists. Include both orientations with this bound. As in [UG-P](../dcet21/unbounded_new_gram.md), require an exact blockwise identity
\[
               \Pi_\mu A_p\Pi_\lambda
                  =\sum_{i:\lambda_i=\lambda,\ \mu_i=\mu} c_{pi}P_i,
               \qquad c_{p\bar i}=c_{pi}.                        \tag{PX1}
\]
Here we assume in addition
\[
                   |c_{pi}|\,\|P_i\|\le C e^{C(1+\lambda_i)} .   \tag{PX2}
\]
There is no bound on the coefficients used to represent \(P_i\) by projected words. In particular the identity can use individual measured paths with polynomial coefficients in the energies if adjacent energies are comparable. The theorem below also supplies this comparability once its first test passes. We impose no local positive factorization of Gram matrices.

**Theorem PX.** Subject to (PX1)–(PX2), a finite-dimensional free high-rank comparison exists exactly under the following tests.

1. The initial spaces \(F_i=\operatorname{ran} P_i^*\) have uniformly bounded same-level overlap degree, including the identity overlap.
2. Use real paired singular directions of the \(P_i\) themselves as features. As in [HR §4](hom_relation.md) choose them by componentwise singular decomposition after [AM](../dcet2/audit_multiplicity.md). Require the dyadic packet frame of MP, and just
\[
                 D G-GD\equiv0,\qquad R A_p\equiv Y_p .            \tag{PX3}
\]
Here \(Y_p\) is the formal output of (PX1) in the new features. Each paired coefficient is the signed singular coefficient of \(P_i\) times \(c_{pi}\). The meanings of bounded support, exponential relation cost, the two-leg congruence and common integer parameters are exactly those of MP. An equality killed by physical synthesis without the short-relation property does not replace this requirement.

The result allows arbitrarily many summands in (PX1) on one ordered pair of energies. Neither the number nor the rank of the original \(\Pi_\mu A_p\Pi_\lambda\) is tested against a fixed bound. The same word may contribute to the representation of a bounded number of \(P_i\)'s, so for instance one cannot declare an arbitrary singular decomposition of a high-rank matrix to be a measured path expansion. The conclusion is qualitative existence at sufficiently late times.

## 2. Geometric control

As in UG-P, a high-rank comparison gives finitely many energies per evaluation row with a common bound. Every fixed finite depth of projected paths from one row has a uniform finite bound on the number of possible lists of intermediate energies for a nonzero product, by interpolation on bounded-radius spans of rows. More explicitly, after one projected multiplication the result lies in a neighboring row span of fixed radius. Use bounded degree, finite spectral supports and iteration a bounded number of times. Hence at most boundedly many \(P_i\) act nontrivially on any one pure projected row by bounded reuse. This gives bounded feature support for that row in any choice of bases of the \(F_i\).

For overlap one must also test vectors spanning \(F_i\). Each is spanned by images under \(P_i^*\) of at most the common rank bound many opposite projected rows. Every such image is still in a bounded-radius row span. Applying the previous counting argument once more bounds the number of \(P_j\) acting nontrivially on any of these images. These are all the overlaps. Thus test 1 is necessary, even before any imposed covariance conditions.

Conversely test 1 and (PX1) give a spanning family of uniformly bounded branching. For \(v\in F_i\), multiplication by any observed letter uses only \(P_j v\) for overlapping indices \(j\), and these outputs lie in \(F_{\bar j}\). The \(F_i\) span every level by the common-kernel argument of SG. The spanning theorem SV and [SC](lead_scale.md) therefore give (SC1). To check (SC2), take a projected path from the unit and expand every letter by (PX1). On the corresponding path of individual \(P_i\)'s each new input is in a single \(F_i\). Within a representation of a \(P_j\) every fixed-length prefix can send this input into the sum of only a bounded number of such spaces, by (PX1) again. Intermediate energy projections can therefore be interpolated at a uniformly bounded differential cost, regardless of the number or sizes of the coefficients in the expansion. The proof of SC §3 now gives (SC2). In particular \(1+\lambda\asymp1+\mu\) for each nonzero original block. Every \(P_i\) has at least one nonzero projected word between its endpoints of bounded length, so these endpoint energies are also comparable.

For clarity on geometry, the overlap and reversal operators on each \(F_i\) are bounded-length projected word combinations since the projection onto \(F_i\) is a polynomial of bounded degree with zero constant in \(P_i^*P_i\). The projected operator span on each such starting space has uniform growth \(O((1+k)^{2d-1})\) by precisely the differential cost just proved and the reduction in [V §4](../dcet21/lead_valence.md). Same-level overlap coloring and AM yield the scalar graph and (SG2) addresses as in UG-P, before using its extra Gram test. A singular basis change on each connected component of a reversal block changes an address by bounded distance since each component uses at most twice the common rank bound many vertices. This yields the needed paired singular bases and carries all Gram and reversal entries to bounded jumps. The calculation uses the arrow \(P_i\), not any nonzero scalar factor \(c_{pi}\).

## 3. Necessity

Call two packets incident if they are equal or some \(P_i\) joins them, regardless of cancellations in (PX1). The number incident to any fixed packet is uniformly bounded and their heights are comparable. The projection of a row onto one packet uses boundedly many features by Section 2. Compress by equal supports as in HR5 and MP §3. Apply the selectors of MP to the same coordinates \(q_{xP}\). In particular the formal vector on the right of (MP4) now reads
\[
       (Y_p)_P\Pi_Q w_x
       =\sum_{j:\lambda(r_j)\in P,\ \lambda(r_{\bar j})\in Q}
          \sigma_{pj}\langle r_{\bar j},w_x\rangle[j],
\]
where \(j\) ranges over singular directions, \(\lambda(r_j)\) is their energy, and \(\sigma_{pj}\) is the weighted reversal entry just defined. This differs from the single-block convention only in the number of distinct terms **available**. At an individual \(x\) boundedly many participate because the input row has bounded feature support. Synthesis gives the actual block of \(\Pi_P A_p\Pi_Q\), including when that block cancels to zero. The squared coefficient norms summed over \(x\) are bounded by \(C e^{C(h_P+h_Q)}\), by Parseval, (PX2) and polynomial counts. Hence the short-relation bounds used in MP are unchanged. The symmetric selector gives the first equality of (PX3), and the two contractions in MP §3 give the second equality. This proves necessity.

## 4. Why large coefficients do not require a new unknown

The automatic covariance argument of [DMP](dual_review_mp.md) used a bounded absolute matrix of the individual singular coefficients. The coefficients in (PX2) can instead grow exponentially. To obtain a bounded absolute matrix of the **compressed** multiplications, combine overlapping output terms before estimating them.

Let \(U\) be synthesis of the original packet Parseval families, so \(UU^*=I\). Let \(k\) bound the feature supports of \(v_a\). An absolute matrix estimate by the raw termwise expansion in (PX1) would generally lose the uniform constant. Instead put
\[
                      w_{pa}=A_p v_a .
\]
Each \(w_{pa}\) is a sum of at most \(k\) multiples of reversed features, since each input feature has one paired output. Each of those output features has a uniformly bounded number of Gram neighbors. This implies a uniform bound \(K\) on the feature support of \(w_{pa}\). For varying \(a\) the family \((w_{pa})_a\) is Bessel with bound \(\|A_p\|^2\).

Let \(S_a\) be the at most \(k\) reversed indices obtained from the active supports of \(v_a\) for the chosen letter \(p\). Partition \(S_a\) into the connected components of its induced nonorthogonality graph. The corresponding spans are orthogonal. For each component \(J\), let \(w_{pa,J}\) be the orthogonal component of \(w_{pa}\) in that span. Then \(\sum_J\|w_{pa,J}\|^2=\|w_{pa}\|^2\). Let \(P_J\) denote the orthogonal projection onto that span. For any fixed connected set \(J\) with at most \(k\) elements write \(A_J\) for the set of \(a\) in which it appears. For \(a\in A_J\) one has \(w_{pa,J}=P_J w_{pa}\). Thus
\[
                    \sum_{a\in A_J}\|w_{pa,J}\|^2
                          \le \|A_p\|^2 \dim P_J\le k\|A_p\|^2.
\]
Let \(B_J\) be the set of \(b\) with \(P_J v_b\ne0\). By Parseval,
\(\sum_{b\in B_J}\|P_Jv_b\|^2=\dim P_J\le k\).
The absolute matrix of these contributions on the rectangle \(A_J\times B_J\) has norm at most \(k\|A_p\|\), by domination by the outer product of the two norm lists. Each \(a\) belongs to at most \(k\) of the \(A_J\)'s. Each \(b\) belongs to only boundedly many of the \(B_J\)'s, because such a \(J\) must contain at least one index pairing nontrivially with \(v_b\), and the degree bound gives only boundedly many connected sets of size \(\le k\) containing a given index. Consequently
\[
                              \big\|\,|U^*A_p U|\,\big\|\le C.
\]
For example, test the sum of rectangles against nonnegative unit vectors and apply Cauchy–Schwarz to the two lists of their restricted norms. This bound uses no numerical estimate on (PX1). It uses orthogonality of the different components of the **one** active list, which does not require a global orthogonal decomposition of the individual levels.

The positive-vector weighting and two-column construction in DMP now give (MP2) with \(B_p=R A_p R^*\). The second relation in (PX3) implies (MP3). The construction is the same at every dyadic height, including original blocks of unbounded rank.

## 5. The heated spatial lift

Use MP §§4–7 with the formal synthesis at these new features and the expanded incidence convention of Section 3. For clarity we verify the only estimates that could depend on the coefficients of (PX1).

The norm of \(Y_p\) on an incident packet pair is at most exponential in the smaller height by (PX2) and comparability. Thus in the four blocks of (MP6) each error is still a sum of short nulls with cost at most \(C(1+t)e^{C h-c t h}\) on high packets. Indeed each product uses at most two measured arrows and hence only comparable heights. The unmarked covariance completion uses only \(V,G\), unaffected by the new coefficients. Every marked output of a singleton or a uniformly short combination of slots has boundedly many feature entries, and is multiplied by genuine heat at the original input energy. The entry estimate is therefore \(C e^{C h-c t h}\). All the new exponential factors have fixed exponents independent of \(t\). Choose \(t\) sufficiently large after those constants are fixed.

For an input formal basis slot \([a,\lambda]\), assign as anchors the addresses of all its active \(r_i\) and the private identifier, as in MP. Each marked output needs only one reversed address, and for an input feature the path to that address is at most one Gram edge followed by one reversal. These are exactly the matching requirements of MP. The row correction uses polynomially many terms per comparable dyadic range of bounded support, with the above exponentially small coefficients. The subtree transfers and bounded-region transfers of MP consequently have uniform norms after heating. This proves sufficiency and PX. \(\square\)

## 6. Interpretation

For the original bounded-transition case take the individual blocks as \(P_i\). This recovers MP and one may then use the simpler absolute-matrix estimate of DMP. For a different example, suppose each centered multiplier is a finite linear combination of iterated gradient expressions expanded by the double-commutator formula, without a standalone identity term. Retain its individually projected, nonzero paths, collecting repeated specifications and including their adjoints. Under the standing finiteness requirement at each initial energy, whenever these paths have uniformly bounded rank, the fixed expansion gives the required bounded length and reuse. Coefficients are polynomials in intermediate energies. Once test 1 passes, SC and the argument of Section 2 bound all intermediate energies of each fixed-length nonzero path by \(C(1+\lambda)\), so (PX2) follows automatically. No assertion that every smooth record admits such a low-rank expansion is made here.

There are two distinct roles for coefficient size in this result. The absolute-norm estimate of Section 4 and the frame of measured coefficients cost no inverse singular values. The quantitative short relations of Section 3 and the final lift of Section 5 still use (PX2). Removing that hypothesis for arbitrary redundant expansions may require a different choice of the formal coordinates.
