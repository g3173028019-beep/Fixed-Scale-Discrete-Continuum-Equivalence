# A finite tensor test for the metric seen by independent cosines

27 December 2026. Companion to [GC](growth_max_cosines.md). The growth theorem needs unlimited word lengths. The metric parameters of the cosine sector can be recovered much earlier. The following test uses a single positive wait, even for the longest words.

## 1. Recovery up to the unavoidable axis reflections

Let \(K\chi_p=e^{-p^\top A p}\chi_p\) on an \(r\)-torus with Haar probability and a positive definite real symmetric matrix \(A\). The chosen heat time is included in \(A\). Take \(f_i=2\cos\theta_i\). Use all the observed real lines, with the unit and the restricted step. If the axes are not given, suppose the observed space is exactly their span with the unit and the one-step multipliers \(e^{-A_{ii}}\) are distinct. Then the step singles out each real eigenline, and the norm \(\sqrt2\) fixes the scale. The following measurements do not depend on the choice of sign in any line.

**Theorem GP.** The restricted step and a finite list of positive-gap palindromes with length at most \(2r\) determine \(A\) up to conjugation by diagonal signs, and permutation of the axis labels if they are unordered. Once a visible basis of cosines is fixed, no simple-spectrum assumption is needed for this conclusion. For distinct diagonal entries on the specified observed space this gives a dictionary-free criterion for equality of **all** positive-gap stationary tensors within the family. In general it identifies the induced angle metric, not an arbitrary ambient covering torus, flat extension or hidden space.

Use the word on
\[
             i_1,i_2,\ldots,i_k,i_k,\ldots,i_2,i_1
\]
with every gap equal to one, the \(i_j\) all distinct. Write \(T_I\) for its scalar value and \(c_j=2(k-j)+1\). Then
\[
   T_I=e^{-\sum_{j=1}^k c_j A_{i_j i_j}}
       \sum_{\sigma\in\{\pm1\}^k}
       \exp\left[-2\sum_{l<j} c_j A_{i_l i_j}\sigma_l\sigma_j\right].
                                                                    \tag{35}
\]
Indeed if \(h=f_{i_k}K f_{i_{k-1}}\cdots K f_{i_1}\), with multiplication at each insertion, the palindrome equals \(\langle h,Kh\rangle\) by reversibility. The \(2^k\) signed partial sums terminate at distinct Fourier frequencies because the indices are distinct. Each prefix energy except the last occurs twice in the square and the last occurs once. Thus the \(j\)-th diagonal term and every cross term introduced at position \(j\) occur exactly \(c_j\) times, giving (35).

**Proof of GP.** The diagonal entries are known from the step. For each pair,
\[
                 T_{ij}=4e^{-3A_{ii}-A_{jj}}\cosh(2A_{ij}),
\]
so all edge magnitudes \(|A_{ij}|\) are determined, including zeros. Form the simple graph of nonzero off-diagonal entries. For each chordless cycle choose its vertices in cyclic order as the list \(I\). Write \(E_I\) for its edges, \(z_{lj}=2c_j A_{i_l i_j}\) for \(l<j\) in that edge set. Then (35) becomes
\[
    T_I=2^k e^{-\sum_j c_j A_{i_j i_j}}
               \prod_{(l,j)\in E_I}\cosh z_{lj}
               \left(1+(-1)^k\prod_{(l,j)\in E_I}\tanh z_{lj}\right).
                                                                    \tag{36}
\]
Indeed factor each edge term as \(\cosh z\,(1-\sigma_l\sigma_j\tanh z)\). The sign average kills every selection of edges having an odd degree at any vertex. On a chordless cycle the only even selections are the empty and full cycle. Thus the known nonzero absolute values determine the sign product on that cycle from one observed scalar. The same conclusion holds for triangles.

