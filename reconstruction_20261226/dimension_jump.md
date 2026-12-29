# Why the optimal single-row jump can be impossible globally

The nearest-step classification [X6](dimension_time.md) exhibits a sharp coordinate jump bound at four insertions. At **six** insertions a new obstruction appears. The sharp bound for the conditional moments in one row is unattainable by a finite chain, for every heat multiplier \(0<m<1\). If the first nonconstant eigenvalue is indeed the largest multiplier below one, every matching chain must exceed that bound by a strictly positive computable amount, independent of the site count. No graph valence or regularity condition is needed.

## 1. An observed phase and its forced row moments

Use a finite reversible stochastic operator \(P\) with strictly positive stationary weights, a pointwise unit complex function \(u\), and an integer \(q\ge1\). Suppose
\[
               Pu^j=m^{j^2}u^j,\qquad 1\le j\le q .
 \tag{1}
\]
These equations need not be imposed outside the band. They follow by matching through \(2q\) insertions of a single first phase on a flat torus, using only gaps \(0,1,2\) between two simultaneous groups of factors. Indeed the three moments of \(u^j\) give \(\|(P-m^{j^2})u^j\|^2=0\). The static fourth norm recovers the unit phase itself in the settings of [X2](dimension.md) and [X6](dimension_time.md). The proofs work in any dimension whenever the same one-phase heat moments occur.

For a fixed row \(x\) and a random destination \(y\), put \(Z=\overline{u(x)}u(y)\), \(X=\operatorname{Re}Z\), \(Y=\operatorname{Im}Z\). Equation (1) fixes
\[
      \mathbb E_x Z^j=m^{j^2}\quad(0\le j\le q).
\]
Let \(\mu\) be the law of \(\cos(\sqrt{-2\log m}\,G)\) for a standard real Gaussian \(G\). It has full support on \([-1,1]\). The cosine and sine multiple-angle formulas give, for real polynomials \(a,b\),
\[
   \mathbb E_x a(X)=\int a\,d\mu\quad(\deg a\le q),\qquad
   \mathbb E_x [Y b(X)]=0\quad(\deg b\le q-1).
 \tag{2}
\]
All the required integrals follow from the finitely many powers \(m^{j^2}\).

## 2. The optimal row and the global spectral penalty

Write \(q=2r-1+\delta\), \(\delta\in\{0,1\}\). Let \(\xi_1<\dots<\xi_r\) be the roots of the monic degree-\(r\) orthogonal polynomial for \((1-X)^\delta d\mu\). They are distinct and inside \((-1,1)\) by the sign-change argument in [X7](dimension_time.md). Write
\[
 \begin{split}
  \omega(X)&=(1-X)^\delta\prod_{j=2}^r(X-\xi_j)^2,\\
  Q(X)&=(X-1)^\delta\prod_{j=1}^r(X-\xi_j),\qquad
  b_q=1-\xi_1 .
 \end{split}
\]
The node set \(\mathcal N\) consists of all \(r\) roots and also 1 when \(\delta=1\). Write \(a_\xi\) for the integrals against \(\mu\) of the Lagrange cardinal polynomials at these nodes.

**Theorem X8.** In every row the maximum of \(1-X\) on positive jumps is at least \(b_q\). The unique row law attaining this bound gives mass \(a_\xi\) to cosine \(\xi\), split equally between the two possible signs of the sine when \(\xi\ne1\). Thus this is the exact optimum for the row constraints. If an interior node angle \(\arccos\xi\) is an irrational multiple of \(2\pi\), no finite chain attains the bound in all rows.

Assume further that every eigenvalue of \(P\) belongs to \([-1,m]\cup\{1\}\). Put
\[
       \rho_N=\sum_{\xi\in\mathcal N}a_\xi\,T_N(\xi),
 \quad T_N(\cos t)=\cos(Nt),\quad
       U_{N-1}(\cos t)\sin t=\sin(Nt).
\]
For any \(N\ge1\) with \(m<\rho_N<1\), divide \(T_N,U_{N-1}\) by \(Q\), and let \(C_N\) be the sum of the sup-norms on \([-1,1]\) of the two **quotients**. One may replace it by the sum of the absolute values of their coefficients. The following strict improvement holds:
\[
 \boxed{\displaystyle
  \max_{x,y:P_{xy}>0}(1-\operatorname{Re}(\overline{u(x)}u(y)))
   \ \ge\ b_q+
     \frac{\min(\rho_N-m,1-\rho_N)^2}
     {C_N^2\,2^\delta b_q\,\int\omega\,d\mu}.}
 \tag{3}
\]
Such an \(N\) exists whenever at least one of the node rotations has infinite order.

