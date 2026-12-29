# Arbitrarily delayed spatial obstructions

## 1. A finite-input principle

Fix a complete finite band \(V\) on a closed connected smooth probability-volume manifold and a fixed heat step \(K=e^{-\tau L}\). Define
\[
       \mathcal R_0=\mathbb R1,\qquad
       \mathcal R_j=\overline{\operatorname{span}}
               \{K^a(fv): f\in V,\ v\in\mathcal R_{j-1},\ a\ge1\}.
\]
These increasing spaces reduce \(K\) and all its energy projections. Indeed the positive powers of each product span all its energy components densely by the spectral theorem and polynomial approximation away from zero. They include the unpropagated product as well. Thus the spaces are independent of the chosen positive step and can equivalently be defined by spectral closure under \(L\).

Suppose for some \(j\ge2\) that \(\mathcal R_{j-1}\) is finite dimensional and \(\mathcal R_j\) infinite dimensional. Suppose an isometric involution negates every nonconstant band letter. Then the following assertions hold.

* All required positive-gap words through order \(2j-1\) have a single finite comparison by [Theorem B](../reconstruction_20261226/time_moments.md). For positive-only waits the same finite-stage criterion follows by spectral closure and injectivity. At order \(2j\) no finite comparison is possible by the measured Gram rank of the length-\(j\) propagated halves.
* Through \(2j+1\) a single full line with bounded jumps suffices for every given spacing. Indeed the compression of each nonconstant multiplier to \(\mathcal R_j\) has finite rank. The only potentially infinite part of this space has the parity of a product of \(j\) nonconstant letters, and multiplication exchanges parities. The other parity is contained in \(\mathcal R_{j-1}\). Apply [LF](five_line_positive.md) on \(\mathcal R_j\) with the following explicit change. Start the finite low spectral part above the entire \(\mathcal R_{j-1}\). The initial subspace \(W\) in LF contains every high projection of \(f v\) for \(f\in V,\ v\in\mathcal R_{j-1}\), so its Krylov construction remains exhaustive. Equations (L3)–(L4) there prescribe the high projection for multiplication by an observed letter of **every** pair-space low input in that proof, now every low input from \(\mathcal R_j\). For \(v\in\mathcal R_{j-1}\) the full product belongs to \(\mathcal R_j\), so no low coefficient or high component is lost. Consequently \(P M_{Uf}Uv=UK(fv)\) on \(\mathcal R_{j-1}\), and \(U^*M_{Uf}U=\Pi_{\mathcal R_j}M_f|_{\mathcal R_j}\). Iterating on the outer halves and using the compression for the middle factor proves both orders.
* At \(2j+2\) agreement would give a single isometry \(U\) on \(\mathcal R_{j+1}\) with \(PU=UK\) and
\[
                   P M_{Uf}Uv=UK(fv)\quad(v\in\mathcal R_j).
                                                               \tag{D1}
\]
This follows by pairing all propagated halves through length \(j+1\), each time adding the free positive waits. In particular \(U^* M_{Uf}Uv=fv\) on \(\mathcal R_j\), by heat injectivity.

Here is a sufficient obstruction for the last case. For every fixed \(l\) suppose there exist a band letter \(f\) and \(l\) fixed finite spectral vectors \(v_i\in\mathcal R_j\), each obtained by finite spectral projections from a fixed smooth product in \(V\mathcal R_{j-1}\), such that on arbitrarily large scales \(N\), \(\lfloor N^\alpha\rfloor\) disjoint energy windows in \([N^2,2N^2]\) separated by at least \(N^{2-2\alpha}\) satisfy
\[
      \inf_{\sum_i c_i^2=1}
             \left\|\mathbf1_I(L)\sum_i c_i f v_i\right\|_2
                                    >e^{-(\log N)^2}             \tag{D2}
\]
on each window, where \(0<\alpha<1/4\). Then no separated line with bounded jumps realizes order \(2j+2\) with bounded band letters and the complete cutoff.

