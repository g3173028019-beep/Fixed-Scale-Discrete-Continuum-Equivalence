# Placement obstructions for the projective duals

**Main result.** A single analytic binary heat law in dimension five can force positive geodesic entropy in every smooth realization while allowing exactly two nonisometric cyclic geometries. At any one prescribed positive tick the same law forces exponential jump-ball growth in the concentrated directed class. In fact the same estimate holds outside a fixed Hausdorff-dimension-zero set of ticks. Sections 3–4 prove these joint assertions, using the determinant estimates of §2. Section 5 gives a four-letter all-clock version in dimension ten. Sections 1, 7 and 8 address mixed schedules, including a tail-free reversible exclusion and an exact finite-set constraint on any unrestricted directed counterexample.

The two bases in each of [TD](transplant.md) and [SD](small-dual.md) have the same stationary heat experiments, including all positive gaps. This does not mean the common laws admit low-dimensional directed placements. For the placement claims a jump has a common finite range at positive site separation. The directed hidden steps share a stationary probability \(\pi\), with no reversibility or commutation assumption unless specified. For §§1–5 use the concentration condition of [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md),
\[
                \log N_\pi(e^{-u})=o(u),
\]
where \(N_\pi(\delta)\) is the least size of a set carrying probability \(1-\delta\) or more. Each statement specifies the clocks used.

## 1. Every nonconstant basic sensor has infinite spectral support

**Theorem PD.** On either five-dimensional metric of SD and either seven-dimensional metric of T in the basis specified below, every nonconstant smooth function pulled from the base has infinitely many nonzero heat spectral projections. Thus even a single such likelihood at mixed positive gaps with a positive accumulation point rules out every finite-dimensional concentrated directed placement. This obstruction needs no gradient rank or cyclicity of the chosen sensor. A prescribed maximum on the size of three-jump balls can be ruled out by a fixed finite sublist of the gap set.

**Proof.** For trace-free symmetric \(S\) write \(q_S(z)=z^\top S z\). The sign-changing part of the Laplacian is
\[
                      \pm2\epsilon\sum_i X_i D_{S_i}
\]
in the notation of T and SD. The remaining terms preserve every projective harmonic degree. For SD, this last point follows directly from \(\sum_i q_{S_i}^2=1/3+z_3^2\) on the sphere. Indeed \(\sum D_{S_i}^2\) can raise the degree by four only through the top homogeneous term, proportional to \(\sum q_{S_i}^2\) times the input polynomial. This quartic is divisible by \(z^\top z\) before restriction, so the degree-four increase vanishes. There is no degree-two increase by commutation with the harmonic sign unitary, and the decreases vanish by self-adjointness.

For homogeneous even harmonic input of degree \(l\), the degree \(l+2\) part of \(D_S\) is multiplication by \(-(l+3/2)q_S\) modulo \(z^\top z\). This follows by differentiating the homogeneous extension in the projective field \(Sz-q_Sz\). For a basic function \(f(x)\), the degree \(2m\) part of \(\Delta^m f\) is therefore a nonzero constant multiple of
\[
                    \left(\sum_i q_{S_i}(z)X_i\right)^m f
                          \pmod {z^\top z}.
\]
If \(f\) has finite spectral support, a monic polynomial in the Laplacian annihilates \(f\). Comparing the highest degree gives some \(m\ge1\) with
\[
      \left(\sum_i q_{S_i}(z)X_i\right)^m f=0
                    \quad\text{for every complex }z^\top z=0 .    \tag{PD1}
\]

For SD the three coefficients on the conic are \(\sqrt3 z_3(z_1,z_2,-z_3)\). Taking \(z=(1,0,i),(0,1,i)\) shows that \(f\) lies in the kernel of a power of both \(X_1-iX_3\) and \(X_2-iX_3\). On each two-coordinate torus in question the kernel of every positive power consists only of constants. To see this, write the field as \(A\partial_s-i B\partial_t\), with \(A,B>0\). The ratio \(A/B\) is a positive product \(a(s)b(t)\) by the separated exponentials of [SD §3](small-dual.md). Change coordinates with derivatives \(1/a(s)\) and \(b(t)\) respectively. The field becomes a positive scalar times \(\partial_{s'}-i\partial_{t'}\). Its kernel consists of constants by Fourier expansion. Its range contains no nonzero constant by integration after dividing by the positive scalar, proving the power assertion by induction. The two choices together force \(f\) constant.

For T use the orthonormal trace-free matrices with quadratic forms
\[
  (z_1^2-z_2^2)/\sqrt2,\quad \sqrt2 z_1 z_2,\quad
  \sqrt2 z_1 z_3,\quad \sqrt2 z_2 z_3,\quad
  (z_1^2+z_2^2-2z_3^2)/\sqrt6 .
\]
The first pair does not commute, as required by TD. In (PD1) take \(z=(1,i\sqrt{1+s^2},s)\) near \(s=0\). At zero the field \(L_0\) is a nonzero constant times
\(e^{-i\alpha}(l_1^{-1}\partial_1+i l_2^{-1}\partial_2)\).
Here \(\alpha\) is independent of \(x_1,x_2\). Thus \(f\) is independent of this pair. The first derivative of the field is
\(L_1=\sqrt2 e^{-i\beta}(l_3^{-1}\partial_3+i l_4^{-1}\partial_4)\).
Differentiating (PD1) now gives \(L_0^{m-1}L_1f=0\). For \(m=1\) this directly kills \(L_1f\). Otherwise \(L_1f\) must be independent of \(x_1,x_2\), also forcing it to vanish since \(e^{-i\beta}\) is a nonconstant function of precisely that pair. Thus \(f\) depends only on \(x_5\). On such a function the field reduces to a nonzero multiple of \(\partial_5\) for \(s\ne0\), finishing the proof of infinite support.

The vectors \(e^{t\Delta}f\) for distinct positive \(t\) are linearly independent. A finite relation, tested on each nonzero energy component and divided by the slowest exponential, forces its first coefficient zero along the unbounded energy sequence. Repeat for the others. Hence the depth-one propagated dimension is infinite, contrary to [AC3 and its signed-join extension](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-AC.md). That proof requires only the chosen finite number of independent vectors and a fixed finite signed joining step. This gives the finite-sublist conclusion as well. \(\square\)

## 2. One clock forces exponential growth

The next result needs no mixed schedule. Here the likelihood alphabet is finite and analytic. The construction uses distinct lacunary profiles with a common geometric ratio. A finite set of letters distinguishes digits while the heat distinguishes their scales.

**Theorem PE.** Take \(b=3\) or \(5\), \(d=b+2\). There are nonisometric analytic projective duals of dimension \(d\), with exactly the two cyclic representatives and the all-competitor classification of [SD](small-dual.md) or [TD](transplant.md), for which a finite strictly positive analytic likelihood experiment has the following property. For **every one positive heat time** outside a set of Hausdorff dimension zero, any concentrated stationary directed word realization satisfies
\[
                          V(N)\ge \exp(c N)
                     \quad(N\text{ sufficiently large}),          \tag{PE1}
\]
where \(V(N)\) is the maximal size of an \(N\)-jump ball. One may also insist on any prescribed countable set of positive times. The observations have gradient rank \(b\), with two invisible coordinates for that algebra. In particular no finite-dimensional separated placement with bounded jumps and the stated stationary concentration works even at such a single clock.

