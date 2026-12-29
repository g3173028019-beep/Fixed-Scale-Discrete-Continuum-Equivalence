# AP5. Finite-cluster transport and an interaction-local test

**Verdict.** The proof of [CP](cubic_packet.md) works. The stated spectral packets need no internal gap bound. For literal retention of the original lattice positions in CP §2 use the unfolded annulus proof below. The folded proof in CP suffices directly for its application because only retention of the original slots and their equality at each original address is used there. The prescribed finite-time conclusion still requires the large-mark law at the half-times as in [CT](cubic_time.md), with its scalar exception. Section 5 weakens the packet hypothesis to a bound on the active dimension of each spatial component, with separation needed only for different packets that interact in one cell. It also replaces the packet-selector step by a row calculation.

## 1. Routing all shells with unchanged original positions

We verify (CP2) in its stated stronger version, retaining the original addresses. Let \(L\ge1\) be the fixed integral bound on sup jumps. The collection of connected sets has uniformly bounded incidence on the integer lattice. Use dyadic \(R\ge4L\). A path between two points in the radius-\(R\) ball may go outside it. Each exit and return pair has its adjacent inner endpoints in the shell \(R-L\le|x|\le R\). For \(n=1\) the excursion stays on one side, since a jump from one exterior ray to the other has length greater than \(L\). In that case connect each set's inner ports on the same side by bounded jumps in the shell itself, without cyclic connections between opposite sides. This proves the assertion in dimension one.

For \(n\ge2\) assign every inner port to one face of the cube of radius \(R\) by picking a coordinate of maximal absolute value and moving it to the exterior boundary value of the same sign, at distance at most \(L\). Treat boundary coordinates incident to several faces as distinct ports when desired. Each face now has a grid of \((2R+1)^{n-1}\) addresses with a uniform bound on port multiplicity, including all sets. Pad with unused slots to a common multiplicity. For each set prescribe a cycle through its boundary ports and leave the unused slots fixed.

A permutation of the slots on this entire boundary can be routed in \(O_n(R)\) parallel layers of bounded displacements, with the constant also depending on the multiplicity bound. Indeed on any two adjacent faces, unfold the faces into a rectangle with the shared facet duplicated into two adjacent rows. Shared geometric positions still use distinct slots. The unfolding has the property that adjacent rectangle sites are at sup distance at most one on the actual boundary. Use the box sorting argument in CP §2 with the multiplicity regarded as one bounded side. To recall the induction, for a rectangular product of a line and a transverse box, the starting and destination transverse addresses define a regular bipartite multigraph of degree the length of the line. Color its edges with that many colors by repeatedly removing perfect matchings. Permute on each line to its colors, route each color separately on the transverse box, then permute on the destination lines. A line uses alternating adjacent compare-exchanges in at most twice its length. For binary inputs each ordered zero starts its final leftward run at most two ticks later than its predecessor unless already finished, and has at most the line length minus its order in leftward moves. Taking all thresholds gives the general sorting assertion. The same induction handles bounded extra sides.

There are only \(2n\) faces, and their adjacency graph is connected. To see why a bounded number of two-face operations suffices, encode an item by its initial and final faces in a second bipartite multigraph, now of degree the common number of slots on a face. Edge-color with that many colors. A first in-face permutation puts each item in its color slot. At each color the destination faces form a permutation of the fixed set of faces. Each such permutation is a product of transpositions of adjacent faces, since the adjacency graph is connected. Choose one word for each of the finitely many permutations. For each permutation in turn perform its word only at colors requesting that permutation, doing nothing on all other colors. Each letter is an allowed two-face permutation. A last in-face permutation places the items at their final slots.

For layer \(t=0,\ldots,T\), \(T=O_n(R)\), place the boundary address \(y\) at the coordinatewise nearest integer to
\[
                            (1+t/R)y .
\]
This has sup radius exactly \(R+t\). At each layer the multiplicity stays bounded, since a rounding fiber on an expanded integer grid has bounded size even including the face copies. A move of bounded size on the unexpanded boundary changes the expanded address by a bounded amount, including the radial change in one tick. Each requested pair is thus routed from its initial port to the expanded endpoint. Use a separate copy of each destination's radial path to return to its original port. Each intermediate vertex belongs only to its assigned route, retaining distinct identities even at coincident addresses. Only boundedly many layers over all dyadic radii meet a fixed address, since each shell uses radii in \([R-L,C R]\). The extra degree per port is bounded by the same argument. No original position or edge was changed.

