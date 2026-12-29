# Exact scalar duals on three-spheres with arbitrary finite symmetry

## 1. The scalar issue for a compact quotient

The all-order heat comparison may use redundant harmonic states of a finite cover, as in [GH](../dcet21/geo_final.md). Full unitary equivalence of the entire multiplication algebra and Laplacian requires a basis of the quotient itself. For a finite group acting on a round three-sphere, projections of the usual weight basis are generally neither orthogonal nor sparse in that basis. This chapter constructs an orthogonal basis with bounded label changes after taking the quotient, and permits a Laplacian that need not be diagonal in those labels.

Write \(S^3=SU(2)\) and identify its orientation-preserving round isometries with the image of \(SU(2)\times SU(2)\) acting by left and right translations. In what follows a spherical polynomial is a restriction of an ambient polynomial to this sphere, or a finite linear combination of ordinary round harmonics. Use the full operator notion of [UD1](../dcet2/duality.md) and the pair \((n,\beta)\) of [DB](dual_balance.md). The scalar minimum refers to one state per site on an arbitrary separated subset. The energy \(E(R)\) is the largest Rayleigh quotient in the radius-\(aR\) root ball, in units of the prescribed spacing \(a>0\).

**Theorem DM.** Let \(\Gamma\subset SO(4)\) be any finite subgroup acting freely on \(S^3\). Let \(g\) be a \(\Gamma\)-invariant smooth metric of constant volume density relative to the round metric such that its Laplacian is a finite sum of words in rotations and spherical polynomial multipliers. This includes every left-invariant metric for which the given action is isometric. Use any smooth embedding of the quotient by functions lifting to spherical polynomials, in particular any complete embedding spectral cutoff of the left-invariant examples. Then
\[
          q=q_*=3,\qquad n_{\rm scalar}=3,\qquad
                    (n,\beta)\text{ feasible}\iff n+\beta\ge3 .
\]
Every feasible pair admits the full support and sharp two-sided energy and occupancy estimates (DB2), with the ray used at \(n=1\). This includes the exact scalar dual on the whole three-dimensional lattice. There is no finite symmetry restriction involving a choice of weight axis.

The same conclusions with \(d=3k+b\) hold on products of \(k\ge1\) three-spheres and a \(b\)-torus modulo an arbitrary finite free group of affine torus maps and componentwise round isometries of the spheres, allowing also permutations of equal sphere factors. Reflections of the sphere are allowed in this product assertion when the action exchanges the two \(SU(2)\) factors in the spin description. We assume constant volume density relative to the product Haar probability, and that the Laplacian and the embedding observables have polynomial expressions in the angular derivatives, spherical rotation fields, torus characters and spherical polynomials (the observables are multiplication operators). All invariant left-invariant examples on this compact group satisfy the Laplacian requirement. A complete finite spectral band in those examples again consists of such functions.

## 2. Vanishing at an orbit of binary forms

Let \(V_l\) be degree-\(l\) homogeneous complex binary forms in two variables, with its invariant Hilbert norm. Use the standard fundamental action of \(SU(2)\). The finite linear span of round harmonics on \(S^3\) has mutually orthogonal spaces
\[
                         H_l\simeq V_l\otimes V_l^*,\qquad l\ge0 .
\]
Here the left and right group actions affect their own tensor factors. This is the Peter–Weyl description used in [AGH, Section 9](../dcet21/localdual_audit_gh.md). It also follows by restricting polynomial matrix coefficients of \(V_l\), with the round Casimir \(l(l+2)\) and dimension \((l+1)^2\). The invariant alternating form on the fundamental representation identifies the dual factor with \(V_l\).

For a finite subgroup of \(SU(2)\), fix any nonempty orbit \(\mathcal O\) of its action on \(\mathbb{CP}^1\). Put \(r=|\mathcal O|\). Let \(Q\) be the product of the \(r\) linear forms vanishing on the corresponding lines. In \(V_l\) use the decreasing filtration
\[
          F_{l,j}=Q^j V_{l-rj},\qquad
          D_{l,j}=F_{l,j}\ominus F_{l,j+1},\qquad 0\le j\le l/r,
\]
with negative-degree spaces zero. These are invariant subspaces since the orbit product changes by a scalar. Their successive dimensions are at most \(r\). This single-index resolution does not attempt to diagonalize the finite group.

