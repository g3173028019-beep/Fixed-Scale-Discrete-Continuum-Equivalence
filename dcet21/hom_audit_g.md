# HG. Polar rigidity with arbitrary quaternionic angular matrices

**Verdict.** [G1–G4](geo_warps.md) hold under the stated hypotheses, including their use of high-rank time lists and full-band completeness. Sections 1–2 below check the radial polynomial argument, spectral comparison and surface hypotheses. Sections 3–6 give a new extension. In particular, on \(S^4\) with general left-invariant principal three-spheres, no assumption that the inertia matrices have fixed principal axes is required. The proof uses second variations of finite-frequency geodesics and the action of the Laplacian on a finite angular type.

## 1. Review of radial and angular recovery

The full gradient-algebra embedding implies full reach by [C](../dcet2/lead_cost.md). Compact angular averaging preserves the algebra since each expression is built from a finite-dimensional invariant space by finitely many equivariant multilinear operations. Completeness of the observed band is used here. The resulting invariant algebra separates the radial points by uniform approximation of invariant continuous functions. Every invariant is even at the two endpoints, including at the exceptional projective equator. Its finite-frequency expansion gives a polynomial in \(z=\cos(\pi s/L)\).

The field proof in G3 does not assume that \(z\) itself belongs to the algebra. If a second conjugate exists, choose it over a regular open patch of \(h(X)=h(z)\) for one fixed nonconstant invariant \(h\). Away from the finitely many critical values the second root gives a holomorphic branch, and every other polynomial invariant takes the same value on it by the field embedding. Restrict to a smaller patch avoiding branch points of cosine and zeros of the relevant derivatives. Differentiating \(h(\cos \widetilde u)=h(\cos u)\) and using the corresponding identity for \(\Gamma(h,h)\) gives \((d\widetilde u/du)^2=1\). After integration and the evenness of cosine, one obtains a common translation period for all invariants. One nonconstant cosine polynomial forces that period to be real by independence of exponentials, and separation forces it into \(2\pi\mathbb Z\). This contradicts the choice of a distinct conjugate.

In G4 the exponential ring can be evaluated on any open time interval because distinct real frequencies give independent exponentials there. A finite set of frequencies generates a finitely generated torsion-free abelian group. Its group algebra is a Laurent polynomial ring and thus normal. The polynomial relation furnished by \(h(z)\) is monic after division by its constant leading coefficient. This proves membership of \(z\) in the ring. For the radial energy equation, a finite complex pole \(c\) in the reduced rational right side would require \(z-c\) to be a Laurent unit, impossible for a nonconstant real sum. The largest positive frequency in a power of \(z\) is contributed by the product of the top terms only, proving the degree bound in Section 3 of G.

The fixed-field calculation for recovering the inverse angular matrices is valid under the specified smooth collapses. Both reflections on the continued meridian preserve the summands. At a reflected angular label, the chosen angular Lie fields represent the reflected tangent frame because the normal reversal acts centrally on the angular coordinates. For projective space the reversal at the hyperplane is a half-turn in its normal two-plane, represented by negating the principal label. Thus the recovered inverse coefficients are rational in \(z\). The inverse squares of the standard coefficients have the same simple principal parts there, including the case of a noncollapsed exceptional equator. Smoothness and the degree bound leave only constants.

## 2. Spectral elimination and surface cases

With \(Q=w_0^2/w^2\), put \(\varphi=-\frac14\log Q\). Then \(w/w_0=e^{2\varphi}\). The weighted operator is \(L'=L_0-2\langle\nabla_0\varphi,\nabla_0\cdot\rangle\), and conjugation by \(e^\varphi\) gives the potential \(V=|\nabla_0\varphi|^2-L_0\varphi\). Its positive null vector is \(e^\varphi\). The argument producing a rational meridian eigenvector at each \(L'\)-level needs angular projection **before** the polynomial in \(L\). This order in G works since each algebra element has finite \(L\)-spectrum, angular projection acts within that spectrum, and on the projected type \(L\) reduces to a rational meridian equation. Density ensures a nonzero such representative for each joint eigenspace needed.

