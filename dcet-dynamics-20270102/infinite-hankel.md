# Sparse analytic sensors attaining the heat exponent

The strict past–future operator of a finite-alphabet heat experiment always has an upper spectral envelope \(\exp(-c j^{2/d})\) in smooth dimension \(d\). That power is attainable with a **single binary sensor on a circle**, and with \(d+1\) letters on a rectangular \(d\)-torus. In the latter alphabet or any larger one, through any given sensor there is a common analytic perturbation direction attaining the heat exponent outside an exceptional set of Hausdorff dimension zero. At the same time, topological genericity can give different powers along different scales.

The construction has two parts. A lacunary sensor reaches new frequencies geometrically fast, with an entire shell supplied by one multiplication. A single nonvanishing determinant then transfers the result to a large class of unrelated sensors. No high-frequency harmonic is supplied as a distinct observation.

The sharp results start in **§5**. Sections 6–7 give an explicit analytic family attaining the exact alphabet-dependent coefficient for every finite alphabet on a circle. Section 8 transfers a sharp witness through every sensor along one fixed direction, with a zero-dimensional exceptional set on the line. In arbitrary dimension and alphabet size it uses [BP14](check-predict.md). Section 9 shows that one Fourier draw works simultaneously for all flat metrics, times and entire additions. Sections 10–11 and 14 establish a different Baire law, oscillation between log powers \(2/d\) and \(3/d\), with a vanishing coefficient at the larger power. **Theorem IF in §§12–13** detects finite Fourier support from the spectrum for every continuous circle tuple, including infinite rational tails.

## 1. The operator and its universal bound

Let \(K=e^{-tL}\) be a fixed positive-time reversible heat step with stationary probability volume on a closed connected smooth \(d\)-manifold. Given a hidden state, emit an independent letter from a finite alphabet with probability tuple \(p\). Denote the stationary one-sided letter law by \(\nu\), with strict future \(S_1,S_2,\ldots\) and strict past \(S_{-1},S_{-2},\ldots\) in that order. Let
\[
        (A f)(x)=\mathbb E[f(S_1,S_2,\ldots)\mid X_0=x].
\]
The positive past–future operator, in the common one-sided \(L^2(\nu)\) space, is
\[
       \langle f,Hg\rangle
       =\mathbb E[\overline{f(S_{-1},S_{-2},\ldots)}g(S_1,S_2,\ldots)],
       \qquad H=A^*A .                                         \tag{IH1}
\]
This follows by conditional independence and reversibility. Blanking the central tick is part of this convention. The nonzero eigenvalues of \(H\) are those of \(AA^*\), with multiplicities. Write them in decreasing order, starting at \(j=1\), padding with zeros as necessary. Since \(A=KA_0\) for the analogous conditional expectation starting at the current tick, \(\|A_0\|\le1\) and
\[
         \lambda_j(H)=s_j(A)^2\le e^{-2t\lambda_j(L)}
                                  \le C e^{-c j^{2/d}}           \tag{IH2}
\]
by the heat spectrum and Weyl counting, indexing the Laplacian from its eigenvalue zero. Omitting the constant mode merely shifts an index.

Write \(S f(s_1,s_2,\ldots)=f(s_2,s_3,\ldots)\) and \(B_z f=z(s_1)S f\) for a bounded function \(z\) of one letter. Then \(S\) is isometric, \(\|B_z\|\le\|z\|_\infty\), and
\[
             AS=KA,\qquad AB_z=K M_g A,\qquad
             g(x)=\sum_i z(i)p_i(x).                            \tag{IH3}
\]
All rank and determinant witnesses below are finite linear combinations of actual future words in this normalization. In particular upper and lower bounds are about the operator of the stationary law.

## 2. One binary sensor at all positive times

Use a circle of circumference \(2\pi\), normalized Haar measure, \(K e_n=e^{-\tau n^2}e_n\) on the real even basis \(e_0=1,\ e_n=\sqrt2\cos(n\theta)\), \(n\ge1\). Choose a sufficiently large absolute constant \(B\), and then \(\rho>0\) sufficiently large that
\[
        g(\theta)=\sum_{m\ge0} b_m \cos(2^m\theta),\qquad
             b_m=B e^{-\rho 2^m},\qquad \sum_m b_m<1/2.         \tag{IH4}
\]
Use probabilities \((1\pm g)/2\). The series is analytic in every smaller strip than \(\rho\). One can make that strip as wide as prescribed. The actual letter test \(z(s)=s\) has mean \(g\) given the state.

**Theorem IH.** For every \(\tau>0\), this same sensor satisfies
\[
                       e^{-C j^2}\le\lambda_j(H)\le C e^{-c j^2}
                                      \quad(j\ge1).             \tag{IH5}
\]
In addition, the lower witnesses through index \(j\) use only \(O(1+\log j)\) consecutive future positions. Constants may depend on \(\rho,B,\tau\).

### Multiplication onto a whole shell

Put \(l=2^m,\ r=l-1,\ R=2l-1\). Denote the even subspace through degree \(r\) by \(E_r\), its orthogonal projection by \(P_r\) and the new shell projection \(P_R-P_r\) by \(Q\). Order the input degrees \(0\le j<l\) and the output degrees \(l+i,\ 0\le i<l\). The matrix
\[
                       C_m=Q M_g|_{E_r}
\]
has smallest singular value at least \(c_0 b_m^2\) with \(c_0>0\) absolute. Indeed the \(m\)-th cosine contributes \(b_m D\) with \(D=\operatorname{diag}(1/\sqrt2,1/2,\ldots,1/2)\). Lower cosines give a matrix \(N\) with entries only at \(i\le j-l/2\), since their frequencies are at most \(l/2\). Thus \((D^{-1}N)^2=0\) and \(\|N\|\le1/2\). The next cosine has norm contribution at most \(b_{m+1}=b_m^2/B\). All later ones miss the shell. The inverse of \(b_mD+N\) has norm at most \(2/b_m+2/b_m^2\). Taking \(B\) large gives the asserted bound by a Neumann estimate. This argument includes \(l=1\).

### Propagation with small tail errors

We build linear maps \(T_r:E_r\to L^2(\nu)\) with
\[
       P_r A T_r=1_{E_r},\qquad
       \|(1-P_r)A T_r\|\le\delta b_m^2                         \tag{IH6}
\]
for a small fixed \(\delta>0\). All images of \(A\) are even by reflection. Start at \(r=0\) with the constant test. In this step write \(U=A T_r\) and define on \(E_r\oplus E_r\)
\[
                         F(z,x)=U z+M_g U x.
\]
When \(U\) is the inclusion, \(P_R F\) is block triangular with diagonal the identity and \(C_m\), hence its inverse norm is at most \(C b_m^{-2}\). By (IH6) the perturbation has norm \(O(\delta b_m^2)\). Choose \(\delta\) small so the same bound with twice the constant holds and \(\|F\|\le C\).

Choose an integer \(a\ge1\), fixed independently of the scale, and for \(v\in E_R\) put
\[
       (z,x)=(P_R F)^{-1}K^{-a}v,\qquad
       T_R v=S^a T_r z+S^{a-1}B_{\rm sign}T_r x .
\]
The inverse power of \(K\) is used only on a finite-dimensional deterministic parameter space. Equations (IH3) give \(A T_R v=K^a F(z,x)\). Thus \(P_R A T_R=1_{E_R}\) and
\[
 \begin{split}
       \|(1-P_R)A T_R\|&\le C b_m^{-2} e^{-a\tau(2R+1)},\\
       \|T_R\|&\le C b_m^{-2} e^{a\tau R^2}\|T_r\|.
 \end{split}                                                      \tag{IH7}
\]
The first bound uses the exact heat gap \((R+1)^2-R^2\). Since \(2R+1=4l-1\), one fixed sufficiently large \(a\) makes this at most \(\delta b_{m+1}^2\) for every \(m\). Indeed it suffices that \(a\tau(4l-1)\ge 6\rho l+C_1\). This proves the induction. The second bound sums in logarithms over the geometric sequence to \(\log\|T_R\|\le C(1+R)^2\), and at most \(a\) new time positions were used per scale.

The rank-\((R+1)\) right inverse of \(P_R A\) gives \(s_{R+1}(A)\ge\|T_R\|^{-1}\). Indeed \((P_R A T_R)^*=1\) on the tested subspace. Monotonicity between dyadic dimensions and (IH2) prove (IH5). The same compact-energy test also works for the operator between the two finite half-records of the stated logarithmic length. All constants may be chosen uniformly on compact subintervals of \(\tau>0\).

## 3. A rectangular torus and a probe direction through every sensor

Take the product of \(d\) independent circles, with coordinate multipliers \(e^{-\tau_i n_i^2}\) at the compared tick, \(\tau_i>0\). Let the observed alphabet have \(q\ge d+1\) letters. Fix a basis \(1,z_1,\ldots,z_{q-1}\) of the letter functions orthonormal for the uniform law, so all \(z_i\) are centered. A planted tuple is
\[
             p_j^*(x)=\frac1q
                    \left(1+\alpha\sum_{i=1}^d z_i(j)g(x_i)\right),
                                                                    \tag{IH8}
\]
where \(\alpha>0\) is fixed sufficiently small for strict positivity and \(g\) is (IH4). Conditional means of \(z_i/\alpha\) are exactly \(g(x_i)\) for \(i\le d\).

Use the positions \(i,i+d,i+2d,\ldots\) for coordinate \(i\), applying only its own one-letter contrast or the constant. Independence of the hidden processes gives a tensor product of the coordinate conditional projections, on products of these tests. The effective step within each such coordinate is \(d\tau_i\), with first wait \(i\tau_i\). The latter replaces the leading heat operator \(K_i^d\) by \(K_i^i\); to compensate on a projected low window use the **contraction** \(K_i^{d-i}\) on the target coefficients. All comparisons are made after finite Fourier projection, so the formal inverse of the missing heat powers is never required on the input space.

Consequently for \(r=2^m-1\), \(n=(r+1)^d\), let \(E\) be the tensor column window of cosine degrees \(0,\ldots,r\) in each coordinate. Write \(A_{\rm plant}\) for the future-to-hidden map (IH1) of \(p^*\). There is a right inverse for \(P_E A_{\rm plant}\). It uses \(L\le C(1+\log(1+r))\) time positions, with coefficient norm \(e^{O((1+r)^2)}\) in the basis of products of the single-letter contrasts and blanks. For clarity, the one-coordinate maps \(T_r\) of §2 were bounded in \(L^2\) of their own sign laws. On \(l\) positions the square norm there dominates the uniform binary square norm times \(c^l\) by the lower bound on the emission probabilities. The latter norm is the coefficient norm squared in the products of signs and blanks. Replacing each sign by \(z_i/\alpha\) thus costs at most \(C^l\) on coefficients. Take the tensor product and insert blanks at unused positions. The cost is polynomial in \(r\) on top of the product of the right-inverse norms. This proves the assertion for \(P_E A_{\rm plant}\). In particular its reference operator, using the uniform product law for the letter tests, has all \(n\) singular values at least \(e^{-C(1+r)^2}\).

