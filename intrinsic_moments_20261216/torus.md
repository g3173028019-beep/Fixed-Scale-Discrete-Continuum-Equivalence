# Character bands from two norms

## 1. Problem and conventions

Let \(X\) be finite with strictly positive probability weights \(w_x\), and \(0\ne V\subset\mathbb C^X\) a complex linear subspace. A discrete structure may single out \(V\), for example a graph and a spectral threshold. We impose no embedding of \(X\), generators, or correspondence with a manifold. A discrete metric may separate distinct sites by at least a fixed \(a>0\). Its geometry enters only through the hypotheses.

The initial forms on \(V\) are
\[
 Q_j(f)=\sum_x w_x |f(x)|^j,\qquad j=2,4 .
\]
An equivalence is a **complex-linear bijection preserving both forms on every vector**. The pointed version requires \(1\in V\) and preservation of 1. Targets here are subspaces spanned by finite sets \(A\) of distinct characters of a connected compact torus with Haar probability. No frequencies or basis of \(V\) are specified. In the pointed case \(0\in A\). In the unpointed case multiplying an entire band by one character is invisible. Call a band effective when \(A-A\) generates the whole character lattice, so relative phases separate points. A box is the full set \([-L,L]^d\cap\mathbb Z^d\) in some integral basis, up to a common shift in the unpointed problem. Assume \(L\ge1\).

## 2. Intrinsic data

Complex polarization recovers the Hermitian form (linear in its first entry) from \(Q_2\) and the product Gram form
\[
 B(f,g;h,k)=\sum_x w_x f(x)g(x)\overline{h(x)k(x)}
\]
from \(Q_4\). Indeed, the coefficient of \(z_1z_2\bar z_3\bar z_4\) in \(Q_4(\sum z_j f_j)\) is \(4B(f_1,f_2;f_3,f_4)\), even for repeated inputs. Quotient \(\mathrm{Sym}^2 V\) by the radical of this positive semidefinite form. Write \(W\) for the quotient and \(b(f,g)\) for the product class. In the given realization \(W=\operatorname{span}\{fg:f,g\in V\}\) with its actual \(L^2\) norm. Equivalence induces a unitary on \(W\).

Call a line extremal if its unit representatives satisfy \(Q_4=1\). The variance identity
\[
 Q_4(f)-Q_2(f)^2=\sum_x w_x (|f(x)|^2-Q_2(f))^2
\]
shows that these are precisely the constant-modulus lines. In any finite character subspace of a connected torus they are exactly the single-character lines. In fact let \(f=\sum_{p\in S}c_p\chi_p\) with all coefficients nonzero. Choose a real linear functional taking distinct values on \(S\). If \(|S|\ge2\), the Fourier coefficient of \(|f|^2\) at the difference between the unique maximum and minimum is a nonzero product of two coefficients, one conjugated. This contradicts constant modulus. Connectedness enters through the free character lattice.

## 3. Recognition theorem

**Theorem T1.** The following tests are necessary and sufficient for an equivalence to some finite character band of a connected torus, allowing the trivial group.

1. The set \(S\) of extremal lines consists of exactly \(\dim V\) mutually orthogonal lines.
2. Choose one unit representative \(u_s\) on each line. Each \(p_{st}=b(u_s,u_t)\) is a unit vector. Every pair of these vectors must be orthogonal or proportional. Record the proportionality classes as \(st\sim ij\).
3. Choose \(o\in S\), the line of 1 for the pointed problem. Form the abelian group
   \[
   G=\mathbb Z^{S}/\langle e_o,\ e_s+e_t-e_i-e_j\ (st\sim ij)\rangle,\qquad
   F=G/\operatorname{Tor}G .
   \]
   Write \(a_s\) for the image of \(e_s\) in \(F\). **No collision may be introduced by removing torsion.** Thus \(a_s+a_t=a_i+a_j\) must imply \(st\sim ij\).

For the pointed problem require \(1\in V\). Abstract forms without a finite positive realization would additionally need Hermitian and positivity hypotheses, unit product vectors and a simultaneous phase choice making proportional products equal. These properties hold automatically for our input.

