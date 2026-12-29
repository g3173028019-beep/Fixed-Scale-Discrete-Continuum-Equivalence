# CT. Moving from a late five-observation witness to any prescribed time list

## 1. A dimension equality

Use the general smooth finite-band protocol and notation of [D2](../dcet2/dimension_arrays.md). The reached pair space decomposes as \(V\oplus H^+\), with \(V\) the whole observed cutoff, \(H^+=\bigoplus_\lambda H_\lambda\), and \(\dim H_\lambda\le m^2\), where \(m=\dim V-1\). Let \(Z_\lambda\) have the projected pair columns \(P_\lambda(f_pf_i)\) on unordered pairs of centered probes. Denote the spectral gaps within this measured high list by
\[
                \delta_\lambda=\min(1,\inf_{\mu\ne\lambda}
                                                  |\lambda-\mu|).
\]
An empty infimum gives \(\delta_\lambda=1\). Assume
\[
                         \delta_\lambda\ge c e^{-C\lambda}.      \tag{CT1}
\]
There is no bound involving the size of \(Z_\lambda\), its least nonzero singular value or the density of the levels.

Let \(s_5\) be the least positive integer passing the test \(\mathcal S_n\) of D2, allowing infinity. Equivalently, this is the minimum for a common comparison through five at some finite list of rational rank strictly exceeding the placement dimension, with times free. It is also the minimum for existence at some infinite time set with a uniform jump bound.

**Theorem CT.** Suppose (CT1) and the large-mark law of [CL](cubic_law.md) at the halves of the specified finite positive time list, for example under (CL1), the completeness in [CE](cubic_dual.md), or the corresponding assumptions of [CA](audit_cl.md). At any prescribed finite list of rank \(r\) satisfying this law, the exact truncated dimension is
\[
                            \min(r,n_5)=\min(r,s_5).              \tag{CT2}
\]
More precisely **every** dimension passing \(\mathcal S_n\) gives a comparison at the prescribed times, even for \(n\ge r\). It can use positive semidefinite reversible transitions on the entire lattice with fixed positive spacing, bounded jumps, all loops and nearest-neighbor edges, finite observed images and a common positive probability floor. No commutation on hidden directions is imposed.

In the case of a simple first band with one centered mode, (CT1) alone suffices. The infinite-square case has the required conditional law by CE, for any list. A finite square spectrum gives a finite positive comparison directly by the pair cubature argument of [CE5](cubic_early.md).

The theorem improves the late-ray equivalence in D2 under its extra hypotheses. Its sufficiency argument does not assume that the weighted two-energy edge test of D3 passes. A sufficiently small spectral gap can obstruct the proof. Section 6 describes why the size of the pair weights themselves is not such an obstruction.

## 2. From a signed witness to bounded local charges

Fix a D2 witness in dimension \(n\). Write \(x\in\mathbb Z^n,\ |x|=\|x\|_\infty\), using \(l\) counting slots at each \(x\). Let \(Q:H^+\to\bigoplus_x\mathbb R^l\) be the isometry, \(d_x\) the \(l\)-by-pair matrix of its localized vectors, and \(S\) the signed symmetric step at time \(s\). Write \(Q_{x\lambda}\) for the restriction of the cell row to \(H_\lambda\). Every row uses at most \(K\) energies, \(S\) has bounded propagation, \(Q^*d=Z\) and
\[
             S Q=Q e^{-sL},\qquad S d=Q e^{-sL}Z,\qquad
                              \|d_x\|\le C e^{-c|x|}.            \tag{CT3}
\]
Here \(Z\) stacks the \(Z_\lambda\) and \(L\) is restricted to \(H^+\). The D2 bounded multiplier matrices \(\Delta_p\) will be used after splitting energies inside each cell.

