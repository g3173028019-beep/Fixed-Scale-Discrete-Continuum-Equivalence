# Independent review of the continuation germ theorem

**Verdict.** I found no blocking defect in [LCG](line_continuation_germs.md). The reduction to the interval, the eventual equality of the high spectral exponents, the existence of a fixed finite detecting family, and the coefficient formula (G3) follow under the stated one-center and complete-cutoff assumptions. In particular the detecting family is uniform over all sufficiently high indices. The argument uses no quantitative lower bound on any nonzero detection amplitude.

I checked the applications of [L](lead_line.md), [RQ](review_lead_line.md), [LCX](line_continuation_cut.md), [O](line_analytic_ode.md), [IU](line_irregular_units.md) and [IO2](line_irregular_orders.md) as prior results. The review below checks the deductions in LCG, including the use of local ingredients from IU and O outside the hypotheses of their global exclusion statements. It does not reprove those earlier global results.

## 1. Geometry, phase equation and high spectrum

RQ gives the effective interval or circle, and LCX gives rationality of the observed eigenprobe in the ordinary phase or the doubled interval phase. The interval construction lifts the observed eigenfunction evenly, so \(F(1/z)=F(z)\) as a rational identity. On a circle the reality of the probe similarly implies \(F(1/\bar z)=\overline{F(z)}\), giving equal orders at the two phase ends. Completeness of a nontrivial cutoff includes a first positive eigenprobe.

On a regular arc differentiation of \(z=e^{i\omega s}\) gives
\[
     (dF/ds)^2=-\omega^2 z^2 F'(z)^2 .
\]
In (O2), substituting \(t=F\) and this squared gradient gives precisely
\[
        r=-1/(\omega^2 z^2),\qquad
        p=\big(\lambda F/(\omega^2z^2)-F''\big)/F'.
\]
Here the first term in the numerator has positive sign. The equation is meromorphic on the phase sphere. The effective circle therefore satisfies the hypotheses of IO2, which excludes it. In the remaining interval, inversion preserves the common equation. Its coefficient of the spectral parameter is the pullback of the quadratic differential \(r\,dz^2\), invariant under inversion. The first-derivative coefficient is determined on the ordinary locus by the equation for \(F\), and \(F\) is inversion invariant. This proves equality of the rational coefficients in the two chosen local coordinates.

