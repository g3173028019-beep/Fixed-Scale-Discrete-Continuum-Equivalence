# The four-dimensional disk example determines a smooth sphere and its volume

Use [DK](singular_extension_disk.md) with \(k=3,\ \sigma>-1\) and scale \(a>0\). The sharp smooth dimension is four. There is also rigidity at that dimension, even though the metric is not rigid.

**Theorem DT.** In every four-dimensional smooth realization of these records the manifold is diffeomorphic to the standard \(S^4\). Up to a diffeomorphism of the source, the two normalized coordinates \(x_i\) are the projection of the unit sphere in \(\mathbb R^2\oplus\mathbb R^3\) onto its first plane. The fiber over each interior point is a two-sphere. The whole preimage of the boundary circle is one embedded circle, mapping onto that circle with degree of absolute value one. The ambient Riemannian volume is forced to be
\[
                      \operatorname{vol}(M)=
                           \frac{8\pi^2}{3a^2\sqrt{1+\sigma}} .    \tag{T1}
\]
There are nevertheless uncountably many pairwise nonisometric smooth metrics on this same sphere with the prescribed word law, complete cutoff and that volume.

For \(-1<\sigma<6\) and the complete first pair, the topology and volume conclusions among smooth four-dimensional competitors are already forced by the band action and the four delayed scalars in [DQ](singular_extension_test.md). For example \(k=3,\ \sigma=-1/2\) gives a nonhomogeneous four-sphere of forced volume \(8\sqrt2\pi^2/(3a^2)\) with least microscopic placement dimension three. The equivalence is still on the reached positive-gap record.

## 1. The two bundles and the volume

The proof uses the differential identities (D8) and the disk law of DK, both also forced by DQ for the specified first-band scalars. More generally take \(k\ge2\) integer and the candidate dimension \(D=k+1\). Write \(B=\{|x|=1\}\), \(u=1-|x|^2\). Then \(B\) is a smooth codimension-\(k\) submanifold, and \(x|_B\) has rank one. Since \(\dim B=1\), each component is a circle and maps to the value circle as a finite covering. The complement \(M\setminus B\) is connected by transversality, since \(k\ge2\). It maps to the open disk by a proper submersion. It is a product of that disk with a connected compact manifold \(L\). To see this, lift the radial line segments from the origin by any horizontal complement, using compact inverse images of compact subsets to ensure existence. The backward lifts supply an inverse trivialization.

Near \(B\) the normal distance \(t\) obeys
\[
                  u=\sin^2(\sqrt a\,t),\qquad
                  |x|=\cos(\sqrt a\,t).
\]
Indeed \(|du|^2=4a u(1-u)\) gives the unit-gradient normal coordinate by the elementary tubular argument of [Theorem I](../dimensions_20261227/intrinsic_scalar.md). The direction \(x/|x|\) is constant on each normal radial segment, since \(\langle du,dx_j\rangle=-2a u x_j\) for both coordinates. Thus the preimage of an interior point close to the boundary is the disjoint union of one full unit normal sphere for each point of the corresponding covering fiber in \(B\). Connectedness of \(L\) implies there is just one such sphere. It follows that \(B\) is one circle, \(x|_B\) is a diffeomorphism, and \(L\cong S^{k-1}\).

Along \(B\), the two gradients are tangent by (D8), and a local angular coordinate has squared gradient \(a(1+\sigma)\). Consequently
\[
                   \operatorname{length}(B)=
                            \frac{2\pi}{\sqrt{a(1+\sigma)}} .
\]
The probability of \(u\le u_0\) is \(u_0^{k/2}\). For small \(t\) the corresponding probability of the distance tube of radius \(t\) is \(\sin^k(\sqrt a\,t)\). Its unnormalized volume is \(\operatorname{length}(B)\operatorname{vol}(\mathbb B^k)t^k+o(t^k)\) by the normal Jacobian at zero, where \(\mathbb B^k\) is the Euclidean unit ball. Comparing leading coefficients gives
\[
                     \operatorname{vol}(M)=
              \frac{2\pi\operatorname{vol}(\mathbb B^k)}
                      {a^{(k+1)/2}\sqrt{1+\sigma}} .
\]
This proves (T1). The scale is read from the specified positive heat time and the channel energies. Normalization of the original probability did not prevent recovery of the unnormalized volume.

## 2. Smooth type at \(k=3\)

