# Removing the holding hypothesis from the mixed-time criterion

## 1. Result

Use the setup and notation of [DT](degree_times.md) and [DI](degree_times_interval.md). Fix a closed connected smooth source, one complete nonconstant finite band \(V\) through energy \(\Lambda\) with real orthonormal basis \(1,f_1,\ldots,f_m\), and strictly positive gaps. A comparison has a common probability law, bounded probes, reversible stochastic steps, the complete cutoff at each step and all mixed words. Uniform degree means a bound on the degree of the union support for the stated family.

**Theorem DH.** The following are equivalent.

1. There is a common bounded-degree comparison on some infinite set of distinct positive times.
2. At one positive time \(s\) there is a bounded-degree comparison whose reached isometry has at most \(D\) distinct energies at every row, for some finite \(D\).
3. There is a common comparison on an open interval of positive times with bounded-degree common support and a uniform positive holding probability.
4. There is one comparison on a ray of sufficiently large times with degree and holding bounds on each compact subinterval and one common law and band identification throughout.

The inputs in 1 and 2 need **no holding assumption**, no lower bound on the positive transition entries and no lower spectral restriction. The outputs in 3 and 4 can be taken positive semidefinite. The equivalence therefore holds separately in the positive semidefinite class. It also holds with a prescribed separated Euclidean dimension \(n\ge1\) and prescribed separation \(a>0\), with a finite jump bound on the applicable interval. In that setting the construction replaces each original site by uniformly many sites and uses only a fixed graph power on each compact interval. It need not retain the original values of the discrete probes or the old numerical jump bound.

The sparse-row implication of [DT, Section 2](degree_times.md) gives 1 to 2. The dilations of an interval by odd integers in DI give 3 to 4, and 4 gives 1 by restriction. The same finite-list variant of DI applies, with no input holding hypothesis, by interpolation on more times than the largest one-step union ball. We prove the new implication 2 to 3. The main point is to use a lazy step only for a new averaging channel. The old operator enters signed local calculations, where a diagonal lower bound is unnecessary.

## 2. Local selectors and the coupling of scales

Use counting coordinates on the original site space \(\ell^2(X)\). The old transition is a symmetric entrywise nonnegative contraction \(P\). Write \(\alpha_x>0\) for the square root of the stationary mass and \(e=1\) for the continuum unit. Let \(\mathcal H\) be the reached space, \(T=K_s|_{\mathcal H}\), \(g_i\) the old probes and \(A_i=M_{f_i}|_{\mathcal H}\) the reached multiplications. The single-step identities give an isometry \(U:\mathcal H\to\ell^2(X)\) with
\[
  Ue=\alpha,\qquad Uf_i=M_{g_i}\alpha,\qquad
  PU=UT,\qquad PM_{g_i}U=UT A_i .                                \tag{DH1}
\]
Put \(b_i=e^{-s\lambda_i}\), \(\beta=e^{-s\Lambda}\). The orthogonal complement \(H=\mathcal H\ominus V\) reduces \(T\). Write \(T_H=T|_H\), \(Q=U|_H\), and \(h_{pi}=\Pi_H(f_pf_i)\). Since the full smooth band is included and the heat spectrum is discrete away from zero,
\[
                     \|T_H\|<\beta .
\]
This strict gap is on the **smooth reached complement**. The original atomic transition may have hidden spectrum accumulating at \(\beta\) from below.

