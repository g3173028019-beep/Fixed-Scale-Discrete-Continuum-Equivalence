# Three horizontal directions suffice for point–line ambiguity

**Theorem SD.** A single real analytic binary likelihood on a closed connected ordinary heat manifold of dimension **five** can have exactly two cyclic smooth realizations, nonisometric even after the mark is erased. Their gradient rank is three. Every closed connected smooth heat realization with continuous likelihood, in any dimension, is a minimal-fiber Riemannian submersion onto exactly one of these two models, uniquely for that target. All positive observation schedules agree.

This lowers the dimension in [T and TD](transplant.md). The hidden fiber remains the projective plane. Three carefully chosen horizontal directions generate its projective fields by brackets while keeping the unweighted volume and the harmonic intertwiner.

**Sharpness for the transport mechanism.** In dimension four a compact base with projective-plane fibers, round conditional probability and full projective bracket span has a **unique** canonical heat base once the gradient algebra separates the base coordinates. Every smooth competitor of any dimension descends to it by a unique minimal-fiber submersion. Sections 5–7 give a local two-sided symbol obstruction. Section 8 recovers the candidate duality from one model without prescribing the competitor. Section 9 proves the one-sided obstruction and the full result SH+, using a sign in the divergence equation on the compact base. The last step needs only §5 and the operator calculation in §7, independently of the two-sided determinant lemma in §6.

## 1. Cometric and heat

Use \(Y=\mathbb {RP}^2\) of round curvature one. Retain the notation of [T §1](transplant.md), in particular \(P(z)=zz^\top,\ q_S=z^\top S z,\ Y_S=Sz-q_S z\) and \(D_S=Y_S-3q_S/2\) for real symmetric trace-free \(S\). Set
\[
 S_1=\tfrac{\sqrt3}{2}(E_{13}+E_{31}),\qquad
 S_2=\tfrac{\sqrt3}{2}(E_{23}+E_{32}),\qquad
 S_3=\tfrac1{\sqrt3}\operatorname{diag}(1,1,-2),
\]
with \(E_{ij}\) the matrix units. Abbreviate \(Y_i=Y_{S_i},D_i=D_{S_i}\). Directly, on the unit sphere,
\[
 \sum_i q_{S_i}^2=\tfrac13+z_3^2,\qquad
 \sum_i |S_i z|^2=\tfrac{13}{12}+\tfrac74z_3^2,\qquad
 \sum_i D_i^2 1=-3\sum_i|S_i z|^2+\tfrac{21}4\sum_i q_{S_i}^2
                  =-\tfrac32 .
\]
On a three-manifold \(X\) with a divergence-free orthonormal frame \(X_1,X_2,X_3\), take
\[
      g_\pm^{-1}=\sum_{i=1}^3 (X_i\pm\epsilon Y_i)
                             \otimes(X_i\pm\epsilon Y_i)+g_Y^{-1}.
                                                                    \tag{SD1}
\]
The horizontal lifts are \(X_i\pm\epsilon Y_i\) and the induced fiber metric is round. This triangular change of frame preserves the product volume. Since \(\sum D_i^2+3/2\) is formally self-adjoint, has principal symbol \(\sum Y_i\otimes Y_i\) and kills constants, it is precisely the vertical divergence-form operator of that symbol. Hence
\[
       \Delta_\pm=\Delta_X+\Delta_Y
               \pm2\epsilon\sum_i X_iD_i
                  +\epsilon^2\left(\sum_iD_i^2+\tfrac32\right).  \tag{SD2}
\]
The harmonic sign unitary \(U|_{\mathcal H_{2j}(Y)}=(-1)^j\) commutes with the even terms in (SD2) and reverses each \(D_i\). It is unital and commutes with all base multipliers. This proves the all-schedule identity.

## 2. One scalar and cyclicity

Here is a convenient separation fact independent of the metric. On a torus of dimension \(m\) with any fixed smooth metric, for a generic real trigonometric polynomial of sufficiently high fixed degree the tuple
\[
       b_0=b,\quad b_{j+1}=\Gamma(b,b_j),\qquad 0\le j<2m
\]
is injective. In fact use degree \(4m+1\) in each variable. That finite-dimensional family prescribes arbitrary \(2m\)-jets at any two distinct points independently. To isolate one point multiply by the \((2m+1)\)-st power of a degree-one trigonometric function vanishing at the other point and nonvanishing at the chosen point. This factor is a unit in its jet ring, and polynomials through degree \(2m\) in the shifted sines supply all the desired jets.

At \(db\ne0\) the map from the jet to the indicated \(2m+1\) coordinates is a submersion. The first two entries use the value and squared gradient norm. For \(j\ge2\) the highest derivative term of \(b_j\) is \(2\nabla^j b(\nabla b,\ldots,\nabla b)\) by induction, so it gives a fresh scalar direction. For distinct points with at least one noncritical, equality of tuples thus defines a smooth incidence locus of codimension \(2m+1\) in coefficient space times the space of pairs. For critical pairs equality of values and vanishing of the two gradients has that same codimension. Each locus projects to a coefficient set of Lebesgue measure zero, since the pair space has dimension \(2m\). This proves the claim. Rescale \(b\) affinely into \((0,1)\) for a binary likelihood.

