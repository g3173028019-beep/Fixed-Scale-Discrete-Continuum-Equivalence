# A determinant criterion on torus quotients and a sharp classification for Bott towers

## 1. The metric family and the answer

Take \(k\ge1\) round three-spheres of arbitrary radii \(c_i^{-1/2}\), with \(c_i>0\), acted on by the separate rotations of each of the \(2k\) complex coordinates of \((S^3)^k\). Let a connected subtorus \(H\) of dimension \(p\) act freely. Let \(M=(S^3)^k/H\). Its dimension is \(d=3k-p\), and the residual torus has dimension \(m=2k-p\). A vertex of the orbit cube has isotropy dimension \(k\) upstairs, so \(p\le k\).

Choose integral coordinates of period \(2\pi\) on the residual torus. Denote the images of the coordinate circle generators from the \(i\)-th sphere by \(a_i,b_i\in\mathbb Z^m\). Let \(x_i\) denote the squared modulus of the first complex coordinate on its unit sphere model, so the second has squared modulus \(1-x_i\). Put \(D_i=x_i(1-x_i)\). Take the ordinary Riemannian quotient cometric and add any constant symmetric quadratic form in the infinitesimal residual rotations, represented by a real symmetric matrix \(A\). Require the resulting cometric to be positive definite everywhere. Its interior expression in the radial and angular blocks is
\[
  g^{-1}=\operatorname{diag}(4c_iD_i)_{1\le i\le k}\ \oplus\ C(x),\qquad
  C(x)=A+\sum_i c_i\left(\frac{a_i a_i^\top}{x_i}
                    +\frac{b_i b_i^\top}{1-x_i}\right).           \tag{TB1}
\]
Indeed for the unmodified metric the cometric on an invariant function is obtained by the ordinary upstairs chain rule. The angular generators are smooth on the quotient, so signed constant corrections have smooth extension. Define
\[
                         Q(x)=\det C(x)\prod_i D_i .               \tag{TB2}
\]
This is a polynomial of degree at most two separately in each \(x_i\), since each rank-one term occurs at most once in a determinant. Its value is positive in the open cube. It is also strictly positive on the entire closed cube. To see this, at a point with some collapsed circles their rod vectors span a primitive sublattice of the corresponding rank by freeness. Expand the determinant in those independent directions. Its leading coefficient is the squared volume of the rod parallelepiped times the remaining positive angular determinant on the quotient by those rods, times the positive scale factors. The remaining angular form is exactly the cometric on the noncollapsed angular covectors, which is positive by assumption.

Use a nonconstant complete Laplace band such that a finite tuple in its observed gradient algebra \(\mathcal A_F\) embeds \(M\). This holds in particular for any sufficiently large full cutoff. The protocol is that of [F](../dcet2/lead_frame.md) with bounded labels, all observation orders, one unital isometry and complete closed cutoffs. For an arbitrary prescribed infinite subset of a compact positive time interval require a common realization with uniform jumps at fixed positive spacing. The same answer holds for the least dimension admitting some finite list of rational rank above that dimension.

**Theorem TB.** The exact minimum is
\[
          \boxed{\qquad
          n_{\min}=\begin{cases}
                    d+1 & Q\text{ is constant},\\
                    \infty & Q\text{ is nonconstant}.
                   \end{cases}\qquad}                             \tag{TB3}
\]
The positive model works on the full lattice, with commuting positive semidefinite reversible steps. The separate [one-step theorem BS](rf_single.md) sharpens the positive minimum to every single prescribed time, under the weaker rank-at-one-point condition. For a prescribed finite list of rank \(r\), a nonconstant determinant excludes \(n<r\), and the positive model for constant determinant works at \(d+1\) for every fixed list. The initial lower argument in this chapter uses either the infinite-time requirement or \(r>d\).

