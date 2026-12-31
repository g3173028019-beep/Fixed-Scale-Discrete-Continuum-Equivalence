# Stable finite decoding from binary labels

Use the encoding (52) of [Theorem 23](binary.md) for any stationary reversible output law on \(M\) symbols, including any fixed finite splitting of those symbols. Its deterministic realization after refresh is \(Q\) with law \(\mu\), and its distinct exterior holding values are \(h_1,\ldots,h_M\in(1/4,1/2)\). Write \(c=1-\beta\), \(\beta=1/4\).

**Theorem BS.** Let \(k\ge1\). Suppose a stationary reversible finite or countable hidden chain with deterministic binary labels approximates the encoded binary probabilities through length \(12(M+1)k\) to absolute error \(\delta\) per word. There is a stationary reversible chain on a subset of its sites with **deterministic old symbols and no increase in jump cap**, approximating every original probability through length \(k\) to absolute error
\[
                              C^k\delta^{1/4}.                      \tag{BS1}
\]
The constant depends only on the fixed encoding. The chain can use just the central sites for sufficiently small \(\delta\). If the input admits an auxiliary reversible step on the same masses with centered upper gap \(g\in(0,1]\), then one may keep additional sites of small total mass and retain an auxiliary gap at least \(c_0 g\) with a universal \(c_0>0\). The auxiliary jump cap then increases by at most twice the input chain's cap. The decoded observation step itself retains the original jump bound in both versions. A final corollary treats stochastic emissions.

We prove the statement for \(\delta\) sufficiently small. Larger errors are covered by enlarging \(C\) and using a one-site chain. All norms below use the unnormalized restricted stationary measures of the input chain. Constants written as \(C^k\) may grow at successive estimates.

## 1. Testing finitely many return profiles

Use \(C,D\) also for the two sides, \(P\) for the candidate transition and \(\pi\) for its stationary law. Put
\[
  A=P_{CC}/\beta,\qquad F=P_{CD}P_{DC},\qquad
  G=q(P_{DD})P_{DC},
\]
where \(q\) has degree at most \(M-1\) and \(q(h_i)=1/(1-h_i)\). Define \(b_i=c(1-h_i)\) and let \(\ell_i\) be the Lagrange polynomials on these \(M\) distinct nodes, with \(\ell_i(b_j)=\mathbf1_{i=j}\). In the target, \(A=Q\), \(F\) multiplies by \(b_i\) on old symbol \(i\), and \(G\) copies a central function to the exterior unchanged.

For each word \(i_1,\ldots,i_l\) of length \(l\le k\) consider
\[
                 \ell_{i_1}(F)A\ell_{i_2}(F)A\cdots A\ell_{i_l}(F)1_C.
                                                                    \tag{BS2}
\]
Use any suffix of these operators applied to \(1_C\), including the empty suffix, as a test \(v\). Also use \(u=F^jv\) for \(0\le j\le M\). All these functions have sup norm at most \(C^k\) since each restricted transition is substochastic.

Here and throughout, inner products of two path expressions on the same side are observed by reversing the first path and joining the two at their shared endpoint. Each monomial in the restricted blocks on a side unit specifies one binary string, and a scalar pairing uses the sum of the two path lengths plus one bit. The joining site is counted just once because the labels are deterministic. These statements follow by detailed balance. Expand the linear combinations in each pairing before comparing the two models. In particular an expression with coefficient sum \(C^k\) has scalar error at most \(C^k\delta\) after adjustment of the constant, provided the indicated length bound holds.

Each \(v\) costs at most \((2M-1)k\) steps, \(F^j\) at most \(2M\) more and \(G\) at most \(M\). Pairings below with one additional transition, including squared tests after such a transition, therefore fit within \(12(M+1)k\) bits. Each fixed polynomial contributes bounded coefficient sum, so the above error estimate applies uniformly.

## 2. A quantitative edge identity

