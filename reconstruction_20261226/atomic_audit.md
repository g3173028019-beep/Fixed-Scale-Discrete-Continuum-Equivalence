# Independent audit of the local and bounded-degree constructions

26 December 2026. I checked [Theorem L](local_realization.md) and [Theorem U](bounded_degree.md) as a combined argument, including the interpolation and removal of signed tails. I found no mathematical obstruction to their stated conclusions. The following extensions are separate from this audit.

* [Finite protocols](atomic_audit_protocols.md) allow arbitrary prescribed finite insertion and delay patterns on analytic metrics even when the reached spectrum is infinite, with a sufficient uniform-jet criterion in the smooth case.
* [Prescribed sampling sets](atomic_audit_clouds.md) allow any sufficiently fine site cloud and weights arbitrarily close, relatively, to its Voronoi masses. A mass-weighted replacement estimate keeps the jump range independent of oversampling. Bounded degree follows on quasi-uniform clouds.
* [Four-insertion obstruction](atomic_audit_obstruction.md) exhibits a smooth embedded four-torus band whose exact fourth-order data force a jump of fixed size in the intrinsic band evaluation norm. It also gives a positive-definite version of the constructive theorems.

The [supplementary checks](atomic_audit_checks.py) test the two inverse-metric determinants, the relevant Laplace eigenfunction cancellations, angular moment powers through eight, a weighted replacement with a tiny site mass and a finite local-projection perturbation. They are exact symbolic and rational checks of individual mechanisms. The uniform analytic estimates and the manifold existence assertions rely on the proofs.

## 1. Source checks and notation

