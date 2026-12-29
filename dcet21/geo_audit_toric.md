# An independent check of the determinant criterion and triangularization at every torus rank

## 1. Scope and result

The determinant theorem [TB and TB4](rf_toric.md) passes under the stated assumptions. The classification of the maximal free case, the signs on the four-manifold examples, the exponent \(d+1\) and the distinction between prescribed finite and infinite lists are correct. Below I give an alternative proof of TB4 which also classifies **all** constant determinants in the nonmaximal case \(p<k\). Sections 4–6 check the analytic and geometric inputs. Throughout, constant determinant means constancy of the polynomial \(Q\) from (TB2), with the radial factors included.

**Theorem GT.** Let \(m=2k-p\), \(n_0=m-k=k-p\) and keep the rod vectors and positive constants of TB. Write
\[
        C_* = A+2\sum_i c_i(a_i a_i^\top+b_i b_i^\top).
\]
Suppose \(C_*\) is positive definite. Choose the sign of each \(b_i\) separately, which does not change the cometric. Put
\[
        u_i=\sqrt{c_i}\,(a_i+b_i),\qquad
        v_i=\sqrt{c_i}\,(a_i-b_i),\qquad
        \langle w,z\rangle_*=w^\top C_*^{-1}z.
\]
Then \(Q\) is constant if and only if some choices of signs and some ordering of the pairs satisfy
\[
       \langle u_i,u_j\rangle_*=\delta_{ij},\qquad
       \langle u_i,v_j\rangle_*=0\quad(i\le j).                  \tag{GT1}
\]
Any such choice gives a positive cometric everywhere, so testing \(C_*>0\) at the center suffices in the constant case. There is an equivalent constructive parametrization without inverting an unknown matrix.

* After the signs and ordering have been chosen, the vectors \(u_i\) must be linearly independent. Choose an \(n_0\)-dimensional complement \(Z\) to their span such that
\[
                  v_j\in Z+\operatorname{span}\{u_i:i>j\}.       \tag{GT2}
\]
* Let \(E\) range over positive semidefinite matrices with image \(Z\) and rank \(n_0\). Rank zero is permitted. Exactly the admissible corrections for these choices are
\[
                              A=E-\sum_j v_j v_j^\top .          \tag{GT3}
\]

Thus there is a finite linear feasibility test for whether a given list of rods admits any correction. For each choice of signs and ordering ask for linear forms \(\ell_i\) with \(\ell_i(u_j)=\delta_{ij}\), \(\ell_i(v_j)=0\) whenever \(j\ge i\). Then \(Z=\bigcap_i\ker\ell_i\) gives the required complement. The positive scales \(c_j\) do not affect feasibility, since the ordinary and difference vectors in each pair scale together. For integral rods the linear test after removing these scalar factors can be carried out over the rationals.

## 2. An identity for indefinite pencils

Let \(V\) be the \(m\times 2k\) matrix with the paired columns \(u_i,v_i\), and define
\[
     G=I_{2k}-V^\top C_*^{-1}V,\qquad
     J(t)=\bigoplus_{i=1}^k
            \begin{pmatrix}0&t_i\\t_i&0\end{pmatrix},
       \qquad t_i=1-2x_i .
\]
One has \(C_*=A+VV^\top\). On the two complementary lines of a pair, the weights of \((I-J(t))^{-1}\) are \(1/(1-t_i)\) and \(1/(1+t_i)\). The sums and differences of \(u_i,v_i\) recover \(2\sqrt{c_i}\,a_i,2\sqrt{c_i}\,b_i\). Consequently
\[
 \begin{split}
 C(x)&=C_*+V\big((I-J(t))^{-1}-I\big)V^\top,\\
 \frac{Q(x)}{Q(\tfrac12,\ldots,\tfrac12)}
      &=\frac{\det C(x)}{\det C_*}\prod_i(1-t_i^2)
        =\det(I-J(t)G).                                         \tag{GT4}
 \end{split}
\]
The last identity follows from \(\det(I+AB)=\det(I+BA)\), then multiplying the smaller determinant on the left by \(I-J\). It holds as a polynomial identity.

