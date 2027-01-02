# One measured differential direction can hide a point–line duality

**Strongest result.** Sections 9–10 give at least \(2^k\) pairwise nonisometric cyclic analytic realizations under one binary likelihood of gradient rank one in dimension \(5k\), and of any fixed rank \(r\) in dimension \(5k+r-1\). Three ordinary branches distinguish the alternatives. The observed quotient stays a circle in the rank-one family. The construction uses hidden metric variation and a smooth-to-analytic cyclicity lemma in §8.

## 1. Main result and scope

**Theorem MT.** There are two closed connected real analytic ordinary heat manifolds of dimension five, **nonisometric even without marks**, having the same stationary words at every schedule of positive times for one common analytic binary likelihood. Both word spaces are cyclic. Their gradient rank is **one**, and the coarsest marked submetry [QW](quotient.md) is precisely a circle. The two alternatives are distinguished by three branches from a common stationary root. There is also a separate analytic construction of rank two. Sections 2–6 give the smooth rank-one construction and §8 makes it analytic.

The mechanism retains the three projective generators of [SD](small-dual.md) while hiding two directions of the base itself from the gradient algebra. The new step is to recover them through vertical differential operators carried along just one measured direction. We first give the construction and prove cyclicity. We then remove accidental unmarked symmetry. No statement of a four-dimensional counterexample follows.

## 2. A divergence-free frame with hidden variables

Use angle coordinates \(x,y,z\) of period \(2\pi\) on \(X=\mathbb T^3\). Set \(Y=\mathbb{RP}^2\) with the unit round metric. Write \(S_1,S_2,S_3\), \(Y_i\) and \(D_i\) for the matrices, vector fields and half-density derivatives in [SD, §1](small-dual.md). Use \(s_1=y,\ s_2=z\), write \(\partial_j=\partial_{s_j}\), and choose
\[
 \begin{gathered}
    0<\delta<1,\quad b=\sqrt{1-\delta^2},\qquad
    \chi=u(y)+v(z),\\
    a=(p_1,p_2,b)=(\delta\cos\chi,\delta\sin\chi,b).
 \end{gathered}
\]
The analytic angular maps \(u,v\) will have strictly positive derivatives, close to \(3,1\) respectively. They need only be defined modulo \(2\pi\), with the indicated windings. For a smooth periodic \(R(x)\in SL_2(\mathbb R)\) use as an orthonormal frame on \(X\)
\[
      X_i=p_i\partial_x+\sum_{j=1}^2 R_{ij}(x)\partial_j
                  \quad(i=1,2),\qquad X_3=b\partial_x .          \tag{MT1}
\]
Its determinant is constant \(b\). Thus volume is constant in the angle coordinates and all three fields are divergence free. The map to the \(x\)-circle is a Riemannian submersion since \(|a|=1\).

On \(X\times Y\) use the cometric
\[
          g_\pm^{-1}=\sum_{i=1}^3
              (X_i\pm\epsilon Y_i)^{\otimes2}+g_Y^{-1},
                       \qquad \epsilon>0 .
\]
The volume probability is product and the nonpositive Laplacian is
\[
      \Delta_\pm=\sum_i X_i^2+\Delta_Y
          \pm2\epsilon\sum_i X_i D_i+
                    \epsilon^2(\sum_i D_i^2+3/2).
                                                                    \tag{MT2}
\]
Exactly as in SD, the harmonic sign operator \(U\), with signs \((-1)^j\) in degree \(2j\) of \(Y\), fixes the unit and intertwines all heat and base multiplications. In particular the word laws agree for the single mark
\[
                   F(x)=\tfrac12+\tfrac14(\cos x+
                                                 \tfrac1{100}\sin2x).
\]
The gradient expressions are functions only of \(x\) and separate that circle. At regular points equal expressions give the same jets of the squared gradient as a function of the scalar coordinate, hence the same germ by analyticity. A preserving local isometry then extends on the circle. The first harmonic forces zero translation and the second excludes reflection. The two critical points are separated by their values, since the small perturbation preserves the two simple critical points by the first and second derivative bounds. The ball argument of [QD](quotient.md) now gives exactly this marked circle as QW.

## 3. The vertically transported operators

It suffices to prove cyclicity on the plus side. Let \(P\) be orthogonal projection onto the word span there. It commutes with the heat, maps smooth functions continuously into smooth functions by the graph norms of the Laplace powers, and commutes with every \(x\)-multiplier by the gradient argument. Use the projection version of [F1–F2](family.md). In brief, \(P\) acts on each fiber \(\mathbb T^2\times Y\) by a contraction \(P_x\) preserving smooth functions and the unit. Localize the \(L^2\) inequality by base multipliers to obtain it on every fiber by continuity, and extend fiber inputs smoothly to the product. The first Laplace commutator intertwines the half-density derivative of the horizontal lift. Its flow identifies \(P_x\) with \(P_0\) by conjugation, so proving \(P_0=I\) suffices. Subtracting the square of this horizontal derivative from the total Laplacian gives a vertical operator \(B(x)\). Transporting \(B(x)\) by horizontal half-density pullback to \(0\) gives an operator commuting with \(P_0\) on smooth functions.

