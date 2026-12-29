# Sharp nearest-neighbor scalar rigidity and the first curved dimension

**Update.** For eigenphases, [LP4](localdual_poles.md) strengthens the geometric threshold of Section 7 to the sharp value \(3/2\), from the dimension of the root words alone. LE1 and LE6 below also determine individual site vectors under their additional hypotheses.

## 1. A graph threshold forcing an angular torus

Take a fully local complex scalar dual as in [LT](localdual_test.md), with fixed smooth embedding observables on a closed connected \(d\)-manifold \(M\), \(d\ge1\). Assume that the real observed span, with constants, contains the real and imaginary parts of \(s\ge1\) smooth phases
\[
             U=(U_1,\ldots,U_s):M\longrightarrow(S^1)^s
\]
of modulus one. Suppose they satisfy no nonzero complex Laurent polynomial identity on \(M\). This is strictly an algebraic condition. Neither surjectivity of \(U\), immersion, a Haar law, nor a torus topology is assumed.

The joint support graph \(X\) on the scalar sites records all nonzero off-diagonal entries of the embedding multipliers and the Laplacian \(L\). Write
\[
      h_s(R)=\#\{p\in\mathbb Z^s:|p|_1\le R\}
              =\sum_{j=0}^s2^j\binom{s}{j}\binom{R}{j},
              \qquad h_0(R)=1 ,
\]
for integer \(R\ge0\). Write \(V(R)=\sup_z |B_X(z,R)|\), counting edges. The root monomials \(U^p\) imply \(V(R)\ge h_s(R)\) by independence. We prove rigidity at a sharp geometric separation between axial and diagonal jumps.

**Theorem LE.** Suppose
\[
                 \liminf_{R\to\infty}
                 \frac{V(R)-h_s(R)}{h_{s-1}(R)}<1 .               \tag{LE1}
\]
Then \(d=s\), \(U\) is a diffeomorphism onto the torus and carries probability volume to Haar measure. In these angles every site vector is a Fourier character times a scalar of absolute value one. Each character occurs exactly once up to such a scalar. The joint graph is precisely the standard lattice with axial edges. All observed functions and all entries of the cometric are trigonometric polynomials of \(\ell^1\)-degree at most one. The determinant of the cometric is a positive constant.

Conversely, if \(U\) is a diffeomorphism to the torus with all observed functions and cometric entries of this form and constant positive cometric determinant, then the Fourier basis is a fully local scalar dual and \(V(R)=h_s(R)\). Thus these same conditions characterize existence on **any subset of \(a\mathbb Z^s\)** with fixed positive spacing \(a\) and a common jump bound
\[
                               a\le J<\sqrt2\,a .                  \tag{LE2}
\]
Indeed (LE2) permits only axial edges, hence \(V(R)\le h_s(R)\). The threshold \(\sqrt2\) here describes the lattice geometry, not a restriction on arbitrary Euclidean separated placements.

If the phases are eigenfunctions, the cometric is constant for \(d\le3\). In dimension four there is a complete classification, given in Section 5. Besides the constant case precisely the single-angle elliptical shears there are possible. They have strictly negative constant scalar curvature. In particular the [UD3](../dcet2/duality_curvature.md) example with rotating unit shear gives sharp first failure of flatness even for a complete embedding cutoff. Constant eigenvalue across all phases is unnecessary.

## 2. Short relations force Laurent polynomials on a common dense set

Let \(v_z\in C^\infty(M,\mathbb C)\) be the orthonormal site vectors. Smoothness follows from invariance of finite-support vectors under \(L\) and the elliptic domain descriptions. The algebraic span \(\mathcal V\) of these vectors contains the constant \(1\) at the root \(o\), is invariant under multiplication by every observed phase and its conjugate, and is invariant under \(L\). For the Laurent ring \(A=\mathbb C[Z_1^{\pm1},\ldots,Z_s^{\pm1}]\) write \(A_R=\operatorname{span}\{Z^p:|p|_1\le R\}\). Evaluation at \(U\) is injective by hypothesis.

**Lemma LE3.** For every \(v\in\mathcal V\) there are \(P,D\in A\), \(D\ne0\), such that \(v=P(U)\) on the open set \(D(U)\ne0\). This open set is nonempty. Moreover the same choice of \(D\) can be used for any specified finite list of vectors.

