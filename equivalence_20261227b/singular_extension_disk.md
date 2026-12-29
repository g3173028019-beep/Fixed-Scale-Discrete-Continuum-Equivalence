# A disk with nonconstant curvature and a sharp rank-two comparison

This gives a continuous nonproduct family of cohomogeneity-two records. The regular quotient metric can have Gaussian curvature of both signs. The family includes exact examples whose least smooth dimension is four and whose least separated placement dimension is three. Its differential rank is two on a disk and drops at the boundary. The two angular and radial parts of the quadratic data need not have the same heat multiplier.

## 1. The record and dimension theorem

Fix \(a>0,\ k>0,\ \sigma\ge-1\), a heat time \(\tau>0\) and a prescribed microscopic separation \(a_{\rm site}>0\). On the closed unit disk in \(\mathbb R^2\) write \(x=(x_1,x_2)^{\mathsf T}\), \(z=x_1+i x_2,\ r=|x|,\ Jx=(-x_2,x_1)^{\mathsf T}\), and take
\[
 \begin{aligned}
     d\mu&=\frac{k}{2\pi}(1-r^2)^{k/2-1}\,dx_1\,dx_2,\\
     C(x)&=I-xx^{\mathsf T}+\sigma(Jx)(Jx)^{\mathsf T},\\
     L&=a\big((k+1+\sigma)x\cdot\nabla-C(x):D^2\big).
 \end{aligned}                                                   \tag{D1}
\]
Define \(L\) first on polynomials, with its self-adjoint closure proved below. The specified data are the complete spectral band through \(\Lambda\ge a(k+1+\sigma)\), the unit and all stationary words of the band at positive integer multiples of \(\tau\). Equality uses one unital band isometry and allows no pointwise identification. A model has the complete cutoff if its entire spectral subspace through that heat threshold is the identified band.

**Theorem DK.** For every such record the least separated Euclidean placement dimension for a countably atomic reversible comparison with positive masses, bounded probes and bounded jumps is exactly **three**. The upper construction is positive semidefinite on the entire prescribed lattice, containing every nearest-neighbor pair. A separate uniform support-ball envelope \(C(1+R)^2 L_0(1+R)\), for finite nondecreasing \(L_0\ge1\), is possible exactly when \(\sum_{j\ge0}1/L_0(2^j)<\infty\).

The possible dimensions of a closed connected unweighted smooth Riemannian realization are precisely
\[
       \sigma>-1,\qquad k\in\mathbb N_{>0},\qquad
                        D\ge\max\{3,k+1\}.                        \tag{D2}
\]
In particular in dimension four the parameters are exactly \(k=1,2,3,\ \sigma>-1\). The minimum pair is \((3,4)\) for \(k=3,\ \sigma>-1\). At \(\sigma=-1\) no smooth dimension works even though the atomic threshold is unchanged.

At \(k=3\) and the minimum \(D=4\), [the topology and volume theorem](singular_extension_topology.md) identifies the standard smooth sphere, the projection up to diffeomorphism and the total volume, while proving that the record admits uncountably many nonisometric metrics. For extensions to products with an unrestricted factor see [DP](singular_extension_product.md).

When \(-1\le\sigma<k+3\), the band through \(\lambda=a(k+1+\sigma)\) is precisely the unit and the two first eigenprobes \(X=\sqrt{k+2}\,x_1,\ Y=\sqrt{k+2}\,x_2\). The parameters and the whole smooth law in this case are forced by the restricted step and just **four scalars** from delayed fourth tensors, invariant under arbitrary orthonormal changes of \(X,Y\). The test and its scope are proved in [the recognition note](singular_extension_test.md). In particular the parameters in (D1) are recovered. They are not extra correspondence data required of a comparison.

## 2. Polynomial eigenvectors, multiplication and a strictly positive kernel