Thus all continuous base multipliers preserve the word span by the double commutator and uniform approximation, as in [T §2](transplant.md). The gradient rank is \(m\) by the same local constant-rank argument. For a reached smooth \(v(z)\) independent of the base, commuting (SD2) with base multipliers and subtracting the base Laplacian term reaches \(D_i v\) for all three \(i\), by taking smooth left inverses to a finite spanning family of base differentials. These operators generate every \(D_A\) for \(A\in\mathfrak{sl}_3(\mathbb R)\) by brackets. Indeed their pairwise matrix commutators span the three skew generators, and rotations of a nonzero symmetric trace-free matrix span the full symmetric trace-free space. Hence the raising argument in [T §3](transplant.md) reaches every even harmonic. The word span at one positive tick is full.

## 3. A nonsymmetric base

Use the rectangular three-torus \(x_i\bmod 2\pi\), with distinct positive lengths \(l_i\). Put
\[
  w(s)=\cos s+\cos(2s+\pi/4),\qquad
  f_i=w(x_{i+1}),\quad
  H_i=f_1+f_2+f_3-2f_i
\]
with cyclic indices. Use the analytic metric and frame
\[
       g_X(\tau)=\sum_i l_i^2 e^{\tau H_i}\,dx_i^2,\qquad
       X_i=l_i^{-1} e^{-\tau H_i/2}\partial_{x_i}.
\]
The coordinate volume density times the \(i\)-th frame coefficient is a constant times \(e^{\tau f_i}\), independent of \(x_i\). Thus every \(X_i\) is divergence-free.

For all sufficiently small positive \(\tau\), this metric has trivial isometry group. To see it, let \(R\) denote the Ricci derivative at \(\tau=0\). For the summand \(f_i\) alone the variation in the parallel unit frame is \(h=f_i(I-2e_i\otimes e_i)\), with trace \(f_i\) and divergence \(df_i\). The flat Ricci variation is
\[
      R_i=\tfrac12\big(\operatorname{Hess} f_i
                           -(\Delta f_i)(I-2e_i\otimes e_i)\big).
\]
It is a nonzero constant diagonal matrix times \(w''(x_{i+1})\). The only rectangular torus isometry preserving \(\sum_i R_i\) is the identity. Such an isometry acts by individual signs and translations, and integrating away all but one angle forces the corresponding \(w''\) to be preserved. The first harmonic forces zero translation, the second precludes reflection.

If nontrivial isometries occurred along \(\tau\downarrow0\), a subsequence would converge smoothly to a rectangular isometry, by the coordinate equation for isometries in [T §4](transplant.md). It preserves \(R\) by passing to the limit in \(\operatorname{Ric}(g_X(\tau))/\tau\), and so is the identity. Write the isometries as identity plus small periodic displacements in flat coordinates. Divide those displacements by their \(C^1\)-norms. The coordinate equation, subtracting the identity for the same metric, bounds the normalized \(C^2\)-norms uniformly. A subsequence converges in \(C^1\) to a nonzero flat Killing field \(V\), hence a parallel field. Dividing the invariance equation for \(\operatorname{Ric}(g_X(\tau))/\tau\) by the same displacement norm gives \(\mathcal L_V R=0\), impossible for a nonzero parallel field by the three independent angle dependencies. This proves the assertion.

Fix such a \(\tau\) small enough that the base Ricci eigenvalues are all strictly below one. For sufficiently small \(\epsilon>0\) the two unmarked metrics in (SD1) are nonisometric. Otherwise the first-variation identity [T (T5)](transplant.md) at \(\epsilon=0\) would hold with a limiting product isometry, since the Ricci eigenspace of eigenvalue one singles out the vertical factor. Its base part is the identity, and its vertical part is induced by \(B\in O(3)\). The metric derivatives are pure mixed tensors with mixed entries proportional to \(\pm dq_{S_i}\) in the frame \(X_i\). For a pure mixed Lie derivative the base part of the generating field is Killing at each fixed \(z\), so vanishes. The vertical part is Killing at each fixed \(x\), so its base derivatives are orthogonal to all gradients on \(Y\). Projecting the first-variation identity onto gradients would require \(B^\top S_iB=-S_i\) for every \(i\), impossible for \(S_3\) by its eigenvalues.

## 4. Every realization chooses one sign

Apply [TD §§9–11](transplant.md) with this three-dimensional base. The only bracket verification that changes is the availability of all eight vertical projective fields over a dense open set. In the positive model write \(\widetilde X_i=X_i+\epsilon Y_i\), \([X_i,X_j]=\sum_k c_{ij}^k X_k\). Then
\[
     V_{ij}=[\widetilde X_i,\widetilde X_j]
                         -\widetilde{[X_i,X_j]}
          =\epsilon^2 Y_{[S_j,S_i]}-\epsilon\sum_k c_{ij}^k Y_k.
\]
At a point \(x_*\) where all \(w'(x_i)=0\), the \(c_{ij}^k\) vanish and these fields span the skew matrices. At least one derivative \(X_l c_{ij}^k\) is nonzero there. In fact \(c_{ij}^i=(\tau/2)X_j H_i\) for \(i\ne j\) and \(X_j^2 H_i\ne0\) there, since the coefficient of \(w(x_j)\) is \(1\) or \(-1\) and \(w',w''\) have no simultaneous zero. The latter follows from the two harmonic derivative equations and \(\sin^2(2s+\pi/4)+\cos^2(2s+\pi/4)=1\).

Consequently some \([\widetilde X_l,V_{ij}]\) gives a nonzero symmetric trace-free matrix at \(x_*\) for all sufficiently small \(\epsilon>0\), by its order-\(\epsilon\) coefficient. The remaining term has order \(\epsilon^3\). Further vertical brackets span all of \(\mathfrak{sl}_3\). Analyticity gives full span on a dense open set. These brackets transfer to every competitor by the half-density identity (T18). All hypotheses of the rigidity lemma TR on the fiber isometries follow as in TD. Thus the competitor admits a unique minimal-fiber submersion onto exactly one of the two models. This proves SD. \(\square\)

