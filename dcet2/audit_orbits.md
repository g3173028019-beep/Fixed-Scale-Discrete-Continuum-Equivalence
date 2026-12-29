# OQ. The two \(SU(9)\) orbits and finite comparisons without a logarithmic loss

The example [Q1 and Q2](review_critical.md) passes the audit with the normal homogeneous metric, the complete cutoff through energy 20 and one common identification of the observed band. I obtain two strengthenings.

* One **equally spaced eighth tensor** at any given positive step already distinguishes the orbits, even after arbitrary orthogonal changes of the centered coordinates. The preceding seven observations agree at arbitrary positive waits.
* On every closed connected normal homogeneous \(e\)-manifold, every fixed complete band and every fixed finite observation order admit strictly positive reversible, spectrally positive semidefinite comparisons on \(O(t^{-e/2})\) common sites for all observation steps at least \(t\). Each step is exact on the required low subspace. Steps need not form a semigroup on complementary directions. In particular the 70-dimensional example has comparisons through seven with \(O(t^{-28})\) sites.

The first assertion uses the unit as a band argument. The second keeps a fixed positive microscopic separation. Its jump cap can depend on the smallest observation time.

## 1. Stabilizers, cutoff and the common coordinates

Use \(W=\mathbb C^9\) with the indicated \(3\times3\) indexing, \(V=\bigwedge^3 W\), and \(v=R/\sqrt3,\ w=(R-C)/\sqrt6\) of Q1. The stabilizers are closed, and the connected group has compact connected smooth orbits. The real diagonal phases of zero row and column sums give a four-dimensional torus in both stabilizers. The annihilator of its Lie algebra is exactly the additive arrays \((a_i+b_j)\). A difference of two distinct coordinate units has an empty row, and comparison of this row with a nonzero row gives a nonconstant row difference. Thus all nine weights on \(W\) are distinct. A commuting endomorphism is diagonal. The cyclic row and column permutations have determinant one, preserve both trivectors and act transitively on those nine coordinates, so the commutant consists of scalars. In particular the traceless adjoint has no invariant vector.

The torus fixes only the six row and column wedges in the coordinate wedge basis. Indeed, in a zero-one additive array any nonzero row difference is constant, forcing the two rows to be all ones and all zeros. Then every row is constant. If there is no such difference all rows are identical. With three occupied entries these are precisely the asserted possibilities. The cyclic permutations reduce their invariant span to \(\mathbb C R+\mathbb C C\). For \(v\) the enlarged row-sum-zero torus excludes \(C\). For \(w\), grid transpose swaps three pairs, so its negative is unitary of determinant one and acts on this span by \(R\mapsto-C,\ C\mapsto-R\). This establishes invariant multiplicity one for the full stabilizers since the defining vectors are fixed. A full classification of their disconnected parts is unnecessary.

