# Independent audit of signed dilations, probability floors and copy paths

**Verdict.** I found no blocking error in [GD](general_dilation.md), the [rooted spectral bound GF](degree_growth_floor.md), or the [copy-path graph lemma](degree_growth_clock.md). The support in GF is the graph of the recovered nonnegative transition. GD can count more formal endpoints on its original joint spectrum, but on the retained atoms its positive formal paths coincide with the actual positive paths. The graph lemma alone does not supply a Markov realization. Sections 2–3 below give the support identity and an optional exact floor test on GD's observables.

## 1. The sign condition and the reducing cyclic subspace

In the necessary extension use the symmetric counting-coordinate realization and color the actual nonloop edges by matchings, reserving a separate loop color. Degree at most \(v(1)-1\) gives a finite greedy coloring even when there are countably many edges. The bounded real diagonal \(Z\) can be injective on the sites. Commuting with it forces an operator to be diagonal, since \((Z_x-Z_y)Q_{xy}=0\) at distinct sites. Thus each sign test changes a subset of rows in just one matching. Its entrywise absolute matrix is bounded above by the original symmetric nonnegative matrix \(S\). For any input \(\xi\), the absolute output is bounded coordinatewise by \(S|\xi|\), proving the operator norm bound even though the changed operator need not be self-adjoint. The actual band identification follows from the half-word isometry by invertibility of the restricted heat. On the diagonal the disjoint-endpoint test holds at every site, hence as an operator identity, even if the joint spectrum has additional limit points.

In the converse, \(\mathcal D\) is commutative because each of its products is self-adjoint. It is separable by closure from countably many rational expressions in the finite generator list and sandwich operations. The real joint function algebra can equivalently be obtained by first complexifying the commuting self-adjoint operators and taking the real-valued part of their continuous functional calculus. It has compact metrizable spectrum \(X\).

The relation with \(G_0=I\) gives \(SU=UT\) and \(S\Omega=\Omega\). The projection \(Q_0\) onto \(\mathcal K_0=\overline{\mathcal D\Omega}\) commutes with the observable algebra since each observable is self-adjoint. The test at \(\Omega\) with \(Q=I-Q_0\) forces \(R_h\Omega\in\mathcal K_0\). To propagate this conclusion, write \(R=R_h\). The identities
\[
   R^2RD\Omega=(RDR)R\Omega,\qquad
               R^2\in\mathcal D,\quad RDR\in\mathcal D
\]
hold because \(D\) commutes with \(R^2\). Hence \(R^2(I-Q_0)RD\Omega=0\). But \((I-Q_0)RD\Omega\) is also perpendicular to \(\ker R^2=\ker R\) since \(Q_0\) preserves that kernel. It vanishes. This proves reduction by every summand with no invertibility hypothesis. All reached vectors belong to \(\mathcal K_0\) by generation with \(SG_i\). The prescribed full cutoff is retained since it lies in the reducing subspace.

In the cyclic representation write \(p_h=R_h1\). Extending each spectral indicator on \(\mathcal K_0\) by zero on its discarded complement gives a projection commuting with the **original** \(\mathcal D\). The one-vector sign test gives
\[
                        \int_A(p_h^2-p_h)\,d\mu\le0
\]
for every Borel \(A\), hence \(0\le p_h\le1\) almost everywhere. The identity \(\sum_h p_h=1\) follows from \(S\Omega=\Omega\). For this argument the norm on all vectors is needed only for the separate contraction requirement on \(S\). Replacing the full sign test by the version at \(\Omega\) with that requirement is therefore valid.

## 2. Formal endpoints and actual probabilities

The functional \(D\mapsto(R_hDR_h)(x)/a_h(x)\) is multiplicative on \(a_h(x)>0\), since
\[
          (R_hDR_h)(R_hD'R_h)=R_h^2R_h(DD')R_h.
\]
It preserves the unit and is bounded by the operator order inequality \(-\|D\|R_h^2\le R_hDR_h\le\|D\|R_h^2\). Thus it is evaluation at \(T_hx\), varying continuously on the open domain by the joint topology. At \(a_h=0\) the order bounds also make every continued word starting there vanish for that first color. On the retained space, (GD5) follows from the reduction identity of Section 1. The subspace supported on \(a_h=0\) is the kernel of \(R_h^2\), so all \(R_h\) outputs are zero there.

