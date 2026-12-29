# Six observations give finite, stable tests of local dimension

## 1. The obstruction

Use a positive heat step \(K\) on normalized volume on a smooth compact connected manifold. Let \(f_0=1\) and \(f_1,\ldots,f_b\) be real bounded nonconstant orthonormal eigenfunctions. All data are stationary tensors with strictly positive integer waits. Put \(T_i=K M_{f_i}\). Assume that
\[
 \operatorname{span}\{K^a(f_i K f_j):a\ge1,\quad 0\le i,j\le b\}
                      \text{ is dense in }L^2.                 \tag{W1}
\]
It suffices that a single observed square have nonzero projection onto every eigenline of a simple spectrum. Indeed on the orthogonal complement one obtains a finite signed spectral measure on \([0,1]\) with all positive moments zero and no atom at zero, so all its coefficients vanish. Even an unbounded subset of the positive integers works for this compact pure point heat operator, by peeling off the largest remaining nonzero coefficient. More generally use any increasing list of finite sets of positive outer waits with dense union of the corresponding pair spaces in (W1).

For words \(w=i_1\cdots i_k\) put \(T_w=T_{i_1}\cdots T_{i_k}\). Suppose for some \(k\ge1,r\ge1\) that
\[
     \dim\operatorname{span}\{T_w^*h:|w|=k\}\ge r
                \quad\text{whenever }\langle 1,h\rangle=1.     \tag{W2}
\]
For example [E](generic_growth.md) and its surface counterpart [CE](curvature_surface.md) supply \(r=(b+1)^{k-2}\) for \(k\ge2\). The argument below is conditional only on (W1), (W2) and Hilbert–Schmidt smoothing. No metric perturbation is made in this argument.

**Theorem W.** Fix a finite bound \(C\ge1\) for each microscopic probe in supremum norm and \(0<\delta<1\). There is a finite list of correlations with at most six insertions and a positive tolerance such that every reversible stationary countable law matching those correlations within the tolerance has, on sites of total stationary mass greater than \(1-\delta\), at least \(r\) distinct destinations at exactly \(k+1\) steps. No eigenfunction condition on the competitor, lower bound on its masses, lower bound on its nonzero probabilities, or hidden spectral gap is required.

In particular for the generic sources satisfying (W1) and E or CE, every specified finite dimension \(n\), positive spacing \(a\), finite jump length \(J\) and finite amplitude bound \(C\) can be ruled out by finitely many observations through order six, even with sufficiently small measurement errors. Choose any \(k\) for which
\[
       (b+1)^{k-2}>\big(1+2(k+1)J/a\big)^n.
\]
There is no universal finite list here as \(J/a,n,C\) increase. The number six counts factors per observation, not the number of observations. The statement treats specified bounded probes. When their coordinates in a degenerate band are unknown, one can instead compare all tensors up to the stated finite orders and waits under a single orthogonal identification fixing the unit. Norm bounds on the full evaluation vectors then give the required \(C\).

## 2. A test using only the finite tensors

Form \(S\) from a finite list of the pair states in (W1), including the unit, selecting a linearly independent basis starting with 1. Denote orthogonal projection by \(\Pi\) and identify \(S\) with a Euclidean space by orthonormalization. Use the measured matrix elements to compute
\[
 \begin{split}
     A_i&=\Pi T_i|_S,\qquad
     e_i^2=\|T_i|_S\|_{\mathrm{HS}}^2-\|A_i\|_{\mathrm{HS}}^2,\\
     t&=\|K|_S\|_{\mathrm{HS}}^2,\qquad
     L=\max(1,C,\max_i\|A_i\|),\\
     E_k^2&=(b+1)^k k^2 L^{2k-2}\max_i e_i^2 .
 \end{split}                                                    \tag{W3}
\]
The operator norms in \(L\) are Euclidean. For a fixed \(B>1\) put
\[
 m=\min_{\langle1,h\rangle=1,\ \|h\|\le B,\ h\in S}
               \sigma_r\big([A_w^*h]_{|w|=k}\big),
       \qquad A_w=A_{i_1}\cdots A_{i_k}.                       \tag{W4}
\]
Columns are indexed by words. A missing singular value counts as zero. One explicit sufficient test is
\[
                  m>0,\qquad  t/B^2+ E_k^2/m^2<\delta.          \tag{W5}
\]
All entries of (W3) use only pair Gram matrices (four factors), their one-insertion translates paired against pairs (five), and squared norms of one-insertion translates (six). In the last case the two outer propagations join into a gap of two. The other joins also have positive gaps. Insertions of 1 can simply be removed and adjacent gaps added. This works without coincident factors even at the ends. Thus all quantities in (W5) come from a finite list, elementary matrix operations and a finite-dimensional minimum. A certified lower bound for \(m\) suffices, for instance by compact subdivision and the operator norm Lipschitz bound for singular values.

