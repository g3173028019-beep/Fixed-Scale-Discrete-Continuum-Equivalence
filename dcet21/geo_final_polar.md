# Excluding nonconstant angular degrees in a polar orbit chart

## 1. Angular rationality and the test at infinity

In the [BR](rf_round.md) setting suppose the reflected orbit sphere has a mirror vertex \(x\) giving geodesic polar coordinates \(s,\psi\) on a nonempty punctured neighborhood. All that is required for the main argument is an open patch on which
\[
                g_B=ds^2+D(s,\psi)^{-1}d\psi^2 .
\]
Assume two independent torus-invariant functions \(u_1,u_2\) from the gradient algebra and their gradient products have finite trigonometric expansions in \(\psi\) with coefficients analytic in \(s\). Assume also the geodesic finite-Hankel identity of [RN](rf_null.md) for torus invariants. These hypotheses hold on generic polar patches if all unit geodesics from \(x\) have a common period. In fact along these meridians each specified invariant function is periodic and trigonometric. Its degree in the periodic variable is uniformly bounded: Fourier coefficients are analytic in \(\psi\), and the closed sets where every coefficient above an integer bound vanishes cover the angular circle. Baire and the analytic identity theorem give a uniform bound. Recovering the finitely many coefficients by Vandermonde inversion on the initial time jets shows each coefficient is a trigonometric polynomial in \(\psi\), since initial derivatives are homogeneous polynomials in the initial velocity. This does not yet require a global chart or any control of the azimuth transfer at the opposite vertex.

In particular \(D\) is rational in \(y=e^{i\psi}\) over the field of meromorphic functions of \(s\), by
\[
           D=\frac{\det(\Gamma(u_i,u_j))_{i,j=1,2}}
                      {(\partial_s u_1\partial_\psi u_2-
                         \partial_s u_2\partial_\psi u_1)^2}.
\]
Use a patch with nonzero denominator of this rational expression. Reality identifies the behavior at zero and infinity in \(y\).

**Theorem GP.** Under these hypotheses \(D\) has no pole at \(y=0,\infty\) over the meromorphic field. Thus if all finite nonzero angular poles are absent then \(D\) is independent of azimuth. In the global rotational situation of [GW3](geo_weight.md) this gives the full metric classification there.

**Proof.** Suppose a pole at infinity has order \(m>0\). Near a generic real value \(s_0\) we have
\[
                 D=y^m(d(s)+O(1/y)),\qquad d(s_0)\ne0.
\]
Some real invariant \(f\) must depend on \(\psi\) by independence, hence has \(f=y^n(f_n(s)+O(1/y))\) for \(n>0,\ f_n(s_0)\ne0\) after further choice of \(s_0\). On the principal patch let \(P,T\) be the momenta of \(s,\psi\). The Hamiltonian \((P^2+DT^2)/2\) gives
\[
       \dot s=P,\quad \dot P=-D_s T^2/2,\quad
       \dot y=i y D T,\quad \dot T=-i y D_y T^2/2 .
\]
Every derivative-Hankel minor of order exceeding the frequency count for \(f\) vanishes at every real initial state. The identities are rational in \(y\), polynomial in \(P,T\), and hence hold for all complex initial values away from the poles. For \(\epsilon>0\) set
\[
             y=\epsilon^{-1}Y,\qquad T=\epsilon^{m/2}U,\qquad
                              t=\epsilon^{m/2}\tau .
\]
The initial scaled variables are \(s=s_0,\ P=0,\ Y=1,\ U=1\). The scaled ODE converges with all derivatives near that point to
\[
          s'=P'=0,\qquad Y'=i d(s_0)Y^{m+1}U,\qquad
                   U'=-\tfrac12 i m d(s_0)Y^m U^2.
\]
Thus \(Y^{m/2}U=1\) and
\[
                   Y(\tau)=\big(1-i m d(s_0)\tau/2\big)^{-2/m}.
\]
All initial jets of \(\epsilon^n f\) converge to the corresponding jets of \(f_n(s_0)Y^n\), by recursive differentiation. Rescaling the value and affine time does not raise the Hankel rank. Hence the limiting analytic germ has finite derivative Hankel rank and must extend to an entire exponential polynomial, by the constant-coefficient recurrence argument of [BX §5](rf_box.md). The displayed negative power has a pole or a nonremovable branch singularity, a contradiction. Reality at real \(s\) gives the assertion at zero as well. \(\square\)



