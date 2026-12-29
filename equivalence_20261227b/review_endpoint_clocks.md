# Independent audit of the slow clock scales and the cubic determinant transfer

**Verdict.** I found no blocking defect in [ML](lead_lists.md) or in the bounded-loss determinant construction and its applications EC3 and EC4 in [the cubic endpoint proof](mixed_endpoint_cubic.md). In ML, the factors \(R\log R\) in the original input lemma must be replaced by \(R\log w\) wherever the number of directions is counted. The proof does this correctly. Its harmonic, geometric and analytic constants need no positive power lower bound on \(w\). In EC3, a different construction is needed because the count is only \(R\). Selecting one perturbation for infinitely many scales, with summable multiplicative losses at the later stages, supplies the required fixed exponential constant.

I use [MV](mixed_volume.md), [VT](mixed_volume_transfer.md), the separated exponential interpolation lemma [JI](five_joint_filters.md), the packet estimate and row test of [MA](lead_mixed.md), and generic square cyclicity [EC](../dimensions_20261227/generic_cyclicity.md) as inputs. The review checks their applicability at the two new types of scales, including the reference Fourier derivative, the sizes of the analytic continuation neighborhoods and the final quantifiers.

## 1. The three-time supply in ML

Rational independence of \(t_0,t_1,t_2\) gives linear independence of \(1,\alpha,\beta\) over the rationals. The simultaneous nearest-integer errors have infinitely many strict records since they tend to zero along some sequence by pigeonhole and never vanish exactly. For the successive records let \(\epsilon_j\) denote the maximum of the two errors at \(q_j\). If \(H\delta(H)\) were eventually bounded, taking \(H=q_{j+1}-1\) gives \(\epsilon_j\le C/q_{j+1}\), after increasing the constant. Ties between strict records do not change this minimum. Consecutive triples of denominator and numerators are linearly independent in pairs. A positive proportionality would increase the errors in proportion to the denominator, violating strict improvement.

Subtract \(\alpha\) and \(\beta\) times the denominator column from the two numerator columns in the three-row determinant. Each of its six terms has size at most \(q_{j+1}\epsilon_{j-1}\epsilon_j\), bounded by \(C^2/q_j\). Thus the integer determinant eventually vanishes. Consecutive independent pairs then span the same fixed rational plane, and division by the denominators puts \((1,\alpha,\beta)\) in that plane in the limit. This proves (ML2).

For ML3 the fourth power of the absolute Dirichlet sum has degree \(2m-2\), and multiplying by the additional cosine raises this by at most one, still below \(H\). The elementary sine estimates give
\[
   \int K_m\asymp m^3,\qquad
   \int (1-\cos 2\pi x)K_m(x)\,dx
        \le C\left(m^4\int_0^{1/m} x^2 dx+
                              \int_{1/m}^{1/2}x^{-2} dx\right)=O(m).
\]
The mean of \(P_H\) is therefore at least \(c_B m>0\) for sufficiently large fixed \(B\), and the \(L^1\) bound \(C_Bm\) controls every Fourier coefficient. The sign property follows from \(1-\cos(2\pi x)\ge8\|x\|_{\mathbb T}^2\) on the centered representative and \(m\asymp H\).

Each of the two averaged coordinates uses the sum of two independent uniform integers. Its Fourier factor is the square of a geometric average and has modulus at most \(\min(1,(2M\|h\xi\|_{\mathbb T})^{-2})\). The points at frequencies \(0,\ldots,H\) are \(\delta(H)\)-separated since all nonzero absolute differences of their indices are at most \(H\). Signed bins of width \(\delta(H)/2\) hold at most one point per product bin. No positive-frequency point lies in a product with both absolute bin indices zero, by separation from zero. For a positive bin index \(k\) the squared averaging factor costs at most \(1/(M k\delta(H))^2\). Hence the sum over positive frequencies is bounded by
\[
            4\left[\left(1+\frac{\pi^2}{6M^2\delta(H)^2}\right)^2-1\right] .
\]
Negative frequencies give the same bound. This tends to zero relative to the fixed mean-to-coefficient ratio as \(M\delta(H)\to\infty\), without summing a harmonic series or introducing a logarithm of \(H\). Thus the shifted average is positive for every target residue. Choosing \(M\) a sufficiently small fixed multiple of \(T\) rounded down ensures that the contributions of \(t_1,t_2\) total at most \(T/2\). The final nearest multiple of \(t_0\) can be taken nonnegative, for all large \(T\). The margin in the two interior subintervals of VT ensures the selected sums stay inside their respective halves of \([T,2T]\).

