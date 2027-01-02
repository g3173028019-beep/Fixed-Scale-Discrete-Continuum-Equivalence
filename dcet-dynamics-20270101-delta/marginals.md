# Recovering a process with an absolutely continuous forecast

The distributional inverse [Theorem M](review-transfer.md) has a useful extension. **No numerical discount labels are needed for any strictly positive binary Hölder law**, and several classes with nonsingular forecast distributions admit exact recovery. One example below has an exactly uniform forecast and a strictly positive rate of lost history information when only that forecast is observed. Discounted marginal distributions recover the process nevertheless.

Use \(X(z)={\bf1}_{z_0=+}\), \(Q(z)=\Pr(+\mid z)\), \(U(z)=X(z)-Q(\sigma z)\), \(U_j=U\circ\sigma^j\), and
\[
          S_z(t)=\sum_{j\ge0}t^jU_j(z),\qquad R_t=(1-t)S_z(t).
\]
The data are the separate vertical laws of \(R_t\) on an arbitrary sequence of distinct discounts tending to 1. No joint samples are needed. Fix a common vertical orientation. Simultaneously reversing that orientation and the symbol names gives the usual equivalent convention. The competitors throughout are arbitrary stationary binary processes with positive Hölder forecast probabilities bounded away from zero and one.

## 1. Audit of M and complete label recovery

The singular-measure argument in §1 of M is valid with dense singular supports. It only needs domination of the signed coefficient measures by a multiple of the corresponding marginal or the sum of the two marginals. Their polynomial moments determine the law of the residual series at each fixed real discount by compact support. In §2, grouping ordered distinct indices gives exactly the gap exponents displayed there. Each gap resolvent has a simple pole at worst, by the Hölder transfer gap. The normalization cancels all poles at 1 separately in each moment. In particular one may use the resulting real analytic identity on the *whole* connected interval \((-1,1)\), where the defining series converges locally uniformly.

