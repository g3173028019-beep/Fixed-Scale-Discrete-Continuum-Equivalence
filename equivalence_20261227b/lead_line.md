# Linear growth forces finite multiplicity and a one-variable geometry

## 1. An obstruction at one step without a genericity hypothesis

Work in the real reached Hilbert space \(\mathcal H\) of the all-order positive-gap record at a single heat time \(\tau>0\). Use the smooth source and the countable reversible realization of [CG](../dimensions_20261227/curvature_growth.md). Let \(f\) be any real observed nonconstant eigenfunction of the positive Laplacian, of eigenvalue \(\lambda>0\). Put \(K=e^{-\tau\Delta}\), \(A=M_f|_{\mathcal H}\). The operator \(A\) is recovered by solving for the unique bounded multiplier in the known product \(KA\) on the reached space. This uses injectivity on the smooth side only. Every positive step length here is fixed.

Write \(h_x=U^*(\mathbf1_x/\pi_x)\) for the reached rows of a comparison, and suppose the ball about one site \(o\) has
\[
             c_o=\liminf_{R\to\infty}|B_R(o)|/R<\infty .       \tag{L1}
\]
Assume the support is connected, as follows from the complete finite cutoff. The liminf is over integers. This weak hypothesis includes a separated line with bounded jumps and allows highly inhomogeneous graphs.

**Theorem L.** The spectral multiplicity of \(A\) on \(\mathcal H\) is at most \(\lfloor c_o\rfloor\). More strongly the linear span of the heat-smoothed rows \(K h_x\) has rank at most \(\lfloor c_o\rfloor\) over \(\mathbb R(f)\). Every eigenspace of \(K|_{\mathcal H}\) has dimension at most two. On the regular locus of \(f\) every reached smooth function is constant on each connected component of a level of \(f\). In particular
\[
                 df\wedge d|df|^2=0
                   \quad\text{on the whole manifold}.          \tag{L2}
\]
A nonzero left side at just one point excludes a line for a single scalar probe. The conclusion does not require that its square be cyclic, that eigenvalues be simple or that the metric be generic. If \(\mathcal H=L^2(M)\) and \(d\ge2\), (L1) is impossible, even for a scalar whose values alone have differential rank one.

### Rank of a subspace under one multiplier

A real vector space on which every nonzero polynomial in \(A\) is injective embeds in its localization over \(\mathbb R(t)\) with \(t\) acting by \(A\). Here the hypothesis follows because every level of \(f\) has volume zero. At a zero use unique continuation for eigenfunctions. At a nonzero level a point of infinite order of \(f-c\) would contradict \(\Delta f=\lambda f\). Zeros of finite order lie in countably many regular hypersurface charts for derivatives of one order less, by the implicit function theorem. For the unique continuation input see [CT1](../dimensions_20261227/curvature_cuts.md).

For any finite dimensional real space \(W\subset\mathcal H\), write \(q\) for the rank of \(W\) over \(\mathbb R(t)\) after this localization. Then
\[
                        \dim(W+AW)\ge\dim W+q .                  \tag{L3}
\]
Indeed choose field coordinates using \(q\) members of \(W\) and clear a common denominator on a real basis. Order the vector monomials by component first and exponent second. The leading monomials in a row-reduced basis include at least one in every component, since the image of \(W\) contains a nonzero polynomial times each coordinate vector. Multiplication by \(t\) adds a leading monomial above the highest existing exponent in each component. These give \(q\) independent directions modulo \(W\).

### Applying the estimate before taking a closure

