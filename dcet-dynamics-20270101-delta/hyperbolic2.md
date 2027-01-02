# Fast periodic directions and a dimension-order scalar inverse

## HR1. Review of the covering and Hölder arguments

I find no blocking issue in [M](review-anosov.md) or in [HY through HY3](hyperbolic.md).

* In M1 a nonperiodic \(x\) admits at most one positive depth at which the forbidden \(y\) can appear in a history. Avoiding a point of \(\omega(y)\) thereafter also excludes \(y\) from the negative limit set. The fixed bridge has its positive limit set inside that negative limit set. Hence its closure avoids \(y\), with a separation independent of subsequent joins.
* On each punctured stable arc the iterate pieces in M2 are relatively clopen by uniform tail convergence. The hypothesis of lightness excludes both the possibility of a constant image on the whole arc and collapse of a Hausdorff limit of the uniformly large arcs. The shift-space adapted norm argument uses continuity over **histories**, so it needs no single-valued unstable bundle on the manifold. The phase-averaged Bernoulli construction detects the future block choices after projection, enough for positive entropy.
* HY's plaque avoidance uses only contraction along the individual leaves. The splice requires a transverse graph estimate for one intersection, available from the uniform cone angles. HY2's inverse-branch Jacobian estimate compares two endpoint balls on the **same** branch. The intermediate derivative bound ensures continuation in the larger tube, and disjointness of those tubes permits the final sum.
* In HY3 the inverse transposed difference applied to a fixed Fourier mode is bounded even with Jordan blocks, by the stable and unstable limits of the inverse difference. The convergence of the normalized near-return laws is uniform in their radii by the kernel invariance. The factor \(b^d\) recovered inside each fixed cube is crucial at equality. The finite small-lag contribution tends to zero before one decreases the cube size. The argument taking Fatou over endpoint pairs needs no summability at this last stage.

## HR2. A universal inverse at order equal to dimension

Use the random dyadic \(C^r\) seed law of [HU](seeds2.md), with independent spatial cutoff and localized linear coefficients of size \(q^{r+d+1}\) at scale \(q\) on a fixed closed connected \(d\)-manifold. Put
\[
 W(x)=\sum_{i\ge0}\lambda^i f(T^i x),\qquad a=-\log\lambda.
\]
Here \(T\) is a smooth transitive Anosov diffeomorphism and \(0<a<b\), where \(\|DT^{-n}|_{E^u}\|\le C e^{-bn}\). For a periodic orbit \(P\) of period \(p\), let
\[
 u_P=p^{-1}\log\rho(DT^p|_P),\qquad
 v_P=p^{-1}\log\rho(DT^{-p}|_P)
\]
denote the fastest positive and absolute negative rates, using any one phase.

**Theorem HR.** Fix an integer \(r\ge2\). Almost surely, simultaneously for all such \(T,\lambda\) and all \(C^r\) **diffeomorphisms** \(S\), if
\[
                         r u_P>a+v_P                            \tag{HR1}
\]
at even one periodic orbit, then
\[
 W-\mu W\circ S\in C^r
       \quad\Longleftrightarrow\quad
       (\mu,S)=(\lambda^m,T^m)\ \text{for an integer }m\ge1,
                   \qquad 0<\mu<1 .                              \tag{HR2}
\]
The scalar is nowhere differentiable. **Order \(r=d\) always suffices**, with no bunching, volume preservation or common bounds on derivatives. In particular the fourth derivative suffices in dimension four. The gain over H is removal of the worst global anisotropy from the derivative requirement, in exchange for invertibility of the competitor and transitivity of the source. No particular periodic orbit is supplied to the inverse.

The first stage is stronger still. For the same finite-order seed, every \(C^{1+\alpha}\) diffeomorphism \(S\), \(\alpha>0\), giving even a Lipschitz residual must have \(\mu=\lambda^m\) and
\[
                  \sup_y d(T^i y,T^i H y)\le C e^{-s i},
                     \qquad H=S T^{-m},                          \tag{HR3}
\]
where \(s>0\) is a stable contraction exponent. This stage does not need (HR1) or transitivity.

