# ACM. Reversible moment trees, skew eigenprobes and sharp one-sided capacity

**Audit.** [CM and Theorem CM1](cubic_cone.md) pass, including the symmetric repair, spectral threshold and four-dimensional smooth example. [RCp](ranktwo_capacity.md) passes with the connected graph and hidden-space conventions of [RE](ranktwo_essential.md). The scalar escape construction admits arbitrary skewness, including at resonance, by Theorem ACM2 below. For a fixed gap between the eigenvalue and the essential spectrum on one side, the sharp capacity lower bound in Section 6 improves the direct distance estimate in RCp.

## 1. Testing the cone obstructions

At a site, a propagated observed pair is obtained by the measured isometry from the smooth pair space. The isometry exists through four observations with one fixed step and all positive composition gaps. For a finite list of distinct energies in the product this gives the exact conditional matrix expansion (CM3), including its constant term \(I_U\) and the vanishing of the first-level term under the zero-third-tensor assumption. The values on a finite eigenspace are linear functionals, so each coefficient matrix belongs to the indicated image space after compression. Inverting the Vandermonde on positive powers is valid because all multipliers are nonzero. It gives the bound \(O_t(1+M^2)\) using only the compressed mark norm \(M\). Thus a diverging sequence has a subsequence giving (CM4) simultaneously for all integers \(j\ge1\). Its slowest nonzero matrix coefficient is positive semidefinite and its level is \(\le2\lambda\). This proves the claimed fixed-time obstruction, with the distinction at the endpoint exactly as stated.

In the positive cone construction, the compression of \(V_j\) to \(U_j\) has kernel \(U_{j+1}\), so its off-diagonal blocks between \(F_j\) and \(U_{j+1}\) vanish. Hence each error block has an endpoint at some \(F_i\) with \(i<j\). For \(D_s\) the reference matrix from CM, conjugation by \(D_s^{-1/2}\) costs at most \(b_i^{-1/2}e^{\mu_i s/2}\) at that endpoint and at most one at the other. Multiplication by \(b_j e^{-\mu_j s}\) leaves a decreasing bound, since \(\mu_j>\lambda>\mu_i/2\). Choosing the amplitudes backwards makes the total error at most \(1/2\). No pairing between energies with opposite ordering has been silently invoked. It follows that \(C_s\ge I/2\), \(C_{s+t}\ge e^{-\beta t}C_s/3\) and the normalized child mean bound is \(\sqrt3 K e^{-(\lambda-\beta/2)t}\).

For the moment hull, the shifted and contracted uniform ball with mean \(v\), \(|v|\le1/4\), has raw second moment exactly \(I\) and radius bound \(1/4+\sqrt{m+2}<2\sqrt m\) for \(m\ge1\). A nonconstant affine functional on the first and symmetric second moments could not be constant on a set with interior in the original variables. This gives strict containment in the moment body, uniformly on the compact range of \(v\). The finite-dimensional unobserved ball enters only via its mean. Its contraction factor is strictly less than one. A sufficiently small common radius therefore gives the required strict room including perturbations of the observed second moment. Passing to finite destination sets is legitimate by taking finite convex representations of the finitely many perturbed extreme test directions, or a finite subcover over the compact set of targets.

The cutoff \(\tau\) for the late-time result can be fixed before the requested large marks. To be precise, fix the noise amplitude, Sobolev power and margin using any initial lower bound for the half-times large enough to make the low heat kernel positive uniformly after adding the bounded observed noise. The sup norm of the normalized kernel perturbation is bounded by a constant times \(\sum_i e^{-\tau\lambda_i}\|\phi_i\|_\infty^2\), tending to zero. Increasing \(\tau\) once more controls the weighted observed tail in (CL4). Then choose the rare amplitudes, terminal threshold and low cutoff. At the very last step require a complementary norm below the *smallest actual* cutoff of this finite list. No lower bound on that smallest cutoff is needed across different lists.

## 2. Scalar terminal loops and symmetry of the final step

The scalar proof of Theorem CM1 uses a finite tree and two terminal states. The notation (CM1) elsewhere denotes hypotheses, distinct from this scalar theorem. Let \(t>0\) now denote a half-time, \(b=e^{-\lambda t}\), \(A_i=\int f^2\phi_i\). With the scalar cutoff \(\lambda\) the finite prefix contains \(f\) and all coefficients of \(f^2\), and all rare vectors vanish off that prefix. Under the zero-skew hypothesis the two terminal marks \(r=\pm1\) satisfy \(r^2=1\). The unobserved coordinates of the terminals vanish.

Fix \(0<\alpha<b\) with the core densities \(1+\alpha rY_1\) bounded below by \(3/4\), and write \(w=(b-\alpha)/(1-\alpha)\). Assign probability \(w\) to the indicated sign and put the density \((1-w)(1+\alpha rY_1)\) on the unperturbed core. Its total mass together with the sign is one and its total low mean is \(br e_1\). Its raw observed second moment is one. For a nearby source the required change in low mean is \(h=D_t w_{\rm source}-br e_1\), where \(w_{\rm source}\) denotes the entire source label vector. Add \(h\cdot Y\) to the *mass-bearing* core density. There is no additional \(1-w\) factor. This changes the low means by \(h\) and the raw second moment by \(A h\), by the full second and third tensors. All these changes are on a fixed finite prefix. Their sup norm can be made smaller than \((1-w)/4\) before the low cutoff grows, separately for the finitely many steps. For a transition crossing the terminal threshold \(T\) the source layer is later than \(T-\max_a t_a\), which can be taken arbitrarily large. At the terminal itself the indicated sign is its own state and the assignment is a self-loop. The gap \(0<w<b\) holds at every positive half-time.

