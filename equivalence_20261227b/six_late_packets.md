# A square-root exponential spectral test for a radial family

Use the open Banach ball, \(a,m,L_b\), and \(f_0=\sin x\) of [SG6](six_late_three.md). This proof supplies its assertions 2 and 3. The scalar coefficient perturbations are chosen in a fixed order-two Gevrey norm to make the same example compatible with a three-dimensional construction.

## 1. Uniform heat families

Fix rational \(\sigma>0\), an integer \(C\ge1\), and \(\delta>0\) rational. At a given \(b\) take the compact family
\[
      \mathcal V_b=
        \{v=e^{-\sigma L_b}u:\|u\|_{2,b}\le C,\quad
                            \operatorname{dist}_{2,b}(v,\mathbb R)\ge\delta\}.
\]
The functions are real. This family has a closed sequential graph with smooth compactness over every convergent sequence of the parameters \(b\) in the Banach ball. Indeed its members have uniform bounds on all fixed powers of the operators, giving smooth precompactness by ordinary elliptic estimates, with the Neumann reflections. The inverse-heat bound passes to the limit by restricting it first to each finite spectral prefix. Spectral projections of the simple levels are continuous by the fixed-domain resolvent formula.

**Lemma SW.** On a residual set of \(b\)'s, for every such family and arbitrarily large integers \(N\), there are \(\lfloor N/\log N\rfloor\) or more disjoint spectral intervals satisfying (P1).
\[
 \begin{split}
       &I_j\subset[c_b N^2,C_b N^2],\qquad
                           \operatorname{dist}(I_j,I_k)\ge c_b N
                                                       \quad(j\ne k),\\
       &\inf_{v\in\mathcal V_b}\|
                      \mathbf1_{I_j}(L_b)(f_0 v)\|_2
                                      > e^{-A\sqrt N}.
 \end{split}                                                      \tag{P1}
\]
The positive constants in (P1) are fixed for the chosen family and metric.

All constants controlling the upper exponent \(A\) and the relevant operator estimates must be independent of the analytic approximant chosen in the Baire argument, or must be localized on fixed open subfamilies. For a constant upper exponent we use the uniform first-derivative bounds in the analytic extension argument of Section 2.

Take as windows the groups of Neumann indices \(|n-n_j|\le J\), where \(n_j\) are evenly spaced even positive integers in \([N,2N]\). Each group consists of a finite consecutive list of simple spectral levels. Endpoints may be chosen between the surrounding levels. Strict lower estimates on all these projections are open by the compactness observation and continuity of the finite spectral projections. Near any fixed metric, the arclength representation has eigenvalues \(\kappa_b^2n^2+O(1)\) with uniform constants, by the bounded potential in Section 4 of SG6. Thus gaps of a fixed positive number of indices give gaps at least \(c_b N\).

## 2. Analytic base and many packets