To see this, every \(\mathcal R_{j-1}\) input is an actual finite combination of propagated halves, by finite dimensionality. The positive translates of its product with one observed letter are thus represented by bounded functions in the competitor. The polynomial extraction in (A2) of [LA](five_line_analytic.md) gives exponentially small spatial tails of each \(Uv_i\). A finite collection of energy lines can be extracted separately and added, allowing arbitrary multiplicities. For a line of separation \(a\) and jump cap \(J\), take \(l>2(1+\lfloor J/a\rfloor)\). On truncating to radius \(RJ\) with \(R=\lceil(\log N)^3\rceil\), (D1) gives exponentially accurate representations of the \(fv_i\) by projections of vectors supported on this interval. By the Schur argument of LA their joint coefficient columns at multiplier \(t\) lie, up to these truncation errors, in the range of a polynomial matrix of degree \(O(R)\) with fewer than \(l\) columns except at \(O(R)\) multipliers. The dominant exterior monomial argument of LA gives, on each of all but \(O(R)\) windows, a nearly perpendicular direction common to its frequencies but allowed to vary between windows, with projection error \(O(e^{-N})\), using their log-multiplier separation. Summing squared coefficients on any one surviving window contradicts (D2). This argument applies to each individual positive step since the spaces and the windows in energy coordinates do not depend on it.

We next supply concrete smooth examples. For any \(j\ge2\) the spatial obstruction can first occur at \(2j+2\) in a suitably chosen smooth dimension. In dimension four we also give an independent example with \(j=3\). The explicit minimum at that first obstructed order in the general delayed family is not needed for the distinction between a line and higher dimension.

## 2. An oscillatory test for a free coefficient

The examples use a free real profile \(b(t)\) multiplying a mixed derivative \(-B_1 B_2\), where \(B_1,B_2\) are commuting smooth divergence-free vector fields annihilating \(t\). There is also a spectator circle with angle \(\psi\), on which volume is balanced by a positive coefficient of \(-\partial_\psi^2\). All reached functions are independent of \(\psi\). On them the operator is
\[
                     L_b=L_0-b(t) B_1B_2 .                    \tag{D3}
\]
The probability volume does not change with \(b\), and the cometric on the other coordinates is uniformly positive for small profiles. Use a small open set of smooth profiles on a circle, or the open ball in a closed Fréchet subspace supported on a fixed interior interval of regular \(t\) values. Here smallness restricts the supremum only. The underlying metric and all coefficients depend smoothly on the profile value. In particular the first-order coefficients of the Laplacian involve \(b\) without any derivative of \(b\), also on the spectator variable, since the compensating coefficient is independent of \(\psi\).

Suppose \(B_1 f=0\) for a fixed observed eigenfunction \(f\), \(B_2 f\) is nonzero on a dense open set of the perturbation region, and that on a dense set of profiles there is a fixed smooth product \(u\in V\mathcal R_{j-1}\) with
\[
                    \{B_1 L_b^n u:n\ge0\}
                           \text{ of infinite rank on that region}.      \tag{D4}
\]
Here \(u\) is available for every profile of the family. For complex \(u\) it suffices to use its real or imaginary part with infinite rank. Require the stated observed band, parity and \(\dim\mathcal R_{j-1}<\infty\) throughout the family. Infinitude of \(\mathcal R_j\) is needed only at the selected profiles and follows there from (D4) and the spectral projection argument.

Then (D2) holds residually in this family. Indeed \(L_b^n u\) is the smooth limit of finite spectral sums of \(u\). For every \(l\), (D4) permits selection of \(l\) vectors \(v_i=\mathbf1_{J_i}(L_b) u\), using bounded intervals with rational endpoints outside the spectrum, such that \(B_1 v_i\) are independent on the perturbation region. Finite spectral sums of these projected vectors with scalar energy coefficients approximate the indicated powers, so some selection from the projections has the required independent images. The selection persists in an open neighborhood by spectral continuity. Use a countable list of such templates, including both choices of real component if needed. For each \(l\) their open regions have dense union.

