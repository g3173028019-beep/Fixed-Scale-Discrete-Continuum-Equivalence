# A fixed four-dimensional record invisible to every finite stopping rule

The [finite ambiguity theorem](intrinsic_ambiguity.md) chooses a common record after seeing the finite protocol. Here we reverse the quantifier at the reference profile. A **single** scalar interval law with minimum dimension four survives every finite transcript with rival extensions of every other integer minimum dimension at least two. The rivals can also be made uniformly close on words of *every* order and waiting pattern in a natural bounded-probe comparison. In contrast the reference fourth and sixth sequences on unbounded waits force dimension at least four. We end with a high-order estimator and its conditioning.

## One reference for all finite lists

Fix a positive energy \(\lambda\), step \(\tau\), and integer \(k\ge1\). Use the normalized symmetric interval family (1) of the finite ambiguity theorem. For a concrete analytic profile space take the real Banach space
\[
    \mathcal A_R=\left\{h(x)=\sum_{j\ge0}h_j x^{2j}:
                 \sum_{j\ge0}|h_j|R^{2j}<\infty\right\},\qquad R>1.
\]
Use its norm topology. Other competitors may be real analytic on arbitrary neighborhoods of the interval.

**Theorem A3.** A residual dense set of reference profiles in \(\mathcal A_R\) has all of the following properties simultaneously.

1. The square sees every even radial level. For \(k\ge3\) the fourth and sixth records with the unbounded waits in [Theorem S6](intrinsic_six.md) force the exact minimum dimension \(k\) among arbitrary smooth competitors.
2. For each finite list of word lengths and nonnegative integer waits and **every** integer \(l\ge1\), there is a symmetric real analytic profile of endpoint index \(l\) with identical tensors for all arguments of that list, the same normalized scalar range, and the same complete band through \(\lambda\). It too can be taken square-visible at every even radial level.
3. The conclusions hold simultaneously at every step in any preassigned countable set of positive times, with the same reference profile. The rival profiles may depend on the finite list. A finite list may also mix gaps from a preassigned countable set of elapsed times.

**Proof.** Fix one finite list and append the raw variance to its outputs as in Theorem A. Let \(r\) be the global maximum derivative rank in analytic profile directions, over all indices. This maximum occurs at the given \(k\), by the change of index (2) and Lemma A1 of that theorem. It occurs also for an even polynomial log profile with even polynomial directions. Indeed even polynomials approximate the analytic log profiles and their finite list of analytic directions in \(C^1([-1,1])\). The derivative entries are continuous in these arguments. This follows from the form bounds of A1 on a common small complex parameter box: the real coefficients, masses and energy forms vary by uniformly small relative errors, the real resolvents converge in operator norm on the fixed reference space by subtracting their coercive variational equations, and polynomial approximation in the resolvent gives convergence at each fixed heat time. Uniform Cauchy estimates then give the derivative convergence. The same proof supplies continuity in \(\mathcal A_R\). These arguments use the norm of the real interval restrictions only, so the approximating polynomials need not be bounded in a larger disk.

Use those fixed polynomial directions and the selected output minor. Its nonzero set in \(\mathcal A_R\) is open dense: the determinant is continuous and analytic on line segments, and nonzero at the polynomial witness. Interpolate to that witness from any starting point. In the same way every individual square-visibility condition is open dense, using spectral continuity and the witnesses in Proposition S7, approximated by polynomials on the interval if needed. At any maximal profile the inverse chart argument of Theorem A now gives all \(l\) with exactly the same finite data at the central profile, without changing the reference.

For the extra square-visibility assertion on the rivals, fix a maximal reference in this open set. In a neighborhood of it, write \(y=P\mathcal F\) for the \(r\) selected outputs. The map from this neighborhood to \(y\) is open, by varying the polynomial directions. Its remaining outputs are locally a function of \(y\) alone. For detail, split the Banach space into the \(r\) selected directions and a closed complement. In a product neighborhood solve for the \(r\) coefficients in terms of \(y\) and the complementary parameter by the finite-dimensional inverse theorem with parameters. The uniform derivative continuity just proved gives a common smaller product domain. On lines in the complementary parameter the full output derivative at fixed \(y\) is zero by maximum rank. Therefore the graph of the remaining outputs agrees with the graph obtained by fixing the complement.

In those output coordinates Theorem A proves that a residual subset of a smaller open \(y\)-ball admits visible realizations for **every** index \(l\). Its inverse image is residual in the corresponding open profile neighborhood because the projection to \(y\) is continuous and open. The Banach space is separable, so take a countable cover of the maximal set by these neighborhoods. This proves the residual assertion for one list. Intersect over the countably many lists of the stated form and the countable set of individual visibility conditions. The resulting set is residual dense by completeness.

In particular take \(k=4\). A deterministic procedure that consults finitely many of these exact word tensors, choosing further queries from earlier answers, cannot certify the minimum smooth dimension at such a reference while being correct on the whole interval class. The realized finite transcript, including its adaptively chosen arguments, is reproduced by a competitor of each other minimum dimension. This argument allows arbitrary real band arguments and all basis values at once. It does not address a query that itself combines an unbounded list of waits.

## Uniform agreement up to a chosen error, including unbounded word length