To prove density in any open subball, choose a trigonometric polynomial \(b\) in it and keep this base fixed while increasing \(N\). Use its normalized arclength \(t=t(x)\in[-\pi/2,\pi/2]\), with \(t'=\kappa a^{-1/2}\), extended as an odd map \(t(x+\pi)=t(x)+\pi\). Let \(L=L_b\). The Hilbert norm can be conjugated to uniform measure in \(t\) by a fixed analytic positive factor, denoted by \(U\), with \(U v(t)=\sqrt{m(x(t))\sqrt{a(x(t))}/\kappa}\,v(x(t))\) up to normalization. We use the doubled circle and the Neumann reflection throughout. By analyticity of this base the normalized eigenbasis \(\psi_n\) of \(L\) satisfies an exponential Fourier localization bound in these coordinates.
\[
        \|e^{c_b ||k|-n|}\widehat{U\psi_n}(k)\|_{\ell^2_k}
                                                    \le C_b .    \tag{P2}
\]
This is the same diagonal-inverse argument as in Section 2 of SL. The analytic potential has an exponentially summable Fourier series and the inverse away from \(\pm n\) has norm \(O(1/n)\). It also follows, by the same equation and real normalization, that \(U\psi_n\) differs in \(L^2\) by \(O(1/n)\) from the signed normalized free mode. That free mode is \(\cos nt\) for even \(n>0\) and \(\sin nt\) for odd \(n\), each with normalization \(\sqrt2\).

For an integer spacing \(S\), even and fixed sufficiently large below, take \(n_j\) to be the multiples of \(S\) in \([N,2N]\). Set
\[
       D_N=\sum_j\cos(n_j t(x)),\qquad
       \eta_N=e^{-A_0\sqrt N},\qquad b_N=b+\eta_N D_N .
\]
The perturbation preserves evenness and \(\pi\)-periodicity. The constant \(A_0\) can be chosen uniformly over all analytic base points of the prescribed small ball. Indeed the real derivative \(t'\) has a uniform bound there. For each fixed analytic base take some possibly tiny complex strip where its extension has at most twice that uniform bound. By integration vertically, \(|\operatorname{Im}t(x+i y)|\le C |y|\) on this strip with \(C\) independent of the base. The Fourier coefficients of an individual cosine are bounded by 1 and, beyond \(|k|\ge 4 C N\), also by \(e^{-c_b |k|}\) by contour shifting. The norm \(\|\cos(n_j t)\|_{\mathcal B}\) is therefore at most \(C_b(1+N)e^{2\sqrt{C N}}\). Choose \(A_0>2\sqrt C+2\). Then \(b_N\to b\) in the Banach algebra and in every smooth norm.

In the fixed \(x\) variable there is the exact formula
\[
   L_N=L_{b_N}=L+\eta_N D_N Q,\qquad
           Q=-\cos^2 x\,\partial_x^2-\sin x\cos x\,\partial_x . \tag{P3}
\]
There is no differentiated fast factor. The two volume densities differ in \(C^0\) by \(O(\eta_N N)\) directly from (G1) and normalization. We will use
\(\|D_N\|_\infty=O(N),\ \|D_N\|_{2,b}=O_b(\sqrt N)\) by the arclength Fourier representation.

## 3. Controlling the baseline terms to smaller order than the packet amplitude

Write \(v_N\in\mathcal V_{b_N}\) and \(w_N=v_N\) or \(L_N v_N\). Let \(\Pi_0\) denote the projection of the **fixed** operator \(L\) to indices \(n\le N/8\). Then
\[
                     \|(I-\Pi_0)w_N\|_{H^1}
                                \le C_b\eta_N/\sqrt N .         \tag{P4}
\]
To prove it expand \(w_N\) in the moving eigenbasis. Terms with \(n>N/16\) have total \(H^1\) norm \(O(e^{-cN^2})\) by the heat bound and the uniform quadratic growth of energies. For \(n\le N/16\), the moving eigenvalue lies below the fixed levels above \(N/8\) by a constant times \(N^2\), since the arclength factors converge. Apply \(I-\Pi_0\) to
\[
       (L-\lambda_{n,N})\psi_{n,N}=-\eta_N D_N Q\psi_{n,N}.
\]
On the indicated range the inverse maps \(L^2\) to \(H^1\) with norm \(O(1/N)\) by the spectral theorem. The right-hand side norm is bounded by \(C_b\eta_N\sqrt N(1+n)^C\) by (P3) and uniform elliptic estimates on the individual normalized moving modes in \(C^2\). The polynomial factor is summable against the input heat coefficients, proving (P4). This is why the square-root estimate for the norm of \(D_N\) was retained.

Put
\[
     H_N=f_0 L_Nv_N-2a f_0'v_N',\qquad
     H_N^0=f_0\Pi_0 L_Nv_N-2a f_0'(\Pi_0 v_N)' .
\]
By (P4), \(\|H_N-H_N^0\|_2\le C_b\eta_N/\sqrt N\). Also \(H_N^0\) is uniformly bounded in every fixed smooth norm, by the bounds on the inputs applied to fixed spectral powers and the fixed Neumann reflection. Its fixed spectral tail above \(N/3\) is bounded by \(C_b e^{-c_b N}\). Indeed (P2) and the analogous bound after one derivative, with a polynomial cost in \(n\), give exponential Fourier concentration of the inputs to \(H_N^0\) below \(N/8\). Multiplication by the analytic coefficients and the arclength changes in the first derivative preserve an exponential off-diagonal bound with a smaller exponent. Pairing against (P2) again and summing for \(n>N/3\) proves the tail estimate. Only the base perturbation is used here, so its analytic strip can be fixed independently of \(N\).

For any fixed number \(J\) of surrounding indices and \(n\) in any of the windows, we have
\[
                      |\langle \psi_{n,N},H_N\rangle_{b_N}|
                                                      =o(\eta_N) . \tag{P5}
\]
Indeed use (P4) and the exponential tail just proved to reduce to the fixed projection of \(H_N^0\) through \(N/3\). For a fixed basis member \(\psi_i\) in this projection, self-adjointness of the moving operator gives
\[
       |\langle\psi_{n,N},\psi_i\rangle_{b_N}|
        \le \eta_N\,\frac{\|D_N Q\psi_i\|_{2,b_N}}
                                  {|\lambda_{n,N}-\lambda_i|}
        \le C_b\eta_N N^{-1}(1+i)^C .
\]
The denominators have size at least \(c_b N^2\). The uniform smooth bounds of \(H_N^0\) allow summation with the indicated polynomial weight by taking sufficiently many fixed spectral powers. This proves (P5) without estimating the tiny packet by a polynomial error.

## 4. Lower bounds in the moving windows

In the base arclength coordinates define \(G_N=U(\cos^2 x\, f_0' v_N')\). For a nonempty family this has norm bounded below by a positive constant uniformly for large \(N\). Otherwise a convergent subsequence of the \(v_N\)'s would have derivative zero throughout the interior, contradicting the fixed distance from constants. All its fixed Sobolev norms are uniformly bounded, including on the doubled circle by reflection. If no admissible inputs occur the lower assertion is vacuous.

Choose \(J\) large and fixed so the Fourier coefficients of \(G_N\) in \([-J,J]\) have norm bounded below by a fixed positive constant. In the \(2J+1\) frequencies centered at positive \(n_j\), the term \(G_N\cos(n_j t)\) contains one half this coefficient vector. The unwanted translates, including the negative-frequency copies, have combined norm at most
\[
                 C_J\sum_{k\ne0}(1+|k|S-J)^{-2}+O_J(N^{-1}),
\]
by the uniform coefficient bounds from two derivatives. Take the even spacing \(S>2J+2\) sufficiently large. Thus the projection of \(D_N G_N\) onto each free Neumann window has norm bounded away from zero. The use of positive Fourier frequencies suffices because the whole function satisfies the endpoint reflection symmetry. By (P2) the change from free modes to the actual fixed modes in that window costs \(O_J(N^{-1}\sqrt N)\) in norm since \(\|D_N G_N\|_2=O_b(\sqrt N)\).

For the moving modes in these windows, one can keep consistent signs with \(\|\psi_{n,N}-\psi_n\|_2=O_b(\eta_N N^C)\). To check this, the min-max comparison of the energy and mass forms gives \(|\lambda_{n,N}-\lambda_n|=O_b(\eta_N N^3)\). The gaps to all other fixed modes are bounded below by \(c_b N\) at these indices. Project (P3) onto the other fixed modes and apply the inverse there to obtain the asserted estimate, using the polynomial elliptic bounds, and normalize with the changed volume. Thus changing the bases and volume in the window lower bound costs \(o(1)\), since the test has norm \(O_b(\sqrt N)\) and the windows contain a fixed number of indices. We have proved
\[
       \|\Pi^{(N)}_j(D_N\cos^2 x\, f_0'v_N')\|_{2,b_N}\ge c_1>0
\]
uniformly, where \(\Pi^{(N)}_j\) denotes the moving spectral projection onto the \(j\)-th window. Now
\[
             (L_N-1)(f_0 v_N)=H_N-2\eta_N D_N\cos^2 x\, f_0'v_N' .
\]
Combining the last bound and (P5) gives
\[
                     \|\Pi^{(N)}_j (f_0 v_N)\|_{2,b_N}
                               \ge c_2\eta_N/N^2
                               >e^{-(A_0+1)\sqrt N}
\]
for all large \(N\). This is uniform over the entire moving family.

For each fixed heat family and \(N_0\), take the union over \(N\ge N_0\), \(J\ge1\) and even \(S>2J+2\) satisfying \(\log N\ge 2S\), of the open strict projection tests with \(A=A_0+1\). One may additionally require the number of selected windows to be at least \(N/\log N\) and the indices of all the windows to lie between \(N/2\) and \(3N\). The construction above keeps \(J,S\) fixed as \(N\) increases, so it proves density. Countable intersection gives (P1) with the stated count. At a resulting metric the bounds on the energies and the gap lower bound follow from the Neumann quadratic estimate and the separated indices.

For any \(v\in\operatorname{ran} e^{-\tau L_b}\) nonconstant, some family tested above contains \(v\), by choosing \(\sigma<\tau\). If \(f_0 v\) were in the same heat range, its norm on each indicated window would be \(O(e^{-c_b\tau N^2})\), a contradiction. Every unit sphere of a fixed finite list of positive even modes is contained in a single such family, for sufficiently large \(C\) and \(\delta<1\). Normalizing \(f_0\) changes only a constant. Thus (P1) gives both assertions needed in SG6. \(\square\)
