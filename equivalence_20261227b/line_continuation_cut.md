# A moving spectral cut forces rationality in the arclength phase

**Theorem LCX.** Assume [Theorem L](lead_line.md) at one fixed positive step, with the one-center linear liminf (L1). Use the effective weighted interval or circle of [RL and RQ](review_lead_line.md), with arclength \(s\) and total length \(L_0\). In the interval case reflect each observed eigenfunction evenly at both endpoints and use the angular parameter \(\theta=\pi s/L_0\) on the doubled circle. In the circle case use \(\theta=2\pi s/L_0\). **Every observed eigenfunction is a rational function of \(e^{i\theta}\)** with no pole on the unit circle. On an interval it is therefore rational in \(\cos\theta\). In particular the logarithmic derivative of the density in this variable of arclength is meromorphic in the complex phase.

The proof uses the finite propagation of the *row span* rather than a bounded spectral support hypothesis on individual rows. Three properties are important. Across a high spectral cut the heat ratio tends to zero. In a moving neighborhood of that cut multiplication has a translation-invariant limit. The number of dimensions gained by the actual row span can stay bounded at a sequence of arbitrarily large graph radii.

## 1. The two rank bounds in spectral coordinates

Complexify the reached space. Let \(\Pi_R\) be the orthogonal projection onto the span of the rows \(h_x\) in \(B_R(o)\), with dimension \(d_R\). Choose radii \(R\to\infty\) on which \(d_{R+1}-d_{R-1}\) is bounded by a fixed integer. Such a sequence exists by (L1), since summing these two-step differences counts each first difference at most twice. The projections tend strongly to the identity by connectedness and density of the rows. Equation (L4) and its analogues for the other observed multipliers give
\[
       \operatorname{rank}[\Pi_R,K]\le C,\qquad
       \operatorname{rank}[\Pi_R,M_u]\le C                     \tag{X1}
\]
for all observed real letters \(u\), with the same fixed integer \(C\). The first crossing rank is at most \(d_{R+1}-d_R\). For the second, \(KE_{R-1}\) is inside \(E_R\), has dimension \(d_{R-1}\), and is sent into \(E_R\) by \(M_u\). The full commutators have at most twice the crossing rank by self-adjointness.

Organize the spectral representation at high energies in clusters indexed by \(n=1,2,\ldots\), of dimension \(b=1\) for the interval and \(b=2\) for the circle. Finitely many exceptional low indices may be retained as a separate initial block. There are spectral projections \(D_n\) onto these clusters and orthonormal bases in them with the following properties.

* Across the cut between \(n\) and \(n+1\), the ratio of the largest multiplier on the upper part to the smallest on the lower part tends to zero.
* On shifting the cluster index \(n\) to the origin and letting \(n\to\infty\), each \(M_u\) converges locally to the Laurent operator \(A_u\) on \(\ell^2(\mathbb Z;\mathbb C^b)\) given in the Fourier representation by
\[
              u(\theta)\quad (b=1),\qquad
              \operatorname{diag}(u(\theta),u(-\theta))
                                                   \quad (b=2). \tag{X2}
\]
Here and below the same letter denotes its representation as a function of \(\theta\). Local convergence means convergence of all fixed matrix entries and convergence of the column and row tails in the following precise sense. Given a vector supported on a fixed finite set of relative indices, its image in the original space is approximated in norm by translating back a finite truncation of its limiting image, with arbitrarily small error after taking the truncation large and then \(n\) large.
* In the two-channel case complex conjugation takes each basis vector to its partner at the same cluster. Thus the real projections have a symmetry interchanging the two channels and conjugating the Fourier **coefficients**.

For the circle, conjugation by the square root of the density gives a periodic Schrödinger operator with bounded smooth potential as in [OR](line_analytic_ode.md). With \(\omega=2\pi/L_0\) both energies in the \(n\)-th cluster are \(\omega^2 n^2+O(1)\). Project the two normalized free waves \(e^{\pm in\theta}\) to that cluster and orthonormalize by the positive inverse square root of their Gram matrix. Their errors from the free waves are \(O(1/n)\) since the free waves have bounded residual under the perturbed operator shifted by \(\omega^2n^2\), while all other clusters are at distance at least a constant times \(n\). This choice preserves the conjugation symmetry. Matrix entries of a multiplier at fixed relative indices now tend to (X2), since cross-channel Fourier frequencies tend to infinity. The same calculation for \(u^2\) gives convergence of the squared norms of columns and of finite linear combinations, proving the stronger tail assertion.