At infinity in \(y=e^{i\beta s/2}\), a leading term \(y^{2l}\) has logarithmic derivative \(i\beta l\). The drift contributes \(\beta^2 l(\eta-2\alpha)\) because the top exponential degree of \(Q(\cos(\beta s))\) in units of \(\beta\) is \(4\alpha\). This verifies (G4), including the positive sign of \(C=\beta^2\alpha(\eta-\alpha)\). The scale for the join is a sphere of radius \(2/\beta\), giving \(j\) half-integral. The projective spaces retain even harmonic degree, giving integral \(j\). For matched ordered eigenvalues the product
\[
            (l-\alpha-j)(l-\alpha+j+\eta)
\]
stays bounded by min–max and (G4). Its two factors differ by \(2j+\eta\), so the smaller absolute value is \(O(1/j)\). They belong to a fixed quarter-integer lattice and one must be exactly zero for all sufficiently large \(j\). Multiplicities are accounted for by ordered matching, and no hypothesis that the potential preserves a large eigenspace of \(L_0\) enters.

The Duhamel argument passes. For \(Z(t)=\operatorname{Tr} e^{-tL_0}\) the diagonal of the homogeneous kernel is \(Z(t)\) in probability volume. At two insertions the product heat measure has uniform marginals. Writing \(u\le t/2\) after possibly exchanging the factors, its expected squared difference of potential values is bounded by
\[
        \frac{Z(t/2)}{Z(t)}
              \,2\langle V,(I-e^{-uL_0})V\rangle .
\]
This tends uniformly to zero by Weyl counting and strong continuity, including at either endpoint. The orders from three onward contribute \(O(t^3)\) after normalization by the positive-kernel bound in G. The finitely many discrepancies between the two ordered spectra contribute only \(O(t/Z(t))\), since each difference of exponentials is \(O(t)\). This is \(o(t^2)\) for \(d>2\), giving zero variance. For dimension two that estimate is insufficient, but in the rotational sphere case meridian period \(2L\) enforces integral \(l\), which contradicts \(\alpha=1/2,\eta=1\) for nonzero distortion. In the rotational real projective plane case half-integral \(l\) already contradicts \(\alpha=1/4,\eta=1/2\). Finally a positive constant \(Q\) forces every nonzero polynomial factor constant by degree additivity.

The descent to the fully reached base in [IA](../dcet2/lead_aspherical.md) uses preservation of the whole finite band by isometries. The descending flow remains nontrivial since the cover has finite fibers. The normal form for sphere or projective plane follows from the circle action and the double cover as in G. On flat surfaces with an immersive gradient tuple, lifted Fourier frequencies have rank two because every gradient product remains constant along any common missing direction. The [single-step lower theorem for flat quotients](../dimensions_20261227/duality_max_quotients.md) therefore gives three. The infinite-set upper bounds use the compact-interval versions of [D](../dimensions_20261227/duality_max.md). G1 alone leaves the sphere and projective plane with discrete isometry group open by this method. See the later [general surface argument](geo_surfaces.md) for a separate approach. The scope of G2 assumes the standard polar identifications and excludes arbitrary unprescribed angular twisting.


## 3. Arbitrary quaternionic polar metrics

Let \(m\ge1\). Use a principal orbit \(S^{4m-1}\subset\mathbb H^m\) with its left \(Sp(m)\)-action. The round vertical frame \(Y_1,Y_2,Y_3\) consists of the fields \(y\mapsto y i,y j,y k\), and the horizontal space is its round orthogonal complement. Use the polar arclength \(s\in(0,L)\). The symbol \(L\) in the rest of this note denotes radial length only. Write \(\mathscr L\) for the nonnegative Laplacian.

Consider either of these standard orbit descriptions.

* The suspension \(S^{4m}\) with a point at each end.
* Quaternionic projective space \(\mathbb{HP}^m\), with a point at zero and the projective hyperplane at \(L\), obtained by collapsing the right \(Sp(1)\) fibers there. For \(m=1\) this is a two-point description.

Take any smoothly extending metric of the form
\[
           ds^2+A(s)^2 g_{\rm hor}+
                    \sum_{i,j=1}^3 H_{ij}(s)\theta_i\theta_j,      \tag{HG1}
\]
where the \(\theta_i\) are the round duals of the vertical frame, \(H(s)\) is real symmetric positive definite on the open interval, and the horizontal term is omitted for \(m=1\). No common vertical eigenbasis is assumed. For \(m=1\) this permits all left-invariant orbit metrics on \(S^3\) in this radial gauge. The smooth extension hypothesis uses the same standard endpoint identifications as G2. Put \(\beta=\pi/L\).

