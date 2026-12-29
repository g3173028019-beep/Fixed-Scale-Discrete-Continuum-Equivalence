# Twisted products with finite holonomy at one heat step

27 December 2026. Translation around a base torus can rotate or reflect the fiber. Ordinary linear and Fourier coordinates on that fiber then need not descend. The following construction implements invariant combinations of words on the cover using **only** the specified descended probes and positive integer waits. The extra length is bounded by a fixed multiple of the original word length.

## 1. The class and the threshold

Let \(X\) be a product of a flat torus \(T_H\) (possibly absent), round spheres of dimensions at least two, and any projective factors of [CS](curvature_shells.md). Choose a second flat torus \(T_B\) of dimension \(p>0\) and a finite subgroup \(G\subset T_B\) with exponent \(q\), so \(qg=0\) in the additive torus. Give \(G\) an isometric action on \(X\) preserving each factor, affine on \(T_H\), orthogonal on the spheres, and preserving the projector kernel \(2|x^*y|^2-1\) on each projective factor. Form the smooth quotient with product-cover metric
\[
                    Y=(X\times T_B)/G,\qquad
          (x,\theta)\longmapsto(gx,\theta+g).
\]
Freeness follows from the translations. Write \(d=\dim_{\mathbb R}Y\). Angular coordinates on each torus have period \(2\pi\), and the quadratic forms in their heat multipliers may be arbitrary positive definite forms compatible with the isometric action.

Use the following finite probe prescription for a lower bound. It suffices to choose any complete band containing the indicated functions, taking real and imaginary parts throughout.

* Let \(\Gamma\subset\mathbb Z^p\) consist of base frequencies trivial on \(G\). Include the phases at a lattice basis of \(\Gamma\) and their conjugates.
* On \(X\), take the complex span \(V_H\) of the unit, the sphere linear coordinates, projective projector coordinates and a lattice basis of phases on \(T_H\), together with conjugates and all \(G\)-translates. This is a finite, heat-invariant, \(G\)-invariant space. Split it by characters, writing \(f(gx)=\chi(g)f(x)\) on \(V_\chi\). For every character \(\psi\) of \(G\) choose \(r_\psi\in\mathbb Z^p\) with \(e^{ir_\psi\cdot g}=\overline{\psi(g)}\), using \(r_1=0\). Include for every \(\psi,\chi\) the descended probes
\[
             f(x)e^{i(r_{\psi\chi}-r_\psi)\cdot\theta},
                    \qquad f\in V_\chi .                       \tag{1}
\]
Such lifts exist. Restricted ambient characters are pairwise orthogonal on \(G\) when distinct, and span all functions there since the ambient phases separate the finite set and are closed under multiplication and conjugation. Thus all characters occur. Also \(\Gamma\) contains \(q\mathbb Z^p\). The phases in \(\Gamma\) separate \(T_B/G\). Indeed if all equal 1 at an element, that element lies in the \(q\)-torsion torus. On this finite torus the characters trivial on \(G\) span the \(G\)-invariant functions by averaging the ordinary character basis. Hence the element belongs to \(G\).

The probes separate \(Y\) because after matching base coordinates by a deck transformation, (1) at \(\psi=1\) recovers all the horizontal coordinates. Their differentials span every cotangent space by the same argument, first testing the base directions and then the fiber directions. The reached space is the full \(L^2(Y)\), realized in the proof as the \(G\)-invariant subspace on the cover. This use of the quotient geometry to derive the obstruction imposes no site correspondence.

**Theorem CH.** For any fixed positive heat step, every reversible countable realization of the positive-gap words in this band excludes the uniform envelopes
\[
   |B_t(x)|\le C(1+t)^d L(1+t),\quad L\ge1\ \text{nondecreasing},
                     \qquad \sum_{j\ge1}\frac1{jL(j)}=\infty.   \tag{2}
\]
In particular the Euclidean dimension with positive separation and bounded jumps is at least \(d+1\). If the horizontal factors consist of flat tori and round spheres, the least such dimension is **exactly** \(d+1\). The same sharp conclusion allows projective factors with commuting orthogonal, unitary or quaternionic unitary lifts, respectively. The upper bound applies to any finite complete band, whether or not it contains the probes specified above.

## 2. Transferring invariant words from the cover

Write \(K_X,K_B\) for heat on the two factors at the specified step and use the complexified row words \(M_f K\), with the unit available. In formulas on the cover \(K=K_X\otimes K_B\). Observe the following transfer rule.

