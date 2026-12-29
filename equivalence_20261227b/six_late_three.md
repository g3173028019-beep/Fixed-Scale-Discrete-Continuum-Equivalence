# A sharp jump from one dimension to three at six observations

## 1. The result

**Theorem SG6.** In every smooth dimension \(d\ge2\), including four, there is a closed connected smooth probability-volume manifold with simple first positive energy and a complete first band for which the least positive separated Euclidean dimension with bounded jumps is
\[
\begin{array}{c|c}
      \text{words allowed}& n_{\min}\\ \hline
     \text{through five}&1\\
     \text{through six or seven}&3\\
     \text{through eight and beyond}&\infty .
\end{array}
\]
Every wait is a strictly positive integer at one fixed heat step. The comparisons have bounded observed functions, one unital first-band identification, a reversible step and the entire prescribed cutoff. The positive constructions are positive semidefinite. Through four insertions infinitely many sites are already necessary. The conclusion holds at every sufficiently long fixed step on the constructed metric, or at any given positive step after a constant rescaling of the metric, and for any specified positive separation.

In fact the lower bound through six below excludes a graph with a root whose support ball has \(O(R^s)\) sites for any \(s\le2\). The example has a noncyclic square on the reached space. The argument separates the parity sectors at the order where multiplication after propagation is known on one side only.

We first specify the scalar quotient and use a spectral-window statement proved in [the packet calculation](six_late_packets.md). Section 4 gives the matching three-dimensional realization by extending the exact local construction of [SL](six_late_plane.md). The latter is also used for a different analytic example with minimum two at six.

## 2. A smooth scalar family

On the coordinate circle of period \(2\pi\), write \(x\) for the coordinate, \(f_0(x)=\sin x\). Let \(b(x)\) be real, even and \(\pi\)-periodic. Use a small open ball about zero in the Banach algebra
\[
                 \|b\|_{\mathcal B}=
                      \sum_{n\in\mathbb Z} |\widehat b(n)|e^{\sqrt{|n|}} .
\]
The Fourier coefficients refer to the period \(2\pi\). Products are bounded in this norm by subadditivity of the square root. Trigonometric polynomials with the given symmetries are dense, and the space embeds continuously into every fixed smooth norm. Take the ball so small that \(a=1+\cos^2 x\,b(x)>1/2\) and inverses and the square root of \(a\) are given by convergent series in the algebra.

Define the radial operator and its mass density by
\[
  L_b=-a(x)\partial_x^2-\sin x\cos x\, b(x)\partial_x
             =-m^{-1}\partial_x(m a\partial_x),\qquad
            (\log (ma))'=\sin x\cos x\, b(x)/a(x).
                                                                  \tag{G1}
\]
The right side is odd and \(\pi\)-periodic, so \(m\) is positive, even and \(\pi\)-periodic. Normalize to probability on \([-\pi/2,\pi/2]\), with Neumann endpoints. The sign in (G1) gives \(L_b f_0=f_0\). The normalized \(f=f_0/\|f_0\|_2\) is the first positive mode by its single interior zero. All eigenvalues are simple. Every eigenfunction has definite parity, alternating from the even constant to the first odd mode and so on.

For an unweighted smooth realization use the free quotient of this coordinate circle times a \((d-1)\)-torus, by \(x\mapsto\pi-x\) together with a half turn of the first torus angle. Give it the metric
\[
           a^{-1}dx^2+\delta^2(m\sqrt a)^{2/(d-1)}
                                             \sum_\nu d\theta_\nu^2 .
\]
The density on the covering space is proportional to \(m\). The radial sector is precisely the specified interval problem. A single sufficiently small \(\delta>0\) puts every nonconstant fiber mode above energy 1, so the complete first band is \(1,f\).

The following three assertions hold simultaneously on a residual subset of the ball.
 
1. The square has nonzero coefficients on every even eigenline.
2. If \(v\in\operatorname{ran}e^{-\tau L_b}\) is nonconstant then \(fv\) is not in that range, for every \(\tau>0\).
3. For any fixed list \(e_1,\ldots,e_l\) of the first \(l\) positive-energy even eigenfunctions, there are positive constants \(A,c\) and arbitrarily large integers \(N\) with at least \(\lfloor N/\log N\rfloor\) disjoint intervals in \([c N^2,c^{-1}N^2]\), mutually separated by at least \(cN\), on each of which
\[
       \inf_{\|v\|_2=1,\ v\in\operatorname{span}\{e_1,\ldots,e_l\}}
                      \|\mathbf1_I(L_b)(fv)\|_2\ge e^{-A\sqrt N}.
                                                                  \tag{G2}
\]
Only the odd projections occur in (G2).

