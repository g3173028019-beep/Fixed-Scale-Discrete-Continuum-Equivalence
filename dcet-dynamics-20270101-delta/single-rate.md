# Recovering nonlinear forecast dynamics from the unmodified innovation

At each setting the measurement is just the distribution of
\[
       R_t=(1-t) S_t,\qquad S_t=\sum_{j\ge0}t^j U_j,\qquad
       U_j=X_j-Q_{j+1}.
\]
Here \(z\) is a stationary binary history, newest first, \(X_j={\bf1}_{z_j=+}\), \(Q_j=Q(\sigma^jz)\), and \(Q(z)\) is the conditional chance of prepending a plus to \(z\). Assume \(Q\) is Hölder and bounded away from zero and one. Use separate marginal laws at any sequence of distinct discounts tending to one. The discounts may be **unlabelled**. No pairing across settings, measurement of a derivative or modulation of the readout is required.

**Theorem S.** Suppose that in one model the forecast is a scalar state with continuous monotone updates
\[
                  Q(sz)=F_s(Q(z)),\qquad s\in\{-,+\},           \tag{1}
\]
on the compact range \(K=Q(\Sigma)\). Each map may be increasing or decreasing, and weak monotonicity suffices. Then the marginal data determine the entire stationary binary law and the discounts among **all** positive Hölder binary models. No update maps, state distribution or monotonicity are required of the competitor. The conclusion includes the case of two increasing branches with substantial overlap, without a slope bound. A reversed common vertical orientation corresponds to a global sign change.

The new case of like-directed maps uses an endpoint where repeated, unambiguous symbol choices postpone the unknown tail to arbitrarily high Taylor order. This supplies information beyond the two coefficient equations of [the earlier marginal inverse](marginals.md). The proof recovers the entire history law on just one positive-probability event. Ergodicity then determines the stationary law.

## 1. What is available from the data

The positive Hölder condition gives a full-support mixing Gibbs law. Write \(Q=Q_0\), \(U=U_0\), \(X=X_0\). The analytic moment continuation and negative-discount comparison of [M and its refinement](marginals.md) identify every matching discount and give the laws of \(S_t\) for every \(0<t<1\). The values are in a common positive vertical convention. In particular, at all sufficiently small positive \(t\), the sign of \(S_t\) gives \(X\). Since \(X-S_t=Q_1-t S_t\circ\sigma\), stationarity and conditioning on the tail give
\[
        \mathbb E f(A_t),\quad \mathbb E[Q f(A_t)],\qquad
                   A_t=Q-tS_t                                 \tag{2}
\]
for every bounded continuous \(f\). As in [the two conditional moments calculation](marginals.md), these determine the marginal \(\mu\) of \(Q\) and \(\mathbb E[U\mid Q]\), \(\mathbb E[U^2\mid Q]\). They also determine the marginal of \(U\) by passage to zero in \(S_t\).

