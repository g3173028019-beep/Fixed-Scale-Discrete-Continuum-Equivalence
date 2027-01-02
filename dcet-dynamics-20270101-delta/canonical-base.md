# A canonical base for every locally injective observation

**Theorem HI.** Let \(M\) be a closed connected smooth Riemannian manifold with ordinary heat and probability volume. Let the measured tuple \(F\) be continuous and **locally injective at every point**. For example, it can be any smooth immersion. There is a closed connected Riemannian manifold \(B\), a finite Riemannian covering \(p:M\to B\) and a continuous tuple \(f\) on \(B\) with \(F=f\circ p\), satisfying the following equivalence.

A second closed connected smooth Riemannian heat realization \((N,G)\) with a continuous tuple has the same stationary word law at one fixed positive tick, in common sampling units, if and only if there is a Riemannian submersion \(q:N\to B\) with minimal fibers and \(G=f\circ q\). This \(q\) is unique. In particular \(B\) is the unique minimum-dimensional, minimum-volume smooth realization in lexicographic order, up to marked isometry. For two locally injective observations the common-law condition is precisely descent through finite Riemannian covers of the same canonical marked base.

The proof selects smallest positive configurations, continues them by the heat kernel, and obtains the point correspondence from their supports. The only time continuation is the exact semigroup reconstruction in [HD](heat-return.md).

## 1. Minimal finite sets

On \(M\) take the cone of finite nonnegative linear combinations of vectors obtained from \(1\) by heat for arbitrary positive times and multiplication by nonnegative continuous functions of \(F\). Let \(\mathcal P\) be the weak closure of probabilities obtained by normalizing these densities against probability volume. It is closed under applying heat for any fixed positive time and under multiplication by a continuous nonnegative function of \(F\) with renormalization when the integral is positive.

Moreover every \(\sigma\in\mathcal P\) has a matching probability \(\tau\) on any competitor with
\[
               J P^M_t\sigma=P^N_t\tau\qquad(t>0) .              \tag{HI1}
\]
Use the word-span isometry of [HP](positive-tests.md), take a weakly convergent subsequence of the corresponding positive probabilities and use uniform convergence after each positive heat time. In particular the smoothed densities of \(\sigma\) belong to the closed word span.

There is a number \(a>0\) such that distinct points of one \(F\)-fiber have distance \(>20a\), by compactness and local injectivity. In particular fibers have uniformly bounded cardinality. Shrinking observed bumps shows that some members of \(\mathcal P\) are supported in one fiber. Let \(m\) be the least possible support size among these, and call a support attaining it a minimal set.

**Transport rule.** For a minimal set \(A\) and any nonempty observation fiber \(D\), the subset of \(D\) minimizing distance to \(A\) contains a minimal set if its cardinality is \(m\), and cannot have smaller cardinality. Indeed apply short heat to an attaining probability and multiply by a continuous cutoff near the observed value of \(D\). For each fixed neighborhood of the minimizing points, the preimage of a sufficiently small cutoff outside that neighborhood is separated in distance to \(A\) from a small ball about one minimizer. The short-time heat comparison in HP §3 applies with finitely many positive source atoms, replacing distance to one point by distance to their set. A diagonal sequence gives a member of \(\mathcal P\) supported among the minimizing points.

## 2. Transport creates isometric sheets

Write \(A=\{x_1,\ldots,x_m\}\). For \(y\in B(x_1,a)\), use the fiber through \(y\) in the transport rule. All minimizers lie within distance \(a\) of some \(x_i\), with at most one per ball. Thus there is exactly one \(y_i\) per ball, \(y_1=y\), they form a minimal set, and \(d(x_i,y_i)=d(x_1,y)\). Write \(y_i=\phi_i(y)\). Reversing the roles of \(x_1,x_i\) shows that each \(\phi_i\) maps onto \(B(x_i,a)\).

For \(y,z\in B(x_1,a)\), transport from the new minimal set over \(y\) to the fiber through \(z\). Each minimizing point lies within \(2a\) of one of the \(y_i\), so the only candidate there is \(z_i\) by the separation bound. All \(m\) must occur. Thus \(d(y_i,z_i)=d(y,z)\) for every \(i\). These are smooth local isometries, for instance by using squared distances to nearby generic centers as smooth coordinates on the two balls.

The union of minimal sets is all of \(M\). Indeed it contains a ball of the same radius \(a\) around each of its points and is therefore nonempty, open and closed. Put two points in relation if they belong to the same minimal set, and take the transitive closure \(R\). The relation is contained in the observation fibers. Each related pair has an isometry between its radius-\(a\) balls, with graph in \(R\), by composing the preceding maps along a finite chain. There is only one such graph within the product of the two balls by the separation of points of a fiber. The relation is closed. For converging related pairs transport their first entries to the limiting first point. The new second entries tend to the limiting second point and belong to its observation fiber, hence eventually equal it.

Consequently \(B=M/R\) is a compact Hausdorff smooth Riemannian manifold and the quotient map is a finite Riemannian covering. Indeed the balls of radius \(a\) about points of one class are disjoint and are identified by the isometries just constructed. Their union is saturated, by the same transport in reverse. This provides the charts, with locally isometric transitions. The original tuple descends to a continuous locally injective tuple \(f\).

## 3. The quotient has no residual ambiguity

The law on \(B\) equals that on \(M\) by heat pullback. Every original positive word on \(M\) is the pullback of the same word on \(B\). Above each \(b\in B\) choose any minimal set containing a point over \(b\). Its support projects entirely to \(b\) by definition of \(R\). Pushing down the probability approximations from §1 gives \(\delta_b\) in the positive closure on \(B\). This argument requires no separate comparison of the weights on the sheets.

Thus (HI1) applied to \(B\) and an arbitrary competitor gives accessibility of every base point. [HS §5](volume.md) proves the unique submersion assertion and its converse. In equal dimensions submersions are finite Riemannian coverings, and at the least volume they have degree one. For a locally injective competitor no positive-dimensional fiber is possible. This proves HI. \(\square\)
