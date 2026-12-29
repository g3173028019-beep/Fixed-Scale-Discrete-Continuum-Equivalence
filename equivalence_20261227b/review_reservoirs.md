# Independent review of connected infinite reservoirs

**Finding.** I found no blocking defect in [CR](compact_reservoirs.md). The replacement of the final balancing coordinate by two families of cylinders and a local Hermitian flow yields the stated sufficient dimensions \(3d+3,\ 4d+3,\ 5d+4\), respectively. For the four-torus with an observed basis of phases this gives a compact-error interval of \(13\) through \(15\), using the earlier [KF lower bound](../dimensions_20261227/kernel_freedom.md). The three upper bounds concern separate constructions. I checked the changes against [CT](compact_tracks.md), [CI](compact_immersion.md), [KL](../dimensions_20261227/kernel_lattice.md) and [KT](../dimensions_20261227/kernel_anytime.md).

## 1. The addresses and the cylinder construction

For CT with CI the address has \(2d+3\) coordinates for \(z\) and \(d\) for \(v\). At any point of a sheet the frequency is determined by \(v+\Phi(z)\). In particular two different sheets have no common address. A path in the integer box projects to jumps bounded by the fixed Lipschitz constant of \(\Phi\). Nearby frequencies have box radii differing by \(O(1)\); clamping to the smaller box and changing \(p\) gives the Hausdorff estimate. The anchor is \((0,p)\). At a terminal row the last identity layer of CT and the cancellation of the preceding unitary give \(p=k(a)+v+O(1)\), including when the terminal's own coefficient vanishes and only an adjoint contribution is active.

For the weak and logarithmic estimates the address dimensions are respectively
\[
     d+2+d+(2d+1)=4d+3,\qquad
     2d+3+d+(2d+1)=5d+4.
\]
The word-ball lists are connected by paths toward the identity, with jump bounds on the embedded coordinates. For the logarithmic estimate a generator can change the shifted slot \(p-v\) by a bounded amount. The map \(\Psi\) is Lipschitz on these changes by its nearest-neighbor construction. It is injective, so both the state and \(p\) are recovered from \((\Psi(p-v),j,\ell,b,v,J)\). At a leaf, cancellation \(B_{L-1}^*F_{L-1}=I\) recovers the raw slot before the incidence test. A nearby slot in the folded layout need not itself have nearby frequency, so this cancellation is important. Changing the word-ball radius by a bounded amount costs a bounded number of generator steps. In all three cases the \(O(1+|p|)\) radius and anchor conclusions follow, without clipping the original circuit addresses.

There is room for at least \(d+1\) coordinates in each block and for the anchor's at most \(2d\) active axes in the second block. The clipping and sign folding on the **frequency type** have fixed Lipschitz bound and multiplicity at most \((2H_1+1)^d\) up to rounding. The unsplit [D1](../dimensions_20261227/duality_max.md) controls multiplicity of centers in each block over all types. Thus for any fixed full lattice point there are only polynomially many \(p\) for which either cylinder in (CR1) contains it. The connection paths use a fixed second block \(\iota(p)\) and hence have multiplicity at most one over \(p\). The anchor and the last point of the connecting path join all components of (CR1).

The Hausdorff estimate for the cylinders uses D1 at the **same base point** for the two labels. The coordinatewise connecting paths have bounded endpoint changes, so corresponding segments have bounded Hausdorff distance. A cylinder point can first change its unconstrained block to the chosen center and then change the other block without leaving the union. The resulting path is coordinatewise monotone, and each visited \(w\) obeys
\[
        |y-w|_1+|w|_1\le |y-o_p|_1+|o_p|_1
                   \le |y|_1+2|o_p|_1 .
\]
The initial path needed for a point of \(E_p\) or \(I_p\) stays in the stated \(O(1+|p|)\) ball. These facts give (CR2) with constants independent of the final cutoff. Loop erasure preserves the estimate.

## 2. The frame, the inner compression and realification

The new frame is in counting coordinates on the channel Hilbert sum. Its conditional function values require division by \(\sqrt{\pi(y,h)}\) only once. Each replicated ordinary row contributes its original ordinary and weighted Gram matrices since \(\sum_y\theta_p(y)^2=1\), even when the row contains several adjacent frequencies and chooses just one of them to determine its replication. The head block shares the same factor \(\sqrt{\mu(y)}\) across **all** its channels, so the nondiagonal compressed multiplications there also give their original Gram. Inner-product identities hold on the full high input space by the bounded frame and diagonal multipliers.

