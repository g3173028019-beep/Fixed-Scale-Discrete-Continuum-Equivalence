# AE. Sharpness of axial rigidity and exact completeness of the four-dimensional shear band

**Audit.** [LE, LE5 and LE6](localdual_extreme.md) pass for the scalar complex Hilbert space problem. The strict threshold on the supremal ball excess is optimal. The Fourier restriction concerns the observed linear span and the angular cometric, with the full-domain Laplacian transported by the unitary. Requiring in addition that the observed phases span an entire closed spectral cutoff is a further condition. Sections 4–5 give finitely many one-dimensional spectral tests for this condition for the complete LE5 class and an exact scalar threshold in the circular example.

## 1. The graph estimate and its equality case

The root is supported on a single scalar site. Choose that site's unit phase so its function is \(1\). All site functions are smooth since every iterate of \(L\) takes a finite site vector to another finite site vector, and ellipticity identifies the intersection of all power domains. Cyclicity makes the joint graph connected. The phases and their conjugates lie in the complex linear span of the observed coordinates and identity, so multiplication by each has graph propagation at most one.

In the Laurent ring on \(s\) variables let \(A_R\) denote the span of monomials of \(\ell^1\)-degree at most \(R\). Its dimension is
\[
 h_s(R)=\sum_{j=0}^s 2^j\binom{s}{j}\binom Rj.
\]
Indeed choose the \(j\) nonzero coordinates, their signs and the positive sizes by their distinct partial sums. Thus \(h_s(R)\sim 2^s R^s/s!\). For \(s=1\) the denominator in LE1 is \(h_0=1\).

For a finite site vector \(v\) supported in the root ball of radius \(l\), the two spaces \(A_R(U)\) and \(A_{R-l}(U)v\) lie in the radius-\(R\) root span. The kernel of the map \(P\mapsto P(U)v\) modulo the first space is contained in \(I\cap A_{R-l}\) for the ideal \(I\) of LE3. Thus the bound LE3 holds even if \(v\) vanishes on an open set. The ideal cannot vanish since the excess would then be at least \(h_s(R-l)\). For a reduced fraction with nonunit denominator \(Q\), each member of \(I\) is divisible by \(Q\), by cross-multiplying against the original equation for \(v\) and using injectivity of Laurent evaluation. A positive width of \(Q\) in one exponent leaves all Laurent polynomials in the other \(s-1\) variables independent modulo \(I\). Hence the excess is at least \(h_{s-1}(R-l)\) for every \(R\ge l\), contradicting LE1.

To pass from the nonzero locus to the whole manifold, the common product of all finitely many original denominators remains nonzero under evaluation by injectivity. The embedding tuple and gradient products used in LE4 are finite site vectors, the latter by double commutation. On the closure of the nonzero locus the gradient flows give polynomial differential equations for the phase tuple. At a finite first exit, the bounded phase tuple continues analytically for that polynomial equation. The test polynomial composed with it is nonzero initially. It can therefore have at most a finite-order zero at the exit. The actual smooth orbit agrees on the left and has the same jet there. Its composition cannot vanish immediately to the right, contradicting first exit. Flow continuity gives invariance on the closure. Differentiating the embedding identity on the open set and passing to its closure shows that the gradients there span every tangent space. Composing independent short flows proves the closure open, and connectedness proves global equality.

Each site vector is now a Laurent polynomial \(P(U)\). Starting a ball at that site gives the whole \(P A_R\) of dimension \(h_s(R)\), and also \(A_{R-l}\) from the root. The same width argument forces \(P\) to be a monomial. Orthogonality and root generation of each phase monomial give every monomial exactly once up to unit phase, and Haar measure follows by Fourier uniqueness. The full embedding factors through the phase tuple, hence the tuple is injective and immersive. Surjectivity follows from Haar support. Dimension equality follows from zero volume for a smooth lower-dimensional image, and a compact bijective local diffeomorphism is a diffeomorphism.

For real scalar sites, complexification would force a real site vector to be a unit scalar multiple of a nonconstant character on the full torus, an impossibility. Existence on a subset of \(a\mathbb Z^s\) in the complex setting means the subset may be chosen. If prescribed, equality of every ball count with the axial count would force the entire lattice, since every lattice point at axial distance at most \(R\) from the starting point must belong to the graph ball.


### The strict inequality cannot be weakened

**Proposition AE1.** For every \(s\ge1\) there is a fully local scalar example with \(V(R)=h_s(R)+h_{s-1}(R)\) for every integer \(R\ge1\) whose site vectors are not all characters.

