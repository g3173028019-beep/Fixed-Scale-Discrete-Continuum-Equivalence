# Dropping the scale inflation in logarithmic placement

Let \(\ell_1(r)=\log(2+r)\), \(\ell_{i+1}=\log(2+\ell_i)\). Work in the maximum norm, with uniform ball volumes in the graph metric. The exponent \(n\) is any positive integer.

**Theorem PW.** The placement and anchored placement conclusions of [PA](../dcet2/placement_anchored.md) hold for either of the profiles
\[
 \Psi(r)=\frac{r^n}{\ell_1(r)^{n+1}\ell_2(r)^B},
           \quad B>n+1,\qquad
 \Psi(r)=\frac{r^n}{\ell_1(r)^{n+1}\ell_2(r)^{n+1}\ell_3(r)^C},
           \quad C>2n+1 .
                                                               \tag{PW1}
\]
In particular, a connected graph of uniform growth \(O(\Psi(r))\) admits an injective Lipschitz map to \(\mathbb Z^n\). All these upper bounds permit arbitrary fixed positive microscopic separation. They also replace (S1) in [the spectral theorem S](../dcet2/lead_spectral.md) and the corresponding sufficient bound for projected-product counts in [AM](../dcet2/audit_multiplicity.md), with all their other assumptions retained.

In the anchored claim take a locally finite graph with a 1-Lipschitz integer height \(m\ge1\) and Lipschitz seed \(f:C\to\mathbb R^n\). Assume for fixed \(A\ge 2\) that
\[
\begin{split}
 |B(x,H)|&\le A\Psi(H) && (m(x)\ge AH,\ H\ge1),\\
 \#\{x:R\le m(x)\le2R,\ f(x)\in z+[0,R]^n\}&\le A\Psi(R)
                                  && (R\ge1,\ z\in\mathbb R^n).
\end{split}
\]
For each \(\zeta>0\) obtain \(F=f+g\) with bounded occupancy per unit cube, \(\operatorname{Lip}(g)\le\zeta\), \(\|g(x)\|_\infty\le\zeta m(x)\) and \(g(x)=o(m(x)/\ell_1(m(x)))\) uniformly at large heights. Rounding or restricting the shifts to vertices of sufficiently large height supplies the integer version with displacement bound \(m(x)/2\), as in PA. No integer injectivity is asserted for the anchored version.

The proof uses the smooth density and floating-variable estimates of [AP](../dcet2/audit_placement.md), [RP](../dcet2/recognition_placement.md) and the collars of [RA](../dcet2/recognition_adaptive.md). The problem in the previous approach is that a single deterministic net at one radius might require exponentially many disjoint color classes. We use a sequence of random partitions with disjoint positive margins inside each partition. The mass that still needs a choice after the first few partitions decays exponentially. The number of effective batches thus grows at most linearly in a logarithmic volume deficit. This allows an arbitrarily small positive power in the deficit recursion.

## 1. Scales

It suffices to prove the second case of (PW1). For each sufficiently large integer \(s\) put \(R=2^s,\ r=R/2,\ L=\log s,\ Q=\log L\). Fix \(0<\theta<1\) and \(\eta>0\) so small that
\[
 p=\frac{\log 8}{\log(1/\theta)},\qquad
 q=C-n(2+\eta+p)>1+2\eta.
\]
Use
\[
 H=R s L Q^{2+\eta},\quad
 J=\left\lceil\frac{\log\log(3L)}{\log(1/\theta)}\right\rceil,\quad
 a_i=8^iH,\quad M_s=K H Q^p,\quad
 \delta_s=\frac{1}{s L Q^{1+\eta}}.
\]
Here \(K\) is fixed sufficiently large to have \(20a_{J+1}\le M_s/(4A)\). The ratios \(M_s/M_{s-1}\) are at least two and bounded above. In the anchored proof use an arbitrary finite subset \(Y\) with the ambient distances and at this step the buffered set \(Y_s=\{x\in Y:m(x)\ge M_s/4\}\). For ordinary placement take \(Y_s=Y\) and omit the height cutoffs. In either case write \(V_x\) for ball volume in \(Y_s\). Uniformly at these levels,
\[
       V_x(20a_{J+1})\le V_*:=C_0\frac{R^n}{s L Q^q},
       \qquad \Psi(M_{s-1})\le V_* .                             \tag{PW2}
\]
Indeed \(a_{J+1}\asymp H Q^p\) and \(\ell_1(M_s)\asymp s\), \(\ell_2(M_s)\asymp L\), \(\ell_3(M_s)\asymp Q\).

