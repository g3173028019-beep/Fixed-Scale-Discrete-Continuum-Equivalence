# Two-clock amplitude regularity is not forced by the smooth record

The ordered pair construction in [MD](mixed_device.md) admits a second localization estimate specific to rational rank two. It yields a counterexample to inferring [TE3](mixed_two_escape.md) from positivity, a gap, a common cutoff, bounded observations and the full five-insertion data, even for the very same cyclic smooth sources used by TE. The placement in this note has four coordinates. The distinction is important for the remaining question in three coordinates.

## 1. A fixed datum with two different growth laws for its unique pair isometry

**Theorem FA.** Fix a closed connected smooth four-manifold, a nontrivial complete finite band through \(\Lambda\), a finite list of positive times of rational rank two and spacing \(a>0\). Order an orthonormal smooth Laplace eigenbasis \(\phi_i\) by nondecreasing energy \(\lambda_i\), counting multiplicities. There is a reversible, positive semidefinite realization on the whole lattice \(a\mathbb Z^4\) with common stationary masses, all loops and nearest-neighbor pairs positive, a positive probability floor, bounded jumps, exact band cutoffs and finite-image observed representatives, matching all stationary mixed words through five insertions. Its pair isometry \(U\), defined on the whole smooth space in the construction, has
\[
                   \|U\phi_i\|_\infty
                        \le C\exp(C(1+\lambda_i)^2).             \tag{FA1}
\]
For every \(0<\delta<1\) and \(2<p\le\infty\) there exists \(c_{\delta,p}>0\) such that at **every** sufficiently large cutoff \(X\), at least the fraction \(1-\delta\) of the indices \(0<\lambda_i<X\) satisfy
\[
                         \|U\phi_i\|_p\ge\exp(c_{\delta,p}X^2).
                                                                  \tag{FA2}
\]
In particular (T3) fails on every subset of positive lower density. When an observed square is cyclic, \(U\) is intrinsic to the actual comparison on the full smooth \(L^2\), by the positive pair Gram construction. There is no arbitrary extension on invisible high modes in that case.

For that same smooth source, time list and spacing, [TE, Section 4](mixed_two_escape.md) supplies a four-dimensional realization with \(\log^+\|U\phi_i\|_\infty=O((1+\lambda_i)^{3/2})\). Thus the amplitude property can change under five-insertion equivalence with **no change even in microscopic placement dimension**. The operators, masses and identification are common across times within either model, but are allowed to differ between the two models. Commutation outside the measured space is not imposed.

## 2. Exact short packets for two heat times

Use the two auxiliary half-generator times \(\sigma_1,\sigma_2\) of MD and its common high-space isometry and motions. Keep its finite auxiliary low cutoff \(R\), low modes, finite primary part, two masks \(U_0,V_0\), high coordinate space and family \(\mathcal Z\) of \(q\) prescribed cross vectors. The high enumeration starts at \(i=1\) after the low modes, so it differs from the global enumeration by a fixed finite offset once \(R\) is chosen. The needed estimates are [the radial bounds (D1)–(D12)](mixed_device_radial.md), including \(R+\sqrt i\lesssim1+\lambda_i\), the terminal normalization \(F_i\) uniformly bounded below, and a fixed \(\alpha>0\) for which the constant term of the angular-degree-zero polynomial at radial level \(m\) is \(p_m=\epsilon e^{-\alpha\sqrt m}\) for \(m\ge1\), with \(p_0=1\).

