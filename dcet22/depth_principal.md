# DPE. A twelve-coordinate upper bound for the remaining ten-dimensional case

**Theorem DPE.** For the principal pair in [H10](hom_ten.md), including every same-dimensional finite quotient and both arbitrary positive metric scales, the minimum lies in \(\{11,12\}\) at one prescribed positive time or one common compact positive interval. The upper construction in twelve coordinates uses a whole lattice at fixed positive spacing, positive stationary law, bounded representatives, reversible positive semidefinite steps and the complete closed cutoffs. The same law and identification can work on a ray with jump bounds uniform on compact subintervals. The lower bound is [NH](../dimensions_20261227/duality_max_multiplicities.md). The proof supplies no exclusion or realization at eleven.

The key point is to tolerate **polynomial growth** of a symmetric matrix extension off the physical subspace. Sections 1–2 convert it at arbitrary prescribed positive times, using the compact orbit of the letters. Section 3 builds the extension on eleven label coordinates using highest vectors inside the principal weight subspaces.

## 1. A polynomial identity with positive weights

Write \(F=(f_1,\ldots,f_b)\) for the centered real orthonormal observed letters and \(C=\operatorname{conv}F(Y)\). By homogeneity the image \(K=F(Y)\) is compact real algebraic, as in [SF §6](../dimensions_20261227/duality_max_frame.md). It lies on the sphere \(\sum f_i^2=b\) and \(C\) contains a neighborhood of zero. For each \(\delta>0\) there are finitely many real polynomials \(q_l\) and vectors \(a_l\in(1+\delta)C\) such that on \(K\)
\[
             \sum_l q_l^2=1,\qquad \sum_l a_l q_l^2=F.           \tag{DPE1}
\]
One may include a fixed positive constant weight assigned to zero.

