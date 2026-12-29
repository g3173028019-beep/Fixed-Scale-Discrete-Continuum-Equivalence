# Four delayed scalars, two different quadratic energies and a sharp seven-site witness

This note gives an intrinsic test for the nonhomogeneous disk family of [Theorem DK](singular_extension_disk.md). It has no choice of axes among repeated eigenprobes. The equality in a single supporting inequality forces the Laplacian on their entire polynomial algebra, including when the radial and angular quadratics have different energies.

## 1. A supporting inequality for every smooth pair

Fix a closed connected unweighted Riemannian source and two real centered orthonormal eigenfunctions \(X,Y\) of one positive energy \(\lambda\). Put \(K=e^{-\tau\Delta},\ \eta=e^{-\tau\lambda}\). For centered linear combinations of \(X,Y\) use
\[
 B_n(UV,WH)=\eta^{-2}\,\mathbb E[U(X_0)V(X_1)W(X_{1+n})H(X_{2+n})],
                    \qquad n=1,2,
\]
where the subscripted variables denote the stationary heat trajectory and the arguments are functions on it. This is a bilinear form on formal symmetric quadratic products. On every smooth realization it equals \(\langle UV,K^n WH\rangle\), by moving the two outer heat factors onto the two end letters. Only strictly positive waits have been used. Define
\[
 \begin{aligned}
       F&=X^2+Y^2,\quad Q_0=F-2,\quad Q_1=X^2-Y^2,\quad Q_2=2XY,\\
       U_0(n)&=B_n(F,F)-4,\\
       U_2(n)&=B_n(Q_1,Q_1)+B_n(Q_2,Q_2).
 \end{aligned}                                                     \tag{P1}
\]
These four measured numbers are invariant under orthogonal basis change because \(F\) is invariant and the traceless pair is acted on by an orthogonal two-dimensional matrix. In the subsequent formulas \(U_2\) always refers to the **sum** in (P1).

Assume \(U_j(1)>U_j(2)>0\) for \(j=0,2\), and put
\[
      \lambda_j=-\tau^{-1}\log\!\frac{U_j(2)}{U_j(1)},\qquad
      m_j=\frac{U_j(1)^2}{U_j(2)},\qquad
      \delta=\frac{2\lambda_0+\lambda_2-4\lambda}{3},\qquad
      c_j=\lambda_j-\delta .
\]
The symbols \(\lambda_0,\lambda_2\) describe the trace and traceless quadratic channels, not indices in the ordered full spectrum.

**Theorem DQ.** If \(\delta>0\), every smooth realization satisfies
\[
                           \delta(2m_0+m_2)\le8 c_0.             \tag{P2}
\]
Equality holds if and only if \(\Delta Q_0=\lambda_0 Q_0\) and both \(\Delta Q_i=\lambda_2 Q_i\) for \(i=1,2\). In that case the tuple and every polynomial in it have the complete smooth word law of the disk with parameters
\[
             a=\frac{\lambda_0+\lambda_2}{4}-\lambda,\qquad
             k=\frac{\lambda_0}{2a}-2,\qquad
             \sigma=\frac{\lambda_2-\lambda_0}{4a}.              \tag{P3}
\]
In particular \(a>0,\ k\) is a positive integer, and \(\sigma>-1\). If the whole cutoff through the first positive level consists of the unit and this pair, then \(\sigma<k+3\). Conversely for four scalars satisfying the strict input tests and equality in (P2), with a complete first pair required, the following are necessary and sufficient for a smooth target in dimension \(D\):
\[
 \begin{gathered}
 a>0,\qquad k\in\mathbb N_{>0},\qquad -1<\sigma<k+3,\qquad
                         D\ge\max(3,k+1),\\
          m_0=\frac{4k}{k+4},\qquad
          m_2=\frac{8(k+2)}{k+4}.                               \tag{P4}
 \end{gathered}
\]
All measured parameters in this test are extracted from (P1) and the band action. In particular agreement on just those scalars forces the same conclusion against arbitrary smooth competitors. To assert equality of the **whole** positive-gap law for a separate chain, its other words still need comparison.