Here is the linear algebra statement behind the proof, valid over real or complex scalars. Let \(G\) be any symmetric \(2k\times2k\) matrix, and pair its indices as just above. Use \(a\mapsto\bar a\) for the fixed-point-free involution interchanging the members of each pair, unrelated to complex conjugation.

**Lemma GTL.** The polynomial \(\det(I-J(t)G)\) is identically one precisely when, after swapping indices within pairs and reordering the pairs, the entry of \(G\) in the first row of each pair vanishes in the two columns of that pair and all later pairs.

**Proof of necessity.** Work over the field of rational functions in \(t\) and introduce the symmetric matrix
\[
             R=G(I-JG)^{-1}=(I-GJ)^{-1}G .
\]
For a pair \(\{b,\bar b\}\) of index \(j\) the logarithmic determinant derivative and the inverse derivative give
\[
         R_{b\bar b}=0,\qquad
      \partial_{t_j} R_{ac}=R_{ab}R_{\bar b c}+R_{a\bar b}R_{bc}.
                                                                   \tag{GT5}
\]
The first equation uses \(-2R_{b\bar b}=\partial_{t_j}\log\det(I-JG)\). Differentiating it with respect to the same variable gives \(R_{bb}R_{\bar b\bar b}=0\). Mark each index \(a\) with \(R_{aa}=0\). Every pair has a marked member. For every marked \(a\), differentiating its diagonal with respect to each variable gives \(R_{ab}R_{a\bar b}=0\). In particular, no marked row meets both members of a pair in nonzero functions. In this paragraph and the next, zero means identically zero in the field.

Draw an arrow \(a\to b\) from a marked index \(a\) if \(R_{a\bar b}\ne0\). This forces \(R_{ab}=0\). By differentiating that equality with respect to the variable of \(b\), the second part of (GT5) gives \(R_{a\bar b}R_{bb}=0\), so \(b\) too is marked. This directed relation on marked indices is transitive. If \(a\to b\to c\), then
\[
             \partial_{t_j}R_{a\bar c}
                   =R_{a\bar b}R_{b\bar c}\ne0 .
\]
Hence \(a\to c\). It is irreflexive by the first part of (GT5). On the nonempty finite set of marked indices there is therefore a terminal index with no outgoing arrows. Its entire row of \(R\) is zero. Evaluation at \(t=0\) shows its row of \(G\) is zero as well.

Choose this as the first member of the first pair. Set its variable to zero in the polynomial determinant identity. The two rows of \(I-JG\) of this pair are now the corresponding identity rows, so the principal submatrix on all the other pairs satisfies the same identity. Induction proves the required ordering.

**Sufficiency.** If the first row of the first pair in \(G\) vanishes, the second row of that pair in \(I-JG\) is its identity row. The first column is also an identity column by symmetry of \(G\). Expansion in that row and column removes the pair. Induct on the remaining pairs. \(\square\)

Apply GTL in (GT4). Swapping \(u_i,v_i\) is exactly changing the sign of \(b_i\). The vanishing rows of \(G\) give (GT1), and conversely.

## 3. Parametrization, positivity and the maximal case

For (GT1) let \(Z\) be the orthogonal complement of the \(u_i\)'s in the star inner product. Those vectors are orthonormal, so
\[
           E=C_*-\sum_i u_i u_i^\top
             =C_*^{1/2}(I-\Pi)C_*^{1/2},
\]
where \(\Pi\) is the Euclidean orthogonal projection onto the span of \(C_*^{-1/2}u_i\). This proves (GT2)–(GT3), including the rank and image of \(E\). Conversely if \(E\) is as stated, write \(E=W W^\top\) where the \(n_0\) columns of \(W\) form a basis of \(Z\). Then \(C_*=[U\ W][U\ W]^\top\) for \(U=[u_1,\ldots,u_k]\). The square matrix \([U\ W]\) is invertible and its columns are orthonormal in the star inner product. This proves the converse.

