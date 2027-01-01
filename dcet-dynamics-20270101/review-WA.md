# Review of WA and WH, with a critical extension

This note uses the notation and hypotheses of [W7–W9](weierstrass.md), with a compact smooth Riemannian manifold \(X\) without boundary. The rough operator \(\mathcal R_r(T,\lambda)\) sends each \(C^r\) seed to its discounted sum modulo \(C^r\). The derivative growth factor is \(G(T)=\lim_n\|DT^n\|_\infty^{1/n}\).

## 1. Independent checks

I found no proof gap in WA or WH as stated.

* In WA, the simultaneous bumps are selected for a **finite** set before the common step goes to zero. The summable majorant can depend on that set. The norm bound after the limit cannot, and disjoint support gives exactly this uniformity. For critical equality the Lyapunov sum test is essential. A single large derivative need not exist after discounting.
* The subcritical proof controls all lower derivatives by a finite lower triangular matrix. At order zero the diagonal equals one even if a derivative vanishes. The spectral radius after discount is strictly below one by the chosen block size.
* In the matched-power argument, the indices agree on a cofinite additive semigroup. For a non-surjective map one cannot cancel an arbitrary common right factor. The eventual identity, rather than equality of the maps, is the correct conclusion there.
* In WH the length of the image arc is \(O((G/B)^n)\). It stays in a uniform normal chart, and the Taylor error at \(t_n=cG^nB^{-2n}\) is \(O(c^2(G/B)^{2n})\) against the initial displacement at least \(c(G/B)^{2n}\). The \(2n+1\) forbidden distances exclude total interval length at most \(2(2n+1)u_n/(8n+8)<u_n\). The seed is nonpositive, making the bound robust to returns. Smooth approximation need only preserve the \(C^1\) norm bound, not a bound on higher derivatives. The final base \(\lambda G^\gamma(G/B)^{2(1-\gamma)}\) tends to \(G^{\gamma-\alpha}>1\). The conclusion concerns the supremal global exponent, with no assertion at the endpoint.

## 2. Extension to smooth maps with open coincidences

Let \(T,S\) be \(C^r\), \(r\ge1\) integral, and let \(0<\lambda,\mu<1\). Define the expansion cutoff
\[
                           \chi_*=-\frac{\log\lambda}{r}.
\]

**Theorem WA+.**

1. For every such \(T\), \(\mathcal R_r(T,\lambda)=0\) if and only if \(\lambda G(T)^r<1\). The residual failure of \(C^{r-1,1}\) in WA also holds without analyticity.
2. Suppose \(\mathcal R_r(T,\lambda)=\mathcal R_r(S,\mu)\ne0\). Then \(\lambda=\mu\). For every ergodic \(T\)-invariant probability with largest derivative exponent at least \(\chi_*\), the maps agree on its entire support. The same holds with the roles reversed. In particular a single such measure of full support suffices to recover the map on all of \(X\).
3. In dimension \(d\) the maps have exactly the same ergodic invariant probabilities of measure entropy at least \(d\chi_*\), with identical dynamics on their supports. If either topological entropy is strictly greater than \(d\chi_*\), the two topological entropies are equal. Knowing the rough operators for a sequence of discounts increasing to one determines topological entropy and the map on the closed union of supports of all positive-entropy ergodic measures.

The new issue is the presence of exact local coincidences of iterates. Distinct analytic maps were already treated by WA. Here one must group repeated visits, including possibly repeated visits with large first derivatives at a critical orbit.

### 2.1. A grouped bump inequality

Remove from \(X\) the boundaries of the coincidence sets for every pair of iterates under consideration, including the identity. The resulting dense residual set \(D\) has this property. At \(x\in D\), whenever two iterates take the same value, their germs agree near \(x\). Each pair may use its own neighborhood.

For a point \(y\) in the union of the two forward orbits from \(x\), let
\[
 a_y=\sum_{n:T^n x=y}\lambda^n,\qquad
 b_y=\sum_{j:S^j x=y}\mu^j .
\]
The derivatives at \(x\) of all visiting maps coincide when \(x\in D\). Denote this derivative by \(L_y\). If the rough operators agree, there is a constant \(C\) such that
\[
            \sum_y |a_y-b_y|\,\|L_y v\|^r\le C\|v\|^r
                          \qquad(x\in D).                          \tag{A1}
\]
In the one-system case of a vanishing operator omit \(S\) and use \(b_y=0\).

