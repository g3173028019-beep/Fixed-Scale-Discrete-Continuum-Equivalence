# Null vectors, cuts and odd cycles at one positive step

These restrictions concern the actual support graph of a reversible transition \(P\) with positive masses \(w_x\). They apply to all positive-gap realizations of a closed connected smooth source as in [H1](../reconstruction_20261226/countable_boundary.md). Choose \(b\ge2\) independent observed functions \(1,f_1,\ldots,f_{b-1}\) in a finite spectral band, with discrete representatives \(1,g_1,\ldots,g_{b-1}\). Write \(g(x)=(g_i(x))\). The one-step results below assume \(P\ge0\) in the quadratic form sense. For an indefinite reversible \(P\) the cut and odd-cycle tests apply instead to the support of \(P^2\), since \(P^2\ge0\) and \(\ker P^2=\ker P\).

## 1. Local null vectors with a prescribed sign

Let \(U\) be the reached-space isometry, \(h_x=U^*(\mathbf 1_x/w_x)\) its row functionals in the reached smooth space, and \(\mathcal N=\ker P\). In particular \(\int h_x=1\). The defect operators \(M_{g_i}U-UM_{f_i}\) take values in \(\mathcal N\). Their rows are
\[
                     d_{x,i}=(g_i(x)-f_i)h_x.                   \tag{1}
\]
The smooth reached space is invariant under each \(M_{f_i}\), so no further projection is needed in (1).

**Lemma CT1.** Let \(B\) be a nonempty finite set of sites.

1. If the points \(g(x)\), \(x\in B\), lie in a proper affine hyperplane, the restriction of \(\mathcal N\) to \(B\) contains the constant vector 1. In particular this holds whenever \(|B|<b\).
2. If \(|B|=b\) and these points are affinely independent, the restriction of \(\mathcal N\) to \(B\) has codimension at most one.

**Proof.** Every annihilating row \(a=(a_x)\) of this restriction satisfies
\[
          H=\sum_{x\in B}a_x h_x,\qquad
          f_i H=\sum_{x\in B}a_x g_i(x)h_x
\]
by (1). In the hyperplane case some nonzero affine function \(p\) vanishes on all the \(g(x)\), so \(p(f)H=0\). A nonzero finite spectral combination vanishes only on a null set. Indeed it cannot be flat at any point since a polynomial in the local Laplacian isolates each of its finitely many eigenspace components and [unique continuation](https://sites.math.washington.edu/~blwilson/Nodal/Donnelly-Fefferman1988_Article_NodalSetsOfEigenfunctionsOnRei.pdf#page=1) excludes a flat one. At a zero of finite order some derivative of order one less vanishes with nonzero differential, and countably many such hypersurface charts suffice. Independence implies \(p(f)\) is nonzero as a function. Hence \(H=0\) and \(\sum a_x=0\) by integration. Finite-dimensional duality gives assertion 1.

In assertion 2 let \(\ell_x\) denote the affine barycentric coordinates for the \(b\) points. Then \(a_x h_x=\ell_x(f)H\). If \(H=0\), every \(a_x=0\). Otherwise each \(\ell_x(f)\) is nonzero almost everywhere and therefore every \(a_x\ne0\). An annihilator subspace in which each nonzero vector has every coordinate nonzero has dimension at most one. \(\square\)

## 2. A test on every finite cut

Take any partition of the sites into two sets with nonempty finite crossing edge set. Write \(B_+,B_-\) for the sets of incident vertices on its two sides and \(B=B_+\cup B_-\). Define the positive crossing weights \(c_{xy}=w_xP_{xy}=w_yP_{yx}\) and put zero on absent edges. Let \(C\) be the rectangular matrix of crossing weights, with rows indexed by \(B_+\) and columns by \(B_-\).

**Theorem CT2.** The \(g\)-values on \(B\) affinely span \(\mathbb R^{b-1}\), so the cut has at least \(b\) incident vertices. If \(|B|=b\), its crossing graph is complete bipartite with a rank-one crossing matrix. In particular, for \(b\ge3\) **no bridge is possible**. For scalar \(b=2\) a bridge requires different observed values at its ends and a fixed negative proportionality between their evaluations on the entire nullspace.

**Proof.** For a real null vector \(u\) reverse its sign on one side of the cut. The new vector has nonnegative quadratic form, while the old form was zero. Only crossing terms change, yielding
\[
                          u_+^{\mathsf T} C u_-\le0.             \tag{2}
\]
This is incompatible with the constant restriction of CT1. The real quadratic form \((a,b')\mapsto a^{\mathsf T}C b'\) has positive inertia \(\operatorname{rank}C\) by singular value decomposition. Thus the codimension of the restricted nullspace is at least \(\operatorname{rank} C\). For \(|B|=b\), CT1 forces rank one. Every row and column is nonzero, so nonnegativity and rank one make every crossing entry positive. For a bridge the two-coordinate null restrictions have dimension one and both coordinates are nontrivial by CT1 on singletons. Equation (2) makes their ratio negative. \(\square\)

This is a test on the unweighted graph even when all transition probabilities are adjustable. In particular vertex proliferation along a tree does not supply the required positive semidefinite realization, regardless of its branching number.

## 3. A quantitative odd-cycle requirement

**Theorem CT3.** For an infinite, locally finite, connected support graph satisfying this comparison with \(P\ge0\), deletion of finitely many vertices cannot make the graph bipartite after ignoring loops. More generally, for any finite \(F\), if the graph off \(F\) is bipartite with \(s<\infty\) connected components then
\[
                         \dim\ker P\le |F|+s .
\]
Thus a locally finite connected realization must contain infinitely many vertex-disjoint odd cycles.

**Proof.** On a bipartite component the compression of \(P\) is positive semidefinite. Change signs on one part to make every off-diagonal entry nonpositive. Taking absolute values of a real zero-energy vector cannot increase its quadratic form. Therefore its absolute value is also a null vector. A nonzero nonnegative null vector is strictly positive throughout the component, since at a zero all adjacent entries must vanish by the null equation. In particular no nonzero real null vector can vanish at even one vertex. This gives nullity at most one by evaluation at any one site. The argument applies on infinite components as well, by continuity of the quadratic form or finite truncation of the sign inequality.

The null vectors vanishing on \(F\) restrict injectively to the direct sum of the component nullspaces. Hence the asserted upper bound. The comparison requires infinite nullity already for a single nonconstant scalar by [H3](../reconstruction_20261226/countable_boundary.md). A locally finite connected graph has at most finitely many components after deleting a finite set. If no infinite disjoint sequence of odd cycles existed, successive deletion of the vertices of chosen odd cycles would stop after finitely many choices, giving a forbidden finite deletion. \(\square\)

Connectedness follows when the entire spectral cutoff is matched and the smooth eigenvalue 1 is simple. The cut argument uses only the operator and the defect equations. For a transition of indefinite sign in quadratic form, the odd cycles required here belong to the square-step graph, and no assertion about bridges of the original graph follows by squaring.
