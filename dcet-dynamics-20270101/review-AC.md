# Review of alternating cuts and tests at infinity

This note uses [AC](geometry2.md) and its notation. All dimensions refer to placements at positive spacing. The results concern exact stationary directed word realizations. The step family needs no regularity on the microscopic side.

**Main findings.** The time-set hypothesis (AC1) can be replaced by any positive accumulation point, using a *fixed finite* list of measured times for each proposed rank violation. No stationary tail condition is needed for the following consequences of violating (AC3) or (AC9).

* A finite signed test, using \(O(\log(2+|F|))\) ticks and polynomial cost, vanishes on any prescribed finite microscopic set \(F\) and is uniformly positive as a continuum kernel.
* Even after conditioning on the entire observed past, the posterior mass outside every such \(F\) has a deterministic polynomial lower bound. A two-sided form holds for uniformly positive readouts at a single selector step or on a fixed finite independent schedule.
* Every matrix of signed word tests satisfies an essential-norm inequality at infinity. The visible spectral obstruction of [DE](../dcet-fractals-chaos/directed-extension.md) extends from \(d>3n\) to **every** \(d>n\) in the selector setting, and to the mixed setting with a rank deficit.

These are obstructions without tail assumptions. They do not exclude every heavy-tailed witness.

## 1. Independent checks of AC

I find no gap in the main AC argument, under a common jump cap on all steps used, bounded transported letters and the stated common stationary law.

* In (AC5)–(AC6), reversing the formal list uses the forward hidden transitions in reversed order. No adjoint on the hidden side is needed. After fixing the cut sites the intervening factors alternate between the two sets of matrix indices. Rank is paid once per cut tuple. Stationarity suffices at the first cut even when different summands have different lengths.
* In (AC7), the first projection in the expansion of each connecting step leaves the two tensors in their original index order. The inverse ratios telescope with the necessary identity factors. For \(\|R\|\le 1/(8M^2)\) the perturbation series is at most \(1/3\). The logarithmic potential argument controlling the determinant is valid under (AC1), although Section 2 bypasses it.
* The selector in §4 is applied from the right. Its image on the unit is sufficient. For the oblique torus, the Gaussian matrix between exponentials has a uniform positive lower bound by restriction of the Fourier integral to one lattice dual cube. This justifies the bounded inverse-column estimate after diagonal rescaling.
* In (AC10) the linear constraints can be imposed on one common right vector in both orientations. The first factor carrying the initial site always has a row index. A positive initial wait makes the two-sided inner product an allowed observable. In the telescoping estimate, a path starting outside the enlarged finite core cannot visit the core in the available number of steps, so only exterior row discrepancies enter.
* In (AC11) the mass of the maximal atom cancels when comparing iterated mass growth and packing, before the half-mass crossing. The subsequent complement contractions are valid for the symmetrization with the same masses. The logarithmic number of alternating repetitions absorbs all polynomial losses under the stated coefficient and uniform gap bounds.

## 2. The joining step can be a signed combination

**Proposition R1.** For the mixed-time assertions of AC one may replace (AC1) by any of the following conditions on the measured time set \(S\):

1. It has an accumulation point in \((0,\infty)\).
2. It is unbounded.
3. It contains distinct times \(s_j\downarrow0\) with \(\sum_j s_j=\infty\).

In particular a countable set converging to one strictly positive time works. In case 3 each test still uses only a finite list of strictly positive times. For each fixed finite rank violation, **one fixed finite sublist works at every repetition depth**.

Write \(\Pi\) for the projection onto constants. The essential hypothesis for (AC3) is
\[
          \Pi\in\overline{\operatorname{span}}\{K_s:s\in S\}
                    \quad\text{in operator norm}.                  \tag{R1}
\]
In fact each of the three conditions puts every \(K_t\), \(t>0\), in that closed span. In case 1, apply an arbitrary bounded complex linear functional annihilating the span to the norm-holomorphic family \(K_z\), \({\rm Re}\,z>0\). The identity theorem and Hahn–Banach give the assertion. In case 2, first take \(s\to\infty\) to get \(\Pi\), then extract successive spectral projections by subtracting the already extracted lower eigenspaces and multiplying by \(e^{s\lambda}\). Norm convergence follows from isolation of the next distinct eigenvalue. The spectral expansion of \(K_t\) converges in norm. In case 3, the annihilating scalar function is bounded and holomorphic on the right half-plane. Map it to the disk by \(w=(z-1)/(z+1)\). The zeros \(w_j\) have \(\sum_j(1-|w_j|)=\infty\). Dividing out any finite collection of the corresponding Blaschke factors preserves the sup-norm bound by the maximum principle on increasing concentric disks. At any fixed interior point the product of their moduli tends to zero by
\[
 1-\left|\frac{w-w_j}{1-\overline{w_j}w}\right|^2
      =\frac{(1-|w|^2)(1-|w_j|^2)}{|1-\overline{w_j}w|^2}.
\]
Thus the scalar function vanishes identically. This proves the claim in all cases.

