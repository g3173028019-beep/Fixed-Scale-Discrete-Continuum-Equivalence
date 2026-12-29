# Audit of the continuation and repeated-first-level obstruction

28 December 2026. I checked [Theorems O and OR](line_analytic_ode.md), including the infinite spectral sums, transport of the finite branch rank, extension through punctures, the forced double pole and the periodic spectral calculation.

**Verdict.** I found no blocking defect. The pole-order hypothesis in O rules out the finite linear liminf. Even without this hypothesis the bound of \(q\) on the number of distinct local indicial multiplier pairs holds at each regular singular point. OR correctly uses this bound to show that a repeated complete first positive level under the liminf assumption forces a constant-density effective circle. The final exclusion of a separated bounded-jump line then uses uniform linear ball growth, as required by C6. The conclusion concerns the reached quotient. It need not identify the original smooth manifold with a circle.

## 1. Initial strip and continuation of infinite sums

The inputs from [Theorem L](lead_line.md) are the field rank of the algebraic span \(KE\) and leafwise constancy on a connected regular strip. The bound \(q\le\lfloor c_o\rfloor\) is on this span **before** Hilbert completion. The closure of \(E\) itself is the reached space, since the site indicators span densely and the adjoint of the isometry maps them to the stated rows up to nonzero factors. On the strip, \(t=f\) is a genuine real coordinate and \(a=|df|^2>0\) depends only on that coordinate. The positive Laplacian gives \(-a u_{tt}+\lambda t u_t=\nu u\). Under \(t=t(z)\), multiplication by \((t')^2\) after the chain rule gives
\[
      p=-t''/t'-\lambda t t'/a,\qquad r=(t')^2/a .
\]
The additional logarithmic derivative from changing a local parameter is holomorphic when the coordinate change is unramified. Thus the pole-order tests are invariant under ordinary chart changes. The exceptional set is finite because \(t\) and the lifted \(a\) are meromorphic on a compact curve, with \(t\) nonconstant and \(a\) nonzero on the starting arc. One can include zeros of \(dt\), poles of \(t\), and zeros or poles of \(a\) even when (O2) is ordinary there.

On a fixed nonsingular chart path the scaled state \((u,u'/\sqrt{1+\nu})\) satisfies a first-order equation whose coefficient norm is \(O(\sqrt{1+\nu})\). The initial values have polynomial bounds from compact-manifold elliptic estimates, since the first derivative in the chosen strip is a fixed smooth directional derivative near its base point. Transition between a finite number of ordinary complex charts multiplies the derivative coordinate by bounded factors independent of \(\nu\). Integration over fixed finite-length paths and small terminal disks therefore gives (O4). One uses piecewise smooth representatives for continuation paths. On the universal cover a compact set can be covered by finitely many terminal disks reached by such paths, giving common constants there. The constants need not be uniform over all sheets.

For an orthonormal reached eigenbasis \(u_j\), energies \(\nu_j\) counted with multiplicity and \(h=\sum_j h_j u_j\), the uniform majorant on each such compact set is
\[
 C\sum_j |h_j|(1+\nu_j)^A
               \exp(-\tau\nu_j+C\sqrt{1+\nu_j})
 \le C\|h\|_2
        \left(\sum_j(1+\nu_j)^{2A}
               e^{-2\tau\nu_j+2C\sqrt{1+\nu_j}}\right)^{1/2}.
\]
The last sum converges by polynomial eigenvalue counting, already for the full smooth spectrum. This proves normal convergence and continuity in the \(L^2\) preimage. It applies also to the first derivatives in (O4). On the real strip, smooth convergence of the heat series identifies the germ with the given heat vector. If its restriction vanishes on an open arc, it vanishes on the corresponding open part of the source. The proof in [CG Section 3](../dimensions_20261227/curvature_growth.md) then gives injectivity of this restriction. Explicitly the time derivatives of the heat solution vanish there by locality of all Laplacian powers. Analyticity for positive heat time and isolation of the least surviving eigenspace contradict unique continuation. This does not require the original metric to be real analytic.

## 2. The branch matrix and local recurrence

For \(q+1\) vectors of \(KE\), clearing denominators in their field relation gives polynomial coefficients in \(t\), not all zero. The relation holds on the real arc by continuity and the positive volume on the strip. It holds on every continuation sheet with precisely the same coefficients, since \(t\) is single valued on the curve. The finitely many simultaneous zeros of those coefficients do not create an exception to the determinant identity. The minors vanish on the complement and hence vanish identically on each ordinary chart. This applies over \(\mathbb C\) by complexification, or by multilinearity starting with real columns. Approximation of the preimages by \(E\), using the preceding majorant on any finite list of paths, passes **these minors** to all heat vectors. This verifies (O5) without claiming continuity of the algebraic field rank under completion. Every reached eigenfunction is a heat vector because its multiplier is nonzero.

At a regular singular point the matrix for \(Y=(u,zu')^{\mathsf T}\) is
\[
    zY'=\begin{pmatrix}0&1\\-\nu z^2r&1-zp\end{pmatrix}Y .
\]
Its value at zero has characteristic polynomial \(\zeta^2+(p_{-1}-1)\zeta+\nu r_{-2}\), with the sign in (O3). Along a circle of radius \(b\) the angular coefficient tends uniformly to \(i A_\nu(0)\) for each fixed \(\nu\). Radial conjugacy makes the characteristic polynomial constant for all small radii, so the limiting exponential gives both monodromy roots with their algebraic multiplicities. Uniformity in \(\nu\) at this step is unnecessary. The determinant \(\exp(2\pi i(1-p_{-1}))\) is nonzero and independent of \(\nu\). Two distinct unordered pairs cannot share a root. This also covers a repeated root, regardless of whether the monodromy has a Jordan block.

At a common point off the finitely many selected solutions' zero sets locally, each initial scalar sequence is nonzero. Such a point exists because zeros of nonzero analytic solutions are isolated on the chosen chart. The product of the other annihilating quadratics acts invertibly on the chosen sequence's cyclic span by Bézout. Hence the selected scalar sequences are independent. Some finite prefix is already independent, since the descending kernels of the prefix matrices in a fixed finite-dimensional coefficient space have zero intersection. This gives the contradiction to (O5) when more than \(q\) pairs occur.

## 3. Uniform puncture bounds and meromorphic coefficients

When both poles are at most simple, \(A_\nu(0)\) is independent of energy. Thus the scalar recurrence in circuit number is common. It passes to heat vectors by summing finitely many branch values per recurrence using (O4). No assertion that a heat vector satisfies any one of the energy-dependent equations is needed.

The radial estimate uses a constant \(C\) from a fixed small chart in which \(\|A_\nu(z)\|\le C(1+\nu |z|)\). Fix that constant before reducing the outer radius \(b\). Along a radius, the integrated coefficient bound is
\[
       C\int_{|z|}^b (s^{-1}+\nu)\,ds
             =C\log(b/|z|)+C\nu(b-|z|).
\]
Taking \(Cb<\tau/2\) leaves at least \(\tau/2\) of the heat damping after paying the radial exponential. The estimate on the chosen lifted outer arc is (O4) with constants allowed to depend on the arc and the reduced \(b\). Cauchy–Schwarz as in Section 1 now gives a common power of \(|z|^{-1}\) on every fixed finite sector. In particular the power is independent of the input vector. A full fundamental angular interval and the finitely many continuations used in the local recurrence suffice.

The maximum attainable branch rank \(r_0\) is positive because the constant is a heat vector. Select one witnessing minor and transport its branch list. Analytic continuation of its nonzero germ never becomes the zero germ. Wherever the minor is nonzero, all other branch rows satisfy the same Cramer coefficients for any additional column by maximality. Two choices of transport path give the same meromorphic coefficients, since at points where both minors are nonzero each system of coefficients solves the **whole** list of branch equations. Isolated determinant zeros are handled by meromorphic continuation. On compact subsets of the ordinary locus, finitely many smaller relatively compact charts suffice. Their chosen fixed determinants have only finitely many zeros there with fixed orders.

At a puncture double the chosen list by including one subsequent circuit for every row. The resulting column transforms by a common invertible companion matrix \(M\) on each two-row block. Its determinant is nonzero by the preceding calculation. A complex logarithm \(2\pi iD\) exists by choosing a scalar logarithm on each nonzero Jordan eigenvalue and the finite nilpotent series on that block. Since \(D\) commutes with \(M\), the factor \(\exp(-D\log z)\) exactly removes the monodromy of the column. On a fundamental sector its norm is bounded by a constant times \(|z|^{-\|D\|}\). After taking an integer ceiling with the radial exponent, multiplying all transformed entries by the same power of \(z\) gives bounded single-valued holomorphic functions on the punctured disk. Removability produces meromorphic entries with uniformly bounded pole orders.

The gauge is invertible for \(z\ne0\), so at least one \(r_0\)-row determinant of the transformed fixed columns is a nonzero meromorphic germ. If each transformed entry has pole order at most \(B\) and this denominator has order \(d_0\) at zero, Cramer's coefficients have pole order at most \(r_0 B+\max(d_0,0)\). This explicitly allows vanishing of the chosen denominator at the puncture. After shrinking, it has no other zeros tending to zero. Combining these puncture charts with a compact remainder gives one finite set of possible poles with uniform orders, independent of the varying column. Principal parts and one ordinary value inject the resulting scalar function space into a finite-dimensional space by the maximum principle on a compact connected curve. The represented heat columns therefore form a finite-dimensional space on an ordinary subarc with no poles. Restriction there is injective, whereas \(K\) is injective on an infinite-dimensional reached space containing all polynomials in \(f\). This proves the contradiction in O.

## 4. Repeated first level and the order of the poles

I use [RQ and the first-level consequences](review_lead_line.md) as inputs. A complete observed first eigenspace of multiplicity two excludes the effective interval, leaving the whole weighted analytic circle with positive density. The two independent first eigenfunctions have a nonzero algebraic relation by the finite-rank argument there, or by the quadratic word-rank obstruction of CG applied if they were algebraically independent. Since \(F\) is nonconstant, this relation makes \(G\) algebraic over \(\mathbb C(F)\). The Wronskian in arclength satisfies \(W' = -(j'/j)W\). A zero anywhere would imply dependence by uniqueness of the initial value problem.

The compact curve used in OR can be formed by continuing the algebraic germ of \(G\) in \(F\), first avoiding the finite discriminant, coefficient-pole and infinity set. In characteristic zero its irreducible equation is separable. Each punctured sheet component over a removed value is a finite cyclic cover with a parameter whose suitable power is the base parameter. The monic root bound gives at most polynomial growth in the inverse of that parameter, hence a meromorphic extension over the filled point. The component containing an ordinary real arc is compact after the finite fillings. The initial arc can avoid the exceptional values and satisfy \(dF/ds\ne0\). This construction uses algebraicity, not an assumption of single-valued continuation on the original \(F\)-sphere.

In any ordinary parameter \(z\), put \(W=FG'-GF'\). The equations at the shared positive energy \(\lambda\) imply
\[
        W'=-pW,\qquad
        F'G''-G'F''=\lambda r W .
\]
The determinant formula therefore has the sign displayed in (O7). Both numerator determinants scale by the same nonzero constant under a constant invertible change of the pair. On the real arc the quotient \((F')^2/r\) equals the squared arclength derivative. It gives the meromorphic coefficient \(a\) required in O, since \(r\) transforms quadratically under changes of parameter and is not identically zero. The formulas for \(p,r\) on the entire curve agree with (O2) by their agreement on the arc.

At a point take \(F=z^{a_1}(A+O(z))\), \(G=z^{a_2}(B+O(z))\), with \(AB\ne0\) and \(a_1<a_2\) integers. If necessary cancel the first common leading term by replacing one function by a constant linear combination. Independence excludes the zero germ. Direct multiplication gives
\[
 \begin{split}
 W &= AB(a_2-a_1)z^{a_1+a_2-1}
                         +O(z^{a_1+a_2}),\\
 F'G''-G'F''
     &=ABa_1 a_2(a_2-a_1)z^{a_1+a_2-3}
                         +O(z^{a_1+a_2-2}) .
 \end{split}
\]
These expansions remain valid for zero, unit and negative orders. In particular a zero order can cancel the displayed numerator coefficient, but then the pole is **at most simple**. The Wronskian coefficient never cancels. Thus \(p\) has at most a simple pole with residue \(1-a_1-a_2\), and \(r\) has at most a double pole with coefficient \(a_1a_2/\lambda\). At least one genuine double pole must exist by the result of Section 3. If its coefficient were positive, the two indicial roots would have imaginary parts of unbounded magnitude as the reached energies grow. The corresponding monodromy root moduli would be unbounded, contrary to the finite list in O. Every genuine double pole therefore has \(a_1a_2<0\).

## 5. The periodic asymptotic and the examples

For the chosen double pole, put \(c=(a_1+a_2)/2\), \(\gamma=-a_1a_2/\lambda>0\). The indicial pair \(c\pm\sqrt{c^2+\gamma\nu}\) yields only finitely many pairs of exponentials by O. Taking the union of their entries, then multiplying by \(\exp(-2\pi i c)\), proves finiteness of the possible fractional parts of \(\sqrt{c^2+\gamma\nu}\). There is no need to label the two roots continuously.

Conjugation by \(\psi=\sqrt j\) turns the periodic weighted Laplacian into \(-\partial_s^2+\psi''/\psi\). Its potential \(V\) is bounded and
\[
              \overline V=\frac1{L_0}\int_0^{L_0}
                                      (\psi'/\psi)^2\,ds\ge0
\]
by periodicity. The min–max estimate places both eigenvalues of each sufficiently high cluster within \(\|V\|_\infty\) of the corresponding free doublet \(\omega^2 n^2\). The free resolvent off that doublet has norm \(O(1/n)\) at either perturbed energy. Hence a normalized eigenvector has an \(O(1/n)\) exterior component. On the free doublet the potential is \(\overline V I\) plus off-diagonal entries at frequencies \(\pm2n\) tending to zero. Its projected eigenvector has norm tending to one. Projecting the eigen-equation gives \(\nu_{n,\pm}=\omega^2n^2+\overline V+o(1)\) for both members, independent of any splitting.

For any selection of one member at each large \(n\),
\[
           x_n=\sqrt{c^2+\gamma\nu_{n,\pm}}
                      =\sqrt\gamma\,\omega n+O(n^{-1}).
\]
The differences \(x_{n+1}-x_n\) converge and belong to a finite union of translates of \(\mathbb Z\), which is locally finite. They stabilize exactly. The vanishing remainder forces the additive constant to be zero. Squaring now gives \(\overline V=-c^2/\gamma\). Its nonnegativity forces \(c=0\) and \(\psi\) constant. The reached space is then the full flat circle with its two first phases, so [C6](../reconstruction_20261226/dimension_count_flat.md) excludes the uniform linear ball upper bound of a separated line with bounded jumps. This last step uses the uniform estimate over all sites. The finite liminf alone was used for the rigidity conclusion.

For the rational example \(z=1/t\) gives \(p=2/z+\lambda/(z^3 a(1/z))\), \(r=1/(z^4 a(1/z))\). Growth of degree at least three means \(1/a(1/z)=O(z^3)\), giving at most simple poles there. At finite poles of \(a\) the reciprocal vanishes, and at simple zeros it has simple poles. The quartic of [LF Section 5](five_line_positive.md) has four distinct roots for \(c>0\). Normalization of its observed variable rescales the argument and the coefficient by nonzero constants and preserves the hypothesis. Finally, for \(F=a+\cos\theta,\ G=\sin\theta\), projecting the joint eigen-equation onto \((\cos\theta,\sin\theta)\) gives \((\theta')^2=\lambda(1+a\cos\theta)\). The resulting cubic has three distinct roots when \(0<a<1\), as required for the elliptical check.

This is a logical review. The antecedent geometry and rank theorems L and RQ, and the separate one-dimensional torus obstruction C6, were used as stated. The uniform growth and meromorphic arguments do not depend on a numerical continuation or spectral truncation.