**One-letter-channel variant.** At \(d=1\) the original sign normalization already works with two letters. In higher dimensions the construction uses \(d+1\) or more letters but never needs simultaneous measurements at a time. It also allows a compact range of positive diagonal heat scales in the planted estimate.

## 4. A universal one-dimensional probe and a zero-dimensional exceptional set

**Theorem IP.** Fix the rectangular torus and \(q\ge d+1\). For any probability sensor \(p\) set
\[
                        p^\lambda=p+\lambda(p^*-\mathbf u),
                 \qquad \mathbf u=(1/q,\ldots,1/q).
\]
There is an exceptional set \(E_p\subset\mathbb R\) of Hausdorff dimension zero such that, for every \(\lambda\notin E_p\) for which \(p^\lambda\) is a probability tuple, its operator satisfies
\[
                    e^{-C j^{2/d}}\le \lambda_j(H)
                                 \le C e^{-c j^{2/d}}\qquad(j\ge1). \tag{IH9}
\]
The lower bound holds already on two symmetric finite records of length \(O(\log(2+j))\) per side. Its constants here can depend on the sensor and the fixed tick. No smoothness is required of the original \(p\). The direction in this assertion is the same for all base points, including all couplings between different coordinates. The exceptional set can simultaneously accommodate any fixed countable set of comparisons, including prescribed times and rectangular metrics.

