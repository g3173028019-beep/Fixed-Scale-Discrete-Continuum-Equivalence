# The BH ordinary law already requires four smooth dimensions

**Result.** The sharp minimum is four even without branching. This gives a counterexample to a proposed universal three-dimensional ordinary realization of rank-four reached modules over a circle. The proof uses the moving zero of the half-density in a complex angular parameter. The only graph compatible with the leading poles would be a piece of a quadric. Its remaining determinant equation fails a three-by-three rational test. The exact arithmetic is included in §7.

**Target and notation.** We study the ordinary stationary word law of [BH](branches.md), with the original likelihood or any nonzero contrast adjustment. The ordinary realization is unweighted, closed, connected, with continuous marks and common sampling units. The four-dimensional realization is given by (BH3). [BD](review-branches.md) excludes all dimensions at most two for ordinary words and excludes dimension three under the additional four-arm tests. Here we work without **any** branching tests. The remaining question is whether a two-dimensional hidden fiber can satisfy the ordinary equations.

### 1. The normalized affine system

Suppose a three-dimensional competitor exists. By the ordinary argument (BA16)–(BA18), transport the fibers horizontally over the real angular parameter \(x\), starting at one fixed circle value. There is a fixed compact smooth surface \(L\), possibly disconnected, smooth real functions \(u=(u_1,u_2)\), \(k\) on \(L\) independent of \(x\), and a fixed smooth positive density \(d\eta\) there. In this normalization
\[
    k=\chi_0,\qquad u_i=\alpha\chi_i\ (i=1,2),\qquad
    k+\alpha\chi_3=1,\qquad F=1+w\cdot u>0,\qquad
    w=(\cos x,\sin x).
\]
In particular \(|u|<1\). In local coordinates write \(d\eta=\rho\,dy_1dy_2\), and set \(A=\rho\,g_x^{-1}\), with \(g_x\) the intrinsic metric of the fiber. The area is \(F^2d\eta\). Thus
\[
       \det A=F^{-4},\qquad
       \mathcal L=\rho^{-1}\partial_i(A^{ij}\partial_j).
 \tag{HM1}
\]
For brevity the fixed positive constants below are
\[
   P=3+c=899/298,\qquad D=2+c=601/298,\qquad
   a=P/300,\qquad b=D/300 .
\]
The function \(k\) here is an affine coordinate, unrelated to a frequency. The action (BH5) and (BA18) read
\[
        \mathcal L u=a k w-\Lambda u,\qquad
        \mathcal L k=-b k+\Lambda(1-k),\qquad
        \Lambda=D-a k+P\,w\cdot u .
 \tag{HM2}
\]
Indeed the entry on \(1=k+\alpha\chi_3\) of the conjugated operator is \(-a k+P\,w\cdot u\); subtract this potential before applying the divergence operator to the three coordinates. The argument uses only ordinary word information.

We use a complex parameter \(\xi\) for the real directions \(w\), writing
\[
          w_1=(\xi+\xi^{-1})/2,\qquad
          w_2=(\xi-\xi^{-1})/(2i).
\]
For real \(x\) this is \(\xi=e^{ix}\). At every point where \(0<|u|<1\), \(F\) has two simple nonzero complex roots in \(\xi\). The real and imaginary parts of \(w\) there are independent real vectors. Indeed rotating \(u\) to \((R,0)\) gives \(w_1=-1/R,\ w_2=\pm i\sqrt{R^{-2}-1}\). We will use moving poles of \(F^{-4}\), with no analytic continuation of the metric assumed.

### 2. The full three-coordinate map cannot have rank at most one on an open patch

Consider the map \((u,1-k)\). If its rank is at most one on a patch, the three coefficient vectors of \(1,w_1,w_2\) on the right side of its equation lie, at points of constant rank one, in the osculating plane of the image curve, by the chain rule for \(\mathcal L\). The same dimension bound is immediate on a constant patch, which in fact is incompatible with (HM2). No open patch has \(k=0\), by the second equation. On a rank-one patch with \(k\ne0\), these coefficient vectors, in column order \(w_1,w_2,1\), form
\[
              k\,\operatorname{diag}(a,a,b)
                   -\binom{u}{1-k}(P u_1,P u_2,D-a k).
\]
Its rank is at least two, hence exactly two. Taking its determinant and using \(bP/a=D\) gives
\[
                       D |u|^2=-D+(a+b+D)k-a k^2 .
\]
The normal to its range is proportional to \((D u,D-a k)\), and annihilates the curve tangent. Thus \(D u\cdot du=(D-a k)\,dk\). Differentiating the last display and comparing gives \((D-a-b)\,dk=0\), so \(k\) is constant. Now its equation in (HM2), for all \(w\), forces \((1-k)u=0\), and \(k=1\) is impossible as \(b\ne0\). This contradicts rank one. We have proved density of full rank two for the three-coordinate map.