**Proof of the row statement.** Orthogonality and (2) give \(\mathbb E_x[(X-\xi_1)\omega(X)]=0\), while \(\mathbb E_x\omega(X)=\int\omega\,d\mu>0\). Thus some jump has \(X\le\xi_1\). If all \(X\ge\xi_1\), the nonnegative integrand forces support on \(\mathcal N\). The masses are the indicated ones by interpolation. Conversely the quadrature at those nodes is exact through degree \(q\). Divide any such polynomial by \(Q\). The quotient has degree at most \(r-1\), so the term divisible by \(Q\) integrates to zero by orthogonality. The remainder is covered by Lagrange interpolation. The squares of the cardinal polynomials have degree at most \(q\), giving positive masses. In the second equation of (2) interpolate separately on the \(r\) interior nodes. This forces equal sign probabilities at each of them. Such a row really has the required moments. If all rows attain equality, any one of the positive rotations can be iterated indefinitely, which on a finite phase set forces finite order.

**Proof of (3).** Let the maximum on the left be \(b_q+\epsilon\), where \(\epsilon\ge0\). In each row \(z=X-\xi_1\) lies in \([-\epsilon,b_q]\). The inequality \((z+\epsilon)(b_q-z)\ge0\), integrated with the nonnegative weight \(\omega\) of zero weighted first moment in \(z\), gives
\[
   \mathbb E_x Q(X)^2
    =\mathbb E_x[(1-X)^\delta z^2\omega(X)]
    \le 2^\delta b_q\epsilon\int\omega\,d\mu .
\]
Write the two polynomial remainders after division as \(A,B\). Each has degree at most \(r+\delta-1\le q-1\). Thus (2) gives \(\mathbb E_x[A(X)+iYB(X)]=\rho_N\) by quadrature. The difference of \(Z^N\) from this same polynomial expression has modulus at most \(C_N|Q(X)|\). Cauchy–Schwarz therefore yields
\[
           \|(P-\rho_N)u^N\|_2
      \le C_N\sqrt{2^\delta b_q\epsilon\int\omega\,d\mu}.
\]
The left side is at least \(\min(\rho_N-m,1-\rho_N)\) by the spectral assumption and \(\|u^N\|=1\). For an admissible \(N\), \(C_N>0\), since otherwise \(N\le q\) and \(\rho_N=m^{N^2}\le m\). This proves (3).

For existence of \(N\), choose any integer \(J\ge3\) with \(\cos(2\pi/J)>m\). Place the \(J^r+1\) simultaneous multiples of the \(r\) angles, starting with zero and reducing modulo \(2\pi\), in \(J^r\) equal boxes. The positive difference \(N\le J^r\) from a repeated box gives \(T_N(\xi)>m\) at every interior node. An infinite-order rotation ensures at least one strict inequality \(T_N(\xi)<1\). Positive quadrature weights give \(m<\rho_N<1\). \(\square\)

For \(q=2\), \(b_q=b(m)\) in X6. Thus for an irrational optimal angle, even the single-coordinate obstruction is quantitatively stronger when the observed band is complete. A rational angle of order \(M\) equal to \(2\pi k/M\) with \((k,M)=1\) and \(1<k<M/2\) also has a positive penalty in (3). Choose \(N\) with \(Nk=1\bmod M\). The nontrivial node cosine increases strictly and stays below 1, so \(m<\rho_N<1\).

## 3. Six insertions never attain the row optimum

**Theorem X9.** For \(q=3\) and every \(0<m<1\), at least one of the two interior rotations in X8 has infinite order. In particular every finite model satisfying (1) necessarily has some jump strictly above \(b_3\). Under the spectral gap of X8 it obeys the positive penalty (3) with \(N\le J^2\).