**Proof.** The vector \(v\) is supported within some distance \(l\) of \(o\) since \(X\) is connected by cyclicity. Consider the ideal
\[
         I=\{P\in A:P(U)v\in A(U)\}.
\]
The spaces \(A_R(U)\) and \(A_{R-l}(U)v\) are supported in the root ball of radius \(R\). Consequently
\[
        V(R)\ge h_s(R)+
                 \dim A_{R-l}/(I\cap A_{R-l}) .                   \tag{LE3}
\]
If \(I=0\), this contradicts (LE1). Otherwise choose \(D\ne0\) with \(D(U)v=P_0(U)\) and reduce \(P_0/D=P/Q\) in the fraction field, taking \(Q=1\) in the zero case. Every element of \(I\) is divisible by \(Q\). Indeed cross-multiply the two representations, use injectivity and unique factorization in the Laurent ring. If \(Q\) is a nonunit, it has positive width in at least one exponent. Width in that exponent is additive on nonzero products, by taking highest and lowest coefficients over the domain of the remaining variables. Thus no nonzero Laurent polynomial in only the other \(s-1\) coordinates belongs to \(I\), and the extra dimension in (LE3) is at least \(h_{s-1}(R-l)\). Its ratio to \(h_{s-1}(R)\) tends to one, again impossible. Hence \(P_0/D\) is a Laurent polynomial. This proves the assertion on \(D(U)\ne0\). For finitely many vectors take the product of the denominators, which remains nonzero on some open set by algebraic independence. \(\square\)

An open zero set of a smooth function could a priori have been omitted in this conclusion. The next step is why real analyticity of the starting manifold is unnecessary.

**Lemma LE4.** For every \(v\in\mathcal V\) the equality \(v=P(U)\) in Lemma LE3 holds on the entire manifold.

**Proof.** Let \(F=(\operatorname{Re}U_i,\operatorname{Im}U_i)_{i=1}^s\). Apply LE3 simultaneously to \(v\), the original embedding tuple \(x\), and the entries \(\Gamma(F_i,F_j)\). All these vectors lie in \(\mathcal V\) by the constant root, finite propagation and the identity
\[
                M_{\Gamma(f,h)}=-\tfrac12[[L,M_f],M_h].
\]
On \(O=\{D(U)\ne0\}\), all listed functions are Laurent polynomials of the phases and therefore ordinary polynomials in \(F\), taking real parts as needed. In particular \(x=P_x(F)\). This identity and its derivative persist on \(\overline O\). Since \(x\) embeds \(M\), \(dF\) has rank \(d\) everywhere on \(\overline O\).

For each \(i\) take the complete smooth flow of the vector field \(\nabla F_i\). Along an orbit from \(O\) the tuple \(F\) satisfies a polynomial differential equation while the orbit lies in \(\overline O\), since its derivatives are \(\Gamma(F_i,F_j)\). We claim that this orbit stays in \(\overline O\) at every time. Near the starting time it lies in \(O\) and the solution in the \(F\) variables is analytic. At a putative first finite right endpoint of the maximal interval staying in \(\overline O\), the solution to that polynomial differential equation continues analytically past the endpoint by compactness of the range and analytic ordinary differential equation existence. The composition with the real polynomial \(|D(U)|^2\) is analytic along the continued solution and nonzero at the start. Thus at the endpoint it is either positive or has a finite-order zero. The actual smooth orbit has identical jets there by agreement to the left. Its composition with \(|D(U)|^2\) is consequently nonzero immediately to the right, contradicting maximality. Negative time works identically.

By continuity of each flow the closed set \(\overline O\) is invariant. Its tangent-spanning gradients there imply it is open, by the inverse function theorem on successive flows of \(d\) independent gradients through each point. It is nonempty, hence all of \(M\). The asserted equality follows by continuity. \(\square\)


## 3. Monomial site vectors and the Haar law

By LE4 write \(v_z=P(U)\) for a nonzero Laurent polynomial \(P\). This time use balls centered at \(z\) itself. They contain \(A_R(U)v_z\), of dimension \(h_s(R)\), by injectivity and the domain property of \(A\). They also contain \(A_{R-l}(U)\), where \(l=d_X(z,o)\). If \(P\) is not a monomial, choose an exponent in which its width is positive. All Laurent polynomials in the other \(s-1\) variables intersect \(P A_R\) only in zero, by additivity of width. This gives
\[
                     |B_X(z,R)|\ge h_s(R)+h_{s-1}(R-l),
\]
contradicting (LE1). Hence every site vector is \(c_z U^{p_z}\) with \(|c_z|=1\). Orthogonality makes the \(p_z\)'s distinct. Conversely every \(U^p\) occurs in \(\mathcal V\), by applying phase multiplications to \(1\). Linear independence forces \(p=p_z\) for some \(z\).

