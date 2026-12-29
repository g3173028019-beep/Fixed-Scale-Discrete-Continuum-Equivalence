# Transfer of the exterior volume, simultaneous perturbations and actual clocks

This note completes [Theorem MV](mixed_volume.md). Fix \(d(r-1)>2r\), and the frequency scales \(E\), common scale parameter \(R\), and \(T_E=R/E\) of that proof. We use \(H_R\ge1\) as its approximation parameter and abbreviate \(D_R=R(1+H_R)\). The only clocks ultimately used for the measured input are nonempty sums from the specified finite list.

## 1. Analytic continuation estimates

**Uniform heat bound.** On a sufficiently small complex \(C^k\) ball about any fixed smooth real cometric with simple first positive eigenvalue, \(k>d+6\), the first square and the states \(K_t^A f_A^2\) have single-valued bounded holomorphic continuations in fixed \(L^2\) coordinates, uniformly for \(t\ge1\). The same holds inside a fixed invariant symmetry space with simple first positive eigenvalue there and the unit in that space. In that version only variations preserving the symmetry are used. On the real points these continuations agree with the ordinary normalized square and its heat translates.

To verify this, work with probability density \(\rho_A\) against fixed flat measure and take the positive local branch of its holomorphic continuation, using \((\det A)^{-1/2}\) and normalization by its integral. Choose an integer \(j>d/2\) with \(j+3<k\). In function coordinates \(L_A=-\rho_A^{-1}\partial_i(\rho_A A^{il}\partial_l)\) varies holomorphically as an operator \(H^{j+2}\to H^j\). At the fixed real center, take a small circle isolating the simple excited energy, a circle isolating zero, and a sectorial contour with vertex \(\delta>0\) strictly between zero and the first positive energy, and angles \(\pm\pi/4\) from the positive axis. The last contour encloses the positive spectrum and omits zero. The resolvent on these contours is uniformly bounded \(H^j\to H^{j+2}\), by elliptic norm equivalence and the bounded ratios \((1+\lambda)/|w-\lambda|\). On a small complex ball the Neumann series for the resolvent retains the bounds. The first isolated projection on a fixed nonorthogonal vector gives a holomorphic eigenfunction, normalized by the bilinear square \(\int f^2\rho_A\) and its local nonzero square root. The sign disappears on squaring. The Sobolev algebra bound gives the claimed uniform norm for the square.

For the heat continuation add the zero-energy projection to the sectorial contour integral of \(e^{-tw}(w-L_A)^{-1}\) with the orientation enclosing the positive real spectrum. The zero eigenvalue persists since the constant is fixed and the local projection has rank one. The integral is bounded uniformly for \(t\ge1\) since \(\operatorname{Re} w=\delta+s/\sqrt2\) along either ray, parametrized by \(s\ge0\). At real points spectral calculus verifies the formula. Thus it defines the needed holomorphic continuation with no growing factor from arbitrarily long times. This is the sectorial estimate of [GE Section 3](five_genuine_entropy.md) with the constant projection taken out separately. The elementary argument is valid on the even chart at the flat reference and on the full simple chart at the split metric.

The coefficient list of (V9) in [MV](mixed_volume.md) consists of unit vectors each supported on at most \(R\) times. All flat Fourier tests are unit vectors in fixed \(L^2\). The tested matrix therefore has operator norm at most \(C\sqrt{MR}\) on each such complex neighborhood. In particular \(\log|\mathcal D_R|\le C M\log(2+R)\), including on fixed analytic parameter disks within these neighborhoods.

**One-variable transfer.** Suppose \(D\) is holomorphic on \(|z|<16\), with \(\log|D|\le U\), \(U\ge1\), and \(\sup_{|z|\le1}|D(z)|\ge e^{-V}\), \(V\ge1\). If \(I\subset[-2,2]\) is a closed interval of length \(\delta>0\), then for an absolute \(C\)
\[
              \max_{x\in I}|D(x)|
                  \ge\exp[-C(U+V)\log(10/\delta)].              \tag{VT1}
\]
Take \(n+1\) equally spaced points in \(I\). On \(|z|\le1\) each numerator of the Lagrange polynomials has factors bounded by 3. The denominator at index \(i\) has magnitude \((\delta/n)^n i!(n-i)!\). Hence the sum of the absolute interpolation weights is at most \((6e/\delta)^n\). On the circle of radius 10 every interpolation node has distance at least 8. The ordinary Cauchy interpolation remainder on \(|z|\le1\) is consequently bounded by \((10/9)e^U (3/8)^{n+1}\). Choose \(n=\lceil C_0(U+V)\rceil\) with \(C_0\) a sufficiently large absolute constant. The remainder is less than \(e^{-V}/2\). The interpolation bound proves (VT1). In particular a cost \(O(MD_R)\) in the negative logarithm persists under any fixed number of transfers to fixed positive-length intervals. A final interval of length \(c_* e^{-H_R}\) from an initial cost \(O(MR)\) gives cost \(O(MD_R)\). These are the precise forms used in Section 5 of MV.

