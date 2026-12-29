# Sharp radial order for general polynomial profiles and a DCET application

## 1. A radial analogue of the additive density lemma

Use the notation of [ES](placement_shells.md). The target dimension \(n\ge1\) is a positive integer, and we work on a finite or countable metric space \(X\) of minimum nonzero distance one. Let \(m:X\to[1,\infty)\) be 1-Lipschitz with finite sublevel sets. Write \(V(r)=\sup_x |B(x,r)|\). Take a nondecreasing function \(P:[1,\infty)\to[1,\infty)\) tending to infinity, Lipschitz on this interval, and satisfying \(P(2t)\le C_0 P(t)\). Assume
\[
              \#\{x:m(x)\le t\}\le C_0 P(t)^n.                 \tag{ER1}
\]
If \(X\) admits radii \(H_i\ge1\) at all sufficiently large target levels \(R_i=2^i\), with
\[
 \sum_i V(20H_i)R_i^{-n}<\infty,\qquad
 \sup_x\sum_i\frac{R_i}{H_i}
        \left(1+\log\frac{|B(x,20H_i)|}{|B(x,H_i/100)|}\right)<\infty,
                                                                 \tag{ER2}
\]
then there is an injective Lipschitz map \(p:X\to\mathbb Z^n\) with
\[
                         |p(x)|_\infty\asymp P(m(x)).
                                                                 \tag{ER3}
\]
When \(m=1+d(o,\cdot)\) this controls all images in balls about one root. If \(|B(o,t)|\asymp P(t)^n\) and \(P(2t)\lesssim P(t)\), then the order of this uniform **radius from the origin** is optimal by packing. Distinct labels of a realization need no point map to the continuum.

**Proof.** Use the seed \(f(x)=10P(m(x))e_1\). Give index \(s(x)\) to points with \(2^{s-1}\le P(m(x))<2^s\). By monotonicity and (ER1) there are at most \(C_0 2^{ns}\) points of index \(s\). In fact there is a finite largest height for the relevant finite set, or one can bound the count on every finite subset before taking a supremum.

Run the cap test with the displacement variables of [PU](../dcet21/power_uniform.md) using source radius \(H_i\) on a finite ambient enlargement containing the full balls through \(20H_i\) at the tested vertices. At each step descend \(R_i\to R_{i-1}\), and multiply the displacement by \(\omega_i(x)=\min(1,(2P(m(x))/R_i-1)_+)\). Test only the points \(P(m(x))\ge R_i\), separating the two parity classes of shell indices in the cap. This is one simultaneous application of the PU proof with the direct sum of coefficient spaces for the two classes. Each tested vertex contributes to just one of the two vectors and hence has unchanged \(\ell^1\) bound per seed. The discrepancy charge remains \(O_n(V(20H_i)/R_i^n)\). Start above the maximum index on the finite set.

A newly admitted point has received displacement at most \(R_i\). It is in shell \(i\). At every later time the accumulated displacement is at most \(2R_i\). The first coordinates of previously admitted points of the same parity exceed those of all new arrivals by more than \(2R_{i-1}\), by the factor ten in the seed. Each test on this parity therefore receives an old contribution or a new contribution. The new one has normalized size at most \(2^n C_0\). The recursion takes the maximum of this bound and the old cap plus the discrepancy. This explains why (ER1) can have its full packing order without any summation between distinct height ranges.

The displacement slope contribution on pairs using the same taper is controlled by (ER2). The sum of the terms from changing taper weights is at most \(2|P(m(x))-P(m(y))|\), because \(R_i\omega_i\) is piecewise affine in \(P(m)\) with slope two on \([R_{i-1},R_i]\) and zero elsewhere. The transition intervals have disjoint interiors. This estimate works on arbitrary pairs. At a fixed bottom level the finite set of lower-height sites is harmless. The cap gives bounded occupancy, and the seed gives (ER3), after unit-cube residue coding and, if necessary, adding a constant to the first integer coordinate. Take the diagonal limit over finite subsets using the radius bound. This proves the claim. \(\square\)

## 2. The sharpest radius law permitted by the earlier uniform criterion

