# Hidden metric units and the calibration of a single transfer response

Section 1 audits [variational.md](variational.md). The subsequent results concern separate marginal laws of the **unmodified** binary transfer response with both its common gain and its discount labels unknown. Complex-frequency invariants below are obtained from the real marginal data. No complex discounts are observed.

## 1. Audit of the metric variational arguments

I find no substantive gap in (V1)–(V18), relative to the posterior and support variational principles and block-input estimates of [review-multifractal](review-multifractal.md).

**Pressure and mixed coefficients.** The integrated ball moment of order \(t\) corresponds to the stopping-partition sum of order \(1+t\). Changing the denominator from \(\log\rho\) to \(\log(1/\rho)\) gives the minus sign before \(L(t)\Lambda\) in (V4). The uniform \(o(n)\) error in log distances permits the power brackets with exponents \(1\pm\eta\) on deep separations. The remaining prefix classes have compact separated images in the compatible metric.

At each leading \(j\)-plane the first displacement replaces mode \(j-1\) by \(j\). The two passages out and back give squared amplitude \(c_j r^{2j-1}\); the intervening \(k-1\) steps give the power in (V5). In (V6) the centered coefficients of \((-\psi,-\phi,-\xi)\) in the basis \(e H_i\) are the columns
\[
              (-1,0,0),\quad(2,-1/2,0),\quad(1,1/2,-1/2).
\]
The constant width term comes from the leading two-mode determinant \(1-e\). The reparametrization by \(g\) is regular since \(\partial_r \mathbb E_0 U=-2\) at the origin. In (V7) one sets \(x=et\) and \(\mathcal F(x)=\ell L(t)\), so \(Q_j=e^j F_j/\ell\) without factorials. At \(e=0\), variation of \(g\) leaves \(r\) fixed; the denominator variation has derivative \(-f M_i\). On coefficients two through six the three ratios have the two amplitude and argument rescalings in their kernel. Their last three diagonal derivatives are nonzero, and \(f_2 f_3\ne0\) separates the rescalings.

**Independent check.** I recomputed (V8) in the three prime fields with a separate monomial expansion. For input \(X^m\), output exponent \(a\) before inserting \((c\cdot X)^d/d!\), the coefficient was
\[
 {\bf1}_{|m|-|a|+d\ {\rm even}}
       2^{-(m_1+3m_2+5m_3)}\prod_i\binom{m_i}{a_i},\qquad a_i\le m_i .
\]
I expanded the remaining factor by the multinomial theorem and solved the descending triangular equations. Differentiation in \(c_i\) used forward nodes \(0,\ldots,6\) with weights \((-1)^{j+1}\binom6j/j\) for \(j>0\) and \(-\sum_{j=1}^6 1/j\) at zero. They are exact through degree six. The determinant was evaluated by cofactor expansion.

| modulus | \(2520 f_2-3533\) | \(158760 f_3-442129\) | determinant |
|---:|---:|---:|---:|
| 1009 | 0 | 0 | 588 |
| 10007 | 0 | 0 | 5547 |
| 65537 | 0 | 0 | 60071 |

Each diagonal divisor used in the computation was invertible. Any one nonzero determinant suffices over the rationals.

**Unlabelled counts.** The group before tensoring in §5 matters. The real observation acts on the resulting plane as a linear functional and need not have a discrete range. Two frequencies with positive excess give independent asymptotic directions. At a positive frequency exponent, restricting generic codes to a common eventual frequency test preserves a dimension arbitrarily near the optimum on a suitable piece. Its depth-\(n\) induced binary tree has one fewer genuine splits than leaves. At earlier depths the growth exponent loses the factor \(1-\delta\), so enough observed splits remain close to \(n\). At both boundary rays the entropy correction is \(p\log(1/p)\) to leading order. Under comparison coding the probability of a mismatch at distance \(j\) is at most \(jp\), summable against the variations. If the two overlapping open quadrants differ, some nonzero boundary ray of one lies inside the other, contradicting the divergent transverse derivative. Interchange and the two tests of the logarithmic coefficient then remove diagonal scaling. The periodic-width derivatives differ, and \((2,-1)\) for \(P(\phi)\) is independent of the constant-orbit row.

