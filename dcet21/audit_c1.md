# AL1. Review of time transfer in one dimension

## 1. The starting split and its uniform estimates

Use the notation of [C1](cubic_line.md) and the signed witness of [D2](../dcet2/dimension_arrays.md) in dimension one. Fold the original line onto the nonnegative integers, keeping all coincident slots distinct. This at most doubles occupancy. Let \(L\ge1\) be an integral bound on jumps of \(S\), and let \(k_0\) bound the number of different energies occurring at a folded address. With \(q=m(m+1)/2\), the dimension per active energy is at most \(q\). Indeed an unordered pair test suffices and the corresponding spectrally projected columns span each active energy.

For one energy the components at breaks greater than \(2L\) have disjoint enlarged neighborhoods for every resulting action by \(S\). Thus \(SQ_c=\tau_\lambda Q_c\) with zero extensions, including rows where the original packet is zero. Distinct components of the same energy are orthogonal by their disjoint support. Different energies are orthogonal even at overlapping supports by the self-adjoint eigen-equation for the same \(S\). Consequently \(Q_c^* Q\) is \(G_c\) on its own energy and zero elsewhere. Applying \(Q_c^*\) to \(Sd=QTZ\) proves (C1.2), since \(\tau_\lambda>0\). This division is an identity, with no norm estimate depending on its inverse.

When \(G_c\) is singular use the inverse square root on \(\operatorname{ran}G_c\). Then
\[
             q_c^*q_c=I,\qquad q_c^*d=G_c^{1/2}Z_\lambda=z_c .
\]
In particular the squared norm of the columns of \(q_c\) is exactly one. The matrix \(q_c^*d\) only sees the tail \(x\ge a_c\), so (C1.3) follows from summing the squared exponential bound on \(d\). After choosing an arbitrary orthonormal scalar basis on this range and precomposing on each component by \(G_c^{1/2}\), the squared Gram sums at each original energy are \(I\). This is true also with infinitely many components, since the positive Gram sum converges by the original isometry. The normalized \(q_c\) together form an isometry on the resulting enlarged scalar space, a fact stronger than isometry on the original inputs alone.

At a fixed integer \(x\), every component interval containing \(x\) has a nonzero original cell at distance at most \(2L\). One explicit direction count is
\[
                            D=q(4L+1) k_0 .
\]
In particular there are at most \(D\) directions starting at \(x\), and at most \(D\) directions passing through any edge between successive cells. This covers infinite intervals. Directions belonging to different energies in one chain of overlaps can be arbitrarily numerous. No bound on such a chain follows from local incidence. Only the above per-address bound will be used.

For \(1\le j\le D\) the row sum in (C1.4) is indeed \((S^j d)_u\), since the preceding scalar enlargement intertwines \(T\). A power \(S^j\) has fixed propagation \(\le DL\) and uniformly bounded norm for these finitely many \(j\). Restricting \(d\) to this fixed neighborhood gives the common exponential estimate. The rows here include **every** direction of the original witness, even a direction to be discarded at the auxiliary cutoff. Omitting such directions before interpolation could destroy the cancellation.

## 2. Avoiding arbitrary close energies at the auxiliary boundaries

