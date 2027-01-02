# Local curvature tests from a fixed law and the role of the clocks

A change of weights on the **recorded letters** tests regions of a heat source without changing the tick. For sufficiently fine sensors the entropy cost of that changed law has a curvature correction with a Dirichlet energy penalty. The penalty can be measured and subtracted using the relative entropy rate of the two observable laws.

The degree conclusion differs from the ordinary stationary approximation result. In dimension four a single smooth strictly positive alphabet at a fixed positive tick can have minimal approximating degree 16 in stationary mismatch and both ordinary relative entropy rates, while every exact model of that same law with subexponential log-accuracy covering count needs at least 17 successors somewhere. The same obstruction applies to uniform two-sided log-loss approximation. No exact upper degree of 17 is claimed.

## 1. Review of the stationary tail arguments

The following checks concern [HC and HR](tail-constant.md) and [CT, CS](triple-tail.md) with [the reversible construction and its audit](review-triple-tail.md). Distinguish the number of distinct positive gaps from the number of independent future branches. An ordinary stationary chain supplies past and future conditional laws. Reversibility identifies the two orientations, but a directed ordinary record does not supply repeated independent forward futures from one root.

### 1.1. Ordinary stationary records

**HC.** One tick is enough. For clarity let \(F\) be the inexpensive frequency set with \(2\tau A(p)\le(1-\delta)u\). The two test matrices in (HC2) come from strict half words at that same tick, with sup norms at most \(e^{(1-\delta/2)u/2}\) at large \(u\). The second line of (HC2) inserts one more ordinary blank. Thus its error is bounded entrywise by \(2e^{-\delta u/2}\) after discarding a set of mass \(e^{-u}\). The other lines have the same bound up to a fixed alphabet constant. No smaller gap or exponent interpolation is involved. The near-identity left correction is bounded independently of \(u\), whereas the oblique projection \(UV^*\) need not be bounded uniformly.

For (HC6) the array of products of the individual compressions is evaluated on the common interior of \(F\), dropping \(o(|F|)\) frequencies for a fixed array size \(k\). The factor there is \(e^{-\tau Q(p-(i+j)a)}\). The Vandermonde factor has a fixed positive smallest singular value and the two diagonal scalings and common scalar cost at most \(e^{C_k u^{2/3}}\) in inverse norm. Thus the small errors of the individual compressions remain harmless. Replacing powers on the left costs at most \((i+k-1)r\) ranks in block row \(i\), and the transposed right replacements cost \((j+k-1)r\) in column \(j\). Summing gives \(3k(k-1)r\). These are dimension bounds and do not multiply the large norm of the oblique projection. At \(k=2D\) the resulting coefficient is \(1+1/(12D-5)\). I find no clock dependence hidden in this argument. The reference to \(1/(16D)\) in the discussion after (HC7) is a comparison with a weaker bound, rather than a separate assumption.

For (HC10), the written order of the measured letters matters. Every proper prefix of the ordered powers has one of the stated exponent vectors. The \(4J^2r\) bound counts rows and columns separately. The inverse estimate on the interior uses the lower bound for the **one fixed** torus heat density after factoring out the scalar and two diagonal terms. The powers growing with \(u\) are powers of compressed matrices estimated by (HC2), not observed zero-gap products. For (HC11) the genuinely additional hypothesis is the reversible-half isometry. In (HC13) the two descriptions agree in their main term \(\langle U_{p+a},H D_aU_p\rangle\) by using the conjugate shift on the other side. The mass-bin widths need constants chosen before selecting the fixed array size. This works since the coefficient of \(u^{2/3}\) in the inverse heat cost is independent of that fixed size. The argument for a model-independent gap with unbounded degree is specifically rank one.