**Arbitrary cost and local errors.** In §6 the root coordinate is strictly monotone for every real tilt. Its analytic continuation can be used beyond freezing even though the measured exponent itself acquires a linear piece. The calibrated pressure pair has a derivative uniformly close to the same nonsingular matrix on a convex neighborhood, sufficient for injectivity by a norm estimate on the line integral. In §7 the chain ultrametric agrees with the deep split hierarchy because each descendant's diameter is strictly below the parent cross distance and the finitely many shallow separations have a positive minimum. For bounded log differences the digit gap is bounded, so the error from the unknown \(E\) increments vanishes uniformly. The rank-two conclusion does not presume individual one-step increments occur.

For (V14) the next complete block boundary consumes fewer than \(l\) digits, leaving room for the test inside the no-split interval. The independent continuation allows the exponential conditional information bound (F10). Fatou gives the expectation of the liminf bounded above by \(C e^{-cK}\), and monotonicity in \(K\) then gives (V15). Only arbitrarily large depths are needed. For two splits of digit gap \(g>2K\), at least \(g-K\) missed starting positions are charged without repetitions across gaps. In (V17) the approximation error for short edges is \(O_T(1)\) on the chain because at fixed cutoff all sufficiently deep increments are assigned exactly. Omitted lengths are bounded in digits by a constant times their sum in the actual log units, apart from a finite initial term. Taking the \(N\)-limsup before increasing the cutoff in (V18) is essential. The terminal unsplit run is controlled by the same missed-start count.

## 2. Unknown gain and unknown discounts

Use the [single-rate setup](single-rate.md): \(Q\) is a positive Hölder binary forecast bounded away from zero and one, \(U_j=X_j-Q\circ\sigma^{j+1}\), and \(R_t=(1-t)\sum_{j\ge0}t^jU_j\). The data now consist of the separate scalar laws
\[
                    {\cal L}(A R_t+B),\qquad A>0,             \tag{C1}
\]
for an unlabelled sequence of distinct discounts in \((0,1)\) tending to one. The common gain \(A\) and offset \(B\) are unknown. A setting-dependent offset can also be removed by centering. The common sign convention is fixed.

**Calibration theorem.** Each of the following is sufficient for (C1) to determine both the gain and every matching discount, among arbitrary positive Hölder competitors:

1. Either the third cumulant of \(R_z\) has a pole at \(e^{2\pi i/3}\), or its fourth cumulant has a pole at \(i\), under the continuation below.
2. The collection of cumulants has poles at infinitely many distinct roots of unity of prime order.
3. The forecast has finite memory.

The first test holds on an open dense set of Hölder forecasts in each fixed Hölder norm, and throughout a neighborhood of each independent binary law using the union of the two tests. The finite-memory assertion has no genericity qualification. Once calibrated, all conclusions of [M](review-transfer.md), [its extensions](marginals.md) and [Theorem S](single-rate.md) apply under their respective input assumptions. In particular every finite-memory law is recovered in full against unrestricted Hölder competitors, without a supplied memory bound. The open dense calibration statement alone does not establish process recovery for every input.

### Why the poles constrain calibration

