# Exact classification on every closed locally homogeneous three- and four-manifold

## 1. Result

The following classification treats all locally homogeneous Riemannian metrics in these dimensions, including finite quotients with singular observed tuples and metric quotients with irrational twisting in the deck action.

Take a smooth closed connected locally homogeneous Riemannian manifold \(M\), with \(d=3\) or \(4\), probability volume and nonnegative Laplacian. Use the full observation protocol of [V](lead_valence.md). The complete nonconstant band \(F\) has the property that its unital algebra under sums, products and gradient inner products \(\Gamma\) attains differential rank \(d\) at **one point**. This is a condition on the effective observations. Arbitrary complete embedding cutoffs satisfy it.

The ordinary separated comparison is required at all orders, with arbitrary nonempty ordered compositions of the specified heat steps in the gaps. The least positive Euclidean placement dimension \(n_*\) has either of two meanings.

* Prescribe any fixed infinite set of times in a compact positive interval with a common finite jump cap.
* Minimize over \(n\) admitting some finite time list of rational rank greater than \(n\), with the list itself free.

The fixed positive spacing is arbitrary. Every upper construction below gives the complete cutoffs, a common probability, a common band identification and positive semidefinite reversible stochastic steps on the full lattice. These constructions also work at every prescribed finite positive list. In the negative cases a **prescribed finite list of rational rank \(r\)** is excluded here in dimensions \(n<r\) only.

**Theorem GH.** The minimum is \(d+1\) precisely when the universal Riemannian cover is one of the following, and is infinite otherwise.

| Dimension | Universal Riemannian cover in a finite case |
|---|---|
| Three | Euclidean \(\mathbb R^3\), round \(S^2\times\mathbb R\), or a Berger three-sphere including round |
| Four | Euclidean \(\mathbb R^4\), round \(S^2\times\mathbb R^2\), round \(S^2\times S^2\), round \(S^4\), Fubini–Study \(\mathbb{CP}^2\), or a Berger three-sphere times \(\mathbb R\) |

Products mean Riemannian products and the positive constant scales of the factors may be chosen independently. Here a Berger three-sphere is the unit \(S^3\subset\mathbb C^2\) with the round horizontal and vertical directions of its Hopf fibration scaled by any two positive constants. The table is about the metric of the universal cover. It does not require the compact manifold to be a globally homogeneous space or a global product.

A useful consequence applies without any classification hypothesis on the total isometry group. Suppose the universal Riemannian cover is \(SU(2)\times\mathbb R\) with a left-invariant metric. Use the ordinary Euclidean coordinates on \(\mathfrak{su}(2)^*\) in which the bracket on the Lie algebra is twice the cross product, and a fixed coordinate on the central line. Write the dual quadratic form as
\[
                  \begin{pmatrix} A&v\\ v^\top&c\end{pmatrix},
        \qquad A=A^\top,\quad c>0,\quad A-vv^\top/c>0 .             \tag{GH1}
\]
Then the minimum is five if and only if either \(A\) is scalar, or \(A=aI+\delta ee^\top\) with \(|e|=1\), \(\delta\ne0\), and \(v\in\mathbb R e\). This criterion includes arbitrarily large departures from the round metric consistent with positive definiteness. For \(SU(2)\) omit the central column and take precisely the matrices with a repeated eigenvalue.

## 2. Excluding asymptotic geodesics even on an infinite cover

Here is an obstruction whose proof uses no global homogeneity assumption on the quotient. The general [AG3](audit_gd.md) also rules out distinct synchronized asymptotic state pairs on the compact manifold, including singular trajectories. Call two affinely parametrized complete geodesics \(\gamma_1,\gamma_2\) in a Riemannian cover synchronized and asymptotic if
\[
                        d(\gamma_1(t),\gamma_2(t))\longrightarrow0
                                 \quad(t\longrightarrow+\infty).
\]
Their initial velocities need not have the same footpoint. Under the full-rank hypothesis and a finite high-rank comparison, every pulled-back gradient-algebra function has a finite trigonometric expansion along each of them, by [V](lead_valence.md). Their difference tends to zero by uniform continuity downstairs, hence vanishes identically by taking the long-time Fourier mean against each of its frequencies separately.

