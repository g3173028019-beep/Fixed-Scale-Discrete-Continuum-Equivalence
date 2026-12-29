# A compact arclength surface and a genus-two scalar example

28 December 2026. The spectral isolation argument in [MP](general_metric_period.md) can be made directly on the two germs in the relation \(tu=w\), as in [the metric review, Section 4](review_metric.md). This removes the behavior at infinity from the last step. It allows a holomorphic arclength differential with zeros on a compact curve of any genus. The resulting exponential obstruction holds also for a product with any further observed factors by restriction.

## 1. A criterion on the arclength differential

Use the scalar assumptions (MS1) of [MS](general_metric_scalar.md), with \(t=f\), speed \(a(t)\), energy \(\lambda>0\), and smooth positive speed in the open interval. Suppose \(a\) extends real analytically to the two physical endpoints with simple zeros there. Suppose an ordinary physical subarc lifts to a compact connected Riemann surface \(C\) with nonconstant meromorphic \(t\) and a nonzero **holomorphic** differential \(\omega\) such that on that arc \(a(t)=(dt/\omega)^2\) as analytic germs. Allow zeros of \(\omega\). Real analyticity of the speed along the entire physical interior is assumed. One may pass to a finite cover first to define the differential.

**Theorem GP.** Under these hypotheses the common heat domain
\[
          \mathcal D_1(T)=\{u\in e^{-TL}\mathcal H:tu\in e^{-TL}\mathcal H\}
\]
lies in a fixed finite sum of reached spectral spaces for every sufficiently large \(T\). At each prescribed single step \(\tau>0\), the scalar positive-gap words of all lengths require exponential support-ball growth from every site. In particular no finite-dimensional separated bounded-jump placement exists.

**Proof.** By MS Section 2, the scalar equation on the arc is \(-a v_{tt}+\lambda t v_t=\nu v\) at energy \(\nu\). By [MP Section 2](general_metric_period.md), simple endpoint zeros give \(O(\sqrt{1+E})\) reached levels through energy \(E\), even counting multiplicities. That proof uses only the real endpoint signs, simple zeros and the comparability of the speed and density to their Jacobi counterparts. It requires no polynomial formula in the interior.

