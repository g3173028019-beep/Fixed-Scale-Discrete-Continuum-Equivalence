# One four-manifold and an exact dimension change at the next observed line

Use the five-observation comparison of [U](upper.md) with one finite nonempty list of positive times, all positive mixed gaps, bounded representatives, one common unital isometry on the complete band, and full cutoffs. The integer minimized is the dimension of a separated Euclidean placement at prescribed positive spacing with bounded jumps for all the listed steps. The model may depend on the list. Its rational rank is \(r\).

Section 6 sharpens the comparison below to a single additional eigenline. The intermediate 17-mode band and the larger 26-mode band have the same five-observation minimum at rank one and at every rank at least three. At rank two the unaugmented bounds are only \(3=n_{16}\le n_{17}\le n_{26}\le4\). Neither equality involving the intermediate band is claimed there.

**Theorem U4.** There is one smooth Riemannian metric on \(S^2\times S^2\) with the following statements simultaneously for **every** finite list, with no exceptions for the arithmetic of the times. Both complete bands embed this same manifold. In each band the distinct reached pair energies through \(X\), and also the dimension of the reached spectral subspace through \(X\), have ratio tending to \(1/4\) of the ambient Weyl count with multiplicities.

| Complete band | Basis size | Minimum through five, \(r=1\) | Through five, \(r=2\) | Through five, every \(r\ge3\) |
|---|---:|---:|---:|---:|
| Through 5 | 16 | 2 | 3 | \(r+1\) |
| Through 7 | 26 | 2 | 3 or 4 | \(r+2\) |

On the larger band, already **six observations preclude every finite Euclidean dimension** at any rational rank. Every support graph then has \(|B_D(o)|\ge 1+2^{D-1}\) at every center and integer \(D\ge1\).

On the larger band through five and \(r\ge3\), every comparison has
\[
           \limsup_{D\to\infty}|B_D(o)|/D^{r+1}=\infty .        \tag{U41}
\]
If the sums cover \([T,2T]\) at mesh \(O(T^{-1-\gamma})\) for some \(\gamma>0\) and all sufficiently large \(T\), then \(|B_D(o)|\gtrsim D^{r+1}\log D\) at every large radius. This includes almost every independent tuple of length \(r\ge3\). At rank two \(|B_D(o)|\gtrsim D^3\) along unbounded radii, and at every large radius if an independent pair has badly approximable ratio. At rank one the lower power \(5/3\) holds at every large radius. The bounds at four observations are \(r\) to \(r+1\) for either band, exactly one for \(r=1\).

The simultaneous quantifier strengthens the list-dependent worst-case result [ML](../equivalence_20261227b/lead_lists.md). For \(r\ge3\), one fixed metric and one fixed embedding cutoff attain the universal worst-case minimum for every list of that rank, and the same metric and cutoff serve for all those ranks. Moving the cutoff by two in this example changes the minimum without changing the limiting active density. The extra letters allow exact observation of multiplication on a large invariant part of the pair space.

## 1. The product and the two bands

Use the surface of [UW](upper_windows.md) twice, with the second metric scaled to multiply its generator by \(\sigma\in(0.99,1.01)\). Write \(\mathcal E\) for all even functions on a sphere under the antipodal involution, \(\mathcal F\) for the first odd triple and \(\mathcal G\) for the first positive even cluster of dimension five. Use \(f\) for the first odd letter on either factor in probability normalization. Put \(V_0=\mathbb R1\oplus\mathcal F\). The strict spectral conditions of UW give exactly
\[
 V_5=V_0\otimes V_0,\qquad
 V_7=V_5\oplus(\mathcal G\otimes1)\oplus(1\otimes\mathcal G).
\]
All first-triple products lie below 5. All solitary new even letters lie between 5 and 7, while an even excitation of this cluster together with any nonconstant on the other factor exceeds 7. The point embedding follows from the two triples.