In particular no nonidentical such pair can occur on a **homogeneous** Riemannian cover. Fix a point having a neighborhood on which the projected tuple of \(d\) independent gradient-algebra functions is injective, using a sufficiently small evenly covered ball and the inverse function theorem. At any sufficiently large time \(T\) choose an isometry of the homogeneous cover carrying \(\gamma_1(T)\) to the center of this ball. The images of **both** complete geodesics are still geodesics and still asymptotic, even if the isometry does not respect the deck action. The preceding argument therefore makes their positions agree on a neighborhood of \(T\), since both positions stay inside the same injective patch there. By uniqueness of the geodesic equation the original curves coincide. This argument bypasses both recurrence on a noncompact cover and any need to identify observations at singular points. Alternatively the saddle of Section 3 contradicts the pointwise derivative bound [GD3](geo_final_dynamics.md) or its [uniform version GU](lead_uniform.md) via the exponentially expanding linearization of the body equation at the saddle.

## 3. The body-momentum obstruction

Consider (GH1) with or without the central line. Write the momentum coordinates as \(p\in\mathbb R^3\) and \(\nu\in\mathbb R\), setting \(\nu=0,v=0\) in the three-dimensional case. The left-trivialized Hamiltonian is
\[
                 2H=p^\top A p+2\nu v^\top p+c\nu^2 .
\]
The body velocity is \((A p+\nu v,v^\top p+c\nu)\). A variation with left logarithmic variation vector \(w\) changes the group body velocity by \(\dot w+[A p+\nu v,w]\). Integrating the first variation by parts gives
\[
                     \dot p=2p\times(Ap+\nu v),\qquad \dot\nu=0 . \tag{GH2}
\]
In particular \(|p|\) is constant and the reduced flow on the unit two-sphere of \(p\) is a nonsingular scalar multiple of the Hamiltonian flow of
\[
                      h_\nu(p)=\tfrac12p^\top A p+\nu v^\top p
\]
relative to its area form.

If this last function has a nondegenerate saddle for any \(\nu\), a nonconstant solution approaches the saddle \(p_0\) exponentially as \(t\to+\infty\). For an elementary verification use smooth Morse coordinates \(a,b\) at the saddle with \(h_\nu-h_\nu(p_0)=ab\). The two coordinate axes are invariant and the equations along them are \(\dot a=\pm h(a,0)a\) and \(\dot b=\mp h(0,b)b\), where a single smooth factor \(h\) is strictly positive near zero after fixing signs. One axis is contracting with exponential rate bounded below. Compactness gives the full solution in both time directions.

Reconstruct the geodesic \(g(t)\) on the product group. Its left body velocity \(U(t)\) differs by an exponentially integrable amount from the constant \(U_0\) at \(p_0,\nu\). Equip the group temporarily with the bi-invariant product metric from the round sphere and the ordinary real line. The speed of \(g(t)\exp(-tU_0)\) in this metric is \(|U(t)-U_0|\), by translating the derivative and using adjoint invariance. This curve converges by completeness to some \(g_\infty\). Thus \(g(t)\) and \(g_\infty\exp(tU_0)\) are synchronized and asymptotic in the bi-invariant metric. Both metrics are left invariant and therefore uniformly equivalent. The second curve is an actual geodesic for the original metric since \(p_0\) solves (GH2). Their body velocities differ, so this violates Section 2.

There is a saddle in all the cases to be excluded.

* If \(A\) has three distinct eigenvalues, take \(\nu=0\) and the middle eigendirection. The restricted Hessian has opposite signs at that critical point.
* If \(A=aI+\delta ee^\top\), \(\delta\ne0\), and \(v\) has a nonzero perpendicular component, choose coordinates \(e=e_3,\ v=(b,0,f)\), \(b>0\). Parametrize \(p\) near the equator by height \(z\) and azimuth \(\phi\). Omitting the constant \(a/2\),
\[
              h_\nu=\tfrac12\delta z^2+\nu(b\sqrt{1-z^2}\cos\phi+fz).
\]
At \(\phi=0\) and small \(\nu\) of the sign of \(\delta\), the height equation has a critical point \(z(\nu)\to0\) by the implicit function theorem. The mixed derivative vanishes there, the height second derivative has sign \(\delta\), and the azimuthal one has opposite sign. This is again a nondegenerate saddle.

These exclusions work for every compact quotient with that local metric.

## 4. Removing the compatible cross terms

