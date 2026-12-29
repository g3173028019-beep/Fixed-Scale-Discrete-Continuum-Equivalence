# Bounded-degree local realization of the round-sphere protocols

26 December 2026. We strengthen [Theorem AS1](atomic_spheres.md) to a graph with bounded degree and jumps on the scale of the site spacing. This requires **nonnegative** entries with zeros permitted away from neighbors. The dense construction in AS1 is available if strictly positive entries at every pair are required. The [projective extension](atomic_projective.md) includes \(\mathbb{CP}^2\).

## AL1. The result

Use \(S_R^d\), \(d\ge2\), degree cutoff \(l\ge1\), \(m=2r\) or \(2r+1\), \(r\ge2\), and any \(\rho_l\le R^2\Lambda<\rho_{l+1}\), with \(\rho_j=j(j+d-1)\). Put \(\ell=\min(R,\sqrt\tau)\). All constants below can depend on \(d,l,r\).

**Theorem AL1.** At every fixed \(\tau>0\) there exists a reversible stochastic matrix \(P\) with positive masses and positive semidefinite spectrum, matching the entire retained band and preserving exactly all stationary tensors through \(m\) insertions at arbitrary nonnegative integer gaps. The sites can be chosen with the following simultaneous properties.

* There are \(\asymp(R/\ell)^d\) sites. Their minimum separation and covering radius on the sphere are both \(\asymp\ell\).
* Each site has at most \(C\) neighbors, uniformly in \(R,\tau\). All jumps have length at most \(C\ell\). The support graph is connected, with positive holding probabilities.
* With each graph edge given length \(\ell\), its shortest-path distance is comparable to the recovered spherical distance on the sites, with uniform constants.

In particular, for \(d=4\) and any fixed \(\tau>0\), all \(R\ge\sqrt\tau\) admit such a graph with a **fixed positive elementary edge length** \(\sqrt\tau\). Equalities hold for the retained tensor and step structure at each radius separately. The metric comparison here is two-sided, not an isometry of the two whole spaces. The construction fixes a model from a target. A preassigned graph still needs a recognition test, and the construction does not interpret a microscopic cell dimension.

The proof first constructs a dense interpolation with a controlled positive reserve on short edges. It then removes long edges through symmetric corrections that annihilate every required polynomial, with a relative estimate on the change of the Dirichlet form. An absolute small perturbation alone would not control the shrinking gap between consecutive multipliers.

## AL2. Dense interpolation with a local reserve

Work in unit-sphere angles. Put
\[
             t=\tau/(2R^2),\quad h=\sqrt t,\quad D=rl\ge l+1 .
\]
We treat all sufficiently small positive \(h\). For \(h\) bounded below the dense result of AS1 already meets the conclusion, with bounded cardinal, a complete support graph and all distances bounded by \(\pi R\). We will square a sparse stochastic step at dimensionless time \(t\), so this first step need not be positive semidefinite.

We use a fixed large parameter \(L\ge1\), and an integer \(p\) chosen sufficiently large **before** \(L\). Constants in the estimates can depend on \(p,d,D\) and the finite moment data below, independently of \(L,h\) for \(L\) sufficiently large, \(h\) sufficiently small. We explicitly note the one polynomial growth exponent that is independent of \(p\).

Use the radial moments \(M_k(t)\), target vector \(A=(\prod_{j=1}^k(2j+d-2))_{k=1}^D\), and numbers \(b_i>0\) of the proof of Lemma AS2. By its elementary convex hull argument the hull of \(v(b_i)=(b_i^k)_{k=1}^D\) contains a positive-radius ball about \(A\), and \(m(t)=(M_k(t)/t^k)_{k=1}^D\) differs from \(A\) by \(O(t)\).