In HA and HB the model changes with precision. The lattice packing argument controls both sides of a seam by the stationary Fourier coefficient bound, including one unheated endpoint shifted by a bounded increment. This gives the matching constant when the logarithm of the horizon is \(o(u)\) and the horizon exceeds the preparation length by an unbounded factor. The signed correction in HB uses two independent signs only on a group indexed by an ordered frequency pair. Their separate means, including a single mark, vanish. Their product has exactly the intended mean after insertion of the modified likelihood. This is compatible with one tick and ordinary site emissions. The larger-horizon coefficient additionally uses the prediction argument of [SS and BH](bar-d.md).

### 1.2. Three-arm data

The isometry in (TJ1) requires the **two-arm** law, which is contained in the triple experiment by taking a blank arm. For a site \(x\), let \(v_x\) be its evaluation vector and \(U_x\) the span of all successor rows. The identities imply
\[
              K_s v_x,\quad M_{e_a}K_s v_x\ \in U_x
\]
for every measured \(s\) and every signed generating character \(e_a\). With a union degree bound \(D\), the proof of CT uses \(D+1\) distinct times to bound the number of occupied energies. It uses the linear independence of their exponential evaluation matrix. It does **not** require accumulation, continuity or a dense interval. After the support bound is obtained, the triad test and all quantitative estimates use only one selected tick. The third arm is essential for the product of three independent conditional columns. The valuation argument in CS replaces the clock requirement by a polynomial jump-growth hypothesis at a single tick. Its output exponent \(d+2\) gives the support conclusion up to placement dimension \(d+1\). A pure bounded-degree hypothesis alone, allowing exponential growth, does not entail that argument.

The reversible construction TR+ allows restriction to **any** nonempty subset of its ray. In its slot formula the scalar projection, conditional weights, overlapping profile corrections and cubic location law are selected independently of \(s\). In the positivity estimate the comparison series decreases termwise with \(s\), and the lower bound of the actual heat density holds on the entire ray by composing the heat at \(t_0\) with later Markov steps. Thus no number of clocks enters the upper mass exponent. One must use the block-two pointwise identity in §7.2 when substituting the full scalar operator for the low-slot return, instead of just the averaged identity from §5. These are checks on the clock and comparison logic, taking the referenced geometric placement and small-slot construction as inputs.

## 2. Improving the one-clock degree loss

**Theorem LD.** Under HC one can replace its loss \(1/(12D-5)\) by \(1/(8D-3)\):
\[
        \liminf_{u\to\infty} \frac{N_\pi(e^{-u})}{u^{d/3}}
                         \ge \left(1+\frac{1}{8D-3}\right)c_{\rm cut}.     \tag{LD1}
\]
This is a necessary bound, with no assertion that this strict excess is optimal. The idea is to allow true integer powers, including negative powers, on the finite retained microscopic sites. An inverse is used only in exact rank calculations. Its norm need not be bounded.

Use (HC2) and its corrected left inverse and notation. In particular \(U,V^*\) have \(V^*U=I\), the retained dimensions are \(M,m\), and \(r=M-m\). Write \(Z\) for \(D_a\) on the retained sites. Replace any zero diagonal entries by arbitrarily small nonzero complex numbers. The perturbation can be chosen after \(U,V\) are known, separately for each \(u\), so that \(V^*ZU\) still differs from \(\Pi X\Pi\) by \(O(e^{-c_\delta u})\). This uses only finite dimensions and the direct positive-power estimate. It is a rank test on a finite array, with no change to the observed experiment.

The compressed shift \(\Pi X\Pi\) is a partial permutation. Complete it to a permutation \(S\) by matching the unused rows and columns. The rank of the change is \(o(m)\) by the boundary estimate of HC. Put
\[
      A=V^*ZU+S-\Pi X\Pi,\qquad T=V^*P U.
\]
Then \(A\) differs from \(S\) exponentially little. In particular \(A\) is invertible for large \(u\), and for every fixed integer \(l\), \(A^l=S^l+O_l(e^{-c_\delta u})\), including negative \(l\). Each of
\[
               E_L=V^*Z-A V^*,\qquad E_R=ZU-UA
\]
has rank at most \(r+o(m)\) by inserting \(UV^*\). This says nothing about the sizes of these errors.

