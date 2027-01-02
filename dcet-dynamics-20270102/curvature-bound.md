# The intrinsic first curvature coefficient of the hidden entropy cost

**Theorem IC.** Let \(M\) be a closed connected smooth Riemannian \(d\)-manifold, \(\mu=dV/V_M\) its probability volume, and \(K_t=e^{t\Delta}\). The scalar curvature convention is \(R=2\) on the round unit two-sphere. Use the stationary rate \(\mathcal C(P)\) of [BW, formula BR3](bar-d.md). For the smooth strictly positive resolving alphabets of §18.3 there,
\[
            \mathcal C(P)=d\log2-\frac t2\int_M R\,d\mu+o(t)
                                      \qquad(t\downarrow0).      \tag{IC1}
\]
Equivalently the same expansion holds for the supremum over all finite likelihood alphabets at tick \(t\). If the average scalar curvature is negative, the least common incoming and outgoing degree for the finite stationary approximations of BJ is **\(2^d+1\)** at all sufficiently small positive ticks of these experiments. If the average is positive that degree is **\(2^d\)**. In dimension four the two values are 17 and 16 respectively. The corresponding upper bound for arbitrary sensors holds simultaneously at fixed sufficiently small \(t\). A zero average does not decide the integer at first order.

The lower estimate uses parallel transport over a short block and only the component of an alternating statistic explained by a single observation at a time. This avoids any Euclidean second fundamental form in the coefficient. No uniform bound on the jump lengths of the approximating models is asserted.

Section 5 checks the previous four-dimensional construction, including the two-sided branching count and curvature sign. Sections 6–7 give a separate finite-alphabet refinement. At negative average scalar curvature the least visible alphabet size forcing the higher degree is of order \(t^{-d/2}(\log(1/t))^{d/2}\). These refinements and the sharp intrinsic coefficient are internal derivations awaiting independent review.

## 1. What needs to be estimated

Write \(\overline R=\int R\,d\mu\). The bridge bound BK3 and transition entropy expansion BQ3 give
\[
                    \mathcal C(P)\le2(h_t-h_{t/2})
                             =d\log2-\tfrac t2\overline R+o(t) . \tag{IC2}
\]
Here \(h_t\) is the heat-row entropy relative to probability volume, averaged in the starting point. This upper bound is independent of the choice of likelihoods.

Use the sensors from [BQ §18.3](bar-d.md) with ordinary ball radius \(t^5\) and exceptional and refresh probabilities \(t^{12}\). Write \(q\) for the one-letter probabilities. Given a letter \(i\), resample a point from density \(f_i/q_i\) relative to \(\mu\), using independent randomization at each tick. Denote the resampled points by \(U_j\) and the original smooth heat states by \(X_j\). The identities and bounds we need are
\[
 \begin{split}
         & h(P)\ge H(q)+h_t,\qquad U_j\sim\mu,\\
         & \mathbb E\,\operatorname{dist}(U_j,X_j)^2=O(t^{10}).
 \end{split}                                                     \tag{IC3}
\]
In the true coupling the two positions are in the same ordinary ball, except for a total probability \(O(t^{12})\), by union over their two equal conditional laws. The entropy inequality is data processing from the preceding state.

Use the stationary product-mixture optimizer of [BW §13.2](bar-d.md). Conditionally on its random list \(Z\) of probability vectors \(p_j\), the letter process is independent. Therefore the \(U_j\) are conditionally independent, and conditional on \(Z,U_0\) this persists at positive indices, still using \(p_j\). Their joint unconditional law is unchanged. Denote differential entropy relative to \(\mu\) by \(h_\mu\). For each \(j>0\),
\[
             \mathbb E h_\mu(U_j\mid Z,U_0)
                 \ge \mathbb E H(p_j)-H(q)
                 =\inf_l S_l(P)/l-H(q),                        \tag{IC4}
\]
by relative entropy contraction through the resampling kernel. We will prove that an average of the left sides is at most
\[
                          \tfrac d2\log(\pi e t)-\log V_M+o(t).
                                                                    \tag{IC5}
\]
Subtracting from (IC3) using BQ3 then proves the matching lower bound.


## 2. Antisymmetric increments and their derivatives

Use \(m=\lceil t^{-3/5}\rceil\). Given an anchor \(z\in M\), write \(\omega_z(x):T_xM\to T_zM\) for parallel transport to \(z\) on a short radial geodesic. On a uniform small normal ball it is an orthonormal coframe with values in the fixed inner-product space \(T_zM\). Define
\[
               A_z(x,y)=\int_{x}^{y}\omega_z
\]
along the short minimizing geodesic in that ball. Use a smooth symmetric cutoff equal to one on a smaller pair of balls around \(z\), vanishing outside the defining region. Extend by zero. Thus \(A_z(y,x)=-A_z(x,y)\). The resulting maps are smooth in all variables as sections with values in \(T_z M\), with uniformly bounded derivatives of each fixed order. Use smooth cutoffs for auxiliary derivative expressions too when working outside the smaller balls. All calculations of jets at \(z\) take place where the cutoff is one.

For fixed \(z\), put \(B_z(x)=\operatorname{tr}\nabla\omega_z(x)\) near \(z\). All derivatives on the target use the constant vector space \(T_zM\). At the anchor,
\[
      \nabla\omega_z=0,\qquad B_z=0,\qquad
      \sum_i\langle\omega_z e_i,\nabla_i B_z\rangle=-R(z)/2 .   \tag{IC6}
\]
Radial parallelism gives \((\nabla^2_{v,v}\omega_z)_z=0\) for every \(v\), so the two covariant derivative indices are antisymmetric there. The commutator on a covector gives
\[
             (\nabla^2_{i,j}\omega_z)(w)
                       =-\tfrac12\omega_z({\rm Rm}(e_i,e_j)w).
\]
We use \(R=\sum_{ij}\langle e_i,{\rm Rm}(e_i,e_j)e_j\rangle\). Taking \(w=e_j\) and tracing gives (IC6). Reversing these two derivative indices yields
\[
          \sum_{ij}\langle\omega_z e_i,
                        (\nabla_j d\omega_z)(e_i,e_j)\rangle=R(z)/2 .
                                                                    \tag{IC7}
\]
The second term of the exterior derivative vanishes in this trace by the radial identity with both derivative indices \(j\).

