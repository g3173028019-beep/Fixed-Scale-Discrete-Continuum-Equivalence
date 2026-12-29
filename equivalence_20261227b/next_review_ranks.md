# Review of NR and the four-observation question

**Verdict.** [NR](next_ranks.md) passes, including rank one, the common path normalization for \(r-1\) simultaneous directions and the all-rank residual choice. For \(r\ge2\) the unrestricted order-four minimum on this product remains between \(r\) and \(r+1\). Two natural ways of obtaining \(r\) from the moving bases fail on this very product. The separate factor bases already force support growth of degree \(r+1\), even without a fifth compression. Putting the product spectral list into one ordinary moving row in energy order also fails. Below I give quantitative obstructions, a sufficient coefficient test for a different ordering and an additional residual test which rules out every ordering with a linear bound on the number of completed paths.

## 1. Audit of the rank extension

The estimates of [NM](next_metric.md) at a polynomial density require \(e^{-cN}\ll\varepsilon\) and \(N^A\varepsilon\to0\) for each fixed \(A\). They hold with \(\varepsilon=e^{-N^{1/(24r)}}\) for each fixed integer \(r\). At a given rank the strict probability-normalized tests follow from the same lower bound \(c\varepsilon N^{-7/3}\). The countable intersections concern only \(r\), the spectral prefixes and the lower cutoff for \(N\). The later choices of real times do not enter. For a bounded range \(r\le r_0\) a harmonic weight \(e^{\ell^{1/s}}\) with \(s>24r_0\) suffices by the same estimates.

The fixed \(s\) scaling the second sphere avoids the countably many active-sum resonances. The quarter-density count and the product band follow from NM. At \(D=\lfloor N^{1/(12r)}\rfloor\), the number of monomials \(J=\binom{D+r}{r}\) satisfies \(J/m_N=O_r(N^{-1/12})\). Also \(e^{-c_\ell D}=o(e^{-2N^{1/(24r)}})\) for every fixed number \(\ell\) of second-factor directions. This is sufficient for the exact polynomial dependence and Gaussian variation contradiction of NM. For the fourth-order exclusion in \(n<r\), the intrinsic weight at one occupied first-factor line per window is at least \(cN^{-1}e^{-2N^{1/(24r)}}\) by the \(O(N^2)\) line bound. The required [FTS](five_mixed_four.md) exponent \(1/(6n)\) is strictly larger than \(1/(24r)\). When \(r=1\), the positive-dimensional lower bound is immediate, [CF](../dimensions_20261227/curvature_four.md) gives the line through four, and [FP](five_max_plane.md) the plane through five.

For \(r\ge2\) the normalization argument of [the product audit](next_review_product.md) works uniformly at all the additional generator times, using their common minimum in (NM8). The length constant is fixed before the profile decay exponent. Its amplitude can then be decreased to make \(S^{r-1}(1+\delta/4)\le1+2\delta\), with \(r\) fixed. Every depth-zero tensor coefficient is exactly \(F=S^{-(r-1)/2}\). A change along one cube edge either preserves the maximum depth or changes it by one. The exceptional edge coefficient and exceptional diagonal coefficients affect only columns already isolated at maximum depth \(l_I-1\) or \(l_I\), even when another coordinate realizes the maximum. The same unitary change conjugates all motions. Thus commutation and finite propagation hold simultaneously.

On the high complement of the low rectangle, \(i+j\gtrsim R\) by the lower Weyl count of the active even modes in both surfaces. Away from the final coordinate the product of corrected ratios has exponentially small error by a telescoping sum with \(r-1\) terms. Whenever one factor is final, its absolute size is at most \(C e^{-\zeta l_I}\), including the adjusted edge. Since \(v=\max_a v_a\le l_I=C_0(i+j+1)\) and \(u_1+u_2\le C(i+j)+2v\), these estimates imply the claimed pointwise residual by the unit norm of the moving row. The cell loss is \(O_r(R^{(r+1)/2})\) and is absorbed by (NM9). The terminal scaling cancels because \(S^{r-1}F^2=1\). Cellwise compression of the positive effects, the common tilted extra labels, the ambient rectangular heat approximation and the cutoff check carry over from NM. Products preserve the complementary norm bound, positive holds, nearest-neighbor entries and the probability floor over the fixed finite list. This verifies (NR1) and the stated bounds in (NR2).