The radial and tangential eigenvalues of \(C\) are respectively \(1-r^2\) and \(1+\sigma r^2\). Writing \(\rho\) for the density, differentiation gives
\[
                         \operatorname{div}(\rho C)
                               =-(k+1+\sigma)\rho x .
\]
Truncate at radius \(1-\epsilon\). The boundary flux in integration by parts for fixed polynomials is \(O(\epsilon^{k/2})\) by the radial eigenvalue. Thus \(L\) is symmetric and nonnegative. Equivalently with \(\partial_\theta=Jx\cdot\nabla\) it is
\[
           a\big((k+1)x\cdot\nabla-(I-xx^{\mathsf T}):D^2
                                                     -\sigma\partial_\theta^2\big).
\]
The polynomials through total degree \(m\) are invariant and so is the orthogonal difference from the preceding degree. On that difference the leading part is an isomorphism to the homogeneous polynomials of degree \(m\). It commutes with rotations. Consequently there is an orthonormal complex basis \(\phi_{m,n}\), where \(m\ge0,\ -m\le n\le m,\ m-n\) is even, with leading part a positive multiple of \(z^{(m+n)/2}\bar z^{(m-n)/2}\) and angular weight \(n\). Orthogonality follows from the degree differences and rotation characters. These basis vectors have energies
\[
                          E_{m,n}=a\big(m(m+k)+\sigma n^2\big).    \tag{D3}
\]
Indeed this is the leading homogeneous action and the differences are invariant. Density of polynomials on the compact disk gives the full eigenbasis and the unique self-adjoint closure. The constant eigenfunction is simple, and \(E_{m,n}\ge a k m\) for \(m\ge0\). If \(\sigma<0\) the minimum at fixed \(m\) is \(a((1+\sigma)m^2+km)\), strictly increasing. If \(\sigma\ge0\) the energy on \(m\ge2\) is at least \(2a(k+2)\). These facts prove the first-band range in the theorem. The normalization of \(X,Y\) follows from the uniform angle and the density of \(r^2\), which is the beta law with parameters \(1,k/2\).

The multipliers \(z,\bar z\) have the exact selection rule
\[
         (m,n)\longrightarrow (m\pm1,n+1),\qquad
         (m,n)\longrightarrow (m\pm1,n-1)                       \tag{D4}
\]
respectively, omitting inadmissible indices. Degree changes by at most one by orthogonality in both orders. Parity and angular covariance give the remainder. Each upward edge is nonzero, since the leading homogeneous term of the appropriate product is nonzero. A product of degree at most \(m\) in the two coordinates lies in the span of positive-gap half words of length at most \(m\), by induction since heat acts invertibly on the finite degree spaces. In particular the entire disk space is reached.