In a local complex arclength \(z=\int\omega\) the continued equation is
\[
       -v''+Bv'=\nu v,\qquad B=(\lambda t+t'')/t'.
\]
The derivative here is in arclength. Away from the finite set of zeros of \(\omega\), zeros of \(dt/\omega\) and poles of \(t\), it has ordinary analytic coefficients. A compact surface with holomorphic differential is a translation surface in these coordinates. On overlaps the additive constants are the only changes. There is a cylinder of closed straight geodesics in a direction not parallel to the real axis, by the density of periodic directions in [Masur's theorem as stated in Vorobets, Theorem 1.1(b)](https://people.tamu.edu/~yvorobets/Research/period1.pdf#page=2). In the nonsingular torus case it follows directly from its period lattice. A regular closed straight geodesic has parallel neighbors in a thin open cylinder by translating finitely many successive regular charts around it. Within that cylinder we can avoid every additional forbidden point by a small parallel displacement. Connect the physical arc to the resulting loop in the complement of the finite exceptional set, and return by the inverse path. Its arclength lift on the closed straight part is a segment of displacement \(\Omega\) with \(\operatorname{Im}\Omega>0\), after orienting it.

The coefficient \(B\) and its derivatives return after this circuit. The gauge \(v=\exp(\frac12\int B)\,w\) gives the same bounded potential \(B^2/4-B'/2\) on the straight segment as in MP. Consequently the monodromy is a scalar times a determinant-one matrix whose trace \(d_\nu\) has modulus tending to infinity and strictly increasing for sufficiently large \(\nu\). Indeed for \(\nu=k^2\) use the free rotation and variation of constants on the segment to obtain
\[
       e^{ik\Omega} d_{k^2}=1+O(1/|k|)
\]
uniformly for large positive real part with \(|\operatorname{Im}k|\le1\). Cauchy's estimate gives logarithmic modulus derivative \(\operatorname{Im}\Omega+O(1/k)\) along large positive real \(k\). The connecting path acts by conjugation. The scalar is independent of energy and \(t\) is single valued on \(C\).

Apply the two-germ argument of [the metric review, Section 4](review_metric.md). In detail, expand \(u,tu\) as sums of eigencomponents \(e^{-T\nu_j}v_j,e^{-T\nu_j}w_j\) of their respective preimages. Continuing either sign of each finite number of circuits and using the two-dimensional characteristic identity gives
\[
             \sum_j e^{-T\nu_j} P(d_{\nu_j})(t v_j-w_j)=0
\]
for every polynomial \(P\) on the initial ordinary arc. The two continuations are performed separately before subtraction. The sums for each fixed test are normal since a fixed path costs at most a polynomial times \(e^{C\sqrt{1+\nu}}\) on the initial eigenfunctions. Isolate a fixed sufficiently high \(j\) by interpolating one at \(d_{\nu_j}\) and zero at the other first \(m\) traces, using the product of the linear factors divided by their values at \(d_{\nu_j}\). For \(n>m\) its value at \(d_{\nu_n}\) has modulus at most
\[
          e^{C m\sqrt{1+\nu_n}+C_jm}
                 \le e^{C'(1+\nu_n)+C_j'\sqrt{1+\nu_n}}
\]
by trace growth, isolation of the prescribed trace and the scalar counting estimate. For one \(T>C'\), independent of \(j\), and all larger \(T\), the omitted tail tends to zero by Cauchy–Schwarz. Thus \(t v_j=w_j\) for each large \(j\). The two eigen-equations imply \(2a v_j'=\lambda t v_j\) there. This fixed first-order equation admits at most one independent solution on the arc, and so at most one distinct energy with a nonzero solution. This proves the finite-dimensional conclusion. The growth assertion now follows from [HA](lead_analytic.md) with \(s=1\) at a single multiple \(T=m\tau\) sufficiently large. Each step of \(P^m\) travels at most \(m\) edges in the original support. \(\square\)

## 2. A speed not covered by the low-order complex branch tests

Let
\[
     P(x)=\prod_{i=1}^6 (x-i),\qquad
          C:\ y^2=P(x),\qquad \omega=dx/y .
\]
Use the compact double covering of the \(x\)-sphere with the six simple branch points filled and two points at infinity. The surface is connected, of genus two by the two-sheeted Euler characteristic calculation. At a branch point a square-root parameter cancels the apparent singularity of \(\omega\). At either point at infinity it has a simple zero in the parameter \(1/x\). On \(2<x<3\) we have \(P(x)>0\). In real arclength let \(dx/ds=\sqrt{P(x)}\) with \(x(0)=2\), and put \(S=\int_2^3 dx/\sqrt{P(x)}\). The function \(x(s)\) extends analytically and evenly across the two ends by \(x''=P'(x)/2\) and the simple endpoint zeros. The first derivative vanishes only at the ends in this closed interval.

Choose any integer \(m\ge4\), put \(F=x^m\), \(F_-=2^m\), \(F_+=3^m\), and define
\[
  A(F)=m^2 x^{2m-2}P(x),\qquad
  \lambda=\frac{A'(F_-)-A'(F_+)}{2(F_+-F_-)},\qquad
  c=F_-+\frac{A'(F_-)}{2\lambda}.
\]
Use the positive real branch of \(F^{1/m}\) to define \(A\) on the real interval. Here \(A'(F_-)>0>A'(F_+)\), so \(\lambda>0\) and \(F_-<c<F_+\). The coordinate \(t=F-c\) has speed \(a(t)=A(t+c)\). At both endpoints \(\lambda t+t''=0\), since \(t''=A'(F)/2\). Define the density by
\[
                      j'/j=-(\lambda t+t'')/t'.
\]
At each end the numerator is even with zero constant term and the denominator has a simple odd zero. Their ratio is analytic and odd there. Integration gives a positive analytic density even about each end, unique up to its positive normalization. The weighted Neumann operator has \(t\) as an eigenfunction of energy \(\lambda\). In fact it is a first mode by strict interior monotonicity and its one zero. The reflected density gives an ordinary smooth realization on the warped two-torus, as in [GS Section 7](general_slices_product.md). Higher-dimensional presentations can be obtained by adjoining small unobserved factors. A point correspondence with any chain is unnecessary.

The speed as a meromorphic function on \(C\) is \((dt/\omega)^2\), so GP applies. For this explicit family the nonreal cylinder may alternatively be seen from the adjacent interval \(3<x<4\) where \(P<0\). Following both sheets over it gives a periodic vertical trajectory for \(\omega\), regular at the endpoints as points of the translation surface. A small parallel displacement avoids the coefficient singularities.

To see the distinction from [MS](general_metric_scalar.md), away from \(x=0,\infty\) the coordinate \(F=x^m\) is unramified in the \(x\)-plane, and \(A(F)\) is locally holomorphic with at most ordinary simple zeros on each branch. At \(x=0\), \(F\) has order \(e=m\) and \(a\) has order \(w=2m-2\ge e\). At infinity the inverted coordinate \(1/t\) has order \(e=m\), and \((1/t)^4 a\) has order \(w=2m-4\ge e\). There are no other exceptional places for this description. Thus neither small-order branch nor the nonintegral correction at nonzero leading value in MS gives this obstruction. The metric has an algebraic speed on a higher-genus arclength surface.
