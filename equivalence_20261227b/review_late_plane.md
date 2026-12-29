# Independent review of the upper construction for six and seven observations

**Verdict.** I found no blocking error in the upper bounds of [SL](six_late_plane.md). The model gives a single reversible positive semidefinite transition with the exact complete first band, bounded observed labels and uniformly bounded jumps on a separated planar subset, at each sufficiently long fixed step. The required propagation identity holds on the whole pair space. It need not hold on the third space. I checked how the earlier finite-rank line theorem applies through order five but did not repeat its construction. I have not audited the separate lower-bound chapter here.

There is one useful precision in the spectral estimate of SL Section 4. The bound \(e^{-\tau\lambda_2}\) is for the \(C\) and active \(Z\) channels and the zero channels. On the extra conditional-mean and \(Y\) directions the bounds are \(b/2\) and \(b^2/2\), respectively, directly from the chosen \(B\). All are strictly below \(b\). Reading the phrase “additional channels” as every vector off the band would give a stronger estimate than the proof supplies. The necessary cutoff conclusion is unaffected.

## 1. Source and the two reached spaces

The differential equation \(X''=(c-1)X-2cX^3\) gives real analytic continuation at the turning points. Uniqueness with zero derivative makes the extensions even there. The weight \(w=(1+cX^2)^{-1}\) is positive, real analytic and even across those endpoints. The reflection at \(B\) combined with the half-period torus translation is free, even in dimension two. The ratio of the fiber inverse metric to the flat one is \(\delta^{-2}w^{-2/(d-1)}\ge\delta^{-2}>1+c\), so no mode having nonzero fiber frequency can enter the first cutoff.

