# Placement with a smaller logarithmic loss

**Theorem RP.** Let \(X\) be a connected graph and \(k\ge1\) an integer. If for some \(b>k+1\)
\[
             \sup_x|B_X(x,r)|\le C r^k(\log r)^{-b}
                          \qquad (r\text{ sufficiently large}),
                                                               \tag{RP1}
\]
then \(X\) admits an injective Lipschitz map into \(\mathbb Z^k\). Thus arbitrary positive separation and bounded jumps are possible in \(\mathbb R^k\).

This improves the logarithmic sufficient condition of [Theorem P](placement.md). Its proof first charges local displacement to the local change of log volume over a fixed ratio of radii. These changes telescope along each edge. Using this alone gives \(b>k+2\). The additional gain to \(b>k+1\) uses simultaneous rounding of conditional expected counts in the denser regions, leaving only vertices with small neighborhoods for a concentration argument. The [expander examples](placement_examples.md) require an extra coordinate under the upper bound for every \(b<k\), \(k\ge2\). Thus the present argument alone leaves the range \(k\le b\le k+1\).

Section 6 reaches \(b=k+1\) with a further iterated logarithm. [The independent proof and audit AP](audit_placement.md) and [the local refinement RA](recognition_adaptive.md) reduce the required exponent of that additional factor.

Work throughout on a finite nonempty subset \(Y\) with the ambient graph metric, and write \(V_x(t)=|B_Y(x,t)|\). All constants will be independent of the subset.

## 1. Uniform variables with a local Lipschitz bound

**Lemma RP1.** For every \(H>0\) put
\[
      \lambda_H(x)=1+\log \frac{V_x(16H)}{V_x(H/16)} .
\]
There is a field \(U(x)\) of uniform \([0,1]\) random variables, each depending only on independent seeds in \(B_Y(x,2H)\). Every choice of the seeds satisfies
\[
     |U(x)-U(y)|\le
           C_0(\lambda_H(x)+\lambda_H(y))\, d(x,y)/H           \tag{RP2}
\]
with an absolute constant \(C_0\).

**Proof.** For dyadic integers \(j=1,2,4,\ldots\) up to the first one above all values of \(\lambda_H\), set \(E_j=\{x:\lambda_H(x)\le j\}\). Choose in \(E_j\) a maximal set \(Z_j\) with mutual distances strictly greater than \(H/8\). For each \(x\) at distance at most \(H/8\) from \(E_j\) there is a center within \(H/4\). At most \(e^j\) centers lie within \(2H\) of \(x\). Indeed their disjoint balls of radius \(H/16\) are inside \(B_Y(x,3H)\), and each has size at least \(e^{-j}V_x(3H)\) by the defining volume ratio at that center.

For nonempty \(E_j\) put \(a_j=\log(1+e^j)\). At each \(z\in Z_j\) take an independent exponential of rate one conditioned to lie in \([0,a_j]\), denoted by \(T_{j,z}\). Use independent lists for different \(j\). On the indicated neighborhood of \(E_j\) set
\[
              W_j(x)=\max_{z\in Z_j}
                        \{T_{j,z}-a_j d(x,z)/H\}.
\]
Its value is at least \(-a_j/4\), so centers beyond \(5H/4\) cannot influence it. Every sample is \(a_j/H\)-Lipschitz.

As in the exponential-maximum argument of [P1](placement.md), its marginal distribution function \(F_{j,x}\) is continuous and \(2\)-Lipschitz. For completeness, at a regular threshold \(t\ge -a_j/4\) write \(p_z\) for the probability that the summand at \(z\) exceeds \(t\). Its density where positive is \(p_z+(e^{a_j}-1)^{-1}\). Differentiating the product of distribution functions, the \(p_z\) contributions sum to at most the probability of exactly one exceedance. The other contributions sum to at most \(e^j/(e^{a_j}-1)=1\). The function is constant below the stated threshold, and there are only finitely many breakpoints.

Put \(U_j(x)=F_{j,x}(W_j(x))\). This is uniform and has a pathwise bound \(4a_j d(x,y)/H\) for two points of the indicated neighborhood. Indeed if two random variables differ by at most \(h\) for every outcome and both distribution functions have density bounded by \(C\), their distributions differ in sup norm by at most \(Ch\), giving \(2Ch\) after evaluation at the respective variables.

