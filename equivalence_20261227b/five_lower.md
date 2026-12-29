# Five observations exclude a line for generic smooth metrics

## 1. The spatial conclusion

**Theorem F5.** On each closed connected smooth manifold of dimension \(d\ge2\) there is a residual set of smooth metrics with the following property. For any fixed \(\tau>0\), let \(K=e^{-\tau\Delta_g}\) on probability volume. Observe the unit and any normalized real eigenfunction \(f\) at positive energy, writing \(Kf=b f\). A stationary reversible probability chain with strictly positive site masses, a bounded normalized real eigenprobe \(Pg=b g\), and a spectral gap below the stationary eigenvalue cannot match all strictly positive integer gap words through five insertions on a separated subset of a line with bounded jumps. The separation and jump bound may be chosen freely, with fixed positive separation. The same conclusion holds residually in each given smooth conformal class on a surface.

Here the spectral gap means \(\sup\sigma(P|_{1^\perp})<1\), with no condition at \(-1\) or at zero. It is automatic for an exact finite complete nonconstant cutoff identified with the smooth band. The letter \(g\) in the statements on chains denotes the discrete probe. Metric subscripts are omitted below. At a single prescribed step, [CF](../dimensions_20261227/curvature_four.md) realizes all the corresponding four-insertion comparisons, even on a full line lattice. Thus the threshold in the number of insertions for this spatial class is exactly five. In particular a generic four-dimensional source with any nontrivial complete band requires microscopic dimension at least two for five observations. There is no assertion here that two suffice.

In F5 and F5a one may allow any probe \(g\in L^{6+\varepsilon}(\pi)\) for some \(\varepsilon>0\). This extension is useful for limits of comparisons without a common pointwise bound.

More generally, the obstruction is a bound on the rank of the interaction across cuts enclosing almost all stationary mass. A connected graph need not be embeddable in a line for this obstruction to apply. The proof uses [FW](five_lower_windows.md) to detect many disjoint energy intervals and the small variation of polynomial matrix ranges at separated logarithmic scales.

### A statement in terms of spectral projections

Use \(e_x=\mathbf1_x/\sqrt{\pi_x}\), \(E_t=\mathbf1_{\{t\}}(P)\), and fix \(0<t_0\le1\). For a finite set \(B\) and an integer \(r\ge0\), let \(q_r(B)\) be the least integer \(q\ge1\) with the following property. Outside at most \(q\) exceptional values of \(t\) in \((0,t_0)\) one has
\[
          E_t e_x=\sum_{a=1}^r p_{xa}(t) z_{a,t}
                          \qquad(x\in B),                       \tag{1}
\]
where \(p_{xa}\) are real polynomials of degree at most \(q\), and \(z_{a,t}\in\operatorname{ran}E_t\) are arbitrary vectors. Put \(q_r(B)=\infty\) if impossible. The vectors may vary freely with \(t\) and \(B\), and no bound is placed on the polynomial coefficients. A scalar common denominator can be absorbed into these vectors, excluding its roots if necessary. Only point projections are tested. Continuous spectral measure is unrestricted. When \(r=0\), the quantity simply counts, up to the floor 1, the distinct eigenvalues in that interval seen in \(B\).

**Theorem F5a.** On a residual set as in F5, for every such exact five-insertion comparison and every sequence of finite sets \(B_R\), indexed by positive integers, with
\[
                 \pi(B_R^c)\le C e^{-cR} \quad(C,c>0),         \tag{2}
\]
one necessarily has, for every fixed \(r,t_0\),
\[
   \limsup_{R\to\infty}
      \frac{\log\log(e+q_r(B_R))}{\log R}\ \ge\ 1 .             \tag{3}
\]
For \(r=0\) this is already true at four insertions. For each **preassigned** function \(Q:\mathbb N\to[1,\infty)\) with \(\log(1+Q(R))=o(R)\), one can instead choose a residual set excluding the eventual bound \(q_r(B_R)\le Q(R)\), simultaneously for all fixed \(r,t_0\). The residual set in this last formulation may depend on \(Q\). We do not claim a positive lower bound for \(\limsup R^{-1}\log q_r(B_R)\) uniformly over model-dependent subexponential rates.

The hypothesis (2) can be used in place of a spectral gap in F5a. All the results concern one fixed positive spacing. The increasing energy tests below are observations of a single fixed comparison.

## 2. How a spatial cut implies (1)

