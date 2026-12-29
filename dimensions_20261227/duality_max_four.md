# The sharp threshold in effective dimensions one through four

27 December 2026. This result covers every compact normal homogeneous manifold of real dimension at most four, including nonsimply connected spaces and incomplete observed directions. The nearest-neighbor construction and the finer growth-envelope construction are alternatives. The latter may omit nearest-neighbor bonds. The acting compact connected group and the stabilizer are unrestricted within this metric class.

## 1. Theorem

Let \(X=G/H\) have a normal homogeneous Riemannian metric, meaning one induced from a bi-invariant metric on the compact connected group \(G\). Use probability volume and a complete finite nonconstant heat cutoff at any fixed positive step. Put \(Y=G/J\), where \(J\) is the stabilizer of base-point evaluation on this band, and write \(d=\dim Y\). Equivalently \(d\) is the exponent of the unit-step propagated half-word Gram ranks, by [Theorem NH](duality_max_multiplicities.md). We assume only that \(1\le d\le4\), even if the original dimension is higher.

**Theorem Four.** For a countably atomic reversible comparison with positive masses, bounded observations, unital band isometry, complete transported spectral cutoff and equality of all words at strictly positive integer gaps, the sharp condition for bounded jumps on an \(a\)-separated subset of \(\mathbb R^n\) at any fixed \(a>0\) is
\[
                              n\ge d+1.
\]
The entire lattice \(a\mathbb Z^n\) with every nearest-neighbor edge allowed is possible for all such \(n\). If one additionally requires the uniform support-ball bound
\[
              |B_R(x)|\le C(1+R)^d L(1+R)
\]
for finite nondecreasing \(L\ge1\), the exact additional condition is \(\sum_{k\ge0}1/L(2^k)<\infty\). At this prescribed growth the support need not include all nearest-neighbor edges. The lattice in dimension \(d+1\) still suffices.

In particular, for every separating complete finite band on a four-dimensional compact normal homogeneous space, the minimum Euclidean dimension at fixed positive separation and finite jump range is **five**. If the band is not separating, it can still have \(d=4\) if the evaluation fibers are finite. The data measure \(d\) even when some positive-dimensional directions of \(X\) are invisible.

Necessity is Theorem NH. That theorem also reduces the comparison to a complete separating band on the normal homogeneous effective space \(Y\). We prove sufficiency by describing the possible isotropy algebras of \(Y\) and verifying the sparse extension hypothesis in each case. No classification of all disconnected stabilizers is needed.

## 2. Compact isotropy in these dimensions

First divide the acting group by the kernel of its action on \(Y\). This leaves the induced normal metric unchanged. At Lie algebra level the kernel is an ideal contained in the isotropy algebra, and its orthogonal complement projects isometrically to the quotient Lie algebra. The norm of the horizontal tangent space defining \(Y\) is unchanged. Use \(G,J\) for this effective group and its stabilizer below.

The differential on the tangent space embeds the isotropy Lie algebra \(\mathfrak j\) into \(\mathfrak{so}(d)\). Indeed an isometry fixing a point with identity differential fixes every geodesic from it and hence the entire connected complete manifold. Thus
\[
          \dim\mathfrak g=d+\dim\mathfrak j\le d(d+1)/2\le10 .
\]
No nonzero ideal of \(\mathfrak g\) is contained in \(\mathfrak j\), because its connected normal subgroup would fix the base point and every translate.

