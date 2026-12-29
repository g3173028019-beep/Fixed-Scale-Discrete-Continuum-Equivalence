# Nonreal periods rule out every finite dimension for cubic and quartic speeds

## 1. Statement

Use [the scalar setup (MS1)–(MS2)](general_metric_scalar.md). The function \(f=t\) is an observed nonconstant eigenfunction at energy \(\lambda>0\), with \(|df|^2=a(f)\). Suppose \(a\) is a real squarefree polynomial of degree three or four, positive inside the scalar range and vanishing at its two endpoints. No other observation, additional symmetry or assumed continuation of the ambient metric is required.

**Theorem MP.** There is a finite \(T_0\), depending on this smooth scalar problem, such that for every \(T>T_0\)
\[
       \mathcal D_1(T)=\{u\in e^{-TL}\mathcal H:
                               tu\in e^{-TL}\mathcal H\}
\]
is finite-dimensional. In fact it is contained in one fixed finite spectral subspace. For **any** prescribed \(\tau>0\), a reversible atomic model of the unrestricted positive-gap records must have exponential ball growth from each site. In particular no finite-dimensional Euclidean placement with positive separation and bounded jumps can work.

For the analytic scalar example \(a(t)=(1-t^2)(1+c t^2)\), \(c>0\), this strengthens the [linear-growth exclusion](line_analytic_ode.md). The new ingredient is an exponentially growing monodromy trace from a nonreal period, permitting isolation of each high-energy coefficient of a heat vector. The earlier continuation argument assumed a finite rank over \(\mathbb R(f)\). No such hypothesis is used here. In contrast, the local valuation proof in MS handles every polynomial degree at least five whether or not there are multiple complex roots.

## 2. Scalar counting

