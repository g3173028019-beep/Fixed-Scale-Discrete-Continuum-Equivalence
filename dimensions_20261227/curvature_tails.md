# A quantitative spatial alternative from the spectral edge at zero

One heat step and all strictly positive-gap words. The graph may have infinite degree, the transition may have negative hidden spectrum, and the low-band cutoff need not be complete on the atomic side. The argument uses only the one-step isometry and its adjoint.

## 1. The obstruction

Fix a closed connected smooth manifold \(Y\) of dimension \(d\ge2\). Prescribe once and for all a sequence \(R_j\to\infty\) of positive numbers and a positive error scale \(\epsilon_j\) with
\[
                    R_j^a\epsilon_j\longrightarrow0
                         \quad\text{for every }a>0 .            \tag{1}
\]
The sequence may be arbitrarily sparse. The residual set of metrics below can depend on this prescription. On a surface the result also holds residually in any specified smooth conformal class.

For the microscopic probability chain write \(e_x=\mathbf1_x/\sqrt{w_x}\), use its actual reversible transition \(P\), and define
\[
 \mu_y(t)=\|\mathbf1_{(0,t)}(P)e_y\|^2,\qquad
 p_x(y)=P(x,y)+P^2(x,y),\qquad
 \mathcal T_x(t)=\sum_y \min\{\mu_y(t),p_x(y)\}.                  \tag{2}
\]
The interval is open at zero, so the large nullspace required by the comparison cannot contribute. These quantities depend only on the discrete model. \(\mathcal T_x(t)\) is finite, bounded by 2, and tends to zero as \(t\downarrow0\).

**Theorem CZ.** For a residual set of smooth metrics there is a subsequence \(j_l\) depending on the metric and the prescription (1) such that **every** countable reversible comparison realizing even one nonconstant real positive-energy eigenfunction and the unit with all strictly positive-gap words at a fixed step \(\tau>0\) satisfies
\[
         \frac{\mathcal T_x(e^{-\tau R_{j_l}})}
                          {\epsilon_{j_l}^2}\longrightarrow\infty
                           \qquad\text{at every site }x .        \tag{3}
\]
The subsequence is common to all these comparisons, all positive steps and all the individual fixed sites. The divergence need not be uniform in the site. One may replace \(p_x(y)\) by \(P(x,y)\) at each site whose reached row is nonconstant for that probe. For a nonconstant comparison there are such sites.

**Consequences at one step.**

1. On a locally finite support graph, even if the degrees are unbounded across sites, every two-step ball must contain a site where the positive spectral measure near zero fails the bound \(O(\epsilon_j^2)\) at \(t=e^{-\tau R_j}\). In particular take \(R_j=j\), \(\epsilon_j=\exp[-(\log(2+j))^2]\). One cannot have a comparison on which every site's positive spectral measure obeys **some** power law \(\mu_y(t)=O_y(t^{a_y})\), \(a_y>0\). Nor can every site obey \(\mu_y(t)\le C_y\exp[-c_y(\log(1/t))^{\alpha_y}]\) with arbitrary positive site-dependent exponents and constants. This excludes, for example, positive spectral densities bounded by \(C_y t^{-1+a_y}\) on a punctured neighborhood of zero if they account for the whole positive measure there.
2. On an arbitrary metric site set, put
\[
   Z_x(s,t)=\sum_{\operatorname{dist}(x,y)\le s}\mu_y(t),\qquad
   J_x(s)=P(x,B_s(x)^c)+P^2(x,B_s(x)^c).
\]
Then \(\mathcal T_x(t)\le Z_x(s,t)+J_x(s)\) at any radius \(s\). Thus **no sequence of radii** can make both terms \(O(\epsilon_j^2)\) at \(t=e^{-\tau R_j}\), even about one fixed center. This remains true on an infinite-degree graph, even for a dense transition.
3. For a concrete example suppose, at one center, the local spectral count satisfies \(Z_x(s,t)\le C e^{As}t^\beta\) for \(s\ge1\) and all sufficiently small \(t>0\), with \(\beta>0\). This condition follows from at most exponential spatial volume and a positive spectral power law whose constant grows at most exponentially with distance, with a common small interval and exponent. If the one-step tail is uniformly bounded by \(C'\exp(-c s^\alpha)\), any \(\alpha>0\), then \(J_x(s)\le 3C'\exp(-c(s/2)^\alpha)\) by the triangle inequality. Taking \(s=\delta j\) with \(A\delta<\beta\tau\) contradicts (3) for the prescription in item 1. One can weaken the tail hypothesis further by first fixing any deterministic superpolynomial envelope and then choosing (1) slowly enough to dominate its square root at every fixed positive rescaling of \(j\). A countable diagonal choice over rational rescalings suffices for a nonincreasing envelope.

