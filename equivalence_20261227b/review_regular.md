# Independent audit of the quotient analyticity argument

**Verdict.** I found no blocking defect in [Theorem RL, Sections 3–4](review_lead_line.md). In particular the finite-order jet exists even at a one-sided endpoint, the singular differential system has no residual negative power of its coordinate, and its infinite derivative majorant closes with a single choice of constants. The conclusion is analyticity along the one-dimensional quotient. No transverse analyticity of the smooth ambient metric is used. Section 5 below adds a characterization of the entire union of positive Poisson ranges on the reached space.

## 1. Finite defects and a nonflat jet

Use [Theorem L](lead_line.md), the component quotient \(Q\) and its arclength and density from the first two sections of [the reviewed proof](review_lead_line.md). Every ball at the chosen center is finite by the finite liminf. Connectedness exhausts all rows. In particular \(E=\bigcup_R E_R\) is dense in the reached space \(\mathcal H\), \(W=KE\subset E\) and \(fW\subset E\). Since
\[
   \dim(E_R+KE_R)-d_R
     =d_R-\dim(E_R\cap KE_R)
     \ge d_R-\dim(E_R\cap W),
\]
the nondecreasing dimensions of the images of \(E_R\) in \(E/W\) are bounded by the linear liminf. More explicitly, fix one radius \(R_0\), sum the corresponding lower bound for all successive increments from \(R_0\) onward, and divide by the final radius along a liminf subsequence. This proves (RL1) without assuming a bound on every individual increment. The stronger field-rank estimate adds the dimension of the projected \(E_R\) outside the field span of \(W\) to the lower bound for \(\dim(KE_R+fKE_R)\) from (L3). Both counts are nondecreasing, so the same summation applies.

For a point of \(Q\), let \(J_b\) take the first \(b+1\) Taylor coefficients along a chosen normal geodesic in arclength \(s\). At a quotient endpoint the smooth basic representatives give even jets. The image \(J_b(W)\) is a closed linear subspace of a finite-dimensional space. It contains the jets of every smooth reached function. Indeed smooth spectral truncations converge in \(C^b\) by elliptic regularity. Each truncated function is \(K\) of a reached vector, and \(K:L^2\to C^b\) is bounded at the fixed positive time. Approximating the input by \(E\) therefore suffices. Neither a bound on the inverse heat operator on an infinite-dimensional space nor a uniform estimate across truncations is needed.

