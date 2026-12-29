# Review of the separated sums, the all-list laws and a stronger six-observation bound

**Verdict.** [US](upper_spacing.md), [U](upper.md), and [U4](upper_four.md) pass this review with the revised path length and tensor hypothesis in UT. The four-dimensional argument here takes the surface construction [UW](upper_windows.md) as input. The arithmetic works for every fixed finite list with the ranks specified in the theorems. The source can be chosen before the list. The comparisons, their jump caps, the onset of the lower bounds and the sequences used for arbitrary irrational times need not be uniform over lists.

Sections 1–4 check these claims. Sections 5–9 strengthen the six-observation conclusion on a choice of the **same type of surface**, preserving all conclusions of U4. The extra spectral selection in §5 is important. With that selection, write \(\mathcal T\) for the finite list of positive times of rank \(r\). Write \(\ell(s)\) for the minimum number of listed steps in a nonempty sum of total time \(s\). Let \(z_*\in(0,1)\) be the unique solution of
\[
            10\sum_{s} z_*^{\ell(s)}=1,                           \tag{RU1}
\]
with distinct positive sums counted once. At the complete cutoff through 7, every comparison through six obeys at every center
\[
 \begin{split}
       |B_D(o)|&\ge 225\cdot 11^{D-4} \qquad(D\ge4),\\
       |B_D(o)|&\gtrsim_{\mathcal T} z_*^{-D}
                          \qquad(D\text{ sufficiently large}),\\
       \liminf_{D\to\infty}|B_D(o)|^{1/D}
                  &\ge z_*^{-1}
                   \ge \frac{1}{1-(10/11)^{1/r}} .               \tag{RU2}
 \end{split}
\]
Radii are integers in the union support graph. For a rationally independent list the last inequality between the two constants is an equality. These are lower bounds, without an assertion of attainability. They require no small-time observation, additional clock or bound on the sign of the microscopic spectra.

## 1. The separation estimate

In US, \(v\) is scaled by \(L^{-2}\) and the slab width is \(\epsilon=L^{-m}\). Thus the scaled average \(\int W_\epsilon\,d\nu_L\) majorizes the number of close, all-coordinate-different pairs divided by \(L^m\). Pairs differing in exactly \(s<m\) coordinates give an expected contribution \(O(L^{s-m}\log L)\) after this normalization. This is summable on dyadic scales and handles all coordinate coincidences, including any axes on which a polynomial perturbation preserves extra arithmetic structure.

The main small-scale count uses a cube of side \(L^{-2}\) in \(v\)-space. Each perturbed squared difference there comes from a bounded number of possible nonzero integer differences of squares before perturbation, by the fixed quadratic leading coefficient and bounded remainder. The divisor bound gives \(O_\xi(L^\xi)\) representations in all coordinates combined. Thus both ball and line-tube estimates (US3) hold with the displayed lattice correction. For the slab-pair kernel the two-minor substitution gives a determinant cost \(O(\eta^{-1})\), and differentiating solved coordinates costs \(O(\eta^{-2})\). The smooth cutoff therefore has the uniform Lipschitz bound \(O(\eta^{-3})\) needed in (US2).

For the discarded near-parallel part let \(s=|v|\) and \(t=\operatorname{dist}(w,\mathbb R v)\). The region \(t<L^{-2}\) costs at most \(C_\xi L^{2-m+2\xi}\), including the collinear atoms. For \(t\ge L^{-2}\), dyadic summation at fixed \(v\) gives \(C_\xi L^\xi s^{-1}\min(1,\eta/s)^{m-2}\). Its integral is \(O_\xi(L^{2\xi}\eta^{m-2})\). The small-\(s\) shells contribute the stronger power \(\eta^{m-1}\). In every mixed discrete-continuous term one can place the discrete measure on \(v\), whose nonzero norm is at least \(c/L\). The purely continuous term has no lattice correction. At \(m=3,\eta=L^{-1/10},\xi=1/100\) the three errors are \(O(L^{-7/10}), O(L^{-98/100}), O(L^{-8/100})\), all summable on dyadic integers. This explains the strict \(m\ge3\) assumption of this proof. Taking a separated subset and then an index stride of size \(\lfloor N'/R\rfloor\) gives the gap \(c'E/R\) uniformly up to \(R\le c E^{m/2}\). No scale event here involves a clock.