Write \(D_1,D_2\) for endpoint derivatives. With the trace taken in the endpoint tangent space define
\[
 \begin{split}
    T_+(x,y)&=\operatorname{tr}\big(\omega_z(y)^*D_2 A_z(x,y)\big),\\
    T_-(x,y)&=\operatorname{tr}\big(\omega_z(x)^*(-D_1 A_z(x,y))\big).
 \end{split}
\]
At \(x=z,\ y=\exp_z v\), uniformly for small \(v\),
\[
 \begin{split}
                 T_+(z,y)&=d+\tfrac16\operatorname{Ric}_z(v,v)+O(|v|^3),\\
                 T_-(z,y)&=d-\tfrac1{12}\operatorname{Ric}_z(v,v)+O(|v|^3).
 \end{split}                                                      \tag{IC8}
\]
Indeed the variation of the line integral, for endpoint variation field \(J\) along \(\gamma(s)=\exp_x(sv)\), is
\[
               [\omega_z(J)]_0^1+
                   \int_0^1 d\omega_z(J,\dot\gamma)\,ds .
\]
In a parallel frame the two endpoint Jacobi fields are \(s e_i+O(|v|^2)\) and \((1-s)e_i+O(|v|^2)\). This follows by the Jacobi equation with the two endpoint values and bounded curvature. At \(x=z\) the integrand uses \(d\omega_z=0\) initially and its next term is \(s\nabla_v d\omega_z\). The factors in the two traces are \(\int_0^1 s^2 ds=1/3\) and \(-\int_0^1s(1-s) ds=-1/6\), with the second minus sign from \(-D_1\). The directional version of (IC7) is \(\sum_i\langle\omega_z e_i,(\nabla_v d\omega_z)(e_i,v)\rangle=\operatorname{Ric}_z(v,v)/2\). This proves (IC8).

The same variation formula gives the useful pointwise bound, in the small balls,
\[
       \|D_2 A_z(x,y)-\omega_z(y)\|
          +\|-D_1 A_z(x,y)-\omega_z(x)\|
        \le C(\operatorname{dist}(x,z)+\operatorname{dist}(x,y))
                                                  \operatorname{dist}(x,y).
                                                                    \tag{IC9}
\]
Here \(d\omega_z=O(\operatorname{dist}(\cdot,z))\), and the endpoint Jacobi fields are uniformly bounded. Outside these balls all the cutoff versions are bounded.


## 3. The tapered increment statistic

Fix a nonnegative, nonzero smooth taper supported in \((0,1)\) and write \(a_j=a(j/m)\), extended by zero. Define
\[
   c_j=\frac{a_j+a_{j+1}}2,\qquad W=\sum_j c_j^2,\qquad
      S=\tfrac12\sum_j(-1)^j a_j A_z(X_{j-1},X_j),\qquad z=X_0 .
\]
The compact taper keeps the anchor out of the increments for all sufficiently small \(t\). We have \(W\asymp m\) and
\[
       \sum_j a_j^2=W+O(W/m^2),\qquad
                \sum_j a_j a_{j+1}=W+O(W/m^2)
\]
by summing the squared first differences. We claim
\[
                W^{-1}\mathbb E |S|^2
                     =dt/2+\overline R\,t^2/12+o(t^2).          \tag{IC10}
\]

All the following heat computations may be conditioned on \(X_0=z\) with uniform errors. For smooth kernels of uniformly bounded high derivative norms, acting by heat in the last variable gives the ordinary Taylor expansion in \(t\) with the iterated Laplacian coefficients. Bounds remain uniform under a fixed finite number of derivatives, by differentiating the integrated heat equation using the boundedness on fixed finite differentiability norms used in [BLG §19.2](bar-d.md), or compact elliptic Sobolev estimates. For every fixed integer \(l\ge1\), a heat displacement of duration \(s\le1\) has \(2l\)-th moment \(O(s^l)\) uniformly. Apply the same expansion to a smooth upper bound for that power of distance equal to it near the diagonal, constant away from a small normal ball. Terms of order below \(l\) vanish. In particular all positions in the window are within a fixed small anchor ball except with probability \(O((mt)^l)\) per position for any fixed \(l\). Their mean distance is \(O(\sqrt{mt})=o(1)\).

Write \(A_j=A_z(X_{j-1},X_j)\). The conditional second moment from \(x\) has first term \(2dt\) throughout a small neighborhood of \(z\) since the endpoint differential there is the isometry \(\omega_z(x)\). At \(x=z\) the increment is exactly the normal vector \(v=\exp_z^{-1}y\), so the second coefficient is \(-2R(z)/3\) by \(\Delta r^2=2d-2\operatorname{Ric}(v,v)/3+O(r^3)\) and the factor \(1/2\) in the heat Taylor expansion. Smooth dependence of that coefficient and the moment bounds give
\[
                  \mathbb E_z |A_j|^2
                        =2dt-\tfrac23 R(z)t^2+o(t^2)           \tag{IC11}
\]
uniformly in the window.