For the finite lists \(W_i\) of AC, let \(M=D\max_i\|W_i\|^2\). Choose real coefficients with
\[
 J=\sum_{s\in S_0}c_s K_s,\qquad
 \sum_s c_s=1,\qquad
 \|J-\Pi\|\le(8M^2)^{-1}
\]
on a finite sublist \(S_0\). To arrange the normalization, an approximation in (R1) already has coefficient sum close to one by evaluation on the unit. Take real parts and normalize. At every join use \(J\) on the continuum and \(\sum c_s P_s\) on the hidden side. This is a linear combination of the given positive-gap words. It costs exactly **one jump**, independently of the sizes or number of coefficients. The coefficients enter only the exponential cost constant. Equation (AC7) now gives
\[
                    s_{\min}(H_k)\ge 2^{-k}                       \tag{R2}
\]
at all depths for this same choice. The determinant and the choice of a new \(z_k\) are unnecessary. The rank and error proofs of AC apply unchanged after expanding the finite combination. The statement about replacing the time set in the propagated spans follows by multilinearity from the norm-closed span property above.

For a negative placement test \(n<d\), choose \(m\) and \(D\) above the packing bound for a prescribed microscopic jump cap. The finite lists and the signed join then depend on the continuum and that cap, not on the candidate masses. This is a finite schedule sufficiency statement for the obstruction. An arbitrary finite schedule need not have property (R1).

## 3. A signed operator escaping any finite set

Fix either a mixed violation \(D>V(2m+1)\) as in R1 or a single-step violation \(D>V(2L_m+1)\) with exact selectors. In the latter case take \(H_k=I\). Write \(V_*\) for the corresponding fixed ball bound. Use a finite time set containing every time in the lists, the joining combination and some designated blank time \(s_0\). Let \(P_\star=\sum_s p_sP_s\) with strictly positive fixed weights summing to one, and similarly \(K_\star\). One time alone is allowed. Uniform constants can depend on the fixed lists, geometry, mark bounds and weights.

**Theorem R2.** For every finite set \(F\) of sites, there is a finite real signed linear combination of allowed transfers of a **common** length \(N\le C\log(2+|F|)\) transitions. It starts and ends with positive blank gaps. Its hidden and continuum operators \(Z_H,Z_C\) satisfy
\[
 \begin{aligned}
 Z_H(x,y)&=0 &&(x\in F\text{ or }y\in F),\\
 |Z_H(x,y)|&\le C(2+|F|)^\beta P_\star^N(x,y),\\
 \tfrac12\le Z_C(x,y)&\le\tfrac32
                    &&\text{as a kernel against probability volume},\\
 \langle 1,Z_C1\rangle&=1.
 \end{aligned}                                                       \tag{R3}
\]
Here \(C,\beta\) are independent of \(F\). With different fixed constants the continuum kernel error can be made \((2+|F|)^{-p}\) for any fixed \(p\). Only the tested word identities are used.

**Proof.** Keep both endpoints of the expanded alternating lists. Write \(U_{\mathbf i,\mathbf j}\) for the continuum transfer before stationary expectation, so its scalar pairing is \(H_k\). Let \(L\le C_0 k\) bound the number of transitions in any term of an expansion. We will pad each term from length \(l\) to \(L\) by \(L-l\) blank steps on the **right**, then add \(q=Qk\) blanks on both sides at \(s_0\). Right padding does not change the scalar matrix. The integer \(Q\) will be fixed large enough independently of \(k,F\).

