# Prediction rank per unit time and uniform sequential testing

The two-history lower bound can be repeated on successive disjoint windows, **uniformly after any preceding record**. This gives finite-sample testing exponents, lower bounds for both orders of relative entropy rate, and the leading converse in stationary mismatch distance. The competitor may vary with accuracy and record length. Even common transition parameters across the windows are unnecessary.

Together with [SS](stationary.md), the lower bounds give exact leading stationary site counts for the character-spanning torus, including the full finite-horizon crossover in Section 11. Sections 6–8 give the corresponding ordinary site results for the generic smooth binary observations of [BP](check-predict.md). Sections 9 and 12–16 separate site count, one-time Shannon entropy, transition entropy and path support. A countable line model can have zero maximum forward log loss per tick while using arbitrarily little entropy. Its stationary tails are necessarily very diffuse.

The geometric consequence is in Sections 16–19. **The least allowed incoming and outgoing degree for arbitrarily accurate finite stationary approximation is \(\lceil e^{\mathcal C(P)}\rceil\)** for the intrinsic rate of [T1](tails.md). On a nonnegatively Ricci-curved closed manifold of dimension four the sharp universal degree is 16. The resolving families on closed hyperbolic four-manifolds, and an explicit product with a surface made from two spheres and four necks, require exactly 17 at sufficiently small positive ticks. These degrees give corresponding necessary bounds for exact countable models. The approximating models have no prescribed common Euclidean jump cap.

## 1. Quantifiers and answer

Use [PC](predict.md) with one tick \(\tau>0\), visible rank \(k\), alphabet spanning every character in its finite joint support \(S\), lattice \(\Lambda\), cost \(A\) and lattice-normalized volume \(V\). The underlying heat step on characters is \(K e_p=e^{-\tau Q(p)} e_p\). Let \(P_N\) be the stationary law of the first \(N\) observations. Write
\[
                   M(u)=V\left(\frac{u}{2\tau}\right)^{k/3}.
\]
A probability on a finite block has rank at most \(m\) across a cut when the matrix indexed by the words before and after that cut has ordinary rank at most \(m\). An \(m\)-site hidden Markov model with independent site emissions has this property by conditioning on the separating state. This remains true for time-dependent parameters, arbitrary initial distributions, and the analogous edge-emission model cut between successive edges. The converse uses only rank.

