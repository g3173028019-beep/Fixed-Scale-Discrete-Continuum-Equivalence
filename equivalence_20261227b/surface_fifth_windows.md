# A linear number of simultaneous spectral windows at frequency \(N\)

This strengthens the count in [FW](five_lower_windows.md) and [the lower-bound article](lower.tex). The number of windows and their separation in energy are both of order \(N\) around energy \(N^2\). This implies the [signed fifth-order mass obstruction](surface_fifth.md), including on surfaces.

## 1. Statement

Let \(M\) be closed and connected, with smooth dimension \(d\ge2\), positive Laplacian \(L\) and probability volume. Use a real normalized eigenfunction \(f\) at a positive eigenvalue. Take either family of FW. The first is the unit sphere in any fixed finite span of distinct positive eigenlines. The second is
\[
       v=\sum_{j=1}^l c_j e^{-jtL} f^2,\qquad
       \sum_j c_j^2=1,\qquad 0<t_0\le t\le t_1<\infty .
\]

**Theorem SW.** Residually on smooth metrics, the spectrum is simple and for each such \(f\) and family there is a fixed positive integer \(D\) and an unbounded sequence \(N=D\,2^s\) such that
\[
 \begin{split}
   M_N&=N/D,\qquad \xi_i=N+Di,\qquad 0\le i<M_N,\\
   I_{i,N}&=(\xi_i^2-DN/3,\ \xi_i^2+DN/3),\\
   \inf_v\|{\bf1}_{I_{i,N}}(L)(fv)\|_2
                        &>\exp[-(\log N)^2]\qquad(0\le i<M_N).
 \end{split}                                                       \tag{SW1}
\]
The integer \(D\) may depend on the metric and family but not on the successful \(N\). The intervals have mutual gaps at least \(4DN/3\) and lie in \([N^2/2,5N^2]\) for large \(N\). The result holds residually also in every prescribed smooth conformal class on a surface. Countably many ranges \([1/k,k]\) suffice for simultaneous positive times.

## 2. Unit-speed tests

Choose a base metric satisfying [Lemma 4 and the surface implication (14)](lower.tex). Every input in either family is nonconstant, using cyclicity of \(f^2\) for the heat family. On surfaces the test \(T(f,v)=\langle df,dv\rangle_g\) is nonzero somewhere. Otherwise (14) gives \((Lf)dv+(Lv)df=0\), and pairing with \(df\) gives \(Lv=0\) on a dense set, a contradiction. Use coordinates with \(g^{pp}=1\) on the whole test box, by signed normal distance to a small hypersurface and extension of coordinates along its normal geodesics.

For \(d\ge3\) set \(G=g^{-1}, A=\sqrt{\det g}\,G\) and \(\mathcal J(A)=(\det A)^{-1/(d-2)}A\). Choose a point where \(df\odot dv\ne0\) by nonconstancy and density of the regular set of \(f\). In an orthonormal coframe at this point some elementary symmetric matrix \(B\) has \(D\mathcal J_I(B):(df\odot dv)\ne0\). Select a column \(p\) unused by that matrix and construct coordinates normal to a hypersurface with the prescribed orthonormal axes at the point and the \(p\)-th direction normal. Thus \(G^{pp}=1\) throughout the box, while \(B^{pj}=0\) for every \(j\). Use the constant coordinate matrix \(B\) and test
\[
                         T(f,v)=D\mathcal J_A(B):(df\odot dv).
\]

Compactness of the parameters gives finitely many tests with the maximum absolute value uniformly bounded below. Perturb the centers slightly to be distinct and shrink to disjoint boxes inside the original charts. In each take a nonzero fixed smooth cutoff \(\chi\) supported in its interior. Every parameter is detected with a uniform lower margin throughout at least one of the boxes.