In the remaining cases \(A'=A-vv^\top/c\) has a repeated eigenvalue, with symmetry under rotations about \(v\) when \(v\ne0\). Complete the square in the cometric:
\[
                 2H=p^\top A' p+c(\nu+p^\top v/c)^2 .
\]
Take on \(SU(2)\times\mathbb R\) the product metric with cometric \(A'\oplus c\). The diffeomorphism
\[
              (q,t)\ \longmapsto\ (q\exp(t v/c),t)
\]
sends the central coordinate field to the central field plus the left-invariant field \(v/c\). It preserves the \(A'\)-cometric on each group slice since the right multiplication rotates the body basis by an adjoint rotation preserving \(A'\). Therefore its pushforward is the metric of (GH1). A fixed Lie automorphism rotating the repeated-eigenvalue axis puts \(A'\) into the usual Berger form, because the flow of that left-invariant unit axis on the round group is a circle Hopf action. The proof includes \(v=0\), when no shear is needed. This establishes the local positive forms.


## 5. Why these are the only local geometries needed

We specify the classification input. The tables in [Isenberg, Jackson and Lu, *Ricci flow on locally homogeneous closed 4-manifolds*, Section 1.1, pp. 2–3](https://arxiv.org/pdf/math/0502170#page=3) list the three- and four-dimensional simply connected homogeneous geometries with compact quotients and their minimal transitive groups, in the sense of that paper. For dimension four the alternative between symmetric and left-invariant geometries is also recalled in [*Homogeneous generalized Einstein manifolds in dimension four*](https://onlinelibrary.wiley.com/doi/full/10.1002/mma.7698). We use the classification of the covering geometries, not any claim about the evolution of their metrics. Only the following reduction is needed.

* A contractible universal cover makes \(M\) aspherical. By [AT](lead_lifts.md) a high-rank comparison in the present full-rank setting requires flatness. These groups include all simply connected solvable entries, the hyperbolic and complex hyperbolic entries without a compact factor, the universal cover of \(SL(2,\mathbb R)\) and its product with the line. In the \(SL(2,\mathbb R)\) case the contractible manifold structure follows by the triangular-orthogonal decomposition and lifting the circle.
* The noncontractible symmetric products in the tables with a two-sphere factor have split metrics. In the minimal-action models for \(S^2\times\mathbb R^j\), \(S^2\times S^2\), and \(S^2\times\mathbb H^2\), the sphere isotropy rotates its tangent plane and fixes the complementary directions, excluding invariant mixed terms. The sphere metric is round at a fixed scale. The hyperbolic product is impossible by [SA](audit_surface.md) or by its synchronized asymptotic geodesics. Indeed two distinct vertical lines of the hyperbolic upper half-plane at height \(e^t\) approach each other synchronously. The remaining products have the upper bound by SA, including arbitrary deck rotations.
* The indivisible compact symmetric models \(S^4,\mathbb{CP}^2\) have, up to scale, the metrics shown in the table. The isotropy is transitive on the tangent unit sphere. Compactness of the universal cover makes any deck group finite. The upper argument on finite covers follows below.
* All remaining noncontractible geometries in these dimensions have universal cover \(SU(2)\) or \(SU(2)\times\mathbb R\) with a left-invariant metric. Sections 3–4 give their exact local exclusion.

These cases include nonorientable quotients and use no global homogeneity of \(M\).

## 6. Lifting the positive comparison on Berger space forms and twisted suspensions

Here are the details needed for finite quotients and for infinite twisting along a line. The ordinary round three-sphere has angles of a pair of complex coordinates. Write \(l\) for the nonnegative harmonic degree, \(u,v\in\mathbb Z\) for its two character weights and use the real orthonormal basis from conjugate pairs. The complex weight space in a fixed degree is one dimensional when
\[
          |u|+|v|\le l,\qquad l-|u|-|v|\text{ is even},
\]
and zero otherwise. Indeed the monomials of fixed weight have the minimum-weight factor times a polynomial in the two squared radii of degree \((l-|u|-|v|)/2\). Subtracting the lower-degree multiples of squared radius leaves one harmonic. The Berger cometric in these coordinates is the round one times \(a>0\) plus \(\delta\) times the square of the Hopf generator, \(a+\delta>0\). Its normalized volume is round because the Hopf generator has constant round norm. The energies are
\[
                            a l(l+2)+\delta(u+v)^2 .              \tag{GH3}
\]
They plus one are comparable to \((1+l)^2\) even when \(\delta<0\). Multiplication by each fixed harmonic changes both weights by its own, and changes degree by at most its own degree, using polynomial multiplication and the adjoint with the conjugate multiplier. These statements include the round case.

If there is no real-line factor, this gives a finite cover of \(M\) with three nonnegative bounded-change labels \((l,|u|,|v|)\) of bounded multiplicity. If the universal cover is \(B\times\mathbb R\) with \(B\) a Berger three-sphere, every deck isometry preserves the splitting. A parallel field on the simply connected compact factor would have an exact dual one-form, impossible by the maximum principle for a smooth function with nonzero constant gradient norm. Thus the parallel line is intrinsic. The image of the deck group in the line isometries is discrete with finite kernel: a bounded set of translations together with the compact isometry group of \(B\) lies in a compact set of isometries of the product. Proper discontinuity gives finiteness there. Compactness of the quotient yields a translation subgroup of finite index in the image. Taking a preimage of a positive generator and then a positive power gives a cyclic subgroup of finite index with generator
\[
                          (q,t)\mapsto(Rq,t+T),\qquad T>0 .
\]
By compactness of the Lie isometry group of \(B\), after a power \(R\) belongs to its identity component. By changing coordinates by an isometry of \(B\) one may suppose \(R\) is diagonal in the two complex coordinates used above. For the round metric this is the two-plane normal form of an orthogonal orientation-preserving transformation. For a nonround Berger sphere, the identity component is \(U(2)\). For clarity, \(U(2)\) acts effectively isometrically and transitively. At a point the Ricci tensor has a unique axial eigenspace when the metric is not round. Rescale to a unit horizontal metric and vertical length \(s\ne1\). The orthonormal frame with cyclic bracket constants \(2/s,2/s,2s\) has Ricci eigenvalues \(4-2s^2,4-2s^2,2s^2\), by the Koszul formula
\[
     2\langle\nabla_{E_i}E_j,E_k\rangle
       =\langle[E_i,E_j],E_k\rangle-\langle[E_j,E_k],E_i\rangle+
                                      \langle[E_k,E_i],E_j\rangle .
\]
Equivalently with cyclic constants \(a_i\) the diagonal Ricci entries are \(\tfrac12(a_i^2-(a_j-a_k)^2)\) by substitution. The isotropy thus has dimension at most one, since its derivative is faithful and preserves this axis. This proves the identity-component assertion. Unitary diagonalization gives the stated coordinates.

Write the rotational angles of \(R\) as \(2\pi(\alpha_1,\alpha_2)\), with arbitrary real \(\alpha_i\). On the finite cover obtained from the cyclic subgroup the complex basis is given by
\[
        Y_{l,u,v}(q)
          \exp\left(\frac{2\pi i}{T}(j-\alpha_1u-\alpha_2v)t\right),
                      \qquad j\in\mathbb Z .
\]
Here the line is parametrized by arclength. The phase cancels the monodromy. On a fundamental strip the basis is complete by the harmonic decomposition followed by an ordinary shifted Fourier basis at each \((l,u,v)\). The energy is (GH3) plus the square of the displayed line frequency. It plus one is comparable to the square of one plus the largest of the four labels \((l,|u|,|v|,|j|)\). The integer \(j\) adds under multiplication of nonzero terms since \(u,v\) add. After passage to real basis elements the absolute weights change by a bounded amount for fixed finite spectral multipliers. This gives the four labels even for irrational monodromy.

Finally apply [the commuting extension version of SF](../dimensions_20261227/duality_max_frame.md) to each finite covering just obtained. The original \(L^2(M)\) embeds isometrically by pullback in probability volumes and then expansion in the covering basis. Multiplication by the lifted original band is a commuting bounded matrix family on that basis, with finite label changes since the lifted band is a finite spectral sum. Its joint spectrum is exactly the compact image of the original band, since the covering is onto. This verifies the commuting hypothesis of SF. Possible extra low levels on the cover do not enter the observed cutoff downstairs. SF removes the low redundant rows and implements the prescribed whole cutoff of \(M\). For \(S^4,\mathbb{CP}^2\) use their covering bases of [D §§7.2,7.4](../dimensions_20261227/duality_max.md) with the same SF argument. For a flat quotient or the products covered by SA use those theorems directly. Thus all positive cases have one common realization in \(d+1\) coordinates on the entire positive compact interval. The lower bound follows from [C](../dcet2/lead_cost.md) at rank \(d\). This finishes GH.

## 7. Dimension and regularity qualifications

The classification is intrinsic to the metric of a closed locally homogeneous manifold in dimensions three or four under a full-rank condition somewhere. The requirement that the smooth band be complete is imposed throughout. When \(r\) is fixed below a proposed dimension the argument forbidding synchronized asymptotic geodesics no longer follows from the comparison. In particular the negative cases are not universal one-step exclusions. At finite observation depth there is no conclusion of this type from the present proof. Conversely, the positive common realizations actually work on every prescribed positive compact interval regardless of the arithmetic of the list, at fixed positive microscopic separation.


## 8. A higher-dimensional product consequence

**Corollary GHP.** Let \(M\) be closed connected of any positive dimension \(d\), with the same high-rank and full-gradient-at-one-point assumptions as in Section 1. Suppose the universal Riemannian cover is a product of Euclidean space and finitely many compact simply connected homogeneous factors of dimensions at most four. The exact minimum is \(d+1\) if every three-sphere in this decomposition is Berger up to isometry. Otherwise it is infinite. This permits arbitrary monodromy in the deck action. The other compact factors are round two-spheres, round four-spheres, Fubini–Study projective planes and products of round two-spheres.

**Necessity.** The compact covering factors are themselves compact quotients in the classification tables of Section 5. A non-Berger three-factor has the synchronized asymptotic pair of Section 3. Hold the other factors fixed and use transitivity on the entire product in Section 2. This excludes that factor. The upper list for the remaining ones is exactly the table. The lower bound \(d+1\) follows from [C](../dcet2/lead_cost.md).

**Sufficiency.** By uniqueness of the de Rham decomposition, a finite-index deck subgroup preserves the individual irreducible factors and the Euclidean factor. Its projection to the Euclidean isometry group is discrete, cocompact and has finite kernel because the remaining isometry groups are compact. If the Euclidean factor has dimension \(b>0\), the first Bieberbach theorem gives a finite-index translation lattice, as used in [D §7.1](../dimensions_20261227/duality_max.md). After passage to its inverse image, then to the centralizer of the finite kernel, commutators lie in a fixed finite central subgroup. Choose lifts of translation generators in this last subgroup and replace them by a common power divisible by the exponent of the central kernel. These powers commute by the central commutator identity. They generate a copy of \(\mathbb Z^b\) of finite index since the projected translation lattice has finite index and the kernel is finite. The closure of their projected rotations on the compact factors is a compact abelian Lie group, so one more finite-index step places them in a connected torus. Take angular coordinates about a maximal torus on each factor. The case \(b=0\) uses the original product cover directly.

The factor bases of [D §§7.2–7.4](../dimensions_20261227/duality_max.md) and Section 6 can be made simultaneous eigenbases for the applicable torus rotations, with exactly the factor dimension in nonnegative labels and bounded label multiplicities. For the two-sphere use degree and azimuthal weight. For the four-sphere fix two mutually orthogonal rotation planes in \(\mathbb R^5\), leaving the fifth coordinate fixed. Start the separated chain on their \(S^3\) with \((l,|u|,|v|)\) from Section 6 and adjoin the final total degree \(j\ge l\) in the fifth coordinate. The harmonic extension at each \(j\) preserves the weight. Multiplication at the two spherical degrees has bounded displacement by separation of the latitude integral and the degree tests in D. For the projective plane take the round \(S^5\subset\mathbb C^3\) Hopf lift with the separate three rotations modulo the common phase. On this lift use the two spherical degrees from \(S^3,S^5\) and the two absolute angular weights from the first two coordinates. The third is determined before taking absolute values by zero sum. Multiplication has the same displacement and multiplicity bounds by D. The connected projective isometry group acts by unitary coordinates modulo common phase, as follows also from the rank-one Hermitian projection model and the Fubini–Study distance. The torus is contained in the image of diagonal unitary matrices after conjugation. For \(S^4\) the connected isometry group is \(SO(5)\). For the Berger factors use Section 6.

Write the Euclidean lattice in coordinates \(2\pi\mathbb Z^b\), let the compact torus action of an element \(n\) be given by parameters \(2\pi Bn\) modulo the periods, and write \(\chi\) for the list of compact signed weight indices. Tensor the factor basis functions with
\[
                         \exp(i(j-B^\top\chi)\cdot t),
                                      \qquad j\in\mathbb Z^b .
\]
The extra \(b\) labels are the absolute values of the \(j\)'s. Completeness, metric energy comparability, bounded multiplicity and the displacement estimate are proved exactly as in Section 6, now using a positive definite quadratic form on the Euclidean covectors and the weight-addition rule on each compact factor. Apply SF to the finite cover. This verifies GHP. \(\square\)

The obstruction of Section 2 also applies to one homogeneous Riemannian factor in an otherwise arbitrary universal product. Place any bad asymptotic pair in that factor and fix the other coordinates at the projection of a regular observation patch. Transitivity on the chosen factor alone then moves both trajectories into that patch at a sufficiently late time. This gives a local geometric exclusion in higher dimensions even where the full product upper theorem is inapplicable.
