# A local positive realization theorem for arbitrary closed manifolds

## 1. What the theorem establishes

**Theorem L.** Let \(Y\) be any closed connected smooth Riemannian manifold of dimension \(d\ge2\), with normalized volume \(\mu\) and positive Laplacian \(\Delta\). Let \(V\) be the entire real spectral band through a fixed finite \(\Lambda>0\). Fix a nonnegative integer \(m\). For every sufficiently small **positive** time \(\tau\), there are finitely many distinct sites in \(Y\), positive masses, and a reversible stochastic transition whose properties are as follows.

1. The entire transition band with multipliers at least \(e^{-\tau\Lambda}\) is exactly the evaluation of \(V\). Its action on \(V\) is the actual heat step there, pointwise at every site. The operator may be chosen positive semidefinite on the full site space.
2. All joint static moments on \(V\) through degree \(m\) agree. The transition and its integer powers on this band agree exactly. For \(m\ge4\) this includes the product Gram form, every product staying in the space, and the projection of each pair product onto the band.
3. There are fixed constants \(C,c>0\) depending on the geometry and the chosen finite data such that every nonzero transition moves at most \(C\sqrt{\tau\log(1/\tau)}\). The time and distance variables here are expressed in fixed reference units, with \(0<\tau<1\). For any fixed \(\sigma>0\) one can arrange that the sites have separation at least \(c h\), covering radius at most \(C h\), and masses between \(c h^d\) and \(C h^d\), with \(h=\tau^{1/2+\sigma}\). The constants and the threshold may depend on \(\sigma\).
4. Under the preceding choice, \(|X|\) lies between constant multiples of \(h^{-d}\) and each row has at most \(C\tau^{-\sigma d}(\log(1/\tau))^{d/2}\) possible destinations. One may require the one-step support graph to be connected.

In particular for \(d=4\) the construction uses a single finite sample with nonzero separation and fixed transition. At a prescribed fixed radius of allowed jumps one can select a sufficiently small positive time once. The proof below uses quantitative estimates to prove existence for individual parameter values. It never identifies a limit of discrete spaces with the continuum. The finite realization is constructed **from** a proposed geometric model. This establishes a broad supply of exact local realizations. Identification from a discrete input needs additional criteria, and some bands are dramatically nonunique by [Theorem F1](finite_ambiguity.md). The sparse graph example in [curved_local.md](curved_local.md) has stronger support bounds and begins from an independent rule.

The argument gives the following useful variants. A larger fixed spectral space may be interpolated than the one declared observable. If all intermediate products required by some prescribed word family fit in it, every corresponding correlation is preserved. The same proof works with any fixed finite collection of extra smooth static moments. There is no claim that a positive graph generator can replace the positive transition.

## 2. Three quantitative ingredients

Use \(H_t=e^{-t\Delta}\), with symmetric kernel \(p_t(x,y)\). We first build a one-step matrix for a time \(t\); squaring it will give the theorem at \(\tau=2t\). A change by fixed factors in \(h\) will be absorbed into constants. In what follows constants may depend on the fixed manifold and test space. All norms of vectors and matrices of a fixed finite dimension are equivalent.

