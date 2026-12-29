# DT. A torus with trigonometric geodesics in embedding coordinates is flat

**Theorem DT.** Let \(M\) be diffeomorphic to \(\mathbb T^d\), with a smooth Riemannian metric and \(d\ge2\). Assume there is a smooth embedding \(F:M\to\mathbb R^m\) and a finite uniform bound on the number of distinct real frequencies of \(F(\gamma(t))\) along every complete unit geodesic. Here each such function is exactly a finite vector-valued trigonometric sum. Then \(M\) is intrinsically flat.

The proof uses the phase and Nash conclusions of [DG1–DG2](audit_geodesic.md), the vanishing Maslov theorem for closed exact Lagrangians in cotangent bundles and the Burago–Ivanov flatness theorem. No relation between \(F\) and particular angular coordinates is assumed. The argument concerns a smooth embedding, and no conclusion about arbitrary singular tuples is intended.

## 1. Phase tori of full projection degree exist

Fix a smooth identification \(M=\mathbb R^d/(2\pi\mathbb Z)^d\) for the topology and denote the base projection by \(\pi\). The unit tangent bundle \(SM\), identified with the unit cotangent bundle, is connected. We use its real analytic structure in the recovered charts of DG1. The given topological angular coordinates need not be analytic.

Let \(k\) be the maximum number of distinct terms of the vector exponential expansion. At one maximizing state choose a scalar real combination \(f\) of \(F\) that kills none of its \(k\) nonzero complex coefficients. Let \(D\subset SM\) be the nonzero locus of the leading size-\(k\) scalar Hankel determinant at time zero. It is dense and open, since the jets are real analytic on the connected \(SM\) and the determinant is nonzero somewhere. It has finitely many connected components by DG1 and semialgebraic decomposition. At each \(w\in D\) the scalar frequencies are distinct and include every vector frequency, by the maximality of \(k\). On a connected component \(U\), order them analytically and write
\[
                  F(\pi G^t w)=\sum_{j=1}^k a_j(w)e^{it\omega_j(w)} .
\]
Use the phase torus \(T_U\subset(S^1)^k\) of [DG, Section 4](audit_geodesic.md), defined by the integer relations holding identically on \(U\). It is the actual phase closure on a dense set of states in \(U\). Write \(s=\dim T_U\le d\) by DG2. On all of \(U\) there is a smooth map \(P_w:T_U\to M\) defined by
\[
                       F(P_w(z))=\sum_j a_j(w)z_j .
\]
Its values are in \(F(M)\) by dense phase closure for generic states and then continuity. It projects the velocity-state map of DG2. On generic states that latter map embeds \(T_U\) as an isotropic, translation-invariant orbit closure in the cotangent bundle.

Choose fixed angular coordinates on \(T_U\) using an integer lattice basis. The induced maps on fundamental groups of \(P_w\) are given by one integer matrix \(B_U\) of size \(d\times s\), independent of \(w\) by connectedness. The derivatives of \(P_w\) in phase coordinates are uniformly bounded on \(U\). Indeed \(\|a_j(w)\|\le\|F\|_\infty\) by taking Fourier means in time, the integer exponents are fixed, and the inverse of the embedding has bounded differential on its compact image. Thus the lift of \(P_w\) to the universal covers has the form
\[
                    \widetilde P_w(\theta)= B_U\theta+b_w(\theta)
\]
with \(b_w\) periodic of uniformly bounded oscillation. The latter follows by bounding the derivative on a fixed period cube. Hence every angular displacement of the lifted geodesic from \(w\) has distance at most a common \(C\) from \(\operatorname{im} B_U\), at every time. There are only finitely many components. By continuity of lifted displacement at each fixed time and density of \(D\), **all** lifted geodesic displacements lie within \(C\) of the finite union of these linear spaces.

In \(\mathbb R^d\) with the lifted complete metric any two points are joined by a minimizing geodesic. Hence every displacement vector is realized. A bounded neighborhood of a finite union of proper linear subspaces cannot cover \(\mathbb R^d\), by taking a ray in none of them. On at least one component \(U_0\) we therefore have \(s=d\) and \(\det B_{U_0}\ne0\). Its phase projection has nonzero degree, since degree of a map between equal-dimensional tori is the determinant of its integral action on first homology.