For the first assertion, along any real affine segment in the ball the simple radial eigenfunctions and their projections depend locally real analytically on the parameter. This follows by the resolvent contour on the fixed Neumann domain, or by the ordinary separated initial-value equation and simplicity. The square of each coefficient is thus real analytic along the whole segment. Take the reference \(b=-c_0/(1+c_0)\) with \(c_0>0\) small. In the variable \(X=\sin x\), the coefficient of \(-\partial_X^2\) is then \((1-X^2)(1+c_0 X^2)/(1+c_0)\), and the first-order coefficient is \(X\). The polynomial degree argument of (S1) in SL gives nonzero projection on every even line. This proves open density for each coefficient, by joining any point to that reference and using the identity theorem. The other assertions are proved in the packet calculation.

## 3. Why two dimensions fail at six

Use the radial Hilbert space \(\mathcal H=\mathcal E\oplus\mathcal O\) of even and odd functions, with \(\mathcal E\) including the unit. Put \(K=e^{-\tau L_b}\). Assertion 1 gives the closed pair space \(\mathcal R_2=\mathcal E\oplus\mathbb R f\) by spectral calculus on the positive powers of the square. Since multiplication by \(f\) has dense range from \(\mathcal E\) to \(\mathcal O\), the closed triple space \(\mathcal R_3=\mathcal H\). The finite-rank compression criterion [LF](five_line_positive.md) supplies the line through five, and the pair rank excludes finite sites at four.

If a comparison with bounded \(g\) matches through six, Gram pairing of propagated halves of length up to three gives an isometry \(U:\mathcal H\to L^2(\pi)\), with
\[
                 PU=UK,\qquad P M_g U|_{\mathcal R_2}
                                     = U K M_f|_{\mathcal R_2}.    \tag{G3}
\]
Indeed the pairings are measured by reversing one word and adding the two outermost free waits. Shifting an outer wait or prepending a letter and propagating once gives the indicated identities on the spans, then on their closures. The last identity makes no assertion on general odd inputs.

For each site \(x\) put \(h_x=U^*(\mathbf1_x/\sqrt{\pi_x})\). At any fixed root let \(E_R,O_R\) be the spans of the even and odd projections of the rows in the radius-\(R\) support ball. By the adjoints of (G3),
\[
        K E_R\subset E_{R+1},\qquad K O_R\subset O_{R+1},\qquad
                                f K O_R\subset E_{R+1}.         \tag{G4}
\]
For the third inclusion test against even inputs and use the parity exchange. Just as in [the pole proof](six_late_poles.md), the spaces \(K^a f K O_R\) for \(0\le a\le R\) form a direct sum by assertion 2. A nontrivial relation divided by the smallest power of \(K\) would give \(fK v\in\operatorname{ran}K\) for some nonzero odd \(v\). Consequently
\[
                      (R+1)\dim O_R\le\dim E_{2R+1}
                                           \le |B_{2R+1}|.     \tag{G5}
\]

Suppose \(|B_R|=O((1+R)^2)\), so \(\dim O_R\le C(1+R)\). For each fixed positive even eigenfunction \(e_i\) the vector \(Ue_i\) has exponentially small \(L^2\) tail outside \(B_R\). In fact the upper spectral gap gives exponentially small stationary mass there by the lazy-step argument of [F5](five_lower.md). With \(b_i\) the multiplier and \(a_i=\langle f^2,e_i\rangle\ne0\), use
\[
          p_j(t)=\frac{t}{b_i a_i}\left(1-\frac{(t-b_i)^2}{4}\right)^j .
\]
Then \(p_j(P)g^2=Up_j(K)f^2\) approximates \(Ue_i\) exponentially in \(j\) in \(L^2\), and its supremum norm is at most \(C_i 2^j\). The equality follows from the positive pair powers. Choose \(j\) a sufficiently small fixed positive multiple of \(R\), rounded down.

By injectivity of \(K\), (G3) gives \(U^*M_g U e_i=f e_i\). Hence \(y_i=f e_i\) has approximants \(y_{i,R}=\Pi_{\mathcal O}U^*\mathbf1_{B_R} M_g U e_i\in O_R\) with error \(C_i e^{-c_i R}\). Choose \(l>3C\) fixed. Since the \(l(R+1)\) vectors \(K^a y_{i,R}\), \(0\le a\le R,\ 1\le i\le l\), lie in \(O_{2R}\), there are polynomials \(p_i\) of degree at most \(R\), not all zero, such that
\[
                            \sum_i p_i(K)y_{i,R}=0.             \tag{G6}
\]
At each multiplier \(t\) the coefficient vector of the \(y_{i,R}\) on any eigenline there is perpendicular to \(p(t)=(p_i(t))_i\).

