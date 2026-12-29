# Joint spectral location, distortion of the reached lift, and an escape example

On a critical ball of radius comparable to \(R\), a positive fraction of the reached compression spectrum can stay at \(-\log|\lambda|=O(R^2)\) only if the singular values of the restriction of the reached lift spread over order \(R\) logarithmic scales. The same restriction holds on an arbitrarily translated box of side \(O(R)\) in **all** the logarithmic heat-ratio coordinates. The second statement uses non-collinear phase shifts and the first one does not. Both are estimates for actual compression matrices, with no assumptions on conditioning. A model at the end explains why the unital lift and these finite-rank identities in isolation do not give tightness.

## 1. Matrices and the joint count

Use the flat \(d\)-torus notation of [ED](extended_dispersion.md), [SC](focus_collapse.md). At a finite site set \(S\) let
\[
     F=\operatorname{ran}(\mathbf1_S J),\quad D=\dim F,\quad
     H=J^*|_F,\quad B=E_F P|_F,\qquad e=e_1(S).
\]
Thus \(H\) is an injective contraction. The positive singular values of \(\mathbf1_S J\) are precisely those of \(H\). Use all coordinate phases \(\nu_i=e_i\), or any integral lattice basis. Put \(Q(p)=\mathcal D(p,p)\) and
\[
        x_i(p)=2\mathcal D(p,\nu_i)-Q(\nu_i),\qquad
        \mathcal X_i(p)=e^{x_i(p)},\qquad K(p)=e^{-Q(p)}.
\]
Here \(\mathcal X_i=(T_{\nu_i}KT_{\nu_i}^{-1})K^{-1}\) on unrestricted sequences. Write \(X_i\) for the associated invertible Hermitian ratio matrices of ED Section 2. These finite matrices need not commute exactly. For a matrix \(A\), let \(E_A(I)\) denote its orthogonal spectral projection for \(\log|A|\) in \(I\), where \(|A|=(A^*A)^{1/2}\) and zero singular directions are omitted.

**Theorem NS.** Take a union \(J_0\) of \(L\ge1\) finite intervals of total length \(w\) in the log singular scale of \(H\). Select any of the matrices \(B,X_1,\ldots,X_d\), at most once each, denoting the selected list by \(A_1,\ldots,A_k\). To each assign a single interval \(I_j\) in logarithmic absolute values, possibly unbounded at one end. Write \(a_j(p)\) for the corresponding function \(-Q(p)\) or \(x_i(p)\). Then
\[
 \begin{split}
  \dim\left(\operatorname{ran}E_H(J_0)
            \cap\bigcap_{j=1}^k\operatorname{ran}E_{A_j}(I_j)\right)
       &\le C_d (L+w)e\\
       &\quad+\#\{p\in\mathbb Z^d:
             \operatorname{dist}(a_j(p),I_j)\le C_d\quad
                                              \text{for all }j\}.
 \end{split}                                                     \tag{N1}
\]
The second term counts the actual smooth joint spectrum. In particular one need not enlarge each smooth eigenspace by a factor depending on the number of singular scales. The left side is a simultaneous subspace dimension, which is meaningful without exact commutation of the finite matrices. There is a stable version in Section 2 allowing small norm errors in membership.

For \(B\) alone with \(-\log|\lambda|\le U\), \(U\ge0\), the second term is \(O_Q((1+U)^{d/2})\). For all \(X_i\) with interval widths \(W_i\) and arbitrary centers, the term is at most \(C_Q\prod_i(1+W_i)\) for the fixed chosen basis. Indeed \(p\mapsto(x_i(p))_i\) maps the integer lattice to a translate of a full lattice. Disjoint fixed-radius balls about its points give the bound. When the energy interval is included, one may instead count just the intersection of the enlarged box and the corresponding ellipsoidal shell. If they are disjoint, only \(C_d(L+w)e\) remains. These restrictions apply to every test ball, including those in dimension fourteen.

## 2. Proof by normalizing the restriction on selected scales

Use \(U\equiv V\) for an error of rank \(O_d(e)\) in a bounded number of operations, as in ED. The rank estimate can first be taken with values in all Fourier sequences. The basic identities of SC give \(H B\equiv K H\), \(H V_i^{\pm1}\equiv T_{\nu_i}^{\pm1}H\) with \(V_i\) unitary. They imply
\[
   H X_i\equiv\mathcal X_i H,\qquad
   [H^*H,B]\equiv0,\qquad [H^*H,X_i]\equiv0.                    \tag{N2}
\]
For the first identity regularize \(B\) by its kernel projection of rank at most \(2e\). Its inverse intertwines modulo the rank bound with \(K^{-1}\) on unrestricted sequences. Conjugating the regularized heat by \(V_i\) and multiplying by that inverse gives the ratio. The remaining Hermitian and kernel corrections in ED have rank \(O(e)\). For the commutators, \(H^*H\) commutes modulo this bound with \(B\) and \(V_i^{\pm1}\) by the bounded intertwining identities and their adjoints. Thus it commutes to the same accuracy with each rational expression defining the ratios, including the bounded-rank corrections. This argument never takes an adjoint of an unbounded smooth ratio.

