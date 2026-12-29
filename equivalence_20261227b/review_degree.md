# Independent review of all-length bounded-degree realization

27 December 2026. Reviewed [the sparse propagation lemma](degree_sparse.md) and [the bounded-degree theorem](degree.md), including the finite-family extension, the union-support bound and the complete cutoff. I found **no blocking defect** in these arguments. This verdict covers a countably atomic probability model with one factor per observed instant and positive waits. It gives no separated Euclidean upper bound. The graph is allowed to have exponential growth. No common hidden semigroup action across different prescribed times follows.

## 1. Dense matrices and the dictionary

The main apparent risk is an exponential proliferation of seeds at each new block, compounded over successive blocks. Formula (D6) avoids this. A block finishes on raw coordinate singletons, so its output is a sum of scalar multiples of full-block images of **raw vectors**. These images, independently of the block's original seed, are exactly the permitted additional starts. The scalar at a singleton is a component of a seed of norm at most one. The normalized letters are contractions, even if the unscaled matrix entries are dense.

In detail, with \(L_k=1+\lceil\log R\rceil+k\) and \(L_0\ge32\),
\[
    L_k/32\le a_k\le L_k/16,\qquad
    |L_l-L_k|\le 2a_k\le L_k/8
\]
for a block starting at \(k\) and ending at \(l\). Thus the possible starts of both the current and preceding block have \(L\) bounded by \((8/7)^2 L_l\). The count of raw indices, seeds, partition pieces, choices of initial layer and all sequences of letters for the two blocks is a product of a fixed number of factors of size \(\exp(O(L_l))\). One branching constant \(B\ge\exp(32C)\) suffices for raw dimensions at most \(e^{C L_k}\). A new letter applied to a listed vector needs at most \(B\) children. For a finite family of heat steps this common branching is unchanged after including the additional letters in the list count.

The decomposition staying in the final layer is also valid. Append identities until the current block finishes. At this point the full-block image of a starting raw vector may still be dense. Append another complete block of identities while subdividing that image. Its leaves are actual raw vectors of the final layer. Each stage has fixed branching, and the total depth is \(O(L_l)\). This checks the second use of the dictionary in transpose correction.

The frame completion uses two distinct coordinate conventions. The budget before multiplication by the sine multiplier \(V\) charges a row \(a'_k v^*\) of the actual \(Q\) by \((a'_k/\sin\theta_k)^2 vv^*\). The fixed lower bound \(\sin\vartheta>0\) suffices. The designated positive and negative tuple rows cancel in every weighted Gram matrix. The discrepancy rows spend at most \(2m\delta/(8m)\) in each layer. After the dictionary charge the off-diagonal entries of the remaining Gram have absolute row sums at most \(\delta/8\), using the norm bound divided by \(1+\dim H_k\). The pair rows and positive diagonal fill therefore work exactly. They use directions already included at the seed stage. No division by a tiny amplitude of a filling row occurs.

## 2. Symmetric routing

With \(F=[Q,D_1Q,\ldots,D_mQ,J]\), \(L=[I,A_1,\ldots,A_m,E]\), and \(G=QT L\), the constraint \(F^*G=L^*TL\) is exact. A row of \(G\) transposed contains \(A_p T q_i\), in that order, together with \(Tq_i,E^*Tq_i\). Thus (D8) uses exactly the letters included in the dictionary. Last-slot requests vanish beyond the first two layers. Ordinary vectors supported on a fixed layer interval separate into a bounded number of components, so the directed outdegree is bounded outside the separately treated head terms.

The multiplicities in (D10) can absorb arbitrarily large finite indegrees. The total initial weight of length-\(j\) directed paths ending at a type of level \(k\) is bounded by
\[
      e^{(C+A)L_k}(1+2K_0j)
                          \big(D e^{(C+A)K_0}\big)^j .
\]
The resolvent series therefore converges entrywise for a fixed denominator larger than the base. Taking ceilings costs at most a factor two. This iteration uses the type graph before replication, so \(A\) can be chosen after bounding the number of later routing requests.

For a term with \(M_i\) source copies, the normalized coefficient is \(t_{ij}\sqrt{M_j/M_i}\), not its reciprocal. In (D11) the \(l\)-th source receives \(l c-(l-1)c=c\) times the common target copy row. Every paired contribution to a target from the transpose cancels since the source rows are identical. The last target alone receives the excess \(M_i cF_{a_1}\). The new demand has the negative of that sign. This argument by addition still works for a repeated target or an entry on the diagonal of \(X\), because the symmetric contribution is always \(X+X^*\). The number of residual demands is bounded by the type-level term count.

There are two relevant counts during residual routing. The number of separate descendants of one demand is bounded by a fixed branching constant raised to \(O(L_k)\). Both trees advance alternately. When only one tree has unfinished branches, the other repeats a terminal row, costing at most another step per continuing split. Neither tree broadens the layer interval. The total number of requested fresh copies in a fixed neighborhood is bounded by \(e^{C_2 L_k}\) with \(C_2\) independent of \(A\). In contrast, rescaling the coefficients by actual copy amplitudes can cost \(e^{C_A L_k}\) per step. It is the **count**, independent of \(A\), that determines how large \(A\) must be. The resulting magnitude \(e^{C_A L_k^2}e^{-sR2^k}\) is harmless. A finite change of layer index in the attenuation exponent preserves uniform smallness by \(\sup_k L_k^2/(R2^{\max(0,k-K_1)})\to0\).