Set \(E_R=\operatorname{span}\{h_x:x\in B_R(o)\}\) and \(d_R=\dim E_R\). The two adjoint identities for the unit and \(f\) give
\[
                       K E_R+A K E_R\subset E_{R+1}.             \tag{L4}
\]
The first term has dimension \(d_R\). The field ranks \(q_R\) of \(W_R=K E_R\) are nondecreasing, so (L3) gives
\[
               d_{R+1}-d_R\ge q_R,\qquad
               c_o\ge \sup_R q_R .
\]
Connectedness and density of the range of \(K\) show that \(\bigcup_R W_R\) is dense. Choose a field basis \(v_1,\ldots,v_q\) inside that union. Every member \(w\) of the union is \(\sum_j r_j(f)v_j\) almost everywhere for rational functions \(r_j\). This identity holds outside finitely many pole levels by clearing denominators. On the sets where all the coefficients have magnitude at most \(N\), the sum uses bounded Borel functions of \(f\). Multiplying the identity by these indicators and taking \(N\to\infty\) gives \(w\) in the closed span of the bounded Borel translates of those \(q\) vectors. This is spectral multiplicity at most \(q\).

### From finite multiplicity to a differential test

Use smooth coordinates \((t,y)\) with \(t=f\) on a small product box around any regular point. Volume there has smooth positive density. For almost every \(t\), the restrictions of reached functions from any fixed countable list to the \(y\)-box lie in the span of the restrictions of \(v_1,\ldots,v_q\). Indeed bounded Borel translates have this property, and for each \(L^2\) limit take a subsequence converging in the transverse \(L^2\) space for almost every \(t\). Use smaller relatively compact product boxes to keep density bounded above and below.

Write \(a=|df|^2\). All powers of \(a\) belong to \(\mathcal H\), since on smooth reached functions
\[
         [[\Delta,A],A]=-2M_a .
\]
The heat-reducing space reduces the Laplacian by spectral calculus, and \(A\) preserves smoothness. If \(a\) varied transversely at any regular point, on a smaller product box the restrictions of \(1,a,\ldots,a^q\) would be independent for every \(t\). This contradicts the preceding paragraph. Hence \(a=A_0(t)>0\) locally, giving (L2) by continuity.

For any other smooth observed probe \(u\), all powers of \(u\) likewise belong to \(\mathcal H\). The identical slice argument gives \(df\wedge du=0\), so each observation is constant on each connected component of each regular level. If \(\mathcal H\) is the whole \(L^2(M)\), the slice test already excludes \(d\ge2\), by choosing arbitrary transverse functions. To pass from the observations to every reached smooth function in the general case we must show that heat cannot create transverse variation by transport through critical levels.

## 2. Geometry of the singular levels

First, no critical zero is possible. At such a point the leading term \(P\) of the Taylor expansion in normal coordinates has some finite degree \(k\ge2\) by unique continuation. It is harmonic for the Euclidean metric by the eigenfunction equation. Taking the lowest homogeneous degree in (L2) gives \(dP\wedge d|\nabla P|^2=0\). Contract with the radial field and apply Euler's identity. On the set \(P>0\) this yields
\[
      d\big(|\nabla P|^2 P^{-(2-2/k)}\big)=0 .
\]
There is a regular zero of \(P\) adjacent to a positive component. Indeed the mean on a centered sphere is zero, and a ball inside a positive component tangent to its boundary gives a nonzero derivative at a tangency by the boundary point lemma. In dimension one the harmonic leading term is already impossible. Approaching a regular zero from that component contradicts the displayed equation.

At every critical point \(p\) the Hessian \(S=\nabla^2 f(p)\), viewed as an endomorphism, has nonzero trace \(-\lambda f(p)\). The leading linear terms in (L2) show \(Sv\) and \(S^2 v\) are collinear for all \(v\). Thus \(S\) has one nonzero eigenvalue \(\xi\), of some multiplicity \(k\ge1\), together with possible zeros. In a small neighborhood let \(\Pi\) denote the smooth spectral projection of \(\nabla^2 f\) on the cluster near \(\xi\), separated from zero. At any regular point \(\nabla f\) is a Hessian eigenvector by (L2). Hence either \(\Pi\nabla f=\nabla f\) or \(\Pi\nabla f=0\). The second alternative, if it occurred at a regular point, would hold on an open set. This is impossible since the section \(\Pi\nabla f\) of the rank-\(k\) image bundle has derivative of rank \(k\) at \(p\), and this full rank in a local trivialization persists after shrinking. Consequently the critical set locally equals its zero set and is a smooth submanifold of codimension \(k\), tangent to \(\ker S\) at \(p\). The transverse Hessian is definite. The critical set is compact with finitely many connected components, each a nondegenerate critical submanifold.

