# Three coordinates from bounded ranks on energy shells

This construction extends the order-four commuting arrays of [FS](four_sharp.md) to a class of order-five mixed records. The additional hypothesis is an exact rank test on the compressed multipliers. There is no coefficient decay assumption on the individual heat lines beyond smoothness. The new step is to combine infinitely many copies of a shell array as one moves away from its terminal rows. The operators after combination can fail to commute on the hidden space.

## 1. Statement

On a closed connected smooth manifold with probability volume, let \(V\) be a complete finite Laplace band through \(\Lambda>0\), with orthonormal real basis \(1,f_1,\ldots,f_m\). Take \(m>0\). Write \(K_t=e^{-tL}\) for its heat. Use the active pair space and its orthogonal energy decomposition
\[
 \mathcal H=\bigoplus_\lambda Z_\lambda,\qquad
 Z_\lambda=\operatorname{span}\{\mathbf1_{\{\lambda\}}(L)(uv):u,v\in V\},
 \qquad A^p=\Pi_{\mathcal H}M_{f_p}|_{\mathcal H}.
\]
Products with \(1\) are included. Let \(H_j\) be the part of \(\mathcal H\) with \(E_j\le 1+\lambda<2E_j\), \(E_j=2^j\). Put
\[
              W_j=\sum_{p=1}^m \Pi_{H_j} A^p\mathcal H .
\]
These are finite-dimensional subspaces, without spectral invariance required of \(W_j\). Both the energies and the \(A^p\) on \(\mathcal H\) are recovered by the propagated pair Gram and central-letter identities at order five, as in [TS](mixed_two_sparse.md).

**Theorem RD.** Suppose that for fixed finite constants \(C,L_0\), at every sufficiently large \(j\),
\[
               \dim H_j\le C E_j^2,\qquad \dim W_j\le L_0.       \tag{RD1}
\]
At any prescribed finite list of positive heat times of rational rank two there is a common reversible positive semidefinite comparison on the whole lattice \(a\mathbb Z^3\), for any \(a>0\), realizing all stationary words through five insertions with strictly positive mixed gaps. It has one probability law, one unital band identification, the entire required cutoff at each listed time, finite-image observed representatives, bounded jumps, all loops and nearest-neighbor pairs positive and a common floor on the positive transition probabilities.

The first estimate is automatic in dimension four. The second includes every finite-rank compressed tuple, for example the involutive case where the centered band is odd and the odd part of the pair space is finite dimensional. It permits infinitely many independent ranges on different shells. A single vector of \(W_j\) may have components along every one of order \(E_j^2\) active energies in its shell. Nothing in (RD1) places a bound on how many components of this vector exceed \(e^{-E_j}\). The theorem therefore addresses a separate hypothesis from the incoming coefficient count used by TS.

We prove the result by a dilation on the high space. On each shell the terminal rows of FS can recover the whole space \(W_j\) with norm loss arbitrarily close to one. The off-diagonal multipliers couple these small spaces in pairs. An infinite repetition of the full FS array for every pair would violate the desired volume bound. Section 4 shows how to merge copies, preserving the exact high action and compressions.

## 2. Reduction to high coefficient arrays

Use the simplex argument of [FMU](five_mixed_upper.md) to choose two positive times \(\sigma_1,\sigma_2\) such that each prescribed time is \(2k_1\sigma_1+2k_2\sigma_2\) with nonnegative integers \(k_1,k_2\), at least one positive. The factor two will allow an adjoint product. Write \(\sigma_*=\min_a\sigma_a\).

Use the low and primary coordinates, error allowance \(\delta>0\), reference cell law, angular masks \(U_0,V_0\), and low-high equations of [FE, Sections 2 and 3](five_max.md) at these two auxiliary times. All low modes of shifted energy below \(R=2^J\) are kept, with an eigenbasis adapted to \(\mathcal H\). Above this cutoff keep exactly \(H=\bigoplus_{j\ge J}H_j\). The primary coordinates consist of the finite initial part of \(H\) where \(U_0\) is positive. All masks are constant on each shell. For active low inputs use (FE7) unchanged. For inactive low inputs use smooth third moments on the primary slots and zero secondary cross vector, as in [TS, Section 2](mixed_two_sparse.md). Such inputs are never required by the propagated pairs. All observed-observed coefficients use (FE7) unchanged.

