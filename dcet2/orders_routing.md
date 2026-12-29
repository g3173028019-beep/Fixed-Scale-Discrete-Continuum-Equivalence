# O2. Symmetric routing in a product of two Euclidean grids

This is a linear lemma about a countable list of real Hilbert-space rows. Directed application of heat is easier than symmetric application. The construction below imposes symmetry while retaining Euclidean locality. Compare [the finite-copy algebra of D](../equivalence_20261227b/degree_sparse.md), which does not control Euclidean placement.

## 1. Input

Let \(R\ge2\) be an auxiliary parameter. Write \(F_i=\gamma_i r_i\) and \(G_i\) for the rows of bounded operators \(F,G:\mathcal K\to\ell^2(I)\) from a real Hilbert space. Assume \(F^*G\) symmetric. All \(\gamma_i\) are positive. The row directions are allowed to be zero. Give each index \(i\) an address \(z_i\in\mathbb Z^d\) and an integer radius \(B_i\ge0\). At most \(C R^C\) indices occupy any address. A finite head, if specified, is at the origin. The following are assumptions about finite exact linear expressions, with constants independent of \(R\).

* Every row has a selected decomposition into a finite tree ending at distinguished indices \(\alpha\) with \(r_\alpha\) a Riesz basis of \(\mathcal K\), one distinguished type per basis direction. Each elementary relation \(r_i=\sum_h c_{ih} r_h\) uses addresses within a fixed distance. A leaf may be repeated by the identity relation while the other tree continues. A zero vector may have the empty decomposition.
* The directed equations \(G_i=\sum_j t_{ij}r_j\) are finite. The displacement \(\|z_i-z_j\|_\infty\) and the radius drop \(B_i-B_j\) are bounded above by fixed constants on these terms. Large increases of radius are permitted.
* For each directed term \((i,j)\), both trees include their roots. For every node \(u\) in the first tree and \(v\) in the second one require
\[
                \|z_u\|_\infty\le B_v,\qquad
                \|z_v\|_\infty\le B_u .                        \tag{O2.1}
\]
We also assume \(\|z_i\|_\infty\le B_i\) at each index.
* Terms are grouped by integer scales \(n\ge1\), with at most \(C(Rn)^C\) terms of a scale. For some \(c>0,\ b>0\),
\[
                         |t_{ij}|\le C(Rn)^C e^{-c R n^b}.
                                                                  \tag{O2.2}
\]
On the two trees, all factors \(\gamma^{\pm1}\), radii and total numbers of nodes are bounded by \(C(Rn)^C\), as are the magnitudes of products of decomposition coefficients on any downward path. Alternatively these polynomial bounds on tree sizes and products can be replaced by \(\exp(C n^{b'}\log(2Rn))\) for some \(b'<b\), provided the address occupancy and the radius bounds remain polynomial.

The formulation allows a fixed number of different \(G\)'s with the same \(F\), locations and decompositions. The estimates allow changes of fixed powers of \(R\), so finite initial layers of size polynomial in \(R\) can be treated directly.

## 2. Statement and construction

**Lemma O2.** There is a common row duplication isometry \(D\), giving each index finitely many equal copies, and for each \(G\) a symmetric matrix \(S\) on the copies with
\[
                     S DF= DG,\qquad \|S\|\le e^{-c'R}
\]
for all sufficiently large \(R\). The copy positions lie in \(\mathbb Z^{2d}\) with at most \(C'R^{C'}\) copies per position and uniformly bounded displacements for \(S\). If the head radii are bounded independently of \(R\), each entire head fiber may be compressed back to its constant subspace at the origin, retaining the assertions.

For \(C_i=[-B_i,B_i]^d\cap\mathbb Z^d\), \(N_i=|C_i|\), take two orientations of each copy \((i,w)\), \(w\in C_i\). The first occupies \((z_i,w)\), the second \((w,z_i)\). The isometry \(D\) gives weights \(1/\sqrt{2N_i}\). The copied row at index \(i\) is
\[
                   \alpha_i r_i,\qquad \alpha_i=\gamma_i/\sqrt{2N_i}.
\]
The occupancy bound is immediate by fixing the orientation. Interchange of coordinates and orientations will be a symmetry throughout. This symmetry is used in the final step.

Fix \(i\to j\) of coefficient \(t=t_{ij}\). Work within one orientation and then its reflection. Clamp \(C_i\) to \(C_j\) coordinatewise by \(\rho\). The displacement is bounded by the radius-drop hypothesis, and \(\rho(z_i)=z_i\) by (O2.1). Take a nearest-neighbor spanning tree of \(C_i\) rooted at \(z_i\). If \(s_w\) is the number of descendants of \(w\) including itself, put
\[
 u=\frac{t}{\sqrt{2N_i}\,\alpha_j},\qquad
 X_{(i,w),(j,\rho(w))}\mathrel{+}=s_w u,\qquad
 X_{(i,\operatorname{par}(w)),(j,\rho(w))}\mathrel{+}=-s_w u
\]
omitting the last entry at the root. Row sums for this term are \(u\), since \(s_w-\sum_{\operatorname{par}(v)=w}s_v=1\). Column sums vanish except at \((j,z_i)\), where the sum is \(N_i u\). This is true even when clamping identifies multiple points. Thus \(XDF=DG\) after summing all terms and orientations. The displacement is bounded, and \(X+X^*\) leaves only simple transpose residuals.

## 3. Alternating the two decompositions

Describe a charge \(q\) at an oriented site of type \(v\) with partner \(z_u\) as a remaining demand
\[
                              q\,r_u/\alpha_v .
\]
For our term the residual \(DG-(X+X^*)DF\) at \((j,z_i)\) has \(v=j,\ u=i\) and charge \(-\gamma_i t/2\), in each orientation. The partner is remembered as a label in that residual, even if different labels have the same address.

Given a charge with \(u,v\) not both terminal, expand \(r_u=\sum_h c_{uh} r_h\), repeating a terminal by the identity if necessary. For each \(h\) add a symmetric edge of weight
\[
                             \frac{q c_{uh}}{\alpha_v\alpha_h}
\]
between the current site and the site of type \(h\) with partner \(z_v\) in the opposite orientation. The latter site exists by (O2.1). The two positions differ in only one of the two grid coordinates, by a bounded amount. The old demand is met. The new charge at \(h\) is \(-q c_{uh}\) with desired type \(v\). This alternates down the two finite trees. With distinct orientations these two sites are distinct even if their positions coincide. A zero expansion needs no edge.

One can perform these additive operations separately for each initial term. Multiple visits to the same site or edge are summed. The number of descendants for a term is at most a constant times the product of the two tree sizes times one plus their total depths, including repeated terminal nodes. Indeed a history records one path in each tree, and the alternation is fixed. Each charge is its initial coefficient up to sign and one product of coefficients on each tree. In particular correcting the transpose does not entail repeated division by small row amplitudes. Interior denominator factors cancel in the charge formulation.

## 4. The terminal pairs

All residuals now occur at a distinguished type \(\alpha\) with partner \(z_\beta\), asking for the basis direction \(r_\beta\). The residual operator \(Z\) has \((DF)^*Z\) symmetric, by the initial compatibility and all symmetric additions. In the Riesz basis, the sum of charges at \(\alpha\) asking for \(\beta\) equals the sum at \(\beta\) asking for \(\alpha\). This follows either by writing the matrix in the two dual vectors of the basis or by the coefficient identity in [D13](../equivalence_20261227b/degree_sparse.md). By axis-exchange symmetry each of the two orientations carries exactly half of the sum for that ordered pair. For distinct \(\alpha,\beta\), the first orientation at \(\alpha\) and the second at \(\beta\) therefore request equal charges at the identical position \((z_\alpha,z_\beta)\). An edge of this common charge divided by \(\alpha_\alpha\alpha_\beta\) solves both, with the reflected edge for the other pair of copies. Same-type charges are solved by diagonal entries divided by \(\alpha_\alpha^2\). This proves the equations.

For clarity about infinite sums, the initial assignments, alternating corrections and final terminal totals have absolute sum bounded by
\[
       \sum_{n\ge1} C(Rn)^C e^{-cRn^b}
\]
with changed powers under the polynomial hypotheses. Under the alternative size bound include a factor \(\exp(C n^{b'}\log(2Rn))\). Both bounds are at most \(e^{-c'R}\) for large \(R\). This follows by absorbing half the exponent using \(b'<b\) and then summing. Thus all intermediate matrices converge absolutely and the symmetry calculation is valid. The same bound on the final norm follows. The reflected construction is identical for each of the finitely many \(G\)'s. Finally compressing the copies of head types back to their constant directions is allowed since both \(DF\) and \(DG\) are already constant across such fibers. Their copies lie within bounded distance of the origin. This proves O2. \(\square\)

In a slot application \(F\) may include columns of the form \(D_p Q\). Duplication repeats the scalar diagonal values outside the head. The head can retain its original matrix after the indicated final compression. No conjugation by the duplication is claimed to preserve arbitrary diagonal multipliers on the orthogonal complement.
