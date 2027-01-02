# Local Laplacians with placement dimensions four and infinity

The distinction in [realization §5](realization.md) occurs for two **ordinary Laplace–Beltrami operators** on the same closed four-manifold. They can be arbitrarily close among real analytic homogeneous metrics. They have the same normalized probability volume, the same full measured band, identical heat action there, and identical propagated subspaces from the constant at every depth. A remote one-mark test rules out every finite-dimensional concentrated placement for one metric. The other has minimum four. The narrower two-energies-per-shell construction of [realization2 §3](realization2.md) has a genuine locality obstruction on round spheres, proved below.

## RF1. A common-input bound

Use the mixed-time, bounded-mark, common stationary law and concentration hypotheses of [realization §§1–2](realization.md), and \(\mathcal W_m,V\) from [realization2](realization2.md). For any finite collection of contractions \(A_i\in\mathcal W_m\) with pairwise orthogonal ranges,
\[
                  \left\|\sum_i A_i^*A_i\right\|\le V(2m+2).
                                                               \tag{RF1}
\]
Indeed the proof of (RZ3) applies to the actual maximal quadratic form of this sum. Both block arrays \([A_i^*A_j]\) and \([A_j^*A_i]\) are block diagonal contractions. Take a unit maximizing vector, prepare it at the two outer ends by cyclicity, approximate the \(A_i\) by signed measured lists of at most \(m+1\) steps, and apply the alternating trace and norm estimates there. If the initial norm is \(t\), these estimates give \(t-\epsilon\le(1+\epsilon)V(2m+2)\) after taking roots, with the outer preparations fixed. Let \(\epsilon\) decrease to zero. In particular arbitrarily many isometries on the **same** subspace with orthogonal outputs are forbidden at fixed word length, irrespective of the dimension of that subspace.

## RF2. The four-manifold

Take \(M=S^3\times S^1\), with the group structure of unit quaternions times the period-\(2\pi\) circle. Use a left-invariant frame \(X_1,X_2,X_3\) orthonormal on the unit round sphere with \([X_1,X_2]=2X_3\) and its cyclic variants. Put \(J_i=-\mathrm i X_i,\ D=-\mathrm i\partial_t,\ C=\sum_i J_i^2\). We complexify for the calculation. All the differential operators and all measured tests below act on real functions. Compare
\[
 \begin{aligned}
   L_{\rm prod}&=(1+b/3)C+\tau D^2,\\
   L_{\rm mix}&=C+bJ_3^2+\tau D^2+2cJ_1D .
 \end{aligned}                                                   \tag{RF2}
\]
Choose algebraically independent real \(b,\tau,c\) with \(0<b,c<1/20,\ 3<\tau<3+1/20\). This choice is available in every smaller open box, by avoiding countably many polynomial zero sets. Both cometrics are constant positive matrices in the given frame, hence define real analytic left-invariant metrics. The left-invariant fields have zero divergence for normalized Haar measure because right translations preserve Haar measure on the compact group. Both Riemannian probability volumes are precisely this Haar measure and the two displayed operators are their nonnegative Laplace–Beltrami operators. No drift from a choice of density or smoothing perturbation is used. Taking \(b,c\) small makes the two metrics arbitrarily close in every fixed smooth norm.

Both operators preserve the blocks \(\mathcal H_l(S^3)e^{\mathrm i kt}\) of round harmonic degree \(l\) and circle index \(k\). This follows since the fields generate round isometries and commute with the circle action. Here \(C=l(l+2)\). On the degree-one coordinate functions \(J_i^2=1\), since multiplication by the corresponding imaginary quaternion squares to minus the identity. Thus the complete band through energy four for either operator consists of the constant, the four sphere coordinates of energy \(3+b\), and \(\cos t,\sin t\) of energy \(\tau\). There are no additional functions, since
\[
   L_{\rm mix}\ge (1-c)(C+\tau D^2)
\]
as forms, and the next product blocks start at energy at least six before the factor. In particular the heat steps agree throughout this separating band.

The propagated span from the unit after at most \(m\) marks for either experiment is exactly
\[
        \bigoplus_{l+|k|\le m} \mathcal H_l(S^3)e^{\mathrm i kt} .
                                                               \tag{RF3}
\]
Multiplication moves either degree or circle index by at most one, and the intervening heat steps preserve the blocks. Conversely the coordinate monomials and the products of circle characters generate the indicated blocks in that degree bound, using the identity as strong limit of signed positive-time gaps. The real dimension is of order \(m^4\), since \(\dim\mathcal H_l(S^3)=(l+1)^2\). The constant-root bound gives minimum at least four for each source. For \(L_{\rm prod}\) the sphere and circle product construction of [January §11](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) gives the full directed band in four dimensions, so its minimum is exactly four for both placement notions.

## RF3. A single observation sees arbitrarily many orthogonal outputs