## 5. The transpose condition determines the whole commuting symbol

Fix the round projective plane \(Y\) and work on its sphere cover. Tensor matrices \(A(z)\) acting on the round tangent plane are extended by zero on the normal. Write \(L_A=\operatorname{div}(A\nabla)\), using round volume. For symmetric \(3\times3\) matrices \(C\) define
\[
       w^\top K_C(z) w=(z\times w)^\top C(z\times w).
\]

**Lemma SK.** A smooth symmetric tensor satisfies \(U L_A=L_A U\) if and only if \(A=K_C\) for a constant symmetric matrix \(C\).

**Proof.** The kernel of \(U\) off \(z\cdot w=0\) is a nonzero constant times \(|z\cdot w|^{-3/2}\). Indeed use the ordinary sphere Poisson kernel \((1-r^2)(1-2r z\cdot w+r^2)^{-3/2}\) with probability area. Average over \(w,-w\), substitute \(r=is\), and let \(s\uparrow1\). The Poisson expansion continues analytically inside the disk and has even harmonic multipliers \((-1)^j s^{2j}\), so converges strongly to \(U\). Off the incidence set the kernels converge smoothly on compact subsets, giving the formula.

With \(B(z)=L_A z\), differentiation there yields
\[
    w^\top R(z)w=z^\top R(w)z,\qquad
    R(z)=\tfrac52 A(z)-\tfrac12(zB^\top+Bz^\top).
\]
Continuity extends this equality to all pairs. Thus \(R(z)\) is the restriction of a homogeneous quadratic matrix in \(z\), by evaluating at six \(w\)'s spanning the quadratic tests. Its two pairs of indices satisfy exchange symmetry, so the ambient tensor space has dimension \(21\). Put \(P_z=I-zz^\top\) on the unit sphere. Since \(A=(2/5)P_z R P_z\) and \(z^\top B=-\operatorname{tr}A\) by applying \(L_A\) to \(|z|^2\), the homogeneous identity is
\[
           7z^\top R(z)z-2|z|^2\operatorname{tr}R(z)=0 .
\]
This imposes fifteen independent equations. On the totally symmetric tensors, identified with quartics \(F=z^\top R(z)z\), the left side is \(7F-|z|^2\Delta_{\mathbb R^3}F/6\). Its kernel is zero. Indeed a kernel quartic must equal \(|z|^2 z^\top Qz\), and substitution gives \(14Q-(\operatorname{tr}Q)I=0\). Thus at most six dimensions remain. All six \(K_C\) work because \(L_{K_C}\) is the corresponding quadratic in the infinitesimal rotations, which commute with \(U\). The map \(C\mapsto K_C\) is injective by the cross-product formula. \(\square\)

## 6. A constant determinant obstruction with two arbitrary vertical metrics

**Lemma SV.** Suppose \(S,T\) are real symmetric trace-free \(3\times3\) matrices, \(C=C^\top\), and \(B(z,w)\in\mathbb R^3\) is symmetric bilinear. Write \(n=z\times w\). On the plane \(w\perp z\), for every real unit \(z\) consider the two forms
\[
 G_\pm(z;w)= n^\top C n-(z^\top S w)^2-(z^\top T w)^2
                                 \pm n\cdot B(z,w).               \tag{SD3}
\]
If both are positive definite and each has constant determinant in the round metric, then \(S=T=0\).

**Proof.** We use the bilinear extension to complex coordinates, without conjugating the variables. For forms with the displayed bidegree write \(G_\pm=w^\top H_\pm(z)w\). The determinant identity on the real sphere gives the homogeneous polynomial identity
\[
         z^\top\operatorname{adj}(H_\pm(z))z
                                  =d_\pm (z^\top z)^3.
\]
Take a nonzero null vector \(z\) and \(u\perp z\) with \(u^\top u=1\). The cross product \(z\times u\) equals \(i z\) with appropriate choice of sign of \(u\). Indeed it is proportional to \(z\) and taking the cross product with \(u\) twice gives \(-z\). On \(z^\perp\) with basis \((z,u)\), both matrix determinants vanish, by the polynomial identity and the cross-product formula for a restricted determinant.

**Reduction to one square.** When \(S,T\) are linearly dependent and not both zero, the negative sum of squares in (SD3) is already a single negative square of a nonscalar symmetric form. Otherwise assume independence. Restrict \(z^\top(S\pm iT)z\) to the conic \(z^\top z=0\), parametrized by \((v:w)\mapsto(v^2-w^2,i(v^2+w^2),2vw)\). The restrictions are nonproportional binary quartics \(f,g\), exchanged up to a constant by the fixed-point-free real conjugation of the conic. Their product has no simple root. Indeed at a root, the \(zz\) entries in the basis above both vanish, so the two zero determinants force both mixed entries to vanish as well. Their average is minus one quarter of the derivative of \((z^\top S z)^2+(z^\top T z)^2\) along \(u\), a nonzero projective tangent direction.

The common divisor of \(f,g\) has even degree by the fixed-point-free conjugation, hence degree zero or two. In the first case \(f\) is a square of a binary quadratic, because none of its four roots counted with multiplicity can be simple. In the second case the common divisor has two conjugate simple roots and is the restriction of a real linear form up to scale. The remaining quadratic factor of \(f\) must have a double root. Otherwise a root outside the common divisor would be simple in \(fg\), and if both lay in that divisor, conjugation would force a larger common divisor. Binary quadratics are precisely the restrictions of linear forms on the conic. A binary quadratic with a double root corresponds to a linear form with isotropic coefficient vector, since its zero line is tangent to the conic.