The interior cometric stays positive because its center is positive, its determinant never vanishes there, and the open cube is connected. On the closed manifold the full cometric is a smooth modification of the uncorrected quotient cometric. The ratio of these two full determinants is \(Q/Q_{\rm original}\) on the dense principal stratum. The denominator extends as a positive function on the entire closed cube by the boundary argument of TB, or by evaluating the Gram determinant of the uncorrected rank-one terms on the surviving quotient lattice. The ratio extends continuously and stays positive. By continuity of the full cometric this rules out any zero eigenvalue at a boundary point.

If \(p=k\), the complement \(Z\) is zero. Since \(a_i=(u_i+v_i)/(2\sqrt{c_i})\) and \(b_i=(u_i-v_i)/(2\sqrt{c_i})\), each of the \(a_i,b_i\) agrees modulo the span of the later \(u_j\)'s with \(u_i/(2\sqrt{c_i})\). The later \(a_j\)'s span exactly the later \(u_j\)'s by triangular elimination. Thus the \(b_i\)'s in the \(a_i\)-basis form a triangular matrix with unit diagonal. Reversing the simultaneous order gives the upper-triangular convention of TB4. Conversely a unit triangular matrix in the \(a_i\)-basis gives (GT2) in the corresponding order. The correction (GT3) reduces to the one in TB4. In the normalization \((b_i)_i=1\), the signs of the \(b_i\) are forced and the correction is unique. This argument covers arbitrary cycle lengths and avoids a determinant-sign ambiguity in larger cubes.


## 4. Check of the rational field and divisor proof

The images of the \(2k\) coordinate circles generate the residual lattice. At any cube vertex the \(k\) collapsed circles inject into the quotient by the free action. Their images form a primitive rank-\(k\) sublattice. This proves \(p\le k\). Near a face use any integral basis extending the corresponding primitive subset. The divergent angular matrix along each collapsed rod has one leading rank-one term. The finite surviving angular quadratic form is the one on covectors annihilating those rods. This gives the nonzero boundary leading determinant and the positive extension of \(Q\). Every factor \(x_i\) and \(1-x_i\) occurs at most once in a denominator of \(\det C\), since repeated use of the same rank-one column direction gives zero determinant. Thus the separate degree of \(Q\) really is at most two, regardless of \(A\), \(k\), or the rank of the free torus.

The invariant radial algebra in TB separates the cube by polynomial approximation in the original embedding tuple followed by averaging. The complete band is preserved by isometries. Every finite expression in it and the gradient operation is therefore in a finite-dimensional invariant space inside the algebra, which justifies averaging. Radial geodesics and rationally independent angular velocities on the signed meridians give a polynomial in \(x_i\) by Fourier means and the separate reflections.

The field argument needs full separation. A finite list of radial elements with generically independent differentials exists by the local constant-rank argument using separation. The field extension is finite, since \(k\) such elements are algebraically independent and the rational field has transcendence degree \(k\). A nontrivial conjugate is represented by holomorphic branches near a generic real interior point, using a primitive element of the finite separable extension and staying away from ramification and the finitely many denominators for the conjugate coordinates. To make the analytic substitution explicit, the primitive element may be taken for the normal closure over \(\mathbb C(x)\) of the finite list of algebraic conjugates of the coordinates, as that extension is also finite separable. All identities for the invariant polynomials then hold as germs and on the common connected patch.

