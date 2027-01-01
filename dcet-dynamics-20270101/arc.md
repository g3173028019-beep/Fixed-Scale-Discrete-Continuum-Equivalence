# Local reconstruction from any open arc

**Theorem GL.** For stationary heat observations on closed connected manifolds at positive times, with one smooth nonconstant binary sensor \(0<p<1\), the following are equivalent.

* Some nontrivial open subarc of one distribution graph is carried to some open subarc of the other by a \(C^1\) diffeomorphism of plane neighborhoods.
* Their entire stationary laws agree up to exchanging the two symbols.

For a generic probe in a sufficiently high complete band, a single arc thus determines the minimal Riemannian realization, including the sensor up to complement and the metric in sampling units. If the two smooth sensors both separate by their gradient expressions, the recovered relation is an isometry. More generally one gets the submersion in [I1](inverse.md). The domain coordinates, the endpoints of the full graph, the branch names and the choice of a base point need not accompany the arc. The embedding as a plane arc with its \(C^1\) equivalence class matters. Every such arc belongs to the same ambient bi-Lipschitz class as a straight interval by [Theorem G](curve.md).

Here is a more general sufficient condition. In the class of Theorem G assume both laws are mixing for doubling, give no nonidentity rotation symmetry on the circle, and are quasi-invariant for dyadic prefix maps onto their ranges. Assume that at least one is of infinite Markov order. These conditions suffice for the same local rigidity. Positivity of continuous conditional probabilities already supplies prefix quasi-invariance.

## 1. From local translation to global symmetry

For any mixing fully supported doubling-invariant probability \(\xi\) of intermediate dimension on the circle, suppose a translation \(R_b\) maps a restriction of positive mass to a measure absolutely continuous with respect to \(\xi\). Then every accumulation point of \(2^j b\bmod1\) is a rotation symmetry of \(\xi\). Indeed push the normalized restriction and its translate forward by \(j\) doublings. Both converge weakly to \(\xi\) by mixing and approximation of densities in \(L^1\). The second equals the translate of the first by \(2^j b\), proving the assertion. In particular for trivial rotation group one has \(2^j b\to0\bmod1\), so \(b\) is dyadic. Once the signed distance to zero stays below \(1/4\), any nonzero such distance doubles until it leaves.

