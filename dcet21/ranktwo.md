# RK. The exact input rank at every scale for two independent times

## 1. Result and consequences for fixed-spacing models

Let the positive time list be finite and of rational rank two. Fix any independent pair \(\tau,\tau\alpha\), where \(\alpha>0\) is irrational. Let \(\mathcal S\) be the set of distinct nonempty sums of the full list with nonnegative integer multiplicities. Work at real \(D\ge2\), sufficiently large. For \(h=1,2\) take consecutive convergent denominators of \(\alpha\) satisfying
\[
       q\le D^{h/(h+2)}<q',\qquad B=\log q',\qquad
       K_h(D)=\min\big\{ D^{2h/(h+2)},
              [Dq(1+D/B)]^{h/(h+1)}\big\}.                  \tag{RK1}
\]
The symbol \(h\) counts spectral growth in **energy** units. Thus \(h=1\) corresponds to an active surface spectrum, \(h=2\) to the four-dimensional one.

For a fixed finite family of inputs \(z\) define the width at accuracy \(e^{-D}\) to be the least dimension of a linear subspace approximating all \(e^{-sL}z,\ s\in\mathcal S\), in the smooth \(L^2\) norm to error at most \(e^{-D}\). Inputs may be rescaled by fixed constants. The statement also holds with the time zero adjoined.

**Theorem RK.** If \(\operatorname{rank}\mathbf1_{[0,E]}(L)=O((1+E)^h)\) on a reducing subspace containing the inputs, the width is \(O(K_h(D))\). On the single smooth product of [U4+](../dcet2/upper_four.md) the following choices attain \(\Theta(K_h(D))\), simultaneously for all such time lists.

* For \(h=1\) take the positive-energy part of the square of the first odd probe on either factor, or the whole square.
* For \(h=2\) use \(z_0=(f^2-1)\otimes(f^2-1)\) as in U4+, with \(f\) on each respective factor. The scalar projection to either constant strip is immaterial.

More precisely, one can use \(\asymp K_h(D)\) actual sums of length \(O(T)\), all of times comparable to \(T=D K_h(D)^{-1/h}\). The matrix of the corresponding columns, restricted to one octave of energies of size \(\asymp K_h(D)^{1/h}\), has least singular value at least \(e^{-CD}\). One can use just the independent pair in this assertion. Neither the model nor the time list enters the choice of metric.

**Theorem RK2.** Use the stationary positive-gap protocol, common band identification, complete cutoffs, positive masses, bounded representatives and reversible bounded-jump steps of [U4+](../dcet2/upper_four.md). At any fixed center \(o\) the union-support balls obey the following bounds on the same product, for **all** sufficiently large integer \(D\).
\[
 \begin{array}{c|c|c}
 \text{band size}&\text{order required}& |B_D(o)|\text{ bounded below by}\\\hline
        16&5& cD^2 K_1(D)\\
        17&5& cD^2 K_2(D)\\
        16&6\text{ or }7& cD^6 K_1(D)
 \end{array}                                                       \tag{RK2}
\]
The 17-mode estimate applies to larger complete bands by restriction. Earlier [UC](../dcet2/upper_common.md) gave the maximal power along an unbounded sequence unconditionally at rank two and every large radius under an exponential form bound in the size of the integer coefficients. Here the every-radius criterion for the **input width** to attain its maximal power is exactly
\[
                  \log q'=O(q^{1+2/h}) .                         \tag{RK3}
\]
Thus even \(\log q'=O(q^2)\) gives a cubic lower bound everywhere for 17 modes, and \(\log q'=O(q^3)\) gives the power \(6+2/3\) everywhere through six for 16 modes. Unconditionally \(K_h(D)/D^{h/(h+1)}\to\infty\) for both exponents. If RK3 fails the width is smaller than its maximal order by unbounded factors along a sequence. This last implication concerns the input method, not an upper estimate on actual support volume. In particular **RK2 alone does not settle whether dimension three always suffices through five at rank two**.

## 2. Scale comparability and the arithmetic threshold

