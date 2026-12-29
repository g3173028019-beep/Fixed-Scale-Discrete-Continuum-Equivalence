# Exact finite interpolation below the free fifth-matrix threshold

The record constructed in [UG](five_critical_smooth.md) can be matched on **every finite list exactly** by finite lines whose complementary top is no larger than the observed second multiplier. Each probe is bounded on its own line and the family has a common absolute moment bound of order strictly greater than five. A single bounded-probe line for every list is impossible by [UB](five_critical_blocks.md). The same record has an exact unbounded-probe comparison on one line. The fourth data can be those of a generic smooth source in dimension four.

This concerns the specified abstract fifth record of UG. Its high matrix was chosen in UB and is not that of the smooth source. The free prescription result [PS5](lead_spectral.md) concerns a different quantifier.

## 1. Statement

**Theorem UF.** The constants of the calibration lemma in UG may be chosen so that its record, including the selected fifth form, has the following property. For every \(M\ge1\) a finite reversible positive semidefinite stochastic step on a line realizes the exact unit, normalized eigenprobe at \(b\), cubic, every fourth middle wait \(1\le i\le M\), and every reduced fifth pair of middle waits \(1\le i,j\le M\). Its spectrum off the designated band is at most \(\lambda\). The spacing, finite jump bound, positive lower bound on nonzero probabilities and a bound on every fixed absolute probe moment of order \(q<2s\) are common over all \(M\). One has \(2s>5\). In the strict interval of UG, \(\lambda<S_{5/2}(b)\).

Moreover the infimum common complementary upper bound for exact matching on each finite list, or for arbitrary approximation on each finite list, is exactly \(\lambda\), attained for the exact finite problem. To see necessity remove the unit and cubic terms from the fourth moments (G1). For any positive semidefinite competitor of complementary top \(\theta\), each residual moment at \(n+1\) is at most \(\theta\) times the one at \(n\), for \(n\ge1\). This inequality passes under approximation. Their smooth ratios tend to \(\lambda\) since \(d>0\), and all other occupied residual multipliers are strictly smaller. The upper bound is proved below.

## 2. Reserve two small slots in the infinite model

Work with the notation of UG. We will preserve its precise record. In the construction of UB, add two auxiliary high slots 3 and 4 at each cell to the existing slots 0, 1 and 2. Enumerate all unordered pairs \(i\le j\) of positive high indices, assigning each to a distinct level \(k\ge1\). Give the two slots there half-step multipliers \(\sqrt{t_i},\sqrt{t_j}\). In the isometry \(J\) of UB copy their inputs into those slots with identical positive weight
\[
                         w_k=\epsilon_0\delta r^{-(1+\alpha)k},
\]
where \(\delta=d/V>0\) is the amplitude parameter in (G2), and a common \(\epsilon_0>0\) is sufficiently small. Use both slots even on a diagonal pair. The sum of all new squared weights is below \(1/4\) for small \(\epsilon_0\). Recompute the diagonal \(D\) for slot 0, with \(D^2\) now filling all remaining budgets. Every entry is at least \(1/\sqrt2\), so \(Dc\) still has infinite spectral support. The Jacobi change of basis in this slot is recomputed with \(Dc\) as seed. The estimates (B1) and Section 1.3 of UG hold with larger fixed constants. Reduce \(c_*,t_*\) in the calibration lemma if necessary to give \(\|\gamma_k\|\le1/4\) and a strict entrywise margin for the five slots and norm perturbations of their half-step actions. All these choices are independent of \(M\).

Keep the new slots' rows and columns of \(T_k\) zero initially. Use the same five-vector version of (U4) with five independent auxiliary signs. This leaves (G1) and all fifth data unchanged. Indeed the only nonzero conditional fifth interactions in the high space are those between slots 1 and 2 of UB. No change of basis on slot 0 can affect those. All other low and mixed entries are determined by the unchanged mean, covariance and square projections. In particular the nonlocalizable fifth form persists.

## 3. A finite cap preserving the eigenvalue and the upper spectral bound