**Theorem HG.** Under the all-order hypotheses of G2, with an embedding tuple in the gradient algebra, the minimum for (HG1) is \(4m+1\) exactly for the standard round suspension or standard quaternionic projective metric of the indicated radial length. It is infinite for all other metrics of (HG1). For a given finite list the latter exclusion requires rank larger than the proposed placement dimension. In particular the \(S^4\) conclusion allows all six entries of the symmetric \(3\times3\) orbit matrix to depend on radius.

Write \(D_h=A^{-2}\) when present and \(D_v=H^{-1}\). The standard inverse coefficients are
\[
 \begin{split}
 D_{0,v}&=\frac{\beta^2}{\sin^2(\beta s)}I_3,\\
 D_{0,h}&=
 \begin{cases}
 \beta^2/\sin^2(\beta s) &\text{on the suspension},\\
 (\beta/2)^2/\sin^2(\beta s/2)&\text{on quaternionic projective space}.
 \end{cases}
 \end{split}                                                       \tag{HG2}
\]
The projective formula follows from the round unit sphere in \(\mathbb H^{m+1}\), quotient by right quaternionic phases. For \((\cos u,\sin u\,y)\) the three vertical angular velocities \(Y_i\) have squared lengths \(\sin^2u\) with projection squared lengths \(\sin^4u\) onto the common phase. The horizontal squared factor is \(\sin^2u\). Put \(u=\beta s/2\) and scale the metric by \(4/\beta^2\).

## 4. Removing all finite poles by varying the velocity

Assume finite placement in the designated time class. Sections 2–3 of G through the meridian reconstruction apply with \(z=\cos(\beta s)\). Both reflections of a principal label are \(y\mapsto-y\), given by the center of \(Sp(m)\). At the projective hyperplane reversal is rotation by the real quaternionic phase \(-1\). Every continued meridian has period dividing \(2L\). Thus the inverse matrices \(D_v,D_h\) are rational functions of \(z\) on the open interval. At a chosen label use a full tangent basis from infinitesimal left actions. Although the vertical fields are generally not Killing fields of the new orbit metric, one can realize their **values at that label** by the left action and these chosen left fields have the correct values at the reflected label as well. The matrix recovery via the embedding then gives all entries, including the off-diagonal ones. Lemmas G3–G4 apply without change. In particular \(z\) is a finite exponential sum on every geodesic. It is smooth globally, since at an endpoint it is an analytic function of the square of the distance to the collapsed orbit in its normal disk.

We need an observation about these finite sums. At any fixed origin the number of terms is bounded uniformly over all velocities. Indeed initial derivatives of order \(j\) for \(z(\exp_x(tu))\) are homogeneous polynomials of degree \(j\) in \(u\). A sum with exactly \(q\) distinct nonzero-amplitude terms has invertible leading size-\(q\) Hankel matrix of derivatives by Vandermonde factorization. Larger matrices are singular. The sets where all leading determinants above size \(N\) vanish are closed, and their union over \(N\) fills the tangent space. Baire's theorem and the polynomial identity principle imply the asserted bound. This uses the fixed-origin observation of [RF](../dcet2/review_frequency.md).

A second derivative in initial velocity of these geodesic functions, taken at a fixed velocity, therefore extends to an entire function of the time parameter. To verify this directly, take the centered second difference quotients. Each is annihilated by a nonzero constant-coefficient ordinary differential operator of degree at most three times the uniform term bound. Pad the list of coefficients by zeros and normalize its largest modulus to one. A subsequence of coefficient lists converges to a nonzero list. The difference quotients converge with every time derivative on compact real time intervals by smooth dependence. Hence the limit solves a nontrivial constant-coefficient equation, whose solutions extend to entire functions. This assertion does not require continuous labels of individual frequencies.

Fix a principal point with radial coordinate \(s_0\). In cotangent coordinates take initial radial momentum one and initial angular covector \(\epsilon v\), with \(v\) fixed. Write \(D(s,y)\) for the angular inverse metric as a quadratic form in the angular cotangent variables. Along the segment near \(t=0\), Hamilton's equations read
\[
       \dot s=p_s,\qquad
       \dot p_s=-\tfrac12\partial_s D[p,p],\qquad
       \dot y=D p,\qquad
       \dot p=-\tfrac12\partial_y D[p,p].
\]
Here \(p\) is the angular covector and the last two formulas use local coordinates on the orbit. In particular \(p=\epsilon v+O(\epsilon^2)\), \(s=s_0+t+O(\epsilon^2)\), \(y=y_0+O(\epsilon)\). For \(z_\epsilon(t)=\cos(\beta s_\epsilon(t))\), with conserved energy \(E_\epsilon\), the radial identity is
\[
  \ddot z_\epsilon+2\beta^2 E_\epsilon z_\epsilon
     =-\frac{\beta^2}{2}\partial_z\!\left[(1-z^2)D(z,y)\right][p,p]. \tag{HG3}
\]
Indeed \(2E_\epsilon=\dot s^2+D[p,p]\) and \((\partial_s z)^2=\beta^2(1-z^2)\). No conservation of the individual vertical momenta is required.

