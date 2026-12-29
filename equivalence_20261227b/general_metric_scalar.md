# Complex singularities of a single observed speed can exclude every finite microscopic dimension

## 1. Statement

Let \(M\) be a closed connected smooth Riemannian manifold of any positive dimension with probability volume. Suppose one real observed nonconstant eigenfunction satisfies
\[
     \Delta f=\lambda f,\qquad |df|^2=a(f),\qquad
     f(M)=[t_-,t_+],\qquad a(t)>0\quad(t_-<t<t_+),
                                                                  \tag{MS1}
\]
with \(\Delta=-\operatorname{div}\nabla\) and \(a\) smooth on the interior. The observed function can be rescaled. Restrict any complete-band comparison to \(1,f\) with all word lengths and strictly positive integer waits at its given heat step. Denote by \(\mathcal H\) the smooth reached Hilbert space of this restriction, \(K=\exp(-\tau\Delta)|_{\mathcal H}\) and
\[
 \mathcal D_s=\{u\in K\mathcal H:f^i u\in K\mathcal H
                                    \ (0\le i\le s)\}.
\]
A microscopic comparison is reversible with positive masses and bounded representatives. No spectral sparsity of its rows, no stationary gap and no preassigned point correspondence are assumed in the obstruction.

**Theorem MS.** Suppose \(a\) is real analytic on an interior subinterval and admits continuation along a complex path from that subinterval to one of the local branches below. The path before the endpoint is ordinary for the scalar equation, meaning that the continued coefficients in (MS3) below are holomorphic there. A statement about one branch only requires that branch to be accessible.

1. At a finite point use \(x=t-t_0=z^e\), \(e\ge1\) an integer. Suppose \(a(t_0+z^e)=z^w A(z)\) with \(A\) holomorphic and nonzero at zero, and \(w<e\) an integer. If \(w\ne0\), then \(\mathcal D_2=0\). This includes every finite pole of a rational \(a\), with no restriction on the other zeros or poles.
2. At infinity use \(x=1/t=z^e\). Suppose \(x^4a(1/x)=z^w A(z)\) with the same hypotheses. If \(w\ne0\), again \(\mathcal D_2=0\). In particular every polynomial of degree at least five works.
3. In either case if \(w=0\) and \(A(z)\) has some nonzero Taylor coefficient of degree not divisible by \(e\), then \(\mathcal D_1\) consists exactly of constants.

All statements hold at **every** \(\tau>0\) on the same manifold. In cases 1 and 2 every site has at least \((3/2)^k\) distinct sites in its radius-\(k\) support ball. In case 3 every site has at least \(2^{k-1}+1\) destinations in exactly \(k\) steps for \(k\ge1\). Thus no positively separated bounded-jump placement in any finite-dimensional Euclidean space can realize the record. A full band containing \(f\) obeys the same obstruction. See [the geometric examples](general_metric_sphere.md) and [the elliptic-period theorem](general_metric_period.md) for the squarefree cubic and quartic cases requiring a different argument.

## 2. Scalar reduction without assumptions on connected level sets

In fact \(\mathcal H\) is exactly the space of functions of \(t=f\). Here is a proof applicable to disconnected levels and arbitrary topology. The endpoints are null levels. At any point with nonzero value a zero of \(f-f_*\) of infinite order is incompatible with \(\Delta f=\lambda f\). The finite-order strata are locally contained in regular hypersurfaces given by lower derivatives, so the two endpoint levels are null. Also \(t_-<0<t_+\) by mean zero.

On each interior strip the proper submersion \(f\) has a smooth positive density \(b(t)\,dt\) for its image law, by flow coordinates for \(\nabla f/a(f)\) on shorter compact strips. Let \(B\) denote conditional expectation given \(f\), with \(\bar u(t)\) the conditional average of a smooth \(u\). Against smooth compactly supported tests of \(t\), integration by parts first with the eigenfunction and then with \(u\) times the test gives
\[
    (a b)'=-\lambda t b,\qquad
    (a b\bar u)'=b\,\overline{\langle df,du\rangle}
                                      -\lambda t b\bar u .
\]
Thus \(a\bar u'=\overline{\langle df,du\rangle}\). Jensen gives \(\int a|\bar u'|^2 b\,dt\le\int|du|^2\). The resulting \(Bu=\bar u(f)\) belongs to the ambient form domain. Indeed replace \(f\) in this expression by its clipping to a compact subinterval exhausting the interior. The clipped compositions are Lipschitz, converge in \(L^2\) by boundedness, and their gradients converge in \(L^2\) by the displayed estimate. The derivative formula gives
\[
             \mathcal E(Bu,v)=\mathcal E(Bu,Bv)
                                      =\mathcal E(u,Bv)
\]
for the ordinary Dirichlet form on smooth inputs, hence on its domain by density and contraction. By testing the weak resolvent equation this implies commutation with \((I+\Delta)^{-1}\), hence with heat. The range of \(B\) contains the unit and is invariant under multiplication by \(f\), so it contains the reached space. Conversely the reached space contains all polynomials in \(f\) by heat injectivity and the positive-gap construction. These are dense in the space of functions of \(f\) by polynomial approximation. This proves the assertion.