An invertible Jacobian of the chosen real polynomials and the equality of their gradient Gram matrices imply the conjugate angular map is a complex local isometry of a nonsingular constant bilinear form. Differentiating once and cyclically permuting the three derivative indices forces all second derivatives to vanish. Independence of distinct complex exponential frequencies then forces its linear part to preserve the real frequency support of each of the chosen polynomials. Those supports together span the real angular space, making the linear part real. Opposite-frequency coefficients have equal norms before and after the transformation. They are multiplied by reciprocal factors in modulus, so each factor has modulus one, forcing a real translation as well. Consequently separation on the real cube excludes any nontrivial conjugate. This proves the entire rational field assertion.

For an irreducible complex factor \(q\) of \(Q\), pass to the Laurent cover \(x_i=(2+y_i+y_i^{-1})/4\). Away from \(x_i=0,1\) the change is locally invertible. A generic point of any irreducible Laurent divisor lying over \(q\) is therefore a simple point of the pullback of \(q\). In particular the multiplicity is still \(r\in\{1,2\}\) in \(Q\). The properness of the exceptional sets follows also from finiteness of the Laurent cover and the absence of endpoint factors.

The noncharacteristic lemma is valid even over the complex field, where a nonzero normal can be null. If the normal were everywhere null on the divisor, gradient differentiation makes its acceleration proportional to its velocity on the smooth locus. Each normal line thus lies in the divisor by continuation. At generic points the partition of the finite Laurent support by equal normal frequency is constant. Each partial sum of grouped terms vanishes on a dense subset, so is divisible by the entire irreducible Laurent polynomial. The maximum and minimum exponents in each variable of a nonzero Laurent product add, since the coefficient ring in the other variables is a domain. Containment of the partial support in the whole support therefore forces the quotient to be scalar. A single frequency class would make the gradient orthogonal to the span of the real frequency differences while also a member of its complexification. The weighted bilinear form is nondegenerate on that space because the differences are real. This rules out a characteristic divisor.

Finally radial coordinates in \(x\) have volume proportional to \(Q^{-1/2}\). Passing to \(\theta\) introduces the factors \(\sin\theta_i\). The indicial coefficient of the Laplacian at a divisor of multiplicity \(r\) is indeed \(j(1+r/2-j)\) times the squared normal from (TB6). Starting at any odd order gives an indefinitely descending sequence of nonzero leading coefficients for \(r=1,2\), contradicting finite spectral support. This reasoning uses the annihilating polynomial only for the initial invariant element. No assumption that the radial algebra is stable under \(L_{\rm rad}\) is needed. Since a quotient of two functions of even valuation has even valuation, the radial field equality excludes \(q\) of valuation one. There is no unresolved higher-multiplicity case in theorem TB under the chosen three-sphere factors.

## 5. Check of the positive spectral assertion

When \(Q\) is constant the invariant volume is exactly normalized pushforward of the round product volume. Indeed \(x_i\) is uniform upstairs and both measures are invariant under the residual rotations. On the dense orbit stratum the two volume formulas agree up to one normalization factor, and neither has singular face mass. Thus the radial action agrees exactly with the round product on invariant functions, plus the constant angular second-order correction. It follows that (TB8) holds as a global eigenfunction identity. Even if the sign of \(A\) is indefinite, ellipticity and positivity of the whole metric, rather than of the correction, give the required heat estimates.

For degree \(l\) and weight \((a,b)\) on a single \(S^3\), before harmonic projection the monomials are the fixed minimum-weight monomial times all monomials of degree \((l-|a|-|b|)/2\) in the two squared moduli, when this degree is a nonnegative integer. The subspace generated by the squared radius times the lower-degree space has codimension one. This verifies multiplicity one. After tensoring and taking \(H\)-invariants, keeping the \(m\) absolute residual weights loses at most \(2^m\) choices. The \(k\) remaining degree labels add to \(k+m=3k-p=d\) coordinates and need no multiplicity allowance. Any fixed complete cutoff includes only finitely many joint labels, so both degree changes and weight changes are bounded after multiplication by any band letter. The real basis estimate follows by applying the complex selection rule with either sign of each weight. [D](../dimensions_20261227/duality_max.md) then gives the claimed dimension \(d+1\), and [C](../dcet2/lead_cost.md) gives the matching lower bound for either stated high-rank minimization.