To combine these fields use radii \(t_j=H(1-1/j)/8\). Let \(\phi_j\) be 1 up to distance \(t_j\) from \(E_j\), 0 from distance \(t_{2j}\) on, and affine in the intervening distance. Take \(\phi_j=0\) for an empty set, and \(\phi_{1/2}=0\). The weights \(w_j=\phi_j-\phi_{j/2}\) are nonnegative and sum to one. Moreover \(\phi_j>0\) forces \(\phi_{2j}=1\) whenever that next level is used. Thus at most two weights are nonzero at any \(x\). A nonzero weight implies \(j\le2\lambda_H(x)\) and ensures that \(U_j(x)\) is defined.

The sum \(W(x)=\sum_j w_j(x)U_j(x)\) uses only defined terms. Its density is at most two, by conditioning on all variables except one with weight at least \(1/2\). Its pathwise difference at \(x,y\) is bounded by
\[
       \sum_j |w_j(x)-w_j(y)|
        +\sum_{j:\ w_j(x)w_j(y)>0}
                    \min(w_j(x),w_j(y))\,|U_j(x)-U_j(y)|.
\]
The first sum uses Lipschitz bounds \(Cj/H\) for the weights up to \(2\max(\lambda_H(x),\lambda_H(y))\), whose dyadic sum is of the same order as its last term. The second sum obeys the same bound by \(a_j\le2j\). Applying the marginal distribution function once more proves (RP2). All these distribution functions are deterministic. The seed dependence therefore has radius at most \(2H\). \(\square\)

**Summing the local costs.** For \(H_s\) increasing at least by a factor two between consecutive levels, the intervals \([H_s/16,16H_s]\) overlap with multiplicity at most nine. If \(\log H_m=O(m)\), (RP1) gives, uniformly in \(x\) and \(Y\),
\[
                 \sum_{s=s_0}^m\lambda_{H_s}(x)\le C m .
                                                               \tag{RP3}
\]
Indeed the log-volume increments are integrals of the positive increments of \(\log V_x\) over these intervals, and \(V_x(16H_m)\) is at most polynomial in \(H_m\). In particular multiplication by any summable weight \(s^{-1-\eta}(\log s)^C\), \(\eta>0\), makes this series uniformly bounded by partial summation or by grouping dyadic blocks of the indices \(s\).

## 2. An elementary simultaneous rounding estimate

Let \(Z\) be a finite set of independent choices. Each choice \(z\) has a bounded random vector \(a_z\) in a common finite-dimensional real space, with \(\|a_z\|_1\le B\). There is a selection of one actual value per choice for which
\[
       \left\|\sum_z(a_z-\mathbb E a_z)\right\|_\infty
                         \le 2B+1 .                            \tag{RP4}
\]
The additive one can be replaced by any positive tolerance.

**Proof.** Replace each expectation by a finite convex combination of actual values with total approximation error at most one in the supremum norm. Such approximations follow by partitioning each bounded range into small cubes and choosing a sample value in each occupied cube. Start with the resulting probabilities as fractional variables, each group summing to one. Freeze variables when they reach zero or one. If \(m\) variables remain strictly fractional there are at most \(m/2\) groups containing them. Require the sum in each such group to be preserved. Also preserve every coordinate of the output sum whose total absolute coefficient over the active variables is strictly greater than \(2B\). Fewer than \(m/2\) coordinates qualify, since the sum over all coordinates is at most \(mB\). When \(B=0\) the assertion is immediate.

There is a nonzero direction preserving all these equalities. Move in it until another variable reaches zero or one, and repeat. Once a coordinate ceases to be protected, including if unprotected initially, the total possible change from that time to the end is at most \(2B\), since only the variables active then can move and each moves by at most one in net value. This gives (RP4). \(\square\)

## 3. One scale of the placement