On the interior, smooth reached eigenfunctions are smooth functions of \(t\) by the local submersion charts and obey
\[
       L v=-a(t)v''+\lambda t v',\qquad L v=\nu v.              \tag{MS2}
\]
This argument only uses the common speed in (MS1). It does not assert a common speed for a general observed eigenfunction.

## 3. Continued heat germs

Use the following simultaneous notation at either proposed singularity. At a finite point set \(x=t-t_0,\ Y=v(t),\ A_*(x)=a(t_0+x)\). At infinity set \(x=1/t,\ Y=xv(1/x),\ A_*(x)=x^4a(1/x)\). Straight differentiation gives the transformed operator
\[
      \mathcal L Y=-A_*(x)Y''+b_1(x)Y'+b_0(x)Y,\qquad
 \begin{cases}
   b_1=\lambda(t_0+x),\ b_0=0&\text{at a finite point},\\
   b_1=-\lambda x,\ b_0=\lambda&\text{at infinity}.
 \end{cases}                                                     \tag{MS3}
\]
At infinity the factor \(x\) in \(Y\) conjugates the differential expression and is included for every input, not just the initial eigenfunctions.

For \(x=z^e\) and \(A_*(x)=z^w A(z)\), an eigenfunction satisfies the system for \(Y,Y_x\)
\[
  \partial_z Y=e z^{e-1}Y_x,\qquad
  \partial_z Y_x=\frac{e z^{e-1-w}}{A(z)}
                     \big(b_1(z^e)Y_x+(b_0(z^e)-\nu)Y\big).
\]
It is holomorphic through \(z=0\) because \(w<e\). In the variables \((Y,Y_x/\sqrt{1+\nu})\) all coefficient norms on a smaller disk are at most \(C\sqrt{1+\nu}\). The same estimate holds on a compact ordinary continuation path from the original analytic subinterval, using finitely many charts. At an initial regular real point a normalized eigenfunction and its \(t\)-derivative have at most polynomial growth in \(\nu\), by elliptic estimates on the original closed manifold. Integration of the scaled system gives
\[
           C(1+\nu)^C e^{C\sqrt{1+\nu}}
\]
as a bound on the continued germs, including a neighborhood of the endpoint. The positive heat factor beats this estimate even after multiplying by any fixed power of \(\nu\). Cauchy–Schwarz and the ordinary polynomial eigenvalue count give locally normally convergent expansions for every heat vector and all its iterated Laplacians. Equation (MS3) relates the successive germs on the punctured disk and each germ is holomorphic through zero.

The continuation of a nonzero heat vector is nonzero. Otherwise it vanishes on the initial strip and hence on an ambient open set. All Laplace powers vanish there by locality. Analyticity in heat time followed by isolation of the first nonzero spectral component and unique continuation contradicts this, as in [CG](../dimensions_20261227/curvature_growth.md).

## 4. A forbidden list of vanishing orders

Let \(N=2e-w>e\). If a nonzero heat germ \(Y\) has order \(n\) in \(z\) different from \(0,e\), its leading term under the second derivative in \(x\) is multiplied by \(n(n-e)/e^2\) and drops \(2e\) orders. Multiplication by \(A_*\) gives exact order \(n-N\) in (MS3), strictly below the order of either other term. A negative output order would violate holomorphy. Iterating on the successive germs therefore gives
\[
                    \operatorname{ord}_z Y\equiv0\ \text{or }e
                                                        \pmod N . \tag{MS4}
\]
There is no assumption about the vanishing orders of individual eigenfunction components in this argument. It applies directly after all cancellations in the heat expansion.