Here is a verification of the stronger identification on the measured support. Extend \(T_h\) arbitrarily off its domain. For every continuous \(D\), self-adjointness gives
\[
              \int p_h(x)D(T_hx)\,d\mu(x)=\int p_h D\,d\mu .
\]
This proves \((T_h)_*(p_h\mu)=p_h\mu\) by equality of finite Borel measures. The formula \(R_hD=p_h(D\circ T_h)\) consequently extends to \(L^2\), since \(p_h^2\le p_h\) and the measure identity bounds its squared norm by \(\|D\|_2^2\). In particular
\[
                        a_h(x)=p_h(x)p_h(T_hx)
                                                         \tag{RD1}
\]
almost everywhere by applying \(R_h\) twice to the unit. Thus \(p_h(x)>0\) and \(a_h(x)>0\) are equivalent almost everywhere. The same holds along every word after removing the countably many potential null exceptions by stationarity of the sum. Formal nonzero \(a_h\) on a discarded part of the original spectrum need not have such an interpretation.

For each \(x\) with more than \(v(k)\) distinct formal endpoints choose continuous functions with pairwise disjoint supports and positive at \(v(k)+1\) of them. Each factor of (GD3) is positive at \(x\) by the successive sandwich formula. This contradicts the continuous function identity on the original spectrum. Hence the Markov law with row weights \(p_h\) has at most \(v(k)\) destinations through step \(k\), almost everywhere. It is stationary and reversible by self-adjointness, the unit and uniqueness of Borel measures from continuous tests. At a retained atom \(x\), any \(p_h(x)>0\) leads to another atom \(y=T_hx\) by the submeasure identity above. Self-adjointness then requires \(T_h y=x\) and
\[
             \mu_x p_h(x)=\mu_y p_h(y),\qquad
             P_{xy}=\sum_{h:T_hx=y}p_h(x).
\]
Different colors can lead to the same atom. There is no sign cancellation in this sum. The formal scalar \(a_h\) is the product of the two directional probabilities of that single color and need not equal either one-step probability. Iterating (RD1) identifies the positive formal paths and actual positive colored paths at every retained atom, and their union gives exactly the uncolored graph ball.

To verify that the atomic reduction is valid, the full finite cutoff and the unit give some \(b_*<1\) bounding \(S\) above off constants. The lazy contraction \(L=(I+S)/2\) has norm at most \(\delta=(1+b_*)/2<1\) there, including when \(-1\) is a spectral value of \(S\). The row probabilities of \(L^k\) have at most \(v(k)\) destinations because the new holds are represented by shorter words. For any finite Borel partition the collision sum is bounded below by \(v(k)^{-1}\) and above by
\[
         \sum_A\mu(A)^2+\delta^{2k}\left(1-\sum_A\mu(A)^2\right).
\]
The upper bound follows by subtracting the mean separately in each indicator. A refining sequence of finite partitions separating points gives \(\sum_A\mu(A)^2\to\sum_x\mu_x^2\) by continuity from above on the product probability space. Subexponential \(v\) supplies a fixed \(k\) with \(v(k)\delta^{2k}<1\), so the atomic set has positive measure. The atomic set is invariant by the preceding support argument and reversibility. Simplicity of the stationary space forces full measure and connectedness. All almost-everywhere assertions now hold at every remaining site. This proves the stated growth test, including its constant.

## 3. An optional exact observable test for a probability floor

The preceding distinction permits a direct addition to GD. Given a desired \(\alpha>0\), require
\[
    \|D S F^2\Omega\|^2
             \ \ge\ \alpha\langle D^2\Omega,S F^4\Omega\rangle
        \qquad(D,F\in\mathcal D,\ DF=0).                       \tag{RD2}
\]
This is equivalent, in the existence criterion, to requiring every actual positive **off-diagonal** transition probability to be at least \(\alpha\). To include loops as well, remove \(DF=0\).

