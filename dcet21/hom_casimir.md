# Common reversible all-order realizations on compact normal homogeneous spaces

## 1. Main result

Use \(X=G/H\) with \(G\) a compact connected Lie group and \(H\) a closed subgroup. Equip \(X\) with a normal homogeneous metric and probability volume. Let \(V\) be a complete nonconstant finite Laplace band containing the unit. Write \(J\) for the stabilizer of evaluation at \(H\) on \(V\) and \(e=\dim G/J\). Use all positive-gap stationary words of [HB](hom_blocks.md) including arbitrary mixed compositions of the listed steps.

**Theorem HC.** For each \(t_0>0\), there is a full Euclidean lattice of finite dimension at any prescribed positive spacing, one strictly positive stationary probability, one unital isometry from \(L^2(X)\), and reversible positive semidefinite stochastic steps on these sites for every \(t\ge t_0\), satisfying (HB2) on the whole space. The observed representatives take finitely many values, the full spectral cutoff is exact at every time, and the jumps are \(O(1+t)\). In particular on every compact positive interval there is a common bounded jump cap and a uniform positive floor on all nonzero probabilities.

Thus for any fixed nonempty time subset of a compact positive interval, taking the minimum positive placement dimension over all permitted comparisons,
\[
                            e+1\le n_{\min}<\infty .
\]
The lower bound is [NH](../dimensions_20261227/duality_max_multiplicities.md) at a single listed step. The upper bound does not assume bounded representation multiplicities, spherical branching or simple energies. It extends [O10H](../dcet2/orders_homogeneous.md) from each fixed finite list to a single continuum of times. It gives exact reversibility, which was relaxed in [the sharp one-sided result](../equivalence_20261227b/homogeneous.md). A matching upper bound \(e+1\) is still a further question in the general case.

**Theorem HC2.** The upper conclusion also holds for the nested Casimir chains in [O10, Section 4](../dcet2/orders_homogeneous.md). More explicitly let \(G=G_1\supset\cdots\supset G_b\) be compact connected subgroups. Assume a smooth Riemannian metric on \(G/H\) has Laplacian equal on functions to \(\sum_j a_j C_j\), where \(C_j\) are bi-invariant quadratic Casimirs for these groups. No sign on the individual coefficients is required beyond that actual Laplace identity. The normal homogeneous lower bound is not thereby asserted for all such metrics.

## 2. Proof

Start on the complex space and decompose into the full simultaneous isotypic blocks indexed by dominant weight tuples \(x=(\lambda_1,\ldots,\lambda_b)\). Use just the first group for HC. Haar probability on \(G/H\) is stationary for each summand, so by ellipticity, connectedness and symmetry of the actual Laplacian the given probability volume equals the Haar probability. Thus these are orthogonal decompositions. The initial \(G\)-blocks are finite-dimensional, and at each lower stage the full subgroup projections preserve all the larger isotypic labels by commutation. The joint blocks are finite-dimensional and span densely by Peter–Weyl. Each is a scalar energy space for \(L\).

As in O10 the \(G\)-span \(E\) of the complete band is finite-dimensional. Indeed the finite-dimensional band meets only finitely many joint blocks because each of its energies has finite multiplicity. Every Lie algebra derivative of \(E\) still belongs to \(E\). For any fixed band letter multiplication has uniformly bounded valence between the joint blocks. At each subgroup, tensoring the input representation by the finite list in \(E\) permits only boundedly many differences of highest weights. If \(V_\mu\) occurs in \(V_\lambda\otimes V_\sigma\), then \(\lambda+\sigma-\mu\) is in the positive root cone. Conversely \(V_\lambda\) occurs in \(V_\mu\otimes V_\sigma^*\), giving the reverse bound. The central torus weights add. Integrality makes the difference list finite. This reasoning at each subgroup separately bounds the list of joint neighbors.

Here one needs a bound on **all projected paths from one block**, including projections that split a repeated energy. They are not in general obtained by polynomial interpolation in the Laplacian. We give a common finite list of differential operators that suffices for the interpolation.

For each compact Lie algebra take generators of the center of its complex enveloping algebra. On the semisimple part use the [Harish-Chandra isomorphism for central characters](https://www2.math.upenn.edu/~brweber/Courses/2013/Math651/Notes/L15_Bagatelle.pdf), with the ordinary central torus linear operators on the remaining summand. The shifted Weyl invariant polynomials distinguish dominant highest weights, since two points in the interior of the same dominant chamber in a single Weyl orbit must coincide. Separation of distinct finite orbits by invariant polynomials follows by interpolating on their union and averaging over the finite group. For completeness one can avoid finite generation in this use: the coefficients as polynomials in \(z,\xi\) of
\[
                       \prod_{w\in W}(z-\langle \xi,w x\rangle)
\]
are a finite separating family of invariants in \(x\) by unique factorization, so take central preimages of these instead. The various centers preserve the simultaneous blocks and act by scalars. Choose one complex linear combination \(Z\) of this finite list whose eigenvalues distinguish all joint blocks. The excluded combinations lie in countably many proper hyperplanes. This operator is a polynomial of some fixed degree \(h\) in the action vector fields of \(\mathfrak g\), acting on the algebraic direct sum of blocks.

Group a block and its complex conjugate into their sum, using just one copy for a self-conjugate block. These conjugation-invariant spaces are complexifications of real energy subspaces. They retain uniform valence with a possible constant factor, and the observed letters are real. On the range of multiplication by an observed letter from one such block there are at most \(2\Delta\) possible individual complex targets, where \(\Delta\) bounds the grouped valence. Hence projection to any grouped target on this range is a polynomial in \(Z\) of degree at most \(2\Delta-1\), by scalar interpolation selecting zero or one at those values. There is no need for bounds on the interpolation coefficients. All arguments are within finite smooth sums when applied to a fixed starting block.

For each composable word of length \(k\) the operator from its starting real space, after complexification, is therefore the restriction of a linear combination of differential words with at most \(k\) observed multipliers and at most \(2h\Delta k\) action vector fields. Move the multipliers left by \(X M_f=M_fX+M_{X f}\). All differentiated functions stay in \(E\), so products of at most \(k\) such functions span a space of dimension at most \(\binom{k+\dim E}{\dim E}\). Order the vector fields in a fixed Lie basis by \(XY=YX+[X,Y]\), where every error has shorter length. The resulting differential monomials span a space of size at most \(\binom{2h\Delta k+\dim G}{\dim G}\). This yields
\[
      d_x(k)\le
       \binom{k+\dim E}{\dim E}
       \binom{2h\Delta k+\dim G}{\dim G}
\]
independently of the starting block. Linear independence of real maps survives complexification. This proves both assumptions of HB. Positivity holds for the full smooth heat kernel at every positive lower time. The construction there uses one fixed finite outcome alphabet at each head and identical low labels outside the head after padding, as in [O1](../dcet2/orders_replication.md). In particular the observed labels have finite image. It proves HC and HC2. \(\square\)

## 3. A general differential version

The argument also applies to a scalar-energy orthogonal decomposition admitting any finite list of differential operators that act by jointly separating scalars on the blocks. Real blocks may be grouped from a bounded number of complex subblocks. It suffices that the differential words in those operators and the multiplications have polynomial linear span in word length, and that the real block valence is bounded. Per-source interpolation as above gives (HB1). This does not require that the set of distinct multipliers on the entire spectrum have any arithmetic separation. In the special case that the blocks are entire reached energies, the Laplacian itself provides the separating differential operator. The [rank and valence argument](lead_valence.md) addresses that case without assuming a transitive group.