For each \(\lambda\) there is a real symmetric matrix \(J_\lambda\) of uniformly bounded propagation, with
\[
 J_\lambda Q=Q P_\lambda,\qquad
 J_\lambda d=Q P_\lambda Z,\qquad
                       \|J_\lambda\|\le C e^{C\lambda}.          \tag{CT4}
\]
Indeed the distances from \(e^{-s\lambda}\) to all other measured multipliers, including zero, are bounded below by \(c_s e^{-s\lambda}\delta_\lambda\). Use a smooth bump taking value \(e^{2s\lambda}\) at \(e^{-s\lambda}\), supported inside half this distance, in (S2) of D2. For its Hermite operator \(Z_f\), take \(J_\lambda=S Z_f S\). The two right identities in (CT3) and (S2) give both exact actions. The fixed-order derivative estimates for the bump and (CT1) give (CT4).

Let \(X_\lambda\) be the closed lattice neighborhood, of radius the common propagation cap in (CT4), of \(\{x:Q_{x\lambda}\ne0\}\). Each \(x\) lies in boundedly many \(X_\lambda\), since each cell sees at most \(lK\) energies before the fixed spatial enlargement. On this set use edges of sup length at most that cap, including every relevant pair in \(J_\lambda\). Write \(q_x=Q_{x\lambda}, z=Z_\lambda\) temporarily. Define an antisymmetric flow of rectangular matrices by
\[
        F_{xy}=q_x^* J_{\lambda,xy} d_y
                         -q_y^*J_{\lambda,yx}d_x .
\]
An entry to the exterior of \(X_\lambda\) is zero by definition. Summing over \(y\) and applying (CT4) gives
\[
        \sum_y F_{xy}=q_x^*(q_x z-d_x)=:b_x ,
       \qquad \|F_{xy}\|\le C e^{C\lambda-c\max(|x|,|y|)}.       \tag{CT5}
\]
In particular
\[
             \sum_{x\in X_\lambda}\|b_x\|
                              \le C \quad\text{uniformly in }\lambda,
                                                                    \tag{CT6}
\]
since \(\sum_x\|q_x\|^2\le\dim H_\lambda\), \(\|z\|\le C\) and \(d\) is square summable. There is no division by a small singular value.