The second \(\epsilon\)-derivative of the left side at zero is entire by the preceding observation and the quadratic formula for \(E_\epsilon\). The right side gives
\[
       -\beta^2\partial_z[(1-z^2)D(z,y_0)][v,v]
                          \big|_{z=\cos(\beta(s_0+t))}.
\]
Polarization recovers each entry. The composition of a rational function with this entire cosine cannot have an entire extension from a real interval if the rational function has a finite pole. Complex cosine attains every finite value, and a pole remains a pole under composition, even at critical values. Hence \(\partial_z[(1-z^2)D_a]\) has no finite poles for every matrix entry and each horizontal term. A derivative cannot remove a pole of a rational function, so \((1-z^2)D_a\) is polynomial.

At a collapsing end the inverse vertical matrix times squared endpoint distance tends to \(I_3\). The horizontal counterpart at a point tends to one, and a noncollapsing horizontal direction retains a positive smooth metric. These are the usual normal-disk leading terms, with unit round angular normalization. Since \(1-z^2\) has simple zeros in \(z\) at \(\pm1\), the rational differences have removable singularities at both ends. We have thus proved
\[
                   D_v=D_{0,v}+C_v(z),\qquad
                   D_h=D_{0,h}+C_h(z),                            \tag{HG4}
\]
where \(C_v\) is a symmetric matrix of real polynomials and \(C_h\) a real polynomial when present. The next step removes every positive degree, even for matrices with rotating eigendirections.


## 5. Eliminating matrix polynomials by two angular types

The horizontal polynomial in (HG4), if present, is already constant. Let \(\mathcal Q\) be the total round squared momentum on the principal orbit and \(J_i=p(Y_i)\) the three vertical momenta. The Hamiltonian uses \(D_h(\mathcal Q-\sum J_i^2)\) and the quadratic form \(D_v[J,J]\). Each \(J_i\) Poisson commutes with \(\mathcal Q\) by round rotational symmetry. Their mutual brackets are linear combinations of the \(J_i\), by the quaternionic multiplication rules. Thus the condition \(J=0\) persists on a principal segment, and \(\mathcal Q\) is constant. Take such a segment with nonzero horizontal and radial components. Then
\[
         \dot z^2=\beta^2(1-z^2)(2E-D_h(z)\mathcal Q).
\]
The largest-frequency test of Section 1 gives degree at most two on the right. Thus \(C_h\) is constant.

For the remaining matrix, let \(\mathscr B\) be the positive round angular Laplacian, put \(\mathscr B_v=-\sum Y_i^2\), and write
\[
     \mathscr B(C)=-\sum_{ij} C_{ij}Y_iY_j,\qquad
     \mathscr B_h=\mathscr B-\mathscr B_v .
\]
The angular density is a scalar \(w(s)\) times round probability. Each \(Y_i\) is divergence free for this density on its orbit. The Laplace expression on the principal part is
\[
 \mathscr L=-\partial_s^2-(\log w)'\partial_s+
        D_h\mathscr B_h+\beta^2\csc^2(\beta s)\mathscr B_v+
                                  \mathscr B(C_v(z)).              \tag{HG5}
\]
Omit the horizontal term for \(m=1\). With \(a_0=\sin^2(\beta s)/\beta^2\), the ratio to standard volume is
\[
         \frac{w}{w_0}=Q^{-1/2},\qquad
       Q=\det(I_3+a_0 C_v(z))\,
                       (1+C_h/D_{0,h})^{4m-4}.                    \tag{HG6}
\]
In particular the logarithmic derivative of the radial density is rational in \(y=e^{i\beta s}\), bounded at infinity. The nonpolynomial angular coefficients in (HG5) tend to zero there.