## 2. Fixed angular poles and the residual case

Under [ASP](audit_spherical.md) use \(z=\cos(\pi s/L)\), \(x=\cos^2\psi\), and suppose both vertices at meridian distance \(L\) are reached, in the polar setting of [FL](rf_final.md). The radial constraints proved there give trigonometric polynomial dependence of each invariant on \((s,\psi)\) with endpoint regularity and
\[
                              \mathbb C(z,\mathcal B)=\mathbb C(z,x)
\]
for the invariant algebra \(\mathcal B\). These facts include determination of the opposite azimuth. In particular \(D\), as the inverse angular metric read from the gradient pair, is rational in \(z,x\). In this section set \(L=\pi\) by scaling.

**Lemma GP2.** A finite nonzero angular pole independent of \(s\) is impossible. In particular if the reduced denominator of \(D\) is separable as \(R(z)S(x)\), the reflected metric is rotational.

To see this, the real interior mirrors \(\psi=0,\pi/2\) are excluded by smooth metric regularity if the polar map is a diffeomorphism on the entire punctured sphere. More generally any fixed angular divisor \(x=x_*\) is excluded by the initial expansion of the polar metric. On the real locus
\[
                           \lim_{s\to0}s^2D(s,\psi)=1 .
\]
For complex \(\psi_*\), the Jacobi angular length \(a(s,\psi)\) is a joint holomorphic function for small complex \(s\) and \(\psi\) in a connected strip of any prescribed finite width, reducing the radius of \(s\) according to that width. Indeed use the real analytic normal coordinates at the vertex. There the angular vector has coordinates \(s(-\sin\psi,\cos\psi)\). Its complex squared norm is \(s^2\) times a holomorphic function with constant value one at \(s=0\) in the bilinear metric. This follows for all \(\psi\) in a fixed-width strip by compactness modulo real period and shrinking the complex coordinate ball. Consequently \(s^2D\) extends holomorphically and is nonvanishing there. The rational expression, after cross multiplication, agrees on the complex strip by the identity theorem. No fixed finite \(\psi_*\) is a pole for any sufficiently small nonzero \(s\). Every fixed nonzero complex \(y=e^{i\psi}\) has such an angle, proving the lemma. For the last assertion of GP2 combine the exclusion with GP at zero and infinity.

The only possible additional angular poles move over \(s\). The finite moving-pole argument in the [spherical audit](audit_spherical.md) treats those via the intrinsic curvature obstruction. The field above adjoins \(z\). Thus a valuation-one contradiction on the invariant algebra alone cannot be inferred simply by using the meridian coefficient \(z\) as if it were known to have finite geodesic frequency. That step would require an extra argument.


## 3. The effective potential at angular infinity

There is a further restriction even if finite angular poles remain. In the two-vertex setting let \(D_\infty(s)\) be the coefficient at infinity of \(D(s,y)\) in the angular variable. GP shows that this limit exists over the meromorphic parameter field. The mirror reflections give \(D(s,y)=D(s,1/y)\) after choosing the azimuthal origin along a mirror. Thus the coefficients at zero and infinity agree. The radial and angular symmetries give a rational function of \(e^{is}\) for \(D_\infty\), with the meridian period normalized to \(2\pi\). It is real for real \(s\) wherever defined, even about \(s=0\), and need not be positive.

**Theorem GP3.** For some integer \(b\ge1\) and real constants \(c_1,c_2\ge0,\kappa\), the limiting angular coefficient has form
\[
              D_\infty=\kappa+c_1\csc^2(bs/2)+c_2\sec^2(bs/2).    \tag{GP3}
\]
For every pole \(s_*\) with principal term \(d/(s-s_*)^2\) and every real invariant polynomial with positive angular degree \(n\) and angular leading coefficient \(f_n(s)\) one has
\[
         n\sqrt d\in\mathbb Z_{>0},\qquad
         \operatorname{ord}_{s_*} f_n\ge n\sqrt d,\qquad
         \operatorname{ord}_{s_*} f_n\equiv n\sqrt d\pmod2 .       \tag{GP4}
\]
At each such pole every \(f_n^2\) is even about the pole. Hence the existence of a leading coefficient vanishing only at the two vertices would already restrict the pole set to those two points modulo \(2\pi\). The result is a constraint on \(D_\infty\), and is not a proof of absence of the moving poles of \(D\).