Require the contracted hidden entries to vanish before padding for each length separately and each pair \(x,y\) of endpoints with \(x\in B_{2q+L}(F)\). It suffices to consider \(y\in B_L(x)\). For each fixed \(x,y,l\) the matrix in the two multi-indices has rank at most
\[
                   (L+1)V_*^k .
\]
Indeed weight every actual transition by a common variable \(z\). Evaluation at any fixed \(z\) preserves the alternating row and column factorization. There are at most \(V_*\) choices of the first cut after \(x\), then at most \(V_*\) per subsequent cut. The coefficient of \(z^l\) is an exact linear combination of \(L+1\) evaluations, for instance at roots of unity. This avoids paying a different length choice separately at every cut.

All these matrices together impose at most \(C_Q |F|(1+k)^{2n+2} V_*^k\) linear constraints on the same right vector. Since \(V_*<D\), choosing \(k=\lceil C_Q'\log(2+|F|)\rceil\) large enough leaves a unit vector \(v\) in their common kernel. Set \(u=H_kv/\|H_kv\|\) and contract against \(u,v\), dividing by \(b=\|H_kv\|\ge 2^{-k}\) by (R2). The continuum expectation is one. The resulting hidden operator after right padding vanishes on all the specified initial rows, since the cancellation held for each length before padding. If either endpoint of a full path with the two additional \(q\)-waits lies in \(F\), its starting site at the unpadded central transfer belongs to \(B_{2q+L}(F)\). This gives the first assertion in (R3).

The absolute list cost after contraction is at most \(C_1^k\) since \(1/b\le2^k\), the two one-norms of the vectors are at most \(D^{k/2}\) each and the original lists are fixed. This estimate includes all mark bounds. For each step \(P_s\le p_s^{-1}P_\star\) entrywise, so the full path sums are dominated by \(C_2^k P_\star^{2q+L}\) for fixed \(Q\). This proves the polynomial bound.

For the continuum let \(U\) be the contracted, right-padded operator before the two extra waits. Then \(\|U\|\le C_1^k\) after increasing \(C_1\) if needed, independently of \(Q\), and \(\Pi U\Pi=\Pi\). The fixed heat step satisfies
\[
          \sup_x\|K_{q s_0}(x,\cdot)-1\|_2\le C e^{-c q}
\]
by one smoothing step and the centered spectral bound. Pairing these two kernel rows through \(U\) gives the uniform error \(C C_1^k e^{-cq}\) from one for the final kernel. Choose \(Q\) large enough first, then the constant in \(k\). Taking real parts if necessary preserves the conclusions. This proves R2.

In the single-time case (R3) consequently gives a bounded function of a finite observed block whenever the marks are expanded in a finite likelihood alphabet. The signed test is not itself a probability. It has a positive uniformly bounded continuum kernel while its hidden kernel avoids the prescribed core.

## 4. Uniform posterior tails and survival under arbitrary observations

Assume the marks include or linearly generate a finite alphabet of nonnegative likelihoods summing to one on both models. Use the prescribed stationary hidden chain \(X_j\) with emissions \(Y_j\). All alphabets and histories in this section are measured in discrete ticks.

**Corollary R3.** Under either placement deficit in Section 3, almost surely, simultaneously for all finite \(F\),
\[
 \Pr\{X_0\notin F\mid Y_j,\ j\le0\}
            \ \ge\ c(2+|F|)^{-\beta}.                             \tag{R4}
\]
The same statement holds for the whole future. The half-history assertions apply to any deterministic choice of measured times for the observed half. No emission floor is needed for them.

For the single-step selector experiment, or the independent finite schedule of Section 3 **with its schedule indices unobserved**, if all hidden likelihoods are bounded below by a common positive number, then
\[
 \Pr\{X_0\notin F\mid Y_{\mathbb Z}\}
            \ \ge\ c'(2+|F|)^{-\beta'}.                            \tag{R5}
\]
If the original experiment has zeros, the conclusion holds after any fixed strictly positive, invertible randomization of the likelihood alphabet. This preserves its linear span and the positive-gap identities. It changes the posterior under study.

**Proof.** For a past cylinder event \(A\) through zero, the expectation against \(Z_H1\) at the last site equals the corresponding continuum expectation against \(Z_C1\). This is an allowed concatenation because of the initial blank wait in R2. The latter is at least \(\Pr(A)/2\) since the actual exterior likelihoods are nonnegative. The former is bounded above by \(C(2+|F|)^\beta\Pr(A,X_0\notin F)\) by the first two lines of (R3). This proves the past assertion. Use the final blank, vanishing terminal columns, and stationarity of \(P_\star\) for the future assertion. The steps of the test may be chosen independently of the observed half.