For a successful \(N\) of (G2), take \(R=\lceil C'\sqrt N\rceil\) with \(C'\) so large that all approximation errors are \(o(e^{-A\sqrt N})\). Write \(p(t)=\sum_{a=0}^R v_a t^a\). In the variable \(\log t\) the upper envelope of \(\log\|v_a\|+a\log t\), excluding zero coefficients, has at most \(R\) breakpoints. Discard projected intervals meeting the distance \(D=(A+1)\sqrt N\) neighborhood of a breakpoint. Each costs at most one interval since their gaps are at least \(c\tau N\), so some interval survives. On it the same term dominates all others with ratios at most \(e^{-D|a-a_*|}\) for the term of degree \(a\ne a_*\), by comparing the lines also at the two shifted arguments \(\log t\pm D\). Thus \(p(t)\ne0\) there and its unit direction stays within \(O(e^{-D})\) of a fixed unit vector \(u\). Equation (G6), followed by summation of squared coefficients, gives
\[
        \left\|\mathbf1_I(L_b)\sum_i u_i y_{i,R}\right\|_2
               \le C'' e^{-D}\left(\sum_i\|y_{i,R}\|_2^2\right)^{1/2}.
\]
This contradicts (G2). Since a separated bounded-jump plane has quadratic growth, its exclusion at six and seven follows.

Through eight, pairing halves through four gives (G3) on the whole triple space, hence on every radial input. The same growth argument as for SL gives \(\dim D_{R+1}\ge2\dim D_R-1\) for the full row spans by assertion 2, proving exponential growth and excluding every finite Euclidean dimension.

## 4. The upper bound in three dimensions

We use the construction [SL, Sections 3–5](six_late_plane.md). Two changes are needed. A square-root exponential bound on the radial matrix replaces (S2), and a two-dimensional index for the odd outputs replaces their one-dimensional ordering.

### 4.1. Decay in the radial index

Write \(e_i\), \(i\ge1\), for positive-energy even eigenfunctions and \(o_j\), \(j\ge1\), for the odd ones other than \(f\), as in SL. We claim
\[
           |h_i|\le C e^{-c\sqrt i},\qquad
           |A_{ji}|\le C e^{-c\sqrt{|j-i|}},
      \qquad h_i=\langle f^2,e_i\rangle,\quad
                 A_{ji}=\langle o_j,f e_i\rangle.                \tag{G7}
\]
Normalize the arclength coordinate \(t\) by \(dt/dx=\kappa a^{-1/2}\), taking \(t(0)=0\) and the same endpoints \(\pm\pi/2\). Conjugate by the square root of the density \(m\sqrt a/\kappa\) in these coordinates. The operator is \(-\kappa^2\partial_t^2+V(t)\) with Neumann ends by reflection symmetry, and \(V=\kappa^2(\partial_t^2\sqrt{m\sqrt a})/\sqrt{m\sqrt a}\). The potential and probe are periodic on the doubled interval and have Fourier coefficients bounded by \(C e^{-c\sqrt{|n|}}\).

Here are details of the regularity assertion. All functions \(\sqrt a,m,\sqrt{m\sqrt a}\) and their inverses belong to the indicated weighted algebra in \(x\) or to the same one with a smaller positive exponent. This follows from (G1) by inversion, a bounded primitive of a zero-mean function, and convergent exponential and square-root series. A fixed finite number of derivatives costs a reduction in the exponent. Such a function has ordinary \(j\)-th derivatives bounded by \(C^{j+1}(j!)^2\) by maximizing \(|n|^j e^{-c\sqrt{|n|}}\). Iterating \(\partial_t=\sqrt a\,\partial_x/\kappa\) preserves this type of bound. Indeed inductively one has
\[
             \|\partial_x^k \partial_t^j u\|_\infty
                       \le A^{j+1}B^k((k+j)!)^2
\]
with \(B\) large and \(A\) large compared with \(B\). In the Leibniz sum the term with \(l\) derivatives on the multiplier has factorial ratio bounded by one after multiplying by \(\binom{k}{l}\), since \(\binom{k}{l}\le\binom{k+j+1}{l}\). The remaining factor is bounded by \(CB(C/B)^l/A\). Choosing the constants to sum these factors proves the induction. Integration by parts at order a small multiple of \(\sqrt{|n|}\) proves the Fourier decay. The weighted Fourier localization proof of SL now applies with weights \(\exp(\eta\sqrt{||k|-n|})\), since the square root is subadditive. In detail, off the two frequencies \(\pm n\), the diagonal inverse has norm \(O(1/n)\) by the min-max bound \(\lambda_n=\kappa^2n^2+O(1)\). Multiplication by \(V\) is uniformly bounded in these weighted norms by convolution for a sufficiently small positive \(\eta\). The finite low-index cases follow from the same inverse on sufficiently large Fourier frequencies, keeping a finite central set in the prescribed input. Using also the multiplier \(f\) proves (G7).

