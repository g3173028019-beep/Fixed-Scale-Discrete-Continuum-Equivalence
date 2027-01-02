# An exponential cost of time reversal below the visible dimension

Exact positive-gap words can conceal the direction of time completely. Below the visible dimension this requires **exponential separation of the hidden path laws in opposite directions**. The conclusion is uniform over stationary tails and over the masses of individual sites. A second result excludes arbitrarily deep finite traps, even far out in the tail.

## 1. Framework and statement

Use the notation of [alternating cuts](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) and the [signed-join extension](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-AC.md). Assume a rank violation in either of their senses.

* At a single positive step, there are exact selectors \(T_i W_j1=\delta_{ij}1\) for \(D>V(2L+1)\) labels and halves of at most \(L\) steps.
* For a time set satisfying the norm-span hypothesis (R1), there are \(D>V(2L+1)\) independent continuum columns propagated through at most \(L\) steps.

Here \(V(a)\) bounds the number of sites within \(a\) jumps in the undirected union, and \(V(a)=O((1+a)^n)\). This applies to separated placements in \(n<d\) dimensions for the visible rank-\(d\) tori, in particular \(2\) versus \(1\), and to the mixed-time chart setting. Fix the continuum tests, a common bound on the hidden marks, and the packing bounds. Use the finite sublist of times of (R2) including a blank time, sampled independently with fixed probabilities \(p_s>0\). The schedule is recorded. For one step the schedule is trivial.

Let \(P_s\) be any candidate stationary directed realization of all the words, with common probability \(\pi\) positive on the sites. On counting coordinates define the symmetric nonnegative-entry matrix
\[
      G(x,y)=\sum_s p_s \sqrt{P_s(x,y)P_s(y,x)} .
\]

**Theorem 1.** There is a constant \(\gamma>0\), depending only on the fixed data above, such that
\[
                     \|G\|_{\ell^2\to\ell^2}\le e^{-\gamma}.       \tag{H1}
\]
Consequently, if \(M_j\) is the stationary law of the sites and schedule labels on a path of \(j\) jumps and \(M_j^\leftarrow\) its time reversal with edge labels reversed in order, then
\[
   \sum_{\omega}\sqrt{M_j(\omega)M_j^\leftarrow(\omega)}
        =\langle\sqrt\pi,G^j\sqrt\pi\rangle\le e^{-\gamma j}.      \tag{H2}
\]
All measured words can be exactly time symmetric while the optimal error of deciding the hidden direction with equal priors is at most \(e^{-\gamma j}/2\). The expected log likelihood ratio per jump is at least \(2\gamma\), allowing infinity, by Jensen. This statement concerns the hidden experiment. It does not assert an arrow of time in the observed process.

## 2. Low relative entropy forces the same fixed words

Use any finite alphabet of weak positive likelihoods spanning the marks, formed on both sides by the same affine combinations with the unit. For instance, for \(b\) real marks bounded by \(M\ge1\), use the \(2b\) probabilities \((1\pm f_i/(2M))/(2b)\). Their stationary output and schedule law is identical by the word hypothesis.

Let \(R_s(x,y)\) be a competing joint kernel for an edge label \(s\) and next site \(y\), so \(\sum_{s,y}R_s(x,y)=1\). Assume \(\sum_s R_s\) has stationary probability \(\nu\) of finite support in the candidate. Use the same emissions from its sites. The cost per tick is
\[
       I=\sum_{x,s,y}\nu_x R_s(x,y)
                        \log\frac{R_s(x,y)}{p_s P_s(x,y)}.        \tag{H3}
\]
The next conclusion is uniform as the candidate, finite support and control vary. If \(I\to0\), every fixed joint probability of output and schedule words tends to the corresponding continuum value.

Indeed on \(N\) transitions the relative entropy of the controlled observations against the prescribed continuum law is at most \(D(\nu\Vert\pi)+NI\) by the chain rule and projection. In the continuum, the empirical frequency of each fixed word of length \(l\) deviates by any fixed \(\eta>0\) from its mean with probability at most \(C_\eta e^{-c_\eta N}\). To see this, split starts into disjoint \(l\)-tick runs by residue, including a terminal tick if necessary. At the start of each run the continuum state has a transition \(K\) to the next start with a fixed probability-volume minorant from the finitely many positive heat steps. The conditional mean of a centered run indicator is a mean-zero bounded \(f\). Thus \(u=\sum_{a\ge0}K^a f\) is bounded by the minorant. Adding \(u(X_{\rm next})-u(X_{\rm start})\) to each centered indicator gives bounded martingale differences. Their exponential bound follows from the elementary conditional exponential moment bound for centered bounded increments. Sum over the fixed residues.