The anchor gives \(Z_p\ge\mu(y_p)\ge e^{-C(1+|p|)}\). A simplex group has matrix \(R_{p,y}\) equal to a fixed invertible simplex matrix times a constant multiple of \(b_p\sqrt{\mu(y)/Z_p}\). In particular its inverse costs at most \(C b_p^{-1}\mu(y)^{-1/2}\) since \(Z_p\le1\). Its direct norm costs at most \(C e^{C|p|}\sqrt{\mu(y)}\). The factor \(p_0\) is absent in this calculation because it belongs to the passage from counting coordinates to conditional function values.

Every row contributing at an inner column either belongs to the head block or chooses a nearby \(O(1+H)\) frequency for replication. The principal circuits are completely outside this region. Taking \(H_1\) sufficiently large thus gives an identical \(\sqrt{\mu(y)}\) factor at every location for each such row. For \(\Pi\) the inner frequency projector this proves
\[
    \Pi Q_y^*Q_y=\mu(y)\Pi,\qquad
    \Pi Q_y^*C'_iQ_y=\mu(y)\Pi A_i .
\]
In particular \(\mu(y)^{-1/2}Q_y\Pi\) is an isometry on its initial space. This gives both operator identities in (CR5) and the norm bound, independent of how small \(\mu(y)\) is. These are local compressions at each \(y\), with no long edge between two different locations.

In the outer part \(G\) vanishes on heads. Their omission from the complex computation does not alter \(F^*G\), whose full expression is \([I,A_1,\ldots,A_m]^*\Lambda_{\rm out}[I,A_1,\ldots,A_m]\). The separation in KT §4 keeps every active outer and adjoint incidence in the positive support of \(b_p\), including finite shifts on either side. The real-part scalar products after splitting the ordinary complex rows agree with the underlying real input scalar products. The real head channels were already in conjugate real form, and the inner operator can be formed on this real Hilbert space. Realification at most doubles the ordinary channel count and does not move their locations.

## 3. Bounds before completing the flows

On a replicated row, \(G\) has a Gaussian multiplier and the normalization costs at most \(e^{C|p|}\sqrt{\mu(y)}\). For an unreplicated active terminal row the fixed-address radius is \(O(1+|p|)\), so inserting \(\sqrt{\mu(y)}\) into the upper bound likewise costs at most \(e^{C(1+|p|)}\). The internal recurrence costs \(\exp(-c R^2+O(R\log R))\) at the window's lower radius \(R\), with the CT and wide-window depths no larger in order. In the wide case \(|p|\le C R^{25/16}\), so \(R^2\ge c' |p|^{32/25}\). Consequently any fixed \(1<\kappa<32/25\) leaves a strict margin for absorbing the normalization. The lower incidence bound on \(|p|\) relative to \(H\) is only needed for active incidences. Inactive padded rows can carry zero requirements.