**Proof.** Here the optimal row has four possible phase ratios, the two conjugate pairs \(z_1,\dots,z_4\) with cosines \(\xi_1,\xi_2\). Their monic polynomial is
\[
    F(z)=z^4-Sz^3+2A z^2-Sz+1,\qquad
     S=m(1+m^2)^2,\qquad A=m^2(1+m^2+m^4).
 \tag{4}
\]
To see this, integrate \(F(Z)Z^{-j}=0\) in the optimal row for \(j=1,2\). A reciprocal monic polynomial for two conjugate pairs has the displayed shape. The equations on its coefficients are
\[
    m^9-S m^4+2Am-S+m=0,\qquad 2m^4-2Sm+2A=0 .
\]
They give (4) uniquely since \((1-m^2)^2>0\).

Suppose all four roots have finite order. Then \(S=\sum_j z_j\) is an algebraic integer, and \(m\) is an algebraic integer because it satisfies the monic equation \(m^5+2m^3+m-S=0\). The field \(K=\mathbb Q(S,A)\) is totally real. Indeed it lies in a cyclotomic field and every embedding sends the roots of unity to roots of unity in conjugate pairs, so both symmetric coefficients remain real.

We claim \(m\in K\). Put \(y=m^2\). The two identities
\[
      y^3+y^2+y=A,\qquad
      S^2=2A+(A-1)y^2+(3A-1)y
\]
follow from (4). The second polynomial relation in \(y\) is nonzero, since \(A-1\) and \(3A-1\) cannot vanish together. Thus \(y\) has degree at most two over \(K\). An irreducible quadratic over this real field with one real root \(y\) would have a distinct second real root, also a root of the cubic in the first equation. This is impossible because \(3t^2+2t+1>0\) on the real line. Hence \(y\in K\), and \(m=S/(1+y)^2\in K\).

