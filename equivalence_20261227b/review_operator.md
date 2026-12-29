# Independent review of the rooted linear-growth obstruction

**Finding.** I found no blocking defect in [LO](line_operator.md). In particular the finite-codimension induction propagates actual subspaces on which the continued equations apply, and the final filter uses only positive waits. A single fixed small-ball test then suffices to contradict a linear liminf at **one** root. Neither bounded degree nor a uniform bound on the individual row spectra is needed in advance.

This review checks the proof from the analytic inputs (G1)–(G3) of [LCG](line_continuation_germs.md) and the single-center assumptions of [L](lead_line.md). I checked the interfaces with the projected polynomial identities of [IU §4](line_irregular_units.md), the quotient description [RQ](review_lead_line.md) and the dyadic incidence argument of [SE1](review_sheet.md). The predecessor analytic continuation theorems are used as stated. Their independent verification is a separate matter from the operator proof audited here.

## 1. The row span and its algebraic quotient

If \(|B_R(o)|\le CR\) along an unbounded sequence of radii, all balls about every vertex are finite by connectedness and monotonicity. The graph is infinite since all powers of the nonconstant smooth probe lie in the reached space. In fact the reached space reduces \(K\), is invariant under \(KA\), and injectivity of \(K\) on its orthogonal complement puts it invariant under \(A\) as well. A nonzero polynomial cannot vanish on the range of the nonconstant continuous \(f\) on a connected manifold of full-support volume.

The adjoint row identities for the unit and \(f\) give \(K E_R+A K E_R\subset E_{R+1}\), and also \(E_R\subset E_{R+1}\). Write \(d_R=\dim E_R\) and \(p_R=\dim(E_R/(E_R\cap W))\) for \(W=K E\). Since \(K E_R\subset W\) and \(K\) is injective,
\[
 d_{R+1}-d_R\ge d_R-\dim(E_R\cap K E_R)
                  \ge d_R-\dim(E_R\cap W)=p_R .
\]
The \(p_R\) are the increasing dimensions of images in the single algebraic quotient \(E/W\). For every fixed \(L\), \(d_R\ge (R-L)p_L\) for \(R>L\), so the given subsequence forces \(p_L\le C\). The union of these finite images is the quotient. Thus \(p=\dim(E/W)\le\lfloor C\rfloor\). Taking a Hilbert closure in place of this quotient would not give the needed finite list of linear conditions.

The effective interval in LCG has simple reached spectrum, and completeness of the observed band allows the chosen first positive eigenfunction. The time parameters in (LO4) are \(\alpha=\tau\omega^2>0\), \(B=\exp(\alpha h^2)>0\), with the \(h\) of LCG. The order \(m=-a\) is a fixed nonzero integer. Terminal continuation at infinity can use the inverted coordinate since \(F(z)=F(1/z)\). In particular the multiplier in every chosen terminal chart is the same \(F\).

## 2. Formal triangular action and tail independence

Fix one of the finitely many detecting rows. Choose a common high-index threshold for the identities in (G3). The contribution of finitely many exceptional low modes has a fixed lower exponent bound, independent of the particular heat vector. The large ordinary negative coefficients of \(z^{-\beta}R_i v\) are therefore given by the same triangular matrix \(D_*\) for all heat inputs. The other exponent classes and logarithms create no unseen term when multiplying by \(F\), since \(F\) has integer Laurent exponents bounded below. The heat-vector relation \(F(Kv)-(AKv)=0\) is a polynomial linear dependence in \(F\) on the original interval whenever both terms are heat vectors. IU §4 preserves it through each common finite operation list. This is the exact domain restriction needed in (LO7).

For the upper unit triangular matrix the inverse entry at excess \(a>0\) is a finite signed sum over chains of increasing indices from \(k\) to \(k+a\). There are \(2^{a-1}\) such chains and each product is bounded by \(D^a\). Both matrices act on the union of the Gaussian-decay classes, since at fixed row \(k\) the tails are bounded by sums of the form \(\sum_{a\ge0}C^a e^{-\eta(k+a)^2}\). The inverse identities survive composition by absolute convergence. A fixed shift loses at most some of the Gaussian exponent, still leaving a positive one. All these maps preserve eventual equality since output at \(k\) depends only on indices at least \(k-O(1)\).

