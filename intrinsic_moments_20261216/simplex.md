# A four-dimensional example in which the next spectral level decides the dimension

This note gives an exact positive result and an exact obstruction for a nonsquare flat torus. It also exhibits two different dimensions with **complete**, point-separating first bands and identical moment and operator data. It uses the notation and polarization argument of [the character-band note](torus.md). A spectral cutoff is inclusive. All volume measures are probability measures and all equivalences are complex linear. Laplacians have nonnegative spectrum.

## 1. A relation visible to graph energies

Suppose a torus band contains 1, the characters of nonzero frequencies \(v_1,\ldots,v_m\) and their negatives, and every difference \(v_i-v_j\). Suppose also that
\[
 \sum_i t_i v_i=0,\qquad t_i>0,\qquad \sum_i t_i=1 .
\]
For a positive definite quadratic form \(q\), the variance identity gives
\[
 \sum_i t_i q(v_i)-\sum_{i<j}t_it_j q(v_i-v_j)
  =q\left(\sum_i t_i v_i\right)=0.                         \tag{1}
\]

**Lemma S1.** No positive jump generator on a finite positive measure space can match the compressed Dirichlet form on this band under a unital equivalence of \(Q_2,Q_4\).

**Proof.** The recovered functions \(u_i\) have modulus one at every atom. The products and inverse relations recorded by \(W\) identify every difference function with \(u_i\bar u_j\). At one ordered edge \((x,y)\) write \(z_i=\bar u_i(x)u_i(y)\). Its contribution to the left side of (1), with \(q\) replaced by the corresponding graph energies and before multiplication by the nonnegative edge mass, is
\[
 \sum_i t_i(1-\operatorname{Re}z_i)
 -\sum_{i<j}t_it_j(1-\operatorname{Re}(z_i\bar z_j))
 =\tfrac12\left|1-\sum_i t_i z_i\right|^2.
\]
Equality at every positive edge forces all \(z_i=1\), by strict convexity of the unit disk at 1. Then every \(u_i\) has zero energy, a contradiction. No translation invariance, detailed balance, or unrestricted multiplication is needed. \(\square\)

The two opposite vectors of a single frequency give the doubling obstruction of [T8](torus.md). More directions can force a strictly earlier obstruction. For any Euclidean frequency lattice with minimum squared norm \(\lambda\), a balanced family of at most five vectors has a difference with squared norm at least \(5\lambda/2\). Indeed the first sum in (1) is at least \(\lambda\), while \(\sum_{i<j} t_it_j=(1-\sum_i t_i^2)/2\le2/5\). Any balanced finite set in four dimensions contains a balanced subset of at most five by the convex hull theorem, discarding zero weights. Thus \(5/2\) is the earliest possible four-dimensional threshold **for this type of witness**. This argument gives no general lower bound for other types of obstruction.

## 2. The continuum and its spectrum

Let
\[
 T=\{(z_1,\ldots,z_5)\in U(1)^5:\prod_i z_i=1\},\qquad
 \Gamma=\mathbb Z^5/\mathbb Z(1,1,1,1,1).
\]
The character \(\chi_{[k]}(z)=\prod_i z_i^{k_i}\) is well defined. Let \(v_i=[e_i]\). They generate \(\Gamma\), satisfying exactly one integral relation \(\sum_i v_i=0\). Prescribe the flat metric whose positive Laplacian has eigenvalues
\[
 q([k])=\frac{\lambda}{4}\sum_{i<j}(k_i-k_j)^2
 =\frac{\lambda}{4}\left(5\sum_i k_i^2-\left(\sum_i k_i\right)^2\right),
 \qquad \lambda>0.                                         \tag{2}
\]
The expression is positive definite on the real quotient. The \(v_i\) form a regular simplex in the dual metric, with squared norm \(\lambda\), mutual inner product \(-\lambda/4\), and \(q(v_i-v_j)=5\lambda/2\).

