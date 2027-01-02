# The directed dimension from finite tests without tail assumptions

This theorem is for exact stationary **word** equivalence. It also works for reversible chains without any prescribed spectral cutoff. The discrete step need not arise from a continuous semigroup. The earlier [R2 theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/recognition.md) concerns stronger data including complete spectral cutoffs, so its obstruction to a closed compact test has a different scope.

Let \(P\) be a stationary ergodic probability on words over a finite alphabet. In particular the law of any finite likelihood observation of stationary heat on a closed connected manifold at one positive time is mixing. For disjoint finite blocks at growing distance the heat in the intervening gap converges to projection on constants, giving mixing first on cylinders and then on the entire process. Thus the following criterion can be applied directly to [HR](recognition.md). No hidden concentration, support graph, site correspondence, or growth law for the stationary tail is given.

## 1. A family of finite polynomial tests

Fix \(n\ge1\), a separation \(\delta>0\), and allow any finite jump cap. For positive integers \(J,b\) and each integer \(R>J\) write \(\Lambda_R=[-R,R]^n\cap\mathbb Z^n\). On that box look for nonnegative numbers \(p_x\), probability vectors \(\ell_x\) on the alphabet and nonnegative entries \(T_{xy}\) vanishing at sup distance greater than \(J\), subject to

* \(\sum p_x\le1,\quad p_0\ge 1/b\).
* Row sums are at most one, with equality for \(x\in\Lambda_{R-J}\).
* \(\sum_{x\in\Lambda_R}p_x T_{xy}\le p_y\), with equality for \(y\in\Lambda_{R-J}\).
* For every word \(w=w_0\cdots w_{l-1}\) of lengths \(1\le l\le R\), impose only the upper bound
\[
 \sum_{x_0,\ldots,x_{l-1}\in\Lambda_R}
    p_{x_0}\ell_{x_0}(w_0)
      \prod_{i=1}^{l-1} T_{x_{i-1}x_i}\ell_{x_i}(w_i)
                                   \ \le\ P[w].                  \tag{ED1}
\]
The reversible version adds \(p_x T_{xy}=p_y T_{yx}\). No consistency of witnesses at different box sizes is required.

**Theorem ED.** The law has an exact stationary countable directed realization by site likelihoods in \(n\) separated Euclidean coordinates with bounded jumps if and only if for some \(J,b\) all the finite tests pass. The reversible version is exact for its corresponding model. Consequently the entire admissible dimension set, restricted to positive integers, is the upward closure of
\[
   \min\{n\ge1:\ \exists J,b\ \forall R>J
                    \ \text{the finite test at }(n,J,b,R)
                       \text{ is feasible}\} .                 \tag{ED2}
\]
An empty minimum means no finite placement. Dimension zero, when admitted, is just the one-site independent law.

**Necessity.** Partition \(\mathbb R^n\) into half-open cubes of side \(\delta/(2\sqrt n)\). At most one site lies in each cube. Send sites to integer cube indices and translate a positive-mass site to zero. The original finite jump cap gives some finite integer \(J\) in the new coordinates, and an integer \(b\) supplies the mass floor at the origin. Put zero mass at unused sites and make them absorbing. Restriction to any box gives the inequalities, since all discarded contributions are nonnegative. Both conservation equations are exact away from the boundary. This use of integer cubes does not impose a lattice correspondence on the original law.

**Sufficiency.** Choose witnesses on boxes of radii tending to infinity, and pass to a diagonal subsequence on every fixed site and every allowed edge. The limits define a stochastic matrix and an invariant finite measure \(p\) on \(\mathbb Z^n\). Both equations pass to the limit since each involves only a fixed finite neighborhood. The total mass \(m\) belongs to \([1/b,1]\), by finite partial sums. Detailed balance passes too when imposed. For any word, restrict (ED1) to paths in a fixed box and take limits. Increasing that box gives a stationary measure \(Q\) on sequences of total mass \(m\) with \(Q[w]\le P[w]\) for every word.

