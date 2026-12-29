# Exponential ranks in fixed real-analytic metric spaces

## 1. Main theorem

Let \(M\subset\mathbb R^N\) be a closed connected embedded real-analytic manifold of dimension \(d\ge2\), and fix any real-analytic Riemannian metric \(g_*\) on it. Write \(H_g=-\Delta_g\ge0\) and use probability volume. The isometric embedding of a particular metric plays no role. The ambient real-analytic coordinates serve to specify a topology.

The complexification \(X\) near \(M\) and its tubes
\[
  \Omega_\rho=\{z\in X:|\operatorname{Im}z|<\rho\}
\]
are described below, always taking the small neighborhood of \(M\). Fix an integer \(p\ge3\) and \(0<\alpha<1\). Take the closure in \(C^{p,\alpha}(\overline\Omega_\rho)\) of symmetric covariant tensors holomorphic on a neighborhood of the closed tube, real on \(M\). This is a real Banach space of tensors holomorphic on the open tube. Use any finite collection of coordinate norms from fixed larger charts. In this space take a sufficiently small open ball about \(g_*\), so all restrictions are positive metrics.

**Theorem AX.** For every sufficiently small fixed \(\rho>0\), on a residual subset of that ball the spectrum is simple, the positive eigenvalues are linearly independent over \(\mathbb Q\), and every finite tuple linearly independent modulo constants in
\[
    \mathcal U_g=\bigcup_{s>C\rho}\operatorname{ran} e^{-s\sqrt{H_g}}
\]
is algebraically independent over \(\mathbb R\). The constant \(C\) may be chosen uniformly for small tubes and sufficiently small balls about the fixed metric. In particular the tuple assertion holds simultaneously for every positive heat range and for all the ranges of \(e^{-tH_g^\beta}\), \(\beta>1/2,\ t>0\). The isometry group of a metric in the residual set is trivial.

The ranges and linear independence in AX are over the reals. Complexification is used inside the proof. For \(b\ge2\) letters consisting of \(1\) and \(b-1\) real eigenfunctions from distinct positive eigenlines, every stationary reversible countably atomic realization of all strictly positive-gap words with bounded real probes, a common unit and positive atomic masses has at least
\[
                  (b^k+b)/2
\]
destinations in exactly \(k\) steps from each site, for every \(k\ge1\). The bound is \(b^k\) at a nonconstant row. These assertions use just one fixed step \(\tau>0\), with all delays positive integer multiples of it. No positively separated placement in any finite Euclidean dimension can have bounded jumps. They apply, in particular, on any such analytic four-manifold and for each nontrivial complete band. The [explicit torus construction](analytic_torus.md) proves the one-probe obstruction without the analytic continuation argument or a residual qualifier.

The topology in AX is important. Residual statements in the smooth topology alone give no such result on analytic metrics. The union over *all* \(s>0\) also cannot replace the indicated range. Every analytic eigenfunction square is in some positive Poisson range by the local Cauchy estimate of [AT, Section 5](analytic_torus.md), using finitely many charts. The threshold \(C\rho\) here is sufficient, with no claim of optimality.

The proof has three ingredients. First, transport eigenfunctions along complex sections, uniformly up to the prescribed tube boundary. Second, insert a sparse series of real-analytic waves tangent to the density divergence constraint. They detect every polynomial identity at that boundary. Third, pass from dense examples to simultaneous spectral conclusions.

## 2. Sections in a fixed complex tube

Use the Euclidean orthogonal tubular projection \(\pi\) onto \(M\). It is real analytic near \(M\) by the implicit function theorem applied to the normal bundle map. Extend it holomorphically to a complex neighborhood, by the convergent coordinate expansions and uniqueness on overlaps. Its fixed locus near \(M\) is a complex submanifold \(X\) of complex dimension \(d\). Indeed \(\pi^2=\pi\) by continuation and the rank on the image is locally constant, by the projection identity for its differential there. Equivalently, one can complexify the analytic graph charts of \(M\). The map
\[
        (x,w)\longmapsto\pi(x+i w),\qquad w\in T_xM,
\]
is a real diffeomorphism on a sufficiently small tangent disc bundle onto a neighborhood of \(M\) in \(X\). Its derivative at the zero section is the complexification identification, and compactness and local injectivity give uniform injectivity near that section. For a unit tangent vector \(Y\),
\[
   |\operatorname{Im}\pi(x+i sY)|^2=s^2(1+O(s^2)).
\]
The expansion is uniform with smooth dependence on \(x,Y\). Thus there is a smooth signed radial inverse \(s=s(x,Y,t)\) for small real \(t\), with \(s=t+O(t^3)\). It is obtained by inverting \(s\) times the positive square root of the parenthesis. Small tubes have compact closure, smooth boundary and the indicated radial description. The function
\[
                 r(z)=|\operatorname{Im}z|^2
\]
has strictly positive Levi form on \(X\), since in the ambient space its complex Hessian is \(I/2\).