In particular the resulting prescribed secondary vectors \(z=z_{pi}\) satisfy
\[
             z_j:=\Pi_{H_j}z\in W_j,\qquad
             \|z_j\|\le C_A E_j^{-A}\quad(A>0),                 \tag{RD2}
\]
uniformly in all low indices and large \(R\). Indeed the projection of an active low-high column belongs to \(W_j\) by definition, and each residual mask is a scalar on \(H_j\). The rapid estimate follows from (FE2) and (FE8), including the zero residual for unobserved low inputs against the first block. The secondary target tuple is
\[
    B^p=V_0^{-1}(A^p_H-U_0 A^p_H U_0)V_0^{-1},
    \qquad A^p_H=\Pi_H A^p|_H .
\]
Thus every shell block \(B^p_{jk}\) acts from \(W_k\) to \(W_j\) and is zero on \(H_k\ominus W_k\), by symmetry. The same holds for \(A^p_H\).

We seek a counting-space isometry \(Q\) with small symmetric motions \(S_a\) and a tuple \(D_p\) acting within individual cells, satisfying
\[
       S_aQ=QK_{\sigma_a}|_H,\qquad Q^*D_pQ=B^p,\qquad
       S_a\ge0,\quad \|S_a\|\le C e^{-cR}.                       \tag{RD3}
\]
The motion support must join equal or sup-neighboring cells of \(\mathbb Z^3\) away from the root. The number of high slots per cell must be bounded independently of the shell and at most polynomial in \(R\). We require (FE14) for the family in (RD2). Finally, writing \(\mathcal C=\operatorname{conv} f(Y)\), the tuple in each cell should have a finite positive operator decomposition
\[
            \sum_\nu G_\nu=I,\quad G_\nu\ge0,\qquad
            D_p=\sum_\nu d_{\nu,p}G_\nu,\quad
            d_\nu\in(1+2\delta)\mathcal C .                      \tag{RD4}
\]
The alphabet can be the same for all cells and cutoffs. In FE only diagonal tuples were needed, but its conditional law works on (RD4) by linearity, as verified below.

## 3. One shell and exact recovery at the terminal rows

Fix a small \(\epsilon_1>0\) independent of \(R\). For a nonempty shell \(j\) put \(E=E_j\) and denote its spectral coordinates by \(i\). There is an FS isometry \(Q_j\) with two commuting symmetric positive semidefinite motions \(J_{j,a}\) of norm \(\le C e^{-cE}\) intertwining the respective heats. Its slots have indices
\[
       w=(c,r,v),\quad 0\le c<E,\quad 0\le r,v\le C_1 E,\qquad
                                    t(w)=\max(r,v).
\]
Here \(r\) is the zero-based Jacobi row and \(v\) the depth in the second generator. The coordinate displacement of a nonzero motion entry is bounded in terms of the fixed data. An edge between copy \(0\) and any positive copy has \(t\ge E-C_2\) at both ends. For a fixed \(q=2L_0\), one may use the terminal set \(c=v=0,\ r<q\), omitting any absent slots. Write \(R_j\) for the restriction of \(Q_j\) to these terminal slots. We need two conclusions
\[
 \begin{split}
       &R_j^* C_j=\iota_j:W_j\hookrightarrow H_j,\qquad
                                      \|C_j\|\le1+\epsilon_1,\\
       &|(Q_j z)_w|\le C\|z\|
          \left(\mathbf1_{\{c=0,\ r<q,\ v\le E\}}\rho^v
                                  +e^{-c_3 E}\right)
                                      \qquad(z\in W_j) .           \tag{RD5}
 \end{split}
\]
All constants are uniform in \(j\). The symbols \(C_j\) in this display denote maps from \(W_j\) to the terminal coordinates.

