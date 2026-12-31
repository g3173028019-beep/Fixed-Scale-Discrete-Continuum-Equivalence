# Where the lost dimension goes

A forecast of one sign can have a smooth-looking interval as support while still losing information about the past. We compute the Hausdorff dimension seen by **two** future signs and by the entire predictive state. One recovers the missing dimension at a slower rate governed by a second harmonic. The proof combines the scalar projection, conditional information and an upper estimate in the full Hilbert space.

## 1. Statement

Use the torus cosine and the scaled parameter window of [Theorem 15](overlap-law.md), with fixed sufficiently small \(\epsilon>0\) and \(|\rho|\le1\). Write \(z\) for the infinite past. Let \(V(z)=1+\epsilon v(z)\) be its predicted density, with Hilbert distance in \(L^2\). This distance follows from observed words by (18) and uniform forgetting. For \(j\ge1\), let \(\Pi_j(z)\) denote the probability vector of the next \(j\) signs, in ordinary Euclidean distance. Its coordinates are bounded linear functionals of \(V(z)\). Use the log contractions \(\phi,\xi\) of [the dimension argument](dimensions.md) and [the exterior-square argument](typical-update.md). Their stationary negative means are \(\chi,\chi_2\), with \(\chi_2>\chi>0\). Denote sign entropy by \(h\). Put
\[
    D_{\rm lift}=
    \begin{cases}
       S,&\mathcal P(\phi)\le0,\quad \mathcal P(S\phi)=0,\\
       1+u,&\mathcal P(\phi)>0,\quad \mathcal P(\phi+u\xi)=0 .
    \end{cases}                                                    \tag{46}
\]

**Theorem 21.** For Lebesgue-almost every parameter in the window the sets of all \(\Pi_j(z)\), \(j\ge2\), and of all \(V(z)\) have the same Hausdorff dimension \(D_{\rm lift}\). Their stationary laws are exact dimensional with common dimension
\[
                 \min(1,h/\chi)+\frac{(h-\chi)_+}{\chi_2}.          \tag{47}
\]
The two formulas are upper bounds for every parameter, with the measure statement interpreted as an almost sure upper local bound. In particular when the scalar law is absolutely continuous above \(\rho_M\), the true predictive state typically has **noninteger dimension above one**. Two-sign equality of dimensions does not imply two-sign injectivity: at the root touching parameter the latter fails, while three signs identify every past throughout this window.

For \(A=2\rho-1/30,\ B=3-1/5+1/252\), define \(g(x)=\min(x,0)+\max(x,0)/4\). To leading order the support dimension and stationary dimension in this theorem are respectively
\[
       1+\frac{g(A)}{\log 2}\epsilon^4+O(\epsilon^6),\qquad
       1+\frac{g(A-B/2)}{\log 2}\epsilon^4+O(\epsilon^6).
                                                                    \tag{48}
\]
Above the scalar saturation threshold only one quarter of the previous slope survives. The factor \(1/4\) is the ratio of the first two positive cosine energies.

## 2. A long direction and a thin remainder

For a prefix \(w\) of length \(n\) choose any \(z\in[w]\) and set
\(a_w=\exp(S_n\phi(z)),\ b_w=\exp(S_n\xi(z))\).
Bounded distortion makes each choice equivalent up to a uniform factor. The image in \(L^2\) of the entire cylinder lies within \(C b_w\) of a segment of length \(C a_w\). To see this, take the derivative \(P_n\) of the full normalized state map \(F_w\) at the state of the fixed older tail. Its action on \(e_1\) has first component comparable to \(a_w\). Its norm is \(O(a_w)\), and its exterior-square norm is \(O(a_w b_w)\).

For the norm estimates, use the invariant slopes in either space to change coordinates at the successive states. The basis change sends the top unit vector to the corresponding slope vector with first component one and fixes its complement. The resulting block matrices are upper triangular, with positive top scalar \(c\), bounded upper-right block, and lower-right norm at most \(\kappa c\) for some \(\kappa<1\), by the strict unperturbed gaps. The norms of the changes and their inverses are uniformly bounded. Dividing each triangular matrix by its own \(c\), the upper-right sums of their products are bounded by a geometric series. Thus the norm is at most a constant times the product of the top factors, giving the two claims. The first component on \(e_1\) itself is comparable to the top product because the initial slope discrepancy decays geometrically.