By Section 2 of MS the reached scalar space is \(L^2([t_-,t_+],b(t)\,dt)\), and \(Lv=-a v''+\lambda t v'\) on the interior. The eigenfunctions are smooth on the original closed manifold and in particular bounded, with each fixed regular-arc jet bounded by a polynomial in the eigenvalue for unit eigenfunctions. Write \(\nu_j\) for the distinct reached energies. We will use
\[
                      \#\{j:\nu_j\le E\}\le C\sqrt{1+E}.          \tag{MP1}
\]
This bound also holds counting multiplicities. To see it, the density equation \((ab)'=-\lambda t b\) gives \(b\asymp b_J\) with
\[
   b_J(t)=(t-t_-)^{\alpha_-}(t_+-t)^{\alpha_+},\qquad
   \alpha_\pm=-1-\lambda t_\pm/a'(t_\pm)>-1 .
\]
Also \(a\asymp a_J=(t-t_-)(t_+-t)\). These comparisons use the simple endpoint zeros and the signs \(t_-<0<t_+\). The operator \(-b_J^{-1}(a_J b_J v')'\) preserves polynomials of degree through \(n\), with leading diagonal \(E_n=n(n+1+\alpha_-+\alpha_+)\). It is symmetric on polynomials since \(a_J b_J\to0\) at the endpoints. Thus the orthonormal polynomials \(p_n\) of \(b_J\) are eigenvectors at \(E_n\), and are complete by polynomial density. Their normalized derivatives \(p_n'/\sqrt{E_n}\), \(n\ge1\), are orthonormal for \(a_J b_J\).

For a finite linear combination \(v\) of reached eigenfunctions, Bessel's inequality and integration by parts therefore give
\[
     \int a_J b_J|v'|^2\ge \sum_{n\ge1}E_n|\langle p_n,v\rangle_{b_J}|^2 .
\]
Indeed the left side is finite by comparison with the true energy form and the boundary term vanishes by boundedness of \(v\). If the reached subspace through energy \(E\) had dimension larger than \(N\), it would contain a nonzero \(v\) orthogonal in \(b_J\) to the first \(N\) polynomials. Comparing the forms and norms then gives \(E_N\le C E\), proving (MP1).

## 3. The period trace

Consider the compact complex curve \(y^2=a(t)\) over the sphere of \(t\). One obtains it from the two square-root branches away from the simple zeros by filling the simple branch points in square-root coordinates. At infinity set \(x=1/t\) and use \(xy/t=x^2y\) as the second coordinate. Its square is \(x^4a(1/x)\), nonzero at zero in the quartic case and with a simple zero in the cubic case. This describes two regular points or one branch point at infinity. The curve is connected since continuation around a simple zero interchanges the sheets. The differential \(dt/y\) is holomorphic and nowhere zero. At a simple branch use the square root of the base coordinate, and at infinity use \(-dx/(x^2 y)\).

For clarity this gives a complex torus directly. The real and imaginary parts of the differential are a global closed coframe. Their dual real fields commute and are complete by compactness. The resulting \(\mathbb R^2\)-action has open orbits, hence is transitive. Its stabilizer is discrete and cocompact, giving a period lattice in \(\mathbb C\). The integral coordinate \(z\) of \(dt/y\) is a local holomorphic coordinate, so \(t=t(z)\) is meromorphic and doubly periodic with \((t')^2=a(t)\). Take a primitive period \(\Omega\) with \(\operatorname{Im}\Omega>0\). A translated straight segment \(z_0+[0,1]\Omega\) avoids all poles and branch points, since only finitely many points are forbidden modulo the lattice. Join it to a chosen regular base point on the physical arc by a fixed path avoiding those points, and return by the inverse path. Projection to the \(t\)-plane gives an ordinary continuation loop \(\sigma_0\).

In \(z\)-coordinates the equation is
\[
        -v''+Bv'=\nu v,\qquad B=\frac{\lambda t+t''}{t'} .
\]
On the chosen segment the substitution \(v=\exp(\tfrac12\int B)\,w\) gives \(-w''+Vw=\nu w\) with \(V=B^2/4-B'/2\) bounded there. Both \(B\) and \(V\) have equal values at the two ends. Thus the monodromy \(S_\nu\) of the original scalar equation on the loop has the form \(S_\nu=c M_\nu\), where \(c=\exp(\tfrac12\int_{z_0}^{z_0+\Omega} B\,dz)\ne0\) is independent of \(\nu\), \(\det M_\nu=1\), and the trace \(d_\nu=\operatorname{Tr}M_\nu\) is the trace of the \(w\)-equation transfer. Indeed the entrance and exit changes of coordinates are the same up to the scalar \(c\), including the change from \(z\)- to \(t\)-derivatives, and the connecting path only conjugates the result.

Put \(\nu=k^2\). Uniformly at large positive \(\operatorname{Re} k\) in \(|\operatorname{Im}k|\le1\),
\[
             d_{k^2}=2\cos(k\Omega)+
                          O\big(e^{\operatorname{Im}(k\Omega)}/|k|\big).
                                                                    \tag{MP2}
\]
Indeed in the variables \((w,w'/k)\) the unperturbed transfer over a fraction \(s\in[0,1]\) of the segment is the rotation matrix with entries \(\cos(ks\Omega),\pm\sin(ks\Omega)\), of norm at most \(C e^{s\operatorname{Im}(k\Omega)}\). The extra coefficient in the differential system along the segment is \(O(1/|k|)\). The variation-of-constants integral, divided by that exponential, gives the uniform bound by Gronwall and the asserted error by one further substitution into the integral. No asymptotic assertion at a singular point is used in (MP2).

The trace is holomorphic in \(k\) by dependence of this linear equation on its parameter. Consequently \(e^{\mathrm i k\Omega}d_{k^2}-1=O(1/|k|)\) in the indicated strip and its derivative is \(O(1/k)\) on the positive real axis by Cauchy estimates. Hence
\[
             \frac{d}{dk}\log|d_{k^2}|=\operatorname{Im}\Omega+O(1/k)>0
\]
for real \(k\) large. In particular the traces of all sufficiently high distinct reached energies are distinct from every other trace. They diverge in modulus and have upper bounds \(C e^{C\sqrt{1+\nu}}\). This conclusion requires no lower bound on spacings between the reached energies.

## 4. A functional at infinity

Fix an ordinary path from the base point to a punctured neighborhood of infinity, ending on a ray \(0<x\le x_0\) with \(x=1/t\). Use \(Y(x)=xv(1/x)\) for a solution of energy \(\nu\). Along the path away from infinity the scaled first-order system of MS has growth at most \(C e^{C\sqrt{1+\nu}}\), using the norm \(|v|+|v_t|/\sqrt{1+\nu}\) at ordinary points. Near infinity,
\[
          Y''+\frac{\lambda x}{\widetilde a(x)}Y'
                       =\frac{\lambda-\nu}{\widetilde a(x)}Y,\qquad
                         \widetilde a=x^4 a(1/x).
\]
For each energy the functional \(\mathcal L_\nu(v)=\lim_{x\downarrow0}Y(x)\) exists on the two-dimensional space of germs transported from the ordinary base point. Its kernel has dimension at most one. There is a fixed \(C_0\) for which the supremum of \(|Y|\) on this final ray is bounded by \(C e^{C_0(1+\nu)}\) times the scaled norm at the base. Any fixed extra loop before the final path costs only another factor \(C_{\rm loop}e^{C_{\rm loop}\sqrt{1+\nu}}\).

For the quartic these facts are ordinary initial-value theory because \(\widetilde a(0)\ne0\). For the cubic write \(\widetilde a=xA(x)\), \(A(0)\ne0\), and choose \(x_0\) small. With \(D'/D=\lambda/A\) and \(D(0)=1\), one has
\[
                    (DY')'=(\lambda-\nu)\frac{D}{xA}Y.
\]
Integrating twice from \(x_0\) toward zero bounds \(|Y(x)|\) by a constant times the initial data there plus
\[
                    C(1+\nu)\int_x^{x_0}|Y(t)|\,dt ,
\]
since the inner integration contributes at most \((t-x)/t\le1\). Gronwall gives the exponential bound. Integrating once then gives \(Y'=O_\nu(1+|\log x|)\), so the limit exists. If the limit is zero, \(Y=O_\nu(x(1+|\log x|))\), and the right side of the divergence equation is integrable. Thus \(Y'(0)\) also exists. If both values vanish, integrating from zero and using \(|Y(t)|\le t\sup_{[0,t]}|Y'|\) forces \(Y'\) to vanish on a sufficiently short interval. This proves the kernel bound. For each individual solution in the kernel, \(Y=O_\nu(x)\) also on a fundamental sector about zero. Indeed \(Y'\) is bounded on the chosen ray and the system for \((Y,xY')\) has the form \(x\,\partial_x U=A_\nu(x)U\) with \(A_\nu\) bounded near zero. Angular transport over a bounded angle preserves the \(O_\nu(|x|)\) estimate. In both degrees this shows that \(v\) is bounded at infinity on such a sector whenever \(\mathcal L_\nu(v)=0\).

## 5. Isolation of individual energies

Take \(T>C_0\) and a nonzero \(u\in\mathcal D_1(T)\). Write \(u=\sum_j e^{-T\nu_j}v_j\) with \(v_j\) the mutually orthogonal spectral components of its heat preimage. Both \(u\) and \(tu\) can be continued termwise along each fixed ordinary loop and the final path of Section 4. This follows from the section's bounds, the polynomial initial-jet estimates and (MP1). In particular the final limits of \(x\) times these continued functions exist by dominated convergence. Since their product relation persists by analytic continuation, the limit of \(x u(1/x)\) is zero after **every** such continuation.

Let \(B_{\nu,\sigma}\) denote continuation around any fixed ordinary loop \(\sigma\) at the base point. Use first \(j_0\) traversals of \(\sigma_0\), with either sign, then \(\sigma\), and finally the fixed path to infinity. Linear combinations with coefficients \(c^{-j_0}\) and \(c^{j_0}\) and the determinant-one identity
\[
             M_\nu^{j_0}+M_\nu^{-j_0}=P_{j_0}(d_\nu)I
\]
give, for every polynomial \(P\),
\[
     \sum_i e^{-T\nu_i} P(d_{\nu_i})
                    \mathcal L_{\nu_i}(B_{\nu_i,\sigma}v_i)=0.   \tag{MP3}
\]
Here \(P_0=2,\ P_1=X,\ P_{j+1}=XP_j-P_{j-1}\), so their span is the entire polynomial algebra. Each identity only involves finitely many fixed loops before summing the convergent spectral expansion.

Choose a high index \(j\) with trace different from all other traces. For \(m\ge j\) insert
\[
             P(X)=\prod_{\substack{i\le m\\ i\ne j}}
                        \frac{X-d_{\nu_i}}{d_{\nu_j}-d_{\nu_i}} .
\]
For this fixed \(j\) the denominator factors have a positive lower bound independent of \(m\), by escape of the traces. At \(n>m\), (MP2) bounds the absolute value by
\[
   \exp(C m\sqrt{1+\nu_n}+C_j m)
      \le \exp(C_1(1+\nu_n)+C_j'\sqrt{1+\nu_n})
\]
using (MP1). The constant \(C_1\) is independent of \(j\) and of the loop \(\sigma\). The bound from Section 4 for the remaining scalar in (MP3) is at most \(C_\sigma(1+\nu_n)^C e^{C_0(1+\nu_n)+C_\sigma\sqrt{1+\nu_n}}\|v_n\|_2\). Thus for one fixed \(T>C_0+C_1\) the tail over \(n>m\) tends to zero by Cauchy–Schwarz and (MP1). The same works for every larger \(T\). It follows that
\[
                      \mathcal L_{\nu_j}(B_{\nu_j,\sigma}v_j)=0
                       \quad\text{for every ordinary loop }\sigma .
                                                                    \tag{MP4}
\]
The constants depending on \(j,\sigma\) multiply only the square root of the energy in the exponent. This is why one threshold works simultaneously.

## 6. Only finitely many invariant lines can survive

If \(v_j\ne0\), (MP4) and the one-dimensional kernel bound say that the line of \(v_j\) is preserved by every continuation loop in the punctured \(t\)-sphere. In particular continuation around each finite zero \(t_i\) of \(a\) multiplies it by a nonzero scalar. Each such point is regular singular. In a local coordinate \(z=t-t_i\) the pair \((v,zv')\) obeys a bounded-coefficient system \(z\,\partial_z U=C_\nu(z)U\). Radial and bounded angular transport give at most polynomial growth on a fundamental sector for that fixed energy. Choose a logarithm of the scalar monodromy and remove the corresponding power of \(z\). The resulting single-valued function is meromorphic at zero by its polynomial growth. Its first Laurent coefficient gives a leading exponent \(\alpha_i\) for the original solution. Substitution in (MS2) forces
\[
                     \alpha_i=0\quad\text{or}\quad
                     \alpha_i=1+\lambda t_i/a'(t_i).
\]
These possibilities are independent of the reached energy \(\nu_j\), including when the two roots are resonant. Scalar monodromy was obtained before this local calculation.

Multiply the solution by \(\prod_i(t-t_i)^{-\alpha_i}\) with the selected local exponents. It becomes a single-valued entire function since small circles about the finite punctures generate the fundamental group and each local power has been removed. By the bound at infinity it grows at most polynomially, of degree bounded in terms of the finite list of possible exponents. Hence it is a polynomial of bounded degree. On the original arc only finitely many such exponent lists occur, so these solutions all lie in a fixed finite-dimensional space of germs. Restrictions of eigenfunctions at distinct energies are independent there. Indeed one can apply the differential expression successively and use a Vandermonde matrix, then unique continuation. Consequently only finitely many reached energies can have such a nonzero line. Together with the finite low set left out of the trace separation, this proves the spectral assertion about \(\mathcal D_1(T)\).

Finally choose a single integer \(m\ge1\) with \(T=m\tau>C_0+C_1\). Matching all positive integer gaps at \(\tau\) supplies all the same comparisons at \(T\) using \(P^m\), and the scalar reached space is unchanged by MS. With \(D=\dim\mathcal D_1(T)\), [HA](lead_analytic.md) gives
\[
                 |B_{m(D+j)}^{P}(x)|\ge D+2^j,\qquad j\ge0,
\]
since one edge of \(P^m\) travels at most \(m\) edges of \(P\). This proves MP at the original fixed spacing and positive step. No limiting time or additional comparison is required. \(\square\)