## 2. Transfer of the nonzero degree across different regular components

This step handles possible collisions or disappearance of frequencies between regular components. Local constancy of the degree by itself would not suffice.

Let \(\mathbb K\) be the fraction field of the ring of global complex-valued real analytic functions on \(SM\). It is a field because \(SM\) is connected. It injects into the corresponding field on every connected open component \(U\) by the identity theorem. The scalar order-\(k\) recurrence obtained by solving the leading Hankel system uses just the global time derivatives of \(f\) and its nonzero determinant as denominator. After the substitution of \(i\omega\) for the recurrence root, it defines one polynomial over \(\mathbb K\) with the simple roots \(\omega_1,\ldots,\omega_k\) on every \(U\). The field
\[
            \mathbb E_U=\mathbb K(\omega_1|_U,\ldots,\omega_k|_U)
\]
inside that component's field of analytic fractions is a splitting field of this same polynomial. The vector coefficients \(a_j\) belong to \(\mathbb E_U\) by the Vandermonde system
\[
             \sum_j (i\omega_j)^l a_j
                  =\left.\partial_t^l F(\pi G^t w)\right|_{t=0},
                         \qquad 0\le l<k.
\]
The right sides are global analytic functions.

By uniqueness of splitting fields, for each \(U\) there is a \(\mathbb K\)-isomorphism \(\mathbb E_{U_0}\to\mathbb E_U\). Relabel the roots on \(U\) by its permutation. This carries all the vector amplitudes with the corresponding roots. It preserves exactly the identically valid integral frequency relations, so the phase tori now have the same equations, dimension \(d\), and a common choice of integer basis and orientation.

Choose a real polynomial differential \(d\)-form \(\eta\) on \(\mathbb R^m\) with \(\int_M F^*\eta\ne0\). Such a choice exists by extending a volume form from the embedded manifold by a tubular projection and uniformly approximating its coefficients on \(F(M)\) by polynomials. Then
\[
            \int_{T_{U_0}}(F\circ P_w)^*\eta
                    =\deg(P_w)\int_M F^*\eta\ne0
\]
is **one nonzero constant** on \(U_0\). This integral on any component, with the relabeling above, is the same fixed polynomial in the amplitudes with complex constant coefficients. Indeed the components of \(F\circ P_w\) in phase coordinates are Laurent polynomials with fixed integer exponents. Differentiate only in those coordinates and extract the constant term of the coefficient of the angular volume form. No absolute values or complex conjugation of the coefficients are needed. The field isomorphism thus takes the displayed nonzero constant to the same constant on \(U\). It follows that the projection degree is nonzero on **every** regular component. In particular every generic phase torus considered below is Lagrangian and its projection has full rank on first real cohomology.

## 3. No folds of a generic invariant torus

Let \(\iota:T^d\to T^*M\) be any one of these embedded Lagrangian phase tori with minimal translation dynamics and \(P=\pi\iota\) of nonzero degree. Write \(\lambda=p\,dq\) for the canonical one-form. Its pullback is closed. Since \(P^*:H^1(M;\mathbb R)\to H^1(T^d;\mathbb R)\) is invertible, choose a constant angular one-form \(c\) with \(P^*[c]=[\iota^*\lambda]\). The fiber translation \(p\mapsto p-c\) makes the embedding exact Lagrangian. A fixed small positive fiber dilation places it inside the cotangent unit disk and preserves exactness. These operations preserve the vertical Maslov class. In the angular trivialization the translation has identity derivative and the dilation is connected to the identity through positive dilations carrying Lagrangian planes to Lagrangian planes.

