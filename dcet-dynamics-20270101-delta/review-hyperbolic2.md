# Stable leaves from Lipschitz curves and the exact toral threshold

The estimates in [H and HU](seeds2.md) and [HR](hyperbolic2.md) hold under their respective assumptions. In the linear toral class the first step admits even singular Lipschitz competitors. The final step has a sharp threshold, with different integer and fractional endpoints. The order \(d\) obstruction extends to every dimension and every smaller real order at least one.

## 1. Checks on the Anosov arguments

1. The local product in (H3) needs only transversality of the plaques, not differentiability of their transverse dependence. For asymptotically periodic centers without transitivity, the original orbit segment after a near return is replaced by repetition of the return block. The shadow of the resulting sequence and the periodic shadow of the block remain within the sum of the two tolerances after the join. Taking this sum below the plaque radius gives the asserted exponential convergence.
2. In the exchanged path in H3 the terminal first-path diameter is at least \(\epsilon\), and the opposite path at the resonant index has diameter strictly below \(\epsilon/32\). The small-diameter alternative of E2 therefore applies. The exchanged normalization uses a factor \(\mu\lambda^n\ge\mu\lambda^N\). In H4 the derivative of the polynomial factor removes the possible past growth after division by the exponentially small displacement. The moving covectors in the finitely many fixed charts range over compact sets. Consequently the finite polynomial approximation applies uniformly on these tests. Projection off the Taylor evaluation space cannot decrease the covariance lower bound on unit vectors in the projected space.
3. In HU the three plateau radii work with the displaced net centers. An early hit within \(8q\) is on the largest plateau. Otherwise the middle support misses every early hit, and every later hit within \(2q\) lies on the middle plateau. If neither case occurs the smallest support is free of second-path hits. The \(50q\) exclusions leave room for the largest support and the nearest-net discrepancy. For the stable displacement test the second path is within \(o(q)\) of the first throughout the truncated matched window. This is what permits a localized linear coordinate on the smallest plateau.
4. In HR3 the stopping balls need not be nested. At each move the new center belongs to the preceding ball, so at most twice the diameter allowance is lost from the discrepancy per move. A nearby lift through the representative's local inverse is all that is used to control its small-ball images. The estimate on the Taylor remainder of the other competitor is on the representative ball, using its center and the nearby quantized center. The rank exponent can be chosen independently of the small spatial exponents: the future horizon and the initial excluded past length are linear in \((\eta_j+\zeta)N\), and the exponential periodic-point count only fixes the constant multiplying this quantity in \(-\log q\). This permits separating the successive \(\eta_j\) before choosing \(\zeta\). The Gaussian estimates are unconditional inclusions on bounded seed classes, not computations with a conditioned Gaussian law.
5. In HR4 the terminal graph is obtained by a mixed boundary condition. In the weighted sequence norm the two geometric ratios are \(e^{up}\|A_E\|\) and \(e^{-up}\|A_F^{-1}\|\). Both are strictly below one. Thus the small nonlinear Lipschitz constants can be chosen independently of the number of blocks, including for generalized eigenspaces. For (HR8) a fixed initial and final number of blocks can be lost, since the source displacement is bounded below and the inverse Lipschitz constants for those times are fixed. Finally the periodic Jacobian argument in HR5 uses \(\int |\det DT^n|\,dV=V(M)\), with no invariant volume assumption. It really gives \(v_P\le(d-1)u_P+\epsilon\).

The main improvement below uses linearity of the stable foliation. It makes no assertion of a singular-competitor extension of HR for arbitrary nonlinear Anosov maps.

## 2. One analytic seed and the theorem

Fix the standard sine-cosine embedding of \(\mathbb T^d\) and the Gaussian law of H1, with a smooth deterministic mean. The mean may be zero for an analytic seed. The following statements hold almost surely **simultaneously** for all hyperbolic integer torus automorphisms \(A\), all discounts in the stated range and all competitors described below. Write
\[
 u=\log\rho(A),\quad v=\log\rho(A^{-1}),\quad
 b_* =\min_{|\gamma|>1,\ \gamma\in\operatorname{spec}A}\log|\gamma|,
 \qquad 0<a=-\log\lambda<b_*.
\]
Let \(p\) be one less than the largest Jordan block size at modulus \(e^u\), and define \(W=\sum_{j\ge0}\lambda^j f\circ A^j\). For a real order \(\sigma\ge1\), use ordinary \(C^r\) at integers \(r\), and \(C^{l,\alpha}\) for \(\sigma=l+\alpha\) with \(0<\alpha<1\). At integers the forward rigidity implication holds even with \(C^{r-1,1}\) instead of \(C^r\), including Lipschitz when \(r=1\).

