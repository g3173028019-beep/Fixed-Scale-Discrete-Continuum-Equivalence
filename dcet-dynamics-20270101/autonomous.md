# One fixed spatial observable suffices for the discounted graph laws

Use the discounted series on a compact Riemannian manifold \(X\),
\[
 W_{\phi,a}(x)=\sum_{j=0}^\infty e^{-aj}\phi(T^jx),
      \qquad a>0,\qquad \phi:X\longrightarrow\mathbb R^m.
\]
Only the **same function \(\phi\)** is evaluated every time. A single random choice of that function suffices for the affine and conformal dimension formulas of [the discounted metric chapter](discount.md). In particular no translated measurement, additional phase or independent sequence of time coefficients is required. The analytic law of the spatial observable is an input. The dynamics and discount determine the resulting almost-sure dimension.

## 1. Statement

Here the different output coordinates use independently chosen spatial functions. For several outputs from one **scalar** seed, [the scalar resolvent theorem](scalar-resolvent.md) gives a separate argument using sparse close returns. [Theorem MS](review-SR.md) combines the block sets of §§3–4 below with its time-weight estimates, allowing both analytic spatial perturbations and unequal discounts in that shared-seed experiment.

Fix a smooth embedding \(H:X\to\mathbb R^\ell\) and any deterministic \(C^1\) vector seed \(f\). Use the perturbation
\[
   \phi_b(x)=f_b(x)+
       \sum_{\alpha\in\mathbb N_0^\ell}
             e^{-|\alpha|_1^2}\xi_{b,\alpha}\,H(x)^\alpha ,
                  \quad 1\le b\le m,                               \tag{O1}
\]
where the \(\xi_{b,\alpha}\) are independent standard real Gaussians. The random part is the restriction of an entire function of the embedding coordinates, real on the real space. Indeed its coefficients almost surely satisfy \(|\xi_{b,\alpha}|\le C e^{|\alpha|_1}\) by summable Gaussian tails. On a torus one may use the usual analytic sine and cosine embedding. Taking \(f=0\) then gives real analytic probes.

**Theorem O.** For each fixed system, discount and deterministic seed, the ordinary graph of \(W_{\phi,a}\) almost surely has equal Hausdorff and box dimensions as follows.

1. On \(\mathbb T^d\), \(T(x)=Ax+b_0\), \(A\) any integral square matrix. Put \(p_i=\max(1,\log|\eta_i|/a)\) for its complex eigenvalues with multiplicity, treating a zero eigenvalue as subthreshold. Then the common dimension is
   \[
          \min_{0\le u\le1}
               \left[\sum_{i=1}^d\max(1,u p_i)+m(1-u)\right].      \tag{O2}
   \]
   In particular, with a single real seed it is \(d+1-1/\max_i p_i\) for the graph of that very function's discounted sum.
2. Let \(X\) be closed and connected of dimension \(d\) and \(T\) a \(C^{1+\epsilon}\) conformal covering with \(\psi=\log\|DT\|>0\) everywhere. Write \(h=\log\deg T\) using the unsigned sheet number, and \(p(s)=P_T(-s\psi)\). Then the common dimension is
   \[
     \begin{cases}
        \max(d,m+s),& ma\le h,\quad p(s)=ma,\quad 0\le s\le d,\\
        \max(d,h/a),& ma\ge h .
     \end{cases}                                                   \tag{O3}
   \]
   This includes rates with \(a\ge\min\psi\).

A countable list of systems and discounts on the same manifold may use the same realization. For \(m=d\), the graph dimensions for one vector seed at marked discounts dense in \(0<a<h/d\) recover \(p\) on \((0,d)\) by (D21) of [discount.md](discount.md), hence its analytic continuation wherever determined. For the circle a scalar spatial seed suffices. In the affine case one can use successive initial coordinates of one random vector in the inverse rule (D9). These are exact-data assertions and make no simultaneous probability-one claim over an uncountable index set.

