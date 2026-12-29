# Independent review of the hidden filters, discrepancy and spectral blocks

I found no blocking error in [HP](end_projection.md), [the discrepancy theorem](end_defect.md) or [RB and RBO](end_rank_blocks.md). In particular the degree \(D^{1/8}\), the singular threshold \(e^{-C D^{2/3}}\), the spectral upper edge \(D^{-2/3}\) and the rank of order \(E^2\) for four-dimensional spectral shells all follow as stated. The projection and discrepancy results are conditional on a cubic comparison for the chosen source. The spectral block result tests particular implementations and does not exclude a general cubic comparison.

Three editorial points matter for integration.

* [The discrepancy note](end_defect.md) and [the dilation note](end_dilation.md) both use the theorem name ED and equation numbers starting at ED1. Distinguish the two names when citing both results.
* In RB §5 the direct diagonal variance statement is [Zelditch, Theorem 9.6(i), PDF p. 198](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=198). Theorem 9.7 on the following page gives the density-one subsequence version with no part (i) in its displayed statement. This version also suffices by uniform boundedness. The reference to Theorem 9.1 for Egorov is correct.
* In the interval version of RB, uniformity of the large-\(E\) threshold requires a common width envelope \(w_E=o(\sqrt E)\) and a common Hilbert–Schmidt bound. Equivalently the conclusion applies along every admissible sequence, with its own sufficiently large threshold. The exact \(k\)-level assertion is uniform over all the matrices at each sufficiently large \(E\) without any column norm bound.

## 1. Common transfer bounds in HP and the discrepancy theorem

The inputs are the exact-cost scales of [TX](focus_rank_lower_exact.md) and the truncation prior to normalization in [RP §3](focus_review_projection.md). The scale conversions for \(D=\lfloor d_0 K^6\rfloor\) with fixed \(d_0>0\) are
\[
 \begin{array}{c|c}
   \text{quantity}&\text{size in }D\\ \hline
   R=K^4,\ L_0\asymp R & D^{2/3}\\
   X=X_0 K^3 & D^{1/2}\\
   \sqrt R & D^{1/3}\\
   B_R\in(R^2,2R^2)&D^{4/3}\\
   \ell\asymp K^6 & D .
 \end{array}
\]
The raw columns in \(\mathscr W\) have suprema bounded by \(\|g\|_\infty^3\), and their number is \(O(K^6)\). After the coefficient map of norm \(e^{O(K^4)}\), the lazy gapped step bounds the exterior norm by \(C K^3 e^{C K^4}\rho^{L_0}\), with the root mass absorbed into \(C\). A large constant in \(L_0\) gives the claimed \(e^{-3K^4}\) accuracy. On the smooth side the outer times cost at least \(cK\) in the exponent, so \(X=X_0K^3\) gives the same accuracy for sufficiently large \(X_0\). These estimates prove (HP4) and the input estimates before (ED9).

For (HP5), eliminating the exceptional energy components and the constant by taking a kernel in the coefficient domain loses at most \(\ell/3+1\) dimensions. On the surviving domain the cut to energies at most \(X\) has minimum singular value at least \(1/2\), so the inverse normalization is at most \(2 e^{C_1D^{2/3}}\). Above \(B_R\) the normalized tail is at most \(4e^{-D+C_1D^{2/3}}\). There is no need to control the upper norm between \(X\) and \(B_R\), since normalization uses the whole output. The resulting isometry is mean zero with a negligible high tail on the scale \(e^{-\sqrt R}\) of (MA3).

The proof of [LP4 and LP5](focus_rank_lower.md) only uses those properties of the normalized columns. The degree of the translated dependence there is at most \(D=O(R^{3/2})\), polynomial in \(R\). The exceptional-energy count and variation are therefore polynomial, smaller than the available window count after the \(e^{2R^{1/4}}\) oscillation cost. The cubic hypothesis bounds the number of small singular directions by \(O(D)\). Its constant is independent of the small coefficient \(d_0\), whereas \(\ell\gtrsim K^6\). Thus choosing \(d_0\) small first leaves a fixed positive fraction of the columns. The target rank \(h=\lfloor cD\rfloor\) is justified uniformly for the tested filters.

