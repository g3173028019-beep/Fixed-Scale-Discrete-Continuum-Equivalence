# DS. A short step forces many reached energies in evaluation rows

## 1. Statement

Let \(F=(f_1,\ldots,f_b)\) be real orthonormal centered eigenletters of a nonconstant complete finite Laplace band on a closed connected smooth probability manifold. Write \(L\) for the nonnegative Laplacian. Use exact positive-gap words through order \(N\ge4\), or every order, including all positive iterates of a step \(t>0\), and the usual unital band isometry with its restricted actions. As in [F](../dcet2/lead_frame.md) let \(j=\lfloor N/2\rfloor\), \(W_j\) be the closed smooth half space and \(U:W_j\to L^2(\pi)\) the Gram isometry of any comparison, in probability coordinates. For infinite order take the closed union. Write \(P\) for the stochastic step, \(G=UF\) and
\[
    k_x=\#\{\lambda:\Pi_\lambda U^*(\mathbf1_x/\pi_x)\ne0\},
       \qquad R=\min(N,t^{-1/2}).
\]
The projections are for distinct energies in \(W_j\). Constants below need no common bound on the discrete letters, no lower mass bound, no positive semidefiniteness and no assumption on the hidden cutoff.

**Theorem DS.** One always has
\[
         \sum_x\pi_x k_x\ \ge\ c\log(2+R).                       \tag{DS1}
\]
Suppose there are real \(a,\phi\in C_c^\infty(\mathbb R^b)\) with \(a(F)\ne0\) in \(L^2\) and \(|d(\phi(F))|=1\) on a neighborhood of the support of \(a(F)\). Then
\[
         \sum_x\pi_x k_x\ \ge\ c(1+R).                            \tag{DS2}
\]
This hypothesis holds for an embedding band by taking a short geodesic distance coordinate on a small patch and extending it and a cutoff from the embedded manifold to the ambient space. A nonzero cutoff in a regular interval of one observed coordinate \(f\) with \(|df|^2=q(f)>0\) smooth there also suffices, by integrating \(q^{-1/2}\).

In dimension \(n\) with jump divided by spacing \(A\), \(r>n\) rationally independent common positive steps imply
\[
                 1+A\ \gtrsim\ \big(\sup_x k_x\big)^{1/n-1/r}.
                                                                    \tag{DS3}
\]
For infinitely many common times replace \(1/r\) by zero. Indeed times summed on paths of length at most \(l\), including zero, give \(\binom{l+r}r\) distinct translates of an evaluation row in the span on a ball with at most \((1+2Al)^n\) sites. On any \(k\) occupied levels the translates have rank the minimum of \(k\) and their count by exponential interpolation. Choose \(l\asymp_r k^{1/r}\) large enough, or \(l=1\) with infinitely many steps. Thus at uniform jump ratio and growing order, **all individual listed steps stay away from zero** in the high-rank setting, even if the lists and comparison laws vary. It suffices to use an independent sublist of length \(n+1\), independently of \(t\). More generally (DS1) gives the same conclusion from a uniform bound on the mean number of occupied levels.

## 2. The finite-depth phase estimate