## 2. The slow scale substitution in MV

Set \(w=(H\delta(H))^{1/5}\) on the chosen unbounded subsequence. We may arrange strict increase of \(w\). Since \(w\le H^{1/5}\),
\[
       R=\lfloor H^2/w^4\rfloor\asymp H^2/w^4\gtrsim H^{6/5},
                  \qquad w\lesssim R^{1/6}.
\]
Thus the floors are immaterial in comparability estimates, and a further subsequence can always have strictly increasing \(R\). On (ML4) the endpoint ratio of the energy range is \(w^{3/4}\). For the fixed sufficiently large scale ratio \(B\) in MV, the total number of available scales is
\[
                       \frac{3\log w}{4\log B}+O(1).
\]
This tends to infinity even if \(w\) grows more slowly than every positive power of \(H\). Uniformly over the scales,
\[
 \begin{split}
       E&\le\sqrt R\,w\lesssim R^{2/3},\qquad
       T=R/E\ge\sqrt R/w\gtrsim R^{1/3},\\
       T\delta(H)&\gtrsim H\delta(H)/w^3=w^2,\qquad
       E/H\le C/w .
 \end{split}
\]
In particular the \(E\le R^{3/4}\) bound stated in ML has room to spare. With \(D_R=R(1+\log\log w)\), the ratio of the mesh bound \(C_t/H\) to \(T/D_R\) is bounded by
\[
                  C_t(1+\log\log w)E/H
                         =O_t((1+\log\log w)/w)=o(1).
\]
This proves exactly the uniform condition needed by VT. It remains valid against any fixed large constant in the node count \(J_R=\lceil C_2D_R\rceil\). That constant can be fixed after the determinant and packet losses have been estimated.

I checked the dependencies of MV separately.

