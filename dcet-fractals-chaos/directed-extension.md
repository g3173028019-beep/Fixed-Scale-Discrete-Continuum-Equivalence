# Where a directed realization would have to carry the record

Continue [the exact directed problem](directed.md). The hidden model is a stationary countable Markov chain with arbitrary state likelihoods, fixed positive separation and jump ratio at most \(A\) in \(n\) coordinates. The target is a separating compact connected normal homogeneous heat record of dimension \(d\) at one fixed positive step. Only exact positive-gap word probabilities are used.

Two different restrictions follow. When \(d>3n\), **every finite signed transfer test has to retain its visible spectral values at infinity**. For positive weights, removing any finite core leaves the exponential growth rate of stationary word weights unchanged. When \(n\le d\), **long stretches with little local time asymmetry have exponentially small probability**. These results apply together to a line and the square four-torus. They leave open a directed model with persistent asymmetry and sufficiently rich dynamics at infinity.

## 1. A spatial obstruction for linear functionals

Write \(K\) for the heat step, \(a_i\) for the target likelihoods, \(P\) for the hidden transition on functions, and \(g_i\) for its hidden likelihoods. Allow the blank \(a_0=g_0=1\). Use the operator tuples
\[
       X_i=K^{1/2} M_{a_i}K^{1/2},\qquad Y_i=P M_{g_i}.
\]
Then for every noncommutative polynomial \(p\) in the letters,
\[
                  \pi\,p(Y)1=\langle1,p(X)1\rangle .              \tag{E1}
\]
The \(X_i\) are compact and self-adjoint. No adjoint of a \(Y_i\) is stipulated in (E1). The reversed word on the smooth side is represented on the hidden side by the reversed list of forward operators.

The vectors \(p(X)1\) are dense in \(L^2(X,\mu)\), writing \(X\) also for the target space. In fact any band polynomial is a finite combination of the unnormalized heat word vectors by [HP, (H1)](homogeneous-precision.md). These word vectors equal \(K^{1/2}p(X)1\). Every finite isotypic space consists of band polynomials by [GS, §1](general-selector.md). This gives density since \(K^{1/2}\) acts there as a nonzero scalar.

Call \(p\) null if \(p(X)1=0\). Suppose a finite complex measure \(\Lambda\) on the hidden sites satisfies
\[
                \Lambda1=1,\qquad
                \Lambda p(Y)1=0\quad\text{for all null }p .
\]
For \(n<d\), its total variation beyond radius \(R\) obeys
\[
                     |\Lambda|(\{|x|>R\})
                          \ge \exp[-C R^{3n/d}]                   \tag{E2}
\]
for large \(R\), in spacing units about any fixed origin. In particular if \(d>3n\), no such functional can have exponentially decaying tails.

To prove this use the word operators \(T_q,W_p\) from [GS, §6](general-selector.md). Each complete product is a half word expansion with heat on the outside, hence it can be read as a polynomial in \(K M_{a_i}\) applied to one. Its value \(\mathbf1_{p=q}1\) implies the identical value in the \(X_i\) convention by injectivity of \(K^{1/2}\). Indeed \(K^{1/2}X_i=K M_{a_i} K^{1/2}\). Thus the residual is null in the sense just defined.

Take \(m=\lceil C_0 R^{n/d}\rceil\) with \(C_0\) sufficiently large. By packing, the \(\binom{m+d}{d}\) hidden columns \(W_p1\) have a unit combination \(W_v1=\sum_p v_p W_p1\) vanishing throughout the ball of radius \(R+c A m\), with \(cm\) bounding the length of every \(T_q\). Here \(W_p,T_q\) on hidden states always denote the forward word lists of GS. Then \(T_v W_v1\), with \(T_v=\sum_q\overline{v_q}T_q\), vanishes in the radius-\(R\) ball, has sup norm at most \(e^{C m^3}\) and has integral one against \(\Lambda\). This proves (E2).

## 2. Essential spectra of all signed tests