Choose \(K\) so large that \(\arccos(1-b_i t)\le Kh/2\) for all \(i\) and all sufficiently small \(h\). Assume \(Kh<1\). Let \(\sigma\) be normalized area measure. Write \(n=\lceil L/h\rceil\), and use the stochastic smoothing kernel
\[
  J(x,y)=c_n\left(\frac{\sin(n\theta/2)}
                           {n\sin(\theta/2)}\right)^{2p},
   \qquad \theta=\operatorname{dist}(x,y)
\]
where \(c_n\) normalizes for \(\sigma\). As in AS2, this is a polynomial in \(x\cdot y\) of degree \(M=p(n-1)\). The estimates
\[
 c_n\asymp n^d,\qquad 0\le J(x,y)\le C n^d(1+n\theta)^{-2p},
 \qquad \int\theta^k J(x,y)\,d\sigma(y)\le C_k n^{-k}
\tag{1}
\]
hold through \(k=2D\) provided \(2p>d+2D\). Indeed the unnormalized kernel is bounded below by a positive constant for \(\theta\le1/n\), and bounded above by \(C(1+n\theta)^{-2p}\) everywhere. Integration with weight proportional to \(\sin^{d-1}\theta\) proves all three estimates.

For each \(b_i\), first choose \(z\) uniformly on the latitude at angle \(\theta_i=\arccos(1-b_i t)\) from \(x\), and then choose \(y\) by \(J(z,y)\). Denote this composed kernel by \(Q_i\). Define \(Q_0\) the same way with \(z\) uniform on the cap of angular radius \(4Kh/5\) about \(x\). Each is zonal by rotation invariance and is a polynomial of degree at most \(M\) in \(y\) for fixed \(x\). Invariance under the orthogonal stabilizer makes it a polynomial in \(x\cdot y\) of the same degree, in particular symmetric. Indeed one can average its monomials over the stabilizer, leaving only powers of \(x\cdot y\) and of \(1-(x\cdot y)^2\).

The standardized radial moment vector \(m_i\) of \(Q_i\), for powers of \((1-x\cdot y)/t\), differs from \(v(b_i)\) by at most \(C/L\) when \(i\ne0\). With \(\alpha=\operatorname{dist}(z,y)\), the angular difference from \(\theta_i\) is at most \(\alpha\). The error in the \(k\)-th power is at most \(C(\alpha/h)(1+\alpha/h)^{2k-1}\) by differentiation and \(1-\cos\theta\le\theta^2/2\). Now apply (1). The same estimate with the chosen angle in \([0,4Kh/5]\) gives \(\|m_0\|\le C\).

Choose fixed \(\delta,\zeta>0\) sufficiently small that, for small \(t\) and large \(L\),
\[
                   \frac{m(t)-\zeta m_0}{1-\delta-\zeta}
\]
lies in the convex hull of the \(m_i\) for \(i\ne0\). This is possible by the ball about \(A\) and the uniform bounds. Taking the corresponding convex coefficients \(a_i\) gives
\[
     Q^0=\delta I+q,\qquad
     q=\zeta Q_0+(1-\delta-\zeta)\sum_{i\ne0}a_i Q_i .
\]
The identity atom has vanishing radial moments of positive order. Therefore \(Q^0\) is a symmetric stochastic operator with exactly the first \(D\) heat multipliers. Moreover for some constant \(c_*>\rho_{l+1}\), all multipliers above \(D\) are at most \(1-c_* t\) for sufficiently small \(t>0\). To see the strict margin, in AS2 choose \(k_0\) with \(2k_0(d-1)>\rho_{l+1}\) and take
\[
      \rho_{l+1}<c_*<\min\{2k_0(d-1),\rho_{D+1}\}.
\]
The estimates there apply to the full probability law including the identity atom. They use only the first two exact radial moments and the elementary zonal harmonic bound.

Two further pointwise estimates on the density \(q\) are essential:
\[
 \begin{array}{ll}
 q(x,y)\ge c h^{-d}
             &\text{for }\theta\le 2Kh/3,\\
 q(x,y)\le C h^{-d} L^{d-2p}(\theta/h)^{-2p}
             &\text{for }\theta>Kh .
 \end{array}
\tag{2}
\]
For the lower estimate, the integration cap of \(Q_0\) contains the entire radius-\(1/n\) ball about \(y\) for large \(L\). Its integral of \(J(z,y)\) is bounded below by (1) and the lower bound used there. Divide by the cap volume of order \(h^d\) and multiply by \(\zeta\). For the upper estimate each possible \(z\) satisfies \(\operatorname{dist}(z,y)\ge\theta/5\). Apply (1). The interval between these two angle ranges needs no pointwise lower bound.