For this deviation event the controlled probability is at most
\[
       \frac{D(\nu\Vert\pi)+NI+\log 2}{c_\eta N-\log C_\eta}
\]
by the binary relative entropy inequality. First send \(N\to\infty\) separately for each control. Stationarity bounds the discrepancy of its one-word probability by \(\eta+I/c_\eta\). This proves the claim. There is no uniform requirement on \(D(\nu\Vert\pi)\).

Write \(A_s=R_s/p_s\). Expanding marks in the likelihood alphabet and dividing by the fixed schedule weights shows that all fixed scalar words formed with \(A_s\) and the site marks under \(\nu\) tend to the continuum words. The \(A_s\) need not be individually stochastic. Blanks in a prescribed list use the same \(A_s\) as marked steps.

## 3. A finite obstruction to reversible controls

Suppose each \(R_s\) satisfies detailed balance with \(\nu\), so \(A_s\) is self-adjoint there. A sequence of such controls cannot have \(I\to0\). The following argument avoids any concentration estimate on \(\nu\).

Use the \(D^k\)-square matrix \(U_k\) of operator words from (AC5) with the fixed signed join of (R2), or its selector form in (AC8). Thus \(H_k\), its matrix of stationary continuum means, has least singular value at least \(2^{-k}\). Each continuum word entry acting on \(1\) has norm at most \(C^k\). Prefix every entry by \(q=Qk\) blank steps at one fixed measured time. Denote by \(B_k(x)\) the matrix resulting from applying these prefixed entries to \(1\). In the continuum the centered heat estimate gives
\[
       \int\|B_k(x)-H_k\|_{\rm F}^2\,d\mu(x)
            \le D^{2k} C^{2k} e^{-2cq} < 4^{-k}/2,               \tag{H4}
\]
for a sufficiently large fixed integer \(Q\). The norm is Frobenius. For a control, form this same expression with \(A_s\) and \(\nu\). Since all \(A_s\) are self-adjoint, the squared norms expand into measured scalar words by formal reversal and conjugation. The two prefixed halves meet across positive blank steps. Hence for each fixed \(k\) the control expression tends to (H4) if \(I\to0\).

At **each** control site \(x\), however, the matrix \(B_k(x)\) has rank at most \(V(q+L)V(2L+1)^{k-1}\). Cut between the two halves of each of the \(k\) pairs. For fixed cut sites the successive blocks depend alternately on row and column labels, giving an outer product. The first cut is within \(q+L\) jumps of \(x\) and consecutive cuts are within \(2L+1\). This count holds for signed steps and for arbitrary row sums. Choose one fixed large \(k\) so the rank is less than \(D^k\), possible by polynomial packing and the strict surplus. The squared distance from \(H_k\) at every site is then at least \(4^{-k}\), contradicting (H4).

It follows that \(I\ge\gamma>0\) for all such reversible controls. This argument also works on arbitrary finite supports with zero edges removed.

## 4. From controlled cost to the operator and local bounds

For a finite principal submatrix of \(G\), take a connected block with positive top eigenvalue \(\lambda\) and positive unit eigenvector \(v\). On this block set
\[
      R_s(x,y)=p_s\sqrt{P_s(x,y)P_s(y,x)}
                             \frac{v_y}{\lambda v_x},
             \qquad \nu_x=v_x^2 .
\]
These joint kernels are reversible for each label and sum to a stochastic matrix. In (H3) the \(v\)-ratios cancel by stationarity and the antisymmetric log transition ratios by reversibility. Thus \(I=-\log\lambda\), proving \(\lambda\le e^{-\gamma}\). Symmetry and nonnegative entries bound absolute quadratic forms by those on absolute values, so finite supports give (H1). Factoring path probabilities proves (H2).