First truncate the **unsquared**, unscaled birth-and-death motion \(B_0\) of UC to \(0\le k\le L\) with \(L\ge2\). Keep all rows except the last. At \(L\) move to \(L-1\) with probability
\[
                           p_e=p(1-\rho r)
\]
and otherwise hold. For \(C_0\) use the unchanged interior rows and set its last row equal to this new \(B_0\) row. The common reversible level masses, before normalization, are the original \(\pi_k=(1-\rho)\rho^k\) for \(k<L\) and
\[
                 \pi_L^{\rm raw}=\pi_L\,p(1-a^{-L})/p_e
\]
at the endpoint. Write \(W_L\) for their sum, which tends to 1. All interior entries and holding probabilities have their original nonnegativity. The exact sign eigenvalue survives since
\[
                   1-p_e+p_e/r=p(r^{-1}+\rho r)=b_0 .
\]
In this section all unsubscripted parameters \(a=r^2,p,\rho,b_0\) are as in FT and UC.

The complementary norm of the capped \(B_0\) does not exceed \(H_s(b_0)\). Use the gradient argument of [FT, Section 6](five_tails.md) on the finite edge interval. The matrix on differences has nonnegative entries, including last diagonal
\[
                     1-p_e-\rho p(1-a^{-L})>0 .
\]
On the vector of differences of \(a^k\), all ratios are unchanged except at the last edge, where the ratio is at most the infinite one. Indeed the new endpoint value of \(B_0(a^\bullet)\) is
\[
           a^L[1-p_e(1-1/a)] < H_s(b_0)a^L
\]
since \(p_e>p(1-\rho a)\) and \(1-p(1-\rho a)(1-1/a)=H_s(b_0)\). The old endpoint value was larger by the additional positive constant term in FT. The finite weighted Schur estimate and the gradient intertwining give the norm claim.

As \(C_0\le B_0\) in quadratic form on this finite interval, its upper bound off \(r^k\) follows by the same codimension-one argument as in FT. Its negative spectrum stays above \(-2p\sqrt\rho\), since the changed off-diagonal in counting coordinates is at most \(\sqrt{\rho p\,p_e}\le p\sqrt\rho\) and the diagonal is nonnegative. Thus the absolute bound outside \(b_0\) is at most \(H_s(b_0)\).

Pass to \(B_1,C_1\) by the same holding and scaling as in UC, then to \(\widetilde C\) by (G2) with the original constants and amplitudes \(u_k\) restricted to the interval. The eigenvalue equation \(\widetilde C u=\beta u\) is unchanged. The bound \(\|\widetilde C|_{u^\perp}\|\le\zeta\) persists for all large \(L\). Indeed the strict estimate of UG uses the normalized vector \(r^k/\|r^k\|_2\) in its sign channel and the unit vector 1 in the other channel. The norms in that estimate converge to their infinite versions by geometric domination, since the new endpoint mass is at most a fixed multiple of \(\pi_L\). The same argument for \(D_0 1-u\) uses no normalization of \(u\) on vectors perpendicular to \(u\). We may choose \(d_*\) with strict slack from the start. The capped auxiliary channels \(qB_1,q\widetilde C\) still have norms at most \(q<\zeta\). Compress the five-slot high counting action to these levels. It has the previous norm bound. The symmetric mean entries on the last bond and the last holding probability are uniformly positive, so the entry quotient argument in UG persists with one fixed margin upon choosing \(t_*\) sufficiently small.

Use the original \(u_k,\gamma_k\) there. For \(G=u_k Y\) let \(\sigma_L=\|G\|_2\) in the normalized finite masses. Then \(\sigma_L\to1\). In the conditional choice of \(X\) in UG replace \(m\) by \(m\sigma_L\). All strict margins persist at large \(L\). The normalized \(g=G/\sigma_L\) now satisfies the eigen-equation and has cubic exactly \(m\), since \(\mathbb E G^3=m\sigma_L \mathbb E G^2=m\sigma_L^3\).

