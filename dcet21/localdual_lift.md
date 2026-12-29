# A concentration criterion for regular maps and unitary torus duals

## 1. Moving distributions without bounded support sizes

Let \(Y\) be a connected bounded-degree quasi-transitive graph. Give each \(p\in\mathbb Z^d\) a nonnegative finite measure \(\mu_p\) on its vertices. Suppose
\[
 \mu_p(Y)\le1,\qquad
        \sum_p\mu_p(y)\le C\quad(y\in Y),\qquad
 \mu_p(A)\le\mu_q(B_J(A))\quad(\|p-q\|_1=1),                      \tag{LC1}
\]
where \(J<\infty\) is independent of the ordered neighboring pair and \(A\) is any finite set of vertices. Both directions are required. This last inequality follows from transport of the measures with bounded jumps, but no simultaneous coupling is assumed. The supports may have unbounded overlap and need not be finite. Write \(Q_R(\nu)=\sup_{y\in Y}\nu(B_R(y))\).

**Theorem LC.** There is a Lipschitz map \(\mathbb Z^d\to Y\) with bounded point multiplicities if and only if a system (LC1) exists for some finite \(C,J\) with a number \(\epsilon>0\) such that
\[
             \max_y\mu_p(y)\ge\epsilon                             \tag{LC2}
\]
on arbitrarily large lattice balls. The measures may even be supplied separately on those balls, with the same constants. A fixed radius \(R\) in the condition \(Q_R(\mu_p)\ge\epsilon\) is equivalent to (LC2) after changing \(\epsilon\). The forward implication uses point masses.

This handles one regime complementary to the lift arguments in [RL](regular_lifts.md). No diameter restriction on components of incidences above label sets is needed here. In contrast, LC requires concentration in (LC2) on arbitrarily large balls.

## 2. Proof by extracting an unsplit measure


The key compactness step retains only those components that carry a large atom for at least one fixed label. This eliminates the possibility that discarding mass near the origin overlooks a large atom elsewhere in the original family.

Call a finite list of families \((\eta_p^i)_{p\in\mathbb Z^d}\), \(1\le i\le m\), admissible if each is a family on a separate copy of \(Y\) with (LC1), every label \(p\) has an atom of size at least \(\epsilon\) in some family, and the total masses \(b_i=\eta_p^i(Y)\) satisfy
\[
                        b_i\ge\epsilon,\qquad \sum_i b_i\le1 .
\]
These masses are independent of \(p\), by exhausting \(Y\) by finite sets and applying (LC1) in both directions. Require also that each family supplies at least one such atom. We will minimize \(\sum_i b_i^2\).

**Extraction.** Consider a sequence of lists with fixed finite number of components, the label sets being origin balls of radii tending to infinity or the whole lattice. Require (LC1) and the large-atom condition on the supplied labels. Suppose that the component masses \(b_i^{(l)}\) sum to at most one and tend to \(b_i\), after extraction. The initial sequence can have just one component, by translating the given label balls. For each fixed lattice label \(p\), choose one witnessing atom in one of the components whenever this label is supplied. Along a common diagonal subsequence its component index stabilizes for each \(p\), and for every pair of labels selecting atoms in the same component their distances stabilize or tend to infinity.

Group the selected atoms into classes by equal component index and eventually bounded distance. For each class choose a representative sequence of centers and, by quasi-transitivity, recenter its copy of \(Y\) by automorphisms taking the centers to one fixed orbit representative. Countably many choices are sufficient. Extract pointwise limits of every recentered family on all fixed labels and vertices. Atoms within bounded distance of each center stay in a finite set, so after further diagonal extraction each of the chosen witnesses appears in its limit with mass at least \(\epsilon\). The limit satisfies (LC1) by passing finite sums and taking suprema. All its total masses are the same number \(b_{i,j}\), where \(i\) indicates the original component, \(j\) the class within it. Distinct classes within one component diverge in the original graph. Hence
\[
                      \sum_j b_{i,j}\le b_i
\]
by first summing over disjoint balls of fixed radius at fixed label zero for any finite subcollection, then increasing the radius. Each retained class has mass at least \(\epsilon\). This proves there are at most \(1/\epsilon\) such classes altogether, forming an admissible list. In particular admissible lists exist. The cost satisfies
\[
                     \sum_{i,j} b_{i,j}^2\le\sum_i b_i^2 ,
\]
with strict inequality if any positive original mass splits into two positive parts or is lost in whole or in part.