For a bounded operator \(B\), write \(\widehat\sigma_{\rm ess}(B)\) for the essential spectrum in the Fredholm sense with all bounded holes filled. Equivalently its complement is the unbounded component of the set where \(zI-B\) is Fredholm.

**Theorem DE.** Assume \(d>3n\). For any polynomial \(p\) without constant term, put \(B=p(Y)\) and \(C=p(X)\). Then
\[
              \sigma(C)\setminus\{0\}\subset
                            \widehat\sigma_{\rm ess}(B).             \tag{E3}
\]
One may work on \(\ell^2(\pi)\), or more generally on any \(\ell^2(\nu)\) where \(B\) is bounded, all weights are positive and
\[
                    \sum_x\nu_x<\infty,\qquad
                    \sum_x\pi_x^2/\nu_x<\infty .                    \tag{E4}
\]
The other word operators need not be bounded in the new norm. Only \(B\) does.

**Proof.** Suppose a nonzero spectral value \(\lambda\) of the compact \(C\) lies in the unbounded Fredholm component of \(B\). The resolvent of \(B\) is meromorphic there with finite-rank principal parts. To recall the argument, the index on this component is zero. Around any Fredholm point split the domain by its finite-dimensional kernel and the codomain by a complement of its closed range. Eliminate the invertible block analytically. The remaining square finite matrix has a meromorphic inverse wherever its determinant is not identically zero. Continuing from infinity excludes the identically zero alternative along paths in the component. Singular parts have finite rank by the same elimination.

For any two polynomials \(a,b\), the scalar identity
\[
 \pi a(Y)(z-B)^{-1} b(Y)1
        =\langle1,a(X)(z-C)^{-1} b(X)1\rangle                       \tag{E5}
\]
holds first near infinity by (E1), then meromorphically on the indicated component away from zero. Removing a single point does not disconnect an open connected subset of the plane. The right vector on the left is bounded as a site function, and the left functional has absolute coefficients dominated by a fixed multiple of \(\pi\), by stationarity. Thus (E4) suffices to justify all pairings and the initial series.

The Riesz projection \(E_C\) at \(\lambda\) is nonzero. There are \(a,b\) with \(\langle1,a(X) E_C b(X)1\rangle\ne0\) by density and self-adjointness of the generators. Taking residues in (E5) gives a finite-rank Riesz projection \(E_B\) and a nonzero scalar
\[
                    c=\pi a(Y) E_B b(Y)1 .
\]
The functional \(\Lambda=c^{-1}\pi a(Y) E_B b(Y)\) therefore has mass one. Replacing \(b\) by \(bq\) for any null \(q\) in (E5) shows that it annihilates all null words.

Its tail is exponential. Here are the details to cover nonnormal \(B\) and nonuniform weights. In normalized site coordinates \(B\) has finite propagation and a uniformly bounded number of nonzero entries per row and column by packing. For a fixed site \(x_0\), conjugation by multiplication with \(\exp(\theta\min(|x-x_0|,L))\) changes \(B^*\) by \(O(\theta)\) in norm uniformly in the truncation \(L\), by the entry bound and bounded propagation. On a small resolvent contour around \(\overline\lambda\) the inverses after conjugation remain uniformly bounded for sufficiently small \(\theta>0\), by the Neumann series. Integrating around the contour and letting \(L\) increase gives exponential square summability of each column of \(E_B^*\) about its starting site. Finitely many columns span its range since it has finite rank. Thus the vector representing \(\pi a(Y) E_B\) has exponential square tails in \(\ell^2(\nu)\). Its functional has exponential total variation tails by Cauchy–Schwarz and \(\sum\nu_x<\infty\). Multiplication on the right by \(b(Y)\) preserves this property by finite propagation and bounded absolute row sums. This contradicts (E2). \(\square\)

## 3. Killing an arbitrary finite core

