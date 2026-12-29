# Local cancellation and the polynomial graph bound

**Theorem CPV.** For the full polynomial list of [Theorem CS](circuits.md), including different degrees and arbitrary finite-difference ranks, there is a single compact-error comparison with the same cutoffs, ordered positive-gap words and positive semidefinite reversible steps, having
\[
                    |B(x,R)|\asymp R^{m+1}
                 \quad(x\text{ any site},\ R\ge1)
 \tag{CPV1}
\]
for each support graph and for their union. The singular-value estimate holds with some \(\sigma>0\). Thus the infimum of uniform growth exponents lies in \([p_*+q,m+1]\), hence in \([m,m+1]\) when \(q=d\).

For each fixed window and terminal state, the charges connecting distant frequencies sum to zero over the Fourier orientations of that window alone. One can therefore send those charges along a single central coordinate. This avoids a limitation of the direct extension of the [quadratic routing](circuits_volume.md), where the clock coordinates can be moved independently of all other noncentral coordinates.

## 1. Boxes in the polynomial group

Use \(G=\Lambda\rtimes\mathbb Z^d\) of [CU §1](circuits_upper.md), with law \((F,v)(F',v')=(F+\tau_v F',v+v')\). Choose a lattice basis of \(\Lambda\) adapted to the flag \(\Lambda\cap V_a\), with weight-\(a\) coordinate blocks \(F_a\). For the coordinate-unit generators,
\[
               |(F,v)|_G\asymp |v|+\sum_a |F_a|^{1/a}.
 \tag{CPV2}
\]
The lower estimate is the box count in CU. For the upper estimate take a chosen vector \(w\in V_a/V_{a+1}\) of (CS10). The two words there and the inverse of one of them give a word of length \(O(t)\) in \(G\), shift zero and polynomial in \(V_a\), with image \(t^aw\). Change the shift sign to switch to (CU1) and use a fixed word for each letter. By taking \(t=2^j\) and bounded base-\(2^a\) digits, every multiple \(kw\) with \(|k|\le C R^a\) occurs in this quotient at cost \(O_C(R)\).

The selected vectors span a finite-index sublattice of \((\Lambda\cap V_a)/(\Lambda\cap V_{a+1})\) by rational independence in full dimension. Use fixed representatives of the finitely many cosets, then coordinates of size \(O(R^a)\) in that sublattice to prescribe any weight-\(a\) block of size \(O(R^a)\). The higher blocks of the resulting word are \(O(R^h)\) at weight \(h>a\), by the box inclusion. Correct each block in increasing order at zero shift, then append the horizontal displacement \(v\). This proves (CPV2).

Let \(E_*\) be a basis vector of weight \(D\), so it is a linear polynomial and central in \(G\). Such a vector exists by the highest nonconstant derivatives. Let \(b\) denote any weight-one coordinate. Since \(\tau_v E-E\in V_2\), this is a homomorphism \(G\to\mathbb Z\).

## 2. Placement of the orientations

Use the angular laws, common frame coefficients and reference value of (CU4)–(CU5), now with the packet trees of [EV §§1–3](../equivalence_20261227b/end_volume.md) instead of unitary rotations. At a dyadic scale \(R\) take
\[
  \alpha=(4d+4)^{-1},\quad L=64^h,\quad
  h=\lfloor\alpha\log_{64} R\rfloor,\qquad
  h_R=2^{\lfloor h/(4d)\rfloor},\quad M=(4h_R)^d=2^u.
\]
Then \(u\le h/2\) for large \(R\), \(M^4=o(L)\), and \(L/64^u\gg h_R\) with quotient tending to infinity. These scales give the profile exponent \(\sigma=\alpha/(24d)>0\). Word balls of radius \(CL\) in \(G\) have polynomial cardinality by §1. The exponent and coupling estimates of CU apply because \(L=o(R)\).

