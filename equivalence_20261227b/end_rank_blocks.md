# A positive-density obstruction to interlacing bounded spectral blocks

## 1. Result for a measured fifth multiplier

Let \(L\) be the nonnegative Laplacian on a closed connected smooth \(d\)-manifold with probability volume, \(d\ge2\), and let \(f\) be a real normalized positive-energy eigenfunction. Fix \(0<a<b<\infty\), and write
\[
       P_E=\mathbf1_{[aE,bE]}(L),\qquad
       N_E=\operatorname{rank}P_E,\qquad A_E=P_E M_f P_E
                   \quad\text{on }\operatorname{ran}P_E .
\]
Weyl counting gives \(N_E\asymp E^{d/2}\). If the square of \(f\) is cyclic under a single positive heat, the mixed four- and five-insertion records determine the energy projections and \(M_f\) on the entire smooth space by [FM](five_mixed_lower.md). The following tests can therefore be applied without a point identification. A unitary carrying the energy operators themselves must respect their spectral projections. Indeed even one \(e^{-\tau L}\), \(\tau>0\), distinguishes all distinct energies by injectivity of the scalar exponential. Two independent times do not add any freedom for an exact rotation among different energies.

Call \(D_E\) a matrix with at most \(k\) output levels per column if, in some orthonormal eigenbasis of the input shell, \(D_E\phi\) belongs to at most \(k\) distinct output energy spaces for every basis vector \(\phi\). The output levels can depend arbitrarily on \(\phi\) and \(E\). No restriction is placed on their spacing or the magnitudes of the entries. No symmetry of \(D_E\) is required.

