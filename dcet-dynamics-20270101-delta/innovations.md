# One unlabelled scalar distribution at each setting determines the process

The [single-rate inverse](marginals.md) leaves open recovery from separate distributions of one transfer eigenfunction when the forecast has a general absolutely continuous law. Here **a fixed mixed readout solves the distributional inverse for every positive Hölder binary law**. It uses the same innovation at several rates, without time-series data, sample pairing across settings, horizontal ranks or numerical discount labels. A finite number of rates suffices for each source, with a bound uniform on regularity classes. There is also one universal readout independent of the class.

The main mechanisms are distinct. The geometry of the moving joint supports retains which values came from the same history. A prescribed modulation of the scalar readout recovers those joint supports and laws from *unpaired scalar marginals*. The modulation is a design choice. None of these results settles the general single-rate marginal problem.

A complementary result in §7 uses a single **unmodified** rate. There the data are temporal order comparisons, allowing an arbitrary increasing recalibration. At sufficiently large discount even the discount itself is recovered from those comparisons.

## 1. Setup and statement

Use a stationary binary law \(\nu\) on \(\Sigma=\{-,+\}^{\mathbb N}\), newest symbol first. Suppose its continuous conditional chance \(Q(z)\) of prepending a plus obeys
\[
     \eta\le Q\le1-\eta,\qquad \operatorname{var}_n Q\le C\rho^n,
                         \qquad 0<\rho<1,\quad \eta>0 .
\]
The law has full support and is Gibbs for the normalized log probabilities. Write
\[
 U(sz)={\bf1}_{s=+}-Q(z),\quad U_j=U\circ\sigma^j,\qquad
 R_t=(1-t)\sum_{j\ge0}t^j U_j .
\]
Thus \(R_t\) is the [constant-contrast transfer eigenfunction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/regularity2.md). Let \(\beta_0=1,\ \beta_i=1+1/i\) for \(i\ge1\), \(c_0=1,\ c_i=2^{-i}\), \(\alpha_0=0,\ \alpha_i=\pi^i\) for \(i\ge1\). Only linear independence of \(1,\alpha_1,\ldots\) over the rationals, positivity and divergence of the increasing \(\alpha_i\) matter in the modulation. Put
\[
       Y_t^{(m)}
          =\sum_{i=0}^{m} c_i(1-t)^{\alpha_i} R_{t^{\beta_i}},
          \qquad 0<t<1,\qquad m\in\mathbb N\cup\{\infty\}.        \tag{I1}
\]
The infinite readout is uniformly convergent. The choice of \(\pi\) serves solely to make integer combinations of the exponents distinct.

**Theorem I.** The set of separate scalar laws of \(Y_t^{(\infty)}\) on any sequence of distinct discounts tending to 1 determines the stationary law, and the discount attached to every law in the set. The same statement holds for \(Y_t^{(m)}\) for all sufficiently large finite \(m\) depending only on \((\eta,C,\rho)\) of the source. The competitor need not satisfy the same bounds. The readout formula is given. Even an unknown common positive gain and offset are recoverable, as shown in §5. A common reversal of orientation corresponds to interchanging the symbols.

**Joint version.** Instead of (I1), one may give the joint law of the first \(m+1\) values \(R_{t^{\beta_i}}\) separately at each unknown setting \(t\). The same conclusions hold. For large enough finite \(m\) even the joint law of the derivatives \((R_t,\partial_t R_t,\ldots,\partial_t^m R_t)\) suffices. Derivative orders in this variant are taken in the specified discount coordinate. Section 4 proves the finite-order step geometrically.

## 2. Analytic moments and the calibration problem