Here are the changes in [FS, Sections 4–6](four_sharp.md) giving (RD5). In the second-generator path replace \(\rho^v\) by \(p_0=1,\ p_v=\epsilon_2\rho^v\) for \(v\ge1\), and the quotient \(\rho\) in (F5) by \(p_v/p_{v-1}\). The first row of the recurrence and the interior equations for \(p_v y_v\) give
\[
     p_{v+1}^2(y_v-y_{v+1})
             =\vartheta\sum_{u=0}^v p_u^2y_u,\qquad
     \vartheta=e^{-\sigma_2\lambda_i+\sigma_* E/2}.
\]
At length \(l_E=C_0E\) the total drop is bounded by
\(C\epsilon_2^{-2}l_E\rho^{-2l_E}e^{-\sigma_* E/2}\), hence by \(C e^{-c E}\) after choosing \(\rho\) sufficiently close to one. The length constant \(C_0\) depends only on the fixed dimension and seed counts in FS1, and may be chosen first. The positive endpoint adjustment remains that of (F5) since the final quotient is still \(\rho\). The normalization \(F_i\) of the terminal component therefore satisfies
\[
              (1+\epsilon_1)^{-1}\le
           \left(1+\epsilon_2^2\sum_{v\ge1}\rho^{2v}\right)^{-1/2}
                                         \le F_i\le1
\]
by taking \(\epsilon_2\) sufficiently small. It depends only on the energy in this shell. The norm bounds and the layer changes in FS are unchanged up to constants. Using shifted rather than unshifted energy costs at most a factor \(e^{\sigma_a}\) in the heat bounds.

Use as seeds in (F4) an orthonormal basis of \(W_j\) and its image under \(F^{-2}\), with \(F=\operatorname{diag}(F_i)\). This is at most \(q\) vectors. Their projections at any occupied energy span \(Z_\lambda\), since every band pair reaching that energy is in \(W_j\) after shell projection. Thus the Gram and rank arguments of FS apply, including the small single-copy case. At \(v=0\), the FS map is \(O_j F\) for an isometry \(O_j\) given by the split weights and orthogonal frame changes. The vectors \(O_j F z\) and \(O_j F^{-1} z\) for \(z\in W_j\) are supported entirely in the stated terminal slots. This follows from equality of the initial coordinates of all seeds and the rotation of the common copy direction to copy zero. Hence \(C_j z=O_j F^{-1}z\) restricted to the terminal slots gives the first identity of (RD5). The bound on \(Q_j z\) follows from (F7) applied to the basis of \(W_j\) and the bounded size of this basis. All size bounds of FS depend on \(q\), fixed here before \(R\).

## 4. A local construction for a countable set of partners

For a fixed shell \(j\) and one orientation choose an arbitrary set of partner labels \(k\ge J\) and nonnegative weights \(b_{jk}\) with finite sum. Use \(\alpha_k=\sqrt{b_{jk}}\), omitting zeros. One could place a copy of \(Q_j\) with amplitude \(\alpha_k\) for each such \(k\). We now compress those copies while keeping every terminal coordinate separate.

Take a fixed integer \(H_0>q+C_2+2\), and set \(M=16H_0\). For \(0\le t<H_0\), partition the nonnegative integers into singletons. At \(t\) in
\[
        H_0 2^h\le t<H_0 2^{h+1}\qquad (h\ge0)
\]
partition them into aligned intervals of length \(s=2^h\). For each nonempty group \(G\) of present labels in such an interval let \(\alpha_G=(\sum_{k\in G}\alpha_k^2)^{1/2}\). Use the matrix \(L_t\) with one row \((\alpha_k/\alpha_G)_{k\in G}\) supported on that group. It is a coisometry from the full partner coordinate space to the current group coordinates, and \(L_t^*L_t\alpha=\alpha\). For each FS slot \(w\), apply \(L_{t(w)}\) to its copies. Write \(L\) for this direct sum and define
\[
  Q_{j,\mathrm{part}}u=L(\alpha\otimes Q_j u),\qquad
  S_{j,\mathrm{part},a}=L(I\otimes J_{j,a})L^*.                 \tag{RD6}
\]
Consequently the Gram cost is exactly \(\sum_k b_{jk}\) times the identity on \(H_j\). The motions are positive semidefinite with the original norm bound, and intertwining is exact since \(L^*L\) fixes every vector \(\alpha\otimes h\). At the terminal positions the individual amplitudes remain \(\alpha_k R_j\). A possible entry between \(w,G\) and \(w',G'\) requires an original motion edge between \(w,w'\) and at least one common partner in \(G,G'\). The two orientations for \(k>j\) and \(k<j\) will be used as separate summands.

