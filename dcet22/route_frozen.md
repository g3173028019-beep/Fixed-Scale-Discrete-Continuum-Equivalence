# RFQ. The sharp Lorentz comparison in fifteen coordinates

## 1. The result

For the first square four-torus band at one prescribed positive time and arbitrary prescribed positive spacing \(a_0\), a single exact comparison on **all of \(a_0\mathbb Z^{15}\)** can satisfy
\[
                 s_j(M_{Uf}U-UM_f)
                          \le C_f j^{-1/4}/\log(2+j)             \tag{RFQ1}
\]
for every observed \(f\). This is the full singular-value sequence from the reached space to the whole atomic space. The errors thus belong simultaneously to every Lorentz ideal \(S_{4,q}\), \(q>1\). The step is reversible positive semidefinite and stochastic with bounded jumps, has every loop and every lattice nearest-neighbor edge, and gives the entire observed spectral cutoff and action, bounded labels, and every stationary word with nonempty positive integer waits. The same holds for every complete finite cutoff containing the basis phases, and more generally any diagonal positive definite quadratic metric matrix in these angular coordinates.

This strengthens [RL](route_long.md) and [RM](route_mesh.md) at the smallest available upper dimension. The old lower bound on placement for mere compactness is 13. This proof leaves open 13 and 14. The Lorentz index \(q=1\) is excluded independently of placement by the previously used commuting-operator obstruction in [KL-log §8](../dimensions_20261227/kernel_lattice.md). No quantitative lower singular-value estimate for individual indices is asserted here.

The change of construction is to synthesize one angular frequency axis first. Once resolved, that frequency remains fixed on every later mixing layer. Consequently further increments of the corresponding central state coordinate can be evaluated as **exact scalar coefficients**. One must stop updating it by the number of heat applications, not by circuit depth. This keeps the state graph uniformly small at every center even near the change. We then expand the already resolved part of the spatial slot ordering gradually, so it only pays the smaller state diameter during the first synthesis stage.

## 2. Parameters and the modified state graph

Use the wide windows and all parameters of RL except for (RL1), the Fourier placement in (RL3), and the bounds on that placement. An explicit admissible choice is
\[
       d=4,\qquad k=10,\qquad
       a=1.025,\qquad t_1=1.15,\quad t=2.30,\quad
       \gamma=0.901,\qquad A=2.4,\quad\beta=2.5 .
\]
Here \(a\) is the exponent of the **upper frequency radius** of each window, unrelated to \(a_0\). We have \(t<A<\beta<3\) and \(a(\beta-1)<2\). At lower radius \(R\) put
\[
                 L_1=\lfloor R^{t_1}\rfloor,\qquad
                 L=\lfloor R^t\rfloor .
\]
Use the half-heat \(\lambda(p)=\exp(-Q(p))\) with \(Q(p)=\sum c_i p_i^2\) and \(c_i>0\), absorbing the specified half-time into the \(c_i\).