For each fixed list of waits, all unadjusted moments through five converge to those of the infinite model as \(L\to\infty\). Indeed on any fixed initial set of cells the entries and conditional laws converge. At a stationary initial level \(k\) all probe values at a fixed number of half steps are bounded by \(C r^k\) uniformly in \(L\). The stationary masses are bounded by \(C'\rho^k\), so even fifth products are controlled by a summable geometric series since \(2s>5\). This also gives a uniform bound on every absolute moment below \(2s\).

## 4. Exact fourth corrections on the reserved Jacobi channel

Write \(P=Q^2\) for the finite step, and \(J_0\) for the slot-0 half-step Jacobi matrix, tridiagonal in counting coordinates. Its first \(M\) off-diagonals are nonzero for \(L>M\), because the original \(Dc\) had infinite support. Choose positive signs. The slot-0 coefficient of \(G^2\) is exactly \(\|Dc\|\mathbf1_0/\sqrt{W_L}\), by the untouched projection equations at level zero and zero coefficients elsewhere. The alteration of the conditional cubic does not change any high coefficient of the square.

Vary the first \(M\) bonds of \(J_0\) symmetrically. For \(1\le i\le M\), the unnormalized fourth entry has the form
\[
                 R_i+\frac{\|Dc\|^2}{W_L}\,(J_0^{2i})_{00},
\]
where \(R_i\) is independent of those bonds. Its value before adjustment tends to the desired entry of (G1), and the target for the unnormalized probe is that entry times \(\sigma_L^4\). The map of the first \(M\) bonds to the first \(M\) even return moments is independent of the remote cap and has triangular derivative with nonzero diagonal. The only closed walk from zero using bond \(i\) in \(2i\) steps goes straight out and back, contributing the product of the squares of the first \(i\) bonds. This is the exact tuning argument of [F5e](review_escape.md). By the finite-dimensional inverse function theorem, for each fixed \(M\) and large \(L\) one can adjust the bonds by quantities tending to zero so that all the required fourth moments hold exactly.

Fix one common bound on the bond changes. Their operator-norm cost is at most twice the maximum change and the induced entry quotient changes are bounded by a fixed multiple of it. Thus they preserve the uniform probability floor, the band and the strict high spectral margin. No positivity of \(J_0\) itself is required before squaring. The fifth data after these adjustments still converge to the targets for fixed \(M\) by the same finite propagation and geometric domination. In fact the initial high slot 0 has no conditional \(T_k\) interactions with the other slots.

## 5. Exact fifth corrections

For the finitely many pairs \(1\le i\le j\le M\) use the two reserved slots at their assigned levels \(k<L\). Change the two off-diagonal entries \(34,43\) of the corresponding \(T_k\) to the same real number \(\mu_{ij}\). By (U5) and the conditional identities in UG, none of the mean, cubic, fourth or spectral equations changes. In particular the change of the auxiliary labels does not change the square coefficients in their counting channels. Mixed moments with \(1,W,Y,U\) from UG are unchanged, since they use only \(\mathbb E(Z\mid Y,W,H)\), and the high-high fifth tensor is altered precisely in the indicated entries.

The change in the reduced fifth entry of the normalized probe at waits \(a,b'\) is the sum over these pairs of
\[
         \frac{u_k w_k^2 c_i c_j}{W_L\sigma_L^5}
                \,\mu_{ij}
               \left(t_i^a t_j^{b'}+t_j^a t_i^{b'}\right).
\]
For \(i=j\) the same formula uses two distinct slots at equal multiplier and retains the factor two. Each scalar coefficient has a nonzero limit for the fixed finite set of pairs, since \(u_k,w_k>0\) and the \(c_i\)'s are nonzero. The displayed symmetric tensors on the square \(1\le a,b'\le M\) form a basis by Vandermonde inversion. The fifth discrepancies tend to zero, so the required \(\mu_{ij}\)'s tend to zero for this fixed \(M\). In particular they fit the common covariance margin for large enough \(L\). The initial block of \(T_k\) and its new \(2\times2\) block act on disjoint slots, so the norm is the larger of the two norms.

Choose such an \(L\) for each \(M\). The number of conditional outcomes per level is fixed, and the final squared step moves at most two levels. The probability floor and moment estimates are uniform. This proves UF. \(\square\)

Uniform bounds in \(L^{5+\epsilon}\) ensure passage to an exact limiting line law by compactness. This example shows why that passage alone cannot give an exact **bounded** comparison, even with the full compact fourth record of a generic smooth source and a strict upper bound \(\lambda<S_{5/2}(b)\). The signed fifth matrix specific to that smooth source still has to be used to decide its own problem.

## 6. Noncompact high matrices and prescribed essential spectrum

The high matrix in UB was conveniently taken compact. The failure of polynomial range approximation persists if one requires every high-high entry to be nonzero and prescribes any nonempty compact subset \(E\subset\mathbb R\) as the essential spectrum of the signed compression. In particular the high matrix can be noncompact with interval essential spectrum. The exact finite interpolation above still holds.

Use the slot-0 orthogonal transformation \(O_0\) and diagonal remaining budget \(D\) **after** adding the reserved slots. Choose a bounded real sequence \(\eta_k\) whose set of subsequential limits is \(E\) and with \(|\eta_k|\le u_k/8\). This is possible by starting the prescribed tail sufficiently late, since \(u_k\to\infty\). In addition to the prescribed entries of \(T_k\), give its \(00\) entry the value \(\eta_k/u_k\). All three parts, on slot 0, the pair 1–2, and the pair 3–4, are disjoint blocks. The same uniform covariance bound holds. The only addition to the high-high compression is
\[
                        B_0'=D O_0^*\operatorname{diag}(\eta_k)O_0 D .
\]
Indeed the multiplier in counting coordinates is \(u_k(T_k)_{00}=\eta_k\). This contribution is bounded on the whole high space, and its identification on propagated pairs follows by ordinary \(\ell^2\) summation. Every high-high coordinate can be made nonzero by choosing \(\eta_0\) outside a countable set in its allowed interval. Varying it gives a rank-one coefficient with no zero entry, since the first row of \(O_0\) is the normalized \(Dc\) and \(D,c\) have no zero entries.

We have \(D-I\) compact. Indeed the squared budget of any even target outside slot 0 tends to zero with its block start, and each fixed block is finite. For the odd input indices the summable bound \(\sum_k r^{-2\alpha k}\) controls all their budgets jointly, and the further reserved slots have summable squared weights as well. Thus \(B_0'\) differs by a compact operator from a unitary conjugate of the diagonal sequence. The original UB compression was compact, and the additional low rows and columns have finite rank. The stated essential spectrum follows by invariance under compact perturbations. This concerns the essential spectrum as a set, without a claim about its spectral type or multiplicities.

The added matrix by itself enjoys the polynomial range property in UC1. In fact \(O_0 D\delta_i\) is an eigenvector of the band-two operator \((O_0 T O_0^*)^2\) at \(t_i\). Each fixed such input has exponentially small spatial tail by the compact tridiagonal estimate of UB, Section 4. Multiply by the bounded \(\eta_k\), truncate at radius \(R\), and apply the finite-cut Schur formula of LA to this band-two operator. This gives degree and exception count \(O(R)\), with a fixed bound on the range rank. The same argument works on any restrictions of the input and target index sets. The polynomial range property is closed under subtraction by concatenating the polynomial matrices and taking the union of exceptional sets. Therefore its failure for UB, even after the finite deletions and corrections stated there, persists after adding \(B_0'\).

For the finite interpolants use this new \(00\) entry in each retained cell. The fourth-order adjustment does not depend on it. The small Jacobi bond changes may now contribute to the fifth forms via slot 0, but still give convergent fifth data at any fixed horizon by the same uniform geometric domination. The two extra slots in Section 5 correct the residual errors exactly as before. All other parts of UF persist.

## 7. Finite diagnostics

I checked the capped scalar channel formulas of Section 3 at \(s=2.999\), \(b=0.25,0.5,0.8,0.95,0.99\), cap lengths \(3,7,17,35,63\) and dilution parameters \(10^{-9},10^{-5}\). For each \(b\) the chosen \(\sqrt\lambda\) was the midpoint of \(H_s(\sqrt b)\) and \(D_{5/2}(\sqrt b)\). The first eigenvector residuals scaled by their pointwise amplitudes were below \(10^{-12}\), and all absolute complementary eigenvalues of the two tested half-step channels were below \(\sqrt\lambda+10^{-12}\). A separate finite summation over the 256 outcomes of six conditional laws checked the orthonormal labels, the cubic and square projections and the two disjoint high interaction blocks. The maximum absolute residual was below \(5\cdot10^{-15}\). These tests address the channel formulas, not the infinite spectral constructions, the smooth perturbation or the exact finite inverse-function argument.
