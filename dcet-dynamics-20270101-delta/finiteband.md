# Finite observation certificates for a single finite-band sensor

The main conclusions concern three levels of recovery. F1–F4 give a finite, reference-dependent certificate of the entire heat law and its minimal geometry. F5–F7 bound the universal order for recognizing dimension four between ten and thirty for the original gradient-separating class and obtain exactly ten in a Fourier class. F8 converts the first result to local dimensions of periodic forecasts, with a separate criterion for using finitely many periods.

Fix a closed connected smooth Riemannian manifold with normalized volume. Put \(L=-\Delta\) and \(K=e^{-L}\), absorbing any fixed positive sampling time in the metric. A smooth \([0,1]\)-valued sensor \(p\) is read by conditionally independent stationary bits. Data of order \(j\) and gap bound \(b\) are the all-plus probabilities at at most \(j\) positions whose successive positive gaps are at most \(b\). Unread positions are marginalized. Metrics, dimensions and sensors can vary between the two sources.

**Theorem F.** Suppose the reference has a unital real algebra \(R\subset C^\infty(X)\) containing \(p\), preserved by \(L\), all of whose elements are finite sums of Laplace eigenfunctions. Suppose \(R\) lies in a finitely generated real function field, in the sense that its fraction field is finitely generated. Assume the algebra generated from \(1,p\) by linear combinations, products and
\(\Gamma(u,v)=\langle\nabla u,\nabla v\rangle\)
separates points. **Finitely many individual positive-gap probabilities certify the full law against every smooth closed connected heat source.** More precisely one can choose finite integers \(j,b\) depending only on the reference so that equality of these data is equivalent to existence of a unique smooth surjection \(\pi:Y\to X\) satisfying
\[
 q=p\circ\pi,\qquad \pi_*\mu_Y=\mu_X,\qquad
 L_Y(u\circ\pi)=(L_Xu)\circ\pi\quad(u\in C^\infty(X)).
\]
This is a Riemannian submersion. With two separating sensors it is an isometry. The minimum continuum dimension is determined, including when it is four. Higher-dimensional invisible factors are still possible.

In particular the theorem applies on every flat torus, with **any** separating trigonometric polynomial. The cutoff, all frequencies, even the topology on the other side can be unknown. The same holds on round spheres for separating restrictions of polynomials. In both cases the ordinary trigonometric or polynomial algebra has the required properties. The finite-band existence theorem [I2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md) supplies such sensors. These examples never have a full half-word span of bounded depth. A finite presentation of differential identities takes the place of that hypothesis. The [J5 obstruction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md) rules out bounds uniform over all such torus sensors.

## F1. What a finite rectangle of probabilities transfers

Let \(V_s\) be the real span of the unit and of vectors made with at most \(s\) copies of \(M_p\), with arbitrary powers of \(K\) between them and on the left, including power zero. Since the spectral projections of each element of \(R\) are polynomials in \(L\) on that element, induction gives \(V_s\subset R\), finite dimensional. Write \(m_s\) for the number of **positive** Laplace energies occurring in \(V_s\).

**Lemma.** For \(s\ge1\), equality of data through order \(2s\) and gap \(2m_s+1\) transfers all vector identities made of sums, scalar multiples, \(L\) and \(M_p\) on \(1\) with at most \(s\) multiplications by \(p\) on each term. It also transfers the complete spectral support of each such vector.