The Fourier coefficients of the pushforward measure under \(U\) are zero away from zero by orthogonality. Trigonometric polynomial density gives Haar probability, and the compact image is therefore the whole torus. The original embedding is a polynomial of \(F\) by LE4. Consequently \(U\) is injective and immersive. A compact \(d\)-dimensional immersion has Haar-null image if \(d<s\), by covering coordinate patches with balls of small radii. Since \(d\le s\) by immersion, \(d=s\) and \(U\) is a diffeomorphism. Constant Haar density forces the determinant of the angular cometric \(A=(A_{ij})\) to be constant. The entries are trigonometric polynomials, by writing \(d\theta_i=\cos\theta_i\,d\sin\theta_i-\sin\theta_i\,d\cos\theta_i\) in the expression for \(\Gamma\) and using LE4.

## 4. Eliminating extra frequencies

Identify the joint graph with its new vertex labels \(p\in\mathbb Z^s\). It contains every standard axial edge, by the phase multiplications. For a missing restriction on a Fourier frequency \(a\) of an observed function or of \(A\), suppose \(|a|_1\ge2\). In the first case multiplication supplies \(p\to p+a\) for every \(p\). In the second, the divergence formula of the positive Laplacian in Haar coordinates gives the coefficient up to the basis phases,
\[
                    (p+a)^\top \widehat A(a)p .
\]
As a polynomial of \(p\) this is nonzero, since \(\widehat A(a)\) is symmetric and nonzero and gives its quadratic part. Thus in either case a nonzero polynomial \(Q(p)\) of degree at most two witnesses the edge wherever it is nonzero.

For every \(R\) choose an integer center \(p_0\) with \(Q(p_0+j a)\ne0\) for \(0\le j<R\). This is possible because the product is a nonzero polynomial and the integer lattice is Zariski dense. In the radius-\(R\) graph ball the axial ball of radius \(R\) is now supplemented by all vertices of \(p_0+\lfloor 3R/4\rfloor a\) plus an axial ball of radius \(\lfloor R/8\rfloor\). These two sets are disjoint for large \(R\), by \(|a|_1\ge2\). This contradicts (LE1). Hence the remaining edge set and Fourier stencils are exactly as claimed. Conversely these conditions imply bounded axial jumps and the full claimed unitary model via the Fourier basis. Finite-support vectors are smooth and the exact Laplace domain is transported. This proves the main part of LE.

The size cutoff in (LE2) is sharp for the conclusion that the two axial stencils suffice. For \(s\ge2\) one can add \(\cos(\theta_1+\theta_2)\) to the angular embedding of a flat torus. The new generator has exact jumps \(\sqrt2\,a\) in the original Fourier model. By LE the same enlarged tuple cannot have a scalar presentation on a subset of \(a\mathbb Z^s\) at any smaller jump cap.

## 5. Eigenphases in dimensions up to four

Assume now that \(L U_j=\lambda_j U_j\) for every \(j\). This uses equality of the two real eigenvalues for each angular pair but allows different \(\lambda_j\) between pairs. The real and imaginary parts of this equation give
\[
      A_{jj}=\lambda_j,\qquad \sum_i\partial_i A_{ij}=0.
\]
Thus the constant diagonal is prescribed and the divergence of each column vanishes. With the stencil already proved,
\[
          A=A_0+\sum_{l=1}^d
                     (C_l\cos\theta_l+S_l\sin\theta_l),             \tag{LE4}
\]
where \(A_0\) is positive definite symmetric, and \(C_l,S_l\) are real symmetric with zero diagonal and vanishing \(l\)-th rows and columns. In dimensions one and two this leaves only the constant term. In dimension three each variable changes just one off-diagonal entry. Holding the others fixed, the determinant is a quadratic of that entry with strictly negative leading coefficient equal to minus the remaining diagonal entry. Since a nonconstant sinusoid takes an interval of values, constancy of the determinant forces constancy of the entry.

**Theorem LE5.** In dimension four, if \(A\) is nonconstant, after permuting the four angular variables and writing \(t=\theta_4\), it is exactly of the form
\[
   A=
    \begin{pmatrix}
       a & w(t)^\top & b\\
       w(t) & H & c\\
       b & c^\top & e
    \end{pmatrix},\qquad
      D=H-cc^\top/e,\qquad
      w(t)=bc/e+D^{1/2}r\,O\binom{\cos t}{\sin t}.                \tag{LE5}
\]
Here \(a,b,e\) are real constants, \(c\in\mathbb R^2\), \(H\) is symmetric \(2\times2\), \(O\) orthogonal, \(e>0\), \(D>0\), and \(0<r^2<a-b^2/e\). These are necessary and sufficient. Its scalar curvature is the strictly negative constant
\[
                 -\frac{e\,r^2}{2(a-b^2/e-r^2)} .                 \tag{LE6}
\]

