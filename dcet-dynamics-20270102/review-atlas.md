# Intrinsic regularity and the descriptive complexity of heat recognition

The finite polynomial test in [AR](atlas.md) is valid. The schedule of degree and coefficient bounds is needed there for the smooth geometric witnesses. **All mark regularity can be removed from the witness search and tested directly on the word law**, even in nonseparating experiments. Both continuity and smoothness are detected by countable intersections of countable unions of closed sets, denoted \(\boldsymbol\Pi^0_3\). This complexity is sharp already for a single fixed circle with one binary sensor, when conditioning on the existence of a measurable ordinary heat realization. The explicit continuity test uses small positive times and finite auxiliary records. It needs neither chart locations nor a description of fibers.

**Guide to the results.** The AR audit and the first-derivative support proof are in §7. Sections 1–2 remove mark regularity from the compact search and recover the full oscillation modulus. Sections 3–4 contrast dimension one with the obstruction from the smoothness of the geometry itself in every dimension \(d\ge2\). Sections 5–6 prove Borel recognition for accessible models and the dimension-retaining orbifold class. Sections 8–9 give Borel selection and finite Borel ranks for cyclic models even without positive reconstruction. Section 10 gives sharp classifications for real analytic geometry, including joint fixed-spacing placement. For fractal functions, §11 gives exact graph tubes, Hausdorff and packing lift formulas, and the sharp role of the measured quotient for box dimensions.

The unrestricted arbitrary-smooth-geometry test is analytic in the descriptive-set-theoretic sense by AR and is \(\boldsymbol\Pi^0_3\)-hard for \(d\ge2\), even with one binary eigenfunction sensor. Whether the whole set is Borel remains open here. The trace vector in AT and AF is extra data in the general case, while in the cyclic case it is calculated from the word table. The word-only classifications retain the positive tick and never divide a microscopic transition.

## 1. Two intrinsic regularity tests

Use the ordinary heat convention of AR, a finite alphabet, a closed connected smooth manifold, normalized volume \(\mu\), \(L=-\Delta\) and \(K_t=e^{-tL}\). In this section the likelihoods \(\ell_i\) need only be measurable, nonnegative and sum to one almost everywhere. Representatives, whenever continuous, automatically obey the likelihood conditions everywhere by full support. The table consists of all stationary words at one positive step, with the metric rescaled to give step one. We use the product topology on these coordinates. Tests stated on tables with a measurable realization will in fact be restrictions of tests on the ambient product of unit intervals.

**Lemma AV.** For fixed strictly positive rational gaps every prescribed word entry is a uniform limit on these tables of rational linear combinations of original entries, with computable error bounds. This also applies to a bounded statistic of a finite record at such gaps.

**Proof.** On \([0,1]\) approximate \(x^t\), \(t>0\) rational, by rational polynomials with zero constant term. For instance use binomial Bernstein approximation with the coefficient at zero fixed. For \(t\le1\), the error before coefficient rounding at degree \(N\) is at most \((4N)^{-t/2}\) by the \(t\)-Hölder inequality and binomial variance. For \(t>1\) it is at most \(t/(2\sqrt N)\). Round all other coefficients in Bernstein form to a common rational tolerance. Apply the polynomials to \(K_1\), expanding their powers by inserting unmeasured slots. If the uniform error of each approximation is \(\eta\) and there are \(m\) gaps, the product error is at most \(m\eta(1+\eta)^{m-1}\) by telescoping and the contraction bounds. Sum with the absolute coefficients of a statistic for its error. At no step does one need a zero gap or a simultaneous second readout.

### 1.1. Continuity from a one-sided prediction test

For one letter let \(f=\ell_i\). Write \(X_t\) for the stationary heat process. For rational \(t,\epsilon>0\) put
\[
       Q_\epsilon(t)=\mathbb E(f(X_0)-f(X_t)-\epsilon)_+ .
\]
Although this involves raw likelihoods, its exact value is **lower semicontinuous** as a function of the table, in the following precise sense. Take any finite list of auxiliary observation times rational and strictly before \(0\) or strictly after \(t\). For each subset of their possible records use its indicator \(H\). If \(Y_s\) denotes the indicator of letter \(i\) at time \(s\), then
\[
    Q_\epsilon(t)=\sup_H
        \mathbb E\big[H(Y_0-Y_t-\epsilon)\big].                \tag{AV1}
\]
The right side uses only distinct positive gaps, after shifting the earliest time to zero. In particular for rational \(b\) the comparison \(Q_\epsilon(t)\le b\) is an intersection of closed linear inequalities in finite table coordinates. For each \(H\) and each rational approximation of Lemma AV with a certified error, compare the approximation to \(b\) plus that error. One sequence of approximations with errors tending to zero for each \(H\) suffices.

For the upper bound in (AV1), condition on the hidden path and the auxiliary emissions. Endpoint emissions are conditionally independent of the auxiliaries. For equality, average \(m\) indicators just before \(0\) and \(m\) just after \(t\), denoting the averages by \(U,V\). The conditional variance of each average given the hidden path is at most \(1/(4m)\). Choose distinct rational times approaching the two endpoints in shrinking neighborhoods. Then \(U,V\) tend in \(L^1\) to \(f(X_0),f(X_t)\), respectively, since
\[
     \mathbb E|f(X_s)-f(X_0)|^2
          =2\langle f,(I-K_{|s|})f\rangle\longrightarrow0 .
\]
Use \(H=\mathbf1_{\{U-V>\epsilon\}}\). The loss relative to the positive part is bounded in expectation by the sum of the two \(L^1\) errors. This proves (AV1), including on the threshold event.

**Theorem ACt.** A measurable ordinary heat realization has a continuous representative of the likelihood \(f\) if and only if the table passes
\[
       \forall j\ge1\quad\exists M\ge1\quad\forall n\ge M,
            \qquad Q_{1/j}(1/n)\le 2^{-\lfloor n/M\rfloor}.    \tag{AV2}
\]
Hence if one measurable realization admits a continuous representative, every such realization does, regardless of dimension. This is a \(\boldsymbol\Pi^0_3\) test consisting entirely of comparisons of finite linear statistics to rational bounds.

