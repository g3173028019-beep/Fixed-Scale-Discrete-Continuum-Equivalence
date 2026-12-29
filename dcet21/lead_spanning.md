# The geometric obstruction needs only spanning vectors

## 1. From linear independence to a geodesic theorem

Use [V](lead_valence.md) with \(e=d\), so the maximum gradient rank is attained at just one point. Here is a weakening of the Parseval condition.

**Theorem SV.** At every reached energy choose any spanning family. Suppose that for each \(f\) in the gradient algebra \(\mathcal A\), multiplication of each of its vectors by \(f\) involves at most \(K_f<\infty\) energies, uniformly in the level and vector. The vectors can be nonorthogonal and arbitrarily ill conditioned. Then V, conclusions 1 and 2, hold, with some finite uniform frequency bound per function. The analytic quotient and aspherical rigidity of [AQ](lead_analytic.md) and [AT](lead_lifts.md) follow. It is enough to have uniformly bounded spectral counts on a spanning family separately for each function, with finite spectral support for multiplication by each original letter on all finite spectral inputs.

This version matters when inspecting transition directions, as in [UG](unbounded_new_gram.md). No lower bound on the size of a nonzero overlap is involved. The proof uses the block rank observation of [AH, Section 4](../dcet2/audit_hankel.md). It uses time translates rather than a determinant of derivatives. For a single \(f\) one can also conclude that almost every geodesic has a trigonometric restriction, without any prior analytic assumption on the source.

## 2. The operator rank bound

Fix \(f\in\mathcal A\) and put \(K=K_f\). The conclusions on finite spectral sums and the sigma field in V §2 use spanning only. Thus we have a fixed tuple \(u=(u_1,\dots,u_d)\) of gradient expressions with \(a=\det\Gamma(u,u)>0\) almost everywhere, and smooth functions of these expressions lie in \(\mathcal H\). Each \(M_f\) preserves the reached space. Work in the complexification. For the proof only set
\[
   B_t(h)=e^{it hL/2}M_f e^{-it hL/2},
      \qquad E_h=\mathbf1_{[0,E h^{-2}]}(L)\Pi_{\mathcal H},\qquad h>0 .
\]
For any fixed finite list \(t_1,\dots,t_N\) of real numbers, of either sign, put
\[
                   Q_h=(B_{t_i+t_j}(h))_{i,j=1}^N .
\]
For a chosen input vector \(v\) at energy \(\lambda\), the outputs of the \(N\) columns on the same \(v\) are combinations of just the vectors
\[
              (e^{it_i h(\mu-\lambda)/2}\Pi_\mu M_f v)_{i=1}^N .
\]
At most \(K\) are nonzero. Choosing a basis from the family separately on each energy yields
\[
     \operatorname{rank}(Q_h E_h^{\oplus N})\le K\,\operatorname{rank}E_h
                          \le C_E K h^{-d}\quad (0<h\le1).          \tag{SV1}
\]
The constant is independent of \(N\) and of the auxiliary times. These are identities and estimates on a single fixed generator. No additional observation time, especially no imaginary or negative observation time, is required.


## 3. Testing a phase box at a regular point

Choose a point of the nonvanishing locus. Write \(y=u\) on an inverse coordinate sheet. Use a compactly supported smooth amplitude \(\chi(u,a)\), identically one on a smaller patch of this sheet, zero when \(a<\epsilon\). Cover its support by finitely many inverse coordinate charts as in V. Take a fixed open box \(U\) in the smaller patch in \(y\)-coordinates, and a bounded open frequency box \(V\). Choose \(E>0\) larger than \(|\sum_j \xi_j du_j|_g^2+1\) at all points of the compact support and \(\xi\in\overline V\).

For \(b=\sqrt h\) take disjoint \(y\)-cubes of side \(b\) inside \(U\) from a mesh with lower corners \(y_\nu\). For lattice frequencies \(\xi_k=2\pi b k\) in \(V\) put
\[
 w_{\nu k}(z)=\chi(u(z),a(z))\,b^{-d/2}\,
           \psi\left(\frac{u(z)-y_\nu}{b}\right)
                 e^{i\xi_k\cdot(u(z)-y_\nu)/h},
\]
where \(\psi\) is a smooth nonzero function supported compactly in the interior of the unit cube. They are reached, have norms bounded above and below by positive constants, and have a common Bessel bound. Indeed on every chart the volume density in the indicated coordinates is bounded above, disjointness handles different cubes, and Parseval in the scaled unit cube handles different \(k\)'s. On the selected sheet the same estimates give a positive lower norm even for the truncation of each vector to that sheet.