Two possibilities result, up to adding scalar matrices which do not affect \(z^\top S w,z^\top T w\) for \(z\perp w\).

* If \(z^\top(S+iT)z=((a+i b)\cdot z)^2\) for real vectors \(a,b\), put \(R=aa^\top+bb^\top\). Then
\[
       (z^\top S w)^2+(z^\top T w)^2
          =(z^\top R z)(w^\top R w)
          =(z^\top R w)^2+n^\top\operatorname{adj}(R)n.
\]
* In the second case \(z^\top(S+iT)z=(a\cdot z)(z_1+i z_2)\) in suitable orthogonal coordinates, since the real and imaginary parts of an isotropic coefficient vector have equal length and are perpendicular. Take \(R=(ae_3^\top+e_3a^\top)/2\). For \(z\perp w\) direct polarization gives
\[
       (z^\top S w)^2+(z^\top T w)^2
          =\tfrac14\big(|a|^2 |n|^2-(a\cdot n)^2\big)
                                              -(z^\top R w)^2.
\]

In both cases \(R\) is nonscalar. Consequently whenever the original \(S,T\) are not both zero we have reduced (SD3), with a new symmetric \(C\), to
\[
           n^\top C n+\eta(z^\top R w)^2\ \pm n\cdot B(z,w),
                    \qquad \eta\in\{1,-1\}.                      \tag{SD4}
\]

**The antisymmetric term is forced.** In the null basis \((z,u)\) put \(q=z^\top R z,\ r=z^\top R u\), \(p=i z\cdot B(z,z)/2\), \(h=i z\cdot B(z,u)\). The matrices of (SD4) are
\[
       \begin{pmatrix}
           \eta q^2 & \eta qr\pm p\\
           \eta qr\pm p & -z^\top C z+\eta r^2\pm h
       \end{pmatrix}.
\]
The zero determinants give \(p^2=-\eta q^2 z^\top C z\) and \(qh=2rp\) where \(q\ne0\). The latter condition holds on a dense part of the conic since \(R\) is nonscalar. On that conic the square of \(z\cdot B(z,z)/(2q)\) is the restriction of \(\eta z^\top C z\). Under binary parametrization the quotient is a sextic divided by a quartic, and its square is polynomial. Unique factorization therefore makes the quotient a binary quadratic, hence a linear form \(v\cdot z\). Real conjugation gives \(v\) real. We obtain \(C=cI+\eta vv^\top\) and
\[
       z\cdot B(z,z)=2q\,v\cdot z,\qquad
       z\cdot B(z,u)=2r\,v\cdot z
\]
for the null basis, with the second identity extended by continuity.

Subtract \(2v(z^\top R w)\) from \(B(z,w)\). For the residual, its cubic \(z\cdot B(z,z)\) now vanishes on the conic, so it equals \((z^\top z)(a\cdot z)\) for a fixed \(a\). Subtract \(a(z^\top w)\), which leaves all orthogonal evaluations unchanged. Then \(z\cdot B(z,z)=0\) identically. Such vector quadratics are exactly \(z\times Dz\) for constant matrices \(D\). Indeed the map from the 18 coefficients of the vector quadratic to cubics is onto by Euler's identity, so its kernel has dimension eight. The displayed matrices span eight dimensions since their kernel consists of the scalar matrices. Polarization gives on orthogonal pairs
\[
           n\cdot B(z,w)
              =\tfrac12\big((z^\top z)w^\top D w
                                  -(w^\top w)z^\top D z\big).
\]
At \(w=u\) on the null basis this vanishes by the second residual identity. Thus \(z^\top D z\) vanishes on the conic, so the symmetric part of \(D\) is scalar and the whole residual is zero on orthogonal pairs.

It follows that both original forms equal
\[
              c|n|^2+\eta\big(z^\top R w\pm\eta\,v\cdot n\big)^2.
\]
On a real tangent plane, this has eigenvalues \(c>0\) and \(c+\eta |P_z(Rz\pm\eta\,v\times z)|^2\). Each real \(3\times3\) matrix \(R\pm\eta[v]_\times\) has a real eigenvector. Hence the squared norm vanishes somewhere. Constant determinant requires it to vanish everywhere, making that matrix scalar, contrary to nonscalar \(R\). This proves SV. \(\square\)

## 7. Dimension four is excluded for this intertwiner

**Theorem S4.** Let \(X\) be a closed smooth manifold of dimension at most two, and consider arbitrary smooth Riemannian metrics on two copies of \(X\times\mathbb {RP}^2\). Suppose the round-fiber harmonic sign operator \(U\) from §1 is unitary between the normalized volume spaces and intertwines their ordinary heat operators. Then all multiplication operators intertwined by this \(U\) come from \(X\). In both metrics the projection to \(X\) is a Riemannian submersion with the same base metric, and the horizontal transports in the displayed coordinates act by rotations of the round fiber. The subspace of basic functions is heat invariant. In particular no likelihoods intertwined by this \(U\) can have cyclic word span.

The result assumes neither a prescribed submersion metric nor a common vertical metric. Vertical cometrics may initially depend on both the base point and the projective point. It proves sharpness of dimension five for the fiberwise harmonic sign construction, leaving general four-dimensional cyclic ambiguity open.