Call \(x\) dense if \(V_x(H)\ge V_*/s^3\). For \(0\le i\le J+1\) write \(m_i(x)=\log(V_*/V_x(a_i))\). At every dense point at least one \(0\le i\le J\) satisfies \(m_i\le 3\) or \(m_{i+1}\ge m_i^\theta\). Otherwise \(m_J\le(3L)^{\theta^J}\le e\). Choose the first such index \(i\), then the integer \(l=\lfloor m_i\rfloor\). Thus
\[
  V_x(a_i)\ge V_* e^{-l-1},\qquad
  V_x(8a_i)\le C_1 V_* \exp(-l^\theta),\quad 0\le l\le3L .       \tag{PW3}
\]
The second inequality for \(m_i\le3\) follows by increasing \(C_1\).

As in RA put
\[
 \Lambda(x)=\min\{1+3L,\ 1+\log(V_x(20a_{J+1})/V_x(H/32))\}.
\]
Use dyadic thresholds \(j=1,2,4,\ldots\) through the first at least \(1+3L\), and let \(E_j=\{x:\Lambda(x)\le j\}\). At each \(j\) and each assigned class \((i,l)\), take a maximal strictly \(2a_i\)-separated net \(Z\) of dense members of this class in \(E_j\). For now fix such a nonempty net and write \(a=a_i\).

Within distance \(6a\) of any of its centers, the number of centers is at most \(e^{l+1}\), by disjoint \(a\)-balls and (PW2)–(PW3). It is also at most \(e^j\) at nonfinal thresholds, by the defining ratio at the center, since that center's \(a\)-ball alone need not have the typical size of those of its neighbors, but **every** one of the neighboring \(a\)-balls contains at least \(e^{-j}\) times the size of their union. The latter follows at its own center using the radius \(20a_{J+1}\). These estimates apply to the set of centers covering any one \(x\) at radius \(2.2a\), since any two such centers have distance at most \(4.4a\). Write \(b=1+\min(j,l+1)\). All these counts are \(\le e^{2b}\), also at the final threshold by the first estimate.


## 2. Disjoint batches with shrinking masses

For the fixed net take \(h_0=\lceil C_2 L\rceil\) independent partitions, where \(C_2\) will be chosen large. In each partition give the centers independent exponentials of rate \(256 b\), conditioned to lie in \([0,1/16]\), with values \(T_z\). At \(x\) form the scores \(s_z=T_z-d(x,z)/a\), ignoring centers at infinite distance. The margin at a center is
\[
             t_z(x)=\big[s_z(x)-\max(-2.3,\max_{u\ne z}s_u(x))\big]_+ .
\]
An empty maximum is \(-\infty\). Put \(\theta_{z,h}=\min(1,256 b\,t_z)\) for partition \(h\), assigning zero at infinite distance. In each partition at most one center has positive weight at a given vertex. These functions are \(512 b/a\)-Lipschitz and supported in \(B(z,2.4a)\). Write \(\theta_h=\max_z\theta_{z,h}\).

For \(d(x,Z)\le2.15a\) the probability \(\theta_h(x)=1\) is at least a constant \(c>0\). Indeed the closest center has score at least \(-2.15\). Restrict to centers within \(2.4a\), whose number is \(\le e^{2b}\), by the same disjoint-ball argument as before. Other centers have scores below \(-2.3\) under the truncation. For unconditioned exponentials restricted to this finite list the probability the winner has margin at least \(1/(256b)\) is at least \(e^{-1}\). To see this, for each possible winner condition on the other scores and use the exponential upper tail. Increasing the required score by this margin costs a factor at most \(e\), even if the original required exponential value was negative. Sum over the disjoint winners. The probability of a truncation violation on this list is at most \(e^{2b}e^{-16b}\), proving the claim for the conditional law.

