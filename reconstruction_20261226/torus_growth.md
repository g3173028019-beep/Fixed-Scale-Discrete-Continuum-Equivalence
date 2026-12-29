# Long records on a fixed torus force spatial growth

## 1. What follows even when the ambient chain is allowed hidden modes

Fix a flat torus \(\mathbb T^d\) with character eigenvalues \(q(k)=k^T A k\) for a positive definite real symmetric matrix \(A\). Let \(K=e^{-\tau\Delta}\) for one fixed \(\tau>0\). Retain the unit and the cosine and sine of every coordinate. The phases \(\chi_{\pm e_i}\) can equivalently be recovered from these real functions. They can be identified intrinsically on a known appropriate character band by the earlier two-norm result, or one can quantify over unital identifications of the observation spaces. No correspondence between sites and points is prescribed. The discrete functions may be of nonconstant modulus, since we require here one insertion per time only.

Assume a countable probability space with positive masses carries a reversible transition \(P\) and bounded real probes representing the specified observations. Assume their actual band action is intertwined, and all words at arbitrary strictly positive integer waits agree. Applying [H1](countable_boundary.md) yields a unital isometric embedding \(U\) from all of \(L^2(\mathbb T^d)\), since the probes separate points. The associated vectors \(h_x\), defined by \((Uv)(x)=\langle h_x,v\rangle\) in a real realization and extended complex linearly with the appropriate conjugation, obey
\[
 \langle h_x,1\rangle=1,\qquad
 M_{\chi_b}K h_x\in \operatorname{span}\{h_y:P_{xy}>0\}
                 \quad(b=0,\pm e_1,\ldots,\pm e_d)
\]
when the support row is finite. Use both real components for the complex inclusion. The same row formula, without the finiteness assumption, gives convergent countable sums by [the spatial half-word argument](dimension_count.md). The \(h_x\) span a dense space, by injectivity of \(U\). Write \(\mathcal N^k(S)\) for the destinations at **exactly** \(k\) steps from \(S\). Internal waits are positive even when an insertion is the constant, which supplies the letter \(b=0\).

The proof in [C6](dimension_count_flat.md) gives the following sharp distinction in its hypotheses. From any single site, the rank of the reachable words through length \(5k+1\) is at least the number of lattice frequencies of one-norm at most \(k\). A **uniform** order-\(d\) polynomial bound at all centers is impossible. It is important to use both the interpolation argument and the separate incidence count in C6. Distinct initial rows by themselves need not give independent families of translates, since shifted supports may overlap.

Here we add an observation about compactness and extend the simultaneous **positive**-wait comparison to two further complete cutoffs. The independent conditions are different. The uniform growth obstruction requires no compactness, and the next spectral obstruction needs a condition on the hidden part of the operator.

## 2. A complete separating torus band at unbounded observation order

**Theorem TG.** There is a single countably infinite fixed-spacing graph with bounded elementary degree at most 1404 and one reversible positive semidefinite finite-propagation transition \(P\), such that all the following comparisons hold. Use the square four-torus of radius \(R>0\) in each coordinate and time \(\tau=256 R^2\log(3/2)\). For **each** of the three complete smooth spectral cutoffs \(\Delta\le s/R^2,\ s=1,2,3\), the discrete cutoff has exactly the corresponding dimension 9, 33 or 65. The discrete low transition, unit, inner product and every stationary word of arbitrary length at arbitrary strictly positive integer waits agree exactly. For the same \(P\), taking \(s=2\) or 3, the data determine the four-torus uniquely among closed connected four-dimensional Riemannian manifolds at that same heat time with the complete cutoff. No equality of the whole instantaneous multiplication tables is asserted. In fact a single coincident fourth moment fails.