Take the unit flat torus with its angular embedding, the scalar Fourier basis and diagonal Laplacian. Rotate two adjacent basis vectors at \(p,p+e_1\), both away from the root, by a real angle strictly between zero and \(\pi/2\). Every other site is unchanged. The two rotated vertices are adjacent since their original energies differ. Each now sees the union of their former exterior neighbors. The two exterior neighbor sets are disjoint in the axial graph, so no rotated exterior edge cancels. All other edges are unchanged. The union graph still has bounded jumps on the original lattice.

Collapse the rotated pair to a single vertex for computing distances outside that pair. A shortest path in the quotient visits the collapsed vertex at most once and can be lifted using either rotated vertex. A ball centered at a rotated vertex is exactly the union of the two old axial radius-\(R\) balls for \(R\ge1\). At any fixed transverse coordinate of transverse distance at most \(R\) from the center the two intervals differ by one site at their right ends. This gives the claimed count at those centers.

For an exterior center \(z\), the old distances to the two vertices differ by exactly one. Write \(p_-\) for the closer and \(p_+\) for the farther, and \(l=d_{\rm old}(z,p_-)\ge1\). Any new point outside the old \(R\)-ball must lie in the old ball of radius \(R-l\) about \(p_+\), since a shortened path must use the collapsed vertex. The old ball of this radius about \(p_-\) is already in the original \(R\)-ball. Thus the excess is at most \(h_{s-1}(R-l)\) if \(R\ge l\), and zero otherwise. This proves the supremal equality. \(\square\)

## 2. Axial frequency and degree restrictions

For a cometric term of frequency \(a\), the coefficient of the transition \(p\mapsto p+a\) in the Haar-coordinate Laplacian is
\[
                 (p+a)^\top\widehat A(a)p.
\]
This follows from \(-\partial_i(A_{ij}\partial_j)\). Its quadratic part is nonzero for every nonzero symmetric \(\widehat A(a)\), even with complex entries. The gradient identity already gives finite Fourier support. For an observed multiplier the corresponding coefficient is independent of \(p\). A center avoiding the zero sets of \(R\) successive nonzero polynomial conditions exists in \(\mathbb Z^s\). If \(|a|_1\ge2\), the axial radius-\(\lfloor R/8\rfloor\) ball after \(\lfloor3R/4\rfloor\) steps in this direction is disjoint from the original axial radius-\(R\) ball for all large \(R\), yet lies inside the joint radius-\(R\) ball. This adds order \(R^s\) sites and contradicts LE1. The freedom to choose the center uses the supremum in \(V(R)\).

The converse under the Fourier conditions uses the usual character basis, with the self-adjoint Laplacian on its transported domain. There is no need to identify an unbounded operator solely from an entrywise formal matrix. The jump threshold \(a\le J<\sqrt2\,a\) implies the exact axial restriction on subsets of the specified lattice. Arbitrary separated sets in Euclidean space need not have that ball bound.

### The sparse-degree result LE6

A regular center has the entire \(2s+1\) dimensional linear Laurent span times its site vector available in its radius-one span. Hence at degree at most \(2s\) equality holds, and every neighbor is regular. Reversing the representation across a second low-degree vertex forces the multipliers to be inverse Laurent units. The entire axial list occurs without repetition by regularity and orthogonality. Induction through a patch supplies the claimed individual monomials on its balls, without assuming that labels outside the patch are unique. Large regular patches exist because annihilators of all irregular vertices of a root ball can be multiplied into one nonzero Laurent polynomial. The resulting map is injective on \(A_R(U)1\) and kills the irregular part. A fixed-radius neighborhood of an excess-degree set of size \(o(R^s)\) still has size \(o(R^s)\) by bounded degree. This gives the required regular centers along the chosen subsequence.

Orthogonality on these arbitrarily large patches forces Haar as the weak limit of the associated probability measures, hence surjectivity. On the nonzero locus of one central site vector \(v\), the full embedding tuple is axial in \(U\) by propagation. The eigenphase product rule gives a smooth linear homogeneous equation for \(v\) along each coordinate gradient, using \(Lv\) and \(L(U_jv)\) as polynomial multiples of \(v\) throughout the manifold. The closure of its nonzero set is therefore invariant and open by the spanning gradients. The gradients then span globally, and the nonzero set itself is invariant and hence the entire connected manifold. This establishes the global angular coordinates.

