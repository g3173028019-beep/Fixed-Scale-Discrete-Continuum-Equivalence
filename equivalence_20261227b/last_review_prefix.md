# Independent review of the growing-prefix estimate CH3

[The chain argument and Theorem CH3](last_chain.md) pass review under the common assumptions of [L6](last_six.md). I found no counterexample to the passage from fixed to growing prefixes. The two uniform facts that make it work are the lower bound on the stacked gradient of every normalized positive even input and the use of the small input frequency \(P\) separately from the much larger output frequency \(B\). The bound at every large radius uses \(a=1\) unconditionally. For \(a=2\) and an arbitrary independent pair the improved bound is on unbounded radii, with the stated all-radius version under the extra arithmetic hypothesis.

## 1. Probability event and the low prefix

Use the logarithmically weighted ball law of [NO](next_octaves.md). Put \(t=\log B\), \(Y=e^{t^{1/3}}\), \(m=\lceil100t\rceil\) and \(n=m\lceil C_*Y\rceil\). For any fixed positive constants \(c_1,c_2,c_3\),
\[
              m^{c_1} n^{c_2}e^{c_3\log^2 Y}
                               \le e^{C(1+t^{2/3})}=B^{o(1)} .
\]
This bound is preserved under fixed finite sums, products and fixed powers. It would not justify repeated losses of this size at each of \(m\) derivative orders. In the packet argument all differentiations of density-dependent functions are of fixed order. The later order-\(m\) differentiation is on a vector exponential polynomial and is estimated separately.

Uniform min–max comparison with the even round spectrum gives a deterministic \(C_*\) containing the entire positive even prefix through energy \(Y\). The chosen \(n_B\) lines and both ends of any consecutive gap needed for this prefix have energies below \(C Y\) for a fixed \(C\). Apply [LSQ](last_spacing.md) at the first dyadic scale above \(C'\sqrt Y\), with \(C'\) sufficiently large. This gives the eventual bound \(\Delta\ge e^{-C''(1+\log^2Y)}\) for all these gaps, including the gap after the prefix. Repetition of the same smaller dyadic scale for many successive \(B\)'s costs no probability summation. The LSQ conclusion is eventual simultaneously in that smaller scale.

The radius-\(\varepsilon_B\) block, \(\varepsilon_B=e^{-8t^2}\), has degree cutoff \(B^2\), dimension \(O(B^4)\) and diameter in supremum norm \(O(B^2\varepsilon_B)\). The variation of each such ordered low energy across the whole conditional ball is \(O(Y B^2\varepsilon_B)=o(\Delta)\). If any outcome in that ball meets the gap condition, the entire ball therefore has gaps at least \(\Delta/2\). One can use the fixed index range through \(n_B+1\) so that a crossing of the numerical energy \(Y\) does not change the test dimension. This gives consistent local signs, for example by keeping positive inner products with the center lines. The conditional law stays uniform on the entire ball. The small-probability bound is on the intersection of the original failure and the good-gap event, with the empty intersection trivial.

At energy \(O(Y)\) the round eigen-equation and elliptic estimates give \(C^s\) norms at most a fixed power of \(1+Y\) for each fixed \(s\). For an even additive direction \(h'\) the energy derivative is \(-\mu\int h'\phi^2\,d\sigma\) in the unnormalized weighted convention. Its modulus is bounded by \(C Y\|\phi\|_\infty\|h'\|_2\). The reduced inverse at the simple low line costs at most \(2/\Delta\) in weighted \(L^2\), followed by at most a polynomial in \(1+Y\) for the \(H^2\) estimate. Normalization fixes the parallel part with the same or a smaller bound. Integration along a segment proves the claimed \(B^{o(1)}\|h'\|_2\) variation, uniformly over the prefix. Further fixed derivative estimates needing the polynomial degree of \(h'\) may cost \(B^C\|h'\|_2\). The proof uses these only with an additional factor \(\varepsilon_B\). All bounds are uniform over the conditional centers whenever the gap event is possible.