On one such open region the first cometric variation paired against \(df\odot dv\), for \(v=\sum c_i v_i\), is \((B_2 f)(B_1 v)/2\). This tests every unit coefficient vector by the independence assumption. As in [FW](five_lower_windows.md), finitely many boxes suffice with a uniform strict sign and lower magnitude on at least one box for each coefficient vector. Their centers can be chosen with distinct regular \(t\)-values, so the projected \(t\)-intervals are disjoint. Use the local coordinate \(t\) in each box. Here are the details checking the restriction to a single variable in the perturbation.

Take \(\gamma=1/(12d)\), \(\alpha=\gamma/2\), \(h_N=N^{2-\alpha}/10\), \(E_{a,N}=N^2+4a h_N\) for \(1\le a\le\lfloor N^\alpha\rfloor\). In each box take that many disjoint intervals in \(t\) of radius \(N^{-\gamma}\), with centers \(t_a\) and points \(x_a\) above them in a fixed smaller box. Add to \(b\) on each interval the perturbation
\[
                  \epsilon_N\chi(N^\gamma(t-t_a))\cos(k_a t),
        \qquad k_a=\sqrt{E_{a,N}/g^{tt}(x_a)},\quad
                         \epsilon_N=N^{-m+1/2},
\]
with \(m>d/2+6\) above all neighborhood orders and \(\chi\) a nonnegative unit cutoff equal to one near zero. The disjointness and (D3) give the same \(C^{m-1}\) coefficient convergence as in FW, with uniformly \(O(\epsilon_N)\) changes of the order-two and order-one coefficients in supremum norm. The data \(v_i\) vary with the metric using the same selected spectral intervals. Uniform \(H^{m+1}\) bounds on these vectors, their Laplacians, \(f,L f\) and \(C^1\) convergence of the inputs follow by the isolated projection and absorption estimates of FW.