## HR3. A scale selection argument for the first stage

We include the details because a global Hölder bound for the scalar applied to the unknown map's Taylor remainder would reintroduce the anisotropy loss. Fix the countable bounded classes of H2, including bounds on both Lipschitz constants of the competitor, its \(C^{1+\alpha}\) norm and \(0<\alpha\le1\). Decreasing \(\alpha\) to a positive rational suffices. Treat compact nonresonant parameter ranges separately from each resonance \(\mu=\lambda^m\). In the nonresonant case write \(Q=S,\ c=\mu\). At resonance subtract the first \(m\) terms, change variables by \(T^m\), and put \(Q=S T^{-m},\ c=1\). In either case the test concerns
\[
                        W-cW\circ Q .
\]
At resonance suppose there is a witness \(x\) with \(d(T^N x,T^N Qx)>\delta\) for a fixed \(\delta>0\). Otherwise, in the nonresonant range, every \(x\) is a witness.

For a closed ball \(B\) set
\[
 D_N(B)=\max_{\substack{0\le i\le N\\F\in\{\mathrm{id},Q\}}}
                 \operatorname{diam} T^i F(B).
\]
Choose \(1<\sigma<1+\alpha\) and an integer \(k\) with \(b\sigma^k>B_++1\), where \(B_+\) bounds the exponential growth of Lipschitz constants of the forward powers as in H. Fix small \(0<\epsilon\ll\min(\delta/(k+2),\delta_0)\), using the hyperbolic comparison radius \(\delta_0\) in (H3). Take constants
\[
                0=\eta_0<\eta_1<\cdots<\eta_k\ll1
\]
to be specified. Start with the ball \(B_0\) about \(x\) having \(D_N(B_0)=\epsilon\), by continuity in radius. Its radius is \(O(e^{-bN})\): for each starting point an unstable disk at the terminal point of diameter \(2\epsilon\) pulls back into such a small ball about the starting point.

At stage \(j\) we have a ball \(B_j\) of radius \(R_j\) and
\[
                \epsilon e^{-\eta_j N}\le D_N(B_j)\le\epsilon .
\]
Stop if every ball of radius \(R_j^\sigma\) centered in \(B_j\) has \(D_N\) at most \(\epsilon e^{-\eta_{j+1} N}\). Otherwise take an offending ball as \(B_{j+1}\), decreasing its radius if necessary until \(D_N\le\epsilon\) with the required lower bound. The process must stop with \(j<k\), since \(R_k\le R_0^{\sigma^k}\) contradicts the lower bound on \(D_N(B_k)\) by forward Lipschitz growth. At resonance the discrepancy at time \(N\) remains at least \(\delta/2\) throughout every selected ball since each new center lies in the previous ball and both terminal diameters are at most \(\epsilon\). This selection allows the smaller balls to cross the old boundary.

Write \(B=B_j\), \(R=R_j\) at stopping. Then
\[
 c_0 e^{-(B_++\eta_j)N}\le R\le C e^{-bN},\qquad
 \max_F\operatorname{diam} T^N F(B)\ge c_1 e^{-\eta_j N}.       \tag{HR4}
\]
Indeed apply (H3) to both paths. The initial term costs only \(O(R)\) at any time, negligible against the lower bound. The same argument gives the backward diameter bounds \(C e^{-bl}\) at time \(N-l\) for both paths.



### Precision versus the size of the signal

