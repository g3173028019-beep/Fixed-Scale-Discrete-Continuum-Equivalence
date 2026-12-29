# Every sufficiently large common box in two extra lattice dimensions

27 December 2026. This is the existence direction complementary to [GA](growth_max_stencil_all.md). It uses the exact comparison of [GU](growth_max_uniform.md) before its final placement. The physical lattice gains one more coordinate than in GU. Its role is to give repeated copies of finitely many conditional sites while keeping a common set of allowed displacements. The entries vary with position.

## 1. Result

**Theorem GB.** Let \(X\) be a flat \(d\)-torus or a specified finite free affine quotient as in GU. Fix \(a>0\), \(n\ge d+2\), a finite complete Laplace cutoff \(\Lambda\), and \(0<\tau_0\le\tau_1<\infty\). There exists an integer \(R_0\) such that **every** integer box
\[
                        S=\prod_{i=1}^n[-R_i,R_i]\cap\mathbb Z^n,
                         \qquad R_i\ge R_0                       \tag{95}
\]
is the exact common displacement set of a reversible positive semidefinite family \(P_\tau\) on all of \(a\mathbb Z^n\) with one strictly positive stationary probability and one unital real isometry \(U\) on \(L^2(X)\). Every entry on \(S\) is bounded below by a common positive number, for all sites and times. Each transition satisfies
\[
           P_\tau U=UK_\tau,\qquad P_\tau M_{Uf}U=UK_\tau M_f       \tag{96}
\]
for every observed \(f\), and has exactly the prescribed complete spectral cutoff at \(e^{-\tau\Lambda}\), also for all smaller cutoffs. The observed tuple may take only finitely many values. All strictly positive-gap words agree, including mixed times. No hidden-sector commutation is required or asserted for the family.

One may prescribe any finite derivative order and any positive tolerance for (38)–(39) of GU, with a possibly larger \(R_0\). The analytic rates then have the same strictly positive floor for **all** displacements in the box at **all real positions**. The floor may depend on the chosen box, as is necessary by counting. Every realization uses the prescribed nonzero spacing without a limit. Only the **support** is translation invariant; the probabilities and stationary weights need not be.

**Sharp consequence.** For a positive-gap comparison containing a character basis of a flat \(d\)-torus, under the hypothesis of a nontrivial common finite displacement set on the full Euclidean lattice, the possible integers are exactly
\[
                              n\ge d+2 .
\]
The lower bound for \(n\le d\) is C6 and that for \(n=d+1\) is GA. Thus the first square four-torus phases need and admit six lattice dimensions under the common-stencil requirement, versus five if the longer displacements can vary. For a full torus cutoff of generated lattice rank \(r>0\) replace \(d\) by \(r\), by restricting to \(r\) independent visible frequencies for necessity and using a basis of the whole generated subgroup for sufficiency, exactly as in GC §1. No threshold for arbitrary quotient bands follows solely from the upper bound.

## 2. A one-dimensional stationary motion with a prescribed interval of moves

Let \(\rho(k)=c_b b^{|k|}\), \(0<b<1\), on \(\mathbb Z\). Use the reversible geometric walk \(D_b\) of GU §3. For any integer \(r\ge1\), put \(K=D_b^r\), which has exact support \([-r,r]\) in displacement, a uniform positive entry floor there, and \(\|K|_{1^\perp}\|\le\theta_b^r<1\).

**Lemma GB1.** For any finite interval \(I\subset\mathbb Z\) containing \([-r,r]\), there is a \(\rho\)-stationary stochastic matrix \(K_I\) with exact displacement support \(I\) at every starting point and a uniform positive floor on it. For any \(\varepsilon>0\) the following three bounds can hold simultaneously:
\[
  \begin{split}
       \sup_k\sum_l|K_I(k,l)-K(k,l)|&<\varepsilon,\\
       \sup_k\sum_l|K_I^*(k,l)-K(k,l)|&<\varepsilon,\\
                     \|K_I-K\|_{L^2(\rho)}&<\varepsilon ,
  \end{split}                                                       \tag{97}
\]
where \(K_I^*\) is the adjoint for \(\rho\). Reversibility of \(K_I\) is unnecessary and would be impossible for an asymmetric \(I\).

