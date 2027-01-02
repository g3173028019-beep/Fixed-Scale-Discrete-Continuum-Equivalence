# A four-dimensional classification without excluded parameter values

Let \(G=SU(2)\times S^1\) with probability Haar measure. Use the round sphere normalization and the frame of [RF2](review-frames.md). Up to a rotation of the three left-invariant axes every left-invariant Riemannian cometric gives a Laplacian
\[
 L=\sum_{i=1}^3 a_i J_i^2+2\sum_{i=1}^3 c_i J_i D+\tau D^2,
 \qquad J_i=-\mathrm i X_i,\qquad D=-\mathrm i\partial_t .            \tag{L1}
\]
Write \(A=\operatorname{diag}(a_1,a_2,a_3)\) and require the full symmetric \(4\times4\) coefficient matrix to be positive definite. Assume the finite complete measured band contains the four sphere coordinates and the two circle coordinates. Every sufficiently high complete band has this property, since these functions have respective energies \(\operatorname{tr}A,\tau\). Use arbitrarily mixed gaps in one compact positive interval with nonempty interior, and the directed conditions (2) or (3) of [the placement theorem](realization.md). Both minima have the same answer.

**Theorem L.** In this class the minimum dimension is four if \(A\) is scalar, or if \(A\) has two equal entries and \(c\) is parallel to the remaining axis, allowing \(c=0\). In all other cases there is no finite-dimensional placement. In particular in [RF2](review-frames.md) there is a jump at **every** \(bc\ne0\) in its small parameter range, without any arithmetic exceptions. The same mixed-time lower bounds apply on any infinite subset of the interval. The result for three different \(a_i\)'s uses the [triaxial theorem](triaxial.md). The two-equal-axes case is independent of that argument.

The concentration assumption for (2) is \(\log N_\pi(e^{-u})=o(u)\), where \(N_\pi(\eta)\) is the least size of a finite set carrying all but \(\eta\) of the stationary mass. The norm cutoff in (3) implies it. In the excluded cases no reversible finite-dimensional realization of the same positive-gap words exists even with arbitrary stationary tails. The proof of this last statement is given below.

## 1. Exact tests on a chosen invariant block

On finite unions of the Fourier blocks
\[
                       \mathcal H_l(S^3)e^{ikt}                    \tag{L2}
\]
we may synthesize **any** function of \(L\) on the finite spectrum for the cost of one step. Indeed the vectors with entries \(e^{-sE}\) for those distinct energies span as \(s\) ranges over the allowed infinite set. An annihilator would give an exponential polynomial with an accumulation of zeros, hence identically zero, contradicting independence. The same argument implements the identity without using zero time. Every word applied to a finite collection of blocks traverses only finitely many blocks. The measured band lies in a finite sum by ellipticity, all its members are polynomials in the six coordinates, and multiplication has bounded block displacement. Thus desired differential actions and projections in a finite calculation are exact with a cost counted in steps, regardless of the size of the interpolation coefficients. One does not assert these signed operations are probabilities.

Suppose a unit vector \(v\) is obtainable from the constant by such a finite calculation, and for \(1\le i,j\le B\) there are signed lists \(R_i,W_j\) of cost at most \(l\), with
\[
                        R_i W_j v=\delta_{ij}v.                     \tag{L3}
\]
Require compositions to have positive gaps, with both ends padded as needed. Complex lists are allowed by complex linearity of the measured identities. Inserting a one-step synthesized identity at each join is allowed whenever needed, since each right-to-left calculation starts the next pair at \(v\) or zero. We can make the cost exactly common by additional such identities. The length of the outer preparation is allowed to depend on the chosen block.

Then \(B\le V(2l+1)\) for a concentrated realization, where \(V(j)\) bounds the number of sites within \(j\) jumps in the undirected union of supports. Indeed sandwich \(k\) pairs between the preparation and its formal reversed adjoint, alternating the two indices of successive pairs. By (L3) the scalar matrix is the \(B^k\)-square identity. Each tuple of sites at the \(k\) internal cuts contributes rank one, as neighboring factors depend solely on row or column labels in alternation. Retain at the first cut a set of mass at least \(1-e^{-Ck}\). This costs rank at most \(e^{o(k)}V(2l+1)^{k-1}\), with operator norm error at most \(C_0^k e^{-Ck}\) by stationarity and the finite coefficient and mark bounds. Choose \(C>\log C_0\) and take roots. The end costs do not depend on \(k\).

For a reversible realization, even without concentration, the same identity gives a pointwise contradiction. For the continuum signed lists realizing the scalar entries, apply on the left an extra signed step which is the projection to constants on the finite range of the final vectors. The output on \(1\) is exactly the constant matrix \(I_{B^k}\). Each entry has zero squared distance to this constant. In the hidden model its squared distance is the same by formal reversal and observation of the joined lists. The outermost projection had a positive step, ensuring a valid gap at the reversal. Thus every positive-mass site sees that same matrix. For a fixed initial site the first cut now costs at most \(V(C_1+l+1)\) choices including the fixed preparation. All others cost \(V(2l+1)\). The rank bound follows by taking roots. In fact in the directed case this proof works as soon as the finite list yielding each column at the initial step has its actual adjoint available under the same measured identities. We only use this extra conclusion in the reversible case.

