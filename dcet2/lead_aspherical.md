# From an immersion to the aspherical criterion

The [frequency theorem RF](review_frequency.md) concerns an embedding. The following reduction removes its point-separation hypothesis in the spectral setting.

**Theorem IA.** Let \(X\) be closed connected of dimension \(d>0\). Let the observations be a complete nonconstant smooth Laplace band \(F\). Assume that some finite tuple \(U\) from its gradient algebra \(\mathcal A_F\) is immersive on \(X\). This includes the case that \(F\) itself is immersive everywhere. Suppose all orders hold for a common separated finite-dimensional realization in the high-rank regime of [DR](duality_record.md). Then \(X\) has a finite-index free abelian subgroup of its fundamental group of rank \(b\le d\), and \(b=d\) forces flatness.

In particular if \(X\) is aspherical, the minimum is \(d+1\) for a flat metric and infinity otherwise, for any prescribed infinite time subset of a compact positive interval with uniform jumps. The same classification holds for the least dimension admitting some finite list of rational rank above that dimension. The exclusion for a given finite list of rank \(r\) in a nonflat example still requires \(n<r\).

## 1. Passage to a fully reached base

Take the smooth reached subspace of the original letters. It reduces \(L\) and each original multiplication. It reduces the multiplications by \(\mathcal A_F\) as well. Indeed the projection commutes with \(L\) on all smooth vectors, preserving their smoothness, and the double commutator in [C](lead_cost.md) then gives the assertion by induction and bounded extension. Apply the reached projection argument in [I](lead_immersions.md) with the immersion \((F,U)\). The strengthened [IC2](review_immersions.md) only uses the commuting relations with the multipliers and the Laplacian. The additional functions need not be eigenfunctions.

This gives a finite Riemannian covering \(X\to Y\) and a smooth tuple on \(Y\). The reached projection averages over its fibers. In detail, all active branches preserve the entire tuple, hence so do their compositions. Pullbacks from the quotient contain the reached space of the **original** letters because the original letters descend and the cover intertwines heat. In the other direction the projection fixes every smooth pullback by the local formula and the coefficient sum one. Thus the original letters alone have full reach on \(Y\), the cutoff descends completely, and the gradient expressions \(U\) descend to precisely the same expressions in the original letters on \(Y\). The resulting tuple is immersive there. The smooth record has not been enlarged.

## 2. On the fully reached base finitely many gradient expressions separate points

By DR, every function of \(\mathcal A_F\) on \(Y\) is a finite trigonometric sum on each complete geodesic. It suffices below that these restrictions are real analytic. Write \(x\sim y\) when \(f(x)=f(y)\) for every \(f\in\mathcal A_F\).

Suppose \(x\sim y\). Choose coordinates \(u_1,\ldots,u_d\) from the tuple \(U\) near \(x\). They are coordinates near \(y\) as well because the Gram matrix \(A_{ij}=\Gamma(u_i,u_j)\) is identical. On both coordinate neighborhoods,
\[
                  \partial_{u_i} f=\sum_j(A^{-1})_{ij}\Gamma(u_j,f).
\]
Consequently each coordinate partial derivative preserves the local algebra of fractions with numerator in \(\mathcal A_F\) and denominator a power of \(\det A\). This follows by the quotient rule and closure under \(\Gamma\). All coordinate jets of all \(f\in\mathcal A_F\) agree at the two points, including the jets of the cometric and hence the metric.

Let \(B:T_xY\to T_yY\) identify equal coordinate components. It is an isometry. The ordinary geodesic equation, differentiated at zero, gives equality of all derivatives at zero of
\[
             f(\exp_x(tv))\quad\text{and}\quad f(\exp_y(tBv))
\]
for each \(v\) and every \(f\in\mathcal A_F\). By analyticity in this single variable the two functions agree for all \(t\). Thus the map \(\exp_y\circ B\circ\exp_x^{-1}\) on a small normal neighborhood preserves all these functions. It is a local isometry, since it identifies the \(u\)-coordinates and their cometric matrices.

The relation \(\sim\) is closed in \(Y\times Y\). It is locally exactly the graph just constructed at every one of its pairs, since the coordinates are injective in the target patch and the entire graph satisfies the relation. Hence both projections of this compact manifold to \(Y\) are finite Riemannian coverings. On each connected component both maps pull back the original letters identically and commute with heat. Therefore they have the same pullback on every generating word, and by full reach the same pullback on \(L^2(Y)\), with probability volumes. Equality on smooth functions is pointwise, so the two maps are equal. This proves that the relation is the diagonal.

The immersion already separates a neighborhood of the diagonal off the diagonal by local injectivity. On the remaining compact set of pairs the open sets where individual functions of \(\mathcal A_F\) separate the pair form a cover. A finite subcover supplies a smooth embedding after adjoining those functions to \(U\). This embedding was obtained from the original observations. No new empirical letter was assumed.

## 3. Consequences

The recovered embedding on \(Y\) has the required finite geodesic expansions. Apply RF on \(Y\). A finite covering preserves virtual abelian rank, asphericity and flatness in the needed directions. The lower bound \(n\ge d+1\) follows from C, since the immersive gradient tuple supplies \(d\) algebraically independent functions. The flat upper bound on \(X\) is [D §7.1](../dimensions_20261227/duality_max.md) and uses only the original band. This proves IA.

The hypothesis of an immersive tuple of gradient expressions is essential to this argument. No passage through a singular orbit space, and no existence assertion for a nonflat manifold outside the aspherical class, is implied.