The future cross terms can be summed before estimating them. Let
\[
     b_t(x)=\mathbb E_x A_z(x,X_1),\qquad
     U_j^*(x)=\sum_{h\ge0}(-1)^h a_{j+h}K_{ht} b_t(x) .
\]
Here \(X_1\) denotes a single tick from \(x\) and the anchor remains \(z\). We have \(b_t=t B_z+O(t^2)\) in fixed derivative norms, with \(B_z\) taken globally as \(\Delta_y A_z(x,y)|_{y=x}\). Near the anchor it equals the trace in (IC6), by the second-order term \(\tfrac12(\nabla_v\omega_z)(v)\) of the integral along a ray from \(x\). Uniformly,
\[
                 U_j^*=\tfrac t2 a_j B_z+O(t(t+m^{-1}))         \tag{IC12}
\]
in, for example, \(C^2\). To see this, for the shifted heat operator \(T w_j=K_t w_{j+1}\) on finite sequences write
\[
            (1+T)^{-1}=\tfrac12-\tfrac14(T-1)
                                    +\tfrac14(1+T)^{-1}(T-1)^2 .
\]
On the sequence \(a_j b_t\), the powers \((T-1)^k\) cost \(O(t(t+m^{-1})^k)\) for \(k=0,1,2\) by finite differences and the heat equation. The inverse in the remainder costs \(O(m)\), sufficient since \(mt\to0\).

By the Markov property, the cross contribution to \(4\mathbb E_z|S|^2\) is
\[
                     -2\sum_j a_j\,\mathbb E_z
                                      \langle A_j,U_{j+1}^*(X_j)\rangle .
\]
For a smooth vector function \(V\) the expectation of \(\langle A_z(x,X_1),V(X_1)\rangle\) is bounded by \(Ct\|V\|_{C^2}\), since the kernel vanishes on the diagonal. Thus the entire error of (IC12) costs \(o(t^2)\) per term. For its principal part use
\[
 \mathbb E_x\langle A_z(x,X_1),B_z(X_1)\rangle
    =t\left(|B_z(x)|^2+
           2\sum_i\langle\omega_z(x)e_i,\nabla_i B_z(x)\rangle\right)
          +O(t^2)
\]
near the anchor, with bounded coefficient elsewhere. Averaging at \(x=X_{j-1}\) gives \(-tR(z)+o(t)\) by (IC6). Consequently the cross contribution divided by \(W\) is \(+R(z)t^2+o(t^2)\). Adding (IC11) gives \(2dt+R(z)t^2/3+o(t^2)\), since \(t/m^2=o(t^2)\). Divide by four and integrate in \(z\) to obtain (IC10).

Likewise, with the trace notation still anchored at \(X_0=z\), (IC8) and the one-step heat expansion yield
\[
            \mathbb E_z T_+(X_{j-1},X_j)=d+tR(z)/3+o(t),\qquad
            \mathbb E_z T_-(X_{j-1},X_j)=d-tR(z)/6+o(t).          \tag{IC13}
\]
Both use the **forward** step from the earlier endpoint. Conditioning on the later endpoint while keeping the starting anchor would change the calculation.

The same estimates (IC10) and averaged (IC13) hold with every \(X_j\) replaced by \(U_j\), taking \(z=U_0\). The trace errors are \(O(t^5)\) by the uniform derivatives. For (IC10), the normalized sum changes in \(L^2\) norm by \(O(\sqrt m\,t^5)\). To compare vectors based at the two anchors use isometric parallel transport along a short minimizing segment, with any measurable isometry for distant anchors. Smoothness and boundedness give the same bound in both cases. This suffices for \(o(t^2)\) after squaring.


## 4. From a sum of pairs to the entropy of single sites

Use \(z=U_0\), and write \(\mathcal Z=(Z,U_0)\) for the conditioning data in the product representation. Use \(\mathbb E_*\) to include an independent random index \(j\) of weights \(c_j^2/W\), omitting zero weights. For each such \(j\) form the conditional single-point map
\[
             F_j(y)=\frac{1}{2c_j}\mathbb E\!\left[
              a_j A_z(U_{j-1},y)+a_{j+1}A_z(U_{j+1},y)
                                                \ \middle|\ \mathcal Z\right].
\]
The coefficients are nonnegative and sum to one after normalization. Put \(b_j=\mathbb E[F_j(U_j)\mid\mathcal Z]\). In the centered conditional Hilbert space the orthogonal projection of the resampled \(S\) onto centered functions of \(U_j\) alone equals
\[
                         (-1)^j c_j (F_j(U_j)-b_j).
\]
This follows by conditioning the two adjacent summands and using antisymmetry. These subspaces for distinct positions are mutually orthogonal by conditional independence. Hence (IC10) implies
\[
        \mathbb E_*\left|F_j(U_j)-b_j\right|^2
                     \le dt/2+\overline R\,t^2/12+o(t^2).         \tag{IC14}
\]

For the log Jacobian let \(\omega_z\) in the following trace have a smooth compact cutoff equal to one on our chosen small ball. By linearity and conditional independence, (IC13) implies
\[
          \mathbb E_*\operatorname{tr}(\omega_z(U_j)^*\,dF_j(U_j)-1)
                                   =\overline R\,t/12+o(t).      \tag{IC15}
\]
Indeed the weights of the \(T_+\) and \(T_-\) averages are each \(1/2\), since \(\sum_j c_j a_j=\sum_j c_j a_{j+1}=W\). Crucially, both endpoint traces are expectations of the actual pair law with the same anchor. The conditional kernels have disappeared from the right side.