The complement \(M\setminus B\cong D^\circ\times S^2\) is orientable. Every loop in \(M\) can be perturbed off \(B\) by transversality, hence its orientation character is trivial on every loop. The normal three-plane bundle over the oriented circle \(B\) is therefore oriented and trivial, since the structure group \(SO(3)\) is connected. Choose an orthonormal trivialization. Cutting at a small positive normal distance exhibits two pieces
\[
                      D^2\times S^2,\qquad S^1\times D^3 .
\]
The boundary identification is a smoothly varying family of sphere diffeomorphisms over the same variable \(\theta=x/|x|\), by the radial calculation in Section 1. A fixed reflection in the sphere, if necessary, makes it an orientation-preserving family \(\Phi_\theta\).

For a statement about the map as well as the manifold, choose the trivialization of the inner disk piece so that on a collar it agrees with transport along the radial normal lines. This is possible by prescribing that horizontal radial lift in the collar, extending to a horizontal complement on the compact inner disk piece by a partition of unity on the right inverses of \(dx\), and then transporting along radial segments. Thus on the overlap the sphere maps \(\Phi_\theta\) are independent of the radius.

By [Li and Watts, Theorem 1.5](https://arxiv.org/pdf/0912.2877#page=2), the group of smooth orientation-preserving diffeomorphisms of \(S^2\) retracts smoothly to \(SO(3)\). In particular a smooth family over the circle admits a smooth deformation through sphere diffeomorphisms to a family of rotations, with no null-homotopy assumption on the rotation loop. Apply that deformation in the inward disk radius of \(S^1\times D^3\), keeping the original family near the cutting sphere and the rotations throughout a neighborhood of the zero section. The resulting map on the normal disk sends \(t v\) to \(t\Phi_{\theta,t}(v)\). It is smooth and invertible up to the origin, since it is linear there, and extends the boundary identification while preserving radius and angle. Thus the gluing can be made the identity, preserving the two measured coordinates. In particular a nontrivial loop of rotations introduces no extra smooth type here.

The identity gluing is exactly the usual decomposition of \(S^4\subset\mathbb R^2\oplus\mathbb R^3\) under the projection \(x\). On the first piece the sphere coordinates are \((x,\sqrt{1-|x|^2}\,v)\), and on the normal disk they are \((\cos(\sqrt a\,t)e^{i\theta},\sin(\sqrt a\,t)v)\). The radial change to the second Cartesian vector is smooth with nonsingular derivative at the zero section. These formulas agree on the collar. They prove the claimed standard smooth type and identification of the map as a **consequence** of the metric identities.

## 3. The hidden metric is not determined

Take the \(k=3\) model of DK with hidden gap strictly above the required cutoff \(\Lambda\). Its horizontal distribution on the regular region is the product one, since both the reference metric and the change made by DS3 preserve it. The metric on any relatively compact regular product chart consequently has block form
\[
                       g_{ab}(x)\,dx^a dx^b+
                           h_{ij}(x,v)\,dv^i dv^j ,
\]
where \(v\) are local variables on the sphere fiber. Choose a smooth trace-free self-adjoint endomorphism \(S\) for the vertical metric supported in this chart, with a positive eigenvalue at a chosen point \((x_*,v_*)\). For real \(N\ge0\) replace \(h\) by
\[
          h_N(\cdot,\cdot)=h\!\left(
                  \exp\{\epsilon\cos(N(x^1-x_*^1))S\}\,\cdot,\cdot\right) .
\]
All volume densities are unchanged, and the gradients of basic functions are unchanged by the horizontal block formula. Thus the basic operator, the word law and all its eigenvalues are exactly preserved. The fraction of the old energy retained by every vector is at least \(e^{-\epsilon\|S\|_\infty}\). With \(\epsilon>0\) fixed sufficiently small the strict spectral gap on the unchanged orthogonal complement stays above \(\Lambda\) for all \(N\).

At the selected point the first derivatives of \(h_N\) are bounded independently of \(N\), because the differentiated cosine vanishes there. In a vertical unit eigenvector \(V\) of \(S\) with positive eigenvalue \(\gamma\) at that point,
\[
         \partial_1^2 h_N(V,V)
                    =-\epsilon N^2\gamma e^{\epsilon\gamma}+O(1),
\]
using a constant-coordinate extension of \(V\) near the point. The mixed Riemann tensor component for \(\partial_1,V\) contains this second derivative with coefficient of absolute value \(1/2\). The other second derivatives of the mixed entries and of the horizontal block in the vertical direction vanish. The terms quadratic in first derivatives are uniformly bounded. The maximum absolute sectional curvature is therefore unbounded with \(N\). It is a continuous real function of \(N\), by smooth dependence of the metrics on this compact manifold and uniform nondegeneracy on compact parameter intervals. Its image contains uncountably many distinct values. These are isometry invariants, proving nonuniqueness of the metric even on the forced smooth sphere. \(\square\)