## 2. The source and tensor upper construction

The weighted circle in U has a uniform positive lower bound on the second nonconstant energy by the two vanishing point conditions and the weighted arc estimate. The even sign approximation is odd under the half translation, forcing the isolated low mode into that sector. The fixed large bias poses no problem for [JW §2](../equivalence_20261227b/five_joint_windows.md). The derivative used in U has only one fixed low input. At the chosen bias the finitely many Neumann gaps are positive, the large gaps grow linearly by the bounded conjugated potential, and the leading integral in (J7) is strictly positive. The random cosine amplitudes then give a summable upper probability \(Cj^2e^{-\log^2(2+j)}\). The availability of every sufficiently high even coefficient, rather than a preselected sequence, is what permits arbitrary subsequent choices of arithmetic scales.

In the torus quotient the vertical volume density is proportional to \(e^{2\sum l}\), giving the stated weighted horizontal generator. The vertical Fourier lower bound uses \(e^{-4h\sup l}\). The maximum band energy is at most \(2h\mu_1\le12\mu_1\). The paired half translations force exactly the all-or-none choice in each two-element group. Distinct Neumann sums follow away from countably many proper hyperplanes. The compressed block formula (U6) holds because a one-axis half translation fixes the square sector and negates the marked block vector. The tensor factorization follows from the actual horizontal product probability law on invariant functions. It is now an explicit hypothesis of the abstract UT.

The revised lengths \(l_I=C_0(\lceil R\rceil+\sum i_b)\) in UT give both \(l_I=O(1+\lambda_I)\) and \(l_I\gtrsim R+\sum i_b\). An upper linear counting estimate for a block only ensures the first bound with the former length \(C_0(1+\sum i_b)\). In dimension six the last group may have an index of size only \(\sqrt R\) at energy \(R\), so retaining the latter length would not justify an \(e^{-cR}\) bound at the final edge. The revised choice supplies that bound. The adjustable last-edge recurrence of [NM §5](../equivalence_20261227b/next_metric.md) then gives a common terminal factor while keeping all changed entries on isolated columns. Increasing the number of tensor factors costs \(p\) row coordinates, while every extra clock costs one shared depth. The upper proof can choose the factor polynomials, the path constants and the auxiliary low cutoff after fixing the list. The high tensor compression is local on the final cells because the nonidentity factors have range in the initial prefix there and are symmetric. A finite low complement from ambient inactive modes supplies the ordinary positive heat-kernel approximation. Those inactive modes need no measured high cross terms.

The simplex step in [FMU §1](../equivalence_20261227b/five_mixed_upper.md) covers rationally dependent extra times. Positivity of each normalized direction and rational invertibility give positive rational coefficients before clearing denominators. Commuting positive semidefinite auxiliary steps preserve the strict complementary norm bound under integer products. The generator choices used in this upper proof do not add measurements to the lower proof.

## 3. Interpolation and clock arithmetic

For U the nodes on the first four axes come from US at \(m=4\), with \(E=4^j\). For U4 the even-even quotient Weyl remainder gives (U43). Removing the constant strips before the stride costs \(O(E)\) nodes from \(N\asymp E^2\). For a selected node and an index stride \(m_0=\lfloor N/k\rfloor\), every other selected node on either side consumes \(m_0\) neighboring original indices on that side. Hence the count in the interval of radius \(uE\) is \(O(k(u+E^{-1/2}))\) with no additive term independent of \(k\). The lower gap \(e^{-C\log^2 E}\) follows from (UW1) and the single full-measure choice of relative scale. Both factors have \(O(E)\) energies through \(O(E)\), so the \(O(E^4)\) exceptional intervals at each dyadic stage have summable total length for the chosen exponent. Integrating the neighbor count against \(du/u\) down to the guaranteed gap proves (U44), since \(E^{-1/2}\log^2E\) is bounded.

