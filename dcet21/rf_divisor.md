# Indicial tests on a two-dimensional polar quotient

## 1. A restriction on critical divisors

Use the setting of [BR](rf_round.md), now with arbitrary reflected orbit metric and with vanishing angular connection curvature. After changing angular gauge we can assume the metric has no mixed terms on the open chamber. The same local argument works on any surface orbit quotient with a torus of rank two, an open patch of principal orbits, a complete nonconstant band and a tuple of gradient expressions forming an embedding. We assume all orders admit a model in the high-rank regime of [TB](rf_toric.md). Its consequences used here are finite spectral support and finite trigonometric expansions for gradient expressions on all geodesics.

Work on the base in local geodesic normal coordinates \(t,b\), initially real with angular coordinates \(\phi_1,\phi_2\) horizontal. The cometric has blocks
\[
                   1,\quad p(t,b),\quad C(t,b).
\]
By the proof of [GS §§2–3](geo_surfaces.md) used on the regular base patch and the restrictions of the invariant functions, \(p\) is meromorphic in complex \(t\) and small complex \(b\), at generic starting data. Indeed take two independent invariant functions \(u,v\) from the gradient algebra and include their gradient products. They have finite trigonometric restrictions on the horizontal geodesics. Choose the initial normal arc giving the regular analytic frequency expansions as in GS. A torus-equivariant finite embedding tuple and its gradient products have the same assertion on these horizontal geodesics, by the detecting Hankel argument with the parameter restricted to the horizontal coordinates. In the flat angular gauge, the restrictions of the angular character functions are consequently holomorphic in this domain. Locally, when the metric and tuple are analytic, the zero-curvature gauge is analytic as well, by integration of an analytic closed connection form. The metric and embedding are analytic by DG. The torus action in the embedding coordinates is linear after enlargement of the tuple. Local analytic sections on the principal stratum follow by the analytic inverse function theorem.

Let \(J=\partial(u,v)/\partial(t,b)\) denote the Jacobian determinant. Then
\[
                 H=\Gamma(u,u)\Gamma(v,v)-\Gamma(u,v)^2=pJ^2
\]
belongs to the invariant gradient algebra and is nonzero. The angular cometric \(C\) is meromorphic by inversion of the Jacobian on a full-rank embedding minor and evaluation of the gradient entries. These identities continue meromorphically from the initial neighborhood. In particular consider a zero divisor of \(p\) as in (GS6),
\[
                  x=t-a(b),\quad p=x^k h(t,b),\qquad h\ne0,
                                                                    \tag{RD1}
\]
working over a smooth local divisor and choosing all data generically along it. Write
\[
                    \alpha=\operatorname{ord}_{x=0}(p\det C).
\]

**Theorem RD.** At any such divisor the angular cometric \(C\) is holomorphic generically. The only possible order is \(k=2\), and then \(\alpha\) is a positive multiple of four. In particular if a branch point of the meromorphic Jacobi quotient of GS occurs, the indicated simultaneous vanishing of the angular determinant is necessary.

The last conclusion is an obstruction. In the flat-connection setting [RN](rf_null.md) excludes the order-two possibility as well by a different argument.

## 2. Poles of the angular matrix

Suppose \(C=x^{-m}(C_{-m}+O(x))\), \(m\ge1\), with \(C_{-m}(b_0)\ne0\) at the chosen parameter. Set the initial angular momentum to \(\epsilon^{m/2}\eta\), \(x(0)=\epsilon\), and use affine time \(s=\epsilon \tau\). Denote radial momenta by \(P,T\) conjugate to \(t,b\), and take \(P(0)=\lambda,\ T(0)=0\). The Hamiltonian is
\[
        \tfrac12(P^2+pT^2+\epsilon^m\eta^\top C\eta).
\]
In the scaled coordinate \(X=x/\epsilon\) the limiting equations at \(b=b_0,\ X(0)=1\) are
\[
      X'=P,\qquad P'=(m/2)c X^{-m-1},\qquad
                    c=\eta^\top C_{-m}(b_0)\eta.
\]
In fact \(b'=\epsilon pT,\ X'=P-a'(b)pT\) and the scaled equation for \(T\) has finite coefficients, including the term from \(-a'(b)\partial_x C\) in the fixed-\(t\) derivative. All initial jets converge by analyticity near \(X=1\). Taking \(\lambda^2=-c\ne0\) gives
\[
                  X=(1+(m+2)\lambda \tau/2)^{2/(m+2)}.          \tag{RD2}
\]
All finite Hankel tests from [BX §5](rf_box.md) hold for the meromorphically continued equations at regular complex points, since they are polynomial in initial momenta and the identity holds on the real patch. The tests also hold in the scaled limits.

