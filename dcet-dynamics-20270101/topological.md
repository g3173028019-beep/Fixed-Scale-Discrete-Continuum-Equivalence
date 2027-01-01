# Optimizing a Lipschitz metric by exact contacts

## 1. The question and the scope here

For a continuous self-map \(T\) of a compact metrizable \(X\), let \(h=h_{\rm top}(T)\) in nats. Samuel and Zuzana Roth study
\[
 \operatorname{HausLip}(X,T)=
     \inf_\rho \dim_H(X,\rho)\,\log^+\operatorname{Lip}_\rho(T),
\]
over compatible metrics, discarding metrics of infinite Hausdorff dimension or infinite Lipschitz constant. They recall the lower bound \(h\) and prove equality for linear tori and positively expansive maps. Their [preprint, §§1–2](https://arxiv.org/pdf/1807.01196) also treats finite-alphabet subshifts and asks about general interval maps. The article appeared in [Studia Mathematica 250 (2020), 253–264](https://doi.org/10.4064/sm180705-2-11). A search by title, invariant name and the entropy–Lipschitz question found no later public resolution for the full classes below. That search is not an exhaustive priority check.

The first result gives an attaining metric for **every zero-dimensional compact system**. The second establishes an exact-contact lemma for **every light self-map** of a finite-dimensional compactum, including arbitrary finite-to-one maps. The third uses it to prove HausLip equality whenever the boundaries of all periodic fixed sets are zero-dimensional. The boundary condition is used only for repeated contacts. The subsequent [periodic smoothing argument](light.md) removes that condition, and [the sharper count](review-light.md) recovers the optimal dimension infimum. An independent extension at the end allows a finite amount of dimension loss in iterated preimages.

## 2. All zero-dimensional systems have attaining ultrametrics

**Theorem T1.** If \(\dim X=0\) and \(h<\infty\), then for every \(a>0\) there is a compatible ultrametric \(\rho_a\) with
\[
     \operatorname{Lip}_{\rho_a}(T)\le e^a,\qquad
     \dim_H(X,\rho_a)=\overline{\dim}_{\rm B}(X,\rho_a)=h/a.       \tag{T1}
\]
Here \(\dim X\) is covering dimension and \(\overline{\dim}_{\rm B}\) upper box dimension. In particular the infimum is attained, including at zero entropy.

Choose nested finite clopen partitions \(\mathcal P_j\) of mesh tending to zero in an initial metric. Write \(W_j(n)\) for the number of length-\(n\) names. Their exponential growth rate is at most \(h\). Choose strictly increasing integers \(b_j\to\infty\) so that \(W_j(n)\le e^{(h+1/j)n}\) for all \(n\ge b_j\). Put
\[
 \rho_a(x,y)=\sup_{j\ge1,\ k\ge0}
        e^{-a(b_j+k)}\,
        1_{\{\mathcal P_j(T^kx)\ne\mathcal P_j(T^ky)\}}.
\]
The supremum is ultrametric, separates points and is continuous since only finitely many terms matter at any positive resolution. Compactness gives compatibility. Shifting the time index gives the Lipschitz bound. At resolution \(e^{-an}\), take the largest \(j\) with \(b_j\le n\). Agreement of the first \(n\) symbols of \(\mathcal P_j\) suffices because all earlier partitions are coarser. This gives the asserted upper box bound. The entropy inequality gives the reverse Hausdorff bound. No finite generating partition or expansivity is needed.

## 3. Distinct contacts for light maps

A map is light if every point inverse has covering dimension at most zero, with the empty set assigned dimension \(-1\). Define
\[
       Y_T=\{y:\dim T^{-1}\{y\}>0\},\qquad
       E_T=\bigcup_{r\ge0}T^rY_T .
\]
We allow the following weakening of lightness:
\[
      E_T\text{ is contained in a countable union of compact
                       zero-dimensional subsets of }X.            \tag{T2}
\]
For instance countably many non-light values suffice, whatever the dimensions of those fibers.

**Theorem T2.** Let \(d=\dim X<\infty\) and assume (T2). There are continuous real functions \(g_i\), \(i\ge1\), such that

1. for each ordered pair \(x\ne y\), some \(i\) satisfies \(g_i(x)<1/4\), \(g_i(y)>3/4\),
2. for all \(x\) there are at most \(d\) distinct pairs \((T^jx,i)\) with \(j\ge0\) and \(g_i(T^jx)\in\mathbb Q\).

The functions can also be required to avoid every rational value on any prescribed countable union of compact zero-dimensional sets. Repeated visits to the very same point with the same index count once.

**Two dimension facts.** First, if \(p:Z\to W\) is a continuous surjection of compact metric spaces with zero-dimensional fibers, then \(\dim Z\le\dim W\). For each \(w\), split its compact fiber into finitely many relatively clopen pieces refining a given open cover of \(Z\). Choose disjoint open neighborhoods of these pieces subordinate to that cover. Their union contains the entire inverse image of some neighborhood of \(w\), by compactness. Refine the resulting cover of \(W\) to order at most \(\dim W+1\), meaning no point lies in more members. Pull back and split each inverse image along its designated disjoint neighborhoods. This proves the special case of the [Hurewicz mapping theorem](https://arxiv.org/abs/1112.1974) needed here. In particular if a compact \(D\) misses \(E_T\), then \(\dim T^{-r}D\le\dim D\) for every \(r\). Every intermediate preimage still misses \(E_T\), and the argument applies with the actual compact image at each step.

Second, for any compact \(Z\) of dimension at most \(b\ge0\) and any real \(q\), a residual set of \(f\in C(Z,\mathbb R)\) satisfies \(\dim f^{-1}(q)\le b-1\). To recall the proof, for an arbitrarily small mesh and function oscillation choose a finite open cover of order at most \(b+1\). Map \(Z\) by a subordinate partition of unity into its nerve. Choose function values at vertices close to the corresponding sample values, all different from \(q\), and interpolate affinely. The slice at \(q\) in each simplex has dimension at most \(b-1\). The slice is a finite polyhedron, so refine its cover by open vertex stars of the original nerve to order at most \(b\) and pull back. The level set has a cover of the requested mesh and order. To see that this small-cover condition is open, shrink a finite such cover on the compact level, extend to small open neighborhoods in \(Z\) keeping the order by compactness, and then perturb the function uniformly. When \(b=0\) the approximating level is empty, also an open condition. Baire over meshes tending to zero proves the claim. The same generic condition can be imposed on a compact subset of a larger space by extending small perturbations with the Tietze theorem.

**Backward induction.** Choose countably many disjoint pairs of compact sets \((A_i,B_i)\) whose interior rectangles cover the off-diagonal in \(X\times X\). Work in the product of the nonempty open function spaces with \(g_i<1/4\) on \(A_i\) and \(g_i>3/4\) on \(B_i\). This is a Baire space as a countable product of completely metrizable spaces. The rational avoidance conditions on the exceptional compacta are residual by the second fact.

Fix times \(j_1<\cdots<j_l\), pairwise disjoint compact neighborhoods \(U_1,\ldots,U_l\) from a countable closed basis, and at each time \(j_p\) prescribe \(r_p\ge1\) equations \(g_i=q_i\) with distinct indices within that group and rational right sides. Suppose \(\sum r_p=d+1\). The absence of an orbit satisfying all equations with \(T^{j_p}x\in U_p\) is open by compactness. We show density.

Work from \(p=l\) downwards. At the last group impose the \(r_l\) levels successively on \(U_l\), obtaining a compact set \(Z_l\) of dimension at most \(d-r_l\), or the empty set if the dimension bound is negative. Simultaneously avoid all the exceptional compacta at each level, so \(Z_l\cap E_T=\varnothing\). At an earlier group start from
\[
                   U_p\cap T^{-(j_{p+1}-j_p)}Z_{p+1}.
\]
The first dimension fact bounds its dimension by that of \(Z_{p+1}\). Impose the \(r_p\) additional levels successively on this compactum, reducing dimension once per equation until empty, and again avoiding the exceptional sets. Perturbations on \(U_p\) can be arbitrarily small while preserving already treated restrictions on the other disjoint compacta, even if the same index is used at other times. This is another direct application of Tietze extension. The first group is empty, as required.

There are countably many tests. If a given orbit had \(d+1\) distinct point-index contacts, group them by point and choose one visit time to each point. The groups then fit disjoint compact neighborhoods of the prescribed type. This contradicts one of the tests. The argument uses neither local injectivity nor a choice of inverse branches. This proves T2.

## 4. A complete metric construction when repetitions are locally persistent

**Theorem T3.** Assume (T2) and
\[
                     \dim\partial \operatorname{Fix}(T^p)
                               \le0\qquad(p\ge1),                  \tag{T3}
\]
with boundary in \(X\). For \(h<\infty\) and every \(a>0\) there is a compatible metric with
\[
           \operatorname{Lip}_{\rho_a}(T)\le e^a,\qquad
                   \dim_H(X,\rho_a)\le h/a+d.                      \tag{T4}
\]
Hence \(\operatorname{HausLip}(X,T)=h\), by taking \(a\) arbitrarily small. For infinite entropy equality follows directly from the entropy lower bound.

This includes finite-to-one and more generally light maps with zero-dimensional periodic fixed sets. It also includes arbitrary maps of a finite graph, including the interval. Indeed a nondegenerate connected fiber component in a finite graph contains a nonempty subarc in an edge and thus an interior point of rational edge coordinate. Such components for different values are disjoint, so there are only countably many non-light values. A closed nowhere dense subset of a finite graph has dimension zero, since small clopen neighborhoods within it can be cut out by missing points in each incident edge. This proves (T3) there. For the interval, a sharper first-contact argument is available separately.

### 4.1. Exact and approximate repeats

Choose the functions of T2 avoiding rational values on every periodic boundary. Fix a finite list \(\mathcal L\) of rational levels \((i,q)\) and a finite horizon \(m\). There exists \(\delta>0\) such that for each \(x\) the triples
\[
            (t,i,q),\quad 0\le t<m,\quad(i,q)\in\mathcal L,\quad
                       |g_i(T^t x)-q|\le\delta                    \tag{T5}
\]
have at most \(d\) distinct point-index pairs \((T^t x,i)\). We take \(\delta\) small enough to distinguish different levels of the same index.

Otherwise take converging points with \(d+1\) distinct pairs, passing to a subsequence with the selected triples fixed and radii tending to zero. At the limit there are \(d+1\) exact contacts. By T2 two selected pairs coincide, at times \(t<t'\) with equal index and equal rational value. The common point is fixed by \(T^{t'-t}\) and cannot lie on its fixed-set boundary by the avoidance condition. Therefore \(T^t x=T^{t'}x\) for all sufficiently late points in the sequence, a contradiction.

For a deterministic orbit segment of length \(m\), its entire equality pattern of points has at most \(1+m^2\) possibilities. Either all are different or the first repetition specifies the preperiod and period. Once this pattern is given, the triples in (T5) use at most \(d\) freely varying scalar values, including any repeats. This explains exactly where a periodic-point hypothesis enters the argument.

### 4.2. Choosing two resolutions in the correct order

For each coordinate \(i\) we will construct an atomless probability \(\eta_i\) supported inside \((1/3,2/3)\), its continuous distribution function \(R_i\), and a weight \(w_i>0\). The metric is
\[
 \rho_a(x,y)=\sup_{i\ge1,\ t\ge0}
       w_i e^{-at}
       |R_i(g_i(T^t x))-R_i(g_i(T^t y))|.                         \tag{T6}
\]
Take \(w_1=1\). Stage \(s\) uses the first \(s\) coordinates. Each currently has a finite list of distinct rational centers \(q\) with positive weights summing to one in that coordinate. For \(i=s\) start with the single center \(1/2\). Older centers come from the preceding split. Denote the entire current list by \(\mathcal L_s\).

Choose \(M=M_s\) so large that
\[
             M^{-1}\log((1+M^2)2^d)<1/s.
\]
Apply (T5) at this horizon to \(\mathcal L_s\). Choose a finite open cover \(\mathcal U_s\) on whose members each relevant \(g_i\) oscillates by less than the resulting tolerance. For all sufficiently large \(n\), the \(n\)-fold dynamical join of \(\mathcal U_s\) has a subcover of size at most \(\exp((h+1/s)n)\).

On each member of this subcover, record every comparison \(g_i(T^t x)\ge q\) to a current center. If a comparison varies, all points of the cover member satisfy the near-contact test at that triple. On a block of \(M\) ticks the varying comparisons admit at most \((1+M^2)2^d\) binary patterns. Indeed first give the orbit equality pattern and then one bit per distinct ambiguous point-index pair. The same bound works for a last shorter block. Thus the number of full comparison patterns is bounded by
\[
            e^{(h+1/s)n}\big[(1+M^2)2^d\big]^{\lceil n/M\rceil}.   \tag{T7}
\]

Now choose \(n=N_s\) increasing rapidly enough that the preceding bound holds, the extra last-block log cost divided by \(n\) is below \(1/s\), and
\[
  n^{-1}\log\big((1+n^2)(d+1)(1+n|\mathcal L_s|)^d\big)<1/s.
\]
Set \(w_{s+1}=e^{-an}\). Only **after** choosing \(n\), use (T5) again at the full horizon \(n\) to choose disjoint closed intervals about the current centers in each coordinate, inside their respective parent intervals, of diameters below \(2^{-s}\) and below this new tolerance. Split each center into two rational centers in its interval interior with equal halves of its weight. The intervals may be chosen inside \((1/3,2/3)\). This defines the next stage. Infinite independent choices of the two children give the desired \(\eta_i\). Every branch converges, and the mass of each nested interval tends to zero, so the laws have no atoms.

The cover defining (T7) was chosen using only the original \(g_i\) and the coarser tolerance. Shrinking the intervals at the second resolution does not change it. This order avoids a simultaneous demand for a long entropy estimate and a delicate small-scale cover depending on its very length.

### 4.3. Dimension estimate

The functions \(R_i\circ g_i\) are continuous and separate points by T2. The weights tend to zero. The same argument as for T1 proves that (T6) is a compatible metric and that its one-step Lipschitz constant is at most \(e^a\).

At stage \(s\), write \(n=N_s\) and \(\epsilon=e^{-an}\). Terms with \(i>s\) or \(t\ge n\) have size at most \(\epsilon\). Among the remaining positions the values \(R_i(g_i(T^tx))\) are determined exactly by the comparisons in (T7), unless \(g_i(T^tx)\) belongs to the small closed interval at some current center. Indeed that interval's total limiting mass is precisely the assigned weight. There are at most \(d\) distinct exceptional point-index pairs by (T5) at horizon \(n\). Their positions can be specified by the orbit equality pattern and a representative triple for each, at cost at most
\[
                     (1+n^2)(d+1)(1+n|\mathcal L_s|)^d.
\]
Every repeated occurrence has the same scalar value as its representative. Give one bin of width \(\epsilon\) in \([0,1]\) per representative. The additional cost is at most \((2/\epsilon)^d\). Equal codes then have metric diameter at most \(\epsilon\). The cover cardinality is at most
\[
              \exp\big((h+ad+o(1))N_s\big).
\]
This proves (T4) by the Hausdorff cover definition along these scales. It also bounds the lower box dimension. The construction does not give an upper box bound at the intermediate scales.

## 5. A finite sequence of dimension-losing stages

The arguments of §§3–4 also allow maps with many non-light values. Suppose
\[
       X=X_0\supseteq X_1\supseteq\cdots\supseteq X_b
                                  \supseteq X_{b+1}=\varnothing
\]
are compact forward-invariant sets. For the restriction of \(T\) to each \(X_i\), suppose all non-light values belong either to \(X_{i+1}\) or to a set whose forward images together are contained in a countable union of compact zero-dimensional sets. Retain (T3) on \(X\). Then (T4) holds with \(d\) replaced by \(\sum_{i=0}^b\dim X_i\), again giving HausLip equality.

Indeed for each \(i\), work on \(X_i\) and allow the disjoint compact neighborhoods in the proof of T2 to lie in \(X_i\setminus X_{i+1}\). Every backward step from a target there stays outside \(X_{i+1}\) by forward invariance, and the exceptional compacta for the other non-light values are avoided as before. The perturbations on \(X_i\) extend to \(X\). Intersect these countably many residual conditions for all strata. Each orbit has at most \(\dim X_i\) distinct contacts in its \(i\)-th stratum. Summing and using (T3) on the ambient \(X\) gives exactly the contact bound required in (T5). The scale construction is unchanged.

For example if \(T\) is light on \(T^bX\), use the successive images \(X_i=T^iX\) through \(i=b\). The first \(b\) transitions may have arbitrary fibers. A finite number of losses of dimension therefore has a different effect on this argument from an unbounded sequence of collapses.