For \(k\) samples with separations \(\gtrsim T/k\), the normalized determinant recursion [JI §1](../equivalence_20261227b/five_joint_filters.md) gives a deleted-minor ratio at most \(e^{C TE}\) without imposing \(TE=k\). Interlacing changes one list by total distance at most its range. Restoring the two Vandermonde products costs at most
\[
        e^{Ck}(k/(TE))^{k-1}
            \frac{(k-1)!}{(j-1)!(k-j)!}
                   \le e^{C'k}\quad (TE\ge c_0 k).
\]
Here the energy contribution is \(E^{1-k}e^{Ck}\) by (U44), and the same bound follows on separated nodes by the factorials on both sides of a node. This proves the asserted inverse bound including when \(TE\gg k\). In the multiscale use, \(k=R=TE\). Taking half the coefficient moments to vanish controls lower scales by Taylor's remainder with factorial denominator and upper scales by direct exponential suppression. The scale ratio can be fixed large after the uniform single-block constant is known. All \(O(\log R)\) blocks together retain the exponential lower singular bound, since the number of entries is polynomial and the off-diagonal exponent is strictly larger. Multiplication by the selected square coefficients loses \(e^{O(\log^2 R)}\) in the inverse, and the passage to coefficient one-norm costs only a polynomial factor.

The separate clock regimes are as follows.

* For \(r\ge3\), any three rationally independent members supply \(\delta(H)\) in [ML](../equivalence_20261227b/lead_lists.md). If \(H\delta(H)\) were bounded, successive simultaneous best approximants would have successive triples of integer determinant \(O(1/q_j)\). The strictly improving error makes consecutive vectors independent, so the eventually vanishing determinants would put the limiting direction in a rational plane. The Fourier averaging in ML3 uses the resulting separated residues only at \(0,\ldots,H\), with negative frequencies handled by conjugation. Its two squared Dirichlet averages give a convergent product of inverse-square tails. In (U9), \(\sqrt R\asymp H/w^2,\ T_E\delta(H)\gtrsim w^2,\ E/H\lesssim 1/w\). Thus the mesh is \(o(1/E)\) on the whole range. Its ratio of endpoint energies is \(w^{3/4}\), giving \(\gtrsim\log w\) scales in any fixed sufficiently sparse geometric progression. No lower power-law growth of \(w\) is needed.
* Under the stronger mesh \(O(T^{-1-\gamma})\), the relative error compared with \(T_E/R\) is \(O(RT_E^{-2-\gamma})=o(1)\) exactly in the stated strict range of exponents. The almost-everywhere result in [VT §2](../equivalence_20261227b/mixed_volume_transfer.md) gives \(O(T^{1-r+\epsilon})\) for every sufficiently large \(T\), which permits \(0<\gamma<r-2\) by choosing \(\epsilon\) small. The covering hypothesis cannot hold for rank at most two, since there are then \(O(T^2)\) sums up to \(2T\).
* At rank two use **reduced** approximants \(p/q\), for example continued-fraction convergents. If \(0<|b|\le q/4\), then \(\|b t_1/t_0\|_{\mathbb T}\ge 1/q-|b|/q^2\ge3/(4q)\). Differences with \(b=0\) have at least the first-step separation. The coefficient rectangles yield \(\gtrsim T^2\) sums with \(T\asymp q\). The fixed positive fraction of \(R\asymp TE\) used for \(k\) changes only the constants, including in \(T/k\). Badly approximable ratios supply this estimate on every dyadic \(q\), so the radii have bounded successive ratios.
* At rank one, \(k\asymp E^2,\ T\asymp k,\ R\asymp TE\asymp E^3\). The sample separation can be the given step itself, and the preceding minor bound costs \(e^{O(R)}\). This gives input power \(2/3\) and graph power \(5/3\) along radii of bounded ratio. It uses actual multiples of one listed time.

The upper stable dimension \(O(R\log R)\) follows by the dyadic Taylor approximation with accuracy \(e^{-D}\) at \(D\) a large constant times the inverse-cost parameter. The two smaller upper exponents from [ER](../equivalence_20261227b/mixed_endpoint_rank.md) are \(2/3,1\) for the prescribed input families with quadratic spectral counting. They do not bound arbitrary fifth operations on the atomic system.

## 4. The graph lower bounds

Propagation of the genuine pairs supplies bounded representatives with cost \(e^{O(R)}\) for every unit input. The exponential stationary tail makes truncation to \(D=\lceil A R\rceil\) accurate in operator norm. In U an output in a single high line of the third group tensored with the low input cut is a scaled nearly isometric test. In U4 the second factor is cut at energy \(R^2\), and the first factor's five outputs are stacked. The positive-in-each-factor condition on \(z_0\) permits (UW2) on each first-factor slice. At the first stage \(B\ge R^{C_r}\) we have \(\log B=O_r(\log R)\), so \(e^{-cD}\) and the discarded \(e^{-R^2+O(R)}\) are both negligible relative to \(a_B B^{-2}\). The support gaps of order \(B^{3/2}\) exceed the whole shift interval of width \(R^2\).

With \(J=\binom{D+r}{r}\), the translated five-output columns lie in five copies of the site image, so the contradiction assumes \(5|B_{2D}(o)|<J\ell\). A nonzero vector exponential polynomial has at most \(J-1\) common zeros. On the ordered nonzero samples a Gaussian linear functional has at most \(J-1\) sign changes almost surely, yielding total angular variation at most \(\pi(J-1)\). The component directions are common to all five outputs. The choice \(3 C_r/64>r+1\) gives \(J/B^{1/16}=o(B^{-1/64})\), sufficient for the condition number in (U47). Telescoping uses the upper norm of the whole window because every terminal spectral subset is a contraction on that output. These steps do not require joint commutation on hidden atomic directions.

For \(V_5\), the second factor's \(q\) translates are independent by positive square coefficients at infinitely many distinct energies. Choosing any fixed \(q\), then all sufficiently large \(D\), gives the lower count in U4 §4. Its dependence on \(q\) poses no issue in excluding an \(O(D^r)\) bound. Both band sizes and density counts in U4 follow from the strict cluster gaps, the even-even Weyl law and the \(O(X)\) dimension of the extra spectral strips.

The six-observation proof already in U4 is valid under its stated UW hypotheses. In particular (U49) uses a single fixed linear combination with a nondegenerate local maximum. The source estimates for the amplitude extend by linearity, with a fixed finite number of terms, and the constant component of the input has no high output. If a heat vector is constant on the resulting basin, its difference from that constant has all powers of the local Laplacian zero there. Positive-time analyticity and spectral separation give vanishing of every eigencomponent on the basin, hence everywhere by unique continuation. The row recurrence in both variables uses the adjoint of the propagated identity, which is available at order six since the input even-even space is reached by pairs and preserved by the measured even letters.

## 5. An extra choice in UW with no short spectral relations

For the stronger conclusions (RU2) choose the density in UW so that no nonzero integer relation involving at most four distinct positive even eigenvalues holds. This condition is needed only on one surface, before using it twice and choosing the relative scaling. The proof is a bounded-order variation argument. It accommodates the fixed power ratio \(B_{\rm next}=B^K\) in UW.

**Finite derivative lemma.** At any smooth positive even density \(\rho\) with \(m\) specified distinct simple positive even eigenvalues \(\lambda_i\), let \(F(\rho)=\sum_{i=1}^m c_i\lambda_i\) with a nonzero real coefficient vector. Some derivative of order \(1\le j\le m\) in a single even polynomial direction is nonzero.

Normalize the real eigenfunctions by \(\int\phi_i^2\rho\,d\sigma=1\), where \(\sigma\) is round probability measure in this paragraph. Locally the eigenpairs are analytic as functions of the density in even \(L^2\), with eigenfunctions in \(H^2\). Indeed \(H^2\subset L^\infty\) in dimension two, so the equation \(L_0\phi=\lambda\rho\phi\) and normalization are analytic maps into \(L^2\times\mathbb R\). Their linearization in \((\phi,\lambda)\) is invertible at a simple line by the Fredholm alternative, the scalar variation of the eigenvalue absorbing the one solvability condition. This local use of the implicit function theorem does not require every \(L^2\)-nearby density to define a positive metric.

Suppose the derivatives in question vanish. Polarization and density give all mixed derivatives through order \(m\) equal to zero at the given density. Define
\[
 S_l=\sum_i c_i\lambda_i^l\phi_i^2,\qquad
 G_l=\sum_i c_i\lambda_i^l|\nabla_0\phi_i|^2.
\]
The variation \(DF[h]=-\int h S_1\,d\sigma\) implies \(S_1\) and all its mixed derivatives through order \(m-1\) vanish there. Suppose \(S_l\) vanishes with derivatives through order \(m-l\), with \(l<m\). The exact product identity is
\[
                      L_0 S_l=2\rho S_{l+1}-2G_l .
\]
Differentiate in \(k\le m-l-1\) fixed smooth even directions and one further varying even \(L^2\) direction \(h\). The left side is zero. The right side is twice \(h\,D^k S_{l+1}\) in the specified directions, plus a compact linear operator in \(h\) taking values in \(L^2\). In all the other terms \(h\) enters through a scalar eigenvalue derivative or a bounded map into \(H^2\) followed by at most one spatial derivative. Compactness into \(W^{1,4}\) in dimension two, or smoothness of the other fixed factors, gives the required compactness. Multiplication by a nonzero smooth even function on even \(L^2\) cannot be compact, by normalized indicators of disjoint antipodally symmetric subsets where its modulus is bounded below. Thus \(D^k S_{l+1}=0\). This proves the induction.

Integrating \(S_l=0\) against \(\rho\) for \(1\le l\le m\) gives \(\sum_i c_i\lambda_i^l=0\). The positive distinct eigenvalues give an invertible Vandermonde system, a contradiction. The lemma also holds with a fixed countable dense set of polynomial directions rescaled to have sup norm at most one, by continuity and homogeneity of the derivatives.

**Stage selection.** Use the constants of [UW §§1–2](upper_windows.md) and put \(A=2(C_*+100)\), so \(4A<8K^2\). Enumerate all tasks consisting of at most four distinct positive even indices, nonzero integer coefficients, and one of the countably many polynomial directions \(h\) above, revisiting each task infinitely often. At the end of a stage \(B\), after the two choices (UW4), allow one further perturbation
\[
                      u h,\qquad |u|\le e^{-A\log^2 B}.
\]
Skip the task if the degree exceeds \(B\) or its tested lines have not yet entered the controlled simple prefix. Otherwise choose \(u\) maximizing the absolute value of the tested relation on this interval. A fixed task is eventually eligible at every occurrence.

This addition has logarithmic norm bounded by \(C(B+1)e^{\log^2(2+B)-A\log^2 B}\), hence summable, and preserves the polynomial degree bound on the next background. The variation of each controlled eigenvalue is \(O(B^2 e^{-A\log^2B})\), and the coefficient variation on the smaller prefix is \(O(B^2 e^{(42-A)\log^2B})\) by the same reduced-inverse estimate as in UW. Both are negligible relative to the respective retained bounds. The extra perturbation is \(O_N(a_B B^{-N})\) in sup norm for every fixed \(N\). Subsequent changes beyond the end of this modified stage remain at most \(e^{-8K^2\log^2 B}\) in sup norm by the geometric stage rule. The proof of (UW6)–(UW10), and the coefficient and window assertions, therefore hold with the same scales, allowing a fixed change of constants.

If a tested relation vanished at the limit, the finite derivative lemma would give a direction in the list and order \(j\le4\) with derivative bounded away from zero in a neighborhood of the limit. At every sufficiently late stage assigned to this relation and direction this holds on the entire test interval. The \(j\)-th finite difference at \(j+1\) equally spaced points in the interval shows that the chosen maximum is at least \(c e^{-jA\log^2 B}\). Future changes cost only \(O(e^{-8K^2\log^2 B})\) for those fixed eigenvalues by min–max. This contradicts vanishing at the limit. The construction completes the additional simultaneous choice.

## 6. Simultaneous heat-product relations on the sphere

On the selected even sphere let \(\mathcal E\) be the even \(L^2\) space, \(\mathcal A=\bigcup_{t>0}\operatorname{ran}e^{-tL}\) there, and \(W=\operatorname{span}\{1,g_1,\ldots,g_5\}\) for the first positive even cluster in UW. Choose an even eigenbasis \(\phi_j\) beginning with \(1,g_1,\ldots,g_5\), with eigenvalues \(\lambda_j\) and \(\lambda_0=0\). The following two statements hold also on the scaled copy.

* If \(u_1,\ldots,u_5\in\mathcal A\) and \(\sum_{i=1}^5 g_i u_i\in\mathcal A\), then \(u_i\in W\) for every \(i\) and the sum belongs to \(W\).
* The fifteen products \(g_i g_j,\ 1\le i\le j\le5\), are independent modulo \(W\).

First we show the pointwise identity
\[
                   \sum_i\langle dg_i,du_i\rangle_{\rho g_0}=0.   \tag{RU3}
\]
Subtract constants from the \(u_i\), which only changes the sum of products by a finite spectral vector. Cut the resulting \(u_i\) at \(B^\delta\) as in UW and write \(v_i\) for the cut vectors. Their \(C^2\) errors are \(O(e^{-cB^\delta})\). For each narrow cutoff \(G_{j,\nu}\), the last packet formula in UW §4, summed before taking norms, gives
\[
 G_{j,\nu} L\Big(\sum_i g_i v_i\Big)
 =-2a_B\cos(\xi_{j,\nu}y_\nu)\,
       \chi_\nu\sum_i\langle dg_i,dv_i\rangle_{\rho_0g_0}
       +o(a_B)
\]
in \(L^2\). This uses that the error estimates of UW are uniform on bounded inputs, and only five terms are added. The left side is \(o(a_B)\) by the heat hypothesis and the cut errors. If (RU3) failed, the covering and convergence of \(\rho_0,v_i\) would give a fixed patch with amplitude bounded away from zero in \(L^2\). Integration by parts against twice the phase gives half its squared norm up to \(o(1)\) after multiplication by the cosine. This contradicts the packet formula.

By the product rule, (RU3) gives
\[
             L\Big(\sum_i g_i u_i\Big)=\sum_i g_i(L+\lambda_i)u_i .
\]
Applying \(L\) to a heat vector leaves it a heat vector at a smaller positive time. Thus (RU3) can be applied successively with \(u_i\) replaced by \((L+\lambda_i)^k u_i\), for every integer \(k\ge0\). Writing \(d_{ij}=\langle\phi_j,u_i\rangle\) gives
\[
     \sum_{i=1}^5\sum_{j\ge1}
      (\lambda_i+\lambda_j)^k d_{ij}\langle dg_i,d\phi_j\rangle=0
                                 \quad(k\ge0).                  \tag{RU4}
\]
The coefficients have exponential spectral decay and the gradients grow at most polynomially by elliptic estimates. The series with \((\lambda_i+\lambda_j)^k\) replaced by \(e^{-s(\lambda_i+\lambda_j)}\) is analytic for \(\operatorname{Re}s>-c\) for some \(c>0\), in the uniform function norm. All its derivatives at zero vanish. Separating successive exponentials at \(s\to+\infty\) gives the identity for each distinct sum separately.

No function \(\langle dg_i,d\phi_j\rangle\) with \(j\ge1\) can vanish identically. Otherwise \(g_i\phi_j\) would be a nonzero even eigenfunction with eigenvalue \(\lambda_i+\lambda_j\), excluded by §5. The product is nonzero by the open-set unique continuation of the two eigenfunctions. The only coincidences of positive pair sums are the transpositions by §5. Hence (RU4) gives \(d_{ij}=0\) for \(j>5\), \(d_{ii}=0\), and \(d_{ij}+d_{ji}=0\) for \(1\le i<j\le5\). This proves the first claim because the antisymmetric quadratic terms cancel. Applying the same result to a symmetric matrix of coefficients in a linear combination of the fifteen products proves the second claim.

Write \(Q_0=\Pi_{W^\perp}\) on the sphere, \(A=e^{-tL}\), and put \(T_0=A,\ T_i=M_{g_i}A\) for \(1\le i\le5\). We have in particular
\[
              \sum_{i=0}^5 T_i v_i\in W
                      \quad\Longrightarrow\quad v_i\in W
                                        \quad(0\le i\le5).        \tag{RU5}
\]
The first claim handles the five product terms after moving \(T_0v_0\) to the right, and the sum of the products is itself in \(W\). For \(i=0\) use \(A^{-1}(W)=W\) in the sense of inverse images.

## 7. Eleven one-step moves and the initial count

Take the even-even space \(\mathcal E\otimes\mathcal E\) of U4. Write \(Q=Q_0\otimes Q_0\), using the corresponding projections on the two factors. Let \(S_t=A_1(t)\otimes A_2(t)\) be the product heat. Write \(b=1,\ldots,10\) for the ten single-factor even letters, five on each side, and \(M_b\) for their multiplication. Use \(M_0=I\). These are all actual letters through energy 7. Products of a nonconstant letter from each side are not needed as single moves.

Let \(J\) be the isometry from this even-even space to the comparison obtained by the propagated pair Gram identity. At six observations, each listed step satisfies
\[
           P_t M_{\widetilde b}J=J S_t M_b,\qquad
                      J^* M_{\widetilde b}P_t=M_b S_t J^*,
\]
where \(\widetilde b\) is the atomic letter. Indeed one more propagated multiplication of a pair is a triple. The Gram isometry on triples extends the pair isometry and the smooth result on this subspace remains even-even. Adjunction gives the second equality, with the same statement for the unit. Therefore the span \(\mathscr R_D\) of the rows \(J^*e_x\) for \(x\in B_D(o)\) satisfies
\[
            M_b S_t\mathscr R_D\subset\mathscr R_{D+1}
                              \qquad (0\le b\le10).              \tag{RU6}
\]
If a ball is infinite the corresponding lower count is automatic. All finite arguments below can be read at a prescribed outer radius with its ball finite.

We need the following projection property, stronger than a dimension inequality. Write \(\mathcal A_{12}=\bigcup_{s>0}\operatorname{ran} S_s\). For any \(t>0\),
\[
          Q\sum_{b=1}^{10} M_b S_t x_b\in\mathcal A_{12}
                    \quad\Longrightarrow\quad Q x_b=0
                                        \quad(1\le b\le10).      \tag{RU7}
\]
Take the partial inner product against a second-factor eigenvector outside \(W\). The five terms marked on the second factor contribute first-factor heat vectors. For the first-factor marks the same nonzero second heat scalar multiplies their sum of products. The missing first-factor \(W\) components are heat vectors as well. Section 6 forces each such first-factor input slice to belong to \(W\). Varying that second-factor eigenvector gives \(Qx_b=0\) for the first five letters. Reversing the factors proves the other five cases.

In \(\mathscr R_D\) choose a complement \(V_D\) to the kernel of \(Q\) there. If \(Q\sum_{b=0}^{10} M_b S_t x_b=0\) with \(x_b\in V_D\), the unit term is a heat vector. By (RU7) each of the ten other inputs vanishes. The unit input vanishes by injectivity and commutation of \(S_t\) with \(Q\). Thus for \(d_D=\dim Q\mathscr R_D\) one has
\[
                            d_{D+1}\ge 11d_D .                   \tag{RU8}
\]
No assertion that an individual marked move descends to the quotient is required.

## 8. A uniform start after four steps

Here is a dimension count which works even if every initial component lies in the low spectral spaces. In one factor let \(Z\) be any auxiliary Hilbert space and \(V\subset\mathcal E\otimes Z\) finite dimensional. Set
\[
        P=Q_0\otimes I_Z,\qquad
        \mathcal T(V)=\sum_{i=0}^5(T_i\otimes I_Z)V .
\]
Let \(p=\dim PV\), \(c=\dim(V\cap(\mathbb R1\otimes Z))\) and \(h=\dim V-p-c\). Then
\[
             \dim P\mathcal T(V)\ge 6p+3h,\qquad
             \dim P\mathcal T^2(V)\ge15\dim V.                  \tag{RU9}
\]
For the first term take a complement to the low part \(V_0=V\cap(W\otimes Z)\) inside \(V\). Slicing (RU5) in the auxiliary variable proves that the six projected images of this complement are independent, also modulo the projected images of \(V_0\). A relation with low images would put every input of that relation in \(W\otimes Z\).

Let \(G=\operatorname{span}\{g_1,\ldots,g_5\}\). The \(G\otimes Z\) projection of \((A\otimes I)V_0\) has dimension \(h\), since the heat preserves \(W,G\) and is invertible on these finite-dimensional factors. Call that projection \(H_0\). On the low inputs the five marked projected maps together realize the symmetric products of \(G\) with \(H_0\). More precisely they factor through the orthogonal symmetrizer on the first two copies of \(G\) in \(G\otimes G\otimes Z\). Its image then embeds by the multiplication map \(g_i\odot g_j\mapsto Q_0(g_i g_j)\) on symmetric tensors, tensored with the auxiliary identity, which is injective by §6. The compression of the symmetrizer to \(G\otimes H_0\) has trace \(3h\). Indeed the identity contributes \(5h/2\) and the swap contributes \(h/2\), since for each unit \(w\) in an orthonormal basis of \(H_0\),
\[
        \sum_{i=1}^5\langle g_i\otimes w,\,
                      \operatorname{swap}_{12}(g_i\otimes w)\rangle=1.
\]
All eigenvalues of the compression lie in \([0,1]\), giving rank at least \(3h\). This proves the first inequality. Also the low part of \(\mathcal T(V)\) contains \(W\otimes Z_c\), where \(1\otimes Z_c\) is the original constant-factor subspace in \(V\). At the second step the new \(h\) is thus at least \(5c\). We obtain \(6(6p+3h)+15c\ge15(p+h+c)\).

Apply two first-factor moves from (RU6) to the nonzero row \(J^*e_o\), then two second-factor moves. The row is nonzero by its unit coefficient. The unmarked other-factor heat is common within each set of moves and injective. In the second pair of moves the first-factor projection commutes with the first-factor heat and the second-factor multipliers. Applying (RU9) first with the second factor auxiliary and then with the first gives \(d_4\ge15^2=225\). Equation (RU8) proves the first line of (RU2).

## 9. Counting independent time sums

Choose \(V_4\) as above, of dimension at least 225, and a fixed listed time \(t_0\). Consider words with \(k\ge1\) marks
\[
   M_{b_1} S_{s_1} M_{b_2} S_{s_2}\cdots
             M_{b_{k-1}} S_{s_{k-1}} M_{b_k} S_{t_0} v,         \tag{RU10}
\]
where \(v\) ranges over a basis of \(V_4\), all \(b_j\in\{1,\ldots,10\}\), and each \(s_j\) is a positive sum as in (RU1). The same value may occur in different positions. Give a word the integer cost \(N=1+\sum_{j=1}^{k-1}\ell(s_j)\). At any **fixed cost** \(N\), allowing all possible \(k\), the projection by \(Q\) of a linear combination of these words can be a heat vector only if every coefficient is zero.

For \(N=1\) only \(k=1\) occurs, so this is (RU7) and injectivity of \(Q\) on \(V_4\). At cost \(N>1\) every word has a first nonterminal gap. Group terms by the first letter and then by the first total time. Write \(w_{b,s}\) for the corresponding combinations of the shorter words, all of the same cost \(N-\ell(s)\) within that group. Remove a common positive heat time \(t\) from the initial smooth heats, using the smallest \(s\) present. By (RU7) and commutation with \(Q\),
\[
                         \sum_s S_s Qw_{b,s}=0
                                        \qquad\text{for each }b .
\]
For each \(b\), cancel the smallest remaining heat by injectivity. Its projected coefficient is then a sum of vectors propagated by strictly positive time differences, hence belongs to \(\mathcal A_{12}\), including the case of an empty sum. By the induction hypothesis every coefficient at that time is zero. Repetition proves the claim. The differences are used only on smooth vectors to infer heat membership. They are not requested as microscopic steps.

Each word of cost \(N\) belongs to \(\mathscr R_{N+4}\) by (RU6) and the unit moves. No homomorphism of the microscopic transitions for coincident time sums is used. Choose one shortest representation of each time on the smooth side. Put \(F(z)=\sum_s z^{\ell(s)}\). At each cost the number of distinct sums is polynomially bounded by counting nonnegative coefficient tuples of the fixed finite list. Thus \(F\) is analytic on the open unit disk. It increases strictly from zero to infinity on the real radius, and has a positive linear coefficient. This proves existence and uniqueness in (RU1).

Counting all such formal words over \(k\ge1\), per fixed basis vector, gives generating function
\[
                   \sum_{k\ge1} 10^k z F(z)^{k-1}
                         =\frac{10z}{1-10 F(z)}.
\]
The smallest-modulus singularity is the simple pole \(z_*\). Equality in the triangle inequality at another point of that modulus would require every term of \(F\) to be nonnegative real, impossible by the linear term. Subtracting the pole leaves an analytic function in a strictly larger disk, by isolation of zeros. The coefficient at \(N\) is therefore asymptotic to \(z_*^{-N}/F'(z_*)\). The fixed-cost induction counts all these projected words simultaneously. In particular
\[
                \liminf_{D\to\infty} z_*^D |B_D(o)|
                                  \ge 225 z_*^4/F'(z_*)>0 .
\]
This proves the second bound of (RU2).

Finally take a rationally independent sublist of length \(r\). Every nonzero nonnegative \(r\)-tuple defines a distinct total time. Its shortest length in the full list is at most the tuple sum. Hence \(F(z)\ge(1-z)^{-r}-1\) for \(0<z<1\), with equality for an independent list. Substitution gives the last bound of (RU2). This proof works simultaneously for every finite positive list on the once-selected metric. \(\square\)
