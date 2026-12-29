# All positive-gap words on one bounded-degree graph

**Theorem D.** Fix a closed connected smooth Riemannian manifold \(M\) of any positive dimension, probability volume, a positive heat time \(\tau\), and a complete finite Laplace cutoff through \(\Lambda\) containing nonconstants. For any \(a>0\) there is one connected countably infinite graph of bounded degree with edge length \(a\), positive stationary probability masses, and a reversible positive semidefinite stochastic step \(P\) of propagation at most \(a\). Its entire spectral subspace for \([e^{-\tau\Lambda},1]\) agrees isometrically with the specified band, including the unit and the action of the heat step. The stationary multilinear records agree for **all lengths** and all strictly positive integer waits with this single identification. The positive transition probabilities have a common positive lower bound for the chosen model.

More precisely there is a unital isometry \(U\) from the full continuum \(L^2\) into the weighted site space such that, for \(K=e^{-\tau\Delta}\) and each observed \(f\),
\[
                      P U=U K,\qquad
                      P M_{Uf} U= U K M_f .
                                                        \tag{D14}
\]
The isometry is constructed from the target and additional choices. No point map or previously fixed dictionary is assumed. Restricting it to the reached subspace gives the operator comparison determined by positive-gap words. This does not identify the full measure spaces, unrestricted simultaneous products, or a common realization for infinitely many heat steps. The graph may have exponential growth. In particular this does not imply a finite-dimensional separated Euclidean placement. For generic smooth metrics the [exponential word-rank bound](../dimensions_20261227/generic_growth.md) rules such placements out, even though Theorem D applies. The same statements include \(d=4\).

The proof uses the [sparse propagation lemma](degree_sparse.md), an extension of the signed high-channel calculation in [K](../dimensions_20261227/kernel_sparse.md). The finite conditional probabilities use the noise variables of [CV-A](../dimensions_20261227/curvature_five_anytime.md). Two changes matter at short times. The high layers include all the low-product residuals at their first level, irrespective of Fourier tails. Also the mass of a head inside its averaging pair is chosen close to one. The latter allows amplitudes near actual evaluations on the finite low spectrum, while the unboundedly many high coordinates satisfy the strong, propagated multiplication equation.

## 1. Low and high spaces

Write \(s=\tau/2\), \(K_s=e^{-s\Delta}\) and \(\beta=e^{-s\Lambda}\). Use a real orthonormal eigenbasis \(1,\phi_1,\ldots\) with eigenvalues \(\lambda_i>0\) on the nonconstant modes. Let \(f_p=\phi_p\), \(1\le p\le m\), be the nonconstant observed modes, with \(f=(f_1,\ldots,f_m)\), and let \(\mathcal C=\operatorname{conv} f(M)\). The origin is interior to \(\mathcal C\) since the tuple is centered with identity covariance and volume has full support. Put \(M_i=\|\phi_i\|_\infty\), \(b_i=e^{-s\lambda_i}\). The smooth heat density has a positive minimum \(c_*\) and
\(\sum_{i\ge1} b_i M_i^2<\infty\). We use only the usual polynomial eigenvalue count, polynomial eigenfunction supremum bound and strict heat positivity on a closed connected manifold, as in [the prior heat estimates](../reconstruction_20261226/dimension_bands_sphere.md).