**Step 1. The submersion and lifts.** For any intertwining multiplication pair \(U M_a=M_b U\), the kernel in SK is nonzero for almost every pair in a fiber. Thus \(a,b\) are the same basic function, up to null sets. In particular unitarity implies that the two normalized volume densities relative to a fixed base density times round fiber probability are the same basic function. Indeed \(U\) is already a self-adjoint unitary relative to the latter reference measure, so the two actual density multipliers intertwine. Write the common volume probability as \(\nu_X\otimes\mu_Y\).

All base functions commute with \(U\). The double commutator with the Laplacians shows that the gradient pairings of two such functions are intertwined multipliers. They are thus basic and identical, giving a common submersion cometric. For a local orthonormal base frame \(E_i\) write the lifts as \(H_i^\pm=E_i+V_i^\pm\), with vertical fields \(V_i^\pm\). The first commutator, extended by taking base coefficients as in (T18), intertwines the half-density derivatives \(\mathcal D_{H_i^\pm}\). Removing the common base term \(E_i+\operatorname{div}_{\nu_X}(E_i)/2\) gives the same assertion fiberwise for the \(V_i^\pm\).

For any such pair of vertical fields \(V,W\), apply the kernel formula of SK and integration by parts to the first-order identity. With \(W\) acting on the output \(z\) and \(V\) on the input \(w\), the equation off \(z\cdot w=0\) is
\[
  w\cdot\big(W(z)-\tfrac13\operatorname{div}(W)(z)z\big)
       +z\cdot\big(V(w)-\tfrac13\operatorname{div}(V)(w)w\big)=0.
\]
It extends to every pair, so each vector in parentheses is linear in its argument and the matrices are negative transposes. Their traces vanish by integrating the radial component over the sphere. Tangential projection gives \(V_i^\pm=Y_{K_i\pm S_i}\), with \(K_i\) skew and \(S_i\) symmetric trace-free, depending smoothly on the base. In particular projectivity of the connection was forced.

**Step 2. The diagonal and off-diagonal symbols.** Denote the induced vertical cometrics by \(G_\pm\), and put \(W_\pm=\sum_i(\mathcal D_{H_i^\pm})^2 1\). The unweighted Laplacians split as
\[
          \Delta_\pm=\sum_i(\mathcal D_{H_i^\pm})^2
                              +L_{G_\pm}-M_{W_\pm}.
\]
This follows from the principal symbols, formal self-adjointness in product volume and the value on \(1\). Therefore \(L_{G_\pm}-M_{W_\pm}\) intertwine fiberwise. Their average commutes with \(U\) and their half-difference anticommutes. The average of \(W_\pm\) equals a base scalar plus \(\sum_i D_{S_i}^2 1\), since the skew fields have zero divergence. Add the commuting operator \(\sum_i D_{S_i}^2\) to the average and remove the base scalar. This yields a pure divergence-form operator commuting with \(U\). By SK,
\[
          \tfrac12(G_++G_-)=K_C-\sum_i Y_{S_i}^{\otimes2}
\]
for some symmetric \(C\) at each base point.

For the half-difference \(L_A-M_h\), use the proof of SK with a minus sign for index exchange and an additional term \(-(2/3)h(z)zz^\top\) in \(R(z)\). It follows that \(w^\top A(z)w\) on \(w\perp z\) is the restriction of a biquadratic polynomial skew under \(z,w\) exchange. Every such polynomial has the form \((z\times w)\cdot B(z,w)\) with \(B\) symmetric bilinear. Indeed differences
\[
        (a\cdot z)^2(b\cdot w)^2-(a\cdot w)^2(b\cdot z)^2
\]
span the skew tensors since squares span quadratics. Factoring each difference proves the assertion.

**Step 3. The determinant.** By coarea and the product probability volume, each vertical cometric has constant round determinant on a given fiber. Since there are at most two horizontal directions, the two vertical symbols have exactly the form (SD3), using zero matrices for missing directions. Lemma SV gives every \(S_i=0\). Thus all \(H_i^\pm\) have only rotation fields in the vertical direction. Their divergences are basic, so the Laplacians preserve basic functions and act there as the same weighted base Laplacian with density \(\nu_X\). Heat therefore preserves basic functions by uniqueness, proving S4. \(\square\)

## 8. Removing the prescribed intertwiner

The dimension-four conclusion has a version where only one realization is specified. Full projective transport in that realization supplies the otherwise unknown intertwiner.

**Theorem SH.** Let \(M=X\times\mathbb {RP}^2\) be a closed connected unweighted heat manifold of dimension at most four, with projection a Riemannian submersion and probability volume \(\nu_X\otimes\mu_Y\) for round projective probability \(\mu_Y\). Assume the following.

1. Smooth basic likelihoods have gradient algebra separating \(X\).
2. Horizontal lifts of base fields have projective vertical parts \(Y_{A(x)}\) with trace-free real matrices.
3. At one base point \(x_0\) the purely vertical fields obtained by brackets of horizontal lifts, subtracting lifts of their projected brackets and taking further vertical brackets, span all projective fields on \(Y\).

Then the source has full word span and every closed connected unweighted smooth heat realization in the same dimension with the same law and continuous likelihood admits a unique marked finite Riemannian covering onto \(M\). In particular \(M\) is the unique cyclic realization, up to marked isometry, and the unique least-volume representative in least dimension. Even if the initial competing dimension is unrestricted, cyclicity forces equal dimension.