Every infinitesimal rotation on a \(V_l\) is a linear combination of first derivatives followed by linear multiplication and therefore takes \(F_{l,j}\) into \(F_{l,j-1}\), with \(F_{l,-1}=V_l\). Its adjoint has the same property. Hence in the orthogonal layers it changes \(j\) by at most one.

To check multiplication by a fixed \(H_m\) coefficient, use the \(SU(2)\)-equivariant maps
\[
                        V_l\otimes V_m\longrightarrow V_{l+m-2h},
                                 \qquad 0\le h\le\min(l,m),
\]
obtained by applying
\[
               (\partial_{z_1}\partial_{w_2}
                      -\partial_{z_2}\partial_{w_1})^h
\]
to the product in the separate variables \(z,w\), then setting \(w=z\). They intertwine because the alternating tensor is invariant. Each is nonzero by using \(z_1^l w_2^m\). They exhaust the multiplicity-one decomposition by the dimension identity \(\sum_h(l+m-2h+1)=(l+1)(m+1)\) and irreducibility. The product of matrix coefficients is equivariant for both left and right groups. Thus its projection to a given \(H_{l'}\) is zero unless \(l'=l+m-2h\), and in the nonzero case is a scalar multiple of the tensor of the two indicated maps. On an input divisible by \(Q^j\) they leave divisibility by at least \(Q^{j-h}\). Applying the same argument to conjugate multiplication, which is the adjoint and again in \(H_m\), gives \(|j-j'|\le m\) for a nonzero matrix element. This uses an orbit separately on each factor, possibly of different sizes, so the overall three labels
\[
                                  l,\ j_1,\ j_2
\]
have bounded changes under every fixed multiplier and every rotation. All products and linear combinations of a fixed finite list of these operators retain a common bound.

Take the finite preimage of \(\Gamma\) in \(SU(2)\times SU(2)\). Choose the two orbits for its two projected groups. Then every joint block
\[
                     D^{(1)}_{l,j_1}\otimes D^{(2)}_{l,j_2}
\]
is invariant, and its quotient space of fixed vectors has dimension at most \(r_1r_2\). Choose an arbitrary orthonormal basis of each such invariant subspace, omitting zero blocks. The unrestricted choice of basis inside a bounded block cannot create unbounded displacement. We have thus obtained a scalar presentation in dimension three by using integer coordinates \((l,j_1,j_2)\), dilating by a fixed factor and assigning distinct residues to the bounded multiplicities. The constant block supplies the root. Invariance of the volume guarantees that this orthogonal decomposition uses the actual Hilbert norm. Ordinary harmonic polynomials are a core by smooth spectral approximation for the round metric followed by averaging over the finite group. Equivalence of smooth \(H^2\) norms and continuity of the given Laplacian on \(H^2\) justify this same core for its transported domain. A finite spectral sum of a left-invariant metric is a finite round harmonic sum, since its Laplacian acts inside each \(H_l\) and is bounded below by a positive multiple of the round Laplacian in quadratic-form order. This proves the scalar assertion independently of the full-grid argument.

## 3. Products and finite permutations

For a product of three-spheres use the \(2k\) spin factors together with \(b\) angular Fourier indices. A finite group of the prescribed isometries acts by permuting the spin factors, applying unitary spin transformations and acting affinely on torus characters (an integral linear action on their indices and phase factors). The spin action follows from the left-right description of \(SO(4)\). The remaining orientation reversing isometry can be taken to be quaternionic inversion, exchanging the two factors up to an intertwining scalar under the fixed self-dual identifications. All corresponding actions on the projective lines \(\mathbb{CP}^1\) are projective linear.

Choose the orbits equivariantly among the \(2k\) factors. For each orbit of factors choose a finite orbit of the stabilizer of a representative factor on its projective line, then transport it to all the other factors in the orbit. Scalar sign ambiguities in \(SU(2)\) do not change this projective action or the filtration by divisibility. Each group element now carries a joint block of the covering decomposition to another such block by a permutation of its index factors, leaving the harmonic degree attached to its sphere. Include the induced finite linear action on the torus frequency indices. Thus the quotient is the orthogonal direct sum, over the **orbits of joint blocks**, of the invariant spaces inside their sums. Sizes remain bounded by a constant independent of the degrees.

All joint block indices lie in a rational full-dimensional polyhedral cone \(D\) of dimension \(3k+b\), with coordinates given by the \(k\) degrees, the \(2k\) nonnegative layer indices, and the \(b\) integer frequencies. Its inequalities on each sphere are \(0\le r_i j_i\le l\) for its two indices. Every integer index in this cone occurs before taking the quotient. The finite linear group on the indices preserves the cone and its lattice. A nonzero matrix entry in the quotient can only connect two orbits with representatives at bounded distance, by the previous multiplier and rotation estimates. Averaging does not require any displacements between unrelated labels.

Conical folding as in (DB4) immediately gives a scalar placement into \(3k+b\) coordinates with bounded jumps, bounded multiplicities split by residues and the correct energy upper bound after placing at the resulting subset. More precisely intersect the cone with the boundary of a finite invariant convex polytope containing zero in its interior, refine by all the cone walls and their group images, and barycentrically subdivide. Color by the dimension of the unsubdivided face to map all the pieces linearly to an orthant as in DBQ. This gives uniform finite fibers even on the boundary, and a radial comparison. Each marked quotient vector is a combination of frequencies and harmonic degrees of comparable sizes, and the quadratic form bounds energy above by \(C(1+R)^2\) on the entire root ball as before. The lower bound \(q\ge 3k+b\) follows from the embedding rank and the upper bound \(q\le3k+b\) now follows from scalar placement. Thus \(q=q_*=3k+b\). By the free-support part of DB this already determines the full set of feasible \((n,\beta)\).

## 4. Balancing the exceptional blocks on a full lattice

We give the extra detail for the actual scalar bijection to the full lattice. In a cone with a stabilizer acting trivially on its indices, the dimension of the invariant part is not the dimension of a generic joint block before taking invariants. A volume or orbit count that ignored this issue could give an incorrect matching.

First divide out any subgroup of pure torus translations as in DBQ. This changes the torus frequency lattice by finite index. Let the full finite group be \(G\) after this reduction. Choose every projective orbit used in the binary-form construction to have **trivial stabilizer in the projective stabilizer group**. Such points exist because a nonidentity projective transformation fixing any point has at most two fixed points. Use the finite group of all factor transformations taking the factor back to itself. As before transport the chosen sets to the other factors.

Let \(G_0\) be the kernel of the linear action on the joint index cone. For each generic block with no extra stabilizer and
\[
                          l-r_i j_i\ge r_i-1
\]
at every spin factor, its dimension before quotient is \(r_*=\prod_i r_i\). On that spin factor, the layer is equivariantly isomorphic to the restriction of the leading vanishing coefficients of order \(j_i\) at the \(r_i\) points. Indeed the evaluation kernel on \(F_{l,j_i}\) is \(F_{l,j_i+1}\), and the two dimensions give surjectivity. Each nontrivial projective action permutes these one-dimensional jet lines without a fixed point, giving trace zero. Thus a group element of \(G_0\) with any nontrivial projective spin action has trace zero on the joint fiber. The subgroup \(Z\subset G_0\) acting trivially on all projective factors acts on the product by a choice of antipodal maps on the sphere factors and by pure translations on the torus. It acts by one scalar on each joint fiber, a character depending only on the parities of the \(l\)'s and the torus frequency mod a fixed integer. The character is trivial precisely on a full-rank sublattice \(\mathcal L\) of the indices. The kernel of the character condition here means the common kernel of the finitely many characters as maps of the additive index lattice. This lattice is preserved by the index group, since \(Z\) is normal.

Use only indices of \(\mathcal L\), since all other invariant spaces vanish. At a generic such index the dimension contributed by its orbit equals
\[
                          r_* |Z|/|G_0|>0
\]
by taking the average trace on the stabilizer \(G_0\). Indeed fixed vectors in the entire orbit of blocks are identified with choices of fixed vector under the stabilizer in any one representative, transported to the other orbit elements. This count is constant and integral.

Give each index in \(D\cap\mathcal L\) the effective demand equal to the number of scalar quotient basis vectors at its orbit divided by the number of indices in that orbit. Outside finitely many bounded-width neighborhoods of proper linear subspaces this demand is one constant \(c>0\), by the preceding computation. The exceptional sets consist of the fixed subspaces of nontrivial index transformations and the walls where some last layer is truncated. All demands are bounded. The following general allocation lemma replaces the line-by-line accounting on the full lattice in DBQ.

**Lemma DM4.** For a rational full-dimensional closed convex polyhedral cone \(D\), a full lattice \(\mathcal L\), and bounded nonnegative demands at \(D\cap\mathcal L\) equal to a positive constant \(c\) off a finite union of fixed-width neighborhoods of proper linear subspaces, the constant-density volume \(c\,du/\operatorname{covol}(\mathcal L)\) on \(D\) can be assigned to meet the demands within bounded distance. The assignment is allowed to split mass.

**Proof.** Partition the ambient vector space into bounded fundamental parallelepipeds based at the lattice points, taking a fixed half-open convention. The induced supply from \(D\) at each lattice point is between zero and \(c\), equal to \(c\) sufficiently far from the boundary inside \(D\), and zero sufficiently far outside. Extend demands by zero outside. Choose a primitive lattice vector strictly inside \(D\) and in none of the finitely many proper exceptional subspaces or spaces parallel to a wall. When \(D\) is the whole space choose any primitive vector avoiding the subspaces. Each lattice line in this direction meets the bands of exceptions and the boundary bands in a uniformly bounded number of indices. Along that line the supply and demand eventually equal \(c\) in the positive direction. They are both zero at the other end, or both \(c\) if the cone is the entire space. On a half-line, supply and demand start within bounded index distance of each other. Their boundary transitions occur near the same largest crossing index of the defining linear inequalities, since the chosen direction is strictly interior. Assign both lists to consecutive intervals on the mass axis in increasing order from the zero end, or with common alignment far on the negative side for the full-line case. At each integer the discrepancy of accumulated mass is uniformly bounded because only boundedly many discrepancies occur. The assigned origins and destinations of overlapping mass intervals therefore have bounded index distance, since all but boundedly many indices after the common start have mass \(c\). Integrating these assignments over the initial pieces supplies the lemma. \(\square\)

Use this lemma on the index cone, with any invariant Euclidean norm. Compose the assignment with the conical map of DBQ, using the barycentric subdivision on the sphere of the cone from Section 3 above. Its input is constant density on \(D\), so the first fold again yields constant density on the orthant. The second fold, normalized to that density, yields Lebesgue measure on the full lattice space. Each orbit carries its integral total demand. Dividing among its finitely many basis vectors gives one unit per scalar vector, with bounded displacement from the image of the orbit. The map is invariant on each orbit, so summing over its representatives is legitimate. The finite-constraint matching of DBQ now assigns the exact quotient scalar basis bijectively to the whole lattice. A bounded finite exchange places the constant at the root. The quadratic energy estimate follows since all harmonic degrees and absolute Fourier frequencies are controlled by radius up to fixed constants. Apply DB to finish DM, including the stronger conclusions at every admissible pair. \(\square\)

## 5. Consequences in dimension four

On \(S^3\times S^1\) take the left-invariant cometric
\[
                    \begin{pmatrix}A&v\\v^\top&c\end{pmatrix}>0
\]
in round body coordinates and the central angle coordinate. In the entire left-invariant family every complete embedding cutoff has a scalar full operator dual in dimension four, and all \((n,\beta)\) with \(n+\beta\ge4\) are possible. For a diagonal \(A\) with three distinct eigenvalues, [GH](../dcet21/geo_final.md) at the same cutoff gives **infinite** placement minimum for the all-order common heat problem on any infinite compact positive time set. Thus finite-propagation multiplication and the local generator on the whole Hilbert space can coexist with a complete obstruction to countable bounded-jump stochastic heat observations on that time set. The two problems are exact but preserve different operations.

In particular the lower bound from \(q\) is reached at every scalar dimension compatible with the state law here even for metrics whose geodesic flow contains a saddle. The metric is on a compact group and the finite propagation of the rotation fields, not a finite term bound on smooth geodesic signals, is used to realize the Laplacian.