## 6. Four-dimensional signs, dimensions and the additional curvature assertion

In the maximal \(k=2\) case normalize \(a_i=e_i\) and orient each \(b_i\) so its \(i\)-th component is one. In this normalization
\[
                  B=\begin{pmatrix}1&v\\u&1\end{pmatrix},
                  \qquad 1-uv=\pm1 .
\]
The classification \(uv=0\) versus \(uv=2\) is unaffected by reversing the signs of the coordinate generators accompanied by the appropriate change of basis. When \(uv=0\) the matrix is already triangular up to simultaneous exchange, and the unique correction is the one in TB4. With \(u=0\) it is \(-c_2v^2 e_1e_1^\top\). When \(uv=2\), (GT2) at \(n_0=0\) is impossible in either order. As a coefficient check, let \(e\) denote the off-diagonal entry of the completed-square correction as in TB10. The two opposite edges force \(eu/c_2=ev/c_1=-2\), hence \(e^2/(c_1c_2)=2\). Substituting into TB10 gives \(1+2x(1-x)y(1-y)\), not a constant.

The topology in [Galaz-García and Kerin, formulas (5.6) and (5.7), p. 12](https://www.uni-muenster.de/SFB878/publications/files/phpYknxYf2085.pdf#page=12) agrees with TB. The two pairs of acting weights for (5.7) give residual relations \(a_1+a_2+b_2=0\) and \(b_1-a_2+b_2=0\). The original \(b_2=-e_1-e_2\) is sign reversed, while \(b_1=e_1+2e_2\). Thus this positive-sign sum has \(uv=2\). In the triangular type, an odd twist gives \(\mathbb{CP}^2\#\overline{\mathbb{CP}}^{\,2}\), and an even twist gives \(S^2\times S^2\). The identification in [their Proposition 6.2, p. 13](https://www.uni-muenster.de/SFB878/publications/files/phpYknxYf2085.pdf#page=13) covers every effective smooth two-torus action on the three indicated manifolds, independently of any curvature of the tested metric. The extension to arbitrary invariant metrics also needs the separate hypotheses and proofs in [BX](rf_box.md) and [BO](rf_orbit.md). TB alone gives the exclusion within its ansatz. The admissible minimum is five, since \(3k-p=4\), with infinity in the excluded cases in the stated high-rank regimes. No prescribed finite list with rank at most a proposed dimension has thereby been excluded.

For completeness the horizontal curvature of the successful twist metrics is explicit. With \(x=x_1,\ y=x_2,\ \phi_1,\phi_2\) the residual angles and \(v\) the upper twist, inversion of TB9 gives
\[
   g=\frac{dx^2}{4c_1D_1}+\frac{dy^2}{4c_2D_2}
       +\frac{D_1}{c_1}(d\phi_1-v y\,d\phi_2)^2
       +\frac{D_2}{c_2}d\phi_2^2 .
\]
The \((y,\phi_2)\) sphere has curvature \(4c_2\). Its horizontal lifts of an oriented orthonormal pair have vertical bracket of length \(2c_2|v|\sqrt{D_1/c_1}\), since its area form is \(dy\wedge d\phi_2/(2c_2)\) and the connection curvature is \(-v\,dy\wedge d\phi_2\). The Riemannian submersion horizontal curvature formula therefore gives
\[
                   K_{\rm hor}=4c_2-3c_2^2 v^2 D_1/c_1 .
\]
At \(x=1/2\) this is negative once \(v^2 c_2/c_1>16/3\). The high-rank examples consequently disprove a general nonnegative-sectional-curvature prediction from the finite comparison, including on the nontrivial sphere bundle for odd twists.