Form the \(k\)-square array of blocks \(V^*Z^{i-j}P Z^{j-i}U\), \(0\le i,j<k\). As in HC its total rank is at most the number of retained directed edges. On each edge \(x\to y\) the two index factors are the \(i\)-th and minus \(j\)-th powers of \(Z(x)/Z(y)\). These are defined regardless of how small the perturbed entries are.

For any integer \(l\), the difference \(V^*Z^l-A^l V^*\) is a sum of terms
\[
                          \pm A^s E_L Z^{l-1-s}
\]
over \(0\le s<l\) for \(l>0\), or \(l\le s<0\) for \(l<0\). This is the same telescoping identity in opposite directions. In block row \(i\) all the required \(s\) lie in \(i-k+1\le s<i\), exactly \(k-1\) possible exponents. Thus replacing the left products costs at most \(k(k-1)(r+o(m))\) ranks in the whole array. Transposing the right-side identity gives the same charge for the right products. The remaining array is
\[
                           [A^{i-j}T A^{j-i}]_{i,j}.
\]
Its norm difference from the array with \(S\) and the compressed heat step is exponentially small for fixed \(k\). On the common interior of \(F\), the latter splits into blocks \([e^{-\tau Q(p-(i-j)a)}]_{i,j}\) at each frequency \(p\). Factoring out the common heat multiplier and two diagonal scalings leaves the strictly positive definite Gaussian matrix on the fixed offsets. Its smallest singular value after scaling is at least \(c_k e^{-C_k u^{2/3}}\). This proves
\[
                 k(m-o(m))\le D M+2k(k-1)(M-m+o(m)).
\]
With \(k=2D\), taking the lower limit and then decreasing the original window loss \(\delta\) proves (LD1). The same argument applies to the finite approximants of HA outside their required small block errors, in the sense that a uniform degree bound forces the same excess over the leading rank.

## 3. Fewer positive clocks for the three-arm lower bound

First one can strengthen the direct degree test of CT. For a finite measured set \(S\subset\mathbb Z^d\) of available shifts including zero define
\[
            b_S(r)=\min_{|A|=r}|A+S|,\qquad
            r_*=\max\{r\ge1:b_S(r)\le D\},
\]
using zero if the set is empty. Suppose the frequencies include a lattice basis and their negatives and the union degree is at most \(D\).

**Theorem LC.** If \(r_*=0\) no two-arm model is possible. Otherwise \(r_*+1\) distinct positive gaps suffice for (CT1). In particular \(D-2d+1\) distinct times suffice when only the coordinate shifts and the blank are used and \(D\ge2d+1\).

**Proof.** Any \(r\)-dimensional subspace \(W\) of complex torus \(L^2\) satisfies
\[
                     \dim\sum_{a\in S} e_a W\ge b_S(r).
\]
Indeed the module generated by a basis of \(W\) over Laurent polynomials has no torsion, since a nonzero Laurent polynomial vanishes only on a null set. Choose a maximal independent sublist over that ring. Clearing one common denominator embeds the module into a finite free module by multiplying the coordinates relative to this list by that denominator. In the image of \(W\) choose a linear basis with distinct leading monomials, retaining the free-component label, for a translation-invariant lexicographic order. The shifts translate these leading indices. The counts in the different components add and are at least \(b_S(r)\) in total by translating their finite index sets far enough apart in \(\mathbb Z^d\). This proves the inequality. The elementary ordered sumset bound \(b_S(r)\ge r+|S|-1\) follows by ordering both sets along a separating linear functional and traversing first one list then the other.

Take \(W=\operatorname{span}\{K_s v_x\}\) in (TJ1), so \(\sum_{a\in S}e_a W\subset U_x\). The row is nonzero since the constant is present. Thus \(\dim W\le r_*\). If the row occupied \(r_*+1\) energies, then projection onto them at \(r_*+1\) distinct times would give that many independent vectors. This is the nonsingular exponential matrix of CT. Hence every row occupies at most \(r_*\) energies. The shifted rows lie in \(U_x\), whose vectors occupy at most \(D r_*\) energies each. The separating energy tuple in CT now gives at most \(r_*(D r_*)^d\) frequencies in each row. The three-arm triad count at one chosen time gives (CT1).

