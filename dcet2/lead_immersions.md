# Immersed observations recover a canonical smooth base

At all positive-gap orders, an immersive finite band determines a closed smooth manifold, not just its differential rank or a joint distribution. Self-intersections of the measured image are allowed. The result also classifies comparisons with *other smooth manifolds of arbitrary dimension*. In particular it does not assume that those competitors have immersive bands, covering maps or given correspondences.

## 1. Statement

Take the one-step record at \(s>0\) on a smooth closed connected Riemannian manifold \(X\) of dimension \(d>0\) with probability volume. Observe \(1,f_1,\ldots,f_m\), real orthonormal eigenfunctions including a nonconstant letter. Write \(F=(f_1,\ldots,f_m)\), \(L_X=-\operatorname{div}\nabla\), \(K_s=e^{-sL_X}\). The observed functions may be a whole cutoff but the geometric result needs only this finite list. Assume \(F\) is an immersion everywhere. We test all lengths and all strictly positive integer gaps of one step, in the same identification of the named letters and their energies. With an unmarked band allow an orthogonal identification preserving the unit and the restricted heat action. The reached space \(\mathcal H_X\) is the closure of the propagated half words including the unit.

**Theorem I.** There is a uniquely determined closed connected Riemannian manifold \(Y\) with an immersive tuple \(F_Y\), up to marked isometry, with the following properties.

1. There is a finite Riemannian covering \(p:X\to Y\) with \(F=F_Y\circ p\). The reached space is exactly \(p^* L^2(Y)\). Its orthogonal projection is uniform averaging over the fibers. In particular the reached space is closed under absolute values and supports the pointwise multiplication of its bounded functions.
2. A second smooth closed connected Riemannian manifold \(Z\) with identified real eigenletters of the same energies has this record if and only if there is a smooth onto Riemannian submersion \(q:Z\to Y\) with minimal fibers and \(F_Z=F_Y\circ q\). This map is unique for the identification. The Gram isometry onto the reached space in \(Z\) is pullback. For complete bands impose in addition the absence of any further eigenfunctions at or below the cutoff.
3. Thus among all smooth competitors the least dimension is \(d\) and the possible dimensions are precisely the integers \(\ge d\). At dimension \(d\) the competitors are finite Riemannian covers with the indicated spectral condition. Among immersive ones the metric and tuple are unique precisely up to such admissible covering. The smooth dimension and the covering degree given the total Riemannian volume of \(X\) satisfy
\[
   d=2\lim_{\lambda\to\infty}\frac{\log N_{\rm reached}(\lambda)}{\log\lambda},
       \qquad \deg p=\frac{\operatorname{vol}_g X}{\operatorname{vol}_g Y}.
                                                               \tag{I1}
\]
The volume of \(Y\) is given by the usual leading Weyl coefficient at the specified time scale.

The assumption is weaker than point separation by the observed band. No closure of the reached space under arbitrary function products or positivity of the smooth intertwiner is included in the test. In [the earlier reverse direction](../dimensions_20261227/intrinsic_reverse.md), conull separation by known multiplication operators was a sufficient way to make such a base recognizable. Here the lifted relations themselves are constructed. The proof applies also to smooth heat data arising from a family of steps, since one step suffices, and a minimal-fiber submersion intertwines every time.

## 2. Local form of an intertwiner

