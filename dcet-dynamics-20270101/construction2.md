# Sharp displacement cost for arbitrarily small hidden time asymmetry

Sections 1–7 settle the fixed-time near-balance tradeoff in the critical dimension. Sections 8–9 address a smaller placement. Without a stationary tail hypothesis, any such realization would require independent binary choices at positive density along a path in its spatial coefficient hull. On a line this entails positive spatial topological entropy. The resulting obstruction is sharp for the coefficient class of §8.1.

Fix the first band of the square \(d\)-torus, \(d\ge1\), one heat step of length \(t>0\), and a finite strictly positive affine likelihood experiment spanning this band. Work at any prescribed microscopic spacing. The reference law consists of **all** stationary words, including arbitrary positive integer gaps. Require a countable hidden Markov site model in \(d\) placement dimensions with bidirectional support and
\[
        \left|\log\frac{\pi_x P_{xy}}{\pi_yP_{yx}}\right|
                           \le\varepsilon                         \tag{S1}
\]
on every edge. The jump ratio is the supremal jump divided by the spacing.

**Theorem.** The least possible jump ratio, up to constants depending on the fixed experiment, has order
\[
                    (\log\log(1/\varepsilon))^{1/d}
                 \qquad(\varepsilon\downarrow0).                 \tag{S2}
\]
The upper bound gives an irreducible aperiodic model with strictly positive likelihoods. The transported first band is isometric, and both the forward and the reversed transition act on it by the correct heat multipliers. No fixed spectral cutoff on the invisible complement is required or claimed here. The [earlier construction](construction.md) gives a different tradeoff when that cutoff and commuting mixed times are required.

The lower bound is immediate from [(J5)](../dcet-fractals-chaos/jump-review.md), since the total variation distance between the stationary edge law and its transpose is at most \((e^\varepsilon-1)/2\). The same order (S2) holds if the constraint uses only that total variation distance, or only the stationary relative entropy rate against reversal. For entropy use Pinsker's inequality in the lower bound and (S1) in the upper bound.

The upper bound combines a finite reversible Fourier model with unbounded higher frequencies. A scalar return identity holds for every product of two projections. This lets the finite model run in repeated spatial blocks with changes of the block label allowed only at their ends. The main point is to remove one redundant block label at a time as a frequency grows. A finite change of basis, implemented in stages along that frequency coordinate, brings both the incoming and outgoing preparations to one site at the moment of removal. No positive observation time and no spacing depends on word length.

## 1. A finite Fourier block with a coordinatewise boundary

Use the real orthonormal basis \(\phi_p\) of products of the normalized sine and cosine functions in each coordinate, including the constant. The index \(p\) includes phase choices. Write \(k(p)\in\mathbb N_0^d\) for its unsigned frequencies, \(h(p)=\|k(p)\|_\infty\) and \(E_p=|k(p)|_2^2\). The letter indices \(i\) denote the unit and the real first band. Set
\[
          T^i_{pq}=\int \phi_p\phi_i\phi_q,\qquad
          X^i_{pq}=e^{-t(E_p+E_q)/2}T^i_{pq}.
\]
The coefficients are zero unless the unsigned frequencies agree or change in a single coordinate by one. Word probabilities or moments are products of the matrices \(X^i\) between constant basis vectors. We use linearity to treat the likelihoods at the end.

Here is the finite block used below. Take a large power of two \(M\) and \(b=M/2+1\). For fixed integers \(H_*,T>0\) independent of \(M\) set \(m=H_*+Tb\). Retain \(F=\{p:h(p)\le m\}\). Denote by \(\varphi_M\) the fold of the cycle of length \(M\) onto \(\{0,\ldots,M-1\}\), assigning in cyclic order \(0,2,\ldots,M-2,M-1,M-3,\ldots,1\). Define for \(0\le k\le m\)
\[
      x(k)=\varphi_M\left(M/2+
                  3\left\lfloor (k-H_*)_+/T\right\rfloor\bmod M\right).
                                                                    \tag{S3}
\]
In particular \(x(m)=6\) for large \(M\). This map has bounded increments and bounded preimage counts, independently of \(M\).

Fix a large integer \(K\), specified below by geometric constants alone. There is a finite reversible stochastic matrix \(D\) on atoms \(a\) of mass \(\mu_a\), with location \(x_a\in\{0,\ldots,M-1\}^d\), and real orthonormal functions \(h_p\), \(p\in F\), with \(h_0=1\). Write \(g_i=h_i\) on the letter band. The properties needed are the following.

