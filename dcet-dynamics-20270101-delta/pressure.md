# Recovering the dynamics by changing the local expansion bound

How much more can one learn by allowing the expansion bound to depend on the state? For any continuous map of a compact metrizable space with finite entropy and finite meeting dimension, the optimal Hausdorff dimension is the maximum of finitely many explicit weighted Bowen dimensions, shifted by integers. A single background metric attains the answer for **all** positive continuous weights. For the two-time inverse it suffices to retain a leading coefficient. Under positive-entropy recurrence, varying a scalar penalty on successive states then recovers the map itself.

Throughout \(T:X\to X\) is continuous on a nonempty compact metrizable space. Write \(D=D_*(T)\) for the largest size of a robust meeting of independently perturbed observations, as in [Theorem C](caps.md). A compatible metric \(\rho\) is admissible for a continuous \(u:X\to(0,\infty)\) when
\[
 \limsup_{\substack{y,z\to x\\y\ne z}}
      \frac{\rho(Ty,Tz)}{\rho(y,z)}\le \exp u(x)
                 \qquad (x\in X).                                 \tag{P1}
\]
Use zero at isolated points. The bound concerns arbitrary nearby pairs. It is equivalent to a uniform bound \(e^{u(y)+\epsilon}\) on all sufficiently close pairs \(y,z\), for each \(\epsilon>0\), by compactness and continuity. It implies a finite global Lipschitz constant, by compactness off the diagonal.

## 1. Weighted orbit size

