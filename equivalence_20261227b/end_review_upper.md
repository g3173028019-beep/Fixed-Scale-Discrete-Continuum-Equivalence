# Independent audit of the smoothing profile and the shell dilation

**Verdict.** [EM and EM2](end_metric.md) and [ED and ED-S](end_dilation.md) pass. I found no gap in the endpoint argument, the quantifiers over arbitrary collections, the high-shell accounting or the assembly into a single comparison. The cubic branch of EM2 even admits a finite common bound on the requested norms when its numerical value is free. The original four-dimensional conclusion when the infimum is zero uses the stated convention of individual bounds.

I checked the arguments against [RX](focus_rank_metric_example.md), [FE](five_max.md), [FMU](five_mixed_upper.md), [FS](four_sharp.md), [RD](focus_rank_dilation.md) and [FU](focus_rank_upper_fibres.md). The checks below concern the analytic and geometric proofs. No finite computation is used to decide an infinite realization or a limiting exponent.

## 1. The quantifier in EM2

Fix one candidate of cubic growth. Take \(D=\lfloor aX\rfloor\) in (RX4), with \(a>0\) fixed and so small that
\[
 \frac{|B_{2D}(o)|}{\binom{D+2}{2}}\le X/2
\]
at the chosen large scales. For the tail map on \(V_X\), at most \(X/2\) singular directions can have singular value at most \(h_X/4\). Its squared Hilbert–Schmidt norm is at least \(X h_X^2/32\). Thus one of the original normalized eigenvectors \(v_i\) has exterior norm at least \(h_X/\sqrt{32}\) after multiplication by \(g\). The index, the scale sequence, \(a\), and the stationary tail constants can all be chosen independently of \(p\). With \(x=1-2/p\) and exterior mass at most \(C e^{-cD}\), Hölder gives
\[
 \log\|Uv_i\|_p\ge ca x X/2-X^{5/6}-O(1).
\]
Any bound at time \(s\) on that space gives the opposite estimate \(s C_0 X+O_{s,p}(1)\). The limit may be taken at each fixed \(p\) separately. The resulting constant \(ca/(2C_0)\) is common to every \(p>2\), including infinity. This verifies the positive lower slope even if some thresholds are infinite. A mere pointwise assertion \(S_U(x)>0\) for \(x>0\) would have been insufficient here.

For sufficiency let \(b_*=\inf_j s_j/x_j>0\) with \(x_j=1-2/p_j\). Take a single RX cubic model with \(\|Ue^{-bL}\|_{2\to\infty}=C_b<\infty\) at \(0<b\le b_*\). For an empty list use any finite \(b>0\). In fact
\[
                  \|Ue^{-bxL}\|_{2\to p(x)}\le C_b^x
                          \qquad(0\le x\le1).
\]
To see this, complexify, take a unit vector \(v\) of finite spectral support and a finitely supported test function \(g\) with \(\|g\|_{2/(1+x)}=1\). For \(0<x<1\) use the bilinear integral pairing of \(Ue^{-bzL}v\) with
\[
             g_z=\operatorname{phase}(g)|g|^{(1+z)/(1+x)}
\]
on \(0\le\Re z\le1\), giving value zero at a zero of \(g\). The scalar function is bounded and holomorphic in the open strip and continuous on the closed strip. On the two boundary lines the test norms are one in \(L^2\) and \(L^1\), respectively. Imaginary powers of the heat are unitary on the input. Three lines, duality and density give the claim, with the endpoints already known. If needed one can take \(C_b\) to be the complexified norm. Composition on the right with \(e^{-(s_j-bx_j)L}\) is contractive. This proves sufficiency simultaneously for every index, with upper bound \(\max(1,C_b)\), even for an uncountable family achieving the infimum. No compactness of the index set enters. When \(b_*=0\), the one fixed four-dimensional model in RX works for all \(s>0\) into \(L^\infty\), hence for all the requested pairs with individual bounds. The unconditional exclusion of dimension two also comes from RX.

## 2. Prescribing the thresholds in EM

The necessary convexity follows by interpolation of individual eigenvector norms and summability at any strictly larger time. This step alone gives no endpoint bound. The construction supplies the needed extra decay.