Every cycle with a chord splits into shorter cycles, whose sign products multiply to the original one since the chord contributes twice. Hence all cycle sign products are determined. If two sign assignments give the same products, their ratios on a spanning forest can be written \(s_i s_j\) by assigning a sign at each root and propagating along the tree. Every remaining edge then has this ratio by the product on its fundamental cycle. Thus the two matrices differ by diagonal sign conjugation. Conversely such a conjugation is realized by coordinate reflections preserving each cosine. Permuting labels simply reorders the angles, and changing the sign of any probe is realized by a translation by \(\pi\) in its angle. All these maps preserve the full collection of corresponding stationary tensors. With simple observed spectrum the matching of lines is recovered by the restricted step, completing the test. \(\square\)

For a tree of interactions, fourth order suffices independently of the number of vertices. If all chordless cycles are triangles, sixth order suffices. The result is a metric test within the specified cosine family. If a general atomic model matches this finite list, the list alone does not certify that it matches the unlimited positive-gap protocol.

## 2. Sharpness with a complete smooth band

**Theorem GP2.** For each \(r\ge3\), two closed connected smooth flat manifolds of dimension \(r+1\) admit the same complete low-band step and all stationary tensors of length \(<2r\) under a common identification, for arbitrary integer waits even allowing zero. One positive-gap tensor of length \(2r\) differs, and no change of the band identification can eliminate this discrepancy. In particular for smooth four-dimensional targets length six can be the first failure.

**Proof.** Use matrices \(A^+,A^-\) with distinct diagonal entries \(1+i/(10r)\), \(1\le i\le r\). The off-diagonal graph is the simple \(r\)-cycle. Give every edge magnitude \(1/32\), and change the sign of exactly one edge between the two matrices. The off-diagonal absolute row sums are \(1/16\), so the lower quadratic bound is \(15/16\) times the squared Euclidean norm. Both matrices are positive definite and every integral frequency outside \(0,\pm e_i\) has energy at least \(30/16\).

For each matrix form the \((r+1)\)-torus of angles \((\theta,y)\) with cometric \({\rm diag}(A^\pm,4)\) and divide by the free isometric involution
\[
                        (\theta,y)\longmapsto(-\theta,y+\pi).
\]
Use unit heat time and cutoff \(\Lambda=3/2\). Frequencies with nonzero last index have energy at least 4. On the invariant sector the remaining low frequencies give exactly \(1,f_1,\ldots,f_r\), with distinct nonconstant multipliers. These functions have the same inner products and restricted step on both quotients. Every word lifts to the corresponding cosine word on the base torus.

Expand any tensor multilinearly on the listed basis. A word in which some axis occurs oddly vanishes by the translation \(\theta_i\mapsto\theta_i+\pi\), which preserves the heat action and Haar law and negates just that probe. At length \(<2r\), every surviving word therefore uses a proper subset of the axes. On that subset the interaction graph is a forest, so its two principal matrices are related by sign conjugation. All operations in this word stay inside these coordinates and the cosine values are fixed by the corresponding coordinate reflections. Thus every such tensor agrees under the *same* identification \(f_i^+\leftrightarrow f_i^-\), independent of which subset was used in its proof. Constants or zero waits do not affect the argument.

At length \(2r\) use the whole cycle in (36). The sign product has changed and no edge magnitude is zero, so the scalar differs. All unital isometries intertwining the low step can only change individual probe signs because each nonconstant multiplier is simple, and each probe occurs twice. Thus the two manifolds have genuinely different restricted observations at that order. \(\square\)

The reached lower-dimensional sector in this example gives a second exact dimension statement. Its sharp bounded-jump positively separated Euclidean threshold for the *unlimited* positive-gap family is \(r+1\) by GC. For existence in that dimension one can use GM on the \(r\)-torus with the affine group \(\{I,-I\}\) and take the invariant sector. Even though the inversion alone has fixed points, GM's algebraic orbit step applies unchanged: on this auxiliary torus take the closed even subspace with its normalized measure and multiplication. All the arguments for equivariance, spectral completeness on the invariant sector, lattice placement and positivity use only the finite group action. This invariant sector is precisely the one seen by the displayed smooth quotient's low probes, by GC §6 since the interaction graph is connected. The auxiliary quotient need not be interpreted as a smooth manifold. For \(r=3\) this exhibits a smooth four-dimensional full cutoff admitting microscopic dimension four because the reached angle sector has rank three. The first phases of the square four-torus instead have rank four and threshold five.