### 3. Excluding a rank-one projection by the turning points of a closed fiber curve

Suppose \(\operatorname{rank}du\le1\) everywhere. Take a point of rank two of \((u,k)\) and choose a linear coordinate of \(u\) with nonzero differential there. By Sard's theorem choose a nearby value which is regular on all of \(L\), still meeting the rank-two patch. The connected component of this regular level through the patch is a circle. On a small product neighborhood of that component, \(u\) is constant on each level circle since its differential has rank one. Take \(s\) to be arclength along the immersed curve \(u(s)\) in the plane, and denote its unit tangent, normal and signed curvature by \(T,N,\kappa\). At the chosen level \(s=s_0\), \(k\) is nonconstant on the circle. Take a maximal monotone open arc with nonzero derivative there and use \(t=k\) as second coordinate on it. Any compact subarc admits these coordinates for nearby \(s\). Use \(d\eta=\rho(s,t)\,ds\,dt\). At the endpoints of the arc \(1/\rho(s_0,t)\to0\), since it is the absolute derivative of \(k\) in the original circle coordinate divided by a smooth positive density. Also
\[
                      \int_{\rm arc}\rho(s_0,t)\,dt<\infty .
 \tag{HM3}
\]

Write \(U=A^{ss}, V=A^{st}, W=A^{tt}\). From (HM2) the normal equation is
\[
  \kappa\, U
      =\rho\big(-(D+P\,u\cdot w)u_N+a t(u_N+w_N)\big),
          \qquad u_N=u\cdot N,\quad w_N=w\cdot N .
 \tag{HM4}
\]
At \(s_0\) neither \(\kappa\) nor \(u_N\) can vanish. If \(\kappa=0\), comparison first of the constant term in \(t\), then of its coefficient, is impossible for all \(w\). If \(u_N=0\), positivity of \(U\) fails upon choosing \(w_N=0\). Hence \(0<|u|<1\). Fix a root \(\xi_*(s)\) of \(F\) near \(s_0\). It moves with nonzero derivative in \(s\), since \(F_s=T\cdot w\ne0\) there. At the root \(D+P u\cdot w=-1\), so the right side divided by \(\rho\) in (HM4) is affine in \(t\) with nonzero constant \(u_N\). Thus \(U(s_0,t,\xi_*)\ne0\) except at most one value of \(t\).

On any compact subarc the tangential equation gives
\[
           \partial_s U+\partial_t V
                         =\rho (a t w-\Lambda u)\cdot T .
\]
It follows that \(V=\Theta(s,x)+L(s,t,\xi)\), where \(L\) is Laurent polynomial in \(\xi\) by integration in \(t\). The same \(\Theta\) works throughout the subarc. Put \(D_*=F^{-4}\), independent of \(t\). The remaining equations are
\[
    W=(D_*+V^2)/U,\qquad
    \partial_s V+\partial_t W=\rho(-bt+\Lambda(1-t)).
\]
Consequently
\[
   \partial_s\Theta
       +c_t(\Theta^2+D_*)+d_t\Theta+e_t=0,\qquad
                    c_t=\partial_t(1/U),
 \tag{HM5}
\]
where the subscript on \(c_t,d_t,e_t\) indexes a value of \(t\). These coefficients are rational in \(\xi\), regular at the chosen pole whenever \(U\ne0\) there. This holds also for their spatial derivatives at such points.