One can pick the lower shifted cutoff \(R\) in each sufficiently late interval \([N,N+1/4]\). The number of ambient shifted energies in a unit enlargement is \(O(N^{d/2})\) by the coarse Weyl bound. Deleting intervals of width \(N^{-d/2-2}\) about them leaves a nonempty open set for large \(N\). Choose \(R'\) separately inside \([2R,2R+1]\) by the same procedure. This avoids all shifted energies uniformly by a reciprocal power and works for arbitrarily large **clusters** of near-coincident levels. Those clusters are never required to have a global cardinality bound.

In the sorted list at one slot, a group built at gap \(e^{-\beta x}\) has diameter at most \(D e^{-\beta x}\). The interval of a nonsmall group is separated from zero and all exterior nodes by at least the chosen gap. A smooth cutoff constant on that interval with a transition of half the gap on both sides has derivatives through order \(D\) bounded by \(C e^{D\beta x}\). Polynomial interpolation on the original distinct nodes together with zero has degree through \(D\), zero constant coefficient and this same coefficient bound up to a fixed factor by divided differences. Inserting (C1.4) yields a positive exponential rate \(c-D\beta\), uniform in every local node spacing. If \(x>C_0R\) the lower gap across either auxiliary boundary is at least \(c_1R^{-C_2}e^{-s(2R+2)}\). Taking \(\beta C_0>2s+1\) excludes any such crossing for large \(R\). Thus a retained nonsmall group has a single mask value, and (C1.5) survives the mask.

For the small groups at large \(x\), every half-time multiplier is at most a fixed constant times \(e^{-\beta t_*x/(2s)}\). At \(x\le C_0 R\) all retained directions may instead be treated as small, since they have half-time multiplier at most \(e^{-t_*(R-1)}\le e^{t_*}e^{-t_* x/C_0}\). For the remaining groups the heat differences have uniform exponential decay with rate at least \(\beta\min(1,t_*/s)\) by the power functions on \([0,1]\). Here \(t_*>0\) is the least preliminary half-time of the fixed list. None of these statements controls a limiting list containing zero.


## 3. The Gram completion on infinitely many intervals

Use each retained nonsmall group as one row, without the optional decomposition into conformal circuits. This convention matters for the statement that every column of \(A\) has norm exactly one. A conformal split of one coefficient into several terms preserves its absolute sum but need not preserve its squared sum. The argument in C1 §5 explicitly returns to unsplit groups, so the claimed identity there holds. Even for the optional split the bound \(\|A\|^2\le D\) would suffice after using the resulting actual Gram. In the unsplit version each retained column entry occurs exactly once. There are at most \(D\) physical entries in any new row and a bounded number of rows per original cell, including the small singletons.

With \(\theta^2D<1/4\) and \(\sum_xw_x^2<1/4\), the target Gram \(C=I-\operatorname{diag}(p_i)-\theta^2 A^*A\) satisfies \(\tfrac12 I\le C\le I\). Order by the left endpoints \(a_i\). Ties are finite and may be ordered arbitrarily. If \(i<j\) and \(C_{ij}\ne0\), there was a common unsplit row at some \(x\ge a_j\). Therefore \(a_j\in I_i\), and the corresponding half-time multipliers differ by at most \(C_1 e^{-\gamma a_j}\). This is an estimate on pairs occurring in **one row**, not an assertion that all energies of a connected overlap component have comparable multipliers.

Take a finite leading restriction and eliminate from the largest index downward to obtain \(C_N=R_N R_N^*\) with \(R_N\) upper triangular and positive diagonal. A nonzero off-diagonal entry created by eliminating \(k\) has two earlier endpoints \(i<j<k\) whose intervals both contain \(a_k\). Then \(I_i\) contains \(a_j\). Concatenating the two earlier paths gives a walk between \(i,j\) with all interior indices greater than \(j\). Deleting cycles yields a simple path with that property. This verifies the fill statement by induction for every finite factor. Charge each original edge on that path to its endpoint of greater index. All charged indices are at least \(j\), each is charged at most twice, and at most \(D\) have a given left endpoint. Thus the heat difference along even an arbitrarily long fill path is bounded by
\[
                2 D C_1\sum_{x\ge a_j} e^{-\gamma x}
                    =\frac{2 D C_1}{1-e^{-\gamma}}e^{-\gamma a_j}.
\]
Every row \(j\) of \(R_N^*\) is supported on the at most \(D\) directions whose intervals contain \(a_j\). The upper triangular factor \(R_N\) itself may have many entries per row. Its row count is not used as a local slot bound.

Both \(R_N\) and \(R_N^{-1}\) have the stated uniform operator bounds by the spectral bounds on \(C_N\). Take entrywise subsequential limits on all finite positions. Boundedness follows by testing finite input and output vectors. A product entry of two upper triangular operators uses only indices between its two endpoints, so both inverse identities survive in the limit. For the Gram, the off-diagonal corner at a split \(k<N\) is
\[
        (C_N)_{1:k,k+1:N}
             =(R_N)_{1:k,k+1:N}(R_N)_{k+1:N,k+1:N}^* .
\]
The inverse of the trailing factor has norm \(\le\sqrt2\) by triangular inversion. Hence for each fixed row \(i\le k\) the tail norm of \(R_N\) is bounded by \(\sqrt2\|\mathbf1_{>k} C e_i\|_2\). This goes to zero as \(k\to\infty\), uniformly in \(N>k\). Rows therefore converge in \(\ell^2\), proving the full Gram identity. This checks the only place in the passage to an infinite upper triangular factor where a naive entrywise limit would not suffice. The bounds and support conditions persist even with unboundedly many energies in a connected interval family.

## 4. The pair columns and the order of the constants

For a nonsmall first row the required pair value means exactly the row of **\(\theta A\)** applied to \(\zeta\), including its amplitude \(\theta\). Denote its entire matrix, completed by zero on small first rows, by \(d'_{\rm first}\). C1.5 gives exponential localization of its entries. The equation
\[
         R_0h=(I-\operatorname{diag}p_i)\zeta
                              -\theta A^*d'_{\rm first}
\]
has exponentially small right side at each origin \(a_i\). Indeed C1.3 bounds the first term and the second uses Cauchy–Schwarz on the unit column supported in \(x\ge a_i\). For any exponentially bounded sequence \(g\) with \(\|g_i\|\le C e^{-\gamma a_i}\), the inverse estimate is
\[
      \|(R_0^{-1}g)_j\|
       \le\sqrt2\left(\sum_{i\ge j}\|g_i\|^2\right)^{1/2}
       \le C\sqrt{\frac{2D}{1-e^{-2\gamma}}}\,e^{-\gamma a_j}.
\]
This also applies to \(C\zeta\), since the nonsmall rows of \(A\zeta\) are localized while the small part of the Gram is diagonal with entries at most one. Thus \(R_0^*\zeta=R_0^{-1}C\zeta\) has the same type of bound. These facts verify \(V^*d'=\zeta\) and the requisite uniform tail at all triangular correction rows.

For clarity on the cuts and free parameters, one possible order is as follows.

1. Fix the signed witness, \(D\), the finite preliminary half-times and their minimum \(t_*>0\). Choose \(\beta\) for local interpolation and \(C_0\) for the boundary protection.
2. Fix \(\theta\) from \(D\). Work temporarily with all \(\alpha,\xi>0\) satisfying \(\sum_{x\ge0} w_x^2<1/4\). The Gram and inverse bounds are uniform over those choices. For all allowable sine masks \(|v_i|\le1\), all estimates thus far are uniform, since the masks enter local cancellation by one constant per nonsmall group.
3. The ordinary rows of \(V U_t-B_t^0V\) have a uniform spatial exponential rate by the row heat differences and the fill bound. The pair columns on a nonsmall row use the same differences, since their \(d'\) equals the full weighted row applied to \(\zeta\). At small rows one uses the absolute heat decay. At a triangular row subtract \(e^{-t\lambda_j}(R_0^*\zeta)_j\) and insert it again. The first difference uses C1.10 and the row norm bound, the remainder the separate estimates on \(h_j\) and \((R_0^*\zeta)_j\). All padding discrepancies vanish exactly, including the extra \(q\)-slot group because its initial diagonal action is zero. The separate half-time estimate \(C e^{-t_*(R-1)}\) is uniform since the enlarged rows, \(h,\zeta\), and padding are bounded uniformly. Taking the geometric mean gives C1.11 with one \(\epsilon>0\) independent of \(\alpha,\xi,R\).
4. Now choose \(\alpha<\epsilon/4\) and \(\xi\) satisfying the square bound. Fix the mean-motion parameters, primary angle and conditional law bounds as in [AT5 §3](audit_ct.md), then the fixed cell grouping factor, then the large-mark size and the final auxiliary cutoff. The dependence of the first-family tuple bound on the smallest sine, \(\theta\), incidence and fixed grouping is harmless. The primary term entering this bound vanishes on the rare states. The mean-cell gap and conditional noise may depend on the preliminary list. There is no implicit uniform estimate in \(t_*\) as it tends to zero.


## 5. The initial and terminal conditions for the line current

All skew matrices \(D_x\) act on the same direct sum of the retained scalar directions and the \(q\)-dimensional pair column space. Their norm sum converges absolutely by C1.11 and the uniform row bounds. The identity \(V^*d'=\zeta\) gives
\[
      M^* V U_t[I,\zeta]=[I,\zeta]^* U_t[I,\zeta] .
\]
This is symmetric, and the initial diagonal action is symmetric as well. Thus \(\sum_xD_x=0\). For the oriented edge put
\[
      F_x=F_{x,x+1}=-\sum_{y>x}D_y=\sum_{0\le y\le x}D_y .
\]
The missing initial incoming edge has current zero. More strongly \(F_x=0\) for \(x<a_*\) by the prefix formula. At infinity \(F_x\to0\) exponentially by the tail formula. The difference \(F_x-F_{x-1}\) is exactly \(D_x\), including at \(x=0\) and \(x=a_*\). A finite intersection of two column intervals also has zero outgoing current at its right endpoint, by the same tail formula for that entry.

Let \(P_x\) project onto the incident columns, using interval \(I_i\) for direction \(i\) and \([a_*,\infty)\) for each pair column. The support of \(D_x\) is within \(P_x\) on both sides. For a nonzero matrix entry of \(F_x\) the corresponding entry of \(D_y\) is nonzero at some \(y\le x\) and some \(y>x\). Thus each of the two intervals involved contains both neighboring integers. This proves
\[
              F_x=P_xF_xP_{x+1}=P_{x+1}F_xP_x,
\]
and also both two-sided supports on the intersection. In particular a shared pair column does not require allocating a separate slot for each of the arbitrarily many directions crossing it at different locations.

In the inverse calculation \(J_xM_x=P_x\), **not** the identity on the full infinite input. This is sufficient. The above support gives \(M_x^*J_x^*F_{xy}J_y M_y=F_{xy}\). The factor \(1/2\) in the off-site correction supplies exactly the prescribed skew part at \(x\) since the current entries are skew matrices. For the remainder one has \(N'_x=N'_x P_x\) and \(M_x^*N'_x=(N'_x)^* M_x\). Thus
\[
       (N'_xJ_x+J_x^*(N'_x)^*-J_x^*(M_x^*N'_x)J_x)M_x=N'_x .
\]
Its norm is at most \(3\|J_x\|\|N'_x\|\) since \(M_xJ_x\) is an orthogonal projection. The prescribed padding rows give \(\|J_x\|\le C_\xi e^{\alpha x}\) uniformly, using only the at most \(D\) incident rows of \(\zeta\) and the \(q\) extra slots. With \(\epsilon>4\alpha\) the corrected norm is \(O(e^{-\epsilon R})\), up to decreasing the rate to include the original heat. The same proof applies if a position between finite intervals has no spectral incidence and only the extra pair rows. The empty high space is handled separately by cubature.

## 6. Reassembly and conclusion

Let \(B\) denote the isometric embedding of the original retained high space into the scalar directions by the component square roots. Then \(\zeta=B V_0 Z_H\), where \(V_0\) is the sine mask and \(Z_H\) the retained pair projection on original energies. This identity follows because the mask is scalar at each energy. It gives the two equations
\[
         (VB)^*d'=V_0 Z_H,\qquad
         S_t d'=V B e^{-tL} V_0 Z_H .
\]
The first family has amplitude \(1/\sqrt2\), so using \(d'/\sqrt2\) contributes exactly half the required secondary compression. The two private families supply the two remaining quarters. The multiplier lift only uses the first rows of \(\theta A\). It can divide by the sine separately on each nonsmall group or singleton because the auxiliary boundaries were protected. The original normalized directions cancel against \(G_c^{1/2}\) on reassembly. Row recovery and its transpose have uniformly bounded norm by the fixed local counts and the positive minimum sine. Thus the high-high tuple is exactly the one of [CT §4](cubic_time.md). For unobserved active low inputs only the first private compression is needed. The altered upper primary boundary \(R'\in[2R,2R+1]\) retains polynomial primary size and keeps all unobserved nonprimary outputs at shifted energy at least twice that of each low input.

The minimum origin \(a_*\) tends to infinity as \(R\to\infty\) unless the active spectrum is finite, since every fixed prefix sees only finitely many energies of the original witness. Map the folded first family to \(1+\lfloor x/J\rfloor\) for fixed large \(J\). Its displacement is at most one, and its original localization absorbs the inverse cell mass factor once \(J\) is fixed large enough. The total normalized coefficients per cell from this family are \(o(1)\). The private families have the rapidly small cross estimate and the diagonal high trace bound of [AC5](audit_early.md). The first-family occupancy is uniform and its entire high step has exponentially small norm. Hence the stochastic completion gives the full cutoffs and positivity as in AT5. Squaring retains the common null directions and all required fifth compressions. Full-line placement follows by using the mean motion and conditional alphabet also on the negative half of the final cell lattice, with no first-family channels required there.

**Verdict.** C1 passes. No restriction on the size of a spectral packet, the rank of a connected overlap family, or any spectral gap is needed. The uniform constants depend on the given D2 witness and prescribed finite list. The equivalence at time rank at least two uses the prior D2 necessity. At rank one only the sufficiency direction follows by this argument. The one-centered-mode case uses the complete scalar law for infinite square spectrum, and exact cubature for finite square spectrum.