**Theorem JT.** The assertion
\[
   W-\mu W\circ S\in C^\sigma
    \quad\Longleftrightarrow\quad
   (\mu,S)=(\lambda^m,A^m)\quad(m\ge1)                           \tag{JT1}
\]
for **all** \(C^\sigma\) self-maps \(S\), \(0<\mu<1\), holds precisely in the following range:
\[
 \boxed{\quad
 \sigma u>a+v\quad\text{or}\quad
 \sigma u=a+v\ \text{ and }\ (\sigma\in\mathbb N\ \text{or}\ p>0).
 \quad}                                                         \tag{JT2}
\]
There is no local rank hypothesis. The first step needs only that \(S\) and the residual are Lipschitz. It forces \(\mu=\lambda^m\) and
\[
              S A^{-m}(x)=x+\psi(x)\pmod{\mathbb Z^d},
                 \qquad \psi:\mathbb T^d\to E^s_A              \tag{JT3}
\]
with \(\psi\) Lipschitz. The second step tests this stable displacement.

### 2.1. Intrinsic recognition of stable curves

**Lemma.** Almost surely \(W\) is Lipschitz along a Lipschitz parametrized curve on a compact interval exactly when the curve lifts into an affine stable space. This is simultaneous over all curves, with no bound on their number or complexity.

For a unit vector \(w\in E^u_A\), \(z\in\mathbb T^d\), consider the bilateral increment
\[
  L_{z,w}(t)=\sum_{l\in\mathbb Z}\lambda^l
       [f(A^l(z+t w))-f(A^l z)],\qquad 0\le t\le1/8.
\]
On compact discount intervals in the allowed range choose \(a<b<b_*\) uniformly. The omitted negative tail beyond \(-n\) is \(O(\|f\|_{C^1}e^{-(b-a)n})\), and the positive tail beyond \(n\) is \(O(\|f\|_\infty\lambda^n)\). With \(\|f\|_{C^1}\) bounded, these increments are uniformly Hölder in \((z,w,\lambda)\) with values in the uniform norm. Indeed the finite middle sum is Lipschitz in these parameters with constant \(O(e^{Cn})\), and one balances the two errors by taking \(n\) proportional to the log inverse separation.

Almost surely none of the bilateral functions vanishes identically. For any fixed \(K\), apply the one-path rank lemma [E2](seed.md) at depth \(n\) to \(t\mapsto A^{-n}(z+t w)\). Its normalized increments are precisely the bilateral sum cut off below \(-n\). The terminal arc has fixed diameter and backward contraction is uniform. The rank lemma uses only the displayed diameter bounds there, finite short periodic sets and the coefficient law. Its uniform lower covariance bound passes to the bilateral increments at the same \(K\) parameters for sufficiently large \(n\), since the tail estimate holds in mean square. Cover \((z,w,\lambda)\) by \(O(\epsilon^{-C_0})\) representatives so that increments differ by \(O(\epsilon)\) on a bounded seed class. Here \(C_0\) is independent of \(K\). The probability of an identically zero increment anywhere on this class is bounded by \(C_K\epsilon^{K-C_0}\) using the Gaussian density at the representatives. Take \(K>C_0\), send \(\epsilon\) to zero and exhaust the discount and seed classes. There are only countably many matrices.

Now lift a Lipschitz curve \(\gamma\) to \(\mathbb R^d\). If it is not contained in an affine stable space, let \((c,q)\) be the largest expanding growth pair present in its derivatives on a positive-measure set. In real Jordan coordinates order the pairs lexicographically by log modulus \(c>0\) and polynomial degree \(q\). More precisely use the filtration of subspaces
\[
             F_{c,q}=\{v:|A^n v|=O((1+n)^q e^{cn})\}.
\]
Choose the smallest such subspace containing the derivative almost everywhere. Absolute continuity puts all curve differences there. At some interior differentiability point the derivative \(v_0\) has exact order \(n^q e^{cn}\), bounded above and below up to fixed factors by Jordan form. Set \(x=\gamma(t_0)\), \(h_N=1/|A^N v_0|\). Along a subsequence, \(A^N x\to z\) modulo the lattice and \(A^N h_N v_0\to w\), a unit unstable vector.

