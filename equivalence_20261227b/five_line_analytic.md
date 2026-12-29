# An analytic closed four-manifold where five insertions exclude every line

The generic mechanism of [FW](five_lower_windows.md) uses products whose spectral coefficients violate prescribed superpolynomial tails. On an analytic source one must allow genuinely exponential decay in frequency. Here the obstruction comes from the **relative** ranks of many small arrays of spectral coefficients. The metric and its observed band are independent of the positive heat step.

## 1. A line test using selected eigenlines

Let \(K=e^{-\tau\Delta}\) on a closed smooth connected manifold with probability volume and a specified finite eigenband \(V\) including the unit. Define the pair space
\[
       \mathcal H=\overline{\operatorname{span}}
       \{K^j(uv):j\ge1,\ u,v\in V\}.
\]
Allow complex combinations of real probes throughout this note. Each pair product belongs to \(\mathcal H\), since its spectral projections on positive multipliers are recovered from the positive powers by compactness and spectral calculus. Write \(A_f=\Pi_{\mathcal H} M_f|_{\mathcal H}\).

A reversible countable comparison has strictly positive probability masses, the same band action with bounded probes, and a gap below 1 on the perpendicular to constants. It matches through five insertions at all positive integer waits. Grouping the two outer pairs and using the invertibility of \(K|_V\) gives an isometry \(U\) of \(\mathcal H\) into the chain space, with
\[
       UK=PU,\qquad U K^j(uv)=P^j((Uu)(Uv))\quad(j\ge1),
       \qquad U^*M_{Uf}U=A_f\quad(f\in V).                       \tag{A1}
\]
These identities follow from four-letter Gram matrices and the five-letter pairing, as in [F5](five_lower.md). Conjugations in the inner product are legitimate since one has all real multilinear tensors and complexifies both sides. There is no need for cyclicity of a square in the full smooth space.

Suppose the sites lie on a separated line, with positive separation \(a\) and jumps bounded by \(J>0\). For the interval \(B_R\) of radius \(RJ\) around a fixed site, put \(\Pi_R=\mathbf1_{B_R}\). There are \(O(R)\) sites inside, and the interaction with the exterior has rank at most \(r=2(1+\lfloor J/a\rfloor)\) by the two boundary strips. The stationary mass outside is \(O(e^{-cR})\) for some \(c>0\) by (5) of F5, using the lazy step.

For each fixed \(v\in\mathcal H\) of finite spectral support one has
\[
                       \|(1-\Pi_R)Uv\|_2\le C_v e^{-c_v R}.     \tag{A2}
\]
Indeed each finite eigenspace component is a finite sum of projections of pair products at that multiplier. For a fixed isolated positive multiplier \(b\) use
\[
       F_m(t)=\frac{t}{b}\left(1-\frac{(t-b)^2}{4}\right)^m .
\]
Then \(F_m(K)\) approximates the desired spectral projection exponentially in \(m\), and the zero constant term and (A1) identify the result with \(F_m(P)\) applied to a bounded pair product. Its supremum norm is \(O_b(2^m)\). Taking \(m\) a sufficiently small fixed positive multiple of \(R\), rounded down, proves (A2). The constants need not be uniform in the eigenline.