The argument even gives smooth geometry from a **radius-two** low-degree patch about a regular center when the large patches have already supplied surjectivity. Every site in the patch represents a scalar multiple of \(U^p v\) for a label \(|p|_1\le2\), and all such labels occur. At a boundary site its radius-one vector span is \(A_1(U)U^p v\) by dimension and regularity. Although its exterior neighbors need not have monomial labels, this equality already suffices to put \(L(U^p v)\) in \(A_1(U)U^p v\). Thus (LE8) has axial left side for all \(|p|_1\le2\), giving the claimed stencil for \(A\) by second differences.

Once \(A\) is axial the equation \(A\nabla\log\omega=-\operatorname{div} A\) and \(\operatorname{div}\operatorname{div} A=0\) give constant volume by testing with \(\log\omega\). The first differences of LE8 then show \(B=A\nabla\log|v|^2\) is axial, using the imaginary part. The integral of \(|v|^2 B\cdot\nabla f\) equals that of \(|v|^2 Lf\) and is zero for axial \(f\). Dropping \(|v|^2\) on the left costs only moments through degree two, available in the patch. Thus \(\operatorname{div} B\) is axial and orthogonal to every axial test. It vanishes, and testing with \(\log|v|^2\) gives constant modulus. For the remaining periodic phase \(h\), the real part of the first differences similarly makes \(A(k+\nabla h)\) axial. Taking divergence gives \(Lh\) axial, hence \(h\) axial by self-adjointness, the eigenphase property and the simple kernel. At frequency \(2e_j\) the kinetic energy of that phase has only the coefficient \(-\lambda_j\widehat h(e_j)^2\). Terms of three nonconstant axial factors have odd coordinate-sum parity and the mixed constant-gradient terms involving \(A_{ij}\) vanish because the \(j\)-th column has no \(e_j\) frequency. Thus each \(\widehat h(e_j)=0\). This proves LE6. Moreover, after the large-patch argument has established the angular geometry globally, the site-vector conclusion holds already at every **radius-one** low-degree patch. All sites are now regular. Every neighbor of such a center is a multiple of one of the \(U_j^{\pm1}v\). Each has its entire radius-one span equal to its own multiple of \(A_1(U)\), so the axial equations for \(p=0,\pm e_j\) hold there. These suffice for nonvanishing by transport, and for both first-difference calculations above. Orthogonality within the star gives all nonzero moments of degree through two of \(|v|^2\) equal to zero, by differencing star labels. No second difference is needed once the globally axial \(A\) is known.

## 3. Dimension four

For eigenphases the real eigenfunction equation fixes \(A_{jj}=\lambda_j\) while its imaginary part gives divergence-free columns. The mode in each variable has its own row and column zero, by taking one Fourier coefficient of the divergence equation. In dimension three a varying variable can then change only one off-diagonal pair. The strictly negative quadratic coefficient of that entry in the determinant forces constancy. This argument allows unequal positive diagonals.

For \(d=4\), choose an active fourth variable \(t\). The coefficient of \(e^{3it}\) in the determinant uses all three varying entries in the complementary triangle, with coefficient \(2e z_{12}z_{13}z_{23}\) in the notation of LE5. A single nonzero entry alone has strictly negative quadratic coefficient given by the negative complementary principal minor. Exactly two entries vary, and after permutation they have a common first index. The Schur formula becomes
\[
       \det A=e\det D\left(a-b^2/e-
                \|D^{-1/2}(w-bc/e)\|^2\right).
\]
If the two sinusoids have coefficient matrix \(W\), the second harmonics force \(W^\top D^{-1}W=\kappa I\) with \(\kappa>0\). A rank-one nonzero \(W\) cannot satisfy this equation. The first harmonics then give \(w_0=bc/e\) and \(D=\kappa^{-1}WW^\top\).

The two diagonal entries of \(D\) are proportional functions. The first depends on \(\theta_1,\theta_3\) and the second on \(\theta_1,\theta_2\). Hence both depend only on \(\theta_1\). The same holds for \(c\), since its component squares do and the suppressed angle circles are connected. If \(b\not\equiv0\), fixing the other angles at a point with \(b\ne0\) in \(w_0=bc/e\) forces \(c\) constant. Then \(D,\kappa,H,b^2\) are constant. If \(b\equiv0\), the determinant is a fixed positive factor times \(a\eta^2-\eta\) with \(\eta=1/\kappa\). Continuity forces \(\eta\) constant, and the same conclusion follows. The positivity constraints in LE5 are exactly those of the two Schur complements.

