# CP. Five-observation time transfer across arbitrarily tight finite spectral clusters

## 1. A consequence of bounded local spectral incidence

Use the notation of [CT](cubic_time.md) for a D2 signed witness. Partition the active positive energies above the observed band into consecutive finite groups \(\mathcal J\), called packets, with these properties:

* Each packet has at most \(b\) energies and diameter at most one, for fixed \(b\).
* Neighboring packets have gap at least \(c e^{-C\lambda}\), where \(\lambda\) is the lower endpoint of the lower packet.

There is no restriction whatsoever on gaps between distinct levels in the same packet.

**Theorem CP.** Under the preceding packet hypothesis in place of (CT1), all the conclusions on the prescribed finite-time minimum in CT Section 1 remain valid. In particular, under the large-mark hypothesis at the half-times,
\[
                              \min(r,n_5)=\min(r,s_5).            \tag{CP1}
\]
As in CT, for a simple first cutoff with one centered probe the packet hypothesis alone suffices.

The construction separates propagation of heat from the fifth insertion. A common dilation is built separately on each spatial component of a packet. Within a component, a basis adapted to a weighted sequence of pair translates replaces the individual energies. It need not be an eigenbasis. All the high multiplication matrices are recovered on the original local sets, even when the geometry has to be enlarged for the heat currents.

## 2. Summable currents on a modified lattice

We use the following geometric lemma. Give a countable collection of connected vertex sets \(X_i\) with edges of bounded length in \(\mathbb Z^n\), \(n\ge1\), with at most \(D\) sets incident to each vertex. Original edges are retained. The lattice positions in this proof can be folded by a radius-preserving Lipschitz map of uniformly bounded multiplicity. For retention of the original positions use the [unfolded construction AP5](audit_cp.md). One may add copies of vertices at lattice addresses and additional edges of bounded length, keeping a uniform bound on total multiplicity, so that the following holds on each enlarged graph:
\[
 \begin{gathered}
  \text{Any two original vertices in the ball }|x|\le R
   \text{ can be joined within } |x|\le C(1+R).
 \end{gathered}                                                    \tag{CP2}
\]
Added vertices have radius at least \(c\) times the minimum radius of their original component, minus a fixed constant.

To see this take the sup norm and radii \(R=2^j\), starting beyond twice the fixed maximum edge length. For each \(X_i\) consider all its original sites in the inside boundary shell of the radius-\(R\) ball, of thickness the maximum edge length (rounded up to at least one). Connect these sites in a cycle for that component by new paths in the exterior of the ball within radius \(C_n R\). If there is only one site do nothing. Every inside segment of an original path that leaves the ball and returns may now be reconnected at that boundary shell. This proves (CP2) provided all the cyclic connections can be routed simultaneously with bounded multiplicity.

There are \(O(R^{n-1})\) boundary sites over all components, counting repetitions. Here is a precise routing argument. First fold all original addresses to the nonnegative sector
\[
            (x_1,\ldots,x_n)\mapsto
       (|x|,\text{the other }n-1\text{ absolute coordinates in increasing order}).
\]
Equivalently use the absolute values sorted with their largest first and the rest in increasing order. This changes the metric by a Lipschitz map, preserves the radius and costs at most \(2^n n!\) in multiplicity. Retain each original site separately with its identity, including the original coincidences needed for multiplication. Group the finitely many shell layers at their first coordinate \(R\) using bounded jumps, giving boundedly many ports per lattice point of the \((n-1)\)-box \([0,R]^{n-1}\). The cycles now prescribe a permutation of these ports. After bounded padding to constant multiplicity, permute the ports across the successive layers of the first coordinate by nearest-neighbor moves in the box for \(O_n(R)\) ticks. Carry their target legs straight back in separate slots. This is sufficient since all sites are at radii between \(R-O(1)\) and \(C_n R\), and only boundedly many dyadic annuli then overlap.