**Proof.** Let \(\rho_0\) be the spectral measure of \(Q_0\) for \(\Delta\), and \(\rho_2\) the sum for \(Q_1,Q_2\). Write \(V_j=\int d\rho_j,\ E_j=\int x\,d\rho_j\). Then \(U_j(n)=\int e^{-n\tau x}d\rho_j(x)\) and
\[
                     V_2=V_0+4,\qquad 2E_0+E_2=4\lambda V_2 .    \tag{P5}
\]
Indeed \(Q_1^2+Q_2^2=F^2\), and \(\int F=2\). For \(g=X\cos t+Y\sin t\), integration by parts against \(g^3\) gives \(\langle g^2,\Delta g^2\rangle=(4\lambda/3)\int g^4\). Average in \(t\) over the circle. The left side is \(E_0/4+E_2/8\) by \(2g^2=F+Q_1\cos2t+Q_2\sin2t\), and the right side equals \((4\lambda/3)(3/8)V_2\). This proves (P5).

For \(u=e^{-\tau(x-\lambda_j)}\) the inequality
\[
       (x-c_j)-(2\delta+\tau^{-1})u+(\delta+\tau^{-1})u^2
                        \ge(\delta+\tau^{-1})(1-u)^2
\]
follows by subtracting the right-hand side, leaving \((u-1-\log u)/\tau\ge0\). Both \(\int u\,d\rho_j\) and \(\int u^2\,d\rho_j\) equal \(m_j\). Integration therefore gives
\[
                 E_j-c_j V_j-\delta m_j
                    \ge(\delta+\tau^{-1})\int(1-u)^2\,d\rho_j.
\]
Sum with weights \(2,1\), use \(2c_0+c_2=4\lambda\) and (P5), and obtain (P2). Equality requires each spectral measure to be supported at its indicated single energy. Both components of the positive sum \(\rho_2\) then have the same property. The stated eigen-equations are sufficient for equality by (P5). This argument retains the full coupling between the trace and traceless parts, even when their energies coincide.

Write \(Z=(X,Y)^{\mathsf T}\). Polarization of the quadratic equations and the product rule now give the pointwise matrix
\[
       \big(\langle dZ_i,dZ_j\rangle\big)_{ij}
       =(\lambda-\lambda_2/2)ZZ^{\mathsf T}
                        +\big(\lambda_0/2+(\lambda_2-\lambda_0)F/4\big) I .
                                                                  \tag{P6}
\]
Thus \(|dF|^2=4F(\lambda_0/2-a F)\), with \(a\) as in (P3). Since \(F\) is nonconstant by \(U_0(1)>0\) and has mean two, its maximum is positive and exceeds two. Evaluating at a maximum gives \(a>0,\ \max F=\lambda_0/(2a)=k+2\), so \(k>0\). At that level (P6) has nonnegative tangential entry \(a(k+2)(1+\sigma)\), forcing \(\sigma\ge-1\).

Rescale the tuple to \(x=Z/\sqrt{k+2}\). Equation (P6) is exactly \(a C(x)\) from (D1), and \(\lambda=a(k+1+\sigma)\). Hence by the chain rule the Laplacian acts on all polynomials by (D1). The law is determined without an assumed disk image. Indeed \(|x|\le1\), and every nonconstant orthogonal disk polynomial of (D3) has strictly positive energy for \(k>0,\ \sigma\ge-1\). Its integral on the candidate manifold is zero by integration of the equation. Since these polynomials and the constant span the polynomial algebra, the joint law agrees with \(\mu\) on the disk by uniform polynomial approximation. The image is the full disk by compactness and full support of both volumes. All words on the affine band now follow by applying the finite polynomial heat action successively. This also fixes simultaneous products on the smooth side.

The lower-dimensional and singular obstructions of [DK, Section 4](singular_extension_disk.md) apply. In particular \(\sigma=-1\) is ruled out and \(k\) must be integral. For the complete first pair \(\lambda_0>\lambda\), since \(Q_0\) is nonzero and orthogonal to the first pair by the disk law. This is \(\sigma<k+3\). The moments of \(r^2\) give the values in (P4) using
\[
          V_2=\int F^2=(k+2)^2\frac8{(k+2)(k+4)},\qquad
                                   V_0=V_2-4 .
\]
Conversely those conditions give the smooth models of DK, with the correct complete band and quadratic channels. A single-energy measure with the computed mass has exactly the input values in (P1) by the definitions of \(m_j,\lambda_j\). This proves DQ. \(\square\)

## 2. The constant-radius case

If \(U_0(1)=0\) in a smooth realization then \(Q_0=0\) by heat injectivity. The complex function \(z=(X+iY)/\sqrt2\) has modulus one. On a local branch \(z=e^{i\theta}\), the eigen-equation gives \(|d\theta|^2=\lambda\) and \(\Delta\theta=0\) by comparing real and imaginary parts. Therefore \(\Delta z^m=m^2\lambda z^m\) for every integer \(m\), and integration gives uniform circular law by Fourier uniqueness. This determines the whole word law of the flat phase pair. The circle itself gives smooth minimum one, with all higher dimensions by small flat factors, and the lattice minimum is two by [D](../dimensions_20261227/duality_max.md) and [C6](../reconstruction_20261226/dimension_count_flat.md). The rank drop from the disk is thus itself detected by one fourth combination. No assertion about smooth equality cases with \(\delta\le0\) is made in this note.