The essential radius alone could reflect rare regions whose initial stationary masses are tiny. The freedom of weights in (E4) gives a stronger stationary statement. Continue to assume \(d>3n\). Let \(G\) be any nonnegative finite-propagation matrix dominating \(|B|\) entrywise, with bounded row sums for \(G\) and its stationary adjoint. For a finite set \(F\) put \(G_F=1_{F^c}G1_{F^c}\), killing the process whenever a block endpoint is in \(F\). Then
\[
       \limsup_{k\to\infty}(\pi G_F^k1)^{1/k}\ \ge\ r(C),           \tag{E6}
\]
where \(r\) denotes spectral radius.

Indeed if the left side were smaller, choose \(s>0\) strictly between it and \(r(C)\). The functions
\[
       u=\sum_{k\ge0}s^{-k}G_F^k1,\qquad
       v=\sum_{k\ge0}s^{-k}(G_F^*)^k1
\]
are at least one and integrable against \(\pi\), with adjoint taken in \(\ell^2(\pi)\). They satisfy \(G_Fu\le su,\ G_F^*v\le sv\). Use \(\nu_x=\pi_x v_x/u_x\), which satisfies (E4). The inequality
\[
       |G_F f|^2\le(G_Fu)\,G_F(|f|^2/u)
\]
followed by summation against \(\nu\) gives \(\|G_F\|_{\ell^2(\nu)}\le s\). Thus the restriction of \(B\) away from \(F\) also has norm at most \(s\). The removed part is supported in finitely many rows and columns within a bounded distance of \(F\), hence bounded of finite rank. The filled essential spectrum lies in \(|z|\le s\), contradicting (E3) at an eigenvalue of modulus \(r(C)\).

For a nonnegative combination of nonempty words, take \(G=B\). The upper bound follows from \(\pi B_F^k1\le\pi B^k1=\langle1,C^k1\rangle\) and the spectral radius formula. Hence the exponential growth rate in (E6), in the limsup sense, is **unchanged by deletion of every finite core**. To prohibit visits inside a block as well as at its endpoints, enlarge the core by the fixed propagation radius of that block. This yields the same conclusion by squeezing. For repeated single-letter tilts it means that every positive tilt has full exponential weight on trajectories avoiding any prescribed finite family of sites.

One can also use signed tests to force variation of the readout itself far away. Let \(f\) be a normalized centered eigenletter with \(Kf=\rho f,\ 0<\rho<1\), and let \(g\) be its hidden combination of likelihoods. Take the commutator of the blank with this letter. The continuum operator is skew-adjoint with spectral radius at least \(\sqrt\rho(1-\rho)\), by applying it to one. Its hidden counterpart is \(P[P,M_g]\). Use \(G=P D\) with \(D_{xy}=P_{xy}|g(y)-g(x)|\). Then (E6) requires
\[
  \limsup_{k\to\infty}
  \left(\mathbb E_\pi\!\left[
     1_{\{X_0,\ldots,X_{2k}\notin F\}}
        \prod_{j=1}^k |g(X_{2j})-g(X_{2j-1})|
                      \right]\right)^{1/k}
         \ \ge\ \sqrt\rho(1-\rho).                                \tag{E7}
\]
Here \(X_j\) denotes the hidden path. To see the condition at every tick, first apply (E6) outside the two-step neighborhood of \(F\). In particular hidden labels with vanishing variation across all jumps at infinity are excluded, even when the hidden transitions carry strong circulation.

There is also an algebraic obstruction. No polynomial identity of the hidden operator tuple modulo compact operators can fail on the continuum tuple. If \(p(Y)\) is compact and \(p(X)\ne0\), first multiply the polynomial by the blank on both sides. Its continuum value remains nonzero by injectivity and dense range of \(K\), and this gives zero constant coefficient. For the resulting polynomial \(q\), apply (E3) to \(q^\sharp q\) where \(\sharp\) conjugates coefficients and reverses words. Its continuum value is nonzero positive compact and the hidden value is compact, a contradiction.