Partition witnesses into cells as in H3 and HU, using source, discount and center meshes of size \(e^{-LN}\) for large fixed \(L\), the stopping index and the value and first derivative of \(\iota\circ Q\) at the stopping center, also at this mesh. Use an actual representative from each cell. Throughout its stopping ball, the other \(Q'\) values differ by \(O(R^{1+\alpha}+e^{-LN})\). By (HR4) and the inverse Lipschitz bound, for each \(y\in B\) the point \(Q^{-1}Q'y\) lies within \(R^\sigma\) of \(y\). Thus the **representative's** stopping condition bounds the orbits of \(Qy,Q'y\) through \(N\) by \(\epsilon e^{-\eta_{j+1}N}\). The comparison (H3) gives
\[
 |W(Qy)-W(Q'y)|
       \le C\|f\|_{C^1}
         \big(R^{1+\alpha}+\lambda^N e^{-(a/B_+)\eta_{j+1}N}\big).
\]
For times up to \(N\) sum (H3) with the actual initial error and terminal bound. For the future use (H4) at the terminal points. Errors from changing the source and discounts are smaller by taking \(L\) large, as in H2. If any tuple of the cell has a bounded Lipschitz residual, all representative increments in \(B\) are therefore at most
\[
                        C\lambda^N e^{-c_2\eta_{j+1} N}           \tag{HR5}
\]
on bounded seed classes, with \(c_2>0\) independent of these small \(\eta\)'s. Here the original Lipschitz cost \(O(e^{-bN})\) is absorbed using \(b>a\).

Take \(K=\lceil e^{\zeta N}\rceil\) for a small \(\zeta>0\). The two-path construction of HU on \(B\) provides \(K\) representative increments with least covariance eigenvalue at least
\[
                    c_3\lambda^{2N}e^{-C_4(\eta_j+\zeta)N}.       \tag{HR6}
\]
For detail, use as first path the larger terminal image of (HR4), interchanging the coefficient \(c\) with its inverse when necessary. This preserves nonresonance, and at resonance the synchronized separation holds throughout. Its terminal diameter now has lower bound \(b_N=c_1 e^{-\eta_j N}\). Retain the entire past, truncate the future at \(P=\lceil C\log K\rceil\), and remove past image neighborhoods at lags beyond \(J_0=\lceil C'+2\eta_j N/b\rceil\), so their projected diameters before enlargement cost less than \(b_N/16\). Use a dyadic radius \(q\asymp e^{-A(\eta_j+\zeta)N}\). The return exclusions through \(P+J_0+O(1)\) have total projected length at most \(C e^{C'(P+J_0)}q\) by HU. Choose \(A\) large and fixed independently of \(\eta_j,\zeta\). Those exclusions and the \(O((N+P)q)\) other losses are \(o(b_N)\). At least a constant times \(b_N/q\) separated centers remain by connectedness. This exceeds \(K\) times the \(O(N+P)\) interference bound. The three plateau choices and geometric tail estimate are unchanged. The weight \(q^{r+d+1}\) gives (HR6), with \(C_4\) independent of the small exponents.

Choose \(\eta_{j+1}\) successively much larger than \(\eta_j\), while keeping \(\eta_k\) sufficiently small, then \(\zeta\) much smaller than \(\eta_1\), so that \(C_4(\eta_j+\zeta)<c_2\eta_{j+1}\) throughout. The Gaussian density bound for (HR5) is then at most \(e^{-c NK}\). The total log cell count is \(o(NK)\) by the bounded high \(C^l\) classes of HU, taking \(l>dL/\zeta\), and the ordinary jet and center counts. All constants and starting depths can be exhausted countably as in HU. Thus almost surely no such witnesses persist at arbitrarily large depths. This rules out nonresonance and proves uniform convergence of the terminal discrepancy to zero at resonance. The local stable bound gives (HR3). The one-path proof of nowhere differentiability in HU uses only \(b>a\) and applies unchanged.

## HR4. Replacing global rates by one periodic orbit

Assume (HR1) and (HR3), with \(S\) of class \(C^r\). If \(H\ne\mathrm{id}\), choose \(x_0\) with \(Hx_0\ne x_0\) asymptotic to \(P\) in forward time. Such points are dense by transitivity: follow the past of a point in the desired open set, bridge by a transitive segment to \(P\), and shadow with sufficiently small tolerance. Shifting \(x_0\)'s reference phase on \(P\) if necessary, \(T^{np}x_0\) tends to a fixed phase \(p_0\).

