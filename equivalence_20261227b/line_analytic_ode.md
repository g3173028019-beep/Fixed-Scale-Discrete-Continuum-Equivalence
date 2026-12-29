# Complex continuation excludes regular-singular one-variable models at linear growth

Use [Theorem L](lead_line.md) at a fixed positive time \(\tau\), with connected support and finite \(\liminf_R |B_R(o)|/R=c_o\). Write \(E\) for the real span of the reached rows \(h_x\), \(K=e^{-\tau\Delta}\) and \(W=KE\). The proof uses only two consequences of the geometric and row arguments. First, for a nonconstant observed eigenfunction \(f\), all smooth reached eigenfunctions depend locally on \(t=f\) on any one connected regular strip. Second, \(W\) has finite rank \(q\le\lfloor c_o\rfloor\) over \(\mathbb R(f)\). The vector space on the source is infinite dimensional because it contains every polynomial in \(f\). We use complexification below.

**Theorem O.** On one such strip suppose \(a(t)=|df|^2\) is a branch of a meromorphic function on a compact connected Riemann surface \(C\) carrying a nonconstant meromorphic \(t\). This means that one real subinterval of regular values lifts to an ordinary unramified chart of the curve and gives the specified branch. Write \(\lambda\) for the energy of \(f\). Continue the equation
\[
           u_{tt}-\frac{\lambda t}{a(t)}u_t
                                 +\frac{\nu}{a(t)}u=0            \tag{O1}
\]
of a reached energy \(\nu\) onto \(C\). In a local holomorphic parameter \(z\), denote its coefficients by
\[
        u''+p\,u'+\nu r\,u=0,\qquad
        p=-\frac{t''}{t'}-\frac{\lambda t\,t'}{a},
                   \qquad r=\frac{(t')^2}{a}.                  \tag{O2}
\]
If \(p,r\) have poles of order at most one everywhere, the linear liminf is impossible. More generally, at any regular singular point with
\[
       p=p_{-1}/z+O(1),\qquad r=r_{-2}/z^2+O(1/z),
\]
the unordered pair, counted with multiplicity,
\[
        \{\exp(2\pi i\zeta):\
                 \zeta^2+(p_{-1}-1)\zeta+\nu r_{-2}=0\}          \tag{O3}
\]
can take at most \(q\) distinct values as \(\nu\) ranges over the reached spectrum. If the linear liminf holds, at least one singularity must fail the simple-pole condition. Pole orders in the statement are in ordinary local coordinates on the compact curve, including above infinity and at ramification. In particular the condition does not require that the curve have genus zero.

**Immediate example.** If on just one strip \(a(t)\) is rational, with simple finite zeros and growth at infinity of order at least three, the linear liminf is impossible. Use the sphere of the \(t\)-variable. At finite poles of \(a\), both coefficients of (O1) are regular. At its finite zeros both have at most simple poles. At infinity take \(z=1/t\), giving
\[
          p=2/z+\lambda/(z^3 a(1/z)),\qquad
          r=1/(z^4 a(1/z)).
\]
Thus every squarefree polynomial \(a\) of degree at least three is excluded. In particular the analytic scalar examples with \(a(X)=(1-X^2)(1+cX^2)\), \(c>0\), in [LF](five_line_positive.md) fit on a line through five insertions and cannot fit there at all orders. With two simple endpoint zeros, a quadratic interval coefficient gives the affine Jacobi case already excluded on a separated bounded-jump line by [Theorem J](../dimensions_20261227/intrinsic_jacobi.md). The latter argument uses a uniform growth bound.

## 1. A finite rank on every list of continuation branches

The coefficients (O2) follow from \(\Delta u=-a(t)u_{tt}+\lambda t u_t\). Changing holomorphic coordinates multiplies \(r\) by the square of the coordinate derivative, and changes \(p\) by a coordinate differential factor and a holomorphic logarithmic derivative. Thus the pole assumptions are intrinsic under ordinary coordinate changes. Delete a finite set \(\Sigma\) containing all the singularities of (O2) and any exceptional points of the meromorphic coordinates. The latter set is finite because the data are meromorphic on the compact curve. Write \(C^*=C\setminus\Sigma\) and choose a base point on the given regular strip in \(C^*\).

**Continuation of heat vectors.** Each reached eigenfunction restricts to a solution of (O1) on the chart and hence has analytic continuation along every path in \(C^*\) from the base point, on its universal covering. A normalized eigenfunction of energy \(\nu\) has initial value and first derivative bounded by a polynomial in \(1+\nu\) by elliptic estimates on the original compact manifold and the fixed choice of regular chart. On a compact path segment away from the punctures the system for \((u,u'/\sqrt{1+\nu})\) has coefficient norm at most \(C\sqrt{1+\nu}\). Integration, using finitely many charts, bounds the continued solution and first derivative by
\[
                     C(1+\nu)^A e^{C\sqrt{1+\nu}}              \tag{O4}
\]
on a neighborhood of the lifted path. Finite coverings of compact subsets of the universal covering give the same estimate there with different constants. Expand \(K h\) in a smooth reached eigenbasis. The factor \(e^{-\tau\nu}\), Cauchy–Schwarz and polynomial spectral counting give locally uniform convergence of the continued series, and continuous dependence on \(h\) in \(L^2\). The series gives the actual restriction to the real strip by smooth heat convergence. A heat vector restricting to zero on an open arc is zero globally. Indeed it vanishes on an open set of the manifold, and all its Laplacian powers vanish there by locality. Heat-time analyticity followed by spectral isolation of the lowest surviving level and unique continuation proves the assertion as in [CG, Section 3](../dimensions_20261227/curvature_growth.md).

For any finite list of heat vectors \(w_i\) with \(L^2\) preimages and any finite list of continuation paths from the base to one ordinary point \(z\), assemble a matrix with one row per path and one column per vector, using the continued values at \(z\). Then
\[
                   \operatorname{rank}(w_i^{\,\gamma}(z))_{\gamma,i}
                                                  \le q .       \tag{O5}
\]
First take \(w_i\in W\). Every \(q+1\) of them have a linear dependence with coefficients polynomial in \(t\), not all zero, by the field-rank estimate and clearing denominators. On the initial arc the identity holds everywhere by continuity and full support on the strip. It continues to every sheet with the **same** coefficients, since \(t\) is single valued on the curve. Every corresponding minor vanishes off the finite common zeros of the coefficients and hence everywhere by analyticity. Next approximate the \(L^2\) preimage of each vector by elements of \(E\), whose span is dense. Estimate (O4) gives entrywise convergence, and the finite minor identities pass to the limit. This step does not assert that the algebraic rank over rational functions survives Hilbert-space closure. It transports only the rank of these finite evaluation matrices. In particular (O5) applies to all reached eigenfunctions.

## 2. Local monodromy restrictions

At a regular singular point take \(Y=(u,zu')^{\mathsf T}\). Its equation is
\[
       zY'=A_\nu(z)Y,\qquad
        A_\nu(z)=
           \begin{pmatrix}0&1\\-\nu z^2r&1-zp\end{pmatrix}.   \tag{O6}
\]
The coefficient matrix is holomorphic at zero. Around a circle of radius \(b\) the angular equation has coefficient \(iA_\nu(be^{i\theta})\). Its fundamental matrix after one circuit converges to \(\exp(2\pi i A_\nu(0))\) as \(b\downarrow0\) for each fixed \(\nu\), by the integral equation for the fundamental matrix. The monodromy matrices at different radii are conjugate by radial continuation. Their common characteristic polynomial consequently has roots (O3). This argument also covers repeated indicial roots and logarithmic solutions. In particular the determinant is the same nonzero number \(\exp(2\pi i(1-p_{-1}))\) for every energy.

If more than \(q\) different pairs occur, choose \(q+1\) energies with distinct pairs and one nonzero reached eigenfunction at each. The corresponding monic quadratics are pairwise relatively prime, because one common root and the fixed determinant would give the same pair. Continue these eigenfunctions to a common punctured chart and evaluate at a point where no initial value is zero. Such points exist since each branch is a nonzero analytic solution. For each function take its scalar sequence of values after \(j\) turns around that puncture, \(j\ge0\). Its monodromy quadratic annihilates this sequence under forward shift by Cayley–Hamilton. The sequences are linearly independent. Indeed applying the product of all the other quadratics to a purported relation isolates each chosen sequence and acts invertibly on its shift-cyclic span by Bézout's identity. A finite truncation already has rank \(q+1\), contradicting (O5). This proves the stated monodromy bound.

## 3. Simple poles everywhere give finite-dimensionality

Suppose \(p,r\) have at most simple poles. In (O6) the matrix \(A_\nu(0)\), hence the full monodromy characteristic polynomial, is independent of \(\nu\). Around each puncture every scalar branch of every reached heat vector satisfies the same second-order recurrence in the number of circuits. For eigenfunctions this follows from (O6), and for heat vectors it follows by summation on the finitely many paths involved in any one recurrence. There is no assertion that a heat vector solves a fixed second-order differential equation.

The branches also have a uniform polynomial growth order at each puncture. In a sufficiently small disk
\[
                    \|A_\nu(z)\|\le C(1+\nu|z|)
\]
because \(r\) has at worst a simple pole. Choose an outer radius \(b>0\) in the disk so small that \(Cb<\tau/2\). On any fixed lifted angular interval of finite length, the values on the outer circle satisfy (O4). Radial integration from \(b\) to \(|z|\) now bounds each normalized eigenfunction by
\[
           C_b(1+\nu)^A e^{C_b\sqrt{1+\nu}}
                         (b/|z|)^C e^{Cb\nu}.
\]
The heat factor pays the last exponential uniformly. Thus on each such sector \(|w(z)|\le C_w |z|^{-C}\) for any reached heat vector \(w\), with exponent independent of \(w\). This estimate concerns analytic continuation of fixed smooth heat vectors, with the same \(\tau\) throughout.

Take \(r_0\) to be the maximal attainable rank in (O5), allowing all finite branch lists, all reached heat vectors and all ordinary points. It is a positive integer at most \(q\). Fix \(r_0\) vectors \(w_1,\ldots,w_{r_0}\) and \(r_0\) branches giving a nonzero minor somewhere. On that chart the continuation values of any heat vector \(w\) are uniquely expressible in those columns wherever the minor is nonzero, with meromorphic coefficients \(c_i\) by Cramer's rule. The same coefficients work for **every** other branch terminating on the chart by maximality of the rank. Continuing the original minor along any path produces a non-identically-zero minor on the new chart. The resulting coefficients are independent of the chosen path, since either set of coefficients solves all branch equations and a nonzero minor gives uniqueness off its isolated zero set. Thus the \(c_i\) are single-valued meromorphic functions on \(C^*\). Their possible pole orders on compact subsets there are bounded in terms of the fixed minors alone.

To control these coefficients at a puncture, transport the chosen branch list to a cut disk. For each branch include also its continuation once around the puncture, giving \(2r_0\) rows. For every heat vector this column transforms on a further turn by one fixed invertible matrix \(M\), the direct sum of \(r_0\) copies of the two-dimensional companion matrix of the common recurrence. Take a complex matrix \(D\) with \(\exp(2\pi iD)=M\), obtainable blockwise by the logarithm on Jordan blocks of nonzero eigenvalues. Left-multiplication of every column by
\[
                              \exp(-D\log z)
\]
makes it single valued on the punctured disk. On a fundamental angular sector the gauge has at most polynomial growth by the matrix exponential norm estimate. Together with the preceding sector estimate this gives meromorphic extensions of all transformed entries, with uniformly bounded pole orders independent of the input vector. The transformation is invertible away from zero. Some \(r_0\)-row minor of the transformed fixed columns is therefore non-identically zero. The same coefficient identities hold, since every row was included in the original branch equations. Applying Cramer's rule to this meromorphic minor bounds the pole orders of each \(c_i\) at the puncture by a fixed finite number, even if the minor vanishes at zero.

Consequently all the \(c_i\) belong to a single finite-dimensional space of meromorphic functions on \(C\). Indeed finitely many allowed poles with uniformly bounded orders suffice by compactness and the fixed minors, and principal parts together with one ordinary value determine such a function by the maximum principle. Restricting \(w=\sum_i c_i w_i\) to the initial arc then confines every reached heat vector to a finite-dimensional space, by injectivity of restriction. This is impossible because the reached space contains infinitely many independent vectors and \(K\) is injective. This proves Theorem O. \(\square\)

## 4. Repeated complete first level forces the ordinary flat circle

**Theorem OR.** Under Theorem L, if the complete first positive level has multiplicity two and is observed, the reached geometry is a circle with constant density and its full first phase pair. In particular **no separated bounded-jump line** can realize the complete band at all orders when the first positive eigenvalue is multiple. The last exclusion uses [C6](../reconstruction_20261226/dimension_count_flat.md) for the flat circle. Multiplicity greater than two is already excluded by Theorem L.

**Proof.** By [RQ and its first-level consequences](review_lead_line.md) the effective base is an analytic circle of length \(L_0\) with positive analytic density \(j\), and the reached space is the entire basic \(L^2\) on it. Write \(F,G\) for two independent first eigenfunctions of common energy \(\lambda\). They are real analytic and satisfy one nonzero polynomial relation by (RL8), or by [CG](../dimensions_20261227/curvature_growth.md). Their Wronskian in arclength is nowhere zero by the eigen-equation. In particular \(G\) is algebraic over \(\mathbb C(F)\).

Use the connected compact curve of a branch of these functions. For completeness, take the irreducible polynomial of \(G\) over \(\mathbb C(F)\), remove from the sphere of \(F\) the finitely many poles of its coefficients, zeros of its discriminant and infinity, and take the connected component of the unramified root covering containing a selected ordinary arc. At each removed point the covering over a small punctured disk is a union of finite cyclic coverings. This follows by the cycle decomposition of its monodromy permutation, or by lifting from the logarithm coordinate. Each component is a punctured disk in a coordinate whose suitable power is the base coordinate. Fill in its origin. The roots have at most a pole there, by the polynomial root bound for monic equations with meromorphic coefficients. This gives the required compact connected Riemann surface with \(F,G\) meromorphic. Choose the initial arc with \(F'\ne0\).

In any ordinary complex coordinate \(z\) write \(W_0=FG'-GF'\). The coefficient functions in (O2) can now be constructed directly on this curve:
\[
              p=-W_0'/W_0,\qquad
              r=\frac{F'G''-G'F''}{\lambda W_0}.               \tag{O7}
\]
On the initial real arc these are exactly the coefficients shared by all reached eigenfunctions at their respective energies. Indeed the two first eigen-equations determine \(p,\lambda r\) uniquely, and in arclength they have \(p=j'/j,\ r=1\). In particular \(a=(F')^2/r\) is meromorphic and is the squared gradient of \(F\) on the arc. The formulas are invariant under an invertible **linear** change of the two solutions.

At any point choose a local parameter \(z\) vanishing there. By an invertible constant linear change take the orders of \(F,G\) to be distinct integers \(a_1<a_2\), allowing negative orders for poles and zero for an ordinary nonzero value. If the orders were equal, subtract a multiple to cancel the leading term in one function. The difference cannot vanish identically by independence. Formula (O7) gives
\[
      p_{-1}=1-a_1-a_2,\qquad r_{-2}=a_1a_2/\lambda .          \tag{O8}
\]
Indeed the leading Wronskian coefficient is the product of the leading function coefficients times \(a_2-a_1\), at order \(a_1+a_2-1\). The numerator for \(r\) starts at order at least \(a_1+a_2-3\) with the additional factor \(a_1a_2\). Thus \(p\) has at most a simple pole and \(r\) at most a double pole, including when one order is zero.

By Theorem O some double pole is required. If \(a_1a_2>0\) there, the roots of (O3) have imaginary parts growing unboundedly in absolute value as \(\nu\to\infty\). This contradicts the finite list of monodromy pairs. Hence at the selected double pole \(a_1a_2<0\). Put \(c=(a_1+a_2)/2,\ \gamma=|a_1a_2|/\lambda>0\). The roots are
\[
                         c\pm\sqrt{c^2+\gamma\nu}.
\]
Consequently the fractional parts of \(\sqrt{c^2+\gamma\nu}\) belong to a finite set over the entire reached spectrum.

Here a one-term refinement of the circle eigenvalue asymptotic is decisive. Conjugating by \(\psi=\sqrt j\) gives the periodic operator \(-\partial_s^2+V\) with \(V=\psi''/\psi\). Put \(\omega=2\pi/L_0\). For both levels belonging to the large integer \(n\) one has
\[
     \nu_{n,\pm}=\omega^2 n^2+\overline V+o(1),\qquad
              \overline V=L_0^{-1}\int_0^{L_0}(\psi'/\psi)^2\,ds
                          \ge0 .                                \tag{O9}
\]
To see this, first use min–max to bound the displacement from the two free levels by \(\|V\|_\infty\), so the clusters are separated for large \(n\). For a normalized perturbed eigenfunction the norm of its component off the two free modes \(\pm n\) is \(O(1/n)\) by projecting its equation there and inverting the free shifted operator. On the two modes the compression of \(V\) has diagonal entries \(\overline V\) by integration by parts, and off-diagonal entries the Fourier coefficients at \(\pm2n\), tending to zero. Projecting the equation to those two modes proves (O9).

For either choice of the branch at every large \(n\), write
\[
               x_n=\sqrt{c^2+\gamma\nu_{n,\pm}}
                     =\sqrt\gamma\,\omega n+O(1/n).
\]
The differences \(x_{n+1}-x_n\) belong to a fixed finite union of translates of the integers and converge to \(\sqrt\gamma\,\omega\). They therefore equal that constant eventually. Since the additive error tends to zero, \(x_n=\sqrt\gamma\,\omega n\) exactly for all large \(n\). It follows that \(\overline V=-c^2/\gamma\le0\). By (O9), \(c=0\) and \(\psi\) is constant. This proves the flat circle assertion. Its complete first eigenspace contains the sine and cosine of one fundamental phase, exactly the rank-one input of C6. A separated line with bounded jumps has the forbidden uniform linear growth. \(\square\)

As an elementary check, a noncentral elliptical joint first image can be transformed linearly to \((F,G)=(a+\cos\theta,\sin\theta)\) with \(0<a<1\). The radial component of the eigen-equation gives \((\theta')^2=\lambda(1+a\cos\theta)\) in arclength. Thus \(|dF|^2=\lambda(1-(F-a)^2)(1+a(F-a))\), a squarefree cubic. This special case is already excluded directly by Theorem O. The compact-curve proof includes all algebraic ovals, regardless of degree.
