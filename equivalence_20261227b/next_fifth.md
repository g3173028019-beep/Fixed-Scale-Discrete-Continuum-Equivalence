# Positive probability floors, higher compressed moments and the cubic profiles

**Theorem NF.** In [XP](extended_profile.md) the full classification of extended smoothing profiles on the [RX four-torus](focus_rank_metric_example.md) remains valid **with a common strictly positive floor on all nonzero transition probabilities**. The threshold at each finite point is still attained. The steps can commute, be positive semidefinite, and have the full cutoffs, loops and nearest neighbors on the entire cubic lattice at the prescribed spacing.

Moreover, for any \(\varepsilon>0\) and integer \(k\) one can impose, on this single realization, all the following inequalities. Take an orthonormal real tuple \(f=(f_1,\ldots,f_m)\) of the nonconstant band letters, \(g=Uf\), and let \(E\) project onto the smooth propagated pair space \(\mathcal H_2\). For every monomial \(F\) of degree at most \(k\),
\[
        \left\| U^*M_{F(g)}U
                  - E M_{F(f)}|_{\mathcal H_2}\right\|<\varepsilon .
                                                               \tag{NF1}
\]
The equations for degree zero and one are exact. Every value of the observed tuple \(g\) is within \(\varepsilon\) of \(f(Y)\), so in particular every real linear combination with unit coefficient vector has supremum at most its smooth supremum plus \(\varepsilon\). Any finite collection of continuous functions of the tuple can be used in (NF1).

These assertions hold even when \(Ue^{-sL}\) is unbounded into every \(L^p,\ p>2\), at every finite time \(s\). Thus neither a positive entry floor nor arbitrarily accurate operator-norm agreement of prescribed higher compressed moments forces a finite smoothing profile. The jump bound and the entry floor belong to the resulting comparison and may vary with the requested accuracy. Section 5 proves why fixing the geometric constants changes the approximation question. Exact agreement for just one quadratic combination on RX is impossible on **any** atomic space.

## 1. The extra high groups

Use the positive generators \(\tau_1,\tau_2\) of [FMU](five_mixed_upper.md), \(\tau_*=\min \tau_i\), and the usual [FE](five_max.md) cell law on \(\mathbb Z^3\)
\[
                \pi_z=\pi_0 e^{-2\gamma\|z\|_\infty},
                \qquad \gamma=-\tfrac12\log(t^2/26)>0 .
\]
All neighboring mass ratios are now uniformly bounded in both directions. The ordinary FE mean step has a positive probability floor. The new argument concerns the extra high groups, where XP used arbitrarily steep mass changes. Here two sets of rows travel separately until they can mix in a small region. The geometry of that operation is given explicitly in Section 2.