None of these assertions requires the smooth and discrete systems to have the same high-spectrum multiplicities. They do not exclude a locally finite chain whose local spectral measure is sufficiently irregular at zero. The proof below actually detects the spectral mass in the transported smooth space alone.

## 2. A generic lower bound for tails of products

Write \(L=\Delta_g\) with the positive sign convention. The following assertion is the key strengthening of the qualitative multiplication obstruction. For the residual metric and the same subsequence as in CZ,
\[
 \frac{\|\mathbf1_{(R_{j_l},\infty)}(L)(fv)\|_{2,g}}{\epsilon_{j_l}}
       \ \longrightarrow\ \infty                                \tag{4}
\]
whenever \(f\) is a nonzero positive-energy eigenfunction and \(v\) is a nonconstant vector in a positive heat range. Ordinary or probability volume gives the same conclusion.

Work with fixed auxiliary norms on the compact manifold. In the argument use finite tuples \(u,v\) satisfying, for some positive integer \(C\),
\[
                \|L^i u\|_2+\|L^i v\|_2
                       \le C^{i+1}(2i)!\quad(i\ge0).             \tag{5}
\]
This covers all the indicated functions by the spectral theorem. Along any smoothly converging sequence of metrics, the pairs satisfying the same (5) are sequentially precompact in \(C^\infty\), with (5) preserved in the limit, by iterated elliptic estimates.

At a metric \(g\) write \(S=du\odot dv\), where \(\odot\) denotes the symmetric tensor product with factor \(1/2\). The components to be detected are as follows.

* For \(d=2\) use \(\langle du,dv\rangle_g\).
* For \(d\ge3\) in a fixed coordinate chart write \(A=\sqrt{\det g}\,g^{-1}\) and \(J(A)=(\det A)^{-1/(d-2)}A=g^{-1}\). Test \(DJ_A(B):S\) for the ordinary symmetric coordinate basis matrices \(B\). The colon denotes contraction of the two coordinate indices. Each \(B\) annihilates a coordinate covector \(dx^p\) because it uses at most two indices. The derivative \(DJ_A\) is invertible since \(J\) is a diffeomorphism of the positive matrices.

Use countably many tests specifying \(C\), a component in a countable atlas, a closed coordinate ball with nonempty interior, a sign and a rational \(\delta>0\). A pair qualifies for that test if (5) holds and the signed component is at least \(\delta\) throughout that ball. Whenever a component is nonzero somewhere at least one test detects the pair.

Fix a finite collection of tests and a positive integer \(M\). For each \(j\), the property
\[
       \|\mathbf1_{(R_j,\infty)}(L)(uv)\|_{2,g}>M\epsilon_j
             \quad\text{for all pairs qualifying for any test} \tag{6}
\]
is open in the smooth topology. Indeed a failing pair along converging metrics has a subsequential smooth limit, still qualifying for one of the finitely many tests. The spectral norm on this open energy interval is lower semicontinuous. To see this use any finite subinterval strictly inside it with endpoints off the limiting spectrum and the continuity of its finite spectral projection by the resolvent contour formula. Exhaust the open interval by such subintervals.

### Density at arbitrarily high prescribed thresholds