The normalized increments
\[
          \lambda^{-N}[W(\gamma(t_0+h_N t))-W(x)]
\]
converge uniformly on \([0,1/8]\) to \(L_{z,w}(t)\). For fixed \(l=j-N\), linearization of the curve at the chosen point costs \(o(h_N)\) inside \(F_{c,q}\), whose image at time \(N+l\) is \(o(1)\). For \(-N\le l<0\) the absolute normalized summands are bounded by \(C e^{(c-a)l}\), using \((1+N+l)^q/(1+N)^q\le1\). Positive lags have a geometric majorant. This proves the convergence. If the restriction were Lipschitz the normalized increments would tend to zero since \(c>a\), a contradiction. Stable curves do give Lipschitz restrictions by summing the contracting estimates.

### 2.2. The first test without invertibility

Suppose \(S\) and \(W-\mu W\circ S\) are Lipschitz. The curve lemma applied to the image of each stable segment shows that \(S\) carries it into an affine stable leaf. Lift
\[
             \widetilde S(x)=B x+g(x),
\]
with \(B\) an integer matrix, possibly singular, and \(g\) periodic Lipschitz. Write \(P_u\) for the unstable projection. For \(v_0\in E^s_A\) the projection of \(t Bv_0+g(x+t v_0)-g(x)\) vanishes for all real \(t\). Boundedness gives \(B E^s_A\subset E^s_A\), then \(P_u g\) is constant along stable leaves. They are dense: any integer covector annihilating the stable space would tend to zero under powers of \(A^{-t}\), the inverse transpose, impossible for a nonzero lattice vector. Equivalently all nonconstant Fourier coefficients of the periodic function \(P_u g\) vanish by its translation invariance. Thus
\[
             \widetilde S(x)=B x+c_0+g_s(x),
                        \quad g_s(x)\in E^s_A.
\]

Repeat the first test H3 with this representation. Here are the only changes. Fix \(B\), bound \(|c_0|\) and the Lipschitz norm of \(g_s\), and partition witnesses at depth \(N\) by the discount pair, the source center \(x\), \(c_0\) and the single value \(g_s(x)\) at mesh \(e^{-QN}\). There are \(O(e^{C_Q N})\) cells. The source is fixed. On the representative disk of radius \(O(e^{-bN})\), two maps in a cell differ by a constant vector of size \(O(e^{-QN})\) and a stable vector of size \(O(e^{-bN})\). The first costs \(O(e^{-aQN/B_+})\) in \(W\) by (H4), the second only \(O(e^{-bN})\) by stable contraction. Taking \(Q\) large gives the exponential precision margin for a Lipschitz residual without a competitor jet. The two-path construction, including its exchange at the first large image, needs only a Lipschitz bound for \(S\). Thus H3's Gaussian estimate with \(K\) fixed sufficiently large yields (H5) simultaneously for all the stated maps. Exhaust the countable choices of \(B\) and the bounded classes as there.

Put \(H=S A^{-m}\). Since \(A^j Hx-A^j x\) tends uniformly to zero on the torus, from a fixed large \(J\) take its unique small lift \(d_j(x)\) near zero. Then \(d_{j+1}=A d_j\), since both representatives are small, and the lifts are bounded. Hence \(d_J\) takes values in \(E^s_A\) and \(\psi=A^{-J}d_J\) gives (JT3) with exactly the regularity of \(H\).

### 2.3. A localized Fourier obstruction at equality