* **Fourier counting.** In dimension \(d\ge4\),
\[
       M_E/R\asymp E^{d/2}/R
                     \gtrsim R^{d/4-1}w^{d/8}\ge w^{1/2}.
\]
Only eventual room for the independent-set argument is needed. In the common-horizontal-index case the ratio of the angular gap to \(E/R\) is at least a constant times \(R/\sqrt E\), which tends to infinity. For different horizontal indices, the expected close-pair bound \(C\varepsilon M_E^2/R\) has constants independent of the scale range. It uses \(\sum_{l\ne k}1/\|k-l\|_\infty\) over a box of side \(O(\sqrt E)\) in dimension \(d-1\ge2\), giving \(O(E^{(d-2)/2})\) before angular choices. A single horizontal cometric \(G_R\) works on at least half the chosen scales, by averaging. It can vary with \(R\) in ML.
* **Interpolation and filtering.** The within-scale separation and norm bounds of JI use \(TE=R\). The off-scale filters cost at most \(\sqrt R(2bR/B)^{\lfloor R/2\rfloor}/\lfloor R/2\rfloor!\) and \(\sqrt R e^{-aBR}\) per entry. The fixed large \(B\) makes these exponentially smaller than the diagonal minimum even after the polynomial entry count. The number of independent coefficient directions is \(M\asymp R\log w\). The finite rectangular matrix has \(O(M)\) rows, so Cauchy–Binet loses at most \(O(M)\) in the logarithm of its best square minor.
* **Reference derivative.** The shifted angular frequencies in the heat derivative are \(n'\pm2\) with \(n'\) a multiple of eight and therefore never selected. The other derivative is exactly (V8) with weight \(w_{k,n}=-2\Lambda(k)/((\Lambda(k)+n^2)^2-4n^2)\), bounded below in modulus by \(c/E\). The logarithmic cost is \(O(\log R)\) per row. All the reference carriers have frequency \(O(\sqrt E)\) and hence are polynomial in \(R\). Their number is \(O(R\log w)\). The factor \(e^{-R}\) still makes their sum tend to zero in every fixed smooth norm and costs only \(RM\) in the determinant exponent.
* **Analytic charts and Morse splitting.** The choice of the flat cube, the even chart, the split cosine chart and the smaller Morse neighborhood precedes \(R\) and the time list. Their radii can be retained unchanged. All canonical times exceed one eventually. The uniform complex heat bound on VT's contours gives \(\log|\mathcal D_R|\le C M\log(2+R)\), and the reference coefficient gives a lower bound in negative logarithm \(O(RM)\). The final interval of length \(c_* e^{-\log\log w}\) costs a multiplicative \(O(1+\log\log w)\) by (VT1). The real candidate tends to the desired smooth background in every fixed norm because \(e^{-\log\log w}=1/\log w\to0\). No rate compared with a negative power of \(R\) is needed in the output packet construction.
* **Simultaneous packets.** The packet direction of (MA5) is small on the requisite fixed analytic disk in one fixed \(C^k\) norm. Its real parameter \(s\in[1,2]\) gives the output bounds of (MA3) uniformly, by the estimates of MA Section 3 on the smoothly converging bases. The additional determinant transfer on this fixed interval does not incur another factor of \(1+\log\log w\). Thus (V4) at the final metric has negative logarithm \(O(MD_R)\). The norm of each real tested column is polynomial in \(R\), so at least a fixed proportion of \(M\) singular directions cost at most \(e^{C D_R}\) on inversion.
* **Actual times.** The interpolation of VT3–VT4 uses the mesh verified above and a polynomial column count. The replacement error in operator norm is \(O(\sqrt{R\log w}\,2^{-J_R})\), absorbed by taking the fixed constant in \(J_R\) sufficiently large. The \(\ell^1\) loss from combining columns and the interpolation weights has logarithm \(O(D_R)\). Constants are reproduced by interpolation, preserving the zero-sum conditions. These tests use the nonempty mixed sums of three listed times. The row count may separately use all \(r\) independent times.

It follows that \(\ell\gtrsim R\log w\) mean-zero directions are available at cost \(\exp(CD_R)\). The omitted tail above the packet input cut is bounded by \(C\exp(CD_R-R^2)\) because all used heat times are at least one. The factor \(\sqrt\ell\) in the column operator norm is harmless. This gives (MA8). Truncation to radius \(D=\lceil A D_R\rceil\) uses the stationary gap and a sufficiently large fixed \(A\). Under the contrary inequality in (MA9), the cleared denominators and minors have degrees polynomial in \(R\), since \(r\) is fixed and \(D,\ell\) are polynomially bounded. The variation argument loses only a polynomial times \(\exp(2R^{1/4})\) windows, negligible compared with \(\lfloor N^{1/16}\rfloor\), \(N=\lceil e^{R^{1/3}}\rceil\). Therefore
\[
               \frac{|B_{2D}(o)|}{D^{r+1}}
                           \gtrsim \frac{\log w}{1+\log\log w}
                                       \longrightarrow\infty .
\]
The open dense unions can be taken along this time-list-dependent subsequence with the fixed common Morse neighborhood. This yields (ML1), and countably many prescribed lists fit one residual intersection there. The argument does not assert one residual intersection for uncountably many arbitrary lists. Combining with [MD](mixed_device.md) gives the claimed \(r+2\) worst-case threshold at each fixed list in dimension four.

## 3. The endpoint reference at two independent times

I independently checked [EC3–EC4](mixed_endpoint_cubic.md) at their equality scale. The power gain \(M_E/R\to\infty\) of MV is unavailable. The needed replacement is \(M_E\ge100R\) on **one** scale, together with a sequence of actual well-separated time sets.