For two records in this family use raw \(x\in[-1,1]\) and their common raw variance to identify the normalized band. Define
\[
 d_{\rm w}(C,C')=\sup
       |C(v_1,\ldots,v_m;n_1,\ldots,n_{m-1})
                   -C'(v_1,\ldots,v_m;n_1,\ldots,n_{m-1})| ,
\]
over all lengths, all nonnegative integer waits and all \(v_j=a_j+b_j x\) of supremum norm at most one. The common scalar range makes this exactly \(|a_j|+|b_j|\le1\). The supremum does not permit arbitrarily amplifying signed combinations of records. The unitarily marked \(L^2\) band alone would use a different norm.

**Theorem A4.** For a reference as in A3, every \(\delta>0\) and any additional finite list, there are competitors of every index \(l\ge1\) matching the list exactly with \(d_{\rm w}\le\delta\). The competitors may be square-visible. One finite reversible stochastic chain with the same cutoff can also be chosen to match the enlarged finite list for all these profiles and to be within \(\delta\) of the reference in the same comparison.

**Proof.** By multilinearity and the coefficient bound it suffices to test words in \(1,x\). Remove all units by adding adjacent gaps and using stationarity. For a word with \(m\) copies of \(x\), Hölder's inequality for the joint stationary law gives
\[
                              |C|\le\mathbb E|x|^m .
\]
Choose an even \(m_0\) with \(2\mathbb E|x|^{m_0}<\delta\) in the reference. It exists since the endpoints have zero mass. Include the static moment of order \(m_0\) in the list. Thus all \(m\ge m_0\) have error below \(\delta\) on any matched law with \(|x|\le1\).

For the remaining lengths choose an integer \(T\) with \(2m_0 e^{-\tau\lambda T}<\delta\). Include all basis words of length less than \(m_0\) with every gap at most \(T\). In either model replace each longer gap by projection onto constants. The operator norm change per replacement is at most \(e^{-\tau\lambda T}\) by the complete band gap and positivity of the step. All the other factors are contractions. The resulting word is a product of shorter words from the list, so the two resulting values agree. The triangle inequality gives the stated error. These choices also allow any preassigned finite list to be included.

Theorem A3 gives the smooth competitors. For the finite model use positive interpolation on the reference manifold as in [the time-moment construction](../reconstruction_20261226/time_moments.md). Its probe values are evaluations of \(x\), so \(|x|\le1\), and its operator is positive semidefinite with the correct complete cutoff. The same estimates apply. This proves the theorem.

This quantitative conclusion shows that minimum smooth dimension is discontinuous at the stated reference profiles in \(d_{\rm w}\). Even convergence uniform in the number of factors and elapsed times does not substitute for exact equality of the entire record. The chain construction in A4 is finite for each chosen accuracy and may change with that accuracy. The uniform bounded-degree short-step conclusion in A2 has different quantifiers and is not used here.

## Reading the endpoints from a high-order subsequence

Here allow both asymmetric and symmetric interval laws of [Theorem I](intrinsic_scalar.md). Keep \(Hx=\lambda x\), \(a\le x\le b\), \(a<0<b\), and let \(c_\pm,k_\pm\) have the meanings there. Use any \(B>\max(-a,b)\) and define \(M_m^\pm=\mathbb E(B\pm x)^m\). Put \(b_+=b,\ b_-=-a,\ R_\pm=B+b_\pm\) and \(\alpha_\pm=k_\pm/2\). Then
\[
    M_m^\pm = R_\pm^m\,m^{-\alpha_\pm}\left(A_\pm+O(m^{-1})\right),
        \qquad
    A_\pm=\frac{c_\pm}{2}\Gamma(\alpha_\pm)
                \left(\frac{2k_\pm R_\pm}{\lambda b_\pm}\right)^{\alpha_\pm}.
                                                               \tag{1}
\]
Indeed at arclength distance \(t\) from the chosen end, the variable \(y=1-(B\pm x)/R_\pm\) is \(\lambda b_\pm t^2/(2k_\pm R_\pm)+O(t^4)\), smooth as a function of \(t^2\). Changing variables gives the measure
\[
   \frac{c_\pm}{2}
       \left(\frac{2k_\pm R_\pm}{\lambda b_\pm}\right)^{\alpha_\pm}
                  y^{\alpha_\pm-1}(1+O(y))\,dy .
\]
The part away from this end is exponentially smaller after dividing by \(R_\pm^m\). Integrating \((1-y)^m\) against the displayed powers by the beta integral gives (1).

In particular any integer subsequence \(m\to\infty\) suffices in
\[
      R_\pm=\lim (M_m^\pm)^{1/m},\qquad
      k_\pm=\lim\frac{2}{\log(4/3)}
                    \log\frac{M_m^\pm M_{3m}^\pm}{(M_{2m}^\pm)^2}.
                                                               \tag{2}
\]
The three-order ratio cancels the unknown exponential scale. For relative errors of magnitude at most \(\epsilon<1\) on each of the three moments, the perturbation of the displayed finite-\(m\) estimate of \(k_\pm\) is bounded by
\[
                    \frac{4}{\log(4/3)}
                         \log\frac{1+\epsilon}{1-\epsilon}.
\]
The asymptotic bias for each fixed law is \(O(1/m)\), with no uniform onset over the unrestricted family. Thus for a fixed law and small enough relative errors one can eventually recover the integer by rounding, without a uniform finite stopping rule over all profiles. Arbitrarily small absolute errors in normalized bounded words need not give small relative errors in these high moments. Equation (1) also recovers \(c_\pm\) from exact leading constants, including the equality test for two point caps.

The static moments in this argument are directly available if simultaneous products are allowed. From all strictly positive integer waits on a smooth target, for each *fixed* moment order one can insert \(1-(1-K^2)^N\) in place of each zero wait and use the bounded strong convergence to the identity, by injectivity of the heat operator. On a singular chain this recovers the smooth observable moments rather than the raw site moments, by [the compression identity](../reconstruction_20261226/reverse.md). In this version (2) also requires unbounded delay information. None of the limits changes the underlying spacing.
