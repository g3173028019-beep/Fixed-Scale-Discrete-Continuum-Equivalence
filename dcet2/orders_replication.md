# O1. A Euclidean replacement for the history graph

This note gives a geometric version of the conditional-law reduction in [D](../equivalence_20261227b/degree.md). It applies to finitely many positive times. The input is an auxiliary signed construction. Its propagation equation need only hold on a specified subspace. In particular it can be used for only one parity of the high inputs.

## Statement

Take a closed connected smooth probability-volume manifold, a complete finite heat band with real orthonormal eigenbasis \(1,f_1,\ldots,f_m\), cutoff \(\Lambda\), and a finite nonempty list of positive times \(t_a\). Use \(s_a=t_a/2\), \(s_*=\min_a s_a\). In the notation of D, fix the low nonconstant eigenfunctions \(\phi_i\) of energy \(<R\), the remaining high space \(H\), the high heats \(T_a\), high multipliers \(A_p\) and cross terms \(h_{pi}\) for the observed nonconstant letters. Choose \(E:H_0\hookrightarrow H\) a finite-dimensional inclusion containing every \(h_{pi}\) in its range, \(E c_{pi}=h_{pi}\). Let \(H'\subset H\) be closed. Fix \(\delta,\vartheta,b,d_0\) by D §§2–3 using the minimum heat density over the half-times \(s_a\), the absolute heat sum at \(s_*\) and the smallest half-time cutoff multiplier \(\min_a e^{-s_a\Lambda}\). In particular \(\delta,\vartheta,b>0\) are small and \(0<d_0<1\) is near one.

Suppose for all sufficiently large auxiliary \(R\) there is a real isometry \(Q\) from \(H\) into counting slots, a map \(J:H_0\to\) slots, symmetric matrices \(D_p\) on slots, and symmetric \(S_a\) with
\[
 \begin{split}
 Q^* D_p Q&=A_p,\qquad Q^*J=E,\qquad S_aQ=QT_a,\\
 S_aJ&=QT_aE,\qquad
 S_aD_p Q|_{H'}=QT_a A_p|_{H'} .                         \tag{O1.1}
 \end{split}
\]
The head is a single block \(V_*\oplus H_0\) with \(H_0\) included in \(V_*\subset H\), of dimension \(O(R^C)\), with the head form [D3–D4](../equivalence_20261227b/degree_sparse.md). Explicitly,
\[
 Q_{\rm head}=(U,0)^{\mathsf T},\qquad
 J_{\rm head}=(E_*/\cos\vartheta,bI)^{\mathsf T},\qquad
 D_{p,{\rm head}}=(\Pi_{V_*}A_p|_{V_*})\oplus0 .
\]
Here \(E_*\) is the inclusion into \(V_*\), \(U\) weights the restriction by cosines equal to \(\cos\vartheta\) on \(H_0\), and \(J\) vanishes elsewhere. The head functions are smooth. Outside the head each slot is scalar and its \(D\) tuple belongs to \((1+2\delta)\operatorname{conv}f(M)\), with no off-block entries. Give the slots addresses \(z\in\mathbb Z^q\), the head at zero. Assume there are at most \(R^C\) slots per address, the \(S_a\) have uniformly bounded displacement and \(\|S_a\|\le e^{-cR}\) for some fixed \(c>0\). Fixed constants and \(q\) are independent of \(R\).

**Theorem O1.** In separated Euclidean dimension \(q+2\), for any prescribed positive spacing, there exist common sites, positive masses, bounded band labels, an isometry \(\mathcal U\) from all of smooth-side \(L^2\) preserving the unit, and reversible stochastic positive semidefinite \(P_a\) with the entire specified cutoffs. They intertwine the listed heats and give
\[
 \begin{split}
 \mathcal U^* M_{\mathcal U f_p}\mathcal U &= M_{f_p},\\
 P_a M_{\mathcal U f_p}\mathcal U v
 &=\mathcal U e^{-t_a L}M_{f_p}v\quad
 (v\in {\rm low}\oplus H') .                                 \tag{O1.2}
 \end{split}
\]
Here low includes \(1\). Jumps are uniformly bounded. One can take the entire lattice, with positive loops and nearest-neighbor edges. No commutation away from the isometry is assumed.

## 1. Distributing the copies

Use quotient addresses \(y\in\mathbb Z^{q+2}\) with a strictly positive probability \(\nu\), to be fixed below. Tensor the slot space with \(L^2(\nu)\), and tensor \(S_a\) by the identity. In the slot at \(z\), let \(m=\|z\|_\infty\). Compress that copy space to the step functions for the following partition \(\mathcal C_m\) of the quotient lattice. The unit embedding \(v\mapsto Qv\otimes 1\), and likewise \(J\otimes1\), remain in the compression subspace. All of (O1.1) thus persist with the compressed symmetric motions, since \(D_p\) is scalar on ordinary slots and all head coordinates use the same partition. Norms do not increase. In counting coordinates each old slot now has one copy per \(C\in\mathcal C_m\), normalized with \(\mathbf1_C/\sqrt{\nu(C)}\). Its component in the new isometry is \(\sqrt{\nu(C)}(Qv)_z\), where an old scalar slot index is implicit. Head copies have \(C=\{y\}\) and are at \(y\).

For \(m=0,1\) use singletons at their positions, translated by \((z,0,0)\). For \(2p\le m<4p\), \(p\) a power of two, take the half-open lattice cubes of side \(2p\) with corners \(2p a\), \(a\in\mathbb Z^{q+2}\). Put \(c_i=(2a_i+1)p,\ \sigma_i=(-1)^{a_i},\ t=m-2p\). Give the copy the address
\[
 \left(
  (c_i+\sigma_i\min(t,p)+z_i)_{1\le i\le q},\
  c_{q+1}+\sigma_{q+1}\min(t,p),\
  c_{q+2}+\sigma_{q+2}\max(t-p,0)
 \right).                                                       \tag{O1.3}
\]
Without the offset \(z\), the centers move by at most one per increase of \(m\), ending at their parent centers. The assertion includes the scale change and an absolute bound for the first two levels. Two copies can interact only if their blocks overlap. Following a common point of the two blocks across the intermediate levels bounds the displacement in (O1.3) by \(C(1+\|z-z'\|_\infty)\).

There are at most \(C_q R^C\) slots at any quotient address. In the first phase \(0\le t<p\) the last coordinate is an odd multiple of \(p\), determining the scale. In the second phase the penultimate coordinate is an odd multiple of \(2p\). These coordinates are nonzero even on the signed lattice. For that scale only boundedly many centers fit, since the offsets are at most \(4p\) per coordinate. The moving extra coordinate gives \(t\) once its center is chosen. The first \(q\) coordinates then give \(z\), proving the bound. This construction extends the distributed Jacobi construction in [SL §3.2](../equivalence_20261227b/six_late_plane.md) to a general finite-dimensional core.

## 2. From copies to probabilities

Above each \(y\) take a head cell of conditional mass \(d_0\) and enough ordinary scalar cells to accommodate the maximum occupancy, padding as needed with zero actions. Split \(1-d_0\) equally among the ordinary cells, taking at least one. Write \(\ell_z\) for these conditional masses and \(\pi_z=\nu_y\ell_z\), using \(z\) now for an individual cell at \(y\). The number of cells above an address is polynomial in \(R\). Choose the quotient edges to include every nonzero displacement through the bound of (O1.3) and all nearest neighbors. Use the parent chain \(B'\) and its stationary law \(\nu\) of [D §4](../equivalence_20261227b/degree.md) on these addresses. Its degree is fixed. Choose the parameter \(\xi\) there with \(9\xi<\min_a e^{-s_a\Lambda}\). Use \(B_{zz'}=B'_{yy'}\ell_{z'}\). This is positive semidefinite, with nonconstant norm at most \(9\xi\). Every allowed symmetric counting entry is at least \(c R^{-C}\) by the conditional mass lower bound.

Use the exact conditional laws of D §§2–3, including the truncation of the smooth head functions. In each cell the low labels \(Y_i\) and the additional labels collectively denoted \(C_z\) are centered and jointly orthonormal. For the head use \(d'=d_0\). The prescribed conditional triples are
\[
 \mathbb E_z Y_pY_iY_j=\int f_p\phi_i\phi_j,\qquad
 \mathbb E_z Y_p C_z C_z^{\mathsf T}=D_{p,z},\qquad
 \mathbb E_z Y_pY_i C_z=
 \begin{cases} d_0^{-1/2}J_{\rm head} c_{pi}&\text{head},\\
 0&\text{ordinary}.
 \end{cases}                                                     \tag{O1.4}
\]
Their construction uses exactly the head form above, the ordinary alphabet bound, \(\|(c_{pi})_i\|\le\|f_p\|_\infty\) as a column operator, and polynomial head and low dimensions. It yields \(\|C_z\|\le R^{C'}\), \(|Y_i-\phi_i(y')|\le4\epsilon\|\phi_i\|_\infty\) for a common sampled point \(y'\) on each outcome, and fixed positive outcome probabilities independent of the cell after padding. In particular it works for bases of the head obtained from arbitrarily ill-conditioned smooth spans.

The half steps use \(B\) on conditional means, \(e^{-s_a\lambda_i} B\) on low coefficients, the compressed \(S_a\) on normalized extra coefficients \(\sqrt{\pi_z}\mathbb E_z(C_z G)\), and zero on the remaining channels. As in D (D23), dividing a matrix entry on an allowed pair by mean probability and destination conditional probability leaves the low approximation to the heat density and a correction bounded by \(R^{C''}e^{-cR}\). The chosen noise, summable uniform heat tail and strictly positive minimum make this positive for all sufficiently large fixed \(R\). Other entries vanish. Thus the half steps are stochastic and have absolute complementary spectrum strictly below their respective band thresholds. Replacing each lattice point by its fixed finite number \(M\) of atoms using positions \(a(My_1+j,y_2,\ldots)\), \(0\le j<M\), gives the claimed spacing and jumps. Holds and nearest neighbors are present.

Map the unit and low eigenfunctions to \(1,Y_i\), and high inputs to the new isometry in normalized extra coefficients. This defines the full \(\mathcal U\) and intertwines every half step. For a low input \(\phi_i\), the high coefficient of \(Y_pY_i\) at a head is \(\sqrt{\nu_y}J_{\rm head}c_{pi}\) by (O1.4), and elsewhere zero. This is the distributed \(J\) on \(c_{pi}\). On any high input \(v\) the low coefficient of \(Y_p\mathcal U v\) against \(Y_i\) in probability coordinates equals \(d_0^{-1}\langle h_{pi},v\rangle\) at heads and zero elsewhere. Its conditional average over each address is the required constant. Finally its high coefficient is the distributed \(D_p Qv\). Using (O1.1) proves the propagated identity on low and \(H'\) inputs and the compression on every input. Squaring each half step gives precisely (O1.2) and the claimed cutoffs. This proves O1. \(\square\)

The auxiliary cutoff and all expansions of degree and dimension are fixed before comparing any words. The argument does not take a limit in the spacing.


## 3. Saving one further coordinate

For \(q\ge1\) the same conclusion holds already in \(q+1\) coordinates. This optional refinement uses the [earlier D1 location map](../dimensions_20261227/duality_max.md), while keeping the present compression of arbitrary signed core slots.

Use \(u_i=|z_i|\), keeping the \(2^q\) possible sign patterns as slot labels. Write \(m=\max_i u_i\) and apply the preceding partition to \(\mathbb Z^{q+1}\). In (O1.3) replace the first \(q\) coordinates by the \(q-1\) coordinates
\[
             c_i+\sigma_i\min(t,p)+u_i-u_q,\qquad 1\le i<q,
\]
keeping the two extra coordinates as before with their indices shifted down by one. For \(m=0,1\) simply use the singleton location. A fixed core step changes each offset by a bounded amount. The same overlap argument bounds the displacement. The last two coordinates determine \(p,t\) and the possible centers up to bounded multiplicity. Once these are fixed, the differences \(a_i=u_i-u_q\) and \(m\) recover \(u_q=m-\max(0,a_1,\ldots,a_{q-1})\) and then all \(u_i\). Sign labels restore at most the fixed multiplicity \(2^q\). When \(q=1\) the difference list is empty and \(u_1=m\). The head remains at every singleton, so the proof of §2 is unchanged. In particular the final \(q+2\) in O4 can be replaced by \(q+1\).