For each \(j_0\) the union of (6) over \(j\ge j_0\) is dense. Fix a smooth \(g\) and a basic neighborhood, and an integer \(m>d/2+5\) strictly exceeding all seminorm orders defining that neighborhood. Inside the finitely many test balls choose pairwise disjoint smaller open boxes, one per test, even if the original balls overlap. Use a nonzero nonnegative smooth cutoff \(\chi\) supported on each smaller box. At threshold \(R=R_j\) set
\[
              N=\lceil(1+R)^{m+6}\rceil,\qquad
              \eta=N^{-m+1/2}\chi\cos(Nx^p).
\]
For a surface use any one coordinate and \(g_N=(1+\eta)^{-1}g\) on the box. For \(d\ge3\) use the coordinate annihilated by \(B\) and \(g_N^{-1}=J(A+\eta B)\). Outside these boxes use \(g\). For sufficiently large \(j\) this is a metric in the neighborhood. All coefficients of \(L_N=\Delta_{g_N}\) converge to those of \(L\) in \(C^{m-1}\). On a surface this follows from \(L_N=(1+\eta)L\). In larger dimensions the fast derivative of \(\eta B\) in the divergence of \(A+\eta B\) vanishes because \(B dx^p=0\).

In particular, for integer \(0\le s\le m-1\), the estimate
\[
             \|a\|_{H^{s+2}}\le C_s(\|L_N a\|_{H^s}+\|a\|_2)
\]
is uniform by absorbing the small coefficient difference from the fixed estimate for \(L\). For all admissible pairs at \(g_N\), the \(H^{m+1}\) norms of \(u,v,L_Nu,L_Nv\) are bounded uniformly by (5). These estimates also give
\[
   \|L_N H_{\le R}\|_{H^{m+1}}\le C'(1+R)^{m+3},
   \qquad H=uv,\quad H_{\le R}=\mathbf1_{[0,R]}(L_N)H,           \tag{7}
\]
using the spectral bounds on the powers of \(L_N\) applied to \(H_{\le R}\) and the uniform \(L^2\) bound on \(H\). The generous exponent in (7) covers the final odd Sobolev index as well.

Suppose (6) fails there. In the box for one failing test, integrate
\[
             2g_N^{-1}:S=(L_Nu)v+u(L_Nv)-L_N H
\]
against \(\chi\cos(Nx^p)\) in the fixed coordinate volume. Subtract the contribution of \(2g^{-1}:S\) to the left. The first two right-side products and the subtracted term have integrals \(O(N^{-m})\), by their \(H^m\) bounds and integration by parts. For \(L_N H_{\le R}\) the integral is \(O((1+R)^{m+3}N^{-m-1})\) by (7). For the remaining high-frequency term move \(L_N\) onto the test using its formal adjoint in coordinate volume. Its coefficients through two derivatives are uniformly controlled, so this integral is \(O(M\epsilon_j N^2)\).

On the other hand the remaining left integral is
\[
  2 N^{-m+1/2}\int \chi^2\cos^2(Nx^p)\,T_g(u,v)
                             +O(N^{-2m+1}),                     \tag{8}
\]
where \(T_g\) is the specified component without the chosen sign. Taylor expansion of \(J\) gives (8) in the higher-dimensional case. The signed value of \(T_g\) on the box is at least \(\delta/2\) for large \(N\), since the pair qualifies at \(g_N\) and its first derivatives are bounded. The absolute value of (8) is therefore bounded below by a positive constant times \(N^{-m+1/2}\) by averaging the cosine square. All three upper bounds are little-oh of this by the choice of \(N\) and (1). The contradiction proves density. No eigenfunction or pair was selected differentiably along these perturbations.

### The common subsequence

Enumerate the tests. Intersect the dense open unions above for the first \(l\) tests, \(M=l\), and all positive integers \(l,j_0\). For a metric in this residual set choose increasing indices \(j_l\) satisfying (6) for the first \(l\) tests and \(M=l\). Hence (4) holds for every detected pair along this one subsequence.

For \(d\ge3\), if \(u=f\) is a positive-energy eigenfunction and \(v\) is nonconstant, \(df\odot dv\) is nonzero somewhere since \(df\ne0\) on a dense open set by unique continuation. For \(d=2\) intersect also the residual set of [the surface one-form implication (5)](curvature_surface.md). If \(\langle df,dv\rangle_g=0\) identically, that implication gives
\[
                   \lambda f\,dv+(Lv)\,df=0 .
\]
Pairing with \(df\) shows \(Lv=0\) on the regular set of \(f\), hence everywhere, impossible for nonconstant \(v\). This proves (4) in all stated cases.