Take the lines \(\ell_j(x)=b_jx-a_j\) of (XP2), with \(x=1-2/p\). We may take \(b_j>0\) throughout. Indeed the profile has a strictly positive linear lower bound \(cx\), so the zero lines can be replaced by \(cx\), and lines of zero slope are superfluous. The construction allows \(b_j\to\infty\) without a uniform bound on the slope. Fix the auxiliary dyadic cutoff \(R\) of FE sufficiently large, with the parameters in Section 4 chosen before it. The high active count on RX is \(O(1+E')\) through energy \(E'\). Use the low, primary and secondary channels, taper masks \(U_0,V_0\), secondary targets \(B^p\) and list \(\mathcal Z\) of [EM, Sections 2–3](end_metric.md). Take \(q\ge1\) an upper bound on the size of this list, \(q=O(R)\). Keep the complete low space for the heat density. Inactive low inputs require no secondary corrections, as in EM.

For each group suppress the index \(j\) temporarily and write \(L=L_j\). Choose \(K\in\mathbb N\) with \(K\tau_*/4>b_j+2\), and set
\[
                   m_0=qK(K+1)/2,\qquad N=m_0+1 .
\]
These are fixed before taking \(L\) sufficiently large. Choose \(N\) active real modes from (EM4) in \([L,L+L^{2/3}]\), above the primary taper. The linear counting asymptotic with \(O_R(\sqrt L)\) remainder guarantees them. Choose successively disjoint groups with \(L_j\ge R+j\). Put
\[
   D_i=\epsilon_1 e^{-a_j L-L^{9/10}}
       \quad(i\text{ in group }j),\qquad
        D_i=0\ \text{otherwise},\qquad C_1=(I-D^2)^{1/2}.
\]
Here \(0<\epsilon_1<1/2\) can be taken as small as necessary. As in XP and EM, use
\[
                   Qh=(Q_1 C_1 h,Q_2 D h).
\]
The ordinary FMU main component \(Q_1\) takes targets \(C_1^{-1}B^p C_1^{-1}\) and prescribed inputs \(C_1z\), \(z\in\mathcal Z\). It can be grouped into cells with first coordinate positive, with individual supremum bound \(C_{\rm mod} e^{c\lambda_i/2}\) by (EM6). The added isometry \(Q_2\) on the selected groups has zero multiplier tuple and occupies negative first coordinates. The combined isometry gives the exact required compression. Both weights commute with the two smooth heats.

Use a common integer path length \(l\asymp_j L\) on each of the two coordinates of all \(N\) inputs of this group. The exact length will be chosen below. In (U3) of FMU take the constant path profile \(p_v=1\), the scale \(\eta=e^{-\tau_*L/2}\) and desired unscaled eigenvalues \(\vartheta_{a,i}=e^{-\tau_a\lambda_i}/\eta\). The recurrence is \(y=\mathbf1-\vartheta_{a,i} T y\), where
\[
                  (Ty)_v=\sum_{h=0}^{v-1}\sum_{r=0}^h y_r .
\]
Since \(\|T\|_\infty=l(l+1)/2\), the product \(\vartheta_{a,i}\|T\|_\infty\le e^{-\tau_*L/3}\) for large \(L\). Thus \(1/2\le y_v\le1\), by the recurrence and its finite inverse. At the end take \(d_{a,i}=\vartheta_{a,i}+y_{l-1}/y_l-1\in[0,1]\) as in FMU. The motions scaled by \(\eta\) are positive semidefinite of norm at most \(5\eta\). The product \(F_i\) of the two normalizing factors satisfies
\[
                           (l+1)^{-1}\le F_i\le1 .
\]
The two directions commute by the tensor construction. At depths \(v_1,v_2\in\{0,\ldots,l\}\), the product of the two \(y\)'s agrees up to \(e^{-K\tau_*L/4}\) with a polynomial of total degree less than \(K\) in the two \(\vartheta\)'s. Its coefficients are common to the group. Indeed the remainder is bounded by \(\sum_{n\ge K}(n+1)e^{-n\tau_*L/3}\).

Choose a square orthogonal frame \(O\) whose first \(m_0\) rows contain the images of all
\[
         (F_i z_i\vartheta_{1,i}^h\vartheta_{2,i}^k)_{i\text{ in group}},
                  \qquad h+k<K,\quad z\in\mathcal Z .
\]
Gram–Schmidt and completion suffice. While this frame remains fixed, the sole last row \(u=N\) has amplitude on each prescribed \(Dz\) at most
\[
                        D_i\|z\|_2 e^{-K\tau_*L/4}.               \tag{NF2}
\]
Here \(D_i\) is common to the group. Every row at every depth, in any frame, has bound \(D_i\|z\|_2\) by the row norm. The frame will change as a function of the **sum** \(p=v_1+v_2\). It stays equal to \(O\) until a designated depth, then becomes a signed identity by at most \(N^2\) adjacent rotations, one per successive value of \(p\). It finishes before \(p=l\). The diagonal path coefficients are common at all interior sites. At an endpoint \(v_i=l\), the frame has already isolated the columns since \(p\ge l\). The off-diagonal blocks between consecutive depths are scalar times the single frame change. Therefore conjugating both path motions by this common frame gives exact commuting motions in which rows move only during the indicated rotations and then by at most one. No padding by additional rows between the two sets is necessary.

## 2. A placement with bounded multiplicity and uniform jumps

All numerical displacement bounds in this section are absolute once \(L\) is sufficiently large for the given group. Fix an integer \(J\), for example \(J=1000\), by which the raw coordinates will be divided before taking floors. Put
\[
   T=\lceil L^{1/4}\rceil,\quad
   p_0=2T\left\lfloor\frac{J b_j L}{2T\gamma}\right\rfloor,\quad
   l=2p_0,\quad R_0=\lceil\sqrt{lNT}\rceil,\quad W=10 R_0 .
\]
Take \(L\) large enough that \(p_0>0\), \(2W+N^2<p_0\), \(NT\le R_0\). Write \(p_1=p_0+2W+N^2\). For integer \(p\) define the triangular function \(\Delta_T(p)\) as the distance to \(2T\mathbb Z\), valued in \([0,T]\). Place a slot \((v_1,v_2,u)\) at the raw triple
\[
                (-X_j+r\cos\theta,\ y,\ r\sin\theta),\qquad
                  \theta=2\pi v_1/R_0 ,
\]
using the following formulas.

* For \(0\le p\le p_0\) put
\[
 \begin{split}
        r&=R_0+T(u-1+Nv_1/R_0)+\Delta_T(p),\\
        y&=\lfloor p/T\rfloor-\mathbf1_{\{u=N\}}(p_0-p).
 \end{split}                                                       \tag{NF3}
\]
  Keep the frame equal to \(O\).
* For \(p_0\le p\le p_1\) put
\[
        r=R_0+t(p)(u-1+Nv_1/R_0),\qquad
        y=p_0/T+p-p_0 .
\]
  Decrease \(t(p)\) linearly from \(T\) to one over the first \(W\) steps, hold it at one for \(N^2\) steps, then increase linearly back to \(T\) in \(W\) steps. Perform all rotations during the hold, using identities for unused steps.
* For \(p\ge p_1\) use the first formula for \(r\) in (NF3) with \(\Delta_T(p-p_1)\) in place of \(\Delta_T(p)\), and \(y=p_0/T+p_1-p_0+\lfloor(p-p_1)/T\rfloor\). The frame remains a signed identity.

The definitions agree at the joins. Use the coordinatewise integer floor of the raw triple divided by \(J\) as the cell. Since \(r\le 4R_0\), one may take \(X_j=10R_0\) and increase \(L_j\) successively so that these negative first-coordinate strips are disjoint and avoid the root. The ratio \(R_0/L^{9/10}\) tends to zero at each such choice.

**Displacement.** Across an active edge \(p\) changes by one, \(v_1\) by at most one. The angular change costs at most \(8\pi\) in the planar coordinates. The contribution to the radius from changing \(v_1\) is at most \(TN/R_0\le1\), that from the triangular function at most one. In either linear transition the radius change from the coefficient is at most
\[
              \frac{T}{W}(N+Nl/R_0)\le 1
\]
by \(R_0^2\ge lNT\). The only changes in \(u\) occur with \(t(p)=1\) at both ends, and cost at most one. The \(y\) displacement is at most two. Thus all movements land in the same or sup-neighboring cells, uniformly in the lines and their slopes.

**Multiplicity.** First consider unit raw boxes. A box in the planar coordinates confines the radius to an interval of bounded length and \(v_1\bmod R_0\) to at most a fixed number of integers, since \(r\ge R_0\). Fix such a residue \(d\) and write \(v_1=hR_0+d\). In the first region, for \(u<N\) a given integer \(y\) confines \(p\) to a single block of length \(T\), on which \(\Delta_T(p)\) is injective. The radius after subtracting \(R_0+TNd/R_0\) is
\[
                        T(hN+u-1)+\Delta_T(p) .
\]
There are only a bounded number of possibilities for \(hN+u-1\), then for \(p\), including a possible shared endpoint of two intervals. Each such integer determines \(h,u\). For \(u=N\) the coordinate \(y\) is strictly increasing in \(p\), which only simplifies this count. The final region is the same single-block argument. In the middle region \(y\) determines \(p\) and the residual radius varies in steps of \(t(p)\ge1\) with \(hN+u-1\). In all cases \(v_2=p-v_1\) is determined. A cell contains at most a fixed multiple of \(J^3\) slots. Crucially this bound is independent of \(N\).

**Mass costs.** With \(N,b_j\) fixed at each choice of \(L\), one has \(R_0=O_j(L^{5/8})\) and \(l/T=O_j(L^{3/4})\). Increase \(L\) so that all cells except the last row in the first region have
\[
          \gamma\|z\|_\infty\le L^{9/10}/4 .
\]
All cells satisfy \(\gamma\|z\|_\infty\le b_jL+L^{9/10}/4\). In the exceptional row (NF2) applies throughout that region. At \(v_1=v_2=0,\ u=N\), the second coordinate gives
\[
                   \gamma\|z\|_\infty\ge b_j L-O_\gamma(T+1).     \tag{NF4}
\]
Thus the mass needed at this terminal is paid by actual distance, with no large ratio between adjacent cell masses.

## 3. Verification of the profile and the floor

The cost bounds, (NF2) and \(K\tau_*/4>b_j+2\) give the estimate (FE14) for the additional groups: at each slot, division by \(\sqrt{\pi_z}\) costs at most a constant times \(e^{-3L^{9/10}/4}\|z'\|_2\) on any prescribed input \(z'\in\mathcal Z\) after its \(D\)-weight. The multiplicity is bounded uniformly. The motion norms are at most \(5e^{-\tau_*L/2}\) with \(L\ge R\). Hence the ordinary FE positivity estimates apply with their original floor and a polynomial number of channels in \(R\). The two generators use one conditional law. The common alphabet of conditional outcomes is finite for the final cutoff, with positive minimum mass. The generator products retain a positive floor, all nearest-neighbor entries and holds on the final lattice as in FMU Section 4.3. The masks give the prescribed high compression and the pair errors remain in the common killed space by (FE7) and (FE16). This gives the exact mixed five record and strict complement cutoffs. All groups use the same lattice and the same steps.

For a selected unit eigenvector the new component has \(L^2\) norm \(D_i\) and supremum at most \(C_{\rm mod}D_i e^{b_j L+L^{9/10}/4}\), by bounded conditional labels and slot multiplicity. At every fixed \(x=1-2/p>0\) with \(S(x)<\infty\), interpolation and (XP2) give after smoothing at \(S(x)\) a bound \(C_{\rm mod} e^{-3L^{9/10}/4}\) for all sufficiently late groups. Require also \(\log(2+N)+\log(2+l)\le L^{1/2}\) when choosing \(L\). Summability and the main bound \(C_{\rm mod}e^{c\lambda_i/2}\) by interpolation prove the operator estimate by Cauchy–Schwarz. At \(x=0\) use isometry.

For the opposite inequality some column of \(O\) has modulus at least \(1/\sqrt N\) in its last row. At the terminal in (NF4) the corresponding coefficient is at least \(D_i/((l+1)\sqrt N)\). Conditional orthogonality and Hölder in this cell give
\[
             \log\|Ue_i\|_{p(x)}
                    \ge (b_j x-a_j)L-L^{9/10}-o(L) .
\]
For \(s<S(x)\) choose the subsequence of (XP2) where \(b_jx-a_j>s+\delta'\) for some \(\delta'>0\). Since \(\lambda_i\le L+L^{2/3}\), smoothing at \(s\) fails on these unit vectors. This also treats \(S(x)=+\infty\). Necessity of the other profile requirements follows unchanged from EM Section 1. In particular the entry floor leaves the full extended profile classification intact.

## 4. Simultaneous operator-norm approximation

It suffices to treat a prescribed finite set of real polynomials \(F\), since all tuples in the construction lie in a fixed compact box and compression is contractive for the sup norm. Approximate a finite list of continuous functions uniformly on that box. The following choices leave the exact first-moment identities of FE and FMU unchanged. Use \(\epsilon\) for the small noise parameter in (FE15), \(r=(1+\epsilon\sqrt{c_{\rm FE}})/\sqrt{1+\epsilon^2}\), and \(\delta=(r-1)/20\). Thus \(\delta\asymp\epsilon\) when \(\epsilon\) is small. Take \(t,\theta_0\) sufficiently small for (FE4), with \(t,\theta_0\le\epsilon\). The letters \(Y_p\) of (FE15) at each conditional outcome differ from \(f_p(y)\) by \(O(\epsilon)\) uniformly. This gives the asserted norm control on the observed tuple.

### 4.1. Two choices of local convex coefficients

Let \(\mathcal C=\operatorname{conv} f(Y)\), containing a fixed ball about zero. Take a \(\delta^2\)-net of the compact image, with points \(w_\alpha=f(y_\alpha)\), and set \(g_\alpha=(1+\delta/4)w_\alpha\). The convex hull contains \(\mathcal C\) for small \(\delta\), by approximating every supporting functional to additive error \(\delta^2\) before expansion. In representing \(f(y)=\sum_\alpha c_\alpha(y) g_\alpha\), place weight \(1/(1+\delta/4)\) at the expanded nearest point and distribute the remaining weight to correct the error. Indeed the needed residual barycenter has norm \(O(\delta^2/\delta)=O(\delta)\), inside the fixed ball. A fixed ordering of simplices makes the coefficients measurable. For each prescribed \(F\),
\[
       \left\|\sum_\alpha c_\alpha F(w_\alpha)-F(f)\right\|_\infty
                                                \le C_F\delta .   \tag{NF5}
\]

Use the net again in (FE3), choosing the continuous \(u_l\ge0\) supported where \(|f(y)-w_l|\le\delta^2\), with positive integrals. Then \(v_l=\int u_lf/\int u_l\) has \(|v_l-w_l|\le\delta^2\). The convex hull of \(rv_l\) contains \((1+6\delta)\mathcal C\), by the same supporting-functional bound. The main terminal values of FMU are \(g_\alpha/(1-\delta/2)\). For a slot with this value, (FE16) requires a convex representation of
\[
               \frac{g_\alpha}{(1-\delta/2)(1-\delta)}
                         =s_\delta w_\alpha,\qquad
               s_\delta=\frac{1+\delta/4}{(1-\delta/2)(1-\delta)}
\]
in the points \(rv_l\). Give weight \(s_\delta/r\) to \(l=\alpha\). The remaining weight is comparable to \(\delta\) since \(r=1+20\delta\), and the needed residual barycenter again has size \(O(\delta)\). The other slots can use arbitrary admissible coefficients as in FE. All these finite choices precede the cutoff \(R\).

### 4.2. The secondary component

Write \(A_F\) for the compression of \(M_{F(f)}\) to the active high space. Let \(G_\alpha\) be the compression of \(M_{c_\alpha}\) there. The main FMU effects have the form \((1-\delta/2)G_\alpha\) together with correction effects summing to \((\delta/2)I\). Use the taper width sufficiently large, then a path normalization diagonal \(F_0\) on the main terminals with \(\|F_0-I\|\) sufficiently small, and \(\epsilon_1\) sufficiently small, to meet the inequalities in [FMU, Section 4.1](five_mixed_upper.md) with targets \(C_1^{-1} B^p C_1^{-1}\). This is possible because the latter change from \(B^p\) has norm \(O(\epsilon_1^2)\), and the original \(B^p\) can be made arbitrarily close to the smooth high compressions before \(R\) is finalized. Impose also \(\|F_0-I\|+\|C_1-I\|\le\delta\). These conditions are independent of the later group slopes and lengths. The polynomial multiplicity cost of the main device can depend on \(\epsilon\).

For a secondary cell let \(C_z\) be its conditional extra labels and \(G\) the covariance of the prescribed correction in FE Section 7.2. The conditional matrix \(\mathbb E[F(g) C_z C_z^{\mathsf T}]\) is the sum of the prescribed correction term of norm \(\le \|F(g)\|_\infty\|G\|\) and
\[
                  \sum_l \mathbb E[F(g)W_l] H_l,\qquad
    H_l=(1-\delta)\operatorname{diag}_b(\alpha_{lb})
                                      +\gamma_l(\delta I-G).
\]
This follows by averaging the independent centered signs. We have \(0\le G\le\delta I\). On the support of \(W_l\), \(g=rf(y)\) and \(f(y)\) is within \(\delta^2\) of \(w_l\). Therefore \(\mathbb E[F(g)W_l]=F(w_l)+O_F(\epsilon)\) as \(\mathbb EW_l=1\). The terms with \(\gamma_l\) cost \(O_F(\delta)\) in norm, independently of the number of slots. The remaining matrix is diagonal and uniformly bounded. On every main terminal slot with label \(g_\alpha/(1-\delta/2)\) its entry equals \(F(w_\alpha)+O_F(\epsilon)\) by the localized choice in Section 4.1.

The part of \(Q\) in those main terminal slots has Gram
\[
                     (1-\delta/2) C_1 F_0^2 C_1=I+O(\delta).
\]
Thus the remaining slots contribute \(O_F(\delta)\) to the compression of any bounded diagonal matrix. The good slots contribute, up to \(O_F(\epsilon)\),
\[
         (1-\delta/2) C_1 F_0
                  \left(\sum_\alpha F(w_\alpha)G_\alpha\right)
                                      F_0 C_1=A_F+O_F(\epsilon)
\]
by (NF5). This proves the secondary estimate in operator norm, including all off-diagonal covariance corrections. Inserting the outer taper gives \(V_0 A_F V_0\) up to the same error.

### 4.3. The low space, primary part and joining

In the common cubature include all \(F(f)\phi_i\phi_k\) on the finite low and primary list, including the unit. The primary and low conditional labels as maps from coefficient vectors to \(L^2\) of root outcomes differ from the pure cubature evaluations in operator norm by \(O(\epsilon)\). Indeed the random scalar multiplying the evaluations differs from one by \(O(\epsilon)\), the evaluation columns are orthonormal by cubature and the auxiliary vector in (FE15) has identity covariance on the **joint** low and primary list. The unit is unchanged. This bound does not involve the cardinality of the list. Also \(F(g)=F(f(y))+O_F(\epsilon)\) uniformly. Normalizing the root in counting coordinates multiplies its low block by \(\sqrt{\pi_0}=1+O(t^2)\) and leaves the normalized primary block unchanged. The low part outside the root has operator norm \(\sqrt{1-\pi_0}\le t\). Hence omitting it and all its cross terms costs \(O_F(t)\), by Cauchy–Schwarz and the full isometry.

Extend the taper masks to the active low space by \(U_0=I,\ V_0=0\), and now take \(A_F\) on the whole propagated pair space. Combining the root and secondary estimates gives
\[
       U^* M_{F(g)}U = U_0 A_F U_0+V_0 A_F V_0+O_F(\epsilon+t).
\]
On a single dyadic block the sum agrees exactly with \(A_F\). On adjacent blocks the discrepancy factor is \(1-\cos(\theta_j-\theta_{j+1})\), with angle zero on the low space. The two strips together therefore cost \(O_F(\theta_0^2+W_{\rm tap}^{-2})\) for taper width \(W_{\rm tap}\). The remaining high blocks and low-to-high entries beyond the first high shell have energy ratios at least two in shifted energy, so their Hilbert–Schmidt error tends to zero by (FE2) for the smooth multiplier \(F(f)\). Choose \(\epsilon\) small, the width large, then \(R\) sufficiently large. This proves (NF1) and finishes NF. The use of parameter estimates selects one model with the specified accuracy. All measured positive-gap identities on that model are exact.

## 5. The sharp distinction at an exact quadratic identity

**Proposition NF-Q.** On RX write \(f_+=F e^{2\mathrm i\theta}\) as in the [explicit metric](focus_rank_metric_example.md), with \(F>0\) a nonconstant smooth separately even function, and \(g_+=Uf_+\). In any countable comparison through five, put
\[
                D_2=U^*M_{|g_+|^2}U-E M_{F^2}|_{\mathcal H_2}.
\]
Then \(D_2\ne0\). In fact \(\|D_2\|\) has a strictly positive lower bound depending only on the source, the times, a common bound \(\rho<1\) on the lazy gapped norm, and uniform all-center ball constants \(\Gamma,n\) in \(|B_m(x)|\le\Gamma(1+m)^n\). It does not require an a priori bound on the size of the observed labels in that family. For an individual comparison in which \(|g_+|\) takes at most \(m\) values,
\[
           \|D_2\|_{\rm ess}\ge
                     \frac{(\max F-\min F)^2}{4m^2}.             \tag{NF6}
\]
For a real normalized probe \(f\) with cyclic square on any closed connected smooth manifold, the same assertions hold with \(D_2=U^*M_{g^2}U-M_{f^2}\), \(g=Uf\), and with the range length of \(f\) and the number of values of \(g\) in (NF6).

**Proof.** On RX use the complexification and write \(\mathcal A\) for the separately even base \(L^2\) in flat probability volume. The maps
\[
       J_\pm w=u^{-1} e^{\pm\mathrm i\theta}w,\qquad
       Vw=2^{-1/2}(U J_-w,U J_+w),\qquad
       T=\begin{pmatrix}0&M_{\bar g_+}\\M_{g_+}&0\end{pmatrix}
\]
are isometries for \(J_\pm,V\) and a self-adjoint multiplication matrix for \(T\). Both branches \(J_\pm\mathcal A\) lie in the propagated pair space. The cosine coefficients of \(F\) are nonzero also on the axes and at zero. The argument for (RX3) therefore recovers the whole two separately even sectors, including those indices. The fifth identities give \(V^* T V=M_F\), since multiplication by \(f_+\) sends \(J_-w\) to \(J_+(Fw)\), with the conjugate relation in reverse. Consequently
\[
    (TV-VM_F)^*(TV-VM_F)
          =V^*T^2V-M_{F^2}
          =\tfrac12(J_-^* D_2 J_-+J_+^*D_2 J_+).                \tag{NF7}
\]
In particular the left side is positive, with norm and essential norm at most the respective norms of \(D_2\). For the real cyclic case use \(V=U,\ T=M_g,\ F=f\) on the entire smooth space. The identity holds directly there.

For a finite alphabet of size \(m\), some \(s\) in the range interval of \(F\) is at distance at least \((\max F-\min F)/(2m)\) from every possible scalar value of \(g\), or every modulus \(|g_+|\) on RX. This follows by covering length. In the latter case \(s>0\) and the negative eigenvalues of \(T\) cannot be nearer. Every neighborhood of \(s\) supports an infinite orthonormal sequence for \(M_F\), by continuity, full support and non-atomicity, also in the separately even space. For a unit vector \(w\) there, supported in a window of radius \(h\), use
\[
         \langle w,(V^*T^2V-M_{F^2})w\rangle
              =\|(T-s)Vw\|^2-\|(M_F-s)w\|^2
              \ge \operatorname{dist}(s,\sigma(T))^2-h^2 .
\]
Passing along the orthonormal sequence kills all compact terms. Then let \(h\downarrow0\) to obtain (NF6).

For arbitrary countably many labels, choose a fixed interval \(I\) of length \(l>0\) on which the law of \(F\) dominates \(\kappa\) times Lebesgue measure for some \(\kappa>0\). Such an interval exists in a smooth coordinate patch with \(dF\ne0\) by using \(F\) as one coordinate. The constant function \(w_0=1\) has precisely this spectral law for \(M_F\). Set \(d=\|D_2\|\), and take any finite set of \(N\ge1\) sites with projection \(J\) satisfying
\[
                     \|(I-J)Vw_0\|\le \tfrac12\sqrt{\kappa l/2}.
                                                                  \tag{NF8}
\]
The same site cutoff is used in both components of the doubled space. Such a finite set always exists. Remove from \(I\) the closed intervals of radius \(h=l/(8N)\) around the at most \(2N\) eigenvalues of \(T\) at these sites. The remaining set \(I'\) has length at least \(l/2\). Write \(E'=\mathbf1_{I'}(M_F)\). Then \(\|E'w_0\|\ge\sqrt{\kappa l/2}\).

For a direct operator estimate let \(k(t)\) be a positive multiple of \((\sin(t/4)/(t/4))^4\) normalized to have integral one. It has finite absolute first moment \(C_k\), and Fourier transform supported on \([-1,1]\) by four convolutions of interval indicators. With
\[
                 V_h=\int h k(ht)e^{\mathrm i tT}V
                                      e^{-\mathrm i tM_F}\,dt
\]
we have \(J V_h E'=0\) by the frequency separation on each site eigenline. Differentiating the integrand's unitary conjugation gives \(\|V_h-V\|\le C_k\sqrt d/h\) by (NF7). Take the pairing of \(Vw_0\) with \(VE'w_0\), use (NF8) on the exterior and this last estimate on \(J\). Dividing by \(\|E'w_0\|\) gives
\[
         \sqrt{\kappa l/2}\le \tfrac12\sqrt{\kappa l/2}
                                            + C_k\sqrt d/h .
\]
Thus \(d\ge c_F/N^2>0\). In particular even a dense countable set of values cannot realize the exact quadratic compression.

To make \(N\) uniform, take the lazy gapped step \(Q\) and a site \(z\) of maximal stationary probability. Reversibility and finite propagation give
\[
   \frac{1}{\Gamma(1+m)^n}
        \le\frac{\pi_z}{\pi(B_m(z))}
        \le Q^{2m}(z,z)\le\pi_z+\rho^{2m}.
\]
The middle lower bound follows from Cauchy–Schwarz on the row of \(Q^m\) against its stationary weights. Take \(m\) large enough that the last power is at most half the first bound. This gives a uniform positive lower bound on \(\pi_z\), and \(\pi(B_r(z)^c)\le\pi_z^{-1}\rho^{2r}\). In the real case \(Vw_0=1\), so a fixed radius suffices for (NF8). On RX, \(J_\pm w_0\) are observed eigenprobes of energy \(C=1/10\). For either such probe \(a\) and any listed step of time \(t\), Jensen and the propagated pair identity give
\[
      e^{-2tC}\|Ua\|_4^2\le\|P_t |Ua|^2\|_2
                                   =\|e^{-tL}|a|^2\|_2 .
\]
This supplies a model-independent fourth moment. Hölder and the same ball tail again give a fixed radius for (NF8), and the volume assumption bounds \(N\). This proves NF-Q. \(\square\)

Consequently sequences achieving (NF1) to improving accuracy must lose uniform geometric control or uniform gap control. With fixed complete cutoffs the gap is controlled. The positive floor construction shows that a floor in each individual model still permits every extended profile. RX has only linearly many active modes through energy \(E'\), so these examples do not provide a cubic comparison for the cyclic full-spectrum sources of [TX](focus_rank_lower_exact.md).

## 6. Sharp superlinear growth despite a probability floor

**Theorem NF-A.** On the same RX record one can arrange \(S(x)=+\infty\) for every \(x>0\), the full probability floor, and all the prescribed estimates (NF1), with the following stronger conclusion. On a subset of positive lower density in an ordered orthonormal active eigenbasis, for every fixed \(2<p\le\infty\) and all sufficiently large indices of the subset,
\[
                  \log\|Ue_i\|_p\ge c_p\lambda_i^{3/2}.           \tag{NF9}
\]
These indices are from the real cosine branch (EM4). On that branch the exponent \(3/2\) is optimal for finite \(p>2\) under the mild arithmetic bound \(\Omega(n)=O(n)\) of [AI](focus_rank_smooth_interpolation.md). For any irrational ratio, even without that bound, the matching upper order holds on an unbounded subsequence of the constructed energy groups. The subset and the lower comparison can be chosen independently of \(p\).

**Construction.** The choice of widths in Section 2 can accommodate a linear number of selected inputs in \([L,2L]\), by using simultaneous disjoint rotations instead of one at a time. Let \(L\) run over a geometric sequence \(L_j=M^j\) for a sufficiently large fixed integer \(M\), dropping an initial segment. For a sufficiently small fixed \(\kappa_0>0\), set
\[
   K=\lfloor\kappa_0\sqrt L\rfloor,\qquad m_0=qK(K+1)/2,
       \qquad N=2m_0,\qquad b_j=b_*\sqrt L,\qquad b_*=\tau_*\kappa_0/16 .
\]
Choose \(\kappa_0\) after \(q\) so that (EM4) supplies \(N\) distinct modes in this interval for every sufficiently large \(L\). Then \(N\asymp L\), \(K\tau_*/4>b_j+2\) eventually. In this construction take \(D_i=\epsilon_1 e^{-L^{17/12}}\) on each group. Keep the first \(m_0\) rows for the prescribed polynomials and displace **all** rows \(u>m_0\) as in (NF3), replacing \(\mathbf1_{\{u=N\}}\) by \(\mathbf1_{\{u>m_0\}}\). The remainder estimate (NF2) still holds, since
\[
   \sum_{n\ge K}(n+1)e^{-n\tau_* L/3}\le 4(K+1)e^{-K\tau_*L/3}
                                             \le e^{-K\tau_*L/4}
\]
for large \(L\). The moving rows give the same multiplicity count. At fixed \(y\) in their first region \(p\) is determined, and the radius still separates the pair \((h,u)\) for each residue of \(v_1\).

Replace the hold length \(N^2\) in the middle region by \(2N\). To see that it suffices, eliminate the columns of the square orthogonal matrix in order by bottom-up adjacent rotations. Assign the rotation in column \(i\) on rows \(u-1,u\), \(u>i\), to layer \(N+2i-u\). The order within a column is preserved. A tie or reversal for a later column \(i'>i\) requires \(u'-u\ge2(i'-i)\), hence only disjoint rotations change order. Each layer acts by at most one step in the row and the elimination finishes within \(2N\) layers.

Take \(T=\lceil L^{1/6}\rceil\) in the geometry of Section 2. The new sizes are
\[
       p_0\asymp l\asymp L^{3/2},\qquad
       R_0\asymp L^{4/3},\qquad l/T\asymp L^{4/3},\qquad
                          NT/R_0=O(L^{-1/6}).
\]
The rotations finish before \(p=l\) and all the displacement bounds continue to hold. Choose \(M\) large enough that the strips at successive scales are disjoint, possible since \(R_0/L^{4/3}\) tends to a fixed positive constant. The protected region and the entire transition cost only \(O(L^{4/3})\) in the log inverse square-root mass. This is absorbed by \(L^{17/12}\). The displaced rows cost at most \(b_*L^{3/2}+O(L^{4/3})\), paid for by (NF2). The added motion estimates and all uniform floor and compression arguments are unchanged.

At zero depth, the displaced half of the rows of the square orthogonal frame has total squared column mass \(N/2\). At least \(N/3\) columns therefore have squared norm at least \(1/4\) there. The total probability of the corresponding terminal cells is at most
\[
                       C N\exp[-2b_*L^{3/2}+O(T)] .
\]
Each of those columns has \(L^2\) norm at least \(D_i/(2(l+1))\) on these cells, since the conditional slots are orthonormal. Hölder gives
\[
         \log\|Ue_i\|_p
               \ge (1-2/p)b_* L^{3/2}-L^{17/12}-O(\log L+T+1).
\]
This proves (NF9). The active count is \(O(E')\) up to energy \(E'\) and the successful groups have a bounded ratio of consecutive scales. The most recent fully included group already supplies a fixed positive fraction at every large cutoff, proving positive lower density. For any fixed \(p>2\) this growth excludes every finite heat time. It is also an upper order on the constructed vectors at \(p=\infty\) by the maximum mass cost, the bounded labels and the at-most-exponential main component.

**Universal upper on the same directions.** Apply [AI, (AI2)](focus_rank_smooth_interpolation.md) to the real part of the product \(f_+ u^{-1}e^{-\mathrm i\theta}\), scaled by \(\sqrt2\). Its propagated columns are the images by \(U\) of the smooth columns and are uniformly bounded, as they are actual Markov compositions on the same finite combination of observed products. These are the only input properties of the square used in the AI proof. In the real cosine sector the distinct occupied energies are \(C+k_1^2+\sqrt2 k_2^2\) with \(k_i\ge0\), and the active count through \(X\) for this column is \(O(X)\). At the selected positive-quadrant indices the coefficients have absolute value at least \(c e^{-C'\sqrt X}\) by the prescription of RX. Distinct energies up to \(X\) differ by at least \(c/(1+X)\) by multiplying the two quadratic conjugates of the difference. Thus the target spacing cost in (AI1) is \(O(X\log(2+X))\) and \(H=O(\sqrt X)\).

With \(X=p(1+\lambda_i)\), (AI2) gives \(\log^+\|Ue_i\|_p=O_p((1+\lambda_i)^{3/2})\) under \(\Omega(n)=O(n)\) for any fixed independent pair of listed clocks. For arbitrary irrational ratio take coprime approximants \(a/q'\) of error \(<(q')^{-2}\) with unbounded denominators, and choose the largest group scale \(L_j\le(q')^2/\log q'\). For every fixed finite \(p\) and all modes in that group \(H<q'/2\) eventually. Each relevant integer multiple of the ratio therefore has distance at least \(1/(2q')\) to the integers. Since \(L_j>(q')^2/(M\log q')\), the arithmetic term in (AI2) is again lower order. This proves the matching upper assertion. \(\square\)