Write \(A^*\) for the transpose. Almost surely, simultaneously for every nonzero integer vector \(k\), every allowed \(A\) and all the discounts,
\[
                 c_k(\lambda)=\sum_{l\in\mathbb Z}
                  \lambda^{-l}\widehat f((A^*)^l k)\ne0.          \tag{JT4}
\]
The orbit of \(k\) escapes exponentially in both directions, because it is integral, nonzero and hyperbolic. The sum and its first discount derivative converge uniformly on compact discount intervals by rapid Fourier decay, with bounds by a fixed high smooth norm on each interval. The two real coordinates have a uniformly nondegenerate Gaussian law. Indeed the real and imaginary character tests at \(k\) are finite polynomials in the sine-cosine embedding. Their contributions to the two coordinates of (JT4) form an invertible matrix independent of the discount, since the orbit of \(k\) meets neither \(k\) again nor \(-k\). Cauchy–Schwarz on these two finite coefficient combinations gives the covariance lower bound. On a bounded smooth norm class, a zero would give size \(O(\epsilon)\) at one of \(O(1/\epsilon)\) grid points. The unconditional density bound is \(O(\epsilon^2)\) per point. This proves (JT4) after countable exhaustion.

Assume (JT3) with \(\psi\not\equiv0\). Subtracting the first \(m\) terms and changing variables gives
\[
              G(x)=W(x)-W(x+\psi(x))\in C^\sigma .
\]
Use the same class for \(\psi\), with the indicated Lipschitz variant at integer orders. Let \(-w\) be the largest stable log modulus active in the values of \(\psi\), and \(q\) the maximum Jordan degree there. Thus \(0<w\le v\). On the finite-dimensional span of the values the maps \((1+N)^{-q}e^{wN}A^N\) are bounded. Along a subsequence they converge to a linear map nonzero on that span, so
\[
              (1+N)^{-q}e^{wN}A^N\psi\to\Psi\not\equiv0
\]
in the relevant norm. Choose \(k\in\mathbb Z^d\) such that \(k\cdot\Psi\not\equiv0\) and \(|(A^*)^N k|\asymp(1+N)^p e^{uN}\). Each failure excludes a proper linear subspace by Jordan form, and two proper linear subspaces cannot cover the lattice. Choose a smooth multiplier \(g\) with \(\int g\, k\cdot\Psi\ne0\).

Whenever \(\sigma u>a+w\), or equality holds with \(\sigma\) integral or \(p+q>0\), one has
\[
  \frac{e^{(a+w)N}}{(1+N)^q}\,
       \widehat{gG}((A^*)^N k)\longrightarrow0 .                 \tag{JT5}
\]
Indeed Fourier coefficients of a \(C^{l,\alpha}\) function are \(O(|n|^{-l-\alpha})\), by translating the derivative through a half phase in a largest frequency coordinate. At integer order \(r\), even \(C^{r-1,1}\) gives \(o(|n|^{-r})\) by integration of the last Lipschitz derivative along coordinate lines and the Riemann–Lebesgue lemma for its bounded weak derivatives. At fractional equality a positive polynomial degree in the frequency or the normalization suffices.