**Theorem TB4.** In the maximal free case \(p=k\), normalize by choosing \(a_i=e_i\) and changing signs of \(b_i\) to ensure \((b_i)_i=1\). Form \(B=[b_1,\ldots,b_k]\). Then \(Q\) is constant exactly when, after simultaneously reordering the rows and columns of \(B\),
\[
      B\text{ is upper triangular},\qquad
            A=-\sum_i c_i(e_i-b_i)(e_i-b_i)^\top .               \tag{TB4}
\]
For each such triangular presentation this correction is indeed positive definite when added to the original cometric, including on the boundary. The unit triangular matrices are the standard presentations of iterated projective line bundles, also called Bott towers. The algebraic criterion uses no classification of their diffeomorphism types.

For \(k=2,\ p=2\), one triangular family gives the Hirzebruch surfaces, including the nontrivial sphere bundle \(\mathbb{CP}^2\#\overline{\mathbb{CP}}^{\,2}\), with exact minimum five for the indicated connection metrics. The other free-action type, on \(\mathbb{CP}^2\#\mathbb{CP}^2\), fails for every metric of (TB1). This last negative statement is restricted to the metric family. Neither an arbitrary isometric torus action nor an arbitrary smooth metric is assumed to have form (TB1).

## 2. The radial field is the entire rational function field

Suppose a comparison exists in the stated high-rank regime. The reached space is full because all multiplications from \(\mathcal A_F\) preserve it and a finite tuple in that algebra embeds, so polynomial density applies. By [C](../dcet2/lead_cost.md) and [DR](../dcet2/duality_record.md), each element of \(\mathcal A_F\) has finite Laplace spectral support and restricts to a finite trigonometric sum on every geodesic. Complexify from now on. The complete band is invariant under the residual torus, and any expression in its gradient algebra has orbit contained in a finite-dimensional invariant subspace of the algebra by bilinearity and equivariance. In particular torus averages stay in the algebra. The invariant subalgebra \(\mathcal B\) separates the entire orbit cube, by uniform approximation followed by averaging. It is closed under gradient products of radial functions.

Use radial angles \(\theta_i\) with \(x_i=(1+\cos\theta_i)/2\). Fixing the angular phases of the complex coordinates gives a map from the flat radial parameter space by the two real coordinates \(\cos(\theta_i/2),\sin(\theta_i/2)\) on each sphere. Straight lines in these parameters map to geodesics. This follows in the interior from the block diagonal metric with constant radial matrix in \(\theta\)-coordinates. It holds on continuation through the collapsed locus by smoothness and approximation by radial lines with only isolated crossings. The restriction of an element of \(\mathcal B\) to these parameters is smooth, separately even and \(2\pi\)-periodic. Its restriction to any single dense straight line is a finite trigonometric sum. For a line of rationally independent velocity, Fourier means recover every torus coefficient from this restriction, since the frequencies of different torus characters are distinct and smooth functions have absolutely convergent Fourier series. It follows that the restriction has finite torus Fourier support, hence is a polynomial in the \(x_i\). Thus \(\mathcal B\subset\mathbb C[x_1,\ldots,x_k]\).

**Radial field lemma.** One has \(\operatorname{Frac}\mathcal B=\mathbb C(x_1,\ldots,x_k)\).

Choose \(k\) real elements of \(\mathcal B\) with independent differentials somewhere in the open cube. Indeed if the maximum rank of all finite lists were smaller, take a maximal-rank list at a regular point and work in constant-rank coordinates on a small open box there. Every other element is constant on its local connected fibers by maximality, contradicting separation. Hence the extension of the asserted fields is finite and separable. If nontrivial it gives a nonidentity field embedding over \(\operatorname{Frac}\mathcal B\) into an algebraic closure, represented by a local holomorphic conjugate \(x\mapsto\widetilde x\) near a generic real interior point. For example take a primitive element, avoid the denominators and discriminant, and apply local inversion to its polynomial. Both tuples can be assumed away from \(x_i=0,1\), and both chosen Jacobians are invertible. Since every polynomial \(f\in\mathcal B\) satisfies \(f(\widetilde x)=f(x)\) as a germ, this holds on the common connected patch by the holomorphic identity theorem.

Take complex angular lifts \(\theta,\widetilde\theta\) on this patch. Equalities for the \(k\) independent functions and their gradient products imply that \(\theta\mapsto\widetilde\theta\) is a local isometry for the constant bilinear metric \(\operatorname{diag}(1/(4c_i))\). Thus \(\widetilde\theta=U\theta+w\) for a complex invertible matrix \(U\) and a complex vector \(w\). This follows also by differentiating the constant Gram identities and using symmetry of second derivatives to set all Hessians to zero. In the identity \(f(U\theta+w)=f(\theta)\) for each real radial trigonometric polynomial, distinct exponentials of complex linear forms are linearly independent by restriction to a generic line. Therefore \(U^\top\) sends every frequency appearing in that polynomial to another real integer frequency of the same support. The union of these supports spans \(\mathbb R^k\) by the Jacobian condition, so \(U\) is real. Comparing the absolute values of the coefficients at opposite frequencies gives \(|\exp(i l\cdot w)|=1\) for each such \(l\), since the real coefficients in opposite modes are conjugates. Hence \(w\) is real as well. On real angles the cube separation now gives \(\widetilde x=x\), contradicting the nonidentity conjugate. This proves the lemma.


## 3. Complex divisors force a constant determinant

In the angular parameters from Section 2 the radial measure is proportional to
\[
                    \prod_i \sin\theta_i\, Q(x)^{-1/2}\,d\theta
\]
on the open radial box. Thus the radial Laplacian is
\[
          L_{\rm rad}=-\sum_i4 c_i
              \left(\partial_i^2+
                   \big(\cot\theta_i-\tfrac12\partial_i\log Q\big)
                               \partial_i\right).                 \tag{TB5}
\]
All its coefficients are rational in the phases \(y_i=e^{i\theta_i}\). Each \(f\in\mathcal B\) is annihilated by a nonzero polynomial in \(L_{\rm rad}\). The identity holds as a rational identity by continuation from the real open cube.

Suppose \(Q\) is nonconstant. Choose an irreducible nonconstant factor \(q(x)\), of multiplicity \(r\) equal to one or two by the separate degree bound. No such factor is an endpoint \(x_i\) or \(1-x_i\) because \(Q\) is positive on the closed cube. Under \(x_i=(2+y_i+y_i^{-1})/4\), choose any irreducible Laurent factor \(P(y)\) lying over \(q\). The substitution is a finite surjective map of complex varieties, unramified away from the endpoints. The factor \(P\) therefore occurs to order one over \(q\), and to order \(r\) in \(Q\). Equivalently a generic smooth point of the chosen divisor is away from all other divisors and endpoints, and \(x\) is an invertible holomorphic coordinate map there.

**Noncharacteristic lemma.** At a generic point of this complex divisor
\[
                 \sum_i 4 c_i(\partial_{\theta_i}P)^2\ne0 .       \tag{TB6}
\]
Here \(P\) is read as a finite trigonometric sum with complex coefficients and real lattice frequencies. The assertion holds for any nonconstant irreducible Laurent polynomial defining a nonempty hypersurface in the complex torus.

Suppose instead that the left side vanishes identically on the divisor. Lift to logarithmic coordinates \(\theta\). At a smooth point the normal \(N=(4c_i\partial_i P)_i\) is a nonzero complex vector and is tangent. Along its integral curve on the smooth divisor the vector derivative \((dN)N\) is proportional to \(N\). Indeed it is the metric gradient of \(\tfrac12\sum_i4c_i(\partial_iP)^2\), whose differential annihilates the tangent space. Thus the local integral curve is part of the affine line in the fixed direction \(N\), and the entire line annihilates \(P\) by analytic continuation.

Write \(P=\sum_{l\in S} a_l e^{il\cdot\theta}\). At a Zariski generic point, the partition of \(S\) by equality of \(l\cdot N\) is given by identities on the irreducible divisor, since there are only finitely many comparisons. Independence of exponentials on the line implies that the partial sum for each class vanishes at that point and hence on the divisor. Every nonempty partial sum is therefore divisible by \(P\) in the Laurent ring, by irreducibility and the Nullstellensatz. Its support is contained in \(S\), so the partial sum is a constant multiple of \(P\). Indeed the maximal and minimal degrees in each variable add in a nonzero product, forcing the remaining factor to be a constant. There is just one class. Thus \(N\) is bilinearly orthogonal to every real difference of support vectors in the pairing \(l\cdot N\). But \(\nabla_\theta P\) lies in the complex span of those differences, since \(P=0\). The real form \(\operatorname{diag}(4c_i)\) is positive definite on their real span, hence its complex bilinear extension there is nondegenerate. The two conclusions imply \(\nabla_\theta P=0\), a contradiction. This proves (TB6).

Now let \(j\) be the order of any nonzero \(f\in\mathcal B\) at the divisor \(P=0\). More generally, for a meromorphic function \(w=P^j w_0\) with \(w_0\) generically regular nonzero on the divisor, (TB5) gives
\[
            L_{\rm rad}w =
               j(1+r/2-j)\left(\sum_i4c_i(\partial_i P)^2\right)
                   P^{j-2}w_0+O(P^{j-1}).                         \tag{TB7}
\]
For \(r=1\) or \(2\) this leading coefficient is nonzero for **every odd integer** \(j\), positive or negative. Thus an odd order for \(f\) would force its successive iterates under \(L_{\rm rad}\) to have the distinct orders \(j-2a\), \(a=0,1,\ldots\). They could satisfy no polynomial annihilator. Every nonzero element of \(\mathcal B\) has even order, and the same must hold for its fraction field. The radial field lemma contradicts this since \(q(x)\) has order one. This proves the negative half of TB.

## 4. Positive construction

If \(Q\) is constant, the probability volume is the pushforward of uniform product volume upstairs. In the \(x_i\) variables its radial density is constant. On invariant functions the Laplacian is therefore the sum of the round Laplacians upstairs plus the constant angular correction \(-\sum A_{ab}\partial_{\theta'_a}\partial_{\theta'_b}\), where \(\theta'\) denotes residual angles. This follows from equality of the energy forms in probability volume or the coordinate divergence formula. The identity holds globally since it holds on the dense principal stratum on smooth functions.

Choose complex product spherical harmonics of degrees \(l_i\) and integer angular weights \((u_i,v_i)\) upstairs. For a single three-sphere, every weight has multiplicity zero or one in degree \(l\). Indeed the monomials of bidegree difference \((u,v)\) in the two coordinates and their conjugates first appear in total degree \(|u|+|v|\). At degree \(l=|u|+|v|+2r\) the extra radial monomials have dimension \(r+1\). Subtracting the dimension \(r\) of the lower-degree space multiplied by the squared radius gives one homogeneous harmonic by the standard harmonic decomposition. The other degrees do not occur. The invariant products have precisely the weights coming from integer residual characters \(w\in\mathbb Z^m\), via \(u_i=a_i^\top w,\ v_i=b_i^\top w\). They give a complete orthonormal eigenbasis after normalization, with energies
\[
                   \sum_i c_i l_i(l_i+2)+w^\top A w.              \tag{TB8}
\]

Multiplication by any fixed band element changes each \(l_i\) by a uniformly bounded amount. The upper degree bound is polynomial degree addition, and the reverse bound follows by taking the adjoint with the conjugate multiplier. Residual characters change by a member of a fixed finite list. Passing to real and imaginary parts and using the label
\[
                         (l_1,\ldots,l_k,|w_1|,\ldots,|w_m|)
\]
preserves bounded displacement of the nonzero entries by the reverse triangle inequality. Label fibers have uniformly bounded size by the weight multiplicity statement and the finite number of sign choices. The label dimension is \(k+m=d\). Apply [D](../dimensions_20261227/duality_max.md) to obtain the upper model in \(d+1\) dimensions at the prescribed positive separation. The gradient embedding gives \(d\) independent coordinates in \(\mathcal A_F\), so [C](../dcet2/lead_cost.md) gives the matching lower bound in the stated regimes. This proves TB.


## 5. Constant determinant in the maximal free case

Suppose \(p=k\), so \(m=k\). At each vertex the \(k\) collapsed circle generators project to a basis of the residual torus lattice. Indeed the upstairs subtorus they generate meets \(H\) trivially, so its projection is an isomorphism. Thus normalize \(a_i=e_i\) and \((b_i)_i=1\) as in TB4. Every principal minor of \(B\) is \(\pm1\), since it is a determinant of one of the vertex bases. Define
\[
    r_i=(1-x_i)e_i+x_i b_i,\qquad
               E=A+\sum_i c_i(e_i-b_i)(e_i-b_i)^\top .
\]
Completing the squares in (TB1) gives
\[
           C(x)=E+\sum_i c_i r_i r_i^\top/D_i .                  \tag{TB9}
\]
At a face with some \(x_i\) equal to zero or one, evaluating \(Q\) amounts to collapsing those fixed rods, multiplying by their corresponding \(c_i\)'s, and using (TB9) on the quotient by their span. More precisely, extend the fixed rods to an integral basis and take the remaining block in the coordinates of that basis. An expansion in the diverging rank-one terms in the fixed directions proves this rule. The projected constant part is the same projection of \(E\). One may then re-normalize the remaining rods in (TB1), including independent sign changes, before completing their squares again.

First set all but one \(x_i\) equal to zero. Constancy implies \(E_{ii}=0\) by (TB9). The two-variable case now contains the key obstruction. Use coordinates \(x,y\), positive scales \(c_1,c_2\), \(b_1=(1,u)^\top,\ b_2=(v,1)^\top\), and \(E_{12}=E_{21}=e\). The other diagonal entries of \(E\) in this problem are zero. Since \(1-uv=\pm1\), one has \(uv=0\) or \(uv=2\). Then
\[
 \frac{Q}{c_1c_2}
 = (1-uvxy)^2 -2e\left(\frac{u x y(1-y)}{c_2}
                           +\frac{v y x(1-x)}{c_1}\right)
               -\frac{e^2 x(1-x)y(1-y)}{c_1 c_2}.               \tag{TB10}
\]
If \(uv=0\), evaluating at \(x=1\) and \(y=1\) forces \(e=0\) when at least one of \(u,v\) is nonzero. When both vanish, the last term gives the same conclusion. If \(uv=2\), evaluating on these two sides gives \(eu/c_2=ev/c_1=-2\). Consequently \(e^2/(c_1c_2)=2\), and substitution gives \(Q/(c_1c_2)=1+2x(1-x)y(1-y)\), impossible for a constant polynomial.

In general, draw a directed edge \(i\to j\) for each nonzero off-diagonal entry \(B_{ji}\). A directed cycle of shortest length \(l\) has no additional edges between its vertices, since each additional edge would close a shorter cycle. Set \(x_i=0\) outside the cycle. The remaining rods, numbered in cycle order, are
\[
                   e_i,\qquad b_i=e_i+u_i e_{i+1},
                           \qquad u_i\ne0
\]
with indices modulo \(l\). If \(l=2\) we already have the contradiction of (TB10). If \(l>2\), set \(x_3=\cdots=x_l=1\). In the quotient by their collapsed rods, \(e_1,e_2\) form a basis and \(e_3=(-1)^{l-2}u_3\cdots u_l e_1\). The two remaining pairs have both off-diagonal entries nonzero. Every vertex pair is still a lattice basis. Thus their off-diagonal product equals two, again contradicting (TB10). The graph has no directed cycles, so reordering gives upper triangular \(B\). On every two-coordinate face with other coordinates zero the first case of (TB10) forces the corresponding off-diagonal \(E\) entry to vanish. Hence \(E=0\).

Conversely upper triangular \(B\) and \(E=0\) in (TB9) give \(Q=\prod_i c_i\), since the columns \(r_i\) form a triangular matrix with unit diagonal. They give a positive angular cometric throughout the interior. At each face, the fixed rods together with the remaining \(r_i\)'s still form a basis. Thus the angular block is positive on the surviving angular covectors there. In the full tangent space at a face the collapsed complex directions have nontrivial isotropy weights and the complement is fixed by the collapsed torus. The smooth correction in rotational vector fields belongs to the tangent space of the orbit and vanishes on covectors annihilating that space. The original positive radial and normal directions keep their positive coefficients, with no mixed terms by continuity or isotropy. Equivalently the given smooth cometric is the limit of positive definite cometrics on the interior and its determinant relative to the original smooth quotient cometric extends as \(Q/Q_{\rm original}>0\), so it stays positive definite. This proves TB4.

## 6. Four-dimensional examples and obstruction

For the standard classification of free diagonal two-torus actions on \(S^3\times S^3\) we use [Galaz-García and Kerin, equations (5.6) and (5.7), p. 12](https://www.uni-muenster.de/SFB878/publications/files/phpYknxYf2085.pdf#page=12). In the triangular case after reparametrization the two-torus acts on pairs of complex coordinates by common multiplication on the first sphere and by two phases differing by the \(k_0\)-th power of that first common phase on the second. The other common phase acts freely on the second sphere. Equivalently first quotient the second sphere by its Hopf circle and retain a twisted \(S^2\) over the Hopf base from the first. The smooth orbit space is \(S^2\times S^2\) for even \(k_0\) and \(\mathbb{CP}^2\#\overline{\mathbb{CP}}^{\,2}\) for odd \(k_0\). Either sign convention for the twists leads to the same statements.

Write \(B=\left(\begin{smallmatrix}1& k_0\\0&1\end{smallmatrix}\right)\) after ordering and sign choices. TB4 prescribes the unique correction \(A=-c_2 k_0^2 e_1e_1^\top\). This is exactly the connection metric correction. On the residual invariant space the vertical momentum of the second Hopf circle is \(k_0\) times the first angular momentum up to sign, so subtracting its square in the scale \(c_2\) leaves horizontal energy on that factor. For \(k_0\ne0\) the ordinary product quotient with \(A=0\) fails TB3 at every embedding cutoff. At the same scales, the connection metric has exact minimum five. The two metrics live on the same smooth manifold. This also gives examples with negative sectional curvature in some planes at sufficiently large twisting relative to the radii, although no curvature assertion is needed for the classification.

For the other type (5.7), the four coordinate weights on the acting torus can be taken as \((1,0),(0,1),(1,-1),(1,1)\) in the two pairs. The residual vectors satisfy \(a_1+a_2+b_2=0,\ b_1-a_2+b_2=0\). Normalizing \(a_i=e_i\) and reversing the sign of \(b_2\) gives \(b_1=(1,2)^\top,\ b_2=(1,1)^\top\). Thus \(uv=2\) in (TB10). No choice of \(A,c_1,c_2\) in the admissible family realizes finite dimension for this type, whose smooth orbit space is \(\mathbb{CP}^2\#\mathbb{CP}^2\).

The simply connected topological possibilities under [RT](rf_topology.md) in dimension four are homeomorphisms to \(S^4,\mathbb{CP}^2,S^2\times S^2,\mathbb{CP}^2\#\pm\mathbb{CP}^2\), by the usual rationally elliptic four-manifold classification recalled in [Ziller, p. 13](https://www2.math.upenn.edu/~wziller/papers/survey_noneg_curvature.pdf#page=13). The first three have model geometries by [D](../dimensions_20261227/duality_max.md). TB4 supplies the fourth, with the negative sign. The positive-sign connected sum remains open outside (TB1). Homeomorphism type alone is not used as an upper criterion.