* The chosen real cosine directions are in the measured space by the separate signs in RX. The quadrant ellipse has area \(d_0\lambda+O(1)\) and boundary length \(O(\sqrt\lambda)\). Removing the fixed prefix gives \(H(i)=b_i\lambda_i+O_R(1+\sqrt{\lambda_i})\) uniformly, since \(b_i\) stays in a compact interval. The lower bound \(\lambda_i\gtrsim R+i\) has cutoff-independent constant. Only active low columns require a nonzero secondary cross vector, so their number is \(O(R)\) even though all ambient low modes enter the heat-density estimate.
* The main and second isometries have combined Gram \(C_1^2+D^2=I\). The first compresses the adjusted tuple and the second contributes zero, giving \(C_1(C_1^{-1}B^p C_1^{-1})C_1=B^p\). The adjustment has norm \(O(\epsilon^2)\) uniformly by (FE6), so it fits the strict positive margin in FMU. Both weights commute with the two restricted heats. The prescribed vectors are the actual \(C_1z,Dz\), with no division by a small coefficient.
* In the second array \(K\) is fixed before choosing \(\alpha\). Since \(Q_0=O_K(R)\) and \(l_i=O_K(\lambda_i)\), one can make \(2\alpha l_i\le \tau_*\lambda_i/8\). This leaves room in (EM7) for the factor \(C l_i\) and the shift \(\tau_* R/4\). The triangular inverse gives common coefficients at any fixed active depth. With \(\omega=e^{-\tau_*\lambda_i/2}\), the sum of product terms of total degree at least \(K\) is bounded by \(\sum_{d\ge K}(d+1)\omega^d=O_K(\omega^K)\). The entire polynomial part can be evaluated on all inputs before restricting to active rows, since ended columns are isolated on deleted rows. Its support stops at \(Q_0+v\). Above that row any contributing column has \(i\ge w\), proving (EM9) with the row norm bound alone.
* In (EM10) a motion edge changes \(w\) by at most two and the minimum by at most one. The first numerator changes by less than \(\gamma\). For fixed last two cell coordinates there are boundedly many depth pairs. At fixed depth only the first \(Q_0\) rows can sit on a flat portion of the first-coordinate function, followed by slopes at least \(\min(\zeta,b_-/d_0)\). The multiplicity is \(O(Q_0+1)\). Inverse mass costs at most \(C e^{H(w)+\zeta v}\), absorbed by (EM9). Thus (FE14) survives the square root of this multiplicity. The two sets of slots remain conditionally orthonormal in the same cell even though FE uses one covariance correction for their union. Orthogonality suffices for the lower bound and leaves the two heat motions commuting on the common channel decomposition.

On selected indices above the finite taper the second component has \(L^2\) norm \(D_i\) and supremum bounded by \(C D_i e^{H(i)}\). Its norm after smoothing at \(S(x)\), on the \(i\)-th unit eigenvector, is bounded uniformly in \(x\) by
\[
         C_R\exp\!\big[-\lambda_i^{3/4}+C_R\sqrt{\lambda_i}\big].
\]
Indeed \(xb_i-A(b_i)\le S(x)\) on the entire closed interval. The squares of these bounds are summable. The main component obeys (EM6) and has bounded \(L^2\) operator norm. Its bound at \(b_-\) into \(L^\infty\) follows by Cauchy–Schwarz and the active count. The strip argument of §1 for this component, followed by \(S(x)\ge b_-x\), even gives a uniform bound at all thresholds. The finitely many exceptional columns are bounded and may be handled separately. This proves attainment, including \(x=1\), with \(x=0\) immediate by isometry.

For the converse, in the rectangle \(N-Q_0\le i\le N\), \(N\le u\le N+Q_0\), the squared entries of the initial frame sum to at least one by the support bound and Bessel on the earlier rows. Hence one modulus is at least \((Q_0+1)^{-1}\). The corresponding depth-zero slot has inverse square-root cell mass at least \(c_R e^{H(N)}\). Conditional orthogonality gives the full vector restricted to this cell \(L^2\) norm at least \(c_R D_i\), excluding cancellation from the main slots. Hölder then gives the lower exponent \(xb-A(b)\) along \(b_N\to b\), since \(i=N+O_R(1)\). Taking the maximum over supporting slopes proves the whole prescribed profile. The construction does not assert that every model attains its thresholds.

## 3. High-shell counts and the low columns in ED

Write \(a_\xi,v_\xi\) as in ED. In each bin \(e^{-h-1}<a_\xi\le e^{-h}\) the weighted sum of the \(a_\xi\) is at most \(C e^{-h}(2+h)^3\). There are finitely many terms above one, giving absolute weighted summability. A single positive singular value \(a_\xi\le1\) forces \(E_k^3\le C(1+\log(1/a_\xi))^3\) by decreasing the strict threshold parameter to \(\log(1/a_\xi)\). The finitely many larger terms only change constants. This proves (ED3), and the total unweighted sum on \(j,k\ge J\) tends to zero. In particular every residual Gram expenditure and every high-high perturbation controlled by that tail can be made uniformly small.

The enlargement of each \(W_j\) for omitted initial columns costs at most the fixed number of initial columns times the probe count. For an unobserved low input the first retained shell cancels by (FE7). Any later shell differs by at least two base-shell indices from that input, so neither the fibre background nor an entry of \(Z\) survives there. Outside \(W_j\) only \(Y\) remains, with norm \(O(e^{-cE_j})\). Smooth decay of the whole column uses the actual shifted-energy ratio at least \(2R/(R+C_\Delta)>4/3\) for large \(R\). These checks establish both statements in (ED4) with constants independent of the eventual cutoff. The measured finite initial inputs are covered by the enlargement.