For a vector \(A=(A_i)\) put \(D_A=\sum A_iD_i\), using coefficients depending only on \(y,z\) when applicable. The horizontal derivative is
\[
       \partial_x+\sum_{i,j\le2} R_{ij} L_{ij}+\epsilon D_a,
             \qquad L_{ij}=p_i\partial_j+\tfrac12(\partial_jp_i).
\]
At any point with \(R'=0\) write \(B_R\) for the vertical operator there. Expanding (MT2) gives the polynomial in the matrix entries
\[
 \begin{split}
  B_R={}&\Delta_Y+\epsilon^2(\sum_iD_i^2+\tfrac32-D_a^2)\\
        &+2\epsilon\sum_{i,j\le2} R_{ij}
           \left(D_{e_i-p_i a}\partial_j+
                              \tfrac12 D_{\partial_j(e_i-p_i a)}\right)\\
        &+\sum_{i,l,j,k\le2}R_{ij}R_{lk}
                         (\delta_{il}\partial_j\partial_k-L_{ij}L_{lk}),
 \end{split}                                                        \tag{MT3}
\]
where \(e_i\) denotes a coordinate vector in \(\mathbb R^3\). The displayed \(B_R\) acts in fixed fiber coordinates. It remains to obtain all its matrix parameters as if the transport to the endpoint were the identity.

## 4. One smooth path supplies all the matrix parameters

Choose a bounded sequence of nonzero trace-free \(2\times2\) matrices \(A_n\) taking every member of a countable dense subset of the unit ball infinitely often. Include the diagonal matrix \(A_*=\operatorname{diag}(1,-1)\) infinitely often. Take a smooth cutoff \(\psi\) supported on \([-1,1]\), positive on the interior and identically one near zero. For all sufficiently large \(n\) set
\[
    s_n=2^{-n},\quad w_n=\exp(-1/s_n^2),\quad
    t_n=\exp(-1/w_n),\qquad
    R(x)=\exp\left(t_n\psi((x-s_n)/w_n)A_n\right)
\]
on \(|x-s_n|\le w_n\). Elsewhere take \(R=I\). These intervals are disjoint. The derivative bounds \(O_j(t_n w_n^{-j})\) give smoothness and flatness of \(R-I\) at zero. The norm bound on the sequence is allowed to accommodate \(A_*\).

**Lemma MT1.** On smooth functions of the fiber at zero, \(P_0\) commutes with \(B_R\) for every constant \(R\in SL_2(\mathbb R)\).

**Proof.** For a fixed repeated matrix \(A\), define \(\mathcal B_A(s,w,t)\) by transporting \(B_{\exp(tA)}\) from \(s\) back to zero with all other perturbations omitted. More precisely use the constant horizontal field for length \(s-w\), followed by the variable coefficient \(\exp(t\psi(\theta)A)\) over \(-1\le\theta\le0\), multiplying the horizontal evolution equation there by \(w\). For \(0<w<s\) this is precisely the single perturbation transport. This formula also extends across zero in all three parameters. At \(s=w=0\) the transport is identity.

The transported coefficients are jointly real analytic in \((s,w,t)\) near the origin with values in every fixed smooth seminorm on the fiber. Indeed the constant flow has analytic coefficients there. On the rescaled interval the vector field, its divergence and their space derivatives extend holomorphically in the space variables and small complex \(w,t\), uniformly in the bounded cutoff value \(\psi(\theta)\). Picard iteration for small \(w\) on slightly smaller complex coordinate neighborhoods gives holomorphic parameter dependence of the flow, its inverse and the Jacobian factors. Cauchy estimates give the dependence in each required derivative. A finite analytic atlas suffices by compactness. This uses no analyticity of the cutoff in its own variable.

At the actual endpoint \(s_n\) with \(A_n=A\), the transported operator differs from \(\mathcal B_A(s_n,w_n,t_n)\) by \(O_j(\sum_{l>n} t_l w_l)\) in each fixed coefficient seminorm. Indeed all earlier perturbations along the path lie at smaller positive \(x\), and their integrated effect on the transport and its fiber derivatives has this bound by the smooth flow equations. No base derivatives of \(R\) are needed in that estimate and at the endpoint \(R'=0\). The error is \(o(t_n^D)\) for every fixed \(D\), since \(w_{n+1}=w_n^4\).

Pair the commutator of \(P_0\) and \(\mathcal B_A\) against arbitrary fixed smooth tests. This yields an analytic scalar \(G(s,w,t)\), and
\(G(s_n,w_n,t_n)=o(t_n^D)\)
for every \(D\) on the selected subsequence, by commutation with the actual transports. Such an analytic germ is identically zero. Otherwise take the first nonzero coefficient in powers of \(t\), then the first nonzero coefficient of that function in powers of \(w\), then its first power of \(s\). The term \(c t^l w^j s^i\) dominates all remaining terms along the sequence, since \(w_n\) is smaller than every power of \(s_n\) and \(t_n\) smaller than every power of \(w_n\). This contradicts the estimate for \(D=l+1\).

Taking \(s=w=0\) proves the desired scalar commutation on \(\exp(tA)\) near \(t=0\), hence for all \(t\) by the polynomial formula (MT3). Density gives an open neighborhood in \(SL_2(\mathbb R)\), and analytic continuation on the connected group gives every constant matrix. This proves MT1. \(\square\)

Taking \(R\) and \(-R\) separately extracts the linear terms in (MT3), since determinant-one matrices span all matrices. Each pure square coefficient \(R_{ij}^2\) of the quadratic part also commutes with \(P_0\). Vary that single entry along a determinant-one affine line with zero complementary diagonal minor. For an off-diagonal entry one may use the identity plus a shear and for a diagonal entry use the quarter-turn matrix plus that single varying entry. Consequently the following operators commute with \(P_0\):
\[
 \begin{split}
   C_{ij}&=D_{e_i-p_i a}\partial_j+
                             \tfrac12 D_{\partial_j(e_i-p_i a)},
                                       \quad i,j=1,2,\\
   H_j&=\sum_{i=1}^2(\partial_j^2-L_{ij}^2)
         =(2-\delta^2)\partial_j^2+
                         \tfrac{\delta^2}{4}(\partial_j\chi)^2 .
 \end{split}                                                        \tag{MT4}
\]
The last identity uses \(p_1^2+p_2^2=\delta^2\). Thus \(H_1,H_2\) are scalar one-variable periodic Schrödinger operators on the hidden angles, acting as identity on the projective factor.

## 5. Analytic angular choices and cyclicity

We choose \(u',v'\) so that each \(H_j\) has simple spectrum and the constant has nonzero inner product with every eigenfunction. This can be done arbitrarily close in smooth topology to
\[
                  u'(y)=3+\eta\cos y,\qquad v'(z)=1,              \tag{MT5}
\]
with a fixed small \(0<\eta<1/20\), taking \(u(0)=v(0)=0\) and fixing the two indicated means.

Here are details of existence. For a constant positive leading coefficient, use the space of real periodic potentials analytic on a fixed narrow strip and continuous to its closure, with the uniform norm. Requiring simplicity and nonzero constant overlaps through any fixed number of eigenfunctions is open dense there. Indeed a double eigenspace of a second-order circle operator splits to first order under a suitable trigonometric potential perturbation. For independent real orthonormal functions \(\phi_1,\phi_2\), the matrices \(\int b\phi_i\phi_j\) cannot all be scalar as the real trigonometric polynomials \(b\) vary, by density and the nonzero product on some interval. For a simple normalized eigenfunction \(\phi\) orthogonal to \(1\), the derivative of its constant overlap in potential direction \(b\) is
\[
                    \langle(\lambda-H)^{-1}_{\phi^\perp}1,
                                                          b\phi\rangle .
\]
This is nonzero for suitable trigonometric \(b\), since the first factor is nonzero and \(\phi\) has isolated zeros. The perturbation formulas follow by restricting to the isolated spectral subspace using a resolvent contour and differentiating the eigen-equation. The contour projection varies analytically by the Neumann series for bounded perturbations. Successively handle the finite list, retaining the open conditions already imposed, and apply Baire. Start with the positive potentials from (MT5). A final small scalar addition to each potential sets the mean of \(2\sqrt V/\delta\) to its prescribed winding by strict monotonicity, keeping both positivity and eigenvectors unchanged. Uniform closeness in the strip controls all required finite real derivatives. In particular neither derivative is constant since that would contradict simplicity.

Write \(h=h_1(y)h_2(z)\) for any normalized real product of eigenfunctions of the two \(H_j\)'s. The joint projections onto \(h\otimes L^2(Y)\) commute with \(P_0\) by (MT4), since smooth vectors are a core, or by pairing against the individual product eigenfunctions. The constant gives a nonzero component in each such block. Hence \(P_0\) fixes every function of \(y,z\) alone.

Suppose for some smooth projective function \(\varphi\) the projection fixes every \(g(y,z)\varphi\). Apply \(C_{ij}\) to these vectors for smooth \(g\), then project to the block of \(h\). The resulting vertical functions span
\[
                      h\,D_w\varphi,\qquad w\in\mathbb R^3 .
\]
Indeed by integration by parts the possible coefficient vectors \(w\) are spanned by the integrals of \(g\) against
\[
       -(\partial_j h)(e_i-p_i a)-\tfrac12 h\,\partial_j(e_i-p_i a)
                                   \quad(i,j=1,2).
\]
If \(w_*\) annihilates this span, then for \(i=1,2\)
\[
              h^2 \big((w_*)_i-p_i\langle w_*,a\rangle\big)
                                       \quad\text{is constant}.    \tag{MT6}
\]
If \(h\) has a zero the constants vanish. If it never vanishes and a constant is nonzero, \(h^2\) is a function of \(\chi=u(y)+v(z)\) alone. A strictly positive product of functions of \(y,z\) separately with this property is constant: take logarithms and a mixed derivative, using \(u'v'>0\), then periodicity. It would make each one-variable eigenfunction constant, impossible for the chosen nonconstant potentials. Thus both constants vanish. On the dense nonzero locus, hence everywhere, the first two coordinates of \(w_*\) must be parallel to \((p_1,p_2)\) at every angle. They vanish, and \(b>0\) gives \((w_*)_3=0\). This proves the span claim.

The product eigenbasis is complete. We have proved the induction from \(\varphi\) to all \(D_i\varphi\), starting at \(1\). Their Lie brackets supply the three infinitesimal rotations and the full symmetric trace-free generators as in SD. The harmonic raising argument of [T, §3](transplant.md) gives all projective harmonics, hence \(P_0=I\). Horizontal transport now gives \(P=I\), and the unitary \(U\) proves cyclicity on the other side too.

In particular these two models are already distinct as marked manifolds. Any marking-preserving isometry would give a positive unital operator on \(L^2\) intertwining the words. By cyclicity it must equal \(U\), which sends a squared projective coordinate to \(2/3\) minus that square. Moreover three arms distinguish the two models. If the three-arm trilinear forms agreed on all ordinary columns they would agree on all smooth functions by simultaneous smooth approximation of columns, as in [BT, §7.1](branches.md). Nondegeneracy of the third test argument and surjectivity would give multiplicativity of \(U\), a contradiction. Two arms agree by ordinary heat reversal.

## 6. Removing the unmarked isometry

Choose \(\delta\) sufficiently small in advance and then the angular maps close enough to (MT5) in \(C^4\). Start the perturbation sequence sufficiently far out. Then every eigenvalue of the Ricci endomorphism on \(X\) is below one, since the frame metric is arbitrarily close in \(C^2\) to flat when \(\delta\) and the first two derivatives of \(R-I\), including order zero, are small.

**There is no nonzero Killing field on \(X\).** On a constant slab \(R=\operatorname{diag}(e^t,e^{-t})\), the only nonzero bracket of the three frame fields up to reversal is \([X_1,X_2]=\kappa_t X_3\), with
\[
       \kappa_t=\frac{\delta}{b}
                  (e^t u'(y)\cos\chi+e^{-t}v'(z)\sin\chi).
\]
The scalar curvature is \(-\kappa_t^2/2\). Indeed the Koszul formula gives sectional curvatures \(-3\kappa_t^2/4,\kappa_t^2/4,\kappa_t^2/4\). The derivatives of the bracket coefficient do not enter these three sectional curvatures.

On the unperturbed negative \(x\) slab the scalar curvature and the squared norm of its gradient have independent differentials somewhere in the two hidden angles. To verify this at (MT5), set \(y=z=0\), \(A=u'(0)\), \(g=u'\cos\chi+v'\sin\chi\). Then \(g=A,\ (g_y,g_z)=(A,1)\). Differentiating the squared norm \(g_y^2+g_z^2\) along \(\partial_y-A\partial_z\) gives \(2A u'''(0)\ne0\), since the phase derivative in that direction vanishes. These are the metric gradient norms for functions independent of \(x\) on this slab. The assertion persists under the indicated perturbations.

A Killing field must therefore be a multiple of \(\partial_x\) on some open subset of the slab, and the coefficient is constant by the Killing identity since \(\partial_x\) itself is Killing there. By uniqueness of Killing fields from a germ it equals that multiple on the whole connected negative slab. If nonzero, rescale so it equals \(\partial_x\) there, hence along the compact slice \(x=0\). Its local isometry flow then moves the whole slice onto graphs transverse to \(\partial_x\). More precisely, every orbit starting at that slice meets each sufficiently small slice \(x=s>0\) exactly once locally, and the resulting correspondence is onto by the flow box around the compact slice. Scalar curvature is constant along these orbits, so its range on every such slice must be unchanged.

For infinitely many arbitrarily small positive \(s=s_n\) the plateau has \(t=t_n>0\) as above. The maximum of \(|\kappa_t|\) there strictly exceeds the maximum at zero. Indeed \(|u'\cos\chi+v'\sin\chi|\) attains at least \(2.8\) by taking \(\chi=0\), while \(|v'\sin\chi|<1.1\). At any maximizer the derivative in \(t\) of the absolute value at zero is at least \(2.8-2(1.1)>0\). This contradicts the fixed scalar-curvature range. There is no nonzero Killing field.

**No isometry of \(X\) reverses \(X_3\).** The zero set of \(\mathcal L_{\partial_x}g_X\) is \(\{R'=0\}\times\mathbb T^2\). In fact the differentiated cometric blocks are the derivatives of \(R^\top R\) and \(p^\top R\), \(p=(p_1,p_2)\). If both vanish then \(R'R^{-1}\) is skew and annihilated on the left by the nonzero \(p\), hence zero. Choose \(\psi\) in §4 strictly increasing on \((-1,-1/2)\), constant on \([-1/2,1/2]\), and strictly decreasing on \((1/2,1)\), with nonzero derivatives on the two open transition intervals. The boundary of the nonzero support of \(R'\) has a unique accumulation point at zero, approached only from the positive side. An isometry reversing \(X_3=b\partial_x\) would act along each \(x\)-circle by \(x\mapsto -x+c(y,z)\), taking that circle to another such circle. It would preserve the indicated zero set. The accumulation point forces \(c=0\) modulo \(2\pi\), and the one-sided transition intervals exclude this reflection.

**The total metrics.** If they were isometric for a sequence \(\epsilon\downarrow0\), [the first variation identity (T5)](transplant.md) would give a limiting product isometry \(A\times B\) with the two first variations equal up to a Lie derivative. The product splitting follows from the Ricci eigenvalue one on the round projective plane and the strict bound on \(X\). The first variations are pure mixed tensors, opposite in sign, with terms proportional to \(\sum_i \theta_i\,dq_{S_i}\), where \(\theta_i\) is the coframe of (MT1). As in SD, a pure mixed Lie derivative has zero base field, since that field is Killing on \(X\) at every fixed projective point. Its vertical field is Killing at each fixed basepoint. Projecting the mixed terms onto vertical gradients removes its derivatives. Thus the gradient tensor must agree exactly with its negative after the product isometry.

In particular the orthogonal transformation inducing \(B\) preserves the span of the three \(S_i\) under conjugation. In that span the only nonzero matrices with a repeated eigenvalue are multiples of \(S_3\). Indeed rotate the first two coordinates to align the off-diagonal vector on the first axis. One eigenvalue is the second diagonal entry, and the other two strictly straddle it if the off-diagonal vector is nonzero. Conjugation therefore fixes \(S_3\) by its asymmetric spectrum and preserves its trace-orthogonal complement. Comparing the \(S_3\) component in the gradient tensor identity forces \(A^*\theta_3=-\theta_3\), excluded above. This proves unmarked nonisometry for all sufficiently small \(\epsilon>0\), completing the rank-one assertion. \(\square\)

## 7. An analytic rank-two pair

Write \(X=\mathbb T^2_{x_1,x_2}\times S^1_y\). Start with a rectangular flat two-torus metric \(h_0\) with distinct lengths and parallel orthonormal frame \(E_1,E_2\). Let
\[
 \begin{split}
    w(s)&=(1-\cos s)^{10}(2+\sin s),\\
    r(x)&=\exp\big(\eta(w(x_1)+w(x_2))\big),\qquad
                       g_X=r^{-2}h_0+r^2dy^2,\\
    e_1&=rE_1,\quad e_2=rE_2,\quad e_3=r^{-1}\partial_y .
 \end{split}
\]
The three orthonormal fields are divergence free for the volume with density \(r^{-1}\) relative to the flat product. The first two project to an orthonormal frame on the observed \(r^{-2}h_0\) torus. All derivatives of \(r-1\) of order less than twenty vanish at the origin. Take \(\eta>0\) small enough to keep the Ricci eigenvalues below one.

Fix \(c,d>0,\ c^2+d^2=1\). In the coefficient space of \(S_1,S_2,S_3\) use the orthonormal triple
\[
        A=cS_1+dS_3,\qquad B=S_2,\qquad C=-dS_1+cS_3 .
\]
Here orthonormality concerns the **coefficients**, since the displayed SD matrices need not have equal trace norms. Take positive analytic functions \(a(y),b(y)\) given by
\[
             a^2=\tfrac12+\tfrac18(\cos y+\tfrac1{100}\sin2y),
                         \qquad b^2=1-a^2 .
\]
In the rows of the frame \(e_1,e_2,e_3\) respectively use the projective matrices
\[
             U_1=aA+bB,\qquad U_2=-bA+aB,\qquad U_3=C .
\]
More precisely, put \(g_\pm^{-1}=\sum_i(e_i\pm\epsilon Y_{U_i})^{\otimes2}+g_Y^{-1}\) with \(Y\) again the round projective plane. Since the coefficient matrix is orthogonal, this is the SD formula for the frame obtained by combining the \(e_i\)'s with its columns. The variable entries occur only on the two rows transverse to \(y\), so that frame is still divergence free. The same harmonic sign unitary intertwines words. Use a single analytic binary basic function of \(x_1,x_2\) whose gradient expressions separate the observed torus, supplied by [SD, §2](small-dual.md). The gradient rank and QW dimension are exactly two.

### 7.1. Recovering the remaining angle by a vertical operator identity

Let \(P\) be projection onto the plus word span. Localize over the two-torus as in §3. It commutes with the half-density derivatives of the horizontal lifts of \(e_1,e_2\), with their brackets and with the operators obtained by subtracting the lifts of the projected brackets. Restrict the resulting vertical fields to the fiber over the origin. In any bracket expression of length at most ten their values there are the ones for \(r=1\), by the stated jets. In that flat calculation the \(U_i\)'s depend only on \(y\), and only the projective coordinates are differentiated vertically. Thus on this fiber \(P_0\) commutes with the projective half-density derivatives of the iterated matrix brackets of \(U_1,U_2\) of lengths two through ten, with harmless scalar factors and possible bracket sign reversal. It also commutes with all further brackets among these vertical operators. In particular \(K=[A,B]=[U_1,U_2]\) is constant and available in this sense.

On the round sphere cover write \(s=\sqrt3/2,\ L=(4d^2+c^2)^{1/2}\). The skew matrix \(K\) has entries \(K_{12}=c s^2,\ K_{23}=2d s^2,\ K_{13}=0\). Its axis and a perpendicular direction are
\[
                n=(2d,0,c)/L,\qquad m=(c,0,-2d)/L.
\]
Let \(e\) be the second standard coordinate vector, and \(S_{uv}=uv^\top+vu^\top\). The weight-one plane for the adjoint rotation with axis \(n\) in the symmetric trace-free matrices is spanned by \(S_{nm},S_{ne}\). The weight-two plane is the trace-free symmetric plane on \(n^\perp\). Both weight projections of each \(U_i\) are available by taking linear combinations of \(\mathrm{ad}_K^2U_i\) and \(\mathrm{ad}_K^4U_i\), since the two nonzero eigenvalues of the squared adjoint are distinct, and these two expressions have bracket lengths five and nine. The weight-one parts of \(A,B\) are
\[
                \frac{c^3s}{L^2}S_{nm},\qquad
                \frac{cs}{L} S_{ne}.
\]
Indeed these are the \(n,m\) and \(n,e\) entries in this basis. The coefficients are positive and unequal. Up to a fixed scalar the operation \(\mathrm{ad}_K\) rotates the weight-one plane by a right angle. Combining the weight-one part of \(U_1\) with that rotation of the weight-one part of \(U_2\) isolates \(aS_{nm}\) and \(bS_{ne}\) separately, by the inequality of their coefficients. Rotation gives also \(aS_{ne}, bS_{nm}\).

A further bracket gives \(a^2 K\) up to a constant. For any available nonzero-weight term \(V\), applying \(\mathrm{ad}_{a^2 K}\mathrm{ad}_K\) to it produces a nonzero constant times \(a^2 V\). This uses only projective differentiation. Therefore one can multiply each such term by arbitrary polynomials in \(a^2\). One can also use smooth limits of their coefficients, since the projection preserves the smooth topology. In particular \(a,b,1/a,1/b\) are permitted scalar factors by smooth polynomial approximation on the compact subinterval of \((0,1)\) containing the range of \(a^2\).

We have recovered the two constant weight-one generators. Similarly the weight-two component of \(B\) is recovered by the combination \(bU_1+aU_2\) after projecting to weight two. That component is nonzero since \(m^\top B e=-2ds/L\ne0\). Rotating supplies the other weight-two direction. Together these generators and their brackets give all trace-free matrices: in the basis \(n,m,e\) they include all three symmetric off-diagonal entries, whose commutators give the skew entries and then the diagonal differences. Each generator can also be obtained with the factor \(a^2\), by inserting this factor in one of its bracket inputs.

Use the projective identity of [TR](transplant.md), for a trace-orthonormal symmetric trace-free basis \(T_j\) and the three standard unit-speed rotation generators \(K_l\):
\[
           \sum_jD_{T_j}^2-\tfrac12\sum_l D_{K_l}^2=-\tfrac32 I .
\]
Inserting \(a^2\) in one factor of each square shows that \(P_0\) commutes with the **multiplier** \(a^2(y)\). The horizontal transports over the observed torus keep \(y\) fixed, so the original \(P\) commutes with this multiplier on the whole manifold. At fixed \(x_1,x_2\) the gradient product of two functions of \(y\) alone is \(r^{-2}\) times the ordinary circle pairing. Since the base multipliers are already available, the gradient argument at the start of this note recovers every continuous \(y\)-multiplier. Thus \(P_0\) fixes every function of \(y\). The constant projective generators and harmonic raising give all fiber functions, proving cyclicity.

### 7.2. Distinct even without the observations

The scalar curvature of \(g_X=r^{-2}h_0+r^2dy^2\) is \(-2|dr|_{h_0}^2\), by the conformal scalar-curvature formula in dimension two followed by the warped-circle term \(-2r^{-1}\Delta_{r^{-2}h_0}r\). This curvature and the squared norm of its differential have independent differentials somewhere. Indeed their lowest nonconstant homogeneous Taylor terms at zero are respectively nonzero sums of the pure powers of \(x_1,x_2\) of degrees \(38\) and \(74\), with both coefficients nonzero in each sum. Their Jacobian is not the zero polynomial. Consequently every Killing field is vertical on an open patch and then a constant multiple of \(\partial_y\) everywhere by the Killing equation and uniqueness. Any isometry therefore takes the circle orbits to circle orbits. The induced base isometry preserves \(r\) by the orbit lengths, hence preserves the rectangular flat metric. It can only act by coordinate signs and translations. The unique minimum of \(r\) excludes translations, and the odd part of \(w\) excludes each sign reversal. Thus the base isometry is identity, with the horizontal frame preserved.

Apply the same limiting product and first variation argument as in §6. On projecting the mixed component onto projective gradients in a horizontal base direction, the base Killing fields, which are purely vertical in \(X\to\mathbb T^2\), make zero contribution. The projective Killing terms again disappear by integration against gradients. The first horizontal component would therefore require \(U_1(y)\) to be orthogonally conjugate to the negative of \(U_1(y')\) at a corresponding angle. But every matrix \(t_1S_1+t_2S_2+t_3S_3\) with \(t_3>0\) has strictly negative determinant, as is immediate by expansion along its third row. Here \(t_3=ad>0\) at every angle. This excludes the required conjugacy and proves the analytic rank-two version. \(\square\)

## 8. The rank-one example can also be made analytic

There is a useful way to preserve the conclusion of a smooth localization construction without requiring that its compactly supported perturbations survive analyticity.

**Lemma MT2.** Let \(g_t\), \(0\le t\le1\), be metrics on a fixed closed manifold with common volume probability, continuous at zero in \(C^\infty\), real analytic in \(t>0\) as maps into \(C^2\), with uniformly bounded first parameter derivative of their coefficients. Fix bounded real marks, independent of \(t\). If the word space for \(g_0\) is cyclic, the word space for \(g_t\) is cyclic for all \(0<t<1\) outside a countable set.

**Proof.** Use the compact resolvent \(K_t=(1-\Delta_{g_t})^{-1}\) instead of a heat step. The cyclic subspace is identical, since either step is a continuous one-to-one function of the other on the compact spectral interval, including the spectral accumulation at zero. The resolvents depend continuously in norm at zero and analytically on the open interval by the inverse map on operators from \(H^2\) to \(L^2\), using the common elliptic domain. Hence the word columns in these operators have the same continuity and analyticity.

For each fixed low energy bound the projection of the word span onto the entire corresponding finite cluster is onto for sufficiently small \(t\). Indeed increase the bound slightly into a spectral gap at \(0\), choose a finite list of columns spanning that spectral projection at \(0\), and use continuity of the contour projection and of the list.

For clarity, local analytic orthonormal systems of eigenvectors are available for each isolated cluster at an interior parameter. The contour projection is analytic, and applying it to a basis followed by Gram orthonormalization gives an analytic frame of its range. A real analytic symmetric finite matrix can be diagonalized analytically near each parameter in one real dimension. Subtract the common scalar and divide by the first power of the parameter difference at which a nonscalar coefficient occurs. Split by the distinct eigenspaces of that coefficient using smaller contour projections, and induct on size. A scalar analytic matrix requires no splitting.

Continue a local eigenvalue branch towards zero. Its energy \(\lambda(t)\) cannot diverge on this finite interval: differentiating the energy form on a normalized local eigenvector gives \(|\lambda'|\le C(1+\lambda)\) by uniform ellipticity and the parameter derivative bound. At any putative interior endpoint only a finite cluster is therefore needed, and the local analytic diagonalization extends the branch. In this argument nonidentical analytic branches have isolated crossings. Away from crossings, a block of branches identical as analytic germs defines an analytic spectral subspace which continues analytically through each crossing by the local frame. Indeed on either neighboring interval this subspace is uniquely the eigenspace of the selected eigenvalue, so the continued projection is independent of the chosen frame.

The branches and their multiplicity blocks can be enumerated countably by taking all local clusters over rational parameter centers, then continuing. The same bound works in either direction on the interval, and there are only countably many crossing parameters. For each continued block the low energy argument at zero gives a small positive noncrossing parameter and a finite list of columns spanning the projected block. Choose as many columns as its dimension. Their projected Gram determinant is analytic through the interior parameters and not identically zero, so it vanishes on a countable set only. Discard the union over the blocks and all crossings. At every retained parameter the spectral projection of the word space is onto each eigenspace. The word space reduces the resolvent and is therefore full. \(\square\)

**Application.** Write the smooth \(R\) of §4 as \(\exp S(x)\) using the prescribed trace-free bump exponents on their disjoint intervals and zero elsewhere. Let
\[
                       R_t(x)=\exp\big(e^{t^2\partial_x^2} S(x)\big).
\]
The exponent remains real trace free and is real analytic in \(x\) for \(t>0\), and the metrics retain their product probability, their divergence-free frames, their circle observation and the common harmonic sign intertwiner. The smooth convergence and bounded first parameter derivative follow immediately from the smooth Fourier series for \(S\), and analyticity in the positive parameter follows locally from the Gaussian damping. Fix one small \(\epsilon>0\) for which the original two smooth metrics are unmarked nonisometric. This remains true for all sufficiently small perturbation parameters by compactness of isometries between smoothly convergent compact metrics, using the isometry coordinate equation in [T, §4](transplant.md). Lemma MT2 applies on the plus side, and the sign intertwiner gives cyclicity on the other side. Choosing any sufficiently small retained \(t>0\) gives an **analytic** pair with all rank-one conclusions of MT.

Thus hidden directions in the earlier rank-three ambiguity can be reduced to one observed differential direction in the same least smooth dimension five. A competitor of smaller smooth dimension is excluded by the full Weyl exponent of a cyclic source. The construction does not infer that all competitors of these rank-one and rank-two examples must descend to the displayed pair.

## 9. Unbounded multiplicity at a fixed observed rank of one

**Theorem MM.** For each \(k\ge1\) a single analytic binary law of gradient rank one, with QW equal to a circle, has at least \(2^k\) cyclic closed analytic heat realizations of dimension \(5k\), pairwise nonisometric even after the mark is erased. Each is a least-dimensional smooth realization. Three arms distinguish any two of these alternatives, while ordinary stationary records and all two-arm laws agree. This gives a lower bound on the number of cyclic partners. Whether this list exhausts the cyclic class remains open here.

For \(k=1\) use MT. For \(k\ge2\), use angles \((x_i,y_i,z_i)\) on \(X=\mathbb T^{3k}\) and a round projective plane \(Y_i\) for each \(1\le i\le k\). Write \(x=\sum_i x_i\) modulo \(2\pi\) and \(s_{i1}=y_i,\ s_{i2}=z_i\). Use the same binary \(F(x)\) as in §2. Introduce
\[
  \begin{split}
   \theta_i(t)&=t+\gamma_i\sin t,\qquad 0<\gamma_i<1/4
                                     \quad\text{pairwise distinct},\\
   \chi_i&=u_i(y_i)+v_i(z_i)+\theta_i(x_{i+1}),\\
   p_i&=\delta(\cos\chi_i,\sin\chi_i),\qquad
   a_i=(p_{i1},p_{i2},b),\qquad b=\sqrt{1-\delta^2},
  \end{split}                                                       \tag{MT7}
\]
using cyclic indices and small nonconstant real periodic analytic \(u_i,v_i\) now of **zero** winding. Let \(R_i(x)\) be independent \(SL_2\) matrices depending on the same measured angle, using the construction of §4 with a sequence dense in the product of the Lie algebra balls. Choose the bump as in §6, also analytic on the two open transition intervals, for example using the normalized integral of a positive analytic function vanishing to infinite order at both ends of each interval. Set
\[
      X_{ij}=p_{ij}\partial_{x_i}+\sum_{l=1}^2 R_{i,jl}(x)
                                            \partial_{s_{il}}
                  \quad (j=1,2),\qquad X_{i3}=b\partial_{x_i}.
\]
The combined orthonormal frame has determinant \(b^k\) up to sign and zero divergences, since \(p_i\) is independent of its **own** \(x_i\). The measured cometric has \(|dx|^2=k\). Therefore precisely as before the gradient algebra separates the marked circle with this scale, and that circle is QW.

For a sign pattern \(\sigma_i\in\{\pm1\}\) use the total cometric
\[
        \sum_{i=1}^k\left[\sum_{j=1}^3
             (X_{ij}+\sigma_i\epsilon Y_j^{(i)})^{\otimes2}
                                       +\rho_i g_{Y_i}^{-1}\right]
\]
with positive distinct constants \(\rho_i\), where superscripts indicate the acting projective factor. The product volume probability is unchanged. The expansion (MT2) works separately in each block, so the harmonic signs on the selected factors intertwine all the models. We prove cyclicity on the all-plus model.

### 9.1. Operators on the measured fiber

The fiber over zero consists of hidden angles \(s_{ij}\), projective variables, and the torus
\(W=\{\sum_i x_i=0\}\).
Write \(D_{i,j}\) for \(D_j\) on \(Y_i\), \(D_{i,a_i}=\sum_l a_{il}D_{i,l}\), and \(D_\Sigma=\sum_iD_{i,a_i}\). The horizontal half-density derivative for the **unit** base field is
\[
        k^{-1/2}\left(\sum_i\partial_{x_i}
                 +\sum_{i,j,l} R_{i,jl} L_{i,jl}
                 +\epsilon D_\Sigma\right),\qquad
 L_{i,jl}=p_{ij}\partial_{s_{il}}+\tfrac12(\partial_{s_{il}}p_{ij}).
\]
As in §§3–4, the projected \(P_0\) commutes with each constant-parameter vertical operator obtained by subtracting the square of this derivative and evaluating the \(R_i\)'s as independent constant matrices. The proof of MT1 applies verbatim with the product parameters. In transporting along increasing \(x\), the unit derivative is rescaled by \(1/\sqrt k\) to give speed one in \(x\). In local product coordinates the other \(x_i\) vary smoothly and their analytic dependence causes no change to the estimates.

Each square coefficient, obtained by varying one entry along a determinant-one line and taking the second difference, is
\[
                      \partial_{s_{il}}^2-k^{-1}L_{i,jl}^2 .
                                                                    \tag{MT8}
\]
Summing in \(j\) gives
\[
 H_{il}=(2-\delta^2/k)\partial_{s_{il}}^2
                        +\frac{\delta^2}{4k}(\partial_{s_{il}}\chi_i)^2 .
\]
To extract a linear coefficient first change the signs of **all** \(R_i\) simultaneously and subtract. Independent variation then extracts each linear coefficient, since the linear spans of the differences of determinant-one matrices are full. For \(R_{i,jl}\), its coefficient divided by two is an operator in the angle variables alone, plus
\[
 \epsilon\left(D_{A_{ij}}\partial_{s_{il}}
                +\tfrac12D_{\partial_{s_{il}}A_{ij}}\right),\qquad
          D_{A_{ij}}=D_{i,j}-k^{-1}p_{ij}D_\Sigma .                \tag{MT9}
\]
Indeed the projective contribution comes from the cross term in (MT2) and the anticommutator of \(L_{i,jl}\) and \(D_\Sigma\) in the horizontal square. Terms differentiating in the \(x_i\) with coefficient linear in \(R\) act only on the angular functions, tangent to fixed \(x\) after subtraction. This verifies the formulas without needing an individual horizontal coordinate \(x_i\) as a measured input.

### 9.2. Recovering the relative angles

For each \(u_i,v_i\) choose a small real periodic analytic function in a fixed strip neighborhood of \(\lambda\cos t\), where \(\lambda>0\) is sufficiently small. One can require that \(H_{il}\) has simple spectrum and nonzero constant overlap at every eigenfunction. The proof of §5 still works for these squared derivatives. Indeed if a continuous test \(g\) annihilates every potential variation \(u_i'\varphi'\), then \(g u_i'\) is constant by testing trigonometric polynomials. It vanishes at a zero of \(u_i'\), hence \(g=0\) by density of its nonzero locus. This supplies the same splitting and overlap perturbations, and likewise for \(v_i\). Take the strip neighborhoods small enough that all first derivative sup norms are \(O(\lambda)\) and their squared integrals are bounded below by a fixed multiple of \(\lambda^2\).

As in §5 let \(h\) be any normalized real product eigenfunction of the \(2k\) one-variable operators. The block consisting of \(h\) times functions on \(W\times\prod Y_i\) reduces \(P_0\). The vector \(h\) itself is fixed. By taking linear combinations of (MT8) in the row index, including the corresponding crossed quadratic coefficient, \(P_0\) commutes with
\[
                    (L_{i,11}+i_{\mathbb C}L_{i,21})^2 ,
\]
where \(i_{\mathbb C}=\sqrt{-1}\). For the crossed term, the polynomial restriction to \(SL_2\) leaves the coefficients of products of entries in one column individually determined. Indeed varying along a line with only that column free and the other column fixed in the same direction as the variation extracts the square along any chosen column direction. Polarize. Compression of the displayed operator to the block of \(h\) is a scalar multiple of multiplication by
\(\exp(2 i_{\mathbb C}\theta_i(x_{i+1}))\).
To see that the scalar is nonzero, write \(h_{i1},h_{i2}\) for the two normalized factors in the \(i\)-th block. Integration by parts using the bilinear extension gives the scalar
\[
  -\delta^2
   \left[\int e^{2i_{\mathbb C} u_i}
       (h_{i1}'+ i_{\mathbb C}u_i'h_{i1}/2)^2\right]
   \left[\int e^{2i_{\mathbb C} v_i}h_{i2}^2\right].             \tag{MT10}
\]
The second bracket is \(1+O(\lambda)\). For a nonprincipal \(h_{i1}\), \(\|h_{i1}'\|_2\) is uniformly bounded below by the spectral gap of the unperturbed operator and the \(O(\lambda^2)\) potential bound. The first bracket then has real part comparable to \(\|h_{i1}'\|_2^2\). For the highest-eigenvalue eigenfunction, choose its sign so \(h_{i1}=1+O(\lambda^2)\) in \(C^1\). This follows directly from the one-dimensional equation, the \(O(\lambda^2)\) eigenvalue and potential, and the fixed spectral gap, or by integration twice and normalization. The bracket now equals \(-\frac14\int(u_i')^2+O(\lambda^3)\). These bounds are uniform over the blocks and establish nonvanishing.

The tuple of these phase multipliers separates almost all of \(W\). For each coordinate the two possible lifts modulo \(2\pi\) differ by
\[
              d_i(t)=\theta_i^{-1}(\theta_i(t)+\pi)-t ,
\]
a periodic nonconstant analytic function. A nonempty change of choices would impose \(\sum_i d_i(x_{i+1})=0\) modulo \(2\pi\), with the sum taken only over changed indices. For a proper subset vary one altered and one unaltered coordinate in opposite directions. The resulting relation is not identical. For the whole subset when \(k\ge3\), constancy would force the derivatives of two functions of independently varying coordinates to be equal, hence constant, also impossible. For \(k=2\) use \(d_i'(0)=2\gamma_i/(1-\gamma_i)\) and distinct \(\gamma_i\). The exceptional set is a finite union of null sets of nonidentically vanishing analytic equations on the connected torus \(W\).

Thus \(P_0\) on each block commutes with all \(W\)-multipliers, by measurable functional calculus. Explicitly the continuous phase map has an inverse on a union of compact injective restrictions of full measure, by inner regularity. The conclusion holds on the whole fiber by the orthogonal decomposition. In particular the projection fixes every \(L^2\) function of all angular coordinates of that fiber, independently of the projective variables.

### 9.3. The full product of projective spaces

Suppose \(P_0\) fixes every angular multiple of a smooth projective function \(v\). Apply the linear coefficient (MT9) to such multiples. Subtract the purely angular part, which gives another fixed multiple. On projection to the block of \(h\), the remaining attainable projective derivatives at each fixed point of \(W\) have span described by the argument for (MT6). A tuple of coefficient vectors \(w_i\in\mathbb R^3\) is perpendicular to their span exactly if for \(j=1,2\)
\[
        h_i^2\left((w_i)_j-\frac1k p_{ij}\sum_m
                                  \langle a_m,w_m\rangle\right)
\]
is constant in \((y_i,z_i)\) for each fixed choice of the other angle pairs, where \(h_i=h_{i1}h_{i2}\). Indeed one first obtains vanishing derivatives after multiplication by the other \(h_m^2\) factors, then removes them on the dense open set where they are nonzero. The coefficient vectors in this assertion refer to the derivatives themselves, so it suffices to span the indicated subspace before applying them to \(v\).

Vary any other angular pair \(m\ne i\) and subtract. The two functions \(h_i^2 p_{ij}\), \(j=1,2\), cannot both be constant since \(h_i^2\) is nonzero on an open set and \(\chi_i\) varies there. Therefore \(\langle a_m,w_m\rangle\) is constant in its angle pair. Since \(p_m\) traces a nontrivial circular arc, \((w_m)_1=(w_m)_2=0\). Each \(m\) occurs this way because \(k\ge2\). The remaining equations now impose \(\sum_m (w_m)_3=0\), again by nonconstancy of the two functions. Conversely those conditions suffice.

It follows that one may apply \(D_{i,1},D_{i,2}\) separately for every \(i\), and \(\sum_i D_{i,3}\), keeping every angular multiple in the fixed space. For the dependence on \(W\) in this deduction, choose finitely many smooth angular input functions giving a basis of the coefficient span at one point. The same minor remains nonzero on a neighborhood. Smooth base-linear combinations there give the required fixed coefficients, and a finite partition of unity suffices over \(W\). The known \(W\)-multipliers preserve each block. Finally combine the complete product eigenbasis \(h\).

Bracketing the summed third generator with the first two of a single factor gives the two missing rotations of that factor, while bracketing its first two gives the third rotation. Rotating a nonzero symmetric trace-free generator spans the full symmetric part there. Thus we get the individual \(\mathfrak{sl}_3\) actions, and harmonic raising from \(1\) gives the full tensor product, proving cyclicity by horizontal transport.

### 9.4. Unmarked separation of the sign patterns

There is a convenient geometric marker of the normal to \(x=0\) in the smooth base. Use the set of points at which the metric does **not** admit a local analytic isometric presentation. Every isometry preserves this set. We claim it is the union of the hypersurfaces \(x=\) endpoint of an open transition interval of the bumps, and the limiting hypersurface \(x=0\).

Off that union the metric is analytic by construction. At any transition endpoint \(s\), compare with the analytic metric given by extending the adjacent constant matrices \(R_i^0\) across the endpoint. The two metrics coincide on one side. If the actual metric had an analytic presentation at a point on the endpoint slice, the identity isometry on the constant side would extend across locally to an isometry into the constant model. To see this, take a nearby center on the constant side and the exponential-coordinate formula with the prescribed initial value and derivative. On a small ball crossing the slice this formula is analytic in the proposed charts. The isometry identity extends from the initial neighborhood. The map fixes the slice pointwise locally with identity differential, by continuity from the constant side.

Normal geodesics to the slice are the trajectories of \(\nabla x/\sqrt k\), since \(|dx|^2=k\) is constant. Thus in the coordinates given by these flows the two families of induced slice metrics would agree. But their tangential cometrics acquire a nonzero linear difference in the changing matrix parameter at a dense set of points on the slice. Indeed the tangential cometric on a covector extended from a slice is the ambient cometric minus the normal square. Test a mixed pairing between \(d(x_i-x_j)\), \(j\ne i\), and \(ds_{il}\). The first is already perpendicular to \(dx\) in the cometric. Its pairing is exactly the \(l\)-th entry of \(p_i^\top R_i\). For some \(i\) the matrix variation derivative \(R_i'\) with respect to the scalar bump parameter is nonzero. The vector \(p_i\) ranges over a circular arc in every open set of the hidden angular pair, so at least one of the two derivatives of the mixed entries is nonzero on a dense open set.

More explicitly let \(\Delta(t)\) be the change in the scalar bump parameter from its constant value at \(s\) to its value at \(s+t\) on the transition side. On the interval between these two values the parameter change is at most \(|\Delta(t)|\) by monotonicity. At the same \(x\)-levels the two normal flows and their first **tangential** derivatives differ by \(O(|t|\,|\Delta(t)|)\), by the differential equations for the flows parametrized by \(x\). Their coefficients require only the \(R_i\), with no \(x\)-derivatives, and have uniformly bounded tangential derivatives. Thus this change of slice coordinates cannot cancel the nonzero linear variation in \(\Delta(t)\) of the cometric at the points just found. This contradicts analytic extendibility there. The nonanalytic locus is closed, so it contains the entire endpoint slice and all of \(x=0\), as claimed.

Each such slice is connected. The slice \(x=0\) is the unique component accumulated on by other components. They approach from only one side. Hence every base isometry preserves that slice and its oriented unit normal, and each base Killing field is tangent to it. This conclusion concerns the geometry alone, without the observations.

Choose the distinct positive \(\rho_i\) above the whole Ricci spectrum of the compact base \(X\). At \(\epsilon=0\), each projective factor is then individually preserved by any product-limit isometry. For two distinct sign patterns apply (T5) as in §6, on a changed factor \(i\). Evaluate the mixed identity on the positive unit normal to \(x=0\) and projective gradients in the indicated factor. The base part of a pure mixed Lie derivative is Killing for each fixed choice of all projective variables. Its projective derivative pairs to zero with the normal by tangency. The indicated projective component is Killing on that plane at fixed values of all other variables, so its normal derivative has zero projection on gradients. The opposing first variations would require the two matrices
\[
                     \sum_{j=1}^3(a_i)_j S_j
\]
at corresponding base points to be orthogonally conjugate after reversing the sign, since \(\langle X_{ij},\nabla x/\sqrt k\rangle=(a_i)_j/\sqrt k\). Both matrices have strictly negative determinant by \(b>0\), an impossibility. Common positive metric factors from \(\rho_i\) cancel. Thus all sign patterns are mutually nonisometric for sufficiently small fixed \(\epsilon>0\), by finiteness of the list.

Finally smooth the componentwise trace-free exponents in the single variable \(x\) as in §8. The determinant, divergence, observation and intertwining identities persist. The smooth nonisometry is open simultaneously on the finite list. MT2 gives a common positive analytic parameter with full word span on the plus model, hence on every sign pattern. The three-arm distinction follows as at the end of §5 since the unique intertwiner between two different sign patterns includes a nonpositive projective sign. This proves MM. \(\square\)

## 10. Other ranks and the generic obstruction

For every \(r\ge1\), one can keep at least \(2^k\) cyclic partners with a single analytic binary likelihood and observed gradient rank \(r\) in dimension \(5k+r-1\). For \(r>1\) append \(r-1\) flat circle factors to the rank-one models of MM and observe an analytic scalar on the product of the measured circle and these new circles whose gradient expressions separate the resulting \(r\)-torus, using [SD, §2](small-dual.md). All these coordinates act by recovered multipliers. The heat is a product, so applying the original one-circle words with constant functions on the new factors and then multiplying by arbitrary trigonometric functions of the new angles gives full cyclicity. The same projective sign unitaries commute with the scalar and heat steps in the required way. The measured torus projection is a submetry, and its coordinates are recovered by gradients, giving it as QW. For unmarked distinction append circles successively, each with length less than twice the smallest injectivity radius of the finitely many current manifolds. The new circles are then precisely the images of shortest nonconstant closed geodesics. This follows by projecting a product geodesic to each factor. An isometry would preserve these circles, hence descend to an isometry before adjoining that factor. The induction proves the claim.

**Comparison with [FG and FB](family.md).** Multiplicity is possible at ranks one and two, but it is not forced or generic. In the fixed submersion-bundle class of FG, choose a circle or two-torus as observed base and any compact fiber of the appropriate dimension, with a basic gradient-separating scalar. The residual vertical metrics have unique cyclic realization. This remains true for a perturbation of the vertical metric near MT in that smooth bundle class. The harmonic sign example uses exact joint structure of the vertical metric and horizontal coupling.

I checked the following implications in FG and FB. The localized multiplier proof at the chosen fiber is legitimate for an onto unitary: inverse smooth continuity follows from both full heat spaces, a bounded limit of fixed-order differential operators converging on all smooth tests has only its order-zero part, and base localization plus unitality removes the transport weights for a pullback. In the residual construction (F8), the last perturbation has vanishing value and first jet along the entire endpoint fiber. The horizontal Hessian trace there is exactly \(-2h^R f\). The preceding difference of order \(R+1\) costs \(O(h^{R+1})\) in each requested fiber coefficient seminorm before division. Keeping the horizontal distribution fixed is essential for this argument. The corresponding tensor-difference perturbation in FB gives separation by \(fp\) for any fiberwise smooth \(f\), with \(p\) the fixed squared cotangent norm. The finite-jet argument for a proper embedding instead gives finite supports and the transversality bound: two different branches on a regular patch require two vertical cotangent \(k\)-planes with zero intersection, hence target fiber dimension at least \(2k\). It does not imply an arbitrary-dimensional unique submersion without an additional hypothesis. In particular none of these generic assertions supplies an upper bound on exceptional cyclic multiplicity in fixed dimension.
