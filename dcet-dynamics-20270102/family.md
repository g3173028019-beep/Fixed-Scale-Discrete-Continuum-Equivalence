# Can a cyclic heat law have a continuous family of geometries?

## 1. A codimension-one obstruction

**Theorem FC.** Let \(M\) be a closed connected ordinary Riemannian heat model with smooth likelihoods and full word span at one positive tick. Suppose \(\pi:M\to X\) is a Riemannian submersion onto a closed manifold with one-dimensional fibers, the likelihoods are basic, and their gradient algebra separates points of \(X\). Then **every** cyclic closed connected ordinary smooth heat model with the same stationary word law at the same tick and continuous likelihoods is uniquely marked isometric to \(M\). The competitor has no prescribed dimension, base map or fiber assumption. The source fibers may be disconnected.

In particular infinitely many cyclic geometries cannot arise in this regular codimension-one class. The argument needs neither a distinguished nonvanishing vertical bracket nor a priori knowledge of the intertwiner. The surviving ambiguity in [TS](check-dual.md) uses fibers of dimension at least two.

### 1.1. Operators on a single fiber

The word isometry and gradient argument of [TDm §4](check-dual.md) applies before using any projective fields. Briefly, summing letters gives integer gaps. Positive fractional powers follow from polynomial approximation and spectra in \([0,1]\), and coalescence follows by injectivity of the heat operator. Reversal computes word inner products. Cyclicity on both sides gives a real unital unitary \(J:L^2(M)\to L^2(N)\) intertwining the heat, generators and likelihood multipliers. Elliptic regularity gives a smooth-function isomorphism, so the competitor likelihoods are smooth. The common full spectrum forces equal dimensions by the Weyl exponent. The double commutator for gradient pairings gives intertwining for the whole gradient algebra. Equality of joint distributions, full support and separation recover a continuous map \(\pi':N\to X\) and \(J M_{h\circ\pi}=M_{h\circ\pi'}J\) for all continuous \(h\). Applying this to \(1\) and smooth base coordinates, then taking gradient pairings, makes \(\pi'\) a Riemannian submersion. Both maps push their probability volumes to the same base probability.

Each fiber is a finite disjoint union of circles. Coarea gives its conditional probability as normalized induced arclength, depending smoothly on the base. Localization by base multipliers yields a unitary \(J_x\) between the conditional spaces, and \((Jv)|_{N_x}=J_x(v|_{M_x})\) for **every** \(x\) and smooth \(v\). Indeed the fiberwise norm identities hold everywhere by continuity of integrals, so the restriction depends only on the input restriction. Extend any smooth fiber function smoothly to the total space using a local trivialization and cutoff. Applying the same argument to \(J^{-1}\) gives surjectivity and a smooth-function inverse.

Write \(\mathcal D_Z=Z+\operatorname{div}(Z)/2\) for the half-density derivative. For the horizontal lift \(\widetilde W\) of any base field the corresponding derivatives intertwine by \([\Delta,M_h]/2\) for gradients, then \(\mathcal D_{aZ}=a\mathcal D_Z+(Za)/2\) for base coefficients. This intertwining integrates by differentiation along flows. In particular for any base path \(\gamma:x\to y\), the horizontal transports \(F_\gamma:M_x\to M_y\) and \(F'_\gamma:N_x\to N_y\) give
\[
 J_x T_\gamma=T'_\gamma J_y ,
 \qquad T_\gamma v=(v\circ F_\gamma)
       \sqrt{\frac{F_\gamma^*\,d\mu_y}{d\mu_x}},
 \tag{F1}
\]
where \(d\mu_x\) is conditional probability. Use time-dependent base fields extending the path velocity and concatenate for piecewise smooth paths. In the total Jacobians the common base factor cancels by disintegration.

On a base chart take a local orthonormal frame \(e_a\) and set
\[
 B=\Delta-\sum_a\mathcal D_{\widetilde e_a}^{\,2}.
\]
We use a common local frame on each chart, with no invariance of the scalar term needed. Indeed \(\mathcal D_Z^2 v=\operatorname{div}((Zv)Z)+v\,\mathcal D_Z^2 1\). Thus \(B\) is the vertical Laplacian plus a real potential, since the complementary divergence is fiber divergence by coarea. It intertwines by the horizontal identity, localized to a smaller chart using cutoffs. Restricting and conjugating back to a fixed fiber \(x_0\), the operators
\[
       B_\gamma=T_\gamma B_yT_\gamma^{-1},
       \qquad B'_\gamma=T'_\gamma B'_y(T'_\gamma)^{-1}
 \tag{F2}
\]
intertwine under \(J_{x_0}\) for every path from \(x_0\). Their principal cometrics are the inverses of the transported metrics \(g_\gamma=F_\gamma^*g_{M_y}\), \(g'_\gamma=(F'_\gamma)^*g_{N_y}\). At the constant path the operators are \(\partial_s^2+V\) in component arclength, with \(V\) smooth and bounded.