For a large finite parameter \(R>\Lambda\) take \(I=\{i\ge1:\lambda_i<R\}\). The space \(H\) is the orthogonal complement of \(1,\phi_i\), \(i\in I\). Set
\[
      T=K_s|_H,\qquad A_p=\Pi_H M_{f_p}|_H,\qquad
      h_{pi}=\Pi_H(f_p\phi_i),\qquad
      C^p_{ij}=\int f_p\phi_i\phi_j \quad(i,j\in I).
\]
Let \(F_0\subset H\) be the span of the \(h_{pi}\) and the high eigenvectors of energy \(<2R\). Inductively let \(F_{k+1}\) be spanned by \(F_k,TF_k,A_1 F_k,\ldots,A_m F_k\) and all high eigenvectors of energy \(<2^{k+2}R\). Use layers \(H_0=F_0\), \(H_k=F_k\ominus F_{k-1}\) for \(k\ge1\). Their sum is dense. Each layer consists of smooth functions. The dimension bound \(\dim F_k\le\exp(C(1+\log R+k))\) follows by the finite branching recursion and polynomial eigenvalue count. Self-adjointness gives the one-layer displacement of \(T,A_p\) in both directions. Every \(H_k\) is orthogonal to the eigenspaces of energies \(<2^kR\), proving (D1). The convexity argument for (D2) applies. In particular **no smallness of individual high-basis functions in supremum norm** is assumed. Some have been obtained by orthogonalizing very small tails.

Use the [sparse lemma](degree_sparse.md) with parameters fixed below. Its head is \(V_*\oplus H_0\). Let \(\psi\) denote the vector of functions in the chosen orthonormal layer basis of \(V_*\), followed by zero coordinates for the second summand. Let \(\mathcal P=\int\psi\psi^{\mathsf T}=I_{V_*}\oplus0\). In this notation the required head matrices are \(D_{p,\rm head}=\int f_p\psi\psi^{\mathsf T}\). Write \(E c_{pi}=h_{pi}\) in the coordinates of \(H_0\). Then
\[
        \int f_p\phi_i\psi=(E_*c_{pi},0)^{\mathsf T},\qquad
        J c_{pi}=(E_*c_{pi}/\cos\vartheta,\ b c_{pi})^{\mathsf T}
                  \quad\text{on the head}.
                                                        \tag{D15}
\]
For each fixed \(p\) the matrix with columns \(c_{pi}\) has norm at most \(M_p\). The number of coordinates in \(I,\psi\) is polynomial in \(R\) for all fixed parameters of the lemma.

## 2. Conditional labels and the choice of constants