Let \(\Pi_B\) be coordinate projection in the chain Hilbert space. Set \(A=\Pi_B P\Pi_B|_B\) and \(C_B=\Pi_B P\Pi_{B^c}\), with the latter viewed from the exterior into \(B\). If \(\operatorname{rank} C_B\le r\), then
\[
                      q_r(B)\le\max(1,|B|).                    \tag{4}
\]
Indeed \(E_t\Pi_B(tI-A)=E_t C_B^*\) as maps from the interior. Factor \(C_B^*\) through \(\mathbb R^r\). Right multiplication by \(\operatorname{adj}(tI-A)\) gives polynomials of degree at most \(|B|-1\) and a scalar determinant, absorbed into the \(z_{a,t}\). Exclude the at most \(|B|\) roots. This argument is valid for every eigenvalue multiplicity.

Suppose \(P\) has a spectral gap as in F5. With \(D=(I+P)/2\), one has \(\delta=\|D|_{1^\perp}\|<1\). If \(B_R\) contains the support of \(D^R\mathbf1_{x_0}\) for one site \(x_0\), then
\[
    \pi(B_R^c)\le\|D^R(\mathbf1_{x_0}/\pi_{x_0})-1\|_2^2
                          \le \delta^{2R}/\pi_{x_0}.            \tag{5}
\]
Thus in a line with separation \(a>0\) and jumps bounded by \(J>0\), take the sites within distance \(RJ\) of \(x_0\). There are at most \(1+2RJ/a\) such sites. Only the two boundary strips of width \(J\) communicate with the exterior, giving rank at most \(2(1+\lfloor J/a\rfloor)\). Equations (3)–(5) contradict one another. This proves F5 from F5a. More generally any choice of such sets of polynomial size in \(R\) must have unbounded cut ranks. If the bound on the cut rank is available only at isolated radii without control of their spacing, the limsup in (3) must be respected.

## 3. The identities furnished by four and five insertions

Use a base metric satisfying [EC](../dimensions_20261227/generic_cyclicity.md) and [FW](five_lower_windows.md) with the threshold sequence specified below. By EC the simple heat eigenlines all occur in \(f^2\), including the constant. The vectors \(K^j f^2\), \(j\ge1\), have dense span by the spectral theorem. Indeed a vector perpendicular to all gives a finite signed measure annihilating every positive power on \([0,1]\), with no atom at zero. Polynomial approximation gives the zero measure.

At order four with outer waits 1 and central wait \(u+v\), divide by \(b^2\) to obtain equality of the Gram matrices of \(K^u f^2\) and \(P^u g^2\), \(u\ge1\). The resulting isometry \(U\) into the atomic space obeys
\[
        PU=UK,\quad U K^j f^2=P^j g^2\ (j\ge1),\quad
        U^*g^2=f^2.                                             \tag{6}
\]
For the last identity \(U^*P=KU^*\) and injectivity of \(K\) suffice. In fact \(P(g^2-U f^2)=0\). At order five with the two inner waits \(u,v\ge1\), the same grouping and division by \(b^2\) gives
\[
          U^*(g P^u g^2)=f K^u f^2\qquad (u\ge1).              \tag{7}
\]
Indeed one tests against the dense span of \(K^v f^2\). If \(g\) is bounded then \(U^*M_gU=M_f\) on the entire smooth space. For \(g\in L^{6+\varepsilon}\), the left input in (7) belongs to \(L^{2+\varepsilon/3}\) by Hölder and the Markov contraction estimate. This suffices for the same pairing. There is no inference about the perpendicular component of \(M_g U\).

For \(r\ge1\) take \(l=r+1\). Define for \(1\le\nu\le l\)
\[
     a_\nu'=g P^\nu g^2,\qquad
     y_\nu=U^*a_\nu'= f K^\nu f^2,\qquad
     y_{\nu,R}=U^*\Pi_{B_R} a_\nu'.
\]
By (2) and Hölder,
\[
   \|y_\nu-y_{\nu,R}\|_2
      \le \|a_\nu'\|_{2+\varepsilon/3}
                     \pi(B_R^c)^{1/2-1/(2+\varepsilon/3)}
      \le C' e^{-c' R}.                                        \tag{8}