Choose finitely many local analytic orthonormal frames for the induced real metric and smaller patches covering \(M\). In each larger patch let \(Y(x)\) have constant unit components in the frame, with direction varying on a unit sphere. Choose a smooth cutoff \(\chi\) supported there and equal to one on a neighborhood of the smaller patch. Consider the sections
\[
       F_t(x)=\pi\big(x+i\,s(x,Y(x),t\chi(x))Y(x)\big),
                  \qquad 0\le t\le\rho ,
\]
extended by the identity off the patch. Their images lie in the closed tube of radius \(t\). They are uniformly close to the inclusion in every fixed differentiability norm as \(\rho\) decreases. The differential \(dF_t:T_xM\otimes\mathbb C\to T_{F_t(x)}X\) is complex-linearly invertible. On a smaller patch, varying the direction and \(t>0\) parametrizes the whole punctured radial neighborhood above it. All estimates below are uniform over these sections. The smooth cutoffs occur only in the choice of the sections, never in the holomorphic perturbation of the metric.

## 3. An eigenfunction continuation estimate

Let \(b_0\) be the induced metric. Denote by
\[
           w=\frac{dV_g}{dV_{b_0}},\qquad D=w g^{-1}
\]
the relative volume and relative contravariant density. On the tube use the holomorphic branch of the determinant square root continued from the real locus. For now assume \(g\) belongs to the specified small ball and that \(D,w,\operatorname{div}_{b_0}D\) have finite \(C^{p,\alpha}\) norm through the boundary. The last condition is extra and will be ensured for the dense examples. The holomorphic Laplacian in local coordinates has its second and first order coefficients in \(C^{p,\alpha}\), by
\[
      H u=-w^{-1}\operatorname{div}_{b_0}(D\,du).
\]

**Lemma AX1.** Every normalized eigenfunction with eigenvalue \(\lambda\) extends holomorphically to \(\Omega_\rho\). Its restrictions to the sections \(F_t\), \(t<\rho\), satisfy
\[
  \|\phi\circ F_t\|_{C^{p+2,\alpha}(M)}
      \le C_g(1+\lambda)^A\exp(Ct\sqrt{1+\lambda}) .               \tag{AX1}
\]
The constant in the exponential needs only the uniform low-order bounds on the ball, independently of the extra norm of \(\operatorname{div}_{b_0}D\). The same estimate on smaller patches gives uniform bounds on all holomorphic derivatives through order \(p+2\). Derivatives through order \(p+1\) have continuous boundary values. In consequence every \(u\in\mathcal U_g\), together with each fixed power \(H^l u\), has these regularity properties, with finite bounds depending on \(u,l\).

**Proof.** The following argument supplies the continuation estimate without assuming any common radius of extension for the eigenfunctions. For \(t<\rho\), let \(L_t\) be the holomorphic differential expression \(H\) pulled to \(M\) along \(F_t\). A holomorphic coordinate derivative is replaced by the corresponding complex vector field using \((dF_t)^{-1}\). All coefficients on the sections are smooth for \(t<\rho\). The complex operators are uniformly small perturbations of \(H_{g_*}\) as maps \(H^2\to L^2\) for sufficiently small ball and \(\rho\). Their principal coefficients are close also in \(C^{0,\alpha}\). This follows from the \(C^{p,\alpha}\) metric bounds and the uniform bounds on the sections. In particular \(L_t+1\) is invertible by the Neumann series, \(L_t\) has compact resolvent, and
\[
  \|v\|_{H^2}\le C(\|L_tv\|_2+\|v\|_2).
\]
All section norms use a fixed background real metric.

Put \(V_t=(dF_t)^{-1}\partial_t F_t\), a complex vector field acting by differentiation. The pullback satisfies
\[
                  \partial_t L_t=[V_t,L_t].                     \tag{AX2}
\]
Indeed \(\partial_t-V_t\) annihilates the pulled-back holomorphic coefficients and commutes with the pulled-back coordinate derivatives. The latter commutator is a vector field annihilating all the coordinate functions \(F_t^j\), hence is zero. The same identities apply to any smooth section parameter.