For any site set \(E\) with \(\pi(E)>0\), test (H1) on \(\sqrt\pi\,1_E\). With \(a_s(x,y)=\pi_x p_sP_s(x,y)\) one obtains
\[
 \sum_{x\in E,y\notin E,s}a_s(x,y)
   +\frac12\sum_{x,y\in E,s}
       \big(\sqrt{a_s(x,y)}-\sqrt{a_s(y,x)}\big)^2
          \ \ge\ (1-e^{-\gamma})\pi(E).                           \tag{H5}
\]
Thus **every** low-boundary region must have a fixed positive relative amount of internal irreversibility, even if its entire mass tends to zero. A sequence of remote pockets becoming asymptotically closed and reversible is excluded. The absolute exterior bounds from (AC10) alone do not give this relative conclusion.

The same argument applies after conditioning on the common recorded likelihood words and schedule. The forward and reversed observed marginals coincide. Averaging the conditional path affinities over that marginal gives (H2), since the conditional emission laws given hidden paths are identical in the two comparisons. Consequently for almost every infinite record the conditional affinity on the initial \(j\)-step segment given that segment's record is at most \(e^{-\gamma'j}\) eventually, for each \(0<\gamma'<\gamma\), by Markov and summability. This is a statement about the two posterior path laws. The observed record alone never distinguishes the two directions.

**On the line, skips must carry mass.** For one measured step, number occupied sites in increasing order. Every jump crosses at most \(A\) index cuts for a fixed integer \(A\) by separation. Write \(\tau(E)\) for outgoing stationary flow and \(b(E)\) for the stationary mass of jumps whose endpoints lie in \(E\) and which skip at least one intermediate site. Every interval of consecutive indices satisfies
\[
        (1-e^{-\gamma})\pi(E)
             \le (1+2A)\tau(E)+(1+A)b(E).                         \tag{H5a}
\]
Indeed each unordered internal edge contributes at most the absolute net current to the second term of (H5). Skipping edges contribute at most \(b(E)\). For an interval of at least \(A\) sites, total current across each internal index cut is zero by stationarity. Only the corresponding nearest-neighbor edge and skipping edges cross it. No edge can cross the whole interval from exterior to exterior. Summing absolute nearest-neighbor currents therefore costs at most \(A(b(E)+2\tau(E))\), counting both orientations of boundary flow. For shorter intervals apply stationary balance just to the part in \(E\) to the left of each cut. Internal skipping edges still cost at most \(A b(E)\) in total, and boundary edges cost at most \(2A\tau(E)\) over fewer than \(A\) cuts. This proves (H5a). In particular global skips have probability at least \((1-e^{-\gamma})/(1+A)\). Even in a very light remote interval skips must retain a fixed conditional frequency if its relative outgoing flow is small.

## 5. Confinement without assumptions on circulation

Let \(P=\sum_s p_sP_s\). For every finite set \(F\) of sites there is an integer \(N=O(\log(2+|F|))\) and \(\theta\ge c(2+|F|)^{-b}\) such that
\[
    \Pr_\pi\{X_{aN}\in F,\ 0\le a\le k\}\le (1-\theta)^k
                    \qquad (k\ge1).                              \tag{H6}
\]
Indeed the signed test (R3) has a hidden transfer \(Z_H\) zero on rows or columns in \(F\), with \(|Z_H|\le C(2+|F|)^b P^N\) entrywise. Its continuum kernel \(Z_C\) is between \(1/2\) and \(3/2\). Thus \(U_H=P^N-2\theta Z_H\) is nonnegative for a sufficiently small fixed prefactor in \(\theta=c(2+|F|)^{-b}\). For \(U_C=K_\star^N-2\theta Z_C\), the positive lower bound of the averaged heat kernel \(K_\star\) persists in all powers. Decreasing \(c\) makes \(U_C\) nonnegative as well, with row sum at most \(1-\theta\). The contribution of paths remaining in \(F\) at the displayed times to \(\pi U_H^k1\) is their ordinary sampled probability, since those matrix entries are unchanged. The full scalar equals \(\langle1,U_C^k1\rangle\) by the word identities. This gives (H6).

In particular the spectral radius of the process killed on leaving \(F\) is at most \((1-\theta)^{1/N}\) by considering \(kN\) steps and using positivity of all initial masses in \(F\). No superpolynomially deep finite traps are possible, even at arbitrarily distant locations. The bound controls the asymptotic exponential rate of staying in a fixed set, without asserting a uniform prefactor for every starting site.

Neither (H1) nor (H6) precludes a directed model with pervasive irreversible currents and a heavy tail. The unrestricted placement question is still open in these arguments.
