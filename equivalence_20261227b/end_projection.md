# Hidden transition spectra forced near the joint origin

**Theorem HP.** Fix any finite list \(t_1,\ldots,t_m>0\) of rational rank two. Use the single smooth four-torus source of [TX](focus_rank_lower_exact.md), with its cyclic first square, and a common reversible comparison through five at all positive mixed gaps. Assume a bounded identified first eigenprobe, an upper stationary gap at one listed step and cubic growth \(|B_D(o)|=O((1+D)^3)\) at one site in the union support graph. Let \(U\) be the measured pair isometry, \(\Pi=UU^*\), and \(\mathcal H=(I-\Pi)L^2(\pi)\) the hidden reducing subspace. Denote the atomic steps by \(P_i\).

Put
\[
    H=\frac1m\sum_{i=1}^m P_i^\nu,\qquad
    \nu=2,\quad\text{or }\nu=1\text{ if all steps are positive semidefinite}.
\]
This is a positive semidefinite contraction without any need for commutation. There are constants \(a,b,c,C>0\) and arbitrarily large integers \(D\) with the following property. Let \(E_D\) be the spectral projection of \(H|_{\mathcal H}\) onto
\[
                        [e^{-A\sqrt D},\, bD^{-2/3}]              \tag{HP1}
\]
with some fixed sufficiently large \(A>0\), extended by zero off \(\mathcal H\). For every pair of rationally independent listed times \(t_i,t_j\) and every real polynomial
\[
           p(x,y)=\sum_{u+v\le aD^{1/8}}p_{uv}x^u y^v,\qquad
                                  \max|p_{uv}|=1 ,
\]
use the indicated order \(p(P_i,P_j)=\sum p_{uv}P_i^uP_j^v\). Then
\[
           s_{\lfloor cD\rfloor}\!\left(E_D p(P_i,P_j)E_D\right)
                                      \ge e^{-C D^{2/3}} .        \tag{HP2}
\]
The numbers \(s_k\) are operator-norm approximation numbers. All parameters except \(D\) are fixed for the comparison. For instance \(p=1\) forces at least \(cD\) hidden directions on which every step has norm \(O(D^{-1/3})\). Equation (HP2) concerns compression **after** the polynomial has acted. The subspace of (HP1) need not reduce each transition separately.

If the steps commute on the hidden subspace, a stronger version holds. Use their joint spectral variables \(x_1,\ldots,x_m\). At those same scales, the hidden spectral projection of the set
\[
 \begin{split}
           e^{-A\sqrt D}\le |x_l|&\le B D^{-2/(3\nu)}
                                      \qquad(1\le l\le m),\\
                       |p(x_i,x_j)|&\ge e^{-C D^{2/3}}
 \end{split}                                                      \tag{HP3}
\]
has dimension at least \(\lfloor cD\rfloor\), after adjusting constants. In particular the upper edge is \(O(D^{-2/3})\) for commuting positive semidefinite steps. Point and continuous spectrum are both allowed.

**Analytic consequence.** For commuting steps, the hidden spectrum of any independent pair near the joint origin cannot be supported on the zero set of a nonzero real-analytic germ in two variables, even after discarding a finite-dimensional exceptional subspace. This excludes any fixed finite union of such curves, including the case of a real-analytic functional dependence extending to zero. The joint origin refers to all the listed coordinates tending to zero. A relation on a neighborhood in just the chosen two coordinates is also excluded. The measured heat curve \(y=x^{t_j/t_i}\) with irrational exponent is not real analytic at zero, so this conclusion does not replace the distinct discrepancy test [HD](focus_rank_smooth_defect.md).

## 1. A transfer argument for general finite-propagation filters

