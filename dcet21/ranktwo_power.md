# RPw. Two separate spectral windows without commutation

## 1. A sharper small-scale theorem for the hidden operators

Continue either of the cubic hypotheses and all notation of [RH](ranktwo_hidden.md). In this chapter \(E=\sqrt R\) and \(J=\lceil D/E\rceil\). In particular \(EJ\asymp D\), \(D=o(R)\) and \(J\to\infty\). Two independent listed steps \(P_i,P_j\) may fail to commute on the hidden space.

Let \(F(x,y)\) be a smooth real germ at zero, with some nonzero Taylor coefficient. For precision the ordered operator \(F[P_i,P_j]\) is defined locally between the two separate spectral projections described below. Choose a smooth extension with compact support in a square, periodically continue on a larger square and sum its absolutely convergent double Fourier expansion with all functions of \(P_i\) to the left of functions of \(P_j\). The compressed value is independent of the extension for sufficiently large \(R\), as verified in Section 2. A polynomial gives its usual ordered evaluation after the same compression.

Let \(\nu_l=1\) if \(P_l\) is positive semidefinite and \(\nu_l=2\) otherwise, for \(l=i,j\). Write
\[
       Z_{l,R}=\mathbf1_{\{e^{-A E}\le |P_l|\le
                        B_l(D/R)^{2/\nu_l}\}}|_{\mathcal H}
\]
for the hidden spectral projection of the corresponding absolute step, extended by zero off the hidden space. The notation indicates a scalar interval for \(|P_l|\). The two projections need not commute, their ranges need not coincide, and their intersection is not used.

**Theorem RPw.** Assume either of the following conditions.

* \(F\) is real analytic and all the scales \(R\) of the case in RH are used.
* The scales satisfy \(D\asymp R^\sigma\) as in RH3. The smooth germ has the corresponding Gevrey bound in RH3, including the minimal-type endpoint, using the less favorable of \(\nu_i,\nu_j\). In particular take any \(R=q^4\) from the product setting.

Then, with fixed constants \(A,B_i,B_j,c,C>0\), at every sufficiently large indicated scale one has
\[
          s_{\lfloor cR\rfloor}
               \left(Z_{i,R}\, F[P_i,P_j]\, Z_{j,R}\right)
                                      \ge e^{-C\sqrt R}.          \tag{RPw1}
\]
No commutation assumption is needed. In particular the alternative \(F=1\) forces at least \(cR\) singular directions of the overlap \(Z_{i,R} Z_{j,R}\) at this threshold. An ordered zero relation, even after a fixed finite-rank correction on the small positive absolute windows of the two operators, is impossible. As the measured arguments along the two-heat curve have size \(e^{-\Theta(\sqrt R)}\), the threshold has the natural one-power scale. The estimate does not exclude a full compact operator having slowly decaying singular values.

If the steps commute this excludes nonzero Taylor-jet relations on the joint support already in the **two** coordinates, regardless of whether other coordinates are small. The stronger all-coordinate box in RH still follows from its original proof. For real analytic germs one can use the first alternative without requiring a polynomial upper rate for \(D/R\).

## 2. Local ordered evaluation

For a smooth function \(\varphi\) on the real two-torus with Fourier coefficients \(a_{mn}\), the coefficient absolute sum is bounded by \(C\|\varphi\|_{C^2}\). Indeed apply Cauchy–Schwarz with weights \(1+m^2+n^2\) and use the summability of their inverse squares and the Fourier Parseval identity. Each product of spectral exponentials of the two self-adjoint operators has norm at most one. Thus the ordered evaluation has norm bounded by the same expression.

For two compact intervals \(I_i,I_j\) and a continuous function on their product represented by such a Fourier expansion with the respective scalar variables rescaled affinely, its compression from the \(P_j\)-interval to the \(P_i\)-interval depends only on the function there. To see this, replace each self-adjoint operator on its own spectral interval by a finite step function with spectral values from that interval. Keep the original projections. For fixed scalar Fourier modes the corresponding spectral operators converge in norm by scalar uniform continuity. Absolute summability allows passage through the series. At every finite stage the double expression is
\[
                     \sum_{a,b}\varphi(x_a,y_b)\Pi^i_a\Pi^j_b,
\]
where each family is an orthogonal decomposition of its respective interval projection. It agrees for every representation of the same function there. This also proves consistency with polynomials and permits arbitrary further subprojections of the two spectral intervals.

In particular, if \(\epsilon_i,\epsilon_j>0\) and \(\varphi\) is defined near the rectangle of radii \(2\epsilon_i,2\epsilon_j\), multiply \(\varphi(\epsilon_i s,\epsilon_j t)\) by a fixed smooth cutoff supported in \((-2,2)^2\) and equal to one on \([-1,1]^2\). Its \(C^2\) norm bounds the ordered compression to the intervals of radii \(\epsilon_i,\epsilon_j\) up to a fixed constant. The same applies to one-sided spectral sets by restriction.

## 3. The finite-propagation power test