More precisely fix an even integer \(B\ge20\), set \(M=B/2-2\), and take the signed digits
\[
             \mathcal D=\{-M,\ldots,-2,2,\ldots,M\},\qquad
             p=|\mathcal D|=B-4 .
\]
Any fixed exponent \(c\) strictly between zero and
\[
                         b\log p-\tfrac d2\log B                 \tag{PE2}
\]
is available for this alphabet. This interval is nonempty in both dimensions. The model parameters can be taken from a full-measure set within a sufficiently small open nonisometric parameter region of the respective constructions. The scalar of PD is not being asserted sufficient for (PE1).

### 2.1. The alphabet and the flat comparison

On the base torus of coordinates \(x_i\bmod 2\pi\), take the complex profiles
\[
        F_a(x)=\prod_{i=1}^b\ \sum_{j\ge0}
                 e^{-B^j}\exp(i a_i B^j x_i),\qquad
                               a\in\mathcal D^b .                  \tag{PE3}
\]
Use real and imaginary parts, together with the individual angle sines and cosines. These are real analytic since the Fourier series converge normally on a fixed complex strip. To realize the real list by a finite strictly positive probability alphabet, scale each function \(g\) to sup norm at most \(1/2\), and use \((1\pm g)/(2k)\) for the \(k\) scaled entries. The sines and cosines give all base multipliers by uniform approximation. Thus cyclicity and the full two-base classification follow exactly as before, without a scalar separation argument. The complex profiles are linear combinations of likelihoods and \(\overline F_a=F_{-a}\).

For the moment use the product metric of a rectangular flat torus with the round projective plane. In the torus Fourier basis indexed by \(y\in\mathbb Z^b\), on the constant fiber sector, put
\[
         D_y=\exp\left(-t\sum_i y_i^2/l_i^2\right),\qquad
         K=e^{t\Delta},\qquad A_a=K^{1/2}M_{F_a}K^{1/2}.
\]
Then \((A_a)_{x,y}\) is zero unless every \(x_i-y_i=a_i B^{j_i}\), \(j_i\ge0\). In that case it is \(\sqrt{D_xD_y}\exp(-\sum_i B^{j_i})\). The representation by digit and scale of each allowed increment is unique.

At depth \(m\) put \(R=B^m\) and use the set
\[
         \mathcal X_m=\left\{\sum_{j=0}^{m-1}a_j B^j:
                                     a_j\in\mathcal D^b\right\}.
\]
Its cardinality is \(p^{bm}\) by uniqueness of balanced digits. For \(x\in\mathcal X_m\) let
\[
             V_x=A_{a_{m-1}} A_{a_{m-2}}\cdots A_{a_0},
          \qquad W_{xy}=V_x V_y^* .
\]
Here digits are determined by \(x\). These are lists of lengths \(m,2m\). Form a square matrix \(L_m\) of size \(D=p^{2bm}\) by taking columns \(W_{xy}\) and rows the Fourier entries \((x',y')\) for \(x',y'\in\mathcal X_m\). We will prove for one sufficiently large fixed \(t_*>0\), uniformly in \(m\),
\[
                  \log|\det L_m|\ \ge -C D R^2 .                 \tag{PE4}
\]

### 2.2. A dominant digit path in every row

For a fixed row \((x',y')\), expand from its two endpoints toward a common central Fourier index \(u\). On either half, in each coordinate separately, the distinguished path subtracts the actual signed digits in descending scale order. It reaches zero after \(m\) steps. Its letter list is the one attached to that endpoint. Each coordinate step contributes the coefficient \(e^{-B^j}\) for its chosen scale and a heat cost equal to the square of the residual times \(t/l_i^2\). The final residual on a half has half this heat cost, as does its initial endpoint, which is fixed.

Suppose the first discrepancy is at scale \(j\). Immediately before it the distinguished residual has the form \(a B^j+r\), \(|r|\le\eta B^j,\ \eta=M/(B-1)<1/2\). Subtracting any other allowed increment leaves magnitude at least \((1-\eta)B^j\). For another digit at the same scale this is the unit separation of distinct digits. At a smaller scale the increment has magnitude at most \(M B^{j-1}\), and the leading digit has magnitude at least two. A larger scale is still farther away. For \(j\ge1\) the distinguished remaining squared-residual cost, omitting \(t/l_i^2\), is at most \(\eta^2 B^{2j}/(1-B^{-2})\). Thus a discrepancy increases the cost by at least \(\kappa B^{2j}\), where
\[
          \kappa=\min\left\{\tfrac12,
                     (1-\eta)^2-\eta^2/(1-B^{-2})\right\}>0 .
\]
At \(j=0\) the correct residual is exactly zero and a wrong integer residual costs at least \(1/2\). This explains the endpoint convention.

Drop the requirement that the two halves meet, to upper bound all competing paths. The sum of their relative weights in one coordinate of one half, excluding the distinguished path, is at most
\[
        \sum_{j\ge0}
        \left(p\sum_{h\ge0}e^{-B^h}\right)^{j+1}
        \exp\left(\frac{B^{j+1}}{B-1}
                     -\frac{t\kappa B^{2j}}{\max_i l_i^2}\right).
\]
Indeed the positive term in the exponent bounds the reciprocal distinguished coefficient from the first discrepancy onward. This series tends to zero as \(t\to\infty\). For a sufficiently large fixed \(t_*\), after multiplying the \(2b\) independent sums including the distinguished term, the sum of all other paths is at most half the weight of the distinguished two-sided path. Every path determines its letter labels, so this bounds the row sum over all columns, apart from the distinguished diagonal contribution.

That contribution is at least \(e^{-C R^2}\), by the geometric decrease of the residuals. Divide each row by its distinguished weight. The resulting matrix is \(I+E\) with maximum absolute row-sum norm of \(E\) at most \(1/2\). Its determinant has modulus at least \(2^{-D}\) by the eigenvalue bound. This proves (PE4).

### 2.3. Moving off the product and varying the clock

Use the real analytic two-parameter metric family \(g(u)\) with origin the product. For SD take \(u=(\tau,\epsilon)\). For T take \(u=(\kappa,\epsilon)\), varying the small angle parameter of the frame about zero. The proof of unmarked nonisometry there works for every sufficiently small positive \(\kappa\), since it uses only smallness and the absence of the specified affine symmetries of the angular functions. In either case there is a nonempty open region of arbitrarily small real parameter pairs with full projective bracket span on a dense open set and unmarked nonisometry. Nonisometry is open by compactness of isometries along converging metrics, as in T §4. The bracket determinant is nonzero at one point and analytic over the base.