The strict inequality of the two-interval moment construction follows from
\[
          C_{s+t}-b^2 C_s=1-b^2+B_0e^{-\mu s}(e^{-\mu t}-b^2)
                            \ge1-b^2>0 .
\]
This remains true at \(\mu=2\lambda\). The difference of the corresponding square roots is uniformly bounded below by \((1-b^2)/(2\sqrt{1+B_0})\). For a fixed finite list the minimum is positive. Small perturbations stay strictly in the destination moment hull since for each nearby admissible second moment its two signed square roots are available and the target mean lies strictly between them.

Here is a detailed check of the symmetric completion from [CL, Sections 3–5](cubic_law.md). Only the unit, the low coordinates and residuals of observed pairs are needed for the argument in CM. The extra zero directions of CL can be kept. Their auxiliary variables vanish at the rare states. For a noise alphabet \(V\) with \(V^2\) equal to \(0,1,3\) at probabilities \(1/3,1/2,1/6\), its second and fourth moments are \(1,2\). Independent copies have orthonormal centered quadratic products \(V_pV_i-\delta_{pi}\) indexed by unordered pairs. The five atoms support orthogonal polynomials through degree three. For the labels \(Y_i=H_Z\phi_i+\sigma V_i\), cubature, independence and the common sign give \(\mathbb E H_Z^2+\sigma^2=1\), \(\mathbb E H_Z^3=1\) and the exact smooth third tensor. Triangular testing against the noise products of total degrees through three has four diagonal blocks with inverses bounded independently of the cutoff. All off-diagonal block sizes and entries grow at most polynomially in the low cutoff \(R\). Thus a density correction \(1+O(R^{C-B})\) restores all moments of the combined law exactly, with \(B\) chosen large. No reciprocal of a tiny cubature weight enters this calculation.

For the terminal rows the background, reversed earlier mass and altered core masses perturb the finitely many target columns by \(O(R^{C-B})\). The original low system and the observed pair residuals have nonsingular Gram on the core with polynomial inverse, since in the residual for \(Y_pY_l\) the mixed term \(\sigma H_Z(\phi_p V_l+\phi_l V_p)\) has uniformly positive norm and is orthogonal to the analogous terms for the other pairs and to the linear labels. It is also orthogonal to the auxiliary centered quadratic noise. Thus these additional corrections on the core leave the strict density margin intact. The interior rows use small finite moment changes on the next layer. Absolute stationary masses below the core decrease by factors \(R^{-B}\) towards the roots, with the terminal signs at the highest rare mass and no other transitions within the same layer except the preliminary background. The terminal self-loops require no reverse allocation. All remaining nonbackground off-diagonal assignments determine their own reverse by detailed balance.

For one half-step write \(F\) for the matrix of required columns restricted to the core and \(Z\) for its residual there. All adjoints use the corrected probability weights. The global target column action is symmetric in the Gram form because the low columns are orthonormal and every annihilated residual is orthogonal to them. All rare rows already satisfy the action exactly. Subtracting the preliminary symmetric operator therefore leaves \(F^*Z\) symmetric. With \(G=F^*F\), the correction
\[
            ZG^{-1}F^*+FG^{-1}Z^*
                             -FG^{-1}(F^*Z)G^{-1}F^*
\]
is symmetric and its product with \(F\) is \(Z\). Its density entries are still \(O(R^{C-B})\), with the polynomial factors absorbed by taking \(B\) sufficiently large. This proves entrywise positivity where required. It does not assert positive semidefiniteness at half-time.

In symmetric counting coordinates the rare-to-rare off-diagonal entries from a nonbackground transition between layers have absolute value at most \(R^{-B/2}\), with only finitely many such states for the prescribed marks and finite time list. The rare-core terms have Hilbert–Schmidt norm \(O(R^{C-B/2})\) because their densities are bounded polynomially and total rare mass is \(O(R^{-B})\). The same estimate applies to the whole-law rank approximation on those entries. Thus the resulting operator differs in norm from the whole-law low spectral operator plus \(w\) times the orthogonal terminal-site projection by \(o(1)\). The terminal-site projection need not preserve the low subspace. Its compression to the complement is a contraction, which suffices. The actual low subspace reduces the constructed half-step, so its complementary norm is at most \(w+o(1)<b\). The other low modes above the observed cutoff have eigenvalues strictly below \(b\). Squaring gives a positive semidefinite reversible stochastic step at the listed time with precisely the required closed cutoff \([b^2,1]\). The killed residuals stay in every squared kernel. The third tensor on all retained low coordinates gives the central compression for propagated pairs, while a single step already kills the unpropagated discrepancy at an even join. These are exactly the mixed five-observation identities, with no hidden commutation requirement.


## 3. A scalar extension allowing nonzero skewness

