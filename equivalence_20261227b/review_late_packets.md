# Independent review of the Gevrey packets and the delayed three-dimensional threshold

**Verdict.** The [packet argument](six_late_packets.md) supports both the heat-product obstruction and the simultaneous lower estimates used in [SG6](six_late_three.md). I found one quantifier mismatch in the initial draft. After taking the residual intersection the proof guarantees \(\lfloor N/\log N\rfloor\) windows, while the first statement of (G2) asked for \(cN\). The author has corrected (G2) to the proved count. This is sufficient because the lower proof discards only \(O(\sqrt N)\) windows. I found no remaining blocking defect in the Gevrey estimates or the lower threshold.

## 1. The scalar problem and cyclicity

In the real even \(\pi\)-periodic subspace of the stated weighted Fourier algebra, the norm controls each finite smooth seminorm by \(\sup_n |n|^j e^{-\sqrt{|n|}}<\infty\). Symmetric trigonometric polynomials are dense by finite Fourier truncation. The small open ball is Baire and the positivity and power-series assumptions on \(a=1+\cos^2 x\,b\) can be met uniformly. The logarithmic derivative of \(ma\) in (G1) is odd and \(\pi\)-periodic, with zero mean. Its periodic primitive is even up to the constant of integration. The resulting \(m\) is positive, even and \(\pi\)-periodic. The factor \(m\) in the unweighted total-space volume follows from \(a^{-1/2}(m\sqrt a)=m\). The angular contribution of each nonzero Fourier index is bounded below by a positive constant times \(\delta^{-2}\), uniformly in a sufficiently small ball. The free involution gives the Neumann radial sector, and reflection about zero supplies the additional parity symmetry.

For \(X=\sin x\), direct differentiation gives
\[
            L_b p(X)=X p'(X)-a(x)(1-X^2)p''(X).
\]
In particular the first eigenvalue is 1 by the single interior zero and the vertical gap. With \(b=-c_0/(1+c_0)\), the polynomial coefficient is \(a(x)(1-X^2)=(1-X^2)(1+c_0X^2)/(1+c_0)\), so the successive iterates on \(X^2\) give the whole even polynomial span after adjoining the constant. This verifies nonvanishing of every even square coefficient at the reference. For any fixed index the zero test is analytic along the straight segment of \(b\)'s, by simplicity of the regular Neumann levels and analytic dependence on the fixed domain. Local sign choices disappear upon squaring. Every such coefficient is therefore nonzero on an open dense subset. Countable intersection supplies assertion 1. The argument does not give nonzero odd square coefficients, which vanish by parity.

## 2. Analytic approximants and the size of the perturbation

The uniform-family compactness statement holds for convergent sequences in the Banach ball. All fixed powers of the corresponding \(L_b\) on the heat family are uniformly bounded in \(L^2\) by the common positive smoothing time. Elliptic estimates on the reflected circle give precompactness in all fixed smooth norms. Testing the inverse heat bound on each finite spectral prefix first and increasing the prefix afterwards retains both the preimage norm bound and the distance from constants. This also covers emptiness of the family. Strict lower bounds for a finite list of index projections are open by the same sequential argument.

