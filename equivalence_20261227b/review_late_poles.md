# Independent review of the delayed obstruction at orders six and eight

**Verdict.** I found no blocking defect in [the plane construction SL](six_late_plane.md) or [the analytic pole proof SP](six_late_poles.md). At every sufficiently long fixed step for this source the least positive dimensions are one through five insertions, two at six and seven, and infinity from eight onward. The two lower changes apply at every positive step already, by fixed integer powering. The six/seven upper uses sufficiently long time or an appropriate finite metric rescaling. Section 2 gives an independent lower proof using MP, while Section 4 checks the stronger direct pole identity.

## 1. Source, parity and cyclicity

In [SL](six_late_plane.md) the circle has length \(4B\). The even reflection at \(B\) combined with a half turn in an angular coordinate is free and isometric. Reflection at zero commutes with it modulo the period, since the two possible compositions on the first circle differ by \(4B\). The weighted radial measure is proportional to \(w(s)\,ds\) because the \((d-1)\) angular factors have volume scaling \(w\). Nonzero angular frequencies have Rayleigh quotient at least \(\delta^{-2}\) by the vertical energy and \(w\le1\), and passage to the invariant subspace cannot lower that bound. The radial sector has Neumann ends. Directly,
\[
     X''=(c-1)X-2cX^3,\qquad (w'/w)X'=-2cX(1-X^2).
\]
Thus \(LX=(1+c)X\). Its one interior zero and the separated Neumann problem give the simple first positive mode, strictly below the nonradial spectrum. The real normalization \(f=X/\|X\|_2\) changes only a constant factor in every scalar product-domain test.

The distinction among the square, pair and triple spaces is essential. Positive heat translates of \(f^2\) contain its individual spectral projections in their closed span, by polynomial density away from the zero multiplier and absence of a heat kernel at multiplier zero. Since \(f^2\) is smooth, every \(L^j f^2\) belongs to this span by spectral truncation. In the even polynomial recurrence the coefficient added at degree \(k+2\) from \(X^k\) is \(ck(k-1)\) for \(k\ge2\). The constant is the zero-energy projection, so successive elimination gives every even polynomial, dense in the whole parity-even sector. In particular the coefficient \(h_i\) is nonzero for every even positive radial eigenline. The square is not cyclic on the full radial space. Pair states also include the odd vector \(f\), from the unit and probe, and no other odd line. The adjoint of multiplication by \(f\) from the even sector to the odd sector is the same multiplication from odd to even and has zero kernel because \(f\ne0\) almost everywhere. This proves density of its range. One further positive heat propagation has dense range there as well. Thus the closed triple span is the radial space. Every nonradial component stays absent at every order.

Within the pair space, multiplication by the odd probe after compression has range in \(\langle f,f^2\rangle\). This is precisely the finite-rank case of [LF](five_line_positive.md), proving the line upper through five. The infinite even pair rank already excludes every finite state space at order four, independently of the placement dimension.

## 2. A lower argument directly from the elliptic-period theorem

Here is a short route to the two changes in dimension, independent of any more explicit calculation of pole residues. It uses [MP](general_metric_period.md). The scalar variable in that theorem can be taken to be \(X\), whose squared speed is the squarefree quartic \(q(X)=(1-X^2)(1+cX^2)\). Its zeros are \(\pm1,\pm\mathrm i/\sqrt c\), distinct for \(c>0\), with simple physical endpoints. The closed scalar space is all radial \(L^2\), since \(X\) is one-to-one on the Neumann interval. Choose a fixed integer \(m\) large enough that \(K=e^{-m\tau L}\) has
\[
       D_*=\dim\{u\in K L^2_{\rm rad}: f u\in K L^2_{\rm rad}\}
                                                           <\infty.
\]
Every required record at this step is a record at the original step using multiples of \(m\). The chain step becomes \(P^m\) and still has bounded jumps, with bound at most \(m\) times the old one. An odd \(m\) can be used if preservation of the original closed cutoff under powering is desired.

Suppose the six-factor records agree at this chosen step. In this paragraph write \(P\) for the powered step, \(Y\) for the probe and \(U\) for the triple-space isometry. To construct it, take the span of all positive-terminal-wait halves through three insertions. Their pairings use at most six insertions, with the two terminal waits added at the join. Denseness just proved gives \(PU=UK\) on the full radial space. The same half-word construction with one more factor on an input of length at most two gives
\[
               P M_Y Uv=U K M_f v\qquad(v\in\mathcal R_2).
\]
This uses boundedness to pass from the dense pair combinations to their closure. There is no claim yet of the propagated identity on an arbitrary odd input.

Let \(h_y\) be the evaluation rows of \(U\), and \(E_k^+,E_k^-\) the spans of their smooth parity-even and parity-odd projections over a radius-\(k\) ball at a fixed root. The two projections are taken in the original smooth radial space, with no required microscopic symmetry. The adjoint identities imply
\[
        K E_k^\pm\subset E_{k+1}^\pm,\qquad
                        f K E_k^-\subset E_{k+1}^+ .
\]
Indeed the second identity tests the input against every even function, all of which lie in \(\mathcal R_2\), and \(M_f\) exchanges the two smooth parities. Writing \(d_k^\pm=\dim E_k^\pm\), for finite balls this gives
\[
                      d_{k+1}^+-d_k^+\ge d_k^- -D_* .
\]
The reason is that if \(u\in K E_k^-\) has \(fu\in K E_k^+\), it belongs to the common heat domain defining \(D_*\). The odd dimensions tend to infinity because the rows are total and the graph is connected. For an odd powered step, connectivity follows from simplicity of its stationary eigenvalue, guaranteed by the original complete cutoff. Thus \(d_k^+/k\) tends to infinity by telescoping. Linear growth on a separated line is impossible. This proves the six- and seven-order lower bound in SL using only MP at a sufficiently large fixed multiple.

At order eight the same pairing gives \(P M_Y U=U K M_f\) on the full radial space by using a fourth insertion on every dense triple input, with its norm certified by pairing four with four. The unital isometry now yields all scalar words. MP excludes every separated bounded-jump realization in finite Euclidean dimension. The argument requires no additional delay choices beyond the original arbitrary strictly positive integer gaps.

## 3. Checks of the plane construction

For (S2), conjugation by \(\sqrt w\) preserves the Neumann boundary condition because \(w'\) vanishes at the ends. The potential \((\sqrt w)''/\sqrt w\) and \(f\) extend analytically by periodic reflection. At high Neumann index \(n\), the free Fourier levels outside \(\pm n\) are separated from the eigenvalue by at least a constant times \(n\), by the bounded-potential min-max estimate. The weighted norm of convolution by the potential stays bounded because
\[
            \big||\,|k|-n|-|\,|j|-n|\big|\le |k-j|.
\]
The weighted Neumann-series solution on the outside modes is unique also in the ordinary norm. Combining the two exponential frequency weights with the decaying Fourier coefficients of \(f\) gives (S2), with a possible reduction of the exponential constant. This estimate uses the analytic one-dimensional operator only.

On the \(j\)-th ray, the norm bounds for \(a_j,d_j,c'_j\) follow by the stated geometric sums. In particular for \(i>j\) the contribution to \(\|d_j\|^2\) is at most \(C\rho^{4i-(i-j)}\), summable with total \(O(\rho^j)\). For \(i\le j\) the complementary sum of the diagonal weights has size at most \(C\rho^{j-i}\), leaving \(O(\rho^{j-i+4i})\) after division and squaring. The strict nonvanishing of every \(h_i\) makes \(a_j\) cyclic, so the block tridiagonal representation starting with the span in (S5) is exhaustive. The initial list need not have rank exactly three.

The duplication factors cancel as required. The squared-budget share of each ray is \(\xi W_j\). The outgoing correction from its own first copy subtracts \(\xi\sum_{s\le j}(W_s-p_s I)h\), and the incoming copy adds the sum through \(j-1\), leaving \(\xi p_jh\) at \((j,0)\). The factor in \(c'_j\) compensates for both the ray budget and the one-copy normalization, yielding (S4). For the common Jacobi system the step-function compression preserves the subspace of functions constant in the second coordinate at each level. The remaining slot mass contribution after duplication is
\[
     \big(\chi\mu_{jk}-\xi p_j\rho^{k+1}
                      +{\bf1}_{k>0}\xi p_j\rho^k\big)h.
\]
At \(k>0\) it equals \(\mu_{jk}h\). At \(k=0\) it needs exactly the ray contribution just computed. The pullbacks of the copy pairs equal the original input coefficients of \(h\), so the differences are killed by \(S\) and \(\|l_x\|\le C\sqrt{\mu_x}\) follows from the common geometric ratios. Shifts of the duplicated rows are by at most one. In the moving-square layout one coordinate determines the dyadic scale by its odd multiple, the other determines the depth at a possible center, and the number of possible centers at that scale is bounded. Adjacent-level overlaps have bounded displacements, including at a merge. Thus both local multiplicity and propagation are uniformly bounded.

The prescribed conditional third tensors are uniformly bounded. Fixed small line probabilities in a basis of symmetric cubes leave a positive definite covariance remainder. A centrally symmetric finite distribution realizes that remainder after dividing by its remaining probability, and symmetrization preserves exactly the requested two triples. The resulting number of outcomes and label bounds can be fixed before \(\tau\). The biased mean transitions and their powered mixture give the stated lower bound on symmetric counting entries on every required displacement. The mean complementary norm is at most \(b/2\). The bound \(C b+C e^{-\tau\lambda_2}/(c_0 b)\) then proves entrywise positivity for all sufficiently large fixed \(\tau\). The upper bound depends on the next **radial** energy, which is strictly above \(\lambda_1\), regardless of any extraneous fiber modes of the smooth source. The atomic cutoff through \(b\) is precisely \(1,Y\).

For \(v\in E\) the local identity \(Q_x^*l_x=\mu_x h\) gives a constant \(Y\)-coefficient \(\langle h,v\rangle\) at every cell. The normalized odd coefficient at \((j,0)\) is \(\langle A_j,v\rangle\) by (S4), and all other active coefficients vanish by parity. The square identity follows separately from \(S(l-Qh)=0\). Thus (S7) holds on all pair inputs. A positive central wait removes the triple defect in \(\ker P\), with even one step enough by reversibility. Seven nonconstant scalar insertions give zero by the common sign symmetry, and any unit reduces the word to at most six factors. The quadrant placement is an allowed separated subset of a plane, not a full-plane assertion. Rescaling the metric by a constant changes the effective time and leaves the dimension and eigenbasis unchanged.

## 4. Direct continuation and the stronger pole test

Let \(U=(1+cX^2)^{-1/2}\) denote the scalar gauge in SP. Direct differentiation before using the quartic gives
\[
 \frac{U''}{U}
       =-c\frac{X'^2+X X''}{1+cX^2}
                    +3c^2\frac{X^2 X'^2}{(1+cX^2)^2}.
\]
Substituting \(X'^2=q(X)\), \(X''=q'(X)/2\) yields \(2+c-2(1+c)/(1+cX^2)\). On the vertical segment \(s=B+\mathrm i t\), the inverse \(Z=1/X\) satisfies \((Z')^2=(1-Z^2)(Z^2+c)\). Its differentiated analytic equation fixes the branch at the stationary point by \(Z''(0)=-(1+c)\). The real travel time to zero is the finite integral \(T\) of SP, the derivative there has magnitude \(\sqrt c>0\), and the time to \(-1\) is \(2T\) by the even polynomial. Uniqueness for the differentiated equation gives \(Z(t+2T)=-Z(t)\). Therefore \(X\) is meromorphic with simple poles at the odd multiples, while the continued potential is regular there because \(Z^2+c>0\) on the real \(t\) line. The two gauge identities
\[
             U=\frac{Z}{\sqrt{Z^2+c}},\qquad
             UX=\frac{1}{\sqrt{Z^2+c}}
\]
hold by continuing the positive initial branch. In particular the first expression changes sign through a zero, as required for analytic continuation. No absolute value of \(Z\) intervenes.

For each conjugated Neumann eigenfunction the endpoint derivative is zero since both derivatives in the product vanish there. Its endpoint value is nonzero by ODE uniqueness. On every fixed finite continuation segment one can use the first-order system with the derivative divided by \(\sqrt{1+\lambda_n}\), giving growth at most \(C e^{C\sqrt{1+\lambda_n}}\) apart from the polynomial initial bound. This ensures normal convergence of each heat expansion in a neighborhood of the segment. The neighborhood and constant can depend on its length. The product identity between the continued conjugates of \(v\) and \(Xv\) holds on the real interval first, then away from the poles by continuation. Regularity of the second conjugate forces cancellation of every simple pole of \(X\), hence a zero of the first conjugate at each such point.

The vertical equation \(y''=(\lambda_n-V_*)y\) has the indicated sign because \(d^2/dt^2\) contributes minus the arclength second derivative. Its transfer over one period has determinant one and half trace \(z_n\), independent of the starting point by periodicity. Applying the matrix identity \(M+M^{-1}=2z_n I\) at \(T\) gives \(y_n(3T)=2z_n y_n(T)-y_n(-T)\). The solution is even, so \(P_1=2z-1\). Iteration gives the claimed polynomial basis without dividing by \(y_n(T)\). The constant conjugate has \(y_0(T)=0\). The first conjugate is nonzero there and \(2T\)-periodic, hence its transfer has eigenvalue one and \(z_1=1\).

For \(n\ge2\), the min-max comparison with the unweighted Neumann interval gives
\[
       \lambda_n\ge\frac{1}{1+c}\left(\frac{\pi n}{2B}\right)^2
                   \ge \frac4{1+c}>2+c
\]
for \(0<c<1/4\). The inequality \(2B\le\pi\) follows by dropping \(1+cX^2\) in the denominator of the arclength integral. Thus the vertical coefficient is strictly positive everywhere at these energies. For initial data \((1,0)\) and \((0,1)\), the Volterra integral equations have nonnegative iterates. The first value and the second derivative-column entry of the fundamental matrix, meaning the derivative of the solution starting at \((0,1)\), increase strictly with the energy over every fixed positive length. This gives \(z_n>1\) strictly increasing for \(n\ge2\), and \(y_n(T)>0\) there. Comparison with constant coefficients \(\lambda_n\pm(2+c)\) supplies the hyperbolic cosine bounds. Together with the bounded-potential asymptotic \(\lambda_n=\nu^2n^2+O(1)\), they give \(\log z_n=2T\nu n+O(1)\).

Finally, for a fixed \(i\ge1\), the denominator of the interpolation polynomial in SP is bounded away from zero as the number \(M\) of nodes increases. There are only finitely many factors smaller than one, all nonzero. For an index \(n>M\) the logarithm of the absolute numerator is at most \((2T\nu n+C)M\). Including the heat, boundary value and \(y_n(T)\) factors gives a bound by a polynomial in \(n\) times
\[
             \exp\big(-(\tau\nu^2-2T\nu)n^2+O(n)\big)
\]
for the absolute multiplier of \(h_n\). When \(\tau\nu^2>2T\nu\), Cauchy–Schwarz against the square-summable preimage coefficients makes the omitted tail tend to zero. Each coefficient with \(i\ge1\) is therefore zero. The remaining constant really is admissible because \(X\) is itself a heat eigenfunction. This proves the stronger one-dimensional common domain of SP at long times, whereas the general MP argument supplied finite dimension.

With SP in place the odd row space has no nonzero vector \(v\) such that \(fKv\in\operatorname{ran}K\). In a relation among \(K^j f K O_R\) cancel the lowest occupied power by injectivity. Every higher term then belongs to the heat range, contradicting this assertion for the first nonzero odd input. This verifies the direct-sum bound in SP. At eight the intersection of \(K D_R\) and \(fK D_R\) has dimension at most one by the same lemma. Once the full row span at a finite radius has dimension at least two, the recurrence \(d_{R+1}\ge2d_R-1\) forces exponential growth. Such a radius exists by density and connectedness unless a ball is already infinite. In both arguments an odd time multiple keeps the stationary eigenvalue simple even with negative hidden spectrum. The lower claims require neither a common model for different physical times nor a limiting choice of the discrete spacing.