**Example excluding directed periodic tails.** Order the sites on a line. Suppose that, on each infinite end, every diagonal of every \(Y_i\) in normalized site coordinates converges to a periodic sequence, allowing different limits on the two ends. This includes any finite number of directed transit lanes per spatial cell with asymptotically periodic normalized coefficients, even when the stationary masses vary. Fixed jumps and positive separation give finite bandwidth in the ordered index. A finite-band operator with vanishing diagonal sequences at infinity is compact by truncation. After grouping a common period \(q\) into a block, the limit on each end is a \(q\times q\) Laurent polynomial in the shift modulo compact operators. Crossing a fixed cut changes only finite rank, and the two opposite unilateral shifts are inverses modulo finite rank. Thus the algebra generated by the hidden words modulo compact operators satisfies the alternating product identity of degree \(l=q^2+1\). Indeed the alternating multilinear sum of products of \(l\) matrices over a commutative ring vanishes by expansion in the \(q^2\) matrix units.

The same identity would have to hold on all polynomials in the \(X_i\), hence on their norm closure. But \(K^k\) tends in norm to the projection onto constants. Multiplying this projection on the left and right by continuum words and using density gives every rank-one operator in that closure. On \(l+1\) orthonormal vectors the matrix units \(E_{1,2},E_{2,3},\ldots,E_{l,l+1}\) have exactly one permutation with nonzero product. This contradicts the alternating identity. A finite hidden space is excluded directly by the unbounded rank of the target.

## 4. Time asymmetry on typical long stretches

This conclusion needs only \(n\le d\). Write \(b(x)=\operatorname{TV}(P(x,\cdot),P^*(x,\cdot))\), with total variation equal to half the \(\ell^1\) distance. There are constants \(c,\theta>0\) and \(T_0\), depending only on the reference experiment, \(n\) and the fixed jump ratio bound \(A\), such that
\[
    \mathbb P_\pi\!\left\{
         \frac1T\sum_{i=1}^T b(X_i)\le\theta
                    \right\}\le e^{-cT}\qquad(T\ge T_0).            \tag{E8}
\]
This is a property of the hidden path even when its observed law has exact reversal symmetry. The conclusion also holds with the displayed average replaced by the total variation distance between the empirical directed edge measure and its transpose.

**A finite witness.** By [GS, (GS2)](general-selector.md), choose a fixed word length \(N\) and tolerance \(\eta>0\) such that no stationary reversible hidden chain of the stipulated placement and jumps reproduces every word through length \(N\) to error \(\eta\). These two numbers are fixed before conditioning on a trajectory.

**Conditioning and concentration.** Let \(E\) be any event of positive probability on the hidden path \(X_0,\ldots,X_T\), denote its conditional law by \(\mathbb Q\), and put \(h=\log(1/\mathbb P_\pi(E))\). Continue this conditional path beyond \(T\) by the ordinary \(P\) and use unchanged emissions. For each fixed word \(w\) through length \(N\) let \(Z_w\) be the fraction of the \(T\) starting times \(0,\ldots,T-1\) at which that word occurs, and let \(p(w)\) be the target probability. Then
\[
                  |\mathbb E_{\mathbb Q} Z_w-p(w)|
                         \le C_N\sqrt{h/T}\qquad(T\ge N).           \tag{E9}
\]
For a direct justification, under the unconditioned law these word statistics have exactly their continuum distribution. The continuum chain augmented by its emitted symbol has a common one-step minorant of positive mass \(\kappa\), by strict heat positivity. Two starts can therefore be coupled to coincide after a time with geometric tail \((1-\kappa)^j\). In the reveal-in-order martingale for \(Z_w\), the possible conditional expectations after presenting one more augmented state differ by at most \(N/(\kappa T)\), since each unmatched tick affects at most \(N\) windows. There are at most \(T+N\) reveals. The bounded-increment exponential estimate gives \(\log\mathbb E e^{s(Z_w-p(w))}\le C_N s^2/T\) for real \(s\). Conditioning costs at most \(h\) in the log bound. Apply Jensen under the conditional law and optimize both signs of \(s\) to obtain (E9).

