# Audit of local displacement and simultaneous rounding

**Verdict.** Theorems RP and RP2 of [the improved placement argument](recognition_placement.md) hold as stated. The main issue in the rounding step is to keep the marginal transforms and all tested boxes fixed while choosing the dense seeds. The residual probability estimate then uses a genuinely unconditioned product of the remaining seeds. Sections 1–3 verify those details. Sections 4–7 give the following refinement.

**Theorem AP.** Let \(k\ge1\) be an integer. If a connected graph satisfies
\[
  \sup_x |B_X(x,t)|\le
   \frac{C\,t^k}{(\log t)^{k+1}(\log\log t)^B}
             \quad\text{for all sufficiently large }t,\qquad
   B>1+(2+\log_2 5)k ,
   \tag{AP1}
\]
then its vertices admit an injective Lipschitz map into \(\mathbb Z^k\).

The theorem saves powers of the iterated logarithm by replacing sharp box counts with a smooth two-scale density, and by adjusting the cutoff in the deficit classes of RP2. The estimates still leave open a sufficient condition with the bare denominator \((\log t)^{k+1}\). The [subdivided expander obstruction](placement_examples.md) applies with \((\log t)^b\) for \(0\le b<k\), \(k\ge2\).

## 1. The field and telescoping estimates in RP

Take a finite nonempty subset \(Y\) with the ambient graph metric. The net construction in RP1 uses strict \(H/8\) separation, so the closed \(H/16\)-balls are disjoint. A center \(z\) of level \(j\) within \(2H\) of \(x\) satisfies
\[
       V_z(H/16)\ge e^{1-j}V_z(16H)
                    \ge e^{-j} V_x(3H).
\]
All these balls fit inside \(B_Y(x,3H)\). This proves the claimed center count independently of the finite set. If \(x\) is within \(H/8\) of \(E_j\), the nearest center is within \(H/4\), ensuring \(W_j(x)\ge -a_j/4\). Even at negative thresholds in the support of this maximum, the derivative bound uses at most \(e^j\) nonzero terms. The density of a translated truncated exponential where positive is its exceedance probability plus \(1/(e^{a_j}-1)\). In the derivative of a product of distribution functions the first terms contribute at most the probability of exactly one exceedance. The second terms contribute at most one. The distributions are continuous. The marginal transform gives an exact uniform variable and costs at most a factor four in the pathwise Lipschitz bound.

The cutoff functions satisfy \(\phi_j>0\Rightarrow\phi_{2j}=1\), since \(E_j\subset E_{2j}\). Hence their successive differences are nonnegative with sum one and at most two nonzero terms. If \(j\ge2\) and the difference is positive then \(x\notin E_{j/2}\), giving \(j<2\lambda_H(x)\). At each point the larger weight is at least \(1/2\), and the different levels use disjoint seeds, so the mixture has density at most two. For pairs where a level is undefined at one end, the corresponding term enters only through the weight difference. The sum of the dyadic slopes up to \(2\max(\lambda_H(x),\lambda_H(y))\) is bounded by a fixed multiple of that maximum divided by \(H\). This proves (RP2) with deterministic choices of the quantile functions and nets. Their dependence on the whole finite metric introduces no dependence on seeds outside the stated radius.

The ratio intervals of (RP3) have bounded overlap, including atoms of the nondecreasing function \(\log V_x\). Thus \(\sum_{s\le m}\lambda_{H_s}(x)=O(m)\) under the displayed scale conditions, uniformly in \(Y,x\). Grouping \(s\) into \([2^j,2^{j+1})\) gives uniform summability with weights \((\log s)^C/s^{1+\eta}\) and also \(1/(s(\log s)^{1+\eta})\), \(\eta>0\). This is a per-vertex estimate uniform over all vertices after summation. It does not require exchanging the supremum over vertices with the sum of their local increments.

## 2. Rounding and shared sets in RP

The floating-variable estimate (RP4) is valid in any finite dimension. With \(m\) strictly fractional variables there are at most \(m/2\) active groups because their residual totals are integers. The strict load threshold \(2B\) leaves fewer than \(m/2\) protected coordinates when \(B>0\). Thus a nonzero null direction exists until all variables are fixed. Loads can only decrease when the active set shrinks. At the first loss of protection the sum of the absolute coefficients of the remaining variables is at most \(2B\). Their total **net** effect on that coordinate is bounded by this number, regardless of the total lengths of the subsequent moves. The finite approximation of each expected vector can use arbitrarily small total error. In particular the outputs can be actual seed values even for continuous seed laws.