We need a finite probability space for each cell. In every cell there are centered, jointly orthonormal low labels \(Y_i\), \(i\in I\), and a column \(C\) of extra centered orthonormal labels orthogonal to all the \(Y_i\). The column has one entry at every ordinary cell and \(\dim V_*+\dim H_0\) at a head. Required third moments for \(1\le p\le m\) are
\[
\begin{split}
 \mathbb E Y_pY_iY_j&=C^p_{ij},\\
 \mathbb E Y_p CC^{\mathsf T}&=D_{p,\rm cell},\\
 \mathbb E Y_pY_i C&=
       \begin{cases} d'^{-1/2}Jc_{pi} &\text{at a head},\\
                      0 &\text{elsewhere}.
       \end{cases}
\end{split}                                             \tag{D16}
\]
Here \(d'\) is either 1 or a constant \(d_0<1\) close to one. The restriction of \(J\) to the head is understood. In addition, the labels need bounds
\[
             |Y_i-\phi_i(y)|\le4\epsilon M_i,\qquad
             |Y_i|\le2 M_i,\qquad \|C\|\le R^{C_0}
                                                        \tag{D17}
\]
on every outcome with an associated cubature point \(y\). The last exponent is fixed independently of large \(R\). The number of outcomes and a positive lower bound on their probabilities need only be uniform over cells for one chosen \(R\).

Choose \(0<\epsilon\le1/8\) so small that \(12\epsilon\sum_i b_i M_i^2<c_*/4\). Take an independent symmetric sign \(Z\) and define
\[
 c_0=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
 \alpha=\frac{1+\epsilon\sqrt{c_0}\,Z}{\sqrt{1+\epsilon^2}},\qquad
 \sigma^2=\frac{\epsilon^2(1-c_0)}{1+\epsilon^2},\qquad
 t=1-\sigma^2,\qquad r=\frac{1+\epsilon\sqrt{c_0}}{\sqrt{1+\epsilon^2}}.
\]
Then \(1/2\le c_0<1,\ \mathbb E\alpha^2=t,\ \mathbb E\alpha^3=1\). We have \(r>1/t\). For example \(t\ge1/(1+\epsilon^2)\) and \(1+\epsilon/\sqrt2>(1+\epsilon^2)^{3/2}\) in the specified range. Choose \(\delta>0\) small and finitely many continuous nonnegative \(u_l\) of positive integral such that
\[
 a_l=r\frac{\int u_l f}{\int u_l},\qquad
 \mathcal D=\operatorname{conv}\{a_l\}\supset
                 (1+2\delta)\mathcal C\ \cup\ t^{-1}\mathcal C.
                                                        \tag{D18}
\]
Indeed approximate the support function of \(\mathcal C\) uniformly by a finite set of evaluations, then take averages supported in small neighborhoods. The positive inner radius and the strict margins in \(r\) imply (D18).

Choose \(\vartheta,b>0\) small and \(d_0<1\) close to one, independently of \(R\), so that
\[
 \frac{\big((\sqrt{d_0}\cos\vartheta)^{-1}-1\big)^2+b^2/d_0}
            {\sigma^6}\sum_{p=1}^m M_p^2 <\frac18 .
                                                        \tag{D19}
\]
This fixes the parameters in the sparse lemma. After these choices \(R\) can increase to meet the bounds below. At the end just one large value is used.

Use one finite positive cubature for all products of up to three of the low functions and entries of \(\psi\), and for the \(u_l,u_l f_p\). Finite-dimensional convexity on the compact manifold gives such a cubature. Denote its random point by \(y\). Independently of \(y,Z\), let the \(V_i\), \(i\in I\), be independent centered random variables. For \(1\le p\le m\) the variable \(V_p\) is zero with probability \(1/2\) and takes the two values \(\pm\sqrt2\) with probabilities \(1/4\) each. All others are symmetric signs. Put
\[
       Y_i=\alpha\phi_i(y)+\sigma V_i,\qquad
       T_{pi}=V_p V_i-\delta_{pi}
\]
using a single representative of each unordered pair with at least one observed member. The \(T_{pi}\) are bounded by 2, centered, mutually orthonormal and orthogonal to all the \(V_j\). Diagonal pairs use the fourth moment 2. The low labels satisfy (D17) since \(M_i\ge1\), and have zero means and identity covariance. Their required third moments follow from \(\mathbb E\alpha^3=1\), centering and the joint sign symmetry of the \(V_i\).

The event \(\mathcal A=\{Z=1,\ V_1=\cdots=V_m=0\}\) has fixed positive probability. Define
\[
                W_l=\frac{\mathbf1_{\mathcal A}}{\mathbb P(\mathcal A)}
                                  \frac{u_l(y)}{\int u_l}.
\]
These are nonnegative, uniformly bounded, and satisfy \(\mathbb E W_l=1\), \(\mathbb E Y_p W_l=a_{l,p}\). Given positive semidefinite matrices \(N_l\) on the extra coordinates, take independent vectors of symmetric signs \(\omega_l\), independent of all variables above, and put
\[
              C_1=\sum_l\sqrt{W_l}\,N_l^{1/2}\omega_l .
                                                        \tag{D20}
\]
This vector is conditionally centered given the earlier variables. Its covariance is \(\sum_l N_l\), and its covariance weighted by \(Y_p\) is \(\sum_l a_{l,p}N_l\). At an ordinary cell use scalars \(N_l\) summing to one with barycenter the specified tuple \(D_{p,\rm cell}\), possible by (D18). Take \(C=C_1\) there. This proves the ordinary-cell assertions in (D16)–(D17).

## 3. Head labels despite arbitrary layer bases

The full entries of \(\psi\) may have very large suprema. We use them only in finite-dimensional moment calculations. All expectations in the truncation argument are on the fixed cubature. Put \(P_*=\dim V_*+\dim H_0\). Choose a large fixed exponent \(K_0\), set \(L=R^{K_0}\), and let
\[
 \psi'=\psi\,\mathbf1_{\|\psi\|\le L},\qquad
 \widetilde\psi=\psi'-\Pi_{\rm low}\psi',
\]
where the projection on each component uses \(1,\phi_i\), \(i\in I\), in the cubature space. Define
\[
 B=\mathbb E[\psi\psi^{\mathsf T}\mathbf1_{\|\psi\|>L}],\quad
 B_p=\mathbb E[f_p\psi\psi^{\mathsf T}\mathbf1_{\|\psi\|>L}],\quad
 G_0=\mathbb E[(\Pi_{\rm low}\psi')(\Pi_{\rm low}\psi')^{\mathsf T}].
\]
Then
\[
\begin{split}
 \mathbb E\widetilde\psi\widetilde\psi^{\mathsf T}&=\mathcal P-B-G_0,\\
 \mathbb E f_p\widetilde\psi\widetilde\psi^{\mathsf T}
                           &=D_{p,\rm head}-B_p+O(R^{C}/L),\\
 \big(\mathbb E f_p\phi_i\widetilde\psi\big)_{i\in I}
                           &=\big((E_*c_{pi},0)^{\mathsf T}\big)_{i\in I}
                                      +O(R^{C}/L).
\end{split}                                             \tag{D21}
\]
The errors are in matrix norm with an exponent independent of \(K_0\). Indeed \(\mathbb E\|\psi\|\mathbf1_{\|\psi\|>L}\le P_*/L\), using only \(\mathbb E\|\psi\|^2\le P_*\). Orthogonality of \(\psi\) to the low functions bounds every coefficient of the subtracted projection by \((1+\max_{i\in I}M_i)P_*/L\). Dimensions and low suprema grow at most polynomially. Consequently the projection's vector supremum is \(O(R^C/L)\), and the last two errors follow by expansion, with \(\mathbb E\|\psi'\|\le\sqrt{P_*}\). The first identity is exact by orthogonal projection. In particular \(0\le B,G_0\le I\). Choose \(K_0\) so the errors tend to zero. The norm of \(\widetilde\psi\) is bounded by a fixed polynomial in \(R\).

