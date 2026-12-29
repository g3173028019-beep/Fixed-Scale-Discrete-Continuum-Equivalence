# FR. The arithmetic and growth of all local time responses in a possible cubic model

## 1. A conditional classification of the time group

Take the 17-mode band of [U4+](../dcet2/upper_four.md), two independent listed times \(t_1,t_2\), and any one reversible comparison through five with the usual bounded labels, full cutoffs and \(|B_R(o)|\le C(1+R)^3\) at one fixed center of the union-support graph. Write \(U\) for its reached pair isometry in counting coordinates and \(P_1,P_2\) for the corresponding step matrices. There is no commutation assumption on the hidden complement.

For a real number \(s\ge0\), call an operator \(A\) a **local response** at \(s\) if it is bounded with finite propagation in the union graph and
\[
                        U^* A=e^{-sL}U^* .
\]
A second class allows equality up to a finite-rank operator. Neither self-adjointness, positivity, nor any uniform norm or propagation bound on this family is imposed. Real rows and operators suffice. Complexification gives the identical tests. For either class put \(\mathcal A\) for the set of admissible times and \(\mathcal G=\langle\mathcal A\rangle_{\mathbb Z}\) for the additive group they generate. Let \(\ell(s)\) be the least nonnegative integer propagation in the given class at \(s\).