These choices persist locally. Fix the small hypersurfaces and their coordinate patches and use normal geodesics for each nearby metric. The charts on smaller fixed boxes vary continuously in every finite smooth norm by smooth dependence of the geodesic equation and the unit normal on the metric. Their closures remain disjoint, and the coordinate zero columns persist. Continuity of the simple spectral prefix and compact heat family preserves the detection margins. In this initial neighborhood one may require a common positive lower bound on detected cutoff-weighted \(L^2\) norms and common bounds on metric coefficients through order four, their matrix inverses, volume densities and the \(C^4\) norms of \(\chi T(f,v)\). Only finitely many derivatives are used for these local constants.

## 3. A signed sum of packets in every box

For \(M_N=2^s\) there are signs \(\epsilon_i\) with
\[
  \left\|\sum_{i=0}^{M_N-1}\epsilon_i e^{\mathrm i(N+Di)y}
                                                     \right\|_\infty
                           \le\sqrt{2M_N}.                         \tag{SW2}
\]
Indeed the Rudin–Shapiro recursion starts at \(P_0=Q_0=1\) and uses
\[
       P_{j+1}=P_j+z^{2^j}Q_j,\qquad Q_{j+1}=P_j-z^{2^j}Q_j .
\]
Coefficient blocks are disjoint with entries \(\pm1\). On the unit circle the sum of squared moduli doubles at each step. Use \(z^N P_s(z^D)\) in (SW2). Its degree is at most \(2N\), so outside the unit disk the maximum modulus bound applied to its reversed polynomial costs at most \(|z|^{2N}\). Cauchy estimates on disks of radius \(1/N\) about the circle bound each \(j\)-th derivative in \(y\) by \(C_j N^j\sqrt{M_N}\).

Fix any metric in one of the initial neighborhoods and a smaller basic neighborhood of it. Choose an even integer \(m>d/2+8\) above all orders specifying the smaller neighborhood. In each normal box perturb by
\[
      a_N=N^{-m+1/4},\qquad
      \eta=a_N\chi\sum_{i=0}^{M_N-1}\epsilon_i\cos(\xi_i x^p),
\]
using \(g_N^{-1}=\mathcal J(A+\eta B)\) in dimension at least three and \(g_N=(1+\eta)^{-1}g\) on surfaces. Elsewhere the metric is unchanged. For \(j\le m-1\) the coefficient changes of \(L_N=L_{g_N}\) in \(C^j\) are \(O_j(a_N\sqrt{M_N}N^j)\). In the density divergence the extra derivative of the oscillation vanishes by the zero column of \(B\). On surfaces use \(L_N=(1+\eta)L\). The bound is \(O_m(N^{-1/4})\) at \(j=m-1\) and \(o(N^{-1})\) at \(j=2\). In particular the metrics are in the smaller neighborhood for large \(N\).

Write \(f_N,v_N\) for the moving inputs and \(H_N=f_N v_N\). As in FW, the uniform elliptic estimates through \(m-1\) and the bounds on fixed powers after positive heat time give uniform \(H^{m+1}\) bounds on \(f_N,v_N,L_Nf_N,L_Nv_N\). The inputs converge in \(C^5\) to their respective base functions uniformly over the parameters. For heat inputs one truncates at a fixed energy off the limiting spectrum, controls the \(L^2\) remainder by the positive lower time bound, then uses compactness. Define
\[
    A_{\nu,N}=\chi_\nu T_\nu(f_N,v_N),\qquad
    W_{i,N}=\sum_\nu A_{\nu,N}\cos(\xi_i x_\nu^{p_\nu}),
\]
where \(\nu\) indexes the boxes. The tests use the **base** coefficients. For all sufficiently large \(N\) the amplitudes have uniformly bounded \(C^4\) norm, and at least one has a fixed positive \(L^2\) lower bound. The constants for these facts can be fixed over the initial neighborhood, while the starting \(N\) can depend on the particular base and \(m\). Disjointness and integration by parts against the double-frequency cosine give
\[
                    \|W_{i,N}\|_{2,g_N}\ge c_0>0                  \tag{SW3}
\]
uniformly in \(i,v_N\). One may first use the base volume since the relative volume change tends uniformly to zero.