Indeed on a model with the floor, whenever \(D(x)\ne0\) the terms \(P_{xy}F(y)^2\) involve only eligible edges under the disjointness condition. Their sum squared is at least \(\sum_yP_{xy}^2F(y)^4\ge\alpha\sum_yP_{xy}F(y)^4\), using entrywise positivity. Weight by \(D(x)^2\) and integrate. Conversely, after the GD reduction choose continuous functions in \([0,1]\) with shrinking disjoint neighborhoods of two distinct atoms \(x,y\), taking value one at those atoms. They converge to the two indicators, so dominated convergence in (RD2) gives \(\mu_xP_{xy}^2\ge\alpha\mu_xP_{xy}\). For loops use the same indicator twice without disjointness. This condition acts on \(S\) itself and hence tests the sum over coincident colored destinations. An inequality on the \(a_h\)'s in isolation would test a different quantity.

## 4. The two polynomials in GF

The lower floor on nonloop moves gives a finite maximum degree. Connectedness and infinite support then imply nonempty spheres at every radius. The exponential limsup for balls equals that for spheres by summing their sizes, and a fixed change of root shifts the radii by a bounded amount.

The finite-dimensional spectral exception leaves finitely many distinct spectral values outside \([\ell,\theta]\). The unit is isolated there and simple by connectedness. With \(F\) monic vanishing on the other exceptions, \(\deg(F T_n(z))=k-1\) at the chosen \(n\), and \(F(1)\ne0\). The normalization at 1 gives the uniform spectral bound \(Cq^k\) on the remainder, allowing the constant to depend on the number and positions of the exceptions. The rooted input \(\mathbf1_x/\pi_x\) has mean one and squared norm \(1/\pi_x\). Propagation of a polynomial of degree \(k-1\) keeps it inside \(B_{k-1}(x)\), so the norm error gives exactly (GF3).

For the second polynomial, \(G(t)=(t-1)F(t)\), \(a=k-\deg G\), and \(c=(\theta-\ell)/4\). The leading coefficient of \(2c^a T_a(z(t))\) equals
\[
           2c^a\,2^{a-1}\left(\frac{2}{\theta-\ell}\right)^a=1.
\]
Thus \(Q_k\) is monic of degree \(k\) and has norm \(O(c^k)\) on the spectrum since it kills every exceptional level. Its coefficients of lower degree may have either sign. They vanish individually on the transition entry from \(x\) to any \(y\in S_k(x)\), because no path of lesser length connects those sites. Hence this entry of \(Q_k(P)\) equals the entry of \(P^k\) exactly. The lower bound \(\alpha^k\) uses one shortest path of actual positive nonloop entries and nonnegativity of all the remaining path contributions. It could not be inferred from a walk expansion in unrestricted signed matrices with the same nominal support.