**Upper bounds.** These are (D10), (D8) and the upper estimate in (D17) of [discount.md](discount.md). A \(C^1\) seed is Lipschitz, so its discounted sum satisfies the required modulus \(C d_a(1+|\log d_a|)\) for \(d_a(x,y)=\sup_j e^{-aj}d_0(T^jx,T^jy)\), where \(d_0\) is ordinary distance. The lower bound \(d\) always follows by projecting onto the base.

## 2. Separating one iterate with a spatial test

Write \(\lambda=e^{-a}\), \(x_j=T^j x,\ y_j=T^j y\). Let \(L>1\) bound the Lipschitz constant of \(T\). Fix \(\delta>0\), \(\sigma>0\). Suppose a pair admits an integer \(n\ge0\) such that
\[
    d_0(x_n,y_n)\ge\delta,\qquad
    \lambda^{j-n} d_0(x_j,y_j)\le C_0 e^{-\sigma(n-j)}
                          \quad(0\le j<n).                         \tag{O4}
\]
For the first orbit suppose
\[
        d_0(x_j,x_{j+k})\ge\tau
              \qquad(j\ge0,\ 1\le k\le M),\qquad 0<\tau<1 .         \tag{O5}
\]
Provided \(M\) is sufficiently large and \(C_0\tau^{-1}e^{-\sigma M}\) sufficiently small, there is a **finite** list of polynomials \(P_\ell\) in the embedding coordinates, independent of the pair and \(n\), for which
\[
    \max_\ell |W_{P_\ell(H),a}(x)-W_{P_\ell(H),a}(y)|
                                      \ge c\,\lambda^n .           \tag{O6}
\]
The list may depend on the constants of (O4)–(O5).

Choose a fixed \(k_0\) so that \(\sum_{k>k_0}\lambda^k<(1-\lambda)/8\). Take \(\rho=c_0\tau\) with \(c_0>0\) small enough that \(5\rho<\delta\) and \(5(1+L^{k_0})\rho<\tau\), and assume \(M\ge k_0\). Near each center of a finite \(\rho/10\)-net use two smooth functions in \([0,1]\). The smaller equals one on its \(\rho/2\)-ball and vanishes outside the \(\rho\)-ball. The larger equals one on the latter ball and vanishes outside the \(2\rho\)-ball. Their Lipschitz constants are \(O(\rho^{-1})\), using radii inside the injectivity radius.

Use a center nearest \(x_n\). No \(x_j\) other than \(x_n\) with \(|j-n|\le M\) is in either support, and \(y_n\) is outside both. Normalize the series difference by \(\lambda^n\). The total error from \(j<n-M\) is bounded by \(C C_0\rho^{-1}e^{-\sigma M}\) using the differences themselves. The tail \(j>n+M\) costs \(O(\lambda^M)\).

* If some \(y_j\) with \(n-M\le j<n\) meets the smaller support, use the larger function. Its negative term has size at least \(\lambda^{-1}>1\), outweighing the positive term at \(x_n\). All other terms in the window apart from \(x_n\) are nonpositive.
* Otherwise use the smaller function. Among \(y_{n+1},\ldots,y_{n+k_0}\) at most one can meet its support. Two hits with lag \(k\le k_0\) would put \(x_n\) within \(5(1+L^{k_0})\rho\) of \(T^k x_n\). Their total negative contribution is therefore at most \(\lambda\). Later negative contributions are at most \((1-\lambda)/8\).

These margins give (O6) for smooth tests once the stated errors are small. In this paragraph and below a time window is intersected with the nonnegative indices. The change in a normalized difference under a perturbation in \(C^1\) is bounded by \(C(1+C_0)\) times the perturbation norm by (O4) and the geometric tail. Approximate the finitely many tests sufficiently well by polynomials of \(H\). For example extend a smooth function off the embedded manifold using a tubular neighborhood and a cutoff, then use multivariate Bernstein polynomials on a containing box. Their derivatives converge uniformly by the differentiated Bernstein formula and convergence of the corresponding first differences of a \(C^1\) function. This proves (O6).

