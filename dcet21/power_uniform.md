# One-scale placement with no inflation and a summability theorem

For a finite nonempty metric space \(Y\) write \(V_x(r)=|B_Y(x,r)|\), \(V(r)=\max_x V_x(r)\). Use maximum norm in the Euclidean target. Distances between distinct vertices will be at least one in the applications. Infinite distances between components are permitted.

**Main step (PU).** There is a fixed nonnegative compactly supported smooth function \(\Phi\), positive on a cube, with the following property. Put
\[
   D_R(f;D)=\sup_{v\in\mathbb R^n}R^{-n}
                    \sum_{x\in D}\Phi((v-f(x))/R).
\]
For every map \(f:Y\to\mathbb R^n\), subset \(D\subseteq Y\), and \(R,H>0\), one can find \(U:Y\to[0,1]^n\) with
\[
 \begin{split}
  \|U(x)-U(y)\|_\infty
     &\le C\,(\lambda_H(x)+\lambda_H(y))\,d(x,y)/H,\\
  D_{R/2}(f+RU;D)&\le D_R(f;D)+C_n\,V(20H)/R^n ,\\
  \lambda_H(x)&=1+\log\frac{V_x(20H)}{V_x(H/100)} .
 \end{split}                                                       \tag{PU1}
\]
The constants depend only on the target dimension. In particular there is **no inflation of \(H\)**, no iterated logarithm, and no condition relating \(H\) to \(R\).

The applications in Sections 5–7 include a summability theorem for arbitrary decreasing profiles, an anchored version and a finite quantitative bound. If \(V(r)\le Cr^n/L(r)^{n+1}\), where \(L\ge1\) is nondecreasing and \(\sum_i L(2^i)^{-1}<\infty\), bounded jumps and positive separation in \(n\) dimensions suffice. This applies also with arbitrary increases of \(L\) between levels. For an arbitrary finite \(N\)-point metric of minimum distance one, write \(\Delta=\sup_{r\ge1}V(r)^{1/n}/r\). The minimum jump-to-spacing ratio in the metric sense is at most \(C_n\Delta(1+\log N)^{1+1/n}\). In dimension one this gives bandwidth \(O(\Delta(1+\log N)^2)\) for finite graphs. We make no assertion of priority for any of these estimates.

The proof of PU refines [PW](power.md) and the two-stage maximum in [PWA](audit_power.md). The new point is a **fixed** pair of radii \(H,H/10\). At the larger radius a center with much mass has at most polynomially many competitors relative to its local log ratio, so a constant number of partitions with widened margins gives the small exceptional counts needed for rounding. If that local ball has little mass, the smaller radius can afford polynomially many partitions. After choosing the partitions the residual field is completely absent. The only local lemma is used to fix the partitions, independently of the target positions or caps.

## 1. Nets of two sizes

Let \(V_*=V(20H)\). For dyadic \(j=1,2,4,\ldots\) through the first at least \(1+\log V_*\), write \(E_j=\{x:\lambda_H(x)\le j\}\) and \(D_j=2+j\). In this section fix \(j\), abbreviating \(D_j\) by \(B\). Split \(E_j\) according to whether \(V_x(H)\ge V_*B^{-4}\) (large) or \(V_x(H)<V_*B^{-4}\) (small). In the large class let \(a=H\), in the small class let \(a=H/10\). In each nonempty class take a maximal strictly \(2a\)-separated net of centers. Every member of that class is within \(2a\) of its net.

The following two estimates are useful.
* In the large class the number of centers in any ball of radius \(12a\) is at most \(B^4\), since their disjoint \(a\)-balls are in a \(13H\)-ball and each has size at least \(V_*B^{-4}\). A large center affects at most \(V_*\) vertices within \(3a\).
* In the small class the number of centers in any ball of radius \(12a\) is at most \(e^j\). Indeed the union of their disjoint \(a\)-balls lies within \(25a\le20H\) of each center in this list. At each such center, by \(\lambda_H\le j\), its own \(a\)-ball contains at least \(e^{-j}\) times the size of that union. A small center affects at most \(V_*B^{-4}\) vertices within \(3a<H\).

These are separate bounds for the two nets. They are valid without any uniform degree or dimension bound on the metric space.

## 2. Deterministic margin functions