### 3.1. A bound independent of the jump constant

If the undirected union of step supports has polynomial ball growth \(V(l)=O((1+l)^n)\), then \(q\) rationally independent positive gaps with \(2q>n\) suffice, independently of \(D\). Indeed suppose row supports are unbounded. One of the coordinates \(B(p,e_i)\) must have arbitrarily many distinct values on individual rows, as these coordinates together are injective. Here \(Q\) is the heat quadratic form and \(B\) its polarization. For each of the \(q\) times use a zero-shift loop of common length \(O(m)\) per time whose sum of partial shifts is \(b_j e_i\) with \(0\le b_j<m^2\). For example hold at height \(m\) for a chosen number of ticks while climbing and descending a coordinate ladder, and hold at a chosen second height for one tick to obtain the remainder. Blank padding at zero and the fixed sum from the ladder give a common extra offset, harmless for independence.

Concatenating the loops and applying the adjoints in (TJ1) gives on the chosen row, up to nonzero common diagonal and individual scalar factors,
\[
                      \exp\left(2 B(p,e_i)\sum_{j=1}^q b_j t_j\right).
\]
Changing the sign of all increments if necessary gives the indicated sign. All \(m^{2q}\) exponents are distinct by rational independence. On that many different real inputs the resulting exponential matrix is nonsingular by successive differentiation and Rolle's theorem. But the orbit span costs at most \(V(Cm)\) dimensions by (TJ1). This contradicts \(2q>n\) for large \(m\). The supports are uniformly bounded and again a single tick finishes the count. Rational independence is required here, unlike the preceding degree test. At \(q=1\) the stronger single-clock conclusion in dimension \(d+1\) is supplied by CS.

## 4. A family of degree tests on a single stationary word table

Let \(P\) be a finite-alphabet observation of ordinary heat at one fixed time \(t>0\) on a closed connected manifold with probability volume \(\mu\). Use a vector \(c=(c_i)\) of strictly positive letter weights. Multiply each observed word by the product of its letter weights and renormalize at length \(N\). Write this probability as
\[
     R_N(y)=P_N(y)\prod_{j=1}^N c_{y_j}/Z_N .
\]
There is a stationary law \(P^c\) obtained from the middle windows of these probabilities as the distance to both ends tends to infinity. The pressure \(\log\lambda_c=\lim_N N^{-1}\log Z_N\), the stationary law \(P^c\), and
\[
       I(c)=\sum_i P^c(Y_0=i)\log c_i-\log\lambda_c
            =\lim_N N^{-1}D(P^c_N\Vert P_N)                               \tag{LW1}
\]
are intrinsic to the one given table. Denote by \(\mathcal C\) the rate [BR3](bar-d.md), the difference between the entropy rate and the maximal asymptotic conditional letter entropy in a product mixture.

**Theorem LW.** Suppose \(P\) has an exact stationary countable site realization, with initial state covering exponent
\[
                   a_\pi=\liminf_{u\to\infty}\frac{\log N_\pi(e^{-u})}{u}
                                  <\infty .
\]
Let \(B_N\) be the supremal number of possible length-\(N\) hidden paths from one starting site. Then
\[
          \limsup_{N\to\infty}\frac{\log B_N}{N}
             \ \ge\ \sup_{c>0}\{\mathcal C(P^c)-a_\pi I(c)\}.               \tag{LW2}
\]
In particular if each site has at most \(D\) successors, the left side can be replaced by \(\log D\). When \(a_\pi=0\) there is no penalty at any tilt. The same degree bound without penalty holds for a sequence of finite models of degree at most \(D\) with
\[
       \lim_{j\to\infty}\limsup_{N\to\infty}
       N^{-1}\max_{y}\big|\log(Q^{(j)}_N(y)/P_N(y))\big|=0.                \tag{LW3}
\]
Uniform next-letter log approximation implies this condition. Neither absolute continuity of hidden trajectories across different models nor reversibility is required.