**Proof.** Start with the stationary two-point masses \(F(k,l)=\rho(k)K(k,l)\). For each extra displacement \(z\in I\setminus[-r,r]\) and every \(k\), add mass
\[
                  \alpha\,\min\{\rho(k),\rho(k+z)\}
\]
along every directed edge of the cycle \(k\to k+z\to k+z-\operatorname{sgn}z\to\cdots\to k\). At each visited vertex subtract that same mass from the diagonal. Each operation preserves both marginals. The returning steps use only \(\pm1\). At a given vertex \(j\) there are at most \(|z|+1\) cycles for this \(z\), and their mass per cycle is at most \(\alpha b^{-|z|}\rho(j)\). Thus the total diagonal subtraction there is at most \(\alpha C_I\rho(j)\) for a finite constant \(C_I\). Choose \(\alpha>0\) so small that this is below half the original diagonal and \(2\alpha C_I<\varepsilon\). Divide the resulting flows by their source masses. All entries are positive precisely on the desired interval, and each new displacement has probability at least \(\alpha b^{|z|}\). The absolute changes per row and adjoint row are bounded by \(2\alpha C_I\). For a matrix \(E\) with these two absolute row bounds, Cauchy–Schwarz gives \(|Ef(k)|^2\le(2\alpha C_I)\sum_l|E(k,l)||f(l)|^2\). Integrating and applying the adjoint bound proves the operator estimate. For \(I=[-r,r]\) simply use \(K\). \(\square\)

## 3. A possibly asymmetric intermediate cell step

Use GU in **cell dimension** \(n-1\ge d+1\), on the time interval \([\tau_0/2,\tau_1/2]\). The coarse cells \(y\in\mathbb Z^{n-1}\) carry the geometric product law \(\mu\) of (40) of GU. After passage to group orbits and equal replication, each cell contains exactly \(m\) internal sites of equal masses \(\mu(y)/m\), where \(m\) is finite and independent of \(y\). The half-time spectral threshold is bounded below by
\[
                           \beta=e^{-\tau_1\Lambda/2}>0 .
\]
We will use a modification of the mean matrix in GU §3 in order to prescribe even and odd sidelength parameters in (95) without a circular dependence between \(m\) and the jump radii.

Choose \(N\ge d+1\) with \(\theta_b^N<\beta/4\). Reserve \(0<\lambda<\min(1/2,\beta/4)\), possibly much smaller for the regularity claim. In place of \(K_N=(D_b^{\otimes(n-1)})^N\) in (45) of GU, use
\[
                         B_{\rm cell}=(1-\lambda)K_N+\lambda C,
                                                                    \tag{98}
\]
where \(C\) can be **any** stochastic \(\mu\)-stationary matrix with bounded jumps. On slots average uniformly as in (45). This matrix and its weighted adjoint preserve constants, have norm at most \(\theta_b^N+\lambda<\beta/2\) off constants, and each dominates half the old mean matrix entrywise. Thus in (46)–(47) of GU use twice the old domination constant. These choices are independent of \(C\). In particular all frequency thresholds, conditional laws, group reduction and the cell count \(m\) can be fixed **before** specifying \(C\).