For any difference from the reference state, the exact projective identity (T6) in its vector form gives the output difference as \(P_n\) on the input difference, times a scalar bounded uniformly above and below. The component perpendicular to \(P_n e_1\) is bounded by \(C\|\bigwedge^2 P_n\|/\|P_n e_1\|\le C' b_w\). This proves the cylinder estimate, also after the fixed affine change to \(V\).

Every cylinder is consequently covered either by one ball of radius \(C a_w\) or by \(O(a_w/b_w)\) balls of radius \(C b_w\), even in the infinite-dimensional Hilbert space. The pressure sums for these two covers give (46) as an upper bound. For the stationary measure take typical cylinders of length \(n\) with sign mass at least \(e^{-n(h+\eta)}\) and both exponents within \(\eta\) of their means. At most \(e^{n(h+\eta)}\) occur. The two covers respectively give upper local dimensions at most \(h/\chi\) and \(1+(h-\chi)/\chi_2\). In detail, a cover by \(e^{n(c+O(\eta))}\) balls of common radius \(O(e^{-n(\lambda-\eta)})\) loses only summably small mass on throwing out balls of mass less than \(e^{-n(c+C\eta)}\) for sufficiently large \(C\). Enlarge surviving balls by a factor two about each covered point. Almost every past is eventually typical, and consecutive resolution radii have bounded ratio. Take \(\eta\downarrow0\) and use the smaller bound. The same conclusions hold under each finite prediction map.

## 3. Matching lower dimensions by conditioning

If \(S\le1\), projection to the first probability and (32) give the lower bound on the set for almost every parameter. The same argument applies to the stationary local dimension for \(h\le\chi\).

A useful generality of [Theorem 17](fiber-information.md) is that its proof of (41) works for any analytic family of Hölder Gibbs probabilities with \(h_\nu>\chi_\nu\). The argument uses the cylinder derivative bound, the strict pressure inequality (43), and the same transversality (36). The normalization by the transfer eigenfunction there applies to any such family. We use it both for the stationary family when supercritical and for the equilibrium of \(\phi+u\xi\) when \(S>1\). For the latter,
\[
          h_\nu=\chi_\nu+u\chi_{2,\nu}>\chi_\nu
\]
by the variational identity. The root \(u\) depends analytically on the parameter locally by strict negativity of \(\xi\), and the slope proof gives the required analytic Hölder dependence of \(\xi\) also on the exterior square. The projected first forecast has an absolutely continuous law for almost every such parameter.

Given the first forecast, the conditional updated forecast after a hypothetical plus has local dimension
\((h_\nu-\chi_\nu)/\chi_{2,\nu}\), by (41) and (U4). This step depends only on the symbolic law used to sample pasts: (U4) is a deterministic estimate on any two equal-forecast pasts with a nonempty common prefix. Apply it on each newest-sign class and then mix the two conditional measures. The hypothetical update is a Lipschitz function of \(\Pi_2\), obtained by dividing the next two-plus probability by the current plus probability, uniformly bounded away from zero.

For completeness let \(s<(h_\nu-\chi_\nu)/\chi_{2,\nu}\). In the plane of current and updated forecasts, take the disintegration over the first coordinate. Restrict to successively larger sets where the base density is at most \(M\) and conditional balls about their points have mass at most \(M r^s\) for \(0<r<1/M\). These sets exhaust full mass by conditional exact dimensionality. In any small plane ball the length available on the first axis is at most \(2r\). Within each nonempty restricted slice its mass is bounded by \(M(2r)^s\) by choosing a restricted point as center. This bounds the restricted mass by \(C_M r^{1+s}\). Differentiation in the plane passes the lower local bound to the whole measure. Let \(s\) increase to the conditional dimension. Projection from \(V\) or from \(\Pi_j\) for \(j\ge2\) to this pair is Lipschitz, so all these laws have at least the indicated lower local dimension. Taking the equilibrium law for the set yields \(1+u\), and taking the stationary law yields (47).

Finally (33), the pressure derivative \(\int\xi=-4\log2+O(\epsilon^2)\) in the relevant equilibrium laws, and \(\chi=\log2+O(\epsilon^2)\) give (48). The piecewise function \(g\) is Lipschitz, so the remainders remain uniform even across the changes of formula. This completes the proof.