Off zero and infinity, \(r\) is holomorphic. A higher-order pole of \(p\) there always has \(r/p\) holomorphic. At zero, if \(F(0)\) is finite and nonzero and the first nonconstant term has degree \(m\ge1\), then \(p\) has a pole of order \(m+1\). Indeed the contribution of \(\lambda F/(\omega^2 z^2 F')\) has exactly that order, while \(F''/F'\) has at worst a simple pole. Then \(r/p=O(z^{m-1})\). The same applies at infinity in its local coordinate. These cases put the whole curve under IU, which is impossible. Thus the order \(a\) at either phase end is a nonzero integer.

Writing \(F=z^a(c_0+O(z))\) with \(c_0\ne0\) now gives
\[
            p_{-1}=1-a+\lambda/(a\omega^2)=1-2h,\qquad
            \rho^2-2h\rho-\nu/\omega^2=0.
\]
In particular the two roots are real. By the local monodromy assertion (O3), the fractional parts of \(\sqrt{h^2+\nu_n/\omega^2}\) form a finite set. The unordered-pair formulation of (O3) suffices because the positive-sign exponential belongs to the finite union of those pairs divided by \(e^{2\pi i h}\). Applying LCX's bounded potential comparison to Jacobi parameters \(k_-/2-1,k_+/2-1\) gives the reference eigenvalues \(\omega^2n(n+2c)\) with \(n=0\) at the constant. Thus
\[
         \sqrt{h^2+\nu_n/\omega^2}-n=c+O(1/n).
\]
The left side belongs to a locally finite subset of the real line, so it is eventually equal to \(c\), even if \(c\) is integral or zero. This proves (G1) and the claimed exponents \(\rho_-=\beta-n,\ \rho_+=\gamma+n\). No asymptotic reindexing is needed.

## 2. Rank, transport and a common bound for poles

The rank statement applies to finite matrices whose rows end on the **same ordinary chart**, allowing different continuation and projection lists. For heat vectors in \(KE\), finite field rank first gives a polynomial dependence with coefficients in \(F\). A common list of operations preserves this relation by IU Section 4. Its proof needs the local irregular hypotheses only where a projection is made. Ordinary propagation elsewhere uses the fixed-path estimate (O4). Possible poles of the polynomial coefficients at an irregular point cost only polynomial factors, admissible in the sector argument there. The projected fast output must retain its factor \(M\), as it does in the definition in IU.

Since \(F\) is single valued, each row at the common terminal chart carries the same polynomial coefficients. At a common zero one can move the evaluation point in an ordinary disk and use analytic continuation of the vanishing minors. Approximation of each heat preimage by the dense row span works by continuity of each fixed list on that heat range. All individual reached eigenfunctions belong to every positive heat range. This proves the finite matrix rank bound used by LCG without extending algebraic dependence over \(\mathbb C(F)\) by Hilbert-space closure.

Choose a nonzero \(d\)-row minor of maximal rank among the finite tests, with the corresponding fixed columns \(u_1,\ldots,u_d\). Its continuation along an ordinary path remains a non-identically-zero determinant by continuation of the full determinant germ. For any further eigenfunction \(u\), the resulting Cramer coefficients solve every additional row at the chart by maximality. Two transports agree off their isolated determinant zeros because the coefficients from either solve the equations of the other, which have a unique solution there. Hence the coefficients are single-valued meromorphic on the ordinary locus. Covering compact subsets by finitely many relatively compact smaller charts gives a finite possible pole set and bounded pole orders determined by the selected denominators, independently of \(u\).

At finite nonzero punctures where \(p\) has at most a simple pole, the system for \((u,zu')\) in a centered local coordinate has residue independent of \(\nu\), since \(r\) is holomorphic. The scalar continuation sequences satisfy a common quadratic recurrence. Adding one turn of each chosen row and applying the fixed matrix logarithm gauge of O Section 3 gives meromorphic columns of uniform pole order. An extra puncture at an ordinary point causes no difficulty. At higher poles of \(p\), decompose each transported row on an IU overlap into its slow and fast projections. At least one of the \(2^d\) projected minors is not identically zero by multilinearity. The same Cramer equations hold on these projected rows by their membership in the test family. There is no need to assume a projection commutes with unknown meromorphic Cramer coefficients. Dividing each fast row by its common nonvanishing factor leaves normalized entries. IU Section 3 gives either an identically zero determinant or a first nonzero asymptotic term on the overlap, using the common sector of width greater than \(\pi\) in its leading coordinate. Hence the chosen denominator has a lower bound by a fixed power on smaller closed sectors. For each \(u\) its numerators there are bounded, with the constants allowed to depend on \(u\). Finitely many sectors suffice on a turn, giving a common pole-order bound.

## 3. Why finitely many rows detect all high indices

Transport the fixed minor to one cut disk at each of zero and infinity. At this step the two ends are treated separately, so inversion is needed only to read out the final coefficients in a common local coordinate. The original determinant at each end is not identically zero. By (O3) there are finitely many local monodromy quadratics including all energies, and their product is a common recurrence polynomial with nonzero constant term. Adjoining the first \(D-1\) turns of each row when the degree is \(D\) makes a turn act on columns through a fixed invertible companion matrix in each row block. This remains true for projected germs, which are solutions of the original energy equation. If the turn acts by \(M\), choose \(B\) with \(\exp(2\pi i B)=M\). The gauge \(\exp(-B\log z)\) makes these columns single valued, introducing at most a fixed power on one finite angular sector.

For the fixed initial columns, at either end the regular-singular system gives polynomial growth there. After the gauge, some enlarged \(d\)-row minor is non-identically zero because the original rank is retained by an invertible change of the row space. This minor extends meromorphically. It is chosen independently of the high test column.

Suppose a high eigenfunction has zero leading coefficient in each of the original \(2d\) terminal rows. By the calculation in Section 4 below its solutions on those rows are then multiples of \(D_n\), including in the resonant case. They stay bounded at the end under every one of the finitely many local turns, since \(\gamma+n>0\) for high indices and \(D_n\) has no logarithm. The enlarged gauged column has a common pole-order bound by the fixed gauge alone. Cramer's rule with the selected gauged minor bounds the pole orders of all coefficient functions at this end, including any fixed zeros of the denominator. Applying this at both ends and using Section 2, all such high eigenfunctions have coefficient vectors in a fixed space of meromorphic functions on the sphere with bounded pole divisor. This space is finite dimensional by principal parts and one regular value.

Restricting the identity to the original real arc now puts all these exceptional eigenfunctions in a finite-dimensional space of germs. The identity row belongs to the allowed family. Distinct eigenfunctions in the simple interval spectrum are independent on an ordinary real subarc, by applying powers of its local differential operator to a finite vanishing combination and separating the distinct eigenvalues. Each isolated function vanishing on the arc is zero by uniqueness. Thus there are only finitely many exceptions. This verifies the nonvanishing in (G2) for the fixed \(2d\) rows. It does not require a single row detecting every level or an amplitude estimate from below.

## 4. Uniform expansion, resonance and normalization

With \(p=(1-2h)/z+P(z)\) and \(d_n=2(n+c)\), direct substitution of \(D_n=z^{\rho_+}H_n\) gives
\[
        j(j+d_n) H_{n,j}
             =-\sum_{l=0}^{j-1}P_{j-1-l}(\rho_++l)H_{n,l} .
\]
The factor \(|\rho_++l|/[j(j+d_n)]\) is bounded by \(C(n+j)/(j(n+j))\) for all sufficiently large \(n\) and \(0\le l<j\). The geometric induction in (G5) is therefore uniform. In a fixed smaller disk the sum of the terms after the constant may be made less than \(1/2\). This ensures a common nonvanishing neighborhood and uniform derivative bounds after another radius decrease.

Reduction of order has integrand
\[
 D_n^{-2}\exp(-\textstyle\int p)
              = z^{-1-d_n}B_n(z),\qquad
       B_n=e^{-\int_0^z P}/H_n^2 .
\]
With the factor \(-d_n\) the ordinary term indexed by \(l\ne d_n\) has coefficient \(d_n B_{n,l}/(d_n-l)\) before multiplication by \(H_n\). The resonant term is \(-d_n B_{n,d_n}D_n\log z\), so it belongs to the larger exponent and cannot contribute to the leading growing coefficient. Since \(2c=(k_-+k_+-2)/2\), the nonzero difference \(|d_n-l|\) is at least \(1/2\). The identity \(d_n/(d_n-l)=1+l/(d_n-l)\) gives the uniform bound \(1+2l\). Combining the geometric bounds for \(H_n\) and \(B_n\) and increasing the base of the geometric estimate yields \(|d_{n,j}|\le C^j\) with \(d_{n,0}=1\). This holds even beyond the range needed in (G3). Both sequences depend on the common local equation and \(n\), independently of the row.

The Wronskian in the order \(D_n,S_n\) is
\[
             -d_n z^{2h-1}e^{-\int_0^z P}.
\]
This sign follows by differentiating the integral defining \(S_n/D_n\). In particular the second solution is independent, and \(z^{-\rho_-}S_n\) tends to one while \(z^{-\rho_-}D_n\) tends to zero on the chosen sector. At a fixed nonzero point the fundamental matrix and its inverse are bounded by \(C e^{C n}\). The fixed-power factors cost at most an exponential in \(n\), the resonant coefficient costs at most another such exponential, and the Wronskian has magnitude a fixed positive constant times \(d_n\). The row estimates of IU Section 4 for the value and derivative allow \(C_\epsilon e^{\epsilon\nu_n}\) with any positive \(\epsilon\). Applying them with a smaller \(\epsilon\) and absorbing \(e^{Cn}\) by (G1) proves the stated bounds on both coefficients in the representation by \(S_n,D_n\). These estimates make no assertion of uniform boundedness of the whole growing solution as \(z\to0\).

## 5. Meaning of the negative coefficients

For \(w=e^{-t\Delta}v\), \(t>0\), one can choose a loss \(\epsilon<t\) for every row from (G2). On each compact annulus inside a sufficiently small disk and on any finite angular interval, the remaining factor \(e^{-(t-\epsilon)\nu_n}\) dominates the exponential-in-\(n\) displacement of the powers, including the log coefficient. The power series themselves have uniform geometric bounds on a smaller disk. Thus the sums converge absolutely there and truncations on any fixed Laurent coefficient are justified.

After multiplication by \(z^{-\beta}\), the growing ordinary powers have exponents \(-n+j\). Powers of the other high solution and the logarithmic term have exponents \(2c+n+j\), positive at all sufficiently high indices. There are only finitely many remaining low energies, each with exponents bounded below and at most one power of the logarithm, also when its two roots coincide. The total therefore has finitely many classes modulo integer powers. One turn acts on each class by its scalar \(e^{2\pi i\xi}\) plus a nilpotent of square zero. The classes have independent generalized eigenvalues, and the logarithmic coefficient within a class is recovered by subtracting that scalar action and dividing by \(2\pi i e^{2\pi i\xi}\). This justifies uniqueness even when the ordinary Laurent part has an infinite negative tail. Ordinary Laurent uniqueness then gives, for all sufficiently large \(l\),
\[
             [z^{-l}](z^{-\beta}R_iw)
                    =\sum_{n\ge l}w_n\alpha_{in}d_{n,n-l} .
\]
The formula is an expansion of the continued germ on a punctured disk. It does not interchange a limit of the whole heat sum at zero with the limit for a single eigenfunction. Each fixed polynomial in the rational \(F\) preserves the exponent classes and log degrees and has finite pole order at the phase end. Thus at sufficiently negative integer indices its product coefficients are obtained by the same Laurent operations, wherever the inputs satisfy the polynomial identity required in IU.

This review is analytic and uses the named predecessor lemmas as stated. It establishes no additional observation on the microscopic system and makes no assertion of external priority.
