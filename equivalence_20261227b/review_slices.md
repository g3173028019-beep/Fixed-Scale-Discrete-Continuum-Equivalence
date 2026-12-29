# Independent audit and sharpenings of the scalar interval and period criteria

**Verdict.** Both [GI](general_slices_interval.md) and [GP](general_slices_period.md) pass. In GI one can take \(D=1\) for every offending endpoint jet. In GP a short area argument supplies a suitable loop without a density theorem for periodic geodesics. The same trace estimate works on a suitable loop for certain meromorphic arclength differentials.

## 1. The boundary compatibility test

For the regular interval, heat vectors belong to every operator domain by spectral calculus, and the smooth one-dimensional differential expression gives smoothness up to both ends. The endpoint trace is continuous in the graph norm, so the argument with time analyticity in GI is legitimate. After multiplying by the inverse heat decay of the lowest occupied energy, the remaining terms converge to zero in the same graph norm. A nonzero Neumann eigenfunction cannot have zero trace at an end by uniqueness of the regular initial-value problem. This excludes flat heat vectors without any analyticity assumption on the weight.

In the jet calculation a replacement of \(\partial_s^2\) by \(s^b\partial_s\) adds \(b+1\) to the output degree. The least odd total cost is \(2l+1\), achieved uniquely by a single insertion of order \(2l\), including when \(l=0\). With \(m-i\) leading pure second derivatives and \(i+l-1\) trailing ones the coefficient is indeed
\[
       (2m)!\frac{(2i+2l-1)!}{(2i-1)!}.
\]
This proves (GI3) with the indicated negative sign, and the product argument giving (GI4) uses exactly the first possible odd terms.

### A uniform strict inequality

In fact for every \(m\ge1\) and \(l\ge0\),
\[
                      C_{m+1,l}-C_{m,l}< C_{1,l}.             \tag{RI1}
\]
Set \(n=2m,\ j=2l\), and use rising factorials \((q)_j\), with \((q)_0=1\). Then
\[
 C_{m,l}=\frac{\sum_{1\le q\le n,\ q\ {\rm even}}(q)_j}
                    {(n+1)_{j+1}} .
\]
Pair each even summand with its preceding odd summand. Their odd-to-even ratio is
\((q-1)/(q+j-1)\le(n-1)/(n+j-1)\).
The full sum telescopes to \((n)_{j+1}/(j+1)\). Thus
\[
 C_{m,l}\ \ge\
       \frac{n(n+j-1)}{(2n+j-2)(n+j+1)(j+1)} .
\]
Put \(D=(n+j+2)(n+j+3)\). The recurrence of GI gives
\[
 D(C_{m+1,l}-C_{m,l})
            = n+2-(j+1)(2n+j+4)C_{m,l} <2 .
\]
Indeed
\[
 (n+j-1)(2n+j+4)-(2n+j-2)(n+j+1)=2n+4j-2>0 .
\]
Now \(2/D<2/((j+2)(j+3))=C_{1,l}\), proving (RI1).

If \(v\) and \(fv\) are heat vectors, so are \(v-v(0)\) and \(f(v-v(0))\) since \(1,f\) are heat vectors. Unless \(v\) is constant, the first of these has finite positive order \(2m\) and forces (GI4), contradicting (RI1). Consequently for every heat time
\[
        \{v\in\operatorname{ran}K:fv\in\operatorname{ran}K\}
             =\mathbb R1,\qquad
        |B_k(x)|\ge 1+2^{k-1}\quad(k\ge1).                     \tag{RI2}
\]
Over complex scalars replace \(\mathbb R\) by \(\mathbb C\). The row argument needs only [LS](line.tex)'s two-copy integrability estimate and the pointwise identities at finite rows. There is no use of a globally bounded atomic multiplier. The first increase from dimension one follows from the nullity of level sets, and each subsequent \(d_k-1\) doubles. For the other case in GI, even reflection of a positive density with all odd jets zero gives a smooth circle density. Reflection of the solution follows from uniqueness at a Neumann initial point. The warped torus in [GS](general_slices_product.md) therefore supplies a closed smooth presentation of the scalar records.