### 4.2. A two-dimensional enumeration and local square correction

Order the points of \(\mathbb N_0^2\) by a bijection \(j\mapsto y_j\) from \(j\ge1\) starting at the origin and satisfying
\[
                     \|y_j-y_i\|_1\le C\sqrt{|j-i|}.
\]
For completeness use a square traversal of side \(2^p\) from its lower left corner to its lower right corner. Start with a singleton. To double the side, visit the lower left subsquare by the transposed traversal, the upper left and upper right by the original traversal translated there, then the lower right by reflecting the transposed traversal in both midlines of that subsquare. The joins are unit steps. The first subsquare of a twice doubled traversal at the original scale has the original order, so the even subsequence gives a consistent infinite traversal. Each consecutive aligned group of \(4^p\) indices covers one dyadic subsquare, with successive squares adjacent. For \(4^{p-1}<|j-i|\le4^p\) the two points are in the same or adjacent such groups, proving the bound.

Take cells \((y,k)\in\mathbb N_0^2\times\mathbb N_0\) with probability \(\mu_{y,k}=p_y(1-\rho)\rho^k\), \(p_y=\prod_{a=1}^2(1-\rho)\rho^{y_a}\). For odd output \(j\) the ray starts at \((y_j,0)\). Define
\[
     w(z,u)=\frac{\rho^{|z-u|}}{\sum_{v\ge0}\rho^{|v-u|}},\quad
     p(z)=(1-\rho)\rho^z,\qquad
     W_y(i)=w(y_1,(y_i)_1)w(y_2,(y_i)_2).
\]
Choose \(\rho<1\) sufficiently close to 1. Then (G7) and the ordering give \(\sup_j\sum_i |A_{ji}|^2/W_{y_j}(i)<\infty\) and \(\sum_i |h_i|^2 \rho^{-3\|y_i\|_1}<\infty\). We specify a local flow for the signal component in SL, now in two directions. For each \(i\), abbreviate \(w_a(v)=w(v,(y_i)_a)\), \(a=1,2\). Put
\[
 \begin{split}
 T_{1,y}(i)&=\left(\sum_{v=0}^{y_1}[w_1(v)-p(v)]\right)p(y_2),\\
 T_{2,y}(i)&=w_1(y_1)\left(\sum_{v=0}^{y_2}[w_2(v)-p(v)]\right).
 \end{split}
\]
With missing incoming terms zero, \(\sum_a[T_{a,y}-T_{a,y-\mathbf e_a}]=W_y-p_y I\) as diagonal operators. This follows by subtracting the two partial sums and telescoping the product. The uniform bounds
\[
   c p_y\rho^{\|y_i\|_1}\le W_y(i)\le C p_y\rho^{-\|y_i\|_1},
                \qquad |T_{a,y}(i)|\le C p_y\rho^{-\|y_i\|_1}
\]
follow by replacing each partial sum by the complementary tail and using the geometric weights. Thus \(\|W_y^{-1/2}T_{a,y}h\|+\|W_y^{1/2}h\|\le C\sqrt{p_y}\).

Use the ray Jacobi construction of SL with the initial span
\[
           a_y=\sqrt\xi\,W_y^{1/2}h,\quad
           d_{a,y}=\sqrt\xi\,W_y^{-1/2}T_{a,y}h\ (a=1,2),\quad
           c_y'=\sqrt{3/\xi}\,W_y^{-1/2}A_j\quad(y=y_j).
\]
Thus the width is at most four. Triplicate the initial block with weight \(1/\sqrt3\) at the base cell and the two positive horizontal neighbors. Use the preimage vectors \(\sqrt3(a_y-d_{1,y}-d_{2,y})\) and \(\sqrt3 d_{a,y}\) for the three parts of the square label \(l\), with the same orthogonal change of basis as in SL. Their pullback is \(a_y\), and the net vector in the cell identity is \(\xi p_y h\) by the flow equation. The first copy reads out \(A_j\) by \(c_y'\). The bounds just proved give (S3)–(S4) after adding the common system.

Indeed the common Jacobi system of SL uses the same construction in three dimensions, with dyadic cubes in place of squares and the third moving coordinate following the first one in the two-stage schedule. The first two coordinates still determine the possible scale and level with bounded multiplicities, and any location has only boundedly many possible cube centers at that scale. The level-zero redistribution along the last coordinate is unchanged with \(p_y\) in place of \(p_j\). The mean step uses the product of the three biased coordinate chains. The proof of positivity, the common eigenvalue cutoff and the six- and seven-factor identities in SL now apply word for word to this fixed finite slot bound, after a sufficiently large fixed heat time has been chosen. This proves the upper bound three and completes SG6 subject to [the packet estimate](six_late_packets.md). \(\square\)
