# Check of MP, the bounded-rank packet criterion

**Conclusion.** I find both directions of [MP](lead_packets.md) valid under the stated SG assumptions and the cited SC, SG and US inputs. Its conclusion concerns existence at some finite separated dimension with a freely chosen high-rank time list. The proof gives sufficiently late times. Neither a prescribed early interval nor a sharp dimensional bound follows here.

## 1. Selectors and covariance

For a nonempty dyadic packet starting after a boundary at scale \(2^j\), its energies are no larger than \((5/2)2^j\) and their \(1+\lambda\) are comparable to \(h_P\). Empty packets do not merge successive nonempty ones. A boundary interval has length \(2^j/4\), and at most \(O(2^{Cj})\) energies can meet it by the smooth Weyl upper bound. Taking the midpoint of the largest gap, with the endpoints included in the gap search, gives the stated exterior separation. The same argument works at the first boundary. A smooth plateau with transitions within those gaps has polynomial derivative bounds in energy at each fixed order. Composing with \(-s^{-1}\log z\) and multiplying by \(z^{-2}\) costs \(e^{O(h_P)}\) at those orders since the nonzero support stops at energy \(O(h_P)\). An inserted energy factor works as well. The local signed interpolation and sandwich therefore have uniform propagation and the required exponential norm. SC compares the heights along any nonzero transition. A fixed ratio of heights covers only boundedly many dyadic scales, even with missing packets.

The order of the marked selector in (MP4) is essential. With \(D_p^{\rm obs}\) denoting the actual diagonal letter, the synthesis of its left side is
\[
 \Pi_P J^* D_p^{\rm obs} S_Q e_x=\Pi_P A_p\Pi_Q w_x .
\]
This agrees with the indicated right side because \(Q\) selects the source. The squared coefficient costs are summable by bounded support degree for \(S_Q\), the square sums of the compressed rows and Parseval applied separately to every reversed feature. The latter costs at most a polynomial for the whole output packet. In particular the argument makes no lower estimate on a nonzero singular value. The same argument using the energy selector in the unmarked equation yields the two-leg commutator after antisymmetrizing. Contracting the marked tensor with \(V_Q^*u\) in its second leg gives \(Y_{p,P}u\). Replacing the first leg of the provisional covariance by the output selector and using \(S_P D_p^{\rm obs}Ju=J\Pi_P A_pu\) gives \(R_P A_pu\). This checks both congruences independently of any assertion that the marks preserve the reached range.

For one matched pair put \(a=q_{xP}\) and \(b=q_{xQ}\). The two color columns have total ordinary covariance \((aa^*+bb^*)/m\) and total marked covariance \(d_p(x)(ab^*+ba^*)\). Singletons and the diagonal color restore exactly the omitted diagonal terms. Convex reduction takes place in the finite coefficient spaces with the marks carried jointly as extra variables. The square-sum bound controls the total mass. Splitting the reduced weights preserves all second moments and the polynomial count. In particular no equality of full uncompressed cross-packet Gram matrices is required.

## 2. Completion and tensor symmetry

Writing \(B\) for the frame-slot columns, the proposed block covariance is exactly the sum of \(G/2\) and \(\tau_P^2(I-BH)(I-BH)^*\) after synthesis by \([B,I]\). Its rescaled off-diagonal row sums are \(O(\tau_P\operatorname{poly}(h_P))\). The same estimate with \(\tau_P^2\) controls the first diagonal block's perturbation. Thus the stated singleton reserve is valid. The reserve contributes zero to each marked covariance. The extra covariance is killed by \(V\) on the left and \(V^*\) on the right. This verifies \(G'V^*=R\) exactly, including for mixed frame rows.

In a pure energy pair the heat divided difference is bounded by \(t e^{-t\min(\lambda,\nu)}\). Splitting a null by its separate energies is legitimate by orthogonality of the physical eigenspaces. The formal commutator gives \(D_tR-RT\) after contraction by \(V^*\), so the commutator with \(W\) has certificates entirely in its left leg. Consequently the displayed identity for \(D_tWW^*-WW^*D_t\) uses \(W\) only on unrestricted legs. The three marked block identities reduce respectively to
\[
 R T A_q R^*,\qquad R A_p T R^*,\qquad R A_p T A_q R^* .
\]
Transposition exchanges the first two with the exchanged letter, and the last with its swapped-letter counterpart. The heat remains between the two letters in the last product. A bounded number of incident steps only changes the constants in the height comparison, giving (MP7).

## 3. Sparse transport and limits

With \(P_0=I_0 F\) and \(K=T_0-T_0^*\), the error of the sandwich is
\[
 K-P_0 K P_0^*=(I-P_0)K+P_0K(I-P_0)^* .
\]
Each exposed column of \(I-P_0\) is a short exact null. The sandwich is \(I_0(FZ^*-ZF^*)I_0^*\), and (MP6) gives the other short nulls. The per-height sizes are polynomial before the heat and certificate estimates. Skew symmetrization uses a factor \(1/2\). This proves the needed decomposition with controlled total costs, without any inverse frame estimates.

A right singleton for an unmarked target has all its anchors in the source list. A marked target needs just one feature anchor, matched by a reversal or by a Gram edge followed by a reversal. For this many-anchor version of SG, fix the matching and one source orientation. At the corresponding right copy the free coordinates include the source's free coordinates and any unmatched source anchors. Their extra weight factors cost at most \(e^{O(\sqrt h)}\) in reciprocal size. In the free grid every descendant of \(y\) at tree depth increment \(k\) has \(\ell^1\) norm \(\|y\|_1+k\) and lies within distance \(k\) of \(y\). Summing the resulting polynomial times \(e^{-k}\) proves the subtree estimate uniformly. After collection, set spare coordinates to the target anchor list and use the target orientation there. A single edge reaches this disjoint coincidence from the last source copy. The localized null placements already have disjoint coincidences. All remaining finite paths cost only \(e^{O(\sqrt h)}\) times polynomial congestion. The heat estimate absorbs those factors at sufficiently large fixed \(t\). Mirroring the pair solutions and averaging on the diagonal preserves both marginals. Exponential unit decay follows because only finitely many original rows meet the initial packet and all their unbounded coordinates are free. These checks supply precisely the two signed equations and unit estimate of US.

For finite tests each padded zero slot is removable by a singleton null or by projecting out its coordinate. Support bounds on the slots and on the relations are finite unions of closed alternatives in each fixed patch. Thus product compactness applies with common integer bounds. This last point does not imply a finite universal cutoff.