Apply the positive cubature of AS4 through degree \(J_*=\max(2M,2D+l)\). Its sites \(x_i\) have angular separation and covering radius comparable to \(h/L\), and masses \(w_i\asymp(h/L)^d\) by the Voronoi bounds and the correction factor between \(6/7\) and \(8/7\). The finite symmetric **flows** are
\[
 F^0_{ij}=\delta w_i\mathbf 1_{i=j}+w_i q(x_i,x_j)w_j,\qquad
                    Q^0_{\rm fin}=\operatorname{diag}(w)^{-1} F^0 .
\]
The matrix has all the stated low multipliers and the same upper bound \(1-c_*t\) on the orthogonal complement of the evaluations through degree \(D\). Indeed the sampled harmonic expansion through \(M\) is orthonormal by cubature, and the complement to degree \(M\) carries \(\delta I\). Put \(b=h^d L^{-2d}\). On every pair at angle at most \(2Kh/3\) the flow is at least \(c b\), including the diagonal. At angle \(\theta>Kh\) it is at most \(C b L^{d-2p}(\theta/h)^{-2p}\).

## AL3. Replacing one long edge without altering polynomial action

Write \(V\) for the matrix of evaluations of a basis of spherical polynomials through \(D\), one row per site, and \(e_i\) for the \(i\)-th coordinate vector. We claim that for every distinct pair of sites at angle \(a>2Kh/3\) there are coefficient vectors \(u,v\), supported on sites within \(a/8\) of the midpoint of a minimizing geodesic, such that
\[
            u^\top V=e_i^\top V,\quad v^\top V=e_j^\top V,
            \qquad \|u\|_1+\|v\|_1\le C_D .
\tag{3}
\]
The constant is independent of \(p,L,a,h\) once the net is sufficiently fine on that scale.

Here are details of the local norm bound underlying (3). If \(o\) is the midpoint and \(f\) any such polynomial, then
\[
 \sup_{B(o,a)} |f|
       \le C_D'\sup_{B(o,a/16)} |f| .
\tag{4}
\]
On each great circle through \(o\), \(e^{iD\theta}f(\theta)\) is a polynomial in \(e^{i\theta}\) of degree at most \(2D\). Interpolate at \(2D+1\) equally spaced angles in \([0,a/16]\). Each numerator factor at the point of evaluation is bounded by \(2a\) and each denominator factor below by \(c_D a\), using \(a\le\pi\). This proves (4). On a great circle starting at any point in \(B(o,a/8)\), the same interpolation on \([0,a/16]\), now differentiated at zero, bounds the directional derivative there by \(C_D''a^{-1}\sup_{B(o,a)}|f|\). Differentiating a product removes one numerator factor, and the exponential prefactor costs at most \(D\), absorbed as \(a\le\pi\).

Take a maximizer in the smaller ball of (4) and go to its nearest site. The covering radius is at most \(C h/L\). Since \(a>2Kh/3\), increasing \(L\) ensures the path stays in \(B(o,a/8)\) and changes the value by at most half the small-ball supremum by (4) and the derivative estimate. Thus the values at \(i,j\) are bounded by a common constant times the maximum of \(|f|\) on the sites within \(a/8\) of \(o\). Extending these two evaluation functionals from this finite sample space in the supremum norm gives (3).

Write \([u,v]=uv^\top+vu^\top\). The symmetric matrix
\[
       [e_i,e_j]-[e_i-u,e_j-v]=[e_i,v]+[u,e_j]-[u,v]
\tag{5}
\]
acts on \(V\) exactly as \([e_i,e_j]\) does. All pairs on the right have separation at most \(5a/8\). As a linear combination of single symmetric edges and single diagonal entries, the sum of the absolute coefficients is bounded by a constant \(B_D\ge1\) from (3). Diagonal entries need no special constraint, since the constant column is in \(V\).

