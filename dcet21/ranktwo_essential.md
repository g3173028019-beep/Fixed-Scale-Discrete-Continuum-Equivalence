# RE. Exponential distance from fractional powers and essential polynomial tests

## 1. Statements

Work with the same two cases as in [RH](ranktwo_hidden.md). Thus we assume only a cubic volume upper estimate at one fixed center \(o\), the full rank-two list at positive mixed gaps, the complete cutoffs, bounded representatives and the necessary words through five. Let \(P_i\) be the listed reversible steps and \(g\) the representative of \(f_1\otimes f_2\) in the 17-mode product case or of the cyclic first probe in the TX case. Write \(\mathcal H\) for the orthogonal complement of the reached pair isometry. On it we use essential norm, the distance to compact operators. The spaces and steps do not have to be jointly diagonalizable.

**Theorem RE.** There is a finite \(L>0\) and an unbounded sequence of integers \(r\) along which
\[
     \|\mathbf1_{\{d(o,\cdot)>r\}}g\|_2\ge e^{-Lr}.            \tag{RE1}
\]
For the product this holds for every sufficiently large integer \(r\) if \(\log q'=O(q^2)\) in the notation of [RK](ranktwo.md). There are three consequences.

1. Let \(\lambda>0\) be the smooth energy of the chosen probe and \(x_i=e^{-t_i\lambda}\). For every noncommutative polynomial \(p\) of degree at most \(k\) in the steps, and each listed \(i\),
\[
        \|p(P)|_{\mathcal H}\|_{\rm ess}
           \ \ge\ x_i\, e^{-L(k+1)} |p(x)| .                    \tag{RE2}
\]
The same estimate holds at the stationary point \(x=(1,\ldots,1)\). In particular any hidden polynomial identity modulo compacts must hold at both points. For commuting hidden steps this is a quantitative polynomial comparison with their joint essential spectrum.
2. Fix one listed step \(P\) and put \(A=P^2\). There exists a finite integer \(K\) such that for every real \(\xi>0\) which is irrational or rational with reduced denominator at least \(K\), there is \(C_\xi<\infty\) with
\[
   \inf_{\operatorname{prop} B\le J}
           \|B-A^\xi\|_{\rm ess}\ge e^{-C_\xi(1+J)}
                     \qquad(J\ge1).                            \tag{RE3}
\]
Here \(B\) is any bounded operator on the whole atomic Hilbert space with the indicated propagation on the support graph. It need not be stochastic, symmetric, commuting, contractive, or preserve either reducing subspace. The constants \(K\) can be taken uniform when \(\xi\) is restricted to a bounded positive range. The sign of \(P\) is unrestricted.
3. For each independent pair of listed times, there is a fixed \(c>0\) such that
\[
        \inf_{\xi>0}\|(P_2^2-(P_1^2)^\xi)|_{\mathcal H}\|_{\rm ess}
                                 \ge c .                       \tag{RE4}
\]
This strengthens [ED](../equivalence_20261227b/end_defect.md) from the prescribed power \(t_2/t_1\) to **all** real positive powers. For the commuting hidden spectral support it excludes containment in any single power relation modulo compacts, even when the exponent is allowed to vary and the quality of approximation is measured only in essential norm.

## 2. A non-superexponential eigenprobe tail

For the 17-mode product use the inner matrix of [RK](ranktwo.md) at \(h=2,\ D=q^2\), giving \(K_2(D)=D\) on unbounded scales. Under the stated arithmetic condition we may use all large \(D\), with \(K_2(D)\asymp D\). Apply the test to the actual square \(z=(f_1\otimes f_2)^2\). Its projection to the positive-in-both-factors even-even sector is the tested \(z_0\). Before restriction to that sector the span has dimension \(\gtrsim D\) and the coefficient one-norm of every unit input is \(\le e^{C D}\), by the matrix estimate there. All times have size comparable to \(\sqrt D\), including their path lengths up to constants.

Kill the lines on the two constant strips through energy \(C_1\sqrt D\), at cost \(O_{C_1}(\sqrt D)=o(D)\). This is possible because each strip is a surface spectrum. By choosing \(C_1\) sufficiently large, all remaining unit inputs lie within \(e^{-2D}\) of their orthogonal projections to the positive-in-both-factors even-even sector through that energy. This follows directly by applying the lowest selected time to frequencies above the cut and then using the coefficient one-norm bound.

Take \(d=\lfloor a D\rfloor\) for a small fixed \(a>0\). If \(\|\mathbf1_{\{d(o,\cdot)>\lfloor d/2\rfloor\}}g\|_2<e^{-(C+3)D}\), every physical lifted input has norm \(O(e^{-3D})\) outside the \(d\)-ball. Indeed each is a combination of the actual propagated squares \(P_s g^2\) with the coefficient bound above. The squared probe has the stated outer tail up to \(\|g\|_\infty\), the path lengths are \(o(d)\), and the steps are contractions. Thus after multiplication by the bounded representative of the new even letter, truncation and compression, all the smooth products on the projected input subspace are approximated in norm to \(O(e^{-2D})\) by vectors in the row span of the \(d\)-ball. The U411 test as in RK2 then gives \(|B_{2d}(o)|\gtrsim D\binom{d+2}{2}\). The unit-input dimension prefactor is independent of \(a\). This contradicts the cubic bound for a sufficiently small fixed \(a\).

In the TX case use instead the \(cD\) stable inputs through actual times of order \(\sqrt D\) in [ED, Section 3](../equivalence_20261227b/end_defect.md), with \(D\) denoting their logarithmic inverse cost scale. Their smooth test uses the mean-zero restriction and [MA3](../equivalence_20261227b/lead_mixed.md), exactly as in ED. The same exterior argument with the tail of \(g\) in place of the tail of the constant gives the contradiction. This proves RE1 after adjusting constants and radii. In the product case under the stronger arithmetic condition, monotonicity fills every sufficiently large integer radius. A corresponding estimate for the constant follows from boundedness of \(g\).

## 3. Essential norm against a measured eigenvalue

Let \(B\) have propagation at most \(j\) and \(Bu=b u\) for a unit vector with the tail property RE1. Then
\[
                   \|B\|_{\rm ess}\ge e^{-Lj}|b| .             \tag{RE5}
\]
Indeed set \(u_r=\|\mathbf1_{\{d(o,\cdot)>r\}}u\|_2\), with \(r\) a nonnegative integer. Since balls are finite,
\(\lim_{r\to\infty}\|\mathbf1_{\{d(o,\cdot)>r\}}B\|=\|B\|_{\rm ess}\)
by finite-rank approximation of compact operators. Consequently
\[
       |b| u_r\le
          \|\mathbf1_{\{d(o,\cdot)>r\}}B\|\, u_{r-j}.
\]
For \(j>0\), a strict failure of RE5 implies a uniform ratio \(<e^{-Lj}\) for all sufficiently large \(r\), contrary to RE1 by iteration. For \(j=0\) simply cancel the nonzero tail.

Apply this to \(P_i p(P)\) with \(u=g\) or the unit. The measured restriction of this product is compact since its initial left step acts there by smooth heat. Thus its essential norm equals that of its hidden restriction, bounded above by the left side of RE2. This proves RE2.


## 4. Fractional powers at fixed propagation

We use only the tail lower bound of the constant at unbounded radii, the gap of the lazy kernel \(Q=(I+P)/2\), and propagation of \(P\) at most one. Denote \(\|Q|_{1^\perp}\|\le\rho<1\). Fix \(a>L+1\) and \(0<\delta<1/2\) so small that \(a\delta<-\log\rho/2\), allowing any positive upper bound \(\rho<1\). Put \(h=\lfloor\delta m\rfloor\) for a large integer \(m\) to be chosen. Use nodes
\[
       \mathcal A=\{j+\xi k:\ \lfloor h/32\rfloor\le j\le
                           \lfloor h/16\rfloor,\quad 0\le k<K\}
\]
for a large **constant** \(K\). If the denominator of \(\xi\) is at least \(K\), or \(\xi\) is irrational, the nodes are distinct. Choose \(m\) a sufficiently large fixed multiple of \(1+J\), increasing the multiple as a function of \(\xi,K,\delta,a\). Then
\[
       \max\mathcal A<h/4,\qquad
       2\lfloor h/16\rfloor+J K<h-1,\qquad
       \sigma:=\exp\left(-4m^{-1}\sum_{v\in\mathcal A}v\right)
                                \le e^{-c\delta^2 K m}.
\]
Here \(c>0\) is absolute. Choose \(K\) first so \(c\delta^2 K>2a+1\). This choice is independent of \(J\) and \(\xi\). With sufficiently large \(m\) we have
\[
                2\rho^m e^{ah}+4\sigma e^{am}<1.               \tag{RE6}
\]

For fixed \(\xi,K\) the cardinal interpolation cost
\[
           H=\sum_{v\in\mathcal A}\ \prod_{w\ne v}
                              \frac{v+w}{|v-w|}
                             \le e^{C_{\xi,K}m}
\]
has a linear logarithmic bound. For a fixed \(v\), within each of the \(K\) translated integer lists the nearest distinct denominator is bounded below by a fixed positive number, using \(\min_{1\le l<K}\operatorname{dist}(l\xi,\mathbb Z)>0\). The \(j\)-th further one is at least \(j/2\). Each numerator is \(O(m)\), so the factorial bound gives the assertion independently of \(J\).

Let \(B\) have propagation \(\le J\), and put \(C=B-A^\xi\). Suppose \(\|C\|_{\rm ess}<\eta\), where
\[
                \eta=\frac{\sigma}{2^{K+3}(H+1)}.
\]
For this fixed \(J,m\), sufficiently far out the norm of \(C\) on vectors supported outside the \((R-4m)\)-ball is at most \(\eta\). The norm of \(B\) there is at most two. Let \(J_R\) project to \(R-m<d(o,x)\le R-h\). For \(\Re z>0\), \(F(z)=\mathbf1_{\{d>R-1\}} A^z J_R\) is a holomorphic contraction. On the chosen nodes the corresponding block of \(B^k A^j\) vanishes by propagation. Replacing \(B\)'s by \(A^\xi\) from the left costs at most \(2^K\eta\), since every untouched suffix has propagation \(<h-1\) and norm at most \(2^k\) on this support. Therefore \(\|F(v)\|\le2^K\eta\) at all nodes \(v\).

For \(h<l\le m\), put \(s=\lfloor l/2\rfloor>\max\mathcal A\). The Blaschke product of the nodes has absolute value at most \(\prod_v e^{-2v/s}\le\sigma\) at \(s\). Interpolate \(F\) on the nodes using the explicit cardinal functions \(\prod_{w\ne v}((z-w)/(z+w))\,/\,\prod_{w\ne v}((v-w)/(v+w))\). The interpolant has norm at most \(2^K H\eta\) on the half-plane. For the difference divide out the zeros, or apply the Schwarz lemma successively to scalar matrix elements. This gives \(\|F(s)\|\le\sigma+2^{K+1}H\eta\le2\sigma\). The possible final odd power of \(P\) costs at most one more unit of propagation, included in the cut. For \(l\le h\) the exterior block is zero directly. Hence
\[
              \|\mathbf1_{\{d>R\}} Q^m J_R\|\le2\sigma .
\]
In \(Q^m1=1\) split the input at radii \(R-m,R-h\). The innermost part cannot cross. The middle part has the just-proved bound. For the outer part split off its mean \(u_{R-h}^2\), now using \(u_r\) for the constant vector's exterior norm. As in ED, for all large \(R\) this gives
\[
             u_R\le2\rho^m u_{R-h}+4\sigma u_{R-m}.
\]
By RE6, induction gives \(u_R\le C_m e^{-aR}\), contrary to its unbounded radii of size \(\ge e^{-LR}\), enlarging \(L\) by a fixed small amount in advance if necessary. Thus \(\|C\|_{\rm ess}\ge\eta\). The node count and sum are \(O_{\xi,K}(m)\) and \(O_{\xi,K}(m^2)\) respectively. The preceding estimate for \(H\) now gives \(\eta\ge e^{-C_\xi(1+J)}\), proving RE3.

## 5. Every exponent and more general relations

If \(\xi\) is irrational take \(B=P_2^2\) and \(A=P_1^2\) in RE3. The difference has compact measured restriction, so its essential norm is determined on \(\mathcal H\). If \(\xi=b/a\) is rational and positive, a vanishing essential difference on \(\mathcal H\) would imply a vanishing essential norm of \(P_2^{2a}-P_1^{2b}\) there, by telescoping. This contradicts RE2 because the two times are independent and \(e^{-2a t_2\lambda}\ne e^{-2b t_1\lambda}\).

The positive-exponent map \(\xi\mapsto A^\xi\) is norm continuous on every compact subinterval by uniform continuity of the scalar functions. Thus any sequence of exponents driving the distance to zero must approach zero or infinity along a subsequence. For \(\xi\to0\), on the hidden restriction one would have
\[
                 \|P_2^2 A-A\|_{\rm ess}=0
\]
because \(x^{1+\xi}-x\to0\) uniformly on \([0,1]\). For \(\xi\to\infty\) one would have \(\|P_2^2(I-A)\|_{\rm ess}=0\), since \(x^\xi(1-x)\to0\) uniformly. Both contradict RE2 at the measured point with strictly positive coordinates below one. This proves RE4. \(\square\)

More generally, RE2 prevents a sequence of polynomials \(p_k\) of total degree at most \(k\), normalized to \(p_k(x)=1\), from having hidden essential norm \(o(e^{-L k})\). If the hidden operators commute this forbids joint essential support on the zero set of any entire function nonzero at the measured point. Indeed its Taylor truncations have superexponential errors on the joint compact cube. This last argument alone does not exclude the irrational power curve passing through the measured point. RE3 uses locality at the stationary point to supply the missing obstruction.