**Proof.** Necessity of tests 1 and 2 follows from the lemma and character orthogonality. An equivalence takes each line to a character line with frequency \(k_s\), and \(st\sim ij\) holds exactly for \(k_s+k_t=k_i+k_j\). The assignment \(e_s\mapsto k_s-k_o\) factors through \(G\), and through \(F\) since the target is free. This proves test 3.

For sufficiency fix phases simultaneously. Evaluate at any one atom \(x_0\) and replace \(u_s\) by \(u_s/u_s(x_0)\). All values have modulus one. Proportional products now agree exactly since both equal 1 at that atom and equality in \(W\) is pointwise. Equivalently solve the phase equations obtained from \(B\) alone, which this proves consistent. Orthogonal products stay orthogonal. The \(a_s\) are distinct since \(p_{so}\) are orthonormal. On \(\widehat F=\operatorname{Hom}(F,U(1))\), map \(u_s\) to the evaluation character \(\chi_{a_s}\). Their Gram matrix is the identity. Their pair products have precisely the Gram matrix of the \(p_{st}\). Polarization proves preservation of both forms, and in the pointed case \(u_o=1\). This constructs the equivalence from intrinsic relations. \(\square\)

The construction of \(G\) is the based version of the universal Freiman group of order two. Killing \(e_o\) removes a translation parameter. Changing the origin replaces each label by its difference from the new origin, giving an isomorphic group. For the additive construction see [Blanco and Haghverdi, Theorem 4.17 and the quotient immediately following it](https://link.springer.com/article/10.1007/s10485-026-09852-4). The tests and consequences are derived here without a priority claim.

## 4. Exactly which dimensions and equivalences occur?

**Theorem T2.** Suppose T1 passes. Put \(r=\operatorname{rank}F\), \(A=\{a_s\}\subset F\) and
\[
 D=(A+A)-(A+A).
\]
Up to the choice of lattice coordinates, all effective target frequency sets with the given labelling, based at the indicated line, are obtained by quotients
\[
 F\longrightarrow F/K,\qquad K\ \text{saturated},\qquad K\cap D=\{0\}.
\]
Here saturated means that \(mx\in K\) with \(m\ne0\) implies \(x\in K\). Translate frequencies freely in the unpointed case. For unlabelled classification also divide by the permutations preserving the relation table (and the origin when pointed).

In particular, if \(r>0\), the possible effective dimensions are **every integer from 1 to \(r\)**. The maximal-dimensional model is unique up to lattice isomorphism and the stated shifts. Without effectiveness one can add invisible factors. For \(r=0\) the band consists only of one line and has effective dimension zero.

**Proof.** The factorization in T1 is onto the difference lattice. Its kernel is saturated exactly because the quotient is torsion-free. Preserving all pair coincidences and noncoincidences is exactly the test on \(D\). Conversely any such quotient works by T1. For \(r\ge1\), take integral coordinates and choose a primitive vector \((1,N,\ldots,N^{r-1})\) whose dot product vanishes on no nonzero member of \(D\). Finitely many nonzero polynomials exclude finitely many integer values. Use this as the first row of a map to \(\mathbb Z^j\), appending the coordinate rows 2 through \(j\). The first \(j\) columns have determinant one, so the map is onto and the first row prevents collisions. For \(j=r\) an onto map between free groups of the same rank has zero kernel. \(\square\)

**All isometries of the two forms.** In phase-normalized character bases each equivalence permutes the lines by a bijection preserving and reflecting pair sums, then multiplies each line by a phase \(c_s\). The exact constraint is \(c_sc_t=c_ic_j\) when \(st\sim ij\). Necessity follows from the extremal lines and the actual complex coefficients of \(B\), and sufficiency follows by expanding the two forms. Thus the phases are a common phase times a character of \(G\), with common phase fixed to one when pointed. This identifies the connected phase symmetry modulo scalar with a torus of dimension \(r\). It is intrinsic even when an effective completion has smaller dimension. Finite torsion in \(G\) may supply additional components.

**A torsion obstruction that passes tests 1 and 2.** Take \(X=\mathbb Z/31\) uniformly weighted and let \(V\) be the span of its characters with exponents \(0,1,2,4,8,16\). All ordered nonzero differences among \(1,2,4,8,16\) are distinct. Of these, the differences \(2a-a=a\) and their negatives coincide with differences involving 0. If a constant-modulus polynomial has support containing a pair of nonzero exponents not adjacent on the five-cycle of doubling, their difference occurs uniquely among the six exponents, a contradiction. The nonzero support therefore lies in at most one adjacent pair \(\{a,2a\}\). If both occur with 0, the difference \(2a-0\) occurs uniquely within this support. Any two-element support also has a unique nonzero difference. This proves test 1. Test 2 follows by character orthogonality. The pair relations \(2e_a=e_{2a}+e_0\) force \(31e_1=0\) in the based group, so all labels collapse in \(F\). Mapping them back to their original residues shows \(G=\mathbb Z/31\). No connected torus works.

## 5. A full box can be recognized without mode labels

**Theorem T3.** After T1, take the convex hull \(P\) of the recovered \(A\) in \(F\otimes\mathbb R\). There is an effective full box realization of dimension \(d\ge1\) and order \(L\) if and only if

- \(r=d\), and \(P\) is a parallelotope whose primitive edge directions at one vertex form a lattice basis of \(F\),
- all edge lengths in those primitive units equal the same even integer \(2L\ge2\),
- \(A=P\cap F\), and, for pointed equivalence, the center is the marked zero.

The criterion for a rectangular box allows separate even lengths. The center is then an intrinsic candidate for the constant line even if initially unmarked.

**Proof.** A box has based universal group \(\mathbb Z^d\) with no torsion. Base first at its center. The relations \(e_k+e_{\pm b_i}=e_{k\pm b_i}+e_0\) along unit steps inside it express every label as its integer combination of the coordinate labels \(e_{b_i}\), and opposite labels are negatives. Sending labels to their actual coordinates gives the inverse and rules out any further relation. A change of base just shifts the recovered cloud. This proves necessity. The edge basis and absence of holes give the box directly, proving sufficiency. Any pair-sum bijection of a box extends to an affine lattice bijection by the same argument. Such an automorphism preserves the center and permutes signed coordinate directions by its action on the edges. For the centered box every complex equivalence therefore consists of a signed coordinate permutation, translation of the torus and a common scalar phase. Requiring preservation of 1 removes that phase. \(\square\)

**Actual sampled points.** In the pointed box case the representatives normalized at \(x_0\) satisfy \(u_k=\prod_i u_{b_i}^{k_i}\) at every site by the step relations. Thus \(p(x)=(u_{b_1}(x),\ldots,u_{b_d}(x))\) is an intrinsically recovered sample map into the torus, unique up to the symmetries just proved. Coincident samples have combined mass. Without a marked unit one divides by the central unimodular function before reading off the point, and the original band carries this common pointwise phase. A metric on \(X\) is not determined by the two norms.

**The dimension caveat is sharp.** The full \(d\)-box also admits the effective circle frequencies
\[
 k\longmapsto k_1+B k_2+\cdots+B^{d-1}k_d,\qquad B=4L+1.
\]
Any difference of two pair sums has coordinates of magnitude at most \(4L<B\). Reduction modulo \(B\), then division and repetition, rules out a nonzero such difference in the kernel. These circle characters separate points because frequency 1 occurs. They form a sparse set for \(d>1\). Thus even point separation and the two exact forms do not force dimension four among unrestricted bands. At the higher moment \(Q_6\), collisions can already occur: the relation \(B b_1-b_2\) has coordinate sizes at most \(6L\) and is the difference of two triple sums. For any fixed higher moment ceiling \(2m\), choosing \(B>2mL\) restores the ambiguity through that ceiling. This is a finite construction for each prescribed test family.

## 6. A dimension theorem for complete frequency cuts

A set \(C\) in a lattice \(\Lambda\) will be called **lattice-convex** here if \(C=\Lambda\cap\operatorname{conv} C\). In particular the complete sublevel set of any positive definite quadratic form on the lattice has this property. In the argument below the weaker condition of containing every lattice midpoint of two of its elements suffices.

**Theorem T4 (midpoints).** From the product table form the predicate
\[
 s\equiv t\quad\Longleftrightarrow\quad
 st\sim jj\text{ for some }j\in S .
\]
If a midpoint-closed lattice band realizes the table, this is an equivalence relation. If it has \(c\) classes, every such realization with effective dimension \(d\) satisfies
\[
 \lceil\log_2 c\rceil\le d\le r .
\]
If \(c=2^r\), all such effective models have dimension \(r\) and are affinely lattice-isomorphic. In particular, a full four-box forces dimension **four** even among *all* effective lattice-convex bands, without assuming that another band is a box.

**Proof.** In the difference lattice of an effective realization two labels have the same residue modulo \(2\Lambda\) precisely when their midpoint is integral. Midpoint closure then makes this equivalent to the displayed predicate. There are \(2^d\) possible residues. Apply T2 for the upper bound and maximal-rank uniqueness. In a full box the labels in \(\{0,1\}^r\) already witness all \(2^r\) classes. In particular no proper rank-reducing projection of such a box can keep both the product table and every lattice midpoint. The explicit circle in Section 5 omits some midpoint. \(\square\)

**Variation.** If the original recovered cloud in \(F\) is midpoint-closed, the number of its represented residues is read directly from the predicate. Even without this closure, any subset of labels in which no two distinct elements have a retained midpoint gives the same lower bound with its cardinality in place of \(c\). This test can reject a low-dimensional interpretation without constructing a proposed map.

**The class matters even for a spectral cut.** A small extra flat torus with first positive eigenvalue above the fixed threshold contributes no new low characters. The larger product has the very same complete low eigenspace, norms and eigenvalues, but the retained functions fail to separate the extra points. The effective dimension, rather than the dimension of arbitrary factors, is what T4 bounds. A box need not itself be a ball for a single quadratic form. The theorem makes a conditional assertion about any midpoint-closed realization that exists.

## 7. Finite realizations and sharp counts

**Theorem T5.** For a box of order \(L\) the exact minimum number of positive atoms is \(N=(4L+1)^d\), even if neither the sample map nor a basis was given. At equality all weights are \(1/N\). After recovering coordinates, any two distinct nodes differ in some coordinate by a nontrivial \((4L+1)\)-st root of unity (in multiplicative notation). Conversely these separation conditions and equal weights with exactly \(N\) nodes suffice.

**Proof.** The dimension of \(W\) is the number of distinct pair sums, \(N\). Since \(W\subseteq\mathbb C^X\), this is a lower bound. More generally any band requires at least \(|A+A|\) atoms. For the centered box use the recovered samples of Section 5 and strip the common phase. The evaluation matrix
\[
 M_{x,k}=\sqrt{w_x}\,p(x)^k,\qquad |k|_\infty\le2L
\]
has orthonormal columns by the product Gram matrix. At equality it is unitary. Row norms give equal weights. Two rows are orthogonal if and only if one factor in the product of geometric sums \(\prod_i\sum_{j=-2L}^{2L}(p_i(x)/p_i(y))^j\) vanishes. This gives exactly the stated separation. The reverse implication uses orthonormal rows to get orthonormal columns, which give all pair product identities and the second moments. The uniform product grid of roots attains equality. \(\square\)

This lower bound is the product-space rank argument behind [exact trigonometric cubature, Proposition 3.5](https://arxiv.org/pdf/1807.01353#page=31). The row characterization also gives nonuniqueness of optimal samplings. For \(d\ge2\), with \(M=4L+1\), choose the first coordinate from the \(M\)-th roots, and in each first-coordinate slice rotate the entire second-coordinate grid by a separate arbitrary phase. Keep ordinary grids on the other factors. The pair condition holds whether the first coordinates agree or differ. For a generic selection the projection on the second axis has more than \(M\) points. Thus no signed permutation and translation can identify these samples with the product grid.

**A finite example supplied by discrete geometry itself.** Equip a product of \(d\) cycles of common length \(M\ge4L+1\) with edges of length \(a>0\), uniform measure and its commuting coordinate cycle Laplacians. Retain the simultaneous spectral subspace where each eigenvalue is at most \(4a^{-2}\sin^2(\pi L/M)\). This prescription is intrinsic to the product structure, symmetric under permutations and cyclic rotations. Diagonalization of each cycle by its characters gives exactly the label box. No two distinct pair sums coincide modulo \(M\), giving T1–T5. The continuous evaluations are recovered as above. For genuinely long wavelengths take one fixed \(M\) with \(M/L\) large. The first nonconstant wavelength in the graph coordinate is \(Ma\), and the shortest retained coordinate wavelength is \(Ma/L\). The moment result itself supplies no metric calibration on the torus.

There is even a realization with **one cyclic group** of order \(M^d\), the same minimum count at \(M=4L+1\) and a different notion of microscopic dimension. Use frequencies \(k_1+M k_2+\cdots+M^{d-1} k_d\bmod M^d\), \(|k_i|\le L\). A pair-sum difference has coordinates \(\le4L<M\) in magnitude, so reduction modulo \(M\) and successive division show zero is the only such difference mapping to zero modulo \(M^d\). This design can be picked by an intrinsic operator if the allowed input includes the corresponding spectral projection, but this latter choice supplies information. It is not the usual lowest band of one simple cycle. The next section gives a connected graph with one natural Laplacian and no projection in the input.

## 8. A four-dimensional theorem with one ordinary graph Laplacian

We now use the same space for the moment tests and the entire low spectral subspace. Write \(\Delta\ge0\) for the positive Laplacian, with inverse squared length as its scale. Use probability volumes. The following is the main example in this note.

**Theorem T6.** Let \(M\ge5\) be an integer. On the graph \(X=(\mathbb Z/M)^4\) with its ordinary cycle-product edges, length \(a>0\) and uniform mass, use
\[
 Hf(x)=a^{-2}\sum_{i=1}^4(2f(x)-f(x+b_i)-f(x-b_i)),\qquad
 \lambda=4a^{-2}\sin^2(\pi/M),\quad R=\lambda^{-1/2}.
\]
Here \(b_i\) are the four positive coordinate steps. Choose \(s=2\) for any \(M\ge5\), or \(s=3\) for \(M\ge7\). The input band is the full spectral subspace through \(s\lambda\), inclusive.

1. The two forms and the restricted operator are exactly equivalent to the entire corresponding spectral data of the square flat four-torus of circle radius \(R\). The equivalence also preserves conjugation after phase normalization, all products that land in the band, their orthogonal projections for arbitrary pairs, and the Gram form of all pair products.
2. Intrinsically the extremal lines and their products recover a free group of rank four. Among effective midpoint-closed character sets the dimension is forced to be four. The operator fixes the length scale. No rule identifying a graph point with a continuum point is required.
3. Suppose a smooth closed connected Riemannian manifold \(Y\), with normalized volume, has equivalent data on its **entire** spectral subspace through \(s\lambda\). Then there is a surjective Riemannian submersion \(p:Y\to\mathbb T_R^4\) with minimal fibers. The band consists of precisely the pullbacks of the torus band. If \(\dim Y=4\), the map is an isometry. The same conclusion holds if the band separates points or gives an immersion. Without these assumptions the base is forced, but the total dimension need not be four.

**Proof of existence.** Diagonalizing the graph by group characters gives eigenvalues \(\lambda\sum_i\sin^2(\pi k_i/M)/\sin^2(\pi/M)\) using least absolute residues. A coordinate of magnitude one contributes \(\lambda\). A coordinate of magnitude at least two contributes at least \(4\cos^2(\pi/M)\lambda>s\lambda\) under the stated hypotheses. Thus the label set is
\[
 A_s=\{k\in\{0,1,-1\}^4:\#\operatorname{supp}(k)\le s\}.
\]
The dimensions are 33 and 65. The continuum spectrum is \(\lambda|k|^2\), so its entire low band has the identical set and eigenvalues. Each coordinate of a pair-sum difference is in \([-4,4]\). Since \(M>4\), congruence and equality coincide there. Hence the product Gram tensors agree. This proof uses diagonalization to derive the correspondence. It never defines the graph operator by transporting a continuum operator. In fact their spectra disagree at higher modes.

**Proof of intrinsic recognition.** The \(a_{\pm b_i}\) are opposite generators. Split an arbitrary label into its nonzero signed steps along a path inside \(A_s\). At every step its sum is recorded as a product with the constant, so \(G=\mathbb Z^4\), as can also be checked by mapping each label to its original coordinates. The sets \(A_s\) are the lattice points of \(\{|x_i|\le1,\sum |x_i|\le s\}\). Their parity class counts are \(1+4+6=11\) and \(1+4+6+4=15\). Each exceeds \(2^3\). Apply T4. Alternatively the eigenvalue \(\lambda\) identifies eight extremal lines in four inverse pairs whose additive relations generate everything. The possible marked maps differ by permutation and inversion of the four axes and translation of the torus. This follows from T2, or directly by expressing each label as a short sum of signed steps. A unitary intertwining the operators takes the simple zero eigenline to the constant line, and a common scalar phase aligns the units. Since \(b(1,h)\) identifies \(V\) inside \(W\), its projection there recovers every projected product. The inverse pairs give conjugation. All functions of the restricted operator agree by finite-dimensional spectral calculus.

**Proof of geometric necessity.** Transport the eight normalized first character vectors to the unidentified continuum, writing \(z_i\) for one from each pair. Equality of the forms makes \(|z_i|=1\) everywhere, using smoothness and full support. The negative labels are \(\overline{z_i}\) because their products with \(z_i\) equal 1 in \(W\). All the short product relations hold pointwise for the same reason. Thus
\[
 \Delta z_i=\lambda z_i,\qquad
 \Delta(z_i z_j)=2\lambda z_i z_j\quad(i\ne j).
\]
Define the global closed real one-forms \(\alpha_i=-i\,\overline{z_i}\,dz_i\). In a local phase \(z_i=\exp(i\theta_i)\) they are \(d\theta_i\). With the positive Laplacian,
\[
 \Delta e^{i\theta}=e^{i\theta}(|d\theta|^2+i\Delta\theta).
\]
Consequently \(\Delta\theta_i=0,\ |\alpha_i|^2=\lambda\), and applying the identity to \(\theta_i+\theta_j\) gives \(\langle\alpha_i,\alpha_j\rangle=0\). The map \(p=(z_1,\ldots,z_4)\) to the torus with metric \(R^2\sum d\theta_i^2\) is therefore a Riemannian submersion. It is onto by openness and compactness. The chain rule gives
\[
 \Delta_Y(F\circ p)=(\Delta_{\mathbb T_R^4}F)\circ p
 \quad\text{for every smooth }F .
\]
The vertical contribution to the Laplacian of a pullback is the differential of \(F\) evaluated on the projected trace of the fibers' second fundamental form. The displayed identity thus says the fibers are minimal (a direct derivation is in [the sphere proof, Section 5](sphere.md)). Moreover every nonconstant pulled-back character integrates to zero by its positive eigenvalue, proving Haar pushforward. The additive paths give the asserted pullback band.

If the dimensions agree, compactness makes this local isometry a finite covering. A connected cover of a torus is a quotient of the same Euclidean universal cover by a subgroup of the period lattice. A proper finite cover has a strictly larger dual lattice \(\Lambda^*\supsetneq\mathbb Z^4\) in angular coordinates. Subtract nearest integers from any extra frequency. This gives a nonintegral vector \(v\) with \(|v_i|\le1/2\), so \(|v|^2\le1\). Its eigenfunction is orthogonal to every base character and has eigenvalue at most \(\lambda\), contradicting completeness of the retained spectral subspace. Thus there is only one sheet. Immersion or point separation excludes positive-dimensional fibers. \(\square\)

**Exact scope of the converse.** Every such submersion gives the moment and invariant operator data on the pullback band. It gives the entire low eigenspace if and only if the orthogonal complement of all pullback \(L^2\) functions has no eigenvalue through \(s\lambda\). Indeed the pulled-back characters form an orthonormal eigenbasis of a closed reducing subspace. Products with a sufficiently small fixed compact factor supply examples in every larger dimension. Without spectral completeness a nontrivial finite cover is possible even in dimension four.

A single macroscopic example is \(M=41\), \(s=3\). Here \(R=a/(2\sin(\pi/41))\), and the shortest retained continuum wavelength \(2\pi R/\sqrt3\) exceeds \(23a\). The equality is exact at this one size. Larger fixed \(M\) can be chosen in advance for any desired finite ratio. The recovered circumference is \(\pi a/\sin(\pi/M)\), different from the polygonal circumference \(Ma\). No graph-distance isometry is asserted.

## 9. Two sharp boundaries for the spectral result

**Proposition T7 (first level does not determine the metric).** In angular coordinates of period \(2\pi\), put \(0<\eta<1/2\) and let the inverse metric be \(\lambda A\), where
\[
 A=I+\eta\{\cos\theta_1(E_{23}+E_{32})+
                 \sin\theta_1(E_{24}+E_{42})\}.
\]
The eigenvalues of \(A\) are \(1,1,1-\eta,1+\eta\), so normalized volume is Haar and the columns are divergence-free. All eight first characters have eigenvalue \(\lambda\) since the diagonal is 1. On their orthogonal complement after excluding the constant, the energy is at least \(2(1-\eta)\lambda>\lambda\) times the norm squared by comparison to the square torus. Thus the full first band, all its moments and its Laplacian action agree with the square torus, and its functions separate points.

This metric has strictly negative scalar curvature. Remove the common factor \(1/\lambda\) and write it as \(dt^2+G(t)_{ij}dy_i dy_j\) with \(t=\theta_1\) and \(G\) the inverse of the transverse block. The only nonzero Christoffel symbols up to symmetry are \(\Gamma^t_{ij}=-G'_{ij}/2,\ \Gamma^i_{tj}=(G^{-1}G')^i_j/2\). Putting \(S=G^{-1}G'/2\) gives \(\mathrm{Scal}=-2(\operatorname{tr} S)'-(\operatorname{tr} S)^2-\operatorname{tr}(S^2)\) before rescaling, by substitution in the Ricci formula. Here \(\det G\) is constant, so \(\operatorname{tr}S=0\). The derivative \(G'\) never vanishes and \(S\) is conjugate to a symmetric matrix. Rotating the last two axes at a fixed point to evaluate the trace gives
\[
 \mathrm{Scal}=-\frac{\lambda\eta^2}{2(1-\eta^2)}<0.
\]
Indeed at \(t=0\) the transverse block of \(A\) has its off-diagonal \(\eta\) in positions \(1,2\) and its derivative has \(\eta\) in positions \(1,3\), giving \(\operatorname{tr}((G^{-1}G')^2)=2\eta^2/(1-\eta^2)\). The constant anisotropic cometric obtained by freezing \(A\) at zero is flat and has the same determinant and first spectral data as this curved example. Thus even absolute volume together with these first-level observations does not in general distinguish curved and flat tori.

**Proposition T8 (a sharp cutoff for positive graph Laplacians).** For the square flat four-torus with first positive eigenvalue \(\lambda\), consider an entire continuum spectral cutoff \(0\le\mu\le\Lambda\). Ask for a finite positive weighted set, a unital band with the two exact forms, and a graph operator \(H f(x)=\sum_y c_{xy}(f(x)-f(y))\), \(c_{xy}\ge0\), matching the continuum quadratic form there. Then
\[
 \boxed{\text{such data exist}\quad\Longleftrightarrow\quad\Lambda<4\lambda.}
\]
Below the threshold one may even ask for the graph band to be the entire spectral cutoff of its ordinary self-adjoint operator and for invariant action. The spacing is fixed and positive in each example. Prescribing an extra relation between the edge length and the rate would require rechecking the allowed parameters.

**Proof of the obstruction.** At and above \(4\lambda\) the continuum band contains \(1,z,z^2\) for a unit first character \(z\). Under a unital moment equivalence their discrete representatives satisfy \(|u(x)|=1\), \(v=u^2\) at every site by the variance and product tests. With \(\mathcal E(u)=\operatorname{Re}\sum_x w_x\bar u(x)Hu(x)\), direct expansion gives
\[
 4\mathcal E(u)-\mathcal E(u^2)
 =2\sum_{x,y} w_xc_{xy}
       (1-\operatorname{Re}(\bar u(x)u(y)))^2>0
\]
whenever \(\mathcal E(u)>0\). This contradicts \(4\lambda-4\lambda=0\). The strict inequality requires neither reversibility, a particular graph, nor invariance of the band. If the unit is unmarked but the operator acts invariantly and the zero eigenline is simple and constant, its phase can be aligned. For compressed forms alone use the unital hypothesis.

**Proof of existence.** For \(\Lambda<4\lambda\), choose a single integer \(M\ge5\) with \(4\cos^2(\pi/M)>\Lambda/\lambda\). Give all cycle edges the same positive rate \(\lambda/(4\sin^2(\pi/M))\), and any fixed edge length \(a>0\). For prescribed \(\lambda\) this rate is a free scale. The full cutoff on both sides is exactly \(A_s\) with \(s=\lfloor\Lambda/\lambda\rfloor\). Apply the same argument as in T6, including \(s=0,1\). No sequence of graphs or limit is used. \(\square\)

The proof extends verbatim to any number of square factors. For a rectangular torus with eigenvalues \(\sum_i\lambda_i k_i^2\) the threshold is \(4\min_i\lambda_i\). Choose each cycle rate to match \(\lambda_i\) and each length so its first double exceeds \(\Lambda\). The obstruction works more generally whenever the band contains a unit-modulus function and its square with the continuum Dirichlet law. It does not follow from dimension counting. A general signed matrix, an unrestricted nonlinear comparison, and a single positive transition are different problems.

### A single cyclic group and several spatial interpretations

Here is a case without tuning separate rates or presenting the retained subspace. Take the cyclic group of order \(41\cdot43\cdot47\cdot53\), with the symmetric Cayley generators that are 1 in one indicated residue and 0 in the other three, and their negatives. The Chinese remainder theorem identifies this graph with the four cycle product. Use edge length \(a\) and the same rate \(a^{-2}\) on all edges. Write \(M_i=41,43,47,53\) and \(\lambda_i=4a^{-2}\sin^2(\pi/M_i)\). At cutoff \(2\max\lambda_i\) all coordinate singles and mixed pairs occur, and no double occurs, since
\[
 2(\max\lambda_i)/(\min\lambda_i)
 < 2(53/41)^2 < 4\cos^2(\pi/41).
\]
The first inequality follows from decrease of \(\sin t/t\) on \((0,\pi)\). By the rectangular calculation, moments and the full spectral subspace agree exactly with those of the rectangular four-torus of radii \(\lambda_i^{-1/2}\). Mixed pairs force the same orthogonality of the phase differentials as in T6. In a four-dimensional completion a proper cover would have an extra frequency of energy at most \(\tfrac14\sum_i\lambda_i\le\max_i\lambda_i\), again impossible.

The underlying group has one cyclic generator. Its particular graph has four distinguished pairs of elementary steps. Treating the graph as a one-dimensional cell complex, filling product cells, or using minimal abelian generator count are different notions of microscopic dimension. None is inferred from the moment rank alone. Additional finite factors with first eigenvalue above the cutoff change the microscopic structure while preserving every retained datum. Such additions destroy point separation on the extra factors.