**Proof.** Form the \(n\times q^L\) matrix of \(P_E A_{\rm plant}\) in the orthonormal hidden basis and all products of the uniformly orthonormal letter tests through \(L\) positions from §3. These columns are the images of actual finite-letter tests without an orthonormality requirement under the observed law. Its Gram determinant on the hidden window is at least \(e^{-C n(r+1)^2}\). By the sum of squares of its \(n\)-rowed minors, at least one choice of \(n\) columns gives
\[
                          |\det V_*|\ge e^{-C' n(r+1)^2}.         \tag{IH10}
\]
Indeed the number of choices is at most \(q^{Ln}\).

For the very same products form \(V(\lambda)\) using \(p^\lambda\). Every column is a vector polynomial of degree at most the number of its nonblank positions, by (IH3). The coefficient at that degree is exactly the planted column, since each nonconstant contrast has uniform mean zero and a blank uses the unit for all parameters. Therefore the determinant is a polynomial whose degree \(D\) is the total number of nonblank positions in these products, and whose leading coefficient is \(\det V_*\ne0\). In particular \(D\le nL\). This argument allows products of different lengths and different contrast counts.

Remove from the parameter line the real portions of the disks of radius \(e^{-r}\) around every complex root for this dyadic \(r\). Outside them,
\[
                  |\det V(\lambda)|
                       \ge e^{-C'n(r+1)^2-rD}
                       \ge e^{-C''n(r+1)^2}.
\]
The limsup of the removed intervals has Hausdorff dimension zero by summing \(nL(2e^{-r})^\eta\) over the dyadic scales, for every \(\eta>0\). For any valid tuple outside that limsup, the determinant bound holds at all sufficiently large dyadic scales. The construction of the exceptional set did not require probability positivity for the polynomial at other arguments.

The selected test columns define a map \(U:\mathbb C^n\to L^2(\nu_\lambda)\) of norm at most \(\sqrt n\,D_0^L\), \(D_0=\max(1,\|z_i\|_\infty:i<q)\). Thus \(\|V(\lambda)\|\le\|U\|\) and
\[
       |\det V(\lambda)|\le\|U\|^n
                   s_{\lceil n/2\rceil}(P_E A_\lambda)^{\lfloor n/2\rfloor}.
\]
Indeed at least half the singular values, rounded down, are bounded by \(\|U\|s_{\lceil n/2\rceil}(P_E A_\lambda)\), and the rest by \(\|U\|\). The domain here can be restricted to functions of the first \(L\) letters. We get \(s_{\lceil n/2\rceil}\ge e^{-C'''(1+r)^2}\). Consecutive dimensions are in ratio \(2^d\), so monotonicity and (IH1) prove (IH9), absorbing the finitely many smaller indices. The countable assertion follows by unions. Alternatively for any specified probability on metrics and times the conclusion holds for almost every simultaneous pair of parameter and comparison by Fubini, with no claim of an uncountable uniform exceptional set.

In particular (IH9) holds along almost every sufficiently short translate in the single indicated direction through every strictly positive continuous tuple. The direction may be chosen analytic in any prescribed finite strip by (IH4). This supplies a probe in \(C^k\), \(C^\infty\) or the finite strip spaces without a parameter-dependent choice of direction. A useful consequence of (IH2) and (IH9) is
\[
          \#\{j:\lambda_j(H)\ge e^{-u}\}\asymp u^{d/2}.
\]
No smooth ordinary heat realization of this table can have dimension smaller than \(d\), since the operator and this count are intrinsic to the law.

## 5. The finite alphabet forces a larger coefficient than the first heat step

There is a sharper universal bound, important when constants in the exponent matter. Take \(q\ge2\) letters of positive stationary mass and a fixed positive heat step as in §1. Write \(\beta=2/d\) and \(W=\lim_{j\to\infty}\lambda_j(L)/j^\beta\). Define
\[
          F(n)=-\sum_{i=1}^n\log s_i(A)
                  =-\tfrac12\sum_{i=1}^n\log\lambda_i(H)
\]
with \(+\infty\) if a zero occurs. Then
\[
 F(n)\ge t\sum_{i\le n}\lambda_i(L)+q F(\lfloor n/q\rfloor)-C n,
 \qquad
 \liminf_n\frac{F(n)}{n^{1+\beta}}\ge
                  \frac{tW}{(1+\beta)(1-q^{-\beta})}.          \tag{IH11}
\]
In particular if a Weyl coefficient in \(-\log\lambda_j(H)\sim c j^\beta\) exists, it is at least \(2tW/(1-q^{-\beta})\).

Indeed the operator of deleting the first letter from a test, retaining all \(q\) sections \(f_i(\cdot)=f(i,\cdot)\), is bounded into \(q\) copies of the original \(L^2(\nu)\). Each first letter conditional on the entire later history has a uniform positive lower bound, by the positive minimum of the heat kernel times its positive stationary mass. This follows first on every finite suffix by reversal and then by conditional martingale convergence. Let \(D\) be that section operator, \(M(v_i)=\sum_i p_i v_i\). Then
\[
                       A=K M A^{\oplus q}D .
\]
Take \(n\)-th exterior norms. The singular values of the repeated operator are the original ones each repeated \(q\) times. The fixed operator norms of \(M,D\) cost \(O(n)\) in logarithms. Since \(F\) is nondecreasing, this gives the first inequality of (IH11). Iterate any fixed number of times, use Weyl counting, and sum the geometric series. For a circle with Laplacian eigenvalues \(0,1,1,4,4,\ldots\) the stronger finite estimate is
\[
                   F(n)\ge\frac{t\,n^3}{12(1-q^{-2})}-O(n^2),   \tag{IH12}
\]
by iteration, since \(\sum_{i\le n}\lambda_i(L)=n^3/12+O(n^2)\) and the costs from rounding at each level sum to \(O(n^2)\).

## 6. Sharp coefficient on a circle by one explicit family of analytic sensors

We next attain (IH12) on the full circle spectrum. There is a different construction from the dyadic one. Choose \(q-1\) nondegenerate disjoint closed intervals
\[
             I_1<I_2<\cdots<I_{q-1}\quad\text{inside }(0,\rho),
                           \qquad 0<\rho<1 .
\]
Give each contrast its own scalar function
\[
 g_a(\theta)=\sum_{n\ge1}m_n^{(a)}\sin(n\theta),\qquad
            m_n^{(a)}=\int_{I_a} x^{n-1}\,dx .
\]
For an orthonormal contrast basis as in §3, set
\[
      p_j^\circ=\frac1q\left(1+\alpha\sum_{a=1}^{q-1}
                                        z_a(j)g_a(\theta)\right)
                                                                    \tag{IH13}
\]
with \(\alpha>0\) small enough for strict positivity. Each function is real analytic with an arbitrarily wide prescribed finite strip by decreasing \(\rho\). It has infinitely many harmonics. For \(q=2\) there is just one nonconstant sign contrast.

**Theorem IC.** For each fixed \(\tau>0\), with \(L=-\partial_\theta^2\) and \(K=e^{-\tau L}\), the same sensor has
\[
 \boxed{\displaystyle
        -\log\lambda_j(H)=\frac{\tau}{2(1-q^{-2})}j^2
                                        +O(j^{3/2}).}          \tag{IH14}
\]
In particular the coefficient is \(2\tau/3\) for binary letters. The lower estimate on eigenvalues holds with logarithmic half-record length. Section 8 below gives the perturbation consequence.

### A rectangular shell matrix with a linear logarithmic inverse cost

Let \(E_R\) now denote the full real Fourier window of degrees at most \(R\), of dimension \(2R+1\). Put \(h=\lceil R/q\rceil,\ l=R-h\), and write \(l=\sum_{a=1}^{q-1} l_a\) with \(0\le l_a\le h\). Let \(U_a\) consist of cosine degrees \(0,\ldots,l_a-1\) and sine degrees \(1,\ldots,l_a\), with the constant at degree zero and the usual \(\sqrt2\) normalization elsewhere. A zero \(l_a\) gives the zero space. Define
\[
     D_R:\bigoplus_a U_a\longrightarrow E_R\ominus E_h,\qquad
                 (v_a)\longmapsto (P_R-P_h)\sum_a g_a v_a .
\]
Then \(D_R\) is square, invertible, and
\[
                            \|D_R^{-1}\|\le e^{C(1+R)} .        \tag{IH15}
\]
The fixed intervals and alphabet determine \(C\).

Indeed inputs of cosine type map into the sine shell and inputs of sine type into the cosine shell. Up to signs and diagonal normalizations bounded above and below, the two square matrices have entries
\[
           \int_{I_a} x^{h+i}(x^{-j}\pm x^j)\,dx,
              \qquad 0\le i<l.
\]
In the plus case \(0\le j<l_a\), and in the minus case \(1\le j\le l_a\). This uses \(h+1+i>j\) for every multiplication. Write \(y(x)=x+x^{-1}\). The functions \(x^{-j}+x^j\) are monic polynomials in \(y\) of degree \(j>0\) with degree-zero term in the list equal to 2. The functions \((x^{-j}-x^j)/(x^{-1}-x)\) are monic of degree \(j-1\).

For a list of variables grouped by intervals, put \(\Delta(x)=\prod_{i<j}(x_j-x_i)\), and \(\Delta_a\) for the corresponding within-group products. By multilinearity followed by antisymmetrization within each group, the absolute determinant equals, up to one factor 2 per nonempty group in the plus case,
\[
 \begin{split}
   \mathcal J^\pm(h,\mathbf l)=
     \frac{1}{\prod_a l_a!}
     \int_{\prod_a I_a^{l_a}}&
       |\Delta(x)|\prod_a|\Delta_a(x)|
                 \prod_a\prod_{i<j\ {\rm in}\ a}(1-x_i x_j)\\
        &\cdot\prod_a\prod_{i\ {\rm in}\ a}
                   x_i^{h-l_a+1} b_\pm(x_i)\,dx ,
 \qquad
         b_+(x)=1,\quad b_-(x)=x^{-1}-x .                       \tag{IH16}
 \end{split}
\]
To see the absence of cancellation, the row determinant gives the full Vandermonde. Each group determinant gives its Vandermonde in \(y(x)\), with \(y(x_j)-y(x_i)=-(x_j-x_i)(1-x_ix_j)/(x_ix_j)\). Across groups the intervals are ordered. Thus the product has fixed sign before taking absolute values. It is nonzero off a null set. The empty integral is one.

When \(l_a>0\), adding the last variable of group \(a\) to the integral with list \(\mathbf l-\mathbf e_a\) gives
\[
             \mathcal J^\pm(h,\mathbf l)\ge
                  e^{-C(1+R)}\mathcal J^\pm(h,\mathbf l-\mathbf e_a).
                                                                    \tag{IH17}
\]
Indeed the previously present variables of this group acquire factors \(x_i^{-1}\ge1\). All new single powers and factors \(1-x_i x_j\) cost at most \(e^{C(1+R)}\) in reciprocal. The same is true of the factorial ratio. Distances to other groups are bounded below by fixed positive constants. For the product of squared distances to the other variables of the same group use Jensen on the new variable, since
\[
            \inf_{z\in I_a} |I_a|^{-1}
                       \int_{I_a}\log|x-z|\,dx>-\infty .
\]

For a cofactor deleting one row and a column of group \(a\), the same antisymmetrization has one fewer variable in that group. Relative to the consecutive-degree determinant for its smaller list, the row polynomial determinant acquires a factor of modulus at most \(2^l\). This factor is up to sign a coefficient of the monic polynomial with the remaining \(x_i\) as roots, by the elementary cofactor identity for polynomial evaluation. In the column determinant of group \(a\), after removing the common \(b_\pm\) factors, the same identity uses the coefficients of the polynomial with roots \(y(x_i)\) in the indicated polynomial basis. Every coefficient is \(O(e^{Cl})\). In the plus case substitute \(y=2\cos\theta\) and take cosine coefficients. In the minus case multiply by \(\sin\theta\) after substitution and take sine coefficients. The sup norm on \([-2,2]\) is at most \(\prod_i(2+|y(x_i)|)\le e^{Cl}\) because the intervals stay away from zero. The cofactor identity also follows directly by adjoining a final variable to the smaller evaluation matrix and expanding along it. Consequently each cofactor is bounded by \(e^{C(1+R)}\mathcal J^\pm(h,\mathbf l-\mathbf e_a)\) up to the bounded group factors. Equations (IH16)–(IH17), Cramer's rule and the polynomial matrix size prove (IH15).

## 7. Overshoot at fixed extra degree, with no additional waiting tick

The gain in (IH15) permits one marked or blank operation per scale, even at arbitrarily small fixed \(\tau>0\). Fix an integer \(b>0\) to be chosen. For every \(R\) construct \(T_R:E_R\to L^2(\nu)\) such that
\[
 P_R A T_R=1_{E_R},\quad
       \|(1-P_R)A T_R|_{E_{R-b}}\|\le e^{-D R},\qquad
       \log\|T_R\|\le \frac{\tau R^2}{1-q^{-2}}+O(1+R).         \tag{IH18}
\]
Only a strictly smaller interior window needs an accurate high-frequency tail. Here \(D\) is any sufficiently large fixed constant depending on the intervals and the alphabet. Take the interior to be zero when \(R<b\).

First, every finite projection of \(A\) is surjective. The closure of its range contains the constant and is invariant under \(K\) and every \(K M_{g_a}\), by (IH3). Since \(K\) is self-adjoint, that closed space reduces it, including its individual spectral projections. Projecting \(K g_1\) at any positive frequency yields the sine there, as \(m_n^{(1)}>0\). Multiplying the sine at frequency one by \(g_1\) and projecting after heat gives each cosine. At degree one the coefficient is a nonzero multiple of \(m_2^{(1)}\), and through degrees \(n>1\) it is proportional to \(m_{n+1}^{(1)}-m_{n-1}^{(1)}\ne0\). Hence the range is dense. Finite future tests are dense in the domain and their projected span is exactly the finite output window. For any finite list of starting radii take such right inverses with finite tests. Replacing one by \(S^k T_R K^{-k}\) preserves the projection while reducing the full tail by at least the factor \(e^{-k\tau(2R+1)}\), so all the required base errors can be met.

For a larger \(R\), take \(h=\lceil R/q\rceil\) as before and use the previously constructed map at \(m=h+b<R\). Write \(U=A T_m|_{E_h}\), which differs from the inclusion by at most \(e^{-Dm}\). On \(E_h\oplus\bigoplus_a U_a\) put
\[
              B_R(z,(v_a))=U z+\sum_a M_{g_a}U v_a.
\]
The corresponding ideal map with \(U\) the inclusion has \(P_R B_R\) block triangular with new diagonal block \(D_R\) in (IH15). Its inverse norm is at most \(e^{C_1(1+R)}\). The error in \(B_R\) is at most \(C e^{-Dm}\). Fix \(D>3q(C_1+1)\). Then for all sufficiently large \(R\), \(P_R B_R\) remains invertible with inverse norm at most \(2e^{C_1(1+R)}\) and \(B_R\) is uniformly bounded.

Use
\[
  (z,(v_a))=(P_R B_R)^{-1}K^{-1}v,\qquad
  T_Rv=S T_m z+\sum_a B_{z_a/\alpha} T_m v_a .
\]
This has image \(A T_Rv=K B_R(z,(v_a))\) by (IH3). On \(E_{R-b}\) the unretained tail has norm at most
\[
                  C\exp\{C_1(1+R)-\tau((R+1)^2-(R-b)^2)\}.
\]
Choose \(b\) large enough to make the coefficient of \(R\) below \(-D-1\). Then choose the finite range of base cases large enough for all preceding inequalities. This gives the tail bound. The norm recursion is
\[
            \log\|T_R\|\le\tau R^2+C_2(1+R)+\log\|T_m\|.
\]
Since \(m=R/q+O_b(1)\), summing proves (IH18). The number of future positions increases by just one per generation, giving length at most \(\log_q(1+R)+O(1)\).

It follows for all \(j\), by rounding \(2R+1\) upwards, that
\[
               -\log s_j(A)\le \frac{\tau}{4(1-q^{-2})}j^2+O(j).
\]
Adding yields the matching bound of (IH12) up to \(O(n^2)\). Since \(-\log s_j(A)\) is nondecreasing, taking difference quotients of \(F(n)\) over intervals of length \(\lceil\sqrt n\rceil\) gives (IH14). For the upper bound on eigenvalues the finite-record operator has singular values no larger than those of \(A\) before squaring. The lower bound was obtained using only the stated finite length. This proves IC.

The method permits replacing \(dx\) in each moment integral by any fixed finite positive measure supported on \(I_a\) and bounded below by a positive multiple of length there. The determinant comparison uses only bounded sup norms, positivity, and the Jensen lower bound obtained on that length portion.

## 8. Transferring sharp constants through every base point

Here is the sharp version of the line argument of §4. On an arbitrary flat torus write \(K e_k=e^{-\tau Q(k)}e_k\), \(W=V_Q^{-2/d}\), \(V_Q=\operatorname{vol}\{Q\le1\}\), \(b=2/d\), and
\[
                           a=\frac{\tau W}{1-q^{-b}} .
\]
Suppose a single strictly positive planted tuple \(p^\circ\) of \(q\) letters has the following witnesses. On the finite half of length \(L_n=O(\log n)\), its first \(n\) singular values satisfy
\[
              \sum_{j\le n}-\log s_j(A^\circ_{L_n})
                           \le \frac{a}{1+b}n^{1+b}+o(n^{1+b}). \tag{IH19}
\]
The finite operator uses the actual stationary distribution of that half. Then through every other base sensor \(p\), outside a set of real \(\lambda\) of Hausdorff dimension zero, the probability tuples
\[
                        p^\lambda=p+\lambda(p^\circ-\mathbf u)
\]
satisfy
\[
                -\log\lambda_j(H^\lambda)\sim 2a\, j^b .        \tag{IH20}
\]
The same assertion for the \(j\)-th eigenvalue holds on length \(L_{\lceil 2j\rceil}\) if the witnesses are chosen with nondecreasing lengths.

Indeed compress the planted operator to its first \(n\) left singular vectors at this length. The change of domain norm to the uniform product law multiplies its minimum moduli by at worst \(e^{O(L_n)}\) in either direction, by strict positivity. The sum-of-squares proof of (IH10) therefore gives a determinant of selected contrast products with loss
\[
                       \frac{a}{1+b}n^{1+b}+o(n^{1+b})
\]
in its negative logarithm. The same argument over complex roots applies with radii \(\exp(-(\log n)^2)\). The degree is at most \(n L_n\), so the loss is \(O(n(\log n)^3)=o(n^{1+b})\), even in very large fixed dimension. The removed intervals are summable in every positive Hausdorff power **over all integers \(n\)**. In the new law the selected column map has norm \(e^{O(\log n)}\). The full exterior estimate on the new determinant bounds it by this norm to power \(n\) times \(\prod_{j\le n}s_j(A^\lambda_{L_n})\). Thus (IH19) passes to the new sensor with its exact leading coefficient. By (IH11), the cumulative negative logs for the full operator have the matching lower bound. The same lower bound holds for each finite compression.

Use monotonicity of the negative-log sequence and difference quotients at \((1\pm\delta)n\). For finite halves, using a common length at least \(L_{\lceil2n\rceil}\) preserves all upper bounds on cumulative negative logs at the three relevant indices. Sending \(\delta\downarrow0\) proves (IH20). If (IH19) has error \(O(n^{1+b-\sigma})\), \(0<\sigma<b\), and the lower cumulative bound has the same error, the pointwise error here is \(O(j^{b-\sigma/2})\) by using \(\delta=j^{-\sigma/2}\).

On the circle the explicit direction (IH13) satisfies (IH19) with \(L_n=\log_q n+O(1)\) and cumulative error \(O(n^2)\), by §7. Thus the full sharp constant and the \(O(j^{3/2})\) error hold along almost every translate in that fixed direction, through any base tuple. On rectangular tori with \(q=q_0^d\) an integer \(d\)-th power, take the product alphabet of \(d\) copies of (IH13), each with \(q_0\) letters. Separate \(\tau_i>0\) are allowed. The singular values multiply, so the negative log on a product label \((j_1,\ldots,j_d)\) has leading term
\[
                   \frac{\sum_i\tau_i j_i^2}{4(1-q_0^{-2})}
\]
for the conditional operator, uniformly up to \(O(1+\sum_i j_i^{3/2})\). The positive-orthant lattice count cancels the factor \(4\) in the quadratic form and gives the full \(a\) above since \(q_0^{-2}=q^{-2/d}\). For all relevant labels \(j_i=O(n^{1/d})\), the common length \(\log_q n+O(1)\) suffices. This proves (IH19) here with explicit deterministic probes.

For arbitrary \(d,q\ge2\) and oblique forms, [BP14](check-predict.md) supplies a planted tuple almost surely in the stated Gaussian analytic model, after a small affine conversion to strictly positive letters. To check (IH19), use the right inverses in BP14 for the first Laplacian ball containing each \(j\). The radius \(R_j\) satisfies \(R_j=(j/V_Q)^{1/d}+O(1)\) by boundary counting. The inverse at that ball gives
\[
              -\log s_j(A^\circ_{L_n})\le
                    a j^b+O(j^{(2-\delta)/d}+1)
           \quad(j\le n),\qquad L_n=\log_q n+O(1)
\]
for fixed \(0<\delta<1/2\), since all shorter tests embed in the common length isometrically. Summing gives (IH19). Thus even without an explicit formula for such a probe, a **single fixed analytic direction**, chosen once for the comparison, works through every base tuple outside a zero-dimensional exceptional set on its line. This does not require the base tuple to be analytic, or even continuous. The exceptional sets can depend on the base. The transfer only concerns the singular values and their bounded finite-half tests; it does not transfer an arbitrary norm estimate for the full conditional density by determinant interpolation alone.

## 9. One draw for every metric, time and smoother perturbation

There is a complementary strengthening of [BP1–BP4](check-predict.md). It exchanges the order of the sensor and metric quantifiers and permits a broad adversarial choice of further perturbations **after** the draw. It uses the random multiplication argument, not the root covering from §8.

Choose \(1\le\alpha<2\), \(c>0\). Draw \(q-1\) independent real Fourier series \(g_i\) with independent centered normal sine and cosine coefficients of standard deviation \(e^{-c(1+|k|)^\alpha}\) for each nonzero lattice pair, using a fixed Euclidean lattice norm. An independent constant or deterministic mean may be included. Fix in advance any finite-dimensional subspace \(\mathcal P\) of smooth real \((q-1)\)-tuples. Define two classes of further deterministic additions:
\[
 \begin{split}
      \mathcal E_1&=\{\text{real entire periodic functions}\},\\
      \mathcal E_{>\alpha}&=
         \bigcup_{\xi>\alpha,\ b>0}
            \{f:\ |\widehat f(k)|\le C_f e^{-b|k|^\xi}\}.
 \end{split}
\]
Entire periodic functions here are holomorphic on all finite complex strips. Equivalently their Fourier coefficients obey the exponential bound at every linear rate, by moving contours and by summing the Fourier series.

**Theorem IU.** Almost surely, simultaneously for every positive definite flat form \(Q\), every positive sampling time \(\tau\), every \(h\in\mathcal P\) and all \(f_i\in\mathcal E_{>\alpha}\), the tuple \(a_i=g_i+h_i+f_i\) has full reached space. Every probability alphabet of size \(q\) spanning the unit and these \(q-1\) functions satisfies (IH20) with \(W=V_Q^{-2/d}\). It has the inverse witnesses of BP3 for every \(c'>\tau/(1-q^{-2/d})\), with the sharper length \(\log_q n(R)+O(1)\) as in BP14. When \(\alpha=1\), the assertion about full reach, the coefficient and BP3 holds even for all \(f_i\in\mathcal E_1\) at once. For that last assertion only a logarithmic witness length with arbitrarily small fixed relative slack is claimed.

In particular after including a fixed smooth tuple in \(\mathcal P\), one can choose a single analytic direction \(g\) so that **every nonzero scalar multiple** added to that tuple works simultaneously at all metrics and times, also after arbitrary further entire additions. Indeed divide by the nonzero scalar in the span of the marks. The direction here can depend on the finite-dimensional family of base sensors. In §8 it was independent of every base point, with a zero-dimensional exception along the line. The two statements have different quantifiers.

### Complexity of the families used in the proof

Work on a fixed compact family of forms bounded above and away from zero. Bound the coordinates of \(h\) in its finite-dimensional basis by a fixed integer, and restrict the Gaussian series to a fixed \(C^d\)-norm bound, eventually exhausting all realizations. They are almost surely analytic for \(\alpha=1\), entire for \(\alpha>1\), by absolute convergence with a narrower exponent. Only finite orders of derivatives enter. For \(|\widehat f(k)|\le M e^{-b|k|^\xi}\), a net of accuracy \(e^{-H}\) in \(C^d\) has log cardinality
\[
                    O_{b,M,\xi,d}(H^{1+d/\xi}).
\]
Indeed discard frequencies beyond \((2H/b)^{1/\xi}\) and round coefficients at precision \(e^{-2H}\). For \(\xi=1\) and a prescribed large \(b\), the leading bound can be taken \(C_d b^{-d} H^{d+1}\) for sufficiently large \(H\), with the threshold depending on \(M,b\). The \(h\) net has log size \(O_{\mathcal P}(H)\). Thus at \(H=C R^\alpha\), all these net costs together are \(o(R^{d+\alpha})\) for any fixed \(\xi>\alpha\). For \(\alpha=1\) and arbitrary entire additions, make the coefficient of \(R^{d+1}\) as small as desired by taking \(b\) sufficiently large, then exhaust \(M\) through integers. The constants \(C\) in the accuracy exponents below are chosen before \(b\); fixed norm bounds only alter multiplicative constants or the large-\(R\) threshold.

The number of projection pairs \((E_R,F_R)\) of BP4 over \(R\in[j,j+1]\) and the compact set of metrics is polynomial in \(j\). Only \(O(j^d)\) lattice frequencies are involved. Membership of a frequency in a full ellipsoid is a linear inequality in the entries of its positive matrix after dividing by its squared radius. The number of sign choices realized by \(N\) hyperplanes in fixed dimension is polynomial: induct on the dimension, bounding the new regions on adding one hyperplane by the number of regions cut out on that hyperplane. A closed ellipsoid can be slightly enlarged on this finite frequency list to remove ties without changing membership. Count the two families independently. The lattice count error \(O(R^{d-1})\) is uniform over these forms by comparison of their unit boundary thickenings with shells of fixed radial width.

### Simultaneous reachability

We give details of this step since a pointwise generic-rank assertion would not suffice for the continuum of metrics and functions. Use \(a=a_1\) and the flat metric. Put \(u_0=a,\ u_{j+1}=\Gamma_Q(a,u_j)\), and consider the determinant of the gradients of \(u_0,\ldots,u_{d-1}\). In fixed coordinates it suffices to take their differential rows. At each point the determinant is a homogeneous polynomial \(P_Q\) of degree \(D=d(d+1)/2\) in the derivatives of \(a\) of orders one through \(d\). It is not identically zero for any positive form. Indeed in metric-orthonormal coordinates use the jet of a quadratic with nonzero linear components \(v_i\) and distinct nonzero Hessian eigenvalues \(\lambda_i\). The successive differentials there have entries \(2^j\lambda_i^j v_i\) by direct differentiation. The resulting Vandermonde is nonzero. Thus \(\max_{\|v\|=1}|P_Q(v)|\) has a positive minimum on the compact set of forms.

On the grid \(2\pi j/R\) modulo \(2\pi\) in each coordinate, for integer \(R\), the covariance matrix of the joint derivative jets of \(g_1\) is bounded below by \(e^{-C R^\alpha} I\). To see this, for real coefficients \(b_{x,\gamma}\) of derivatives, \(1\le|\gamma|\le d\), the variance is a fixed normalization times
\[
     \sum_{k\ne0} e^{-2c(1+|k|)^\alpha}
           \left|\sum_\gamma (ik)^\gamma
                     \sum_x b_{x,\gamma}e^{ik\cdot x}\right|^2 .
\]
Group by residues \(z\in\{0,\ldots,R-1\}^d\) and retain the lifts \(k=z+R l\) with \(l\in\{1,\ldots,d+1\}^d\). The polynomial in \(l+z/R\) has coordinate degrees at most \(d\). Its evaluations on that translated tensor grid control the Euclidean coefficient norm uniformly, by injectivity of polynomial interpolation and compactness of \(z/R\) in the unit cube. The coefficients acquire the factors \(R^{|\gamma|}\ge1\). Parseval on the finite grid proves the claim. The same bound holds on any subset of its points.

Take any fixed nonempty open patch. There are at least \(c_0R^d\) grid points inside it for large \(R\). The Gaussian jet array there is a sum of an independent remainder and independent sitewise isotropic Gaussian vectors of standard deviation \(\sigma_R=e^{-C_1R^\alpha}\), by the covariance bound. Conditional on the remainder and on all but the direction maximizing \(|P_Q|\) in each such vector, the polynomial at each site has leading coefficient of modulus at least \(c'\sigma_R^D\) in its remaining standard normal. A one-variable polynomial with leading coefficient \(c_2\ne0\) has sublevel set of height \(s\) contained in at most \(D\) real sections of disks of radius \((s/|c_2|)^{1/D}\), by factorization. Hence for any fixed allowed deterministic shifts the probability of the determinant being below \(e^{-C_2R^\alpha}\) at **every** one of those points is at most
\[
                               e^{-c_3 R^{d+\alpha}}
\]
for \(C_2\) large enough, independent of the shifts. A net of accuracy \(e^{-2C_2R^\alpha}\) for both the shifts and the metric suffices to detect any identically zero determinant on the patch: the polynomial is uniformly Lipschitz on bounded jets and compact forms. The preceding net estimates make this failure summable. Take countable patch and compact-form exhaustions and, for the faster-than-\(\alpha\) tail, rational \(\xi>\alpha,b>0\) and integer \(M\). For the entire class at \(\alpha=1\), choose a large enough linear decay rate at each patch and form comparison as described above. Thus the rank locus is dense, simultaneously, including for nonanalytic smooth base shifts.

The lifted \(a\) also has no Euclidean isometries beyond lattice translations, for every allowed shift. Here is a proof keeping the same order of quantifiers. On a frequency shell \(R\le|k|\le C_4 R\), the Gaussian standard deviations are at least \(e^{-C_5 R^\alpha}\). For a prescribed large \(H=C_6 R^\alpha\), all further smoother additions have coefficients \(o(e^{-2H})\) there, eventually for each such function. Only the finite-dimensional shifts need a net, of accuracy \(e^{-2H}\) with at most \(e^{C_7 H}\) points. On bounded coefficients the following failure tests can therefore be checked at threshold \(e^{-H}\) on this net.

* Almost surely at most a fixed number of frequency pairs in each sufficiently large shell can have vanishing coefficients. For \(m\) prescribed distinct nonopposite frequency representatives the chance at a fixed net point that all moduli are below \(e^{-H}\) is at most \(e^{-c m H}\) with absolute \(c>0\), choosing \(C_6\) large relative to \(C_5\). This follows from one Gaussian coordinate per pair. Take \(m\) larger than \(2C_7/c\) and sum over the polynomial number of lists on each shell. In particular the nonzero frequencies generate the entire lattice: for each standard direction take two adjacent interior shell points with nonzero coefficients. Thus the exact period group is \(2\pi\mathbb Z^d\).
* A preserving isometry normalizes this period group, so its linear part induces an integral invertible matrix on the dual lattice. For each such matrix \(U\ne\pm I\), fix a lattice direction with \(Uk\notin\{k,-k\}\), and take \(m\) high multiples with disjoint pairs of Fourier representatives for \(k,Uk\), in a shell with \(C_4\) large enough depending on \(U\). Preservation forces \(|\widehat a(k)|^2-|\widehat a(Uk)|^2=0\). At each pair condition on all but one real Gaussian coordinate of the first mode. The resulting polynomial has degree two and leading coefficient of size at least \(c'e^{-2C_5R^\alpha}\). The same sublevel estimate, with \(C_6\) large and then \(m\) large, excludes all the equalities simultaneously. Countably many \(U\)'s suffice.
* For \(U=-I\) with any translation, one must have \(\operatorname{Im}(\widehat a(2k)\overline{\widehat a(k)}^2)=0\). Select \(m\) disjoint such pairs in a shell. The cubic polynomial in each Gaussian block has a homogeneous coefficient bounded below by \(c'e^{-3C_5R^\alpha}\), independent of the shift. Equivalence of norms for homogeneous cubics in a fixed number of variables gives a direction of comparable leading coefficient. The identical net and small-ball argument excludes all these equalities.

For these tests one chooses \(C_6\) for the fixed shell ratio, then \(m\) for the fixed finite-dimensional parameter family, and uses Borel–Cantelli. The bounds for polynomial variations on the net are applicable on the fixed norm exhaustion. A smoother addition has negligible coefficients on all sufficiently high shells, so it does not need to be specified before the draw. This proves the simultaneous assertion about symmetries.

Apply [the full-rank quotient theorem Q](quotient.md) to the observed span: the lifted symmetry group is the deck group and the rank patch is dense. Hence the closed reached space is full. The strict half-record span is also dense. Indeed if \(V\) is its closure, (IH3) makes it invariant under \(K\) and \(K M_{a_i}\). Since \(K\) is self-adjoint, \(V\) reduces it. Its injectivity implies \(M_{a_i}V\subset V\), by orthogonal projection onto \(V^\perp\). Thus \(V\) contains the full reached span. This argument avoids time-zero measurements. If one of the other contrasts were linearly redundant, the quantified multiplication estimate below would fail near the full alphabet ratio; the family permits use of the entire \(q\)-letter span.

### Simultaneous expansion of the annulus

As in BP4 let \(E_R\) be the inner space of Fourier radius \(\theta_R R\) and \(F_R\) the outer shell through \(\kappa_R R\) above that inner radius. The map to be bounded below is \(w\mapsto(P_{E_R}(a_i w))_{i<q}\). First take fixed \(0<\theta<1<\kappa<q^{1/d}\theta\) in place of \(\theta_R,\kappa_R\). For the stronger length estimate take
\[
       \theta_R=1-R^{-\delta},\qquad
       \kappa_R=q^{1/d}(1-2R^{-\delta})
\]
with \(0<\delta<1\) so small that
\[
       \alpha+2\delta<2,\qquad
              (\alpha+\delta)(1+d/\xi)<d+\alpha .
\]
This is possible for each \(\xi>\alpha\). In the fixed-ratio case take \(\delta=0\) in the estimates that follow, with the linear-rate entire class allowed when \(\alpha=1\).

For fixed unit real \(w\in F_R\), the \(m=(q-1)\dim E_R\) output coordinates have Gaussian covariance at least \(e^{-C R^\alpha}I\), using [the product bound BP5](check-predict.md). In fact \(wv_i\) has Fourier radius \(O(R)\) and zero mean for \(v_i\in E_R\), and \(\|wv_i\|_2\ge e^{-C R}\|v_i\|_2\). The latter deterministic inequality follows by multiplying by characters to obtain polynomials of coordinate degrees \(O(R)\) and applying multiplicativity of the Mahler measure and the coefficient bounds in BP5. The Gaussian variances on that finite window have the stated lower rate. Therefore the probability for the output norm to be below \(2t_R\) is at most \((C t_R e^{C R^\alpha})^m\), for any fixed deterministic shifts.

Set \(t_R=e^{-C_8R^{\alpha+\delta}}\). For \(n=\dim F_R\), the difference \(m-n\) is at least \(c R^{d-\delta}\), uniformly over the compact family, by the preceding lattice count. Use a \(t_R/(C R)\)-net of the input unit sphere with size at most \((C'R/t_R)^n\), on the event the operator norm is at most \(R\), automatically true eventually on each bounded family. The probability of failure of the singular value lower bound \(t_R/2\) is then at most
\[
        \exp\left\{-C_8(m-n)R^{\alpha+\delta}
                    +O(R^{d+\alpha})+O(R^d\log R)\right\}
                             \le e^{-c_9R^{d+\alpha}}
\]
for \(C_8\) sufficiently large. Here the norm cutoff is included in the failure event. Approximate the shifts in supremum norm at accuracy \(e^{-2C_8R^{\alpha+\delta}}\), with the cardinality estimates of §9, and count the polynomially many ellipsoid pairs on each unit interval of radii. Use the right endpoint of that interval to choose the common small threshold. The extra union costs are absorbed by the strict condition on \(\delta\), or for the unrestricted entire class with \(\alpha=1,\delta=0\) by taking the linear-rate norm on a sufficiently wide strip. This proves the annulus estimate simultaneously as stated. Use countably many norm and compact-form exhaustions and rational slack choices. For \(\mathcal E_{>\alpha}\) take a countable rational choice with \(\xi\) decreased slightly from the available exponent.

### Word inversion and the asymptotics

Now use the frequency-only buffer construction of [BP6–BP8](check-predict.md). The bounds there on the right inverse of the compressed multiplication and on the old tail after insertion of its right-hand heat factor have their linear remainder replaced by \(O(R^{\alpha+\delta})\). More explicitly at radius \(R\), writing \(U_R=A G_R\) for the prepared column map, require
\[
        P_R U_R=I,\qquad
        \|(1-P_R)U_R K\|\le e^{-\tau R^2+C_{10}R^{\alpha+\delta}} .
\]
A finite starting range of projections can be initialized by dense finite-word preparation and exact inversion of the finite projection. On the inner space the error of \(U_R\) from inclusion has exponent at most
\(-\tau(1-\theta_R^2)R^2+C_{10}R^{\alpha+\delta}\).
Its negative term is of order \(R^{2-\delta}\) or of order \(R^2\) for the fixed ratio, beating the inverse cost. Hence the perturbed inner-plus-marked map
\[
              (v_i)\longmapsto U_Rv_0+\sum_{i<q}a_i U_R v_i,
                      \qquad i=1,\ldots,q-1\text{ in the sum},
\]
has a right inverse after projection to radius \(\kappa_R R\) of norm \(e^{O(R^{\alpha+\delta})}\). Prepending one letter or blank and inserting the inverse heat on the finite target space proves the induction by (IH3). The remainder constant is chosen larger than the fixed multiplication-inverse constant divided by a uniform lower bound for \(\kappa_R^{\alpha+\delta}\), before enlarging the initial radius. Constants from any fixed spanning transformation between the observed tests and the contrasts cost only a fixed factor per generation.

For the fixed ratio the sum of squared radii is bounded by \(R^2/(1-\kappa^{-2})\). Taking a countable sequence of \(\kappa\)'s up to \(q^{1/d}\) gives BP3. For the variable ratio the sum is
\(R^2/(1-q^{-2/d})+O(R^{2-\delta})\), by subtracting these estimates at successive radii and summing the errors geometrically. The cost from \(O(R^{\alpha+\delta})\) terms is smaller. Since the sum of inverse \(\delta\)-powers of successive radii is bounded, the number of positions is \(\log_q n(R)+O(1)\) as in BP14. The min-max test and (IH11) give (IH20).

Every preceding estimate took the continuum of metrics into account before passing to the realization of the Gaussian coefficients. The transfer after those choices is deterministic for every positive \(\tau\). The argument yields one probability-one event for all of the indicated additions, including ones chosen using the realized coefficients. In the case \(\alpha>1\) the planted directions are themselves entire periodic functions. This supplies exact sharp examples in the topology of uniform convergence on compact substrips of the whole complex domain.

## 10. A robust cubic-cost lower bound for a single marker

A different argument gives the topological result for all finite alphabets, including a single binary sensor in arbitrary dimension. Write \(\mathcal K\) for any compact set of pairs \((Q,\tau)\) of positive definite forms and positive times on the \(d\)-torus. In each of the spaces of strictly interior probability tuples of class \(C^k\), \(C^\infty\), analytic on a fixed finite polystrip with the topology of smaller closed strips, or entire periodic with compact-substrip topology, there is an **open dense** set on which, uniformly over \(\mathcal K\),
\[
                    \lambda_j(H)\ge e^{-C j^{3/d}}
                                                \quad(j\ge1).   \tag{IH21}
\]
The constant may depend on the tuple and \(\mathcal K\). One can use finite word witnesses of length \(O(j^{1/d})\). All spaces use real values on the real torus. For a finite polystrip one may equally use continuity on its closure with the uniform norm. Trigonometric polynomials are dense in the stated topologies by convolution in the real directions.

### Making one multiplier fill the boundary shell

Fix a polynomial tuple and any neighborhood of it. Choose a nonconstant letter contrast using only two letters, say their difference, and denote its conditional mean by \(g_0\). This is a scalar polynomial which may itself be constant. Write \(|k|_Q=\sqrt{Q(k)}\), and \(E_R,P_R\) for the full Fourier ball and its orthogonal projection at radius \(R\) in this norm. We will perturb the contrast to
\[
        g_*=g_0+\sum_{i=1}^d \alpha_i
                        (e^{iN x_i}+e^{-iN x_i}),\qquad
         \alpha_i=\alpha_1 L^{1-i},\quad L>1 .                  \tag{IH22}
\]
The notation \(i\) in the exponents denotes the imaginary unit when used as a multiplier of the real phase. This is a real perturbation, implemented by opposite half changes to the two letter probabilities. Choose \(N,L\) first and then \(\alpha_1>0\) arbitrarily small, so the tuple stays in the neighborhood and is strictly positive.

For every sufficiently large integer \(R\) we claim that the map
\[
              (z,v)\longmapsto P_R(z+g_* v),\qquad z,v\in E_{R-2},
                                                                    \tag{IH23}
\]
has a right inverse of norm bounded independently of \(R\) and of \((Q,\tau)\in\mathcal K\). Only the amplitude and prescribed family enter this bound. Work with complex characters for convenience. For a shell label \(k\), \(R-2<|k|_Q\le R\), define the signed directional increments
\[
                  d_k(w)=\frac{k^{\mathsf T}Qw}{|k|_Q},
               \qquad D_i(k)=\max_{1\le j\le i}|d_k(N e_j)|,
                    \qquad D_0(k)=0 .
\]
Here \(e_i\) are the lattice unit vectors. Uniform positive definiteness gives \(D_d(k)\ge cN\). Choose any \(i=i(k)\) with
\[
                   D_i(k)-D_{i-1}(k)\ge cN/d .
\]
Orient \(w(k)=\pm N e_i\) so \(d_k(w(k))=D_i(k)\). The shift chosen in this way exceeds **all earlier shifts** in outward velocity by at least \(cN/d\). This is the reason for ordering the coefficients by decreasing magnitude. It requires no unique maximizer of the velocities.

Assign \(e^{i k\cdot x}\) to the input character \(e^{i(k-w(k))\cdot x}/\alpha_i\). For each fixed orientation this is an isometry times \(1/\alpha_i\) on its selected coordinates. The sum of these maps over the \(2d\) choices therefore has bounded norm, without assuming injectivity across orientations. Choose \(N\) so that \(cN/d\) exceeds 10 plus the largest \(|\cdot|_Q\) of any original polynomial frequency over all forms in \(\mathcal K\). Uniformly on the shell, for each shift in these finite lists,
\[
                    |k+z|_Q=|k|_Q+d_k(z)+O_{\mathcal K,N,g_0}(1/R).
\]
The assigned input belongs to \(E_{R-2}\). After multiplication all background shifts, all earlier shifts in either orientation, and the opposite orientation of the selected shift also lie in \(E_{R-2}\). The chosen term returns exactly the target character. Each remaining shift has coefficient at most \(1/L\) relative to the selected one. Thus the map from the proposed shell coefficients back to the shell after multiplication has distance at most \(4d^2/L\) from the identity in operator norm: sum the norms of the restricted translations for each pair of orientations. Take \(L>16d^2\). Invert this shell map and use the direct \(z\) input to cancel the unwanted low part and write the requested low output. This proves (IH23) even if some chosen input indices had initially seemed to coincide. The constructed shell inverse itself excludes any obstructive collision. Real parts supply a real inverse.

### Heat induction and openness

The inverse bound in (IH23) is uniform under sufficiently small \(C^0\) perturbations of \(g_*\) by the operator-norm bound for multiplication and a Neumann series. Keep such a neighborhood. Given a right inverse \(T_{R-1}\) of \(P_{R-1}A\) with
\[
       \|(A T_{R-1}-I)|_{E_{R-2}}\|\le\varepsilon ,
\]
replace both inclusions in (IH23) by \(A T_{R-1}|_{E_{R-2}}\). For a sufficiently small fixed \(\varepsilon\), the projected inverse remains bounded by twice its previous bound. Its unprojected map has bounded norm. Prepend a single blank or the selected letter contrast and precompose the parameter by \(K^{-1}\) on \(E_R\), exactly as in §7. This gives
\[
 \begin{split}
            P_R A T_R&=I,\qquad
             \log\|T_R\|\le\log\|T_{R-1}\|+\tau R^2+C,\\
        \|(A T_R-I)|_{E_{R-1}}\|
                    &\le C e^{-\tau(R^2-(R-1)^2)} .
 \end{split}                                                       \tag{IH24}
\]
Only the gap from the inner radius to the exterior of the larger ball is used. The heat eigenvalues within any shell can be arbitrarily close or repeated. Thus the induction closes beyond a fixed initial radius for the whole neighborhood and compact set.

To initialize, choose a further arbitrarily small entire perturbation of the polynomial tuple within this neighborhood so the word space is full simultaneously at all the selected forms and times. This is available by the reachability argument of §9 with \(\alpha>1\), including all polynomial base tuples. For instance use the perturbed functions in the uniformly centered contrast coordinates of (IH8), with a common nonzero scalar as small as required. At each comparison point prepare a finite orthonormal Fourier basis through a fixed common bounding cube containing every initial ball, to an arbitrarily small norm error by finite cylinder columns. Each selected column varies continuously in the uniform sensor norm and the parameters, by the finite word formula and continuity of the heat operator at strictly positive times. Approximate inclusion on the common cube remains valid locally, so restriction to any of the initial balls and inversion of the finite compression gives the required exact projection with error less than \(\varepsilon\). A finite cover of \(\mathcal K\) provides one sensor neighborhood with uniform starting length and bounded test norms. This proves the needed openness without imposing reachability on an open family as an extra hypothesis.

The recursion sums to \(O(R^3)\) in log norm. Since the window rank is comparable to \(R^d\), uniformly on the compact comparison family, (IH21) follows. Such a neighborhood was constructed inside every prescribed open neighborhood, proving open density.

## 11. Topological intermittency of the spectral exponent

In the same spaces, there is a residual class of tuples on which for **every** positive definite flat form and positive time one has
\[
 \boxed{\displaystyle
   \liminf_{j\to\infty}
          \frac{\log(-\log\lambda_j(H))}{\log j}=\frac2d,\qquad
   \limsup_{j\to\infty}
          \frac{\log(-\log\lambda_j(H))}{\log j}=\frac3d .}      \tag{IH25}
\]
The sharp regular-asymptotic coefficient is attained along a subsequence, in the sense that
\[
                  -j^{-2/d}\log\lambda_j(H)
                                  \longrightarrow
                         \frac{2\tau V_Q^{-2/d}}{1-q^{-2/d}} .   \tag{IH26}
\]
These statements concern the indicated liminf of the **logarithmic power** and existence of a coefficient subsequence. A universal pointwise bound on the optimal coefficient for irregular spectra does not follow from (IH11).

### Continuity despite measuring infinite histories

For each \(j\), \(\lambda_j(H)\) is jointly continuous in the uniform sensor topology on strictly interior tuples and in the flat form and positive time. To prove this, compare the full \(AA^*\) with the operator obtained from its first \(m\) letters. The latter is a finite sum
\[
                      \sum_{|w|=m}\nu[w]\rho_w\otimes\rho_w,
\]
where \(\rho_w\) is the density of the current hidden point conditional on the given word, obtained by normalizing \(K M_{w_1}\cdots K M_{w_m}1\). These densities are uniformly bounded above and away from zero by the heat kernel bounds, locally uniformly in the comparison parameters.

The change of \(\rho_w\) under arbitrary further continuation is \(O(\theta^m)\) in supremum norm for some \(\theta<1\). Indeed let the kernel density be between \(c_0>0\) and \(C_0\). In taking the ratio of the two images of positive functions \(F,G\) under \(K M_i\), each new value is an average of \(F/G\). The averaging probabilities all dominate the same measure of mass \(c_0/C_0\), namely this multiple of the normalized \(p_i G\) law. Thus oscillation contracts by at least the common factor \(1-c_0/C_0<1\) at each letter. Start with the normalized continuation density against the constant one, with ratios bounded above and away from zero. Renormalizing the two images gives the asserted bound. Consequently the finite sums converge uniformly locally in trace norm by grouping all longer words by their initial \(m\)-word and estimating their rank-one differences. Their limit is \(AA^*\) by density of cylinder functions. Finite sums are continuous, hence so are the eigenvalues.

### Dense witnesses for the two subsequences

On polynomial tuples a uniform upper bound \(\lambda_j(H)\le C e^{-c j^{3/d}}\) on each compact comparison family follows from [the finite-support analysis](predict.md). The elementary estimate suffices here. Each likelihood multiplication changes a frequency by at most a fixed amount \(D\ge1\) in ordinary Euclidean norm. In the normalized Fourier recurrence for a conditional word column, follow the first \(\lfloor |k|/(2D)\rfloor\) steps from a large target \(k\). Pad shorter words on the right by blanks. All visited frequencies during these steps have size at least \(|k|/2\), hence each contributes at most \(e^{-c|k|^2}\) from heat. The sum of absolute Fourier coefficients of each letter is bounded, and the normalizing probability per prepended letter has a fixed lower bound by positivity and stationarity. The rest of the normalized column has all Fourier coefficients of modulus at most one, being a probability density. Thus the uniform column bound is \(C e^{-c'|k|^3}\). Passing to the infinite histories by the preceding argument and summing the squared Fourier tail gives the claimed upper bound by approximation of \(A\) with a map into a frequency ball. This proof allows missing frequencies and a finite-rank observation.

Dense witnesses for (IH26) come from the entire probes of §9 added at arbitrarily small nonzero amplitude to any polynomial tuple. For a fixed such tuple, (IH20) is uniform over each compact family of positive forms and times. Indeed all projection-pair and initial estimates used in the BP3 proof can be taken uniformly there. Use the common initial cube and finite covering argument of §10 for the finitely many initial windows, making the preparation error sufficiently small also after allowing the bounded range of initial inverse heat factors. The successive inequalities then have uniform constants. Weyl lattice counting, the section norm bound and the iteration in (IH11) are uniform on the same compact family. For each fixed slack in the coefficient the iteration needs only finitely many terms. The difference quotient argument is therefore also uniform.

For every compact comparison family in a countable exhaustion, positive integer \(l\) and starting index \(J\ge2\), each of the following defines an open dense condition:

1. Some \(j\ge J\) has the left side of (IH26) within \(1/l\) of the right side simultaneously on the compact family.
2. Some \(j\ge J\) satisfies \(\lambda_j(H)<e^{-j^{3/d-1/l}}\) throughout that family.

Openness follows from joint continuity, compactness and the strict inequalities, with positivity required for the first logarithm. Density follows from the two witnesses. Intersect these conditions, and also the open dense sets in (IH21) for the exhausting compact families. The universal upper bound (IH2) and the eventual lower bound (IH21) give the opposite inequalities in (IH25). This proves (IH25)–(IH26).

Thus almost every translate along a suitable probe can have one sharp power, while a topologically residual set oscillates between two different powers. In particular the exceptional set in a line theorem cannot be ignored when the question is about Baire genericity. For (IH25) the smaller power still determines the dimension of the prescribed flat model and certifies minimality among smooth heat sources via (IH2).

## 12. A deterministic circle test for finite versus infinite Fourier support

There is a qualitative inverse on the circle which does not need genericity. Take any finite tuple of continuous likelihoods, at least one nonconstant, with the ordinary heat operator at one fixed time. Remove zero letters. Normalize by dividing out the common periods: if the nonzero Fourier frequencies of all letters have greatest common divisor \(p\), write the angle as \(y=p\theta\), so the heat time becomes \(\tau'=p^2\tau\). Work in this primitive coordinate below. Put \(b=1\) if the tuple has a common center of reflection and \(b=2\) otherwise. In the former case translate the angle to that center.

**Theorem IF.** For the intrinsic strict past–future eigenvalues,
\[
 \lim_{j\to\infty}\frac{-\log\lambda_j(H)}{j^3}
       =
   \begin{cases}
      \displaystyle\frac{2\tau'}{3m b^3},
                    &\text{all letters have finite Fourier support,
                     with maximum degree }m,\\
      0,             &\text{some letter has infinite Fourier support}.
   \end{cases}                                                     \tag{IH27}
\]
The first case has remainder \(O(j^2)\) in the unnormalized exponent. In the second case one cannot assume the boundary multiplication matrix has arbitrarily high rank: a rational generating function of the positive Fourier coefficients is an exact obstruction to that step. Section 13 shows that even in this case the negative log is \(O(j^{5/2})\) if an infinite-support letter has such a rational generating function.

### The exact reached sector in one dimension

The range closure of \(A\) contains \(1\) and reduces the heat step and each multiplier by the argument of §9. Its orthogonal projection \(P\) commutes with both. The distribution kernel of a bounded operator commuting with the circle heat step is
\[
                         F(x-y)+G(x+y) .
\]
Indeed its Fourier matrix vanishes outside the two diagonals of equal absolute frequency, and \(F,G\) have bounded Fourier coefficients. The kernel vanishes on any open rectangle where the mark tuples have disjoint ranges: apply a continuous function of the multipliers equal to one on one range and zero on the other, first shrinking the rectangle if necessary. At any \(u=x-y\) that is not a common period, some pair with this difference has different tuple values. In the local coordinates \(u=x-y,\ v=x+y\), differentiation of \(F(u)+G(v)=0\) on this open patch shows \(F'\) vanishes near \(u\). Similarly \(G'\) is supported on the common reflection parameters \(v\). Primitivity leaves only period zero and at most one reflection parameter. The complement of at most one point of the circle is connected, so each distribution is constant there. The constants sum to zero by testing where the tuples differ. Each remaining point-supported distribution is a multiple of the point mass, since the higher derivatives have unbounded Fourier coefficients. Hence \(P\) is the identity in the absence of reflection; when reflection is present it is a linear combination of the identity and reflection, fixes constants and has even range, so is the projection onto the even subspace. This argument requires continuity, without a rank assumption on derivatives. Denote the corresponding Fourier windows through radius \(R\) again by \(E_R,P_R\). They have dimension \(bR+1\).

### A fixed-width induction

Suppose that for some fixed positive integer \(h\) and some available multiplier \(g\), one can map into the shell \(E_{M+h}\ominus E_M\) by multiplying and projecting from \(E_M\), with a right inverse of norm bounded uniformly for large integers \(M\). Then
\[
           -\log\lambda_j(H)
                    \le\frac{2\tau'}{3h}(j/b)^3+O_h(j^2).      \tag{IH28}
\]
Indeed the blank and multiplier map onto the full next window with bounded inverse norm by triangular correction. Use the induction of (IH6)–(IH7), now with only one tick per step and a sufficiently small constant tolerance on the full tail. Its new tail is \(O_h(e^{-\tau'(2(M+h)+1)})\), hence meets that tolerance for large \(M\). Initialize a finite range of radii by the exact reached sector, using the same finite preparation and extra initial heat powers as in §7. The log inverse norm increases by at most \(\tau'(M+h)^2+O_h(1)\) per step. Summing and using (IH1) gives (IH28).

If the tuple is finite-band, choose a letter with top frequency \(m\) and use \(h=m\). Feed the positive shell \(M+i,\ 1\le i\le m\), from the parent \(M+i-m\) and use the negative counterparts in the full sector. In the even case take the same cosine labels. The matrices are triangular with nonzero diagonal from the extreme Fourier coefficient, uniformly for large \(M\). Conversely in the normalized recurrence of §11 a target frequency \(k\) stays at size at least \(|k|-mr\) after \(r\) multiplications. Following through \(\lceil |k|/m\rceil\) steps gives total heat cost at least \(\tau'|k|^3/(3m)-O(k^2)\) and at most exponential-in-length loss from coefficients and normalization. The tail projection estimate proves the other bound, including the stated remainder.

If an infinite-support letter has nonrational positive-frequency series \(\sum_{j\ge1}g_j z^j\), then for every \(h\) the \(h\) rows of \((g_{i+l})_{1\le i\le h,\ l\ge0}\) are independent. Any linear dependence would yield a constant-coefficient recurrence, hence rationality by multiplying the series by the associated polynomial. Choose \(h\) independent columns at fixed offsets \(l\) and feed the shell from \(M-l\). The cross entries from negative labels in the full-sector proof, or the extra summands in the cosine product, tend to zero as \(M\to\infty\) by Fourier decay. The limiting blocks are the invertible selected matrix and, when needed, its conjugate. Apply (IH28) for each \(h\) and let \(h\to\infty\). This proves the nonrational part of (IH27).

## 13. Beating the cubic cost for rational tails

We complete IF for a nonpolynomial letter \(g\) with rational positive-frequency series. Write \(g_j\) for its Fourier coefficients, \(g_{-j}=\overline{g_j}\). By partial fractions there is a finite exponential polynomial
\[
             P(j)=\sum_{\lambda}\sum_{a=0}^{s_\lambda-1}
                                 c_{\lambda,a}j^a\lambda^j
\]
with distinct nonzero \(|\lambda|<1\) and \(c_{\lambda,s_\lambda-1}\ne0\), such that \(g_j=P(j)\) for all sufficiently large positive \(j\). Indeed the series is analytic in the unit disk, and poles on its boundary are excluded by \(g_j\to0\): a nonzero leading finite sum of distinct unit phases has strictly positive limiting mean square. The list is nonempty. Set \(e_j=g_j-P(j)\) for **all** integer \(j\), using the displayed extension of \(P\). If the largest nonzero discrepancy occurs at zero, subtract \(e_0\) times the identity from multiplication when acting on the positive input below. This is a linear combination with a blank, and its conjugate can be used for the negative input. Thus take \(e_0=0\) in that case. The largest remaining discrepancy index
\[
                  n_0=\max\{j:e_j\ne0\}
\]
exists and is nonzero. Indeed \(P(-j)\) cannot tend to zero as \(j\to\infty\), by the same leading phase argument. Put \(h_0=\max(n_0,0)\). For a reflection sector the coefficients are real after centering, and the same calculations can still be complexified.

### A finite set of initial high vectors

Use a large integer \(M\) and split the frequency space at degree \(M\). The upper indices on the positive side are \(M+j,\ j\ge1\); the negative side has \(-M-j\) in the full sector. In the reflection sector use one copy of the positive labels in the normalized cosine basis. Write \(Q_M=1-P_M\) and \(G=M_g\). In normalized upper coordinates the heat multiplied by \(e^{\tau' M^2}\) is the diagonal contraction
\[
                    D_j=e^{-\tau'(2 M j+j^2)},\qquad j\ge1 .
\]
The map \(Q_M G P_M\) admits a uniformly bounded right inverse onto the fixed finite span
\[
          \mathcal V=\operatorname{span}
             \{j^a\lambda^j:0\le a<s_\lambda\}
                  +\operatorname{span}\{\mathbf e_i:1\le i\le h_0\}
\]
on the positive side, and its conjugate on the negative side, independently. Here \(\mathbf e_i\) denotes an upper-coordinate unit vector.

To verify this, the projections from \(M-l\) with fixed \(l\ge0\) give \(g_{j+l}\) on positive outputs. For \(l\ge h_0\) these are shifts of \(P\), spanning the whole exponential-polynomial part. In fact on each root the shift minus that root lowers polynomial degree by one, and the annihilating polynomial of the shifts of \(P\) has degree exactly \(\sum_\lambda s_\lambda\), by the nonzero leading coefficients and distinct roots. The lower \(l\)'s then add the \(h_0\) unit directions by the triangular discrepancies with leading entry \(e_{h_0}\) when \(h_0>0\). Choose a fixed finite list of columns spanning these vectors. Their terms on the opposite side have coefficients \(g_{-2M-j+l}\), in the conjugate exponential-polynomial part with norm tending to zero. In the even basis the extra term is \(g_{2M+j-l}\) and lies in the same span with vanishing norm. This proves the uniform inverse by finite-dimensional perturbation. The constant adjustment at \(n_0=0\) before defining the final \(n_0\) does not affect any of these crossings.

### Building a cubic number of independent columns in a linear number of steps

We give a stronger bound than needed above, namely
\[
                         -\log\lambda_j(H)=O(j^{7/3}) .         \tag{IH29}
\]
On the positive upper copy write \(E_{jk}=e_{j-k}\). If the zero discrepancy was removed, use the adjusted scalar in the indicated application of \(G\). Although \(E\) need not be bounded on arbitrary inputs, \(E D\) is bounded uniformly for all large \(M\): there are at most \(k+h_0\) nonzero entries in column \(k\), of size at most \(C e^{Ck}\) before multiplication by \(D_k\). For every vector \(w\) supported on that copy, the difference
\[
                      Q_M G D w - E D w
\]
belongs to the finite crossing span on the two copies with norm at most \(C\|w\|\). Here \(D\) acts on the upper coordinates and \(EDw\) is extended by zero on the other copy. On the same side this is the convolution with \(P(j-k)\), a finite exponential polynomial in \(j\), and on the opposite side it uses the distant Fourier tail only, again in that finite span. In the cosine sector add the distant summand \(g_{2M+j+k}\), with exactly the same conclusion. The uniform bound follows either from the preceding \(ED\) bound or from expansion of the exponential polynomials against \(D w\). Conjugation handles negative inputs.

Thus with ideal operations consisting of crossing from the low space, retaining only the high part after each blank or multiplication, and multiplying by \(D\) there, we can generate any \(D v\) in the crossing span and then apply \(D E\) repeatedly to such heat-smoothed vectors. Each correction is a fresh linear combination of the initial high vectors. On inputs of the form \(D w\) its coefficient norm is at most \(C\|w\|\). In particular a chain of \(O(r)\) such operations starting with a fixed \(D v\) has all intermediate vectors represented as \(D w\) with \(\|w\|\le C^{O(r)}\).

Fix one root \(\lambda\) and \(v_j=\lambda^j\). Let \(r\) grow and take every
\[
     2r\le n<3r,\qquad
     m=\frac{r(r-1)}2,\ \frac{r(r-1)}2+1,\ldots,
                      \frac{r(r-1)}2+r(r-1).
\]
For each pair choose integers \(a_i\ge1\), \(0\le i<r\), with
\(\sum_i a_i=n,\ \sum_i i a_i=m\). This is possible since after placing the first \(r\) units, the remaining \(n-r\) positions can each contribute any integer in \([0,r-1]\) to the weighted sum. Use the \(H=r(r(r-1)+1)\) columns
\[
       D^{a_0} E D^{a_1} E\cdots E D^{a_{r-1}} v.                \tag{IH30}
\]
Each uses at most \(3r\) ideal operations. For \(j>r h_0\) the term taking the first possible input at every convolution has value
\[
  Z_{j,n,m}= e_{n_0}^{r-1}\lambda^{j-(r-1)n_0}
                      \prod_{i=0}^{r-1}D_{j-i n_0}^{a_i}
                =c_{n,m}\lambda^j D_j^n e^{2\tau' n_0 m j}.    \tag{IH31}
\]
The coefficient \(c_{n,m}\ne0\) absorbs all factors independent of \(j\). Every entry of (IH30) at these indices equals (IH31) times \(1+O(r e^{-2\tau'M})\) for \(r\le M\). Indeed any other path has consecutive indices
\[
                 j-i n_0+\sum_{a=1}^i d_a,\qquad d_a\ge0 .
\]
The input-root factor in absolute ratio is at most one; the discrepancy ratios are bounded by \(C^{\sum d_a}\) since \(|e_{n_0-d}/e_{n_0}|\le C^d\) for \(d\ge0\). Every delay pays at least \(e^{-2\tau' M d_a}\) in the heat product. Summing the independent geometric majorants and removing the zero-delay term proves the error.

### The new square matrix is quantitatively invertible

Use the consecutive rows \(rh_0+1,\ldots,rh_0+H\). Assign columns in decreasing order of \(n\), and within each group in increasing order of \(n_0m\). Let \(P_*\) be the modulus of that diagonal product in (IH31). For \(H\le c_* M\) with \(c_*>0\) sufficiently small and \(M,r\) large, the determinant of the actual matrix on these rows has modulus at least
\[
                              \tfrac12 e^{-C H}P_* .            \tag{IH32}
\]
To see this first keep only permutations preserving each group of rows of equal \(n\), in the leading matrix. Their signed sum is the product of the block determinants. Inside one block the row and column factors in (IH31) leave a Vandermonde with points in a geometric progression of ratio \(e^{2\tau'|n_0|}>1\). Dividing its absolute determinant by the diagonal product gives
\[
                  \prod_{a=1}^{s-1}
                       (1-e^{-2\tau'|n_0|a})^{s-a}
                             \ge e^{-Cs}
\]
at block size \(s\). This proves the main lower bound before the factor \(1/2\).

For the other permutations use adjacent exchanges to put them in the prescribed order. Correcting an adjacent inversion within a group increases the modulus by at least \(e^{2\tau'|n_0|}\). For an inversion between groups the log gain is at least \(2\tau'M-C r^2\ge\tau'M\), from \(D_j\) at adjacent rows and \(|m|=O(r^2)\). Every permutation mixing groups has at least one such exchange. The sum of the moduli of all products is at most \(C_1^H P_*\), since \(\sum_\pi e^{-c\,\mathrm{inv}(\pi)}\le(1-e^{-c})^{-H}\) by inserting the successive largest elements. For mixing groups we gain in addition \(e^{-\tau'M/2}\), retaining a fixed positive inversion penalty. Replacing the entries by their actual values costs at most \(O(Hr e^{-2\tau'M}) C_1^H P_*\) in the determinant. Take \(c_*\) small so both bounds together are below half the main lower bound. This proves (IH32).

The inverse norm on these rows is at most \(\exp(C r M^2)\). Every entry of the leading matrix here has modulus at least \(\exp(-C r M^2)\) since \(j=O(M)\), \(n\le3r\). Any product for a cofactor can be completed by the missing entry into a product bounded by \(P_*\), and the relative perturbation is absorbed in a fixed factor. Cramer's rule and \(\log(H!)=O(H\log H)\) now give the estimate.

If \(h_0>0\), the initial \(rh_0\) positions can be filled by the \(rh_0\) vectors
\[
             (D E)^u D\mathbf e_i,\qquad
                  1\le i\le h_0,\quad 0\le u<r .
\]
Their support ends exactly at \(i+u h_0\), with last entry \(e_{h_0}^u\prod_{j=0}^u D_{i+jh_0}\). Thus the matrix is triangular with nonzero diagonal; the log determinant is bounded below by \(-C(M r^3+r^4)\), by summing these costs. Entries are bounded by \(C^r\) using the \(ED\) bound. The inverse estimate \(\exp(C r M^2)\) remains valid since \(r^3=O(M)\). These initial vectors have zero entries on the later rows. The complete block triangular inverse, including the conjugate copy where required, is bounded by \(\exp(C r M^2)\) on the full shell of width
\[
                            h=r h_0+H .
\]

### Realizing the projection operations by finite words

Take any sufficiently large target radius \(R\), choose \(r=\lfloor c R^{1/3}\rfloor\), \(M=R-h\) with \(h\) as above. Fix \(c>0\) small enough that \(H\le c_*M\) eventually. Then \(M\asymp R\), \(h\asymp R\). Use the preceding radius \(R'=M+\lfloor h/2\rfloor\), a fixed proportion smaller than \(R\). The induction maintains
\[
               P_R A T_R=I,\qquad \|A T_R\|\le e^{C_0 R^{7/3}} . \tag{IH33}
\]
The bound here concerns the **hidden images**, separate from the norms of the tests. Initialize finitely many radii by the full reached-space result and arbitrarily accurate finite preparations as in §7.

Write \(U=A T_{R'}\). On \(E_M\) use the modified columns
\[
                  X=K^L U K^{-L}|_{E_M},\qquad
                        L=\lceil C_2 R^{1/3}\rceil .
\]
They are preparable by prepending \(L\) blanks. Since \(P_{R'}U=I\), the error satisfies
\[
       \|X-I\|\le e^{C_0 (R')^{7/3}-\tau' L((R'+1)^2-M^2)}
                                     \le e^{-C_3 R^{7/3}} .     \tag{IH34}
\]
One can prescribe \(C_3\) as large as needed after \(C_0\) and then choose \(C_2\), since the squared-radius gap is of order \(R^2\). The map preparing \(X\) has norm at most \(e^{O(R^{7/3})}\|T_{R'}\|\).

Replace each ideal high operation on a prepared column \(w\) by
\[
              w\longmapsto e^{\tau'M^2}K
                         \big(Gw-X P_M G w\big).                 \tag{IH35}
\]
For the initial crossing use \(w=Xz\) with the bounded low coefficients already constructed. For a later blank on high inputs use \(G=I\), which gives exactly \(D\). The projection in (IH35) acts only on the **known coefficient vector** specifying the new test. Explicitly, if \(w=Af\) and \(X=A T_X\), use the signed test \(e^{\tau'M^2}(B_g f-S T_X(P_M G w))\), with \(B_g\) denoting any one-letter statistic of mean \(g\) followed by the tail test as in (IH3). This implements the operation exactly. No extra observation or projection on the hidden process is given. Scalar multiples of the identity and the finite crossing corrections are obtained by linear combinations.

By \(P_M X=I\), each resulting column is supported above \(M\) at a high step. There (IH35) differs in operator norm from \(D Q_M G\) by at most \(C e^{-C_3R^{7/3}}\). In implementing (IH30) and the initial triangular vectors, take the **ideal** finite-span correction coefficients computed earlier, whose norms are at most \(C^{O(r)}\). Use the actually prepared initial crossing vectors in these corrections. The initial errors and the accumulated differences of at most \(3r\) operations of bounded norm are therefore at most \(C^{O(r)}e^{-C_3R^{7/3}}\) per column. The number of columns is polynomial. By (IH32) and its inverse estimate, choosing \(C_3\) sufficiently large keeps the inverse norm on the new shell at most \(2e^{C r M^2}\).

To produce a target, use \(X\) for its first \(M\) degrees and solve the shell equation after subtracting this low preparation from the target. The additional columns live exactly in the high space and their individual hidden norms are at most \(C^{O(r)}\). This gives (IH33) with \(C_0\) determined by the ideal inverse and uniform high-operation bounds, independently of the chosen \(C_2,C_3\). This order of choosing constants closes the induction.

Finally the cost in **test** norm per induction step is at most a factor \(e^{C R^{7/3}}\). Indeed the initial \(X\) costs this factor, each further application of (IH35) adds one factor \(e^{\tau'M^2}\) times a fixed norm factor, and the subtracted and correction terms use the same \(T_X\) with coefficients bounded by \(C^{O(r)}\). These are additions to the test, so the cost of \(T_X\) is incurred only once on each branch. The final finite inverse costs \(e^{O(rM^2)}\). The lengths increase by \(O(R^{1/3})\); summation over geometrically decreasing radii gives
\[
              \log\|T_R\|\le C R^{7/3},
                       \qquad\operatorname{length}\le C R^{1/3}.
\]
Min-max proves (IH29) and finishes the infinite-support alternative of IF.

The bound \(7/3\) is sufficient to detect infinite support in this last class. No claim that it is the exact power for every rational tail is needed. A single formal jump in Fourier support would not give (IH29): the crucial point was the growth in the number of linearly independent columns at controlled heat cost.

## 14. A sharp distinction between a log power and its coefficient

The residual set in §11 may be required to satisfy additionally, locally uniformly on the comparison parameters,
\[
                          \frac{-\log\lambda_j(H)}{j^{3/d}}
                                      \longrightarrow 0 .       \tag{IH36}
\]
Yet for every function \(g(j)\to\infty\) specified in advance, on a residual set one has
\[
                    \limsup_{j\to\infty}
                    g(j)\frac{-\log\lambda_j(H)}{j^{3/d}}
                                          =+\infty .            \tag{IH37}
\]
Thus the fast subsequence in (IH25) concerns a power, and its leading cubic-scale coefficient vanishes. No predetermined divergent correction gives a common rate of vanishing on a residual set.

To prove (IH36), fix any large integer \(m\). In (IH22)–(IH24) use a shell of radial width \(m+1\) instead of two, and advance the outer radius by \(m\) instead of one. Choose the carrier frequency \(N\) so that \(cN/d\) exceeds the largest background displacement plus \(m+10\) uniformly on the compact family. Every parent and every unwanted dominant term then lie in \(E_{R-m-1}\) as required. Use \(T_{R-m}\) restricted to that space, so only the same unit gap is needed for tail control. The rest of the proof provides an open dense set on which, for all large integer radii,
\[
                       \log\|T_R\|\le
                              \frac{\tau}{3m}R^3+O_m(R^2).
\]
The implicit constant may depend on the sensor and compact comparison family; the leading coefficient does not involve them except for the displayed heat time. Indeed the norm recursion adds at most \(\tau R^2+O_m(1)\) at each step of size \(m\). Take the intersection over all integers \(m\) and a compact family exhaustion. Lattice counting and min-max give (IH36). For (IH37) use the same open dense polynomial witnesses of §11 with any prescribed test height and starting index; the polynomial at hand has a strictly positive uniform coefficient in its negative-log lower bound, so some larger index works. Countably many preassigned functions are allowed by intersection.