## 2. From canonical times to nonnegative integer sums

Suppose for every chosen scale the sums of the desired positive clock list cover \([T_E,2T_E]\) to mesh
\[
                  o\!\left(T_E/D_R\right)
                                                               \tag{VT2}
\]
uniformly as \(R\) increases. It suffices to cover two fixed subintervals strictly inside its left and right halves, using, for instance, \([9T_E/8,11T_E/8]\) and \([13T_E/8,15T_E/8]\). The latter avoids boundary choices. Denote by \(C_1\) a fixed bound for the inverse exponent in (V3), allowing any fixed additional transfers described in Section 3. Use \(J_R=\lceil C_2 D_R\rceil\) with \(C_2\) sufficiently large after \(C_1\). In each of these two subintervals choose \(J_R\) actual sums spaced by at least \(cT_E/J_R\). By taking slightly smaller target intervals and perturbing equally spaced target points within the mesh, (VT2) provides them. All sums can be chosen before the final metric is specified. A representation by nonnegative integers uses at most \(2 T_E/\tau_{\min}\) terms, since the smallest listed clock \(\tau_{\min}\) is positive. No negative time or subtraction of times is used.

Interpolate each canonical sample \(t_{E,i}\) at the \(J_R\) nodes in the same half of the interval, taking either half for a midpoint. For each scalar multiplier at energy \(\lambda\ge0\), the real interpolation remainder is bounded by
\[
 \frac{\sup_{\xi\ge T_E}\lambda^{J_R}e^{-\xi\lambda}}{J_R!}
                                (T_E/2)^{J_R}\le 2^{-J_R}.       \tag{VT3}
\]
This also holds at a node, where the error is zero. The last inequality uses \(x^J e^{-x}\le J!\), valid termwise in the positive exponential series. The Lagrange coefficient sum is at most \(e^{C_3 J_R}\), by the same factorial products as in (VT1) and the stated node separation. The coefficients sum exactly to one, and polynomials through degree \(J_R-1\) are interpolated exactly. Thus the coefficient moment cancellations of MV, including the constant, persist on the actual sums.

Let \(\mathcal T_{\rm can}\) be the operator of all canonical columns at a real metric of (V3) and \(\mathcal T_{\rm sum}\) the operator of the chosen actual columns. With \(P_R\) the interpolation map on coefficients, spectral calculus and (VT3) give
\[
  \|\mathcal T_{\rm can}-\mathcal T_{\rm sum} P_R\|
            \le C\sqrt{R\log R}\,2^{-J_R},\qquad
                \|P_R\|\le C\sqrt{R\log R}\,e^{C_3 J_R}.
\]
The common norm of \(f_A^2\) is bounded in the analytic neighborhood. Take \(C_2\) large enough that the first error is less than \(e^{-C_1 D_R}/2\) at all large \(R\). On the subspace of at least \(cR\log R\) good right singular directions of (V3), the map \(\mathcal T_{\rm sum}P_R\) is bounded below by this last quantity. Since \(P_R\) is injective there, its image gives at least \(cR\log R\) directions for the actual mixed column operator bounded below by \(e^{-C_4 D_R}\), with all cancellations retained. In particular one can choose orthonormal mean-zero output vectors
\[
         v_j=\sum_{E,\nu}d_{j,E,\nu} K_{s_{E,\nu}}^A f_A^2,
             \quad \|d_j\|_1\le e^{C_5 D_R},\quad
                      \#\{j\}\ge c R\log R,                    \tag{VT4}
\]
where \(s_{E,\nu}\) are actual sums in the respective intervals. To obtain these vectors take an orthonormal basis of the range of the good coefficient subspace and use the inverse on that range. The conversion from Euclidean coefficient norm to \(\ell^1\) costs at most the square root of the number of nodes.