Writing \(F(z)=z^{-m}\sum_{i\ge0} f_i z^i\), the coefficient equation \(-m+i-j=-k\) gives \(j=k-m+i\). Thus (LO6) has leading index \(k-m\) and coefficient \(f_0\), including when \(m<0\). At excess \(a\) the three factors \(D_*^{-1},R_F,D_*\) contribute a convolution with at most \(\binom{a+2}{2}\) terms and exponential coefficient bounds. This gives a uniform \(D_1^{a+1}\) as stated. Only the action on the quotient by finite support is used in the infinite-tail argument.

For a length-\(l\) word with \(j\) marked steps, evaluate at output \(n+jm\). Reading back from the output, at step \(t\) the index of its heat factor is
\[
        n+m r_{t-1}+\sum_{i=t}^l a_i .
\]
The marked step acts as \(ST\), so the heat is evaluated at the pre-shift index. In particular the excess at the current step is included. All indices exceed the high threshold for sufficiently large \(n\) at fixed \(l\), even if \(m\) is negative. Putting every excess equal to zero gives exactly (LO8). For a nonzero excess list, setting \(A_t=\sum_{i=t}^l a_i\), the additional quadratic exponent before multiplication by \(\alpha\) is at least
\[
  \sum_t\left(2(n-|m|l+c)A_t+A_t^2\right)
          \ge n\sum_t A_t
          =n\sum_i i a_i\ge n\sum_i a_i .
\]
At an index \(n\) maximizing the tail of \(|x|\), every later possible input has magnitude at most \(|x_n|\). Such nonzero indices exist arbitrarily far out for an infinite decaying sequence. An upper bound for the total relative error is therefore
\[
     \left(\frac{D_1}{|f_0|}\right)^j
                \left((1-D_1e^{-\alpha n})^{-j}-1\right)
                      =O_l(e^{-\alpha n})
\]
once \(n\) is large. The estimate uses no lower bound on \(|x_n|\) or the detecting coefficients. In a finite relation, division by the leading term with smallest \(m\mathcal A(w)\) leaves the other terms exponentially small along these indices. This works for either sign of \(m\), proving independence even modulo finite sequences.

## 3. The quantifiers in the codimension induction

If some \(h\in E\) has infinite spectral support, a **single** detecting germ has infinitely many nonzero products \(\alpha_{in}\langle\phi_n,h\rangle\), by the finite list in (G2). There is no need to continue \(h\) itself. Every nonzero finite combination of \(K^j h\), \(j\ge1\), belongs to \(W\), and retains an infinite detected tail because a nonzero polynomial vanishes on only finitely many of the distinct high eigenvalues. This proves that the initial search space is infinite dimensional and that every nonzero survivor is suitable.

For any subspace of \(W\), if all prior partial outputs stay in \(W\), the next is in \(E\) by the row identities. Its image in \(E/W\) therefore imposes at most \(p\) new linear conditions. The same argument applies after any previous intersections of constraints. One first fixes \(l_0\ge72(p+1)\) even, imposes the finitely many prefix constraints through \(l_0\) on the infinite-dimensional search space and only then chooses \(v\ne0\). The radius \(R_0\) containing \(v\) may be arbitrarily large. It is fixed before the iterative construction and does not depend on its later stage number.

The marked-count values for fixed \(l,j\) have minimum \(j(j-1)/2\) and maximum \(jl-j(j+1)/2\), with no gaps by successive adjacent exchanges. Thus \(d_0=l_0^2/4+1\). For the inductive step, with \(j=l/2\), a suffix of length \(4l\) with \(2l\) marks has count width \(4l^2\). Nine counts at separation \(l^2/4+1\) need width \(2l^2+8\le4l^2\) for \(l\ge2\). Appending shifts each prefix count by the suffix count plus the common \(4l(l/2)=2l^2\). The nine translated intervals are disjoint.