We claim \(c_t(s_0,\xi_*)\) is constant over all those \(t\). If it differs at two values, use a common compact subarc containing them. Subtraction of the two equations gives
\[
     \Theta^2+D_*+d\Theta+e=0,\qquad
                     \partial_s\Theta=d'\Theta+e'
\]
with four rational coefficients regular at the moving pole. Here \(d',e'\) name new coefficients, obtained by substitution in (HM5). Both identities are valid near \(s_0\) at generic real parameters. Differentiate the first in \(s\), use the second and substitute out \(\Theta^2\). This gives a linear equation for \(\Theta\) with rational coefficient regular at the pole. Its constant term has a pole of order five from \(\partial_s D_*\), since every other term has order at most four. If the linear coefficient vanishes identically this is impossible. Otherwise the equation expresses \(\Theta\) on a real open arc by a rational function with a pole of order at least five. Substitution into the quadratic would give a rational identity, impossible by its leading pole. This proves the claim.

Thus \(1/U(s_0,t,\xi_*)\) is affine in \(t\) away from at most one exceptional point. That point cannot lie inside the arc, since a zero of \(U\) there would give a divergent reciprocal with bounded derivative. By (HM4), \(1/\rho(s_0,t)\) is a polynomial of degree at most two in \(t\) on the entire arc. Its positive values and its vanishing at an endpoint imply that its reciprocal has divergent integral there, contradicting (HM3). This proves that there is an open patch of rank two for \(u\).

### 4. The graph equation and the degenerate Hessian

On a rank-two patch use \(u=(u_1,u_2)\) as coordinates and write \(k=k(u)\). Shrink away from \(u=0\). The normal equation obtained by the chain rule is
\[
        A:\nabla^2 k
           =\rho\big[(1-k+u\cdot\nabla k)\Lambda
                            -k(b+a\,w\cdot\nabla k)\big].
 \tag{HM6}
\]
In this section the Hessian is the ordinary coordinate Hessian in the \(u\)-plane.

If \(k=k_0+B\cdot u\) on a patch, the coefficients of \(w\) in (HM6) give \((1-k_0)P u=a k B\). On a two-dimensional open set this requires \(k_0=1,\ B=0\), inconsistent with the constant term. Thus the Hessian is not identically zero on any open subpatch.

If the Hessian has rank one throughout a patch, its gradient map is a curve \(p(s)\) with \(p'(s)\ne0\). By symmetry of the Hessian \(p'(s)\otimes ds\), levels of \(s\) are straight lines. Take affine coordinates along them, writing \(u=u_0(s)+t v(s)\), with \(v(s)\ne0\) and \(k\) also affine in \(t\). In these new coordinates continue to write \(U,V,W\) for the density times the cometric entries as in §3, and \(\rho\) for the coordinate density. The determinant remains \(F^{-4}\), since the density is transformed as well. The normal equation determines \(U\) as a Laurent polynomial of degrees \(-1,0,1\) in \(\xi\), because only \(U\) multiplies the nonzero transverse second fundamental coefficient. More explicitly the coefficient matrix in (HM6) pulled to the new coordinates is \((\partial_i u)^\top\nabla^2 k\,\partial_j u\), whose \(ss\) entry alone is nonzero. The two equations for \(u\) read
\[
 (\partial_s U+\partial_t V)u_s+(\partial_s V+\partial_t W)u_t
           +U u_{ss}+2V u_{st}=\rho (a k w-\Lambda u).
\]
Taking the two components in the frame \(u_s,u_t\) gives
\[
           V_t=cV+L_1,\qquad V_s+W_t=d V+L_2
\]
with \(c,d\) independent of \(\xi\) and \(L_1,L_2\) Laurent polynomials of uniformly bounded degree. Thus \(V=\ell(s,t)\Theta(s,x)+L_3(s,t,\xi)\), with \(L_3\) also such a polynomial.

Use \(W=(F^{-4}+V^2)/U\) in the second equation and multiply by \(U^2\). At fixed \(s\) it follows that the rational functions of \(\xi\)
\[
                        U\,\partial_t(F^{-4})-U_t F^{-4}
 \tag{HM7}
\]
as \(t\) varies have finite-dimensional span. Indeed the other terms use only bounded Laurent powers times \(1,\Theta,\Theta^2,\Theta_s\), fixed as functions of the real parameter. Independence of rational functions on the circle is equivalent to their independence as rational functions. But the simple roots of \(F\) move in \(t\), since \(v(s)\cdot w\ne0\) at the roots. Wherever \(U\) is nonzero there, (HM7) has a pole of order five. If this happens at any \(t\), it persists on an open interval. Otherwise \(U\) vanishes at both roots for every \(t\) by reality, so \(U=\ell_0(s,t)F\), with \(\ell_0>0\), by the Laurent degree. The resulting pole in (HM7) has order four and leading coefficient \(-5\ell_0 F_t\). Either situation contradicts finite-dimensional span, since a finite basis of rational functions has only finitely many poles. We are reduced to an open patch with nondegenerate Hessian.