**Heat estimates.** For \(0<t<t_0\), on \(d(x,y)\le c_0\sqrt t\) the kernel is at least \(c_1t^{-d/2}\) for any fixed \(c_0\) with a corresponding \(c_1>0\). For every integer \(L\) there is \(C_L\) with
\[
          p_t(x,y)\le C_L t^L\quad
          \text{if } d(x,y)\ge C_L\sqrt{t\log(1/t)} .
\]
For any fixed derivative order \(j\) there is a bound \(C_j t^{-(d+j)/2}\) on derivatives in the second variable, uniformly in the first. To see the last assertion near the diagonal, use the uniform local heat expansion as a Gaussian times a smooth amplitude with bounded derivatives. In a derivative each first derivative of squared distance contributes \(O(d(x,y))\). A higher derivative of that squared distance is bounded. Gaussian decay absorbs powers of \(d(x,y)/\sqrt{t}\). Away from a fixed neighborhood of the diagonal the kernel and every fixed derivative are exponentially small. These estimates follow, for example, from [Neel and Sacchelli, Theorems 1.2 and 1.4](https://arxiv.org/pdf/2012.12888#page=5) in the compact Riemannian case, using a neighborhood inside the injectivity radius for the expansion. The probability normalization multiplies the usual kernel by a fixed constant. Only the stated inequalities for positive \(t\) are used.

**Uniform local independence.** Let \(U\) be any fixed finite-dimensional space of smooth functions with the property that no nonzero member vanishes to infinite order at a point. For an orthonormal basis vector \(\phi(y)=(\phi_i(y))\), there are constants \(c>0\) and an integer \(J\) such that, for every sufficiently small ball,
\[
       \int_{B(x,r)} \phi\phi^T\,d\mu\ \succeq\ c r^{d+2J} I .
\]
Indeed compactness of the unit sphere of coefficients times \(Y\) gives a uniform positive lower bound on the norm of the jets through some order \(J\). In a normal chart at \(x\), rescale the Taylor polynomial to a fixed unit ball. Equivalence of polynomial coefficient and integral norms gives the asserted bound after taking a square root and absorbing the uniform remainder \(O(r^{J+1})\). Smooth normal coordinate estimates are uniform by compactness. For a finite spectral space the no-flatness condition follows by applying polynomials of the Laplacian to isolate each eigenvalue and then using [Aronszajn's strong unique continuation theorem](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf). If all jets of a sum vanish, all jets of each spectral component vanish at the same point.

**Positive quadrature on a separated net.** Fix a finite list \(\mathcal F\) of smooth functions including 1 and a positive integer \(p\). There are positive probability rules \(\mu_h=\sum_i w_i\delta_{x_i}\) with mutual separation \(\ge c_p h\), fill distance \(\le C_p h\), \(c_p h^d\le w_i\le C_p h^d\), exact on \(\mathcal F\), and
\[
 \left|\int u\,d(\mu_h-\mu)\right|
       \le C_p h^p\|u\|_{C^p}\qquad(u\in C^p(Y)).            \tag{L1}
\]
Here \(p\) is fixed before choosing \(h\), and \(\mathcal F\) may contain nonanalytic products.

**Proof of the quadrature claim.** Choose a maximal \(h\)-separated set and use its Voronoi cells. Their boundaries have volume zero, each cell contains a ball of radius \(h/2\), and each is contained in a ball of radius \(h\). In exponential coordinates at its center, scaled by \(1/h\), each closed cell \(\Omega\) satisfies
\[
 B(0,1/2)\subset\Omega\subset \overline B(0,1),\qquad
                      (1-\eta)\Omega+B(0,c\eta)\subset\Omega
\]
for a uniform \(c>0\) and small fixed \(0<\eta<1/4\) once \(h\) is sufficiently small. For the latter assertion consider each competing center within \(3h\), of rescaled coordinate \(v\) with \(1\le|v|\le3\). The difference of its squared distance and that to the center, divided by \(h^2\), is \(|v|^2-2v\cdot z+O(h)\) uniformly on the rescaled unit ball by smoothness of squared distance near the diagonal. Shrinking toward 0 gains a margin \(\eta |v|^2\) up to \(O(h)\); shifts of size \(c\eta\) keep the inequalities strict. More distant competitors have no influence inside the unit ball. A slightly smaller \(c\) gives the ball inclusion in the interior, hence also across every boundary convention.

Let \(v(z)\) now denote the vector of nonconstant coordinate monomials of degrees \(1,\ldots,p-1\). The mean of \(v\) for the conditional volume on the rescaled cell is uniformly interior to the convex hull of \(v(\Omega)\). Indeed for every unit coefficient vector \(b\), the difference between the maximum of \(b\cdot v\) on \(\Omega\) and its mean is bounded below by a constant times the integral on the fixed inner ball of its maximum on that ball minus its value. This is positive uniformly by compactness and linear independence modulo constants. Conditional densities have a uniform lower bound on the inner ball. The same holds in the opposite direction. Choose a small fixed \(\eta\) and take a maximal separated net of fixed sufficiently small mesh on the shrunken cell. By uniform Lipschitz control of \(v\), the interior margin survives replacing the full hull by the hull of these finitely many interior nodes. Their number is bounded uniformly. The margin permits reserving a fixed small positive mass at each node: subtract that mass times each vector, divide by the remaining total, and the resulting mean is still in the hull. Distribute the remaining mass by a convex combination. This gives weights uniformly bounded below relative to cell mass. The case of a list with only the constant monomial is immediate. Distinct cells' nodes are separated by their uniform interior margin. Taylor's theorem in each chart proves (L1) before the next correction.

Choose a real basis \(F=(F_1,\ldots,F_b)\) of the span of the fixed list. The discrete Gram matrix of this basis for the preliminary rule is uniformly invertible by (L1). Correct the weights by the factor \(1+c_h\cdot F(x_i)\), solving the Gram system for the exact errors of integration of \(F\). Here \(|c_h|\le C h^p\). This retains positivity, mass comparability and (L1), while enforcing all the required moment equalities. \(\square\)

## 3. A symmetric correction using only near neighbors

We record the finite-dimensional lemma in the normalization of kernel entries, so the masses are carried by the matrix product. Let \(\Phi\) be the matrix whose rows are the basis evaluations of \(V\), \(D_w=\operatorname{diag}(w_i)\), and \(\Phi^*=\Phi^T D_w\). Use the analogous weighted adjoint on spaces of site functions. A symmetric kernel \(C(x_i,x_j)\) represents the self-adjoint map \(C D_w\). Denote that map by \(\mathscr C\).

**Lemma L2.** Fix a finite spectral space \(V\) and a small radius \(r>0\). Assume the quadrature (L1), with \(h\) and \(p\) such that
\[
                  C_p h^p r^{-p}\ll r^{d+2J}                 \tag{L2}
\]
where \(J\) is the uniform jet order above. Suppose the prescribed defect \(R\), a matrix with the same size as \(\Phi\), satisfies \(\Phi^*R=R^*\Phi\). Then there is a symmetric kernel \(C\) supported at distances at most \(r\) with
\[
 \mathscr C\Phi=R,\qquad
 \max_{i,j}|C(x_i,x_j)|\le C_0 r^{-B}\max_{i,\ell}|R_{i\ell}|.
\]
The exponent \(B\) depends only on \(d,J\), and can be chosen independently of \(p,h,r\). Here (L2) means the left side, with a constant for the cutoffs below, is less than half the local independence lower bound including its constant.

**Proof.** Cover \(Y\) by the radius-\(r/4\) balls centered on a maximal \(r/16\)-separated set. There are at most \(C r^{-d}\) centers. The graph joining centers of distance at most \(r/4\) is connected by subdividing paths in \(Y\). The corresponding pairs of balls have intersections containing balls of radius \(r/10\), using a midpoint. Each individual and intersection ball supports a nonnegative smooth cutoff \(\chi\le1\), equal to one on a smaller concentric ball of radius at least \(r/40\) and with \(C^p\) norm at most \(C_p r^{-p}\). Let
\[
                 J_\chi=\chi\Phi(\Phi^*\chi\Phi)^{-1}.
\]
This uses pointwise multiplication of rows. The local integral lower bound, (L1) and (L2) show that \(J_\chi\) exists with entries bounded by \(C r^{-(d+2J)}\) and \(\Phi^*J_\chi=J_\chi^*\Phi=I\).

Split \(R\) among the balls by assigning each row to one containing ball, obtaining \(R_b\). For any matrix \(T\) of this shape write \(S(T)=\tfrac12(\Phi^*T-T^*\Phi)\). The sum of \(S(R_b)\) vanishes. Choose a rooted spanning tree of the centers. For a non-root vertex \(b\) let \(S_b\) be the sum of the original \(S(R_c)\) over its descendant subtree including itself. On the intersection with its parent take \(J_\chi S_b\). Subtract it from \(R_b\) and add it to the parent's matrix, doing this for every edge using the original subtree sums. This is legitimate since \(S(J_\chi S_b)=S_b\). Each corrected matrix \(\widetilde R_b\) remains supported in its ball, has \(S(\widetilde R_b)=0\), and their sum is \(R\). Each subtree sum has norm at most \(C\max|R_{i\ell}|\) by disjoint row assignment and total mass one. Thus with \(b_0=d+2J\),
\[
                    \max|\widetilde R_b|\le C r^{-d-b_0}\max|R|.
\]

In each ball let \(J_b\) be its own right inverse above. The self-adjoint operator
\[
 \mathscr C_b=\widetilde R_b J_b^*+J_b\widetilde R_b^*
                     -J_b(\Phi^*\widetilde R_b)J_b^*
\]
sends \(\Phi\) to \(\widetilde R_b\) by the symmetry just imposed. Its kernel is supported on pairs inside the ball. Taking the sum over at most \(C r^{-d}\) balls gives the claim with \(B=2d+3b_0\). Factors of \(D_w\) occur only in the weighted adjoints and do not require any inverse powers of individual masses in this kernel estimate. \(\square\)

## 4. Proof of Theorem L

Take \(r=\sqrt t\), \(h=t^{1/2+\sigma}\), and prescribe an accuracy exponent \(L>B/2+3\). Choose a fixed integer \(p\) so large that \(p\sigma>L+d/2+1\) and \(p\sigma>(d+2J)/2\). All subsequent inequalities hold throughout some positive interval \(0<t\le t_0\) depending on these fixed choices. Use (L1) with an exact list consisting of every product of at most \(\max(m,2)\) band basis vectors including the unit. In an orthonormal spectral basis this gives \(\Phi^*\Phi=I\). The second inequality for \(p\) guarantees (L2).

Sample \(p_t(x_i,x_j)\) and set its entries at distances greater than \(C_L\sqrt{t\log(1/t)}\) to zero. Call the resulting symmetric kernel \(Q\). On the band we demand the action \(\Phi D_t\), \(D_t=\operatorname{diag}(e^{-t\lambda_i})\) in **mode** indices. Then the defect \(R=\Phi D_t-QD_w\Phi\) has symmetric \(\Phi^*R\). Its entries have absolute values at most \(C t^L\), since (L1) applied to \(p_t(x,\cdot)f(\cdot)\) costs at most \(C_p h^p t^{-(d+p)/2}=C_p t^{p\sigma-d/2}\) for each fixed basis function \(f\), and the deletion costs at most \(C_Lt^L\). Add the correction of L2. Its kernel is bounded by \(Ct^{L-B/2}\), in particular by \(Ct^3\), and is supported at distances \(\le\sqrt t\), where the uncut kernel is \(\ge c_1t^{-d/2}\). The corrected matrix \(P_t=(Q+C)D_w\) is reversible, nonnegative, and has row sum 1 by the prescribed column for the constant. Pairs of sites within distance \(\sqrt t\) have strictly positive entries, so the support is connected for sufficiently small \(t\) by the fill estimate and subdivision of geodesics.

We verify the full spectral cutoff. A rowwise interpolation identity alone would not suffice. Let \(T_t=[p_t(x_i,x_j)]D_w\) be the uncut sampled heat operator. Define \(B_t:L^2(\mu)\to L^2(w)\) by \(B_t u=(H_{t/2}u)(x_i)\). Then \(T_t=B_t B_t^*\), and \(B_t^*B_t\) differs from \(H_t\) by the error of the quadrature on
\[
                    p_{t/2}(x,\cdot)\,p_{t/2}(\cdot,y).
\]
The derivative bounds give a uniform kernel error at most \(C_p h^p t^{-d-p/2}=C_p t^{p\sigma-d}\). Enlarge \(p\) initially so that \(p\sigma>d+3\) as well. Thus the operator norm error is at most \(Ct^3\) by unit total mass. The finite nonzero eigenvalues of \(B_t B_t^*\) and \(B_t^*B_t\) coincide. The cut and correction change \(T_t\) by at most \(Ct^3\) in operator norm by the uniform kernel bounds. The variational characterization of eigenvalues therefore gives, for \(b=\dim V\) and \(\lambda_+>\Lambda\) the first omitted eigenvalue,
\[
              \lambda_{b+1}^{\downarrow}(P_t)\le e^{-t\lambda_+}+Ct^3,
              \qquad P_t\succeq -Ct^3 I .
\]
For \(t\) sufficiently small the first bound is strictly below \(e^{-t\Lambda}\), since the gap there is at least \(t(\lambda_+-\Lambda)e^{-t\lambda_+}\). The magnitude of any negative eigenvalue is also strictly smaller than this threshold. The interpolated \(b\)-dimensional space occupies exactly the wanted spectrum. Hence the stochastic matrix \(P=P_t^2\) has precisely the desired whole band at time \(\tau=2t\), is positive semidefinite, and has jumps of at most twice the stated length before adjusting constants. The squared matrix contains the initial local support because of the strictly positive diagonal.

Volume comparison on small balls and packing by the \(c h\) separation give both site counts and the stated upper bound on the number of neighbors. All prescribed moment identities use the very same rule. This proves L. \(\square\)