The crossing probability \(r=P_{CD}1_D\) satisfies \(\|r-c1_C\|_2\le C\sqrt\delta\) by squaring the difference, a test through length three. For \(u\) as above put \(g=Gu\). The nonnegative edge energy away from center-to-center moves is
\[
\begin{aligned}
 \mathcal E(u,g)
 &=\sum_{x\in C,y\in D}\pi_xP(x,y)|u(x)-g(y)|^2
   +\tfrac12\sum_{x,y\in D}\pi_xP(x,y)|g(x)-g(y)|^2\\
 &=\langle u,r u\rangle+\langle g,(I-P_{DD})g\rangle
                                     -2\langle u,P_{CD}g\rangle .
\end{aligned}
\]
Replacing \(r\) by \(c\) costs at most \(C^k\sqrt\delta\) by the sup bound on \(u\). The resulting expression uses only the pairings of §1. It vanishes in the target since \(G\) copies \(u\), every crossing preserves the underlying state and exterior moves merely hold. Thus \(\mathcal E(u,g)\le C^k\sqrt\delta\). This replacement avoids assuming that a three-factor product at one hidden site is itself observed.

Set \(b=F1_C\), a function taking values in \([0,1]\). By Cauchy–Schwarz on the two-step paths \(x\in C\to y\in D\to z\in C\),
\[
                       \|Fu-bu\|_2^2\le 4\mathcal E(u,g).
\]
Indeed the row path mass is at most one. Bound \(|u(z)-u(x)|^2\) by twice the sum of squared differences with \(g(y)\), use detailed balance for the reversed path and sum out the unused end. Applying this to \(u=F^jv\) and telescoping gives, for every fixed polynomial \(p\) of degree at most \(M\),
\[
                  \|p(F)v-p(b)v\|_2\le C_p C^k\delta^{1/4}.      \tag{BS3}
\]

## 3. Reading the symbols and repairing the step

Take \(p(z)=\prod_{i=1}^M(z-b_i)\). The squared test of \(p(F)1_C\) is zero in the target, hence \(\|p(F)1_C\|_2=O(\sqrt\delta)\). Applying (BS3) to the empty suffix uses only fixed-length estimates, giving \(\|p(b)\|_2=O(\delta^{1/4})\). Round \(b\) to its nearest node \(b_i\), breaking ties by the smaller index, and write \(E_i\) for the resulting indicator multiplier. Since the roots are simple, the distance to this finite set on \([0,1]\) is bounded by a constant times \(|p|\). Thus by (BS3) and bounded derivatives of \(\ell_i\),
\[
                      \|(\ell_i(F)-E_i)v\|_2\le C^k\delta^{1/4}. \tag{BS4}
\]
Replacing the polynomials in (BS2) by \(E_i\) from left to right costs \(C^k\delta^{1/4}\) in \(L^2\) since each right suffix is original and the left product has operator norm at most \(\beta^{-k}\). The original scalar from pairing (BS2) with \(1_C\) matches the target within \(C^k\delta\). In the target it is the old word probability times \(1/Z\). Normalizing instead by \(\pi(C)=1/Z+O(\delta)\) preserves the asserted error.

On the central probability law \(\nu=\pi|_C/\pi(C)\) let \(a_x=(A1_C)(x)\). Then \(\int|a_x-1|\,d\nu=O(\sqrt\delta)\) since \(a_x=(1-r(x))/\beta\). The symmetric flow \(\nu_x A(x,y)\) becomes substochastic relative to \(\nu\) upon division by \(\max(1,a_x,a_y)\). The total removed is at most \(2\int(a_x-1)_+\,d\nu\) by charging each edge loss to the two endpoints. Fill row deficits by holding. This gives a reversible step \(R\) with the same jump bound, satisfying
\[
                \sum_x\nu_x\sum_y|A(x,y)-R(x,y)|=O(\sqrt\delta).
\]
Replace the \(A\)'s from left to right in the scalar with rounded emissions. The left measure is dominated by \(\nu\) by stationarity, and the right column is bounded by \(\beta^{-k}\). This costs at most \(C^k\sqrt\delta\) and proves (BS1).

## 4. Optional preservation of an auxiliary gap