For each of the \(M\) rows \(f_i\) of unitary cyclic Fourier synthesis, every packet has form
\[
                         f_i\mathbf1_A H_g,
 \tag{CPV3}
\]
where \(A\) is a set of slots and \(H_g\) denotes (CU4) with offset zero. The profile has zero guards. The root has the whole cube and ordinary grid phases. The subsequent rows have the signed constant tuples of KT. All orientations use the identical binary subdivision, all ordered pairs of current packets at a branch, the identical state lists generated from every step by (CU5) and the preceding states, and identical depth amplitudes \(R^{-B_0\ell}\). Equal states are identified at each depth. The last two levels have unchanged lists of one or two singleton packets. We keep unused rows as well. The signed equations, degree, Gram and terminal-incidence arguments of [CV §1](circuits_volume.md) use only these properties, the common scalar rule (CU5) and the polynomial ball bound. Thus they hold in this group. The large fixed amplitude exponent is taken after the ball exponent. Every state satisfies \(|g|_G\le C_0 L\), in particular \(|v|_\infty\le C_0 L\).

Take \(X=G\times Y\), where \(Y\) is the integer line with reflected diamonds of EV §3. Its height is written \(l\). Each diamond has a first half given by the packet tree, height \(L\), and a reflected second half, with corresponding leaves identified. There is a monotone path to every other height from any vertex. Fix one monotone line through all diamonds. By EV7 and (CPV2), \(X\) has uniformly bounded degree and uniform two-sided ball growth \(R^{m+1}\).

Let \(c\in h_R\mathbb Z^d\) be the cube center. Choose \(P=\lceil(4C_0+10)L\rceil\). For each residue \(c\bmod P\) place **one** diamond in a separate height interval of length \(3L\) between \(20R\) and \(21R\). They fit since \(P^dL=o(R)\). The ranges for different dyadic scales are disjoint. At the tree vertex \(y\) place orientation \(i\), state \(g=(F,v)\) at
\[
               \big((iN E_*,c)g,\ y\big),\qquad
                     N=\lceil C_1 L^D\rceil .
 \tag{CPV4}
\]
The ambient velocity is \(v'=c+v\). For a fixed diamond, the residue and \(v'\) recover \(c\) by the velocity bound. After translating back by \((0,-c)\), possible orientations have their central-coordinate intervals disjoint for sufficiently large \(C_1\) by (CPV2). The remaining state is then unique. Other copies are bounded in number. All internal edges have bounded jumps by left invariance. Even at the furthest orientation the distance to the ambient origin is \(O(R)\), since \(L M^{1/D}=o(R)\) and \(|c|=O(R)\).

At a fixed terminal row record, including state, packet, signed copy and leaf but excluding \(i\), the locations in (CPV4) differ only in the central coordinate. Its incident frequencies are in
\[
                 v'+\{k_1-c,k_2-c\}+\mathcal E ,
 \tag{CPV5}
\]
where \(k_1,k_2\) are the leaf slots and \(\mathcal E\) is one fixed finite set. For a given scale and leaf the two slot offsets are the same for all centers because the partition is by translated raw slots.

## 3. Local cancellation of distant frequency pairs

