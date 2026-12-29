# A finite family detecting all high modes at one phase pole

Assume [Theorem L](lead_line.md) with its single-center finite linear liminf, one fixed positive heat step \(K=e^{-\tau\Delta}\), and a nontrivial **complete** observed cutoff. The conclusions of this note concern necessary conditions on a hypothetical comparison. The continuation rows below are proof devices acting on smooth heat vectors and are not additional observations.

**Theorem LCG.** The [effective quotient](review_lead_line.md) must be an interval. Write its length as \(L_0\), its two endpoint codimensions as \(k_-,k_+\), and set
\[
            \omega=\pi/L_0,\quad z=e^{i\omega s},\qquad
            c=(k_-+k_+-2)/4.
\]
Let \(F\) be the first positive eigenprobe of energy \(\lambda\), written after even reflection as a rational function of \(z\) by [LCX](line_continuation_cut.md). It has some nonzero integer order \(a\) at \(z=0\) and the same order at infinity. Put
\[
          h=\frac{a-\lambda/(a\omega^2)}2,\qquad
                   \beta=h-c,\qquad \gamma=h+c .
\]
Number the normalized real reached eigenvectors \(\phi_n\) starting at \(n=0\) in increasing order of energy \(\nu_n\). Each level is simple, and for all sufficiently large \(n\)
\[
              \nu_n=\omega^2\big((n+c)^2-h^2\big).              \tag{G1}
\]
There are a **fixed finite number of rows** of the following kind, independent of \(n\). Apply ordinary continuation and the slow or fast solution projections of [IU, Section 4](line_irregular_units.md) at irregular finite nonzero points, ending in a fixed sector near \(z=0\). A terminal germ near infinity may also be read in the coordinate \(1/z\) as a germ at zero. Denote the resulting germs by \(R_i\phi_n\). Then
\[
   \alpha_{in}=\lim_{z\to0} z^{n-\beta}R_i\phi_n(z),\qquad
   \max_i|\alpha_{in}|>0,\qquad
   \max_i|\alpha_{in}|\le C_\epsilon e^{\epsilon\nu_n}
                       \quad(\epsilon>0)                         \tag{G2}
\]
for every sufficiently large \(n\), on the prescribed lifts of argument. No lower size bound on these nonzero coefficients is needed here.

The rows extend by spectral summation to every positive-time heat range. They preserve linear relations with polynomial coefficients in \(F\) by applying a common operation list to the inputs. For a heat vector \(w=\sum_n w_n\phi_n\), the negative integer powers in \(z^{-\beta}R_iw\) satisfy, for all sufficiently large \(l\),
\[
     [z^{-l}]\big(z^{-\beta}R_iw\big)
             =\sum_{n\ge l} w_n\alpha_{in} d_{n,n-l},\qquad
           d_{n,0}=1,\qquad |d_{n,j}|\le C^j
                                   \quad (0\le j\le n).          \tag{G3}
\]
These coefficients are independent of the decaying solution and any logarithmic term. The \(d_{n,j}\) are independent of \(i\). Section 4 makes the coefficient extraction precise.

## 1. Reduction to the two regular singularities of the phase