Identify each volume \(L^2\) space with the fixed product Hilbert space by multiplication by the square root of the density. Continue \(L_m(u,t)\) using the same fixed Fourier vectors in this latter space, constant on the round fiber. Write \(f_m(u,t)=\det L_m(u,t)\). At fixed \(t_*\) these are holomorphic in a small complex ball about \(u=0\). The heat operators in the lists are uniformly bounded there. Here is one justification. The conjugated positive Laplacians have common domain \(H^2\) and coefficients holomorphic into the smooth functions, by the explicit metrics and the positive density branch. Their differences from the product operator have \(H^2\to L^2\) norm \(O(|u|)\). On the two rays from \(-1\) with angles \(\pm\pi/4\) about the positive real axis the product resolvent has uniformly bounded \(L^2\to H^2\) norm by the spectral theorem and elliptic regularity. The Neumann series followed by the heat contour integral therefore gives the claimed continuation and bounds. Use the reversed list with conjugate letters for \(V_y^*\) in this continuation. For each real parameter, at complex times \(\operatorname{Re}t>0\) the same lists are holomorphic and the heat factors contractive. Consequently in either continuation
\[
                    \log |f_m|\le C D m                          \tag{PE5}
\]
by the determinant bound and the fixed alphabet norms, since \(\log D=O(m)\).

We record the elementary one-variable estimate used twice below. For a holomorphic function on a disk, with \(\log |f|\le A,\ \log|f(0)|\ge-A,\ A\ge1\), on each smaller concentric disk one has
\[
         \log |f(z)|\ge -C A
                       -\sum_{j=1}^{J}\log^+\frac{C}{|z-z_j|},
                   \qquad J\le C A,                              \tag{PE6}
\]
with constants depending only on the radii. Indeed Jensen's formula bounds the number of zeros in an intermediate disk. Divide by their Blaschke factors for that disk, choosing a boundary without zeros. The quotient is bounded by \(e^A\) there, zero-free and of modulus at least \(e^{-A}\) at zero. Harnack applied to \(A-\log|\text{quotient}|\) gives (PE6). The negative part of the logarithm thus has integral \(O(A)\) along a fixed interior real diameter. Also, except in at most \(C A\) disks of radius \(e^{-R^\eta}\), its size is \(O(A R^\eta)\) for any fixed \(\eta>0\).

Apply the diameter estimate along complex lines in real radial directions through the parameter origin, at \(t_*\), with \(A=C D R^2\) by (PE4) and (PE5). Integrate in polar coordinates on a smaller real ball. Markov's inequality and \(\sum_m R^{-\eta}<\infty\) show that almost every parameter pair there satisfies eventually
\[
                     \log |f_m(u,t_*)|\ge -D R^{2+\eta}.
\]
Fix such a pair in the nonisometric region. Apply (PE6) in the time disk with coordinate \(z=(t-t_*)/(t+t_*)\). On every compact interval \(I\subset(0,\infty)\), outside a union \(E_m(I)\) of at most \(C_I D R^{2+\eta}\) intervals of length \(C_I e^{-R^\eta}\), one has
\[
                     \log |f_m(u,t)|\ge -C_I D R^{2+2\eta}.
                                                                    \tag{PE7}
\]
The exceptional limsup has Hausdorff dimension zero by summing every positive power of the covering lengths. Exhaust the positive axis by compact intervals. Countably many choices \(\eta\downarrow0\) can be used at once. A common scaling of the two metrics, which simply rescales heat time, ensures that any prescribed countable list misses the exception. The same holds on a full-measure parameter family if that global scale is included.

### 2.4. Why the visible dimension beats the full spectral tail

At a good time in \(I\) the matrix norm is at most \(e^{C m}\) by the same entry bounds used for (PE5). By (PE7) at least half its singular values are at least \(\exp(-R^{2+3\eta})\) for all sufficiently large \(m\). Consequently on a coefficient subspace of dimension at least \(D/2\) every operator \(A=\sum_{x,y}\alpha_{xy}W_{xy}\) has
\[
                    \|A\|_{\rm HS}\ge e^{-R^{2+3\eta}}\|\alpha\|_2.
\]
Indeed the tested matrix entries use orthonormal vectors, so their Euclidean norm is bounded by the full Hilbert–Schmidt norm.

Let \(E\) be the orthogonal spectral projection through energy \(\Lambda=R^{2+4\eta}\) on the actual manifold. Both endpoints of every list have \(K^{1/2}\), so
\[
                \|A-EAE\|_{\rm HS}
                   \le C_I^{m}\sqrt D\,e^{-\inf(I)\Lambda/2}
                                   \|\alpha\|_2 .
\]
Use operator norm on the high-energy endpoint and Hilbert–Schmidt norm on the other. Hence each unit vector in this operator subspace has \(\|EAE\|_{\rm HS}^2\ge1/2\) for large \(m\). The Weyl upper bound gives \(\operatorname{rank} E\le C R^{d(1+2\eta)}\).

Now use the cyclic cut bound [RH2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-heat-infinite.md) with both projections equal to \(E\), on an orthonormal basis of this operator subspace. Its cyclicity premise holds. The closed span of products of the symmetric transfers on \(1\) reduces \(K\) and every \(K^{1/2}M_gK^{1/2}\). Its projection then commutes with \(M_g\) by injectivity and dense range of \(K^{1/2}\), and the full reach proof applies. The hidden placement therefore satisfies
\[
              V(2m)\ge\frac{D}{4\,\operatorname{rank}E}
                   \ge c_I R^{2b\log_B p-d(1+2\eta)} .           \tag{PE8}
\]
Monotonicity covers odd lengths. Sending \(\eta\) through the fixed countable list proves (PE1) and (PE2). \(\square\)

The inequality in this construction is \(2b>d\). There are two independent endpoint indices on the visible \(b\)-torus, while after the perturbation one has to pay for the **whole** \(d\)-dimensional spectral window. The heat suppression in the discarded tails pays for poor conditioning of the selected words. Plain algebraic independence of an exponentially growing list would not by itself imply this bound.

The same proof works for other analytic metric families through a flat-torus product if the base angle functions still give full word reach at the chosen nonproduct models. Only the product calculation uses the lattice. No small-time passage or hidden spacing limit is involved.

## 3. Binary improvement: the wait pattern reads the digits

**Theorem PB.** The exponential conclusion PE, including the Hausdorff-dimension-zero exception and the option of avoiding prescribed countably many clocks, holds for a **single real analytic binary likelihood** on each of the two dimension families. The exponent changes. The same sensor also satisfies PD.

The proof changes the digit alphabet and the flat determinant calculation in §§2.1–2.2. A digit is now detected by the heat energy **decrement** of a transition, using different numbers of blanks on its two sides. The total number of blanks in the transition is constant.

### 3.1. Scalar and labels