Change the ordered list in MD Section 3. Include the coordinate vectors \(e_i\) at score \(i/q\), \(F z\) for \(z\in\mathcal Z\) at score one, and the vectors
\[
             (F_i z_i e^{-s_{\mathbf a}\lambda_i})_i,\qquad
       s_{\mathbf a}=(a_1\sigma_1+a_2\sigma_2)/2,\quad
               \mathbf a\in\mathbb N_0^2,\quad b=a_1+a_2\ge1
\]
at score \(b^2\). The number of entries of score at most \(T\ge1\) is at most \(C qT\), with absolute \(C\), since there are \(b+1\) exponent pairs of degree \(b\). The coordinate vectors again give a dense list. Apply each positive effect's square root to this list, choose the orthonormal coordinates adapted to successive spans as in MD, and interleave the rows of the finitely many effects. Their Gram and multiplier identities are unchanged. With a fixed enlarged integer \(B\) this isometry \(O\) satisfies
\[
 \begin{split}
       Oe_i&:\quad u\le B(i+q),\\
       OFz&:\quad u\le Bq,\\
       O(F_i z_i e^{-s_{\mathbf a}\lambda_i})_i
                        &:\quad u\le B q b^2 .
 \end{split}                                                      \tag{FA3}
\]
The bounds are statements of exact support. The increase of \(B\) is fixed before choosing the radial parameters and the final cutoff. The first two inequalities are the original requirements for adjacent elimination, with ending levels \(L_i=Bq+(B+1)i\). Therefore the layer changes \(W_m\), the removal of ended rows and the recentering \(u'=u-d(m)\) still have (MD4). The same infinite complementary coordinates give unitarity, exact simultaneous intertwining and the terminal map \(O F\).

For every active output position one now has
\[
       |(Qz)_{u',m,\ell,\nu}|
           \le C\|z\|\exp[-c(\sqrt m+u'/q+\ell)]
                              \qquad(z\in\mathcal Z).             \tag{FA4}
\]
Indeed put \(y=u'/q\). As in (MD6), every contributing input satisfies \(R+\sqrt i\ge c_0\sqrt{1+m+y}\). The constant coefficient in the radial polynomial contributes only on the bounded prefix \(y\le C_B\) by \(OFz\) and (MD4), and only for \(\ell=0\). Its amplitude is bounded by \(C\exp(-\alpha\sqrt m)\|z\|\). For a monomial of positive degree \(b\), the row acts on the third packet in (FA3), up to a scalar coefficient and a normalization power depending on that monomial. Ended columns of \(W_mO\) have zero value on the active row, so (MD4) applies to the full list. The contribution is identically zero unless \(y\le C_B(1+b^2)\). For every remaining degree the sum over its terms costs at most
\[
                   C\|z\|\exp[-c_1 b\sqrt{1+m+y}]
\]
by (D12), the lower energy still present, and the unit row norm. More explicitly (D12) bounds the sum of the absolute coefficients times the heat factors at each contributing index. Applying Cauchy–Schwarz to the absolute row entries against the absolute input coefficients then gives this estimate without a mode-count loss. For unbounded \(y\) one must have \(b\ge c_2\sqrt y\). Also \(b\ge\max(1,\ell)\) for every nonconstant monomial. Thus \(b\sqrt{1+m+y}\) pays a fixed multiple of \(\sqrt m+y+\ell\), with half the exponent left for geometric summation in \(b\). These bounds give (FA4).

## 3. Keeping the row coordinate unfolded

Write \(u_0=\lfloor(u'-1)/q\rfloor\), and let \(\gamma_2:\mathbb N_0\to\mathbb N_0^2\) be the nested traversal of [FE, Section 6](five_max.md) starting at zero, with consecutive points at unit distance and \(\|\gamma_2(m)\|_\infty\le3\sqrt{m+1}\). Use raw integer positions
\[
                              (u_0,\gamma_2(m),\ell).
\]
The extra sine or cosine index at angular degree \(\ell\) has multiplicity at most two. Each raw position houses at most \(2q\) slots by injectivity of the traversal. All displacements are bounded independently of \(R\), since the row changes by at most two per original radial operator, the radial index by at most one and the angular index by at most one. Squaring only doubles these bounds.

Divide all raw coordinates by a sufficiently large fixed integer \(J\), take floors and add one to the first cell coordinate to avoid the root. Use the common mean motion of FE in dimension four with masses \(\pi_x=\pi_0\rho^{\|x\|_\infty}\), \(0<\rho<1\). It is chosen before \(J\). On these cells,
\[
           \pi_x^{-1/2}\le C_\rho
                       \exp\!\left[\frac{C'_\rho}{J}
                                      (u'/q+\sqrt m+\ell)\right].
\]
Thus (FA4) pays the inverse square-root mass cost by taking \(J\) sufficiently large. The per-cell norm loses at most \(\sqrt{2qJ^4}\), polynomial in the cutoff and absorbed by the arbitrary inverse powers in (FE8). The terminal effects, high compression, common cross vectors and desired positivity bounds are exactly those of MD. Hence its conditional laws and its final products with their adjoints yield all claimed stochastic, spectral and support assertions. All choices now refer to one fixed large cutoff.

For an individual high input \(i\), the occupied slots satisfy \(m\le L_i=O(1+i),\ \ell\le m,\ u'\le C(1+i)\) by (MD4) and (FA3). Their cell radii are bounded by \(C'(1+i)\). Each entry of the normalized counting isometry is at most one in modulus. The finite conditional labels and slot count are uniformly bounded over the cells for the final cutoff. Thus the corresponding \(L^\infty\) norm is at most \(C\exp(C i)\) after division by the square root of the cell mass. The smooth counting bound \(i=O((1+\lambda_i)^2)\) gives (FA1).

## 4. A positive amount of mass escapes at every large cutoff

For a positive energy cutoff \(X\), let \(N\) be the number of modes below \(X\) above the fixed finite low and primary region. Weyl's law in dimension four gives \(N\asymp X^2\). Write \(I_X\) for this list of \(N\) high indices. They have no primary component because \(V_0=I,\ U_0=0\) there. Let \(\Pi_b\) project onto the first \(b=\lfloor\delta N/4\rfloor\) terminal rows, with the terminal level \(m=0\) counted before tiling. Bessel's inequality for the orthonormal columns of \(O\) gives
\[
                         \sum_{i\in I_X}\|\Pi_b Oe_i\|^2\le b .
\]
Thus at least \(N-2b\) of these columns have squared norm at least \(1/2\) on rows \(u>b\). At \(m=0\) there are no ended indices or row rotations yet. The actual terminal output \(F_i Oe_i\) retains at least a fixed positive amount of squared norm on those rows, uniformly in \(X\) and \(i\) because \(\inf_i F_i>0\). Every such slot lies in a cell with first coordinate at least \(b/(qJ)-1\).

In every cell the conditional high labels are orthonormal. Therefore integrating the squared absolute value of \(U\phi_i\) over the union of these distant cells yields at least the indicated terminal squared norm. Terms in other slots of the same cells cannot cancel it. For some constants \(c_\delta,c>0\), all sufficiently large \(X\), and at least the fraction \(1-\delta\) of the entire nonconstant spectrum through \(X\), we obtain
\[
              \left\|\mathbf1_{\{x_1\ge c_\delta X^2\}}
                             U\phi_i\right\|_2\ge c .             \tag{FA5}
\]
The loss of finitely many omitted low modes is absorbed in \(\delta\). The set of cells in (FA5) has probability at most \(C_\delta e^{-c'_\delta X^2}\) by the geometric cell masses, since the number of cells of sup radius \(j\) is polynomial in \(j\). Hölder gives (FA2) for every fixed \(p>2\), including \(p=\infty\). This proves FA. \(\square\)

The same example permits a lower bound on \(|g|\) for any one specified nonconstant observed eigenprobe \(g=Uf\). Indeed use \(f\) in the observed orthonormal basis. In the common cubature of FE Section 7 avoid the finitely many smooth level sets for which its label \(Y_1\) in (FE15) could vanish at a choice of the auxiliary signs. These level sets are null by the eigenfunction equation and strong unique continuation. Exact finite positive cubature of the finite list of continuous test functions can be chosen on the complement of a null set. The integral vector is in the relative interior of the closed convex hull of their joint values, since a supporting equality at the integral would be an equality everywhere by full support and continuity. The complement of the null set is dense, so its convex hull contains that relative interior, for example by approximating the vertices of a small surrounding simplex by convex combinations. Use one finite such combination. The finitely many label values after the choice of \(R\) then have a strictly positive minimum absolute value. This proves the stronger (FA5) with \(gU\phi_i\) in place of \(U\phi_i\), with a changed positive constant.

## 5. What is and is not controlled by positive observations

For the model in FA, \(Ue^{-tL^\beta}\) has no bounded extension \(L^2\to L^p(\pi)\) for any fixed \(t>0,\ p>2,\ 0<\beta<2\), by testing (FA2) on the unit eigenvectors. At \(\beta=2\) such a map exists even into \(L^\infty\) for sufficiently large \(t\), by (FA1), polynomial counting and Cauchy–Schwarz. In contrast all actual positive mixed translates of the observed square are uniformly bounded by \(\|g\|_\infty^2\), since the common defect lies in the kernel of every listed step. The inverse problem is therefore sensitive to estimates uniform across the individual high eigenfunctions, even when the observed orbit itself has a uniform supremum bound and every one of the recovered high vectors is individually bounded.

The error exponent in (FA5) is stronger than the subexponentially small escape required in (T1). The present four-dimensional architecture still uses the two independent coordinates of the radial traversal. Nothing in this construction rules out a new implication of **three-dimensional placement** together with the stochastic constraints, or supplies a three-dimensional realization. In particular it would not be valid to deduce that the original three-versus-four endpoint is decided by this counterexample to amplitude regularity alone.
