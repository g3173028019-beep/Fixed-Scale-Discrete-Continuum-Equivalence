# CE6. Compact-time criteria without any large-mark assumption

The power of [CE5](cubic_early.md) comes from separating the measured pair columns, which require exact propagation after multiplication, from the other low columns, which require only compression through the fifth moment. This distinction also gives a compact-interval realization using the original conditional laws, with no hypothesis on quadratic relations. We need a geometric condition on the *interaction* of the high levels.

## 1. Statement

Use (CE5.1)–(CE5.2) with \(B\) the symmetric matrix of Hilbert–Schmidt norms and \(\mathcal I\) the active high energies above the observed band. The following approximation involves only this matrix, with no assigned microscopic site set.

**Condition (A).** For every \(\epsilon>0\) there exists a countable index set \(K\) and nonnegative real unit vectors \(v_\lambda\in\ell^2(K)\) such that the numbers of positive entries in each row and each column of \((v_\lambda(k))_{\lambda,k}\) are uniformly bounded by a constant depending on \(\epsilon\). Require
\[
      \Big\| \big( B_{\lambda\mu}
                   [1-\langle v_\lambda,v_\mu\rangle]\big)_{\lambda,\mu}
                                      \Big\|_{2\to2}<\epsilon.    \tag{CE6.1}
\]
The product is entry by entry. A sufficient condition is approximation of \(B\) in operator norm by restrictions to graphs of bounded degree and uniform subexponential growth. For one such graph \(G\), use the normalized truncated exponentials
\[
                    v_\lambda(k)\ \propto\
       e^{-\eta\,d_G(\lambda,k)}\mathbf1_{\{d_G(\lambda,k)\le M\}}
\]
on its vertex set. Across an edge the ratios before truncation and normalization are between \(e^{-\eta}\) and \(e^\eta\). First choose small \(\eta>0\) and then large \(M\), using the uniformly small tail \(\sum_{j>M} V_G(j)e^{-2\eta j}\), and obtain arbitrarily small \(1-\langle v_\lambda,v_\mu\rangle\) on the edges. The diagonal entries already have zero error. The remaining matrix has norm bounded by the norm of the omitted entries of \(B\), by domination on absolute values. Equally one can use any bounded-degree graph with uniformly finite-radius unit vectors of arbitrarily small variation along edges. Connectedness is unnecessary.

**Theorem CE6.** Assume (CE5.2) and (A). For any prescribed compact positive interval \([t_0,t_1]\), one common comparison through five exists in dimension \(n\) on the full lattice at fixed positive spacing, with exact closed cutoffs, positive masses, finite observed label images, bounded jumps, all nearest-neighbor pairs, a common positive floor on all allowed transitions and commuting reversible positive semidefinite steps. The same model works for any mixed compositions of those steps.

If also (R5) of [D3](../dcet2/dimension_regular.md) holds, the minimum on every fixed infinite subset of that interval is exactly the least \(n\ge1\) satisfying (CE5.2), allowing infinity. On any prescribed finite list of rank \(r\), truncation of the minimum at \(r\) again gives (CE5.3). Unlike CE5, these assertions permit finite spectral relations among the pairs. No assumption on full reach, geodesic flow or a homogeneous action is made.

Under the stronger hypothesis that all nonzero off-diagonal entries of \(B\) lie on a single graph of bounded degree admitting the unit vectors just described, the exact minimum at infinite compact times is the least \(n\ge1\) with \(\mathcal D_n(w)\), even **without** (R5). Indeed bounded degree and bounded entries give (CE5.2) as soon as this individual test holds, and D3 already proves its necessity. The same simplification applies to the finite-list truncated formula.

## 2. An isometry with uniformly bounded active widths

Use the parameters \(\epsilon_0,\sigma,\delta,\kappa\) of [FE](../equivalence_20261227b/five_max.md) chosen for the minimum heat density on the compact time interval, uniform absolute heat sum and strictest cutoff. The perturbation allowance is the one used in FE Sections 2, 7. The symbols \(\epsilon,\eta\) below will be independent small constants. Use the original primary mask from FE increasing over a fixed large width \(W\) in dyadic energy shells, \(U_0,V_0\) its resulting operators. At low modes keep the same orientation convention as in [CE5](cubic_early.md), including all smooth modes through the auxiliary cutoff, with an adapted basis. Retain as \(H\) only the active higher energy spaces. The root primary observed-high cubic tensor is the original smooth high compression on the primary coordinates, by FE Section 7.1. The secondary high target has blocks
\[
       T^p_{\lambda\mu}=\chi_{\lambda\mu} A^p_{\lambda\mu},
       \qquad A^p_{\lambda\mu}=P_\lambda M_{f_p}P_\mu,
       \qquad \chi_{\lambda\mu}=
             \frac{1-u_\lambda u_\mu}{v_\lambda^0 v_\mu^0} .
\]
Here \(u_\lambda,v_\lambda^0\) are the two scalar mask values, so \(\chi_{\lambda\mu}\) is one on each common shell and uniformly bounded. The superscript \(0\) distinguishes the sine mask from the geometric unit vectors of (A). We have
\[
             \left\|\big(B_{\lambda\mu}
                      |\chi_{\lambda\mu}-1|\big)_{\lambda,\mu\in H}
                         \right\|_{2\to2}=O(W^{-2})+o_R(1).      \tag{CE6.2}
\]
For adjacent shells use the bound \((\pi/(2W))^2/(2\sin^2\theta_0)\) and domination by \(B\) on absolute values. For more distant shells sum squared block entries using the separated-energy commutator estimate of CE5. The Hilbert–Schmidt norm on all those entries tends to zero faster than any power of \(R^{-1}\).