For a fixed probe \(f\) and \(l=r+1\) fixed such inputs \(v_1,\ldots,v_l\), put
\[
   y_i=A_f v_i,\qquad y_{i,R}=U^*\Pi_R M_{Uf}Uv_i .
\]
The error is \(O(e^{-c'R})\) in each \(L^2\) norm. Except for \(O(R)\) exceptional multipliers \(t>0\), the columns
\[
        (\langle\phi,y_{i,R}\rangle)_{1\le i\le l}
            \quad(K\phi=t\phi,\ \phi\in\mathcal H)
\]
are in the range of a common complex \(l\times r\) polynomial matrix \(H_R(t)\) of degree \(O(R)\). This is the Schur identity (4) of F5. To recall it, set \(A=\Pi_R P\Pi_R\) on the interior. For \(P U\phi=tU\phi\) one has \((tI-A)\Pi_R U\phi=\Pi_R P(1-\Pi_R)U\phi\). Factor the right side through a fixed \(r\)-dimensional space and multiply by the adjugate. The roots of the determinant are the exceptions, and the scalar denominator can be absorbed into the column coordinates. Pairing with each of the \(l\) fixed truncated inputs gives the assertion, with conjugation of coefficients if needed.

### Linear count of bad intervals

Let \(q=\deg H_R\). Take a maximal independent list of columns over the rational function field and write their exterior product
\[
                   W(t)=\sum_{j=0}^{lq} w_j t^j.
\]
If its generic rank is zero there is nothing to prove. The upper envelope of the affine functions \(\log\|w_j\|+j x\), ignoring zero coefficients and writing \(x=\log t\), has at most \(lq\) breakpoints. Indeed the dominant degree increases at every switch. On any interval at distance greater than \(D>0\) from the breakpoints, the same degree dominates and the norm of each competing monomial divided by the dominant one is at most \(e^{-D|j-j_*|}\). This follows by comparing the two affine functions at \(x+D\) or \(x-D\), still in the interval of dominance. Thus the sum of all these ratios is at most \(2/(e^D-1)\), independent of degree.

For \(D\) sufficiently large the wedge is nonzero there, and the range of the matrix varies by \(O(e^{-D})\) in projection norm. Indeed all its normalized wedges are within \(O(e^{-D})\) of the same unit coefficient wedge. Choose a unit vector perpendicular to the column space at one point, and contract the normalized wedges with that vector. The norm of the contraction with a unit simple wedge is the length of the projection onto its plane. Thus one unit vector has projection \(O(e^{-D})\) onto every column space in the interval. This proof uses the Hermitian exterior norm for complex columns. Among disjoint log-multiplier intervals separated by more than \(2D\), at most \(lq\) are lost to the breakpoints and at most \(O(R)\) to the exceptional values.

**Test LA.** Consequently the line is impossible if, for arbitrarily large fixed \(l\), there are fixed \(f,v_1,\ldots,v_l\) as above and arbitrarily large \(N\) admitting the following arrays. Use more than linearly many groups in \(N\), meaning the group count divided by \(N\) tends to infinity along the sequence. Each group consists of \(l\) normalized eigenfunctions \(\phi_j\in\mathcal H\). The log-multiplier intervals spanned by the different groups have mutual distances tending to infinity. Within each group the matrix \((\langle\phi_j,A_f v_i\rangle)_{i,j}\) has least singular value at least \(c_l e^{-C_lN}\) and condition number at most \(K_l<\infty\), with constants independent of group and \(N\).

Indeed take \(l>r\) and \(R=\lceil C N\rceil\) with \(C\) large enough that the truncation errors are little-oh of the smallest allowed singular value. The truncated matrices have bounded condition numbers as well. Fix \(D\) large depending only on \(l,K_l\). Some group avoids all losses. On that group the common perpendicular vector above gives a least singular value at most \(O(e^{-D})\) times the Frobenius norm, contradicting the condition number bound. This proves the test. The comparison is with the actual norm on the selected columns. Using only a global upper bound on \(\|A_f\|\) would lose the relative estimate needed here.

## 2. Prescribing an analytic product in a flat angular sector

Use coordinates \(x,y,\theta,\psi\) modulo \(2\pi\) on the four-torus. Write \(D=\partial_x^2+\sqrt2\,\partial_y^2\) and \(\nabla_D F\cdot\nabla u=F_xu_x+\sqrt2 F_yu_y\). Start with a real analytic \(F>0\) on the base \((x,y)\), even separately in both coordinates and sufficiently close to 1, as specified in Section 3. Solve
\[
        -4D u-2 F^{-1}\nabla_D F\cdot\nabla u
                         -F^{-1}(D F) u =\mu u .              \tag{A3}
\]
There is a periodic positive analytic solution \(u\) close to 1, even in each coordinate, with \(\mu\) close to zero. Here is a direct existence argument. Fix a small \(\delta>0\) and use the Fourier norms
\[
           \|v\|_j=\sum_{k\in\mathbb Z^2}
                    e^{\delta |k|_1}(1+|k|_1)^j|\widehat v(k)|
                     \qquad(j=0,1,2).
\]
These are Banach algebra norms, and differentiation maps the next higher space boundedly to the preceding one. In the real even subspaces impose mean one on \(u\). As a map from \(u-1\) of zero mean in norm 2 and \(\mu\in\mathbb R\) to norm 0, the equation with right side subtracted has derivative \((v,h)\mapsto-4Dv-h\) at \(F=u=1,\mu=0\). Fourier division gives a bounded inverse. Inversion of \(F\) is analytic near 1 by the geometric series. Thus the implicit function theorem applies for \(F\) close to 1 in norm 2. The norms give analytic continuation to a smaller complex strip. Rescale \(u\) by a constant so that its base mean square is 1, which preserves (A3).

Set \(C=1/10,\ Q=Du/u\) and \(G=C-Q>0\). Take the perturbation small enough that \(\|Q\|_\infty,|\mu|<1/100\) and \(\|u-1\|_\infty<1/10\). Prescribe the diagonal cometric
\[
                   g^{-1}=\operatorname{diag}
                         (1,\sqrt2,G,u^{-4}/G).
\]
The probability volume is \(u^2\) times normalized flat volume. For functions independent of \(\psi\) in angular sector \(e^{im\theta}\), multiplication by \(u\) conjugates the positive Laplacian to
\[
                           -D+Q+m^2 G.
\]
In particular the sectors \(\pm1\) have the flat operator \(-D+C\). The mode \(f=F e^{2i\theta}\) is an eigenfunction of energy \(4C+\mu\), since
\[
                (-D-3Q)(uF)=\mu uF
\]
is exactly (A3). The entire band through \(4C+\mu\) consists of the unit, \(u^{-1} e^{\pm i\theta}\) and \(f,\bar f\). Indeed any nonconstant \(\psi\) frequency costs at least \(\min u^{-4}/G>1\) by its energy form. In the \(\psi\)-independent part the first excited base energy at \(m=0\) is at least \(1-\|Q\|_\infty\) by the min-max principle. For \(|m|\ge3\) the potential is at least \(9C-8\|Q\|_\infty\). In sectors \(\pm1\) the next energy is \(1+C\). In sectors \(\pm2\) the second energy is at least \(4C+1-3\|Q\|_\infty\), so the displayed eigenfunctions are the respective simple ground states. All bounds are strict at the desired cutoff.

For \(k_1,k_2\ge0\) define \(c_0=1,\ c_n(t)=\sqrt2\cos(nt)\) for \(n>0\). In the sectors \(\pm1\) the normalized vectors
\[
       \phi_{k,\pm}=u^{-1}e^{\pm i\theta}c_{k_1}(x)c_{k_2}(y)
\]
have energy \(C+k_1^2+\sqrt2\,k_2^2\). If all Fourier coefficients of \(F\) are nonzero, each such vector belongs to \(\mathcal H\). Indeed the product \(f(u^{-1}e^{-i\theta})\), after conjugation, is \(F e^{i\theta}\). Its expansion uses only the indicated cosines by parity. Their energies are distinct in the nonnegative quadrant by irrationality of \(\sqrt2\). The spectral projection at each such energy therefore yields a nonzero multiple of the indicated vector, even if unrelated sectors have the same energy. Use conjugation for the other sign.

Choose fixed inputs \(v_i=\phi_{(i,0),-}\), \(1\le i\le l\), and test on \(\phi_{k,+}\) with \(k_1>l,\ k_2>0\). The factors \(u^{-1}\) cancel the probability weight in the inner product. With the usual normalized complex Fourier coefficients, parity and the cosine product give
\[
       \langle\phi_{k,+},A_f v_i\rangle
                  =\sqrt2\big(\widehat F(k_1-i,k_2)
                               +\widehat F(k_1+i,k_2)\big).      \tag{A4}
\]
All quantities tested in (A4) are accessible by positive-gap pair propagation and one middle insertion.

## 3. Choosing a single analytic function for every list length

Specify a Fourier sequence \(b_k\) with \(b_0=0\), initially \(b_k=e^{-10|k|_1}\) for \(k\ne0\). Make the following replacements in the positive quadrant, extending throughout by reflections in either coordinate. For \(j\ge2\) take
\[
                  N=8^j,\qquad l=1+\operatorname{ord}_2(j),
\]
where \(\operatorname{ord}_2\) is the exponent of 2 in a positive integer. Each fixed \(l\ge1\) occurs infinitely often. Consider centers \(k\) with \(N\le k_1,k_2<2N\) and \(k_1\) divisible by \(2l+1\). Their neighborhoods \(k\pm(i,0)\), \(1\le i\le l\), are disjoint, also between scales.

There are \(\gg_l N^2\) centers and one can select \(\gg_l N^{4/3}/\sqrt{\log N}\) of them with consecutive energies separated by at least \(\log N\). To verify the bound, map \(k\) to the fixed rectangular lattice \((k_1,2^{1/4}k_2)\). A squared-radius interval of length \(2\log N\) at these energies is an annulus of radius comparable with \(N\) and thickness \(O(\log N/N)\). Cover its middle circle by \(O(N^{2/3})\) arcs of length at most \(\epsilon N^{1/3}\), for a small fixed \(\epsilon\). The corresponding pieces fit in rectangles of tangential length \(O(\epsilon N^{1/3})\) and normal width \(O(\epsilon^2 N^{-1/3}+\log N/N)\), by the elementary circle sagitta bound. Their areas are smaller than half a fundamental lattice area for sufficiently small \(\epsilon\) and large \(N\). Consequently all lattice points in each piece are collinear, since a nondegenerate lattice triangle has at least that area. Any line meets the annulus in at most two segments of total length \(O(\sqrt{\log N})\), by subtracting the squared distance of the line from the origin. This bounds the number of centers in a squared-radius interval by \(O(N^{2/3}\sqrt{\log N})\). A greedy selection in ascending energy order now gives the claim.

Partition the selected centers in increasing energy into successive groups of \(l\), discarding any incomplete last group. At the \(a\)-th center within a group set
\[
                b_{k\pm(i,0)}=e^{-N}(1+\mathbf1_{\{a=i\}})
                         \qquad (1\le i\le l).
\]
No coefficient is set to zero. Each replacement is bounded by \(2e^{-|k'|_1/5}\) at its new index \(k'\). Thus
\[
                    F=1+\epsilon_0\sum_{k\ne0} b_k e^{ik\cdot(x,y)}
\]
is positive and as close to 1 in the norm 2 of Section 2 as required, for \(\delta<1/5\) and a single sufficiently small fixed \(\epsilon_0>0\). The construction uses no heat time.

By (A4), each selected matrix is \(2\sqrt2\epsilon_0 e^{-N}\) times the sum of the identity and the all-ones matrix. Its least singular value is at least \(2\sqrt2\epsilon_0 e^{-N}\) and its condition number at most \(l+1\). The number of groups divided by \(N\) tends to infinity for each fixed \(l\), and adjacent log-multiplier intervals have gap at least \(\tau\log N\) for any fixed positive heat step. Test LA applies.

**Theorem L4A.** The real analytic closed four-manifold and complete band just constructed have no bounded-probe reversible five-insertion comparison on any separated bounded-jump line with an upper spectral gap. This holds at every prescribed \(\tau>0\). Four insertions require infinitely many sites because the pair space is infinite dimensional, and [CF](../dimensions_20261227/curvature_four.md) supplies a full line for four. Together with [FP](five_max_plane.md), this gives exact minimum two at five for this single analytic example. The obstruction remains valid for any larger complete band. Thin flat product factors give examples in every dimension above four without altering the selected tests. \(\square\)

In particular exponential decay of the selected product coefficients in square-root energy, even with an analytic metric and fixed analytic probes, cannot by itself ensure a line comparison. The decisive condition in LA concerns many independent normalized coefficient patterns. It does not apply to all analytic metrics.

## 4. On the same manifold the preceding complete band fits on a line

The first complete nonconstant level consists of the real and imaginary parts of \(u^{-1} e^{i\theta}\), at energy \(C\). Translation \(\theta\mapsto\theta+\pi\) negates both, so on their pair space the odd part is only their two-dimensional span. Each compressed multiplier exchanges parity and has finite rank. [Theorem LF](five_line_positive.md) gives exact five-insertion comparison on the whole prescribed line lattice.

One can choose the single perturbation parameter \(\epsilon_0>0\) above so that even four insertions in this smaller band require infinitely many sites. Write \(F=1+\epsilon_0 F_0\). The solution of (A3) depends analytically on \(\epsilon_0\) by the analytic implicit function theorem in the stated Fourier spaces. Differentiating at zero gives
\[
         -4D\dot u-D F_0=\dot\mu,\qquad
                  \dot\mu=0,\quad \dot u=-F_0/4
\]
because \(F_0\) has zero mean. The normalization of the mean square preserves this derivative. In sector 0 consider \(A=-D+Q\) and \(Z=u^{-1}-u\). This is the conjugate of the product \(u^{-2}\) of the two opposite first modes minus 1. For every fixed \(l\), the Gram determinant of \(Z,AZ,\ldots,A^{l-1}Z\) is analytic on one common small parameter interval. In fact each fixed-order spatial derivative acts continuously from the original exponentially weighted Fourier space to a smaller strip, and the required multiplications and inversion are analytic there. At zero the leading term is \(\epsilon_0^{2l}\) times the Gram determinant of the first \(l\) powers of \(-D\) applied to \(F_0/2\). This is strictly positive by the infinitely many distinct occupied base energies. Each determinant thus has at most countably many zeros on the interval. Choose \(\epsilon_0\) outside their countable union while retaining the strict estimates of Section 2. The square-product orbit is now infinite dimensional also in the smaller band.

Consequently on a **single analytic closed four-torus**, at every fixed positive step, both of the first two complete nonconstant cutoffs require infinitely many sites at order four. At order five their exact minimum line or plane dimensions are respectively one and two. The step, spacing and metric are identical across the two questions. Only the complete observed band changes.

## 5. Residuality within this analytic family

The transition in Section 4 holds residually in a small open ball of the real, separately even, mean-one Fourier space of Section 2 with norm 2 and \(0<\delta<1/5\). This is a statement about the specified family of input functions \(F\). It does not assert residuality among all analytic metrics. Choose the ball sufficiently small for (A3) and all the strict spectral inequalities to hold throughout it.

First impose nonvanishing of every nonzero Fourier coefficient, a countable intersection of open dense conditions on this space. For each \(l\) and lower bound on \(N\), require a choice of larger \(N\) and the finite arrays of Section 3 with at least \(N^{5/4}\) groups, mutual gaps in energy at least \(\log N\), least singular value greater than \(e^{-N}\) and condition number less than \(2(l+1)\). This is open by (A4), using the displayed coefficient formula to define the test before imposing nonvanishing. It is dense by first approximating any input by an even trigonometric polynomial with the same mean. Beyond its support insert the indicated coefficients of Section 3 at just one sufficiently large scale for \(l\), with value \(e^{-N}(1+\mathbf1_{\{a=i\}})\) at the selected frequencies. The norm cost is \(O_l(N^4e^{-(1-5\delta)N})\), and the lower count in Section 3 exceeds \(N^{5/4}\) eventually. Countable intersection proves the LA obstruction simultaneously for all fixed positive steps.

Finally each fixed Gram determinant of Section 4 is a real analytic functional on the ball. It is nonzero at some point by that section. Its zero set has empty interior, by restricting to line segments in the convex ball and using the one-variable identity theorem. Countable intersection therefore also gives the infinite square orbit for the smaller band. The line upper bound there holds throughout the ball.

The [finite diagnostic](five_line_checks.py) uses a two-row Fourier sample and a \(128\times128\) base grid. It verifies (A4) with matrix condition number 3 and gives residual below \(2\cdot10^{-11}\) for the conjugated ground-state equation. The grid calculation checks the formulas only. The metric, the unbounded sequence of disjoint groups and the conclusions at all fixed positive steps are proved analytically above.
