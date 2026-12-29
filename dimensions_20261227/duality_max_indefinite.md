# Beyond normal metrics, including indefinite quadratic energies on the weight span

27 December 2026. This note uses the scalar multiplicity-free proof [MH](duality_max_homogeneous.md), allowing any invariant Riemannian metric. The quadratic part of its eigenvalue formula can be indefinite on the group of highest weights even though the Laplacian is positive on the manifold.

## 1. The metric test

Let \(X=G/H\) with \(G\) compact connected and \(L^2(X)\) multiplicity-free as in MH. Use any \(G\)-invariant Riemannian metric. Assume the finite complete band at the given positive step separates points of \(X\), and put \(d=\dim X\). Write \(\Lambda\) for the occurring dominant highest weights and \(\Gamma=\operatorname{span}_{\mathbb Z}\Lambda\), \(E=\operatorname{span}_\mathbb R\Gamma\). As before, \(\Lambda\) is additive by multiplication of highest vectors.

**Theorem IH.** The numbers \(\kappa(\lambda)\), the Laplace eigenvalues multiplied by the positive observation time, necessarily have the form
\[
                      \kappa(\lambda)=D(\lambda,\lambda)+\ell(\lambda)
                                                                    \tag{1}
\]
for a unique symmetric bilinear form \(D\) on \(E\) and linear functional \(\ell\). If \(D\) is nonsingular, even with mixed signature, all the dimension and growth assertions of MH hold. In particular every countable reversible realization at that one step requires \(n\ge d+1\) for a bounded-jump placement on a separated Euclidean set. The exact envelope condition remains \(\sum_{j\ge0}1/L(2^j)<\infty\) for uniform support growth at most \(C(1+R)^d L(1+R)\), \(L\ge1\) nondecreasing, with sufficiency under the branching hypothesis of MH. That upper construction alone does not require nonsingularity.

**Proof of (1).** The invariant Laplacian acts by scalars on the irreducible summands. For any three nonzero highest vectors \(u,v,w\) of weights \(a,b,c\), their products are nonzero highest vectors of the sum weights, by the argument in Section 2 of MH. With \(\mathcal L\) the time-scaled Laplacian, the second-order product rule gives
\[
    \mathcal L(uvw)=w\mathcal L(uv)+u\mathcal L(vw)+v\mathcal L(uw)
                        -vw\mathcal L u-uw\mathcal L v-uv\mathcal L w .
\]
Consequently
\[
   D(a,b)=\tfrac12(\kappa(a+b)-\kappa(a)-\kappa(b))
\]
is additive in each variable on \(\Lambda\), since equality of the coefficients of \(uvw\) gives \(D(a+b,c)=D(a,c)+D(b,c)\). By taking differences it extends uniquely to the group \(\Gamma\) and then to \(E\). The remainder \(\ell(a)=\kappa(a)-D(a,a)\) is additive, proving (1). When \(D\) is nonsingular choose \(\rho\in E\) with \(2D(\rho,\cdot)=\ell\). Then on shifted weights \(z=\lambda+\rho\) the heat rule is \(e^{Q(\rho)-Q(z)}\) for \(Q(z)=D(z,z)\).

The tensor product displacement bound still uses a separate positive invariant Euclidean form on the weight space, available from any bi-invariant metric on \(G\). The polynomial filtration, its measured ranks and the branching-label argument in MH use only scalar heat on each summand and the upper bound \(O((1+|\lambda|)^2)\), which now follows from (1) in lattice coordinates. In particular the upper argument does not involve a sign requirement on \(D\).

## 2. Interpolation without positivity of the quadratic form

The following elementary substitute for the exponential Gram matrix handles an arbitrary nonsingular real form. In lattice coordinates let \(D(x,y)=x^\top A y\) with \(A=A^\top\) invertible, and \(Z(p)_j=e^{-2D(p,e_j)}\).

**Lemma IH1.** On any translated lattice cube \(c+[-b,b]^s_{\mathbb Z}\) arbitrary values are interpolated at the \(Z(p)\) by Laurent polynomials with exponents bounded by \(C(1+b)\). The interpolation space can be chosen to contain the constant.

**Proof.** For each integer offset \(v\), round \(M A^{-1}v\) to an integer vector \(w_v\) by nearest-coordinate rounding, with \(w_0=0\). Here \(M\) is a single sufficiently large constant, independent of the cube. Write \(A w_v=M v+\delta_v\) with \(\|\delta_v\|_2\le C_A\). Use monomials \(Z^{-w_v}\). Remove the nonzero column factors of the center \(c\), then rescale row \(u\) by \(e^{-M\|u\|^2}\) and column \(v\) by \(e^{-M\|v\|^2-2v\cdot\delta_v}\). The entries become
\[
                      e^{-M\|u-v\|^2+2(u-v)\cdot\delta_v}.
\]
Their diagonal is one. The sum in any row off the diagonal is at most
\[
           \sum_{z\in\mathbb Z^s\setminus\{0\}}
                       e^{-M\|z\|^2+2 C_A\|z\|}<1
\]
for one fixed sufficiently large \(M\), by Gaussian summability. Strict diagonal dominance proves invertibility. The exponents have the asserted bound. \(\square\)