Now reconnect each outer excursion through the cycle at its scale. For arbitrary \(r\) take the first chosen dyadic radius at least \(r\). Paths between original points of radius \(\le r\) stay in a ball of radius \(C'(1+r)\) in the enlarged system. Added positions have radius at least the corresponding shell radius, which is at least the minimum component radius. This proves the geometric lemma including its minimum-radius assertion.

### The divergence estimate

For each component choose an original vertex of minimal radius. Connect each original source to it by the preceding path bound. Added sources can first follow their own route back to an original endpoint at controlled radius. Delete loops so that a source contributes at most once to any single unoriented edge. Sending its matrix charge toward the minimum vertex gives the prescribed divergence there as well by the zero-sum property. An edge at maximum endpoint radius \(T\) receives contributions only from sources of radius at least \(cT-C\). Bounded occupancy and the exponential pointwise envelope give a bound \(C'e^{C'E-c'T}\) by summing the lattice tail. The total absolute charge is simultaneously an upper bound on each edge. This argument uses only linear operations on the matrices and therefore preserves skew symmetry of their values.


## 2. Packet projection and the component Gram matrix

For a packet with lowest energy \(E\), its heat multipliers at the fixed witness time \(s\) are in \([e^{-s(E+1)},e^{-sE}]\). The neighboring packet gaps give separation from exterior multipliers by at least \(c'e^{-C'E}\) using the actual largest and smallest energies of this packet. The containing interval of length one need not itself be free of other packets. To construct the smooth selector take the smallest interval containing the **actual** packet multipliers, extending slightly into each adjacent gap and away from zero. On it the factor \(u^{-2}\) and all its required fixed-order derivatives have bounds \(C e^{CE}\). The smooth cutoff can have derivative bounds of this same form. Thus D2 interpolation sandwiched by \(S\) gives a symmetric selector \(J\) with \(JQ=Q\) on this packet and \(Jd=QZ\), of uniformly bounded propagation and norm \(O(e^{CE})\). Following by \(j\) applications of \(S\) for the fixed finite range of \(j\) proves CP3.

In the packet domain consider the components of cells supporting its rows, before any folding or routing. Cells in different components have distance greater than twice the common propagation cap. As a result the images under \(S\) or \(J\) of columns restricted to different components have disjoint possible supports. Since \(SQ=QT\) and \(JQ=Q\) on the packet, one has, with zero extensions,
\[
                  S Q_c=Q_c T,\qquad J Q_c=Q_c .
\]
The equalities hold also at sites with zero original row, since at most one component could have contributed there. It follows that
\[
            G_cT=T G_c,\quad Q_c^*d=Q_c^*Jd=G_c Z,\qquad
                       \sum_c G_c=I,\qquad G_c=Q_c^*Q_c .
\]
The sums converge absolutely in finite-dimensional matrix norm by the trace bound. On the range of \(G_c\), \(q=Q_cG_c^{-1/2}\) is isometric. Its paired matrix is \(z=G_c^{1/2}Z\), and \(q^*d=z\). In particular \(q_xT^jz=Q_xT^jZ\) since \(G_c\) commutes with \(T\) and the original rows vanish on its kernel. There is no uniform estimate on \(G_c^{-1/2}\), and none is needed.

## 3. Singular directions and the correction estimate

Let the dimension of the normalized component space be at most \(D\). For the original hypothesis one takes \(D=bm^2\). Write \(Z_*=[z,Tz,\ldots,T^{D-1}z]\). In an eigenbasis of \(Z_*Z_*^*\) with singular values \(\sigma_i\), the Hilbert–Schmidt norm squared of \(q_x Z_*\) is \(\sum_i\sigma_i^2\|q_x e_i\|^2\). This proves CP4 with uniform constants from the \(D\) column groups. For each preliminary time \(t\), interpolation of \(u^{t/s+j}\), \(0\le j<D\), on the distinct component multipliers uses derivatives through \(D-1\) bounded by \(C e^{CE}\) on their containing interval. Newton divided differences and conversion to ordinary coefficients give a matrix \(R_t\) of norm \(O(e^{CE})\) satisfying \(U_t Z_*=Z_*R_t\) for the component heat \(U_t\). The same statement is valid for repeated levels, which count only once in interpolation. Orthogonality of the rows of \(Z_*\) gives
\[
           \sum_j |(U_t)_{ij}|^2\sigma_j^2
                      \le C e^{CE}\sigma_i^2 .
\]
Symmetry gives the reverse estimate with \(i,j\) exchanged. The zero singular subspace is invariant. In this specific reached pair construction even that subspace can be omitted, since the columns at each energy span its reached space, \(G_c^{1/2}\) commutes with spectral projections, and the powers through \(D-1\) separate the at most \(D\) component levels. The proof allowing zero singular values is valid as well.

For finite logarithmic sizes \(l_i=1+\log(C_0/\sigma_i)\), cuts at ratios exceeding two give \(l_g^+\le2^D l_g^-\). For two different groups \(g,h\), \(|l_i-l_j|\ge \max(l_i,l_j)/2\) for \(i\in g,j\in h\). Thus the symmetric estimate controls off-group heat by \(C e^{CE-l_g^-/2}\) and gives the equally useful bound with \(h\) instead of \(g\). The scalar weight
\[
       r_{xg}^2=\operatorname{tr}(P_g q_x^*q_x P_g)/\dim(P_g H)
\]
sums to one over \(x\). For a positive weight, dividing the \(g\)-columns by this weight's square root in the displayed trace formula, namely by \(r_{xg}\), gives a matrix of operator norm \(\le\sqrt{\dim(P_g H)}\). Zero columns are set to zero. Summing over groups gives the factorization \(q_x=L_x R_x\) with \(\|L_x\|\le\sqrt D\). Hence \(u_x=L_x^*d_x\) has the required uniform exponential bound, and \(\sum R_x^*u_x=z\). The change of scalar weights does not assert that the local row Gram is unchanged. Its sum over all sites in the component is exactly the identity, which is the necessary fact.

For clarity the key spatial interpolation estimate is
\[
 \begin{split}
 r_{xg}\|P_g U_tP_h\|
    &\le C e^{CE-l_g^-/2}
               \min\{1,e^{CE+2^D l_g^- -c|x|}\}\\
    &\le C' e^{C'E-\eta |x|}e^{-l_g^-/4}, \qquad g\ne h ,
 \end{split}
\]
where \(\eta=c\,2^{-D-2}\). The same argument works with \(P_gU_tz\) and the stronger negative logarithmic term. Since \(R_x\) is scalar within every group, the commuting part cancels at the first row group and the second row group cancels identically against its full on-site heat. The error \(N_x\) of CP therefore has both an exponential envelope \(C e^{CE-\eta' |x|}\) and a square-sum norm \(O(e^{-tE})\). The latter uses \(\sum_x\|R_x\|_{\rm HS}^2\le D\) and the square summability of \(u_x\). It does not require a summable tail on an unobservable group. The constants do not depend on the padding parameters.

The left inverse at each vertex comes from the same triangular minor as [AT5 §2](audit_ct.md). The skew discrepancy \(D_x\) has sum zero because \(M^*G=[I,z]^* U_t[I,z]\) is symmetric and the background block is symmetric. Here \(G\) denotes the target, distinct from the component Gram \(G_c\). In \(M_x^*N_x\) only the first row group contributes. This removes any dependence of the envelope constants on the choice of the small padding exponent. By Section 1, the current and the local error are bounded by both \(C e^{-t_*E}\) and \(C e^{CE-c|x|}\), with \(t_*\) the smallest preliminary time. Raising the second bound to a power \(0<\theta<t_* /(2(C+t_*))\) and the first to \(1-\theta\) gives the advertised \(C e^{-\tau E-\epsilon|x|}\), with \(\tau\ge t_*/2\) and \(\epsilon>0\). Take the padding exponent strictly below \(\epsilon/4\). The two inverses on an edge cost at most \(C e^{2\alpha|x|}\) since displacement is bounded. The remaining on-site target divided by its own padding is \(O(e^{-\tau E})\). The orthogonal projection identity for the Moore–Penrose left inverse in CT11 pays for just one inverse in that on-site estimate. This checks CP9–10 including the independence needed for the order of parameter choices.


## 4. Returning to the smooth word problem

Write \(V^c\) for the repaired component isometry and \(J=\bigoplus_c V^c G_c^{1/2}\) on the original packet. Then \(J^*J=I\) and \(J\) intertwines all preliminary times. If \(d'\) is the stack of the repaired columns, then
\[
             J^*d'=Z,\qquad S'_t d'=J e^{-tL}Z ,
\]
since the component outputs are \(V^c U_t z\) and \(z=G_c^{1/2}Z\). These are exactly the two equations needed for the **observed-pair** outer multiplication. Pointwise equality of the columns with \(JZ\) is not needed. The original row \(Q_x\) is recovered from the first row group of the repaired model via \(L_x/a\) after component precomposition, since \(q_xG_c^{1/2}=Q_x\). All original occurrences at a given address are thereby available in one common cell. The first secondary family there has amplitude \(1/\sqrt2\). The lift to the old matrix uses \(\sqrt2/v^0\) times the indicated row recovery, with \(v^0\) the common packet sine. These factors are uniformly bounded. Conjugating the old on-site tuple by this lift gives a uniformly bounded real symmetric tuple compressing to \(V_0^{-1}A_H^p V_0^{-1}\). The private terms have the two remaining Gram weights \(1/4\), with the second private copy supplying the primary residual. The active unobserved low columns need only their compression through the first private copy, exactly as in [AC5](audit_early.md).

One minor endpoint convention is worth recording. The active levels may have long gaps even above \(2R\). In that case the last primary **energy** need not lie between \(2R\) and \(2R+2\) in shifted coordinates. Use every whole packet whose first shifted energy is below \(2R\) and the threshold defining their union. Every included energy is then below \(2R+1\), and every excluded high energy is at least \(2R\), which are the only bounds used. If the next packet is far away, a real threshold in the gap can be used. The low cutoff \(R\) can be located at the start of the first high packet, or arbitrarily close on its lower side while using the strict low convention. Auxiliary low cutoffs must avoid cutting measured eigenspaces. The smooth inactive low directions remain included for heat positivity. The number of primary directions stays polynomial by the ambient spectral count.

The geometric lemma retains bounded incidence after repair. New vertices do not appear near the origin for arbitrarily high packet tails, since every added path starts on an occupied shell and stays at comparable radius. The normalized pair entries are bounded by \(C e^{-c|x|}\) before fixed grouping by the original \(u_x\) bound and the padding. Group and fold away from the mean root as in [AT5 §3](audit_ct.md), keeping distinct slots at coincident addresses. Each original cell edge then changes the final cell index by at most one in sup distance and the inverse square-root mean mass absorbs at most half the exponential. The resulting **total** normalized observed coefficients per cell tend uniformly to zero as the high cutoff increases. The unobserved private estimates use only the late-witness consequence of D3 on each fixed row and the ordinary smooth off-shell estimate. The entry contribution of the repaired first family uses the bounded count per cell pair and the exponentially small operator norm, while the private families use the diagonal trace. The inverse-polynomial density margin, conditional annihilations, support floor after fixing the auxiliary cutoff, and half-time squaring follow as in AT5. This proves CP in the same spatial dimension.

## 5. Only the dimensions inside spatial components need to be bounded

An improvement is possible because the original spatial rows can split a large packet into many independent components. Use a fixed D2 witness with its cell decomposition, signed step \(S\) at time \(s\), \(l\) slots and row energy bound \(K\). For each proposed packet \(J\) form components of the support of \(Q_J\) by joining cells within twice the propagation radius of \(S\), with this radius increased to at least one. Call two distinct active energies interacting if \(Q_{x\lambda}^*Q_{x\mu}\ne0\) at some cell.

**Theorem AP5.** Suppose the active energies are partitioned into consecutive finite packets of diameter at most one, with no common cardinality bound required. Assume:

1. The component ranks \(\operatorname{rank}(Q_c^*Q_c)\) are uniformly bounded.
2. For interacting energies in different packets one has
\[
                 \min(1,|\lambda-\mu|)
                        \ge c e^{-C\min(\lambda,\mu)}.            \tag{AP5.1}
\]

Then this witness gives the prescribed-time sufficiency of CP under the same mark hypothesis. It is enough to impose the two assumptions for one minimizing signed witness to get the truncated minimum formula. In particular, there is no need to control gaps of two noninteracting energies from distinct packets. In this version no spatial packet projector is needed and the components can use just the propagation cap of the witness.

**Proof.** The equality \(SQ_c=Q_cT\) follows componentwise exactly as in Section 2, with \(T=e^{-sL}\) restricted to the packet. In particular \(G_c=Q_c^*Q_c\) commutes with \(T\). The direct identity replacing the selector is
\[
            TQ_c^* d= Q_c^*S d
               = Q_c^* Q_{\rm full} T_{\rm full} Z_{\rm full}
               = G_c T Z .
\]
For the third equality, \(Q_c^*Q_{\rm full}T_{\rm full}=T Q_c^*Q_{\rm full}\) by the two intertwinings and symmetry of \(S\). Since distinct packets have disjoint sets of eigenvalues, \(Q_c^*Q_{\rm full}\) vanishes on the other packets. On its own packet it equals \(G_c\). Injectivity of \(T\) now gives \(Q_c^*d=G_c Z\). Thus the normalized \(q,z\) have all the Gram and compression identities of Section 2 here, with no conditioning cost.


It remains to show CP3. A projection onto the whole packet row range need not separate every retained external multiplier from every retained internal multiplier. Instead separate the numerical multipliers into local clusters. Write \(\tau_\mu=e^{-s\mu}\), and put
\[
         v_{\mu}=Q_{x\mu}Z_\mu,\qquad
         Y=\sum_{\mu\in J}\tau_\mu^j v_\mu,\qquad 0\le j\le D ,
\]
where \(D\) is the uniform component rank bound and only energies occupied at \(x\) contribute. These are matrices on the fixed pair columns. The vectors \(v_\mu\) have uniform norm. The size of an energy subspace or norm of an inverse block must not enter the estimate.

There are at most \(N=lK\) distinct multipliers at \(x\). The heat gap between interacting internal and external levels is bounded below by \(c_1 e^{-C_1 E}\), where \(E\) is the packet's lowest energy, by (AP5.1), the unit diameter and the exponential formula for the heat difference. Also every packet multiplier is at least \(e^{-s(E+1)}\) from zero. Choose \(\eta=c_2e^{-C_2E}>0\) so small that
\[
           (N+1)\eta < \min\{c_1 e^{-C_1E}, e^{-s(E+1)}\}
\]
for all \(E\). Sort the occupied multipliers together with zero and cluster them by joining consecutive numbers whose distance is at most \(\eta\). Each cluster meeting this packet excludes zero. Within any such cluster, **every internal row range is orthogonal to every external row range**, by its diameter at most \(N\eta\) and (AP5.1). No assertion about orthogonality within the packet or within its complement is made.

Fix a numerical cluster \(C\) meeting \(J\). On \([0,1]\) select the scalar function equal to \(t^j\) on the interval from its smallest to its largest multiplier and zero off its \(\eta/2\)-enlargement, using smooth cutoffs at both ends. It has derivative norms through \(N\) bounded by \(C_D(1+\eta^{-N})\), and its value at zero is zero. Interpolate on the at most \(N+1\) distinct values including zero. Newton divided differences give a polynomial of degree at most \(N\), with zero constant term and coefficient absolute sum \(O(e^{C'E})\) independently of intra-cluster gaps. Since \((S^k d)_x\) is exponentially localized for \(1\le k\le N\) with fixed constants, the full cluster sum satisfies
\[
         \left\|\sum_{\mu:\tau_\mu\in C}\tau_\mu^j v_\mu\right\|
                             \le C e^{C'E-c|x|}.
\]
By the orthogonality just proved, projecting onto the span of the internal row ranges **within this cluster** removes all external entries and retains the internal ones, with no norm cost. Summing the resulting bounds over at most \(N\) clusters proves CP3 for \(Y\) itself. Neither the global packet size nor an internal spectral gap enters.

Now restrict all heat and column calculations to \(\operatorname{ran}G_c\). Every dimension estimate in Sections 2–4 of this audit uses only \(D\), the rank bound of these component spaces. In particular the interpolation degree for the component heat is at most \(D-1\), the singular grouping uses at most \(D\) finite directions and the padding sizes are uniformly bounded. The number of component incidences at an original site is bounded by \(lK\), since each incident packet contributes at least one occupied energy there. Reassembly is valid even if the total number of energies in one packet is arbitrarily large. Its trace is the sum of the component Gram traces, and this is finite separately on each packet. After recombination the active primary correction and both private families are allocated on the original energy spaces, whose total truncated dimensions are bounded by Weyl counting. No new factor from the number of components is needed there. This completes AP5. \(\square\)