Use complex functions temporarily. For the left \(Sp(m)\) choose the irreducible type \(V_k=\operatorname{Sym}^k(\mathbb C^{2m})\), for \(k=1,3\). Its angular isotypic component on \(S^{4m-1}\) has right \(Sp(1)\)-multiplicity space the \(k\)-th symmetric power of its two-dimensional standard module. Here are direct checks. The symmetric power contains the highest weight \(k e_1\) and the Weyl dimension product for that weight is \(\binom{2m+k-1}{k}\), the whole symmetric power. Its \(Sp(m-1)\)-fixed space is exactly the symmetric power of the first two-dimensional complex plane. Indeed the complementary standard module has no fixed vectors in any positive symmetric power. A complex homogeneous polynomial of positive degree constant on the unit sphere by transitivity must be zero, by evaluating at phase multiples. For \(m=1\) the entire plane is already the first plane. The right action on the fixed space is the first diagonal \(Sp(1)\). The claim follows by the matrix coefficient decomposition; taking a dual does not change these \(Sp(1)\) types. In particular \(\mathscr B(C)\) on this component acts on the indicated \(Sp(1)\) factor, while \(\mathscr B_v\) and the round \(\mathscr B\) are scalars by Schur's lemma for the product action.

For any nonzero real symmetric matrix \(C\), at least one of these two components has **invertible** \(\mathscr B(C)\). Conjugate by a unit quaternion to diagonalize \(C\), using that its adjoint rotations fill \(SO(3)\). Write the eigenvalues as \(c_1,c_2,c_3\). On \(k=1\), each \(-Y_i^2=I\), so nonzero trace suffices. For trace zero use the \(k=3\) module. In a weight basis with third angular weights \(3,1,-1,-3\), its two invariant two-by-two blocks, up to unitary basis signs and ordering, have diagonal entries \(6c_3,-6c_3\) and off-diagonal modulus \(\sqrt{12}|c_1-c_2|\). To verify this, use Hermitian generators \(J_i=\pm iY_i/2\) with the sign convention giving \([J_1,J_2]=iJ_3\). The \(J_3\)-weights are \(3/2,1/2,-1/2,-3/2\), with raising coefficients \(\sqrt3,2,\sqrt3\) in increasing order. Then
\[
   4\sum c_i J_i^2
      = 6c_3 J_3^2-\tfrac{15}{2}c_3 I
          +(c_1-c_2)(J_+^2+J_-^2).
\]
This gives precisely those blocks. Each determinant is \(-36c_3^2-12(c_1-c_2)^2\), strictly negative for any nonzero traceless \(C\).

Suppose \(C_v\) has positive degree \(q\) and leading coefficient \(C\ne0\). Choose \(k\) with this invertibility property. By density and left equivariance some member \(h\) of the complexified gradient algebra has a nonzero projection to that isotypic type. Replace it by the projection, which remains in the same algebra by projection inside its finite-dimensional angular span. At each radial value the angular expansion is in the same finite-dimensional isotypic space. Its coefficient vector is a Laurent polynomial in \(y=e^{i\beta s}\). Indeed pick finitely many angular evaluations separating that finite-dimensional space. Each evaluation is a trigonometric polynomial on the continued meridian, and a fixed left inverse recovers the coefficient vector.

The iterates \(\mathscr L^j h\) are therefore vectors of rational functions on the principal interval by (HG5). A nonzero rational vector with largest Laurent power \(y^a\) at infinity is sent by (HG5) to one with largest power exactly \(y^{a+q}\), with nonzero coefficient obtained by multiplying the previous leading coefficient by \(2^{-q}\mathscr B(C)\). Every other term has strictly lower degree since \(\partial_s=i\beta y\partial_y\) does not increase degree at infinity. The iterates are linearly independent, contradicting finite spectral support of \(h\). This proves \(C_v\) is constant. No conserved vertical principal axis was assumed.


## 6. From constant matrices to the classified metrics

For constant \(C_v,C_h\) the correction
\[
                          B=C_h\mathscr B_h+\mathscr B(C_v)
\]
is now a smooth differential operator on the whole manifold, with the first term omitted when appropriate. On the suspension the right actions extend at both points. On quaternionic projective space the right action \(y\mapsto y q\) on the principal label is exactly the action on homogeneous coordinates represented by the diagonal quaternionic matrix \(\operatorname{diag}(q^{-1},I_m)\), after changing the common right phase. Its infinitesimal generators are therefore smooth at the hyperplane as well. The round angular operator is a linear combination of the left \(Sp(m)\) Casimir and \(\mathscr B_v\). Indeed the Casimir symbol is invariant under the left action and the commuting right action. At the fixed first coordinate vector the isotropy acts on the horizontal part by the standard \(Sp(m-1)\)-action and on the vertical part by all adjoint rotations of \(Sp(1)\). Thus the symbol has two scalar entries with no mixed term and the horizontal one is positive. Match the round symbol by a linear combination. Both operators are real, symmetric on the angular orbit and kill constants, proving equality. For \(m=1\) simply use \(\mathscr B=\mathscr B_v\).