## 2. Compact arclength and spectral isolation

The hypotheses of GP match [MS](general_metric_scalar.md) and the count in [MP](general_metric_period.md) Section 2. In particular the density satisfies \((ab)'=-\lambda t b\). A simple endpoint zero of \(a\) gives a power \(-1-\lambda t_\pm/a'(t_\pm)>-1\) for \(b\), times a smooth positive factor. The Jacobi comparisons of both norms and forms apply. The integration by parts against a comparison polynomial is justified by boundedness of a finite sum of smooth ambient eigenfunctions and vanishing of the comparison flux. The resulting \(O(\sqrt{1+E})\) upper count includes multiplicities. No assumption of connected fibers is needed.

The cited [Vorobets statement of Masur's theorem, Theorem 1.1(b)](https://people.tamu.edu/~yvorobets/Research/period1.pdf#page=2) does give density of periodic directions on a translation surface without removable singular points. Apply it with only the actual zeros of \(\omega\) marked, then translate within the regular cylinder to avoid the extra finite exceptional set. The nonsingular torus case is elementary.

With \(z=\int\omega\) the sign in \(B=(\lambda t+t'')/t'\) follows by differentiating \(v(t(z))\) twice. The substitution \(v=\exp(\frac12\int B)\,w\) gives potential \(B^2/4-B'/2\). The initial and terminal first-jet changes agree up to the same scalar \(c=\exp(\frac12\int B\,dz)\) for every energy. The connecting path acts by conjugation. Hence \(M_\nu=c^{-1}S_\nu\) has determinant one and trace \(d_\nu\). On the straight segment \(\Im(k\Omega)>0\) eventually throughout the fixed strip. Variation of constants in \((w,w'/k)\) gives the uniform \(O(1/|k|)\) remainder after multiplication by \(e^{ik\Omega}\). Cauchy's estimate on a disk of fixed radius inside the strip controls the derivative of that remainder on the positive real axis. Thus \(\partial_k\log |d_{k^2}|=\Im\Omega+O(1/k)\), giving eventual strict separation from all other traces.

For each fixed loop count \(r\), the normal convergence argument is valid on the whole lifted finite path. Combining \(c^{-r}\) times the forward relation with \(c^r\) times the reversed one acts on each eigencomponent by \(M_\nu^r+M_\nu^{-r}\), the scalar polynomial with recurrence \(P_0=2,\ P_1=X,\ P_{r+1}=XP_r-P_{r-1}\). These span all polynomials. The subtraction of the two continued heat expansions is legitimate because \(t\) is single valued, and no multiplication is applied inside the individual second-order transfer matrices.

For each isolated high index \(j\), \(\inf_{i\ne j}|d_{\nu_j}-d_{\nu_i}|>0\) by divergence and separation. Repetitions among the other low traces do not affect the product interpolant. For \(n>m\), each numerator in the product is bounded by \(C e^{C\sqrt{1+\nu_n}}\), so \(m\le C_0\sqrt{1+\nu_n}\) gives a bound
\[
                 \exp(C_1(1+\nu_n)+C_j\sqrt{1+\nu_n})
\]
with \(C_1\) independent of \(j\). Polynomial jet losses on the initial subarc are harmless. For each fixed \(j\) the tail vanishes by Cauchy–Schwarz at any \(T>C_1\). This argument does not exchange a limit in the degree with a limit in the number of circuits. It uses normal continuation separately for each finite polynomial. As in [the metric review](review_metric.md), every isolated high component must vanish. Indeed \(t v_j=w_j\) gives \(2a v_j'=\lambda t v_j\) first on the arc and then throughout the interior by analyticity. The only solutions are multiples of \((ab)^{-1/2}\), which cannot be nonzero since \(ab\to0\) at either end and \(v_j\) is bounded. This also removes the possible single exceptional energy of the first-order argument.

For \(T=m\tau>C_1\) the reached space is unchanged, since the polynomials in \(t\) are dense in it at every positive heat time. Restriction to multiples of \(m\) uses only allowed observations. The explicit bound from [HA](lead_analytic.md) is \(|B_{m(D+k)}(x)|\ge D+2^k\) with \(D=\dim\mathcal D_1(T)\), and monotonicity fills the intermediate radii. It also holds with the absolute integrability hypothesis of LS by its finite-row proof.

## 3. A direct loop proof and a meromorphic extension

The high-frequency trace estimate only needs a piecewise smooth regular loop, away from the finite exceptional set, on which the imaginary part of the developed arclength increases with derivative bounded below by a positive constant on each piece, in a parametrization with bounded speed. Such a loop always exists in GP.

Take a small horizontal segment \(I\) inside a regular translation rectangle avoiding the exceptional points. Almost every point of \(I\) admits upward vertical continuation for all positive times avoiding these points. Indeed a finite-time obstruction must converge to a forbidden point by compactness in the completed flat metric. At a zero of order \(q\) there are \(q+1\) incoming vertical rays in the local primitive coordinate, and at a regular point there is one. Each backward ray meets the transverse segment in at most countably many points by local transversality. If no vertical segment starting on \(I\) returned to \(I\) at a positive time, the forward flow tube from these good points up to time \(H\) would be injective by uniqueness of the vertical flow. Its area would be \(H|I|\) by the translation charts. This contradicts finiteness of the flat area for large \(H\). A returning segment may thus be chosen with no forbidden point on it. Stop just before its return, inside the initial rectangle, and join that point to the start by a straight segment in the rectangle. This closes the loop with strictly positive imaginary speed on both pieces.

For clarity, along this loop let \(z(r)\) denote developed arclength. For \(|\Im k|\le1\) and \(\Re k\) large, \(\Im(k z(r))\) is increasing. The free transfer from \(r_1\) to \(r_2\) has norm at most \(C\exp(\Im(k(z(r_2)-z(r_1))))\), and the perturbation has norm at most \(C|z'(r)|/|k|\). Dividing the variation-of-constants inequality by the accumulated exponential and integrating gives the same relative \(O(1/|k|)\) error as for a straight line. At a corner the unknown is the derivative with respect to \(z\), so no change-of-direction matrix occurs. This proves the GP trace estimate without an external geodesic existence theorem.

The same loop criterion extends GP to a meromorphic \(\omega\) with a simple pole of residue \(r\) satisfying \(\Re r\ne0\), subject to the same physical scalar and compact meromorphic \(t\) hypotheses. On a small circle \(\zeta=\epsilon e^{i\theta}\) about that pole one has \(dz/d\theta=ir+O(\epsilon)\). Choose orientation so \(\Im(dz/d\theta)>0\). All other exceptional points are avoided for small \(\epsilon\), and the conjugating path can be chosen in their complement. The potential need only be bounded on this fixed circle. The proof above and the spectral argument apply verbatim.

## 4. The genus-two example

The six simple branch points give genus two. At infinity \(dx/y\) has order one, and at a branch point the square-root parameter makes it regular and nonzero. The signs \(P>0\) on \((2,3)\) and \(P<0\) on \((3,4)\) are correct. The second-order equation \(x''=P'(x)/2\) supplies the unique nonconstant branch with the indicated initial values. At either physical endpoint,
\[
             A'(F_\pm)=m x_\pm^{m-1}P'(x_\pm).
\]
The chosen \(\lambda,c\) give precisely \(\lambda(F_\pm-c)+A'(F_\pm)/2=0\), so the logarithmic derivative of the density is analytic and odd at both ends. The shifted \(t\) has one interior zero and is strictly increasing there. The vanishing orders at \(x=0\) and at the two infinities are respectively \(2m-2\) and \(2m-4\) for the two speed expressions of MS, both at least the local coordinate order \(m\) when \(m\ge4\). All other branches have ordinary nonzero values or simple zeros as functions of \(t\). Thus neither low-order branch test applies, while the compact-period argument does.