## 3. Finite path symmetries and the lower proof

Use the bounded block operation and the local linear relations in Sections 3–4 of MH. Three details change.

1. The relevant lattice isometries can still be taken from a **finite list** \(\mathcal I_0\). Restrict to those preserving \(D\) and sending every signed template generator to an element of the fixed finite displacement set \(\Sigma\). They are determined by their images on a spanning set. This list contains the identity and need not be a group. In the witness argument for (7) of MH, a linear map preserving every tested norm and pairing preserves \(D\) by bilinearity and spanning, so it is an isometry. Its determinant has magnitude one by nonsingularity, hence it preserves the lattice because the template generates the lattice and its images are integral. All surviving paths have this property. Use only \(\mathcal I_0\) in the filter, including the nonzero normals \(g v-v\) from this finite list. The scalar expansions are on actual labels or individual finite paths. They never require a bounded heat evolution on the entire auxiliary lattice for an indefinite \(D\).
2. Use ordinary coordinate distances in the support-growth proof. The fixed finite list of transformations and inverses is uniformly Lipschitz. Thus a sufficiently large prescribed separation between the finite sets \(\{g p_i:g\in\mathcal I_0\}\) survives the bounded movements of the centers. Pairing \(g z-z\) with a moved generator still controls separation of a regular center from its other images, since \(D(g z,v)=D(z,g^{-1}v)\). Add the finitely many nonzero \(g^{-1}v-v\) to the normals. The escape argument by adding \(\eta=\sum b_i\eta_i\) avoids their slabs because \(D\) is nonsingular. A maximal family with the required separation covers the occupied points by a bounded number of bounded-radius cubes. Indeed a failed separation is \(\|g p-g' p_i\|\le Ck\), which places \(p\) within \(C'k\) of \(g^{-1}g'p_i\). No closure of the finite list under multiplication is needed.
3. Increase the interpolation-cube radius by the common norm bound on the inverse maps, and apply IH1. The width per cube is \(O(k)\), so a product over \(O(k)\) cubes still costs exponents \(O(k^2)\). To make a factor vanishing on a cube but not at a prescribed external point, the cardinal polynomials still sum identically to one by inclusion of the constant. The map \(Z\) is injective, so the distinguishing coordinate argument of Q5 remains valid.

These changes prove the rank lower bound \(k\binom{k+d}{d}\) in linearly enlarged balls when \(k\) sufficiently separated components occur in a row, exactly as in Section 5 of MH. The sparse-row and incidence argument of Section 6 of MH gives the strict obstruction. This completes Theorem IH. \(\square\)

## 4. Berger spheres

On the unit \(S^{2m-1}\subset\mathbb C^m\), \(m\ge2\), retain the standard metric in the horizontal directions of the Hopf map and multiply the squared length in its vertical circle direction by \(t^2>0\). This is \(U(m)\)-invariant. The unit-length round vertical vector field \(V\) generates the common phase rotation, preserving volume. The new volume differs by a constant factor \(t\), and the inverse metric adds \((t^{-2}-1)V\otimes V\). The positive Laplacian therefore becomes
\[
                     \Delta_t=\Delta_{\mathrm{round}}
                                      +(t^{-2}-1)(-V^2).
\]
The \(U(m)/U(m-1)\) decomposition is multiplicity-free by unitary interlacing, with highest weights \((a,0,\ldots,0,-b)\), \(a,b\ge0\). These are the spherical harmonic spaces of complex bidegrees \(a,b\), up to the convention interchanging them. Indeed a harmonic monomial using the two opposite extreme coordinate indices, holomorphic at one extreme and antiholomorphic at the other, is a highest vector of the corresponding weight. It is harmonic because the two indices are distinct. This supplies every allowed type once. The round degree is \(a+b\) and the phase weight has absolute value \(|a-b|\). Its eigenvalue is
\[
          (a+b)(a+b+2m-2)+(t^{-2}-1)(a-b)^2 .
\]
For \(t\ne1\) the quadratic part on the two-dimensional weight span is nonsingular. For \(t>1\) it is indefinite. At \(t>1\) the displayed eigenvalue is at least \((a+b)^2/t^2+(2m-2)(a+b)\), attained at degree one. Thus every nonconstant complete cutoff includes the separating coordinate functions. At \(t<1\) the same conclusion applies whenever the cutoff includes those coordinates. The sharp threshold in all these separating cases is \(n\ge2m\), with the envelope determined by (1) at \(d=2m-1\). At \(t=1\) the present two-variable form becomes singular, but the round sphere is already covered by NH with its full orthogonal group and by Theorem D. This example illustrates why an argument based only on positive definiteness of the polynomial extension in (1) would miss legitimate metrics.