Take reduced \(p/q\) as in EC3. If the difference \(h\ne0\) of second coefficients obeys \(|h|<q/2\), the distance of \(hp/q\) to an integer is at least \(1/q\), and the error from replacing \(p/q\) by \(\tau_2/\tau_1\) is less than \(1/(2q)\). If \(h=0\), distinct sums differ by at least \(\tau_1\). There are \((q/4+O(1))^2>R=\lfloor q^2/100\rfloor\) choices as required. The times lie in a fixed comparison interval for \(\sqrt R\) and have length \(O(\sqrt R)\), counting the initial specified step. To apply JI literally, one may take \(T=\tau_1+(q/4)(\tau_1+\tau_2)\). Then the times lie in \([T,2T]\), \(T\asymp\sqrt R\), and the interpolation energy scale \(R/T\asymp\sqrt R\) differs from \(A_0\sqrt R\) by bounded factors. Changing the fixed constants in the energy interval and separation conditions is valid.

In \(d=4\), \(M_E\asymp A_0^2 R\) at \(E=A_0\sqrt R\). Taking \(A_0\) fixed and sufficiently large realizes the numerical excess \(100R\). The close-pair argument still gives the stated good event in the fixed small cube of horizontal cometrics. Indeed \(M_E^2/(M_E+M_E^2/(4R))>R\). For an infinite sequence of the \(R\)'s, the measure of the limsup of these individual good events is at least the limsup of their measures. This follows by taking intersections of tail unions of the events in the finite probability space. Thus a single \(G\) works at infinitely many scales, without independence. One can thin them to the required geometric separation.

At the flat reference, the infinite perturbation \(H\) has contributions \(e^{-R}\sum u_{k,n}\) with exactly \(R\) labels of frequencies \(O(R^{1/4})\) at each selected \(R\). Thus the series converges in each finite smooth norm, with arbitrarily small tail. The horizontal, angular and normalizing variations are precisely those in MV applied linearly. For the output tests at one retained scale, the only nonzero first derivatives in the full perturbation are the same-label terms in \(2f_0\dot f\). Horizontal frequency must match up to inversion and the shift by two in any other angular term is prohibited by divisibility by eight. The separated scale ranges prevent duplicate labels. This also verifies that the sum of all the other chosen scales does not affect the reference minor. Differentiation of the smooth sum is justified by the analytic chart and its continuous differential in the fixed norm. The tested input matrix vanishes at zero, and its coefficient of order \(R\) in the determinant is
\[
                    e^{-R^2}\left(\prod_{(k,n)}w_{k,n}\right)
                        \det(e^{-s_j\lambda_{k,n}})_{(k,n),j}.
\]
Thus the lower bound from JI and \(|w_{k,n}|\ge c/E\) is at least \(e^{-CR^2}\) for a fixed \(C\). This uses **actual** mixed times directly. No synthetic mesh or moment filter is needed at this transfer.

## 4. Measure transfer and keeping infinitely many successes

For Lemma EC5, suppose a subset of the real interval of length greater than \(h/4\) violates the intended lower bound. One can select \(j+1\) points of mutual separation \(\Delta=h/(16(j+1))\), since removing a radius-\(\Delta\) interval around each already selected point costs less than \(h/8\) through the first \(j\) choices. After ordering the points, each interpolation denominator at position \(i\), indexed from zero, is at least \(\Delta^j i!(j-i)!\). At a test point \(|s|\le1\) the numerators are at most \(3^j\), so the absolute sum is at most \((C/h)^j\). On \(|z|=L/2\) each factor in the Cauchy remainder is at most \(3/(L/2-2)\le 8/L\) for \(L\ge16\). The remaining contour factor is below two. Hence the choice
\[
                 j=\left\lceil\frac{U+V+\log 8}{\log(L/8)}\right\rceil
\]
makes the remainder below \(e^{-V}/2\). A sufficiently large \(C_h\) in (C3) also puts the interpolated polynomial below this value, contradicting the lower test on the unit disk. The bound is uniform over holomorphic functions with the specified \(U,V,L\). For \(U=O(R\log R)\) and \(V=C_0R^2\), \(C_0\ge1\), first choose \(L\) sufficiently large depending on the desired fractional loss and \(h\), then discard finitely many small \(R\). This gives the asserted \(1+\epsilon\) multiplier uniformly in the later exponent constants \(C_0\ge1\). The constant 1 added to the degree estimate in (C3) is negligible here.