## 2. Uniform stacked directions and packet estimates

At the conditional center and a normalized real combination \(v=\sum_j d_j\phi_j\) of the positive even lines, the uniform immersion of the observed odd triple gives, pointwise,
\[
              \sum_{i=1}^3 |\langle df_i,dv\rangle_g|^2
                                             \ge c\,|dv|_g^2.
\]
The densities and reciprocal densities are uniformly bounded. Integrating and using the positive energy gap of \(v\) shows that at least one of the three amplitudes \(\sum_j d_j A_{ij}/\rho_0\) has modulus at least a fixed positive constant at some point. The first derivatives cost at most \(C\sqrt{n_B}(1+Y)^C=B^{o(1)}\) by Cauchy–Schwarz. Thus one patch of radius bounded below by \(e^{-C(1+t^{2/3})}\), and its antipode, preserve half that lower bound. The antipodal amplitudes have the opposite sign and the same modulus. No uniform condition number is needed for a matrix of samples from \(n_B\) unrelated points.

For a unit coefficient array the selected row has length at least \(1/\sqrt m\). Its normalized combination uses exactly the preceding patch. A single phase with unit gradient is available in a fixed neighborhood of the patch, with uniform derivatives of every required fixed order by the normal-coordinate argument of [NG](next_review_gevery.md) applied on a finite atlas. Packing \(n^2\) disjoint bumps of radii comparable to the patch radius divided by \(n\) costs at most \(B^{o(1)}\) in every fixed inverse power of the radius. Normalization and integration by parts at the doubled frequency give upper and lower packet norms bounded by constants. The leading frequency in \(L_{\rho_0}-E-Wx_{l_0}\) cancels because of the phase equation. Multiplication by the indicated low amplitudes costs \(B^{o(1)}\) in fixed smooth norms, yielding the residual \(B^{1+o(1)}\) before projection.

At degree cutoff \(B^2\) the round eigenvalues are of order \(B^4\). Thus the operator norm of the round tail from \(H^{12}\) to \(H^2\) is \(O(B^{-20})\). The error per packet is \(B^{-8+o(1)}\) in \(H^2\). Combining all packets in the worst case costs the square root \(n\) of their number, and the shifted spectral expression costs at most \(O(B^2)\) more times the low smooth bounds. This leaves \(B^{-6+o(1)}\) or smaller. It is negligible even compared to the \(m^{-1/2}\) lower bound. The projected family remains independent, and all of (CH5) follows on its span. In particular this span fits the polynomial block since \(n^2=B^{o(1)}\ll B^4\).

## 3. Finite differences, small-ball volumes and the net