Indeed the difference of the unquotiented sums acts boundedly from \(C^r\) to \(C^r\) by closed graph. For a finite selection of **distinct** centers \(y\) with \(L_y v\ne0\), and unit \(v\), use one bump per center of radius \(h\|L_yv\|/2\) with signed height \(\operatorname{sgn}(a_y-b_y)\) times the radius to power \(r\). For small \(h\) the supports are disjoint, with a common \(C^r\) norm bound. The normalized \(r\)-th forward difference at \(x\) along its unit geodesic has limit \((-1)^r2^{-r}\) times the selected sum in (A1). Each fixed visiting iterate contributes just its value at step zero, by differentiability. All others eventually miss. For the fixed selection geometric domination justifies the limit. The operator bound is independent of the selection. This proves (A1).

In the one-system case (A1) gives directly
\[
               \sum_{n\ge0}\lambda^n\|DT^n(x)v\|^r
                                \le C\|v\|^r .                       \tag{A2}
\]
For each finite partial sum extend this by continuity from \(D\). Calling the full sum \(F_x(v)\), one has
\[
 F_{Tx}(\lambda^{1/r}DT(x)v)
 =F_x(v)-\|v\|^r\le(1-1/C)F_x(v).
\]
Consequently \(\lambda G(T)^r\le1-1/C<1\). Together with subcritical convergence in WA this proves part 1. The same proof uses only a uniform bound on normalized \(r\)-th differences of discounted sums. The closed-sets argument at the end of WA gives the residual statement.

### 2.2. The discount is visible even at critical growth

Assume the common operator is nonzero. At \(x\in D\) list the successive first visits of \(T\), indexed by consecutive times starting with zero until the first repetition, or indefinitely if there is none. A first visit at time \(n\) has weight \(a_y=\lambda^n\) except on an eventual cycle of period \(p\), where it is \(\lambda^n/(1-\lambda^p)\). The analogous statement holds for \(S\).

Suppose \(\lambda\) is not a positive integral power of \(\mu\). Choose \(\epsilon>0\) so small that two consecutive first visits cannot both have matches satisfying
\[
               \frac{\mu^j}{\lambda^n}
                       \in\left[\frac{1-\epsilon}{1+\epsilon},
                                    (1+\epsilon)^2\right].          \tag{A3}
\]
Indeed division of the two ratios would put an integral power of \(\mu\) arbitrarily close to \(\lambda\), impossible since \(\mu^{\mathbb Z}\) is discrete in \((0,\infty)\).

Call a first visit bad if \(|a_y-b_y|\ge\epsilon a_y\). Except at boundedly many centers, every nonbad visit has an \(S\) first visit \(j\) satisfying (A3). To see this, exclude centers with either cyclic inflation factor greater than \(1+\epsilon\). Such a cycle must be short, so the number of excluded centers is bounded independently of \(x\). Away from them the assertion follows from \(|a_y-b_y|<\epsilon a_y\).

Hence runs of nonbad first visits have uniformly bounded length, say \(K\). Every first index is within \(K+1\) steps after a bad index or the initial index zero. For \(w_n=\lambda^n\|DT^n(x)v\|^r\), the estimate \(w_{n+1}\le\lambda\|DT\|_\infty^r w_n\) bounds the sum of first-visit weights by a constant times \(\|v\|^r+\sum_{\rm bad} w_n\). The latter sum is bounded by (A1) divided by \(\epsilon\). All cyclic repetitions together cost a factor at most \(1/(1-\lambda)\), because coincident iterates have equal derivatives at \(x\). This gives (A2) on \(D\) and hence everywhere. It contradicts part 1. We conclude \(\lambda=\mu^k\) for some positive integer \(k\). Interchange the roles to get \(\mu=\lambda^l\), forcing \(k=l=1\).

### 2.3. A pointwise test for mismatched first jets

Write \(J_n^T(x)=(T^n x,DT^n(x))\), and likewise for \(S\). For **any** \(x\) with
\[
                   \sum_n\lambda^n\|DT^n(x)\|^r=\infty ,
\]
one has
\[
       \sum_{\{n:J_n^T(x)\ne J_n^S(x)\}}
                  \lambda^n\|DT^n(x)v\|^r\le C'\|v\|^r .             \tag{A4}
\]
The point need not be in \(D\).