For center \(z\), let \(U_{z,h}\) count the vertices \(x\in B(z,2.4a)\) with \(d(x,Z)\le2.15a\) and \(\theta_i(x)<1\) for every \(1\le i\le h\). The bound (PW3) and independence between partitions give
\[
                 \mathbb E U_{z,h}\le B_l e^{-c h},
         \qquad B_l=C_1 V_*\exp(-l^\theta).
\]
Thus the probability that \(U_{z,h}> B_l e^{-c h/2}\) for any \(C_3b\le h\le h_0\) is at most \(C_4 e^{-cC_3b/2}\). The event at \(z\) depends only on the center scores within distance \(4.8a\) of \(z\). Its dependency degree is at most \(e^{2b}\), since all neighbors lie within \(9.6a\) and the same net bound follows using (PW2) and \(20a_{J+1}\) at every center. Choose \(C_3\) sufficiently large and use the symmetric local lemma as in [RP §3.4](../dcet2/recognition_placement.md). We may fix all partitions with
\[
                U_{z,h}\le B_l e^{-c h/2}\quad(h\ge C_3 b) .     \tag{PW4}
\]
Choose \(C_2\) so large that \(h_0\ge C_3 b\) for every class and \(e^{-c h_0/2}\le s^{-12}\). These choices are independent of the finite subset.

Let \(\chi_Z(x)\) be one for distance at most \(2.1a\) from the net, zero from \(2.15a\) on, affine in between. Retain the following weights from the fixed partitions:
\[
 \phi_{z,h}(x)=\min\left\{\chi_Z(x),\theta_{z,h}(x),
                               1-\max_{1\le i<h}\theta_i(x)\right\},
                                                               \tag{PW5}
\]
where the last maximum starts at zero. A successful margin at a vertex within \(2.1a\) of the net guarantees some retained weight there at least \(1/2\). Take the first \(\theta_h(x)\ge1/2\), which must exist. Every earlier maximum is at most \(1/2\). Also all later weights after any \(\theta_h(x)=1\) vanish. The retained weights have Lipschitz bounds \(C b/a\). They remain disjoint within each partition. By (PW4)–(PW5), the sum over partitions of the largest number of vertices affected by a single center in that partition is
\[
               \sum_{h=1}^{h_0}\max_z|\{\phi_{z,h}>0\}|
                          \le C_5 b B_l .                         \tag{PW6}
\]
This sum is the quantity needed for the rounding estimate. A fixed set of all assignments from Section 2 is chosen for each \((j,i,l)\). The independent seeds used in rounding are introduced only after these choices.

## 3. Uniform displacements