Let \(K=e^{-tL}\) and \(B=UK\Pi_{W_j}\) on the entire smooth \(L^2\). For \(v\in W_{j-1}\), the propagated multiplier identity and stationarity give
\[
 \|B(f_pv)-g_pBv\|_{L^1(\pi)}
 \le {\bf E}\, |g_p(X')-g_p(X)|\, |(Uv)(X')|
 \le \sqrt{2(1-e^{-t\lambda_p})}\,\|v\|_2 .                    \tag{DS4}
\]
Here \((X,X')\) is a stationary transition, \(g_p=Uf_p\), and Cauchy–Schwarz uses only \(\|g_p\|_2=1\). For arbitrary \(v\) the left side is at most \((1+\|f_p\|_\infty)\|v\|_2\). These are estimates for a positive wait, including on the input side. Compare [Q3](../dcet2/review_critical.md).

The space \(W_{j-1}\) contains all polynomials in \(F\) of total degree at most \(j-1\), by heat reduction and injectivity as in F. We shall use the following elementary estimate. Fix smooth compactly supported \(a,\phi\) and put \(H_s(z)=a(z)e^{is\phi(z)}\). For some \(\epsilon>0\), every \(D>0\), \(0\le s\le\epsilon j\), \(|\eta|\le\epsilon j\), the distance of \(e^{i\eta\cdot F}H_s(F)\) to \(W_{j-1}\) in \(L^2\) is at most \(C_D j^{-D}\). In fact take a cube \([-b_0,b_0]^b\) containing the range and substitute \(z_p=b_0\cos\theta_p\). In the Fourier series on this angular torus, the coefficients with \(|k|_1\ge j\) are \(O_D((1+|k|)^{-D-b-1})\) uniformly. In one coordinate with largest \(|k_p|\), the derivative of the total phase has magnitude at least \(|k_p|/2\) for small enough \(\epsilon\), and all higher derivatives are \(O(|k_p|)\). Integrate by parts repeatedly. The sum of the remaining modes is a polynomial of degree at most \(j-1\) because the function is even in each angular coordinate. The estimate holds also for \(a=1,\phi=0\). For infinite depth the error is zero by polynomial approximation.

For \(h=H_s(F)\) differentiate \(e^{-iu\eta\cdot G}B(e^{iu\eta\cdot F}h)\) for \(0\le u\le1\), using (DS4) after the preceding approximation. This gives
\[
 \|B(e^{i\eta\cdot F}h)-e^{i\eta\cdot G}Bh\|_1
       \le C_D |\eta|(\sqrt t+j^{-D})\qquad (|\eta|\le\epsilon j).
\]
For larger \(\eta\) use \(2\|h\|_2\). Fourier inversion against any fixed \(\psi\in C_c^\infty(\mathbb R^b)\) now gives
\[
        \|B(\psi(F)h)-\psi(G)Bh\|_1
                      \le C_D(\sqrt t+j^{-D}) .
\]
First use this estimate with \(h=1,\psi=a\) and \(B1=1\). Then differentiate \(e^{-is\phi(G)}BH_s(F)\), taking \(\psi=\phi\). Integration gives
\[
      \|BH_s(F)-a(G)e^{is\phi(G)}\|_1
                 \le C_D(1+s)(\sqrt t+j^{-D})
                         \quad(0\le s\le\epsilon j).              \tag{DS5}
\]
All functions differentiated here are bounded for a fixed model. The first derivative also makes sense in \(L^1\) by the individual \(L^2\) bounds. The constants in the final estimate are independent of the microscopic labels.

## 3. Counting occupied spectral windows

Take \(a\) nonnegative with \(A_0=\int a(F)>0\). Integrating (DS5) at zero and using preservation of the mean gives \(\int a(G)\,d\pi\ge 3A_0/4\) for \(R\) large. For \(s\le c_0R\) with \(c_0>0\) sufficiently small, (DS5) with \(D=2\) implies \(\|BH_s(F)\|_1\ge A_0/2\).

For (DS1) choose a closed regular-value interval for one nonconstant \(f_p\) inside its range. Such an interval exists by Sard's theorem and compactness. Support the cutoff inside its preimage in the observed coordinates and let \(\phi(F)=f_p\) on a neighborhood of the support. For \(A=a(F)\), \(\Phi=\phi(F)\) and \(h_s=Ae^{is\Phi}\), the product rule gives \(\|Lh_s\|_2\le C(1+s)^2\). Hence on \(\sqrt L>C_1s\) the norm of \(h_s\) is at most \(4C/C_1^2\) for \(s\ge1\). At the other end, testing against an arbitrary unit vector \(v\) with \(\sqrt L<c_1s\), integrate by parts once using \(\nabla\Phi/|\nabla\Phi|^2\) on the support. This yields
\[
       |\langle h_s,v\rangle|
             \le C'(1+\|\nabla v\|_2)/s\le C'(1/s+c_1).
\]
Choose \(C_1\) large, \(c_1>0\) small and the lower limit \(s_0\) large so the norm outside the window \([c_1s,C_1s]\) in \(\sqrt L\) is at most \(A_0/4\). For (DS2) use \(a\) replaced by its square and the prescribed phase. The product rule instead gives \(\|(L-s^2)h_s\|_2\le C(1+s)\) by the eikonal identity. Thus a window \([s-C_2,s+C_2]\) with \(C_2\) fixed large enough gives the same bound.

In either case let \(E_s\) project to the chosen window. Since \(B\) is contractive into \(L^2(\pi)\), the function \(BE_sh_s\) has \(L^1\) norm at least \(A_0/4\) and \(L^2\) norm at most \(\|A\|_2\). It vanishes at sites whose reached spectrum misses this window. Thus the mass of sites seeing the window is at least \((A_0/(4\|A\|_2))^2\). Take disjoint windows through \(c_0R\), at geometric spacing in the first case and constant spacing in the second. Summing the masses proves (DS1) and (DS2), absorbing bounded \(R\) by the constant mode. \(\square\)