Fix \(0<\eta<\delta/4\) and reserve total isometry Gram weight \(1-2\eta\) for the following main part. For each \(k\) make a block of all \(H_\lambda\) in \(H\) with \(v_\lambda(k)>0\). Embed with amplitude \(\sqrt{1-2\eta}\,v_\lambda(k)\) in that block. The total Gram is \((1-2\eta)I\), since different energies occupy disjoint slots even within a common block. Use in each block the true smooth multiplication tuple compressed to the direct sum of its energy spaces, divided by \(1-2\eta\). The resulting matrix tuple is representable by a common finite alphabet in \((1+2\delta)\operatorname{conv}f(M)\), by the fixed convex polytope containing the observed image in \((1+\delta/4)\operatorname{conv} f(M)\) and measurable barycentric weights as in FE. Its compression is \(\langle v_\lambda,v_\mu\rangle A^p_{\lambda\mu}\).

Subtract the latter matrix from the target to define the residual tuple \(Z^p\), with matrix of block norms
\[
                    C_{\lambda\mu}
                 =B_{\lambda\mu}
                    |\chi_{\lambda\mu}-\langle v_\lambda,v_\mu\rangle|.
\]
Its diagonal vanishes. By (CE6.1)–(CE6.2) we can take \(\|C\|\) as small as desired by first choosing the profiles of (A), then \(W\), then sufficiently large \(R\). Also \(C\le C_1 B\) entrywise with \(C_1\) fixed.

Reserve Gram weight \(\eta I\) for this residual, using the two-energy construction of D3 with \(C\) in place of \(B\), and \(c_0>0\) fixed so small that \(2 c_0/\eta\le\kappa/m\). Require \(\|C\|\le c_0/2\) in the preceding choices. In D3 notation use
\[
           h=\sum_{l\ge0} c_0^{-l}C^l w,\qquad
           r_{\lambda\mu}^2=C_{\lambda\mu}h_\mu/(2c_0 h_\lambda)
                       \quad(\mu\ne\lambda).
\]
Here \(w\) is restricted to \(H\). The norm of \(h\) is uniformly bounded. On each positive edge use the two copies with amplitudes \(\sqrt\eta\,r_{\lambda\mu}\), \(\sqrt\eta\,r_{\mu\lambda}\) and the tuple with off-diagonal block \(Z^p_{\lambda\mu}/(\eta r_{\lambda\mu}r_{\mu\lambda})\) and its adjoint. Use zero-multiplier singleton blocks to fill the remaining part of this \(\eta I\). Every edge operator has norm at most \(2c_0/\eta\) for each \(p\). The tuple is representable at \(\pm\kappa e_p\) using positive effects \(I/(2m)\pm D_p/(2\kappa)\), where \(D_p\) denotes the corresponding edge operator. Thus the high tolerance is obtained without large observed values.

Reserve the last Gram weight \(\eta I\) for unmeasured private copies, one per high direction, with zero tuple. This gives the required isometry \(Q\) and exact high-high compression. Within cells all tuples have simultaneous effects in the same alphabet, by direct sums. Each of the main and residual blocks has bounded size independent of \(R\).



## 3. Cross terms and a uniform positive time interval

Use the original root cross values \(R_{pi}\) and prescribed vectors \(z_{pi}\) in FE7. They agree with the first-shell prescriptions of CE5 and the FE conventions on all subsequent shells. Thus all active unobserved cross terms vanish on the first high shell and are bounded on each other shell by a fixed multiple of the corresponding measured columns. Formula (CE5.4) still holds. Use the coefficients
\[
       d_{pi}=Q z_{pi}\quad(i\ \text{observed}),\qquad
       d_{pi}=\eta^{-1/2} z_{pi}\ \text{on the last private copies only}
                              \quad(i\ \text{active unobserved})
\]
and zero for inactive lows. Then \(Q^*d_{pi}=z_{pi}\) for every active low input.

