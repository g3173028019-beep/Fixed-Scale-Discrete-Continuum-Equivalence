# Almost-sure exponential jump growth from a two-ended spectral inverse

**Main new conclusions.** Sections 3–7 give the sharp cyclic exponent, a local obstruction for every reversible site and a power-tail test for directed chains. Sections 8 and 14 give the optimal logarithmic stationary-tail coefficient for exact bounded-density positive semidefinite reversible models. Sections 9–13 determine the sharp log sample length from **one contiguous trajectory** against stationary finite hidden models, both deterministic and stochastic for binary emissions. Sections 15–16 prove absence of null directions on the entire half-history space and a directed growth obstruction from any positive amount of predictive regularity.

The random observations in [BP and BM](check-predict.md) force exponential jump balls at a single positive heat tick. For a stationary directed realization with the usual concentration hypothesis, the lower bound on the maximum ball is \(c\,b^{N/2}\) after \(N\) jumps. For a reversible realization no concentration hypothesis is needed, and **every positive-mass starting site** has ball size at least \(c_x b^N\). Here \(b\) is the alphabet size; a single real binary likelihood has \(b=2\). The statements use no spectral support bound on the hidden rows, no norm cutoff, no extra clock, and no assumed Euclidean embedding. The first exponent is exact for the Hilbert–Schmidt cyclic test itself. These are lower bounds for realizations, not a construction of an exponentially growing realization.

## 1. Checks on the predictive calculation