For (R5), first omit the interior observations at times \(1,\dots,N-1\). Let \(A,B\) be cylinders at times \(\le0\) and \(\ge N\) respectively. Insert \(Z_H\) across those \(N\) transitions. The continuum result is at least \(c_0\Pr(A,B)\), since \(Z_C\ge1/2\) and the ordinary gap kernel \(K_\star^N\) has a common finite upper bound by the first heat step. On the hidden side its absolute value is at most \(C(2+|F|)^\beta\Pr(A,B,X_0\notin F)\) by entrywise domination in (R3). Prescribing any word of the interior observations decreases this last probability by a factor no smaller than \(\epsilon^{N-1}\), where \(\epsilon>0\) is the uniform likelihood floor. Since \(N=O(\log(2+|F|))\), this changes only the polynomial exponent. Finite unions, passage to the full sigma algebra and countability of finite site sets prove the simultaneous bounds.

In the mixed case the hidden transition at a tick after discarding the independent schedule index is exactly \(P_\star\). The proof makes no assertion after conditioning on a specific interior schedule, unless a corresponding domination bound holds. The floor can be ensured, for example, by independently refreshing the emission from a fully supported fixed law with any probability strictly between zero and one.

**Consequences.** Replace \(F\) by \(B_l(F)\), of cardinality at most \(C(1+l)^n|F|\). Conditional on the entire observation under (R5), the probability of avoiding \(F\) throughout \([-l,l]\) is at least
\[
                  c(2+|F|)^{-b}(1+l)^{-nb}.                       \tag{R6}
\]
A one-sided version needs only (R4). In particular at a single selector step, for **each** finite word \(w\) of positive probability, even without any lower bound on the hidden emissions,
\[
 \Pr\{X_j\notin F,\ 0\le j\le l\mid Y_{[0,l]}=w\}
                   \ge c(2+|F|)^{-b}(1+l)^{-nb}.
\]
Apply (R4) at the terminal site. This is a polynomial, word-by-word survival statement, stronger than equality of exponential pressure rates. Also each conditional distribution in (R4) or (R5) has infinite Rényi entropy of order \(r\le1/(1+b)\), \(r>0\), with \(b\) its corresponding exponent. If its decreasing masses belonged to \(\ell^r\), they would be \(o(j^{-1/r})\) and their tails \(o(j^{1-1/r})\), contradicting the all-subset lower bound.

## 5. Matrix word tests see the entire operator at infinity