For each original edge at angle \(a>Kh\), recursively use (5) on every generated pair whose distance is still greater than \(2Kh/3\). This stopping threshold for the **generated** pairs is smaller than the threshold for deleting an **original** edge. The final signed symmetric replacement \(H_{ij}\) has
\[
 \begin{split}
 H_{ij}V&=[e_i,e_j]V,\\
 (H_{ij})_{\alpha\beta}\ne0
    &\ \Longrightarrow\ \operatorname{dist}(x_\alpha,x_\beta)\le 2Kh/3,\\
 \sum_{\alpha,\beta}|(H_{ij})_{\alpha\beta}|
    &\le C(a/h)^A .
 \end{split}
\tag{6}
\]
One can take \(A=\log(B_D)/\log(8/5)\), increasing the leading constant for the last level and the two copies of each off-diagonal. This exponent is independent of the kernel exponent \(p\). Every site occurring in the replacement is within \(C a\) of each original endpoint, since distances shrink geometrically along each branch. The replacement is finite at each fixed \(h\).

## AL4. Positivity and the spectrum after removing all long edges

Set
\[
 F=F^0+\sum_{i<j:\ a_{ij}>Kh}
 F^0_{ij}\big(H_{ij}-[e_i,e_j]\big),\qquad
 Q=\operatorname{diag}(w)^{-1} F ,
\]
where \(a_{ij}=\operatorname{dist}(x_i,x_j)\). Thus \(FV=F^0V\), including the constant column. The original flows with separation in \((2Kh/3,Kh]\) are unchanged.

Fix one entry of separation at most \(2Kh/3\), including a possible diagonal. For original deleted pairs of length in \([u h,2u h)\), \(u=2^j K\), \(j\ge0\), only pairs whose two endpoints are within \(Cu h\) of this entry can contribute, by (6). The separation of the net gives at most \(C(uL)^{2d}\) such pairs, also for balls reaching across the sphere. By (2) and (6) the combined absolute change at this entry is at most
\[
              C b L^{3d-2p}\sum_{j\ge0}(2^j K)^{2d+A-2p}.
\tag{7}
\]
Choose \(2p>\max(d+2D,3d+A+2)\) and then \(L\) sufficiently large. For any fixed small \(\epsilon>0\) this bound is at most \(\epsilon c b\), hence at most \(\epsilon F^0_{\alpha\beta}\) at each affected entry. This proves nonnegativity, positive flows throughout the short range and \(Q_{ii}\ge(1-\epsilon)\delta\). Because the row sums of \(F\) are unchanged, \(Q\) is reversible stochastic.

For a symmetric flow \(G\) write \(\mathcal E_G(f)=\frac12\sum G_{ij}(f_i-f_j)^2\). We next show
\[
                   \mathcal E_F(f)\ge(1-2\epsilon)\mathcal E_{F^0}(f)
                         \qquad\text{for all }f.
\tag{8}
\]
The changes on short pairs already cost at most \(\epsilon\mathcal E_{F^0}\) by (7). For each deleted pair in the shell \([uh,2uh)\), join its endpoints by a path of at most \(C u\) short edges, following a minimizing geodesic at increments at most \(Kh/3\) and replacing division points by nearest sites. Each step has length at most \(2Kh/3\) by the net bound. The path stays within \(Cuh\) of both endpoints. Cauchy–Schwarz bounds the squared end difference by \(C u\) times the sum of the squared step differences. Even counting repeated occurrences, the coefficient of any one step is at most \(C u^2\). By the same packing bound, the weight charged to a fixed short edge by all deleted edges is bounded by (7) with \(A\) replaced by \(2\). Increase \(L\) so this is also at most \(\epsilon c b\). The deleted energy is then at most \(\epsilon\mathcal E_{F^0}\), proving (8).

Choose \(\epsilon>0\) so that \((1-2\epsilon)c_*>\rho_{l+1}\). The complement of the evaluated degree-\(D\) space reduces \(Q\), since its action on that space is unchanged and it is reversible. By (8), on this complement every multiplier is at most
\[
       1-(1-2\epsilon)c_*t < e^{-\rho_{l+1} t}.
\]
Every multiplier of \(Q\) is at least \(-1+2(1-\epsilon)\delta\) by its diagonal holding bound, writing it as a convex combination of the identity and a stochastic matrix. For small positive \(t\) this lower bound exceeds \(-e^{-\rho_{l+1}t}\). Thus the matrix \(P=Q^2\) is positive semidefinite, matches the heat multipliers through \(D\) at time \(2t=\tau/R^2\), and has every remaining multiplier below \(e^{-2\rho_{l+1}t}\). Its entire retained band is correct. The same pairing and cubature argument as in AS5 gives all requested tensors.