Take a \(G\)-invariant horizontal operator \(D\) in the span of words of length \(l\) in the letters \(M_f K_X^q\) with \(f\in V_H\). There is an integer \(M=O(l)\), common for such words at fixed \(l\), for which
\[
             (D K_X^{M-ql})\otimes K_B^M                       \tag{3}
\]
restricted to invariant vectors is in the span of length-\(M\) words of the descended probes. To prove this, expand each horizontal factor into characters and average the operator under \(G\). Only terms with total character 1 survive. Order the letters from right to left, and let \(\psi_j\) be the product of the first \(j\) characters in this order, \(\psi_0=\psi_l=1\). Replace the \(j\)-th insertion by (1) with \(\psi=\psi_{j-1}\), and keep a gap of \(q\) before it. Thus the cumulative base frequency shift after the \(j\)-th insertion is exactly \(r_{\psi_j}\), which stays in a fixed finite set and ends at zero.

For \(K_B\) with multiplier \(e^{-Q(p')}\), let \(B\) denote the bilinear form of \(Q\). The resulting action on a base frequency \(p'\) is multiplication by
\[
       \exp\!\left[-ql Q(p')-2B(p',S)
                          -q\sum_{j=0}^{l-1} Q(r_{\psi_j})\right],
            \qquad S=q\sum_{j=0}^{l-1} r_{\psi_j}\in\Gamma .
\]
The coordinates of \(S\) in the chosen basis of \(\Gamma\) are \(O(l)\). Prepend in chronological order a base-only word with endpoint zero and prefix sum \(-S\). Each pair of opposite phase shifts \(\gamma,-\gamma\) has prefix sum \(\gamma\) and endpoint zero, so at most \(O(l)\) steps are needed. Pad these preliminary steps to common length \(M-ql\) with units. Their action supplies the missing horizontal heat power and cancels the base linear term. The remaining scalar independent of \(p'\) is positive and can be divided out in the linear span. This proves (3). Every step has used one allowed probe or the unit.

## 3. Filters on torus frequencies

Here is the interpolation fact needed on either torus. For the base use the invariant lattice \(\Gamma\) of available phase shifts and the full heat step. For the horizontal torus use its lattice basis and time \(q\tau\). Write \(D_0\) for the bilinear form including that step on the torus in question. At a torus frequency \(p'\) a word of length \(N\) and net shift zero acts up to a known positive constant by
\[
        e^{-N D_0(p',p')}e^{-2D_0(p',S)},
\]
where \(S\) is the sum of the prefix shifts just before each letter. On other factors it contributes the corresponding \(N\)-th heat power. All prefix sums with coordinates \(O(k^2)\) in the available basis can be achieved at one common length \(N=O(k)\). As in [C6](../reconstruction_20261226/dimension_count_flat.md), for each basis vector use a block of \(2t\) letters, pairing positions from the outside in. Opposite shifts or two zeros on a pair give multiples \(0,\pm(2j-1)\) for \(1\le j\le t\). The signed sums fill \([-t^2,t^2]\) by induction. Choose \(t\) a sufficiently large fixed multiple of \(k\).

Consequently one may interpolate cardinal values on a union of \(O(k)\) full-lattice integer cubes of radii \(O(k)\), even if the cubes overlap. On the base use the variables \(z(p')_i=\exp[-2qD_0(p',e_i)]\), so the monomials involve only shifts in \(q\mathbb Z^p\subseteq\Gamma\). On the horizontal torus use the same variables with the extra factor \(q\) replaced by 1. In either case these variables separate the ambient frequency lattice. On a single cube take Laurent monomials with exponents the negatives of its offsets. Removing nonzero column factors gives the matrix \(\exp[2c D_0(u,v)]\) on the offsets, with \(c=q\) or 1. This is strictly positive definite by expansion into all symmetric tensor powers and polynomial interpolation on the finite set, as in C6. For a target point in a cube use its cardinal polynomial. For each cube not containing it choose a cardinal polynomial there which is nonzero at the target, possible because the cardinal polynomials sum identically to 1. Multiply that polynomial by a coordinate difference vanishing at its own node and nonzero at the target. Multiply one such factor for **each** cube, taking the cardinal polynomial alone on each cube containing the target. Normalize at the target. The product has exponents \(O(k^2)\), as required.

On \(T_H\) use the finite linear frequency action \(A_g\) from the affine torus isometries. Take windows in the invariant norm \(\|p'\|_*=\max_{g\in G}\|A_g p'\|_\infty\). Such windows are contained in ordinary cubes of the same radius. To retain a single orbit among a union of \(O(k)\) windows centered at orbits, interpolate the cardinal polynomial of one representative on the containing cubes, then average the corresponding operator under \(G\). Conjugation of a diagonal Fourier multiplier just permutes its frequencies, as the phases from translations cancel. The averaged operator has nonzero scalar at the entire chosen orbit, and zero at every other point of the invariant union. Its horizontal word expression uses only \(G\)-translates of the original phase letters. Apply (3) to realize it on the quotient with length \(O(k)\). The extra heat powers are invertible on each individual joint frequency component, and are injective on the other factors. For the base no horizontal transfer is needed, since all the used phases descend.

## 4. Disjoint windows on the quotient

The joint levels used here specify a base frequency, a horizontal torus frequency orbit if present, and one degree on each curved factor. Their orthogonal projections commute with the \(G\)-action as level sets and with heat. Every level has one energy and finite dimension. Each probe in the prescribed list changes each torus frequency by at most a fixed \(b\) in its indicated norm, and every curved degree by at most one. Enlarge \(b\) to at least 1.

On a curved factor the scalar degree filters of [CS, Section 3](curvature_shells.md) at step \(q\tau\) use the corresponding coordinate kernel \(t\). That kernel is \(G\)-invariant. Hence each two-insertion sum and its polynomial combinations are \(G\)-invariant operators on \(X\). Other horizontal factors merely contribute heat powers. Apply (3) directly. This realizes degree filters in length \(O(k)\) on the quotient, zero on undesired degrees and injective on the desired one in any union of \(k\) windows of radius \(2k\). The zero and injectivity assertions are unchanged by the extra powers in (3).

Suppose one row \(h_x\) touches \(k\) distinct indices in one factor at pairwise distance above \(4bk\) for torus factors, or above \(4k\) for curved factors. For the horizontal torus use minimum distance between orbits in the invariant norm. Interpolate on the union of windows of twice the maximum change in \(k\) steps. For each selected index retain just that index and kill all other points of this union. For a torus factor this uses at most \(|G|k\) cubes of radius \(2bk\), covered in Section 3. Now apply every further length-\(k\) word and project onto the windows of half the interpolation radius. No uncontrolled component can enter. In each retained window the rank is at least \({k+d\choose d}\) by [CG](curvature_growth.md) applied to the nonzero filtered component, since the descended probes have full differential rank. These ranks add over the disjoint windows. Therefore
\[
                   |B_{C_1 k}(x)|\ge k{k+d\choose d}
\]
for a fixed integer \(C_1\). Choose a single \(k\) contradicting (2), possible by monotonicity and divergence as in [CQ](curvature_general_eigenmap.md). Each projection of every row support is then covered by fewer than \(k\) windows of a fixed radius by maximal separation, counting each orbit with at most \(|G|\) members. The common bound on all joint supports yields a common spectral support bound. This contradicts [CA](curvature_general.md).

## 5. Dimension-sized labels for the upper bound

For the torus frequencies use the invariant folding of [D, Section 7.1](duality_max.md) for the finite group of linear frequency actions together with sign reversal, including the base frequencies. Translations supply phases only. It gives a label of length equal to the torus dimension, with bounded multiplicity and bounded change under multiplication by any fixed finite list of covering frequencies.

For a round sphere, simultaneously split the commuting real orthogonal actions on its ambient space into \(t\) rotation planes and \(u\) sign lines, using complex character spaces and conjugation. Put \(m=t+u\). Use the successive joins of Euclidean blocks in [P, Section 2](projective_labels.md), taking characters \(e^{ip_i\theta_i}\) on the planes and degrees 0 or 1 on the lines. The same join formula works for one-dimensional blocks. The two harmonics of degrees 0 and 1 are the constant and the sign on \(S^0\), and the harmonic dimension generating function \((1-z^2)/(1-z)\) is \(1+z\). The radial recurrence has positive denominators also when a block has dimension one. Thus there is a complex orthonormal basis diagonal under \(G\), indexed by these individual degrees and the partial total degrees \(K_2,\ldots,K_m\). Take labels
\[
                     (|p_1|,\ldots,|p_t|,K_2,\ldots,K_m).
\]
Their number is \(2t+u-1\), the sphere dimension. The omitted signs and line degrees have bounded multiplicity. Angular and partial-degree triangle inequalities under a nonzero triple integral give bounded changes, exactly as in P. For a real projective factor retain the even top-degree members when commuting orthogonal lifts are given. For a complex projective factor with commuting unitary lifts, diagonalize those lifts and use the individual angular character labels of P, Section 3.

For commuting quaternionic unitary lifts, view \(\mathbb H^m\) as \(\mathbb C^{2m}\) with antiunitary \(J\) satisfying \(J^2=-I\) from right multiplication by the other quaternionic generator. Simultaneously diagonalize the commuting complex unitaries. The map \(J\) pairs each joint character space with its conjugate. In a self-conjugate space choose orthonormal pairs \(v,Jv\) successively, since these two vectors are orthogonal and their orthogonal complement is \(J\)-stable. For any distinct conjugate pair of spaces use a basis of one and its \(J\)-image. In the resulting quaternionic basis the lifts act by left multiplication by complex unit scalars in each coordinate. The basis with individual left circle weights and successive right couplings from [P, Section 4](projective_labels.md) is diagonal for these transformations. Its absolute-weight labels and the other labels of P are therefore unchanged.

Concatenate the labels. The subspaces of the covering basis for any fixed label are \(G\)-invariant and conjugation-stable, and have uniformly bounded dimensions. Split by energy, take invariants and choose a real orthonormal basis. A nonzero triple on \(Y\) gives a nonzero triple of covering summands by expansion. The required finite change bound is preserved since a fixed quotient cutoff has only finitely many covering summands. This proves the hypotheses of D with \(r=d\), giving the upper assertion of CH. \(\square\)

## 6. Examples

**Klein bottle.** On circles of radii \(R,r\) take \((x,\theta)\mapsto(-x,\theta+\pi)\). The real and imaginary parts of \(\cos x,\sin x\,e^{i\theta},e^{2i\theta}\) suffice. They contain the prescribed probes, up to conjugation. Every complete cutoff through \(\max\{R^{-2}+r^{-2},4r^{-2}\}\) or higher has sharp Euclidean dimension three.

**An inhomogeneous four-dimensional quotient.** On \(S_R^3\times S_r^1\) use unit complex coordinates \((z_1,z_2)\) and angle \(\theta\), and take the cyclic action of order \(q\ge2\) generated by
\[
              (z_1,z_2,\theta)\longmapsto
                 (e^{2\pi i/q}z_1,z_2,\theta+2\pi/q).
\]
The probes are the real and imaginary parts of \(z_2,z_1 e^{-i\theta},z_1e^{i(q-1)\theta},e^{iq\theta}\), taking representatives \(r_j=-j\) for \(0\le j<q\). A complete cutoff through
\[
                 \max\{3/R^2+(q-1)^2/r^2,\ q^2/r^2\}
\]
or higher has sharp Euclidean dimension **five**. The quotient is globally inhomogeneous. Its universal cover is \(S_R^3\times\mathbb R\) and a nontrivial deck power has vertical displacement at least \(2\pi r/q\). The shortest noncontractible based loop has this length at \(z_1=0\), and strictly greater length at \(z_1\ne0\) since both minimizing vertical powers also rotate the first coordinate. This distinguishes points intrinsically. The metric is locally a product of constant-curvature factors. This example does not claim spatial variation of the local curvature invariants.

## 7. Holonomy permuting the curved factors

The conclusion of CH persists when \(G\) may also permute identical curved factors by isometries preserving their indicated kernels. For the sharp upper bound impose the commuting-lift hypothesis on each **factor stabilizer** for projective factors. No added hypothesis is needed for spheres. To see this, transport the coordinate choices along fixed identifications within each orbit of factors. The residual action on a chosen representative belongs to its stabilizer. The space \(V_H\) with all indicated coordinate probes is again \(G\)-invariant. The translation transfer in Section 2 therefore applies unchanged.

For necessity one must now filter an entire orbit of **joint degree tuples**. Use the sup norm on the tuples, invariant under permutation. Suppose \(k\) tuple orbits are pairwise separated by more than \(4k\). Their windows of radius \(2k\) are a union of at most \(k|G|\) boxes. In each coordinate use the CS interpolation on the union of all corresponding one-dimensional intervals, for a specified target tuple among the centers. The interpolation polynomial is nonzero at that coordinate of the target and zero on every other listed coordinate value. The extra fixed factor \(|G|\) in the number of points costs only a fixed factor in word length by enlarging the exponential-polynomial degree in CS. Multiply these filters over all the coordinates. Their composition has length \(O(k)\), includes a common full heat power, and vanishes on the entire union except at the target. Normalize the scalar there after factoring out that heat power. Average under \(G\) and use (3). The result retains the desired orbit up to a nonzero multiplier and vanishes on every other tuple in the union. As in Section 4, projection after \(k\) further letters gives the disjoint rank estimates. The torus-frequency argument is unchanged.

For sufficiency, take the block labels of Section 5 in the transported coordinates. Under a deck transformation each label subspace maps to the corresponding subspace with the block labels permuted, since the internal stabilizer acts diagonally in the chosen complex basis. Combine each finite orbit of block labels and take real invariant eigenbases. To keep label changes bounded, apply the invariant folding of [D, Section 7.1](duality_max.md) to the concatenated integer labels with the finite block permutation group and sign reversal. That folding is Lipschitz and has uniformly bounded multiplicity after rounding. Thus a nonzero triple, giving nearby covering representatives, still implies a bounded change of the folded labels. The number of components remains the dimension of the curved product. Combining with the torus labels proves the claimed threshold.
