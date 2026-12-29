# Independent review of the multiscale first-square input

**Verdict.** I found no blocking error in [MV](mixed_volume.md) or [the transfer and clock argument](mixed_volume_transfer.md) as used in [MA](lead_mixed.md). The input count really uses all \(d\) frequencies. At \(d=4,r=3\), the open admissible range is \(1/2<\beta_-<\beta_+<2/3\). The source tests preceding the clock interpolation are independent of the list of times. This last distinction is essential to the simultaneous residual assertion in MA.

## 1. Simple first level and the full Morse neighborhood

For (V5) at \(\delta=0\) the determinant contribution of the horizontal block to the volume density is \(1+\eta\cos 2y\), apart from the constant depending on \(G\). Its mean is one after removing that constant. The energy derivative of a unit first mode \(\phi\) is \(\int\cos 2y((\phi')^2-\phi^2)\) at the flat point. This gives \(-1\) on \(\sqrt2\cos y\), \(+1\) on \(\sqrt2\sin y\) and zero cross term. The other angular levels and the nonzero horizontal levels are separated uniformly. Thus for a fixed small positive split the even branch is the simple first branch on the entire space. There is no need to continue an individually normalized eigenvector through a crossing in the full space.

For the subsequent \(\delta\)-test on the even branch at the flat point, the perturbation of the operator on a pure \(y\)-function is \(-(\sum_j\cos x_j)\partial_y^2\). The zero horizontal average removes the first energy derivative and the density correction to the normalization. The shifted inverse on \(\cos x_j\cos y\) divides by \(16\) at \(G_0\). This verifies the sign and factor in (V6). Its two boundary restrictions have only the critical points with each \(x_j\) equal to zero or \(\pi\), and nonsingular diagonal Hessian there. This survives a small fixed \(\eta_*\) and then the rescaled finite difference in \(\delta\), in \(C^2\). At the actual small \(\delta_*>0\) evenness makes the mixed Hessian entries with \(y\) vanish on the two tori. The nonzero \(yy\)-entry and sign control of the \(y\)-derivative near and away from them exclude further critical points. The resulting Morse and first-gap bounds persist in a full open ball. Shrinking it inside the full simple chart around the split metric is compatible with the order of choices, since the splitting is fixed before taking the smaller \(\delta_*\).

## 2. Separated energy nodes and a direct diagonal inverse estimate

For \(m=d-1\), the angular indices in \(8\mathbb N\) supply \(\asymp\sqrt E\) possibilities independently of the \(\asymp E^{m/2}\) horizontal ones. The smallest-scale ratio \(M_E/R\) tends to infinity by \(d\beta_-/2>1\). Varying the diagonal entry associated with \(\|k-l\|_\infty\) gives slope at least \(2\sqrt E\,\|k-l\|_\infty\) for the energy difference. With \(k=l\), distinct angular squares are already separated by order \(\sqrt E\), more than the proposed threshold. For a fixed label the inverse-distance count for \(k\ne l\) satisfies
\[
 C\sqrt E\sum_{s\le C\sqrt E}s^{m-2}=O(E^{m/2})
\]
because \(m\ge2\). Thus the expected number of close pairs is \(O(\varepsilon M_E^2/R)\). The random-ordering bound \(M_E^2/(M_E+2e)\) and the stated Markov estimate give at least \(R\) usable labels on each good scale. Averaging the bad fraction over the single cube of \(G\)'s is sufficient. Independence of the scale events is unnecessary.

For the canonical equally spaced times one can check the singular-value bound directly, without the full nonuniform-time interpolation lemma. Write \(x_j=e^{-\lambda_j/E}\). The matrix acting on the \(R\) time coefficients at one scale has rows
\[
             e^{-R\lambda_j/E}\,(1,x_j,\ldots,x_j^{R-1}).
\]
Ordering the \(x_j\)'s, their successive separations are at least \(\varepsilon e^{-b}/R\) by the mean value theorem on \([a,b]\). The coefficient sum of the \(j\)-th cardinal polynomial is at most
\[
          \frac{(2R e^b/\varepsilon)^{R-1}}
                   {(j-1)!(R-j)!}\le e^{C R}.
\]
The inverse row weights add at most \(e^{bR}\). This proves the diagonal estimate with a constant independent of the progression ratio \(B\). Restriction to the orthonormal moment-null columns preserves the lower bound. They have dimension \(R-\lfloor R/2\rfloor\) since their constraints form a Vandermonde system.

On a lower energy scale the moment cancellations give the Taylor remainder with argument at most \(2bR/B\). On a higher scale the product of time and energy is at least \(aBR\). Thus the two off-diagonal estimates can be made smaller than \(e^{-(C+3)R}\) by one fixed \(B\), after the cube of \(G\)'s and the separation constant are fixed. Requiring \(B>4b/a\) also disjoins the selected label boxes. The total number of entries is polynomial in \(R\), so the diagonal estimate survives on the direct sum. Neither the times nor the nodes across the different scales have to be placed in one global Vandermonde matrix.

## 3. The exact first derivative of the Fourier test

I checked (V8) in the original function coordinates. Write \(h_\alpha=f_\alpha^2\). At the flat reference the normalized density derivative is \(-H/2\), since \(H\) has horizontal mean zero. The angular component of the divergence operator on a pure angular function gives
\[
                       \mathcal R u=-H u''-\tfrac12 H_y u'.
\]
The inner product for the output tests is the fixed flat one, so there is no differentiated measure in that pairing. The eigenfunction normalization still uses the varying density, with derivative zero here by horizontal average. On the even chart the first eigenfunction derivative is exactly the shifted resolvent in MV.

The derivative of heat applied to \(h_0=1+\cos 2y\) contributes zero to every selected mode. In the integral
\[
         -\int_0^t K_{t-v}^0 \mathcal R K_v^0 h_0\,dv
\]
the constant part is annihilated and the other term has angular frequencies \(|n'\pm2|\) for selected \(n'\). None is divisible by eight. Flat heat preserves these Fourier supports, even at repeated energies. This calculation is valid by differentiating heat on the fixed smooth trigonometric input, or by the same finite-mode resolvent calculation. It does not rely on separation from unused coincident modes.

For the \(2\cos(k\cdot x)\cos(ny)\) summand of \(H\), the corresponding part of \(\mathcal R f_0\) is
\[
    \sqrt2\cos(k\cdot x)
       \left((1-n/2)\cos((n-1)y)+(1+n/2)\cos((n+1)y)\right).
\]
The shifted inverse divides by \(\Lambda(k)+n^2\mp2n\), respectively. In \(2f_0\dot f\), the product-to-sum coefficient \(1/2\) and the normalization of the test \(2\cos(k\cdot x)\cos(ny)\) give the two negative fractions in MV. Adding them gives
\[
      -\frac{2\Lambda(k)}{(\Lambda(k)+n^2)^2-4n^2}.
\]
All contributions to the other selected labels from this summand vanish by horizontal orthogonality or the angular shift restriction. Applying the final heat gives exactly the exponential factor in (V8). The coefficient has size comparable to \(1/E\), so all selected rows retain the \(e^{-C R}\) lower bound after multiplication.

## 4. Determinant extraction and transfer

The number of selected Fourier rows is at most twice \(M\), the number of moment-null columns. Cauchy–Binet turns the rectangular lower singular bound into an \(M\)-row determinant of magnitude at least \(e^{-C RM}\), since the number of minors costs only \(2^{O(M)}\). All entries of the tested matrix vanish at zero perturbation because the unperturbed input is purely angular. Consequently the coefficient of degree \(M\) of the determinant is exactly the determinant of the linear coefficients, with no contribution from any higher entry jet. Taking the small perturbation \(z e^{-R}H\) costs the single factor \(e^{-RM}\). Since there are \(O(R\log R)\) summands of polynomially bounded frequencies, this perturbation tends to zero in every fixed smooth norm on the complex disk.

On the holomorphic charts the zero mode is separated. The uniform resolvent bound \(H^j\to H^{j+2}\) uses \((1+\lambda)/|w-\lambda|\) at the fixed smooth center. Small complex cometric changes are small bounded perturbations in these operator norms. On the rays with vertex \(\delta>0\) the weights have modulus \(e^{-t(\delta+s/\sqrt2)}\), uniformly integrable for \(t\ge1\). The separately added constant projection is bounded. This avoids any growth with the largest of the canonical times. The first normalized square uses a local bilinear normalization and the Sobolev algebra \(H^j,\ j>d/2\). The fixed flat Fourier tests are orthonormal in the same reference norm. Each column has coefficient sum at most \(\sqrt R\). Therefore the tested matrix has operator norm \(O(\sqrt{MR})\) and the log determinant upper bound is \(O(M\log(2+R))\).

For (VT1) the Lagrange coefficient sum is at most \((3n/\delta)^n 2^n/n!\le(6e/\delta)^n\). The Cauchy interpolation remainder at radius ten is bounded by \((10/9)e^U(3/8)^{n+1}\). Taking \(n\) a sufficiently large constant times \(U+V\) proves the claimed loss of one logarithm of inverse interval length. The first two transfers, from the coefficient test to real \(z\) and then to a real split parameter near \(\eta_*\), therefore preserve the \(O(RM)\) negative log cost. The cube of \(G\)'s and the split subinterval can be fixed before the energy selection, independently of the target. The even branch at the resulting point agrees with the full simple first branch by uniform splitting. At the last interpolation both endpoints lie within one hundredth of the full analytic radius, so the disk of radius 16 stays inside that chart by the triangle inequality. The shrinking real interval of length \(c_*e^{-H_R}\) raises the cost to \(O(RM(1+H_R))\), as required.

The determinant lower bound together with the polynomial upper norm gives at least half of the \(M\) singular values above \(e^{-C R(1+H_R)}\) with the enlarged constant in the exponent. Passing from tested to full columns costs only the bounded projection norm and the restriction to an orthonormal coefficient subspace. It is important that a second perturbation for MA transports the determinant itself. Holomorphic control on \(|s|<16\) and the fixed real interval \([1,2]\) add only a constant factor to the negative log cost. There is no assumption that a previous singular vector survives this step. In (MA5) the combined perturbation in a fixed needed \(C^k\) norm has size at most a constant times \(N^{-a+1/4+1/16+k}\), which tends to zero for the stipulated choice of \(a\), also for complex \(|s|\le16\). The analytic conversion of the contravariant density to a cometric uses a nonsingular determinant near the positive real background. The transfer hypotheses therefore hold for that perturbation.

The optional path extension to an arbitrary fixed simple first background on the same torus uses a finite chain of analytic charts. If the current point is within \(\delta/100\) of its chart center and the next center is that close as well, then its distance to the next center is at most \(2\delta/100\). Interpolation toward the next center on \([3/4,1]\) leaves distance at most \(\delta/200\) from it. The complex disk has distance at most \(33\delta/100\) from the original center. Thus the iterative use of fixed-interval transfer is justified. That extension allows constants depending on the path. The open-set form used in MA does not need this additional extension.

## 5. Conversion to actual sums of times

Write \(D_R=R(1+H_R)\), \(T=T_E\) and \(J=\lceil C_2D_R\rceil\). In each of the two interior subintervals of length \(T/4\), choose \(J\) equally spaced target points on a slightly shorter interval. The mesh \(o(T/D_R)\) permits perturbation to distinct clock sums with gaps at least \(cT/J\). This holds for every sufficiently large \(R\) for the chosen list, uniformly over all the selected scales. All sums are positive, with no subtraction of clock times or application of a microscopic inverse. Each uses at most \(2T/\tau_{\min}\) elementary steps.

For a canonical argument \(s\) in one half of \([T,2T]\) use that half's nodes \(s_j\). Although \(s\) need not lie between the extreme interpolation nodes, it and all those nodes are in an interval of length \(T/2\), whose lower endpoint is at least \(T\). The exponential interpolation error at any energy \(\lambda\ge0\) is therefore bounded by
\[
           \frac{\lambda^J e^{-T\lambda}(T/2)^J}{J!}\le2^{-J}.
\]
The weights have absolute sum at most \(e^{C_3J}\) by the same factorial denominator estimate as above. For any polynomial \(P\) of degree less than \(J\) one has \(\sum_j a_j(s)P(s_j)=P(s)\) for both choices of the half, including at the midpoint. Thus applying the transpose interpolation map to a coefficient list preserves the moments on the **whole scale**, even if the original cancellation uses times from opposite halves.

With \(O(R\log R)\) canonical columns, the operator norm of the column error is at most \(C\sqrt{R\log R}\,2^{-J}\) by the spectral theorem. The interpolation map has norm at most \(C\sqrt{R\log R}\,e^{C_3J}\). If \(C_1\) is the exponent constant after the last determinant transfer, choose \(C_2\) large enough so the error is less than \(\tfrac12 e^{-C_1D_R}\). On the good canonical domain \(V\) this gives
\[
       \|\mathcal T_{\rm sum}P_R v\|
              \ge\tfrac12 e^{-C_1 D_R}\|v\|
              \ge \frac{e^{-C_1D_R}}{2\|P_R\|}\,\|P_R v\|.
\]
This proves injectivity of \(P_R\) there and a lower singular bound on its image in the correct Euclidean input norm. Choosing an orthonormal basis of the output and using the inverse **on this image** costs only \(e^{O(D_R)}\). Converting to the \(\ell^1\)-norm adds \(\sqrt{O(J\log R)}\), also absorbed. Zero total coefficient gives mean zero exactly. This verifies (VT4) without introducing a separate metric for each clock list.

## 6. Both sources of the mesh

For \(a=r-1\) and the ratios \(\xi\) to the first clock, the absolute average of the \(k\)-th nonconstant character on the box of side \(M_0\) is at most \(\prod_{i=1}^a\min(1,(2M_0\|k\xi_i\|)^{-1})\). Its integral over the ratio torus is \(O((\log M_0/M_0)^a)\) uniformly in nonzero \(k\), by invariance of Lebesgue probability under integer multiplication. A translated smooth nonnegative bump of support width \(O(\delta)\) and mean \(c\delta\) has absolute Fourier sum \(O(1)\) using the two-derivative estimate in the proof. Bounding the supremum over translations by this absolute sum makes the expected discrepancy estimate uniform over the entire circle. At \(\delta=M_0^{-a+\varepsilon}\) the exceptional probabilities are summable over dyadic \(M_0\). The resulting full-measure ratio set gives a full-measure set of positive clock lists by the change of variables consisting of the first time and the ratios.

A dyadic \(M_0\asymp T\) of sufficiently small fixed proportion keeps the noninitial clock contribution below \(T/2\), so the missing integer multiple of the first time can be chosen positive. The mesh is \(O(T^{1-r+\varepsilon})\). Its ratio to \(T/D_R\) is at most a constant times
\[
                    (1+H_R)R^{1-(1-\beta_+)(r-\varepsilon)},
\]
which tends to zero for a sufficiently small \(\varepsilon>0\) and \(H_R=o(\log R)\). This explains the strict upper inequality in (V1).

For \(\theta=2^{1/r}\) the degree is exactly \(r\) by Eisenstein. The algebraic integer norm of \(p+\sum_{i=1}^{r-1}q_i\theta^i\) gives (VT5) since all other conjugates have size \(O(\|\mathbf q\|_\infty)\) when the original value has magnitude below one. The rescaled lattice in Section 4 of the transfer note has determinant one and a uniform positive minimum vector length by this estimate. Its Voronoi cell contains a fixed-radius ball. The convex hull of an arbitrary point in the cell and a central perpendicular disk of that ball has volume a fixed positive constant times the distance to that point. The cell's unit volume therefore bounds the covering radius. For the indicated translated target the first \(r-1\) lattice coordinates are nonnegative and \(O(1)\) after rescaling. Taking \(M_0\) a small multiple of \(T\) makes the first-clock coefficient positive as well. The resulting mesh \(O(T^{1-r})\) is sufficient on the same scales. This argument does not require a different set of favorable determinants for the algebraic list.

## 7. Use in MA and scope

At \(H_R=\log\log R\) the scale \(D_R\) is comparable to the \(S_R=R\log\log R\) of MA. The canonical input columns, their determinant transfer along the metric packets and the spectral-window tests are selected before any actual clock list. At a fixed successful metric the actual sums and right singular directions can then be chosen anew for each eligible list. It is not necessary to intersect uncountably many residual sets. The successful sequence of \(R\)'s can be restricted to the tail where a particular list has its uniform mesh estimate.

The high part of any recovered output beyond energy \(R^2\) has norm \(O(e^{C D_R-R^2})\), since each actual time is at least one. This estimate on \(O(R\log R)\) columns still tends to zero in operator norm after a square-root column factor. It is negligible after multiplication by the fixed bounded first probe compared with the window lower bound \(e^{-R^{1/2}}\) in MA. Mean zero is exact, so the low projection is into the stated positive-energy space. Thus (VT4) supplies precisely the inputs and cost for (MA8), given (MA3). The subsequent error from truncating the chain rows at radius proportional to \(S_R\) can absorb the coefficient cost by a sufficiently large constant of proportionality. The bounds \(D\asymp R\log\log R\) and \(\ell\gtrsim R\log R\) then imply \(D^r\ell\gtrsim D^{r+1}\log D/\log\log D\) on the successful subsequence, which gives (MA2). I checked the use of the volume input in this deduction, without independently re-proving the separate high-window or comparison-device constructions.

One optional quantifier refinement follows from the same scales. For any **prescribed** nondecreasing \(L(D)\to\infty\), use
\[
             H_R=\min\{\sqrt{\log R},\sqrt{L(R)}\}
\]
for large \(R\), take \(S_R=R H_R\) and increase the final radius constant to at least one. The proof still gives \(R\log R\) directions at cost \(e^{O(S_R)}\), the packet estimates in MA are unchanged, and \(L(D)/H_R\to\infty\). For lists satisfying the corresponding mesh condition, including the algebraic and almost-every lists, the same growth proof gives
\[
                 \limsup_D\frac{|B_D(o)|\,L(D)}
                                      {D^{r+1}\log D}=\infty .
\]
Here the residual set may depend on \(L\). Countably many prescribed such rates may be handled by intersection. This observation alone does not establish a positive lower limit at the full logarithmic rate.

## 8. Finite numerical diagnostic

As a separate check of the clock conversion I took \(1,2^{1/3},2^{2/3}\), \(T=24\), nine canonical arguments and sixteen actual sums in each half. I selected nearest nonnegative sums to evenly spaced interior targets, verified distinctness and interval membership, and used 90-decimal-digit arithmetic on normalized time \(s/T\). For monomials of degrees zero through fifteen the largest observed interpolation discrepancy was \(1.26\cdot10^{-79}\). For all five translates of the fourth finite difference on the canonical grid, the largest moment residue through degree three after conversion was \(1.07\cdot10^{-81}\), including stencils crossing the midpoint. Sampling 251 values of \(T\lambda\) from zero to fifty gave largest exponential error \(4.33\cdot10^{-13}\), below \(2^{-16}\). These finite checks cover the interpolation identities and scaling only. The all-energy bound, the mesh asymptotics and the original metric variation are established by the arguments above.