## 2. The two terminal factor bases cannot be packed into \(r\) coordinates

Consider the actual arrays in NR before placing the conditional channels. Allow any layout with bounded multiplicity and bounded distance for every nonzero motion entry between slots. This includes the [FE](five_max.md) completion. The slot motion blocks are obtained by taking matrix elements between label vectors within cells, and the positive holds retain each used generator edge in the union of the listed supports.

**Lemma NR-A.** For \(r\ge2\) this array has at least \(cD^{r+1}\) slots within distance \(CD\) of one fixed terminal slot for all large \(D\). This assertion uses neither a prescribed middle multiplier nor any coefficient lower bound.

In the high-high portion of the terminal slice the first motion is \(T_1\otimes T_2\), where \(T_a\) is the first-generator heat in its moving basis at depth zero on that factor's high prefix complement. Each \(T_a\) has strictly positive diagonal by strict positivity in quadratic form of the smooth heat. There is a coordinate vector \(e_a\) whose first \(D+1\) translates by \(T_a\) are independent for every \(D\). Indeed the first ordinary generator in the high list has infinite spectral support by freeness modulo finite support. Such a generator exists because the first square reaches all even energies. Its normalized copy is a coordinate in that basis. Independence follows from polynomial interpolation, since a nonzero polynomial has finitely many roots.

The support graph of \(T_a\) consequently reaches at least \(D+1\) rows in \(D\) steps from that coordinate. In the tensor motion one can move in a single axis while using a diagonal entry on the other. Thus within \(2D\) moves from \(e_1\otimes e_2\) one reaches at least \((D+1)^2\) terminal slots. The high-high portion stays outside the removed low rectangle throughout.

Now fix any depth tuple \(0\le v_a\le\lfloor\epsilon D\rfloor\), \(a=2,\ldots,r\). Compose the between-depth motion blocks along one monotone route to this tuple. In the original tensor indices each surviving coefficient is a product of nonzero scalar edges. All intermediate orthogonal changes cancel. The only kernel directions come from ended indices with \(l_I<\max v_a\). There are at most \(C(1+\epsilon D)^2\) such indices since \(l_I=C_0(i+j+1)\). With a fixed small \(\epsilon>0\) the image of the reached terminal span still has dimension at least \(D^2/2\) for large \(D\). Every slot in its support is reachable in at most another \((r-1)\epsilon D\) moves. Distinct depth tuples use orthogonal slot sets. Multiplication by their count gives the asserted growth. \(\square\)

This rules out gaining a dimension by merely discarding the fifth compression while retaining the two first-generator bases. Using a product of independent realizations for the factors does not reduce this count.

## 3. One moving row also has a measurable cost

A different proposal is to order all active product eigenvectors in a single list and use [FMU §5](five_mixed_upper.md) with one direct generator and \(r-1\) paths. The following test uses only four observations. It also permits a change of basis on each layer.