1. At most \(C\log M\) atoms occur at any location. There is a designated head cluster there of mass \(\ge e^{-CM}\), with conditional law \(\kappa_x\) on which the \(g_i\), including one, are orthonormal. The \(g_i\) are uniformly bounded and the prescribed likelihoods on them are strictly positive.
2. The displacement of \(D\) is bounded independently of \(M\). For every pair with \(\|x_a-x_{a'}\|_\infty\le1\), its entries satisfy \(D(a,a')\ge c\mu_{a'}\). Here and below \(c,C\) may depend on the fixed \(K\).
3. With \(D_0=D^K\),
\[
       D h_p=e^{-tE_p/(2K)}h_p,\qquad
       D_0 M_{g_i}D_0 h_p=\sum_{q\in F} X^i_{qp} h_q .          \tag{S4}
\]
The second identity is the **compressed** multiplication formula even at the boundary.
4. The sup norms of all \(h_p\) are at most \(e^{CM}\). If \(h(p)=m\), their supports are within sup distance six of the location \(x(p)=(x(k_j(p)))_{j=1}^d\). The constant six is independent of \(K,H_*,T\).

**Verification of the finite block.** We give the adjustments to [AP §§4–5](../dcet21/audit_patch.md) and the [conditional model D, §§4–6](../dimensions_20261227/duality_max.md), using their type and cluster notation. The type cube is \(0\le u_j\le b\). For radius \(s=\|u\|_\infty\le1\) use singleton cells. At \(s\ge2\) use the dyadic scale \(q\le s-1<2q\) and the same side-\(2q\) cells, centers \(c\) and signs \(\sigma\) as in AP. Before folding, change the location to
\[
                    c+\sigma(s-1-q)+3u\bmod M .                 \tag{S5}
\]
The old center motion is unchanged. The offset has size \(O(s)\) and changes by at most three under unit changes of type. For a fixed location and scale only a bounded number of centers are possible, since they must lie within \(O(q)\) in cyclic distance. For each such center choose a coordinate attaining the maximum \(s\). Its location determines \(s\) up to a bounded number of possibilities, since the slope in \(s\) is \(3+\sigma_j=2\) or \(4\) and \(q\le M/2\). The other coordinates then have boundedly many lifts. This proves the \(O(\log M)\) occupancy. At the last scale \(s=b\), the unique cell has center \(M/2\) in each coordinate and no displacement before the offset.

The mass balancing argument of AP uses only bounded changes and displacement at most \(C(s+1)\). Use its base probabilities proportional to \(\beta^{\sum_j d_{\rm cyc}(z_j,0)}\) with fixed \(0<\beta<1\), type probabilities proportional to \(\delta^s\) for sufficiently small fixed \(\delta\), and the same splitting of a radius-one type to correct location masses. Heads retain a fixed fraction of the base probability. Include among the reversible base motions a holding nearest-neighbor walk on the **folded** cube with uniformly positive transition probabilities to all sup neighbors. Such a walk is available by the bounded ratio of adjacent folded masses. Indeed the distance to zero of a cycle index changes by at most one between successive folded addresses. One may use a small fixed proposal and the Metropolis ratio. Lift it using conditional destination masses at the chosen location. Give this motion and the old identity, location and face averages fixed positive weights. This keeps the domination estimates (6), (12) of D with changed constants. The new edges have bounded folded displacement. The other motions have bounded cyclic displacement and hence bounded folded displacement. No spectral gap is needed here.

Use formulas (8)–(17) of D with heat time \(t/(2K)\), unsigned frequency labels, starting height \(H_*\) of the tensor profiles and rotation length \(T\) as in (9) there. All constants are chosen before \(M\), with the type proportions uniformly bounded on their fixed local comparisons. The retained profiles fit exactly into the type cube. The active count per cluster is bounded independently of \(M\).
In particular the conditional orthonormal variables from (14)–(16) are uniformly bounded since the torus basis is uniformly bounded. Their measured coordinates can be as close to evaluations of the measured functions as required for the fixed strictly positive likelihoods. The physical atom values are those variables times the type amplitudes, bounded by \(C/\sqrt{p_u}\le e^{CM}\). The heat-kernel positivity estimate following (17) bounds each atom transition below by a fixed multiple of the base cluster transition times the conditional destination probability. This yields item 2, including arbitrary pairs in a head cluster.

For clarity, the cancellation in D (13), (15) says precisely
\[
             D M_{g_i}h_p=
               \sum_{q\in F}e^{-tE_q/(2K)}T^i_{qp}h_q .
\]
The conditional expansion uses only retained variables, with all unused directions killed by \(D\). It therefore remains true when a product has other coefficients outside \(F\). Applying the remaining heat powers gives (S4). Finally at \(h(p)=m\) all active types have some coordinate exactly \(b\), and the others are floors or ceilings of \((k_j(p)-H_*)_+/T\). Formula (S5) and the two-Lipschitz fold prove item 4. This proves the finite block properties used below.

## 2. Two reversible projections with an exact scalar return

Use states called incidences. A vertex is a pair \((l,\pm)\), \(l\ge0\). Put \(u=3/4,\ v=1/4,\ p=v^2,\ q=u^2,\ r=1-p-q,\ \lambda=p/q\). Give the vertices stationary masses \((1-\lambda)\lambda^l/2\). At each positive vertex use two incidences, outward \(O\) and inward \(I\), of conditional masses \(v,u\). At each root vertex use \(O,C,H\) of conditional masses \(v,q-p,u-(q-p)\), respectively. Denote the resulting probability by \(\rho\).

Let \(E\) be conditional averaging over the incidences of a vertex. Let \(F_1\) average each pair \((l,\pm,O),(l+1,\pm,I)\) with the same sign, and also average the two root \(C\)'s together, leaving each \(H\) fixed. Both are reversible orthogonal projections. In the outward-inward pairs the weights are \(u,v\), by the vertex mass ratio. Hence on vertex functions \(E F_1 E\) is exactly the chain of [the reversible scalar construction, §10](construction.md). On the positive half-line its outward and inward probabilities are \(p,q\). At the roots it moves outward with \(p\), switches sign with \((q-p)/2\) and otherwise holds.

Let \(b_0\) be the row conditioned on the positive-sign root vertex and \(a_0\) the column constant on root vertices with values \(1,(1+\lambda)/(1-\lambda)\), respectively, zero elsewhere. Then
\[
       \rho a_0=b_0{\bf1}=1,\qquad
       b_0 G a_0=1                                                \tag{S6}
\]
for **every ordered product** \(G\) of \(E,F_1,I\), or their convex combinations. Indeed \(b_0E=b_0,\ Ea_0=a_0\). Idempotence reduces the product between these boundaries to powers of \(EF_1E\), and (C23)–(C24) give one for every power, including zero. The two projection graphs together are connected.

Make a copy of the interval of addresses \(0,\ldots,M-1\) for each incidence. Assign physical integer addresses as follows.
\[
 \begin{array}{ll}
     (l,\pm,O):&2lM+x,\\
     (l,\pm,I),\ l>0:& 2lM-1-x,\\
     (0,\pm,C),(0,\pm,H):&x .
 \end{array}                                                     \tag{S7}
\]
There is bounded multiplicity. At \(x=0\) every move of \(E\) has physical displacement at most one, and at \(x=M-1\) the same holds for \(F_1\). The copies indexed by the outward and inward incidences form successive intervals with alternating orientations.

## 3. The repeated low blocks

Give each block atom \(a\) a vector \(z\) of \(d\) incidence labels. Write \(v=(a,z)\) and \(\nu_v=\mu_a\rho^{\otimes d}(z)\). Its coarse address is (S7) in each coordinate, using \(x_a\) for the within-block address. Define a reversible transition
\[
       \widetilde D((a,z),(a',z'))
                   =D(a,a')G_{a,a'}(z,z').
\]
If the within-block addresses differ, let \(G_{a,a'}=I\). If equal, use the product over coordinates of \((I+E)/2\) at coordinate zero, \((I+F_1)/2\) at coordinate \(M-1\), and identity elsewhere. Symmetry in \(a,a'\) and reversibility of the incidence factors prove detailed balance. The support is connected, since one can move within a block with fixed incidence labels and apply either projection at its designated end. All states can hold. Coarse jumps are bounded by (S7) and item 2. Put
\[
                  R=\widetilde D^K,\qquad
                  B_i=R M_{g_i} R .                             \tag{S8}
\]
On functions independent of the incidence labels the powers are the old finite block powers.

We will use the following quantitative locality fact. A walk of at most \(K\) elementary moves between specified addresses, where each move is a sup-neighbor move within a block or one allowed projection at a designated end, gives
\[
                   R((a,z),(a',z'))\ge e^{-CM}\mu_{a'}.          \tag{S9}
\]
One can pad by staying at the same address. For intermediate atoms use heads, summing their conditional probabilities. Each head mass is at least \(e^{-CM}\) and all nonzero projection entries are bounded below independently of the labels. The two endpoint atoms can be arbitrary at the indicated addresses, by item 2. Here \(K\) is fixed independently of \(M\).

## 4. Local changes of basis before removing an incidence coordinate

Here the scalar return identity is converted into a spatially local rule. Write \(o=(0,+,O)\). There exists an invertible matrix \(S\), equal to the identity outside the six root incidences, such that
\[
                          S{\bf e}_o=a_0,\qquad b_0 S={\bf e}_o^* .
\]
Indeed use the column \(a_0\) at \(o\) and a basis of the kernel of \(b_0\) on the remaining root columns, using \(b_0a_0=1\). The root incidences are connected by the two averaging graphs restricted to them. Hence \(S\) is a finite product of diagonal scalings and elementary matrices on two incidences adjacent in one of these graphs. For a proof, Gaussian elimination uses scalings, swaps and additions, and any needed pair can be brought together by swaps along the connected graph, followed by their inverses. Each factor and its inverse are supported on the diagonal and the same allowed pair. All coefficients and the number of factors are fixed independently of the observation parameters.

For a single unsigned frequency coordinate \(k\), keep its incidence index for \(0\le k\le J\) and remove that index for \(k>J\), where \(J=m+O(M)\) will now be chosen. Assign an address \(x(k)\) and a change of basis \(S_k\) for the retained range. Through \(m\) use (S3) and the identity. After \(m\), walk the address from \(x(m)=6\) to the appropriate endpoint for the first factor of \(S\). At that endpoint spend one unit of \(k\), holding the address and multiplying \(S_k\) on the right by this factor. For each further factor walk to the required endpoint at speed one, keeping the matrix fixed, and perform the next multiplication there. Diagonal scalings can be made at either end. Finish at \(x(J)=M-1\) with \(S_J=S\). There are only a fixed number of traversals. Each address throughout the retained range has boundedly many preimages.

For \(k>J\) use the single physical address \(M-1+k-J\) on the consecutive outgoing and incoming intervals of sign \(+\) in (S7). This determines a unique outward or inward incidence and a within-block address. There is no free index on this part of the path.

For a matrix between frequency indices \(k,l\) in row-column order, with \(|k-l|\le1\), use the following additional scalar factor on the incidence spaces:
\[
       C_{kl}=
       \begin{cases}
          S_k^{-1}S_l,& k,l\le J,\\
          S_J^{-1}a_0={\bf e}_o,& k=J,\ l=J+1,\\
          b_0 S_J={\bf e}_o^*,& k=J+1,\ l=J,\\
          1,& k,l>J .
       \end{cases}                                               \tag{S10}
\]
Every nonzero entry connects addresses within a bounded number of elementary moves of §3. In the first case it is either identity with bounded address displacement or an elementary change at its designated endpoint. At the switch in the second case the outgoing root incidence connects to the inward incidence at level 1 by \(F_1\). The third case reverses that motion. In the fourth case one advances or retreats along successive intervals, using the appropriate endpoint projection at a seam.

For \(p,q\) with a nonzero \(T^i_{pq}\), write \(C_{pq}\) for the product of (S10) over the \(d\) unsigned coordinates. For each frequency index \(p\) let \(\mathcal Z_p\) consist of the still free incidence indices. Its copies are indexed by \(\zeta\in\mathcal Z_p\), with all removed coordinates fixed by the preceding address rule. Thus \((p,\zeta)\) specifies a full incidence vector and a within-block address, called its designated location. Through \(F\) all \(d\) incidence indices are free.

There are only boundedly many \((p,\zeta)\) at any one designated location. Indeed in each coordinate one has boundedly many preimages with the index retained and at most one with it removed. Phase choices are bounded as well. For nonzero entries in \(C_{pq}\), all designated locations can be reached from one another in at most \(6d+2\) elementary moves. Any boundary support from item 4 costs at most six further moves at either end without changing incidence. We may thus fix \(K=100(d+1)\) in §1 before forming the finite model. This choice also covers every application of (S9) below, including coincident endpoints.

## 5. The signed correction for higher frequencies

Over \(v=(a,z)\) first add a uniform independent finite sign vector \(\sigma\). The intermediate points are denoted \(y=(v,\sigma)\), with law \(\widehat\nu\). Extend \(R\) and \(B_i\) by ignoring the source sign and averaging over the destination sign. Use only channels \(j=(p,\zeta)\) with \(h(p)\ge m\). For a boundary channel \(h(p)=m\) use the column and row
\[
    U_j(y)={\bf1}_{z=\zeta}h_p(a),\qquad
    V_j(y)={\bf1}_{z=\zeta}\mu_a h_p(a)/|\Sigma| ,
\]
where \(\Sigma\) is the finite sign space. For \(h(p)>m\), use the head cluster at its designated location \((x,z_j)\) and the conditional mass \(\kappa_x\) there. Assign distinct sign coordinates to the channels at the same location, writing \(\sigma_j\) for the assigned coordinate. Set
\[
    U_j(y)={\bf1}_{z=z_j}{\bf1}_{a\in\mathrm{head}(x)}\sigma_j,
 \qquad
    V_j(y)={\bf1}_{z=z_j}\kappa_x(a)\sigma_j/|\Sigma| .
\]
These are algebraic duals, \(V_j U_k={\bf1}_{j=k}\), by orthogonality, with no inverse weights in the incidence coordinates. Every column and row is centered against the appropriate stationary or constant boundary.

Define the corrected intermediate transfers
\[
 \begin{aligned}
  \mathcal M_i &= B_i + \sum_j U_j W_{i,j},\\
  W_{i,j} &=\sum_{k=(q,\zeta')}
       X^i_{pq}\, C_{pq}(\zeta,\zeta') V_k,
          \qquad j=(p,\zeta).
 \end{aligned}                                                    \tag{S11}
\]
The second sum is only over pairs with at least one high index, meaning \(h(p)>m\) or \(h(q)>m\). No present coefficient is omitted since a crossing uses a boundary mode. There are boundedly many terms per row of coefficients in (S11), and
\[
 |U_j|\le e^{CM},\qquad
 |V_j(a,z,\sigma)|\le e^{CM}\mu_a/|\Sigma|,\qquad
 |W_{i,j}(a,z,\sigma)|\le e^{-cM^2}\mu_a/|\Sigma|                 \tag{S12}
\]
for all sufficiently large \(M\), since the energies on each perturbed pair are at least \(m^2\). At a fixed intermediate point only boundedly many \(U_j\) are nonzero, by §4 and the support bound in §1. Infinite incidence sums cause no convergence problem for a fixed word: the absolute row sums of all the expanded kernels are uniformly finite, and the initial law is finite.

**Word identity.** We claim that for every finite string
\[
         \widehat\nu\,\mathcal M_{i_1}\cdots\mathcal M_{i_l}{\bf1}
                  = (X^{i_1}\cdots X^{i_l})_{00}.                \tag{S13}
\]
Expand into the unperturbed letters \(B_i\) and the corrections of (S11). The \(B_i\)'s kill a high column on their right and a high row on their left, by sign centering. High modes cannot occur at the outer constant boundaries for the same reason. Adjacent corrections contract through \(V_jU_k=\delta_{jk}\), including a boundary mode if two excursions follow without a low letter in between.

For each run of unperturbed letters expand (S8) over the finite internal block paths, keeping their incidence factors separate. For a fixed block path the incidence factors are products of the projections in (S6) and their convex combinations, independently in each coordinate. The endpoint boundary functions \(h_p\) and rows \(\mu h_q\) use no incidence-dependent coefficients. Along a run of chosen correction frequencies, the factors (S10) telescope. Each coordinate begins and ends in the retained regime with the identity change of basis, since adjacent unperturbed parts only meet boundary frequencies. If an incidence is never removed, the intervening scalar factor is identity. If it is removed and then restored, it is \(a_0 b_0\) on the corresponding coordinate. Multiple removals have the same interpretation using \(b_0a_0=1\). Thus the full scalar contribution from each coordinate is
\[
       \rho\,G_0(a_0 b_0)G_1\cdots(a_0 b_0)G_h{\bf1}=1
\]
by (S6) and stationarity, including the case of no removals. This computation holds for *each fixed internal block path* and each choice of the intervening frequencies. It does not require the incidence-dependent unperturbed operators to preserve any particular Fourier subspace.

After the scalar sums, the finite block paths recombine into products of \(D_0 M_{g_i}D_0\). Their boundary matrix elements are exactly the products of the low-low compressions in (S4). The remaining factors in (S11) are precisely \(X^i_{pq}\) for the edges touching high frequencies. This gives the ordinary expansion of the right side of (S13) into low and high intervals. This proves the claim.

## 6. Positive site implementation at arbitrarily small asymmetry

The signed transfers (S11) can be lifted with only a constant factor in site count. The actual sites are \(w=(a,z,\eta)\) with another independent uniform finite sign vector \(\eta\) and stationary mass \(\omega(w)=\nu(a,z)/|\mathcal E|\), where \(\mathcal E\) is this sign space. Assign distinct sign coordinates to all channels \(j\) at any one designated location, including the boundary channels. Write \(d_j(w)\) for the indicator that \(w\) is in the designated head cluster with the designated incidence vector, and write \(\kappa_j(w)\) for the conditional probability there including the uniform sign.

Write \(L^0,Q^0\) for \(R\) going from intermediate points to sites and back, ignoring the source sign and averaging over the destination sign at each step. They are stationary adjoints. Take \(\tau=\exp(-c_0 M^2)\) with \(c_0>0\) sufficiently small relative to the last exponent in (S12). Define
\[
 \begin{aligned}
      L(y,w)&=L^0(y,w)+
               \tau\sum_j U_j(y)\kappa_j(w)\eta_j,\\
      Q(w,y')&=Q^0(w,y')+
              \tau^{-1}\sum_{i,j}d_j(w)\eta_j g_i(a) W_{i,j}(y').
 \end{aligned}                                                    \tag{S14}
\]
Every correction lies on an allowed baseline edge by (S9)–(S10). For \(L\) this uses only the distance from the sender support to its designated cluster. For \(Q\) use one allowed frequency change followed by the terminal support displacement. The head law is bounded above by \(e^{CM}\mu_a/|\mathcal E|\), and the number of active terms at each \(w\) is bounded. It follows from (S9), (S12) and (S14) that, entrywise,
\[
          |L-L^0|\le e^{-c'M^2}L^0,\qquad
          |Q-Q^0|\le e^{-c'M^2}Q^0.                             \tag{S15}
\]
Both kernels are nonnegative for large \(M\). They have row sums one and \(\widehat\nu L=\omega,\ \omega Q=\widehat\nu\), since the signs are centered, \(\widehat\nu U_j=0\) and \(W_{i,j}{\bf1}=0\).

Writing \(g_i(w)=g_i(a)\), direct expansion gives
\[
                        L M_{g_i} Q=\mathcal M_i .
\]
The two linear perturbations vanish by sign centering. The product of perturbations selects the same assigned channel via the head indicator and sign orthogonality. It selects the same letter by conditional orthonormality of the measured coordinates on the head. These are exactly the terms in (S11).

Use the site transition \(P=QL\). Equation (S13), with \(L\) inserted at the left and \(Q\) at the right, gives every stationary word identity. Insert unit letters for arbitrary positive gaps. The affine likelihoods of the experiment evaluated on the measured coordinates are strictly positive by §1. The orthonormality there gives the band isometry. On the measured functions both \(L,Q\) and both stationary adjoints act between the corresponding copies by \(e^{-tE_i/2}\). The baseline has this property by (S4) and independence of the incidence label. The perturbations vanish either by sign centering or because the \(U_j\)'s are orthogonal to the measured band and the \(V_j\)'s kill that band. Thus \(P\) and \(P^*\) have the asserted band action.

The baseline \(Q^0L^0\) is reversible. By (S15), the actual site matrix has the same support and each entry has relative error \(O(e^{-c'M^2})\). Its stationary measure has not changed. Hence the absolute log ratio in (S1) is uniformly \(O(e^{-c'M^2})\). The support is irreducible and aperiodic by §3, because the baseline is \(R^2\) with independent sign refreshment.

Finally each physical integer address in (S7), taken in \(d\) coordinates, uses only \(O(\log M)\) sites including multiplicities and signs. Each transition changes the address by \(O(1)\), since \(K\) is fixed. Replace each address by a separate equal integer cube of side \(O((\log M)^{1/d})\), filling distinct slots, and scale to the required physical separation. Choose \(M\) dyadic and comparable to \(\sqrt{\log(1/\varepsilon)}\), with a sufficiently large fixed lower factor. This yields the upper bound in (S2).

The cutoff qualification matters. Motion between repeated blocks is restricted to their ends. The proof uses no uniform contraction on the complement of the measured coordinates. It also leaves the unrestricted exact directed placement problem below \(d\) separate.

## 7. Two consequences for the cost

First, the [uniform reversible approximation](../dcet-fractals-chaos/jump-precision.md) gives a joint tradeoff. Allow absolute errors \(\delta\) in all individual word probabilities in addition to an asymmetry budget \(\varepsilon\) of any of the three kinds in §1. Then the optimal ratio in dimension \(d\) is
\[
                 \asymp (\log\log(1/(\delta+\varepsilon)))^{1/d}
                       \quad(\delta+\varepsilon\downarrow0).      \tag{S16}
\]
Use the reversible approximant if \(\delta\ge\varepsilon\), otherwise the exact construction. The lower bound follows from (J5), using that replacing \(\varepsilon\) by its square root does not change this order. For arbitrary blank gaps, the reversible approximation bound remains valid by expanding its compressed Fourier calculation at the actual gaps. A path crossing the frequency cutoff still pays at least the consecutive-word heat cost, since each gap is at least one step. The elementary telescoping estimate is given in [the alternating-time construction, §5.4](directed2.md).

Second, every model above admits a finitely supported preparation of the stationary future. At the intermediate level take the original finite internal law, the product of the \(b_0\)'s from (S6) and independent uniform signs. In (S13) the leftmost incidence calculation still gives one since \(b_0G a_0=1\). Apply \(L\) to transfer this row to the sites. Thus the construction itself retains the finite-preparation obstruction to reducing the placement dimension, even though the jump bound grows only as in (S2).

## 8. Below \(d\), a local complexity obstruction with no tail assumption

The [alternating-cut theorem](geometry2.md) rules out a smaller exact placement when the largest finitely many stationary atoms exhaust its mass sufficiently quickly. A different restriction concerns variation of the transition probabilities and emissions over space. It applies even to stationary masses with arbitrarily slow tails and only one measured step.

Use an injective rounding of the placement to \(\mathbb Z^n\), changing the jump cap by a fixed dimension-dependent factor, and denote the resulting sup-norm jump bound by \(A\ge1\). Set coefficients equal to zero at unused lattice positions. Write \(c_{i,e}(x)\) for the finitely many entries of the one-letter transfers from \(x\) to \(x+e\), \(\|e\|_\infty\le A\), including the blank. The transfers may use a letter at the arrival site. Define
\[
 \begin{split}
  V_N=\operatorname{span}\left\{
     x\longmapsto\prod_{r=1}^l c_{i_r,e_r}(x+z_r):
       0\le l\le N,\quad \|z_r\|_\infty\le A N
                              \right\},\qquad
  b_N=\dim V_N .
 \end{split}                                                     \tag{S17}
\]
The span is over the reals, or over the complex numbers after including complex linear combinations. These are translates and products of fixed scalar coefficient functions, with no stationary weights in the definition.

When formal lists have bare endpoint multiplications, include their diagonal entries in the table. Count such multiplications as zero-displacement factors, increasing the constant in the linear word-length bounds as needed. Equivalently one may always use the separate transition and emission tables. For a finite probability readout the two descriptions on complete rows are related by finite sums and products when letters are attached at departure.

**Theorem.** For the exact one-time torus experiment, \(n<d\) forces
\[
                      \liminf_{N\to\infty}N^{-1}\log b_N>0 .       \tag{S18}
\]
The same holds for the homogeneous experiments with the local selectors of [GS §6](../dcet-fractals-chaos/general-selector.md). In particular subexponential exact spatial pattern growth, or a fixed finite list of trigonometric-polynomial coefficient fields on the full lattice, suffices to exclude \(n<d\) regardless of the stationary tails.

**Proof.** Select \(D\gtrsim m^d\) pairs \(T_i,W_j\), finite linear combinations of lists of length at most \(L=O(m)\), with \(T_iW_j1=\delta_{ij}1\) on the continuum. The positive-gap lists and scalar identity are those of [AC §4](geometry2.md). A separating blank may be placed between pairs. In the sequence of \(k\) pairs use \(T_{i_l}W_{j_l}\) for odd \(l\), \(T_{j_l}W_{i_l}\) for even \(l\). Taking the stationary expectation gives the identity matrix of size \(D^k\) between row and column multi-indices.

Cut between \(T\) and \(W\) in every pair on the hidden side. Set \(B=2L+1\), \(V=(1+2AB)^n\), \(N=Bk\). The cut sites have the form
\[
          x,\ x+\Delta_1,\ \ldots,\ x+\Delta_{k-1},
      \qquad \|\Delta_l-\Delta_{l-1}\|_\infty\le AB,\quad\Delta_0=0 .
\]
There are at most \(V^{k-1}\) choices of the relative displacements. At a fixed choice, the blocks between cuts depend alternately on the row and on the column indices alone. The first block is a row block and carries the stationary preparation. Each column-index factor after multiplying the respective blocks and summing over their internal paths is a function of \(x\) belonging to \(V_N\). Indeed it expands in the monomials of (S17). Therefore summing over all first cuts \(x\) gives rank at most \(b_N\) at these displacements. Equivalently expand the column factors in a basis of their span, and pair the resulting bounded functions against the absolutely summable row factors. The stationary masses can be completely irregular in this argument. Thus
\[
                             D^k\le V^{k-1} b_{Bk}.               \tag{S19}
\]
Take \(m\) large but fixed so \(D>V\). Monotonicity of \(b_N\) proves (S18).

For the exact spatial pattern assertion, each function of (S17) is constant on identical radius-\(AN\) coefficient patterns. For trigonometric polynomials the products have only \(O((1+N)^r)\) possible frequencies in the additive parametrization by a fixed list of \(r\) basic frequencies.

### 8.1. A sharp class allowing polynomial and oscillatory tails

A larger class gives a matching upper bound. Allow finitely many residue classes of lattice sites and finitely many regions defined by polynomial sign tests on coordinates and a fixed list of exponential functions of **affine** forms, using real and imaginary parts. In each region allow coefficients rational in
\[
    x_1,\ldots,x_n,\quad
    \Re e^{P_j(x)},\quad\Im e^{P_j(x)}
                \quad(1\le j\le r),
\]
with \(P_j\) fixed complex polynomials of arbitrary degree and denominators nonzero there. This includes bounded coefficient rules on half-lines with periodic phases, polynomial drifts and Gaussian modulations. Stationary masses need not be rational functions.

Then \(b_N\) is polynomial in \(N\). Take a fixed finite list of additional exponential variables for the monomials of all the polynomials and their lower powers of \(x\), including both signs of the exponents. The multinomial expansion expresses \(e^{P_j(x+z)}\) using those variables with nonnegative integer powers bounded by a polynomial in \(N\) when \(\|z\|_\infty\le AN\). The same holds for conjugates. The translated region tests have bounded degree in finitely many variables because their exponential arguments are affine.

There are only polynomially many joint region patterns of all these translates. Regard the bounded-degree tests as linear forms on a fixed-dimensional space of monomials. For \(s\) hyperplanes in dimension \(j\) there are \(O((1+s)^j)\) open regions, by adding each hyperplane and counting the new regions on that hyperplane inductively. Lower-dimensional sign patterns are included at polynomial cost by first choosing at most \(j\) equations defining their affine span and using the open-region count there. Residues have only a fixed number of possibilities. On each joint pattern, use as common denominator the product of all the selected translated denominators, each to the \(N\)-th power. It is nonzero there, and both its degree and the degrees of the resulting numerators are polynomial in \(N\) in a fixed number of variables. Their span is polynomial dimensional. Summing over patterns proves the claim.

**Consequently the minimum is exactly \(d\) in this coefficient class** for the separating first-band square torus, at one arbitrary positive time. For the upper bound use [construction §§8 and 10](construction.md), with parameters fixed. Place the finitely many labels and signs over each point of \(\mathbb N_0^d\) in fixed residue slots of an integer cube. The scalar carrier has constant transition coefficients outside fixed coordinate boundary strips, with only finitely many cases inside. Use tensor sine and cosine modes, assigning the high sign coordinates by the finite phase choices. Away from the fixed low cube, the nonzero multiplication coefficients of the first band depend only on these choices, the integer displacement, and whether some frequencies are zero or one. The heat multipliers are exponentials of quadratic polynomials in the position coordinates. In (C16)–(C18) every displacement involves only fixed finite sums and products of these quantities. All tests of slot existence, low-cube membership and boundary strips are given by residues and polynomial inequalities. Hence the actual one-step coefficient functions belong to the class.

This criterion also permits stationary tails violating (AC2). For instance a reflected chain on the nonnegative integers can move inward with probability \(1/3\) at \(j>0\), outward with probability \((j+1)^2/(3(j+2)^2)\), and otherwise hold. Its reversible masses are proportional to \((j+1)^{-2}\). Neither a mass concentration hypothesis nor a continuation in the observed time was used in (S19).

### 8.2. Approximate patterns and distant exceptional sites

The exact pattern requirement is robust at an exponential resolution. With the same fixed \(m\) and \(D>V\), there are \(c,C>0\) such that at all large \(N\), a set of sites of stationary mass at least \(1-e^{-CN}\) requires at least \(e^{cN}\) sup-norm balls of radius \(e^{-CN}\) to cover its translated coefficient arrays of radius \(AN\).

Indeed take \(k=\lfloor N/B\rfloor\) in (S19). Take the data at the first cut as the center. Sum first over cuts in the indicated set. For each covering ball replace the column factors at all its centers by those of a single representative from the set. This costs rank at most the number of balls for each displacement tuple. To bound the error, at a fixed displacement tuple the absolute sum over the first-cut position of each row factor is at most \(C_1^k\), since the first list is integrated against a probability law and all other lists have uniformly bounded absolute row sums. The column-factor change is at most \(C_2^k e^{-CN}\) by telescoping the products. The bounded degree gives only exponentially many path terms. The omitted first cuts outside the set cost at most \(C_3^k e^{-CN}\), by integrating absolute list entries against stationarity. In this last estimate the first list is dominated by a fixed multiple of a finite sum of transition powers, since marks are bounded. Summing over displacement tuples and multiplying by the matrix size to bound the operator norm still costs only \(C_4^k\). Choose \(C\) large enough for the total norm error to be less than one. The approximating matrix has full rank, so the number of balls is at least \(D^k/V^{k-1}\).

### 8.3. Ballistic pieces of a hypothetical line model

Assume \(n=1<d\), and let \(X_j\) be the integer address of the hidden chain. There are constants \(c,C>0\) such that for all large \(N\) and every set \(F\) of at most \(e^{cN}\) sites,
\[
 \Pr_\pi\left\{ X_j\notin F\ (0\le j\le N),\
         \max_{j\le N} X_j-\min_{j\le N}X_j\ge cN \right\}
                 \ \ge\ e^{-CN}.                                \tag{S20}
\]
Thus a rank obstruction survives independently of stationary tail assumptions whenever the probabilities of all such linear excursions are superexponentially small. The assertion is about rare trajectories. It does not assert positive stationary asymptotic speed.

To prove it take \(k=\lfloor N/B\rfloor\) and \(D>V\) as above. First keep the terms with first cut \(x\) within distance \(AN\) of \(F\). Their rank is at most \((1+2AN)|F|V^{k-1}\). For the remaining terms keep only paths staying throughout their expanded lists within distance \(h=\lfloor\eta k\rfloor\) of the first cut. This restriction factors independently in every block between cuts when \(x\) and the relative cut displacements are fixed. In (S19) all the relevant column monomials now involve at most \(C_5(1+h)\) variables, the one-step coefficients at the nearby integer addresses. Thus this second part has rank at most
\[
             V^{k-1}
               \binom{C_5(1+h)+Bk}{C_5(1+h)} .
\]
The constant \(C_5\) is independent of \(k\). By the elementary binomial bound, the upper exponential rate of the binomial factor per \(k\) is \(O(\eta\log(1/\eta))\) as \(\eta\downarrow0\). Choose \(\eta\) and then \(c\) sufficiently small so the two rank bounds sum to less than \(D^k\).

The remaining terms therefore have operator norm at least one. Their first cut is farther than \(AN\) from \(F\), and some visited site is farther than \(h\) from this cut. If an expanded path has length less than \(N\), continue it by ordinary unobserved steps through time \(N\). Every visited site remains outside \(F\) because each is within \(AN\) of the first cut. After decreasing \(c\) these paths satisfy the event in (S20). Each remaining matrix entry is bounded by its probability times \(C_6^k\), by absolute coefficient summation and bounded marks. Multiplying by \(D^k\) proves (S20).

For instance (S20) rules out a chain on a line for which the row probability of making any nonzero move tends uniformly to zero at infinity. At sufficiently remote sites put that probability below \(\delta\). A path of range \(cN\) must make at least \(cN/A\) nonzero moves. The probability of that many while avoiding the fixed central region is bounded by \(2^N\delta^{cN/A}\), by summing over the prescribed move times. Take \(\delta\) arbitrarily small. More generally (S20) excludes increasingly strong barriers at every distant interval on the scale of the claimed excursions, even if the coefficients inside favorable pockets have unbounded spatial complexity.

Neither (S18) nor (S20) excludes a heavy-tailed positive recurrent model with complicated remote coefficient arrays and sufficiently frequent long directed runs. The unrestricted \(2\)-torus to line question is still open in this argument.

## 9. A lower-dimensional realization would force spatial chaos

The exponential resolution in §8.2 can be replaced by a **fixed positive resolution**. This is particularly consequential for the line. Even real-valued continuously varying transition tables cannot evade the resulting positive topological entropy requirement by hiding all their variation in finer and finer digits.

Use the coefficient field \(c(x)=(c_{i,e}(x))_{i,e}\) from (S17), with the full vector of positive-probability letter transfers and the blank. Let
\[
            \mathcal A_N(x)=(c(x+z))_{\|z\|_\infty\le AN}.
\]
Take the sup norm of the entries of such an array. Denote the number of balls of radius \(\delta\) needed to cover a set of arrays by \(\mathcal N_\delta\).

**Theorem.** Suppose the exact model has a selector with the strict dimension surplus \(D>V\) of (S19). This holds for \(n<d\) under the hypotheses of §8. Then there are fixed \(c_*,C_*,\delta_*>0\) such that for every sufficiently large \(N\) and every set \(U\) of sites,
\[
        \pi(U)\ge1-e^{-C_* N}
      \quad\Longrightarrow\quad
       \mathcal N_{\delta_*}\{\mathcal A_N(x):x\in U\}
                                    \ge e^{c_* N}.                \tag{S21}
\]
No tail, continuation or preparation condition is used.

**Proof.** Take \(k=\lfloor N/B\rfloor\) with \(B,D,V\) fixed in §8. At the first cut keep only \(x\in U\). As in §8.2 the omitted contribution has operator norm at most \(C_1^N\pi(U^c)\). For a fixed relative tuple of cuts, group \(x\) by the balls in a covering. In each group replace the column factors by polynomials in the differences of the actual table entries from the center of the ball. Use their ordinary expansion through total degree \(r_0=\lfloor\alpha N\rfloor\), where \(0<\alpha<1\) will be small and fixed.

A path monomial of degree at most \(N\) has at most \(2^N\) expansion terms. Center values are uniformly bounded, taking covering radii \(0<\delta\le1\) and dropping unused balls. Every omitted term has a factor \(\delta^{\alpha N}\). The number of paths, word coefficient costs, summed absolute row factors, displacement tuples and matrix dimension cost only exponential factors in \(N\), as in §8.2. Thus the operator norm error after all truncations is at most \(C_2^N\delta^{\alpha N}\). Here \(C_2\) can be fixed before choosing \(\alpha,\delta\).

The key rank count uses the locations of the retained perturbations. A degree-\(r\) monomial uses letters and steps from a fixed finite list and positions \(z_1,\ldots,z_r\) relative to the first cut. In chronological order, with \(z_0=0\), they satisfy
\[
                        \sum_{j=1}^r |z_j-z_{j-1}|_1\le nAN .
\]
Indeed all positions occurred along the path between the prescribed cuts. Intervening row blocks have endpoint displacements bounded by their allotted length times the jump cap, even though their interior points were not used in the column monomial. Consequently the number of possible monomials, for one group and one cut tuple, is no more than
\[
      \sum_{r=0}^{r_0} C_3^r 2^{nr}
                              \binom{\lfloor nAN\rfloor+nr}{nr}
           \ \le\ \exp\{C_4\alpha\log(C_4/\alpha)N+o(N)\}.        \tag{S22}
\]
The binomial coefficient allocates a total budget among the absolute values of the \(nr\) successive coordinate increments. The signs and letter choices are counted separately. In particular there is no need to pay for arbitrary subsets of an \(n\)-dimensional cube of volume \(N^n\).

For each group and tuple these monomials are common functions of \(x\) for all column indices. Pairing against the row factors gives rank at most (S22). Choose \(\alpha\) so \(C_4\alpha\log(C_4/\alpha)<\log(D/V)/(3B)\), then \(\delta_*\) small and \(C_*\) large so that the total norm error is below one. The approximant has full rank \(D^k\). The rank upper bound, which is (S22) times \(V^{k-1}\) times the number of balls, proves (S21).

The same argument in a line model can retain simultaneously the second, low-range part of §8.3. Partition the first cuts into an arbitrary set \(U\) coverable by \(e^{c_*N}\) balls of the indicated fixed radius and its complement. On \(U\) use (S22) for all paths, decreasing \(c_*\) as needed. On the complement keep the paths staying within distance \(c_*N\) of their first cut using the exact small-range count of §8.3. The omitted paths must again have probability at least \(e^{-C_*N}\), after changing constants. Thus the necessity of long excursions cannot be met solely by traversing a small library of repeated spatial patterns.

### 9.1. Positive entropy and dimension at infinity on a line

For \(n=1\), order the occupied sites by their actual positions and use consecutive integer indices. The bandwidth is at most the original jump ratio by separation. This avoids recording any arbitrary empty slots between the sites. If the index range is one-sided, extend by zero on the missing side. The alphabet \(\mathcal A\) of coefficient vectors can be taken to be a compact box. On \(\mathcal A^{\mathbb Z}\) let \(S\) be left shift and put
\[
       X_\infty=\bigcap_{R\ge1}
          \overline{\{ S^j c : |j|\ge R\}},\qquad
       d_\lambda(x,y)=\sup_{j\in\mathbb Z} e^{-\lambda|j|}
                                           \|x_j-y_j\|_\infty ,
                   \quad\lambda>0.
\]
This is the compact shift-invariant set of spatial limits at infinity. For a hypothetical exact line realization of a separating experiment in continuum dimension at least two, there is \(h>0\) such that
\[
             h_{\rm top}(S|_{X_\infty})\ge h,\qquad
             \dim_H(X_\infty,d_\lambda)\ge h/\lambda .            \tag{S23}
\]

**Proof.** Fix a length \(l\). Every sufficiently remote spatial block of length \(l\) is within \(\delta_*/8\) of a block in \(X_\infty\), by compactness and passage to a subsequence. Let \(M_l\) be the covering number of the length-\(l\) blocks of \(X_\infty\) at sup radius \(\delta_*/4\). Apart from \(O_l(N)\) blocks meeting a fixed central interval, the length \(2AN+1\) arrays of the entire spatial sequence can be covered by at most \(M_l^{\lceil(2AN+1)/l\rceil}\) concatenations at radius \(\delta_*\). For the last incomplete piece one uses a full remote block or enlarges the exceptional central interval by \(l\). Equation (S21) with \(U\) all sites and \(N\to\infty\) therefore gives
\[
                \log M_l\ge h l,\qquad h=c_* /(2A)>0.
\]
The length-\(l\) dynamical distance for the shift dominates the sup distance on the first \(l\) coordinates. This proves the entropy assertion.

For the dimension assertion, suppose for some \(0<s<h/\lambda\) that the \(s\)-dimensional Hausdorff measure vanishes. Choose \(s\lambda<a<h\) and a finite open cover of the compact set by sets of sufficiently small positive diameters \(r_i\) with arbitrarily small \(\sum_i r_i^s\). One can first enlarge a countable Hausdorff cover by a summably small amount and then use compactness. Put \(l_i=\lfloor\lambda^{-1}\log(\delta_*/(8r_i))\rfloor\), all positive. Each set fixes the first \(l_i\) coordinates within sup distance \(\delta_*/8\), and the cover can be chosen so \(\sum_i e^{-a l_i}<1\).
Read a point successively in pieces of these lengths, each time choosing a cover element containing the shifted point, until the total length first reaches \(l\). Each resulting list covers its length-\(l\) block within the resolution defining \(M_l\). The number of lists is at most
\[
       e^{a(l+\max_i l_i)}
              \sum_{k\ge0}\left(\sum_i e^{-a l_i}\right)^k,
\]
by summing their exponential length weights. This contradicts \(M_l\ge e^{hl}\) as \(l\to\infty\). It proves (S23).

Thus, among ordered line models whose spatial coefficient hulls have zero topological entropy, there is an unconditional obstruction already for the two-torus. This excludes, for example, coefficients converging on each end to a periodic or quasiperiodic table, without any prescribed rate of convergence. The limit hull of a continuous quasiperiodic table is a continuous factor of an isometric rotation and has zero entropy by uniform continuity and compactness.

The entropy in (S23) concerns **translation of the spatial coefficient field**, not the time shift of the supplied record. Its positive lower bound is conditional on dimension reduction, whose existence remains open. The ordering on a line is intrinsic once the placement is fixed. The metric parameter \(\lambda\) is a chosen resolution scale, so a unique numerical fractal dimension is not being inferred from the word law.

### 9.2. Freely specifiable binary data at positive spatial density

There is also a concrete form of the forced spatial complexity. Two disjoint compact sets of local coefficient vectors \(A_0,A_1\), at strictly positive distance, and a set \(I\subset\mathbb N_0\) of **positive lower density** exist such that
\[
   \text{for every }\xi\in\{0,1\}^{I}
       \text{ there is }x\in X_\infty
       \text{ with } x_j\in A_{\xi_j}\quad(j\in I).              \tag{S24}
\]
In particular, on a closed subset of the limit hull a fixed two-way test of the local tables reads an entire binary Cantor space. This does not assert that the time-indexed observed process has independent bits, or that \(I\) is an arithmetic progression.

Here is a direct argument. The bounds on \(M_l\) in §9.1 give at least \(e^{hl}\) blocks separated at sup resolution \(\delta_*/4\), using a maximal separated set. Partition a box containing the local alphabet by a cubic mesh of side less than \(\delta_*/8\). Randomize the common translation of the mesh uniformly over one mesh cell. Declare a vector bad if it is within a small fixed \(\eta>0\) of any mesh boundary. For any prescribed \(\theta>0\), by taking \(\eta\) sufficiently small the probability of badness for each vector is at most \(\theta/2\). Thus some mesh translation leaves at least half the blocks with at most \(\theta l\) bad coordinates.

Retain a subfamily with the same bad positions and the same cell choices at those positions. With \(Q\) a fixed upper bound on the number of cells meeting the alphabet, the loss factor is at most \(\sum_{j\le\theta l}\binom lj Q^j\). Take \(\theta\) small so the good-coordinate strings still have at least \(e^{hl/2}\) distinct cell patterns for large \(l\). Distinct original blocks cannot agree in every cell, by their separation. Good entries lie in the closed cell cores obtained by deleting the open \(\eta\)-strips, and these cores are mutually separated.

Call a set of positions shattered when, after choosing two distinct cell labels at each of them, every combination occurs in the family. A family of length \(l\) strings whose largest shattered set has size \(r\) has at most
\[
                    \sum_{j\le r}\binom lj\binom Q2^j
\]
members. For a proof group the prefixes by their last symbol extension. Count each distinct prefix once and charge its extra copies to pairs of distinct extensions. For any fixed pair, the family of prefixes admitting both has largest shattered size at most \(r-1\), since otherwise one could add the last coordinate. The union of all prefixes has largest shattered size at most \(r\). Induction proves the displayed binomial sum.

It follows that at least \(c l\) positions can be shattered for a fixed \(c>0\). Retain a positive fraction having the same pair of labels, thus obtaining independent choices on a set of at least \(\alpha l\) positions for some \(\alpha>0\). Along a subsequence both cell labels are fixed and the translations converge. Enlarge the two limiting cores slightly to fixed disjoint compact neighborhoods \(A_0,A_1\), still at positive distance. They contain the corresponding varying cores for all sufficiently late terms of the subsequence.

For each such index set choose a suffix starting where its prefix count minus \(\alpha/2\) times prefix length is minimal. The suffix has length at least \(\alpha l/2\), and each of its prefixes has proportion at least \(\alpha/2\) of chosen indices. Shift the blocks to that starting point, using shift invariance of \(X_\infty\), and take a diagonal limit of the index indicators. The limiting \(I\) has lower density at least \(\alpha/2\). Any prescription on a finite initial part is realized by a point of the hull. Compactness and closedness give (S24) for every infinite prescription. The binary readout is continuous on the closed set of points passing one of the two tests at every specified index.

### 9.3. Conditioning on the observed past

The constants in (S21) can be chosen for the hidden posterior at a starting site given **any observed past event of positive probability**, and almost surely given the entire observed past. Use the convention that the next letter is read after the next transition. The same conclusion holds for reversed tables and the observed future.

Indeed for any such initial probability row \(\lambda\), the pair products in §8 still give exactly the identity. On the continuum the products act as constants on \(1\), so conditioning on a preceding observation string changes none of those expectations. The equality extends to the entire past by conditional expectation, using only countably many tests. Conditional independence at the starting hidden state gives the asserted matrix evaluated with \(\lambda\).

Group patterns at the starting point instead of the first cut. For the expansion behind (S21) include also the displacement from that point to the first cut. There are at most \(V^k\) tuples instead of \(V^{k-1}\). Multiply the row factors by the starting mass \(\lambda_x\). Every column perturbation still lies within the indicated array of the starting point, with the same total displacement budget in (S22). The omitted mass costs at most \(C^N\lambda(U^c)\) directly. Thus neither a stationary tail bound nor a lower bound on the probability of the conditioning event is needed. In particular no observed past can reduce the posterior to a subexponential library of local tables at the indicated fixed resolution and exponentially small exceptional mass.

### 9.4. A smooth separating chart at mixed positive times

The fixed-resolution conclusion (S21) and hence (S23)–(S24) apply also to a common placement for the mixed-time setting of [AC §§1–3](geometry2.md), as soon as the measured time set has an accumulation point in \((0,\infty)\). One **finite** list of measured transition tables, assembled in the coefficient field, suffices. There is no regularity assumption on how the hidden steps vary with time. We use the finite signed joining step suggested by the common-model argument.

Indeed, choose \(D\) orthonormal propagated halves \(W_i1\) of length at most \(m\), as in AC, with \(D>(1+2A(2m+1))^n\). Such a choice exists if \(n<d\) and \(d\) independent smooth coordinate differentials occur on a chart. The projection \(\Pi\) onto the constants belongs to the operator-norm closed linear span of the observed heat steps. Every bounded linear functional annihilating these steps annihilates \(K_z\) for \(\Re z>0\) by norm holomorphy and the accumulation point, hence also \(\lim_{s\to\infty}K_s=\Pi\). Apply Hahn–Banach. Choose a finite real combination \(J\) of measured steps with
\[
                 \|J-\Pi\|\le (8D^2\max_i\|W_i\|^4)^{-1}.
\]
Insert \(J\) at the joins between alternating pairs \(W_i^* W_j\). Equation (AC7) and its inverse-ratio proof give smallest singular value at least \(2^{-k}\) at every length \(k\). The same formal signed combination on the hidden side still costs just one jump. Its coefficients affect the exponential norm estimates alone. Take \(C_*\) larger and \(\delta_*\) smaller in §9 so the error is below \(2^{-k}\) instead of one. All the rank counts go through unchanged.

For the posterior version of §9.3, prepend \(q=Ck\) blank copies, rounded up, of one fixed measured step, before taking the expectation. On the continuum a single heat step converts any initial probability to a density of uniformly bounded \(L^2\) norm by kernel boundedness. Subsequent blanks contract its centered part by a fixed factor per step. Taking \(C\) large makes the resulting matrix differ from the stationary one by less than \(2^{-k-1}\) in operator norm, since all word costs including the index count are at most exponential in \(k\). The additional initial displacement has only \(O((1+k)^n)\) possibilities, and increases the radius and total length by a fixed multiple. This preserves the positive exponential rate in (S21), now for past conditioning when the experiment is a probability readout. The dimension deficit alone therefore forces spatial entropy on a line for these mixed-time observations, just as for the one-time torus selectors.

### 9.5. A single spatial path in higher dimensions

There is a higher-dimensional version with a distinguished sequence of positions. Let \(X_\infty\) now be the set of limits of lattice translates of the coefficient field along vectors tending to infinity. Under the strict cut surplus there are a single sequence \(z_j\in\mathbb Z^n\), \(j\ge0\), with \(z_0=0\) and \(\|z_{j+1}-z_j\|_\infty\le AB\), a positive-lower-density set \(I\) of times, and two disjoint closed intervals \(J_0,J_1\) at positive distance such that **one scalar table entry** \(c_\ell\) satisfies
\[
     \forall\,\xi\in\{0,1\}^I\quad
       \exists\,x\in X_\infty\quad
           x_\ell(z_j)\in J_{\xi_j}\quad(j\in I).                 \tag{S25}
\]
This path can depend on the model. The assertion does not presume a lattice direction with positive entropy per unit volume.

In the proof of (S21) the covering can be chosen separately for each displacement tuple. For that tuple only the ordered list of the \(k\) patches of radius \(AB\) centered at the cut positions is needed, since each column block stays in such a patch. The same bounds, or simply the ordinary degree count in \(O(k)\) variables for these fixed-size patches, show that at least one path of \(k\) successive cuts has a list of patches requiring at least \(e^{c k}\) balls at some fixed positive resolution. One can discard all first cuts in a box of radius \(k^2\) at rank cost \(O(k^{2n}) V^{k-1}\), still strictly smaller in exponential rate than \(D^k\). Thus the patterns just counted occur along translates based arbitrarily far out, with every point of each translated path escaping as \(k\) increases.

Apply §9.2 to the fixed finite-dimensional patch alphabet. Pass to a subfamily with a common pair of cube cores, then fix one coordinate where the cores have separated projections. This fixes one spatial offset from a cut and one scalar entry of the coefficient table. Translate the base points by that offset. Use the suffix selection of §9.2, recentering at its first cut. All centered points still escape since the total displacement is \(O(k)\). There are finitely many allowable successive displacements. A diagonal subsequence fixes in the limit the sequence of increments, the independent index set and the two disjoint intervals. Every finite prescription on those indices is realized by an escaping sequence of translates, hence by a point of \(X_\infty\). Compactness proves (S25).

As a consequence the limit hull equipped with
\(d_\lambda(x,y)=\sup_{z\in\mathbb Z^n} e^{-\lambda\|z\|_\infty}
 |x(z)-y(z)|_\infty\)
has positive Hausdorff dimension even for \(n>1\). Restrict to the closed set in (S25) and read off its binary choices. In this metric, a set of diameter less than \(\operatorname{dist}(J_0,J_1)e^{-\lambda AB l}\) fixes the first \(l\) times of the binary sequence on \(I\). Its image has fair-product outer measure at most \(2^{-|I\cap[0,l)|}\). Applying this to an arbitrary cover and using surjectivity, the dimension is at least
\[
        \frac{\log 2}{\lambda AB}\,
                    \liminf_{l\to\infty}\frac{|I\cap[0,l)|}{l}.
\]
Thus every hypothetical reduction below the cut dimension forces freely varying binary data in the translated local tables, irrespective of stationary mass concentration.
