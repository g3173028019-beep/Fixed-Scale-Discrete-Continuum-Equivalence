# Repeated periodic contacts with exactly \(D\) parameters

**Finding.** I found no circularity in the proof of the dichotomy in [light.md](light.md). There is a stronger version. The smoothing step can use **\(D\) parameters in total** in place of \(d+D\). On every system of finite entropy satisfying the residual condition (L2) with bound \(D\), a single compatible metric \(d_0\) works simultaneously for all \(a>0\) with
\[
 \max\{d,h/a\}\le\dim_H(X,d_a)
 \le\underline{\dim}_B(X,d_a)\le D+h/a,\qquad
 d_a(x,y)=\sup_{j\ge0} e^{-aj} d_0(T^j x,T^j y).                  \tag{RL1}
\]
Here \(d=\dim_{\rm top} X\). If \(D_*\) is the least possible contact bound, then
\[
     \inf_{\rho:\ \operatorname{Lip}_{\rho}(T)<\infty}
                         \dim_H(X,\rho)=D_*                        \tag{RL2}
\]
when \(h,D_*<\infty\). Thus this infimum is an integer and equals \(d\) for every light map of a finite-dimensional compact space with finite entropy. In the zero-entropy case it is attained. This does not imply attainment of HausLip at zero entropy.

The construction uses no inverse of \(T\) on the ambient space. On the closed set of short periodic orbits the map is invertible. Move the inner comparisons far into the future **on that set**, so the observation at their delayed time can use a long preceding window from the original forward orbit. Continuous weights can then avoid the threshold singularities and remain nearly constant for the whole tested array. Only colors whose thresholds are approached cost any parameters.

## 1. Scope of the independent review

The proof of (L2) from a finite-dimensional Lipschitz metric is valid. On a compact patch the finitely many time images of a repeated index are separated. A Lipschitz map into one more real coordinate than the integer part of the Hausdorff dimension has Lebesgue-null image there. Independent small shifts on the separated images and Tietze extension suffice for open density. Countably many compact separation tests and finite rational lists suffice. Conversely, the partition-of-unity argument at time zero gives \(d\le D\).

The filter (L4) resolves an important counting issue. Even if thin threshold bands have been chosen only after the horizon, the sliding maximum has subexponential name cost at the chosen error budget, since a union of equal-length integer intervals leaves at most one complementary interval in any block of that length. The first-bit ambiguity estimate (L5) refers to a **fixed** tolerance \(\zeta\) and only to positions where the maximum can contribute. A repeated exact contact at level \(-c\) in a block of length \(m\) would have period dividing \(m!\), so it cannot contribute. Counts over a finite open-cover join can therefore precede the choice of any final thin ramp widths.

In the original smoothing argument the cyclic action on the periodic set is legitimate even for noninvertible maps. Its cube triangulation by coordinate order has pointwise simplex stabilizers, and the finite-group quotient dimension bound follows by the exact-stabilizer strata and the countable closed sum theorem. The gate selects only one suffix requiring inner approximation. Rounding substituted inner entries at the endpoints preserves all originally forced binary values. The extra gate test is chosen from a residual section of the product conditions after the inner neighborhood is known. I found no need for a uniform convergence rate or any assumption on the size of periodic-point boundaries. The following alternative removes the equivariant triangulation and the extra parameter cost.

## 2. A replacement for the smoothing step of Theorem L

Use the finite list of \(q\) functions \(g_i\) and two levels \(\theta=-c,0\) from (L4), with a rational \(c>0\). Choose the tuple generically so that a residual set of further tuples \(z_1,\ldots,z_q\) are jointly good with it and in turn allow a residual set of final scalar tests \(u\). Here “good” means (L2) for rational levels, counting distinct point-index pairs. This order of choices is available by applying the residual-section argument of [light.md, §1](light.md) twice.

In the coarse proof use
\[
                        R=(D+2)^3
\]
as the upper bound on the number of named values of either bit array. Choose \(m,P=m!,L,J=(L-1)P,\zeta\) and the fixed open cover as in that proof. Fix a tolerance \(0<\tau<\min(\zeta/4,c/4)\). The only required agreement for each bit about \(\theta\) is with the sign \(1_{\{g_i>\theta\}}\) when \(|g_i-\theta|\ge\tau\).