## 3. From continuum tails to microscopic probabilities

Let \(K=e^{-\tau L}\) and \(g_f\) be the bounded representative of \(f\). The reached isometry of [H1](../reconstruction_20261226/countable_boundary.md) gives
\[
      U^*P=K U^*,\qquad U^* M_{g_f}P=M_f K U^*,\qquad
                    U^*e_x=\sqrt{w_x}\,h_x,\quad \int h_x=1 .
\]
The adjoint intertwines the spectral projections of the transitions. In particular, writing \(\Pi_t=\mathbf1_{(0,t)}(P)\) and \(t=e^{-\tau R}\), for \(i=1,2\)
\[
 \|\Pi_t(M_{g_f}P)^i e_x\|
      \ \ge\ \sqrt{w_x}\,
              \|\mathbf1_{(R,\infty)}(L)(M_f K)^i h_x\| .
\]
If \(h_x\) is nonconstant, \(K h_x\) is nonconstant and (4) applies at \(i=1\). If \(h_x=1\), the second word gives \(f K f\), so (4) applies at \(i=2\). This step uses the spectral measure of the transported smooth space alone.

Let \(D=\max\{1,\|g_f\|_\infty\}\). The coefficient at \(e_y\) of \((M_{g_f}P)^i e_x\) has absolute value at most \(D^i\sqrt{P^i(x,y)P^i(y,x)}\) by positivity and reversibility. For any set \(S\) the triangle inequality and Cauchy–Schwarz on \(S\), and contractivity of \(\Pi_t\) on its complement, give
\[
 \|\Pi_t(M_{g_f}P)^i e_x\|
         \le D^i\left[\left(\sum_{y\in S}\mu_y(t)\right)^{1/2}
                              +P^i(x,S^c)^{1/2}\right].
\]
Take \(S=\{y:\mu_y(t)\le p_x(y)\}\). The right side is at most \(D^i\sqrt{2\mathcal T_x(t)}\). Combining with (4) proves (3), including the single-step variant by using only \(i=1\) and its corresponding \(S\). \(\square\)

The subsequence and the order of the quantifiers matter. A fixed smooth product has faster-than-polynomial spectral decay, with constants depending on its derivatives. For each **preassigned** rate of that type the theorem gives a residual set where this rate fails to bound the indicated product tails. It makes no lower claim at every sufficiently large threshold. All comparisons take place at a single strictly positive step. The frequency parameter used to test the spectral measure does not define a continuum limit.

## 4. Why a probability floor alone does not settle the question

The [four-insertion construction CF](curvature_four.md) gives a direct example on any of the generic sources of this theorem. Choose an observed positive-energy eigenfunction \(f\). By (4) with \(v=f\), the high residual \(h=(I-\Pi_{L_N})f^2\) has spectral tail larger than \(l\epsilon_{j_l}\) on a subsequence at all sufficiently large \(l\), passing to a further subsequence if necessary. In CF the vector \(Uh\) is supported on the finitely many sites of cell 0. It has exactly the same positive spectral tail under the discrete transition because \(PU=UK\) on the residual space. Hence at least one of those sites violates \(\mu_y(e^{-\tau R_j})=O(\epsilon_j^2)\), by the finite triangle inequality. This happens despite bounded degree, nearest-neighbor communication and a positive floor on all nonzero transition entries.

At the other extreme, every negative-index cell of CF has zero high action. Its site vectors see only the nullspace and the mean and low channels, which have spectrum bounded away from zero by strict diagonal dominance of \(\widehat B\). A two-step ball sufficiently far out on that ray therefore violates (3). The order-four law can place the required irregular mass in just part of the graph. An all-length law must satisfy the spatial alternative **everywhere**. The [five-insertion construction CV](curvature_five.md) instead has a punctured gap at zero at every individual site, with no common gap. These examples show why neither degree nor a lower bound on transition probabilities supplies the local spectral estimate in item 1.