Write \(V=V_X\) for an infinite connected graph. If \(V\) satisfies [PU3](../dcet21/power_uniform.md), then there is an injective Lipschitz map into \(\mathbb Z^n\) with
\[
                        |p(x)|_\infty\le C V(1+d(o,x))^{1/n}
                                                                  \tag{ER4}
\]
when the volume has bounded doubling ratio and \(V(t)^{1/n}/t\) is nonincreasing up to fixed constants. The same assertion holds with any such dominating profile in the right-hand side. Indeed the criterion supplies (ER2). Let \(p_0(t)=\sup_{u\ge t} V(u)^{1/n}/u\). It is nonincreasing, bounded, and \(P(t)=t p_0(t)\) is nondecreasing by monotonicity of volume. For \(r\ge t\), \(0\le P(r)-P(t)\le(r-t)p_0(t)\). The assumptions give \(P(t)\asymp V(t)^{1/n}\). For \(m=1+d(o,\cdot)\), condition (ER1) follows. The universal power case \(V(t)=O(t^p)\), \(p<n\), takes \(P(t)=t^{p/n}\). The condition also includes
\[
             V(t)=O\left(\frac{t^n}{\log(2+t)^{b}}\right),
                   \qquad b>n+1 .
\]
For this case use \(P(t)\asymp t/\log(2+t)^{b/n}\), making it increasing also at the bounded initial radii. The resulting \(O(t/\log(2+t)^{b/n})\) placement radius attains the volume bound for classes with a matching rooted lower estimate.

In fact the uniform profile may be replaced in (ER4) by **a Lipschitz majorant of the rooted volume root alone**, with no doubling assumption on the latter, by working in the original unweighted graph with a different scalar seed. The optimal envelope that must still majorize the full radial count is
\[
               P(t)=\sup_{u\ge1}
                     \left(V_o(u)^{1/n}-L(u-t)_+\right),
             \qquad V_o(u)=|B(o,u)|,\quad L>0 .
\]
Choose \(L\) sufficiently large for finiteness, using the polynomial upper bound of degree \(n\). This is the least nondecreasing \(L\)-Lipschitz majorant of the rooted volume root, by comparison at each \(u\). The argument in Section 1 never used \(P(2t)\le C_0P(t)\) except in comparing optimal orders, so the same proof applies. A radius bound at \(1+d(o,x)\) follows. If the rooted counts alone have a regularly varying upper bound of smaller order than the uniform counts, this can improve the prescribed radial scale. The exact lower bound is for an envelope of images of balls, taking account of future radii and the jump cap. Specifically, an integer placement of jump \(\le J\) has
\[
  1+\max_{x\in B(o,t)}|p(x)-p(o)|_\infty
        \ \ge\ \tfrac12\sup_{u\ge1}
                    \big(V_o(u)^{1/n}-2J(u-t)_+\big)-J
\]
by packing and moving each site in \(B(o,u)\) onto a shortest path to \(o\) until within \(B(o,t)\), using at most \((u-t)_++1\) edges. This explains the majorant and the unavoidable dependence on the choice of jump bound.

## 3. A criterion for exact equivalence

Use the high-rank regime and the signed local equations of [F](../dcet2/lead_frame.md), with positive unit vector, domination and gap. A witness on a connected bounded-degree graph whose uniform volumes satisfy (ER2) can have its signed matrices placed with the same finite jump property in \(n\) Euclidean dimensions. All edge equations and order inequalities are unchanged. A positive realization obtained by the bounded local splitting in [F](../dcet2/lead_frame.md) therefore has the same upper radial law in (ER3) up to constants for the original graph's height assignment. Indeed the split uses a bounded number of outcomes per vertex, and the new positive steps over a fixed compact part of the late ray have propagation bounded by a fixed power of the original support. Assign the split sites to finite blocks as in F. The earlier scalar test [US](../dcet21/unbounded_signed.md) additionally uses replication in its sufficiency proof. The radial bound on the unreplicated test graph need not hold for the resulting full support. Conversely every separated realization controls the cardinality of a support ball of radius \(t\) by a constant times the \(n\)-th power of its maximal radius in spacing units.

For an existing positive realization at prescribed times, no signed conversion is needed. At \(p<n\), if its actual support has uniform growth \(O(t^p)\), the same realization admits separation \(a\) and a joint upper radius \(C a(1+t)^{p/n}\) from a chosen root. This is sharp on supports with a matching lower bound at the root. The condition on the existing support cannot be replaced by the mere knowledge that the infimum over all supports is \(p\), without either an attained profile or a further approximation argument.