We give the quantitative input from [LP](focus_rank_lower.md) and [RP](focus_review_projection.md) to specify how changes of filter are justified. Along the successful TX scales let \(R=K^4\), and choose the graph radius
\[
                 D=\lfloor d_0 K^6\rfloor
\]
with \(d_0>0\) a sufficiently small fixed comparison-dependent constant. There is a physical column operator \(B_0\), of domain dimension \(\ell\gtrsim K^6\), with
\[
 \begin{split}
       B_0&=\chi_{L_0}B_0,\qquad L_0=O(K^4),\qquad
                          \|B_0\|\le e^{C_0 K^4},\\
       Z&=U^*B_0,\qquad \|Z\|\le2,\qquad
       s_{\ell}\!\left({\bf1}_{[0,X]}(L) Z\right)\ge1/2,\qquad
                          X=X_0 K^3 .
 \end{split}                                                      \tag{HP4}
\]
Here \(L\) denotes the smooth Laplacian and \(\chi_r\) the site ball projection. In detail use \(B_0=\chi_{L_0}\mathscr W T\) of RP Section 3. Its compression differs from the orthonormal \(V=\mathscr V T\) by at most \(e^{-3K^4}\) since the raw columns are bounded and the gapped lazy step gives exponential stationary tails. The outer time of each smooth raw column is \(\gtrsim K\), so choosing \(X_0\) large absorbs the inverse cost \(e^{O(K^4)}\) in (TR1). These estimates use only the original TX pair of times. In particular \(X\asymp\sqrt D\).