The raw history state is \((b,v,T)\) with integer \(0\le b\le L\) and \(v,T\in\mathbb Z^4\), and a fixed choice of origin offset \(\zeta\) as in RL. The index \(b\) counts **forward** steps only. Origins have \(b=0,v=\zeta,T=0\). Under one forward update with any of the bounded angular shifts \(s'\), including zero, set
\[
   b'=b+1,\qquad v'=v+s',\qquad
   T'_i=T_i+v_i\ (i\ge2),\qquad
   T'_1=T_1+\mathbf1_{\{b<L_1\}}v_1 .                           \tag{RFQ2}
\]
Use all states reached from these origins, including all lengths up to \(L\), with boundedly many copies for offsets and signs. View the reachable states as a finite undirected graph by adjoining the reverse edges. Each letter is invertible between its two levels so both forward and backward degrees are bounded. The finitely many origins may be treated as separate graphs with infinite mutual distances, placing the origin offsets at bounded mutual distance by the procedure below.

For a fixed starting state, a path of length \(r\) has \(\Delta b,\Delta v=O(r)\). In the ordinary central coordinates \(T_i\) its increments have
\[
                       \Delta T_i-v_i^{\rm start}\Delta b=O(r^2)
                                             \qquad(i\ge2).
\]
In the first coordinate put \(c(b)=\min(b,L_1)\). The analogous formula is
\[
              \Delta T_1-v_1^{\rm start}\Delta c=O(r^2).
\]
Indeed each edge has \(|\Delta c|\le1\), and the velocity used in its update differs from the initial velocity by \(O(r)\), also when the path follows the edge backwards. This telescoping estimate would generally fail if a separate function of the solver layer were inserted into (RFQ2). It gives a uniform growth upper bound \(O((1+r)^{13})\) and a uniform bound \(O((1+r)^9)\) for the number of vertices with a given velocity in the ball. Globally \(|T_1|\le C L_1^2,\ |T_i|\le C L^2\) for \(i\ge2\), and therefore the **whole** sector has at most \(C L^7 L_1^2\) vertices of any given velocity.

Use [EF](placement_fibers.md) with label \(v\), \(k=10,\ p_*=9\) as the growth exponent of the individual velocity fibers. It gives a map \(J\) into \(\mathbb Z^{10}\), injective jointly with \(v\), with
\[
  |J(g)|_\infty\le C R^\eta,\quad
   \eta=\frac{7t+2t_1}{10}=1.84,\qquad
             |J(g)-J(h)|_\infty\le C d(g,h)^\gamma .             \tag{RFQ3}
\]
Translate each offset's map so its origin is zero, allowing bounded multiplicity over offsets. This preserves the estimates with a fixed factor and also treats the first adjoint reversals, which join states within one step of some origin to another origin. The map is chosen **once** per window for all depths. Every state used through depth \(l\) satisfies
\[
                     |J(g)|_\infty\le C\min((1+l)^\gamma,R^\eta). \tag{RFQ4}
\]
The first bound holds since its defining history has length at most \(l\).


## 3. Two slot grids sharing ten auxiliary axes

Write \(M\asymp R^a\) for the side of the cyclic frequency cube in KL-log, a power of two. There are \(M^4\) slots. Number the first-axis coordinate \(i\) on a balanced rectangular grid of ten dimensions and side \(O(R^{a/10})\) in grid units. Number the other three coordinates collectively by \(j\) on a balanced rectangular grid of ten dimensions and side \(O(R^{3a/10})\). Each grid has exactly the requisite number of points by distributing binary digits evenly as in RM §3. Write \(z_i,\ y_j\in\mathbb Z^{10}\) for their respective **unit-mesh** addresses starting at zero, and \(N_1\) for one plus the maximal sup norm among the \(z_i\).

On the first \(L_1\) layers perform the first-axis cyclic Fourier synthesis for every \(j\) in parallel. The slot offsets are
\[
                 D_2 y_j+D_1 z_i,\qquad
             D_1=\lceil C_1 R^{t_1\gamma}\rceil,\quad
             D_f=\lceil C_2 R^\eta\rceil,\quad D_2=10 N_1 D_f ,
\]
with large fixed constants. Each synthesis uses the move, pair and return rule of RM §3 within the first grid, using ordinary disjoint unit-grid rotations. By (RFQ4), \(D_1\) can dominate the first-stage state scatter by a factor of ten. Its time cost is at most
\[
              O(R^{t_1\gamma+a/10}\log R)=o(L_1)
\]
because \(1.15\cdot0.901+1.025/10=1.13865<1.15\). Pad the stage by identities. Use the factors in the convention \(F_l=U_l F_{l+1}\), so that **at depth \(L_1\) the remaining matrix \(F_{L_1}\) is the identity on the first frequency variable** tensored with the three remaining syntheses. In particular slots now have a fixed raw \(q_1\). All later \(F_l,U_l\) preserve that coordinate.

Next use identity layers while expanding \(D_1 z_i\) to \(D_f z_i\) in every outer cell. Increase the mesh by \(1/N_1\) per step and round the products with \(z_i\) coordinatewise down to integers, stopping at \(D_f\). This costs at most \(D_fN_1+1\) layers with jumps at most one. At all intermediate times the separation of distinct offsets inside this first grid is at least the current mesh minus one. This dominates ten times the current state scatter. Indeed at elapsed expansion time \(u\le N_1D_f\) the latter is at most
\[
 C(1+L_1+u)^\gamma
       \le C'(1+L_1)^\gamma(1+u/L_1),
\]
whereas the current mesh is \(D_1+u/N_1\). Here \(N_1 D_1=o(L_1)\), so after fixing a large enough \(C_1\) both the constant and the linear coefficient dominate those of the indicated upper bound for all large \(R\). After reaching the final mesh use (RFQ3) and the choice of \(C_2\). All first-grid boxes including scatter stay within \(D_2/5\) of their outer centers.

Finally perform the remaining three-coordinate transform by the matching algorithm on the outer \(y_j\)-grid at mesh \(D_2\). A moving slot in that algorithm is now the entire \(i\)-block with fixed internal addresses \(D_f z_i\). The matched rotations join corresponding \(i\)'s, so the first raw frequency really stays fixed at every remaining layer. At a meeting two complete blocks occupy the same position. Distinct disjoint matched edges remain separated by at least \(D_2\) between their swept block centers, as in RM. At a fixed physical position, only two blocks at most are possible, and within one block at most one \(i\). During the earlier first stage the roles were reversed. Thus after adding the state offset the uniform multiplicity bound persists.

The second-stage cost, the total size of the auxiliary position boxes and the separation required between their placements are all bounded by
\[
                   C R^{\eta+4a/10}\log R=o(L),
                   \qquad \eta+4a/10=2.25<2.30 .
\]
The expansion cost is also \(o(L)\). Use identity padding at the end and the coordinates of (RM4), including \(s_0(R)=\lceil20\sqrt d\,R^a\rceil\) and disjoint offsets for different scales. Each scale has only one wide window. The coordinate norm is \(O(R^A)\). At the terminal height the auxiliary position \(z\) still determines the single raw frequency \(q\), regardless of state velocity. Thus the terminal decoding and the paths (RM5)–(RM7) apply without change.

## 4. Why the frozen state is an exact packet

For a history \(w\) of \(b\) forward updates write \(v_i\) for its successive velocities before each update. The actual total heat exponent at raw frequency \(q\) is
\[
 \begin{split}
 D_w(q)&=\sum_{i=0}^{b-1}Q(q+v_i)
      = b Q(q)+2\sum_{j=1}^4 c_j q_j T_j + C_w(q_1),\\
 C_w(q_1)&=\sum_{i=0}^{b-1} Q(v_i)
                  + 2c_1 q_1\sum_{i=L_1}^{b-1}(v_i)_1 .
 \end{split}                                                       \tag{RFQ5}
\]
This \(C_w\) is independent of the unresolved coordinates \(q_2,q_3,q_4\). When \(b\le L_1\) it is independent even of \(q_1\). The cost \(D_w\) obeys (RL6) by the actual velocity walk, including all walks crossing the low-frequency sector. Choose \(d_R(b)\) exactly as in RL. With the present \(b\) fixed by the state, take
\[
                   B_g(q_1)=\max_{w:\,w\to g}
                                      (d_R(b)-C_w(q_1)).
\]
This is the same at every depth at which the state occurs. Define raw rows by
\[
  (H_g u)_q=w_\omega(q+\zeta)
       \exp\!\left[-bQ(q)-2\sum_{j=1}^4 c_j q_j T_j+B_g(q_1)\right]
                \mathbf1_{\{\|q+v\|_\infty>H_*\}}\,u_{q+v}.       \tag{RFQ6}
\]
The bound (RL6) applies after taking the maximum, so all positive-history rows have the required exponential suppression, even when \(B_g(q_1)\) is large. At the origin the ordinary guarded profile is unchanged.

The ratio to the formal successor in the direct update is
\[
 \exp\!\left[B_g(q_1)-Q(v)
          -\mathbf1_{\{b\ge L_1\}}\,2c_1q_1 v_1
          -B_{g'}(q_1)\right]\ \le\ e^{-\rho_R} .                \tag{RFQ7}
\]
This follows by appending the step to the maximizing path. At degree zero it includes the additional \(e^{-c_0R^2}\) as in RL. Every occurrence of the indicator one in (RFQ7) is at depth \(l\ge b\ge L_1\), hence the ratio is constant on each block of the slot matrices \(F_l,U_l\). The direct transfer is therefore exactly scalar on each such block under the required sign-copy resolution. More generally any copies involving the fixed state itself have ratio one. For \(l<L_1\) every coefficient is independent of \(q_1\), so it commutes with the mixing of that coordinate too.


## 5. Transfer through the cutoff and the final law

Use the orthogonal signed-copy inverse of RL §3. Each edge block, after stripping the slot unitary, is a matrix in the bounded sign-copy space whose entries are scalars before layer \(L_1\) and diagonal functions of \(q_1\) thereafter. The adjoint at the crossing of the two stages has the same property because the last first-stage coefficient is still independent of \(q_1\). On all subsequent layers the diagonal functions commute with every slot operation. Thus (RL9) holds separately on each first-frequency subblock. In particular
\[
                      \|X_l(g,h)\|\le C R^C(1+L)e^{-\rho_R}
\]
and each edge with a degree-zero endpoint has the stronger \(O(e^{-cR^2})\) bound. The finite number of incident states at a given row is unchanged, since the forward and reverse equations in (RFQ2) are uniquely determined for each fixed letter. The first cyclic adjoint uses only the original offsets at the principal root. The masks in (RFQ6) yield the same crossing residuals as in (RL13), with their full cubic suppression. Each discrepancy at a fixed shell frequency still arises on a **single raw slot** before synthesis, irrespective of the values of the diagonal coefficients in (RFQ7). Returning to the same state at the next layer in (RL14) has ratio one. Consequently the exact shell charge transport of RL §5 applies, including at the point where the mixing of \(q_1\) stops.

The raw Gram identity follows slotwise from \(F_l^* F_l=I\) regardless of the dependence of the normalized raw coefficients on \(q_1\). The polynomial counts and all the high-shell incidence bounds used in the budget estimates of RL hold since \(|v|\le C L\), the number of states per scale is polynomial, and \(L=R^t+O(1)\) for \(t<3\). Choose the same large polynomial amplitude exponent and final large auxiliary cutoff as there. The clipping and plateau choices (RL11)–(RL12) are valid by \(t<A<\beta<3\), \(a(\beta-1)<2\). The terminal coordinates and the potential bounds of Section 3, together with (RFQ5)–(RFQ7), give (RL10) and (RL15)–(RL17). These were the only analytic inputs to the infinite Hermitian completion. It gives the exact high equations with all required high couplings superpolynomially small in the auxiliary threshold. The stationary law stays geometric, as in RL, even though its high-channel replication factors have a plateau. The verified low bracket, nonchanging constants in the required spatial jump caps, and polynomial conditional counts give the positive half-step. Squaring and duplicating the bounded number of outcomes per location give the required full lattice.

Finally the Fourier profile is exactly the wide profile of RM §2. The phase commutator and residual Gram calculation of RM §6 on inputs above frequency radius \(N\) has norm \(O_H(1/(N\log N))\). Removing \(O(N^4)\) directions in the compact approximation proves (RFQ1). The proof leaves all prescribed positive-gap words and cutoff actions exact. \(\square\)

## 6. Other single quadratic heat forms

The diagonal assumption in the preceding derivation can be weakened for a single positive definite real symmetric matrix \(A\). One must freeze a central scalar multiplying a known \(q\)-coordinate. For \(Q(q)=q^\top A q\) the term replacing \(2c_1q_1v_1\) is \(2q^\top A e_1\,v_1\), which might involve unresolved coordinates. If there exists a nonzero primitive integral vector \(w\) such that \(Aw\) is proportional to an integral vector \(b\), then freeze the component along \(w\), and use \(b\cdot q\) as the first raw Fourier coordinate. Indeed complete the primitive \(w\) to a unimodular integral basis of the central lattice, and independently take the primitive multiple of \(b\) as the first row of a unimodular coordinate matrix on frequencies. In this basis update each central coordinate by the corresponding integral coordinate of \(v\), and freeze only the first as in (RFQ2). Its factor is constant on a first-frequency slice as required. The coordinate changes increase displacement and ellipticity constants by fixed factors, preserve compactness estimates and leave the pointwise phase law unchanged after the dual angular change. Thus (RFQ1) applies also in this case, in particular for every rational positive definite cometric up to scaling. For a general real matrix there need not be such a vector, and this argument alone does not extend the conclusion to that case.