By LCX all observations are rational in the phase of the effective arclength circle or the doubled interval. The squared gradient on a regular arc is \(-\omega^2z^2 F'(z)^2\), with the circle value of \(\omega\) used in the circle case. In particular both the probe and its squared gradient are meromorphic on the phase sphere. The circle is excluded by [IO2](line_irregular_orders.md). In this setting only two inputs to that result are needed. The common equation in phase coordinates is
\[
          u''+p u'+\nu r u=0,\qquad
          r=-\frac1{\omega^2z^2},\qquad
          p=\frac{\lambda F/(\omega^2 z^2)-F''}{F'}.            \tag{G4}
\]
At every point other than zero and infinity the coefficient \(r\) is holomorphic. Thus either both coefficients have at most simple poles or \(p\) has a higher pole with \(r/p\) holomorphic. At a phase end where \(F\) is finite and nonzero, \(p\) has order at least two and \(r/p\) is holomorphic. At a phase end where \(F\) has nonzero order, \(p\) has at most a simple pole and \(r\) has a double pole. The two ends have the same type by the reality symmetry on the phase circle. In the first case [IU](line_irregular_units.md) excludes the comparison. In the second, the argument of [OR, equations (O8)–(O9)](line_analytic_ode.md) applies to the full weighted circle by (O3) at this pole alone. It forces a constant density, and completeness supplies the first phase pair, excluded by [SE1, Section 6](review_sheet.md). This does not require prior observation of a repeated eigenvalue on the weighted circle.

The remaining interval has simple reached spectrum by RQ. Here \(F(z)=F(1/z)\) by evenness, so the order \(a\) at either phase end is the same and must be nonzero by IU. Moreover (G4) is unchanged under pulling back the equation by \(z\mapsto1/z\), since the quadratic differential \(r(dz)^2\) is unchanged and the other coefficient is determined by the same \(F\) and \(\lambda\). In particular a terminal coordinate change at infinity preserves the equation and every polynomial identity in \(F\).

At zero the residue \(p_{-1}=1-a+\lambda/(a\omega^2)=1-2h\). The indicial roots are \(h\pm\sqrt{h^2+\nu_n/\omega^2}\). By [O3](line_analytic_ode.md) the fractional parts of the square roots take only finitely many values. The interval calculation of LCX gives \(\nu_n=\omega^2 n(n+2c)+O(1)\), with initial index zero. Thus
\[
                  \sqrt{h^2+\nu_n/\omega^2}=n+c+O(1/n).
\]
The difference from \(n\) belongs locally to a finite set and tends to \(c\). It is eventually equal to \(c\), proving (G1). The two high exponents are therefore precisely \(\beta-n,\gamma+n\).

## 2. Detecting growing components on a fixed list

Use the enlarged continuation rows of IU Section 4, allowing all the irregular points of (G4) except the two phase ends. These operations have the required continuity on every fixed positive heat range and preserve polynomial dependencies in \(F\). The proof in IU is local to the points where projections are made. Elsewhere on each fixed continuation path the ordinary bound (O4) applies. It does not require a uniform estimate at the phase ends. The rank of evaluations on any finite collection of rows and reached eigenfunctions is at most the finite field rank of \(KE\), with \(E\) the real row span. This follows from IU Section 4, using the analytic dependence of the terminal germs near an ordinary point to remove possible common zeros of the polynomial coefficients. For an individual energy, each continued or projected row is still a solution of (G4).

Choose reached eigenfunctions \(u_1,\ldots,u_d\) and \(d\) rows at an ordinary chart giving a nonzero minor of **maximum rank** over all these tests. The rank is positive by the unit. For every reached eigenfunction \(u\), the coefficients \(c_i\) of its column in this basis are single-valued meromorphic on the punctured phase sphere. Indeed the Cramer solution on the original minor works for every other row ending at that chart by maximality. Transport the fixed rows to another chart. The determinant remains non-identically zero. All such Cramer solutions agree where defined by the same maximality and uniqueness. On compact subsets of the ordinary locus their poles have uniformly bounded orders at finitely many locations, independent of \(u\).

At finite nonzero punctures these coefficients have common bounded pole orders for every \(u\). At a simple pole this follows from the common monodromy gauge in [O, Section 3](line_analytic_ode.md), since \(r\) is holomorphic. At an irregular point, on each of the finitely many sectors covering one turn divide the selected rows into slow and fast projections. At least one choice of one summand per row has non-identically-zero determinant by multilinearity. All these projected rows are among the permitted tests. Removing the common fast factor from each fast row leaves the normalized solutions of IU. Their fixed minor is bounded below by a constant times a fixed power of distance to the puncture on smaller closed sectors by [IU, Sections 3–5](line_irregular_units.md). The numerator determinants for a given \(u\) are bounded there, with constants depending on \(u\) allowed. This is exactly the local coefficient argument in IU and gives the asserted uniform pole bound.

Transport the same \(d\) initial rows to one cut disk about each phase end, by a fixed choice of paths. These \(2d\) terminal rows, with inversion of the second local coordinate as above, will suffice in (G2). The issue is that **absence of the growing term must hold on enough rows to bound the Cramer coefficients**. This does not require absence on every possible continuation. At either phase end the monodromy characteristic polynomials form a finite list by (O3). Multiply those quadratics to get one common monic recurrence of some degree \(D\) with nonzero constant term, annihilating successive local turns for every row on every eigenfunction. For each chosen terminal row adjoin its next \(D-1\) turns. These are valid tests, with a common invertible monodromy matrix on the enlarged rows. Multiplying them by the fixed logarithmic matrix gauge of O, Section 3, makes all columns single valued, with at most a fixed power of additional growth on a fundamental sector.

At each end the fixed columns of the \(u_i\) have at most polynomial growth, by the regular singular system (O6) at their fixed energies. Suppose now that a high eigenfunction has zero growing coefficient on each of the \(2d\) chosen terminal rows. Then at each end all the corresponding solutions are multiples of the solution with exponent \(\gamma+n\), hence bounded near the end **also after every local turn**. The elementary construction in Section 3 below verifies this assertion in the resonant case too. After the gauge, the enlarged column therefore has a uniform pole-order bound independent of \(n\). A fixed non-identically-zero \(d\)-row minor of the enlarged, gauged initial columns is meromorphic at the puncture, because the gauge is invertible on the cut disk and the original minor was non-identically zero. Using this minor bounds the pole orders of the \(c_i\) there independently of the high input eigenfunction.

If infinitely many high eigenfunctions had this property, their coefficient vectors would all lie in a fixed finite-dimensional space of rational functions with bounded pole divisor on the sphere. Restriction to the original arc would give a finite-dimensional span of infinitely many distinct eigenfunctions. A finite linear combination of them vanishing there is zero by applying local powers of the Laplacian, separating the distinct energies and using unique continuation. This contradiction proves the nonvanishing assertion in (G2) for all sufficiently high indices. The list of terminal rows is chosen just once.

## 3. Uniform regular-singular expansions

Write \(p=(1-2h)/z+P(z)\) with \(P\) holomorphic near zero. Set \(\rho_+=\gamma+n,\ \rho_-=\beta-n,\ d_n=\rho_+-\rho_-=2(n+c)>0\). For the high eigenvalues the equation has a solution \(D_n=z^{\rho_+}H_n(z)\) with \(H_n(0)=1\). In fact for \(H_n(z)=\sum_{j\ge0}H_{n,j}z^j\) substitution gives
\[
      j(j+d_n) H_{n,j}
               =-\sum_{l=0}^{j-1} P_{j-1-l}(\rho_++l)H_{n,l},
                             \qquad j\ge1,                     \tag{G5}
\]
where \(P_i\) are the Taylor coefficients of \(P\). The factor \(|\rho_++l|/(j(j+d_n))\) is bounded independently of all high \(n,j,l\) in that sum. A geometric induction using \(|P_i|\le C_0 C_1^i\) gives \(|H_{n,j}|\le C_2^j\) with a fixed \(C_2\). For instance choose \(C_2>2C_1\) and larger than twice \(C_0\) times the uniform factor bound. Thus on a fixed small disk all \(H_n\) are bounded and bounded away from zero, with bounded derivatives on a smaller disk.

Set
\[
             B_n(z)=e^{-\int_0^z P(w)\,dw}/H_n(z)^2
                             =\sum_{l\ge0} B_{n,l}z^l .
\]
Its coefficients have common geometric bounds and \(B_{n,0}=1\). Reduction of order gives a solution with leading coefficient one at \(\rho_-\):
\[
 \begin{split}
  S_n(z)&=-d_n D_n(z)\int z^{-1-d_n}B_n(z)\,dz\\
        &=z^{\rho_-}H_n(z)\sum_{l\ge0,\ l\ne d_n}
                         \frac{d_n}{d_n-l} B_{n,l}z^l
              -{\bf1}_{d_n\in\mathbb Z}\,d_n B_{n,d_n}D_n(z)\log z .
 \end{split}                                                     \tag{G6}
\]
The logarithmic term is omitted unless \(d_n\) is integral. The formula chooses zero integration constant on the specified logarithm branch. Since \(2c\) is a half-integer or integer, the denominator for \(l\ne d_n\) has absolute value at least \(1/2\). More particularly \(d_n/|d_n-l|\le 1+2l\). Thus the entire power series multiplying \(z^{\rho_-}\) in the nonlogarithmic part has coefficients \(d_{n,j}\) bounded by \(C^j\) with \(d_{n,0}=1\), increasing a fixed \(C\) to absorb convolution and the linear factor. The logarithmic coefficient has at most exponential growth in \(n\). The Wronskian in the order \(D_n,S_n\) equals \(-d_n z^{2h-1}\exp(-\int_0^z P)\), so these solutions form a basis. In particular the only solutions with zero growing coefficient are multiples of \(D_n\).

At a fixed small nonzero point of each terminal sector the fundamental matrix and its inverse have norm at most \(C e^{C n}\), using the preceding estimates on a smaller disk and the Wronskian. By IU Section 4 each selected row of a normalized eigenfunction has value and derivative there bounded by \(C_\epsilon e^{\epsilon\nu_n}\) for every \(\epsilon>0\). Since \(\nu_n\) grows quadratically, solving for the coefficients in
\[
                    R_i\phi_n=\alpha_{in} S_n+\delta_{in}D_n
\]
retains the same type of bound on both coefficients, with arbitrarily small \(\epsilon\). Formula (G6) gives the asserted limit defining \(\alpha_{in}\). These statements verify (G2), without a choice of eigenfunction normalization at a complex point.

## 4. Coefficient extraction for a heat vector

For any fixed positive heat range the preceding expansion can be summed over all large \(n\). The arbitrarily small losses in (G2) and the bounds for \(\delta_{in}\) are absorbed by the Gaussian factor in the energy index. On every compact annulus in a sufficiently small punctured disk with a finite range of arguments, the sum of the absolute values of all power-series terms is finite, by (G5)–(G6). In \(z^{-\beta}R_iw\), the growing nonlogarithmic terms have exponents \(-n+j\), \(j\ge0\). The other high terms have exponents \(2c+n+j\), with a possible logarithm, hence only positive exponents for sufficiently high \(n\). The finite exceptional low levels have the same local solution construction at their fixed indicial roots, with at worst powers and logarithms bounded below in exponent. For a repeated root one uses the large-root series and reduction of order with integrand \(z^{-1}\) times a holomorphic unit.

For precision, split all exponents into their finitely many classes modulo integers. The resulting germ is a sum of \(z^\xi\) times ordinary Laurent series and \(z^\xi\log z\) times ordinary Laurent series. The series are single valued on the punctured disk. These components are unique, since the local turn operator has distinct generalized eigenvalues \(e^{2\pi i\xi}\) on distinct classes. Within a class subtracting the corresponding scalar multiple of the identity from the turn extracts the logarithmic coefficient up to the nonzero constant \(2\pi i e^{2\pi i\xi}\). Ordinary Laurent uniqueness then applies. Thus for sufficiently negative integer powers only the growing nonlogarithmic terms contribute, exactly as in (G3). Multiplication by the single-valued rational \(F(z)\) respects the classes and logarithm degrees. The polynomial-dependence statement of IU consequently permits these coefficient identities whenever the germ relation comes from the corresponding heat-vector relation. This completes LCG. \(\square\)