For completeness a permutation of a \(k\)-dimensional side-\(L\) box can be routed in \(O_k(L)\) parallel layers of adjacent transpositions. For a line use the alternating even and odd compare-exchange sort on the target indices. One direct bound is \(2L\) ticks: on a binary input the consecutive zeros in order move toward their final positions at speed one once unblocked by the preceding zero, with a waiting cost at most two per preceding zero. Indeed after the preceding zero has started its uninterrupted left moves, a following zero with a one to its left starts within two ticks and continues, including when it reaches the position immediately behind that zero. If the preceding zero has already stopped at its final position the same statement applies up to the new zero's final position. A zero preceded immediately by another zero either already has its final position or starts at the next tick after its predecessor vacates. Thus the \(j\)-th zero starts by time \(2j\) unless already finished and moves at most \(L-j\) times. Comparison with each possible threshold of the target indices reduces ordinary sorting to binary sorting. For a higher-dimensional box, regard the first coordinate as a line and the other coordinates as a transverse box. Make a bipartite multigraph between the starting and finishing transverse positions, with one edge per item. It is regular of degree \(L\), so Hall's condition and removal of perfect matchings give an edge coloring by \(L\) colors. Permute along each first-coordinate line to place its items at their colors, then within each color slice apply the lower-dimensional result, and finally permute along each destination line. Constant port multiplicity is one more bounded coordinate and the same argument applies to rectangular boxes. At \(n=1\) the number of ports is uniformly bounded even without subdivision. This proves the lemma.