**Proof.** We use the [pointwise Varadhan formula and integrated Davies bound](https://www.math.uni-bielefeld.de/~grigor/cornell-lect.pdf#page=6). For the kernel with respect to \(\mu\), the first gives \(4t\log k_t(x,y)\to-d(x,y)^2\) off the diagonal, since normalization adds only a constant to the logarithm. The second bounds the joint probability of measurable sets \(U,V\) by \(\sqrt{\mu(U)\mu(V)}\exp(-d(U,V)^2/(4t))\). If the contributing pairs have distance at least \(b>0\), partition the manifold into finitely many measurable pieces of diameter at most \(\delta<b/2\). Every product piece meeting these pairs has its two factors at separation at least \(b-2\delta\). Summing the integrated estimate gives exponential decay at this exponent. If \(f\) is continuous such a positive \(b\) exists at each fixed threshold \(1/j\), proving (AV2).

For the converse consider the compact support of \((x,f(x))_*\mu\) in \(M\times[0,1]\), using \(M\) now for the manifold. Its projection to \(M\) is onto by full support. Singleton vertical sections everywhere give a continuous representative by compactness. Otherwise there are two support points over the same \(x\), with values separated by more than \(2/j\) for some \(j\). For every sufficiently small radius \(\delta>0\), take positive-measure sets near the two values inside the ball of radius \(\delta\) at \(x\), so that the integrand in \(Q_{1/j}\) on their ordered product is bounded below by a fixed positive number. The lower short-time estimate on this product implies
\[
       \liminf_{n\to\infty} n^{-1}\log Q_{1/j}(1/n)
                        \ \ge\ -(2\delta)^2/4 .
\]
Indeed multiply the integrand, including the heat kernel, by \(\exp(n((2\delta)^2+\eta)/4)\) for any \(\eta>0\), and use the pointwise formula and Fatou's lemma. The sets need have no uniform mass as \(\delta\) shrinks, since the limit is first taken for fixed sets. Letting \(\delta\downarrow0\) contradicts (AV2). This proves the claim.

### 1.2. The full intrinsic oscillation modulus

In fact let \(\Gamma\) denote the compact graph support used in that proof, and set
\[
      d_\epsilon=\inf\{d(x,y):(x,u),(y,v)\in\Gamma,\ u-v>\epsilon\}.
\]
The same two estimates, now using small fixed neighborhoods of any eligible pair for the lower bound and the infimum for the upper bound, give
\[
     d_\epsilon^2=\lim_{n\to\infty}-\frac4n\log Q_\epsilon(1/n).
                                                                  \tag{AV3}
\]
Both sides are infinite for an empty eligible set. The logarithm of a positive constant depending on the two neighborhoods disappears before those neighborhoods are shrunk. It follows that the table gives the entire function
\[
 \begin{aligned}
    \omega(r)
     &=\max\{|u-v|:(x,u),(y,v)\in\Gamma,\ d(x,y)\le r\}\\
     &=\inf_{s>r}\sup\{\epsilon\in\mathbb Q_{>0}:d_\epsilon<s\},
 \end{aligned}
\]
where the empty supremum is zero. For each \(s\) the inner expression is the supremum with \(d(x,y)<s\), and compactness gives the outer passage. For continuous marks this is exactly the ordinary modulus of continuity, including its constants in the rescaled heat distance. In particular all measurable heat realizations have the same modulus of the closed graph support. Rational linear combinations of the likelihoods use the same proof with bounded endpoint statistics. No injectivity or gradient rank was used.

For each fixed rational \(0<\alpha\le1\) the existence of an \(\alpha\)-Hölder representative is an \(F_\sigma\) test on the measurable class. Specifically require
\[
   \exists B\in\mathbb N_{\ge1}\quad \forall k,n\ge1,\qquad
     Q_{2^{-k}}(1/n)\le
         B\,2^{-\lfloor n/(B\,2^{\lceil2k/\alpha\rceil})\rfloor}. \tag{AV4}
\]
The forward implication uses a uniform tail bound
\(\Pr\{d(X_t,X_0)>r\}\le C\exp(-c r^2/t)\) for \(0<t\le1\). Here is a direct proof. In a fixed smooth compact embedding, intrinsic distance is bounded by a constant times the ambient chord, locally by the inverse chart bounds and globally by compactness. For each signed coordinate \(h\) use \(\Delta e^{\theta h}\le(A\theta+B'\theta^2)e^{\theta h}\) for \(\theta>0\), with \(A,B'\) respectively uniform bounds on the Laplacian magnitude and squared gradient, taken positive. Heat comparison and Markov's inequality give a conditional tail at increment \(u>0\) bounded by \(\exp(-\theta u+(A\theta+B'\theta^2)t)\). Take \(\theta=u/(2B't)\), absorb the bounded linear term for increments in the coordinate range, and sum over finitely many signed coordinates. This proves the tail bound. A Hölder increment above \(2^{-k}\) requires distance at least a constant times \(2^{-k/\alpha}\), giving (AV4). Conversely (AV3) and (AV4) give \(d_{2^{-k}}\ge c_B 2^{-k/\alpha}\) uniformly. All vertical sections are singletons and choosing a dyadic threshold strictly below and at least half of a given nonzero increment proves the Hölder estimate.

### 1.3. A separate smoothness test using only two letters at a time

For the one-step heat operator \(K=K_1\), take
\[
        P_{k,m}(z)=\big[1-(1-z)^m\big]
              \left(\sum_{j=1}^m(1-z)^j/j\right)^{2k}.
\]
It has rational coefficients and zero constant term. On \(0<z\le1\) these values increase to \((-\log z)^{2k}\). Thus the test
\[
       \forall k\ge1\quad\exists B\ge1\quad\forall m\ge1,
                   \qquad\langle f,P_{k,m}(K)f\rangle\le B       \tag{AV5}
\]
is a \(\boldsymbol\Pi^0_3\) condition using finite rational combinations of two-letter probabilities at strictly positive integer separations. Indeed injectivity of \(K\) and the spectral theorem identify the supremum over \(m\) with \(\|L^k f\|_2^2\), allowing infinity. Smooth functions pass by integration by parts. Conversely finiteness for every \(k\) gives a smooth representative by elliptic regularity for the closed smooth manifold and Sobolev embedding. For example apply the elliptic estimate for \(1+L\) iteratively to finite spectral truncations, Cauchy in every graph norm and hence in every integral Sobolev norm. Apply this test separately to the finitely many letters. The test is intrinsic on the entire measurable ordinary heat class, in every smooth dimension at once.

## 2. A compact polynomial test for measurable likelihoods

Keep (AR2)–(AR6), including the ambient cube, moment bounds and approximation sequence for \(r\) alone. Fix its parameters \(d,q,D\), and denote by \(m\) the ambient dimension. Delete all likelihood polynomials and their regularity schedules.

**Theorem AM.** With the same fixed geometry parameters, measurable likelihoods suffice for a compact finite-polynomial test of the word table. More precisely, there are nested finite polynomial tests whose simultaneous feasibility is equivalent to the existence of a geometric witness with these parameters and a measurable likelihood tuple. Their table set is closed. For the continuous and smooth versions, intersect that set with (AV2) or (AV5), respectively. No unknown sequence of bounds for the likelihoods is required.

### 2.1. Uniform control of the one-step outputs alone

Write \(S=\operatorname{supp}\mu\) as in AR. From \(m,q,D(1)\) take a rational upper bound \(B\ge1\) for the Euclidean bilinear operator norm of \(D^2r\) on the cube. A bound for all coordinate second derivatives from the first polynomial plus two suffices after multiplying by \(m^2\). On the submanifold of (AR2)–(AR3),
\[
    |(I-P_x)(y-x)|\le B|y-x|^2/2,\qquad x,y\in S.              \tag{AM1}
\]
This follows by Taylor expansion of \(r(y)-r(x)=y-x\). The second fundamental form has norm at most \(B\). Indeed twice differentiate the identity \(r(\gamma)=\gamma\) along curves in \(S\), or differentiate \(P\) along the tangent bundle. The Gauss equation gives \(\operatorname{Ric}\ge-Rg\) with \(R=2dB^2\).

For \(0\le u\le1\) the one-step heat output \(y=K_1u\) has
\[
                     \|\nabla y\|_\infty\le\sqrt{R+1}.
\]
For smooth input put \(v=K_tu\). The Bochner identity gives
\[
  (\partial_t-\Delta)\big(t|\nabla v|^2+(R+1)v^2\big)
        \le(1+2Rt-2(R+1))|\nabla v|^2\le0,\qquad 0\le t\le1 .
\]
Apply the maximum principle. For bounded measurable input start with \(K_\eta u\) and use smooth convergence of the heat outputs at positive time. This argument controls all \(y_w\) in AR, since the true word recursion stays between zero and one.

For any \(z\) at distance at most \(1/(2B)\) of \(S\), every nearest point \(x\) satisfies \(z-x\perp T_x S\). Comparing two such pairs \(z,x\) and \(z',x'\), (AM1) gives
\[
          (z-z')\cdot(x-x')\ge\tfrac12 |x-x'|^2 .
\]
Thus the nearest point is unique and the projection is \(2\)-Lipschitz there. For \(|x-x'|\le1/B\) project the straight chord, obtaining a path in \(S\) of length at most \(2|x-x'|\). For longer chords bound the output difference by one. Consequently every \(y_w\) is Lipschitz for the ambient metric with one rational bound, for instance \(A=2(R+1)+B\). The infimum of \(y_w(z)+A|x-z|\) over \(z\in S\), clipped to \([0,1]\), extends it with that bound to the cube.

### 2.2. Multiplication without any continuity witness for marks

Use unknown moments of finite positive measures \(\mu_i\) on \(C'\), imposing \(\sum_i\mu_i=\mu\) in moments. Apply the same Bernstein positivity and coordinate bounds as in AR §4, with masses between zero and one. They give \(\mu_i=\ell_i\mu\) for a measurable probability tuple by domination.

For every word \(w\) and \(k\ge1\) introduce a scalar Bernstein polynomial \(F_{w,k}\) on \(C=[-q,q]^m\), of degree \(N_k\) in each variable, with Bernstein coefficients in \([0,1]\). Take a specified integer
\[
                   N_k\ \ge\ 4^k A^2 q^2 m .
\]
The true extension of \(y_w\) has a Bernstein approximation of this form to uniform error \(2^{-k}\), by the expected Euclidean distance of the scaled binomial sample from its mean. Its squared mean distance is at most \(q^2 m/N_k\). The coefficients here are free variables with a known compact box and degree bound.

For \(f=\sum_\beta c_\beta x^\beta\) a rational test polynomial put \(M_f=\sum_\beta|c_\beta|(1+q)^{|\beta|}\). In place of (AR7) require
\[
\begin{aligned}
    |y_w(f)-\textstyle\int F_{w,k} f\,d\mu|&\le2^{-k} M_f,\\
    |v_{iw}(f)-\textstyle\int F_{w,k} f\,d\mu_i|&\le2^{-k} M_f,\\
                       v_{iw}(1)&=p[iw].
\end{aligned}                                                     \tag{AM2}
\]
These are finite polynomial comparisons for each fixed set of indices. The true bounded outputs give necessity. For sufficiency in the simultaneous limit, (AR4) gives \(y_w\in L^2(\mu)\). The first comparison implies \(F_{w,k}\rightharpoonup y_w\) in \(L^2(\mu)\) as \(k\to\infty\), by polynomial density and the uniform norm bound on \(F_{w,k}\). Against the fixed vector \(f\ell_i\in L^2(\mu)\), weak convergence now gives \(v_{iw}(f)=y_w(f\ell_i)\) by the second comparison. This avoids passing a product of two weakly convergent unknown functions through an integral. The exact word recursion of AR follows.

Enumerate these additional tests jointly with the remaining AR tests, retaining variables across levels. All new coefficients and moments have compact boxes. The new comparisons are exact with their own displayed tolerances, and the \(r\)-dependent tests use the same error propagation as AR. Nested compactness gives the simultaneous solution. The set of tables at fixed \(d,q,D\) is closed by compact projection. This proves AM.

## 3. Sharp regularity complexity and the complete one-dimensional answer

Use continuous reductions from Cantor space. Recall two elementary benchmark sets. Eventual zero in one binary row is \(F_\sigma\)-complete. Indeed for an increasing union of closed sets, at stage \(n\) take the least index at most \(n\) whose closed set meets the current length-\(n\) cylinder, or \(n+1\) if none. These indices are nondecreasing and stabilize exactly on the union. Output a one for each strict increase. Applying this separately to countably many rows proves that
\[
    \mathcal R=\{b\in\{0,1\}^{\mathbb N\times\mathbb N}:
                         \text{each row is eventually zero}\}
\]
is \(\boldsymbol\Pi^0_3\)-complete. Completeness below means in the ambient table space with hardness under these reductions. The lower-bound examples can all be chosen mixing.

### 3.1. Fixed geometry

For a fixed smooth compact heat manifold, the set of measurable-likelihood tables is compact. Indeed the likelihood tuples form a weak-star compact subset of the unit ball of the finite product of \(L^\infty\) spaces, metrizable by separability of \(L^1\). Word formation is continuous in this topology. In the recursion of AR, bounded weakly convergent \(L^2\) vectors become strongly convergent after the compact heat step. Multiplication by a weak-star convergent sequence of likelihoods then gives weak convergence again, by testing against any \(L^2\) vector and using the \(L^1\) product with the strong limit. This proves the claim. The same proof works for a compact family of geometries on a common space with uniformly equivalent volume densities converging uniformly and positive heat steps varying in operator norm on the common \(L^2\) space.

For any countable union of such compact families, or of the fixed geometry profiles of AM, measurable recognition is \(F_\sigma\). By (AV2), (AV4), (AV5), the classes with continuous or smooth likelihoods are \(\boldsymbol\Pi^0_3\), and that with a prescribed rational Hölder exponent is \(F_\sigma\). Intersecting with the placement test ED for fixed \(n\), with or without detailed balance, preserves these upper bounds since the heat laws are ergodic.

All three regularity bounds are sharp already on the fixed standard circle. Here and below a scalar \(f\) bounded in \([0,1]\) can be encoded by the two positive likelihoods \((1\pm f/2)/2\). For measurable data varying in \(L^1\) the table varies continuously. Indeed each fixed word changes by at most the sum over its slots of the \(L^1\) changes in the corresponding likelihoods by telescoping on the stationary hidden path.

* For continuity, take pairwise disjoint small arcs for the rows \(r\ge1\). In each choose disjoint smaller intervals indexed by \(s\ge1\), approaching an interior point of the row arc with a nonempty gap between successive intervals. In each interval with \(b_{r,s}=1\) put a smooth bump of height \(2^{-r}\), zero outside, and add them. This map is continuous in \(L^1\) by summability of the disjoint lengths. If every row is eventually zero the sum is continuous by uniform convergence of the row truncations. If a row is infinite, a continuous representative is impossible by the values attained on the open bumps and gaps on approach to the same point. ACt rules out continuous representatives in **any** measurable heat realization.
* For smoothness, in the same intervals of lengths \(\delta_{r,s}<1\), put rescaled copies of a fixed nonzero smooth compactly supported bump on \((0,1)\), of height \(2^{-r}\delta_{r,s}^{\,r}\). The functions depend continuously on \(b\) in the uniform norm. When every row is eventually zero, for each fixed derivative order \(j\) only finitely many active terms come from rows \(r\le j\). The other derivatives have size at most \(C_j 2^{-r}\delta_{r,s}^{\,r-j}\) on disjoint supports, giving uniform convergence of the series of derivatives. If row \(r\) is infinite the \(r\)-th derivative on its individual bumps has a fixed positive oscillation, incompatible with a smooth representative. Test (AV5) excludes any alternative smooth-mark model.
* For \(\alpha\)-Hölder regularity, take a single row with lengths at most \(2^{-s^2}\), heights \(2^{-s}\), one bump per active digit. The functions are always continuous and vary continuously in the sup norm. Finite support gives smoothness, whereas infinite support gives unbounded \(\alpha\)-Hölder quotients. Use (AV4).

Products with unobserved flat circles give these same hard instances for every positive dimension, and the intrinsic exclusions still apply across all dimensions.

### 3.2. Unknown one-dimensional geometry

**Theorem A1.** On closed connected smooth one-manifolds of arbitrary length, measurable-likelihood recognition is \(F_\sigma\)-complete. Continuous and smooth recognition are each \(\boldsymbol\Pi^0_3\)-complete. Fixed rational Hölder recognition for \(0<\alpha\le1\) is \(F_\sigma\)-complete.

Every such manifold is an arclength circle. In a common angular coordinate the heat eigenvalues are \(e^{-\lambda j^2}\), with \(\lambda>0\) absorbing length and tick. They vary in operator norm for \(\lambda\) on compact positive intervals by the uniform tail estimate. Thus §3.1 gives all upper bounds and the regularity lower bounds.

For the remaining measurable hardness, given a binary sequence \((b_j)_{j\ge1}\) truncate at \(m\) and take the length \(2\pi 2^m\) circle with binary likelihoods
\[
            \ell_\pm(x)=\tfrac12\ \pm
                         \sum_{j=1}^m 2^{-j-2} b_j\cos(2^{-j}x).
\]
Increasing the length by doubling without adding the new term preserves every word by the circle cover. The error from all later terms is uniformly bounded by the length of the word times the amplitude tail, independently of any intervening unmeasured times. Consequently the limiting table depends continuously on the sequence. Each such limit is mixing by first approximating two fixed blocks uniformly in their separation and then using mixing on the finite circle. If the sequence is eventually zero the table is realized on a finite-length circle with smooth marks. Otherwise the centered plus-letter correlation at lag \(l\) is
\[
                   \tfrac12\sum_{j\ge1} 2^{-2j-4} b_j
                                               e^{-l\,4^{-j}} .
\]
It admits no exponential decay bound since the active rates approach zero. Every positive-dimensional closed connected smooth heat manifold has a positive first nonzero energy, giving exponential decay for every bounded centered mark. Thus the infinite case has no realization at **any** such dimension, even with measurable marks. This proves A1.

## 4. Smooth geometry already carries a third-level obstruction

The regularity lower bounds above used a rough observable on a fixed smooth manifold. Here the observed coordinate is always a single eigenfunction of fixed energy. The obstruction is in the geometry, even if the test allows arbitrary measurable readout.

**Theorem AG.** For every fixed \(d\ge2\), ordinary closed connected smooth heat recognition with measurable likelihoods is \(\boldsymbol\Pi^0_3\)-hard. The same holds for continuous or smooth likelihoods and for the union over all dimensions. The reductions use binary stationary mixing laws. On each positive instance the two likelihoods are affine functions of one smooth eigenfunction of energy one on a smooth two-torus, lifted by a flat product for larger \(d\). On every negative instance no smooth closed connected manifold in any dimension can realize the law even measurably.

### 4.1. A variable coefficient invisible in the first eigenfunction

Use the smoothness bump construction of §3.1 with all the row arcs in a fixed closed subinterval of \((\pi/4,\pi/3)\) of the angular circle. Add their mirror images by \(x\mapsto\pi-x\). Call the resulting continuous nonnegative function \(h=h_b\), scaling by a fixed small constant if desired. It varies continuously in the uniform norm, vanishes near the zeros of \(\sin x\), and is smooth exactly for \(b\in\mathcal R\). The integral of \(h(x)\cot x\) over the circle is zero by reflection. Define positive periodic coefficients
\[
       E(x)=\exp\left(\int_0^x h(s)\cot s\,ds\right),\qquad
       w(x)=E(x)(1+h(x)),\qquad A(x)=E(x)/w(x).
\]
Use normalized \(w\,dx\) and the self-adjoint operator associated to
\[
         \mathcal E(u,v)=\frac{\int E u'v'\,dx}{\int w\,dx},
         \qquad u,v\in H^1(\mathbb S^1),\qquad
         L u=-w^{-1}(E u')'.                                  \tag{AG1}
\]
The last formula is distributional on its operator domain. The key identities for \(f(x)=\cos x\) are
\[
                 L f=f,\qquad
                 L(f^2)=2f^2-2A(x)\sin^2 x .                  \tag{AG2}
\]
Indeed \(E'\sin x=E h\cos x\). Both right sides are continuous. Use the binary likelihoods \(\ell_\pm=(1\pm f/2)/2\).

If \(h\) is smooth, the unweighted ordinary torus metric
\[
           g=(1+h(x))\,dx^2+E(x)^2(1+h(x))\,dy^2
\]
has volume density \(w\) and Laplacian on \(y\)-independent functions equal to \(-L\). The invariant subspace consists here of the functions independent of \(y\) under the circle action in that variable. Heat preserves it. Thus its words are exactly those of (AG1), and products give every greater dimension.

For arbitrary \(b\) the form and words are well defined without a smoothness assumption. The coefficients are uniformly bounded above and below by positive constants. The variational equation
\[
       \int (w v\varphi+\tau E v'\varphi')\,dx
                    =\int w u\varphi\,dx\qquad(\tau>0)
\]
has a unique \(H^1\) solution by coercivity. This gives the resolvent of (AG1), compact by the Fourier tail bound for \(H^1\) on a circle, injective and self-adjoint in weighted \(L^2\). Testing with the negative part for \(u\ge0\) gives positivity, and constants are fixed. The spectral limit \((I+tL/N)^{-N}\to e^{-tL}\) therefore gives a Markov semigroup. Constants are simple by the form, so the stationary word law is mixing by the spectral gap. The Markov property and invariance suffice to construct its consistent word probabilities.

Uniform changes of \(h\) give uniform changes of \(E,w\). Subtracting two of the displayed variational equations at \(\tau=1\) and using the common coercivity bound gives a resolvent difference bounded as a map \(L^2(dx)\to H^1(dx)\) by a constant times the uniform coefficient differences. The polynomial approximation of heat in (AR6), with uniformly equivalent \(L^2\) norms, yields operator norm continuity of the one-step heat on the common space. Normalized volumes converge in density, so the table varies continuously with \(b\).

### 4.2. Smoothness forced by four-letter entries

Suppose the same law is realized by ordinary heat on some closed connected smooth manifold with merely measurable likelihoods, and let \(f'=4\ell'_+-2\). Then \(f'\) is a smooth energy-one eigenfunction up to null sets. In fact \(\langle f',K^j f'\rangle\) equals \(e^{-j}\|f\|_2^2\) for every integer \(j\ge1\). The spectral measure of \(K\) in this vector is determined by these positive moments because \(K\) is injective. Equivalently one can integrate \(z(z-e^{-1})^2\) to see it vanishes and exclude zero by injectivity. Elliptic regularity gives the smooth eigenfunction.

In both models positive integer gaps also recover \(\langle f^2,K^l f^2\rangle\), \(l\ge1\), and give the same result. In each of the two outer gaps of the four-letter expression with middle step \(K^l\), insert the polynomial \(I-(I-K)^m\). It has zero constant term, is uniformly bounded, and tends strongly to the identity by injectivity. This recovers the two coincident outer pairs. The same positive moment argument therefore identifies the entire spectral measure of the square in the two models. Since \((f')^2\) is smooth, \(f^2\) in (AG1) belongs to the domain of every power of \(L\), using (AV5) for that vector. This argument requires only the two- and four-position marginal entries, with their integer gaps.

Put \(u_j=L^j(f^2)\), \(j\ge0\). Each belongs to \(H^1(\mathbb S^1)\) by the form domain, and distributionally
\[
                         (E u_j')'=-w u_{j+1}.                  \tag{AG3}
\]
If every \(u_j\in H^r\) for an integer \(r\ge1\), (AG2) gives \(A\in H^r\) on the support region of \(h\), by division by \(2\sin^2x\) away from its zeros. Elsewhere \(A=1\), so \(A\in H^r\) globally by a cutoff. Hence \(h=1/A-1\in H^r\), \(E\in H^{r+1}\), \(w\in H^r\), using the one-dimensional Sobolev algebra property and smooth composition on a compact positive range. Equation (AG3) then gives \(E u_j'\in H^{r+1}\) by integration, whence \(u_j\in H^{r+2}\) for every \(j\). Starting at \(r=1\) proves smoothness of \(h\) by iteration. This forces \(b\in\mathcal R\) and proves AG.

In particular the countable-union-of-closed-sets answer for measurable readouts on unknown one-dimensional geometries does not extend to dimension two. The geometric obstruction persists with a fixed positive likelihood floor and with exactly the same energy for the centered observable on every instance. It does not settle the upper descriptive complexity for arbitrary smooth geometry in dimension at least two.

## 5. A Borel test without a geometry profile on all accessible models

Here the probability volume on a smooth heat model is again denoted by \(\mu\). Call the model **accessible** if every point mass lies in the weak closure of probabilities obtained by normalizing nonnegative word densities. We allow nonnegative continuous functions of the likelihood tuple, positive heat times and finite nonnegative sums. Rational positive times, squares of rational polynomials in the tuple and rational nonnegative sums give the same closure, by uniform approximation of the square roots and strong continuity at positive times. This is the positive cone in [HI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/canonical-base.md). In this section the marks are continuous.

**Theorem AB.** For any \(d\), the following sets of stationary word laws are Borel in the ambient table space.

1. Those admitting an accessible smooth ordinary heat model of dimension \(d\).
2. Those admitting a smooth ordinary heat model of dimension \(d\) with continuous locally injective likelihood tuple.
3. Those admitting an accessible model in some dimension and an ordinary smooth heat model of dimension \(d\), without any accessibility restriction on this latter model.

One may require smooth likelihoods, by (AV5), and one may conjoin ED. The proof constructs a candidate compact embedded manifold, its inverse metric and its likelihoods by countable operations on the input. No Borel enumeration of diffeomorphism types or measurable selection of smooth geometric witnesses is needed. In particular the test does not presuppose that an arbitrary compact set of extreme points is given measurably.

### 5.1. Computing squares by order and positive tests

Let \(v_w\) denote the ordinary consecutive word columns of AR and enumerate the smooth functions
\[
                 F_j=K_1v_{w_j},\qquad F_1=1,
\]
using the empty word first. Let \(\mathcal V\) be their rational linear span, and \(\mathcal P\) the countable family of normalized nonnegative word densities just described, regarding a density as its probability against \(\mu\). Retain only positive normalizing masses. In the following constructions we may also include any fixed rational positive heat step applied to a member of \(\mathcal P\), which is again such a member.

All pairings \(\nu(h)\), \(\nu\in\mathcal P,\ h\in\mathcal V\), and \(\nu(\ell_i)\) are Borel functions of the input. Reverse one list and concatenate, using self-adjointness. At positive gaps use AV. For finitely many coincident marks approximate each intervening identity by \(I-(I-K_1)^m\). These contractions converge strongly to the identity by injectivity. Telescoping for a fixed finite word gives convergence, with the same \(m\) in all identity slots. The finite expansions use only positive gaps. On inputs without a model require convergence of these countably many scalar computations before using them. All such Cauchy tests are Borel.

On an accessible model the real span of the \(v_w\) is dense in \(L^2(\mu)\). In fact its closure reduces \(K_1\), since putting a blank first applies \(K_1\). It is invariant under multiplication by each mark, since prepending a letter applies \(M_i K_1\), and \(K_1\) has dense range on the closed span by injectivity and self-adjointness. Hence it contains all nonnegative word densities and their fixed-time smoothings. By accessibility it contains every heat kernel section at time one, by continuity of the kernel and compactness, and these have dense span again by heat injectivity. Thus \(\mathcal V\) is dense in smooth functions for the \(C^1\) approximation problem. Indeed \(K_1:L^2\to C^1\) is bounded, every finite eigenfunction sum is in its range, and those sums are dense on smooth functions in \(C^1\) by elliptic estimates. In particular \(\mathcal V\) is uniformly dense in continuous functions. Some finite initial tuple \(F=(F_1,\ldots,F_N)\) is a smooth embedding. Approximate any smooth compact embedding in \(C^1\) by members of \(\mathcal V\). Embeddings are open under sufficiently small \(C^1\) changes by finitely many local inverse charts and separation of the remaining compact set of distinct pairs. The resulting embedding is a linear combination of finitely many \(F_j\), so that coordinate tuple is itself an embedding.

For \(u,h\in\mathcal V\) the inequality \(h\ge u\) is equivalent to \(\sigma(h-u)\ge0\) for all \(\sigma\in\mathcal P\) by accessibility. In particular for \(\nu\in\mathcal P\) one can calculate
\[
       \nu(u^2)=
       \inf_{\substack{h\in\mathcal V\\
           \sigma(h-2r u+r^2)\ge0\
                    (\sigma\in\mathcal P,\ r\in\mathbb Q)}}\nu(h).
                                                                  \tag{AB1}
\]
The constraints say precisely \(h\ge u^2\). Conversely approximate \(u^2\) uniformly by \(\mathcal V\) and add an arbitrarily small rational constant to make a majorant. This proves the formula. It uses only countable tests, and polarization gives \(\nu(F_iF_j)\). This step is important because a product of two heat outputs is generally not directly a concatenation of two observation words.

### 5.2. The candidate support, inverse metric and marks

For each proposed \(N\) compute on rational \(z\in[0,1]^N\)
\[
           D(z)=\inf_{\nu\in\mathcal P}\nu(|F-z|^2).             \tag{AB2}
\]
On an accessible model this equals the squared distance to \(Z=F(M)\) by (AB1). For a Borel candidate use the finite grid of mesh \(2^{-j}\) and keep the points satisfying \(D(z)\le 2N4^{-j}\). Require nonempty grids converging in Hausdorff distance, and take their compact limit \(Z\). The authentic support passes, since each grid point retained is within \(\sqrt{2N}\,2^{-j}\) of the image and every image point has a retained grid neighbor. A countable dense sequence \(z_a\) in \(Z\) is available by taking one nearest point to each rational point of the cube. For instance, among the compact minimizers use nested first intersecting closed balls from finite covers of shrinking mesh, with past restrictions retained. Intersection tests of the compact minimizer set with fixed closed sets are closed conditions on nonempty compact \(Z\), by subsequence compactness and continuity of distance. This makes the sequence Borel.

For each \(z=z_a\) take the first \(\nu_j\in\mathcal P\) with \(\nu_j(|F-z|^2)<1/j\). In the embedding case these measures converge weakly to the unique preimage of \(z\). The moments in this search are available from (AB1) by linearity, including the real coefficients \(z_i\). Thus the following are Borel prescriptions for the marks and the ambient matrix of the inverse metric on that dense set:
\[
\begin{aligned}
    \ell_i(z)&=\lim_{j\to\infty}\nu_j(\ell_i),\\
    G_{il}(z)&=\lim_{n\to\infty}\frac n2
                \lim_{j\to\infty}(K_{1/n}\nu_j)
                          ((F_i-z_i)(F_l-z_l)).
\end{aligned}                                                     \tag{AB3}
\]
For true data the inner limit in the second line is heat at time \(1/n\) on the centered product evaluated at the preimage. The product vanishes at that point and its Laplacian there is \(2\langle\nabla F_i,\nabla F_l\rangle\). This proves (AB3), including the normalization and sign. The inferred matrix is the contravariant metric in the ambient coordinates of the embedded manifold, vanishing on the Euclidean normal space. Require existence of all displayed limits, compatibility and uniform continuity of the values on the dense sequence. The latter tests use only rational tolerances and pairs of indices. The unique continuous extensions to \(Z\) are Borel in the data and evaluation point by approximation with the first sufficiently close dense representative.

### 5.3. Validating the smooth candidate by Borel operations

Require that \(Z\) be connected. A disconnection of a compact set is detected by two disjoint finite unions of rational open balls covering it and each meeting it. Test that for some rational \(\delta>0\) the squared distance \(D_Z(x)=\operatorname{dist}(x,Z)^2\) is smooth on the ambient tube \(\operatorname{dist}(x,Z)<\delta\). There put
\[
                    r(x)=x-\tfrac12\nabla D_Z(x).
\]
At each point of differentiability every nearest point equals \(r(x)\), since the squared distance is bounded above by the squared distance to that nearest point with equality there. Thus \(r\) is a smooth retraction on the tube. Require that \(P=Dr\) have rank \(d\) on \(Z\), tested equivalently by trace since \(P=P^\top=P^2\) there. The equalities follow from the gradient formula and retraction. This asserts exactly that \(Z\) is a smooth compact embedded manifold of dimension \(d\). Necessity follows from the tubular projection of a smooth compact manifold. For sufficiency, \(r-I=0\) confines the support near each point to a smooth \(d\)-dimensional submanifold by \(N-d\) independent equations, and the restriction of \(r\) to a tangent \(d\)-plane of full derivative rank fills a neighborhood in that submanifold by the inverse function theorem.

Test the symmetry of \(G\), \(G=PGP\), uniform positive definiteness of \(G+I-P\) on \(Z\), and smoothness of \(G\circ r\) on a smaller tube. These tests give a smooth Riemannian metric with inverse matrix \(G\) on tangent vectors in Euclidean coordinates. Its volume density relative to induced Euclidean volume is
\[
                   w=\det(G+I-P)^{-1/2}.
\]
Test that the continuous likelihoods are nonnegative and sum to one. The tests of equalities and uniform positive bounds can use the dense points and rational bounds. Local injectivity is a further Borel test if requested. On the compact support it is equivalent to a uniform radius \(\eta>0\) such that the mark images of distinct points at distance less than \(\eta\) differ. For instance require some rational \(\eta>0\) and for each \(j\) a uniform positive lower bound for their image separation on dense pairs of distance in \((1/j,\eta)\). Necessity follows on choosing \(\eta\) strictly below a Lebesgue number for the injective neighborhoods, and sufficiency follows by density.

For clarity, smoothness of a continuous function on a tube is a Borel test in all these uses. Take countably many rational compact balls with center-distance plus radius strictly below the tube radius, using smaller concentric balls to test. Convolve within each larger ball by a fixed smooth mollifier at scales tending to zero, testing uniform Cauchy convergence for every order of derivative on the smaller ball. These integrals are Borel by ordinary quadrature limits, and the suprema are obtained on countable dense sets. Necessity holds by smoothness. Sufficiency follows by uniform convergence of derivatives and convergence to the original continuous function at order zero. This also supplies evaluations of \(Dr\) and all needed derivatives. No uncountable choice of charts occurs.

Normalized volume integration against any continuous candidate function \(h\) is Borel, using the limit of
\[
   \frac{\int (1-j\,\operatorname{dist}(x,Z))_+
                         (w h)(r(x))\,dx}
        {\int (1-j\,\operatorname{dist}(x,Z))_+
                            w(r(x))\,dx}.
                                                                  \tag{AB4}
\]
Use a fixed ambient box containing the closed unit neighborhood of \([0,1]^N\) and large enough \(j\) to stay inside the tube, with zero integrand outside the support of the displayed cutoff. The tubular change of variables in normal coordinates has Jacobian tending uniformly to one. The radial integral in each normal plane is the same and cancels, giving exactly volume normalized for the candidate metric.

Finally recompute the stationary table of the candidate and require equality. This is Borel by the following explicit finite-dimensional approximation. On restrictions of polynomials of degree at most \(j\) solve the variational equation for \((I+L)^{-1}\), using the mass form with (AB4) and the energy form
\[
                 \int \nabla p(x)^T G(x)\nabla q(x)\,d\mu(x)
\]
for ambient polynomials. Discard dependent monomials by successive Gram determinants. The resulting bounded self-adjoint operator \(R_j\) on \(L^2\), zero on the orthogonal complement of the finite subspace, is a positive contraction. Its value at \(u\) is the projection of \((I+L)^{-1}u\) onto the polynomial subspace in the energy-plus-mass inner product. Polynomial restrictions are dense in \(H^1\) by smooth extension and \(C^1\) approximation. Thus \(R_j\) converges strongly to the resolvent. For every fixed positive \(t\), continuous functional calculus with \(g_t(z)=\exp(t-t/z)\), \(g_t(0)=0\), gives strong convergence of \(g_t(R_j)\) to \(K_t\), by polynomial approximation and the uniform contraction bound. Products with the bounded likelihood multiplications consequently converge strongly for every fixed word. All finite calculations are Borel by (AB4) and finite matrix operations, using ordinary polynomial approximations also for the matrix functions if desired.

The same computations at the countably many rational times and nonnegative polynomial tests give the candidate's normalized positive densities. For accessibility require that the infimum of their integrals of \(|x-z_a|^2\) be zero at every dense point \(z_a\). This is equivalent to accessibility by compactness and closedness of the weak closure. It is an independent check on the constructed model. Thus a passing candidate gives an actual accessible realization, and the preceding necessity shows that any such model passes for some \(N\). The countable union over \(N\) proves assertion 1 of AB.

For assertion 2 use [HI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/canonical-base.md). Every locally injective realization has an accessible locally injective base of the same dimension and the same word law. Hence the test with local injectivity imposed suffices in both directions. For assertion 3, accessibility forces every continuous ordinary heat competitor to admit a Riemannian submersion onto the accessible model by the intrinsic weakening of [HS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/volume.md). Conversely products with unobserved circles attain all higher dimensions. Take the union of the tests of assertion 1 through dimension \(d\), including the one-point independent case if dimension zero is admitted. This proves AB.

## 6. A Borel result covering singular orbifold quotients

The following argument uses [QW and QD](quotient.md) from this branch. It works even if the positive cone does not recover individual points on any smooth realization.

**Theorem AQ.** The tables admitting a \(d\)-dimensional smooth ordinary heat realization with continuous likelihoods for which the QW quotient retains dimension \(d\) form a Borel set. On this set the minimum smooth dimension is \(d\), and one can enumerate the \(d\)-dimensional realizations up to marked isometry by countably many Borel partial maps. This includes all tables with a realization in that dimension having one locally injective open patch. Intersecting with any Borel property of a proposed marked realization, for instance smoothness of the marks or existence of such a patch, still gives a Borel existence test in this dimension.

### 6.1. A standard Borel code for smooth marked isometry classes

For a compact metric space with continuous likelihoods use as code, for each \(j\), the compact set \(C_j\) of all arrays of pairwise distances and ordered marks of \(j\) points, repetitions allowed. These are elements of a countable product of spaces of nonempty compact sets of finite-dimensional Euclidean spaces with the Hausdorff metric. The code determines the marked isometry class. To see it construct a dense sequence in distance coordinates as follows. Choose the first record in \(C_1\) by a Borel compact choice, for example the nested-ball procedure of §5.2. At each stage among records of \(C_{j+1}\) extending the chosen record choose one maximizing distance of the new point from the previous finite set, then use the same compact choice to break ties.

These operations are Borel. Indeed the family of extensions has closed graph in the enlarged variables consisting of \(C_{j+1}\), the required old record and the new record. Intersections with fixed closed sets in the record variable have closed projections, since convergence of compact sets in Hausdorff distance makes the union along any convergent sequence precompact. Thus the maximum of a continuous objective over the extensions, or over extensions in a specified closed set, is Borel, using \(-\infty\) for an empty set. Comparing maxima implements the closed-ball decisions in the maximizing set. For an actual code every finite prefix is realizable, so compactness supplies an infinite lift. Any such lift is dense, since otherwise the successive maximizing distances stay bounded below by some positive number, contradicting total boundedness. Lifts in two spaces give isometric dense subsequences with identical marks, hence a marked isometry.

We show explicitly that the codes of closed connected smooth \(d\)-manifolds with Riemannian distances and continuous likelihoods form a Borel set, and their word tables are Borel functions of the code. Write \(d_{ij}\) for the greedy distances. Test that they define a pseudometric. For a fixed positive rational \(\delta\) take a smooth function \(\eta_\delta\) on \([0,\infty)\) strictly decreasing and positive below \(\delta^2\), zero thereafter. For example use \(\exp(-1/(\delta^2-s))\) on the first interval. For a proposed integer \(N\), form
\[
                  z_i=(\eta_\delta(d_{ij}^2))_{1\le j\le N},
                  \qquad Z=\overline{\{z_i:i\ge1\}}.
\]
This compact set is obtained by Hausdorff limits of finite initial sets. For genuine smooth data, take \(\delta\) below the injectivity radius. The underlying functions are smooth. They separate points as the center ranges over the entire dense sequence, and their differentials span at each point by the inverse exponential formula for gradients of squared distances to nearby centers. A finite initial tuple is an embedding. Indeed compactness first gives a finite immersion, which is locally injective on finitely many neighborhoods covering the space. Pairs outside these neighborhoods of the diagonal form a compact set separated by finitely many further functions.

For any coordinate or sum of two coordinates \(f\), compute at \(z_i\)
\[
          s_f(i)=\lim_{m\to\infty}
              \sup_{j:0<d_{ij}<1/m}
                \frac{|f(z_j)-f(z_i)|}{d_{ij}} .
\]
Use zero for the empty supremum. On genuine data this is the norm of the gradient, by directional differentiation and approximation by dense points. Polarizing the squares supplies \(G\) at the \(z_i\). Use their recorded mark values as well. Apply the smooth validation in §5.3 after testing compatibility and uniform continuity as in §5.2. To finish validating a code, recompute all its compact configuration sets and require equality. This last comparison is Borel. With \(H=(G+I-P)^{-1}\), compute distances on the dense points by the limit of infima of lengths of finite chains of these points with Euclidean mesh less than \(1/m\), using oriented edge lengths
\[
                \big((y-x)^T H(x)(y-x)\big)^{1/2}.
\]
For a validated smooth candidate these lengths divided by intrinsic distance tend uniformly to one on distinct points at vanishing chord distance. This follows from smooth coordinates on a finite atlas and compactness, since \(H\) restricts to the covariant metric on tangents. Conversely subdivide a minimizing path and approximate the subdivision points by dense ones, with the strict mesh bound preserved. The chain limit is therefore the true distance. The closure of the recomputed records of finite tuples of dense points gives each required compact set. All these tests are countable. Taking the first passing \((\delta,N)\) gives a Borel representative and the word table by (AB4) and the subsequent heat computation.

### 6.2. Countably many witnesses when dimension is retained

On such a code the QW quotient is obtained by a countable operation directly on the marked metric space. Starting with the likelihood coordinates, repeatedly adjoin the distances to nonempty open sets specified by finitely many strict rational interval conditions on the previously obtained functions. The values on the dense sequence are Borel since one takes the infimum of distances to dense points satisfying the conditions. These functions separate exactly the QW fibers, by the countable basis argument in QW §7.2. The quotient retains dimension precisely when there is a nonempty open ball on which the resulting sequence of functions separates points. In one direction QD gives a finite orbifold covering and an injective open patch over the regular locus. In the other direction every point of the patch is isolated in its fiber, so QD applies.

This patch test is Borel. Take a ball centered at a dense point with rational radius. Require that for each positive integer \(j\) there is a finite initial list of functions and a positive rational lower bound for the sup difference of those functions on all dense pairs in the ball at distance greater than \(1/j\). If this holds, the functions separate throughout the ball by density. Conversely shrink any injective open patch to a ball whose closure lies in it, then use compactness of pairs at distance at least \(1/j\) in the closure. The analogous test with just the original mark coordinates recognizes a locally injective open patch.

For a law in the resulting class, QD gives a single compact Riemannian orbifold \(B=X/H\), with \(H\) finite and \(X\) a closed connected smooth manifold, and all \(d\)-dimensional models are connected finite manifold coverings of \(B\) with the marked tuple pulled back. There are at most countably many up to marked isometry. To spell out the count, take the finite covering of any model \(N\) by the germs of local isometric lifts to \(X\) used in QD. The chart group \(H\) acts transitively on the germs above each point by postcomposition. A connected component \(Y\) projects by a finite Riemannian covering onto \(X\) and onto \(N\). The elements of \(H\) preserving this component act transitively on its fibers over \(N\), since an element taking one germ to another on the same component preserves that component. Thus \(N\) is a quotient of \(Y\) by such a group of lifts of elements of \(H\). There are only countably many possibilities for \(Y\to X\), by finite generation of the fundamental group of a compact smooth manifold and finite permutation actions on the sheets. Each element of \(H\) has at most finitely many lifts to a fixed connected finite \(Y\), since a lift is fixed by one point image. This proves countability, including the markings since they come from \(B\).

The graph relating codes and their law is Borel by §6.1. With the patch condition above, its sections over laws are countable. The [Lusin–Novikov theorem](https://logic.ucla.edu/greg/2010MeasureTheory.pdf#page=53) gives a Borel image and countably many Borel partial enumerating maps. The same applies after imposing any additional Borel condition on the codes. The minimum dimension claim is QD. This proves AQ.

The role of countability is substantive. Without the retained dimension or some other restriction on the witnesses, a single law has arbitrary hidden product factors. Even at a fixed dimension greater than its minimum, varying a hidden circle length alone can give uncountably many pairwise different marked isometry classes. The countability argument does not give a Borel upper bound for the full unrestricted problem.

## 7. Audit of AR and a lower-regularity support argument

### 7.1. Audit

The proof of [AR](atlas.md) works as stated, with the conventions that the empty probability is one and ignored slots are computed by summation. If a raw array includes independently supplied empty or ignored entries, add their consistency as finite linear tests. The following checks are relevant to applying the result outside the original notation.

* In (AR2) the equalities \(P=P^\top=P^2\) and trace give exactly the required rank, including on a support not yet known to be a manifold. On that support, \(\operatorname{tr}(P D(P f v))=X_v f+f\,\operatorname{tr}(P D(Pv))\) for constant \(v\), with the sign of the zeroth order term as in AR. The cutoff changes neither term there. The positive weighted composition preserves the integral, so its underlying flow preserves the support in both time directions. The flow chart and the independent subset of the \(r-I\) equations have matching dimensions, proving equality with an embedded patch rather than just inclusion. Once the volume formula is known locally, compactness gives finitely many components and the Poincaré inequality rules out distinct ones. The tube projection after isometric embedding satisfies exactly these first-jet requirements.
* The sign in (AR5) is correct for \(L=-\Delta\). The ambient expression is the negative intrinsic divergence of the projected gradient. Restrictions of ambient polynomials are a graph core by \(C^2\) extension and approximation, so the bounded functional solving (AR5) is unique. The derivative bound \(4/e<2\) in the resolvent approximation gives the displayed Bernstein error by binomial variance. In (AR6) the intrinsic error after squaring is \(4^{-k}\int f^2\,d\mu\) at order \(k\). In passing finite tests to the limit one holds this order fixed while the independent outer approximation level increases. It is only after the exact inequalities at every order are obtained that one invokes uniform convergence to heat.
* In the moment argument, a fixed monomial of degree \(j\) in one scaled coordinate has Bernstein approximants of degree at most \(j\) by the falling-factorial moment identities, even as the sampling degree grows. Tensor products give coefficientwise convergence in a finite-dimensional space. Positivity on all nonnegative polynomials follows and the compact moment problem is determinate. For the vector moments (AR4) kills the nullspace and gives the correct Hilbert norm. It need hold only for the simultaneous limiting arrays before using functional continuity.
* At fixed \(q,D\), all finite-stage unknowns lie in the same compact countable product after supplying arbitrary bounded values of unused coordinates. Universal cube comparisons of polynomials with specified finite coefficients are closed in the parameters by intersection over evaluation points, regardless of the form chosen after quantifier elimination. A comparison between approximants at \(k\) and \(k+1\) is included as soon as both levels are present. The bound \(2^{1-k}\) follows by the geometric tail, including all required second derivatives. The test constants \(C_e\) need only bound the approximation error on **genuine** witnesses for necessity. In sufficiency they are fixed numbers once the expression and \(D(1)\) have been fixed. Every fixed expression is tested at unbounded levels, so no estimate of truncated unknown functional norms is required. After compact extraction, take first the moment and norm inequalities, then apply continuity to replacing functions inside the integrals. This order prevents a false appeal to uniform boundedness of arbitrary intermediate moment arrays.
* At the end the invariant heat law is mixing, as the operator has simple constants and a strict positive energy gap. Hence the unconcentrated ED argument applies. Product with an unobserved circle increases dimension by one, and adding unused spatial coordinates at fixed spacing has the parallel property on the discrete side. The criteria identify feasible dimensions for the given table and do not require a hidden dictionary.

### 7.2. The support argument needs only \(C^1\) and domination

Let \(r\) be \(C^1\) near the compact support \(S\), satisfying (AR2), and set \(X_i=P e_i\). Suppose for each \(i\) a finite \(B\) gives
\[
              \left|\int X_i(f^2)\,d\mu\right|
                           \le B\int f^2\,d\mu                  \tag{AS1}
\]
for all polynomials \(f\). Then \(S\) is a compact embedded \(C^1\) manifold of dimension \(d\) with tangent projection \(P\). It has whatever higher smoothness \(r\) has. This statement does not yet identify the measure or require a differentiable flow of \(P e_i\).

**Proof.** For any ambient \(z\) with a unique nearest support point \(x\), insert the square root of \(\exp(-t|y-z|^2)\) by \(C^1\) approximation in (AS1). Divide by \(2t\int\exp(-t|y-z|^2)d\mu(y)\). The normalized weights converge weakly to \(\delta_x\) by compactness and full support, and the right side tends to zero. Thus \(P(x)(z-x)=0\). For a possibly nonunique nearest point \(x\), replacing \(z\) by any strict intermediate point of \([x,z]\) makes \(x\) the unique nearest point by the triangle inequality and its equality case. The same normality follows.

Near each \(x\in S\) independent components of \(r-I\) give a \(C^1\) manifold patch containing \(S\) locally, and its tangent at each support point in that patch is the range of \(P\), by the rank condition. If points \(z_j\) of the patch outside \(S\) approached \(x\), their nearest points \(x_j\in S\) would approach \(x\) too. Each nonzero chord \(z_j-x_j\) would be orthogonal to the patch tangent at \(x_j\). This contradicts the \(C^1\) graph description, in which the norm of the normal component of a short chord divided by its length tends uniformly to zero on a smaller patch. Thus the whole patch near \(x\) lies in \(S\).

For \(C^2\) or smoother \(r\), (AR3) implies (AS1) by the bounded zeroth-order coefficient. There is also a first-order formulation identifying volume. Use signed moment measures \(\beta_i\) with \(-B\mu\le\beta_i\le B\mu\), and require
\[
          \int X_i f\,d\mu=-\int f\,d\beta_i,\qquad
                             P\beta=0 .                          \tag{AS2}
\]
Here the second equation is a vector measure identity, tested against polynomials. This gives (AS1). On the recovered manifold a smooth tangent field \(Y\) has \(\operatorname{div}_S Y=\sum_i X_i Y_i\) in ambient components. Therefore its divergence integrates to zero by normality of \(\beta\), using \(C^1\) extension and approximation of the components. The local volume argument of AR and its Poincaré test then apply. Conversely on a compact smooth manifold with its probability volume, \(\beta=(\Delta_S\iota)\mu\) works, where \(\iota\) is the embedding and its Laplacian vector is normal. Thus only first derivatives of the support witness need occur in this geometric part. The original generator computation in (AR5) still uses second derivatives.

## 8. Cyclic recognition is Borel in every dimension, even without a positive inverse

Full linear reach need not imply positivity or uniqueness, as shown in [the transplantation construction](transplant.md). A different compactness argument gives a Borel result in this regime, without any assumption on the dimension of the QW quotient. We first isolate the exact descriptive cost of the **complete** heat spectrum.

**Theorem AT.** Fix \(d\). Among pairs consisting of a stationary table \(p\) and a real sequence \(\tau=(\tau_l)_{l\ge1}\), the following relation is Borel:
\[
   \begin{gathered}
   \text{there is a closed connected smooth ordinary heat realization in dimension }d\\
   \text{with measurable likelihoods and }
         \operatorname{Tr}(e^{-lL})=\tau_l\quad(l\ge1).
   \end{gathered}                                                \tag{AT1}
\]
The projection here is over all smooth geometries. The same holds for continuous and smooth likelihoods. The traces need not be given in advance in an application. In particular, the set of tables admitting a **cyclic** realization of dimension \(d\) is Borel for all three likelihood classes. Here cyclic means that the closed word span is the entire \(L^2\) space. A Borel choice of unmarked realizing geometry is available on each of these sets.

### 8.1. A Borel relation with sigma-compact geometric sections

Use the unmarked version of the compact configuration code in §6.1, a Borel subset of a fixed Polish product of hyperspaces. For any candidate geometry, existence of measurable likelihoods giving the table is a Borel condition in the geometry and table jointly. To see this, take the reconstructed Euclidean representative in §6.1 and the countable family of rational polynomial tuples projected pointwise to the probability simplex by Euclidean closest point. These are dense in measurable tuples in \(L^1\) by density of polynomials in \(L^2\), since projection to a closed convex set is nonexpansive. The resulting word tables are Borel functions by (AB4) and the following computation in §5.3. Their closure is exactly the table set for that geometry, by weak-star compactness in §3.1 and the \(L^1\) telescoping inequality. Membership in the closure is a countable Borel test.

The full heat traces are also Borel on geometry codes. Orthonormalize the polynomial restrictions in the reconstructed volume, discarding dependent monomials. Sum the nonnegative diagonal entries of the prescribed heat power in this basis, using the same finite-dimensional computation as in §5.3. This gives a Borel relation among \(p,\tau\) and unmarked geometry. For a fixed pair \((p,\tau)\), all its geometries are isospectral, including multiplicities. Indeed the finite positive measure
\[
                  \sum_j e^{-\lambda_j}\delta_{e^{-\lambda_j}}
\]
has every moment, including the zeroth, prescribed by \(\tau\), where the \(\lambda_j\) are the complete Laplace energies counted with multiplicity. Polynomial density determines the measure and hence all positive heat eigenvalues with multiplicities.

In a fixed smooth diffeomorphism type and with \(|\mathrm{sec}|\le C\), this isospectral family is compact modulo diffeomorphisms in the smooth topology by [Zhou, Theorem 1.1](https://msp.org/pjm/1997/181-1/pjm-v181-n1-p06-s.pdf#page=2). This is the geometric input. Its hypotheses are on the entire scalar Laplace spectrum and a two-sided sectional curvature bound. They are satisfied on each indicated piece. In particular, given a sequence one can pull the metrics back by diffeomorphisms and take a smoothly convergent subsequence. The limit is a smooth isospectral metric with the same curvature bound. The word requirement is closed under this convergence. On the common manifold, take a weak-star subsequential limit of the pulled-back likelihoods with respect to a fixed smooth volume. The normalized volume densities converge uniformly. The resolvents converge in operator norm by subtracting their variational equations as in §4.1, now with the uniformly elliptic inverse metric densities in the energy form. The polynomial approximation of heat gives operator norm convergence of the heat steps in the fixed Hilbert space. The weak-star word argument of §3.1 then applies. Finally distance functions converge uniformly because the metrics are uniformly close as quadratic forms, so the unmarked compact configuration codes converge. This proves compactness of the geometric section on the indicated piece.

There are countably many diffeomorphism types to consider. Here is an elementary countability argument. Embed each compact smooth manifold in some Euclidean box, and record the compact subset and a smooth ambient map equal to the nearest point projection on a tube of radius at least \(1/m\), inside a slightly larger box. Stratify by integer box bounds, dimension and \(m\). The records in each stratum lie in a second-countable space with the Hausdorff and \(C^1\) topologies. For two sufficiently close records, each projection restricted to the other manifold is a local diffeomorphism. Its derivative on that tangent space is close to the identity since the other projection is the identity there. Compactness and connectedness give coverings. Their two compositions are homotopic to the respective identities by interpolating along short ambient chords inside the tubes and projecting back. Each covering therefore induces a surjection on fundamental groups and has one sheet. Thus diffeomorphism type is locally constant on the stratum, proving countability.

Taking the countable union over types and positive integers \(C\) gives sigma-compact sections in the ambient Polish code space. The [Arsenin–Kunugui theorem](https://ems.press/content/serial-article-files/30018?nt=1#page=35) now gives Borel projection and a Borel selector of geometry codes. For continuous or smooth likelihoods intersect with the intrinsic tests in §1. This proves the assertion about (AT1).

The likelihoods can be selected too. In its canonical Euclidean representative from §6.1, record all moments of \(\ell_i\,d\mu\) on monomials simultaneously with the word table. The possible joint records are exactly the compact closure of the countable polynomial family, by the same weak-star argument. The record coordinates are bounded by one on the chosen unit cube. The relation requiring the prescribed table and a candidate moment tuple to belong to this closure is Borel with compact sections in the moment coordinates. The same selection theorem applies. Recover measurable representatives by the ratios of the two measures on nested dyadic cells, taking the limit where it gives a probability tuple and any fixed probability tuple elsewhere. This agrees almost everywhere by martingale convergence. All cell integrals are Borel, by approximating the defining interval indicators pointwise with uniformly bounded continuous functions and integrating continuous functions by uniform polynomial approximation. For continuous versions use shrinking continuous radial cutoffs around the evaluation point in numerator and denominator. Full support and continuity give the representative everywhere. This construction supplies Borel choices also in the classes obtained by testing (AV2) and (AV5).

### 8.2. The trace on the reached space is obtained without continuation

Take the padded word list \(F_i=K_1 v_{w_i}\) from §5.1, now without any accessibility assumption. Its closed span \(\mathcal H\) equals the ordinary word span, since that span is invariant under the self-adjoint injective \(K_1\), which has dense range on it. For \(l\ge0\),
\[
      G_l(i,j)=\langle F_i,K_1^l F_j\rangle
              =\langle v_{w_i},K_1^{l+2}v_{w_j}\rangle
\]
uses only actual positive integer gaps. It is a continuous linear combination of finite table entries by reversal and concatenation, including when one word is empty.

For each \(l\ge1\) define
\[
    \theta_l(p)=\sup_{I}
        \operatorname{tr}\!\left(
           G_0[I,I]^{-1}G_l[I,I]\right),                       \tag{AT2}
\]
where \(I\) ranges over finite sublists with positive definite Gram matrix, including an empty term zero. In the ambient table space one may symmetrize both matrices before testing positive definiteness. Each admissibility domain is open and its expression continuous, so \(\theta_l\) is lower semicontinuous. On a realizable law the term is the trace of the compression to that finite-dimensional span. Positivity and an increasing exhaustion by independent sublists show that \(\theta_l=\operatorname{Tr}(K_1^l|_{\mathcal H})\). In particular all these entries are finite.

Now substitute \(\tau_l=\theta_l(p)\) in (AT1), requiring finiteness. This is Borel. It is necessary for a cyclic model and sufficient because on a realizing model equality at \(l=1\) gives zero trace on the orthogonal complement of the reducing reached space. A positive injective operator has strictly positive quadratic form on every nonzero vector, so the complement is zero. This proves AT. The same substitution allows a countable family of Borel candidate complete spectra, conditional on the law, with no search through geometric profiles. For general data the exact unrestricted criterion becomes
\[
          \exists\tau\qquad
        (p,\tau)\text{ satisfies (AT1)},\qquad
        \tau_l\ge\theta_l(p)\quad(l\ge1).
\]
The last inequalities are necessary consequences once (AT1) holds. This separates the Borel reconstruction at fixed complete traces from the remaining projection onto the law. The latter projection need not be countable-to-one.

**Hardness with cyclicity imposed.** For \(d\ge2\) the cyclic recognition set is still \(\boldsymbol\Pi^0_3\)-hard for measurable, continuous and smooth likelihoods, allowing a fixed alphabet of \(4d\) letters. Use the full \(d\)-torus with the metric of §4 in its first two coordinates, extended by a flat product, and all coordinate sines and cosines \(\phi\) encoded by \((1\pm\phi/2)/(4d)\). For every input of the reduction use the uniformly elliptic divergence form in all \(d\) variables. The compactness, positivity and continuity arguments of §4.1 apply to the full form on \(H^1\) by the same variational estimates. On functions of its first coordinate the resolvent restricts to (AG1), by averaging the variational equation over the other coordinates. Thus (AG2) and the obstruction of §4.2 still hold, using linear combinations of the entries for the first cosine. On positive instances the separating tuple gives cyclicity by polynomial density and invariance of the word span under each mark multiplier. In fact those instances also have an accessible locally injective realization retaining dimension. Consequently the Borel results AB and AQ also admit this third-level lower bound for \(d\ge2\).

## 9. A finite Borel rank bound via the heat coefficients

There is a more explicit version of AT giving a sharp rank at fixed coarse geometric bounds. Use a sequence \(\tau=(\tau_t)_{t\in\mathbb Q_{>0}}\) of proposed complete heat traces, now at rational positive times. No such numbers are needed as **inputs** in the cyclic recognition result below.

**Theorem AF.** For fixed \(d\ge2\) and integer \(q\) impose
\[
          |\operatorname{sec}|\le q,\quad
           \operatorname{diam}\le q,\quad
           1/q\le\operatorname{vol}\le q .                      \tag{AF1}
\]
The relation on pairs \((p,\tau)\) asserting ordinary heat realizability with these bounds and those complete traces is \(\boldsymbol\Pi^0_3\) for measurable, continuous or smooth likelihoods. For every sufficiently large \(q\) in dimension \(d\) it is \(\boldsymbol\Pi^0_3\)-complete, already for a binary alphabet. Without (AF1) the upper bound is the intersection of a \(\boldsymbol\Pi^0_3\) set and a \(\boldsymbol\Sigma^0_3\) set. In the **word table alone** cyclic recognition is at most the intersection of a \(\boldsymbol\Pi^0_4\) set and a \(\boldsymbol\Sigma^0_4\) set, with only \(\boldsymbol\Pi^0_4\) needed if (AF1) is imposed. The same upper bounds at the fourth level hold for (AT1) using just integer traces as additional inputs.

### 9.1. Smooth precompactness with bounds on each heat coefficient

Use the conventional normalization
\[
       (4\pi t)^{d/2}\operatorname{Tr}(K_t)
                         \sim\sum_{j\ge0} a_j t^j .
\]
A family satisfying (AF1) and a finite uniform bound on \(|a_j|\) for each \(j\) separately is precompact in the smooth topology modulo diffeomorphisms. We detail the extension from a fixed spectrum to separate coefficient bounds to specify exactly which geometric input is used.

Use the integrated heat coefficient formula and interpolation estimate in [Zhou, Theorem 2.1 and Proposition 3.1](https://msp.org/pjm/1997/181-1/pjm-v181-n1-p06-s.pdf#page=3). For \(k\ge1\), the square integral of \(\nabla^k\mathrm{Rm}\) is bounded by a dimensional and order-dependent multiple of \(|a_{k+2}|\) plus absolute integrals of finitely many curvature contractions. Each contraction has weight \(2k+4\), with \(\nabla^i\mathrm{Rm}\) of weight \(i+2\) and \(i\le k-1\). It therefore has \(l\ge3\) factors, with sum of derivative orders \(2k+4-2l\le2(k-1)\). For \(k=1\) the undifferentiated curvature and volume bounds suffice. For \(k\ge2\) assume inductively a bound on the \(L^2\) norm of \(\nabla^{k-1}\mathrm{Rm}\). Interpolation against bounded curvature gives a bound on \(\nabla^i\mathrm{Rm}\) in \(L^{2(k-1)/i}\) for \(1\le i\le k-1\). The displayed weight bound gives Hölder exponents with sum of reciprocals at most one. This proves the \(L^2\) bounds at all orders. Uniform Sobolev constants under (AF1), the tensor norm gradient inequality and smooth compactness now give subsequential smooth convergence after diffeomorphisms, exactly as in [Zhou §§2–3](https://msp.org/pjm/1997/181-1/pjm-v181-n1-p06-s.pdf#page=4). The argument allows varying diffeomorphism type by the finiteness under (AF1). No uniform rate in the order \(j\) is needed.

### 9.2. An explicit test on the trace sequence

Choose rational weights \(c_{k,r}\), \(1\le r\le k+1\), such that
\(\sum_r c_{k,r}r^j=\mathbf1_{\{j=k\}}\) for \(0\le j\le k\), by Vandermonde inversion. Put
\[
       A_{k,n}(\tau)=n^k\sum_{r=1}^{k+1}
                  c_{k,r}(4\pi r/n)^{d/2}\tau_{r/n},
       \qquad B_k(\tau)=1+\sup_{n\ge1}|A_{k,n}(\tau)|.
\]
Each \(A_{k,n}\) is continuous and \(B_k\) is lower semicontinuous, allowing infinity. On true traces \(A_{k,n}\to a_k\). Require
\[
                  \forall k\ge0,\qquad B_k(\tau)<\infty.        \tag{AF2}
\]
This is \(\boldsymbol\Pi^0_3\). For each \(R\ge1\) require that some smooth geometry with measurable likelihoods satisfying (AF1) has its first \(R\) word probabilities and first \(R\) rational-time traces within **strict** error \(1/R\) of the proposed entries, and has
\[
                          |a_k|< B_k(\tau)\quad(0\le k\le R).
                                                                  \tag{AF3}
\]
The condition at a fixed \(R\) is open in \((p,\tau)\). Each proposed model gives open comparisons and unrestricted unions of open sets are open. This is a topological argument, not a finite algorithm. Necessity is immediate with the actual model.

Conversely choose a sequence of passing models, one per \(R\). Each fixed heat coefficient is bounded along the sequence, since there are only finitely many early exceptions to (AF3). Hence §9.1 gives a smoothly convergent subsequence. The measurable likelihood limit has the required words by the compactness argument in §8.1. The limit has the prescribed traces. Indeed comparison of the mass and energy forms for uniformly close smooth metrics and the min-max principle compare all ordered eigenvalues to those of the limit by multiplicative constants tending to one. At each positive time this gives a summable fixed heat bound and convergence of the trace by domination. The bounds (AF1) survive. This proves sufficiency. With fixed \(q\), intersect (AF2) with the countable intersection of the open stage conditions. When \(q\) varies, (AF2) stays outside its existential quantifier, giving the stated intersection with a \(\boldsymbol\Sigma^0_3\) set. The mark tests of §1 can be included at the same level.

**Hardness.** In §4.1 change the bump heights to \(2^{-r}\delta_{r,s}^{\,r+3}\). The series is now uniformly bounded in \(C^2\) for all binary arrays and smooth precisely on \(\mathcal R\), by the derivative of order \(r+3\) on an infinite row. Use the full torus metrics with the flat product as needed. Their positive instances satisfy (AF1) for a single sufficiently large \(q\), by uniform ellipticity and uniform \(C^2\) bounds. At all inputs, including negative ones, the divergence-form operators on the fixed \(d\)-torus have well-defined finite heat traces varying continuously at every positive time. Indeed the coefficients vary uniformly and the min-max comparison just used applies also to these forms, with uniform domination by a fixed rescaled flat heat trace. The obstruction of AG still holds on all negative instances with binary likelihoods. This gives \(\boldsymbol\Pi^0_3\)-hardness on pairs.

### 9.3. Substituting the reached trace or the integer trace vector

For rational \(t>0\) the compression formula (AT2) works exactly as before, using \(K_1^{t+2}\) between the unpadded vectors. Each matrix entry has a continuous extension to the ambient table space. Indeed the approximants in AV have known uniform errors at most \(2^{-j}\) on true models. Starting with the first approximant, add the successive differences clipped to \([-3\cdot2^{-j},3\cdot2^{-j}]\) for the difference from level \(j\) to \(j+1\). The uniformly convergent series is continuous everywhere and unchanged on true models. Keeping the original integer matrices, this gives lower semicontinuous \(\theta_t\) on all tables by (AT2). Finiteness of every such coordinate is a \(\boldsymbol\Pi^0_3\) test. On that subspace the inverse images of open intervals under each coordinate are \(F_\sigma\), hence so are inverse images of open sets in the countable product. Thus substitution in §9.2 raises each finite Borel level by at most one, giving the claimed fourth-level estimates. Exact equivalence to cyclicity follows from the equality at \(t=1\) in §8.2.

For integer trace data alone use the same argument to fill the rational traces. For \(t=k+\delta\) with \(k\ge0\) integral and \(0<\delta\le1\), the function \(z^{t-1}\) on \(0<z\le1\) is the increasing limit of \(z^k\) times the partial binomial sums of \((1-(1-z))^{-(1-\delta)}\) in powers of \(1-z\). Integrate the polynomial partial sums against the moment data from §8.1, namely \(z^l\mapsto\tau_{l+1}\). Their supremum is lower semicontinuous and recovers every rational trace on genuine spectra by monotone convergence. It preserves the given integer coordinates, so success in the augmented test implies exactly the original requirement. This finishes AF.

## 10. Sharp recognition for real analytic geometry, including joint placement

**Theorem AA.** For each positive smooth dimension \(d\), require the metric to be real analytic in some compatible analytic atlas. The recognition complexities for a binary alphabet, or a larger alphabet allowing unused letters, are as follows.

| Required likelihood regularity | Complexity |
|---|---|
| Measurable | \(F_\sigma\)-complete |
| Real analytic in the same atlas | \(F_\sigma\)-complete |
| Hölder of a fixed rational exponent in \((0,1]\) | \(F_\sigma\)-complete |
| Continuous | \(\boldsymbol\Pi^0_3\)-complete |
| Smooth | \(\boldsymbol\Pi^0_3\)-complete |

The three \(F_\sigma\)-completeness assertions remain true with simultaneous exact directed placement in any prescribed positive dimension \(n\) at any given positive separation, with an unspecified finite jump cap. For the other two regularities the upper bounds survive this additional requirement. The hardness proof for those two regularities concerns smooth-side recognition alone.

**Proof of the analytic exhaustion.** Use the compact analytic isometric embedding theorem of [Greene and Jacobowitz](https://annals.math.princeton.edu/1971/93-1/p10), also summarized in the [Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Nash_theorems_%28in_differential_geometry%29). The ambient dimension can be allowed to vary through the integers. For an analytic embedded compact manifold \(S\), nearest point retraction is analytic on a tube by the analytic inverse function theorem on its normal bundle. Use the following countably many types of compact witnesses.

Take a bounded open set \(O\) which is a finite union of rational boxes in the chosen ambient space, and a positive integer \(q\). Take a nonempty compact connected \(S\subset O\) at distance at least \(1/q\) from the complement. Use a smooth \(r:O\to S\) restricting to the identity on \(S\), with \(Dr\) an orthogonal projection of rank \(d\) there and with every coordinate satisfying
\[
                      |\partial^\beta r_i|
                        \le q^{|\beta|+1}|\beta|!
                                  \quad\text{on }O.
\]
If analytic likelihoods are required, impose the same bounds on smooth ambient representatives of those functions on \(O\). Such witnesses exist for some \(O,q\) for every analytic input, by choosing the closure of \(O\) in the analytic tube and extending analytic likelihoods by composition with the retraction. The uniform derivative bounds follow from local convergent power series on a compact neighborhood. Conversely the factorial bounds imply real analyticity locally by Taylor's remainder estimate. The retraction and rank argument of §5.3, now using the analytic inverse function theorem, gives an analytic embedded manifold with the induced analytic metric.

At fixed \(O,q\) pass to Hausdorff convergence of the sets and smooth convergence on compact subsets of \(O\) of the retractions, also of any analytic likelihood witnesses, by Arzelà–Ascoli and diagonal extraction. Each condition survives, including connectedness, since images remain in the limiting set and the restrictions and derivative equations can be tested along converging points. For large indices \(r_j|_S:S\to S_j\) and \(r|_{S_j}:S_j\to S\) are local diffeomorphisms by the derivative comparison in §8.1. Their composites are homotopic to the respective identities by interpolating along short chords within \(O\) and applying the appropriate retraction. Thus they are diffeomorphisms. The induced metrics pulled back by \(r_j|_S\) converge smoothly. Word convergence follows either for the analytic likelihood witnesses by uniform convergence, or after taking a weak-star subsequence for unrestricted measurable likelihoods as in §8.1. These two table classes are therefore countable unions of compact sets. Intersect the latter with the tests of §1 to obtain each other upper bound.

For the smooth-side lower bounds use §3.1 for the two third-level classes and §3.2 for all three \(F_\sigma\) classes. The underlying circles and optional unobserved torus factors are analytic. The finite-support cases of §3.2 have trigonometric polynomial likelihoods. They also admit an exact stationary directed realization on a separated line. Indeed the circle Fourier basis is local for a finite trigonometric polynomial and the one-gap grading is one, so [SH](schedule.md) applies in one coordinate when the likelihood is nonconstant. The independent case needs one site. Padding gives every positive placement dimension. The infinite-support obstruction in §3.2 is independent of the microscopic conditions. This proves hardness for the simultaneous problem as well, and ED supplies the claimed upper bounds.

In particular, varying the smooth geometry with no analytic restriction can strictly raise the descriptive complexity of measurable recognition already for \(d=2\), by AG. The complication is present even with a uniformly bounded positive sensor carried by one heat eigenspace.

## 11. A geometric payoff for fractal functions: every graph dimension excess is intrinsic

The mark regularity calculation in §1 uses only two-time distributions after continuation. With the full word law, [QW](quotient.md) gives a compact metric space \(Z\) with probability \(\nu\) and a marked tuple, and a submetry \(p:M\to Z\) from every smooth realization with continuous marks, carrying normalized volume \(\mu\) to \(\nu\). A submetry maps each closed ball onto the corresponding closed ball of the same radius. In particular
\[
                  d_M(x,p^{-1}(z))=d_Z(p(x),z).                \tag{AGr1}
\]
The following statements apply to any such submetry. They include singular fibers of differing dimensions. No assumption that \(Z\) itself carries the full heat law is needed.

**Theorem AGr.** For any continuous function \(f:Z\to\mathbb R^k\), write \(F=f\circ p\), \(d=\dim M\). Each of the following is independent of the smooth realization:
\[
  \dim_H\operatorname{graph}F-d,\qquad
  \overline{\dim}_{B}\operatorname{graph}F-d,\qquad
  \underline{\dim}_{B}\operatorname{graph}F-d .
\]
The normalized volume of the graph tube of every positive radius is intrinsic as well. It suffices that \(f\) be specified on the recovered space, including by any intrinsic rule applied there. In particular these assertions hold for the observed tuple and its continuous functions. They need no genericity assumptions or regularity of the likelihood fibers.

### 11.1. Exact tubes and box dimensions

For \(E\subset Z\times\mathbb R^k\) put \(\widetilde E=(p\times\mathrm{id})^{-1} E\). Use the Euclidean product of distances, or the maximum product, consistently on both spaces. For every \((x,y)\), (AGr1) gives
\[
              d((x,y),\widetilde E)=d((p(x),y),E).
\]
Consequently for every \(r>0\) and every bounded \(E\),
\[
    (\mu\times\mathcal L^k)\big((\widetilde E)_r\big)
           =(\nu\times\mathcal L^k)\big(E_r\big),                  \tag{AGr2}
\]
where the subscript denotes the open tube. Graphs use \(E=\operatorname{graph}f\). For a scalar graph in the maximum product, the common expression is
\[
                   2r+\int_Z\operatorname{osc}_{B(z,r)} f\,d\nu(z),
\]
since the image of each ball is an interval by connectedness of the ball in the geodesic space \(Z\). For a vector graph the formula is exactly the integral of the vertical \(r\)-neighborhood volume of the local image.

The ambient product upstairs has volume of small balls comparable to \(r^{d+k}\) by compactness of \(M\). Maximal separated sets and coverings therefore identify the upper box excess with
\[
    k-\liminf_{r\downarrow0}
                 \frac{\log(\nu\times\mathcal L^k)(E_r)}{\log r},
\]
and the lower box excess with the corresponding limsup expression. Equation (AGr2) also preserves normalized content or tube oscillations at the corresponding exponents, even if no Minkowski content exists.

### 11.2. The local mass exponent determines the dimension of each fiber

For \(z\in Z\) set \(L_z=p^{-1}(z)\). Every such compact fiber has positive reach by [Kapovitch and Lytchak, Theorem 6.5 and §6.2](https://arxiv.org/pdf/2007.01325#page=22). The needed facts about positive reach are that the squared distance is \(C^{1,1}\) near the fiber, the Hausdorff dimension equals the integer topological dimension, and normal minimizing geodesics remain minimizing up to a common sufficiently small tubular radius. We give the tube exponent argument since no uniform reach over different fibers is being assumed.

Write \(\ell=\dim_H L_z\). The nearest point projection \(\Pi\) is Lipschitz on a small closed tube, from the squared distance gradient and the smooth exponential map. At every differentiability point its derivative has rank at most \(\ell\). Otherwise a projection to \(\ell+1\) output coordinates restricted to a suitable \((\ell+1)\)-plane would have invertible derivative there. Its image contains a neighborhood of the projected value, by the uniform affine approximation on small balls and Brouwer's fixed point theorem applied after subtracting the linear part. This contradicts the Hausdorff dimension of the projection of \(L_z\).

Fix a small tube radius \(a\) as above, below the injectivity radius. The Lipschitz maps
\[
           H_t(u)=\exp_{\Pi u}\!\big(t\,\exp_{\Pi u}^{-1}u\big),
                                  \qquad 0<t\le1 ,
\]
take the tube of radius \(a\) onto the tube of radius \(ta\), by the normal minimizing extension property. At almost every point their derivative is a sum of a uniformly bounded matrix of rank at most \(\ell\) and a term \(O(t)\). Indeed differentiation in the first input of the smooth two-point interpolation acts through \(D\Pi\), and differentiation in the second input vanishes at \(t=0\). The Jacobian is at most \(C_z t^{d-\ell}\). The area formula therefore gives
\[
                 \nu(B(z,r))=\mu((L_z)_r)\le C'_z r^{d-\ell}
                                       \quad(0<r<a).
\]
Conversely for every \(\epsilon>0\), the fiber has at least \(r^{-\ell+\epsilon}\) points separated by \(r\) for all sufficiently small \(r\), by the Hausdorff dimension bound on lower box dimension. Disjoint balls of radius \(r/3\) about them give the matching logarithmic lower bound. Thus the following intrinsic integer exists at **every** point:
\[
        j(z):=\lim_{r\downarrow0}\frac{\log\nu(B(z,r))}{\log r}
                         =d-\dim_H L_z .                        \tag{AGr3}
\]
In particular \(\sup_z j(z)\) lower bounds every possible smooth dimension. The proof gives the upper mass estimate at the exact exponent, with constants depending on the individual fiber.

### 11.3. Exact Hausdorff lifting over singular strata

For an arbitrary nonempty bounded \(E\subset Z\times\mathbb R^k\) let
\(E_j=\{(z,y)\in E:j(z)=j\}\). Then
\[
         \dim_H\widetilde E-d
                =\max_{j:E_j\ne\varnothing}
                         \big(\dim_H E_j-j\big).                 \tag{AGr4}
\]
This proves the Hausdorff assertion by taking the graph. It is the local exponent from (AGr3) that is subtracted on the right.

For the upper bound split \(E_j\) into countably many subsets on each of which the upper ball bound \(\nu(B(z,r))\le C r^j\) holds with common constant and common small radius. Cover such a subset by small balls centered on it. The inverse image of a ball of radius \(r\) is covered by at most \(C' r^{j-d}\) balls of radius \(3r\). Indeed the horizontal preimage of \(B(z,r)\) has an \(r\)-separated subset of maximum cardinality bounded by this number, by disjoint \(r/3\)-balls in \(p^{-1}(B(z,2r))\) and the smooth volume lower bound. The vertical coordinate stays within \(r\) of its center. Lifting covers and using countable stability gives the upper bound.

For the lower bound the projection is 1-Lipschitz, with fibers of Hausdorff dimension \(\ell=d-j\) over \(E_j\). The cases \(\ell=0\) and \(\dim_H E_j=0\) follow immediately. For clarity here is a covering proof in the general case. Take \(0<\alpha<\ell\) and \(0<s<\dim_H E_j\). On a subset \(D\subset E_j\) still of dimension greater than \(s\), every sufficiently fine ball cover of each individual fiber has sum of radius powers \(\alpha\) at least one, with a common fineness threshold. This follows by partitioning according to the threshold and using countable stability. Balls in the ambient product covering a fiber can be projected onto its horizontal ambient manifold for this test.

Suppose a cover of \(\widetilde E\) uses \(N_m\) balls at radii in \((2^{-m-1},2^{-m}]\), with all \(m\) large. We need only consider covers having finite sums at the exponent in question, so each \(N_m\) is finite. For each point of \(D\), some \(m\) has at least \(c\,2^{m\alpha}/m^2\) projected balls of that scale containing the point, since otherwise the fiber sum would be less than one for a sufficiently small absolute \(c\). Enlarge projected images to balls of radius \(2^{-m}\). A maximal \(3\cdot2^{-m}\)-separated subset of points satisfying this multiplicity condition has at most \(C N_m m^2 2^{-m\alpha}\) members, since their incident lists of projected balls are disjoint. Hence \(D\) has covers with \(s\)-sum at most
\[
                       C_s\sum_m N_m m^2 2^{-m(s+\alpha)} .
\]
If \(\dim_H\widetilde E<s+\alpha\), take an intermediate exponent strictly between these quantities and use arbitrarily fine covers with arbitrarily small sums at the intermediate exponent. The displayed bound tends to zero, a contradiction. Sending \(s,\alpha\) to their respective bounds proves (AGr4).

The same reasoning applies to graphs defined by a prescribed dynamical operation on the canonical quotient, including the graph response in [Q §13](quotient.md). It transfers fractal dimension **excess** even between realizations of different dimension. It does not identify an arbitrary generating dynamics from just a dimension number.

### 11.4. Packing and a simplification for scalar graphs

Formula (AGr4) holds also with packing dimension throughout. Use the countable-cover characterization of packing dimension by the infimum, over countable covers, of the supremum of the upper box dimensions. For the upper bound, refine coverings of each \(E_j\) by the same countable uniform-mass pieces as in §11.3. The ball lifting estimate gives the upper box bound on each covered piece by applying it at one radius at a time. For the reverse bound take any countable cover \(A_n\) of \(\widetilde E\) and \(0<\alpha<d-j\). Above each point of \(E_j\) some \(A_n\) meets its fiber in a set of Hausdorff dimension greater than \(\alpha\) by countable stability. Split \(E_j\) into countably many subsets by a choice of such \(n\) and a common threshold below which that intersection has at least \(r^{-\alpha}\) points separated by \(r\) at every scale \(r\). On each subset a separated set in the base lifts to at least this many separated points per member in \(A_n\), using the Lipschitz projection. Thus the upper box dimension of the subset is at most \(\overline{\dim}_B A_n-\alpha\). Taking countable covers and sending \(\alpha\uparrow d-j\) proves the lower bound, with the zero fiber dimension case immediate by projection.

For scalar \(f\), write \(r=\dim_H Z\). Then one can drop the local correction for either Hausdorff or packing dimension, denoted below by \(\dim_*\):
\[
          \dim_*\operatorname{graph}(f\circ p)-d
                  =\dim_*\operatorname{graph} f-r .             \tag{AGr5}
\]
Indeed [Kapovitch–Lytchak, Theorems 1.2, 1.6, 1.7 and 11.1](https://arxiv.org/pdf/2007.01325#page=4) give an open dense regular stratum with a \(C^{1,1}\) Riemannian submersion above it. On it \(j(z)=r\). The other strata are locally of Lipschitz Riemannian dimension at most \(r-1\), so their scalar graphs have both dimensions at most \(r\). The inverse images of these strata are locally closed sets of positive reach with empty interior, since a submetry is open. Each has both dimensions at most \(d-1\).

Here is one proof of the last bound. Work locally in Euclidean coordinates, where positive reach remains a local property as in §6.2 of the cited source. On a smaller patch every point is approached by outside points. Project them to the set and pass to limits of the unit exterior normals. The normal extension property gives at each point \(x\) a unit normal \(n_x\) with \(\langle n_x,y-x\rangle\le C|y-x|^2\) for all nearby set points, uniformly on the smaller patch. This follows by expanding the exterior ball inequality at a common small radius. Split into countably many still smaller patches and finitely many direction classes where \(n_x\) is within \(1/4\) of a fixed direction \(n\). On each piece apply the inequality at both endpoints of a chord to get \(|\langle n,y-x\rangle|\le |y-x|/2\) by shrinking the diameter. Orthogonal projection to \(n^\perp\) is bi-Lipschitz there. This proves the dimension bounds. The corresponding scalar graphs upstairs have dimensions at most \(d\), using the product bound with a bounded interval. Since the regular graphs already project onto open sets of dimensions \(r,d\), the singular parts cannot increase either dimension. Applying (AGr4) on the regular part proves (AGr5).

### 11.5. Why the probability measure matters for box dimension in dimension four

Formula (AGr5) can fail for scalar box dimensions if one counts boxes on the quotient using its unweighted metric alone. Take the round four-sphere and colatitude \(p(x)=\theta\in[0,\pi]\). It is a submetry with \(\nu(d\theta)=c\sin^3\theta\,d\theta\). The observed height \(\cos\theta\) separates the quotient, so QW gives exactly this interval. Include also the continuous scalar
\[
        f(\theta)=\chi(\theta)\theta\sin(\theta^{-2}),
             \qquad f(0)=0 ,
\]
where \(\chi\) is a smooth cutoff equal to one near zero and supported near that endpoint. Use positive affine likelihood pairs for both scalar functions. The second does not change the quotient.

On the interval at scale \(a\), put \(b=a^{1/3}\). For \(\theta\le2b\), the local oscillation of \(f\) at radius \(a\) is at most \(Cb\). For \(\theta\ge2b\) it is at most \(Ca/\theta^2\) by differentiation. With unweighted interval measure the integral of oscillation is therefore \(O(b^2)\). It is also bounded below by \(c'b^2\). On \(\theta\in[c_0 b,2c_0 b]\) for a sufficiently small fixed \(c_0>0\), the radius-\(a\) interval contains a whole oscillation of the phase, since its derivative has magnitude \(2\theta^{-3}\) and \(a=b^3\). Hence the oscillation is at least a constant times \(b\) there. The graph on the interval has exact box dimension \(4/3\).

With the true measure \(\nu\), the contribution from the first region is \(O(b^5)\), and from the second it is \(O(a)\) by integration of the derivative estimate against \(\sin^3\theta\). The vertical tube already contributes \(2a\), so (AGr2) gives exact box dimension **four** upstairs. The apparent quotient box excess \(1/3\) disappears. The Hausdorff and packing dimensions are one downstairs and four upstairs by countably many smooth patches off the endpoint, in agreement with (AGr5). The oscillating function is prescribed in this example. The difference between the metric quotient graph and the graph in any smooth realization is forced by the intrinsic mass distribution of the word law.