At a trigonometric base \(b\), the change \(t'=\kappa a^{-1/2}\) and its inverse are analytic on some strip around the real circle modulo their degree-one linear terms. The normalization of \(t\) gives \(t(x+\pi)=t(x)+\pi\), so the packet directions with even centers preserve both symmetries. The uniform real bound on \(t'\) permits a common upper bound \(C\) on \(|t'|\) in possibly different complex strips for each base. Vertical integration then gives \(|\operatorname{Im}t(x+\mathrm i y)|\le C|y|\). In the Fourier tail \(|k|\ge4CN\), the factor from a frequency \(n_j\le2N\) costs at most \(e^{2CN|y|}\) while the contour shift gains \(e^{-|k||y|}\). The remaining exponential tail hence has finite weighted sum with a constant depending on the strip, independently of \(N\). Below \(4CN\) each coefficient is at most one on the real axis. Summing all \(O(N)\) cosines costs at most \(C_b(1+N)^2e^{2\sqrt{CN}}\). Thus a single \(A_0>2\sqrt C+2\) makes \(\eta_N D_N\) converge to zero in the stated Banach norm for every analytic base. The dependence of the strip width on the base affects the starting index only.

The conjugated Neumann problem on the \(t\)-circle has a real analytic potential for this fixed base. Its eigenvalues are \(\kappa^2 n^2+O_b(1)\) by the bounded potential and min-max. Away from frequencies \(\pm n\), the diagonal inverse costs \(O_b(1/n)\) at large \(n\). Multiplication by the potential is bounded uniformly in the frequency weights of (P2) by the convolution inequality \(||k|-|l||\le|k-l|\). A Neumann series on the exterior frequencies yields (P2). The required reflected subspace has only one allowed direction at \(\pm n\), so normalization yields the signed \(O_b(1/n)\) approximation by the free cosine or sine. The gauge and all analytic Fourier estimates here are at the **fixed polynomial base**.

## 3. The leakage estimates (P4) and (P5)

The drift in (G1) makes \(L_N-L=\eta_N D_N Q\) exact in the original \(x\) coordinate, with no derivative on the high-frequency factor. The weighted \(L^2\) norm of \(D_N\) is \(O_b(\sqrt N)\), by orthogonality in \(t\) and bounded change of density. If one replaced it by the supremum bound \(O(N)\) in the first projection estimate, the required little-oh gain could be lost.

For a moving eigenvector with \(n\le N/16\), the fixed spectrum at indices \(i>N/8\) has separation at least \(c_b N^2\). The \(L^2\)-to-\(H^1\) bound on the fixed high resolvent is at most
\[
              C_b\sup_{i>N/8}
                 \frac{\sqrt{1+\lambda_i}}{|\lambda_i-\lambda_{n,N}|}
                             \le C_b'/N .
\]
The right side of the moving eigen-equation tested there costs at most \(C_b\eta_N\sqrt N(1+n)^C\). The polynomial is summable against the heat coefficient bounds of \(v_N\) and \(L_Nv_N\). Indices above \(N/16\) contribute \(O_b(e^{-c_b N^2})\) in \(H^1\) by those same heat bounds and uniform elliptic comparison. This proves (P4).

The resulting \(H_N-H_N^0\) error is \(O_b(\eta_N/\sqrt N)\). The fixed low projection through \(N/8\) is uniformly bounded on each fixed spectral Sobolev scale. Hence \(H_N^0\) has the required uniform smooth bounds, including reflection at the Neumann endpoints. Its high tail for the **base** operator above \(N/3\) is exponentially small: the inputs have the frequency localization (P2), their one derivative costs a polynomial in the index after reducing the localization exponent, and multiplication by the analytic coefficient functions preserves exponential off-diagonal decay. The separation \(N/3-N/8\) absorbs the polynomial factor and the number of modes in the low prefix.

For the remaining low expansion, self-adjointness in the moving measure gives the exact identity
\[
   (\lambda_{n,N}-\lambda_i)\langle\psi_{n,N},\psi_i\rangle_{b_N}
                =\eta_N\langle\psi_{n,N},D_N Q\psi_i\rangle_{b_N}.
\]
Here the denominator is at least \(c_bN^2\) for the selected windows and \(i\le N/3\). Even the supremum bound on \(D_N\) leaves \(O_b(\eta_N N^{-1}(1+i)^C)\), summable against the uniformly smooth coefficients of \(H_N^0\). Thus (P5) is \(o(\eta_N)\) with no additive polynomial error larger than the signal.

## 4. Moving windows and the Baire quantifiers

For a convergent sequence of admissible inputs the limit cannot have \(\cos^2x\,f_0'v'=0\) identically, since \(\cos x\ne0\) in the interior and the distance from constants is positive. Compactness therefore supplies the common lower bound on \(\|G_N\|_2\) whenever inputs exist. A fixed \(J\) captures a positive amount of norm in the Fourier coefficients with \(|k|\le J\), by a uniform first derivative bound. The positive-frequency copy translated by \(\cos(n_j t)\) has a factor \(1/2\). The other positive translates have total norm bounded by the summable inverse-square series in (P1)'s proof, made small by first fixing \(J\) and then taking the even spacing \(S\) large. The negative copies have distance of order \(N\) and combined error \(O_J(N^{-1})\). Reflection symmetry of the whole expression permits the use of the positive Fourier coefficients for the free Neumann projection. Indeed the two differentiated factors \(f_0'\) and \(v_N'\) both reverse sign under endpoint reflection.

On a fixed-size window, the free-to-base change costs \(O_J(N^{-1/2})\) after the \(O(\sqrt N)\) test norm is included. The moving eigenvalue shifts are \(O_b(\eta_N N^3)\) by the relative change in energy and volume forms. The gap to every other fixed level is at least \(c_bN\) there. Projecting the equation onto their complement and fixing signs gives an \(O_b(\eta_N N^C)\) eigenvector error; the volume adjustment is of the same permitted order. This proves the uniform lower bound at the moving projection. The product rule then gives
\[
        (L_N-1)(f_0 v_N)=H_N-
                    2\eta_N D_N\cos^2x\,f_0'v_N'.
\]
All window indices are \(O(N)\) and (P5) is uniform over their fixed count for this perturbation. Dividing by the largest \(|\lambda_{n,N}-1|=O_b(N^2)\) gives the asserted \(c_2\eta_N/N^2\), larger than \(e^{-(A_0+1)\sqrt N}\) eventually.

The strict projection conditions are open at fixed \(J,S,N\). The perturbation construction fixes \(J,S\) for each analytic base, then takes \(N\) large enough for \(\log N\ge2S\). Taking the indicated countable unions and intersections need not retain one common \(S\) along the final residual subsequence. It does retain at least \(\lfloor N/\log N\rfloor\) windows with indices between \(N/2\) and \(3N\). Since \(S>2J+2\), the separation in energy is at least \(c_b N\) by the quadratic Neumann eigenvalue estimate at the final fixed metric. The constant \(A=A_0+1\) was fixed uniformly. Each nonconstant real heat vector belongs to a tested family at some smaller rational smoothing time and a fixed positive rational distance from constants, with some integer preimage bound. If its product with \(f_0\) were in the heat range at the original time, the projected norm would be \(O(e^{-c_b\tau N^2})\), impossible. The finite-dimensional unit sphere of the selected positive even eigenfunctions fits in one tested family by bounded inversion on that finite span. This verifies the simultaneous heat-product assertion and the corrected (G2).

## 5. The lower obstruction at six and eight

With the even square cyclicity checked above, the pair span is the even space plus the single odd line \(\mathbb R f\), and the triple span is the whole radial sector by dense range of multiplication from the even to the odd sector. The six-factor pairing gives (G3) only on the pair input space. Testing against its entire even part yields \(f K O_R\subset E_{R+1}\) as claimed, without imposing parity on the discrete graph. In any dependence among \(K^a f K O_R\), cancel the lowest occupied heat power by injectivity. The leading odd input \(v\) would then give \(f K v\in\operatorname{ran}K\), impossible for nonzero odd \(v\) by the packet result. Thus (G5) gives \(\dim O_R=O(1+R)\) under a quadratic ball bound at the chosen center.

For a fixed even mode \(e_i\), the polynomial in Section 3 of SG6 has zero constant term and coefficient sum at most \(C_i 2^j\). All the other smooth multipliers, including the accumulation point zero, are separated from \(b_i>0\). Hence its image approximates the desired vector exponentially in degree in \(L^2\). The corresponding discrete polynomial is applied to bounded \(g^2\), and the lazy gap gives exponentially small exterior mass. Choosing the degree a sufficiently small positive multiple of \(R\) gives the asserted exponential tail of \(Ue_i\). The fifth compression on even inputs follows by applying \(U^*\) to (G3) and using injectivity. Consequently \(y_{i,R}\) approximates \(f e_i\) exponentially in \(L^2\).

Choose the fixed number of modes \(l>3C\) for the linear odd-dimension bound in SG6. The \(l(R+1)\) translated columns lie in \(O_{2R}\), giving the nonzero vector polynomial relation of degree at most \(R\). In the logarithmic multiplier coordinate its dominant-term envelope has at most \(R\) breakpoints. For \(R=\lceil C'\sqrt N\rceil\) the approximation errors are \(o(e^{-A\sqrt N})\) after taking \(C'\) large. Each discarded neighborhood of radius \((A+1)\sqrt N\) meets at most one spectral window for large \(N\), since the gaps are at least \(c_b\tau N\). The corrected count \(\lfloor N/\log N\rfloor\) dominates \(R\). On a remaining interval the normalized polynomial direction differs from one fixed unit vector by \(O(e^{-(A+1)\sqrt N})\), by summing the geometric ratio of the subdominant terms. The projected relation and the uniform bounds on \(\|y_{i,R}\|_2\) contradict (G2). This excludes quadratic or smaller growth at any one root. At order eight the propagated identity is on all triple inputs and the full rank recurrence of [SP](six_late_poles.md) gives exponential growth. The proof of the lower claims works for every positive time.

## 6. Compatibility of the order-two Gevrey class with the upper construction

The weight \(e^{\sqrt{|k|}}\) is submultiplicative on the frequency lattice. Inverting and taking the square root of \(a\) near 1, integrating the zero-mean periodic logarithmic derivative, and exponentiating give the required weighted-algebra bounds for \(m\) and the density factors, up to an inessential normalization and reduction of the exponent. Fixed derivatives cost an arbitrarily small reduction of that exponent. The ordinary derivative bounds \(C^{j+1}(j!)^2\) follow by maximizing \(x^j e^{-c\sqrt x}\). In iterating \(\partial_t=\sqrt a\,\partial_x/\kappa\), the factorial ratio in the induction for \(\partial_x^k\partial_t^{j+1}u\) is
\[
       \binom{k}{l}\binom{k+j+1}{l}^{-2}\le1
\]
when \(l\) derivatives hit the multiplier. The remaining ratio \(CB(C/B)^l/A\) sums to less than one for the stated choices. This justifies the Gevrey bound in arclength without an analytic coordinate assumption at the final metric. Optimizing the Fourier integration-by-parts order at a small multiple of \(\sqrt{|n|}\) gives the claimed stretched exponential. Subadditivity of square root then yields the weighted convolution estimate, and the diagonal inverse proof gives (G7).

For the three-dimensional placement the dyadic traversal has the asserted square-root displacement since an index interval of length at most \(4^j\) meets at most two consecutive aligned \(4^j\)-blocks, each a square of side \(2^j\). Thus the inverse spatial weights in the ray input bounds can be absorbed by (G7) with \(\rho\) sufficiently close to one. The two partial sums give the exact identity
\[
   (w_1-p_1)p_2+w_1(w_2-p_2)=w_1w_2-p_1p_2
\]
at each pair of spatial coordinates, where \(p_i\) is the one-coordinate geometric weight there. This verifies the redistribution used with the three copies. The remaining geometric and conditional steps use [the SL construction reviewed separately](review_late_poles.md). The long-step qualification belongs to the upper construction, with a finite rescaling available at a prescribed step. The packet lower bound and the upper regularity input refer to the same residual Gevrey family.