In the remaining radial space,
\[
             X''+(w'/w)X'=(c-1)X-2cX^3-2cX(1-X^2)
                                      =-(1+c)X .
\]
Thus (S1) has the correct sign. The unique interior zero and the Neumann endpoint conditions put \(X\) on the simple first positive line. Reflection about \(0\) is a radial symmetry reversing this line. The even extensions at the endpoints remain even under the radial heat flow.

For each finite spectral projection of \(f^2\), positive powers of \(K\) approximate that projection by polynomial approximation in the multiplier with zero constant term. This is valid even as eigenvalues accumulate at zero, since the projection onto a single nonzero isolated multiplier can be selected by a continuous function vanishing at zero. Consequently the closed span includes the unit and all spectral partial sums of \(L^j f^2\). The latter converge in \(L^2\) because \(f^2\) is smooth on the closed manifold. The leading coefficient \(c k(k-1)\) for degree \(k+2\) in the image of degree \(k\) is positive for \(k\ge2\). Induction supplies all even polynomials. Strict monotonicity of \(X\) on the open interval makes the even polynomials dense in the even \(L^2\) space. In particular every \(h_i\) is nonzero.

The reached pair space is the even subspace plus precisely the line \(\mathbb R f\). The compression of \(M_f\) to this space maps the even subspace into that one line and the remaining line into \(\mathbb R f^2\). Its rank is at most two, satisfying the finite-rank hypothesis of [LF](five_line_positive.md). The propagated pair space is infinite, which already excludes a finite comparison at fourth order by Gram rank. On the third insertion multiplication by \(f\) has dense image from even to odd functions: an odd function orthogonal to that image is killed by \(f\), hence vanishes. Heat has dense range on the odd space. The whole radial \(L^2\) is therefore the third space, even though the pair space misses all higher odd lines. None of these statements requires spectral simplicity outside the radial sector.

For (S2), conjugation by \(\sqrt w\) gives the stated periodic analytic potential. It preserves the Neumann condition at both ends since \(w'=0\) there. In the doubled interval the unperturbed Fourier frequencies are \(\pi k/(2B)\). The difference of the perturbed radial eigenvalue and its free square is bounded independently of the index by min-max. The inverse outside \(\pm n\) thus has norm \(O(1/n)\). The exponential weight based on \(||k|-n|\) has ratio at most \(e^{\eta|k-l|}\). Weighted convolution by either the potential or \(f\) is uniformly bounded for small fixed \(\eta>0\). The Neumann solution on the other frequencies has the required weighted norm and agrees with the actual one by uniqueness in ordinary \(L^2\). Applying Cauchy–Schwarz between two such weighted sequences gives the exponential factor in the difference of their indices. The shifts \(2i,2j+1\) only change the constants and decay rate in (S2).

## 2. The two systems of slots

In the ray construction the normalization of \(w_{ji}\) is a sum over \(j\) at fixed \(i\). It gives \(\sum_jW_j=I\), and \(c_\rho\rho^{|i-j|}\le w_{ji}\le\rho^{|i-j|}\). In (S5) the inverse diagonal is used only on vectors for which it is defined. For \(d_j\) the bound on the complementary scalar sum for \(i\le j\), squared and divided by \(w_{ji}\), is \(O(\rho^{j-i})\). Multiplication by \(O(\rho^{4i})\) and summation give \(O(\rho^j)\). The portion \(i>j\) is bounded by \(C\sum_{i>j}\rho^{4i-(i-j)}=O(\rho^{4j})\). For \(a_j\) the same estimate follows without division. For \(c'_j\) the squared summands are \(O(\rho^{3|i-j|})\), which sum uniformly. All these constants are independent of the chosen step time.

The Krylov differences generated by an initial block of size at most three have dimensions at most three, since passage to the next initial span adds at most one new power on each initial vector. Self-adjointness gives tridiagonality. The vector \(a_j\) sees every positive even eigenline by the preceding cyclicity, so each \(O_j\) can indeed be taken unitary onto its block coordinates. Commutation of \(W_j\) with \(T\) gives intertwining on each ray. Duplication by an isometry \(D\) preserves the isometric budget and positive semidefiniteness. The two assigned values of \(l\) have pullback \(O_j a_j\). Hence their difference from the input image of \(h\) is killed exactly by the duplicated motion, with no small-error term.

The contribution of the two possible ray copies at \((j,0)\) is the telescoping expression of the text, equal to \(\xi p_jh\). The first block of its own ray gives \(Q_{j,0}^*b_j=\sqrt{\xi/2}\,W_j^{1/2}c'_j=A_j\). The incoming copies do not enter this latter equation.

In the common system, the moving centers for \(2q\le m<4q\) remain in the quadrant. They reach within one step of the next parent at the end of that scale. The first move from singletons to squares also has displacement at most one in supremum distance. In the first phase the fixed second coordinate is a positive odd multiple of \(q\), and in the second the fixed first coordinate is a positive odd multiple of \(2q\), before restoring the shift. This bounds the number of possible scales at each location. At a given scale the candidate centers are within \(q\) in both coordinates, and the moving coordinate determines the level on its phase. This proves the uniform slot count.

The orthogonal compression of \(J\otimes I\) to the sum of level-dependent step spaces is positive semidefinite and has norm at most \(\|T\|\). The functions constant in the second coordinate form an invariant copy, since every partition contains the constant. Only intersecting cells of consecutive partitions are coupled by tridiagonality. Duplication moves an individual copy by at most one further step. For the common level-zero pair the pullback of \(l\) is \(a_{jk}\). Its second coefficient satisfies
\[
          \frac{d_{jk}}{\sqrt{\mu_{jk}}}
                    =\frac{\xi\rho}{\sqrt\chi(1-\rho)}\|h\| .
\]
Thus no large coefficient is introduced far down the column. The total coefficient in \(Q_{jk}^*l_{jk}\), including the ray contribution, is
\[
        \chi\mu_{jk}+\xi p_j(\rho^k-\rho^{k+1})=\mu_{jk}
\]
also at \(k=0\). The two systems have orthogonal budgets adding to one. This verifies all three identities (S3), (S4), and \(\|S\|\le\|T\|\).

## 3. The local probability laws and entry signs

After padding to a fixed dimension, all target third tensors have uniformly bounded coefficients and are invariant under the indicated parity. Select a fixed finite spanning list of symmetric cubes of unit vectors and a fixed linear right inverse for their coefficient map. This gives uniformly bounded expansion coefficients, including for zero targets. Assign each unit line a fixed positive probability, with total below \(1/2\). Divide its expansion coefficient by that line probability to prescribe its conditional third moment. A scalar law on \(r,-1/r\) with probabilities \(1/(1+r^2),r^2/(1+r^2)\) has mean zero, variance one and third moment \(r-1/r\). The bounded required moments keep \(r\) and both positive probabilities uniformly away from zero, and \(r\) bounded above.

The residual covariance \(I-\sum_\nu p_\nu v_\nu v_\nu^\top\) dominates \(I/2\). If its eigenvalues are \(s_j\) in dimension \(k\) and the remaining probability is \(p_*\), use the two signs of each eigenvector with amplitude \(\sqrt{k s_j/p_*}\) and probability \(p_*/(2k)\) each. This fills the covariance exactly, with zero third moment. Averaging the entire law with its parity image preserves all specified moments, including repeated indices. Keep duplicate outcomes distinct. This gives the same finite outcome count, uniform amplitude bound and common positive conditional probability floor independent of \(\tau\).

For the one-coordinate cell chain, the symmetric counting matrix has off-diagonal \(p\sqrt\rho\), diagonal \(1-p-p\rho\) away from zero and \(1-p\rho\) at zero. Its lower bound \(1-p(1+\sqrt\rho)^2>0\) proves positive semidefiniteness. For vectors vanishing at zero the upper bound \(1-p(1-\sqrt\rho)^2<1\) follows by the same adjacent-cell estimate. The two-dimensional span with the stationary vector transfers this upper bound to the orthogonal complement of constants. Tensoring and taking a fixed power preserve both positivity and the gap. That power can cover all displacements used by \(S\), independently of \(\tau\), with a uniform positive counting lower bound on those displacements because of the fixed holds and fixed geometric ratios.

With \(b=e^{-\tau\lambda_1}\) the power \(N\) in the last mean motion can depend on \(\tau\). One has
\[
            \|B|_{1^\perp}\|
               \le(1-b/4)b/4+(b/4)\|B_0|_{1^\perp}\|<b/2.
\]
The \(Y\) channel has just one designated value \(b\), with its other norm below \(b^2/2\). The even and high odd channels have norms at most \(e^{-\tau\lambda_2}<b\), using the second positive radial energy. Remaining directions have zero action. Thus the entire specified spectral projection is exactly the band.

Let \(p_{x'}(\omega')\) be the conditional destination probability and let \(C,Z\) denote the corresponding column labels. The term of a normalized high matrix \(H_{xx'}\) in the transition entry is
\[
        p_{x'}(\omega')\sqrt{\mu_{x'}/\mu_x}\,
                        (C,Z)^\top H_{xx'}(C',Z').
\]
Division by \(B_{xx'}p_{x'}(\omega')\) therefore gives the denominator \(\widehat B_{xx'}\) in SL, with the correct mass direction. Wherever a high term is present, including within a cell, the old fixed-power fraction supplies \(\widehat B_{xx'}\ge c_0 b\). On the other allowed pairs only the mean term and \(bYY'\) remain. The uniform bound for the departure from one is \(C b+C'e^{-\tau(\lambda_2-\lambda_1)}\), tending to zero for large \(\tau\), even if \(N\) grows. The normalization and zero conditional means give row sums one. The label-coordinate action proves reversibility and positive semidefiniteness separately from entrywise positivity. For any one chosen step the finite propagation and the placement of the fixed number of outcomes give the requested bounded jumps and positive separation.

## 4. The propagation identities through seven positions

The high odd image \(Uo_j\) need not obey a common supremum bound over \(j\). These vectors are auxiliary \(L^2\) coordinates. The only nonconstant observed label is \(Y\), which is uniformly bounded. Orthogonality of the conditional channels makes the indicated \(U\) a unital isometry on the entire radial space and \(PU=UK\). For \(Y^2\) the conditional mean equals one, the \(Y,Z\) coefficients vanish by parity, and the normalized even coefficient vector equals \(l\). The unused complement is killed, and \(S(l-Qh)=0\) proves the square propagation identity.

For \(v\in E\), the \(Y\) coefficient of \(YU v\) is the constant \(\mu_x^{-1}\langle l_x,Q_xv\rangle=\langle h,v\rangle\) on every cell. It therefore propagates without any additional averaging error. Its active \(Z\) coefficients equal \(\langle A_j,v\rangle\), and the mean and even coefficients vanish by parity. Hence (S7) holds on \(E\), and also on \(1,f\) by the first-mode and square identities. This is precisely the full pair space.

To verify the central gap, take either half of a six-letter word, reversing the right half by self-adjointness. Starting from the outer endpoint, after propagating its first two insertions by their respective positive waits one has exactly the image of a smooth vector in \(\mathcal R_2\). That space is heat invariant. The next multiplication gives \(Uv+d\), with \(v\) the corresponding smooth triple and \(d\in\ker P\), by (S7) and \(PU=UK\). For the two halves the central pairing at any \(k\ge1\) is therefore
\[
           \langle Uv+d,P^k(Uv'+d')\rangle
                   =\langle Uv,P^k Uv'\rangle
                   =\langle v,K^k v'\rangle .
\]
One central wait suffices. This avoids assuming (S7) on the larger third space. For seven positions, the all-\(f\) entry is zero by the sign involution on both sides. On sites the involution permutes the paired conditional outcomes with their probabilities unchanged. It fixes means and even labels and negates the two odd channels, hence commutes with the whole step, including the zero complement. An insertion of the unit reduces the length by summing adjacent waits, or by stationarity at an endpoint. Multilinearity proves all seventh-order entries. A constant metric rescaling \(g\mapsto c g\) replaces the effective time by \(\tau/c\), so a sufficiently long effective time can be obtained at any one prescribed positive step without a change of the discrete separation.