Set \(C=H^*H\). Cover \(J_0\) by the dyadic logarithmic intervals \([\log s,\log(2s)]\), \(s=2^j\), retaining only one copy of each selected \(s\), and at most \(C'(L+w)\) of them. For example take the intervals in the dyadic partition meeting the given union, with their endpoints included. Define
\[
           Y=H\sum_s 2s(C+s^2 I)^{-1}.
\]
In a singular direction of \(H\) with singular value \(\sigma>0\), \(Y\) acts by the same singular vectors and singular value
\[
                           \sum_s \frac{2s\sigma}{\sigma^2+s^2}.
\]
On the chosen scales this is at least \(4/5\). On the whole space it is at most an absolute \(C_Y\), by summing the geometric tails above and below \(\sigma\). Thus one map works for the entire union. By (N2) and the inverse commutator identity, \(Y A_j-\mathcal A_jY\) has rank \(O_d((L+w)e)\), where \(\mathcal A_j\) is the corresponding smooth multiplier. All rational filters below have bounded degree. Inverse factors with poles off the real line preserve the intertwining rank bound by multiplication by the two resolvents. On the smooth side this can be done on unrestricted sequences first. The resulting filtered operators are bounded, so their ranks in the Hilbert spaces obey the same estimates.

Choose a small \(\epsilon>0\) depending only on \(d,C_Y\). For each \(I_j=[l_j,u_j]\) use the rational filter
\[
  f_j(x)=\frac{x^2}{x^2+\exp(2l_j-2b)}
                 \frac{\exp(2u_j+2b)}{x^2+\exp(2u_j+2b)} ,
\]
omitting a factor when the corresponding endpoint is infinite. Endpoint conventions on the intervals do not matter. Take \(b\) large enough that \(2e^{-2b}<\epsilon\). These are contractions, within \(\epsilon\) of one on the targeted log interval and bounded by \(\epsilon\) outside its \(2b\)-enlargement. Let \(Z\) be the ordered product of the finite filters and \(\mathcal Z\) the product of the smooth ones. Then
\[
                    \operatorname{rank}(Y Z-\mathcal ZY)
                                        \le C_d(L+w)e .         \tag{N3}
\]
For each unit vector \(v\) in the intersection of (N1), telescoping against the identity gives \(\|Zv-v\|\le k\epsilon\), regardless of the ordering. Thus \(\|Y Z v\|\ge4/5-C_Y k\epsilon\). Impose also that \(v\) is in the kernel in (N3), losing at most the stated rank. If the remaining space had dimension greater than the smooth count in (N1), take a unit vector in it with \(Yv\) perpendicular to the counted Fourier coordinates. Then \(\|\mathcal ZYv\|\le C_Y\epsilon\), a contradiction for the chosen small \(\epsilon\). This proves (N1).

The same proof works for any subspace on which every unit vector has norm at most \(\epsilon\) outside **each** of the stated projections, including \(E_H(J_0)\). The lower bound for \(\|Yv\|\) becomes \((4/5)\sqrt{1-\epsilon^2}\), and the telescoping error is at most \(2k\epsilon\). A fixed sufficiently small choice gives the assertion. The result therefore permits approximate concentration on a subspace rather than exact simultaneous spectral constraints. \(\square\)

## 3. Trace version and the scale tradeoff

For the possibly noncommuting filters of Section 2 one also has
\[
     \operatorname{tr}\!\left(E_H(J_0) Z Z^*\right)
        \le C_d\left((L+w)e+
              \sum_{p\in\mathbb Z^d}
                 \exp\!\left[-2\sum_{j=1}^k
                           \operatorname{dist}(a_j(p),I_j)\right]\right).
                                                               \tag{N4}
\]
Indeed \(Y^*Y\ge(4/5)^2 E_H(J_0)\). The squared Hilbert–Schmidt norm of \(Y Z\) is bounded by twice that of \(\mathcal Z Y\) plus \(O_d((L+w)e)\), since the error in (N3) has norm at most \(2C_Y\). The smooth bound follows from the explicit filters and \(\|Y\|\le C_Y\). The estimate is useful when the sum is finite. For \(B\) alone, its projection \(E_B(I_1)\) can replace \(Z Z^*\) on the left at a fixed constant cost by scalar functional calculus. In particular,
\[
  \operatorname{tr}\left(E_H(J_0)\mathbf1_{[e^{-U},1]}(|B|)\right)
       \le C_Q\big((L+w)e+(1+U)^{d/2}\big)\qquad(U\ge0).         \tag{N5}
\]
Here lattice counting through \(U+j+1\) and the summable factors \(e^{-2j}\) suffice. For \(d\ge2\) and a finite energy interval \([u,u+v]\subset[0,\infty)\), one may instead use
\[
             C_Q(1+u+v)^{(d-2)/2}\big(1+v+\sqrt{1+u+v}\big)
\]
for the smooth term. To verify this, enclose the unit cubes about the lattice points of a fixed ellipsoidal shell in the shell enlarged at both radial ends by a constant in the \(\sqrt Q\) norm. The volume difference is bounded by the indicated power times the enlarged difference of the squared radii. Enlarge the energy interval by integer \(j+1\) on both ends and sum these estimates against \(e^{-2j}\).

On critical test balls, \(D\gtrsim R^{3d+1}\), \(e=O(D/R)\). If \(J_0\) covers all except \(b_R\) of the singular values of \(H\), the elementary dimension inequality in (N1) gives
\[
 \#\{|\lambda(B)|\ge e^{-U}\}
    \le b_R+C_d(L+w)e+C_Q(1+U)^{d/2}.                          \tag{N6}
\]
The following consequences concern the same test balls.
 
* If \(b_R=o(D)\) and \(L+w=o(R)\), then the fraction of eigenvalues with \(-\log|\lambda|\le U_R\) goes to zero for every \(U_R=o(D^{2/d})\). Even an interval of singular scales drifting arbitrarily far toward zero is allowed, provided its width is \(o(R)\). In this regime a \(1-\eta\) fraction has \(-\log|\lambda|\ge c_{\eta,Q} D^{2/d}\) for every fixed \(\eta>0\) eventually, ignoring \(O(e)\) possible zero modes. For \(d=4\) this lower energy scale is at least a constant times \(R^{13/2}\).
* Conversely if a fixed fraction \(\beta>0\) remains at \(-\log|\lambda|=O(R^2)\), any union of \(L\) intervals covering all but \(\beta D/2\) of the log singular values of \(H\) must satisfy \(L+w\gtrsim_\beta R\). In particular the condition number on the middle \(1-\beta/2\) fraction of those singular values is at least \(\exp(c_\beta R)\). This uses their ratio and is independent of their common size. By (N5) the overlap of the finite-energy sector with any single fixed-width band of singular scales has trace \(O(D/R)\), uniformly in its location.
* For the joint \(X_i\) boxes with \(\prod_i(1+W_i)=o(D)\), a \(\beta D\)-dimensional simultaneous sector forces the same lower bound on \(L+w\), with no energy cutoff and no restriction on the centers. If one also imposes an energy interval disjoint from that predicted by the box with the fixed enlargements of (N1), the conclusion holds regardless of the widths. For instance a box \(|x_i|\le A\) forces \(Q(p)\le C_Q(1+A)^2\) on the enlarged smooth coordinates, since the \(d\) independent linear forms determine \(p\).

These are restrictions on the location of spectra relative to the singular directions of the actual restriction. No positive lower bound on the singular values of a common unital isometry after spatial restriction is part of the record.

## 4. Why a common unital isometry does not by itself prevent escape

Here is a barrier specifically for reasoning from the finite-rank identities and a common unital isometric lift. The example has one reversible stochastic positive semidefinite step, exact heat intertwining, a common real unital isometry \(J\), its own bounded phase representatives, and compact phase multiplier errors. On the designated finite sets the heat compression and compressed phase matrices satisfy the algebraic rank estimates with \(D\asymp R^{3d+1}\) and error ranks \(O(R^{3d})\) for **all** basis shifts. The lift has condition number one on each such restriction. A fraction tending to one of the reached energies can be put above any prescribed sequence. The example omits the exact positive-gap phase identities and the geometric assumptions of the comparison, as detailed below.

Start with the isometry \(J_0\), probability law \(\pi_0\) and step \(P_0\) of [CR](compact_reservoirs.md) for the torus at this positive time and a cutoff containing the basis phases. Use only its unital isometry, heat intertwining and compact phase errors. We write its isometry in counting coordinates. Put \(K(p)=e^{-Q(p)}\). Take a symmetric finite frequency cube \(\Omega\) about zero containing the signed basis such that the Fourier polynomial \(\sum_{p\in\Omega}K(p)e^{\mathrm i p\cdot z}\) is strictly positive. Such a truncation exists by absolute uniform convergence to the strictly positive heat density, equivalently the periodized Gaussian.

Use large integers \(R\to\infty\), \(m=3d+1\). At each \(R\) add \(N_R=R^{m-d}\) disjoint finite probability blocks, each the uniform cyclic grid \((\mathbb Z/(16R)\mathbb Z)^d\). Let their combined mass be \(\rho_R>0\) with \(\beta=\sum_R\rho_R<1\), allocated equally. The original component has mass \(1-\beta\). The finite block coordinates below use the orthonormal discrete Fourier basis in counting coordinates.

In each block \(b\) at scale \(R\), use the slots \(\Omega\) and two high cubes
\[
                   \pm(4R e_1+[-R,R]^d)
\]
of integer frequencies in the cyclic grid. They are disjoint for large \(R\). Assign to the two high cubes the source frequencies
\[
                    \pm(p_{R,b}+[-R,R]^d)
\]
by translation, respecting negation. Make all assigned source cubes disjoint from one another and from \(\Omega\). Their centers can be chosen so far out that every high energy exceeds any prescribed threshold depending on \(R\), as well as \(R^4\). On each block let the step be Fourier diagonal with values \(K(p)\) at the low and high slots according to the assigned source frequency \(p\), and zero elsewhere. The entries are real symmetric, stochastic since the constant multiplier is one, and positive since the entire high Fourier contribution is bounded by \(2(2R+1)^d e^{-R^4}\) in the normalized density. The low polynomial has a fixed positive minimum. The direct sum with \(P_0\) thus gives a reversible positive semidefinite step \(P\) on the combined probability law.

Define the extra component of \(J\) by sending a low character in \(\Omega\) to its Fourier slot in each block at amplitude \(\sqrt{\rho_R/N_R}\). Send each assigned high character to its slot in the corresponding block at amplitude \(\sqrt{\rho_R}\) only, and send all other characters to zero there. Denote this map by \(E\). Its columns are orthogonal with squared norms \(\beta\) at the low frequencies, \(\rho_R\) on the assigned cubes and zero elsewhere. In particular \(E\) is compact. Define in counting coordinates
\[
                  J=\left(J_0(I-E^*E)^{1/2},\,E\right).
\]
It is an isometry respecting complex conjugation. The constant column is the square root of the new mass vector, and \(PJ=JK\) holds by the assigned eigenvalues. In probability coordinates each basis phase on the added blocks is its usual grid character; on the original component it is unchanged. Thus the added phase multipliers are bounded, and the new multiplier errors are compact by compactness of \(E\), of \((I-E^*E)^{1/2}-I\), and of the original errors.

Take \(S_R\) to be the union of the added blocks of that scale. Its reached restriction has one common copy of the low slots, given by the uniform unit vector in the block index, and all the high slots separately. These are mutually orthogonal. Its adjoint \(H_R\) has every singular value equal to \(\sqrt{\rho_R}\) on this space. The reached dimension is \(|\Omega|+2N_R(2R+1)^d\asymp R^m\). The actual compression to this reached space is diagonal in the indicated Fourier coordinates with the assigned heat values. In particular its logarithmic energies escape at the chosen rate outside \(|\Omega|\) entries. All the ratio coordinates can be made to escape simultaneously as well, by choosing the centers on a single integer ray avoiding the \(d\) kernels of the forms \(\mathcal D(\cdot,\nu_i)\).

For the coordinate shifts take commuting unitary cyclic shifts inside each high cube, treating the low space by the identity. Each agrees with the compression of the corresponding phase multiplication except at the outer face of each high cube and on the fixed low space. It intertwines through \(H_R\) with the smooth shift except on the same inputs. For opposite signs use the other faces. Hence ranks are \(O(|\Omega|+N_R R^{d-1})=O(R^{m-1})\), and heat intertwining there is exact. This verifies precisely the claimed finite estimates with a nominal rank budget \(O(R^{m-1})\). For an integral basis other than the coordinate basis use the corresponding fixed products, with the same order of error.

There are no edges between these separate blocks and their complement, so this nominal rank budget does **not** equal the actual inner boundary, which is zero. The blocks have unbounded degree and separate stationary constants. Their high boundary slots have only approximate phase transport in rank, violating the exact positive-gap identities. They do not give a comparison with the required cutoff or a critical geometric placement. They show why adding a common unital isometry, compact multiplier errors and the order of the simultaneous finite-rank bounds alone does not force tightness. An argument against escape for true comparisons must use an additional feature such as exact propagation through the physical boundary.