Choose \(u<u_P\) sufficiently close to \(u_P\), larger than all strictly smaller unstable rates of \(P\), and \(v>v_P\) so that \(ru>a+v\). We may take \(u>b\) after slightly decreasing \(b\) if needed. We use only depths \(N=np\). For these depths there is a connected compact terminal set of diameter bounded below with inverse images \(y\) satisfying
\[
             d(T^i y,T^i x_0)\le C e^{-u(N-i)}
                          \qquad(0\le i\le N).                   \tag{HR7}
\]
Here is a direct construction that permits Jordan blocks. In a fixed small chart around \(p_0\) split the tangent space into the fastest expanding generalized eigenspace \(E\) of \(DT^p\) and its invariant complement \(F\). For \(A=DT^{-p}_{p_0}\) choose equivalent norms so that
\[
       \|A_E\|e^{up}<1,\qquad \|A_F^{-1}\|e^{-up}<1,
\]
possible by the strict spectral gaps. Through all block times \(np,(n-1)p,\ldots,n_0p\), with fixed \(n_0\) large, differences \(w_j\) from the reference in reverse time satisfy
\[
                 w_{j+1}=A w_j+g_j(w_j)
\]
with zero constant terms and uniformly small nonlinear Lipschitz constants on a small fixed ball. Write \(J=n-n_0\). Prescribe \(w_0^E=\xi,\ w_J^F=0\), and solve by
\[
 \begin{split}
 w_j^E&=A_E^j\xi+\sum_{i<j}A_E^{j-1-i}g_i^E(w_i),\\
 w_j^F&=-\sum_{j\le i<J} A_F^{j-1-i}g_i^F(w_i).
 \end{split}
\]
These formulas contract a small sequence ball in the norm \(\max_j e^{upj}|w_j|\), by the two geometric bounds. For \(\xi\) in a fixed small disk the initial differences \(w_0\) form a continuous graph, with diameter bounded below by their \(E\)-projection. The bounded initial segment and intermediate block phases change only the constant in (HR7).

On this family
\[
                        d(T^N y,T^N Hy)\ge c e^{-v N}.             \tag{HR8}
\]
Indeed by (HR7) and (HR3) both points at each block time are in a fixed small chart about \(p_0\) except for a bounded number of initial and terminal blocks. In an adapted norm the inverse block map there has Lipschitz constant at most \(e^{vp}\), using the spectral radius and choosing the chart small. Apply the inverse comparison back to the initial separation bounded below near \(x_0\), paying a constant for the exceptional blocks.



Now use the stable-displacement proof H4–H6. To record exactly which estimates change, choose the early fraction \(\beta>0\) so \(r(u-\beta B_+)>a+v\). The \(K\) terminal points in the dyadic rank proof are chosen on (HR7). Their past images have diameters \(O(e^{-ul})\) at lag \(l\), so the connected-set selection of HU applies. In the tail from \(\lfloor\beta N\rfloor\), the matched second path differs by \(O(e^{-s\beta N})=o(q)\) for sufficiently small growth exponent \(\zeta\) of \(K\). The diagonal linear test therefore has size bounded below by a constant times \(\lambda^N e^{-vN}/q\) by (HR8). The truncation, short-return exclusions and off-diagonal estimates of HU apply with these same substitutions. The Taylor projection for the residual and early terms at radius \(C e^{-uN}\) now costs \(O(e^{-r(u-\beta B_+)N})\). In (H12) the representative values of \(H\) differ by \(O(e^{-ruN})\) on this ball, and terminal comparison uses the original **global** \(b>a\), still giving \(O(e^{-ruN}+\lambda^J)\) through and beyond a sufficiently long horizon \(J\). Hence the projected Gaussian small-ball estimate retains a positive exponential margin after the weight loss by taking \(\zeta\) sufficiently small.

Use countable classes with the period fixed, rational \(u,v,\beta\) and the stated bounds, including the constants and starting depths in (HR7)–(HR8). Only the center, jets and maps need mesh cells. The periods and the choice of terminal sets require no metric entropy bound since the actual representatives supply their own test points. Summability over multiples of the fixed period gives the same contradiction to \(H\ne{\rm id}\) as in HU. This proves (HR2).