Consider a stationary approximant \(Q'\) with at most \(m\) sites and block laws \(Q'_N\). Let \(\bar d(P,Q')\) be the infimum of the single-tick disagreement probability over stationary joinings. For finite records write
\[
 \begin{split}
 e(P_N,Q'_N)&=\sum_w\min(P_N(w),Q'_N(w))=1-\|P_N-Q'_N\|_{\rm TV},\\
 F(P_N,Q'_N)&=\sum_w\sqrt{P_N(w)Q'_N(w)} .
 \end{split}
\]
The optimal equal-prior testing error is \(e/2\). Total variation is the supremum over events. Define each per-tick rate by the lower limit of \(N^{-1}\) times its indicated nonnegative cost.

**Theorem BD.** As \(u\to\infty\), each of the following requirements at tolerance \(e^{-u}\) forces the stated lower bound, uniformly over the approximating models.

* For \(\bar d\), the lower bound is \(m\ge(1-o(1))M(u)\).
* For either direction of relative entropy per tick, for \(-\log e\) per tick, or for \(-\log F\) per tick, the lower bound is \(m\ge(1-o(1))M(u/2)\).
* For total variation at most \(e^{-u}\) on a horizon \(N\), the lower bound is \(m\ge(1-o(1))M(u+\tfrac12\log N)\) whenever \(N/(u+\log N)^{1/3}\to\infty\). The same statement covers all word laws up to that horizon in block total variation, since shorter marginals cost no more. With any fixed horizon tolerance strictly between zero and one, the bound is \(m\ge(1-o(1))M(\tfrac12\log N)\) as \(N\to\infty\).
* If the **total** relative entropy in either direction on this horizon is at most \(e^{-u}\), the corresponding count is \(m\ge(1-o(1))M((u+\log N)/2)\) in the same regime.

The rate results use only a rank restriction on finite records and so apply to nonstationary approximants as well. A rate bound is imposed before sending the tolerance to zero. The finite-record inequalities below also allow the model to depend on \(N\). The claim for finite-dimensional matrix representations is about the ordinary rank of the probabilities, even if their internal factors are signed.

Every leading count in BD is attained by ordinary stationary site models by [SS](stationary.md) and the upper comparisons of Section 8.1. A mixture approximation of the two **infinite** halves at one cut in [PP](predict.md) need not fit a common stationary model. Conversely two different stationary ergodic laws have total variation tending to one on full consecutive records, by comparing empirical frequencies of any distinguishing word. Uniform small block total variation over every horizon is consequently a much stronger demand than a small per-tick error.

## 2. Exact discrete costs and a short window after every past

Let
\[
       A_*(p)=\min\left\{\sum_{j=1}^m Q(v_j):
          v_0=0,\ v_m=p,\ v_j-v_{j-1}\in S\right\},\qquad A_*(0)=0.
\]
A minimum exists. Below any fixed cost the visited lattice points lie in a finite ball, and loops can be erased. The comparison in [PC §1](predict.md) gives
\[
       A_*(p)=A(p)+o(|p|^3),\qquad
       \#\{p:A_*(p)\le R\}\sim V R^{k/3}.                                \tag{BD1}
\]
For the lower estimate there one may pad a reversed path by zeros at its end. In particular \(c|p|^3\le A_*(p)\le C|p|^3\) for nonzero lattice points.

An exact minimizing path can be chosen of length at most \(C(1+|p|)\). Its prefixes also minimize, so at each visited \(v_j\) the accumulated cost equals \(A_*(v_j)\le A_*(p)\), and every radius is \(O(1+|p|)\). In the shell \(a\le |v_j|<2a\), the accumulated cost through the **last** visit is at most \(C'a^3\). Each visit costs at least \(c'a^2\). Summing the resulting \(O(a)\) counts over dyadic shells starting at the shortest nonzero lattice length proves the assertion, after removing repeated zeros.

Fix a large \(R\), put \(E_R=\{p:A_*(p)\le R\}\), \(D_R=|E_R|\). Use the exact minimizing paths for these labels, padded by initial zero increments to a common length \(h=O(R^{1/3})\). The increment \(a\) is read by a fixed bounded complex linear combination of the letters with conditional mean \(e_a\). For zero use the constant. Form the product statistic \(\psi_p\) in **reverse order of the increments** on an outward half record, without dividing by any heat factors. Its sup norm is at most \(C^h\), and its conditional mean given the central state is \(e^{-\tau A_*(p)}e_p\).

Consider a block containing \(b\) initial unused observations, \(h\) past observations, one central observation which is omitted, and \(h\) future observations. Condition on any record before that entire block. In the past half read outwards from the center towards its beginning, and in the future half read forwards. Before the first used past observation the distribution at its smooth state has a density \(g\) whose Fourier coefficients satisfy
\[
                     \widehat g(0)=1,\qquad
                     |\widehat g(a)|\le e^{-\tau b Q(a)}.                \tag{BD2}
\]
Indeed the earlier data supply only a probability for the starting state and at least \(b\) unused heat steps. Work on the effective torus. This applies even if an arbitrary initial probability is supplied instead of the stationary distribution, provided the unused steps are present.

Let \(G_{pq}=\mathbb E[\overline{\psi_p(\text{past})}\psi_q(\text{future})]\) in this conditional law, marginalizing all unused observations. Write \(v_{p,j}\) for the padded positions on the path to \(p\). Reversing the past kernel with respect to Haar measure inserts \(g\) at the first chronological past position. Applied to the Fourier mode \(q-p\) there, the past product reaches \(q\) with successive positions \(v_{p,j}+q-p\). Integrating against the future test gives
\[
 G_{pq}=\overline{\widehat g(q-p)}\,
             \exp\left[-\tau A_*(q)-\tau\sum_{j=1}^h Q(v_{p,j}+q-p)\right].
\]
After right multiplication by the diagonal \(e^{2\tau A_*(q)}\) its diagonal entries equal one. Off the diagonal use the exact inequality
\[
              A_*(q)\ \le\ A_*(q-p)+\sum_{j=1}^h Q(v_{p,j}+q-p),         \tag{BD3}
\]
obtained by first walking to \(q-p\) optimally and then appending the translated path. The corresponding entry is bounded by
\[
                      \exp\{-\tau[bQ(q-p)-A_*(q-p)]\}.
\]
Choose \(b=\lceil C_0 R^{1/3}\rceil\) with \(C_0\) large enough that \(A_*(a)\le b Q(a)/2\) on \(E_R-E_R\). This uses the cubic upper and quadratic lower bounds. Every off-diagonal row and column sum is then at most \(\sum_{a\ne0} e^{-\tau b Q(a)/2}=o(1)\). The rescaled matrix has smallest singular value at least \(1/2\). In particular
\[
                              s_{\min}(G)\ge\tfrac12 e^{-2\tau R}.         \tag{BD4}
\]

The order \(R^{1/3}\) of the unused interval matters. Bounding the perturbation by the maximum individual cost of the tests before rescaling could have required a much longer interval. Exact path concatenation in (BD3) controls the error separately at each difference frequency.

**Uniform window lemma.** There are \(L_R=b+2h+1=O(R^{1/3})\) and
\[
       \Delta_R=\frac{e^{-2\tau R}}{4D_R C^{2h}}
                       =\exp[-2\tau R-O(R^{1/3})]                         \tag{BD5}
\]
such that the next \(L_R\)-block law after **any prior record** is at total variation distance at least \(\Delta_R\) from every law of rank below \(D_R\) across the indicated central cut.

Indeed the test matrix of the competitor has rank below \(D_R\), since the unused observations can be marginalized on their respective sides of the cut. Its operator norm difference from \(G\) is at most \(2D_R C^{2h}\) times the block total variation distance. Equation (BD4) proves the lemma. The cut may be immediately before or immediately after the omitted central reading. Even a rank assumption conditional on the preceding blocks suffices. A global rank bound across that cut implies the conditional one by selecting the prefix rows, summing unused suffix columns and normalizing.

## 3. Independent binary experiments from conditional gaps

Here is a convenient testing principle with a finite-horizon square-root gain. Suppose \(P_N,Q'_N\) are arbitrary probabilities on \(N\) letters. Choose successive disjoint blocks in time order. At each common positive prefix suppose their conditional laws for the next chosen block, given all letters before it, have total variation distance at least \(\Delta_j\in[0,1]\). There is one randomized transformation of the record, the same under either law, giving independent bits with respective probabilities
\[
                          \tfrac12+\Delta_j/4,\qquad
                          \tfrac12-\Delta_j/4.                            \tag{BD6}
\]
The transformation may use both known laws.

For the proof, at the given prefix choose an event in the block with probabilities \(a,b\) such that \(a-b\ge\Delta_j\). If \(\Delta_j>0\), generate a one with probability
\[
                \frac12+\frac{\Delta_j}{2(a-b)}
                             \left({\bf1}_{\rm event}-\frac{a+b}{2}\right).
\]
This lies in \([0,1]\) and has the required two means. For zero gap use a fair coin. On a prefix belonging to only one of the two laws output directly at its required mean. Use independent coins at successive stages. Conditional on the past, including all previous randomizations, the resulting probability is the prescribed constant. This proves independence.

Put \(A=\sum_j\Delta_j^2\). Data processing gives
\[
 \begin{split}
  \min\bigl\{D(P_N\Vert Q'_N),D(Q'_N\Vert P_N)\bigr\}&\ge A/2,\\
                         e(P_N,Q'_N)\le F(P_N,Q'_N)&\le e^{-A/8},\\
             \|P_N-Q'_N\|_{\rm TV}&\ge c\min(1,\sqrt A).                 \tag{BD7}
 \end{split}
\]
Indeed the Bernoulli probabilities differ by \(\Delta_j/2\). Their relative entropy is at least twice the squared difference, and their affinity is \(\sqrt{1-\Delta_j^2/4}\). For the last bound when \(A\) is small use independent fair signs \(x_j\) as reference and put \(a_j=\Delta_j/2\). Half the difference of the two product densities is
\[
        Z=\tfrac12\left[\prod_j(1+a_jx_j)-\prod_j(1-a_jx_j)\right].
\]
Its linear part \(Z_1=\sum_j a_jx_j\) has second moment \(v=\sum_j a_j^2=A/4\) and fourth moment at most \(3v^2\), hence \(\mathbb E|Z_1|\ge\sqrt{v/3}\) by interpolation. Orthogonality of the distinct sign monomials gives \(\mathbb E|Z-Z_1|^2\le\sum_{m\ge3}v^m/m!=O(v^3)\). Therefore \(\mathbb E|Z|\ge c\sqrt A\) for small \(A\). Away from zero use \(1-e^{-A/8}\). This also proves the square-root bound for unequal gaps.

There is an elementary variant for mean one-step prediction loss. Extend the conditional distributions at null prefixes arbitrarily to probability vectors. Let \(d_i\) be the total variation of the two one-step kernels at the actual prefix. By telescoping the law of a block at each fixed prefix and using stochasticity after the changed letter, the conditional block discrepancy is at most the sum of the expected \(d_i\) within it, with the prefixes sampled from the first law. Either law can be used as first. The same assertion holds at an exclusive prefix only if a block discrepancy is imposed for the chosen extensions there. For genuine comparisons after every prefix this gives
\[
             \sum_{i=1}^N\mathbb E d_i\ge\sum_j\Delta_j.                 \tag{BD8}
\]

## 4. Finite-sample and rate converses

For the uniform window lemma choose \(n=\lfloor N/L_R\rfloor\) successive blocks. If the competitor has rank below \(D_R\) across all the chosen cuts, (BD7) applies with \(A=n\Delta_R^2\). This proves the relative entropy and testing estimates at finite \(N\), including for a different competitor at each horizon. At rank-deficient cuts alone one can use just the corresponding subset of the blocks. If the models are compared by mean one-step predictive total variation, (BD8) applies to positive finite-state predictors, or with any extension at null prefixes whose corresponding block laws retain the rank bound.

For stationary mismatch, any coupling puts probability at least \(\Delta_R\) on at least one disagreement within a chosen block, by its marginal laws. Thus
\[
            \bar d(P,Q')\ge\Delta_R/L_R.
\]
The same argument gives expected total Hamming error at least \(n\Delta_R\) for arbitrary couplings of the finite records. For this unconditional version use the global rank bound on each cut. The conclusions do not depend on taking the infimum over stationary couplings versus a particular stationary coupling.

Consequently every rate in the second assertion of BD is at least \(c\Delta_R^2/L_R\), and the stationary mismatch rate is at least \(\Delta_R/L_R\). A given upper tolerance \(e^{-u}\) is incompatible with fewer than \(D_R\) states when \(2\tau R=(1-\eta)u/2\) for the information or testing rates, or \((1-\eta)u\) for mismatch, with any fixed \(0<\eta<1\) and large \(u\). Use (BD1) and then decrease \(\eta\) to zero.

For horizon total variation take \(2\tau R=(1-\eta)(u+\tfrac12\log N)\). If \(N/L_R\to\infty\), then
\[
        \log(\sqrt n\,\Delta_R)
          \ge -u+\eta(u+\tfrac12\log N)-O((u+\log N)^{1/3}).
\]
Use (BD7), with the exponential overlap estimate for fixed tolerance. For total relative entropy take \(2\tau R=(1-\eta)(u+\log N)/2\) and use the first line of (BD7). This proves the remaining assertions of BD.

## 5. A single-record test against an unknown finite-rank process

The binary tests above used two known laws. There is also one common test against an unknown alternative, even with no mixing hypothesis on it.

Let a one-sided process \(Q'\) have predictive linear rank at most \(m\) when the signed measures
\[
          v_w(B)=Q'\{\text{prefix }w,\ \text{remaining sequence in }B\}
\]
span a real vector space of dimension at most \(m\), including the empty prefix. This is equivalent to the corresponding infinite word Hankel matrix having rank at most \(m\), since cylinders separate finite signed measures. Every homogeneous \(m\)-site hidden Markov model with arbitrary initial distribution belongs to the class, and so do more general finitary laws with signed linear representations. Its finite records have rank at most \(m\) across every contiguous cut.

**Theorem BT.** For the torus experiment define
\[
             a_m=2\tau(m/V)^{3/k}.
\]
For every fixed \(\eta>0\), one record of length \(N=\lceil\exp((2+\eta)a_m)\rceil\) suffices for a common test of \(P\) against **all** processes of predictive linear rank at most \(m\), with both errors tending to zero uniformly as \(m\to\infty\).

**A quantitative net.** Put \(b\) for the raw alphabet size. In the span of the \(v_w\), of actual dimension \(r\le m\), use the total variation norm of signed measures (total mass of the variation measure). The linear maps \(S_i\) restrict the first coordinate to letter \(i\) and remove it. They preserve the span and satisfy
\[
               \sum_i\|S_i z\|=\|z\|.
\]
Choose a basis of unit vectors maximizing the absolute determinant in any fixed coordinates. In that basis the supremum of coordinate absolute values is at most the norm, by replacing one determinant column, and the norm is at most the sum of the coordinate absolute values. The matrices of \(S_i\), the initial vector \(v_\varnothing\) and the final functional of total mass all have entries in \([-1,1]\).

For two processes using these normalizations at the same dimension, suppose corresponding entries differ by at most \(\delta\). The sum of the absolute differences of their \(N\)-word probabilities is at most
\[
                              (2r+N b r^2)\delta .                         \tag{BT1}
\]
To see this, telescope the products. At a changed transition, use the first norm for all prefix vectors and the second norm for the output of the difference. For each letter the difference sends \(z\) to a vector of second norm at most \(r^2\delta\|z\|\). All suffix operations together cost at most that norm after summing their absolute outputs by the displayed identity. Prefix norms sum to one. The boundary changes cost at most \(r\delta\) each. This proves (BT1) without any uniform equivalence between the bases of different processes.

Partition the parameter cubes accordingly, taking one actual law from each occupied cell for every \(r\le m\). This gives a finite net of total variation radius \(\zeta\) on \(N\)-records, of log cardinality at most
\[
                  C b m^2\log(C b m^2 N/\zeta).
\]
No positivity decision procedure for arbitrary signed matrices is used or claimed.

Take \(R\) such that \(2\tau R=(1+\eta/4)a_m\). Then \(D_R>m\) for all large \(m\). By (BD7) the affinity between \(P_N\) and every net point is at most
\[
             \exp\left[-\exp\big((\eta/2-o(1))a_m\big)\right].
\]
Reject the target if any net likelihood is at least the target likelihood. For each pairwise likelihood test the probability of either error is bounded by its affinity. The target error of the union is at most the sum of these bounds, which tends to zero even with \(\zeta=1/m\). Under an arbitrary alternative apply its nearest net test and add \(\zeta\). This proves BT.

A reverse testing bound for this single-record experiment must use a genuine compatible process. For any sequence of rank-\(m\) laws \(Q^{(m)}\) satisfying
\[
 D(P_N\Vert Q^{(m)}_N)\le C N \exp[-(2-o(1))a_m]+o(1)
\]
uniformly through \(N\le \exp((2-\eta)a_m)\), no such distinction with both errors at most \(1/3\) is possible there, by Pinsker. [SS, item 2](stationary.md) gives precisely this estimate with ordinary stationary sites, using action \((1-o(1))a_m\) chosen so the site budget is at most \(m\). Hence the minimum one-record length for both error caps \(1/3\) has log asymptotic to \(2a_m\), both against ordinary stationary \(m\)-site laws and against the full rank-\(m\) class. A single-cut factorization alone would not supply this conclusion.

The homogeneity or global linear rank condition matters for a **common** test. For a different arbitrary time-dependent model at each horizon, deterministic point masses on every word are one-state models with time-dependent emissions. Their convex hull contains \(P_N\). No common test can distinguish all of them from \(P_N\) with both errors below \(1/2\), even though the pairwise bounds (BD7) hold.

## 6. A sharp conversion to ordinary site emissions for binary smooth laws

There is an additional upper construction relevant to the smooth converse. For a **binary** observation it removes the possible factor two between transition and site emission in [the adjacent-cut construction BP, Sections 10–11](check-predict.md). The sites constructed here are directed. With more letters it gives a cost of at most \(\lceil b/2\rceil\) times the retained dimension, plus lower-order terms.

### 6.1. Positive rank-one factorization with a small common tail

Consider a real Hilbert space of functions on a compact probability space with orthonormal basis \(v_1=1,v_2,\ldots\). Let \(T_i\), \(1\le i\le b\), be positive semidefinite self-adjoint operators with continuous kernels bounded uniformly below by a positive number. Assume \(\sum T_i\) preserves 1 and
\[
       |\langle v_j,T_i v_k\rangle|\le d_j d_k,\qquad
       a_j=d_j\|v_j\|_\infty,\quad \sum_j a_j<\infty.                      \tag{BS1}
\]
The basis functions are real and bounded. The kernel series represent the original kernels almost everywhere. Let \(P_m\) project onto the first \(m\) basis vectors.

**Theorem BS.** For every sufficiently large \(m\), one ordinary stationary directed site model realizes exactly the probabilities
\[
           p_m(w)=\langle1,(P_m T_{w_1} P_m)\cdots
                                     (P_m T_{w_N} P_m)1\rangle
\]
with at most \(\lceil b/2\rceil m+O(1)\) sites. If \(a_j\le C e^{-c j^\beta}\) for some \(\beta>0\), one can instead use at most \(\lceil b/2\rceil m+o(m)\) sites with stationary Shannon entropy bounded independently of \(m\). Both versions can use transition probabilities uniformly comparable with the destination stationary probabilities.

We seek an exact factorization of the compressed kernels of the form
\[
            P_m T_i P_m=\sum_z \ell_z(i)\,u_z\otimes v'_z,
             \qquad u_z,v'_z>0,\quad \sum_i\ell_z(i)=1 .                \tag{BS2}
\]
All inequalities on functions can be taken almost everywhere. Here \(u\otimes v\) has kernel \(u(x)v(y)\). Atoms assigned to a single letter may have deterministic emission.

Fix a large head through index \(h\), and use \(D=P_m-P_h\) for the remaining coordinates. Group letters in pairs, adding a zero operator to a singleton. For a pair \(i,j\) write \(B_i=D T_i D,\ B_j=D T_jD,\ B=B_i+B_j\). Simultaneously decompose
\[
       B_i=\sum_\alpha \ell_\alpha(i)\,w_\alpha\otimes w_\alpha,\qquad
       B_j=\sum_\alpha \ell_\alpha(j)\,w_\alpha\otimes w_\alpha ,
              \qquad \ell_\alpha(i)+\ell_\alpha(j)=1.
\]
Indeed take an orthonormal eigenbasis \(e_\alpha\) for \(B^{-1/2}B_iB^{-1/2}\) on the range of \(B\), and set \(w_\alpha=B^{1/2}e_\alpha\). The eigenvalues lie in \([0,1]\) and are the weights for \(i\). The number used is at most \(m-h\). With \(S_h=\sum_{n>h}a_n\), Minkowski in the \(\alpha\) variable gives
\[
  \left(\sum_\alpha\|w_\alpha\|_\infty^2\right)^{1/2}
     \le\sum_{h<n\le m}\|v_n\|_\infty\sqrt{\langle v_n,Bv_n\rangle}
     \le\sqrt2 S_h .                                                       \tag{BS3}
\]
This estimate does not require any individual coordinate bound on the new eigenbasis.

In (BS2) use one state for each pair summand, giving the other letters weight zero, with both factors equal to \(w_\alpha+t_\alpha 1\) where \(t_\alpha=2\|w_\alpha\|_\infty\). Omit zero summands. This lifts each factor to a positive function of mean \(t_\alpha\) with ratio to its mean in \([1/2,3/2]\). The desired high-high block is unchanged. For each letter its extra constant term costs at most \(8S_h^2\). The additional mixed terms are \(1\otimes g_i+g_i\otimes1\), with
\[
                g_i=\sum_\alpha \ell_\alpha(i)t_\alpha w_\alpha,
                     \qquad \|g_i\|_\infty\le4S_h^2 .
\]

The mixed block still needed for letter \(i\) is therefore
\[
       P_h T_i D-1\otimes g_i
              =\sum_{n\le h}v_n\otimes z_{in},
        \quad z_{in}=D T_i v_n-{\bf1}_{n=1}g_i ,
\]
and its transpose. The sum of the products \(\|v_n\|_\infty\|z_{in}\|_\infty\) is at most \((\sum a_n)S_h+4S_h^2\). Any nonzero signed rank-one term \(u\otimes v\) can be implemented with two states assigned to its letter, at a constant-kernel cost:
\[
 \frac{AB}{2}\sum_{\sigma=\pm1}
            (1+\sigma u/A)\otimes(1+\sigma v/B)
        =AB\,1\otimes1+u\otimes v,
        \qquad A=2\|u\|_\infty,\quad B=2\|v\|_\infty .                   \tag{BS4}
\]
All factors are uniformly comparable to their means.

For each letter subtract the accumulated constant-kernel cost from \(P_h T_i P_h\). It is \(O(S_h+S_h^2)\) and the head kernels converge uniformly in essential supremum to the strictly positive kernels by (BS1). Thus for a single fixed sufficiently large \(h\) the remaining kernels are bounded above and away from zero uniformly in \(m\).

Inside \(\operatorname{span}\{v_1,\ldots,v_h\}\) take the closure of the row vectors for all the remaining kernels, discarding exceptional null sets. It is compact and lies inside the open cone of functions with strictly positive essential infimum. Cover it by the interiors of finitely many small simplices whose vertices are in the same cone. The convex hull of their vertices contains the compact set in its interior. The barycentric weights can be chosen measurably and bounded away from zero. Indeed subtract a small fixed amount of the uniform vertex average and renormalize, keeping every row inside the hull. Represent the result by the first containing simplex from a finite triangulation and restore the uniform weights. This expresses each kernel as a sum of positive factors, the first depending on the row argument through these weights and the second a fixed vertex. All factors are uniformly comparable with their means. This finishes (BS2) with the stated additive state cost.

### 6.2. The stationary sites and the entropy refinement

Normalize both factors in every term to have integral one, writing \(\hat u_z,\hat v_z\) for the results and \(\pi_z\) for the product of their original integrals. Both \(\sum_z\pi_z\hat u_z\) and \(\sum_z\pi_z\hat v_z\) equal one by preservation of the constant on both sides. Put
\[
                    T(z,z')=\pi_{z'}\langle\hat v_z,\hat u_{z'}\rangle .
\]
It is stochastic, preserves \(\pi\), and is uniformly comparable to the destination probability by the bounds on the normalized factors. Emit \(\ell_z\) at site \(z\). Expanding a product of (BS2) proves the exact stationary formula claimed in BS.

Now assume stretched-exponential decay in (BS1). Let \(h=\lfloor m^{1/3}\rfloor\), and first perform the pair and mixed constructions as before. For the remaining head use a **fixed** smaller head \(h_0\), paying individually by (BS4) for all entries of the head that touch indices \(h_0<j\le h\). The scalar budget from these entries is at most \(C(\sum a_j) S_{h_0}\), so \(h_0\) can be chosen once with a positive residual kernel as before. The positive simplex construction is used only on this fixed head. This costs \(O(h^2)=o(m)\) extra states.

The total masses of the high pairs and the mixed corrections at \(h\) are \(O(S_h^2+S_h)\), by (BS3)–(BS4). Their contribution to Shannon entropy tends to zero since this mass decreases faster than every inverse power of \(m\), and the number of states is \(O(m)\). The individual corrections inside the head have masses at most \(C a_i a_j\) for each pair of basis indices, with bounded multiplicity. Their entropy is bounded by summing, for example, the square roots of those upper bounds. The fixed residual contributes only a bounded amount. This proves the entropy refinement. More generally this argument bounds the stationary Rényi entropies of every fixed positive order, since the initial tiny mass absorbs every polynomial in \(m\).

The same bookkeeping works for an exact countable stationary realization without any jump bound. Expand all entries outside a sufficiently large fixed head by (BS4), without a final truncation. Absolute convergence and the small constant budget give (BS2) with countably many states. Under the stretched-exponential hypothesis this yields finite entropy of every positive order.

## 7. A transfer theorem for general smooth sources

Suppose the target process is a stationary observation of a Markov chain with a one-step probability minorant of mass \(\alpha>0\). In particular this holds at every positive tick of ordinary heat on a closed connected manifold, for any finite observation alphabet. Let \(E_L(m)\) be the least total variation distance of its length-\(L\) law from probabilities of ordinary rank at most \(m\) across a specified internal cut. An omitted central observation is permitted by marginalizing it after taking the cut. The following transfer uses no torus structure.

**Theorem BG.** Consider disjoint consecutive intervals \(I_j\) of a record, not necessarily covering it. Suppose \(Q'_N\) has rank at most \(m_j\) across the respective cuts of the full record. Write \(d_j=E_{|I_j|}(m_j)\) for the corresponding targets and \(C_\alpha=1+1/\alpha\). Then for any probability \(R_N\) on records,
\[
   \left(\sum_j d_j^2\right)^{1/2}
       \le C_\alpha\sqrt{D(R_N\Vert P_N)/2}
                  +\sqrt{D(R_N\Vert Q'_N)/2}.                           \tag{BG1}
\]
In particular with \(A=\sum_jd_j^2\),
\[
 \begin{split}
   D(P_N\Vert Q'_N)&\ge2A,\qquad
   D(Q'_N\Vert P_N)\ge 2A/C_\alpha^2,\\
              -\log F(P_N,Q'_N)&\ge A/(1+C_\alpha^2).                   \tag{BG2}
 \end{split}
\]
There is no extra gap between the intervals and no burn-in cost for these bounds.

**Proof.** If \(D(R_N\Vert Q'_N)<\infty\), reweight the prefix on the left of each cut from its \(Q'_N\) law to its \(R_N\) law, retaining the conditional \(Q'_N\) future. This rescales rows of the joint probability matrix. Restricting to \(I_j\) by summing the outside letters then gives a probability of rank at most \(m_j\). On that interval the relative entropy of the \(R_N\) marginal with respect to this approximation is at most the sum of the one-step conditional divergences of \(R_N\) from \(Q'_N\) in the **right part** of \(I_j\). Indeed keep the entire prefix when computing this divergence and apply the chain rule, then marginalize. By Pinsker the squared total variation errors sum to at most \(D(R_N\Vert Q'_N)/2\).

For the other contribution put \(b_j=\|R_{I_j}-P_{I_j}\|_{\rm TV}\). On each interval choose a \([0,1]\)-valued test \(f_j\) whose two means differ by \(b_j\), with the larger mean under \(R_N\). Under \(P_N\) the sum \(Z=\sum_j u_j f_j\) satisfies
\[
                 \log\mathbb E\exp(Z-\mathbb E Z)
                         \le C_\alpha^2\sum_j u_j^2/8.
\]
Indeed reveal the target latent path and observations through the end of each interval in order. The conditional range of each Doob difference is at most
\[
      |u_j|+\sum_{h>j}(1-\alpha)^{h-j-1}|u_h|,
\]
by the total variation contraction between the latest revealed state and a later block. This bound also covers omitted gaps between intervals. Apply the bounded-variable exponential inequality conditionally and the triangle inequality in \(\ell^2\) to the translates of \((|u_j|)\). The entropy variational inequality gives \(\sum u_j b_j\le D(R_N\Vert P_N)+C_\alpha^2\sum u_j^2/8\). Optimizing yields \(\sum b_j^2\le C_\alpha^2D(R_N\Vert P_N)/2\). The two estimates and the triangle inequality prove (BG1).

Use \(R_N=P_N\) and \(R_N=Q'_N\) for the two direct bounds. For the last choose \(R_N\) proportional to \(\sqrt{P_N Q'_N}\) on the common support, so the sum of the divergences equals \(-2\log F\), and use Cauchy–Schwarz. If the support is disjoint the assertion is automatic.

### 7.1. Consequences

For a sequence with \(a_m\to\infty\), assume there are block lengths \(L_m\) with \(\log L_m=o(a_m)\) and
\[
                         E_{L_m}(m)\ge e^{-(1+o(1))a_m}.                 \tag{BG3}
\]
Then every stationary model with at most \(m\) sites has mismatch distance at least \(e^{-(1+o(1))a_m}\) by one block. Its relative entropy rates in both directions and its two testing exponents are at least \(e^{-(2+o(1))a_m}\) by (BG2). If \(a_m/\log m\to\infty\), BT extends with the same \(a_m\) by (BT1) and (BG2) to all rank-\(m\) processes.

A general conditional version of (BD5) follows by prepending \(O(1+a_m)\) unused ticks to the window in (BG3). At an arbitrary prior the initial distribution then differs from stationary by less than half the displayed separation in total variation. Marginalizing those unused ticks gives the uniform window lemma with this extra length and half the separation. This is enough for the finite-horizon square-root gain (BD7) at any exponentially long horizon. At short horizons a single unconditional cut remains available without that extra length.

In the smooth and analytic generic classes of [BP, Sections 7, 9 and 10](check-predict.md) use the **adjacent** cut, obtaining (BG3) with
\[
   a_m=\tau\left(1+\frac{2}{b^{2/d}-1}\right)
                              (m/V_X)^{2/d},
       \qquad V_X=\frac{\omega_d\,\operatorname{vol}(X)}{(2\pi)^d}.
                                                                         \tag{BG4}
\]
Here \(b\) is the spanning alphabet size and the coordinate conventions are those of BP. The inverse tests there only need \(O(\log m)\) letters per half. The coefficient would change if one insisted on omitting one tick. The use of (BG4) is conditional on the stated BP hypotheses and estimates, not on a universality assumption for all smooth sensors.

## 8. Coupling, forward and reverse rates

For finite-word laws \(P,Q'\) on a common alphabet write \(p(\cdot\mid u),q(\cdot\mid u)\) for the next-letter kernels. Assume the reference \(P\) has a uniform positive floor and a summable sequence \(r_j\in[0,1)\) bounding the total variation of its two predictions for same-length histories with a common suffix of \(j\) letters. This holds for a finite observation of positive heat at fixed time, once absent letters have been removed. Indeed the kernels \(K^{1/2}M_{f_i}K^{1/2}\) have uniform positive lower and finite upper bounds. After a common letter the ratios of unnormalized filtering densities are bounded above and away from zero, taking normalized inputs. Each further common letter contracts their range geometrically since every averaging kernel for these ratios minorizes a fixed positive multiple of the current normalized second density. Normalizing at the end gives geometric forgetting. For small \(j\) use the common letter floor to keep the bound strictly below one.

**Theorem BC.** Put \(c_*=\prod_{j\ge0}(1-r_j)>0\). For any \(Q'_N\) couple the two records so that
\[
 \mathbb E d_{\rm Ham}(Y,Z)
  \le c_*^{-1}\sum_{j=1}^N
       \mathbb E_{Q'}\|p(\cdot\mid Z_{<j})-q(\cdot\mid Z_{<j})\|_{\rm TV}
  \le c_*^{-1}\sqrt{N D(Q'_N\Vert P_N)/2}.                                \tag{BC1}
\]
For stationary \(Q'\) this implies
\[
             \bar d(P,Q')\le c_*^{-1}
                \sqrt{\liminf_N N^{-1}D(Q'_N\Vert P_N)/2}.               \tag{BC2}
\]

Indeed use maximal couplings successively. Given the two pasts, the probability of disagreement is at most the current discrepancy evaluated along \(Z\) plus \(r_j\) for the current common-suffix length \(j\). When the two histories are identical only the discrepancy is needed. Split the disagreement event by an auxiliary randomization into primary events of conditional probability at most that discrepancy and secondary ones of conditional probability at most \(r_j\). Choose no secondary event when the histories are identical.

After any disagreement, the conditional probability that the next disagreement, if one occurs before the horizon, is secondary is at most \(1-c_*\), counting no further disagreement as no secondary one. To see this, the successive conditional secondary hazards until the next disagreement are at most \(r_0,r_1,\ldots\). The chance of a secondary disagreement before a primary one is bounded above by removing the primary hazards. Formally use backward induction with bound \(1-\prod_{i=j}^{j+h-1}(1-r_i)\) for the remaining \(h\) trials at suffix length \(j\). The first disagreement must be primary. Summing over possible preceding disagreement times bounds the expected number of secondary disagreements by \(1-c_*\) times the expected total count. This proves the first inequality, and conditional Pinsker and the chain rule prove the second.

For (BC2), extend each finite coupling to a two-sided coupling using conditional laws of the two stationary processes outside the tested interval. Average its translates so the origin runs uniformly over that interval. A subsequential weak limit at the lower rate is stationary, has the prescribed marginals and has mismatch bounded by the right side of (BC2).

### 8.1. Turning a uniform predictor into all the upper bounds

If the prediction discrepancy is at most \(\epsilon\) for every finite history, (BC1) and time averaging give \(\bar d\le\epsilon/c_*\). For \(\epsilon\) below half the reference letter floor, both one-step laws have a common positive floor. The bound on relative entropy by the chi-squared divergence and the chain rule in either direction give
\[
       \max\{D(P_N\Vert Q'_N),D(Q'_N\Vert P_N)\}\le C N\epsilon^2.
\]
It follows that record total variation is at most \(C'\sqrt N\,\epsilon\). Jensen's inequality gives \(F\ge \exp[-D(P_N\Vert Q'_N)/2]\). Since \(F\le\sqrt{e(2-e)}\) by Cauchy–Schwarz on the minimum and maximum densities, \(e\ge F^2/2\). Both testing exponents are consequently bounded above by \(C\epsilon^2\).

For a general stationary approximation, reverse relative entropy per tick is also bounded by a modulus of mismatch. If \(P\) is a positive heat source, all its transfer kernels for single letters are comparable pointwise. A single letter change in a word changes its log probability by at most a fixed \(C\), uniformly in the word and position. Thus a stationary joining with mismatch \(\delta\) changes the reference cross entropy by at most \(CN\delta\) on \(N\)-blocks. The entropy difference of the joined records is at most \(N[h_2(\delta)+\delta\log(b-1)]\), by revealing disagreement indicators and the symbols on the differing coordinates. Here \(b\ge2\) and \(h_2\) is binary entropy in nats. Therefore
\[
        N^{-1}D(Q'_N\Vert P_N)
             \le C\delta+h_2(\delta)+\delta\log(b-1).                    \tag{BC3}
\]
Together with (BC2), vanishing reverse information rate and vanishing stationary mismatch are equivalent for sequences of stationary approximants. There is no corresponding implication from small forward information rate alone, as Section 9 shows.

### 8.2. Exact site counts and one-record testing for the generic binary smooth classes

For the binary experiments of (BG4), [BP Section 11](check-predict.md) constructs orthogonal compressions with ambient basis \(v_1=1,v_2,\ldots\), satisfying (BS1) with \(d_j=\|K^{1/2}v_j\|_2\) and stretched-exponentially decreasing \(a_j=d_j\|v_j\|_\infty\). Its prediction estimate for the compressed word table is \(\epsilon_m=\exp[-(1+o(1))a_m]\), where here \(a_m\) in the exponent denotes the action (BG4), **not** the summable sequence in (BS1). Theorem BS realizes that very table with ordinary site emissions and \(m+o(m)\) states, with bounded stationary entropy. The change of state count does not change the leading power in (BG4).

Consequently the infimum of mismatch over ordinary stationary \(m\)-site models is
\[
                         \exp[-(1+o(1))a_m],
\]
and the infima for both orders of relative entropy per tick and both testing exponents are
\[
                         \exp[-(2+o(1))a_m].
\]
Use (BG1)–(BG4) for the lower bounds and the preceding coupling and ratio estimates for the upper bounds. Equivalently with \(C_X=\tau(1+2/(2^{2/d}-1))\), the minimal site count at error \(e^{-u}\) is asymptotic to \(V_X(u/C_X)^{d/2}\) for mismatch, and \(V_X(u/(2C_X))^{d/2}\) for the information rates and testing exponents.

From one uninterrupted record the minimum sample length for equal error caps \(1/3\) against the whole class of ordinary site models of size at most \(m\) has logarithm \((2+o(1))a_m\). The upper testing bound still holds against the larger class of all processes of predictive linear rank at most \(m\). The lower bound uses the ordinary site model just constructed and its uniform \(O(N\epsilon_m^2)\) relative entropy comparison. For \(b>2\), the same statements apply with exact leading constants to linear rank and transition-emission counts, whereas BS supplies only the multiplicative upper factor \(\lceil b/2\rceil\) for ordinary sites.

These implications use BP's specific estimates on the adjacent singular basis and on the predictions of the compressed table. No reversibility of the new ordinary site model is asserted.

## 9. Entropy of the stationary site is a different resource

Let \(H_*(P)\) be the infimum of \(H(\pi)\) over countable stationary site models realizing every word of \(P\). No jump bound or geometric placement is imposed in this section. The cost is the **one-time stationary entropy** of the site. All site counts below may grow without a prescribed cap.

**Theorem BE.** Let \(P\) be a stationary ordinary heat experiment on a closed connected smooth manifold at one fixed positive tick with a finite likelihood alphabet. Delete any absent letters.

1. The infimum \(H_*(P)\) is finite and attained. It is positive for nonconstant likelihoods modulo null sets.
2. The infimum of stationary site entropy of finite-state approximants at tolerance \(\epsilon\) tends to \(H_*(P)\) as \(\epsilon\downarrow0\) for either \(\bar d\) or reverse relative entropy rate \(D(Q'\Vert P)\). The same is true for finite records with total variation tolerance tending to zero and horizon tending to infinity.
3. In contrast, for **every fixed positive tolerance** the infimum of the same stationary site entropy is zero under forward relative entropy rate \(D(P\Vert Q')\), or either per-tick testing exponent. This holds even for irreducible aperiodic competitors. It is consistent with the diverging state-count requirements in BD.

### 9.1. Existence by a countable positive realization and tightness

In the ordinary heat eigenbasis take \(T_i=K^{1/2}M_{f_i}K^{1/2}\) in Theorem BS. The majorants in (BS1) have stretched-exponential decay by the heat trace estimate and positive-time smoothing. For instance the short-time bound \(\|K_s\|_{1\to\infty}\le C s^{-d/2}\) in [RB Section 2](realize.md) gives the usual upper bound \(C(1+\lambda)^{d/2}\) on the number of energies through \(\lambda\) by taking \(s=(1+\lambda)^{-1}\) in the heat trace. The sup norm of an eigenvector of energy \(\lambda\) is bounded by \(C_\tau e^{\tau\lambda/4}\) by smoothing at time \(\tau/4\). The two half-heat factors make each nonzero letter kernel continuous and strictly positive, even for bounded measurable likelihoods. The exact countable version of Section 6.2 gives finite entropy. A nonconstant letter has strictly positive covariance at lag one by positivity and injectivity of \(K\) on its centered likelihood. Hence \(H(\pi)\ge I(Y_0;Y_1)>0\) by hidden conditional independence.

Sort the site masses of any minimizing sequence in decreasing order and pad by zeros. If \(H(\pi)\le B\) then \(\sum_{j>r}\pi_j\le B/\log(r+1)\) since \(\pi_j\le1/j\). Take coordinate limits of the masses, likelihoods and stationary edge flows \(\pi_x T(x,y)\). Both edge-flow marginals are tight by the same bound, so the limit has both marginals equal to the limiting probability. Divide on positive-mass rows to recover the step. Every finite word passes to the limit. Indeed the chance of using a site outside the first \(r\) slots during a length-\(L\) word is at most \(LB/\log(r+1)\), and inside the finite set sites of vanishing limiting mass can also be discarded. Entropy is lower semicontinuous by finite partial sums. This proves attainment, and gives the same lower bound \(H_*(P)\) for the limit inferior of the entropies of **any** sequence of approximants tending to \(P\) on finite words. In particular it applies to the approximations in part 2 by (BC2) and the coupling bound for finite blocks.

The heat law is ergodic by uniform mixing. Each positive stationary communicating class of a realizing countable chain realizes the same law by extremality. Such classes exhaust the stationary mass by recurrence of every positive-mass atom. The entropy of a mixture on disjoint classes is the class-index entropy plus the mean of the class entropies. We can therefore take an irreducible minimizer.

### 9.2. Folding an irreducible countable chain in stationary mismatch

Here is the approximation argument, allowing periodic chains and arbitrarily slow hidden mixing. Let the irreducible minimizing chain have period \(d_0\). Partition it into its cyclic classes. Keep a growing finite set of states individually and merge the remaining ones of each cyclic class into one extra state of that class, omitting empty remainders. Push the stationary edge flow onto this finite partition and divide by the resulting stationary masses to get the finite chain. Its stationary entropy is at most the original entropy by merging. Keep singleton emissions, assigning arbitrary probabilities on merged states. We claim that its observation law converges in \(\bar d\).

Fix \(\delta>0\) and choose a finite set \(F\) of stationary mass at least \(1-\delta\), kept individually. For some common multiple \(L\) of \(d_0\), the \(L\)-step laws of the original chain from any two points of \(F\) in the same cyclic class differ by at most \(\delta\) in total variation. Indeed the \(d_0\)-step chain there is aperiodic and irreducible. The product of two independent copies is irreducible, as each path between fixed vertices is possible at every sufficiently large time, by the return-length gcd and concatenation. It has positive invariant probability, so it hits a fixed diagonal state almost surely. Run the copies together after that hit. Use the finiteness of \(F\) to select \(L\).

For this fixed \(L\), starting at any point of \(F\), the probability of leaving the growing singleton set within \(L\) ticks is at most \(\delta\) for sufficiently large truncations. The folded chain can follow the original path exactly until the first such exit, since from singleton rows its transitions are the true folded transitions. Couple the two chains in blocks of length \(L\), always starting with the same cyclic phase. From identical points in \(F\) use this path coupling. From different points in \(F\), couple their endpoints maximally and then fill in the conditional bridges. The probability of failing to end at the same original singleton is at most \(2\delta\), by comparing both endpoint laws with the original one from the folded starting point. Outside \(F\) use arbitrary couplings, preserving the phase.

There is a stationary coupling under this block step with the prescribed two marginals and matching phase. Start from the two stationary laws conditionally independently given a common phase and average iterates. The marginals stay fixed, so the averages are tight on the countable product. Along a subsequence they converge in total variation, yielding an invariant joint law. In this law the chance that a block ends in a mismatched pair is at most \(4\delta\), allowing either starting point to lie outside \(F\). Thus with probability at least \(1-6\delta\) the next block starts at a common member of \(F\), and except with an additional probability \(\delta\) it matches throughout. Couple matching singleton emissions identically. Randomize the block phase uniformly to obtain an ordinary stationary joining of mismatch at most \(7\delta\). This proves the claim.

Letting \(\delta\) decrease proves the upper bounds in part 2, using (BC3) for the reverse rate. For any chosen finite horizon and positive total variation tolerance make the mismatch smaller than the tolerance divided by the horizon.

### 9.3. Forward entropy rate and testing allow a rare successful component

For any positive tolerance choose a stationary finite-state law \(Q_g\) of arbitrarily small forward relative entropy rate from \(P\). For instance the Markov approximation on the last \(l\) letters uses the exact distribution of the next letter conditional on that suffix, and its stationary suffix law is the true \(l\)-block law. The positive floor and uniform forgetting give the asserted rate by the chain rule. Write \(\pi_g\) for its stationary site law.

Adjoin one extra state emitting a fixed letter. From each old state follow the old step with probability \(1-\gamma\) and go to the extra state with probability \(\gamma\). From the extra state reenter the old chain with initial distribution \(\pi_g\) and probability \(\gamma\theta/(1-\theta)\), otherwise hold. For small \(\theta>0\) this is a valid irreducible aperiodic chain. Its stationary masses are \(\theta\pi_g\) and \(1-\theta\), and its output law \(Q_\theta\) satisfies
\[
            (Q_\theta)_N(w)\ge \theta(1-\gamma)^{N-1}(Q_g)_N(w).
\]
The forward relative entropy rate increases by at most \(-\log(1-\gamma)\). Choose \(\gamma>0\) small enough, independently of \(\theta\). The testing exponents are bounded above by the same rate by the affinity and overlap inequalities of Section 8.1. Yet the stationary site entropy \(h_2(\theta)+\theta H(\pi_g)\) tends to zero as \(\theta\downarrow0\). This proves part 3.

In particular a forward rate tolerance alone gives no nontrivial lower bound on the number of states carrying \(1-\epsilon\) of the stationary hidden mass, even though it constrains the total number of states. If a sharp stationary count construction is available, only one extra state is needed for this degeneration. The small coefficient \(\theta\) cannot be discarded in a finite-horizon assertion at a horizon chosen before \(\theta\).

## 10. Varying information order and worst-case loss per letter

The factor of two between mismatch and ordinary relative entropy has a continuous interpolation. For \(\alpha>0,\ \alpha\ne1\), use
\[
  D_\alpha(p\Vert q)=\frac{1}{\alpha-1}
                         \log\sum_x p(x)^\alpha q(x)^{1-\alpha},
\]
with the ordinary relative entropy at 1 and the log maximum likelihood ratio at infinity. For each fixed accuracy the order is held fixed as the horizon grows, but it may vary arbitrarily with accuracy. Again take either direction and the lower limit per tick.

**Theorem BR.** Suppose the target admits the block separations (BG3) and the heat minorant of Section 7. For all order choices \(\alpha_m>0\), including infinity, every process of predictive linear rank at most \(m\) has per-tick divergence in either direction bounded below by
\[
          e^{-o(a_m)}\min\{\alpha_m e^{-2a_m}, e^{-a_m}\}.                \tag{BR1}
\]
The unspecified loss is uniform over orders. If \(m\)-site stationary approximants have uniform finite-history prediction error at most \(e^{-a_m+o(a_m)}\) and the target has the common next-letter floor of Section 8, then an upper bound with factor \(e^{o(a_m)}\) holds for these approximants, simultaneously in both directions and every order. In particular this applies with ordinary site emissions in the binary classes of Section 8.2.

To prove the lower bound, use the burn-in version of (BG3), requiring only \(e^{o(a_m)}\) ticks per trial, and the independent bits of (BD6) at discrepancy \(\Delta=e^{-a_m+o(a_m)}\). Rényi divergence decreases under the common randomization by Jensen's inequality for the power function, with the direction adjusted according to \(\alpha\), and it adds for independent trials. For the two bit laws, in either orientation, set \(t=\operatorname{arctanh}(\Delta/2)\). Their divergence is
\[
          \frac{\log\cosh((2\alpha-1)t)-\log\cosh t}{\alpha-1}.
\]
For \(0<\alpha<1\), the derivative of \(\log\cosh\sqrt x\) stays bounded above and away from zero on \(0\le x\le1\). The divergence is therefore at least \(c\alpha t^2\). For \(\alpha>1\), integrate \(\tanh x\) on the interval from \(t\) to \((2\alpha-1)t\). The upper half of that interval has derivative at least \(c\min(\alpha t,1)\). This gives at least \(ct\min(\alpha t,1)\), with the endpoint cases by continuity. Division by the trial length proves (BR1).

For the upper bound at error \(\epsilon\), the individual log likelihood increments are uniformly \(O(\epsilon)\) in absolute value and have conditional mean at most \(C\epsilon^2\) under the numerator law. For \(\alpha>1\), apply the bounded-variable exponential inequality with parameter \(\alpha-1\) conditionally at every tick and iterate. This gives \(D_\alpha\le CN\alpha\epsilon^2\). The sum of the absolute log bounds gives the alternative \(CN\epsilon\), also at infinity. For \(1/2\le\alpha<1\) use \(D_\alpha\le D_1\) by Jensen. For smaller positive orders use \(D_\alpha(p\Vert q)=\alpha D_{1-\alpha}(q\Vert p)/(1-\alpha)\). This proves the simultaneous estimates.

For example, if \(a_m=c m^\beta\) with \(\beta>0\), and both sides apply to the model class under study, the minimal state count at tolerance \(e^{-u}\) is
\[
      (1+o(1))\left(\frac{\min\{u,(u+\log\alpha)/2\}}{c}\right)^{1/\beta}
                                                                         \tag{BR2}
\]
whenever the numerator of the fraction tends to infinity. To see the quantifier directly, increasing the trial action by \(x\) increases the smaller-rate negative logarithm \(\max\{a,2a-\log\alpha\}\) by between \(x\) and \(2x\). Thus a fixed relative change in the trial action dominates the \(o(a)\) uncertainty uniformly over orders. For the PC torus, [SS, item 1](stationary.md) supplies the upper bound. The sharp ordinary site count is \((1+o(1))M(\min\{u,(u+\log\alpha)/2\})\).

At infinity this compares the largest log likelihood ratio among **all** words of each length divided by length. Taking both directions gives the largest absolute log discrepancy. This protocol therefore has the mismatch exponent, in contrast to any fixed finite positive order.

## 11. The entire horizon crossover on the torus

The sharp finite horizon law has another regime when the available record is too short to reach the full action body in Section 1. Let \(N\to\infty\) and use the PC assumptions. For \(T>0\) set
\[
 A_T(x)=\inf_{\substack{\gamma(0)=0,\ \gamma(T)=x\\
                            \dot\gamma\in C}}
                 \int_0^T Q(\gamma(s))\,ds,\qquad
 {\cal B}(N,v)=\{x:2\tau A_{N/2}(x)\le v\}.                               \tag{BH1}
\]
Paths are absolutely continuous, with the velocity constraint imposed almost everywhere. An empty path class has infinite cost. The increment body is \(C=\operatorname{conv} S\). Volumes use the visible lattice normalization. Let \(B(N,v)\) denote the volume of \({\cal B}(N,v)\).

**Theorem BH.** At block total variation tolerance \(e^{-u}\), with \(u\) bounded below by a positive constant, put \(v=u+\tfrac12\log N\). Then the minimum ordinary stationary site count is
\[
                           (1+o(1)) B(N,v).                               \tag{BH2}
\]
For **total** relative entropy at most \(e^{-u}\) in either direction use \(v=(u+\log N)/2\). The lower bound holds for arbitrary probability laws of rank bounded across every cut of the \(N\)-record. In the short-record regime \(N=O(v^{1/3})\) there is a matching finite Fourier compression, with a uniform relative word error at most \(e^{-v}\) on the entire horizon. Its positive implementation uses [SS3–SS5](stationary.md). The longer regime uses the conditional predictor of the same theorem.

Two useful endpoint cases are
\[
 \begin{array}{ll}
       N/v^{1/3}\to\infty: & B(N,v)\sim M(v),\\
       N/v^{1/3}\to0:      & B(N,v)=(N/2)^k\,\operatorname{vol}_\Lambda C
                                  \quad\text{eventually}.
 \end{array}                                                             \tag{BH3}
\]
In the second case the full finite-horizon table can even be fitted exactly by the indicated compression.

### 11.1. Convexity and rounding

The function \(A_T\) is even, nonincreasing in \(T\) by waiting at zero, and homogeneous in the form \(A_{\lambda T}(\lambda x)=\lambda^3 A_T(x)\) for \(\lambda>0\). Its finite domain is \(TC\). Path compactness gives lower semicontinuity for fixed \(T\). The following joint convexity explains why a single central cut suffices.

Take two paths in reverse, from \(x_1,x_2\) to zero in times \(T_1\le T_2\). For \(0<\theta<1\), average their positions with weights \(1-\theta,\theta\) up to \(T_1\). Then follow the second position multiplied by \(\theta\), traversing its remaining parameter interval at speed \(1/\theta\). The velocity is still admissible, since the weighting and speed factors cancel. The total time is \((1-\theta)T_1+\theta T_2\). Convexity of \(Q\) controls the first part of the cost. The rest costs \(\theta^3\) times the second tail, at most \(\theta\) times that tail. Taking infima gives joint convexity in duration and endpoint. In particular for \(0<j<L\le N\),
\[
                    A_j(p)+A_{L-j}(p)\ge 2A_{N/2}(p).                    \tag{BH4}
\]

For discrete approximation, any feasible path of integer duration \(h\le N\) to a lattice point can be rounded with uniformly bounded error in position, using \(h+O(1)\) increments. Indeed express each unit-time displacement as a convex combination of \(S\) with weights \(c_{j,s}\). Maintain cumulative target weights minus the counts actually used, starting at zero. At time \(j\) add \(c_{j,s}\) and subtract one from a largest coordinate, using that increment. The updated coordinates sum to zero and stay at least \(-1\), since just before subtraction the sum is one. Thus all coordinates remain bounded in absolute value by \(|S|\). This bounds position errors at all integer times and hence throughout each step by bounded speeds. The remaining lattice error belongs to a fixed finite set and can be repaired in \(O(1)\) steps. A noninteger duration can first be padded to its ceiling by waiting at zero.

All positions on these paths have size \(O(N)\). Therefore the cumulative discrete sum of \(Q\) differs from the continuous cost by at most \(O(N^2)\), including the bounded number of repair steps. Conversely linear interpolation of any discrete path of length at most \(N\) changes the cost by \(O(N^2)\). All these estimates are uniform.

### 11.2. The central lower test

Suppose \(N=O(v^{1/3})\), so \(v\ge cN^3\). Then \({\cal B}(N,v)\) lies between two fixed centered balls of radii \(c_1N,C_1N\). The outer bound is the speed bound. A straight radial path at bounded speed, with the excess time spent at zero, gives the inner bound. Its lattice count is consequently \((1+o(1))B(N,v)\), uniformly in this regime. Indeed covering by unit lattice cells costs bounded outer and inner parallel neighborhoods of its boundary, between its \((1\pm C_2/N)\) dilations by convexity and the inner ball bound.

Fix \(0<\eta<1\). For each \(p\in(1-\eta){\cal B}(N,v)\cap\Lambda\), scale a path to \(p/(1-\eta)\) by \(1-\eta\) in both space and time. Its duration is \((1-\eta)N/2\), its cost at most \((1-\eta)^3v/(2\tau)\). Round and repair by Section 11.1. There is enough spare time for the repairs for all large \(N\). Pad by initial zeros to \(h=\lfloor(N-1)/2\rfloor\) steps. Use the resulting unnormalized tests on the two halves as in Section 2, now with one omitted central tick and no prior. Ignore an additional endpoint if needed. Their joint matrix on the reference is diagonal, with entries at least
\[
                         \exp[-(1-\eta)^3v-O(N^2)].
\]
The tests have norms at most \(e^{O(N)}\), and there are \(O(N^k)\) of them. A block error \(e^{-u}\) in total variation changes the matrix norm by at most \(\exp[-u+O(N+\log N)]\). This is negligible since \(v=u+O(\log N)\). For either relative entropy bound use Pinsker and \(v=u/2+O(\log N)\). Thus the matrix still has full rank. Let \(\eta\downarrow0\) to obtain (BH2) in this regime.

### 11.3. One compression for the entire horizon

Retain the lattice frequencies in \({\cal B}(N,v+C_3N^2)\) with \(C_3\) a sufficiently large fixed constant. Compress the symmetric transfers \(K^{1/2}M_{f_i}K^{1/2}\) to this set. For a word of length \(L\le N\), its Fourier expansion between constants sums paths beginning and ending at zero with increments in \(S\). The heat cost is \(\tau\sum_{h=1}^{L-1}Q(p_h)\). If a path is removed at position \(p_j=p\), the two portions reaching \(p\), one in reverse, together have discrete cost equal to this sum before \(\tau\) plus \(Q(p)\). Thus by interpolation and (BH4) its original heat cost is at least
\[
                        2\tau A_{N/2}(p)-O(N^2).
\]
All omitted terms therefore have magnitude at most \(\exp[-v-C_4N^2]\) with \(C_4>0\) as large as desired by choosing \(C_3\). The Fourier factors have magnitude at most one, there are at most \(|S|^N\) paths and every positive word probability is at least \(e^{-C_5 N}\) by the heat minorant and the positive letter integrals. This proves a uniform relative error at most \(e^{-v}\). The compressed probabilities sum to one at each length because the summed transfer preserves the constant. In particular both relative entropies on the horizon are at most \(2e^{-2v}\) for large \(N\) by the chi-squared bound.

The enlarged body still has volume \((1+o(1))B(N,v)\). To see this, scale it down by \((v/(v+C_3N^2))^{1/3}\) in space and time, then pad at zero to restore the duration. This factor tends to one. The lattice counts have the same equivalent by the ball comparison. The compression is a common linear representation for all these probabilities, of dimension equal to the count. It has nonnegative probabilities on the tested horizon by the relative estimate.

The enlarged frequency set is symmetric and contains balls of radii tending to infinity. For every fixed cube side \(D\), the number of lattice points in a strip of width \(O(D)\) near the boundary is \(O_D(N^{k-1})\) by the dilations in Section 11.2. This verifies (SS3). The positive factorization (SS4) and the stochastic construction (SS5) therefore implement these **exact** compressed probabilities in an ordinary stationary model with \((1+o(1))B(N,v)\) sites and no extra approximation error.

### 11.4. Passing between regimes

For \(N/v^{1/3}\to\infty\), rescale by \((2\tau/v)^{1/3}\) in space and time. The duration tends to infinity. The increasing action sublevel sets within the rescaled coordinates contain every point with \(A(x)<1\) eventually and are contained in \(\{A\le1\}\). The boundary has zero volume by homogeneity, giving the first line of (BH3). Now BD gives the lower bound. Uniform prediction error \(\exp[-(1+o(1))v]\) at \((1+o(1))M(v)\) sites gives the matching upper by Section 8.1, first replacing \(v\) by \((1+\eta)v\) to absorb the error in its exponent.

If \(N/v^{1/3}\to0\), the entire body \((N/2)C\) has action bounded by \(O(N^3)=o(v)\) by straight segments. Every closed lattice path of length at most \(N\) stays in that body by the speed restriction from both ends. No contribution is removed. This proves the second line and the exact finite-horizon claim. Finally any sequence admits a subsequence on which \(N/v^{1/3}\) is bounded or tends to infinity. This proves the stated bounds without a hidden choice of order of these two parameters.

### 11.5. Exact thresholds for the two endpoint bodies

The endpoint descriptions are exact beyond finite threshold ratios. Set
\[
      s=\frac{N}{2}\left(\frac{2\tau}{v}\right)^{1/3},\qquad
      B_s=\{x:A_s(x)\le1\}.
\]
Then \({\cal B}(N,v)=(v/(2\tau))^{1/3}B_s\). Write
\[
     s_{\rm short}=\left(3/\max_{z\in C}Q(z)\right)^{1/3},\qquad
     s_{\rm full}=\sup_{A(x)=1}\min\{T:A_T(x)=A(x)\}.
\]
Both are positive and finite, and
\[
 \begin{split}
              B_s=s C &\quad\Longleftrightarrow\quad s\le s_{\rm short},\\
              B_s=\{A\le1\}&\quad\Longleftrightarrow\quad s\ge s_{\rm full}.
 \end{split}
\]
Equality of the respective volumes gives the same tests.

For the short threshold, the maximum of \(A_1\) over \(C\) is \(\max_C Q/3\). Straight segments prove the upper bound. A vertex maximizing \(Q\) is attainable in time one only by constant velocity equal to that vertex, giving equality. For the full threshold, a minimizing path of duration at most \(C_0|x|\) always exists. To see this for \(x\ne0\), take lattice points \(p_j\) within bounded distance of \(j x\). Use the discrete minimizing paths of Section 2 rescaled by \(1/j\) in space and time. Pad at zero to a common duration \(C_0|x|\), increasing the constant once. Their integrated costs converge to \(A(x)\) by (BD1), since interpolation costs \(O(j^2)\) before rescaling. Compactness gives an admissible minimizer. Compactness after padding also gives attainment of its shortest duration by taking a decreasing sequence of durations. Now use the definition of \(s_{\rm full}\) on the unit level and radial scaling inside. Conversely containment of the entire unit level implies the required inequality for \(s\). All the bodies are compact convex with interior, so proper inclusion means strict loss of volume.

In the rectangular coordinate experiment \(Q(p)=\sum_i a_i p_i^2\), \(C=\{\|p\|_1\le1\}\), the minimizing trajectory of [PC §5](predict.md) has duration exactly \(\|x\|_1\). Shorter travel is impossible. Hence
\[
 \begin{split}
        B_s&=s C\cap\{A\le1\},\\
        s_{\rm short}&=(3/\max_i a_i)^{1/3},\qquad
        s_{\rm full}=(3\sum_i a_i^{-1})^{1/3}.
 \end{split}
\]
Indeed \(Q(y)\ge\|y\|_1^2/\sum_i a_i^{-1}\). On the last \(\|x\|_1\) units of a path ending at \(x\), the sum norm is bounded below by \(\|x\|_1\) minus the time remaining. Integration gives \(A(x)\ge \|x\|_1^3/(3\sum_i a_i^{-1})\). A straight path with magnitudes proportional to \(a_i^{-1}\) attains equality.

### 11.6. Finite-horizon Rényi orders

The same horizon formula holds at total order-\(\alpha\) divergence tolerance \(e^{-u}\), in either direction, with
\[
                   v=\min\{u+\log N,(u+\log N+\log\alpha)/2\},
\]
provided \(N\to\infty\) and \(v\to\infty\). For \(N/v^{1/3}\to\infty\) use the repeated binary test and the per-step upper bound of BR, retaining the factors \(N/L_R\) and \(N\), respectively. Replacing \(v\) by \((1\pm\eta)v\) in the required action absorbs the \(O(\log v)\) logarithmic block overhead. In the other regime \(\log N=o(v)\). The single central lower test gives a total variation gap \(\exp[-(1-\eta)^3v-O(N^2+\log N)]\) below the smaller rank. Apply (BD6) once and the binary order bound of BR. For the upper bound use the relative approximation of Section 11.3 as a single pair of probabilities on whole words. The same bounded-log argument yields order-\(\alpha\) divergence at most \(C\min(\alpha e^{-2v},e^{-v})\le C e^{-u}/N\), as needed for large \(N\).

## 12. Exact variational principle for forward relative entropy

There is an intrinsic way to charge for the hidden states used in approximating the reference process. It also removes ambiguity about the existence of the forward entropy rate.

Let \(P\) be any stationary finite-alphabet law. A stationary extension \(\lambda\) is a joint stationary law of a finite-valued process \(X\) and an observation process \(Y\) with \(Y\)-law \(P\). No Markov assumption is placed on this extension. Set
\[
       \Delta(\lambda)
             =H_\lambda(X_1\mid X_0)+H_\lambda(Y_0\mid X_0)
                              -h_\lambda(X,Y),                           \tag{BV1}
\]
where \(h\) is joint entropy rate. The difference is nonnegative by conditioning and the chain rule. It vanishes exactly when the joint process is a stationary Markov chain of sites with conditionally independent site observations of the indicated probabilities. Indeed equality requires the next site given both histories to use just the preceding site, and the new letter given the new site and the histories to use only that site.

**Theorem BV.** For any stationary finite-state site model \(Q'\), with stationary distribution \(\pi\), transition \(T\), and site likelihoods \(\ell\), the limit of \(D(P_N\Vert Q'_N)/N\) exists in \([0,\infty]\). Its exact value is the minimum over stationary extensions on the same sites with \(\lambda_{X_0}\ll\pi\) of
\[
 \begin{split}
   \Delta(\lambda)
       &+\mathbb E_\lambda D(\lambda(X_1\in\cdot\mid X_0)
                                           \Vert T(X_0,\cdot))\\
       &+\mathbb E_\lambda D(\lambda(Y_0\in\cdot\mid X_0)
                                           \Vert\ell_{X_0}).
 \end{split}                                                              \tag{BV2}
\]
Hence the least forward relative entropy rate among all stationary site models with at most \(m\) states is exactly
\[
                  \min_{\lambda:\ |X|\le m}\Delta(\lambda).              \tag{BV3}
\]
Both the extension and the resulting ordinary model can be taken optimal. For a minimizing extension, use its own conditional transition and emission tables and its own one-time site marginal.

**Proof.** Compare any extension on the first \(N\) symbols to the ordinary joint model \(\widetilde Q'_N\) of sites and letters. By projection the observed divergence is no larger. Dividing the joint divergence by \(N\) and taking limits gives exactly (BV2). The initial divergence has bounded cost, and the remaining cross entropy is the stationary sum of transition and emission log losses. This proves the upper bound for the upper limit of the observed divergence per symbol.

If a positive word of \(P\) is forbidden by \(Q'\), every longer divergence is infinite and every extension has infinite cost in (BV2). Indeed finite cost would force every positive finite path of that extension to be allowed in the ordinary model. Otherwise, for each \(N\) form the possibly nonstationary law
\[
              \lambda_N(x,y)=P_N(y)\,\widetilde Q'_N(x\mid y).
\]
Its joint divergence from \(\widetilde Q'_N\) equals \(D(P_N\Vert Q'_N)\) exactly. Along a sequence giving the lower limit, average over translates inside the record and pass to a further subsequence on all finite windows. The result is a stationary \(\lambda\) with the required \(Y\)-law. For example the records can first be extended periodically just to define the shift averages, ignoring the vanishing boundary fraction of each fixed window. The limiting site marginal is supported on the positive sites of \(\pi\). The limiting transition and emission frequencies put no mass on forbidden edges or letters.

The cross entropy per symbol of \(\lambda_N\) against \(\widetilde Q'_N\) tends to the two stationary negative log terms in (BV2) before subtracting the joint entropy rate. Indeed the logarithms on the allowed finite support are bounded, and the initial term divided by \(N\) vanishes. Also
\[
                \limsup_N H(\lambda_N)/N\le h_\lambda(X,Y)
\]
along this subsequence. For each fixed block size \(l\), split the record into disjoint \(l\)-blocks at every offset. Average the upper entropy bounds and use concavity to bound by the entropy of the averaged \(l\)-block law divided by \(l\), up to \(O(l/N)\). Pass to the limit, then take the infimum over \(l\). This gives the reverse comparison with the lower limit and proves (BV2).

On the compact space of stationary extensions with a fixed finite set of sites, the entropy rate is upper semicontinuous as an infimum of normalized finite-block entropies. The two finite conditional entropies are continuous. Thus (BV1) attains a minimum. Taking the two corresponding conditional tables as the ordinary model makes both additional costs zero, with the extension marginal automatically stationary for that transition. This proves (BV3).

### 12.1. Entropy charged to the approximating extension

Define
\[
             H_{\rm ext}(\epsilon)=
                      \inf_{\lambda:\ |X|<\infty,\ \Delta(\lambda)\le\epsilon}
                                               H_\lambda(X_0).
\]
This charges the sites actually occurring under an extension of the source, even if an alternative model hides a good approximation in a rare stationary component. For the heat setting of BE,
\[
                         \lim_{\epsilon\downarrow0}H_{\rm ext}(\epsilon)
                                     =H_*(P).                              \tag{BV4}
\]
For the lower bound, choose the ordinary model given by each extension's conditional tables. Its stationary distribution is the charged one. The joint divergence on the first \(L\) sites and letters equals
\[
 H(X_0)+(L-1)H(X_1\mid X_0)+L H(Y_0\mid X_0)-H(X_{1:L},Y_{1:L}).
\]
This is at most \(L\Delta(\lambda)\). Indeed after the initial pair the successive conditional entropies of pairs are at least the entropy rate, and the first joint entropy equals \(H(X_0)+H(Y_0\mid X_0)\). Hence these ordinary models converge on fixed words whenever \(\Delta\to0\). Apply the tightness argument in Section 9.1.

For the upper bound take an exact finite-entropy ordinary model \(X\) and let \(Z\) be any finite partition of its sites, at every tick. The unchanged joint process \((Z,Y)\) is an admissible extension. Its rate satisfies
\[
                 \Delta(Z,Y)\le2H(X_0\mid Z_0).                           \tag{BV5}
\]

In fact
\[
      h(Z,Y)\ge H(Z_1,Y_1\mid X_0)
                  \ge H(Z_1\mid X_0)+H(Y_1\mid X_1).
\]
The first inequality conditions additionally on the previous hidden site. The second uses conditional independence of the emission. Subtracting gives two conditional information terms, each at most \(H(X_0\mid Z_0)\). Merge all but a growing finite set of sites, so \(H(X_0\mid Z_0)\to0\) by finite entropy. Merging never increases the charged one-time entropy. This proves (BV4). It also strengthens Section 9.2: the same folded chain, taking the conditional emission distribution on every merged site, attains vanishing mismatch and both orders of ordinary relative entropy rate simultaneously. In particular the infimum of stationary entropy under all three tolerances imposed together tends to \(H_*(P)\).

For [the cubic-tail model](cubic-tail.md) the right side of (BV5) is at most \(C e^{-c m^{3/k}}\) after retaining the largest \(m-1\) masses and merging the rest. Indeed the decreasing masses are then bounded by \(C e^{-c' j^{3/k}}\) at index \(j\) from the covering bound, and the omitted entropy has the same stretched-exponential order. Thus even a fixed entropy cap supplied by an exact model gives the correct power of the logarithm in forward-rate site approximation. This argument gives an order bound and does not optimize the action constant.

### 12.2. Which high-mass states are forced

Let \(\eta_r(\pi)\) be the mass outside the \(r\) largest atoms. For a stationary extension of the reference with charged marginal \(\pi\), and an adjacent cut inside any length-\(L\) window,
\[
                E_L(r)\ \le\ \eta_r(\pi)+\sqrt{L\Delta(\lambda)/2}.       \tag{BV6}
\]
Indeed compare with the ordinary model of its two conditional tables using the finite-record bound above and Pinsker. Restricting the site at the cut to the \(r\) largest atoms and renormalizing gives a rank-\(r\) block law with additional variation cost at most \(\eta_r(\pi)\). This also works across a cut with the central letter omitted.

For a stationary approximating chain, using its own marginal \(\pi\), the corresponding error term in (BV6) may be replaced by \(L\bar d\) or by \(C_\alpha\sqrt{L D_{\rm rev}/2}\), where \(D_{\rm rev}\) is the lower reverse relative entropy rate. Use an ordinary coupling for the first claim and the block concentration bound of BG applied to the approximating law for the second. For instance, for the torus PC experiment at mismatch \(e^{-u}\), the number of sites needed to carry \(1-e^{-v}\) of the actual mass is at least \((1-o(1))M(\min(u,v))\) as the minimum tends to infinity. For reverse rate \(e^{-u}\), or for an extension charged at \(\Delta\le e^{-u}\), replace \(u\) in this assertion by \(u/2\). Use the finite-half tests at a fixed fractional loss and then remove the loss. Polynomial factors in the window length are harmless, since the window is chosen on the smaller logarithmic scale.

For a fixed candidate \(Q'\) with small forward divergence there is also a finite-record statement even if its own marginal is uninformative. Let
\[
       \pi_t^{P\to Q'}(x)=
                \sum_{u}P_t(u)\,\Pr_{Q'}(X_t=x\mid Y_{1:t}=u)
\]
be its filtering weights averaged under true prefixes. Suppose \(P_N\ll Q'_N\). Using a cut after tick \(t\), with \(h\) letters on each side, the prefix reweighting of BG keeps these weights exactly. Retaining their largest \(r\) sites gives
\[
  \sum_{t=h}^{N-h}
       \big[E_{2h}(r)-\eta_r(\pi_t^{P\to Q'})\big]_+^2
                      \le \tfrac h2 D(P_N\Vert Q'_N).                    \tag{BV7}
\]
Indeed each one-step conditional divergence in the right half enters at most \(h\) times. Thus even when the candidate puts nearly all its **stationary** mass on a single unhelpful site, a low forward rate can force its averaged filtering probabilities to occupy many sites at most cuts. These are probabilities averaged over prefixes. No analogous support claim for each individual observed prefix is implied.

## 13. The optimal entropy rate of the hidden walk

There is also a sharp answer if the resource is **entropy generated per tick** instead of one-time site entropy. Let \(P\) again be a stationary finite-alphabet heat law at a fixed tick. Use the intrinsic rate of [T1](tails.md),
\[
 \begin{split}
 S_l(P)&=\max\left\{\mathbb E\sum_{j=1}^l H(p_j):
                    \mathbb E\bigotimes_{j=1}^l p_j=P_l\right\},\\
 \mathcal C(P)&=h(P)-\inf_l S_l(P)/l .
 \end{split}                                                             \tag{BR3}
\]
The \(p_j\) in this formula are random probability vectors. The conditional letters are independent given the list. The maximum exists and \(S_l/l\) converges to its infimum by subadditivity.

**Theorem BW.** The following asymptotic minima all equal \(\mathcal C(P)\).

1. The least limiting rate \(L^{-1}\log m_L\) of the number of product-letter terms in a probability mixture approximating \(P_L\) in total variation tending to zero.
2. The least limiting hidden transition entropy \(H(X_1\mid X_0)\) of finite ordinary stationary site models as \(\bar d\) tends to zero.
3. The same minimum with reverse relative entropy per tick tending to zero, or requiring mismatch and both orders of ordinary relative entropy per tick to vanish simultaneously.
4. The least limiting \(H_\lambda(X_1\mid X_0)\), or the least limiting entropy rate \(h_\lambda(X)\), of finite-valued stationary extensions of \(P\) with \(\Delta(\lambda)\to0\) in (BV1).

More precisely each lower bound is a limit inferior for every admissible sequence. Each upper bound is attained in the limit, without controlling the number of sites beyond finiteness in items 2–4. Requiring only forward rate or either testing exponent in item 2 instead gives zero, by Section 9.3 and \(H(X_1\mid X_0)\le H(X_0)\).

### 13.1. Lower bounds

For item 1 let \(Q_L\) be an approximating mixture with term index \(Z\). Then
\[
         \log m_L\ge I(Z;Y_{1:L})\ge H(Q_L)-S_L(Q_L).
\]
The entropy term divided by \(L\) tends to \(h(P)\) by the finite-alphabet entropy continuity bound. For fixed \(l\), split into consecutive \(l\)-blocks and a remainder. On each such block the mixture marginal tends uniformly to \(P_l\) in total variation. At fixed length \(S_l\) is upper semicontinuous by compactness of the optimizing mixtures. Thus \(\limsup S_L(Q_L)/L\le S_l(P)/l\), including the negligible remainder. Take the infimum over \(l\).

For finite stationary models use \(H(X_1\mid X_0)\ge\mathcal C(Q')\) by T1. The observed entropy rates converge under \(\bar d\) by the disagreement coding estimate of Section 8.1, and the same upper semicontinuity at each fixed \(l\) proves the desired lower bound. Apply (BC2) for reverse rates.

For extensions with small defect in (BV1), the ordinary model with the same one- and two-site data converges on fixed words by Section 12.1. Its expected emission entropy is \(H_\lambda(Y_0\mid X_0)\). At every fixed \(l\) this is at most \(S_l(Q')/l\) by the product decomposition given its ordinary hidden sites. Hence the upper limit of these conditional entropies is at most \(\inf_l S_l(P)/l\). Since
\[
       H_\lambda(X_1\mid X_0)\ge h_\lambda(X)
                        \ge h(P)-H_\lambda(Y_0\mid X_0),
\]
the last lower bound follows.

### 13.2. A product mixture with the exact leading number of random bits

Take a stationary process of probability vectors \(p_j\) with independent conditional emissions of law \(P\) and \(\mathbb E H(p_0)=h(P)-\mathcal C(P)\). Existence follows from [T1 Section 1](tails.md) by periodic repetition of the maximizing finite tuples with random phase and passage to a subsequential weak limit. It can be chosen ergodic. Indeed in the ergodic decomposition of the probability-vector process, almost every component gives the same observed law \(P\) by its ergodicity, and the conditional entropy maximum is therefore attained on almost every component.

For \(z=(p_1,\ldots,p_L)\) put \(W_z(y)=\prod_{j=1}^L p_j(y_j)\). Under the joint stationary model,
\[
             L^{-1}\log\frac{W_z(Y_{1:L})}{P_L(Y_{1:L})}
                       \longrightarrow \mathcal C(P)
                              \quad\text{in probability}.                \tag{BR4}
\]
For the numerator, truncate \(-\log p_j(Y_j)\) at a fixed height. Conditional independence gives vanishing variance of the centered average of the truncated variables. The mean terms converge by ergodicity of the probability-vector process. The expected truncation error tends to zero by integrability, since the expected conditional entropy is finite. For the denominator, write the log likelihood as a sum of successive log predictions. The common positive floor and geometric forgetting allow each term to be replaced by its infinite-past version with uniformly bounded total error. Its stationary mean is the entropy rate and ergodicity gives the required average.

Fix \(\eta>0\). Draw \(m_L=\lceil\exp(L(\mathcal C(P)+2\eta))\rceil\) independent copies of \(z\), averaging their product laws. To check total variation, truncate the random likelihood ratio \(W_z(y)/P_L(y)\) at \(B=\exp(L(\mathcal C(P)+\eta))\) by setting larger values to zero. The expected integrated loss tends to zero by (BR4). For each \(y\) the truncated average has variance at most \(B/m_L\), since the untruncated ratio has mean one. Thus the expected integrated absolute discrepancy from its mean is bounded by \(\sqrt{B/m_L}\). Adding the two truncation losses proves convergence to zero in expected total variation. Choose a deterministic list attaining at most this error. Let \(\eta\) tend slowly to zero by diagonal choice.

Add a uniform independent product term of weight \(1/L\), reducing the other weights proportionally. Write \(R_L\) for this final mixture, \(\theta\) for its weights and \(W_a\) for its product laws. Its variation error is \(o(1)\), and
\[
            D(P_L\Vert R_L)=o(L),\qquad
               L^{-1}\log|\operatorname{supp}\theta|
                           \le\mathcal C(P)+o(1).
\]
Indeed the negative log probability of every \(R_L\)-word is at most \(L\log b+\log L\) thanks to the uniform term. Compare the cross entropy to \(H(R_L)\) by total variation and use continuity of the normalized block entropy. This proves the first upper bound.

### 13.3. Ordinary stationary models and a compatible extension

Use the site \((a,j)\) with \(a\) the selected product component and \(1\le j\le L\). Advance deterministically until position \(L\), then select a new independent component of law \(\theta\) at position one. Emit its corresponding single-letter marginal independently at each site. In stationarity the position is uniform and the component has law \(\theta\). The hidden transition entropy is exactly \(H(\theta)/L\).

The stationary output has \(\bar d\to0\) from \(P\). To see this, first join the true latent process to independent target blocks of length \(L\). At the start of each block reset the second latent coordinate to the stationary initial distribution independently of all previous variables. Within the block couple two heat steps by drawing the same next state from the common minorant with probability \(\alpha\), and keep the paths together once they meet. Each marginal has the correct transition conditional on the joint past. The independent block copy thus retains its prescribed independence across blocks. Couple matching site readings identically. There are at most \(1+1/\alpha\) expected letter disagreements per block. Next couple the independent target blocks to independent \(R_L\)-blocks by maximal coupling, adding at most \(L\|P_L-R_L\|_{\rm TV}\) expected disagreements. Averaging the phase, or taking translate averages of finite couplings as in BC, gives the stationary claim. Apply (BC3) for reverse entropy.

For the remaining comparisons take a random uniform phase of these block boundaries independently of the true stationary \(Y\). Given \(Y\) and this phase, draw component indices independently over blocks, using the posterior probabilities
\[
                         \Pr(a\mid y)=\theta_a W_a(y)/R_L(y)
\]
for the true observed block \(y\). Keep the same site convention \((a,j)\). This gives a stationary extension of \(P\) with
\(H_\lambda(X_1\mid X_0)\le L^{-1}\log|\operatorname{supp}\theta|\).
Relative to the ordinary joint site model just constructed, on any \(s\) complete blocks at a fixed phase the joint divergence is
\[
    D(P_{sL}\Vert R_L^{\otimes s})
         =s\big[H(P_L)+D(P_L\Vert R_L)\big]-H(P_{sL}).
\]
The posterior terms cancel exactly. For arbitrary record length, include the phase in the comparison and enlarge to complete blocks on both ends. At fixed \(L\) the resulting upper rate per symbol is at most
\[
                      \frac{H(P_L)+D(P_L\Vert R_L)}{L}-h(P)
                                    \longrightarrow0 .
\]
This bounds both the forward observed divergence rate and the extension cost (BV1), by projection and (BV2). All four upper bounds in BW follow.

Thus T1's intrinsic rate is simultaneously the asymptotically minimal product-mixture randomness per letter and the minimal entropy rate of the stochastic transitions in ordinary finite stationary approximants. The construction allows many hidden states. Its deterministic position coordinate costs one-time entropy \(\log L\) and no transition entropy.

## 14. Strong converse for product mixtures and a stationary tail threshold

The operational rate in BW also controls exponential testing. For the fixed heat source, if \(Q_L\) is a mixture of at most \(\exp[(\mathcal C(P)-\eta)L]\) product-letter laws for a fixed \(\eta>0\), then there is \(c_\eta>0\) such that for all sufficiently large \(L\)
\[
                    e(P_L,Q_L)\le e^{-c_\eta L}.                          \tag{BX1}
\]
Here \(e\) is overlap as in Section 1. The assertion is uniform over all such mixtures and arbitrary product-letter probabilities, including deterministic words.

**Proof.** Otherwise take a subsequence with overlap \(e^{-o(L)}\). Normalize the pointwise minimum of the two laws to a probability \(R_L\). Its divergences from \(P_L,Q_L\) are both \(o(L)\), since its density with respect to either is at most the reciprocal overlap. Adjoin the mixture index \(Z\) using the posterior under \(Q_L\). The joint divergence from the mixture with its index is still \(o(L)\).

First \(H(R_L)/L\to h(P)\). To see this, the cross entropy against \(P_L\) divided by \(L\) converges to \(h(P)\). Approximate each log prediction after a fixed \(l\) by the one based on the last \(l\) observations, with uniform error going to zero as \(l\to\infty\) by Section 8. For this fixed length, the mean of the expectations under \(R_L\) of the shifted bounded block test differs by \(o(1)\) from its stationary expectation. Indeed split the shifts into disjoint subsequences and use the block concentration estimate in the proof of BG with \(D(R_L\Vert P_L)=o(L)\). Then let \(l\) grow. Subtract the normalized divergence to get the entropy assertion.

Second, conditional on \(Z\), the total dependence of the letters under the extension of \(R_L\) is small:
\[
            \sum_{j=1}^L H_R(Y_j\mid Z)-H_R(Y_{1:L}\mid Z)=o(L).
\]
This nonnegative difference is bounded by the joint divergence from \(Q_L\) with its index, by expanding the conditional relative entropy to the product given \(Z\). Hence for disjoint \(l\)-blocks the sum of the conditional divergences of their joint letters from the products of their own single-letter conditionals is \(o(L)\) by subadditivity.

For each block mix these conditional products with the \(R\)-weights of \(Z\). Their average total variation distance from the respective \(R_L\) marginals tends to zero by Pinsker. The latter marginals are on average close to \(P_l\) by BG. Therefore upper semicontinuity of \(S_l\), with boundedness at fixed \(l\), gives
\[
          \limsup_L L^{-1}\sum_{j=1}^L H_R(Y_j\mid Z)\le S_l(P)/l .
\]
Indeed use the upper bound in a small neighborhood of \(P_l\), with the exceptional fraction tending to zero. Take the infimum over \(l\). Comparing \(\log|\operatorname{supp} Z|\) with \(I_R(Z;Y_{1:L})\) gives a lower limit of at least \(\mathcal C(P)\) per letter. This contradicts the assumed fixed gap and proves (BX1).

For a nonconstant likelihood in ordinary heat, \(\mathcal C(P)>0\). The mutual information \(a=I(Y_0;Y_1)\) is positive as in BE. Select disjoint consecutive pairs separated by sufficiently many blank ticks. Each next pair has entropy given all selected preceding pairs at least its marginal entropy minus \(a/2\), by uniform mixing of heat and continuity of entropy. In any conditional product decomposition of a long record, the information of its index with each pair is at least \(a\) by conditional independence. Its information with all selected pairs is therefore at least \(a/2\) times their number, by subadditivity of conditional entropy. Their density is positive, giving the claim from (BR3).

### 14.1. How much stationary mass must be spread at infinity?

For an ordinary countable homogeneous site model let \(B_L\) be the maximum number of possible length-\(L\) hidden paths from one given start. A fixed out-degree \(D\) gives \(B_L\le D^{L-1}\). Write \(\pi\) for its stationary law and \(Q'\) for its observed law. Suppose
\[
             \limsup_L L^{-1}\log B_L < \mathcal C(P).                   \tag{BX2}
\]
If \(-L^{-1}\log e(P_L,Q'_L)\to0\), then
\[
                \frac{\log N_\pi(e^{-u})}{u}\longrightarrow+\infty .    \tag{BX3}
\]
The same holds if the normalized forward relative entropy has limit zero. With only a lower limit zero the conclusion is that the ratio in (BX3) is unbounded.

Indeed if \(N_\pi(e^{-u})\le e^{Au}\) along an unbounded sequence for some \(A<\infty\), choose \(L=\lceil C u\rceil\) with \(C\) sufficiently large. Restrict the initial state to the indicated set and renormalize. The restricted law is a mixture of at most \(e^{Au}B_L\) independent-letter products by conditioning on hidden paths. This count has a strict exponential gap by (BX2). Restoring the original law adds at most \(e^{-u}\) to the overlap, contradicting convergence of its negative log divided by \(L\) to zero by (BX1). A uniform linear bound on \(\log N_\pi(e^{-u})\) for all large \(u\) gives this contradiction at all sufficiently large lengths, using \(u=L/C\). The divergence implication follows from \(e\ge F^2/2\) and \(F\ge\exp(-D(P_L\Vert Q'_L)/2)\).

In particular (BX3) precludes finite stationary Rényi entropy of **any** order below one. If \(\sum_j\pi_j^\alpha<\infty\) for some \(0<\alpha<1\), the decreasing masses are \(O(j^{-1/\alpha})\) and their tail gives a linear upper bound in (BX3). This distinguishes a cost for forward rates alone from the stronger requirement of exact words.

## 15. One countable line model with zero forward loss and arbitrarily little entropy

The tail condition of Section 14 is close to optimal. Here the competitor is a **single** model at all horizons, even when the forward loss is the maximum log likelihood ratio. Exact word agreement is not a conclusion.

**Theorem BL.** Let \(P\) be the observed law of ordinary heat at any fixed positive time with a finite alphabet after deletion of absent letters. For every \(\eta>0\) there is an irreducible aperiodic stationary directed model on the nonnegative integers, jump cap two in spacing units, out-degree at most two, and a fixed finite list of site likelihoods with a common positive floor, such that
\[
 \begin{split}
      H(\pi)&<\eta,\qquad \limsup_L L^{-1}\log B_L<\eta,\\
      D_\infty(P_L\Vert Q'_L)&=o(L),\qquad
      \log N_\pi(e^{-u})=O\big(u\log(2+u)\big).
 \end{split}                                                              \tag{BL1}
\]
Thus both forward ordinary divergence and the two testing exponents vanish per tick. The entropy rate of the hidden trajectory is at most \(H(\pi)\). For a nonconstant target and \(\eta<\mathcal C(P)\), this cannot give exact agreement by [T1](tails.md). In fact the necessary stationary covering bound (BX3) applies.

**A fixed positive readout.** Write the heat word transfers as \(T_i=K^{1/2}M_{f_i}K^{1/2}\) with sum \(K\). Since each kernel has a positive minimum and \(K\) has bounded kernel, for a sufficiently small fixed \(0<\rho<1\)
\[
                      S_i=(T_i-\rho K/b)/(1-\rho)
\]
has nonnegative entries as a kernel. Here \(b\) is the alphabet size. The \(S_i\) sum to \(K\) and define a stationary word law \(W\) by products between constants. The original \(P\) is its independently refreshed version with refresh probability \(\rho\), using a uniform letter at a refresh. Label a site of type \(i\) by that refreshed probability vector. No additional types of readout are needed. For arbitrary finite-alphabet laws the construction below works with \(W=P\) and deterministic readings, omitting the common floor.

**Geometry and flow.** Keep one distinguished site with a self-loop of flow one. Enumerate all words \(w\) of lengths \(l\ge2\) with \(W_l(w)>0\) in order of increasing length. Use one disjoint interval of \(l\) consecutive addresses per word, in order to the right of the distinguished site, leaving a space of \(2M\) addresses between consecutive intervals and between the distinguished site and the first interval. The integer \(M\) will be fixed. Run a directed cycle on each word interval, starting at its left endpoint and visiting the even offsets in ascending order followed by the odd offsets in descending order. Every move has size at most two, including the closing edge. Assign the successive types on this cycle in word order. Give every edge of this cycle flow
\[
                       d_w=\theta c_l W_l(w),\qquad
                     c_l=\exp[-l/\log(l+2)],
\]
where \(0<\theta<1\) will be small. Use \(d_0=1\) for the distinguished loop.

Across each space of \(2M\) addresses add a directed path from the preceding right endpoint to the next left endpoint through odd positions in the gap, and a returning path through even positions. Positions in the gap are numbered from 1. Each path has \(M+1\) edges, all of size at most two. Give both paths the same edge flow, the minimum of the two adjacent cycle flows. Thus incoming and outgoing flows agree everywhere. At every portal there is the original cycle move and at most one additional choice. Intermediate path sites have forced moves. Use any one fixed type at the additional sites and the distinguished site.

The total outgoing flow over all sites is
\[
                   Z\le1+\theta\sum_{l\ge2}(l+2M+2)c_l<\infty ,
\]
by charging each connecting pair of paths to the next interval. Normalize this flow to define stationary site probabilities and divide at each source to define the transitions. The result is irreducible and aperiodic. At each portal, taking the original cycle move has probability at least \(1/2\).

**Dominance of every word.** Start at the first site of a length-\(L\) cycle and use its own first \(L\) successive sites without a detour. The initial mass is at least \(d_w/Z\), and at most two portal decisions are required. Hence for every \(L\ge2\),
\[
               Q'_L(y)\ge\frac{\theta c_L}{4Z}
                  \sum_{|w|=L} W_L(w)
                          \prod_{j=1}^L\Pr(y_j\mid\text{type }w_j)
                         =\frac{\theta c_L}{4Z}P_L(y).
\]
This proves the asserted uniform forward log-loss bound, with the order of choices important. Both \(M\) and \(\theta\) are fixed **before** allowing \(L\) to grow.

**Costs.** A hidden path from any given site is specified by the subset of times when a connecting path is selected instead of a cycle step. Such times are at least \(M+1\) ticks apart. The number of paths is bounded by the sum of \(\binom Lj\) through \(j=\lfloor L/(M+1)\rfloor+1\). Its upper exponential rate is at most \(h_2(1/(M+1))\) for \(M\ge2\). Choose \(M\) large for the desired \(\eta\).

For this fixed \(M\), the stationary mass outside the distinguished site is \(O_M(\theta)\). Each site on a word cycle is bounded in mass by \(2d_w\) and each preceding bridge site by \(d_w\). The entropy therefore tends to zero with \(\theta\). For small enough \(\theta\), sum \(-x\log x\) at these upper bounds, using monotonicity for small \(x\). In the sum over words of each length use \(H(W_l)\le l\log b\). The series converges since every polynomial times \(c_l\) is summable. Choose \(\theta\) small for (BL1). Retaining all words through \(C u\log(2+u)\) and their preceding bridge sites captures mass at least \(1-e^{-u}\) for large \(C,u\), by the displayed total-flow bound. Their number has logarithm \(O(u\log(2+u))\), as claimed.

### 15.1. The sharp tail threshold up to any diverging factor

More strongly, for **every** prescribed function \(g(u)\to\infty\) one can replace the last bound of (BL1) by
\[
                         \log N_\pi(e^{-u})\le u g(u)
                                  \quad\text{eventually}.                \tag{BL2}
\]
Replace \(g\) by a nondecreasing positive minorant on a sufficiently late interval, and choose a large constant \(C_0\) so that keeping all words through length \(l\) and the corresponding bridges costs at most \(e^{C_0 l}\) sites. Put
\[
 b_l=\max\left(\sqrt l,\ \inf\{v\ge v_0:v g(v)\ge2C_0 l\}\right),
                     \qquad c_l=e^{-3b_l}.
\]
Then \(b_l=o(l)\), since \(g\) diverges, and all required sums still converge by the \(\sqrt l\) term. The forward maximum discrepancy divided by \(L\) still tends to zero. For \(l>u g(u)/(2C_0)\) we have \(b_l\ge u\), so the omitted mass is at most
\[
                  C_M e^{-2u}\sum_{l\ge2}(l+2M+2)e^{-\sqrt l}.
\]
The retained count gives (BL2) for all sufficiently large \(u\). Combined with (BX3), this shows that **arbitrarily slow superlinear growth** of the log covering count suffices and some superlinear growth is necessary when the hidden path count has a strict rate deficit and the overlap exponent converges to zero.

These short-jump models spend most stationary time far from the record-generating regions used in the forward bound. A typical output of the approximating model need not resemble a typical output of the target. The construction concerns exactly the directional loss in (BL1), not exact stationary word equivalence or vanishing \(\bar d\).

## 16. The minimum branching degree for finite approximations

The entropy minimum in BW also determines an integer resource. The following result has **no uniform geometric radius**. The finite graphs can be large. Both forward and backward branching refer to the same stationary hidden chain, counting distinct outgoing or incoming neighbors of each positive-mass state.

**Theorem BJ.** The least integer \(D\) for which there exist ordinary finite stationary site models of out-degree at most \(D\) with vanishing \(\bar d\) is
\[
                             D=\lceil e^{\mathcal C(P)}\rceil .            \tag{BJ1}
\]
One can simultaneously impose the same bound on in-degree, irreducibility, convergence of both relative entropy rates to zero, and convergence of the hidden entropy rate to \(\mathcal C(P)\). Equality at \(\log D=\mathcal C(P)\) is allowed. For a fixed nonconstant target this is at least two by Section 14. For independent letters a single site suffices.

The lower bound follows from BW and \(H(X_1\mid X_0)\le\log D\). For the upper use the product mixture \(R_L\) from Section 13.2 with \(M_L\) positive mixture terms and weights \(\theta\). Denote its component labels by distinct base-\(D\) strings of common length
\[
                   T=\max\{L,\lceil\log M_L/\log D\rceil\}.
\]
We may assume \(D\ge2\). Since \(T/L\to1\), an extra \(T-L\) independent uniform letters at the end of the block are negligible in rate and in average mismatch. Denote the extended block law by \(\widetilde R_T\).

Choose independent block labels \(Z_j\) of law \(\theta\). At phase \(r=0,\ldots,T-1\) of block \(j\), store
\[
   \bigl(r,\ \text{last }T-r\text{ digits of }Z_{j-1},
               \ Z_j,\ \text{first }r\text{ digits of }Z_{j+1}\bigr).
\]
The phase is uniform in stationarity. Draw the next digit of the future label conditionally on its stored prefix, delete the first remaining digit of the preceding label, and advance. At the period boundary the middle label becomes the full preceding label and the newly completed label becomes current. This is an ordinary Markov transition on finitely many states. At every step there are at most \(D\) choices for a successor and at most \(D\) for a predecessor, given by the deleted digit. The latter statement includes the boundary step, since the new current label fixes the final inserted digit and all previous prefix digits. The chain is irreducible on its support. After a bounded number of full periods no old label restricts the choices for a desired future triple at the correct phase.

Emit according to the current component's product law at the indicated letter, using a uniform probability on the added positions. The complete output blocks given the phase are independent with law \(\widetilde R_T\). The entropy generated at each phase is the conditional entropy of its one new digit. Averaging gives exactly \(H(\theta)/T\) by the chain rule. It is at most \(\mathcal C(P)+o(1)\).

The coupling proof of Section 13.3 applies to the first \(L\) letters of each \(T\)-block, allowing all additional \(T-L=o(T)\) letters to mismatch. This proves vanishing \(\bar d\), hence the desired entropy limit by BW, and vanishing reverse rate by (BC3). The forward comparison still uses complete blocks because
\[
       D(P_T\Vert\widetilde R_T)
                     \le D(P_L\Vert R_L)+(T-L)\log b=o(T).
\]
At the uniform random phase, restricting the alternative probability to a fixed alignment costs at most \(\log T\) in the whole record. Boundary fragments have finite cost for fixed \(T\) by the uniform component. This proves the forward assertion.

In fact these models have hidden path growth rate at most \(\log M_L/T\). For any initial state, every complete new block of digits can be one of only \(M_L\) strings, with at most two additional partial blocks. The matching lower bound on the limiting support growth follows from the transition entropy. Thus the same construction makes both the entropy rate and the asymptotic log number of possible hidden paths per tick converge to \(\mathcal C(P)\).

For the resolving experiments of [T2](tails.md), the limiting continuous cost is \(d\log2\) in the specified small-time regime. The integer statement uses the actual \(\mathcal C(P)\) of each experiment in (BJ1). Convergence to \(d\log2\) by itself does not distinguish a small positive from a small negative deviation at that integer threshold.

## 17. An intrinsic geometric threshold for all closed heat manifolds

The integer boundary in BJ can be resolved for refining observations, even when the limiting exponential is itself an integer. In this section the smooth source is any closed connected ordinary heat manifold \(M\) of dimension \(d\ge1\), normalized volume \(\mu\), Riemannian volume \(V_M\). The generator is \(\Delta\), so the short-time variance in each orthonormal direction is \(2t\). All alphabets are finite at each fixed \(t>0\).

**Theorem BK.** Suppose \(\operatorname{Ric}\ge-\kappa g\), \(\kappa\ge0\). Every likelihood observation of the heat step at time \(t\) satisfies
\[
                 \mathcal C(P)< d\log(1+e^{\kappa t}).                   \tag{BK1}
\]
In particular on any nonnegatively Ricci-curved closed manifold the bound is strictly below \(d\log2\) for every tick. Conversely for every closed manifold there are smooth, strictly positive, finite likelihood alphabets depending on \(t\) for which
\[
                        \mathcal C(P)=d\log2+o(1)
                                    \qquad(t\downarrow0).                \tag{BK2}
\]
One may require a full-rank observation tuple. In consequence, for nonnegative Ricci curvature, \(2^d\) is a universal simultaneous incoming and outgoing degree for approximations as in BJ, and it is necessary for all sufficiently small positive ticks of the resolving family. The upper bound for approximation is without a common geometric jump cap. The lower bound on out-degree also applies to every exact stationary countable site model by [T1](tails.md).

### 17.1. A bridge bound and the Fisher information

With respect to probability volume write
\[
 h_t=-\int_{M^2} k_t(x,y)\log k_t(x,y)\,d\mu(x)d\mu(y).
\]
For a string of \(L\) measured integer states, disclose the \(L+1\) unmeasured states one half tick on each side and in every intervening gap. Given these half-tick states the measured states are independent heat bridges, and so are their observations. The information between one whole measured state string and the half-tick string is
\[
                     (L-1)h_t - L(2h_{t/2}-h_t).
\]
Indeed the measured joint entropy in probability volume is \((L-1)h_t\) and each midpoint has conditional entropy \(2h_{t/2}-h_t\) by the chain rule for three consecutive positions. Processing the measured states by any sensor can only decrease information. The variational definition (BR3) thus gives
\[
                            \mathcal C(P)\le 2(h_t-h_{t/2}).             \tag{BK3}
\]

For a fixed start, write \(u=k_s(x,\cdot)\), \(f=\log u\) and \(I(s)=\int u|\nabla f|^2\,d\mu\). The derivative of the transition entropy is \(I(s)\). Differentiating the information itself gives
\[
 I'(s)=-2\int u\big(\|\nabla^2 f\|^2+
                            \operatorname{Ric}(\nabla f,\nabla f)\big)d\mu
       < 2\kappa I(s)-2I(s)^2/d.
\]
For the identity, use \(\partial_s f=\Delta f+|\nabla f|^2\), integration by parts and Bochner's formula. More explicitly, the time derivative of \(I\) is the integral against \(u\) of
\(\Delta|\nabla f|^2+2\langle\nabla f,\nabla\Delta f+\nabla|\nabla f|^2\rangle\).
The last gradient term integrates to minus twice the integral of \(\Delta|\nabla f|^2\), giving the displayed identity. For strictness use \(\int u\Delta f=-I\), the trace inequality for the Hessian and Jensen. Equality in Jensen would make \(\Delta f\) constant, hence zero by integration against volume. The transition density is nonconstant at every finite positive time. Indeed a constant heat row would annihilate all nonconstant eigenfunctions at the starting point, hence every later or earlier positive-time row there would also be constant, contrary to concentration as time decreases.

Integrate the inequality for \(e^{2\kappa s}/I(s)\) from a positive time and let its lower endpoint decrease to zero. Strictness persists by integrating on a fixed inner subinterval. This gives \(I(s)<d\kappa/(1-e^{-2\kappa s})\), interpreted as \(d/(2s)\) at zero curvature bound. Average over starts and integrate from \(t/2\) to \(t\) in (BK3) to prove (BK1).

### 17.2. Two small-scale estimates

First, the transition entropy satisfies
\[
                h_t\ge \tfrac d2\log(4\pi e t)-\log V_M+o(1).             \tag{BK4}
\]
We include a short derivation. In normal coordinates about each start let \(r\) be distance to that start. Take a smooth cutoff \(\chi\) equal to one near zero and supported strictly inside a common normal radius, and put
\[
                   g_t=V_M(4\pi t)^{-d/2} e^{-r^2/(4t)}\chi(r).
\]
Its residual \(E_t=(\partial_t-\Delta)g_t\) has \(L^1(\mu)\) norm \(O(1)\) and sup norm \(O(t^{-d/2})\), uniformly in the start. Indeed \(\Delta r^2=2d+O(r^2)\) from the normal metric expansion and \(|\nabla r^2|^2=4r^2\), giving an error bounded by \(C(r^2/t)t^{-d/2}e^{-r^2/(4t)}\) near zero. Derivatives of the cutoff cost exponentially little. Integrate the derivative of \(K_{t-s}g_s\) from \(0\) to \(t\). The initial limit is the actual heat density at time \(t\) from this start. Contraction gives \(\|k_t-g_t\|_1=O(t)\), and splitting at \(s=t/2\), using the \(1\)-to-sup bound of [RB](realize.md) on the early part and sup contraction on the late part, gives \(\|k_t-g_t\|_\infty=O(t^{1-d/2})\).

On each fixed rescaled ball \(r\le A\sqrt t\) the scaled density \(t^{d/2}k_t\) therefore has the uniform Euclidean Gaussian limit, with the factor \(V_M\). In the entropy integral subtract \((d/2)\log t\) first, leaving the logarithm of this scaled density. Outside that ball its negative contribution to the entropy is bounded below by \(-C\) times the tail probability by the uniform sup bound. This tail becomes arbitrarily small by the \(L^1\) estimate and then \(A\to\infty\). Integrating the Gaussian entropy proves (BK4).

Second, for each fixed \(0<\zeta<1/2\) there is a smooth embedding \(F:M\to\mathbb R^q\), for some finite \(q\), satisfying
\[
                    (1-\zeta)g\le F^*g_{\rm Eucl}\le(1+\zeta)g.
\]
For a direct construction take finitely many sufficiently small coordinate charts with coordinate metrics within \(\zeta/3\) of \(g\). Use smooth cutoffs \(\chi_i\) compactly supported in those charts with \(\sum_i\chi_i^2=1\), by normalizing a partition. For each coordinate \(y_{il}\) use the pair
\[
           B^{-1}\chi_i(\cos(B y_{il}),\,\sin(B y_{il})).
\]
Its pullback metric is \(\chi_i^2dy_{il}^2+B^{-2}d\chi_i^2\). Choose \(B\) large, and append a sufficiently small multiple of a fixed smooth embedding to secure injectivity. One such embedding uses bump functions equal to one on a smaller covering and their products with the coordinate functions.

For this embedding, uniformly over all \(a\in\mathbb R^q\),
\[
 \int_M e^{-|F(x)-a|^2/t}\,d\mu(x)
 \le (1+o(1))\,\frac{(\pi t)^{d/2}}{V_M(1-\zeta)^{d/2}}.                   \tag{BK5}
\]
If the distance of \(a\) to the image exceeds \(t^{1/4}\), the integral is exponentially small in \(1/\sqrt t\). Otherwise take a nearest image point \(F(x_0)\), where the displacement to \(a\) is normal. In normal coordinates \(v\) about \(x_0\), Taylor's formula gives
\[
 |F(x)-a|^2\ge |F(x_0)-a|^2+
                      (1-\zeta-O(|v|+t^{1/4}))|v|^2 .
\]
By compactness and injectivity the contribution outside a fixed sufficiently small chart ball is exponentially small. In that ball take first \(|v|\le t^{1/4}\) with volume distortion \(1+o(1)\), and bound the remainder by a Gaussian tail. This proves (BK5).

### 17.3. Conditional emission entropy from an alternating sum

Choose a smooth finite probability partition subordinate to geodesic balls of radius \(t^3\). Give a further fixed separating immersive probability alphabet total weight \(t^8\), and then refresh the combined alphabet uniformly with probability \(t^8\). A fixed smooth embedding encoded by small affine contrasts provides the immersive alphabet. The resulting likelihoods \(f_i\) are smooth, strictly positive and have full differential rank. Write \(q_i=\int f_i\,d\mu\) and let \(Y_j\) denote the stationary observations. Then
\[
                              h(Y)\ge H(q)+h_t.                           \tag{BK6}
\]
Indeed the information of one letter with its strict past is at most that between consecutive smooth states by data processing, equal to \(-h_t\).

Given a letter \(i\), sample a point of \(M\) from the density \(f_i/q_i\), using independent randomizations at different ticks. Denote these resampled points by \(U_j\). Their joint law is determined by the observations. In the actual heat experiment they satisfy
\[
               \mathbb E |F(U_j)-F(X_j)|^2=O_\zeta(t^6)
\]
where \(X_j\) now denotes the smooth state. Indeed both have the same conditional marginal given the letter. The squared error from the associated small-ball center is \(O_\zeta(t^6)\) except for the exceptional choices of total probability \(O(t^8)\), where boundedness suffices. Assign any centers to the exceptional letter types. This argument uses only the unconditional squared errors relative to these centers, so it also covers refreshes producing ordinary letter types.

Use \(m=\lceil t^{-2}\rceil\) consecutive letters. The spectral theorem or the heat eigenfunction expansion gives
\[
 \frac1m\mathbb E\left|\sum_{j=1}^m(-1)^j F(X_j)\right|^2
       \le \frac t2\int_M|\nabla F|^2\,d\mu+O_\zeta(m^{-1})
       \le d(1+\zeta)t/2+O_\zeta(t^2).
\]
For an eigenvalue with multiplier \(\lambda=e^{-tE}\) the normalized alternating quadratic form is \((1-\lambda)/(1+\lambda)+O(1/m)\) uniformly, by summing the geometric progression, with the main term at most \(tE/2\). The error in replacing \(X_j\) by \(U_j\) in the normalized sum in \(L^2\) norm is at most \(O_\zeta(\sqrt m\,t^3)=O_\zeta(t^2)\). Hence the same squared-norm upper bound holds for the resampled points up to \(o_\zeta(t)\).

Now use any conditional product representation of this \(m\)-letter law, with random probability vectors \(p_j\) given a common variable \(Z\). The resampled \(U_j\) are independent given \(Z\), so the preceding squared-norm estimate bounds
\[
        \frac1m\sum_{j=1}^m
            \mathbb E |F(U_j)-\mathbb E(F(U_j)\mid Z)|^2
                   \le d(1+\zeta)t/2+o_\zeta(t).
\]
The resampling channel sends the marginal \(q\) to \(\mu\). By contraction of relative entropy, the conditional differential entropy of the resampled point in probability volume is at least \(H(p_j)+\sum_i p_j(i)\log q_i\) for a given value of \(Z\). Its upper bound comes from relative entropy to the normalized density of (BK5) at \(a=\mathbb E(F(U_j)\mid Z)\). Taking means and combining gives
\[
 \frac{S_m(P)}m
 \le H(q)+\frac{d(1+\zeta)}2+\frac d2\log(\pi t)-\log V_M
                        -\frac d2\log(1-\zeta)+o_\zeta(1).
\]
Subtract from (BK6) and use (BK4). The lower limit of \(\mathcal C(P)\) is at least \(d\log2-\tfrac d2(\zeta-\log(1-\zeta))\). The sensors above did not depend on \(\zeta\), which only entered the estimating embedding. Decrease \(\zeta\) to zero and use (BK1) for the reverse bound. This proves BK.

In particular the integer threshold in [T2](tails.md) is exactly \(2^d\) for its sufficiently fine torus examples by (BK1) and the limit there. The threshold is 16 in dimension four. This concerns the least possible branching for arbitrarily accurate stationary approximations and a necessary degree for exact countable models. It does not give a degree-16 exact construction in four spatial coordinates.

## 18. Negative curvature can increase the integer degree by one

The integer threshold of Section 17 depends on geometry. For each \(d\ge2\), including \(d=4\), there are closed connected smooth manifolds and smooth, positive, full-rank finite alphabets for which the least degree of arbitrarily accurate finite stationary approximations is **\(2^d+1\)**. In dimension four this gives 17. The result uses the first curvature correction in the entropy estimates. We give an embedding criterion and a concrete family satisfying it.

For a fixed smooth isometric embedding \(F:M\hookrightarrow\mathbb R^q\) let \({\rm II}\) be its second fundamental form and \(H=\operatorname{tr}_g {\rm II}\) the trace, with no division by dimension. Write \(R\) for scalar curvature and use the curvature convention giving the unit two-sphere \(R=2\). In this convention \(R=|H|^2-|{\rm II}|^2\).

**Theorem BQ.** There are smooth strictly positive resolving alphabets at positive ticks \(t\) for which
\[
       \mathcal C(P)\ge d\log2
             -\frac t8\int_M(4R+|{\rm II}|^2)\,d\mu+o(t).                 \tag{BQ1}
\]
Consequently the condition
\[
                   \int_M(4R+|{\rm II}|^2)\,d\mu<0                        \tag{BQ2}
\]
forces \(\mathcal C(P)>d\log2\) at all sufficiently small positive ticks of this family. The bound (BK1) is then strictly below \(\log(2^d+1)\) for sufficiently small \(t\), since \(\kappa\) is fixed. Equivalently the least simultaneous upper bound on incoming and outgoing branching in BJ is exactly \(2^d+1\). Every exact countable realization also needs a site with at least \(2^d+1\) successors. The finite-model sufficiency remains without a geometric jump restriction.

### 18.1. First-order transition entropy

The sharper version of (BK4) is
\[
            h_t=\frac d2\log(4\pi e t)-\log V_M
                     -\frac t2\int_M R\,d\mu+o(t).                       \tag{BQ3}
\]
Here are details to control the error after the logarithm. At a fixed start \(x\) use normal coordinates \(v\), \(r=|v|\). The volume Jacobian and the radial Laplacian satisfy
\[
 J_x(v)=1-\tfrac16\operatorname{Ric}_x(v,v)+O(r^3),
 \qquad
 \Delta r^2=2d-\tfrac23\operatorname{Ric}_x(v,v)+O(r^3).
\]
These follow by expanding radial Jacobi fields with unit initial derivative in a parallel frame, \(s e-s^3{\rm Rm}(e,\dot\gamma)\dot\gamma/6+O(s^4)\), then taking the determinant relative to Euclidean polar volume and its radial log derivative. Remainders are uniform by compactness.

Correct the cutoff Gaussian \(g_t\) of Section 17.2 by multiplying it by
\[
                u_t(v)=1+\tfrac1{12}\operatorname{Ric}_x(v,v)
                              +t R(x)/6 .
\]
Choose the cutoff small enough that the correction is positive. The \(L^1(\mu)\) norm of the residual of \(g_t u_t\) is \(O(\sqrt t)\). Indeed off the cutoff derivatives the residual divided by \(g_t\) equals
\[
      u_t\,\frac{\Delta r^2-2d}{4t}
           +(\partial_t-\Delta)u_t
           +\frac1{2t}\langle\nabla r^2,\nabla u_t\rangle.
\]
The \(-\operatorname{Ric}_x(v,v)/(6t)\) from the first term cancels the corresponding positive term in the last. The constant contributions to the middle term cancel at \(v=0\). The remaining terms are \(O(r+r^2+r^3/t+r^4/t)\), whose Gaussian integral has the asserted order. The same integrated heat equation as before gives \(L^1\) error \(O(t^{3/2})\) for this corrected approximation.

The true and approximate densities are bounded by \(C t^{-d/2}\). Their entropies therefore differ by \(o(t)\). Indeed for nonnegative functions bounded by \(B\ge1\) at \(L^1\) distance \(\epsilon\) on a probability space, the difference of their integrals of \(z\log z\) is at most \(C\epsilon(1+\log B+\log(1/\epsilon))\) for small \(\epsilon\). Integrate the derivative \(1+\log z\) along an interval of length equal to the pointwise difference. The negative logarithm contributes most on the interval starting at zero, and concavity controls the integral of the resulting small differences.

Relative to a Euclidean normal vector of covariance \(2tI\), the corrected measure has factor
\(1-\operatorname{Ric}_x(v,v)/12+tR(x)/6+O(r^3+tr^2)\)
up to an exponentially small cutoff loss. Its total mass is \(1+O(t^{3/2})\). The integral of \(r^2/(4t)\) is \(d/2-tR(x)/6+O(t^{3/2})\), using \(\mathbb E[r^2\operatorname{Ric}_x(v,v)]=4t^2(d+2)R(x)\). The integral of \(\log u_t\) is \(tR(x)/3+O(t^{3/2})\). The entropy of the corrected density follows by combining these two terms with the Gaussian prefactor. Averaging gives (BQ3).

### 18.2. The correction for an ambient center

For any \(a\in\mathbb R^q\) take a nearest image point \(F(z)\). We claim the uniform bound
\[
 \log\int_M e^{-|F(x)-a|^2/t}\,d\mu(x)
   \le \frac d2\log(\pi t)-\log V_M+\frac t8|{\rm II}(z)|^2+O(t^{3/2}).
                                                                         \tag{BQ4}
\]
It is immediate when the distance to the image is at least a sufficiently small fixed number. Otherwise put \(a=F(z)+n\), where \(n\) is normal and \(\delta=|n|\) is small. In normal coordinates \(v\) at \(z\) one has
\[
 \begin{split}
 |F(\exp_z v)-a|^2
    ={}&\delta^2+|v|^2-\langle n,{\rm II}(v,v)\rangle
               -\tfrac1{12}|{\rm II}(v,v)|^2\\
       &+O(|v|^5+\delta |v|^3).
 \end{split}
\]
For the quartic coefficient differentiate the squared speed of the embedded radial geodesic twice. Its third derivative paired with the first equals minus the squared norm of its second derivative. Hence the quartic terms in the squared chord have total coefficient \(1/4-1/3=-1/12\).

Factor out \(e^{-\delta^2/t}(\pi t)^{d/2}/V_M\). In the remaining integral use a Gaussian of covariance \(tI/2\). The log of the resulting factor is at most
\[
  \frac12\langle n,H\rangle+
       t\left(\frac{|H|^2+2|{\rm II}|^2}{48}-\frac{R}{12}\right)
                    +O(\delta^2+\delta\sqrt t+t^{3/2}).                  \tag{BQ5}
\]
For precision, on a fixed small normal ball the correction to the exponent has absolute value at most \(C(\delta |v|^2+|v|^4)/t\), at most \(|v|^2/(2t)\) after shrinking the ball and distance cutoff. Expanding to first order with remainder bounded by the squared correction times its absolute exponential gives integrated remainder \(O(\delta^2+t^2)\). The displayed distance remainder costs \(O(t^{3/2}+\delta\sqrt t)\). The volume Jacobian contributes \(-tR/12\) to first order. Gaussian fourth moments give \(\mathbb E|{\rm II}(v,v)|^2=(t^2/4)(|H|^2+2|{\rm II}|^2)\). Outside the ball the relative integral is exponentially small by injectivity and compactness. The bound for the logarithm follows from \(\log z\le z-1\).

Restoring \(-\delta^2/t\), maximize the terms depending on \(\delta\) in the resulting upper bound. Completing the square gives at most
\[
        \frac{t|H|^2}{16}+O(t^{3/2})
\]
from \(-\delta^2/t+\delta |H|/2+O(\delta^2+\delta\sqrt t)\). The total order-\(t\) coefficient is now
\[
       \frac{|H|^2+2|{\rm II}|^2}{48}-\frac R{12}+\frac{|H|^2}{16}
                                  =\frac{|{\rm II}|^2}{8},
\]
using the Euclidean Gauss equation. This proves (BQ4). Allowing a center off the manifold is essential because the conditional means need not lie in the image.

### 18.3. Averaging without a worst-point curvature loss

Use Section 17.3 with covering radius \(t^5\), exceptional weights and refresh probability \(t^{12}\), and \(m=\lceil t^{-3}\rceil\). For the isometric embedding now fixed, the normalized alternating quadratic bound has right side \(dt/2+O(t^3)\). Indeed \(\int|\nabla F|^2\,d\mu=d\), and the \(L^2\) discrepancy of the normalized sum due to resampling is \(O(\sqrt m\,t^5)\). Thus the average conditional variance in that proof is at most \(dt/2+o(t^2)\).

Apply (BQ4) with \(a=\mathbb E[F(U_j)\mid Z]\) under any conditional product decomposition. The average of \(|{\rm II}(z)|^2\) over component and letter position is
\[
                          \int |{\rm II}|^2\,d\mu + O(\sqrt t).
\]
Indeed the unconditional resampled point \(U_j\) has law \(\mu\), and
\(|F(z)-F(U_j)|\le2|F(U_j)-a|\) by nearest choice. A smooth function on a compact embedded manifold is Lipschitz in chord distance. Cauchy–Schwarz and the variance bound prove the assertion. One can take a measurable nearest point, or use the same estimate pointwise in (BQ4) before averaging since it holds for any nearest point.

The entropy upper bound for \(S_m(P)/m\) is therefore
\[
          H(q)+\tfrac d2\log(\pi e t)-\log V_M
                            +\tfrac t8\int |{\rm II}|^2\,d\mu+o(t).
\]
Subtract it from (BK6) using (BQ3). This proves (BQ1), with all errors uniform over the product decompositions.

### 18.4. A connected example made from two spheres

Use two concentric spheres in \(\mathbb R^3\) of radii \(1\pm\delta\). Choose four distinct fixed directions. In a small neighborhood of each corresponding unit-sphere point take cylindrical coordinates with radial axis in that direction and height zero at the unit-sphere point. The two near-side graphs are
\[
                    z_\pm(r)=\sqrt{(1\pm\delta)^2-r^2}-1 .
\]
Fix a small \(\epsilon>0\), put \(a=\epsilon^3\) and \(\delta=a\,\operatorname{arcosh}(\epsilon/a)\). Remove the two near caps where \(r<2\epsilon\) in each of these four neighborhoods. For \(a\le r\le\epsilon\) join the sheets by the catenoid
\[
                    z_\pm^{\,c}(r)=\pm a\,\operatorname{arcosh}(r/a).
\]
On \(\epsilon\le r\le2\epsilon\) interpolate between each catenoid graph and its corresponding sphere graph by a common smooth cutoff in \(r/\epsilon\), identically one near the inner end and zero near the outer end for the catenoid weight. The upper and lower graphs remain strictly ordered on the annulus since each original pair is. The catenoid is smooth across the neck by the parametrization \(r=a\cosh u,\ z=au\). The four neighborhoods are disjoint for small \(\epsilon\), yielding a smooth embedded closed connected surface.

On each transition annulus the two functions being interpolated differ by \(O(\epsilon^2)\), their first derivatives are \(O(\epsilon)\), and their second derivatives are \(O(1)\). These estimates follow directly from \(a=\epsilon^3\) and \(\delta=O(\epsilon^3|\log\epsilon|)\). The interpolated slopes are \(O(\epsilon)\) and second derivatives \(O(1)\), so both principal curvatures are bounded, including the circular one controlled by the slope divided by \(r\). The area of all transition annuli is \(O(\epsilon^2)\).

On each exact catenoid the principal curvatures are \(\pm1/(a\cosh^2 u)\) and the area element is \(a^2\cosh^2u\,du\,d\varphi\), by differentiating the displayed parametrization. Thus \(H=0\), and the scalar curvature integral with **unnormalized** area is \(-8\pi\tanh(\operatorname{arcosh}(\epsilon/a))\), tending to \(-8\pi\). The remaining two spherical parts have combined limiting integrals \(16\pi\) of \(R\) and \(32\pi\) of \(|H|^2\). Consequently for this surface
\[
 \begin{split}
       \int R\,dV &\longrightarrow 16\pi-4(8\pi)=-16\pi,\\
       \int(4R+|{\rm II}|^2)\,dV
           &=\int(3R+|H|^2)\,dV\longrightarrow -16\pi .
 \end{split}
\]
Choose one sufficiently small \(\epsilon\) and **fix that surface and its metric**. Normalization of volume leaves the sign unchanged. The heat clock is chosen afterwards. The neck construction only establishes existence of a fixed smooth example.

For dimension \(d>2\) take its Riemannian product with \(d-2\) Euclidean circles of a common large radius \(B\), with the product embedding in mutually orthogonal coordinate subspaces. The scalar curvature is unchanged and the squared norm of the second fundamental form increases by \((d-2)/B^2\). For fixed sufficiently large \(B\), (BQ2) persists after probability normalization. This proves the asserted examples in every dimension \(d\ge2\), including the degree-17 example in dimension four.

For any closed \(d\)-manifold (BK1) also gives the universal upper bound \(2^d+1\) on the approximating degree for all sufficiently small positive ticks, with the threshold depending on the metric and **not** on the alphabet. The examples here attain that integer. This compares experiments at different strictly positive times. Neither the jump support nor the readout for a given experiment is obtained by taking a continuum limit of the microscopic chain.

## 19. Local geometry suffices for the degree increase

The correction in BQ can be improved by using a separate estimating map for each starting location of a short measured interval. Only its second-order metric data near its starting point matter. This gives the degree increase on every closed hyperbolic manifold without a global embedding assumption.

For each \(z\in M\) suppose there is a symmetric bilinear form \(B_z\) on \(T_zM\) with values in a fixed Euclidean space, uniformly bounded and measurably chosen, such that
\[
    \langle B_z(v,v),B_z(w,w)\rangle-|B_z(v,w)|^2
                         ={\rm Rm}_z(v,w,w,v).                           \tag{BLG1}
\]
We use the sign giving positive curvature for a sphere. The squared norm \(|B_z|^2\) sums over both tangent indices in an orthonormal basis.

**Theorem BLG.** The refining positive alphabets in Section 18.3 satisfy
\[
       \mathcal C(P)\ge d\log2
             -\frac t8\int_M(4R(z)+|B_z|^2)\,d\mu(z)+o(t).                \tag{BLG2}
\]
No smooth variation of \(B_z\) in \(z\) is required. The same symbols apply to every such choice of second-order data.

For a surface one may take principal values \(\sqrt{|K|}\) and \(\operatorname{sgn}(K)\sqrt{|K|}\) for Gaussian curvature \(K\). Thus \(|B_z|^2=|R(z)|\). In particular every closed nonflat surface of nonpositive curvature has the sharp approximating degree five for this family at small positive times. More generally the same holds if three times the integral of the negative part of scalar curvature exceeds five times that of the positive part.

In constant sectional curvature \(-\gamma<0\), take \(B_z(e_i,e_j)=0\) for \(i\ne j\) and \(B_z(e_i,e_i)=n_i\) with \(\langle n_i,n_j\rangle=-\gamma\) for \(i\ne j\) and \(|n_i|^2=(d-1)\gamma\). Such vectors are obtained by projecting the standard coordinate vectors off the all-ones vector and multiplying by \(\sqrt{d\gamma}\). They satisfy (BLG1), have zero sum, and \(|B_z|^2=d(d-1)\gamma=-R\). The correction in (BLG2) is strictly positive. The argument also applies to products of nonpositive constant-curvature factors with at least one negative factor, using mutually orthogonal normal spaces and zero mixed terms.

### 19.1. Maps anchored at the first position

In orthonormal normal coordinates \(v\) at \(z\) define the local map
\[
   F_z(\exp_z v)=
    \left(v-\tfrac16 S_{B_z(v,v)}v,\ \tfrac12 B_z(v,v)\right),
    \qquad \langle S_n v,w\rangle=\langle n,B_z(v,w)\rangle .
\]
Its squared differential on a coordinate vector \(w\) is
\[
       |w|^2+\tfrac13\big(|B_z(v,w)|^2
                 -\langle B_z(v,v),B_z(w,w)\rangle\big)
                           +O(|v|^3)|w|^2 .
\]
Indeed the tangent derivative correction pairs twice with \(w\), and the normal derivative contributes \(|B_z(v,w)|^2\). By (BLG1) the result agrees through order two with the normal-coordinate metric expansion from the same radial Jacobi fields as in Section 18.1. Its second fundamental form at zero is \(B_z\).

Extend to a smooth embedding for each \(z\) by multiplying the local expression by a radial cutoff \(\chi\) equal to one on a smaller ball and appending \(1-\chi\) and \((1-\chi)F_0\) for a fixed smooth embedding \(F_0\). Take the outer cutoff radius small enough that the local expression is injective and immersive throughout the ball. Where \(\chi<1\), the appended coordinates recover \(F_0\). Where \(\chi=1\), the original local formula remains. All derivative bounds of any fixed order in the spatial argument and all bounds on local inverses can be taken uniform by compactness of the bounded parameter families of frames and tensors. The same compactness gives a uniform inverse Lipschitz estimate for the chord distance, using injectivity away from the diagonal. Frames may be chosen measurably using finitely many charts.

Write \(G_z=g^{-1}F_z^*g_{\rm Eucl}\), \(D_z=\operatorname{tr}G_z=|\nabla F_z|^2\) and \(b_z=\tfrac12\log\det G_z\). At \(x\) near \(z\), for \(r=\operatorname{dist}(x,z)\),
\[
 G_z=I+O(r^3),\quad |\nabla b_z|=O(r^2),\quad
 |\nabla^2 b_z|=O(r),\qquad
           \tfrac12 D_z-b_z=d/2+O(r^6).                                \tag{BLG3}
\]
The last cancellation follows from the Taylor expansion of the log determinant. This cancellation permits a time interval long enough to control its endpoints and short enough to keep all observations localized.

### 19.2. Tapered alternating variance without stationarity of the start

Let \(m=\lceil t^{-3/5}\rceil\), and take a fixed nonzero smooth real function supported inside \((0,1)\). Its values at \(j/m\) are denoted by \(a_j\), and \(a'_j\) is the derivative of this rescaled function in the index variable. Put \(W=\sum_{j=1}^m a_j^2\asymp m\). For a heat trajectory with **arbitrary** initial law and a fixed smooth map \(F\) with uniformly bounded derivatives as above,
\[
 \frac1W\,\mathbb E\left|\sum_{j=1}^m(-1)^j a_j F(X_j)\right|^2
     =\frac{t}{2W}\sum_j a_j^2\,\mathbb E |\nabla F|^2(X_j)+o(t^2).        \tag{BLG4}
\]
The error is uniform over the family and the starting law.

Here are details of this estimate. Set \(D=|\nabla F|^2\), \(\delta=1/m+t\) and
\[
       U_j=\sum_{h\ge0}(-1)^h K_{ht}(a_{j+h} F).
\]
These finite sums satisfy \(U_j+K_tU_{j+1}=a_j F\). The term \(K_tU_1(X_0)\), with its sign, and the martingale differences
\((-1)^j(U_j(X_j)-K_tU_j(X_{j-1}))\)
therefore sum to the alternating statistic, with the initial term orthogonal to the differences.

Uniformly in \(j\), in any fixed finite derivative norm one has
\[
             U_j=\tfrac12 a_j F-\tfrac14(a'_j F+t a_j\Delta F)
                                            +O(\delta^2).
\]
Indeed for \(S\) acting on index sequences by \((Su)_j=K_t u_{j+1}\), expand \((I+S)^{-1}\) in powers of \(S-I\) around \(2I\). On the sampled sequence \(a_j F\), every fixed power \((S-I)^r\) costs \(O(\delta^r)\) by finite differences and the integrated heat equation. One can use boundedness of \(K_s\) on each fixed derivative norm for \(0\le s\le2\), obtained by summing the derivative inequalities in Section 10.1 of [RH](realize.md) with constant weights. The inverse in the remainder costs at most \(C m\) by the finite alternating sum. Expand through at least the third power. At index 1 all fixed terms vanish for large \(m\) by the taper support, so \(U_1=O(\delta^A)\) for any fixed \(A\) by extending the expansion.

For a smooth vector \(u\) in a bounded high derivative set one has
\[
 K_t |u|^2-|K_t u|^2
   =2t|\nabla u|^2+t^2\big(\Delta|\nabla u|^2+
                  2\langle\nabla u,\nabla\Delta u\rangle\big)+O(t^3).
\]
Use the Taylor expansion of heat to second order and the Laplace product rule. Inserting \(U_j\) cancels the \(\langle\nabla F,\nabla\Delta F\rangle\) terms. The conditional variance of the \(j\)-th difference at \(X_{j-1}\) is consequently
\[
           (t/2)a_j^2 D-(t/2)a_j a'_j D
                 +(t^2/4)a_j^2\Delta D+O(t\delta^2).
\]
Put \(d_j=\mathbb E D(X_j)\). Since \(d_j-d_{j-1}=t\mathbb E\Delta D(X_{j-1})+O(t^2)\), the expected main terms are
\[
       (t/2)a_j^2 d_j-(t/2)a_j a'_j d_{j-1}
                          -(t/4)a_j^2(d_j-d_{j-1}).
\]
After summation the last two terms cancel up to \(O(tW/m^2)\) by the difference identity \(a_j^2-a_{j-1}^2=2a_j a'_j+O(m^{-2})\). Divide by \(W\) and use \(t\delta^2=o(t^2)\). This proves (BLG4).

### 19.3. Entropy with the local volume correction

Use the resampled points of Section 18.3 on ticks \(0,\ldots,m\) and set the anchor to \(z=U_0\). In the true heat experiment, conditional on \(U_0,X_0\) the future smooth trajectory is ordinary heat from \(X_0\). Thus (BLG4) applies to the now fixed \(F_z\). The observation and resampling errors in \(L^2\) are \(O(t^5)\) for the point distances and hence for all the uniformly Lipschitz maps used here. Replacing the \(X_j\) on the left by \(U_j\) costs \(O(\sqrt m\,t^5)\) in normalized \(L^2\) norm, negligible for the squared estimate. The right side may use \(U_j\) in place of \(X_j\) as well. In the rest of the argument \(U_j\) denotes a resampled point, not the auxiliary sum of Section 19.2.

For the product decomposition take the **stationary optimizer** of Section 13.2. Its common variable \(Z\) records the probability-vector process. Given \(Z,U_0\) the other resampled letters still give independent points and their conditional letter distributions are exactly \(p_j\). Use \(\mathbb E_*\) to include also a random \(j\) with weights \(a_j^2/W\), independent of everything else. Stationarity ensures
\(\mathbb E_* H(p_j)=\inf_l S_l(P)/l\) despite these weights. Put \(U=U_j\) and \(a=\mathbb E[F_z(U)\mid Z,U_0,j]\). Conditional variance in the alternating sum and (BLG4) give
\[
                  \mathbb E_*|F_z(U)-a|^2
                        \le(t/2)\mathbb E_*D_z(U)+o(t^2).                 \tag{BLG5}
\]
The unconditional law of the resampled process in both constructions is the same. In particular
\[
  \mathbb E_*\operatorname{dist}(U,z)^6
         =O((mt)^3+t^{10})=o(t)
\]
by smooth heat increments and the resampling bounds.

For clarity consider the normalization
\(\int \exp(-|F_z(x)-a|^2/t)d\mu(x)\).
Take a nearest point \(F_z(y)\). In the metric \(\widehat g=F_z^*g_{\rm Eucl}\) the original probability volume has factor \(e^{-b_z}/V_M\) relative to the new unnormalized volume. The argument of (BQ4) gives, when \(y\) is at distance at most \(s\) from \(z\) for small \(s\),
\[
 \log\int e^{-|F_z(x)-a|^2/t}d\mu(x)
 \le \tfrac d2\log(\pi t)-\log V_M-b_z(y)
                    +\tfrac t8|B_z|^2+O(ts+t^{3/2}).                    \tag{BLG6}
\]
Indeed the second fundamental form at \(y\) differs in squared norm from its value at \(z\) by \(O(s)\). In normal coordinates of \(\widehat g\) at \(y\), the volume weight divided by its central value has a linear term of size \(O(s^2)|v|\) and remainder \(O(s|v|^2+|v|^3)\), by (BLG3). The linear term integrates to zero against the leading Gaussian. Against the correction to that Gaussian it costs \(O(s^2\sqrt t(\delta+t))\), where \(\delta=|a-F_z(y)|\), by the same Gaussian domination as in Section 18.2. Completing the square in \(\delta\) again absorbs this into the stated error. All constants are uniform. Far ambient centers have a uniformly exponentially small integral.

Use \(s=t^{1/100}\). The event that \(U\) or \(y\) lies farther than \(s\) from \(z\) has probability \(O(t^{6/5}s^{-6})=o(t/|\log t|)\) by the sixth moment, uniform inverse Lipschitz bounds, and conditional Jensen applied to \(a-F_z(z)\). Since the normalization is at most one, this exceptional event contributes at most \(o(t)\) to the error in the **upper** expectation bound (BLG6).

Also \(\mathbb E_* b_z(y)=\mathbb E_* b_z(U)+o(t)\). To see this, expand \(b_z\) about \(y\) on the good event. Its linear term can be written as an ambient tangent vector paired with \(F_z(U)-F_z(y)\), and the remainder has size at most \(C s\,\operatorname{dist}(U,y)^2\) by (BLG3) and the uniform derivative bounds. The conditional expectation of the linear term over the entire space vanishes, since \(a-F_z(y)\) is normal at the nearest point. The contribution from dropping the exceptional set is \(o(t)\) by boundedness. The mean squared distance to \(y\) is \(O(t)\) by (BLG5), the nearest choice and the uniform inverse Lipschitz bound. A measurable nearest selection is available by compactness, or one may use the unique nearest point inside a uniform small normal tube and an arbitrary bounded extension of the estimates outside it.

Finally the resampling entropy comparison of Section 17.3, now conditioned on \(Z,U_0,j\), gives by (BLG5) and (BLG6)
\[
 \inf_l S_l(P)/l
   \le H(q)+\tfrac d2\log(\pi t)-\log V_M
       +\mathbb E_*\big[\tfrac12D_z(U)-b_z(U)\big]
       +\tfrac t8\int |B_z|^2\,d\mu(z)+o(t).
\]
By (BLG3) and the sixth moment the bracket has mean \(d/2+o(t)\). Use (BK6) and (BQ3) to obtain (BLG2). The freedom to use such local estimating maps avoids any need for the chosen curvature forms to integrate to a global Euclidean submanifold.
