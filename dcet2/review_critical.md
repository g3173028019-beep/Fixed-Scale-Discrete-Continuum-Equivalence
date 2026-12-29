# Short-time support, two indistinguishable dimensions, and a review of A4 and L1–L3

**Answer to the joint support question.** A complete embedding heat band on a \(d\)-manifold does **not** by itself force order \(t^{-d/2}\) distinct labels on a set of large stationary mass, even with every positive-gap record through seven. Sections 1–4 give a counterexample. The two smooth sources have dimensions **56 and 70**. Their complete first bands embed and their records agree through seven at all positive times. Order eight separates them even at one fixed step. For the 70-dimensional source there are finite positive comparisons through seven with \(O(t^{-28}\log^{56}(1/t))=o(t^{-35})\) sites as \(t\downarrow0\).

With the full propagated multiplication identity the proposed joint bound **does** hold, on every fixed positive mass fraction, in every dimension. It also follows from a quantitative ellipticity condition on the identified transition. Sections 5–6 prove these positive statements. The scalar [DZ](review_dimension.md) needs much less information. Section 7 checks [A4](arrays.md) and [L1–L3](lower.md).

Throughout, the elementary spacing stays fixed. Each short-time example is exact at its own positive time and every positive integer gap. The comparison, number of sites and jump bound can depend on that time. The two smooth sources are fixed once and for all.

## 1. Two complete first bands

Let \(W=\mathbb C^9\) have unitary basis \(e_{ij}\), \(1\le i,j\le3\), arranged in a square. In \(V=\bigwedge^3 W\) use the Hermitian inner product with ordered coordinate wedges orthonormal and the associated real Euclidean inner product. Set
\[
 R_i=e_{i1}\wedge e_{i2}\wedge e_{i3},\qquad
 C_j=e_{1j}\wedge e_{2j}\wedge e_{3j},\qquad
 R=\sum_i R_i,\quad C=\sum_j C_j,\quad
 v=R/\sqrt3,\qquad w=(R-C)/\sqrt6 .
\]
Take the orbits \(Y_z=SU(9)z\) for \(z=v,w\) with the **normal homogeneous** Riemannian metrics from \(-\operatorname{tr}(XY)\) on \(\mathfrak{su}(9)\), and normalized volumes. These are smooth closed connected manifolds. The observed coordinates are the 168 real coordinate functions on the ambient realification of \(V\), normalized by a common factor \(\sqrt{168}\) below. The unit is also included.

**Theorem Q1.** The complete positive spectral band at energy 20 consists exactly of these coordinates on either orbit. Its differential has rank 56 at every point on \(Y_v\) and rank 70 at every point on \(Y_w\), and it embeds each orbit. The resulting two complete records coincide through seven observations for every list of positive gaps. At eight they cannot agree under any unital band isometry intertwining the observed heat.

### The spectral cutoff

Let \(H_z\) be the stabilizer of \(z\). Each contains the diagonal torus whose real infinitesimal phase arrays have all row sums and column sums zero. Its nine weights on \(W\) are distinct. Indeed a matrix orthogonal to this phase space has entries \(a_i+b_j\), whereas a difference of distinct coordinate units does not. To see the latter, every nonzero row difference of an additive matrix is a constant row, and a two-entry difference either has an empty row or is supported in just one row. The stabilizers also contain the cyclic row and column permutations. Thus their commutants on \(W\) consist of scalars, so their adjoint invariants vanish.

The zero-weight triples for the indicated torus are just the row and column triples. Their indicator matrices must be additive, and an additive zero-one matrix has all rows identical or all columns identical. Indeed a nonzero difference of rows forces one row entirely zero and the other entirely one, so all rows are constant. With three ones this gives the assertion. Cyclic row and column permutations reduce the fixed space in \(V\) to at most \(\operatorname{span}\{R,C\}\). For \(v\) the larger diagonal torus imposing just the row constraints excludes \(C\). For \(w\), the negative of the grid transpose has determinant one, fixes \(R-C\) and negates \(R+C\). Thus \(\dim_{\mathbb C} V^{H_z}=1\) in either case. Both stabilizers contain the scalar cube roots of unity.