The identity \(\chi_D^\perp\mathcal A B_0=0\) uses only \(L_0+\operatorname{prop}(\mathcal A)<D\). Since \(\mathcal A\) is reduced by the common measured projection, the physical block of its measured part is the negative of the hidden block. The approximation number inequality for multiplication on either side by bounded maps loses \(\|B_0\|\,\|G\|\), with logarithm \(O(D^{2/3})\). The normalized lower bound already paid only \(2\sqrt R=O(D^{1/3})\) and a fixed \(\|g\|_\infty\). This proves (HP6) and the corresponding transfer estimate (ED9) without a commutation assumption on the separate hidden operators.

## 2. HP polynomial degree and analytic consequence

The good rational denominator of TX satisfies \(q\asymp K^2\asymp D^{1/3}\). Every fixed listed time is a rational combination of the original two, with one fixed common denominator across the finite list. Distinct monomials of a polynomial in an independent pair give distinct rates. At degree \(r\le D^{1/8}\) their differences, after clearing denominators, use integer coefficients \(O(r)\). For a nonzero second coefficient the error in comparison with the reduced approximant is below \(1/(2q)\) once its magnitude is less than \(q/2\). Thus all rate gaps are at least a fixed multiple of \(D^{-1/3}\). This holds uniformly over the finitely many independent pairs, without a Diophantine condition at other scales.

Put \(n=(r+1)(r+2)/2\). At \(n\) bad energies spaced by at least one, the cofactor argument of [JI, (I1)](five_joint_filters.md) bounds the log inverse norm by
\[
        O(rX+n\log D)=O(D^{5/8}+D^{1/4}\log D)=o(D^{2/3}).
\]
Indeed deleting a rate and an energy costs \(O(rX)\) for the normalized determinant ratio by interlacing. The factorial, dimension factor and ordinary rate-gap products cost \(O(n\log D)\), with the energy-gap product at least one. The recursion permits a rate of zero. The bound contradicts the coefficient normalization because the evaluation vector would have norm at most \(\sqrt n\,e^{-D^{2/3}}\).

