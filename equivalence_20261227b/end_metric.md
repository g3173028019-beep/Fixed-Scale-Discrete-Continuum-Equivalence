# The smoothing profile in three dimensions for the RX metric

Fix the metric, any of the complete bands and any finite positive list of rational rank two in [RX](focus_rank_metric_example.md). Use its five-observation protocol. Write \(U\) for the isometry on the measured pair space \(\mathcal H_2\), and \(L\) for the positive Laplacian restricted to that space. Put
\[
 p(x)=\frac{2}{1-x}\quad(0\le x<1),\qquad p(1)=\infty,\qquad
 S_U(x)=\inf\{s\ge0: Ue^{-sL}:\mathcal H_2\to L^{p(x)}(\pi)
                                     \text{ is bounded}\}.
\]
An empty infimum is \(+\infty\).

**Theorem EM.** Among three-dimensional comparisons, the finite Lipschitz functions that occur as \(S_U\) are exactly the convex functions \(S\) on \([0,1]\) with
\[
              S(0)=0,\qquad \inf_{0<x\le1} S(x)/x>0 .             \tag{EM1}
\]
Here the functions on the right are also required to be finite and Lipschitz. Every such profile has a realization attaining boundedness at **all** its threshold times \(s=S(x)\). It uses one full lattice at the prescribed nonzero spacing, commuting positive semidefinite transitions, the entire cutoffs, finite-image observed labels, bounded jumps, and common positive floors on all positive entries including loops and nearest neighbors.

For arbitrary comparisons of cubic growth there is a model-dependent \(c_U>0\) with \(S_U(x)\ge c_U x\) simultaneously for all \(x\). Thus for any collection of requirements
\[
                 Ue^{-s_jL}:\mathcal H_2\to L^{p_j}(\pi)
                           \text{ bounded},\qquad 2<p_j\le\infty,
                              \quad s_j>0 ,
\]
with no common bound on the norms imposed, the exact criterion for a cubic realization is
\[
                    \inf_j\frac{s_j}{1-2/p_j}>0 .               \tag{EM2}
\]
If the infimum is zero, the minimum dimension is four by RX. Otherwise it is three. This criterion includes uncountable collections. In particular the positive lower slope is sharp. The thresholds within a single model need not be proportional to \(1-2/p\). For instance \(S(x)=x+x^2\) occurs exactly.

## 1. Necessity

For \(0\le x_0<x_1\le1\) with finite thresholds, every active real orthonormal eigenbasis vector \(e_i\) of energy \(\lambda_i\) satisfies
\[
                  \|Ue_i\|_{p(x_j)}\le C_j e^{s_j\lambda_i}
                           \quad(s_j>S_U(x_j),\ j=0,1).
\]
Boundedness persists at larger times by the Hilbert space contraction. Interpolating the two norms of this vector at \(x=(1-t)x_0+t x_1\) gives exponential rate \((1-t)s_0+t s_1\). Any strictly larger time yields an operator bound by Cauchy–Schwarz and the polynomial active count. Taking infima proves convexity, including in the extended sense. The isometry gives \(S_U(0)=0\).

The subspace estimate (RX4) with a sufficiently small **fixed** \(a>0\) gives at least one normalized input \(v_i\) at every sufficiently large specified scale \(X\), of energy \(\lambda_i\le C_0 X\), with
\[
    \|\mathbf 1_{B_{\lfloor aX\rfloor}^c}M_gUv_i\|_2
                                  \ge c\sqrt X\,e^{-X^{5/6}} .
\]
The complex eigenvectors there can be used by bounded complexification. The stationary mass outside this ball is at most \(C e^{-c_0 aX}\) after fixing the model. Hölder therefore gives
\[
             \log\|Uv_i\|_{p(x)}
               \ge \tfrac12 c_0 axX-X^{5/6}-O(1)
\]
with the same \(a,c_0\) independently of \(x>0\). Applying any putative time bound and passing to large \(X\) at fixed \(x\) yields \(S_U(x)\ge c_0 ax/(2C_0)\). This proves necessity in (EM1)–(EM2). The sufficiency in (EM2) already follows by choosing the infinity time in RX below the infimum and using the eigenvector interpolation argument. We next prove the stronger assertion prescribing the entire finite Lipschitz profile.