Although the individual \(Y_i\) need not commute with \(\mathscr L\), the combined \(B\) does. This follows from (HG5) since \(\mathscr B\) and \(\mathscr B_v\) commute with every \(Y_i\). Symmetry follows from the angular divergence and smooth extension. Thus \(\mathscr L'=\mathscr L-B\) has the standard metric symbol with altered radial density. Its conjugation gives precisely (G3) with (HG6).

For clarity, one may carry out the rational eigenvector argument of G without preservation of the gradient algebra by the right \(Sp(1)\). Decompose each finite \(\mathscr L\)-eigenspace simultaneously by left \(Sp(m)\) and the commuting angular operators \(B,\mathscr B_h,\mathscr B_v\). Their restrictions to every left isotypic angular component are finite matrices independent of \(s\). Start with a gradient-algebra member having nonzero projection to any specified occurring joint eigenspace, using density. Angular projection to the left type keeps it in the algebra. Its meridian coefficient vector is Laurent polynomial by the argument of Section 5. The remaining angular projections are constant matrices on this finite type and preserve the Laurent property. Finally project by a polynomial in \(\mathscr L\) on the original finite spectrum, retaining rationality by (HG5). This provides a nonzero joint eigenvector rational on some meridian for each \(\mathscr L'\)-level.

For the suspension, \(\eta=4m-1\) and the standard levels are \(\beta^2 j(j+\eta)\), \(j\in\mathbb N_0\). For quaternionic projective space the standard volume factor is proportional to
\[
                  \sin^{4m-4}(\beta s/2)\sin^3(\beta s),
                       \qquad \eta=2m+1.
\]
The standard spectrum is contained in \(\{\beta^2 j(j+2m+1):j\in\mathbb N_0\}\). Indeed the Hopf quotient at this scale is a Riemannian submersion of the round \(S^{4m+3}\) of radius \(2/\beta\) with totally geodesic fibers, so pullback intertwines the Laplacians. The fibers are great three-spheres from the quaternionic lines, and invariance under the antipodal element leaves only even degrees. This spectral inclusion suffices for min–max. The calculation of (G4) and the trace argument in Section 2 now apply, with \(d=4m>2\), so \(Q\) is constant.

Diagonalizing the **constant** \(C_v\), the determinant in (HG6) is \(\prod_i(1+c_i a_0)\). Each of these factors, and \(1+C_h/D_{0,h}\) if present, is polynomial in \(z\) and positive throughout the closed interval. Degree additivity forces each factor constant. Thus all corrections vanish.

For the converse the suspension uses [D](../dimensions_20261227/duality_max.md). The projective background is normal homogeneous for \(Sp(m+1)\), since its transitive action has irreducible tangent module, with the isotropy transitive on unit tangent vectors. The standard quotient metric is therefore a scale of the normal one. The stabilizer \(Sp(1)\times Sp(m)\) contains the standard \(Sp(m)\) fixing a quaternionic line pointwise. Apply [HS](../equivalence_20261227b/homogeneous_exact_symplectic.md) and the compact-interval construction of [SF](../dimensions_20261227/duality_max_frame.md) to obtain all mixed words on a full lattice of dimension \(4m+1\). The band in the theorem has effective dimension \(4m\), since any further positive-dimensional homogeneous quotient would make all gradient expressions pull back through that quotient, contrary to the embedding. Equivalently, the first nonconstant standard projective modes include the entries of the rank-one quaternionic projectors, separating lines. They arise from degree-two invariant harmonics upstairs. The [single-step obstruction NH](../dimensions_20261227/duality_max_multiplicities.md) proves the lower bound. This proves HG. \(\square\)

For derivatives of the velocity in this proof all statements concern geodesics on the smooth model. The microscopic spacing stays fixed. The infinite-set or high-rank time hypothesis in the exclusion enters only through the consequences of C and DR used at the beginning. A finite list of rank at most the candidate dimension requires separate analysis.