At each stage the representation of the sequence image of \(S_i\) is injective and lies in the span of a finite list of distinct-count formal words. This does not require that each such formal word be valid separately on the analytic domain. For each new suffix take **its own** subspace of \(S_i\) of codimension at most \(4lp\). Propagate the actual vectors on that subspace. Every partial output belongs to \(W\), so (LO7) applies, and the sequence image is obtained by formal application to its prefix combinations. Distinct-count independence at length \(5l\) makes each suffix map injective and the nine resulting images jointly independent. A common simultaneous restriction for all nine suffixes would have charged a different loss and is unnecessary.

Writing \(l_i=5^i l_0\), the recursion gives
\[
 \frac{d_i}{9^i}\ge d_0-4pl_0\sum_{a=0}^{i-1}(5/9)^a
                 \ge d_0-9pl_0>0 .
\]
The bounds also leave \(d_i-4p l_i>0\) at each stage. At any \(R_0+l_i\le R<R_0+l_{i+1}\), the volume-to-radius ratio is at least
\[
             \frac{(d_0-9pl_0)9^i}{R_0+5^{i+1}l_0}.
\]
This tends to infinity over **all** sufficiently large radii. The argument contradicts the single-root liminf without assuming that the originally favorable subsequence is regularly spaced. Nor is a tail estimate uniform over all word lengths required. Each application of the independence lemma is at one finite length.

## 4. From individual finite spectra to fixed extreme shifts

Having shown that every member of \(E\) has finite spectral support, take any vector in one reached eigenspace. Density of \(E\) implies that some member of \(E\) has exactly that projection, because the projected space is finite dimensional. Interpolate its projector by a polynomial on its own finite spectral support. Since \(K E\subset E\), the projection itself belongs to \(E\). This works for each vector, with no common degree bound yet. Consequently \(E\) is the algebraic sum of the reached eigenspaces and \(K E=E\), since each scalar multiplier is positive. The inclusion \(A E\subset E\) now follows from \(AK E\subset E\).

At this point the argument correctly switches from eventual sequence classes to **actual** Laurent coefficients. At the largest high occupied spectral index \(N\) of a finite spectral vector, some germ has nonzero coefficient at \(z^{-N}\), and all germs have no more negative coefficient. This uses the unit diagonal of (G3) and the common fixed list in (G2). The finite lower modes contribute only to a bounded range of pole indices. The product by the common \(F\) has leading coefficient \(f_0\) times the detected one at index \(N+m\), once this index is above those fixed exceptions. The full heat-domain identity is valid since \(A\phi_N\) is now a finite spectral sum. A higher output index would be detected by one of the other germs, which is impossible. This proves (LO9) without treating a finite-support sequence as nonzero in the earlier quotient.

For \(m<0\), the coefficient between \(N\) and \(N+m\) would be nonzero by (LO9), but the reverse coefficient would vanish by (LO9) at \(N+m\). Taking \(N\) sufficiently large ensures both uses are above threshold. Thus \(m\ge1\), as zero order was already excluded. Self-adjointness bounds every shift between high indices in both directions. The outputs from the finitely many exceptional input indices have a common finite upper bound by \(AE\subset E\).

## 5. Extreme-pair filters and the final single-scale test

For consecutive high changes \(d,e\), the two logarithms satisfy
\[
 \log z_i=-\alpha(2d(n+c)+d^2),\qquad
 \log z_{i+1}=-\alpha(2e(n+d+c)+e^2).
\]
Hence \(e\log z_i-d\log z_{i+1}=\alpha de(d+e)\), with the sign used in (LO10). On an actual constant extreme shift \(\delta=\pm m\) the logarithm of the candidate ratio \(X^e/Y^d\) has slope \(-2\alpha\delta(e-d)\) in the initial index. For \(e\ne d\) only one exceptional index is possible for that candidate. For \(e=d=t\ne0\) the ratio equals \(\exp(2\alpha t m^2)\), different from the forbidden \(\exp(2\alpha t^3)\) when \(|t|<m\). Zero shifts are removed by the two unit factors, and the denominators can be cleared by a fixed power since every heat multiplier is positive. The resulting polynomial and its degree cap \(h\) are independent of the tested word length \(l\).