Put \(l=\operatorname{ord} H=k+2\operatorname{ord}J\). The function \(H\) has positive order and \(\Gamma(H,H)\) has order \(2l-2\) by (RD1), since the transverse derivative squared acquires the positive order \(k\). Dividing by the corresponding powers of \(\epsilon\), each limiting test gives the corresponding power of \(X\) times a nonzero scalar. Entirety therefore gives \((m+2)\mid 2l\) and \((m+2)\mid(4l-4)\). Thus \(m+2\mid4\), so \(m=2\) and \(k\) is even.

At \(m=2\) take a nonzero torus character component \(f=h_w(t,b)e^{iw\cdot\phi}\) of the algebra and let \(a_w=\operatorname{ord} h_w\ge0\). Its weight \(w\) can be chosen with \(w^\top C_{-2}\ne0\) since the weights span the angular space. The scaled angular equation is \(\phi'=X^{-2}C_{-2}\eta\) in the limit. Thus after division by \(\epsilon^{a_w}\) the test gives a nonzero scalar times
\[
               (1+2\lambda\tau)^{a_w/2+i w^\top C_{-2}\eta/(2\lambda)} .
\]
Both choices of \(\lambda\) must give entire germs. Consequently \(i w^\top C_{-2}\eta/\lambda\) is an integer, locally constant in \(\eta\) when the root is chosen analytically. Squaring gives a polynomial identity
\[
                 (w^\top C_{-2}\eta)^2=N^2\,\eta^\top C_{-2}\eta
\]
for a nonzero integer \(N\). Therefore \(C_{-2}\) has rank one, and \(w^\top C_{-2}w=N^2\), by factoring the rank-one symmetric matrix over \(\mathbb C\). This holds locally along the divisor with the same \(N^2\). In particular \(\operatorname{ord}\det C\ge-3\), so \(\alpha\ge k-3\ge-1\).

On functions of weight \(j w\), the Laplacian has indicial coefficient at order \(l'\) given by
\[
                    l'(1+\alpha/2-l')+j^2N^2 .                 \tag{RD3}
\]
Indeed the volume factor is \((p\det C)^{-1/2}\), the \(t\)-derivative gives the radial part and all \(b\)-derivative terms contribute strictly higher orders by \(k\ge1\). The angular operator is just multiplication by \(j^2 w^\top Cw\). For large positive integers \(j\) (RD3) has no integral root. Its roots are
\[
            \tfrac12(1+\alpha/2)\ \pm\
                          \sqrt{j^2 N^2+(1+\alpha/2)^2/4}.
\]
The square root differs from \(j|N|\) by a strictly positive quantity tending to zero, since \(1+\alpha/2>0\). This excludes integral roots regardless of whether the constant offset is integral. Hence the successive Laplacian iterates of \(f^j\) have distinct decreasing orders. This contradicts finite spectral support and proves the holomorphy assertion.


## 3. The simple zero of the base cometric

Now \(C\) is holomorphic along the generic divisor, so \(\alpha\ge k\). On invariant functions (RD3) has \(j=0\). If \(k=1\), the positive odd order of \(H\) forces an odd integer indicial root \(1+\alpha/2=2M+1\), \(M\ge1\), or else its iterates would have strictly decreasing odd orders. For every finite spectral vector considered below with meromorphic continuation in the given coordinates, the order can never be negative or a positive odd integer less than \(2M+1\). In either case further iterates would give the same impossible sequence. This applies in particular to every polynomial in \(L\) applied to invariant algebra elements.

We first straighten the divisor in complex normal coordinates, still denoted by \(x,b\). The radial inverse metric \(\partial_t^2+p\partial_b^2\) in the symbol sense is holomorphic across the divisor, with \(d(t-a(b))\) of squared norm one there. Start the analytic Hamiltonian flow for half this quadratic form at the conormal \(d(t-a(b))\) over the divisor and take time as \(x\), initial parameter as \(b\). Its initial base columns are \((1,0)\) and \((a',1)\), hence these are holomorphic coordinates. The transported covector equals \(dx\). Its pairing with the trajectory velocity is one, and its pairing with the variation in the initial parameter stays zero by Hamilton's equations and fixed energy. Thus the new radial cometric has diagonal entries \(1,\ p=x h(x,b)\), with \(h(0,b)\ne0\), by the determinant transformation. The original order \(\alpha\) of the full cometric determinant is unchanged.

In these coordinates the radial Laplacian expands as
\[
 \begin{split}
 Lf={}&-\partial_x^2 f+\frac{2M}{x}\partial_x f
             +\sum_{j\ge0} a_j(b)x^j\partial_x f\\
        &+\sum_{j\ge1}x^j T_j f,\qquad
             T_1=-h(0,b)\partial_b^2+c_1(b)\partial_b,
 \end{split}                                                      \tag{RD4}
\]
with transverse differential operators \(T_j\) of order at most two. This is the divergence formula with the continued radial-angular density. Write \(\lambda_l=l(2M+1-l)\), positive at every integer \(1\le l\le2M\).

There is an invariant finite spectral vector of order \(2M\). Take a sufficiently high even power of \(H\) and lower its order with \(L\), using the nonvanishing of \(\lambda_l\) for all positive even \(l\). Write its leading coefficient as \(f_0(b)\). In \(L^M\) applied to this vector, the coefficient of \(x^1\) must vanish. The initial coefficient of \(x^{2M+1}\) contributes zero by \(\lambda_{2M+1}=0\). The only other possibilities insert \(a_0\partial_x\) once instead of the leading part in (RD4). All such coefficients are positive constants times \(a_0 f_0\), since all intervening positive powers are at most \(2M\). It follows that \(a_0=0\).

We need the following leading-coefficient fact. There are infinitely many linearly independent leading coefficients of invariant finite spectral vectors of order \(2M-2\). To see this, put \(z=H^{1/l}\) on a smaller neighborhood using a holomorphic branch of the \(l\)-th root of the unit, where \(l=\operatorname{ord}H>0\). This is a local transverse coordinate. Some invariant polynomial expression \(f\) has a nonconstant coefficient in its \(z\)-expansion with parameter \(b\), because otherwise the two independent functions \(u,v\) would both depend only on \(z\), impossible by analytic continuation of their nonzero Jacobian. Take its first such coefficient \(F_j(b)\), and let \(P\) be the truncation of the preceding lower terms, with constant coefficients. The product
\[
                     g=\prod_{\zeta^l=1}(f-P(\zeta z))
\]
is polynomial in \(f,H\), since it is unchanged by multiplying \(z\) by an \(l\)-th root of unity. At least the factor at \(\zeta=1\) has leading coefficient \(F_j\). Every factor has leading coefficient either \(F_j\) or a nonzero constant. Thus the leading coefficient \(G(b)\) of \(g\) in \(z\) is nonconstant. If \(a=\operatorname{ord}g\), then \(g^l\) and \(H^a\) have the same order and ratio of leading coefficients \(G^l\), still nonconstant in the \(x\)-coordinate. For any large \(D\) take the \(D+1\) products of degree \(D\) in these two functions and multiply them all by a sufficiently high common power of \(H\) to produce an even order at least \(2M\). If this is needed with \(l\) even, the original common order \(alD\) is already even. Their leading coefficients are independent, since powers of a nonconstant holomorphic function are independent. Lower all their orders to \(2M-2\) by the same number of applications of \(L\). At each step the leading coefficient is multiplied by the same nonzero scalar. This proves the fact.

Finally take any such vector \(f=x^{2M-2}(f_0+f_1 x+\cdots)\). The order-\(1\) coefficient of \(L^{M-1}f\) gives \(f_1=0\), since \(a_0=0\) and all relevant odd \(\lambda_l\) up to \(2M-1\) are nonzero. The coefficient of \(x^1\) in \(L^M f\) needs an increase of three over the lowest formal degree \(-2\). The term of degree \(2M+1\) in \(f\) contributes zero by its indicial coefficient. Terms with a gain of one in a differential operator are absent, and \(f_1=0\). Thus the sole possible contribution is one insertion of \(a_2 x^2\partial_x+x T_1\) in the leading chain, starting with \(f_0\). The result is a fixed second-order ordinary differential operator in \(b\) applied to \(f_0\). Its second-derivative coefficient is a nonzero multiple of \(-h(0,b)\), because all intervening indicial factors are positive and the insertion at the last step starts at degree zero and contributes \(T_1 f_0\). This also covers \(M=1\) directly. All these coefficients of \(x^1\) must vanish, contrary to the infinite-dimensional family of \(f_0\)'s and a local solution space of dimension at most two. This excludes \(k=1\).

## 4. Higher orders

For all \(k\ge3\), the complex null-curve argument of [GS §5](geo_surfaces.md) works on a twofold branched parameter when \(k\) is odd. Only radial invariant functions are used. To give the details, put \(t=a(b_0)+z^2\), \(b=b_0+z^2 u(z)\) and \(x=z^2(1-a'(b_0)u+O(z^2u^2))\). The null equation is
\[
       \frac{db}{dz}=2i z^{k+1}
                  \left(\frac{x}{z^2}\right)^{k/2}h^{1/2}.
\]
It has a holomorphic solution \(b=b_0+O(z^{k+2})\) varying holomorphically in \(b_0\). Indeed solve for \(u\) by integrating the right side from zero and dividing by \(z^2\). On a small closed disk and a small ball of bounded holomorphic \(u\) the resulting operator maps into that ball and has Lipschitz constant \(O(\operatorname{radius}^k)\), by local analytic branches near \(x/z^2=1\). Iteration proves the assertion.

The affine parameter derivative along this curve is \(z^{k-1}V(z)\,d/dz\), with \(V\) holomorphic and nonzero at zero. In fact for \(v=dt/ds\) with \(s\) affine, the \(t\)-equation gives \(d\log v/dt=\partial_t\log\sqrt p\) as in GS, and multiplication by \(2z\) gives \(d\log v/dz=k/z+O(1)\). The \(b\)-equation follows by differentiating the null relation where \(db/ds\ne0\).

Every radial invariant expression on this curve is holomorphic near zero. Its derivative Hankel tests continue along the complex null curve as in GS and BX, since they hold for horizontal geodesics and the radial metric is meromorphic. Hence its successive affine derivatives are linearly dependent over the constants, by the holomorphic Wronskian test on a punctured patch. A first nonconstant Taylor term of order \(j>0\) would give the strictly increasing orders \(j+m(k-2)\) for the positive derivative iterates \(m\), impossible for dependent functions. Thus all such functions are constant along each of these curves. They sweep an open set, by using \(b_0\) and small nonzero \(z\) as parameters. Indeed the coordinate Jacobian is \(2z+O(z^{k+1})\). This contradicts the nonzero Jacobian of \(u,v\) by analytic continuation. Therefore \(k=2\) is the only remaining order.

At \(k=2\) choose a real tuple \(U\) of four independent functions in the gradient algebra and take \(H_*=\det\Gamma(U,U)\). Its order is \(\alpha+2\operatorname{ord}\det dU\) by the full metric determinant. The Jacobian is holomorphic here by the flat angular gauge and the trigonometric restrictions of torus components as above. If \(\alpha\) is odd then \(H_*\) has odd order and its iterates have strictly decreasing odd orders, again impossible. In this computation angular derivatives of \(w\) can cause no order loss, since the divisor is independent of the angles and \(C\) is holomorphic. If the chosen minor is not initially nonzero on the signed section, first translate functions by a fixed residual rotation to a regular principal point. Angular derivatives and all the indicated iterates continue holomorphically or meromorphically in the full parameter family.

If \(\alpha=2\pmod 4\), the second indicial root \(j_*=1+\alpha/2\) is positive even. The invariant function \(H^D\) for any sufficiently large integer \(D\) has order at least \(j_*\) and nonzero constant projection. The order of each nonzero successive iterate stays at least \(j_*\). Indeed application of \(L\) leaves at least \(j_*-1\) by indicial cancellation at \(j_*\), and order \(j_*-1\) is impossible by strict further descent through odd orders. The nonzero constant projection, a polynomial in \(L\) on this finite spectral span, contradicts this conclusion. As \(\alpha\ge k=2\), only positive multiples of four remain. This proves RD. \(\square\)