The coordinate change in LE5 is contravariant for the cometric. Subtracting \((b,c)^\top t/e\) gives the tangential Schur complement, and \(s=t/\sqrt e\) gives unit normal coefficient. For the resulting covariant metric \(ds^2+h(s)\), define \(B=\frac12h^{-1}h'\). The tangential slice is flat and \(\operatorname{tr} B=0\) by constant determinant. Directly the mixed curvature trace is \(-\operatorname{tr}(B'+B^2)\), and the tangential scalar contraction is \(\operatorname{tr}(B^2)-(\operatorname{tr} B)^2\). Hence
\[
  {\rm Scal}=-\operatorname{tr}(B^2)
      =-\tfrac14\operatorname{tr}\big((G'h)^2\big)
      =-\frac{e r^2}{2(a-b^2/e-r^2)} .
\]
In the last equality only the first and third directions in the moving frame enter \(G'\), with common mixed entry \(r\sqrt e\). This checks the sign and the factor in LE6 of Section 5.


## 4. Exact closed-cutoff test for all elliptical shears

Use the angular cometric of LE5, with \(a,b,c,e,H,D,O,r\) as there and \(t=\theta_4\). Set
\[
 \alpha=a-b^2/e,\qquad
   \lambda_{\rm ang}=\max\{a,H_{11},H_{22},e\},\qquad
   \mathcal E=\operatorname{span}_{\mathbb C}
                  \{1,e^{\pm i\theta_j}:1\le j\le4\}.
\]
For real \(\beta\) and \(h\ge0\) define the ordinary one-dimensional variational quantity
\[
       \mu_e(\beta,h)
        =\min_{\substack{f\in H^1(\mathbb R/2\pi\mathbb Z)\\ \|f\|_2=1}}
           \int\big(e\,|(-i\partial_t+\beta)f|^2
                         +2h\cos t\,|f|^2\big)\,\frac{dt}{2\pi}.
\]
The minimum is attained by compactness of the periodic Sobolev embedding in \(L^2\), or directly by Fourier truncation and bounded kinetic energy of a minimizing sequence. It is periodic in \(\beta\) modulo integers. Write \((j,m)\in\mathbb Z\times\mathbb Z^2\) for the frequency in the first three angles, with \(m=(m_1,m_2)\). At that frequency put
\[
 \beta_{j,m}=\frac{bj+c^\top m}{e},\qquad
 H_{j,m}=\alpha j^2+m^\top Dm,\qquad
 h_{j,m}=|rj|\sqrt{m^\top Dm},\qquad
 C_{j,m}=H_{j,m}-2h_{j,m}.
\]

**Theorem AE2.** For \(\Lambda\ge\lambda_{\rm ang}\), the identity
\[
                   \mathbf1_{[0,\Lambda]}(L)L^2=\mathcal E
\]
holds exactly when all of the following tests pass.

1. \(4e>\Lambda\).
2. For each horizontal coordinate unit frequency \(\pm e_i\) in \(\mathbb Z^3\) and its indicated labels \((j,m)\),
\[
                    H_{j,m}+e\min_{k\in\mathbb Z\setminus\{0\}}
                                    (k+\beta_{j,m})^2>\Lambda .
\]
3. For every remaining nonzero horizontal frequency with \(C_{j,m}\le\Lambda\),
\[
                    H_{j,m}+\mu_e(\beta_{j,m},h_{j,m})>\Lambda .
\]
This is a finite set of one-dimensional spectral tests. The inequalities are strict at the **upper** Laplace energy threshold, since the desired band includes equality.

**Proof.** Fourier expansion in the first three angles separates the operator into periodic problems in \(t\). The fourth row and column are constant and the volume is Haar. The block at \((j,m)\) is
\[
       e(-i\partial_t+\beta_{j,m})^2+H_{j,m}
           +2rj\,m^\top D^{1/2}O(\cos t,\sin t)^\top .
\]
This follows by completing the square using the constant fourth-column entries. A translation of \(t\) puts the last term in the form \(2h_{j,m}\cos t\) while retaining the same periodic boundary condition. One must keep the shift \(\beta_{j,m}\) unless it is integral. A local coordinate change eliminating the shift need not preserve periodic boundary conditions.

In the zero block the allowed frequencies are \(k=0,\pm1\). In the six horizontal unit blocks the potential amplitude is zero and the only allowed frequency is \(k=0\). Every other block must be entirely above threshold. Its bottom eigenvalue is at least \(C_{j,m}\), and
\[
           C_{j,m}\ge
          (1-|r|/\sqrt\alpha)(\alpha j^2+m^\top Dm)>0
                          \quad((j,m)\ne0).
\]
Thus only finitely many blocks require testing. This proves the criterion. \(\square\)

## 5. Sharp threshold for the circular shear

Take \(e=a=1\), \(H=D=I_2\), \(b=c=0\) and \(0\le |r|<1\), with any \(O\). The diagonal case \(r=0\) is included. This specializes the angular example in [UD3](../dcet2/duality_curvature.md). The first positive angular energy is one. For \(h\ge0\) define
\[
                        \nu(h)=\mu_1(0,h).
\]

**Theorem AE3.** There is a unique \(r_*\in(0,1)\) with \(\nu(r_*)=-1\). The first nine functions are the complete closed band at energy one exactly for \(|r|<r_*\). More precisely,
\[
                    0.9526580 < r_* < 0.9526581 .                 \tag{AE3}
\]
At equality the complementary spectrum meets the boundary in exactly eight additional complex dimensions, also eight in real dimension for the real eigenspace. These modes come from \(|j|=1,\ |m|=1\) and one periodic ground state per block. For \(|r|>r_*\) some complementary modes lie strictly below one.

**Proof.** In the nonzero horizontal blocks with either \(j=0\) or \(m=0\) the condition is immediate from the unperturbed integer energies. In the remaining blocks let \(p=|j|\ge1,\ q=|m|\ge1\). The bottom is
\[
            p^2+q^2+\nu(|r|pq)
               \ \ge\ (p-q)^2+g(pq),\qquad
                   g(t)=2t+\nu(t).
\]
The inequality uses that \(\nu(h)\) is decreasing. Indeed it is Lipschitz by the bounded potential, even by translation, and strictly negative for \(h>0\) by the trial function \(1-\epsilon\cos t\) with small \(\epsilon>0\). Its minimizer at positive \(h\) has strictly negative potential expectation, hence gives strict decrease to larger \(h\). The function \(g\) is strictly increasing for \(t\ge0\) by the variational definition with potential \(2t(1+\cos u)\). Each nonzero minimizer has positive expectation of \(1+\cos u\), which vanishes only at isolated points. This proves the asserted monotonicity without differentiating the ground state.

We need the strict inequality \(g(\sqrt2)>1\). In the full integer Fourier matrix for
\[
        -\partial_u^2+2\sqrt2\cos u+2\sqrt2-1,
\]
write \(c=2\sqrt2-1\). The diagonal is \(l^2+c\) and nearest off-diagonal entries are \(\sqrt2\). Both half-line tails \(|l|\ge3\) are bounded below by \(9+c-2\sqrt2=8\), using the norm bound for the adjacency of a path. Eliminating them by Schur complements leaves each \(l=\pm2\) diagonal at least \(4+c-2/8>5\). Thus the two \(l=\pm1\) diagonals after eliminating those nodes are at least \(1+c-2/5>12/5\). The central diagonal then exceeds
\[
                     \frac95-\frac4{12/5}=\frac{2}{15}>0.
\]
These strictly positive Schur tests prove the inequality, since the operator has compact resolvent and the tails have bounded inverses. Equivalently complete the square successively against each positive tail and test the ground vector.

If \(p q>1\) then \(p q\ge\sqrt2\) by the integral frequency lattice. Hence all these sectors have bottom strictly above one. Only the eight choices \(p=q=1\) remain, each with threshold test \(1+\nu(|r|)>0\).

Here is an exact rational certificate for the bracket. The periodic Fourier matrix for \(-\partial_u^2+2h\cos u+1\) has diagonal \(l^2+1\) and off-diagonal \(h\). Eliminate the positive tail \(l\ge5\) and its mirror, with \(0\le h\le1\). If \(d_5\) is the effective diagonal at the first node of one such tail, then \(24\le d_5\le26\). Indeed the tail form is at least \(26-2=24\) times the squared norm, and the trial vector supported at that first node gives the upper bound after fixing its coefficient to one. For \(j=4,3,2,1\) set
\[
                d_j=j^2+1-h^2/d_{j+1}.
\]
These numbers stay positive, for example \(d_4\ge16,\ d_3\ge9,\ d_2\ge4,\ d_1\ge7/4\). The center has effective diagonal \(1-2h^2/d_1\). Its sign is the sign of the lowest eigenvalue, as follows directly by completing squares, with a one-dimensional kernel at equality.

The recursion is increasing in the input \(d_5\). At the lower endpoint of (AE3) use \(d_5=24\) to obtain \(d_1-2h^2>8/10^8\). At the upper endpoint use \(d_5=26\) to obtain \(d_1-2h^2<-3/10^7\). These two rational comparisons can be reproduced without spectral truncation by the following integer operations.

~~~python
for u, gap in [(9526580, 24), (9526581, 26)]:
    x, y = u*u, 10**14
    A, B = gap, 1
    for j in (4, 3, 2, 1):
        A, B = (j*j+1)*y*A-x*B, y*A
        assert A > 0 and B > 0
    N, D = A*y-2*x*B, y*B
    assert 10**8*N > 8*D if gap == 24 else 10**7*N < -3*D
~~~

Continuity and strict monotonicity of \(\nu\) give the unique threshold. The kernel dimensions follow by summing the eight one-dimensional ground-state kernels at equality and using conjugation to recover the real dimension. This proves AE3. \(\square\)

**Relation to the other comparison.** Throughout \(0<|r|<r_*\) the same complete angular cutoff is a complex scalar fully local dual with axial jumps on \(a\mathbb Z^4\). The all-order stochastic protocol with a fixed infinite family of times in a compact positive interval and uniform jumps has no finite-dimensional placement on these nonconstant metrics, by [DR](../dcet2/duality_record.md). Thus a whole interval of curved metrics separates the two meanings of locality while the smooth spectral cutoff, the angular functions, their simultaneous moments and restricted generator all remain unchanged.


## 6. A signed support count for the root ball

The following calculation sharpens the leading-volume test in [LE, Section 7](localdual_extreme.md). It uses only the scalar root. Write \(A=\mathbb C[Z_1^{\pm1},\ldots,Z_s^{\pm1}]\) and denote by \(h_P(\epsilon)\) the maximum of \(\epsilon\cdot p\) on the support of a nonzero Laurent polynomial \(P\), for \(\epsilon\in\{-1,1\}^s\). For the zero polynomial take \(-\infty\). Write \(\mathbb E_\epsilon\) for the uniform average over signs.

**Lemma AE4.** For a reduced fraction \(P/Q\) in the Laurent field and a positive integer \(c\), set
\[
     E_R=\operatorname{span}\{Z^p(P/Q)^l:
                   l\ge0,\ |p|_1+c l\le R\}.
\]
Then
\[
  \lim_{R\to\infty}\frac{\dim E_R}{h_s(R)}
   =\frac1c\mathbb E_\epsilon
                       \max\{c+h_Q(\epsilon),h_P(\epsilon)\}.       \tag{AE4}
\]
A nonunit denominator gives a lower bound \(1+1/(2c)\). If a smooth multiplier \(f\) with graph propagation at most \(c\) satisfies \(D(U)f=P_0(U)\) for a nonzero Laurent \(D\), the right side of (AE4) with the reduced fraction \(P_0/D\) is a lower bound for the liminf of \(|B_X(o,R)|/h_s(R)\).

**Proof.** The kernel of evaluation \(T\mapsto P/Q\) on \(A[T]\) is the principal ideal of \(QT-P\) by coprimality and Gauss's lemma. Use the weight filtration \(|p|_1+c l\le R\) on the monomials \(Z^pT^l\). It is the intersection of the linear filtrations \(\epsilon\cdot p+c l\le R\). For each linear filtration the maximal weight of a product is the sum of maximal weights, since the product of the two highest weight parts is nonzero. Put \(m_\epsilon=\max(c+h_Q(\epsilon),h_P(\epsilon))\). The dimension of the kernel on the filtered space is exactly the number of monomials with \(l\ge0\) and
\[
                 \epsilon\cdot p+c l \le R-m_\epsilon
                           \quad\text{for every }\epsilon .
\]
Indeed these monomials give a basis of the allowable factors after removing \(QT-P\). Negative \(m_\epsilon\) are allowed.

For each \(l\), let \(N=R-cl\). At large \(N\) the signed difference in lattice counts in the \(p\)-variables from the original ball is
\[
             \frac{N^{s-1}}{(s-1)!}\sum_\epsilon m_\epsilon
                       +O((1+N)^{s-2}) \qquad(s\ge2).
\]
To verify this, put \(C=1+\max |m_\epsilon|\). All changed points have \(\big||p|_1-N\big|\le C\). Those in this shell with any coordinate of size \(\le C\) number \(O((1+N)^{s-2})\) by fixing the coordinate and counting the finitely many possible remaining shell sizes. Away from them only the sign of the actual orthant can change membership. For that orthant exactly \(m_\epsilon\) layers are lost, counted with negative sign for layers gained. Each layer has \(N^{s-1}/(s-1)!+O((1+N)^{s-2})\) points by the composition count. For \(s=1\) the difference is exactly the sum of the two signed endpoint shifts at large \(N\). The bounded and possibly negative residual \(N\)'s contribute \(O(1)\) after summing in \(l\). Summation and division by \(h_s(R)\sim 2^s R^s/s!\) give (AE4).

If the denominator has distinct exponents \(p,q\), its support average is at least \(\frac12\mathbb E|\epsilon\cdot(p-q)|\ge1/2\), by conditioning on all but one coordinate where the exponents differ. Finally any linear dependence among the actual site vectors \(U^p f^l\) gives a formal Laurent-field identity after clearing a sufficiently high power of \(D\), by injectivity. The dimension of their span in the root ball is therefore at least the formal one. \(\square\)

**Theorem AE5.** Assume the Laurent independence and scalar operator conditions of LE. If
\[
               \liminf_R |B_X(o,R)|/h_s(R)<7/6 ,
\]
then \(d\le s\), \(U\) is an embedding into the torus, and the original observed functions and **all angular gradient matrix entries** have only frequencies of \(\ell^1\)-degree at most one. With eigenphases one also has \(d=s\) by Section 7 below, hence the complete smooth classification of LE5, including constant determinant.

**Proof.** Each real observed coordinate has multiplier cost one. Every entry of \(\Gamma(F,F)\), \(F=(\operatorname{Re}U_i,\operatorname{Im}U_i)_i\), has multiplier cost at most three by the double commutator. For any cost \(c\le3\), the absence of any relation \(D(U)f=P_0(U)\), \(D\ne0\), would give a direct sum of dimensions \(h_s(R)+h_s(R-c)\), impossible. By AE4 every reduced denominator is a unit. The dense-set continuation of LE4 applies to this common finite list of multipliers without requiring similar relations for every individual site. It uses only the polynomial equations for the embedding and \(\Gamma(F,F)\) and the gradient flows. Thus all these functions are globally Laurent in \(U\), and \(U\) is an injective immersion.

Write the angular gradient matrix \(A\), defined initially on \(M\) by the gradient product formula for angular one-forms. Its entries are Laurent in \(U\). The embedding tuple factors through the phases by the global identities, so \(U\) is an injective immersion and \(d\le s\).

For every real Laurent multiplier of cost one with an exponent \(u\) of \(\ell^1\)-size at least two, its conjugate exponent \(-u\) occurs as well. Hence (AE4) gives a lower ratio of at least
\[
                1+\mathbb E_\epsilon(|\epsilon\cdot u|-1)_+
                        \ \ge\ 1+\tfrac12 .
\]
For the last inequality use convexity of \((|t|-1)_+\). Splitting an integer weight into independent signs of unit weight can only decrease its expectation, since each split sum has mean zero and lies between the original two endpoints. Discard all but two independent unit weights by conditional Jensen. Their sum gives expectation \(1/2\). Thus each observed coordinate is axial.

For the cometric use
\[
         \Gamma(U_i^\sigma,U_j^\tau)
                 =-\sigma\tau\,U_i^\sigma U_j^\tau A_{ij},
                       \qquad \sigma,\tau\in\{-1,1\}.
\]
These cost-three multipliers have a complex linear combination whose support is the union of their individual supports, by avoidance of finitely many proper linear subspaces of coefficients. If some \(A_{ij}\) had an exponent \(u\) of size at least two, then for each sign \(\epsilon\) the union support has maximum at least \(2+|\epsilon\cdot u|\), since both \(u\) and \(-u\) occur and the signs of both shifts are free. This works also for \(i=j\). By (AE4) the root ratio would be at least \(1+\frac13\mathbb E_\epsilon(|\epsilon\cdot u|-1)_+\ge7/6\), impossible. This proves the axial cometric restriction, initially on the phase image.


At \(d=s\) the phase image is open and closed, hence the whole torus. With eigenphases the calculation with \(\operatorname{div} A\) in Section 2 forces Haar probability. The remaining eigenphase claim follows from the kernel argument below. \(\square\)

## 7. Why the axial eigenphase matrix cannot hide a dimension

This is an independent check of the moving-kernel argument of [LE](localdual_extreme.md). It completes AE5. The hypothesis that the phases are Laplace eigenfunctions will be used both for constant diagonal and for closed harmonic angular forms.

Let \(A(\theta)\) be the real symmetric axial gradient matrix of Section 6. By the real part of the eigenphase equation, its diagonal is constant positive \(\lambda_j\) on the image of \(U\), hence on the torus by Laurent independence. Its rank is \(d\) on that image and its range is exactly the tangent space there in ambient angular coordinates. Write
\[
                 A=A_0+\sum_{l=1}^s (C_l\cos\theta_l+S_l\sin\theta_l).
\]
If \(s>d\), all \((d+1)\)-minors vanish identically on the torus by Laurent independence. Thus on a neighborhood of the image the matrix has constant rank \(d\) and is positive semidefinite, by persistence of its \(d\) positive eigenvalues.

Let \(n\in\ker A(\theta)\), put \(A_l=\partial_l A\), \(D_l=A_l n\) and \(D=[D_1,\ldots,D_s]\). The vector fields \(A e_i\) are tangent along the phase image. Their pairwise brackets there are tangent as well, and hence \(n^\top[A e_i,A e_j]=0\). This says
\[
                              DA=(DA)^\top .                       \tag{AE5}
\]
It holds in a full neighborhood for every kernel vector. Indeed the condition that the matrix with columns \(A\) and the bracket have rank at most \(d\) is polynomial in the trigonometric coefficients and their derivatives, hence true everywhere by Laurent independence. This extension off the phase image avoids imposing an unwarranted tangency condition on paths in the kernel bundle.

Write \(A^+\) for the inverse on its range extended by zero on its kernel. This depends smoothly on the base by constant rank. Extend \(n\) to a smooth local kernel section. Then \(D_l=-A\,\partial_l n\) belongs to the range, and \(n^\top A_l n=0\). Differentiate this last identity in \(\theta_j\). Since \(\partial_j A_l=0\) for \(j\ne l\), and \(\partial_j n=-A^+ D_j\) modulo the kernel,
\[
      D_j^\top A^+ D_l=0\ (j\ne l),\qquad
      n^\top(C_l\cos\theta_l+S_l\sin\theta_l)n=-2D_l^\top A^+D_l .
\]
Together with \(n^\top A_l n=0\), this yields
\[
        n^\top A_0 n=\sum_l
        \sqrt{(n^\top C_l n)^2+(n^\top S_l n)^2}.                 \tag{AE6}
\]
Moreover the nonzero \(D_l\)'s are independent by positive definiteness on the range.

Suppose some \(D_j\ne0\), and take a point of maximal rank of \(D\) on the kernel bundle over the chosen neighborhood, relabeling \(j\) among its nonzero columns. Work on a bundle patch with the same independent active columns. Equation (AE5) implies \(A e_j\in\operatorname{im}D\): for every \(w\) orthogonal to that image, \(DAw=0\), hence \((Aw)_j=0\) by independence. Thus on this patch one can choose the smooth variation
\[
                       \dot\theta=-D^+Ae_j,\qquad \dot n=e_j .
\]
Here \(D^+\) is the Moore–Penrose inverse, smooth on a fixed-rank patch. This is tangent to the kernel bundle because \(D\dot\theta+A\dot n=0\). The latter equation characterizes the tangent space by inclusion and dimension, since \(D\) has range in \(\operatorname{im} A\) and the linearized constraint has rank exactly \(d\).

One short integral curve now gives (AE6) for \(n(\tau)=n(0)+\tau e_j\) on an open interval about zero. The left side has strictly positive quadratic coefficient \((A_0)_{jj}=\lambda_j\). On the right all diagonal entries of \(C_l,S_l\) vanish, so each square root is the Euclidean norm of an affine vector of the real variable \(\tau\). On an open subinterval avoiding isolated zeros each such norm has a real analytic continuation to the entire line of growth \(O(1+|\tau|)\). Indeed a nonvanishing affine vector has a strictly positive norm everywhere if it has no real zero. If the vector vanishes at a real point its norm is a constant multiple of the absolute value of an affine function, which continues from the chosen subinterval by a signed affine function. Identically zero terms are harmless. Analytic continuation contradicts the positive quadratic coefficient on the left. Therefore \(D=0\) throughout the kernel bundle.

It follows that the kernel is constant along the phase image. For instance the derivative of any local null frame has values entirely in its kernel subspace by \(A\partial_l n=-D_l=0\). An orthonormal frame then gives a projector of zero derivative. A fixed nonzero vector in this kernel would annihilate the vector of closed angular one-forms \(\eta=(d\theta_j)\) pulled back to \(M\). Each \(\eta_j\) is harmonic by the imaginary part of the eigenphase equation. Their periods lie in \(2\pi\mathbb Z\). The real relation on the periods therefore gives a nonzero integer relation on those periods by elementary linear algebra applied to a finite spanning set of period vectors. The corresponding integral combination of the harmonic forms is exact, hence zero by integration by parts. The associated monomial \(U^k\) is constant, in contradiction to Laurent independence. Thus \(d=s\). This proves the dimension claim with no rank hypothesis beyond Laurent independence and the given smooth embedding.