Choose a sufficiently large odd integer \(B\). Use positive digits \(a_0,\ldots,a_{p-1}\) in increasing order, all the integers in \([B/3,2B/5]\). Put \(M=a_{p-1}\), \(\eta_0=M/(B-1)<0.41\). Set \(l_i^{-2}=\lambda_i=4^{b-i}\), giving distinct rectangular lengths, and \(Q(x)=\sum_i\lambda_i x_i^2\). Choose \(B\) large enough that \(2b\log p>d\log B\), possible since \(2b>d\). Use the scalar
\[
   f(\theta)=g(\theta)+
          \sum_{i=1}^b\sum_{a}\sum_{j\ge0}
             e^{-B^j}\big(e^{i a B^j\theta_i}+e^{-i a B^j\theta_i}\big).
                                                                    \tag{PB1}
\]
Here \(g\) is a real trigonometric polynomial of coordinate degrees at most \(4b+1\), with coefficients in a fixed bounded open box. Its role is separation, and \(B\) can be increased independently of the choice in that box. The ladder series is real analytic on a fixed positive strip. Use an affine rescaling of \(f\) as a strictly interior binary probability. Since blanks are available, the operator \(A=K^{1/2} M_f K^{1/2}\) is still in the one-letter span.

Use the same \(R=B^m\) and endpoint construction \(\mathcal X_m\) as §2 with the new positive digits in each coordinate. There are \(p^{bm}\) endpoints. Starting at an endpoint, the distinguished path subtracts the digits in decreasing scale order, and within each scale in order \(i=1,\ldots,b\). It reaches zero in \(L=bm\) transitions. For a list \(\nu=(\nu_1,\ldots,\nu_L)\), \(0\le\nu_l<p\) integers, take
\[
      V_\nu=\prod_{l=1}^{L} \left(K^{H+\nu_l} A K^{H-\nu_l}\right),
             \qquad H=p,\qquad W_{\nu\mu}=V_\nu V_\mu^*,
                                                                    \tag{PB2}
\]
with the first factor on the left. Thus \(W\) has length \(2bm(2p+1)\), and the number of columns is \(D=p^{2bm}\), equal to the number of pairs of tested endpoints.

### 3.2. Every intermediate residual is minimal

On the flat torus the distinguished path minimizes \(Q\) at **each** prefix length among all paths from a given endpoint using the Fourier shifts of \(f\). To prove this first work in one coordinate, allowing a digit of either sign at any scale. The balanced expansion of the sum of \(k\) such shifts has at most \(k\) nonzero digits, with the larger digit set \([-(B-1)/2,(B-1)/2]\). Indeed at each scale combine pairs of terms to a balanced remainder and possibly one signed carry, never increasing the number of terms. Processing in increasing order terminates, for example because a nonzero carry passes a previously unoccupied higher position only by combining with another term.

For \(0<k<m\), among integers with at most \(k\) nonzero balanced digits the nearest to the endpoint coordinate is its leading \(k\)-digit truncation. Its residual is at most \(\eta_0 B^{m-k}\). A first differing digit above scale \(m-k\) leaves error at least
\((1/2-\eta_0)B^{m-k+1}\), by bounding the two lower tails. If the first difference is exactly at scale \(m-k\), the competitor could have used its last term there, leaving error at least \((1-\eta_0)B^{m-k}\); if it skipped the digit entirely, that digit has magnitude at least \(B/3\), which also gives a strict loss despite the lower tail. Matching all leading \(k\) digits leaves no terms for the lower scales. The cases \(k=0\) and \(k\ge m\) are immediate.

In coordinate \(i\), removing the digit \(a\) at scale \(j\) with lower tail \(r\in[0,\eta_0 B^j]\) gives the energy decrement
\[
             \lambda_i(a^2 B^{2j}+2a B^j r)
            \in I_{ij,a}
               =\lambda_i B^{2j}[a^2,a^2+2\eta_0 a].             \tag{PB3}
\]
All decrements are strictly ordered by the specified scale and coordinate order, independently of the digits. Within a scale consecutive coordinate weights differ by a factor four, and \(4(B/3)^2>(2B/5)^2+2\eta_0(2B/5)\). Between scales the factor \(B^2\) dominates the fixed range of weights. Therefore for any allocation of \(\ell\) main shifts to coordinates the maximum possible total energy removed is the sum of the first \(\ell\) distinguished decrements. This proves prefix minimality for the main shifts.