To place the compressed slots, for a group at time \(t<H_0\) put \(Y_G(t)=M k\). At the displayed interval of times let \(a\) be the index of the group interval \([a s,(a+1)s)\), starting at zero, and put
\[
 Y_G(t)=M a s-\mathbf1_{\{a\ {\rm odd}\}}
                \left\lfloor\frac M{H_0}(t-H_0s)\right\rfloor .
\]
Each odd interval moves to the start of its preceding even interval before they combine. For any fixed \(k\), the displacement of the group containing \(k\) per time increment is bounded by \(16\), including at the joining time. Also \(|Y_G(t)-Mk|\le 32(t+1)\) for every \(k\in G\).

At fixed \(t=\max(r,v)\) enumerate its perimeter coordinates with
\[
             h(r,v)=t+v-r\in[0,2t].
\]
This is one-to-one on the perimeter and Lipschitz in the two inputs. The raw address in the orientation \(k>j\) is
\[
 \begin{split}
       x&=M j+
             \begin{cases}\min(t,E_j),&c=0,\\ E_j+c,&c>0,\end{cases}\\
       y&=Y_G(t)+h(r,v),\qquad z=t.                            \tag{RD7}
 \end{split}
\]
In the orientation \(k<j\) exchange \(x,y\). On an edge the displacement in \(x\) is bounded even at a change from copy zero, by the lower bound on \(t\) there. The common partner on a possible edge gives bounded displacement in \(y\) by the time estimate. The third coordinate is Lipschitz.

Multiplicity is uniformly bounded. At fixed third coordinate \(t\), the first coordinate for \(c=0\) increases strictly with \(j\), and the intervals for \(c>0\) on successive shells are disjoint, with the copy determined by \(x\). Thus there are at most two choices for \(j,c\). The intervals of possible \(y\) have length at most \(2t\). For \(t\ge H_0\) the starts for even groups have spacing \(2Ms\), and the starts for odd groups have the same spacing. Since \(2t<4H_0s\), at most one group of either parity is possible. At smaller time the singleton starts have spacing \(M>2t\). The perimeter index then determines \(r,v\). The exchanged orientation costs only a factor two.

Divide all three coordinates by \(M\), taking floors. For a terminal row with \(t=r<q\) and \(v=0\), the two sides of a pair \(j<k\) are both at the raw tile \((j,k,0)\). This exact coincidence is used below. Further integer coarsening preserves it. For an individual shell without partners use (RD7) with a single dummy partner \(0\) and no coordinate exchange. To make all terminal slots of a group of at most \(2T\) consecutive shells coincide, replace \(M j\) in the first coordinate by \(M j_0\) where \(j_0\) is its group start. This costs at most \(2T\) in multiplicity per family for copy zero. For positive copies the intervals stay disjoint within each group and successive groups with nondecreasing starts. A bounded number of overlapping group families can be separated into disjoint families or charged a constant multiplicity.

## 5. Assigning the multiplier tuple

Use the finite alphabet \(g_s\in(1+\delta/4)\mathcal C\) whose convex hull contains \(\mathcal C\), and \(\kappa>0\) with \(\pm\kappa e_p\in\mathcal C\), as in FE. Choose \(\epsilon_1>0\) small enough that
\[
             (1+\epsilon_1)^2\le2,\qquad
             \frac{(1+\epsilon_1)^2(1+\delta/4)}{1-\delta}
                              \le 1+2\delta .
\]
The strict margin at \(\epsilon_1=0\) follows from \(\delta<1/8\).