We compute the same limit directly. The contribution of seed frequency \(m'\ne0\) at time \(j\ge0\), before normalization, equals
\[
 \lambda^j \widehat f(m')\,
 \widehat{\left[g(x)(1-e^{2\pi i m'\cdot A^j\psi(x)})\right]}
                   \big((A^*)^N k-(A^*)^j m'\big).                \tag{JT6}
\]
The bracket has uniform norm at most \(C|m'|(1+j)^q e^{-wj}\). Its regularity norm is bounded by \(C(1+|m'|)^B(1+j)^q e^{-wj}\) for a fixed finite \(B\), by the chain rule, using the integral expression for the exponential difference to retain one decaying factor. These estimates apply also at integer Lipschitz endpoints.

Set \(l=N-j\). For fixed \(l,m'\), the normalized bracket converges uniformly after including the discount and scaling in (JT5), to
\[
                 -2\pi i\lambda^{-l}g(x)
                              \,m'\cdot A^{-l}\Psi(x).
\]
Thus nonzero difference frequencies in (JT6) contribute zero in the limit by Riemann–Lebesgue, since the difference is \((A^*)^{N-l}((A^*)^l k-m')\). The zero frequency occurs exactly for \(m'=(A^*)^l k\).

For clarity, the interchange of this limit and the frequency and lag sums is the delicate endpoint issue. For \(l\le0\) the normalized terms are bounded in absolute value by
\[
 C |\widehat f(m')| |m'|(1+|l|)^q e^{(a+w)l},
\]
a summable family. For \(l>0\) and \(|m'|>c e^{ul}\), the same uniform-norm estimate without the polynomial factor gives a summable family by rapid Fourier decay. Take \(c>0\) sufficiently small. For the remaining region \(l>0,\ |m'|\le c e^{ul}\), the difference frequency has magnitude at least \(c'(1+N)^p e^{uN}\) for all large \(N\), by the upper bound on \(\|(A^*)^{N-l}\|\) and the choice of \(k\). **Sum this region with fixed \(j,m'\), not fixed \(l,m'\).** Its normalized terms are dominated by
\[
 C |\widehat f(m')|(1+|m'|)^B(1+j)^q e^{-(a+w)j},
\]
since \(e^{(a+w-\sigma u)N}(1+N)^{-q-p\sigma}\) is bounded. Each tends to zero by the same strict, polynomial or little-oh gain as (JT5). Dominated convergence completes the interchange. The limit of (JT5)'s left side is therefore
\[
                  -2\pi i\, c_k(\lambda)\int g\, k\cdot\Psi,
\]
nonzero by construction. This contradiction proves rigidity in every case of (JT2). Conversely the asserted iterates always give finite telescoping sums.

### 2.4. Sharpness and all dimensions

Choose a small nonzero vector \(w_0\) in a real eigendirection or real eigenplane of stable modulus \(e^{-v}\), with no generalized component. The false candidate \(Sx=Ax+w_0\), \(\mu=\lambda\), leaves after the initial term a sum of translated differences. Its \(j\)-th discounted summand has derivatives of order \(l\ge0\) bounded by
\[
                C_l (1+j)^{pl} e^{(lu-a-v)j}
\]
by the mean-value theorem for the seed derivative. For \(\sigma u<a+v\), interpolation of consecutive derivative bounds proves convergence in the desired class, including integer orders. At noninteger equality \(\sigma=l+\alpha\) with \(p=0\), the change of the \(l\)-th derivative at separation \(t\) is bounded by
\[
 C\sum_{j\ge0}\min(e^{-\alpha uj},\ t e^{(1-\alpha)uj})
                      \le C' t^\alpha
\]
by splitting at \(\log(1/t)/u\). This proves failure in all cases outside (JT2). The example works for every smooth seed.

For every integer \(d\ge2\), determinant one in absolute value implies \(v\le(d-1)u\), hence \(du>a+v\). For every real \(1\le\sigma<d\) take the inverse of the companion automorphism of
\[
                             z^d-Mz^{d-1}+1
\]
for sufficiently large integer \(M\). Scaling by \(M\) gives a simple root near \(M\) in the original variable. Scaling by \(M^{-1/(d-1)}\) gives the remaining roots near this scale times the distinct \((d-1)\)-st roots of unity. Thus \(v=\log M+o(1)\), while \(u,b_*=(\log M)/(d-1)+o(1)\) for the inverse. Choose \(a=\gamma(\log M)/(d-1)\) with \(\max(0,\sigma-d+1)<\gamma<1\). Then \(a<b_*\) and \(\sigma u<a+v\). Hence **no single lower real order** suffices uniformly, already among mixing linear automorphisms and smooth false competitors.

The result identifies the generating map and discount from the scalar modulo the specified regularity whenever (JT2) holds. This recovers forward direction, since the only admissible pairs are positive iterates with the corresponding positive powers of the discount. All simultaneous probability claims here use the single analytic perturbation law and the countability of integer matrices. They do not require a separate draw for each matrix or each real regularity exponent.

## 3. What one gets before reaching the derivative threshold

**Corollary JTL.** In the toral class the scalar modulo Lipschitz functions already determines the exact discount and matrix in fixed torus coordinates, and the integral conjugacy class under arbitrary bi-Lipschitz identification. In particular the order \(d\) threshold concerns exact recognition of the supplied candidate, not the minimum regularity for classifying toral systems up to some conjugacy.

Indeed, among all Lipschitz candidates \((\mu,S)\) with Lipschitz residual, the largest \(\mu\) is \(\lambda\), and the induced integer matrix on first homology of any candidate attaining it is \(A\), by (JT3). Equivalently if one tests only torus endomorphisms, the successful candidates are exactly the prescribed positive iterates with their powers of the discount. A linear candidate has no freedom for a nonzero stable displacement once its induced matrix is fixed.

More intrinsically let \(W_A,W_B\) be two successful records, potentially with different seeds and discounts. Suppose a bi-Lipschitz homeomorphism \(F\) satisfies \(W_A-cW_B\circ F\in\mathrm{Lip}\) with constant \(c\ne0\). Then \(S=F^{-1}BF\) has Lipschitz residual for \(W_A\) at the discount of \(B\), by subtraction of that record's one-step equation. Reverse the roles. The discounts are positive integral powers of one another inside \((0,1)\), so they coincide. With \(L=F_*\in\mathrm{GL}_d(\mathbb Z)\), (JT3) gives
\[
                         L^{-1}BL=A .
\]
Thus the torus map induced by \(L\) is a conjugacy. This is a necessary conclusion of equality of the scalar classes. It does not identify arbitrary choices of the measurement seed under conjugacy. If the supplied identification and its inverse are of class \(C^\sigma\), the record error is of that class, and (JT2) holds, then (JT1) shows that \(F\) itself conjugates the maps.

**Directional information.** The same record reads off the whole expanding growth filtration used in §2.1. For any vector \(v_0\) with expanding growth pair \((c,q)\),
\[
  \operatorname{osc}_{0\le s\le t} W(x+s v_0)
      \asymp t^{a/c}\big(\log(1/t)\big)^{aq/c}
                     \quad(t\downarrow0),                       \tag{JT7}
\]
uniformly in the base point, with constants allowed to depend on the vector and source. For \(t=h_N=|A^N v_0|^{-1}\), the upper bound \(O(\lambda^N)\) follows by the same two geometric majorants as in §2.1. If the corresponding lower bound failed along any sequence of base points and depths, take convergent subsequences of \(A^N x\) and the normalized vectors. The bilateral increment on \([0,1/8]\) would vanish identically. For general \(t\) take the first \(N\) with \(h_N\le t\). The ratio \(h_{N-1}/h_N\) is bounded by \(\|A\|\), and the oscillation is squeezed between the two neighboring bounds. Finally \(t\asymp (1+N)^{-q}e^{-cN}\), proving (JT7). A Lipschitz additive error has size \(O(t)\) and leaves these orders unchanged, since \(c>a\). Thus the scalar distinguishes equal exponential growth with different Jordan orders as well as the stable space.

For example an integral linear source can be recovered before any search over smooth self-maps by testing only integer matrices and their positive discounts as above. The stable space and the directional exponents then provide independent checks from the geometry of the same function.

## 4. Exact recovery at the intrinsic roughness scale

The toral inverse can in fact start from a much weaker equivalence class than in JTL. For any continuous record \(V\), write
\[
              \omega_V(t)=\sup_{d(x,y)\le t}|V(x)-V(y)|.
\]

**Theorem JTR.** On the same probability-one event, after intersecting with one more full-measure event independent of any competitor, the following are equivalent for every Lipschitz self-map \(S\) and \(0<\mu<1\).

* \(\omega_{W-\mu W\circ S}(t)=o(\omega_W(t))\).
* For some integer \(m\ge1\), \(\mu=\lambda^m\) and \(S(x)=A^m x+\psi(A^m x)\) modulo the lattice, with any Lipschitz \(\psi\) into \(E^s_A\).

Consequently **the leading modulus alone as the error tolerance** is enough for the matrix and discount test. The input remains the scalar, since its own modulus supplies the normalization. Every additive error of modulus little-oh of this tolerance leaves the entire test unchanged. The tolerance is sharp as an order of magnitude: allowing big-oh makes the condition automatic for every Lipschitz candidate. No matrix, dimension exponent or discount needs to be known to set the tolerance.

**Proof.** Put \(h_N=e^{-uN}(1+N)^{-p}\). By Jordan form, \(\|A^j\|\le C(1+j)^p e^{uj}\) for \(j\ge0\). For inputs at distance \(O(h_N)\), the absolute normalized summands of their difference divided by \(\lambda^N\), indexed by \(l=j-N\), are bounded by a constant times
\[
             e^{(u-a)l}\quad(l<0),\qquad e^{-al}\quad(l\ge0).
\]
Summation and (JT7) on a fastest vector give
\[
  \omega_W(h_N)\asymp\lambda^N,\qquad
  \omega_W(t)\asymp t^{a/u}(\log(1/t))^{pa/u}.                   \tag{JT8}
\]
The second comparison uses the bounded ratios of consecutive scales. In particular composition with a Lipschitz map preserves the class of errors of strictly smaller modulus.

First observe that every displacement in the second bullet passes the test. The finite initial terms are smooth, hence negligible. For \(H(x)=x+\psi(x)\) the increments of \(W-W\circ H\) at scale \(O(h_N)\), normalized by \(\lambda^N\), have the displayed summable majorants by Lipschitz regularity. Each fixed-lag term tends to zero uniformly, because \(A^{N+l}\psi\to0\) uniformly by contraction. This proves the assertion.

For necessity, use the following two-path version of §2.1. Allow any bounded unstable vector in the bilateral formula, including zero. Almost surely
\[
        L_{z,w}(t)=\mu L_{z',w'}(t)\quad(0\le t\le1/8),\quad w\ne0
       \quad\Longrightarrow\quad
        \mu=\lambda^m,\qquad z=A^{-m}z'\quad(m\ge1).              \tag{JT9}
\]
In fact also \(w=A^{-m}w'\). For nonresonant compact parameter ranges and for resonant ones with initial separation at least a fixed positive number, use a sufficiently short fixed subinterval so that the first path has uniformly positive terminal diameter and, in the separated case, the resonant separation persists on the whole interval. Take bounds above on both vectors and below on \(|w|\). At finite depth use \(A^{-n}(z+t w)\) and \(A^{-n}(z'+t w')\) in E2 with coefficient \(\mu\). The equality \(\mu\lambda^s=1\) occurs at \(s=-m\) in the resonant case. The uniform covariance bound passes to bilateral differences exactly as before. The same polynomial-size parameter nets and arbitrary fixed Gaussian rank exclude equality. All restrictions are countably exhaustible. If instead only the vectors disagree after synchronization, subtract the equality at a rational interior parameter where the base points separate and restrict to a sufficiently short right subinterval. This proves the last assertion as well.

Fix a unit vector \(v_0\) of maximal growth pair \((u,p)\). Take a differentiability point \(x\) of the Lipschitz map \(S\), working in local lifts. Along any subsequence on which
\[
          (A^N x,A^N Sx,h_N A^N v_0,h_N A^N DS_x v_0)
                         \longrightarrow(z,z',w,w'),
\]
the limits of the normalized increments on the segment \(x+h_N t v_0\) are precisely the two bilateral functions. The last vectors are bounded, their limits unstable, and \(w\ne0\). Indeed for each fixed lag the image of the differentiability error \(o(h_N)\) is \(o(1)\), and the two geometric majorants above apply to both paths. The first bullet and (JT8) give the equality in (JT9). Since every subsequence admits such a further subsequence, \(\mu=\lambda^m\) and
\[
                     d(A^N Sx,A^{N+m}x)\to0
\]
at every differentiability point.

The pointwise conclusion almost everywhere suffices here. Write \(D(x)=\widetilde S(x)-A^m x\) on \(\mathbb R^d\). For almost every \(x\), the small-lift argument of §2.2 gives \(D(x)\in E^s_A+\mathbb Z^d\), with entry time allowed to depend on the point. The Lipschitz function \(P_uD\) therefore has values in the countable set \(P_u\mathbb Z^d\) almost everywhere. It is constant. Indeed on almost every coordinate line this holds almost everywhere by Fubini, and each scalar coordinate of the Lipschitz function sends the exceptional null set to a null set. A nonconstant interval image is impossible. Continuity extends constancy along the coordinate lines to all lines of those directions. Subtract one lattice vector so \(D\) takes values in \(E^s_A\) everywhere. Its change under each integer translation is an integer vector in \(E^s_A\), necessarily zero by contraction and discreteness. Thus \(D\) is periodic and \(\psi=D\circ A^{-m}\) is the required displacement. This proves JTR independently of the first test in §2.2.

The bi-Lipschitz conclusion of JTL likewise holds for a matching error of modulus \(o(\omega_{W_A})\). The two record moduli are comparable by the triangle inequality, the bounded fixed-scale ratios in (JT8) and bi-Lipschitz transport, so the same error condition works in reverse. The candidate argument of JTL then applies using JTR. This is a classification result at fixed spacing. The exact competitor threshold (JT2) resolves the remaining freedom within the stable leaves.