**Theorem RB.** On a residual set of smooth metrics on each such manifold, for every \(f\), every fixed \(k\ge1\) and every fixed \(a,b\) as above, there are constants \(c,c'>0\) such that for all sufficiently large real \(E\)
\[
                s_{\lfloor c N_E\rfloor}(A_E-D_E)\ge c'
                         \qquad\text{for every such }D_E .        \tag{B1}
\]
The singular values are in nonincreasing order. The same conclusion holds if the levels per column are replaced by at most \(k\) intervals each of width \(o(\sqrt E)\), provided \(\|D_E\|_{\rm HS}=O(\sqrt{N_E})\). For the shrinking-interval assertion fix a common width bound tending to zero after division by the square root of the energy, and a common Hilbert–Schmidt bound constant. For operators preserving orthogonal spectral blocks consisting of at most \(k\) such intervals each, the norm bound can be removed as explained in Section 4.

Thus even after subtracting a matrix of rank \(o(N_E)\), one cannot approximate the measured multiplier on the shell by these matrices in operator norm with error \(o(1)\). In particular the obstruction applies to arbitrary within-block spectra of at most \(k\) energies per block, without the finite offset list of [FU](focus_rank_upper_fibres.md). The rank loss is of full order \(E^2\) in dimension four. Section 5 gives a separate obstruction allowing the same energy to participate in arbitrarily many overlapping finite blocks for weakly mixing geodesic flows.

All results below restrict proposed constructions. They do **not** give a lower bound of four for arbitrary atomic realizations at the rank-two endpoint. The tested decomposition is an extra condition on how the time actions and the multiplier are to be implemented.

## 2. The finite-dimensional relation and a local test

Set \(h=E^{-1/2}\), \(\mathcal U(t)=e^{-i t h L}\) and \(D(t)=\mathcal U(-t)D_E\mathcal U(t)\) on the shell. These unitaries are analytic tools on the smooth spectral coordinates. Neither additional measured waits nor a unitary dynamics on the atomic model is assumed.

Choose any \(k+1\) real numbers \(t_j\), \(0\le j\le k\). For each input eigenvector \(\phi_\nu\) choose a coefficient vector \(c(\nu)\in\mathbb C^{k+1}\) of Euclidean norm one satisfying
\[
                  \sum_{j=0}^k c_j(\nu)e^{it_j h(\mu-\nu)}=0
\]
on its at most \(k\) output energies \(\mu\). Here and below the index \(\nu\) includes the choice of basis vector in a repeated energy. This is a homogeneous system with more unknowns than equations. Let \(C_j\) be the diagonal matrices with these entries. Then
\[
       \sum_{j=0}^k C_j^* C_j=\sum_{j=0}^k C_j C_j^*=I,\qquad
                      \sum_{j=0}^k D(s+t_j)C_j=0
                                  \quad\text{for every }s .       \tag{B2}
\]
The second identity follows column by column, since translation of all the times contributes a common scalar at each output energy. For the interval version choose one representative energy in each interval instead. If the widths are at most \(\delta_E\sqrt E\), the error in the second identity has Hilbert–Schmidt norm at most
\[
                C_{k,t}\delta_E\|D_E\|_{\rm HS},
\]
uniformly in \(s\), by the elementary Lipschitz bound for each exponential.

For times \(s_i\), \(0\le i\le k\), and a matrix \(T\) on the shell define the stacked operator
\[
     \mathcal Z(T)v=\left(\sum_{j=0}^k
          \mathcal U(-s_i-t_j)\,T\,\mathcal U(s_i+t_j) C_jv
                                      \right)_{i=0}^k .          \tag{B3}
\]
It obeys
\[
   \|\mathcal Z(T)\|\le(k+1)\|T\|,\quad
   \operatorname{rank}\mathcal Z(T)\le(k+1)^2\operatorname{rank} T,
       \quad \|\mathcal Z(T)\|_{\rm HS}\le(k+1)\|T\|_{\rm HS}.
\]
For the norm use Cauchy–Schwarz and the first sum in (B2). For the Hilbert–Schmidt estimate the squared norm of each output component is bounded by \((k+1)\sum_j\|T\mathcal U(s_i+t_j) C_j\|_{\rm HS}^2\), which equals \((k+1)\|T\|_{\rm HS}^2\) by cyclicity and commutation of \(C_j\) with the heat eigenbasis. The rank bound follows by summing the individual ranks.

Let \(p(x,\xi)=|\xi|_g^2\), and write \(\gamma(t)\) for the base projection of the Hamiltonian flow of \(p\) starting at \(x_*,\xi_*\) with \(p(x_*,\xi_*)=(a+b)/2\). This is a geodesic of speed \(2|\xi_*|_g\). Suppose for some sufficiently small fixed times the scalar matrix
\[
                        H_{ij}= f(\gamma(s_i+t_j))
                                     \quad(0\le i,j\le k)       \tag{B4}
\]
is invertible. Here sufficiently small means that locally a graph of constant initial coordinate covectors near \(\xi_*\) evolves into a graph over the base throughout the time interval used. This always holds for some open time interval about zero by the differential equation of the flow and the inverse function theorem.

**Lemma RB1.** Under (B4), there are constants \(\epsilon,c_0>0\), independent of the coefficient matrices \(C_j\) in (B2), such that \(\mathcal Z(A_E)\) has at least \(c_0N_E\) singular values at least \(\epsilon\), for every sufficiently large \(E\).

**Proof.** We first construct \(\asymp h^{-d}\) test vectors \(v_\ell\) in the shell with Bessel bound independent of \(h\), norms at least \(1/2\), and
\[
       \left\|\left(\mathcal U(-s_i-t_j)A_E\mathcal U(s_i+t_j)
                             -H_{ij}I\right)v_\ell\right\|
                                      \le\delta                 \tag{B5}
\]
for a fixed arbitrarily small \(\delta>0\). The constants may depend on \(\delta\).

Take a coordinate box inside \((-\pi,\pi)^d\) about \(x_*\), a smooth compactly supported amplitude \(\chi\) there of unit \(L^2\) norm, and a small open cube \(\Omega\) of covectors around \(\xi_*\). Use the packets
\[
                u_\ell(x)=\chi(x)e^{i\ell\cdot x},
                   \qquad \ell\in\mathbb Z^d,\quad h\ell\in\Omega .
\]
Their number is comparable to \(h^{-d}\). Fourier Parseval in the coordinate box after extension by zero gives a common Bessel inequality \(\sum_\ell|\langle u_\ell,v\rangle|^2\le C_\chi\|v\|^2\), including the fixed smooth volume density in the integrand. Set \(v_\ell=P_Eu_\ell\), retaining this bound. By direct differentiation,
\[
    \|(h^2 L-(a+b)/2)u_\ell\|
          \le \sup_{\operatorname{supp}\chi,\ \xi\in\Omega}
                                |p(x,\xi)-(a+b)/2|+O_\chi(h).
\]
The spectral theorem bounds \(\|(I-P_E)u_\ell\|\) by \(2/(b-a)\) times this quantity. Shrink the two neighborhoods, then take \(h\) small, to make the loss as small as required.

For clarity, the needed short propagation estimate follows directly by solving the local eikonal and transport equations. For the initial phase \(x\cdot\xi\), \(\xi=h\ell\), solve
\[
     \partial_t S+p(x,dS)=0,\qquad
     \partial_t A+2\langle dS,dA\rangle_g-(LS)A=0,\qquad
                                A(0)=\chi .
\]
On the time interval of (B4), the first equation is obtained by following the Hamiltonian trajectories from the initial graph and adding the action integral \(\int (\xi\cdot \dot x-p)\,dt\) to the initial phase. Differentiating this integral in the initial point gives \(d_x S=\xi(t)\), since the interior terms cancel by Hamilton's equations. The second equation is a scalar linear ordinary differential equation along these trajectories. The solution \(A\) has compact support transported from the support of \(\chi\). By taking the neighborhoods small, one chart contains the transported support with an open margin for all the stated times. The phase and amplitude have bounded derivatives of every fixed order there uniformly for \(\xi\) in a smaller closed cube. The sign of \(LS\) above uses \(L=-\operatorname{div}\nabla\).

Extending the packet by zero outside the chart, the residual of \(A e^{i S/h}\) in \(ih\partial_t-h^2L\) is \(-h^2 (LA)e^{iS/h}\). Duhamel's formula and unitarity give an \(O(h)\) error for \(\mathcal U(t)u_\ell\) in norm. Thus \(f\) acts on each propagated packet within any prescribed norm tolerance of \(f(\gamma(t))\), by continuity on the transported support and the smallness of the two initial neighborhoods. Replacing \(u_\ell\) by \(v_\ell\) costs at most \(2\|f\|_\infty\|(I-P_E)u_\ell\|\) in this test. Projecting the output to the same shell cannot increase the error since \(P_E\) commutes with \(\mathcal U(t)\). These choices give (B5) simultaneously on all samples.

Write \(\mathcal Z_i(A_E)\) for component \(i\) of (B3) and let \(\kappa=\sigma_{\min}(H)>0\). By (B5), the vector with entries \(\mathcal Z_i(A_E)^*v_\ell\) differs from the one with entries \(\sum_j H_{ij} C_j^*v_\ell\) by at most \((k+1)^{3/2}\delta\) in the sum norm. The latter vector has norm at least
\[
              \kappa\left(\sum_j\|C_j^*v_\ell\|^2\right)^{1/2}
                                    =\kappa\|v_\ell\|.
\]
Choose \(\delta\) to leave a lower bound \(\kappa/4\). Squaring, summing over all the packets and applying the Bessel bound yields \(\|\mathcal Z(A_E)\|_{\rm HS}^2\ge c_1 h^{-d}\ge c_2 N_E\). Its operator norm is bounded by \((k+1)\|f\|_\infty\). The singular value conclusion follows by comparing the sum of their squares with \(N_E\) times a sufficiently small squared threshold. \(\square\)

## 3. Genericity, necessity along geodesics and proof of RB

For the generic conclusion fix one point \(x_*\), a nonzero tangent vector \(v\), one positive eigenvalue index on its open simple locus, and \(k\). Write \(g(t)=f(\gamma_v(t))\) for the geodesic initially tangent to \(v\). Generically
\[
                       \det(g^{(i+j)}(0))_{i,j=0}^k\ne0 .        \tag{B6}
\]
Here is a jet argument. Use [the local control lemma B](../reconstruction_20261226/curved_review.md) for the simple eigenfunction, at the one point and order \(2k\). It permits arbitrary variations of its jet satisfying the formal equations of \((L-\lambda)\dot f=0\) to the required order, with the eigenvalue derivative zero and with metric variations supported away from the point. Hence the geodesic germ has no first variation. At every order \(j\ge2\) the formal equation determines the trace of the \(j\)-th derivative in terms of lower jets. This trace map is onto since its dual is multiplication by a nonzero quadratic polynomial. The trace-free part may still vary the directional derivative in \(v\) arbitrarily. In an orthonormal frame with first axis \(v/|v|\), the harmonic polynomial \(\operatorname{Re}(x_1+i x_2)^j\) gives a nonzero such variation. The derivative along the geodesic differs from the pure directional derivative by lower-order terms, so order-by-order specification gives all \(2k+1\) scalar derivatives, including order zero.

A finite list of those metric directions therefore makes the scalar jet map locally onto. The determinant is a nonzero polynomial of that jet, as seen by assigning derivative \(k\) the value one and the other entries zero, giving the antidiagonal permutation matrix. This proves density of (B6) and openness on the simple locus. The sign choice of the eigenfunction does not affect nonvanishing. Intersect over the positive indices and positive integers \(k\), using generic simplicity as in [EC](../dimensions_20261227/generic_cyclicity.md). The same residual set works for all \(a,b\), because the initial velocity can be rescaled to the speed in Section 2. This multiplies the determinant by a nonzero scalar.

Take \(s_i=i\tau\), \(t_j=j\tau\) with a sufficiently small positive auxiliary time \(\tau\). Applying the consecutive forward-difference matrices on the left and right to (B4) gives entries \(\Delta_\tau^{i+j}g(0)\). Divide row \(i\) and column \(j\) by \(\tau^i,\tau^j\) respectively. The resulting matrix tends to (B6). It is invertible for small \(\tau\), proving (B4).

For the exact column condition, (B2) gives \(\mathcal Z(D_E)=0\). For the narrow-interval condition the error is \(o(\sqrt{N_E})\) in Hilbert–Schmidt norm. In the latter case \(\mathcal Z(D_E)\) has only \(o(N_E)\) singular values greater than \(\epsilon/2\), with \(\epsilon\) from Lemma RB1. Thus in either case \(\mathcal Z(A_E-D_E)\) has at least \(c_0N_E/2\) singular values at least \(\epsilon/2\) for large \(E\), by intersecting the large singular subspace of the former operator \(\mathcal Z(A_E)\) with the small singular subspace of \(\mathcal Z(D_E)\). If \(A_E-D_E=R+T\), the rank cost for \(R\) under (B3) is at most \((k+1)^2\operatorname{rank} R\), while the operator cost for \(T\) is at most \((k+1)\|T\|\). Taking \(R\) to be the leading singular directions proves (B1) with, for example, \(c<c_0/(2(k+1)^2)\) and \(c'<\epsilon/(2(k+1))\). This proves RB. \(\square\)

There is also a necessary geometric property without genericity. If for some fixed \(k\) and an unbounded sequence of \(E\)'s there are approximations of the stated type up to rank \(o(N_E)\) and operator error \(o(1)\), then **on every complete geodesic the observed function is a trigonometric sum of at most \(k\) complex exponential terms**, with frequencies allowed to depend on the geodesic. Indeed Lemma RB1 excludes every invertible (B4) with all samples in a sufficiently short time interval about any point. Fix a geodesic and a small such interval. On a still smaller open interval the translates \(s\mapsto g(s+t)\) for small positive and negative \(t\) have span of dimension at most \(k\). Otherwise independent functions admit a nonsingular evaluation matrix at a finite list of points, by ordinary row rank of their value vectors. This finite-dimensional span is closed in the topology of smooth convergence on compact subsets and is invariant under differentiation, by taking difference quotients in the translation parameter on its open range. Therefore \(g\) satisfies a constant-coefficient differential equation of order at most \(k\) there, by the characteristic polynomial of differentiation. It is locally analytic. This applies at every point of the complete geodesic. By real analytic continuation its expression on the first interval is valid on the whole line. Boundedness excludes exponentials of nonzero real part and nonconstant polynomial factors. For instance, at the largest real part and largest polynomial power the leading trigonometric sum has nonzero mean square unless all its coefficients vanish. Apply this at both ends. Rescaling the speed preserves the conclusion.

In particular a single spectral output per column already fails for **every nonconstant real** \(f\), since a real bounded single exponential on a complete line must be constant and some geodesic sees the nonzero differential. For a coordinate on a round sphere, two outputs do suffice. Its restriction to each great circle is a sinusoid, and multiplication by the coordinate sends degree \(l\) harmonics into degrees \(l\pm1\), by homogeneous harmonic decomposition. This example also checks that a uniform obstruction to all finite branching cannot hold for all smooth sources.

## 4. What rotations and low-column subtractions can do

Here are consequences of (B1) for attempts to extend [SP](focus_rank_upper_split.md) or [FU](focus_rank_upper_fibres.md).

* If a decomposition into joint heat-reducing blocks has at most \(k\) energies in each block, choose a heat eigenbasis respecting the decomposition. An arbitrary internal matrix preserving each block has at most \(k\) output energies per column. The dimension of an individual energy and the number and order of the blocks are immaterial. There is no offset or comparability condition. A rotation inside the blocks changes neither their energy count nor the conclusion. This applies also to sums of finitely many interlacings with different partitions at a simple spectrum, since each column sees only the union of the finitely many output lists. The same reasoning allows boundedly many neighboring target blocks per source block by increasing \(k\).
* In the interval variant, for a block-preserving matrix with orthogonal reducing blocks each using at most \(k\) intervals of width \(o(\sqrt E)\), one can discard any prior norm bound. If \(A_E=D_E+R_E+T_E\) with \(\operatorname{rank}R_E=o(N_E)\) and \(\|T_E\|=o(1)\), then at most \(\operatorname{rank}R_E\) singular values of \(D_E\) can exceed \(\|f\|_\infty+1\). Clip those singular values separately inside their blocks. This gives a uniformly bounded block-preserving matrix differing by rank \(o(N_E)\), which is impossible by (B1). The same clipping works to prove the uniform positive-fraction formulation by taking a sufficiently small fraction of singular values for the initial correction and halving the admissible fraction.
* A proposed low space \(W_E\) of dimension \(o(N_E)\) may carry arbitrary interactions. Removing both its incoming and outgoing parts changes rank by at most \(2\dim W_E\). These interactions cannot repair a block-preserving high part of the above type. A subspace of a fixed number \(q\) of seed columns and all their two-clock translates through length \(J_E=o(E)\) has this property in dimension four, since it has dimension at most \(q\binom{J_E+2}{2}=o(E^2)\). For a fixed family of smooth seeds, even the span of orthonormal stable outputs obtained with coefficient cost \(e^{o(E^2)}\) has dimension \(o(E^2)\) by [ER](mixed_endpoint_rank.md). In that application choose the ER accuracy parameter larger than the logarithmic coefficient cost but still \(o(E^2)\). Likewise any projected low-column selection with only \(O(E)\) occupied spectral directions on the shell is too small.
* This rules out the FU rank condition on a residual cyclic source even with bounded-size arbitrary energy patterns replacing the finite offset list. For the precise dyadic convention there, nonnegative bounded offsets can move directions across the two endpoints of a shell. Either use the interior interval \([5E/4,7E/4]\) of an aligned large shell or compress to that interval. Its active directions all have base energies in the same original shell and the projected residual still has bounded rank. On the generic simple spectrum the compression of a block matrix still has at most \(k\) output levels per column. The contradiction is with (B1).

For [SP](focus_rank_upper_split.md), a rotation preserving each individual heat action cannot modify the test (SP1), since the spectral projections, the low spectral projection and the intrinsic projected matrix elements all transform together. In the cyclic simple case the norms of the incoming *observed* column contain \(|\langle f^2,\phi_i\rangle|\). On the residual torus class of [MA](lead_mixed.md) in dimension four the canonical columns of its smooth input test alone force at least \(cR\log R\) such coefficients with energies at most \(T=C R\log\log R\) and magnitudes at least \(e^{-T}\) along an unbounded sequence. To check the constants, take \(T\) with coefficient \(C\) greater than the inverse exponent constant of MA by two. Above \(T\) each column costs \(O(e^{-T})\) in norm since its heat time is at least one. At energies through \(T\) discarding coefficients below \(e^{-T}\) costs \(O((1+T)e^{-T})\) by Weyl. Multiplication by the square root of the polynomial column count leaves an operator perturbation smaller than the positive singular threshold. The retained rank must therefore be at least its stable dimension. Deleting any fixed finite low part changes the count by only a constant, and the ratio to \(T\) still diverges. This violates (SP1) even at any one fixed sufficiently large lower cutoff. On intersecting the two residual sets the obstruction to bounded blocks holds at the same metric. The auxiliary smooth test of MA is a way to select the target and does not add an observation to a rank-two comparison.

## 5. Even infinitely many overlapping finite blocks on mixing examples

Column sparsity need not survive an isometric embedding that splits each energy among arbitrarily many different reducing blocks. The following result handles that possibility separately. It suffices to assume simple spectrum and weak mixing of the unit-speed geodesic flow with respect to normalized Liouville measure. In particular this applies on the intersection of the simple cyclic residual set with the open set of strictly negatively curved metrics whenever the latter is nonempty. For the dynamical input, [Liverani, *On Contact Anosov Flows*](https://arxiv.org/abs/math/0303237) gives even exponential correlation decay for compact smooth negatively curved geodesic flows.

Suppose
\[
              D_E=V^*\Big(\bigoplus_\alpha T_\alpha\Big)V,
       \qquad V:\operatorname{ran}P_E\longrightarrow
                                      \bigoplus_\alpha \mathcal K_\alpha
                                                                  \tag{B7}
\]
is an isometric embedding with uniformly bounded \(\|T_\alpha\|\le C\). Suppose each component \(V_\alpha\) is zero on every input energy except at most \(k\) distinct ones, with fixed \(k\). This follows if the auxiliary heat reduces the \(\mathcal K_\alpha\)'s, each uses at most \(k\) visible energy levels, and \(V\) intertwines it. Indeed \(V_\alpha\phi_i\), whenever nonzero, is a heat eigenvector at that multiplier. One may use countably many blocks, split a given input energy into infinitely many copies with arbitrary amplitudes, or use arbitrary additional hidden states in the blocks. An arbitrary measurement on a block is allowed. A uniformly bounded number of block neighbors is allowed as well, with both row and column neighbor counts bounded.

**Theorem RBO.** Under the mixing and simplicity hypotheses, for every nonconstant normalized positive-energy probe \(f\), (B1) holds uniformly over all (B7) with the indicated fixed bounds. Even allowing a rank \(o(N_E)\) error and an operator error tending to zero cannot give the required approximation on an unbounded sequence of shells.

**Proof.** We first derive the relevant spectral spread. Use a full orthonormal eigenbasis and put
\[
  W(t)=e^{-it\sqrt L},\qquad
  F_i(t)=\langle\phi_i,W(-t)M_f W(t) M_f\phi_i\rangle
     =\sum_j |\langle\phi_j,f\phi_i\rangle|^2
                                  e^{it(\sqrt{\lambda_i}-\sqrt{\lambda_j})}.
\]
This uses a different auxiliary propagation from Section 2. For each fixed \(t\), Egorov's theorem makes the observable inside the diagonal pairing an operator of order zero with principal symbol \((f\circ G^t)f\) on the unit cosphere, where \(G^t\) denotes the geodesic flow and the base pullback of \(f\) is understood. Quantum ergodicity gives vanishing mean-square deviation of these diagonal values from
\[
                     C_f(t)=\int (f\circ G^t) f\,d\mu_L .
\]
Here \(\mu_L\) is normalized Liouville measure. For the two standard inputs see [Zelditch, Theorem 9.1](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=194) and [Theorem 9.6(i)](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=198). The fixed-time order-zero assertion is sufficient. Complex observables can be split into self-adjoint real and imaginary parts. The shell version follows from the counting-function version by nonnegativity of squared errors and comparability of shell and cumulative counts. In particular the shell average of \(|F_i(t)|^2\) tends to \(|C_f(t)|^2\).

For each \(T>0\) the triangular kernel with density \((1-|t|/T)_+/T\) has Fourier transform \((\sin(T\xi/2)/(T\xi/2))^2\), nonnegative and one at zero. Therefore
\[
   \sum_j|\langle\phi_j,f\phi_i\rangle|^4
             \le\frac1T\int_{-T}^T(1-|t|/T)|F_i(t)|^2\,dt .
\]
Use the shell average, then the limit in \(E\) for fixed \(T\), by dominated convergence since \(|F_i(t)|\le\|f\|_\infty^2\). Weak mixing and \(\int f=0\) give vanishing time average of \(|C_f(t)|^2\) as \(T\) increases. Thus
\[
      \frac1{N_E}\sum_{i:\lambda_i\in[aE,bE]}
                        \sum_j|\langle\phi_j,f\phi_i\rangle|^4=o(1).
                                                                  \tag{B8}
\]
This derivation controls the concentration of each column on its best entries, even when their energy offsets vary from column to column. There is no simultaneous large-time semiclassical estimate in the proof.

The ordinary squared Hilbert–Schmidt norm of \(A_E\) is at least \(c N_E\). Indeed choose any inner shell \([a'E,b'E]\) with \(a<a'<b'<b\). Its average of \(\|f\phi_i\|^2\) tends to \(\int f^2=1\) by quantum ergodicity for \(M_{f^2}\). For an input in that inner shell the exterior norm after multiplication is \(O(E^{-1/2})\), by
\[
        \|(L-\lambda_i) f\phi_i\|
             =\|[L,M_f]\phi_i\|\le C(1+\sqrt{\lambda_i})
\]
and the energy distance of order \(E\) to the exterior. The inner shell has a positive limiting fraction of the original count.

Put \(v_{\alpha i}=\|V_\alpha\phi_i\|\). Simplicity and the energy count give at most \(k\) nonzero entries per \(\alpha\), and \(\sum_{\alpha,i} v_{\alpha i}^2=N_E\). Thus
\[
           \sum_{i,j}|(D_E)_{ij}|
              \le C\sum_\alpha\left(\sum_i v_{\alpha i}\right)^2
              \le C k N_E.                                     \tag{B9}
\]
For a uniformly bounded set of block neighbors replace the first sum on the right by the sum over neighboring pairs of products of the two row sums. The inequality \(2xy\le x^2+y^2\) only costs the common degree bound. The direct-sum operator norm, or the corresponding bounded-degree matrix norm, is also uniformly bounded.

By (B8) the fraction of input columns having any entry of \(A_E\) above a fixed \(\epsilon>0\) in absolute value tends to zero. On those columns the Hilbert–Schmidt pairing of \(A_E,D_E\) is \(o(N_E)\) by their common operator bounds and Cauchy–Schwarz. On the others it costs at most \(C k\epsilon N_E\) by (B9), with the fixed degree factor allowed. Let \(\epsilon\) decrease to zero after the large-\(E\) bound. Thus
\[
              |\operatorname{Tr} A_E^* D_E|=o(N_E)
                      \quad\text{uniformly over the class}.
\]
It follows that \(\|A_E-D_E\|_{\rm HS}^2\ge c' N_E\), and the common operator bound converts this into a positive fraction of singular values uniformly separated from zero. This proves RBO. \(\square\)

The same argument handles extra terms of uniformly bounded norm satisfying just the absolute matrix sum condition (B9) in the true spectral basis. The finite-fibre mechanism in FU is thus obstructed on these examples even with arbitrarily many overlapping bounded-energy blocks in an auxiliary dilation. The result uses simple visible spectrum in this last formulation. It does not rule out a new array where the high motions carry a growing number of true energies in each interacting region, where the blocks are not reducing for the transported heat, or where the compression is coupled across unboundedly many partner blocks.

## 6. Answer for the proposed split

An exact change of basis that intertwines the heat steps cannot change the physical spectral projections used by SP. Nor can interlacing uniformly bounded invariant packets of high directions and leaving only a sparse orbit of low columns realize a generic cyclic fifth multiplier. RB proves a fixed error lower bound in a positive proportion of the singular directions even for arbitrary within-packet spectra. RBO covers the version with arbitrary overlap and with a fixed bound on the number of energy levels participating in each block and its neighbors on the indicated dynamical class. The statements concern the algebraic organization of the proposed lift, independently of any particular choice of lattice spacing or arrangement of its cells. They leave the unrestricted three-versus-four problem open.