The background shifts do not spoil the conclusion. Their individual \(Q\)-norms are bounded by a constant \(C_b\) independent of \(B,m\). At each distinguished step of scale \(j\) the decrease in the \(Q\)-norm is at least \(c_b B^{j+1}\). Indeed the energy decrease is at least \(B^{2j+2}/9\) and the previous norm at most \(C'_b B^{j+1}\). Take \(B\) so large that \(c_b B>2C_b\). If a prefix uses \(s\) background shifts, apply the main-shift bound to its other \(\ell-s\) shifts, then the triangle inequality. Its norm is at least the distinguished norm at \(\ell-s\) minus \(sC_b\), which proves the result.

Furthermore the first discrepancy with the distinguished path at a step of scale \(j\) increases the energy at that step by at least \(\kappa B^{2j}\), for some fixed \(\kappa>0\). A different increment in the correct coordinate leaves magnitude at least \((1-\eta_0) B^j\) instead of at most \(\eta_0 B^j\), by the digit separation and the smaller and larger scale bounds of §2.2. A different coordinate loses at least a fixed fraction of \(B^{2j+2}\) by the separation of the ordered decrements, including the case of a coordinate already finished. A background step loses at least the squared norm gap just proved at that step.

### 3.3. Simultaneous assignment of all the wait labels

In a matrix entry of the half-word, a transition from the current row \(y\) to \(z\) carries heat exponent
\[
            (H+1/2)\big(Q(y)+Q(z)\big)+\nu_l\big(Q(y)-Q(z)\big),
\]
multiplied by \(-t\) in the exponential. Every residual energy has positive coefficient even at the two ends. Hence for every fixed wait list the distinguished path to zero minimizes the total exponent when the final point is free. By §3.2 the first discrepancy at scale \(j\) costs at least \(\kappa B^{2j}\) in that exponent.

For each slot \(l\), corresponding to \((i,j)\), assign the wait \(\nu_l^*=p-1-h\) to digit \(a_h\). To make this assignment dominant, choose numbers \(T_{l,k}\), \(0\le k<p\), with \(T_{l,0}=0\), and
\[
          T_{l,k+1}-T_{l,k}
                  =\tfrac12\left(\sup I_{ij,a_{p-2-k}}
                                      +\inf I_{ij,a_{p-1-k}}\right)
                        \quad(0\le k<p-1).
\]
When \(\delta\in I_{ij,a_h}\), the expression \(k\delta-T_{l,k}\) is uniquely minimized at \(k=p-1-h\). By the disjoint intervals in (PB3), its gap to another \(k\) is at least \(\kappa' B^{2j}|k-(p-1-h)|\) with fixed \(\kappa'>0\). Multiply column \((\nu,\mu)\) of the tested matrix by
\(\exp(t\sum_l(T_{l,\nu_l}+T_{l,\mu_l}))\).
This costs at most \(\exp(C_t R^2)\) per column. For the two distinguished paths from a row \((x',y')\), the sum of their scaled weights over all columns, divided by their scaled weight in the assigned column, is at most
\[
          \prod_{j\ge0}
             \left(1+2\sum_{k\ge1} e^{-t\kappa' B^{2j} k}\right)^{2b}.
\]
This tends to one as \(t\to\infty\). The assignment of ordered pairs of endpoints to ordered pairs of wait lists is a bijection.

For each list separately, other paths contribute arbitrarily little compared to its own distinguished path for large \(t\), uniformly in \(m\). For one half, after discarding the center constraint, the relative sum in absolute value of paths with first discrepancy at scale \(j\) is at most
\[
                  b C^{b(j+1)}
                  \exp\big(C' B^j-t\kappa B^{2j}\big).
\]
Here \(C\ge1\) bounds the absolute Fourier coefficient sum of (PB1), uniformly in the background box. There are at most \(b(j+1)\) remaining steps, the inverse distinguished coefficient on them is at most \(\exp(b\sum_{h\le j} B^h)\), and the heat gain is the first-discrepancy estimate. Summing and multiplying the two half bounds including their distinguished terms gives a relative factor tending to one. This argument allows negative or complex background coefficients.

Take \(t_*\) large enough that after both comparisons the total absolute remainder is at most half the assigned contribution in every scaled row. As before that contribution is at least \(e^{-C R^2}\). Diagonal dominance after permuting columns, then undoing their scalings, proves the unscaled determinant bound (PE4).

### 3.4. Return to the two nonisometric metrics

Apply §§2.3–2.4 with these lists and \(D=p^{2bm}\). For every fixed background in the box the determinant estimate holds at one common \(t_*\), and the metric and time estimates have the same bounds. For every fixed real metric in the parameter region, almost every background gives separation by the measured gradient algebra. Indeed the finite-dimensional two-point jet calculation of [SD §2](small-dual.md) is unchanged after adding a fixed smooth function to each trigonometric polynomial, since the perturbation space still gives every jet variation. Fubini gives both requirements simultaneously for almost every parameter and background pair. Thus we have exactly the two cyclic models and the submersion dichotomy, now for the scalar itself. The cyclic bound gives
\[
     V\big(2bm(2p+1)\big)
                 \ge c_I B^{m(2b\log_B p-d(1+2\eta))}
\]
at good clocks. One can take any positive exponential rate below
\[
              \frac{2b\log p-d\log B}{2b(2p+1)} .
\]
This proves PB. \(\square\)

The same binary argument applies directly on a flat torus in any dimension \(b\ge1\) by taking \(d=b\) in the exponent and using the time continuation alone. In that setting the metric can be fixed rectangular with the specified weight separation. If a single direction is used this produces real analytic binary circle sensors with an eventual positive exponential jump-growth rate outside a Hausdorff-dimension-zero set of ordinary heat ticks.

## 4. A five-dimensional law that forces positive geodesic entropy

**Theorem PC.** The five-dimensional binary example PB can be chosen so that the translation flow of scalar signals on horizontal unit geodesics has positive topological entropy. Every closed connected ordinary heat realization of the stationary word law with continuous likelihood then has positive geodesic entropy. There remain exactly two cyclic models, nonisometric even unmarked, and both PD and PB apply.

The chaotic motion in this example comes from an explicit transverse homoclinic orbit in the base metric. The projective duality does not produce that orbit. The point is that the law forces a copy of its signal dynamics in **every** smooth realization, while leaving the two projective geometries indistinguishable.

### 4.1. An analytic base with a horseshoe

Retain the rectangular lengths in PB, allowing a common length rescaling. In coordinates \((x,y,z)\) on the three-torus first consider
\[
   g_0=h(x,y)(l_1^2 dx^2+l_2^2 dy^2)
                   +h(x,y)^{-1} l_3^2 dz^2,
   \qquad h=2(E-V_\delta),
\]
where
\[
  V_\delta=\cos y+\delta(1-\cos y)(1+\beta\sin y)\,w_\alpha(x),
     \qquad w_\alpha(x)=\cos x+\alpha\cos(2x+\pi/4).
\]
Choose \(E>1\) sufficiently close to one, then small nonzero \(\alpha,\beta\), then sufficiently small positive \(\delta\). In particular \(h>0\).

Each \(z\)-slice is totally geodesic. The unit geodesics in the slice are the trajectories at energy \(E\) of the Hamiltonian
\[
               \tfrac12(\lambda_1 p_x^2+\lambda_2 p_y^2)
                        +V_\delta(x,y),\qquad \lambda_i=l_i^{-2},
\]
after a positive time change. This follows by differentiating the geodesic Hamiltonian \( (\lambda_1 p_x^2+\lambda_2 p_y^2)/(2h)\) on its \(1/2\)-level. At zero perturbation the hyperbolic periodic orbit \(y=p_y=0,\ p_x=\sqrt{2(E-1)/\lambda_1}\) has the homoclinic trajectories
\[
             y(t)=4\arctan e^{\sqrt{\lambda_2}t},\qquad
             x(t)=\phi+\omega t,\qquad
             \omega=\sqrt{2\lambda_1(E-1)} .
\]
The periodic orbit persists unchanged, since the perturbation and its first derivatives vanish there. On the section \(y=\pi,\ p_y>0\), the nearby unstable and stable curves are graphs of \(p_x\) over \(x=\phi\). Their difference divided by \(\delta\) tends in \(C^1\) to
\[
    -\int_{\mathbb R} (1-\cos y(t))(1+\beta\sin y(t))
                             w_\alpha'(\phi+\omega t)\,dt .
\]
Indeed integrate \(\dot p_x=-\partial_x V_\delta\) forward on the unstable half and backward on the stable half, with the same periodic endpoint value. The stable manifold theorem gives smooth dependence on compact orbit segments and uniform exponential convergence of the transverse variables and their phase derivatives at the ends. The quadratic vanishing factor therefore justifies passage to the limit with the phase derivative. At \(\alpha=\beta=0\) this integral is
\[
     2\sin\phi\int_{\mathbb R}\operatorname{sech}^2(\sqrt{\lambda_2}t)
                                      \cos(\omega t)\,dt .
\]
The coefficient is positive for sufficiently small \(\omega\) by dominated convergence. A simple zero persists for the stated choices, giving a transverse homoclinic point. The Smale–Birkhoff homoclinic theorem supplies a horseshoe for an iterate of a return map. The corresponding compact invariant suspension has positive entropy, also after the smooth positive time change since its return times are bounded above. This property persists under sufficiently small smooth perturbations of the slice metric.

### 4.2. Removing accidental isometries of the base

Use the divergence-free frame metric of [SD §3](small-dual.md) with
\[
      f_1=0,\qquad f_2=\rho w_1(z),\qquad f_3=\log h(x,y),
      \quad H_i=\sum_j f_j-2 f_i,\qquad
      g_\rho=\sum_i l_i^2 e^{H_i}\,dx_i^2 .
\]
Here \(w_1(u)=\cos u+\cos(2u+\pi/4)\). Each \(f_i\) is independent of its own coordinate and \(X_i=l_i^{-1}e^{-H_i/2}\partial_{x_i}\) has zero divergence. At a critical \(z_0\) of \(w_1\), the \(z=z_0\) slice stays totally geodesic. Its horseshoe persists for sufficiently small \(\rho\).

At \(\rho=0\) the only isometries are signs and translations of \(z\). To verify this, Killing fields on a Riemannian torus commute. Each harmonic one-form is fixed by each Killing flow since its cohomology class is fixed. Its pairing with the field is constant by Cartan's formula. Thus all harmonic one-forms annihilate every bracket of Killing fields. They span the cotangent space on a nonempty open set by the nonzero top cup product, and a Killing field zero there is identically zero. In particular all Killing fields commute with \(\partial_z\). They preserve its length, hence \(h\), and descend to base isometries of the rectangular flat two-torus preserving \(h\).

Such a base isometry is the identity. It acts by individual coordinate signs and shifts. Averaging \(V_\delta\) in \(x\) forces \(y\mapsto\pm y\). Reflection of \(y\) is impossible because the two corresponding factors \(1\pm\beta\sin y\) are not proportional. Invariance of \(w_\alpha(x)\) now fixes \(x\) by its two harmonics. Thus the Killing algebra consists just of constant vertical translations. Every isometry sends \(\partial_z\) to \(\pm\partial_z\) by the common primitive period, then fixes the base by the same argument, and adds only a constant shift to the chosen vertical sign by preservation of the horizontal distribution.

For all sufficiently small \(\rho>0\) the metric \(g_\rho\) has trivial isometry group. Otherwise along a sequence tending to zero choose isometries maximizing the uniform displacement in flat coordinates. Their smooth limit, passing to a subsequence, is a \(g_0\)-isometry. Apply the first-variation argument of [T §4](transplant.md) to the same family on the two sides. If the limit acts as \(z\mapsto\sigma z+a\), the horizontal block of the variation difference is
\[
    \big(w_1(z)-w_1(\sigma z+a)\big)h(x,y)
                     (l_1^2 dx^2-l_2^2 dy^2).
\]
It must be the horizontal block of a Lie derivative of \(g_0\). Divide by \(h\), remove the flat horizontal trace and integrate at each fixed \(z\) in the flat base coordinates. The Lie derivative contributes zero, since only the symmetrized derivatives of the horizontal component remain. Thus \(w_1(z)=w_1(\sigma z+a)\), forcing identity. The maximizing isometries then converge to identity in \(C^1\), which is impossible. If \(F=\mathrm{Id}+u\) with small periodic displacement, then
\(\|F^2-\mathrm{Id}\|_\infty\ge (2-\|du\|_\infty)\|u\|_\infty\)
for the small lifts, violating maximality for any nonidentity \(F\).

After common constant scaling of the lengths, the base Ricci eigenvalues are below one. Use the projective metrics (SD1) on this base. The first-variation argument of SD applies verbatim, proving unmarked nonisometry for sufficiently small positive \(\epsilon\). Full projective bracket span holds at a chosen point for all but finitely many \(\epsilon\). Indeed the vertical curvature brackets have highest coefficients \(\epsilon^2 Y_{[S_j,S_i]}\), spanning the skews. Bracketing one with a lift has highest coefficient a nonzero symmetric commutator at degree three. Further vertical brackets therefore allow a choice of eight fields with a nonzero leading determinant coefficient. Lower-order connection terms do not change that coefficient. The analytic bracket and TR argument of SD gives the same classification.

### 4.3. One scalar records the unit geodesic flow of the base

Interpolate to the product by multiplying all \(f_i\) and \(\epsilon\) above by a common real parameter \(s\in[0,1]\). The base symmetry exclusion, nonisometry, bracket span and horseshoe persist near \(s=1\). For triviality of the isometry group use again maximal displacement and smooth compactness. The constant-\(z_0\) slice remains totally geodesic. In (PB1) allow the polynomial background to have coordinate degree \(16b+1\), increasing the fixed digit ratio \(B\) if needed. The estimates in PB use only a fixed degree bound and the hierarchy of the \(\lambda_i\), unchanged by common rescaling.

At each such metric, for almost every background the list of odd derivatives
\[
              v\longmapsto
                \left(\left.\frac{d^{\,2j+1}}{dt^{\,2j+1}}
                      f(\gamma_v(t))\right|_{t=0}\right)_{j=0}^{4b-2}
\]
is injective on the base unit tangent bundle. Here \(\gamma_v\) is the base geodesic with initial unit vector \(v\). In fact the target dimension \(4b-1\) exceeds the dimension \(4b-2\) of the space of pairs of unit vectors. At distinct base points use independent jets of order \(8b-3\) as in SD §2. At a common base point with distinct unit vectors \(v,w\), the leading jet coefficient at each odd order \(k\) is \(v^{\otimes k}-w^{\otimes k}\ne0\). The difference map is thus a submersion in the coefficients at every distinct pair, so the coincidence set projects to measure zero. The ordinary gradient separation in SD holds simultaneously. Thus the full scalar trajectory map on the compact unit bundle conjugates the geodesic flow to translation of its scalar signals.

The determinant bound of PB at the product continues to this path of metrics. For precision, around each real \(s\in[0,1]\) the same relative resolvent estimate of §2.3 gives a local complex neighborhood for fixed \(t_*\). By compactness and uniqueness these give a bounded holomorphic heat family on a thin symmetric complex neighborhood of the segment. Use a simply connected thinner neighborhood and a conformal disk coordinate taking \(s=0\) to zero and the real interval into the real diameter, by reflection symmetry. On the compact segment the coordinate and its inverse have bounded derivatives. Hence (PE6) gives the same real logarithmic integral bound as before. Fubini now supplies the scalar separation, signal conjugacy and PB for parameters near one.

Finally the horizontal unit geodesics upstairs project onto all base unit geodesics. For every smooth competitor the minimal-fiber submersion in SD followed by projection is also a Riemannian submersion onto this base. Its horizontal unit geodesics give exactly the same scalar signal system. Entropy cannot increase under a continuous factor map of compact flows, so every such competitor has positive geodesic entropy. The proof of PD still applies. Indeed if the diagonal frame coefficients in a coordinate pair are \(A,B\) and the base volume density is \(v\), divergence freedom gives \(\partial_s(vA)=\partial_t(vB)=0\). Therefore \(A/B\) is separated on each such two-torus, as required. This completes PC. \(\square\)

## 5. All clocks, without exceptional times

There are two ways to remove exceptional times while retaining an exponential lower bound.

**Flat binary case.** On the rectangular flat tori at the end of §3 the scalar proof already works at every \(t\ge t_*\) directly. At any \(t>0\), the words at gaps \(kt\), \(k=\lceil t_*/t\rceil\), are obtained by inserting blanks. Thus \(V(kN)\ge e^{cN}\) for large \(N\), giving a positive exponential rate for every fixed \(t>0\).

**A dual product.** Take two independent copies of the five-dimensional example PC, with the second metric rescaled so that the time on the original copy is \(\rho t\). Use two binary experiments as a single four-letter product experiment. For almost every \(\rho>0\), every individual time \(t>0\) forces exponential jump growth for concentrated placements, with the rate available in PB. A four-letter law in dimension ten thus combines point–line ambiguity, forced positive geodesic entropy and an all-clock placement obstruction.

To prove this assertion fix a small \(\eta>0\) in (PE7)–(PE8) and compact positive intervals for \(t,\rho\). Enlarge the clock interval to \(I\) containing all \(t,\rho t\) under consideration. At level \(m\) the set of ratios \(u/v\) with \(u,v\in E_m(I)\) is covered by \(O_I((D R^{2+\eta})^2)\) intervals of length \(O_I(e^{-R^\eta})\), since division is Lipschitz on \(I^2\). Their total lengths are summable. For almost every \(\rho\), eventually every \(t\) has at least one of \(t,\rho t\) good at that level. Apply (PE8) with the binary word length from §3 to the corresponding observed marginal. The hidden jumps for both marginals are the same jumps. Exhaust the intervals and use countably many \(\eta\downarrow0\). The four-letter law is cyclic on each product because its marginals give all base multipliers by the gradient calculation and the separate projective fields raise in the two factors. The product proof of [TM](transplant.md) then gives the four marked choices and minimal-fiber descent onto one of them. The geodesic entropy claim follows from the same descent and §4. No all-clock claim for the single nonproduct binary model is needed here.

## 6. A reversible obstruction with arbitrary stationary tails

This last conclusion uses different hypotheses. In the mixed-time experiment it is possible to exclude even locally finite site kernels with **no** uniform degree bound and **no** restriction on stationary masses. The hidden kernels here must be reversible, and one extra likelihood will be allowed to vanish.

**Proposition PR.** Suppose a closed connected heat model has full word span, and a measured probability \(a\ge0\), not identically zero, satisfies the following condition. No nonzero finite Laplace spectral sum \(v\) satisfies
\[
                 |v|^2\mu\ll a\mu,\qquad
                       \int_{\{a>0\}} |v|^2/a\,d\mu<\infty .
                                                                    \tag{PR1}
\]
Here \(\mu\) is normalized volume. For any infinite set of measured positive gaps there is no countable stationary reversible realization with a finite union of successors at each individual site.

**Proof.** Use only word columns beginning with a positive wait. They are dense in the continuum word span. For example, varying the leading integer multiple of one measured step supplies the identity in strong closure on each input by spectral approximation, using injectivity. Reversal and concatenation compute all their inner products also on the hidden side, since every hidden step is self-adjoint in stationary probability. Thus there is a unital isometry \(J:L^2(M)\to\ell^2(\pi)\), intertwining each measured heat step with the hidden step and satisfying
\[
                  \langle u,M_a u\rangle
                     =\sum_x\pi_x a_x |(Ju)(x)|^2
\]
for every \(u\), where \(a_x\) is the hidden probability of that letter. The last identity inserts the letter between two positive waits. Delete zero-mass sites.

For each site let \(v_x\) represent evaluation \((Ju)(x)=\langle v_x,u\rangle\). This vector has mean one. It has finite spectral support, since all \(e^{s\Delta}v_x\) for measured \(s\) belong to the finite span of \(v_y\) over its successor set, by intertwining. Infinite support would give independence for every finite list of distinct positive times by the argument of PD. If \(a_x>0\), then
\[
                \pi_x a_x |\langle v_x,u\rangle|^2
                                          \le\int a|u|^2\,d\mu .
\]
Testing on the zero set and then on \(u=v_x/a\) truncated to \(a\ge1/k\) gives (PR1), a contradiction. Some \(a_x>0\) must exist by equality of the one-letter probability. \(\square\)

For a smooth illustration one can take \(a\) zero on a nonempty open set, using unique continuation for finite spectral sums. There is also an analytic example on each of the dual families above. With the metric fixed, choose a periodic real analytic function \(\phi(x_2)\) such that the hypersurface
\[
                              x_1=\phi(x_2)\pmod{2\pi}
\]
is a uniqueness set for all finite Laplace spectral sums. Then \(a=(1-\cos(x_1-\phi(x_2)))/4\) has the desired property, since vanishing quadratically in the transverse variable forces any continuous \(v\) in (PR1) to vanish on the hypersurface.

For existence work in the real Banach space of periodic functions holomorphic on a fixed strip and continuous and bounded on its closure, real on the real axis. For each finite initial spectral space of dimension \(n\), injectivity of restriction is open by a finite nonsingular evaluation matrix. It is dense as well. Choose \(n\) evaluation points making that matrix nonsingular with pairwise distinct second angles. This is possible by linear independence on every open set, using analyticity of the manifold and eigenfunctions. Interpolate their first angles at those second angles by a trigonometric polynomial. From any proposed graph vary linearly toward this polynomial, keeping all other coordinates of those points fixed and replacing their first angles by the varying graph. The determinant is real analytic in the interpolation parameter and nonzero at its end, hence nonzero arbitrarily near its start. Baire intersection gives the claimed graph, simultaneously for either sign by a finite intersection. To add the likelihood keep half of the old alphabet probabilities, then use \(a\) and \(1/2-a\). The old multipliers remain in the new linear span, and the added marks are basic. Thus the dual construction and cyclicity are retained. The two alternatives PR and PB address different hidden hypotheses. Neither excludes arbitrary heavy-tailed nonreversible witnesses for a single positive tick.

## 7. Reversible propagation without any zero set

In fact the special zero likelihood in §6 can be discarded. Locality reaches the whole spectral propagation problem in the reversible case.

**Theorem PF.** Suppose all hidden steps for an infinite set \(S\) of positive gaps are self-adjoint in the common stationary probability. Suppose each positive-mass site has only finitely many possible successors in the union. Write \(B_j(x)\) for its \(j\)-step ball in this union. No uniform degree, tail estimate or accumulation-point hypothesis is required. Every measured mark of a closed connected ordinary heat realization has finite spectral support. More precisely, for the reached space write
\[
 W_m=\operatorname{span}\{K_{s_0}M_{i_1}K_{s_1}\cdots
                                 M_{i_l}K_{s_l}1:
                        0\le l\le m,\ s_j\in S\}.
\]
Then \(\dim W_m\le |B_{m+1}(x)|\) at **every** positive-mass site \(x\). The same bound holds with all nonnegative continuum gaps allowed. For a starting reached eigenspace of dimension \(r\), every vector obtained by at most \(m\) mark multiplications with arbitrary spectral multipliers interspersed, including both endpoints, lies in a common space of dimension at most \(r\sup_x|B_{m+1}(x)|\).

**Proof.** Construct the unital isometry and evaluation vectors \(v_x\) of §6, working in the reached continuum space if necessary. Besides the blank identity, the construction gives
\[
       K_s v_x=\sum_y P_s(x,y)v_y,\qquad
       M_i K_s v_x=\sum_y P_s(x,y)a_i(y)v_y .                    \tag{PF1}
\]
Indeed \(J K_s M_i=P_s D_i J\) on strict-future words by prefixing one mark and a positive wait. Extend by continuity, then take the \(x\)-coordinate and use continuum self-adjointness of the individual factors. No claim that \(J M_i=D_iJ\) is needed.

By the first identity and locality each \(v_x\) has finite spectral support as in §6. On those finitely many energies arbitrary diagonal multipliers are exact linear combinations of the measured \(K_s\). To see this, a nonzero linear combination of \(k\) distinct real decaying exponentials has at most \(k-1\) real zeros, by dividing out its first term and applying Rolle's theorem inductively. Thus the sampled evaluation matrix on any \(k\) distinct times is invertible. Each \(v_x\) has constant component \(1\), so interpolation in the second identity reaches \(M_i1\) in the span of its neighbors, proving finite spectral support of every observed letter.

For any spectral multiplier \(A\), both \(Av_x\) and \(M_iAv_x\) lie in the same one-step span by (PF1). Starting at \(v_x\), select its constant component in the first rightmost operation, then iterate, using one last blank for the leftmost multiplier. This proves the ball bound. For an arbitrary starting energy choose \(r\) sites whose evaluation vectors project to a basis there. They exist since the evaluation vectors span densely. Isolate the energy in the first operation and use the same propagation from all \(r\) sites. \(\square\)

Thus the nonconstant sensors in PD, including PB and PC, exclude **all** locally finite mixed reversible realizations for any infinite time set. The same argument applies to directed controls if for each used step its stationary adjoint is available as another control realizing the identical continuum step, since reversed inner products can then use these controls.

## 8. Exact invisibility on every finite set in the unrestricted directed problem

There is a directed variant that gives a necessary condition on all possible heavy-tailed counterexamples. It uses a nondegenerate interval of measured positive times. Assume a countable realization with common stationary law, locally finite union of successor sets, and no zero-mass sites. No commutation of hidden steps, adjoint control or tail bound is required.

Let \(\mathscr F\) be the algebraic span of the unit and all hidden strict future columns, meaning lists of \(P_sD_i\) applied to \(1\), allowing blank letters. Write \(\mathscr F_C\) for the continuum counterpart. Substitution of the continuum operators gives a well-defined surjection \(R:\mathscr F\to\mathscr F_C\). Indeed if a hidden future combination vanishes, test it against the formal reversals of all future words using forward hidden steps in reverse formal order. The same continuum combination is then orthogonal to the continuum future span, so vanishes. Put \(\mathscr D=\ker R\). Equivalently these are the future combinations annihilated by all such past tests. They form a subspace invariant under all prefixes \(P_sD_i\).

**Theorem PA.** If there is a finitely supported signed row annihilating \(\mathscr D\) but not \(\mathscr F\), then a finitely supported signed row represents the continuum stationary mean on all of \(\mathscr F\). Consequently every mark has finite spectral support, and for some fixed finite set \(F_*\) of sites,
\[
                          \dim W_m\le |B_{m+1}(F_*)|
                           \quad(m\ge0).                           \tag{PA1}
\]
In particular, for any locally finite directed realization of the mixed PD experiment and **every** finite site set \(F\),
\[
                           \mathscr D|_F=\mathscr F|_F .           \tag{PA2}
\]
Every prescribed future word can be reproduced exactly on \(F\) by a signed combination with zero continuum future vector. Equivalently one may lift the prescribed continuum future vector by a signed future combination vanishing identically on \(F\). The analogous necessity holds in reverse time for locally finite predecessor sets.

**Proof.** Multiplying the row on the right by a signed future list with nonzero tested value gives a finitely supported row \(c\) annihilating \(\mathscr D\) and with \(c1=1\) after normalization. Prefix invariance justifies the annihilation. Thus it defines an algebraic functional \(\ell\) on \(\mathscr F_C\). No continuity of this functional is assumed.

**Finitely many translated functionals at late times.** Denote \(\ell_t=\ell K_t\) for \(t\) a finite sum of measured times. Represent it by the finite row \(cP_{s_1}\cdots P_{s_r}\) for any decomposition \(t=s_1+\cdots+s_r\). These rows may differ on the ambient site space but agree on \(\mathscr F\). Over a nondegenerate measured interval \((a,b)\) with \(0<a<b\), the functionals \(\ell_s\) span a finite-dimensional space, since the corresponding rows are supported on a common finite neighborhood of \(\operatorname{supp}c\).

Choose a nonempty open subinterval \(I\subset(a,b)\) on which the span \(E=\operatorname{span}_{s\in I}\ell_s\) has least possible dimension. Every nonempty open subinterval of \(I\) still spans \(E\). For \(t,t'\in(a,b)\) at distance less than the length of \(I\), the spaces \(E K_t,E K_{t'}\) coincide. Their common subinterval of indices in \((I+t)\cap(I+t')\) already spans both by translating the preceding minimality property. Chaining intervals gives independence of \(t\) in \((a,b)\). By commutation **on the continuum**, the same holds for \(E K_{t_1}\cdots K_{t_n}\) independently of the \(n\) choices in \((a,b)\). These spaces stabilize with \(n\), since the intervals \((na,nb)\) and \(((n+1)a,(n+1)b)\) overlap for all sufficiently large \(n\). Their common finite-dimensional space \(E_\infty\) therefore contains \(\ell_t\) for every sufficiently large real \(t\). A fixed basis of actual translates gives a common finite set supporting representatives of that space.

**Recovering the actual stationary mean.** For any finite set of tested future lists choose a finite probability vector with positive weight on every gap appearing in them, adding a measured gap if needed. Denote the corresponding averages of the steps by \(P_*,K_*\). Each recurrent class of \(P_*\) gives exactly the same output law under these independently randomized control times, with the control labels included. Indeed all positive-mass sites belong to positive recurrent classes. Each class is closed under every selected step and its normalized restricted probability is invariant under each, using stationarity and absence of incoming stationary mass. The continuum law with recorded independent controls is mixing since the total time between separated blocks is at least the number of intervening steps times the smallest selected positive gap. It is therefore extremal among stationary laws. Its decomposition over hidden classes proves the assertion. Conditioning on each finite control pattern now gives the desired continuum mean of the tested lists in every class.

The Cesàro averages of \(cP_*^n\) hence converge on the selected hidden lists to their continuum means by the countable positive recurrent Markov theorem, since \(c1=1\). On the continuum they represent \(\ell K_*^n\), which is in \(E_\infty\) for all sufficiently large \(n\) by the expansion into late total times. Finite-dimensional subspaces restricted to finitely many tests are closed. The stationary mean thus agrees with an element of \(E_\infty\) on every chosen finite list of tests. It lies in \(E_\infty\) on the entire algebraic future space, by finite-dimensional linear consistency. This proves the finite-row claim.

Use that row with support \(F_*\) for the continuum Gram matrix of any finite family of strict future vectors of depth \(m\), dropping terminal blanks on the unit. Prepend a fixed positive blank before the reversed left half so the whole hidden list is a strict future, leaving its continuum mean unchanged. Cut at the join. The possible sites there lie in \(B_{m+1}(F_*)\), giving (PA1). The infinite spectral support argument of PD now excludes every such row for its nonconstant sensors. If (PA2) failed on some \(F\), elementary finite-dimensional separation would furnish exactly the excluded row. This proves PA. \(\square\)

The interval assumption in PA can be replaced by closure of the measured set under addition. Then all positive translates in the proof are represented by one-step rows and no stabilization argument is necessary. In both cases (PA2) is a structural necessity. It does not by itself exclude heavy-tailed nonreversible models.