**Proof.** The source word span reduces the generator and all continuous base multipliers. Its orthogonal projection preserves smooth functions by elliptic regularity. This projection commutes on smooth functions with each horizontal half-density derivative by the first commutator, then with their brackets. It also commutes with the corresponding smooth flow actions by half-density pullback. Indeed differentiate its conjugate by the flow on smooth functions. The projection is continuous in the smooth topology by the generator power bounds, so this differentiation is valid.

Near \(x_0\) smooth linear combinations of the vertical brackets with base coefficients supply every fixed projective field on each fiber, acting by half-density derivative. On a sufficiently small base patch all smooth functions of compact support in the patch times any even harmonic therefore belong to the word span, by the raising calculation starting from basic cutoffs. The half-density flow actions transport the full local \(L^2\) space to the corresponding space on every transported patch. Base flows reach every point by connectedness, so the word span is full.

Given a competitor \(N\), [TD §10](transplant.md) recovers its smooth submersion \(\pi:N\to X\) and a smooth-function-preserving unital isometric embedding \(J\) over the base. Fiber isometries are taken in the conditional probability volumes. The same argument uses \(\nu_X\) in place of normalized base Riemannian volume. For vertical fields the divergence is still the conditional fiber divergence. At \(x_0\) the transferred brackets give (T13) and hence the point or dual form of \(J_{x_0}\) on each connected fiber component.