Let \(\phi_i\) be distinct-energy active unit eigenvectors, let \(a\) be a normalized observed eigenletter, and write \(g=Ua\). Fix a scale \(E\) and a finite set of high labels with
\[
              \lambda_i\le E,\qquad
                   |\langle a^2,\phi_i\rangle|\ge e^{-A E}.
                                                                    \tag{R1}
\]
Each tested input is embedded on a cube \(0\le v_b\le l_i\), \(b=2,\ldots,r\), with a normalized scalar vector \(x_{b,i}\) in each path direction. At a given tuple the transformed label vectors \(v_{i,\mathbf v}\) form an orthonormal system and are eigenvectors of the direct generator on this layer with distinct multipliers \(e^{-\tau_1\lambda_i}\). We use the ordinary FMU hypotheses that the projection onto the entire layer has bounded propagation, disjoint layers are orthogonal, and the direct motion preserves the layers and has bounded propagation. A layer projection onto conditional coordinate slots is within cells. The coefficient of \(Uu\) against \(v_{i,\mathbf v}\) is \(\langle u,\phi_i\rangle\prod_b x_{b,i}(v_b)\) on the measured space. Assume
\[
                    |x_{b,i}(v_b)|\ge e^{-C E}
                              \quad(0\le v_b\le l_i).             \tag{R2}
\]
This lower bound holds for the usual positive path profiles with a terminal coefficient bounded below at zero and bounded final potential. In fact, with zero-mode profile \(p\) before the last potential, the eigen-equation gives
\[
        \eta d_i p_{l_i}x_{b,i}(l_i)
                =e^{-\tau_b\lambda_i}\langle p,x_{b,i}\rangle
\]
as in [NU §1](next_upper.md). The end coordinate is at least \(c e^{-\tau_b E}\) because \(p_0=1,\ p_{l_i}\le C\), the normalized initial entry is bounded below and \(\eta d_i\le C\). All earlier entries are at least a fixed multiple of the last by the decreasing profile and current ratios, also when the last edge has the bounded adjustment in NM.