For \(H_R=o(\log R)\) the mesh condition (VT2) holds at every sufficiently large \(R\) for the algebraic list in MV and for almost every positive list of length \(r\). The following direct argument covers both cases. Set \(a=r-1\) and, after dividing by the first time, denote the other times by \(\xi\in\mathbb R^a\). For almost every \(\xi\), all sufficiently large dyadic \(M_0\) have the property that \(\{\mathbf n\cdot\xi\bmod1:0\le n_j<M_0\}\) is within \(M_0^{-a+\varepsilon}\) of every point of the circle. To prove this average a smooth positive bump of width \(\delta=M_0^{-a+\varepsilon}\) on that grid. Its mean is \(c\delta\), and its Fourier coefficients are bounded by \(C\delta(1+|k|\delta)^{-2}\). The \(k\)-th nonconstant character average has modulus at most \(\prod_j\min(1,(2M_0\|k\xi_j\|_{\mathbb R/\mathbb Z})^{-1})\). Integrating in \(\xi\) gives \(O((\log M_0/M_0)^a)\) independently of \(k\ne0\), hence the same bound in expectation for the supremum of the deviation over all bump translates by summing the absolute Fourier bounds. The probability of deviation at least \(c\delta/2\) is \(O(M_0^{-\varepsilon}(\log M_0)^a)\), summable on dyadic \(M_0\). Borel–Cantelli proves the assertion. Take a dyadic \(M_0\asymp T_E\) small enough that the contribution of the last \(a\) times is at most \(T_E/2\), and add a nonnegative multiple of the first time. This gives mesh \(O(T_E^{1-r+\varepsilon})\). Choose \(\varepsilon>0\) small enough that \((1-\beta_+)(r-\varepsilon)>1\). Then \(D_R T_E^{-r+\varepsilon}\to0\) uniformly.

For the explicit list \(\xi=(\theta,\ldots,\theta^{r-1})\), \(\theta=2^{1/r}\), a direct proof for that list alone could choose \(R\) separated actual nodes in \([T_E,2T_E]\) as in [JI Section 3](five_joint_filters.md), and use those in the original determinant. To obtain the **same** canonical proof and approximating metrics as for the other lists, Section 4 below gives the stronger mesh estimate for this explicit list.

## 3. Simultaneous additional perturbations and low energies

Keep the determinant, columns and flat tests of (V4) chosen at \(A_R\). Suppose \(s\mapsto \widetilde A_R(s)\) is holomorphic for \(|s|<16\), starting at \(A_R\), remaining in a fixed analytic cometric neighborhood as in Section 1, and real smooth at real parameters with the desired new property for all \(1\le s\le2\). This includes smooth high-frequency perturbations with arbitrarily many packets if their combined perturbation is uniformly small on that disk in the fixed \(C^k\) norm. The coordinate system need not itself be the cometric. Any holomorphic conversion to cometrics satisfying the same bound suffices.

Equation (VT1) applied to \(\mathcal D_R(\widetilde A_R(s))\) gives some \(s_R\in[1,2]\) with
\[
               |\mathcal D_R(\widetilde A_R(s_R))|
                                      \ge e^{-C_6 M D_R} .
\]
The constant is independent of the size of the packets and of \(R\), once the analytic ball is fixed. It does not depend on the frequency of a packet or the dimension of the family used to build the holomorphic line. The singular-value proof of MV and Section 2 above therefore give (VT4) at this final real metric. Only the tested determinant is transferred. The favorable right singular subspace is selected after the transfer, which avoids any requirement of stability of individual singular vectors. Alternatively, a uniformly smaller perturbation than \(e^{-C' D_R}\) for sufficiently large \(C'\) in \(C^k\) retains the original singular directions directly, by the uniform Cauchy derivative bound and the polynomial number of tested columns.

Here is a useful energy truncation estimate for (VT4). For any fixed \(A_0>0\) and all vectors with coefficient \(\ell^1\) cost at most \(e^{C_5 D_R}\), the component above energy
\[
                      X_R=A_0(1+H_R)R^{\beta_+}
\]
has norm at most \(C e^{-(A_0-C_5)D_R}\). Every heat time in their definition is at least \(R^{1-\beta_+}\). Thus on energies above \(X_R\) the heat multipliers are at most \(e^{-A_0 D_R}\), and the common first-square norm is bounded. Polynomial losses from the number of vectors can be absorbed by a small increase of \(A_0\). In particular when \(H_R=o(\log R)\), taking any \(\beta_+'>\beta_+\) gives a tail smaller than every \(e^{-C D_R}\) beyond \(R^{\beta_+'}\). One can project onto the low-energy subspace and use the inverse Gram square root of the projected columns if exact orthonormality of the low part is desired. The coefficient costs change by at most a polynomial factor, since the full columns were orthonormal and the deleted part has operator norm exponentially small.

For example, for a Baire argument one may use \(H_R=\log\log R\). The bounds in (V2) then give convergence to the prescribed smooth metric in every fixed derivative norm. The log of each coefficient cost is \(O(R\log\log R)\), while \(\ell\ge cR\log R\) directions are available. One may replace \(\log\log R\) by any diverging \(o(\log R)\) sequence. The metric, test functions and approximating sequences in these assertions concern only the proof of a property on a smooth open set. They require no limiting microscopic lattice.