Write \(q=b-k(1+\eta)\). For \(b>k+1\) one can take \(0<\eta<(b-k-1)/(k+2)\), giving \(q>1+2\eta\). The interval sequence of RP Section 3.1 has length comparable to \(\log s\) for this fixed positive \(\eta\), and its total log-volume increment at a dense point is at most \(2\log s\). This gives (RP6) at one of the radii. At a fixed radius the disjoint \(a/16\)-balls of the indicated centers within \(2a\) of a common point fit inside the \(6a\)-ball about each of those centers. Each small ball contains at least \(1/C_2\) of the union's size, proving the color bound. The extra weight is zero at all dense points. The sum of weights is at least \(1/2\), by considering whether the largest tent value is above or below \(1/2\). The normalized average and its marginal transform thus have the pathwise estimate (RP7), using one \(O(\log s)\) factor for the number of active weights and one for the density. The separate coordinate choices are independent before rounding, which is exactly when the uniform marginal law is used.

All monitored cubes and auxiliary boxes are chosen from the same deterministic grid. When the lower corner of a closed \(r\)-cube is rounded down by less than \(\ell\) per coordinate, even its upper faces lie strictly below the upper faces of the enclosing half-open \((r+\ell)\)-cube. Disjoint dyadic interval decomposition uses at most two maximal intervals of each length, and a point belongs to at most one interval at each length. Taking products yields the two bounds \((2m+2)^k\) and \((m+1)^k\), respectively. Duplicate auxiliary boxes must be kept only once, as RP specifies.

For a batch \(\mathcal Z\) with earlier choices fixed, denote its seeds by \(t_z\). For every auxiliary box \(D\) the conditional mean has the form
\[
 c_D+\sum_{z\in\mathcal Z} a_{z,D}(t_z),\qquad
 a_{z,D}(t)=\sum_{x:\theta_z(x)>0}
     \Pr_{\rm future}\{ f(x)+R U(x)\in D\mid t_z=t\}.
\]
Here this notation means integration over the as yet unchosen seeds at the indicated fixed input. It defines the functions at every possible seed argument, avoiding any exceptional-value issue in conditioning. No site sees two seeds from the same batch. Linearity holds even for sites whose future random seeds overlap.

The sum of the coordinates of each nonnegative \(a_z(t)\) is bounded by \((m+1)^k V_*\), using the **global** box membership count. Rounding therefore changes each auxiliary-box expectation by at most \(2(m+1)^k V_*+1\) per batch. After the \(O(\log s)\) batches the total change per monitored cube, divided by \(\delta M\), is at most
\[
       C (\log s)^{2k+1}s^{1+\eta-q}=o(1).
\]
Here \(M\ge2^{-k}R^k\), \(m=O(\log s)\), and \(V_*\to\infty\). All choices are deterministic at this point. No favorable event involving the remaining random field has been conditioned upon.

## 3. Residual concentration, local lemma and the endpoint in RP2