Every conjugate \(m'\) is now real. The corresponding coefficient \(2A'\) of (4) is the sum of six pair products of unit complex numbers, so \(|A'|\le3\). But \(A'=(m')^2(1+(m')^2+(m')^4)\), which forces \(|m'|\le1\). The identity embedding has \(0<m<1\). Therefore the absolute norm of the nonzero algebraic integer \(m\) is strictly between zero and one, contradicting integrality. \(\square\)

The field facts used here are elementary. For instance an embedding into the complex numbers extends over a finite tower by choosing roots of the successive minimal polynomials. Every embedding of a cyclotomic field sends each root of unity to a power of the same order. Integrality is transitive by the finite-module criterion, and the norm of a nonzero algebraic integer is a nonzero integer by the constant coefficient of its monic minimal polynomial.

## 4. Arbitrary orders and a finite exceptional-set test

**Theorem X10.** At every fixed \(q\ge3\), at most finitely many \(m\in(0,1)\) can have all the optimal rotations of finite order. They must be roots of the explicit nonzero integer polynomial below. For **every** \(3\le q\le12\) that polynomial has no roots in \((0,1)\). Thus the strict spectral penalty (3) applies throughout those orders, corresponding to six through twenty-four insertions in even steps. For larger \(q\) no claim of emptiness of the exceptional set is needed for the finite test.

**Proof.** Let \(n=q+1\) for this calculation only. The support of the optimal row consists of \(n\) points \(z_i\) on the unit circle counting both signs of each nontrivial angle. Let \(F(z)=\prod_i(z-z_i)=\sum_{j=0}^n a_jz^j\). These roots occur in conjugate pairs with an extra 1 precisely for even \(q\), so \(a_0=(-1)^n\). The identities \(\mathbb E[F(Z)Z^{-k}]=0\) for \(1\le k\le q\) involve only known moments. They say that
\[
              B(t)=\sum_{j=0}^n a_j m^{j^2}t^j
\]
vanishes at \(m^{-2k}\) for those \(k\). These are \(q\) distinct points. The leading and constant coefficients determine the remaining root \(m^{-n}\), possibly repeated. Thus, for the **multiset**
\[
              \mathcal H=(2,4,\ldots,2q,n),\qquad
              B(t)=\prod_{h\in\mathcal H}(m^h t-1).
\]
The multiset is invariant under \(h\mapsto2n-h\). Reading the two next-to-leading coefficients therefore gives \(-a_{n-1}=S_q(m)\) and \(a_{n-2}=A_q(m)\), with the integer polynomials
\[
       S_q(t)=\sum_{h\in\mathcal H}t^{h-1},\qquad
       A_q(t)=\sum_{i<j}t^{h_i+h_j-4}.
\]
In particular \(S_q(t)=t+t^3+\dots+t^{2q-1}+t^q\). Suppose the \(z_i\) are roots of unity. As before, \(K=\mathbb Q(S_q(m),A_q(m))\) is totally real, and \(m\) is an algebraic integer by monicity of \(S_q\). If \(m\in K\), every conjugate \(m'\) is real. For \(m'>1\), \(S_q(m')>n\), impossible for a sum of \(n\) unit numbers. For \(m'<-1\) and odd \(q\), \(S_q(m')<-n\). For \(m'<-1\) and even \(q\), the arithmetic-geometric mean inequality gives
\[
       S_q(m')\le -(q-1)|m'|^q<1-q,
\]
also impossible since one of the unit numbers is 1. Thus every \(|m'|\le1\), contradicting integrality of the nonzero norm exactly as in X9. It follows that \(m\notin K\).

Take a distinct conjugate of \(m\) over \(K\). It has the same two polynomial values, so
\[
    R_q(m)=0,\qquad
    R_q(t)=\operatorname{Res}_z\left(
        \frac{S_q(t)-S_q(z)}{t-z},
        \frac{A_q(t)-A_q(z)}{t-z}\right).
 \tag{5}
\]
To check that \(R_q\) is not identically zero, work with transcendental \(t\). The degrees \(2q-1\) and \(4q-6\) are relatively prime. The field extension degree of \(\mathbb Q(t)\) over \(\mathbb Q(S_q(t),A_q(t))\) divides both, hence is 1. Here \([\mathbb Q(t):\mathbb Q(f(t))]=\deg f\) follows from irreducibility of \(f(z)-Y\) over \(\mathbb Q(Y)\), since it is primitive and linear in the independent variable \(Y\). Thus \(t\) is rationally expressible from the two values. Any common root of the divided differences over an algebraic closure of \(\mathbb Q(t)\) would necessarily be \(t\) by that expression, but the first divided difference at \(z=t\) is \(S_q'(t)\ne0\). Hence the resultant is nonzero.

For the small-order assertion the [exact calculation](dimension_resultants.py) forms (5) in the integer polynomial ring. With an overall sign chosen, the coefficients of \(R_q(t)\) itself are nonnegative and not all zero for \(q=4,5,6,9,12\). For the other tested values the same holds for \((1+t)^{\deg R_q}R_q(t/(1+t))\), up to sign. The latter substitution maps \(t>0\) onto \((0,1)\). This certifies no root on that open interval. \(\square\)

The possible exceptional inputs at any larger fixed order are effectively testable. For each algebraic real candidate \(m\) from (5), the displayed formula for \(B\) recovers \(F\). Its roots are algebraic. A root of unity of order \(D\) and degree \(b\) satisfies \(\varphi(D)=b\), hence \(D\le2b^2\). Indeed \(\varphi(D)^2/D\) is the product over prime powers \(p^a\Vert D\) of \(p^{a-2}(p-1)^2\), each at least 1 except \(p^a=2\), which contributes \(1/2\). One can alternatively test the monic minimal polynomial of the rotation for integer coefficients and whether all its conjugates have modulus one. In that case the monic polynomials of its positive powers have bounded integer coefficients and bounded degree by the symmetric formulas, so only finitely many powers are possible. This gives a root-of-unity test without estimating the order.

## 5. A row-size law without any optimality assumption

**Theorem X11.** Use the complete square four-torus band through \(2\lambda\) and the comparison in X6, now through \(2q\) insertions for \(q\ge2\). Write \(p=\lfloor q/2\rfloor\). Every row of the finite transition must reach at least
\[
            N_p=8p^4+\frac{32}3p^3+8p^2+\frac{16}3p+1
 \tag{6}
\]
distinct **observed phase tuples**, including the initial tuple if reached. If each jump can travel at most \(L\) elementary edges of length \(a\) on a graph whose ball volumes satisfy \(|B(x,La)|\le C L^n\) for \(L\ge1\), one necessarily has \(N_p\le C L^n\). This is a finite inequality for the supplied \(q,L,C,n\). In particular \(L\le c p\) and \(n<4\) require \(8p^{4-n}\le C c^n\).

**Proof.** The frequencies that can be written as sums of at most \(j\) retained frequencies are exactly
\[
              A_j=\{v\in\mathbb Z^4:\|v\|_\infty\le j,\ \|v\|_1\le2j\}.
\]
For sufficiency, list \(|v_i|\) copies of each signed axis in consecutive groups. Place them successively into \(j\) slots cycling once through the slots before reusing any. The size of each group prevents two identical axes in one slot, and each slot contains at most two axes. For every \(v\in A_q\) the autocorrelation at gaps \(0,1,2\) of its product representation forces \(P u^v=m^{|v|^2}u^v\) by the same norm calculation as in (1).

In any row write \(Z_i=\overline{u_i(x)}u_i(y)\). The Gram matrix of the random monomials \(Z^v\), \(v\in A_p\), has entries \(m^{|v-w|^2}\), since \(v-w\in A_q\). This matrix is strictly positive definite. It is the same Gram matrix for four independent Gaussian angles of variance \(-2\log m\) reduced modulo \(2\pi\), with full support on the torus. Distinct characters are linearly independent there. Therefore at least \(|A_p|\) distinct values of the tuple are necessary in that row. The count is
\[
           |A_p|=V_4(2p)-8\sum_{s=0}^{p-1}V_3(s),
\]
where \(V_d\) is the lattice ball count in [X3](dimension.md). The terms removed have one coordinate exceeding \(p\) in absolute value, and these possibilities are disjoint. Expanding the binomials gives (6). \(\square\)

At four insertions the general row bound is 33, while the extremal movement constraint in X6 forces 81. A nearest-neighbor walk on a four-dimensional Cartesian lattice, even with a holding probability, cannot realize this delayed band. The total number of sites can be arbitrarily large without changing that obstruction.

## 6. Exact joint criterion at the row optimum for even \(q\)

For completeness, there is a finite sufficiency test whenever the one-dimensional optimal rotations happen to have finite order at even \(q=2r\). It includes X6 and does not assume independence. Let \(M\) be the order of the group generated by those rotations, so every rotation is an \(M\)-th root of unity. Write \(r_j=\sum_{\xi\in\mathcal N}a_\xi T_j(\xi)\). A finite reversible realization of the full 33-dimensional band through \(2q\) insertions with the coordinate bound \(1-X\le b_q\) exists if and only if
\[
      M>2q,\qquad
      -m< r_j < m^2\quad(j\not\equiv0,\pm1\bmod M).
 \tag{7}
\]
In every such realization the phase projection is onto \(B_M\), its row laws are the product of the four optimal marginals, and there is a strict spectral gap below \(m^2\) on the orthogonal complement of all pullbacks. Conversely any reversible extension with those row laws and that gap realizes the same data.

Indeed the \(q+1=2r+1\) allowed ratios per coordinate are known from X8. The box \([-r,r]^4\) lies in \(A_q\), so all its row monomials have the product marginal expectations. The one-axis evaluation matrix on exponents \(-r,\ldots,r\) is a Vandermonde matrix with nonzero column factors. Its fourfold tensor power forces the entire product law. Since the support has the identity rotation in each axis, the projected walk can make one-axis moves and generates the full product group. Connectivity and normalization at one site now give the projection, with uniform pushforward by stationarity. If \(M\le2q\), a product of \(M\) copies of a first phase would be constant with nonzero mean, contradicting the static data. On the product group the eigenvalues are products of the \(r_j\). A single omitted frequency and its simultaneous use on two axes show that \(r_j<m^2\) and \(r_j^2<m^2\) are necessary for every omitted axis frequency. These are exactly (7). Conversely every omitted frequency product is then below \(m^2\): a positive omitted factor never exceeds \(m^2\), two negative factors have product less than \(m^2\), and a product of at least three signed first frequencies has multiplier at most \(m^3\). The required half words through length \(q\) have correct actions by (1) and independence. Their integrals agree by \(M>2q\). This proves the criterion. For \(4\le q\le12\) even, X10 already excludes the finite-order premise.