Let the normalized simple first eigenprobe be \(f\), its energy \(\lambda>0\) and \(c=\int f^3\) arbitrary. Suppose \(f^2\) has finite spectral support. There is at least one unobserved energy in \(f^2\), since otherwise \(f^2=1+cf\) would make \(f\) constant on the connected manifold. Let \(\mu>\lambda\) be the least such energy. Use cutoff \(\Lambda=\lambda\), and write
\[
       h=c/2,\qquad H=\sqrt{1+h^2},\qquad \gamma=\mu/\lambda .
\]

**Theorem ACM1.** The following hold for bounded-mark comparisons with all positive compositions of the specified times.

1. If \(\gamma>2\), there is a finite uniform bound on the observed label at any fixed step through four observations.
2. If \(1<\gamma<2\), at any sufficiently late finite list one may prescribe every member of any finite set of real numbers among the observed labels simultaneously in a finite comparison through five with the full cutoffs and positive semidefinite reversible steps. The lower threshold for the times is independent of the prescribed set.
3. Part 2 holds at every finite nonempty positive list, including arbitrarily short times, under
\[
                     \frac{c^2}{4+c^2}\le\gamma(2-\gamma),
                            \qquad 1<\gamma\le2 .                 \tag{ACM1}
\]
This includes the zero-skew resonance. A sharper list-dependent sufficient test is given below. No assertion of necessity of (ACM1) is made.

**Proof.** The scaled Jensen argument of CM applies unchanged to part 1, since the first-level term \(c e^{-\lambda jt}g\) divided by the squared diverging norm vanishes. For parts 2–3 use half-times \(t_a\), \(b_a=e^{-\lambda t_a}\). Fix the low expansion of the observed square, with \(A_1=c\). Pick a vector \(y\) in the \(\mu\)-space giving \(A y=B>0\), with \(B\) as large as desired. On layer \(s\ge0\) put
\[
       R_s=\sqrt{H^2+B e^{-\mu s}},\qquad r_\pm(s)=h\pm R_s .
\]
These roots solve \(u^2=1+c u+B e^{-\mu s}\). The key condition on each half-time is
\[
       R_{s+t_a}-b_a R_s>(1-b_a)|h|
                             \quad\text{for every }s\ge0.         \tag{ACM2}
\]
Indeed the mean \(b_a u\) then belongs strictly between the two destination roots whenever \(r_-(s)\le u\le r_+(s)\). Choose \(B\) with strict containment for the prescribed root marks at \(s=0\).

For \(1<\gamma<2\), the minimum needed uniformly over arbitrary \(B\) in (ACM2) equals \(H m_\gamma(b_a)\) where
\[
       m_\gamma(b)=\min_{x\ge0}
                          \left(\sqrt{1+b^\gamma x}-b\sqrt{1+x}\right).
\]
Solving the one derivative equation shows
\[
                       m_\gamma(b)=
                    \sqrt{(1-b^\gamma)(1-b^{2-\gamma})}.
\]
In detail the derivative is negative at zero and positive for large \(x\), with a unique zero where \(b^\gamma/\sqrt{1+b^\gamma x}=b/\sqrt{1+x}\). Substitution gives the formula. The sufficient list test is therefore
\[
                 H m_\gamma(b_a)>(1-b_a)|h|\quad\text{for each }a .
\]
As \(b\to0\), \(m_\gamma(b)\to1\) and \(H>|h|\), proving the uniform late threshold. For all positive times a convenient test is obtained directly by integration. We have
\[
 R_{s+t}-e^{-\lambda t}R_s
    =\lambda\int_0^t e^{-\lambda(t-u)}
       \left[\left(1-\frac\gamma2\right)R_{s+u}
                          +\frac{\gamma H^2}{2R_{s+u}}\right]du .
\]
For \(1<\gamma<2\) the bracket is at least \(H\sqrt{\gamma(2-\gamma)}\), and equality can occur at most at one point because \(B>0\) and \(R_{s+u}\) is strictly decreasing. Thus (ACM1) suffices even at equality. At \(\gamma=2,c=0\) the integral is strictly positive as required. For a fixed \(B\) and fixed finite list there is a uniform positive margin in (ACM2) over \(s\ge0\), by continuity and its limit \((1-b_a)H>(1-b_a)|h|\).