### 5. Noncharacteristic poles and the only possible exceptional graph

Take a local pair of smooth independent complex tangent fields \(X,Y\) in the two null lines of the nondegenerate Hessian in (HM6). This is possible by the two distinct roots of its quadratic binary form. In the frame \(X,Y\), write the density matrix in the original \(u\)-coordinates as
\[
                  A=U X^{\otimes2} + B(X\otimes Y+Y\otimes X)
                                      +VY^{\otimes2}.
\]
The off-diagonal coefficient \(B\) is fixed by (HM6), hence Laurent polynomial in \(\xi\). The determinant and the two divergence equations give
\[
  UV=D_*:=B^2+\det(X,Y)^{-2} F^{-4},\qquad
  XU=a_1 U+a_2 V+a_3,\qquad
  YV=b_1 V+b_2 U+b_3 .
 \tag{HM8}
\]
Indeed the only derivative of \(U\) in \(\operatorname{div} A\) is \((XU)X\), and similarly for \(V\). All \(a_i,b_i\) are smooth spatially and Laurent polynomial in \(\xi\).

**Claim.** At either root of \(F\) at every point one has
\[
                                (XF)(YF)=0.
 \tag{HM9}
\]
Suppose to the contrary both are nonzero at one root. The argument uses logarithmic derivatives (no branches of logarithms). Put
\[
       R=X\log U=a_1+a_2 V/U+a_3/U,\qquad
       S=Y\log V=b_1+b_2 U/V+b_3/V.
\]
Write \([X,Y]=cX+dY\). On the set \(D_*\ne0\), compatibility gives
\[
     XY\log D_*= c R + d(Y\log D_*-S)+ YR+XS .
 \tag{HM10}
\]
In \(YR\) replace \(Y\log U\) by \(Y\log D_*-S\); in \(XS\) replace \(X\log V\) by \(X\log D_*-R\). This produces a Laurent polynomial equation in \(U\) of degrees from \(-2\) to \(2\) after writing \(V=D_*/U\). For example
\[
 YR=Y a_1+(Y a_2)V/U+a_2(V/U)(2S-Y\log D_*)
        +(Y a_3)/U+(a_3/U)(S-Y\log D_*).
\]
The analogous expansion applies to \(XS\). The coefficient of degree zero on the right in (HM10) has at most a simple pole at the chosen root. Only the first logarithmic derivative of \(D_*\), regular coefficients, products \(a_2 b_2\) and multiples of \(a_3 b_3/D_*\) can enter it. The left side has a genuine double pole with leading term \(4(XF)(YF)/F^2\). The equation is therefore nontrivial.

**Justification of the algebraic comparison for smooth coefficients.** Take formal Taylor series in the two spatial variables at the chosen point, and let \(K\) be the fraction field of the ring of complex formal series in those variables. The smooth vector fields act as derivations of \(K\), with \(\xi\) constant. Choose any ordinary real angle at which \(D_*\ne0\). Taylor series jointly there, using \(\xi-\xi_{\rm real}\) as the formal parameter in place of the real angle increment (invertible linear term), send all smooth identities into \(K((\xi-\xi_{\rm real}))\). The rational coefficient field \(K(\xi)\) embeds there. By the preceding nontrivial equation \(U\) and \(V=D_*/U\) are algebraic over \(K(\xi)\). Thus (HM8) holds in a finite algebraic extension with the indicated derivations. In characteristic zero a derivation extends uniquely to such an extension, by differentiation of the minimal polynomial.

Now embed this algebraic extension into Puiseux series at the chosen simple zero of \(F\), using \(F\) itself for the uniformizer and an algebraic closure of \(K\) for the coefficients. This is the elementary degree-at-most-four case of the Newton–Puiseux theorem: one can equivalently solve the polynomial of degree at most four by radicals and expand roots of series by extracting their leading monomial and using the binomial expansion on units. The derivations act on coefficients and on the parameter by the chain rule with \(\xi\) fixed. This agrees with the original derivations by uniqueness. Since \(XF,YF\) are units at the pole, differentiating a pole of positive rational order \(h\) in \(U\) by \(X\), or in \(V\) by \(Y\), gives a pole of order \(h+1\). Derivatives of coefficients cannot cancel this leading term.