**Lemma NR-B.** List the path lengths of the \(M\) labels in (R1) in decreasing order \(l_{[1]},\ldots,l_{[M]}\). Then
\[
 |B_{\lceil C' E\rceil}|\ \ge\
       \sum_{j=1}^{\min(\lfloor E\rfloor,M)}(1+l_{[j]})^{r-1}.   \tag{R3}
\]
Here and below the balls can be graph balls of the listed supports, or Euclidean balls in fixed jump units. Constants may depend on the model.

To prove (R3), use \(Z=P_{t_0}g^2=UK_{t_0}a^2\) for one fixed listed time. It is bounded and has exterior norm at most \(C e^{-cD}\) beyond radius \(D\), by the stationary gap and lazy contraction. Truncate at radius \(A' E\) with \(A'\) large enough. At every surviving tuple, every tested coordinate of \(Z\) has modulus at least \(e^{-(A+t_0+(r-1)C)E}\) by (R1)–(R2). The truncation error is smaller than half this value uniformly. Project the truncated vector to each layer, retaining every one of these coordinates as nonzero. The projected vectors still live in a ball of radius \(O(E)\).

If \(M_{\mathbf v}\) tested labels survive on that layer, its first \(\lfloor E\rfloor\) powers starting at zero under the direct generator span dimension at least \(\min(\lfloor E\rfloor,M_{\mathbf v})\) by the Vandermonde determinant. This is exact rank and needs no conditioning estimate. The power supports stay within radius \(O(E)\). Sum these dimensions over the orthogonal layers and count how many tuples have at least \(j\) surviving labels to obtain (R3). \(\square\)

**Failure of the spectral-order flattening on the original NR product.** Use \(a=f_{1,1}\otimes f_{2,1}\). By (NR3) and the surface count, at least \(m_N^2\) distinct tensor labels from the two interval lists have energies comparable to \(E=C_0N^2\) and coefficients at least \(cN^{-2}e^{-4N^{\delta_r}}\). The scale constant is chosen so all energies are at most \(E\). Every such index in the full active energy order has size \(\gtrsim E^2\) by (NM1). Thus the ordinary linear-length rule in the single product list gives
\[
                 |B_{C'E}|\gtrsim m_N^2 E^{2(r-1)} .
\]
For \(r=2\) the extra factor \(m_N^2\) is unbounded. For \(r>2\) even the power \(2(r-1)\) exceeds \(r\). This prevents a placement with growth \(O(E^r)\) in every rank \(r\ge2\). The same argument applies to an energy listing restricted to even-even pairs, since that sector already has the full leading active count.

## 4. A coefficient test and the freedom to reorder

Use the intrinsic weights \(w_\lambda\) in FTS and set
\[
       N(T)=\#\{\lambda\le T:w_\lambda>e^{-T}\}.
\]
For the one-line active energies of NR, \(N(T)=O(1+T)\) is necessary for any single-row construction in §3 with
\[
                    \#\{i:l_i\le L\}\le C(1+L).                \tag{R4}
\]
Here (R1) may use any observed pair \(a b\), since the same argument uses the bounded product of its two representatives. Among the \(N(T)\) lines one fixed pair supplies a positive fraction with coefficients at least a fixed multiple of \(e^{-T}\), by the finite number of pairs. If \(N(T)/T\) were unbounded, for that fraction (R4) forces the largest \(\lfloor T\rfloor\) lengths each to be at least \(c N(T)\) along the offending subsequence. Equation (R3) contradicts \(O(T^r)\) growth for \(r\ge2\). This includes arbitrary reorderings of the one-list linear schedule.

Conversely \(N(T)=O(1+T)\) suffices for the exact order-four upper \(r\), by a split into two types of arrays. Put the energies with \(w_\lambda>e^{-\lambda}\) on the first list. Its active count through \(T\) is \(O(1+T)\), so the moving-basis construction [FMA](five_mixed_active.md) with one direct heat and \(r-1\) paths applies to the projections of the finitely many pair seeds onto that list. Its polynomial-module argument uses only the projected seeds and the active count. On the second list \(w_\lambda\le e^{-\lambda}\) implies \(w_\lambda>e^{-T}\) only for \(\lambda<T\), so the positive weights in decreasing order satisfy \(w_j^*\le C e^{-cj}\). Use the diagonal high slots of FTS for these. The two parts are orthogonal and invariant under all heats. Their slots can share each \(r\)-dimensional cell in separate channels.

For precision, choose the full low spectral cutoff \(R\) above the finitely supported module remainders of the first list. FMA gives a bounded slot count for the first list at order four because its number of seeds is fixed. Its normalized cross vectors vanish uniformly as \(R\) grows. The second list also has bounded slot count and vanishing normalized vectors by (T2) of FTS. Apply one FTS conditional tilt to the combined vector in each cell and use the direct sum of the two high motions. The norms are exponentially small, the first-list propagation fits the mean support, and the product discrepancy is killed because the two high projections sum to the full high pair. This proves sufficiency without a fifth multiplier requirement. The first test in NR itself only bounds \(N(T)\) from below on some scales. It does not provide this sufficient upper estimate.

## 5. A residual strengthening that rules out all orders satisfying (R4)

The extra spectral condition here can be imposed in the very same smooth Baire choice as NR. This part concerns a residual subfamily of the targets in that theorem. The energy-order obstruction of §3 needed no extra condition.

**Proposition NR-C.** In the smooth even-density ball used for NR, one may impose residually that, for each positive integer \(K\), there are arbitrarily large integers \(N\) for which at least \(K N\) disjoint open intervals in \([N^2,2N^2]\) satisfy
\[
                   \|\mathbf1_I(L_r) f^2\|_2> e^{-\sqrt N}.      \tag{R5}
\]
One can simultaneously retain all opening, simplicity, nonvanishing and window conditions of NR. For the resulting products,
\[
                         \limsup_{T\to\infty}N(T)/T=\infty.       \tag{R6}
\]
Thus any reordering obeying (R4) is insufficient, for every \(r\ge2\).

We give the proof because producing only a fixed multiple of \(N\) intervals on one factor would leave (R6) undecided. As in NM, fixed normalization constants are harmless in the strict tests. In intermediate steps use \(r\,d\sigma\). Work on the quotient surface \(\mathbb{RP}^2\) for the even spectrum. All perturbations of its conformal factor lift to even densities on the sphere. Shrink the original near-round ball if necessary so the first odd eigenfunction is Morse. This follows by \(C^2\) continuity of the first cluster and the uniform Morse property of normalized round linear coordinates.

### 5.1. A geodesic segment of prescribed length without return in the unit tangent bundle

For every fixed \(T_0>1\) a dense open set of the conformal densities admits a unit geodesic with no return to its starting position and velocity during \((0,T_0]\). Openness follows by continuous dependence on compact time intervals and local injectivity near time zero. To see density, take any unit geodesic. If it returns before or at \(T_0\), write \(\tau\) for its primitive period. On one primitive circuit there is an arc free of other passages. Indeed distinct visits with the same velocity would shorten the period, and opposite velocities at a repeated point are impossible by reversing the geodesic and comparing at the midpoint. All other self-intersections are transverse and finite by compactness away from the locally injective diagonal.

Perturb the metric by \(e^{2s\omega}\) in a thin tube over the arc. In Fermi coordinates \((t,y)\) choose \(\omega=-k(t)y^2/2\) near the arc, cut off transversely, with \(k\ge0\) smooth, supported inside the arc and positive on a subinterval. The metric and its first derivatives on the circuit are unchanged. Thus the geodesic and period are preserved, while its curvature function changes by \(s k(t)\) by the surface conformal curvature formula. The linear transverse return \(M_s\) is the fundamental matrix of the normal Jacobi equation over the circuit, with a possible common sign for reversal of the normal frame. At \(s=0\), writing \(\Phi(t)\) for the fundamental matrix starting at \(I\),
\[
   M'_0=M_0 J H,\qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
   \qquad H=\int_0^\tau \Phi(t)^{\mathsf T}
                    \begin{pmatrix}k(t)&0\\0&0\end{pmatrix}\Phi(t)\,dt>0 .
\]
This follows by differentiating the first-order system for \((y,y')\) and using \(\Phi^{\mathsf T}J\Phi=J\). Strict definiteness follows since a nontrivial Jacobi solution cannot vanish on an open interval. If \(M_0^a=I\) for a positive integer \(a\), the derivative of \(M_s^a\) at zero is \(J\sum_{j=0}^{a-1}(M_0^j)^{\mathsf T}H M_0^j\ne0\). A single arbitrarily small \(s\) therefore makes \(M_s^a\ne I\) for every \(a\le1+T_0/\tau\).

Take a transverse section through the periodic vector. For the finitely many return maps at these iterates choose a common initial tangent outside every kernel of \(M_s^a-I\). Nearby section points in that direction are not fixed by any of these return maps, by their first derivatives. They have no other possible return times through \(T_0\), by compactness away from neighborhoods of the period multiples and uniqueness of the section crossing near each multiple. This proves density. By openness and harmonic approximation choose such a background with polynomial density \(r\) in any prescribed smooth neighborhood.

### 5.2. How many windows can be populated on this background?

For this fixed segment and every sufficiently large real \(\nu\), there is an even eigenvalue at distance at most \(C\nu/T_0\) from \(\nu^2\), with \(C\) independent of \(T_0\). We include a direct quasimode proof.

Use the immersed Fermi tube over \(0<t<T_0\), of small fixed width for this segment. Its metric is \(dy^2+a(t,y)^2dt^2\), with \(a(t,0)=1,\ a_y(t,0)=0,\ a_{yy}(t,0)=-\mathcal K(t)\) by the Jacobi equation, where \(\mathcal K\) is curvature along the segment. Let \(p''+\mathcal K p=0\), \(p(0)=1,\ p'(0)=\mathrm i\), and put \(c=p'/p,\ b=p^{-1/2}\) using a continuous branch. The Wronskian gives \(\Im c=|p|^{-2}>0\). For \(\psi=t+c(t)y^2/2\), with the bilinear metric extension,
\[
 |\nabla\psi|^2=1+(c'+c^2+\mathcal K)y^2+O_{T_0}(y^3)
               =1+O_{T_0}(y^3),\qquad 2b'+cb=0 .
\]
Choose a fixed nonzero \(\chi\in C_c^\infty(0,1)\) and a transverse cutoff \(\zeta\) supported in the tube, one near \(y=0\). Push the following function to the quotient by summing over the local preimages:
\[
        W_\chi=\nu^{1/4}\chi(t/T_0)b(t)\zeta(y)e^{\mathrm i\nu\psi(t,y)} .
\]
The pushforward is smooth by compact support. Its squared norm tends to a fixed volume-normalization factor times \(\sqrt{\pi} T_0\|\chi\|_2^2\), because \(|b|^2/\sqrt{\Im c}=1\). Interference terms are \(o(1)\). Distinct passages through a point of the central segment are transverse, by the no-return property and the opposite-velocity argument. There are finitely many crossings. Near one, the two normal distances form coordinates, giving a product Gaussian integral \(O_{T_0}(\nu^{-1/2})\) including the prefactors. Away from these neighborhoods the distinct passages have exponentially small overlap. These assertions also follow by taking finitely many injective subcharts of the tube and treating contributions from the same preimage together.

The positive Laplacian applied to this ansatz gives
\[
       (L_r-\nu^2)W_\chi
               =-2\mathrm i\nu T_0^{-1}W_{\chi'}
                                                   +O_{T_0}(\nu^{1/2})
                  \quad\text{in }L^2.
\]
Indeed the eikonal error costs \(O_{T_0}(\nu^2 |y|^3)\) on the Gaussian, and the transport error off the central curve costs \(O_{T_0}(\nu |y|)\) since \(2b'+cb=0\) there. The undifferentiated lower-order amplitude terms are bounded and transverse-cutoff derivatives are exponentially small. The ratio of the two leading norms tends to \(\|\chi'\|_2/\|\chi\|_2\). The spectral theorem proves the claimed distance bound with a universal \(C\) once \(\nu\) is large enough depending on this fixed background and segment.

Take \(T_0\) sufficiently large in terms of \(K\) before selecting the polynomial background. In \([N^2,2N^2]\) put \(m\ge2KN\) disjoint intervals of widths comparable to \(N/T_0\), each with an even eigenvalue in its middle half. For example use half-width \(4 C N/T_0\) and center spacing \(12 C N/T_0\), omitting the ends. This works for all large \(N\) by the preceding estimate with \(\nu\) the square root of the center. Choose \(m=2KN\) of them and one normalized real even eigenfunction \(\phi_j\) per interval.

### 5.3. Exciting a positive fraction without a gap estimate inside the intervals

Write \(A=|df|_{r g_0}^2\) as in NM. On this fixed background there is \(c_1>0\) such that every chosen high mode satisfies
\[
                    \langle\phi_j,(A/r)\phi_j\rangle_r\ge c_1.  \tag{R7}
\]
Indeed the zero set of \(A\) is finite. On the quotient take a smooth vector field \(X\) equal to an outward coordinate radial field near each zero, so \(\operatorname{sym}\nabla X\ge c_2 g\) on their small disjoint neighborhoods. For a normalized eigenfunction \(\phi\) at energy \(\mu\), testing against \(X\phi+(\operatorname{div}X)\phi/2\) and integrating by parts gives
\[
     \int (\operatorname{sym}\nabla X)(\nabla\phi,\nabla\phi)
                         =-\tfrac14\int \phi^2 L_r(\operatorname{div}X)=O(1).
\]
Since the total gradient energy is \(\mu\), a positive fraction of it lies outside those neighborhoods for large \(\mu\). Choose a nonnegative smooth cutoff \(\xi\le1\) equal to one there and vanishing near the zeros. The identity
\(\int\xi |d\phi|^2=\mu\int\xi\phi^2-\frac12\int\phi^2 L_r\xi\)
forces a positive fraction of the mass on the support of \(\xi\), proving (R7).

Use \(H_N=\sum_{j=1}^m \sigma_j\phi_j\), \(\sigma_j=\pm1\). Choose signs so that
\[
              |\langle\phi_j,(H_N/r)A\rangle_r|\ge c_1
\]
for at least half the indices. Indeed with independent symmetric signs, conditional on all others at least one sign of \(\sigma_j\) works by (R7). Taking expectations of the count suffices. Orthogonality gives \(\|H_N\|_2=\sqrt m=O_{T_0}(\sqrt N)\), and
\(\|H_N\|_\infty\le C\|H_N\|_{H^{5/4}}=O_{T_0}(N^{7/4})\)
by the two-dimensional Sobolev embedding and spectral support. All fixed derivative norms grow at most polynomially.

Put \(\varepsilon=e^{-N^{1/3}}\), \(r'=r+\varepsilon H_N\), \(L'=L_{r'}\), with first eigenfunction \(f'\) of matched sign. This is an arbitrarily small smooth even perturbation. For each successful \(j\) let \(\Pi'_j\) project for \(L'\) on the specified interval. The original \(\phi_j\) has distance to the complement of its interval in energy at least \(c N/T_0\). From
\((L'-\mu_j)\phi_j=-(\varepsilon H_N/r')\mu_j\phi_j\)
we get \(\|(I-\Pi'_j)\phi_j\|_{r'}\le C_{T_0}\varepsilon N\|H_N\|_\infty\). Even after multiplying by \(\|(H_N/r)A\|=O_{T_0}(\sqrt N)\) this is \(o(1)\). The measure change costs another \(o(1)\). Consequently
\[
                         \|\Pi'_j(H_N/r)A\|_{r'}\ge c_3>0.
\]

The analytic background estimate (NM3) and the separated semigroup integral of NM §2 give
\[
       \|\Pi'_j A\|_{r'}\le C e^{-cN}
                 + C\varepsilon\|H_N\|_\infty/N^2=o(\varepsilon).
\]
The first-eigenfunction perturbation obeys
\(\|f'-f\|_{H^2}=O_{T_0}(\varepsilon\sqrt N)\).
For this sharper dependence on the \(L^2\) norm of the perturbation, project the perturbed equation against \(f\). The eigenvalue change is bounded by \(C\varepsilon\|H_N\|_2\) since \(f'\) is uniformly bounded and \(\int r f f'\) stays away from zero. Apply the fixed reduced inverse of \(L_0-\lambda r\) to the difference equation, using \(\|H_N f'\|_2\le C\|H_N\|_2\), and control the parallel term by normalization. The uniform \(C^2\) bounds of \(f'\) follow from smooth convergence. Thus the difference of gradient squares in the old metric has \(H^1\) norm \(O_{T_0}(\varepsilon\sqrt N)\) and its high projection gains \(1/N\). Expanding the conformal multiplier as in NM now gives
\[
 \left\|\Pi'_j\big(|df'|_{r'g_0}^2-A+\varepsilon(H_N/r)A\big)\right\|
            \le C_{T_0}\varepsilon N^{-1/2}+\varepsilon^2 N^{O(1)}
            =o(\varepsilon).
\]
The product identity of NM then gives
\(\|\Pi'_j (f')^2\|\ge c_4\varepsilon N^{-2}>e^{-\sqrt N}\)
for all successful intervals and large \(N\), even after probability normalization. This proves density. The strict tests are open by choosing smaller subintervals off the spectrum retaining the tested projections. Intersect the unions over arbitrarily large \(N\) and over \(K\) with the residual choice for NR.

For the final product, each of at least \(KN\) first-factor intervals supplies a line of coefficient \(\ge c N^{-1}e^{-\sqrt N}\) by the surface upper count. Use those same labels in the scaled second factor. At least \((KN)^2\) distinct tensor sums then lie below \(T=5N^2\) with weights above \(e^{-T}\), since the observed letter \(f_{1,1}\otimes f_{2,1}\) already supplies the product of the coefficients. Thus \(N(T)/T\ge K^2/5\) along the successful sequence for each fixed \(K\). This proves (R6). \(\square\)

## 6. Scope

The unconditional sharp result on the product is (NR1). At order four the two-factor layout and the single-list spectral ordering have the concrete obstructions in §§2–3 on every target of NR. Proposition NR-C also excludes every linear-completion reordering in §4 for a simultaneous residual choice. It does not exclude a scheme in which many levels finish at a common short depth, different depths have overlapping measured subspaces, or there is no direct generator preserving the layers. An unrestricted \(r\)-coordinate order-four realization or an intrinsic exclusion of one on this product is still open.