In orthonormal counting coordinates the squared row norm on the outer sphere is \(\pi_x\sum_{y\in S_k(x)}P^k(x,y)^2/\pi_y\), bounded above by \(\|Q_k(P)\|^2\). Cauchy–Schwarz on that sphere gives the lower side of (GF4). With (GF3) this implies
\[
       |S_k(x)|\le\frac{C C'}{\pi_x}
                     \left(\frac{cq}{\alpha}\right)^k,\qquad
       cq=\frac{(\sqrt{1-\ell}-\sqrt{1-\theta})^2}{4}.
\]
The root dependence of the prefactor precludes replacing this immediately by a supremum over moving roots. Taking the limsup at one fixed root gives (GF1). In the positive semidefinite case put \(x_0=\alpha\rho\). Then \(2\sqrt{x_0}\le1-\sqrt{1-\theta}<1\), giving \(\theta\ge4\sqrt{x_0}(1-\sqrt{x_0})\). In the absolute complementary case \(2x_0\le1-\sqrt{1-\theta^2}<1\), giving \(\theta\ge2\sqrt{x_0(1-x_0)}\). A degenerate essential interval below 1 is excluded by taking arbitrarily short larger intervals. The limiting argument uses one sphere-growth inequality per enlarged interval and never assumes uniform bounds on the number of omitted spectral levels as that interval shrinks.

## 5. Equality examples and the smooth application

In the \(p\)-child tree example the mass at depth \(k\) sums over all vertices there to \((1-p\alpha/b)(p\alpha/b)^k\). It is normalized and gives detailed balance at each nonloop edge. The lower move probability is \(\alpha\), since \(b>p\alpha\), and the symmetric counting entry on a single such edge is \(\sqrt{\alpha b}\). The map copying a parent with factor \(1/\sqrt p\) is an isometry. This gives the tridiagonal representation with coefficient \(\sqrt{p\alpha b}\) and the nonnegative root correction \(b e_oe_o^*\).

Its lower quadratic bound is \(h-2\sqrt{p\alpha b}\), and the upper bound away from the root coordinate is \(h+2\sqrt{p\alpha b}<1\). A vector orthogonal to the stationary vector violating the latter upper bound would span, together with the stationary vector, a two-dimensional space violating the bound on every nonzero vector. This contradicts the root-coordinate restriction. Thus the claimed complementary interval is valid. To see both ends remain sharp after finite-dimensional deletion, take constant and alternating normalized long segments of the orthonormal radial level vectors with starting depths tending to infinity. The two endpoint residual norms are \(O(1/\sqrt{\text{length}})\), and the vectors converge weakly to zero. Both spectral endpoints therefore survive.

For \(p\alpha=x_0<1/4\), \(b=(1-\sqrt{x_0})^2\) and \(h=2\sqrt{x_0}(1-\sqrt{x_0})\) give the lower endpoint zero and upper endpoint \(4\sqrt{x_0}(1-\sqrt{x_0})\). Also \(h\ge\alpha\) and the root hold is larger. For the absolute bound take \(b=1-x_0\), \(h=0\), \(x_0<1/2\). Both have rooted and uniform exponential base \(p\) by the branching count. This verifies equality for unrestricted examples of the comparison class. The examples do not realize arbitrary prescribed smooth words.

For the smooth application, the positive-gap rank bound of [EA](../dimensions_20261227/generic_algebra.md) and [CP](../dimensions_20261227/curvature_surface.md) supplies the rooted lower bound \(p\) when the alphabet has \(p\) letters including 1. At most finitely many levels lie in the complete cutoff. Inserting its upper complementary bound into (GF1) therefore gives (GF6) for a positive semidefinite model. The requirement of a fixed positive lower bound on nonzero transition probabilities is an extra assumption in GF. The existence of a bounded-degree comparison by itself does not give that assumption.

## 6. The copy-path construction

The graph coloring in [the clock note](degree_growth_clock.md) is finite: for each additional edge at most twice the largest forest ball of radius \(L\) times the additional degree bound can conflict. At a fixed copy index the installed extra edges form a matching. Thus a copy vertex has degree at most \(3(p+1)+2+1\) before contraction, independent of the number of colors. The copy interval may be taken nonempty even when no extra colors are present. Consecutive path indices can always be traversed, and the first forest survives at every index. Contracting those paths and deleting repeated edges returns precisely the original graph.

On a shortest walk, consecutive additional moves of different colors require at least \(L\) intermediate steps because each intervening move changes the index by at most one. For distinct additional edges of the same color, the endpoints have projected forest distance at least \(L\). Reusing the very same extra edge as the next extra move would repeat a full vertex, since that edge exists at one specified index only. This proves the asserted upper bound on the number of extra moves. An original edge that is also in the forest can simply be counted as a forest edge.

There are at most \(C_p p^t\) projected destinations of a length-\(t\) forest-and-copy segment: after a first move on the tree there are at most \(p\) choices per further step of a shortest tree path. The copy endpoint contributes at most \(2t+1\). The intervening nonnegative lengths with total at most \(k-j\) on \(j+1\) segments number \(\binom{k+1}{j+1}\). From any one copy endpoint there is at most one additional move, so the product count in the note follows. For \(h=j+1\le k+1\), the factor after \(p^k\) at this index is at most
\[
                     \left(3e C_p\left(\frac{k+1}{h}\right)^2\right)^h .
\]
The function \(t\log(3e C_p/t^2)\) is increasing for \(0<t\le1\) with \(C_p\ge1\). Since \(\limsup_k h/(k+1)\le1/L\) uniformly over the allowed indices, summing the at most \(k+1\) terms gives the exponential base \(p\exp(O_p(\log L/L))\), uniformly over centers. The bound does not depend on the possibly very long finite copy path.

This last construction is a statement about graph contraction and vertex distances. It does not assert a lifted stochastic action, the moment identities on every copy or an upper bound for the growth of a squared half step. In particular one cannot infer an arbitrarily close approach to the smooth lower base \(p\) merely by applying this graph lemma to a bounded-degree realization.