Write \(U_n(x)=\sum_{j<n}u(T^jx)\), \(m=\min u>0\) and \(M=\max u\). Define \(b_u(E)\) by the variable-length definition of Bowen entropy in [C, §1](caps.md), replacing the cost of a nonempty open set \(V\) of length \(n\) by
\[
                         e^{-s\inf_V U_n}.
\]
More explicitly, take the infimum of \(s\ge0\) for which \(E\) has open covers with arbitrarily small total cost, arbitrarily large minimum length and arbitrarily small length-labelled orbit diameters. Set \(b_u(\varnothing)=-\infty\). This is the positive weight version of the Carathéodory construction. Compare [Climenhaga on Bowen's equation](https://arxiv.org/abs/0908.4126) and [Tang, Cheng and Zhao on pressure of subsets](https://arxiv.org/abs/1308.0445). All dimension and pressure conventions used for the proof are specified here.

The following properties follow immediately by distributing budgets, comparing costs or deleting an initial tick.
\[
 \begin{aligned}
 b_u(\cup_i E_i)&=\sup_i b_u(E_i) \quad\text{for a countable family},\\
 h_B(E)/M&\le b_u(E)\le h_B(E)/m,\qquad
 b_{c u}(E)=b_u(E)/c \quad(c>0),\\
 b_u(TE)&=b_u(E),\qquad
 b_{u+f-f\circ T}(E)=b_u(E)
 \end{aligned}                                                     \tag{P2}
\]
for real continuous \(f\) with positive modified weight. To see the third line, intersect preimages of covers with a fixed finite small-diameter cover for the first step. Conversely, after deleting the first step, an image of a covering set has the required orbit diameter, and can be slightly enlarged to an open set at that length while reducing the cost exponent by at most a fixed additive constant. A coboundary contributes a bounded amount to every sum. On sufficiently close orbit segments, \(U_n\) has oscillation \(o(1)n\) as the diameter bound decreases. Thus in the definition one can also use a chosen point of each set. These arguments apply to arbitrary subsets. All quantities are independent of the compatible metric used for orbit diameters.

For the zero set \(Z_t(f)=\{x:f_i(T^{t_i}x)=0,\ 1\le i\le k\}\) put
\[
 B_k(u)=\sup_{t,f,\delta>0}\
       \inf_{\|g-f\|_\infty<\delta} b_u(Z_t(g)),\qquad B_0(u)=b_u(X).
\]
In (P2), scaling and the bounds in terms of \(h_B\) pass to the coefficients with \(H_k\) of (C1) in place of \(h_B(E)\). Thus \(B_k(u)\ge0\) just when \(k\le D\). A relative perturbation of the weight by at most \(\epsilon<1\) changes each nonnegative term by factors between \(1/(1+\epsilon)\) and \(1/(1-\epsilon)\).

**Theorem P.** The minimum over the metrics (P1) satisfies
\[
 \boxed{\quad\mathcal D_T(u)=\min_\rho\dim_H(X,\rho)
                     =\sup_{k\ge0}(k+B_k(u)).\quad}              \tag{P3}
\]
For finite entropy and finite \(D\), the same \(d_0\) works for all \(u\) through a metric formed from a chain construction below. If either is infinite every admissible metric has infinite dimension. For \(u=a\) constant this specializes to [C](caps.md).

**Lower bound.** For an admissible \(\rho\), every set \(E\) satisfies \(b_u(E)\le\dim_H(E,\rho)\). For any \(\epsilon>0\) choose a diameter tolerance \(\delta\) giving (P1) with slack \(\epsilon\) and oscillation of \(u\) below \(\epsilon\). Given a covering set of initial diameter \(r<\delta\) and \(x\) in it, take \(n\) the first positive index with \(U_n(x)+2\epsilon n\ge\log(\delta/r)\). At all times \(j<n\) its diameter is at most \(r e^{U_j(x)+2\epsilon j}<\delta\) by induction. Thus
\[
     \inf_V U_n \ \ge\ \frac{\log(\delta/r)}{1+2\epsilon/m}-n\epsilon
                \ \ge\ (1-3\epsilon/m)\log(\delta/r)-\epsilon .
\]
Diameter-zero open members can be given arbitrarily large lengths. Take small open Hausdorff covers, then send \(\delta,\epsilon\) to zero, to prove the bound. Now [the elementary slicing argument of C, §1](caps.md) applies to every independent list of \(k\) Lipschitz observations. They approximate every continuous list on \(X\) and the delayed map is Lipschitz. Almost every small vector shift gives a zero set of dimension at most \(\dim_H(X,\rho)-k\), empty if this is negative. This proves the lower bound including the infinite cases.

## 2. An admissible metric and simultaneous optimization

Let \(d_0\le1\) be any compatible metric and put
\[
 \begin{split}
 c_u(y,z)&=\sup_{n\ge0} e^{-\min(U_n(y),U_n(z))}\,
                                   d_0(T^n y,T^n z),\\
 \rho_u(y,z)&=\inf\bigg\{\sum_{i=1}^l c_u(y_{i-1},y_i):
                    y_0=y,\ y_l=z,\ l\ge1\bigg\}.
 \end{split}                                                     \tag{P4}
\]
Here \(U_0=0\). The edge cost is continuous by uniform tail decay. The inequalities \(d_0\le\rho_u\le c_u\) prove compatibility, and concatenation proves the triangle inequality. Shifting one step multiplies the edge cost by at most \(\exp\max\{u(y),u(z)\}\). For two points tending to \(x\), chains of almost minimal cost, with relative slack tending to zero, stay in a shrinking \(d_0\)-neighborhood of \(x\). This proves (P1). For a constant weight, \(c_u\) is already a metric and no chaining is necessary. If \(u\le v\), then \(\rho_v\le\rho_u\).

**Upper bound.** Assume \(H_0,D<\infty\). We detail the changes to [C, §§2–6](caps.md) to obtain a single \(d_0\) working for all positive continuous weights. Take a countable uniformly dense subset of these weights, repeating each member infinitely often in a sequence \(u_s\). At stage \(s\), work only with \(u=u_s\), its bounds \(m,M\), and with entropy tolerance \(1/s\). Choose the finite comparison tuple in that proof so that every list of \(k\) distinct point-index contacts at rational levels has solution set of \(b_u\)-value at most \(B_k(u)\) on the distinctness locus. To verify this, in the Baire proof take the finite cheap open covers with weights \(e^{-p\inf_V U_n}\) for rational \(p>B_k(u)\), \(p>0\). Openness is unchanged, density follows from the definition, and the decomposition into compact patches for reused coordinates still works. Retain the residual extension conditions for later auxiliary functions.

The filter, its count (C8) and the fixed orbit diameter tolerance are independent of the final lengths. The complete contact lists cover the non-eventually-periodic portion as in C, §4. The eventual periodic part has \(b_u=0\) if nonempty by (P2). Thus we can use variable lengths \(n_V\ge s\), above any earlier maximum, with the charges \(k_V\) of C, §4, and
\[
 \sum_V e^{-(B_{k_V}(u)+1/s)\inf_V U_{n_V}}
                            < 2^{-s}/\max(1,C_0),                  \tag{P5}
\]
where \(C_0\) is the template count constant in (C8). Restrict by the open noncontact conditions, take a finite subcover and shrink to compact members. The cost can only decrease. Let \(N_s\) be the maximal length. At this stage make the smoothing error and the next coordinate weight \(e^{-b_s N_s}\) with \(b_s=s+\max_{j\le s}\|u_j\|_\infty\). Later changes of the current coordinates have total uniform norm at most that number, by using the same summable tolerances with \(b_j N_j\) in place of \(jN_j\). Nothing about the real-parameter count changes. In particular [the delayed smoothing estimate](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-light.md) uses \(3M_{\rm delay}+K\) for its inspection horizon, where \(M_{\rm delay}\) is its auxiliary delay and \(K=N_s+J\) its finite array size. This delay can be as large as needed after \(N_s\) is fixed. The resulting limiting coordinates give a compatible \(d_0\le1\) by the separation argument of C, §6.

Fix a weight in the dense list and use its infinite subsequence of stages. For \(V\) choose resolution \(r_V=e^{-\inf_V U_{n_V}}\), above the smoothing error. In (P4) the future beyond this length costs at most \(r_V\) on the whole member. For earlier times the template estimate (C13) therefore covers it by at most \(C_0 e^{n_V/s}(2/r_V)^{k_V}\) pieces of \(\rho_u\)-diameter at most \(C_D' r_V\), including subsequent coordinate changes.

Take \(p>\max_{k\le D}(k+B_k(u))\). Eventually \(p-k>B_k(u)+(1+1/m)/s\) for all these \(k\). The total \(p\)-cost is then at most \((C_D')^p 2^D 2^{-s}\) by (P5) and \(\inf_V U_{n_V}\ge m n_V\). The mesh tends to zero. For any positive continuous \(u\), approximate uniformly by members of the dense list strictly below it. Monotonicity of (P4) and the relative comparison of (P2) give the same conclusion for \(u\). This proves (P3).

**Corollary.** For a light map, replace \(B_k(u)\) by
\[
                 \min_{\dim(X\setminus E)<k} b_u(E) .
\]
For other maps, the same substitution of \(b_u\) for \(h_B\) works throughout [the backward dimension recursion](review-caps.md). Indeed the geometric deletion and extension arguments use only countable stability, one-step invariance, the convention for empty sets and the residual cheap-cover description, all just verified. This identifies the weighted problem purely from fibers, topology and orbit sums.

## 3. Pressure from local caps

For \(D,H_0<\infty\), (P3) implies
\[
 b_u(X)\le c\,\mathcal D_T(cu)\le b_u(X)+cD,\qquad
 \lim_{c\downarrow0}c\,\mathcal D_T(cu)=b_u(X)
       =\sup_{\nu\in\mathcal M_T}\frac{h_\nu(T)}{\int u\,d\nu}.       \tag{P6}
\]
Here \(\mathcal M_T\) is the set of invariant probabilities. The last equality follows from the ordinary pressure variational principle at \(-s u\) and the Bowen equation. For clarity we check the passage from variable to fixed lengths on the whole compact space. Use fixed-length partition sums minimizing \(\sum_V e^{-s\inf_V U_n}\) over finite open orbit covers at small diameter. The limiting exponential rate as diameter tends to zero is ordinary pressure \(P_T(-su)\), by taking maximal separated sets and using the modulus of continuity of \(u\) in each Bowen ball. In one direction every cover of orbit diameter strictly below the separation picks up each separated point in a distinct member. In the other direction a maximal separated family supplies covering balls of twice the separation, with cost changed by at most \(\exp(n s\operatorname{osc}_{4\delta}u)\).

Negative pressure yields the cheap covers at exponent \(s\). Conversely if \(s>b_u(X)\), at any fixed small diameter take a finite variable-length open cover at cost less than \(1/2\). Concatenate it until first crossing length \(N\). If the largest individual length is \(l\), the total cost at length \(N\) is at most \(e^{sMl}\sum_{j\ge N/l}2^{-j}\) by the lower bound on the sum along each concatenation. Thus pressure is at most zero after the diameter limit. The [ordinary pressure variational principle](https://arxiv.org/pdf/nlin/0203008#page=3) and \(u\ge m>0\) prove (P6), including when all entropies vanish. We use no variational principle for a noncompact zero set.

The integral version has an inverse. Assume \(0<h_{\rm top}(T)<\infty\). Supply the leading coefficient in (P6) on the positive cone of \(C(X)\), retaining its ordinary vector-space and order structure. It determines the **closed convex hull**
\[
          \mathcal K_T=\overline{\operatorname{conv}}^{\,w^*}
        \{\nu/h_\nu(T):\nu\in\mathcal M_T,\ h_\nu(T)>0\}
                         +\mathcal M_+(X)                           \tag{P7}
\]
as an upward closed set of positive measures. Indeed the infimum of \(\int u\,d\sigma\) over the set is \(1/b_u(X)\). Separation in the weak-star topology uses a continuous function, necessarily nonnegative by upward closure. Every nonnegative test is reached by adding a positive constant tending to zero, since the infimum of decreasing affine evaluations decreases to the infimum of their pointwise limits. Thus these half-spaces determine the closed set. The sum is closed because any convergent net of sums is eventually bounded in total mass, and both positive summands are then weak-star relatively compact.

## 4. The inverse with a two-time penalty

Let \(A:X\times X\to(0,\infty)\) be continuous. Allow the bound in (P1) to be \(\exp(cA(x,Tx))\), and let
\[
       R_T(A)=\lim_{c\downarrow0}c\min_\rho\dim_H(X,\rho).
\]
Only the achieved dimensions and the ability to specify the penalty are data. No measured transition pair is provided. The state space is a compact topological space, with no distinguished metric or coordinates. Equality of responses on different spaces can be tested under a homeomorphism of the trial functions' domains. A version with no supplied point correspondence is given below.

**Theorem Q.** Suppose \(0<h_{\rm top}(T)<\infty\) and \(D<\infty\). Define
\[
 X_+=\overline{\bigcup\{\operatorname{supp}\nu:
                    \nu\text{ ergodic invariant},\ h_\nu(T)>0\}}.
\]
For every open rectangle \(U\times V\), the following conditions are equivalent.

1. It meets \(\{(x,Tx):x\in X_+\}\).
2. For some positive continuous \(w\), nonnegative continuous \(f,g\) supported in \(U,V\) respectively and some \(t>0\), writing \(A(x,y)=w(x)\), one has
\[
                     R_T(A+t f\otimes g)<R_T(A).                  \tag{P8}
\]

Thus positive one-coordinate budgets and a single rank-one increase are enough to recover the graph there. In the special case \(X_+=X\) the entire system is recovered. Tests can use countably many functions. There is no uniqueness assertion on the complement.

**Proof.** By (P6), the reciprocal of \(R_T(A)\) is the infimum of \(\int A(x,Tx)\,d\sigma(x)\) on \(\mathcal K_T\). The ergodic decomposition theorem and entropy affinity allow us to take that infimum just over positive-entropy ergodic probabilities divided by their entropy. In fact a zero-entropy component only increases the ratio of a positive integral to entropy. Consequently
\[
        \overline{\bigcup_{\sigma\in\min\mathcal K_T}
                            \operatorname{supp}\sigma}=X_+,        \tag{P9}
\]
where the minimum denotes **order-minimal elements**, using the cone of positive measures. Here are details. Write \(L_T\) for the closed convex hull of the normalized positive-entropy ergodic probabilities. The same separation argument as for (P7) gives \(\mathcal K_T=L_T+\mathcal M_+(X)\). Members of \(L_T\) are invariant finite measures supported on \(X_+\), with mass at least \(1/h_{\rm top}(T)\). Minimal members therefore belong to \(L_T\). Conversely for positive-entropy ergodic \(\nu\), minimize mass over the compact nonempty set of \(\sigma\in\mathcal K_T\) with \(\sigma\le\nu/h_\nu(T)\). A minimizer is minimal in the full order. Invariance and domination by an ergodic measure make it a positive multiple of \(\nu\), for instance by extremality in the convex set of invariant probabilities. This proves (P9).

If the rectangle does not meet the graph then all the proposed increases vanish on \(L_T\). Conversely choose \(f,g\) with the indicated supports and \(b(x)=f(x)g(Tx)>0\) at a graph point over \(X_+\). Suppose (P8) fails for all \(w,t\) with this pair fixed. The minimum of \(\int(w+tb)\,d\sigma\) on \(\mathcal K_T\) exists because \(w>0\) bounds total mass on sublevel sets. Equality with the unperturbed minimum forces a minimizer in the face \(\{\int b\,d\sigma=0\}\). This holds for every \(w>0\). Hence that face plus the positive cone equals \(\mathcal K_T\) by closedness and separation. Every minimal element vanishes on \(b\), contradicting (P9). This proves the equivalence. In fact any one fixed \(t>0\) suffices. Use a countable open base, countably many bump tests whose positive sets cover the base members and a countable dense list of \(w\)'s, since a strict comparison is open in the uniform norm.

**No given point matching.** Retain the abstract unital real algebra \(C(X)\) and the response to tuples \((w,f,g,t)\), with the one-time case included. An isomorphism of these data induces a homeomorphism. Indeed every real unital character evaluates at one point. Otherwise its kernel has no common zero, and finitely many squared members sum to a strictly positive element in the kernel, impossible for an invertible element. The function algebra detects convergence. With this inferred map, (P8) recovers the indicated graph from which rectangles it meets. Conversely conjugacy identifies all the tests. The result is a complete invariant within the class \(X_+=X\). It retains an algebra of probes. In contrast the [January event result](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/common.md) reconstructs a measured Boolean algebra from raw incidence.

**A local simplification.** Suppose \(T\) has a unique maximizing measure \(\mu\), of full support, and the entropy map is upper semicontinuous. It then suffices to use \(w=1\). More quantitatively for every real continuous \(B\),
\[
 \left.\frac{d}{dt}\frac{1}{R_T(1+tB)}\right|_{t=0}
              =\frac1{h_{\rm top}(T)}\int B(x,Tx)\,d\mu(x).
 \tag{P10}
\]
To see this, the unique minimum-mass measure of \(\mathcal K_T\) is \(\mu/h_{\rm top}(T)\). For a finite convex combination \(\sigma=\sum_i c_i\nu_i/h_i\), with \(h_i=h_{\nu_i}>0\), its normalization to a probability has entropy \(1/\sigma(X)\) by affinity. Passing to a limiting minimal mass gives a maximizing probability by upper semicontinuity. A positive addition cannot help. The unique minimizer and compactness of the nearby relevant sublevel sets give (P10) by comparing the two difference quotients against minimizing measures at zero and at \(t\). Thus one derivative, tested on products, yields the two-time joining. Its support is the graph in the full-support case.

**What remains invisible.** On a disjoint union of a full one-sided binary shift and any compact zero-dimensional system of zero entropy, all leading measurements agree when one changes the map on the second component. In this example \(D=0\) by the clopen approximation, so even the full function of \(c\) agrees. Conversely for any system with \(D<\infty\), the cone determines the entropy of every ergodic positive-entropy probability if the entropy map is upper semicontinuous. Indeed invariance and the ergodic measures in the observed core are now known, and the least \(r\) with \(r\nu\in\mathcal K_T\) is \(1/h_\nu\) by the same argument. This is infinite for an ergodic zero-entropy measure under that semicontinuity hypothesis. The core is mapped onto itself because every invariant support is.

**Assessment.** Supplying only constant caps loses the spatial information used in (P8). Even supplying every one-point weight cannot in general recover time direction. For instance on a two-sided full shift the forward and backward maps have the same invariant probabilities and their entropies agree. They give identical single-state cost functions at all scales by (P6) and \(D=0\), despite being different maps in the given coordinate algebra. The two-time cost distinguishes them in those coordinates. No auxiliary rotation, symbolic partition, temporal resampling, or law of a chosen trajectory occurs in (P8).