Put \(u=1-t\). Each fixed mixed moment of the rates in (I1) is real analytic through \(u=0\). To see this, expand a product of \(n\) normalized discounted sums and group the \(n\) assigned times by equalities and strict order. For a fixed ordered grouping into \(l\) nonempty blocks, summation over the earliest time gives \(1/(1-t^{B})\) where \(B\) is the sum of all \(n\) exponents \(\beta\), counted with multiplicity. Each positive gap contributes the operator
\[
            t^d L(I-t^d L)^{-1},
\]
where \(d\) is the sum of the exponents on later blocks and \(L\) is the normalized transfer operator. The operator is applied to the product accumulated so far before multiplying by the next power of \(U\), as in [M §2](review-transfer.md). Its constant eigenspace gives at most a simple pole, and the complementary spectral gap makes the rest analytic near 1. Thus there are at most \(l\le n\) poles counted with multiplicity, canceled by the \(n\) normalization factors. All moments are also analytic on \(0<t<1\) by convergence. With the single base rate they extend throughout \(-1<t<1\) as well.

Orthogonality of the innovations gives
\[
 v=\mathbb E U^2=\mathbb E[Q(1-Q)]>0,\qquad
 \operatorname{Var}Y_t^{(m)}=v V(u),
\]
where the function \(V\) is the same for every process using this readout:
\[
 V(u)=\sum_{i,j=0}^m c_ic_j u^{\alpha_i+\alpha_j}
   \frac{(1-t^{\beta_i})(1-t^{\beta_j})}
        {1-t^{\beta_i+\beta_j}} .
\]
It increases strictly with \(u\). Indeed \((1-x)(1-y)/(1-xy)\) decreases strictly in either \(x\) or \(y\) in \((0,1)\), and the coefficients are positive. Also \(V(u)=u/2+o(u)\). Only the base term \(V_0(u)=u/(2-u)\) has integer powers at the origin.

### Recovering the scale \(v\)