Let \(h\) be the vanishing order of \(f-f_*\), equal to one at a regular point and two at a critical point by the tube argument of Theorem L. The powers \((f-f_*)^j\) are smooth reached functions, since the observed multiplier acts on \(\mathcal H\) and \(1\in\mathcal H\). Their orders are \(hj\), giving
\[
                       \dim J_b(W)\ge 1+\lfloor b/h\rfloor.
\]
Write \(c=\dim(E/W)\). The map \(W\to E/W,\ u\mapsto fu\bmod W\) has kernel \(W^\flat\) of real codimension at most \(c\). Imposing \(u(0)=u'(0)=0\) costs at most two more dimensions. Thus the image under \(J_b\) of the restricted subspace has dimension at least \(1+\lfloor b/h\rfloor-c-2\). For example \(b=h(c+2)\) suffices to make this positive. One obtains a vector \(u\in W^\flat\) of finite order \(2\le r\le b\). At an endpoint \(r\) is automatically even, and the redundant first-derivative constraint does no harm. This argument does not assume that \(W^\flat\) contains an element nonzero at the chosen point.

## 2. Signs, orders and the regular-singular system

With \(s\) centered at the point, take \(x\) so \(f=f_*+\varepsilon x^h\). At a critical point the explicit choice is
\[
                x=s\sqrt{\varepsilon(F(s)-F(0))/s^2}
\]
with the sign chosen to make the smooth factor strictly positive. This gives a smooth local coordinate with nonvanishing derivative. It is odd at a true interval endpoint by the even extension of \(F\). At a two-sided critical hypersurface the factor on the signed strip need not be even, and no such parity is needed.

Write \(L=-a\partial_x^2+B\partial_x\), \(a=(dx/ds)^2\). Applying \(L\) to \(\varepsilon x^h+f_*\) gives
\[
       B=\frac{(h-1)a}{x}+\frac{\varepsilon\lambda f}{h x^{h-1}} .
\]
The sign uses the positive Laplacian. Set \(v=\varepsilon(f-f_*)u\) globally, so that \(v=x^hu\) locally. Both functions are in \(KE\). Since \(L(x^h)=\varepsilon\lambda f\), the cross term of the product rule is \(-2ha x^{h-1}u'\). This proves (RL4). If the leading coefficient of \(u\) in \(x\) is \(u_r\ne0\), the left side of (RL4) divided by \(x^{r+h-2}\) has value
\[
                             2h\,a(0)\,r\,u_r\ne0.
\]
In particular the reciprocal \(Z\) in (RL5) exists on a fixed smaller interval for either value of \(h\), even when several earlier jets vanish. The recovered factor \(2hY_0^u Z\) is \(1/a\).

Successive iterates \(w_l=L^l w\) are smooth basic functions by heat smoothing and reduction of the reached space. At a zero of order at least two the displayed coefficient \(B\) has at worst a simple pole, so \(L\) loses at most two vanishing orders. When the remaining order is one or zero, smoothness of the next iterate follows from the ambient smooth representative. Thus all the divided variables \(X_l,Y_l\) extend smoothly. In (RL6) the exponent \(1+e_l-n_l\) is zero if \(n_l\ge1\) and one otherwise. The exponent \(1+n_{l+1}-e_l\) is zero if \(n_l\ge2\) and one otherwise. Finally \(2-h\in\{0,1\}\). Substitution into \(xZ'=-Z^2 xD'\) only involves the lowest tower indices, and all the resulting right sides are polynomials of uniformly bounded degree with uniformly bounded coefficients. The identities hold at the origin by smooth extension.

## 3. Closing the infinite majorant

Let \(J_0>r+h+2\) and use the weights of (RL7). For \(l>J_0\), \(X_l'=Y_l\) is an ordinary equation and the weight on the right is exactly one larger. In a singular equation \(xU'=P_U\), each monomial has at most one positive-weight factor. Its weight is at most the output weight \(s_0\), since \(X_{l+1}\) has the weight of \(Y_l\), while \(x,Z,Y_0^u\) have weight zero. The coefficients \(n_l,e_l\) are bounded uniformly in \(l\). No derivative of the unknown coordinate change appears on the right after eliminating \(a^{-1}\).

Let
\[
         D_{k,s}=C A^k B^s\frac{(k+s)!}{(k+1)^2}.
\]
The fixed-order estimate \(C_k B_0^l l!\) for \(w_l\) and its derivative uses two halves of the fixed heat time. Restricting to the geodesic and using the initially smooth coordinate \(x\) only affects \(C_k\). At every fixed \(k\), the difference between \(l\) and its weight is bounded. Thus \(l!/(k+s)!\) costs at most a fixed polynomial in \(l\), absorbed by \(B>B_0\). The finitely many divisions by coordinate powers and the scalar reciprocal \(Z\) contribute only finitely many fixed-order norms. Choose \(C\) for order zero. The supremum \(M_k=\sup_U\|U^{(k)}\|_\infty/D_{k,s(U)}\) is then finite for every fixed \(k\), before induction. Analyticity of the original coordinate has not been assumed.

For a monomial of degree \(j\) and derivative indices \(i_1+\cdots+i_j=k\), let \(s_1\le s_0\) carry the possible positive weight, the other weights being zero. The factorial part of its Leibniz estimate is
\[
      \binom{k}{i_1,\ldots,i_j}(i_1+s_1)!\prod_{a>1}i_a!
         =k!\frac{(i_1+s_1)!}{i_1!}\le(k+s_0)! .
\]
The two-factor convolution of \((i+1)^{-2}\) is at most \(16/(k+1)^2\) by splitting at \(k/2\). Iterating gives \(16^{j-1}/(k+1)^2\). When \(k\ge1\), at most one factor in each Leibniz term receives derivative order \(k\) itself. The induction bound at all smaller orders therefore yields a single factor \(\max(1,M_k)\). The powers of \(A\) cancel, and the powers of \(B\) cost at most \(B^{s_0}\). Thus the polynomial bound \(C_*\max(1,M_k)D_{k,s_0}\) has \(C_*\) independent of \(A,k,l\). This is the essential uniformity for the infinite system.

For a singular equation the derivative of \(t^k U^{(k)}(tx)\) in \(t\) is \(t^{k-1}P_U^{(k)}(tx)\). The lower endpoint term vanishes for \(k\ge1\) by smoothness. The identity holds for either sign of \(x\), and for a one-sided interval, with gain \(1/k\) at the origin as well. On the ordinary equations the ratio is
\[
             \frac{D_{k-1,s_0+1}}{D_{k,s_0}}
                     =\frac{B}{A}\frac{(k+1)^2}{k^2}
                     \le\frac{4B}{A}.
\]
Consequently the recurrence in (RL7) is valid. Choose \(A\ge4B\) only after \(C_*\) is fixed, increasing it to cover the finitely many initial orders up to \(\lceil2C_*+1\rceil\). At larger orders \(M_k>1\) would imply \(M_k\le(C_*/k)M_k<M_k\), since \(M_k\) is finite. This closes the estimate. Taylor's remainder proves analyticity of the zero-weight variables with a one-sided extension when appropriate. A further heat tower with \(n_l=e_l=0\) has the same weight count and introduces no feedback into \(Z\).

## 4. Returning to arclength and the density

The positive zero-weight expression \(H=1/a\) is analytic, so \(ds/dx=\pm\sqrt H\) is analytic with nonzero derivative of the arclength map. Integrating and applying the analytic inverse function theorem gives \(x(s)\) and \(F(s)\) analytic. At an endpoint the smooth even extensions have all odd Taylor coefficients zero, so their analytic extensions preserve parity.

At a codimension-\(k\) extremum, \(F''(0)=-\lambda f_*/k\) is nonzero. The residue of the logarithmic derivative of the density is
\[
    \operatorname*{res}_{s=0}\left(-\frac{F''+\lambda F}{F'}\right)
                      =-1-\frac{\lambda f_*}{F''(0)}=k-1 .
\]
At an interior two-sided extremum \(k=1\), the pole is removable. Continuity and positivity of the signed-strip density fix the common integration constant on both sides. At an interval endpoint \(F\) is even, so the analytic remainder after subtracting \((k-1)/s\) is odd. Its primitive is even up to a constant. The initial positive smooth polar factor fixes a strictly positive leading coefficient. This gives exactly \(j(s)=s^{k-1}J(s^2)\) with \(J(0)>0\) analytic, including the one-sided normal-line case \(k=1\).

## 5. Additional consequence for Poisson smoothing

**Corollary RP.** Under RL, the union \(\bigcup_{\sigma>0}\operatorname{ran}(e^{-\sigma\sqrt L}|_{\mathcal H})\) equals the set of reached vectors with a real-analytic representative in quotient arclength, even at any interval endpoints. At each fixed \(\sigma>0\) the image of the unit ball has a common local holomorphic extension radius in each quotient chart.

**Proof.** Consider a normalized reached eigenfunction \(v\) with eigenvalue \(\nu\). The manifold elliptic estimate gives polynomial bounds on its value and first derivative in arclength. In a regular chart, including a two-sided critical hypersurface, the system for \((v,(1+\nu)^{-1/2}v')\) has analytic coefficient matrix of size \(O(\sqrt{1+\nu})\) on a small fixed complex disk by RL. Integration along straight segments gives the bound
\[
               C(1+\nu)^A\exp(C|z|\sqrt{1+\nu})
\]
at complex distance \(|z|\) from its center. At a true endpoint write \(j(s)=s^{k-1}J(s^2)\) and choose the disk small enough that \(J\) there is bounded away from zero. Since \(jv'\to0\), the integral equation at the endpoint is
\[
    v(s)=v(0)-\nu\int_0^s\int_0^t
                (w/t)^{k-1}\frac{J(w^2)}{J(t^2)}v(w)\,dw\,dt .
\]
The double integral along straight radial segments preserves even holomorphic functions, as follows by substituting \(t=as,\ w=bt\) for \(0\le a,b\le1\). The kernel factor is bounded in absolute value uniformly because \(k\ge1\). Successive iterates on the constant initial value are bounded by \(|v(0)|(C\nu)^l |s|^{2l}/(2l)!\). The series converges and gives the same exponential bound. On the real segment it is the original eigenfunction by iteration of the same integral inequality for the difference. This avoids treating the singular logarithmic derivative as an ordinary bounded analytic coefficient at the endpoint.

Shrink each disk so that the exponential factor is absorbed by \(e^{-\sigma\sqrt\nu}\), with positive exponential slack. Polynomial eigenvalue counting and Cauchy–Schwarz give uniform convergence of the Poisson-smoothed eigenfunction series on smaller disks and a uniform bound on the image of the unit ball. Compactness permits a finite chart cover.

Conversely, a reached analytic function \(u\) even at the ends pulls back to a smooth function on the original manifold by the radial representation. Its successive Laplacians on the quotient agree with the ambient ones. On nested complex disks in a fixed finite atlas, the loss of applying \(L\) from radius \(R\) to radius \(r<R\) is bounded in sup norm by \(C(R-r)^{-2}\) for small radii. At an endpoint the only extra term to check is \((k-1)u'(s)/s\), bounded by \((k-1)\sup|u''|\) via \(u'(s)/s=\int_0^1u''(ts)\,dt\). Evenness persists after applying \(L\). Iterating with \(l\) equal radius losses gives \(\|L^l u\|_2\le C^{l+1}l^{2l}\). Hence for sufficiently small \(\sigma>0\),
\[
       \sum_{l=0}^\infty
            \frac{(2\sigma)^{2l}}{(2l)!}\langle u,L^l u\rangle<\infty .
\]
The spectral theorem and \(\cosh(2\sigma\sqrt\nu)\ge e^{2\sigma\sqrt\nu}/2\) give \(e^{\sigma\sqrt L}u\in\mathcal H\). This proves the converse. \(\square\)