Take \(p=p_R\), the Taylor polynomial through degree \(L=\lfloor E\rfloor\) of the germ, and write \(p[P_i,P_j]\) for the ordered polynomial. The bounds in [RH10](ranktwo_hidden.md) hold uniformly at all \(\lambda\ge c_0 E\) in the product and TX cases. For each \(l=i,j\), let \(Q_l\) be a polynomial of modulus at most one on \([0,1]\), of degree at most \(aR/J\) where \(a>0\) is a sufficiently small constant. Require \(Q_l(x)\ge1/2\) for \(x\in[0,e^{-c_2 E}]\) with \(c_2>0\) small enough for the measured interval of RH5. Put
\[
         T_l=P_l Q_l(P_l^{\nu_l}),\qquad
         M=T_i p[P_i,P_j] T_j,\qquad W=(M^*M)^J .
\]
The norm of each \(T_l\) is at most one. The propagation of \(W\) is at most
\[
        2J(2+L+4aR/J)\le\gamma R ,
\]
for large \(R\) and small fixed \(a\), because \(JL=O(D)=o(R)\). The measured symbol of \(W\) is the \(2J\)-th power of the absolute value of
\[
 e^{-(t_i+t_j)\lambda}Q_i(e^{-\nu_i t_i\lambda})
        p(e^{-t_i\lambda},e^{-t_j\lambda})
          Q_j(e^{-\nu_j t_j\lambda}).
\]
By RH10 it meets RH5, RH6 for fixed constants independent of the particular \(Q_l\). Thus RH7 gives \(s_{\lfloor cR\rfloor}(W|_{\mathcal H})\ge e^{-C_0D}\). The function calculus for \(M^*M\), also at the top of any essential spectrum, gives
\[
       s_{\lfloor cR\rfloor}(M|_{\mathcal H})
           \ge e^{-C_0D/(2J)}\ge e^{-C_0 E}.                    \tag{RPw2}
\]
For example one may characterize \(s_k\) by the least threshold with spectral rank strictly smaller than \(k\) above it. Positivity and the adjoint product avoid any loss in rank when removing the power.

## 4. Damping the large coefficients outside the small rectangle

Fix a large \(B\) and set \(\delta=B(D/R)^2\), \(\epsilon_l=\delta^{1/\nu_l}\). Then \(\delta=o(1)\) and \(\delta\ge R^{-1}\) for large \(R\). We use \(B_l=B^{1/\nu_l}\). In the Gevrey case denote the endpoint from RH3 by \(s_*\). Equivalently
\[
                   s_*=1+\frac{4(1-\sigma)}{\max(\nu_i,\nu_j)}.
\]
For each \(M_0>0\), RH9 and the Taylor bound imply
\[
              \sum_{u+v=j}|p_{uv}|\epsilon_i^u\epsilon_j^v
                        \le C_{M_0}e^{-M_0j}\qquad(0\le j\le L). \tag{RPw3}
\]
Indeed \(\max\epsilon_l\,(L+1)^{s_*-1}\) is bounded for fixed \(B\). Choose the type parameter small enough after \(B,M_0\). In the analytic case this uses only \(\max\epsilon_l\to0\) and absolute convergence on a fixed polydisk.

There is also a bound on the normalized \(C^2\) remainder on \([-2,2]^2\),
\[
       \|(F-p)(\epsilon_i\,\cdot,\epsilon_j\,\cdot)\|_{C^2}
                              \le e^{-M_0 E}.                   \tag{RPw4}
\]
To check this explicitly, for a derivative of order \(b\le2\) use the Taylor expansion of that derivative through order \(L-b\). The error after rescaling is at most
\[
     C_\eta\, \eta^{L+1}
       \frac{((L+1)!)^{s_*}}{(L+1-b)!}
                     (4\max\epsilon_l)^{L+1}.
\]
This follows by the one-variable integral remainder on the segment and the multinomial formula, using the derivative bound on that segment. The polynomial factor \((L+1)^b\) is absorbed by decreasing \(\eta\) first. For analytic \(F\) use a fixed exponential coefficient bound or the same formula at \(s_*=1\) with a fixed type constant. Since the rectangle shrinks, any fixed \(M_0\) works in either case. Section 2 therefore gives an exponentially small ordered remainder.

For each \(Q_l\) use the dyadic Chebyshev product of RH, Section 5, now with individual degrees
\[
                n_b=\left\lfloor c_* (R/J)(b+1)2^{-b/2}\right\rfloor
\]
at thresholds \(2^b\delta\le1/2\), and the next index at \(1/2\). Choose \(c_*\) small enough for the propagation budget. All roots exceed or equal \(\delta\), so the required bound on the small measured interval holds. On the \(b\)-th annulus \(2^b\delta\le x\le\min(1,2^{b+1}\delta)\) we have
\[
                 |Q_l(x)|\le
                  2\exp(-c' c_* \sqrt B (b+1) E)
\]
for all large \(R\), by \((R/J)\sqrt\delta\asymp\sqrt B E\). The last factor at \(1/2\) handles the possible last annulus with changed absolute constants. This yields the following two univariate bounds simultaneously for \(0\le u\le L\),
\[
 \begin{split}
    \|T_l P_l^u\|&\le \epsilon_l^u,\\
    \|(I-Z_{l,R})T_l P_l^u|_{\mathcal H}\|
                         &\le e^{-(C_0+3)E}\epsilon_l^u.         \tag{RPw5}
 \end{split}
\]
For the upper exterior region use \(|x_l|^u\le \epsilon_l^u 2^{(b+1)u/\nu_l}\) and \(u\le E\), choosing \(B\) sufficiently large. For the lower exterior region use the factor \(P_l\) in \(T_l\) and \(A>C_0+4\). The hidden projections in RPw5 are each used only with their own operator.

On \(\mathcal H\), expand \(M\) in the ordered monomials. By RPw3 and RPw5 the norm error in replacing \(M\) by \(Z_{i,R} M Z_{j,R}\) is \(O(e^{-(C_0+3)E})\). There is no multiplication of projection ranks here. By RPw4 and Section 2 one may now replace \(p\) inside this compression by \(F\), choosing \(M_0>C_0+4\). Finally \(T_i,T_j\) are contractions commuting with their own projections. Dropping them can only increase the required singular value bound. Equation RPw2 proves RPw1. \(\square\)