For clarity, these forms propagate to all fibers without any analyticity hypothesis. Integrating (T18) along a base flow carrying \(x\) to \(x'\) gives
\[
                 J_x T^M_{x,x'}=T^N_{x,x'} J_{x'} .
\]
Here \(T\) is pullback by the fiber transport diffeomorphism multiplied by the positive square root of its Jacobian in conditional volume. The base Jacobian cancels because the base probability is the same. Integration follows by differentiating the conjugated map on smooth functions. On the source the transports are projective half-density actions, and \(U T^M_{x,x'} U\) is again such an action, with the inverse transpose projective matrix, by (T1) and rotation equivariance. Thus if \(J_x\) on a component is a pullback or pullback followed on its input by \(U\), then \(J_{x'}\) on the transported component has the same form times a positive weight. That weight is one by unitality. Compositions of these flows cover the base. The continuous matrix \(JP\) distinguishes the two forms by their disjoint eigenvalue sets, so connectedness of \(N\) gives a single choice. In either form the map \(p:N_x\to Y\) is submersive at \(x_0\) by the skew projective derivatives \(Z_K P_0=[K,P_0]\) in TR, which span the projective tangent space. Submersivity propagates by these same diffeomorphisms. The map \(q=(\pi,p)\) is smooth by the matrix formula, and hence a surjective submersion.

For the direct form \(J=q^*\), the generator intertwining gives the desired Riemannian covering in equal dimension by TD. In the dual form \(J=q^*U\), set \(L'=U\Delta_M U\) on smooth functions. Then
\[
                       \Delta_N q^*v=q^*L'v .
\]
If the dimensions are equal, \(q\) is a finite covering. Restricting to a local inverse sheet shows that \(L'\) is the ordinary Laplacian of the metric transported from that sheet. These local metrics agree on overlaps because the principal symbols agree. Thus \(L'\) is an ordinary smooth Laplacian on \(X\times Y\), with probability volume \(q_*\mu_N=\nu_X\otimes\mu_Y\) by unitality and the isometry of \(q^*=JU\). Theorem S4 now contradicts source cyclicity. This rules out the dual form without having assumed a competitor fiber, metric or intertwiner.

The full source spectrum embeds with multiplicities in every competitor spectrum. The Weyl exponent forces at least the source dimension, and equality of the full spectra gives equal dimensions for a cyclic competitor. Uniqueness of the covering follows from density of the word span. \(\square\)

For instance dimension four permits the hypotheses of SH. On a flat two-torus take the horizontal lifts \(\partial_i+Y_{A_i}\) with \(A_1=\operatorname{diag}(-4,-1,5)\) and \(A_2\) symmetric with zero diagonal and all off-diagonal entries one. Give the fibers the round metric. The lifted fields are orthonormal and perpendicular to the fibers by definition. Their vertical commutator and its repeated brackets with the first lift span all six off-diagonal projective directions. Indeed the six nonzero differences of the diagonal entries are distinct, and the Vandermonde matrix from the first six positive powers is invertible. Further vertical brackets supply diagonal differences. The volume is the product, and §2 gives a single analytic binary likelihood meeting the separation requirement. The conclusion rules out any nonisometric cyclic competitor for this source, even one presented without projective coordinates.

## 9. A one-sided obstruction, including weighted competitors

There is a stronger way to use the transpose relation. It removes the determinant requirement on the second side, which is the difficulty for positive-dimensional fibers in SH.

**Theorem SO.** On the first side of S4 assume a Riemannian submersion, product probability volume \(\nu_X\otimes\mu_Y\) and a projective connection as in SH, with \(\dim X\le2\). Suppose only that \(U\Delta_M U\) is a smooth differential operator of order at most two. Then every horizontal lift has rotation vertical part. In particular the projective bracket hypothesis of SH precludes such a differential operator.

**Reduction.** The operator \(U\Delta_M U\) is symmetric in the product probability and kills constants. Its commutators with basic functions determine the same base cometric and the inverse-transpose connection, by (T1) and rotation equivariance. Thus it has the decomposition of S4 with some smooth symmetric vertical symbol \(G_-\). No positivity or determinant condition on \(G_-\) is needed. In fact the horizontal square terms have the required commutators, so their difference from the operator, after correcting the value on \(1\), is purely vertical and in divergence form by symmetry. Step 2 of S4 still gives
\[
     G_+(z;w)=(z\times w)^\top C(z\times w)
        -\sum_{i=1}^2(z^\top S_i w)^2 + B(z;w),                 \tag{SD5}
\]
for \(w\perp z\), where \(B\) extends to a skew biquadratic polynomial. Suppress a missing horizontal direction by padding with zero. Moreover the anticommuting operator \(L_B-M_h\) with \(h=(W_+-W_-)/2\) satisfies
\[
      \operatorname{tr}_{z^\perp} B(z)=\tfrac23 h(z).
                                                                    \tag{SD6}
\]
Indeed its matrix \(R\) in Step 2 is skew under pair exchange, so \(z^\top R(z)z=0\). The same computation as in SK gives (SD6).

Fix a base point with some \(S_i\ne0\). Write \(G_+(z;w)=w^\top H(z)w\) on orthogonal pairs, with \(H\) a homogeneous quadratic matrix from (SD5). Write \(c>0\) for the positive square root of the constant tangent determinant of \(G_+\). The following algebraic step uses this determinant alone.

### 9.1. The trace has exactly two poles

The trace must be
\[
            \operatorname{tr}_{z^\perp} G_+(z)
                 =2c+\xi(1-(e\cdot z)^2)^2                       \tag{SD7}
\]
for some unit \(e\) and \(\xi>0\). The two poles \(\pm e\) represent the same projective point. To prove it take independent complex binary variables \(u=(u_0,u_1)\), \(v=(v_0,v_1)\), and put
\[
 \begin{split}
 D&=u_0v_0+u_1v_1,\\
 Z&=(u_1v_0+u_0v_1,-i(u_1v_0-u_0v_1),u_0v_0-u_1v_1),\\
 W(u)&=(u_0^2-u_1^2,i(u_0^2+u_1^2),-2u_0u_1).
 \end{split}
\]
Write \(\bar W(v)\) for coefficient conjugation with the variables kept formal. Then \(Z^\top Z=D^2\), and \(W(u),\bar W(v)\) are perpendicular to \(Z\), null and of mutual pairing \(2D^2\). Set
\[
     T=W(u)^\top H(Z)\bar W(v),\qquad
     P=W(u)^\top H(Z) W(u),\qquad
     P^*(u,v)=\overline{P(\bar v,\bar u)}.
\]
The bidegrees of \(T,P\) are \((4,4),(6,2)\). On \(v=\bar u\), \(T/D^4\) is the tangent trace at \(Z/D\). The determinant in the null basis gives
\[
                   (T+2cD^4)(T-2cD^4)=PP^*.                     \tag{SD8}
\]
This holds identically by polynomial continuation from the real locus. The two factors on the left are coprime. Indeed the only possible common irreducible divisor is \(D\), and at \(v=(-u_1,u_0)\) one has \(Z=W(u)\), \(\bar W(v)=-W(u)\), hence
\[
              T=\sum_i\big(W(u)^\top S_i W(u)\big)^2\not\equiv0.
\]
For the last inequality factor as the restrictions of \(S_1\pm iS_2\) on the null conic. A zero restriction forces the corresponding matrix scalar and then both \(S_i\) zero by real trace-freeness.

Unique factorization splits \(P=P_+P_-\) up to a constant, with \(T\pm2cD^4=P_\pm P_\pm^*\) after positive rescaling. To see the latter, assign each prime of \(P\) to its unique left factor in (SD8). Both left factors are self-conjugate under \(*\), and are nonnegative and not identically zero on \(v=\bar u\). Each \(P_\pm\) has bidegrees summing to four. Since \(P_+(u,\bar u)\ne0\) for \(u\ne0\), its bidegree is \((2,2)\). Indeed a nonvanishing complex function on the unit three-sphere has zero winding along each phase circle, whereas bidegree \((a,b)\) gives winding \(a-b\). Thus \(P_-=F(u)\) is a binary quartic.

Its roots occur in antipodal pairs with equal multiplicities, since \(|F(u)|^2/|u|^8\) on the real locus is the excess trace and is unchanged under \(z\mapsto-z\). There cannot be three distinct roots. Write \(P_+=\mathbf u^\top M\mathbf v\), where \(\mathbf u=(u_0^2,\sqrt2u_0u_1,u_1^2)\), so \(D^2=\mathbf u^\top\mathbf v\). At each root \(u_j\), the identity \(P_+P_+^*=4cD^4\) as a polynomial of \(v\) forces
\[
    \mathbf u_j^\top M=\lambda_j\mathbf u_j^\top,\qquad
    M\overline{\mathbf u_j}=\lambda_j\overline{\mathbf u_j}.
\]
In fact both quadratic factors are multiples of \(D^2\), with conjugate constants by evaluating at \(v=\bar u_j\). For two nonantipodal roots the eigenvalues agree since \(\mathbf u_i^\top\overline{\mathbf u_j}\ne0\). Among at least three distinct roots the nonantipodal graph is connected, and three distinct quadratic Veronese vectors span \(\mathbb C^3\). Thus \(M\) would be scalar of modulus \(2\sqrt c\), making \(F=0\), a contradiction.

It follows that \(F\) has two antipodal double roots. Rotate the binary orthonormal basis to place them at \(u_0u_1=0\). This acts orthogonally on \(Z/D\), as is seen by viewing its coordinates as the traceless components of \(u u^*/|u|^2\). Now \(F\) is a nonzero multiple of \(u_0^2u_1^2\). This gives (SD7).

In these rotated spatial coordinates write \(e=e_3\). From the homogeneous trace identity
\[
 (z^\top z)\operatorname{tr}H(z)-z^\top H(z)z
           =2c(z^\top z)^2+\xi(z^\top z-z_3^2)^2
\]
one gets \(\sum_i (z^\top S_i z)^2=\xi z_3^4\) on the null conic. The two restrictions \(f_\pm(u)=W(u)^\top(S_1\pm iS_2)W(u)\) multiply to \(16\xi u_0^4u_1^4\), so \(f_+=a u_0^j u_1^{4-j}\) and \(f_-=(-1)^j\bar a u_1^j u_0^{4-j}\), using \(W(-\bar u_1,\bar u_0)=-\overline{W(u)}\). Positivity of \(\xi\) forces \(j\) even. For \(j=2\) the original complex quadratic is a multiple of \(z_3^2\) modulo \(z^\top z\). For \(j=0,4\) it is a multiple of \((z_1\pm i z_2)^2\) modulo \(z^\top z\). The consequence needed below is that \(e\) is a common eigenvector of all \(S_i\).

### 9.2. A forced sign at the poles

For a unit \(v\perp e\) put \(n=e\times v\), \(s=\sin\theta,\ r=\cos\theta\), \(z=sv+re\), \(w=rv-se\). The matrix of the symbol in the tangent frame \((n,w)\) is
\[
    \begin{pmatrix}
       c+\alpha s^2 & b s^2r+d s^3\\
       b s^2r+d s^3 & c-\alpha s^2+\xi s^4
    \end{pmatrix} .                                               \tag{SD9}
\]
Here \(\alpha,b,d\) can depend on \(v\). Indeed the entries differ from \(cI\) by \(O(s^2)\) at \(e\), since the trace excess is \(O(s^4)\) by (SD7) and determinant is \(c^2\). The first entry is quadratic in \(s,r\), the mixed entry cubic, and the trace determines the last. Constant determinant in (SD9) gives
\[
        bd=0,\quad c\xi=\alpha^2+b^2,\quad \alpha\xi=d^2-b^2 .
\]
The function \(d(v)\) is odd on the unit circle, by evaluating the mixed entry at \(s=1\) and replacing \(v\) by \(-v\). Hence it vanishes somewhere. There \(\alpha<0\), and \(\alpha\) cannot vanish anywhere by the three displayed equations. Thus \(\alpha<0\) everywhere.

At the orthogonal pair \(e,v\), the common eigenvector property kills the \(S_i\) terms in (SD5), and the skew terms cancel upon exchange of \(e,v\). Therefore
\[
        2 n^\top C n=G_+(e;v)+G_+(v;e)=2c-\alpha+\xi>2c .
\]
But \(G_+(e;v)=c\), so \(B(e;v)<0\) for every such \(v\). By (SD6),
\[
                                h(e)<0 .                          \tag{SD10}
\]

### 9.3. Compactness excludes the sign

Let \(O\subset X\) be the open set where the collection \(S_i\) is nonzero. The projective pole \([e(x)]\) varies smoothly there. For example the second moment matrix of the trace excess in (SD7) has a simple eigenline in the \(e\) direction, by rotation invariance and the strictly decreasing weight as a function of \((e\cdot z)^2\). Define on \(O\) the vector field
\[
                         a=\sum_i q_{S_i}(e) E_i .
\]
This is independent of the local orthonormal frame and choice of sign of \(e\). Write \(d_i=\operatorname{div}_{\nu_X}E_i\). Expanding the odd part of the squares defining \(W_\pm\) gives
\[
 h(z)=-\tfrac32\sum_i\big((E_i+d_i)q_{S_i}(z)
                                     +Y_{K_i}q_{S_i}(z)\big).
\]
At \(e\), the angular derivatives of each quadratic are zero by the common eigenvector property. This removes both the skew fields and any terms from differentiating \(e(x)\). Hence (SD10) implies
\[
                        \operatorname{div}_{\nu_X} a>0
                                 \quad\text{everywhere on }O .
\]
This is impossible unless \(O\) is empty. To justify integration across its boundary, let \(s(x)=(\sum_i\|S_i\|^2)^{1/2}\), so \(|a|\le s\) and \(|ds|\) is bounded on \(O\). Multiply by a smooth cutoff \(\chi(s/\delta)\), zero on \([0,1]\), one on \([2,\infty)\), between zero and one elsewhere. Integrating by parts on the closed base gives an absolute bound \(C\nu_X(0<s<2\delta)\to0\) for the integral of the cutoff times the positive divergence. Every fixed compact patch of \(O\) would eventually contribute its full integral. Thus \(O=\varnothing\), proving SO. \(\square\)

**Corollary SH+.** Under the source assumptions of SH, every closed connected smooth heat competitor with continuous likelihood, in any dimension, is a unique minimal-fiber Riemannian submersion onto the given source. Conversely all such submersions with the likelihood pulled back realize its law.

**Proof.** The proof of SH supplies a smooth surjective submersion \(q\) in either alternative. In the dual alternative \(\Delta_N q^*v=q^*U\Delta_M Uv\). Even without equal dimensions, evaluation at a local smooth section of \(q\) expresses \(U\Delta_M Uv\) using only the first two derivatives of \(v\), with smooth coefficients. This contradicts SO and the full bracket assumption. The direct case and the converse follow by the Laplacian and volume argument of TD. \(\square\)

Thus in the stated projective class full noncompact transport forces a unique base in dimension four, while the five-dimensional model has exactly two. The argument does not classify arbitrary two-dimensional fibers or arbitrary singular observation quotients.