## 3. Seven sites suffice for five observations and are necessary

Take the first-pair regime \(-1\le\sigma<k+3,\ k>0\). For every fixed \(\tau>0\) choose \(a>0\) sufficiently large that
\[
                         \eta=e^{-\tau\lambda}<
                               \big(8+(k+4)/k\big)^{-1}.
\]
Place a center and six equally spaced points of a circle of squared radius \(4/(k+4)\) in the auxiliary value disk. Give the circle total probability \((k+4)/(2(k+2))\), equally split, and the center the remainder. These are a positive cubature exact on all polynomials through degree five. Indeed the only angular Fourier weight divisible by six in that range is zero. The remaining radial powers are \(1,r^2,r^4\), and their means match by the displayed radius and mass. Assign the seven outcomes to any seven consecutive points of a line of the prescribed separation. The auxiliary disk is used to specify values and weights, independently of the physical positions.

For outcomes \(x,y\) of masses \(w_x,w_y\) let \(X,Y,Q_i\) have the values from Section 1 and let \(m_j\) have the values of (P4). Define
\[
 \begin{aligned}
 P(x,y)=w_y\Big[1&+\eta\big(X(x)X(y)+Y(x)Y(y)\big)\\
              &+e^{-\tau\lambda_0}\frac{Q_0(x)Q_0(y)}{m_0}\\
              &+2e^{-\tau\lambda_2}
                    \frac{Q_1(x)Q_1(y)+Q_2(x)Q_2(y)}{m_2}\Big] .
 \end{aligned}                                                    \tag{P7}
\]
Cubature makes the six constant, linear and normalized quadratic functions an orthonormal family, since products through degree four integrate exactly. The two traceless terms each have norm squared \(m_2/2\) before normalization by angular symmetry. Formula (P7) is therefore reversible, fixes one, has positive semidefinite spectrum and has precisely the complete first band stipulated. It kills the remaining direction. Every entry is strictly positive. In fact \(F\le4(k+2)/(k+4)<4\), \(\|Q_0\|_\infty^2/m_0\le(k+4)/k\), and \(2F^2/m_2\le4(k+2)/(k+4)<4\) at the nodes. The total correction in the bracket has magnitude at most \(\eta(8+(k+4)/k)\).

All affine words with at most five insertions and arbitrary positive gaps agree exactly with (D1). Indeed the multiplication matrices compressed to degree at most two agree by degree-five cubature. Every degree path from zero back to zero with at most five affine marks stays within those degrees by (D4). On the finite model the remaining direction is killed at every positive gap. At six equal marks \(X\) and unit waits, an additional smooth path \(0,1,2,3,2,1,0\) contributes strictly positively. The ascending half has nonzero top coefficient by its all-\(z\) path to angular weight three, and the descending half is its adjoint across the positive middle heat. Thus the finite record already forces the dimension conclusions in DQ, while its full continuation differs.

To see optimality among arbitrary reversible finite comparisons through order five, form all propagated columns of lengths zero through two. Their smooth span is the six-dimensional degree-at-most-two space. Their Gram matrix is measured by words of length at most four, with a positive central gap. Thus any matching discrete model has at least six positive atoms. If it has exactly six, the induced isometry on this column space is onto. Inserting one letter at the junction of two columns tests its compressed multiplication matrix through order five, using positive waits on both sides when both columns are nonempty. Consequently the two compressed coordinate multipliers must commute, by actual pointwise commutation on the six sites.

This is impossible. After complexification let \(P_2\) project onto the polynomials of degree at most two on the disk. On \(z^2\), \(P_2M_z\) is zero, whereas \(P_2M_{\bar z} z^2\) is a strictly positive multiple of \(z\), since its coefficient there is \(\int |z|^4/\int |z|^2\). Applying \(P_2M_z\) afterwards gives a nonzero multiple of \(z^2\). This contradicts commutation and proves the seven-site minimum for the stated five-observation examples.

In particular \(k=3,\ \sigma=-1/2,\ \eta=1/16\) gives one seven-site line witness for smooth minimum four through five observations, on a family whose full positive-gap comparison requires microscopic dimension three. The lower count of seven uses the full ordered words through five, not just the four scalar summaries in (P1).