## HR5. The dimension bound

For every \(\epsilon>0\) some periodic orbit \(P\) has
\[
              p^{-1}\log|\det DT^p_{p_0}|\ge-\epsilon .
\]
To see this, for each \(n\) find a point with \(|\det DT^n|\ge1\) by integrating against Riemannian volume. A limit of the orbit empirical measures integrates \(\log|\det DT|\) to a nonnegative number. Take an ergodic component with integral above \(-\epsilon/3\), a recurrent generic point and an arbitrarily late close return. The periodic tracer of the repeated segment has the required average by uniform continuity and a sufficiently small tracing tolerance. An orbit whose primitive period divides the segment length has the same average.

Each of the other \(d-1\) logarithmic rates of \(P\), apart from the smallest \(-v_P\), is bounded by \(u_P\). Thus \(v_P\le(d-1)u_P+\epsilon\). Since \(u_P\ge b\), taking \(\epsilon<b-a\) gives \(d u_P>a+v_P\). This proves the dimension assertion.

The order cannot be decreased uniformly in the four-dimensional class, even with a smoother seed. To give a direct example, use the companion automorphism of
\[
                         z^4-Mz^3+1
\]
**in the inverse direction**, with \(M\) a large positive integer. There is one root of modulus \(M(1+o(1))\) and the other three have modulus \(M^{-1/3}(1+o(1))\). This follows by scaling first by \(M\) and then by \(M^{-1/3}\), using continuity near the simple nonzero roots of the limiting equations. Thus the inverse matrix has one contracting modulus with absolute log-rate \(v=\log M+o(1)\), and three expanding rates \((\log M)/3+o(1)\) with maximum \(u\). It is hyperbolic and mixing by the Fourier argument in M. Choose \(a=(\log M)/6\), smaller than the least expanding rate but satisfying \(3u<a+v\). For a constant small nonzero translation \(w\) in the stable eigenspace put \(Sx=Tx+w\). For any \(C^4\) seed and every order \(0\le l\le3\), the matched terms of \(W-\lambda W\circ S\) have \(l\)-th derivative bounded by \(C e^{(-a-v+lu)j}\) at time \(j\), by the mean-value theorem for the \(l\)-th seed derivative. The roots are simple for large \(M\), so there is no polynomial growth loss. These bounds are summable, yielding a \(C^3\) residual for this false primitive. This counterexample concerns the residual test, with the same fixed spacing as the theorem.


**Fractional refinement.** For any noninteger \(1<\sigma<r\) the same seed and conclusion work with \(S\) and the residual of class \(C^{\lfloor\sigma\rfloor,\sigma-\lfloor\sigma\rfloor}\) provided \(\sigma u_P>a+v_P\). Indeed choose a slightly smaller rational exponent still satisfying the strict inequality. The first stage already allows this regularity. Use Taylor polynomials through the integer part in the last stage. The competitor jet error is now \(O(e^{-\sigma uN})\), and the residual itself has the same Taylor error on these balls. The sum of the first \(\beta N\) terms has Hölder norm of this order bounded by \(C e^{C'\beta N}\), by the chain rule on the fixed bounded classes and the integer derivative bounds for the maps up to the next order. Choose \(\beta\) so small that \(\sigma u-C'\beta>a+v\). All the projection and small-ball estimates are then unchanged. Thus for each fixed source and discount a small amount below order \(d\) suffices, although one cannot in general omit a full derivative in dimension four.

**Local invertibility.** The same proof works for \(C^{1+\alpha}\) local diffeomorphisms in the first stage and for competitors of the stated regularity which are local diffeomorphisms in the other statements. The sole inverse of the competitor is a nearby local lift of \(Q'y\) through \(Q\) in the argument for (HR5). Compactness gives a common image radius and inverse Lipschitz bound for these lifts, exhaustible by countably many bounds. A genuinely singular competitor is outside this version.