**The stationary weighting.** Put \(w(x)=\sum_i c_i f_i(x)\), where \(f_i\) are the likelihoods and \(K_t\) the heat operator. Choose \(g>0\) solving \(w K_t g=\lambda_c g\). For existence use the compact self-adjoint positive operator \(\sqrt w K_t\sqrt w\). Its top eigenfunction can be taken nonnegative by the absolute-value Rayleigh comparison, is strictly positive by the kernel minimum, and is bounded above and away from zero by the eigen-equation. Multiplying by \(\sqrt w\) gives \(g\). Define the new transition, probability density and likelihoods by
\[
  k_t^g(x,y)=k_t(x,y)\frac{g(y)}{K_tg(x)},\qquad
  \rho_{t,g}(x)=\frac{g(x)K_t g(x)}{\langle g,K_tg\rangle},\qquad
  f_i^c(x)=\frac{c_i f_i(x)}{w(x)}.                                      \tag{LW4}
\]
The transition preserves this density by symmetry. Its kernel with respect to probability volume has positive upper and lower bounds for this fixed experiment, so it is uniformly mixing.

On the joint path of the \(N\) states and letters the ratio of (LW4) to the original law is exactly
\[
     \frac{K_tg(x_1)\,K_tg(x_N)}{\langle g,K_tg\rangle}
                            \lambda_c^{-N}\prod_{j=1}^N c_{y_j}.          \tag{LW5}
\]
This follows by telescoping the ratios of \(g\) and using \(wK_tg=\lambda_c g\). Thus \(Z_N\asymp\lambda_c^N\) and \(R_N\) is bounded above and below by fixed positive multiples of \(P^c_N\), the stationary observations in (LW4). Equivalently \(R_N\) is obtained by reweighting just the two endpoints of (LW4) by bounded positive factors. The forward and reverse mixing estimates therefore give the asserted middle-window limit. Equation (LW1) follows by integrating the logarithm after marginalization, since the remaining endpoint factor is bounded in both directions.

**Proof of the degree test.** The strong product-mixture converse [BX1](bar-d.md) holds for \(P^c\). Its proof uses only the transition minorant, uniform positive letter floor and geometric forgetting of log predictions. All hold in (LW4) for the nonzero letters. For example after a letter, propagation by the positive kernel bounds the density of the next state above and away from zero. Ratios of two propagated densities contract in range by a fixed factor by the kernel minorization, since both densities are multiplied by the same nonnegative likelihood before the update. This gives the required forgetting.

Choose \(u_j\to\infty\) on which the covering ratio tends to \(a_\pi\). For any \(\delta>0\), take \(N=\lfloor u_j/(I(c)+2\delta)\rfloor\) and keep \(N_\pi(e^{-u_j})\) initial sites. Reweight the hidden emission products by the same letter weights as in \(R_N\), with the same normalizer. The resulting retained subprobability is a sum of at most \(N_\pi(e^{-u_j}) B_N\) product-letter measures. It has mass tending to one. Indeed on words with
\[
                 N^{-1}\sum_l\log c_{y_l}-\log\lambda_c\le I(c)+\delta
\]
the omitted contribution is at most \(C e^{-u_j+N(I(c)+\delta)}\). The complementary words have probability tending to zero under \(P^c_N\) by ergodicity, hence also under \(R_N\). Normalizing the retained subprobability therefore gives a product mixture of overlap bounded below by a positive constant with \(P^c_N\). Formula (BX1) forces the lower limit of its log count divided by \(N\) to be at least \(\mathcal C(P^c)\). Decrease \(\delta\) to zero to obtain (LW2).