\]
In the case \(r=0\) take \(l=1\), \(a_1'=g^2\), \(y_1=f^2\). Then (6) and (2) give the same assertion with no use of (7).

## 4. A polynomial matrix on separated logarithmic intervals

Let \(H(t)\) be a real \(l\times r\) matrix with entries of degree at most \(q\), \(r<l\). Consider disjoint intervals in the variable \(\log t\) with pairwise gaps greater than \(2N\). Except for \(O_l((1+q)^2)\) intervals, each interval admits a single unit \(u\in\mathbb R^l\) such that
\[
     |\langle u,z\rangle|\le C_l(1+q)e^{-N}\|z\|
                 \qquad(z\in\operatorname{ran}H(t))             \tag{9}
\]
for every \(t\) on that interval, provided \(lq e^{-N}\le1/4\).

For zero generic rank this is trivial. Otherwise choose \(s\) columns of maximal generic rank \(s\) with a nonzero exterior product \(W(t)=\sum_{k=0}^{sq} w_k t^k\). For every pair of nonzero coefficient vectors of distinct degrees exclude the intervals meeting the set
\[
   |\log\|w_k\|-\log\|w_j\|+(k-j)\log t|\le N.
\]
Each such set has length at most \(2N\) and can meet at most one interval. On a remaining interval the same degree dominates throughout. The sum of all other terms has norm at most \(sq e^{-N}\) times that dominant norm. The wedge is therefore nonzero everywhere on this interval and \(W(t)/\|W(t)\|\) is within \(2sq e^{-N}\) of a fixed unit vector. The columns selected span the entire range because all higher minors vanish identically. Choose a unit vector \(u\) perpendicular to the range at one point of the interval. Interior multiplication by \(u\) contracts exterior powers with norm at most 1, and its norm on a unit simple \(s\)-vector is exactly the length of the projection of \(u\) to that \(s\)-plane, by expansion in an orthonormal basis. Subtraction of the two unit wedges now proves (9). This argument allows arbitrary conditioning of all coefficients.

## 5. Contradiction on a common interval

Assume first that (3) fails. For some \(0<a<1\) we then have \(q_r(B_R)\le\exp(R^a)\) eventually. Take in FW
\[
          \omega_N=\log\log(N+e^e),\qquad
          R=\lceil\omega_N^2\log N\rceil .
\]
For the preassigned envelope assertion choose instead any \(0<\omega_N\le\log\log(N+e^e)\) tending sufficiently slowly to infinity that
\[
      \omega_N^2\sup_{k\ge\log N}
                     \frac{\log(1+Q(k))}{k}\longrightarrow0 .
\]
Use the same formula for \(R\). In both situations \(q=q_r(B_R)=N^{o(1)}\) and \(C'e^{-c'R}=o(N^{-\omega_N})\). In the first situation the one choice of \(\omega_N\) handles every \(a<1\).