Let \(\Delta\) bound the closed one-step ball size, \(M=D\Delta\), \(L=3M+2\), and set \(R_j=\sum_{k=0}^jP^k\). All matrix absolute-value estimates below are entrywise in counting coordinates. By [DI1](degree_times_interval.md), for \(f\in C^{2M}([0,1])\) there is a symmetric matrix
\[
  E(f)=P Z_f P,\qquad |E(f)|\le C\|f\|_{C^{2M}} R_L .
\]
DI1 used no holding assumption. In particular (DH1) yields
\[
   E(f)U=U T^2 f(T),\qquad
   E(f)M_{g_i}U=U T^2 f(T) A_i .                                \tag{DH2}
\]
For each distinct multiplier in \(V\), including 1, choose a fixed smooth function \(f\) for which \(r^2 f(r)\) is one at that multiplier and zero at every other reached multiplier. Such functions exist by isolation from zero and the rest of the reached spectrum. Denote the resulting \(E(f)\) by \(F_0\) for 1 and \(F_i\) for \(b_i\). In case of multiplicity use the selector of the **whole** eigenspace, so \(F_i=F_j\) if \(b_i=b_j\). No idempotence is required on the hidden complement.

For \(1\le p,i\le m\) define a real matrix
\[
 C_{pi}=\tfrac12\left(
    F_0 M_{g_i}F_i M_{g_p}+F_0 M_{g_p}F_p M_{g_i}
                 \right).
\]
This is symmetric in its **indices** \(p,i\). As an operator it need not be self-adjoint. Boundedness of the old probes, the estimates for \(E(f)\) and \(R_L^2\le (L+1)R_{2L}\) give \(|C_{pi}|\le C R_{2L}\) with a finite common constant. Moreover
\[
        C_{pi}Qv=\alpha\langle h_{pi},v\rangle\quad(v\in H),
        \qquad C_{pi}^*\alpha=M_{g_p}Uf_i .                      \tag{DH3}
\]
For the first equality apply (DH2) twice. The unaveraged first term acts on \(Uv\) by the scalar \(\langle f_i,\Pi_{b_i} A_pv\rangle=\langle f_if_p,v\rangle\) times \(\alpha\). Here \(\Pi_{b_i}\) denotes the reached multiplier projection. For the adjoint use \(F_0\alpha=\alpha\), \(F_i M_{g_i}\alpha=Uf_i\) and \(M_{g_p}Uf_i=M_{g_i}Uf_p\). These two identities allow a single coupling to work in both directions, including when the old multiplication has a nonzero defect.