Now take any sufficiently large observation horizon \(N\), let \(K=N+J\), \(\epsilon=e^{-bN}\) and choose an integer \(M>4K/\epsilon\). Let
\[
              Y=\bigcup_{1\le p\le 2K}\operatorname{Fix}(T^p).
\]
The restriction \(T|_Y\) is a homeomorphism with inverse a positive power, since \(T^{(2K)!}\) acts as the identity there. For each \(i\), extend the continuous function
\[
                     y\longmapsto g_i((T|_Y)^{-M}y)
\]
from \(Y\) to \(X\), then perturb the extensions by less than \(\tau/8\) to obtain a jointly good tuple \(z_i\) with the required further section property. If \(Y\) is empty start with arbitrary extensions. There is an open neighborhood \(V\) of \(Y\) on which
\[
                   |z_i(T^M x)-g_i(x)|<\tau/4
                              \quad(1\le i\le q).                 \tag{RL3}
\]
No bound on the size of \(V\) is needed. Take the good scalar \(u\) with \(u>1\) on \(Y\) and \(u<-1\) off \(V\). Finally choose \(D+1\) ordered rational shifts
\[
             -\tau/4<r_1<\cdots<r_{D+1}<\tau/4.
\]
Use the same shifts at both levels and for every coordinate. Their indices will be called colors.

### 2.1. A single bound for all exceptional entries

There is a width \(0<\delta<\min(1/2,\tau/4)\) such that, for every \(x\), the following three counts **sum to at most \(D\)**:

1. The number of colors \(l\) having some witness
   \[
        |z_i(T^j x)-(\theta+r_l)|\le\delta
          \quad(0\le j<3M+K,\ 1\le i\le q,\ \theta=-c,0).
   \]
2. The number of triples \((t,i,\theta)\) with \(0\le t<K\),
   \[
          |g_i(T^t x)-\theta|\le\delta,\qquad u(T^t x)\le1/2.
   \]
3. The number of times \(0\le t<K\) with \(|u(T^t x)|\le\delta\).

If not, along shrinking widths choose \(D+1\) counted items with fixed witness indices and times by finiteness, and pass to a convergent subsequence of starting points. At the limit the first group gives distinct point-index pairs. Two different colors cannot prescribe the same level of the same \(z_i\), since the two clusters around \(-c\) and zero are disjoint. In the second and third groups a repeated state at different times would be periodic of period at most \(K\), hence in \(Y\), where \(u>1\). At one time two different levels of one coordinate cannot both be hit. Finally the \(z_i,g_i,u\) are separate indices, even when their values are evaluated at a common point. This would give \(D+1\) distinct contacts in (L2). This proves the joint bound. All horizons are already fixed when shrinking \(\delta\).

### 2.2. Delayed comparisons

Choose a continuous bump \(\chi:\mathbb R\to[0,1]\) with \(\chi(0)=1\) and \(\chi=0\) outside \((-\delta,\delta)\). Define
\[
 \begin{aligned}
 s_l(x)&=1-\max_{\substack{i,\ \theta=-c,0\\0\le j<2M}}
                    \chi(z_i(T^j x)-\theta-r_l),\\
 v_l(x)&=s_l(x)\big/\sum_{\nu=1}^{D+1}s_\nu(x),\\
 w_l(x)&=\frac1M\sum_{p=0}^{M-1}v_l(T^p x).
 \end{aligned}                                                     \tag{RL4}
\]
At least one color has \(s_l=1\), by the first count. Thus \(v,w\) are continuous probability vectors. As moving averages,
\[
                    \|w(T^t x)-w(x)\|_1\le 2t/M
                    \qquad(0\le t<K).                             \tag{RL5}
\]
Form the inner bits
\[
           I_{i,\theta}(x)=
                  \sum_l w_l(x)\,1_{\{z_i(T^M x)>\theta+r_l\}}.    \tag{RL6}
\]
These functions are continuous. At a potential discontinuity of the \(l\)-th indicator, the time \(M\) belongs to every window \([p,p+2M)\) with \(0\le p<M\), so \(s_l(T^p x)=0\) in every summand of that color. Therefore \(w_l(x)=0\) there, and multiplication by this continuous nonnegative weight removes the jump. By (RL3), on \(V\) the inner bits agree with the required binary signs outside the prescribed \(\tau\)-tolerances.

Let \(G\) be a continuous zero-level ramp of \(u\) with width \(\delta\), equal to zero on \(u\le-\delta\) and one on \(u\ge\delta\). Let \(O_{i,\theta}\) be the analogous ramp of \(g_i-\theta\). Use as final inputs to (L4)
\[
                    G I_{i,\theta}+(1-G)O_{i,\theta}.              \tag{RL7}
\]
This gate is pointwise. There is no need to compute a running minimum. If the inner bit matters, then \(x\in V\). If the outer bit matters, then \(u(x)\le1/2\). This proves the required agreement everywhere.

### 2.3. Counting parameters without recording the long windows

For a fixed array starting at \(x\), freeze all the vectors \(w(T^t x)\), \(0\le t<K\), at \(w(x)\). This affects every entry by less than \(\epsilon\) by (RL5), and preserves all the forced binary answers exactly. Minima, maxima and the final averages in the filter cannot increase that error.