For ED-S a fixed near singular index \(l\) assigned to \(Y\) incurs
\[
       \sum_{E_k\le C(1+t)/\theta_l} O(E_k^3)
                       =O\big((1+t)^3\theta_l^{-3}\big).
\]
There are at most two near pairs per larger shell per probe, and the terms of a sublist of a singular expansion still have those singular values. Summing in \(l\) is legitimate with the stated inverse-cube condition. The complementary sublist on the block has norm at most \(C e^{-c E_k^{4/3}}\) by orthogonality. There are at most \(O(E_k^4)\) potential entries for the whole near list at that \(k\), including the diagonal shell. The resulting sum is
\[
        \sum_{E_k\le C(1+t)^{3/4}} O(E_k^4)=O((1+t)^3).
\]
Both sums use dyadic growth. Counting all integer energies instead would change the exponents. The sparse variant uses the identical geometric sum of \(E_k^\gamma\) over \(E_k\le C(1+t)^{3/\gamma}\). Combining two entry lists costs a threshold shift of \(\log 2\) by the triangle inequality.

## 4. Exact assembly and packing in ED

The argument of FU for the retained tuple \(D+B\) only loses \(o(1)\) of its uniform approximation margin, from the high-high compression of \(Y+Z\). This applies both to the polar terminal substitution and to the compression detecting each surviving constant background. For separated shells \(B_{jk}=A_{jk}-Y_{jk}\) has rapid norm decay. Thus the RD partner bound still holds. In its merged slots the error from the orthogonal complement of \(W_j\) is at most \(C\alpha_G e^{-cE_j}\) by (ED4). The radius term \(E_j\) is paid by this exponential after coarsening. When \(k_0>j+1\) the partner amplitude absorbs the cost exponential in \(k_0\) by decay faster than every inverse power of \(2^{k_0}\). The other tags cost only powers of \(E_j\).

Each singular-direction array can append at most \(\dim\operatorname{Sym}^2 V\) supplementary seeds to cover all multiplicities. The label count is \(O(E_j^2)\), and the constants in FS and RD depend on the number of seeds, not on their condition numbers. For one pair of right inverses \(c_u,c_v\), the unscaled contact of norm at most \(\kappa\) gives the rectangle
\[
       b_\xi R_j'^*\big[(\lambda/b_\xi)c_uc_v^*\big]R_k'
                       =\lambda u v^* .
\]
The symmetric slot block supplies its transpose. The diagonal-shell version uses signed eigenvalues with only one Gram charge. Individual entries have scalar heat actions in distinct slots and cost \(b_\xi\) on each involved spectral coordinate, once on a diagonal entry. No off-diagonal Gram contribution results. The preexisting budget leaves at least \(\delta/4\) per input, and \(\sum b_\xi\le\delta/8\) on a sufficiently high tail. The remaining diagonal filler commutes with both heats even if the weights vary throughout each fibre. The contraction sends the distance estimate in (ED4) to the corresponding estimate relative to the weighted seed space. One ordinary shell array with the true energies suffices for this filler.

A single RD array without partner tags has all coordinates \(O(E_j)\), bounded multiplicity and a common terminal tile. Thus a singular direction and both sides of its contact fit a cube of dyadic side \(O(E_k)\) with \(k\) the larger shell index. A scalar entry fits a fixed cube. For \(t_\xi\le t\) and \(t\ge1\) one has \(a_\xi>e^{-t}\), so (ED2) bounds the sum of cube volumes by \(C'(1+t)^3\). Each dyadic \(t_\xi\)-group is finite. In decreasing side order every previously occupied cube is a union of aligned cells at the current side. The volume inequality leaves at least one whole free cell, proving the packing with radius \(O(t_\xi)\). No internal edge is stretched. After the final coarsening the slot count stays bounded. The product of inverse square-root mass and the new piece amplitude is at most
\[
                    C e^{-(1/2-C_2/J_0)t_\xi}\|z\|.
\]
With \(J_0>4C_2\) this proves the necessary uniform localization independently of the singular direction or the shell containing the smaller input. The full input norms of the prescribed vectors decay rapidly by (ED4).

All these arrays use the same fixed alphabet for the cell moments. The RD covariance completion is valid for noncommuting effects, and every actual adjacent-cell move belongs to the allowed mean support. The two auxiliary actions may fail to commute off the measured space. The ordered adjoint product at each time \(2\sum_a k_a\sigma_a\) supplies positivity and the strict complement bound while preserving the common killed discrepancy. The two constructions therefore have the advertised different hidden commutation guarantees. Neither test implies a cubic upper bound on unrestricted smooth records.