At a finite point membership in \(\mathcal D_2\) implies that \(u,(t-t_0)u,(t-t_0)^2u\) belong to the complexified heat range. Their transformed orders are \(n,n+e,n+2e\). At infinity the orders from \(u,tu,t^2u\) are \(n,n-e,n-2e\). If \(w\ne0\), then \(N>e,\ N\ne2e\). In either direction the three residues are distinct, contradicting (MS4). This proves cases 1 and 2.

## 5. A nonintegral correction at a nonzero leading coefficient

Suppose \(w=0\) and let \(\delta>0\) be the least noninteger exponent with nonzero coefficient in \(A_*(x)=A(z)\), \(x=z^e\). Denote its coefficient by \(A_\delta\), and write \(A_0=A(0)\). By (MS4) each nonzero heat germ has integer leading exponent \(n\) in \(x\). For every such germ the first possible noninteger term has exponent at least \(n+\delta\). Moreover if the coefficient of \(x^n\) is \(c_n\ne0\), then
\[
         [x^{n+\delta}]Y=c_n J_n,\qquad
 J_0=J_1=0,\qquad
 J_n=\frac{n(n-1)}{(n+\delta)(n+\delta-1)}
                         (J_{n-2}-A_\delta/A_0) \quad(n\ge2).   \tag{MS5}
\]
Coefficients here are convergent Taylor coefficients in \(z\).

First, for every eigenfunction, no noninteger power below \(2+\delta\) can occur. In \(Y''=(b_1Y_x+(b_0-\nu)Y)/A_*\), a first such term would have nonzero second derivative and give an unmatched noninteger exponent two lower. Indeed \(Y_x\) is holomorphic in \(z\), and the first possible noninteger term of the inverse coefficient has exponent \(\delta\). This proves the same vanishing for heat vectors by normal convergence and handles \(n=0,1\). For \(n\ge2\) the next germ \(\mathcal L Y\) has leading exponent \(n-2\) and coefficient \(-A_0 n(n-1)c_n\). By induction a first fractional power of \(Y\) below \(n+\delta\) would again produce a lower fractional power forbidden in the next germ. At exponent \(n-2+\delta\) the only noninteger contributions in (MS3) are
\[
     -A_0(n+\delta)(n+\delta-1)[x^{n+\delta}]Y
                         - A_\delta n(n-1)c_n .
\]
Comparison with the next germ gives (MS5).

The real sequence \(j_n=-A_0 J_n/A_\delta\) starts at \(0,0\), then increases strictly from index 1 onward. Indeed \(j_n=r_n(1+j_{n-2})\), where \(r_n=n(n-1)/((n+\delta)(n+\delta-1))\) increases strictly for \(n\ge2\). For \(u,tu\) both in the heat range, multiplication by \(x\) at a finite point would require \(J_n=J_{n+1}\), so \(n=0\). At infinity multiplication by \(1/x\) requires \(n\ge1\) and \(J_n=J_{n-1}\), so \(n=1\). In the respective cases the constant coefficient or the coefficient of \(x\) gives an injective complex-linear functional on the complexified common domain. The constant function 1 belongs to it, proving case 3.

## 6. Consequences for actual support balls

The scalar case \(N_2=2\) of [HA](lead_analytic.md) gives the \((3/2)^k\) lower bound when \(\mathcal D_2=0\). One can see it directly. On a finite ball let \(E\) be the span of its reached rows and \(E'\) the span for the next ball. Then \(W=KE\) has dimension \(\dim E\), and \(W,fW\subset E'\). Asking first that \(fu\in W\) for \(u\in W\), and then that \(f^2u\in W\) on that subspace, costs at most \(2(\dim E'-\dim E)\) dimensions. The remaining dimension must be zero.

When the complexified \(\mathcal D_1=\mathbb C1\), the span \(E_*=KE+fKE\) has dimension twice that of \(E\), less one exactly when both \(1,f\) lie in \(E\). Indeed \(K v+f K w=0\) implies \(Kw\) is constant and \(Kv\) a multiple of \(f\). Also \(1\in E_*\) requires \(1\in E\), by applying the same argument to \(K v+f K w=1\). Thus starting from any nonconstant row \(h\) never introduces \(1\) and doubles the dimension at each step. Starting from a nonzero constant gives dimension two at the first step and thereafter twice minus one. The adjoint propagation identities bound each such span by the number of exact-step destinations as in [AT](analytic_torus.md). This gives the claimed ranks. If a ball is infinite the ball bound is automatic. For the exact-step count, infinite intermediate destination sets can be handled by the norm-convergent row expansions of [the pairing proof](../reconstruction_20261226/dimension_count.md). \(\square\)