For a given net and its radius \(a\), choose independent scores \(T_z\) at its centers, exponential of rate \(\beta\) conditioned to lie in \([0,1/16]\). In the large class take \(\beta=512\log B\), in the small class \(\beta=512B\). Score a center \(z\) at \(x\) by \(s_z(x)=T_z-d(x,z)/a\). For a constant \(c>0\) to be chosen, put
\[
 \gamma=c\frac{\log B}{B},\qquad
 t_z(x)=\min\left(1,\gamma^{-1}
        [s_z(x)-\max\{-2.7,\max_{u\ne z}s_u(x)\}]_+\right).
\]
Empty maxima mean \(-\infty\), and centers at infinite distance have zero weight. Each \(t_z\) is \(2/(a\gamma)\)-Lipschitz, vanishes at distance \(\ge3a\), and within one partition at most one center has positive weight at a point.

At every vertex within \(2.4a\) of a center, the probability that some \(t_z=1\) is at least \(1-B^{-1/4}\) in the large class and at least \(1/(2B)\) in the small class. To prove it, restrict to centers within \(3a\), since only these can enter above the fixed floor with truncated scores. For the unconditioned exponential variables on this list, the probability of a winning margin \(\gamma\) is at least \(e^{-\beta\gamma}\). Condition on all scores except a possible winner. Increasing its required threshold, including competition from the floor, by \(\gamma\) decreases the exponential upper tail by a factor at most \(e^{\beta\gamma}\). Sum over disjoint winners. A winner above the floor always exists before this increase, because there is a center within \(2.4a\). The probability of any truncation violation on this list is at most \(B^{-28}\) or \(e^{j-32B}\), respectively. Subtract that bound and condition on no violation. Now choose \(c\le1/512\) so small that
\[
                   512c(\log B)^2/B\le B^{-1/4}/2
                            \quad(B\ge3).
\]
The probability estimates follow from \(1-e^{-z}\le z\) in the large class and \(e^{-512B\gamma}\ge B^{-1}\) in the small class.

Repeat the partitions \(h_1\) times in the large class, and \(h_2=\lceil h_1 B^2\rceil\) times in the small class, where \(h_1\) is a sufficiently large absolute integer. Write \(t_{z,h}\) for the resulting functions. All repetitions use independent scores. For each center \(z\) count points in \(B(z,2.4a)\) without a unit weight in any partition of this net. The expected counts are at most \(V_* B^{-h_1/4}\) and \(V_*B^{-4}e^{-h_1B/2}\), respectively. The event that this count exceeds the relevant bound
\[
       V_* B^{-8}\quad\text{or}\quad V_*B^{-4}e^{-3B}             \tag{PU2}
\]
depends only on scores within \(5.4a\) of \(z\). Two such events can therefore share scores only up to distance \(10.8a\). The net bounds from Section 1 give dependency degrees at most \(B^4\) and \(e^j\). Markov's inequality gives probability bounds \(B^{8-h_1/4}\) and \(e^{3B-h_1B/2}\), both meeting the symmetric local lemma for a single sufficiently large \(h_1\) (for instance \(128\)). The elementary local lemma proof in [RP §3.4](../dcet2/recognition_placement.md) applies. Fix partitions satisfying (PU2) everywhere for this net. Repeat separately for both classes and all thresholds.

## 3. Two uniform maximum fields

The fresh randomness in this section is independent across centers, repetitions, thresholds, stages and final target coordinates. Each scalar fresh exponential has rate one, truncated to the indicated interval. For each threshold retain only \(x\) within \(H/200\) of \(E_j\). Each such \(x\) has a center of one of the two nets within \(2.05a\) in that net's units.

First form the secondary field on this neighborhood,
\[
    W_{\mathrm{sec}}(x)=
      \max_{z}\{T_z-10A\, d(x,z)/a_z\},\qquad A=10B,\quad
                              T_z\in[0,A],
\]
with one seed per center and \(a_z\) the center's own radius. Its value is at least \(-20.5 A\). Centers at distance \(2.4a_z\) or more have no effect. There are at most \(B^4+e^j\le e^A-1\) possible centers. Its distribution function is 2-Lipschitz as in RP1. In detail, differentiating the product of the distribution functions gives a sum in which each positive density is the corresponding exceedance probability plus \(1/(e^A-1)\). The exceedance contributions sum to at most the probability of exactly one exceedance, and the offsets sum to at most one. This variable has a continuous law. Transform by its own distribution function to get a uniform variable \(U_{\rm sec}(x)\in[0,1]\). A variable with sample differences bounded by \(h\) between two points and marginal densities bounded by \(C\) has transformed differences at most \(2Ch\), by comparing the two distribution functions. Thus \(U_{\rm sec}\) has deterministic Lipschitz bound \(C B/H\) on the indicated neighborhood.