Also
\[
        \mathbb E_*\|\omega_z(U_j)^*\,dF_j(U_j)-1\|^2=o(t).        \tag{IC16}
\]
To see this apply conditional Jensen and (IC9). For the heat positions, the right side after squaring and averaging costs \(O(mt^2+t^2)\) by the fourth moments and Cauchy–Schwarz. This is \(o(t)\). For resampled positions, a fourth moment adds at most \(O(t^{10})\) by bounded diameter and (IC3). Outside any fixed small chart ball the exceptional probability is \(O((mt)^l+t^{10})\) per endpoint for each fixed \(l\), and all cutoff expressions are bounded. This proves (IC16).

We give a global density test, avoiding any assertion that these maps are global coordinates. Choose a fixed sufficiently small uniform radius \(r_0>0\). Call a component good for \(j\) if the conditional probabilities that the two neighboring points lie outside \(B(z,r_0)\) are each at most a small fixed \(\delta>0\). On such a component the map \(F_j\) on \(B(z,r_0)\) is injective with derivative close to identity in the normal chart at \(z\). Indeed for both points in that ball each first derivative in the formula is uniformly close to identity by (IC9) and the normal coordinate estimate. For the exceptional neighboring mass the bound on first derivatives gives an error \(O(\delta)\). Choose \(r_0,\delta\) so the operator norm error is at most \(1/3\). Injectivity follows by integrating on straight segments in the coordinate ball. We may also require the intrinsic matrix in (IC16) to be within \(1/2\) of identity on this set.

Set \(w_j(y)\) equal to the absolute Jacobian of \(F_j\) relative to Riemannian volume on this good ball, and \(t^{d+2}\) elsewhere, including everywhere on bad components. The mean probability that the sampled point is outside a good ball is \(o(t/|\log t|)\) by the exceptional estimate above and Markov's inequality with threshold \(\delta\) for either neighbor. Equations (IC15)–(IC16) and the Taylor expansion of \(\log\det\) give
\[
                      \mathbb E_*\log w_j(U_j)=\overline R\,t/12+o(t).
                                                                    \tag{IC17}
\]
Indeed the intrinsic matrix compares \(dF_j\) with an isometry, and the exceptional contribution to the logarithm is bounded by the preceding probability times \((d+2)|\log t|\).

On every component, by change of variables on the good ball,
\[
       \int_M w_j(y)e^{-|F_j(y)-b_j|^2/t}\,d\mu(y)
                   \le \frac{(\pi t)^{d/2}}{V_M}+ t^{d+2}.
\]
The logarithm of the right side is \(d\log(\pi t)/2-\log V_M+o(t)\). Apply nonnegativity of relative entropy to the normalized version of the integrand and average. By (IC14) and (IC17),
\[
 \begin{split}
      \mathbb E_* h_\mu(U_j\mid\mathcal Z)
      &\le \tfrac d2\log(\pi t)-\log V_M+
          \mathbb E_*\left[t^{-1}|F_j(U_j)-b_j|^2-\log w_j(U_j)\right]+o(t)\\
      &\le \tfrac d2\log(\pi e t)-\log V_M+o(t).
 \end{split}
\]
The two contributions \(\overline R\,t/12\) cancel. This gives (IC5) and proves IC via (IC2)–(IC4) and the averaged transition entropy. In particular **the bridge upper bound is asymptotically sharp through first order in curvature** for these finite resolving experiments.


## 5. Verification of BJ, BK and the four-neck example

Here is the separate verification of the earlier degree argument in [§§16–18](bar-d.md).

* In BJ a positive-probability state stores a suffix, a current full string and the next prefix. At a typical transition the previous state is determined by the one deleted digit, since the inserted digit appears in the current prefix. At rollover the inserted digit is recovered from the new current full string, so again there are at most \(D\) possibilities in reverse. A bounded number of whole code periods erases every initial constraint. Conditional digit entropy over a complete period sums to \(H(\theta)\). Also, up to a bounded number of partial blocks, the number of supported paths of length \(n\) grows with exponential rate \(\log M_L/T\). In the lower direction all successive full strings of positive probability can actually be drawn after one initial period. The ceiling at the exact equality \(\log D=\mathcal C(P)\) is valid since the increase from \(L\) to \(T\) is \(o(L)\). Periodicity of the hidden chain is allowed. None of these arguments imposes a common edge length on Euclidean placements.
* The half-step comparison of BK is the finite-block identity \(I(X_{1:L};B)=(L-1)h_t-L(2h_{t/2}-h_t)\), where \(B\) includes both external half-tick states. There is no missing stationary initial entropy since probability volume is the reference. Differentiating \(I(s)=\int u|\nabla\log u|^2\) gives the stated negative Bochner integral. Jensen is strict since a nonconstant positive heat row cannot have constant log Laplacian on a closed manifold. Integrating the strict differential inequality gives \(2\int_{t/2}^t d\kappa/(1-e^{-2\kappa s})\,ds=d\log(1+e^{\kappa t})\) when \(\kappa>0\), tending to \(d\log2\) at zero. This is a strict upper bound even at a single fixed positive tick.
* For (BQ3) the correction to the entropy under the heat convention \(e^{t\Delta}\) is \(-R\,t/2\). The cutoff approximation contributes \(-R\,t/6\) in the mean of \(r^2/(4t)\) and \(-R\,t/3\) from the log amplitude. In the Gaussian normalization of (BQ4) the ambient displacement correction \(t|H|^2/16\) must be retained. Adding it to \((|H|^2+2|\mathrm{II}|^2)t/48-tR/12\) gives \(t|\mathrm{II}|^2/8\) by the Euclidean Gauss equation. Thus the lower estimate there has sign \(-t(4R+|\mathrm{II}|^2)/8\). The improvement (IC1) removes the last loss and preserves that bound.
* Each exact catenoid in §18.4 has principal curvatures of opposite signs and area element \(a^2\cosh^2 u\,du\,d\varphi\). Scalar curvature equals twice the Gaussian curvature, so its integral over the two-ended neck is \(-8\pi\tanh(\operatorname{arcosh}(\epsilon/a))\), with no extra doubling. Transition annuli have bounded curvature and total area \(O(\epsilon^2)\). In fact on the connected smoothed surface \(\int R=-16\pi\) **exactly** by Gauss–Bonnet. Each sphere with four disks removed has Euler characteristic \(-2\), and four annuli glued along circles leave the sum \(-4\), giving genus three. With the trace convention for \(H\) the two spherical parts give limiting \(\int |H|^2=32\pi\), hence \(\int(4R+|\mathrm{II}|^2)\to-16\pi\) as asserted. The small cap scale is fixed before choosing the heat tick.
* The four-dimensional example is the product of this surface and two circles. If the area of the surface is \(A\), its probability mean scalar curvature, also for the product, is \(-16\pi/A\). Consequently the sharp expansion for the product is
\[
                \mathcal C(P)=4\log2+(8\pi/A)t+o(t).
\]
  There is no need to take large circle radii for IC. In particular a genus-two surface of **any** smooth metric times any two circles also suffices, with \(4\pi/A\) in place of \(8\pi/A\). For constant sectional curvature \(-\gamma\) on a closed four-manifold the coefficient is \(6\gamma\). These are asymptotic statements for estimating the integer degree at small fixed positive ticks. Each fixed smooth sensor law has its own BJ threshold.