For a fixed positive constant \(c\), the two values \(K_h(cD)\) and \(K_h(D)\) are comparable with constants independent of \(D\). On each interval of fixed denominators this follows from the powers in RK1. To see that crossing endpoints introduces no cumulative loss, put \(u=D^{h/(h+2)}\) and note
\[
     \frac{K_h(D)}{u^2}=
         \min\{1,[q(1+D/B)/u]^{h/(h+1)}\}.                      \tag{RK4}
\]
At the right endpoint from below, \(B=\log u\) so the ratio is one at all large endpoints. At the left endpoint it is one identically. Thus \(\log K_h\) as a function of \(\log D\) is continuous for large \(D\), with slopes between \(h/(h+1)\) and \(2h/(h+1)\) wherever differentiable. The same reasoning shows monotonicity. The partner \(T=D K_h(D)^{-1/h}\) satisfies \(T\ge u\), \(T\le D^{h/(h+1)}\).

Write \(p=1+2/h\) so \(D=u^p\). If \(B=O(q^p)\), the bracket in RK4 is bounded below uniformly by \(c(q/u)(u/q)^p\ge c\). Conversely, on any sequence of adjacent denominators with \(B/q^p\to\infty\), take \(u=B^{1/p}\), \(D=B\). This lies strictly between \(q\) and \(q'\) in the \(u\) variable, and the bracket tends to zero. Integer rounding is harmless by comparability. For every \(\alpha\) the upper value occurs at \(u=q\) along an unbounded sequence. Independence of RK1 up to constants from the chosen independent pair follows from the upper and lower width bounds on the same orbit below.

## 3. Universal upper estimate by clusters of sums

Let \(K=K_h(D)\), \(E=K^{1/h}\), \(T=D/E\). Include all input spectral components up to energy \(C_0 E\) in the joint subspace, at cost \(O(K)\). All times larger than \(T\) then have error at most \(e^{-C_0D}\max\|z\|\). If \(K=u^2\), there are \(O(T^2)=O(K)\) other times. Indeed one may write
\[
                   s=\tau(a+\alpha b)/m
\]
with fixed integer \(m\ge1\) and integer coordinates satisfying \(|a|+|b|\le C T\), since the original list is finite and each summand has a positive lower bound. This proves the first case.

In the remaining case \(q(1+D/B)<u\), so \(B>Dq/u\ge\sqrt D\). Let \(p/q\) be the corresponding convergent. For each integer \(a q+b p\) form the center \(s_0=\tau(a q+b p)/(mq)\). There are \(O(qT)\) centers. For the indicated positive sums,
\[
         |s-s_0|\le C T/(q q'),\qquad
             |s-s_0|/s_0\le e^{-B/2}
\]
for large \(D\), since \(s\ge\min\mathcal T>0\). For each center and each input include \(L^j e^{-s_0L}z\) for \(0\le j<\lceil 6D/B\rceil\). Taylor expansion and the elementary bound \(x^j e^{-x}/j!\le1\) for \(x\ge0\) give error at most \(2e^{-3D}\|z\|\). The total number of directions is
\[
          O\big(q T(1+D/B)\big)=O(K).
\]
This proves the upper estimate with arbitrary fixed bounded inputs in Hilbert norm. The argument uses only the spectral count and contraction. It applies to all actual sums, including arbitrarily long ones. If the family is indexed as one column per distinct sum and each input is mean zero, the error can also be estimated in Hilbert–Schmidt norm in the presence of a positive spectral gap. Use the same constants and sum the squared tail above \(C_0 E\) against \(e^{-2 C_0Es}\) for \(s>T\) using the polynomial count of sums.


## 4. A matching family of actual times

The key distinction from using the worst gap of the entire list is that only a few samples for each time see the very small gaps.

For both cases in RK1 one has \(T\le q'\) at large \(D\). Indeed the saturated value gives \(T=u<q'\), while in the other case \(B\ge\sqrt D\), \(T\le D\). Put
\[
            l=\max\{1,\lfloor c_0\min(T/q,1+D/B)\rfloor\},
\]
with fixed \(0<c_0<1/32\). Then
\[
                     T q l\asymp K,\qquad (l-1)B\le C D.         \tag{RK5}
\]
For the first equality, in the saturated case \(q(1+D/B)\ge u=T\). In the other case \(q(1+D/B)<u\le T\) and \(K=Tq(1+D/B)\). For the second inequality, if \(l\ge2\) then \(D/B\ge1\). This convention avoids charging even a single factor of \(q'\) when the clusters have only one point.

Using the same convergent \(p/q\), take
\[
       s=\tau\left(j+\{b_0 p/q\}+b(\alpha-p/q)\right),
       \qquad b=b_0+m q,\qquad
       0\le b_0< c_0 q,\quad 0\le m<l,
\]
with integers \(j\in[C_1 T,(C_1+1)T]\) and \(C_1>2+\alpha\) fixed. The braces denote fractional part. This is exactly \(\tau(j-\lfloor b p/q\rfloor+\alpha b)\), a nonempty sum of the given two steps, of length \(O(T)\). Indeed \(b\le 2c_0 T\), and the first coefficient is positive. All sums have size comparable to \(T\).

In units of \(\tau\), the centers \(j+\{b_0 p/q\}\) are distinct points of the mesh \(1/q\) owing to coprimality. Their displacements are at most \(2c_0/q\), so different clusters are separated by at least half the mesh distance between their centers. Within a cluster consecutive spacings are \(|q\alpha-p|\), between \(1/(q'+q)\) and \(1/q'\). These elementary convergent bounds follow by writing \(\alpha=(p\theta+p_-)/(q\theta+q_-)\), where the preceding convergent is \(p_-/q_-\), \(|p q_- - p_-q|=1\), and \(q'<q\theta+q_-<q'+q\).

For each selected time \(s_i\),
\[
           \sum_{j\ne i}\log^+\frac{T}{|s_i-s_j|}
                            \le C K+C(l-1)(B+\log T)\le C'D.    \tag{RK6}
\]
Indeed the other centers contribute at most \(2l\sum_{a\le C qT}\log(CqT/a)=O(lqT)\), by ordering the integer mesh independently on both sides and enlarging \(C\) for the fixed scale \(\tau\). The remaining \(l-1\) points have the within-cluster bound. Since \(T\le q'\) and \(K\le D\), RK5 yields RK6. All estimates hold for any subset of these times.

## 5. The spectral determinant

On either factor of [UW](../dcet2/upper_windows.md), the even energies in \([E,2E]\) number \(\asymp E\), the square coefficients and gaps are at least \(e^{-C\log^2 E}\), and the count in an interval \(I\) there is \(O(|I|+\sqrt E)\). For the product even-even energies, omitting the two constant strips, the corresponding estimates are \(\asymp E^2,\ e^{-C\log^2 E}\) and \(O(E|I|+E^{3/2})\). See [U4+, Sections 1–3](../dcet2/upper_four.md), including the choice of the relative scale. These estimates concern the measured projections, not every parity sector independently. A fixed positive rescaling of a factor changes only constants.

Take \(k\asymp K\) times of Section 4 and \(k\) energies \(\xi_i\) in the indicated octave, using a sufficiently small constant in \(k\) for both counts. For either \(h\), integration of the preceding interval count over normalized distances \(w\) from \(e^{-C'\log^2 E}\) to one gives
\[
      \sum_{j\ne i}\log^+\frac{E}{|\xi_i-\xi_j|}
         \le C K\int_{e^{-C'\log^2 E}}^1 (w+E^{-1/2})\frac{dw}{w}
         \le C'' K .
\]
For \(A_{ij}=e^{-s_i\xi_j}\), the deleted-minor proof of [JI, Section 1](../equivalence_20261227b/five_joint_filters.md) bounds the ratio of the **normalized** exponential determinants by \(e^{C TE}\). In that recursion all coordinates are bounded by \(C T,C E\), and the interlacing displacement costs at most \(C E\) in the energy list. Restoring the ordinary Vandermonde factors in the cofactor formula gives
\[
                \|A^{-1}\|\le
                  k\,e^{C D}\frac{(k-1)!}{(TE)^{k-1}}\le e^{C'D}
\]
by RK6, \(TE=D\) and \(k=O(D)\). Multiplication of the energy rows by the specified coefficients costs at most \(e^{C\log^2 E}\) in the inverse. The full smooth column matrix has at least the same least singular bound as this restriction.

To conclude the width assertion with error exactly \(e^{-D}\), apply the estimate at a sufficiently small fixed multiple of \(D\). By comparability this retains \(k\gtrsim K_h(D)\), and \(\sqrt{k}e^{-D}\) is smaller than the least singular value. A space with smaller dimension approximating all the selected columns would give an approximation of rank below \(k\) at this operator error, a contradiction. This proves RK.

## 6. Passage to actual balls

Keep the estimates at the parameter \(D\) above. Every unit vector of the selected span has coefficient one-norm at most \(e^{C D}\). The times are real positive sums with a common positive lower bound, so the tail above energy \(D^2\) is at most \(e^{-cD^2+C D}\) in operator norm. Its transported vectors have suprema \(O(e^{C'D})\) by the propagated pair identity and stochasticity. When the input on one factor is tensored with an observed eigenfunction on the other, the additional inverse coefficient \(e^{O(T)}\) is absorbed. Removing a constant by an imposed linear condition costs at most one dimension.

For 17 modes, use \(z_0\) of Section 1, \(h=2\) and the single even letter \(g\otimes1\) of U4+. The inputs lie in the positive-in-both-factors even-even sector. Truncating the fifth compression to the ball of radius \(D'=\lceil A D\rceil\) with \(A\) a sufficiently large comparison-dependent constant has error \(e^{-c'D'}\) by the stationary tail. Equations U46, U411 and U48 of [U4+](../dcet2/upper_four.md) then give
\[
                       |B_{2D'}(o)|\ge k\binom{D'+2}{2}.
\]
In detail, use the first admissible UW stage \(B_*\ge(D')^C\) for a sufficiently large fixed \(C\). The enclosing output intervals are disjoint and ordered. Their number is at least \(c B_*^{1/16}\), their condition numbers are \(O(B_*^{1/64})\), and their least singular bounds dominate both preceding errors by \(\log B_*=O_C(\log D')\). A dependence of the translates by the sums through \(D'\) would yield a nonzero vector exponential polynomial of at most \(\binom{D'+2}{2}\) rates in the input coordinates, annihilated by the corresponding row at each energy. Its normalized direction has total variation \(O((D')^2)\) over ordered samples by the Gaussian sign test and Rolle count of U4+. A whole interval avoids its zeros and has variation smaller than the reciprocal condition number. Telescoping the directions there contradicts the lower singular bound, as in U48. No polynomial bound on the coefficients of a dependence is used.

For 16 modes through five, take \(f\otimes e^{-s L_2}f^2\) as in Section 4 of U4+, letting \(s\) now run through the \(h=1\) list of Section 4 above. These are propagated pairs. Multiplication by \(f\otimes1\) takes \(f\otimes v\) to \(f^2\otimes v\) in the measured pair space. Use selected first-factor even eigenlines through an octave of size \(X=(D')^{10}\) separated by more than \(2(D')^2\). The interval count gives at least \(c\sqrt X\) such lines by greedy deletion. Their coefficients are at least \(e^{-C\log^2 X}\). After restriction to second-factor energies through \((D')^2\), the individual output tests have bounded condition numbers and ordered enclosing intervals. The same proof gives the preceding binomial bound with the \(h=1\) input count.

For 16 modes through six, use the first-factor \(h=1\) list and remove the constant, tensoring with the first odd letter of the other factor. Use [UC, Sections 2–3](../dcet2/upper_common.md). The column rank in its initial sector \(Z_0\) is at least \((k-1)\binom{D'+2}{2}\) by the same test with UC2. The two further injections in UC4 multiply this bound by \(\binom{D'+2}{2}^2\). Every needed scale in the output proof is available for all sufficiently large \(D'\), because the UW stages can always be taken between two fixed powers of \(D'\). Changing the radius by a constant factor and rounding preserve all three assertions by Section 2 and monotonicity of the balls. This finishes RK2. \(\square\)
