# Independent check of the sparse uncalibrated inverse

I checked [entropy2.md](entropy2.md), U1–U4, including the use of E1, E3 and E4 of [entropy.md](entropy.md). I found no blocking error. The recovery concerns the chosen squarefree observations on the sampled ticks, up to the indicated clock and reversal conventions. It does not identify unmeasured repeated-site moments. The unknown slots are recovered by exact rational relations, with the local stability conclusion requiring the separated finite configurations and calibration bounds of U2.

## U1 and U2

The smooth changes of axes preserve a locally finite expansion to every finite order. A horizontal Taylor correction adds a nonnegative integer to a frequency. A vertical nonlinear term adds admissible multi-indices. Rational independence of \(1,\lambda_1,\ldots,\lambda_m\) makes the disjoint residue strings and their leading coefficients unambiguous. This is a statement about asymptotic series and is unaffected by smooth flat remainders.

The pair vectors span the \(m\)-dimensional rational space, and their cone contains every squarefree vector of degree at least two. Pair leading terms survive because all covariances are nonzero and the first vertical derivative is positive. Distinct edge sums admit a second representation exactly for disjoint edges by coordinate multiplicity. For the four-vertex exception, the first test in (U4) gives exponents \(223\) on a triangle, with coefficient \(-bA_{13}A_{23}\) before the score factors. If \(b=0\), the second gives \(233\), with coefficient \(A_{12}A_{13}A_{23}^2\), since the multinomial factor is \(12\). Both are forbidden on a star. The quadratic correction of the outer function at degree eight has even indices, so cannot spoil the test.

For the calibration, the mixed coefficient \(422\) only uses the two pairs through the first vertex, twice each. Its multinomial factor is six. The nuisance coefficient \(J\) cancels exactly in (U6), whose derivative is \(-3(x+3)/(x-1)^3\). This uses \(p<1/2\) strictly. The single-edge triangular substitution determines every outer coefficient needed through a finite frequency cutoff by choosing the least-weight edge. If two different horizontal log slopes satisfied (U7), differences of the frequencies would have rational dimension at most two, contradicting \(m-1\ge3\). The maximum over ordered triples in the gain formula has its asserted sign by the triangle inequality and is achieved by putting the middle slot second.

The U2 estimate uses a fixed finite exponent list including zero coefficients and compact calibration data. The confluent exponential basis after rescaling \(u=bv\) is uniformly independent near the target. The nonzero pair coefficients control all exponent displacements before one divides by small powers of \(b\). The residual logarithm can be absorbed by weakening the positive Hölder exponent. This argument does not require stability of detecting rational linear relations among unbounded unknown integer schedules. For a wrong configuration in the fixed finite list, a convergent subsequence of nuisance parameters would contradict the exact U7 uniqueness.

## U3 and U4

For U3, conditioning a sign reduction on the remote past commutes with integrating out fresh independent noise at distinct tested ticks. The centered conditional means allow the interval information dimension formula. Even if a rival triangle coefficient cancels after averaging, every detected target triangle has to be a rival triangle. On a pair the polynomial \(x^2\prod_{j=1}^3(x-v_j)^2\) needs only moments of orders two through eight. Its zero set forces the rival three-point conditional score product to coincide with the target triple whenever the rival pair coefficient is nonzero. Two positive values versus one negative fix its sign, and their ratio fixes the bias. The second moment then removes the possible mass at zero. E3 fixes each higher conditional word by the induction using squares, cubes and fourth powers.

For U4 the Markov eigenletter assumption gives \(e^{-\ell'(j-i)}W_i\) for the remote conditional pair, with \(W_i\ge0\) and common mean one. The same conditional multiplier applies to every pair through the earliest rival slot. Restriction to monomials saturating the center exponent bound commutes with formal composition because all exponents have nonnegative deficit. I checked the degree-six power-sum coefficients in (U11) and the elimination polynomial. The factor after substituting the proposed rival bias is indeed
\[
       2(t+1)(t^3-63t^2-216t-80)/(2t+5).
\]
There is a shorter verification below. Once \(Y\in\{0,1\}\), the conditional Cauchy–Schwarz inequality forces the zero events to be nested. Stationarity makes them equal modulo null sets. The common nonzero event is invariant. The ratio of the recovered gains is \(\sqrt{\theta}\), since each unconditional pair involves two gains. On the active component the induction of E3 applies to the averaged conditional coefficients after removing the outer transformation. On the inactive event the conditional second moments of the actual marks vanish, hence every tick is silent.

## A shorter star argument through degree five

In the notation of U4, suppose \(t\ne u\). The fourth- and fifth-degree comparisons imply
\[
 u=(4-2t)/(2t+5),\qquad 0<t<2,\qquad
 V_2=1,\quad V_3=t/u,\quad
 V_4=\frac{(t+1)(t-2)}{(u+1)(u-2)},\quad
 V_5=\frac{t(t+2)(t-8)}{u(u+2)(u-8)} .
\]
The first four displayed ratios are free of zero denominators on this proposed branch. Since \(V_j=\mathbb E Y^j/k\) with \(Y\ge0\), the two moment differences below must be nonnegative. Direct substitution and factorization give
\[
 \begin{aligned}
 V_4-V_3^2
    &=-\frac{(t+4)^2(2t-1)(2t+5)^2}{108(t-2)^2},\\
 V_3V_5-V_4^2
    &=-\frac{(t+4)(2t-1)(2t+5)^4(2t^3-9t^2+12t-112)}
                 {11664(t-2)^2(t+7)} .
 \end{aligned}
\]
I also checked both factorizations symbolically. The cubic in the second numerator is strictly negative on \(0<t<2\), already by discarding the negative quadratic and bounding the positive terms by \(16+24\). The first inequality forces \(t\le1/2\), the second \(t\ge1/2\), and at \(1/2\) one has \(u=t\). This is a contradiction.

Thus two leaves and terms through star degree five suffice for bias and silent-mass calibration. When \(u=t\), the equations \(b(u-2)=b(u-8)=0\) give \(b=0\) even at either exceptional value. The \(S_2^2\) coefficient gives \(V_4=1\), and \(V_2=V_3=1\) as before. The calibration part then needs original frequencies below ten, while the proof of all conditional words in U4 still uses order \(4m\). The clock and incidence recovery still use at least four slots.