For (LW3) weight the finite competitor's entire \(N\)-word law, with its own normalizer. An absolute log discrepancy at most \(\epsilon N\) before reweighting gives discrepancy at most \(2\epsilon N\) from \(R_N\) afterwards. Its overlap with \(P^c_N\) is at least \(C^{-1}e^{-2\epsilon N}\). If \(\log D<\mathcal C(P^c)\), then for every fixed finite competitor its product count is at most its site number times \(D^{N-1}\). The uniform exponent in (BX1) contradicts the last overlap bound once \(\epsilon\) is sufficiently small. This proves the claim. In particular no control of how fast the number of hidden sites may increase in (LW3) is needed.

## 5. Weighted curvature from the original alphabet

Here \(M\) is a closed connected smooth \(d\)-manifold, \(V_M=\operatorname{vol}M\) and \(\mu=dV/V_M\). Denote scalar curvature by \(R\), with the unit round two-sphere assigned \(R=2\). For each small \(t>0\) use a smooth positive resolving alphabet as in [IC](curvature-bound.md), choosing a regular covering as described below. The alphabet will be the same for **every** test function at this \(t\).

Take a positive vector \(h_i\) on this alphabet. Using the original stationary observation table, form
\[
 G(i,j)=\Pr_P\{Y_1=j\mid Y_0=i\},\qquad
                        c_i=\frac{h_i}{\sum_j G(i,j)h_j}.                 \tag{LC1}
\]
There is no assumption that the letters themselves form a Markov chain. The matrix is used only for this one calculation. Everything in (LC1), (LW1) and \(\mathcal C(P^c)\) can be evaluated from one word table and the chosen positive numbers.

**Theorem LK.** For a fixed smooth strictly positive function \(h\) on \(M\), give letter \(i\) the value \(h_i=h(x_i)\) at its resolving cell center. Write \(H=\int h^2\,d\mu\) and \(R_h=H^{-1}\int R h^2\,d\mu\). Then
\[
 \begin{split}
        I(c)&=t\,H^{-1}\int|\nabla h|^2\,d\mu+O_h(t^2),\\
        \mathcal C(P^c)&=d\log2-\frac t2 R_h
                       -2t\,H^{-1}\int|\nabla h|^2\,d\mu+o_h(t).
 \end{split}                                                              \tag{LC2}
\]
Thus the observable combination
\[
         \frac{2}{t}\big(d\log2-\mathcal C(P^c)-2 I(c)\big)
                              = R_h+o_h(1)                               \tag{LC3}
\]
tests curvature averaged with weight \(h^2\), with the localization energy removed. No second sampling gap is used. The asymptotic is a small-\(t\) calibration, with no uniform error asserted over increasingly concentrated \(h\). Strict sign-based degree conclusions below apply at individual fixed positive ticks.

### 5.1. Realizing the weight

Use a maximal \(r/4\)-separated net with \(r=t^5\). Normalize smooth bump functions supported in the radius-\(r\) balls and bounded below on the radius-\(r/4\) balls. Multiply every member by the entries of a fixed smooth positive immersive separating likelihood tuple with a uniform floor. Keep the product letters, then refresh uniformly with probability \(t^{12}\). By bounded overlap every letter mass is comparable with \(r^d\), and the letter vectors still separate by summing over the ball index. A point drawn conditionally on one letter has probability \(O(t^{12})\) of lying outside its assigned ball, uniformly over letters. The analogous bound for the center given the true point holds as well. Thus \((Gh)_i=K_t h(x_i)+O_h(t^5)\) by uniform Lipschitz bounds, and
\[
             c_i=1+O_h(t),\qquad w=w_0+O_h(t^5),
                    \qquad w_0=h/(K_t h).
\]
Normalize \(g\) of (LW4) by \(\sup g/h=1\). With \(P_t^h=K_t(h\,\cdot)/(K_t h)\) we have
\(\lambda_c(g/h)=(w/w_0)P_t^h(g/h)\).
Taking suprema and infima gives \(\lambda_c=1+O_h(t^5)\). For \(n=\lceil1/t\rceil\), the kernel of \((P_t^h)^n\) dominates \(K_{nt}\) times \((\min h/\max h)(\inf w_0)^n\), bounded below uniformly. Iterating the eigen-equation gives \(g/h=(P_t^h)^n(g/h)+O_h(t^4)\). Uniform oscillation contraction therefore gives \(g/h=1+O_h(t^4)\). Both transition densities and stationary probabilities differ from those for \(h\) by relative \(O_h(t^4)\). The tilted observations still resolve the state to the original order since their ratios to the original likelihoods are bounded.