**Theorem FR.** In either class,
\[
  \mathbb Zt_1+\mathbb Zt_2\subseteq\mathcal G
   \subseteq \tfrac1M(\mathbb Zt_1+\mathbb Zt_2)
\]
for a finite positive integer \(M\) depending only on the model and chosen pair. The first subgroup has uniformly bounded index in \(\mathcal G\), with a bound independent of all the individual allowed finite ranks, norms and propagation bounds. For every \(s=a t_1+b t_2\in\mathcal A\) in these rational coordinates,
\[
                      |a|+|b|\le C_1\,\ell(s).                   \tag{FR1}
\]
Furthermore, writing \(N(R)=\#\{s\in\mathcal A:\ell(s)\le R\}\),
\[
                            N(R)\asymp (1+R)^2 .
\]
The upper bound uses the larger finite-rank class throughout. The order of the lower bounds on cost is attained on the original semigroup of the two steps, even though support propagation on hidden directions need not commute.

This theorem gives a necessary arithmetic structure for every proposed cubic placement. Its quantifier differs from the rank-three exclusion. The latter permits joint observation at a finite list of steps with one bounded-jump comparison. Here one starts from two steps and tests every auxiliary bounded operator of finite propagation, independently, even modulo finite rank. The conclusions also apply to a measured compression \(U^* A U\) if \(U^*A(I-UU^*)\) has finite rank. The compression identity alone without this last condition is different.

## 2. A simultaneous rank bound for any finite response alphabet

Fix any finite list \(F\) of nonnegative times in the larger class, including \(t_1,t_2\), choosing one witness for each. The two original witnesses can always be taken to be \(P_1,P_2\) with cost at most one. The error subspace
\[
                 E_F=\sum_{s\in F}\operatorname{ran}
                                (U^* A_s-e^{-sL}U^*)
\]
has finite dimension, allowed to depend on \(F\). For an integer \(d\) let \(T_d\) be all distinct sums using this alphabet at total propagation cost at most \(d\), including zero. If some positive time has zero cost, first test any finite sublist of such sums whose chosen words and all their initial subwords have bounded length. The following estimate will in particular exclude zero cost.

Use a sequence \(D=q^2\) of squared convergent denominators of \(t_2/t_1\), and \(d=\lceil A D\rceil\) with \(A\) sufficiently large as in [FW](five_windows.md). Its construction supplies a \(k\)-dimensional subspace \(W\) with \(k\ge c d\) and a map \(Y=U^*\mathbf1_{B_d(o)}M_{\widehat g} U|_W\). On more than any fixed polynomial number of windows it has condition number at most \(C B^{1/64}\), with \(B\) growing as \(\exp(\Theta(\sqrt d))\), and there are \(\gtrsim B^{1/16}\) ordered windows in all. Consequently
\[
                 \{e^{-sL}Y:s\in T\}
\]
has jointly independent columns on \(W\) for **every** finite collection of distinct nonnegative reals \(T\) of size polynomial in \(d\). This is the variation proof of FW1 before any inverse estimate. The real rates need neither a lower gap bound nor an upper bound. All constants in the lower estimate for \(k\) and the geometric size \(d\) are fixed before \(F\).

Suppose for the moment that all costs are at least one. Then \(|T_d|\le(1+d)^{|F|}\). Multiplying the witnesses in each chosen sum and expanding once at the first defect of the intertwining equation gives
\[
  e^{-sL}Y W
        \subseteq U^*\ell^2(B_{2d}(o))
              +\sum_{u\in T_d} e^{-uL} E_F\qquad(s\in T_d).
\]
Indeed every transported error arises from an earlier prefix of some word at cost at most \(d\), and every microscopic product moves the initial vector by at most \(d\) additional graph steps. This includes repeated powers and arbitrary orderings. Taking dimensions and using the simultaneous independence proves
\[
     \big(k-\dim E_F\big)|T_d|\le |B_{2d}(o)|,\qquad
                           |T_d|\le C_2 d^2                    \tag{FR2}
\]
for all sufficiently large \(d\) on the indicated sequence. The constant \(C_2\) is independent of \(F\); only the threshold depends on \(F\). To exclude zero cost for a positive time \(s\), take words of length at most \(\lfloor d^3\rfloor\) in just that time. Their \(1+\lfloor d^3\rfloor\) distinct sums include every required prefix, and all have zero propagation. The same proof contradicts (FR2). Ignore the identity at zero in \(F\) hereafter.

## 3. Index and length bounds

If an \(s\in\mathcal A\) were rationally independent of the chosen pair, the three fixed costs would give \(\gtrsim_s d^3\) distinct sums, contradicting (FR2). Thus all coordinates are rational. For a finite \(F\) let \(M_F\) be the index of \(\mathbb Z^2\) in the subgroup of \(\mathbb Q^2\) generated by the coordinate pairs of \(F\). This index is finite. Every coset has a representative that is a nonnegative sum from \(F\), since the images in the finite quotient form a group under nonnegative addition. Choose one such representative per coset and let \(K_F\) be the largest chosen propagation cost. For \(d\ge2K_F\), add all nonnegative sums of \(t_1,t_2\) of length at most \(\lfloor d/2\rfloor\) to each representative. The sums are distinct across cosets. Hence
\[
                        M_F\binom{\lfloor d/2\rfloor+2}{2}
                                          \le |T_d|\le C_2 d^2 .
\]
This bounds \(M_F\) independently of \(F\). Any finite list of distinct cosets of the full generated group is already witnessed by some finite \(F\). The full index is therefore finite and the displayed lattice containment follows on taking its order as \(M\).

For the length estimate, suppose \(|a|\ge|b|\), \(a\ne0\), and let \(l=\ell(s)\ge1\). Use the two sums \(s,t_2\) plus a bounded number of \(t_1\)'s to separate transverse translates. More explicitly take the points
\[
       i\,s+j\,t_2+h\,t_1,\quad
       0\le i\le\lfloor d/(3l)\rfloor,\quad
       0\le j\le\lfloor d/3\rfloor,\quad
       0\le h<\max(1,\lfloor |a|\rfloor).
\]
For \(d\) large depending on the fixed \(s\) these all have cost at most \(d\). Their first coordinate \(ia+h\) determines \(i,h\) uniquely since the integer range of \(h\) has diameter strictly below \(|a|\). Their second coordinate then determines \(j\). Thus \(|T_d|\gtrsim d^2 \max(1,|a|)/l\), with an absolute constant, and (FR2) proves \(|a|\le C l\). The case \(|b|>|a|\) follows by exchanging the axes. Since the rational coordinates have a common denominator, counting the resulting box proves the upper bound on \(N(R)\). Nonnegative sums of the original two times give the lower bound. This proves FR. \(\square\)

## 4. Comparison of response lengths on finitely generated subsemigroups

For any fixed finite response sublist \(s_1,\ldots,s_h>0\), there is an upper estimate matching (FR1) on its additive semigroup:
\[
               \ell(a t_1+b t_2)\le C_F(|a|+|b|) .
\]
Indeed \(s=\sum n_i s_i\ge(\min s_i)\sum n_i\) and \(\ell(s)\le\sum n_i\ell(s_i)\) by composition, even modulo finite rank. Finally \(s\le\max(t_1,t_2)(|a|+|b|)\). Thus the lower cost is sharp simultaneously on every fixed finite family of admissible additional steps. No claim is made that the full admissible semigroup is finitely generated.

In a separated three-dimensional realization one may use Euclidean propagation throughout, rounding to integers in spacing units and incorporating the fixed jump bound of the original steps in the constants. Indeed truncate on the support-graph ball as before and use that it lies in a Euclidean ball of radius \(O(d)\). All later products stay inside another such ball, which has \(O(d^3)\) sites by packing. The proof is unchanged. In particular the time lattice conclusion is intrinsic to bounded Euclidean propagation as well, even if an extra step need not have finite propagation in the original graph.



## 5. A critical-rank defect for attempted extensions

The cubic count also forces a quantitative obstruction to a single additional local response. Fix the model and the independent pair as in Section 1. There is an integer \(M_0\), independent of \(s\), such that for every \(s>0\) either outside \(\mathbb Q t_1+\mathbb Q t_2\) or of order greater than \(M_0\) in \(\mathbb R/(\mathbb Z t_1+\mathbb Z t_2)\), the following holds. At the unbounded sequence of successful integer radii \(d\) from Section 2, every attempted linear response \(A_s\) of propagation at most \(c d\) has
\[
                  \operatorname{rank}\big((U^* A_s-e^{-sL} U^*)
                               \mathbf1_{\mathcal B_{3d}}\big)
                                      \ \ge\ c' d^3 .            \tag{FR3}
\]
Constants are fixed independently of \(s\) and \(d\), with no bound on the response norm. The same assertion holds for every large \(d\) under the denominator condition in RMx. It is sharp in order by counting sites.

Indeed choose an integer \(M_0\) so large that \((M_0+1)k J\) is at least twice the volume bound for \(\mathcal B_{3d}\), using \(k\gtrsim d\) and \(J=\binom{d+2}2\). Take all rates \(u+j s\) for \(u\in\mathcal T_d\) from FW, \(0\le j\le M_0\). These rates are distinct by the order condition. Their exact translated columns are jointly independent by FW. Implement the base translates first and apply the attempted response \(j\) times. If its propagation is at most \(d/M_0\), every intermediate microscopic vector stays in \(\mathcal B_{3d}\). Now the transported defects need only the \(M_0\) translates \(e^{-l s L}\) for \(0\le l<M_0\), since the two original steps are used before any attempted action. Hence
\[
          (M_0+1)kJ\le |\mathcal B_{3d}|
                 + M_0\operatorname{rank}\big(
                   (U^* A_s-e^{-sL}U^*)\mathbf1_{\mathcal B_{3d}}\big).
\]
This proves (FR3).

The same proof has a singular-value version. Form the ordered set of rates \(F_d=\{u+js\}\) as above and let \(\omega_d\) be the positive logarithm of the reciprocal of its minimum spacing, truncated below at zero. If \(\|A_s\|\le H\), then
\[
 s_{\lfloor c' d^3\rfloor}
       \big((U^* A_s-e^{-sL} U^*)\mathbf1_{\mathcal B_{3d}}\big)
    \ \ge\
 (1+H)^{-M_0}
     \exp\{-C[(d+s) B^2+d^2\omega_d]\}.                         \tag{FR4}
\]
Indeed (FW2), using the larger time span \(O(d+s)\) and the corresponding cofactor factors, gives an exponential lower singular bound on the matrix of all exact columns. Choose the group size with \(J\) replaced by \((M_0+1)J\), still admissible by the window count. In the preceding expansion replace the defect by its best rank-\(\lfloor c'd^3\rfloor-1\) approximation. The resulting column rank is strictly smaller than \((M_0+1)kJ\) by choice of \(c'\). The error norm on the column operator is at most
\(C \sqrt J(1+H)^{M_0}\) times the approximation number in (FR4). This follows by summing the fixed number of attempted powers and by Cauchy–Schwarz over the \(J\) base sums. Absorb constants and \(\sqrt J\) into the exponent. The rank defect in (FR3) is independent of arithmetic spacing even when its size bound in (FR4) is very small.

A two-response version follows by listing any \(M_0+1\) distinct cosets, implementing one attempted step after the exact base words, and charging each error only once. Thus even a family of operators of propagation \(O(d)\) with no action or semigroup relation on the hidden space must incur the full cubic total rank of error for these simultaneous tests. This implication concerns the fixed model and the specified extra actions. It does not rule out a new comparison after changing the time list.