But the two pole orders of \(U,V\) sum to four, by (HM8). Take the larger one, of order at least two. Its equation in (HM8) has left side of strictly larger pole order than any term on its right. This contradiction proves (HM9). This calculation used formal series solely to transport a finite algebraic identity and its derivatives; no convergence of a Taylor expansion of the metric was assumed.

In the \(u\)-coordinates the two root covectors are multiples of the two complex values of \(w\), since \(d_uF=w\). They are independent and conjugate. They are the null covectors for \(I-u u^\top\), because \(w\cdot w=1\) and \(u\cdot w=-1\) at the roots. By (HM9) their annihilators are exactly the two null lines of the Hessian. Hence \(\nabla^2 k\) is proportional to \((I-u u^\top)^{-1}\), and thus to the Hessian of \(h=\sqrt{1-|u|^2}\), which is \(-h^{-1}(I-u u^\top)^{-1}\). The proportionality between the Hessians is constant on a connected patch: differentiate and commute mixed derivatives, using independence of the two Hessian columns. Therefore after rotating the two coordinates and the phase origin we must have
\[
                      k=A+B u_1+C h,\qquad C\ne0 .
 \tag{HM11}
\]
Here and below \(A,B,C\) denote constants of the graph, rather than the matrix and its mixed coefficient used previously.

### 6. The exceptional graph on a hemisphere

Write \(q=(u_1,u_2,h)\) with \(h=\sqrt{1-|u|^2}\) for now. The same argument will apply with \(h\) replaced by \(-h\) and \(C\) by \(-C\). In either chart \(k=A+B u_1+C h\). Put \(\ell=1-A\). By (HM2) the full sphere equation is
\[
 \mathcal L q=\mathcal V-\Lambda q,\qquad
 \mathcal V=\left(a k w_1,\ a k w_2,\
                    \frac{\ell\Lambda-(b+a B w_1)k}{C}\right).
 \tag{HM12}
\]
Use stereographic coordinates \(z=s+it,\ y=s-it\), writing \(\partial_z,\partial_y\) for the Wirtinger derivatives. Thus
\[
       u_1=\frac{z+y}{1+zy},\quad u_2=\frac{z-y}{i(1+zy)},\quad
       h=\frac{1-zy}{1+zy},\quad
       e^{2\lambda}=\frac4{(1+zy)^2},\qquad
       F=\frac{(z+\xi)(y+\xi^{-1})}{1+zy}.
\]
Write \(g_0=e^{2\lambda}(ds^2+dt^2)\) for the round metric and \(d\eta=\rho\,d\operatorname{vol}_0\) in this chart; \(\rho\) now denotes density relative to the round area. Let \(G=g_x^{-1}\), \(M=\tfrac12\operatorname{tr}_0 G\). The normal component of (HM12) gives \(2M=\Lambda-\mathcal V\cdot q\). For the trace-free tensor \(T_0=\rho(G-Mg_0^{-1})\) the tangential part gives
\[
              \operatorname{div}_0 T_0
                       =\rho\,\mathcal V_{\rm tan}-\nabla_0(\rho M).
\]
The determinant relative to the round metric is \(\det_0 G=\rho^{-2}F^{-4}\) by (HM1). As in [BD §6.3](review-branches.md), set
\(T=e^{4\lambda}(T_0^{11}-iT_0^{12})\),
\(\widetilde T=e^{4\lambda}(T_0^{11}+iT_0^{12})\). Then
\[
 \partial_y T=U,\qquad \partial_z\widetilde T=\widetilde U,\qquad
 T\widetilde T=D_*=
               e^{4\lambda}\rho^2 M^2-16(z+\xi)^{-4}(y+\xi^{-1})^{-4},
 \tag{HM13}
\]
where
\[
        \widetilde U=e^{2\lambda}
                  \big(\rho\,\mathcal V\cdot q_y-(\rho M)_y\big)
\]
and \(U\) has \(z\) in place of \(y\) in this derivative formula. Indeed in conformal coordinates the divergence of a trace-free contravariant symmetric matrix is \(e^{-4\lambda}\partial_i(e^{4\lambda} T_0^{ij})\). The first derivatives of the density in (HM13) therefore enter with the indicated signs. Both right sides \(U,\widetilde U\) are Laurent polynomials of degrees \(-1,0,1\) in \(\xi\).