Here are explicit representation details. On \(\mathcal H_l(S^3)\), the operators \(J_i\) have \(l+1\) identical blocks of size \(l+1\). In each, \(J_3\) is diagonal with entries \(l,l-2,\ldots,-l\). The matrix of \(J_1\) is real symmetric tridiagonal with zero diagonal and positive off-diagonal entries
\[
                         \sqrt{(r+1)(l-r)},\quad 0\le r<l .
\]
For a direct verification, \([J_1,J_2]=-2\mathrm iJ_3\) and cyclically. Thus \(J_1+\mathrm i J_2\) lowers a \(J_3\) weight \(s\) by two and has squared norm factor \(l(l+2)-s(s-2)\) there, while its adjoint raises with squared factor \(l(l+2)-s(s+2)\). A maximal weight is annihilated by raising, hence equals \(l\) since \(|s|\le\sqrt{l(l+2)}\). Repeated normalized lowering gives the indicated chain, whose invariant orthogonal complement admits the same procedure. The multiplicity follows by dimension. Complexification leaves the norm and rank of every real operator unchanged.

Take \(l=2p\), and the source energy
\[
                         e_l=l(l+2)
\]
of \(L_{\rm mix}\). Its entire eigenspace lies in the block \((l,0)\) and consists of weight \(s=0\), one line in each copy. Indeed at \(c=0\) any competing block \((l',k')\ne(l,0)\) would require
\[
        l'(l'+2)+b s'^2+\tau k'^2=l(l+2),
\]
which is excluded by independence of \(b,\tau\). Therefore the characteristic determinant at \(e_l\) of each such block is a nonzero polynomial in the parameters, with algebraic coefficients, so it still cannot vanish at the chosen independent triple. Within \((l,0)\) the assertion is immediate.

On the circle-one block of the same degree each copy has matrix
\[
                  H_+=l(l+2)I+\tau I+bJ_3^2+2cJ_1 .
\]
The circle-minus-one matrix \(H_-\) is conjugate by the diagonal signs \((-1)^r\). The matrix \(H_+\) commutes with weight reversal. On its symmetric subspace take the central weight vector \(u\) followed by the normalized sums of opposite weights, in increasing absolute weight. There the matrix is tridiagonal with every neighboring entry nonzero, the first coupling acquiring a factor \(\sqrt2\). The powers \(u,H_+u,\ldots,H_+^p u\) are independent by their successive outermost nonzero coordinates. Thus \(u\) projects nontrivially onto \(p+1\) distinct eigenspaces with energies \(f_0,\ldots,f_p\). The same squared projection lengths hold for \(H_-\) since the diagonal signs preserve the central line.

Write \(B_j=P_{f_j}M_{\cos t}P_{e_l}\) for the real one-mark tests. In each source copy multiplication by the cosine sends \(u\) to half of \(u\) in each circle block. The target projections preserve both blocks and act identically on every copy, even if unrelated blocks share a target energy. Hence for strictly positive \(\beta_j\),
\[
                  B_j^*B_j=\beta_j P_{e_l},\qquad
         \beta_j=\tfrac12\|\Pi_{f_j}(H_+)u\|^2 .
\]
Apply (RF1) to \(A_j=B_j/\sqrt{\beta_j}\). Their ranges are orthogonal and the left side is \(p+1\), whereas \(V(4)\) is fixed. Letting \(p\to\infty\) excludes every concentrated finite-dimensional placement and therefore the full directed band in any finite dimension. The original estimate (RZ3) alone would divide by source multiplicity \(l+1\) and would not yield this contradiction from these tests.

The obstruction is sensitive to exact spectral resolution at unrestricted positive mixed times. Some of the \(\beta_j\) may be tiny. The argument gives neither a common noise threshold nor a conclusion for arbitrary unconcentrated hidden laws.

**A one-parameter jump at the product metric.** In fact \(L_{\rm mix}\) itself has minimum four at \(c=0\). This also holds for \(b=0\) with the indicated small \(c\). In either case choose the distinguished axis \(J_3\) or \(J_1\), respectively, and simultaneously diagonalize the commuting opposite-side rotation around the same axis. At fixed \(l\) every pair of weights \(s,t'\in\{-l,-l+2,\ldots,l\}\) occurs once. Indeed the two commuting sets of angular momenta have the same round Casimir, and the highest-weight space for the first action has dimension \(l+1\). The opposite action there is a single full chain by the preceding calculation. Lowering by the first action transports it to every weight. The sphere coordinates are linear combinations of joint degree-one weight functions, so multiplication changes each weight by one in absolute displacement, by the product rule. Include the circle label \(k\). Pair complex conjugates to obtain a real eigenbasis with bounded label multiplicities at \((l,|s|,|t'|,|k|)\) and uniformly bounded displacement on every mark edge. The upper construction of [realization §4](realization.md) applies. Thus at fixed independent \(b,\tau\) the same measured band is realizable in four dimensions at \(c=0\) and in no finite dimension for all sufficiently small nonzero \(c\) except possibly a countable set. The exceptional set follows from the countably many characteristic determinants in RF3.