Fix a step. Write \(\mathcal F,\mathcal G\) as in CU §3 and \(\mathcal H'=\mathcal G-S^0\mathcal F\) after the internal packet equations. At every fixed terminal record of §2 denote its row in orientation \(i\) by \(a_i\). There is one constant \(J_*\) such that
\[
       \sum_{i=1}^M
          (\mathcal H'_{a_i,p})^*\mathcal F_{a_i,q}=0
          \qquad (|p-q|_\infty>J_*).
 \tag{CPV6}
\]
This identity holds for each leaf, packet, signed copy and terminal state separately, before summing any orientations of other records. It is important here to use the ordinary complex coefficient calculation before realification.

Write \(\theta_i\) for the grid angles. The space of coefficient functions of \(i\) spanned by \(1\) and the observed phases \(e^{\mathrm i s\cdot\theta_i}\) is closed under conjugation because the signed set is symmetric. Every scalar internal edge coefficient belongs to this space when assigned by the linear packet rule of EV §2. To see this, make all direct assignments independent of \(i\), using the same destinations and copies including zero coefficients. This is possible by (CU5), which acts on (CPV3) without changing \(f_i\). At the first layer all coefficients to children are therefore constant. In each incoming adjoint contribution use the conjugate of an earlier coefficient times the earlier row's multiplier tuple, or just the conjugate for the unit block. A nonconstant tuple occurs only at the principal row, where the previous edge coefficient is constant. All subsequent decompositions, assignments to signed copies and sums are linear with constants independent of \(i\). Induction proves the claim. No multiplication of two nonconstant coefficient functions occurs.

At the terminal row, \(\mathcal F_{a_i,q}\) is a sum of terms \(f_i(k)\) times fixed vectors, with \(q=k+v\) for a nonzero raw profile. Each term of \(\mathcal H'_{a_i,p}\) is \(f_i(k')\) times a vector of the coefficient functions just described, with \(p=k'+v+O(1)\) by the direct or preceding state displacement. Every nonzero term has both raw slots inside the guarded support. By Fourier orthogonality the sum in (CPV6) vanishes term by term unless \(k-k'\) equals a bounded observed shift or zero modulo the grid. The zero guards prevent that congruence from wrapping, so \(|k-k'|_\infty\) is bounded. This proves (CPV6).

To see its force in the Hermitian equations, at each terminal incidence \(a_i,p\) choose the simplex group at the very same location, with block \(R_{p,z}\), and couple to it by \(\mathcal H'_{a_i,p}R_{p,z}^{-1}\). Its adjoint changes the charge \(R_{p,z}^*\mathcal H''_{(p,z),q}\) by exactly
\[
                      -(\mathcal H'_{a_i,p})^*\mathcal F_{a_i,q}.
\]
Replication amplitudes and the possibly different stationary masses of the orientations cancel. All other original simplex terms and nonterminal couplings have bounded frequency width. Increasing \(J_*\) to include their width, every charge on a distant pair is therefore a sum of the separately zero-total families in (CPV6). The same holds on the opposite list with the appropriate negative adjoint. No near-frequency charge has been discarded.

## 4. Infinite sets for each frequency

Write a location as \((F,v',y)\in X\), \(l=l(y)\). The following sets keep the polynomial variable \(F\) free except where explicitly stated. Put \(r_p=1+|p|_\infty\).

### Terminal points and their paths

At every \(F\) start at \((F,p,y_0)\), on the fixed monotone line at height zero. For each diamond leaf and each permitted offset \(\delta=k_i-c+e\) from (CPV5), ascend that line to the diamond entrance and take the prescribed first-half path to the leaf. Keep \(v'=p\) until the final unbranched stem, and interpolate there to \(v'=p-\delta\) with coordinate changes at most one per level. This is possible since \(|\delta|_\infty=O(h_R)\) and the last unbranched stem has length \(L/64^u-O(1)\). The interpolation depends only on the leaf and offset, including scale, and is translated by \(p\). Keep the prefix up to \(C_2 r_p\) levels and include the start. Denote the union by \(E_p\).

These are bounded jumps since changing only \(v'\) at fixed \(F\) is a right velocity move. At a given location the vertical paths before interpolation can carry only \(p=v'\). During interpolation the vertex of \(Y\) identifies the terminal stem and the remaining choices of offset are bounded in number. Thus the multiplicity of distinct \(p\)'s is bounded. Matching neighboring labels along the same path and clamping the excess bounded number of levels proves the Hausdorff bound. Each visited point is within \(O(r_p)\) of its own start. For every actual terminal incidence \(|p|\asymp R\), so taking \(C_2\) sufficiently large includes the entire required path. In particular **every** polynomial coordinate \(F\) at the terminal leaf and the specified \(v'\) carries both labels of an interacting pair. This includes all intermediate points of the central line between the orientations.

### The sparse part and its connection to the terminal starts

For the horizontal tuple use \(x=(v'_d,l,v'_1,\ldots,v'_{d-1})\). Use the clipped, folded type \(u=u(p)\) of [CR §2](../equivalence_20261227b/compact_reservoirs.md), zero on the required near-frequency box. The map is Lipschitz and has polynomial fiber size in the auxiliary cutoff \(H\), also in each single coordinate. Let \(C_p=\prod_{j=1}^{d+1}A_{p,j}\) be the product image of the unsplit center map \(F_u\) of [D1](../dimensions_20261227/duality_max.md), and \(c_p=F_u(0)\). For each fixed argument it moves by \(O(1)\) at bounded changes of label. All points move by \(O(r_p)\) under \(F_u\). The sets have polynomial local multiplicity. Keep every branch of \(Y\) at an allowed height.

Let \(W_p\) consist of all \(x\in C_p\) with \(F\) free, and for each index \(j\) the set where \(x_j\) is free, the other entries are in their respective \(A_{p,i}\), and \(b\in A_{p,j}\). Every such component tests the entire product on its indicated coordinates, giving the same polynomial multiplicity. The fixed-input bound of D1 gives the Hausdorff estimate. When changing \(b\) use a right move by its weight-one generator, allowing all other polynomial entries to drift. Changes of height can always use a monotone path. For \(u=0\) the sets fill \(X\).

We need a bounded-multiplicity family \(I_p\) of connections from the starts \(v'=p,l=0\) to \(x=c_p\), at every fixed \(F\). A path that simply forgets one velocity coordinate need not have bounded multiplicity. Here is an explicit path on the fixed monotone line. Use unit coordinate moves or simultaneous unit moves in distinct coordinates. For \(t=\max_i u_i\ge2\), formula (3) of D1 at the zero argument gives
\[
      c_p=(A(t),B(t),A(t)+u_1-u_d,\ldots,A(t)+u_{d-1}-u_d),
                       \qquad A(t)+B(t)=t ,
\]
where \(A,B\) are nonnegative Lipschitz integer functions by that formula.

1. Starting at \(v'=p,l=0\), change each \(v'_i\) from \(p_i\) to \(u_i\). Before each change move \(l\) from zero to \(p_i\), and afterwards return to zero.
2. Change each \(v'_i\) for \(i<d\) from \(u_i\) to \(u_i-u_d\), storing the old \(u_i\) temporarily in \(l\) by the same rule. Keep \(v'_d=u_d\).
3. Change \(v'_d\) from \(u_d\) to \(t\), saving the old value in \(l\) during the change. With the other coordinates fixed at the differences \(z_i=u_i-u_d\), recovery is possible at the end by \(u_d=t-\max(0,z_1,\ldots,z_{d-1})\).
4. Change each \(z_i\) to \(A(t)+z_i\), storing the old \(z_i\) in \(l\) during that change. Finally move \((v'_d,l)\) from \((t,0)\) to \((A(t),B(t))\) along \(v'_d+l=t\).

At each fixed stage the indicated stored coordinate, or the coordinates before loading or after unloading it, recover the input up to the clipping fibers. The number of stages depends only on \(d\). For \(t\le1\) use the four-stage path with \(A=t,B=0\), then append a bounded final segment to \(c_p=0\). There are only polynomially many such labels. All paths have length \(O(r_p)\) and bounded Hausdorff distance at neighboring labels, since each straight segment has endpoints moving by \(O(1)\). This also covers the split at \(t=1\), without changing the long clipped portions of the paths. The construction works for \(d=1\) with the empty difference list.

### Paths to a common root

Put \(\mathcal R_p=E_p\cup I_p\cup W_p\). Use the root \(o_p\) with \(F=0,x=c_p\) on the chosen line. Every starting point \(z\) in this set can reach \(o_p\) along a bounded-jump path in the set satisfying
\[
                 d_X(o,w)+d_X(w,z)\le d_X(o,z)+C r_p
 \tag{CPV7}
\]
at every visited point \(w\), where \(o\) is the ambient origin. Indeed from \(E_p\) or \(I_p\) enter \(W_p\) in \(O(r_p)\) steps. A point of a replacement component of \(W_p\) can restore its free coordinate to a center in \(O(r_p)\) steps. From a first-component point follow an ambient shortest path to \(o\), moving each visited point to a first-component point at distance \(O(r_p)\) by projecting \(x\) through \(F_u\) with \(F\) fixed and lifting the changed height monotonically. Keep the original start in place and end at \(o_p\).

To connect consecutive projected points stay within \(O(r_p)\) of the original edge. Temporarily move \(b\) to a nearest element of \(A_{p,j}\) by right steps, adjust \(x_j\) freely there, then restore \(b\) by right steps. Use the reverse of the first height lift, the original height edge if present and the next height lift to join the actual branches of \(Y\). This costs \(O(r_p)\) moves for all horizontal adjustments. Now the two points have the same \(v',y\) and are at ambient distance \(O(r_p)\), with \(x\in C_p\). Their relative group element has shift zero and polynomial \(\tau_{-v'}(F_2-F_1)\). Its weight-\(a\) coordinates are \(O(r_p^a)\) by (CPV2). Apply individual right polynomial generators at fixed \(v'\) to correct this relative element coordinatewise. The entire path of partial relative elements stays in the same weighted box, hence within ambient distance \(O(r_p)\) by the other half of (CPV2). The number of moves in this last part may exceed \(O(r_p)\), which has no effect on (CPV7). The path can be made simple by erasing loops. This proves (CPV7) by comparison with the ambient shortest path.

## 5. Hermitian completion and stochasticity

Use \(\mu(z)\propto\rho^{d_X(o,z)}\) with \(2\Delta\rho<1\) for the degree bound \(\Delta\) of \(X\). All \(\mathcal R_p\) contain a start with \(F=0,v'=p,l=0\), giving mass at least \(e^{-C r_p}\). Near-frequency lists are all of \(X\). Replicate the frame and use the same simplex matrices and near operator as in [CU §5](circuits_upper.md) with these sets. For the terminal incidences use the same-location choice required by §3. The estimates on original and corrected charges hold as in CU and EV §7. Specifically, a nonzero terminal charge at \(p,q\) is bounded by \(Ce^{-c|p|^{3/2}}\mu(z)\) even before summation over the records at its location. Indeed \(|p|\asymp |q|\asymp R\), the internal norm losses are at most \(\exp(O(L\log R))\) against Gaussian decay and \(d_X(o,z)=O(R)\).

For bounded differences use (CPV7) exactly as in CU, sending the absolutely summable charges to one common root, with bipartite alternation at distinct frequencies. For the remaining pairs use (CPV6) record by record. Send each such zero-total family to its first orientation along unit steps of \(E_*\), using alternating copies of \(p,q\) at each visited point and adding a same-location edge at the end if necessary. Both labels exist along the entire path by §4. By (CPV4) and (CPV2) each path stays in the ambient \(O(R)\)-ball, so it also satisfies (CPV7) with a larger constant. The \(q\)-side families with negative adjoints can be sent separately. The divergences are correct on each list because each family already sums to zero.

For a fixed pair the starting multiplicity at any location is polynomial in \(H\), including all individual terminal records, by (CPV4). By (CPV7) and polynomial volume growth the total edge cost at \(w\) is bounded by
\[
           C e^{-c'|p|^{3/2}+C r_p}\mu(w)
                              \sum_z \rho^{d_X(w,z)} .
\]
Here all polynomial losses in the auxiliary cutoff have been absorbed in the active outer region. This proves absolute convergence and the needed norm estimates after the simplex inverses. Every coupling still has bounded jump length, so the polynomial local multiplicity controls all pairs at once. This completes the Hermitian equations for each listed step.

Finally use the common Metropolis motion and angular laws as in [CV §3](circuits_volume.md). The common lower heat bracket, uniform complementary norm gap, Gram identities and propagated equations establish the positive half-steps with one shared isometry. Squaring gives the claimed stochastic steps, words and cutoffs. The tail estimate follows from the same cosine profiles and nonprincipal Gram budget as in EV. The numbers of atoms at locations are uniformly positive and bounded after fixing the cutoff, location neighbors communicate for every step, and all jumps are uniformly bounded in \(X\). This proves (CPV1). \(\square\)

## Finite checks

[The exact diagnostic](circuits_checks.py) recovers the four-dimensional weights \(13,41,59,85\) for the quadratic, separate quartic, radial quartic and separate sextic examples. It checks 146 polynomial identities covering the positive word pairs and reference frequency, plus 3006 guarded Fourier cancellations in a one-dimensional test of (CPV6). The same test without guards gives 18 nonzero wrap terms. These calculations check the formulas in finite examples, without certifying the infinite placement or completion.