The possible compact simple factors of dimension at most ten are \(\mathfrak{su}(2)\), \(\mathfrak{su}(3)\), and \(\mathfrak{so}(5)\cong\mathfrak{sp}(2)\), of dimensions \(3,8,10\), respectively. See the [classical dimensions and small exceptional groups in Table 5.1](https://www2.ph.ed.ac.uk/~rzwicky2/SoQM/romanSoQM_2015.pdf#page=63). As \(\mathfrak{so}(4)\cong\mathfrak{su}(2)\oplus\mathfrak{su}(2)\), a compact subalgebra is either abelian of rank at most two or is isomorphic to one of
\[
                   \mathfrak{su}(2),\qquad
                   \mathfrak{su}(2)\oplus\mathbb R,\qquad
                   \mathfrak{su}(2)\oplus\mathfrak{su}(2).
\]
To check this directly, project the compact semisimple part into each three-dimensional factor. A nonzero simple image fills that factor, since a proper subalgebra of \(\mathfrak{su}(2)\) is at most one dimensional. A filled factor has zero commuting subalgebra, so a central direction can remain only in an unused factor. This list also bounds the possibilities in lower dimensions.

## 3. Upper bounds in the four cases

**Abelian isotropy algebra.** Here \(\dim G\le6\), so the covering group is a product of a torus and copies of \(SU(2)\). In each \(SU(2)\) factor one can diagonalize the maximal torus on the right matrix coefficient lines, using the ordinary weight basis. Choose the maximal tori to contain the connected stabilizer. The right invariance constraints remove \(\dim J^\circ\) independent frequency labels. Precisely, [FO, Section 7B and equation (8)](duality_max_fock.md) give a sparse extension with \(s=\dim G-\operatorname{rank}J=d\) coordinates. The finite component group of \(J\) need not preserve any individual basis line. The extension of the observed action is taken on the larger subspace imposed by the connected torus only. The [sparse frame theorem SF](duality_max_frame.md) implements the required spectral completeness for the actual quotient.

**Isotropy algebra \(\mathfrak{su}(2)\).** Here \(\dim G\le7\), so all simple factors are again three-dimensional. An embedded \(\mathfrak{su}(2)\) projects trivially to the center and either trivially or isomorphically to each simple factor. It must project nontrivially to at least two factors to avoid containing a full ideal. There are at most two. Thus after automorphisms the covering connected quotient is
\[
       (\mathbb T^q\times SU(2)\times SU(2))/SU(2)_{\mathrm{diag}}
                        \simeq\mathbb T^q\times SU(2),\quad q=0,1 .
\]
The identification on the last two factors maps \((a,b)\) to \(ab^{-1}\). The induced metric is a product of the central torus metric and a bi-invariant metric on \(SU(2)\), since the two factors act by left and right translations and are orthogonal to the center before taking the quotient. The \(SU(2)\) metric is a scaled round three-sphere. The dimension-sized labels of these factors are the torus and two-sided \(SU(2)\) labels of Theorem L. Their sizes are comparable to square-root energy up to fixed additive constants, by the dominant weight and bounded lower weights.

**Isotropy algebra \(\mathfrak{su}(2)\oplus\mathbb R\).** Here \(\dim G\le8\). If the simple factors were all three-dimensional, the \(\mathfrak{su}(2)\) would again fill two projections with none left. Its commuting direction would lie in the ambient center, contradicting effectiveness at the Lie algebra level. The remaining case is \(\mathfrak g=\mathfrak{su}(3)\) and \(d=4\). Restrict the defining complex three-dimensional representation to \(\mathfrak{su}(2)\). If irreducible, its commuting algebra in \(\mathfrak{su}(3)\) is zero by Schur's lemma. Otherwise it is a standard two-dimensional representation and a trivial line, because the action is nontrivial. The remaining commuting direction fills its one-dimensional centralizer in \(\mathfrak{su}(3)\). The connected covering quotient is therefore
\[
                             SU(3)/S(U(2)\times U(1))
                                      =\mathbb{CP}^2 .
\]
The quotient metric is a scalar multiple of its usual invariant metric, since the tangent representation is real irreducible as the underlying complex two-dimensional unitary representation with scalar phases. The four labels of [D, Section 7.4](duality_max.md) satisfy (1) of SF, since the top harmonic degree is itself present and bounds all the other labels.

**Isotropy algebra \(\mathfrak{su}(2)\oplus\mathfrak{su}(2)\).** Now \(d=4\) and \(\dim G=10\). With only three-dimensional simple factors, the two commuting simple summands would have to fill disjoint sets of at least two simple projections each, impossible. They cannot embed into \(\mathfrak{su}(3)\) plus a center, since a faithful complex representation of the two simple summands requires dimension at least four. Thus \(\mathfrak g=\mathfrak{so}(5)\). On its real defining space of dimension five the isotropy fixes a line. Indeed the complex irreducibles of the two \(\mathfrak{su}(2)\) factors are exterior tensor products of dimensions \(b_1 b_2\), with \(b_i\ge1\). If an irreducible uses both factors its dimension here must be four, leaving a trivial line. Otherwise, to have no trivial line yet represent both factors the only possible dimension split is \(2+3\). A single complex two-dimensional standard \(SU(2)\) module is of quaternionic type and cannot occur with multiplicity one in a complexification of a real representation. Explicitly, every equivariant antilinear map on it is a scalar multiple of \((z_1,z_2)\mapsto(-\bar z_2,\bar z_1)\), whose nonzero multiples have negative square. Thus a real structure is impossible on this unique summand. The invariant complex subspace of trivial type therefore has positive dimension and contains a real fixed vector. By dimension the isotropy is the entire \(\mathfrak{so}(4)\) fixing that vector. The connected covering quotient is the round \(S^4\) up to scale. Its spherical labels in D, Section 7.2, again contain the top degree and obey the required size bounds.

In the last three cases take the covering group and the identity component of the inverse image of the full stabilizer. Its quotient is the connected covering space just described. The map to \(Y\) has finite fibers and preserves the local metric, probability integrals, heat and multiplication on lifted functions. By [FO, Section 7C](duality_max_fock.md) and [SF](duality_max_frame.md), those dimension-sized coordinates on the cover suffice on the quotient, without a chosen action of the remaining finite group on the microscopic sites. This proves Theorem Four. \(\square\)

These cases concern normal homogeneous metrics. For instance, an arbitrary left-invariant metric on a compact Lie group is homogeneous, but need not be normal for its transitive action. The four-dimensional statement does not impose a hidden round or bi-invariant metric on such other models.