**Proof.** We give the changes and check the constants in the local tree and circle constructions [C5](dimension_count_tree.md) and [C7](dimension_count_full.md). To make the dependency explicit, those two files are part of the proof. Use the hatted parameters below in place of the numerical choices in C5:
\[
       d_0=2^{-16},\quad r_0=d_0/(1-d_0),\quad
       p_0=3/4,\quad L=256,\quad \eta=(2/3)^L,\quad H_*=512 .
\]
Here \(d_0\) is a mass ratio, unrelated to the dimension. Keep the clusters and averaging sets of C5 equations (1)–(2), replacing the two mass ratios by \(d_0,r_0\). The same conditional averaging formulas are algebraic in these parameters and continue to hold. Use \(D_0\) with parent move \(p_0\) and child moves \(p_0\) times mass ratios, holding otherwise. Put
\[
          D=\tfrac{99}{100}D_0+\tfrac1{100}E_1,\quad
          B=D^L,\quad B_1=E_1 D^{L-2}E_1,\quad B_n=E_n\quad(n\ge2).
\]
The sum of the child mass ratios is at most \(r_0+2d_0<10^{-4}\). The parent pullback in C5 therefore has norm at most \(1/100\). Expansion of the Dirichlet form as in C5 gives \(D_0\ge1-p_0(1.01)^2>0\) and, on mean-zero functions, norm at most \(1-p_0(.99)^2\). Consequently \(D\) is positive semidefinite and its norm off the constants is at most
\[
            \theta=\tfrac{99}{100}(1-p_0(.99)^2)+\tfrac1{100}
                      <.273<(2/3)^3 .
\]
Every holding is at least \(.99(1-p_0(1+10^{-4}))>.24\). Entrywise \(D\ge E_1/100\). For \(n\ge2\), \(D\ge E_n/5\) entrywise by the holding estimate and the down and up moves on the vertical pairs. Thus
\[
         B_1\le 10^4 B,\qquad B_n\le 5(.24)^{1-L} B\quad(n\ge2)
\]
entrywise, by multiplying nonnegative kernels.

Use the 44 conditional sites of C7 per cluster. Replace 32 there by \(H_*\), and the nonzero Bernoulli probability by \(H_*^{-2}\). The signs have means \(C_j/H_*\), where \(C_1=\sqrt{(1+d_0)/(1-d_0)}\) and \(C_j=(1+d_0)/\sqrt{d_0}<257\) for \(j\ge2\). The compression identities in (1) of C7 are unchanged, because the masses times squared amplitudes equal one, and the signed cubic coefficient is \(H_*\mathbb E\sigma=C_j\). Use its circle transition (2) with the present operators. Relative to the constant channel \(B\) the possible absolute negative contribution in each entry is bounded by
\[
 2H_*^2\left(10^4\eta+5(.24)^{1-L}\frac{\eta^4}{1-\eta^5}\right)<1/100 .
\]
This rational inequality also follows from \(\eta=(2/3)^{256}\) and \((2/3)^4/.24<.824\). All entries on the constant channel's support remain positive. Orthogonal channel decomposition gives a positive semidefinite reversible stochastic operator \(P_\circ\). Its two signed visible frequencies have multiplier \(\eta\). The other nonconstant channels, after removing these two vectors, have norm at most
\[
                   \max(\theta^L,\eta\theta^{L-2},\eta^4)
                            <\eta^3 .
\]
The first term is the hidden part in the constant channel, the second comes from the two first-frequency channels, and the last bounds all higher ones. The isometry \(U_\circ\) of C7 retains both multiplier identities (3) of that proof by the same conditional pair averages. No comparison has been defined by changing the basis of an arbitrary transition.

Take the tensor product of four independent copies of this **one** circle rule. Use the Cartesian product of the elementary graphs, each edge given the fixed length \(a>0\). The degree bound \(4(44\cdot8-1)=1404\) is unchanged. Every transition travels at most \(4La=1024a\). The heat multipliers of the continuum characters are \(\eta^{|k|^2}\). On the discrete side, any tensor product having a hidden component has multiplier norm strictly less than \(\eta^3\). Thus the entire spectral spaces for thresholds \(\eta^s\), \(s=1,2,3\), have precisely the labels in \(\{0,\pm1\}^4\) with at most \(s\) nonzero entries. The dimensions are \(1+8=9\), \(9+24=33\) and \(33+32=65\).

Every retained character uses at most one first phase in each factor. The conditional identities therefore tensor to
\[
                 P M_{U\chi_k} U= U K M_{\chi_k}
                  \qquad (k\in\{0,\pm1\}^4)
\]
on the **full** continuum \(L^2\) space. Here \(U=U_\circ^{\otimes4}\). By linearity and iteration every positive-gap word in the retained space agrees. This argument includes repetitions of the same probe at different times and arbitrary integer waits. At one instant the continuum phase has \(\|\chi_{e_i}\|_4^4=1\), while the site value has fourth norm to the fourth power \(H_*^2\). Positivity of the step as a self-adjoint operator coexists with infinite nullity and infinite multiplicity on omitted levels. The choice \(R/a\) can be any specified finite ratio, making the shortest retained wavelength \(2\pi R/\sqrt3\) arbitrarily large relative to the maximum jump. The comparison uses a large dimensionless observation time; no short-time or isotropic Euclidean interpretation of the tree motion is assumed.