Here arbitrary bounded transported marks suffice. Fix the blank time \(s_0\) as in Section 3 and denote by \(w\) a list of letters with any measured positive intervening gaps. Include the identity as a letter. If \(U_w\) is that list starting and ending with a letter on the continuum, and \(V_w\) its forward hidden list, put
\[
           A_w=K_{s_0/2}U_w K_{s_0/2},
           \qquad B_w=P_{s_0}V_w .
\]
The half steps occur only in the continuum notation. Products join across one actual \(s_0\) step, so stationary scalar word identities hold for the tuples \(A,B\). The continuum tuple is closed under adjoints by reversal and conjugation of the lists. Let \(\mathcal H\) be its closed cyclic subspace from \(1\), reducing all \(A_w\). The notation \(p^\#\) for a square matrix of polynomials reverses products, replaces each list by its formal conjugate reversal, conjugates scalar coefficients and transposes the matrix. Thus \(p^\#(A)=p(A)^*\) on \(\mathcal H\). No such assumption is made on \(B\).

**Theorem R4.** Under either placement deficit above, for every finite square matrix polynomial, including constant terms, the inequality
\[
       \|p(A)|_{\mathcal H^{\oplus r}}\|^2
                  \le \|p^\#(B)\|_{\rm ess}\,\|p(B)\|_{\rm ess}    \tag{R7}
\]
holds, where \(r\) is the matrix size and the hidden operators act on \(\ell^2(\pi)^{\oplus r}\). Moreover for any finite set \(F\), with \(Q_F\) the projection off that set in each summand,
\[
 \|p(A)\|^2
          \le r_{\rm sp}\big(Q_Fp^\#(B)Q_Fp(B)Q_F\big).             \tag{R8}
\]
The left side here and below is on the cyclic subspace. In particular the visible tuple is a completely contractive image of the norm-closed unital operator algebra generated by the hidden tuple paired with its conjugate-reversal adjoint tuple, modulo compact operators. Indeed the second tuple is \(w\mapsto B_{w^\#}^*\). The polynomial norm on this direct sum is the maximum of the two essential norms in (R7), at every matrix size.

**Preparation for the proof.** Fix the neighborhood \(F\), and arbitrary constants \(a,b>0\). For each positive integer \(j\) there are columns \(z_j\) on the sites and \(u_j\) on the continuum with
\[
 \begin{gathered}
 z_j=0\text{ on } B_{\lceil aj\rceil}(F),\qquad
           \|z_j\|_\infty\le C_F(1+j)^C,\qquad
           \|u_j-1\|_2\le e^{-bj},\\
          \pi t(B)z_j=\langle1,t(A)u_j\rangle
                        \quad\text{for all scalar polynomials }t.  \tag{R9}
 \end{gathered}
\]
To see this, use (R3) with the enlarged set \(B_{\lceil aj\rceil+h}(F)\) for \(h=\lceil c_b j\rceil\). This set has only polynomial cardinality in \(j\) by packing. Set
\[
       z_j=P_{s_0}^{h} Z_H1,\qquad
       u_j=K_{(h-1/2)s_0} Z_C1 .
\]
The missing half step is exactly the right half step already in the last factor \(t(A)\), with the constant term handled by stationarity. The mean of \(Z_C1\) is one and its norm is uniformly bounded. The centered heat bound gives (R9) for \(c_b\) large. These extra blank waits cost no hidden norm. In the selector case one can instead use exact preservation of the continuum unit.

**Proof of R4.** Write \(C=p^\#(A)p(A)\), a positive operator of norm \(\lambda\). If \(\lambda>0\), fix \(0<\lambda'<\lambda\). By cyclic density some column of polynomials \(f\) has \(\xi=f(A)1\) with nonzero projection to the spectral interval \((\lambda',\lambda]\). Consequently
\[
                \langle\xi,C^j\xi\rangle\ge c(\lambda')^j .
\]
Replacing the right vector by \(f(A)u_j\) costs at most \(C_f\lambda^j e^{-bj}\), negligible for large enough \(b\). Every expanded word in \(f^\#(p^\#p)^j f\) has length at most \(aj\) for some fixed \(a\). By (R9) the resulting pairing equals
\[
            \pi f^\#(B)
              \big(Q_F p^\#(B) Q_F p(B) Q_F\big)^j f(B)z_j .
\]
Indeed any path visiting \(F\) anywhere during the lists must finish in the zero region of \(z_j\), so all indicated projections may be inserted. The fixed exterior factors have bounded norms and the preparation has polynomial norm. Taking \(j\)-th roots, using the spectral radius formula and sending \(\lambda'\) to \(\lambda\) proves (R8). For \(F\) increasing to all sites, \(\|Q_F D Q_F\|\to\|D\|_{\rm ess}\) for any bounded \(D\). The lower bound follows because the difference has finite rank, and the upper bound follows by approximating \(D\) modulo compacts. Bounding (R8) by the product of the two compression norms proves (R7).

**Corollary R5.** For every such matrix polynomial,
\[
                \sigma(p(A))\subseteq
              \widehat{\sigma_{\rm ess}(p(B))},                   \tag{R10}
\]
where the hat is polynomial hull, equivalently filling bounded holes in the plane. In particular any polynomial identity on the hidden tuple modulo compacts is an actual identity on the visible tuple. This last conclusion also follows immediately from (R7).

For a proof without any Fredholm meromorphy on the hidden side, put \(D=p(A)\), \(E=p(B)\). The continuum operator \(D\) is a scalar matrix tensored with the identity plus a compact operator, since each nonempty anchored list contains positive heat time. Applying the characteristic polynomial of the scalar matrix gives a compact operator, so \(\sigma(D)\) is countable by polynomial spectral mapping.

For arbitrary scalar \(g\) and \(0<s<r_{\rm sp}(g(D))\), choose a circle of radius strictly between these numbers disjoint from the spectrum. The Riesz projection onto the entire outer part is nonzero. Detect it between polynomial columns on \(1\) by cyclic density. For the resulting fixed columns \(f,l\),
\[
    \limsup_{j\to\infty}
       |\langle l(A)1,g(D)^j f(A)1\rangle|^{1/j}>s.
\]
Indeed otherwise the scalar resolvent's Laurent series converges throughout \(|z|>s\). It agrees there with the corresponding matrix element of the resolvent off the spectrum by analytic continuation, since a countable set cannot disconnect this open planar region. Its integral over the difference of a large circle and the chosen one would be zero, contradicting the detected projection. The argument works equally for any positive power of \(g(D)\).

Use (R9) on the scalar pairings so obtained for \(g(D)^l\). The preparation error is at most a fixed constant times \(\|g(D)^l\|^j e^{-bj}\), and \(b\) is arbitrary. Kill visits to \(F\) at each block of \(l\) powers. The same \(j\)-th root argument as in R4 gives
\[
         r_{\rm sp}(g(D))^l\le\|Q_F g(E)^l Q_F\|.
\]
First exhaust the sites, then take \(l\)-th roots and let \(l\to\infty\) in the Calkin algebra. This proves \(r_{\rm sp}(g(D))\le r_{\rm ess}(g(E))\) for every scalar polynomial \(g\), which is (R10). In particular, the line example of asymptotically periodic coefficient arrays from [DE, §3](../dcet-fractals-chaos/directed-extension.md) is excluded already for \(d\ge2\). The translated coefficient obstruction in [the construction continuation, §8](construction2.md) treats a different and larger class for that application.

## 6. Spatial complexity survives conditioning on the entire output

The [fixed-resolution result (S21)](construction2.md) applies to the stationary site distribution and to one-sided conditioning. Here is a two-sided form. Use the positive hidden likelihood floor and the schedule of (R5). Round to a separated lattice as in (S17), with integer sup-norm jump cap \(A\). Record the local table \(c(x)\) of marks and all transition probabilities indexed by displacement for the fixed finite list of times. Fill unused addresses with zero. Put
\[
           L_N(x)=(c(x+z))_{\|z\|_\infty\le AN}.
\]
Let \(b_0\) be the fixed maximum number of transitions between central cuts and take \(D>V_0=(1+2A b_0)^n\), as available for \(n<d\) in the chart and selector cases. The displacement count here needs this numerical packing bound.

**Theorem R6.** There are \(c,C,\delta>0\) such that for almost every two-sided observed history \(y\), for all sufficiently large \(N\) and every set \(U\) of sites,
\[
 \Pr\{X_0\in U\mid Y_{\mathbb Z}=y\}\ge1-e^{-CN}
   \quad\Longrightarrow\quad
       \mathcal N_\delta\{L_N(x):x\in U\}\ge e^{cN}.                \tag{R11}
\]
Covering uses the sup norm. No positive lower bound on nonzero transition probabilities is needed. The onset in \(N\) can depend on the history. The tests can in particular be applied to a fixed, weak, full-support alphabet of likelihoods.

**Step 1. Approximate cancellation.** Fix \(Q\) as in R2 and take a block of length \(N_k=(2Q+b_1)k\), where \(b_1 k\) bounds the unpadded length. For any prescribed \(J>0\), there exist \(\delta,c_0>0\) such that if the arrays \(L_{N_k}(x)\) on \(U\) can be covered by at most \(e^{c_0k}\) balls of radius \(\delta\), one can construct an operator \(Z\) as in (R3), with the row vanishing replaced by
\[
 |Z_H(x,y)|\le e^{-Jk}\quad(x\in U),\qquad
 |Z_H(x,y)|\le C_0^k P_\star^{N_k}(x,y)\quad\text{for all }x,y.    \tag{R12}
\]
The constant \(C_0\) is independent of \(J\). No column vanishing is required.

To see this use the alternating factorization before padding. For each array ball group the relative displacements of the cuts, and also record the displacements to the first cut and after the last. The intervening choices cost at most \(V_0^{k-1}\). The external displacements have only polynomially many possibilities. As in R2, evaluate the length variable at roots of unity, costing only a polynomial factor. The two external blank runs and the final padding can be treated as scalar factors outside the central index product, by fixing their endpoints. In particular they do not increase the number of variables in a column factor.


For fixed relative displacements each column factor uses entries from at most \(k+1\) patches of fixed radius about the indicated cuts or endpoints. Thus at most \(C_1 k\) variables occur, even when \(n>1\). The degree is at most \(C_1 k\), and the sum of absolute coefficients of each such polynomial is at most \(C_2^k\), by bounded branching and the fixed lists. Expand about the ball center in table differences. Retaining degrees at most \(r=\lfloor\alpha k\rfloor\) costs
\[
                 \binom{\lceil C_1 k\rceil+r}{r}
           \le \exp\{O(\alpha\log(2/\alpha))k+o(k)\}
\]
coefficient vectors in the column index. Choose \(\alpha,c_0\) small enough that all retained vectors for all groups, displacements and length evaluations impose fewer than \(D^k\) constraints. A single unit \(v\) kills them all. Each discarded term carries a factor \(\delta^{r+1}\). The number of paths, row norms, coefficient expansion, contraction against \(u,v\), inverse singular-value cost and external sums cost at most \(C_3^k\) in total. To bound center values, drop unused balls and use \(\delta\le1\). Now choose \(\delta\) small enough that \(C_3^k\delta^{r+1}\le e^{-Jk}\). The rest of the construction in R2 uses the exact lists with this \(v\), so the global domination and continuum kernel bounds remain unchanged. This proves (R12).

**Step 2. A common error measure.** Let \(m\) be the full output law. Let \(q_x^-\) be the law of outputs through time zero given \(X_0=x\), and \(q_y^+\) the law from time \(N_k\) onward given \(X_{N_k}=y\). Define a measure on the two exterior halves by
\[
               R_k=\sum_x \pi_x q_x^-\otimes
                                     \sum_{y\in B_{N_k}(x)}q_y^+.
\]
Its total mass is \(O((1+k)^n)\). For exterior cylinders integrate the two endpoint laws against \(\pi_x Z_H(x,y)\). The result is at least \(c_1\) times the ordinary exterior probability by the continuum bound, exactly as for (R5). On starting sites outside \(U\) use the global domination in (R12). Inside \(U\) use \(e^{-Jk}R_k\), since only reachable endpoints can contribute. The latter bound is independent of all ball centers and the chosen annihilator.


Restore the \(N_k-1\) interior symbols by the likelihood floor for the first term and counting measure for the error. On the whole observation space, with \(m_{U^c}(D)=\Pr(Y\in D,X_0\notin U)\), this yields the measure inequality
\[
                c_1 m\le C_4^k m_{U^c}+e^{-Jk}\widetilde R_k,
       \qquad \|\widetilde R_k\|\le C_5^k(1+k)^n,                 \tag{R13}
\]
where \(\widetilde R_k\) is \(R_k\) times counting measure on the missing symbol strings. Choose \(J>\log C_5+1\). The densities of the absolutely continuous parts of \(e^{-Jk}\widetilde R_k\) with respect to \(m\) tend to zero almost surely by summability. They work for every \(U\) at that \(k\).

Take first the countably many preimages of finite unions of balls with rational centers and rational radii at most \(\delta\). Their simultaneous inequalities in (R13) bound the conditional exterior mass below by \(c_1 C_4^{-k}/2\) almost surely for all sufficiently large \(k\). An arbitrary set covered at radius \(\delta/2\) is contained in one such preimage with the same number of balls. This gives (R11) along \(N_k\), and projection to the preceding \(N_k\) gives all large \(N\) after adjusting constants. This proves R6.

The distinction from cardinality alone is that even many sites whose local tables look alike cannot account for all but an exponentially small posterior mass. The statement is compatible with a countably supported posterior, since the mass tolerance decreases with the window size.


## 7. What remains open

The tests provide a form of localization with a precise limitation. Positive-dimensional history experiments, including the countable tests in [the clopen reconstruction theorem](countable.md), recover the **observed** dynamical law under the indicated assumptions. They cannot condition on a hidden return. In a hypothetical dimension-deficient realization, (R4) makes the distinction quantitative. No event of positive probability from the entire observed past can force a visit to a specified finite set at the cut. With a positive likelihood floor and the schedules of (R5), even conditioning on both entire halves cannot do it. The conditional probabilities are bounded below on the exterior for every finite set in a single common full-measure set of histories.

A proof by extracting one localized preparation from observations would therefore need an independent mechanism beyond conditioning or taking a finer generating family. The polynomial obstruction, the essential-operator tests and the necessary rare excursions do not presently give a contradiction for arbitrary irregular directed transitions with very heavy stationary tails.