Suppose the first count in §2.1 is \(k\). Its set of colors is a choice from a fixed set of size \(D+1\). Every other color has \(s_l(T^p x)=1\) for every \(0\le p<M\). Their entries in \(w(x)\) are therefore all the same. It suffices to record the \(k\) weights on the indicated colors. Every remaining entry is
\[
                     \frac{1-\sum_{l\ {\rm indicated}}w_l(x)}
                                   {D+1-k}.                        \tag{RL8}
\]
The denominator is at least one. The count extends to \(3M+K\) because the inner maximum at an averaging offset \(p<M\) can inspect the time \(p+2M-1\), and the delayed bit itself may start at any \(t<K\). There is no cost for naming which time witnessed a color. The only inner values needed after freezing are the \(D+2\) prefix sums of this single weight vector, because the shifts are ordered. They are uniformly Lipschitz functions of these \(k\) parameters.

The remaining two counts in §2.1 pay for every fractional outer entry that matters and every fractional gate entry, one real number each. Thus we have used at most \(D\) real numbers in total. The lists of possible gate and outer values each have at most \(D+2\) entries including the endpoints. After blending, the frozen array uses at most \(R=(D+2)^3\) named values, each uniformly Lipschitz in the parameters. The names include zero and one. The weak order of the names has only a bounded number of possibilities.

The threshold at \(-c\) is the first bit in (L4), and the one at zero is the second bit. The latter enters only through the sliding maxima. Once their names and order are fixed, every position where the first bit is ambiguous and the maximum is positive satisfies (L5), with the same previously chosen \(\zeta\), because the sign agreements hold even after freezing. Consequently the counts of §2 of [light.md](light.md) apply with this \(R\). No raw list of gate values, indicator outcomes or time witnesses is recorded. The number of templates is at most \(e^{(h+\eta)N}\) for all sufficiently large \(N\), absorbing the constant cost of the color sets and the weak orders. The covering bound is
\[
                    e^{(h+\eta)N}(C/r)^D,\qquad r\ge e^{-bN},       \tag{RL9}
\]
at diameter \(Cr\), with \(C\) independent of \(N\). The enormous future window affects only the definition of the continuous functions. It never enters the number of names or the Lipschitz bound of a template in its real parameters.

## 3. Consequences and checks on quantifiers

Apply the same infinite metric construction as [light.md, §4](light.md), using (RL9). At stage \(s\) the desired tolerance on the input functions is determined by the already fixed earlier stages. The grid and its \(g_i\) are chosen first, then \(m,P,L,J,\zeta\) and the coarse cover. Only then take \(N\), followed by \(K,M,Y\), the \(z_i\) and \(u\), and finally the common width. The averaging error depends on \(K/M\), never on the size of the width. In particular there is no estimate of a rate of recurrence or of a continuity modulus at a horizon growing with \(1/\delta\).

The uniform Lipschitz template constant can be taken to depend only on \(D\), since every prefix sum of (RL8) has that property and each blend uses one gate and two values. If one allows extra stage-dependent constants, select the horizon so that their logarithms are \(o(N)\). The subsequent function changes have a summable common bound of order \(e^{-sN_s}\) at the chosen stage. Thus for fixed \(a>0\) the horizon subsequence with \(s>a\) gives (RL1). No assertion about intermediate upper box scales is involved.

If one assumes only the zero-level version of (L2), first use separate coordinates for \(g_i\) and \(g_i+c\) as in the original proof. In the delayed construction use a distinct auxiliary coordinate for every triple \((i,\theta,l)\), approximating the corresponding delayed inverse test minus its prescribed shift. Use a common Tietze extension for the inverse test of each comparison before subtracting the different shifts. Perturb these finitely many coordinates jointly by less than one quarter of the minimum spacing of the shifts whenever \(D>0\), and by less than \(\tau/8\). The order in each group is then preserved on the whole space. Test each auxiliary coordinate at zero in (RL4) and (RL6). The same residual-section argument applies since the number of added coordinates is fixed once the original list and \(D\) are fixed. The compactness count is even simpler, as different colors use different indices. This proves (RL1) for the least zero-level bound \(D_*\).

For any compatible Lipschitz metric of finite Hausdorff dimension \(s\), necessity in [Theorem H](light.md) gives \(D_*\le\lfloor s\rfloor\). Conversely let \(a\to\infty\) in (RL1). This proves (RL2). Letting \(a\downarrow0\) instead proves the HausLip identity. The two directions vary the compatible metric, keeping the map and time step fixed. For \(h>0\) the first limiting argument alone makes no claim about attainment of the minimum Hausdorff dimension.

When \(T\) is light, [T2](topological.md) gives \(D_*\le d\), and the time-zero dimension argument gives the reverse inequality. The same reasoning applies whenever the exceptional non-light values satisfy (T2) of that note. The improvement removes the periodic-boundary condition altogether in those cases.