Choose \(\sigma\) outside the countable set of coincidences of sums of distinct pairs of spectral values. For even-even pairs through \(X\), we require the stronger property
\[
       |\lambda_i+\sigma\lambda_j-\lambda_k-\sigma\lambda_l|
                        \ \ge\ e^{-C\log^2(2+X)}
                   \qquad ((i,j)\ne(k,l)).                      \tag{U42}
\]
It holds almost everywhere. For a dyadic upper bound \(X\) and \(j\ne l\), (UW1) shows the excluded interval for an individual pair has length at most \(2e^{-(A-C_0)\log^2(2+X)}\) when using threshold exponent \(A\). There are \(O(X^4)\) pairs of pairs. If \(j=l\) the original bound suffices. Summing over dyadic \(X\) for large \(A\), then enlarging the final constant to cover bounded energies, proves the assertion. Make this choice once, before fixing any time list.

Every even-even line is in the pair space already for \(V_5\), by (UW1) and the positive heat powers of
\[
                            z=(f\otimes f)^2.
\]
Indeed polynomials with zero constant term extract every nonzero isolated heat multiplier on the cyclic space. Possible coincidences with other parity sectors do not affect this assertion, since \(z\) itself is even-even. For \(V_5\) the pair space is \((\mathcal E\oplus\mathcal F)^{\otimes2}\). The products involving at least one new letter of \(V_7\) add only terms with one factor in a fixed finite spectral prefix, because each new letter is constant on one factor. The other factor may be arbitrary on its occupied energy levels. These extra strips and the strips of \(V_5\) cost \(O(X)\) dimensions by the surface Weyl count. On \(\mathcal E\otimes\mathcal E\) the spectrum is simple, and its count is asymptotically one quarter of the full count, by Weyl on the quotient by the two independent antipodal maps. This proves both density assertions.

## 2. Exponential interpolation without a pointwise mean-spacing bound

For every sufficiently large \(E\), list all \(N\asymp E^2\) even-even energies in \([E,2E]\) in increasing order. In an interval \(I\subset[E,2E]\) there are at most
\[
                      C(E|I|+E^{3/2})                           \tag{U43}
\]
of them, by the closed-manifold Weyl remainder on the four-dimensional quotient, as in [A4 §2](arrays.md). By (UW1) every coefficient of \(z\) on these lines has modulus at least \(e^{-C\log^2 E}\).