### 1.2. Why any common fiber symmetry is fatal to cyclicity

This step holds for arbitrary fiber dimension. For the source put
\[
          K=\bigcap_{\gamma:x_0\to y}\operatorname{Isom}(M_{x_0},g_\gamma),
\]
including all endpoint choices. It is a closed subgroup of the compact isometry group at the constant path. All horizontal loop maps normalize \(K\), since precomposing the paths by a loop permutes their transported metrics. Hence \(K_x=F_\gamma K F_\gamma^{-1}\) is well defined at every endpoint, acts by isometries of its induced fiber metric and is carried to \(K_y\) by horizontal transport. Locally this family comes from a smooth family of paths. Averaging against its normalized Haar probabilities gives an orthogonal projection \(A\) on the total \(L^2\), smooth on smooth functions and commuting with base multipliers.

In detail, \(A\) commutes with ordinary horizontal derivatives \(\widetilde W\) because horizontal transport conjugates the groups and preserves Haar probability under that conjugation. It commutes with the intrinsic fiber Laplacian by the isometry property. For smooth \(u,v\), split the energy into its vertical and horizontal integrals. The vertical part is symmetric under passing \(A\) from one argument to the other by fiber integration by parts. The horizontal part has the same symmetry by commutation with the lifted derivatives and self-adjointness, using base partitions of unity. Thus \(A\Delta=\Delta A\), and \(A\) commutes with heat. It fixes \(1\), so cyclicity forces \(A=I\). A nontrivial action would move some point, and a smooth bump separating it from a translate would have a different average there and on an open set. Therefore
\[
                           K=\{1\}.
 \tag{F3}
\]
The same holds for the target. In particular no individual circle component admits a nontrivial common rotation for all the metrics \(g_\gamma\), since extending the rotation by identity on the other components would give an element of \(K\).

### 1.3. Aligning all transported metrics without a spectral simplicity hypothesis