## 2. The case of a repeated eigenvalue

Suppose \(a_1=a_2=a\), \(a_3\ne a\). By a further axis rotation take \(c=(c_1,0,c_3)\) with \(c_1\ne0\). In degree \(2p\) use a single spin copy from [RF3](review-frames.md). At \(k=0\) take as input the central \(J_3\)-weight zero vector \(v\). It is an eigenvector of \(L\) with energy \(a(2p)(2p+2)\), simple within this copy. It is exactly preparable by coordinate monomials with identities interpolated at every join. On the same spin copy at \(k=1\), \(L\) becomes
\[
       H=a(2p)(2p+2)I+(a_3-a)J_3^2+2c_1 J_1+2c_3J_3+\tau I .
\]
The matrix is tridiagonal with every neighbor coupling nonzero. The span of \(v,Hv,\ldots,H^pv\) has dimension \(p+1\) by looking at the furthest nonzero coordinate in successive powers. Hence at least \(p+1\) distinct eigenvalues have nonzero projections of the central vector. Use any \(p+1\) of these, writing their orthogonal projections as \(E_i\) and \(b_i=\|E_i v\|>0\) in the common spin coordinates.

Write \(Z=M_{e^{it}}\), with \(Z^*=M_{e^{-it}}\). The same copy is invariant across the circle shift. Let \(P\) be the central energy projection at \(k=0\) synthesized on this copy. Use
\[
                   W_i=E_i ZP/b_i,\qquad R_i=P Z^* E_i/b_i .
\]
Each list has two steps. On the specified copy the output of \(R_iW_j\) on \(v\) is exactly \(\delta_{ij}v\). Other copies and other Fourier indices having the same energies do not enter the calculation. Thus \(p+1\le V(5)\) for every \(p\), impossible. Allowing the complex circle shifts instead of a cosine is what prevents a collision with the unwanted second harmonic upon return. This removes all earlier independence assumptions and permits the longitudinal coefficient \(c_3\).

## 3. Three different axes and the sharp upper bound

For three different entries use the [triaxial result](triaxial.md) on \(k=0\), where the circle terms vanish. It gives arbitrarily many short independent output projections with an exact return. The real sphere marks alone leave this subspace invariant. Hence the same lower argument excludes a finite dimension, regardless of \(c\).

In the remaining cases the axis of \(c\), if nonzero, may be taken as the third while retaining \(a_1=a_2\). The energies are functions of the round degree \(l\), third weight \(u\), and circle index \(k\). Diagonalize the opposite commuting third weight \(v'\) as well. The quadruple \((l,u,v',k)\) determines one complex mode by the two commuting spin actions as in [RF3](review-frames.md). Multiplication by the measured coordinates changes \(l,u,v',k\) by bounded amounts. The product rule gives the weight changes and harmonic decomposition gives the degree changes. Every fixed band consists of polynomials in those coordinates, so the same holds with a band-dependent bound. Fold the three signed indices by absolute value and pair conjugate basis vectors into real modes. This gives bounded multiplicity per lattice site and finite edge lengths. [The positive realization in §4](realization.md) supplies a full directed placement in four coordinates.

For the lower bound, monomials of degree at most \(m\) in four real marks with independent differentials on a chart are independent. The right hand sides of (L2) reached from the constant by these monomials use only finitely many spectra at this depth, so synthesize all intervening identities and orthonormalize their outputs. Applying each formal adjoint followed by the interpolated constant projection gives (L3) with \(v=1,\ B\ge\binom{m+4}{4}\) and \(l\le m+2\). Packing yields \(n\ge4\).

## 4. A local differential interpretation

The obstruction can be read directly from the cometric. Write \(C(c)\) for the skew map \(z\mapsto c\times z\) on the Lie algebra of the sphere factor. The finite case is precisely
\[
      \text{there exists }v\ne0 \text{ with }\ [C(v),A]=0
                    \quad\text{and}\quad v\times c=0 .
\]
Thus a continuous axial symmetry of the cometric controls the dimension jump for this class. The intrinsic test can also be read from the measured products. For any two coordinate functions \(p,q\), the mixed record recovers \([M_p,[L,M_q]]/2\) on the finite spectral calculations, by interpolation on the ranges or by the spectral theorem on smooth vectors. This is multiplication by the gradient pairing. The six differentials span the cotangent spaces. In these coordinates that pairing fixes the cometric and hence detects the symmetry. It is not enough to know the action of one step on the six coordinates, which only fixes \(\operatorname{tr}A,\tau\).