**Minimization.** Take a sequence of admissible lists with costs tending to the infimum. Pass to a fixed number of components and convergent masses, using the bound \(1/\epsilon\). Extraction gives an admissible list of minimum cost. Fix this list. For each component of mass \(b\) there exists a finite \(R\) such that
\[
                            Q_R(\eta_p)>3b/4
                                   \quad\text{for all }p.
\]
Otherwise one can translate the entire minimizing list along labels \(p_l\) with \(Q_l(\eta_{p_l})\le 3b/4\). Extract again. At label zero each retained class originating in that component has mass at most \(3b/4\), by testing every fixed ball. Its original mass therefore split or decreased. This contradicts minimality. The same argument works for every fixed fraction below one.

Take one component and for each \(p\) choose a center \(a_p\) with \(\eta_p(B_R(a_p))>3b/4\). By (LC1) each neighboring label \(q\) has mass \(>3b/4\) in \(B_{R+J}(a_p)\). This ball meets \(B_R(a_q)\), so \(d_Y(a_p,a_q)\le2R+J\). The total occupancy bound on \(B_R(a_p)\) bounds the number of labels choosing the same center by \(4C V_Y(R)/(3b)\). This proves the regular map assertion. The converse and fixed-radius variant are immediate. \(\square\)

## 3. A quantitative application to unitary multiplication

Let the source be a flat \(d\)-torus with observed angular character pairs, viewed here as generators of a full unitary operator dual as in [LT](localdual_test.md). More generally one may take any orthonormal family of states \(v_p\), \(p\in\mathbb Z^d\), in \(\ell^2(Y)\) satisfying \(v_q=U_{pq} v_p\) for each adjacent pair, with \(U_{pq}\) contractions of common finite propagation, in both directions. Set
\[
                            \mu_p(y)=|v_p(y)|^2 .
\]
These measures satisfy (LC1) with \(C=1\) by Bessel's inequality and
\[
              \|\mathbf1_A v_p\|_2
                      \le\|\mathbf1_{B_J(A)} v_q\|_2 .
\]
For the torus take the images of the Fourier characters. The multipliers by the signed basis phases are unitary and have finite propagation because the real and imaginary parts do. A support admitting a regular map to \(Y\) suffices, by pushing the measures forward, increasing \(C\) by the fiber bound and \(J\) by the Lipschitz constant.

**Corollary LC3.** Suppose no regular map \(\mathbb Z^d\to Y\) exists. For every fixed \(\epsilon>0\), the labels \(p\) with \(\sup_y|v_p(y)|^2<\epsilon\) meet every lattice ball of some uniform finite radius. This radius can be chosen in terms of \(Y,d,C,J,\epsilon\) alone. In particular in an arbitrary scalar full angle dual on a graph quasi-isometric to a nonabelian nilpotent group of Hirsch length \(d\), there must be such spreading of Fourier states at every threshold, by [PD](../dcet2/placement_degree.md). It cannot have a uniformly bounded number of nonzero coefficients per Fourier character. There is no bound on the number of frequencies in an individual site row in this argument.


## 4. Signed transfers of bounded variation at small atoms

The concentration argument extends to transfers that need not be positive. Replace the last condition of (LC1) by the following. For each neighboring pair let a real or complex array \(A_{p,q}(x,y)\) have row and column sums \(\mu_p(x),\mu_q(y)\), respectively. Assume it vanishes at distance \(>J\) and
\[
       |A_{p,q}(x,y)|\le D\sqrt{\mu_p(x)\mu_q(y)}
                                                                   \tag{LC4}
\]
with \(D\) fixed. Absolute summability follows by the bounded degree and Cauchy–Schwarz inequality. One may instead assume that every row and column entry is bounded in modulus by any fixed continuous function of the two masses that vanishes when either mass vanishes and is bounded by \(D(\mu_p(x)+\mu_q(y))\).

**Theorem LC4.** The conclusion of LC and its uniform finite-ball version still hold for these signed transfers. Moreover the same conclusion follows for the bounded-overlap incidence equations (NI1) of [NI](nil_incidence.md) if one adds a uniform entrywise bound on the transfers \(R_{v,u}\), together with (LC2) for \(\sigma_u^2\), on arbitrarily large label boxes.

**Proof.** During the extraction of Section 2 also take limits of every local transfer coefficient. They remain uniformly bounded by (LC4), and the equalities of their row and column sums pass to the limit using the finite neighborhoods. The same domination gives absolute summability for each retained family, so summing rows and columns still gives equality of total masses at neighboring labels. Every step of the mass minimization is therefore unchanged.