For the kernel estimates, a unit \(L^2(\mu)\) polynomial of degree at most \(m\) has supremum bounded by a polynomial in \(1+m\), even when \(k\) is nonintegral. Let \(S\) be its maximum modulus and \(x_*\) a maximizer. Along each segment from \(x_*\) to a point of the disk of radius \(1/2\), use the segment parameter \(t\in[0,1]\). The polynomial on this segment has derivative bounded by \(C(1+m)^3S\). To see this expand in Chebyshev polynomials on the rescaled interval. The coefficients are at most \(2S\) by cosine integration and \(\|T_j'\|_\infty\le j^2\) by \(|\sin j\theta|\le j|\sin\theta|\). At \(t=c(1+m)^{-3}\) with small fixed \(c\), the image of all these segments is a ball of radius \(t/2\), contained in \(r\le1-t/2\), on which the modulus is at least \(S/2\). Its measure is at least a positive constant times \(t^{2+\max(k/2-1,0)}\), proving the bound.

In particular for every \(s>0\),
\[
                   \sum_{m,n}e^{-s E_{m,n}}
                                  \|\phi_{m,n}\|_\infty^2<\infty .
\]
The kernel series is continuous on the closed disk squared and real analytic on the interior in either variable with the other fixed anywhere on the disk. For the latter claim take a small real square strictly inside the disk about the point and expand the polynomials in tensor Chebyshev coordinates on the square. Coefficients are bounded by four times their suprema. Around its center each rescaled complex coordinate admits an analytic inverse cosine with imaginary part below any prescribed \(\epsilon>0\) on a sufficiently small neighborhood. Hence the tensor terms of total degree at most \(m\) cost at most \(e^{\epsilon m}\) there. Taking \(\epsilon<s a k\) gives convergence, including the case \(\sigma=-1\).

For a polynomial minimum on the disk the operator \(-L\) has nonnegative value. In the interior this follows directly from \(C\ge0\). At the boundary one has \(u_r\le0,\ u_{\theta\theta}\ge0\), and
\[
                         -L u/a=(1+\sigma)u_{\theta\theta}-k u_r
                                      \quad (r=1).
\]
For polynomial heat evolution add \(\epsilon(1+s)\) and exclude a first zero to prove positivity preservation. Approximation by squares of polynomials and kernel continuity give nonnegativity of the kernel. Both half-time rows have integral one and are real analytic on the connected interior. Their positive open sets therefore intersect, even for boundary starting points. Composition gives strict positivity of the full-time kernel on the closed product, hence a positive minimum at every fixed time.

Take a real basis by pairing \(n\) and \(-n\). The labels \((m,|n|)\) have multiplicity at most two. Any retained finite band has bounded polynomial degree and its multipliers have bounded changes in both labels by (D4). The strictly positive kernel, uniform summability, compact value space and real bounded-change labels are precisely the inputs of [Theorem D](../dimensions_20261227/duality_max.md). Its conditional cubature and geometric placement proof now applies without any smooth ambient space, just as in [the simplex proof](singular_simplex.md). This gives the upper claim on the lattice at any prescribed separation. The spatial version of [Theorem P](../dimensions_20261227/intrinsic_plane.md) gives the envelope upper assertion by the same inputs.

## 3. A one-time obstruction using alternating angular letters

Except when \(\sigma=0\), the heat is generally not scalar on a polynomial degree. The following argument cancels angular effects without measuring two letters at one instant. It uses no comparison of different heat times.

Set \(K=e^{-\tau L}\). A matching reversible model has a half-word isometry \(U\) and rows \(h_x=U^*(\mathbf1_x/\pi_x)\) with constant coefficient one. Write \(E(B)=\operatorname{span}\{h_x:x\in B\}\). A word of length \(j\) in \(K,M_z K,M_{\bar z}K\) on a row belongs to \(E(B_j(x))\) by the positive-gap adjoint identities. Complexification uses the two real observed coordinates. Only finite balls need be considered for the obstruction.

Take \(2s\) marks alternating \(z,\bar z\) in order of application. Put three heat steps before each and consider a path through indices \((m_i,n_i)\) with heat factors \(b_i=e^{-\tau E_{m_i,n_i}}\), \(0\le i\le2s\). Multiply the coefficient by
\[
                       \prod_{i=1}^{2s-1}(b_{i+1}/b_{i-1}-1).     \tag{D5}
\]
To implement this linear combination, for each factor move one reserved wait from before mark \(i\) to after mark \(i+1\), or subtract the unchanged schedule. At least one wait remains before each mark. The angular weights after two successive marks are unchanged. The radial degree returns after such a pair exactly when the two changes in (D4) are opposite. By strict increase of \(m(m+k)\), the filter therefore leaves precisely the constant-sign degree paths \(m_i=m+\varepsilon i,\ \varepsilon=\pm1\), among existing paths. Their filter factors are nonzero.

Put an additional \(10s\) waits in the even slots \(0,2,\ldots,2s\), with counts \(a_j\) after mark \(2j\). The total word length in letters of the form \(M_f K\) is \(16s\), counting plain \(K\)'s. On a surviving path the extra scalar is
\[
 b_0^{10s}\exp\!\left(-4\tau a\sum_{j=0}^s j^2a_j\right)
       \left(\exp[-2\tau a\varepsilon(2m+k)]\right)^{\sum_{j=0}^s j a_j}.
                                                               \tag{D6}
\]
The middle factor is common to all paths on that schedule and can be removed. The exponent \(\sum j a_j\) takes every integer value from 0 to \(10s^2\). The bases are distinct for different signed starting degrees, since \(k>0\) and their two signs fall on opposite sides of one. Thus on any \(10s^2+1\) signed starting degrees the surviving paths can be retained or suppressed independently by Vandermonde interpolation. At a fixed signed degree this operation acts on all starting angles at once, leaving the path-dependent nonzero weights on the upward paths intact.

Suppose the row at \(x\) meets \(s\) degrees \(m_j\) separated by more than \(4s\). Put \(u_j=m_j+2s\), and test the output on the union of degree windows \([u_j-2s,u_j+2s]\). There are at most \(2s(4s+1)\le10s^2+1\) signed starts that can hit this union on surviving paths. For each \(j\) keep only \((m_j,+)\) in the union. The resulting output there is nonzero at degree \(u_j\), since the full upward action preserves each angular label with nonzero coefficient. Now apply words of another \(s\) steps and project to the union of the windows of radius \(s\). Uncontrolled degrees cannot enter and the contributions of the selected \(j\)'s remain in disjoint smaller windows.

For any nonzero polynomial in one degree space these subsequent words span dimension at least \(\binom{s+2}{2}\). One verification uses the polynomial module argument of [CG, Sections 2–3](../dimensions_20261227/curvature_growth.md). Here one can simply order the monomials \(z^i\bar z^j\) by degree and then by \(i\). On leading terms the heat acts diagonally and nontrivially by (D3) and multiplication raises by the corresponding monomial. Starting from the leading monomial of the given vector, all its shifts of total size through \(s\) occur as distinct leading monomials after padding by the unit, proving independence. We obtain
\[
                       |B_{17s}(x)|\ge s\binom{s+2}{2}.          \tag{D7}
\]

If the envelope in DK held with divergent reciprocal series, arbitrarily large \(j\) would satisfy \(L_0(2^j)\le j^2\). One sufficiently large \(s=\lfloor(2^j-1)/17\rfloor\) on this subsequence excludes (D7) at every center. By maximal separation, each row then meets a uniformly bounded number \(T\) of degrees. This need not bound the number of individual angular frequencies.

The constant can nevertheless be reached in a fixed radius. Take a fixed \(s\) with \(10s^2+1\ge2T\). Interpolate in (D6) on all signed degrees occupied by a given row, retaining only \((0,+)\). The degree-zero coefficient is one, and the same nonzero multiple of \(\phi_{2s,0}\) is obtained from every row. The vector is common even though the interpolating polynomials may vary with the row. This alone suffices for the shared-subspace obstruction of [CA, Section 2](../dimensions_20261227/curvature_general.md), using the preceding polynomial dimension estimate on \(\phi_{2s,0}\). If desired one may return to 1 by reverse alternating letters and the downward interpolation, since the adjoints of the upward edges are nonzero. For clarity, CA counts the common dimension gained in nested disjoint families of balls. Its proof needs a common nonzero vector accessible at a bounded cost, whose word spans grow at least quadratically, and the uniform envelope. All three properties have been checked. It excludes the divergent reciprocal series. Euclidean packing in dimension at most two would give the forbidden envelope with \(L_0=1\), finishing the lattice lower bound.

## 4. Boundary rank and a compulsory hidden mode on a surface

On a smooth competitor the full heat step is injective. Therefore its reached subspace, already reducing the heat, is preserved by the actual multipliers since the product followed by heat is in this subspace. The positive-gap Gram isometry intertwines these multipliers and the reached heat, hence the nonnegative generator by spectral calculus. In particular its two smooth coordinate probes, again called \(x_i\), have the same polynomial law and action (D1). Their range is the whole closed disk by compactness, continuity and full support. Applying the product rule to degree two gives pointwise
\[
       \Delta x_i=a(k+1+\sigma)x_i,\qquad
                            \langle dx_i,dx_j\rangle=a C_{ij}(x).
                                                                 \tag{D8}
\]
At \(\sigma=-1\) both gradients vanish along the preimage of the boundary circle. The critical values of \(x_1\) would then contain the whole interval \([-1,1]\), impossible by Sard's theorem.

Suppose \(\sigma>-1\). For \(u=1-r^2\), equations (D8) give
\[
 \begin{aligned}
          |du|^2&=4a u(1-u),&
            \Delta u&=2a((k+2)u-k),&
            \langle du,dx_j\rangle&=-2a u x_j .
 \end{aligned}
\]
At \(u=0\) the Hessian endomorphism \(S\) satisfies \(S^2=2aS\) and \(\operatorname{tr}S=2ak\). Thus \(k\) is an integer and the normal rank is \(k\). The scalar minimum-set proof in [Theorem I](../dimensions_20261227/intrinsic_scalar.md) applies after centering \(u\) and shows that \(B=\{u=0\}\) is a smooth submanifold of codimension \(k\). Differentiating the last identity shows \(S\nabla x_j=0\) on \(B\). Since the covariance has rank one there, \(B\) must have dimension at least one. This gives \(D\ge k+1\).

It remains to exclude \(D=2,\ k=1\). The map \(x\) is a submersion throughout the preimage of the open disk. At equal dimensions it is a proper local diffeomorphism over that disk, hence a finite covering. The disk is simply connected, so each sheet maps diffeomorphically onto the disk. Its metric is the inverse of \(a C(x)\) in these coordinates. Thus the pushforward density is proportional to
\[
                    (1-r^2)^{-1/2}(1+\sigma r^2)^{-1/2}.
\]
Agreement with (D1) requires \(\sigma=0\).

Each connected component of \(B\) is a circle mapping to the value circle by a covering, by the rank-one tangent assertion. The unit normal bundle of such a component is a two-sheeted cover. At a sufficiently small positive level of \(u\), the nearby parallel circles are exactly the components of this sphere bundle by the normal tube description of the scalar minimum. On each of them \(x/|x|\) has absolute degree one by the disk sheets. This map is homotopic to projection onto the central component followed by its map to the value circle, by tubular contraction. The two absolute degrees in that composition must therefore both equal one. Hence the normal line bundle is two-sided and the two nearby circles belong to distinct disk sheets. Each disk sheet has exactly one such circle at a fixed small level, so connectedness of the surface forces exactly two sheets and one common boundary component.

Give \(\sqrt u\) opposite signs on the two sheets. The resulting function extends smoothly over \(B\) by factoring the double zero in a signed normal coordinate. The scalar identities give its energy \(2a\), by inserting \(u=v^2\) in the product rule and using \(|dv|^2=a(1-v^2)\). The two sheets have equal volume densities, so \(v\) is orthogonal to every function of \(x\). Every measured disk polynomial is the same function of the smooth coordinates under the multiplication isometry. The complete cutoff \(\Lambda\ge2a\) therefore excludes \(v\). This proves the additional dimension restriction.

## 5. Filling the disk and excluding all hidden low modes

For the metric constructions take \(a=1\), with cutoff \(\Lambda/a\) in the original notation. Multiplication of the metric by \(1/a\) restores the original energies. Use
\[
         r=\sin s,\quad 0\le s\le\pi/2,\qquad
         A(s)=\frac{\sin s}{\sqrt{1+\sigma\sin^2s}} .
\]
The regular disk metric determined by \(C^{-1}\) is \(ds^2+A(s)^2d\theta^2\). Its desired probability density in \(s,\theta\) is proportional to \(\sin s\,\cos^{k-1}s\). A construction with exactly this horizontal cometric, with fixed normalized conditional fiber density and density-preserving horizontal transport, has Laplacian (D1) on the basic functions by the coordinate divergence formula. The identity extends through the caps for the smooth coordinate polynomials. The orthogonal polynomial eigenbasis then gives the full basic spectrum and a reducing subspace, since the pushforward measure is precisely the one used in Section 2.

**The case \(k\ge3\).** On the unit sphere in \(\mathbb R^2\oplus\mathbb R^k\) use the decomposition \((\sin s\, e^{i\theta},\cos s\,\zeta)\) with \(\zeta\in S^{k-1}\). Start with the metric
\[
       ds^2+A(s)^2d\theta^2+B(s)^2 g_{S^{k-1}},\qquad
       B(s)=\cos s
          \left(\frac{1+\sigma\sin^2s}{1+\sigma}\right)^{1/(2(k-1))}.
                                                                 \tag{D9}
\]
The collapsing radius at each end is the distance to that end times a smooth even function of value one there, and the surviving radius is smooth positive even. Thus both disk fillings are smooth. In Cartesian coordinates the excess over the Euclidean normal metric is a smooth multiple of the fourth power of the distance times the unit sphere metric, a smooth tensor. The volume condition follows from \(A B^{k-1}=(1+\sigma)^{-1/2}\sin s\,\cos^{k-1}s\). The projection to the open disk is a product there with connected fibers \(S^{k-1}\), and their conditional measures are uniform. Their gaps are at least \((k-1)/(\max B)^2>0\).

Apply the proof of [Lemma DS3](singular_smooth.md) to this disk. The proof uses only a product submersion over the regular interior, fixed basic density and horizontal metric, a common conditional Poincaré inequality, at least two vertical dimensions and a null singular set. In the present case use the Cartesian open disk, its coordinate \(x_1\) for the fast phase and the compact fiber \(S^{k-1}\). The determinant-one vertical cometric changes have compact support in this regular region. They preserve volume and the gradients of both coordinates, hence all the polynomial identities. The energy estimate and compactness argument of DS3 give a single smooth metric whose nonbasic spectrum lies strictly above the prescribed cutoff. This proves existence in dimension \(k+1\).

**The case \(k=2\).** The fiber dimension is one, so the determinant-one argument cannot raise its gap. Instead take \(S^3\subset\mathbb C^2\) and use \(A,B\) of (D9) with the metric
\[
               ds^2+A(s)^2d\theta^2+
                         B(s)^2(d\phi+T\sin^2s\,d\theta)^2 .       \tag{D10}
\]
Here \(T>0\) is a fixed real coefficient to be selected. At \(s=0\), the one-form \(\sin^2s\,d\theta\) extends in the Cartesian coordinates of the first disk. At the opposite end the angular term of the collapsing \(\phi\)-circle is the smooth normal metric with a connection on its oriented plane, since the coefficient \(T\sin^2s\) is smooth even there and the collapsing radius has derivative one in inward distance. This also follows by expanding the cross term using the smooth form \(t^2d\phi\) for normal distance \(t\). Thus (D10) extends smoothly at both ends. Volume is unchanged and horizontal transport translates the conditional circle. The basic Laplacian is still (D1).

To verify the hidden gap, suppose unbounded \(T\)'s admitted nonbasic energies at most the fixed cutoff. The two commuting rotations preserve the metric. Select one normalized Fourier component \(v(s)e^{i l\theta+i m\phi}\) with \(m\ne0\) at such an energy. All radial norms below use the fixed weight \(A B\,ds\) normalized to mass one. Its energy is
\[
       \int\left(|v'|^2+\frac{(l-mT\sin^2s)^2}{A^2}|v|^2
                                      +\frac{m^2}{B^2}|v|^2\right)
                               \frac{A B\,ds}{\int A B\,ds}.      \tag{D11}
\]
The radial amplitudes are precompact in this weighted \(L^2\) space. Indeed their lifts as radial functions to (D9) have bounded \(H^1\) norm by (D11), and Rellich compactness applies there. Each amplitude is smooth on the closed parameter interval by restriction to a fixed meridian, so its radial lift is at least Lipschitz even if its signed endpoint extension would not be even. Along a subsequence they converge to a unit \(v_*\). Yet
\[
                 \|(l/(mT)-\sin^2s)v\|_2
                      \le \frac{\max A\,\sqrt{\Lambda/a}}{|m|T}
                                \longrightarrow0 .
\]
The quotients \(l/(mT)\) are bounded since \(\|v\|=1\). A convergent subsequence would force \(v_*\) to be supported on a single level of \(\sin^2s\), a null set. This contradiction proves the desired gap at one finite choice of \(T\), giving dimension three.

**The case \(k=1\).** Use the double of the disk metric in \(s\), that is \(0\le s\le\pi\) with both \(\theta\)-ends collapsed. Add a circle of radius \(\epsilon\sqrt{1+\sigma\sin^2s}\) with coordinate \(\phi\). Divide by the free isometric involution
\[
                    (s,\theta,\phi)\mapsto(\pi-s,\theta,\phi+\pi).
\]
The two coordinate probes \(\sin s(\cos\theta,\sin\theta)\) descend. The regular region below \(\pi/2\) has the required product density since the two radii have product \(\epsilon\sin s\). The nonbasic functions have zero conditional circle mean, and hence uniform gap at least \(1/(\epsilon^2\max(1,1+\sigma))\) by the circle inequality. Choose \(\epsilon>0\) small enough. This gives dimension three also here.

All constructions allow extra dimensions by a product with a flat torus whose first positive energy is above the cutoff. This proves (D2) and Theorem DK. \(\square\)

## 6. The visible geometry in dimension four

For the first-band records the sum of squares of any orthonormal basis of the entire first eigenspace is \((k+2)r^2\). This function is nonconstant and invariant under every isometry. Thus no smooth realization of that complete first band is homogeneous. In the regular quotient the Gaussian curvature at radius \(r\) is
\[
                a\left(\frac{1}{1+\sigma r^2}
                   +\frac{3\sigma(1-r^2)}{(1+\sigma r^2)^2}\right)
\]
by \(-a A''/A\). It is nonconstant for \(\sigma\ne0\) and changes sign for \(-1<\sigma<-1/3\). For example \(k=3,\ \sigma=-1/2\) gives an exact nonhomogeneous four-dimensional minimum, a regular quotient of variable curvature, and a sharp three-dimensional lattice realization at every fixed positive heat time. Its two centered quadratic energies are \(10a,8a\), whereas the first energy is \(7a/2\). This nonzero splitting is precisely why a scalar action on each degree cannot be assumed.