**A stationary reversible comparison.** Write \(\gamma,\gamma'\) for the average conditional marginals at times \(0,\ldots,T-1\) and \(1,\ldots,T\), respectively. Let \(J\) be the average conditional law of the directed edge \((X_i,X_{i+1})\). Its two marginals are \(\gamma,\gamma'\), with \(\operatorname{TV}(\gamma,\gamma')\le1/T\). Write \(\gamma P\) in this paragraph for the edge law \(\gamma_x P_{xy}\). The chain rule for the relative entropy \(h\) of the conditional path against the original stationary path, applied in both directions, gives
\[
       \operatorname{TV}(J,\gamma P)\le e,\qquad
       \operatorname{TV}(J^\top,\gamma' P^*)\le e,\qquad
                             e=\sqrt{h/(2T)}.                     \tag{E10}
\]
Indeed the sum of expected one-step conditional relative entropies given the full prefix is at most \(h\). By the variation bound from relative entropy and Cauchy–Schwarz, the sum of the corresponding expected conditional total variations is at most \(Te\). The reverse chain has exactly the same path relative entropy. One can obtain the variation bound directly by grouping according to the sign of the difference of the probabilities and using that binary relative entropy has second derivative at least four in its first argument.

Set \(\sigma=(\gamma+\gamma')/2\), \(J_s=(J+J^\top)/2\). On the positive-mass sites define \(R\) by the edge law \(\sigma_x R_{xy}=(J_s)_{xy}\). It is stationary reversible and every jump has length within the original cap. From (E10),
\[
          \operatorname{TV}(J_s,\sigma P)
                    \le e+\tfrac12\sum_x\gamma'_x b(x).
\]
Alternatively this is at most \(e+\tfrac12\operatorname{TV}(J,J^\top)+1/(2T)\).

Starting a word at a uniform time in \(0,\ldots,T-1\), replacing the conditional transitions by \(P\) changes its probability by at most \(Ne\). Indeed telescope from the end of each window, using the full conditional prefix up to the transition being replaced. Each time is used at most \(N\) times and the steps after \(T\) already use \(P\). Changing the initial marginal from \(\gamma\) to \(\sigma\) costs at most \(1/(2T)\). Finally changing \(P\) to \(R\) costs at most \(N\operatorname{TV}(J_s,\sigma P)\), by telescoping with a stationary \(R\) prefix. Together with (E9), all word errors of the stationary comparison through length \(N\) are bounded by
\[
               C'_N\sqrt{h/T}
                +\tfrac N2\sum_x\gamma'_x b(x)+ O_N(1/T).
\]
On the event in (E8) the sum is at most \(\theta\). Choose \(\theta,c\) small enough and \(T_0\) large enough that \(h<cT\) would contradict the finite witness. The alternative bound using \(J-J^\top\) gives the second version by convexity of total variation under conditioning. This proves (E8).

## 5. Two consequences on the four-dimensional line problem

Let \(Z=\{x:b(x)>\theta/2\}\). The stationary distance in the undirected jump graph to \(Z\) has an exponential tail, since a start more than \(T\) jumps away has the low average in (E8) with certainty. In contrast, [the spatial tail estimate (D0a)](directed.md) gives at least \(\exp(-C R^{3/4})\) stationary mass beyond spatial radius \(R\). In particular an exact model cannot even approach detailed balance in row total variation uniformly at infinity. Quantitatively,
\[
   \sum_{|x|>R} \pi_x b(x)
       \ \ge\ \theta\left(\pi\{|x|>R+AT\}-e^{-cT}\right)
                      \qquad(T\ge T_0).
\]
Indeed all the first \(T\) steps of a path starting beyond \(R+AT\) stay outside \(R\). Taking \(T\) a sufficiently large constant times \(R^{3/4}\) makes the exponential error negligible compared with the displayed tail mass. Asymmetry is therefore required on remote stretches where the initial stationary mass need only be subexponentially small.

None of these conclusions supplies a countable directed realization. In particular the spectral argument leaves room for visible poles inside holes of the hidden essential spectrum, and (E8) allows persistent directed cycles. The finite-cycle approximations of [the earlier note](jump-review.md) do not answer the exact question.