In the successful box use a **full-dimensional** localized test \(N^{\gamma d/2}\eta(N^\gamma(x-x_a))\cos(k_a t)\) supported where the one-variable cutoff is 1. Pair the product identity for \(L_{b_N}(fv)\) as in (FW4). The sign test gives at least \(c\epsilon_N N^{-\gamma d/2}\) after subtracting the background \(O(N^{-m})\) terms, uniformly. The fixed-metric packet is concentrated in the inner half of the window by repeated application of \(L_b-E_{a,N}\), with the bound \(C_q N^{(2-\gamma)q}\) at each order \(q\). Neither its proof nor the separated-projection estimate (FW5) uses disjoint support of the metric perturbations in transverse variables. The change of operator on the inner spectral space costs \(O(\epsilon_N N^2)\), yielding leakage \(O(\epsilon_N N^\alpha)+O_A(N^{-A})\) for every \(A\). The lowest energies through \(N^{1/(m+3)}\) contribute \(O(N^{-m})\) by the packet Fourier bound. Beyond that energy the norm of the remaining Laplace image costs \(O(N^{-1/4})\) as in (FW6). Hence the stated leakage is negligible in the pairing. The window alone has projection norm at least \(c'\epsilon_N N^{-2-\gamma d/2}\), above (D2). Its gaps are at least \(2 h_N\ge N^{2-2\alpha}\) for all sufficiently large \(N\).

For each fixed template and each lower threshold on \(N\), the union of successful strict tests is relatively open by lower semicontinuity of projections onto open intervals and compactness of the coefficient sphere. The perturbation proves relative density there. Intersect over thresholds and templates, excluding their relatively nowhere dense failures, and also intersect the dense open unions for each \(l\). For every \(l\) there is now one **fixed** successful template on the resulting metric for arbitrarily large \(N\). This proves (D2).

## 3. A four-dimensional first line obstruction at eight

On \(S^3\subset\mathbb R^4\) use the standard coordinate rotations \(J_{ij}=x_i\partial_j-x_j\partial_i\), \(t=x_1^2+x_2^2\) and
\[
           L_b=-\sum_{i<j} a_{ij} J_{ij}^2 -b(t)J_{12}J_{34}.
\]
Set \(a_{12}=1,\ a_{13}=a_{23}=1+\epsilon,\ a_{14}=a_{24}=1+2\epsilon,\ a_{34}=1+4\epsilon\) for a fixed small \(\epsilon>0\). Use a small smooth \(b\) supported on a fixed proper closed subinterval of \((0,1)\). This is (D3) with \(B_1=J_{34}\), \(B_2=J_{12}\). The cometric \(G_b\) given by the sum of the corresponding symmetric tensor products is uniformly positive for small \(b\), since at zero it dominates the round cometric. The rotations are divergence-free in the round measure and both mixed ones annihilate \(t\), so the displayed operator is exactly its divergence form relative to round measure.

On the product with a circle of angle \(\psi\), adjoin the inverse-metric entry \(C/\det(G_b)\), where the determinant is in round orthonormal coordinates. The full determinant is constant relative to the product metric, so the normalized volume is the standard product probability and the operator on \(\psi\)-independent functions is exactly \(L_b\). Take \(C\) sufficiently large to put all nonzero spectator frequencies above the first band.

The coordinate eigenvalues are \(\lambda_i=\sum_{j\ne i}a_{ij}\), since the mixed term kills every coordinate. Thus the complete first band is \(1,x_1,x_2\) at nonconstant energy \(3+3\epsilon\). The third and fourth coordinate energies are \(3+6\epsilon,3+8\epsilon\). All other levels are higher by the round degree-two gap 8 and a uniform small-form comparison. The antipodal isometry negates both observed coordinates.

The mixed term also kills the span of the four coordinate squares and \(x_1x_2\). Each separate rotation square preserves this span, so \(\mathcal R_2\) is finite dimensional. Put \(f=x_1\) and
\[
              u=x_1 L_b(x_1^2)
                 =x_1\left(2\lambda_1 x_1^2
                            -2\sum_{j>1}a_{1j}x_j^2\right).
\]
This fixed product belongs to \(V\mathcal R_2\) by spectral closure. Write \(D=-J_{12}J_{34}\). Then \(D u\) is a nonzero multiple of \(x_2 x_3 x_4\). In \(L_b^{n+1}u\), \(n\ge0\), the term of highest derivative order of the profile is
\[
                  (-\Gamma)^n(Du)\,b^{(2n)}(t),\qquad
        \Gamma=4t\big[(1+\epsilon)x_3^2+(1+2\epsilon)x_4^2\big].
\]
Indeed \(\Gamma\) is the squared speed of \(t\) and the mixed term annihilates functions of \(t\). Each new application can add at most two derivatives by acting on the previously highest derivative. After applying \(J_{34}\), the coefficient becomes \(J_{34}((-\Gamma)^n D u)\). It is nonzero on the section \(x_1=x_4=0,\ x_2=\sqrt t,\ x_3=\sqrt{1-t}\) for every \(0<t<1\).

Any nontrivial linear relation among the functions \(J_{34}L_b^{n+1}u\) on the perturbation region would thus give an equation solved for the highest derivative of \(b\), with an analytic right side in \(t\) and all lower derivatives. This follows by restriction to that section and division by the nowhere-zero highest coefficient. At order zero it directly gives an analytic formula. At higher orders ordinary analytic ODE regularity applies even at the endpoint of the support interval, since the coefficients extend across it and the given smooth solution and all its derivatives have finite limits there. The unique solution with its endpoint data extends analytically across that endpoint. All jets of \(b\) vanish there, so it vanishes identically by continuation. Every nonzero supported profile therefore satisfies (D4) on the allowed interval.

For a residual choice of these profiles \(\mathcal R_3\) is infinite, and the results of Sections 1–2 apply. In summary the complete first band has a finite comparison through five, requires infinitely many sites but admits a full line through six and seven, and excludes every separated bounded-jump line at eight and thereafter, for all fixed positive steps. This delay uses neither multiple heat times nor a hidden relabeling of the observed band.

## 4. A construction with prescribed delay

We first record a finite combinatorial fact. Position 0 is permanently occupied. Allow at most \(k\) additional occupied positive integers. A move toggles position \(i\ge1\) if \(i-1\) is occupied. Starting empty, the largest position that can ever be occupied is \(2^k-1\).

For the upper bound call a configuration removable if it has an ordering of deletions such that each deleted position is within \(2^s\) of its closest remaining predecessor, where \(s\) is the number of free slots just before that deletion. A legal addition preserves this condition by deleting the new position first. A legal deletion of \(a\) also preserves it. To check this, omit \(a\) from the old order and follow that order on the other positions. Up to the previous removal of \(a\), its gap to its predecessor in the old process is at most \(2^s\). It starts at 1 and each deletion can enlarge the gap by at most \(2^s\) while increasing \(s\) by one. Thus omission of \(a\) enlarges the gap of the next deletion by at most \(2^s\), affordable with the extra free slot. After the scheduled deletion of \(a\) the orders coincide. The empty configuration is removable, so every attainable one is. Reinsert in reverse order. The largest possible position is bounded by the sum of all allowed gaps, at most \(2^{k-1}+\cdots+1\). Conversely use \(k-1\) slots to reach \(2^{k-1}-1\), occupy \(2^{k-1}\), then undo the first schedule while keeping this position. From it use the \(k-1\) slots again to reach \(2^k-1\). This proves the claim, including the induction from \(k=1\).

Fix now any \(j\ge2\). Put \(k=j-1\), \(m=2^{k-1}\), and use
\[
                     S^{2m+1}\times S^1_\theta\times S^1_t
                                                      \times S^1_\psi .
\]
Write \(z_0,\ldots,z_m\) for the complex coordinates of the unit sphere, \(H_i\) for the phase rotation of \(z_i\), \(H_\theta=\partial_\theta\), and \(J_i\) for the real Killing field acting by
\[
                 J_i z_0=\mathrm i z_i,\qquad
                 J_i z_i=\mathrm i z_0\qquad(1\le i\le m)
\]
and killing the other coordinates. It acts on conjugates by conjugation. Let \(\lambda=2m+1\) be the first round sphere energy. On the first three factors use
\[
 \begin{split}
   L_b={}&\Delta_{S^{2m+1}}-\lambda H_\theta^2-\Omega\partial_t^2
                      -\zeta\sum_{i=1}^m H_i^2 \\
        &-\epsilon\left(H_\theta J_1+\sum_{i=2}^m H_{i-1}J_i\right)
                         -b(t)H_m H_\theta ,
 \end{split}                                                     \tag{D5}
\]
with fixed \(\Omega>2\lambda,\ \zeta>0\), and small \(\epsilon>0,\ \|b\|_\infty\). All mixed fields in a term commute, preserve the background probability volume and annihilate its coefficient. Use the positive cometric of this divergence form on the three factors, and the same reciprocal determinant entry as in Section 3 on the spectator \(\psi\) with a large fixed constant. This gives a smooth unweighted closed example of dimension \(2m+4\).

The complete first nonconstant band has energy \(\lambda\) and complex span of \(z_0,\bar z_0,e^{i\theta},e^{-i\theta}\). These functions are exact eigenvectors. Before the small mixed terms are added, all other first coordinates have penalty \(\zeta\) and the remaining spectrum is strictly above \(\lambda\). The strict margin persists by form comparison. The operation \((z,\theta)\mapsto(-z,\theta+\pi)\) negates the nonconstant probes and is an isometry.

### First activation of the last coordinate

For a monomial in \(z,\bar z\) write \(q_i\) for its phase charge in \(z_i\), the exponent of \(z_i\) minus that of \(\bar z_i\). A positive position \(i\) is occupied if \(q_i\ne0\). The round Laplacian preserves the charge tuple and the filtration by total polynomial degree. The phase-square terms preserve it as well. The term \(H_{i-1}J_i\) can change occupancy at \(i\) only if \(i-1\) is occupied. It changes no other positive occupancy. The first such move, at 1, requires nonzero \(\theta\)-frequency. Insertion of a band letter never changes the positive occupancy directly. Once a \(\theta\)-letter has been used, the sphere degree is at most the number of insertions minus one, and before that letter no positive position can be occupied. Thus all reachable nonzero monomial terms through \(j-1\) insertions follow the preceding rule with at most \(k-1\) slots. This argument can be run on the finite spans of all such monomials in the allowed degree and frequency boxes. The last term in (D5) kills them since position \(m=2^{k-1}\) is absent. These finite-dimensional spaces, with no \(t\) dependence, are invariant whenever the operator acts between letters. This proves the same statement for heat powers and closures, and \(\dim\mathcal R_{j-1}<\infty\).

Use now the product \(u=z_0^k e^{i\theta}\in V\mathcal R_{j-1}\). In the holomorphic monomial basis on the sphere at degree \(k\), each move \(i\) transfers one unit between the reservoir exponent at \(z_0\) and the exponent at \(z_i\), with nonnegative coefficient. For \(i>1\) the coefficient is \(\epsilon\) times the exponent of the source times the exponent at \(z_{i-1}\). For \(i=1\) the latter factor is 1. The round Laplacian is diagonal here since all holomorphic monomials are harmonic as ambient homogeneous polynomials. The combinatorial schedule attaining position \(m\) can therefore be implemented on these monomials, with a positive coefficient at every step. No cancellation occurs at the shortest such length \(a_*\). It follows that
\[
               v=L_b^{a_*}u
\]
is a fixed polynomial times \(e^{i\theta}\), independent of \(b\), with \(H_m v\ne0\). Indeed the coefficient \(b(t)\) cannot act before the first appearance of this charge. Distinct holomorphic monomials are independent on the sphere by radial homogeneity.

### The infinite stage and the exact order of line failure

Take \(f=\cos\theta,\ B_1=H_m,\ B_2=H_\theta\). The leading dependence of \(H_m L_b^{n+1}v\) on derivatives of \(b\) is
\[
               (-\Omega)^n H_m(-H_m H_\theta)v\ b^{(2n)}(t).
\]
The coefficient is fixed and nonzero as a function of the sphere and \(\theta\), and no other term has derivative order \(2n\). Choose one of the two real components of \(u\) for which this coefficient remains nonzero and evaluate at a fixed point of the sphere and \(\theta\) where it is nonzero. A nontrivial linear relation among these differentiated functions would express the highest derivative of \(b\) as an analytic function of its lower derivatives, forcing analyticity on the circle. In particular every nonanalytic smooth \(b(t)\) satisfies (D4). Such profiles are dense by adding an arbitrarily small nonanalytic bump to any analytic one. The derivative \(B_2 f\) is nonzero on a dense open set, so Section 2 applies.

**Theorem LD.** For every \(j\ge2\) there is a closed connected smooth source with complete first band such that, at every positive heat time, the following transitions hold with arbitrary positive waits.

* A single finite model realizes all observations through \(2j-1\).
* Infinitely many sites are necessary at \(2j\), and a full separated line suffices through \(2j+1\).
* No separated bounded-jump line with bounded representatives and the complete cutoff can realize the record through \(2j+2\).

The dimension of this example is \(2^{j-1}+4\). The smaller construction in Section 3 gives the transition at \(j=3\) already in dimension four. Every assertion is preserved by taking a product with a fixed compact factor whose lowest positive energy is larger than the observed cutoff. These results concern the order of **line** failure. They do not give the precise higher dimension needed at the last order for general \(j\). The two sharp scalar examples [SL](six_late_plane.md) and [SG6](six_late_three.md) do give that precision at order six. \(\square\)