The calculation from [L6-T §3](last_review_analytic.md) and [its independent audit](last_review_chain.md) survives the prefix increase. For clarity the following are the actual operator losses when the endpoints in the conditional ball differ by \(h'\) in the packet subspace.

* The denominator on the cutoff support is \(E+Wx-\lambda_i-\mu_j\asymp B^2\). The fixed-order derivatives of the cardinal cutoff are polynomial in \(m\). The variation of the low energies costs \(B^{-2+o(1)}\|h'\|_2\) in the scalar multiplier.
* Duhamel on \(A_{ij}\) contributes \(W^{-1}\|h'\|_\infty\|L_\rho A_{ij}\|_2\) times a fixed power of \(m\). By (CH5) this is \(B^{-3/2+o(1)}\|h'\|_2\). The change of the round gradient product has \(H^1\) norm \(B^{o(1)}\|h'\|_2\), so the frequency projection gives \(B^{-1+o(1)}\|h'\|_2\).
* The explicit density reciprocal gives the term \(-(A_{ij}/\rho_0)h'\) up to \(B^C\varepsilon_B\|h'\|_2\). Freezing its multiplier operator at the center also fits this error, because the fixed-order norms of the polynomial input cost only \(B^C\|h'\|_2\) and the background changed by at most the full block diameter.
* Applying the center multiplier to the direct term and replacing it by its value at \(x_{l_0}\) costs \(B^{1+o(1)}\|h'\|_2/W\) by (CH5) and the spectral theorem. At this node all but the selected cardinal polynomial vanish. The sign of the leading map is positive since the product equation contributes \(-2\) and the density variation contributes a minus sign.

There are only \(3n=B^{o(1)}\) summands. Thus the stated error \(B^{-1/2+o(1)}\|h'\|_2\) is \(o(m^{-1/2})\|h'\|_2\) uniformly, including arbitrarily short chords. The projection off the stacked central range is independent of \(c\). Its codimension is at most \(n\), and imposing the corresponding conditions on the leading map leaves at least \(n^2-n\) perturbation dimensions. The expansion lower bound on each retained slice follows.

The projected operator norm on the whole conditional ball is at most \(B^C\varepsilon_B\) because it vanishes at the center and the general, unrestricted block norm in supremum costs \(O(B^2)\) times round \(L^2\). The same coarse estimate follows directly by varying the original product inputs and smooth spectral cutoff in the definition of \(Z\). A \(B^{-C-7}\)-net therefore reaches error at most \(\varepsilon_B B^{-7}\). The projected slice diameter of the bad event is \(O(\sqrt m\,\varepsilon_B B^{-6})\) in its input parameters. The ball volume ratio costs \(O(B^2/\varepsilon_B)\) per retained slice dimension. For each grid center the log probability is bounded above by
\[
             C'n\log B+(n^2-n)\big(-4\log B+O(\log m+1)\big).
\]
This is summably negative over dyadic \(B\), including the \(O(B^{1/2})\) grid centers. The original bad event is measurable on the simple-prefix region, independently of signs or the choice of auxiliary patches and packet subspaces. The eventual gap event and Borel–Cantelli therefore prove (CH4). This probability-one event is independent of the time list and of any subsequent model.

## 4. The two frequency choices and polynomial approximation on the growing input

Use the positive input sums of [LD §§2–3](last_density.md) with first sphere frequency \(P\), \(k\asymp P^2\), \(T\asymp P^{2/a}\), and \(D=\lceil C_5 T P^2\rceil\) for a sufficiently large fixed comparison-dependent constant. The proof of (LD4) applies after exchanging the two factors. Intersecting with the orthogonal complement of the constant costs at most one dimension and preserves every upper estimate on the space. The positive projection of \(f^2\) onto the constant in fact makes that functional nonzero on this family. The input dimension \(k'\) is still comparable to \(P^2\). For the exact transported columns one uses the actual pair \((f\otimes h)(f\otimes1)\), removing the known heat on \(h\). Consequently the operator tail after restriction to the exterior of \(B_D(o)\) and multiplication by a bounded observed representative is \(O(e^{-c'D})\) by the stationary mass estimate. The second error, on discarding first-factor energies above \(P^6\), is \(O(e^{-cP^6+CTP^2})\). The inequality \(TP^2=O(P^4)\) covers also \(a=1\).

The selected dyadic output frequency satisfies
\[
 \log B=(10\log D)^3+O(1),\quad
   Y_B\ge D^{10}>P^6,\quad \log^2 B=O((\log D)^6)=o(D).
\]
Thus projecting the first factor of the input to the positive even prefix has minimum singular value \(1-o(1)\) on the full \(k'\)-space. This assertion needs the removal of the constant. The number of generating exponentials of the translates is \(\binom{D+r}{r}\), regardless of the clock sublist used for the input construction.

In a putative dependence of the stacked translates, the same coefficient vector polynomial occurs for all three components. The partial inner product with \(h\) removes the spectator with factors \(e^{-s\lambda_h}\), nonzero at every sum. In an orthonormal basis of the \(k'\)-space let \(b(\lambda)\) be the resulting exponential vector and \(H=|b|^2\). The first numerator is a polynomial of degree at most \(D\) in the generating exponentials. If an order-\(j\) derivative has numerator \(P_j\) over \(H^{j+1/2}\), its successor has numerator \(P_j'H-(j+1/2)P_j H'\). Therefore the same degree estimate as for the fixed list holds, with the only added zero-count factor \(k'\). Even if the coefficients are arbitrarily ill-conditioned,
\[
                     O_r\big(k'(mD)^r\big)=B^{o(1)}
\]
since \(k'=O(P^2)=O(D)\), \(m=O((\log D)^3)\), and \(r\) is fixed before the large-scale argument. Identically zero derivative numerators are skipped. A nontrivial component bounds the common zeros. Removing \(O(B^{1/4})\) centers per bad point or endpoint leaves a center with a full radius-\(B^{7/4}\) interval free of exceptions.

On that interval each normalized component has monotone \(m\)-th derivative. On its middle half take the order-\(m\) finite difference at step \(B^{7/4}/(2m)\) toward the side where the derivative retains its sign and at least its initial magnitude. The bound \(2^m\) on this difference proves the derivative estimate in CH3. The degree-\(<m\) Taylor error on the rescaled support \([-2,2]\) is at most \((8eB^{-1/4})^m\le e^{-20\log^2 B}\). This calculation never differentiates an eigenfunction or a cutoff \(m\) times.

For the transfer of coefficient arrays, write \(w_q\), \(1\le q\le k'\), for the first-factor vectors in the orthonormal input basis, and \(P_q(x)\) for the approximating polynomials. Denote the positive even prefix projection by \(\Pi\). At a node \(x_l\) the first-factor input supplied to (CH4) is
\[
                         \Pi\sum_{q=1}^{k'}P_q(x_l)w_q .
\]
Its norm is at least \((1-o(1))(1-\sqrt{k'}e^{-20\log^2 B})\) by the near isometry and the unit direction. In probability-normalized coordinates the array norm is at least \(1/2\) eventually, with only fixed factors under the alternative normalization. Linearity of \(\Pi\) and the exact cardinal interpolation identity reconstruct these same vector polynomials on the **entire** cutoff support. The scalar multipliers \(P_q\psi_m\) have uniformly bounded supremum there by the approximation and \(|u_q|\le1\). Hence cutting the input tails does not cost any extrapolation factor.

The final upper error divided by \(\varepsilon_B B^{-6}\) is bounded up to a fixed constant by
\[
 k' B^8\left(e^{-12\log^2 B}
       +e^{-c'D+8\log^2 B}
       +e^{-cP^6+CTP^2+8\log^2 B}\right)=o(1).
\]
This checks all three replacements, with a polynomial loss in \(D\) allowed for the growing input size. It contradicts the lower bound on the common coefficient array from (CH4).

## 5. The final transfer and quantifiers

The translated stack thus has \(k'J_D\) independent columns in three copies of \(\mathscr R_{Z_0}(2D)\). This uses the order-six identity into the full triple space, not just the fifth-order compression back to the pair space. The two subsequent adjoint inclusions are valid on the stated \(Z_1,Z_3\subseteq\mathcal H_2\). The odd-slice argument of [LAH](last_analytic.md) implies that the multiplied heat image of a nonzero input in each inclusion cannot belong to any positive heat range. Canceling the smallest time successively therefore gives a direct sum over the \(J_D\) translates for each transfer. Projection of the same physical row span from \(Z_2\) onto \(Z_1\) is surjective, and gives the intermediate dimension inequality. Starting at radius \(2D\) and retaining degree \(D\) in each transfer consumes exactly \(2D+2(1+D)=4D+2\) steps. Hence
\[
                    |B_{4D+2}(o)|\ge \tfrac13 k' J_D^3 .
\]
Since \(D\asymp P^{2+2/a}\), the added exponent is \(a/(a+1)\). The unconditional single-clock input family has bounded successive scale ratios and gives \(3r+1/2\) at all sufficiently large radii. The two-clock family from rational approximants gives \(3r+2/3\) on an unbounded subsequence for any independent pair. The linear-form hypothesis of LD gives bounded successive scale ratios for the stated \(a\)-clock alternative. These exponents justify the integer lower bound \(3r+1\) and do not establish a matching upper comparison through order six.