**Shell computation.** If the largest and smallest entries differ by at least two, the extreme pair contributes at least 4 to the sum of squares, and each of the three remaining entries contributes at least 2 in its differences from the two extremes. Hence \(q\ge5\lambda/2\). Equality is attained by \(e_i-e_j\). Otherwise subtract the minimum and obtain a binary vector with \(j\) ones. Its eigenvalue is \(j(5-j)\lambda/4\). The zero mode has two binary representatives. The complete part strictly below \(5\lambda/2\) is therefore
\[
 0,\quad\{\pm v_i\}_{i=1}^5,\quad
 \{\pm(v_i+v_j)\}_{i<j},\qquad
 \text{eigenvalues }0,\lambda,3\lambda/2 .
\]
It has dimension \(1+10+20=31\).

## 3. An independently defined finite graph

For any fixed integer \(M\ge5\) use the vertex group and steps
\[
 X_M=\{x\in(\mathbb Z/M)^5:\sum_i x_i=0\},\qquad
 \{\pm(e_i-e_j):i<j\}.
\]
Give the undirected graph equal edge length \(a>0\), uniform mass, and a common positive conductance rate \(c\). It has \(M^4\) vertices, degree 20, and is connected since \(e_i-e_5\) generate it. Let \(H\) be its ordinary positive graph Laplacian multiplied by \(c\). Group diagonalization labels the characters by residues \(k\bmod M\) modulo a common shift. Indeed testing \(e_i-e_5\) identifies the annihilator. Acting on those characters gives
\[
 q_M(k)=4c\sum_{i<j}\sin^2(\pi(k_i-k_j)/M).
\]
Set \(\lambda=16c\sin^2(\pi/M)\), the value for a singleton. All binary labels give exactly (2). The values on a nonbinary label are bounded below by
\[
 \mu_M=\frac{\lambda}{4}\big(4\cos^2(\pi/M)+6\big)>3\lambda/2. \tag{3}
\]
Here nonbinary means no common shift makes every residue either 0 or 1. Then some pair has cyclic distance at least two, since a cycle of length at least five has no triangle. That pair contributes at least \(4\cos^2(\pi/M)\) in units of \(\sin^2(\pi/M)\). For each other entry, the two terms to the extremes total at least 2 in these units. If it equals one extreme this follows from \(4\cos^2(\pi/M)>2\), and otherwise both terms are at least one. Equality in (3) occurs at a difference of unit vectors.

The complete low bands up to \(3\lambda/2\) are now matched by their intrinsic spectral calculation. Orthogonality of finite characters shows that four binary labels give a nonzero polarized moment exactly when their pair-sum difference is constant modulo \(M\). Its entries lie in \([-2,2]\), so this means literally constant, precisely the continuum condition. The same holds for second moments. Thus the equivalence is exact. The recovered group and its uniqueness are proved next. No site map or assignment of frequencies is part of the graph input.

**Theorem S2 (sharp threshold).** For the target (2), there exists a finite unital realization preserving both norms and the compressed positive jump form on the entire band through \(\Lambda\ge0\) **if and only if**
\[
                         \Lambda<5\lambda/2 .
\]
It can even match invariant Laplacian action on the complete graph cutoff.

**Proof.** At or above the threshold apply S1 to \(v_1,\ldots,v_5\) with equal weights. Below it take a single \(M\ge5\) with \(\sin^2(\pi/M)<5/2-\Lambda/\lambda\), possible for example by choosing \(M>\pi/\sqrt{5/2-\Lambda/\lambda}\). Set the positive rate by the formula for \(\lambda\). Then (3) puts every unwanted graph level above the cutoff. The preceding proof gives the exact match. There is no sequence of approximating spaces. For intrinsic examples at cutoff \(3\lambda/2\) one can fix \(c=a^{-2}\) first and read off \(\lambda\). \(\square\)

## 4. Genuine ambiguity followed by rigidity

**Theorem S3.** At the first positive level, the graph in Section 3 and the continuum in Section 2 have the same two forms and restricted Laplacian as the complete first band of a square **five**-torus of first eigenvalue \(\lambda\). Both continuum bands separate all points of their respective tori. At the second level the graph data recover four dimensions, the relation between the five first directions, and the entire continuum metric up to isometry among smooth closed connected four-dimensional Riemannian realizations with complete cutoff.