## 2. Choosing weights and positions

Fix \(S\) as in the theorem. Put \(b_-=\inf_{x>0}S(x)/x>0\) and let \(b_+\ge b_-\) be a Lipschitz bound. Set
\[
      A(b)=\max_{0\le x\le1}\{b x-S(x)\}\ge0,\qquad
      S(x)=\max_{b_-\le b\le b_+}\{b x-A(b)\}.                  \tag{EM3}
\]
The second identity follows by supporting lines, using one-sided derivatives at the endpoints. The function \(A\) is 1-Lipschitz. Choose numbers \(d_j\in[b_-,b_+]\) whose Cesàro averages have every point of this interval as a subsequential limit. For example take consecutive constant blocks with lengths exceeding \(j\) times the whole preceding length for block number \(j\ge2\), using as block values successive finer complete uniform grids in the interval. For a singleton use the constant sequence.

In the pair space take just one real eigenvector for each of the positive-quadrant indices in RX §3,
\[
               \sqrt2\,u^{-1}\cos\theta\,\Gamma_k,\qquad k_1,k_2>0 .
\]
These are orthonormal and belong individually to \(\mathcal H_2\) by the two angular signs in RX. Their energies are \(C+k_1^2+\sqrt2\,k_2^2\). Extend them to an active eigenbasis, preserving the observed eigenbasis below the auxiliary cutoff. At shifted energy \(1+\lambda\ge R\), order just this selected list by energy and denote it by \(e_i\) with energies \(\lambda_i\), \(i\ge1\). Write
\[
  d_0=\frac{\pi}{4\,2^{1/4}},\qquad
        i=d_0\lambda_i+O_R(1+\sqrt{\lambda_i}),\qquad
        \lambda_i\ge c_1(R+i) .                                 \tag{EM4}
\]
The first count follows by covering the quadrant ellipse with unit squares, with boundary error bounded by a constant times its perimeter. The last constant is independent of sufficiently large \(R\), by the full upper counting bound and the cutoff. Define the increasing piecewise linear function \(H\) on \([0,\infty)\) by
\[
              H(0)=0,\quad H(i)=d_0^{-1}\sum_{j=1}^i d_j,
              \qquad b_i=d_0H(i)/i.
\]
Its slopes lie in \([b_-/d_0,b_+/d_0]\). On the active high space let \(D\) vanish on the unselected vectors and act diagonally on the selected ones by
\[
        D_i=\epsilon\,e^{-A(b_i)\lambda_i-\lambda_i^{3/4}},
                \qquad C_1=(I-D^2)^{1/2},\quad 0<\epsilon<1/2 .  \tag{EM5}
\]
Here \(C_1\) is an operator. The factor \(e^{-\lambda_i^{3/4}}\) absorbs the counting error of (EM4) even at the desired endpoint.

## 3. Assigning the two high components

Use the two positive generators \(\tau_1,\tau_2\) of [FMU §1](five_mixed_upper.md), with \(\tau_*=\min\tau_a\). Use the low, primary and secondary splitting of [FE §§2–3](five_max.md) on the active high space as in [FMA](five_mixed_active.md). The active count through energy \(E\) is \(O(E)\) for every one of the bands by RX §3. Keep all ambient low directions for the heat-density estimate. On each inactive low input keep the smooth primary third entries and give it zero secondary vector as in [TS §2](mixed_two_sparse.md). Consequently there are at most \(q\le C R\) prescribed nonzero vectors \(z\) from (FE7), and \(\max_z\|z\|_2=O_M(R^{-M})\) for every \(M>0\). The target high tuple will be denoted \(B^p\) as in (FE6), with \(p\) here indexing the observed multipliers.