## AL5. The geometry and what has been supplied

Every transition of \(P\) has angular length at most \(2Kh\), and every pair within \(2Kh/3\) is joined since \(Q\) has positive diagonal. The separation bound gives degree at most \(C(KL)^d\), independent of \(t\). The geodesic subdivision argument gives a path of at most \(C(1+a/h)\) edges between sites at angular distance \(a\). For distinct sites the minimum separation absorbs the additive 1 into \(C'a/h\). Conversely a path needs at least \(a/(2Kh)\) edges. Multiplying by \(\ell\) and using \(Rh=\sqrt{\tau/2}\) proves the metric comparison. The covering and cardinal upper estimates come from the net, with the matching lower cardinal already forced by AS2 of [the sphere note](atomic_spheres.md).

The constants are existence bounds and can be large. The proof does not optimize the degree or give a canonical microscopic model. It uses the availability of a complete band of spherical polynomials, a positive finite-time step, and an upper bound on the number of insertions. A graph generator giving the full continuous-time action on those products would face the different obstruction in [December 16, Theorem 3](../intrinsic_moments_20261216/sphere.md).

## AL6. Circles and products, including anisotropic and curved four-dimensional examples

**Circle factor.** AL1 also holds for the circle. The high-degree argument of AS2 with \(d-1\) in the numerator does not apply. Here is a direct cyclic construction for small \(t=\tau/(2R^2)\). Keep \(h=\sqrt t\), \(D=rl\), and use the moment vector and convex hull from AL2 at \(d=1\), where (1) of AS3 follows by the same recurrence. Use an \(N\)-cycle with \(N=\lceil 2\pi L/h\rceil\), angular spacing \(\alpha=2\pi/N\), for a fixed sufficiently large \(L\). For each \(b_i\) choose the integer \(k_i\) nearest to \(\arccos(1-b_i t)/\alpha\). Then \(k_i\le C L\) and
\[
                 \frac{1-\cos(k_i\alpha)}{t}=b_i+O(1/L).
\]
The first \(D\) standardized moments of a symmetric jump by \(\pm k_i\) are therefore within \(C/L\) of \(v(b_i)\). Keep a fixed small mass \(\delta>0\) for holding and \(\zeta>0\) for a symmetric jump by one. The latter has bounded standardized moment vector since \(\alpha\le h/L\). The same convex hull argument gives a probability mixture of these jumps and the \(\pm k_i\) jumps matching the exact radial moments through \(D\).

For \(0\le j\le N/2\) its Fourier multipliers \(q_j\) are expectations of the Chebyshev polynomial \(T_j(\cos\theta)=\cos(j\theta)\) of the angular jump. Hence \(q_j=e^{-j^2t}\) through degree \(D\). Above \(D\) the reserve jump gives
\[
             1-q_j\ge\zeta(1-\cos(j\alpha))\ge c\zeta j^2 t/L^2 .
\]
For all \(j\) above a fixed \(J_0=J_0(L,\zeta,l)\) this is greater than \((l+1)^2t\). For the finitely many remaining \(D<j\le J_0\), use \(T_j'(1)=j^2\) and the first two radial moments to get \(q_j=1-j^2t+O_j(t^2)\). All \(q_j\ge-1+2\delta\). For sufficiently small \(t>0\), squaring the walk thus gives the required complete band and positive semidefiniteness. Uniform masses on the cycle integrate trigonometric polynomials of degrees less than \(N\) exactly, as required through \(2D+l\). The bounded jump integers, holding and steps by one give the asserted geometry. For \(s=\tau/R^2\) bounded below, use an integer power of a single small-step construction at \(s/k\), with \(k\) chosen so \(s/k\) lies in a fixed small positive interval bounded away from zero. The cardinal stays bounded, and the power retains all required polynomial actions.

**Product theorem.** Let \(Y=\prod_{a=1}^k S_{R_a}^{d_a}\), \(d_a\ge1\), with its product metric. Use the full cutoff through \(\Lambda\), and denote the largest degree of a factor seen on its own by \(l_a\). Call a factor active if \(l_a\ge1\). For each fixed list of \(d_a,l_a,r\), the minimum number of sites for the nonnegative reversible problem is
\[
          N_*\asymp\prod_{a:\ l_a\ge1}
                          \big(1+(R_a/\sqrt\tau)^{d_a}\big).
\tag{9}
\]
The constants are independent of the radius ratios. The upper bound holds with positive semidefinite spectrum and bounded degree. If each factor is active and \(R_a\ge\sqrt\tau\), one again has a uniformly comparable graph metric with common positive elementary edge length \(\sqrt\tau\). This covers the square or rectangular four-torus, \(S^2\times S^2\), \(S^3\times S^1\) and \(S^2\times S^1\times S^1\).

For the upper bound take the tensor product of the constructions over the active factors. No retained function varies along an inactive factor, and neither products nor propagation create such dependence. Although the complete cutoff need not be a rectangular list of degrees, the products of the retained modes through half length \(r\) lie in the rectangular polynomial space with degrees at most \(rl_a\). Its propagation is exact and the product cubature integrates the required pairings. Outside this rectangle every multiplier is bounded by an omitted factor multiplier strictly below \(\beta\), since all factor multipliers are nonnegative and at most one. Inside it the exact product multipliers select exactly the complete joint cutoff by the sum of the eigenvalues. This proves sufficiency. A path can change one factor at a time by holding in the others, and every product edge changes each factor by at most its own maximum jump. This proves the metric comparison when the scales agree.

For the lower bound the separate factor bounds alone would give only a maximum. We prove simultaneous covering up to coordinate reflections. Restrict attention to active factors, and set
\[
 \alpha_a=e^{-d_a\tau/R_a^2},\quad q_a=e^{-2(d_a+1)\tau/R_a^2},\quad
 h_a^2=1-\alpha_a,\quad \nu_a=(1-q_a)/(d_a+1).
\]
As in AS2, the finite protocol with static fourth moments and central waits 1 and 2 forces each site to have evaluations \(x=(x_a)\) on the product of unit spheres. The transition to \(y=(y_a)\) satisfies the individual conditional moment formulae of AS2. In addition
\[
                     \mathbb E_x y_a y_b^\top
                        =\alpha_a\alpha_b x_a x_b^\top
                           \quad (a\ne b)
\]
by the squared norm test for the products of two coordinates in different factors. In particular tangent components in different factors have zero conditional covariance. Uniformly over the radii, \(\nu_a\asymp h_a^2\) and \(\mathbb E_x(1-x_a\cdot y_a)^2\le C h_a^4\). These follow from (1) of AS3 at small times and the elementary bounds at times bounded below.

For any tuple of unit directions \(v_a\), choose a site maximizing \(\sum_a h_a^{-2}v_a\cdot x_a\). Write \(v_a=c_a x_a+\sin\theta_a\,u_a\) with \(u_a\) unit tangent, \(0\le\theta_a\le\pi\), and \(c_a=\cos\theta_a\) of either sign. Then
\[
      Z=\sum_a h_a^{-2}\sin\theta_a\, u_a\cdot y_a,\qquad
      Z_+\le\sum_a h_a^{-2}(1-x_a\cdot y_a).
\]
The latter expectation is at most the number of active factors. The scalar \(Z\) has mean zero and
\[
       \mathbb E Z^2\asymp\sum_a \frac{\sin^2\theta_a}{h_a^2},\qquad
       \mathbb E Z^4\le C(\mathbb E Z^2)^2.
\]
The first assertion uses the cross covariance. The second follows from \(|u_a\cdot y_a|^4\le4(1-x_a\cdot y_a)^2\) and the fourth-power triangle inequality for finitely many summands. Hölder interpolation as in AS2 now bounds \((\mathbb E Z^2)^{1/2}\) by a constant. Thus \(\sin\theta_a\le C h_a\) simultaneously. Every direction tuple belongs to a product of caps about \(x_a\) or \(-x_a\) of angular radii at most \(C'h_a\), since \(\min(\theta_a,\pi-\theta_a)\le(\pi/2)\sin\theta_a\). The union of at most \(2^k\) such products for each site has normalized product volume at most \(C\prod h_a^{d_a}\), over active factors. This proves the lower bound (9) since \(h_a\asymp\min(1,\sqrt\tau/R_a)\). The empty active list needs just the constant state.