## 6. The sharp size of an alphabet approaching the degree boundary

We now measure the number of visible letters needed, without a bound on the frequencies or derivatives of the likelihood functions. Let
\[
       G_t=2(h_t-h_{t/2}),\qquad L_t=\log(1/t),\qquad
                      n_t=t^{-d/2}L_t^{d/2}.
\]
The clock \(t\) below is sufficiently small and positive.

**Theorem IA.** For each constant \(B>0\), the smallest finite alphabet size allowing
\[
                             \mathcal C(P)\ge G_t-Bt
\]
is comparable to \(n_t\), with constants allowed to depend on \(M,B\). The lower bound applies to arbitrary likelihoods. The upper bound allows smooth strictly positive alphabets of full differential rank. In particular if \(\overline R<0\), the smallest visible alphabet forcing the degree to increase from \(2^d\) to \(2^d+1\) in BJ has order exactly \(n_t\). In dimension four this is \(t^{-2}(\log(1/t))^2\). More precisely a budget of \(n(t)\) letters allows \(\mathcal C(P)=G_t+o(t)\) if and only if \(n(t)/n_t\to\infty\).

### 6.1. A two-neighbor information loss

Let \(Y\) denote the observed letters. At integer smooth state \(X_j\) let \(V_j\) denote the state at the following half tick. The bridge comparison in §1 gives the stronger bound
\[
       G_t-\mathcal C(P)\ \ge\
                I(X_j;V_j\mid Y_j,X_{j-1},X_{j+1}).              \tag{IA1}
\]
Indeed in a whole block the loss of the bridge upper bound by data processing is \(I(X_{1:L};V_{0:L}\mid Y_{1:L})\). Expand by the chain rule in the smooth positions. In the first conditional entropy at site \(j\) condition further on every other smooth position, and in the subtracted entropy drop all half-tick states except \(V_j\) while retaining the other smooth positions. The latter can be added without changing that entropy since conditionally on all half steps and letters the integer positions are independent. The Markov property and site emissions now give exactly the right side for each interior site. End sites contribute nonnegatively in the original expansion. Divide by \(L\) and pass to the limit. The smooth entropies are finite at fixed \(t\) after omitting any absent letter, by bounded densities and strict heat positivity.

Write \(z=(z_-,z_+)\) for the two neighboring smooth positions. Their conditional density given \(X_j=x\) is \(g_x(z)=k_t(x,z_-)k_t(x,z_+)\). Denote the normalized half-bridge from \(x\) to \(z_+\) by \(B_{x,z_+}\), and the corresponding conditional mixture given letter \(i,z\) by \(B^*_{i,z}\). By Pinsker's inequality, (IA1) dominates twice the mean, over \(x,i\), of
\[
        D_i(x)=\int g_x(z)
            \|B_{x,z_+}-B^*_{i,z}\|_{\rm TV}^2\,d\mu^2(z).
\]
Under a gap at most \(Bt\), the set of \(x\) with some \(D_i(x)\le Bt\) has measure at least one half by averaging.