For clarity, the first coefficient of the unweighted test gives \(-\mathbb E[U f'(Q)]\), determining the compactly supported first-moment measure. At second order put \(m(dy)=\mathbb E[U_1;Q\in dy]\) and \(n(dy)=\mathbb E[U^2;Q\in dy]\). The observations give \(Dm+D^2n/2\) and \(D(ym)+D^2(yn)/2\). Subtracting \(y\) times the first from the second gives \(m+Dn\), hence \(D^2n\). Compact support gives uniqueness. Thus on any set where \(U\) is determined by \(Q\) in the first model the competitor has the identical deterministic relation almost surely, by zero conditional variance.

If (1) holds and \(\mu\) has an atom \(x\), it is purely atomic. Indeed the countable set of all finite update images of \(x\), including \(x\), is forward invariant for the stationary state process in the direction of prepending signs. Its membership event is invariant modulo null sets by equality of consecutive marginals and this one-sided inclusion, and hence has probability one by ergodicity. The singular inverse [Theorem M](review-transfer.md) then applies. Henceforth assume \(\mu\) nonatomic. It has full support on \(K\). In particular, a monotone branch is invertible on its input up to a null set. The levels having two or more preimages are countable, since the open intervals between different preimages for different levels are disjoint. The image of \(p_s\,d\mu\) by \(F_s\), with \(p_+(x)=x,\ p_-(x)=1-x\), is dominated by \(\mu\). Therefore these exceptional levels have zero probability, as do their branch preimages.

## 2. Propagation from one positive event

The following observation does not require monotone updates.

**Lemma.** Suppose that on a positive-probability event the two models have identical normalized joint laws of \((Q,S_t)\) separately for every sufficiently small \(t>0\). The events can be different in the two models but are fixed as \(t\) varies. If the first model has deterministic scalar updates (1) with nonatomic forecast, the entire stationary laws agree.

Indeed under the restricted law, conditional on \(Q=y\) the variable \(U\) is supported on the union of the two sets
\[
                \{\,{\bf1}_{s=+}-x:F_s(x)=y,\ x\in K\,\}.
\]
For each branch, at most countably many levels have fibers of positive Lebesgue length, by disjointness. Thus the conditional law of \(U\) is singular for almost every observed \(y\), including under the restriction. The same is true after each shift, whose restricted distribution is dominated by a multiple of the unrestricted one. No injectivity of \(F_s\) is needed here.

More generally, assume the joint law of \(H\) and \(U_j+t S_t\circ\sigma^{j+1}\) is known under the two restricted laws, with \(H\) including \(Q_j\) and all earlier recovered coordinates. By passing to zero, the conditional distribution of \(U_j\) given \(H\) agrees and is singular. Disintegrate the observation over \(H\) for countably many \(t\downarrow0\). At each order \(n\), Taylor expansion of a smooth scalar test \(f\) yields
\[
   \sum_{i=1}^n\frac1{i!}
       \mathbb E\left[f^{(i)}(U_j)
         [t^{n-i}](S_t\circ\sigma^{j+1})^i\mid H\right].
\]
The coefficients agree by uniform Taylor remainders at every finite order, with a common full-measure set by using countably many dense smooth tests. Differences of the coefficient measures in \(U_j\) are singular. Consequently their derivatives of distinct orders cannot cancel: integrating the highest order times makes its coefficient absolutely continuous, hence zero, and one descends. This is the distribution argument of [M §1](review-transfer.md). Varying \(n\) identifies the full joint law of \(H,U_j,S_t\circ\sigma^{j+1}\) for each small \(t\), by analyticity of the conditional polynomial moments and bounded moment determinacy. The sign of \(U_j\) yields \(X_j\), and \(X_j-U_j=Q_{j+1}\). Iterate, starting with \(H=Q\).

Thus the two restricted laws have the same history distribution. Almost every such history has the block frequencies of its own unrestricted law, by ergodicity and absolute continuity of the restriction. All block probabilities therefore coincide.

## 3. The endpoint argument for like-directed branches

Let \(a=\min K,\ b=\max K\), with \(a<b\). Every composition over \(n\) symbols maps \(K\) to a set of diameter at most \(C\rho^n\), since that set is the image under \(Q\) of a cylinder. This does not require one-step Lipschitz contraction of the scalar maps.

If both branches are nondecreasing, exactly one branch \(F\) maps \(a\) to \(a\). Otherwise applying any word to \(a\) would give \(a\), contradicting shrinking diameters and nonconstancy. Existence follows from \(F_-(K)\cup F_+(K)=K\). This branch satisfies \(F(x)<x\) for \(x>a\) in \(K\), since otherwise its iterates from \(x\) would be nondecreasing while converging to \(a\). Choose \(c>a\) close enough to \(a\) that only this branch reaches \((-\infty,c)\). Starting at \(x<c\), one can iterate \(F\) indefinitely, always remaining below \(c\).

If both branches are nonincreasing, exactly one branch maps \(a\) to \(b\) and the other maps \(b\) to \(a\). Indeed both extremes must be attained, and any branch interchanging both endpoints would contradict shrinking of its iterates. Let \(F\) be the two-step composition taking \(a\) to \(b\) and then back to \(a\). It is nondecreasing and \(F(x)<x\) for \(x>a\) as before. By continuity relative to \(K\), for \(c>a\) sufficiently close to \(a\), the intermediate upper-end values and returned lower-end values belong to neighborhoods reached only by their respective branches. The same holds at all subsequent two-step iterations.

In both cases let \(D=K\cap(-\infty,c)\), of positive \(\mu\)-mass. We may take \(c\in K\) avoiding the countably many levels at which any of the indicated word compositions, or intermediate branches, can tie with another input. More explicitly each composition is monotone and the pushforward of \(\mu\) by it is absolutely continuous with respect to \(\mu\), by positive lower probabilities of all fixed words. Thus the preimages of all multiple-preimage levels are null. Choose \(c\) outside this countable union of null sets.

There are arbitrarily long words \(w\), of lengths \(k\), given by the successive cycles, in newest-first order. Put \(G_w=F_{w_0}\cdots F_{w_{k-1}}\), with the composition acting from the right. Then
\[
   \{Q<c_w\}=\{Z_k=w,\ Q_k\in D\}\quad\text{almost surely},
                  \qquad c_w=G_w(c).                           \tag{3}
\]
For increasing branches one successively inverts on the exclusive lower-end pieces. For decreasing branches, each pair of inversions crosses the exclusive upper-end piece and returns to the lower one. In either case monotonicity gives the indicated cutoff and the choice of \(c\) excludes ties. In particular \(c_w>a\). On the left event all the earlier innovations \(U_0,\ldots,U_{k-1}\) are determined by \(Q\), by exclusive signs and the successive inverse branches.

We must justify the same event identity in a competitor without assuming any forward update there. On the exclusive neighborhoods \(U\) is a deterministic function of \(Q\) in the source, hence also in the competitor by (2). By stationarity this holds at all shifts. Starting from \(Q<c_w\) we therefore obtain the same inverse path in both laws, including \(Q_k\in D\) and
\[
                     Q_j=G_{w_j\cdots w_{k-1}}(Q_k),\quad j<k .
\]
Conversely, for a fixed tail \(z\) with \(Q(z)=x\in D\), on which prepending \(w\) produces \(Q(wz)<c_w\), the conditional chance of that word is the known positive factor
\[
                b_w(x)=\prod_{j=0}^{k-1}
                     p_{w_j}\big(G_{w_{j+1}\cdots w_{k-1}}(x)\big)
\]
with the empty composition the identity. Null exceptions can be dropped under prepending any fixed word since its conditional probability is bounded below. Thus in the competitor
\[
 \Pr(Q<c_w)=
          \int_{\{Q(z)\in D\}} {\bf1}_{Q(wz)<c_w}
                                    b_w(Q(z))\,d\nu'(z).
\]
The source has the same left side and the same integral without the indicator by (3) and the common marginal \(\mu\). Positivity forces that indicator to equal one almost surely on the indicated set. This proves (3) in both models with the same weighting and the same earlier innovation functions.

### Separating the coefficients by delaying the unknown part

For either law the expression on the left of (2), tested by \(f\in C_c^\infty((-\infty,c_w))\), becomes for small enough \(t>0\)
\[
    \int_{Q(z)\in D} b_w(Q(z))\,
        f\big(G_w(Q(z))+P_w(t,Q(z))-t^{k+1}S_t(z)\big)\,d\nu(z),
                                                               \tag{4}
\]
with the corresponding law in the second model. Here \(P_w\) is the polynomial \(-\sum_{j<k}t^{j+1}U_j(wz)\), whose coefficients are known bounded functions of \(Q(z)\) along this path. To get (4), the compact support of \(f\) leaves a margin below \(c_w\), so the full test at small \(t\) receives no contributions from \(Q\ge c_w\). The weight and earlier coefficients then follow from (3). The allowed range of \(t\) may depend on \(w,f\).

For integers \(i,n\ge0\), define measures on \(D\) by
\[
         m_{i,n}(E)=\int_{Q(z)\in E}[t^n] S_t(z)^i\,d\nu(z).
\]
We show by induction on \(i\) that **all** these measures agree, at every \(n\). The case \(i=0\) is the common marginal. Given the lower orders, fix \(n\) and choose a word above with \(k+1>n\). In (4) compare the coefficient of degree \(i(k+1)+n\). Terms with fewer than \(i\) copies of the unknown series agree by the induction hypothesis, including the weights from the known polynomial. More than \(i\) copies cannot occur. Among the terms with \(i\) copies, powers of \(P_w\) also use \(m_{i,n'}\) with \(n'<n\). Thus use a second induction on \(n\) at this fixed \(i\). The sole remaining difference is
\[
       \int_D b_w(x) f^{(i)}(G_w(x))\,d(m_{i,n}-m'_{i,n})(x)=0. \tag{5}
\]
Only finite Taylor expansions with a uniform remainder are needed.

The \(i\)-th derivative of the pushed weighted difference therefore vanishes on the entire half-line \((-\infty,c_w)\). On that connected interval it is a polynomial density of degree below \(i\), necessarily zero since it vanishes on \((-\infty,a)\). There is no lost mass at the upper endpoint, by the preimage exclusion in (3). The map \(G_w\) is injective outside a \(\mu\)-null set on \(D\), the signed measures are dominated by constant multiples of \(\mu\), and \(b_w>0\), proving equality in (5) at the level of measures. This closes both inductions.

The resulting coefficients give the joint laws of \((Q,S_t)\) conditional on \(Q\in D\) at every \(0<t<1\), by analytic summation of each moment and polynomial approximation. The propagation lemma proves Theorem S for both like-directed cases.

## 4. Oppositely directed branches

Here the quadratic optimization in [marginals §4](marginals.md) applies. One detail extends it from strictly monotone interval maps to weakly monotone maps on arbitrary compact ranges. On \(I_-=-K,\ I_+=1-K\) define \(G(u)=F_-(-u)\) and \(G(u)=F_+(1-u)\), respectively. The two sets are separated by zero. Suppose \(G\) decreases on \(I_-\) and increases on \(I_+\). For almost every height \(y\in(a,b)\) take bounded monotone thresholds \(\alpha(y)<0<\beta(y)\) so that
\[
          (u-\alpha(y))(u-\beta(y))
                  \text{ has the sign of }G(u)-y
\]
when \(G(u)\ne y\). Indeed for each side interpolate across gaps of the compact set by a continuous monotone function, then use its generalized inverse. Take thresholds strictly beyond that branch's interval when its whole range is on one side of \(y\), and ignore the finitely many extreme heights. Reverse the product sign and threshold directions if the monotonicities are reversed. Consequently the integral of this signed product from \(a\) to \(x\) has unique maximum over \(x\in K\) at \(x=G(u)\), for every allowed \(u\).

The expected integral at \((Q,U)\) is determined by (2) since it is quadratic in \(U\). Its maximum expectation is determined by the \(U\) marginal. The source attains the maximum because \(Q=G(U)\). So the competitor must satisfy the same identity almost surely and has the same scalar update functions on \(K\). By continuity and full support these relations hold everywhere. The uniform shrinking of \(G_w(K)\) from the original model now forces identical forecasts on every history. Positive Hölder conditional probabilities give a unique stationary law. This finishes Theorem S.

The like-directed proof in §3 actually needs monotonicity only for the exclusive cycle argument, provided (1) holds. In particular it applies unchanged to a continuous pair with the following local property. There is a sign \(s\) and \(c>a\) in \(K\) such that \(F_s(a)=a\), \(F_s\) is strictly increasing on \(K\cap[a,c]\) with \(a<F_s(c)<c\), and outputs below \(F_s(c)\) arise only from that branch with inputs below \(c\). Then iterating this branch gives precisely the low-end events (3). Neither branch need be monotone elsewhere.

### An exactly uniform example with two increasing nonlinear updates

On \(I=[1/5,4/5]\) let
\[
  H(x)=\int_{1/5}^x(1-v)\,dv,\qquad
  F_-(x)=
     \begin{cases}
        1/5+H(x),&H(x)\le1/4,\\
        9/20+2(H(x)-1/4),&H(x)>1/4,
     \end{cases}
  \qquad F_+(x)=1-F_-(1-x).
\]
The two images are \([1/5,11/20]\) and \([9/20,4/5]\). Both maps are strictly increasing and have Lipschitz constant at most \(4/5\). Indeed on the upper piece the derivative of \(F_-\) is at most \(2\sqrt{(4/5)^2-1/2}<4/5\). Given \(x\) uniform on \(I\), select minus with probability \(1-x\), plus otherwise. The density contributed by the minus update is \(1/|I|\) on its exclusive interval and \(1/(2|I|)\) on the overlap, by change of variables. The plus update supplies the reflection, so the state remains uniform. The stationary state process with these transitions has its state determined by the preceding symbols, by uniform contraction. Its forecast is exactly this state and is positive Hölder.

On the overlap the newest symbol conditional on the current forecast is fair. Elsewhere it is determined almost surely. Thus \(H(X\mid Q)=(\log2)/6\). Given a current forecast and the newest symbol the preceding state is recovered by branch inversion. Repeating and using the Markov property gives \(H(X_0,\ldots,X_{n-1}\mid Q)=n(\log2)/6\). The marginal inverse above succeeds despite this extensive uncertainty from the single raw forecast.

## 5. A second way to propagate, without a scalar update

Suppose
\[
                 \operatorname{var}_n Q\le C\rho^n,\qquad
                 h_\nu\le 2|\log\rho|,\qquad 0<\rho<1 .          \tag{6}
\]
Then for each fixed \(j\ge1\) the law of \((Q_0,Q_j)\) is singular with respect to planar length (area). Indeed a length-\(n\) cylinder, \(n>j\), maps to diameter \(O_j(\rho^n)\). Its probability on a typical code is \(e^{-nh_\nu+o(n)}\), which proves singularity below equality by infinite upper area density. At equality use the centered log conditional probability potential \(\psi+h_\nu\). If it has zero asymptotic variance, its transfer martingale decomposition makes it a continuous coboundary, so the Gibbs law is fair and \(Q\) constant. Otherwise the central limit theorem gives unbounded positive excursions almost surely. For instance the probability that the supremum exceeds any fixed bound is at least \(1/2\) by the limit theorem; unbounded supremum is shift invariant, so has probability one. Bounded Gibbs distortion then gives
\(\limsup_n\nu[Z_n]/\rho^{2n}=\infty\)
at typical samples also at equality. The differentiation theorem excludes an absolutely continuous part in the plane.

Choose a Borel part \(D'\) of the forecast coordinate on which \(\mu\) is absolutely continuous. For almost every \(Q_0\in D'\), every \(Q_j\), \(j\ge1\), has a singular conditional law given \(Q_0\), by slicing countably many planar null sets. The same is true of \(U_{j-1}\) since it is a reflected translate of \(Q_j\) with one of two signs. This remains true under further conditioning, using the same null sections. Thus the propagation lemma works on any positive event of the form \(Q_0\in D'\), without (1).

In particular the endpoint construction in §3 remains a single-rate inverse **even when there is no scalar update outside the exclusive region** under (6), provided the region \(D\) used there has positive absolutely continuous mass. A precise sufficient local hypothesis is that a sign \(s\), threshold \(c>a\) and a continuous strictly increasing \(F\) on \(K\cap[a,c]\) obey
\[
   F(a)=a,\quad a<F(c)<c,\qquad
   Q(sz)=F(Q(z))\ \ (Q(z)<c),\quad
   Q(x)<F(c)\ \Longrightarrow\ x_0=s,\ Q(\sigma x)<c .
\]
For repetitions of \(s\) the same statements hold with the successive cutoffs \(F^k(c)\). To verify this even if \(F\) is not known to map the entire lower interval into itself at first, monotonicity gives \(F(x)<F(c)<c\) whenever \(x<c\); the strict inequalities and continuity give the cutoff induction. The exclusive output determines the preceding state by inversion. Thus (3)–(5) give the joint \((Q,S_t)\) laws on \(D\), which can be restricted to \(D'\subset D\) where the common forecast law is absolutely continuous. The preceding argument proves recovery.

## 6. What one adjacent reading adds

As a distinct observation model, give the joint law of \((R_t,R_t\circ\sigma)\) at each setting, with the same arbitrary sequence of discounts tending to one and no pairing across settings. Under (6) this identifies the whole law with **no** update or exclusive-region hypothesis. It also does so without (6) for every deterministic continuous scalar update, including nonmonotone ones.

In fact even a common unknown positive affine calibration of the pair at each setting is harmless. Center the two coordinates. Orthogonality of innovations gives covariance divided by variance equal to \(t\). Subtract \(t\) times the second centered coordinate from the first and divide by \(1-t\); this is \(U\) times the gain. The maximum of the positive support minus the maximum of the negative support of this scaled innovation is exactly the gain, since the two supports are translates by that amount. Thus the pair supplies \(U\) and \(S_t\circ\sigma\). The identity \(Q_1={\bf1}_{U>0}-U\) and stationarity give the joint law of \(Q,S_t\). To continue these joint laws from the sequence of settings to all small discounts one applies [the moment argument in M §2](review-transfer.md) to \(\mathbb E[Q^k R_t^n]\). The additional Hölder factor at time zero fixes the initial time in the ordered moment calculation. At most \(n\) positive gaps occur, each giving at most one pole, canceled by \((1-t)^n\). This verifies the continuation for both coordinates together.

If \(\mu\) is singular, the original marginal inverse already suffices. Otherwise restrict to its positive absolutely continuous part in §5 or apply §2 directly for a nonatomic deterministic-update model. An atom in the latter case again implies a purely atomic forecast. This completes the adjacent-reading assertion.

## 7. A finite number of same-rate observations always suffices

There is a finite-observation extension of §6 with no inequality (6). Let
\[
 k=\max\{d\ge1:\text{some }(Q_{i_1},\ldots,Q_{i_d}),\
      0\le i_1<\cdots<i_d,\ \text{has a nonzero absolutely continuous part}\},
\]
with \(k=0\) if the set is empty. Then for any \(\rho\) in the exponential variation hypothesis,
\[
                            k<h_\nu/|\log\rho| .                 \tag{7}
\]
Indeed the projection of a cylinder of length \(n>i_d\) has diameter \(O_{i_d}(\rho^n)\) in \(\mathbb R^d\). The density argument of §5 works with area replaced by \(d\)-dimensional volume, including equality by the same excursion argument.

For \(k>0\) choose indices attaining the maximum, with \(i_1=0\) by stationarity. At each of the settings give the joint law of the readings at times
\[
                       i_j,\ i_j+1,\qquad 1\le j\le k .
\]
There are at most \(2k\) readings of the **same** observable at the **same** discount. All these data together determine the stationary source even among competitors of unknown \(k\). Equivalently some finite consecutive time block always suffices. The choice of sparse indices, and hence the length of the consecutive block, can depend on the source. Formula (7) bounds the number of sparse readings, not the largest gap.

To prove it, use the adjacent pairs as in §6 to obtain
\[
        H=(Q_{i_1+1},\ldots,Q_{i_k+1}),\qquad S_t\circ\sigma^{i_k+1}
\]
jointly. The same analytic continuation applies: any fixed product of the coordinates of \(H\) is one Hölder observable at time zero. In the ordered moment expansion the summation indices begin at the fixed time \(i_k+1\); separating the first index from this lower cutoff leaves a fixed transfer power and a geometric transfer sum. Again there are at most \(n\) poles for the \(n\)-th normalized moment. Restrict the common law to a positive-probability Borel set of \(H\) on which its distribution is absolutely continuous. By maximality every vector \((H,Q_l)\) for \(l>i_k+1\) is singular in dimension \(k+1\). Its null sections show that every later \(Q_l\) is conditionally singular given \(H\) on this event. Consequently the propagation argument of §2 recovers the restricted law of the binary tail from \(i_k+1\) onward. A finite initial deletion does not affect limiting frequencies, so this identifies the entire stationary law. If \(k=0\), one calibrated marginal at each setting suffices by the singular theorem.

Theorem S and the local version in §5 concern the unaltered **separate scalar distributions**. Sections 6–7 use joint observations at a single rate. None of the proofs asserts that every positive Hölder binary law with a general absolutely continuous forecast admits an exclusive endpoint, or resolves the unrestricted single-rate marginal problem.