For a normal homogeneous quotient the positive Laplacian is the negative action Casimir. The multiplicity of a complex irreducible representation in functions is the dimension of its stabilizer-fixed space, by right invariants in Peter–Weyl. The Casimir normalization is as in [Lauret, Section 2.1](https://arxiv.org/pdf/1510.05948#page=5). With the inner product \(-\operatorname{tr}(XY)\) the positive fundamental energies are \(10i(9-i)/9\). The weights of a representation with stabilizer-fixed vectors must have trivial central character on the scalar cube roots of unity contained in both stabilizers. Among single fundamental weights through 20 this leaves only \(\omega_3,\omega_6\). Pairwise inner products of fundamental weights are positive. Three summands cost at least \(240/9>20\), and a pair using an interior weight costs at least \(220/9>20\). The remaining doubles \(2\omega_1,2\omega_8\) have energy \(176/9\) and fail the central character test. The remaining mixed pair is the excluded adjoint, of energy 18.

The two surviving representations of energy 20 are dual, inequivalent and of complex dimension 84. The ambient complex coordinate restrictions on a nonzero orbit span the corresponding dual representation by irreducibility, and their conjugates give the other. Thus the whole nonconstant cutoff has real dimension 168. In the realification the covariance is invariant and symmetric. Its eigenspaces would be real invariant subspaces, and this real representation is irreducible since its complexification is the pair of distinct conjugate irreducibles. The trace is one on each unit orbit, giving covariance \(I/168\). The common normalization of Q1 is correct. The evaluation is the scaled smooth orbit inclusion.

## 2. Contractions and the heat words

The simultaneous row and column transpositions have determinant \((-1)^3(-1)^3=1\) on \(W\) and send \(R,C\) to \(-R,-C\). Right translation of Haar measure by that group element proves vanishing of every odd moment. The center of the **acting** group contains the ninth roots of unity. On \(V\) these act by cube roots, so an invariant of bidegree \((a,b)\) has \(a-b\equiv0\pmod 3\). Besides constants, the even degrees through six therefore require only \((a,a)\) with \(1\le a\le3\), and \((6,0),(0,6)\).

Balanced invariants extend to \(U(9)\) by phase cancellation. Alternating projections in each block of three legs and symmetrization of repeated variables commute with the action. Hence it suffices to restrict the permutation contractions on the full tensor powers by [Schur–Weyl duality, Theorem 5.18.4](https://math.mit.edu/~etingof/reprbook.pdf#page=132). The contraction counts form a matrix with row and column sums three. An entry of three removes a matched pair at the cost of a common signed norm factor. An entry of two reconnects the remaining indices by a common multiple of the identity. In fact the one-leg inner product matrix is \(I/3\), since each position occurs in one row with squared coefficient \(1/3\) at \(v\) and in one row and one column of squared coefficients \(1/6\) at \(w\). Distinct supporting triples never share two positions. The reconnection preserves alternation and reduces to a smaller balanced contraction. If every entry is at most one, the only unresolved case has all entries one in a \(3\times3\) array. Order the legs within each copy by its opposite labels, introducing a fixed overall sign. Swapping two rows of dummy indices then leaves the unconjugated product unchanged and swaps one pair in each of three conjugate factors, so the contraction is zero.

For a pure degree-six invariant, extend by the same projections to a covector \(\ell\) on \(W^{\otimes18}\). Then \(\ell(g\cdot)=(\det g)^2\ell\) for \(g\in U(9)\) by factoring out the scalar phase. Take a nonzero tensor \(\Omega\in(\bigwedge^9 W)^{\otimes2}\subset W^{\otimes18}\). The endomorphism \(\Omega\ell\) commutes with \(U(9)\). Contracting its permutation expansion against two volume forms with nonzero value on \(\Omega\) proves the spanning claim even at 18 legs. In a resulting contraction two of the six trivector copies send the same number \(j\) of legs to the first volume. Aligning the leg orders and interchanging the two copies has sign \((-1)^j(-1)^{3-j}=-1\) on the two volumes together. The copies are identical commuting tensor factors, so the expression vanishes. Conjugation gives the remaining case.

The orbit integrals of all real polynomials through degree seven agree by averaging over \(SU(9)\). The infinitesimal action on ambient real polynomials is linear in the coordinates and preserves the degree filtration. Its negative Casimir and its exponential on every finite polynomial degree restriction descend to the respective orbit Laplacian and heat. This is crucial because the two orbit metrics are the normal homogeneous metrics. Acting by successive band letters and heat steps produces restrictions of a common ambient polynomial of degree at most the number of letters. This proves equality through seven for arbitrary positive waits, under the common normalized coordinates.

## 3. Independent exact tangent computation

For either \(z\), write \(D_z(X)=Xz\) for the infinitesimal action. The positive eigenvalues of \(A(z)=D_zD_z^*\) equal those of \(D_z^*D_z\) on the **real** Lie algebra. The normal quotient metric makes the infinitesimal projection of an orthonormal Lie basis a Parseval family on the tangent space, so the gradient Gram matrix of the normalized coordinates is \(168 A(z)\). This is independent of the choice of the Lie basis.

I computed both characteristic polynomials directly with exact rational entries. Order the nine positions by rows, call them \(1,\ldots,9\), and order the 84 wedges increasingly. With \(a<b\) use the 36 real skew generators \(E_{ab}-E_{ba}\) and 36 imaginary symmetric generators \(i(E_{ab}+E_{ba})\), adding \(i(E_{aa}-E_{99})\), \(a\le8\), to the latter list. Remove the common \(i\) from the imaginary outputs. Let \(D_-,D_+\) be their integer action matrices on \(R\) or \(R-C\). To build a column for a matrix unit \(E_{ab}\), replace every occurrence of \(b\) in a supporting triple by \(a\), discard repetitions, sort with the permutation sign, and sum with the original coefficient. The output spaces are real-orthogonal. With \(m=3,6\) respectively the two endomorphism matrices are
\[
             \frac{D_-^\top D_-}{2m},\qquad
       \frac1m\operatorname{diag}(2I_{36},I_8+\mathbf1\mathbf1^\top)^{-1}
                      D_+^\top D_+.
\]
The second includes the nonorthogonal metric of the diagonal differences. For a concise reproducible check the following are the resulting multiplicities.

| Input | Generators | 0 | \(1/6\) | \(1/3\) | \(1/2\) | \(2/3\) | 1 |
|---|---|---:|---:|---:|---:|---:|---:|
| \(v\) | real | 9 | 0 | 27 | 0 | 0 | 0 |
| \(v\) | imaginary | 15 | 0 | 27 | 0 | 0 | 2 |
| \(w\) | real | 3 | 24 | 0 | 6 | 3 | 0 |
| \(w\) | imaginary | 7 | 24 | 0 | 10 | 3 | 0 |

These values give ranks 56 and 70, with first four power traces \((20,8,4,8/3)\) and \((20,8,4,20/9)\). In particular the stabilizer dimensions are 24 and 10. I also checked the analytic cycle argument in Q1. For a movement \((r,c)\to(r',c')\) off both the row and column, the other contributor to its row-output triple is the movement \((r'',c')\to(r,c'')\) from the column wedge. Putting its changed leg last takes a three-cycle, so the minus from \(R-C\) remains. The two triples of indices rotate oppositely under this transformation. Reversing arrows reverses both cyclic orders and preserves the product of permutation signs. Thus the Gram operator commutes with the antilinear involution \(X\mapsto-X^*\), giving the real multiplicities used in Q1.

## 4. A single equally spaced eighth tensor suffices

**Proposition OQ1.** Fix any \(t>0\). No common unital band isometry can match just the eighth tensor with all seven gaps equal to \(t\). More generally, for smooth heat records whose coordinate polynomial spaces through degree two are heat-invariant, matching a single equally spaced tensor of length \(m\ge5\) under a heat-intertwining unital isometry forces matching of all static polynomial moments through degree \(m\), and all positive-gap words through that order.

**Proof.** Use the proposed identification to write the centered orthonormal coordinates on the two spaces as \(F_i\), in an observed eigenbasis, with common positive energies \(\lambda_i\). Write \(T=e^{-tL}\). Padding the last positions by the unit recovers every shorter equally spaced word. Inserting a unit between the second and third of four nonconstant slots gives central wait \(2t\). Removing the outer waits by the inverse restricted to the observed band therefore gives
\[
         B_j(ab,cd)=\langle ab,T^j(cd)\rangle,\qquad j=1,2,
\]
for band arguments, allowing the unit. The unpropagated polynomial space \(\mathcal P_2\) of degree at most two is their pair span. The form \(B_1\) is positive definite after quotienting by the actual zero functions, by strict spectral positivity of the heat. Its kernel therefore determines the polynomial relations through degree two. On the quotient \(B_1(p,Tq)=B_2(p,q)\) recovers the entire restricted heat operator by finite-dimensional linear algebra, using invariance of the pair space. Its matrix logarithm gives \(L\) there since all its eigenvalues are positive. In particular common formal polynomials \(G_{ij}\) of degree at most two can be chosen representing
\[
                  \Gamma_{ij}=\tfrac12\big((\lambda_i+\lambda_j)
                                     F_i F_j-L(F_i F_j)\big)
\]
on both spaces. The choice modulo the common relations is immaterial.

Now work on the **formal** polynomial ring in variables \(z_i\), before taking either higher-degree quotient. The single operator
\[
           \mathcal D=\sum_i\lambda_i z_i\partial_i
                             -\sum_{ij} G_{ij}(z)\partial_i\partial_j
\]
preserves every degree filtration. By the smooth chain rule, evaluating at \(F\) intertwines \(\mathcal D\) with the actual Laplacian on both spaces. This also intertwines \(\mathcal E_u=\exp(-u\mathcal D)\) on each finite formal degree with the true heat, by finite-dimensional evolution and uniqueness. The formal exponential is invertible even if there are additional relations in higher degrees.

The span of all equally spaced nested words of length \(j\) on this ring is exactly the formal polynomials of degree at most \(j\). For \(j=1\) these are the affine letters, including the unit. Inductively \(\mathcal E_t\) maps the previous span bijectively onto itself, and multiplying by all affine letters generates the next span. Thus the given tensor determines the common integral of every formal polynomial through degree \(m\), and nesting with any \(\mathcal E_u\) gives equality for arbitrary positive waits.

In the two orbits \(\lambda_i=20\). The integral of \(\operatorname{tr}(\Gamma^4)\) is now fixed by the eighth tensor, since \(\operatorname{tr}(G(z)^4)\) has degree at most eight. It is invariant under every orthogonal change of the centered band by conjugation of \(\Gamma\). By Section 3 the two values are \(168^4(8/3)\) and \(168^4(20/9)\), which differ. This proves the proposition. \(\square\)

The argument only needs the polynomial invariance of the two smooth candidates. It does not assert that one tensor forces all higher moments of an arbitrary stochastic comparison.

## 5. Audit of the original finite comparison

Use \(\mathcal V_b=\mathbf1_{[0,b^2]}(L)L^2(Y)\) on the compact normal homogeneous space \(Y=G/H\), with normalized volume. If \(X_\alpha^\#\) are the infinitesimal action fields of an orthonormal Lie basis, then \(L=-\sum_\alpha (X_\alpha^\#)^2\). For a tensor in \(\mathcal V_b\otimes\mathcal V_c\), the tuple of diagonal action derivatives has norm at most \(b+c\) times the tensor norm by the triangle inequality in the direct sum over \(\alpha\). Equivariance of multiplication transfers each Casimir summand into its own spectral space, proving
\[
                           \mathcal V_b\mathcal V_c
                                      \subseteq\mathcal V_{b+c}.     \tag{OQ1}
\]
This uses general tensors, so the possible failure of an individual product to be an eigenfunction causes no problem.

The original proof of Q2 is valid. For \(B=s^{-1/2}\log(1/s)\) and \(u\ge s\) the omitted heat kernel is bounded in magnitude by \(C s^{-e/2}e^{-uB^2/2}\), by Cauchy–Schwarz and homogeneity of the heat diagonal. On a fixed low space \(\mathcal V_D\) with \(B>2D\), its truncated heat gives the exact full-heat integral of every product of two basis functions. Thus the matrix \(A_u(x)\) in Q2 is strictly positive definite and a finite sum of exponentials, with determinant independent of \(x\) by transitivity. Analyticity at zero, strict positivity for \(u>0\) and convergence to the identity at infinity give the inverse polynomial bound uniformly for \(u\ge s\).

The compensating factor in (Q5) remains in \([1/2,3/2]\). On the negative part of the truncated kernel the entrywise lower bound of the corrected kernel is at least \(\delta_u-(3/2)\delta_u/4>0\). The linear correction integrates against every low coordinate as required. Simultaneous invariance gives \(L_x h=L_y h\), so a frequency bound in the second variable is also a bound in the first. Both the operator and its adjoint commute with the Casimir. The excess over the true heat in operator norm is \(O(s^{-C}\delta_u)\), uniformly negligible compared with \(e^{-u\Lambda}(1-e^{-s(\lambda'-\Lambda)})\). Squaring by the adjoint therefore gives strict complementary exclusion at \(2u\). Cubature on \(\mathcal V_{2(B+D)}\) makes the finite evaluation isometric and preserves the entire kernel product. This validates Q2 including the ray of times and the stated uniformity of the nodes.

## 6. Finite comparisons without a logarithmic loss

**Theorem OQ2.** Let \(Y=G/H\) be a compact connected normal homogeneous Riemannian manifold of dimension \(e>0\), with \(G\) compact and the metric induced by an invariant group metric. Fix the complete energy cutoff through \(\Lambda\ge0\) and a finite observation order \(q\ge1\). For each sufficiently small fixed \(t>0\) there is a single set of at most
\[
                                   C t^{-e/2}                        \tag{OQ2}
\]
sites with strictly positive masses and the same evaluated band for all steps \(\tau\ge t\). For each such \(\tau\) there is a strictly entrywise positive, reversible, positive semidefinite stochastic transition whose spectral projection on \([e^{-\tau\Lambda},1]\) is exactly the identified band and whose action there is the heat at \(\tau\). All words of length at most \(q\) agree exactly for arbitrary compositions of these steps in the gaps. The constant depends on \(Y,\Lambda,q\). No common jump cap across different lower times \(t\) is asserted.

### 6.1. A finite set of local polynomial moments

Choose \(b\) such that a real orthonormal eigenbasis of \(\mathcal V_b\) gives an embedding \(E\) of \(Y\). To see existence, use finitely many supported smooth coordinate functions and their cutoffs to embed the compact manifold. Spectral truncations approximate these functions in \(C^1\) by elliptic regularity. A sufficiently close approximation is still an embedding, by the local lower bound in coordinate projections and compactness off a neighborhood of the diagonal. The full eigenbasis through that cutoff therefore embeds as well. It transforms by orthogonal matrices under \(G\) and has chord distances comparable to the intrinsic distance \(d\) by the same compactness argument.

Choose a **fixed** \(D\ge\max(2b,q\sqrt\Lambda)\). In particular the constants, all the components of \(E\) and all their products of degree at most two belong to \(\mathcal V_D\) by (OQ1). Write \(K_u=\exp(-uL)\), let \(o\) be the identity coset, and use the local chart
\[
       v\longmapsto \exp_G(v)o,\qquad
       v\in\mathfrak h^\perp\simeq\mathbb R^e .
\]
At zero its differential is an isometry. Functions in \(\mathcal V_D\) are analytic in these charts. Indeed the \(G\)-action on this finite-dimensional invariant space is a smooth orthogonal representation, so restriction along \(\exp_G(v)\) is given by a matrix exponential, analytic in \(v\). A flat jet at \(o\) therefore implies vanishing on the connected space by continuation through translated charts.

Take a real basis \(1,\phi_1,\ldots,\phi_m\) adapted to the decreasing subspaces of functions vanishing to successive orders at \(o\). Each \(\phi_j\) has a first nonzero homogeneous Taylor polynomial \(P_j(v)\) of degree \(k_j\ge1\). The filtration terminates by finite dimension and the zero-jet observation. Choosing a basis in each successive quotient makes \(1,P_1,\ldots,P_m\) linearly independent. Let \(K=\max(3,k_1,\ldots,k_m)\). For a standard Euclidean Gaussian \(Z\) with covariance \(2I\), the scaled heat moments satisfy
\[
                b_u=\big(u^{-k_j/2}K_u\phi_j(o)\big)_{j=1}^m
                    \ \longrightarrow\
                b_*=\big(\mathbb E P_j(Z)\big)_{j=1}^m.          \tag{OQ3}
\]
For odd \(k_j\) both the limit and the Gaussian moment vanish. For \(k_j=2s\) expand the finite-dimensional heat exponential at zero. The terms below order \(s\) vanish, and the order-\(s\) coefficient is \((\sum_i\partial_i^2)^s P_j(0)/s!\), because the order-\(2s\) principal part at the origin is Euclidean. This is the stated Gaussian moment by the even one-dimensional moments.

The vector \(b_*\) is strictly inside the convex hull of **finitely many** values \(P(v_i)\), where \(P=(P_1,\ldots,P_m)\). In every unit direction \(\xi\), the polynomial \(\xi\cdot(P-b_*)\) is nonconstant, has Gaussian mean zero and must be positive somewhere by full support. The same strict inequality holds on a neighborhood of that direction. By compactness take finitely many points \(v_i\) that work for all directions. The minimum over directions of the largest positive value is then positive. The separating-hyperplane criterion places a fixed ball around \(b_*\) inside their convex hull, even after sufficiently small perturbations of these values.

### 6.2. Positive localized polynomial kernels

Set \(\cos\theta(x,y)=1-\eta|E(x)-E(y)|^2\) with a constant \(\eta>0\) small enough that \(0\le\theta\le\pi/2\). Then \(\theta\asymp d(x,y)\). Choose an integer \(l\) with \(2l>e+K\) and an integer \(N\ge2\). Normalize the kernel
\[
       J_N(x,y)=c_N\left(\frac{\sin(N\theta(x,y))}
                                      {N\sin\theta(x,y)}\right)^{2l}
                                                                    \tag{OQ4}
\]
to integrate to one in \(y\), using the continuous value at the diagonal. Simultaneous invariance makes \(c_N\) independent of \(x\). The quotient of sines before division by \(N\) is the Chebyshev polynomial \(U_{N-1}(\cos\theta)\), by the sine recurrence. Hence (OQ1) puts each section of \(J_N\) in \(\mathcal V_{4blN}\).

There are constants independent of \(N\) such that
\[
 \begin{split}
  J_N(x,y)&\le C N^e(1+N d(x,y))^{-2l},\\
  J_N(x,y)&\ge c N^e\quad\text{if }d(x,y)\le c_0/N,\\
  \int d(x,y)^j J_N(x,y)\,d\mu(y)&\le C_j N^{-j}
                                   \quad(0\le j\le K).
 \end{split}                                                        \tag{OQ5}
\]
Here \(\mu\) is normalized volume. Indeed the absolute sine quotient in (OQ4) is at most \(\min(1,(N\sin\theta)^{-1})\) and is bounded below by a positive constant for \(N\theta\) sufficiently small. Uniform small-ball volumes comparable to radius to the \(e\)-th power and a sum over dyadic annuli give \(c_N\asymp N^e\) and all three estimates.

Fix a large constant \(A\ge1\) and take \(N=\lceil A/\sqrt u\rceil\) at each small positive \(u\). Put \(x_i=\exp_G(\sqrt u\,v_i)o\) and add \(x_0=o,\ v_0=0\). For the scaled moments of the densities \(J_N(x_i,\cdot)\) one has
\[
     b_{u,i}=\left(u^{-k_j/2}\int\phi_j(y)J_N(x_i,y)\,d\mu(y)\right)_j
             =P(v_i)+O(\sqrt u+A^{-1}).                            \tag{OQ6}
\]
The constants are uniform over the finite list and \(A\ge1\). Taylor's formula gives the leading value at \(x_i\). The gradient bound \(|d\phi_j(y)|\le C d(o,y)^{k_j-1}\) holds globally by local Taylor expansion and compactness. Integration along a minimizing geodesic from \(x_i\) bounds the variation by \(C d(x_i,y)(C'\sqrt u+d(x_i,y))^{k_j-1}\). Use (OQ5) and divide by \(u^{k_j/2}\) to get the stated error.

Choose \(A\) sufficiently large. Give a fixed sufficiently small weight \(\alpha>0\) to the central density \(J_N(o,\cdot)\) and weight \(\zeta_u=u^{K+2}\) to uniform probability. The latter contributes \(O(u^{K+2-K/2})\) to the scaled vector. If \(b_{u,\mathrm{vol}}\) is the vector for uniform probability, then
\[
        \frac{b_u-\alpha b_{u,0}-\zeta_u b_{u,\mathrm{vol}}}
                       {1-\alpha-\zeta_u}
           \ \in\ \operatorname{conv}\{b_{u,i}:i\ge1\}
\]
for all sufficiently small \(u>0\), by the fixed interior ball, (OQ3) and (OQ6). Choose the other weights by this inclusion. The resulting probability density is strictly positive, is supported in frequency at most \(4blN\), and has the exact \(K_u f(o)\) integrals for every \(f\in\mathcal V_D\). Its third absolute distance moment about \(o\) is \(O(u^{3/2})\), by (OQ5), the center displacements \(O(\sqrt u)\) and the chosen uniform weight.

Average this density over \(H\) in \(y\). All the conclusions persist because \(\mathcal V_D\) is invariant and \(f\mapsto K_u f(o)\) is \(H\)-invariant. Call the resulting density \(q_u^o\) and set
\[
                   Q_u(go,y)=q_u^o(g^{-1}y).
\]
This is well defined and smooth, invariant under simultaneous \(G\)-action, and a strictly positive stochastic kernel preserving \(\mu\). It acts by \(K_u\) on \(\mathcal V_D\). It commutes with the action and hence the Casimir, so all spectral subspaces reduce it. The frequency support in \(y\) is therefore a bound in \(x\) as well. For some fixed \(C_*,a,c>0\) we have
\[
 \begin{gathered}
            Q_u\text{ supported in frequency at most }C_*/\sqrt u,\\
            Q_u(x,y)\ge c\,u^{-e/2}\quad\text{for } d(x,y)\le a\sqrt u,
       \qquad
            \int d(x,y)^3 Q_u(x,y)\,d\mu(y)\le C u^{3/2}.
 \end{gathered}                                                     \tag{OQ7}
\]
The lower bound comes from the retained central weight. All coefficients and frequencies at this stage can depend on \(u\), while the constants in (OQ7) do not.

### 6.3. Excluding additional eigenvectors through the cutoff

Put \(P_{2u}=Q_uQ_u^*\) initially on \(Y\). It is reversible, positive semidefinite, strictly positive as a kernel, and agrees with \(K_{2u}\) on \(\mathcal V_D\). Its kernel is bounded below by \(c' u^{-e/2}\) for \(d(x,y)\le a\sqrt u/2\). Indeed integrate the product of the two \(Q_u\) rows over the ball of radius \(a\sqrt u/2\) about \(x\) and use (OQ7).

We claim a constant \(\gamma>0\) independent of \(u,\lambda\) gives
\[
      \langle f,(I-P_{2u})f\rangle
              \ge \gamma u\lambda\|f\|_2^2
          \qquad (Lf=\lambda f,\ \lambda\le C_*^2/u).              \tag{OQ8}
\]
Let \(p=\dim G\). For small \(r>0\) the pushforward of normalized Lebesgue measure on the Lie algebra ball \(|X|\le r\) by \(X\mapsto \exp_G(X)x\) is supported in \(d(x,y)\le r\) and bounded above by \(C r^{-e}d\mu(y)\). For the support, the group path has length \(|X|\) before applying the metric quotient. At \(o\), use the local diffeomorphism
\[
              X\longmapsto \big(\exp_G(X)o,\ \operatorname{pr}_{\mathfrak h}X\big).
\]
Its volume distortion is bounded near zero. The second coordinate ranges over a ball of volume \(O(r^{p-e})\). Division by the Lie ball volume and invariance under conjugation give the bound uniformly in \(x\).

Choose \(r=\eta_0\sqrt u\) with \(\eta_0\le a/2\) and \(\eta_0 C_*\le1\). By the preceding pushforward estimate and the kernel lower bound, the Dirichlet form of \(P_{2u}\) dominates a fixed positive multiple of
\[
                \mathop{\mathrm{avg}}_{|X|\le r}
                        \| f(\exp_G(X)\,\cdot)-f\|_2^2 .
\]
Here the factor \(u^{-e/2}r^e=\eta_0^e\) is fixed. On the energy-\(\lambda\) eigenspace the action generator \(X^\#\) is skew-adjoint, of norm at most \(|X|\sqrt\lambda\), since \(\sum_\alpha\|X_\alpha^\# f\|^2=\lambda\|f\|^2\). In the range in (OQ8) the norm is at most one. Hence \(\|(\exp X^\#-I)f\|^2\ge c\|X^\# f\|^2\) by the scalar inequality for \(e^{iv}-1\) on \(|v|\le1\). Averaging the right side gives \(c r^2\lambda\|f\|^2/(p+2)\) by rotational symmetry. This proves (OQ8).

Outside the stated frequency support the operator is zero. Within it the estimate strictly excludes any eigenvalue at or above \(e^{-2u\Lambda}\) on each energy \(\lambda>\Lambda\) with \(\gamma\lambda\ge2\Lambda\), by \(1-\gamma u\lambda\le1-2u\Lambda<e^{-2u\Lambda}\) for \(\Lambda>0\). For \(\Lambda=0\) use \(\gamma u\lambda>0\).

Only finitely many fixed eigenspaces can remain. Increasing \(D\) after obtaining \(\gamma\) would risk a circular choice of constants. Instead use the embedding and its pair products already in \(\mathcal V_D\). For any fixed smooth \(f\), extend it smoothly from \(E(Y)\) to the ambient Euclidean space and take its degree-two Taylor polynomial at \(E(x)\), evaluated at \(E(y)\). Denote the result by \(T_x(y)\). The family lies in a bounded subset of \(\mathcal V_D\), has the same two-jet as \(f\) at \(x\), and satisfies \(|f(y)-T_x(y)|\le C_f d(x,y)^3\) uniformly. By (OQ7),
\[
           Q_u f(x)=K_uT_x(x)+O_f(u^{3/2})
                    =f(x)-u Lf(x)+O_f(u^{3/2}).
\]
The last step is finite-dimensional Taylor expansion on \(\mathcal V_D\). Apply this to a fixed orthonormal basis of the remaining finite spectral sum. On each such eigenspace the operator norm of \(Q_u\) is at most \(1-u\lambda+O(u^{3/2})\). Its square is strictly below \(e^{-2u\Lambda}\) for \(\lambda>\Lambda\) and all sufficiently small \(u\). The subspace reduces \(Q_u\), so the bound is valid for \(P_{2u}\). This proves the full cutoff for every \(0<u\le u_0\), with \(u_0>0\) fixed.

### 6.4. Common nodes, arbitrary steps and the two orbits

Fix \(0<t<u_0\) and take \(\Omega\ge\max(D,C_*\sqrt{2/t})\) of order \(t^{-1/2}\). Choose positive probability cubature for \(\mathcal V_{2\Omega}\) by finite-dimensional convexity, omitting zero weights and merging repeated nodes. Its size is at most \(1+\dim\mathcal V_{2\Omega}=O(t^{-e/2})\) by the compact-manifold Weyl bound. By (OQ1) evaluation \(J\) on these nodes is isometric on \(\mathcal V_\Omega\). For \(\tau=2u\in[t,2u_0]\), transport \(P_{2u}\) to \(JP_{2u}J^*\). Its entries are \(P_{2u}(x_i,x_j)\) times the destination weight. The operator is strictly positive entrywise, stochastic, reversible and positive semidefinite. The unused evaluation complement has eigenvalue zero. All prescribed low multipliers and the strict complementary spectral exclusion are therefore unchanged.

For \(\tau>2u_0\), take \(m=\lceil\tau/(2u_0)\rceil\) and use the \(m\)-th power of the discrete step at \(\tau/m\in[u_0,2u_0]\). Positivity of its spectrum prevents any complementary eigenvalue from crossing the new threshold \(e^{-\tau\Lambda}\). This gives a transition on the same nodes for each named time. Every composition acts on \(J\mathcal V_D\) by the specified smooth heat. Products through \(q\) stay in this subspace by (OQ1), and evaluation preserves each such product and its final integral. Thus the comparison is exact. \(\square\)

For Q1 apply this to the 56-dimensional orbit with \(q=7,\Lambda=20\). The same records on the 70-dimensional orbit therefore have finite comparisons of size \(O(t^{-28})=o(t^{-35})\). All sites can be placed consecutively on a line at the prescribed spacing, giving a finite cap for that fixed \(t\) and every named step at least \(t\). Equality through seven refers to the declared records, not a map between the two orbits or an identification of their entire multiplication algebras. The power \(28\) here is an upper bound. The proof does not establish its optimality for either orbit.