Suppose \(\mathcal A\) is an operator formed from the steps, reducing the measured and hidden subspaces, with propagation at most \(D/2\). On the measured space let its multiplier be \(a(\lambda)\). Assume that, except for at most \(\ell/3\) dimensions of the smooth spectral space through \(X\), one has
\[
 \begin{split}
       |a(\lambda)|&\ge e^{-C_1 D^{2/3}}\qquad(0\le\lambda\le X),\\
       |a(\lambda)|&\le e^{-D}\qquad(\lambda\ge B_R).
 \end{split}                                                      \tag{HP5}
\]
Here the exceptions apply to the first inequality only, and \(B_R\in(R^2,2R^2)\) is the upper cut of (MA3). Remove the exceptional components of \(Z\) and its constant component by restricting the domain to the common kernel of those coordinate maps. This leaves at least \(\ell/2\) dimensions for large scales. The columns of \(a(L)Z\) on that domain have least singular value \(\ge\tfrac12 e^{-C_1D^{2/3}}\) by (HP4). Orthonormalize them by an invertible coefficient matrix \(G\) of norm at most \(2e^{C_1D^{2/3}}\). The resulting isometry \(V'=a(L)ZG\) has mean-zero range and its high tail above \(B_R\) is negligible relative to (MA3) by (HP5).

Apply the translated-column argument (LP4)–(LP5) to \(V'\). Its proof uses only these isometry and spectral tail bounds. At most \(|B_{2D}|/\binom{D+2}{2}=O(D)\) singular directions of \(\chi_D^\perp M_g U V'\) have singular value \(\le e^{-2\sqrt R}\). Fix \(d_0\) so small that this number is below \(\ell/4\). Thus for \(h=\lfloor cD\rfloor\) and sufficiently small fixed \(c>0\),
\[
         s_h(\chi_D^\perp U V')\ge \|g\|_\infty^{-1}e^{-2\sqrt R}.
\]
But \(\chi_D^\perp\mathcal A B_0=0\) by propagation, and
\(\Pi\mathcal A B_0=U a(L)Z\). The missing term is exactly the hidden part of the same physical operator. Taking product norm bounds before removing \(G\) and \(B_0\) gives
\[
                   s_h(\mathcal A|_{\mathcal H})
                                  \ge e^{-C_2 D^{2/3}} .         \tag{HP6}
\]
Here \(C_2\) depends on \(C_1\) and the fixed transfer data. Only the *lower* bound on the low smooth spectrum and the high error bound matter. No holomorphic extension of the physical process is involved.

## 2. Uniformly small exceptional sets on the measured spectrum

The arithmetic used here is already present in the TX choice \(K=\lfloor c_*\sqrt q\rfloor\) for reduced approximants \(p_*/q\) to the ratio of the original pair. Thus \(q\asymp D^{1/3}\). Every fixed listed time is a rational linear combination of those two independent times. Clearing a common denominator expresses differences of rates \(u t_i+v t_j\) at polynomial degree \(r\le D^{1/8}\) using integer coefficients of size \(O(r)\). For a nonzero second coefficient its modulus is \(<q/2\) for large \(D\), so comparison with \(p_*/q\) of error \(<q^{-2}\) gives a gap \(\gtrsim q^{-1}\). If the second coefficient vanishes, the gap is bounded below by a fixed positive constant. Independence of \(t_i,t_j\) prevents equal rates from different monomials. No global Diophantine estimate is required.

For all such \(p\), except for at most \(\ell/3\) smooth spectral dimensions including the low prefix, we have
\[
    |p(e^{-t_i\lambda},e^{-t_j\lambda})|\ge e^{-D^{2/3}}
                  \qquad (b_0\sqrt D\le\lambda\le X) .           \tag{HP7}
\]
Choose \(b_0>0\) small enough that the entire prefix below \(b_0\sqrt D\) has dimension \(<\ell/10\) by Weyl. Let \(r=\lfloor aD^{1/8}\rfloor\), with \(a\le1\) to be chosen. The number of monomials is \(n=(r+1)(r+2)/2\). If (HP7) failed at \(n\) energies spaced by at least 1, evaluating the polynomial there would give an \(n\)-by-\(n\) exponential system with unknown coefficient vector of norm at least one. The normalized determinant comparison of [JI](five_joint_filters.md) gives the inverse bound
\[
                   \exp\!\left(O(n\log D+rX)\right)
                                     =\exp(o(D^{2/3})).
\]
Indeed the rate gaps are polynomially bounded below, the energy gaps are at least 1 and the maximum rate is \(O(r)\). Restoring the gap products and the factorial in the cofactor estimate costs \(O(n\log D)\) in the logarithm, just as in (TR2). The zero rate for the constant monomial is allowed by that recursion. The supposed small evaluations would give coefficient norm less than one.

A maximal 1-separated subset of the bad energies consequently has fewer than \(n\) members. Intervals of radius 1 around them cover all the bad energies. Each such interval through \(X\) contains at most \(C(1+X)^{3/2}=O(D^{3/4})\) eigenfunctions, counting multiplicity, by the [Weyl remainder in frequency, equation (37)](https://sites.math.northwestern.edu/~zelditch/CDMNov22.pdf#page=15). Their total dimension is \(O(a^2D)\) at all sufficiently large \(D\). Fix \(a>0\) small enough to fit the remaining allowance in (HP5). This proves (HP7) uniformly, even for polynomials depending on the scale and the comparison.

## 3. Filtering the actual transitions

For \(\delta=bD^{-2/3}\) and \(n_0=\lfloor D/32\rfloor\), use the shifted Chebyshev polynomial
\[
    Q(x)=
       \frac{T_{n_0}((1+\delta-2x)/(1-\delta))}
            {T_{n_0}((1+\delta)/(1-\delta))}.
\]
Here \(T_k(\cos\theta)=\cos(k\theta)\). The polynomial has modulus at most one on \([0,1]\) and
\[
       \sup_{\delta\le x\le1}|Q(x)|
                      \le 2 e^{-2n_0\sqrt{\delta}}.
\]
Indeed \(\operatorname{arcosh}((1+\delta)/(1-\delta))=2\operatorname{artanh}\sqrt\delta\). On \(0\le x\le e^{-c_0\sqrt D}\) for any fixed \(c_0>0\) one has \(Q(x)\ge1/2\) eventually. For example all its \(n_0\) roots lie in \([\delta,1]\) and \(Q(0)=1\), so there the lower bound \((1-x/\delta)^{n_0}\) suffices.

Set \(J=\lceil D^{1/6}\rceil\), \(T=H^J Q(H)\) and
\[
                    \mathcal A=T\,p(P_i,P_j)\,T .
\]
Its propagation is at most \(2\nu(n_0+J)+r<D/2\) for large \(D\). On the measured range \(H\) has symbol
\[
                 h(\lambda)=m^{-1}\sum_{l=1}^m e^{-\nu t_l\lambda}.
\]
On the interval of (HP7) we have \(e^{-C\sqrt D}\le h(\lambda)\le e^{-c_0\sqrt D}\). Thus (HP5) holds there outside the indicated exceptions, with \(C_1\) independent of any fixed filter parameter \(b\). Above \(B_R\asymp D^{4/3}\) the factor \(h(\lambda)^{2J}\) is at most \(e^{-cD^{3/2}}\), much smaller than required even after the polynomial factor of norm \(\le n\). This proves (HP6), with \(C_2\) independent of \(A,b\) once \(D\) is sufficiently large for those constants.

On the hidden space, outside (HP1), \(T\) has operator norm at most
\[
                     e^{-A J\sqrt D}+2e^{-2n_0\sqrt\delta}.
\]
Choose \(A,b\) so large that twice this bound times \(n\) is \(\le\tfrac12 e^{-C_2D^{2/3}}\). Replacing \(T\) by \(TE_D\) on both sides costs at most this error even when \(p(P_i,P_j)\) does not commute with \(H\). Since \(T\) is a contraction, (HP6) now yields (HP2). For \(v\) in the range of \(E_D\), \(\|P_i v\|^2\le m\langle v,Hv\rangle\) for both choices of \(\nu\), proving the simultaneous small-motion assertion.

If the steps commute on \(\mathcal H\), replace \(T\) on the full space by
\[
                   T=Q(H)\prod_{l=1}^m P_l^J .
\]
They already commute on the measured space. The propagation change costs \(O(mJ)=o(D)\). The measured lower and high-tail estimates persist with the factor \(e^{-J\lambda\sum t_l}\) in place of \(h(\lambda)^J\). On the hidden joint spectrum the filter is negligible where \(H>\delta\) or any \(|x_l|<e^{-A\sqrt D}\). Elsewhere \(|x_l|\le(m\delta)^{1/\nu}\) for all \(l\). With larger constants if needed, on the complement of (HP3) the multiplier of \(\mathcal A\) is smaller than half the lower bound of (HP6). If the spectral projection of (HP3) had rank less than \(h\), cutting \(\mathcal A|_{\mathcal H}\) to that projection would give a forbidden rank approximation. This proves (HP3). \(\square\)

## 4. Excluding analytic support near zero

A finite-degree polynomial test alone would not justify substituting an arbitrary analytic function in (HP3). We instead repeat the finite-propagation argument with longer truncations.

Let \(F(x,y)\) be a fixed nonzero real-analytic germ at zero. The Taylor coefficients satisfy \(|f_{uv}|\le C_F^{1+u+v}\) with \(C_F\ge1\). As the two times are independent, exactly one nonzero monomial has smallest exponential rate \(w=u t_i+v t_j\). There are only finitely many monomials below any fixed rate. Thus for every sufficiently large truncation degree \(r'\), the Taylor polynomial \(p_{r'}\) satisfies
\[
       |p_{r'}(e^{-t_i\lambda},e^{-t_j\lambda})|
                                 \ge c_F e^{-w\lambda}
\]
uniformly for all sufficiently large \(\lambda\). To see the uniformity, divide the absolute sum of all remaining monomials by \(e^{-w\lambda}\). It tends to zero by dominated convergence starting at a sufficiently large fixed \(\lambda\). The same bound holds for every truncated remainder.

Put \(r'=\lceil M D^{2/3}/\log D\rceil\), where \(M\) is a large fixed constant. The degree is \(o(D)\) and the global operator norm of the polynomial is at most \(e^{O_F(r')}=e^{o(D^{2/3})}\). The commuting proof of Section 3 therefore gives (HP6) for this family, with a constant \(C_2\) independent of \(M\). Indeed the lower estimate on the measured interval costs only \(O_F(\sqrt D)\) in the logarithm apart from the filter. Choose \(A,b\) to absorb the global polynomial norm outside the indicated joint box, independently of \(M\). On that box Taylor truncation has error
\[
       |F(x_i,x_j)-p_{r'}(x_i,x_j)|
          \le \exp\left[-\left(\frac{2M}{3\nu}+o(1)\right)D^{2/3}\right].
\]
Take \(M\) so large that the exponent constant exceeds \(C_2+2\). The argument for (HP3) gives rank \(\ge cD\) even upon additionally requiring \(|F(x_i,x_j)|\ge e^{-(C_2+1)D^{2/3}}\) inside the box. In particular the joint spectrum there cannot be confined to the zero set of \(F\) modulo a fixed finite-rank exception. For finitely many germs use their product, which remains a nonzero germ.

This theorem concerns the transition operators on the unmeasured complement. It imposes no analyticity on the original comparison. Commuting operators with sufficiently large joint spectrum near zero are not excluded here.