For the interval write \(k_-,k_+\) for the endpoint exponents in (RL2), \(\omega=\pi/L_0\), and compare the actual weight \(j\) with
\[
    j_0(s)=\sin(\omega s/2)^{k_- -1}\cos(\omega s/2)^{k_+ -1}.
\]
The ratio has a smooth positive even extension at each end. Multiplication by \(\chi=\sqrt{j/j_0}\) changes the actual operator into
\[
    -\partial_s^2-(j_0'/j_0)\partial_s+
                \big(\chi''+(j_0'/j_0)\chi'\big)/\chi .
\]
The potential is bounded by evenness. The reference operator has normalized Jacobi polynomials in \(x=\cos(\omega s)\) as its eigenbasis, with parameters \(\alpha=k_-/2-1,\ \beta=k_+/2-1\) and eigenvalues \(\omega^2 n(n+\alpha+\beta+1)\). This follows by substitution and polynomial orthogonalization. The polynomial span is a core for that diagonal operator and therefore also for its bounded perturbation. It lies in the transformed domain because dividing by \(\chi\) leaves smooth even functions at the ends, lifting to smooth basic functions on the original manifold. Self-adjointness thus gives equality on the full domain. The eigenvalues differ from the reference by \(O(1)\), and real eigenvectors with chosen signs differ in norm from the corresponding reference ones by \(O(1/n)\) as in the preceding paragraph. This proves the ratio assertion in both geometries at any fixed positive heat time.

Multiplication by \(x\) in the normalized Jacobi basis is tridiagonal with off-diagonal entries tending to \(1/2\) and diagonal entries tending to zero. For example the [Jacobi recurrence in DLMF §18.9](https://dlmf.nist.gov/18.9#i) has coefficients \(A_n\to2,\ B_n\to0,\ C_n\to1\) in \(P_{n+1}=(A_nx+B_n)P_n-C_nP_{n-1}\). Symmetry gives the squared orthonormal off-diagonal coefficient \(C_{n+1}/(A_n A_{n+1})\) for large \(n\). Thus a polynomial in \(x\) has the stated shifted limit by finite propagation of that tridiagonal matrix. Uniform approximation gives the assertion for all continuous functions of \(x\), including all the interval letters and their squares. Convergence of the squared norms proves the tail assertion here as well.

## 2. Limits of projections at interior spectral indices

Write \(D_{\le n}\) for the full lower spectral cutoff and \(D_{>n}=I-D_{\le n}\). Restrict \(K\) to those spaces as \(K_-,K_+\). The rectangular corner \(V=D_{\le n}\Pi_R D_{>n}\) satisfies
\[
       V=K_-^{-1}D_{\le n}[K,\Pi_R]D_{>n}
                                +K_-^{-1}V K_+ .
\]
The first matrix has rank at most \(C\). The second has norm at most the heat ratio, tending to zero independently of \(R\). There is no need to bound the norm of the unscaled inverse on the entire reached space.

Take any sequence of centers \(n_R\to\infty\) and pass to a subsequence on which every entry of the shifted \(\Pi_R\) has a limit. The resulting operator \(P\) on the bilateral cluster space is a positive contraction by testing finitely supported vectors. For every integer cut the strict rectangular corner of \(P\) has rank at most \(C\), by the preceding estimate and all finite minors. For every finite consecutive interval \(I\) of cluster indices its compression \(P_I\) satisfies
\[
              \operatorname{rank}(P_I-P_I^2)\le2C.              \tag{X3}
\]
Indeed the corresponding defect for the compressed original projection is the rectangular corner to the exterior times its adjoint. That corner is a concatenation of two matrices approximable in operator norm by rank-\(C\) matrices, with errors tending to zero at either moving cut. Taking the finite matrix limit proves (X3). Exhaustion by intervals now shows \(\operatorname{rank}(P-P^2)\le2C\) by strong convergence. This last step is necessary, since a weak limit of orthogonal projections need not itself be a projection.

By (X2), the shifted commutators converge in all fixed entries to \([P,A_u]\), using their row and column tail estimates and the norm bound on \(\Pi_R\). Hence each limit commutator has rank at most \(C\) by (X1). If all the original commutator columns in every fixed neighborhood of the centers tend to zero in norm, then \(P\) commutes with every \(A_u\). In that case \(P-P^2\) must vanish. Its finite-dimensional range would otherwise be invariant under a nonconstant analytic real multiplier, which has no eigenvectors because its levels have measure zero.

## 3. A limit commuting with the observations is zero or the identity

We prove this for any orthogonal projection \(P\) on the bilateral cluster space commuting with all (X2), having corner ranks bounded by \(C\) at every cut, and respecting the conjugation symmetry in the two-channel case. The same conclusion will apply to limits of shifts of \(P\) in Section 4.

There is no nonidentity rotation of the arclength circle in (X2) preserving all the observed functions. In the two-channel case there is also no reflection preserving them all. To see both assertions, start as in RQ from the original component circle or doubled component interval. Divide first by the subgroup of rotations preserving the observations and the density. The resulting circle is the effective circle if there is no remaining reflection, and the doubled effective interval otherwise. Any additional rotation or reflection here lifts to one on the original circle by lifting its translation constant and keeping its orientation choice. Preservation of the observations forces preservation of the original density by the eigen-equation on one regular arc, analytic continuation of the squared density and normalization as in RQ. Every such rotation was therefore already removed. In the case of an effective circle a reflection would have given an interval instead.

Consider one matrix block \(T=P_{\sigma\sigma'}\) in the Fourier representation, where \(\sigma,\sigma'\) are the signs of the arguments in (X2), using \(+\) alone when \(b=1\). Thus
\[
                   M_{u(\sigma\theta)} T
                              =T M_{u(\sigma'\theta)}
\]
for all observations. If \(H_l\) denotes projection onto Fourier frequencies \(\le l\), then
\[
                   \sup_l\|[H_l,T]\|_{\rm HS}<\infty             \tag{X4}
\]
since each opposite corner has bounded rank and norm. This uniform Hilbert–Schmidt bound is also true after multiplying on either side by a smooth function in the angular variable, since
\(\|[H_l,M_\chi]\|_{\rm HS}^2=\sum_k |k||\widehat\chi(k)|^2\)
for such a function, by direct summation.

Fix one nonconstant observed letter \(f\). Split the circle into finitely many open inverse arcs of the regular value intervals of \(f(\sigma\theta)\) and similarly for the input sign. Exceptional levels are null by analyticity. On any pair of such arcs over the same value interval the operator takes locally the form
\[
                        v\longmapsto h(\theta)v(\Psi(\theta)),
                                                                  \tag{X5}
\]
where \(\Psi\) is the real analytic diffeomorphism between the arcs matching their \(f\)-values. Indeed passing to the common value variable unitarily by the square roots of the positive change-of-variable densities makes the block commute with scalar multiplication by the independent variable. It then commutes with its spectral indicators and hence is a bounded multiplier, as seen by applying it to 1 and testing indicators. Returning to the two arc variables gives (X5). Arcs over disjoint value intervals do not couple. Localize both sides by smooth bumps compactly inside the arcs. The resulting block still satisfies (X4), and \(h\) can now be taken in \(L^2\) with compact support inside the output arc.

I claim (X4) forces \(\Psi'=1\) wherever this localized amplitude is nonzero, up to null sets. To prove it put \(e_n=e^{in\theta}\). For \(0<\epsilon<1\),
\[
       \frac1N\sum_{n=N}^{2N}
                    \sum_{|k-n|>\epsilon N}|T_{kn}|^2\ \longrightarrow 0 .
                                                                  \tag{X6}
\]
Here \(T\) denotes the localized operator. Partition \([N,2N]\) into \(O(1/\epsilon)\) disjoint integer intervals of length at most \(\epsilon N\). All the terms from a given interval of input columns lie in the two exterior row regions across its ends, with total squared norm bounded by twice the squared uniform bound in (X4). This proves (X6). For a fixed real \(t\), let \(\mathcal R_{t/N}\) act by translation through \(t/N\) on angles. On the remaining terms in (X6) the multiplier difference has magnitude at most \(|t|\epsilon\). Letting \(\epsilon\) tend to zero after \(N\) gives
\[
         \frac1N\sum_{n=N}^{2N}
            \|(\mathcal R_{t/N}T-T\mathcal R_{t/N})e_n\|_2^2
                                               \longrightarrow0.
\]
In (X5) one may replace \(h(\theta+t/N)\) by \(h(\theta)\) at a cost tending to zero in \(L^2\) uniformly in \(n\), by translation continuity. Taylor expansion of \(\Psi\) is uniform near this compact support. The last limit, by Riemann sums and dominated convergence, is
\[
          \int |h(\theta)|^2\int_1^2
               |e^{itv\Psi'(\theta)}-e^{itv}|^2\,dv\,
                                                  \frac{d\theta}{2\pi}.
\]
Taking \(t=1\) proves the claim. A nonzero localized block therefore requires \(\Psi(\theta)=\theta+\theta_0\) throughout the arc by analyticity. The remaining multiplier identities force equality of all observations along that branch on a set of positive measure, hence everywhere by analytic continuation.

By the preceding symmetry argument the only possibility is the same sign and the identity angle. Exhausting the regular arcs by such localizations shows that \(P\) consists of diagonal multiplication operators in the angular variable, with no off-diagonal channel blocks. Each diagonal entry is a projection-valued scalar function \(h\), and its Fourier matrix has finite-rank corner at zero. Consequently the one-sided sequence \(\widehat h(1),\widehat h(2),\ldots\) satisfies a constant-coefficient linear recurrence. Indeed the corner is the Hankel matrix \((\widehat h(1+i+j))_{i,j\ge0}\), and its finite-dimensional column space is invariant under deleting the first entry. Cayley–Hamilton applies. The generating function is rational. There are no uncancelled poles on the unit circle because the coefficient sequence is square summable. For example along a radial approach to such a pole the series is \(O((1-r)^{-1/2})\) by Cauchy–Schwarz, impossible for a pole. The other half is given by conjugation since \(h\) is real. Thus \(h\) has a continuous representative, which must be identically zero or one. In the two-channel case reality of the original projections interchanges the two constants, forcing them to agree. This proves the asserted dichotomy.

## 4. A transition between the two types of limits

Set \(a_R(n)=b^{-1}\operatorname{Tr}(D_n\Pi_R D_n)\), using only full high clusters. For each fixed \(n\) these values tend to 1 as \(R\) grows. For each fixed \(R\) they tend to zero as \(n\) grows since \(\Pi_R\) has finite rank. Mark every edge \(n,n+1\) where the predicate \(a_R(n)>1/2\) changes truth value.

The number of marked edges stays bounded on the selected radii. Otherwise take a subsequence having at least \(j^2\) marked edges at step \(j\). By (X1) and the uniform operator bounds, the sum of squared Hilbert–Schmidt norms of all commutator columns over all indices and a fixed finite basis of observations is bounded. Sum this quantity over windows of radius \(j\) about the marked edges, counting each column at most \(2j+1\) times. Some window therefore has total squared column norm \(O(1/j)\). Its center tends to infinity since every fixed initial set of edges eventually has no marks. The corresponding limit commutes with all the \(A_u\), hence is zero or identity by Sections 2–3. But the two neighboring normalized traces are on opposite sides of \(1/2\), incompatible with either limit. This proves the bound.

After taking a subsequence, the number of marks is a fixed odd integer and the successive distances are either fixed finite integers or tend to infinity. The first mark tends to infinity. Group marks separated by finite gaps into clusters, and center at the first mark of the first cluster of odd cardinality. Passing to a further limit gives a positive contraction \(P\) as in Section 2. It has (X3), bounded cut ranks, the stated real symmetry and commutators of rank at most \(C\) with each \(A_u\). Its normalized diagonal traces on the bilateral indices satisfy
\[
        a(n)\ge1/2\quad (n\text{ sufficiently negative}),\qquad
        a(n)\le1/2\quad (n\text{ sufficiently positive}).
\]
In fact \(a(n)\to1\) at the negative end and \(a(n)\to0\) at the positive end. To see this take any entrywise converging subsequence of translates of \(P\) out either end. The finite cut ranks and (X3) pass to the new limit, since they are finite matrix tests. The commutators with the translation-invariant \(A_u\) now vanish in the limit since they are finite rank before translating. Consequently the new limit is a projection commuting with all the symbols and must be zero or identity. The side of the trace threshold determines which. This proves convergence along the entire respective tail.

## 5. Finite rank of distant Fourier rectangles

Fix any positive integer \(l\) and let \(I,J\) be intervals of \(l\) consecutive cluster indices sufficiently far toward the negative and positive ends, respectively, of the limit in Section 4. Then
\[
           \operatorname{Tr}(I_{\rm id}-P_I)<1,\qquad
                            \operatorname{Tr}(P_J)<1 .
\]
Here \(I_{\rm id}\) denotes the identity on the coordinates of \(I\). By (X3), \(P_I\) has at most \(2C\) eigenvalues strictly between zero and one, and none at zero by the trace inequality. Its eigenspace at one has codimension at most \(2C\). Every vector supported on \(I\) in that eigenspace satisfies \(Pv=v\) globally, by positivity of \(1-P\). Similarly all but at most \(2C\) dimensions on \(J\) are in the global kernel of \(P\). For such vectors \(v\) on \(I\), \(w\) on \(J\),
\[
                    \langle w,A_u v\rangle
                             =-\langle w,[P,A_u]v\rangle .
\]
Restoring the deleted dimensions adds at most \(4C\) to the commutator rank. Hence the full rectangle of \(A_u\) from \(I\) to \(J\) has rank at most \(5C\). This estimate is independent of the chosen fixed \(l\). It uses only the finite-interval defect (X3), with no conclusion that \(P\) differs from a sharp half-line projection by finite rank.

Apply this to \(l=5C+1\) and one diagonal channel in (X2), keeping \(I\) fixed sufficiently far left and translating \(J\) one place at a time sufficiently far right. On reversing the column order, the resulting consecutive Hankel determinants satisfy
\[
      D_l(n)=\det\!\big(\widehat u(n+i+j)\big)_{0\le i,j<l}=0
                                             \quad(n\text{ large}).
\]
Here \(u\) on the circle is the indicated angular letter in the positive channel. To see the recurrence consequence without an assumption on earlier minors, put \(D_0=1\) and choose the largest \(r<l\) for which \(D_r(n)\ne0\) infinitely often. If \(r=0\) the positive Fourier tail is zero. Otherwise the elementary adjacent-minor identity
\[
      D_{r+1}(n)D_{r-1}(n+2)
                =D_r(n)D_r(n+2)-D_r(n+1)^2
\]
shows that \(D_r(n)\) is eventually always nonzero. Indeed \(D_{r+1}(n)=0\) eventually, and each nonzero middle term then forces both its neighbors nonzero. Solve the first \(r\) equations expressing the last column of the \((r+1)\)-matrix via its preceding columns. The vanishing determinant gives the last equation too, and the next nonsingular \(r\)-minor makes the solution coefficients identical after shifting by one. Thus the Fourier tail satisfies a fixed linear recurrence.

The positive-frequency series is therefore rational in the phase, and reality supplies the negative-frequency part. There are no poles on the unit circle by the same square-summability argument as before. In the interval case the reflected function is invariant under \(z\mapsto z^{-1}\). A rational function with that symmetry lies in \(\mathbb C(z+z^{-1})\), for instance by multiplying its denominator by the reversed denominator and expanding symmetric Laurent polynomials in \(z+z^{-1}\). Its values on the real cosine interval are real, so real coefficients can be used. Finally the eigen-equation in arclength gives \(j'/j=-(u''+\lambda_u u)/u'\) on regular arcs of any one nonconstant eigenprobe, proving the meromorphic logarithmic derivative assertion. This proves LCX. \(\square\)

**Scope.** On the phase sphere \(z=e^{i\omega s}\), put \(u(s)=F(z)\) for one nonconstant probe. The common equation for all reached eigenfunctions of energy \(\nu\) in this coordinate is
\[
      v''+p(z)v'+\nu r(z)v=0,\qquad
      r(z)=-\frac1{\omega^2 z^2},\qquad
      p(z)=\frac{\lambda_u F(z)/(\omega^2 z^2)-F''(z)}{F'(z)} .
\]
Here primes are phase derivatives. Both coefficients are rational by LCX. Formula (O5) of [Theorem O](line_analytic_ode.md) therefore applies on this punctured sphere, including when some singularities are irregular. The indicial-root conclusion of O applies at each regular singular point individually. [SE2](review_sheet.md) already excludes observed repeated positive levels under (L1). These steps use the same fixed heat step and no continuous family of observed times.
