# RM. Finite moments from annihilating whole spectral intervals

## 1. Why eliminating one line at a time loses information

Recover a pair isometry \(U\) by four positive-gap observations as usual. For a smooth vector \(z\) obtained as a fixed finite sum of products of two observed functions, every \(e^{-sL}z,\ s\in\mathcal S\), has a uniformly bounded lift by applying one actual nonempty composition to corresponding products of the bounded labels. Only this assertion and isometry will be used. Let \(v_\lambda=\Pi_\lambda z/w_\lambda\) at an occupied energy with \(w_\lambda=\|\Pi_\lambda z\|>0\). Retain the finite positive rational-rank-two list of [RK](ranktwo.md) and assume at most \(C(1+X)^2\) occupied energies through \(X\). No upper bound on their multiplicities is needed.

For \(X\ge1\), define
\[
      R(X)=K_2^{-1}(X^2),\qquad S(X)=R(X)/X ,
\]
using fixed positive comparable values at bounded \(X\) when necessary. RK, Section 2 gives \(X\lesssim S(X)\lesssim X^2\) and
\[
       C^{-1}(X/Y)^{1/2}
           \le S(X)/S(Y)\le C(X/Y)^2
                               \qquad(X\ge Y\ge1).              \tag{RM1}
\]
Indeed the logarithmic slopes of \(K_2\) are between \(2/3\) and \(4/3\), hence those of \(S\) are between \(1/2\) and 2 at large arguments. In particular \(S(X)\asymp X\) uniformly exactly under the clock condition \(\log q'=O(q^2)\). Equivalently, with \(q\le X<q'\), up to constants
\[
        S(X)\asymp
               \max\{X,\min(X^2/q,\sqrt{X\log q'/q})\}.          \tag{RM2}
\]
This follows by solving RK1 as in RL3, starting at the candidate \(R=X^2\) and using that saturation holds at the next denominator endpoint.

Put \(A=1+\lambda\), \(X_0=8A\), and
\[
    G_\lambda=\log^+(1/w_\lambda)
             +\sum_{\mu\ne\lambda,\ \mu\le X_0}
                            \log^+(X_0/|\lambda-\mu|),
\]
where sums count occupied energies once. The gap term here is confined to energies \(\le8(1+\lambda)\), independent of the moment order.

**Theorem RM.** For every finite \(p\ge2\),
\[
      \log\|Uv_\lambda\|_p
       \ \le\ C(1-2/p)\big(G_\lambda+A S(p A)\big).              \tag{RM3}
\]
The constant depends only on the count bound, the list, the norm of \(z\), and the fixed bound on its propagated microscopic representatives, with a harmless additive constant absorbed in \(A S(p A)\). The result holds without a placement, probability floor or upper gap assumption.

In particular for the even-even lines of the single product of [U4+](../dcet2/upper_four.md), at \(\log q'=O(q^2)\) every comparison, even through just four, satisfies
\[
     \log\|U\phi_\lambda\|_p
                \le C(p-2)(1+\lambda)^2\qquad(2\le p<\infty).
                                                                    \tag{RM4}
\]
This improves the dependence on \(p\) in [AI](../equivalence_20261227b/focus_rank_smooth_interpolation.md) and weakens the required clock hypothesis. The method for distant energies needs **no** separation of their spectral values and no lower bound on their square coefficients. The same conclusion for arbitrary time ratios holds with the right side of (RM4) replaced by \(Cp(p-2)(1+\lambda)^3\).

## 2. A stable annihilator for an arbitrary high octave

For \(X\) sufficiently large, let \(\mu_1,\ldots,\mu_N\in[X,2X]\) be distinct, with \(N\le C_0 X^2\). Empty octaves can be skipped. One can choose \(N\) actual sums \(s_i\in\mathcal S\) of size \(\asymp S(X)\) such that
\[
          \sum_{j\ne i}\log^+\frac{S(X)}{|s_j-s_i|}
                                  \le C_1 R(X) .                \tag{RM5}
\]
Apply RK, Section 4 at \(D=R(B X)\) for a sufficiently large fixed \(B\), selecting any \(N\) indices. RK5 gives the number since \(K_2(R(BX))=B^2 X^2\). RM1 and RK6 give RM5, absorbing any \(O(N)\) scale change. Bounded \(X\) can use sufficiently many consecutive multiples of a listed time with changed constants.

Choose a single later actual sum \(s_*\in[M S(X),(M+C_2)S(X)]\), for \(M\) sufficiently large and fixed. Interpolate
\[
                  e^{-s_*\mu_j}=\sum_i d_i e^{-s_i\mu_j}
                                \quad(1\le j\le N).
\]
By Cramer's rule and the interlacing determinant formula [JI, equation I1](../equivalence_20261227b/five_joint_filters.md),
\[
           |d_i|\le
             e^{-(s_*-s_i)X}\prod_{l\ne i}
                        \frac{|s_*-s_l|}{|s_i-s_l|}.
\]
In this application the energy Vandermonde cancels **exactly**. For the normalized determinant put the changed time last in the recursion. Its only action in the integrand is multiplication by \(e^{-(s_*-s_i)c}\) with \(c\in[X,2X]\). The time product costs at most \(C_1 R(X)+N\log(M+C_3)\) in the logarithm by RM5. Since \(N=O(R(X))\), choose \(M\) large enough to obtain
\[
                             \sum_i |d_i|\le\tfrac14 e^{-X s_*/2}.
\]
For any target \(\lambda\le X/4\) the filter
\[
     F_X(u)=
           \frac{e^{-s_*u}-\sum_i d_i e^{-s_i u}}
                {e^{-s_*\lambda}-\sum_i d_i e^{-s_i\lambda}}
\]
has value one at the target and zero throughout the prescribed finite list. Its coefficient one-norm is at most \(2e^{s_*\lambda}\). This estimates the cost by \(O(1+\lambda S(X))\) in the logarithm instead of \(O(R(X))\). The saving for \(\lambda\ll X\) is the point of the annihilator.

## 3. Extraction and moments

First cancel all other occupied energies through \(X_0\) by an ordinary interpolation row with values one at \(\lambda\) and zero elsewhere on this list. Use the same supply of times RM5. By the deleted-minor estimate JI as in RK, Section 5, the coefficient one-norm has logarithm bounded by
\[
          C R(X_0)+\sum_{\mu\ne\lambda,\ \mu\le X_0}
                               \log^+(X_0/|\lambda-\mu|).
\]
Only the target energy gap product enters. The factorial quotient costs \(O(R(X_0))\) in the logarithm by the count. The target could itself be zero.

Multiply by the filters of Section 2 for successive disjoint octaves \((X,2X]\), \(X=2^j X_0\), until the final upper cutoff \(Y\) is at least \(p A\). If already \(X_0\ge pA\), take \(Y=X_0\). All exponents are still actual positive sums. Products of the coefficient norms and geometric summation by RM1 give a total logarithmic cost \(\le C(G_\lambda+A S(pA))\). The logarithms of constant factors per octave are absorbed by the same bound. Hence there is a **bounded** microscopic linear combination \(v\) representing \(w_\lambda v_\lambda\) plus frequencies above \(Y\), with
\[
                 \log^+\|v\|_\infty\le C(G_\lambda+A S(p A)).
\]

Use any listed time \(t\) and \(v_j=e^{jt\lambda}P_t^j v\). Successive differences satisfy
\[
  \|v_{j+1}-v_j\|_2\le2\|v\|_\infty e^{-jt(Y-\lambda)},\qquad
  \|v_{j+1}-v_j\|_\infty\le2\|v\|_\infty e^{(j+1)t\lambda}.
\]
Interpolating at \(p\) gives summable ratio \(\le e^{-t(2Y/p-\lambda)}\le e^{-t}\). Taking the \(L^2\) limit, summing in \(L^p\) and dividing by \(w_\lambda\) gives (RM3) without the factor \(1-2/p\). For \(2\le p\le4\), interpolate the case \(4\) with the exact \(L^2\) norm one and use RM1 to compare \(S(4A)\) with \(S(pA)\). For \(p\ge4\) the factor is at least \(1/2\) and is absorbed. This proves RM3.

Take \(z=(f_1\otimes f_2)^2\). For its even-even lines \(G_\lambda\le C A^2\) by UW1, U42 and the interval-count integral U44 over comparable energies, with farther points contributing \(O(A^2)\) by counting. The lines are simple in this sector. RM4 follows from RM3. \(\square\)


## 4. Pointwise growth and the unavoidable critical exponent

Assume the clock condition of RM4 and remain on the even-even sector. For every site \(x\),
\[
       \log^+|U\phi_\lambda(x)|
          \le C(1+\lambda)\sqrt{\log(1/\pi_x)}.                 \tag{RM6}
\]
Indeed if \(L=\log(1/\pi_x)\), evaluation at the site and RM4 give \(L/p+C(p-2)(1+\lambda)^2\). Choose \(p=\max(2,\sqrt L/(1+\lambda))\), increasing the constant. If all positive entries of the listed steps have a common positive floor, detailed balance bounds \(L\le C'(1+d(o,x))\) along a shortest support path. Thus every individual measured eigenvector grows at most like \(\exp(C''(1+\lambda)\sqrt{1+d(o,x)})\).

If \(\pi(B_r(o)^c)\le C_0 e^{-c_0 r}\), an assumption following from any one gapped local step, the elementary tail bound
\[
         \|\mathbf1_{B_r(o)^c}U\phi_\lambda\|_2
                       \le C e^{C(1+\lambda)^2-c r}
\]
follows by \(p=4\). More generally it holds in every fixed finite \(L^p\) with changed constants by using RM4 at \(2p\). On the **17-mode** band, any cubic comparison therefore has a fixed annular escape phenomenon. For each \(\theta>0\) small there exist constants \(0<a_\theta<A_\theta,\ c_\theta>0\) such that at every sufficiently large cutoff \(X\), a fraction at least \(1-\theta\) of even-even lines through \(X\) satisfy
\[
    \|\mathbf1_{\{a_\theta X^2\le d(o,\cdot)\le A_\theta X^2\}}
                        U\phi_\lambda\|_2
                             \ge e^{-c_\theta\log^2 X}.         \tag{RM7}
\]
Use [UPR4–6](../dcet2/upper_profiles.md) at \(p=2\) factors, \(n=3,r=2\), removing the constant strip of zero relative density. This gives the lower bound outside the smaller ball for all but the stated fraction, by singular values and the trace bound for the bad subspace. The outer \(L^2\) tail estimate just proved removes the rest. When the step floor holds, RM6 and the small mass beyond the smaller ball show that a value of magnitude at least \(e^{c'_\theta X^2}\) is attained in the annulus, and the maximum there is at most \(e^{C'_\theta X^2}\). The upper estimate needs the floor only for this supremum assertion.

In the same cubic problem let \(L_{\rm ev}\) be the smooth generator on the even-even sector and define
\[
 S_p=\inf\{s\ge0: U\exp(-s L_{\rm ev}^2)
                   \text{ is bounded into } L^p(\pi)\}.
\]
Every putative cubic comparison satisfies
\[
                   0<c(1-2/p)\le S_p\le C(p-2)<\infty
                                         \qquad(2<p<\infty).      \tag{RM8}
\]
The lower estimate is UPR6 at a fixed good fraction. The upper follows by summing against the eigenbasis using RM4, Cauchy–Schwarz and polynomial spectral growth. In particular for all fixed finite \(p>2\) the critical power in \(\exp(-sL_{\rm ev}^{\alpha})\) is exactly two, and near \(p=2\) the threshold has exact linear order in \(p-2\). This does not assert an \(L^\infty\) estimate, inclusion of the threshold or existence of a cubic comparison. By contrast the four-coordinate constructions in UPT allow the ordinary power one with a positive prescribed threshold. All of these statements use only the original pair isometry. No meaning is assigned to any point map.