For the final symmetry equation, the raw tuple basis need not be orthonormal. If \(R_0\) maps a standard orthonormal basis to the vectors \(r_\alpha\), it is bounded with bounded inverse by the fixed tuple basis and direct sums. In these coordinates \(F^*Z=R_0 D R_0^*\) with \(D_{\alpha\beta}=\sum_{a\in\alpha}\gamma_a z_{a\beta}\). Thus symmetry gives exactly (D13), with no dual Gram factors. The alternating path solves the signed row and column totals. Padding shorter lists requires at most the total number of previous terminal occurrences. A last-slot head type has just one designated copy, so a star implements the same equations with polynomial degree in the initial layers. Diagonal requests use \(z_{a\alpha}/\gamma_a\) once. These operations do not require an unbounded number of incident edges at a single ordinary copy.

## 3. Conditional labels and head positivity

The order of choices works. The heat minimum and summability determine \(\epsilon\) independently of \(R\). The strict \(r>1/t\) margin implies that a finite convex hull of the chosen conditional means can include \(t^{-1}\mathcal C\) and \((1+2\delta)\mathcal C\). The angle, second head amplitude \(b\) and mass deficit \(1-d_0\) can be chosen arbitrarily small before fixing the dictionary and before increasing \(R\). Thus even very large constants in the sparse solver are fixed independently of the final cutoff. The exponent in the truncation threshold is chosen after these constants.

The cubature deliberately imposes no uniform bound on the original smooth head basis. The estimate
\[
       \mathbb E\big(\|\psi\|\mathbf1_{\|\psi\|>L}\big)
                        \le \operatorname{Tr}(\mathcal P)/L
\]
controls each projection and each low-product cross term because all low suprema and dimensions are polynomial in \(R\). It need not bound the lost second moment \(B\) by a small number. The exact covariance deficit after the truncated contribution is
\[
     I-t(\mathcal P-B-G_0)-\sigma^2G
        =tB+t(I-\mathcal P)+tG_0+\sigma^2(I-G).
\]
The first summand can be of order one. Splitting each discarded positive rank-one matrix using \(f(y)/t\) in the conditional polytope supplies \(tB\) and all weighted matrices \(B_p\) simultaneously. This explains the stronger margin \(r>1/t\). The other terms leave at least \(\sigma^2 I/2\), enough for the positive and negative parts of all small weighted errors, independently of the discarded second moment.

For the triple calculation, \(T_{pi}=V_pV_i-\delta_{pi}\) is centered and orthonormal on the unordered pairs used. Diagonal pairs use the fourth moment two and occur only for observed modes. The symmetry of \(c_{pi}\) when both indices are observed makes the duplicate removal exact. The concatenated correction norm before clipping errors is bounded by the square root of the left side of (D19). Terms containing a single \(F\) in the weighted covariance vanish by centering or orthogonality to \(V_p\). The term with \(V_p F F^{\mathsf T}\) vanishes by simultaneous sign reversal. The term with \(f_p F F^{\mathsf T}\) vanishes by independence and centering. The remaining correction \(C_1\) is conditionally centered and its positive matrices sum to at most \(I\). Thus the head labels have polynomial norm at every outcome. The conditional probabilities can have a common floor for the chosen \(R\), because varying convex coefficients change only label values.

## 4. Spatial lift, positivity and cutoff

A word vertex in the auxiliary graph belongs to at most two copies of the base graph. The prescribed geometric weights are summable since \(D\rho=\xi^2<1\). The tree and off-tree operator norms for the off-diagonal part are bounded by \(2\xi\) and \(\xi\), respectively. Holding at least \(4\xi\) ensures positivity. The upper form bound \(9\xi\) on the codimension-one subspace vanishing at the root implies the same bound perpendicular to constants, by the two-dimensional span argument in the text. The lift \(B\) uses the actual conditional masses of both cells above a word. Its allowed counting entries are bounded below by a negative power of \(R\), including all pairs carrying an \(S\) entry. Therefore the high term in (D23) is bounded by \(R^C e^{-sR/2}\) uniformly over outcomes. The low approximation error uses only the original positive heat minimum at the two cubature points. This proves strict entrywise stochastic positivity on the allowed support, despite possible negative coefficients of \(S\).

The two mixed transfers use opposite normalization factors. Low input produces the high coefficient \(\sqrt{\pi_{(h,o)}}d_h^{-1/2}Jc_{pi}=\sqrt{\nu_h}Jc_{pi}\). High input produces the low coefficient \(d_h^{-1}\langle h_{pi},v\rangle\) at the head and zero elsewhere in the fiber. Its average is precisely the required constant because the head has conditional mass \(d_h\). These checks use both \(S J=QTE\) and \(Q^*J=E\). Squaring the half-step preserves the desired identities and excludes the entire hidden spectrum above the closed cutoff by the strict absolute norm bound. The final graph gives length \(a\) to the nonloop edges of the squared support.

For a finite list of prescribed times the extra normalized letters preserve the finite-branching estimates and the common frame. The finite-family and infinite-family conclusions have different quantifiers. If a reached product has infinite spectral support, the minimum possible maximum union-ball size at radius one is at least the number of distinct steps, by the interpolation argument. This is consistent with the freely varying bound in the finite-family construction.

## 5. Verification scope

I ran the author's [integer routing test](degree_checks.py). It passed all three residual checks on 16,193 copies. I also checked 4,500 rational terminal-row equations in 300 small instances with unequal positive amplitudes, a nonorthogonal tuple basis \((1,0,0),(1,3/7,0),(0,0,1)\), zero padding, diagonal requests and a single last-slot head star. These verified the signs, row scaling and symmetry of the terminal solve. Neither finite calculation verifies the infinite graph or the conditional cubature. Those parts were checked analytically above.