We give the local tube argument because a single law \(|df|^2=b(f)\) across disconnected fibers has not been assumed. Near a connected critical submanifold \(C\) write \(c=f(C)\). With \(s\) the distance to \(C\), Taylor expansion in normal tubes gives \(|f-c|\asymp s^2,\ |df|\asymp s\), and the inward pointing normalized gradient is minus the radial unit field plus \(O(s)\), uniformly on \(C\). Its integral curves are unit geodesics by (L2). They decrease distance at speed at least \(1/2\) in a sufficiently small tube and reach \(C\) in finite time. Smooth geodesic extension and the radial estimate give normal incidence there. Uniqueness of the normal representation in the tube makes the curves radial. Thus \(f\) is constant on each connected parallel hypersurface. In codimension one the two choices of normal may give different functions on the two sides.

## 3. Why the heat preserves leafwise constants

Call a function basic here if it is constant almost everywhere on each connected regular hypersurface, for almost every level. The definition uses disintegration in regular coordinate boxes. Near an ordinary value, transport a compact connected level component by the normalized gradient for short signed distance \(s\). The tangential constancy of \(|df|\) and the geodesic equation give coordinates in which \(f=F(s)\), the metric is \(ds^2+g_s\), and the density \(J(s,y)\) satisfies
\[
             -F''(s)-(\partial_s\log J(s,y))F'(s)=\lambda F(s).
\]
Thus \(J(s,y)=j(s)J_0(y)\) throughout the strip. The same holds in the punctured normal tubes just constructed, with \(y\) on a connected component of the unit normal sphere bundle. A regular component at a critical value is still compact and disjoint from the singular components by the definite tubular description, so the same strip argument applies there. Each nearby connected parallel hypersurface in these charts is a full component, being compact and open in its regular level.

The orthogonal projection \(B\) onto basic functions averages in \(y\) with normalized \(J_0(y)\). Indeed the normal speed of \(f\) is constant on the hypersurface, so the normalized surface and disintegrated measures agree. It is smooth on smooth inputs. In the tubes, the volume expansion \(J(s,y)=s^{k-1}(J_*(y)+O(s))\) shows that the normalizing law is precisely normalized induced volume on \(C\) times uniform normal directions, restricted to that component. For \(k\ge2\) the average of a smooth function is smooth and even in signed \(s\) by replacing the unit normal by its negative. Such an even smooth function is smooth in \(s^2\) for \(s^2\ge0\), with a smooth radial extension, as follows from Taylor expansion with derivatives. For \(k=1\) and a connected double cover of \(C\) the same evenness applies. With two components choose one smooth unit normal and integrate in signed distance using its points on \(C\). The signed average is smooth across zero and supplies both sides at once.

On every regular strip \(B\Delta=\Delta B\) on smooth functions. Averaging commutes with the two normal derivatives and their scalar coefficient, and the integral of the tangential Laplacian vanishes on the compact hypersurface by the divergence theorem. Smoothness extends the equality across the critical set. In particular \(B\) preserves every Laplace eigenspace. Thus it commutes with heat, and the closed space of basic functions contains 1 and is invariant under the observed multipliers and the heat. It contains the reached space. Every smooth reached function is consequently constant along each connected regular level by continuity.

On any one regular strip, a reached Laplace eigenfunction at energy \(\nu\) now satisfies the ordinary equation \(-v''-(j'/j)v'=\nu v\). Its value and first derivative at one interior parallel hypersurface determine it on the strip. Unique continuation makes restriction to that strip injective on the eigenspace. Its dimension is at most two, as asserted. This proves Theorem L. \(\square\)