## 3. Proof of the test

First let the competitor be exact on the finite list. Carry the selected orthonormalized pairs to its space by the same linear combinations, obtaining an isometry \(U:S\to\ell^2(\pi)\) with \(U1=1\). Write \(\widehat T_i=P M_{g_i}\) for its Markov step and observed probes. By the finite tensors alone,
\[
 U^*\widehat T_i U=A_i,\qquad
 \|\widehat T_iU-U A_i\|_{\mathrm{HS}}=e_i,\qquad
 \|PU\|_{\mathrm{HS}}^2=t .
\]
Telescoping the product and using \(\|\widehat T_i\|\le C\) and \(\|P\|\le1\) gives
\[
       \sum_{|w|=k}\|P\widehat T_w U-PU A_w\|_{\mathrm{HS}}^2
                                                          \le E_k^2 .
\]
For each site \(x\) let \(h_x\in S\) be the row vector of \(PU\) in function coordinates, so \((PUv)(x)=\langle h_x,v\rangle\). Then \(\langle1,h_x\rangle=1\) and \(\sum_x\pi_x\|h_x\|^2=t\). The corresponding word columns of the actual site matrix, the rows of \(P\widehat T_w U\) at \(x\) transposed, lie in the span of the rows of \(U\) at exactly \(k+1\) step destinations. Their squared Frobenius distance to \([A_w^*h_x]_w\) has stationary mean at most \(E_k^2\). At sites with \(\|h_x\|\le B\), rank below \(r\) requires distance at least \(m\), by the singular value bound. Markov's inequality twice proves (W5). The extra step on the left controls the mean squared row norm by the heat trace, uniformly in the size of \(S\).

The same reasoning applies to the competitor's own finite tensors. The selected independent Gram matrix remains positive definite under sufficiently small errors. Orthonormalize with positive diagonal starting with 1. Then the matrices, squared residuals, \(t\), and \(m\) are continuous on realizable data, since the minimization set in these coordinates is fixed and compact. The strict inequalities in (W5) persist on an open neighborhood. This proves the tolerance assertion whenever the test can be met.

## 4. Existence of a successful finite test

Take increasing pair spaces \(S_j\) with projections \(\Pi_j\to I\) strongly by (W1). Choose \(B\) large enough that \(\operatorname{tr} K^2/B^2<\delta/2\). The first term of (W5) is then uniformly below \(\delta/2\). Each \(T_i\) is Hilbert–Schmidt. Thus \(\|(I-\Pi_j)T_i\Pi_j\|_{\mathrm{HS}}\to0\), by dominated convergence of the sum on a fixed orthonormal basis after bounding by \(\|(I-\Pi_j)T_i\|_{\mathrm{HS}}\). Also \(\Pi_j T_i\Pi_j\to T_i\) in operator norm by compactness. Consequently \(E_k\to0\) and the extended word products converge in operator norm for the fixed finite list of words.

On the full weakly compact set \(\{\langle1,h\rangle=1,\ \|h\|\le B\}\), the function \(h\mapsto\sigma_r([T_w^*h]_w)\) is continuous since every word is compact and there are finitely many. By (W2) its minimum is positive. The compressed word matrices on \(S_j\) differ uniformly there, on vectors in \(S_j\), by a quantity tending to zero. Thus \(m\) stays bounded below and (W5) holds eventually. All limiting arguments in this proof establish the existence of a **finite test at the original nonzero scale**. They involve no refinement of spacing or heat time. \(\square\)

The same proof gives a more general rule. If dense propagated states need at most \(s\) insertions each, the test costs at most \(2s+2\) insertions per observation. For flat bands whose fixed-order reached spaces are finite, this density hypothesis fails on an infinite reached space. The separate finite-order results [FP1](finite_positive_lower.md) and [FP2](finite_positive_upper.md) are consistent with that failure.

## 5. Removing the amplitude bound with normalized probes

**Theorem W+.** In W the common supremum bound \(C\) can be deleted when each microscopic probe has unit second moment, as required by a band isometry. The conclusion is again stable under small errors in the measured correlations and the normalization. No exact action on the observed band is required. In particular a finite list can exclude all normalized microscopic bands at given separation, jump bound and dimension, regardless of their amplitudes. The unit is fixed identically. Each competing probe is bounded, with a bound allowed to depend arbitrarily on that model. All required stationary moments are finite.

