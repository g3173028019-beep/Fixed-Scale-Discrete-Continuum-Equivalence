# Independent review of the projection, synthesis and transverse-zero estimates

**Verdict.** I found no blocking error in [OC](general_operator_cut.md), [OS](general_operator_stable.md) or [RS](general_regular_simple.md). The starting radius in OC may depend on the filtration. The uniform radius in OS is for centers satisfying its mass threshold and for one fixed comparison. OS uses the **reached** space, generated from the unit under the stated operators. The abstract reducing-space hypothesis of OC alone would not justify that generation step. RS gives analytic recovery at a transverse zero, without requiring uniform preimage bounds across different admissible heat vectors.

## 1. The narrow spectral window in OC

Write \(A_i=M_{f_i}\), and set
\[
 B^2=\sum_i\|A_i\|^2,\qquad D^2=\sum_i\|L f_i\|_\infty^2 .
\]
The immersion bound on real tangent vectors holds for the complex gradient norm too, by applying it separately to real and imaginary parts. For a unit vector in the window of (C5), the square root of the second moment satisfies
\[
  \left(\int s^2\,d\mu_v\right)^{1/2}
      \ge 2\sqrt\kappa\sqrt{1-\epsilon/\sqrt\lambda}
                                    -D/\sqrt\lambda-B\epsilon .
\]
Indeed \((L-\lambda)A_i v=A_i(L-\lambda)v+(Lf_i)v-2\langle df_i,dv\rangle\). The last terms give the lower bound in the direct sum norm by immersion, and the first two terms give the two losses. In particular one may first restrict to all \(0<\epsilon\le\epsilon_1\) with a uniform positive lower bound on the second moment for all sufficiently large \(\lambda\).

The fourth moment is bounded uniformly on this range. The double commutator is of differential order at most two by cancellation of the third-order terms. In the norm of \((L-\lambda)^2A_i v\) it costs \(O(\|v\|_{H^2})=O(\lambda)\). The first commutator applied to \((L-\lambda)v\) costs \(O(\epsilon\lambda)\) by spectral localization of that vector in the same window, and the last term costs \(O(\epsilon^2\lambda)\). Squaring and dividing by \(\lambda^2\) gives the bound. These estimates use the smooth coefficients on the fixed manifold and require no information about the multiplicity in the window.

The signed first moment is \(O(\epsilon+\lambda^{-1/2})\), with the positive gradient-square term in its integration-by-parts identity. If \(m_j=\int |s|^j\,d\mu_v\), then
\[
                  m_1\ge m_2^{3/2}m_4^{-1/2},\qquad
                  m_2\le(m_0m_4)^{1/2}.
\]
Since \(m_0\le B^2\), these yield a fixed positive lower bound for \(m_1\) and a common upper bound for \(m_2\). Decrease \(\epsilon_1\) and increase the lower threshold of \(\lambda\) to make the modulus of the signed first moment at most half the lower bound for \(m_1\). Then the negative half-axis carries at least a quarter of that lower bound in absolute first moment. Deleting \((-\eta,0)\) loses at most \(\eta B^2\). Cauchy–Schwarz with the upper bound on \(m_2\) gives the positive mass in (C5). In particular the order of the choices does not introduce a dependence on \(v\) or the filtration.

## 2. Rayleigh quotients of complements and cubic accuracy

Since the step is an injective strictly decreasing function of the Laplacian in the spectral variable, a subspace reducing \(K\) also reduces all spectral projections of \(L\). An infinite-dimensional such subspace contains arbitrarily many independent eigenvectors. Taking a finite span of dimension greater than \(\dim E_R\) furnishes an admissible vector of finite energy in its complement. The infimum is attained by form weak compactness, Rellich compactness in \(L^2\) and closedness of the orthogonality conditions there. No regularity of the vectors spanning \(E_R\) is needed. A bounded sequence of these infima with radii tending to infinity would give a unit limit orthogonal to the dense union, so \(\Lambda_R\to\infty\) on each filtration.

For a minimizer \(u\) of the \(R\)-th complement, (C2) gives \(KA_i u\perp E_{R-1}\) by taking adjoints, including \(A_0=I\). Put \(\mu=\Lambda_{R-1}\). The positive part of \((\nu-\mu)e^{-2\tau(\nu-\mu)}\) is bounded by \(1/(2e\tau)\). On \(\nu\le\mu-t\) the negative part has magnitude at least \(t e^{2\tau t}\). Integration against the spectral measure of \(A_i u\) proves (C6) with the stated power and sign.