For clarity, the following properties of the resulting intermediate family \(Q_\tau\) are precisely what is used below. In (50) of GU the low channel matrices are now (98) with slot averaging, and all higher channels are unchanged. Each low channel is a contraction, preserving the constant both forwards and backwards. The high contractions remain self-adjoint. The conditional orthogonality makes the direct-sum argument valid without self-adjointness of (98), since both mean-zero and constant spaces reduce it. The ratio estimate for a transition entry uses only the entrywise domination and the shared low matrix. Hence \(Q_\tau\) is real, stochastic and stationary, though potentially asymmetric. Write \(w^0(y,i)=\mu(y)/m\) for its masses, \(0\le i<m\), and \(U_0\) for the common embedding. Then
\[
 \begin{split}
      Q_\tau U_0&=Q_\tau^* U_0=U_0 K_{\tau/2},\\
      Q_\tau M_{U_0 f}U_0&=U_0 K_{\tau/2}M_f,\\
          \|Q_\tau|_{(U_0 V_\Lambda)^\perp}\|
                                      &<e^{-\tau\Lambda/2}.         \tag{99}
 \end{split}
\]
Here \(V_\Lambda\) is the prescribed smooth cutoff. The first two equalities follow from (48)–(50) of GU, since the two profiles seen by any low output and a visible shift are constant. For the final bound, the non-designated part of the low channels has norm below \(\beta/2\) before the multiplier. The high channels have norm uniformly below \(\beta\) by the frequency choice of GU. Designated modes outside the cutoff have heat multiplier strictly below \(e^{-\tau\Lambda/2}\), with a gap to the first omitted eigenvalue. All the relevant subspaces reduce both operators. Equivariance and the adjoint identities descend to the quotient as before.