On \(D\) put \(w=P_{DD}1_D\) and \(g_i=G\ell_i(F)1_C\). In the target these \(g_i\) are the old symbol indicators on \(D\). Squared pairings therefore give
\[
           \|\textstyle\sum_i g_i-1_D\|_2
             +\sum_i\|(P_{DD}-h_i)g_i\|_2=O(\sqrt\delta).
\]
Applying the exterior part of the energy estimate of §2 to the single-symbol tests gives \(\|(P_{DD}-M_w)g_i\|_2=O(\delta^{1/4})\), by Cauchy–Schwarz on each row. Hence \(\|(w-h_i)g_i\|_2=O(\delta^{1/4})\). Since \(h_i<1/2\), on \(D_0=\{x\in D:w(x)>3/4\}\) each \(g_i\) has \(L^2\) norm \(O(\delta^{1/4})\). The sum test gives \(\pi(D_0)=O(\sqrt\delta)\).

Retain \(X=C\cup D_0\) with probability law \(\rho=\pi|_X/\pi(X)\), keeping \(R\) on \(C\) and giving the extra sites holding and arbitrary deterministic symbols. This changes any probability by \(O(\sqrt\delta)\) since \(\pi(C)\) is bounded below. Send every site of \(X\) to itself and the remaining exterior sites to \(C\) by their conditional crossing rows. The assignment \(L\) moves at most one jump. Since their crossing probabilities are at least \(1/4\), detailed balance gives
\[
                         \pi|_X\le \sigma:=\pi L\le5\pi|_X .
\]
If \(B\) is the auxiliary step, \(L^* B L\) on \(\sigma\) is reversible with centered upper gap at least \(g\), since \(L:L^2(\sigma)\to L^2(\pi)\) preserves constants and means and contracts norms. Its displacement is at most the old auxiliary bound plus two ordinary jumps. Scale off-diagonal stationary flows by \(1/(5\pi(X))\) and fill to \(\rho\) by holding. This is possible by the upper comparison. Since \(\operatorname{Var}_\sigma\ge\pi(X)\operatorname{Var}_\rho\), its gap on \(\rho\) is at least \(g/5\). This proves the optional assertion.

## 5. Stochastic binary emissions with no displacement loss

**Corollary.** All assertions of BS, including the original site and jump bounds, hold with arbitrary memoryless binary emissions on the input chain.

Refresh the emitted bit on transition, splitting a site \(x\) into at most two positive-mass copies at the same formal address. For bit probabilities \(p_u(x)\), the split law is \(\pi_xp_u(x)\) and the step from \((x,u)\) to \((y,v)\) is \(P(x,y)p_v(y)\). This is reversible and preserves every word probability. Split the auxiliary step by the same formula when needed. Its action is the original action on functions of \(x\), zero on the orthogonal complement, so its upper gap stays at least \(g\).

The split copies are just an algebraic device. No packing or separation was used in §§1–4. If only the observation step is requested, retain the central copies, at most one per original site.

With an auxiliary gap, §4 retains both central and exceptional copies. Push both stationary flows and the law \(\rho\) forward to the original addresses. The resulting steps are reversible and retain both jump bounds. The auxiliary gap is preserved by pullback of variances and Dirichlet forms. Give each address its central symbol if present, and otherwise its exceptional symbol.

For a direct check of the probability cost, split the compressed observation chain back algebraically by refreshing the retained copy conditionally on its address. Its stationary law on copies is \(\rho\). If \(F\) denotes the precompression stationary flow and \(F'\) this resplit flow, both have marginals \(\rho\) and the same pushforward. On each ordered address pair all but at most one entry involve an exceptional copy, since there is at most one central copy per address. The absolute discrepancy of the possible central entry is bounded by the sum of discrepancies of the other entries. Therefore
\[
                  \sum_{x,y}|F(x,y)-F'(x,y)|
                           \le 8\rho(D_0)=O(\sqrt\delta)
\]
by summing the masses incident to exceptional sites in the two flows. Changing the symbol on exceptional copies costs at most \(\rho(D_0)\) per tick. Telescoping stationary paths costs at most the displayed flow discrepancy per transition, since the prefix measure is dominated by \(\rho\) and the suffix probability by one. This adds only \(O(k\sqrt\delta)\) to (BS1). The final model has a subset of the original separated addresses and deterministic old symbols.