For the uniformity in (C3), suppose one can choose examples of such consecutive complements, even across different filtrations of the same system, with \(\lambda=\Lambda_R\to\infty\) and \((\lambda-\mu)/\sqrt\lambda\to0\). Fix any \(\epsilon'>0\). Eventually \(t=\mu-\lambda+\epsilon'\sqrt\lambda\ge\epsilon'\sqrt\lambda/2\). On the far left of the window, (C6) with \(i=0\) bounds the entire negative first deviation there by \(O_{\epsilon'}(\sqrt\lambda e^{-\tau\epsilon'\sqrt\lambda})\), using \(\nu\ge0\). The rest costs at most \(\epsilon'\sqrt\lambda\). Letting \(\epsilon'\) be arbitrarily small after the limsup proves the negative first deviation is \(o(\sqrt\lambda)\). The positive deviation is equal to it because the mean is \(\lambda\). For the fixed \(\epsilon\) of (C5), the spectral projection to that window therefore has norm tending to one. Normalizing it costs \(o(1)\) in \(L^2\). The vector-valued map into the low projections of the \(A_i\)'s has norm at most \(B\), so (C5) still supplies a fixed lower mass on \(u\). Applying (C6) now at \(\lambda-\eta\sqrt\lambda\) to each \(A_i u\) contradicts that mass. This argument rules out all sequences with large \(\lambda\) and vanishing relative increment. Thus the lower increment constant and its spectral threshold are uniform. Only the radius at which a filtration reaches that threshold can vary.

The increment inequality gives \(\sqrt{\Lambda_R}-\sqrt{\Lambda_{R-1}}\ge c/2\). After twice the starting radius one may use \(c'=c^2/16\) in the quadratic estimate, decreasing it if necessary. For \(m=\lfloor R/2\rfloor\), \(K^m\) sends the \(R\)-th complement to the \((R-m)\)-th complement. The argument for (C6) applies to every unit vector there with heat time \(m\tau\), since the heat output has finite energy. For \(a<c'/4\) the gap from \(aR^2\) to \(\Lambda_{R-m}\) is at least \((c'/4-a)R^2\). The exponent in the squared low-mass estimate is therefore of order \(-R^3\). Taking a square root and the adjoint gives precisely (C4). The final order \(R^d\) of the low-space dimension requires full reach for the whole-manifold Weyl asymptotic, as stated.

## 3. Stable descent and uniformity of the center cost in OS

If the first alternative of (S4) fails, the low tail below \(\lambda-e_0\sqrt\lambda\) has mass less than \(e_0/\sqrt\lambda\) and so costs at most \(e_0\sqrt\lambda\) in negative first deviation. The remaining negative side costs at most another \(e_0\sqrt\lambda\). Equality of the two deviations yields the outside-window mass bound \(4e_0/\epsilon\). For squared mass loss \(a_0<1\) under an orthogonal projection of a unit vector, the distance to its normalized projection is at most \(\sqrt{2a_0}\). Thus the combined low-projection norm of the multipliers decreases by at most \(B\sqrt{8e_0/\epsilon}\). Taking \(e_0<\min(\epsilon,\eta)\) sufficiently small gives the stated \(c_0/2\) lower bound on combined squared mass and then \(c_0/(2b)\) for one index. In either alternative one obtains mass at least \(c_2/\sqrt\lambda\) below \(t=\lambda-e_0\sqrt\lambda\).

The resulting lower norm \(c_2^{1/2}\lambda^{-1/4}e^{-\tau t}\) is at least \(e^{-C\lambda}\) above the fixed threshold. For \(t'=t+e_0\sqrt\lambda/4\), the positive tail beyond \(t'\) after applying heat contributes at most \(C\sqrt\lambda e^{-2\tau(t'-t)}\) to the normalized Rayleigh quotient above \(t'\). This is \(o(\sqrt\lambda)\). A descent step lowers the square root by at least a fixed positive amount, and at most \(C(1+\sqrt\lambda)\) steps are required. The sum of the intermediate Rayleigh quotients is at most \(C'(1+\lambda)^{3/2}\), yielding the stated retained norm. No eigenfunction projection is applied inside a descent step.

At the end of descent, the low-Rayleigh unit set in \(\mathcal H\) is compact in \(L^2\). The word span of \(A_iK\) from the unit is dense in the reached space because its closure reduces \(K\), and density of the restricted heat range makes it invariant under the \(A_i\). The converse inclusion follows from the defining invariances of the reached space. A finite subcover of the open nonzero pairings, with their positive lower bounds, yields a fixed finite list of adjoint words and a uniform \(\delta_0\). This is the step that needs reachability from the unit.

For the replacement of the constant, the number of distinct positive energies through \(\kappa t^{2/d}\) is at most the full Weyl count, thus at most \(t\) for small \(\kappa\) and large \(t\). The sum of absolute coefficients of \(p_t\) is bounded by
\[
             \prod_{\nu>0}\frac{1+e^{-\tau\nu}}{1-e^{-\tau\nu}},
\]
which is finite by the positive first gap and finite heat trace. The row norm is at most \(\pi_x^{-1/2}\), with its constant coefficient exactly one. This proves (S5). For instance, with \(\theta=1+2/d\), one may choose \(0<c<2\tau\kappa/32^\theta\) in (S1), since \(t=\lfloor R/16\rfloor\ge R/32\) for \(R\) large. Then the replacement error tends uniformly to zero at the admitted centers. After descent, the approximation is paired with a normalized low-Rayleigh vector acted on by a fixed final word of bounded norm. Its required error is a constant independent of the very small norm retained in descending from the initial energy.

For real \(a>0\) sufficiently small, the descent from \(3aR^2\) uses at most \(C_3(1+\sqrt{3a}\,R)\) letters. Together with the fixed finite word and \(2t\le R/8\), this fits inside \(R-\lfloor R/4\rfloor\) for all sufficiently large integers \(R\). Moving the scalar pairing to the chain uses \(p_t(P)\mathbf1_x/\pi_x\) followed by adjoints of the transferred \(P M_{g_i}\) words. Each adjoint \(M_{g_i}P\) moves support by at most one graph step. Its norm is at most \(\|g_i\|_\infty\) by stationarity and contraction. Thus the atomic test has norm \(O(\pi_x^{-1/2}\max(1,\max_i\|g_i\|_\infty)^R)\), absorbable in (S6). The proof does not require a finite lower bound on all masses at once.

## 4. Arbitrary inputs and the linear synthesis map

For a unit \(u\), put \(d_0=\|D_Ru\|\) and \(m=\lfloor R/4\rfloor\). In the nontrivial case \(d_0>e^{-\delta R^3}\), one has \(\|K^m u\|\ge e^{-m\tau a R^2}d_0\). The excess in the Rayleigh estimate above \(2aR^2\) is at most
\[
              (2em\tau)^{-1}
                     \exp(-2m\tau aR^2+2\delta R^3).
\]
For \(\delta<\tau a/8\) its exponent is at most \(-\tau aR^3/4+O(R^2)\), so the normalized vector qualifies for (S6). The support estimate needed to remove the \(m\) extra steps is exactly
\[
       \mathcal P_{x,R-m}P^m Uu
             =\mathcal P_{x,R-m}P^m\mathcal P_{x,R}Uu .
\]
By contraction the norm on the left is at most \(\|\mathcal P_{x,R}Uu\|\). Combining (S6) with the displayed lower bound on \(\|K^m u\|\) gives (S2) after absorbing \(e^{m\tau aR^2}\) into the cubic exponential. The case of smaller \(d_0\) uses the first term of (S2) directly.

To see exactly what the support-function argument provides, set \(\varepsilon_R=e^{-\delta R^3}\), \(M_R=\pi_x^{-1/2}e^{C R^3}\) and let \(\mathbb B\) denote the applicable unit ball. Inequality (S2) is the support-function comparison
\[
       D_R\mathbb B_\mathcal H
               \ \subset\ 
       \varepsilon_R\mathbb B_\mathcal H+
                         M_R U^*\mathcal P_{x,R}\mathbb B_{L^2(\pi)} .
\]
The right side is convex and weakly compact, so separation applies, taking real parts in complex spaces. Choosing the approximate preimages of an orthonormal basis separately and extending linearly gives an operator \(J_0\) of norm at most \(\sqrt m\, M_R\), with error \(\|U^*J_0-I\|\le\sqrt m\,\varepsilon_R\), now writing \(m=\dim D_R\mathcal H\). Weyl counting gives \(m=O(R^d)\) even on a proper reducing subspace. Therefore \(G=D_R U^*J_0\) is invertible on the low space for sufficiently large \(R\) with \(\|G^{-1}\|\le2\). For \(J=J_0G^{-1}\),
\[
        D_RU^*J=I,\qquad
        \|U^*J-I\|=\|(1-D_R)U^*J_0G^{-1}\|
                                \le2\sqrt m\,\varepsilon_R .
\]
This gives (S3), with no uncontrolled low component after the linear correction and no change in support. The polynomial losses are absorbed by decreasing \(\delta\) and increasing \(C\).

If every positive transition entry has a common lower bound \(\epsilon_0>0\), reversibility gives both orientations of each support edge. Along a path of length at most \(D\), stationarity then gives \(\pi_x\ge\pi_o\epsilon_0^D\). Thus the mass condition follows for all such sites from \(R\ge C_o(1+D)^{d/(d+2)}\), since its power \(1+2/d\) is then at least a fixed multiple of \(1+D\). This yields \(2/3\) as the radius exponent when \(d=4\).

## 5. Recovering coefficients at a transverse common zero

Use the sign convention and the interior bound (HA8) from [HA](lead_analytic.md). One may take a real or imaginary component of \(u\) with nonzero gradient. The corresponding products by real coordinates and their pairwise products remain heat vectors on the full smooth space. After a permutation \(\partial_{t_1}u\ne0\), so \(x_1=u,\ x_i=t_i\) for \(i\ge2\) gives a smooth chart. The inverse \(t_1=\varphi(x)\) has \(\partial_1\varphi=1/\partial_{t_1}u\), nonzero on a sufficiently small closed ball. This ensures a bounded reciprocal in (R2), without presupposing any analytic coordinate change.

Directly expanding the products gives
\[
  t_i L(t_j u)+t_jL(t_i u)-L(t_i t_j u)-t_i t_jL u
                                   =2u\langle dt_i,dt_j\rangle .
\]
In the new chart this gives (R1) for \(i,j\ge2\). Also \(2C_i=\lambda_i t_i u+t_i L u-L(t_i u)\) gives \(C_i=\langle du,dt_i\rangle\). Hence \(a^{1i}=C_i\) for \(i\ge2\) and \(C_1=a^{11}\partial_1\varphi+\sum_{j\ge2} C_j\partial_j\varphi\), proving (R2) with its stated sign. In one dimension the tangential array is empty and only this last formula is needed.

The numerator \(B\) of (R1) vanishes along the full local slice \(x_1=0\) by the identity before division. A ball centered at \(x(p)=(0,x'(p))\) stays invariant when \(x_1\) is contracted toward zero. Thus
\[
       \partial^\alpha(B/x_1)(x)
          =\int_0^1 \theta^{\alpha_1}
                          \partial^{\alpha+e_1}B(\theta x_1,x')\,d\theta .
\]
The boundary distance at every evaluation point of the integrand is at least \(\delta(x)\). Exactly one spatial derivative is lost, uniformly in the differentiation order. This division is along a smooth coordinate hyperplane, so it requires no analytic division theorem at this stage.

## 6. The weighted induction in RS

The overlapping list \(V_\ell=(L^\ell Y,L^{\ell+1}Y)\) is essential. The formulas for the principal coefficients and the drift use \(V_0\) and at most one spatial derivative of \(V_0\) after the integral division. For each fixed \(j\), splitting heat time in half gives
\[
                  \|V_\ell\|_{C^j}\le C_j H_0^\ell(\ell+1)!
\]
on the closed ball, for one \(H_0\) independent of \(j\). The changed smooth coordinates affect \(C_j\), which need not be uniform in \(j\). Choose \(H>H_0\) once to absorb the shift in \(\ell\). This fixes finite bounds through order two by choosing \(M\), independently of \(A\). It also ensures that for each fixed \(k\) the supremum \(D\) of the ratios at order \(k+1\) is finite over **all** tower levels before trying to bound it by one. No unproved quantitative control of the \(C_j\)'s is used in passing to this supremum.

In the proof of (R5), when \(s\) derivatives of a product are distributed among \(r\) differentiated factors, the distance powers add to \(s-r\le s-1\). The powers of \(A\) add to at most \(\max(s-2,0)\), including the boundary cases \(s=1,2\). Factorials cancel the product-rule multinomial coefficients. The convolution of the remaining \((j+1)^{-4}\) weights is bounded by a fixed multiple of the same weight for the fixed number of factors. At order \(k+1\) no product can have two derivatives of that top order, so the extra cost is at most \(\max(1,D)\). Applying (R3) shifts the derivative index by one. The new weight is legitimate because \((s+1)!/(s+2)^4\le s!/(s+1)^3\) and the corresponding power is \(A^{s-1}\) for \(s\ge1\).

The spatial derivatives of \(\partial_j\varphi\) use precisely the same shifted bounds. For the reciprocal of \(\partial_1\varphi\), isolate the undifferentiated denominator times the highest derivative of its reciprocal. The other endpoint term is linear in the highest derivative of the denominator with a fixed zero-order reciprocal norm. In all internal splits of positive derivative orders the total exponent of \(A\) is \(s-2\) instead of \(s-1\). The convolution with exponent three is summable uniformly in \(s\). Taking a reciprocal estimate constant twice the endpoint cost and then choosing \(A\) sufficiently large absorbs every split term. At order \(k\) of the shifted estimate only the endpoint can involve \(D\). This proves the claimed uniform \(C'_0\) in (R5).

The local gradient estimate (HA8) applies to each ordered derivative \(D^k V_\ell\). Its constant is fixed by the ellipticity and smooth coefficient norms on the chart, since under rescaling the drift gains the radius factor. On the ball of radius \(\epsilon\delta(x)/(k+1)\), the ratio of distances to the power \(k+1\) is at most \((1-\epsilon/(k+1))^{-k-1}\), uniformly bounded for \(\epsilon\le1/4\). Multiplication of the estimate by \(\delta(x)^k\) gives the leading term \((k+1)U_{\ell,k}/\epsilon\). In a second-order commutator with \(s\) differentiated coefficient slots the total distance exponent is \(s+(k-s+2)-1=k+1\), exactly supplied by the extra factor of the radius. The drift only needs exponent \(k\), while the tower shift \(U_{\ell+1,k}\) needs \(k-1\). Both fit since \(\delta\le1\). The choices of differentiated slots have multiplicity \(\binom{k}s\), with the fixed coordinate sums contributing only dimension constants.

For \(k\ge2\), divide (R6) by the intended bound at \(k+1\). The first term uses \((k+1)/(k+1+\ell)\le1\), and the tower term uses the exact equal factorials \((k+(\ell+1))!=(k+1+\ell)!\). Both gain \(A^{-1}\), and the shift term costs \(H\). At \(s=1\) the principal coefficient estimate \(C_1\) is already fixed and the derivative of \(V_\ell\) can be of order \(k+1\), giving at most \(C\epsilon D\). Starting at \(k=2\) prevents this from being a product of two unknown top estimates.

For \(2\le s\le k\), put \(j=k-s+2\). The coefficient and tower exponents add to \((s-1)+(j-2)=k-1\), as required. The factorial ratio
\[
           \frac{k!}{(k-s)!}\frac{(j+\ell)!}{(k+1+\ell)!}
                         \le\frac{j(j-1)}{k+1}
\]
is largest at \(\ell=0\). The residual weight sum is bounded explicitly by
\[
   \sum_{s=2}^{k}
     \frac{j(j-1)(k+2)^4}{(k+1)^2(s+1)^3(j+1)^4}
       \le 8\sum_{s\ge2}(s+1)^{-3}
                 +\frac{12}{k+1}\sum_{j\ge2}(j+1)^{-2}\le3 .
\]
For the first part use \(s\le k/2\), hence \(j+1\ge(k+2)/2\). For the second use \(s>k/2\), hence \((k+2)/(s+1)\le2\). The drift estimate uses one fewer derivative with \(w(j-1)/w(j)\le16\) and no larger power of \(A\), even for \(j=2\). Since \(j\le k\), the only remaining unknown top bound is in the coefficient with \(s=k\), multiplying a known second-order term. Thus the full induction gives
\[
                      D\le C_1\big((\epsilon A)^{-1}+
                             \epsilon H/A\big)+C_2\epsilon\max(1,D)
\]
with constants independent of \(k,\ell,D\) and all sufficiently large \(A\). Choosing \(C_2\epsilon\le1/4\), then the first term at most \(1/4\), yields \(D\le1\) uniformly. This verifies that the single derivative lost at the common zero is recovered.

The factorial estimates for \(V_0\) on compactly contained balls now imply analyticity. The numerator of (R1) has no constant term in \(x_1\) in its local analytic expansion about any point of that zero slice, so analytic division extends the cometric there. The other reciprocal denominator stays away from zero. The coordinate map \(x\mapsto(\varphi,x_2,\ldots,x_d)\) is now analytic with invertible differential, proving analyticity in the specified observed coordinates. Together with HA this proves the zero-first-jet conclusion at a nonanalytic point. It does not assert regularity at a multiple common zero.