Here is a short replacement for the final part of §3 of M. From equality of two unlabelled sets of laws, the variances match the discounts by
\[
          t'=\frac{t+\beta}{1+\beta t},\qquad
          \beta=\frac{1-c}{1+c},\qquad
          c=\frac{\int Q(1-Q)\,d\nu}{\int Q'(1-Q')\,d\nu'} .
\]
Exchange the models to take \(c\le1\). Then \(0\le\beta<1\). The change of parameter preserves \((-1,1)\), is analytic there and at 1, and the moment argument extends the equality to **\(t=-\beta\)**. Hence \(R_{-\beta}\) has the same distribution as \(U'\).

Suppose \(\beta>0\). Each tail on the first side gives a pair of values with difference \(1+\beta\), by changing only the first symbol. These pairs exhaust the support, by continuity, compactness and full support. Since \(U'\) has support in \((-1,0)\cup(0,1)\), every pair straddles zero. Thus the positive support is exactly the negative support translated by \(1+\beta\). On the \(U'\) side those sets are exact translates by 1. This contradicts boundedness of the nonempty support. Consequently \(\beta=0\). This argument does not use singularity or a numerical lower bound common to both models beyond strict positivity on their compact spaces.

## 2. Beyond singularity by bounded variation

The inverse of M still works if the forecast law \(\mu\) satisfies
\[
 \text{there are no nonempty open interval }J\text{ and }c>0
               \text{ with }\mu\ge c\,{\bf1}_J\,dx .            \tag{1}
\]
For example an absolutely continuous part carried on a closed nowhere dense set is allowed, with any additional singular measure. The innovation law inherits (1), since its negative and positive parts are reflected translates of the forecast law multiplied by weights in \((0,1)\). That law agrees across competitors by passage to zero, and stationarity gives the same marginal at each coordinate.

Indeed in \(\sum_{r=0}^n D^r m_r=0\) the highest coefficient \(m_n\) has a locally bounded-variation density, by taking \(n\) distributional primitives. Each lower term has at least one primitive of a locally finite measure. A nonzero BV density has a continuity point of nonzero value for its standard representative, and hence absolute value bounded below on a nonempty interval. This contradicts domination by a multiple of the common marginal satisfying (1). Descend as in M. This argument applies at all stages with the earlier coordinates as bounded test weights.

## 3. Two conditional moments accessible without regularity of the marginal

For sufficiently small \(t>0\) the sign of \(S_z(t)\) gives \(X(z)\), because \(|U|\) is bounded below and the remainder tends uniformly to zero. Therefore the same observation gives both \(X(z)\) and
\[
       X(z)-S_z(t)=Q(\sigma z)-t S_{\sigma z}(t).
\]
Taking the conditional mean of \(X(z)\) given \(\sigma z\) and then using stationarity, the data give, for every smooth test function \(f\),
\[
     \mathbb E f(A_t),\qquad \mathbb E[Q f(A_t)],\qquad
                     A_t=Q-tS_z(t).                             \tag{2}
\]
In particular the forecast law itself is known. First-order expansion gives \(\mathbb E[U\mid Q]\). For the second order, write
\[
          m(dy)=\mathbb E[U_1;Q\in dy],\qquad
          n(dy)=\mathbb E[U^2;Q\in dy].
\]
The two coefficients, as distributions on the line, are
\[
        Dm+\tfrac12D^2n,\qquad
        D(ym)+\tfrac12D^2(yn).
\]
Subtract \(y\) times the first from the second to obtain \(m+Dn\). Differentiate this last expression and subtract the first to obtain \(\tfrac12D^2n\). Compact support uniquely determines \(n\) and then \(m\). Thus the data identify
\[
             \mathbb E[U\mid Q],\qquad
             \mathbb E[U^2\mid Q],\qquad
             \mathbb E[U_1\mid Q].                              \tag{3}
\]
Here \(Q\) forecasts the symbol to be prepended to the current tail, while \(U\) is the innovation of the first symbol *already in* that tail. They are generally dependent.

**First recovery criterion.** If \(U\) is almost surely a measurable function \(H(Q)\) in one model, (3) forces the same property with the same \(H\) in the competitor, by zero conditional variance. The observed forecast law then generates the entire process via
\[
         X={\bf1}_{H(Q)>0},\qquad Q\circ\sigma=X-H(Q).
\]
Stationarity makes these identities valid simultaneously along almost every orbit. In particular any almost surely invertible forecast satisfies this criterion. The competitor need not be assumed invertible.

## 4. Recovery by opposite monotonicity, with a uniform overlapping example

**Second recovery criterion.** Suppose in one model the support of \(Q\) is an interval \(I=[a,b]\subset(0,1)\) and
\[
                Q(sz)=F_s(Q(z))
\]
for two continuous strictly monotone maps \(F_s:I\to I\) with opposite directions of monotonicity. Then the marginal data determine the stationary law even among competitors with no assumed update rule.

The law of \(U\) is known from the data at zero, and both symbol probabilities are positive. Its support is exactly the union of \(I_-=-I\) and \(I_+=1-I\). In the stated model \(Q=G(U)\), where \(G(u)=F_-(-u)\) on \(I_-\) and \(G(u)=F_+(1-u)\) on \(I_+\). Suppose \(G\) decreases on \(I_-\) and increases on \(I_+\). For \(y\in I\) take the two inverse thresholds \(\alpha(y),\beta(y)\) in \(I_-,I_+\) respectively. For heights outside the range of one branch, extend its inverse threshold just beyond the appropriate endpoint, keeping \(\alpha(y)<0<\beta(y)\) and both bounded. In other words, on the negative branch \(G(u)>y\) iff \(u<\alpha(y)\), and on the positive branch \(G(u)>y\) iff \(u>\beta(y)\).

Consider the function
\[
                  C(x,u)=\int_a^x(u-\alpha(y))(u-\beta(y))\,dy .
\]
On both branches the integrand is positive for \(y<G(u)\) and negative for \(y>G(u)\), hence \(x=G(u)\) uniquely maximizes \(C(x,u)\) on \(I\). If the directions are interchanged, reverse the integrand sign and extend the thresholds in the corresponding directions. The expectation of \(C(Q,U)\) is common to all competitors by (3), since \(C\) is quadratic in \(u\). The expectation of the maximized value depends only on the marginal of \(U\). Equality forces \(Q=G(U)\) almost surely in every competitor. By continuity and full support it holds on every sequence.

In the original model the images \(F_{w_0}\cdots F_{w_{n-1}}(I)\) shrink uniformly to points because they are \(Q([w])\) and \(Q\) is Hölder. Thus these same updates determine the identical forecast pointwise in every competitor. The positive Hölder conditional probabilities have a unique stationary law by the full-shift transfer gap.

**An explicit uniform forecast.** Take \(a=0.10,\ b=0.51,\ I=[a,b]\), and on \([a,1-a]\) define
\[
  g(r)=a+\int_a^r (1-v)
           \big({\bf1}_{[a,b]}(v)+{\bf1}_{[1-b,1-a]}(v)\big)\,dv,
       \qquad F_-(x)=g(x),\quad F_+(x)=g(1-x).
\]
The increasing \(g\) maps onto \(I\). Its slope is at most \(0.90\) outside \([0.49,0.51]\) and at most \(1.02\) inside. The central interval maps below \(0.40\) because \(g(0.51)=0.39495\). Hence the next application of either branch has slope at most \(0.90\) whenever the first had slope greater than \(0.90\). Every two-step composition is Lipschitz with constant at most \(0.918\), by piecewise differentiation. The infinite compositions define a Hölder forecast.

If \(x\) is uniform on \(I\), choose plus with probability \(x\), minus otherwise, and put \(r=1-x\) or \(x\), respectively. The density of \(r\) is exactly \(g'(r)/(b-a)\). Therefore \(g(r)\) is again uniform. A stationary chain with these transitions exists, and its successive states are the infinite compositions of their earlier emitted signs by contraction. Its sign law has the claimed forecast, with the stationary forecast exactly uniform on \(I\).

In particular \(Q=g(|U|)\). The two signs given \(Q\) have equal probability on the image of the central interval and are determined elsewhere, up to endpoints. Indeed both contributions to the density of \(r\) there are identical. Thus the first-symbol uncertainty given \(Q\) is
\[
       H(X\mid Q)=\frac{g(0.51)-g(0.49)}{b-a}\log 2
                  =\frac{0.02}{0.41}\log 2>0 .
\]
In fact \(H(X_0,\ldots,X_{n-1}\mid Q)=nH(X\mid Q)\). Given \(Q\) and each successive sign, invert its strict branch to determine the next older state. Given that state, the intervening more recent signs are independent of the older history by the Markov construction. The entropy chain rule proves the formula. Hence this example recovers the entire **law** in spite of extensive ambiguity of the individual undiscounted forecast.

## 5. A different recovery criterion by linear prediction

The data also recover every coefficient of the orthogonal projection of \(Q-\mathbb E Q\) on the closed span of the innovations \(U_j\). In fact (2) gives
\[
       \frac{\mathbb E Q^2-\mathbb E[Q A_t]}{t}
            =\sum_{j\ge0}t^j\mathbb E[Q U_j].
\]
The \(U_j\) are orthogonal by the one-step conditional mean identity, with the same known positive variance \(v\). Put \(a_j=\mathbb E[Q U_j]/v\). Thus the equality
\[
                        \operatorname{Var} Q=v\sum_{j\ge0}a_j^2  \tag{4}
\]
is detectable and implies \(Q=\mathbb E Q+\sum_j a_j U_j\) in \(L^2\) in every competitor. Since \(Q\) is exponentially continuous, approximating by a function of the first \(j\) letters alone does not itself give orthogonality to \(U_j\), which is a function of the older tail. Instead the transfer gap gives
\(\mathbb E[Q U_j]=\int (L^jQ-\mathbb E Q)U\,d\nu=O(\rho^j)\)
for some \(\rho<1\). Thus the expansion converges uniformly and holds everywhere by full support.

No invertibility hypothesis on this linear filter is needed. Compare two sequences differing in exactly one symbol \(j\), with the plus symbol first in the comparison. Their forecast difference is exactly \(b_j\) where
\[
            b_j=a_j-\sum_{i=0}^{j-1}a_i b_{j-i-1}.
\]
Indeed innovations beyond \(j\) do not change, innovation \(j\) changes by 1, and earlier innovations change by minus the appropriate forecast difference. Induct on \(j\). Hölder continuity forces \(|b_j|\le C\rho_1^j\) for some \(\rho_1<1\). Telescope finite symbol changes, pass to the limit by continuity, and use stationarity to obtain
\[
           Q(z)=\mathbb E Q+\sum_{j\ge0}b_j\big(X(\sigma^j z)-\mathbb E Q\big).
\]
The right side is identical for all competitors satisfying the observed equality (4). This proves uniqueness.

## 6. Why splitting off the newest sign does not finish the general case

There is a concrete obstruction to continuing the two-equation computation in §3 by formal differentiation alone. At order three the unknown coefficient measures are
\[
    m(dy)=\mathbb E[U_2;Q\in dy],\quad
    n(dy)=\mathbb E[U U_1;Q\in dy],\quad
    p(dy)=\tfrac16\mathbb E[U^3;Q\in dy].
\]
The unweighted and weighted equations give \(Dm+D^2n+D^3p\) and, after subtraction of \(y\) times the first, \(m+2Dn+3D^2p\). Both are unchanged by the perturbation
\[
               (\Delta m,\Delta n,\Delta p)=(D^2f,-2Df,f)
\]
for any smooth compactly supported density \(f\) of integral zero inside an interval. All three total masses are unchanged. This is a kernel of the coefficient equations only. It does not construct two stationary binary processes, and higher-order consistency and the binary update identities may eliminate it.

The results here leave open the unrestricted labelled inverse for arbitrary absolutely continuous forecast laws without the extra criteria above. They also distinguish the role of the labels sharply. The matching discounts are determined in complete generality, including in this remaining case.