**A third-order zero.** Consider the root \(\xi=-z\), using \(z\ne0,\ zy\ne1\) on our chart. We claim the following rational expression vanishes to order at least three there:
\[
                      (1+\xi y)\partial_y\widetilde U
                                     +4\xi\widetilde U .
 \tag{HM14}
\]
The key change from the generic case is that the leading pole in \(D_*\) factors in \(z,y\). In fact, with \(\delta=z+\xi\),
\[
 \partial_y\log D_*=-4/(y+\xi^{-1})+O(\delta^4),\quad
 \partial_z\log D_*=O(\delta^{-1}),\quad
 \partial_z\partial_y\log D_*=O(\delta^3).
\]
As in (BA24), the two divergence identities give
\[
 \begin{split}
 R_*&=D_*\,\partial_z\partial_y\log D_*-2U\widetilde U
                    =P_*\widetilde T+Q_* T,\\
 P_*&=\partial_z U-U\partial_z\log D_*,\qquad
 Q_*=\partial_y\widetilde U-\widetilde U\partial_y\log D_* .
 \end{split}
\]
For example differentiate \(T\widetilde T=D_*\) in both variables and substitute
\(T_z\widetilde T_y=((D_*)_z-\widetilde U T)((D_*)_y-U\widetilde T)/D_*\).
The result follows after collecting terms.

Both \(R_*,P_*\) have at most simple poles. If \(Q_*=0\) identically, (HM14) is immediate. Otherwise \(Q_* T^2-R_* T+P_*D_*=0\) makes \(T,\widetilde T\) algebraic, by the formal Taylor argument of §5 at any ordinary parameter with nonzero \(D_*\). In the expansion at \(\delta=0\), \(\widetilde T\) cannot have a pole: differentiating it by \(\partial_z\) would increase the order by one, contrary to (HM13). Therefore \(T\) has pole order at least four, so \(Q_*T=R_*-P_*\widetilde T\) forces \(Q_*=O(\delta^3)\). This proves (HM14). In the formal argument the conclusion holds for each spatial Taylor series and hence for its point value; the vanishing is an identity on the open chart.

### 7. An explicit three-by-three obstruction

The last computation eliminates the unknown density and all the remaining graph constants. The notation below gives both the formula and a short exact arithmetic recipe.

Use the rational functions
\[
 \begin{aligned}
    q_*&=(z+\xi^2 y)/(1+zy),&
    r&=(D-a k)\xi+P q_*,\\
    v&=a C q_*-\big(b\xi+a B(\xi^2+1)/2\big) h,&
    H&=(C-\ell h)r-vk,\\
    L&=2(v_y k+\ell r h_y)-H_y-2zH/(1+zy).
 \end{aligned}
 \tag{HM15}
\]
Indeed \(q_*=\xi w\cdot u\), \(r=\xi\Lambda\), \(C\xi\mathcal V\cdot q=vk+\ell r h\), \(H=2C\xi M\). In computing \(C\xi\mathcal V\cdot q_y\) the derivative acts only on \(q\), giving \(v_y k+\ell r h_y\). Thus for \(S=e^{2\lambda}\rho>0\),
\[
                       2C\xi\widetilde U=S L-S_y H.
\]
After multiplying (HM14) by \(2C\xi\), its three vanishing coefficients are linear in \(S,S_y,S_{yy}\). Define the column
\[
 E=
 \begin{pmatrix}
   (1+\xi y)L_y+4\xi L\\
   (1+\xi y)(L-H_y)-4\xi H\\
   -(1+\xi y)H
 \end{pmatrix},\qquad
 \mathscr D(z,y;A,B,C)=
          \det[E,\partial_\xi E,\partial_\xi^2 E]_{\xi=-z}.
 \tag{HM16}
\]
The nonzero row \((S,S_y,S_{yy})\) annihilates all three columns. Hence \(\mathscr D=0\) on the spatial open set. This rational identity holds with \(z,y\) independent complex variables, since a polynomial in \(s,t\) vanishing on an open real set vanishes identically and \((s,t)\mapsto(z,y)\) is complex linearly invertible. We therefore may evaluate at points outside the original patch after the rational extension. Applying the same reasoning to the opposite hemisphere parametrization gives also \(\mathscr D(z,y;A,B,-C)=0\).