For an internal transition the unobserved mean is the propagated unobserved vector, near \(D_{s+t_a}y\), and the desired raw second moment is \(1+c m+A_{\rm unobs}w'\), with \(m=b_a u\) and \(w'\) that mean. The two perturbed destination points
\[
                 h\pm\sqrt{H^2+A_{\rm unobs}w'}
\]
give exactly this second moment when mixed to mean \(m\). The strict inequalities and compact margins allow fixed small destination intervals, then a sufficiently small unobserved ball, all in the finite prefix. Varying the constant term of the quadratic by a small amount gives an open neighborhood in the observed first and second moment plane independently of perturbations of the unobserved mean. Thus the interior argument in CM1 applies with the shifted intervals, including arbitrary small earlier reversals. The tree is finite for each finite list and \(T\) as in CM.

For the terminals use the constant roots \(r=h\pm H\) with all other coordinates zero. With the notation of Section 2 choose \(\alpha_a>0\) small enough for both core densities \(1+\alpha_a rY_1\) to be at least \(3/4\). For each half-step the terminal probability is \(w_a=(b_a-\alpha_a)/(1-\alpha_a)\), independent of the sign. The unperturbed mean is \(b_a r\) and the second moment equals
\[
           w_a r^2+(1-w_a)(1+\alpha_a r c)=1+b_a r c .
\]
A density correction by the low mean difference thus still gives the required second moment identically, now including the \(c\)-term. The limiting terminal geometry, strict margins, Gram repair and spectral estimates of Section 2 apply unchanged, giving the desired positive semidefinite steps after squaring. \(\square\)

## 4. Smooth examples

### The quaternion quotient of CM

The left binary tetrahedral order is \(24\) and the right Hopf subgroup order \(7\). A fixed point forces conjugate elements up to inversion, hence both identities by coprimality. Fiber averaging preserves the invariant spaces, since the left action commutes with the whole right Hopf circle. With unit-speed period \(2\pi\), the nonzero vertical frequencies are multiples of seven and the orthogonal complement to fiber-constant functions has Rayleigh quotient at least \(49\). The Hopf differential has dilation two on horizontal vectors, with \(u\mapsto[u,\mathbf i]\) for \(u\perp\mathbf i\) at the identity, then equivariance. Thus the lifted degree-\(l\) spherical harmonics have energy \(4l(l+1)\). For the rotational tetrahedral invariants the sign-flip, cyclic permutation test in CM leaves just the constant through degree two and one harmonic \(xyz\) at degree three. The latter has zero third moment by reflection of the round probability measure. The normalized eigenfunction is \(\sqrt{105}\,xyz\) since \(\mathbb E x^2 y^2 z^2=1/105\). The degree-four harmonic in the test is the restriction of \(\sum x_i^4-(3/5)|x|^4\). The weighted expectation of \(\sum x_i^4\) under the normalized square is \(3(3/2)(5/2)/((9/2)(11/2))=5/11\). The difference \(-8/55\) from \(3/5\) is nonzero. There is no positive intermediate energy in the square since only fiber-constant modes occur there, and degree three is excluded by parity. A circle with first energy above \(96\) adds no low directions in the product. This verifies the claimed smooth complete four-dimensional example.

### Exact resonance in dimension four

Take a flat torus of four angle coordinates \(x,y,z,w\), with the energy of the first modes \(1,1,5,6\), respectively, diagonal in these coordinates. Divide by the free isometric cyclic action generated by
\[
            (x,y,z,w)\longmapsto(-y,x,z+\pi/2,w).
\]
Every nonidentity power has a nontrivial shift in \(z\). Invariant functions of energy one constitute the simple line of
\[
                         f=\cos x+\cos y .
\]
This has variance one, zero mean and zero third moment. Its square equals \(1+2\cos x\cos y+(\cos 2x+\cos 2y)/2\), with nonconstant levels \(2,4\). Thus \(\gamma=2\), and the complete cutoff through one gives exact escape at resonance by CM1 for every fixed finite list. The quotient need not be reconstructed from a prescribed phase dictionary. It supplies an explicit smooth law.

### Nonzero skewness with escape even at short steps

Use a rank-four frequency lattice comprising two triangular planar lattices. Work in \(\mathbb C^2\) with real bilinear form given by the real part of the Hermitian form with matrix \(\left(\begin{smallmatrix}1&\tau\\\tau&1\end{smallmatrix}\right)\), where \(\tau=1/(4\sqrt3)\). Put \(\zeta=e^{i\pi/6}\), \(E=\mathbb Z+\mathbb Z\zeta^2\), and take the lattice \(E\oplus\zeta E\). This describes the Fourier energies of the dual flat torus. Its isometry
\[
                           S(u,v)=(\zeta v,\zeta u)
\]
preserves the lattice and form. On the twelve vectors of squared norm one it is a single orbit. Indeed a vector with both entries nonzero has squared norm at least \(2(1-\tau)>1\), and on a single axis the triangular form \(p^2+pq+q^2\) has the six indicated unit vectors. The orbit of \((1,0)\) cycles through both axes by powers of \(\zeta\).

Append one circle of first energy five. Divide the resulting flat five-torus by the order-twelve isometry inducing \(S\) on the rank-four Fourier labels and adding shift \(2\pi/12\) on the circle. This action is free. The complete first line on the quotient is simple, with normalized real
\[
                           f=12^{-1/2}\sum_{|u|=1}\chi_u .
\]
The added circle contributes no lower directions. There are \(24\) ordered zero-sum triples of these unit frequencies. All lie in a single axis and each starting vector admits two choices for the next, separated from it by angle \(2\pi/3\). Thus \(c=24/12^{3/2}=1/\sqrt3\). Sums of two unit vectors in one axis have squared lengths \(0,1,3,4\). Across axes the squared lengths are \(2+2\tau\cos((2j+1)\pi/6)\), with least value \(7/4\). The corresponding coefficients are positive, so \(\gamma=7/4\). Now \(c^2/(4+c^2)=1/13<7/16=\gamma(2-\gamma)\). This verifies a smooth example with nonzero skewness and arbitrarily prescribed finite observed values through five at every fixed finite list.


## 5. The exact scalar classification without symmetry

The preceding skewness restriction can be removed altogether. The extra freedom comes from a second unobserved component of the square. Its level need only be higher than the first such level. In the range at issue this extra component always exists.

**Theorem ACM2.** Suppose the first positive eigenvalue \(\lambda\) is simple, with real centered normalized eigenfunction \(f\), and \(f^2\) has finite spectral support. Retain the complete band through \(\lambda\) and any fixed finite nonempty list of strictly positive times. Let
\[
             c=\int f^3,\qquad
             \mu=\min\{E>\lambda:\Pi_E f^2\ne0\}.
\]
There is a finite upper bound on \(\|g\|_\infty\) common to every bounded-mark reversible comparison through four at this list exactly when \(\mu>2\lambda\). If \(\mu\le2\lambda\), any prescribed finite set of real values occurs simultaneously in one finite comparison through five, with positive semidefinite reversible stochastic steps, all mixed positive gaps and complete cutoffs. It fits on a line at any fixed positive separation. No skewness, resonance or minimum-time restriction is required. The sizes and jump bound of the finite comparison may depend on the prescribed values and the list.

**Existence of a higher line.** As already noted a nonconstant \(f\) must have a product component above \(\lambda\). Assume \(\mu\le 2\lambda\). If its only such component were at \(\mu\), the product formula would give
\[
              2|df|^2=\mu+(\mu-\lambda)c f+(2\lambda-\mu)f^2.
\]
The polynomial on the right is convex. It vanishes at the two distinct extrema of \(f\), so cannot be positive anywhere between them. This contradicts nonconstancy. Thus there is a second nonzero component at some \(\nu>\mu\). The obstruction at \(\mu>2\lambda\) was already proved in Section 3.

### A two-parameter set of label vectors

Change the sign of \(f\) and the prescribed values if necessary, so \(c\ge0\). Define
\[
       h=c/2,\qquad r_\pm=h\pm\sqrt{1+h^2},\qquad
       F(u)=(u-r_-)(u-r_+)=u^2-cu-1 .
\]
In particular \(r_-<0<r_+\). Choose fixed real coefficient vectors \(v_\mu,v_\nu\) on their respective energy spaces with \(A v_\mu=A v_\nu=1\), where \(A_i=\int f^2\phi_i\). Give a state with parameters \(u,w\in\mathbb R\) the low spectral vector
\[
              y(u,w)=u e_1+(F(u)+w)v_\mu-wv_\nu .              \tag{ACM3}
\]
All other low coordinates are zero. The observed residual \(u^2-1-A y(u,w)\) is identically zero at these rare states. In particular, strict interior is required only in the three features \((u,F(u),w)\). The remaining equations are exact linear identities on this smaller space.

At a half-time \(t_a\), write
\[
        b_a=e^{-t_a\lambda},\qquad
        \rho_a=e^{-t_a\mu},\qquad \sigma_a=e^{-t_a\nu}.
\]
Temporarily omit the step index. Then \(b^2\le\rho<b<1\) and \(0<\sigma<\rho\). The desired transition on (ACM3) requires
\[
           \mathbb E u'=bu,\quad
           \mathbb E F(u')=\rho F(u)+(\rho-\sigma)w,\quad
           \mathbb E w'=\sigma w .                             \tag{ACM4}
\]
Consequently its variance in \(u'\) is
\[
        v_b(u,w)=1-\rho+c(b-\rho)u+(\rho-b^2)u^2+
                                              (\rho-\sigma)w.   \tag{ACM5}
\]
On \([r_-,r_+]\) at \(w=0\) these moments are realized with probability \(\rho\) at \(u\) and the remaining probability on \(r_\pm\) in proportions giving mean \((b-\rho)u/(1-\rho)\) on these two points. This mean is strictly between \(r_\pm\), so the variance is strictly positive. For \(u\ge r_+\) the first three terms of (ACM5) are nondecreasing by \(c\ge0,\rho\ge b^2\). Thus they have a uniform positive lower bound on \([r_-,\infty)\) for the finite list.

Choose an integer \(k>\max(2,\nu/\lambda)\). Choose \(C>0\) large and \(\epsilon>0\) small so \(v_b(u,w)\) is strictly positive, bounded away from zero for every step, whenever
\[
                 w\ge \psi(u)-\epsilon,\qquad
                 \psi(u)=C(r_--u)_+^k .                        \tag{ACM6}
\]
This is possible by the preceding lower bound and continuity just below \(r_-\), and then polynomial dominance on the remaining negative half-line, since each \(\rho-\sigma>0\). Decreasing \(\epsilon\) later preserves it.

### Entry into the core from a compact terminal strip

For each half-step put two special terminal labels \(y(r_\pm,0)=r_\pm e_1\). Use the self-loop and core rows of Section 3 with this pair of signs. Also, for \(u_0\in[r_-,r_+]\) one can use the three rare destinations
\[
              y(u_0,0),\quad y(r_-,0),\quad y(r_+,0).
\]
Assign mass \(\rho\) to the first and total mass \(1-\rho-\zeta\) to the signs, with the latter split to give observed contribution \((b-\rho)u_0\). Give the remaining small fixed \(\zeta>0\) to the unperturbed core with constant density \(\zeta\). Both sign masses can be kept strictly positive for every \(u_0\) and every step by compactness, since \((b-\rho)/(1-\rho)\in(0,1)\). The low mean is exactly \(D_t y(u_0,0)\), and all residuals are annihilated, by (ACM3) and their zero means on the core. For a source \(y(u,w)\) near \(y(u_0,0)\), add the density
\[
                       D_t(y(u,w)-y(u_0,0))\cdot Y
\]
to this core part. Its sup norm is less than \(\zeta/2\) for a sufficiently small neighborhood independent of the final cutoff. These differences involve only a fixed finite spectral prefix and its labels are uniformly bounded on the core. The linear correction has zero residual moments by the original third tensor. All low means and residual conditions are then exact in the unperturbed assignment.

Choose a finite net of such auxiliary terminal values \(u_0\), strictly interior to \([r_-,r_+]\) and fine enough that the resulting neighborhoods cover
\[
              r_--\eta\le u\le r_++\eta,\qquad |w|\le\eta
                                                                  \tag{ACM7}
\]
for some fixed \(\eta>0\). Give each corresponding auxiliary terminal state its own row by taking itself as the first destination of mass \(\rho\) above. Thus the only nonsmall transitions among these auxiliary states are their individual diagonal loops, and any transition to another terminal state goes to one of the signs. Put the signs at a higher rare mass than the auxiliary states. A preceding tree layer in the strip (ACM7) can enter this terminal set by the same formulas. It will have still smaller mass. This terminal construction leaves full room on the core for the symmetric completion.

### Shrinking the negative and auxiliary ranges

Choose \(b_*=\max b_a<1\) and constants \(\sigma_*=\max\sigma_a<\omega<1\). Impose \(\epsilon<\eta/4\). Choose a finite \(N_0>0\) covering the distance of the prescribed negative values below \(r_-\), with slack. Choose \(A_0>0\) so large that \(A_0>C N_0^k+1\). For layers \(j\ge0\) set
\[
              N_j=b_*^j N_0,\qquad A_j=\omega^j A_0 .
\]
Since \(b_*^k<\sigma_*\), at every stage \(A_j>\sup_{u\ge r_--N_j}\psi(u)\). Use as available parameters
\[
      r_- -N_j\le u\le r_++H_j,\qquad
               \psi(u)-\epsilon\le w\le A_j                     \tag{ACM8}
\]
for upper radii \(H_j\) to be specified. All allowed parameters are in the *same* three-dimensional span of low coefficient vectors. For the prescribed initial \(u\) one can take \(w=\psi(u)\).

First choose any finite \(H_0>0\) covering the initial positive values. As long as necessary allow \(H_{j+1}\) to grow. For any allowed source \(u,w\), put \(m=bu\) and take as the lower endpoint of a two-point distribution for the next \(u'\)
\[
                    L=m-\frac{(1-b)|r_-|}{2}.
\]
Then \(L>r_--N_{j+1}\), and
\[
                    \psi(L)\le b^k\psi(u)<\sigma\psi(u)
                                  \quad\text{if }\psi(u)>0 .
\]
If \(\psi(u)=0\), then also \(\psi(L)=0\). Thus for every \(u'\ge L\) the constant choice \(w'=\sigma w\) lies strictly between the two constraints for the next layer. Indeed the lower slack is at least \((1-\sigma)\epsilon\), and the upper slack is at least \((\omega-\sigma)A_j\). The upper endpoint of a distribution of mean \(m\) and variance \(v_b(u,w)\) with this \(L\) is \(m+v_b(u,w)/(m-L)\). It is finite and uniformly bounded across the compact source set and steps. Choose \(H_{j+1}\) to include these endpoints strictly. All target triples in (ACM4) lie in the interior of the next moment hull. Vary the observed mean and second moment slightly with \(L\) fixed, solving continuously for the upper endpoint and mixing weights. Independently vary the mean of \(w'\) by changing its constant value. The strict inequalities persist. Compactness gives uniform margins at each fixed step and layer.

### Shrinking the positive range

Continue the preceding phase for only finitely many layers, until \(N_j,A_j\) are as small as specified below. It remains to control a possibly very large but finite \(H_j\). At each subsequent layer all future \(u'\) will be chosen strictly above \(r_-\). Since \(\sigma w>-\epsilon\) and \(\sigma w<A_{j+1}\), the auxiliary mean has strict room on the entire positive side of the \(\psi\) constraint. Take \(N_j\) so small that
\[
                      m-r_-\ge\frac12(1-b_*)|r_-|=:c_0>0 .
\]
The needed upper endpoint with lower endpoint exactly \(r_-\) satisfies the identity
\[
      m+\frac{v_b(u,w)}{m-r_-}-r_+
           =\frac{\rho F(u)+(\rho-\sigma)w}{bu-r_-}.
\]
For \(u\ge r_+\) the part with \(F(u)\) is at most \((\rho/b)(u-r_+)\), since \(b(u-r_-)\le bu-r_-\). It is nonpositive for \(u\in[r_-,r_+]\). For \(u\in[r_--N_j,r_-]\) it is at most \(C_1N_j\) when \(N_j\le1\). The remaining part is bounded above by \(C_1 A_j\), enlarging \(C_1\) as necessary. Write \(\kappa=\max_a \rho_a/b_a<1\). Set
\[
                 H_{j+1}=\kappa H_j+C_1(N_j+A_j)+2^{-j}.
\]
By the strict slack one may move the chosen lower endpoint slightly above \(r_-\), retaining both the required variance and the upper endpoint strictly inside the next range. Again all triples are interior by the same perturbation argument. Since \(H_j\to0\) under this recurrence, eventually the entire layer lies in (ACM7). The large initial positive range is harmless. No bound on the number of layers uniform in the desired marks is imposed.

### Finite reversible completion

At each layer use a finite list giving strict interior for the finitely many preceding targets across all steps. Take a union over the desired initial values. The background has low mean zero and zero residual means. Incoming reversals among ordinary rare states perturb only the three indicated coordinates and the unit, since those states have zero residuals and their labels lie in the span (ACM3). Thus one can meet every internal row by strict interior in exactly those three coordinates after subtracting small incoming and background contributions. Acyclicity here is in the layer index, a single increase for every step, irrespective of the numerical time. Time-ordering of layers is not required by the moment equations.

Place the auxiliary terminal states and then the signs after the ordinary layers in the rare mass hierarchy of Section 2. Apply the same core mass correction, initial small positive background, reversal and Gram repair. The only new order-one diagonal coefficients are \(\rho_a\) on the auxiliary states and \(w_a=(b_a-\alpha_a)/(1-\alpha_a)\) on the two signs. Their joint norm is \(\max(\rho_a,w_a)<b_a\). Every other correction to the whole-law low operator after subtracting the indicated loops has norm \(o(1)\), by the mass ratios and fixed finite number of rare states. Hence the exact cutoffs persist after the half-steps are squared. All third tensors on the retained low coordinates and all propagated observed pairs are exact. This proves ACM2. \(\square\)

The freedom in the second unobserved coordinate is used to replenish the conditional variance on the negative side. The construction does not require the general matrix cone condition to extend through resonances.


## 6. Sharp one-sided capacity cost

Use the notation of [RCp](ranktwo_capacity.md). Thus \(P=P^*\) is a bounded operator of finite propagation \(\le l\) on an infinite connected graph with finite balls and finite-dimensional site spaces, \(K=\sigma_{\rm ess}(P)\), \(u\) is a normalized eigenvector at \(z\), and
\[
               \vartheta=\limsup_{r\to\infty}
                    \|\mathbf1_{\{d(o,\cdot)>r\}}u\|^{1/r}.
\]
The argument also works with the distance to any finite nonempty set in place of distance to one root.

**Theorem ACp.** If \(z>\max K\) or \(z<\min K\), then
\[
                    \operatorname{cap}K\ \ge\
               \operatorname{dist}(z,K)
                        \frac{\vartheta^l}{(1-\vartheta^l)^2}.       \tag{ACp1}
\]
The ratio is interpreted as zero when \(\vartheta=0\). In this exterior case \(\vartheta<1\). At propagation one the bound is sharp for every nondegenerate compact interval \(K\subset[0,1)\) at \(z=1\), already within positive semidefinite reversible birth-and-death chains on the full half-line. At the rank-two threshold of RE, if \(\beta_i\) is the upper complementary cutoff for step \(P_i\) and \(\mathcal H\) is the hidden space,
\[
            \operatorname{cap}\sigma_{\rm ess}(P_i|_{\mathcal H})
                         \ \ge\ (1-\beta_i)
                                      \frac{\vartheta_o(1)}
                                           {(1-\vartheta_o(1))^2}.
                                                                    \tag{ACp2}
\]

**The exterior recurrence.** For a polynomial \(p\) of degree at most \(k\), normalized by \(p(z)=1\), the operator \(p(P)\) has propagation at most \(kl\). The exterior projection \(E_r=\mathbf1_{\{d(o,\cdot)>r\}}\) tends strongly to zero, hence multiplies any compact operator to something of norm tending to zero. The spectral theorem bounds the essential norm of \(p(P)\) by \(\max_K|p|\). Remove the finite-dimensional spectral space at the points outside a sufficiently small neighborhood of \(K\). Thus
\[
        \|E_ru\|=\|E_r p(P) E_{r-kl}u\|
                        \le (\max_K |p|+\epsilon)\|E_{r-kl}u\|
\]
at large \(r\). Iteration proves \(\vartheta^l\le t(K,z)\), including the zero case, where \(t\) is the asymptotic best normalized polynomial error in RCp. A linear test gives \(t<1\) outside the convex hull, and a polynomial killing a finite \(K\) gives zero there. Infinite \(K\) of capacity zero also gives zero by the Fekete bound below.

**An interval comparison for a general real compact set.** By reflection and translation we may assume \(K\subset(-\infty,0]\), \(\max K=0\) and \(z=D>0\). Put \(c=\operatorname{cap}K\). If \(c=0\), the normalized Fekete-polynomial argument in RCp gives \(\vartheta=0\), so assume \(c>0\). Write \(\mu\) for the equilibrium probability. The claims needed from [Saff, Theorems 1.12 and 1.18](https://pages.cs.wisc.edu/~deboor/sat/papers/14/14.pdf#page=12) are
\[
 \begin{split}
      &\int_K\log|w-x|\,d\mu(x)\ge\log c
                                     \qquad(w\in\mathbb C),\\
      &\|F_k\|_K^{1/k}\to c,\qquad
        |F_k(D)|^{1/k}\to
                        \exp\left(\int\log|D-x|\,d\mu(x)\right)
 \end{split}
\]
for the monic Fekete polynomials. The first is the sign convention of Frostman's inequality with logarithm of the distance. The second is valid since \(D\) is in the unbounded component. The precise statements occur on PDF pages 10, 12 and 13. Put
\[
              g(w)=\int\log|w-x|\,d\mu(x)-\log c .
\]
The polynomial tests \(F_k/F_k(D)\) give
\[
                             \vartheta^l\le t(K,D)\le e^{-g(D)}.
\]

For completeness a direct one-variable argument gives a stronger estimate of \(g(D)\) than the bound by distance alone. On the slit plane \(\mathbb C\setminus(-\infty,0]\), form the analytic function
\[
           H(w)=\int\log(w-x)\,d\mu(x)-\log c
\]
with the principal logarithm. Its real part is \(g(w)\ge0\). It is strictly positive there by the strong minimum principle and growth at infinity. Its imaginary part is between \(0\) and \(\pi\) in the upper half-plane, with the negative interval in the lower half-plane. Therefore
\[
              F(w)=2\sqrt c\,\sinh(H(w)/2)
\]
has strictly positive real part on the slit plane. This uses
\(\operatorname{Re}\sinh(a+ib)=\sinh(a)\cos b\), with \(a>0\) and \(|b|<\pi/2\). On the right half-plane define \(G(\zeta)=F(\zeta^2)\). This holomorphic self-map of the right half-plane is real positive on the positive ray, and \(G(t)/t\to1\) as \(t\to+\infty\) by the expansion of \(H\) there.

For \(0<x<t\), the disk Schwarz lemma applied after sending \(t\) and \(G(t)\) to zero by the two half-plane Möbius maps gives
\[
            \left|\frac{G(x)-G(t)}{G(x)+G(t)}\right|
                                \le\frac{t-x}{t+x}.
\]
Rearranging gives \(G(x)\ge (x/t)G(t)\), so \(G(x)\ge x\). In particular
\[
                  2\sqrt c\,\sinh(g(D)/2)\ge\sqrt D.
\]
Write \(q=e^{-g(D)}\in(0,1)\). Squaring and rearranging gives \(c\ge D q/(1-q)^2\). Monotonicity of \(q/(1-q)^2\) proves (ACp1).

**Sharpness and hidden capacity.** For an interval \(K=[a,b]\), \(0\le a<b<1\), the rescaled Chebyshev minimax calculation gives
\[
           t(K,1)=\frac{\sqrt{1-a}-\sqrt{1-b}}
                         {\sqrt{1-a}+\sqrt{1-b}},\qquad
                     \operatorname{cap}K=(b-a)/4 .
\]
For the capacity use the monic Chebyshev asymptotics from the same fundamental theorem. The identity \((1-b)t/(1-t)^2=(b-a)/4\) proves sharpness in the chains of RCp. This does not claim that such a chain matches an arbitrary given smooth record. For (ACp2), the reached part of \(P_i\) is compact. On the whole space each step has upper essential endpoint \(\le\beta_i\). A single added point at zero has no effect on capacity since finite-energy probabilities are nonatomic. Apply (ACp1) at \(z=1\) and \(l=1\). RE1 and boundedness of the probe ensure the stationary exterior rate is positive.

## 7. Checking the general Jacobi equality construction

I also checked the construction of (RCp3) for infinite, finite and polar \(K\subset[0,1)\). In the infinite case the uniformly weighted Fekete lists with weights of order \(1/(k+1)^2\) give at least \(c_0/(k+1)^3\) mass per node of the order-\(k\) interpolation list. The corresponding basis polynomials have modulus at most one on \(K\) by Vandermonde maximality. Summing the \(k+1\) evaluation bounds yields the exponent \(5/2\) in (RCp4). The prescribed isolated points are made accumulation points by external sequences of additional atoms without any other accumulation set, by the stated distance schedule. Endpoints at zero can use sequences from the right. Since \(b>\max K\) in that construction is strictly below one, the atom at one is isolated.

In the orthonormal polynomial basis of the resulting measure \(\omega\), the tridiagonal matrix for multiplication by \(x\) is bounded, self-adjoint and positive semidefinite, with nonnegative diagonal and positive off-diagonals by leading-coefficient comparison. Every finite polynomial compression has top eigenvalue strictly below one. Otherwise a nonzero polynomial would vanish on the infinite support below one. The determinant recursion therefore gives strictly positive values \(p_j(1)\). The resulting unit eigenvector \(v_j=\sqrt{a_0}p_j(1)\) defines positive stationary masses by squaring, and conjugation to probability coordinates is an exact reversible stochastic transition. Its nonisolated spectral points are precisely \(K\) and every isolated point is simple by cyclicity.

The exterior norm is the best degree-\(k\) approximation error to the normalized singleton indicator of one. Every candidate either has error at least \(1/2\) at this atom in the \(L^2(\omega)\) norm, or has value at one of absolute size at least \(1/(2\sqrt{a_0})\). In the second case (RCp4) supplies the lower bound \(c(k+1)^{-5/2}t_k(K,1)\). Together with the exterior recurrence this gives the exact root limit. For finite or polar \(K\) the upper estimate already gives zero. Finally an arbitrary single exterior \(z\notin K\), including a bounded gap in the real line, has the direct lower estimate of RCp2 by the Fekete-polynomial bound \(|F_k(z)|\ge\operatorname{dist}(z,K)^k\). The stronger one-sided estimate (ACp1) specifically uses a half-line containing the whole essential spectrum.