**Heat estimates.** [Neel and Sacchelli, Theorems 1.2 and 1.4, pp. 5–7](https://arxiv.org/pdf/2012.12888#page=5) give the uniform logarithmic estimate on compact localizable sets, the corresponding derivative upper estimate in the second variable, and the local expansion away from critical pairs, with positive leading coefficient and bounded derivatives of the remainders. Their convention for the generator is the negative of the nonnegative Laplacian in these notes. The compact manifold is complete and hence every compact family of pairs is localizable. Inside a fixed radius smaller than the injectivity radius there are no critical pairs in the Riemannian case, including the diagonal. Symmetry gives the first-variable bounds. Mixed derivative bounds in the two variables are unnecessary.

In U the away-from-diagonal use of the logarithmic estimate with error \(r_0^2/5\) indeed gives \(p_t\le\exp(-s^2/(5t))\) for \(s\ge r_0\), since \((-s^2+r_0^2/5)/(4t)\le -s^2/(5t)\). In L a term with \(k\) differentiated Gaussian factors and \(j\) total derivatives has at least \(\max(0,2k-j)\) factors of \(O(s)\) coming from singleton derivatives of the squared distance. Multiplying \(t^{-k}\) by these factors and absorbing them in Gaussian decay costs at most \(C_j t^{-j/2}\). The derivative estimate on the rest of the compact square is exponentially small by Theorem 1.2. A fixed change to probability measure affects only the constants.

**Jets.** [Aronszajn's strong unique continuation theorem, pp. 235–236](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf) applies locally to smooth second-order elliptic eigenfunction equations. For a finite sum of distinct eigenspace components, a polynomial in the Laplacian isolates any one component. If all jets of the sum vanish at a point, all jets of every component vanish there since each polynomial is a finite-order local operator. Hence every component vanishes. Compactness of the coefficient unit sphere times the manifold gives a single finite \(J\), since the open sets where the jet norm through \(J\) is positive are increasing and cover. This does not automatically give any jet bound for a linear span of products of eigenfunctions, a distinction respected in U.

## 2. L1 and L2

The local Voronoi geometry used for L1 is adequate. On the scaled unit ball, competing centers have scaled radii between 1 and 3, with a uniformly bounded number by packing. Smoothness of squared distance in a diagonal neighborhood gives the stated uniform affine approximation after division by \(h^2\). Shrinking by \(1-\eta\) creates the claimed fixed margin before choosing \(h\) small. Each Voronoi boundary is null because equality of two squared distances in the relevant normal neighborhoods has nonzero gradient by injectivity of the exponential map. The inner ball and the bounded conditional density give a uniform gap in each direction for the nonconstant monomials modulo constants. This permits a fixed finite net in each contracted cell, with positive reserved mass at every site. The global Gram correction is \(1+O(h^p)\) relative to these weights. All pair products of the fixed basis used in that correction are smooth, so preliminary Gram convergence follows from the same rule.

The skew transport in L2 has the right sign and normalization. At vertex \(b\) the skew of the corrected defect is the original skew minus the subtree skew plus the sum of the children's subtree skews, hence zero. At the root the same equality uses global compatibility. Weighted adjoints satisfy \(\Phi^*J_\chi=J_\chi^*\Phi=I\), and for the corrected defect \(R_b\) the local map in L2 applied to \(\Phi\) gives
\[
                  R_b + J_b(R_b^*\Phi-\Phi^*R_b)=R_b .
\]
There is no hidden inverse mass. The support is inside the square of the vertex ball, of diameter at most \(r/2\), within the claimed \(r\). The conservative exponent \(2d+3(d+2J)\) in L2 suffices. Packing actually bounds the tree degree and the number of balls through each point by constants. Using those bounds twice gives \(B=3(d+2J)\) immediately in the same coarse proof, and a further improvement appears below.

The sampled heat comparison in L uses \(B_tB_t^*\) and \(B_t^*B_t\) with the same nonzero spectra. The latter has kernel error \(O(t^{p\sigma-d})\), since a term with \(j\) derivatives on the first heat kernel and \(p-j\) on the second costs \(O(t^{-d-p/2})\). This is an operator bound by unit total volume. The strict gap to the first omitted eigenvalue is order \(t\), while the chosen errors are order \(t^3\). Squaring the transition is legitimate because the lower spectral estimate excludes any negative eigenvalue whose modulus could cross the retained cutoff.

## 3. U, including dependence on the constants

The finite jet lower bound gives the local supremum and derivative estimates (U1) for every center. Derivatives of the rescaled Taylor remainder have the same order as that remainder when measured in the scaled coordinates. The constants depend on the fixed ratio of the inner and outer radii. At large radii use compactness and the lower bound on a smaller fixed radius. This justifies (U1) also for the large-distance replacement steps.

Cellwise errors in (U2) cost \(h^{d+p}\) times the product of the global coefficient norms, including the final relative \(O(h^p)\) weight correction. Each norm can be bounded by \(C h^{-d/2-J}\) times its local \(L^2\) norm. Taking the orthogonal sum over cells gives an operator defect \(O(h^{p-2J})\), with no factor counting cells. Piecewise restrictions are legitimate as local evaluation functions by smoothness and the inner-ball independence, although general \(L^2\) functions have no point values.

For \(E=J_h\Pi\), the norm of the row at site \(i\) as an \(L^2(\mu)\) functional is at most \(C h^{-d/2}\) by (U1). This gives a useful sharper route to the defect estimate,
\[
        A_0\Phi-\Phi D_t
             = E H_t(E^*E-I)|_V,\qquad
        \max_{ij}|(A_0\Phi-\Phi D_t)_{ij}|
             \le C h^{-d/2}\eta .
\]
It avoids any need for a lower bound on the **individual** site masses. Orthogonality on the original band and the self-adjointness of \(A_0\) give the correct compatibility for L2. For the local Gram lower bound, a union of all cells contained in the radius-\(l/40\) inner ball contains the radius-\(l/80\) ball whenever \(2h\le l/80\). The restriction of the discrete form to these cells dominates \(1-\eta\) times the continuous form there by (U2). This replaces the scale condition (L2) in its only use. In particular taking \(p\) large does not require \(K\) to depend on the chosen heat time.

The spectral estimate in (U3) uses a rank-\(b\) subtraction from \(H_t\), independent of the dimension of the piecewise restriction space. On the complementary summand the operator norm is at most \(e^{-t\lambda_+}\), multiplied by \(\|E\|^2\le1+\eta\) after compression. A signed symmetric correction of uniform kernel norm \(O(l^6)\) costs at most that amount in \(L^2(w)\) operator norm, since the site masses sum to one. Thus the estimate also holds when a larger input space is propagated, as long as its range under one step is included in the piecewise space and the original band is exactly preserved.

The near-diagonal positivity estimate uses \(\|\kappa_i\|_1\le C\) and \(\int\kappa_i=1\). The change in the Gaussian exponent for distances \(\le Kl\) is bounded by \(2K\delta+4\delta^2\), small for \(\delta=K^{-2}\). The amplitude is bounded below and has uniformly bounded first derivatives in each variable. In the tail, \((1-4/K^3)^2/5\ge1/6\) for sufficiently large \(K\). These constants are uniform in \(K\), after requiring \(l\) to be sufficiently small depending on \(K\). The small correction supported within \(l\) affects no removed pair.

Each signed replacement preserves the prescribed action because \([e_i-u,e_j-v]\Phi=0\). The bound \(5s/8\) for every child edge follows by the triangle inequality at the midpoint. The stopping threshold \(2Kl/3\) on generated pairs is essential. Deleting originals only beyond \(Kl\) leaves an interval of unchanged flows. Polynomial growth in \(s/l\) along the finite recursion is sufficient since \(e^{-K^2/6}/e^{-K^2/9}=e^{-K^2/18}\). The factor \(\delta^{-2d}=K^{4d}\) from counting affected pairs does not alter this comparison.

The two spectral signs are correctly controlled even for signed tails. Write either original form as \(S+M+T\), where \(S\ge0\) is the form through radius \(2Kl/3\), \(M\ge0\) the unchanged intermediate range, and \(|T|\le\epsilon S\). The modified short range costs at most \(\epsilon S\), so the new form dominates the old one minus \(2\epsilon S\), and \(S\le(S+M+T)/(1-\epsilon)\). This gives precisely \(1-2\epsilon/(1-\epsilon)\) as the relative factor. The choice of \(\epsilon\) is possible because \(\lambda_+>\Lambda\). For small \(l\), the complement of the observed band in \(A\) has the claimed upper eigenvalue bound: the \(b\) prescribed eigenvalues already lie strictly above the bound for the \((b+1)\)-st. The lower estimate on \(I+Q\) excludes undesirable negative multipliers after squaring. Connectivity, degree and distance estimates follow from the short positive edges and the separated net. For large times the fixed spectral truncation and common cubature in U preserve the required gap, since the diagonal tail decreases and the positive heat-kernel minimum cannot decrease.

## 4. An improved exponent for the local correction

The following sharpening simplifies the dependence on the quadrature order. Use \(r\) for the L2 correction radius, \(J\) for the jet order, and \(\|R\|_\infty\) for the maximum absolute entry of the defect. The L2 construction admits the bound
\[
                   \max |C(x_i,x_j)|\le C_0 r^{-2d-2J}\|R\|_\infty .
\tag{AU1}
\]
This holds at the scales of L and U, where the discrete mass of any radius-\(r\) ball is at most \(C r^d\). In U one may use the same estimate on the more general clouds of [the companion note](atomic_audit_clouds.md).

To verify it, use the right inverse \(J_\chi=\chi\Phi G_\chi^{-1}\), \(G_\chi=\Phi^*\chi\Phi\). In addition to \(G_\chi\succeq c r^{d+2J}I\), the inequality (U1) and the inner-ball discrete norm comparison give
\[
        |\Phi_i a|\le C r^{-d/2}\|G_\chi^{1/2}a\|
          \quad\text{for sites }i\text{ in the support of }\chi .
\]
For L, this uses (L1) on an auxiliary cutoff supported where \(\chi=1\), with error at most half the inner-ball lower bound, by its strict power inequality for \(p\sigma\). For U it follows from summing (U2). Thus \(\max |J_\chi|\le C r^{-d-J}\) by factoring \(G_\chi^{-1/2}\) twice. Each tree vertex has bounded degree by packing, so the skew transport costs at most \(C r^{-d-J}\|R\|_\infty\) per row.

In the quadratic term of the local correction keep \(\Phi^*\widetilde R_b\) together with \(J_b\). For \(i\) in the vertex ball and \(k\) in that same ball,
\[
     |(J_b)_i\Phi_k^\top|
       \le C r^{-d}
\]
by applying the preceding normalized evaluation estimate twice, with a fixed enlargement of the outer ball in (U1) to reach \(k\). The weighted sum over \(k\) contributes \(O(r^d)\). Hence \(\max|J_b(\Phi^*\widetilde R_b)|\le C\max|\widetilde R_b|\), and the final right factor \(J_b^*\) contributes one more \(C r^{-d-J}\) in kernel entries. The two linear terms obey the same bound. A given pair belongs to only boundedly many vertex balls. This proves (AU1). No claim of optimality of this exponent is made.