First divide the main term among overlapping groups, exactly as in FE Section 5.1. For \(j-J=aT+k\), \(0\le k<T\), use the unit vector
\[
       w(j)=\cos(\pi k/(2T))e_a+\sin(\pi k/(2T))e_{a+1}.
\]
In group \(a\) use one independent FS array per participating shell with amplitude \(\sqrt{1-\delta}\,w_a(j)\). There are at most \(2T\) consecutive participating shells, and each shell participates in at most two groups. Use the group layout at the end of Section 4. Its terminal rows together carry the operator
\[
                 D_p=\frac{1}{1-\delta}\,
                 C\big(\Pi_{W}M_{f_p}|_W\big) C^*,\qquad
                 W=\bigoplus_{w_a(j)>0} W_j,\quad C=\bigoplus_j C_j .
\]
This has (RD4). Indeed on \(W\) compress the multiplication operators of barycentric coefficient functions of \(f\) with respect to the finite alphabet, obtaining positive effects \(G_s\) summing to \(I_W\). One can choose barycentric coefficients by the first simplex containing each point. Use the effects \(C G_s C^*/(1+\epsilon_1)^2\) and give their positive deficit the zero tuple. Their alphabet is \((1+\epsilon_1)^2 g_s/(1-\delta)\), within the required enlargement. Put zero on every other slot of the group.

By (RD5) the summed contribution on block \(j,k\) is \(\langle w(j),w(k)\rangle A^p_{jk}\). The total Gram cost of these groups is \((1-\delta)I_H\). Write the remaining blocks as
\[
                 D^p_{jk,\mathrm{err}}
           =B^p_{jk}-\langle w(j),w(k)\rangle A^p_{jk}.
\]
They vanish at \(j=k\). The norms at adjacent indices are at most
\[
         \|f_p\|_\infty\left(
              \frac{(\pi/(2W_0))^2}{2\sin^2\theta_0}
                        +1-\cos(\pi/(2T))\right),
\]
where \(W_0\) is the number of mask increments in FE and \(\theta_0\) the fixed initial angle. For \(|j-k|\ge2\), for each \(A>0\),
\[
               \|D^p_{jk,\mathrm{err}}\|
                         \le C_A E_{\max(j,k)}^{-A}.             \tag{RD8}
\]
These are (FE2) and the scalar mask bounds. Both blocks still act only between \(W_k\) and \(W_j\).

For each \(p\) independently and each pair \(j<k\) with nonzero discrepancy take
\[
         b^p_{jk}=b^p_{kj}
            =\frac{(1+\epsilon_1)^2}{\kappa}
                                  \|D^p_{jk,\mathrm{err}}\| .
\]
Choose \(W_0,T\) sufficiently large and then \(R\) sufficiently large that \(\sum_{p,k\ne j} b^p_{jk}\le\delta/2\) for every \(j\). This follows from the adjacent estimate and the summable tails in (RD8), including the at most \(j\) smaller partners of \(j\). For each shell and each \(p\) use (RD6) separately on its two sets of partners. In the shared terminal tile of a pair use a symmetric off-diagonal block with upper-right entry
\[
             X_{jk}=(b^p_{jk})^{-1}
                       C_j\, D^p_{jk,\mathrm{err}}|_{W_k}\, C_k^* .
\]
Here \(C_j\) is applied to the range in \(W_j\). All tuple coordinates except \(p\) vanish. The norm is at most \(\kappa\), so the symmetric matrix \(D_p\) has effects \((I\pm D_p/\kappa)/2\) with tuples \(\pm\kappa e_p\). Different pairs use disjoint terminal slots because the partition is into singletons at the terminal rows. The two amplitudes \(\sqrt{b^p_{jk}}\) and the right inverses in (RD5) give the discrepancy exactly. There is no change of Gram across shells, as both sides use distinct slots.

For each \(j\) put one more copy of \(Q_j\) with amplitude \((\delta-\sum_{p,k\ne j} b^p_{jk})^{1/2}\) and zero multiplier, using the single-shell layout. This completes the identity Gram matrix. The full tuple is the orthogonal sum over groups, contacts and unused slots. Combining equal alphabet values in a cell gives (RD4) for one finite alphabet. Testing on finite shell inputs and passing by continuity proves (RD3).

## 6. Localization, probabilities and mixed words