Here is a quantitative test that uses several different truncation heights. They occur only in the proof. Keep \(S,U,A_i,e_i,t\) as before, using the competitor's own correlations. Let \(f_i\) have prescribed positive step eigenvalue \(\eta_i\), set \(\eta_0=1\), and write
\[
 a_i=\|g_i\|_2,\qquad
 \zeta_i=\|P g_i-\eta_i g_i\|_2,\qquad
 H_i=\|P(g_i P g_i)\|_2 .
\]
All are computed from the normalization and words of at most four insertions. In particular the square of \(H_i\) uses the gaps \((1,2,1)\), while \(\zeta_i^2\) uses the normalization and gaps one and two. For any \(R\ge1\),
\[
  \|g_i\mathbf1_{\{|g_i|>R\}}\|_2
 \le d_i(R)=\eta_i^{-1}\left(\zeta_i+
       \sqrt{\eta_i^{-1}(H_i a_i/R+a_i\zeta_i)}\right).        \tag{W6}
\]
Indeed on the exceptional set \(F\) of probability at most \(a_i^2/R^2\), Jensen gives
\(\int_F(Pg_i)^2\le\int_F P(g_i^2)\).
The latter is at most \(\eta_i^{-1}(H_i\sqrt{\pi(F)}+a_i\zeta_i)\) by adding and subtracting \(P(g_i Pg_i)\) and using stationarity. The \(L^2\) triangle inequality gives (W6). The estimate avoids needing an instantaneous fourth moment.

Take a smaller fixed subspace \(S_0\subset S\), of dimension \(l\), spanned by an initial segment of the chosen orthonormal basis. In (W4) replace the columns by \(\Pi_{S_0}A_w^*h\), and write the new minimum as \(m_0\). Let \(M=\max(1,\max_i\|A_i\|)\), \(e=\max_i e_i\), \(d(R)=\max_i d_i(R)\). A sufficient replacement for (W5), with heights \(R_j\ge1\), is
\[
 m_0>0,\quad
 \frac{t}{B^2}+\frac{(b+1)^k l}{m_0}
 \sum_{j=1}^k\left(\prod_{\nu<j}R_\nu\right)
                M^{k-j}\left(e+d(R_j)\right)<\delta .         \tag{W7}
\]
To prove it, take actual site matrices using \(\widehat T^{(j)}_i=P M_{g_i\mathbf1_{\{|g_i|\le R_j\}}}\) at position \(j\) counted from the **left**, and restrict the input columns for evaluation to \(S_0\). The distinct destination bound is unchanged, since the support can only shrink. For every \(v\in S\),
\[
 \|\widehat T^{(j)}_i Uv-U A_i v\|_1
 \le (e_i+d_i(R_j))\|v\|_2
\]
by the untruncated residual and Cauchy–Schwarz. Telescope the product with the actual truncated operators on the left and compressed operators on the right. Those to the left act on \(L^1\) with norm at most their respective heights. Those to the right act on \(S\) with norm at most \(M\). Sum the resulting bounds over words and the \(l\) unit inputs. The mean of the site Frobenius error is at most this sum, since the sum of absolute entries dominates that norm. Markov's inequality gives (W7).

Choose \(B\) as before. The set of all \(T_w^*h\) with these norm and mean restrictions is relatively compact. A single sufficiently large initial subspace \(S_0\) approximates them uniformly well enough that the projected singular minimum is still strictly positive. Now \(l\) stays fixed and the same positive lower bound up to a factor two holds for all sufficiently large \(S\) by the operator-norm convergence in Section 4. On the source data \(\zeta_i=0\), so \(d(R)\to0\) uniformly over the finite probe list. Bound \(M\) independently of \(S\) by the smooth operator norms. Choose \(R_1\) large, then \(R_2\) after \(R_1\), and so on, making the part of the sum involving \(d\) as small as needed. Each prior product of heights is now fixed. Choose \(S\) larger still to make the terms involving \(e\) sufficiently small. This proves strict feasibility of (W7) on source tensors, and continuity for realizable data gives a positive tolerance. In this argument the words used in (W7) still have at most six insertions. \(\square\)

For the exact eigenprobe case one can also see uniform fourth-moment control directly. The inequalities \(\eta_i^2 g_i^2\le P(g_i^2)\) and \(\eta_i\|P(g_i^2)\|_2=H_i\) give \(\|g_i\|_4^2\le H_i/\eta_i^3\). The sequential truncations handle arbitrarily large fixed \(k\) without assuming any moments of order growing with \(k\).