At each threshold \(j\) let \(U_{*,j}\) be an independent [RP1](../dcet2/recognition_placement.md) field of radius \(H/16\). Give each center of every partition a fresh independent rate-one exponential \(T'_{z,h}\) truncated at \(A_0=10 Q\), with all indices including the class implicit. Define
\[
 W_j(x)=\max\left\{U_{*,j}(x)-5A_0/2,\quad
           \max_{i,l,z,h}
                \big(T'_{z,h}-4 A_0(1-\phi_{z,h}(x))\big)\right\}.
\]
A zero weight cannot enter the maximum. A weight at least \(1/2\) always dominates the residual for all large \(s\).

A vertex sees at most \(O((J+1)(1+L)h_0)\) positive weights at this threshold, by disjointness within each partition. This is at most \(e^{A_0}-1\) for large \(s\). The derivative estimate of RP1 on products of distribution functions gives a density bound of three, allowing one for the shifted uniform, one for the exponential exceedance terms and one for the truncation offsets. More precisely, the distribution function is continuous and 3-Lipschitz, with a density bounded by three almost everywhere. Evaluating it at the random variable gives a uniform variable at every vertex. From (PW5), the field slope estimate of RP1, the maximum, and the distribution comparison there, the pathwise difference of this transformed variable at \(x,y\) is bounded by
\[
  C\big(jQ+\lambda_{H/16}(x)+\lambda_{H/16}(y)\big)d(x,y)/H.
\]
Here \(\lambda_\tau(x)=1+\log(V_x(16\tau)/V_x(\tau/16))\).

Combine the threshold fields as in RP1. Use collars about \(E_j\) with weight one through distance \(t_j=H(1-1/j)/20\), zero from \(t_{2j}\) on, and affine between, with zero for empty sets. Take successive differences of the collar functions in increasing order starting at zero. These are nonnegative and sum to one. At most two are positive at a vertex since one nonzero collar forces the next to be one. An active threshold there satisfies \(j\le2\Lambda(x)\). The weighted sum of threshold uniforms has density bounded by two by independence, since some weight is at least \(1/2\). Evaluate its own distribution function to get the desired marginal. The sum of the dyadic collar slopes through the larger of the two active thresholds at \(x,y\) is \(O((\Lambda(x)+\Lambda(y))/H)\). Using \(n\) independent copies of the random seeds at fixed partitions yields a uniform vector \(U(x)\) on the unit cube with
\[
 \|R U(x)-R U(y)\|_\infty\le C\frac{R}{H}
   \left[ Q(\Lambda(x)+\Lambda(y))+
          \lambda_{H/16}(x)+\lambda_{H/16}(y)\right]d(x,y).
                                                               \tag{PW7}
\]

The residual random field is confined to a fixed set \(S\) of vertices where some active threshold has no weight at least \(1/2\). We claim
\[
                    |S\cap B(x,H/4)|\le C V_*/s^3               \tag{PW8}
\]
for every \(x\). If \(V_x(H/4)<V_*/s^3\), this is immediate. Otherwise for any \(x'\in B(x,H/4)\), any active threshold at \(x'\) has some \(y\in E_j\) within \(H/20\) of \(x'\). We have \(B(x,H/4)\subset B(y,H)\) by the triangle inequality. Then \(y\) is dense. Consequently, in the corresponding class its net has some center \(z\) within \(2a_i+H/20\) of \(x'\). If this threshold has no weight at least \(1/2\), the vertex \(x'\) is counted by \(U_{z,h_0}\). At most \(e^{l+1}\le e s^3\) possible centers of that net are within \(2.4a_i\) of \(x\), using their disjoint balls and (PW2) again. Summing (PW4) over them, over \(O(L)\) deficit classes, \(J+1\) radii and \(O(1+Q)\) thresholds gives \(O(V_* s^{-8}(J+1)(1+Q)L)\). This proves (PW8) with radius \(H/4\), which suffices since a residual field of RP1 at \(H/16\) has seed dependence radius \(H/8\).


## 4. Rounding and convergence

Use the compactly supported \(C^2\) density \(\Phi\) of [AP §4](../dcet2/audit_placement.md). Its factors are the densities of sums of independent uniforms with coefficients \(1,1/2,1/4,\ldots\). For the current map \(f_s\) take the smooth cap bound \(A_s\ge1\) over the old set \(D_s=\{m\ge M_s\}\cap Y\), or all of \(Y\) in the unanchored version. Thus
\[
             \sup_v R^{-n}\sum_{x\in D_s}
                    \Phi((v-f_s(x))/R)\le A_s.
\]
At the new scale \(r=R/2\) consider the translated tests on the grid of mesh \(r2^{-a}\) with \(a=\lceil\log_2(1/\delta_s)\rceil\). By the convolution identity (AP2), the mean of each new sum over \(D_s\), with \(f_s\) changed to \(f_s+R U\), is at most \(M=A_s r^n\). All partitions, marginal transforms and cutoff weights have already been fixed.

In selecting the center seeds, one can process **all thresholds of a given parity of \(\log_2 j\) together**. Indeed each vertex depends on at most two consecutive thresholds. Within one parity use the separate batches \((i,l,h)\). At each vertex at most one center enters any given batch, so the conditional expected vector of (AP3) interpolation coefficients is a constant plus a sum of contributions each depending on just one seed vector. There are finitely many relevant tests. Each contribution has \(\ell^1\) norm bounded by a constant times the number of sites in its support, by (AP3), and rounding via (RP4) changes each coordinate sum by at most twice this bound plus an arbitrarily small tolerance. The reconstruction factors in (AP3) also have bounded \(\ell^1\) norm.

By (PW4)–(PW6), uniformly over \(j\), at fixed \(l,i\) each batch support is at most \(B_l\) for \(h\le 1+C_3(l+2)\) and at most \(B_l e^{-c(h-1)/2}\) thereafter. The total discrepancy across all batches is therefore at most
\[
       C V_*(J+1)\sum_{l\ge0}(l+2)e^{-l^\theta}
                   =o(\delta_s R^n),                            \tag{PW9}
\]
since \(J=O(\log Q)\) and \(q>1+2\eta\). One unit of aggregate rounding tolerance is harmless.

Only residual fields remain random, with seed dependence radius at most \(H/8\) and sites in \(S\). By (PW8), distance-\(H/4\) conflicts can be colored with \(O(1+V_*/s^3)\) colors. Each color consists of independent contributions. Their sum over all colors has expectation at most \((1+\delta_s)M\). Applying the Hölder and exponential moment bound of RP §3.4 gives probability at most
\[
             \exp\big(-c'\delta_s^2 R^n s^3/V_*\big)
                  \le \exp\big(-c''s^2 Q^{q-2-2\eta}/L\big)
\]
of exceeding \((1+3\delta_s)M\) on a given test. The positive lower bound of the old kernel on a cube implies \(O(A_s R^n)\) candidates in the test, by its compact support. Each candidate can share seeds with at most \(V_*\) other vertices, each relevant to \(O(\delta_s^{-n})\) tests. The log dependency degree is \(O(s)\) for bounded caps. The local lemma therefore avoids all such excesses for large \(s\), uniformly over the old choices. The grid-to-all-translates argument of AP §7 gives the new cap \((1+C_n\delta_s)A_s\) on \(D_s\).

For anchored placement use exactly the taper and admission rule (PA5)–(PA8), with our \(M_s\). A point of height at least \(M_s\) receives the entire displacement, while the weight decreases affinely to zero at \(M_s/2\). The newly admitted points \(D_{s-1}\setminus D_s\) started this step at their seed locations since \(M_{s+1}\ge2M_s\). Their additional density is at most \(C\Psi(M_{s-1})/R^n\), by the annular bound and bounded ratios of successive admission heights. This is summable by (PW2). In the unanchored case start from the zero map at a scale with \(|Y|\le R^n\). In the anchored case start above twice the maximum height. Both initial caps are one. The cap recursion now has summable increments and errors by the choice of \(\delta_s\), giving a uniform bound that permits the preceding local lemma at every step above a fixed bottom level.

The remaining issue is summing the Lipschitz cost. At moving vertices the ratios in (PW7) equal those taken in the fixed set \(Y\), since the height buffer contains the relevant balls. For \(\Lambda\), the intervals of radii \([H/32,20a_{J+1}]\) up to level \(s=t\) have multiplicity \(O(1+\log Q_t)\) where \(Q_t=\log\log t\). For \(\lambda_{H/16}\) the multiplicity is bounded. At the largest moving level through \(t\), the logarithm of ball volume is \(O(t)\) by (PW2). Telescoping the local log increments gives
\[
   \sum_{\substack{s\le t\\ x\text{ moves}}}
              (\Lambda(x)+\lambda_{H/16}(x))\le C t(1+\log Q_t).
\]
Consequently the sum of the coefficients in (PW7) at either endpoint is bounded by a constant times
\[
       \sum_{h\ge h_0'}\frac{1+\log\log h}
                                     {h(\log h)^{1+\eta}},
\]
by grouping \(2^h\le s<2^{h+1}\). This converges with arbitrarily small tail. The taper costs an additional \(2R/M_s\) per level, also summable, and is the only estimate needed when one endpoint does not move. Formula (PA8) bounds the displacement by \(O(m/(\ell_1(m)\ell_2(m)\ell_3(m)^{2+\eta+p}))\) at large heights. Low-height vertices never moved and have bounded unit-cube occupancy by the annular bound.

All constants are uniform over finite subsets of the ambient metric. Increasing the bottom scale gives the two smallness estimates of the real anchored version. Diagonal extraction on a countable graph preserves these bounds and bounded occupancy by covering slightly larger open cubes by finitely many unit cubes. The integer rounding and residue argument in PA gives the remaining assertions. For graphs with uncountably many components the anchored hypotheses themselves imply countability by the annular count, since the codomain is covered by countably many bounded cubes.

Finally, the spectral construction [S §3](../dcet2/lead_spectral.md) uses only the high-ball and annular bounds of PA. They hold with either profile in (PW1) by the same two estimates, since the profiles have bounded ratios under every fixed rescaling. This proves the stated spectral applications. \(\square\)