A maximal separated bad list has length \(<n\), with radius-one intervals covering its bad energies. The [Weyl remainder in frequency, equation (37)](https://sites.math.northwestern.edu/~zelditch/CDMNov22.pdf#page=15) is \(O(\omega^3)\) in dimension four. In energy units this gives \(O((1+X)^{3/2})=O(D^{3/4})\) directions in each interval of bounded energy width. This estimate includes multiplicity and is deliberately coarser than the main-term difference \(O(X)\). Thus the total cost is
\[
         O\big((a^2 D^{1/4}+aD^{1/8}+1)D^{3/4}\big).
\]
For a fixed small \(a\) the leading coefficient can be fitted into the domain budget and the other terms are \(o(D)\). The discarded low prefix costs \(O(1+b_0^2D)\), so the two choices can be made independently small. This verifies the uniform exceptional dimension in (HP7), allowing the actual exceptional subspace to vary with the polynomial.

The shifted Chebyshev polynomial has \(Q(0)=1\), all roots in \([\delta,1]\), and \(|Q|\le1\) on \([0,1]\). The denominator is \(\cosh(2n_0\operatorname{artanh}\sqrt\delta)\). Hence \(2n_0\sqrt\delta\sim(\sqrt b/16)D^{2/3}\) in HP. At measured \(x\le e^{-c_0\sqrt D}\), the product lower bound \((1-x/\delta)^{n_0}\) tends uniformly to one. With \(J=\lceil D^{1/6}\rceil\), the measured power loss has logarithm \(O(J\sqrt D)=O(D^{2/3})\), whereas beyond \(B_R\) the exponent is \(-\Omega(J B_R)=-\Omega(D^{3/2})\). The monomial count costs at most a polynomial factor even for the ordered noncommuting polynomial. Propagation \(2\nu(n_0+J)+r\) is below \(D/2\) for \(\nu\le2\).

Because the measured lower constant can be fixed before choosing \(A,b\), both outside errors can be made smaller than the transfer threshold after the factor \(2n\). In the noncommuting case this uses the two terms in the telescoping replacement of \(T p T\) by \(TE_D p E_D T\), with \(\|T\|\le1\). It never moves the projection through \(p\). For the commuting case the product of the individual powers in the filter controls every lower edge, and \(H\le\delta\) implies \(|x_l|\le(m\delta)^{1/\nu}\) for every \(l\). Removing a spectral set of rank \(<h\) would now violate (HP6). For either choice of \(\nu\), \(P_i^2\le mH\) in quadratic form, giving the simultaneous \(O(D^{-1/3})\) norm on the compressed subspace.

For an analytic germ the leading rate is unique by irrationality and separated from all higher nonzero rates by a positive gap. The exponential coefficient bound makes the divided remainder summable at a sufficiently large fixed energy, proving the leading-term estimate uniformly over all longer Taylor truncations. The degree \(r'=\lceil M D^{2/3}/\log D\rceil\) is \(o(D)\), while \(\log\|p_{r'}\|=O_F(1+r')=o(D^{2/3})\) as an upper bound. The Taylor tail inside the joint box is bounded by summing
\[
        C_F(s+1)(C_F B D^{-2/(3\nu)})^s,\qquad s>r',
\]
giving exponent \(-(2M/(3\nu)+o(1))D^{2/3}\). This longer test is obtained directly from the transfer proof, not from (HP2) at degree \(D^{1/8}\). Choosing \(M\) after the lower threshold proves the claimed exclusion for a nonzero fixed germ and for finite unions by multiplication.

## 3. The essential discrepancy and its shrinking spectral band

For the finite interpolation in [the discrepancy note](end_defect.md), the node set has \(N^2\) distinct points and
\[
         \sum_{v\in\mathcal A}v=(1+\xi)N^2(3N-1)/2 .
\]
As \(N\asymp m\) with fixed positive proportionality, \(\sigma\le e^{-c m^2}\). In (ED7) the first summand tends to zero by \(a\delta<-\tfrac12\log\rho\), and the second by this quadratic exponent. One may use any upper bound \(0<\rho<1\) on the lazy norm. The interpolation constant \(H\) is finite for the one fixed \(m\). No uniform estimate in the irrationality type of \(\xi\) is needed.

The required order of the replacement on a good shell can be written
\[
       B^k A^j-A^{j+\xi k}
           =\sum_{l=0}^{k-1} A^{\xi l} C B^{k-1-l} A^j .
\]
Only the suffix to the right of \(C\) must still have finite propagation. Its length is below \(8N<h-1\), so it maps the support of \(J\) inside the good shell. The original word cannot cross the outer cutoff. For \(h<l\le m\), both choices of \(s\) exceed every node by the imposed inequality on \(N\). The bound \(|(s-v)/(s+v)|\le e^{-2v/s}\) gives the factor \(\sigma\). Subtracting the cardinal interpolant loses at most \(2NH\eta\) in norm before division and again at most that much on restoration. The remaining replacement of the second step's even power has suffix propagation \(\le m\) within the wider shell. Thus \(\sigma+(4NH+m)\eta=2\sigma\), with the extra odd step covered by the one-site buffer.

For the exterior tail the constant part of \(Q^m\mathbf1_{\{d>R-h\}}\) contributes \(u_{R-h}^2u_R\) after projection, leaving the claimed two-term recurrence. The good-radius induction uses \(G(R)-G(R-k)\le k\). At a successful \(r\), \(G(r)\le Lr/a<r/8\), so linearly many radii in the middle half are bad. The fixed polynomial approximation \(C'\) has uniformly finite propagation. A separated sublist of the bad shells still has linear size, and the corresponding \(C'\)-images have disjoint supports in \(J_r\). This gives the singular bound \(\eta/2\) on the whole selected span by the single operator-norm approximation. One vector per disjoint large annulus gives the stronger essential norm \(\eta\) directly using \(C\). As \(C\) vanishes on \(\mathcal H_*^\perp\), restriction leaves the essential norm unchanged.

The derivation of (ED6) from TX is valid with the originally selected pair of clocks. Truncating the inner column map at \(e^{-C_2R}\) and composing with the \(O(K^2)\) outer maps costs \(O(K)e^{-C_2R}\) in operator norm and multiplies rank by \(O(K^2)\). The repeated raw columns can be identified in a rectangular list, combining duplicate coefficients at at most a polynomial cost, which is absorbed by a larger \(C_2\). A rank below \(c_2K^4\) before composition contradicts the isometry of rank \(\gtrsim K^6\) after (TR1). The inner times \(\gtrsim K^2\) make the tail through \(B_R\) negligible even after inversion. The lift bound uses \(\|g\|_\infty^3\) and a polynomial count. Those factors can be absorbed by one extra unit in the exponential coefficient for all sufficiently large scales depending on the comparison, so \(\eta\) can have the stated independence from the probe bound. At \(r=\lfloor\alpha R\rfloor\) the assumed upper bound on \(u_r\) would give the \(e^{-R}\) approximation forbidden by (LP4). The conclusion \(u_r\ge e^{-2(C_3+1)r/\alpha}\) follows since \(\alpha R\le2r\) eventually.

For the second spectral conclusion, (ED8) costs \(O(nD^{-3}/\sqrt u)=O_b(D^{-5/3})\) near zero, and \(2n\sqrt u\sim(\sqrt b/2)D^{2/3}\) away from the small interval. The forbidden low prefix costs \(O((\log D)^2)\) dimensions. The inverse normalization costs \(e^{O(jX)}=e^{O(D^{2/3})}\), and \(2(n+j)+L_0<D\) leaves a propagation gap. This verifies (ED9)–(ED10) with lower constants independent of the later choices of \(M,b\). On the indicated band,
\[
       \|P_i v\|\le\sqrt{2u}\|v\|,\qquad
       \|A^\xi v\|\le(2u)^{\min(1,2\xi)/2}\|v\|.
\]
The second estimate uses the scalar spectral measure of \(A\) and concavity when \(2\xi<1\). It gives exactly the exponent \(\min(1,2\xi)/3\) in (ED4), without requiring \(A\) to preserve this band. The range avoids the common kernel. Disjoint interval subsequences of \(S\) supply orthonormal vectors of discrepancy norm tending to zero, sufficient for the singular Weyl criterion for the self-adjoint discrepancy.

## 4. RB and RBO

For each column the phases at the selected \(k+1\) times are constrained by only \(k\) homogeneous equations. The right diagonal matrices in (B2) commute with \(\mathcal U(s)\) even for a repeated eigenvalue in an adapted basis. An interval width \(w_E\) incurs a phase error bounded by \(|t_j|w_E/\sqrt E\), uniformly in the common time shift. The map (B3) has the claimed norm and Hilbert–Schmidt bounds by Cauchy–Schwarz and the two normalization identities of (B2). There are \((k+1)^2\) terms for the rank estimate.

The oscillatory test in RB1 gives \(\asymp h^{-d}\asymp N_E\) vectors with a uniform Bessel bound. The positive Laplacian convention gives
\[
 L(A e^{iS/h})=e^{iS/h}\left(LA+
       \frac{i}{h}(A LS-2\langle dS,dA\rangle)
                 +h^{-2}A|dS|^2\right).
\]
Thus the stated transport sign is correct, and Duhamel turns an \(O(h^2)\) residual into an \(O(h)\) error. The shell projection loss is made small using the fixed interior energy and the factor \(2/(b-a)\). Most importantly, (B5) is used on the adjoint of each output component of (B3). The \(C_j^*\) then act *after* the localized observable, so arbitrary rapidly varying diagonal phases need no microlocal regularity. The vector bound \((k+1)^{3/2}\delta\) is sufficient in the Euclidean direct-sum norm. The Bessel estimate gives the lower Hilbert–Schmidt square \(cN_E\), and the uniform operator bound yields a positive fraction of singular values. The same conclusion survives the interval residual \(o(\sqrt{N_E})\) in Hilbert–Schmidt norm. Clipping large singular values inside reducing blocks changes rank by at most the size of an initial low-rank correction. The factor two loss in the admissible rank fraction suffices.

[The jet control lemma](../reconstruction_20261226/curved_review.md) permits variations with \(\dot\lambda=0\) and support off the point. The geodesic germ is unchanged, and the trace-free harmonic tensor in (B6) varies the desired directional derivative at each order independently of lower choices. The finite-difference determinant converges after division by the row and column powers of the time step. Rescaling the initial speed multiplies the resulting jet determinant by a nonzero factor, so no uncountable Baire intersection over \(a,b\) is needed. The local finite-dimensional translate space in the nongeneric necessity assertion is differentiation-invariant on a smaller interval by difference quotients. Its constant-coefficient equation gives local analyticity. Overlapping intervals along the complete geodesic continue the same exponential polynomial globally. Boundedness at both ends removes growing exponentials and positive polynomial degrees.

For RB §4, [ER](mixed_endpoint_rank.md) applies with cost parameter larger than the given \(o(E^2)\) log cost but still \(o(E^2)\), giving \(o(E^2)\) stable independent outputs in dimension four. The [MA input test](lead_mixed.md) uses positive times at least one. Truncating beyond \(T=C R\log\log R\) and dropping coefficients at most \(e^{-T}\) through that cut costs \(O((1+T)e^{-T})\) per vector, hence remains below the MA singular threshold after the polynomial column loss. For the strict inequality in (SP1) one may discard coefficients **at most** \(e^{-T}\) in this calculation. This yields the claimed superlinear count at every fixed sufficiently high lower cutoff.

For RBO, [Egorov's theorem](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=194) and [the diagonal variance estimate](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=198) justify the shell average at each fixed time. Weak mixing suffices for the final time average. [Liverani's contact-flow result](https://arxiv.org/abs/math/0303237) supports the strictly negative curvature example. The triangular kernel is normalized, has nonnegative Fourier transform and keeps the diagonal fourth-power sum. The fixed-\(T\) limit followed by \(T\to\infty\) yields (B8) without a growing-time Egorov assertion. The commutator of \(L\) with \(M_f\) has order one, so on an inner shell the exterior norm is \(O(\sqrt E/E)\), sufficient for the Hilbert–Schmidt lower bound. Simplicity gives at most \(k\) basis inputs per auxiliary block in (B7). The absolute sum estimate (B9) follows by Cauchy–Schwarz even with infinitely many blocks and bounded incoming and outgoing block degrees. It forces \(o(N_E)\) Hilbert–Schmidt pairing with \(A_E\). The common operator bound then converts the remaining squared norm into a positive fraction of singular directions.

An implication for the two other notes is worth making explicit. The residual tuples satisfying (ED2) of [the dilation criterion](end_dilation.md) are trace class by its summability argument. Compressing to \([5E/4,7E/4]\) inside a high dyadic shell gives an operator-norm error tending to zero. The remaining bounded-rank term and finite-energy fibres are forbidden by (B1) on the generic cyclic metrics of RB. Thus that sufficient three-coordinate construction, including its summable unbounded-rank corrections, does not cover these generic targets. This is a restriction on a measured matrix decomposition, not a dimension lower bound for unrestricted comparisons.