Suppose the data agree for two processes with unknown discounts \(t,t'\) and constants \(v,v'\). Their equal variances give \(V(u')=c V(u)\), \(c=v/v'\), on matched settings, so \(u'/u\to c\). Exchange the models to have \(c\le1\).

We give the details justifying extraction of the integer powers under this unknown change of variable. At any prescribed finite order \(N\), discard all terms in (I1) with \(\alpha_i>N+2\). Their sum is \(O(u^{N+2})\), and their contribution to \(V(u)/u\) is \(O(u^{N+2})\), since the \(\beta_i\) are bounded above and away from zero. Write \(h=u'/u\). After truncation the equation
\[
                       V(uh)/u=c V(u)/u
\]
is analytic in the independent variables \(u,x_i=u^{\alpha_i}\) and \(h\) near \(0,0,c\). Indeed each term in the displayed kernel after division by its small argument is analytic, and \(h^{\alpha_i}\) is analytic near \(c>0\). At the origin the equation is \(h/2=c/2\). The implicit function theorem gives an analytic solution \(h=H(u,x)\). The true \(h\) differs from this by \(O(u^{N+2})\) by the uniform nonzero derivative near \(c\). Thus powers through order \(N\) in any fixed matched moment are obtained by ordinary Taylor expansion in the finite list of variables followed by substitution \(x_i=u^{\alpha_i}\). The omitted higher-variable orders cannot affect them. This argument applies separately for every \(N\).

The possible exponents are \(k+\sum_i l_i\alpha_i\) with nonnegative integer coefficients of finite support. They are distinct and locally finite. Equality on a sequence \(u\downarrow0\) forces equality of each coefficient, by dividing by the first differing power. The integer-power part is obtained simply by setting all \(x_i=0\). On this part only the base readout survives, and the matching parameter satisfies
\[
 V_0(u'_0)=c V_0(u),\qquad
 t'_0=\frac{t+\delta}{1+\delta t},\qquad
                  \delta=\frac{1-c}{1+c}.
\]
Hence every moment of \(R_t\) in the first law agrees with that of \(R'_{t'_0}\) near one, by ordinary analyticity of these base moments. Continue this equality to \(t=-\delta\). The distribution of \(R_{-\delta}\) then equals that of \(U'\) by bounded moment determinacy.

As in [the negative-discount argument](marginals.md), changing just the first sign gives pairs of support values of \(R_{-\delta}\) at distance \(1+\delta\). The common support lies in \((-1,0)\cup(0,1)\), so each pair straddles zero. The positive support is therefore the negative support translated by \(1+\delta\), while for \(U'\) it is the negative support translated by 1. These nonempty compact sets force \(\delta=0\). Consequently \(v=v'\), and strict monotonicity of \(V\) matches every true discount. For the joint versions the base marginal is already present, so the same final argument applies without the generalized-power calculation.

## 3. Separating every mixed moment

At common \(t\), expand the \(n\)-th scalar moment:
\[
  \mathbb E(Y_t^{(m)})^n
   =\sum_{|\ell|=n}
       \binom n\ell c^\ell u^{\sum_i\ell_i\alpha_i}
       \mathbb E\prod_i R_{t^{\beta_i}}^{\ell_i}.                 \tag{I2}
\]
At a fixed order in \(u\) this requires only finitely many mixed moments. The general argument of §2 applies with no reparameterization. For fixed \(n\) the exponents modulo integers determine \((\ell_i)_{i>0}\) and hence also \(\ell_0\). Thus each coefficient of each analytic mixed moment is separately determined. Analytic continuation on \(0<t<1\) and polynomial approximation on compact boxes identify the full joint law of all the displayed rates at **each** such \(t\). In the countable case use equality of all finite marginals.

For the derivative version one uses directly the supplied joint moments. Their continuations can have poles at one, which cause no difficulty. In the ordered-group calculation first put an independent parameter \(t_j\) on each of the \(n\) factors. The earliest-time denominator and constant-eigenspace gap denominators become \(1-\prod_{j\in J}t_j\) for nonempty index sets \(J\), and the complementary operators are analytic near the all-ones point. Differentiate in the independent parameters and then restrict to the diagonal \(t_j=t\). The resulting meromorphic germs agree if their values agree on the given sequence, by removing finite-order poles. This proves equality of all joint derivative laws throughout the open interval.

If \(m=\infty\), take just one \(t\in(0,1)\) after (I2). Two matching response vectors determine identical analytic functions \(s\mapsto R_s(z)\) by the accumulating points \(t^{1+1/i}\to t\). The coefficients of \(R_s/(1-s)\) at zero are the innovations. Their signs are precisely the successive symbols. Within each model the vector map is a continuous injection from a compact space, so it has a continuous inverse on its image. Full support makes these compact images the supports of the laws. They agree across the models, and the two inverses agree pointwise by the sign test. Equality of the stationary laws follows.

## 4. A finite observation theorem by connected components

The finite case requires a different argument. At a given setting finitely many matched numbers need not determine the entire analytic response across different models. They do determine it by following the moving supports over an interval.

Choose a nondegenerate compact interval \(I\subset(\rho,1)\). Suppose histories \(x,y\) first differ at place \(n\), with the plus symbol on the \(x\) side. The normalized difference
\[
        F_{x,y}(s)=\frac{R_s(x)-R_s(y)}{(1-s)s^n}
            =\sum_{j=-n}^{\infty} a_j s^j,\qquad
        a_j=U_{n+j}(x)-U_{n+j}(y)
\]
has constant coefficient at least \(2\eta\), nonnegative-order coefficients bounded by 2 in modulus, and \(|a_{-l}|\le C\rho^{l-1}\) for \(1\le l\le n\). Take missing negative coefficients to be zero. The family has compact closure for locally uniform convergence on \(\rho<|s|<1\) by diagonal coefficient selection. No limit is identically zero by the constant coefficient. Consequently the number of zeros on \(I\), **counting multiplicities**, is bounded by a finite \(M=M(I,\eta,C,\rho)\). Otherwise pass to a convergent subsequence, enclose the finitely many zeros of its limit on \(I\) in disjoint disks with nonvanishing boundary, and use the argument principle there and uniform nonvanishing on the remainder of \(I\). This is a zero-count form of the Laurent argument in [L2 §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/regularity2.md).

Take, for example, \(\sqrt\rho<d<e<1\), \(J=[d,e]\), \(I=[d^2,e]\). For every \(t\in J\), the values \(t^{\beta_i}\) lie in \(I\) and are distinct. For \(m\ge M\) the map
\[
       z\longmapsto B_t(z)=(R_{t^{\beta_i}}(z))_{0\le i\le m}
\]
is injective since a coincidence would give \(m+1\) zeros. For the derivative version the same conclusion follows from a single zero of multiplicity \(m+1\). The source alone needs this property.

Define the set
\[
           {\cal K}=\{(t,y):t\in J,\ y\in\operatorname{supp}
                                      (B_t)_*\nu\}.
\]
It is the image of \(J\times\Sigma\) under the continuous injection \((t,z)\mapsto(t,B_t(z))\), by full support. Compactness gives a homeomorphism. Thus **the connected components of \({\cal K}\) are exactly the response curves of individual histories**, because the binary history space is totally disconnected. This recovers the pairing across settings from their separate distributions.

In a competing model the law for every \(t\in J\) agrees, so each competing history traces a connected curve contained in a single such component. The first coordinate of the response vector there equals the base \(R_t\) for every \(t\in J\). Analytic continuation to zero forces identical innovation sequences and therefore identical histories. At any fixed \(t\in J\) the common vector law now pulls back under the source inverse to both stationary laws. This proves Theorem I and the joint variants.

## 5. Recovering both horizontal and vertical scales

Suppose the recorded scalar is \(A Y_t^{(m)}+b\), with unknown \(A>0,b\) common to all settings, and \(m\ge1\). Centering gives \(b\) immediately. The variance comparison of §2 now uses \(c=A^2v/(A'^2v')\). The integer-power support test alone did not allow an arbitrary gain. The first modulation supplies an independent calibration.

### Leading cumulants

For the source define \(\kappa_n\) to be the \(n\)-th derivative at zero of the pressure \(P(\psi+s U)\), where \(\psi\) is its normalized log conditional probability. In particular \(\kappa_2=v>0\). Some \(\kappa_n\ne0\) for \(n>2\). Otherwise analyticity along the real line would make this pressure a quadratic with positive quadratic coefficient, whereas its absolute growth from zero is at most \(|s|\|U\|_\infty\) by the variational principle.

For a fixed real \(x\), write \(\operatorname{cum}_n\) for the \(n\)-th cumulant and set \(t=1-u\). Then
\[
 \begin{split}
 \operatorname{cum}_n(R_t+xR_{t^2})
    &=u^{n-1}\kappa_n F_n(x)+O(u^n),\\
 F_n(x)&=\sum_{l=0}^n\binom nl\frac{2^l x^l}{n+l}.
 \end{split}                                                    \tag{I3}
\]
The remainder is uniform on bounded \(x\)-intervals. Here are details of this expansion. At \(n\) assigned times the joint cumulant of the \(U_j\) is exponentially small in the largest gap between ordered times. For any subset of the times meeting both sides of the gap, its mixed moment differs from the product of the two side moments by an exponentially small quantity. Indeed replace the transfer power across that gap by the stationary projection. All other factors in the ordered moment calculation are uniformly bounded on the Hölder space for fixed \(n\). The joint cumulant is a polynomial in these moments, and it vanishes for independent sides by the logarithm of the moment generating function. This proves the estimate.

Consequently one can sum the cumulants of the ordered-by-label tuples of nonnegative times with minimum zero, even with an extra diameter factor. Their sum is \(\kappa_n\). To check this, divide the cumulant of the length-\(N\) Birkhoff sum by \(N\). A tuple anchored at minimum zero has multiplicity \((N-\operatorname{diam})_+\) before division. The limiting derivative of the normalized logarithmic generating function is the pressure derivative by the analytic transfer gap. For a choice of \(l\) doubled discount exponents in (I3), summing over the common minimum instead gives \(1/(1-t^{n+l})\). The anchored weights differ from 1 by \(O_n(u\,\operatorname{diam})\). Multiply by \((1-t)^{n-l}(1-t^2)^l\) and sum the choices to obtain (I3).

### Separating gain from the change of settings

Apply the finite-variable expansion of §2 to the equal scalar cumulants. All Taylor coefficients in the independent variables agree by rational independence. Keep only the base and the first modulation, treating \(x=c_1 u^{\alpha_1}\) as an independent variable. In particular, at order \(u^{n-1}\) and degrees 0 and 1 in \(x\), this uses only finitely many terms of that expansion. Write \(h(x)\) for the leading change \(u'/u\) at \(u=0\) in these variables, so \(h(0)=c\). The corresponding first modulation on the competing side is \(y=x h(x)^{\alpha_1}\). Equation (I3) gives, through first order in \(x\),
\[
 \begin{split}
     h(x) F_2(y)&=c F_2(x),\\
     A^n\kappa_n F_n(x)&=A'^n\kappa'_n h(x)^{n-1} F_n(y).
 \end{split}
\]
Take \(n>2\) with \(\kappa_n\ne0\). Then \(\kappa'_n\ne0\) by the constant coefficient. Eliminating the constants at zero and the factor \(h(x)\) shows
\[
        \frac{F_n(x)}{F_2(x)^{n-1}}
           =\frac{F_n(y)}{F_2(y)^{n-1}}+O(x^2).
\]
The logarithmic derivative of the left side at zero is
\[
             \frac{2n^2}{n+1}-\frac{8(n-1)}3
                  =-\frac{2(n^2-4)}{3(n+1)}\ne0 .
\]
It follows that \(y'(0)=c^{\alpha_1}=1\). Thus \(c=1\), and strict monotonicity again gives identical settings.

The coefficient separation of §3 now identifies **scaled** joint laws, with the gain of each model left in its own coordinates. The support argument goes through without change since the sign of the recovered power-series coefficient is invariant under positive gain. Equality of the stationary processes then implies \(v=v'\), hence \(A=A'\).

For the joint versions with \(m\ge1\) there is a shorter calibration. The centered variance ratio for \(R_{t^2}\) versus \(R_t\) is \((1+t)^2/(1+t^2)\), strictly increasing on \(0<t<1\). In the derivative version the covariance of \(R_t\) and \(\partial_t R_t\) divided by the variance of \(R_t\) is \(-1/(1-t^2)\), strictly decreasing. Both ratios cancel a common gain. Centering removes any constant offsets, and the same sign argument completes the recovery.

## 6. What information is used

* For a specified regularity class one can choose \(d,e\) from \(\rho\) and a finite zero bound from \((I,\eta,C,\rho)\). The compactness argument gives existence, without a sharp or necessarily practical order. The universal countable mixture in (I1) requires no such inputs.
* The relative discount exponents and modulation are part of the scalar response definition. There is no presumed matching of histories or times across systems. An unpaired list of individual *single-rate* laws lacks the mixed moments of (I2).
* A common affine calibration is recovered. Setting-dependent gains and nonlinear vertical distortions are outside this theorem. Exact analytic continuation and coefficient separation give identifiability, with no stability guarantee for noisy readings.
* Once the law is known, positive full support and continuity determine the unique continuous conditional probabilities everywhere. The response, ordered deletion dynamics and all associated history statistics follow. This conclusion concerns the observed binary process and makes no assertion about latent realizations.

## 7. One fixed rate with only ordinal time data

**Theorem O.** Fix an arbitrary \(t\in(0,1)\). The probabilities of all finite order patterns, including ties, of the stationary time series
\[
               R_t(z),\ R_t(\sigma z),\ R_t(\sigma^2 z),\ldots
\]
determine the binary process. In particular one typical infinite order record suffices, and the vertical scale may undergo any strictly increasing change. If \(t\) is sufficiently close to one for the recovered process, the order patterns also determine \(t\) among **all** competing discounts in \((0,1)\). The discount assertion fails for general smaller \(t\).

**Recovering the symbols.** Write \(Z_j=R_t(\sigma^j z)\) and \(F\) for the marginal distribution function of \(Z_0\). Order patterns determine the law of the whole rank process \(Y_j=F(Z_j)\). The fraction of the first \(N\) observations at most \(Z_j\) tends to \(F(Z_j)\) almost surely simultaneously for all \(j\). Indeed empirical distribution functions converge at all continuity points by ergodicity on a countable dense family of thresholds, and at all atoms by the countably many further ergodic frequency statements. Finite order-pattern probabilities themselves are recovered from a typical record by ergodicity.

Within each model \(Z_j\) is a measurable function of \(Y_j\) almost surely by the quantile inverse, also in the presence of atoms. Consequently the future \(Y_1,Y_2,\ldots\) determines the entire residual symbol tail in that model, since
\[
                 X_j={\bf1}_{Z_j-t Z_{j+1}>0},\qquad j\ge1,
\]
where \(X_j={\bf1}_{z_j=+}\). Conversely this future depends only on that tail. Conditional on the future, \(Z_0\) has exactly two values with probabilities bounded below by \(\eta\). The larger is the plus branch, since their difference is \(1-t>0\). The conditional distribution of \(Y_0\) also has two distinct ordered atoms almost surely. Otherwise the quantile inverse would fail with positive probability on the collapsed pairs. Thus the event that \(Y_0\) is the larger atom in its conditional distribution given the future identifies \(X_0=1\) from the rank process alone. Apply the same rule at every index. The process is recovered without knowing \(F\), \(Q\) or \(t\).

**Recovering the discount.** After this identification any competitor has the same stationary law. Its continuous \(Q\) agrees everywhere by full support, so both readings use exactly the same \(U\). In addition the common rank-process law determines the joint law of the rank and all symbols by the preceding rule. Hence the two rank functions agree \(\nu\)-almost surely on the common history space. The two unranked readings \(R_t,R_{t'}\) cannot have a strict order reversal on any two histories. In fact both are nondecreasing functions of the common rank on a set of full measure, and a strict reversal anywhere would persist on a product of two open sets by continuity.

Take \(t\) sufficiently close to one for [L2 §3.1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/regularity2.md), in particular \(t>\rho\). Suppose \(t'\ne t\), and write \(s=\max(t,t')\), \(r=\min(t,t')\). For \(R_s\) the full image and every cylinder image are compact intervals. Each sibling pair overlaps in an interval of positive length, and every depth-\(n\) cylinder interval has length at least \(c_s s^n\). For \(R_r\) a depth-\(n\) image has diameter at most \(C_\gamma\gamma^n\) for any \(\max(r,\rho)<\gamma<s\), by summing the geometric variation bounds in the series.

Cover the interior of the full \(R_s\) interval by interiors of its depth-\(n\) cylinder intervals. Strict sibling overlaps guarantee the cover at every depth. Choose an overlapping chain of size \(O_s(s^{-n})\) spanning the interval. For example start with a leftmost interval reaching farthest to the right, then at each step maximize the right endpoint among intervals beginning strictly before the current right endpoint. Every other interval in the chain has disjoint interior, giving the count by the length bound.

For two consecutive intervals in this chain the corresponding \(R_r\) hulls intersect. If they were strictly separated one could choose two different values in the open \(R_s\) overlap in the reverse order. Also, every history whose \(R_s\) value lies in the interior of a selected interval must have its \(R_r\) value in that interval's corresponding hull, by comparison with the two attained endpoints. Consequently **all** histories with \(R_s\) values strictly inside the full interval have \(R_r\) values in a connected union of diameter \(O_s((\gamma/s)^n)\). These histories are dense, since every cylinder has a nondegenerate \(R_s\) interval. Letting \(n\) increase makes \(R_r\) constant, contradicting its branch contrast \(1-r\). This proves the discount claim.

For independent symbols of any fixed bias, all \(0<t<1/2\) give the same strict lexicographic ordering of histories by the geometric-series test at the first differing place. Thus the order data can genuinely lose the discount while retaining the entire binary law.