For the edge to a reservoir \(X_{a,\alpha}=H'_{a,p}R_\alpha^{-1}\), the two mass factors combine to \(\sqrt{\mu(y)/\mu(y')}\), bounded at a fixed displacement. The conjugate contribution to the residual on \(\alpha\) multiplies this again by \(F_a\), leaving \(\sqrt{\mu(y')}\) up to another bounded factor and \(e^{C|p|}\). The \(p\)-neighborhood in frequency has bounded width independently of \(H\). At a lattice location each assigned group receives at most polynomially many incidences in \(H\). Since the relevant frequencies have \(|p|\ge cH\), all these losses are absorbed by decreasing the positive decay exponent coefficient in (CR7). The Hermitian correction \(X\) makes \(H''\) vanish on ordinary nonreservoir rows, and the remaining totals are \(T_{\alpha,q}=R_\alpha^*H''_{\alpha,q}\), with a full factor \(\mu(y)\) as needed.

## 4. Absolute convergence, divergences and operator normalization

For distinct frequencies \(p,q\) the block identity \((F^*H'')_{pq}=(F^*H'')_{qp}^*\) gives
\[
       \sum_{\alpha\in p}T_{\alpha,q}
                         =\sum_{\beta\in q}T_{\beta,p}^* .
\]
These sums converge absolutely by (CR7). The Hausdorff bound allows every \(q\)-vertex to attach to a nearby \(p\)-vertex. Replacing each \(p\)-path edge by two edges through a neighboring \(q\)-vertex increases the jump bound by a fixed amount and the path inequality by a fixed additive constant, not by a multiple of the number of steps. This is because every new intermediate vertex stays within fixed distance of a vertex satisfying the original bound. Removing loops ensures each starting charge is counted at most once at a given edge.

For \(w\) on a path from \(y\), the sign of the exponent in (CR8) follows from \(0<\rho<1\) and
\[
       |y|_1\ge |w|_1+|y-w|_1-C(1+|p|),\qquad
       \mu(y)\le\mu(w)\rho^{|y-w|_1}\rho^{-C(1+|p|)}.
\]
There are at most two initial charges per lattice point in this pair of lists. The sum of \(\rho^{|y-w|_1}\) over all \(y\) is \(((1+\rho)/(1-\rho))^n\). The additional exponent linear in \(|p|\) is absorbed because \(\kappa>1\). This proves absolute convergence at every edge with the required \(\mu(w)\) factor. At each vertex only finitely many edges can occur by geometry, so summing the finite path divergences is valid. At the sink the zero total charge gives precisely its own prescribed divergence. An edge oriented from \(\alpha\in p\) to \(\beta\in q\) contributes \(Y_{\alpha\beta}\) to the \(p\)-divergence and \(-Y_{\alpha\beta}\) to the \(q\)-divergence. The latter charge was \(-T_{\beta,p}^*\), so the adjoint reverse matrix yields exactly the \(q\)-row total. For one list the skew-Hermitian charge has zero sum, and the negative reverse flow is its adjoint. The Hermitian part needs just a diagonal entry.

The normalized final matrix satisfies
\[
  \sum_{\beta\in q}
            (R_\alpha^{-*}Y_{\alpha\beta}R_\beta^{-1})R_\beta
       =R_\alpha^{-*}T_{\alpha,q}=H''_{\alpha,q}.
\]
The mass loss from the two inverses is canceled by \(\mu(w)\) since adjacent weights are comparable. The remaining polynomial factors are again dominated by the superlinear decay. Row and column counts bounded polynomially in \(H\) yield a bounded self-adjoint operator of norm smaller than every inverse power of \(H\). The argument neither assumes an infinite tree can be peeled from its leaves nor estimates a flow by the count of all paths through an edge. It uses the summable **absolute charges** and the path inequality.

## 5. Probability step, spectral cutoff and tails

The product geometric walk has a gap off the constants by the tensor splitting in [D §4](../dimensions_20261227/duality_max.md). With \(N\) at least the uniform jump distance and large enough for the complementary norm bound, its \(N\)-th power has a common positive lower bound on every required pair by one-step coverage and holding. It acts on cluster means and on each low coefficient after averaging with weights \(p_0,1-p_0\). This leaves constants invariant and kills fiber-mean-zero contributions. For a counting-coordinate high matrix element the factor in the probability row, after division by the destination conditional law, is \(\sqrt{\pi(y',h')/\pi(y,h)}\). All active ratios are bounded independently of \(H\); the conditional label norms and counts are polynomial in \(H\) by KT §2.1. This makes the high correction strictly dominated by the fixed positive heat-density margin of the low sum times the mean motion. The complement of the designated cutoff has absolute spectral norm below the half-time threshold, so squaring introduces no hidden eigenvalues there.

At a low-to-high boundary the function coefficient of a high label at a head is \(\sqrt{\mu(y)}/\sqrt{\mu(y)p_0}=p_0^{-1/2}\). Conversely multiplying a boundary high input by the relevant observed phase produces \(p_0^{-1}\) on the heads and zero on ordinary clusters in the specified low coordinate. Averaging with \(p_0\) gives one. There is no high constant output since the negative observed frequency is low. The remaining high equations follow from the two propagated identities. The invariant low projection for a flat quotient commutes with the half step, and the ordinary low kernel is replaced by the average of positive heat densities on the cover as in KTQ. The high norm estimate is unchanged. Splitting duplicate atoms preserves all the conditional moments and gives the stated full-lattice coverage.

Replication does not change the residual Gram, including on high-frequency tails. The only channels requiring pointwise multiplication in the compactness argument are the principal ones, which stayed in a single copy. The Fourier truncation estimates of CT and KT therefore survive on the whole reached input space, with restriction to invariant inputs allowed. This verifies the improvement by one spatial coordinate for each of the three rates. This review is analytic and does not certify an optimal dimension.