## 4. Mesh for the algebraic times

In fact (VT2) holds whenever the vector \(\xi\in\mathbb R^{r-1}\) of ratios to the first time obeys
\[
     |p+\mathbf q\cdot\xi|\ge c\|\mathbf q\|_\infty^{1-r}
       \qquad (p\in\mathbb Z,\quad 0\ne\mathbf q\in\mathbb Z^{r-1}).
                                                                  \tag{VT5}
\]
For \(\xi=(\theta,\ldots,\theta^{r-1})\), \(\theta=2^{1/r}\), the polynomial \(x^r-2\) is irreducible by Eisenstein. A nonzero combination in (VT5) is an algebraic integer. If its absolute value is below one then \(|p|\le C\|\mathbf q\|_\infty\), and all other conjugates have modulus at most \(C'\|\mathbf q\|_\infty\). The nonzero integer norm proves (VT5). Otherwise the inequality is immediate with \(c\le1\).

For \(M_0\ge1\) use the covolume-one lattice
\[
 \mathcal L_{M_0}=
    \left\{\left(\frac{\mathbf q}{M_0},
                M_0^{r-1}(p+\mathbf q\cdot\xi)\right)
             : \mathbf q\in\mathbb Z^{r-1},\ p\in\mathbb Z\right\}.
\]
Its shortest nonzero vector has norm bounded below uniformly. Indeed either \(\|\mathbf q\|_\infty\ge M_0\), or (VT5) gives a lower bound on the last coordinate, or \(\mathbf q=0\) and \(p\ne0\). Its covering radius is therefore bounded by some constant \(C_\xi\) independent of \(M_0\). For an elementary proof the closed Voronoi cell at zero is convex, has volume one by the translation tiling up to null boundaries, and contains a ball of fixed positive radius. A point in that cell at distance \(D\) from zero forms with the equatorial disk of this ball perpendicular to it a cone inside the cell of volume at least \(c'D\). This bounds \(D\) uniformly.

For any target \(s\in[T_E,2T_E]\), apply this covering with first \(r-1\) coordinates all equal to \(2C_\xi\) and last coordinate \(M_0^{r-1}s/\tau_1\), where \(\tau_1\) is the first time. We obtain nonnegative \(q_i\le3C_\xi M_0\) and an integer \(p\) satisfying
\[
             |\tau_1(p+\mathbf q\cdot\xi)-s|
                       \le \tau_1 C_\xi M_0^{1-r}.
\]
Choose \(M_0\asymp T_E\) sufficiently small in proportion that \(\tau_1\mathbf q\cdot\xi\le T_E/2\). Then \(p\) is positive for large \(R\). Hence the mesh is \(O(T_E^{1-r})\), which is \(o(T_E/D_R)\) by (V1) for every \(H_R=o(\log R)\). This proves the same-metric assertion in MV for these times as well.

## 5. Extension to any fixed simple first background

The local version of MV needs only the two charts of Section 1 and the explicit splitting in its proof. If an arbitrary smooth first-simple background \(A\) on the same torus is desired, use the simple-first path from [GE Section 5](five_genuine_entropy.md), valid for \(d\ge3\). Cover its compact image from a fixed split reference to \(A\) by finitely many full analytic neighborhoods as in Section 1. For instance fix a uniform radius \(\delta>0\) for such neighborhoods along the path, by a finite cover and shrinking. Choose successive centers along the path at mutual \(C^k\) distances at most \(\delta/100\). In the reference proof choose the cube of \(G\)'s and the splitting interval small enough to finish within \(\delta/100\) of the first center. All choices can depend on the fixed path but remain independent of \(R\).

From a determinant bound at a point within \(\delta/100\) of one center consider the straight line towards the next center. Its complex disk of parameter radius 16 lies in a full simple analytic chart. Evaluation at a point of the fixed real interval \([3/4,1]\) transports the lower bound by (VT1) with only a fixed factor in its negative logarithm, and places the new point within \(\delta/100\) of the next center. Iterating gives a determinant bound within \(\delta/100\) of \(A\). All intermediate real cometrics are convex combinations of finitely many fixed smooth centers and reference perturbations bounded in every \(C^j\), so they have uniform bounds in those norms. Use the final shrinking interval of MV to obtain (V2)–(V4). The first mode is Morse at the target and its small neighborhood when that is assumed additionally of the target itself. This extension does not require Morse simplicity along the connecting path, just simplicity of the first eigenvalue. The constants and selected scales here may depend on the target.