Write \(\Psi=\Delta h/h\). Uniformly, \(\sum_i f_i^c\log c_i=\log w+O_h(t^2)=-t\Psi+O_h(t^2)\), by Taylor expansion. The limiting stationary density is \(h^2/H\) with error \(O_h(t)\). Integrating and using (LW1) gives the first line of (LC2).

### 5.2. Entropy and the tilted increment calculation

The one-step differential entropy of \(k_t^h(x,\cdot)\) in probability volume equals
\[
 \tfrac d2\log(4\pi e t)-\log V_M+
                       t[-R(x)/2+\Delta\log h(x)]+o_h(t).
\]
Indeed multiply the corrected Gaussian of [BQ §18.1](bar-d.md) by \(h(y)/K_t h(x)\). The same entropy error bound applies. In normal coordinates the multiplier adds the linear term \(dh(v)/h\), the quadratic \(\nabla^2h(v,v)/(2h)\), and \(-t\Psi\). Its effect on the integral of \(|v|^2/(4t)\) is \(t\Psi\) by the Gaussian fourth moment, and its own expected logarithm is \(t|\nabla\log h|^2+o(t)\) by the heat expansion. Subtraction gives the formula. In the stationary average the integral of \(\Delta\log h\) against \(h^2/H\) is \(-2\int|\nabla h|^2/H\). Replacing \(h\) by the actual eigenfunction \(g\) costs \(o(t)\) by the relative \(O(t^4)\) estimate and the entropy continuity bound of BQ.

For the lower bound on \(\mathcal C\), use [IC §§2–4](curvature-bound.md). We record the changes to its calculation explicitly. In the resampling channel use stationary density \(\rho_{t,g}\). Both the observation entropy lower bound and the conditional resampling comparison now subtract the differential entropy of this density from the corresponding bound relative to probability volume, so it cancels in their difference. More explicitly the observation entropy is at least \(H(q)+h_{\rm step}-h_\mu(\rho_{t,g})\), and the mean resampled conditional entropy is at least \(\inf_l S_l/l-H(q)+h_\mu(\rho_{t,g})\).

For the coframe increment \(A_z\) in IC, first use \(P_t^h\). Its generator to first order is \(\Delta+b\cdot\nabla\), \(b=2\nabla\log h\). In (IC11) the second coefficient becomes \(-2R(z)/3+4\Psi(z)\). At the anchor this follows by multiplying the normal-coordinate density by the ratio just computed and using the fourth moment for \(|v|^2\). Nearby, the leading coefficient is still exactly \(2d\) since the differential is an isometry. In (IC12) replace \(B_z\) by \(B_z+\omega_z b\) on the small ball, since that is the new conditional increment drift. The same finite-difference proof applies. Powers through the block have uniformly bounded fixed derivative norms on smooth inputs, by writing the step as conjugated heat with intermediate multipliers \(w_0=1+O(t)\) in every fixed derivative norm and using the heat derivative estimate of BLG §19.2.