The main proof of [check-predict](check-predict.md) passes the following checks. In the torus case the perturbation variances through radius \(C R\) give a covariance floor of order \(e^{-C'R}\) in the multiplication test. The products \(wv_i\) have zero mean by real orthogonality of the annulus and inner ball. Correlations among matrix entries are immaterial since the density bound is for one fixed input at a time. The deterministic net is taken on the event of bounded operator norm; one uses the *unconditional* small-ball bound on each net point followed by a union bound. For varying cutoffs monotonicity makes the number of changes on each unit interval polynomial.

The invariant span used at initialization of BP3 needs only the density of finite-cylinder images in the real continuum Hilbert space. The regular-point jet separation of BM §9.2 also applies on a flat torus with the analytic perturbation, since each finite nonconstant Fourier list has nondegenerate Gaussian coefficients. This gives a second initialization independent of the global isometry classification. The complete bands are not required to be measured. The estimates on \(U_R K\), rather than on the whole inverse map alone, pay for the lost inner buffer. In the norm recurrence the new squared radius supplies each inverse heat cost, so the leading constant is \(\tau/(1-b^{-2/d})\).

For the exterior-power bound the first-symbol stripping operator is bounded by the lower cylinder conditional probabilities, supplied by the positive heat kernel. The singular values of the \(b\)-fold direct sum repeat \(b\) times. Keeping full groups and dropping nonnegative leftovers gives BP10 with the indicated sign. Cumulative asymptotic equality and monotonicity yield the individual logarithmic rate by left and right difference quotients. Variation-distance lower bounds use actual linear combinations of bounded finite-cylinder tests. The unit singular direction is isolated by strict kernel positivity, and the uniformly positive low conditional expansion and the centered bounded real frame suffice for equal marginals in the positive approximation. The statistical upper bound on the sample exponent needs only the finite table with \(O(m^2)\) cells. The lower bound uses the chi-squared divergence with the positive target as denominator.

For BM, the measurable-set spectral inequality used there gives a product lower bound by intersecting the two large-value sets. The projection to frequency \(e^{C R}\) loses exponentially little relative to that bound, while the Gaussian variance floor through that enlarged ball still costs \(e^{-C'R^{1+\eta}}\). Thus the strict exponent inequality for the one-ended additive-length estimate is \(1+\eta+2\delta<2\). In the jet separation the nonzero-gradient condition is what lets the highest derivative at each stage vary independently. The use of countably many compact pair sets precedes the measurable inverse at full measure. These checks take the cited spectral inequality, standard Weyl estimates and the stated basic smooth realization for orbifolds as inputs.

## 2. Inputs and notation for the new argument

Let \(H=L^2(X;\mathbb R)\), \(K=e^{-\tau L}\) at a fixed positive tick, and \(P_R\) projection onto frequencies at most \(R\). Use the generic torus or smooth closed-manifold hypotheses there. Put \(\nu=1\) for the analytic torus and \(\nu=1+\eta<2\) for the smooth Gaussian perturbation. Thus for real mark combinations \(a_0=1,a_1,\ldots,a_{b-1}\), the measured likelihood span, the following holds almost surely. Uniformly for all large \(r\), the map
\[
       (v_i)_{i=0}^{b-1}\longmapsto
                 P_r\sum_i a_i v_i,\qquad
           v_i\in P_{\rho r} H,\qquad
                   \rho=b^{-1/d}(1+c r^{-\delta})               \tag{BJ1}
\]
has a right inverse of norm at most \(\exp(C r^{\nu+\delta})\) for every fixed \(c>0\) and small \(\delta>0\). It suffices to fix one such choice, or a countable collection of them. Indeed the target annulus and the \(b-1\) copies of the inner ball have dimension gap \(\gtrsim r^{d-\delta}\) by the Weyl remainder. The BP4 net proof costs \(r^\delta\) times the covariance exponent. Solve the annular part first and subtract the inner projection with the blank. We use also the variant for any fixed \(\rho>b^{-1/d}\), with exponent \(C r^\nu\), which needs only the leading Weyl law. The reached column span from the unit is dense as in BP §4. These hypotheses are all intrinsic operator conditions on the continuum word experiment. The Gaussian assumptions are one way to obtain them.

## 3. The two-ended multiplication inverse

Identify real Hilbert–Schmidt operators on \(H\) with \(H\otimes H\); a rank-one tensor \(u\otimes v\) acts by \(u\langle v,\cdot\rangle\). Write
\[
        \mathcal K A=K A K,\qquad
        \mathcal P_R=1_{\{\lambda_i+\lambda_j\le R^2\}}
\]
in an energy eigenbasis. The projection is a **joint ball**, not a product of two balls of radius \(R\). Fix \(0<\delta<(2-\nu)/3\). Put
\[
        \theta_R=1-R^{-\delta},\qquad
        \kappa_R=b^{1/d}(1-C_0 R^{-\delta})
\]
with \(C_0\) a fixed sufficiently large constant.

**Lemma BJ.** For all sufficiently large real \(R\), the map
\[
  (A_{ij})\longmapsto \mathcal P_{\kappa_R R}
                        \sum_{0\le i,j<b} M_{a_i} A_{ij} M_{a_j},
          \qquad A_{ij}\in\mathcal P_{\theta_R R}(H\otimes H)    \tag{BJ2}
\]
has a right inverse of norm at most \(\exp(C R^{\nu+2\delta})\). Its forward norm is bounded by a fixed constant.

**Proof.** Write \(R'=\kappa_R R\), \(l=\lceil R^\delta\rceil\). For steps \(p=1,\ldots,l\) set
\[
             s_p=R'\sqrt{p/l},\qquad
             t_p=R'\sqrt{1-(p-1)/l},\qquad s_0=0.
\]
The relevant rectangular block has row radius \(s_p\) and column radius \(t_p\). Use all rows through \(s_1\) at the first step, and thereafter the rows with frequencies in \((s_{p-1},s_p]\). Every desired joint-ball entry in this row interval has column frequency at most \(t_p\).

Apply the two individual inverses (BJ1) at radii \(s_p,t_p\) by tensor product. Their input rectangle fits in the joint ball of radius \(\theta_R R\). Indeed both radii tend uniformly to infinity, and the squared sum of the input radii is at most
\[
       b^{-2/d}\big((R')^2(1+1/l)+O(R^{2-\delta})\big)
                                      \le \theta_R^2 R^2 .
\]
Choose \(C_0\) after bounding the error by a fixed constant times \(R^{2-\delta}\) using \(R'\le b^{1/d}R\). Both tensor factors together cost \(\exp(C R^{\nu+\delta})\).

Correct the residual in order of increasing \(p\). On the full rectangle prescribe the desired remaining entries for the new rows inside the joint ball and zero elsewhere. The tensor right inverse gives exactly that rectangle. For a simple requested tensor with row in the new interval, each side of the resulting output equals that factor plus an error beyond its own cutoff. Thus the part with row frequency \(\le s_p\) and column frequency \(>t_p\) has row supported only in the **new interval**. Its joint frequency is outside the desired ball. In particular it cannot spoil earlier rows even if those earlier rows use columns larger than \(t_p\). This follows by linearity on all the requested tensors. The other leakage has row frequency \(>s_p\), to be corrected later. Since the overall forward norm is bounded, \(l\) such corrections cost at most \(\exp(C R^{\nu+2\delta})\) including the sum of their inputs. This proves BJ. \(\square\)

For a compact orbifold with just the leading Weyl law, use fixed \(\kappa<b^{1/d}\) sufficiently close to \(b^{1/d}\), \(\theta<1\) sufficiently close to one, and \(\rho>b^{-1/d}\) with \(\rho\kappa<\theta\). A sufficiently fine fixed number of rectangles works, with logarithmic cost \(O(R^\nu)\).

## 4. Filling the Hilbert–Schmidt ball with short words

Use full-endpoint words
\[
             K M_{a_{i_1}} K \cdots M_{a_{i_L}} K
\]
and their real span through length \(L\), allowing the blank. Here length counts inserted slots; using a bounded number of additional endpoint ticks changes none of the estimates. These words have dense span in \(H\otimes H\). Indeed their columns on \(1\) are dense in \(H\), and inserting a long blank heat between a pair of words, the second reversed, approximates the outer product of these columns in Hilbert–Schmidt norm because \(K^l\) tends to the constant projector in that norm.

**Lemma BO.** Put \(p=\nu+2\delta<2-\delta\). There are linear lifts \(U_R:\mathcal P_R(H\otimes H)\to H\otimes H\) with outputs finite signed sums of full-endpoint words such that
\[
 \begin{split}
        \mathcal P_R U_R&=I,\\
        \|(I-\mathcal P_R)U_R\mathcal K\|&\le
                              \exp(-\tau R^2+C_1 R^p),\\
        L_R&\le 2d\log_b R+O(1).                               \tag{BJ3}
 \end{split}
\]
The word coefficients can be taken with total absolute sum on each unit input at most
\[
                  \exp\left(\frac{\tau R^2}{1-b^{-2/d}}
                                         +O(R^{2-\delta})\right).
                                                                    \tag{BJ4}
\]
These estimates concern a fixed realized observation.

Initialize all the finitely many distinct joint projections in a fixed interval \([R_0,\kappa_{R_0}R_0]\) by dense approximation and finite matrix inversion as in BP6. The errors there can be as small as desired because the interval is fixed. On the inner space through \(\theta_R R\), the second inequality of (BJ3) implies
\[
             \|(U_R-I)|_{\mathcal P_{\theta_R R}}\|
                 \le \exp(-\tau(1-\theta_R^2)R^2+C_1 R^p).
\]
In (BJ2) replace each \(A_{ij}\) by \(U_R A_{ij}\), calling the unprojected map \(V_R\). The change, composed with the right inverse in BJ, tends to zero in norm since \(p<2-\delta\). For large \(R\) an inverse correction bounded by two gives a right inverse \(J_R\) to \(\mathcal P_{R'}V_R\), of norm \(\le\exp(C_2 R^p)\), where \(R'=\kappa_R R\). The norm of \(V_R\) is bounded. Put
\[
                         U_{R'}=\mathcal K V_R J_R\mathcal K^{-1}
\]
on \(\mathcal P_{R'}\). This gives the exact identity there after projection, and two new slots realize the outer heat and multiplications. Its tail after multiplication on the right by the **superoperator** \(\mathcal K\) costs at most \(\exp(-\tau(R')^2+C_3R^p)\). The constants \(C_2,C_3\) are independent of \(C_1\) once the threshold is sufficiently large. Choose \(C_1>C_3\), then \(R_0\), before initializing the finite interval.

The coefficient norm increases by a factor at most \(C\exp(\tau(R')^2+C_2R^p)\) per step, including the sum over \(b^2\) pairs and the fixed change to the genuine letters. The radius map is increasing and exceeds a fixed multiple greater than one of \(R\) on this interval and above. Backward iteration to the initial interval thus covers every large terminal radius. The sum of inverse \(\delta\)-powers of the backward radii is bounded independently of the final radius, so the step count is \(d\log_b R+O(1)\). The sum of squared new radii is \(R^2/(1-b^{-2/d})+O(R^{2-\delta})\) by the same geometric comparison as BP14. This proves BO. In the leading-Weyl-only variant the length is \(2\log_\kappa R+O(1)\) and the leading coefficient in the inverse log bound is \(\tau/(1-\kappa^{-2})\).

## 5. The cyclic exponent is exactly half the alphabet logarithm

Let \(\mathcal R_N\) be the span of nonempty products of length at most \(N\) in \(K^{1/2}M_i K^{1/2}\), for the \(b\) actual likelihoods. The blank is their sum. With a real Hilbert–Schmidt orthonormal basis \(A_j\) put
\[
               \Lambda_N=\left\|\sum_j A_j\otimes A_j\right\| .
\]
This is the operator norm on the real Hilbert tensor square, independent of the choice of basis. It is intrinsic to the reversible predictive word representation. The upper bound
\[
                  \Lambda_N\le\sqrt{\dim\mathcal R_N}
                                \le C_b b^{N/2}                  \tag{BJ5}
\]
holds for every alphabet, by taking the Hilbert–Schmidt norm of the displayed sum and using orthonormality.

**Theorem BV.** In the analytic torus and smooth closed-manifold random models, almost surely
\[
               c\,b^{N/2}\le\Lambda_N\le C_b b^{N/2}
                         \qquad(N\text{ large}).                 \tag{BJ6}
\]
In the leading-Weyl-only case the limit of \(N^{-1}\log\Lambda_N\) is \((\log b)/2\).

Indeed fix \(0<a<1/\sqrt2\) and put \(E=P_{aR}H\), \(m=\dim E\asymp R^d\). Its square \(E\otimes E\) lies strictly inside the joint ball. Restricting \(U_R\) to this square in BO gives error at most \(\exp[-\tau(1-2a^2)R^2+C_1R^p]\) from the identity in operator norm of Hilbert–Schmidt spaces. To place the image in the precise symmetric word span use
\[
                      \mathcal K^{1/2}U_R\mathcal K^{-1/2}
\]
on this square instead. The tail estimate only improves, since the extra outer heat acts on joint frequencies above \(R\) while the inverse acts below \(\sqrt2 aR\). Each full-endpoint word becomes a symmetric word with a blank at each end, hence lies in \(\mathcal R_{L_R+2}\).

Let \(P_E\) also denote the projection as a Hilbert–Schmidt vector. Each of the \(m^2\) unit matrix entries in the square has distance \(o(1)\), uniformly, to \(\mathcal R_N\) when \(N\ge L_R+2\). Thus by Parseval
\[
     \Lambda_N\ge
        \left\langle \frac{P_E}{\sqrt m},
             \sum_j A_j\frac{P_E}{\sqrt m} A_j^*\right\rangle
         =\frac1m\sum_j\|P_E A_j P_E\|_{\rm HS}^2
         \ \ge\ (1-o(1))m .
\]
This uses the usual identification of a real tensor with a Hilbert–Schmidt operator. Choose \(R=b^{(N-C)/(2d)}\) with a large fixed \(C\) using (BJ3). The lower bound follows for every large \(N\). In the variant choose any fixed \(\kappa<b^{1/d}\) sufficiently close and then let it increase to this value. \(\square\)

The cyclic cut of [CE1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/check-exponential.md) gives \(\Lambda_N\le V(N)\) for stationary hidden realizations with \(\log N_\pi(e^{-u})=o(u)\). In particular these observations admit no polynomial jump growth under that hypothesis. No Fourier locality, bounded multiplicity or assumed upper spectral support of hidden rows is used.

## 6. Maximal growth from a single bounded row

The next bound is twice as large in its exponential rate as the cyclic exponent. The mechanism is one-sided. Let \(\nu_+\) be the half-history probability. Define
\[
       (\mathcal T_i h)(y)=q_i(y) h(iy),
      \qquad q_i(y)=\Pr\{Y_1=i\mid Y_2Y_3\ldots=y\}.
\]
These are bounded operators on \(L^2(\nu_+)\), by disintegration. Their sum is the blank. For the target and for any stationary hidden model write \(r_x\) for the conditional future density given the omitted state \(x\) of the latter. At a positive-mass hidden site \(r_x\) exists and is bounded by \(1/\pi_x\). Conditioning gives
\[
  \mathcal T_i B^*v=B^*(M_i K v),\qquad
  \mathcal T_i r_x=\sum_z P(x,z) f_i(z) r_z .                    \tag{BJ7}
\]
The second identity is for the usual state-emission convention. Edge emissions only replace \(P(x,z)f_i(z)\) by the corresponding symbol transition entry. The locality bound is unchanged. The analogous assertion holds for the reversed half.

**Theorem BR.** For every nonzero \(v\in H\), the span of the \(\mathcal T\)-words of length at most \(N\) applied to \(B^*v\) has dimension at least \(c_v b^N\), for all sufficiently large \(N\) under the additive-length hypotheses of BP14. With just the leading Weyl law its logarithmic growth rate is \(\log b\). Consequently the following statements hold without any stationary-tail condition.

* If a finite linear combination of the \(r_x\), not identically zero, belongs to \(\operatorname{ran} B^*\), the union of the length-\(N\) forward balls at its finitely many sites contains at least \(c b^N\) sites. It suffices also that a nonzero such element be obtained from that combination after a fixed number of the operations in (BJ7).
* In every reversible realization **each** positive-mass site satisfies \(|B_N(x)|\ge c_x b^N\) for all large \(N\). In particular no bound on the dimension of a separated Euclidean placement is needed to exclude all of them at once.

**Proof.** The operator \(B^*\) is injective by the density in BP. The closed span of all \(M_i K\)-words on a nonzero \(v\) is the whole space. Indeed that span is invariant under \(K=\sum_i M_i K\), hence reducing for the self-adjoint \(K\). The restriction of \(K\) to it is injective and has dense range there. It follows that the span is invariant under every bounded \(M_i\) and thus reducing for each. Its orthogonal projection commutes with \(K\), so it takes the simple constant eigenvector either to itself or to zero. Either the space or its orthogonal complement contains the constant, which is cyclic. Nonzeroness excludes the second possibility.

Consequently applying the initial \(K\) to these columns still gives a dense set after taking spans. Use this set in the finite-interval initialization of BP §4. The rest of BP14 is unchanged because prepending \(K M_i\) to \(K W v\) gives \(K(M_i K) Wv\). The new initial cost is a fixed additive length depending on \(v\). The normalized projected column map then has rank \(\dim P_R\) by length \(d\log_b R+O_v(1)\). Taking \(R=b^{(N-C_v)/d}\) proves the asserted growth by (BJ7) and injectivity. For the weaker hypothesis take \(\kappa\uparrow b^{1/d}\). The row identity in (BJ7) gives the first implication immediately.

For a reversible realization let \(F\) be conditional expectation of the half given the hidden present, mapping into \(L^2(\pi)\). Conditional independence and reversibility identify \(F^*F=B^*B\), so there is an isometry \(J:H\to L^2(\pi)\) with \(F=JB\), by density. Thus \(r_x=B^*J^*(\mathbf1_x/\pi_x)\) and its integral is one. The second assertion follows. The proof here requires time reversal of the full hidden-state experiment, as holds for state emissions with detailed balance. \(\square\)

Equivalently, the directed hypothesis at one site is the quadratic inequality
\[
       |\mathbb E[g\mid x]|^2\le C_x
             \langle g,\,B^*B g\rangle                          \tag{BJ8}
\]
on all finite-cylinder functions. The same applies to a finite linear combination. The implication to membership follows by extending the bounded functional on the dense \(Bg\) and applying Riesz representation. Thus a polynomial-growth directed candidate would have to violate every such inequality unless the numerator vanishes identically. The test uses only the intrinsic observed two-half Gram and the proposed hidden row, with no heat eigenspaces on the hidden system.

## 7. If directed growth is small, the stationary mass has a power-law lower tail

Write \(N_\pi(\epsilon)\) for the least number of sites carrying all but \(\epsilon\) of the stationary mass and
\[
               \gamma_\pi=\liminf_{u\to\infty}
                              \frac{\log N_\pi(e^{-u})}{u}.
\]
The following inequality is useful even for a single finite list of empirical moments. It uses no assumption on \(\gamma_\pi\). All emissions here are actual likelihoods, so their values are in \([0,1]\).

**Lemma BT.** Let \(\mathcal R\) be a finite real adjoint-closed space of signed endpoint words, and take an orthonormal Hilbert–Schmidt basis \(A_1,\dots,A_p\). Use either symmetric words of length at most \(N\) or full-endpoint words of length at most \(N-1\). In both conventions a seam to the next seam uses at most \(N\) hidden jumps. For chosen signed expressions in the actual letters let \(c_i\) be the total absolute sum of coefficients and put
\[
       C^2=\sum_{i=1}^p c_i^2,\qquad
       \lambda=\left\|\sum_i A_i\otimes A_i\right\|,\qquad
       V=V(N).
\]
If \(\lambda>V\), every exact stationary hidden realization obeys
\[
         C^2>\lambda,\qquad
         \gamma_\pi\ge
                   \frac{2\log(\lambda/V)}{\log(C^2/\lambda)} .  \tag{BJ9}
\]
In particular the right side is strictly positive. This is a lower bound on a **liminf**, stronger than failure of a subexponential concentration limit.

**Proof.** For \(V<\omega<\lambda'<\lambda\) take a finite orthogonal endpoint projection \(P\) from prepared words so that the alternating trace matrix
\[
 H_k(\mathbf i,\mathbf j)=
         \operatorname{tr}(P A_{i_1}A_{j_1}\cdots A_{i_k}A_{j_k})
\]
satisfies \(\|H_k\|\le1,\ \|H_k\|_{\rm F}\ge(\lambda')^k\). This is the tensor-leg permutation and even-power argument in [CE1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/check-exponential.md). The full-endpoint version has the same proof. Its scalar traces are evaluated by stationary words starting and ending in the fixed preparation lists, with two whole ticks between consecutive nonblank endpoint letters when both immediate heats are present. Equivalently put a seam before the initial \(K\) of each full-endpoint block. No countable-model adjoint or half-time is used. Cauchy–Schwarz on real tensors justifies the permutation bound for infinite-dimensional Hilbert–Schmidt operators by finite-coordinate approximation.

Keep the first internal hidden seam in a set of \(m\) sites. The resulting matrix \(H_k'\) has rank at most \(r m V^{2k-2}\), \(r=\operatorname{rank}P\), since the other \(2k-2\) internal seams have at most \(V\) choices each and fixed endpoint and seam labels separate odd and even factors. Every deleted unsummed likelihood word has contribution at most the omitted mass by stationarity, independent of where that word puts its first seam. Summing absolute coefficients first per basis label, then taking Frobenius norm, gives
\[
                      \|H_k-H_k'\|_{\rm F}
                           \le C_P\, C^{2k}\pi_{\rm tail}(m)
\]
for the heaviest \(m\) sites, where \(C_P\) depends only on the fixed preparations. Indeed the sum of squares of the products of the \(2k\) absolute coefficient sums is \((\sum_i c_i^2)^{2k}\).

Take \(m=\lfloor(\omega/V)^{2k}\rfloor\). The squared Frobenius error of **any** matrix of this rank is at least
\[
                      (\lambda')^{2k}-r m V^{2k-2},
\]
because every singular value of \(H_k\) is at most one. This comparison does not require a norm bound on the truncated matrix. Hence for all large \(k\),
\[
             \pi_{\rm tail}(m)\ge c_P(\lambda'/C^2)^k .          \tag{BJ10}
\]
Since the tail tends to zero, \(C^2>\lambda'\). Taking logs along the geometric sequence of \(m\)'s and using monotonicity between consecutive integers \(k\) gives \(\gamma_\pi\ge2\log(\omega/V)/\log(C^2/\lambda')\). In fact \(C^2>\lambda\): in the even-power bound one may take a fixed endpoint subspace with **positive** projection onto a norm-attaining eigenvector of the compact self-adjoint tensor sum, by density. This gives a constant times \(\lambda^k\) in Frobenius norm for every \(k\), and the same proof of (BJ10) at \(\lambda'=\lambda\) rules out equality. Let \(\omega,\lambda'\) tend to \(\lambda\), giving (BJ9). \(\square\)

Consequently \(\sum_x\pi_x^q=\infty\) whenever \(0<q<\gamma_*/(1+\gamma_*)\), with \(\gamma_*\) the right side of (BJ9). Indeed if this sum were finite, decreasing rearrangement would give \(\pi_j=O(j^{-1/q})\) and \(\pi_{\rm tail}(m)=O(m^{-(1-q)/q})\). The exponent from truncation is then at most \(q/(1-q)\). The lemma does not rule out every heavy-tailed directed measure.

### 7.1. Observable finite tests and the size of the required escape

Even before taking any limit, the same proof gives a data test. Choose the signed coefficient lists and the \(r\) pairs of endpoint preparations arbitrarily and form the finite matrix \(H_k\) of their joint word evaluations. One does not need to verify Hilbert–Schmidt orthogonality for this version. With \(C_P\) the sum of the products of the endpoint absolute coefficient sums,
\[
      \pi_{\rm tail}(m)\ \ge\
          \frac{\left(\sum_{j>r m V(N)^{2k-2}}s_j(H_k)^2
                           \right)^{1/2}}{C_P C^{2k}} .          \tag{BJ11}
\]
An empirical matrix with Frobenius error at most \(e\) permits the same numerator computed from the estimate minus \(e\), clipped at zero, since distance to a closed rank constraint is 1-Lipschitz. If every queried word probability has absolute error at most \(\Delta\), one may take \(e=C_P C^{2k}\Delta\). This is a deterministic implication conditional on the moment errors; it does not assume independence of empirical overlapping words.

The bound (BJ9) can also be made quantitative in terms of the BP constant. For each large integer \(m\) take an \(m\)-dimensional lowest-energy space \(E\), with top energy \(\lambda_m\sim(m/V_X)^{2/d}\), using \(V_Q\) in the torus case. In BO choose \(R\) just above \(\sqrt{2\lambda_m}\), with relative excess tending to zero sufficiently slowly that the joint tail on \(E\otimes E\) tends to zero. For example take \(R^2=2\lambda_m+(1+\lambda_m)^{1-\delta/4}\). Use the full-endpoint convention. Symmetrize the lift by averaging it with its transpose conjugate, keeping the joint projection identity and the norm bounds. Its image on \(E\otimes E\) is adjoint closed, with all singular values of the lifting map at least one by the projection identity. Thus any Hilbert–Schmidt orthonormal basis there has preimages of norm at most one. Equations (BJ4) and the test in §5 give
\[
   \lambda\ge (1-o(1))m,\qquad
   \log C^2\le (2A+o(1))m^{2/d},\qquad
   N\le 2\log_b m+C_*,\qquad A=2 c_{d,b}V_X^{-2/d}.
\]
The polynomial basis count does not change the logarithmic coefficient. Therefore for a fixed sufficiently large additive constant \(C_*\),
\[
   \gamma_\pi\ \ge\
       \frac{\left[\log\!\left(m/V(\lceil 2\log_b m+C_*\rceil)\right)
                       -o(1)\right]_+}{(A+o(1))m^{2/d}} .        \tag{BJ12}
\]
In particular **any directed realization of polynomial jump growth must have strictly positive power-tail exponent \(\gamma_\pi\)**. Choose one sufficiently large finite \(m\) in (BJ12). This is a much heavier tail than the two-half approximation alone requires. It holds also for any subexponential graph growth by the same argument, or by (BJ6) and (BJ9) without the additive length refinement.

If the forward and reversed conditional expectation maps \(F_+,F_-\) differ by finite rank, even such tails cannot help with polynomial growth. In fact \(F_-^*F_+=B^*B\). On the finite-codimension kernel of \(F_+-F_-\) the norm of \(F_+g\) is \(\|Bg\|\). Every finite linear combination of future site densities thus satisfies (BJ8) on that subspace and differs from an element of \(\operatorname{ran}B^*\) by an element of its finite-dimensional orthogonal complement, by extending the functional on the corresponding \(Bg\). The future densities span an infinite-dimensional space since the observed Gram has infinite rank. Some nonzero finite combination cancels the finite-dimensional errors. Apply BR. This conclusion allows a finite-rank failure of detailed balance in the observable conditional maps; it is not a bound just on the number of eigenvalues of a hidden transition.

## 8. Exact stationary realizations with optimal tails in a bounded-density class

The predictive lower tail of BP16 concerns mixtures at one cut. Here is a genuinely stationary upper bound, with an exact coefficient in a specified class. It exists on the opposite side of the jump obstruction: every transition between sites is positive. Thus it does not meet a bounded-jump requirement.

Use any closed smooth source or compact orbifold source of BM, with ordinary heat eigenvalues \(0=\lambda_1\le\lambda_2\le\cdots\) counted with multiplicity and a real orthonormal basis \(\phi_j\) in probability volume \(\mu\), \(\phi_1=1\). Write \(V_X\) for its Weyl coefficient in frequency units. Fix a **minimum tick** \(\tau>0\). Let \(f_i\), \(1\le i\le b\), be any nonnegative measurable likelihoods summing to one and having positive means. Use the stationary law at every schedule with gaps at least \(\tau\).

**Theorem BS.** There is a single countable stationary model with deterministic site letters and commuting reversible positive semidefinite transitions realizing this entire law. The transitions have densities relative to the stationary masses bounded above and below by positive constants, uniformly over \(s\ge\tau\). Its masses in decreasing order satisfy
\[
       \log\frac1{\pi_{\rm tail}(m)}
           \sim \frac{\tau}{(b V_X)^{2/d}}\,m^{2/d}.             \tag{BJ13}
\]
The sites can be placed at any fixed positive separation, without a finite jump cap. If the continuum is cyclic and the likelihoods have a positive essential minimum, the coefficient in (BJ13) is the largest possible among all stationary deterministic-letter, reversible, positive semidefinite models with a bounded upper transition density at tick \(\tau\), even if only that tick is matched. In particular the statement applies to the generic strictly interior sensors in BP and BM.

### 8.1. An isometry preserving the letter forms

Set \(p_i=\int f_i\,d\mu>0\) and \(\mu_i=f_i\mu/p_i\). We construct for each letter an isometry \(U_i\) from \(L^2(\mu_i)\) into a countable probability space \((I_i,\rho_i)\) preserving the unit. The full site space is their disjoint union with weights \(p_i\rho_i\). Define
\[
           (Ug)|_{I_i}=U_i(g|_{\mu_i}),\qquad
           D_i=\mathbf1_{I_i}.
\]
Then \(U1=1\), \(U^*U=I\), and \(U^*M_{D_i}U=M_{f_i}\). These are exact equalities on full Hilbert spaces. Thus as soon as
\[
                             P_s=U K_s U^*                      \tag{BJ14}
\]
has nonnegative entries, it is stochastic, stationary, reversible, positive semidefinite and commuting in \(s\). Inserting \(U^*M_{D_i}U=M_{f_i}\) successively gives all words including the first and last letters. No claim about intertwining multiplication before the intervening heat is needed.

### 8.2. One tail site per eigenfunction per letter

Choose a fixed \(A_0>4\) and a large finite initial index \(J\). In each letter space use tail masses
\[
       q_j=(1+j)^{A_0} e^{-\tau\lambda_{j-1}},\quad j>J,\qquad
       T_j=\sum_{l\ge j}q_l,\qquad \eta=T_{J+1}.
\]
The remaining head mass \(1-\eta\) is positive for \(J\) large. On that finite head use a positive cubature for \(\mu_i\) integrating all products of the \(\phi_j,\ j\le J\), including their means. This exists by the finite convex hull argument on the compact source. For their span, put
\[
    U_i g(x)=
    \begin{cases}
       \mu_i(g)+(1-\eta)^{-1/2}\big(g(z_x)-\mu_i(g)\big)
                                        & x\text{ a head node},\\
       \mu_i(g)                         & x\text{ a tail node}.
    \end{cases}                                                    \tag{BJ15}
\]
Use head node masses \((1-\eta)\) times the cubature weights. This prescription is isometric, also when the restricted functions have linear relations, by exact second moments.

Orthogonalize subsequent \(\phi_j\) in increasing index order under \(\mu_i\), appending a vector only for a nonzero residual. This gives a total system: if a function in \(L^2(\mu_i)\) annihilates all the restrictions, its product by \(f_i\) lies in \(L^2(\mu)\) and annihilates the original basis. Send the unit residual at index \(j>J\) to the following contrast, zero on the head and at earlier nodes:
\[
       u_j(j)=\sqrt{\frac{T_{j+1}}{q_j T_j}},\qquad
       u_j(l)=-\sqrt{\frac{q_j}{T_{j+1}T_j}}\quad(l>j).
\]
It has zero mean and norm one; each earlier contrast is constant on its support. These vectors are mutually orthogonal and orthogonal to (BJ15). Use no contrast on a skipped residual, still retaining its site. The use of a cumulative tail in this formula, and the previous energy in \(q_j\), gives
\[
                 \|u_j\|_\infty\le C(1+j)^{-A_0/2}
                                              e^{\tau\lambda_j/2}.
\]
Indeed the two bounds are \(q_j^{-1/2}\) and \(T_{j+1}^{-1/2}\), with \(T_{j+1}\ge q_{j+1}\). This avoids a factor two in the number of tail sites.

### 8.3. Uniform positivity

At a head node (BJ15) is integration against a signed unit-mass measure within \(O(\eta)\) in total variation of a point mass. On the tail it is integration against \(\mu_i\). Consequently the first \(J\) terms of the transition density
\[
               \sum_{n\ge1}e^{-s\lambda_n}
                              (U\phi_n)(x)(U\phi_n)(y)
\]
are uniformly bounded and bounded away from zero for all sufficiently large \(J\). Indeed the ambient heat expansion converges uniformly absolutely for \(s\ge\tau\), its kernel has a common positive lower bound by its value at \(\tau\) and the semigroup, and all the signed measures in question have uniformly bounded norm.

For the rest, the norms of the original restrictions in \(L^2(\mu_i)\) are bounded by \(p_i^{-1/2}\). Evaluation of the orthogonal projection to the head has sup norm \(O((1+J)^{C_0})\) if the likelihoods are strictly interior, by spectral estimates on that finite space. More generally **no such conditioning of the head is needed**: each head cubature atom can instead be chosen with a controlled evaluation functional on the restricted space. We give the precise unrestricted version in the next paragraph. For the strictly interior case just noted, Cauchy–Schwarz on the tail coefficients yields
\[
 \sup_x\sum_{n>J}e^{-\tau\lambda_n}|U\phi_n(x)|^2
 \ \le\
 C(1+J)^{2C_0}\sum_{n>J}e^{-\tau\lambda_n}
 +C\sum_{j>J}(1+j)^{-A_0}
                 \sum_{n\ge j}e^{-\tau(\lambda_n-\lambda_j)} .
\]
The last inner sum is \(O(1+j)\) by Weyl counting: take a large fixed multiple of \(j\), beyond which \(\lambda_n\ge2\lambda_j\). The right side tends to zero. Hence all remaining density terms together are uniformly small by Cauchy–Schwarz.

For arbitrary positive means choose \(\delta>0\) and a set of fixed positive volume on which \(f_i\ge\delta\). A unit vector in the head for the \(\mu_i\)-norm is uniformly bounded on a subset of this set of at least half its volume by the integral bound. The measurable-set spectral inequality of BM §9.1 gives a global supremum bound \(C\exp(C\sqrt{\lambda_J})\) for each such vector, uniformly in the subset. Use the ordinary smooth lift in the indicated orbifold case. Thus ordinary cubature nodes in (BJ15) already give the required bound, with \(C e^{C\sqrt{\lambda_J}}\) in place of the polynomial factor. This is still absorbed by the exponential heat tail. All steps in (BJ14) now have the stated strict two-sided density bounds.

The head index and its cubature are fixed before considering the tail. Weyl counting gives
\[
             -\log(p_i q_j)\sim \tau V_X^{-2/d} j^{2/d}.
\]
There are \(b\) lists and finitely many extra nodes. Counting by this equivalent gives the rearranged single-mass constant in (BJ13), and summation gives the same constant for the tail, by comparison with \(\exp(-c j^{2/d})\) on either side of the limiting \(c\). This proves the construction.

### 8.4. Exact lower bound in the same class

For an arbitrary reversible realization of the word law with deterministic letters, use the isometry \(J\) of BR, now with the convention \(F=JB\) for strictly future columns. A one-tick displacement or insertion of the letter at the omitted state gives
\[
                P J=J K,\qquad J^* M_{D_i} J=M_{f_i}.
\]
For the first identity one can prepend a blank to a future column and use density. The second follows by pairing a reversed past column and a future column with that intervening letter. Thus \(P\) reduces the isometric image. If \(P\ge0\) as a Hilbert-space operator it dominates \(J K J^*\). For any site \(x\), let \(h_x=J^*(\mathbf1_x/\sqrt{\pi_x})\), so for the first \(l\) continuum eigenfunctions,
\[
          e^{-\tau\lambda_l}\|\Pi_l h_x\|^2\le P(x,x)
                                                 \le C\pi_x .     \tag{BJ16}
\]
The second inequality uses only the diagonal bound. In any set of \(m\) sites some letter \(i\) occupies at most \(\lfloor m/b\rfloor\) of them. Take \(l=\lfloor m/b\rfloor+1\) and a unit \(v\) in the first \(l\) continuum directions orthogonal to their \(h_x\). If \(f_i\ge\epsilon>0\) then
\[
            \epsilon\le\langle v,M_{f_i}v\rangle
                 \le \sum_{x\text{ outside the set}}\|\Pi_l h_x\|^2
                 \le C e^{\tau\lambda_l}\pi(\text{outside}).
\]
This proves optimality. The strict likelihood lower bound can be removed whenever multiplication by \(f_i\) has minimum quadratic value \(e^{-o(\lambda_l)}\) on the low space. In fact that holds for every positive-mean likelihood here: the same measurable-set estimate on the subset where \(f_i\ge\delta\) yields a lower value \(c e^{-C\sqrt{\lambda_l}}\) for an ambient unit vector. Thus the leading lower coefficient also holds without strict interiority, provided the continuum is cyclic.

The assumptions in the optimum have distinct roles. With non-deterministic site likelihoods use just the blank and \(l=m+1\) in this argument, giving the upper decay coefficient \(\tau V_X^{-2/d}\) under the same diagonal domination. For reversible \(P\) without positive semidefiniteness, a bounded upper density gives \((P^2)(x,x)\le C\pi_x\) and the same argument with \(2\tau\). The construction in BS has dense support and is consistent with the opposite obstruction of BR.

## 9. A sharp sample exponent for **stationary** approximations

The next two results distinguish deterministic from stochastic site emissions. In both, the data consist of **one stationary observed string**, not independent repetitions of a two-half experiment. The alternative can have arbitrary dependence time, can be nonreversible and need not satisfy a transition-density bound. The hard approximants we construct are reversible with strictly positive transition densities relative to their stationary distributions, uniformly bounded above and below. They have positive semidefinite transitions.

Use the generic observations of BP or BM at one fixed positive tick, and assume strict interiority of the likelihoods. Write
\[
     C=c_{d,b}V_X^{-2/d},\qquad
     C_{\rm site}=2 C b^{-2/d},\qquad
     C_{\rm edge}=2 C-\tau V_X^{-2/d}.                          \tag{BJ17}
\]
For a torus write \(V_X=V_Q\). Let \(N^{\rm det}_m\) be the least observed string length admitting a test with errors at most \(1/3\) between the specified target and **all** stationary hidden Markov models of at most \(m\) states with deterministic site letters. Let \(N^{\rm st}_m\) instead allow arbitrary stochastic site emissions.

**Theorem BD.** Under these assumptions,
\[
                  \log N^{\rm det}_m\sim 2 C_{\rm site}m^{2/d}.
                                                                    \tag{BJ18}
\]
**Theorem BB.** In the binary case \(b=2\),
\[
                  \log N^{\rm st}_m\sim 2 C_{\rm edge}m^{2/d}.
                                                                    \tag{BJ19}
\]
The upper testing bound with \(C_{\rm edge}\) holds for every \(b\). At any \(b\) the best stationary deterministic approximation in relative entropy rate has logarithmic error \(-(2C_{\rm site}+o(1))m^{2/d}\). In the binary stochastic case replace \(C_{\rm site}\) by \(C_{\rm edge}\). One may use either orientation of relative entropy, and liminf or limsup rate, with no assumption of existence of the alternative's rate. The proofs follow in §§9–13.

### 9.1. A finite empirical test without alternative mixing

For deterministic emissions record two length-\(L\) halves **and the intervening letter**. The unnormalized matrix with middle letter \(i\) in the target represents \(B^*M_{f_i} B\). In a competing model the matrix has rank at most the number of hidden sites emitting \(i\), so some \(i\) has rank at most \(\lfloor m/b\rfloor\). This holds also for unequal initial laws on the competing hidden states, by cutting at the middle hidden state. Use the inverse tests of BP14, or the leading-only version of BP3 and BM with an arbitrarily small relative length loss. In a real frequency window of dimension \(j>\lfloor m/b\rfloor\) just above that threshold the target matrix on these tests is bounded below by
\[
            (\min f_i)\, (B G_R)^* B G_R\ \succeq\
                                               (\min f_i) I.
\]
The change caused by a total variation error \(\Delta\) on the observed block is at most \(2\Delta\|G_R\|_{2\to\infty}^2\) in matrix norm, by testing pairs of unit linear combinations. Restricting to the first \(j\) directions suffices even at a repeated spectral threshold. Thus the target block distribution has distance at least
\[
                       \exp[-(C_{\rm site}+o(1))m^{2/d}]        \tag{BJ20}
\]
from every such competing block distribution. A common \(L=O(\log m)\) suffices. Whenever using a leading-only estimate with fixed relative slack, interpret the \(o(1)\) in exponential statements by first proving each fixed slack and then decreasing it.

For stochastic emissions record two consecutive halves with **no omitted tick**. Place an unobserved intermediate heat state at half a tick between them on the continuum. Write \(B_{1/2}\) for its future column operator, so \(B=K^{1/2} B_{1/2}\). The target matrix is \(B_{1/2}^* B_{1/2}\); any competing block has rank at most \(m\) by a single hidden cut. A projected right inverse on \(P_R\) is \(G_R K^{1/2}\). Its log norm has the improved bound
\[
       \log\|G_R K^{1/2}\|_{2\to\infty}
                  \le (c_{d,b}-\tfrac12\tau+o(1))R^2 .
\]
Indeed \(G_R\) in BP8 has the final right factor \(K^{-1}|_{P_R}\). The last inverse heat cost therefore decreases from \(\tau R^2\) to \(\tfrac12\tau R^2\), while all earlier estimates stay unchanged. This also applies in the smooth model. With \(j=m+1\) this gives (BJ20) with \(C_{\rm edge}\) in place of \(C_{\rm site}\).

Now fix either finite block and let \(\Delta_m\) denote its lower separation just proved. Form the empirical frequency vector on disjoint consecutive such blocks. Under **any fixed competing model**, each conditional probability vector for the next block given previous blocks is the law of this same Markov model started at a random distribution on its \(m\) states. Its average over the successive conditional probability vectors, even pathwise, is again the block law from that model for the averaged initial distribution. Hence it is still at least \(\Delta_m\) from the target. There is no assertion that an arbitrary convex combination over different transition matrices preserves rank.

If the table has \(J_m\) cells, the expected total variation between empirical frequencies on \(T\) blocks and this average of conditional probability vectors is at most \(\tfrac12\sqrt{J_m/T}\). Indeed the errors are martingale differences and the sum of their coordinate variances per block is at most one. For the target, use its uniform heat mixing, or the following common procedure: leave a gap of \(O(1+\log(1/\Delta_m))\) unrecorded positions before each recorded block. Choose the constant so that under the target all conditional block laws are within \(\Delta_m/4\) of the stationary block law. This follows by the positive lower bound of the heat kernel, by splitting off a fixed fraction of the stationary distribution at each unobserved tick. Under the alternative the gap only changes the random starting law. The same martingale bound applies to both. Testing empirical distance from the known target at \(\Delta_m/2\) now suffices with \(T=O(J_m/\Delta_m^2)\) by Markov's inequality. Both the gap and \(J_m\) are polynomially bounded in \(m\). This proves the upper bounds on the log sample lengths.

For relative entropy, the conditional laws of the recorded blocks have distance at least \(3\Delta_m/4\) on every common history, by the same gaps. The chain rule and the elementary Pinsker inequality in either direction give a lower bound on the rate of order \(\Delta_m^2\) divided by the block-plus-gap length, using marginalization first. Singularities of the competing measures only make the corresponding relative entropy infinite when the relevant absolute continuity fails.

## 10. Compressing with the predictive directions

The heat eigenbasis alone would lose the sharp constants in these stationary problems. Instead keep a slowly growing number of its low directions for positivity and use predictive directions to control repeated observation errors.

### 10.1. Uniform tails from one end

For either \(s=1\) or \(s=1/2\), put \(B_s=K^s\widetilde B\), where \(\widetilde B\) conditions at the first observed state. The singular values have logarithms
\[
              -\log s_j(B_s)\sim
                      C_s j^{2/d},\qquad
              C_s=(c_{d,b}-(1-s)\tau)V_X^{-2/d}.               \tag{BJ21}
\]
The lower singular-value estimate follows from the last-step inverse saving of §9.1. For the cumulative opposite estimate factor \(B_s=K^s M B^{\oplus b} S\) in BP10. The two cumulative constants, before the Weyl factor and the common summation denominator, are \(s\tau\) and \(b^{-2/d} c_{d,b}\), whose sum is \(c_{d,b}-(1-s)\tau\). The same monotone difference quotient gives (BJ21).

The uniform estimate BP11 transfers to \(B_{1/2}\) directly. Conditional on the first letter \(i\), the adjoint value is \(B^*(f_i K^{1/2}v)/q_i\); the sum of the squared norms of the numerators divided in the integral by \(q_i\) is \(\|B_{1/2}^*v\|_2^2\). Apply BP11 to the numerators. For \(0<x\le h\le M\), \(x(1+\log(M/x))^\gamma\le C_\gamma h(1+\log(M/h))^\gamma\), by writing \(x/h=e^{-z}\). This gives BP11 at the half-tick as well. Consequently for the span of the first \(r\) **left** singular vectors of \(B_s\), enlarged by any extra directions and with orthogonal projection \(P\),
\[
   \sup_{w}
       \frac{\|(I-P)B_s\mathbf1_{[w]}\|_2}{\Pr[w]}
                     \le\exp[-(C_s+o(1))r^{2/d}]=:\eta_r .     \tag{BJ22}
\]
Indeed in the unaugmented basis each coefficient is bounded by \(\Pr[w]\) times its singular value with only a polynomial logarithmic factor. Sum the squares using (BJ21). The supremum includes words of arbitrary length, and also reversed prefixes by reversibility of the target.

### 10.2. Compress at sites or edges

Fix \(\ell=\lceil(\log(2+r))^{d+1}\rceil\), with the initial \(\ell\) heat modes always retained. Thus \(e^{-c\lambda_\ell}\) decays faster than every negative power of \(r\), while \(\ell^2=o(r)\).

* **Sites.** Use \(s=1\), let \(E\) be the enlarged \(B\)-space of dimension at most \(r+\ell\), and let \(P_i\) project to \(E\) in \(L^2(\mu_i)\). Replace each multiplication \(M_i\) in a scalar word by \(M_i P_i=M_i-C_i\). In the original probability space \(C_i\) is symmetric and positive semidefinite with norm at most one, kills the initial heat modes, and
\[
        \|C_i^{1/2}a\|_2^2=p_i\|(I-P_i)a\|_{L^2(\mu_i)}^2
                                 \le \|(I-P_E)a\|_2^2 .
\]
  Here \(P_E\) denotes the ordinary \(L^2(\mu)\) projection. Consequently (BJ22) applies on both sides of an insertion of \(C_i\).
* **Edges.** Use \(s=1/2\), let \(E\) be the corresponding enlarged space and \(P=P_E\). Replace the heat in every observed gap by
\[
                    K'=K^{1/2}P K^{1/2}.
\]
  The error in an edge is \(K-K'=K^{1/2}(I-P)K^{1/2}\). Each adjoining half-word at such a cut is exactly a \(B_{1/2}\) column. The initial heat space is unchanged and the remaining operator norm is at most \(e^{-\tau\lambda_\ell}\). The rank is at most \(r+\ell\), and \(K'1=1\). The subsequent finite construction will implement this compression, without needing a continuous assignment of the eigenvectors of \(K'\).

### 10.3. Repeated insertions retain the squared predictive error

For either compression, denote the resulting scalar probability of a word \(w\) of length \(L\) by \(p'(w)\) and its target value by \(p(w)\). The following relative estimate holds uniformly for lengths bounded by any fixed power of \(r\):
\[
                \left|\frac{p'(w)}{p(w)}-1\right|
                    \le C L\,\eta_r^2
                         (1+C e^{-c\lambda_\ell})^L .            \tag{BJ23}
\]
Constants can be enlarged independently of \(L,r\). To see this, expand the product over nonempty sets of error sites or error edges, and split each error into the two factors in §10.2. The two exterior portions are bounded in \(L^2\) by their isolated word probabilities times \(\eta_r\), by (BJ22). For the site version an empty outside segment costs zero when it abuts an error, since constants were retained.

An internal segment between two errors costs operator norm at most its isolated word probability times \(C e^{-c\lambda_\ell}\). In the site version the internal form is \(C_i^{1/2} K M_{w_1}K\cdots M_{w_a}K C_j^{1/2}\). Split off the two exterior half heats, each gaining \(e^{-\tau\lambda_\ell/2}\) against its error factor. The middle kernel with the remaining positive boundary heats is bounded by a fixed constant times the isolated word probability: bound the boundary heat densities by their suprema and integrate everything between them. For \(a=0\) split the single heat directly. In the edge case use the two exterior quarter heats against \(I-P\), leaving again two strictly positive boundary times. There is at least one letter between different edge errors.

Finally the product of isolated segment probabilities is at most \(C^k p(w)\) for \(k\) insertions. Insert back each missing site probability, bounded below by a fixed positive number, and each missing join, using the minimum of the heat density. This comparison needs only the positive letter means and the heat lower bound. Summing over the subsets, with the first insertion costing \(\eta_r^2\) and every additional one the small heat tail, proves (BJ23). In particular the logarithmic error exponent for any polynomial-size word is \(2C_s\), including the repeated-switch case. The polynomial logarithmic-sized initial heat space is what prevents the constants for many internal segments from spoiling the square.

## 11. Realizing the compressed site model

For each letter take the space \(E\) of §10.2 with its \(\mu_i\) inner product. Use the fixed head index \(J\) and the positive cubature rule of BS, requiring \(r\) large enough that \(\ell\ge J\). Retain **only** a finite number of the contrast slots in each letter. More explicitly, order the candidates \(P_i\phi_n\) by \(n=1,2,\dots\). Their span is the entire finite-dimensional space, and the first \(J\) are exactly the original heat functions. Orthogonalize after the first \(J\) functions, omitting every zero residual. Number the successive nonzero residuals by \(j=J+1,\ldots,D_i\), relabeling consecutively, so \(D_i\le r+\ell\) and the contrast index never exceeds the original \(n\). Use the corresponding masses \(q_j\) of BS through \(D_i\), and combine all remaining tail mass into one last atom. The contrast formulas then have exactly the same denominators and bounds. The norms of \(P_i\phi_n\) in \(L^2(\mu_i)\) are at most \(p_i^{-1/2}\). Thus the uniform high-tail estimate of BS remains true because each expansion up to original index \(n\) uses only contrasts numbered at most \(n\).

Let \(U_i\) now be these finite isometries, and let \(Wg\) have components \(U_i P_i g\) in the disjoint union with weights \(p_i\rho_i\). Then
\[
        W^*M_{D_i}W=M_i P_i,\qquad
             W1=1,\quad W^*1=1,\qquad \|W\|\le1 ,
\]
where \(D_i\) in the multiplication denotes the indicator of the \(i\)-th group of sites. The transition \(W K W^*\) is stochastic and has uniform positive lower and upper densities by the preceding calculation, with no dependence on \(r\). It is reversible and positive semidefinite. The word expansion gives exactly the site compression of §10.2. The total count is at most \(b(r+\ell)+O(1)\). Thus one may take \(r=(1-o(1))m/b\) with at most \(m\) deterministic-emission states. This proves the required positive realization for BD.

## 12. A binary dilation with nearly one state per direction

For stochastic binary emissions a factor two in state count would change the leading constant. This section removes that factor. The first lemma is finite-dimensional and uniform even when arbitrarily many eigenvalues approach one another.

### 12.1. A buffered diagonalization of a single positive contraction

Fix \(0<\delta<1/2\), let \(c=\delta/4\), and fix any positive integer \(k\). For every real symmetric \(q\times q\) matrix \(T\) with spectrum in \([\delta,1-\delta]\), there are an isometry \(V:\mathbb R^q\to\mathbb R^s\), a diagonal \(D\) with entries in \([0,1]\) and a unit column \(a\) such that
\[
  V^* D V=T,\qquad V^* a=V^*D a=0,\qquad a^tDa=c,\qquad
        \min_j a_j\ge c_k(1+q)^{-1/2},\qquad
        s\le (1+2/k)q+C_k .                                    \tag{BJ24}
\]
The constants may depend on \(\delta,k\). We first work in an eigenbasis of \(T\).

Partition the eigenvalues into blocks of \(k\), with only boundedly many residual singletons. Each block can be chosen either constant or with one auxiliary reference \(\mu_0\in[\delta,1-\delta]\) such that the \(k\) values \(\mu_j=\mu_0+z_j\) have nonzero displacements of one sign with \(|z_{j+1}|\ge2|z_j|\). To prove this, if some value repeats at least \(k\) times, take a constant block. Otherwise sufficiently many values give a sufficiently long list of distinct values. Color every increasing triple according as its second gap is at least its first or smaller. The finite two-color Ramsey theorem for triples gives \(k+1\) ordered values of one color. In the first case take the least as reference and the remaining values in increasing order: apply the color property to each triple comprising the reference and two consecutive later values. In the other case reverse order and take the greatest as reference. Only the \(k\) selected eigenvalues are removed; the reference need not be consumed. Repeat while possible. For completeness the finite Ramsey input follows by the infinite subsequence proof and compactness: select successive first elements, passing at each stage to a subsequence on which pairs with that first element have one color by the analogous argument for pairs. An infinite same-color set of first elements then suffices. Failure of any finite threshold would give an infinite countercoloring by diagonal selection on initial finite lists.

For a nonconstant block consider the real symmetric matrix on two extra coordinates and the \(k\) high coordinates
\[
      H=\begin{pmatrix}
          c&g&0\\
          g&\displaystyle\mu_0+\frac{g^2}{c-\mu_0}
                        +\epsilon^2\sum_j z_j&\epsilon z^t\\
          0&\epsilon z&\operatorname{diag}(\mu_j)
        \end{pmatrix}.
\]
Choose \(g,\epsilon>0\) small depending only on \(\delta,k\), so that its difference from \(\operatorname{diag}(c,\mu_0,\mu_1,\ldots,\mu_k)\) has norm \(<\delta/8\). In particular its eigenvalues are in \([0,1]\). Diagonalize it, taking the images of the last \(k\) coordinates for \(V\) and of the first for \(a\). All algebraic requirements in (BJ24) hold on the block. We show that every normalized eigenvector has first component bounded away from zero in absolute value; orient the signs to make it positive.

The single eigenvalue within \(\delta/8\) of \(c\) has this property by solving the remaining block equation, whose coefficient is uniformly invertible there. Every other eigenvalue \(x\) is at distance at least \(\delta/2\) from \(c\). If its middle eigenvector entry is \(y\), the first equals \(-g y/(c-x)\) and the last entries equal \(-\epsilon z_j y/(\mu_j-x)\). None of \(\mu_j\) is an eigenvalue because the displacements are distinct and nonzero and the middle coupling would force every component to vanish. Put \(t=x-\mu_0\). If \(t=0\) all the last ratios \(z_j/(z_j-t)\) are one. Otherwise the middle equation, using the specific diagonal correction in \(H\), gives
\[
                   1+\frac{g^2}{(c-\mu_0)(c-x)}
                         +\epsilon^2\sum_j\frac{z_j}{z_j-t}=0.
\]
At most one fraction has absolute value greater than four, since the open relative quarters about the \(z_j\) are disjoint. The equation bounds that one as well by a constant depending only on \(\delta,k,g,\epsilon\). Thus normalization bounds \(|y|\) below and so bounds the first component below as claimed. This includes arbitrarily small or badly separated absolute displacements.

For a constant block with eigenvalue \(\mu\), take \(k+1\) coordinates with diagonal value \(\mu\) and one with value \(c/(2(1-p))\), \(p=c/(2\mu)\). Put equal positive components of \(a\) on the first group with total squared mass \(p\), and the remaining positive component on the last coordinate. Take the high columns as an orthonormal basis of the first group orthogonal to its constant direction. This also works for singletons. Stack the blocks and divide the concatenated \(a\) by the square root of the number of blocks, leaving \(V\) block diagonal. The state count and lower bound follow. The empty case uses one coordinate with diagonal \(c\). This proves (BJ24).

### 12.2. A positive finite-state realization of the edge compression

Return to \(b=2\). Let \(F=\operatorname{ran}K'\) for the edge compression of §10.2. It contains the first \(\ell\) heat modes and has dimension at most \(r+\ell\). Split \(F=F_0\oplus F_1\) with \(F_0\) those \(\ell\) modes, using \(e\) for the unit coordinate in \(F_0\). Denote the two compressed multiplications by
\[
           Q_i=P_F M_i|_F=
             \begin{pmatrix} A_i&B_i\\ B_i^*&C_i\end{pmatrix},
                 \qquad Q_1+Q_2=I,\quad Q_i\ge 2\delta I
\]
for a fixed \(0<\delta<1/2\) small enough by strict interiority. In the following \(k\) is fixed. Let \(c_1=c=\delta/4,\ c_2=1-c\), and \(\epsilon_\ell=\ell^{-C_*}\) for a sufficiently large fixed exponent. Define
\[
  \widetilde A_i=A_i-\epsilon_\ell c_i ee^t,\qquad
  S_i=C_i-B_i^*\widetilde A_i^{-1}B_i,\qquad S=S_1+S_2.
\]
For large \(r\) the matrix formed by replacing \(A_i\) with \(\widetilde A_i\) is at least \(\delta I\), hence \(S_i\ge\delta I\) by minimizing over the low variable. Also \(S\le I\). Consequently \(T=S^{-1/2}S_1 S^{-1/2}\) has spectrum in \([\delta,1-\delta]\).

For each \(i\) use a finite positive cubature for \(f_i\mu\) on the products of the \(\ell\) low modes, of size at most \(1+\ell(\ell+1)/2\). Let \(L_i\) have as rows the vectors of low evaluations scaled by the square roots of the corresponding masses. Thus \(L_i^*L_i=A_i\). Put
\[
        \widetilde L_i=L_i A_i^{-1/2}\widetilde A_i^{1/2},
              \qquad W_i=(\widetilde L_i,\
                                \widetilde L_i\widetilde A_i^{-1}B_i).
\]
These rows carry the deterministic label \(i\). Their total Gram matrix is
\[
          W_i^*W_i=
             \begin{pmatrix}\widetilde A_i&B_i\\
                     B_i^*&B_i^*\widetilde A_i^{-1}B_i\end{pmatrix}.
\]
Use (BJ24) for \(T\) on \(F_1\), adding the rows
\[
                       W_*=(\sqrt{\epsilon_\ell}\,a e^t,\ V S^{1/2})
\]
with first-letter probabilities given by the diagonal of \(D\) and second-letter probabilities by \(1-D\). In particular their weighted cross Grams are zero for both letters. The combined row matrix \(W\) is an isometry and satisfies
\[
                    W^*D_i W=Q_i
\]
for the full diagonal site probability matrices. The low reserved Grams are exactly supplied by the first column of \(W_*\); the two high residual Grams are \(S_1,S_2\). The total number of rows is at most \((1+2/k)(r+\ell)+O(\ell^2)+O_k(1)\).

Write \(w_j\) for the rows and \(d_j=\langle w_j,1\rangle\). All \(d_j>0\) for sufficiently large \(r\). In the \(W_*\) group this follows from (BJ24), with \(d_j\ge c_k\sqrt{\epsilon_\ell/(1+r+\ell)}\). For the cubature nodes, after division by the square root of the node mass, the low row is the low evaluation vector perturbed in norm by \(O(\epsilon_\ell)\) times its norm. Indeed the square roots of positive matrices with spectra uniformly away from zero differ by at most a constant times their operator norm difference; the equation \(\sqrt A X+X\sqrt B=A-B\) for \(X=\sqrt A-\sqrt B\) gives this by integrating the two exponential semigroups. The evaluation vectors have norms bounded by a fixed power of \(\ell\) by smooth eigenfunction estimates. Thus the normalized constant entry tends uniformly to one if \(C_*\) is sufficiently large. After division by \(d_j\), the full row has size at most polynomial in \(\ell\) at these head sites, independently of how small their cubature masses are.

Give site \(j\) stationary weight \(d_j^2\), and use transition density relative to these masses
\[
                      k_{jk}=\frac{\langle w_j,K'w_k\rangle}{d_jd_k}.
\]
The notation here identifies rows with their transposes. Its low contribution at two head sites differs uniformly by \(o(1)\) from the first \(\ell\) terms of the true heat kernel, by the preceding estimate with \(C_*\) large enough. If either site is in the extra group the low contribution is exactly one. The high term is bounded by \(e^{-\tau\lambda_\ell}\) times the product of the normalized row norms, hence is uniformly \(o(1)\) even using the bound \(O_k(\sqrt{(1+r+\ell)/\epsilon_\ell})\) on each extra row. The two summands have no cross term because the initial heat modes reduce \(K'\). This proves strictly positive uniform lower and upper density bounds. The transition is stochastic since \(K'1=1\) and \(W^*W=I\). It is reversible and positive semidefinite by its matrix form. Successive insertion of the two compressed marks reproduces exactly the \(K'\)-word probabilities. For each fixed \(k\) one may therefore use \(r=(1+2/k)^{-1}m-o(m)\) with at most \(m\) states, then let \(k\) increase in the limiting exponent. No choice of the eigenbasis as a continuous function of parameters is required.

## 13. From short relative errors to a whole trajectory

For completeness, if a transition density relative to its stationary measure is between constants \(c_0,C_0>0\), the effect of histories older than \(j\) recorded letters on the next prediction is \(O(\theta^j)\) uniformly in the observed string, for some \(\theta<1\). This applies even to deterministic emissions with positive letter means. Indeed condition on the common string of \(j\) recent observations. At each step the conditional transition from a state \(x\) to \(y\) is proportional to
\[
                       k(x,y) f_i(y) h_{\rm rem}(y)\,d\pi(y),
\]
where \(h_{\rm rem}\) is the likelihood of the remaining fixed string, independent of \(x\). Its normalizing denominator is at most \(C_0\int f_i h_{\rm rem}\,d\pi\). Thus it dominates \(c_0/C_0\) times one probability law independent of \(x\). The initial mixing law can be reweighted by the entire string, but these subsequent conditional kernels still contract total variation by \(1-c_0/C_0\) apiece. A final ordinary prediction is a contraction as well. All next probabilities have a fixed positive lower bound by the transition minimum and the stationary letter means. These means are exactly preserved by both finite constructions.

Use the preceding estimate for target and approximant, with constants independent of \(r\) for each fixed \(k\) in the binary construction. Truncate a history to length \(L=\lceil C_6 r^{2/d}\rceil\) with \(C_6\) sufficiently large. The loss of both remote pasts is below \(e^{-3C_s r^{2/d}}\). Compare conditional probabilities on the shorter histories by taking ratios of (BJ23) for a word and its one-letter extension. This also works directly for all histories of length below \(L\). We obtain a uniform difference at most
\[
                          \exp[-(2C_s+o(1))r^{2/d}] .             \tag{BJ25}
\]
Since the conditional probabilities are uniformly bounded below, their relative entropies in either direction are at most a constant times the square of this difference, by \(\log t\le t-1\). The chain rule then bounds the relative entropy of a string of arbitrary length \(N\) in either direction by
\[
                          N\exp[-(4C_s+o(1))r^{2/d}].
\]
For deterministic emissions use \(r=(1-o(1))m/b\). For binary stochastic emissions use the fixed-\(k\) count in §12.2, then let \(k\) increase. Pinsker's inequality rules out fixed-error tests below the stated logarithmic sample exponents, even on the whole observed trajectory. Together with the empirical upper tests and rate lower bounds of §9.1 this proves BD and BB, including the relative entropy assertions. \(\square\)

For a binary likelihood, at dimension four put \(t=2^{-1/2}\). In units \(\tau V_X^{-1/2}\) the two probability-error coefficients are \(2t/(1-t)\) for deterministic site letters and \((1+t)/(1-t)\) for stochastic site emissions. The latter exceeds the former by exactly one in these units. The corresponding single-record log sample exponents are twice these values times \(\tau V_X^{-1/2}\sqrt m\). This distinction is specific to what a state is allowed to emit. The comparison in BP17 with independent copies of one cut is a separate experiment.

## 14. In the generic model even stochastic sites have the same optimal stationary tail

The deterministic-letter qualification in the sharp lower estimate of §8 can be removed for the random observations of BP and BM. This is a different conclusion from the finite-approximation improvement for binary stochastic letters: a single exact infinite representation must support all frequencies at once.

**Theorem BTail.** For the random models of BP or BM, almost surely every exact reversible hidden model with arbitrary site likelihoods, a positive semidefinite tick and \(P(x,x)\le C\pi_x\) obeys
\[
          \limsup_{m\to\infty}\frac{\log(1/\pi_{\rm tail}(m))}{m^{2/d}}
                        \le \frac{\tau}{(b V_X)^{2/d}} .         \tag{BJ26}
\]
This is attained by the exact construction BS, even with deterministic emissions. In particular the largest achievable exponent and coefficient in this class are fixed by the predictive law and alphabet: the count in BP1 identifies \(d\) and \(V_X\tau^{-d/2}\), which suffice to evaluate the right side. No separate calibration of the clock is necessary.

**Proof.** Use the reverse aspect ratio in the multiplication test. Fix \(\kappa>b^{1/d}\), write \(E=P_R H\), \(F=(P_{\kappa R}-P_R)H\). Almost surely the map
\[
       E^{b-1}\longrightarrow F,\qquad
             (v_i)\longmapsto P_F\sum_i a_i v_i
\]
has smallest singular value at least \(\exp(-C R^\nu)\) for all large \(R\). Indeed at any fixed unit input the covariance tested against a unit \(w\in F\) is at least \(\exp(-C R^\nu)\) by the same estimate on the products \(wv_i\) as in BP4. They have zero mean and the independent variations add their variances. Now \(\dim F\) exceeds the input dimension by a positive fraction, so the same small-ball, net and summable-projection argument applies with the reversed aspect ratio. Include the blank in \(E\), which adds no output in \(F\). Bounding the nonblank inputs first by the high output and then the blank by the full output and the bounded multipliers yields
\[
       \left\|\sum_{i=1}^b f_i v_i\right\|_2
                       \ge e^{-C'R^\nu}
                                \left(\sum_i\|v_i\|_2^2\right)^{1/2}
                              \qquad(v_i\in E) .                \tag{BJ27}
\]
Here we changed to the actual likelihood basis by a fixed invertible matrix. This conclusion is simultaneous over the spanning conversions in BP. No strict interior assumption is needed for this estimate.

Use the isometry and compression identities of §8.4 with the actual diagonal likelihoods \(D_i\), not necessarily projections. On a set \(S\) of \(m<b\dim E\) heavy sites the map
\[
               (v_i)\longmapsto
                     \left.\sum_i M_{D_i} J v_i\right|_S
\]
has a unit kernel vector. On the entire site space its output norm is at least \(e^{-C'R^\nu}\) by projecting with \(J^*\) and using (BJ27). On the complement of \(S\) its squared norm is at most \(\sum_{x\notin S}\|P_E h_x\|^2\), since \(\sum_i D_i(x)^2\le1\). Apply (BJ16) to obtain
\[
                       \pi_{\rm tail}(m)\ge
                        C^{-1}\exp(-\tau R^2-2C'R^\nu).
\]
Taking \(R\) at the first spectral cutoff with \(b\dim E>m\), Weyl counting and \(\nu<2\) prove (BJ26). \(\square\)

Without the diagonal bound the proof still gives a local trace obstruction: the sum of \(P(x,x)\) outside any such \(m\) sites must be at least \(\exp(-\tau R^2-2C'R^\nu)\). The comparison with stationary mass uses precisely the additional diagonal condition.

## 15. No null directions on the history space

The reverse-aspect estimate also strengthens the intrinsic reconstruction. Almost surely in these same models,
\[
                     \ker B=0,\qquad \ker B^*=0 .               \tag{BJ28}
\]
In fact the observation likelihoods are linearly independent even with coefficients in \(\operatorname{ran}K\). If \(\sum_i f_i K v_i=0\), truncating each coefficient to \(P_R\) leaves a residual of norm \(O(e^{-\tau R^2})\) for fixed \(v_i\). Inequality (BJ27) forces \(\|P_R K v_i\|\to0\) for each \(i\), since \(\nu<2\). Thus all \(v_i\) are zero.

Now if \(Bg=0\), the first-symbol equation and injectivity of the heat imply \(\sum_i f_i B(g(i\cdot))=0\). Each coefficient belongs to \(\operatorname{ran}K\), so all vanish. Iterating gives \(\int g(wy)\,d\nu_+(y)=0\) for every finite prefix \(w\). These substitutions are legitimate on \(L^2\): conditioned on any finite prefix the remaining half has density relative to \(\nu_+\) bounded above and below by the heat bounds uniformly in the prefix, by the next transition. Let \(g_n\) be the conditional expectation of \(g\) on its first \(n\) symbols. On each prefix of that length the squared error under the unconditioned tail law is at least the squared constant \(|g_n(w)|^2\). Using the conditional density minimum and averaging gives \(\|g-g_n\|_2^2\ge c\|g_n\|_2^2\). Martingale convergence gives \(g=0\). The second kernel in (BJ28) vanishes by the density established in BP.

Consequently every \(b^n\times b^n\) true two-half matrix at length \(n\) with an omitted present is strictly positive definite. The BP14 estimate describes its well-resolved subspace, whereas this exact full rank includes even the smallest nonzero singular directions. The polar map \(B=U D^{1/2}\) is now a unitary \(U\) from the entire history Hilbert space onto \(H\). Pairings from the omitted-present table with the middle letter \(i\), or with one further blank gap, give \(D_i=B^*M_iB\) and \(D_{\rm gap}=B^*KB\). On the dense range of \(D^{1/2}\), conjugation by its inverse recovers \(U^*M_iU,\ U^*KU\) as bounded forms. Thus \(\Lambda_N\) and every associated finite-word Gram calculation can be defined intrinsically. This is an infinite exact recovery; the finite empirical lower certificate (BJ11) requires no unbounded inversion.

The separation arguments of §9.1 also improve the unconditional stationary-tail lower estimate. Every exact countable stochastic-emission hidden realization satisfies
\[
             \pi_{\rm tail}(m)\ge
                    \exp[-(C_{\rm edge}+o(1))m^{2/d}]
\]
by truncation at the consecutive cut. With deterministic emissions it satisfies the same estimate with \(C_{\rm site}\), by truncating at the recorded center. One can keep the corresponding subprobability without renormalizing and test the finite matrices directly. In both cases (BJ13) shows that the power \(2/d\) in the best possible logarithmic stationary-tail order is sharp even for one exact time-homogeneous chain. The precise optimum coefficient in §14 additionally uses the bounded-diagonal and positive reversible assumptions.

## 16. An arbitrarily small positive predictive exponent already forces maximal growth

One can substantially weaken the row condition in BR for directed realizations. Put \(\mathcal D=D^{1/2}\) and, for \(0\le a\le1\), write
\[
             \mathcal H_a=\operatorname{ran}\mathcal D^a,\qquad
                     \|g\|_a=\|\mathcal D^{-a}g\|_2 .
\]
These spaces are intrinsic by (BJ28). In particular \(\mathcal H_1=\operatorname{ran}B^*\).

**Theorem BH.** For all the generic models in §15, if any nonzero finite linear combination of future site densities belongs to \(\mathcal H_a\) for **any** \(a>0\), then its starting sites together have at least \(c b^N\) forward neighbors in \(N\) jumps for all large \(N\), with the logarithmic-rate version under just the leading Weyl law. The same holds on reversing time. There is no global concentration assumption.

Use the interpolation estimate in BP §6 with some \(0<\beta<1\):
\[
               \|K v\|\le C\|B^* v\|^\beta \|v\|^{1-\beta}.
\]
In fact every \(\beta<\tau/c_{d,b}=1-b^{-2/d}\) is available. The proof there compares \(K v\) with the finite inverse at worst cost \(e^{cR^2}\). Retaining \(K\) in the product \(G_R K\) removes the final inverse heat entirely in BP8, and hence improves that cost to \(e^{(c_{d,b}-\tau+o(1))R^2}\). The residual stays \(e^{(-\tau+o(1))R^2}\|v\|\) by BP6. Balance at \(R^2=\log(\|v\|/\|B^*v\|)/c_{d,b}\) for large ratios. The argument with fixed small exponent slack gives the same result in the leading-Weyl-only case.

Take the singular basis \(\mathcal D e_j=s_j e_j\) of histories. For every \(\mathcal T_i\) the identity (BJ7) gives
\[
           \|\mathcal T_i e_j\|_1
                 =s_j^{-1}\|M_i K Ue_j\|\le C s_j^{\beta-1},
                   \qquad \|\mathcal T_i e_j\|_0\le C .
\]
The first subscript here means the scale index \(a=1\), not the \(L^1\)-norm. Interpolation by Hölder on the singular coordinates yields
\[
             \|\mathcal T_i e_j\|_{a'}
                       \le C s_j^{-(1-\beta)a'} .
\]
Since every positive power of the \(s_j\) is summable by BP9, Cauchy–Schwarz on the coefficients shows \(\mathcal T_i:\mathcal H_a\to\mathcal H_{a'}\) is bounded whenever \(a>(1-\beta)a'\). This includes finite signed combinations and the blank.

Starting at any \(a>0\), iterate a fixed factor strictly between one and \(1/(1-\beta)\), capping at one. After finitely many slots all descendants belong to \(\mathcal H_1\). At least one is nonzero because the family \((\mathcal T_i)_i\) is jointly injective, by \(q_i\ge q_*>0\) and disintegration. Now apply BR at those finitely many descendant sites. This proves BH. \(\square\)

In particular any polynomial-growth directed model must have, for every nonzero finite combination \(r\) of its conditional future densities,
\[
              \sum_j e^{\epsilon j^{2/d}}
                            |\langle e_j,r\rangle|^2=\infty
                                          \quad(\epsilon>0).
\]
The same is true for its conditional past densities. This is a restriction on prediction regularity, independent of how many eigenfrequencies a site uses. The divergence allows weakly regular rows, so the result alone does not exclude every heavy-tailed directed model.

## 17. Intrinsic calibration

For the binary law there are three observable logarithmic coefficients in this experiment. Let \(C_{\rm cut}\) be the probability-error coefficient for an arbitrary rank-\(m\) probability mixture at the omitted cut in BP. Let \(C_{\rm site}, C_{\rm edge}\) be half the single-trajectory log sample coefficients in BD and BB. The three constants obey
\[
   C_{\rm cut}=\frac{2\tau V_X^{-2/d}}{1-2^{-2/d}},\qquad
   C_{\rm site}=2^{-2/d}C_{\rm cut},\qquad
   C_{\rm edge}=\tfrac12(C_{\rm cut}+C_{\rm site}).
\]
In particular the deterministic and stochastic finite-state testing experiments determine the same spectral volume scale from their difference:
\[
                 C_{\rm edge}-C_{\rm site}=\tau V_X^{-2/d}.
\]
Moreover \(2C_{\rm edge}/C_{\rm site}-1=2^{2/d}\), giving the dimension from the ratio when fitting this generic regime. This is the spectral dimension of the quotient observed through the heat, with the orbifold distinction of BM. The scale alone does not separate the physical volume and the time unit.

The exact countable representation and the optimal finite-state approximations have different optimization problems. In the bounded-diagonal positive reversible class the sharp negative log stationary tail has coefficient \(\tau(2V_X)^{-2/d}\). The best finite approximants need not be truncations of any one exact positive chain. The gap between the two coefficients above does not require a change of continuum, microscopic spacing or observed alphabet.