Next form the primary field there,
\[
 W_j(x)=\max\left\{ U_{\rm sec}(x)-5A'/2,\ 
                 \max_{z,h}\{T'_{z,h}-4A'(1-t_{z,h}(x))\}\right\},
          \qquad A'=C_0\log B,\quad T'_{z,h}\in[0,A'] .
\]
Choose \(C_0\) so that \(e^{A'}-1\ge h_1+h_2\) and \(A'>4\) for every \(B\ge3\). Zero weights cannot affect the maximum. At most \(h_1+h_2\) weights are positive and at a unit weight the secondary term cannot win. The same distribution estimate with the extra independent uniform gives a 3-Lipschitz distribution function. Its evaluation gives a uniform variable \(U_j(x)\). The pathwise Lipschitz bound for positive-weight terms before this last transform is at most \(C A'/(H\gamma)=C'B/H\), valid across boundaries as well since every \(t_{z,h}\) was defined everywhere. The same order bound holds for \(U_j\) itself.

Finally use collars about \(E_j\) with value one up to distance \(r_j=H(1-1/j)/200\) and zero from \(r_{2j}\) on, affine between. Use the zero function for empty sets. The final collar is one everywhere. Their consecutive differences \(w_j\), starting from zero, are nonnegative and sum to one. A positive collar forces the next collar to be one, so at most two consecutive differences are positive at a point. A positive difference ensures \(j\le2\lambda_H(x)\) and \(U_j(x)\) is defined. The sum of the absolute weight differences between \(x,y\) is at most \(C(\lambda_H(x)+\lambda_H(y))d(x,y)/H\), by summing dyadic collar slopes only through the largest index active at one endpoint. Apply these weights to the independent \(U_j\), interpreting a zero weight as no term. Bounding the differences of the active values with the minimum of the two weights and using the weight-difference estimate gives the same order Lipschitz bound for the resulting sum. Its density at each point is at most two by conditioning on all terms except one of weight at least \(1/2\). One more distribution transform gives a uniform random variable with the first bound of (PU1). Use \(n\) independent copies for \(U\), with the same deterministic nets and fixed partitions.


## 4. Bounded discrepancy independent of the number of thresholds

All seed choices below refer to Section 3. Nets, deterministic margins and marginal transform functions are fixed. Take \(\Phi\) from [AP §4](../dcet2/audit_placement.md), the product density of independent series \(\sum_{i\ge0}2^{-i} U_i\) of independent scalar uniforms. Its compact support, \(C^2\) regularity, positive lower bound on \([1/2,3/2]^n\) and scaling identity give
\[
   \mathbb E\sum_{x\in D}\Phi((v-f(x)-R U(x))/(R/2))
              \le (R/2)^n D_R(f;D).
\]
It is in fact smooth, since the density of the first \(m+2\) summands is \(C^m\) and convolution with the remainder preserves this regularity.

At any fixed dyadic mesh of test translates, apply the interpolation representation (AP3). At a vertex the vector of interpolation coefficients of its translated kernel has \(\ell^1\) norm at most \(C_n\). Reconstructing any mesh test from the sum of these vectors costs a factor at most \(C_n\) in supremum norm. The space of interpolation coefficients is finite, since only finitely many mesh points meet the possible ranges for all the finitely many vertices.

Process independent choices in batches so that every vertex depends on at most one choice in the current batch. A choice includes the \(n\) scalar seeds for the final target coordinates with the same indices. Conditional on the fixed earlier values, the conditional expectation vector after the batch choices is a constant plus a sum of vectors, each depending on just one choice, obtained by integrating all later seeds. This decomposition uses linearity even when some terms depend on overlapping future seed sets. For a choice affecting at most \(B'\) vertices, its summand has \(\ell^1\) norm at most \(C_n B'\). By the floating-variable bound [RP4](../dcet2/recognition_placement.md), select that batch so the change in conditional expected mesh counts is at most \(C_n' \max B'\), after reconstruction. If no vertex is affected the change is zero. The tolerance in RP4 can be absorbed into this bound when \(\max B'\ge1\).

At a single threshold the batch costs are as follows.

* For the primary choices of the large net, use one batch per repetition \(h\). The supports with positive margin are disjoint in each such batch. There are \(h_1\) batches of cost \(O_n(V_*)\).
* For the small net there are at most \(C B^2\) primary batches, each of cost \(O_n(V_* B^{-4})\).
* For the secondary choices color the centers of each net, declaring distances \(\le 4.8a\) to be conflicts. At most \(1+B^4\) colors suffice in the large net and \(1+e^j\) in the small one. Each color is a batch. A secondary choice at \(z\) can influence only \(B(z,2.4a)\) and only where its own net has no unit primary weight in any partition. The conditional support therefore obeys (PU2) for **every** assignment of the other seeds. Thus the costs are \(O_n(V_* B^{-8})\) and \(O_n(V_* B^{-4}e^{-3B})\) per batch, respectively.

The first family of \(h_1\) primary batches can be processed simultaneously across all even dyadic indices \(\log_2 j\), then all odd ones, because at a vertex only consecutive thresholds can occur. The remaining costs can be added directly over the thresholds. The series
\[
       \sum_{j=1,2,4,\ldots}
          \big(B^{-2}+B^{-4}+B^{-4}e^{-2B}\big),
                            \qquad B=2+j ,
\]
is bounded by an absolute constant. This gives aggregate discrepancy at most \(C_n V_*\) independently of the mesh. There are no remaining random choices.

Let the dyadic mesh tend to zero and take a convergent subsequence of the vectors \(U(x)\) for this finite set of vertices. The pathwise bound and continuity of the count functions yield the same estimate at every translate. Equivalently take limits on the dense set of all dyadic translates and then use continuity. Division by \((R/2)^n\) proves (PU1). \(\square\)

## 5. A block summability theorem for arbitrary growth profiles

**Theorem PU2.** Let \(\Psi:[1,\infty)\to[1,\infty)\) be nondecreasing and assume
\[
     \sum_{h\ge0}\left(
       2^{hn}\sum_{2^h\le i<2^{h+1}}
                         \frac{\Psi(2^i)}{2^{in}}\right)^{1/(n+1)}
                              <\infty .                           \tag{PU3}
\]
If \(V_X(r)\le A\Psi(r)\), an arbitrary countable metric space with minimum nonzero distance one admits a bounded-occupancy Lipschitz map to \(\mathbb Z^n\), and hence an injective Lipschitz map. In the anchored version assume only the two hypotheses of [PW](power.md), with this \(\Psi\), and obtain the same real map conclusion with arbitrarily small Lipschitz constant of the correction and arbitrarily small relative displacement. The integer conclusion with displacement at most half the height follows as well. Only the small-relative-displacement assertion is made for a general irregular profile, without an additional rate.

Take \(H_i=2^i,\ M_i=K H_i\), with \(K=100A\) for \(A\ge2\), and write
\[
       z_i=\Psi(2^i)/2^{in},\qquad I_h=\{2^h,\dots,2^{h+1}-1\},\qquad
       u_i=\left(2^{-h}\sum_{j\in I_h}z_j\right)^{1/(n+1)}
                   \quad(i\in I_h).
\]
Take \(u_0=z_0^{1/(n+1)}\) and \(b_i=\sum_{j\ge0}2^{-|i-j|/4}u_j\). The sequence \(b_i\) is positive and summable, dominates \(u_i\), and the ratios \(b_{i+1}/b_i\) lie in \([2^{-1/4},2^{1/4}]\). Fix an integer \(d\ge1\) with \(2^d\ge K+20\). The raw target scales \(P_i=2^i b_{i+d}\) grow by factors between \(2^{3/4}\) and \(2^{5/4}\). For each large integer \(s\) let \(i_s\) be the smallest \(i\ge0\) with \(P_i\ge2^s\). Thus
\[
      2^s\le 2^{i_s} b_{i_s+d}\le 2^{5/4} 2^s .
\]
The nondecreasing list \(i_s\) can have repetitions of multiplicity at most two. Its increments are bounded by two. At target scale \(R_s=2^s\) use source radius \(H_s'=2^{i_s}\) and admission height \(M_s'=K H_s'\).

### Finite sets and the density cap

For the anchored case, work on a finite set \(Y\) with ambient distances. Start above twice its largest height with the seed map, and descend as in PA. Define
\[
 D_s=\{x\in Y:m(x)\ge M_s'\},\quad
 Y_s=\{x\in Y:m(x)\ge M_s'/4\}.
\]
Apply PU to the metric on \(Y_s\), the restriction of the current map \(f_s\), and \(D_s\), then put
\[
 f_{s-1}(x)=f_s(x)+R_s\omega_s(x)U_s(x),\qquad
 \omega_s(x)=\min\{1,(2m(x)/M_s'-1)_+\}.
\]
Zero weights require no variable. If \(Y_s\) is empty no change is necessary. Every \(x\in Y_s\) satisfies \(m(x)\ge 20 A H_s'\). Ball counts on this restricted set through \(20H_s'\) are at most \(A\Psi(2^{i_s+d})\). Thus (PU1) adds at most
\[
         C_n A \frac{\Psi(2^{i_s+d})}{R_s^n}
                 \le C_{n,A}\, z_{i_s+d}/b_{i_s+d}^n                           \tag{PU4}
\]
to the cap on \(D_s\). The sum of \(z_i/b_i^n\) over \(I_h\) is at most \(2^h u_{2^h}\), and each index occurs at most twice.

Newly admitted vertices have \(M_{s-1}'\le m(x)<M_s'\). If the two levels agree there are none. At earlier levels they have moved only if the admission height equaled \(M_s'\), since each strict increase at least doubles it. Thus at most one earlier move occurred, of size at most \(2R_s\). At this step the additional displacement is at most \(R_s\). The possible seed positions for a new test therefore lie in a cube of side at most \(8R_s\), which is eventually less than \(M_{s-1}'\) since \(b_i\to0\) and \(M_s'/M_{s-1}'\le4\). The dyadic annulus bound, used at most twice, counts at most \(2A\Psi(M_s')\) such vertices. The extra cap cost is again bounded as in (PU4). These two errors are summable, uniformly in \(Y\).

For an unanchored finite set take \(D_s=Y_s=Y\), \(f_S=0\) at \(2^{Sn}\ge |Y|\), and \(\omega_s=1\). There are no new vertices. At any fixed large bottom scale the density bound on the admitted vertices controls their occupancy of unit cubes. In the anchored construction all vertices of height below \(M_{s_0}'\) stayed fixed unless a repeated admission scale \(M_{s_0}'\) also occurs at the preceding step \(s_0+1\). Those exceptional low vertices moved by at most \(2^{s_0+1}\). The annulus count over bounded heights provides uniform occupancy for both, using finitely many unit seed cubes.

### Lipschitz cost


At a moving vertex \(x\) the whole \(20H_s'\)-ball in \(Y\) belongs to \(Y_s\), by the buffer and the height slope. Thus the \(\lambda_{H_s'}\) in PU uses the fixed metric set \(Y\). At one endpoint of any pair with at least one moving vertex the relevant coefficient is \(R_s/H_s'\le b_{i_s+d}\). When one endpoint is inactive only the taper slope is needed. As \(i\) grows, the intervals \([2^i/100,20\cdot 2^i]\) overlap a bounded number of times. By (PU3) the volumes at the largest moving \(i\) are at most \(C2^{in}\). Thus for every fixed \(x\), the partial sums of its local costs \(\lambda_{2^i}(x)\) through moving indices \(i\le j\) are at most \(C'(1+j)\), uniformly over all choices of \(Y\).

For the block-constant sequence \(u\) above, every shift \(q\in\mathbb Z\) satisfies
\[
 \sum_{h\ge0}2^h\sup_{i\in I_h}u_{i+q}
                 \le C(1+|q|)\sum_{j\ge0}u_j ,
\]
using zero outside the range. Indeed blocks with \(2^h\le2|q|\) cost at most \(4|q|\sup_j u_j\). In larger blocks a shifted index belongs to one of \(I_{h-1},I_h,I_{h+1}\) with the convention \(I_{-1}=\{0\}\). Summing against the exponential shift weights proves the finite bound
\[
             \sum_{h\ge0}2^h\sup_{i\in I_h} b_{i+d}<\infty .
\]
It follows that the total Lipschitz bound in PU, including the height taper, is finite and has arbitrarily small tail. For anchored displacement at one vertex only scales \(M_s'<2m(x)\) contribute, so the geometric sum of the displacements is \(o(m(x))\) uniformly as \(m(x)\to\infty\). A sufficiently large bottom scale makes relative displacement and correction slope as small as requested. The compactness and rounding conclusions now follow as in PW. This proves PU2. \(\square\)

In particular a nondecreasing \(L(r)\ge1\) with \(\sum_i L(2^i)^{-1}<\infty\) gives (PU3) when \(\Psi(r)=r^n/L(r)^{n+1}\) is nondecreasing. Indeed the cost of \(I_h\) is at most \(2^h/L(2^{2^h})\), bounded by twice the preceding block sum. If this \(\Psi\) can decrease, replace it by the running maximum from radius one, adding a constant to make the bound at least one. To verify (PU3) in this case, write \(t_j=1/L(2^j)\). For each \(i\) the new \(z_i\) is at most
\[
             C_n\left(2^{-in}+
                     \sum_{0\le j\le i}2^{-n(i-j)}t_j^{n+1}\right)
                   \le C_n'(2^{-in/2}+t_{\lfloor i/2\rfloor}^{n+1}).
\]
The same dyadic grouping proves the claim. For \(L(r)=\ell_1(r)\cdots\ell_a(r)\ell_{a+1}(r)^{1+\epsilon}\) this recovers every profile of [PWA](audit_power.md). The statement permits further profiles without restricting the number of nested logarithms.

## 6. A finite quantitative form

**Theorem PU3.** Let \((Y,d)\) be an \(N\)-point metric space with minimum nonzero distance one, and
\[
             \Delta=\sup_{r\ge1} V(r)^{1/n}/r,\qquad t=1+\log N .
\]
There is a map into \(\mathbb Z^n\) with no repeated values and Lipschitz constant \(C_n\Delta\, t^{1+1/n}\).

**Proof.** Descend from \(R=2^s\ge N^{1/n}\) with the constant map and initial density cap at most one. At each step set \(H=R/(\Delta\,t^{1/n})\). Stop when \(R\) is first below \(2\Delta\,t^{1/n}\). If the top radius already lies below that threshold take the constant map there, choosing the least dyadic top radius. All tested \(H\) are at least one. Each cap increment in (PU1) is at most \(C_n/t\), since \(V(20H)\le(20H\Delta)^n\). There are \(O(t)\) steps. The final cap is bounded absolutely in terms of \(n\). The sum of local costs \(\lambda_H(x)\) at each vertex is \(O(t)\), by bounded overlap and total log growth at most \(\log N\). Thus the Lipschitz constant of the map is \(O_n(\Delta t^{1+1/n})\).

At the bottom radius \(R_0\le 2\Delta t^{1/n}\), each half-open grid cube of side \(R_0\) contains at most \(C_n R_0^n\) values. Allocate an integer cube of side \(\lceil C'_n R_0\rceil\) to each of those grid cubes and assign occupants injectively. This changes the Lipschitz bound by at most a dimension-dependent multiplicative constant and an additive \(O_n(R_0)\), proving PU3. \(\square\)

For a connected \(N\)-vertex graph the \(n=1\) bound gives a linear layout of bandwidth \(O(\Delta(1+\log N)^2)\), by deleting unused integer positions. This is a finite-diameter consequence of the same one-scale lemma. The [question surveyed by Linial, Open Problem 2](https://arxiv.org/pdf/math/0304466#page=9) asks for one power of \(\log N\) in place of two. No present-day status claim about that question is made here.

## 7. What the one-scale bound does and does not prove

For a finite graph of uniform volume \(C(1+r)^n/\ell_1(r)^b\), a sharper finite estimate follows in the range \(0\le b\le n+1\). Write
\[
         T_N=1+\sum_{j=1}^{\lceil \log_2(2N)\rceil} j^{-b/(n+1)} .
\]
There is a separated integer map with jump at most \(C' T_N^{1+1/n}\). To see this use target radius \(R=2^s\) starting at the least dyadic value at least \(N^{1/n}\), and use \(H=R\,s^{b/(n+1)}\) down to a fixed bottom scale. The density increments are \(O(s^{-b/(n+1)})\), since \(\log H\asymp s\). The total pairwise Lipschitz bound is \(O(T_N)\) by the same log-volume telescoping and partial summation against \(s^{-b/(n+1)}\). Use the bottom residue boxes of PU3 with \(O(T_N)\) points per original fixed cube, for a factor \(O(T_N^{1/n})\). When \(b=n+1\) the resulting jump bound is \(O((1+\log\log(3N))^{1+1/n})\).

These estimates leave a specific question. A bound \(V(r)=O(r^n/\log^b r)\) with \(n\le b\le n+1\) does not ensure (PU3). The estimates above neither prove nor disprove a uniform placement in this regime. The subdivided expander obstruction itself admits a bounded-jump placement already at \(b=n\), by [PRL](power_routing.md). Whether other graph families have a larger obstruction is not settled here.