**Proof.** Suppose the fourth variable contributes. The three possibly varying off-diagonal entries among the first three indices have first positive Fourier coefficients \(z_{12},z_{13},z_{23}\) in \(t\). The third positive Fourier coefficient of \(\det A\) is \(2e\,z_{12} z_{13} z_{23}\), since none of the fourth row contributes and the varying diagonal entries are zero. Thus at least one of the three is zero. If only one were nonzero, the determinant as a polynomial of that one real entry would have strictly negative quadratic leading coefficient, the negative complementary principal minor, and could not be constant. Hence precisely two vary. Permute so they are \(A_{12},A_{13}\).

Temporarily allow all blocks in (LE5) except the diagonal to depend on the remaining angles. Write \(w=w_0+W(\cos t,\sin t)^\top\) with constant \(W\). Taking the Schur complement of \(e\) and then of \(D\) gives
\[
       \det A=e\det D\big(a-b^2/e-
              (w-bc/e)^\top D^{-1}(w-bc/e)\big).
\]
The second harmonics vanish precisely if \(W^\top D^{-1}W=\kappa I_2\) with \(\kappa>0\), since \(D>0\) and \(W\ne0\). Thus \(W\) is invertible. The first harmonics then force \(w_0=bc/e\). Consequently \(D=\kappa^{-1}WW^\top\) is a scalar multiple of a single fixed positive matrix. Its diagonal entries are constants \(H_{ii}\) minus \(c_i^2/e\). In the triple of indices \(2,3,4\), \(c_1=A_{24}\) is independent of \(\theta_2,\theta_4\), and \(c_2=A_{34}\) is independent of \(\theta_3,\theta_4\). Proportional diagonal entries of \(D\) force both squares to depend only on \(\theta_1\). Since the entries are continuous and the excluded angle circles are connected, each \(c_i\) depends only on \(\theta_1\). Thus \(D\) and \(\kappa\) depend only on \(\theta_1\). Also \(b=A_{14}\) and \(w_0\) are independent of \(\theta_1\).

If \(b\) is not identically zero, \(w_0=bc/e\) implies that \(c\) is constant. Thus \(D,\kappa,H\) are constant and constancy of the determinant forces \(b^2\), hence \(b\), constant. Otherwise \(b=0\). Write \(D=\eta WW^\top\) with \(\eta=1/\kappa\). The determinant is then \(e\det(WW^\top)(a\eta^2-\eta)\). Its constancy and positivity of \(a\) force \(\eta\) constant. The diagonal equations now make \(c_i^2\), hence \(c_i\), constant, and consequently \(H\) is constant. In both cases set \(r^2=\kappa\) to get (LE5) with \(O=r^{-1}D^{-1/2}W\). The inequalities in (LE5) are exactly positivity by Schur complement. Conversely (LE5) meets (LE4), the eigenphase and constant determinant equations, proving sufficiency for the angular generators.