The following local fact will be used twice. Suppose \(Y'\) is a closed smooth \(d\)-manifold with immersive tuple \(F'\), and \(Z\) has any dimension and smooth tuple \(G\) with \(G(Z)\subseteq F'(Y')\). Let \(T:L^2(Y')\to L^2(Z)\) be bounded, preserving the unit, intertwining the Laplacians on their domains and the corresponding letter multiplications. Assume these tuples have the same eigenvalue list. They need not generate the full function spaces. All assertions below are for real functions, with complexification optional.

Fix \(z_0\), let \(b=G(z_0)\) and list \(y_1,\ldots,y_s\) over \(b\). The fiber is finite by compactness and local injectivity. Choose a linear projection \(A:\mathbb R^m\to\mathbb R^d\) invertible on each of the finitely many image tangent spaces. The product of the required nonzero minors is a nonzero polynomial in \(A\). By local inversion there are disjoint patches around the \(y_i\) where \(A F'\) is a coordinate system. A neighborhood of \(b\) has all its inverse images within smaller such patches, by compactness of the complement. Over a neighborhood of \(z_0\) put
\[
                    q_i(z)=(AF'|_{\text{patch }i})^{-1}(A G(z)).
\]
Take the patches and outer and inner neighborhoods small enough that all these maps are defined. Their outputs need not initially satisfy the full equation \(F'\circ q_i=G\).

Laplacian intertwining sends smooth inputs to smooth functions continuously, by the domain descriptions of all powers and elliptic estimates. The multiplication relation extends from polynomials to continuous functions of the tuple by uniform approximation on the compact union of the images. Use smooth cutoffs \(\zeta_i\) supported in the disjoint patches, equal to one on the smaller patches. On a smaller neighborhood the pointwise formula
\[
                       (Tu)(z)=\sum_i a_i(z)u(q_i(z)),
                       \qquad a_i=T\zeta_i                       \tag{I2}
\]
holds for every smooth \(u\). Indeed insert a smooth cutoff of \(F'\) about \(b\) which equals one on the tested \(G\)-values. Split \(u\) into the sheet cutoffs there. Near the relevant points, the value on each sheet times its cutoff is the cutoff times a smooth function of \(A F'\), extended by another cutoff in these \(d\) coordinates. The multiplication relation gives (I2) almost everywhere and then everywhere by smoothness. In particular \(\sum_i a_i=1\). Applying the letter relations to individual summands gives \(a_i(F'\circ q_i-G)=0\). Applying the differential relation to a cutoff constant on the smaller patches gives \(L_Z a_i=0\) on that neighborhood.

The coefficients are locally constant in every dimension. Indeed, by the argument in [IC2](review_immersions.md), the function
\[
                      \sigma(z)=\sum_i a_i(z)^2
\]
is intrinsic. It is the sum of the squared masses of the distinct atoms of the signed functional \(u\mapsto(Tu)(z)\). Inactive sheets have zero coefficients. It is smooth in these charts, and \(L_Z\sigma=-2\sum_i |da_i|^2\). Integration on compact \(Z\) proves the assertion.

On an active sheet use smooth inputs supported in that patch. Dividing by its nonzero constant coefficient gives \(L_Z(u\circ q_i)=(L_{Y'}u)\circ q_i\) locally. Comparison of the second-order terms yields
\[
                  dq_i\,g_Z^{-1}dq_i^*=g_{Y'}^{-1}\circ q_i .
                                                               \tag{I3}
\]
Thus the map there is a Riemannian submersion. These equations are local. We next show how to make the selected sheets global.

## 3. Applying the local formula to the reached projection

On \(X\) the reached space reduces \(K_s\). It reduces each observed multiplier since applying it and then \(K_s\) preserves the space, and \(K_s\) is injective on the reducing complement. The self-adjoint projection \(E\) onto \(\mathcal H_X\) therefore commutes with \(K_s\), its spectral functions including the Laplacian, and the letters. Also \(E1=1\). Use (I2) with both manifolds \(X\) and \(T=E\).

When both dimensions are \(d\), each active map \(q_i\) is a local isometry preserving \(F\). These conclusions concern smooth functions and retain the exceptional fibers.

The nonzero pairs \((x,q_i(x))\) define a closed finite relation \(R\subset X\times X\). Indeed each local description exhausts all possible nonzero pairs over that neighborhood by the compactness argument, the listed graphs are closed there, and evaluation on individual sheets uniquely recovers their nonzero coefficients. Its first projection is a finite covering. Its second is locally isometric as well. Add the diagonal and inverses and take the equivalence relation \(\sim\) generated by these pairs. The number of points in a fiber of \(F\) is uniformly bounded by a finite cover of \(X\) by patches of injectivity. Hence in forming the closure under composition one needs only bounded-length chains, all of which lie in that same fiber. The resulting relation is compact and locally a union of finitely many graphs of local isometries. Graphs meeting at a pair coincide near that pair, by applying a patch of injectivity of \(F\) at the output. Equivalently use the fiber products of the two finite coverings to list the composites, discard repeated germs and shrink the neighborhood.

Consequently the quotient \(Y=X/{\sim}\) is a compact Hausdorff smooth manifold. To see the chart assertion explicitly, choose a small patch at one point whose images under the finitely many maps to its class are disjoint, shrinking to ensure they exhaust all equivalent points of each point in the patch. The patch maps homeomorphically to an open subset of the quotient, since saturations of open sets are open. Transitions are local isometries, giving the quotient metric and the asserted covering. The tuple descends and remains immersive.

Fiber-constant functions form a closed space reducing the heat and the measured multipliers, containing the unit. Indeed the covering pulls back the smooth eigenfunctions on \(Y\) to eigenfunctions on \(X\), and its normalized volume pushes forward to probability volume. Thus they include \(\mathcal H_X\). Conversely on smooth fiber-constant functions (I2) and \(\sum_i a_i=1\) give \(Eu=u\). Density gives equality. In particular \(Y\) has full reached space and its band is complete whenever \(X\)'s was, since any extra low direction would pull back. This also proves the averaging description without having assumed a positive projection.



## 4. Arbitrary smooth competitors

Let \(Z\) be such a competitor. By [the Gram rule](lead_frame.md) at all orders there is a unital isometry from \(L^2(Y)\) onto the reached subspace of \(Z\), intertwining the prescribed heat, hence the Laplacian, and all observed multiplications. The last assertion uses injectivity on the smooth target as well. The simultaneous distribution of the tuple is the same, by evaluating the resulting multiplication polynomials on the unit, and both measures have full support. Thus \(F_Z(Z)=F_Y(Y)\). Apply Section 2 to this isometry.

Consider the germs of the active maps at each point. There is at least one by (I2), and only finitely many by compactness and local injectivity of \(F_Y\). Each nonzero coefficient stays nonzero on its connected chart. This definition is intrinsic since on overlap the same branch has the same coefficient by testing a smooth function equal to one on that image patch and zero on the other patches. Two maps agreeing in value agree locally by injectivity of the tuple on a small image patch. Hence the active germs give a finite covering \(p':\widehat Z\to Z\) with a global evaluation map \(\widehat q:\widehat Z\to Y\). Equip the cover with the pullback metric. The evaluation map is a Riemannian submersion, onto on each connected component by openness and compactness, and intertwines the Laplacians there.

Every such submersion preserves the normalized measures. In fact the smooth pushforward density of its volume integrates \(L_Y u\) to zero by the Laplacian identity and integration upstairs. The density is smooth by integration in local submersion coordinates with a finite partition of unity. Its normalized value is therefore one by connectedness. The classical formula for the Laplacian under a Riemannian submersion gives minimal fibers here. Directly, in an adapted orthonormal frame the horizontal trace of the Hessian of \(u\circ\widehat q\) is the lifted base trace, by the Koszul formula on horizontal lifts. Each vertical diagonal entry equals minus the differential of the lift on the horizontal part of the corresponding vertical acceleration. The summed difference vanishes for all \(u\) precisely when the horizontal mean curvature vector of the fibers is zero.

Now compare any two active branches at a point. On the fiber product \(\widehat Z\times_Z\widehat Z\), each of the two evaluations is an onto Laplacian-intertwining Riemannian submersion on each component, with identical observed tuple. Thus they have identical pullbacks of every generating half word of \(Y\), by starting at the unit, multiplying letters and applying heat. Intertwining the heat follows first on eigenfunctions and then by the isometry on \(L^2\). Since these words span densely in \(L^2(Y)\), the pullbacks agree on all smooth functions, pointwise by continuity. The branches must agree. This proves existence and uniqueness of the map \(q:Z\to Y\), and (I2) now identifies the isometry with ordinary pullback. The same argument works between any two candidate maps, regardless of whether they were obtained from active germs.

The converse follows by the same Hessian and pushforward calculations. The pullback of a comparison preserving all positive-gap words does not add any condition to those words. Completeness of a prescribed cutoff is the separate statement that the complement to pullback has no eigenfunction at or below the cutoff.

## 5. The two dimension questions

Every smooth competitor has dimension at least \(\dim Y=d\) by (I3). At equal dimension the map is a proper local isometry and hence a finite Riemannian covering. Conversely \(Y\) itself works. Adding any compact connected factor of any positive dimension with first positive eigenvalue above the cutoff gives all larger dimensions by a product projection. The fully reached base of minimum dimension is unique up to marked isometry since its reached space is all of \(L^2\) and every further covering of degree greater than one has a proper space of fiber-constant functions. Equivalently apply the construction to a second fully reached base and compose the resulting pullbacks, which are the identity on generating words and hence on all smooth functions. The volume and dimension in (I1) follow from covering degree and the Weyl law.

In particular the smooth comparison problem for immersed bands is completely decided once one fully reached base is available. An intrinsic criterion with no predetermined base is obtained by [the full-reach recognition theorem R](../dimensions_20261227/intrinsic_reverse.md) on the reached space itself. Require the recovered smooth model to have its original tuple immersive, normalized volume, and the correct complete cutoff. Necessity now follows from Section 3. For sufficiency use the recovered model. The criterion can retain the operator search over auxiliary multiplication coordinates in R. They are not given as part of the data.

For the discrete problem the observation words in \(X\) and \(Y\) agree, including any prescribed sublist, so their admissible separated models and their least placement dimensions are identical at the same cutoff. Thus the intrinsic \(d\), rather than the dimension of a smooth enlargement, is the natural lower bound at all orders. It is achieved as a rank bound by the differential test and yields \(n\ge d\) for arbitrary fixed times by [CG](../dimensions_20261227/curvature_growth.md). With more than \(d\) independent times the lower bound is \(n\ge d+1\), by the finite spectral row argument and [CA](../dimensions_20261227/curvature_general.md).

In the infinite-time problem on a compact positive interval, Theorem I removes the absolute-value hypothesis of [SG](../dimensions_20261227/spectral_graph.md) for all immersive tuples. With simple reached spectrum, a finite Euclidean placement exists exactly when the reached spectral interaction graph has uniform polynomial growth. This uses SG alone on the recovered base. The theorem does not require the original \(X\) to be this base.