**First level.** For the labels \(0,\pm e_i\) any pair-sum difference has \(\ell^1\) norm at most four. The shortest nonzero multiple of \((1,1,1,1,1)\) has norm five, so none is seen. The product Gram form is identical to that on the five-dimensional cross of coordinate directions. Those labels exhaust the complete first band there, just as Section 2 gives the complete first band on \(T\). The coordinates generate both character lattices. Short relations at this level express each opposite as an inverse, and otherwise leave all five positive generators free, since mapping to the five-dimensional cross provides an inverse. The based universal group is \(\mathbb Z^5\). Thus neither completeness nor point separation alone fixes the dimension at this level.

**Second level.** From the two forms recover all extremal lines and normalize at one atom as in T1. The constant is distinguished by the simple zero eigenvalue. The first positive lines split into five pairs by the inverse product test. Every second-level label is a sum of two first-level labels. In the presentation by pair relations the following is now a short equality:
\[
   (v_1+v_2)+v_3=(-v_4-v_5)+0 .                             \tag{4}
\]
Both parenthesized labels belong to the band. This recovers the missing primitive relation. Since the evident map onto \(\Gamma\) exists and the labels are generated by the five with that relation, the based universal group is exactly \(\Gamma\). No torsion is present. These steps can be performed without knowing an orientation of the inverse pairs. The relation subgroup on choosing five representatives is generated by a sign vector, and reorientation makes all its entries positive, uniquely up to simultaneous reversal. In particular any operator-preserving equivalence fixing 1 must permute the five directions, possibly invert all of them, and translate on \(T\). These operations all work. The phases are translations by T2.

Modulo 2 the label set represents all 16 classes of \(\Gamma/2\Gamma\), represented by binary strings modulo complement. The label set is the full lattice intersection with the sublevel ellipsoid in (2). Thus the midpoint test T4 applied to the recovered product table forces dimension four in every effective midpoint-closed character realization. Without operator labels the same table already gives that dimension in this class. With eigenvalues, the metric is fixed by polarizing the first and second levels.

**Arbitrary smooth realizations.** Suppose the input is a unital complex band on a smooth closed connected Riemannian \(Y\) with the matching two forms and exact invariant Laplacian action. With complete cutoff the constant can always be aligned by phase. The pointwise products recovered from the Gram tensor give smooth functions \(z_i\) with
\[
 |z_i|=1,\quad\prod_i z_i=1,\quad
 \Delta z_i=\lambda z_i,\quad
 \Delta(z_i z_j)=\tfrac32\lambda z_i z_j\quad(i\ne j).
\]
The five-fold identity follows from (4) and inverse pairs. Set \(p=(z_i):Y\to T\). With \(\alpha_i=-i\bar z_i\,dz_i\), the local phase computation of T6 yields
\[
 \sum_i\alpha_i=0,\qquad
 \langle\alpha_i,\alpha_j\rangle
   =\frac{\lambda}{4}(5\delta_{ij}-1).
\]
This matrix has rank four, kernel the diagonal and the exact cometric (2). All local phases are harmonic. Consequently \(p\) is a surjective Riemannian submersion and
\[
 \Delta_Y(F\circ p)=(\Delta_T F)\circ p
\]
on all smooth functions. Its pushforward of normalized volume is Haar by character integration. The original band is precisely the pullback of the 31 functions. These arguments force dimension **at least four** even without assuming a torus. The base is four-dimensional, and an extra small compact factor remains undetectable.

In dimension four \(p\) is a finite Riemannian covering. Use \(v_1,\ldots,v_4\) as lattice basis. A nontrivial covering would give a strict superlattice of \(\Gamma\) in the dual space. Subtract the nearest integer in each of the four basis coordinates of a new element, leaving an element \(v\notin\Gamma\) with \(|v_i^{\rm coord}|\le1/2\). Use the representative \((v_1^{\rm coord},\ldots,v_4^{\rm coord},0)\) in (2). Then
\[
 q(v)\le\frac{5\lambda}{4}\sum_{i=1}^4 |v_i^{\rm coord}|^2
       \le\frac{5\lambda}{4}<\frac{3\lambda}{2}.
\]
This gives an extra eigenfunction orthogonal to the recovered band, impossible for a complete cutoff. Thus \(p\) is an isometry. \(\square\)

### What the graph itself fixes