For each of the two possible \(d'\) define the matrix with unordered-pair columns
\[
          H_{pi}'=\frac{d'^{-1/2} J c_{pi}
                               -\mathbb E f_p\phi_i\widetilde\psi}{\sigma^3},
       \qquad F=\sum_{p,i} H_{pi}' T_{pi},\qquad
       G=\mathbb E FF^{\mathsf T}.
\]
The right side is symmetric when both indices are observed. Removing duplicate columns can only decrease the Gram matrix. By (D15), (D19), (D21) and the column bound on \((c_{pi})_{i\in I}\), we have \(0\le G\le I/2\) for large \(R\). In detail the squared operator norm of the concatenation before the truncation errors is at most the left side of (D19), and there are only \(m\) observed blocks of errors. The entries of the vector of \(T_{pi}\) are bounded and its length is polynomial in \(R\), so \(\|F\|\) is uniformly polynomial in \(R\).

Take \(C_0'=\alpha\widetilde\psi+\sigma F\). Its mean and its inner products with each \(Y_i\) vanish. Orthogonality gives
\[
\begin{split}
 \mathbb E Y_pY_i C_0'&=d'^{-1/2}J c_{pi},\\
 \mathbb E C_0' C_0'^{\mathsf T}&=t(\mathcal P-B-G_0)+\sigma^2 G,\\
 \mathbb E Y_p C_0' C_0'^{\mathsf T}
                        &=\mathbb E f_p\widetilde\psi\widetilde\psi^{\mathsf T}.
\end{split}                                             \tag{D22}
\]
For the first equality, only the continuum triple and \(\sigma^3\mathbb E V_pV_i F\) remain. For the last, the terms with one \(F\) vanish by centering or orthogonality to \(V_p\). The pure \(F F^{\mathsf T}\) term has zero \(Y_p\) moment by centering of \(f_p\) and parity under simultaneous negation of the \(V_i\).

It remains to obtain the missing covariance and weighted covariances from (D20). The exact desired increments are
\[
                      t B+U_0,\qquad B_p+E_p,
 \qquad U_0=t(I-\mathcal P)+\sigma^2(I-G)+tG_0\ \ge\ (\sigma^2/2)I,
 \qquad \|E_p\|=O(R^C/L).
\]
First assign \(t B\) and \(B_p\) simultaneously. For each discarded cubature atom \(y\), split its contribution \(t\psi(y)\psi(y)^{\mathsf T}\) times its mass among the matrices \(N_l\) using any convex representation of \(f(y)/t\) in \(\mathcal D\), available by (D18). The resulting positive matrices have precisely the required sums. To handle \(U_0,E_p\), choose \(c'>0\) with \(0,\pm c'e_p\) in \(\mathcal D\). At \(\pm c'e_p\) put the positive and negative spectral parts \(E_p^+/c'\) and \(E_p^-/c'\), where \(E_p=E_p^+-E_p^-\). Their total ordinary covariance is at most \(\sum_p\|E_p\| I/c'\), which is below \((\sigma^2/2)I\) for large \(R\). Assign the remaining positive matrix at zero. Resolve each of these points into convex combinations of the same \(a_l\). This completes the positive matrices \(N_l\) with the stated covariances. Their sum is bounded by \(I\) since the initial covariance in (D22) is positive.

Set \(C=C_0'+C_1\) using (D20). Its conditional centering contribution from \(C_1\) leaves all required cross terms unchanged. Equations (D21)–(D22) now give exactly (D16). The signs in (D20), the polynomial dimension and the bounds on \(W_l,N_l\) give (D17). All cell laws use a fixed finite set of outcomes at this \(R\), retaining repeated values as distinct outcomes. The changing convex coefficients affect the labels only. Thus a common positive floor for conditional outcome probabilities exists.

## 4. A bounded-degree quotient motion

Group the head coordinates of the sparse lemma into one vertex \(o\); the other vertices are the individual coordinates. On this set \(X\) join distinct vertices with nonzero \(S\) blocks and add a path through an enumeration. The resulting connected graph has degree at most \(R^C\), including at the head because its size is polynomial in \(R\).

Let \(\mathcal W\) be the countable set of finite words on \(X\setminus\{o\}\), including \(\varnothing\). For each word \(h\) make a copy of the graph on \(X\) by identifying its vertex \(o\) with \(h\) and each other vertex \(x\) with the word \(hx\). The union is a graph on \(\mathcal W\). Every nonempty word participates in its own copy at the head and in its parent's copy at one ordinary vertex. Hence the graph is connected of degree at most \(D\le R^C\), taking \(D\ge2\).

For clarity, the cells themselves are **all** \((h,x)\in\mathcal W\times X\), including the two distinct cells above every nonempty word. Let \(q(h,o)=h\) and \(q(h,x)=hx\) for \(x\ne o\). The head \((h,o)\) has conditional mass \(d_h=1\) if \(h=\varnothing\), and \(d_h=d_0\) otherwise, within its fiber under \(q\). The remaining cell in a nonsingleton fiber has mass \(1-d_0\). Denote these conditional masses by \(\ell_z\), \(z=(h,x)\).

We use a reversible stochastic motion \(B'\) on \(\mathcal W\) concentrated toward its root. Fix a small constant \(\xi>0\) with \(9\xi<\beta\), say \(\xi<1/20\), and set \(\rho=\xi^2/D\). Give words masses \(\nu_h\) proportional to \(\rho^{\operatorname{dist}(h,\varnothing)}\) using the new graph. The sum is finite by the degree bound. Choose a shortest-path parent at each nonroot vertex. Move to the parent with probability \(1-6\xi\), to children by reversibility, and across each remaining graph edge \(h h'\) with probability
\[
                          \frac{\xi}{D}\min(1,\nu_{h'}/\nu_h).
\]
Hold with the remainder. Adjacent ratios lie between \(\rho\) and \(1/\rho\). The total child probability is at most \(\xi^2\), and the off-tree probability is at most \(\xi\). Thus holding is at least \(4\xi\) and off the root at most \(6\xi\). Every allowed entry and every symmetric counting entry \(\widehat B'_{hh'}=\sqrt{\nu_h/\nu_{h'}} B'_{hh'}\) is at least \(R^{-C}\) for large \(R\). The off-diagonal norm on the tree is at most \(2\xi\), since a pullback from parent to children has squared norm at most the largest sum of child mass ratios, at most \(\xi^2\). The off-tree part has norm at most \(\xi\) by reversibility and row sums. Hence \(B'\) is positive semidefinite, and its norm off the constants is at most \(9\xi\). For the latter bound the form on vectors vanishing at the root has upper bound \(9\xi\). If a vector perpendicular to the constants had larger Rayleigh quotient, its span with the constants would contradict that bound by a nonzero linear combination vanishing at the root.

Give the cells masses \(\pi_z=\nu_{q(z)}\ell_z\). Define
\[
                        B_{zz'}=B'_{q(z),q(z')}\ell_{z'}.
\]
This is conditional averaging over each fiber followed by the lifted quotient motion. It fixes constants and is reversible, with norm at most \(9\xi\) off the constants. Its counting entries on allowed pairs are \(\sqrt{\ell_z\ell_{z'}}\widehat B'_{q(z),q(z')}\ge R^{-C}\), since \(d_0\) is fixed. In particular every \(S\) entry within a copy connects cells with such a lower bound, including diagonal entries. The quotient construction permits \(d_0\) to be arbitrarily close to one independently of the small norm of \(B\) off constants.

## 5. Positivity, the cutoff and the propagated identity

Replace each cell by the outcomes from Sections 2–3 with \(d'=d_h\) at its head and with its specified diagonal tuple elsewhere. The site masses are \(\pi_z\) times the conditional probabilities. In the orthogonal decomposition by the conditional unit, low labels \(Y_i\), high labels \(C\) and remaining components define the half-step \(P_s\) as follows.

* Use \(B\) on means and \(b_i B\) on each low channel in the probability coordinates of the cells.
* On the high coordinates of a function \(G\), normalized as \(\sqrt{\pi_z}\mathbb E_z(C G)\), use a separate copy of \(S\) for each \(h\) in counting coordinates on \(X\), with its full head block.
* Send all remaining components to zero.

This is self-adjoint and fixes \(1\). On an allowed pair of cells \(z,z'\), divide the site entry by \(B_{zz'}\) times the conditional probability of the destination outcome. The ratio is
\[
      1+\sum_{i\in I} b_i Y_i(z)Y_i(z')
             +\frac{C(z)^{\mathsf T} S_{zz'} C(z')}{\widehat B_{zz'}} ,
                                                        \tag{D23}
\]
where outcome arguments are implicit and \(S_{zz'}=0\) for different copies. Equation (D17) bounds the error in the low sum relative to the actual heat density at the two cubature points by
\[
                 12\epsilon\sum_{i\in I} b_i M_i^2+
                                  \sum_{i\notin I,\ i\ge1} b_i M_i^2<c_*/2
\]
for sufficiently large \(R\). The high term has magnitude at most \(R^C e^{-sR/2}<c_*/4\) by the sparse lemma, (D17) and the counting lower bound. On disallowed pairs all contributions vanish. Thus \(P_s\) is stochastic with connected support, holding probabilities and a positive floor on all its nonzero probabilities. The row support is bounded uniformly over sites for the one chosen \(R\), using the quotient degree and finite conditional cardinalities.

The \(Y_i\) as global functions of the sites are eigenfunctions with multipliers \(b_i\). Outside their span and the unit, \(P_s\) has norm below \(\beta\) by the bounds \(9\xi<\beta\), \(\|S\|<\beta\). The additional low eigenfunctions of energy above \(\Lambda\) also have multipliers below \(\beta\).

Define \(U1=1,\ U\phi_i=Y_i\) for \(i\in I\). For \(v\in H\), set
\[
        (Uv)(z,\text{outcome})=
            \frac{\sqrt{\nu_h}}{\sqrt{\pi_z}}\,
                     C(z)^{\mathsf T}(Qv)_x,\qquad z=(h,x).
\]
In each history the normalized high coefficients are \(\sqrt{\nu_h}Qv\). Since \(\sum_h\nu_h=1\), this defines an isometry, and \(P_s U=U K_s\) by (D3).

We verify \(P_s M_{Y_p}U=U K_s M_{f_p}\) on the full \(L^2\). It holds directly on the unit. On a low input \(\phi_i\), (D16) gives the correct constant and low coefficients, constant across the cells. The high coefficients of \(Y_p Y_i\) are supported at heads, where they equal
\[
                 \sqrt{\pi_{(h,o)}}d_h^{-1/2}Jc_{pi}
                         =\sqrt{\nu_h}Jc_{pi}.
\]
Equation (D3) sends these coefficients to \(\sqrt{\nu_h}QT h_{pi}\), as needed. On a high input \(v\) the conditional mean of \(Y_p Uv\) vanishes. Its high coefficients are \(\sqrt{\nu_h}D_p Qv\), which propagate to \(\sqrt{\nu_h} Q T A_p v\). Its low coefficient at \(Y_i\) in probability coordinates vanishes away from heads. At a head it is
\[
                 d_h^{-1}\langle Jc_{pi},Qv\rangle
                           =d_h^{-1}\langle h_{pi},v\rangle .
\]
The averaging in \(B\) takes this coefficient to the constant \(\langle h_{pi},v\rangle\) in every fiber. This is the desired low coefficient before multiplication by \(b_i\). The remaining channels are killed. These computations prove the propagated identity on every input, including arbitrarily long reached words.

Finally let \(P=P_s^2\). It is positive semidefinite, stochastic, reversible and has the claimed complete cutoff because the excluded absolute spectrum of \(P_s\) is below \(\beta\). The unit and the nonconstant observed functions give (D14) by applying the intertwining once more and using linearity. Iterating (D14) right to left and taking the final inner product with the unit proves equality of all the stationary words. For \(P\), each nonzero entry is at least the square of the preceding floor, and the degree remains bounded by the square of its preceding bound. Holding preserves connectivity upon squaring. Give all nonloop edges of the **actual support of \(P\)** length \(a\). This gives the specified finite propagation with \(a\) arbitrary and fixed. \(\square\)

## 6. Consequences and distinctions

For an arbitrary smooth target there is therefore no obstruction to a **single positive-step** comparison from bounded degree alone. This includes targets with infinite spectral support in some product of reached eigenfunctions. The [mixed-time interpolation obstruction](../dimensions_20261227/spectral_graph.md) shows why the same construction cannot in general be made simultaneously for infinitely many heat times on one locally finite support. The dependence on the one step enters already in the filtration, the list of normalized matrix letters and the signed high motion.

For the generic class with \(p\) letters including the unit for which [the rank bound](../dimensions_20261227/generic_algebra.md) holds, every realization has at least \((p^k+p)/2\) sites in each radius-\(k\) support ball for \(k\ge1\). Theorem D supplies one with at most \(D^k\) for some finite \(D\) after counting with a holding option. Thus the growth order is exponential in this class. This does not prove the least possible base of exponential growth. It also does not select a finite \(n\) when the microscopic dimension means separated Euclidean placement with bounded jumps.

The auxiliary cutoff \(R\), the tree depths and all calibration constants are fixed when the model is chosen. The proof has no comparison by a limit of chains. It uses an invisible kernel and neither asserts nor requires that \(U\) preserve multiplication without the positive step.

## 7. Finite and infinite sets of prescribed times

**Corollary D-finite.** For every finite list of positive times \(\tau_1,\ldots,\tau_u\), the same sites, masses, graph, full-space isometry and observed band can be used for all the times simultaneously, with a separate reversible positive semidefinite step \(P_j\) for each time. The common graph has bounded degree and edge length \(a\). Every mixed word with positive waits composed from this list agrees, including arbitrary orders of the different steps. No algebraic relation among the times is required. There is no prescribed semigroup law on the hidden space.

**Proof.** Use \(s=\min_j\tau_j/2\) in the large-energy estimates. Take the minimum heat density and minimum cutoff multiplier over the finitely many half steps in the choices of \(\epsilon,\xi\). In the recursion for \(F_{k+1}\) include \(T_j F_k\) for every \(T_j=e^{-\tau_j\Delta/2}|_H\). This is still a finite branching recursion and each operator has the required displacement and bound (D1). Use [Section 8 of the sparse lemma](degree_sparse.md) and form the graph on \(X\) from the union of their supports. The conditional laws and \(B\) do not depend on \(j\). For half step \(j\) use the corresponding low eigenvalues and \(S_j\) in (D23). Its strict positivity on every allowed pair holds simultaneously for large \(R\). Square as before to obtain \(P_j\). All identities (D14) use one \(U\), proving the mixed records. In fact the half-step supports coincide, and so do the squared supports. \(\square\)

**Corollary D-infinite.** Suppose a reached eigenfunction \(\phi\) and an observed \(f\) have \(f\phi\) supported on infinitely many energies. Every finite list of positive times admits the common bounded-degree construction, but no infinite set of distinct times admits a common locally finite union support for the full mixed records. Furthermore, along lists of \(u\) distinct times the minimum possible maximum one-step union ball size tends to infinity as \(u\to\infty\).

**Proof.** The interpolation argument is the one in [SG](../dimensions_20261227/spectral_graph.md). We give the quantitative finite version. For the common reached isometry, site evaluation rows \(h_x\) satisfy \(K_t h_x,M_f K_t h_x\in\operatorname{span}\{h_y:y\in B_1(x)\}\) for every listed time \(t\), by the adjoint of (D14) on the reached space. The common isometry follows by joining mixed half words, and the same argument works for any comparison. If the maximum ball size is \(D\) and \(u>D\), then each \(h_x\) is supported on at most \(D\) energies. Indeed the matrix \(e^{-t_i\lambda_j}\) on distinct lists has rank the smaller list size, by the exponential Chebyshev property obtained by induction using Rolle's theorem. Applying the same interpolation to the actual support of \(h_x\) shows that each \(M_f\Pi_\lambda h_x\) lies in the span of the neighbor rows, hence is supported on at most \(D^2\) energies. At the eigenvalue of \(\phi\), the projections of the rows span the entire finite-dimensional reached eigenspace. Thus \(f\phi\) has finite spectral support, a contradiction. In particular \(D\ge u\) under the infinite-product hypothesis. For infinitely many distinct times repeat this argument with the finite ball size at each individual site. Every row has finite spectral support, and each finite union of neighboring supports is finite, yielding the same contradiction without a uniform degree bound. \(\square\)

In particular a generic smooth source with a square of infinite spectral support exhibits this distinction. The finite and infinite assertions both concern **common** mixed records and the union support, with no requirement that a discrete semigroup approximate continuous time.