Use the cell law of FE Section 2 in dimension three with \(9t_0<\min_a e^{-\sigma_a\Lambda}\) for its small fixed parameter \(t_0\). It has \(\pi_x^{-1/2}\le C e^{C'\|x\|_\infty}\). After the division by \(M\) in Section 4, divide the three coordinates further by a large fixed integer \(J_0\), taking floors, and add one to the first coordinate to avoid cell zero. This keeps bounded multiplicity, places every allowed motion edge inside equal or neighboring cells, and maintains every terminal coincidence.

For a merged partner slot \(G\) let \(k_0\) be its least present partner. Its amplitude on \(z_j\) is exactly \(\alpha_G (Q_j z_j)_w\). From (RD8) and the weight budget, for every \(A>0\) there is \(C_A\) such that
\[
           \alpha_G\le C,\qquad
           \alpha_G\le C_A E_{k_0}^{-A}\quad\text{if }k_0>j+1.
\]
The latter bound follows by summing over all \(k\ge k_0\). The radius before coarsening is at most \(C(1+j+k_0+E_j)\) by (RD7) and the displacement of group centers. On the first term of (RD5) this improves to \(C(1+j+k_0+v)\), since \(c=0\), \(r<q\) and \(t\le q+v\). For the group and single-shell layouts the same bounds hold with \(k_0=0\) and a fixed extra constant depending on \(T\). Choose \(J_0\) so large that the inverse mass cost uses at most half the exponential in \(E_j\) and at most half the decay of \(\rho^v\) in these two estimates. The remaining costs are polynomial in \(E_j,E_{k_0}\). They are absorbed by (RD2) and the weight bound just proved, whether \(k_0\le j+1\) or \(k_0>j+1\). The number of slots per cell is bounded independently of \(R\). Consequently
\[
       \sup_{x\ne0,\,z=z_{pi}}
              \|(Qz)_x\|/\sqrt{\pi_x}=O_A(R^{-A})\qquad(A>0).
\]
This is exactly (FE14).

Use [FE, Sections 7–8](five_max.md) at the two auxiliary times. For clarity, on secondary cells the covariance correction \(G\) of FE satisfies \(G\le\delta I\) by the last bound. Write
\(d_\nu/(1-\delta)=r_0\sum_l \beta_{l\nu}v_l\)
with convex coefficients using (FE3), with \(r_0\) denoting its scalar dilation. Also write \(0=r_0\sum_l\gamma_l v_l\) in the same manner. Replace the diagonal formula for the auxiliary matrices in FE by
\[
             H_l=(1-\delta)\sum_\nu\beta_{l\nu}G_\nu
                                +\gamma_l(\delta I-G).
\]
These are positive, sum to \(I-G\), and satisfy \(r_0\sum_l(v_l)_p H_l=D_p\) by (RD4). This verifies both third moments in (FE16) by the original independent sign expansion. It does not require commutation among the effects. The primary covariance estimate remains valid after restriction to active rows, since the omitted inactive low columns are given their original smooth third values. Every product of two observed letters belongs to the active pair space. The high equations on these pairs therefore hold with the common zero-channel defect of FE.

More explicitly, the full high isometry is \((U_0,Q V_0)\). Its heat action on primary slots is diagonal and on secondary slots is \(S_a\). Using the common mean motion on means and the corresponding low heat multiplier times that motion on each low label yields the auxiliary steps \(P_a\). Their row sums follow from preservation of \(1\), and positivity and the common floor follow from the minimum heat density at the two times, the uniformly small low cubature error and the exponentially small high norms times polynomial label bounds. The mean complement, the unobserved low modes, the primary slots and the secondary slots all have strictly smaller norms than the cutoff for each step. The shared isometry \(U\) on \(\mathcal H\) obeys
\[
       P_a U=U K_{\sigma_a},\qquad
       (Uu)(Uv)-U(uv)\in\bigcap_a\ker P_a\quad(u,v\in V),
       \qquad U^*M_{Uf_p}U=A^p .
\]
The latter identity uses (RD3) on high-high inputs, (FE7) on active low-high inputs, and the common cubature on low-low inputs. Thus propagation of each outer pair followed by central-letter pairing gives the five-letter equality.

For a listed time take an ordered product \(D\) of \(k_a\) copies of each \(P_a\), and use \(D^*D\). The auxiliary motions need not commute off \(U\mathcal H\). The stated identities and the strict cutoff norm on the common band complement are preserved, because each auxiliary step is reversible and every product begins with a positive wait. The fixed list retains bounded jumps and a positive floor, with all loops and nearest-neighbor entries positive. Place the common finite conditional outcomes at each cell as in FE Section 8 to obtain the full lattice with the prescribed spacing. This proves RD. \(\square\)

## 7. Limit of this method

The shell rank condition enters at the terminal right inverse \(R_j^*C_j\) in (RD5). Repeating a fixed FS array with scalar weights and merging its copies leaves the linear span of its terminal row functionals unchanged. Thus amplification by repeated partners alone cannot give an arbitrarily high rank there. If the whole active space is cyclic and \(M_f\) has dense range, the ranks in (RD1) equal the active shell dimensions for that probe. In that regime the theorem offers no three-dimensional upper bound.

In fact the escape theorem [TE](mixed_two_escape.md) shows why a full extension of FS by bounded-distance modifications is impossible in general. In FS every transported eigenvector on a shell lives within radius \(O(E_j)\), with pointwise label costs \(O(e^{C E_j})\). The merged copies above introduce unbounded distances for small \(j\) as \(k\) increases, but their weights there decrease faster than every inverse power of \(E_k\). For every fixed cutoff this still gives \(\log^+\|U\phi_i\|_\infty=O(1+\lambda_i)\) on active eigenfunctions. For the cyclic four-dimensional examples of TE, any successful cubic model needs logarithms of size at least order \(\lambda_i^2\) on large sets along some scales. An unrestricted positive construction must allow much larger transported eigenfunctions than this shell array does.

## 8. Other ranks and an explicit comparison with the coefficient test

The same proof gives \(n=r_*+1\) for any fixed rational rank \(r_*\ge2\) under (RD1). Use \(r_*-1\) path coordinates \(v_1,\ldots,v_{r_*-1}\) from FS and multiply their terminal factors in \(F\). Make each factor's inverse norm at most \((1+\epsilon_1)^{1/(r_*-1)}\). Set \(t_0=\max(r,v_1)\), \(t=\max(t_0,v_2,\ldots,v_{r_*-1})\) where \(r\) is still the zero-based Jacobi row. Use this \(t\) for the merging and the first coordinate of (RD7), replace the perimeter label by \(h(r,v_1)\), put \(t_0\) in the third coordinate and append \(v_2,\ldots,v_{r_*-1}\). Exchange only the first two coordinates for the other orientation. The fixed last \(r_*-1\) coordinates determine \(t_0,t\), and the perimeter label is at most \(2t\). Thus the multiplicity and edge estimates are unchanged. The leading localization pays the spatial depth using \(\rho^{\sum_a v_a}\). No change to the conditional equations is needed.

For an actual four-dimensional instance satisfying RD while violating (S2) of TS, take [FSI, parameter \(s=3\)](four_sharp_inverse.md). Translation by \(\pi\) in the first factor descends to an isometric involution negating the sole first probe \(F\). The pair space is the sum of its even part and the line spanned by \(F\). On every sufficiently high shell the incoming range of the compressed multiplier is therefore spanned by \(\Pi_{H_j}F^2\), with shell rank at most one. On the other hand for each fixed \(R\) above \(1+\lambda_F\), the numbers \(d_\mu(R)\) of (S1) dominate \(\|\Pi_\mu F^2\|_2\) at every shifted energy \(1+\mu\ge R\). By (I1) at \(s=3\), the count of these numbers exceeding \(e^{-u}\) grows at least as \(c u^3-O_R(1)\). This violates (S2). The active count through energy \(E\) is comparable to \(E^{3/2}\), beyond the linear count criterion as well. In this involutive example one can alternatively enforce the odd identities directly by the sign symmetry of the conditional labels. No sharp third-coordinate lower bound at rank two is inferred from the example.

The [finite diagnostic](focus_rank_dilation_checks.py) enumerates 1,109,356 sample slots of (RD7) over five dyadic scales in both orientations. The maximum observed multiplicity was two per orientation. The largest change of the group center in one time increment was 16, including changes of interval size. For 29 partners and 67 layers the weighted compression in (RD6) had Gram and intertwining residuals below \(1.3\cdot10^{-14}\) in Frobenius norm. The diagnostic tests the merger and geometry separately from the analytic infinite-shell proof.

An [independent transfer argument](focus_rank_dilation_transfer.md) gives precise obstructions to changing the original FS model by a positive dilation or a spatially local linear intertwiner.