## RF4. Why two energies per round harmonic degree cannot be implemented locally

**Proposition.** On the unit round \(S^d\), \(d\ge2\), let \(L\) be a smooth real self-adjoint elliptic second-order differential Markov generator in the nonnegative sign convention, preserving every full round harmonic degree. Either \(L\) is a positive scalar multiple of the round Laplacian in this convention, or the number of distinct eigenvalues within degree \(l\) is at least \(c_0\sqrt l\) for every sufficiently large \(l\).

For self-adjointness one may use round probability or any smooth positive invariant density. In the latter case invariance forces the round probability: \(L\) is invertible on each positive degree by the strong maximum principle, so invariance kills every nonconstant round harmonic. Density of harmonic polynomials determines the measure.

Let \(a(x,\xi)\) be the quadratic principal symbol. Because \(L\) preserves degrees, it commutes with the round Laplacian on finite harmonic sums and hence on smooth functions by smooth spectral approximation. The third-order coefficient of their commutator gives \(\{a,|\xi|^2\}=0\) by the product rule for differential operators. In particular \(a\) is constant along round unit-speed geodesics with the cotangent vector transported along the orbit. If \(a\) is constant on the entire unit cosphere, subtract the corresponding multiple of the round Laplacian. The remainder is a real self-adjoint operator of order at most one and annihilates constants. Its first-order term vanishes by formal adjunction and so does the remaining multiplication.

Otherwise the range of \(a\) on the connected unit cosphere contains a fixed interval of positive length. For any orthonormal pair \(u,v\) in \(\mathbb R^{d+1}\), put
\[
        z(x)=\langle u,x\rangle+\mathrm i\langle v,x\rangle,\quad
        h_l=z^l,\qquad A=a(u,v^\flat).
\]
Here \(v\) is a unit tangent at \(u\). The polynomial is harmonic since the complex coefficient vector is isotropic for the bilinear Euclidean form. On the great circle \(|z|=1\), \(dz/z\) equals \(\mathrm i\) times the unit cotangent along the circle. Consequently \(-a(x,dz)-A z^2\) vanishes on that circle by geodesic invariance, with the quadratic form extended complex bilinearly. Its modulus is at most \(C\sqrt{1-|z|^2}\) everywhere by smoothness, uniformly over frames. The product rule yields
\[
     l^{-2}Lh_l
         = l^{-1}z^{l-1}Lz-(1-1/l)z^{l-2}a(x,dz).
\]
For round probability \(s=|z|^2\) has density proportional to \((1-s)^{(d-3)/2}\) on \((0,1)\), by polar integration in the coordinate plane and its orthogonal complement. Integrating the squared error by the beta integral gives
\[
                 \|(l^{-2}L-A)h_l\|_2\le C l^{-1/2}\|h_l\|_2 ,
\]
since \(\int s^{l-2}(1-s)/\int s^l=O(l^{-1})\) with respect to that distribution and the neighboring power integrals are comparable. Each value \(A\) of the interval is therefore within \(Cl^{-1/2}\) of the rescaled spectrum *in that same degree*. Covering the interval proves the claim.

Thus the precise bounded splitting per round shell in [realization2 §3](realization2.md) cannot arise from such a local generator. RF2–RF3 give a related placement obstruction by a different mechanism. Their one-step number of reachable energies is unbounded. The question whether a local elliptic source can have uniformly polynomial \(D(m)\) and nevertheless fail finite placement is left open here.

## RF5. Frame proof audit

I checked the short-product estimates, positive-frame reduction, thinning and doubled-shell example of [realization2](realization2.md). The input subspace for (F3) is \(\operatorname{ran}A^*\), so the Hilbert–Schmidt array bound of [RS2](review-realization.md) applies without assigning a single input energy. In the upper bound a nonzero terminal range need only meet \(U_w\) in one vector, because \(B_w\ge cP_{U_w}\) then contributes at least \(c\) to the trace against the whole range projection. Thinning a redundant frame before grouping preserves all zero matrix entries. In (C16) the sign coordinates represent abstract frame labels. Their orthogonality is independent of the continuum Gram matrix. The latter occurs in the high blank as \(D_sG\), where \(G\) commutes with every diagonal heat factor, so the extra \(G\) in \(Q_s\mathsf L Q_t\) preserves symmetry in \(s,t\). In the nonlocal construction the two injective target projections act on the same propagated span and their two images are orthogonal, yielding the claimed doubling. No gap was found in these parts. This audit does not independently rederive the unconcentrated escape estimates of §4.