We give uniform local estimates with an arbitrarily small **fixed** \(a>0\), chosen below. For \(r=\operatorname{dist}(x,x')\le r_t=a\sqrt{t L_t}\), integrate over neighbors in \(B(x,\sqrt t)\) on both sides. Relative to these balls, of volume comparable to \(t^{d/2}\), both densities \(g_x,g_{x'}\) have a common lower integral bound \(c t^{1/4}\), and this can be replaced by \(c\) when \(r\le\sqrt t\). More explicitly the pointwise minimum times \(t^d\) is at least the indicated bound. The bridges satisfy uniformly on this set
\[
        \|B_{x,z_+}-B_{x',z_+}\|_{\rm TV}
                      \ge c\min(r/\sqrt t,1)-O(t^{3/4}).        \tag{IA2}
\]

For detail use the cutoff Gaussian in BK §17.2 with \(L^1\) error \(O(t)\) and sup error \(O(t^{1-d/2})\). Both heat denominators for the bridges are at least \(c\,t^{-d/2}t^{1/8}\), by taking \(a\) sufficiently small in the Gaussian lower bound at distance \(a\sqrt{tL_t}+\sqrt t\). At distance \(O(\sqrt t)\) the factor \(t^{1/8}\) is unnecessary. This gives the claimed density bounds. In the bridge numerator \(k_{t/2}(x,w)k_{t/2}(w,z_+)\) replacing both factors by their cutoff Gaussians costs \(O(t^{1-d/2})\) in \(L^1(dw)\) by the two norm estimates, also with \(x'\). In normal coordinates at \(z_+\), restrict to \(|w|\le C\sqrt{tL_t}\) with a sufficiently large fixed \(C\). The omitted Gaussian integral is \(O(t^{2-d/2})\), by the factor centered at \(z_+\). In this ball squared distances differ from their Euclidean values by \(O(t^2 L_t^2)\), by the normal metric expansion and the length bound for the minimizing segment. The Jacobian differs from one by \(O(tL_t)\). After normalization the bridge is therefore within \(O(t^{7/8}+t L_t^2)=O(t^{3/4})\) in variation of the Euclidean Gaussian with covariance \(tI/2\) and center half the normal vector of the starting point. Two such centers have distance at least \(c r\) by uniform local metric comparison. The Gaussian variation bound follows by projection onto their joining line and testing the midpoint half-space. This proves (IA2).

If \(D_i(x),D_i(x')\le Bt\), the triangle inequality squared and integration against the common lower density imply that there is **no** pair with \(\sqrt t\le r\le r_t\) for small \(t\), since \(t^{1/4}\gg Bt\). For \(r\le\sqrt t\) they imply
\[
                            r\le C(\sqrt B+t^{1/4})t .           \tag{IA3}
\]
All constants here are independent of \(0<B\le B_*\) for any fixed \(B_*\). Cover the manifold by \(O(r_t^{-d})\) balls of radius \(r_t/2\), using the ordinary small-ball volume estimates. In each ball the good points of each single letter occupy volume at most \(C(\sqrt B+t^{1/4})^d t^d\) by (IA3). The half-mass condition gives
\[
              \#\text{letters}\ \ge\
                        c\,n_t\,(\sqrt B+t^{1/4})^{-d}.         \tag{IA4}
\]
This proves the lower assertions, including divergence of the ratio for an \(o(t)\) gap.


### 6.2. A fine quantizer accurate to second order on smooth functions

Choose \(t^2\le\delta\le t\). On a fixed finite coordinate cover choose a subordinate smooth partition \(\chi_i\) supported compactly in each chart. On \(\mathbb R^d\) take a compactly supported nonnegative smooth function \(B\) with
\[
             \sum_{a\in\mathbb Z^d} B(v-a)=1,\qquad
             \sum_a a B(v-a)=v,\qquad \int v B(v)\,dv=0 .
\]
The tensor product of the unit hat functions convolved with a centered even smooth probability bump has these properties. In chart coordinates \(x_i\), use the fine likelihoods
\[
                          \chi_i(x)B(x_i/\delta-a).
\]
Remove identically zero labels. There are \(O(\delta^{-d})\) labels and each is localized within \(C\delta\) of its chart center. Add a fixed strictly informative smooth probability alphabet with overall probability \(t^{100}\), then refresh uniformly with probability \(t^{100}\). This gives full differential rank and strictly positive likelihoods. The minimum one-letter probability is at least \(c t^{100}\delta^d\).

Before adding these two perturbations the resampling channel \(S\), sending a smooth position first to its fine label and then to an independent posterior resample, satisfies
\[
                   \|Sh-h\|_\infty\le C\delta^2\|h\|_{C^2}.      \tag{IA5}
\]
To check this, write the chart density of \(\chi_i\,d\mu\) as \(w\). In a cell with center \(\delta a\), the first moment of \(v-\delta a\) weighted by \(w(v)B(v/\delta-a)\) is \(O(\delta^{d+2})\) by the zero first moment of \(B\) and Lipschitz continuity of \(w\). At a point in the cell where \(w(x_i)\ge C_0\delta\), the cell mass is at least \(c\delta^d w(x_i)\) for large fixed \(C_0\). The prefactor \(\chi_i\) in the resampling formula then gives \(O(\delta^2)\) for this first-order error. Where \(w(x_i)<C_0\delta\), the trivial first-order bound \(O(\delta)\) multiplied by \(\chi_i\) suffices. At most boundedly many cells occur at any position. Replacing each posterior integral of \(h\) by its center value thus costs \(O(\delta^2)\), including the Taylor remainder. The center-value interpolation preserves first-order terms by the displayed linear precision. This proves (IA5).

The two small perturbations cost \(O(t^{100})\) in the stationary variation of one position and its resample. Indeed the joint law of the original position and the label changes by that order. Disintegrating in the label, the label-weighted variation of the two posteriors is at most twice the joint variation, by inserting the new marginal with the old conditional distributions. Using two independent posterior draws at that label costs at most twice the latter quantity in addition to the marginal change. The same argument on a block of \(m+1\) resamples costs \(O((m+1)t^{100})\), by conditioning on the true heat states and using the product bound. In estimates on bounded functions of a block this error can be dropped at every order needed below. Use \(P^f\) to denote the fine letter process including the perturbations.

We record the accuracy needed in IC. With the fine resampling channel the conclusion (IC5) holds with additional error \(C\delta^2/t+o(t)\), with the constant and little-oh uniform in the given range of radii. We only need the moment, tail and trace inputs to §4, even when the resampled points will come from a different conditional product process.

Indeed first hold the anchor at the resampled \(U_0\). In (IC10)–(IC13) the starting heat position is within \(C\delta\) of the anchor before perturbations. The heat calculations still hold by smooth dependence, since all starting points in the window have mean distance \(O(\delta+\sqrt{mt})\) from the anchor. Next, conditional on the smooth states and this anchor, every increment changes by \(O(\delta)\), with conditional mean change \(O(\delta^2)\) by (IA5) in its two variables. The centered changes are independent at distances at least two. Consequently the added conditional variance of the normalized sum is \(O(\delta^2)\), and the conditional mean displacement is \(O(\sqrt m\,\delta^2)\). Its pairing with the original normalized statistic costs \(O(\sqrt{mt}\,\delta^2)\). Thus (IC10) has error \(O(\delta^2)+o(t^2)\). The trace averages (IC13) change by \(O(\delta^2)\) by (IA5), and (IC16) and the good-ball estimates are unchanged in order by the distance bounds. This proves the stated accuracy.

In particular, whenever a conditionally independent sequence of **fine** labels has unconditional \((m+1)\)-block law within \(O(t^8)\) in total variation of \(P^f_{0:m}\), the same upper estimate for its weighted conditional letter entropies holds.
\[
 H(q^f)+\tfrac d2\log(\pi e t)-\log V_M
                              +C\delta^2/t+o(t).                  \tag{IA6}
\]
Here \(q^f\) is the true fine one-letter marginal. To verify this stability, resample from the true posteriors after taking the alternative labels. All the unconditional estimates transfer, since the normalized squared sum is bounded by \(Cm\) and the endpoint statistics are bounded. The component estimates of §4 then use the alternative product representation unchanged. In (IC4) the mean cross entropy against \(q^f\) differs from \(H(q^f)\) by \(O(t^8|\log t|)\) by the explicit minimum probability. This is sufficient. The bound holds for any conditioning data giving independence, using the mean of the corresponding entropies at the taper weights. No continuity of a maximizer for \(S_l\) as \(l\) grows is required.


### 6.3. Reuse of visible symbols with rare position resets

Put \(\lambda=C_0\sqrt{tL_t}\) for a sufficiently large fixed \(C_0\). We describe a stationary site likelihood on the smooth positions. At each tick generate a fine letter \(F_j\) as above. Independently at each tick with probability \(t^9\) emit a **reset** letter instead, from a separate smooth partition into balls of radius \(\lambda/20\), refreshed with probability \(t^{100}\). Such a partition has \(O(\lambda^{-d})\) letters by a maximal separated net. Keep the reset alphabet disjoint from the ordinary one, so its times are publicly known.

At other ticks keep the chart number and only the residues of the fine cell index \(a\) in all coordinates modulo
\[
                          n=\lceil C_1\lambda/\delta\rceil .
\]
Retain the exceptional fixed informative letters as separate ordinary symbols. Drop unused residue symbols. The constant \(C_1\) can be chosen so distinct fine centers with the same ordinary code are separated by at least \(10\lambda\) in the manifold metric. This follows by the uniform lower distance bound in the compact chart supports, extending the chart functions smoothly with cutoffs if necessary. The resulting alphabet is smooth and strictly positive. The informative contrasts preserve full rank with their fixed nonzero weight. The number of visible symbols is
\[
                    O((\lambda/\delta)^d+\lambda^{-d})
                                   =O((\lambda/\delta)^d).        \tag{IA7}
\]
Call its process \(Y\).

Here is a quantitative decoder. Set \(n_0=\lceil t^{-10}\rceil\). For an ordinary output at \(j\) start with the last reset in \([j-n_0,j-1]\), use its coarse center, then decode each ordinary letter successively by choosing its unique center within distance \(\lambda\) of the preceding one. In the absence of a reset, on failure or for a special symbol make arbitrary fixed choices, always returning a fine letter in the indicated residue class for a nonreset symbol. At a reset tick return any fixed fine letter. Let \(D_j(Y)\) denote this deterministic fine output.

For the genuine law, on an interval of length \(n_0+1\), the probability of any exceptional displacement exceeding \(\lambda/3\) or any use of the refresh or informative alternatives is \(O((n_0+1)t^{100})\), by making \(C_0\) large enough. For a direct heat tail estimate, take a smooth embedding into finite-dimensional Euclidean space with a uniform lower Lipschitz bound for distance. For each scalar coordinate \(u\) the inequality \(\Delta e^{\alpha u}\le (C|\alpha|+C\alpha^2)e^{\alpha u}\) and positivity of heat give an exponential-moment bound for its increment. Optimizing in \(\alpha\) for both signs and taking a union over coordinates yields the required power at this radius. The event of missing all resets has probability at most \(\exp(-t^9 n_0)\). Thus, apart from probability \(O(t^{80})\), an ordinary tick decodes correctly from its window. This includes a margin, since the consecutive centers on a valid path differ by less than \(\lambda\). The reset ticks themselves add at most \(t^9\) to the mismatch probability. Consequently
\[
                          h(Y)\ge h(P^f)-o(t).                    \tag{IA8}
\]
Indeed the decoded process is a finite window factor of \(Y\), and the difference in entropy rates under this stationary coupling is bounded by the one-letter disagreement coding bound with probability \(O(t^9)\) and \(O(\delta^{-d})\) symbols.

We must also transfer the **upper** bound on product-mixture entropy. Small decoding error alone would not imply this step. Take the stationary optimizer for \(Y\) with data \(Z\) and reveal additionally the process \(B_j\) that is blank on ordinary ticks and equals the emitted reset symbol on reset ticks. Conditional on \(Z,B\), the variables \(Y_j\) are still independent. Revealing \(B\) reduces their average one-time conditional entropy by at most
\[
                         H(B_j)=O(t^9|\log t|).
\]
In fact this conditioning concerns the \(j\)-th coordinate only once \(Z\) has been given.

Draw a reference copy \(\widehat Y\) independently given \(Z,B\), with these same conditional marginals. For each position \(j\) form \(\widetilde F_j\) by applying \(D_j\) to the window from \(\widehat Y\) with just its \(j\)-th coordinate replaced by \(Y_j\). Given \(Z,B,\widehat Y\), these new fine letters are independent, and their conditional entropies equal those of the \(Y_j\) given \(Z,B\). Indeed on ordinary letters the output still specifies its own residue code, hence the one-coordinate map with the other inputs fixed is injective. On reset ticks both entropies under this conditioning are zero.

The joint law of \(\widetilde F_{0:m}\) is within \(O(mt^9)=O(t^8)\) of \(P^f_{0:m}\). To check the comparison, telescope between the two decoded windows by changing one of their other \(n_0\) coordinates at a time. Every hybrid has the same unconditional distribution as \(Y\) because the reset information is kept fixed and the coordinates are independent given \(Z,B\). Except on the event of a missing reset, the decoder on the final tick is unchanged under a substitution at an earlier ordinary position whenever both hybrids have successful decodings with steps of length at most \(\lambda\). Up to that position the centers are identical. Immediately after the changed position the centers are within \(2\lambda\) of one another. At the following common code the distance can be at most \(4\lambda\), forcing the two centers to coincide by the \(10\lambda\) separation. A changed position before the last reset does not matter. This proves a mismatch bound \(O(n_0t^{80})\) for \(\widetilde F_j\) versus \(D_j(Y)\), using only events on individual hybrids. A union bound over the desired \(m+1\) sites and the true fine-letter comparison proves the assertion.

Stationarity of the optimizer and the reference-copy construction means that (IA6) bounds the mean one-time conditional entropy, independently of the taper. Combining (IA6), (IA8), (IC3) for \(P^f\), and the \(o(t)\) reset entropy gives
\[
                   \mathcal C(Y)\ \ge\ G_t-C\delta^2/t+o(t).     \tag{IA9}
\]
The upper comparison is IC2 for every sensor.

For any fixed \(B>0\) choose \(\delta=c_B t\) with \(c_B>0\) sufficiently small. Equations (IA7) and (IA9) give the required \(O_B(n_t)\) count. A sufficiently small \(B<-\overline R/2\) forces the degree increase when \(\overline R<0\). Conversely any alphabet with \(\mathcal C>d\log2\) has gap at most \(Bt\) for some fixed \(B\) by IC2. Finally if \(n(t)/n_t\to\infty\), decrease \(\delta/t\) sufficiently slowly to zero to fit that budget and retain \(\delta\ge t^2\). This proves the last assertion of IA. The long decoder is only used to estimate information. The likelihood rule is a memoryless finite alphabet on the current smooth point at each positive tick.


## 7. Quantitative window of the result

A choice of a slightly longer taper gives a quantitative statement. Uniformly for \(t\downarrow0\),
\[
       \sup_P\mathcal C(P)=G_t+O(t^{4/3})
                 =d\log2-\tfrac12\overline R\,t+O(t^{4/3}).     \tag{IQ1}
\]
The supremum is over finite sensor alphabets. If \(t^{4/3}\ll\epsilon(t)\le t\), with \(\ll\) here meaning \(t^{4/3}/\epsilon(t)\to0\), the least alphabet size for \(\mathcal C(P)\ge G_t-\epsilon(t)\) is
\[
             \asymp \left(\frac{\log(1/\epsilon(t))}
                                         {\epsilon(t)}\right)^{d/2}.       \tag{IQ2}
\]
In particular the constants can be taken uniform in this window once the lower ratio is sufficiently small.

Here are the error details. Choose \(m=\lceil t^{-2/3}\rceil\) in §§2–4. When estimating the mean variation of any smooth coefficient \(b_z(x)\) between the anchor and the starting point of the \(j\)-th step in (IC11)–(IC13), use \(K_{(j-1)t}b_z\) at the initial position. The difference from \(b_z(z)\) is \(O(mt)\) for the original anchor, by the integrated heat equation. Using a resampled anchor before perturbations adds \(O(\delta)\) in §6, again \(O(mt)\). This uses bounded derivatives of the coefficient uniformly in \(z\). Terms whose initial coefficients are constant on the anchor neighborhood, in particular the leading \(2dt\) of (IC11), instead have errors smaller than any fixed power by the high distance moments. In (IC10) the normalized error after division by \(t\) is therefore
\[
        O(m^{-2}+t(mt+t+m^{-1})),
\]
before resampling. The terms are the taper normalization, the spatial coefficient variation and the remainder in the alternating operator expansion. In (IC13), (IC15) and the Jacobian Taylor error from (IC16) the cost is \(O(t^2+mt^2)\). Exceptional sets can use any sufficiently high fixed moment, leaving their logarithmic losses smaller than the displayed power. The estimates of §6.2 add \(O(\delta^2/t)\). For the original \(t^5\) sensors the direct squared-error comparison is negligible as well. Finally the two-term parametrix in BQ §18.1 bounds its entropy remainder by \(O(t^{3/2}(1+|\log t|))\). These bounds prove (IQ1) and replace the \(o(t)\) in (IA9) by \(O(t^{4/3})\).

For (IQ2) take \(\delta=c\sqrt{t\epsilon(t)}\) with a small fixed \(c\) and use (IA7). In this range \(\log(1/\epsilon)\asymp\log(1/t)\), so the reset count stays within the same order. For necessity put \(B=\epsilon(t)/t\) in (IA4). The term \(t^{1/4}\) there is smaller than \(\sqrt B\). This gives the reverse inequality.

The order \(t^{4/3}\) here is an error estimate, not a proposed next universal coefficient. At zero mean scalar curvature neither the first-order identity nor this error bound fixes the sign relative to the degree threshold.