The first three real interval selections preserve an infinite scale subsequence because every successful set has measure at least \(3/4\) of its parameter interval. The displacement \(sH\) stays in the even chart for \(|s|<16\) by taking the initial tail sufficiently small. In the split parameter one rescales the analytic disk by the fixed \(\eta_*\). A small interval immediately below that value retains the full simple cosine, uniformly in the small \(G\) cube and the perturbation tail. The first-order splitting at \(H=0\) is \(-1,+1\). The perturbation tail need only be small relative to this fixed split. In the third transfer the displacement \(\delta_*\sum_i\cos x_i\) can be made small enough on \(|s|<16\) for the full simple chart. For real \(s\) near one its Morse condition follows from (V6) and the fixed margins of MV. The \(G\)-cube, the positive-length splitting interval and the small cutoff on the initial \(H\)-tail can all be chosen narrow enough **before** the measure selections. Removing finitely many terms from \(H\) at that point leaves the reference calculation valid for every surviving scale. The analytic determinants agree on the overlap between the even and the simple full branch because the full first probe there is the even probe up to sign. This proves (C4) with one fixed initial metric and infinite subsequence.

At the later stages there are two separate issues.

1. For each prescribed prefix, the real line to the nearby EC metric can be chosen as short as required in the finite controlling norms. In particular it stays inside the analytic chart on the disk of radius \(L_j\), which was fixed first. The prefix cut is separated throughout the real interval, and the Gram determinant of the finitely many projected heat powers is real analytic. Its nonzero value at the EC endpoint follows from nonzero square coefficients and a Vandermonde determinant on distinct positive heat multipliers. Thus the good prefix condition fails on a null subset only. Intersecting with the limsup of the retained determinant events is legitimate.
2. At the resulting fixed Morse base the order of the next packet is chosen after the current neighborhood and \(L_j\). Then take the retained \(R_j\) sufficiently large. The packet family is holomorphic on that fixed disk by the density-to-cometric formula in MA, since its norm tends to zero in the controlling finite orders. The packet estimates hold at all real parameters of \([1,2]\). For this **one** fixed packet family, choose a parameter successful both for the current determinant and infinitely many future determinants. Their two parameter sets have measures at least \(3/4\) each. Their intersection has measure at least \(1/2\). The upper holomorphic bounds for future determinants use only the fixed analytic chart, not any future packet or any future fixed smooth norm.

The accumulated negative-logarithm factor is at most \(\prod_{j\ge1}(1+2^{-j})^2<\infty\). This summability is essential. The indefinitely shrinking metric neighborhoods are not themselves used as shrinking parameter intervals in EC5. Rather, the displacements shrink while the real parameter intervals retain unit length and the complex disks grow. Every selected packet and prefix requirement is open at the stage where it is imposed, and the later closures may be kept strictly inside it, with the weaker determinant threshold \(e^{-2C_*R_j^2}\) leaving a strict margin. Nested closed sets of vanishing diameter in the ambient complete smooth tensor topology give one smooth limit, still positive and Morse by the first contained closure. The increasing prefix ranks supply the entire cyclicity statement at that limit. No infinite-dimensional compactness of a smooth bounded ball has been assumed.

## 5. Extracting EC3 and EC4 at the retained metric

Along the retained scales the tested \(R\times R\) matrix has norm at most \(C\sqrt R\), by the uniform heat contraction on the real metric and bounded projection to the flat tests. Its determinant exceeds \(e^{-2C_* R^2}\). If half its singular values were below \(e^{-C_1R}\) then the product would be at most \(e^{-C_1 R^2/2}(C\sqrt R)^{R/2}\), a contradiction for large fixed \(C_1\). The lower estimate passes from the projection to the original columns with only a fixed factor. One may intersect the good coefficient space with the zero-sum hyperplane and the kernel of any fixed finite-rank column map, losing at most the corresponding finite number of dimensions. The restriction preserves the lower bound. Inversion on that subspace thus gives \(\ell\gtrsim R\) mean-zero orthonormal outputs with \(\ell^1\) cost \(e^{C_2R}\), after absorbing \(\sqrt R\).