Place the private blocks exactly as in CE5 Section 3. All the arguments there require only the column bound for each fixed \(R\) and scalar heat action on the private slots. The density from those slots will again be bounded by a trace independent of occupancy. On a main block the sum of observed cross coefficients is bounded by a fixed multiple of \(\sum_{\lambda:v_\lambda(k)>0} w_\lambda\). Each such sum has boundedly many terms and each \(w_\lambda\) occurs in boundedly many blocks. The list therefore satisfies \(\mathcal D_n\) uniformly. On residual blocks use the same argument as (R9), since \(C\le C_1 B\) and \(\|h\|_\infty\) is uniformly bounded. Thus main and residual blocks can be placed with uniformly bounded occupancy as in CE5 Section 4. In particular at any one cell the sum of absolute values of all normalized \(d_{pi}/\sqrt{\pi_x}\) is rapidly small in \(R\). The sum of the diagonal heat entries there is bounded by \(C e^{-cR}\) uniformly for \(t\in[t_0,t_1]\), by (CE5.7) and bounded occupancy of the main and residual parts.

Use the conditional law of FE, with the extension to positive effects in [RD Section 6](../equivalence_20261227b/focus_rank_dilation.md). At a secondary cell set \(F_c=\sigma^{-2}\sum d_{pi,x}(V_p V_i-\delta_{pi})\), \(G_c=\mathbb E F_c F_c^\top\), with \(d_{pi,x}\) already divided by the square root of cell mass. As before the entrywise absolute sum of \(G_c\) is rapidly small. If \((E_l)_l\) are the simultaneous effects after expressing the tuples divided by \(1-\delta\) in the enlarged alphabet from FE3, and \((\gamma_l)_l\) the coefficients representing zero as there, the centered high variables require covariance contributions
\[
                          (1-\delta) E_l+\gamma_l(\delta I-G_c).
\]
Use two independent sign vectors per \(l\), one for each summand, with the same conditional density multiplier \(W_l\) from FE Section 7.2. This preserves all covariance and third moments used by FE. The effects \(E_l\) are block diagonal on blocks of uniformly bounded size, with zero-tuple private slots represented by singleton blocks. The absolute row sums of their positive square roots are therefore uniformly bounded. The same holds for \((\delta I-G_c)^{1/2}\) by the convergent binomial expansion in the maximum row-sum norm. Thus the individual high scalar conditional labels have a uniform bound even with arbitrary private occupancy. It is the individual bound, together with the trace estimate, that gives the required positive density margin.

Use the same mean motion on the cells and the ordinary low motions of FE. On extra slots use diagonal heat at the indicated energies, including at the root. Every positive cell entry of the low step with its mean has a uniform strictly positive density margin on the whole compact interval. The total high correction is \(O(R^C e^{-cR})\) there by the entry estimates above and the polynomial root size. Off the allowed cell edges all transitions vanish. The number of outcomes and the sign padding are fixed for one final cutoff, giving a finite positive floor on the positive probabilities. The complete cutoffs and all words follow by FE Section 8 with compression for unobserved low-high inputs and exact propagation on the observed pair products as in CE5. All motions commute on the entire microscopic space because the conditional decomposition is fixed, the mean and low blocks use one common mean step with scalar factors, and all high actions are diagonal in the same slots. This proves the construction. Necessity and the exact formulas are as stated by D3. \(\square\)

## 4. Implications and examples

The conclusion specifically concerns arbitrary real lists inside a prescribed compact positive interval, without a dependence of the microscopic law on the individual times in it. It does not supply one uniform jump bound over all positive times.

If the matrix \(B\) has a finite set of energy offsets on each bounded-dimensional family, globally the interaction graph has uniformly bounded degree whenever the resulting energy labels have bounded multiplicity. A simpler sufficient hypothesis is that every nonzero interaction changes one of a fixed finite list of real energy differences. Then any ball has at most \(C(1+R)^p\) levels, where \(p\) is the number of differences, by counting integer combinations. This recovers the individual threshold even when the matrix entries at the retained edges have order-one norm. The same conclusion uses an approximation by such graphs under the stronger two tests in (CE5.2), allowing all interactions to be nonzero.

There is an instructive limitation in reading these examples. If every interaction changes energy by bounded amounts, any low pair coefficient outside the observed band arises from the low-to-high multiplication. Neither \(\mathcal D_n(w)\) nor (A) supplies any bound on those individual cross entries before the separate counting tests are imposed. Conversely, the sharp lower obstruction at a prescribed finite list of rank at most \(n\) can be absent, which is why the theorem states a truncated minimum in that case.
