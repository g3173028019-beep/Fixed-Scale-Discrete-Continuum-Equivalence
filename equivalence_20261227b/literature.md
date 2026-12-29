# Related work and the scope of the comparison

This targeted comparison does not establish priority. The [earlier review](../dimensions_20261227/literature.md) covers precursor constructions and the smooth inverse problem. The present papers concern a single finite spectral band or one observed eigenfunction. A discrete realization includes a positive probability law, a Markov transition and a restriction on the geometry of its support.

## 1. Positive extensions and cubature

[Vidyasagar, The Realization Problem for Hidden Markov Models](https://skoge.folk.ntnu.no/prost/proceedings/cdc-ecc05/pdffiles/papers/0862.pdf#page=1) concerns complete statistics of a finite-alphabet process. It explains why a Hankel rank test and existence of a positive stochastic model require different arguments. Here we first recover a space of propagated words by their Gram matrix. The [unitary extension](universal_struct_phase.md) tests geometric realizability of a reversible completion by a separate sequence of moments of transition ratios. Its Toeplitz rank and the free abelian rank are assessed on an unknown extension.

[Bayer and Teichmann](https://arxiv.org/abs/math/0502473) prove existence of positive cubature for a finite degree of moments. Conditional laws on finite-dimensional feature spaces in these constructions can use this idea. The [planar proof](five_max_plane.md) must also reproduce arbitrary positive gaps, control the remaining spectrum and impose bounded spatial displacement. The [bounded-degree proof](degree.md) keeps one law at all word lengths. The observation order in those theorems differs from the degree in a single cubature rule.

## 2. Geometry from measurements

[Schaefer](https://arxiv.org/abs/2406.12868) treats indexed triple products of a complete Laplace eigenbasis and matching spectra for smooth manifolds. [Schildkraut and Speciel](https://arxiv.org/abs/2609.16399) study eigenbases with a common bound on the number of constituents of every product and characterize the two-term case. A finite set of multipliers on the reached space in our comparison can be much smaller. The [homogeneous counterexample](universal_max_axes.md) has finite spectral support for each product of finite spectral sums, with no implication of a common two-term bound.


[Greilhuber and Speciel, Theorem 2.1](https://arxiv.org/pdf/2611.03619#page=4) characterize real analyticity of a metric by decay of triple-product coefficients. One formulation uses off-diagonal frequency estimates for each fixed eigenfunction multiplier, uniformly in the other two indices up to polynomial factors. [HA](lead_analytic.md) uses the existence of a positive-time preimage for each element of a finite list \(u,f_i u,f_i f_j u\) with initial \(u\ne0\). It derives local analyticity in observed coordinates away from zeros. The separate growth argument obtains these common vectors under subexponential support growth. It makes no global regularity claim at all zeros.

The double commutator recovering the metric, analytic regularity of ordinary finite elliptic systems and the Gram quotient of word data are established tools. See [Morrey, Section 6.7](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf#page=139) for the finite analytic elliptic setting. HA gives the estimates for the infinite tower used there. The [line proof](lead_line.md) uses [Aronszajn's strong unique continuation theorem](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf#page=2) for one eigenfunction and the [Jacobi recurrence, DLMF 18.9](https://dlmf.nist.gov/18.9#i) in the moving-cut argument. Its universal obstruction additionally uses finite rank across a sequence of moving cuts and continuation of heat vectors with a common time.

## 3. Growth and realization

[Bernshteyn and Yu, Corollary 1.9](https://arxiv.org/pdf/2302.04727#page=7) give a lattice embedding consequence of uniform polynomial growth, extending earlier work of Krauthgamer and Lee. This supplies a qualitative implication for some finite dimension in the optional local-rank version of the unitary test. The dimension formula using transition ratios proves its own placement directly. Polynomial growth with a particular exponent alone does not give the sharp bounds proved here.

The observation thresholds, the all-order line obstruction, the probability constructions and the mixed-time sharp cases are results of the arguments in this collection, with predecessor results cited where used. The searches and independent proof reviews locate related methods and test the exact hypotheses. They cannot exclude an earlier equivalent result. Some recent items cited above are preprints.