The following calculations use (HM15)–(HM16) with \(P=899/298,\ D=601/298\). At \(y=0\) the coefficient of \(z^7\) in \(\mathscr D\) is
\[
        -\frac{808201 B^4(601 A-11359 C-601)}{595430820000}.
\]
Using both signs of \(C\) forces \(B=0\), since \(C\ne0\). Next
\[
 \mathscr D(1,1;A,0,C)=
   \frac{899 C^2}{166507500}
        \big(899 A^3-114375 A^2-1986900 A-29800 C^2+2235000\big).
\]
Call the parenthesized polynomial \(Q\). Divide \(\mathscr D(1,0;A,0,C)\) by \(Q\) as a polynomial in \(C\), leaving remainder \(p_0(A)+C p_1(A)\). Thus both \(p_0(A),p_1(A)\) must vanish, again using both signs of \(C\). These polynomials of degrees seven and six have coprime reductions modulo 101, of the same degrees. The monic reductions are
\[
 \begin{split}
  &A^7+21A^6-3A^5-46A^4-7A^3-34A^2-34A+13,\\
  &A^6-16A^5-41A^4-22A^3+25A^2+48A+18 .
 \end{split}
\]
Their gcd is one by Euclidean division. All denominators used here are units modulo 101. Hence the resultant is nonzero over the rationals, contradicting a common complex root. This excludes (HM11).

**Reproducing the arithmetic.** The following exact SymPy calculation uses \(t\) for \(\xi\), and \(\mathtt{D0}\) for the fixed constant \(D\). It differentiates before each specialization of a coordinate.

```python
import sympy as s
z,y,t,A,B,C=s.symbols("z y t A B C")
P=s.Rational(899,298)
D0=P-1
a,b,ell=P/300,D0/300,1-A
h=(1-z*y)/(1+z*y)
k=A+B*(z+y)/(1+z*y)+C*h
q=(z+t*t*y)/(1+z*y)
r=(D0-a*k)*t+P*q
v=a*C*q-(b*t+a*B*(t*t+1)/2)*h
H=(C-ell*h)*r-v*k
L=2*(v.diff(y)*k+ell*r*h.diff(y))-H.diff(y)-2*z*H/(1+z*y)
E=[(1+t*y)*L.diff(y)+4*t*L,
   (1+t*y)*(L-H.diff(y))-4*t*H, -(1+t*y)*H]
def det(Z,Y,beta):
    def row(f):
        f=f.subs({z:Z,y:Y,B:beta})
        return [s.cancel(f.diff(t,j).subs(t,-Z)) for j in range(3)]
    return s.Matrix([row(f) for f in E]).det(method="domain-ge")
print(s.factor(s.Poly(det(z,0,B),z).nth(7)))
Q=899*A**3-114375*A**2-1986900*A-29800*C**2+2235000
print(s.factor(det(1,1,0)))
u=s.rem(det(1,0,0),Q,C)
R=[]
for j in range(2):
    p=s.Poly(u.coeff(C,j),A)
    coeff=[int(c.p)*pow(int(c.q),-1,101) for c in p.all_coeffs()]
    red=s.Poly.from_list(coeff,A,modulus=101)
    assert red.degree()==p.degree()==7-j
    R.append(red.monic())
print(R,s.gcd(*R))

```

### 8. Conclusion

Rank at most one for the projection \(u\) everywhere is impossible by §§2–3. On a rank-two patch its graph Hessian cannot vanish identically or have rank one on an open set by §4. Therefore there must be a nondegenerate Hessian patch. Sections 5–7 first force and then exclude its only possible graph. This contradiction rules out every three-dimensional ordinary competitor.

**Theorem HM.** The ordinary stationary word law of BH at any one positive tick has least smooth dimension exactly **four**. The same minimum holds for two and three arms, for every star order, and for the full tree law of each given weight. In fact imposing more of the indicated data cannot lower the minimum and the original four-manifold realizes all of them. Every larger dimension is obtained by taking products with unused closed factors.

The proof concerns ordinary unweighted Riemannian volume. The weighted three-dimensional model in [HQ](hierarchy.md) is consistent with HM because the density in (HM1) then no longer fixes the determinant. In particular the dimension of the reached module over a circle, even when it is exactly four, does not imply a three-dimensional **ordinary** realization.