**Why the continuum is unique in dimension four.** If a second smooth closed connected manifold matched the complete transition band with these positive-gap tensors, its smooth data would agree with the torus for positive gaps. Both heat operators are injective. In each gap replace propagation at time zero by the polynomial \(1-(1-K)^n\) in strictly positive powers. It is a contraction converging strongly to the identity for a positive injective heat operator, by the spectral theorem. Bounded probe multiplication allows inserting this identity in one gap at a time. Hence the two smooth competitors have equal static tensors and the same actual Laplacian on their low spaces, via the logarithm. This is an implication of exact identities between two **fixed** smooth operators. The discrete transition has a kernel, so the same inference cannot be applied directly to it.

For \(s=2,3\), [Theorem T6, geometric necessity](../intrinsic_moments_20261216/torus.md) now applies. In brief, the coordinate phases have unit modulus in each smooth model, and the first mixed products are retained. Their eigenvalues imply the four local phase differentials have Gram matrix \(R^{-2}I\), yielding a surjective Riemannian submersion onto the square torus. In dimension four this is a finite cover. A proper superlattice of frequencies has an additional representative with coordinates in \([-1/2,1/2]\), hence squared norm at most 1. Its presence violates the complete cutoff. Thus there is a unique four-dimensional realization. \(\square\)

The complete sequence of positive-gap words of this model can also be generated by an independent countable construction with compact transition and infinite row support, as in [the positive countable theorem](audit.md). The graph in TG instead has bounded degree and a noncompact transition. The next section gives the precise extra mass condition under which compactness is excluded.

## 3. A stronger obstruction for a compact transition

Let \(P\) be a reversible countable chain on positive masses \(w_x\) with uniformly at most \(D\) destinations per row, loops included. In the usual counting Hilbert space, conjugation by \(\sqrt{w_x}\) gives the symmetric matrix \(B_{xy}=\sqrt{P_{xy}P_{yx}}\). If \(P\) is compact, then \(\|B\delta_x\|_2\to0\) outside finite subsets. In particular if every positive edge has reverse-to-forward mass ratio bounded above, \(w_y/w_x\le C\), then
\[
 \|B\delta_x\|^2=\sum_y P_{xy}^2 w_x/w_y\ge (CD)^{-1}.
\]
So an infinite bounded-degree compact chain is impossible under that mass hypothesis. More generally a bounded finite-propagation geometry with uniformly comparable masses on jump pairs and bounded packing gives the same conclusion.

**What compactness actually forces without the mass hypothesis.** If \(P\) is compact and has bounded row size, for any \(A>1\) and any small \(\epsilon>0\), outside a finite set all but at most \(\epsilon\) of the outgoing probability at every site must go to sites of mass greater than \(A w_x\). Indeed the sum of the other probabilities is at most \((AD)^{1/2}\|B\delta_x\|\). This does not contradict reversibility since small-mass sites can send their probability to larger ones.

For a direct counterexample take a birth-death chain on the nonnegative integers with upward probabilities \(u_j=2^{-j-3}\), downward probabilities \(1-u_j\) at positive levels and the missing downward probability added to holding at zero. The detailed balance law \(w_{j+1}/w_j=u_j/(1-u_{j+1})\) normalizes. The conjugated Jacobi matrix has only a single nonzero diagonal at zero and off-diagonals \(\sqrt{u_j(1-u_{j+1})}\to0\), hence is compact by finite-rank truncation in operator norm. Squaring gives a compact positive semidefinite stochastic transition of bounded degree and jump length at most two. It is connected since every level has a positive two-step route to the nearest lower level of the same parity, and 0 and 1 are joined through the loop. This example concerns the operator obstruction only. It does not supply torus observations.

### Exact constant checks

The script [new_checks.py](new_checks.py) checks the TG choices by rational inequalities, the residue arrows and conditional transfer, and verifies the shell counts. The spectral gap and arbitrary-word conclusions use the proofs in C5, C7 and Section 2. No finite truncation of the countable chain is used to infer an infinite identity.