**Proof.** Let \(f\) be any such invariant with positive angular degree \(n\). It exists by the independent gradients and is even under \(\psi\mapsto-\psi\). Its leading terms at both angular ends are \(f_n(s)y^{\pm n}\) with the same real coefficient. This coefficient is a nonconstant trigonometric polynomial since it vanishes at the polar vertex and is nonzero somewhere. In the equations of GP replace \(y\) by \(\epsilon^{-1}Y\), with \(P,T,t\) unscaled. In a neighborhood of a generic initial \(s\) and \(Y=1\) these equations converge with all derivatives to those of
\[
            2H_\infty=P^2+D_\infty(s)T^2,\qquad
               \dot Y=iY D_\infty(s)T,\qquad \dot T=0.
\]
The scaled observable \(\epsilon^n f\) limits to \(f_n(s)Y^n\). The opposite scaling \(y=\epsilon Y\) gives \(f_n(s)Y^{-n}\) for the same limiting equations by the reflection. Thus for all regular complex initial data both limiting signals have finite derivative Hankel rank with the old uniform bound. Each is an entire exponential polynomial in its affine time, by [BX §5](rf_box.md). Their product \(f_n(s(t))^2\) also has finite derivative Hankel rank, with a uniform squared bound by tensoring two constant-coefficient systems.

For fixed \(T=1\), the meridian equation is \(\dot s^2=E-D_\infty(s)\). At any finite complex pole of order \(m>0\) with local variable \(x=s-s_*\), the integrated relation gives \(t=x^{(m+2)/2}\) times an analytic unit after a choice of branches. Its local monodromy around this time has leading multiplier \(e^{4\pi i/(m+2)}\ne1\). Since \(f_n(s(t))^2\) is entire, this monodromy preserves \(f_n^2\) as an analytic germ. The possible symmetry germs fixing the pole are finite by taking a local root of the first nonconstant Taylor term of \(f_n^2\). Thus the monodromy germ stays fixed when \(E\) varies over a small disk. The differential equation then implies that germ \(\zeta\) satisfies
\[
             (\zeta')^2(E-D_\infty(s))=E-D_\infty(\zeta(s)).
\]
The dependence on \(E\) forces \((\zeta')^2=1\), so \(m=2\), the germ is reflection about \(s_*\), and \(D_\infty\) and \(f_n^2\) are even about the pole. The product \(f_n^2\) is also even at the vertex by the half-turn symmetry there. It has no nonreal period since it is a nonconstant finite trigonometric polynomial. Composing reflections therefore makes every pole real. These monodromy arguments apply near a pole by taking any nearby regular initial value and its local inverse branch, exactly as in [RN §6](rf_null.md).

At a double pole write \(D_\infty=d/x^2+O(1)\). Then \(d\ne0\) and \(dt/dx=x/\sqrt{-d}+O(x^3)\). Along this branch \(d\log Y/dx=i d/(\sqrt{-d}\,x)+O(x)\). The two lifted signals have leading exponents in \(x\) equal to \(\operatorname{ord}_{s_*}f_n\pm n\sqrt d\). Since \(t\) has order two and both signals must be entire in \(t\), these exponents must be nonnegative even integers. This proves (GP4), including positivity of \(d\).

There are no poles of \(D_\infty\) at either end of the meridian cylinder \(e^{is}=0,\infty\). Otherwise by evenness take a highest degree \(m>0\) at infinity, put \(s=-i\log(1/\epsilon)+u\) and \(T=\epsilon^{m/2}\), and keep time fixed. The limiting equation is
\[
                  u''=-\tfrac12 i m d_0 e^{imu},
                         \qquad d_0\ne0 .
\]
Its solution \(u=2i\log(1+\lambda t)/m\) with \(\lambda^2=m^2d_0/4\) makes the scaled leading term of \(f_n(s)^2\) a nonzero constant times \((1+\lambda t)^{-2a/m}\), where \(a>0\) is its highest meridian degree. This contradicts the entire-germ consequence of the limiting Hankel tests.

To finish, the common period group of \(D_\infty\) and all \(f_n^2\) contains \(2\pi\mathbb Z\) and is discrete because one \(f_n^2\) is nonconstant. Write its generator as \(2\pi/b\). All pole centers lie in the two classes \(0,\pi/b\) modulo this period, since their doubled values are periods. Thus (GP3) follows by subtracting the matching principal parts at the two pole classes. The remainder is rational in \(e^{is}\) with no poles and hence constant. \(\square\)