To see this, write \(m=m_s\), and let \(P(z)\) be the monic polynomial whose roots are the \(m\) nonconstant step values on \(V_s\). Consider the finite list of words
\[
 w=K^{a_1} M_p\cdots K^{a_k}M_p1,\quad 0\le k\le s,\quad 1\le a_i\le m+1 .
\]
For each such tail \(w\) of length \(<s\), put \(v=M_pw\), \(v_0=v-\langle 1,v\rangle 1\). Both its mean and the test
\[
                     \langle v_0,K P(K)^2 v_0\rangle=0
\]
are available in the rectangle. Indeed the central gap ranges from \(1\) to \(2m+1\), the other gaps are tail exponents, and centering uses the known mean. The test holds on the reference, hence on the competitor. Strict positivity of each heat eigenvalue forces \(P(K')v'_0=0\). Thus each such \(v,v'\) is spectrally supported in the same allowed finite set, including the constant. This also works for \(m=0\).

On that set every nonnegative power of the step, and the generator, is a linear combination of powers \(1,\ldots,m+1\) **of positive degree**, by interpolation away from zero. By induction the listed words span both spaces \(V_s,V'_s\), with identical reductions of longer gaps, zero gaps and generator insertions. Their Gram entries agree. For the two outermost exponents whose sum would be \(2m+2\), first reduce the combined power on the corresponding \(v\) by this same interpolation. Reversibility realizes every remaining entry as one of the stated probabilities. Thus there is an isometry between these finite spans carrying corresponding words to one another, commuting with the steps and their logarithms and intertwining multiplications from depth \(s-1\) into depth \(s\). This proves the lemma.

Give the sensor weight one, constants weight zero, products and \(\Gamma\) the sum of input weights, sums the maximum. A coordinate of weight \(a\) supplies a multiplication operator of cost at most \(a\) since
\[
                   M_{\Gamma(f,h)}=\tfrac12[M_f,[L,M_h]]
\]
on smooth functions. Thus every polynomial identity in the generated coordinates, and every linear combination of generator values times such polynomials, is a transferable **vector** identity if its cost is at most \(s\). No multiplication operator by \(Lf\) is assumed available.

## F2. A finite differential presentation

A nonzero finite spectral sum cannot vanish on an open set. On such a set all its successive Laplacians would vanish, hence each spectral projection would vanish by finite interpolation, contrary to unique continuation for eigenfunctions. In particular \(R\) is a domain. This argument will also apply on the competing manifold, without analyticity.

Let \(A\) denote the algebra generated by the sensor and \(\Gamma\) as in the theorem. It lies in \(R\) by the product rule. Its fraction field \(F\) is finitely generated over \(\mathbb R\). Indeed, choose a transcendence basis for \(F\), extend it to one for \(\operatorname{Frac}R\), and write \(B\) for the first basis and \(C\) for the added elements. The degree over \(\mathbb R(B,C)\) is finite. Adjoining the independent variables \(C\) preserves the degree of every finite subextension of \(F/\mathbb R(B)\), bounding all these degrees and hence the full degree.

The generated coordinates have full differential rank somewhere. Otherwise a tuple of maximal rank has constant rank less than \(d=\dim X\) in a small neighborhood and every generated coordinate is constant along its local fiber plaques, contradicting separation. Choose a finite tuple \(H=(H_1,\ldots,H_l)\) from \(A\), including \(p\), containing such a chart \(h=(H_1,\ldots,H_d)\), and generating \(F\) as a field. Include the numerators and denominators of a finite field generating set to achieve the last requirement. Dimension zero is immediate, so take \(d>0\).

All \(\Gamma(H_i,H_j)\) belong to \(F\), and \(\Gamma\) extends there by the quotient rule. In the chart let \(G^{ab}=\Gamma(h_a,h_b)\), \(D=\det G\). On \(D\ne0\) the coordinate derivatives are
\[
 \partial_a u=\sum_b(G^{-1})_{ab}\Gamma(h_b,u).
\]
Consequently the volume Laplacian also takes values in \(F\), since
\[
 Lu=-\sum_{a,b}\partial_a(G^{ab}\partial_bu)
     +\tfrac12\sum_{a,b} D^{-1}(\partial_aD)G^{ab}\partial_bu .
\]
All identities with cleared denominators extend by continuity from dense open sets. This use of normalized Riemannian volume matters. For general weighted Laplacians one can instead assume explicitly that \(LH_i\in F\).

Choose polynomial representatives with one common nonzero denominator \(B(H)\) for the finite table
\[
 B(H)\Gamma(H_i,H_j)=C_{ij}(H),\qquad B(H)LH_i=E_i(H).
 \tag{F}
\]
Take a finite set of generators of the ideal \(I=\{P\in\mathbb R[z_1,\ldots,z_l]:P(H)=0\}\), by the Hilbert basis theorem. After fixing expressions for each \(H_i\), choose \(s\ge1\) at least the maximum cost of the following finite list.

* the table (F), with its two sides interpreted as vectors,
* those ideal generators evaluated at \(H\),
* the denominator \(B(H)\).

This gives the promised choice \(j=2s,\ b=2m_s+1\). It is a sufficient bound, with no minimality claim. It is not necessary to know any candidate dimension to use the certificate.

## F3. Propagation to all orders

The lemma transfers this list to \(Y\), with \(H'\) built from \(q\) by the same formulas. In particular \(B(H')\) is a nonzero finite spectral sum, so \(B(H')\ne0\) on a dense open set. On this set all expressions with powers of \(B\) in the denominator are legitimate. No claim that the sensor coordinates immerse at critical points is needed.

For a rational expression \(r(z)\) in the polynomial ring localized at \(B\), formula (F) and the ordinary chain rule give
\[
 L(r(H))=\left[\sum_i \frac{E_i}{B}\partial_i r
              -\sum_{i,j}\frac{C_{ij}}B\partial_i\partial_jr\right](H).
\]
Exactly the same formula holds on the competitor, even if its dimension is larger. Multiplication by the sensor is multiplication by the corresponding coordinate. Starting at the unit, every vector expression in \(L,M_p\) of **arbitrary** finite cost therefore has one common rational expression on the two dense open sets. If a vector vanishes on the reference, its numerator lies in \(I\). The transferred generators force vanishing on the other open set and smoothness gives vanishing everywhere. This propagation uses only the inclusion of vanishing ideals, without a choice of algebraic branch or an assumed point map.

Finally every reference vector reached by \(L,M_p\) has finite spectral support. Its annihilating polynomial in \(L\) transfers by the preceding paragraph. Hence each heat power on this vector, on either side, can be replaced by one and the same polynomial in \(L\). Inducting from right to left converts every heat word to such a vector. Its projection to energy zero is also polynomial on its finite support with zero energy adjoined. The identity equating that projection to the reference mean times \(1\) transfers, and connectedness identifies the other mean. All positive-gap probabilities agree. The converse and the precise geometric conclusion now follow from [I1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md).

The proof also gives a finite certificate of equality of full laws without separation if a finite list of generated coordinates including the sensor already satisfies a table (F) with nonzero denominator. In this variant there need be no geometric quotient conclusion.

## F4. All compact homogeneous references and their covered quotients

The hypotheses on \(R\) hold for the full finite spectral algebra of any compact connected homogeneous Riemannian manifold. No formula for Laplace eigenvalues or product cutoff is needed.

Let \(G\) be a compact transitive group of isometries. Every finite spectral sum belongs to a finite-dimensional \(G\)-invariant space. Conversely for any finite-dimensional \(G\)-module \(E\), the space of equivariant maps from \(E\) to smooth functions has dimension at most \(\dim E\). Evaluation at one base point injects it into \(E^*\) by transitivity. A finite-dimensional invariant space of functions therefore hits only finitely many energies, since the nonzero Laplace projections out of it are linearly independent equivariant maps. Taking the product of two finite-dimensional invariant spaces proves closure under products.

A finite spectral embedding exists by approximating the coordinates of a smooth embedding in \(C^1\) by finite Laplace sums. Enlarge its coordinates to a basis of a finite invariant band. Their polynomial algebra is dense by Stone–Weierstrass. To see that it contains every finite Laplace eigenspace \(E\), approximate the inclusion of \(E\) into functions on a basis by linear maps of finite polynomial degree. Average each map equivariantly over \(G\). This keeps its images in the same finite-dimensional polynomial space and gives uniform convergence on the basis to the inclusion. The vector space of all equivariant maps with polynomial image lies in the finite-dimensional space just considered and is therefore closed. The inclusion itself has polynomial image. This proves finite generation, without an appeal to algebraic equations for the manifold.

More generally a compact homogeneous reference may cover a closed manifold by a Riemannian covering. Finite spectral sums downstairs pull back to finite spectral sums upstairs, and a downstairs product whose pullback has finite spectrum is itself killed by the same polynomial in \(L\). The fraction field downstairs is a subfield of the one upstairs, hence finitely generated by the argument in F2. Thus Theorem F also holds on these covered quotients.

## F5. A dimension test uniform over cutoffs and metrics

The absence of a uniform finite order for recovering the *sensor* does not extend to recovering the *dimension* under the original separation hypothesis. Write \(h_0=p\) and \(h_{i+1}=\Gamma(p,h_i)\). Assume this sequence separates points. For \(n\ge1\) form
\[
    T_n=\int_X\det[\Gamma(h_i,h_j)]_{0\le i,j<n}\,d\mu_X .
\]

**Dimension theorem.** \(T_n>0\) if and only if \(\dim X\ge n\). The scalar is determined by positive-gap data through order \(n(n+1)\). There is no spectral finiteness requirement here, and the time is fixed. Thus order **30** separates dimension four from all other dimensions within this class, using \(T_4,T_5\). This is a bound on the number of observations, allowing all positive integer gaps. For the reference class of Theorem F one can truncate the gap as well.

Indeed, the maximal rank of the first \(n\) functions increases by one until full dimension. If their current maximal rank \(r<d\) fails to increase, take a small open coordinate box of constant rank \(r\) where a subtuple is a chart onto \(r\) variables. All current entries and the next are functions of these variables there. The derivation \(\Gamma(p,\cdot)\) carries such functions to functions of the same variables by the chain rule. This holds because its values on that subtuple are among the listed entries and the next. Induction forces equality on local fiber plaques, contradicting separation. The empty initial list poses only the case of a constant sensor. The integrand is a nonnegative Gram determinant, strictly positive on a nonempty open set exactly at full row rank.

Each determinant term has weight \(2\sum_{i=0}^{n-1}(i+1)=n(n+1)\). Expand the multipliers by the double commutator in F1. Each required scalar is a matrix element between units of a word in \(L,M_p\) of no greater cost. It is determined by the allowed probabilities. To see this without bounded spectral support, successively replace each positive-gap slot by a generator power, including power zero. With the other slots fixed the two outside vectors are smooth. The positive integer moments of the corresponding cross spectral measure of \(K\) determine it on \((0,1]\) by polynomial density after multiplication by the step variable. It has no atom at zero. Integration against \((-\log z)^a\) is legitimate by the smooth vector domains and supplies the desired replacement. This argument works successively on both sources. With finite spectral closure one can instead use the rectangle in F1 at depth \(n(n+1)/2\), splitting the expanded scalar words between the two halves.

For separation by the full \(\Gamma\)-algebra alone there is a related bound \(2(2^n-1)\). Start with the sensor and a patch of rank one. Given a chart subtuple of rank \(r<d\) there, some \(\Gamma\) of two entries must increase the rank on a smaller patch. Otherwise all these pairings locally factor through the chart, so by the chain rule the entire generated algebra does, violating separation. At step \(j\) the new weight is at most \(2^{j-1}\). Test all finitely many such formal lists of length \(n\) by their integrated Gram determinants. A positive test exists exactly when \(d\ge n\).

These dimension statements are internal to their stated classes. Against arbitrary smooth competitors the tests give only lower bounds on dimension, as a product with an invisible factor shows.

## F6. Dimension four can be invisible through nine observations

**Theorem.** For each integer \(l\ge3\) there exist two flat tori of dimensions \(l-1\) and \(l\), with finite trigonometric sensors separating by the sequence \(h_j\) itself, for which **every** positive-gap moment of order \(<2l\) agrees. Some moment of order \(2l\) differs. In particular any order universal for detecting dimension four under this separation assumption lies between **10 and 30**, inclusive. Here the issue is the dimension of the minimal smooth realization, not merely a phase ambiguity of the observed sensor or an invisible product factor.

### A separation criterion for trigonometric sensors

Let \(f\) be a real analytic Morse function on a flat torus. Suppose its critical values are distinct, at every critical point the eigenvalues of the metric Hessian endomorphism are rationally independent, and each unit Hessian eigenvector \(v\) satisfies \(D^3 f(v,v,v)\ne0\) in flat coordinates. Then the \(h_j\) of \(f\) separate.

Indeed these functions are the successive time derivatives at zero of \(f\) along the flow of \(\nabla f\). Equal lists give equal functions of time by real analyticity. Each forward trajectory converges to a critical point. Its compact connected limit set has constant \(f\) by monotonicity, is flow invariant, and is therefore contained in the finite critical set. Distinct critical values force a common limiting point of the compared trajectories.

Use orthonormal eigenvector coordinates there with eigenvalues \(\lambda_i\) and matrix \(A\). For any \(0<a<\min |\lambda_i|\), a converging trajectory \(x(t)\) is \(O(e^{-at})\). In fact \(u=|x|^2\) satisfies \(u''=4|Ax|^2+O(|x|^3)\ge4a^2u\) near the point, so comparison with the decaying exponential at a late initial time proves the bound by the maximum principle. Put \(M=\max|\lambda_i|\), and fix an integer \(N\ge4\) with \(Na>3M\).

A polynomial coordinate change tangent to the identity gives \(\dot z=Az+O(|z|^N)\). To construct it degree by degree, the correction in component \(i\) for a monomial \(z^\alpha\) of degree \(2\) through \(N-1\) has divisor \(\alpha\cdot\lambda-\lambda_i\ne0\), by rational independence. Integrating the resulting scalar equations gives
\[
 z_i(t)=c_i e^{\lambda_i t}+O(e^{-Na t})\quad(\lambda_i<0),
 \qquad z_i(t)=O(e^{-Na t})\quad(\lambda_i>0).
\]
For positive eigenvalues use convergence to zero as the terminal condition. For negative ones the integrating factor gives a finite limiting coefficient with the displayed error.

For \(x=z+w_i z_i^2+\cdots\) along the \(i\)-th axis, matching the quadratic term of the vector field gives
\((2\lambda_i I-A)w_i=\tfrac12 D^3 f(e_i,e_i,\cdot)^\sharp\).
Thus the coefficient of \(z_i^3\) in \(f(x(z))\) equals
\(\tfrac23 D^3f(e_i,e_i,e_i)\ne0\).
Expand this function through degree \(N-1\) along the trajectories. The exponential \(e^{3\lambda_i t}\) for each stable direction has no competing monomial by rational independence and is above the error scale. Comparing the finite expansions in descending exponential order gives equality of the real cubes \(c_i^3\), hence of the coefficients. The two trajectories differ by \(O(e^{-Na t})\). The original vector field has Lipschitz constant at most \(2M\) near the point, so the backward Grönwall bound forces coincidence. This proves separation, also when one trajectory is constant.

### The two tori

Use angles of period \(2\pi\). For a small \(\epsilon>0\) define two quadratic forms on frequency space by
\[
 Q_{-}(k)=\sum_{i=1}^{l-1}(k_i-k_{i+1})^2+\epsilon(k_l-k_1)^2,
 \qquad
 Q_{+}(k)=\sum_{i=1}^{l-1}(k_i-k_{i+1})^2+\epsilon(k_l+k_1)^2 .
\]
The positive definite \(Q_+\) is the inverse metric on the full \(l\)-torus. The nullspace of \(Q_-\) is spanned by \({\bf 1}\). Use this form on the translated subtorus
\[
                 \theta_1+\cdots+\theta_l=\pi/2\pmod{2\pi}.
\]
Its character lattice is \(\mathbb Z^l/\mathbb Z{\bf 1}\), up to the fixed phases from translation. The inverse metric in the first \(l-1\) angular variables is the leading principal block of \(Q_-\).

With an integer \(M_0>2l\) use on both spaces the restriction of
\[
      f(\theta)=\sum_{i=1}^l a_i\cos\theta_i+\eta\sin(M_0\theta_1),
      \qquad a_i>0,\quad \eta>0 .
\]
A common nonconstant affine transformation puts both sensors strictly between zero and one.

### Equality and first difference

Expand the moments in Fourier letters, with each letter a signed unit vector or \(\pm M_0e_1\). A term has its Fourier coefficient product and a real heat factor obtained by summing the quadratic forms of the partial frequencies times their gaps in the negative exponential. Integration on the full torus requires total frequency zero. On the translated subtorus it requires total frequency \(k{\bf 1}\), with the extra factor \(i^k\).

Below order \(2l\), a nonzero total of this latter type can only have \(k=\pm1\). Indeed the last \(l-1\) coordinates each need at least \(|k|\) letters, excluding \(|k|\ge3\) for \(l\ge3\). For \(|k|=2\) a single letter in the first coordinate cannot suffice. For \(|k|=1\) the large harmonics must be balanced, since \(M_0>2l\). The coefficient product is therefore real, and negating all letters cancels the term by the factor \(i^k\).

For total zero, each used coordinate occurs at least twice. At fewer than \(2l\) readings the used indices induce a forest in the cycle of the quadratic forms. On that forest the edge signs of the two forms are related by independent sign changes of the coordinates. Choose the sign at index one to be positive if it is used, and propagate on its tree. The other trees have arbitrary initial signs. This gives a bijection of the contributing terms preserving the sensor coefficients and every heat factor. This proves equality, at arbitrary gaps.

At order \(2l\) first take the algebraic limit \(\epsilon=0\) in the finite Fourier formulas, retaining the different integration rules. Total-zero terms now agree individually. The \(k=\pm1\) terms still cancel. Larger \(|k|\) than two are impossible since the other coordinates would use at least \(3(l-1)\) letters and the first needs at least one. The \(k=\pm2\) terms use two equal signed unit letters per coordinate. Their coefficient products and heat factors are strictly positive, and the extra phase is \(-1\). Thus the difference is nonzero, for example at unit gaps, and persists at every sufficiently small **positive** \(\epsilon\). This continuity argument only selects a fixed pair of nondegenerate tori.

### Simultaneous separation

Choose the first \(l-1\) amplitudes positive with distinct signed sums, and \(\eta>0\) sufficiently small. The one-dimensional first summand
\(a_1\cos\theta+\eta\sin(M_0\theta)\)
has just two Morse critical points, near \(0,\pi\), and its third derivative there is
\(-\eta M_0(M_0^2-1)\cos(M_0\theta)\ne0\).
The other summands have zero third derivative at their critical points. On the smaller torus start with \(a_l=0\), and on the full one subsequently take \(a_l>0\) small. These separated-variable functions have distinct critical values for generic amplitudes. On the smaller torus the Morse property and distinct critical values persist for small \(a_l>0\) by compactness and the implicit function theorem.

At \(\epsilon=0\) the leading \((l-1)\)-block on the smaller torus is positive definite tridiagonal with all adjacent off-diagonal entries nonzero. At \(a_l=0\) its product with the diagonal coordinate Hessian has the same irreducible tridiagonal property. Every eigenvector then has nonzero first component by row recursion. Consequently every Hessian eigendirection has nonzero cubic derivative. This persists for small \(a_l,\epsilon\). On the full torus, after fixing the small positive \(a_l\), the same row recursion at \(\epsilon=0\) applies to the full matrix times the diagonal Hessian. Although the limiting inverse metric is singular, any sequence of Euclidean unit eigenvectors for \(\epsilon\downarrow0\) has a subsequence limiting to an eigenvector there. Thus every eigendirection has nonzero first component for all sufficiently small positive \(\epsilon\), as required.

Finally the Hessian eigenvalues can simultaneously be made rationally independent by arbitrarily small amplitude choices. Here are details to justify genericity at every critical point. For any positive definite matrix \(G\) and variable diagonal \(D=\operatorname{diag}(d_i)\), the list of elementary symmetric eigenvalue coefficients of \(GD\) is
\[
                  b_j=\sum_{|I|=j}\det(G_{II})\prod_{i\in I}d_i .
\]
Its Jacobian is generically invertible. At \(d_i=t^i\) as \(t\downarrow0\), the logarithmic Jacobian \((d_i\partial_i b_j/b_j)_{j,i}\) tends to the invertible triangular matrix \(({\bf 1}_{i\le j})\). Hence the polynomial Jacobian does not vanish identically on any open box of signed entries. For the separated summands the diagonal entries at each stationary branch vary independently with the amplitudes, since the first entry has nonzero derivative in \(a_1\) for small \(\eta\) and the others are signed amplitudes.

First choose the smaller-torus amplitudes at \(a_l=\epsilon=0\) so this Jacobian is invertible on all its finitely many critical branches, with simple eigenvalues. This persists when \(a_l\) and \(\epsilon\) are small. Fix small \(a_l>0\) and then small \(\epsilon>0\) so all strict conditions above, including moment discrepancy, hold. Perturb the amplitudes within this open set to arrange full Jacobian rank and simple eigenvalues also on the full torus by the same polynomial argument. In a neighborhood each critical branch on each torus now has a submersive map to its ordered eigenvalues. Avoiding their countably many rational dependence hyperplanes is possible simultaneously. The separation criterion applies to both sensors. This completes the theorem.

## F7. A sharp metric and dimension threshold on flat tori

There is a natural class in which the lower bound in F6 is exact. Use a flat torus of unknown dimension with a trigonometric sensor
\[
       p=\beta+\sum_{i=1}^M a_i\operatorname{Re}(\zeta_i\chi_{v_i}),
       \qquad \chi_v(x)=e^{i\langle v,x\rangle}.
\]
Assume the nonzero dual lattice vectors \(v_i\) have pairwise distinct squared lengths, the positive amplitudes \(a_i\) are algebraically independent over \(\mathbb Q\), and there is a choice of origin in which the unit phases \(\zeta_i\) are algebraic numbers. Assume the vectors generate the dual lattice. This last condition follows from separation, since otherwise a nonidentity translation fixes the sensor. The algebraic phase hypothesis admits all roots of unity, while amplitude independence holds for almost every list. The phases are **not** supplied.

**Sharp threshold theorem.** Among these sources, data of order \(2n\) with all positive integer gaps determine
\[
                      \min(n,\dim X).
\]
If the dimension is strictly below \(n\), the data determine the full flat metric and the unoriented Fourier axes with their amplitudes, up to isometry. In particular, **ten readings are necessary and sufficient in the worst case to recognize dimension four and recover its flat metric** against this class of competitors of unknown dimension. This remains sharp when both sensors separate by the \(h_j\) sequence. The theorem does not claim recovery of all phases or all word laws at this order.

### Making amplitude labels intrinsic

The mean is given, and the two-point data of the centered sensor give
\[
            \tfrac12\sum_i a_i^2 e^{-k\lambda_i},\qquad
            \lambda_i=\|v_i\|^2,\qquad k\ge1 .
\]
Uniqueness of a finite exponential sum identifies the length and amplitude list, which we order by length. No pairing of axes from different tori is imposed.

For each higher centered moment, its expansion in all gap variables is a finite sum of exponentials indexed by the list of partial-frequency energies. The coefficient at each energy list is a polynomial in the amplitudes with algebraic coefficients. Indeed only the signed-letter phase products, powers of two and the condition of total frequency zero enter the coefficients. Successive one-variable Vandermonde inversion shows that the coefficients agree at every energy list when the data agree, using the union of the two supports. Algebraic independence over \(\mathbb Q\) implies independence over its algebraic closure, for instance by taking the product over the embeddings of a common number field. The coefficients therefore agree **monomial by monomial**. In particular we may compare a chosen amplitude monomial at arbitrary positive gaps, or at all gaps zero by evaluating the resulting finite exponential sums. This is an exact identification argument, not a stability assertion about near-dependence of real numbers.

### Detecting the signed Gram matrix

Let \(G_{ij}=\langle v_i,v_j\rangle\). We claim that on every subset of size at most \(n\) the Gram matrix is determined up to changing signs of individual vectors. The diagonal is known. For a pair \(i,j\), examine the monomial \(a_i^2 a_j^2\) at order four. Each index must occur once with each sign, since distinct squared lengths exclude \(v_i=\pm v_j\). For fixed positions of the two occurrences of each index, let \(J_i,J_j\) be the time intervals between them. Summing the first-occurrence signs gives, apart from common positive factors,
\[
        e^{-\lambda_i |J_i|-\lambda_j |J_j|}
        \cosh(2G_{ij}|J_i\cap J_j|).
\]
This is strictly increasing in \(|G_{ij}|\) after summing over placements, since some placements have positive overlap. This recovers all absolute entries when \(n\ge2\).

On the graph of nonzero off-diagonal entries, two signings are related by vertex sign changes exactly when their sign products agree around every simple cycle. This follows by fixing the signs on a spanning forest. A shortest cycle of disagreement is chordless, since a chord would split it into two shorter cycles. Suppose such a cycle on a set \(I\) has length \(r\le n\). The two principal determinants on this cycle differ. In the permutation expansion the only terms depending on the cycle sign are the two orientations of the entire cycle and their common magnitude is nonzero. Both matrices are positive semidefinite, so at least one is positive definite. All proper principal submatrices then have to be positive definite on both sides, by sign equivalence on forests.

Consider the monomial \(\prod_{i\in I}a_i^2\) in the \(2r\)-point function. Besides the balanced assignments, one occurrence of each sign per index, an unbalanced contribution could only occur on the singular side from a relation
\(\sum_{i\in I}\sigma_i v_i=0\), \(\sigma_i=\pm1\).
Indeed the net charges divided by two are zero or signed units, and no proper subset is dependent. The relation, if present, is unique up to simultaneous negation. Write \(z=\prod_{i\in I}\zeta_i^{\sigma_i}\). Comparing the monomial \(\prod_{i\in I}a_i\) at order \(r\) and zero gaps would force \(\operatorname{Re}z=0\), since it is absent on the positive definite side. But then \(\operatorname{Re}(z^2)=-1\), so the unbalanced contribution to \(\prod a_i^2\) at zero gaps is nonzero, while balanced contributions agree exactly. This contradicts the data. Thus only the balanced assignments need be considered.

For a fixed placement of the occurrence pairs, with intervals \(J_i\) as above, the sum over first signs is a positive common factor times
\[
 \sum_{\sigma\in\{\pm1\}^I}
       \prod_{ij\text{ on cycle}}\exp(b_{ij}\sigma_i\sigma_j),
 \qquad b_{ij}=-2G_{ij}|J_i\cap J_j|.
\]
Expanding each exponential into its even and odd parts, the sign sum retains just the even-degree edge sets, namely the empty set and the whole cycle. Its value is
\[
       2^r\left(\prod_{ij}\cosh b_{ij}+\prod_{ij}\sinh b_{ij}\right).
\]
The first product agrees. The second has opposite signs whenever nonzero, with a consistent direction of the difference across all placements. Some placements give common overlap to all intervals by putting all first occurrences before all seconds. Hence the monomial differs, a contradiction. This proves the claim.

### From the Gram test to the metric

The maximum size of a positive principal minor, truncated at \(n\), gives exactly the truncated dimension by lattice generation. If that dimension is \(d<n\), a shortest sign disagreement of any length \(r>n\) is impossible too. One principal matrix would be positive definite of size \(r>d\) by the determinant argument. The **whole** Gram matrix is therefore recovered up to vertex signs. The family of spanning vectors is determined up to a Euclidean isometry and those signs. Taking the integer span recovers the dual lattice and hence the flat torus in sampling units.

Sharpness follows from F6 with \(l=n\) for \(n\ge3\). To arrange distinct energies, multiply the path terms \((k_i-k_{i+1})^2\) in both forms by the same positive weights sufficiently close to one. Generic such weights give pairwise distinct diagonal entries and keep the high harmonic distinct. The sign argument for moment equality is unchanged. The strict moment difference, Morse and cubic conditions and eigenvalue submersions persist under sufficiently small perturbations. For fixed suitable weights, take the \(a_i,\eta\) algebraically independent in the open amplitude set while avoiding the countable resonance conditions. A rational nonzero common rescaling and rational baseline put both sensors in range without losing independence. The full torus has phases \(1,-i\), and the smaller one's last cosine acquires the algebraic phase \(i\) in the first \(l-1\) coordinates. The vectors generate in both cases. Thus the dimension ambiguity through order \(2n-1\) survives all the hypotheses.

This separates three distinct questions. The metric can have a uniform sharp order in this Fourier class, the dimension has a uniform order under the broader gradient separation hypothesis, and the entire law has a finite **reference-dependent** certificate on the geometric classes of Theorem F.

### Gap truncation and the remaining phase ambiguity

For a reference with \(M\) axes the F7 conclusion already holds with positive gaps at most
\[
                      \max(2M+1,\ 2(2M)^n).
\]
Indeed the first \(2M+1\) positive lags of the centered covariance force the competitor's spectral measure to have the same support. Test against \(z\prod_{i=1}^M(z-e^{-\lambda_i})^2\) and use positivity and absence of an atom at zero. Vandermonde inversion gives the masses. The competitor thus has exactly \(M\) axes. At an internal gap of an order-\(q\) term the partial frequency is the sum of the preceding letters and the negative sum of the remaining ones. For \(q\le2n\) the shorter list has at most \(n\) entries, giving at most \((2M)^n\) possible energies per source at this gap. A rectangular Vandermonde inversion on the union suffices. Also the assumption on phases need only hold for the products \(\prod\zeta_i^{k_i}\) on integer relations \(\sum k_i v_i=0\) of length \(\sum|k_i|\le2n\), since these alone enter the coefficients.

Even within the sharp metric class, full-law order has no dimension-only bound. Fix the full-dimensional torus from F6, with generic path weights as in F7, and any sufficiently large harmonic \(M_0\). Compare the two high terms
\[
        \eta\operatorname{Re}(\zeta e^{iM_0\theta_1}),
        \qquad \zeta=-i\quad\text{or}\quad e^{i\pi/3},
\]
leaving all low cosines fixed. Both lists have algebraic phases. The F6 separation proof on the full torus works simultaneously. In the first one-variable summand the third derivative at a critical point now equals \(\eta M_0(M_0^2-1)\sin(M_0\theta_1+\arg\zeta)\), nonzero for both choices near \(0,\pi\) when \(\eta\) is small. The tridiagonal and generic amplitude arguments apply to the two finite critical lists together. Use algebraically independent amplitudes. Below order \(M_0+1\) the high harmonics must balance by the first-coordinate total, so all moments agree. At order \(M_0+1\) the only unbalanced terms use one high letter and \(M_0\) opposite low letters on the first axis. After global sign pairing their contribution is a strictly positive multiple of \(\operatorname{Re}\zeta\) at every positive gap pattern. The full laws first differ at exactly this order, even though the metric is already fixed.

## F8. Finite tests on periodic fractal dimensions

There is a consequence for the fractal inverse, including a separate finite-period statement. Use the separated simple-mode hypotheses of [J6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md) at the actual heat step \(K\), which may already include a fixed stride. In particular the second step eigenvalue \(r\) is simple and visible. Read with probability \(\beta+\epsilon g\), \(1/2<\beta<1\), using a common symbolic marking over strengths. Here \(g\) may be a signed probe. The argument of F1–F3 applies without change to its moments by taking an affine readout if necessary.

**Fractal certificate.** For a separating finite spectral probe satisfying Theorem F, the Taylor jets through degree \(j=2s\) of the local dimensions at all periodic forecasts force the entire heat quotient conclusion against every smooth competitor in the J6 setting. This follows at once from J6 and F1–F3. Moreover, **only finitely many periodic forecasts are needed** if the two sources satisfy a common bound \(D\) on the dimension of
\[
 E_j=\operatorname{span}\{K^{a_0}M_g K^{a_1}\cdots M_gK^{a_l}e_i:
    0\le l\le j,\ a_k\ge0,\ i=0,1\},
\]
where \(e_0=1\) and \(e_1\) is the unit \(r\)-eigenfunction. Here the period cutoff depends only on \(D,j\). This span is finite in the examples of F4 for each fixed finite-band probe. A uniform bound on the competitor is an additional hypothesis solely for the finite-period assertion.

### Why bounded periods suffice

Compress \(K,M_g\) to \(E_j\) in an orthonormal basis beginning with the two eigenvectors. This finite space reduces \(K\). For a period \(w\) of length \(m\) write \(U_w\) for the chronological product, latest letter acting on the left, of
\[
        K(I+\epsilon b_\sigma M_g),\qquad
        b_+=1/\beta,\quad b_-=-1/(1-\beta).
\]
Denote by \(\lambda_0,\lambda_1\) the simple branches from \(1,r^m\). The compression computes their Taylor coefficients through degree \(j\) exactly. Indeed normalize each right eigenvector by its pairing with the initial unit eigenvector. At each degree \(k\), its correction lies in \(E_k\). The product coefficient of degree \(a\) takes \(E_{k-a}\) into \(E_k\), and inversion of the unperturbed eigenvalue equation on the orthogonal complement preserves \(E_k\) by reduction. Induction proves the assertion. The periodic normalizer and projective derivative argument of [I6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md), with baseline factors restored, gives
\[
  \alpha_w=
  -\frac{m_+\log\beta+m_-\log(1-\beta)+\log\lambda_0}
         {\log\lambda_0-\log\lambda_1}.
\]
In fact the product of the normalizers is \(\beta^{m_+}(1-\beta)^{m_-}\lambda_0\), and the projective return multiplier on the continued slow direction is \(\lambda_1/\lambda_0\).

For each source keep the real vector of the entries of the compressed product coefficients through degree \(j\), together with \(1,r^m,m_+,m_-\). Appending either letter updates this vector **linearly**. Every coefficient of \(\alpha_w\) through degree \(j\) is rational in this vector, with numerator and denominator degrees bounded in terms of \(j,D\) alone. To obtain such expressions, expand the characteristic polynomial of the compressed product at its initial root \(1\) or \(r^m\). At each positive degree solve for the current eigenvalue coefficient by dividing by the nonzero root derivative. Expand the logarithms using the constant terms \(0,m\log r\) and the Taylor series for \(\log(1+z)\). Finally divide series in the displayed formula, whose denominator has nonzero constant term for every nonempty word. All divisions have nonzero denominators there. The number and degrees of these formal operations depend only on the compression size and jet order, not the word length. The fixed numbers \(\log r,\log\beta,\log(1-\beta)\) are coefficients.

For a pair of sources concatenate their vectors, padding by zero entries if needed to size \(a=2((j+1)D^2+4)\). Clear denominators in each comparison of coefficients. Let \(b\) bound the resulting polynomial degrees, for example the maximum degree from the indicated symbolic operations over the finitely many size pairs up to \(D\). The vector of all monomials of degree at most \(b\) again updates linearly and has dimension \(N=\binom{a+b}b\). The comparisons are now linear functionals. The span of these vectors from nonempty words of length at most \(k\) either grows at the next step or is invariant under both updates. It therefore stabilizes by \(k=N\). Agreement for all periods up to \(N\) forces agreement at all periods. This is a finite algebraic bound and makes no claim of numerical practicality.

For a concrete four-dimensional class with the simple mode, use the flat Klein bottle obtained from a rectangular torus by \((x,y)\mapsto(x+\pi,-y)\), with frequencies of energy \(A k_x^2+B k_y^2\), \(A>B>0\). Its first nonconstant eigenfunction is \(\cos y\), simple. Take the product with a flat two-torus whose first energy exceeds \(B\). This manifold has a homogeneous finite cover and admits separating finite-band probes with nonzero slow overlap by I2. A sufficiently long fixed stride gives the separated setting. Ordinary flat tori themselves have a repeated first mode, so the unmodified J6 forecast implication is not being applied to them.