Apply (1) to \(B_R\) and combine its coefficients with the fixed vectors \(a_\nu'\) to form an \(l\times r\) polynomial matrix
\[
                  H_{\nu a}(t)=
                   \sum_{x\in B_R}\langle e_x,a_\nu'\rangle
                                                      p_{xa}(t).
\]
For a smooth eigenfunction \(\phi_j\) with \(t=b_j\in(0,t_0)\) outside the exceptional values, the coefficient vector \((\langle\phi_j,y_{\nu,R}\rangle)_\nu\) lies in \(\operatorname{ran}H(t)\). Indeed \(U\phi_j\) is in \(\operatorname{ran}E_t\), and the coefficients multiplying the columns are \(\langle U\phi_j,z_{a,t}\rangle\).

Use the arbitrarily large \(N\) supplied by (FW1) for our list. Each interval \(I=I_{j,N}\) of smooth energy maps to an interval of \(\log t=-\tau\lambda\) below \(\log t_0\). The gaps between such intervals are at least \(2\tau h_N>2N\) eventually. At most \(q\) intervals meet the exceptions in (1), and at most \(O_l((1+q)^2)\) further intervals are lost in (9). There are \(\lfloor N^\alpha\rfloor\) intervals, so at least one remains. For that interval use its one unit vector \(u\) from (9), and sum squared coefficients over all smooth eigenlines in \(I\). This gives
\[
 \left\|\mathbf1_I(L)\sum_\nu u_\nu y_{\nu,R}\right\|_2
       \le C_l(1+q)e^{-N}\Big(\sum_\nu\|a_\nu'\|_2^2\Big)^{1/2}.
\]
Replacing \(y_{\nu,R}\) by \(y_\nu\) adds at most \(\sqrt l C'e^{-c'R}\). The resulting upper bound is \(o(N^{-\omega_N})\), contradicting the heat-family version of (FW1) on \(\sum_\nu u_\nu K^\nu f^2\), or (FW1) with \(v=f\) for \(r=0\). This proves F5a and F5. \(\square\)

## 6. Finite stable exclusion for a fixed line class

**Corollary F5b.** Fix \(a>0\), a jump bound \(J\), an upper spectral gap \(\kappa>0\) below 1, and a common probe bound \(M\). For a source as in F5 there is a finite list of stationary words at strictly positive integer gaps through five observations and a positive tolerance excluding the whole class of reversible probability chains on separated subsets of the line with those bounds and normalized probes. One may allow small errors in normalization and omit an exact eigenprobe hypothesis.

To prove this, suppose there were comparisons converging on successively longer finite prefixes of an enumeration of the countably many scalar words, with normalization tending to 1. After translations their stationary masses are uniformly tight. Indeed, for a median \(m\) of the position, clip the coordinate \(x-m\) to \([-T,T]\). Its Dirichlet form is at most \(J^2/2\), so its variance is at most \(J^2/(2\kappa)\). Zero is a median of the clipped coordinate, so the squared mean is at most twice that variance by considering the half of the mass on the opposite side. Letting \(T\to\infty\) gives \(\mathbb E|x-m|^2\le3J^2/(2\kappa)\). Translate by the median.

Partition the line into half-open bins of width \(a/2\). Each bin contains at most one site. Extend missing sites by zero mass, zero probe and a holding row. There is a uniform finite interaction range in bin indices. Along a diagonal subsequence, masses, positions within the closed bins, transition entries and probes converge coordinatewise. The limiting masses sum to 1 by tightness. Remove zero-mass indices. Detailed balance implies that a positive-mass row sends no mass to a removed index, and the surviving chain remains stochastic by the finite range. Surviving positions are still \(a\)-separated, and nonzero transitions retain jump bound \(J\). The gap inequality passes on finitely supported functions by finite range and then on all of \(L^2\) by continuity.

Each fixed word converges to the word on the limit, by tightness of the initial site, finite propagation at every fixed wait and the common bound \(M\). The same holds for the normalization. The two-factor words at waits 1 and 2 imply \(\|(P-b)g\|_2^2=0\) by reversibility and normalization. The limit contradicts F5. Thus some finite prefix and positive tolerance suffice. This is an existence statement about a finite test. It gives no effective maximum wait or common tolerance when the bounds vary.

## 7. Finite exclusion with no common amplitude bound

For \(p>1\), \(0<b<1\), let \(t>0\) be the unique solution of
\[
          \frac{\cosh((p-1)t)}{\cosh(pt)}=b,\qquad
                     D_p(b)=\frac1{\cosh(pt)}.                 \tag{10}
\]
The ratio decreases strictly from 1 to 0 by its logarithmic derivative. In particular \(D_p\) depends continuously on \(p,b\).

**Corollary F5c.** Fix \(a,J\) as in F5b and any exact finite orthonormal family of microscopic eigenprobes \(g_j\) with the prescribed multipliers \(0<b_j<1\) of the observed positive smooth eigenfunctions. Each probe is bounded in its own model with no bound common to the competitors. Suppose the spectral top of \(P\) on the orthogonal complement of 1 and this family is at most a fixed \(\theta<D_3(b)\) for one of the observed multipliers \(b\). A finite list of words through five insertions and a positive tolerance exclude this class on the line. Besides the scalar five-insertion data for the one chosen probe, it suffices to bound the scalar fourth words at waits \((1,2,1)\) of the entire family by fixed constants, for instance by their smooth values plus 1.

For an exact complete band through energy \(\Lambda\) this applies whenever \(e^{-\tau\Lambda}<D_3(e^{-\tau\lambda})\) for one observed positive energy \(\lambda\). In particular \(\Lambda\ge3\lambda\) suffices, since \(D_p(b)>b^p\). To see the strict inequality write \(u=(p-1)t\). Strict increase of \(\log(\cosh u)/u\) gives \(\cosh((p-1)t)^p<\cosh(pt)^{p-1}\). For a scalar band the assumption may also hold with a sufficiently strong separate bound on the unobserved spectrum.

**Proof.** For any bounded eigenfunction \(Pg=bg\), put \(H=|g|^p\). Reversibility gives
\[
                       \langle H,PH\rangle
                                  \ge D_p(b)\|H\|_2^2 .         \tag{11}
\]
Here is a derivation that improves on the elementary \(b^p\) estimate. Give the stationary one-step pairs \((x,y)\) new probability weights proportional to \(u^{2p}+v^{2p}\), where \(u=|g(x)|,\ v=|g(y)|\). Pairs with both zero have no weight. Set
\[
      z=\frac{2u^p v^p}{u^{2p}+v^{2p}},\qquad
      F(z)=z\cosh\left(\frac{p-1}{p}\operatorname{arcosh}(1/z)\right),
               \quad F(0)=0 .
\]
The function \(F\) is increasing by (10) and concave on \([0,1]\). Indeed \(x\mapsto \cosh(c\operatorname{arcosh} x)\) is concave for \(0<c<1,\ x\ge1\), since its derivative at \(x=\cosh s\) is \(c\sinh(cs)/\sinh s\), decreasing by monotonicity of \(s\coth s\). Taking the perspective \(z\mapsto z F_0(1/z)\) of this concave function \(F_0\) preserves concavity. For positive \(u,v\) substitute \(s=|\log(u/v)|\) into the hyperbolic formulas. Including the zero cases by continuity gives
\[
     F(z)=\frac{u^{2p-1}v+uv^{2p-1}}{u^{2p}+v^{2p}}.
\]
Since \(P|g|\ge b|g|\), the new expectation satisfies
\[
          F(\mathbb E z)\ge\mathbb E F(z)\ge b,\qquad
          \mathbb E z=\langle H,PH\rangle/\|H\|_2^2 .
\]
Inverting \(F\) proves (11).

For each observed probe the fourth-word bound gives uniform \(L^4\) control. In fact \(b_j^2 g_j^2\le P(g_j^2)\) by Jensen, and \(b_j^2\|P(g_j^2)\|_2^2\) is its fourth word at \((1,2,1)\). For the chosen \(g\), spectral decomposition and (11) now give
\[
       (D_p(b)-\theta)\|g\|_{2p}^{2p}
         \le (1-\theta)
                 \left(\|g\|_p^{2p}
                         +\sum_j\|g_j\|_4^2\|g\|_{4p/3}^{2p}\right).
                                                                  \tag{12}
\]
Take \(p=3\) to get uniform \(L^6\) control. Then choose \(3<p<9/2\) close enough to 3 that \(D_p(b)>\theta\). The right side remains bounded using the \(L^6\) bound for \(g\) and the \(L^4\) bounds for the \(g_j\). This proves a common \(L^{6+\varepsilon}\) bound for some \(\varepsilon>0\).

The gap required for the tightness part of F5b is automatic, with \(\kappa=1-\max(\theta,\max_j b_j)>0\). In its subsequence argument, extract the values of the chosen probe on every surviving positive-mass bin using the uniform moment bound. The limiting probe belongs to \(L^{6+\varepsilon}\) by Fatou's lemma. Words converge by first clipping the chosen probe at a common height and then removing that clipping. Indeed, for \(k\le5\), Hölder and stationarity bound the contribution of paths with some \(|g(X_i)|>T\) by
\[
      \|g\|_{6+\varepsilon}^k
      \left(k\|g\|_{6+\varepsilon}^{6+\varepsilon}
                         T^{-(6+\varepsilon)}\right)^{1-k/(6+\varepsilon)}.
\]
This vanishes uniformly. For clipped values one can extract a further subsequence at all bins for integer clipping heights. Zero-mass sites then have no effect on the limiting words. Normalization passes similarly. The two-factor words give the eigenfunction property in the limit. The \(L^{6+\varepsilon}\) version of F5 contradicts the limit. \(\square\)

## 8. Scope and failed shortcuts

For every fixed positive step, [F5d](five_lower_escape.md) gives the complementary negative result. Exact complete **scalar** cutoff, common geometry on the line, a common gap, a probability floor and uniform absolute moments of every order below five can all hold while the five-insertion data converge to those of a smooth source excluded by F5. Thus neither F5b nor F5c can discard its additional hypothesis solely by extracting uniform fourth moments.

1. Finiteness of the spectral support at each individual site does not imply a useful bound on the union over \(B_R\). The no-seed case bounds that union at order four. In particular it excludes polynomial growth in the total number of low positive eigenvalues locally visible in balls satisfying (2). It permits finite supports that grow much faster with radius.
2. Any attempt to rule out all fixed numbers \(r\) of polynomial channels using only the four-factor data contradicts [CF](../dimensions_20261227/curvature_four.md). That line construction has an upper spectral gap and a uniform probability floor on its nonzero jumps. Equation (4) gives \(q_r(B_R)=O(R)\) for some fixed \(r\). Its high block is generated by the finitely many residual pair products. None of these facts forces a small union of the individual row supports.
3. The fifth moment supplies (7), not the stronger identity \(P M_g U=U K M_f\). The [arbitrary-step bounded-degree construction](../dimensions_20261227/curvature_five_anytime.md) satisfies the former and, for a cyclic square, fails the latter. The proof here uses only the compression. An argument invoking the latter would instead import a sixth-observation hypothesis.
4. For a ball in dimension \(n\ge2\), the number of sites in a shell of fixed width is generally only bounded by \(O(R^{n-1})\), not a constant. Applying FW to a fixed list cannot handle an increasing number of boundary directions without extra uniform estimates. No higher-dimensional impossibility follows from F5.
