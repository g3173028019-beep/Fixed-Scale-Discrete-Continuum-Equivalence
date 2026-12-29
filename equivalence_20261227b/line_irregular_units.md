# Fixed exponential factors at irregular points and the rank of continued heat vectors

This extends [Theorem O](line_analytic_ode.md) at a single fixed positive heat time. Assume the hypotheses of that theorem, including the compact connected meromorphic curve \(C\) of a nonconstant observed eigenfunction \(t\) of energy \(\lambda>0\) and its squared gradient \(a\) on an ordinary strip. Let \(\mathcal H\) be the reached space. For an eigenfunction of energy \(\nu\) the continued equation on the curve is
\[
             u''+p u'+\nu r u=0,\qquad
             p=-t''/t'-\lambda t\,r/t',\qquad r=(t')^2/a .        \tag{I1}
\]
Use a local holomorphic coordinate for the derivatives, and call \(t\) a unit at a point if it is holomorphic and nonzero there. The row span \(E\) is dense in \(\mathcal H\), and \(W=K E\) has rank at most \(q<\infty\) over \(\mathbb C(t)\) by [L](lead_line.md), after complexification. The scalar \(\tau>0\) in \(K=e^{-\tau\Delta}\) is fixed. Every \(q+1\) members of \(W\) satisfy a linear dependence with polynomial coefficients in \(t\), not all zero. This algebraic assertion is used before taking a closure.

**Theorem IU.** Suppose that at every point either

* \(p,r\) have at most simple poles, or
* \(p\) has a pole of order \(k+1\ge2\) and \(r/p\) is holomorphic.

Then the linear liminf of L is impossible. The second case includes every irregular point at which \(t\) is a unit. It permits arbitrary positive \(k\). In particular a rational squared gradient of growth order at least three at \(t=\infty\), with all finite zeros away from zero, is excluded regardless of the multiplicities of those zeros.

Indeed the logarithmic derivative \(t''/t'\) has at most a simple pole. If \(p\) has at most a simple pole, then
\[
                   r=-\lambda^{-1}(t'/t)(p+t''/t')              \tag{I2}
\]
has at most a double pole, and at most a simple one if \(t\) is a unit. If \(p\) has a higher pole, then \(r/p\) is holomorphic at a unit by the same identity. For the rational example use \(t\) on the sphere. At a nonzero finite zero of \(a\), formula (I1) gives the first case for a simple zero and the second otherwise. At infinity the coefficients in \(z=1/t\) are \(2/z+\lambda/(z^3 a(1/z))\) and \(1/(z^4a(1/z))\).

The proof separates slow and fast solutions at the irregular points by operations on continued germs. These are tests of algebraic rank. No continuation or negative wait is used on the comparison chain.

## 1. A wide-sector uniqueness fact

We work on sectors on the logarithmic cover. Suppose \(g(x)\) is holomorphic with at most polynomial growth on closed subsectors of a sector at infinity of opening greater than \(\pi\). If \(|g(x)|\le e^{-\epsilon |x|}\) for sufficiently large \(|x|\) in a nonempty open subinterval of directions, with \(\epsilon>0\), then \(g=0\).

Choose a closed angular interval in the sector of width \(\alpha\in(\pi,2\pi)\) containing a smaller open interval of decay directions in its interior. Rotate to angles \(0\le\theta\le\alpha\), take inner radius \(r_0\) large, and divide by a fixed monomial and a constant to have modulus at most one. Reduce \(\epsilon\) if necessary. On the annular sector up to radius \(R\), use the harmonic function \(v_R\) with outer boundary value a smooth nonzero \(0\le\phi\le1\) supported inside the decay interval, and zero on the rest. At each fixed interior point \(r e^{i\theta}\) it satisfies \(v_R\sim c(r,\theta)R^{-\pi/\alpha}\) with \(c(r,\theta)>0\). Indeed for each Fourier sine coefficient \(\phi_j\) of the outer data, the corresponding term of the separated solution is
\[
     \phi_j\sin(j\pi\theta/\alpha)
       \frac{(r/r_0)^{j\pi/\alpha}-(r_0/r)^{j\pi/\alpha}}
            {(R/r_0)^{j\pi/\alpha}-(r_0/R)^{j\pi/\alpha}} .
\]
The first coefficient is positive and the other terms are of smaller order by geometric summation. The logarithm of the normalized modulus is subharmonic and bounded above by \(-\epsilon Rv_R\) by boundary comparison. At the fixed point this tends to minus infinity. The conclusion follows by analytic continuation.

## 2. A normalized solution with arbitrarily small heat loss

We give local details for
\[
        u''+p u'+p h_\nu u=0,\qquad
        p=c z^{-k-1}(1+O(z)),\quad k\ge1,\quad c\ne0,            \tag{I3}
\]
where \(h_\nu\) is holomorphic at zero with \(|h_\nu|\le C(1+\nu)\) on a fixed disk. In IU take \(h_\nu=\nu r/p\). Write
\[
            x=-\frac{c}{k}z^{-k},\qquad
            p_0=dx/dz=c z^{-k-1},\qquad
            a_0=1/p_0,\quad b=p/p_0 .
\]
Then \(a_0=O(|x|^{-1-1/k})\), \(b=1+O(|x|^{-1/k})\). Put \(v=u_z\). The equation becomes
\[
                u_x=a_0 v,\qquad v_x=-b v-b h_\nu u .           \tag{I4}
\]
There is a solution \(S_\nu\) tending to one on sectors
\[
                |\arg x-\pi|<3\pi/2-\epsilon_0                 \tag{I5}
\]
for every small fixed margin \(\epsilon_0>0\), with continuous argument on the indicated sheet. On smaller closed sectors, for large enough \(|x|\), it satisfies
\[
          |S_\nu|+(1+\nu)^{-1}|(S_\nu)_z|
                     \le C_1\exp(C_1(1+\nu)|x|^{-1/k}).          \tag{I6}
\]
At a fixed sufficiently small radius its norm and first derivative cost at most \(C_\epsilon e^{\epsilon\nu}\) for **any** prescribed \(\epsilon>0\). The same bound holds throughout the smaller punctured sector.

Choose a unit complex direction \(w\) strictly in the left half-plane and integrate along \(x+t w,\ t\ge0\), assuming the starting direction differs from that of \(w\) by at most \(\pi-\delta\). Then \(|x+tw|\ge c_\delta(|x|+t)\) and \(\Re(w b(x+tw))\le-c_w<0\) for large \(|x|\). Use subscripts for values at the corresponding ray parameter, with \(a_l=a_0(x+lw)\) and \(h_l=h_\nu(z(x+lw))\). Solve
\[
 \begin{aligned}
             v_t&=\int_t^\infty
             \exp\!\left(\int_t^s w b_l\,dl\right)
                            w b_s h_s\,u_s\,ds,\\
             u_t&=1-\int_t^\infty w a_l v_l\,dl .
 \end{aligned}                                                    \tag{I7}
\]
Substitution defines a Volterra operator plus the constant one. Its absolute kernel, acting on \(g\), is bounded by
\[
      C_2(1+\nu)\int_t^\infty (|x|+s)^{-1-1/k}|g_s|\,ds .
\]
Indeed integrate first over the earlier parameter using exponential decay in their difference and \((|x|+s)/(|x|+l)\le1+s-l\) for \(0\le l\le s,\ |x|\ge1\). Iteration yields the exponential series with factorial denominators by ordering the integration parameters. This proves convergence, (I6), and uniqueness among bounded solutions of (I7). The integrals and successive approximations are holomorphic in \(x\) on smaller open sectors by local uniform convergence. Differentiation along the ray gives (I4). For each fixed \(\nu\) the solution tends to one with bounded \(v\).

The choices of \(w\) agree on their overlap containing the negative real direction. In fact a solution so normalized on that ray satisfies (I7) there with \(w=-1\), by integration of its equation and boundedness of \(v\). Uniqueness and the identity theorem apply. Finitely many choices with \(\Re w<0\) cover each sector (I5) with fixed margin. The continuation to angular widths larger than \(2\pi\) is on the logarithmic cover, with no claim of equality on different lifts.

## 3. Fast solution and asymptotic determinants

Let
\[
                  M(z)=p(z)^{-1}\exp\!\left(-\int p(z)\,dz\right).
\]
On a fixed lift choose the primitive once, independent of \(\nu\). Writing \(u=M v\) turns (I3) into
\[
     v''+p_* v'+p_* h_{*,\nu}v=0,\qquad
     p_*=-p-2p'/p,\qquad
     p_* h_{*,\nu}=p h_\nu+2(p'/p)^2-p''/p .                    \tag{I8}
\]
The extra term has at most a double pole. Thus \(h_{*,\nu}\) is holomorphic, with the same type of bound as before, since \(p_*\) has order \(k+1\ge2\). Its new leading coordinate is \(-x\). Applying Section 2 gives a normalized solution \(D_\nu\) on \(|\arg x|<3\pi/2-\epsilon_0\). On the overlap with (I5) the pair
\[
                              S_\nu,\quad M D_\nu                \tag{I9}
\]
is a fundamental system. The Wronskian divided by \(\exp(-\int p)\) is constant by the equation and tends to \(-1\) by the two normalized limits, bounded first derivatives for fixed \(\nu\), and \(p'/p^2\to0\). In particular the determinant at an ordinary point of the sector is independent of the energy.

The common sector in the \(x\)-coordinate can be taken of width strictly greater than \(\pi\), containing open directions on either side of \(\Re x=0\). Use, for example, \(-\pi/2+\epsilon_0<\arg x<3\pi/2-\epsilon_0\) with \(\epsilon_0<\pi/4\). There is another overlap around the other imaginary direction, obtained by translating the slow sector by \(-2\pi\). These overlaps and their translates cover all directions. On \(\Re x>\epsilon |x|\), the fixed factor \(M\) decays exponentially because \(\int p=x+o(|x|)\) on each fixed lift.

We need a lower estimate for a nonzero determinant of finitely many normalized solutions on one common overlap. For **fixed** \(\nu\), each \(S_\nu,D_\nu\) has an expansion in powers of \(z\), with remainder after degrees \(0,\ldots,n-1\) bounded by
\[
                            C B^n(n!)^{1/k}|z|^n               \tag{I10}
\]
on smaller closed sectors. The constants here may depend on \(\nu\). The following elementary argument avoids a summability assumption about formal series.

For a normalized solution of (I3) put \(1/p=z^{k+1}a_1(z)\), with \(a_1\) holomorphic. In the formal equation \(u'+h_\nu u+z^{k+1}a_1u''=0\) the constant coefficient of \(u\) is one. In the recursion for the \(n\)-th coefficient \(u_n\), the divisor is \(n\). The terms from \(h_\nu\) use \(u_j\) with \(j\le n-1\) and the second derivative uses \(j(j-1)u_j\) with \(j\le n-k\). Since
\[
                   \frac{j(j-1)}{n}\left(\frac{j!}{n!}\right)^{1/k}
                       \le 1 \quad(0\le j\le n-k),
\]
the geometric coefficient bounds for \(h_\nu,a_1\) prove \(|u_n|\le C B^n(n!)^{1/k}\) by induction, increasing \(B\) to make the two geometric sums together less than one. For the truncation \(U_n\), the residual in the formal equation is analytic and vanishes through degree \(n-2\). On a fixed small disk its supremum is at most \(C B_1^n(n!)^{1/k}\) by the preceding coefficient bounds, absorbing the derivative factors. Dividing out the zero by the maximum modulus principle costs at most another fixed exponential in \(n\). Thus the residual is bounded by \(C B_2^n(n!)^{1/k}|z|^{n-1}\).

The difference of the normalized solution and \(U_n\) satisfies the same integral equations (I7) with zero constant and an added forcing in the first integral bounded by a constant times that residual. Along the chosen rays the residual is bounded by \(C B_3^n(n!)^{1/k}(|x|+t)^{-(n-1)/k}\). The second integral adds an exponent \(1/k\) of decay. The Volterra iterates preserve this bound with the same exponential majorant as in (I6), proving (I10). This applies to \(D_\nu\) by (I8) as well.

Finite sums and products preserve the remainder type (I10). For a product truncate the first factor and, in its term of order \(j<n\), truncate the second at \(n-j\). Use \(j!(n-j)!\le n!\) and absorb the finite sum by increasing \(B\). Consequently a determinant of such functions with zero formal expansion would have exponential decay in \(|x|\) by taking \(n=\lfloor c_0 |z|^{-k}\rfloor\) with \(c_0>0\) small in (I10). It is bounded on the common sector of width greater than \(\pi\) in \(x\). Section 1 implies that it vanishes identically. A nonzero determinant therefore has a first nonzero formal term and is bounded below by a positive constant times a fixed power of \(|z|\) near zero on smaller closed sectors.

## 4. Polynomial dependencies survive the two projections

Use an orthonormal eigenbasis of the reached space. A row operation in this argument acts separately on each eigenfunction solution of (I1). Allow ordinary analytic continuation on the punctured curve, and at any point of the second type in IU allow projection to either summand of (I9) on any one of its overlap sectors. Precisely, if the incoming solution in (I9) is \(A S_\nu+B M D_\nu\), the outputs are \(A S_\nu\) and \(B M D_\nu\). These are solutions of the original eigen-equation and can in turn be continued and projected. The \(M\) factor is kept on the fast output. A row is any fixed finite list of such operations followed by evaluation at an ordinary point. When the input is a heat vector, define each operation by the convergent sum over its eigenfunction inputs as justified next.

For a unit eigenfunction of energy \(\nu\), its initial value and derivative are polynomially bounded in \(1+\nu\) by the smooth spectral estimates on the real strip. On a fixed compact continuation path the equation on \((u,u'/\sqrt{1+\nu})\) costs at most \(C e^{C\sqrt{1+\nu}}\), by integration on finitely many ordinary charts as in [O4](line_analytic_ode.md). These estimates persist on small chart disks along the path. A projection can be evaluated by connecting to a fixed point of arbitrarily small radius on the specified sector. The fundamental matrix and its inverse at that point cost at most \(C_\epsilon e^{\epsilon\nu}\) for every prescribed \(\epsilon>0\) by (I6), (I8) and the energy-independent Wronskian. In this estimate the factor \(M\) at the selected point is just a fixed nonzero scalar. One can then continue back to any fixed ordinary point of the sector. Changing the radius in that computation does not change the projection, by the uniqueness in Section 2 and ordinary continuation. Thus **every fixed finite operation list** costs at most \(C_\epsilon e^{\epsilon\nu}\) on compact terminal charts, for arbitrarily small \(\epsilon>0\), by distributing the allowance among finitely many factors. At a terminal decomposition the same bound applies to the two coefficients and to the normalized solutions on a sufficiently small closed subsector, after removing \(M\) from the fast summand.

For \(K h\) the spectral coefficients include the factor \(e^{-\tau\nu}\). Cauchy–Schwarz and finite heat trace now prove local uniform convergence in ordinary charts, continuity in \(\|h\|_2\), and uniform boundedness near zero on smaller closed subsectors for the two normalized sums. In particular on a fixed overlap the incoming continued heat vector decomposes as
\[
                              S(z)+M(z)D(z) .
\]
The two functions \(S,D\) are bounded on smaller closed subsectors near zero. The estimates can be made on a single smaller sector still of width greater than \(\pi\) in \(x\), with a nonempty interval of exponential decay directions of \(M\).

Suppose heat vectors satisfy a polynomial linear identity \(\sum_i P_i(t)w_i=0\) on the initial curve chart. Ordinary continuation preserves it since \(t\) is single valued. At a projection stage one has
\[
                     \sum_i P_i(t) S_i=-M\sum_i P_i(t)D_i .
\]
The left side has at most polynomial growth in \(x\) on the overlap, and decays exponentially on an interior subinterval where \(M\) does. The same conclusion holds if a coefficient has a finite-order pole there, since only polynomial growth is introduced. Section 1 makes the left side identically zero and hence the right side identically zero. This proves the original identity for either projected collection. By induction it holds after every common finite operation list. In particular the splitting of a heat vector does not depend on a choice of spectral presentation when two presentations give the same germ.

Consequently a matrix of any finite collection of these rows terminating at one ordinary point, tested on any finite list of reached eigenfunctions, has rank at most \(q\). To prove it, test first on \(W\). Every \(q+1\) columns satisfy a common polynomial linear dependence, valid on an initial arc by continuity and then after all the operations just proved. At the terminal point the dependence might have all coefficients zero. Vary the terminal point in a small disk, where all the operations can be followed by ordinary continuation. The minors vanish off the common zeros, hence throughout. Next approximate each heat preimage by \(E\) in \(L^2\). Continuity of the finite rows in that norm passes the minor identities to every heat vector. Each eigenfunction individually is in this range. This proves the asserted bound without claiming that the field rank itself survives closure.

## 5. Meromorphic coefficients and conclusion

Let \(d\le q\) be the maximum rank attained by such matrices on reached eigenfunctions. It is positive by the unit. Choose \(d\) eigenfunctions \(u_1,\ldots,u_d\) and \(d\) rows giving a nonzero determinant at some ordinary point. Transport their germs together to any desired chart. The determinant is still non-identically-zero by analytic continuation. For any further reached eigenfunction \(u\), the coefficient vector of \(u\) in these columns given by Cramer's rule on the chosen minor works on every row terminating on that chart, by maximality. Uniqueness away from isolated zeros makes the coefficients single-valued meromorphic functions on the punctured curve. Indeed simultaneously transporting the chosen rows supplies a valid minor at every chart, and either coefficient vector also satisfies the equations from the other choice. Possible pole orders on compact subsets of the ordinary locus are bounded by the fixed minors alone.

At a puncture of the first type apply the common-monodromy argument of [O, Section 3](line_analytic_ode.md) to the chosen continued rows. For detail, each entry is still an eigenfunction solution at its own energy. The system on \((u,zu')\) has a simple pole with residue independent of \(\nu\), since \(r\) has at most a simple pole. Its monodromy characteristic polynomial is independent of \(\nu\) by transport around a shrinking circle. Adjoin to every row its continuation once about the puncture. A further turn acts on the enlarged columns by one fixed invertible matrix by Cayley–Hamilton. Multiplication on the left by the exponential of minus a matrix logarithm divided by \(2\pi i\), times \(\log z\) in the exponent, makes the columns single valued. The radial coefficient bound \(C(1+\nu |z|)\) for the system written with \(z\partial_z\) gives at most polynomial growth with exponent independent of \(\nu\), for the individual eigenfunction solutions on a finite angular sector. The gauge adds at most a fixed polynomial factor. A nonzero enlarged minor of the fixed columns is therefore meromorphic there, and the coefficient functions have uniformly bounded pole order by that minor.

At a puncture of the second type fix one of the overlaps of (I9) and continue a nonzero minor to it. Decompose **each row** into its two projections, choosing the same local solutions for each occurrence of an energy. Expansion by multilinearity of the determinant shows that some choice of a single projection for every row has non-identically-zero determinant there. These are among the allowed rows, so the same coefficient identities hold for them. Divide each fast row by the common nonzero scalar \(M(z)\). Each entry now is a constant times a normalized solution from Section 3, including in the column for \(u\). The fixed determinant is bounded below by \(c |z|^n\) on smaller closed sectors by (I10) and the wide-sector uniqueness argument. The numerator determinants are bounded there, with constants allowed to depend on \(u\). Thus the single-valued coefficients have at most polynomial growth near zero on that sector, with exponent independent of \(u\). Finitely many such smaller overlapping sectors cover one turn. The coefficients are therefore meromorphic at the puncture, again with a common finite bound on pole orders.

There is now one finite list of possible poles on \(C\), with uniformly bounded orders. A finite chart cover away from the chosen puncture disks suffices since the fixed minors have isolated zeros. The resulting meromorphic coefficient space has finite dimension: principal parts and one ordinary value determine a function by the maximum principle. On an ordinary real strip the identities \(u=\sum c_i u_i\) thus put all reached eigenfunctions in a fixed finite-dimensional space of germs. A finite linear combination of eigenfunctions vanishing there is zero everywhere by applying powers of the local Laplacian, separating the finitely many energies and using unique continuation. But the reached space contains all powers of the nonconstant probe and has a complete eigenbasis. This contradiction proves IU. \(\square\)