Complexify the fiber Hilbert spaces. Use arclength \(s\) modulo \(L_i\) on the \(i\)-th component of the reference fiber, and similarly with \(L'_j\) for the target. Write \(a_i^\gamma(s)>0\) for the coefficient of \(\partial_s^2\) in \(B_\gamma\) on component \(i\). Thus \(g_\gamma=(a_i^\gamma)^{-1} ds^2\) there. A prime denotes target coefficients. We align these functions for **all** paths simultaneously.

Choose \(\lambda_\nu\to+\infty\) such that on each circle there is a frequency \(\lambda_{\nu,i}\in (2\pi/L_i)\mathbb Z\) with \(\lambda_{\nu,i}-\lambda_\nu=o(1)\), and the same for all target circles. Indeed take a convergent subsequence of integer multiples of the vector of all \(L_i/(2\pi),L'_j/(2\pi)\) modulo one and take differences between far-apart terms. The offsets \(p\) below run over the union of all the fixed frequency lattices.

For each \(p\), form the normalized modes
\[
       u_{\nu,i,\sigma,p}(s)=c_i\exp(i\sigma(\lambda_{\nu,i}+p)s),
       \qquad \sigma=\pm1,\quad p\in (2\pi/L_i)\mathbb Z,
\]
extended by zero off their component, with \(c_i\) the normalization in conditional probability. They are orthogonal for fixed \(p\) and large \(\nu\), and the same is true for any fixed finite list of distinct offsets. Let \(E_\nu(p)\) denote the span at the single offset. At the constant path the operator \(B_0\) differs from the direct sum of \(\partial_s^2\)'s by a bounded potential. Hence
\[
    \|(B_0+(\lambda_\nu+p)^2)u\|=o(\lambda_\nu)
       \quad (u\in E_\nu(p),\ \|u\|=1).
\]
In the target Fourier basis outside \(E'_\nu(p)\), the absolute eigenvalues of the shifted **free** operator are at least \(c_p\lambda_\nu\) for large \(\nu\). Indeed on each target lattice all absolute frequencies other than the indicated ones have a fixed positive distance from \(\lambda_\nu+p\), since the lattice spacing is fixed and there are finitely many components. Apply \(J_{x_0}\) to the residual identity and subtract the bounded target potential. The image of the unit ball of \(E_\nu(p)\) lies within \(o(1)\) of \(E'_\nu(p)\). The inverse gives the reverse statement. Thus the finite dimensions agree, and after one diagonal subsequence the compressed matrices converge to unitaries \(T(p)\) at every offset. They approximate the images of the indicated modes with errors tending to zero in \(L^2\).

Identify the limiting space with two copies of each circle, using the coordinate \(r=\sigma s\) for the copy indexed by \(\sigma\). The offset \(p\) corresponds there to the ordinary Fourier function \(c_i e^{ipr}\). The direct sum \(T=\bigoplus_p T(p)\) is a unitary between the doubled unions of circles, commuting with simultaneous arclength translation in \(r\). For every path it satisfies
\[
       T M_{(a_i^\gamma(\sigma r))_{i,\sigma}}
          =M_{((a'_j)^\gamma(\tau r))_{j,\tau}} T .
 \tag{F4}
\]
To prove this, test the intertwining of (F2) on a reference and a target mode with any two fixed offsets, after multiplying by \(-\lambda_\nu^{-2}\). On each such mode \(-\lambda_\nu^{-2} B_\gamma\) equals multiplication by \(a_i^\gamma\) up to \(o(1)\) in \(L^2\), and likewise on the target. Move derivatives onto the pure modes by symmetry before approximating \(J_{x_0}\) or its inverse by the limiting matrices. Opposite signs on a common component give oscillatory integrals tending to zero by integration by parts. Equal signs give precisely the matrix entries of multiplication in the \(r\) coordinate, as the carrier cancels. This proves (F4) for all offsets. The subsequence depended only on the constant-path operators and the unitary, so the same limit works for every path.

For any nonzero component block \(T_{j,\tau;i,\sigma}\), (F4) and translation equivariance imply there are \(r_0,r'_0\) such that
\[
 a_i^\gamma(\sigma(r_0+t))=(a'_j)^\gamma(\tau(r'_0+t))
             \qquad\text{for every real }t\text{ and every }\gamma .
 \tag{F5}
\]
Indeed map the respective circles into the product of all the coordinates indexed by \((t,\gamma)\). Disjoint images would be disjoint compact sets. On their union a continuous function equal to one on one image and zero on the other is uniformly approximable by polynomials in the coordinates by Stone–Weierstrass. The block intertwines every such polynomial and would vanish. This proves (F5).

By (F3), the common period group in \(t\) of either side of (F5) is exactly the corresponding arclength lattice \(L_i\mathbb Z\) or \(L'_j\mathbb Z\). Hence \(L_i=L'_j\). The affine isometry relating the two components therefore matches **all** their transported metrics. Every component has a match by unitarity. Two distinct matching target components would admit an exchange by an isometry preserving all their metrics, contradicting (F3) on the target. The argument in reverse gives a bijection. Consequently we have an isometry \(I:M_{x_0}\to N_{x_0}\) matching all the transported metrics, uniquely by (F3).

### 1.4. The global isometry

For a loop \(\delta\) at \(x_0\), both \(I F_\delta\) and \(F'_\delta I\) pull \(g'_\gamma\) back to \(g_{\delta\gamma}\), where \(\delta\gamma\) means first the loop and then \(\gamma\). Their ratio preserves every transported metric and must be identity. Hence
\[
                   I_y=F'_\gamma I F_\gamma^{-1}
\]
is independent of the path to \(y\). It gives a fiber isometry for every \(y\), varies smoothly by local choices of paths and respects horizontal transport. As the base is fixed this is a total Riemannian isometry. It preserves the basic likelihoods. Uniqueness follows by cyclicity, since any such pullback agrees on all words. This proves FC. \(\square\)

## 2. A generic rigidity obstruction in every hidden dimension

**Theorem FG.** Fix a smooth fiber bundle \(\pi:M\to X\) of closed manifolds with connected total space, positive-dimensional base and fiber dimension \(k>0\). Fix a base metric, a horizontal distribution complementary to \(\ker d\pi\), and smooth basic likelihoods whose gradient algebra separates \(X\). For each smooth vertical metric put the orthogonal sum metric on \(M\) making \(\pi\) a Riemannian submersion with the fixed horizontal distribution. In the smooth topology on vertical metrics, a residual set has both properties below.

1. At every positive tick the word span is full.
2. At any common positive tick a closed connected cyclic ordinary smooth heat competitor in any dimension with continuous likelihoods must be uniquely marked isometric.

The result already holds residually in every fixed vertical conformal class with conformal factor allowed to vary over the total space. The generic variation changes the law. The conclusion describes which laws of the resulting sources are rigid. It does not rule out a family lying entirely in the exceptional set.

### 2.1. A sufficient condition on one fiber

Use (F1)–(F2) at an arbitrary fiber \(Y=M_{x_0}\). All of §1.1 before the Fourier argument applies in any fiber dimension for cyclic pairs. For the initial cyclicity proof, replace \(J\) by the projection \(\Pi\) onto the word span in the source. It commutes with the heat, maps smooth functions continuously to smooth functions by elliptic regularity, commutes with base multipliers by double commutation and commutes with lifted half-density derivatives, their flows and the local \(B\)'s. On each fiber it acts by a contraction \(\Pi_x\) fixing \(1\), by the same localization argument as for \(J\). The operators \(\Pi_x\) are continuous on smooth functions by smooth extension from the fiber and restriction.

Here is a deterministic criterion. Suppose the closure of the real linear span of the \(B_\gamma\)'s in the smooth topology of coefficients of operators of order at most two on \(Y\) contains \(M_f\) for a collection of smooth functions separating the points of \(Y\). Then both assertions of FG hold. In fact \(\Pi_{x_0}\) commutes with these multipliers, and hence with every continuous multiplier by uniform approximation. It fixes \(1\), so is identity. Formula (F1) propagates this to every fiber, proving cyclicity.

For the second assertion the full unitary \(J_{x_0}\) intertwines the two families. If \(B_n\) are finite linear combinations tending to \(M_f\), the operators \(J_{x_0} B_n J_{x_0}^{-1}\) are of order at most two and converge on every smooth input in the smooth topology. Their limit is a differential operator of order at most two. For example, testing on cutoff coordinate monomials through degree two recovers all coefficients and proves their local smooth convergence. The limit is bounded on \(L^2\) by unitary conjugacy to \(M_f\). Thus its order is zero, since a nonzero principal part of positive order would grow on local oscillatory tests. Consequently \(J_{x_0} M_f J_{x_0}^{-1}\) is multiplication by \(J_{x_0} f\).

By approximation \(J_{x_0}\) is pullback by a continuous map \(p_{x_0}:N_{x_0}\to Y\). Indeed its conjugation gives a unital algebra representation of \(C(Y)\) by continuous multipliers, and evaluation at each target point is a character. Smooth embedding coordinates give smoothness. Unitarity gives full-support pushforward and hence surjectivity. Intertwining \(B_0\) gives cometric equality on pulled-back covectors by the product rule after subtracting the scalar term using \(1\). Equal dimensions give a local isometry. Surjectivity of the Hilbert-space pullback rules out two sheets over any open set. Formula (F1) propagates the pullback to every fiber, since conjugation by weighted compositions gives a weighted composition whose weight is one by unitality. The resulting maps are smooth locally in the base, and hence globally, by transport along local path families. Equivalently one may read them from pulled-back smooth coordinates. The total map intertwines the Laplacians and is an isometry over \(X\). Word density gives uniqueness.

The same criterion works for smooth limits of expressions formed from the \(B_\gamma\)'s by products and linear combinations if the approximating expressions on **both** models have uniformly bounded differential order. A fixed maximum word length in these operators suffices. For FG only the linear span of order-two operators is used.

### 2.2. Producing scalar operators by localized conformal changes

Fix a small smooth embedded base path \(x(t)\), starting at \(x_0=x(0)\), in a single chart with a fixed orthonormal base frame. Trivialize the fibers on the path by horizontal transport from \(Y\), and extend to a trivialization of a thin chart about the path. Write \(B(t)=T_t B_{x(t)}T_t^{-1}\) for (F2). It depends smoothly on \(t\) in coefficient topology. In that topology each \(B(t)\) also depends continuously on the smooth vertical metric. We use only endpoints on this single path.

Write \(H_a=\widetilde e_a\), \(\delta_a=\operatorname{div}H_a\). At any fiber
\[
 B=\Delta_{\rm fiber}
      -\sum_a\left(\tfrac12 H_a\delta_a+\tfrac14\delta_a^2\right)
 \tag{F6}
\]
where the last term acts by multiplication. Change the vertical metric by \(g_v\mapsto e^{2u/k}g_v\). Total volume scales by \(e^u\), the horizontal lifts are unchanged, and \(\delta_a\) changes by \(H_a u\). At a fiber where \(u\) and all first derivatives vanish, the vertical Laplacian is unchanged and the change of \(B\) is exactly
\[
                         -\tfrac12 M_{\sum_a H_a^2 u}.
 \tag{F7}
\]
The transports of half-densities between two fibers depend only on the fixed transport diffeomorphism and their endpoint densities by (F1). Thus at unchanged endpoints no further change enters (F2), even if the intervening volume has changed.

Let \(f\) be any smooth real function on \(Y\). Fix a neighborhood of an arbitrary starting metric by finitely many derivative bounds through order \(R\ge1\). Take \(n=R+1\) and, for small \(h>0\), the \(n\)-th forward difference
\[
       D_h=\sum_{j=0}^n (-1)^{n-j}\binom nj B(jh).
\]
Before changing the metric this is \(O(h^n)\) in every fixed smooth coefficient seminorm. At the last base point \(x(nh)\) use a cutoff supported in a coordinate ball of radius \(c h\), equal to one near its center and disjoint from every earlier point \(x(jh)\). Choose coordinates with the path equal to the first coordinate axis with parameter \(t\). Extend \(f\) by the trivialization and set
\[
    u_h=-h^R (t-nh)^2\,\chi_h\, f/
                    |\nabla_X t|^2_{x(nh)} .
\]
This smooth function on the total space is extended by zero and has \(C^R\) norm \(O(h^2)\), using a fixed rescaled cutoff. At the last fiber its value and first derivatives vanish, and \(\sum H_a^2u_h=-2h^R f\). Thus (F7) changes the transported operator at that point by exactly \(h^R M_f\). The others do not change. For the modified metric,
\[
                  h^{-R}D_h=M_f+O(h)
 \tag{F8}
\]
in every prescribed finite collection of coefficient seminorms, with the finite difference on the left now taken in that metric.

Finally take a countable dense family of smooth \(f\)'s and a countable neighborhood basis for coefficient convergence. For each \(f\) and tolerance, existence of a finite real combination within that open tolerance is open in the vertical metric and dense by (F8). Their countable intersection is residual by Baire, and there the span closure contains every smooth multiplier. This proves FG. \(\square\)

## 3. A finite test at the principal-symbol level

The residual argument used limits of differential operators. The next obstruction uses finitely many transported cometrics, without needing to control the order-zero terms of (F6).

**Theorem FS.** Assume the hypotheses of FC except for the one-dimensional restriction. At the chosen source fiber \(Y\) write \(p\) for its squared cotangent norm and \(a_\gamma\) for the quadratic forms of the transported cometrics in (F2). Suppose there are finitely many smooth real functions \(f_i\) on \(Y\) such that

* every \(f_i p\) lies in the real linear span of the \(a_\gamma\)'s,
* \(F=(f_i)\) embeds \(Y\) smoothly,
* \(F(Y)\) contains no nonconstant curve \(A+B\cos t+C\sin t\) for \(t\in\mathbb R\).

The last condition excludes ellipses and nontrivial closed segments. Then \(M\) is uniquely marked isometric to every cyclic ordinary heat competitor as in FC. A convenient sufficient condition for the last two tests is that the functions include embedding coordinates and their squares. Indeed a nonconstant sinusoid has a square with a nonzero second harmonic.

### 3.1. Joint symbol images

Use formal principal symbols replacing \(\partial_j\) by \(\xi_j\), so \(B_0\) has symbol \(p\). Products give products and commutators give the Poisson bracket \(\{u,v\}=\partial_\xi u\cdot\partial_y v-\partial_y u\cdot\partial_\xi v\) at the predicted order. An operator of lower actual order has zero symbol at the predicted order. The unitary \(J_{x_0}\) intertwines all differential expressions on the two fibers made from the \(B_\gamma\)'s by these rules.

For any finite list \(Q_i\) of such expressions of predicted even orders \(2d_i\), let \(q_i\) denote their predicted top symbols. Then
\[
 \left\{\big(q_i/p^{d_i}\big)_i:(y,\xi)\in T^*Y\setminus 0\right\}
 =
 \left\{\big(q'_i/(p')^{d_i}\big)_i:(y',\xi')\in T^*Y'\setminus 0\right\}.
 \tag{F9}
\]
In fact if \(c=(c_i)\) is outside the first set, for \(D\ge\max(1,\max_i d_i)\) the operators
\[
         R_i=B_0^{D-d_i}(Q_i-c_i B_0^{d_i})
\]
have no common zero in their order \(2D\) symbols on nonzero covectors. Ellipticity of the system gives
\[
    \|B_0^D v\|_2\le C\big(\|v\|_2+\sum_i\|R_i v\|_2\big).
\]
For example apply the elliptic estimate for \(\sum_i R_i^*R_i\) from \(H^{2D}\) to \(H^{-2D}\), using \(R_i^*:L^2\to H^{-2D}\). This inequality transfers exactly by the unitary to the second fiber. It forbids a common symbol zero there. Indeed substitute \(v=\chi e^{i t\phi}\), divide by \(t^{2D}\), take \(t\to\infty\), then shrink the cutoff about a proposed zero with \(d\phi\) the chosen nonzero covector there. The left principal symbol is nonzero and every right one would vanish. The reverse direction follows by the inverse. This proves (F9).

By clearing denominators, (F9) also applies to every joint list of homogeneous degree-zero rational expressions formed from these symbols by products, linear combinations, Poisson brackets and division by powers of \(p\). Use the product rule and \(\{p^{-1},a\}=-p^{-2}\{p,a\}\) before passing from polynomial numerators to operators. Identities of degree-zero expressions thus transfer, even though the unitary is not assumed to preserve differential operators in general.

### 3.2. Directional dependence and metric recovery

Apply (F9) to \(f_i=(f_i p)/p\). On the target the corresponding functions \(F'_i\) are initially quotients of quadratic forms by \(p'\). Restricted to a unit great circle in a cotangent fiber they have the form \(A+B\cos(2t)+C\sin(2t)\). Their joint values lie in \(F(Y)\) so are constant along every such circle. In dimension one the same independence is automatic by evenness. Thus \(F'\) is a smooth map on \(Y'\) alone, and \(r=F^{-1}F':Y'\to Y\) is smooth and surjective.

Use (F9) again with the coordinates and with the degree-zero expressions
\[
                \tfrac12\{\{a_\gamma,f_i\},f_j\}
                        =a_\gamma(df_i,df_j).
 \tag{F10}
\]
The analogous evaluation on the target is valid since \(F'_i\) are now scalar too. The original joint set is a graph over \(F(Y)\). Therefore for every path
\[
       a'_\gamma(dF'_i,dF'_j)
                          = a_\gamma(df_i,df_j)\circ r .
\]
As the \(df_i\) span, \(r\) is a local isometry for all the transported metrics. At the constant path \(Y,Y'\) have equal Riemannian volume, by Weyl asymptotics for the intertwined vertical Laplacians with bounded potentials. Alternatively their volumes follow by coarea from the common base probability and total volume, the latter given by the full heat spectrum. The surjective local isometry is therefore one-to-one, including on disconnected unions. Apply (F3) and §1.4 to \(r^{-1}\). This proves FS. \(\square\)

**Higher-order form.** One may replace \(f_i p\) by \(f_i p^D\) among homogeneous symbols of predicted order \(2D\) of differential expressions as in §3.1, for any fixed \(D\ge1\). The image exclusion then concerns all nonconstant trigonometric polynomial curves of degree at most \(D\), parametrized over a full period. Indeed each degree \(2D\) homogeneous polynomial on a great circle has only even harmonics through \(2D\), and dividing the angle by two gives the stated test. A sufficient exclusion is affine independence of every \(2D+2\) distinct image points, since each curve lies in an affine space of dimension at most \(2D\). The remaining steps use (F9) unchanged.

**Example of the finite test.** In a product bundle over a positive-dimensional base with product horizontal distribution, choose a fiber metric \(g\) and finitely many embedding coordinates \(h_i\). Take distinct base points. At one set the vertical cometric to \(g^{-1}\). At the others prescribe, separately, \((C+h_i)g^{-1}\) and \((C+h_i^2)g^{-1}\) for a sufficiently large constant \(C\), extending by smooth positive conformal factors with disjoint base cutoffs. Transports along base paths fix the fiber labels, and subtraction of a multiple of the constant-path cometric yields the required functions. If desired one can enforce cyclicity while retaining the finite data by using the construction of §2.2 on a path inside a disjoint base ball, using a fixed preliminary transport from \(x_0\). In this last use apply Baire in the closed smooth space of conformal exponents vanishing at the prescribed base fibers.

## 4. Competitors without cyclicity and the cost of a second branch

The following extension uses a finite-rank observation suggested by the vertical-field argument of the author of [codim-one](codim-one.md). It concerns **all** closed connected ordinary smooth competitors, allowing higher dimension and incomplete word spans.

**Theorem FB.** In the bundle setting of FG let the smooth-coefficient closure of the span of \(B_\gamma\) at one fiber contain **every** smooth multiplier, as in the residual set of §2.2. Write \(k=\dim M-\dim X>0\). Each competitor has a recovered submersion to \(X\) with fiber dimension \(l\ge k\). Its word embedding \(J\) has the following form on a dense open set of the competitor. Locally, for smooth inputs,
\[
            Jv(y)=\sum_{i=1}^s c_i(y)v(p_i(y)),\qquad
            \sum_i c_i=1,\qquad s\le \binom{l+2}{2}.
 \tag{F11}
\]
The \(p_i\) are pairwise distinct at every point of the patch and are local Riemannian submersions onto open subsets of \(M\) over \(X\). The nonvanishing real weights are harmonic on the patch. No positivity of \(J\) is presumed.

Suppose in addition the source transported cometrics at that fiber **separate the basepoints of cotangent vectors** in the following sense. If \(u,v\) are nonzero covectors at different points of \(Y\), then \(a_\gamma(u)\ne a_\gamma(v)\) for some \(\gamma\). If \(l<2k\), every competitor is then a unique minimal-fiber Riemannian submersion onto the marked source. Here and below this means the existence and uniqueness of the submersion for the specified competitor. Both hypotheses hold on a residual set of vertical metrics as in FG, including within each vertical conformal class.

### 4.1. Finite support and elimination of jets

The reconstruction before (F1) applies also to a noncyclic competitor with \(J\) a unital isometric embedding. The fiber isometries into the conditional spaces need not be onto. Fix \(y\) in the competitor fiber above \(x_0\). Then \(T_y:v\mapsto(J_{x_0}v)(y)\) is a distribution on \(Y\), since the fiber operator is continuous on smooth functions. For any smooth \(f\), the functional \(v\mapsto T_y(fv)\) belongs to the span of the order-at-most-two derivatives at \(y\) of \(J_{x_0}v\), a space of dimension at most \(\binom{l+2}{2}\). Indeed take linear combinations tending to \(M_f\) on the source. Each corresponding combination is differential of order at most two on the competitor and the finite-dimensional space of functionals is closed under pointwise convergence. This argument needs no bound on the competitor coefficients.

Thus \(T_y\) is supported on at most that many points. More distinct support points would give independent functionals by cutoffs in disjoint neighborhoods and testing separately on each. By (F1) the same bound holds in all fibers, because weighted pullbacks by diffeomorphisms preserve support count. Consequently the total point functionals \(v\mapsto Jv(y)\) are distributions on \(M\) supported at finitely many points in the appropriate fiber. Each is nonzero since \(J1=1\).

The support count is lower semicontinuous, as finitely many support points can be detected by smooth tests in disjoint neighborhoods. Being integer-valued and bounded, it is locally constant on a dense open set. On such a patch isolate all the support points in disjoint source charts. They vary continuously, by shrinking each chart and using the same tests. The distributions have a common finite order bound on the patch by continuity of \(J:C^\infty(M)\to C^\infty(N)\) and compactness. A point-supported distribution of order at most \(r\) is a linear combination of coordinate derivatives through order \(r\) there. This follows by cutting down around the point and Taylor expanding tests with zero \(r\)-jet. In the chart the coefficients vary continuously, as they are obtained by evaluating the distribution on cutoff centered monomials divided by the factorials.

In fact every order must be zero on this patch. Otherwise take the largest positive order occurring at one isolated support, and a direction \(w\) on which its top polynomial is nonzero there. In local coordinates \(z\) centered in the chart, test \(J\) on \(\chi(z)\exp(i t\, w\cdot z)\), with \(\chi=1\) near the support and zero near the others. On a smaller target open set the resulting values have magnitude at least \(c t^r\) for large \(t\), by continuity of the coefficients and uniform boundedness of the lower ones there. This contradicts the \(L^2\) isometry. The remaining scalar coefficients and support maps are smooth by testing the fixed cutoffs and their products with coordinate functions, then dividing by the nonzero weights. This proves (F11).

### 4.2. Local geometry and the doubling bound

The support points lie over the same measured basepoint as \(y\). On an open patch where they are isolated, use the intertwining \(\Delta_N J=J\Delta_M\) with inputs supported on the chart of one branch. The identity on a cutoff equal to one near the image gives \(\Delta_N c_i=0\). Comparing second-order terms then gives
\[
            |(dp_i)^* u|^2=|u|^2
\]
for every source covector \(u\). Hence the \(p_i\) are Riemannian submersions and \(l\ge k\). They map vertical tangent spaces to vertical tangent spaces. They carry horizontal lifts of base fields to horizontal lifts, since the pullbacks of base covectors are precisely the base covectors on the target and the maps are Riemannian submersions.

If two branches occur at any regular point, transport its fiber back to \(x_0\) by (F1). On a patch of the fiber the resulting formula still consists of distinct smooth branches with nonzero weights, transformed by the two transport diffeomorphisms and smooth density ratios. Denote the maps there by \(r_i:N_{x_0}\to Y\) locally. Comparing the second-order symbols in \(B'_\gamma J_{x_0}=J_{x_0} B_\gamma\) on tests isolating branch \(i\) gives
\[
              a'_\gamma((dr_i)^*u)=a_\gamma(u)
              \qquad\text{for every path and covector}.
 \tag{F12}
\]
The constant path shows that each pullback image has dimension \(k\). If two images meet in a nonzero covector, (F12) gives two nonzero source covectors based at distinct points with identical values of **all** transported cometrics. The extra separation hypothesis precludes this. Two \(k\)-planes with zero intersection require \(l\ge2k\).

When \(l<2k\), \(J\) is thus a single pullback with coefficient one on the dense open regular set. For all smooth \(v,w\), the identity \(J(vw)=Jv\,Jw\) extends everywhere by smoothness. Equivalently, at each remaining point compactness of \(M\) supplies a subsequential limit of nearby evaluation points, giving a single evaluation functional there by continuity. Smooth embedding coordinates yield a smooth global map. The Laplacian identity gives a Riemannian submersion with minimal fibers as in [TDm](check-dual.md), uniquely by word density. Conversely these marked submersions realize the law.

### 4.3. Generic separation of the transported metrics

In the notation of §2.2 let \(a(t)\) be the smoothly varying principal cometric of \(B(t)\). It is independent of the Jacobian weights, so a vertical conformal change multiplies this tensor by the transported factor \(e^{-2u/k}\). To approximate \(f p=f a(0)\), take the same finite difference along the path, now of order \(R+2\), and use
\[
                     u_h=-(k/2) h^{R+1}\chi_h f .
\]
This tends to zero in \(C^R\). The only affected endpoint tensor is the last one, changed by
\((\exp(h^{R+1}f)-1)a((R+2)h)\).
After division by \(h^{R+1}\), the finite difference tends to \(f p\) in all prescribed smooth coefficient seminorms. The same Baire argument as for (F8) shows that on a residual set the span closure contains every \(f p\). These functions separate covectors based at distinct points since one can make \(f\) zero at one point and positive at the other. Intersect with the residual set of FG. This proves FB. \(\square\)

**A further bound.** If the closure of the span of the transported cometrics contains every smooth symmetric contravariant tensor on \(Y\), then (F12) yields
\[
                      s\,k(k+1)\le l(l+1).
\]
Indeed a target quadratic form restricts along the \(s\) injections \((dr_i)^*\) to \(s\) forms on the source covector spaces. The finite-dimensional restriction map is surjective because the \(s\) source points are distinct and these forms can be prescribed independently. The stronger density hypothesis is residual when all vertical metrics may vary. In §4.3 perturb the vertical cometric directly by adding \(h^{R+1}\chi_h\) times any prescribed tensor in transport coordinates. Positivity persists for small \(h\), with the same smooth neighborhood estimate.

### 4.4. Removing the dimension restriction by a finite-point test

There is another useful way to finish FB. Assume the multiplier-closure hypothesis and replace the dimensional and cometric separation requirements by the following condition. For every finite set of distinct \(z_1,\ldots,z_s\in Y\) and every index \(i\), there are base paths starting at \(x_0\) along which
\[
                   \frac{(T_\gamma 1)(z_j)}{(T_\gamma 1)(z_i)}
                        \longrightarrow0\quad(j\ne i).
 \tag{F13}
\]
For a given competitor it suffices to test sets of size at most \(\binom{l+2}{2}\). Then **every** competitor in any dimension is a unique marked minimal-fiber submersion over the source.

Indeed transport any regular branch patch back to the reference fiber as in §4.2. Its distinct evaluation weights change by strictly positive factors. At a point of the transported patch apply \(J_{x_0}\) to \(T_\gamma 1\). The result is \(T'_\gamma 1>0\) by (F1) and unitality. Dividing by the dominant value and using (F13) shows that the chosen weight is nonnegative. Thus every regular patch has only positive weights. By density \(J\) is positive on smooth nonnegative functions. Now \(J(v^2)-(Jv)^2\ge0\) by the weighted sum formula and continuity, and its integral is zero by the unital isometry. Therefore all these variances vanish pointwise. A smooth function separating two branches would give a positive variance, so there is only one branch. The end of §4.2 applies.

Condition (F13) tests relative values at finitely many points. It need not concentrate normalized densities at individual points. For instance it holds on a projective fiber with full projective horizontal loop group, for any smooth positive conditional probability. Relative to round measure the half-Jacobian of an invertible matrix \(A\) acting projectively at a unit vector \(z\) is \(|\det A|^{1/2}|Az|^{-m/2}\) on \(\mathbb{RP}^{m-1}\). Contract the line of the chosen point by a factor tending to zero and fix its orthogonal complement. The chosen ratio diverges against each distinct point. The smooth density correction is bounded above and below uniformly on the compact fiber. Thus (F13) holds even though the projective example in [T](transplant.md) has no atomic limit of its normalized positive words. That example cannot satisfy the multiplier-closure hypothesis, consistently with its two cyclic geometries.

## 5. Scope

FC covers regular one-dimensional fibers, FG gives residual rigidity in every positive hidden dimension, FS supplies a finite test for specific transported metrics, and FB constrains higher-dimensional competitors. It remains open here whether a single exceptional smooth law with higher-dimensional hidden fibers admits infinitely many pairwise nonisometric cyclic realizations. The examples in [TS](check-dual.md) give arbitrarily large finite multiplicity when the total dimension is allowed to vary.