The support of \(Q_\tau\) consists of every internal pair \((i,i')\) on each allowed pair of cells for (98). More quantitatively, the entry divided by \(B_{\rm cell}(y,y')/m\) differs by less than any prescribed \(\rho_0\in(0,c_*/2)\) from
\[
      F_\tau(i,i')=|G|^{-1}\sum_{g\in G}
                           k_{\tau/2}(\theta(i)-g\theta(i')),        \tag{100}
\]
where \(c_*\) is the lower heat-density bound on the half-time interval. This is (51) in GU, and \(F_\tau\) is symmetric by the change \(g\mapsto g^{-1}\) and isometry invariance of the density. The analogous estimate holds for the adjoint with \(B_{\rm cell}^*\). There is an equal number of internal sites for each grid angle by the equal conditional law used there. Use the same grid-angle map \(i\mapsto\theta(i)\) in every cell, allowing cellwise permutations only within each fixed angle. Order the labels cyclically so that each increment \(i\mapsto i+1\bmod m\) changes every angle coordinate by at most \(2\pi/Q_0\) in circle distance, where \(Q_0\) is the freely enlargeable phase-grid order. For example, enumerate all tuples of grid digits in base \(Q_0\), repeating this entire enumeration equally often. Even a carried digit changes by only one grid step in circle distance.

## 4. Unrolling the internal labels on a last coordinate

Choose \(r\ge1\) with \(\theta_{b'}^r<\beta/4\) for a geometric probability \(\rho(k)=c_{b'}(b')^{|k|}\), \(1/2\le b'<1\), independent of \(\mu\). Let \(0<\varepsilon<\beta/4\). These and the previous constants can be fixed before selecting the desired displacement box. For each \(R_i\) set
\[
                 I_i=[-\lfloor R_i/2\rfloor,\ \lceil R_i/2\rceil]
                                \cap\mathbb Z .
\]
Take \(R_0\) large enough that each \(I_i\) contains \([-N,N]\) for \(i<n\), and \(I_n\) contains \([-mr-(m-1),\,mr+(m-1)]\). In (98) use as \(C\) the product of stationary interval motions from GB1 on the first \(n-1\) axes with support \(I_i\), using the corresponding geometric coordinate law of \(\mu\). Thus (98) has exactly the displacement set \(\prod_{i<n} I_i\), and a strictly positive floor throughout it. Its adjoint has the reflected displacement set.

Represent the physical lattice point \((y,j)\in\mathbb Z^{n-1}\times\mathbb Z\) uniquely as \((y,m k+i)\), \(0\le i<m,\ k\in\mathbb Z\), including negative \(j\). Give this point mass
\[
                            w(y,m k+i)=\mu(y)\rho(k)/m .
\]
For each ordered residue pair \(i,i'\), the set
\[
             J_{ii'}=\{l\in\mathbb Z: ml+i'-i\in I_n\}            \tag{101}
\]
is a finite interval containing \([-r,r]\). Use GB1 to choose a \(\rho\)-stationary \(K_{ii'}\) with this exact set of allowed displacements and the three \(\varepsilon\)-estimates in (97) from \(K=D_{b'}^r\). Only finitely many pairs occur, so their positive entries have a common positive floor. Define an intermediate step by
\[
    W_\tau((y,m k+i),(y',m k'+i'))
          = Q_\tau((y,i),(y',i'))\,K_{ii'}(k,k') .                 \tag{102}
\]
This is stochastic. Summing the incoming weighted entries first over \(k\) uses stationarity of \(K_{ii'}\) for each pair, then stationarity of \(Q_\tau\); the result is exactly the prescribed destination mass. The adjoint has the formula with \(Q_\tau^*\) and \(K_{i'i}^*\). Most importantly, (101) gives the **same** displacement set \(\mathcal I=\prod_i I_i\) at every lattice point, and the finite positive lower bound for (102) is uniform over starting points, times and all allowed moves. No divisibility assumption on the requested radii is used.

## 5. Hidden spectrum and the final self-adjoint step

Let \(J\) copy a function on the cell and residue variables to every \(k\) without changing its value. It is an isometry. Both \(W_\tau J=JQ_\tau\) and \(W_\tau^*J=JQ_\tau^*\) hold because each copy motion and its adjoint preserve 1. On the orthogonal complement, functions have zero \(\rho\)-mean separately for each cell and residue. All the vertical matrices there have norm at most \(\theta_{b'}^r+\varepsilon<\beta/2\). Jensen's inequality in the row probabilities of \(Q_\tau\) gives
\[
     \|W_\tau F\|^2\le
       \sum_{a} w^0(a)\sum_{a'} Q_\tau(a,a')
                       (\theta_{b'}^r+\varepsilon)^2\|F(a',\cdot)\|^2
              =(\theta_{b'}^r+\varepsilon)^2\|F\|^2               \tag{103}
\]
on this complement, where \(a,a'\) in the sum denote cell-residue pairs.

Put \(U=J U_0\) and
\[
                              P_\tau=W_\tau^*W_\tau .
\]
The step is stochastic, reversible and positive semidefinite. Using (99) twice proves (96), since multiplication by a copied function commutes with copying. Equations (99) and (103) put the norm on the whole complementary space strictly below \(e^{-\tau\Lambda}\). Hence the spectral assertion, also for smaller cutoffs. All strictly positive-gap words follow by composition from the right. The old null directions persist under \(J\); in particular the replication nullspace of GU gives infinite nullity. The copied high block there is \(b_v(\tau/2)^2 W_v^2\). It remains noncompact since the orthonormal sequence with half-time diagonal expectations bounded below by \(c>0\) has squared-motion diagonal expectations \(\|Q_\tau e_j\|^2\ge|\langle Q_\tau e_j,e_j\rangle|^2\ge c^2\). The spectral proof only uses the half-time motion as a factor in a matrix product. It does not impose a Markov semigroup on the hidden space.

Since \(W_\tau^*\) has exactly the displacements \(-\mathcal I\) at every site, \(P_\tau\) has exactly \(-\mathcal I+\mathcal I=S\) everywhere, by positivity of every two-step path. Odd radii are attained because \(W_\tau\) need not be reversible. Every entry on this box is at least the product of the two intermediate positive floors. The adjoint floor follows either from the adjoint construction or from bounded ratios of \(w\) on the finite range. Scale the lattice by \(a\). This proves the main support and observation claims.

## 6. Smoothness with the same strictly positive box at all real positions

We show that the neighboring displacement laws of \(W_\tau\) and \(W_\tau^*\) can each vary arbitrarily little in \(\ell^1\), uniformly over times, even with (95). The same follows for \(P_\tau\), with the sum of the two bounds. Indeed if \(p_x(z),q_x(z)\) are the displacement probabilities of two factors, the product has probabilities \(\sum_v p_x(v)q_{x+v}(z-v)\). A simultaneous unit change \(x\mapsto x+e\) and the triangle inequality give precisely this sum bound.

For a power \(D_b^N\) of the one-dimensional geometric walk of GU, both
\[
    \sup_j\|D_b^N(j+1,\cdot)-D_b^N(j,\cdot)\|_1,\qquad
    \sup_j\sum_l|D_b^N(j,l+1)-D_b^N(j,l)|
\]
can be made below \(\zeta>0\) by first choosing \(b\) sufficiently close to 1 and taking \(N\) sufficiently large afterwards. The first bound is (53) of GU, by comparing the first \(q\) steps with the symmetric lazy walk. For the second, compare the **last** \(q\) steps, a convex combination of rows each within \(q(1-b)\) of a translate of the centered \(2q\)-bit binomial law. Its unit-shift difference has \(\ell^1\) norm \(2\binom{2q}q4^{-q}\). Thus \(2q(1-b)+2\binom{2q}q4^{-q}\) suffices for either bound, uniformly over \(N\ge q\). These two statements apply to either coordinate change in the product \(K_N\) and independently to \(K=D_{b'}^r\), with \(r\) then chosen large enough for (103). They also give adjacent log mass differences arbitrarily small via (40) and the vertical copy law.

For both (98) and its adjoint, the simultaneous unit change of horizontal source and destination gives a row difference at most \(2\zeta+2\lambda\), since the additional cell matrix and its adjoint are stochastic. The two entries of \(Q_\tau\) or \(Q_\tau^*\) after that change differ in summed absolute value by at most
\[
                       2\rho_0+c^*(2\zeta+2\lambda),
\]
where \(c^*=\sup_{\tau,\theta} k_{\tau/2}(\theta)\); use (100) and sum over the \(m\) target labels. The vertical copy kernels are unchanged, so the same bound holds for the lift. For a simultaneous unit change of vertical physical coordinates, the residues move by one modulo \(m\) and each copy index changes by either zero or one. Keeping cell positions fixed, the sum of the absolute differences in the \(Q_\tau\) or \(Q_\tau^*\) part is at most \(2\rho_0+C_G/Q_0\), by (100) and the common Lipschitz bound for the heat densities on the half-time interval. The copy part contributes at most \(2\varepsilon+2\zeta\), since the old and new ordered kernels in (101), also for adjoints, are each within \(\varepsilon\) of the same \(K\) by (97). One may use the triangle inequality on (102) first in the cell-residue factors and then in the copy factors; the unchanged stochastic factors sum to one. The estimate allows the carry to affect only some destinations.

All these bounds can be met in a consistent order: prescribe \(\rho_0,\lambda,\zeta,\varepsilon\) sufficiently small, choose \(b,b'\) close to one and \(N,r\) sufficiently large, then the GU profile widths and phase-grid order \(Q_0\), then \(m\), and lastly the threshold \(R_0\) for the desired boxes. Apply (56) of GU to the final reversible laws. It gives a real analytic interpolation of the weights and all the rates with the prescribed derivative estimates. Its convex averages retain the common lower probability bound for every \(z\in S\), and no displacement outside \(S\) is introduced. This proves GB. \(\square\)

The result is existential for all sufficiently large boxes. No estimate of the least feasible box for a particular spectrum follows. A fixed translation-invariant **probability law** on the full infinite lattice is a different condition. For example if an allowed nonzero move \(z\) and its reverse have site-independent positive probabilities, detailed balance would force a two-sided geometric progression for the masses along each line \(x+\mathbb Z z\), incompatible with summability. For an entire time interval with a uniform full-rank box, [GJ](growth_max_stencil_commutation.md) proves that imposing pairwise commutation on the full hidden sector in addition to the mixed-time identities is impossible.