By the axes argument in [§2 of the curve theorem](curve.md), up to complement the arc correspondence is increasing and either diagonal or anti-diagonal. In the diagonal case the local \(x\)-map takes \(\mu\) to a locally equivalent part of \(\nu\). By [Hochman, Theorem 1.1](https://arxiv.org/abs/1008.3548), its continuous derivative lies in a discrete coset on a dense set, so the map is \(x\mapsto a x+b\), \(a>0\). A sufficiently small translation by \(2^{-j}\) inside the source interval preserves the measure class there, by subdividing into dyadic cylinders and replacing prefixes. Conjugation gives the same local property for translation by \(a2^{-j}\) on the target. Hence \(a\) is a dyadic rational. The inverse gives the same for \(1/a\). Thus \(a=2^k\) for an integer \(k\).

Push the local correspondence forward by \(j\) doublings on the target and \(j+k\) on the source. The same mixing argument shows that \(\nu\) is a translate of \(\mu\) by every accumulation point of \(2^j b\). By triviality of the rotation group of \(\mu\) this sequence has one limit, hence a fixed point of doubling. The only such point is zero. This proves equality of the full laws and dyadicity of the intercept.

## 2. Anti-diagonal arcs force finite memory

Write \(x\mapsto h(x)=u(F_\mu(x))\) for the new abscissa in this case. On a closed dyadic cylinder \(I_w\) strictly inside the arc domain, \(h\) pushes ordinary length to a measure equivalent to \(\nu\) on its image. Use the parametrization \(H(x)=h(b_w x)\) on the whole unit interval. The maps \(H b_i H^{-1}\) for \(i=0,1\) preserve the local measure class of \(\nu\). As in [G1](curve.md) their derivatives at \(H(x)\), for nondyadic \(x\), are
\[
                  g_i(z)\,v(iz)/v(z),\qquad
 v(z)=u'(F_\mu(b_w x))\,g_w(z),\quad x=x(z),
\]
where \(g_w\) is the product conditional probability of the fixed prepended word \(w\). The compact-set extension and self-equivalence argument of G2 shows that these ratios belong to one lattice \(2^{\mathbb Z/N}\). They are positive continuous functions of \(z\), hence depend on fixed finite prefixes. The positive function \(1/v\) solves the same normalized recursion as in G2, so also depends only on a finite prefix. Thus both conditional probabilities \(g_i\) have finite memory. The inverse arc gives the same conclusion on the target. This contradicts the infinite-memory assumption.

## 3. Verifying the conditions for heat processes

The strictly positive heat kernel gives mixing and exponential loss of initial conditions. The conditional probabilities are continuous by [the uniform forgetting proof](../dcet-fractals-chaos/approximation.md) in reverse time. To check infinite memory, the Gram construction in [I1](inverse.md) shows that the rank of the past-future word matrix across a central blank is the dimension of a closed space containing every polynomial in \(p\). It is infinite by nonconstancy and connectedness. A finite-order Markov process has finite rank, since conditioning on its last fixed number of symbols separates the past and future.

## 4. One extreme cylinder excludes every rotation

Let \(K\) be the heat step and \(p_i\) the positive likelihoods. Use \(B_i=K^{1/2}M_{p_i}K^{1/2}\), positive compact self-adjoint operators with strictly positive continuous kernels. Write \(b_i=\|B_i\|\), \(b=\max b_i\). Each top eigenline is simple with a strictly positive eigenfunction: absolute values increase the quadratic form strictly on sign-changing vectors, the eigen-equation enforces strict positivity, and two independent top vectors would supply an orthogonal pair. The top lines differ. Otherwise the common positive vector would be an eigenvector of \(K=B_0+B_1\), hence proportional to one. Injectivity of \(K^{1/2}\) would then imply constant likelihoods. Compactness now gives \(\|B_0 B_1\|=\|B_1 B_0\|< b^2\), since equality would require a common maximizing vector.

Choose a symbol \(i\) with \(b_i=b\). A run of length \(j\) of that symbol has mass \(\langle1,B_i^j1\rangle\ge c b^j\) by the positive eigenfunction. Its dyadic interval abuts zero on the circle from one side. On any word of length \(j\) with \(k\) changes of digit, disjoint adjacent switches number at least \(k/2\), so its mass is bounded by \(b^j\theta^{k/2}\), where \(\theta=\|B_0B_1\|/b^2<1\). A length-\(2^{-j}\) interval at any nondyadic point has mass \(o(b^j)\), since the at most two neighboring cylinders must share prefixes tending in length to infinity and every nondyadic expansion changes digit infinitely often. Thus any circle rotation preserving \(\mu\) moves zero to a dyadic point. A nonzero such symmetry generates the half-turn, making the first digit fair given its tail and therefore the whole law independent. This contradicts the positive covariance in [Theorem G](curve.md). The local theorem follows.

## 5. What the local arc determines

For increasing orientation, equality of laws implies that the horizontal map \(x\mapsto 2^k x+b\) is a dyadic prefix replacement on a sufficiently small subinterval. In fact an open subarc contains a dyadic cylinder mapped to another dyadic cylinder by that map. The second coordinate need not be affine. Its derivative on such a cylinder is a ratio of conditional prefix probabilities. These derivative ratios must descend continuously from binary tails to the real interval. This last condition can further restrict which arcs of one curve are equivalent to each other.

A fixed orientation of the plane removes the need to exclude finite memory. Calibration of time still matters for recovery of the absolute Riemannian metric.