Choose \(\|T_H\|<\gamma_0<\gamma<\beta\). Let \(\chi\) be smooth, equal to one on \([0,\|T_H\|]\) and zero on \([\gamma_0,1]\). For real \(t\) sufficiently large put
\[
           S_t=E\big(\chi(r)\,r^{t-2}\big).
\]
For every \(0\le j\le2M\) the \(j\)-th derivative of the argument of \(E\) has norm bounded by \(C(1+t)^{2M}\gamma_0^{t-2-2M}\le C'\gamma^t\). By (DH2),
\[
\begin{split}
 |S_t|&\le C\gamma^t R_L,\qquad \|S_t\|\le C'\gamma^t,\\
 S_tU&=Q T_H^t\Pi_H,\qquad
 S_t M_{g_p}U=Q T_H^t\Pi_H A_p .
\end{split}                                                       \tag{DH4}
\]
All constants so far are independent of \(t\). In particular \(S_t C_{pi}^*\alpha=Q T_H^t h_{pi}\). The estimate uses only the finite number of reached energies in each old row. It is independent of the multiplicities of the individual energies.

## 3. Moving a sparse coupling into finite conditional labels

Write \(R=R_{2L}\) and \(Y(x)=\{y:R_{xy}>0\}\). These sets have uniformly bounded cardinality. On the allowed pairs define
\[
        d_{xy}=\frac{R_{xy}}{\big(\sum_z R_{zy}^2\big)^{1/2}},
          \qquad \frac{R_{xy}}{2L+1}\le d_{xy}\le R_{xy}.
\]
The bounds follow from \(R_{yy}\ge1\) and \(\|R\|\le2L+1\). The map
\[
         (Jv)_{x,y}=d_{xy}v_y,\qquad
         J:\ell^2(X)\longrightarrow\bigoplus_x\mathbb R^{Y(x)}
\]
is an isometry by column normalization. Set
\[
    \widetilde Q=JQ,\qquad \widetilde S_t=J S_t J^*,\qquad
          D_p(x)=\operatorname{diag}(g_p(y):y\in Y(x)).
\]
Thus \(D_p J=J M_{g_p}\) for the direct sum \(D_p\) of those local matrices. For \(y\in Y(x),v\in Y(z)\), the corresponding entry of \(\widetilde S_t\) satisfies
\[
 \begin{split}
   |(\widetilde S_t)_{(x,y),(z,v)}|
        &\le C\gamma^t R_{xy}(R_L)_{yv} R_{vz}\\
        &\le C'\gamma^t (R_{5L})_{xz}.                           \tag{DH5}
 \end{split}
\]
Indeed the indicated product is one nonnegative summand of \(R R_L R\), whose polynomial coefficients are bounded by a constant depending on \(L\). The weights \(d_{xy}\) are important. Uniformly splitting a row over its neighbors would lose this estimate at edges of very small counting weight.

We need a finite conditional probability law \(\nu_x\) of centered orthonormal real labels \(Y_1,\ldots,Y_m\) and \(Z_y\), \(y\in Y(x)\), at each cell \(x\). Write \(Z\) for this last column. Prescribe
\[
\begin{split}
  \mathbb E_x Y_pY_iY_j &= \int f_p f_i f_j,\\
  \mathbb E_x Y_pY_i Z_y &= C_{pi}(x,y)/d_{xy},\\
  \mathbb E_x Y_p ZZ^{\mathsf T} &= D_p(x).
\end{split}                                                       \tag{DH6}
\]
Unspecified triple entries may be zero. These equations specify a symmetric third tensor with entries bounded uniformly in \(x\), by (DH3)'s entry bound and the lower estimate for \(d_{xy}\). In particular there is no division by the old site mass.

Here is an elementary realization with bounded outcomes and probabilities bounded below independently of \(x\). In each of the finitely many possible dimensions \(k=m+|Y(x)|\), choose finitely many unit vectors \(u_l\) whose cubes form a basis of symmetric third tensors. They span by polarization, or by vanishing of a cubic on every vector. Write the desired tensor as \(\sum_l a_l u_l^{\otimes3}\). Its coefficients are uniformly bounded in each fixed basis. Fix \(\delta>0\) so small that \(\delta\sum_l u_l u_l^{\mathsf T}\le I/2\). Take independent centered scalar variables \(\xi_l\) with variance \(\delta\) and third moment \(a_l\). Explicitly choose values \(A,-B\) solving \(AB=\delta\), \(A-B=a_l/\delta\), \(A,B>0\), with probabilities \(B/(A+B),A/(A+B)\). The values are uniformly bounded and the two probabilities are bounded below since \(a_l\) ranges over a compact interval. Add an independent symmetric sign vector with its covariance transformed by the positive square root of \(I-\delta\sum_lu_lu_l^{\mathsf T}\) to \(\sum_l\xi_lu_l\). This gives precisely the requested covariance and third tensor because mixed terms between centered independent summands vanish. The independent product outcomes serve as the sites within the cell. Their number and the label bounds are uniform, and their probabilities have a common positive lower bound. This proves (DH6) with all needed size controls.

## 4. A genuine holding floor and the entire cutoff

Fix a sufficiently large number \(A\), to be specified by the estimates below, and use \(A\le t\le A+1\). The actual first family of times will be \(st\). On the old cell space put
\[
     \epsilon=\beta^{A+1}/8,\qquad
     B=(1-\epsilon)((I+P)/2)^N
                        +\frac{\epsilon}{5L+1}R_{5L}.
\]
Both summands before weighting are reversible stochastic motions in the old probability coordinates. They are symmetric and nonnegative entrywise in counting coordinates, and each fixes \(\alpha\). On \(\alpha^\perp\), \(P\) has spectral upper bound \(r_*=\max(\{\beta\}\cup\{b_i:i>0\})<1\). Choose the finite integer \(N\ge5L\) so large that \(((1+r_*)/2)^N\le\epsilon\). Hence
\[
       \|B|_{\alpha^\perp}\|\le2\epsilon,\qquad
       B_{xz}\ge\epsilon(R_{5L})_{xz}/(5L+1),\qquad
       B_{xx}\ge\epsilon/(5L+1).                               \tag{DH7}
\]
The holding and the extra powers here affect only the new averaging motion. They do not replace heat by a polynomial on the prescribed band.

Give the new sites \((x,\omega)\) masses \(\alpha_x^2\nu_x(\omega)\). Use conditional orthonormal coordinates in each cell, with the extra factor \(\alpha_x\) for counting coordinates on coefficients. On the conditional unit use the matrix \(B\). On each \(Y_i\) channel use \(b_i^t B\). On the \(Z\) channels together use \(\widetilde S_t\). Give all remaining directions zero action. Call this symmetric operator \(B_t\). The counting-coordinate entry from \((x,\omega)\) to \((z,\omega')\), divided by \(\sqrt{\nu_x(\omega)\nu_z(\omega')}\), is
\[
 B_{xz}\left(1+\sum_{i=1}^m b_i^t Y_i(x,\omega)Y_i(z,\omega')\right)
             + Z(x,\omega)^{\mathsf T}(\widetilde S_t)_{xz}Z(z,\omega').
                                                                    \tag{DH8}
\]
The absolute correction inside the parentheses is at most \(C r_*^A\). By (DH5)–(DH7) the absolute second term is at most \(C'\gamma^A\beta^{-A-1} B_{xz}\). The constants are independent of \(A,N\) because the conditional laws were fixed first. Since \(\gamma<\beta\), choose \(A\) sufficiently large that both errors are at most \(B_{xz}/4\) after including the prefactor, and also \(\|S_t\|\le C'\gamma^A<\beta^{A+1}\). Then (DH8) lies between \(B_{xz}/2\) and \(3B_{xz}/2\). This proves positivity on the fixed support and zero off that support. The vector \(\widetilde\alpha_{x,\omega}=\alpha_x\sqrt{\nu_x(\omega)}\) is fixed. Transforming back from counting coordinates therefore gives a reversible stochastic matrix. Its holding probability at \((x,\omega)\) is at least \(\nu_x(\omega)\epsilon/(2(5L+1))\), uniformly positive throughout.

The unit and \(Y_i\) are global eigenfunctions at \(1,b_i^t\). On their orthogonal complement the norm of \(B_t\) is bounded by \(\max(2\epsilon,\|S_t\|)<\beta^{A+1}\le\beta^t\). This proves the full cutoff and also prevents negative hidden spectrum from entering the cutoff on squaring. The size of the support of each row is uniformly bounded, since it lies over the \(N\)-step ball of the old support, with uniformly many outcomes per cell.

## 5. Exact action on mixed words

In the new conditional counting coordinates define the isometry \(\widetilde U\) by sending \(e\) to \(\alpha\) on the mean channel, \(f_i\) to \(\alpha\) on its \(Y_i\) channel, and \(v\in H\) to \(\widetilde Qv\) on the high channels. These are pairwise orthogonal isometric maps. Equations (DH4) and (DH7) give \(B_t\widetilde U=\widetilde U T^t\).

We verify the second propagated identity
\[
                  B_t M_{Y_p}\widetilde U=\widetilde U T^t A_p . \tag{DH9}
\]
It is immediate on the unit. On input \(f_i\), before applying \(B_t\), the mean and low coefficients are \(\alpha\delta_{pi}\) and \(\alpha\int f_p f_i f_j\), respectively, by (DH6). The high coefficient at \((x,y)\) is \(\alpha_x C_{pi}(x,y)/d_{xy}\). Applying \(J^*\) maps this high vector to \(C_{pi}^*\alpha\), so after propagation its high part is \(J S_t C_{pi}^*\alpha=\widetilde Q T_H^t h_{pi}\), as required.

On input \(v\in H\), multiplication by \(Y_p\) gives zero mean and the low coefficient in channel \(i\) at \(x\) equal to
\[
       \sum_{y\in Y(x)}
              \frac{C_{pi}(x,y)}{d_{xy}}\,d_{xy}(Qv)_y
                         =\alpha_x\langle h_{pi},v\rangle .
\]
This is (DH3). Its propagation gives exactly the required multiple of \(b_i^t\). The high vector before propagation is \(D_p\widetilde Qv\), by the last line of (DH6). Its image is
\[
        \widetilde S_t D_p\widetilde Qv
                    =J S_t M_{g_p}Uv
                    =\widetilde Q T_H^t\Pi_H A_p v .
\]
Unused directions vanish. This proves (DH9) on all inputs. The same isometry works at every time, so these identities iterate through all mixed words with strictly positive gaps.

Finally use the squared transitions \(B_t^2\) at times \(2st\) to obtain positive semidefinite steps. They have the same support across the interval, a uniform holding floor and the correct closed cutoff. The two identities continue to hold with \(T^{2t}\). The new jumps lie over a graph power of index \(2N\). For an old \(a\)-separated placement with jump bound \(J_0\) in \(\mathbb R^n\), let \(K_0\) bound the number of outcomes per cell. Scale each old position by \(K_0+1\), and put the outcomes at offsets \(ja e_1\), \(0\le j<K_0\). Pairs in distinct cells have distance at least \(2a\), and the jump bound is at most \(2N(K_0+1)J_0+(K_0-1)a\). Thus no spatial dimension is added. If the old positive moving probabilities also have a common lower bound, the lazy \(N\)-th power has such a lower bound on its support, and (DH8) and the conditional probability floor preserve it. Restricting to the interior of the constructed interval proves 3 and completes the theorem. \(\square\)

The result permits a new finite fiber at each site and a later time interval of one's choice within the construction. It does not prove that the original rows, original labels and original probabilities can be continued unchanged to a neighborhood of their original time.

## 6. A finite test of the two coupling directions

For a diagnostic with zero holding, negative spectrum and a nonzero multiplication defect, take sixteen equiprobable sites indexed by independent signs \((c,X,H_0,V_0)\) and set
\[
    Y=X\sqrt{1+\sqrt{2/3}\,H_0},\qquad
    Z=\tfrac{\sqrt3}2 H_0+\tfrac12 V_0,\qquad
    P_{xy}={\bf1}_{c_x\ne c_y}\,
             (1+bY_xY_y+rZ_xZ_y)/8
\]
with \(b=1/4,\ r=2/25\). There is a clock eigenvalue \(-1\). In counting coordinates \(U=(1,Y,Z)/4\) has orthonormal columns, \(T=\operatorname{diag}(1,b,r)\) and
\[
   A=\begin{pmatrix}0&1&0\\1&0&1/\sqrt2\\0&1/\sqrt2&0\end{pmatrix}.
\]
The moment \(\mathbb E(Y^2Z)=1/\sqrt2\) gives \(PM_YU=UTA\) while \(\|M_YU-UA\|_{\rm HS}=\sqrt{2/3}\). Write \(U=(\alpha,u,q)\). Using \(F_0=\alpha\alpha^*\), \(F_1=uu^*\), \(S_t=r^tqq^*\), and \(R=\sum_{j=0}^{16}P^j\), I checked (DH3), column normalization in \(J\), both contractions of \(C_{11}(x,y)/d_{xy}\) and the subsequent high action at \(t=3,3.125,6.5,13,18\). The largest entry residual was below \(3\cdot10^{-16}\), dividing out \(r^t\) for the propagated high identities. This finite diagnostic tests the coupling algebra. It does not test the infinite sparse interpolation or instantiate the final conditional probability law.