Here are details avoiding any assumption of a bounded substitute tuple. First every polynomial strictly positive on \(K\) agrees there with a finite sum of squares. In the ring of polynomial restrictions let \(\mathcal P\) be the cone of sums of squares. For each monomial \(v\) there is \(B\) with \(B-v^2\in\mathcal P\), by the sphere identity and multiplication of bounds. Cauchy–Schwarz in sums of squares gives the same for any polynomial, and completion of squares gives \(B'\pm v\in\mathcal P\). Thus one is an algebraic interior point. If a strictly positive polynomial is outside the cone, separate it by a real linear functional nonnegative on the cone, nonpositive on that polynomial and normalized at one, using algebraic Hahn–Banach separation of the interior. Multiplication by each variable on the resulting inner product space of polynomial classes has norm at most \(\sqrt b\), again by the sphere identity. After completion these multiplications are commuting bounded self-adjoint operators satisfying every relation of \(K\). Their joint spectrum lies in \(K\), so the functional evaluated on a strictly positive polynomial, the quadratic form on the constant vector, is strictly positive. This contradiction proves the assertion.

Choose finitely many points \(a_l\) in \((1+\delta)C\) with convex hull containing \(C\) in its interior, including \(0\) and \(\pm c e_p\) for some \(c>0\). Set aside a small constant reserve on all these points with sum less than one, a positive part fixed at zero. The residual affine targets still lie in the interior of the rescaled polytope. Continuous barycentric weights for them exist by triangulating the polytope. Approximate the weights uniformly on \(K\) by polynomials. Correct all affine errors exactly by a fixed linear right inverse of the matrix with columns \((1,a_l)\), leaving the fixed reserve at zero untouched. Approximation can be close enough to leave every other weight strictly positive. Apply the preceding sums-of-squares assertion to these weights. This gives (DPE1).

## 2. Polynomially growing symmetric extensions suffice at arbitrary times

Suppose \(Q_0:L^2(Y)\to\ell^2(I)\) is a real isometry with pure energy slots of energies \(\lambda_i\), labels \(z_i\in\mathbb N_0^q\) of bounded multiplicity and \(1+\lambda_i\asymp(1+|z_i|)^2\). Assume symmetric finite-displacement matrices \(D_p\) satisfy
\[
                   D_p Q_0=Q_0 M_{f_p},\qquad
          |D_p(i,k)|\le C(1+\lambda_i)^C                         \tag{DPE2}
\]
as finite row identities. We prove the stated upper comparison in \(q+1\) coordinates. Use [O1](../dcet2/orders_replication.md), especially its Section 3, on half times \(s\in[t_0/2,t_0]\), with \(t_0>0\) arbitrary. Fix its constants \(\delta,\vartheta,b_0,d_0\), writing \(b_0\) for its head parameter. For (DPE1) use this \(\delta\), and denote the constant weight at zero by \(\eta>0\). Evaluate polynomials in a fixed monomial order. Each polynomial and its adjoint have the correct physical action by (DPE2) and commutation on the physical subspace. Stack the operators \(q_l(D)\) as a column \(W\), with scalar mark \(a_l\) on its \(l\)-th component. Then
\[
 W^*WQ_0=Q_0,\qquad W^*\operatorname{diag}(a_{l,p})WQ_0=Q_0M_{f_p}.
\]
These equalities are coordinatewise and all the columns on the represented subspace are square summable. Formally unbounded matrix compositions use finite rows and columns throughout. The entries of \(W\) still have polynomial growth.

Fix a large auxiliary energy \(R\). Write \(H\) for the physical space of energies \(\ge R\), \(Q:H\to\ell^2(I_{\ge R})\) for the restriction, and \(A_p\) for the compressed multipliers on \(H\). Restrict \(W\) on its **input** to \(I_{\ge R}\), keeping all output rows. The two preceding formulae remain valid there with \(Q,A_p\). Take diagonal weights \(U,V_0\) on \(H\), also on its coordinate slots, given by the cosine and sine of an angle \(\theta\). Set \(\theta=\vartheta\) up to \(\sqrt{1+\lambda}= \sqrt{1+R}+C_2\), then increase linearly to \(\pi/2\) over length \(L\), then keep it constant. For this argument assume in addition that nonzero **physical** letter blocks change \(\sqrt{1+\lambda}\) by a uniformly bounded amount. This holds in Section 3 by the Casimir formulas. Choose \(C_2\) larger than this change. Then every high projection of a low-letter product is in the first finite high window \(H_0\) where \(\theta=\vartheta\). Let \(V_*\) be the finite physical high space through the end of the rotation, and \(E:H_0\hookrightarrow H\) the inclusion.

The adjustment
\[
       B_p=V_0^{-1}(A_p-U A_p U)V_0^{-1}-A_p
\]
is supported in a finite high window of width \(C_2+L+O(1)\) in the square-root energy variable. Its norm is \(O_\vartheta(L^{-2})\) uniformly in \(R\). Indeed on each energy pair the scalar factor is \((1-\cos(\theta_i-\theta_j))/(\sin\theta_i\sin\theta_j)\). For the operator norm partition square-root energy into intervals of unit length, so only a fixed number of neighboring interval blocks meet each interval. On one such block the numerator acts by a sum of three separated multipliers with total norm \(O(L^{-2})\), by subtracting a common angle \(\theta_*\) and writing
\[
   1-\cos(a-b)=(1-\cos a)+\cos a(1-\cos b)-\sin a\sin b ,
             \qquad a=\theta_i-\theta_*,\quad b=\theta_j-\theta_* .
\]
Both arguments are \(O(L^{-1})\). This estimate does not count individual eigenvalues.

In the \(\sqrt\eta I\) part of \(W\), on that finite slot window alone, put a bounded tuple of symmetric matrices with components \(Q B_p Q^*/\eta\) in place of the zero marks. Take \(L\) sufficiently large to realize it by compression of the fixed scalar alphabet \(\{\pm c e_p\}\subset C\): stack square roots of the effects \(I/(2b)\pm Q B_p Q^*/(2c\eta)\). Absorb this isometry into \(W\) on the indicated rows. The new diagonal marks \(D'_p\) now give \(W^*D'_pWQ=Q(A_p+B_p)\), and the ordinary identity persists.

On the high input slots form the column operator
\[
            Z=\begin{pmatrix} Q^*_*\ U\\0\\ W V_0\end{pmatrix},
\]
where \(Q^*_*\) means \(Q^*\) followed by projection to \(V_*\). The head is \(V_*\oplus H_0\), with marks \((\Pi_{V_*}A_p|_{V_*})\oplus0\). The ordinary slots have marks \(D'_p\). Denote the combined marks by \(\mathcal D_p\), set \(\mathcal Q=ZQ\), and let \(\mathcal J\) be supported in the head as \((E_*/\cos\vartheta,b_0 I)^\top\) as in O1. Then
\[
 Z^*\mathcal Q=Q,\qquad Z^*\mathcal D_p\mathcal Q=Q A_p,
                  \qquad Z^*\mathcal J=QE.
\]
These follow from \(U^2+V_0^2=I\), the definition of \(B_p\), and the angle on \(H_0\). The head has exactly the required form. The analysis \(\mathcal Q\) is isometric since the ordinary polynomial rows restrict to bounded physical multiplications and the coordinate equalities give their ordinary Gram, first on finite energy vectors and then by continuity.

Use \(S_s=Z\operatorname{diag}(e^{-s\lambda_i}) Z^*\). All its identities in O1 now follow directly. The norm is \(O(e^{-cR})\) uniformly by splitting the heat evenly, the polynomial column bounds and the at most polynomial number of slots through each energy. For finite displacement collapse the coordinate cube of side \(C_3(1+\sqrt R)\) to zero by soft thresholding each nonnegative coordinate at that length. For large fixed \(C_3\) it contains the finite window just used and all the head inputs. The map is Lipschitz, occupancy increases only by a polynomial in \(R\), and all other nonzero entries have their previous bounded displacement. Thus \(Z\) and \(S_s\) satisfy the geometric hypotheses of O1 independently of \(R\). Its proof applies throughout the interval as in [HB §7](../dcet21/hom_blocks.md), then squares and takes powers to cover the ray. This proves the \(q+1\) bound. No assertion of commutation on the hidden space is used.


## 3. Eleven label coordinates for the principal pair

On the connected cover of (H10) identify the quotient with \(G=\operatorname{Spin}(5)\) by \((g,k)\mapsto g\iota(k)^{-1}\). The Laplacian is a positive combination of the full \(G\) Casimir and the right \(K=SU(2)\) Casimir. Use the Peter–Weyl splitting into \(\overline V_\lambda\otimes V_\lambda\). On the left use the ordinary orthogonal chain \(G\downarrow\operatorname{Spin}(4)\downarrow T^2\), retaining both weights of the product torus. On the right use the **same chain** after choosing the compact torus to contain the circle of \(K\). These chains have two top coordinates and four internal coordinates per side. The restriction to \(\operatorname{Spin}(4)\) is multiplicity-free, and its two rank-one representations have simple product weight lines. Tensoring with any fixed \(G\)-representation moves each coordinate by \(O(1)\) by the restriction argument in [L §7](../dimensions_20261227/duality_max_groups.md). Lie algebra actions also have this property since the adjoint representation tensored with \(V_\lambda\) acts by an intertwiner. Products of boundedly many such actions have polynomial norm in \(1+|\lambda|\) by the Casimir estimate.

Use \(K\)-weights in the convention with roots \(\pm2\). In the right factor write the \(K\)-summand of highest weight \(j\ge0\) as
\[
                  W_j\otimes H_{\lambda j},\qquad
         H_{\lambda j}=\{v\in V_\lambda[ j ]: E_+v=0\},
\]
with \(V_\lambda[j]\) the **whole** weight-\(j\) space, and \(E_+\) the raising operator. The tensor isometry is fixed by taking the unit highest vector to the indicated highest coefficient and the other weights by normalized lowering. Enlarge \(H_{\lambda j}\) isometrically to \(V_\lambda[j]\). The latter is spanned by a subset of the right chain lines since \(j\) is an integral linear combination of their two torus weights. Use one additional coordinate for the magnetic weight in \(W_j\). Together there are \(2+4+4+1=11\) integer coordinates, clearing half-integers if necessary. The top weights control all the others linearly, and each enlarged summand has assigned energy
\[
                 \lambda_{\rm en}=c_G C_G(\lambda)+c_K C_K(j),
                            \qquad c_G,c_K>0.
\]
In particular \(1+\lambda_{\rm en}\asymp(1+|\lambda|)^2\). Bounded increments in the top weight and in \(j\) imply bounded increments of \(\sqrt{1+\lambda_{\rm en}}\). Passing to absolute coordinate values and to the two real slots per complex index costs only a bounded multiplicity.

We check the nontrivial assertion that the multiplication and its adjoint can be lifted with bounded displacement and polynomial entries, despite the absence of an orthogonal basis of bounded changes inside the principal multiplicity spaces. In the product formula [FO (6)](../dimensions_20261227/duality_max_fock.md) the right map is a \(G\)-intertwiner
\(T:V_\lambda\otimes V_\nu\to V_{\lambda'}\) of norm at most one, with fixed \(\nu\). The left factor already has the asserted property. Split the fixed right input into finitely many \(K\)-types \(W_b\), choosing a fixed isometric copy \(i_b:W_b\to V_\nu\). For each output \(j'\) in \(W_j\otimes W_b\) let \(C:W_{j'}\to W_j\otimes W_b\) be an isometric Clebsch–Gordan inclusion. The rank-one tensor rule gives only one copy, \(|j'-j|\le b\), and the magnetic weight changes by the fixed input weight. Schur's lemma gives the right multiplication block as the magnetic coupling times the reduced map
\[
    H_{\lambda j}\longrightarrow H_{\lambda' j'},\qquad
       v\longmapsto T(i_v\otimes i_b)C e_{j'} ,
\]
where \(i_v\) is the \(K\)-intertwiner sending the unit highest vector to \(v\). This formula follows by composing the original map with \(C\) and evaluating on the highest vector. All other magnetic components of that copy then follow by equivariance.

Expand \(C e_{j'}\) in the magnetic basis. Its variable factors have weights \(j-2l\) with \(0\le l\le b\), because \(j'\ge j-b\). Replace \(i_v e_{j-2l}\) by
\[
                 \frac{E_-^l v}{\sqrt{l!\,j!/(j-l)!}}
\]
on the whole \(V_\lambda[j]\), using only \(l\le j\). The resulting map \(R:V_\lambda[j]\to V_{\lambda'}[j']\) is a finite combination of fixed-order Lie derivatives followed by fixed tensor components. It has bounded displacement and polynomial norm, and already agrees exactly on the physical input. Its adjoint may leak. On the physical output \(R^*\) can have contributions only in input \(K\)-types of highest weight \(J\) with \(|J-j'|\le b\), since the fixed tensor adjoint changes the type within this bound and Lie actions of \(K\) preserve it. Thus \(j\le J\le j+2b\). Let \(B\) be the \(K\) Casimir in the input right factor, normalized to \(J(J+2)\). Replace \(R\) by
\[
       R\prod_{J=j+1}^{j+2b}
        \frac{B-J(J+2)I}{j(j+2)-J(J+2)} .
\]
The extra factor is the identity on the physical input and annihilates all possible unwanted components of the adjoint on the physical output. It has bounded degree, denominators of modulus at least one, polynomial norm, and bounded displacement on the right chain. This proves both required restrictions. The number of tensor-copy maps per top pair is bounded by \(\dim V_\nu\) and the normalization ratio of dimensions by its square root, as in FO. All fixed observed functions are finite combinations of these matrix coefficients, because the full and right Casimirs commute and the full one has a strictly positive coefficient. For a real letter symmetrize the extension and realify, keeping both physical actions.

A same-dimensional finite quotient is handled by first pulling back its physical space to this cover. The cover multiplication extension retains both identities there, and the original observed orbit is still algebraic. This verifies the hypotheses of Sections 1–2 on eleven coordinates and proves DPE. \(\square\)

The unresolved step to eleven **spatial** coordinates is substantial. The full right weight space retains one growing redundant coordinate in place of the kernel of \(E_+\). Formula (DGV1) by itself leaves linearly growing residual multiplicities in the complexity-two case. Generic bases adapted to the subgroup can be explicitly constructed by [Turner, Rowe and Repka](https://arxiv.org/abs/math-ph/0511052), but the orthogonalization step alone supplies no bounded-change estimate. The upper proof here requires neither a sparsity assertion about such an orthogonalization nor an identity on unobserved high directions.
