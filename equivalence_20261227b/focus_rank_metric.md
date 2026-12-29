# Two independent times in dimension four with a spatial tail test

## 1. A sharp restricted theorem

Use the mixed positive-gap comparison of [FM](five_mixed_lower.md) through five observations, at any finite positive list of rational rank two. The common atomic probe \(g\) is bounded and is a normalized eigenprobe at the prescribed multipliers of a real normalized positive-energy eigenfunction \(f\). Assume an upper gap off constants for at least one listed step. These conditions apply in particular to any complete nonconstant band with bounded representatives. Denote the smooth positive Laplacian by \(L\), its simple eigenbasis by \(\phi_i\), and the energies by \(\lambda_i\) in increasing order. The square \(f^2\) will be cyclic. The paired observations then force an isometry \(U\) on the entire smooth Hilbert space. For a center \(o\) in the union support graph of the listed motions, set
\[
       T_i(D)=\|{\bf1}_{B_D(o)^c}\,g\,U\phi_i\|_{L^2(\pi)} .
\]
No order-six identity is assumed. In particular \(U\phi_i\) need not be bounded. The geometry condition below uses only the mass of individual states outside a ball.

**Theorem RT.** On any fixed smooth closed connected four-manifold, prescribe a finite nondecreasing function \(H(x)\ge1\) tending to infinity, no matter how slowly. There is a residual set of smooth metrics with the following property, simultaneous in the choice of observed eigenprobe and of the time list. If a comparison satisfies \(|B_D(o)|=O((1+D)^3)\), then for each \(0<\delta<1\) there are \(a>0\) and arbitrarily large cuts \(X\) at which at least the fraction \(1-\delta\) of the positive eigenlines below \(X\) satisfy
\[
                      T_i(\lfloor a X^2\rfloor)>X^{-H(X)} .
                                                                    \tag{RT1}
\]
One may require the same conclusion in the sense of singular values of the tail operator on the whole low space, with a loss of at most \(\delta\) in the dimension fraction.

There is a second version on \(\mathbb T^4\), residual in the open cone of positive definite real contravariant densities in the fixed Banach algebra
\[
          \|A\|_{\mathscr G}=\sum_{k\in\mathbb Z^4}
                       \|\widehat A(k)\|\,\exp(s|k|^{1/3}),\qquad s>0 .
                                                                    \tag{RT2}
\]
Every density in this cone gives a smooth metric by the usual determinant formula. In this topology the conclusion holds with the right side of (RT1) replaced by \(e^{-X^\mu}\), for each fixed \(\mu>11/6\). This is a Gevrey-class result and does not require intersecting a smooth residual set with an analytic or Gevrey subspace.

The smooth assertion improves the stretched-exponential escape estimate of [TE](mixed_two_escape.md) to a threshold arbitrarily close to a polynomial, with a residual set allowed to depend on that threshold. In both assertions a finite subcollection of common one-step motions is sufficient. The tests use two rationally independent times only. The [stable rank ceiling ER](mixed_endpoint_rank.md) still applies to the original pair columns. Here the additional conclusion concerns the spatial behavior of the high spectral representatives in the candidate law.

**Corollary RT4.** Fix \(H\) as above with \(H(x)\log x=o(x^2)\). Among comparisons for which, on some set of positive lower density of the spectral indices, one has
\[
                  T_i(\lfloor a\lambda_i^2\rfloor)
                       \le C_a\lambda_i^{-H(\lambda_i)}
                             \quad\text{for every fixed }a>0,      \tag{RT3}
\]
the sharp worst-case dimension for smooth four-manifolds at rank two through five is **four**. It is enough to require this with \(U\phi_i\) in place of \(g U\phi_i\). The starting index and \(C_a\) may depend on \(a\). One example uses \(H(x)=\log\log(e^e+x)\) at large \(x\). This hypothesis allows estimates much weaker than an \(L^p\) bound with subquadratic logarithm in energy. The analogous sharp result on the class (RT2) uses \(C_a e^{-c_a\lambda_i^\eta}\) for any \(11/6<\eta<2\), with each \(c_a>0\).

These statements can use a scalar first band or a complete point-embedding band for the lower examples. For noncyclic targets the upper comparison has a full-space isometry extending the measured pair isometry. In applying a regularity condition there one may ask for such an extension. The lower examples do not have this freedom, since \(U\) is forced by the cyclic square.

## 2. A vector-polynomial estimate at the cubic boundary