Since \(s_j\gtrsim\sqrt R\), the tail above the selected packet cut of order \(R^2\) is \(O(e^{C_2R-c R^{5/2}})\) per column. This loss, even after taking the operator norm of all columns, is negligible relative to \(e^{-\sqrt R}\). The singular value lower bound and ratio in MA8 follow on the chosen windows. For \(\sqrt R\le D\le C'R\), a hypothetical violation of (C6) bounds \(|B_{2D}|\) by \(O(R^3)\), and the degree of the common denominator and that of the cofactor vector are at most \(D|B_D|\) and \(\ell D|B_D|\). The exception count and variation remain polynomial in \(R\). Thus the same moving-window contradiction works at these smaller radii whenever the approximation error is \(O(e^{-c'R})\). It is not required to be of order \(e^{-c'D}\) with an arbitrarily large \(c'\).

In EC3, the gap gives an exponential stationary tail. The bound on the truncated input is \(e^{C_2R}\|g\|_\infty^3\). One may take \(D=\lceil AR\rceil\) with \(A\) a sufficiently large constant depending on that gap and the inverse estimate. Equation (C6) gives a positive limsup of \(|B_D|/D^3\), which is exactly (C1), without asserting divergence for all models.

For EC4 the fixed finite-dimensional subtraction is valid before inversion. If \(P_{\tau_1}g^2=w+u\), impose vanishing of \(\sum_k d_k P_{\alpha_k}u\). The range of this map has a fixed dimension bound by hypothesis. If instead using a decomposition of \(g^2\), use the full compositions. Nonnegative mixed sums have the required ordered representation with the indicated initial step, and all remaining words have length \(O(\sqrt R)\). No commutation on the hidden space is needed. A truncation of \(w\) at residual norm \(e^{-(C_2+2)R}\) leaves an \(O(e^{-2R})\) error by the coefficient bound, \(L^2\) contractivity and boundedness of \(g\). The radius \(d_R\) required for this is \(o(R)\) by (C2). Indeed any fixed positive multiple of \(R\) eventually suffices by taking a sufficiently strong exponential in that assumption. Thus \(D=d_R+O(\sqrt R)\), with the added term at least \(\sqrt R\), gives
\[
               \frac{|B_{2D}(o)|}{(2D)^3}\gtrsim R/D\to\infty .
\]
If the tail is \(O(e^{-cD^\alpha})\) with \(\alpha>1\), set \(\sigma=\min(\alpha,2)\). Then \(D=O(R^{1/\sigma})\), so (C6) gives a positive limsup relative to \(D^{2+\sigma}\). This last quantitative conclusion does not require divergence relative to that larger power.

The additional finite-filter and annular statements also pass the checks. The filter \(p\) in (C7) has finitely many zeros by Rolle's theorem. After a cut at \(A_2\sqrt R\), the omitted norm is \(O(\sqrt R e^{-c_1 A_2R})\) on the unit coefficient ball, and the retained multiplier has lower bound \(c e^{-C\sqrt R}\) off its finitely many zeros by the least-time term. Restricting to the kernel of the projections onto those exceptional eigenspaces costs only bounded codimension. The filtered map still has order \(R\) singular directions at fixed exponential cost. In (C8), if too few of these are present outside the small ball of radius \(c_0R\), restrict to the complement of the exceptional right singular vectors there. The resulting small tails and the retained inverse bound give the contradiction to (C6) at \(D=\lfloor c_0R\rfloor\) for small \(c_0\). Removing the portion beyond radius \(C_0R\) costs \(O(\sqrt R e^{-\delta C_0R})\) before any finite-rank subtraction since \(w_*\) is bounded. Choose \(C_0\) large, then restrict to the kernel of the subtracted column map of bounded rank, absorbing the loss of dimensions. This proves the ordered annular lower bound without any extra hidden Markov identities.

In particular the endpoint determinant is consistent with the independent linear input-rank ceiling [ER](mixed_endpoint_rank.md). EC4 and its variants use stronger localization hypotheses to improve spatial growth. They do not themselves settle whether the ordinary five-insertion record admits a three-dimensional comparison.