For the perturbation (O1) each component of a pair difference has common variance
\[
       V(x,y)=\sum_{\alpha} e^{-2|\alpha|_1^2}
           |W_{H^\alpha,a}(x)-W_{H^\alpha,a}(y)|^2.
\]
By Cauchy–Schwarz on the finite coefficients in (O6), \(V(x,y)^{1/2}\ge c'\lambda^n\) for all the indicated pairs. The constant may be extremely small but is independent of the scale \(n\). The coordinates are independent, and their deterministic means do not increase the upper density bound. For any pair with \(V>0\),
\[
    \Pr\{|W_{\phi,a}(x)-W_{\phi,a}(y)|\le r\}
                       \le \min(1,C_m r^m V(x,y)^{-m/2}).           \tag{O7}
\]
The rest of the proof builds sets with (O5) whose dimension cost vanishes. No one finite spatial dictionary has to work on all these sets.

## 3. The affine lower bound

Assume there is at least one fast modulus, strictly above \(e^a\). We first construct, for arbitrarily large \(M\), a probability \(\mu_M\) supported on a set satisfying (O5) with polynomially small \(\tau\), and with
\[
                   \mu_M(B_{d_0}(x,r))\le C_M r^{d-\epsilon_M},
                   \qquad \epsilon_M\longrightarrow0 .            \tag{O8}
\]

Put \(B=A^{\mathsf T}\) and \(\rho_A=\rho(A)>1\). Choose an integer vector \(k\) with nonzero leading projection to a largest top Jordan block. For \(1\le l\le M\) project \(T^{j+l}x-T^j x\) onto \(k\) modulo one. Its dependence on \(x\) has integer frequency \(v_{j,l}=B^j(B^l-I)k\). Uniformly in \(j\ge0,l\ge1\) one has
\[
      |v_{j,l}|\asymp \rho_A^{j+l}(1+j+l)^p,
\]
where \(p+1\) is the largest top block size. Indeed \(|B^m k|\asymp\rho_A^m(1+m)^p\) by the Jordan form. For \(l\) sufficiently large the second term in the difference is smaller than half the first. For the remaining finitely many \(l\), \((B^l-I)k\) still has a nonzero leading projection, since on that projection \(B^l\) acts by \(\rho_A^l\) times an isometry in a suitable norm. This also covers singular \(A\). Consequently any multiplicative frequency interval \([R,DR)\), \(D\ge2\), contains at most \(C M(1+\log D)\) pairs of indices.

Here is an explicit nested cube argument. Take the integer \(D=\lceil M^6\rceil\). In every retained cube of side \(D^{-(j-1)}\) subdivide each coordinate by \(D\) and remove the closed subcubes that meet any strip
\[
          \operatorname{dist}(v\cdot x+c_v,\mathbb Z)\le D^{-1},
           \qquad D^{j-3/2}\le |v|<D^{j-1/2},\quad j\ge1.
\]
Use the actual translation constant from each pair of indices, allowing different constants for repeated frequencies. The initial cube is a fundamental cube. The ranges exhaust every nonzero integer frequency. For one strip the removed volume fraction is bounded by
\[
       C_d (D^{-1}+|v|D^{-j})(1+D^{j-1}/|v|)
                                    \le C'_d D^{-1/2}.
\]
Indeed enlarge the strip by the phase variation across a child, and slice the parent along a coordinate of maximal frequency. The inequality follows by multiplying out the two factors. The total removed fraction tends to zero as \(M\) increases. Keep \(\lfloor D^d/2\rfloor\) children in every parent for large \(M\), with equal relative masses. The limiting measure has (O8) with exponent \(\log\lfloor D^d/2\rfloor/\log D\), by counting the cubes at one scale intersecting an ordinary ball. The support satisfies (O5) with \(\tau=(2D|k|)^{-1}\).

For a small displacement \(w=y-x\) split it into the fast and remaining subspaces, \(w=w_f+w_s\), as in D2 of [discount.md](discount.md). For \(w_f\ne0\), compare \(x\) first with \(x+w_f\). The exit time of the fast lift gives (O4) with constants independent of \(M\) by (D5) there. The choice of \(\tau\) verifies the smallness requirement of §2 for large \(M\). Thus \(V(x,x+w_f)^{1/2}\ge c_M d_a(0,w_f)\) when \(x\) belongs to our support.

The square root of \(V\) is a Hilbert-space distance. Its upper bound for \(w_s\) is \(C|w|L(|w|)^K\), where \(L(r)=1+|\log r|\), by the slow-subspace orbit sum of D2 and the finite weighted sum of squared \(C^1\) norms of the monomials. The same upper bound holds for \(d_a(0,w_s)\). The triangle inequality now gives, also for \(w_f=0\),
\[
          d_a(x,y)\le C_M\big(V(x,y)^{1/2}+|w|L(|w|)^K\big).        \tag{O9}
\]
If \(|w|<d_a(x,y)^2\), the logarithmic term times \(|w|\) is negligible. Otherwise \(L(|w|)\le2 L(d_a(x,y))\). Hence the same small-ball bound as in DP holds, with a fixed power of \(L(r)\), whenever \(x\) lies on the support of \(\mu_M\).

For clarity the loss from the measure (O8) in the anisotropic estimate is at most a power \(p_1\epsilon_M\), with \(p_1=\max_i p_i\). For \(r\le t\ll1\), the set \(d_0(x,y)\le r,\ d_a(x,y)\le t\) lies in a box with side lengths \(C\min(r,t^{p_i}L(t)^K)\) in fixed adapted coordinates by (D3). These chosen side lengths are at least \(c r^{p_1}\). Covering by balls at the shortest side and using (O8) gives the bound
\[
             C_M r^{-p_1\epsilon_M} L(r)^{K'}
                                 \prod_i\min(r,t^{p_i}).
\]
For \(d_a\le r\) take \(t=r\). On dyadic shells with \(d_a\asymp t\ge r\), multiply by the probability estimate \(C_M L(r)^{K'}(r/t)^m\) from (O7)–(O9), increasing the constant when the ordinary distance already pays for (O9). Write \(t=r^u\). The expected close-pair mass for the graph image of \(\mu_M\) is therefore bounded by \(C_M L(r)^{K''} r^{D_m-p_1\epsilon_M}\), with \(D_m\) given by (O2). Dyadic summation gives finite expected energy at every exponent strictly below \(D_m-p_1\epsilon_M\). Taking a countable sequence \(M\to\infty\) proves the affine assertion.

## 4. The conformal lower bound

Assume the predicted dimension in (O3) exceeds \(d\). Use the Gibbs probability \(\nu_s\) of D4–D5 in [discount.md](discount.md), with \(s\) the indicated root or \(s=0\) in the second range. Put
\[
            \chi=\int\psi\,d\nu_s,\qquad
            H_*=p(s)+s\chi .
\]
Then \(\chi>a\) as shown in D5, and \(p(s)>0\). We give the recurrence construction explicitly so that it also works when some orbits expand more slowly than the discount threshold. We use the usual [Gibbs and transfer theorems for expanding maps](https://www.cambridge.org/core/books/abs/conformal-fractals/thermodynamical-formalism/37C304F32A6F674F1B9494DD04688BD3).

### 4.1. Orbit blocks with separated returns

Fix \(0<\varepsilon<(\chi-a)/4\), also small compared with \(H_*\). Put \(c=\min\psi>0\) and \(C=\max\psi\). Use \(L=e^C\) as a Lipschitz bound. Choose a strictly preperiodic point \(z\), so
\[
                 d_*=\inf_{j\ge1}d_0(T^j z,z)>0.
\]
For existence, take a periodic point by applying the contraction principle to a sufficiently long inverse branch carrying a closed ball into its interior. Such a branch exists by exactness and the uniform contraction of inverse branches. A preimage of that point outside its periodic orbit exists since the sheet number exceeds one.

Take small ordinary balls \(U\) at \(z\) and \(V\) at a chosen phase of its eventual periodic orbit, with common radius \(R\) much smaller than \(d_*\) and inside the uniform inverse-branch and Bowen radii. Write \(U',V'\) for the concentric quarter-radius balls. For infinitely many \(N\),
\(\nu_s(V'\cap T^{-N}U')\ge c_*>0\)
by ergodicity and full support. For each such \(N\) take \(\ell=\sqrt N+O(1)\) an integer with \(T^\ell z\) at the center of \(V\). Define
\[
            P=N+\ell,\qquad \alpha=c/(8C),\qquad \beta=c\alpha/2 .
\]
Discard points \(x\) for which \(|S_N\psi(x)/N-\chi|>\varepsilon\) or any \(T^j x\), \(0\le j<N\), lies within \(e^{-\beta\ell}\) of \(z\). The discarded probability tends to zero. The first claim uses Birkhoff's theorem. For the second, small ordinary balls have \(\nu_s\)-mass at most \(C' r^\eta\) for some \(\eta>0\), since a ball of radius \(r\) lies in a fixed-radius Bowen ball of length \(\log(1/r)/C+O(1)\), and the Gibbs estimate is bounded by a constant times \(e^{-np(s)}\). Use invariance and a union bound over \(N\) times.

Take all the inverse branches \(F_i:U\to V\) of \(T^N\) so selected, meaning their images contain a retained \(x\) with \(T^N x\in U'\). Their number is at least
\[
                      c' \exp[N(H_*-s\varepsilon)] .
\]
Indeed each such branch image lies in a Bowen ball at a retained point and has mass at most \(C'e^{-Np(s)-sN(\chi-\varepsilon)}\). The branch images are contained in \(V\) for large \(N\) by contraction. Precompose each returned orbit segment with the inverse branch \(J:V\to U\) of \(T^\ell\) taking the center of \(V\) to \(z\). Thus the inverse branches for our length-\(P\) blocks are \(B_i=J F_i\). They map \(\overline U\) into \(U'\) for large \(N\), using branches on slightly larger balls. Bounded distortion and \(\ell=o(N)\) give
\[
       (\chi-2\varepsilon)P
              \le S_P\psi(x)\le(\chi+2\varepsilon)P
                    \quad(x\in B_i(U)).                            \tag{O10}
\]

In any infinite concatenation, at times divisible by \(P\) the orbit lies within \(R e^{-c\ell}\) of \(z\). Call these the marked times. At all other times its distance to \(z\) is at least \(e^{-c\ell/2}\) for large \(N\). To verify the latter assertion, in the first \(\ell\) iterates after each mark, the orbit is within \(R\) of the corresponding iterate of \(z\), hence away from \(z\). At time \(\ell+j\) within the block, \(0\le j<N\), if \(N-j\ge\alpha\ell\), the distance to the corresponding retained reference orbit is at most \(2R e^{-c(N-j)}\), negligible compared with \(e^{-\beta\ell}\). If \(0<N-j<\alpha\ell\), a point within \(e^{-c\ell/2}\) of \(z\) would, after \(N-j\) steps, imply
\[
          d_0(T^{N-j} z,z)
                \le e^{C\alpha\ell-c\ell/2}+R e^{-c\ell}<d_* ,
\]
which is impossible.

Fix a large integer \(B\) to be chosen independently of \(N\). Divide the selected branches into \(B+1\) groups as equally as possible and use the groups cyclically, allowing arbitrary choices within each group. For large \(N\) each group has at least \(\exp[P(H_*-C_1\varepsilon)]\) members for a constant \(C_1\) independent of \(\varepsilon\). This follows from the branch count and \(\ell/P\to0\). Let \(K\) be the compact set of infinite concatenations starting with the designated first group. Then all \(x\in K\) satisfy (O5) with
\[
                         M=B P,\qquad \tau=c_1e^{-2CP}.           \tag{O11}
\]
Indeed advance both times by fewer than \(P\) iterates until the first is marked. If their difference is not divisible by \(P\), the marked and unmarked separation proves the assertion after allowing the forward Lipschitz bound. If the difference is a nonzero multiple of \(P\) at most \(BP\), the two marked points use distinct branch groups. They lie in different \(B_i(U')\), separated by at least \(c_1 e^{-CP}\). Each lies this far from the boundary of its own disjoint \(B_i(U)\), since the image of a path to the boundary must traverse the gap from \(U'\) to the boundary of \(U\). Advancing at most \(P\) times costs at most the second factor \(e^{CP}\). In particular the exponent in \(\tau\) is independent of \(B\).

### 4.2. Separation scale and energy

Give choices within each successive group independent uniform probabilities, and denote their image on \(K\) by \(\mu\). This probability satisfies
\[
         \mu(B_{d_0}(x,r))\le C_P r^{u_\varepsilon},\qquad
         u_\varepsilon=\frac{H_*-C_1\varepsilon}{\chi+2\varepsilon}.
                                                                    \tag{O12}
\]
Indeed a cylinder of \(k\) blocks has mass at most \(e^{-kP(H_*-C_1\varepsilon)}\). Distinct such cylinders are separated by \(c_P e^{-kP(\chi+2\varepsilon)}\), by the first different branches, the separation of \(B_i(U')\), and bounded distortion on the common inverse branch using (O10). This gives (O12) by choosing consecutive scales. Constants indexed by \(P\) may depend on the chosen block system.

For \(x\in K\) and any sufficiently close \(y\ne x\), let \(n\) be the first time of separation to a small fixed distance \(\delta\). Before and at this exit all pairs are on common inverse branches at the corresponding times since the distance at exit is at most \(L\delta\). Thus \(d_0(x,y)\asymp e^{-S_n\psi(x)}\). On the orbit of \(x\), every segment of length \(l\) has sum of \(\psi\) at least \((\chi-2\varepsilon)l-C_2P\), by (O10) with at most two incomplete blocks. The inverse branch estimate gives (O4) with
\[
       C_0=C_3 e^{C_2P},\qquad
       \sigma=\chi-2\varepsilon-a>0,\qquad
       \lambda^n\ge c_P\,d_0(x,y)^{\,a/(\chi-2\varepsilon)}.
\]
Choose \(B\) above so large that \(\sigma B>C_2+2C+1\), then \(N\) large enough. This order is valid because the segment and separation constants do not require any particular group size. By (O11) the hypothesis \(C_0\tau^{-1}e^{-\sigma M}\) small is met. The finite spatial test in §2 therefore gives
\[
                    V(x,y)^{1/2}\ge c_P d_0(x,y)^{\theta_\varepsilon},
                  \qquad\theta_\varepsilon=\frac a{\chi-2\varepsilon}<1.
\]
Use (O7) and (O12) on dyadic ordinary distance shells of radius \(t\le r\). The expected mass of pairs in the graph at distance at most \(r\) is bounded by
\[
 C_P \sum_{\substack{t\le 2r\\t\ {\rm dyadic}}}
             t^{u_\varepsilon}\min(1,(r/t^{\theta_\varepsilon})^m)
 \ \le\ C'_P (1+|\log r|)
         r^{\min(u_\varepsilon/\theta_\varepsilon,\,
                   m+u_\varepsilon-m\theta_\varepsilon)} .
\]
The last inequality follows by splitting at \(r^{1/\theta_\varepsilon}\). Finite-energy lower bounds and a countable sequence \(\varepsilon\downarrow0\) give almost surely at least
\[
                      \min(H_*/a,\ m+(H_*-ma)/\chi).
\]
This is \(m+s\) in the pressure-root range and \(h/a\) in the other range. Together with §1 this proves (O3).

## 5. Scope

The argument works by keeping enough orbits with a long interval of separation from their own short returns. A single spatial bump then detects the separation of two orbits, even if the second orbit comes close to the chosen center earlier. The two sizes of the bump distinguish that possibility by the unequal time weights. The sets and test polynomials change as the desired dimension accuracy increases. The random seed in (O1) stays the same.

In one linear circle direction, the analytic deterministic classification of [Ren and Shen](https://arxiv.org/abs/2404.06778) gives more information about specific exceptional probes. [Otani](https://arxiv.org/abs/1503.06451) studies the nonlinear scalar pressure root under related interval hypotheses. The argument here concerns an almost-sure law for the autonomous observations in (O1), including nonlinear conformal systems and affine torus maps with several expansion rates. No priority claim is made.