## 4. Projection at the moving metric

The unit-speed coordinates give
\[
             \|(L_N-\xi_i^2)^2W_{i,N}\|_{2,g_N}\le C_0 N^2.       \tag{SW4}
\]
Conjugate by each exponential in a box. The resulting second-order operator on the amplitude has coefficients of size \(O(N)\) through two derivatives. In particular the zeroth-order term \(\xi_i^2(g_N^{pp}-1)\) is \(o(N)\) in \(C^2\) by the preceding estimates and \(g^{pp}=1\) throughout the box. Applying the conjugated operator twice costs \(O(N^2)\) by the \(C^4\) amplitude bound. The constants \(c_0,C_0\) in (SW3)–(SW4) can be fixed in the initial neighborhood independently of \(m,D\), since only the indicated low-order bounds are needed eventually and \(\xi_i<2N\).

Let \(\Pi_i={\bf1}_{I_{i,N}}(L_N)\). By spectral calculus,
\[
   \|(I-\Pi_i)W_{i,N}\|\le 9C_0/D^2,\qquad
   \|\Pi_i W_{j,N}\|\le C_0/(D^2 |i-j|^2)\quad(i\ne j),
\]
using \(|\xi_i^2-\xi_j^2|\ge2DN|i-j|\). Fix \(D\) so large that the first error and the two off-diagonal series sum to less than \(c_0/2\). Hence
\[
                  \left\|\Pi_i\sum_j\epsilon_j W_{j,N}\right\|
                                               \ge c_0/2 .      \tag{SW5}
\]
This works for every \(i\) and every parameter simultaneously. The signs keep the perturbation small and do not affect the off-diagonal estimate.

Expand the product rule:
\[
  L_N H_N=B_N-2a_N\sum_i\epsilon_i W_{i,N}+E_N,\qquad
  B_N=(L_N f_N)v_N+f_N L_Nv_N-2g^{-1}:(df_N\odot dv_N).
\]
Then \(\|B_N\|_{H^m}=O(1)\) by Sobolev multiplication and \(\|E_N\|_2=O(a_N^2 M_N)=o(a_N)\) by (SW2) and the cometric Taylor expansion. Directly at the moving spectrum,
\[
                     \|\Pi_i B_N\|_2\le C N^{-m}.
\]
In fact \(L_N^{m/2}B_N\) is uniformly bounded in \(L^2\), since \(m\) is even, composition uses coefficient derivatives through order \(m-2\), and \(B_N\) has \(m\) bounded Sobolev derivatives. The interval starts above \(N^2/2\). These constants may depend on the chosen metric and \(m\). Since \(N^{-m}=o(a_N)\), (SW5) and the upper endpoint \(5N^2\) give \(\|\Pi_i(f_Nv_N)\|\ge c a_N N^{-2}>\exp[-(\log N)^2]\) eventually.

## 5. Fixing the number of windows on each residual subsequence

For fixed indices and compact time range the initial neighborhoods of Section 2 cover a dense set. Let \(\mathscr U_D\) be the union of all such neighborhoods for which the estimates of Sections 2–4 admit the given spacing integer \(D\). Their union over \(D\) is open dense. For fixed \(D,N\), simplicity through the required finite prefix and the strict inequalities in (SW1) are open, by retaining closed inner subintervals with endpoints off the spectrum as in FW. For every lower bound \(N_0\) the union of the success sets over \(N=D2^s\ge N_0\) is dense in \(\mathscr U_D\). Indeed the smaller neighborhood in Section 3 may require its own larger \(m\) while retaining the same \(D\).

Adjoin the exterior of \(\overline{\mathscr U_D}\) to each such open dense-relative set. The resulting sets are open dense in the full metric space. Intersect over all \(D,N_0\), and with \(\bigcup_D\mathscr U_D\). Every metric in this residual set admits at least one **fixed** \(D\) with arbitrarily large successful \(N\). Finally intersect over the countably many families and compact ranges. The surface variations stay in the assigned conformal class. \(\square\)