Let \(G^t\) be the kinetic geodesic flow on \(T^*M\), \(\pi\) the base map and \(z_\nu\) the chosen point above \(y_\nu\). Set
\[
   C(y,\xi)_{ij}=
    f\big(\pi G^{t_i+t_j}(z(y),\textstyle\sum_l \xi_l\,du_l(z(y)))\big).
\]
For each fixed \(N\) and time list, the action of \(Q_h E_h^{\oplus N}\) on \(w_{\nu k}\otimes c\), followed by spatial restriction to the selected sheet within a slightly larger open patch, differs in norm from the corresponding restriction of \(w_{\nu k}\otimes C(y_\nu,\xi_k)c\) by \(o(1)\|c\|\), uniformly in this mesh. We record details to avoid any need for a projection to just one sheet on the reached side.

On each sheet the packet, after a fixed smooth partition of unity, is concentrated at the covector given by \(\xi_k\) in that sheet. Multiplication by \(u_i-y_{\nu,i}\) and the operator \(hD_{u_i}-\xi_{k,i}\) both give \(O(b)\) errors in every fixed semiclassical Sobolev norm, by direct differentiation, \(D=-i\partial\). For a smooth compactly momentum-supported symbol its operator differs on this packet from multiplication by the central symbol value by \(o(1)\) in norm. Indeed subtract the value on the packet and factor the difference by position and momentum differences with bounded smooth symbol coefficients using the first-order Taylor formula on a slightly larger compact box. Commuting a factor to the right costs \(O(h)\) by the product rule. A momentum cutoff equal to one on the box costs \(o(1)\) by the same derivative estimates or Fourier tail estimates. These are the local product and boundedness statements of the [semiclassical calculus](https://www.math.u-bordeaux.fr/~pthieull/Recherche/KamFaible/Publications/Anantharaman2010_03.pdf#page=16).

In particular \(E_h w_{\nu k}=w_{\nu k}+o(1)\). To see this without a sharp-cutoff symbol assertion, work on each partition piece before reassembling. On a single inverse chart, \(h^2 L\) acts to \(O(b)\) in norm like multiplication by the central scalar \(|\xi_k|^2\) for that chart's metric, which is below \(E\) with a uniform gap. The spectral theorem bounds the high-energy norm of that piece by \(O(b)\). Sum over finitely many pieces, and use that the whole packet is reached. Charts may be chosen with slightly larger relatively compact domains of inversion containing the support of their partition function, so all central values in use are defined.

For \(B_t(h)\) one may cut off in kinetic energy at a value larger than \(E+1\) on both sides of \(M_f\). Equivalently, use compact momentum cutoffs equal to one on a neighborhood of the compact kinetic region before and after the Schrödinger evolution. Their omitted terms on the evolved packet are \(o(1)\) by the fixed-time Egorov formula applied to the cutoffs and their squares, using preservation of the central kinetic energy. The compactly supported observable between the cutoffs has transported symbol as displayed by [Egorov, equation (4.6)](https://www.math.u-bordeaux.fr/~pthieull/Recherche/KamFaible/Publications/Anantharaman2010_03.pdf#page=16). One may also use a smooth compact spectral cutoff of \(h^2L\), which commutes with the evolution. For the operator-norm estimate with a cutoff on the left, the omitted part after \(M_f\) is \(o(1)\) on a packet microlocalized inside a nested smaller cutoff, by multiplication of disjointly supported symbols. The preceding packet computation proves the claimed norm approximation on the selected sheet. The other sheets have disjoint centers from this sheet where \(\chi\) is active, uniformly on the smaller compact box by local invertibility and compactness. Only the input to the spectral projection had to be reached.


## 4. Integrating the rank

Let \(R_h\) denote orthogonal projection onto the spatially restricted range of \(Q_h E_h^{\oplus N}\) in the vector-valued space of the selected patch. At every mesh point take the left singular vectors of the numerical matrix \(C\) for singular values \(>\epsilon\). Tensor them with the restricted packet. Each of these vectors has norm bounded below independently of \(N\) and has distance \(o(1)/\epsilon\) from the range, by applying the preceding approximation to a right singular vector and dividing by its singular value. The resulting test family is Bessel with bound independent of \(N\). Indeed the left vectors at each individual packet are orthonormal, so sum their squared coefficients first and bound by the vector norm, then use the scalar Bessel bound per component. Thus the sum of squared projected norms is at most a fixed constant times the rank in (SV1). This is the step avoiding any condition number loss.

After multiplying by \(h^d\) and taking a lower limit, the grid sum over singular values \(>\epsilon\) bounds its corresponding integral up to the fixed factor \((2\pi)^{-d}\), by lower semicontinuity and approximation from below. Letting \(\epsilon\downarrow0\) gives
\[
                 \int_{U\times V}\operatorname{rank} C(y,\xi)\,dy\,d\xi
                                  \le C_{U,V} K .                \tag{SV2}
\]
The right side does not depend on the number or the sizes of the auxiliary times. Constants in the norm approximations could depend on both because the limit was taken at each fixed list.

Take nested finite lists exhausting the rational numbers. Monotone convergence implies that the infinite matrix has finite rank for almost every state in the box. By continuity the matrix with all real shifts has that same finite rank there. Its rank is the dimension of the span of translates of the geodesic signal. Indeed independence of finitely many functions is witnessed at finitely many evaluation points. A finite-dimensional translation-invariant space of bounded continuous functions carries a continuous group of linear isometries in the supremum norm, since the topology on the space is detected by finitely many evaluations. Averaging an inner product over the compact closure of the group and diagonalizing the commuting unitary matrices yields a finite sum of real-frequency exponentials for that signal. Cover the regular locus and momentum fibers by countably many such boxes. The conclusion holds almost everywhere on \(T^*M\).

## 5. Promoting almost-everywhere finiteness to a uniform theorem

Write \(H_j(x,v)\) for the size-\(j\) leading determinant of initial geodesic derivatives of \(f\). It is polynomial in \(v\) at each \(x\). At almost every fixed \(x\), almost every \(v\) gives a finite exponential sum. The sets where all \(H_j,\ j>k\), vanish, over integers \(k\ge1\), therefore cover almost all the fiber. At least one has positive measure. Its polynomial equations vanish on that entire fiber. This does not yet prove a trigonometric formula for exceptional velocities.

A uniform bound follows by moving the origin. For some \(k\) the set \(A\) of base points where all these polynomial equations vanish identically in velocity has positive volume, by countable union. Almost every geodesic in phase space has a finite trigonometric expansion. For such an orbit, the largest leading determinant nonzero at any time is exactly the number of terms, by Vandermonde factorization. If it passes through \(A\), it has at most \(k\) terms. We now propagate this to all base points without assuming that \(A\) contains an open set.

The condition on initial derivatives is measurable. Choose a compact positive-measure subset \(A'\subset A\). For almost every pair of endpoints \((x,y)\) with \(y\in A'\), there is a good finite-frequency geodesic from \(x\) to \(y\). Indeed the smooth map \((x,v)\mapsto(x,\exp_x v)\) between spaces of dimension \(2d\) is onto, and sends the null set of exceptional initial conditions to a null set by local Lipschitz continuity on countably many compact charts. Thus for almost every \(x\) a positive-measure set of velocities ends in \(A'\) and has at most \(k\) terms. Its measure is positive since a null velocity set also has null image under \(\exp_x\). Polynomiality then gives \(H_j(x,v)=0\) for all \(v\), \(j>k\), at almost every \(x\). Continuity extends this to every initial condition. Applying the leading-minor argument of DR on every complete geodesic proves that every restriction is a trigonometric sum with at most \(k\) terms. The argument handles zero signals as well.

Now V §3 gives algebraic rank \(d\) and the regular-patch algebraicity. [AQ](lead_analytic.md) and [AT](lead_lifts.md) use only the finite spectral support and the frequency conclusion just established. This proves SV.

The proof of Section 5 has a useful independent consequence. For any smooth function on any closed connected Riemannian manifold, a finite trigonometric expansion on almost every geodesic implies a uniform finite term bound on every geodesic. The same is true under a residual assumption by replacing the measure argument with Baire on the phase space, then using the open base patch on which all sufficiently large leading minors vanish identically. In that case for a generic origin the residual family of good velocities meets the open set of velocities ending on that patch densely there, by the category theorem for products in local tangent charts. Polynomiality and continuity finish as before.