For the curvature computation take local coordinates \(x_1=\theta_1-bt/e,\ (x_2,x_3)^\top=(\theta_2,\theta_3)^\top-ct/e,\ s=t/\sqrt e\). Rescale the last two \(x\)-coordinates by \(O^\top D^{-1/2}\). The cometric becomes a direct unit normal block and a three-dimensional tangential block
\[
               G(s)=\begin{pmatrix}\alpha&r u(s)^\top\\
                               r u(s)&I_2\end{pmatrix},
      \qquad \alpha=a-b^2/e,\quad
              u(s)=(\cos(\sqrt e\,s),\sin(\sqrt e\,s))^\top .
\]
This is a local computation, with no lattice restriction on the linear change. The covariant metric is \(ds^2+h(s)\), \(h=G^{-1}\), tangentially constant with constant determinant. As in [UD3, Section 1](../dcet2/duality_curvature.md), the scalar curvature is \(-\tfrac14\operatorname{tr}((G'h)^2)\). In the tangential frame consisting of the first coordinate and the unit vectors \(u,u'/\sqrt e\), \(G'\) has only the symmetric pair \(r\sqrt e\) between the first and third directions. Also \(h_{11}=(\alpha-r^2)^{-1}\), \(h_{33}=1\), \(h_{13}=0\), giving (LE6). \(\square\)

The classification specifies exact full local operator matrices for given phases. To impose in addition completeness of a particular Laplace cutoff, require that every other spectral direction be above it. This is automatic for the unit diagonal example with \(\rho<1/2\) in UD3 by the flat Rayleigh gap. It is not part of the general eigenphase hypothesis.


## 6. Sparse excess degree and one exact local patch

We strengthen the rigidity result in the eigenphase case. This time no ambient growth cap, separation or geometric assumption on the joint graph is needed beyond bounded degree. As before we have a complex scalar full operator dual on a smooth closed connected manifold. The angular pairs are in the observed span and Laurent-independent, and each \(U_j\) is an eigenfunction. Write \(B_R=B_X(o,R)\).

**Theorem LE6.** If
\[
              \liminf_{R\to\infty} R^{-s}
                   \#\{z\in B_R:\deg_X(z)>2s\}=0 ,               \tag{LE7}
\]
then all conclusions of LE concerning the smooth source hold, including the four-dimensional classification LE5. In addition every site \(z\) with all degrees at most \(2s\) in \(B_X(z,4)\) is a scalar multiple of an angular Fourier character, and its neighbors all have Fourier labels when they in turn have such patches. In particular a uniform degree cap \(2s\) suffices for exact scalar rigidity on any graph. This proves the same conclusions as (LE2) under the eigenphase assumption without fixing a lattice or a Euclidean jump length. If the source fails the smooth conclusions, every sufficiently large root ball contains at least \(cR^s\) sites of degree \(>2s\).

### Large patches from cyclicity

Call a site vector regular when it is killed by no nonzero Laurent polynomial multiplier. At least \(h_s(R)\) sites in \(B_R\) are regular. Indeed choose for each irregular site in the ball a nonzero annihilator and multiply these finitely many annihilators to form \(D\), taking the empty product as one. Multiplication by \(D(U)\) takes the span in the ball to a space of dimension at most the number of regular sites. It takes the subspace \(A_R(U)1\) injectively to its product by \(D\), since the root has no Laurent relation. This proves the count. For any fixed \(l\), the \(l\)-neighborhood of the excess-degree sites in \(B_R\) has size \(o(R^s)\) along a subsequence in (LE7) by bounded degree. The smaller \(B_{R-l}\) has order at least \(R^s\) regular sites. Hence there are arbitrarily large patches with a regular center and no degree \(>2s\).

If \(v\) is a regular site with degree at most \(2s\), \(A_1(U)v\) fills the span of the site and its neighbors, by the dimension \(2s+1\). Every neighbor \(w\) is a nonzero linear Laurent polynomial \(P(U)\) times \(v\), hence also regular by the domain property of the formal Laurent ring. If that neighbor has degree at most \(2s\), also \(v=Q(U)w\) for \(Q\in A_1\). Therefore \(PQ=1\) and the two multipliers are monomials times nonzero constants. Their exponents are nonzero by orthogonality, and the coefficients have modulus one. All \(2s\) signed basis exponents occur in this neighbor list by independence. Iteration places \(U^p v\) at distinct individual sites up to phases for \(|p|_1\le l\) in a patch of that radius around a regular center, with the complete axial neighbor list in its interior. Orthogonality then forces the Fourier moments of \(U_*(|v|^2\,d\mu)\) of positive degree through \(l\) to vanish. Taking arbitrarily large patches, these probability measures converge weakly to Haar by trigonometric approximation. Each is supported on the compact set \(U(M)\). Hence \(U\) is onto and \(d\ge s\).

### One regular patch determines the smooth geometry

Use a single patch of radius at least four with regular center vector \(v\). Multiplication by the embedding functions shows \(x=P(F)\) on \(\{v\ne0\}\) with axial trigonometric \(P\). Thus \(d\le s\), and \(dF\) has full rank on its closure. Moreover \(Lv\) and \(L(U_j v)\) are bounded smooth functions of \(F\) times \(v\) by the axial neighbor description, as is \(L(\bar U_j v)\). Since each phase is an eigenfunction,
\[
        2\Gamma(U_j,v)=\lambda_j U_j v+U_j Lv-L(U_jv)
\]
and likewise for the conjugate. Consequently along each flow of \(\nabla F_i\) the scalar \(v\) solves a first-order homogeneous ordinary differential equation with smooth complex coefficient. Its nonzero set and its closure are invariant in both directions. On that closure the fields span the tangent spaces. Their flows show that the closure is open and hence all of \(M\). Now they span everywhere, so all their orbits are open, and the nonzero set is all of \(M\). This proves \(x=P(F)\) globally, and \(U\) is an injective immersion by the embedding assumption on \(x\). The previously proved surjectivity makes it a diffeomorphism, with \(d=s\).

Write the cometric in these coordinates as \(A\), and normalized volume as \(\omega(\theta)\) times Haar. At interior labels \(|p|_1\le2\) we have
\[
       \frac{L(U^p v)}{U^p v}
               = \frac{Lv}{v}+p^\top A p
                  -i\sum_j p_j \omega^{-1}
                           \sum_i\partial_i(\omega A_{ij})
                  -2i p^\top A\frac{\nabla_\theta v}{v}.          \tag{LE8}
\]
Here \(\nabla_\theta\) denotes the column of ordinary angular derivatives. The left side is an axial trigonometric polynomial by the neighbor description. Taking second differences in \(p\) proves the same stencil for all entries of \(A\). The eigenphase equations give constant diagonal and \(\operatorname{div}(\omega A)=0\). Hence
\[
                     A\nabla_\theta\log\omega=-\operatorname{div} A .
\]
The right side is divergence free because every off-diagonal entry has only axial frequencies and the diagonal is constant. Taking the flat integral after pairing with \(\nabla_\theta\log\omega\) proves that the latter vanishes by positivity. Thus \(\omega=1\) and \(\operatorname{div} A=0\). We have obtained the smooth conclusions of LE.


### The phase of the local site vector

Every site is now regular because no nonzero Laurent polynomial can vanish on an open subset of the angular torus. The patch argument up to and including nonvanishing thus works about any site having a radius-four patch of small degrees. Write \(w=|v|^2>0\). From (LE8) the real vector field
\[
                      B=A\nabla_\theta\log w
\]
has axial trigonometric entries. For each axial test trigonometric polynomial \(f\) of degree at most one,
\[
       \int w B\cdot\nabla_\theta f\,d\theta
                =\int w L f\,d\theta=0,
\]
using the eigenphase equations and the zero moments of \(w\). All Haar measures here are normalized. Since \(B\cdot\nabla_\theta f\) has degree at most two, the factor \(w\) may be dropped by those same moments. Integration by parts and the axial stencil then show \(\operatorname{div}B=0\). Hence \(w\) is constant, and is one by normalization.

The phase of \(v\) may be written \(k\cdot\theta+h(\theta)\) for an integer vector \(k\) and a real smooth periodic \(h\), by lifting to the universal cover and subtracting the integer periods. Equation (LE8) shows \(A(k+\nabla_\theta h)\) has axial entries and the real part of \(Lv/v\) gives
\[
                  (k+\nabla_\theta h)^\top A(k+\nabla_\theta h)
\]
with axial stencil as well. Taking divergence of the vector field and using \(\operatorname{div}A=0\) gives \(Lh\) axial. Since the axial modes are eigenfunctions and the kernel comprises the constants, \(h\) is itself axial. At frequency \(2e_j\) the displayed quadratic energy now has coefficient \(-\lambda_j\widehat h(e_j)^2\). Indeed three nonzero axial factors have odd coordinate-sum parity, so cannot contribute, and \(A_{ij}\) contains no frequency \(\pm e_j\) by the divergence-free condition and the axial stencil. The indicated coefficient must vanish. Thus \(h\) is constant, proving the site-vector assertion. \(\square\)

The assumption on excess-degree sites in LE6 allows exceptional regions. It cannot generally force every site to be a character, since a rotation of one distant pair of sites preserves the root and full unitary data and can produce finitely many exceptional edges.

The [independent review](audit_extreme.md) gives further sharpness and cutoff tests. These rigidity statements use complex scalar sites. For a real scalar presentation satisfying (LE1), complexify the real vectors. The proof would force every nonconstant basis vector to be a scalar multiple of a single character, impossible for a real-valued vector on a Haar torus. The impossibility applies in particular at (LE2).


## 7. A leading-volume gap for the smooth geometry

We now distinguish the smooth classification from the classification of the individual site vectors. The latter is sensitive even to a finite basis change. For the former it suffices to bound the leading volume by a constant marginally larger than one. Write \(B_R=B_X(o,R)\) as before.

**Theorem LE7.** Suppose
\[
                     \liminf_{R\to\infty}\frac{|B_R|}{h_s(R)}
                                                   <\frac76 .      \tag{LE9}
\]
Then \(d\le s\), the phase tuple is an embedding into the torus, and all specified observables and angular gradient entries are axial trigonometric polynomials. For eigenphases, Section 8 proves \(d=s\) and all the smooth conclusions of LE5, including Haar law. This uses only the ball volumes at the root.

### Laurent multipliers of bounded propagation

Let \(f\) be a smooth scalar function whose multiplication has graph propagation at most the positive integer \(c\). Suppose
\[
                     \liminf_R |B_R|/h_s(R)<1+1/(2c).
\]
As in LE3, this implies a representation \(D(U)f=P(U)\) with \(D,P\in A\), \(D\ne0\), since otherwise \(A_R(U)+fA_{R-c}(U)\) already gives asymptotic ratio two. Suppose the reduced fraction has nonunit denominator \(Q\). Choose an irreducible factor \(Q_1\) of \(Q\) with positive width in one variable, say \(Z_s\) after reordering. Every nonzero polynomial in the first \(s-1\) variables is a unit with respect to the \(Q_1\)-valuation, by width additivity. Consequently
\[
       A_R(U),\qquad f^l A_{R-cl}^{(s-1)}(U)
                      \quad (1\le l\le R/c)
\]
are in direct sum, each of full expected dimension. In this display \(A_r^{(s-1)}\) is the Laurent space in the first \(s-1\) variables. Indeed a nontrivial relation can be cleared by multiplying by a sufficiently high power of \(D(U)\), giving a formal Laurent identity by independence. In the fraction field the highest power of the reduced fraction occurring with nonzero coefficient has strictly lowest \(Q_1\)-valuation, impossible. The resulting extra dimensions are
\[
           \sum_{1\le l\le R/c} h_{s-1}(R-cl)
                           \sim \frac{1}{2c} h_s(R).
\]
All these functions are supported in \(B_R\), proving that the reduced fraction has unit denominator.


### The reported stencil

Apply the preceding argument simultaneously to all specified observables and to \(\Gamma(F_i,F_j)\). The former have propagation one, the latter at most three by the double commutator. For real inputs one may take real Laurent representatives by taking real parts on the open set in question. The flow argument of LE4 for the joint denominator gives the identities globally. It also shows \(F\) is an embedding, so \(d\le s\). Write \(A_{ij}\) for the pairings of the angular differential forms. They too are trigonometric polynomials, by the formula in Section 3.

The weighted polynomial counting argument [AE4 in the extreme-geometry audit](audit_extreme.md) now gives the claimed axial stencils. Indeed for a multiplier of propagation \(c\) with Laurent support \(P\), its powers on the root together with phase monomials show
\[
                 \liminf_R |B_R|/h_s(R)
                   \ge \frac{1}{c}\mathbb E_\varepsilon
                    \max\{c,\max_{w\in P}\varepsilon\cdot w\}
\]
for independent uniform signs \(\varepsilon\). For a high frequency \(|w|_1\ge2\) of an observed function take \(c=1\). If instead it occurs in \(A_{ij}\), take a generic linear combination of all the signed phase gradient products \(\Gamma(U_i^{\pm1},U_j^{\pm1})\) with \(c=3\). The maximum over the supports includes \(2+|\varepsilon\cdot w|\) in the latter case by the shifts of the signed products, and \(|\varepsilon\cdot w|\) in the former by conjugate symmetry. Since \(\mathbb E_\varepsilon(|\varepsilon\cdot w|-1)_+\ge1/2\) in either case, both contradict (LE9). For the inequality, replacing each summand of positive integer weight \(a\) by \(a\) independent signs lowers the expectation by convexity, and dropping all but two signs lowers it further by conditioning.

At \(d=s\) the embedding is onto by openness and compactness. For eigenphases the divergence argument following (LE8) forces Haar probability and finishes the classification. \(\square\)


## 8. An axial cometric cannot have a hidden angular relation

The preceding proof gave \(d\le s\) in the leading-volume theorem. There is a separate rigidity argument giving equality for eigenphases, without a differential rank hypothesis.

**Theorem LE8.** Suppose \(U:M^d\to\mathbb T^s\) is a smooth embedding with Laurent-independent phases, each phase is a Laplace eigenfunction, and the pairings \(A_{ij}=\Gamma(\theta_i,\theta_j)\) of the angular forms have only axial frequencies of degree at most one in these phases. Then \(d=s\), \(U\) is onto, the normalized volume is Haar, and the cometric is (LE4). Consequently under (LE9) the entire smooth classification, including LE5, holds for eigenphases without assuming \(d=s\).

**Proof.** Write \(\alpha_j=d\theta_j\) for the globally defined pullbacks of the angular forms, with \(U_j=e^{i\theta_j}\). The eigenfunction equations give
\[
              |\alpha_j|^2=\lambda_j>0,\qquad d^*\alpha_j=0.
\]
Indeed in any angular lift \(L e^{i\theta_j}=(|\alpha_j|^2+iL\theta_j)e^{i\theta_j}\), and no phase is constant by independence. The \(\alpha_j\) are closed harmonic forms with periods in \(2\pi\mathbb Z\).

Write the unique ambient extension as
\[
                 A(\theta)=A_0+\sum_{l=1}^s
                        (C_l\cos\theta_l+S_l\sin\theta_l).
\]
We use real symmetric coefficient matrices. The diagonal is the constant vector \((\lambda_j)\) on the whole torus by independence. Along \(U(M)\) the matrix is positive semidefinite of rank \(d\), and its image is the tangent space of this embedded submanifold in the angular trivialization. Every \((d+1)\)-minor is zero on the entire torus by independence. Thus on an ambient neighborhood \(O\) of \(U(M)\) the matrix is positive semidefinite of constant rank \(d\), by persistency of the \(d\) positive eigenvalues. We can restrict to the case \(d<s\), seeking a contradiction.

The vector fields \(X_i=Ae_i\) on the angular torus are tangent along \(U(M)\). Thus \([X_i,X_j]\) is tangent there as well. The \((d+1)\)-minors formed by appending this bracket to \(A\) are trigonometric polynomials vanishing on \(U(M)\). By independence they vanish identically, so
\[
                     [X_i,X_j]\in\operatorname{im} A
                                      \quad\text{on }O.            \tag{LE11}
\]
No integrability assertion away from the regular neighborhood is required.

At any \(\theta\in O\), \(n\in\ker A(\theta)\), put
\[
                D_l=(\partial_l A)n,\qquad D=[D_1\ \cdots\ D_s].
\]
Extend \(n\) locally as a smooth kernel section, possible by constant rank. Differentiation gives \(D_l=-A\partial_l n\), hence \(D_l\in\operatorname{im}A\) and \(n^\top(\partial_l A)n=0\). For distinct \(l,k\) differentiate the latter equation in direction \(k\). Since \(\partial_k\partial_l A=0\), this gives
\[
              D_l^\top A^\dagger D_k=0 \quad(l\ne k),
\]
where \(A^\dagger\) is inverse on the image and zero on the kernel. Thus the nonzero columns of \(D\) are linearly independent. On the other hand, pairing (LE11) with \(n\) gives
\[
                      D A=(D A)^\top=A D^\top.                    \tag{LE12}
\]
Indeed \(n^\top d X_j(X_i)=e_j^\top D A e_i\). For each \(l\) with \(D_l\ne0\), independence of the nonzero columns gives \(e_l\in\operatorname{im}D^\top\), so
\[
                         A e_l\in\operatorname{im}D .
\]

If there is a point of the kernel bundle over \(O\) with \(D\ne0\), take a point where its rank is maximal and fix one such \(l\). Work near it in the kernel bundle where the rank and active columns stay fixed. There is a smooth choice of \(u\) with \(D u=-A e_l\), for instance by solving on those independent columns. The field
\[
                         \dot\theta=u,\qquad \dot n=e_l
\]
is tangent to the kernel bundle, since the differential of \(A(\theta)n\) along it vanishes. This is the exact tangent criterion by constant rank, or by solving the kernel equation with a fixed nonsingular \(d\)-minor. Integration on a short interval gives vectors \(n(\tau)=n(0)+\tau e_l\) lying in the kernels at \(\theta(\tau)\).

For each fixed kernel pair \((\theta,n)\), the function \(n^\top A(\theta')n\) of \(\theta'\) has local minimum zero at \(\theta\). Since it is a sum of separate first harmonics plus a constant, this is a global minimum and
\[
              n^\top A_0 n
                 =\sum_j\sqrt{(n^\top C_j n)^2+
                               (n^\top S_j n)^2}.                 \tag{LE13}
\]
Along the constructed short interval the left side is quadratic in \(\tau\) with strictly positive leading coefficient \(\lambda_l\). Each vector inside a norm on the right side is affine in \(\tau\), because every \(C_j,S_j\) has zero diagonal. Such a sum of norms cannot agree with that quadratic on an interval. Indeed discard identically zero summands and restrict to a nonempty subinterval avoiding their finitely many possible zeros. A vector with a real zero has norm equal to one fixed affine function there, which extends analytically to the entire line with a possible sign change. A nonvanishing affine vector has a positive real analytic norm on the whole line. The resulting real analytic sum has at most linear growth on the line. Equality on the subinterval would give global equality, a contradiction.

Thus \(D=0\) on the entire kernel bundle over \(O\). Derivatives of every local kernel section stay in the kernel, so its orthogonal projection is locally constant. To see this explicitly take a local orthonormal frame of kernel columns \(N\). Then \(\partial_l N=N B_l\) with \(B_l\) skew by differentiating \(N^\top N=I\), and \(\partial_l(NN^\top)=0\). Because \(U(M)\) is connected the kernel there is one fixed positive-dimensional subspace. Equivalently the \(\alpha_j\) have a nontrivial constant real linear relation.

The real span of the period vectors \((\int_\gamma\alpha_j/(2\pi))_j\) over closed loops is therefore a proper subspace of \(\mathbb R^s\). Since these vectors are integral, a nonzero integer vector \(m\) annihilates all of them, by taking a finite basis and solving over the rationals. The form \(\sum m_j\alpha_j\) is exact by path integration and is harmonic. Integrating its squared norm by parts gives zero, so \(U^m\) is constant on \(M\). This contradicts Laurent independence. Therefore \(d=s\). Openness and compactness give surjectivity, and the divergence argument of Section 6 gives Haar law and (LE4). \(\square\)