Here is why no tightness condition on the hidden probabilities is needed. The cylinder inequalities extend to all events by disjoint refinement and monotone classes, so \(0\le Q\le P\). If \(m<1\) then \(P=m(Q/m)+(1-m)((P-Q)/(1-m))\) is a convex combination of stationary probabilities, both equal to \(P\) by ergodicity. For \(m=1\) the conclusion is immediate. Thus \(Q/m=P\). Normalize the site measure, remove zero-mass states, and put site \(x\) at \(\delta x\). Separation is at least \(\delta\) and the jump cap is at most \(\delta J\sqrt n\). This proves ED. \(\square\)

## 2. Exact meaning and variants

Each fixed-\(J,b,R\) test defines a closed subset of the word tables in the product topology, by compactness of its variables. It uses only polynomial equalities and weak inequalities in real numbers and finitely many table entries. The sets decrease with \(R\) by restriction, since the conservation equations in the smaller interior are unaffected by deletion. Thus among ergodic laws the exact stationary placement property at fixed dimension is a relative countable union of closed sets. Failure at fixed \(J,b\) is witnessed by one finite box and persists under sufficiently small perturbations of its tested entries. This is not a finite stopping rule for failure uniformly over \(J,b\).

For the concentrated version (AC2), one may additionally quantify over a single integer envelope \(a_j\ge1\), \(j\ge1\), with \(\log a_j=o(j)\). Use the following **relative-to-the-anchor** inequalities at every radius, with \(j\le R\):
\[
     \exists F_j\subset\Lambda_R,\quad |F_j|\le a_j,\qquad
               \sum_{x\in\Lambda_R\setminus F_j} p_x
                            \le e^{-j}p_0 .                      \tag{ED3}
\]
Finite disjunction suffices. For necessity cover the actual probability up to error \(e^{-j}p_0\), which shifts the log accuracy by a fixed constant. For sufficiency (ED3) passes to each fixed finite subbox and then to the whole measure by continuity of the sum of the \(a_j\) largest masses under increasing truncation. Normalization preserves the required bound since \(p_0\le m\). Conversely testing integral \(j\) suffices for all accuracies by rounding up. The hidden probability need not be tight uniformly in position even for this version.

For a nonergodic target, (ED1) alone can keep a proper stationary component. An arbitrary stationary target instead admits an exact test by adding a quantified increasing sequence \(R_j\) with \(\sum_{x\in\Lambda_{R_j}}p_x\ge1-1/j\) whenever \(R_j\le R\). Such bounds are automatic for each exact representation with some sequence, and they force \(m=1\) in the proof.

## 3. Two directions of the fixed-scale question

A table of words at a single positive tick has both a countable directed realization in dimension \(n\) at prescribed positive spacing and a smooth closed connected heat realization with a locally injective readout of dimension \(d\) if and only if the following two independent tests on the very same table pass.

1. [HR](recognition.md), equivalently [HL](local-test.md), passes with extracted dimension \(d\).
2. (ED2) passes in dimension \(n\), optionally with (ED3) if the tail condition is desired.

The ergodicity needed for ED follows from the first test. Every locally injective smooth-space competitor is a finite cover of the extracted base by HI, so those dimensions are all \(d\). Equations (ED1)–(ED2) give the exact minimum microscopic dimension for that table. The metrical separation stays fixed at the end of every test. The proof uses a compactness limit of bounded local arrays at fixed integer addresses, without a vanishing mesh or approximation of the continuum dynamics. Neither test supplies a bijection between individual sites and points. Equality concerns all probabilities and derived observation laws. The stronger intertwining of a prescribed spectral band and a strict complementary operator cutoff on the discrete side is a separate question.

For any word law of a smooth source, local injectivity is unnecessary for applying ED in the continuum-to-discrete direction. Conversely HR is deliberately restricted to recognizing the locally injective class. For partial-rank examples whose least smooth dimension exceeds their observation rank, see [DR](dimension-rectangle.md).