The remaining random vertices have \(V_x(10H')<V_*/s^2\). Joining vertices within \(4H'\) gives a conflict graph with a coloring by at most \(\max(1,\lceil V_*/s^2\rceil)\) colors. Within a color the seed sets are pairwise disjoint, hence jointly independent. Deterministic terms can be included without affecting this. With \(u=\delta/2\) the exponential moment estimate of RP gives the exponent bound from
\[
          -(1+3\delta)u+(e^u-1)(1+\delta)
                 \le -2\delta u+(1+\delta)u^2
                 \le-\delta^2/2
\]
for \(0<\delta\le1\). Thus the probability exponent in (RP10) is at least \(c s^{q-2\eta}\).
 
The candidate sets of the events need not be disjoint. Every event has \(O(A R^k)\) candidate vertices. Each can share a residual seed with at most \(V_*\) vertices. Each such vertex can affect only \(O(\delta^{-k})\) monitored cubes because \(\ell\asymp\delta r\). The graph of seed-set intersections therefore has log degree \(O(s)\). Nonneighbor events jointly depend on no seed of the given event. The symmetric local lemma applies since \(q-2\eta>1\), uniformly in the preceding map and the finite domain. The summable cap factors and the residue coding then give the stated placement.

The endpoint proof in RP Section 6 also passes. Since \(3a/8<a/2\), failure of (RP12) at successive radii more than doubles the previous deficit plus one. The last radius has \(a/2\ge10H'\), so a dense point cannot fail throughout. For the given upper deficit stratum \(u\), centers within \(2.4a\) of a center \(z\) have disjoint \(a/2\)-balls of size at least \(V_*e^{-2u-3}\) inside \(B_Y(z,3a)\) of size at most \(V_*e^{-u}\). This uses a ball about **the specified center**. The hypotheses ensure at most \(Ce^u\) batches, each seed affecting at most \(V_*e^{-u}\) sites. The random maximum is active only for distance at most \(1.2a_z\), and the interpolating weight vanishes where it is undefined. Hence the discrepancy sum is \(O(V_* (\log s)^{2k+1}(1+\log\log s))\), and the residual probability exponent \(c s(\log s)^{a_0-2-2\epsilon}\) beats \(O(s)\). The summable edge costs follow from Section 1 here. This verifies the condition \(c>7k+2\) in RP2.

## 4. A smooth counting function for the refinement

We now prove AP. Let \(K\) be the density of \(\sum_{i\ge0}2^{-i}U_i\) for independent uniforms on \([0,1]\). It is supported on \([0,2]\), bounded by one, twice continuously differentiable with bounded derivatives, and strictly positive on \([1/2,3/2]\). Indeed the convolution of the first four interval densities is a compactly supported \(C^2\) piecewise cubic, positive on the interior of its support \([0,15/8]\). The remaining probability is supported on \([0,1/8]\). The bound one follows from the first density. Write \(\Phi(z)=\prod_{i=1}^k K(z_i)\). Use the new density cap
\[
        D_R(f)=\sup_v R^{-k}\sum_{x\in Y}
                       \Phi((v-f(x))/R).
\]
If \(D_R(f)\le A\), every closed cube of side \(R\) contains at most \(C_k A R^k\) values counted with multiplicity. Choose \(v\) so that the tested cube maps into \([1/2,3/2]^k\) under \(y\mapsto(v-y)/R\).

At a step \(R\to r=R/2\), let \(U(x)\) have the uniform unit-cube marginal. Then the identity in distribution of a copy of the defining series with a uniform plus half an independent copy gives
\[
 \mathbb E\,\Phi((v-f(x)-R U(x))/r)
       =2^{-k}\Phi((v-f(x))/R).
       \tag{AP2}
\]
The convolution has continuous density, so the equality holds at every \(v\). Consequently the expected new weighted count at any translate is at most \(A r^k\). To use (RP4) without a power of the number of grid levels, we need a common finite coefficient vector.

**Lemma AP1.** Fix a finite collection of possible compact ranges for \(\zeta\in\mathbb R^k\), and monitor \(t\in 2^{-m}\mathbb Z^k\), where \(m\ge1\) is an integer. There are finite vectors \(c(\zeta)\) and \(h(t)\) such that
\[
       \Phi(t-\zeta)=\langle c(\zeta),h(t)\rangle,\qquad
       \sup_\zeta\|c(\zeta)\|_1+\sup_t\|h(t)\|_1\le C_k
       \tag{AP3}
\]
with a bound independent of \(m\) and of the compact ranges. The vector dimension may depend on both.

**Proof.** In one dimension use tents \(H_{jl}(t)=(1-|2^jt-l|)_+\), at every integer \(l\) for \(j=0\) and only odd \(l\) for \(1\le j\le m\). The coefficients for \(K(t-z)\) are
\[
 \begin{split}
       a_{0l}(z)&=K(l-z),\\
       a_{jl}(z)&=K(2^{-j}l-z)
          -\tfrac12\big[K(2^{-j}(l-1)-z)+K(2^{-j}(l+1)-z)\big].
 \end{split}
\]
These are successive increments of piecewise linear interpolation, giving exact values on the monitored grid after level \(m\). For fixed \(z\) at most \(C2^j\) coefficients at level \(j\) are nonzero, each of size \(O(2^{-2j})\) by the second derivative bound, including level zero with a larger constant.

Take \(c_{jl}(z)=2^{j/2}a_{jl}(z)\) and \(h_{jl}(t)=2^{-j/2}H_{jl}(t)\). Their absolute sums are bounded by fixed multiples of \(\sum_{j\ge0}2^{-j/2}\), using at most two active tents per level at \(t\). Keep all indices needed anywhere on the compact ranges, a finite list by compact support. Tensoring these lists coordinatewise proves the assertion. \(\square\)

## 5. Deficit classes and a single maximum field

Choose constants \(\epsilon,\eta>0\) and \(1/2<\theta<1\), with \(\epsilon<1\), so that for
\[
    D=5+2\epsilon,\qquad p=\frac{\log D}{\log(1/\theta)},
    \qquad q=B-k(2+\eta+p)
\]
we have \(q>1+2\eta\). This is possible by (AP1). For integer \(s\) sufficiently large put
\[
 R=2^s,\quad r=R/2,\quad L=\log s,\quad
 H_0=R s L^{2+\eta},\quad
 \delta=(s L^{1+\eta})^{-1},\quad
 J=\left\lceil\frac{\log(3L)}{\log(1/\theta)}\right\rceil .
\]
Let \(a_i=D^iH_0\) for \(0\le i\le J+1\). Since \(a_{J+1}\le C H_0 L^p\), (AP1) yields
\[
             V_x(a_{J+1})\le V_*:=C_1 R^k/(s L^q)
                   \qquad(x\in Y)
             \tag{AP4}
\]
with \(C_1\) fixed independently of \(s,Y\).

Call \(x\) dense if \(V_x(H_0)\ge V_*/s^3\). Define \(m_i(x)=\log(V_*/V_x(a_i))\). At a dense point \(m_0\le3L\), so at some \(0\le i\le J\) we have either \(m_i\le1\) or \(m_{i+1}\ge\theta m_i\). Otherwise \(m_J<3L\theta^J\le1\). Choose the first such \(i\) at each dense point and classify it by this \(i\) and \(l=\lfloor m_i\rfloor\). Then
\[
 V_x(a_i)\ge V_* e^{-l-1},\qquad
 V_x(D a_i)\le e^\theta V_* e^{-\theta l}.
 \tag{AP5}
\]

In each class choose a maximal strictly \(2a_i\)-separated net of its points. Every dense point lies within \(2a_i\) of a chosen center in its class. At a center \(z\), the centers of the same class within distance \((4+2\epsilon)a_i\) have disjoint \(a_i\)-balls contained in \(B_Y(z,D a_i)\). By (AP5) their number is at most \(C e^{(1-\theta)l}\). Color this conflict graph. The centers of one color form one batch, and their closed \((2+\epsilon)a_i\)-balls are disjoint. Each such ball contains at most \(e^\theta V_*e^{-\theta l}\) sites. The total number of batches over all classes is at most
\[
        C(J+1)\sum_{0\le l\le3L} e^{(1-\theta)l}\le s^3
\]
for all sufficiently large \(s\).

Write \(a_z=a_i\) for a center's radius, \(A_0=4L\), and choose a fixed \(c\ge3/\epsilon\). At each center \(z\) take an independent rate-one exponential \(T_z\) conditioned to lie in \([0,A_0]\). Take an independent uniform field \(U_*\) of RP1 at radius \(H_0/8\). Use the maximum
\[
 W(x)=\max\left\{U_*(x)-2c A_0-2,\quad
                    \max_z(T_z-c A_0 d(x,z)/a_z)\right\}.
             \tag{AP6}
\]
Omit the second term if there are no centers. At a dense point the nearby center gives a value at least \(-2cA_0\), so the separate field never enters. At every point \(W(x)\ge-2c A_0-2\). A center farther than \((2+\epsilon)a_z\) gives strictly less than this lower bound for all sufficiently large \(s\), because \(c\epsilon\ge3\). Thus a vertex sees at most one seed of each batch. In particular only \(s^3\) center terms need be tested.

The density of \(W(x)\) is at most three. In the derivative of the product distribution functions, the truncated exponential exceedance terms contribute at most one, their constant offsets at most \(s^3/(e^{A_0}-1)\le1\), and the separate translated uniform contributes at most one. Use the unconditional marginal distribution function of \(W(x)\) to get a uniform variable, and independent copies for the \(k\) coordinates of \(U(x)\). A center's \(k\) seeds are a single choice. For every assignment of all seeds the maximum bound, (RP2), and the distribution comparison in RP1 imply
\[
    \|R U(x)-R U(y)\|_\infty
       \le C\frac{L+\lambda_{H_0/8}(x)+\lambda_{H_0/8}(y)}
                    {s L^{2+\eta}}\,d(x,y).
       \tag{AP7}
\]
These costs have a uniform finite sum at every pair by (RP3) and the summability in Section 1. In particular the bound does not depend on the number of overlapping centers.

## 6. Rounding smooth counts and applying the local lemma

Suppose \(D_R(f)\le A\) for the density in Section 4, with \(A\ge1\) to be kept under a fixed finite cap. Monitor the points \(v=r t\) on the grid \(t\in2^{-m}\mathbb Z^k\) for \(m=\lceil\log_2(1/\delta)\rceil\). Only finitely many tests can be nonzero. For each point define
\[
          Z_v=\sum_{x\in Y}\Phi\left(\frac{v-f(x)-R U(x)}r\right),
             \qquad M=A r^k.
\]
Before rounding, (AP2) gives \(\mathbb E Z_v\le M\). Use (AP3) for \(\zeta=(f(x)+R U(x))/r\), taking as compact ranges all the possible positions \((f(x)+[0,R]^k)/r\) before fixing any seed.

Choose the batches successively, controlling the conditional sums of \(c(\zeta)\) rather than sharp box counts. Each site sees at most one seed of the batch. The conditional vector again splits into a constant and one summand per seed, with all later seeds integrated. By (AP3), the contribution of one center of class \((i,l)\) has \(\ell^1\)-norm at most \(C_k V_* e^{-\theta l}\) for every assignment of that seed. This estimate uses the triangle inequality for the signed interpolation coefficients before averaging. Rounding by (RP4) changes its whole batch sum by at most \(C'_k V_*e^{-\theta l}\) in the supremum norm, since \(V_* e^{-\theta l}\ge V_*/s^3\to\infty\). Reconstruction via \(h(t)\) costs a bounded factor simultaneously at every test. The total discrepancy over the batches is at most
\[
        C V_* \sum_{i=0}^J\sum_{l\ge0} e^{(1-2\theta)l}
            \le C' V_*(J+1) = o(\delta R^k)
        \tag{AP8}
\]
because \(\theta>1/2\) and \(q>1+2\eta\). This proves the mean bound \(\mu_v\le(1+\delta)M\) after all center seeds are fixed.

Only sparse vertices may still be random. By the use of RP1 at \(H_0/8\), the residual dependence radius is at most \(H_0/4\), while the sparse count bound is at \(H_0\). Color the graph of random vertices joined within \(H_0/2\) with \(B_*=\max(1,\lceil V_*/s^3\rceil)\) colors. The summands of \(Z_v\) belong to \([0,1]\). For \(u>0\), \(e^{u y}\le 1+(e^u-1)y\) for \(0\le y\le1\), so the Hölder and exponential moment estimate of Section 3 applies unchanged. We obtain
\[
     \Pr\{Z_v>(1+3\delta)M\}
      \le \exp(-c'\delta^2 M/B_*)
      \le \exp\big(-c'' s^2 L^{q-2-2\eta}\big).
      \tag{AP9}
\]
An event has \(O(A R^k)\) possible contributing sites by the cube-counting consequence of the old smooth cap. Indeed the kernel is supported in \([0,2]^k\), so the old positions of those sites lie in \(v-[0,R+2r]^k\). A candidate can share a residual seed with at most \(V_*\) vertices, and each vertex may contribute at only \(O(\delta^{-k})\) monitored points. The logarithm of the dependency degree plus one is therefore \(O(s)\). All center seeds are fixed, and events with no common residual seeds have the required joint independence. Since \(s^2 L^{q-2-2\eta}\) dominates \(s\), the local lemma gives one choice meeting all the tests.

## 7. From the tests to one placement

For any translate \(v\) take a grid point \(v'\) at maximum distance at most \(r\delta\). The summands at these two points differ by at most \(C_k\delta\) by Lipschitz continuity of \(\Phi\). Only \(O(A R^k)\) sites can contribute at either point, again by the old smooth cap and the bounded support. Consequently
\[
          D_r(f+R U)\le A(1+C_k'\delta).
\]
Use the fixed cap \(\overline A=\prod_{s\ge 3}(1+C_k'/(s(\log s)^{1+\eta}))<\infty\) throughout. The constant \(C_k'\) here comes only from the factor three in the test threshold, the fixed kernel, and the ratio \(R/r=2\), independently of the cap. At a large enough initial dyadic radius the constant map has smooth cap at most one because \(\Phi\le1\). Descend to a fixed bottom level, using (AP7) to bound every pair's total displacement cost. The bottom smooth cap bounds the occupancy of every bottom cube by a uniform constant. The integer residue assignment and rooted diagonal subsequence of RP Section 4 now give an injective Lipschitz map of \(X\) as claimed. \(\square\)

In particular for \(k=14\) one may take any \(B>1+14(2+\log_2 5)\). This condition concerns the uniform growth of an already valid comparison. No corresponding support graph for the compact-error torus question is supplied by the argument.