A useful consequence is the following. On each enlarged component let \(D_x\) be prescribed rectangular or skew matrices, supported on original sites or on the enlarged component, with sum zero and
\[
                        \|D_x\|\le C e^{C E-c|x|},
\]
where \(E\ge1\) is its assigned energy. There exists an antisymmetric matrix flow of divergence \(D_x\) and bound \(C' e^{C' E-c' |x|}\). Join each original vertex to an original vertex of minimal radius by a simple path within the bound of (CP2). An added vertex is joined first along its routing path to a port, at cost in radius at most a fixed multiple of its own radius plus a constant. Send the required charge along these paths. A given edge near radius \(R\) receives only contributions from sites at radius at least \(c'R-C'\). The summable tail and bounded occupancy give the desired bound. If the total \(\sum\|D_x\|\) is at most \(C e^{-bE}\), then it also bounds every edge flow by the same estimate. All paths are fixed independently of the matrix values.

The folded lattice can be used for the whole construction. An original row belongs to one marked copy there, so all its original measurement matrices can still be implemented within the same cell. Unsigned labels and nearest-neighbor edges enter only in the final conditional construction.

## 3. Spatial components of a packet

Fix a packet of lowest energy \(E\), suppressing its name, and restrict the isometry \(Q\) to its spectral subspace \(H\), of dimension at most \(d_*=bm^2\). On this subspace let \(T=e^{-sL}\) be the signed witness's designated heat and \(Z\) the restriction of its pair columns. The real symmetric witness \(S\) satisfies
\[
                            S Q=QT,\qquad S d=Q_{\rm full} T_{\rm full} Z_{\rm full}.
\]
Here the subscript denotes the uncut data of D2. The projection argument (CT4) now selects the whole packet with cost \(C e^{CE}\) by using a cutoff identically \(x^{-2}\) on its multipliers, supported away from zero and the other packets over gaps of size at least \(c e^{-C'E}\). Its propagation bound is fixed. Hence at every site, for \(0\le j\le d_*\),
\[
                          \|Q_x T^j Z\|\le C e^{CE-c|x|}.        \tag{CP3}
\]
Indeed use the selector on \(d\) and then the \(j\)-th power of \(S\). No gap inside the packet occurs.

Connect the sites with \(Q_x\ne0\) when their distance is at most twice a common propagation bound for \(S\) and the packet selectors \(J\) of (CT4), increasing that bound to at least one. Take their connected components separately. These have uniformly bounded incidence over all packets, since each original row sees boundedly many energies. Write \(Q_c\) for the restriction to one component and \(G=Q_c^*Q_c\). At a site in the component every nonzero term of \(SQ\) on this packet comes from that same component. Thus \(Q_c^* S_{cc} Q_c=G T\), so \(G\) commutes with \(T\) by symmetry. It commutes with every heat in the packet, since \(T\) determines the energy projections. Restrict \(H\) to \(\operatorname{ran}G\) and use the isometry
\[
                      q=Q_c G^{-1/2},\qquad z=G^{1/2} Z .
\]
All formulas use the inverse on the range only. Then \(q_x T^j z=Q_xT^j Z\) on the component. In particular (CP3) persists with no inverse conditioning factor. The original inputs are mapped into these separate spaces by \(G^{1/2}\) on every component. Their squared Gram sums to the identity on each packet and the embedding intertwines the heats. Also \(q_x^* q_x\) sums to the identity on the component's finite-dimensional space. The pair matrix \(z\) has uniformly bounded norm. In fact
\[
                              q^*d=z                             \tag{CP5}
\]
on each normalized component. Indeed \(JQ_c=Q_c\) for the corresponding packet selector. To see this, extend \(Q_c\) by zero off the component and use \(JQ=Q\) on the whole packet. The possible output neighborhoods of distinct components are disjoint, so the equality holds on each. Then \(Q_c^*d=Q_c^*Jd=G Z\), giving (CP5).

Let \(U_t=e^{-tL}\) restricted to this component space. The matrices are interpreted in that space regardless of the selected basis. Choose the singular directions of
\[
                   Z_*=[z,T z,\ldots,T^{d_*-1} z].
\]
Write \(e_i\) for an orthonormal basis diagonalizing \(Z_* Z_*^*\), with eigenvalues \(\sigma_i^2\). Zero singular values may be retained. From (CP3),
\[
                  \|q_x e_i\|\sigma_i\le C e^{CE-c|x|}.          \tag{CP4}
\]
Every \(U_t\) for one of the finitely many preliminary half-times is a polynomial in \(T\) of degree less than \(d_*\), with coefficients bounded by \(C e^{CE}\), independently of internal spectral gaps. Indeed interpolate \(u^{t/s}\) on \([e^{-s(E+1)},e^{-sE}]\), using Newton divided differences bounded by the supremum of the corresponding derivative divided by its factorial. Products with up to \(d_*-1\) additional powers of \(T\) have the same bound by reduction modulo the characteristic polynomial or by the identical interpolation of \(u^{j+t/s}\). Hence
\[
                      U_t Z_*=Z_* R_t,\qquad \|R_t\|\le C e^{CE}.
\]
It follows, by taking the \(i\)-th row on the left and using the orthogonal rows of \(Z_*\), that
\[
                 |(U_t)_{ij}|\sigma_j\le C e^{CE}\sigma_i .
\]
The analogous transposed estimate holds by symmetry. Thus distinct observable scales are weakly coupled. This estimate alone does not imply localization of the entire heat action in the radial variable. The next step makes that distinction precise.



## 4. Replacing the local rows by scalar copies of comparable singular directions

Fix \(C_0\ge1+\sup\|Z_*\|\), uniformly over the packets and components. Write
\[
                        l_i=1+\log(C_0/\sigma_i)
\]
and put \(l_i=\infty\) if \(\sigma_i=0\). Sort finite \(l_i\)'s increasingly. Group them consecutively, making a break exactly when the next value exceeds twice the preceding one. Give the infinite values their own group if present. Denote the group projections by \(P_g\). For a finite group let \(l_g^-,l_g^+\) be its extreme logarithms. Then \(l_g^+\le 2^{d_*} l_g^-\), and across two finite distinct groups every pair of logarithms differs by at least half the larger one. By the bounds of Section 3,
\[
 \begin{split}
        \|q_xP_g\|&\le C\min(1,e^{CE+l_g^+-c|x|}),\\
        \|P_g U_t P_h\|&\le C e^{CE-l_g^-/2}\qquad(g\ne h),\\
        \|P_g U_t z\|&\le C e^{CE-l_g^-}.
 \end{split}                                                       \tag{CP6}
\]
For the last bound use \(U_t Z_*=Z_*R_t\) and the first block of columns. The infinite group is invariant under \(U_t\) and orthogonal to \(z\), so the last two bounds have zero left side there. Retain separately the uniform estimate \(\|U_t\|\le e^{-tE}\).

For each group take scalar weights
\[
             r_{xg}=\|q_xP_g\|_{\rm HS}/\sqrt{\dim P_g H}.
\]
Then \(\sum_x r_{xg}^2=1\) and \(\|q_xP_g\|\le\sqrt{d_*} r_{xg}\). Let \(R_x=\sum_g r_{xg}P_g\). Factor \(q_x=L_x R_x\) with \(\|L_x\|\le C(d_*)\), setting the undefined columns to zero. Replace the original local row by \(R_x\) and the local pair vector by \(u_x=L_x^*d_x\). Equations (CP5) and the normalization give
\[
    \sum_x R_x^*R_x=I,\qquad
    \sum_x R_x^*u_x=z,\qquad \|u_x\|\le C e^{-c|x|}.               \tag{CP7}
\]
Crucially a common scalar on one group restores commutation with its internal heat block. The different groups can be handled by small corrections. Let \(U_t^0=\sum_g P_g U_t P_g\). Since \(R_x U_t^0=U_t^0 R_x\), (CP6) gives
\[
      \|R_x(U_t-U_t^0)\|+\|R_x U_t z\|
                               \le C e^{CE-c' |x|} .              \tag{CP8}
\]
For instance bound \(r_{xg}\|P_g U_t P_h\|\) by
\(C e^{CE-l_g^-/2}\min(1,e^{CE+2^{d_*}l_g^- -c|x|})\).
Use the second argument of the minimum to the power \(2^{-d_*-2}\). The positive logarithm term is thereby absorbed by half the negative exponent. The argument for \(P_g U_t z\) is identical. The infinite group requires no estimate on \(r_{xg}\) because its contributions to (CP8) are zero. Constants are independent of how small any nonzero singular value is.

## 5. The local symmetric repair

Use the connections of Section 2, setting \(R_x=0,\ u_x=0\) on added sites. If multiple original or added sites use the same address, keep them as distinct vertices. In estimates of sums over one component the number of slots at each address is uniformly bounded. Choose \(w_x=\xi e^{-\alpha |x|}\) with small \(\alpha>0\) specified below, and then \(\xi>0\) so small that the sum of \(w_x^2\) on any component including all added sites is below \(1/4\). Write \(a=(1-\sum w_x^2)^{1/2}\). Form the enlarged rows
\[
       V_x=\begin{pmatrix}a R_x\\ w_x I\\0\end{pmatrix},\qquad
       d'_x=\begin{pmatrix}a u_x\\ w_x z\\ w_x I_{\rm pairs}\end{pmatrix},
              \qquad M_x=[V_x,d'_x].
\]
Thus \(V\) is an isometry on the component's space, \(V^*d'=z\), and \(M_x\) has a left inverse of norm at most \(C/w_x\). On original sites \(q_x\) is recovered from the first group by \(L_x/a\). Put \(G_x=V_x U_t[I,z]\). We require a symmetric matrix \(S_t\) with \(S_t M=G\) and norm \(O(e^{-\tau E})\) for fixed \(\tau>0\).

Use an initial on-site symmetric action \(B_x=U_t^0\oplus U_t\oplus0\) and write \(N_x=G_x-B_x M_x\). Directly
\[
                N_x=\begin{pmatrix}
                a R_x(U_t-U_t^0)&a(R_x U_t z-U_t^0 u_x)\\
                    0&0\\0&0
                \end{pmatrix}.
\]
In particular there is no \(w_x\) in this difference. By (CP7)–(CP8),
\[
    \|N_x\|\le C e^{CE-c'|x|},\qquad
    \Big(\sum_x\|N_x\|^2\Big)^{1/2}\le C e^{-tE}.                 \tag{CP9}
\]
The second assertion follows also from the uniform dimension bound and the squared sums of \(R_x,u_x\). Let
\(D_x=M_x^*N_x-N_x^*M_x\).
By the Gram relations \(M^*G=[I,z]^*U_t[I,z]\) is symmetric, so \(\sum_xD_x=0\). The \(D_x\) are independent of the choice of padding up to the common scalar \(a^2\). They have the spatial estimate in (CP9) and \(\sum_x\|D_x\|\le C e^{-tE}\) by Cauchy–Schwarz.

Route their sum-zero skew divergence by Section 2 to obtain antisymmetric edge flows \(F_{xy}\) with skew matrix values. The estimates there, combined by a fixed small geometric-mean power with the small global estimate, give
\[
                \|F_{xy}\|+\|N_x\|\le C e^{-\tau E-\epsilon |x|}
                                                                    \tag{CP10}
\]
for some \(\tau,\epsilon>0\) uniform over all components and preliminary times. In this formula the bound on \(N_x\) also holds at isolated vertices. The choices of \(\epsilon,\tau\) use the lower positive bound on \(t\), the constants of (CP9) and geometry, independently of \(\alpha,\xi\) since \(a\le1\). Choose \(0<\alpha<\epsilon/4\). Let \(J_x\) denote the Moore–Penrose left inverse of \(M_x\). On off-diagonal neighbors add \(\tfrac12 J_x^* F_{xy} J_y\). These entries enjoy symmetry under transpose and reversal and have norm at most \(C e^{-\tau E-(\epsilon-2\alpha)|x|}\). The remaining target \(N'_x\) after this addition has \(M_x^*N'_x\) symmetric and norm \(\|N'_x\|\le C e^{-\tau E}w_x\). Indeed the skew contribution from those off-diagonal entries is exactly the chosen divergence. Use [CT11](cubic_time.md) with \(J_x\) and \(N'_x\) to make the final symmetric on-site correction. The argument there gives norm \(O(e^{-\tau E})\). The edge lengths, multiplicities and degrees are uniformly bounded, so the whole matrix has the same norm bound.

## 6. Reassembly of the packets and the law

Use the direct sum of these component isometries on the original group of high energies by precomposing with the maps \(G^{1/2}\) of Section 3. That is, if \(V^c\) is a component isometry, use \(V^c G_c^{1/2}\) on the input packet. The sum of the corresponding Gram matrices is the identity since the original \(Q\) was isometric. The steps intertwine \(U_t\), since all \(G_c\) commute with it. For the stacked columns of the component \(d'_x\)'s, the compression is \(\sum_c G_c Z=Z\). Under every component step their output is exactly \(V^c U_t G_c^{1/2} Z\) as required. The entire family of original high row entries is recovered on-site using the bounded maps \(L_x/a\) and summation over the uniformly bounded incident packets. Thus the original multiplier is recovered by compressing an on-site bounded symmetric matrix, including across packets.

Take the high cutoff between packets. Choose a union of complete first high packets ending at a shifted energy between \(2R\) and \(2R+2\) as the primary part, by including every packet starting before \(2R\), where \(R\) is the shifted cutoff at the start of the first high packet. Use this part in place of the first shell in CT. This keeps the sine and cosine masks constant on packets, and preserves the factor-two separation needed to estimate active unobserved cross columns. The number of primary directions and their suprema are polynomial in \(R\). The bounded operator lifting the first summand of the secondary target is now obtained from the maps \(L_x/a\) above, divided also by the packet's sine and multiplied by \(\sqrt2\), as in CT13. In detail the first-family isometry has amplitude \(1/\sqrt2\). The original \(Q_x V_0^{-1}\) is its image under the described on-site lift, so conjugating \(\Delta_p(x)\) by that lift gives precisely \(V_0^{-1}A_H^p V_0^{-1}\). On the first family's pair coefficients use \(v^0 d'_x/\sqrt2\) with \(v^0\) the packet sine, and take the two private families of CT unchanged, on individual energy blocks. Every active unobserved low coupling is still placed on the first private copies only. Their fixed-cutoff counting estimates use D3 necessity as before.

The exponential localization of the component columns is uniform. For any fixed finite ball the high packets and their components cease to meet that ball at large \(R\), since the original site incidence is uniformly bounded and the newly routed addresses do not go to radii smaller than a fixed fraction of the minimum component radius minus a constant. Thus grouping cells as in CT gives the required \(o(1)\) conditional bound. Sections 4 of CT and 5 of CE5 give stochasticity, full cutoffs and the words through five on the entire prescribed lattice. Finite active spectra are handled by finite cubature directly. This proves CP. \(\square\)

No interior bound on the smallest eigenvalue of \(G_c\), on a spectral gap inside a packet, or on the condition number of the weighted columns was used. The bounded dimension of each packet entered the estimate \(l_g^+\le2^{d_*}l_g^-\) and the slot count. Thus the argument does not pass immediately to packets of unbounded size.



## 7. Bounded rank per spatial component instead of bounded spectral counts

The packet assumption can be relaxed if one controls a D2 witness rather than the measured spectrum alone. Use any intervals of width at most one separated by gaps \(\ge c e^{-CE}\), with no cardinality restriction. Require in **one** witness that on every spatial component in Section 3 the matrix \(G=Q_c^*Q_c\) have rank at most a uniform \(d_*\). Then the prescribed-time conclusion holds in that witness's placement dimension, still assuming the half-time large-mark law.

Indeed the preliminary selectors \(J\) have uniform propagation and norm bounds \(C e^{CE}\) independently of packet size. Only the derivative bounds for a bump on an interval were used. In (CP3) take \(0\le j\le d_*\) before restricting to a component. The proof that \(G\) commutes with the restricted heat and \(JQ_c=Q_c\) uses no global rank restriction. On the range of \(G\), all of Sections 3–6 now use the fixed rank bound exactly in the same places as before. The incidence of the original spatial components is bounded by the row multiplicity condition. Thus the enlarged stencil, occupancy and all singular-direction estimates remain uniform. This proves the assertion. It applies in particular if arbitrarily many closely spaced levels are never joined by chains of the localized incidences used in the proof.

One can always form packets of the stated width with the exponential separation and no cardinality bound on a smooth compact manifold. Take the connected components in the line of consecutive active levels whose neighboring gaps are less than \(e^{-\lambda}\), using the lower adjacent energy for the exponent. At sufficiently large \(\lambda\) a chain beginning there cannot extend by even one energy unit. Otherwise until its first such crossing it must traverse at least \(e^\lambda\) edges of size at most \(e^{-\lambda}\) in an interval of length two, contradicting the polynomial spectral count. The finitely many remaining levels may be separated individually, with a revised positive gap constant. This observation alone does not imply bounded component rank.