We may choose a possibly different flow \(F'_{xy}\) with the same divergence satisfying both
\[
 \|F'_{xy}\|\le C,\qquad
 \|F'_{xy}\|\le C e^{C'\lambda-c\max(|x|,|y|)}
                                                                    \tag{CT7}
\]
with fixed constants. Keep (CT5) on edges having an endpoint outside the ball of radius \(A(1+\lambda)\), choosing \(A\) large enough that the total norm of the retained edges is bounded by one uniformly (or a common fixed constant). This follows by polynomial lattice growth. On each finite connected component induced by the inner vertices, subtract the retained-edge divergence from \(b_x\). The remaining sum is zero by (CT5). Solve the remaining finite divergence along a spanning tree by assigning subtree sums to the parent edges. Each such sum is bounded by (CT6) and the exterior norm bound. This proves (CT7) after increasing \(C'\) for the inner region.

The same pair of bounds applies to \(q_x z\). Indeed its norm is bounded by \(C\) and the other bound is direct from \(J_\lambda d\) in (CT4). Thus for any sufficiently small \(\gamma>0\) we have
\[
   \|F'_{xy}\|+\|q_xz\|\le C_\gamma e^{\gamma\lambda-\kappa |x|}
                                     \quad(y\sim x),             \tag{CT8}
\]
where \(\kappa>0\) can depend on \(\gamma\). Take a small power of the second estimate and the complementary power of the first one. The corresponding bound on \(q_x z\) holds also at isolated vertices.

## 3. A local symmetric step with the required pair action

Let \(t_*=\min_a t_a>0\) be the smallest preliminary half-time. Choose \(\gamma<t_*/8\) in (CT8), and then choose \(0<\alpha<\min(c,\kappa)/8\).

Put \(w_x=\xi e^{-\alpha |x|}\) on \(X_\lambda\), with fixed small \(\xi>0\) so \(\sum_{x\in\mathbb Z^n} w_x^2<1/4\). Write \(\theta_\lambda=\sum_{X_\lambda}w_x^2\), and \(a_\lambda=\sqrt{1-\theta_\lambda}\). Use, at each \(x\in X_\lambda\), the three groups of slots
\[
    U_x=\begin{pmatrix}a_\lambda q_x\\ w_x I_{H_\lambda}\\0\end{pmatrix},
               \qquad
    d'_x=\begin{pmatrix}a_\lambda d_x\\ w_x z\\
                            w_x I_{\rm pairs}\end{pmatrix}.
                                                                    \tag{CT9}
\]
Thus \(\sum U_x^*U_x=I\) and \(\sum U_x^*d'_x=z\). The stacked matrix of columns \(M_x=[U_x,\ d'_x]\) has a left inverse of norm \(O(1/w_x)\) from the last two row groups, since \(\|z\|\) is uniformly bounded. The full collection of \(d'_x\) is exponentially localized with bounded multiplicity in \(x\).

We seek a symmetric finite-propagation matrix \(S_t^\lambda\) mapping \(M_x\), in block-row notation, to
\[
                G_x=e^{-t\lambda} U_x[I,\ z] .
\]
The skew part of \(M_x^*G_x\) is controlled by \(b_x\):
\[
 M_x^*G_x-G_x^*M_x=e^{-t\lambda}a_\lambda^2
       \begin{pmatrix}
           0 & b_x\\
          -b_x^* & z^* b_x-b_x^* z
       \end{pmatrix}.                                             \tag{CT10}
\]
For the lower-right block, writing \(q_x^*d_x=q_x^*q_x z-b_x\) gives \(d_x^*q_x z-z^*q_x^*d_x=z^*b_x-b_x^*z\), as claimed.

A direct inverse on both sides of (CT10) for every edge is harmless by (CT8), but inverting the entire \(G_x\) locally could cost \(1/w_x\) even for the large \(U_x\) entries. First assign the diagonal action \(e^{-t\lambda}I\) on all the slots of \(X_\lambda\). The remaining targets are
\[
          G'_x=e^{-t\lambda}[0,\ U_x z-d'_x].
\]
They satisfy (CT10) with \(G'_x\) in place of \(G_x\) since the removed term is symmetric. Write \(\Phi(D)=\left(\begin{smallmatrix}0&D\\-D^*&z^* D-D^*z\end{smallmatrix}\right)\). Then \(\Phi\) is linear, skew-symmetric valued, and \(\|\Phi(D)\|\le C\|D\|\). Let \(R_x\) be the chosen left inverse, \(R_x M_x=I\). For \(y\ne x\) set
\[
            S'_{xy}=\tfrac12 e^{-t\lambda}a_\lambda^2
                           R_x^*\Phi(F'_{xy})R_y .
\]
This has \(S'_{yx}=(S'_{xy})^*\), and
\[
               \|S'_{xy}\|\le C e^{-(t-\gamma)\lambda}
                                      e^{-(\kappa-2\alpha)|x|}.
\]
The remaining on-site target \(N_x=G'_x-\sum_{y\ne x}S'_{xy}M_y\) satisfies \(M_x^* N_x\) symmetric by (CT7) and (CT10). It has bound
\[
                         \|N_x\|\le C e^{-(t-\gamma)\lambda} w_x .
\]
Here \(\|M_y\|\le C\), the degree is bounded, (CT8) controls the first row group of \(U_xz-d'_x\), its second row group is zero and its last equals \(-w_x I\). Use the symmetric on-site correction
\[
        N_xR_x+R_x^*N_x^*-R_x^*(M_x^*N_x)R_x .                   \tag{CT11}
\]
For the norm bound in this formula choose \(R_x\) to be the Moore–Penrose left inverse, whose norm is at most that of any left inverse used to derive the estimate. Then \(M_x R_x\) is an orthogonal projection, so the last term equals \(R_x^*N_x^*(M_x R_x)\) by symmetry and has norm \(\le\|R_x\|\|N_x\|\). The norm of the whole correction is at most \(C e^{-(t-\gamma)\lambda}\), and multiplying by \(M_x\) gives \(N_x\) exactly.

We have therefore constructed symmetric matrices with
\[
     S_t^\lambda U=e^{-t\lambda}U,\qquad
     S_t^\lambda d'=e^{-t\lambda}Uz,\qquad
     \|S_t^\lambda\|\le C e^{-(t-\gamma)\lambda}.                \tag{CT12}
\]
All constants are uniform in \(\lambda\) and the preliminary list. In this statement \(U,d'\) are the columns (CT9) assigned to this one energy. They do not include the smooth low-mode system. The matrices \(S_t^\lambda\) are scalar multiples of a fixed matrix but need not be positive. Squaring will be performed only after stochastic completion.



## 4. Returning to stochastic comparisons

Take the preliminary times \(t_a\) to be half the originally prescribed times. Use the low cutoff \(R\), first-shell primary mask and cross coefficients of [CE5 Section 2](cubic_early.md), writing \(H\) for the active high part through shifted energies at least \(R\). The active low modes used in the formula lie in the reached pair space. The inactive low modes keep their smooth primary third moments and require no secondary cross terms. Retain the CL primary map \(U_0\), sine mask \(V_0\) and conditional primary multiplier \(D_{\rm pr}^p\), with bounds independent of the chosen size of the large marks. On \(H_\lambda\) denote the cosine and sine by \(u_\lambda^0,v_\lambda^0\).

Use the direct sum of (CT9) over retained energies as one secondary family with amplitude \(1/\sqrt2\). Their first row groups are indexed by the pairs \((x,\lambda)\) with \(x\in X_\lambda\). At \(x\) the original signed multiplier \(\Delta_p(x)\) had \(l\) slots. Give these new row groups the on-site multiplier having blocks
\[
       \frac{2}{a_\lambda a_\mu v_\lambda^0 v_\mu^0}\,\Delta_p(x)
                                 \quad(\lambda,\mu\text{ present at }x).
                                                                    \tag{CT13}
\]
Use zero in all other row groups of (CT9). The norm is uniformly bounded since the number of energies there is uniformly bounded, \(a_\lambda\ge\sqrt{3/4}\) and \(v_\lambda^0\ge\sin\theta_0\). Its compression is \(V_0^{-1} A_H^p V_0^{-1}\), by summing the original equation \(Q^*\Delta_p Q=A_p\) in the chosen energy blocks. This construction does not invert any nonzero individual row entry of \(Q\).

The two private families of CE5, each with amplitude \(1/2\), complete the Gram. The first has zero multipliers and the second carries the bounded primary residual \(-4 V_0^{-1}U_0 D_{\rm pr}^p U_0 V_0^{-1}\) on one common copy of the first high shell. Elsewhere that family also has zero multipliers. On both private families use the scalar heat at each energy. Thus the full secondary map \(Q'\) is isometric and its compressed multiplier equals (CL8). The bound needed on each secondary multiplier in CL is independent of \(R\), so the large rare values can be fixed before the auxiliary cutoff.

For **observed pairs**, use normalized secondary cross columns
\[
             \tfrac1{\sqrt2}v_\lambda^0 d'_\lambda,\qquad
             \tfrac12 v_\lambda^0 Z_\lambda,\qquad
             \tfrac12 v_\lambda^0 Z_\lambda                       \tag{CT14}
\]
on these three families at \(\lambda\). Here \(d'_\lambda\) stacks (CT9) over \(X_\lambda\). By (CT12) their images under the secondary motions agree with the propagated images of \(Q' V_0 Z\) restricted to \(H\). Their compression under \((Q')^*\) is \(V_0 Z\) by (CT9). These are precisely the two identities needed for the pair defect. The unpropagated extra coefficients at the primary root are unchanged. For active **unobserved** low inputs use exactly (CE5.5), only on the private first copies. Thus their compression agrees with the prescribed \(z_{pi}\). There is no propagation requirement there.

Here is the localization needed for CL. The (CT9) groups have fixed total slot count per lattice cell before combining private families. Group them in cubes of a sufficiently large **fixed** side \(J\), to make their propagation at most one and ensure their exponential rate \(e^{-\alpha |x|}\) dominates the inverse square-root cost of the mean-cell law. One can inject the resulting cells away from the origin by shifting the nonnegative half in the first coordinate by one, enlarging the possible displacement by one. Alternatively in each orthant replace the coordinate \(x_1\) of the original cells by \(|x_1|\) before grouping, then add one to the first coordinate, costing only a bounded number of slots and retaining sup displacement one. In the latter procedure keep all original cells as disjoint subblocks, including their cross couplings under (CT12). Thus no high slots occupy the root.

The restricted groups at energies \(1+\lambda\ge R\) eventually avoid every fixed finite ball of the original lattice, since each such ball sees only finitely many \(X_\lambda\). Consequently the supremum in any cell of the normalized absolute sum of **all observed pair coefficients** on these groups tends to zero as \(R\to\infty\). No power rate is required. Indeed the original entries in (CT14) are uniformly \(O(e^{-\alpha |x|})\) by (CT3), (CT9) and boundedness of \(Z\). Choose \(J\) so the inverse square-root cost absorbs at most half this exponent. There are only a bounded number of observed pairs and fixed grouped slots. This proves the smallness assertion.

For the private families, CE5 Section 3 applies without its weighted pair hypothesis. To see this, a witness to D2 gives a late-time comparison at some list of rank exceeding \(n\), so [D3](../dcet2/dimension_regular.md) implies its necessary tests (R3). In particular \(\mathcal D_n(w)\) holds. For each fixed active unobserved low energy \(\mu\), \(a_\mu=e^{-\mu}\delta_\mu\sigma_\mu>0\) as defined in D3, since its pair matrix has full row rank. Hence \(\mathcal D_n((B_{\mu\lambda})_\lambda)\) holds, with constants allowed to depend arbitrarily on \(\mu\). This is precisely the fixed-\(R\) count needed for (CE5.6). The rapid norm bound (CE5.4) is a smooth estimate and remains unchanged. Thus the normalized absolute sums on the private families are rapidly small, with potentially very large but finite slot occupancy. The sum of their diagonal heats in each cell is exponentially small in \(R\) as in (CE5.7).

At each secondary cell the CL correction \(F_c=\sum_{p,i}d_{pi,x} h_{pi}\) obeys \(\sup\|F_c\|_1=o(1)\). Here the normalized \(d_{pi,x}\) denote all three families. Each \(h_{pi}\) is uniformly bounded by its explicit formula in CL Section 4, because \(\sigma\) is fixed, the noise alphabet is bounded and the core correction \(\Delta\) is small. In particular no unwanted factor growing with \(R\) multiplies the slowly vanishing observed contributions. Apply (CE5.8) splitting the rare sign matrices into two parts. The first has bounded absolute row sums after the square root up to a polynomial in \(R\) since its blocks are bounded in size except the one polynomial primary correction block. The second has bounded absolute row sums after the square root because its perturbation of a scalar matrix is \(o(1)\) in the maximum row-sum norm. This gives a bound polynomial in \(R\) on each separate conditional slot variable. It is independent of the huge private occupancy.

The cellwise kernel is now positive for large \(R\). The first family (CT12) has only boundedly many entries per cell pair and exponentially small norms. The private families have the exponentially small trace estimate, and the primary root has polynomial count with exponentially small multipliers. Thus after normalization by the symmetric mean entries the total perturbation of the common conditional core density is \(O(R^C e^{-c'R})\), smaller than its inverse-polynomial margin. The operators are reversible and stochastic. Their complementary norms are strictly below the full cutoff thresholds by the core estimates and (CT12). The one identification is the low-variable isometry together with the primary and secondary isometry on \(H\). The product errors of two observed letters are killed at the first step by (CT12), (CT14) and the low conditional identities. The compressed middle multiplication is exact by (CT13), (CL8) and the private column identities. This proves all mixed positive-gap words through five. Squaring each preliminary step and packing the fixed finite set of conditional outcomes per cell gives every assertion about the original times. The necessity of a signed test for \(n<r\) is already D2. This proves (CT2). \(\square\)

## 5. Equivalent flow data

The mechanism also gives an intrinsic replacement for the symmetric auxiliary heat in D2. Keep the rows \(Q\), matrices \(\Delta_p\), fixed cell occupancy and finite energy support per row of D2. For each energy allow a set \(X_\lambda\) containing the cell support of \(Q|_{H_\lambda}\), with a uniform incidence bound in \(x\). Write \(q_x=Q_{x\lambda}\), \(z=Z_\lambda\). Seek local vectors \(u_{x\lambda}: \mathbb R^{\rm pairs}\to\mathbb R^l\) and antisymmetric rectangular flows \(F^\lambda_{xy}\) on \(X_\lambda\) along uniformly bounded jumps, satisfying
\[
  \begin{split}
  &\sum_y F^\lambda_{xy}=q_x^*(q_x z-u_{x\lambda}),\\
  &\|u_{x\lambda}\|\le C e^{-c|x|},\\
  &\|F^\lambda_{xy}\|+\|q_x z\|
                       \le C e^{C\lambda-c|x|}.                  \tag{CT15}
  \end{split}
\]
The last local bound applies to \(q_xz\) also at isolated vertices. Under (CT1) this test is equivalent to \(\mathcal S_n\). Necessity was proved in Section 2 with \(u_{x\lambda}=d_x\). In the converse the flow is absolutely summable at each fixed energy. Summing the divergences gives \(\sum q_x^*u_{x\lambda}=z\), so all steps in Sections 2–3 apply with \(u_{x\lambda}\) replacing \(d_x\). The resulting enlarged isometry and localized columns (CT9) and step (CT12) are a D2 witness. For its multiplier take (CT13) with coefficient \(1/(a_\lambda a_\mu)\) instead of \(2/(a_\lambda a_\mu v_\lambda^0v_\mu^0)\). This converse does not require (CT1). It also shows sufficiency at every prescribed finite list satisfying the large-mark hypothesis whenever the flows themselves are available, even if (CT1) fails.

For exact scalar linear inequality tests on the flows, (CT15) is equivalent, up to constants depending only on the fixed block sizes, to its bounds on \(u,q_x z\) together with
\[
  \left\|\sum_{x\in A} q_x^*(q_xz-u_{x\lambda})\right\|
     \le C e^{C\lambda}
         \sum_{\substack{x\in A,\ y\notin A\\ x,y\in X_\lambda,\ y\sim x}}
                            e^{-c\max(|x|,|y|)}
                                  \qquad(A\subset X_\lambda\text{ finite}).
                                                                    \tag{CT16}
\]
For necessity sum the divergence over \(A\). Conversely take a finite subset of vertices, identify the exterior to a single additional vertex with balancing divergence, and use edge capacities given by the displayed exponential majorant. All cuts pass by (CT16) and complements, separately entry by entry. Finite real max-flow/min-cut gives admissible scalar flows by adding a source and sink for the positive and negative demands. Choose the antisymmetric net flow on each link, retaining individual parallel exterior edges. Exhaust the graph and use a diagonal limit on the edge intervals. The equations survive since each vertex has finite degree. Equivalently, in the finite problem one can separate a failed divergence requirement from the image of the product of the bounded edge intervals. The support function is the sum of edge capacities times the absolute potential differences. Integrating the inequalities for level sets of the separating potential contradicts the separation. This argument avoids integrality or discreteness hypotheses on capacities.

## 6. What the test controls

The divergence on the right in (CT15) measures the failure of the signed localized representative at the site to coincide with the actual product. The case of a pointwise exact product has \(u_{x\lambda}=q_xz\) and zero flow. The possibility of a nonzero current is substantial. In [CG](cubic_gap.md), the two energy coordinates interact with many leaves at sites where their observed amplitudes cancel, and the individual weighted edge count fails for every finite dimension. The current construction allows spatial displacement paid for by energy. It does not charge every encounter at the energy-independent size \(w_\lambda B_{\lambda\mu}\).

The current test involves an unknown family of isometric row vectors and bounded local compressions. It is not a decision algorithm in finitely many real numbers. It converts an existence statement at late times into a test on the record that remains valid at a specific finite time list under the stated hypotheses. In particular it makes no claim of a common microscopic law for arbitrary time sets accumulating at zero, and does not decide the remaining endpoints at dimensions equal to or greater than the rational time rank.