The polynomial in all ratios has degree at most \(2h\) in any one variable. For a monomial with exponents \(c_i\), moving those factors past the corresponding multiplications leaves \(2h+1-c_1\ge1\) heat steps before the first multiplication and \(2h+1-c_i+c_{i-1}\ge1\) before the \(i\)-th one. There can be \(c_l\ge0\) steps after the final multiplication. Thus each path is an actual word in \(K,AK\) with the same total heat count. The \(l\) additional steps give total cost \((2h+2)l\). All prescribed weighted counts from 0 to \(l^2\) occur by distributing \(l\) integers in \([0,l]\) with the given sum.

For output greater than \(J+ml\), any path that had an input below \(N_0\) would reach at most \(J\) on leaving the last such input. Its remaining high changes of size at most \(m\) cannot reach the tested output. This is an output-side exclusion, valid before filtering and for every starting row. On a surviving extreme path the additional Gaussian exponent expands as
\[
   \sum_i a_i(n+c+i\delta)^2
     =l(n+c)^2+2\delta(n+c)\sum_i i a_i
                              +m^2\sum_i i^2 a_i .
\]
The last term is the same for both signs and all initial indices, permitting the indicated scalar normalization. At output \(n+ml\) with \(n>J\) occupied, the upward coefficient is nonzero by (LO9), high Gaussian positivity and the nonvanishing filter. The only other possible starting index is \(n+2ml\). Upward bases are strictly below one and pairwise distinct. Downward bases are strictly above one and pairwise distinct. A dependence among \(D\) selected output rows would give a dependence on at most \(2D\) distinct exponentials tested at \(0,\ldots,l^2\). If \(2D\le l^2+1\), Vandermonde inversion annihilates every individual coefficient, including the nonzero upward one for each row. This proves (LO12) simultaneously at all sites even if some downward terms are missing.

Now fix \(l\) so that the quadratic number of tested directions exceeds \(48C(2h+2)l\). All site rows with the stated small ball then have uniformly bounded energy counts, including at most \(J+1\) low energies. A polynomial with degree at most that count minus one extracts the unit because every row has constant coefficient one. The extraction polynomial may depend on the site, but the radius \(T\) is fixed. On any nonzero finite subspace \(D\), \(KD\) cannot be invariant under \(A\). Otherwise the finite-dimensional restriction would have an eigenvector, impossible for multiplication by a first eigenfunction with null level sets. The null-level assertion also follows directly on the effective analytic interval. This gives \(\dim W_k(1)\ge k+1\) by induction.

For clarity, SE1's constants are compatible with the liminf hypothesis. On a geodesic ray the first \(\lfloor R/2\rfloor\) tested centers have total \(s_0\)-ball size at most \((2s_0+1)CR\), since each vertex can enter only that many by its depth. At most \(R/16\) centers fail the fixed volume test. For each dyadic \(8(T+1)\le s\le R/32\), an unusable depth interval of length \(s\) has at least \(s/2\) bad middle indices. Thus at least \(\lfloor R/(4s)\rfloor-R/(8s)\ge R/(16s)\) full parents have both children usable. Each child span contains \(W_{s/4-T}(1)\), of dimension at least \(s/8\). On taking the disjoint union of two children their cardinality-minus-rank defects add with an additional common intersection dimension. Each dyadic scale contributes at least \(R/128\) in this nested count, eventually contradicting \(|B_R(o)|\le CR\). This step requires no control of volumes at arbitrary moving centers beyond the one fixed test.

The full proof therefore excludes finite rooted linear liminf under the stated analytic inputs and fixed-time comparison hypotheses. The argument implies no specific superlinear power law in the remaining finite-spectrum case. I have not inferred a sharp higher-dimensional threshold or a statement about finite-order comparisons from LO.
