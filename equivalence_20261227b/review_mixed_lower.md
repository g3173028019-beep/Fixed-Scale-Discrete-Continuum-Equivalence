# Review of the mixed-time lower bounds and the four-insertion tail criterion

27 December 2026. I checked [FM and FM1](five_mixed_lower.md) and [FTS](five_mixed_four.md), with particular attention to the time supremum in (M6), polynomial rank and variation, and the conditional laws in the sufficient construction.

**Verdict.** I found no blocking error. At rational time rank \(r\) the generic growth obstructions exclude all exponents \(s<r\) through four insertions and also the critical bound \(O((1+R)^r)\) through five. Accordingly the Euclidean lower bounds are \(r\) and \(r+1\). The four-insertion spectral-tail criterion for \(n<r\), and for an infinite list with a uniform jump bound in any finite \(n\), follows under the stated common comparison. The upper construction works on every prescribed compact positive time interval. These conclusions do not by themselves give a sharp general upper dimension at finite time rank \(r>1\).

For clarity, the gap used at the fixed center means \(\sup\sigma(P_{t'}|_{\mathbf1^\perp})<1\) for at least one listed step. A gap below a multiple stationary eigenvalue would not imply the asserted concentration about one center. A complete nontrivial cutoff matching a connected manifold supplies this stronger condition. In FTS the rearranged values are the **nonnegative square roots** \(w_\lambda\) of the displayed sums. 

## 1. Mixed Gram reduction and exponential accuracy

Removing the outer gaps uses the same eigenprobe on each side and self-adjointness. To pair \(P_{s_1}\cdots P_{s_j}g^2\) with \(P_{u_1}\cdots P_{u_k}g^2\), the central gap is the first list in reverse order followed by the second. Both lists may be nonempty, so their concatenation is an allowed gap. Equality of these Gram matrices makes the common isometry well-defined. The base-time positive powers span the appropriate cyclic subspace because the base heat multiplier has no kernel. Equivalently polynomials vanishing at zero recover all its nonzero atomic spectral projections. This also gives the corresponding assertion with several pair products by taking their joint cyclic span.

Prepending a step on the reached span gives \(P_tU=UK_t\). Taking adjoints and using \(UK_t f^2=P_tg^2\) gives \(K_t(U^*g^2-f^2)=0\), whence (M1). No commutation on the hidden space enters. The middle multiplication at order five is tested against the dense cyclic span only. Hölder and contractivity yield
\[
 \|gP_{t_0}^j g^2\|_{(6+\epsilon)/3}
                 \le \|g\|_{6+\epsilon}^3 .
\]
The analogous order-four norm is \(\|g^2\|_{(4+\epsilon)/2}\). Both exponents exceed two. The lazy step has complementary norm \(\delta<1\) under the gap above. Its \(R\)-th iterate of \(\mathbf1_{x_0}/\pi_{x_0}\) vanishes outside the union ball. Consequently
\[
 \pi(B_R^c)\le\delta^{2R}/\pi_{x_0},\qquad
 \|U^*\mathbf1_{B_R^c}a\|_2
 \le \|a\|_p\,\pi(B_R^c)^{1/2-1/p}\quad(p>2).
\]
For any fixed finite list of inputs the resulting exponential constants can be made common. A lower spectral bound on \(P_{t'}\) beyond Markov contractivity is unnecessary.

## 2. The relative-window estimate

The base perturbation in [FW Sections 2–5](five_lower_windows.md) supplies (M5) uniformly in the full unit coefficient sphere and the compact time interval. This is the *heat-family* version of FW. The fixed-eigenfunction list version alone would not suffice. At a base metric with [EC](../dimensions_20261227/generic_cyclicity.md), the square occupies all positive eigenlines, so a nonzero polynomial in the positive heat multipliers cannot turn this family into a constant. The derivative tests in FW then apply. On surfaces [CP, equation (5)](../dimensions_20261227/curvature_surface.md) is used for the heat functions as well, which satisfy its fixed-power bounds on compact positive times.

Let \(m\) be the integer regularity order of the perturbation, unrelated to the number of retained probes. For \(a=0,1\), the functions \(v_N^{(a)}=(-jL_N)^a e^{-jtL_N}f_N^2\) and \(L_Nv_N^{(a)}\) are uniformly bounded in \(H^{m+1}\). This follows by applying (FW2) with indices at most \(m-1\) and using the boundedness of each fixed heat derivative for times bounded away from zero. The input squares have uniformly bounded \(L^2\) norms by the fixed-prefix eigenfunction bounds. Hence \(\partial_t^a A_N\) is bounded in \(H^m\). In particular the differentiated factors \(df_N,dv_N^{(a)}\) cost one derivative, and the tensor contracted with them in \(A_N\) is the **fixed** inverse metric. No uniform \(C^m\) bound on the oscillatory inverse metric is called for.

For \(m=2k\) the differential expression \(L_N^k\) uses coefficients of \(L_N\) differentiated at most \(2k-2\) times. For \(m=2k+1\) use the energy norm of \(L_N^k\partial_t^a A_N\), which takes at most one more derivative. Thus the available \(C^{m-1}\) coefficient bounds more than suffice for \(\|L_N^{m/2}\partial_t^a A_N\|_2\le C\). The part above \(N^2/2\) has norm \(O(N^{-m})\). On the other hand, \(\partial_t^a E_N\) has pointwise size \(O(\epsilon)\) on volume \(O(m_NN^{-\gamma d})\). Inverting \(L_N\) on this high range costs at most \(2/N^2\). With \(b_N=\epsilon N^{-2-\gamma d/2}\), the ratio of the squared background term to the proposed budget is
\[
    \frac{N^{-4-2m}}{m_Nb_N^2}
                  =\frac{N^{-1+\gamma d}}{m_N}\longrightarrow0.
\]
The oscillatory error term is precisely of order \(m_N b_N^2\). This proves (M6) for both orders. The windows are fixed in \(t\) at each perturbed metric. Apply the Hilbert-valued \(H^1(J)\) estimate separately to each projected column, then sum the integrals by orthogonality. This yields the sum of **individual time suprema** needed in the argument. A singleton time uses the undifferentiated bound directly.

For constant rescaling of a metric the probability volume and eigenvectors are unchanged and the energies rescale by a common reciprocal factor. There are finitely many interior eigenvalues for a fixed test, so one may preserve their inclusion and the uniform lower bound up to a factor two, and avoid all prescribed endpoints at once. The upper estimate remains valid on a slightly enlarged compact time interval with the high range above a fixed positive multiple of \(N^2\). This resolves openness of the two-sided tests. Countably many interval and prefix conditions suffice for the residual assertion. In particular the quantified time lists in FM require no uncountable residual intersection.

## 3. Finite translated rank, degree growth and variation

For \(r\) rationally independent positive times, the \(D_R=\binom{R+r}{r}\) distinct monomial rates include zero. A square evaluation matrix at distinct energies and distinct real rates is invertible because a nonzero \(j\)-term exponential polynomial has at most \(j-1\) distinct real zeros. This follows by differentiation after division by one exponential. Energies can have multiplicities, since a single vector supplies just one direction at each of its nonzero energy projections.

If \(\dim E_{2R}<D_R\), every vector of \(E_R\) has energy support of size at most \(\dim E_{2R}\). The union over a finite basis has the same bound by a generic linear combination avoiding the finite family of cancellation subspaces. This gives the strict subcritical statement in Section 3 of FM. At the critical bound one instead selects a maximal family of rows with jointly independent translates. The number \(b\) of rows obeys
\[
           b\le C(1+2R)^r/D_R\le C_r,
\]
with \(C_r\) allowed to depend on the fixed model. Any further row admits a dependence with a nonzero coefficient on that row by independence of the chosen family. If there are no chosen rows the same conclusion holds with zero right side.

Let \(N_R=|B_R(x_0)|\). The common product of denominators has degree at most \(RN_R\). Clearing each relation, including the selected rows with denominator one, gives entries of \(H\) of degree at most \(R(N_R+1)=O((1+R)^{r+1})\). The size of every needed minor is bounded by the fixed \(C_r\). Thus the degrees of the cofactor entries and \(D\) have that same order. Selecting a maximal nonzero minor works over the fraction field, and the corresponding signed minors give a nonzero polynomial vector already over the original polynomial ring. The zero-rank case uses a constant unit vector.

After exponential substitution the number of rates for any polynomial of this degree is
\[
                   O((1+R)^{r(r+1)}).
\]
This proves a common bound of that order on the exceptional energies, since one nonzero cofactor entry suffices to bound the simultaneous zero set. The multiplier substitution is injective even when evaluated at arbitrarily closely spaced rates. Differentiation replaces each substituted monomial by a scalar multiple of itself. Hence \(2C_j'S-C_j S'\) has at most three times the original degree bound before substitution and obeys the same rate count. The identically zero derivative numerator gives a constant coordinate on each component of \(S>0\). Otherwise count the intervals on which it has fixed sign. The ordinate lies in \([-1,1]\) and there are only boundedly many coordinates. Consequently the Euclidean variation on the complementary intervals is
\[
                     O((1+R)^{r(r+1)}).
\]
This explicit exponent is sufficient. No derivative supremum or quantitative separation between rates is needed.

Choosing \(R=\lceil(\log N)^3\rceil\) makes the number of exceptional or high-oscillation windows at most \(O((\log N)^{3r(r+1)+2})\). This is negligible against the \(m_N/2\) good windows. On one such good interval, energy-by-energy subtraction against the direction of (M8) and Pythagoras yield \(\|Y_Ru_0\|\le\delta_N\|Y_R\|_{\mathrm{HS}}\). The replacement \(Y_R\mapsto Y\) costs \(O(e^{-cR})\) in the fixed finite column dimension. The upper condition-number test absorbs the first term since \(\delta_N\log N\to0\), and the lower singular-value test absorbs the second since \(e^{-c(\log N)^3}=o(e^{-(\log N)^2})\). This proves the strict critical obstruction, retaining the distinction between the growth exponent and a minimum integer placement.

## 4. Ordered pair spectra and the conditional probability law in FTS

The ordered-pair sum is invariant under any orthonormal change in the centered band, by the tensor-product Hilbert–Schmidt identity. The orientation of the word \(f_p,f_q,f_q,f_p\) contributes outer scalar \(e^{-2t_0\lambda_p}\), leaving the central covariance of \(f_pf_q\). The positive powers identify the resulting finite measure away from multiplier zero. The continuum heat operator is injective, so the genuine spectral tail uses precisely the identified atoms.

The union-of-support argument of Section 3 applies simultaneously to the pair-product span even for repeated eigenvalues. In an infinite list, arbitrarily many distinct single times all send \(E_R\) into the same finite-dimensional \(E_{R+1}\). This uses the uniform jump bound and separation, not rational independence. Thus the common set of at most \(O(R^n)\) energy levels leaves squared error \(O(e^{-2cR})\) after summing over the finitely many products. Deleting the largest weights minimizes this error, proving the necessity of (T1) by taking \(R\) a small fixed multiple of \(j^{1/n}\).

In the converse, the rank of each projected pair span is at most \(D=m(m+1)/2\), regardless of the original eigenvalue multiplicity. The high rearrangement is bounded by the full rearrangement, and each fixed high rank tends to zero as the energy cutoff \(E\) increases. With \(L\) slots per cell, the density of cells through radius \(u\) is of order \(u^n\). Thus the assigned radial cost is bounded by \(C_n(1+(j/L)^{1/n})\). Taking \(L\) large **before** \(E\) leaves the negative exponential in (T2). This order of choices also leaves a fixed number of tilt terms per cell.

The auxiliary labels of [FE, equation (FE15)](five_max.md) give
\[
 \mathbb E[Y_pY_q T_{ij}]=\sigma^2
          \mathbf1_{\{(p,q)=(i,j)\}}
           \qquad (p\le q,\ i\le j\le m).
\]
For repeated indices this uses the fourth moment two and centered square \(V_p^2-1\). For distinct indices independence gives the displayed coefficient. Each \(T_{ij}\) is orthogonal to the low labels and to the constant. The linear tilt preserves the entire low marginal since each independent sign has mean zero. The sign Gram is unchanged since every third sign moment vanishes. The signs remain centered since the pair auxiliaries are centered. These facts give exactly the prescribed high pair coefficients with the factor \(1/\sqrt{\pi_x}\), and positivity follows from the uniform smallness in (T2). This checks all the moment constraints used in the comparison.

The cell walk of FE has a positive lower bound on each allowed entry and complementary norm smaller than the chosen cutoff floor after choosing its parameter. On the common conditional orthogonal decomposition the blocks \(B,b_i(t)B\), the diagonal high multipliers and zero all commute across times. The heat-density comparison and \(DL e^{-t_0E}/b_*\) bound give positive entries on every conditional pair of the allowed cells for the full compact time interval. Each fixed low-only cubature is finite with positive masses, and the tilted full probabilities retain a uniform positive floor over all cells. The complementary low channels have norm below the cutoff and the active high modes all have energy above \(E\). Hence the cutoff is complete. The assigned high labels give an isometry on the selected spectral span and the pair error has zero mean, low and extra coefficients in every cell. Every nonempty central composition kills it. The outer products and unit padding then give precisely the required words.

Finally, a commensurable finite list is obtained by integer powers of one comparison at a common positive substep. The cited [one-time four-insertion construction](../dimensions_20261227/curvature_four.md) and [one-time planar construction](five_max_plane.md) are positive semidefinite. Therefore powers preserve the entire cutoff under the corresponding threshold change. This step would need a separate negative-spectrum check for a merely self-adjoint base comparison.

This review is analytic. The earlier generic cyclicity and surface perturbation theorems, and the existing one-time upper constructions, are used as inputs. No numerical experiment is used to infer the residual metric assertions or the continuum of allowed times in FTS.