Take the mean motion and root parameters of FE. Its cell probabilities satisfy
\[
          \pi_x^{-1/2}=\pi_0^{-1/2}e^{\gamma\|x\|_\infty}.
\]
The mean parameter \(t\) can be decreased and the initial angle chosen small enough in (FE4) so that \(\gamma>2b_+/d_0+2\). Indeed \(\gamma=-\tfrac12\log(t^2/(3^3-1))\). This fixes all spatial costs before choosing \(R\).

In the main high component use the FMU construction with target \(C_1^{-1}B^p C_1^{-1}\) and prescribed vectors \(C_1 z\). This perturbation of \(B^p\) is \(O(\epsilon^2)\) in each norm, uniformly for all large cutoffs, by the bounded mask factors and (FE6), or directly by \(\|V_0^{-1}\|\le1/\sin\theta_0\). Choose \(\epsilon\) sufficiently small for the fixed positive margin in FMU §4.1, choosing also the angular width large and its terminal normalizations sufficiently near one. Thus the finite alphabet and the localization proof apply. The vectors are not divided by their norms. Denote the resulting isometry by \(Q_1\). By the grouping argument of RX §6 one may take its cell grouping so large that in the final conditional law the main component of every active high eigenvector of energy \(\lambda\) has supremum at most
\[
                      C_{\rm mod} e^{b_-\lambda/2} .             \tag{EM6}
\]
Indeed the ungrouped support of its column has radius \(O(i'+q+1)\) for index \(i'\) in the whole active high space, \(i'\le C(1+\lambda)\). Coarsening divides the radius by the fixed grouping size, and all label and slot costs enter a finite model-dependent prefactor. Enlarging the fixed grouping multiplier before \(R\) preserves its polynomial cost. Adding the other set of slots below changes this prefactor only.

In the second component construct an isometry \(Q_2\) on just the selected list with **zero** secondary multiplier tuple, and prescribed inputs \(Dz\). Use disjoint slot sets, with the same cell masses. The combined secondary map is
\[
              Qh=(Q_1 C_1h,Q_2 Dh) .
\]
Its Gram is the identity and its tuple compression is exactly \(B^p\). Both diagonal weights intertwine each heat. Thus it remains to supply the second motions, the localized cross vectors and the growth of individual columns. The small coefficient \(D_i\) by itself would not suffice for the cross-vector localization when \(A(b_i)=0\).

## 4. Suppressing the prescribed vectors far from the origin

Choose a fixed integer \(K\ge1\) so large that
\[
                  K\tau_* c_1/2 > b_+/d_0+1 .
\]
Put \(Q_0=q K(K+1)/2\), increasing \(q\) to a positive integer upper bound if necessary. Use the path construction (U3) of FMU with two directions, lengths \(l_i=5(i+Q_0+1)\), profile \(p_0=1,\ p_v=\epsilon_0 e^{-\alpha v}\) for \(v\ge1\), and \(\eta=e^{-\tau_*R/4}\). Here \(0<\epsilon_0<1\) is fixed. Since \(Q_0=O(R)\), a sufficiently small fixed \(\alpha>0\) gives, for \(\vartheta_{a,i}=e^{-\tau_a\lambda_i}/\eta\) and all large \(R\),
\[
             \vartheta_{a,i} C l_i e^{2\alpha l_i}
                              \le e^{-\tau_*\lambda_i/2}.         \tag{EM7}
\]
In fact the ratio \(R/\lambda_i\) is at most \(1+o(1)\), and \(l_i=O_K(\lambda_i)\). Take \(C\) large enough for the recurrence bound below. The normalized factors are \(F_{a,i}p_v y_{a,i}(v)\) of (U4), and \(F_i=F_{1,i}F_{2,i}\) is bounded below by a positive constant uniformly, by the bounded square sum of the profile.

The recurrence on a path has the form \(y=\mathbf1-\vartheta T y\), with
\[
              (Ty)_v=\sum_{k=0}^{v-1}p_{k+1}^{-2}
                                      \sum_{r=0}^{k}p_r^2 y_r .
\]
It is strictly lower triangular, and its sup norm through \(l_i\) is at most \(C l_i e^{2\alpha l_i}\). Its powers at coordinate \(v\) depend only on \(v\) and the profile. Thus for every active depth pair \(\mathbf v=(v_1,v_2)\), \(v=\max(v_1,v_2)\le l_i\), the product \(y_{1,i}(v_1)y_{2,i}(v_2)\) equals a polynomial of total degree less than \(K\) in \((\vartheta_{1,i},\vartheta_{2,i})\), plus an error
\[
                            O_K(e^{-K\tau_*\lambda_i/2}).
\]
The polynomial coefficients depend only on \(\mathbf v\). This follows by multiplying the finite geometric series for the two triangular inverses and bounding all terms of total degree at least \(K\) by (EM7).

Choose an orthogonal coordinate map \(O\) by Gram–Schmidt on the following vectors in order, skipping dependencies and then continuing with the entire ordered coordinate basis:
\[
  (F_i D_i z_i\,\vartheta_{1,i}^{h}\vartheta_{2,i}^{j})_{i\ge1},
          \qquad h,j\ge0,\ h+j<K,\qquad z\text{ as in (FE7)} .
\]
The initial list uses at most \(Q_0\) rows. The column \(O e_i\) is supported through \(i+Q_0\). Use the adjacent elimination of FMU §4.2 with its prefix parameter \(B=1\), \(q=Q_0\). The lengths above suffice. If \(R_v\) denotes the moving frame after \(v\) layers, the isometry \(Q_2\) and the two commuting motions are exactly as in FMU §2. At depth \(\mathbf v\) only indices with \(l_i\ge v\) are active, all earlier ended columns being isolated on removed rows. A column on row \(u\ge1\) thus requires
\[
                         u\le i+Q_0+v .                          \tag{EM8}
\]
The polynomial part of \(Q_2 Dz\) is supported through row \(Q_0+v\), since the initial list was put first and each layer moves by at most one. In this argument each polynomial can be applied to all input coordinates and then restricted to the active output rows. Ended columns contribute zero there. On the remaining rows apply (EM7) and the error estimate to the inputs allowed by (EM8). With \(w=(u-v-Q_0)_+\), this yields the uniform bound
\[
 |(Q_2 Dz)_{u,\mathbf v}|
       \le C_K \|z\|_2\,e^{-\alpha v}
                  \begin{cases}
                         1,&w=0,\\
                         e^{-K\tau_* c_1 w/2},&w>0 .
                  \end{cases}                                   \tag{EM9}
\]
For \(w=0\) the original expression, the row norm at most one, and \(0<y_{a,i}\le1\) suffice. The purpose of the additional initial vectors is to let the exponent controlling \(w>0\) be as large as required while keeping the path lengths linear.

## 5. Placing the second component

Choose \(0<\zeta<\min(1,\alpha/2)\). At \((u,v_1,v_2)\) use the cell
\[
 \left(
   1+\left\lfloor\frac{H(w)+\zeta\min((u-Q_0)_+,v)}{\gamma}\right\rfloor,
   \left\lfloor\frac{\zeta v_1}{\gamma}\right\rfloor,
   \left\lfloor\frac{\zeta v_2}{\gamma}\right\rfloor
 \right).                                                       \tag{EM10}
\]
For neighboring rows and depths, \(w\) changes by at most two and the minimum by at most one. Hence the first unrounded numerator changes by at most \(2b_+/d_0+\zeta<\gamma\), and all motions stay within equal or neighboring cells. For fixed last two cell coordinates only boundedly many depth pairs occur. At fixed depth the first numerator as a function of \(u>Q_0\) has slope at least \(\min(\zeta,b_-/d_0)>0\). Thus each cell contains at most \(C(Q_0+1)\) slots of this component. Its distance cost satisfies
\[
                  \gamma\|x\|_\infty\le \gamma+H(w)+\zeta v .
\]
The bounds (EM9), \(H(w)\le b_+w/d_0\) and the choice of \(K\) absorb this entire cost. The square root of the cell multiplicity is polynomial in \(R\), giving (FE14) for the second component. No cell is placed at the root.

Now apply FE §§7–8 with the two sets of secondary slots and the same primary and low channels. Both secondary motion norms are \(O(\eta)\), so the heat-density minimum absorbs the polynomial slot costs at one sufficiently large fixed \(R\). The secondary tuple is the main one on its slots and zero on the new ones. The covariance correction uses the whole combined vector \(Qz\). All observed pairs still give the common killed discrepancy, the measured middle multiplier is its exact compression on the pair space, and each motion intertwines the heat by the direct-sum construction. Thus all words through five, the common cutoffs, positivity, full-lattice placement and mixed lists follow as in FMU §4.3. The isometry restricted to the pair space is the one forced by the pair Gram construction. This completes the construction before any assessment of its smoothing.

## 6. Recovering the exact profile

Outside the finitely many primary and low indices, the second component of a selected transported eigenvector has \(L^2\) norm \(D_i\). Its supremum is at most \(C_{\rm mod}D_i e^{H(i)}\). Indeed (EM8) implies \(w\le i\) on its support. At depth \(v\) the profile contributes at most \(e^{-\alpha v}\), absorbing \(e^{\zeta v}\) from (EM10). The cell slot counts and conditional label suprema are bounded for the fixed model. Interpolating these two bounds gives
\[
 \|\text{second component of }Ue_i\|_{p(x)}
         \le C_{\rm mod}D_i e^{xH(i)}
         \le C_{\rm mod}'\exp\!\left(S(x)\lambda_i
                           -\lambda_i^{3/4}+O_R(\sqrt{\lambda_i})\right).
\]
The last step uses (EM3)–(EM5). The main component has \(L^2\) norm at most one and obeys (EM6), hence has strictly smaller rate than \(S(x)\) at each \(x>0\). The unselected vectors use just that component. Every finite exceptional column is bounded. Cauchy–Schwarz in the active spectral expansion now gives boundedness at \(s=S(x)\) for every \(x>0\), since the squared residual bounds are summable. At \(x=0\) use the isometry.

For the reverse inequality let \(N>Q_0+1\). In the first \(N\) orthonormal columns of \(O\), the total squared mass on rows \(u\ge N\) is at least one, by Bessel on the first \(N-1\) rows. Only columns \(N-Q_0\le i\le N\) and rows \(N\le u\le N+Q_0\) contribute there. Some entry consequently has magnitude at least \(1/(Q_0+1)\). Its terminal slot has depth zero, column weight \(F_iD_i\) times this entry and cell mass satisfying
\[
                  \pi_x^{-1/2}\ge c_{\rm mod} e^{H(N)} .
\]
Indeed \(H((u-Q_0)_+)\ge H(N)-Q_0 b_+/d_0\). All other channels, including the main component, are orthogonal within this cell in the conditional law. Therefore its restricted \(L^2\) norm for the full vector is at least \(c_{\rm mod}'D_i\). Hölder on that cell gives the lower bound
\[
                      \|Ue_i\|_{p(x)}
                           \ge c_{\rm mod}''D_i e^{xH(N)}
                           \qquad(0\le x\le1).
\]
Given \(b\in[b_-,b_+]\), take \(N\to\infty\) with \(b_N\to b\). The selected \(i\) differs by a bounded amount, so \(b_i\to b\) as well, and \(H(N)/\lambda_i\to b\). Dividing the logarithm by \(\lambda_i\) gives a lower limiting rate \(xb-A(b)\). An operator bound at \(s\) would bound this rate by \(s\). Taking the supremum in (EM3) proves \(S_U(x)\ge S(x)\), as required. \(\square\)

The profile prescription is for finite Lipschitz functions. The universal inequality and (EM2) do not impose that hypothesis on the competing models. The argument leaves open which profiles of unbounded endpoint slope or infinite thresholds occur.