This step improves the dependence on the dimension of the tested input. For \(K_t=e^{-tL}\), choose two independent times \(t_1,t_2\). The Gram and central multiplier equations through five give
\[
          P_{t_i}U=U K_{t_i},\qquad U^*M_g U=M_f .
\]
For the first equation one joins two propagated pairs with the first list reversed, and uses cyclicity of \(f^2\); the second follows by testing the middle multiplication. These equations are valid regardless of commutation of the hidden motions. Write \(E_D\) for the span of \(U^*e_x\) over \(x\in B_D(o)\), \(e_x={\bf1}_x/\sqrt{\pi_x}\). Then \(K_{t_i}E_D\subseteq E_{D+1}\).

Suppose \(V\) is an \(m\)-dimensional smooth-side input space with a chosen Euclidean norm \(|\cdot|_*\), and \(Y':V\to E_D\) is linear. There is no need to clear separate denominators on the individual rows. If
\[
                     m\binom{D+2}{2}>\dim E_{2D},                \tag{RT4}
\]
there is an exponential vector polynomial
\[
     p(\lambda)=\sum_{\substack{i,j\ge0\\ i+j\le D}}
               c_{ij}e^{-(it_1+jt_2)\lambda},\qquad c_{ij}\in V,
                \qquad \Pi_\lambda Y'p(\lambda)=0               \tag{RT5}
\]
at every smooth eigenvalue. Here \(i,j\) are ordinary integers and \(\Pi_\lambda\) is the corresponding projection. Indeed use the dependence of the indicated translates of a basis of \(Y'V\), including all \(m\) columns even if dependent. It is a nonzero coefficient relation in those formal columns. Independence of the times makes all rates distinct, so \(p\) is not the zero function.

Write \(J=\binom{D+2}{2}\). Outside at most \(J-1\) zeros of \(p\), the direction \(u(\lambda)=p(\lambda)/|p(\lambda)|_*\) has total spherical variation at most \(\pi(J-1)\) on the complementary intervals, **independently of \(m\)**. To prove it, test against a standard centered Gaussian vector of the chosen Euclidean space. Each scalar exponential polynomial has at most \(J-1\) real zeros unless identically zero, which has probability zero. For any ordered finite collection of arguments where \(p\ne0\), the expected number of successive sign changes equals the sum of the spherical angles divided by \(\pi\), by rotational invariance in each two-plane. The formula includes identical and antipodal vectors by continuity or direct inspection. Each sign change forces a zero between its two samples. Taking the supremum proves the variation bound, and any nonzero coordinate bounds the exceptional zeros. Euclidean chord variation is at most spherical variation.

For a spectral interval \(I\) missing these zeros, choose \(u_0\) equal to the first direction at an eigenvalue in \(I\). Then
\[
           \|\Pi_I Y'u_0\|_2
                        \le \|\Pi_I Y'\|_{\mathrm{op},*}
                                      \operatorname{Var}_I(u).    \tag{RT6}
\]
Indeed, subtract \(u(\lambda)\) on each spectral component of (RT5) and telescope the differences in increasing energy order. Each successive difference is acted on by a terminal subinterval projection of \(Y'\) in \(I\), whose operator norm is no larger than that on \(I\). The triangle inequality proves (RT6). This avoids the Hilbert–Schmidt loss from using only the maximum oscillation. Empty intervals will not arise in the application.

## 3. Escape from a family of well-conditioned output tests

Let \(V_X={\bf1}_{(0,X)}(L)L^2\). The companion [moving packet argument](focus_rank_metric_packets.md) supplies arbitrarily large \(X\), with \(X\) off the spectrum, and at least \(\lfloor X^{17/4}\rfloor\) disjoint energy intervals \(I\). On \(V_X\) it gives one Euclidean norm \(|\cdot|_*\ge\|\cdot\|_2\) and one number \(h_X>0\) with
\[
       h_X |v|_*
              \le\|\Pi_I M_f v\|_2\le C h_X |v|_*
                               \quad(v\in V_X) .                 \tag{RT7}
\]
For smooth metrics one may prescribe \(h_X>X^{-\omega(X)}\) for any preassigned nondecreasing \(\omega(X)\to\infty\). The constant ratio \(C\) can be taken fixed. In the Gevrey version \(h_X>e^{-X^{\mu'}}\) for any fixed \(\mu'>11/6\). These assertions are simultaneous over the indicated intervals at the same cutoff and metric.

For \(D=\lfloor aX^2\rfloor\) consider the tail map \(Z={\bf1}_{B_D(o)^c}M_g U|_{V_X}\) with the ordinary Hilbert norms. Let \(V\) be the span of its right singular vectors with singular values at most \(h_X/4\). On this subspace put \(Y'=U^*{\bf1}_{B_D(o)}M_g U|_V\). The error from \(M_f\) has operator norm at most \(h_X/4\) even with the norm \(|\cdot|_*\) on its domain. Hence each interval in (RT7) gives a lower and upper singular bound \(3h_X/4,(C+1)h_X\) on this restricted map in that norm. If (RT4) held, the \(O(D^2)\) zero and variation bounds would give an interval avoiding zeros with variation \(O(D^2/X^{17/4})=o(1)\). Equation (RT6) contradicts the lower bound. Thus
\[
            \dim V\le |B_{2D}(o)|/\binom{D+2}{2}
                                      \le C_1(1+D).              \tag{RT8}
\]
The upper estimate assumes cubic growth at the one center only.

Weyl counting gives \(\dim V_X\asymp X^2\). Choose \(a\) sufficiently small that the right side of (RT8) is at most \(\delta\dim V_X/2\). For any orthonormal basis of \(V_X\), at most \(\delta\dim V_X\) of its members have squared projection to \(V\) greater than \(1/2\), by the trace of the projection. For every other member the tail norm exceeds \(h_X/(4\sqrt2)\). Choose \(\omega=H/2\) or \(11/6<\mu'<\mu\) and absorb the fixed constant in (RT1). This proves RT subject to (RT7). It gives the singular-value assertion as well.

## 4. Sharpness and scope of the restriction

For (RT3) apply RT with the slower prescribed loss \(\omega_1(X)=\sqrt{H(\sqrt X)}\) in place of \(H\). For each large successful \(X\), indices below \(\sqrt X\) have negligible relative count. At indices between \(\sqrt X\) and \(X\), (RT3) and monotonicity of spatial tails give
\[
        T_i(\lfloor a X^2\rfloor)
          \le C_a X^{-H(\sqrt X)/2}
                              =o(X^{-\omega_1(X)}).
\]
Choose \(\delta\) smaller than the asserted positive lower density to obtain the contradiction. In the Gevrey version use a sufficiently small fixed fraction of \(X\) as the lower energy bound and choose \(11/6<\mu<\eta\). This proves necessity of four dimensions. The smooth and Gevrey residual sets need not coincide.

For sufficiency use [TE, Section 4](mixed_two_escape.md), the four-dimensional realization with
\[
                   \|U\phi_i\|_\infty
                       \le C\exp(C'(1+\lambda_i)^{3/2}).
\]
The same estimate applies to any orthonormal eigenbasis after a polynomial loss for a change of basis. The stationary upper gap of one motion gives \(\pi(B_D(o)^c)\le C_o e^{-cD}\) by lazification. Thus the model has \(T_i(\lfloor a\lambda_i^2\rfloor)\le C_a e^{-c_a\lambda_i^2}\) for every fixed \(a>0\). This suffices for the stated Gevrey class and for (RT3) under the assumed \(H(x)\log x=o(x^2)\). The escape claim (RT1) has no such upper restriction.

To make the strict weakening of the older amplitude condition explicit, a sufficient hypothesis for (RT3) with \(H(x)=\log\log(e^e+x)\) is
\[
        \int |U\phi_i|^2
           \exp\!\big((\log\log(e^e+|U\phi_i|))^2\big)\,d\pi
                     \le C \exp\!\big((2-\epsilon)^2(\log\lambda_i)^2\big)
                                                                    \tag{RT9}
\]
for high indices of positive lower density and some \(0<\epsilon<2\). Indeed on the indicated exterior event use the stationary mass bound for the part with \(|U\phi_i|\le e^{c a\lambda_i^2/4}\). Above this level the weight in (RT9) is at least \(\exp((2\log\lambda_i+O_a(1))^2)\), giving a squared tail of order at most \(e^{-c_\epsilon(\log\lambda_i)^2}\). Multiply by the fixed probe bound. Such a weight grows more slowly than every positive power of the amplitude. It need not give even one finite \(L^p\) norm for \(p>2\) as a condition on an individual vector. The old \(L^p\) hypothesis (T3) of TE itself implies (RT3) directly by Hölder and the exponential stationary tail. No assumption on whether all actual three-dimensional models obey (RT3) has been made.

The restriction is placed on the transported high columns of a realization, not on the given smooth probe's amplitude. Through five, the measured data determine the pair isometry at a cyclic square but do not provide a uniform pointwise bound on every one of its columns. Thus RT does not decide existence in three dimensions without a regularity condition.