At its conclusion use the tightness at level \(1-\theta\) for \(\theta>0\) small. Choose centers with \(\eta_p(B_R(a_p))>(1-\theta)b\) uniformly. If two neighboring centers were separated by more than \(2R+J\), every entry from the first ball would end outside the second. The total modulus from the first ball in (LC4) is at most \(D V_Y(J)b\sqrt{\theta}\) by Cauchy–Schwarz. This contradicts the row sums when \(D V_Y(J)\sqrt\theta<1-\theta\).

For the alternative continuous bound, the preceding square-root argument need not apply uniformly to masses of arbitrarily small size. Fix an initial radius \(R_0\) providing a head ball of mass at least \(b/2\) at every label. This furnishes an atom of size at least \(b/(2V_Y(R_0))\) in that ball. One of its at most \(V_Y(J)\) incident transfers has modulus at least \(b/(2V_Y(R_0)V_Y(J))\). Uniform continuity away from the fixed forbidden axes ensures the corresponding neighboring atom has size at least some \(\zeta>0\), uniform over labels. Increase the radius using tightness at level \(1-\theta\) with \(\theta b<\min(\zeta,b/(2V_Y(R_0)))\). Both atoms belong to the increased-radius head balls, proving the same bounded displacement. Occupancy again bounds the fibers. For NI use the transfers
\[
         A_{u,v}(x,y)=R_{v,u}(y,x)\sigma_u(x)\sigma_v(y).
\]
The two transpose equations give the required margins and bounded overlap implies occupancy. Projection to a different bounded-degree target by a regular map preserves (LC4) with a constant depending on fiber multiplicity by Cauchy–Schwarz. \(\square\)

This conditional application to NI does not replace its allowed Gaussian entry-growth factor by a uniform estimate. Without such an additional bound the escape of transfer mass in the limit may destroy the margin identity. The existence of a root atom alone does not guarantee (LC2) on large balls.

## 5. Realizing the upper transitive geometries for a whole operator dual

Consider again a flat torus with all signed angular coordinate multiplications and Laplacian, in dimension \(d\ge2\). Fix an integer \(Q\ge d+2\). The same full scalar operator system has exact presentations with joint graphs quasi-isometric respectively to
\[
             \mathbb Z^Q,\qquad
             \mathbb H_3(\mathbb Z)\times\mathbb Z^{Q-4} .
\]
Their uniform growth degree is the same \(Q\). Their intrinsic placement dimensions are \(Q,Q+1\) respectively by [PT](../dcet2/placement_transitive.md). Both can have a uniform finite bound on the number of sites in every Fourier character. These are quasi-isometry statements, without an assertion that the operator graphs themselves are vertex-transitive.

Indeed the Fourier basis has coordinate graph \(\mathbb Z^d\) and diagonal Laplacian. To use the bounded-layer rotation lemma of [LS](localdual_support.md) we need only onto regular maps from the Fourier graph to these targets. For \(k\ge1\) there is a bounded-step surjection \(\mathbb Z\to\mathbb Z^k\) with fibers of size at most \(2^{k-1}\). For \(k=2\) follow the square spiral from the origin, parametrized by the absolute value of the integer. At radius \(r\ge1\) start at \((r,1-r)\), go up to \((r,r)\), left to \((-r,r)\), down to \((-r,-r)\), then right to \((r,-r)\). This visits each shell once, with a unit step between shells. Iterating the construction on the first coordinate gives higher \(k\). This proves the abelian claim also at \(Q=d+1\).

Use \(\mathbb Z^d\to\mathbb Z^{Q-2}\) first for the other claim. Split off two coordinates \(t,w\). Let \(u(t)\) be the square spiral, and let \(g(t)\) be any horizontal lift in the integer Heisenberg group with the standard two generators, projecting to \(u(t)\). Existence follows by lifting the steps along the line from zero in each direction. If \(c\) is a central generator, then
\[
                           (t,w)\longmapsto g(t)c^w
\]
is onto with fiber size at most two, has bounded horizontal jumps by centrality, and bounded jumps in \(w\) by the fixed commutator word. Keep the remaining coordinates. The rotation lemma supplies the required supports, and a bounded number of layers of disjoint pair rotations sends every previous basis vector to a combination of uniformly bounded size.

For \(d\ge3\) the Heisenberg product of degree \(d+1\) has Hirsch length \(d\). Thus Section 3 excludes precisely this lower candidate in the class with uniformly concentrated Fourier states, even with arbitrary basis changes. The sharp least degree in that class for Heisenberg products is \(d+2\). Lower degrees below \(d\) are excluded by volume, and at growth degree \(d\) a nonabelian product has no regular map from \(\mathbb Z^d\) by the equal-growth obstruction in PT or the dimension theorem [RG](regular.md). For \(d=2\) the first possible Heisenberg degree is already \(d+2=4\).