Apply [Husin–Kragh, Theorem 1.1, p. 2](https://arxiv.org/pdf/2410.01586#page=2) with the ordinary disk cotangent bundle of the closed connected torus, no handles, and its standard quadratic complex volume form. The translated and dilated torus is closed, embedded and exact as required. Its Maslov class vanishes, so the original tangent planes also have zero Maslov winding along every loop in the torus. In the global cotangent trivialization this is the winding of the squared complex phase of a Lagrangian frame. Reversing the symplectic sign convention reverses the winding and leaves vanishing unchanged.

Here are details showing why this rules out a singularity of \(P\). Use a real tangent frame written in angular position and momentum blocks as \((A;B)\). Then \(A^\top B=B^\top A\), and
\[
                  S=(A+iB)(A-iB)^{-1}
\]
is unitary and independent of the chosen frame. Indeed the two factors \(A\pm iB\) have the same positive definite Hermitian Gram matrix \(A^\top A+B^\top B\). Its determinant phase \(\det S\) is exactly the squared phase above. Having \(-1\) as eigenvalue is equivalent to a vertical intersection, with eigenvectors \((A-iB)\xi\) for \(A\xi=0\) in the complexification.

Along an orbit transport the frame by the linearized Hamiltonian flow with \(H(q,p)=|p|_g^2/2\). At a vertical intersection the linearized position equation gives \(A'\xi=H_{pp}B\xi\) for \(A\xi=0\). Differentiating \(S(A-iB)=A+iB\), for \(v=(A-iB)\xi\) in the \(-1\) space one obtains
\[
              v^*(-iS^*S')v=-2\,\xi^*B^\top H_{pp} B\xi<0
                            \qquad(v\ne0).
\]
Thus every crossing is isolated, with all crossing phases moving in the same direction. Explicitly, separate the nearby eigenvalue cluster of \(-1\) by a spectral contour and use a smooth orthonormal frame on that cluster. Its local representation is \(-\exp(iD(t))\) with \(D(t_0)=0\) Hermitian and \(D'(t_0)\) negative definite by this calculation. The nearby phases pass through \(\pi\) with the same negative sign, counted with multiplicity.

If a crossing existed, start on that very orbit a little earlier at a transverse state. The translation on the torus is recurrent, so there is a later return arbitrarily close to the starting state after the crossing. Close this arc by a short path in a transverse neighborhood of the start. Its determinant winding is nonzero. Indeed away from the crossings one can use the argument branch cut at \(-1\) for the eigenphases, and all jumps across this cut have the same nonzero sign. The closing path adds none. This contradicts zero Maslov winding. Hence every projection \(P\) in question is a local diffeomorphism, and by compactness a finite covering.

## 4. Flatness and scope of the comparison conclusion

Equip the phase torus with \(P^*g\). The form \(\iota^*\lambda\) is closed of norm one and evaluates to one on the projected unit geodesic velocity lifted to the torus. On the universal cover it is \(dS\) for a real function \(S\) with \(|dS|=1\). Its change along each lifted orbit segment equals the length and is bounded by the length of any competing path. The universal cover of this finite Riemannian covering is also the universal Riemannian cover of \(M\). Thus every geodesic from a generic phase state lifts to a globally minimizing line there.

These states are dense in \(SM\). Continuous dependence of lifted geodesics and continuity of distance preserve minimality of every fixed finite segment on passing to an arbitrary initial state. Thus all lifted geodesics minimize on every segment. No pair of conjugate points can occur, since a geodesic does not minimize past a conjugate point. The [Burago–Ivanov theorem](https://doi.org/10.1007/BF01896241) now gives flatness. This proves DT. \(\square\)

For the [DR](duality_record.md) comparison with a complete embedding cutoff on a smooth torus, **any nonflat metric is excluded** whenever the proposed placement dimension \(n\) is below the rational rank of a common mixed list, or whenever there is a common infinite set of times with a uniform jump bound. Conversely a flat torus has the Fourier model in \(d+1\) coordinates for every fixed compact positive interval by [D](../dimensions_20261227/duality_max.md), and \(d+1\) is minimal in the high-rank class by [CA](../dimensions_20261227/curvature_general.md). Here “flat” means intrinsically isometric to a Euclidean lattice quotient. A flat metric can have nonconstant coefficients in other smooth coordinates. For one prescribed finite list of rank \(r\), failure of flatness alone gives only the exclusion of \(n<r\) by this route. No claim about single-step feasibility for a nonflat torus follows.