First, all \(T\) jets at \(x\) are distinct. If two coincided, the chain rule would repeat all their successors, so the derivatives would be bounded. If the \(S\) jets repeat, only finitely many occur, hence all sufficiently late \(T\) jets are absent from that list. Select a finite set \(I\) of such late indices. Choose \(N\ge\max I\) so large that the weight tail \(\sum_{j>N}\lambda^j\) is much smaller than \(\min_{n\in I}\lambda^n\). At nearby points in \(D\), the \(T\) visit centers through \(N\) are distinct, and the selected ones are absent from the \(S\) visits through \(N\). Indeed for those finite comparisons any distinct jets remain distinct by continuity, and equality of centers on \(D\) would imply equality of jets. Apply (A1) to those centers and pass to \(x\), extending \(v\) continuously in a chart. This bounds \(\sum_{n\in I}\lambda^n\|DT^n(x)v\|^r\) uniformly in \(I\). Taking a finite orthonormal basis contradicts divergence. Thus all \(S\) jets are distinct too.

Now select an arbitrary finite subset of the mismatch indices in (A4). Near \(x\) in \(D\) both lists of centers through \(N\) are separately distinct and same-index matches on the selected set remain excluded. A possible match at a different index has weight difference at least \((1-\lambda)\lambda^n\). Take both tails smaller than \((1-\lambda)\min_{n\in I}\lambda^n/4\). The selected weight differences are still at least \((1-\lambda)\lambda^n/2\). Apply (A1) and pass to \(x\) as above. This proves (A4).

### 2.4. Weighted visits to the expanding part

On the unit tangent bundle use the map
\[
             P(x,v)=(Tx,DT(x)v/\|DT(x)v\|)
\]
where defined, with arbitrary measurable extension at zero derivatives, and the weight \(a(x,v)=\lambda\|DT(x)v\|^r\). Suppose \(\eta\) is an ergodic \(P\)-invariant probability with \(\int\log a\,d\eta\ge0\). The logarithm is bounded above, so it is integrable and \(a>0\) almost surely.

For any set \(A\) of positive \(\eta\)-mass, almost surely
\[
        \sum_{n\ge0}\left(\prod_{i=0}^{n-1}a(P^i z)\right)
                                  1_A(P^n z)=\infty .             \tag{A5}
\]
Indeed denote the sum by \(F(z)\). Finiteness is invariant modulo null sets by \(F=1_A+a F\circ P\). If finite almost surely then \(F>0\) by ergodicity, and on some subset \(A'\subset A\) of positive mass \(1_A/F\) is bounded below by a positive constant. Thus for some \(\delta>0\)
\[
               \log a\le\log F-\log F\circ P-\delta 1_{A'} .
\]
The telescoping difference divided by \(n\) tends to zero in probability since \(\log F\) is finite and stationary. Birkhoff's theorem would imply \(\int\log a\,d\eta<0\), a contradiction.

The product in (A5) equals \(\lambda^n\|DT^n(x)v\|^r\). Taking \(A\) to be the whole bundle gives the divergence required for (A4). If the lifted first jets \((Tx,DT(x)v)\) and \((Sx,DS(x)v)\) differ on a set of positive \(\eta\)-mass, restrict that set to \(a\ge\delta>0\) while keeping positive mass. At any visit to it at time \(n\), one of \(n,n+1\) must be a mismatch in (A4), by the chain rule. The weight at \(n+1\) is at least \(\delta\) times that at \(n\), so (A4) bounds the sum in (A5) by \((1+\delta^{-1})C'\), impossible. Thus the two lifted first jets agree on the support of \(\eta\), by continuity of the unnormalized maps.

To obtain such a lift for an ergodic base probability \(\nu\) of largest exponent \(\chi\ge\chi_*\), take a \(\nu\)-generic point \(x\) with \(\lim_n n^{-1}\log\|DT^n(x)\|=\chi\). For each \(n\) take a maximizing unit vector \(v_n\) and the empirical measure on the first \(n\) tangent iterates of \((x,v_n)\). Every weak limit projects to \(\nu\). Upper semicontinuity of \(\log a\), with value \(-\infty\) at zeros, gives its integral at least \(\log\lambda+r\chi\ge0\), using bounded truncations from below and then monotone convergence. In particular the discontinuity set of the extended map \(P\) has zero limit mass. The empirical limit is invariant by testing continuous functions and their compositions with \(P\), continuous almost everywhere for that limit. An ergodic component with integral at least zero projects to \(\nu\), since \(\nu\) is ergodic. This proves part 2 including the critical case.

Finally [Ruelle's inequality for differentiable maps](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B51%5D.pdf) bounds each ergodic entropy by \(d\max(0,\chi)\). A measure reaching \(d\chi_*\) therefore sees identical maps on its support. Conversely use the same argument for \(S\). The variational principle gives part 3. If all the given rough operators vanish for discounts tending to one, part 1 gives \(G(T)\le1\) and topological entropy zero by the Lipschitz bound in WA.

The comparison uses responses to all seeds. A natural measurement producing a single scalar function is a separate inverse problem.