The cross expectation before its minus sign in IC §3 now has coefficient
\[
       -R(z)+|b(z)|^2+2\operatorname{div}b(z)=-R(z)+4\Psi(z),
\]
since \(\nabla\omega_z=0,\ B_z=0\) at the anchor. Thus the extra terms cancel in (IC10). The endpoint traces (IC13) are unchanged to first order since both expansions (IC8) have no linear term. The remaining moment bounds in IC apply by uniform domination of the short path law by ordinary heat. Replacing \(h\) by \(g\) over \(m=\lceil t^{-3/5}\rceil\) ticks costs \(O(mt^4)\) in total variation and hence \(O(m^2t^4)=o(t^2)\) in the normalized squared statistic, whose supremum is \(O(m)\). The resampling errors remain \(O(t^5)\) in root mean square. Thus (IC14)–(IC17) hold with the curvature average \(R_h\), the two terms again cancel, and the conditional entropy upper bound (IC5) is unchanged. This proves the lower line of (LC2) as a lower estimate.

For the reverse estimate insert the ordinary conditional heat midpoint between consecutive states. For \(P_t^h\), writing \(u=K_{t/2}h\), the two half steps are \(P_{t/2}^{u}\) and \(P_{t/2}^h\). The midpoint-to-midpoint row equals \(P_{t/2}^h P_{t/2}^{u}\). Its ratio to \(k_t^h(x,y)\) is
\[
       \frac{u(y)}{h(y)}\frac{K_t h(x)}{u(x)}
                   \mathbb E_{x,y}^{\rm bridge} w_0(Z).
\]
Here \(Z\) is the ordinary heat midpoint. Expanding the three factors to order \(t\) leaves \(t[(\Psi(x)+\Psi(y))/2-\mathbb E\Psi(Z)]+O(t^2)\). Integrated in \(y\) against the row, its absolute error is \(O(t^{3/2})\) by Lipschitz continuity and the heat increment bounds. Thus the row entropy differs by \(o(t)\). The two half-step entropies use the same first coefficient at time \(t/2\) since \(u=h+O(t)\) smoothly. All initial densities in these averages are \(h^2/H+O(t)\), and substituting \(g\) changes the finite bridge densities by relative \(O(t^4)\). The information per tick disclosed by the midpoints is the sum of the two full-step entropies minus the two half-step entropies by the chain rule. It is therefore the right side of (LC2) through \(o(t)\). Conditional independence given midpoints proves the upper bound.

## 6. One law separating two degree tests

For exact realizations with \(a_\pi\le a<\infty\), (LW2)–(LC2) force strictly more than \(2^d\) successors somewhere whenever a fixed positive smooth \(h\) satisfies
\[
                 \int_M \big[R h^2+(4+2a)|\nabla h|^2\big]\,d\mu<0.
\]
This holds for every sufficiently small **fixed** positive tick of the specified family. For (LW3) use \(a=0\).

For an example use [BQ §18.4](bar-d.md) but join the two concentric spheres with **one** catenoid neck. The unnormalized scalar integral tends to \(16\pi-8\pi=8\pi>0\). Take \(h=1\) on the neck and both collars. On the two spherical annuli from radius \(2\epsilon\) to \(\sqrt\epsilon\) decrease it to a fixed small positive value \(\delta\) by a smooth cutoff in the normalized logarithm of the radius, constant near the endpoints. Keep it equal to \(\delta\) elsewhere. The energy is \(O(1/|\log\epsilon|)\) by integration of \(C/(r|\log\epsilon|)^2\) against \(O(r\,dr)\). The weighted scalar integral tends to \(-8\pi+16\pi\delta^2<0\) for small \(\delta\). For any prescribed finite \(a\), fix a sufficiently small neck, then take the product with \(d-2\) flat circles and pull back \(h\). The signs persist. By IC and BJ the original resolving law has ordinary approximating degree \(2^d\), but the weighted test on this same record forces at least \(2^d+1\) for the exact tail class and for (LW3). In dimension four these bounds are 16 and 17.

For individual locations, take positive smooth weights with normalized squared densities approaching a point mass. The right side of (LC3) then approaches the scalar curvature there in the iterated order, first the calibration for each fixed weight and then localization. The fixed-law inequalities (LW2) and (LW3) are exact, but the pointwise curvature statement is an asymptotic estimator, not exact numerical localization from a single finite-resolution alphabet. In particular a negative value at one point alone does not remove the Dirichlet penalty in the degree test.