Put \(v=\mathbb E U^2>0\). The means give \(B\), and the measured variance is \(A^2v(1-t)/(1+t)\) by orthogonality. Thus any other description matching the same laws must use
\[
         t'=M(t)=\frac{t+\beta}{1+\beta t},\qquad
         \beta=\frac{1-c}{1+c},\qquad c=\frac{A^2v}{(A')^2v'}>0 .
                                                               \tag{C2}
\]
Here \(-1<\beta<1\). Equality of the centered moments extends to the open complex unit disk by the continuation through \(1\) in [M §2](review-transfer.md), since \(M\) is a disk automorphism. Consequently it also holds for cumulants.

For \(n\ge2\) let
\[
   C_n(z)=\sum_{\min j_l=0,\ j_l\ge0}
        \operatorname{cum}(U_{j_1},\ldots,U_{j_n})\,z^{j_1+\cdots+j_n}.
\]
For each fixed \(n\) this is analytic on a disk of radius strictly above one. Indeed the joint cumulant is exponentially small in the largest ordered gap: replace the transfer power across that gap by its stationary projection in every mixed submoment, with exponential error by the spectral gap. The modified joint cumulant vanishes by independence across the cut. The remaining count at each fixed maximum index is polynomial. Zero gaps throughout contribute only the single simultaneous tuple. Thus by summing over the common minimum index before anchoring,
\[
          \operatorname{cum}_n(R_z)
                =\frac{(1-z)^n C_n(z)}{1-z^n}.                \tag{C3}
\]
Complex cumulants use multilinearity without conjugation. The only possible poles on the unit circle are nontrivial \(n\)-th roots of unity. A nonzero \(C_n\) there gives a genuine simple pole. Since \(M\) extends conformally across the circle, a pole in one description must have its image a pole of the same cumulant order in the other.

There is only one nonreal \(n\)-th root in the open upper half-plane for each of \(n=3,4\). The real automorphism \(M\) preserves that half-plane on the unit circle, and fixes a point in it only when \(\beta=0\). This proves the first test. If \(\beta=0\), the discounts match. At \(t=0\) the common centered distribution is the law of \(A U\). The positive support is the negative support translated by \(A\), so their two maxima differ by the gain. This uses positivity on every branch and full support. It gives the gain directly.

At independent bias \(p\), \(C_3=p(1-p)(1-2p)\) and \(C_4=p(1-p)(1-6p(1-p))\). These cannot vanish simultaneously. For general normalized forecasts the two tests are locally analytic in the Hölder norm. For instance the periodic pressure computation in §4 below gives each coefficient by finitely many derivatives of a simple eigenvalue of a product of transfer operators, analytic also in \(Q\). Along the line segment from any forecast to an independent nonfair bias the third test is real analytic and nonzero at the latter end. Its zeros cannot contain an interval. This proves the generic assertion.

## 3. Infinitely many prime orders

Suppose \(M\) carries a primitive \(p\)-th root \(\zeta\) to a root of unity \(\eta\) for arbitrarily large primes \(p\). A single such match with \(p>2\) gives
\[
                         \beta=(\eta-\zeta)/(1-\eta\zeta)
\]
in a fixed cyclotomic field \(\mathbb Q(\zeta_N)\); the denominator cannot vanish since the defining equation would also give \(\eta=\zeta\). Enlarge \(N\) to be even. For any subsequent \(p> N\), the new \(\eta\) belongs to \(\mathbb Q(\zeta_{Np})\). Its order divides \(Np\). Indeed adjoining a root whose order does not divide the even integer \(Np\) produces the field with index \(\operatorname{lcm}(Np,\operatorname{ord}\eta)\) and strictly larger Euler totient. Hence \(\eta=\gamma\zeta^k\) for an \(N\)-th root \(\gamma\) and \(0\le k<p\).

Now \(Z^p-1\) divided by \(Z-1\) is the minimal polynomial of \(\zeta\) over \(\mathbb Q(\zeta_N)\), by the same degree formula. Reducing
\[
                        Z+\beta-\gamma Z^k-\gamma\beta Z^{k+1}
\]
modulo \(Z^p-1\) gives at most four nonzero coefficients. For \(p>4\) it can vanish at \(\zeta\) only if it is the zero polynomial. If \(\beta\ne0\), matching the two consecutive exponent pairs forces \(k=0\), \(\beta=\gamma\), \(\gamma\beta=1\), impossible for \(|\beta|<1\). This proves the second test, even though the pole's cumulant order might greatly exceed its prime order on the circle.

## 4. Why every finite-memory forecast supplies those poles

For a primitive \(p\)-th root \(\zeta\), put \(L_b h=L(e^{bU}h)\), where \(L\) is the normalized transfer operator of the binary law. Let \(\lambda(u)\) be the simple eigenvalue through 1 of
\[
                   L_{u\zeta^{p-1}}\cdots L_{u\zeta}L_u.
\]
On the Hölder space, for every fixed \(p\), this eigenvalue exists analytically near zero by the gap for \(L^p\). Then
\[
    \left.\partial_u^n\right|_{0}\frac1p\log\lambda(u)
          =\begin{cases}
              C_n(\zeta),&p\mid n,\\
              0,&p\nmid n .
           \end{cases}                                         \tag{C4}
\]
For \(n=1\) use the centered mean. Indeed the product iterated \(m\) times and paired with the stationary law on input \(1\) gives the generating function of
\(\sum_{j<mp}\zeta^j U_j\). Its log divided by \(mp\) converges analytically near zero to the stated eigenvalue logarithm divided by \(p\). In each cumulant, group tuples by subtracting their minimum. For an anchored tuple of diameter \(d\), average \(\zeta^{nk}\) over \(0\le k<mp-d\), dividing by \(mp\). This tends to the indicator \(p\mid n\). The summable absolute cumulants from (C3) allow dominated convergence. This proves (C4), including the analytic dependence used in §2.

Now let \(Q\) depend only on finitely many symbols. Each \(L_b\) preserves the finite-dimensional space of functions of this many initial symbols. On this space its entries are constants times exponentials \(e^{b u_j}\), where \(u_j\) range over the finite set of innovation values (finite sums are also allowed). The untwisted matrix is primitive; the same simple eigenvalue germ computes (C4) there. Let \(K=\mathbb Q(u_1,\ldots,u_m)\) be the field generated by the finitely many values.

For every sufficiently large prime \(p\), the only linear relation among \(1,\zeta,\ldots,\zeta^{p-1}\) over \(K\) is a multiple of their sum. To verify this even with transcendental innovation values, the algebraic part \(K_0=K\cap\overline{\mathbb Q}\) is a number field. In fact for a transcendence basis \(T\) and any finite algebraic subfield \(E\subset K\), one has \([E:\mathbb Q]=[E(T):\mathbb Q(T)]\le[K:\mathbb Q(T)]<\infty\). A finite subfield of maximal degree therefore contains the entire algebraic part. Coefficients of any monic factor of the prime cyclotomic polynomial over \(K\) lie in \(K_0\cap\mathbb Q(\zeta)\), since they are symmetric expressions in some of its roots. A number field has only finitely many subfields by taking a finite normal closure. Distinct prime cyclotomic fields have trivial intersection by the degree of their compositum. Thus the intersection is rational for all sufficiently large \(p\), and ordinary cyclotomic irreducibility gives the claim.

Consider such a prime. If no cumulant has a pole at \(\zeta\), (C3)–(C4) would imply \(\lambda(u)\equiv1\) near zero. Write
\[
    D(b_0,\ldots,b_{p-1})
           =\det\big(I-L_{b_{p-1}}\cdots L_{b_0}\big).
\]
This is a finite sum of exponentials \(\sum_d c_d e^{\sum_j d_j b_j}\) with vectors \(d\in K^p\). Its restriction to \(b_j=u\zeta^j\) vanishes identically near zero. Distinct complex exponentials in one variable are linearly independent by the Vandermonde derivative test. Hence the coefficients sum to zero within each class of coincident exponents \(\sum_jd_j\zeta^j\). By the field argument, two exponent vectors are in the same class precisely when they differ by a constant vector. Thus the determinant vanishes on the entire hyperplane
\[
                             \sum_j b_j=0.
\]
In particular use \(b=(u,-u,0,\ldots,0)\) with real \(u\). The product must still have eigenvalue one, necessarily its simple continuation near zero. This is impossible. The second derivative of its eigenvalue logarithm at zero equals the limiting variance per block of \(\sum_{k<m}(U_{pk}-U_{pk+1})\), namely \(2v>0\) by orthogonality. Consequently every sufficiently large prime supplies a pole, at some cumulant order divisible by that prime. This proves the finite-memory assertion without any arithmetic restrictions on the transition probabilities.

The proof uses finiteness of the exponential sum in the determinant. Approximating a general Hölder forecast by locally constant ones does not by itself preserve the nonvanishing of poles whose orders vary with the approximation.

## 5. A different affine calibration at every setting

For the finite-memory class the complete source can be recovered from even **less** data. Now suppose only the shape of each marginal is supplied, meaning its distribution up to a separate positive affine change. The discount labels are absent.

**Theorem.** Among stationary positive finite-memory binary laws, with no given bound on the memory, separate marginal shapes at any sequence of distinct discounts tending to 1 identify the entire stationary law. The matching of discounts is forced for all sufficiently late settings. If the recorded affine representatives themselves are available, their gains and offsets are then recovered there as well. The comparison in this section requires both laws to have finite memory. In contrast, the common-gain finite-memory source result of §4 permits an unrestricted Hölder competitor.

### Rational moments and an analytic arc

Standardize each marginal to mean zero and variance one. For each \(n\ge3\) use the rational shape function
\[
             H_n(z)=\frac{\operatorname{cum}_n(R_z)^2}
                                {\operatorname{Var}(R_z)^n}.    \tag{C5}
\]
Here \(\operatorname{Var}(R_z)=v(1-z)/(1+z)\) denotes the bilinear second cumulant. Squaring permits a single-valued rational function also at odd orders. The full measured laws still retain the signs of odd cumulants.

Rationality follows by grouping equal indices in each moment before taking cumulants. For the finite matrix \(L\) the positive gaps of exponent \(d\) contribute \(z^d L(I-z^d L)^{-1}\), and the first index contributes \(1/(1-z^n)\), as in [M §2](review-transfer.md). Thus the union of the poles of all \(H_n\) has no finite accumulation point away from the unit circle. Indeed the additional denominators require \(z^d\lambda=1\) for a nonzero eigenvalue \(\lambda\) from a fixed finite list. As \(d\to\infty\) their moduli tend to one. On the circle the only possible poles are roots of unity by (C3). At **every primitive root of every sufficiently large prime order**, some \(H_n\) has a genuine pole by §4, since the variance is nonzero and finite there. Each \(H_n\) is analytic at 1 and vanishes there, by (C3) and the variance formula.

Consider two sources with identical data, using tildes for the second source. Choose any nonconstant \(H_n\), which exists by the poles. The corresponding \(\widetilde H_n\) must be nonconstant since the values agree along an accumulating sequence. Each is strictly monotone in a sufficiently short real interval to the left of 1, by its finite nonzero leading Taylor term. Thus on such intervals the matching is governed by a single germ \(z'=f(z)\) through 1. The equality
\[
                        H_n(z)=\widetilde H_n(f(z))
\]
is algebraic. More explicitly, if the two orders of vanishing are \(a,b\), there are analytic local changes of variables with nonzero derivatives reducing the two functions to \(a\)-th and \(b\)-th powers, respectively, with positive real arguments on the chosen side. This yields
\[
            1-f(z)=c(1-z)^\gamma(1+o(1)),\qquad
                      \gamma=a/b,\quad c>0,                    \tag{C6}
\]
on the branch continued from the left. In particular the germ is analytic in \((1-z)^{1/b}\) and can be used on a punctured sector containing the two neighboring arcs of the unit circle as well as the real interval from the left. It has no critical point there after shrinking the sector. The inverse germ has the reciprocal exponent. Equality on the given sequence and analytic uniqueness in this fractional-power coordinate give
\[
                     H_l(z)=\widetilde H_l(f(z))
                         \qquad(l\ge3)                          \tag{C7}
\]
as meromorphic identities throughout that sector. Each identity first holds near 1 for its own order. Rationality extends it throughout the common sector of \(f\).

### The arc must be a power

At each primitive large-prime root on either neighboring arc, (C7) makes its image under \(f\) a pole of a shape function of the competitor. Primitive roots of large prime orders are dense on these arcs, and \(f\) is locally nonconstant. Thus the image of **every** point of the arcs is an accumulation point of poles of the competing family, and lies on the unit circle. In particular the image of each such primitive root is itself a root of unity.

The algebraic relation supplies a uniform restriction on its order. Take the finitely generated field \(K\) containing all coefficients of the single cleared polynomial relation in \(z,f(z)\) obtained from \(H_n,\widetilde H_n\), and a transcendence basis \(T\) with \(D=[K:\mathbb Q(T)]\). For all sufficiently large primes \(p\), let \(\zeta_p=\exp(2\pi i/p)\) and let \(N_p\) be the order of \(f(\zeta_p)\). If the polynomial's degree in the second variable is \(d\), then
\[
     \varphi(\operatorname{lcm}(p,N_p))
         \le [K(\zeta_p,f(\zeta_p)):\mathbb Q(T)]
         \le Dd(p-1).
\]
The first step uses the invariance of cyclotomic degrees under purely transcendental extension. Only finitely many \(\zeta_p\) could make every coefficient of the polynomial vanish. For \(p>Dd\) the inequality excludes \(p^2\mid N_p\); the part of \(N_p\) prime to \(p\) has totient at most \(Dd\). There are only finitely many such integers, since both their prime factors and the powers of each are bounded by the totient bound. Consequently \(N_p\mid M p\) for one fixed integer \(M\).

If \(\gamma>1\) in (C6), then \(f(\zeta_p)\ne1\) is at distance \(o(1/p)\) from 1, impossible for these orders. If \(\gamma<1\), apply the same argument to the inverse germ, using §4 on the other source. Hence \(\gamma=1\), so the elementary local changes of variables above give an ordinary analytic germ at 1 with positive derivative. Now
\[
                    f(\zeta_p)=\exp(2\pi i m_p/(Mp))
\]
with integers \(m_p\) bounded by (C6), taking the short argument around 1. Passing to a constant subsequence and using analytic uniqueness proves
\[
                              f(z)=z^\lambda
                 \quad\text{near }1,\qquad \lambda\in\mathbb Q_{>0}.
                                                               \tag{C8}
\]
The branch is the one real and positive to the left of 1. This proof uses the full pole family to restrict the change of parameter, and a single rational moment to bound the field degrees.

### Recovering the exponent and the symbols

Return to the actual standardized laws. Their odd cumulants as well as their even ones agree under (C8) along the observed sequence. Each standardized cumulant is analytic in \(\sqrt{1-t}\) near one by (C3), using the positive variance square root on the real interval. Equality therefore continues first near one and then on \(0<t<1\). At each fixed real setting the laws are bounded and determined by their moments. Sending \(t\) to zero gives the common standardized innovation law. The two sign supports differ by translation \(1/\sqrt v\); hence the two values of \(v\) agree and the actual innovation marginals coincide. Their common law determines the forecast distribution by \(Q_1={\bf1}_{U>0}-U\), and therefore determines
\[
          h=\mathbb E[-Q\log Q-(1-Q)\log(1-Q)]>0 .
\]

For all sufficiently small \(t>0\) the standardized marginal law of the first source is exact dimensional of dimension \(h/|\log t|\). Indeed the finite innovation alphabet has a positive minimum separation. At the first differing innovation, the contribution of the remaining discounted tail is at most \(2t/(1-t)\) in units of that term, so the series gives a bi-Lipschitz map in first-disagreement distance \(t^j\). The innovation sequence has the same entropy rate as the signs: it determines them by its signs and is itself a finite-block function of them. Apply the entropy theorem to its cylinders. The normalization of the scalar does not change dimension at this fixed setting. The competing law at \(t^\lambda\) has dimension \(h/(\lambda|\log t|)\). Equality forces \(\lambda=1\).

Thus the actual discount labels agree eventually. Equal standardized laws and equal \(v\) give the same calibrated laws at small positive \(t\). In fact one such sufficiently small discount suffices now: the common finite innovation alphabet and the separation just proved invert the scalar to the entire innovation sequence, whose signs give the stationary binary law. At any matched setting the offset is the recorded mean and the gain is determined by dividing the recorded standard deviation by \(\sqrt{v(1-t)/(1+t)}\). The proof does not rule out a self-intersection of the standardized shape curve far from the accumulation point, and does not require choosing labels there.

There is no need to specify which observations are the late ones when comparing these families. By (C3) the standardized cumulants of order above two tend to zero and the standardized variances are one. Convergence of the moments gives the standard normal limit, which cannot be approached by standardized observations with discounts bounded away from one, since these have uniformly bounded support in each fixed model. Thus any matching of the observed sets sends settings tending to one to settings tending to one.

## 6. Per-setting calibration for a residual class of infinite-memory laws

There is a second setting in which individual affine calibrations require no numerical labels. It uses the same analytic arcs, but does not require rationality of the shape functions or finite transition matrices.

Fix a Hölder norm, and consider the open set of forecasts taking values strictly between zero and one. There is a dense countable intersection \(\mathcal R\) of open subsets, such that **among laws in \(\mathcal R\)** the unlabelled marginal shapes determine the discounts near one, the discarded gains and offsets there if the original representatives are kept, and the unmodified calibrated marginal laws for every \(0<t<1\). In particular the binary process is recovered whenever the additional hypotheses of the [single-rate process inverse](single-rate.md) hold for one of the compared laws. The residual statement is one of calibration and does not assert those additional hypotheses to be generic.

Use the condition
\[
                C_p(\zeta)\ne0\quad\text{for every odd prime }p
                 \text{ and every primitive }p\text{-th root }\zeta.
                                                               \tag{C9}
\]
Each individual condition is open and dense by (C4) and analytic perturbation along segments to independent binary laws. At independent bias \(u\) the \(p\)-th cumulant is the coefficient times \(p!\) in \(\log(1+u(e^x-1))\); as a polynomial in the bias it equals \(u+O(u^2)\) near zero, hence is not identically zero. Baire gives the asserted residual set. This choice does exclude reflection-symmetric laws. An even-order variant below includes them.

Given two laws satisfying (C9), the arc construction (C6) uses only an analytic nonconstant shape function near one, for instance \(H_3\). The identities (C7) hold on their common germ at 1 and on the part with \(|z|<1,\ |f(z)|<1\) connected to the real interval from the left. We verify carefully how to compare poles here, because the continuation disks from (C3) may shrink with the order.

First, **the exponent \(\gamma\) in (C6) equals one**. Each standardized cumulant of order \(l>2\) has square vanishing at 1 to order at least \(l-2\), with equality when \(C_l(1)\ne0\). In each law \(C_l(1)\ne0\) for arbitrarily large \(l\). Indeed these are the derivatives at zero of \(P_{\rm top}(\psi+sU)\), by the same anchored calculation with period one. If all sufficiently high derivatives vanished the pressure would be a polynomial on the real line by real analyticity. Its growth is at most linear by boundedness of \(U\), contradicting its second derivative \(v>0\) at zero. Comparing the orders of vanishing in (C7) along the first law's subsequence gives \(\gamma\le1\), and reversing the laws gives \(\gamma\ge1\). Thus \(f\) is analytic at 1 with \(f'(1)>0\).

In a sufficiently small neighborhood of 1 the two boundaries \(|z|=1\) and \(|f(z)|=1\) are real analytic graphs of the real coordinate over the imaginary coordinate, by the implicit function theorem. Their disk interiors are on the left, and their common interior locally connects to the real interval. If \(|f(z)|<1\) at any point of the first arc, the same holds in a small open subarc. It contains a primitive prime-order root \(\zeta\). Approach \(\zeta\) from the common interior in (C7) for \(l=p\). The left side has a pole by (C9), the right side is analytic at that point since \(|f(\zeta)|<1\). This is impossible. Interchanging the laws rules out the other strict ordering of the two boundary graphs. Therefore the arcs coincide and the germ maps unit-circle points to unit-circle points. This argument needs no common meromorphic collar for all orders.

Now for each sufficiently large prime \(p\), (C3), (C7) and (C9) imply \(f(\zeta_p)^p=1\). In fact both \(p\)-th shape functions have meromorphic continuation across their circles at this fixed order, and the pole on the first side must match a pole on the second. The short arguments give \(f(\zeta_p)=\exp(2\pi i m_p/p)\) with bounded positive integers \(m_p\). Analytic uniqueness as in (C8) gives \(f(z)=z^m\) with integer \(m>0\). The inverse germ also has a positive integer exponent. Hence \(m=1\). Equality of actual standardized marginal laws now continues to the entire real interval as in §5. At zero the sign support comparison gives \(v\) and thus fixes the original scales.

**Even-order variant.** Replace (C9) by requiring for each sufficiently large odd prime \(p\) that \(C_{2p}(\zeta)\ne0\) at every primitive **\(2p\)-th** root \(\zeta\). Use the union of these orders in the arc argument and use \(\exp(2\pi i/(2p))\) for the final integer-exponent test, whose denominator is exactly the cumulant order. The roots are again dense on each neighboring arc. These conditions are residual also in the closed symmetry class \(Q(-z)=1-Q(z)\) inside the open forecast space, by interpolating to the fair law. At fairness the higher even cumulants are all nonzero: the derivative of the log generating function is \(\tfrac12\tanh(x/2)\), whose odd Taylor coefficients alternate and never vanish by the equation \(u'=1-u^2,\ u(0)=0\) for \(u=\tanh x\). This version thus gives a common per-setting calibration theorem for generic symmetric sources and unrestricted-space generic sources satisfying the even test.

## 7. One-sided order tests and a real obstruction to power relabelling

There is a useful asymmetric version of §6. Suppose in **both** models the poles, over all cumulant orders, are dense on some neighboring arc of the unit circle starting at 1. Only **one** model needs the stronger property
\[
         C_n(\exp(2\pi i/n))\ne0
                        \quad\text{for arbitrarily large }n.    \tag{C10}
\]
All the calibration conclusions of §6 still hold. In fact the common interior argument uses only density of the poles on both sides to identify the arcs. The model satisfying (C10) then gives \(f(z)=z^m\) for a positive integer \(m\), with no corresponding exact-order assertion needed on the second side. The following elementary argument forces \(m=1\). It also gives an alternative last step for §5 without estimating dimensions.

**Lemma.** If the positive Hölder binary sources have matching standardized laws at \(t\) and \(t^\lambda\) on the real interval \(0<t<1\) for any \(\lambda>0\), then \(\lambda=1\).

As before, the limit at zero recovers a common \(v\) and the actual innovation and forecast marginals. Exchange the descriptions so that \(\lambda>1\) if the exponent is nontrivial. Equality after standardization means equality of laws of \(Z_t=\sqrt{1-t^2}\sum_{j\ge0}t^j U_j\) and its counterpart at \(t^\lambda\). For small \(t\), \({\bf1}_{Z_t>0}=X_0\). Apply the same scalar test to both laws:
\[
 E_b(t)=\mathbb E\exp\{b({\bf1}_{Z_t>0}-Z_t)\},\qquad b>0 .
\]
Expanding about \(t=0\) and using \(\mathbb E[U_0\mid\sigma z]=0\) gives
\[
 E_b(t)=\mathbb E e^{bQ_1}
    -bt\,\mathbb E(e^{bQ_1}U_1)
    +t^2\,\mathbb E[e^{bQ_1}(-bU_2+b^2 U_1^2/2)]
    +O_b(t^3).
\]
The apparent \(t^2 U_0/2\) term from normalization integrates to zero. Since \(|U_1|\ge\eta\), for \(b>4/\eta^2\) the coefficient of \(t^2\) is strictly larger than \(b\mathbb E e^{bQ_1}\), which bounds in absolute value the competitor's coefficient of order one. If \(1<\lambda<2\), first compare orders 1 and \(\lambda\): both first coefficients must vanish, leaving a nonzero second coefficient against \(o(t^2)\). At \(\lambda=2\) the strict inequality contradicts equality. At \(\lambda>2\) the second coefficient cannot be matched at all. This proves the lemma.

The same reasoning works if the competing setting is only asymptotic to \(c\,t^\lambda\), \(c>0\), at the zero end, by choosing \(b\) larger than \(2(1+c)/\eta^2\) when \(\lambda=2\). The argument uses a fixed test at a time and no growth estimates uniform in \(b\).