For a map \(f:Y\to\mathbb R^k\), use the maximum norm on the target and define
\[
        D_R(f)=\sup_{v\in\mathbb R^k}
            R^{-k}\#\{x:f(x)\in v+[0,R]^k\}.
\]
Choose \(\eta>0\) small enough that \(q=b-k(1+\eta)>1+2\eta\). At dyadic level \(s\), put
\[
    R=2^s,\quad r=R/2,\quad H=R s^{1+\eta},\quad
    H'=H/(100 s^{\eta/2}),\quad \delta=s^{-1-\eta},\quad
    V_*=C_1 R^k s^{-q}.
\]
Choose \(C_1\) so that \(V_x(20H)\le V_*\) uniformly for all sufficiently large \(s\), possible by (RP1). Assume \(D_R(f)\le A\), with
\[
    1\le A\le\overline A=\prod_{s\ge2}
                           (1+3s^{-1-\eta})(1+s^{-1-\eta})^k<\infty .
\]
We will find \(f'=f+R U\), with \(U:Y\to[0,1]^k\), satisfying
\[
          D_r(f')\le A(1+3\delta)(1+\delta)^k .               \tag{RP5}
\]
The displacement will have a uniform bound on its total Lipschitz cost when summed over the successive scales.

### 3.1. Separating two kinds of neighborhoods

Call \(x\) dense at this scale if \(V_x(10H')\ge V_*/s^2\). Consider radii \(a\) in the list
\[
          160H',\, 128\cdot160H',\,128^2\cdot160H',\,\ldots
                     \qquad(a\le H).
\]
For large \(s\) there are between \(c_\eta\log s\) and \(C_\eta\log s\) members. For every dense \(x\), at one of these radii
\[
                        V_x(6a)\le C_2 V_x(a/16) .             \tag{RP6}
\]
Indeed the ratios multiply to at most \(s^2\), since the intervals \([a/16,6a]\) are disjoint, lie between \(10H'\) and \(20H\), and the endpoint volumes obey those bounds. Take \(C_2\) large enough depending on \(\eta\).

At each listed \(a\), take a maximal \(a/8\)-separated subset \(Z_a\) of the points satisfying (RP6), using strict separation as in Lemma RP1. Give \(z\in Z_a\) the tent function \(\theta_z(x)=(1-d(x,z)/a)_+\), treating repeated centers at different scales as distinct. Every dense point lies under a tent of height at least \(7/8\). At a fixed radius any ball of radius \(2a\) contains at most \(C_2\) centers. Indeed the \(a/16\) balls at these centers are disjoint, and their whole union lies in \(B_Y(z,6a)\) for each such center \(z\), since the centers are at mutual distances at most \(4a\). By (RP6) each ball has size at least \(1/C_2\) times the size of their union.

Consequently the tents at each radius can be colored with at most \(\lceil C_2\rceil+1\) colors so that no two of one color are positive at the same site. Color the centers greedily, forbidding the colors already used within \(2a\). Using separate colors for different radii gives \(O(\log s)\) batches in total. At each point at most \(C_3\log s\) tents are positive.

Define one further weight
\[
             \theta_*(x)=\left(1-2\max_z\theta_z(x)\right)_+ ,
\]
where an empty maximum is zero. It is positive only at points which are not dense. The sum of all weights, including \(\theta_*\), lies between \(1/2\) and \(C_4\log s\).

### 3.2. Random displacement and metric cost

Give every tent an independent uniform seed in \([0,1]^k\). Give \(\theta_*\) an independent vector field consisting of \(k\) independent copies of Lemma RP1 at scale \(H'\). At \(x\) average the seed values with these weights divided by their sum. In each coordinate apply the marginal distribution function of this average at \(x\). Denote the resulting vector by \(U(x)\). Its marginal is uniform on the unit cube by coordinate independence. All distribution functions used are fixed before choosing any values for the seeds.

For any \(x,y\), the sum of the absolute weight differences is at most \(C(\log s)d(x,y)/H'\), since only tents active at one of the two points contribute, and the maximum in the extra weight is Lipschitz with the largest individual bound. Normalization by a sum at least \(1/2\) costs a fixed factor in this estimate. Each scalar average has density at most \(C\log s\), by conditioning on all but a largest normalized weight at the given point. Lemma RP1 and the distribution comparison in its proof therefore give the deterministic bound
\[
 \|R U(x)-R U(y)\|_\infty
    \le C\frac{(\log s)^2}{s^{1+\eta/2}}
           (\lambda_{H'}(x)+\lambda_{H'}(y))\,d(x,y) .          \tag{RP7}
\]
Since \(H'=2^s s^{1+\eta/2}/100\), (RP3) proves a common finite sum of the Lipschitz costs for every pair of vertices, independently of all choices at all levels.

### 3.3. Rounding the denser part

For every cube \(Q_0\) of side at most \((1+\delta)r\), the unconditional expected number of values \(f(x)+RU(x)\) landing in it is at most
\[
          M=A(1+\delta)^k r^k .                               \tag{RP8}
\]
Indeed integrate over \(v\in Q_0\) the number of old values in \(v-[0,R]^k\), divided by \(R^k\). This uses all translates in \(D_R\).

It suffices to monitor half-open grid cubes of side \(r+\ell\), where \(m=\lceil\log_2(2/\delta)\rceil,\ \ell=r/2^m\), and the starting corners lie in \(\ell\mathbb Z^k\). Every translate of the closed cube of side \(r\) is contained in one such grid cube by rounding its starting corner down. Only finitely many cubes intersect \(\bigcup_{x\in Y}(f(x)+[0,R]^k)\).

Use as auxiliary counting sets the distinct half-open dyadic boxes on this grid with side lengths \(2^i\ell,\ 0\le i\le m\), independently in the \(k\) coordinates, with each interval aligned at a multiple of its own length. Keep just those needed to decompose the monitored cubes. Any monitored cube is a disjoint union of at most \((2m+2)^k\) such boxes. In one dimension use maximal dyadic intervals contained in the given interval of \(2^m+1\) cells. At any length at most two are maximal, since each must have a parent crossing an endpoint. A point belongs to at most \((m+1)^k\) auxiliary boxes.

Choose the tent seeds one color batch at a time, tracking conditional expected counts on all auxiliary boxes, and always averaging over the as yet unchosen seeds. Within one batch each vertex uses at most one seed of that batch. Thus the conditional expectation vector is a constant plus a sum of vectors depending separately on the batch seeds. This uses linearity of expectation, even if two contributions share some of the still random seeds. The contribution vector at a tent is nonnegative and has \(\ell^1\) norm at most \((m+1)^k V_*\), because the tent affects at most \(V_*\) sites and every output belongs to at most \((m+1)^k\) auxiliary boxes.

Apply (RP4) to choose that batch with change at most \(2(m+1)^k V_*+1\) in any auxiliary box expectation. The successive conditional means are computed by integrating the remaining independent seeds for the particular fixed earlier values. After \(O(\log s)\) batches the total change for any monitored cube is at most
\[
                 C V_*(\log s)^{2k+1}\le\delta M,              \tag{RP9}
\]
for all large \(s\), since \(q>1+2\eta\). At this stage only the independent field of \(\theta_*\) remains random. The mean of each monitored count is at most \((1+\delta)M\).

### 3.4. Controlling the remaining randomness

Only the vertices with \(\theta_*>0\) remain random. At any such vertex \(V_x(10H')<V_*/s^2\). A seed dependence radius \(2H'\) therefore allows a coloring of the random vertices by at most
\[
                   B=\max(1,\lceil V_*/s^2\rceil)
\]
colors, with the contributions within one color independent. Use the graph joining points at distance at most \(4H'\), and greedy coloring. Deterministic contributions can be placed into any color.

For a monitored cube let \(Z\) be its final count, with expectation \(\mu\le (1+\delta)M\). Hölder's inequality across the \(B\) colors, followed by the estimate for a sum of independent Bernoulli variables within each color, gives
\[
            \mathbb E e^{uZ/B}
                  \le \exp((e^u-1)\mu/B)\qquad(u>0).
\]
Taking \(u=\delta/2\) and using \(e^u-1\le u+u^2\) for these small \(u\), we obtain
\[
 \Pr\{Z>(1+3\delta)M\}
       \le\exp(-c\delta^2 M/B)
       \le\exp(-c' s^{q-2\eta}) .                            \tag{RP10}
\]
The last step uses \(V_*/s^2\to\infty\).

Each bad event has at most \(C A R^k\) candidate vertices, since the old values that could contribute are in a translate of a cube of side at most \(2R\), covered by \(2^k\) cubes of side \(R\). Each candidate can share a seed with at most \(V_*\) other vertices. Each vertex can be a candidate for at most \(C\delta^{-k}\) monitored cubes by the mesh size. Consequently a dependency graph for the bad events has degree at most
\[
                    C A R^k V_*\delta^{-k}=\exp(O(s))
\]
uniformly in \(Y\) and the previous assignments. The dependency graph uses intersection of seed sets, so independence from a whole collection of nonneighbors holds. As \(q-2\eta>1\), (RP10) satisfies the symmetric local lemma for all sufficiently large \(s\). We recall the elementary argument. For maximum degree \(D\ge1\), if each event has probability at most \(u(1-u)^D\), \(u=1/(D+1)\), induction on the number of other events conditioned absent bounds each conditional probability by \(u\). Separate the nonneighbors first, which do not change the original numerator bound, and pay a factor \((1-u)^{-1}\) per neighboring absence by the induction hypothesis. The product rule then gives positive probability to avoiding all events. The isolated-event case is immediate.

The resulting bound on every monitored cube yields (RP5) by the grid cover. This completes the one-scale construction.

## 4. Iteration and placement

Choose \(s_0\ge2\) large enough for all estimates, independent of \(Y\). Start with the constant map at a level \(S>s_0\) so large that \(|Y|\le 2^{kS}\), with initial cap \(A=1\). Apply (RP5) successively from \(s=S\) down to \(s_0+1\). The cap remains at most \(\overline A\), and (RP3), (RP7) give a common Lipschitz bound. Every half-open cube in the grid of side \(2^{s_0}\) contains at most \(N_0=\lceil\overline A\,2^{ks_0}\rceil\) points, counting repetitions. If \(z\in\mathbb Z^k\) is its grid index, send the vertices in that cube to the different integer points \(N_0 z+j e_1\), using \(0\le j<N_0\). These assignments are injective. Rounding and the finite residue add only a bounded term to the Lipschitz estimate, absorbed because different vertices have distance at least one.

Finally exhaust a connected infinite \(X\) by finite graph balls, translating the image of the root to zero each time. Every fixed vertex stays in a common finite target box. A diagonal subsequence yields a single injective Lipschitz map into \(\mathbb Z^k\). This proves RP. \(\square\)

## 5. A shorter route at \(b>k+2\)

For this weaker sufficient condition the rounding of Section 2 and the division into two kinds of neighborhoods are unnecessary. Choose \(\eta>0\) so that \(q=b-k(1+\eta)>2+2\eta\). Use \(k\) independent copies of the field of Lemma RP1 at \(H=R s^{1+\eta}\) directly. Equations (RP2)–(RP3) make the total Lipschitz cost finite. The same cube grid and mean estimate apply. The coloring bound is now \(B\le C V_*\), and the bad probabilities are at most \(\exp(-c s^{q-2-2\eta})\).

Here the sharper dependency count of [Theorem P](placement.md) is useful. Two cubes whose events share a seed have candidate preimages within \(4H\) of each other. The cumulative Lipschitz bound on \(f\) shows that their grid corners differ by \(O(H+R)\). Thus the degree is at most \(C(H/\ell)^k\), polynomial in \(s\). The local lemma applies since \(q-2-2\eta>0\), proving the shorter version.

## 6. An iterated logarithm at the endpoint

**Theorem RP2.** The placement conclusion of Theorem RP holds also when
\[
       \sup_x |B_X(x,r)|\le
       \frac{C r^k}{(\log r)^{k+1}(\log\log r)^{c}},
                           \qquad c>7k+2                       \tag{RP11}
\]
for sufficiently large \(r\). No optimal exponent for the iterated logarithm is asserted.

The new point is that a center with a small ball can afford proportionally more conflicting neighbors in the rounding step. This permits a shorter range of radii than in (RP6). Choose \(\epsilon>0\) small enough that
\[
                a_0=c-k(5+\epsilon)>2k+2+2\epsilon .
\]
Retain \(R=2^s,\ r=R/2\), and put \(L=\log s\) for the remainder of this section. Use
\[
    H=R s L^{5+\epsilon},\qquad H'=H/(10^5 L^3),\qquad
    \delta=1/(s L^{1+\epsilon}),\qquad V_*=C_5 R^k/(s L^{a_0}).
\]
For large \(s\), (RP11) gives \(V_x(20H)\le V_*\). Again call a site dense when \(V_x(10H')\ge V_*/s^2\).

At the candidate radii \(a=H/8^i,\ 0\le i\le J=\lceil\log_2(2L)\rceil\), write
\[
         d_x(a)=\log(V_*/V_x(3a)),\qquad
         e_x(a)=\log(V_*/V_x(a/2)).
\]
For large \(s\), \(a/2\ge10H'\) at every such radius, since \(8^J\le64L^3\). At every dense point some candidate satisfies
\[
                          e_x(a)\le2d_x(a)+1 .                 \tag{RP12}
\]
Otherwise \(d_x(a/8)\ge e_x(a)>2d_x(a)+1\) at all successive pairs of radii, giving \(e_x(H/8^J)>2^{J+1}-1>2L\). This contradicts the dense condition.

At each radius and for each integer \(u=0,\ldots,\lfloor2L\rfloor\), take a maximal strictly \(a\)-separated net in the dense points satisfying (RP12) and \(u\le d_x(a)<u+1\). Every dense point lies within distance \(a\) of a net center for some such radius. In a fixed stratum, at any center \(z\) there are at most \(C e^u\) centers within distance \(2.4a\). Indeed their disjoint \(a/2\) balls all have size at least \(V_*e^{-2u-3}\) and are inside \(B_Y(z,3a)\), of size at most \(V_*e^{-u}\). Thus centers in this stratum can be colored with \(C e^u\) colors so that no vertex lies within \(1.2a\) of two centers of the same color. Every individual center influences at most \(V_*e^{-u}\) vertices if dependence is confined to \(1.2a\).

Use the following uniform field to combine the centers, with \(a_z\) the radius of center \(z\). Put \(t(x)=\min_z d(x,z)/a_z\), and define \(w(x)\) to equal 1 at \(t\le1\), 0 at \(t\ge1.1\), interpolating linearly. If there are no centers put \(w=0\). The number of centers with \(d(x,z)\le1.2 a_z\) is at most \(N=C(1+\log L)s^2\), by summing the preceding color bound over the \(O(\log L)\) radii and all \(u\le2L\). Take \(A_0=\log(1+N)=O(L)\). At points with \(w>0\) use
\[
         W(x)=\max_z\{T_z-10 A_0 d(x,z)/a_z\},
\]
with independent rate-one exponentials conditioned on \([0,A_0]\). Since \(W(x)\ge-11 A_0\), only centers within \(1.2a_z\) can affect the value. The derivative calculation of Lemma RP1 gives a density bound of two, so its marginal distribution function produces a uniform field with deterministic Lipschitz bound \(C L/H'\) on \(\{w>0\}\). The Lipschitz cost of \(w\) itself is \(O(1/H')\).

Combine that uniform variable with weight \(w\) and the independent field of Lemma RP1 at \(H'\) with weight \(1-w\). Apply the unconditional marginal distribution function once more. At least one weight is at least half, so the density is at most two before the last transform. Use independent copies for the \(k\) coordinates, grouping a center's vector seeds into one choice. The total displacement bound at this level is
\[
       C \frac{L+\lambda_{H'}(x)+\lambda_{H'}(y)}
                    {s L^{2+\epsilon}}\,d(x,y) .
\]
It is summable by (RP3), since \(H'=2^s s L^{2+\epsilon}/10^5\). Only nondense sites can use the separate field at radius \(H'\).

Use the same grid and auxiliary boxes as in Section 3.3, now with \(m=O(L)\). In one color batch at fixed radius and stratum, (RP4) gives error at most \(2(m+1)^k V_* e^{-u}+1\) per auxiliary box. The count of at most \(C e^u\) color batches cancels the factor \(e^{-u}\). The additive ones are harmless since \(e^u\le s^2\le V_*\) for all large \(s\). Summing over strata and radii and decomposing each monitored cube gives total discrepancy at most
\[
                    C V_* L^{2k+1}(1+\log L)=o(\delta R^k).
\]
In fact its ratio to \(\delta R^k\) is \(O(L^{2k+2+\epsilon-a_0}(1+\log L))\). The maximum field creates no additivity issue. At each vertex at most one seed of the batch being chosen enters the maximum, and the entire dependence of that vertex on the other seeds is averaged as in (RP4).

The remaining sparse field is handled by (RP10), whose probability exponent is now bounded below by
\[
             c_0 \delta^2 R^k s^2/V_*=
                          c_1 s L^{a_0-2-2\epsilon}.
\]
It dominates the logarithm \(O(s)\) of the crude dependency bound from Section 3.4. This proves (RP5) with the present \(\delta\), using the finite cap product with factors \((1+3\delta)(1+\delta)^k\) for the new summable sequence. The same iteration and grid assignment prove RP2. \(\square\)