With \(M=101,\ c=a^{-2}\), all 31 modes have continuum wavelength at least \(2\pi/\sqrt{3\lambda/2}>41a\), at strictly fixed nonzero \(a\). This follows from \(\sin(\pi/101)<\pi/101\). The group formula avoids materializing \(101^4\) vertices. The proof works already for \(M=5\), though that small example is useful for exact enumeration rather than scale separation.

The two forms and operator on the 31-dimensional complex subspace determine its multiplication projected to the subspace, its complete pair-product Gram space and all functions of the restricted operator. They force the described continuum under the stated hypotheses. The entire graph and the continuum still have different dimensions as vector spaces of all functions. In particular, products of arbitrarily many observables cannot agree: on the graph a coordinate has \(M\)-th power one and on the torus it does not. The rank-four recovery is conditional on these observations and models. It assigns no universal meaning or value to microscopic \(n\).

## 5. Raising the moment order and raising the cutoff give different information

**Proposition S4.** Keep the same graph with \(M\ge7\) and only its first 11 modes. Among effective midpoint-closed character bands of connected tori, observing \(Q_6\) in addition to \(1,Q_2,Q_4\) now forces dimension four. Even knowing *all* first-band moments of the resulting continuous model and the complete first eigenspace with its eigenvalue does not identify its metric. The 31-mode theorem instead determines both using \(Q_2,Q_4\) and the operator.

**Proof.** Polarizing \(\int |f|^6\) recovers the Gram matrix of triple products. Padding by 1 also gives integrals of unbalanced products whose positive and negative degrees are separately at most three, and inverse characters turn a factor into a conjugate when required. The equality
\[
 \int z_1 z_2 z_3\,\overline{\bar z_4\,\bar z_5\,1}=1
\]
holds for suitably oriented and phase-normalized first characters on the four-torus, while no orientation of the five independent pairs on the five-torus gives a nonzero integral. The unit-modulus property makes this an exact five-fold identity. On the finite graph every triple-sum difference has entries in \([-6,6]\) in a coarse bound. More precisely its \(\ell^1\) norm is at most 6, so two distinct entries differ in absolute value by at most 6. Congruence to a common residue modulo \(M\ge7\) therefore forces literal equality. All sixth moments match the four-torus.

The detected relation gives rank at most four. The midpoint hypothesis is important because for unrestricted sparse character bands the digit encoding of T2 still works at moment six. In any effective midpoint-closed model, the oriented frequencies \(w_i\) generate the lattice and obey \(\sum w_i=0\).

Distinct signed first directions are all distinct modulo 2 up to sign by the midpoint observation. If rank is at most two, there are at most three nonzero residues, impossible. In rank three their five nonzero residue classes are distinct and sum to zero by the five-fold identity. The seven nonzero vectors of \(\mathbb F_2^3\) sum to zero, so the two omitted distinct nonzero vectors would also sum to zero. This is impossible. Thus for **complete** effective character cutoffs the rank is exactly four. The same proof works for midpoint-closed bands with the given character relations. The first four oriented frequencies then form an integral basis by generation and the primitive relation.

For the metric counterexample write \(P=I-\mathbf1\mathbf1^T/5\) and \(D=(e_1-e_2)(e_3-e_4)^T+(e_3-e_4)(e_1-e_2)^T\). For \(0<t<1/8\) use
\[
 q_t([k])=\frac{5\lambda}{4}k^T(P+tD)k .
\]
The symmetric matrix \(D\) annihilates the diagonal direction, has zero diagonal and has eigenvalues \(2,-2,0,0\) on \(\mathbf1^\perp\). All five first characters keep their eigenvalues, while all other nonconstant frequencies cost at least \((1-2t)3\lambda/2>\lambda\). Thus the first band stays complete. Normalized Haar measure is unchanged, so all moments of that band agree among these continua. The cometric determinant ratio on the quotient is \(1-4t^2\), hence the actual volumes are pairwise different. This proves nonisometry. The finite graph is asserted to reproduce the indicated finite moment tests, not this whole infinite family of moments. \(\square\)

A fifth mixed product, available from a polarized sixth norm with the unit, suffices for the dimension argument. All lower joint moments up to degree four agree in the two continuous first-band examples. One can therefore locate the exact first mixed degree that distinguishes this pair.