For \(2\le k\le N\) select every \(\lfloor N/k\rfloor\)-th energy, starting with the first and stopping after \(k\). For any chosen energy \(\xi_i\), the count of other chosen energies within \(uE\), \(0<u\le1\), is at most \(Ck(u+E^{-1/2})\), by (U43) and the spacing in the index order. In fact the number on either side is at most the number of original neighbors on that side divided by the index stride. By (U42) there are none for \(u<e^{-C'\log^2 E}\). Integrating the counting bound against \(du/u\) gives
\[
                  \sum_{j\ne i}\log\frac{E}{|\xi_j-\xi_i|}
                          \le Ck(1+E^{-1/2}\log^2 E)\le C'k.     \tag{U44}
\]
This is the needed bound on products of gaps even when the smallest gap is far below average.

If \(k\) times in \([T,2T]\) have spacings at least \(cT/k\) and \(TE\ge c_0 k\), the matrix \(e^{-s_j\xi_i}\) has inverse norm bounded by \(e^{C(TE+k)}\). Indeed in [JI §1](../equivalence_20261227b/five_joint_filters.md) the ratio of normalized determinants of any deleted minor to the full one is at most \(e^{C TE}\). Restoring the energy differences costs at most \(E^{1-k}e^{Ck}\) by (U44). The time differences have product at least \((cT/k)^{k-1}(j-1)!(k-j)!\). The remaining numerator \((k-1)!\) costs only \(2^{k-1}\) after those factorials. Thus each cofactor ratio is at most \(e^{C(TE+k)}\), which also absorbs the matrix size. This argument uses the integrated estimate, not a replacement of every gap by the minimum.

## 3. Five observations on the larger band

Use \(z_0=(f^2-1)\otimes(f^2-1)\), a linear combination of four genuine measured pairs. This removes both constant-factor strips. The preceding interpolation estimates still hold after dropping their \(O(E)\) nodes before selecting the stride. The local upper bound remains true and the total number is still \(\asymp E^2\). The selected coefficients of \(z_0\) are unchanged.

Use \(K_s\) for the full product heat. Apply [U §4](upper.md) with the cofactor bound of Section 2 in place of JI. At each selected scale \(E\) take \(T_E=R/E\) and \(R\) samples of gap \(\gtrsim T_E/R\) in \([T_E,2T_E]\). The \(R\) energy nodes exist if \(E\ge C_0\sqrt R\). The unweighted least singular bound is \(e^{-C R}\) uniformly. Moment cancellation through \(\lfloor R/2\rfloor-1\) per scale and a sufficiently large fixed scale ratio make all off-diagonal values at most \(e^{-(C+3)R}\). Multiplication by the selected coefficients of \(z_0\) costs only \(e^{C'\log^2 R}\) in the inverse bound. Consequently there is an \(\ell\)-dimensional subspace \(W\) of the positive-in-both-factors even-even sector, every unit vector of which satisfies
\[
      v=\sum_\nu d_\nu K_{s_\nu}z_0,\qquad
           \sum_\nu|d_\nu|\le e^{C_1R},\qquad
      \|\mathbf1_{(R^2,\infty)}(L)v\|\le e^{-R^2+C_2 R}.        \tag{U45}
\]
The \(s_\nu\ge1\) are actual positive sums. The relevant selections from U are as follows.

* For arbitrary \(r\ge3\) use (U9), which uses only three independent times and the mesh estimate of [ML](../equivalence_20261227b/lead_lists.md). It gives \(\ell\gtrsim R\log w\) on an unbounded sequence with \(w\to\infty\). Each scale is at least \(C_0\sqrt R\) eventually. No metric selection follows this arithmetic choice.
* Under the stronger covering condition there are \(\gtrsim\log R\) scales between \(R^{\beta_-}\) and \(R^{\beta_+}\), \(1/2<\beta_-<\beta_+<(1+\gamma)/(2+\gamma)\), at every large \(R\). Then \(\ell\gtrsim R\log R\), attaining the \(O(R\log(2+R))\) stable-rank ceiling in U §4.
* With two independent times take one packet with \(E\asymp q\) for an unbounded sequence of rational approximant denominators \(q\), \(T\asymp q\) chosen small enough for the second indices to be at most \(q/4\). The residue argument in U §4 gives \(k\gtrsim q^2\) samples at separation \(\gtrsim1/q\). Reduce \(k\) by a fixed factor as needed for the number of nodes. Then \(R\asymp TE\asymp k\) and \(\ell\gtrsim R\). For a badly approximable ratio the same construction works at \(q=2^j\) by the lower bound on integer linear forms of size \(O(q)\), without approximants. These \(R\)'s have bounded successive ratios.
* At rank one choose \(E=4^j\), \(k\asymp E^2\) admissible nodes, and \(k\) consecutive multiples of one time in \([T,2T]\), \(T\asymp k\). The estimate of Section 2 now has \(R=\lceil TE\rceil\asymp E^3\) and \(\ell\gtrsim R^{2/3}\). The \(R\)'s have bounded successive ratios.

Let \(U\) be the measured pair isometry of [FM §2](../equivalence_20261227b/five_mixed_lower.md) in any comparison, and \(b_i\) the representative of \(g_i\otimes1\) with \(g_i\) from UW. The \(Uv\) for unit \(v\in W\) are bounded by \(e^{C_3R}\) in supremum, by (U45), bounded representatives of the four pairs and stochasticity. On this sector each \((g_i\otimes1)v\) is even-even, hence remains in the measured space. The fifth compression therefore gives the actual vectors
\[
            U^* M_{b_i} Uv=(g_i\otimes1)v,
\]
without requiring pointwise microscopic multiplication to preserve the pair range. For \(D=\lceil A R\rceil\) with sufficiently large fixed comparison-dependent \(A\), truncate to the graph ball around any fixed site and stack the five outputs,
\[
   Y_Dv=(U^*\mathbf1_{B_D(o)} M_{b_i}Uv)_{i=1}^5,\qquad
   \left\|Y_D-\big(M_{g_i\otimes1}|_W\big)_{i=1}^5\right\|\le e^{-cD}.
                                                                    \tag{U46}
\]
Indeed the lazy version of one listed step has norm strictly below one off the constants by the full cutoff, and its power applied to normalized mass at the center gives an exponential stationary tail. The bound on the whole unit sphere of \(W\) absorbs this cost as in U §5.

Choose a fixed \(C_r\) so large that \(\delta C_r>3\) and \(3C_r/64>r+1\), and let \(B\) be the first UW stage at least \(R^{C_r}\). Thus \(B\le R^{K C_r}\) eventually. For each window use
\[
                    Q_j=G_j\otimes\mathbf1_{[0,R^2]}(L_2)
\]
on the even-even sector, extended by zero on its orthogonal complement, and apply it on all five components. Here \(L_2\) includes the fixed scale \(\sigma\). Each \(Q_j\) is a contraction commuting with product spectral projections. Its spectral support has an ordered enclosing total-energy interval since the original gaps are \(\gtrsim B^{3/2}\gg R^2\).

Truncate \(v\) first to product energy through \(R^2\), at the cost in (U45). Expand it in an orthonormal basis of the second factor. Each first-factor coefficient is in the positive even spectrum through \(R^2<B^\delta\), so (UW2) applies. Orthogonality in the second factor gives, using (U46),
\[
            \sigma_{\min}(Q_jY_D)\ge c\,a_B B^{-2},\qquad
                     \|Q_jY_D\|\le C\,a_B B^{-2+1/64}.          \tag{U47}
\]
The discarded errors are negligible since \(\log B=O_r(\log R)\). Smooth spectral cutoffs suffice, as the argument uses only commutation and the enclosing intervals.

Put \(J=\binom{D+r}{r}\). For an independent sublist, the \(J\) translates of the \(\ell\) columns of the stack by monomials of total degree at most \(D\) lie in the direct sum of five copies of the image under \(U^*\) of the sites in \(B_{2D}(o)\). If \(5|B_{2D}(o)|<J\ell\), a dependence gives a single nonzero \(W\)-valued exponential polynomial \(p\) with at most \(J\) rates and
\[
                  (\Pi_\lambda)^{\oplus5}Y_D p(\lambda)=0
\]
at each energy. The same direction is used in all five components. Rolle's theorem gives at most \(J-1\) zero energies and angular variation of its unit directions at most \(\pi(J-1)\) on ordered samples, by testing against a standard Gaussian as in U §5. There are \(\gtrsim B^{1/16}\) windows. One avoids all zero energies and has variation \(O(J/B^{1/16})=o(B^{-1/64})\). Telescoping from its first unit direction uses only norms of terminal spectral subsets of \(Q_jY_D\), bounded by the upper estimate in (U47). The resulting norm on this first direction is \(o(a_B B^{-2})\), a contradiction. Therefore
\[
                       5|B_{2D}(o)|\ge J\ell .                   \tag{U48}
\]
This proves the volume claims, using monotonicity to fill in bounded ratios of successive radii. A separated placement in \(n\) coordinates with bounded jumps has \(O((1+D)^n)\) sites in such a ball. For the larger band, [MD](../equivalence_20261227b/mixed_device.md) supplies \(r+2\) coordinates for \(r\ge2\) and [FP](../equivalence_20261227b/five_max_plane.md) supplies two for \(r=1\), completing its five-observation claims.

## 4. The smaller band and four observations

For \(V_5\), [NR §4](../equivalence_20261227b/next_ranks.md) or [UT](upper.md) with \(p=2\) supplies \(r+1\) coordinates when \(r\ge2\). The individual first letters have finite-rank compression on \(\mathcal E\oplus\mathcal F\) by parity, and the active count per factor is linear. At rank one use FP.

Here is a direct lower bound independent of the metric choices in NR. Fix any integer \(q\) and take the span of \(f\otimes e^{-jtL_2}f^2\), \(1\le j\le q\), for one listed time \(t\). Its dimension is \(q\) by (UW1) and a Vandermonde matrix. It has bounded microscopic representatives by propagating the pair \((f\otimes f)(1\otimes f)\) and undoing the scalar on the first factor. Its unit vectors have exponentially small tails above second-factor energy \(D^2\), with constants allowed to depend on \(q\). The middle letter \(f\otimes1\) sends each \(f\otimes v\) to \(f^2\otimes v\) in the measured space. Choose first-factor even eigenlines in \([X,2X]\), \(X=D^{2r+6}\), separated by more than \(2D^2\). The surface Weyl count and its \(O(\sqrt X)\) remainder give \(\gtrsim\sqrt X\) such lines by greedy deletion, since intervals of length \(4D^2\) have \(O(\sqrt X)\) lines. Each chosen line with second energies through \(D^2\) gives a test with singular values between half and twice its coefficient modulus for large \(D\), even after truncating the microscopic expression to radius \(D\). Indeed that modulus is at least \(e^{-C_r\log^2 D}\) by (UW1), while the truncation costs \(O_q(e^{-cD})\). The one-letter form of (U48) gives
\[
                      |B_{2D}(o)|\ge q\binom{D+r}{r}
\]
for all sufficiently large \(D\) depending on \(q\). Since \(q\) was arbitrary, \(O(D^r)\) growth is impossible. This completes the smaller-band assertion.

At order four in either band, \(z\) has \(\asymp E^2\) distinct projected levels in each large octave with weights at least \(e^{-C\log^2 E}\). This violates the rearranged exponential bound of [FTS](../equivalence_20261227b/five_mixed_four.md) in any positive dimension less than \(r\). The [FS construction](../equivalence_20261227b/four_sharp.md) proves the upper bound \(r+1\), and its single-time case or [CF](../dimensions_20261227/curvature_four.md) gives one at rank one.

## 5. Why six observations on the larger band force exponential growth

On the UW sphere choose one fixed real linear combination \(g\) of \(g_1,\ldots,g_5\) with a nondegenerate local maximum. For example project the round traceless quadratic \(x_1^2-x_2^2\) onto the cluster. The projection can be made arbitrarily close in \(C^2\) and the maximum persists. It need not be an eigenfunction. Write \(\mathcal A=\bigcup_{t>0}\operatorname{ran}e^{-tL_\rho}\) in the even sector. We claim
\[
                        u,gu\in\mathcal A\quad\Longrightarrow\quad
                                    u\in\mathbb R1 .              \tag{U49}
\]
For a heat vector \(u\), the projection \(u_B\) to energies through \(B^\delta\) converges in \(C^2\), with error \(O(e^{-c B^\delta})\) by spectral calculus and elliptic estimates. If \(\langle dg,du\rangle_{\rho g_0}\) is nonzero somewhere, the covering in UW §2 and \(\rho_0\to\rho\) give a positive lower bound on the largest norm of the amplitudes \(\chi_\nu\langle dg,du_B\rangle_{\rho_0g_0}\). The estimates in UW §§3–4 hold for this single linear combination and bounded inputs \(u_B\), including the constant component. Only the amplitude lower bound previously used (UW3) and the positive-mode restriction. Hence \(\|G_j(gu_B)\|\ge c_u a_B B^{-2}\). Both the truncation error and \(\|G_j(gu)\|\) for \(gu\in\mathcal A\) are smaller than this bound, the latter by the spectral support above \(B^2/2\). This is impossible. Thus \(u\) is constant along each gradient trajectory of \(g\), hence constant in the open basin of its nondegenerate local maximum. A heat vector constant on an open set is constant everywhere. Indeed subtract the constant, apply all powers of the local Laplacian on the open set, and use analyticity in positive heat time to infer vanishing there of every spectral component, starting at the lowest nonzero one. Unique continuation for a single eigenfunction finishes the argument, as in [HA §1](../equivalence_20261227b/lead_analytic.md). This proves (U49). The same conclusion holds for the rescaled second sphere.

Let \(t\) be one listed step. At six observations the propagated triple Gram identity gives
\[
       P_t M_{\widehat b}Uv=U K_t M_bv
\]
for every \(v\) in the pair space for which \(M_bv\) is also in that space, where \(\widehat b\) denotes the measured representative. This follows by appending a letter and a positive propagation to each propagated pair, as in [L6 §2](../equivalence_20261227b/last_six.md). In particular it holds on the even-even sector for \(b=g\otimes1,1\otimes g\). The smooth identity is an identity of propagated vectors, so it can be used repeatedly on this invariant sector.

Project \(U^*\) of the site span of \(B_D(o)\) to \(\mathcal E\otimes1\), identified with \(\mathcal E\), and call that span \(R_D\). By adjunction with inputs in this invariant sector,
\[
         K R_D+M_g K R_D\subset R_{D+1},\qquad K=e^{-tL_\rho}.
\]
Every site row has nonzero constant component. If \(g Kx\in K R_D\), (U49) forces \(Kx\) constant, so \(\dim R_{D+1}\ge2\dim R_D-1\). Also \(\dim R_1\ge2\), since the heat of the root row is a nonzero smooth function and its product with \(g\) cannot be proportional to it. For this last assertion the heat function is nonzero on a dense set by the same open-set argument used in (U49), and \(g\) is nonconstant. This proves the lower bound \(1+2^{D-1}\) claimed above.

There is a stronger consequence of using both factors. In the even-even projected row span \(S_D\), write \(Q=Q_+\otimes Q_+\) where each \(Q_+\) removes constants on one factor. Let \(b_D=\dim Q S_D\) and take a complement \(E_D\) to the kernel of \(Q\) inside \(S_D\). For the two heats at the listed time write
\[
       S=K_1\otimes K_2,\qquad
       A=(M_gK_1)\otimes K_2,\qquad
       B=K_1\otimes(M_gK_2).
\]
Adjunction gives \(SS_D+AS_D+BS_D\subset S_{D+1}\). In a relation \(Q(Sx+Ay+Bz)=0\) with \(x,y,z\in E_D\), project to each nonconstant second-factor eigenline. The first-factor components of \(QSx\) and \(QBz\) are heat vectors. Thus if \(y_j\) is that slice of \(y\), the function \(g K_1 y_j\) is a heat vector after restoring the constant. The second heat scalar on the line is nonzero. By (U49), all these \(y_j\)'s are constant. Therefore \(Qy=0\) and \(y=0\). Exchanging the roles gives \(z=0\), and injectivity of the heat on the projected sector then gives \(x=0\). We obtain \(b_{D+1}\ge3b_D\).

If \(Q\) kills the root row, write it as a nonzero constant plus the two mean-zero one-factor strips. A nonzero strip immediately gives a nonzero mixed projection by the opposite multiplication and heat, since \(g\) is centered and nonzero. With both strips zero apply the two letters in sequence. Thus \(b_2\ge1\) in all cases. The stronger lower bound
\[
                        |B_D(o)|\ge 3^{D-2}\qquad(D\ge2)
\]
follows. All exponential arguments use the complete cutoff through 7. Adding further measurements leaves the obstruction in force. This completes U4. \(\square\)

## 6. At the very next spectral line

**Theorem U4+.** In the preceding construction one may choose the first positive even eigenfunction \(g\) to be Morse and the relative factor \(\sigma>1\). On this same product let \(V_*\) be the complete band obtained from \(V_5\) by adding the very next line. Then
\[
              V_*=V_5\oplus\mathbb R(g\otimes1),\qquad \dim V_*=17 .
\]
Every lower and upper bound proved for \(V_7\) through five observations holds already for \(V_*\), with the factor 5 removed from (U48). A comparison for a larger cutoff restricts to the smaller one since the complete spectral identification fixes the lower eigenspaces. In particular \(3\le n_{17}\le n_{26}\le4\) at rank two, with equality unresolved. At six observations the exponential lower bound \(1+2^{D-1}\) also holds for \(V_*\). Thus the change of minimum at \(r\ge3\) occurs at a **single simple eigenline**. This rank-two cubic lower bound uses just the original observations and full cutoffs.

To arrange this line, the first-order splitting forms on the round degree-two harmonic space are all real symmetric five-by-five forms under variation of an even density. Indeed products of two homogeneous traceless quadratics span all homogeneous quartics in three variables. They give \(x^2y^2=(xy)^2\), \(x^2yz=(xy)(xz)\),
\[
              x^3y=(xy)(x^2-z^2)+(xz)(yz),\qquad
        x^4=(x^2-y^2)(x^2-z^2)+x^2y^2+x^2z^2-y^2z^2
\]
and the permutations of these monomials. Homogeneous restriction to the sphere is injective. Both spaces have dimension 15, giving linear independence of the unordered products of an orthonormal basis. Integration against arbitrary even polynomials thus gives every splitting form by the mass variation formula \(-6\int h u_i u_j\,d\sigma\), with the round probability measure used in this formula. Choose a form with distinct eigenvalues and lowest eigenline \(x^2-y^2\). A sufficiently small positive perturbation gives a simple lowest even line with a Morse representative, by spectral projection onto the cluster and diagonalization of its first derivative. The quadratic has three distinct axes and all critical points are nondegenerate. Make the first odd lines simple by a further small perturbation within these open conditions. Start UW inside this smaller open ball. The first even eigenvalue is strictly above 5 and below every new mixed excitation, and choosing \(\sigma\in(1,1.01)\) as in (U42) gives the claimed single next line.

Here is the quantitative scalar substitute for (UW3). On a fixed compact connected Riemannian manifold let \(g\) be a smooth Morse function. There are \(c,C>0\) such that for all real smooth mean-zero \(v\) of unit \(L^2\) norm and spectrum through \(M\ge1\),
\[
                      \|\langle dg,dv\rangle\|_2
                                      \ge c(1+M)^{-C}.           \tag{U410}
\]
Use probability volume. Fixed Sobolev estimates give \(\|v\|_{C^2}\le H=C(1+M)^C\), taking \(H\ge1\), and \(\langle dg,dv\rangle\) has Lipschitz bound \(C_g H\). The critical set of \(g\) is finite, of size \(b\). Away from its \(\epsilon\)-neighborhood the gradient has norm at least \(c_g\epsilon\) for small \(\epsilon>0\), by nondegeneracy. Starting at any point, ascend by the gradient flow until first entering this neighborhood. It takes at most \(\operatorname{osc}(g)/(c_g\epsilon)^2\), since the derivative of \(g\) along the flow is its squared gradient. Every value of \(v\) is therefore within
\[
             H\epsilon+C_g\epsilon^{-2}\|\langle dg,dv\rangle\|_\infty
\]
of one of the \(b\) values at critical points. The image of \(v\) is connected and has diameter at least one. Its covering by those \(b\) intervals therefore has total length at least one. Taking \(\epsilon=c'_g/H\) sufficiently small gives a supremum lower bound \(c''_g H^{-2}\) on the derivative. On a ball of radius \(c'''_g H^{-3}\) about a maximizing point at least half this lower bound persists. The uniform small-ball volume estimate proves (U410). A complex version follows by taking a real or imaginary part of norm at least \(1/\sqrt2\).

For the final \(g\) of UW the constants can be taken uniformly over the chosen small ball by \(C^2\) stability of the finite nondegenerate critical set. In UW §4 the background gradient contraction of \(g\) with \(v\) differs from the final one by the positive factor \(\rho/\rho_0\). Thus the covering and (U410) bound the largest amplitude from below by \(c(1+M)^{-C}\). Decrease the allowed \(\delta>0\) if needed. All additive errors there, after division by \(a_B\), are \(O(B^{-1/2+1/16}(1+M)^C)\) or smaller. This gives for the single letter
\[
      c\,a_B B^{-2-1/128}\|v\|
             \le \|G_j(gv)\|
             \le C\,a_B B^{-2+1/128}\|v\| .                    \tag{U411}
\]
Its ratio is still \(O(B^{1/64})\). Equations (U45)–(U48) apply with this one letter. The heat-product assertion (U49) follows also by applying (U411) to the mean-zero part and subtracting the constant, since \(g\) is itself a heat vector. The proof for \(R_D\) in Section 5 gives the claimed six-observation lower bound. The smaller band's proof is unaffected, as are the pair density and four-observation arguments. \(\square\)