We use the standard normal homogeneous spectrum formula, obtained by taking right-stabilizer invariants in Peter–Weyl. A highest weight \(\lambda\) contributes with multiplicity of copies equal to the dimension of its stabilizer-fixed space and energy \((\lambda,\lambda+2\rho)\). See [Lauret, §2.1, (2.1) and Theorem 2.3](https://arxiv.org/pdf/1510.05948#page=5), with trivial finite subgroup. Our metric normalizes the long roots to squared length two. With \(\omega_i\) the fundamental weights one has
\[
 (\omega_i,\omega_j)=\min(i,j)-ij/9,\qquad
        (\omega_i,\omega_i+2\rho)=10i(9-i)/9 .
\]
These follow from \(\omega_i=\sum_{a\le i}e_a-(i/9)\sum_{a\le9}e_a\) on the diagonal weight hyperplane. All the pairwise inner products are positive. The only single fundamental weights through 20 are \(i=1,2,3,6,7,8\). The cube roots require \(i\) divisible by 3. With two or more fundamental summands, a summand other than 1 or 8 already costs at least \(140/9\), and the least further cost is \(80/9\). Three summands always exceed 20. The doubles \(2\omega_1,2\omega_8\) fail the central test, while \(\omega_1+\omega_8\) is the adjoint and has no invariant vector. This leaves only \(\omega_3,\omega_6\), each at 20, giving the representation \(V\) and its conjugate with one copy apiece. The coordinate functions supply these copies by restriction, since each orbit spans the irreducible complex representation and the two representations are inequivalent. The real dimension is \(2\binom93=168\). Orthogonality and the unit orbit radius give covariance \(I/168\) by invariance. The joint map is the orbit inclusion up to scaling, hence an embedding. The ranks will be computed in §3.

## 2. All positive-gap observations through seven

We first show equality of uniform orbit moments of real polynomials of total degree at most seven. Averaging a polynomial over \(SU(9)\) produces an invariant polynomial, so it suffices to test those polynomials at \(v,w\). Simultaneously exchanging rows 1 and 2 and columns 1 and 2 has determinant one and sends each of \(R,C\) to its negative. All odd orbit moments vanish. In even bidegree \((a,b)\), counting variables and their conjugates, the center requires \(a-b\) divisible by 3. Through degree six the possibilities are balanced degrees, \((6,0)\), or \((0,6)\).

Balanced invariants are \(U(9)\)-invariant. They are spanned by contractions matching each tensor leg to a conjugate leg. Here we use [Schur–Weyl duality, Etingof et al., Theorem 5.18.4](https://math.mit.edu/~etingof/reprbook.pdf#page=132), namely that the permutation image spans the commutant on tensor powers, also when the power exceeds the dimension. The unitary commutant is the same by complexifying the Lie algebra. Alternation within the triples and symmetrization over the repeated copies preserve this spanning assertion. At the two unit vectors the single contraction matrix
\[
 B(z)_{ab}=\langle \iota_{e_a}z,\iota_{e_b}z\rangle
                                =\tfrac13\delta_{ab}             \tag{Q1}
\]
is the same. In this formula \(a,b\) enumerate the nine positions. Distinct wedges present in either vector share at most one position, so there are no off-diagonal terms. Each position lies in one of the three row wedges, or two of the six row and column wedges respectively.

In a balanced contraction with \(1\le a=b\le3\), record the number of matched indices between each copy and each conjugate copy in an \(a\)-by-\(a\) matrix. The row and column sums are three. An entry three removes those two copies at the cost of a common scalar, by the unit norms. An entry two contracts them by (Q1), which connects their remaining legs by a Kronecker delta, up to a common normalization and sign. This reduces the number of copies. If every entry is at most one the only possibility is the three-by-three matrix of ones. Swap two unconjugated copies by relabeling their indices. The sign on each of the three conjugated copies changes, while the unconjugated product stays unchanged. This contraction vanishes. Thus all balanced moments agree.

For pure degree six the invariant tensors are spanned by contractions with two alternating nine-index volume tensors. In fact on \(W^{\otimes18}\) any \(SU(9)\)-invariant covector transforms under \(U(9)\) by the same determinant character as the product of two volumes. This follows by factoring out the scalar unitary phase. The rank-one endomorphism made with this covector and the dual volume product commutes with \(U(9)\). By the same permutation commutant theorem it is a linear combination of permutations. Contracting with the volume product gives the stated spanning property. In such a contraction each of six identical trivectors sends \(0,1,2\) or 3 indices to the first volume. Two send the same number \(j\). Swapping these two blocks after putting each copy's legs in the same order changes the sign by \((-1)^{j^2+(3-j)^2}=-1\). This contraction too vanishes. Complex conjugation handles \((0,6)\).

Finally, on either orbit the Laplacian is minus the sum of squared infinitesimal action fields for an orthonormal Lie basis. On ambient polynomials these are the same linear vector fields for both orbits. The operator preserves the degree filtration and commutes with restriction to each orbit. Exponentiating on that finite polynomial space gives the orbit heat on the restriction, by uniqueness of the heat evolution there. Starting from 1 and alternating linear letters and heat gaps therefore produces a single ambient polynomial of degree at most the number of observations. Integration gives equal words through seven for arbitrary positive times, including arbitrary compositions. No specified map between points of the two orbits is required.

## 3. Tangent ranks and the eighth observation

Use the real symmetric matrix
\[
             A(z)=\sum_b (X_b z)\otimes_{\mathbb R}(X_b z),
\]
with \(X_b\) an orthonormal basis of \(\mathfrak{su}(9)\). This is the matrix of gradient inner products of the unscaled real coordinate functions in the normal metric. Its positive eigenvalues are the squares of the singular values of \(X\mapsto Xz\) on the real Lie algebra. Its rank is the dimension of the orbit. Its spectrum is constant on each orbit by conjugation. The computation below uses \(\operatorname{tr}(X^*X)\) on skew-Hermitian matrices and the ambient real norm on wedges.
\[
 \begin{array}{c|c|c|c}
 z &\text{positive eigenvalues with multiplicities}&
                \operatorname{rank} A&\operatorname{tr} A^4\\ \hline
 v& 1\ (2),\quad 1/3\ (54)&56&8/3\\
 w& 1/2\ (16),\quad 1/6\ (48),\quad 2/3\ (6)&70&20/9
 \end{array}                                                     \tag{Q2}
\]

For \(v\), the diagonal phases map to the three row sums divided by \(\sqrt3\), with total sum zero. These two positive squared singular values are one. Off-diagonal movements within a row give zero. A movement between rows replaces a single letter of a row wedge and produces a triple unique to this directed movement. The squared coefficient is \(1/3\) on 54 directed entries, giving the same real multiplicity on the skew-Hermitian subspace.

For \(w\), the diagonal phases give row and negative column sums divided by \(\sqrt6\), with the two centered sets of contrasts orthogonal. This gives \(1/2\) four times. For different positions in the same row only the column wedge contributes. It gives a triple with exactly two letters in one column and three distinct rows, uniquely determining the movement. The transpose case gives exactly two letters in a row and three distinct columns. These yield 36 directed entries of squared coefficient \(1/6\). All these outputs and the pure row and column wedges are orthogonal to the following remaining triples.

Consider a directed off-grid entry \(a=(r,c)\to(r',c')\), with \(r\ne r',c\ne c'\), and let \(r'',c''\) complete their index triples. Write \(x_a=X_{r'c',rc}\). The output wedge in the order \(e_{r'c'}\wedge e_{rc'}\wedge e_{rc''}\) has coefficient
\[
 \frac{\epsilon_{cc'c''} x_a-\epsilon_{r''r'r} x_{Ta}}{\sqrt6},
       \qquad Ta=(r'',c')\to(r,c''),
\]
where each \(\epsilon\) is a permutation sign. These are the only two contributions. The displayed triple determines \(a\) uniquely from its repeated row, repeated column and two other positions. The operation \(T\) cycles in threes, with \(s=\epsilon_{cc'c''}\epsilon_{r''r'r}\) constant on a cycle. Of 36 entries, 18 have each sign. On the complex entry space the Gram on each cycle is \((2I-s(T+T^{-1}))/6\). Its eigenvalues for \(s=1\) are \((0,3,3)/6\), and for \(s=-1\) are \((4,1,1)/6\). Reversing all arrows preserves \(s\) and conjugates \(T\) to \(T^{-1}\). Thus this Gram commutes with the real structure \(X\mapsto-X^*\). Its fixed real subspace has each eigenvalue with the indicated complex multiplicity as real multiplicity. Adding the previous blocks proves (Q2).

An exact arithmetic cross-check computed tangent ranks by forming the matrix of the action on the 84 ordered wedges, with columns \(X_{ij}-X_{ji}\) on the real side and \(X_{ij}+X_{ji}\) together with the eight traceless diagonal differences on the imaginary side, where \(X_{ij}\) denotes a matrix unit here. The respective ranks were \(27+29\) and \(33+37\). The check concerns dimensions, while the block calculation gives the eigenvalues.

To see that the eighth observation distinguishes the records for **every** admissible identification, use the normalized centered coordinates \(F\). The space spanned by \(F_iF_j, F_i,1\) is finite and heat-invariant. On it the heat step and inner product are recovered from the four-letter pair Gram measurements. For example the Gram entries of the positively propagated pairs give every positive power in the middle after removing the two outer observed multipliers. The positive heat spectrum here is finite and avoids zero, so polynomial interpolation gives the unpropagated Gram and its whole Laplacian by functional calculus. In particular
\[
 \Gamma_{ij}=\langle dF_i,dF_j\rangle
       =\tfrac12(40F_i F_j-L(F_iF_j))
\]
is a recovered vector in this quadratic space. The eighth records recover every ordinary product integral through degree eight. To see this at one fixed step, the space of restricted degree-\(\le8\) polynomials is finite and invariant, so on both candidate spaces simultaneously a polynomial in **strictly positive** heat powers equals the identity. Use the union of the two finite nonzero spectral sets for interpolation, and substitute it separately in each gap. Therefore the integral of \(\operatorname{tr}(\Gamma^4)\) is known, and this trace is invariant under any orthogonal change of the centered coordinates. By (Q2) it takes the two distinct values \(168^4(8/3)\) and \(168^4(20/9)\). This proves Q1. \(\square\)

## 4. Finite positive comparisons of the required size

**Lemma Q2.** On a fixed compact connected normal homogeneous manifold \(Y=G/H\) of dimension \(e>0\), a fixed complete band and all one-step positive-gap observations through any fixed finite order \(q\) admit, for every sufficiently small \(t>0\), a finite positive reversible comparison of cardinality
\[
                 O\!\left(t^{-e/2}\log^e(1/t)\right).            \tag{Q3}
\]
The step is positive semidefinite and has the full specified cutoff. The constants may depend on the band and on \(q\). The same nodes can handle all times \(\ge t\) by the same construction with a fresh transition at each time, as explained below.

Write \(\mathcal V_B=\mathbf1_{[0,B^2]}(L)L^2(Y)\). The product inclusion
\[
                     \mathcal V_B\mathcal V_D\subset\mathcal V_{B+D}
                                                                    \tag{Q4}
\]
follows by equivariance of multiplication. Indeed on \(\mathcal V_B\otimes\mathcal V_D\) the infinitesimal actions are \(X_i\otimes I+I\otimes X_i\). The sum of their squared norms on a vector is at most \((B+D)^2\) times its squared norm by the triangle inequality in the direct sum and the two Casimir bounds. Multiplication maps this finite-dimensional tensor product equivariantly into the smooth functions, hence carries each Casimir component into that same spectral component, allowing zero. This proves (Q4).

Fix a finite frequency \(D\) so that \(\mathcal V_D\) contains products through degree \(q\) of the observed band and the unit. Choose a real orthonormal basis column \(\psi\) of \(\mathcal V_D\) with first component 1. Let \(e_0\) denote the unit first coordinate. Put \(s=t/2\) and \(B=s^{-1/2}\log(1/s)\). For \(u\ge s\), let \(K_u\) be the full heat and \(B_u(x,y)\) its kernel truncated to \(\mathcal V_B\). The omitted kernel has supremum at most
\[
              C s^{-e/2}\exp(-sB^2/2)
\]
by Cauchy–Schwarz on each spectral expansion, the heat trace bound and transitivity, which makes the full diagonal constant. The bound \(\operatorname{tr} K_{s/2}=O(s^{-e/2})\) follows by summation of the usual compact-manifold Weyl estimate in frequency, for example [Jakobson and Polterovich, §1](https://www.math.mcgill.ca/jakobson/papers/weyl.pdf#page=1) for dimensions at least two, with the ordinary Fourier calculation on a circle in dimension one. Hence \(B_u(x,y)\ge-\delta/4\) uniformly for all small \(s\), with \(\delta=\exp(-\log^2(1/s)/4)\).

For a uniform construction on the entire ray use
\[
             \delta_u=\exp(-uB^2/4),\qquad \delta_s=\delta .
\]
The sharper omitted-tail bound \(Cs^{-e/2}\exp(-uB^2/2)\) gives \(B_u\ge-\delta_u/4\) simultaneously. Form the finite matrix
\[
   A_u(x)=\int B_u(x,y)\psi(y)\psi(y)^{\mathsf T}\,dy
         = K_u(\psi\psi^{\mathsf T})(x) .
\]
Here \(dy\) denotes probability volume, and the equality holds because \(B>2D\) and (Q4). This matrix is strictly positive definite for \(u>0\) by positivity of the **full** heat kernel and orthonormality. It is analytic down to \(u=0\) as a finite exponential sum. Transitivity makes its determinant independent of \(x\). The determinant has a zero of finite order or is nonzero at zero, and the matrix tends uniformly to \(I\) at infinity. Its adjugate is uniformly bounded, so \(\sup_{x,u\ge s}\|A_u(x)^{-1}\|\le C s^{-M}\) for some finite \(M\).

Set
\[
 h_u(x,y)=\psi(y)^{\mathsf T} A_u(x)^{-1} e_0,\qquad
 Q_u(x,y)=B_u(x,y)(1-\delta_u h_u(x,y))+\delta_u .              \tag{Q5}
\]
The factor in parentheses lies between \(1/2\) and \(3/2\) for small \(s\). Thus \(Q_u>0\), including at negative entries of \(B_u\). Also \(\int B_u(x,y)h_u(x,y)\psi(y)\,dy=e_0\), so \(Q_u\) equals \(K_u\) on \(\mathcal V_D\), in particular on constants. Both kernels in (Q5) are invariant under simultaneous group action by the transformation rule for an orthonormal basis of an invariant space and the fixed first coordinate. Hence \(Q_u\) also preserves the integral, and commutes with the Casimir. Thus \(\mathcal V_D\) reduces \(Q_u\). The correction \(h_u\) belongs to \(\mathcal V_D\) also in its first variable. Indeed simultaneous invariance gives \(L_x h_u=L_y h_u\) by differentiating twice along the same generator in the two commuting variables. By spectral projection this proves the assertion. It follows from (Q4) that \(Q_u\) has kernel in \(\mathcal V_{B+D}\otimes\mathcal V_{B+D}\).

Let \(\Lambda\) be the prescribed energy cutoff and let \(\lambda'>\Lambda\) be the first energy above the fixed space \(\mathcal V_D\). The operator norm of \(Q_u-K_u\) is \(O(s^{-C}\delta_u)\) from the uniform kernel estimates, using the bound \(\|B_u\|_\infty\le C s^{-e/2}\) from the diagonal. For sufficiently small \(s\),
\[
   \|Q_u|_{\mathcal V_D^\perp}\|
       \le e^{-u\lambda'}+C s^{-C}\delta_u < e^{-u\Lambda}
                \qquad (u\ge s).
\]
Indeed the desired margin after factoring out \(e^{-u\Lambda}\) is at least \(1-e^{-s(\lambda'-\Lambda)}\gtrsim s\), and \(\delta_u e^{u\Lambda}\) is smaller than any power of \(s\) uniformly. The omitted frequencies **inside** \(\mathcal V_D\) already have their exact multipliers.

By finite-dimensional convexity choose positive cubature for \(\mathcal V_{2(B+D)}\) with at most \(1+\dim\mathcal V_{2(B+D)}=O(B^e)\) nodes. Use their weights as the stationary law. Evaluation \(J:\mathcal V_{B+D}\to \ell^2\) on these nodes is isometric by (Q4). The matrix \(J Q_u J^*\) has entries \(Q_u(x_i,x_j)\) times destination mass, where the operator \(Q_u\) is restricted to its finite supporting space. This matrix and its weighted adjoint are strictly positive stochastic transitions. Their product \(P_{2u}=JQ_u Q_u^*J^*\) is a reversible positive semidefinite step, with exactly the prescribed cutoff by the preceding bounds and zero on the unused evaluation complement. It agrees with the smooth heat at \(2u\) on \(J\mathcal V_D\). At most \(q\) observations and any mixed gaps stay in the fixed frequency space \(\mathcal V_D\) by (Q4), taking \(D\ge q\sqrt\Lambda\). Evaluation preserves the products involved and the final integral. All nodes and their law are independent of \(u\ge s\). This proves Q2, including (Q3). \(\square\)

**Counterexample.** Apply Q2 to \(Y_v\) with \(e=56,\ q=7,\ \Lambda=20\). Via Q1 this same finite model is a comparison for the complete embedding band on \(Y_w\) of dimension 70. Its **entire** site count \(O(t^{-28}\log^{56}(1/t))\) is \(o(t^{-35})\). Even the full support cannot have the proposed lower cardinality. The nodes may be spaced on a line at any prescribed positive separation. For each given \(t\) the graph is finite, hence the jumps are bounded uniformly over the common list, even for all times at least \(t\). This does not give a uniform jump bound as the smallest time varies to zero. The argument refutes the unrestricted implication from immersion in general dimensions. It does not refute that implication in dimension four specifically.

## 5. When propagation gives the full joint exponent

**Theorem Q3.** Let \(F=(f_1,\ldots,f_m)\) be centered real normalized Laplace eigenfunctions on a closed probability-volume \(d\)-manifold, with \(F\) an immersion everywhere. Write \(K_t=e^{-tL}\). Suppose an isometry \(U\) preserving the unit intertwines \(K_t\) with a stochastic step \(P\) of stationary law \(\pi\), and \(g_i=Uf_i\) are bounded. Assume
\[
             P M_{g_i} U h = U K_t (f_i h)                      \tag{Q6}
\]
for all inputs in the smooth-side Hilbert space. It suffices that \(U\), the intertwining and (Q6) hold on a closed heat- and letter-invariant subspace containing the unit. For each \(\beta>0\) there are \(c_\beta,t_\beta>0\), depending only on \(F\), the metric and \(\beta\), such that for \(0<t<t_\beta\) and any measurable set \(B\) of mass \(\pi(B)\ge\beta\),
\[
              \#\{G(x):x\in B\}\ge c_\beta t^{-d/2},
                    \qquad G=(g_1,\ldots,g_m).                 \tag{Q7}
\]
In fact a fixed multiple of \(\sqrt t\) can be used as a positive covering radius in label space. The bound is uniform in the comparison, with no required bound uniform in \(t\) on the labels, on jumps, or on the site masses.

**Proof.** Complexify the isometry. With \(a_i=e^{-\lambda_i t}\), conditional covariance under a stationary transition and then Cauchy–Schwarz yield
\[
 \begin{split}
 \|UK_t(f_i h)-a_i g_i\,UK_t h\|_{L^1(\pi)}
   &=\|P(g_i Uh)-(P g_i)(P Uh)\|_1\\
   &\le (1-a_i^2)^{1/2}\big(\|h\|_2^2-\|K_t h\|_2^2\big)^{1/2}\\
   &\le 2\sqrt{\lambda_i}\,t\|\nabla h\|_2 .
 \end{split}
\]
In the last step use \(1-e^{-2t\lambda}\le2t\lambda\) on each spectral component. Replacing \(a_i g_i\) by \(g_i\) costs at most \(\lambda_i t\|h\|_2\) since \(\|g_i\|_2=1\).

For \(\xi\in\mathbb R^m\) let \(h_\sigma=\exp(i\sigma \xi\cdot F)\), \(0\le\sigma\le1\). These vectors belong to the stated subspace by uniform polynomial approximation, and \(\|\nabla h_\sigma\|_2\le C\sigma|\xi|\). Differentiate \(e^{-i\sigma\xi\cdot G}\,UK_t h_\sigma\) in \(L^1(\pi)\) and integrate the preceding bound. Since both maps preserve the unit,
\[
           \|UK_t e^{i\xi\cdot F}-e^{i\xi\cdot G}\|_{L^1(\pi)}
                        \le C t(|\xi|+|\xi|^2).                 \tag{Q8}
\]
The derivative uses bounded multiplication at the chosen time but the bound depends only on the continuum tuple.

Choose \(T=c(\beta)t^{-1/2}\), with \(c(\beta)\) small enough and \(t\) small enough that (Q8) is at most \(\beta/4\) for \(|\xi|\le T\). Cover \(G(B)\) by \(M\) balls of radius \(1/(4T)\), with centers \(y_j\), or suppose there is no finite cover and the assertion follows. Partition \(B\) measurably into corresponding subsets. Let \(Q_B\) be projection onto the span of their indicators. The test function equal to \(e^{i\xi\cdot y_j}\) on piece \(j\) and zero elsewhere has norm at most one and differs from \(e^{i\xi\cdot G}\) on \(B\) by at most \(1/4\). Its inner product with \(UK_t e^{i\xi\cdot F}\) has absolute value \(\ge 3\pi(B)/4-\beta/4\ge\beta/2\). Thus
\[
                   \|Q_B UK_t e^{i\xi\cdot F}\|_2^2\ge\beta^2/4 .
\]
Average against the probability density \(T^{-m}\varphi(\xi/T)\), for a smooth nonnegative \(\varphi\) supported in the unit ball with integral one. The averaged rank-one operators for the smooth unit vectors \(e^{i\xi\cdot F}\) have kernel \(\widehat\varphi(T(F(y)-F(x)))\), using the Fourier convention with phase \(-i\xi\cdot u\). Their average \(D_T\) has norm \(O(T^{-d})\). Indeed the immersion on a compact domain has finitely many patches on each of which some projection to \(d\) coordinates is a chart with bounded volume density. Hence the preimage of every ball of radius \(h\le1\) in \(\mathbb R^m\) has volume \(O(h^d)\), regardless of self-intersections. Integrating the bound \(C_N(1+T|F(y)-F(x)|)^{-N}\) in dyadic annuli with \(N>d\) gives the asserted norm by the Schur test. The restriction to a subspace only decreases the norm. Consequently
\[
   \beta^2/4\le \operatorname{Tr}(Q_B UK_t D_T K_t U^*Q_B)
                                  \le M C T^{-d}.
\]
This proves the covering bound and (Q7). \(\square\)

The full positive-gap record supplies (Q6) on the reached space by the propagated Gram identity. That smooth space is invariant under multiplication because propagation after multiplication stays in the space, the space reduces the heat, and the heat on its orthogonal complement is injective. Through six, (Q6) holds when the measured pair space is all \(L^2\) by the Gram argument in [L6 §2](../equivalence_20261227b/last_six.md). Through eight it holds if the propagated triple space is all \(L^2\), in particular on the original two-sphere product. Q3 thus gives the order \(t^{-2}\) bound in dimension four for these cases. At seven on the CH3 product the odd high input identity is not automatic. At five a compression alone cannot replace (Q6), as Q1–Q2 also demonstrate.

## 6. A joint estimate already through four, including the near-round four-dimensional product

Let \(F=(f_i)_{i=1}^m\) be any subtuple of centered orthonormal real band eigenfunctions. Write \(\Gamma_{ij}=\langle df_i,df_j\rangle\), and let \(Z=BF\) for a fixed real matrix \(B\) with \(h\) rows and at least one nonzero entry. Define
\[
 \Gamma_B=B\Gamma B^{\mathsf T},\qquad
 \mu=\int\operatorname{tr}\Gamma_B,\qquad
 M^2=\int\|\Gamma_B\|_{\rm HS}^2,\qquad \kappa=\mu^2/M^2 .
                                                                  \tag{Q9}
\]
Both constants are positive. The rank of the differential gives \(\kappa\le\min(d,h)\) by Cauchy–Schwarz.

**Theorem Q4.** Suppose a reversible comparison has the observed eigenprobe identities and matches the four-observation words at arbitrary positive integer gaps of one step \(t\), with bounded labels \(G=(g_i)\). Take any integer \(k\ge1\) with \(\kappa>k-1\), in particular \(k=\lceil\kappa\rceil\). For sufficiently small \(t>0\), any set of stationary mass at least \(1-\varepsilon\) contains at least \(c t^{-k/2}\) distinct values of \(BG\). All constants depend only on the smooth tuple and \(B,k\). This uses no fifth multiplication, dimension bound, or common comparison across different \(t\).

For two unit round spheres and the six separately pulled-back normalized first coordinates, \(\Gamma\) has exactly four nonzero eigenvalues, all equal to 3. Thus \(\kappa=4\) with \(B=I\). The strict condition \(\kappa>3\) persists under small smooth perturbations and near-unit relative scaling, by continuity of the isolated first triples in \(C^1\). The [PS](product_sorted.md) and [PT](product_sparse.md) spheres can be chosen in that neighborhood, before choosing the list. At either cutoff their four-letter records force \(c t^{-2}\) label values on large mass sets in dimension four. In arbitrary fixed dimension for those products one may similarly weight the first circle coordinates so that all nonzero eigenvalues of \(\Gamma_B\) at the round background coincide, then take the perturbations sufficiently small. On the orbits of Q1 the identity choice gives \(\kappa=20^2/8=50\) on both, as (Q2) shows.

### Conditional covariance

Use the reached pair isometry \(U\) from [FM §2](../equivalence_20261227b/five_mixed_lower.md), with one step. Put \(h_{ij}=f_i f_j\) and \(r_{ij}=g_i g_j-Uh_{ij}\). Then \(r_{ij}\perp\operatorname{ran}U\) and \(Pr_{ij}=0\). For all small \(t\) one has uniformly
\[
                             \|r_{ij}\|_2\le C t .              \tag{Q10}
\]
Indeed for \(i=j\) the unpropagated fourth moment exceeds \(\int f_i^4\) by exactly \(\|r_{ii}\|^2\). In the exchangeable-pair identity of [DZ §1](review_dimension.md) this difference has coefficient \(2-8e^{-t\lambda_i}\), negative and separated from zero. The smooth part is \(O(t^2)\) and the left side is nonnegative. This proves the diagonal estimate. Then
\[
                 \|r_{ij}\|^2=\langle r_{ii},r_{jj}\rangle
\]
by expanding the same fourth moments on both spaces. This proves (Q10).

Use the transition \(P^\ell\) for a large **fixed** integer \(\ell\), and put \(\tau=\ell t\). For a stationary pair \(X,Y\) of this transition define \(\Delta G=G(Y)-G(X)\) and
\[
 C_{ij}(X)=\frac{\mathbb E[\Delta G_i\Delta G_j\mid X]}{2\tau},
            \qquad a_i=e^{-\tau\lambda_i}.
\]
Then
\[
 C_{ij}=
 U\frac{K_\tau h_{ij}+(1-a_i-a_j)h_{ij}}{2\tau}
                   +\frac{1-a_i-a_j}{2\tau}r_{ij}.
\]
The smooth quotient differs in \(L^2\) from \(\Gamma_{ij}\) by \(O(\tau)\), by the product rule and the spectral Taylor estimate on the smooth \(h_{ij}\). The pair space reduces the heat, so contains the generator image of each such \(h_{ij}\). Apply \(B\) on both sides of the matrix and write \(C_B=BCB^{\mathsf T}\). Then
\[
 \mathbb E\operatorname{tr} C_B=\mu+O(\tau),\qquad
 \big(\mathbb E\|C_B\|_{\rm HS}^2\big)^{1/2}
                  \le M+C(\tau+1/\ell).                       \tag{Q11}
\]
The first bound uses orthogonality to the unit in (Q10). By (DZ4) at step \(\tau\), \(\mathbb E|B\Delta G|^4\le C\tau^2\). The mean absolute conditional drift of \(BG\) is \(O(\tau)\) directly from the eigenprobe equations and normalization.

For the \(k\)-th largest eigenvalue \(\gamma_k\) of \(C_B\),
\[
           \operatorname{tr} C_B
             \le\sqrt{k-1}\|C_B\|_{\rm HS}+(h-k+1)\gamma_k .
\]
The strict assumption in Q4 and (Q11), first choosing \(\ell\) large then \(t\) small, give \(\mathbb E\gamma_k\ge c_0>0\). Its bounded second moment gives a positive mass with \(\gamma_k\ge c_0/2\). Discard also the points where \(\|C_B\|_{\rm HS}\) or the conditional fourth moment divided by \(\tau^2\) exceeds a large fixed constant. A uniformly positive mass remains. Among coordinate projections onto \(k\) rows, one fixed projection \(D\) for that comparison has, on a subset of uniformly positive mass, \(D C_B D^{\mathsf T}\ge c_1 I\). Indeed the sum of the principal \(k\)-minors is at least \((c_0/2)^k\) there and all eigenvalues are bounded above there. Choose a successful principal minor by finite pigeonholing. Put \(W=DBG\). On this good set,
\[
      \mathbb E[|\langle u,W(Y)-W(X)\rangle|\mid X]\ge c_2\sqrt\tau
                    \quad \text{for every unit }u\in\mathbb R^k . \tag{Q12}
\]
This follows from the second moment lower bound and fourth moment upper bound by Hölder interpolation. All constants are uniform over the finite choice of projections.

### An elementary convex test in \(k\) dimensions

Intersect the good set with a given set of mass at least \(1-\varepsilon\), choosing \(\varepsilon>0\) small enough that the intersection has mass at least a fixed \(\eta>0\). Suppose it has \(N<\infty\) distinct values \(y_1,\ldots,y_N\) of \(W\), since otherwise the conclusion holds. We construct a convex 1-Lipschitz function having two subgradients separated by at least \(c_k N^{-1/k}\) at each \(y_i\).

Use normalized Lebesgue measure \(dp\) on the closed Euclidean unit ball \(\mathbb B\), and minimize
\[
             \int_{\mathbb B}\max_i (p\cdot y_i+b_i)\,dp
                           -\frac1N\sum_i b_i
\]
over real \(b_i\). Restrict to \(\sum b_i=0\), since a common shift changes nothing. The objective tends to infinity as \(\|b\|\to\infty\) there, by comparison with the single term of largest \(b_i\). Hence a minimizer exists. Ties for a maximum have measure zero by distinctness of \(y_i\), so differentiation at a minimizer gives each maximizing cell volume \(1/N\) in normalized measure. Set
\[
           \Phi(x)=\sup_{p\in\mathbb B}
              \left(p\cdot x-\max_i(p\cdot y_i+b_i)\right).
\]
It is convex and 1-Lipschitz. For \(x=y_i\) its value is \(-b_i\) and every point of the corresponding closed cell is a subgradient. That cell has diameter at least \(N^{-1/k}\) by containing volume \(1/N\) and being contained in a ball of its own diameter around any one of its points.

At each of the selected \(y_i\) take the midpoint \(p_i\) of two subgradients \(p_i^\pm\) that far apart. Then for every increment \(h'\),
\[
    \Phi(y_i+h')-\Phi(y_i)-p_i\cdot h'
                   \ \ge\ \tfrac12|(p_i^+-p_i^-)\cdot h'|.
\]
At every other site choose any subgradient of norm at most one. Countability suffices for this choice. The mean of the left side for \(h'=W(Y)-W(X)\) is at least \(c\eta N^{-1/k}\sqrt\tau\) by (Q12) and nonnegativity everywhere. By stationarity it is at most \(\mathbb E|\mathbb E[h'\mid X]|\le C\tau\). Hence \(N\ge c'\tau^{-k/2}\), giving Q4 since \(\ell\) is fixed and projection can only identify values. \(\square\)

The last part also applies directly to any stationary comparison having a drift bound \(O(t)\) in mean and a uniformly positive mass set satisfying (Q12) at scale \(t\). The effective-rank inequality in Q4 is one observable sufficient condition for that property. The two-orbit counterexample explains why full differential rank alone is inadequate.

## 7. Independent review of the critical-rank estimates

**Verdict.** [A4](arrays.md) and [L1–L3](lower.md) pass on their respective source and protocol hypotheses. For A4 the identified probe includes the eigenprobe relation with both listed steps, as in FM. Both results are about exact linear rank. Neither supplies a lower bound on all the corresponding singular values or a decision of the unrestricted critical placement question.

### A4

The scale selection is simultaneous in both times. In [LD](../equivalence_20261227b/last_density.md) the factors supply even-line separations and square visibility on dyadic scales. For a pair of different second-factor indices, the relative scale enters the difference of product energies linearly with derivative at least \(e^{-C\log^2 E}\). The \(O(E^4)\) comparisons are summable after excluding differences below \(e^{-A\log^2 E}\) for one sufficiently large \(A\). If the second index is the same the factor estimate suffices. This leaves a common full-measure set of relative scales independent of the list, possibly a refinement of the earlier choice of scale. The four-dimensional frequency Weyl remainder gives \(O(E^{3/2})\) levels in a window of fixed multiple of \(\sqrt E\) in energy units, as used in (A2).

For the small-value estimate, the diagonal dominance from the triangular average in the imaginary direction uses \(\sum_{l\ge1} l^{-2}<\infty\) and \(W\asymp K\). At the selected point the normalization by the tangent to \(\log M\) gives modulus at least \((2N)^{-1/2}\). The Blaschke factors remove the zeros through radius \(5W\) and have modulus at most \(1/2\) at the center of the \(10W\) disk. Each zero therefore costs at least \(\log 2\) in the bound by \(1+12WV+\log(2N)\). The smaller real interval is within \(\sqrt2 W\) of the complex center. Harnack's inequality for the zero-free quotient applies inside \(2W\), and the excluded radius \(e^{-C_1\log^2 E}/4\) catches at most one tested level per zero. The exceptional centers require \(WV\gtrsim D_0/\log^2 E\), since \(\log N=O(\log E)\). With \(\sum V=O(D_0)\) there are \(O(W\log^2 E)\) such centers, giving the last term of (A3). The others contribute at most \(O(WD_0+(1+E/W)\log E)\). For \(K\le\kappa\sqrt E/\log^2 E\), the last term of (A3) costs \(O(\kappa E^2)\), with the other two \(o(E^2)\), so the choice of \(\kappa\) is legitimate after fixing the other constants.

The spectral projection in (A6) annihilates the common-kernel defect of \(g^2\). The projection \(J\) need only reduce \(X\), since (A10) truncates **after** applying the \(Y\)-powers. No commutation of \(J\) with \(Y\) or of the hidden parts of the two steps is used. The loss \(e^{2sEK}\) in (A11) comes from restoring the \(Y\) factors in the absolute sum. It is absorbed by the radius constant in \(D_0\). The \(e^{O(\log^4 E)}\) loss in (A8) is much smaller. At \(K\asymp\sqrt E/\log^2 E\), \(D\asymp E^{3/2}/\log^2 E\) and the column count is \(\asymp E^2/\log^4 E\), equal in order to \(D^{4/3}/\log^{4/3}D\). Badly approximable ratios give bounded scale ratios for interpolation. Arbitrary irrational ratios give the subsequence only. The auxiliary-channel conclusion uses the additional visibility count and tail hypotheses in §5 there. A long folded channel need not satisfy the required restriction-rank upper bound.

### L1–L3

The heat-range test (L3) uses only the output part of MA3 on the **same** source as [TX](../equivalence_20261227b/focus_rank_lower_exact.md). Subtracting a constant from \(h\) is legitimate since \(f\) is itself a heat vector. A tail \(e^{-tS^2}\) at the low cut is negligible against the \(e^{-\sqrt S}\) lower singular bound, whereas a heat vector at the output frequencies would have tail \(O(e^{-sN^2/2})\). This proves the stated implication. In the support count the distinction between \(V(B)\) (a full image with actual support) and \(E(B)\) (an adjoint image of site-supported vectors) is essential. Only \(M_f V(B)\subset E(B)\) is needed, directly by the compressed multiplication. The first time cancellation in (L5) applies to a nonzero mean-zero combination of heat vectors. All later terms belong to positive heat ranges, whose finite sum is in the range at the least positive difference. This proves (L6). In (L7) the strict inequality \(n<2r\) is used to exclude \(J_r(D)\) distinct energies on a single confined vector. A generic linear combination of a finite basis then gives the entire union count. Extraction by one heat polynomial preserves finite support under local finiteness, and simple spectrum identifies individual lines in TX.

For the input extraction in (L8), [TR1](../equivalence_20261227b/focus_rank_lower_fourier.md) with the TX refinements has \(\gtrsim S^{3/2}\) orthogonal outputs at cost \(e^{CS}\), with \(O(S^{1/2})\) outer blocks and \(O(S)\) inner columns. Truncating the inner singular values at \(e^{-C'S}\) in each outer block costs at most \(O(S^{1/4})\|f\|_\infty e^{(C-C')S}\) after the matrix of coefficients. A retained inner rank \(o(S)\) or a sufficiently small multiple of \(S\) would give rank strictly below the isometry's domain and norm error less than one, which is impossible. Imposing mean zero loses at most one dimension and converting to coefficient one-norm only costs a polynomial.

With \(R=\lceil AS\rceil\), the stationary tail absorbs the coefficient cost on the half-radius truncation for large fixed \(A\). The spectral tail at \(b_S\) loses \(e^{-cS^{5/2}+O(S)}\) because the inner sums have size \(\asymp\sqrt S\). The two errors preserve both the smallest singular value and the relative condition number on every MA3 window, even after a \(\sqrt q\) basis loss. The derivative numerator for a coordinate of \(p/\|p\|\) indeed has degree at most \(3H\) in the two exponentials. This controls total variation by \(O(q(1+H)^2)\), including the common zeros. With \(2\eta(A+1)^{1/3}<1/16\) the window count dominates this bound times \(e^{2S^{1/4}}\). Thus (L9) is an exact independence statement out to the asserted exponential radius.

The degree boxes \((k+1)\beta+[0,k]^2\) used in (L10) are disjoint and every actual translate has total degree at most \(D+k\). Propagation of \(V\), not of a putative local projection, gives the upper bound in (L10). The additive one is absorbed by \(|B_{3D+1}|\ge J_2(D)\) at these radii via the same independence. Rearrangement gives the loss \(O(R^2 |B_{3D+1}|/D^4)\), so at quartic growth the loss is \(O(R^2)\), and at cubic growth it is below one at the last tested radius. In the commutator argument,
\[
 U^*[M_g,\Pi]P_t w=M_f K_t U^*w-U^*M_gP_t w
\]
has the stated sign. The second term is in \(E(B_D)\) for \(D\ge R+1\). On the kernel under test remove at most one mean direction and apply (L6) to the first term. This justifies the rank estimate between different labels, including the finite-image pigeonhole consequence.

The checks of A4 and L1–L3 are analytic and conditional on the earlier smooth-source theorems cited there. The counterpart computation in (Q2) is a finite cross-check of the new orbit dimensions, not a verification by simulation of the small-time estimates.