Here are details justifying transport despite the first-order field being unbounded on \(L^2\). Near any fixed \(t_0<\rho\), take a contour in the resolvent isolating a finite spectral cluster. Its Riesz projection \(P_t\) varies smoothly. On smooth functions the resolvent identity and (AX2) give \(P_t'=[V_t,P_t]\). The calculation is valid on every smooth input by elliptic regularity, and the projection and its adjoint have smooth finite-rank ranges. The equation
\[
                    v_t'=V_tP_t v_t
\]
is locally an ordinary linear equation with bounded finite-rank coefficients on \(L^2\), smooth into every fixed Sobolev space. If \(P_{t_0}v_{t_0}=v_{t_0}\), then \((I-P_t)v_t\) has derivative \(-P_t'(I-P_t)v_t\), so stays zero. By (AX2), \(L_tv_t\) obeys the same transported equation. The transport conjugates the restrictions of \(L_t\) to the cluster, proving local constancy of the eigenvalues and their multiplicities inside the contour. A contour initially avoiding the spectrum stays free of spectrum on the interval. In fact contact is closed by resolvent openness and compactness of the contour, and open by the preceding local argument around any eigenvalue at contact. Thus a contour isolating a given eigenvalue at zero works along every compact subinterval of \(0\le t<\rho\). The transport of an eigenfunction is a smooth eigenvector \(v_t\) satisfying \(\partial_t v_t=V_t v_t\).

For completeness this construction gives an actual holomorphic continuation. For any smooth parameter \(a\) varying the direction of the section, define \(V_a=(dF_t)^{-1}\partial_a F_t\). The operators \(\partial_t-V_t\) and \(\partial_a-V_a\) commute, as their commutator is tangential to \(M\) and annihilates every \(F_t^j\). The defect \((\partial_a-V_a)v_t\) is an eigenvector at the same eigenvalue by (AX2) in parameter \(a\), and satisfies the same transport with zero initial data. Hence \(\partial_a v_t=V_a v_t\). Dependence on these parameters is smooth by the local Riesz projections and ordinary linear equations. In the radial charts of Section 2 the differential of \(v_t(x)\) is consequently the complex-linear covector
\[
                       d_x v_t\,(d_xF_t)^{-1}
\]
applied to the full differential of \(F_t(x)\) in the \(x,t,a\) variables. This proves holomorphy away from the real locus. At \(t=0\) the value tends to \(\phi(x)\) and this covector tends uniformly in direction to the complexification of \(d\phi(x)\). The radial expansion \(v_t(x)=\phi(x)+it\,d\phi_x(Y)+O(t^2)\) on the smaller patches also gives differentiability there. The extensions agree on overlaps by uniqueness on the totally real slice, then by continuation along the radial fibers. They thus define a holomorphic function on the whole tube. Its pullback along any full section equals the transported solution, by the same eigenvalue equation, chain rule and uniqueness.

The uniform \(H^2\) estimate and interpolation give
\[
              \|\partial_t v_t\|_2\le C\sqrt{1+\lambda}\|v_t\|_2.
\]
Integration proves the exponential \(L^2\) bound. The fixed real elliptic Schauder estimate gives
\[
   \|v\|_{C^{p+2,\alpha}}
          \le C_g\big(\|L_t v\|_{C^{p,\alpha}}+\|v\|_2\big).
\]
To see uniformity, compare with \(H_{g_*}\) in that estimate. The terms involving \(p+2\) derivatives of \(v\) have small \(C^{0,\alpha}\) coefficient and are absorbed. Terms involving at most \(p+1\) derivatives are bounded by \(C_g\|v\|_{C^{p+1,\alpha}}\) using the stated bounds on \(D,w,\operatorname{div}_{b_0}D\) and the section derivatives. Absorb by interpolation with \(L^2\). Applying the estimate to \(L_t v_t=\lambda v_t\) and interpolating the \(C^{p,\alpha}\) norm against \(L^2\) costs at most a polynomial in \(1+\lambda\). This proves (AX1). Inverting \(dF_t\) repeatedly gives the derivative assertions. Uniform bounds on one further derivative give continuity through the smooth boundary. Cauchy–Schwarz with polynomial eigenvalue counting now proves the claim on \(\mathcal U_g\), including all fixed powers of \(H\). \(\square\)

## 4. Dense metrics with singular derivatives at the complex boundary

Start from any metric \(g_0\) holomorphic on a neighborhood of the closed tube and lying in the small ball. Such choices are dense by definition. At a boundary point \(z\), set \(v=\operatorname{Im}z/\rho\) and
\[
                  \phi_v(\zeta)=v\cdot\zeta .
\]
Then \(\operatorname{Im}\phi_v(z)=\rho\), \(|\operatorname{Im}\phi_v|\le\rho\) throughout the tube, and \(d\phi_v\) is nonzero at \(z\) since \(\partial r(z)=-i\rho\,d\phi_v(z)\).

For \(d\ge3\) we use symmetric contravariant tensors \(A\), holomorphic past the tube and real on \(M\), with \(A\,d\phi_v=0\) everywhere. They can be chosen with uniform bounds through every fixed derivative order so their values at \(z\) span \(\operatorname{Sym}^2(\ker d\phi_v(z))\) over \(\mathbb C\). Indeed the fields \(E_l=d\pi(e_l)\) along \(X\) from the ambient coordinate vectors span its complex tangent space. Use the symmetric products of pairs of fields
\[
                d\phi_v(E_l)E_m-d\phi_v(E_m)E_l .
\]
At least one \(d\phi_v(E_l)\) is nonzero at \(z\), giving the span assertion.

Take a countable dense set of boundary points. Enumerate the points and their finitely many indicated tensors with every pair repeated infinitely often. Write \(v_j,A_j,\phi_j\) for the choices at index \(j\). When \(d=2\) only the points and phases are used. Fix \(\alpha<\beta<1\), \(N_j=2^{2^j}\), and
\[
                 a_j=\epsilon N_j^{-p-\beta} e^{-\rho N_j}.
\]
For \(d\ge3\) prescribe the metric by
\[
 D=D_0+\sum_j a_j A_j\cos(N_j\phi_j),\qquad
 w=\det(D b_0)^{1/(d-2)},\qquad g^{-1}=D/w .                     \tag{AX3}
\]
Here \(D_0=(dV_{g_0}/dV_{b_0})g_0^{-1}\). For \(d=2\) use instead
\[
  w=w_0+\sum_j a_j\cos(N_j\phi_j),\qquad
  h=w_0^{-1}g_0,\qquad g=w h,\qquad w_0=dV_{g_0}/dV_{b_0}.      \tag{AX4}
\]
Then \(D=h^{-1}\) is unchanged and \(H_g=w^{-1} H_h\). In both cases \(D,w,\operatorname{div}_{b_0}D\) have the regularity needed in AX1. In (AX3), differentiating the oscillation in the divergence gives zero by transversality. A term and its required amplitude derivatives have \(C^{p,\alpha}\) norm at most \(C\epsilon N_j^{\alpha-\beta}\), by interpolation of the integer derivative estimates. The sums converge in that norm. Inverses and determinant powers are evaluated near their background values by analytic composition. All the metrics lie in the given closure by partial sums and can be taken arbitrarily close to \(g_0\).

We record the derivative test used below. Fix one repeated boundary choice \(z,v,A\) and a section through \(z=F_\rho(x)\) on a smaller patch. Along the corresponding subsequence evaluate at
\[
           z_j=F_{\rho-1/N_j}(x).
\]
Take a real coordinate derivative \(\partial\) on the section with \(\partial(\phi_v\circ F_\rho)(x)\ne0\), which exists by invertibility of its complexified differential. In the derivative \(\partial^{p+1}\) of the perturbation pulled to that section, the current term contributes
\[
 c_j A(z_j)+O(1),\qquad
 c_j=\frac{a_j}{2}(-iN_j)^{p+1}
             e^{-iN_j\phi_v(z_j)}
             \big(\partial(\phi_v\circ F_{\rho-1/N_j})(x)\big)^{p+1}.
                                                                    \tag{AX5}
\]
Use \(A=1\) for (AX4). Here \(|c_j|\asymp \epsilon N_j^{1-\beta}\) because \(0\le\rho-\operatorname{Im}\phi_v(z_j)=O(1/N_j)\). The opposite exponential decays. Derivatives on the phase beyond its first derivative, or on an amplitude, lose a power of \(N_j\). The earlier terms cost \(O(1+\epsilon\sum_{l<j} N_l^{1-\beta})=o(|c_j|)\). Later ones cost at most \(C\epsilon\sum_{l>j}N_l^{1-\beta}e^{-N_l/N_j}=o(|c_j|)\) since \(|\operatorname{Im}z_j|=\rho-1/N_j\). Thus (AX5) is the entire derivative up to \(o(|c_j|)\). Every derivative through order \(p\) stays bounded. The argument is in fixed holomorphic coordinates near \(z\), with coefficients composed with the real section. No differentiability of the infinite series at order \(p+1\) on the boundary is assumed.

## 5. Polynomial identities on the dense family

Let \(u\) be any finite tuple in \(\mathcal U_g\), and let \(P\) be a real polynomial with \(P(u)=0\). Set
\[
       S=\sum_{i,l}P_{il}(u)\,du_i\odot du_l,\quad
       R=\sum_i P_i(u)H_g u_i,\quad G=g^{-1}.
\]
Every identity extends holomorphically from \(M\) to the tube by AX1 and uniqueness. In particular \(G:S=R\) by the chain rule. Along the sections \(S\) has uniformly bounded derivatives through order \(p+1\), and \(R\) through \(p+2\).

**Dimensions \(d\ge3\).** Differentiate the chain rule \(p+1\) times on the section in (AX5). All terms are bounded except possibly the highest derivative on the metric. Its only contribution of order \(c_j\) comes from the differential of \(D\mapsto D/w\) in its matrix argument. Divide by \(c_j\) and pass to \(z\). The result is
\[
     A:T=0,\qquad T=S-\frac{D:S}{d-2}D^{-1}.
\]
The factors of \(w^{-1}\) were removed and \(b_0\) is smooth past the boundary. Taking all the chosen directions, then using continuity on the boundary, gives
\[
                   T|_{\ker\partial r\times\ker\partial r}=0
                              \qquad\text{on }\partial\Omega_\rho .
\]
We spell out why this forces the full tensor to vanish. The components of \(T\) are holomorphic inside and \(C^1\) to the boundary. In holomorphic coordinates their derivatives in any tangential \((0,1)\) direction are zero. Choose a smooth nonzero tangential \((1,0)\) field \(W\) locally and a field \(B\) with \(\partial r(B)=1\). Differentiating \(\partial r(W)=0\) in direction \(\bar W\) gives
\[
             \partial r(\bar W W)=-\partial\bar\partial r(W,\bar W)
                                  \ne0,
\]
where \(\bar W W\) means componentwise differentiation. Differentiating \(T(W,W)=0\) then gives \(T(B,W)=0\) because the tangential part of \(\bar W W\) pairs to zero with \(W\). This holds for every such \(W\). Differentiating \(T(B,W)=0\) gives \(T(B,B)=0\), since the term \(T(\bar W B,W)\) vanishes. There are nonzero tangential directions as \(d\ge2\). Thus \(T=0\) everywhere on the boundary. Evaluating \(T\) on pairs of the holomorphic fields \(E_l\) from Section 4 gives scalar holomorphic functions with zero boundary data. The maximum modulus principle and spanning give \(T=0\) throughout. Taking its \(D\)-trace now yields \(S=0\). In particular \(R=0\).

For a single product \(u_1u_2\in\mathcal U_g\) the polynomial with that product as a further input gives \(du_1\odot du_2=0\), so one factor is constant. This part uses no generic simplicity.

**Surfaces.** Here \(h^{-1}:S=wR\). Taking \(p+1\) derivatives as in (AX5) gives \(R=0\) on the boundary and hence throughout, so the gradient contraction also vanishes. This is enough to establish algebraic independence once the spectrum is rationally independent. To obtain a one-probe result for the dense family without that hypothesis, we show in addition that
\[
 \sum_i h^{-1}(dv_i,du_i)=0\quad\Longrightarrow\quad
         Q=\sum_i ((H_g v_i)du_i+(H_g u_i)dv_i)=0                \tag{AX6}
\]
for any finite lists in \(\mathcal U_g\). Apply \(H_h\) to the premise and use the polarized Bochner identity. It gives
\[
 0=\sum_i\big[
   h^{-1}(dH_hv_i,du_i)+h^{-1}(dv_i,dH_hu_i)
   -2\langle\nabla_h^2v_i,\nabla_h^2u_i\rangle_h
   -2\operatorname{Ric}_h(\nabla_h v_i,\nabla_h u_i)\big].
\]
Substitute \(H_h=wH_g\). The term involving \(dw\) is \(h^{-1}(dw,Q)\). All the other terms have uniformly bounded derivatives through order \(p\), by AX1 and smooth extension of \(h\). Take \(p\) derivatives along the same section. The leading contribution from \(dw\) is
\[
          c_j\,d\phi_v(z_j)/
                       \partial(\phi_v\circ F_{\rho-1/N_j})(x)
\]
up to \(o(|c_j|)\), by the same calculation as (AX5). Thus \(\partial r(h^{-1}Q)=0\) at the boundary. The vector field \(h^{-1}Q\) is holomorphic inside and \(C^1\) to the boundary. Differentiate this last identity in its conjugate tangential direction. Strict Levi positivity gives \(h^{-1}Q=0\) there. Each ambient component vanishes throughout by the maximum modulus principle. This proves (AX6).

For an eigenfunction \(H_g f=\lambda f\) with \(\lambda>0\), if \(u,fu\in\mathcal U_g\) then \(h^{-1}(df,du)=0\). Equation (AX6) gives \(\lambda f\,du+(H_g u)df=0\). Pair with \(du\) on \(M\) to get \(\lambda f |du|_h^2=0\). Analyticity forces \(u\) constant. Consequently on **every** metric constructed in (AX3) or (AX4), every nonconstant eigenprobe gives the scalar exponential ranks of [AT, Section 5](analytic_torus.md).

## 6. Residualization and spectral independence

The conclusion needed from Section 5 for the generic argument is the implication
\[
     P(u)=0\quad\Longrightarrow\quad
                       \sum_i P_i(u) H_g u_i=0.                  \tag{AX7}
\]
It holds on a dense subset of the specified analytic ball. Its failure is a countable union of closed sets in that ball. To see this, fix a tuple size, a polynomial degree bound and a compact coefficient box with integer endpoints. Require \(P(u)=0\), the absolute value of the right side at one point from a fixed countable dense set to be at least a positive reciprocal integer, and for each input
\[
           \langle u_i,\cosh(2s\sqrt{H_g})u_i\rangle\le B
\]
with a common rational \(s>C\rho\) and positive integer \(B\). Here the expression means the nonnegative spectral quadratic form. These countably many choices cover every failure by the definition of \(\mathcal U_g\). Convergence in the tube norm implies smooth convergence on \(M\) by interior Cauchy estimates. The bounds give uniform \(L^2\) control of every fixed power of \(H_g\), hence smooth subsequential convergence of witnesses by ordinary elliptic estimates and compact embedding. The limit obeys the same norm bound by testing the partial sums \(\sum_{l=0}^J(2s)^{2l}\langle u_i,H_g^l u_i\rangle/(2l)!\). The polynomial has a convergent subsequence as well. Thus the bad sets are closed. Density from Section 5 excludes interior for each one. This proves (AX7) residually, with no extra boundary regularity assumption on metrics in that residual set.

For the remaining **finite** spectral conditions one can transfer the smooth results by analytic dependence, as follows. The prior [EA](../dimensions_20261227/generic_algebra.md), [CP](../dimensions_20261227/curvature_surface.md) and [EC](../dimensions_20261227/generic_cyclicity.md) give simplicity, rational independence and nonzero integrals \(\int f_i^2 f_j\) for positive eigenfunctions on a residual set of smooth metrics, in the indicated dimensions. The following argument is needed because the smooth residual set itself need not meet the analytic ball.

Given any metric in the ball and a finite prefix requiring simplicity, take an isolated finite spectral cluster including all eigenvalues through that prefix and the whole last multiplicity. Choose an arbitrarily small smooth metric perturbation making the cluster simple. Approximate the perturbation in the required finite smooth norms on \(M\) by a tensor holomorphic on a neighborhood of the closed tube and real on \(M\). Indeed extend its ambient components to a smooth Euclidean box using the projection and a cutoff, periodicize on a larger box and use real Fourier polynomials restricted to \(M\), pairing with restrictions of the ambient coordinate differentials. The endpoint remains simple by openness. Along the affine metric segment to this endpoint the cluster stays isolated if the perturbation on the real locus is small enough. Its finite characteristic polynomial depends real analytically on the segment parameter by the resolvent contour formula for \(H_g\) on fixed Sobolev spaces. Hence its discriminant is nonzero arbitrarily close to parameter zero, since it is nonzero at the endpoint. For sufficiently small parameters the metric is also arbitrarily close in the analytic norm, regardless of the norm of the approximating direction. This proves open density of simple finite prefixes.

On the resulting open simple-prefix sets the same segment argument applies to each fixed nontrivial integer eigenvalue relation and to each triple integral \(\int f_i^2 f_j\). Use the square of the integral to remove sign choices and preserve simplicity along the segment by smallness on \(M\). These functions are analytic along the segment by the simple Riesz projections and ordinary normalization. The smooth results furnish arbitrarily close endpoints with nonzero value. Countable intersection now gives simultaneous simplicity, rational independence, nonzero triples and (AX7). In particular any isometry acts by signs on the real eigenfunctions. Invariance of \(\int f_i^2 f_j\ne0\) forces the sign of each \(f_j\) to equal one. Completeness in \(L^2\) and continuity force the isometry to be the identity.

## 7. From polynomial identities to the fixed-step rank obstruction

For clarity, we include the argument converting (AX7) into the required algebraic independence for infinite spectral sums. The space \(\mathcal U_g\) is closed under \(H_g\), allowing a slightly smaller \(s>C\rho\). Iterate (AX7) on the enlarged tuples containing \(H_g^l u_i\). Thus every formal derivative at zero of \(P(e^{-tH_g}u)\) vanishes if \(P(u)=0\). Let \(a_\Lambda\) be its spectral coefficient function at total energy \(\Lambda\), obtained by multiplying out and grouping the spectral sums. The exponential weight in \(\sqrt\lambda\), polynomial eigenfunction bounds and polynomial counting give
\[
 \sum_\Lambda \|a_\Lambda\|_\infty e^{\delta\sqrt\Lambda}<\infty
       \quad\text{for some }\delta>0,\qquad
 \sum_\Lambda \Lambda^l a_\Lambda=0\quad(l\ge0).
\]
The inequality \(\sqrt{\sum\lambda_i}\le\sum\sqrt{\lambda_i}\) controls products. Pointwise the strip-holomorphic series \(\sum_\Lambda a_\Lambda\cos(z\sqrt\Lambda)\) has all derivatives zero at zero, so vanishes. Averaging on the real line against each individual cosine gives \(a_\Lambda=0\) by absolute convergence.

Write \(u=c+\sum_{j>0}b_j\phi_j\) in the simple real eigenbasis. Rational independence makes every total energy correspond to one multiset of positive indices. Its coefficient function is the corresponding scalar coefficient of \(P(c+\sum b_j X_j)\) times a product of eigenfunctions, nonzero on a dense open set. Thus all scalar coefficients vanish. If the entries of the tuple are independent modulo constants, the \(b_j\) span the tuple coordinate space. Keeping a finite basis among them gives an invertible affine substitution under which \(P\) vanishes identically. This proves AX's independence assertion.

In particular for \(V=\langle1,f_1,\ldots,f_{b-1}\rangle\) one has
\[
    \sum_{i>0} f_i u_i\in\mathcal U_g,\quad u_i\in\mathcal U_g
        \quad\Longrightarrow\quad
    u_i=c_i+\sum_{j>0}a_{ij}f_j,\qquad a_{ij}=-a_{ji}.
\]
Extend the \(f_i\) to a basis modulo constants of the span including the inputs and the sum. The coefficients of the formal quadratic monomials in that basis give precisely the displayed condition. Apply the linear algebra of [CE, Section 6](../dimensions_20261227/curvature_surface.md) with \(K=e^{-\tau H_g}\). For a finite-dimensional row space \(E\), \(W=KE\cap V\), the next rank is \(b\dim E-\binom{\dim W}{2}\). The next intersection with \(V\) is \(V\) if \(1\in W\), and \(W\) otherwise. Thus the rank from a nonconstant row is \(b^k\) and from the unit it is \((b^k+b)/2\) for \(k\ge1\). The [reached-space pairing](../reconstruction_20261226/dimension_count.md) bounds these ranks by the number of exact \(k\)-step destinations, proving AX. The algebraic independence also supplies the hypothesis of [EW](../dimensions_20261227/generic_words.md) for its proof using heat translates, with \(\mathcal U_g\) in place of the unrestricted union of Poisson ranges.

All metric perturbations above address genericity or the existence of individual sources. The analytic radius is fixed when the residual set is formed. Neither the radius nor any metric parameter varies in the discrete–continuum comparison itself.
