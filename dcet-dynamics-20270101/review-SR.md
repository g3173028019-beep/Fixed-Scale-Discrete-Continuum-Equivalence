# Scalar resolvents, close returns and unequal discounts

I found no blocking error in [scalar-resolvent.md](scalar-resolvent.md), SR1–SR9. Sections 2–6 below combine its time-weight argument with [the spatial separation construction](autonomous.md). They give sharp affine and conformal formulas for a **single spatial seed**, including analytic perturbations and arbitrary finite lists of unequal rates with multiplicities. The upper bound for unequal rates uses a covering at two successive spatial scales.

## 1. Review of SR1–SR9

**Recurrence.** The needed return theorem holds for the *first positive shift* of the initial word, including overlapping copies. This is the convention in [Hochman's account, p. 1](https://math.huji.ac.il/~mhochman/preprints/recurrence-densities.pdf). Converting base-two logarithms to natural ones gives the stated form. The compact-core approximation of a finite entropy partition preserves its entropy rate to arbitrarily small error by the conditional entropy estimate. A sphere collar is contained in a radial interval of twice its width, so integration in the radius and Borel–Cantelli give (SR5). Taking \(l_N\asymp\log^2 N\), the probability of even one collar hit through \(3N\) is at most \(C N 2^{-l_N/4}\), summable. The linked word length \(m_N\) fits into the extra \(N\) ticks, and
\[
 20r_N^* e^{B m_N}\le20(r_N^*)^{3/4}<(r_N^*)^{1/2}.
\]
Thus a close pair at \(i<j\le2N\) gives a genuine repeated word, even when \(j-i<m_N\).

For a fixed threshold \(m\), the earlier endpoints of all such pairs belong, eventually, to the single event \(A_m\) evaluated at their orbit points. Their upper density relative to \(N\) is at most \(2\mu(A_m)\), by the ergodic theorem. Taking a countable intersection over \(m\) and then letting \(m\) grow proves density zero. The other bad endpoints have **no later neighbor**. Any two of them are separated by more than the search radius, and each can be assigned to an earlier endpoint at distance at most that radius. A compact Riemannian ball admits a uniform bound on the number of such separated points, by volume comparison at small radii. This charges the remaining endpoints to the first class with bounded multiplicity. No bound on the minimum return distance or mixing rate was used. Restricting to one positive-measure uniform set for (SR6), the collar frequency and the initial-cylinder mass upper bound gives (SR7) by the Hamming ball count.

**Covariance and entropy.** After deleting bad indices of the first path and neighbors of bad indices of the second, the cross-match is partial and injective. The radii \(1,4\) times the grid scale put any possible hit on a plateau while keeping the entire larger support inside the uniqueness neighborhood. Exceptional time indices for a scalar combination remove only boundedly many choices. It is legitimate to choose the surviving coefficient separately for each unit combination in a lower bound on the least covariance eigenvalue. For distinct rates the tail must be compared to \(M_N\), as in SR4, rather than to a single absolute exponential at the fastest rate. The return argument provides the fraction of mismatches needed in the general smooth problem.

The first-success time in SR5 need not be a stopping time for the Gaussian variables. It depends only on the pair of initial points. Integrating the two estimates on either side of the output dimension \(k\) suffices, with no endpoint estimate. Averaging the logarithmic growth over the \(p\) block offsets in SR7 uses at most two incomplete blocks per offset. This proves the strengthened distance estimate without assuming ergodicity for \(T^p\). If the mismatch threshold is decreased, the success count can only increase.

**Affine and conformal cases.** The Haar argument in SR8 uses the initial law only. For a singular matrix with \(\rho(A)>1\) the powers still have distinct spectral radii, so at least one row difference tests a uniform circle law. In (SR13) only the unstable restrictions are inverted. The \(n-1\) versus \(n\) shift in (SR14) costs only a fixed constant. In SR7 the pressure substitution gives exactly the two branches of (SR11). The general smooth bounds and entropy limit are independent of the stronger recurrence assumptions one can impose in special geometries. The results below do not assert that the general smooth entropy limit holds for analytic probes.

## 2. Sharp formulas for a shared seed

Order the rates \(0<a_1\le\cdots\le a_k\) and let \(A_j=\sum_{i=1}^j a_i\), \(A_0=0\). For each distinct rate \(a\) with multiplicity \(r\), use one of the following blocks.

* The first \(r\) powers \(R_a f,\ldots,R_a^r f\), equivalently the first \(r\) discount derivatives starting with order zero.
* The first \(r\) delays \(V_a f,(V_a f)\circ T,\ldots,(V_a f)\circ T^{r-1}\) with time weight \(e^{-aj}/(j+1)\) in \(V_a f\).

An isolated rate can use the ordinary \(R_a f\). Concatenate these blocks into \(F\), always using the **same** real seed \(f\). A multiplicity denotes genuinely different readings in the block, since duplicating a measurement cannot raise dimension.

**Theorem MS.** Take either the smooth scalar law (SR4) of [scalar-resolvent.md](scalar-resolvent.md) or the scalar version of (O1) of [autonomous.md](autonomous.md), in either case with any fixed \(C^1\) mean. For a fixed map and the indicated test, almost surely the graph of \(F\) has equal Hausdorff and box dimensions given below. The same seed may be used for countably many prescribed tests. The upper bounds hold for every \(C^1\) seed.

**Affine torus.** For the integral linear part of any affine self-map on \(\mathbb T^d\), let \(\chi_i=\max(0,\log|\eta_i|)\) with eigenvalues counted with multiplicity and \(\chi_i=0\) for zero eigenvalues. The answer is
\[
  D_{\rm aff}(\mathbf a)=
        \min_{v\ge0}\left\{\sum_{i=1}^d\max(1,v\chi_i)
                                  +\sum_{l=1}^k(1-a_l v)_+\right\}.  \tag{M1}
\]
**Conformal covering.** For the expanding conformal setting of D4 of [discount.md](discount.md), put \(\psi=\log\|DT\|\), \(h=\log\deg T\) using unsigned degree, and \(p(s)=P_T(-s\psi)\). Set \(J=\max\{0\le j\le k:A_j\le h\}\). For \(0\le j\le J\) define \(s_j\) by \(p(s_j)=A_j\), so \(s_0=d\). The answer is
\[
 \begin{aligned}
 D_0&=\max_{0\le j\le J}(j+s_j),\\
 D_{\rm conf}(\mathbf a)
      &=\begin{cases}
        D_0,&J=k,\\
        \max\{D_0,\ J+(h-A_J)/a_{J+1}\},&J<k .
        \end{cases}
 \end{aligned}                                                      \tag{M2}
\]
For equal rates the formulas specialize to (SR12) and (SR11). For example in (M2), \(s\) as a function of \(p(s)\) is convex by monotone decrease and convexity of pressure. Thus the maximum of \(j+s_j\) on an equally spaced list is at an endpoint, and when \(J<k\) the interpolation up to \(h/a\) dominates that endpoint or the base dimension does.

The proof uses the recurrence sets of [autonomous.md, §§3–4](autonomous.md) and a strengthened uniform rank test. At a single discount this also gives a route to the analytic scalar version of the delay and power results, where independent output components are unavailable.

## 3. A rank test local in time

For a real linear combination of the measurements, write \(c_a\) for its coefficient vector in the block at rate \(a\), and \(\omega_j\) for its combined time weight. Past the first \(k\) indices it has the form
\[
        \omega_j=\sum_a e^{-aj} P_a(j)/D_a(j),                    \tag{M3}
\]
where for a block of length \(r\), \(\deg P_a\le r-1\), and \(D_a(j)\) is either \(1\) or \(\prod_{l=0}^{r-1}(j-l+1)\). The numerator coefficient norm is comparable to \(|c_a|\) by the invertible binomial or partial fraction change in SR4. Omit zero blocks. For a large central index \(n\), put
\[
      W_n=\max_a e^{-an}
           \frac{\|P_a(n+\cdot)\|_{\rm coeff}}{(1+n)^{\deg D_a}} .
\]
Shifting a polynomial by \(-n\) costs at most \(C(1+n)^{r-1}\) in coefficient norm. Consequently
\[
 \begin{aligned}
 W_n&\ge c(1+n)^{-2k}
                   \left(\sum_a |c_a|^2 e^{-2an}\right)^{1/2},\\
 |\omega_{n+l}|&\le C W_n(1+|l|)^{2k}
       \begin{cases}e^{-a_1 l},&l\ge0,\\ e^{-a_k l},&-n\le l<0.\end{cases}
 \end{aligned}                                                      \tag{M4}
\]
Indeed the denominator ratio costs at most \(C(1+|l|)^k\) when both arguments exceed \(k\). For the initial finitely many indices use the bound on the original coefficients in terms of \(W_n\) and \(1+|l|\asymp1+n\).

There is an integer \(C_*\), uniform over the linear combinations and \(n\), and a set of at most \(C_*\) exceptional time indices for each combination. For a fixed integer \(L_0\), any nonexceptional \(i\in[n-L_0,n]\) and any other nonexceptional \(j\ne i\) satisfy
\[
          |\omega_i|\ge c_{L_0}W_n,\qquad
          |\omega_i-\omega_j|\ge c_{L_0}W_n .                      \tag{M5}
\]
Here \(C_*\) is independent of \(L_0\). To see this, remove integers near the initial poles and within a fixed large distance \(K\) of the real parts of all numerator roots. For an earlier surviving time \(i\) and any later surviving time \(j\), the modulus of each individual term in (M3) at \(j\) is at most \(e^{-a_1(j-i)/2}\) times that at \(i\), by bounding each factor ratio by \(1+(j-i)/K\) and using monotonicity of the denominators. On each complementary real interval the logarithmic derivative of any ratio of two distinct nonzero term moduli is the difference of the two rates up to \(O(k/K)\). Choose \(K\) large relative also to the smallest positive rate difference, when present. Remove the integers at which any such ratio lies in \([\delta/k,k/\delta]\). Their number is uniformly bounded by monotonicity with derivative bounded away from zero on a bounded number of intervals. Choose \(\delta>0\) so small that \(1-\delta>(1+\delta)e^{-a_1/2}\). The modulus of the sum now lies within factors \(1\pm\delta\) of the largest term. This proves the uniform separation of different surviving times relative to the larger modulus.

Finally, for \(i\in[n-L_0,n]\) outside those neighborhoods,
\(\|P_a(n+\cdot)\|_{\rm coeff}\le C_{L_0}|P_a(i)|\)
by factoring the polynomial and using \(|i-z|\ge K\) at every root \(z\). The denominator at \(i\) is at most \((1+n)^{\deg D_a}\). This proves (M5). The centering at \(n\) in \(W_n\) is important, since an error with an uncontrolled factor \(n^k\) could exceed the signal in this fixed-window argument.

**Spatial test.** Fix \(L_0>2C_*\). Consider two points with \(x_j=T^j x,\ y_j=T^j y\), and a large index \(n\) such that \(d_0(x_n,y_n)\ge\delta_0>0\). Suppose both orbits stay separated from their own returns at all lags \(1,\ldots,2M\) by at least \(\tau>0\), with \(M>L_0\). Suppose also
\[
    \sum_{j<n-M} (1+n-j)^{2k} e^{a_k(n-j)} d_0(x_j,y_j)
                                      \le \epsilon_0\tau .         \tag{M6}
\]
Here \(M\) is sufficiently large and \(\epsilon_0\) sufficiently small depending on the rates, \(T\) and \(\delta_0\), independently of \(n,\tau\). We can always decrease \(\tau\) to be less than \(\delta_0/(100\,\max(1,\mathrm{Lip}(T))^{L_0})\) before checking (M6).

Choose a dyadic grid scale \(\rho\) comparable to \(\tau/100\), with \(\rho\le\tau/100\), and use the two bumps of (SR4) of scales \(\rho,4\rho\). In the time window \([n-M,n+M]\), an \(x_i\) with \(n-L_0\le i\le n\) has at most one \(y_j\) within \(6\rho\), and these correspondences are injective. None is synchronous, by the lower bound at time \(n\) and Lipschitz growth through at most \(L_0\) steps. Exclude the exceptional \(i\)'s and all \(i\)'s matched to exceptional \(j\)'s. By (M5) at least one index remains. The two radii as in SR4 isolate \(\omega_i\) or \(\omega_i-\omega_j\) exactly in the window. The initial tail costs \(C\epsilon_0 W_n\) by Lipschitz continuity, (M4) and (M6). The final tail costs \(C W_n\sum_{l>M}(1+l)^{2k}e^{-a_1l}\). Fixing the constants in that order gives a signal of size at least \(c W_n\) on some bump.

For the analytic law (O1), approximate this finite family of bumps by polynomials of a fixed smooth embedding in \(C^1\), as in [autonomous.md, §2](autonomous.md). The error after division by \(W_n\) is bounded by a constant times the approximation norm, by (M4), (M6) and the fixed window length. The constant may depend on \(M,\tau\), which are fixed before \(n\). Thus either the bump coefficients themselves in (SR4) or Cauchy–Schwarz on a finite set of polynomial coefficients in (O1) give the covariance bound
\[
 \operatorname{Cov}(F(x)-F(y))
       \ \ge\ c_{M,\tau}(1+n)^{-4k}
                \operatorname{diag}(e^{-2a_l n})_{l=1}^k           \tag{M7}
\]
in positive matrix order. This follows by testing every real linear combination, with the selected bump allowed to depend on the combination. It follows by projecting onto the coordinates with \(r e^{a_l n}<1\) and using their joint Gaussian density that
\[
 \Pr\{|F(x)-F(y)|\le r\}
      \le C_{M,\tau}(1+n)^{2k^2}
                         \prod_{l=1}^k\min(1,r e^{a_l n}).          \tag{M8}
\]
The same argument applies to any initial list of coordinates, using its own last rate in (M6). Within a block, every initial sublist is again of the required type.

## 4. Proof of the affine formula

Let \(r\) be the graph scale and \(R=\log(1/r)\). At any \(n=\lfloor vR\rfloor\) with \(v\ge0\), cover the torus in adapted real Jordan coordinates by boxes of side lengths \(\min(r,e^{-\chi_i n})\) up to fixed factors. For any rate \(a_l\), the vertical diameter of its coordinate on each box is at most
\[
                   C(1+n)^C (r+e^{-a_l n}).
\]
Indeed through time \(n\) the contribution from an expanding coordinate at time \(j\) is bounded by \(C(1+n)^C e^{(\chi_i-a_l)j}\min(r,e^{-\chi_i n})\), maximized up to the polynomial at an endpoint. Nonexpanding coordinates use the \(r\) bound, and the ordinary tail uses \(e^{-a_l n}\). Counting boxes and the vertical cost and optimizing \(v\) gives the upper box bound in (M1).

For the lower bound assume \(\chi_{\rm max}>a_1\), the only nontrivial case. Take the measures from [autonomous.md, §3](autonomous.md) with return lags through \(2M\). They have
\[
       \mu_M(B_{d_0}(x,t))\le C_M t^{d-\epsilon_M},\qquad
       \epsilon_M\to0,\qquad \tau\ge c M^{-C}.
\]
The return condition holds on the entire support. We consider pairs there of ordinary distance at most \(r\).

Write \(w\) for the small displacement, and take the **largest** index \(j\) for which the discounted distance \(d_{a_j}(x,y)\) exceeds \(r(1+R)^K\), with a fixed sufficiently large exponent \(K\). When such an index exists, split \(w=w_f+w_s\) at the modulus \(e^{a_j}\) as in [discount.md, D2](discount.md). Let \(n\) be the first exit of the fast lift to a small fixed radius in a norm uniformly expanded by \(u>e^{a_j}\) on that subspace. The slow contribution to \(d_{a_j}\) is \(O(r(1+R)^{C_0})\) by the Jordan estimate, and the fast one is comparable to \(e^{-a_j n}\). Hence for \(K>C_0+1\),
\[
              e^{-a_j n}\gtrsim r(1+R)^K,\qquad n\le C R.          \tag{M9}
\]
All constants may be uniform over the finite list of rates. The slow lift at time \(n\) has size at most \(C(1+n)^d e^{a_j n}r=o(1)\) for sufficiently large \(K\). The full displacement at time \(n\) therefore has ordinary length bounded below by a fixed \(\delta_0>0\), and its unwrapped lift \(A^n w\) is bounded. The exit index tends uniformly to infinity as \(r\downarrow0\).

To apply (M6) to the first \(j\) coordinates, the fast part of its sum is at most \(C\sum_{l>M}(1+l)^{2k}(e^{a_j}/u)^l\), which is negligible compared with \(\tau\) for all sufficiently large \(M\). The slow part is at most \(C r e^{a_j n}(1+n)^{2k+d+1}=o(1)\) by (M9) upon increasing \(K\) once. For each fixed \(M\) this proves (M6) for all sufficiently small \(r\). Thus (M8) applies to that initial list. For omitted indices \(l>j\) one has \(\delta_0 e^{-a_l n}\le d_{a_l}(x,y)\le r(1+R)^K\). Their factors in (M8) can therefore be inserted at the price of a power of \(1+R\).

At fixed \(n\), the bounds \(|w|\le r\) and \(|A^n w|\le C\) put the initial point in a rectangle of side lengths bounded by \(C(1+R)^d\min(r,e^{-\chi_i n})\), using inverse powers on the expanding blocks. As in the proof of (O8)–(O9), the mass is bounded by
\[
          C_M(1+R)^C r^{-C'\epsilon_M}
                         \prod_i\min(r,e^{-\chi_i n}),
\]
since the shortest chosen side is at least a fixed power of \(r\) by \(n\le CR\). Multiply by (M8) with its logarithmic losses. Each term has exponent at least (M1), apart from the displayed loss, by putting \(v=n/R\). There are \(O(1+R)\) indices.

When no index qualifies, the pair lies in the \(d_{a_1}\)-ball of radius \(r(1+R)^K\). The outer rectangle in (D3) gives the same bound with \(v=1/a_1\), all vertical factors one. Consequently the expected graph close-pair mass is at most
\(C_M(1+R)^C r^{D_{\rm aff}-C'\epsilon_M}\).
The finite-energy criterion as in SR8 and a countable sequence \(M\to\infty\) give (M1).

## 5. The conformal lower bound

For a Gibbs measure in D4 of [discount.md](discount.md), let its entropy and mean expansion be \(H_*,\chi\). For any initial list of \(j\ge1\) measurements with \(\chi>a_j\), the argument gives
\[
   \dim_H\operatorname{graph} F
       \ \ge\ \inf_{v\ge1/\chi}
                  \left[H_*v+\sum_{l=1}^j(1-a_l v)_+\right].       \tag{M10}
\]
Here we use \(H_*>0\) and pressure parameter with \(p(s)>0\), which hold at all measures needed for this bound.

For detail, use the block sets of [autonomous.md, §4](autonomous.md) with a small \(\epsilon>0\) so \(\chi-2\epsilon>a_j\). The large block length \(P\) is fixed before taking any measurement scale. In that construction choose the cyclic group count large enough to give return avoidance through \(2M=2BP\) with \(\tau=c_1 e^{-C_1 P}\). The constant \(C_1\) does not depend on \(B\). For any close pair in the block set let \(n\) be its first separation to the fixed radius. The segment bounds there give (M6) with last rate \(a_j\), since the left side is bounded by
\[
       C e^{C_2P}
             \sum_{l>M}(1+l)^{2k} e^{-(\chi-2\epsilon-a_j)l}.
\]
Choose the integer \(B\) large enough and then \(P\) sufficiently large. The Frostman exponent for the set measure is \(u_\epsilon=(H_*-C_3\epsilon)/(\chi+2\epsilon)\). At ordinary distance comparable to \(t\), one has \(n\le(\log(1/t)+C_P)/(\chi-2\epsilon)\).

Summing (M8) over dyadic \(t\le2r\) therefore gives an expected close-pair bound at graph scale \(r\) of
\[
   C_P\sum_t (1+|\log t|)^C t^{u_\epsilon}
                 \prod_{l\le j}\min(1,r t^{-a_l/(\chi-2\epsilon)}).
\]
Writing \(t=r^b\), the exponent is \(u_\epsilon b+\sum_{l\le j}(1-a_l b/(\chi-2\epsilon))_+\), with \(b\ge1\) up to the constant factor in \(t\). Beyond a fixed multiple of \(|\log r|\) dyadic indices the tail is geometric, and the other indices cost only logarithmic factors. The energy criterion and \(\epsilon\downarrow0\) prove (M10) on substituting \(v=b/\chi\). The minimizers stay bounded since \(H_*>0\).

If \(D_0>d\), choose the first \(j\) attaining \(D_0=j+s_j\). Its Gibbs measure at \(s_j\) has \(H_*=A_j+s_j\chi\). The variational inequality \(s_{j-1}\ge(H_*-A_{j-1})/\chi\) shows \(\chi>a_j\), since otherwise \((j-1)+s_{j-1}\ge j+s_j\). The expression in (M10) is at least \(j+(H_*-A_j)v\ge j+s_j\).

If \(J<k\) and \(E=J+(h-A_J)/a_{J+1}>D_0\), take the maximal entropy measure. Its mean expansion \(\chi\) satisfies \(\chi>a_{J+1}\), because \(D_0\ge J+s_J\ge J+(h-A_J)/\chi\). For \(j=J+1\) in (M10), the minimum occurs at \(v=1/a_{J+1}\) by the piecewise linear slopes, and equals \(E\). Projection to the base covers the remaining cases.

## 6. The conformal upper bound

Write \(S_l=S_l\psi\), \(V\) for normalized Riemannian volume and \(R=\log(1/r)\). We first record the integration bound for the first \(J\) rates. For \(0\le X\le R+C\), one has
\[
 \sum_{0\le n_J\le\cdots\le n_1\le C'(1+R)}
       \int_{\{S_{n_1}\le X\}}
            \prod_{i=1}^J e^{S_{n_i}-a_i n_i}\,dV
          \ \le C''(1+R)^J e^{(D_0-d)X}.                         \tag{M11}
\]
For \(J=0\) take the expression as one. To check each term, set \(n_{J+1}=0\), \(l_i=n_i-n_{i+1}\), and \(\Delta_i=S_{n_i}-S_{n_{i+1}}\). Change variables by \(T^{n_1}\). The product including the inverse Jacobian has exponent
\[
   \sum_{i=1}^J[(i-d)\Delta_i-A_i l_i]
   =(D_0-d)S_{n_1}
                +\sum_{i=1}^J[-(D_0-i)\Delta_i-A_i l_i].
\]
The first factor contributes at most \(e^{(D_0-d)X}\). In the preimage sum for the remaining factors, compose the positive transfer operators for the successive intervals. Since \(D_0-i\ge s_i\), each normalized operator \(e^{-A_i l_i}\mathcal L_{D_0-i}^{\,l_i}\) has norm on continuous functions bounded uniformly by the Gibbs transfer estimate \(p(D_0-i)\le A_i\). There are at most \(J\) factors. This proves (M11).

Suppose now \(J<k\), put \(b=a_{J+1}\), \(N=\lfloor R/b\rfloor\), and for each center \(x\) choose a maximizing time \(l\) for
\[
           M(x)=\max_{0\le u\le N}e^{S_u(x)-bu}.
\]
Let \(n\) be the first time with \(S_n(x)\ge R+\log M(x)\). Then \(n\ge N\), since \(S_N(x)\le R+\log M(x)\) and \(\psi\) is positive. Also \(n=O(1+R)\) and \(S_n(x)\le R+\log M(x)+C\).

Use ordinary balls of radii \(c r/M(x)\) with \(c>0\) sufficiently small. The inverse branch estimates of D4 put these balls and their fivefold enlargements on the branch through time \(n\), with bounded distortion throughout. Select a disjoint subfamily whose fivefold enlargements cover the manifold. At any rate \(a_i\ge b\) with \(i>J\), the corresponding oscillation on each enlargement is \(O(r(1+R)^C)\). Up to time \(N\) this follows from the defining maximum \(M(x)\) and the polynomial time weights. The later tail is \(O((1+R)^C e^{-bN})\). For \(i\le J\), use
\[
           M_i(x)=\max_{0\le u\le n}e^{S_u(x)-a_i u}\ge M(x).
\]
The full oscillation is at most \(C(1+R)^C r M_i(x)/M(x)\), since this quantity covers even the tail at \(n\) by the definition of \(n\). Thus the graph over this enlarged ball can be covered at radius comparable to \(r\) with at most \(C(1+R)^C\prod_{i\le J}(M_i/M)\) boxes.

Each maximizing time for \(M_i\) can be chosen at least \(l\). Indeed up to \(l\), \(S_u-bu\) is maximized at \(l\) and \(b-a_i\ge0\). Moreover choose the largest maximizing time at each rate. These times are nonincreasing as the rates increase, by comparing the two corresponding affine functions of the rate. Write them \(l+n_i\), \(n_1\ge\cdots\ge n_J\ge0\). Then
\[
       \prod_{i=1}^J(M_i/M)
       = e^{(J b-A_J)l}
               \prod_{i=1}^J e^{S_{n_i}(T^l x)-a_i n_i},\qquad
       S_{n_1}(T^l x)\le R-b l+C .
\]
Omit the last condition for \(J=0\). Divide the graph cost per ball by its ordinary volume \(\asymp r^d M^{-d}\) and integrate on the disjoint balls. All partial sums in this estimate vary by bounded amounts on each such ball by distortion. Grouping by \(l,n_i\), the resulting integrals contain the additional factor \(r^{-d} e^{d(S_l-b l)}\) from this division. Change variables by \(T^l\). The Jacobian cancels \(e^{d S_l}\), and the sum over preimages gives \(e^{hl}\). Dropping the ball restrictions except the displayed partial-sum constraint and applying (M11) gives a covering bound
\[
       C(1+R)^C e^{dR}
        \sum_{l=0}^N
        e^{[h-A_J+(J-d)b]l}
        e^{(D_0-d)(R-b l)}.
\]
The exponent is affine in \(l\), so the maximum is at one endpoint. Its exponential growth in \(R\) is exactly the bound in (M2). For \(J=k\) take ordinary balls of radius \(cr\), \(M=1\), \(l=0\), and \(n\) the first crossing of \(R\). The same argument uses (M11) directly, with no second group of rates. This proves the upper box bound and completes the theorem.

## 7. Consequences and limitations

In the conformal case, the transition from pressure to entropy depends on the **partial sums of discounts**. For example, on a degree-\(b\) expanding circle and \(a_1<a_2\) with \(a_1<\log b<a_1+a_2\), the two-output graph dimension is
\[
              1+\max\{p^{-1}(a_1),(\log b-a_1)/a_2\}.
\]
The scalar first output already records the pressure root. The second changes dimension precisely when the interpolated entropy term is larger. For the constant derivative \(b\) and \(a_2\ge\log b\), it adds no dimension, in agreement with the affine formula.

The distinction between the constructions remains useful. The few-close-returns argument in SR3 needs no local hyperbolicity of a general smooth map and tolerates bad orbit times of zero density. The recurrence sets in [autonomous.md](autonomous.md) lose arbitrarily little dimension in the two geometries here and keep each required spatial fit at a fixed resolution. That is what permits analytic spatial perturbations in Theorem MS. Neither argument gives a probability-one assertion for all maps and all discounts simultaneously.
